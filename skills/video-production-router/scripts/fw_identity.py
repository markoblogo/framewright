"""Offline TF build identity. Input is a trusted installation root, never a delivery."""
import hashlib
import json
import os
from pathlib import Path
import platform
import plistlib
import sys


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def key(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True, allow_nan=False,
                                     separators=(',', ':')).encode()).hexdigest()


def identity(root):
    root = Path(root).resolve(strict=True)
    app, = root.glob('TONFELD Browser*.app')
    contents = app / 'Contents'
    framework = contents / 'Frameworks/Electron Framework.framework'
    browser = root / 'Browser'
    media = (browser / 'native/runtime/darwin-arm64').resolve(strict=True)
    paths = {}
    for folder in (app, browser, root / 'node_modules', media, root / 'bin'):
        folder.resolve(strict=True).relative_to(root)
        if not folder.is_dir() or folder.is_symlink():
            raise ValueError('bad runtime directory')
        for p in folder.rglob('*'):
            name = str(p.relative_to(root))
            if p.is_symlink():
                dest = p.resolve(strict=True)
                dest.relative_to(root)
                paths[name] = ['link', os.readlink(p)]
            elif p.is_file():
                paths[name] = digest(p)
    for p in (contents / 'MacOS/Electron', framework / 'Electron Framework',
              browser / 'entry.js', browser / 'tonfeld-jobs', browser / 'panel/browser.mjs',
              browser / 'src/browser/engine.js', root / 'bin/ffmpeg', root / 'bin/ffprobe'):
        if not p.is_file() or not p.stat().st_size:
            raise ValueError('missing runtime component')
    if b'../../harness.cjs' in (browser / 'entry.js').read_bytes():
        paths['qa-harness'] = digest(root.parent / 'harness.cjs')
    info = plistlib.loads((contents / 'Info.plist').read_bytes())
    engine = plistlib.loads((framework / 'Resources/Info.plist').read_bytes())
    mac = platform.mac_ver()[0]
    if not mac or platform.machine() != 'arm64':
        raise ValueError('unsupported platform')
    data = dict(schema='tonfeld.browser.identity/1', platform='macOS', os=mac,
                arch=platform.machine(), version=info['CFBundleShortVersionString'],
                build=info['CFBundleVersion'], electron=engine['CFBundleVersion'],
                runtime_sha256=key(paths), preview='qa-harness' in paths)
    return dict(data, build_id=key(data))


if __name__ == '__main__':
    try:
        print(json.dumps(identity(sys.argv[1])))
    except (OSError, ValueError, RuntimeError, KeyError, IndexError, plistlib.InvalidFileException):
        print(json.dumps(dict(tf_check='required', reason='identity_unavailable')))
        sys.exit(2)
