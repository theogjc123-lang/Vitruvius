"""Run: python3 -m unittest tests/test_warfare.py"""
import json, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import build_warfare_training as b, siege_lessons as s
from check_rms import check


class Warfare(unittest.TestCase):
    def setUp(self):
        self.sets = {'erudition_v1': b.build(b.EXERCISES), 'sieges_v1': b.build(s.EXERCISES)}

    def test_saved_files_are_current(self):
        for name, rows in self.sets.items():
            saved = [json.loads(l)['contents'] for l in (ROOT / f'training/{name}.jsonl').read_text(encoding='utf-8').splitlines()]
            self.assertEqual([(c[0]['parts'][0]['text'], c[1]['parts'][0]['text']) for c in saved], rows)

    def test_no_leftover_marks_and_clean_punctuation(self):
        for rows in self.sets.values():
            for q, a in rows:
                prose = re.sub(r'```.*?```', '', a, flags=re.S)
                self.assertNotRegex(prose, r'[{}]|\[\[|[;,:]\."', q)

    def test_every_passage_is_used(self):
        text = ' '.join(a for _, a in b.EXERCISES + s.EXERCISES)
        self.assertEqual([p for p in b.PASSAGES if '{' + p + '}' not in text], [])

    def test_blows_by_hand(self):
        self.assertEqual(s.blows('ram', 'stone'), 9)      # 1080 / (150-16)
        self.assertEqual(s.blows('treb', 'castle'), 12)   # 4800 / (250-8 + 200-11)

    def test_maps(self):
        for rows in self.sets.values():
            for q, a in rows:
                for code in re.findall(r'```rms\n(.*?)```', a, re.S):
                    self.assertFalse(check(code), q)


if __name__ == '__main__': unittest.main()
