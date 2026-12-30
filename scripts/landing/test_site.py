import unittest
from unittest.mock import patch
import datetime as dt
import json
import channel
from build import display_title, article_title, selection, release, podcast, notes, read, GH


class Site(unittest.TestCase):
    def test_display_title(self):
        for raw, expected in [
            ('Robot on a Ball #Picasso #Robotics', 'Robot on a Ball'),
            ('Studio #12 #AI', 'Studio #12'),
            ('C# and #AI in 3D', 'C# and #AI in 3D'),
            ('#OnlyTag #Second', '#OnlyTag #Second'),
            ('#AI in cinema #Cinema', '#AI in cinema'),
            ('Music #музыка #AI_2026', 'Music'),
        ]:
            self.assertEqual(display_title(raw), expected)

    def test_article_headings(self):
        self.assertEqual(article_title('# ABVX metadata\n# Real headline'), 'Real headline')
        with self.assertRaises(ValueError):
            article_title('# ABVX metadata')
        self.assertEqual(notes(read('docs/editorial/series.json')['issues'])[-1][2],
                         'Making AI Video Production Repeatable')

    def test_release_order_and_drafts(self):
        def row(n, draft=False):
            tag = f'v0.{n}.0'
            return dict(tag_name=tag, published_at=f'2026-12-{n}', draft=draft, name=tag,
                        html_url=GH+'/releases/tag/'+tag, prerelease=True)
        self.assertEqual(release([row(22, True),row(19),row(20)])['tag_name'], 'v0.20.0')
        with self.assertRaises(ValueError):
            release([row(22, True)])

    def test_episode_order(self):
        def row(n, state='owner_reported_published'):
            return dict(id=str(n),basis=state,index_note=f'Test | Beyond the Render #{n} · https://youtu.be/0123456789A')
        self.assertEqual(podcast([row(10),row(11,'review'),row(9)])[0],10)
        with self.assertRaises(ValueError):
            podcast([row(9),row(9)])

    def test_selection(self):
        base = read('docs/public-profile.json')['video_fallback']
        def film(video):
            return dict(basis='owner_reported_published',index_note='Film · https://youtu.be/'+video)
        old, lead, new = film('0123456789A'), film(base[0]['id']), film('0123456789B')
        self.assertEqual(next(iter(selection([old],base))),base[0]['id'])
        second = film('0123456789C')
        episode = dict(old,index_note='Beyond the Render #6 · https://youtu.be/0123456789D')
        selected = selection([dict(old,basis='accepted'),new,episode,new,second,lead,old],base)
        self.assertEqual(list(selected),['0123456789B','0123456789C',*list(v['id'] for v in base[:4])])
        self.assertEqual(next(iter(selected)),'0123456789B')
        self.assertNotIn('0123456789A',selected)

    def test_cross_playlist_updates(self):
        now = dt.datetime(2026, 12, 29, tzinfo=dt.timezone.utc)
        def upload(day, title='Demo'):
            return dict(source='youtube', url=channel.WATCH + f'{day:011d}', title=title,
                        publishedAt=f'2026-12-{day:02d}T00:00:00Z')
        rows = [upload(i) for i in range(1, 8)]
        before = channel.select(rows, {}, now)
        rows.extend([upload(8),upload(9,'Hello | Beyond the Render #6'),
                     upload(30),upload(8),dict(upload(12),source='other')])
        after = channel.select(rows, before, now)
        self.assertEqual([x['id'] for x in after['films']],[f'{i:011d}' for i in range(8,2,-1)])
        self.assertEqual(after['episode'],[6,'00000000009','Hello'])
        self.assertEqual(channel.select(rows[::-1],after,now),after)
        with self.assertRaisesRegex(ValueError, 'Older feed'):
            channel.select(rows[:7],after,now)
        with self.assertRaises(ValueError):
            channel.select(rows[:2],after,now)

    def test_channel_identity_and_outage(self):
        feed = ('<feed xmlns="http://www.w3.org/2005/Atom" '
                'xmlns:yt="http://www.youtube.com/xml/schemas/2015">'
                '<entry><yt:channelId>foreign</yt:channelId></entry></feed>')
        self.assertEqual(channel.atom(feed), [])
        prior = dict(channel=dict(films=[{'id':'0123456789A'}]))
        with patch.dict('os.environ',GITHUB_EVENT_NAME='schedule'), patch.object(
                channel,'fetch',side_effect=[json.dumps(prior),OSError(),OSError(),OSError()]):
            with patch('builtins.print'), self.assertRaises(RuntimeError):
                channel.refresh()

    def test_uploads_backup_and_scheduled_skip(self):
        rows = [dict(source='youtube', url=channel.WATCH + f'{i:011d}', title='Film',
                     publishedAt=f'2024-01-0{i}T00:00:00Z') for i in range(1, 8)]
        previous = channel.select(rows[:6], {}, dt.datetime.now(dt.timezone.utc))
        previous['episode'] = [5, 'F-nacy3qG2s', 'Podcast']
        saved = json.dumps(dict(channel=previous))
        error = channel.HTTPError(channel.ATOM, 503, 'Unavailable', {}, None)
        with patch.dict('os.environ', GITHUB_EVENT_NAME='schedule', GITHUB_OUTPUT=''), patch(
                'builtins.print') as log, patch.object(channel, 'fetch',
                side_effect=[saved, error, b'backup', saved, error, OSError(), b'[]']) as fetch, patch.object(
                channel, 'atom', return_value=rows):
            new = channel.refresh()
            self.assertEqual(fetch.call_args.args, (channel.UPLOADS,))
            self.assertEqual(new['films'][0]['id'], '00000000007')
            self.assertEqual(new['episode'], previous['episode'])
            log.assert_any_call('::warning::Channel source unavailable', channel.ATOM, 'HTTP 503')
            self.assertEqual(channel.refresh(), previous)
            log.assert_called_with('Channel changed:', False)

    def test_unpublished_note(self):
        rows = read('docs/editorial/series.json')['issues']
        published = notes(rows)
        new = dict(rows[-1], id='studio-notes-999', state='draft',
                   blog_url='https://abvx.xyz/writing/example')
        self.assertEqual(notes(rows + [new]), published)
        new['state'] = 'published_owner_report'
        self.assertEqual(notes([new] + rows)[0][0], 999)


if __name__ == '__main__':
    unittest.main()
