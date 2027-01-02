"""Run with the Python that has genieutils-py: python tests/test_tech.py"""
import json, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts')]
LESSONS = [json.loads(l)['contents'] for l in (ROOT / 'next_class/tech_v1.jsonl').open(encoding='utf-8')]
try: import genieutils
except ImportError: genieutils = None


class Tech(unittest.TestCase):
    def test_shape(self):
        firsts = [c[0]['parts'][0]['text'] for c in LESSONS if len(c) == 2]; self.assertEqual(len(firsts), len(set(firsts)))
        for c in LESSONS:
            self.assertEqual([t['role'] for t in c], ['user', 'model'] * (len(c) // 2)); self.assertLess(sum(len(t['parts'][0]['text']) for t in c), 30000)
            for t in c[1::2]: self.assertEqual(t['parts'][0]['text'].count('```') % 2, 0)

    def test_what_the_sources_say(self):
        for c in LESSONS:
            a = c[1]['parts'][0]['text']; self.assertNotIn('\u2039', a, 'the game writes <cost>'); self.assertNotIn('research_locations = []', a)
            if 'empires2_x2_p1.dat`: your' in a: self.assertIn('**two** mod folders', a)

    @unittest.skipUnless(genieutils, 'needs genieutils-py')
    def test_every_whole_script_still_runs(self):
        import tech_lessons as L
        n = 0
        for code in {b for c in LESSONS for t in c[1::2] for b in re.findall(r'```python\n(.*?)```', t['parts'][0]['text'], re.S) if 'DatFile.parse' in b and 'dat.save' in b}:
            ids = {int(x) for x in re.findall(r'EffectCommand\(\d+, (\d+)', code)}; civ = re.search(r'only the (\w+) have', code); L.run(code, ('Goths', civ[1]) if civ and civ[1] != 'Goths' else ('Franks', 'Goths') if civ else ('Saracens', 'Franks'), ids); n += 1
        self.assertGreater(n, 50)

    @unittest.skipUnless(genieutils, 'needs genieutils-py')
    def test_the_stage_itself(self):
        import dat_stage as S
        self.assertEqual([S.unpack(x) for x in (1026, 2058, -1025)], [(4, 2), (8, 10), (4, -1)])
        dat = S.stand_in(ids=(282,)); self.assertRaises(PermissionError, S.research, dat, 2, 28); self.assertRaises(PermissionError, S.research, dat, 1, 28, ()); S.research(dat, 1, 28)


if __name__ == '__main__': unittest.main()
