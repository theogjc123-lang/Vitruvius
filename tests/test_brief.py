"""Briefs: the map holds what was asked, whole and unchanged, and no plan guesses."""
import csv, json, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'colab')]
import brief_lessons as T, brief_words as B, split_packs as S
ROWS = list(csv.DictReader((ROOT / 'next_class/brief_v1_sources.csv').open(encoding='utf-8'))); TEXT = [[c['parts'][0]['text'] for c in json.loads(l)['contents']] for l in (ROOT / 'next_class/brief_v1.jsonl').read_text(encoding='utf-8').splitlines()]


class Brief(unittest.TestCase):
    def test_check(self):
        t = 'create_object WOLF {\n number_of_objects 2\n}'; self.assertEqual([w for w, _ in T.asked('Hills, and no wolves. Palms instead of pines.')], ['palms', 'hills']); self.assertIn('palms', T.unfit('palms and wolves', t)); self.assertNotIn('wolves', T.unfit('palms and wolves', t)); self.assertIn('flat, but there are hills', T.unfit('No hills', 'create_elevation 7 { }'))

    def test_maps(self):
        teach = dict(S.halls()[0]); n = 0
        for r, (q, a) in zip(ROWS, TEXT):
            self.assertTrue(not r['map'] or r['map'] in teach); self.assertFalse(re.search(r'https?:|www\.|\w@\w+\.com', a))
            if r['form'] != 'whole': continue
            code = T.library.FENCE.search(a)[2]; n += 1; self.assertFalse(T.unfit(q, code), r); self.assertFalse(T.library.unfinished(code) or T.G.lacks(code)); self.assertEqual(T.bare(code).split(), T.bare(T.clean(teach[r['map']])).split())
            for x in re.findall(r'^- \*\*.*', a, re.M):          # each command the answer quotes stands in the map
                for c in re.findall(r'`([^`]+)`', x): self.assertIn(c, re.sub(r'\s+', ' ', T.bare(code)), r)
        self.assertEqual(n, len(B.WHOLE))

    def test_plans(self):
        plans = [(r, a) for r, (_, a) in zip(ROWS, TEXT) if r['form'] == 'plan']; self.assertGreater(len(plans), 25)
        for r, a in plans: self.assertEqual(len(T.W.read_plan(a)), len(T.W.PLAN), r); self.assertNotIn('a few gentle hills', a)

    def test_exam(self):
        tasks = [json.loads(l) for l in (ROOT / 'next_class/exam_brief.jsonl').read_text(encoding='utf-8').splitlines()]; words = {w for q, _ in TEXT for w in [q]}; self.assertEqual(len(tasks), 12); self.assertFalse(words & {t['question'] for t in tasks})
        self.assertEqual(sum(map(sum, T.mark({}, tasks).values())), 0); self.assertEqual(sum(map(sum, T.mark({t['id']: 'WOLF SHEEP PALM FORAGE' for t in tasks}, tasks).values())), 0); q, a = next((q, a) for r, (q, a) in zip(ROWS, TEXT) if r['form'] == 'whole'); self.assertTrue(all(T.mark({'x': a}, [{'id': 'x', 'checks': T.asked(q)}])['x']))


if __name__ == '__main__': unittest.main()
