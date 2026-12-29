"""Private 30 fps review from a Framewright cut map."""
import hashlib
from pathlib import Path
import runpy
import shutil
import subprocess

import delivery
import editing

ADAPTER = 'a06d64414cf61c2e933387d927d578e47aa426cba8c71cd19838c913d1cda601'


def require_pass(report, frames, cues=0):
    if report['verdict'] != 'PASS' or report['frames'] != frames:
        raise ValueError('Preflight or duration requires review. Export withheld.')
    if report['audio']['status'] != 'CHECKED' or report['cues'] != cues:
        raise ValueError('Unexpected sound or subtitle coverage')


def review(args):
    root = args.runtime.resolve(strict=True)
    adapter = args.adapter.resolve(strict=True)
    if editing.file_hash(adapter) != ADAPTER:
        raise ValueError('Unqualified STUDIO adapter')
    bridge = runpy.run_path(str(adapter))
    timeline = editing.checked_map(args.spec)
    mapped = editing.remap(timeline)
    captions = editing.srt_text(mapped)
    if not captions:
        raise ValueError('Supply source subtitles for YouTube review')
    dest = args.output.resolve()
    dest.mkdir(mode=0o700)
    editing.write(dest / 'retimed.json', mapped)
    home = dest / 'studio'
    inputs = home / 'Input'
    inputs.mkdir(parents=True)
    (home / 'Output').mkdir()
    sources = {s['id']: s for s in timeline['sources']}
    steps = []
    frames = 0
    for i, cut in enumerate(timeline['segments']):
        start, end = cut['source_start'], cut['source_end']
        if any(abs(t * 30 - round(t * 30)) > 1e-5 for t in (start, end)):
            raise ValueError('Use frame-aligned cuts at 30 fps')
        count = round(end * 30) - round(start * 30)
        if count <= 0:
            raise ValueError('Empty cut')
        frames += count
        name = f'cut{i}.mp4'
        subprocess.run([root / 'bin/ffmpeg', '-nostdin', '-v', 'error', '-xerror',
                        '-ss', str(start), '-threads', '2', '-i', sources[cut['source']]['path'],
                        '-t', str(count / 30), '-map', '0:v:0', '-map', '0:a:0',
                        '-r', '30', '-threads', '2', '-c:v', 'libx264', '-preset', 'veryfast',
                        '-crf', '16', '-c:a', 'aac', '-ar', '48000', inputs / name],
                       check=True, timeout=60)
        steps.append(dict(op='append', file=name))
    if editing.checked_map(args.spec)['map_sha256'] != timeline['map_sha256']:
        raise ValueError('Map changed during extraction')

    if args.format != 'youtube':
        from studio_vertical import package
        return package(args, root, home, dest, bridge, steps, frames, mapped, timeline)
    video, result, version = render(root, home, dest, bridge, steps, frames, 0, args.correct_audio)
    stage = dest / '.pending'
    stage.mkdir()
    shutil.copyfile(video, stage / 'review.mp4')
    (stage / 'review.srt').write_text(captions, encoding='utf-8')
    files = dict(video='review.mp4', subtitles='review.srt')
    editing.write(stage / 'delivery.json', dict(schema_version=1, state='review', studio_qc=timeline['map_sha256'],
                  title=args.spec.stem, revision=timeline['map_sha256'][:12],
                  note='Technical review only. Check the cut and external captions.',
                  variants=[dict(platform='youtube', files=files)]))
    delivery.build(stage / 'delivery.json')
    receipt = editing.load(stage / 'delivery-receipt.json')
    expected = dict(video=result['sha256'], subtitles=hashlib.sha256(captions.encode()).hexdigest())
    if {r['role']: r['sha256'] for r in receipt['files']} != expected:
        raise ValueError('Package differs from checked edit')
    editing.write(dest / 'studio-receipt.json', dict(schema='framewright-studio-review/1',
                  map_sha256=timeline['map_sha256'], version=version, files=expected,
                  reports={f: editing.file_hash(dest / f) for f in ('checked.json', 'export.json', 'retimed.json')},
                  delivery_sha256=editing.file_hash(stage / 'delivery-receipt.json'),
                  publication_authorized=False, browser_check='pending'))
    from studio_gate import verify
    verify(stage / 'delivery.json')
    stage.rename(dest / 'review')


def render(root, home, folder, bridge, steps, frames, count, correct):
    run = bridge['run']
    version = run(root, home, lambda call: call(action='create', steps=steps)['version'])
    first = run(root, home, version)
    editing.write(folder / 'preflight.json', first)
    if correct and first['verdict'] in ('PASS', 'REVIEW') and first['audio']['status'] == 'CHECKED':
        gain = min(12, max(-48, round(-16 - first['audio']['integratedLUFS'], 1)))
        fix = dict(op='correct', details=dict(gainDb=gain, align=False, limiter=True))
        base = version
        version = run(root, home, lambda call: call(action='edit', version=base, steps=[fix])['version'])
        editing.write(folder / 'edit.json', dict(base=base, version=version, step=fix))
    pre = run(root, home, version, folder / 'sheet.jpg') if version != first['version'] else first
    editing.write(folder / 'checked.json', pre)
    require_pass(pre, frames, count)
    result = run(root, home, lambda call: call(action='export', version=version))
    editing.write(folder / 'export.json', result)
    if result.get('blocked') or Path(result['output']).name != result['output']:
        raise ValueError('Export blocked or unexpected output path')
    video = home / 'Output' / result['output']
    if bridge['delivery_status'](result, version, video) != 'PASS':
        raise ValueError('Postflight requires review. Package withheld.')
    require_pass(result['preflight'], frames, count)
    return video, result, version
