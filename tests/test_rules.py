"""Real AI rules: sound, truly told, and changed in one thing only."""
import csv, json, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / 'scripts')]
import rule_lessons as T, rule_words as W
ROWS = list(csv.DictReader((ROOT / 'next_class/rules_v1_sources.csv').open(encoding='utf-8'))); TEXT = [[c['parts'][0]['text'] for c in json.loads(l)['contents']] for l in (ROOT / 'next_class/rules_v1.jsonl').read_text(encoding='utf-8').splitlines()]; TASKS = [json.loads(l) for l in (ROOT / 'next_class/exam_rules.jsonl').read_text(encoding='utf-8').splitlines()]
rule = lambda t: T.FENCE.search(t)[1].strip(); tree = lambda c: T.plain(T.P.tree(c)[0][0])


class Rules(unittest.TestCase):
    def test_words(self):
        x = tree('(defrule (nand (goal gl-a 1) (food-amount >= 50)) (game-time > 90) => (up-modify-goal gl-a g:+ gl-b) (disable-self))'); when, then = W.tell(x)
        self.assertEqual(when, ['- not all of these together:', '  - the goal `gl-a` is 1', '  - I have at least 50 food', '- the game has lasted more than 90 seconds (1 minute 30)']); self.assertEqual(then[0], '- add what stands in the goal `gl-b` to the goal `gl-a`')
        self.assertRaises(W.Untold, W.tell, tree('(defrule (true) => (up-jump-rule -1))')); self.assertEqual(len(T.cut('(defrule (true) ; a ) here\n=> (chat-to-all ") (defrule"))\n(defrule (true) => (do-nothing))')), 2)

    def test_lessons(self):
        self.assertGreater(len(ROWS), 1700); self.assertEqual(len({q for q, _ in TEXT}), len(TEXT))
        for r, (q, a) in zip(ROWS, TEXT):
            good = rule(q if r['kind'] == 'read' else a); self.assertFalse(T.P.faults(good, loose=True), r)
            if r['kind'] == 'mend': self.assertTrue(T.P.faults(rule(q), loose=True), r)
            if r['kind'] == 'write': w, t = W.tell(tree(good)); self.assertIn(T.lines(w, t), q); [self.assertIn(f'`{n}`', q) for n in T.strange(tree(good))]
            if r['kind'] == 'read': w, t = W.tell(tree(good)); self.assertTrue(a.startswith(T.lines(w, t)))
            if r['kind'] == 'change': old, new = ({str(y) for y in tree(rule(x))} for x in (q, a)); self.assertLessEqual(len(old ^ new), 2, r); self.assertTrue(old ^ new)

    def test_exam(self):
        self.assertEqual(len(TASKS), 20); shown = {rule(x) for r, x in ((r, y) for r, t in zip(ROWS, TEXT) for y in t if '```' in y)}; self.assertFalse([t for t in TASKS if rule(t['model_answer']) in shown])
        self.assertEqual(sum(map(sum, T.mark({t['id']: t['model_answer'] for t in TASKS}).values())), 60); self.assertEqual(sum(map(sum, T.mark({}).values())), 0)
        a, b = (T.key(tree(f'(defrule {f} => (train archer))')) for f in ('(can-train archer) (population > 4)', '(population >= 5) (can-train archer)')); self.assertEqual(a, b); self.assertNotEqual(a, T.key(tree('(defrule (population >= 4) (can-train archer) => (train archer))')))


if __name__ == '__main__': unittest.main()
