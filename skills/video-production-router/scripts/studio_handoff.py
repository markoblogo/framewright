"""Bounded local delivery test. No upload or publication."""
import json
from functools import partial
from pathlib import Path
import subprocess
import sys
import threading

import editing
from preview_server import IdlePreviewServer, PreviewHandler
from studio_gate import verify


def check(folder):
    folder = Path(folder).resolve(strict=True)
    root = folder / 'review'
    manifest = root / 'delivery.json'
    if root.is_symlink() or not verify(manifest):
        raise ValueError('Expected a verified STUDIO revision')
    with IdlePreviewServer(('127.0.0.1', 0), partial(PreviewHandler, directory=str(root))) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            url = f'http://127.0.0.1:{server.server_port}/review.html'
            result = subprocess.run([sys.executable, '-B', Path(__file__).with_name('delivery_tf.py'),
                                    url, manifest], capture_output=True, timeout=60, text=True)
        finally:
            server.shutdown()
            thread.join()
    status = json.loads(result.stdout)
    if not verify(manifest) or status.get('package_check') != 'passed':
        raise ValueError('Local package check failed')
    ready = result.returncode == 0 and status.get('tf_check') == 'reused'
    return dict(status='READY_FOR_REVIEW' if ready else 'BROWSER_REQUIRED',
                page=str(root / 'review.html') if ready else None,
                receipt_sha256=editing.file_hash(folder / 'studio-receipt.json'),
                browser=status, publication_authorized=False)


if __name__ == '__main__':
    report = check(sys.argv[1])
    print(json.dumps(report))
    sys.exit(0 if report['page'] else 2)
