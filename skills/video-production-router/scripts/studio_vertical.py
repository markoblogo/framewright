"""One private vertical revision with platform-specific STUDIO exports."""
import shutil

import delivery
import editing
from studio_edit import render


def overlays(mapped, frames):
    result = []
    last = 0
    for cue in mapped['cues']:
        a, b = (round(cue[k] * 30) for k in ('start', 'end'))
        if not last <= a < b <= frames or cue['needs_review']:
            raise ValueError('Subtitle requires frame alignment review')
        result.append(dict(op='compose', details=dict(action='text', index=-1,
                      kind='subtitle', text=cue['text'], start=a, end=b)))
        last = b
    return result


def package(args, root, home, dest, bridge, steps, frames, mapped, timeline):
    for source in timeline['sources']:
        v = source['video']
        if (v['width'] * 16 != v['height'] * 9 or v.get('sample_aspect_ratio', '1:1') != '1:1'
                or any(x.get('rotation') for x in v.get('side_data_list', []))):
            raise ValueError('Prepare upright square-pixel 9:16 sources first')
    kinds = ['shorts', 'tiktok'] if args.format == 'vertical' else [args.format]
    stage = dest / '.pending'
    stage.mkdir()
    variants, pins = [], {}
    layout = steps + [dict(op='compose', details=dict(action='format', ratio='9:16'))]
    for kind in kinds:
        folder = dest / kind
        folder.mkdir()
        text = overlays(mapped, frames) if kind == 'tiktok' else []
        video, result, version = render(root, home, folder, bridge, layout + text,
                                        frames, len(text), args.correct_audio)
        files = dict(video=kind + '.mp4')
        shutil.copyfile(video, stage / files['video'])
        variant = dict(platform='tiktok', files=files)
        if kind == 'shorts':
            variant.update(platform='youtube', format='shorts')
            files['subtitles'] = 'shorts.srt'
            (stage / 'shorts.srt').write_text(editing.srt_text(mapped), encoding='utf-8')
        variants.append(variant)
        pins[kind] = dict(version=version, reports={f: editing.file_hash(folder / f)
                              for f in ('checked.json', 'export.json')})
    mark = timeline['map_sha256']
    editing.write(stage / 'delivery.json', dict(schema_version=1, state='review', studio_qc=mark,
                  title=args.spec.stem, revision=mark[:12], variants=variants,
                  note='Technical review only. Check framing, captions and cut points.'))
    delivery.build(stage / 'delivery.json')
    editing.write(dest / 'studio-receipt.json', dict(schema='framewright-studio-vertical/1',
                  map_sha256=mark, variants=pins, frames=frames,
                  retimed=editing.file_hash(dest / 'retimed.json'),
                  delivery_sha256=editing.file_hash(stage / 'delivery-receipt.json'),
                  publication_authorized=False, browser_check='pending'))
    from studio_gate import verify
    verify(stage / 'delivery.json')
    stage.rename(dest / 'review')
