"""Explicit, local-only TONFELD selection intake for FW checkpoints."""
import argparse
import hashlib
import json
import re
import subprocess
import unicodedata
from fractions import Fraction
from pathlib import Path
import project

SCHEMA = 'tonfeld-selections/1'
PREFIX = 'tonfeld-selection-'


def require(ok, message='INVALID_SELECTION'):
    if not ok:
        raise ValueError(message)


def digest(value):
    raw = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
    return 'sha256:' + hashlib.sha256(raw).hexdigest()


def unique(pairs):
    require(len(pairs) == len(dict(pairs)), 'DUPLICATE_KEY')
    return dict(pairs)


def integer(n, low=0):
    return type(n) is int and low <= n <= 9007199254740991


def ordered(items, key):
    ids = [row[key] for row in items]
    require(type(items) is list and 1 <= len(ids) <= 256 and ids == sorted(set(ids)))
    return dict(zip(ids, items))


def verify(packet):
    body = {k: v for k, v in packet.items() if k not in ('local', 'packetId')}
    require(set(body) == {'schema','sources','selections'} and body['schema'] == SCHEMA)
    require(packet['packetId'] == digest(body), 'PACKET_ID')
    sources = ordered(body['sources'], 'sourceId')
    choices = ordered(body['selections'], 'selectionId')
    require(set(sources) == {c['sourceId'] for c in choices.values()})
    for key, s in sources.items():
        require(re.fullmatch('[a-f0-9]{64}', s['sha256']) and key == 'sha256:' + s['sha256'])
        require(integer(s['bytes'], 1) and s['kind'] in ('image','video'))
        video = s['kind'] == 'video'
        require(set(s) == {'sourceId','sha256','kind','bytes'} | ({'video'} if video else set()))
        if video:
            v = s['video']
            require(set(v) <= {'streamIndex','timeBase','timelineOrigin'} and integer(v['streamIndex']))
            require(re.fullmatch('[0-9]+/[1-9][0-9]*', v['timeBase']) and
                    all(integer(int(n),1) for n in v['timeBase'].split('/')))
            if 'timelineOrigin' in v:
                o = v['timelineOrigin']
                require(set(o) == {'unit','numerator','denominator'} and o['unit']=='seconds')
                require(integer(o['numerator'],-9007199254740991) and integer(o['denominator'],1))
    for key, c in choices.items():
        labels = c['labels']
        require(type(labels) is list and len(labels)<=32 and labels==sorted(set(labels)))
        for tag in labels:
            require(tag.strip() and unicodedata.normalize('NFC',tag)==tag and
                    len(tag.encode('utf-16-le'))<=160 and all(ord(x)>=32 for x in tag))
        core = {k:v for k,v in c.items() if k not in ('labels','selectionId')}
        require(key == digest(dict(core,schema=SCHEMA)), 'SELECTION_ID')
        s = sources[c['sourceId']]
        if s['kind']=='image':
            require(set(core)=={'sourceId','kind'} and c['kind']=='image')
            continue
        require(set(core)=={'sourceId','kind','frames','time','streamIndex'} and c['kind']=='video-range')
        t,f = c['time'],c['frames']
        require(set(f)=={'inFrame','outFrameExclusive'} and set(t)=={'unit','bounds','timeBase','in','out'})
        require(t['unit']=='source-pts' and t['bounds']=='[in,out)' and t['timeBase']==s['video']['timeBase'])
        require(integer(c['streamIndex']) and c['streamIndex']==s['video']['streamIndex'])
        for a,b,lo in [(t['in'],t['out'],-9007199254740991),(f['inFrame'],f['outFrameExclusive'],0)]:
            require(integer(a,lo) and integer(b,lo) and a<b)
    if 'local' not in packet:
        return sources, choices, {}
    local = packet['local']
    require(set(local)=={'schema','bindings'} and local['schema']=='tonfeld-selections-local/1')
    pins = ordered(local['bindings'],'selectionId')
    require(pins.keys()==choices.keys())
    for key,p in pins.items():
        require(set(p)=={'sourceId','selectionId','root','path','locationId','witness'})
        require(p['sourceId']==choices[key]['sourceId'])
        w = p['witness']
        require(set(w)=={'dev','ino','size','mtimeNs'} and all(re.fullmatch('-?[0-9]+',i) for i in w.values()))
        require(all(Path(p[k]).is_absolute() and '\0' not in p[k] for k in ('root','path')))
        require(p['locationId']==digest(dict(root=p['root'],path=p['path'],witness=w,
                                             sha256=sources[p['sourceId']]['sha256'])), 'LOCATION_ID')
    return sources,choices,pins


def probe(path, source):
    args = ['ffprobe','-v','error','-protocol_whitelist','file','-format_whitelist',
            'mov,matroska,webm,avi,gif,jpeg_pipe,png_pipe','-show_entries',
            'format=format_name,start_time:stream=index,time_base,codec_type,codec_name:frame=pts,duration',
            '-select_streams',str(source['video']['streamIndex']) if 'video' in source else 'v:0',
            '-of','json',str(path)]
    info = json.loads(subprocess.check_output(args,timeout=120))
    stream = info['streams'][0]
    require(stream['codec_type']=='video')
    still = info['format']['format_name'] in ('png_pipe','jpeg_pipe')
    require(still == (source['kind']=='image'), 'MEDIA_TYPE')
    if still:
        return []
    v = source['video']
    require(stream['index']==v['streamIndex'] and stream['time_base']==v['timeBase'])
    if 'timelineOrigin' in v:
        o = v['timelineOrigin']
        require(Fraction(info['format']['start_time'])==Fraction(o['numerator'],o['denominator']), 'ORIGIN')
    return info['frames']


def check_file(pin, source, root, cache):
    require(str(root)==pin['root'], 'ROOT_NOT_GRANTED')
    path = Path(pin['path'])
    require(path.is_relative_to(root) and '..' not in path.parts and str(path)==pin['path'])
    require(path.resolve(strict=True)==path and path.is_file(), 'SOURCE_UNAVAILABLE')
    def witness():
        st = path.stat()
        return dict(dev=str(st.st_dev),ino=str(st.st_ino),size=str(st.st_size),mtimeNs=str(st.st_mtime_ns))
    require(witness()==pin['witness'] and source['bytes']==path.stat().st_size, 'SOURCE_CHANGED')
    if pin['locationId'] not in cache:
        require(project.file_record(path,root)['sha256']==source['sha256'], 'SOURCE_HASH')
        cache[pin['locationId']] = probe(path,source)
        require(witness()==pin['witness'], 'SOURCE_CHANGED')
    return cache[pin['locationId']]


def ingest(file, root=None, checkpoint=None):
    require(file.stat().st_size<=8*1024*1024)
    raw = file.read_bytes()
    packet = json.loads(raw.decode('utf8'),object_pairs_hook=unique)
    sources,choices,pins = verify(packet)
    result = dict(packetId=packet['packetId'],count=len(choices),status='UNRESOLVED')
    if not pins or root is None:
        return result
    root = root.resolve(strict=True)
    require(root.is_dir() and root!=root.parent)
    cache = {}
    for key,c in choices.items():
        rows = check_file(pins[key],sources[c['sourceId']],root,cache)
        if c['kind']=='video-range':
            a,b = c['frames']['inFrame'],c['frames']['outFrameExclusive']
            require(b<=len(rows) and rows[a]['pts']==c['time']['in'],'FRAME_IN')
            if b==len(rows):
                require(rows[-1].get('duration',0)>0,'UNKNOWN_END')
                end = rows[-1]['pts']+rows[-1]['duration']
            else:
                end = rows[b]['pts']
            require(end==c['time']['out'],'FRAME_OUT')
    result.update(status='VERIFIED',selections=list(choices.values()))
    if checkpoint is None:
        return result
    checkpoint = checkpoint.resolve(strict=True)
    with project.locked(checkpoint):
        data = project.load(checkpoint)
        changed = False
        for key,p in pins.items():
            name = PREFIX+key[7:]
            # Pin the local manifest once per choice. Overlapping packets must
            # never silently move a choice to another occurrence or label set.
            if name in data['inputs']:
                saved = data['inputs'][name]
                old = checkpoint.parent/saved['path']
                require(project.file_record(old,checkpoint.parent)==saved,'STALE_PACKET')
                _,previous,bindings = verify(json.loads(old.read_bytes(),object_pairs_hook=unique))
                require(bindings[key]==p,'AMBIGUOUS_LOCAL_BINDING')
                require(previous[key]==choices[key],'LABEL_CONFLICT')
                continue
            project.retain(data,checkpoint.parent,name,file,True,False)
            require(data['inputs'][name]['sha256']==hashlib.sha256(raw).hexdigest(),'PACKET_CHANGED')
            changed = True
        if changed:
            project.save(checkpoint,data)
        result['status']='IMPORTED' if changed else 'REUSED'
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('packet',type=Path)
    parser.add_argument('--root',type=Path,help='Exact approved collection folder')
    parser.add_argument('--project',type=Path,help='Explicitly retain inputs, may invalidate downstream work')
    opt=parser.parse_args()
    try:
        answer=ingest(opt.packet,opt.root,opt.project)
        print(json.dumps(answer,ensure_ascii=False))
        if answer['status']=='UNRESOLVED' and opt.project:
            raise SystemExit(2)
    except (ValueError,TypeError,AttributeError,KeyError,IndexError,OSError,RecursionError,subprocess.SubprocessError) as e:
        parser.error(str(e))
