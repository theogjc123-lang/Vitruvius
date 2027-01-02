"""python tests/test_blast.py"""
import json, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts')]
import blast_lessons as B
LESSONS = [[t['parts'][0]['text'] for t in json.loads(l)['contents']] for l in (ROOT / 'next_class/blast_v1.jsonl').open(encoding='utf-8')]


class Blast(unittest.TestCase):
    def test_the_file_is_what_the_script_proves(self): self.assertEqual(sorted(LESSONS), sorted(t for t, _ in B.rows()))
    def test_both_ways_of_writing(self): self.assertEqual(B.new(4, 1), 262145); self.assertEqual(divmod(1274, 256), (4, 250))


if __name__ == '__main__': unittest.main()
