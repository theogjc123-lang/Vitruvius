"""Run with the Python that has genieutils-py: python tests/test_bonus.py"""
import json, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts')]
LESSONS = [json.loads(l)['contents'] for l in (ROOT / 'next_class/bonus_v1.jsonl').open(encoding='utf-8')]
try: import genieutils
except ImportError: genieutils = None


class Bonus(unittest.TestCase):
    def test_shape(self):
        self.assertEqual(len({c[0]['parts'][0]['text'] for c in LESSONS}), len(LESSONS))
        for c in LESSONS: self.assertEqual([t['role'] for t in c], ['user', 'model']); self.assertEqual(c[1]['parts'][0]['text'].count('```') % 2, 0)

    @unittest.skipUnless(genieutils, 'needs genieutils-py')
    def test_the_bonuses_in_the_file_hold_when_played(self):
        import bonus_lessons as B
        texts = [c[1]['parts'][0]['text'] for c in LESSONS]
        for d in B.D: code = B.script(d); self.assertTrue(any(code.strip() in t for t in texts), d[:2]); B.prove(d, code)

    @unittest.skipUnless(genieutils, 'needs genieutils-py')
    def test_a_wrong_second_step_is_noticed(self):
        import bonus_lessons as B
        with self.assertRaises(AssertionError): B.prove(B.D[1], B.good2.replace('0.8889', '0.8'))


if __name__ == '__main__': unittest.main()
