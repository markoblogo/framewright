"""Recheck local STUDIO evidence before Framewright delivery or browser reuse."""
import editing


def verify(manifest):
    root = manifest.parent
    base = root.parent
    data = editing.load(manifest)
    mark = data.get('studio_qc')
    pin = base / 'studio-receipt.json'
    if 'studio_qc' not in data and not pin.exists():
        return False

    def check(ok):
        if not ok:
            raise ValueError('STUDIO QC evidence missing, stale or not PASS')

    def match(path, digest):
        check(not path.is_symlink() and path.is_file() and editing.file_hash(path) == digest)

    check(not pin.is_symlink() and pin.is_file())
    r = editing.load(pin)
    if r['schema'] == 'framewright-studio-vertical/1':
        return vertical(manifest, data, r, check, match)
    check(r['schema'] == 'framewright-studio-review/1' and mark and mark == r['map_sha256']
          and r['publication_authorized'] is False and data['state'] == 'review')
    for name in ('checked.json', 'export.json', 'retimed.json'):
        match(base / name, r['reports'][name])
    out = editing.load(base / 'export.json')
    post = out['postflight']
    n = out['frames']
    check(n > 0 and not out.get('blocked') and out['version'] == r['version']
          and post['frames'] == post['order']['checked'] == n
          and post['verdict'] == post['audio']['verdict'] == 'PASS'
          and not post['counts'] and not post['findings'])
    for pre in (editing.load(base / 'checked.json'), out['preflight']):
        check(pre['verdict'] == 'PASS' and pre['frames'] == n and pre['audio']['status'] == 'CHECKED')
    check(editing.load(base / 'checked.json')['version'] == r['version'])
    cues = editing.load(base / 'retimed.json')
    check(cues['map_sha256'] == mark and out['sha256'] == r['files']['video'])
    match(root / 'delivery-receipt.json', r['delivery_sha256'])
    receipt = editing.load(root / 'delivery-receipt.json')
    match(manifest, receipt['manifest_sha256'])
    match(root / 'review.html', receipt['page_sha256'])
    for role, name in [('video', 'review.mp4'), ('subtitles', 'review.srt')]:
        check(data['variants'][0]['files'][role] == name)
        match(root / name, r['files'][role])
    check((root / 'review.srt').read_text(encoding='utf-8') == editing.srt_text(cues))
    return True


def vertical(manifest, data, r, check, match):
    root, base = manifest.parent, manifest.parent.parent
    mark = data.get('studio_qc')
    check(mark and mark == r['map_sha256'] and r['publication_authorized'] is False
          and data['state'] == 'review' and r['frames'] > 0)
    match(base / 'retimed.json', r['retimed'])
    cues = editing.load(base / 'retimed.json')
    check(cues['map_sha256'] == mark and cues['cues'])
    match(root / 'delivery-receipt.json', r['delivery_sha256'])
    receipt = editing.load(root / 'delivery-receipt.json')
    match(manifest, receipt['manifest_sha256'])
    match(root / 'review.html', receipt['page_sha256'])
    kinds = list(r['variants'])
    check(kinds in (['shorts'], ['tiktok'], ['shorts', 'tiktok']))
    check(len(data['variants']) == len(kinds))
    for kind, variant in zip(kinds, data['variants']):
        folder = base / kind
        pin = r['variants'][kind]
        for name in ('checked.json', 'export.json'):
            match(folder / name, pin['reports'][name])
        pre = editing.load(folder / 'checked.json')
        out = editing.load(folder / 'export.json')
        post = out['postflight']
        order = post['order']
        n = r['frames']
        count = len(cues['cues']) if kind == 'tiktok' else 0
        check(not out.get('blocked') and pre['version'] == out['version'] == pin['version'])
        for report in (pre, out['preflight']):
            check(report['verdict'] == 'PASS' and report['frames'] == n and report['cues'] == count
                  and report['width'] * 16 == report['height'] * 9 and report['audio']['status'] == 'CHECKED')
        check(post['verdict'] == post['audio']['verdict'] == 'PASS'
              and post['frames'] == order['checked'] == out['frames'] == n
              and not any(order[k] for k in ('skipped', 'repeated', 'ambiguous'))
              and post['cues'] == count and post['textChecks'] >= count
              and not post['counts'] and not post['findings'])
        files = dict(video=kind + '.mp4')
        match(root / files['video'], out['sha256'])
        if kind == 'shorts':
            check(variant['platform'] == 'youtube' and variant['format'] == kind)
            files['subtitles'] = 'shorts.srt'
            srt = root / 'shorts.srt'
            check(not srt.is_symlink() and srt.read_bytes() == editing.srt_text(cues).encode())
        else:
            check(variant['platform'] == 'tiktok')
        check(variant['files'] == files)
    return True
