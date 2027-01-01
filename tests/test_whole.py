"""Whole maps in one answer: complete, signed, drawn as they say, and far from the exam."""
import csv, json, re, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import drawing as D, library, make_fifth_notebook as fifth, whole_lessons as X, whole_plans, workshop as W

ROWS = [[t['parts'][0]['text'] for t in json.loads(l)['contents']] for l in (ROOT / 'training/whole_v1.jsonl').read_text(encoding='utf-8').splitlines()]
KIND = [r['kind'] for r in csv.DictReader(open(ROOT / 'training/whole_v1_sources.csv', encoding='utf-8'))]
NAME = [r['map'] for r in csv.DictReader(open(ROOT / 'training/whole_v1_sources.csv', encoding='utf-8'))]
code_of = lambda t: library.FENCE.search(t)[2].strip()
WHOLE = [(n, q, a, code_of(a)) for (q, a), k, n in zip(ROWS, KIND, NAME) if k == 'whole']


class WholeMaps(unittest.TestCase):
    def test_complete_and_signed(self):
        self.assertGreater(len(WHOLE), 75); self.assertEqual(len(ROWS), len(KIND))
        for n, _, a, code in WHOLE:
            self.assertEqual(library.unfinished(code), [], n); self.assertEqual(W.whole_faults(code), [], n); self.assertEqual(library.faults(a), [], n)
            self.assertRegex(code.splitlines()[-1], library.SIGNED); self.assertEqual(len(library.SIGNED.findall(code)), 1); self.assertGreater(len(code), 5000, n)

    def test_unfinished_is_seen(self):
        """Wherever a whole map is cut, the program notices."""
        for n, _, _, code in WHOLE[:12]:
            self.assertTrue(library.whole(code), n)
            for at in range(0, len(code) - 1, 97): self.assertFalse(library.whole(code[:at]), (n, at))
            for section in ('LAND_GENERATION', 'TERRAIN_GENERATION', 'OBJECTS_GENERATION'): self.assertTrue(library.unfinished(re.sub(rf'<{section}>[^<]*', '', code)), section)

    def test_every_shape_is_on_the_map(self):
        drawn = {r[0]: r[3] for r in X.layouts()} | {r[1]: r[4] for r in whole_plans.maps()}
        for n, _, _, code in WHOLE:
            text, lands = drawn[n], re.findall(r'terrain_type (\w+)\s+land_position (\d+) (\d+)([^}]*)', W.bare(code)); lands = [(s, int(x), int(y), rest) for s, x, y, rest in lands if 'assign_to' not in rest]
            for s in D.read(text)[0]:
                own = [l for l in lands if l[0] == s.soil]; self.assertTrue(own, (n, s))
                if s.n.get('height'): self.assertTrue(any(f"base_elevation {s.n['height']}" in l[3] for l in own), (n, s)); self.assertIn('<ELEVATION_GENERATION>', code)
                if s.verb == 'spot': self.assertTrue(any(abs(l[1] - s.points[0][0]) <= s.n['radius'] and abs(l[2] - s.points[0][1]) <= s.n['radius'] for l in own), (n, s))
            self.assertFalse([l for l in lands if 'base_elevation' in l[3] and D.sea(l[0])], 'water cannot be raised'); self.assertTrue(all(0 <= x <= 99 and 0 <= y <= 99 for _, x, y, _ in lands), n)

    def test_rivers_have_no_gap(self):
        for n, _, _, code in WHOLE:
            for label, size in D.SIZES.items():
                part = re.search(rf'if {label}\n((?:  #const .*\n)+)', code); wide = dict(re.findall(r'#const (\w+) (\d+)', part[1])) if part else {}
                for group in re.findall(r'/\* (?:line|edge) [^\n]*\n((?:create_land \{[^\n]*\n?)+)', code):
                    row = [(int(x) * size // 100, int(y) * size // 100, int(wide[b])) for x, y, b in re.findall(r'land_position (\d+) (\d+) base_size (\w+)', group)]
                    for (a, b, r), (c, d, q) in zip(row, row[1:]): self.assertLessEqual(max(abs(a - c), abs(b - d)), r + q + 1, (n, label))

    def test_honest(self):
        for _, a in ROWS: self.assertNotRegex(re.sub(r'```[\s\S]*?```', '', a), r'(?i)\b(?:I (?:have )?(?:tested|played|ran)|passes the size|builds in the)')
        for (q, a), k in zip(ROWS, KIND):
            if k == 'finished': self.assertEqual(bool(library.unfinished(code_of(q))), a.startswith('No')); self.assertFalse(library.unfinished(code_of(a if a.startswith('No') else q)))

    def test_apart_from_the_exam_and_the_old_runs(self):
        exam = (ROOT / 'exam/questions.jsonl').read_text(encoding='utf-8') + (ROOT / 'exam/workshop.jsonl').read_text(encoding='utf-8')
        for q, _ in ROWS: self.assertNotIn(json.dumps(q)[1:-1], exam)
        self.assertEqual(fifth.AT_MOST['whole_v1'], 0); self.assertIn('"whole_v1": 0', dict(enumerate(x for _, x in fifth.third.CELLS))[2])


if __name__ == '__main__': unittest.main()
