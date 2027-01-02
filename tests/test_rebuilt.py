"""Run with the Python that has genieutils-py: python tests/test_rebuilt.py"""
import json, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts')]
LESSONS = [json.loads(l)['contents'] for l in (ROOT / 'next_class/rebuilt_v1.jsonl').open(encoding='utf-8')]
try: import genieutils
except ImportError: genieutils = None


class Rebuilt(unittest.TestCase):
    def test_shape(self):
        self.assertEqual(len({c[0]['parts'][0]['text'] for c in LESSONS}), len(LESSONS))
        for c in LESSONS:
            self.assertEqual([t['role'] for t in c], ['user', 'model'] * (len(c) // 2)); self.assertLess(sum(len(t['parts'][0]['text']) for t in c), 30000)
            self.assertIn('Vitruvio Factum', c[1]['parts'][0]['text'])
            for t in c: self.assertEqual(t['parts'][0]['text'].count('```') % 2, 0)

    @unittest.skipUnless(genieutils, 'needs genieutils-py')
    def test_every_script_in_the_file_builds_its_mod(self):
        import rebuilt_lessons as R
        done = set()
        for c in LESSONS:
            code = re.search(r'```python\n(.*?)\n```', c[1]['parts'][0]['text'], re.S)[1]; civ = re.search(r"^CIV = '(\w+)'", code, re.M)[1]
            if code not in done: done.add(code); R.prove(civ, code + '\n')
        self.assertEqual(len(done), len(R.CIV))

    @unittest.skipUnless(genieutils, 'needs genieutils-py')
    def test_a_forgotten_owner_is_noticed(self):
        import rebuilt_lessons as R
        bad = R.script('Franks').replace('int(number == owner)', '1')
        with self.assertRaises(AssertionError): R.prove('Franks', bad)

    @unittest.skipUnless(genieutils, 'needs genieutils-py')
    def test_our_new_names_are_not_in_the_game_already(self):
        import dat_stage as Z, tech_lessons as T, unit_lessons as U
        for ours, theirs in ((T.T, Z.TECHS), (U.D, Z.UNITS)):
            known = {(r[k] or '').lower() for r in theirs.values() for k in r if 'name' in k}
            for r in ours: self.assertNotIn(r[1].lower(), known)


if __name__ == '__main__': unittest.main()
