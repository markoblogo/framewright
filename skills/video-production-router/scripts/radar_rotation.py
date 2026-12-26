"""Check an ordered JSON list of recent cuts, with proposed cut last."""
import json
import sys
from pathlib import Path


def check(plan, history):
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
