import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import visual_brief as vb


class VisualBrief(unittest.TestCase):
    def test_edit_decisions(self):
        for scene in vb.ROUTES:
            self.assertEqual(vb.shortlist(scene, [])['edit_check']['status'], 'inspect')
        self.assertEqual(vb.edit_check('state', {})['status'], 'missing')
        row = dict(edit=dict(cue='00:14', observation='Header hides the count', decision='keep'))
        self.assertEqual(vb.edit_check('data', row)['status'], 'recorded')
        issues = ['Prior use']
        self.assertEqual(vb.edit_check('data', row, issues)['missing'], ['rotation_note'])
        row['edit'].update(rotation_note='Same take for comparison', decision='revise')
        self.assertEqual(vb.edit_check('data', row, issues)['missing'], ['comparison', 'tradeoff'])
        row['edit'].update(comparison='A vs B, frames 1–150', tradeoff='Earlier dates removed')
        for choice in ('revise', 'revert'):
            row['edit']['decision'] = choice
            self.assertEqual(vb.edit_check('data', row, issues)['status'], 'recorded')
        row['edit']['decision'] = 'approved'
        self.assertEqual(vb.edit_check('data', row)['status'], 'review')

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for key in ['new', 'old']:
            (self.root/key).write_bytes(key.encode())
        (self.root/'index.json').write_text('{"assets":[{"id":"a","file":"new"}]}')
        (self.root/'retired-1.json').write_text('{"retired":[{"id":"b","file":"old"}]}')
        self.rows = [dict(cut=str(i), style='look'+str(i), clips=[], hashes=[],
                          people=[], locations=[], complete=True) for i in range(4)]
        self.plan = dict(self.rows[-1], clips=['new'], hashes=[vb.sha(self.root/'new')])

    def issues(self):
        return vb.assess(self.rows[:-1], self.plan, self.root)

    def test_fresh_and_changed(self):
        self.assertEqual(self.issues(), [])
        (self.root/'new').write_bytes(b'changed')
        self.assertTrue(self.issues())

    def test_intake_exclusions(self):
        self.assertEqual(vb.stock_exclusions(self.root)['retired'], ['b', 'old'])
        self.assertEqual(vb.stock_exclusions(self.root/'missing'), {'status': 'unknown'})

    def test_named_and_renamed_retired(self):
        self.plan.update(clips=['old'], hashes=[vb.sha(self.root/'old')])
        self.assertTrue(self.issues())
        self.plan['clips'] = ['local:renamed']
        self.assertTrue(self.issues())

    def test_history(self):
        for key in ['people','locations','hashes','style','clips']:
            h = self.rows[0].copy()
            if key in ['people','locations']:
                self.plan[key] = ['desk']
            self.rows[0][key] = self.plan[key]
            self.assertTrue(self.issues(), key)
            self.rows[0] = h
        self.assertTrue(vb.assess(self.rows[:2],self.plan,self.root))
        self.rows[0]['complete'] = False
        self.assertTrue(self.issues())

    def test_history_written_only_once(self):
        path = self.root/'rotation.json'
        path.write_text(json.dumps(self.rows[:-1]))
        vb.record(path, self.plan)
        with self.assertRaises(ValueError):
            vb.record(path, self.plan)
        self.assertEqual(len(vb.read(path)), 4)

    def test_real_cases_and_open_questions(self):
        for scene in vb.ROUTES:
            r = vb.shortlist(scene, [])
            self.assertGreaterEqual(len(r['options']), 2)
            self.assertTrue(r['test'])
            for item in r['options']:
                self.assertTrue((vb.ROOT/item['source']).exists())
        r = vb.shortlist('space',[{'style':'paper-set'}], query='skyline')
        self.assertTrue(all(x['style']!='paper-set' for x in r['options']))
        self.assertTrue(r['related_cases_only'])
        self.assertNotIn('blender', [x['application'].split('--')[0] for x in
                                     vb.shortlist('mechanism', [], ['blender'])['options']])


if __name__ == '__main__':
    unittest.main()
