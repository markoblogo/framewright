import json,sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'skills/video-production-router/scripts'))
import radar_auto as A

def setUpModule():
    # Keep macOS /var symlinks out of synthetic exchange roots.
    old = tempfile.tempdir
    tempfile.tempdir = str(Path(tempfile.gettempdir()).resolve())
    unittest.addModuleCleanup(setattr, tempfile, "tempdir", old)


class AutoCheckpointTest(unittest.TestCase):
    def test_default_checkpoint_is_disabled(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'project.json';p.write_text('{}')
            self.assertEqual(A.checkpoint(p)['result'],'disabled')
            self.assertEqual(sorted(x.name for x in p.parent.iterdir()),['project.json'])
    def test_missing_exchange_does_not_break_saved_project_or_create_fallback(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);p=root/'project.json';p.write_text('{}');missing=root/'unmounted'/'exchange'
            (root/'radar-auto.json').write_text(json.dumps({'version':1,'enabled':True,'exchange_root':str(missing)}))
            self.assertEqual(A.checkpoint(p)['result'],'pending');self.assertFalse(missing.exists());self.assertEqual(p.read_text(),'{}')

class RealCheckpointTest(unittest.TestCase):
    from test_radar_exchange import StudioWorkflowTest as _Fixture
    setUp=_Fixture.setUp
    select=_Fixture.select
    def test_linked_checkpoint_publishes_stable_status_without_touching_project(self):
        self.select();before=self.project.read_bytes();A.enable(self.project,self.exchange)
        one=A.checkpoint(self.project);two=A.checkpoint(self.project)
        self.assertEqual(one['result'],'synced');self.assertEqual(one['message_id'],two['message_id']);self.assertEqual(self.project.read_bytes(),before)
    def test_saved_cli_checkpoint_triggers_enabled_exchange(self):
        import subprocess
        self.select();A.enable(self.project,self.exchange)
        result=subprocess.run([sys.executable,str(Path(A.__file__).parent/'project.py'),'describe',str(self.project),'--goal','Changed fixture','--note','test'],text=True,capture_output=True)
        self.assertEqual(result.returncode,0,result.stderr);self.assertIn('Radar exchange: synced',result.stdout)

    def test_malformed_optional_config_cannot_fail_saved_checkpoint(self):
        import subprocess
        self.select();(self.project.parent/'radar-auto.json').write_text('[]')
        result=subprocess.run([sys.executable,str(Path(A.__file__).parent/'project.py'),'describe',str(self.project),'--goal','Saved despite optional config','--note','test'],text=True,capture_output=True)
        self.assertEqual(result.returncode,0,result.stderr);self.assertIn('Saved checkpoint:',result.stdout);self.assertIn('pending',result.stdout)
        self.assertEqual(json.loads(self.project.read_text())['project']['goal'],'Saved despite optional config')


class StudioCheckpointTest(unittest.TestCase):
    from test_radar_exchange import StudioWorkflowTest as _Fixture
    setUp=_Fixture.setUp
    def test_studio_config_needs_no_radar_idea_and_preserves_project(self):
        import radar_studio
        radar_studio.enable(self.project,self.exchange,'own-film','project')
        before=self.project.read_bytes()
        result=A.checkpoint(self.project)
        self.assertEqual(result['result'],'synced')
        self.assertEqual(before,self.project.read_bytes())
        self.assertFalse((self.project.parent/'radar-link.json').exists())
    def test_unmounted_studio_exchange_is_pending_without_fallback(self):
        import radar_studio
        missing=self.root/'missing'/'exchange'
        config={'version':2,'enabled':True,'exchange_root':str(missing),'project_id':'own-film','projection':'project'}
        (self.project.parent/'radar-auto.json').write_text(json.dumps(config))
        before=self.project.read_bytes()
        self.assertEqual(A.checkpoint(self.project)['result'],'pending')
        self.assertEqual(before,self.project.read_bytes())
        self.assertFalse(missing.exists())


class ManagementSelectionTest(unittest.TestCase):
    from test_radar_exchange import StudioWorkflowTest as _Fixture
    setUp=_Fixture.setUp
    def test_only_selected_work_is_exported_not_a_closed_catalogue(self):
        import subprocess,radar_studio
        profile=self.project.parent/'management.json'
        work=lambda identity,status:dict(id=identity,title=identity,category='own_production',status=status,priority=2,
                   next_step='Wait for owner',blockers=[],budgets=[])
        profile.write_text(json.dumps({'schema_version':1,'updated_at':'2026-12-02T10:00:00+00:00',
          'services':[],'work':[work('current','paused'),work('old','done')],
          'exchange_selection':{'project_ids':['current'],'relationship_ids':[],'service_ids':[],'include_costs':False}}))
        result=subprocess.run([sys.executable,str(Path(A.__file__).parent/'project.py'),'retain',str(self.project),
              'studio-management',str(profile),'--input'],capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr)
        items=radar_studio.project_items(self.project,'studio','management')
        self.assertEqual([x['entity_id'] for x in items],['current'])
        self.assertEqual(items[0]['changes']['status'],'paused')


class StudioEvidenceProjectionTest(unittest.TestCase):
    from test_radar_exchange import StudioWorkflowTest as _Fixture
    setUp=_Fixture.setUp

    def cli(self,*args):
        import subprocess
        result=subprocess.run([sys.executable,str(Path(A.__file__).parent/'project.py'),*map(str,args)],capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr)

    def test_every_journal_provenance_exports_publication_without_authority_upgrade(self):
        import journal,radar_studio
        master=self.project.parent/'master.txt';master.write_text('retained master fixture')
        self.cli('asset',self.project,'film','--kind','video-export')
        self.cli('retain',self.project,'film',master)
        for provenance in sorted(journal.PROVENANCE):
            with self.subTest(provenance=provenance):
                self.cli('observe',self.project,'output:film','--kind','publication','--result','published',
                         '--actor','fixture','--provenance',provenance,'--note','Observed upload',
                         '--url','https://youtu.be/ABCDEFGHIJK','--visibility','public')
                before=self.project.read_bytes()
                items=radar_studio.project_items(self.project,'own-film')
                self.assertEqual(items[0]['changes']['status'],'published')
                publication=items[1]
                self.assertEqual(publication['changes']['video_id'],'ABCDEFGHIJK')
                self.assertEqual(publication['authority'],'observation')
                expected=provenance if provenance in {'owner_report','operator_observation'} else 'retained_record'
                self.assertEqual(publication['provenance'],expected)
                self.assertTrue(radar_studio.export_project(self.project,self.exchange,'own-film'))
                self.assertEqual(self.project.read_bytes(),before)

    def test_selected_usage_preserves_supplier_and_ledger_without_exporting_reservations(self):
        import costs,radar_studio
        profile=self.project.parent/'management.json'
        def retain_profile(include):
            profile.write_text(json.dumps({'schema_version':1,'services':[
                {'id':'google-flow','name':'Google Flow'},
                {'id':'one','name':'Shared'}, {'id':'two','name':'Shared'}], 'work':[],
                'exchange_selection':{'project_ids':[],'relationship_ids':[],
                                      'service_ids':[],'include_costs':include}}))
            self.cli('retain',self.project,'studio-management',profile,'--input','--replace')
        retain_profile(True)
        events=[]
        for i,(kind,supplier) in enumerate([('usage','Google Flow'),('settle','google-flow'),
                                          ('usage','Other Supplier'),('usage','Shared'),('reserve','Google Flow')]):
            event=dict(id='cost-'+str(i),kind=kind,supplier=supplier,amount='2',unit='credits',
                       operation='op-'+str(i),category='test',basis='fixture',provenance='owner_report',
                       recorded_at='2026-12-02T10:00:00+00:00')
            if kind=='settle':event['receipt']='receipt-1'
            costs.validate_event(event);events.append(event)
        data=json.loads(self.project.read_text())
        data['costs']={'schema':'framewright-project-costs-v1','events':events}
        data['costs_sha256']=costs.digest(data['costs'])
        self.project.write_text(json.dumps(data));before=self.project.read_bytes()
        items=radar_studio.project_items(self.project,'studio','management')
        self.assertEqual([x['changes']['service_id'] for x in items],
                         ['google-flow','google-flow','Other Supplier','Shared'])
        self.assertTrue(all(x['changes']['used_amount']=='2' for x in items))
        self.assertTrue(radar_studio.export_project(self.project,self.exchange,'studio','management'))
        self.assertEqual(self.project.read_bytes(),before)
        retain_profile(False)
        self.assertEqual(radar_studio.project_items(self.project,'studio','management'),[])


    def test_planned_output_is_not_review_ready_until_retained(self):
        import radar_studio
        self.cli('asset',self.project,'film','--kind','video-export')
        self.assertEqual(radar_studio.project_items(self.project,'own-film')[0]['changes']['status'],'selected')
        master=self.project.parent/'master.txt';master.write_text('retained master fixture')
        self.cli('retain',self.project,'film',master)
        self.assertEqual(radar_studio.project_items(self.project,'own-film')[0]['changes']['status'],'ready_for_review')

    def test_publication_aliases_coalesce_to_latest_removal(self):
        import radar_studio
        self.cli('asset',self.project,'film','--kind','video-export')
        master=self.project.parent/'master.txt';master.write_text('retained master fixture')
        self.cli('retain',self.project,'film',master)
        urls=['https://youtu.be/ABCDEFGHIJK','https://www.youtube.com/watch?v=ABCDEFGHIJK']
        for url,result in [(urls[0],'published'),(urls[1],'published'),(urls[0],'removed')]:
            self.cli('observe',self.project,'output:film','--kind','publication','--result',result,
                     '--actor','fixture','--provenance','owner_report','--note','Observed upload',
                     '--url',url,'--visibility','public')
            items=radar_studio.project_items(self.project,'own-film')
            self.assertEqual(len(items),2)
            self.assertEqual(items[1]['changes']['result'],result)
            self.assertEqual(items[1]['changes']['url'],url)
            self.assertEqual(items[0]['changes']['status'],'published' if result=='published' else 'ready_for_review')
            self.assertTrue(radar_studio.export_project(self.project,self.exchange,'own-film'))

    def test_credit_pool_identity_is_safe_and_stable_across_observations(self):
        import radar_studio,radar_wire
        profile=self.project.parent/'management.json'
        data={'schema_version':1,'services':[{'id':'vendor','pools':[
            {'id':'monthly','unit':'vendor/credits','opening_balance':'5',
             'observed_at':'2026-12-02T10:00:00+00:00'}]}],'work':[],
            'exchange_selection':{'project_ids':[],'relationship_ids':[],
                                  'service_ids':['vendor'],'include_costs':False}}
        ids=[]
        for balance in ['5','4']:
            data['services'][0]['pools'][0]['opening_balance']=balance
            profile.write_text(json.dumps(data))
            self.cli('retain',self.project,'studio-management',profile,'--input','--replace')
            items=radar_studio.project_items(self.project,'studio','management')
            self.assertEqual(len(items),1)
            radar_wire.key(items[0]['entity_id']);ids.append(items[0]['entity_id'])
            self.assertEqual(items[0]['changes']['unit'],'vendor/credits')
            self.assertEqual(items[0]['changes']['observed_balance'],balance)
            self.assertTrue(radar_studio.export_project(self.project,self.exchange,'studio','management'))
        self.assertEqual(ids[0],ids[1])


    def test_optional_publication_block_does_not_block_retained_output(self):
        import radar_studio
        self.cli('asset',self.project,'film','--kind','video-export')
        master=self.project.parent/'master.txt';master.write_text('retained master fixture')
        self.cli('retain',self.project,'film',master)
        self.cli('task',self.project,'publication','--label','Optional upload')
        self.cli('mark',self.project,'publication','--state','blocked','--evidence','Owner has not authorized upload')
        data=json.loads(self.project.read_text());data['steps'][0]['optional']=True
        self.project.write_text(json.dumps(data))
        item=radar_studio.project_items(self.project,'own-film')[0]
        self.assertEqual(item['changes']['status'],'ready_for_review')
        self.assertEqual(item['changes']['blockers'],[])
        data['steps'][0]['optional']=False;self.project.write_text(json.dumps(data))
        item=radar_studio.project_items(self.project,'own-film')[0]
        self.assertEqual(item['changes']['status'],'blocked')
        self.assertEqual(item['changes']['blockers'],['Owner has not authorized upload'])


    def test_usage_settlement_and_refund_update_one_operation_assertion(self):
        import costs,radar_studio,runpy
        profile=self.project.parent/'management.json'
        profile.write_text(json.dumps({'schema_version':1,'services':[{'id':'google-flow','name':'Google Flow'}],
            'work':[],'exchange_selection':{'project_ids':[],'relationship_ids':[],
                'service_ids':[],'include_costs':True}}))
        self.cli('retain',self.project,'studio-management',profile,'--input')
        data=json.loads(self.project.read_text());P=runpy.run_path(str(Path(A.__file__).parent/'project.py'))
        identities=[]
        for i,(kind,amount,expected) in enumerate([('usage','10','10'),('settle','8','8'),('adjust','-3','5')]):
            event=dict(id='event-'+str(i),kind=kind,supplier='Google Flow',amount=amount,unit='credits',
                operation='attempt-1',category='test',basis='fixture',provenance='owner_report')
            if kind in {'settle','adjust'}:event['receipt']='receipt-'+str(i)
            costs.record(data,event,P);self.project.write_text(json.dumps(data));before=self.project.read_bytes()
            items=radar_studio.project_items(self.project,'studio','management')
            self.assertEqual(len(items),1)
            self.assertEqual(items[0]['changes']['used_amount'],expected)
            self.assertEqual(items[0]['changes']['service_id'],'google-flow')
            identities.append(items[0]['entity_id'])
            self.assertTrue(radar_studio.export_project(self.project,self.exchange,'studio','management'))
            self.assertEqual(self.project.read_bytes(),before)
        self.assertEqual(len(set(identities)),1)

    def test_export_locks_source_until_wire_commit(self):
        import radar_studio,subprocess
        original=radar_studio.E.project_data;before=self.project.read_bytes()
        command=[sys.executable,str(Path(A.__file__).parent/'project.py'),'describe',str(self.project),
                 '--goal','New checkpoint','--note','Concurrent writer fixture']
        def read_during_writer_attempt(path):
            data=original(path)
            writer=subprocess.run(command,capture_output=True,text=True)
            self.assertNotEqual(writer.returncode,0)
            self.assertIn('Another writer',writer.stderr)
            return data
        with patch.object(radar_studio.E,'project_data',side_effect=read_during_writer_attempt):
            radar_studio.export_project(self.project,self.exchange,'own-film')
        self.assertEqual(self.project.read_bytes(),before)
        writer=subprocess.run(command,capture_output=True,text=True)
        self.assertEqual(writer.returncode,0,writer.stderr)
        radar_studio.export_project(self.project,self.exchange,'own-film')
        self.assertEqual(radar_studio.project_items(self.project,'own-film')[0]['changes']['title'],'New checkpoint')
