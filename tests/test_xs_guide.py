"""The lessons and the exam on the XS language.    python3 tests/test_xs_guide.py      (needs xs-check, from AoE2ScenarioParser or XS_CHECK=path; UGC=docs/general/xs looks up the sources as well)"""
import json, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import xs_guide_lessons as G


class Xs(unittest.TestCase):
    def test_built(self):
        """lessons() stops by itself if the checker refuses a good script or accepts a broken one, and if a function has no lesson."""
        made = dict(G.lessons()); rows = [json.loads(l)['contents'] for l in (ROOT / 'next_class/xs_guide_v1.jsonl').read_text(encoding='utf-8').splitlines()]
        self.assertTrue({m[0]['parts'][0]['text']: m[1]['parts'][0]['text'] for m in rows} == made, 'build the lessons again'); self.assertGreaterEqual(len(made), 950)
        self.assertFalse(made.keys() & {json.loads(l)['question'] for l in (ROOT / 'exam/xs.jsonl').read_text(encoding='utf-8').splitlines()})

    @unittest.skipUnless(G.checker(), 'needs xs-check')
    def test_checker_is_awake(self):
        self.assertTrue(G.check('void main() {\n    int a = 1;\n    a += 2;\n}\n')); self.assertFalse(G.check('void main() {\n    int a = 1;\n    a = a + 2;\n}\n'))
        self.assertTrue(G.check('void main() {\n    xsChatData("50% done");\n}\n')); self.assertTrue(G.check('void main() {\n    xsChatData("1 is lost");\n}\n'))

    def test_sums(self):
        for e, r in (('9 * 5.5', '49'), ('5.5 * 9', '49.500000'), ('7 / 1.1', '6'), ('17 / 6', '2'), ('5.0 / 2', '2.500000'), ('5 * 5.5 / 2', '13')): self.assertEqual(str(G.reckon(e)), r)          # the guide's own examples

    def test_exam(self):
        self.assertTrue(all(ok for v in G.mark(G.BEST).values() for ok, _ in v)); self.assertFalse(any(ok for v in G.mark({}).values() for ok, _ in v))


if __name__ == '__main__': unittest.main()
