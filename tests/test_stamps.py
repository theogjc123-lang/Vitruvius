"""python tests/test_stamps.py"""
import json, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts')]
import stamp_lessons as L
LESSONS = [[t['parts'][0]['text'] for t in json.loads(l)['contents']] for f in ('stamps_v1', 'modern_v1') for l in (ROOT / f'next_class/{f}.jsonl').open(encoding='utf-8')]


class Stamps(unittest.TestCase):
    def test_the_file_is_what_the_script_proves(self):
        self.assertEqual(sorted(LESSONS), sorted(t for t, _ in L.rows()))
        for c in LESSONS:
            self.assertEqual(len(c) % 2, 0)
            for t in c: self.assertEqual(t.count('```') % 2, 0)

    def test_maps_of_others_are_whole_named_and_never_signed_as_ours(self):
        for f, who in (('TechChariot/Forced_Sudden_Death.rms', 'TechChariot'), ('TravisWestura/Math Trig July 2026.rms', 'Travis Westura')):
            a = [x for c in LESSONS for x in c if L.read(f).strip() in x]
            self.assertEqual(len(a), 1); self.assertIn(who, a[0]); self.assertNotIn('Vitruvio Factum', a[0])

    def test_maths_runs_from_left_to_right(self):
        self.assertEqual(L.value('(2 + 3 * 4)'), 20); self.assertEqual(L.value('(-5.9 % -7 + 10)'), 5); self.assertEqual(L.value('(5 / 0)'), 0)

    def test_a_hole_in_the_line_is_noticed(self):
        old = L.walk
        try:
            L.walk = lambda *a: [p for i, p in enumerate(old(*a)) if i not in (20, 21, 22)]
            with self.assertRaises(AssertionError): L.prove('ring', 'water')
        finally: L.walk = old


if __name__ == '__main__': unittest.main()
