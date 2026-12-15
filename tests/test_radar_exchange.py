"""Synthetic exchange behaviour; no live project/API/scheduler mutations."""
import importlib.util
import sys
from pathlib import Path
import tempfile
import unittest
SCRIPTS = Path(__file__).resolve().parents[1] / 'skills/video-production-router/scripts'
sys.path.insert(0, str(SCRIPTS))
import radar_wire as wire


def setUpModule():
    # Keep macOS /var symlinks out of synthetic exchange roots.
    old = tempfile.tempdir
    tempfile.tempdir = str(Path(tempfile.gettempdir()).resolve())
    unittest.addModuleCleanup(setattr, tempfile, "tempdir", old)


class WireTest(unittest.TestCase):
    def test_retry_after_commit_does_not_apply_twice(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            msg = wire.message('idea_menu', 'radar', 'menu:fixture', 'a'*64, 1,
                               '2026-11-05T12:00:00+00:00', {'fixture': True})
            calls=[]
            def apply(state, message):
                calls.append(message['message_id']);state['count']=state.get('count',0)+1
                return 'applied','stored'
            first=wire.receive(root,'framewright',msg,apply)
            second=wire.receive(root,'framewright',msg,apply)
            self.assertEqual(first['result'],'applied')
            self.assertEqual(second['result'],'duplicate')
            self.assertEqual(len(calls),1)
            self.assertEqual(wire.state(root,'framewright')['data']['count'],1)


class StudioAdapterTest(unittest.TestCase):
    def test_menu_import_does_not_create_production(self):
        import radar_exchange as studio
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)
            msg=wire.message('idea_menu','radar','menu:fixture','a'*64,0,
                 '2026-11-05T12:00:00+00:00',{'packet_sha256':'a'*64,'as_of':'2026-11-05','ideas':[{'id':'idea-1','title':'A question','question':'Why?','hypothesis':'May help','format':'horizontal','sources':[],'constraints':[]} ]})
            result=wire.receive(root,'framewright',msg,studio.apply_message)
            self.assertEqual(result['result'],'applied')
            self.assertEqual(list(wire.state(root,'framewright')['data']['menus']),['a'*64])
            self.assertFalse(list(root.rglob('project.json')))

class TransportFailureTest(unittest.TestCase):
    def msg(self):return wire.message('idea_menu','radar','fixture','a'*64,0,'2026-11-05T12:00:00+00:00',{'safe':True})
    def test_corruption_is_rejected_without_application(self):
        with tempfile.TemporaryDirectory() as t:
            msg=self.msg();msg['payload']['safe']=False
            result=wire.receive(Path(t),'framewright',msg,lambda *_:self.fail('Must not apply'))
            self.assertEqual(result['result'],'rejected');self.assertFalse(wire.state(Path(t),'framewright')['processed'])
    def test_retry_after_ack_failure_applies_once(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);calls=[]
            def apply(data,_):calls.append(1);data['n']=1;return 'applied','one'
            with patch.object(wire,'publish',side_effect=OSError('synthetic ack failure')):
                with self.assertRaises(OSError):wire.receive(root,'framewright',self.msg(),apply)
            self.assertEqual(wire.receive(root,'framewright',self.msg(),apply)['result'],'duplicate');self.assertEqual(calls,[1])
    def test_pending_cannot_partially_mutate_or_block_retry(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)
            def pending(data,_):data['bad']=1;return 'pending','dependency absent'
            self.assertEqual(wire.receive(root,'framewright',self.msg(),pending)['result'],'pending')
            self.assertNotIn('bad',wire.state(root,'framewright')['data'])
            self.assertEqual(wire.receive(root,'framewright',self.msg(),lambda d,m:('applied','now present'))['result'],'applied')
    def test_missing_volume_creates_no_tree(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)/'absent-volume'/'exchange'
            with self.assertRaises(ValueError):wire.publish(root,'radar',self.msg())
            self.assertFalse(root.exists())
    def test_unknown_version_rejected(self):
        with tempfile.TemporaryDirectory() as t:
            row=self.msg();row['schema_version']='future/v9';self.assertEqual(wire.receive(Path(t),'framewright',row,lambda *_:self.fail())['result'],'rejected')
    def test_symlink_root_rejected(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);(root/'link').symlink_to(root,target_is_directory=True)
            with self.assertRaises(ValueError):wire.publish(root/'link','radar',self.msg())
    def test_status_read_does_not_initialise_folders(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);self.assertEqual(wire.state(root,'framewright')['data'],{});self.assertEqual(list(root.iterdir()),[])
    def test_receipts_do_not_generate_receipt_loops(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);msg=self.msg();wire.publish(root,'radar',msg);wire.receive(root,'framewright',msg,lambda *_:('applied','yes'))
            ack=wire.read(next((root/'framewright/outbox').glob('*.json')))
            self.assertEqual(wire.receive(root,'radar',ack,lambda *_:self.fail())['result'],'applied')
            self.assertEqual(len(list((root/'radar/outbox').glob('*.json'))),1)

class StudioWorkflowTest(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name);self.exchange=self.root/'exchange';self.exchange.mkdir();self.project=self.root/'film'/'project.json';self.project.parent.mkdir()
        import json,hashlib
        def oldhash(v):return hashlib.sha256(json.dumps(v,sort_keys=True,ensure_ascii=True).encode()).hexdigest()
        d={'schema_version':2,'project':{'goal':'fixture'},'brief':{'blocks':[]},'plan':{'blocks':[]},'production_packet':'fixture','inputs':{},'artifacts':{},'steps':[],'journal':[],'history':[],'planning_sources':{}}
        for name,key in [('brief','brief_sha256'),('plan','plan_sha256'),('production_packet','packet_sha256'),('journal','journal_sha256')]:d[key]=oldhash(d[name])
        self.project.write_text(json.dumps(d));self.original=self.project.read_bytes()
        self.idea={'id':'idea-1','title':'A question','question':'Why?','hypothesis':'May help','format':'horizontal','sources':[],'constraints':[]}
        payload={'packet_sha256':'a'*64,'as_of':'2026-11-05','ideas':[self.idea]};self.menu=wire.message('idea_menu','radar','menu:fixture','a'*64,0,'2026-11-05T12:00:00+00:00',payload)
        import radar_exchange as studio
        self.studio=studio;wire.receive(self.exchange,'framewright',self.menu,studio.apply_message)
    def select(self,**kwargs):return self.studio.select(self.project,self.exchange,'framewright:fixture','a'*64,'idea-1','retrospective_observation',owner_approved=True,**kwargs)
    def test_selection_freezes_card_and_leaves_project_bytes_unchanged(self):
        import json
        msg=self.select();self.assertEqual(self.project.read_bytes(),self.original)
        self.assertEqual(json.loads((self.project.parent/'radar-link.json').read_text())['frozen_idea'],self.idea)
        self.assertEqual(self.select()['message_id'],msg['message_id'])
        second=dict(self.idea,title='Changed title');new=wire.message('idea_menu','radar','menu:new','b'*64,0,'2026-11-06T12:00:00+00:00',{'packet_sha256':'b'*64,'as_of':'2026-11-06','ideas':[second]});wire.receive(self.exchange,'framewright',new,self.studio.apply_message)
        self.assertEqual(json.loads((self.project.parent/'radar-link.json').read_text())['frozen_idea'],self.idea)
    def test_selection_requires_owner_and_known_card(self):
        with self.assertRaises(ValueError):self.studio.select(self.project,self.exchange,'framewright:fixture','a'*64,'idea-1','retrospective_observation')
        with self.assertRaises(ValueError):self.studio.select(self.project,self.exchange,'framewright:fixture','a'*64,'absent','retrospective_observation',owner_approved=True)
        self.assertFalse((self.project.parent/'radar-link.json').exists())
    def test_unchanged_status_exports_have_same_identity(self):
        self.select();a=self.studio.export_status(self.project,self.exchange);b=self.studio.export_status(self.project,self.exchange)
        self.assertEqual(a['message_id'],b['message_id']);self.assertEqual(a['payload']['status'],'selected');self.assertFalse(a['payload']['publications'])
    def metrics(self,**changes):
        p=dict(project_id='framewright:fixture',video_id='abcdefghijk',channel_id='UC'+'a'*22,as_of='2026-11-14T12:00:00+00:00',published_at='2026-11-05T12:00:00+00:00',period_start='2026-11-06',period_end='2026-11-12',timezone='America/Los_Angeles',window='calendar_report',availability='REPORTED',metrics={'views':5,'average_view_duration_seconds':None,'average_percentage_viewed':None,'impressions_ctr_percent':None,'estimated_revenue':None},currency=None,source_sha256='c'*64,source_kind='retained_youtube_api',report_label='videos_7d');p.update(changes);return p
    def test_nullable_metrics_and_channel_identity(self):
        self.select();folder=wire.directory(self.exchange,'framewright');s=wire.state(self.exchange,'framewright');s['data']['expected_channel']='UC'+'a'*22;s['data']['publications']={'framewright:fixture':[{'video_id':'abcdefghijk'}]};wire.atomic(folder/'state.json',s)
        payload=self.metrics();msg=wire.message('analytics_snapshot','radar','framewright:fixture','c'*64,0,payload['as_of'],payload)
        self.assertEqual(wire.receive(self.exchange,'framewright',msg,self.studio.apply_message)['result'],'applied')
        stored=wire.state(self.exchange,'framewright')['data']['analytics'][msg['message_id']];self.assertIsNone(stored['metrics']['estimated_revenue'])
        wrong=self.metrics(channel_id='UC'+'z'*22);row=wire.message('analytics_snapshot','radar','framewright:fixture','d'*64,1,wrong['as_of'],wrong)
        self.assertEqual(wire.receive(self.exchange,'framewright',row,self.studio.apply_message)['result'],'rejected')
    def test_synthetic_analytics_cannot_enter_live_state(self):
        self.select();p=self.metrics(source_kind='synthetic_fixture');row=wire.message('analytics_snapshot','radar','framewright:fixture','c'*64,0,p['as_of'],p)
        self.assertEqual(wire.receive(self.exchange,'framewright',row,self.studio.apply_message)['result'],'rejected')
    def test_zero_revenue_requires_currency_and_unavailable_is_not_zero(self):
        p=self.metrics();p['metrics']['estimated_revenue']=0
        with self.assertRaises(ValueError):wire.analytics_payload(p)
        p['currency']='EUR';wire.analytics_payload(p)
        p['availability']='ACCESS_FAILED'
        with self.assertRaises(ValueError):wire.analytics_payload(p)

    def test_project_identity_cannot_be_reused_at_another_path(self):
        self.select()
        other=self.project.parent/'other';other.mkdir();project=other/'project.json';project.write_bytes(self.original)
        with self.assertRaises(ValueError):self.studio.select(project,self.exchange,'framewright:fixture','a'*64,'idea-1','retrospective_observation',owner_approved=True)
        self.assertFalse((other/'radar-link.json').exists())
    def test_prospective_requires_attestation_and_fresh_sources(self):
        with self.assertRaises(ValueError):self.studio.select(self.project,self.exchange,'framewright:fixture','a'*64,'idea-1','prospective_hypothesis',owner_approved=True)
        self.idea['sources']=[{'url':'https://example.com','checked_at':'2026-10-01T12:00:00+00:00','supports':'fixture'}]
        folder=wire.directory(self.exchange,'framewright');state=wire.state(self.exchange,'framewright');state['data']['menus']['a'*64]['ideas']=[self.idea];wire.atomic(folder/'state.json',state)
        with self.assertRaises(ValueError):self.studio.select(self.project,self.exchange,'framewright:fixture','a'*64,'idea-1','prospective_hypothesis',owner_approved=True,before_production=True,now='2026-11-05T12:00:00+00:00')

class StaleDependencyTest(unittest.TestCase):
    setUp=StudioWorkflowTest.setUp
    select=StudioWorkflowTest.select
    def test_stale_dependency_cannot_export_acceptance_or_publication(self):
        import json,copy,runpy
        from unittest.mock import patch
        self.select();d=json.loads(self.project.read_text())
        out={'path':'final.mp4','sha256':'b'*64,'bytes':1};old={'path':'source.png','sha256':'c'*64,'bytes':1};new={**old,'sha256':'d'*64}
        d['inputs']={'source':new};d['artifacts']={'final':{'file':out}}
        for i,(kind,result) in enumerate([('creative','accepted'),('listening','accepted'),('publication','published')]):
            d['journal'].append(dict(id='e'+str(i),subject='output:final',kind=kind,topic=kind,result=result,pins={'output:final':out,'input:source':old},url='https://youtu.be/abcdefghijk',provenance='owner_report',recorded_at='2026-11-05T12:00:00+00:00'))
        J=runpy.run_path(str(SCRIPTS/'journal.py'));self.assertEqual(len(J['project'](d,{})['stale']),3)
        with patch.object(self.studio,'project_data',return_value=d):row=self.studio.export_status(self.project,self.exchange)
        self.assertEqual(row['payload']['status'],'ready_for_review');self.assertFalse(row['payload']['outputs'][0]['accepted']);self.assertFalse(row['payload']['publications'])

class PublicationIdentityTest(unittest.TestCase):
    def test_publication_url_must_identify_same_video(self):
        p=dict(project_id='fixture',radar_idea_id='idea',research_revision='a'*64,source_journal_sha256='b'*64,status='published',outputs=[dict(id='final',sha256='c'*64,bytes=1,accepted=True)],publications=[dict(platform='youtube',video_id='abcdefghijk',url='https://youtu.be/zzzzzzzzzzz',output_id='final',receipt_id='e1',provenance='owner_report',recorded_at='2026-11-05T12:00:00+00:00',master_sha256='c'*64)])
        with self.assertRaises(ValueError):wire.status_payload(p)

class GitHubFollowupTest(unittest.TestCase):
    setUp=StudioWorkflowTest.setUp
    select=StudioWorkflowTest.select
    def test_unrelated_review_topic_cannot_erase_rejection(self):
        import json
        from unittest.mock import patch
        self.select();d=json.loads(self.project.read_text());pin={'path':'final.mp4','sha256':'b'*64,'bytes':1};d['artifacts']={'final':{'file':pin}}
        for i,(kind,topic,result) in enumerate([('creative','facts','rejected'),('creative','style','accepted'),('listening','audio','accepted')]):
            d['journal'].append(dict(id='e'+str(i),subject='output:final',kind=kind,topic=topic,result=result,pins={'output:final':pin}))
        with patch.object(self.studio,'project_data',return_value=d):row=self.studio.export_status(self.project,self.exchange)
        self.assertFalse(row['payload']['outputs'][0]['accepted']);self.assertEqual(row['payload']['status'],'ready_for_review')
    def test_snapshot_read_holds_the_actual_project_writer_lock(self):
        import runpy,json
        from unittest.mock import patch
        self.select();P=runpy.run_path(str(SCRIPTS/'project.py'));d=json.loads(self.project.read_text())
        def snapshot(path):
            with self.assertRaises(ValueError):
                with P['locked'](path):pass
            return d
        with patch.object(self.studio,'project_data',side_effect=snapshot):self.studio.export_status(self.project,self.exchange)
    def test_null_timestamp_peer_does_not_block_valid_menu_or_status(self):
        import json
        self.select();good=self.menu.copy();bad={**good,'occurred_at':None}
        folder=wire.directory(self.exchange,'radar')/'outbox'
        (folder/(bad['message_id']+'.json')).write_text(json.dumps(bad))
        other={**self.menu['payload'],'packet_sha256':'f'*64};msg=wire.message('idea_menu','radar','menu:other','f'*64,0,'2026-11-05T12:00:00+00:00',other);wire.publish(self.exchange,'radar',msg)
        results=wire.drain(self.exchange,'framewright',self.studio.apply_message)
        self.assertIn('rejected',[r['result'] for r in results]);self.assertIn('f'*64,wire.state(self.exchange,'framewright')['data']['menus'])
        row=self.studio.export_status(self.project,self.exchange);self.assertEqual(row['kind'],'production_status')

class RecoveryFollowupTest(unittest.TestCase):
    setUp=StudioWorkflowTest.setUp
    select=StudioWorkflowTest.select
    def test_stale_topic_is_not_removed_from_required_acceptance(self):
        import json
        from unittest.mock import patch
        self.select();d=json.loads(self.project.read_text());out={'path':'final.mp4','sha256':'b'*64,'bytes':1};old={'path':'voice.wav','sha256':'c'*64,'bytes':1};d['inputs']={'voice':{**old,'sha256':'d'*64}};d['artifacts']={'final':{'file':out}}
        for i,(kind,topic,result) in enumerate([('creative','facts','rejected'),('creative','style','accepted'),('listening','audio','accepted')]):
            pins={'output:final':out}
            if i==0:pins['input:voice']=old
            d['journal'].append(dict(id='e'+str(i),subject='output:final',kind=kind,topic=topic,result=result,pins=pins))
        with patch.object(self.studio,'project_data',return_value=d):row=self.studio.export_status(self.project,self.exchange)
        self.assertFalse(row['payload']['outputs'][0]['accepted'])
    def test_invalid_receipt_does_not_prevent_next_checkpoint_export(self):
        self.select();row=wire.message('receipt','radar','ack:fixture','e'*64,0,'2026-11-05T12:00:00+00:00',{});wire.publish(self.exchange,'radar',row)
        results=wire.drain(self.exchange,'framewright',self.studio.apply_message);self.assertEqual(results[0]['result'],'rejected')
        self.assertEqual(self.studio.export_status(self.project,self.exchange)['kind'],'production_status')
    def test_frozen_prospective_retry_ignores_new_selection_freshness(self):
        from unittest.mock import patch
        args=(self.project,self.exchange,'framewright:fixture','a'*64,'idea-1','prospective_hypothesis')
        with patch.object(wire,'publish',side_effect=OSError('outbox unavailable')):
            with self.assertRaises(OSError):self.studio.select(*args,owner_approved=True,before_production=True,now='2026-11-05T12:00:00+00:00')
        row=self.studio.select(*args,owner_approved=True,now='2026-11-10T12:00:00+00:00')
        self.assertEqual(row['payload']['selected_at'],'2026-11-05T12:00:00+00:00')

if __name__=='__main__':unittest.main()


class BoundedDeltaRecoveryTest(unittest.TestCase):
    def test_delivered_files_do_not_block_a_new_message(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)
            old=[]
            for n in range(251):
                row=wire.message('idea_menu','radar',f'old-{n}','a'*64,0,
                                 '2026-12-02T10:00:00+00:00',{'fixture':n})
                wire.publish(root,'radar',row);old.append(row)
            st=wire.state(root,'framewright')
            st['processed']={x['message_id']:{'kind':x['kind'],'revision':x['source_revision'],'occurred_at':x['occurred_at']} for x in old}
            wire.atomic(wire.directory(root,'framewright')/'state.json',st)
            newest=wire.message('idea_menu','radar','newest','b'*64,1,
                                '2026-12-02T11:00:00+00:00',{'new':True})
            wire.publish(root,'radar',newest)
            calls=[]
            def apply(data,row):
                calls.append(row['entity_key']);return 'applied','stored'
            outcomes=wire.drain(root,'framewright',apply)
            self.assertIn('newest',calls)
            self.assertLessEqual(len(outcomes),250)


class StudioDeltaContractTest(unittest.TestCase):
    def item(self,**changes):
        return {'entity_type':'project','entity_id':'zero','authority':'owner_decision',
                'provenance':'owner_report','changed_at':None,'source_ref':'studio:profile',
                'source_sha256':'c'*64,'changes':{'status':'paused',**changes}}
    def test_v2_delta_retries_keep_pause_and_do_not_create_a_project(self):
        import radar_exchange as studio
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)
            wire.export_delta(root,'radar',[self.item()])
            outcomes=wire.drain(root,'framewright',studio.apply_message)
            self.assertTrue(any(x['result']=='applied' for x in outcomes))
            wire.export_delta(root,'radar',[self.item()])
            wire.drain(root,'framewright',studio.apply_message)
            data=wire.state(root,'framewright')['data']
            self.assertEqual(data['studio_inbox']['project:zero']['changes']['status'],'paused')
            self.assertFalse(list(root.rglob('project.json')))
    def test_proposal_cannot_claim_an_agreed_order_or_contain_mail(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);item=self.item(status='agreed');item['authority']='proposal'
            with self.assertRaises(ValueError):wire.export_delta(root,'radar',[item])
            item=self.item();item['changes']['email_body']='secret mail'
            with self.assertRaises(ValueError):wire.export_delta(root,'radar',[item])


class RecoverableArchiveTest(unittest.TestCase):
    def test_confirmed_original_and_late_receipt_survive_archival(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)
            row=wire.message('idea_menu','radar','fixture','a'*64,0,'2026-12-02T10:00:00+00:00',{'fixture':True})
            wire.publish(root,'radar',row)
            wire.receive(root,'framewright',row,lambda data,r:('applied','stored'))
            marker=wire.state(root,'framewright')['processed'].copy()
            plan=wire.archive_delivered(root,'radar','confirmed',apply=False)
            self.assertEqual(len(plan['confirmed_files']),1)
            wire.archive_delivered(root,'radar','confirmed',apply=True)
            ack=wire.read(next((root/'framewright/outbox').glob('*.json')))
            self.assertEqual(wire.receive(root,'radar',ack,lambda d,r:('rejected','unused'))['result'],'applied')
            self.assertEqual(wire.outbound(root,'radar',row['message_id']),row)
            self.assertEqual(wire.state(root,'framewright')['processed'],marker)
            self.assertEqual(wire.archive_delivered(root,'radar','confirmed',apply=True)['moved'],0)

    def test_unconfirmed_message_is_not_archived(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);row=wire.message('idea_menu','radar','pending','a'*64,0,'2026-12-02T10:00:00+00:00',{})
            path=wire.publish(root,'radar',row)
            self.assertEqual(wire.archive_delivered(root,'radar','confirmed',apply=True)['moved'],0)
            self.assertTrue(path.exists())


class StudioDeltaGuardsTest(StudioDeltaContractTest):
    def test_new_source_file_hash_alone_does_not_duplicate_a_grant(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);item=self.item()
            wire.export_delta(root,'radar',[item])
            item['source_sha256']='d'*64
            again=wire.export_delta(root,'radar',[item])
            self.assertEqual(again['result'],'unchanged')
            self.assertEqual(len(list((root/'radar/outbox').glob('*.json'))),1)

    def test_conflicting_same_revision_does_not_change_received_state(self):
        import radar_exchange as studio
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);wire.export_delta(root,'radar',[self.item()])
            first=wire.read(next((root/'radar/outbox').glob('*.json')))
            wire.receive(root,'framewright',first,studio.apply_message)
            changed=__import__('copy').deepcopy(first['payload'])
            c=changed['changes'][0];c['changes']['status']='active';c.pop('change_id');c['change_id']=wire.digest(c)
            row=wire.message('studio_delta','radar','conflict',wire.digest(changed),1,first['occurred_at'],changed)
            self.assertEqual(wire.receive(root,'framewright',row,studio.apply_message)['result'],'rejected')
            self.assertEqual(wire.state(root,'framewright')['data']['studio_inbox']['project:zero']['changes']['status'],'paused')

    def test_transport_never_changes_a_credit_ledger(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);s=wire.state(root,'framewright');s['data']['credit_ledger']={'remaining':7}
            wire.atomic(wire.directory(root,'framewright')/'state.json',s)
            wire.export_delta(root,'radar',[self.item()]);wire.drain(root,'framewright',wire.apply_delta)
            self.assertEqual(wire.state(root,'framewright')['data']['credit_ledger'],{'remaining':7})

    def test_old_metric_cannot_claim_current_availability(self):
        item=self.item();item.update(entity_type='metrics_reference',changes={'platform':'youtube',
            'period_start':'2000-01-01','period_end':'2000-01-07','as_of':'2000-01-08T00:00:00+00:00',
            'timezone':'America/Los_Angeles','availability':'current'})
        with self.assertRaises(ValueError):wire.studio_spec(item)

    def test_new_envelope_is_not_accepted_under_old_version(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);wire.export_delta(root,'radar',[self.item()])
            row=wire.read(next((root/'radar/outbox').glob('*.json')))
            row['schema_version']=wire.VERSION
            with self.assertRaises(ValueError):wire.validate(row)


class PendingFairnessTest(unittest.TestCase):
    def test_pending_batch_does_not_starve_later_messages(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);calls=[]
            for n in range(260):
                row=wire.message('idea_menu','radar',f'pending-{n}','a'*64,0,'2026-12-02T10:00:00+00:00',{'n':n})
                wire.publish(root,'radar',row)
            def apply(data,row):
                calls.append(row['entity_key']);return 'pending','await owner'
            wire.drain(root,'framewright',apply);wire.drain(root,'framewright',apply)
            self.assertEqual(len(set(calls)),260)
            self.assertEqual(wire.state(root,'framewright')['processed'],{})


class StudioConflictPrivacyTest(StudioDeltaContractTest):
    def test_conflicting_local_assertion_waits_without_overwriting(self):
        import radar_exchange as studio
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)
            wire.export_delta(root,'framewright',[self.item()])
            wire.export_delta(root,'radar',[self.item(status='active')])
            outcomes=wire.drain(root,'framewright',studio.apply_message)
            self.assertTrue(any(x['result']=='pending' for x in outcomes))
            self.assertNotIn('project:zero',wire.state(root,'framewright')['data'].get('studio_inbox',{}))

    def test_tokens_and_mail_addresses_do_not_cross_in_text(self):
        for value in ['someone@example.test','access_token=very-private-value-123456']:
            with tempfile.TemporaryDirectory() as t:
                item=self.item(next_step=value)
                with self.assertRaises(ValueError):wire.export_delta(Path(t),'radar',[item])


class ReceiptDeliveryRecoveryTest(unittest.TestCase):
    def test_two_failed_ack_publications_recover_without_reapplying(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);calls=[]
            row=wire.message('idea_menu','radar','fixture','a'*64,0,'2026-12-02T10:00:00+00:00',{'fixture':True})
            wire.publish(root,'radar',row)
            def apply(data,row):
                calls.append(row['message_id']);return 'applied','stored'
            with patch.object(wire,'publish',side_effect=OSError('outbox unavailable')):
                for _ in range(2):
                    with self.assertRaises(OSError):wire.receive(root,'framewright',row,apply)
            self.assertEqual(list((root/'framewright/outbox').glob('*.json')),[])
            outcomes=wire.drain(root,'framewright',apply)
            self.assertEqual([x['result'] for x in outcomes],['duplicate'])
            self.assertEqual(calls,[row['message_id']])
            ack=wire.read(next((root/'framewright/outbox').glob('*.json')))
            self.assertEqual(wire.receive(root,'radar',ack,apply)['result'],'applied')
            wire.archive_delivered(root,'framewright','confirmed',apply=True)
            self.assertEqual(wire.drain(root,'framewright',apply),[])


class LegacyArchiveRetryTest(unittest.TestCase):
    setUp=StudioWorkflowTest.setUp
    select=StudioWorkflowTest.select
    def test_unchanged_legacy_export_can_be_archived_twice(self):
        self.select()
        first=self.studio.export_status(self.project,self.exchange)
        wire.receive(self.exchange,'radar',first,lambda data,row:('applied','stored'))
        wire.archive_delivered(self.exchange,'framewright','confirmed',apply=True)
        second=self.studio.export_status(self.project,self.exchange)
        self.assertEqual(first,second)
        wire.archive_delivered(self.exchange,'framewright','confirmed',apply=True)
        self.assertFalse((self.exchange/'framewright/outbox'/(first['message_id']+'.json')).exists())
        self.assertEqual(wire.outbound(self.exchange,'framewright',first['message_id']),first)
        self.assertEqual(wire.archive_delivered(self.exchange,'framewright','confirmed',apply=True)['moved'],0)


    def test_conflicting_active_archive_bytes_are_not_deleted(self):
        import json
        self.select();first=self.studio.export_status(self.project,self.exchange)
        wire.receive(self.exchange,'radar',first,lambda data,row:('applied','stored'))
        wire.archive_delivered(self.exchange,'framewright','confirmed',apply=True)
        self.studio.export_status(self.project,self.exchange)
        active=self.exchange/'framewright/outbox'/(first['message_id']+'.json')
        active.write_text(json.dumps(first,indent=1));before=active.read_bytes()
        with self.assertRaises(ValueError):
            wire.archive_delivered(self.exchange,'framewright','confirmed',apply=True)
        self.assertEqual(active.read_bytes(),before)
        self.assertTrue((self.exchange/'framewright/archive/confirmed'/active.name).exists())
