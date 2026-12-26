"""Read-only scenario arithmetic. No account access."""
import json
import re
import sys
from decimal import Decimal, localcontext


def amount(value):
    if value is None:
        return None
    if not isinstance(value, str) or not re.fullmatch(r'[0-9]{1,18}(?:\.[0-9]{1,12})?', value):
        raise ValueError('Expected nonnegative decimal string or null')
    return Decimal(value)


def total(values):
    return None if None in values else sum(values, Decimal(0))


def estimate(plan):
    if not isinstance(plan, dict) or set(plan)-{'lines','pools'}:
        raise ValueError('Expected lines and optional pools')
    lines = plan['lines']
    pools = plan.get('pools', {})
    if not isinstance(lines, list) or not 1 <= len(lines) <= 10000:
        raise ValueError('Expected 1 to 10000 lines')
    groups, seen = {}, set()
    with localcontext() as ctx:
        ctx.prec = 60
        for line in lines:
            if set(line)-{'id','unit','count','rate','extra','source'}:
                raise ValueError('Unknown line field')
            ident, unit = line['id'], line['unit']
            if not all(isinstance(s, str) and s.strip() == s and s for s in (ident, unit, line['source'])) or ident in seen:
                raise ValueError('Check ID, unit, source or duplicate line')
            seen.add(ident)
            n, extra = line['count'], line.get('extra')
            if any(type(x) is not int or not 0 <= x <= 10**9 for x in (n, 0 if extra is None else extra)):
                raise ValueError('Invalid count')
            rate = amount(line.get('rate'))
            base = None if rate is None else rate*n
            high = None if rate is None or extra is None else rate*(n+extra)
            groups.setdefault(unit, []).append((base, high))
        if not isinstance(pools, dict) or set(pools)-set(groups):
            raise ValueError('Unmatched pool')
        out = {}
        for unit, rows in groups.items():
            settings = pools.get(unit, {})
            if not isinstance(settings, dict) or set(settings)-{'cap','balance'}:
                raise ValueError('Invalid pool settings')
            result = out[unit] = {}
            for key, values in zip(('base','ceiling'), zip(*rows)):
                value = result[key] = total(values)
                for field in ('cap','balance'):
                    available = amount(settings.get(field))
                    gap = None if None in (available, value) else available-value
                    result[key+'_'+field+'_gap'] = gap
                    result[key+'_'+field+'_status'] = (
                        'UNKNOWN' if gap is None else 'SHORT' if gap < 0 else
                        'VERIFY_EXACT_FIT' if gap == 0 else 'HEADROOM')
        return {'units':out, 'execution_authorized':False}


if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf8') as file:
        print(json.dumps(estimate(json.load(file)), indent=2, default=lambda d: format(d,'f')))
