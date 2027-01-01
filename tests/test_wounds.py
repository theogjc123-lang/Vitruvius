"""The lessons of bug and cure: each script is broken where the answer says so, and each cure is the map's own text.    python3 tests/test_wounds.py"""
import csv, json, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import wound_lessons as W
code = lambda t: re.findall(r'```rms\n(.*?)\n```', t, re.S)
ROWS = [[t['parts'][0]['text'] for t in json.loads(l)['contents']] for l in (ROOT / 'next_class/wounds_v1.jsonl').read_text(encoding='utf-8').splitlines()]
FROM = list(csv.DictReader((ROOT / 'next_class/wounds_v1_sources.csv').open(encoding='utf-8'))); TASKS = [json.loads(l) for l in (ROOT / 'exam/wounds.jsonl').read_text(encoding='utf-8').splitlines()]


class Wounds(unittest.TestCase):
    def test_broken_and_mended(self):
        self.assertEqual(len(ROWS), 1000); self.assertEqual(len(FROM), 1000); self.assertEqual(len({q for q, _ in ROWS}), 1000)
        raw = {n: W.squeeze(W.tidy((ROOT / n).read_text(encoding='utf-8', errors='replace'))) for n in {r['map'] for r in FROM}}
        for i, ((q, a), r) in enumerate(zip(ROWS, FROM), 1):
            sick, cures = code(q), code(a); self.assertEqual(len(sick), 1, i); self.assertEqual(q.count('```') + a.count('```'), 2 * (1 + len(cures)), i)
            if r['form'] == 'sound': self.assertEqual(W.found(sick[0]), [], i); self.assertFalse(cures); self.assertIn(W.squeeze(sick[0].split('\n', 1)[1]), raw[r['map']], i); continue
            self.assertTrue(W.found(sick[0]), i)
            if r['form'] == 'whole map': self.assertEqual(W.squeeze(cures[0]), raw[r['map']], i); continue
            if r['form'] == 'two lines': cures = cures[1:]
            else: self.assertEqual(len(cures), len(r['faults'].split('; ')), i)
            if 'space in rnd' not in r['faults']:
                for c in cures: self.assertIn(W.squeeze(c), raw[r['map']], i)          # the cure is the map's own text

    def test_exam(self):
        self.assertEqual(len(TASKS), 24); best = {t['id']: 'I find no fault.' if t['kind'] == 'sound' else W.fence(t['good']) for t in TASKS}
        self.assertEqual([k for k, v in W.mark(best, TASKS).items() if not all(v)], []); self.assertFalse(any(any(v) for v in W.mark({}, TASKS).values()))
        same = {t['id']: 'Something is wrong.\n\n' + t['question'] for t in TASKS}; self.assertEqual([k for k, v in W.mark(same, TASKS).items() if all(v)], [])          # the broken script given back earns no full marks
        maps = {r['map'] for r in FROM}; self.assertFalse(maps & {t['map'] for t in TASKS})
        for t in TASKS:
            mine = {s for s in W.shapes(t['sound']) if len(s) > 60}
            for q, _ in ROWS: self.assertLessEqual(len(mine & W.shapes(code(q)[0])), max(2, len(mine) // 2), t['id'])


if __name__ == '__main__': unittest.main()
