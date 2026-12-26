"""Compare pre-matched decimal observations. No provider or registry writes."""
import json
import re
import sys
from decimal import Decimal, localcontext


def label(s):
    if not isinstance(s, str) or not s.strip() or s.strip() != s:
        raise ValueError('Missing or ambiguous label')
    return s


def number(s):
    if not isinstance(s, str) or not re.fullmatch(r'-?[0-9]{1,24}(?:\.[0-9]{1,16})?', s):
        raise ValueError('Use a decimal string in the common unit')
    return Decimal(s)


def compare(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError('Expected nonempty list')
    seen, results = set(), []
    for row in rows:
        if set(row) != {'task','metric','unit','direction','margin','matched','arms'}:
            raise ValueError('Check metric fields')
        key = label(row['task']), label(row['metric'])
        if key in seen:
            raise ValueError('Duplicate task/metric')
        seen.add(key)
        label(row['unit'])
        margin = number(row['margin'])
        if margin < 0 or row['direction'] not in ('min','max') or type(row['matched']) is not bool:
            raise ValueError('Invalid comparison rule')
        a, b = row['arms']
        for arm in (a, b):
            if set(arm) != {'name','ref','value'}:
                raise ValueError('Check arm fields')
            label(arm['name'])
            label(arm['ref'])
        if a['name'].casefold() == b['name'].casefold():
            raise ValueError('Duplicate arm')
        values = [None if x['value'] is None else number(x['value']) for x in (a,b)]
        out = dict(row, status='UNMATCHED', leader=None, delta_a_minus_b=None)
        if None in values:
            out['status'] = 'MISSING'
        elif row['matched']:
            with localcontext() as ctx:
                ctx.prec = 48
                delta = values[0] - values[1]
                out['delta_a_minus_b'] = format(delta, 'f')
                if abs(delta) <= margin:
                    out['status'] = 'TIE'
                else:
                    leader = a if (delta > 0) == (row['direction'] == 'max') else b
                    out.update(status='LEAD', leader=leader['name'])
        results.append(out)
    return results


if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf8') as file:
        print(json.dumps(compare(json.load(file)), indent=2, ensure_ascii=False))
