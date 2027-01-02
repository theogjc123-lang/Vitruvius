"""Run with the Python that has genieutils-py: python tests/test_buildings.py"""
import json, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts')]
LESSONS = [json.loads(l)['contents'] for l in (ROOT / 'next_class/buildings_v1.jsonl').open(encoding='utf-8')]
try: import genieutils
except ImportError: genieutils = None


class Buildings(unittest.TestCase):
    def test_shape(self):
        self.assertEqual(len({c[0]['parts'][0]['text'] for c in LESSONS}), len(LESSONS))
        for c in LESSONS:
            self.assertEqual([t['role'] for t in c], ['user', 'model'] * (len(c) // 2))
            for t in c: self.assertEqual(t['parts'][0]['text'].count('```') % 2, 0)

    @unittest.skipUnless(genieutils, 'needs genieutils-py')
    def test_all_are_proved_again_and_are_in_the_file(self):
        import building_lessons as B
        self.assertEqual({json.dumps(t, ensure_ascii=False) for t, _ in B.rows()}, {json.dumps([t['parts'][0]['text'] for t in c], ensure_ascii=False) for c in LESSONS})

    @unittest.skipUnless(genieutils, 'needs genieutils-py')
    def test_a_wrong_age_is_noticed(self):
        import building_lessons as B
        d = B.D[0]
        with self.assertRaises(AssertionError): B.prove(d, B.script(d).replace('= (102, -1', '= (101, -1'))


if __name__ == '__main__': unittest.main()
