"""The lessons and the exam on AI scripts, and the checker behind them.    python3 tests/test_ai_guide.py"""
import json, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import ai_guide_lessons as G, check_per as P, run_per


class Ai(unittest.TestCase):
    def test_built(self):
        """lessons() stops by itself if the checker refuses a good script or accepts a broken one, and if a command has no lesson."""
        made = dict(G.lessons()); rows = [json.loads(l)['contents'] for l in (ROOT / 'next_class/ai_guide_v1.jsonl').read_text(encoding='utf-8').splitlines()]
        self.assertTrue({m[0]['parts'][0]['text']: m[1]['parts'][0]['text'] for m in rows} == made, 'build the lessons again'); self.assertGreaterEqual(len(made), 1400)
        self.assertFalse(made.keys() & {json.loads(l)['question'] for l in (ROOT / 'exam/ai.jsonl').read_text(encoding='utf-8').splitlines()})

    def test_checker_is_awake(self):
        good = '(defrule\n    (can-train villager)\n=>\n    (train villager)\n)'; self.assertFalse(P.faults(good))
        for a, b in (('=>', ''), ('can-train', 'can-trane'), ('(train villager)', '(train villager 3)'), ('(train villager)', '(can-train villager)'), ('(train villager)', '(train house)'), ('(train villager)\n)', '(train villager)')): self.assertTrue(P.faults(good.replace(a, b)), b)

    def test_whole_ais_end_signed(self):
        for name in ('archer ai', 'militia rush', 'campaign rival', 'defender'):
            code = G.expand(next(c for h, _, _, c in G.records('ai_programs.txt') if h == f'whole {name}')); self.assertTrue(code.rstrip().endswith('; Vitruvio Factum'))

    def test_stage(self):
        goals, done = run_per.play('(defconst g 101)\n(defrule\n(true)\n=>\n(set-goal g 0)\n(disable-self)\n)\n(defrule\n(true)\n=>\n(up-modify-goal g c:+ 3)\n)', range(4)); self.assertEqual(goals['g'], 12)

    def test_exam(self):
        self.assertEqual([(i, w) for i, v in G.mark(G.BEST).items() for ok, w in v if not ok], []); self.assertFalse(any(ok for v in G.mark({}).values() for ok, _ in v))


if __name__ == '__main__': unittest.main()
