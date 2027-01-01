"""Small wishes: the numbers change as wished, and nothing else does."""
import csv, json, random, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'colab')]
import split_packs as S, tune_lessons as T
read = lambda n: (list(csv.DictReader((ROOT / f'next_class/{n}_sources.csv').open(encoding='utf-8'))), [[c['parts'][0]['text'] for c in json.loads(l)['contents']] for l in (ROOT / f'next_class/{n}.jsonl').read_text(encoding='utf-8').splitlines()])
ROWS, TEXT = read('tune_v1'); TASKS = [json.loads(l) for l in (ROOT / 'next_class/exam_tune.jsonl').read_text(encoding='utf-8').splitlines()]


class Tune(unittest.TestCase):
    def test_numbers(self):
        t = 'create_object RELIC\n{\n  number_of_objects 5 /* number_of_objects 9 */\n}'; self.assertEqual(T.get(t, 'number_of_objects'), 5); self.assertEqual(T.put(t, 'number_of_objects', 7), t.replace('5', '7')); self.assertEqual(T.add('create_object GOLD {\n  number_of_objects 5\n}', 'resource_delta 100'), 'create_object GOLD {\n  number_of_objects 5\n  resource_delta 100\n}')
        for c in TEXT:          # the greatest number of cliffs is never reached, so it is one more than was wished
            m = re.search(r'I want (\d+) to (\d+) cliffs', c[0])
            if m: self.assertIn(f'max_number_of_cliffs', c[1]); self.assertRegex(c[1], rf'max_number_of_cliffs\s+{int(m[2]) + 1}\b')

    def test_lessons(self):
        self.assertEqual(len(ROWS), len(TEXT)); self.assertGreater(len(ROWS), 550); self.assertEqual(len({t[0] for t in TEXT}), len(TEXT)); teach = {n for n, _ in S.halls()[0]}
        for r, t in zip(ROWS, TEXT):
            self.assertTrue(not r['map'] or r['map'] in teach); self.assertFalse(re.search(r'(?i)map pack|https?:|A little (more|less) (boars|sheep|deer|berry)', ' '.join(t)), r); self.assertEqual(t[1].count('```') % 2, 0)
            lo, hi = (re.findall(rf'{a}_distance_to_players\s+(\d+)', T.bare(t[1])) for a in ('min', 'max'))
            if r['kind'].endswith('nearer or farther') and ',' not in r['kind']: self.assertLessEqual(int(lo[-1]), int(hi[-1]), r)

    def test_exam(self):
        self.assertEqual(len(TASKS), 14); _, old, fresh, family = S.halls(); new = {n for n, _ in fresh}; away = {family[n] for n, _ in old + fresh}; self.assertTrue(all(t['map'] in new for t in TASKS)); self.assertFalse([r for r in ROWS if r['map'] and family[r['map']] in away])
        self.assertEqual(sum(map(sum, T.mark({t['id']: t['model_answer'] for t in TASKS}).values())), 42); self.assertEqual(sum(map(sum, T.mark({}).values())), 0); t = next(t for t in TASKS if t['check'][1] is not None); a, n = t['check']
        self.assertEqual(T.mark({t['id']: re.sub(rf'({a}\s+){n}\b', rf'\g<1>{n + 1}', t['model_answer'])}, [t])[t['id']][1:], [False, False])          # a wrong number earns no mark for it

    def test_more_chapters(self):
        rows, text = read('great_v2'); self.assertGreaterEqual(len(rows), 7); self.assertTrue(all(x[1].startswith('```rms\n') and x[1].endswith('```') for x in text)); old = (ROOT / 'training/great_v1.jsonl').read_text(encoding='utf-8'); self.assertFalse([1 for x in text if json.dumps(x[1], ensure_ascii=False)[1:-1] in old])


if __name__ == '__main__': unittest.main()
