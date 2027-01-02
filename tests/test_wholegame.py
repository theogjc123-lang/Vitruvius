"""Run with the Python that has genieutils-py: python tests/test_wholegame.py"""
import json, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts')]
LESSONS = [json.loads(l)['contents'] for l in (ROOT / 'next_class/wholegame_v1.jsonl').open(encoding='utf-8')]
try: import genieutils
except ImportError: genieutils = None


class WholeGame(unittest.TestCase):
    def test_shape(self):
        self.assertEqual(len({c[0]['parts'][0]['text'] for c in LESSONS}), len(LESSONS))
        for c in LESSONS:
            self.assertEqual([t['role'] for t in c], ['user', 'model'] * (len(c) // 2))
            for t in c: self.assertEqual(t['parts'][0]['text'].count('```') % 2, 0)
            for code in re.findall(r'```python\n(.*?)\n```', '\n'.join(t['parts'][0]['text'] for t in c if t['role'] == 'model'), re.S): compile(code, 'lesson', 'exec')

    @unittest.skipUnless(genieutils, 'needs genieutils-py')
    def test_all_scripts_do_what_they_say_and_are_in_the_file(self):
        import whole_game_lessons as W
        made = {json.dumps(t, ensure_ascii=False) for t, _ in W.rows()}          # builds and proves every one again
        self.assertEqual(made, {json.dumps([t['parts'][0]['text'] for t in c], ensure_ascii=False) for c in LESSONS})

    @unittest.skipUnless(genieutils, 'needs genieutils-py')
    def test_a_wrong_measure_is_noticed(self):
        import whole_game_lessons as W
        rules = [('hp', 2)]
        with self.assertRaises(AssertionError): W.prove(rules, W.script(rules).replace('* 2)', '* 3)'))


if __name__ == '__main__': unittest.main()
