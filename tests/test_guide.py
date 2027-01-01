"""The lessons and the exam from Zetnus's guide.    python3 tests/test_guide.py      (GUIDE=guide.txt looks up every source as well)"""
import json, os, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import doctor, guide_lessons as G


class Guide(unittest.TestCase):
    def test_built(self):
        """lessons() stops by itself at any fault of a checker, at a question asked before, and at a source that is not in the guide."""
        made = {q: a for q, a in G.lessons()}; rows = [json.loads(l)['contents'] for l in (ROOT / 'next_class/guide_v1.jsonl').read_text(encoding='utf-8').splitlines()]
        self.assertEqual({m[0]['parts'][0]['text']: m[1]['parts'][0]['text'] for m in rows}, made); self.assertGreaterEqual(len(made), 780)
        self.assertFalse(made.keys() & {json.loads(l)['question'] for l in (ROOT / 'exam/guide.jsonl').read_text(encoding='utf-8').splitlines()})

    def test_every_fact_has_a_source(self): self.assertTrue(all(len(a) > 15 for a, *_ in G.facts()))

    def test_sums(self):
        s = dict(G.sums()); self.assertTrue(s['What does `(2 + 3 * 4)` give in a map script?'].startswith('20.')); self.assertIn('480 by 480', s['How many tiles wide is a Ludicrous map, and what is it called in a script?'])
        self.assertTrue(s['How long is a cliff of length 4?'].startswith('15 tiles')); self.assertTrue(s['How do I connect only player 2 with player 7?'].count('-8 -3') == 1)

    def test_exam(self):
        self.assertTrue(all(ok for v in G.mark(G.BEST).values() for ok, _ in v)); self.assertFalse(any(ok for v in G.mark({}).values() for ok, _ in v))

    def test_the_doctor_knows_a_pool(self):
        pool = '<LAND_GENERATION>\nbase_terrain GRASS\n<OBJECTS_GENERATION>\ncreate_object_group HERD {\n  add_object DLC_COW 50\n  add_object DLC_COW_B 50\n}\ncreate_object HERD {\n  number_of_objects 4\n}\n'
        self.assertFalse([f for f in doctor.examine(pool) if 'HERD' in f.what])


if __name__ == '__main__': unittest.main()
