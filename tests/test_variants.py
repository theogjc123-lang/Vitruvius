"""The map variants: each is what its game needs, nothing else of the map was touched, and no exam map is in a lesson."""
import csv, json, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'colab')]
import split_packs as S, variant_lessons as V
F = next(ROOT.glob('*/variants_v1.jsonl')); LESSONS = [[t['parts'][0]['text'] for t in json.loads(l)['contents']] for l in F.read_text(encoding='utf-8').splitlines()]
ROWS = list(csv.DictReader(F.with_name('variants_v1_sources.csv').open(encoding='utf-8'))); TASKS = [json.loads(l) for l in (ROOT / 'exam/variants.jsonl').read_text(encoding='utf-8').splitlines()]
code = lambda t: max(re.findall(r'```\w*\n(.*?)```', t, re.S), key=len, default='')


class Variants(unittest.TestCase):
    def test_whole_answers_are_what_was_asked(self):
        n = 0
        for (q, a), r in zip(LESSONS, ROWS):
            if r['form'] != 'whole': continue
            n += 1; kind = r['kind'].split()[0]; old, new = code(q), code(a); self.assertTrue(V.fulfilled(kind, new), r['line']); self.assertFalse(V.worse(new, old), r['line'])
        self.assertGreater(n, 60)

    def test_changes_by_hand_give_the_same_map(self):
        """Every line that is told to go is really in the file, at the line that is named."""
        for (q, a), r in zip(LESSONS, ROWS):
            if r['form'] != 'changes': continue
            lines = code(q).split('\n')
            for n, old in re.findall(r'(?:from|From) line (\d+)[^\n]*:\n\n```rms\n(.*?)```', a, re.S): self.assertIn(old.strip().split('\n')[0].strip(), lines[int(n) - 1], r['line'])
            for n, old in re.findall(r'Line (\d+), `([^`]*)`, becomes', a): self.assertEqual(old, lines[int(n) - 1].strip(), r['line'])

    def test_what_was_not_asked_stays(self):
        """Lands, woods and hills of a whole answer are the author's own, letter for letter"""
        for (q, a), r in zip(LESSONS, ROWS):
            if r['form'] != 'whole' or r['kind'].startswith('duel'): continue
            own = lambda t: [b[:3] for b in V.blocks(t) if b[0] != 'create_object']; self.assertEqual(own(code(q)), own(code(a)), r['line'])

    def test_exam(self):
        self.assertEqual(len(TASKS), 12); best = V.mark({t['id']: t['model_answer'] for t in TASKS}, TASKS); self.assertTrue(all(all(v) for v in best.values()), best)
        same = V.mark({t['id']: t['question'] for t in TASKS}, TASKS); self.assertFalse([k for k, v in same.items() if v[0] and next(t for t in TASKS if t['id'] == k)['kind'] != 'duel'])
        teach, old, fresh, family = S.halls(); away = {family[n] for n, _ in old + fresh}; names = {n for n, _ in fresh}; self.assertTrue(all(t['map'] in names for t in TASKS)); self.assertFalse([r['map'] for r in ROWS if r['map'] and family[r['map']] in away])

    def test_no_addresses(self):
        for q, a in LESSONS: self.assertFalse(V.LINK.search(q + a))


if __name__ == '__main__': unittest.main()
