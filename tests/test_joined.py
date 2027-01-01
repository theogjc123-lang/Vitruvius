"""Blocks that work together: the rules, the lessons and the exam.    python3 tests/test_joined.py"""
import csv, json, os, random, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import join_lessons as J, library, wound_lessons as W
rows = lambda p: [json.loads(l) for l in (ROOT / p).read_text(encoding='utf-8').splitlines()]
code = lambda t: re.findall(r'```rms\n(.*?)\n```', t, re.S)
LESSONS = [[t['parts'][0]['text'] for t in r['contents']] for r in rows('next_class/joined_v1.jsonl')]; SOURCE = list(csv.DictReader((ROOT / 'next_class/joined_v1_sources.csv').read_text(encoding='utf-8').splitlines()))
def head(c): return c if re.search(r'^<\w+>', c, re.M) else f'<{"LAND" if "create_player_lands" in c else "OBJECTS"}_GENERATION>\n{c}'


class Joined(unittest.TestCase):
    def test_lessons(self):
        self.assertEqual(len(LESSONS), len(SOURCE))
        for i, ((q, a), r) in enumerate(zip(LESSONS, SOURCE), 1):
            if r['form'] in ('piece', 'wound', 'whole'): self.assertTrue(J.sound(head(code(a)[-1])), i)
            if r['form'] == 'wound': self.assertNotEqual(code(q)[0], code(a)[0], i)
            if r['form'] == 'whole': self.assertTrue(code(a)[0].endswith(f'/* {library.SEAL} */'), i); self.assertFalse(library.unfinished(code(a)[0]), i)
            if r['form'].startswith('guarded'):
                host = code(q)[0]; new = code(a)[-1]
                if r['form'] == 'guarded': self.assertIn(code(a)[0], host, i); new = host.replace(code(a)[0], new)
                lost = J.RELIC.sub('', host); self.assertEqual(W.squeeze(re.sub(r'create_object (RELIC|\w+) \{[^{}]*actor_area[^{}]*\}', '', new)), W.squeeze(lost), i)          # only the relics changed
                self.assertFalse(J.joined(new) - J.joined(host), i)

    def test_guide(self):
        """The guide's own examples must not offend against rules taken from the guide"""
        p = os.environ.get('GUIDE')
        if not p: self.skipTest('no guide here')
        t = Path(p).read_text(encoding='utf-8', errors='replace'); odd = []
        for ex in re.findall(r'^Example:[^\n]*\n((?:<\w+_GENERATION>\n|create_\w+)[\s\S]*?)(?=^Game versions|^Example)', t, re.M):
            ex = ex[:ex.rfind('}') + 1]
            if ex.count('{') == ex.count('}') and 'actor_area' in ex: odd += [(ex[:60], x) for x in J.joined(ex)]
        self.assertEqual(odd, [])

    def test_exam(self):
        tasks = rows('exam/joined.jsonl'); self.assertEqual(len(tasks), 18); self.assertFalse({t['question'] for t in tasks} & {q for q, _ in LESSONS})
        self.assertEqual(sum(map(sum, J.mark({}).values())), 0)
        rng = random.Random(1); good = {}
        for t in tasks:
            if t['kind'] == 'wound': good[t['id']] = J.fence(t['good'])
            if t['kind'] == 'camp': good[t['id']] = J.fence('\n\n'.join([J.block(f'create_object {t["prize"]}', 'number_of_objects 4', J.G, 'temp_min_distance_group_placement 40', 'actor_area 9', 'actor_area_radius 5'), *J.guards(t['who'], 9, 20)]))
            if t['kind'] == 'isles': c, f = J.isles(rng, shape=t['shape']); good[t['id']] = J.fence(c.replace(f'avoidance_distance {f["gap"]}', f'avoidance_distance {t["gap"]}'))
            if t['kind'] == 'whole':
                key = {'own': 'zone 2', 'team': 'set_zone_by_team', 'camp': 'actor_area_to_place_in'}[t['needs']]; good[t['id']] = next(a for (q, a), r in zip(LESSONS, SOURCE) if r['form'] == 'whole' and key in a and 'WATER' in a)
        self.assertEqual({k: v for k, v in J.mark(good).items() if not all(v)}, {})
        sick = {t['id']: t['question'] for t in tasks if t['kind'] == 'wound'}; got = J.mark(sick); self.assertFalse(any(got[k][0] for k in sick))          # the fault given back earns nothing


if __name__ == '__main__': unittest.main()
