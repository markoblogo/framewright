"""Check rendered data against inputs and optionally compare the live deployment."""
import json
from pathlib import Path
import sys
import time
from urllib.request import urlopen
from html import escape
from build import display_title, REF, read, release, current_episode, notes, require


def check(folder, releases):
    page = (folder/'index.html').read_text()
    js = (folder/'app.js').read_text()
    llms = (folder/'llms.txt').read_text()
    snapshot = json.loads((folder/'snapshot.json').read_text())
    rel = release(releases)
    evidence = read('docs/public-evidence.json')
    channel = snapshot.get('channel')
    if channel:
        require(snapshot['selected'] == [v['id'] for v in channel['films']], 'YouTube feed drift')
    _, video, _ = current_episode(evidence['films'], channel or {})
    issues = notes(read('docs/editorial/series.json')['issues'])
    require(snapshot['release'] == rel and f'id="release" href="{rel["html_url"]}"' in page
            and rel['html_url'] in llms, 'Release drift')
    require(snapshot['podcast'] == video and f'data-video="{video}"' in page
            and page.count('https://youtu.be/'+video) >= 2 and video in llms
            and 'podcastPlay.dataset.video' in js, 'Episode drift')
    require(snapshot['studio_note'] == issues[0][1] and issues[0][1] in llms
            and all(row[1] in page for row in issues), 'Article drift')
    require('ABVX metadata' not in page and all(escape(row[2]) in page for row in issues), 'Article title drift')
    if channel:
        lead = escape(display_title(channel['films'][0]['title']))
        require(f'alt="{lead}"' in page and f'>{lead}<' in page, 'Film title drift')
    profiles = len(read(REF/'tools.json')['tools'])
    reviews = len(read(REF/'review-ledger.json')['tools'])
    require(f'data-count="profiles">{profiles}<' in page and
            f'Full research list · {reviews} entries' in page and
            'including untested tools' in page, 'Tool catalogue drift')
    for key in ('films','trials'):
        total = len(evidence[key])
        require(snapshot['counts'][key] == total and f'data-count="{key}">{total}<' in page, key)
    require(snapshot['selected'][0] in page and all(k in js for k in snapshot['selected']), 'Film drift')
    require('href="https://www.youtube.com/@ABV_Creative/playlists"' in page and
            'All films ↗' not in page, 'Missing cross-playlist navigation')
    require(page.count('href="https://app.cutbay.ai/"') == 2 and
            page.count('aria-label="CutBay"') == 1, 'CutBay partner strip drift')
    require((folder/'quadlab/index.html').is_file() and 'href="quadlab/"' in page, 'Missing QuadLab')


def live(folder):
    base = 'https://markoblogo.github.io/framewright/'
    for attempt in range(10):
        try:
            for name in ('snapshot.json','index.html','app.js','llms.txt'):
                with urlopen(base+name+'?verify='+str(time.time_ns()), timeout=12) as res:
                    require(res.read() == (folder/name).read_bytes(), 'Deployment mismatch '+name)
            print('Public Pages files match the build')
            return
        except (OSError, ValueError) as err:
            print(err, flush=True)
            if attempt == 9:
                raise
            time.sleep(8)


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    check(folder, json.loads(Path(sys.argv[2]).read_text()))
    if '--live' in sys.argv:
        live(folder)
