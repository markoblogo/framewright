"""Check an ordered JSON list of recent cuts, with proposed cut last."""
import json
import sys
from pathlib import Path


def check_retired(plan, library):
    """Check proposed clips only. Past edits preserve their original assets."""
    clips = {Path(c).name.casefold() for c in plan.get('clips', [])}
    clips |= {c.removeprefix('local:') for c in clips}
    hashes = {h.lower() for h in plan.get('hashes', [])}
    for record in library.glob('retired-*.json'):
        for asset in json.loads(record.read_text())['retired']:
            names = {asset['id'].casefold(), Path(asset['file']).name.casefold()}
            if names & clips or (asset.get('sha256') or '').lower() in hashes - {''}:
                raise ValueError(f"Retired stock: {asset['id']} ({record.name})")


def check(plan, history, *, library=None):
    if library is None:
        library = Path(__file__).resolve().parents[4] / 'tools' / 'b-roll'
    check_retired(plan, library)
    if len(history) < 3 or len({c['cut'] for c in history[-3:]}) != 3:
        raise ValueError('Provide the three distinct previous edits')
    for entry in [*history[-3:], plan]:
        if not entry.get('style') or not isinstance(entry.get('clips'), list):
            raise ValueError('Missing treatment or clip inventory')
    for entry in history[-3:]:
        if plan['style'].strip().casefold() == entry['style'].strip().casefold():
            raise ValueError('Repeated treatment ' + entry['cut'])
        for field in ('clips', 'locations', 'hashes'):
            same = set(plan.get(field, [])) & set(entry.get(field, []))
            if same:
                raise ValueError(f"{field} in {entry['cut']}: {same}")


if __name__ == '__main__':
    records = json.loads(Path(sys.argv[1]).read_text())
    check(records[-1], records[:-1])
    print('PASS', records[-1]['cut'])
