"""python tests/test_painted.py"""
import json, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts')]
import painted_lessons as P
LESSONS = [[t['parts'][0]['text'] for t in json.loads(l)['contents']] for l in (ROOT / 'next_class/painted_v1.jsonl').open(encoding='utf-8')]


class Painted(unittest.TestCase):
    def test_the_file_is_what_the_script_proves(self):
        self.assertEqual(sorted(LESSONS), sorted(t for t, _ in P.rows()))

    def test_the_corners_of_the_screen(self):
        """Read from the game's picture of Fossil (level spine, ribs open to the right) and of Acropolif (the f stands on its foot)"""
        f = re.findall(r'terrain_type\s+SNOW\s+land_position (\d+) (\d+)', P.ACRO); up = [int(x) - int(y) for x, y in f]
        foot, head = f[up.index(min(up))], f[up.index(max(up))]
        self.assertGreater(int(foot[1]), int(foot[0])); self.assertGreater(int(head[0]), int(head[1]))
        self.assertEqual(P.place(8, 8, 17, 17), (50, 50)); self.assertEqual(P.place(9, 8, 17, 17), (51, 51)); self.assertEqual(P.place(8, 9, 17, 17), (48, 52))

    def test_a_hole_is_noticed(self):
        with self.assertRaises(AssertionError): P.prove('#############\n' * 2 + '##.........##\n' * 9 + '#############\n' * 2)

    def test_smaller_squares_would_leave_gaps(self):
        old = dict(P.DOTS)
        try:
            P.DOTS[240] = 3
            with self.assertRaises(AssertionError): P.prove(P.PICS['V'][3].strip())
        finally: P.DOTS.update(old)

    def test_own_maps_are_whole_and_others_are_not_signed(self):
        whole = [a for c in LESSONS for a in c if '```rms' in a]; self.assertEqual(len(whole), 5)
        for a in whole: self.assertIn('/* Vitruvio Factum */\n```', a)
        for p in P.GIVEN.glob('*.rms'): self.assertNotIn('Vitruvio', p.read_text(encoding='utf-8', errors='replace'))

    def test_the_kept_acropolis_is_not_taught(self):
        body = P.ACRO[P.ACRO.rindex('number_of_tiles 0'):]; parts = [b for b in re.findall(r'(?s)create_\w+ \w+\s*\{.*?\}', body) if len(b) > 150]; self.assertTrue(parts)
        for c in LESSONS:
            for a in c:
                for b in parts: self.assertNotIn(b, a)


if __name__ == '__main__': unittest.main()
