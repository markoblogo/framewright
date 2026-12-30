"""Public ABVx uploads for Pages. No credentials or repository writes."""
import datetime as dt
import json
import os
import re
import time
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen
import xml.etree.ElementTree as ET

CHANNEL = 'UCwivRjryrkmZ3bMHUmNtykg'
ABVX = 'https://abvx.xyz/api/writing/feed/youtube'
ATOM = 'https://www.youtube.com/feeds/videos.xml?channel_id=' + CHANNEL
UPLOADS = 'https://www.youtube.com/feeds/videos.xml?playlist_id=UU' + CHANNEL[2:]
SITE = 'https://markoblogo.github.io/framewright/snapshot.json'
WATCH = 'https://www.youtube.com/watch?v='
EPISODE = re.compile(r'Beyond the Render\s*#(\d{1,5})\b', re.I)


def fetch(url):
    with urlopen(url, timeout=12) as res:
        data = res.read(2_000_001)
    if len(data) > 2_000_000:
        raise ValueError('Feed too large')
    return data


def atom(data):
    ns = {'a': 'http://www.w3.org/2005/Atom', 'yt': 'http://www.youtube.com/xml/schemas/2015'}
    root = ET.fromstring(data)
    if root.tag != '{' + ns['a'] + '}feed':
        raise ValueError('Invalid Atom feed')
    return [dict(source='youtube', url=WATCH + row.findtext('yt:videoId', '', ns),
                 title=row.findtext('a:title', '', ns), publishedAt=row.findtext('a:published', '', ns))
            for row in root.findall('a:entry', ns) if row.findtext('yt:channelId', '', ns) == CHANNEL]


def select(rows, previous, now):
    if not isinstance(rows, list):
        raise ValueError('Expected a list of uploads')
    films = {}
    episode = previous.get('episode')
    for row in rows:
        if not isinstance(row, dict) or row.get('source') != 'youtube':
            continue
        url = str(row.get('url', ''))
        title = ' '.join(str(row.get('title') or '').split())
        if not re.fullmatch(re.escape(WATCH) + r'[\w-]{11}', url, re.ASCII) or not 1 <= len(title) <= 180:
            continue
        try:
            date = dt.datetime.fromisoformat(str(row['publishedAt']).replace('Z', '+00:00'))
        except (KeyError, ValueError):
            continue
        if not date.tzinfo or date > now:
            continue
        vid = url[-11:]
        # ABVx also includes a permanent, historical demonstration.
        if vid == 'RsxiDWDj2Rg':
            continue
        match = EPISODE.search(title)
        if match:
            number = int(match[1])
            if not episode or number >= episode[0]:
                episode = [number, vid, title[:match.start()].strip(' ·|–—-') or title]
        elif vid not in films or date > films[vid]['published']:
            films[vid] = dict(id=vid, title=title, published=date)
    latest = sorted(films.values(), key=lambda item: item['published'], reverse=True)[:6]
    if len(latest) < 6:
        raise ValueError(f'Only {len(latest)} eligible uploads, need 6')
    for row in latest:
        row['published'] = row['published'].astimezone(dt.timezone.utc).isoformat()
    if previous.get('films') and latest[0]['published'] < previous['films'][0]['published']:
        raise ValueError('Older feed, checking alternate source')
    return dict(films=latest, episode=episode)


def snapshot(data):
    # Reuse the same URL, date and distinct-ID checks before trusting a fallback.
    saved = json.loads(data)['channel']
    rows = [dict(source='youtube', url=WATCH + f['id'], title=f['title'], publishedAt=f['published'])
            for f in saved['films']]
    return select(rows, saved, dt.datetime.now(dt.timezone.utc))


def refresh():
    try:
        previous = snapshot(fetch(SITE + '?t=' + str(time.time_ns())))
    except (OSError, ValueError, KeyError, TypeError) as err:
        print('::warning::Previous snapshot unavailable', type(err).__name__)
        previous = {}
    for url, parse in [(ATOM, atom), (UPLOADS, atom), (ABVX, json.loads)]:
        try:
            current = select(parse(fetch(url)), previous, dt.datetime.now(dt.timezone.utc))
            print('Source', url, 'latest', current['films'][0]['id'])
            break
        except (OSError, ValueError, ET.ParseError, TypeError) as err:
            reason = f'HTTP {err.code}' if isinstance(err, HTTPError) else type(err).__name__
            if type(err) is ValueError:
                reason = str(err)
            print('::warning::Channel source unavailable', url, reason)
    else:
        if not previous and os.getenv('GITHUB_EVENT_NAME') == 'schedule':
            raise RuntimeError('No valid feed. Keeping published Pages unchanged.')
        print('::warning::No fresh feed. Keeping previous channel selection until the next check.')
        current = previous
    changed = current != previous
    print('Channel changed:', changed)
    if os.getenv('GITHUB_OUTPUT'):
        with Path(os.environ['GITHUB_OUTPUT']).open('a') as out:
            print('changed=' + str(changed).lower(), file=out)
            print('channel=' + json.dumps(current, ensure_ascii=True), file=out)
    return current


if __name__ == '__main__':
    refresh()
