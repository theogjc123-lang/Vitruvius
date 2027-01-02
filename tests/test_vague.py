"""Run: python3 tests/test_vague.py     Replays the changes, works out every charge of unfairness once more, and checks that he asks one question, not several."""
import csv, json, math, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'colab')]
import check_rms, library, vague_lessons as F
TEXT = [[x['parts'][0]['text'] for x in json.loads(l)['contents']] for l in (ROOT / 'next_class/vague_v1.jsonl').read_text(encoding='utf-8').splitlines()]
ROWS = list(csv.DictReader((ROOT / 'next_class/vague_v1_sources.csv').open(encoding='utf-8'))); CODE = re.compile(r'```\w+\n(.*?)\n```', re.S); PAIR = re.compile(r'This goes out:\n\n```\w+\n(.*?)\n```\n\nand this comes in:\n\n```\w+\n(.*?)\n```', re.S)
REAL = [(r, t) for r, t in zip(ROWS, TEXT) if r['map'] != 'Vitruvius']
num = lambda t, a: int(re.search(rf'\b{a}\s+(\d+)', F.bare(t))[1])


class Vague(unittest.TestCase):
    def test_form(self):
        self.assertEqual(len(ROWS), len(TEXT)); self.assertEqual(len({t[0] for t in TEXT}), len(TEXT))
        for t in TEXT: self.assertEqual(len(t) % 2, 0); self.assertLess(sum(map(len, t)), 30001); self.assertNotRegex(''.join(t), r'https?://|@\w+\.\w|fishs')

    def test_changes_fit(self):
        for r, t in REAL:
            start = now = CODE.findall(t[0])[0]; n = 0
            for a in t[1::2]:
                for old, new in PAIR.findall(a): self.assertEqual(now.count(old), 1, r); self.assertNotEqual(old, new); now = now.replace(old, new); n += 1
            self.assertGreater(n, 0); self.assertTrue(F.sound(now, start), r)
            if r['kind'] == 'unfair' and len(t) == 4: self.assertEqual(CODE.findall(t[3]), [now], r)

    def test_every_charge_is_true(self):
        seen = {'ring': 0, 'round': 0, 'dice': 0, 'hills': 0}
        for r, t in REAL:
            if r['kind'] != 'unfair': continue
            for old, new in PAIR.findall(t[1]):
                gone, come = ([l.strip() for l in F.bare(x).split('\n') if l.strip()] for x in (old, new)); known = 0
                if 'create_object' in old: self.assertIn('set_place_for_every_player', gone); self.assertIn('set_place_for_every_player', come)
                if 'group_variance' in F.bare(old): known += 1; seen['dice'] += 1; self.assertNotIn('group_variance', F.bare(new))
                if 'max_distance_to_players' in F.bare(old) and num(old, 'max_distance_to_players') != num(new, 'max_distance_to_players'):
                    lo, hi = num(old, 'min_distance_to_players'), num(old, 'max_distance_to_players'); known += 1; seen['ring'] += 1; self.assertGreaterEqual(hi - lo, 8); self.assertEqual(num(new, 'max_distance_to_players'), lo + 4); self.assertIn(f'from {lo} to {hi} tiles away, so one player may have to go {hi - lo} tiles farther', t[1])
                if 'set_circular_placement' in come and 'set_circular_placement' not in gone: known += 1; seen['round'] += 1; self.assertNotIn('WALL', F.bare(t[0]))
                if 'enable_balanced_elevation' in come and 'enable_balanced_elevation' not in gone: known += 1; seen['hills'] += 1
                self.assertGreater(known, 0, old)
            for a, b in re.findall(r'at (\d+) tiles a place on the diagonal can be (\d+) tiles', t[1]): self.assertEqual(int(b), round(int(a) * math.sqrt(2)))
        self.assertTrue(all(v > 5 for v in seen.values()), seen)

    def test_one_question_and_the_reply_is_obeyed(self):
        for r, t in REAL:
            if r['kind'].startswith('ask'): self.assertEqual(len(t), 4); self.assertEqual(t[1].count('?'), 1); self.assertIn(f"**{F.MOODS[r['kind'][5:]][3]}**", t[1]); self.assertIn(t[2], F.REPLY[r['kind'][5:]])
            if r['kind'].startswith('mood'): self.assertEqual(len(t), 2); self.assertNotIn('?', t[1]); self.assertIn(F.MOODS[r['kind'][6:]][1], t[1])

    def test_his_own_maps_are_whole(self):
        for n, m in F.MAPS.items():
            self.assertTrue(library.whole(m), n); self.assertEqual(check_rms.check(m), [], n); self.assertEqual([f for f in F.T.D.examine(m) if f.kind == F.T.D.BROKEN], [], n); self.assertEqual(sum(m in a for t in TEXT for a in t), 1)
            for b in re.findall(r'create_object (?:GOLD|STONE|FORAGE|BOAR|DEER|SHEEP|RELIC|WOLF|SHORE_FISH) \{[^{}]*\}', m): self.assertIn('set_gaia_object_only', b); self.assertFalse('min_distance_to_players' in b and 'max_distance_to_players' in b and num(b, 'min_distance_to_players') > num(b, 'max_distance_to_players'))
            self.assertEqual('place_on_specific_land_id 50' in m, 'land_id 50' in m.split('<OBJECTS_GENERATION>')[0]); self.assertTrue('base_elevation' not in m or '<ELEVATION_GENERATION>' in m)
        for r, t in zip(ROWS, TEXT):
            if r['kind'] == 'by hand':
                for c in CODE.findall(''.join(t)): self.assertEqual(check_rms.check(c if c.startswith('<') else {'create_o': '<OBJECTS_GENERATION>\n', 'create_p': '<LAND_GENERATION>\n', 'create_t': '<TERRAIN_GENERATION>\n'}[c[:8]] + c), [], c)

    def test_nothing_from_the_exams(self):
        teach, _, fresh, families = F.S.halls(); held = {families[n] for n, _ in fresh}; mine = {n for n, _ in teach}; hidden = F.L.paper_shapes()
        for r, t in REAL: self.assertIn(r['map'], mine); self.assertNotIn(families[r['map']], held); self.assertFalse(F.S.shapes('\n'.join(t)) & hidden)


if __name__ == '__main__': unittest.main()
