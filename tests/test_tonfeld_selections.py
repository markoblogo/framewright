import json
from pathlib import Path
import sys
import tempfile
import unittest

scripts = Path(__file__).resolve().parents[1]/'skills/video-production-router/scripts'
sys.path.insert(0,str(scripts))
try:
    import tonfeld_selections as fw
finally:
    sys.path.pop(0)


class SelectionTest(unittest.TestCase):
    def setUp(self):
        h = 'c'*64
        s = dict(sourceId='sha256:'+h,sha256=h,kind='image',bytes=42)
        c = dict(sourceId=s['sourceId'],kind='image')
        c.update(selectionId=fw.digest(dict(c,schema=fw.SCHEMA)),labels=['Свет'])
        self.data = dict(schema=fw.SCHEMA,sources=[s],selections=[c])
        self.data['packetId'] = fw.digest(self.data)

    def test_portable_never_opens_checkpoint(self):
        with tempfile.TemporaryDirectory() as root:
            file = Path(root)/'sample.json'
            file.write_text(json.dumps(self.data))
            self.assertEqual(fw.ingest(file,Path(root),Path(root)/'missing')['status'],'UNRESOLVED')

    def test_image_has_no_clock_even_with_new_ids(self):
        del self.data['packetId']
        c = self.data['selections'][0]
        c['time'] = {}
        c['selectionId'] = fw.digest(dict(schema=fw.SCHEMA,kind='image',sourceId=c['sourceId'],time={}))
        self.data['packetId'] = fw.digest(self.data)
        with self.assertRaises(ValueError):
            fw.verify(self.data)

    def test_labels_are_pinned_to_packet(self):
        self.data['selections'][0]['labels'] = []
        with self.assertRaisesRegex(ValueError,'PACKET_ID'):
            fw.verify(self.data)

    def test_duplicate_keys(self):
        with self.assertRaises(ValueError):
            json.loads('{"a":1,"a":2}',object_pairs_hook=fw.unique)

    def test_no_incomplete_local_resolution(self):
        self.data['local'] = dict(schema='tonfeld-selections-local/1',bindings=[])
        with self.assertRaises(ValueError):
            fw.verify(self.data)

    def test_local_import_reuse_and_changed_source(self):
        import base64
        import hashlib
        import shutil
        import subprocess

        if not shutil.which('ffprobe'):
            self.skipTest('ffprobe required to verify local media')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            image = root / 'still.png'
            image.write_bytes(base64.b64decode(
                'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk'
                '+A8AAQUBAScY42YAAAAASUVORK5CYII='))
            checkpoint = root / 'project.json'
            subprocess.run([sys.executable, str(scripts / 'project.py'), 'create',
                            str(checkpoint), '--goal', 'Import', '--note', 'Local test'],
                           check=True, capture_output=True)
            st = image.stat()
            sha = hashlib.sha256(image.read_bytes()).hexdigest()
            source = dict(sourceId='sha256:' + sha, sha256=sha, kind='image', bytes=st.st_size)
            choice = dict(sourceId=source['sourceId'], kind='image')
            choice.update(selectionId=fw.digest(dict(choice, schema=fw.SCHEMA)), labels=[])
            packet = dict(schema=fw.SCHEMA, sources=[source], selections=[choice])
            packet['packetId'] = fw.digest(packet)
            witness = dict(dev=str(st.st_dev), ino=str(st.st_ino), size=str(st.st_size),
                           mtimeNs=str(st.st_mtime_ns))
            binding = dict(root=str(root), path=str(image), witness=witness)
            binding.update(locationId=fw.digest(dict(binding, sha256=sha)),
                           sourceId=source['sourceId'], selectionId=choice['selectionId'])
            packet['local'] = dict(schema='tonfeld-selections-local/1', bindings=[binding])
            path = root / 'local.json'
            path.write_text(json.dumps(packet))
            self.assertEqual(fw.ingest(path, root, checkpoint)['status'], 'IMPORTED')
            saved = checkpoint.read_bytes()
            self.assertEqual(len(json.loads(saved)['inputs']), 1)
            self.assertEqual(fw.ingest(path, root, checkpoint)['status'], 'REUSED')
            self.assertEqual(checkpoint.read_bytes(), saved)
            image.write_bytes(b'changed')
            with self.assertRaisesRegex(ValueError, 'SOURCE_CHANGED'):
                fw.ingest(path, root, checkpoint)
            self.assertEqual(checkpoint.read_bytes(), saved)
