"""Run: python3 tests/test_wishes.py     Replays every conversation: each change must fit the map as it then stands, and the last answer must be the sum of all of them."""
import csv, json, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'colab')]
import library, tune_lessons as T, wish_lessons as W
TEXT = [[x['parts'][0]['text'] for x in json.loads(l)['contents']] for l in (ROOT / 'next_class/wishes_v1.jsonl').read_text(encoding='utf-8').splitlines()]
ROWS = list(csv.DictReader((ROOT / 'next_class/wishes_v1_sources.csv').open(encoding='utf-8'))); CODE = re.compile(r'```\w+\n(.*?)\n```', re.S)
REAL = [(r, t) for r, t in zip(ROWS, TEXT) if r['map'] != 'Rubicon']; HAND = [t for r, t in zip(ROWS, TEXT) if r['map'] == 'Rubicon']


class Wishes(unittest.TestCase):
    def test_form(self):
        self.assertEqual(len(ROWS), len(TEXT)); self.assertEqual(len({t[0] + t[2] for t in TEXT}), len(TEXT)); self.assertEqual(len(HAND), 6)
        for t in TEXT: self.assertEqual(len(t) % 2, 0); self.assertGreaterEqual(len(t), 6); self.assertLess(sum(map(len, t)), 30001); self.assertNotIn('fishs', ''.join(t)); self.assertNotRegex(''.join(t), r'https?://|@\w+\.\w')

    def test_every_step_fits_and_the_end_is_the_sum(self):
        backs = 0
        for r, t in REAL:
            start = now = CODE.findall(t[0])[0]
            for q, a in zip(t[:-2:2], t[1:-2:2]):
                got = CODE.findall(a)
                if 'This goes out:' in a: self.assertEqual(len(got), 2); self.assertEqual(now.count(got[0]), 1, r); now = now.replace(got[0], got[1]); backs += 'As it was' in a
                elif got: self.assertEqual(len(got), 1); self.assertIn(got[0], now); bad = CODE.findall(q)[0]; self.assertTrue(W.ill(now.replace(got[0], bad), now), r)
            self.assertEqual(CODE.findall(t[-1]), [now], r); self.assertNotEqual(now, start); self.assertFalse(T.V.worse(now, start)); self.assertEqual(library.unfinished(now), library.unfinished(start))
            told = re.findall(r'^- .*$', t[-1], re.M); self.assertTrue(told)
            for new in re.findall(r'(?:became|,|:) `([^`]+)`(?: is new)?(?=,|$)', '\n'.join(told), re.M): self.assertIn(new, re.sub(r'[ \t]+', ' ', T.bare(now)))
        self.assertGreater(backs, 20)

    def test_nothing_from_the_exams(self):
        teach, _, fresh, families = W.S.halls(); held = {families[n] for n, _ in fresh}; mine = {n for n, _ in teach}; hidden = W.L.paper_shapes()
        for r, t in REAL: self.assertIn(r['map'], mine); self.assertNotIn(families[r['map']], held); self.assertFalse(W.S.shapes('\n'.join(t)) & hidden)

    def test_the_rubicon(self):
        self.assertEqual(HAND and sorted(map(str, HAND)), sorted(str(x) for *_, x in W.by_hand()))
        for t in HAND:
            for m in CODE.findall(t[-1]):
                if '<LAND_GENERATION>' in m: self.assertEqual(W.check_rms.check(m), []); self.assertIn('accumulate_connections', m); self.assertIn('/* Vitruvio Factum */', m); self.assertEqual(m.count('min_distance_to_players 16'), m.count('max_distance_to_players 19'))
        wide = next(t for t in HAND if 'const int BANK = 9' in t[-1]); self.assertIn('terrain_size BEACH 3 0', wide[-1]); self.assertNotIn('create_connect_land_zones 11 21', wide[-1]); self.assertNotIn('terrain_size BEACH 2 0', wide[-1])


if __name__ == '__main__': unittest.main()
