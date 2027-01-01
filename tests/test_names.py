"""#const and #define: the lessons, the exam and the Map Doctor.    python3 tests/test_names.py"""
import json, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import doctor, library, names_lessons as N, plan_lessons
LAND = '<LAND_GENERATION>\nbase_terrain GRASS\n'; HERD = '<OBJECTS_GENERATION>\ncreate_object BEAST {\n  number_of_objects 2\n}\n'


class Names(unittest.TestCase):
    def test_lessons(self):
        rows = [json.loads(l)['contents'] for l in (ROOT / 'next_class/names_v1.jsonl').read_text(encoding='utf-8').splitlines()]; self.assertGreaterEqual(len(rows), 55)
        asked = {json.loads(l)['question'] for l in (ROOT / 'exam/names.jsonl').read_text(encoding='utf-8').splitlines()}
        for q, a in ((m[0]['parts'][0]['text'], m[1]['parts'][0]['text']) for m in rows):
            self.assertNotIn(q, asked); self.assertEqual(library.faults(a, q), [], q)
            for kind, code in library.FENCE.findall(a): self.assertFalse(kind == 'rms' and doctor.examine(code), q)

    def test_exam(self):
        self.assertTrue(all(ok for v in N.mark(N.BEST).values() for ok, _ in v)); self.assertFalse(any(ok for v in N.mark({}).values() for ok, _ in v))

    def test_healed(self):
        for bad in ('#define BEAST 158', '#const BEAST = 158', '#const 158 BEAST', 'const BEAST 158', '#constant BEAST 158'):
            got = doctor.mend(f'{bad}\n{LAND}{HERD}'); self.assertEqual(got['text'], f'#const BEAST 158\n{LAND}{HERD}', bad); self.assertEqual((len(got['done']), got['left']), (1, []), bad)
        flag = '<LAND_GENERATION>\nif WINTER\nbase_terrain SNOW\nendif\n'; self.assertEqual(doctor.mend('#const WINTER\n' + flag)['text'], '#define WINTER\n' + flag)

    def test_only_told(self):
        for bad, said in ((f'#define BEAST\n{LAND}{HERD}', 'I cannot know'), (f'#const WOLF 158\n{LAND}{HERD.replace("BEAST", "WOLF")}', 'already knows'), (f'#define OUTLAW\n{LAND}{HERD.replace("BEAST", "OUTLAW")}', 'needs its number')):
            got = doctor.mend(bad); self.assertEqual(got['text'], bad); self.assertIn(said, got['left'][0].what)

    def test_left_in_peace(self):
        """A flag with an idle number, a constant asked by `if`, and every real map."""
        for good in (f'#define HORIZONTAL 1\n{LAND}if HORIZONTAL\nendif\n', f'#const LENGTH 220\n{LAND}if LENGTH > 200\nendif\n'): self.assertEqual(doctor.naming(good), [])
        self.assertEqual([n for n, t in plan_lessons.distinct_maps() if doctor.naming(t)], [])


if __name__ == '__main__': unittest.main()
