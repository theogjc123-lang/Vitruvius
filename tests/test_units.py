"""Run with the Python that has genieutils-py: python tests/test_units.py"""
import csv, json, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts')]
LESSONS = [json.loads(l)['contents'] for l in (ROOT / 'next_class/units_v1.jsonl').open(encoding='utf-8')]
NAMES = {int(r['id']): r['localised_name'] for r in csv.DictReader((ROOT / 'knowledge/units/halfon_de_units.csv').open(encoding='utf-8'))}
text = lambda c, i: c[i]['parts'][0]['text']
try: import genieutils
except ImportError: genieutils = None


class Units(unittest.TestCase):
    def test_shape(self):
        firsts = [text(c, 0) for c in LESSONS if len(c) == 2]; self.assertEqual(len(firsts), len(set(firsts)))
        for c in LESSONS:
            self.assertEqual([t['role'] for t in c], ['user', 'model'] * (len(c) // 2)); self.assertLess(sum(len(text(c, i)) for i in range(len(c))), 30000)
            for i in range(len(c)): self.assertEqual(text(c, i).count('```') % 2, 0)

    def test_names_and_numbers_agree(self):
        n = 0
        for c in LESSONS:
            for i in range(1, len(c), 2):
                for a, b in re.findall(r'^- [^:\n]+: the ([A-Z][A-Za-z -]+), (\d+)', text(c, i), re.M): self.assertEqual(NAMES[int(b)], a); n += 1
                for b, a in re.findall(r'^ *(?:BASE|LOOK|UNIT) = (\d+) +# ([^,\n]+)', text(c, i), re.M): self.assertEqual(NAMES[int(b)], a); n += 1
        self.assertGreater(n, 70)

    @unittest.skipUnless(genieutils, 'needs genieutils-py')
    def test_every_whole_script_still_runs(self):
        import unit_lessons as U
        n = 0
        for code in {b for c in LESSONS for i in range(1, len(c), 2) for b in re.findall(r'```python\n(.*?)```', text(c, i), re.S) if 'DatFile.parse' in b and 'dat.save' in b}:
            ids = {int(x) for x in re.findall(r'^(?:BASE|UNIT|TRANSPORT|HOUSE) = (\d+)', code, re.M)} | {int(x) for l in re.findall(r'^(?:FOOT, HORSE|RIDER, MAN) = (\d+, \d+)', code, re.M) for x in l.split(', ')}; civ = re.search(r'belongs to the (\w+)', code); U.run(code, U.pair(civ[1]) if civ else ('Franks', 'Saracens'), ids); n += 1
        self.assertGreater(n, 45)


if __name__ == '__main__': unittest.main()
