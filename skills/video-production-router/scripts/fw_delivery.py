"""Adapter for trusted FW checker code. Never accept verdicts from package JSON."""
from datetime import datetime, timezone
import fcntl
import json
import os
from pathlib import Path
import tempfile

from fw_identity import digest, key

FULL = frozenset('frame play pause forward backward resume narrow wide copy feedback files bindings'.split())


def baseline(build, scripts, mode, players, widths):
    """Players are measured by FW in presentation order, not supplied by delivery.json."""
    if not build or build.get('schema') != 'tonfeld.browser.identity/1' or build.get('build_id') != key(
            {k: v for k, v in build.items() if k != 'build_id'}):
        return None
    if mode not in ('pilot', 'review', 'final') or len(widths) != 2 or not (0 < widths[0] < widths[1]):
        return None
    kinds = tuple(p['kind'] for p in players)
    if kinds not in (('youtube',), ('shorts',), ('tiktok',), ('youtube', 'tiktok'), ('shorts', 'tiktok')):
        return None
    for p in players:
        roles = set(p['roles'])
        if 'video' not in roles or roles - {'video','cover','subtitles','copy'} or not p['profile']:
            return None
        if mode == 'final':
            fields = (['Caption','First comment'] if p['kind'] == 'tiktok' else
                      ['Primary title','Description','Playlist','Tags'])
            normalized = ['Playlist' if f == 'Playlist to create' else f for f in p['fields']]
            if normalized != fields:
                return None
    source = {s: digest(Path(scripts) / s) for s in ('delivery.py','delivery_check.cjs','preview_server.py')}
    return key(dict(version=1, build=build['build_id'], scripts=source,
                    adapter=digest(Path(__file__)), identity=digest(Path(__file__).with_name('fw_identity.py')),
                    mode=mode, players=players, widths=widths))


def read(path):
    if not path.exists():
        return dict(schema_version=1, entries={})
    data = json.loads(path.read_text())
    if (not isinstance(data, dict) or data.get('schema_version') != 1
            or not isinstance(data.get('entries'), dict) or not isinstance(data.get('tonfeld', {}), dict)):
        raise ValueError('unknown journal')
    return data


def check(path, bid, *, package_ok, full=False, issue=False, observed=None):
    """Use a trusted journal outside deliveries. Only native QA may supply observed checks."""
    result = dict(package_check='passed' if package_ok else 'failed', tf_check='required', baseline_id=bid)
    if not bid:
        return dict(result, reason='uncovered')
    path = Path(path)
    try:
        # Use the same sibling lock for every writer in a shared deployment.
        with path.with_name(path.name + '.lock').open('a') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            journal = read(path)
            entries = journal.setdefault('tonfeld', {})
            old = entries.get(bid)
            if issue or full or observed is not None:
                passed = package_ok and not issue and observed is not None and FULL == set(observed) and all(
                    value is True for value in observed.values())
                state = 'passed' if passed else 'required' if observed is None else 'failed'
                reason = 'issue' if issue else 'full_requested' if observed is None else 'native_check'
                row = dict(schema=1, baseline_id=bid, state=state, source='tonfeld',
                           coverage=sorted(FULL) if passed else [], reason=reason,
                           checked_at=datetime.now(timezone.utc).isoformat())
                entries[bid] = dict(row, checksum=key(row))
                with tempfile.NamedTemporaryFile('w', dir=path.parent, delete=False) as tmp:
                    json.dump(journal, tmp, allow_nan=False)
                    tmp.flush()
                    os.fsync(tmp.fileno())
                os.replace(tmp.name, path)
                return dict(result, tf_check=state, reason=reason)
            if not package_ok:
                return dict(result, reason='package_failed')
            if isinstance(old, dict):
                checksum = old.pop('checksum', None)
                if (checksum == key(old) and old.get('schema') == 1 and old.get('source') == 'tonfeld'
                        and old.get('baseline_id') == bid and old.get('state') == 'passed'
                        and old.get('coverage') == sorted(FULL) and old.get('checked_at')):
                    return dict(result, tf_check='reused', reason='covered')
            return dict(result, reason='no_valid_baseline')
    except (OSError, ValueError, TypeError):
        return dict(result, reason='journal_unavailable')
