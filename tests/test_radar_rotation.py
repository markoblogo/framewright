"""Retired stock stays in historical cuts but cannot re-enter a new edit."""
import json
from pathlib import Path
import runpy
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'skills/video-production-router/scripts/radar_rotation.py'
check = runpy.run_path(str(SCRIPT))['check']


class RetiredStockTest(unittest.TestCase):
    def test_retirement_only_applies_to_proposal(self):
        history = [dict(cut=str(i), style=str(i), clips=[]) for i in range(3)]
        history[0]['clips'] = ['desk.mov']
        plan = dict(cut='4', style='new', clips=['street.mov'])
        with tempfile.TemporaryDirectory() as folder:
            library = Path(folder)
            asset = dict(id='stock-7', file='old/desk.mov', sha256='ab' * 32)
            (library / 'retired-test.json').write_text(json.dumps({'retired': [asset]}))
            check(plan, history, library=library)
            for change in (dict(clips=['local:STOCK-7']), dict(clips=['new/DESK.mov']),
                           dict(hashes=['AB' * 32])):
                with self.subTest(change=change), self.assertRaisesRegex(ValueError, 'Retired stock'):
                    check({**plan, **change}, history, library=library)
