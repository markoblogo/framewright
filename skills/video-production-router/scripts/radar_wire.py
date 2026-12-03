"""radar-framewright/v1/v2 wire protocol. Stdlib, local explicit delivery only.

Identical vendored protocol is shipped by each independent receiver. Hashes detect
corruption; producer authentication relies on owner-controlled local directories.
"""
import copy
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
from contextlib import contextmanager,nullcontext
from datetime import datetime,timezone

VERSION='radar-framewright/v1'
VERSION2='radar-framewright/v2'
LIMIT=1024*1024
ROLES={'radar','framewright'}
KINDS={'idea_menu','association','production_status','analytics_snapshot','receipt','studio_delta'}
HEX=re.compile(r'[0-9a-f]{64}')
KEY=re.compile(r'[A-Za-z0-9][A-Za-z0-9:_.-]{0,159}')


def canonical(value):
    return json.dumps(value,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode('utf-8')


def digest(value):return hashlib.sha256(canonical(value)).hexdigest()


def timestamp(value):
    if not isinstance(value,str):raise ValueError('Timestamp must be a string')
    t=datetime.fromisoformat(value.replace('Z','+00:00'))
    if t.tzinfo is None:raise ValueError('Timezone required')
    return t


def message(kind,producer,entity,revision,sequence,occurred,payload):
    row=dict(schema_version=VERSION2 if kind=='studio_delta' else VERSION,kind=kind,producer=producer,entity_key=entity,
             source_revision={'sha256':revision,'sequence':sequence},occurred_at=occurred,
             payload=payload,payload_sha256=digest(payload))
    row['message_id']=digest({k:row[k] for k in ['schema_version','kind','producer','entity_key','source_revision','payload_sha256']})
    validate(row);return row


def validate(row):
    fields={'schema_version','kind','producer','entity_key','source_revision','occurred_at','payload','payload_sha256','message_id'}
    if not isinstance(row,dict) or set(row)!=fields or row['schema_version'] not in {VERSION,VERSION2}:raise ValueError('Unknown schema/fields')
    if row['kind'] not in KINDS or row['producer'] not in ROLES or not KEY.fullmatch(row['entity_key']):raise ValueError('Invalid kind/producer/entity')
    if (row['kind']=='studio_delta') != (row['schema_version']==VERSION2):raise ValueError('Kind/version mismatch')
    rev=row['source_revision']
    if not isinstance(rev,dict) or set(rev)!={'sha256','sequence'} or not HEX.fullmatch(rev['sha256']) or type(rev['sequence']) is not int or rev['sequence']<0:raise ValueError('Invalid revision')
    timestamp(row['occurred_at'])
    if not isinstance(row['payload'],dict) or len(canonical(row))>LIMIT:raise ValueError('Invalid payload/size')
    if row['payload_sha256']!=digest(row['payload']):raise ValueError('Payload hash mismatch')
    expected=digest({k:row[k] for k in ['schema_version','kind','producer','entity_key','source_revision','payload_sha256']})
    if row['message_id']!=expected:raise ValueError('Message ID mismatch')
    return row


def read(path):
    p=Path(path)
    if p.is_symlink() or not p.is_file() or p.stat().st_size>LIMIT:raise ValueError('Unsafe/missing/oversized JSON file')
    raw=p.read_bytes()
    if len(raw)>LIMIT:raise ValueError('Oversized JSON')
    return json.loads(raw,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('Nonfinite JSON')))


def directory(root,role):
    root=Path(root).absolute()
    if role not in ROLES or not root.is_dir():raise ValueError('Exchange root unavailable; no fallback created')
    if any(p.is_symlink() for p in [root,*root.parents]):raise ValueError('Symlink exchange root')
    p=root/role
    if p.is_symlink():raise ValueError('Symlink role directory')
    p.mkdir(mode=0o700,exist_ok=True)
    for name in ['outbox','receipts']:
        q=p/name
        if q.is_symlink():raise ValueError('Symlink exchange directory')
        q.mkdir(mode=0o700,exist_ok=True)
    return p


def atomic(path,value,immutable=False):
    path=Path(path)
    if path.is_symlink():raise ValueError('Symlink output')
    body=canonical(value)+b'\n'
    if len(body)>LIMIT:raise ValueError('Local exchange state capacity exceeded; no partial write')
    if immutable and path.exists():
        if path.read_bytes()!=body:raise ValueError('Immutable record conflict')
        return
    temp=None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent,prefix='.write-',delete=False) as f:
            temp=Path(f.name);os.chmod(temp,0o600);f.write(body);f.flush();os.fsync(f.fileno())
        if immutable:
            try:os.link(temp,path)
            except FileExistsError:
                if path.read_bytes()!=body:raise ValueError('Immutable record conflict')
        else:os.replace(temp,path)
        fd=os.open(path.parent,os.O_RDONLY)
        try:os.fsync(fd)
        finally:os.close(fd)
    finally:
        if temp is not None:temp.unlink(missing_ok=True)


@contextmanager
def locked(folder):
    fd=os.open(folder/'exchange.lock',os.O_CREAT|os.O_RDWR|getattr(os,'O_NOFOLLOW',0),0o600)
    with os.fdopen(fd,'a') as f:
        fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB);yield


def state(root,role):
    root=Path(root).absolute()
    if role not in ROLES or not root.is_dir() or any(p.is_symlink() for p in [root,*root.parents]):raise ValueError('Exchange root unavailable/unsafe')
    folder=root/role
    if folder.is_symlink():raise ValueError('Unsafe role directory')
    p=folder/'state.json'
    return read(p) if p.exists() else {'version':VERSION,'processed':{},'data':{},'acks':{}}


def publish(root,role,row):
    validate(row)
    if row['producer']!=role:raise ValueError('Producer differs from owned outbox')
    p=directory(root,role)/'outbox'/(row['message_id']+'.json')
    atomic(p,row,immutable=True);return p


def receive(root,role,row,apply):
    """Persist application+processed marker together, then ack; retry cannot reapply.

    Pending/rejected handlers operate on a copy and cannot partly mutate data.
    Receipt delivery stores acknowledgement only and never acknowledges a receipt.
    """
    folder=directory(root,role)
    try:
        validate(row)
        if row['producer']==role:raise ValueError('Wrong sender')
    except (ValueError,TypeError,KeyError,RecursionError) as e:
        return {'result':'rejected','reason':str(e),'message_id':row.get('message_id') if isinstance(row,dict) else None}
    with locked(folder):
        saved=state(root,role);identity=row['message_id'];kind=row['kind'];payload=row['payload']
        if kind=='receipt':
            if set(payload)!={'message_id','result','reason'} or not isinstance(payload['message_id'],str) or not HEX.fullmatch(payload['message_id']) or payload['result'] not in {'applied','duplicate','pending','rejected'} or not isinstance(payload['reason'],str):return {'result':'rejected','reason':'Invalid receipt','message_id':identity}
            if outbound(root,role,payload['message_id']) is None:return {'result':'pending','reason':'Unknown outbound message','message_id':identity}
            saved['acks'][identity]=copy.deepcopy(row);atomic(folder/'state.json',saved)
            return {'result':'applied','reason':'Acknowledgement stored; no reply','message_id':identity}
        if identity in saved['processed']:
            result,reason='duplicate','Previously committed'
        else:
            candidate=copy.deepcopy(saved['data'])
            try:result,reason=apply(candidate,row)
            except (ValueError,KeyError,TypeError) as e:result,reason='rejected',str(e)
            if result not in {'applied','pending','rejected'}:raise ValueError('Invalid receiver result')
            if result=='applied':
                saved['data']=candidate;saved['processed'][identity]={'kind':kind,'revision':row['source_revision'],'occurred_at':row['occurred_at']}
                atomic(folder/'state.json',saved)
        outcome={'message_id':identity,'result':result,'reason':reason}
        # Stable acknowledgement for the same result; original event timestamp retained.
        ack=message('receipt',role,'ack:'+identity,digest(outcome),0,row['occurred_at'],outcome)
        atomic(folder/'receipts'/(ack['message_id']+'.json'),ack,immutable=True)
        publish(root,role,ack)
        return outcome


def fields(obj,required,optional=()):
    if not isinstance(obj,dict) or not set(required)<=set(obj) or set(obj)-set(required)-set(optional):raise ValueError('Invalid payload fields')


def key(value):
    if not isinstance(value,str) or not KEY.fullmatch(value):raise ValueError('Invalid identity')
    return value


def sha(value):
    if not isinstance(value,str) or not HEX.fullmatch(value):raise ValueError('Invalid hash')
    return value


def text(value):
    if not isinstance(value,str) or not value.strip() or len(value)>8000:raise ValueError('Invalid text')


def url(value):
    from urllib.parse import urlsplit
    p=urlsplit(value)
    if p.scheme not in {'http','https'} or not p.hostname or p.username or p.password:raise ValueError('Invalid URL')


def menu_payload(p):
    from datetime import date
    fields(p,{'packet_sha256','as_of','ideas'});sha(p['packet_sha256']);date.fromisoformat(p['as_of'])
    if not isinstance(p['ideas'],list) or len(p['ideas'])>100:raise ValueError('Invalid menu size')
    seen=set()
    for idea in p['ideas']:
        fields(idea,{'id','title','question','hypothesis','format','sources','constraints'})
        key(idea['id'])
        if idea['id'] in seen:raise ValueError('Duplicate idea')
        seen.add(idea['id'])
        for k in ['title','question','hypothesis','format']:text(idea[k])
        if not isinstance(idea['sources'],list) or not isinstance(idea['constraints'],list):raise ValueError('Invalid source/constraints')
        for source in idea['sources']:
            fields(source,{'url','checked_at','supports'});url(source['url']);timestamp(source['checked_at']);text(source['supports'])
        for c in idea['constraints']:text(c)
    return p


def association_payload(p):
    fields(p,{'project_id','radar_idea_id','research_revision','idea_sha256','selected_at','link_mode','owner_approval','timing_basis'})
    key(p['project_id']);key(p['radar_idea_id']);sha(p['research_revision']);sha(p['idea_sha256']);timestamp(p['selected_at']);text(p['timing_basis'])
    if p['owner_approval'] is not True or p['link_mode'] not in {'retrospective_observation','prospective_hypothesis'}:raise ValueError('Owner-approved link mode required')
    return p


def status_payload(p):
    fields(p,{'project_id','radar_idea_id','research_revision','source_journal_sha256','status','outputs','publications'})
    key(p['project_id']);key(p['radar_idea_id']);sha(p['research_revision']);sha(p['source_journal_sha256'])
    if p['status'] not in {'selected','started','blocked','ready_for_review','accepted','published'}:raise ValueError('Invalid production status')
    if not isinstance(p['outputs'],list) or not isinstance(p['publications'],list):raise ValueError('Invalid production lists')
    for output in p['outputs']:
        fields(output,{'id','sha256','bytes','accepted'});key(output['id']);sha(output['sha256'])
        if type(output['bytes']) is not int or output['bytes']<0 or type(output['accepted']) is not bool:raise ValueError('Invalid output')
    for publication in p['publications']:
        fields(publication,{'platform','video_id','url','output_id','receipt_id','provenance','recorded_at','master_sha256'})
        if publication['platform']!='youtube' or not re.fullmatch(r'[A-Za-z0-9_-]{11}',publication['video_id']):raise ValueError('Only YouTube publications supported in v1')
        from urllib.parse import urlsplit,parse_qs
        parsed=urlsplit(publication['url'])
        actual=(parsed.path.strip('/') if parsed.hostname in {'youtu.be','www.youtu.be'} else parse_qs(parsed.query).get('v',[''])[0] if parsed.hostname in {'youtube.com','www.youtube.com','m.youtube.com'} and parsed.path=='/watch' else None)
        if actual!=publication['video_id']:raise ValueError('Publication URL/video identity mismatch')
        url(publication['url']);key(publication['output_id']);key(publication['receipt_id']);sha(publication['master_sha256']);timestamp(publication['recorded_at'])
        if publication['provenance'] not in {'owner_report','operator_observation','supplied_report','independent_check'}:raise ValueError('Invalid publication provenance')
        if not any(o['id']==publication['output_id'] and o['sha256']==publication['master_sha256'] for o in p['outputs']):raise ValueError('Publication/output mismatch')
    if p['status']=='published' and not p['publications']:raise ValueError('Published requires receipt')
    return p


def analytics_payload(p):
    import math
    from datetime import date
    from zoneinfo import ZoneInfo
    fields(p,{'project_id','video_id','channel_id','as_of','published_at','period_start','period_end','timezone','window','availability','metrics','currency','source_sha256','source_kind','report_label'})
    key(p['project_id']);sha(p['source_sha256']);timestamp(p['as_of']);timestamp(p['published_at']);ZoneInfo(p['timezone'])
    if not re.fullmatch(r'[A-Za-z0-9_-]{11}',p['video_id']) or not re.fullmatch(r'UC[A-Za-z0-9_-]{22}',p['channel_id']):raise ValueError('Invalid video/channel')
    a,z=map(date.fromisoformat,[p['period_start'],p['period_end']])
    if not a<=z<=timestamp(p['as_of']).date() or timestamp(p['as_of'])<timestamp(p['published_at']):raise ValueError('Invalid analytics period')
    if p['window']!='calendar_report' or p['source_kind'] not in {'retained_youtube_api','synthetic_fixture'} or p['availability'] not in {'REPORTED','NOT_AVAILABLE','ACCESS_FAILED','AUTH_REQUIRED'}:raise ValueError('Invalid observation source/status')
    allowed={'views','average_view_duration_seconds','average_percentage_viewed','impressions_ctr_percent','estimated_revenue'}
    if not isinstance(p['metrics'],dict) or set(p['metrics'])!=allowed:raise ValueError('Explicit nullable metrics required')
    for k,v in p['metrics'].items():
        if v is not None and (type(v) not in (int,float) or not math.isfinite(v) or v<0 or k=='views' and type(v) is not int or k=='impressions_ctr_percent' and v>100):raise ValueError('Invalid metric')
    if p['availability']!='REPORTED' and any(v is not None for v in p['metrics'].values()):raise ValueError('Unavailable metrics must be null')
    if p['currency'] is not None and not re.fullmatch(r'[A-Z]{3}',p['currency']):raise ValueError('Invalid currency')
    if p['metrics']['estimated_revenue'] is not None and p['currency'] is None:raise ValueError('Revenue needs currency, including zero')
    text(p['report_label']);return p


def outbound(root,role,identity):
    """Resolve an original active/archive message; never trust an ACK alone."""
    sha(identity)
    folder=Path(root)/role
    paths=[folder/'outbox'/(identity+'.json')]
    archive=folder/'archive'
    if archive.is_symlink():raise ValueError('Unsafe archive')
    if archive.exists():
        batches=sorted(archive.iterdir())
        if len(batches)>100:raise ValueError('Archive batch limit exceeded')
        for batch in batches:
            if batch.is_symlink() or not batch.is_dir():raise ValueError('Unsafe archive batch')
            paths.append(batch/(identity+'.json'))
    found=None
    for path in paths:
        if path.exists():
            row=read(path);validate(row)
            if row['message_id']!=identity or row['producer']!=role:raise ValueError('Archived identity mismatch')
            if found is not None and found!=row:raise ValueError('Conflicting archived originals')
            found=row
    return found


def archive_delivered(root,role,label,apply=False):
    """Recoverable same-role rotation, verified against the receiver's state."""
    key(label);state(root,role);folder=directory(root,role) if apply else Path(root)/role
    peer='radar' if role=='framewright' else 'framewright'
    with locked(folder) if apply else nullcontext():
        received=state(root,peer);candidates=[]
        paths=sorted((folder/'outbox').glob('*.json'))
        if len(paths)>5000:raise ValueError('Outbox inventory limit exceeded')
        for path in paths:
            row=read(path);validate(row)
            if row['producer']!=role or path.stem!=row['message_id']:raise ValueError('Outbox identity mismatch')
            if row['kind']=='receipt':
                proof=received['acks'].get(row['message_id']);confirmed=proof==row
                proof_kind='ack'
            else:
                marker=received['processed'].get(row['message_id'])
                confirmed=bool(marker and marker['kind']==row['kind'] and marker['revision']==row['source_revision'])
                proof=marker;proof_kind='processed'
            if confirmed:candidates.append({'name':path.name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'confirmation':{'peer':peer,'kind':proof_kind,'sha256':digest(proof)}})
        result={'role':role,'label':label,'confirmed_files':candidates,'apply':apply}
        if not apply:return result
        archive=folder/'archive'
        if archive.is_symlink():raise ValueError('Unsafe archive')
        archive.mkdir(mode=0o700,exist_ok=True)
        batch=archive/label
        if batch.is_symlink():raise ValueError('Unsafe archive batch')
        batch.mkdir(mode=0o700,exist_ok=True)
        manifest=batch/'manifest.json'
        if manifest.exists():
            prior=read(manifest)
            known={x['name']:x for x in prior['confirmed_files']}
            for row in candidates:
                if row['name'] in known and known[row['name']]['sha256']!=row['sha256']:raise ValueError('Archive manifest conflict')
                known[row['name']]=row
            candidates=[r for n,r in sorted(known.items())]
        atomic(manifest,{'role':role,'label':label,'confirmed_files':candidates})
        moved=0;reconciled=0
        for row in candidates:
            source=folder/'outbox'/row['name'];target=batch/row['name']
            if target.is_symlink():raise ValueError('Unsafe archived target')
            if target.exists():
                if hashlib.sha256(target.read_bytes()).hexdigest()!=row['sha256']:raise ValueError('Archive changed')
                if source.exists():
                    if source.is_symlink() or hashlib.sha256(source.read_bytes()).hexdigest()!=row['sha256']:raise ValueError('Conflicting active/archive copies')
                    source.unlink();reconciled+=1
                continue
            if not source.exists() or hashlib.sha256(source.read_bytes()).hexdigest()!=row['sha256']:raise ValueError('Outbox changed during archive')
            os.rename(source,target);moved+=1
        for directory_path in [folder/'outbox',batch]:
            fd=os.open(directory_path,os.O_RDONLY)
            try:os.fsync(fd)
            finally:os.close(fd)
        result.update(moved=moved,reconciled=reconciled,manifest=str(manifest));return result


def drain(root,role,apply):
    """Bound new work,not the number of already-delivered files in a folder."""
    saved=state(root,role)
    peer='radar' if role=='framewright' else 'framewright'
    folder=Path(root)/peer/'outbox'
    if folder.is_symlink() or (Path(root)/peer).is_symlink():raise ValueError('Unsafe peer directory')
    if not folder.exists():return []
    paths=sorted(folder.glob('*.json'))
    if len(paths)>5000:raise ValueError('Outbox rotation required;inventory scan limit exceeded')
    fresh=[];recovery=[];outcomes=[]
    for path in paths:
        try:
            row=read(path);validate(row)
            if path.stem!=row['message_id'] or row['producer']!=peer:raise ValueError('Outbox identity mismatch')
            if row['kind']=='receipt':
                if row['message_id'] not in saved['acks']:fresh.append(row)
            elif row['message_id'] not in saved['processed']:
                fresh.append(row)
            else:
                outcome={'message_id':row['message_id'],'result':'duplicate','reason':'Previously committed'}
                ack=message('receipt',role,'ack:'+row['message_id'],digest(outcome),0,row['occurred_at'],outcome)
                if outbound(root,role,ack['message_id']) is None:recovery.append(row)
        except (OSError,ValueError,TypeError,KeyError):
            if len(outcomes)<25:outcomes.append({'result':'rejected','reason':'Invalid peer message'})
    order={'idea_menu':0,'association':0,'production_status':1,'analytics_snapshot':2,'receipt':3,'studio_delta':1}
    ordering=lambda r:(order[r['kind']],r['source_revision']['sequence'],r['message_id'])
    selected=sorted(fresh,key=ordering)+sorted(recovery,key=ordering)
    # Attempt position is not a confirmation watermark: pending stays unprocessed.
    cursor=saved.get('drain_attempt_cursor')
    position=next((i+1 for i,r in enumerate(selected) if r['message_id']==cursor),0)
    selected=selected[position:]+selected[:position]
    batch=selected[:max(0,250-len(outcomes))]
    for row in batch:
        outcomes.append(receive(root,role,row,apply))
    if batch:
        with locked(directory(root,role)):
            latest=state(root,role);latest['drain_attempt_cursor']=batch[-1]['message_id']
            atomic(Path(root)/role/'state.json',latest)
    return outcomes


STUDIO_FIELDS={
    'project':{'title','status','next_step','blockers','paused','tools','used_credit_ids','production_authorized','partner_ids'},
    'relationship':{'name','status','operational_status','next_action','open_questions','terms_summary'},
    'resource':{'service_id','unit','grant_id','observed_balance','used_amount','amount','as_of','availability','conditional','expires_on'},
    'publication':{'project_id','platform','video_id','url','master_sha256','result','as_of','visibility'},
    'distribution':{'relationship_id','url','platform','published_at','availability'},
    'metrics_reference':{'platform','period_start','period_end','timezone','availability','currency','as_of','data_sha256','reference'},
    'blocker':{'project_id','status','reason','waiting_for'},
}
PRIVATE_TEXT=re.compile(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}|(?:sk-|Bearer\s+)[A-Za-z0-9_-]{18,}|-----BEGIN .*PRIVATE KEY|(?:api[_-]?key|access[_-]?token|refresh_token|client_secret|password|authorization|token)\s*[:=]\s*\S{6,}',re.I)


def studio_spec(item):
    fields(item,{'entity_id','entity_type','authority','provenance','changed_at','source_ref','source_sha256','changes'}, {'supersedes'})
    key(item['entity_id'])
    if PRIVATE_TEXT.search(item['entity_id']):raise ValueError('Private identity')
    if item['entity_type'] not in STUDIO_FIELDS:raise ValueError('Unknown studio entity')
    if item['authority'] not in {'observation','proposal','owner_decision'}:raise ValueError('Unknown authority')
    if item['provenance'] not in {'owner_report','partner_statement','verified_receipt','operator_observation','retained_record'}:raise ValueError('Unknown provenance')
    if item['authority']=='owner_decision' and item['provenance'] not in {'owner_report','verified_receipt'}:raise ValueError('Owner decision needs owner evidence')
    if item['changed_at'] is not None:timestamp(item['changed_at'])
    ref=item['source_ref']
    if not isinstance(ref,str) or not ref.strip() or len(ref)>240 or ref.startswith('/') or '..' in Path(ref).parts or '\n' in ref or PRIVATE_TEXT.search(ref):raise ValueError('Use a bounded logical private source reference')
    sha(item['source_sha256'])
    if item.get('supersedes') is not None:sha(item['supersedes'])
    changes=item['changes']
    if not isinstance(changes,dict) or not changes or not set(changes)<=STUDIO_FIELDS[item['entity_type']]:raise ValueError('Unknown/empty studio change fields')
    for name,value in changes.items():
        if name in {'blockers','open_questions','tools','used_credit_ids','partner_ids'} and not isinstance(value,list):raise ValueError('List field required')
        if name in {'paused','production_authorized','conditional'} and type(value) is not bool:raise ValueError('Boolean field required')
        if name not in {'blockers','open_questions','tools','used_credit_ids','partner_ids','paused','production_authorized','conditional','amount','observed_balance','used_amount'} and value is not None and not isinstance(value,str):raise ValueError('Text field required')
        if isinstance(value,str):
            if len(value)>1600 or PRIVATE_TEXT.search(value):raise ValueError('Private text or oversized field')
        elif isinstance(value,list):
            if len(value)>40 or any(not isinstance(x,str) or len(x)>400 or PRIVATE_TEXT.search(x) for x in value):raise ValueError('Invalid bounded text list')
        elif value is not None and type(value) not in {bool,int}:raise ValueError('Unsupported studio value')
        if name in {'amount','observed_balance','used_amount'} and value is not None:
            if type(value) not in {str,int} or not re.fullmatch(r'[0-9]+(?:\.[0-9]+)?',str(value)):raise ValueError('Nonnegative decimal amount required')
        if name in {'url'} and value is not None:url(value)
        if name in {'as_of','published_at'} and value is not None:timestamp(value)
        if name in {'expires_on'} and value is not None:
            from datetime import date
            date.fromisoformat(value)
        if name in {'master_sha256','data_sha256'} and value is not None:sha(value)
    if changes.get('production_authorized') is not None and changes['production_authorized'] is not False:raise ValueError('Transport cannot authorise production')
    if item['authority']=='proposal' and changes.get('status') in {'agreed','accepted','fulfilled','published','authorized','authorised'}:raise ValueError('Proposal is not an accepted order')
    if item['entity_type']=='metrics_reference':
        for name in ['as_of','period_start','period_end','timezone','availability']:
            if name not in changes:raise ValueError('Metric reference needs period/timezone/availability')
        from datetime import date
        if changes['as_of'] is not None:timestamp(changes['as_of'])
        for name in ['period_start','period_end']:
            if changes[name] is not None:date.fromisoformat(changes[name])
        if changes['period_start'] and changes['period_end'] and changes['period_start']>changes['period_end']:raise ValueError('Reversed metric period')
        if changes['availability']=='current':
            if changes['as_of'] is None or not 0<=(datetime.now(timezone.utc)-timestamp(changes['as_of'])).total_seconds()<=172800:raise ValueError('Stale/future metrics are not current')
    return item


def studio_payload(payload):
    fields(payload,{'changes'})
    if not isinstance(payload['changes'],list) or not 1<=len(payload['changes'])<=50:raise ValueError('Bounded changes required')
    seen=set()
    for change in payload['changes']:
        fields(change,{'change_id','entity_id','entity_type','authority','provenance','changed_at','recorded_at','source_ref','source_sha256','changes','revision'}, {'supersedes'})
        sha(change['change_id']);timestamp(change['recorded_at'])
        if type(change['revision']) is not int or change['revision']<1:raise ValueError('Positive studio revision required')
        spec={k:v for k,v in change.items() if k not in {'change_id','recorded_at','revision'}}
        studio_spec(spec)
        if change['change_id']!=digest({k:v for k,v in change.items() if k!='change_id'}):raise ValueError('Change ID mismatch')
        identity=change['entity_type']+':'+change['entity_id']
        if identity in seen:raise ValueError('Repeated entity in a delta')
        seen.add(identity)
    return payload


def apply_delta(data,row):
    studio_payload(row['payload'])
    if row['source_revision']['sha256']!=digest(row['payload']):raise ValueError('Studio envelope revision mismatch')
    if row['source_revision']['sequence']!=max(c['revision'] for c in row['payload']['changes']):raise ValueError('Studio sequence mismatch')
    inbox=copy.deepcopy(data.get('studio_inbox',{}))
    for change in row['payload']['changes']:
        identity=change['entity_type']+':'+change['entity_id'];old=inbox.get(identity)
        own=data.get('studio_exports',{}).get(identity,{}).get('record')
        if own and any(k in own['changes'] and own['changes'][k]!=v for k,v in change['changes'].items()):
            return 'pending','Conflicting canonical assertion; owner reconciliation required'
        if old:
            if change['revision']<old['revision']:continue
            if change['revision']==old['revision']:
                if change['change_id']!=old['change_id']:raise ValueError('Conflicting studio revision')
                continue
        if change.get('supersedes') and (old is None or change['supersedes']!=old['change_id']):raise ValueError('Unknown superseded change')
        inbox[identity]=copy.deepcopy(change)
    data['studio_inbox']=inbox
    return 'applied','Dated source assertions received; no canonical business write or execution'


def export_delta(root,role,items):
    """Emit only selected canonical source changes; received assertions never echo."""
    if not isinstance(items,list) or len(items)>1000:raise ValueError('Source selection limit exceeded')
    identities=set()
    for item in items:
        studio_spec(item);identity=item['entity_type']+':'+item['entity_id']
        if identity in identities:raise ValueError('Duplicate selected studio entity')
        identities.add(identity)
    folder=directory(root,role);exported=[];unchanged=0;deferred=0
    with locked(folder):
        saved=state(root,role);cache=saved['data'].setdefault('studio_exports',{})
        for item in items:
            identity=item['entity_type']+':'+item['entity_id'];fingerprint=digest({k:v for k,v in item.items() if k not in {'source_sha256','changed_at'}});old=cache.get(identity)
            if old and old['fingerprint']==fingerprint:
                record=old['record']
            else:
                record=copy.deepcopy(item);record.update(revision=old['record']['revision']+1 if old else 1,recorded_at=datetime.now(timezone.utc).isoformat())
                record['change_id']=digest(record)
            payload={'changes':[record]};studio_payload(payload)
            row=message('studio_delta',role,'studio:'+digest(identity)[:40],digest(payload),record['revision'],record['recorded_at'],payload)
            if old and old['fingerprint']==fingerprint and outbound(root,role,row['message_id']) is not None:
                unchanged+=1;continue
            if len(exported)>=50:deferred+=1;continue
            # Keep retry identity before publishing; a crash can republish these exact bytes.
            cache[identity]={'fingerprint':fingerprint,'record':record,'message_id':row['message_id']}
            atomic(folder/'state.json',saved);publish(root,role,row);exported.append(row['message_id'])
    return {'result':'exported' if exported else 'unchanged','message_ids':exported,'unchanged':unchanged,'deferred':deferred,'execution_authorized':False}
