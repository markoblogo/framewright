"""Render Pages from public records only. No account or browser API needed."""
import datetime as dt
import hashlib
from html import escape as esc
import json
import os
from pathlib import Path
import re
import shutil
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
GH = 'https://github.com/markoblogo/framewright'
REF = ROOT / 'skills/video-production-router/references'
ID = r'[A-Za-z0-9_-]{11}'


def read(path):
    return json.loads((ROOT / path).read_text())


def require(ok, message):
    if not ok:
        raise ValueError(message)


def release(rows):
    live = [r for r in rows if not r['draft'] and r.get('published_at')]
    require(live, 'No published GitHub release')
    r = max(live, key=lambda x: x['published_at'])
    tag = r['tag_name']
    require(re.fullmatch(r'v[0-9]+\.[0-9]+\.[0-9]+[-.a-zA-Z0-9]*', tag)
            and r['html_url'] == GH + '/releases/tag/' + tag, 'Invalid release')
    return {k: r[k] for k in ('tag_name', 'name', 'html_url', 'published_at', 'prerelease')}


def podcast(films):
    episodes = {}
    for f in films:
        if f.get('basis') != 'owner_reported_published':
            continue
        note = f.get('index_note', '')
        match = re.search(r'Beyond the Render\s*#(\d+)\b', note, re.I)
        if match:
            vid = re.search(r'https://youtu\.be/(' + ID + r')(?![\w-])', note)
            title = note[:match.start()].strip(' ·|–—-')
            require(vid and title, 'Invalid public podcast record ' + f['id'])
            number = int(match[1])
            require(number not in episodes, 'Duplicate episode number')
            episodes[number] = (number, vid[1], title)
    require(episodes, 'Missing podcast')
    return episodes[max(episodes)]


def selection(films, fallback):
    # Only use public titles and owner-confirmed watch links above the curated lead, newest first.
    baseline = {v['id']: v['title'] for v in fallback}
    anchor = next(iter(baseline))
    new = {}
    for film in films:
        if film.get('basis') != 'owner_reported_published':
            continue
        note = film.get('index_note', '')
        if 'Beyond the Render' in note:
            continue
        match = re.fullmatch(r'([^\n]{1,125}) · https://youtu\.be/(' + ID + ')', note)
        if match and 'http' not in match[1]:
            if match[2] == anchor:
                return dict(list((new | baseline).items())[:6])
            if match[2] not in baseline:
                new.setdefault(match[2], match[1])
    return baseline


def display_title(raw):
    # Preserve issue numbers, embedded tags and titles made entirely of tags.
    title = raw.strip()
    clean = re.sub(r'(?:\s+#[^\W\d]\w*)+$', '', title)
    return title if re.fullmatch(r'#[^\W\d]\w*', clean) else clean


def article_title(text):
    for heading in re.findall(r'^# (.+)', text, re.M):
        if heading.strip() and heading.strip().casefold() != 'abvx metadata':
            return heading.strip()
    raise ValueError('Missing Studio Notes article heading')


def notes(issues):
    entries = []
    for item in issues:
        if item['state'] != 'published_owner_report' or not item.get('blog_url'):
            continue
        url = item['blog_url']
        require(re.fullmatch(r'https://abvx\.xyz/writing/[a-z0-9-]+/?', url), url)
        path = (ROOT / item['post']).resolve()
        require(path.is_relative_to(ROOT / 'docs/editorial'), 'Invalid article path')
        text = path.read_text()
        title = article_title(text)
        n = int(item['id'].split('-')[-1])
        summary = re.search(r'^Excerpt: (.+)', text, re.M)
        blurb = summary[1] if summary else ('Special edition' if item.get('edition') == 'special' else 'Studio Notes') + f' · Issue {n}'
        entries.append((n, url, title, dt.date.fromisoformat(item['date']), blurb))
    require(len(entries) >= 13 and len({e[0] for e in entries}) == len(entries), 'Incomplete Studio Notes archive')
    return sorted(entries, reverse=True)


def render(name, values):
    def replace(m):
        return str(values[m[1]])
    return re.sub(r'@@(\w+)@@', replace, (HERE / (name + '.in')).read_text())


def current_episode(films, channel):
    saved = podcast(films)
    recent = channel.get('episode')
    return recent if recent and recent[0] >= saved[0] else saved


def build(assets, releases, out):
    channel = json.loads(os.environ.get('FW_CHANNEL') or '{}')
    profile = read('docs/public-profile.json')
    evidence = read('docs/public-evidence.json')
    date = dt.date.fromisoformat(evidence['updated'])
    rel = release(releases)
    tag, link = rel['tag_name'], rel['html_url']
    label = ('experimental ' if rel['prerelease'] else '') + 'release'
    counts = dict(methods=len(read(REF/'catalog.json')['methods']),
                  profiles=len(read(REF/'tools.json')['tools']),
                  reviews=len(read(REF/'review-ledger.json')['tools']),
                  films=len(evidence['films']), trials=len(evidence['trials']))
    require(min(counts.values()) > 0, 'Empty public catalogue')
    num, video, title = current_episode(evidence['films'], channel)
    title = display_title(title)
    ep = f'Beyond the Render · Episode {num}'
    podcast_html = f"""<section class="hub-podcast" id="podcast" aria-labelledby="podcast-title">
<p class="hub-label">LISTEN · WEEKLY PODCAST</p>
<div class="hub-lead"><a class="hub-thumb hub-podcast-play" id="podcast-play" data-video="{video}" href="https://youtu.be/{video}" aria-label="Play {ep}"><img src="https://i.ytimg.com/vi/{video}/hqdefault.jpg" alt="{ep}" width="480" height="360" loading="lazy" decoding="async"><span aria-hidden="true">▶</span></a><div><h3 id="podcast-title">Beyond the Render</h3><p class="hub-meta">EPISODE {num}</p></div></div>
<p class="hub-description" id="podcast-episode-title">{esc(title)}</p><div class="hub-links"><a href="https://youtu.be/{video}" target="_blank" rel="noopener noreferrer">Watch on YouTube ↗</a></div></section>"""
    issues = notes(read('docs/editorial/series.json')['issues'])
    n, url, headline, published, excerpt = issues[0]
    arrow = '<span aria-hidden="true">↗</span>'
    def article(row):
        return f'<a href="{row[1]}">{esc(row[2])} {arrow}</a>'
    recent = ''.join(article(row) for row in issues[1:3])
    archive = ''.join(f'<li>{article(row)}<p>{esc(row[4])}</p></li>' for row in issues)
    cover = ('https://abvx.xyz/media/writing/runtime/c4f183b8891f672c238ddc17a10fc3231c596451ccdcad8ccd23b30866eb5d2a.webp'
             if n == 13 else 'assets/fw-poster.png')
    notes_html = f"""<section class="hub-notes" id="studio-notes" aria-labelledby="studio-notes-title"><p class="hub-label">READ · STUDIO NOTES</p>
<div class="hub-lead"><a class="hub-thumb" href="{url}" aria-label="Read {esc(headline)}"><img src="{cover}" alt="" width="1672" height="941" loading="lazy" decoding="async" referrerpolicy="no-referrer"></a><div><h3 id="studio-notes-title"><a href="{url}"><span>{esc(headline)}</span>{arrow}</a></h3><p class="hub-meta"><time datetime="{published}">{published.strftime('%d %b %Y').upper()} · ISSUE {n}</time></p></div></div><p class="hub-description">{esc(excerpt)}</p><div class="hub-recent" aria-label="Recent Studio Notes">{recent}</div></section>"""
    log = f"""<div class="field-update">
<p class="eyebrow">STUDIO LOG · {rel['published_at'][:10]}</p>
<h2>{esc(rel['name'] or tag)}</h2>
<p>Explore the latest published build and the production work behind it.</p>
<div><a href="{link}">Read release notes ↗</a><a href="{GH}/blob/main/docs/roadmap.md#next-release-goal">See the roadmap ↗</a></div></div>"""
    titles = selection(evidence['films'], profile['video_fallback'])
    if channel:
        titles = {row['id']: row['title'] for row in channel['films']}
    titles = {vid: display_title(raw) for vid, raw in titles.items()}
    playlist = profile['playlist']
    require(re.fullmatch(r'[\w-]+', playlist) and len(titles) == 6 and
            all(re.fullmatch(ID, k) and v for k,v in titles.items()), 'Invalid video selection')
    first = next(iter(titles))
    state = dict(profile=profile, counts=counts, date=str(date), release=rel,
                 podcast=video, studio_note=url, selected=list(titles), channel=channel)
    values = dict(counts, PLAYLIST=playlist, ID=first, TITLE=esc(titles[first]),
                  PODCAST=podcast_html, EPISODE=ep, NOTES=notes_html, LOG=log,
                  ARCHIVE=f'<summary>All Studio Notes ({len(issues)})</summary><ul>{archive}</ul>',
                  STATUS=f'Evidence updated {date} · <a href="{GH}/blob/main/skills/video-production-router/references/review-ledger.json">Full research list · {counts["reviews"]} entries</a> including untested tools.',
                  RELEASE=f'<a id="release" href="{link}" target="_blank" rel="noopener">{tag} <span>· {label} ↗</span></a>')
    js = render('app.js', dict(PLAYLIST=playlist, COUNTS=json.dumps(counts),
                PROFILE=json.dumps(profile), IDS=json.dumps(list(titles)), TITLES=json.dumps(titles)))
    html = render('index.html', dict(values, HASH=hashlib.sha256(js.encode()).hexdigest()[:14]))
    llms = render('llms.txt', dict(POD=video, NOTE=url, EPISODE=f'{ep} — {title}',
                  STATUS=('{date} · {films} completed stories across all formats, {trials} trials including partial and failed attempts, {methods} production methods and {profiles} detailed tool profiles. The wider research list contains {reviews} entries including untested tools.').format(date=date, **counts),
                  RELEASE=f'[Published {label} {tag}]({link})'))
    require(not out.exists(), 'Choose a new output directory')
    out.mkdir()
    for name in ('assets','quadlab','vendor'):
        shutil.copytree(assets/name, out/name)
    for name in ('style.css','process-scroll.css','process-scroll.js','playlist.js','tonfeld.js','robots.txt'):
        shutil.copyfile(assets/name, out/name)
    (out/'sitemap.xml').write_text(re.sub(r'<lastmod>.*?</lastmod>', f'<lastmod>{dt.datetime.now(dt.timezone.utc).date()}</lastmod>', (assets/'sitemap.xml').read_text()))
    for name, body in [('index.html',html),('app.js',js),('llms.txt',llms),('snapshot.json',json.dumps(state,indent=2,ensure_ascii=False)+'\n')]:
        require(not re.search(r'@@[A-Z_]+@@', body) and 'OGhqLts5ZBM' not in body, name)
        (out/name).write_text(body)
    print(tag, ep, video, url, counts, first)


if __name__ == '__main__':
    build(Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_text()), Path(sys.argv[3]))
