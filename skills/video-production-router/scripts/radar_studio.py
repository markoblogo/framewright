"""Selected canonical project/profile projections; no media,mail or execution."""
import hashlib
from pathlib import Path
import runpy
import radar_exchange as E
import radar_wire as W

BASE=Path(__file__).resolve().parent

# Journal attestations are not automatically verified receipts on the wire.
JOURNAL_PROVENANCE={
    'owner_report':'owner_report','operator_observation':'operator_observation',
    'supplied_report':'retained_record','independent_check':'retained_record',
    'administrative_change':'retained_record'}

def base(identity,kind,changes,source_hash,ref,changed=None,provenance='owner_report',authority='observation'):
    return dict(entity_id=identity,entity_type=kind,changes=changes,source_sha256=source_hash,source_ref=ref,
                changed_at=changed,authority=authority,provenance=provenance)

def project_items(project,identity,projection='project'):
    project=Path(project);data=E.project_data(project)
    if projection=='management':
        profile_pin=data['inputs'].get('studio-management')
        if not profile_pin:raise ValueError('Existing pinned studio-management input required')
        profile=W.read(project.parent/profile_pin['path'])
        runpy.run_path(str(BASE/'studio.py'))['validate'](profile)
        selection=profile.get('exchange_selection')
        if not isinstance(selection,dict) or set(selection)!={'project_ids','relationship_ids','service_ids','include_costs'}:raise ValueError('Explicit management exchange selection required')
        for field in ['project_ids','relationship_ids','service_ids']:
            if not isinstance(selection[field],list) or len(selection[field])>100 or any(not isinstance(x,str) for x in selection[field]):raise ValueError('Invalid source selection')
        if type(selection['include_costs']) is not bool:raise ValueError('Explicit cost selection required')
        h=profile_pin['sha256'];ref='studio:studio-management';items=[]
        for work in profile['work']:
            if work['id'] not in selection['project_ids']:continue
            changes={k:work[k] for k in ['title','status','next_step','blockers'] if k in work}
            changes.update(paused=work['status']=='paused',production_authorized=False)
            items.append(base(work['id'],'project',changes,h,ref,profile.get('updated_at'),authority='owner_decision'))
        for relation in profile.get('relationships',[]):
            if relation['id'] not in selection['relationship_ids']:continue
            changes={k:relation[k] for k in ['name','status','operational_status','next_action','open_questions'] if k in relation}
            # Only selected short terms; contacts and full correspondence are excluded.
            if relation.get('proposal'):
                offer=relation['proposal'];changes['terms_summary']='Proposal only;currency='+str(offer.get('currency'))+';tiers='+str(offer.get('tiers'))[:500]
            if relation.get('terms_reported'):changes['terms_summary']=str(relation['terms_reported'])[:1200]
            items.append(base(relation['id'],'relationship',changes,h,ref,profile.get('updated_at')))
        for service in profile['services']:
            if service['id'] not in selection['service_ids']:continue
            for pool in service.get('pools',[]):
                changes={'service_id':service['id'],'unit':pool['unit'],'grant_id':pool['id'],
                         'observed_balance':pool.get('opening_balance'),'as_of':pool.get('observed_at'),
                         'availability':'dated_observation','expires_on':pool.get('expires_on'),'conditional':False}
                pool_id='pool:'+W.digest({'service_id':service['id'],'pool_id':pool['id'],'unit':pool['unit']})[:40]
                items.append(base(pool_id,'resource',changes,h,ref,pool.get('observed_at'),provenance='retained_record'))
        # Reconcile charges per operation; reservations are not recorded spending.
        operations={}
        if selection['include_costs']:
            for event in data.get('costs',{}).get('events',[]):
                if event['kind']!='limit':operations.setdefault(event['operation'],[]).append(event)
        C=runpy.run_path(str(BASE/'costs.py')) if operations else None
        for operation,events in operations.items():
            actual=[event for event in events if event['kind'] not in {'reserve','estimate'}]
            if not any(event['kind'] in {'usage','settle','adjust','unknown'} for event in actual):continue
            ledger={'schema':'framewright-project-costs-v1','events':actual}
            summary=C['report']({'costs':ledger,'costs_sha256':C['digest'](ledger)})['units'][actual[0]['unit']]
            supplier=actual[0]['supplier']
            matches={service['id'] for service in profile['services']
                     if supplier.casefold() in {service['id'].casefold(),str(service.get('name','')).casefold()}}
            service_id=next(iter(matches)) if len(matches)==1 else supplier
            eid='cost:'+W.digest({'project_id':identity,'operation':operation})[:40]
            unknown=bool(summary['unknown_operations'])
            changes={'service_id':service_id,'unit':actual[0]['unit'],
                     'used_amount':None if unknown else summary['known_exposure'],
                     'as_of':events[-1].get('recorded_at'),
                     'availability':'unknown_cost_exposure' if unknown else 'reconciled_cost_exposure'}
            items.append(base(eid,'resource',changes,W.digest(events),'cost:'+eid,provenance='retained_record'))
        return items
    if projection!='project':raise ValueError('Unknown projection')
    J=runpy.run_path(str(BASE/'journal.py'));effective=J['project'](data,{})['effective']
    current=[];publications={}
    for row in effective:
        if not row['subject'].startswith('output:'):continue
        output=row['subject'].split(':',1)[1];pin=data['artifacts'].get(output,{}).get('file')
        if not pin or row.get('pins',{}).get(row['subject'])!=pin:continue
        if row['kind']=='publication' and row['result'] in {'published','removed'}:
            url=row.get('url');video=E.youtube_id(url) if url else None
            if video:
                # Effective rows retain journal order; latest evidence wins across URL aliases.
                publications[video]=base('youtube:'+video,'publication',{'project_id':identity,'platform':'youtube',
                    'video_id':video,'url':url,'master_sha256':pin['sha256'],'result':row['result'],
                    'as_of':row['recorded_at'],'visibility':row.get('visibility','unknown')},
                    W.digest(row),'project:'+identity,row['recorded_at'],provenance=JOURNAL_PROVENANCE[row['provenance']])
    status='published' if any(x['changes']['result']=='published' for x in publications.values()) else 'blocked' if any(s['state']=='blocked' and not s.get('optional') for s in data['steps']) else 'ready_for_review' if any(a.get('file') for a in data['artifacts'].values()) else 'selected'
    h=hashlib.sha256(project.read_bytes()).hexdigest()
    changes={'title':data.get('project',{}).get('goal',identity)[:400],'status':status,
             'blockers':[s.get('evidence','')[:400] for s in data['steps'] if s['state']=='blocked' and not s.get('optional')][:40],
             'production_authorized':False}
    current.append(base(identity,'project',changes,h,'project:'+identity,provenance='retained_record'))
    return current+list(publications.values())

def export_project(project,root,identity,projection='project'):
    project=Path(project);P=runpy.run_path(str(BASE/'project.py'))
    with P['locked'](project):
        return W.export_delta(root,'framewright',project_items(project,identity,projection))

def enable(project,root,identity,projection):
    project=Path(project);W.key(identity);project_items(project,identity,projection);W.state(root,'framewright')
    W.atomic(project.parent/'radar-auto.json',dict(version=2,enabled=True,exchange_root=str(Path(root).absolute()),
             project_id=identity,projection=projection))
