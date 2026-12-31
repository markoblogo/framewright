"""Local shortlist for one explanatory beat. No asset use or approval."""
import argparse
import hashlib
import os
import tempfile
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
ROUTER = ROOT / 'skills/video-production-router'
sys.path.insert(0, str(ROUTER / 'scripts'))
from radar_rotation import check

# Intent, then interchangeable treatments for that specific beat. IDs refer
# to retained applications, not a second registry of providers or scores.
ROUTES = {
    'mechanism': ('PREVIS-01', 'Can you see which part moves first?', [
        ('solid-3d', 'blender--exploded-light-module'),
        ('stop-motion', 'remotion--stopmotion-beat-cassette'),
        ('solid-3d', 'bloodshot--squad-breakfast')]),
    'space': ('PARAM-SHOT-01', 'Does the route stay legible as the camera moves?', [
        ('paper-set', 'papercraft--codefilm-papercraft-20261216'),
        ('solid-3d', 'blender--zero-census-archive-corridor'),
        ('shadow', 'blender--cardboard-shadow-20261206')]),
    'sequence': ('MANGA-PANEL-01', 'Can the viewer recover the order without narration?', [
        ('stop-motion', 'remotion--stopmotion-beat-cassette'),
        ('paper-fold', 'paperanimation--zero-paperanimation-20261203'),
        ('layered-panels', 'bloodshot--squad-doors')]),
    'data': ('PARAM-SHOT-01', 'Can the change be read at phone width?', [
        ('chart', 'manim-community--epoch-clock'),
        ('telemetry', 'givemotion--reaction-telemetry'),
        ('hud', 'opengame-gui--zero-ward-hud')]),
    'state': ('MOTION-COMPONENT-01', 'Which object changed state, and when?', [
        ('hud', 'opengame-gui--zero-ward-hud'),
        ('layered-panels', 'bloodshot--squad-doors'),
        ('telemetry', 'givemotion--reaction-telemetry')]),
    'light': ('PARAM-SHOT-01', 'Does the light cue clarify the action without hiding it?', [
        ('volumetric', 'cloud-lab--zero-fx'),
        ('shadow', 'blender--cardboard-shadow-20261206'),
        ('solid-3d', 'blender--friend-rim')]),
    'impact': ('PREVIS-01', 'Can the contact point and rebound be seen?', [
        ('dynamics', 'physika--physika-wall'),
        ('solid-3d', 'blender--physika-wall'),
        ('stop-motion', 'remotion--stopmotion-beat-cassette')]),
}


def read(path):
    return json.loads(path.read_text())


def edit_check(scene, row=None, issues=()):
    """Route one beat. Never infer a viewing result from the stock inventory."""
    result = dict(skill='skills/deslop-video/SKILL.md', question=ROUTES[scene][1],
                  status='inspect', rotation_review=bool(issues))
    if row is None:
        return result
    note = row.get('edit')
    if not isinstance(note, dict):
        result['status'] = 'missing'
        return result
    required = ['cue', 'observation']
    if issues:
        required.append('rotation_note')
    decision = note.get('decision')
    if decision in ('revise', 'revert'):
        required += ['comparison', 'tradeoff']
    missing = [k for k in required if not isinstance(note.get(k), str) or not note[k].strip()]
    if missing or decision not in ('keep', 'revise', 'revert'):
        result.update(status='review', missing=missing)
    else:
        result.update(status='recorded', decision=decision)
    return result


def shortlist(scene, recent, unavailable=(), query=''):
    facets = read(ROUTER / 'references/arsenal-facets.json')
    apps = {a['id']: a for tool, row in facets['tools'].items() if tool not in unavailable
            for a in row.get('applications', []) if a['evidence'] == 'tested'
            and a['owner_evaluation']['status'] in ('accepted', 'accepted_retained_scope')}
    family, question, choices = ROUTES[scene]
    queue = (ROOT / 'docs/experiment-queue.md').read_text().splitlines()
    line = next((n for n, s in enumerate(queue, 1)
                 if s.startswith('| ' + family + ' | active |')), None)
    used = {c['style'].strip().casefold() for c in recent}
    tools = {c.get('tool') for c in recent}
    options = []
    for style, key in choices:
        if key in apps and style not in used:
            a = apps[key]
            options.append(dict(style=style, application=key, source=a['sources'][0],
                                scope=a['scope'], recent_tool=key.split('--')[0] in tools))
    options.sort(key=lambda x: x['recent_tool'])
    result = dict(scene=scene, edit_check=edit_check(scene), options=options, test=dict(family=family, line=line,
                  question=question) if line else None)
    if query:
        # Discovery outside the seven seeds. Lexical matches are not qualifications.
        words = set(re.findall(r'[\w-]{3,}', query.casefold()))
        hits = []
        for key, app in apps.items():
            text = ' '.join([key, app['scope'], *app['techniques'], *app['styles']]).casefold()
            found = sorted(w for w in words if w in text)
            if found and key not in {opt['application'] for opt in options}:
                hits.append(dict(application=key, matches=found, source=app['sources'][0]))
        result['related_cases_only'] = sorted(hits, key=lambda x: -len(x['matches']))[:5]
    if scene in ('data', 'state'):
        cmd = [sys.executable, str(ROUTER/'scripts/search.py'), '--rank-profile', 'editorial-graphics']
        for tool in unavailable:
            cmd.extend(['--unavailable', tool])
        ranking = json.loads(subprocess.check_output(cmd + ['--format', 'json']))
        result['graphics_profile'] = {k: ranking[k] for k in ('primary','fallback','priority_test','next_test')}
    return result


def library(folder):
    active = read(folder/'index.json')['assets']
    retired = [x for f in folder.glob('retired*.json') for x in read(f)['retired']]
    aliases = {alias: x['id'] for x in retired + active for alias in (x['id'], x['file'])}
    return aliases, {x['id'] for x in retired} - {x['id'] for x in active}


def stock_exclusions(folder):
    if not (folder/'index.json').is_file():
        return dict(status='unknown')
    aliases, retired = library(folder)
    return dict(status='indexed', retired=sorted(k for k, v in aliases.items() if v in retired))


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def assess(history, proposed, folder):
    aliases, retired = library(folder)
    recent = history[-3:]
    def normalize(row):
        return dict(row, clips=[aliases.get(Path(s).name, s) for s in row['clips']])
    cuts = [normalize(x) for x in recent]
    plan = normalize(proposed)
    reasons = []
    if any(c['cut'] == plan['cut'] for c in cuts):
        reasons.append('Use a distinct revision ID')
    for c in cuts + [plan]:
        if not c.get('complete') or not all(isinstance(c.get(k), list) for k in ('locations','hashes','people')):
            reasons.append('Incomplete inventory: ' + c['cut'])
    supplied = plan.get('hashes') or []
    if len(plan['clips']) != len(supplied) or any(
            not isinstance(h, str) or not re.fullmatch('[a-f0-9]{64}', h) for h in supplied):
        reasons.append('Provide a SHA-256 per stock clip in order')
    if supplied:
        for name, identity in aliases.items():
            if name != identity and identity in retired and (folder/name).is_file():
                if sha(folder/name) in supplied:
                    reasons.append('Retired stock bytes: ' + identity)
    if len(plan['clips']) == len(supplied):
        active_files = {x['id']: folder/x['file'] for x in read(folder/'index.json')['assets']}
        for clip, digest in zip(plan['clips'], supplied):
            if clip in active_files:
                path = active_files[clip]
                if not path.is_file() or sha(path) != digest:
                    reasons.append('Missing or changed library file: ' + clip)
    for clip in plan['clips']:
        if clip in retired:
            reasons.append('Retired stock: ' + clip)
        elif clip not in aliases.values() and not clip.startswith('local:'):
            reasons.append('Unresolved source: ' + clip)
    for c in cuts:
        for field in ('clips','locations','hashes','people'):
            overlap = set(c.get(field, [])) & set(plan.get(field, []))
            if overlap:
                reasons.append(c['cut'] + ' ' + field + ' ' + ', '.join(sorted(overlap)))
    try:
        check(plan, cuts)
    except ValueError as exc:
        if not reasons or 'Repeated treatment' in str(exc):
            reasons.append(str(exc))
    return reasons


def record(history_path, row):
    # Re-read while locked. Never lose another edit or overwrite a prior revision.
    import fcntl
    with history_path.with_suffix('.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        history = read(history_path)
        if any(c['cut'] == row['cut'] for c in history):
            raise ValueError('Already recorded: ' + row['cut'])
        with tempfile.NamedTemporaryFile('w', dir=history_path.parent, delete=False) as out:
            json.dump(history + [row], out, ensure_ascii=False, indent=2)
            out.write('\n')
        os.replace(out.name, history_path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scene', choices=ROUTES)
    parser.add_argument('--history', type=Path, default=ROOT.parent/'records/rotation.json')
    parser.add_argument('--query', default='')
    parser.add_argument('--proposal', type=Path)
    parser.add_argument('--stock', type=Path, default=ROOT.parent/'tools/b-roll')
    parser.add_argument('--unavailable', action='append', default=[])
    parser.add_argument('--record-rendered', action='store_true',
                        help='Append an actual rendered cut, including returned edits')
    args = parser.parse_args()
    if args.record_rendered and not args.proposal:
        parser.error('Recording requires the actual rendered inventory')
    recent = read(args.history)[-3:] if args.history.is_file() else []
    result = shortlist(args.scene, recent, args.unavailable, args.query)
    result['history_complete'] = len(recent) == 3 and all(c.get('complete') for c in recent)
    result['stock_exclusions'] = stock_exclusions(args.stock)
    result['recent'] = [c['cut'] for c in recent]
    result['avoid'] = sorted({s for c in recent for s in c['clips']})
    if args.proposal:
        row = read(args.proposal)
        issues = assess(recent, row, args.stock)
        result['edit_check'] = edit_check(args.scene, row, issues)
        if args.record_rendered:
            if not row.get('source') or not row.get('cut'):
                parser.error('Provide the cut ID and retained source reference')
            # A returned edit still belongs in the history. Preserve warnings.
            record(args.history, dict(row, findings=issues, edit_check=result["edit_check"]))
            result['recorded'] = row['cut']
        result['rotation'] = issues or ['No recorded collision. Check meaning, faces and rights manually.']
    else:
        issues = []
        result['rotation'] = 'Discovery only. Supply a proposal before rendering.'
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 2 if issues else 0


if __name__ == '__main__':
    sys.exit(main())
