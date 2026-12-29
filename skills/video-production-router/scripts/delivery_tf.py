"""Framewright's local TONFELD handoff gate. Never starts an app or grants coverage."""
import argparse
import http.client
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time
from urllib.parse import urlsplit, quote

import delivery
from fw_identity import identity, digest, key
from fw_delivery import baseline, check

HERE = Path(__file__).resolve().parent
JOURNAL = HERE.parents[3]/'records/delivery-qa/player-baselines.json'
APP = Path('/Applications/TONFELD Browser.app')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def installed():
    app = APP.resolve(strict=True)
    require(app.name == 'TONFELD Browser R6-D.app', 'unrecognized host')
    data = identity(app.parent)
    require(not data['preview'], 'preview')
    return data


def package(manifest, build):
    """Render from current data. Verification uses temporary hard links, no media copies."""
    root = manifest.parent
    data = json.loads(manifest.read_text())
    from studio_gate import verify
    studio = verify(manifest)
    if build and not studio:
        receipt = delivery.build(manifest)
    else:
        with tempfile.TemporaryDirectory(dir=root) as tmp:
            stage = Path(tmp)
            for variant in data['variants']:
                for name in variant['files'].values():
                    src = delivery.local_file(root, name)
                    require('..' not in Path(name).parts and not Path(name).is_absolute(), 'unsafe asset')
                    dest = stage/name
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    if not dest.exists():
                        os.link(src, dest)
            os.link(manifest, stage/'delivery.json')
            receipt = delivery.build(stage/'delivery.json')
        saved = json.loads((root/'delivery-receipt.json').read_text())
        for field in ('manifest_sha256','page_sha256','template_sha256','template_version'):
            require(receipt[field] == saved[field], 'receipt mismatch')
        fields = ('path','role','platform','bytes','sha256')
        for a,b in zip(saved['files'],receipt['files'],strict=True):
            require(all(a[k]==b[k] for k in fields),'asset mismatch')
    require(digest(manifest)==receipt['manifest_sha256'] and
            digest(root/'review.html')==receipt['page_sha256'], 'page or manifest mismatch')
    return data, receipt


def http_check(url, root, receipt):
    u = urlsplit(url)
    require(u.scheme=='http' and u.hostname=='127.0.0.1' and not u.username and not u.password
            and u.port and u.port>=1024 and u.path.endswith('/review.html')
            and not u.query and not u.fragment, 'expected explicit loopback review.html')
    def request(method, path, status, size, headers=None):
        conn = http.client.HTTPConnection('127.0.0.1',u.port,timeout=4)
        try:
            conn.request(method,path,headers=headers or {})
            r=conn.getresponse()
            require(r.status==status and int(r.getheader('Content-Length','-1'))==size,'HTTP status or size')
            return r.headers, b'' if method=='HEAD' else r.read(size+1)
        finally:
            conn.close()
    html=(root/'review.html').read_bytes()
    h,body=request('GET',u.path,200,len(html))
    require(body==html and h.get_content_type()=='text/html' and h.get_content_charset()=='utf-8','served page mismatch')
    for f in receipt['files']:
        name=f['path']
        require('..' not in Path(name).parts and not Path(name).is_absolute(),'invalid name')
        asset=u.path[:-len('review.html')]+quote(name,safe='/')
        h,_=request('HEAD',asset,200,f['bytes'])
        if f['role']=='video':
            require(h.get_content_type().startswith('video/'),'video type')
            n=min(64,f['bytes'])
            h,b=request('GET',asset,206,n,{'Range':f'bytes=0-{n-1}'})
            with (root/name).open('rb') as stream:
                require(h.get('Content-Range')==f"bytes 0-{n-1}/{f['bytes']}" and b==stream.read(n),'range mismatch')
            h,_=request('HEAD',asset+'?download=1',200,f['bytes'])
            require('attachment' in h.get('Content-Disposition',''),'attachment mismatch')
        elif f['role'] in ('copy','subtitles'):
            h,b=request('GET',asset,200,f['bytes'])
            require(h.get_content_charset()=='utf-8' and b==(root/name).read_bytes(),'text mismatch')


def profiles(data, root):
    players=[]
    for v in sorted(data['variants'],key=lambda x:x['platform']!='youtube'):
        platform=v['platform']
        if platform not in ('youtube','tiktok') or v.get('format') not in (None,'shorts'):
            return []
        video=delivery.local_file(root,v['files']['video'])
        streams=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(video)]))['streams']
        attributes=('codec_type','codec_name','profile','width','height','pix_fmt','r_frame_rate','avg_frame_rate',
                    'sample_aspect_ratio','sample_rate','channels','channel_layout','field_order','color_transfer','side_data_list')
        profile=dict(suffix=video.suffix.lower(), streams=[{k:s[k] for k in attributes if k in s} for s in streams])
        fields=[k for k,_ in delivery.publication_fields(platform,v.get('publication'),'')]
        if platform=='youtube' and 'playlist' in v:
            fields.insert(fields.index('Tags') if 'Tags' in fields else len(fields),delivery.playlist_fields(v['playlist'])[0][0])
        players.append(dict(kind=v.get('format') or platform,roles=sorted(v['files']),fields=fields,profile=profile))
    return players


def token(build, data, root):
    players=profiles(data,root)
    bid=baseline(build,HERE,data['state'],players,[390,1440])
    if not bid:
        return None
    return key([bid,digest(Path(__file__)),digest(HERE/'fw_delivery.py')])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('url')
    parser.add_argument('manifest',type=Path)
    parser.add_argument('--build',action='store_true',help='generate fresh review and receipt before checking')
    parser.add_argument('--full-player',action='store_true')
    parser.add_argument('--issue',action='store_true')
    args=parser.parse_args()
    start=time.monotonic()
    result=dict(package_check='failed',tf_check='required',reason='invalid_package')
    try:
        path=args.manifest.resolve(strict=True)
        require(path.name=='delivery.json' and not JOURNAL.resolve().is_relative_to(path.parent),'unsafe package root')
        data,receipt=package(path,args.build)
        http_check(args.url,path.parent,receipt)
        result.update(package_check='passed',reason='identity_unavailable')
        build=installed()
        bid=token(build,data,path.parent)
        result=check(JOURNAL,bid,package_ok=True,full=args.full_player,issue=args.issue)
        result.update(build_id=build['build_id'],page_sha256=receipt['page_sha256'])
    except (OSError,ValueError,TypeError,KeyError,AttributeError,IndexError,RuntimeError,subprocess.SubprocessError,http.client.HTTPException) as error:
        result['error']=type(error).__name__
    result['duration_ms']=round((time.monotonic()-start)*1000)
    print(json.dumps(result))
    return 0 if result['tf_check']=='reused' else 2 if result['package_check']=='passed' else 1


if __name__=='__main__':
    raise SystemExit(main())
