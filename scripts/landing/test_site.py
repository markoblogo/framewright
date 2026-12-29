import unittest
from build import selection, release, podcast, notes, read, GH


class Site(unittest.TestCase):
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
