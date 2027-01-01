"""Old maps for the Definitive Edition.    python3 tests/test_converter.py"""
import re, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import converter as C, doctor, library, plan_lessons, survey
MAPS = sorted(plan_lessons.distinct_maps(), key=lambda m: len(m[1]))
OLD = '''<PLAYER_SETUP>
random_placement
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type DIRT
  land_percent 40
}
<ELEVATION_GENERATION>
create_elevation 5 {
  base_terrain GRASS
  number_of_clumps 8
  number_of_tiles 900
  set_scale_by_groups
  set_scale_by_size
}
<CLIFF_GENERATION>
<TERRAIN_GENERATION>
create_terrain FOREST {
  land_percent 9
  number_of_clumps 9
}
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain FOREST LEAVES
}
create_connect_teams_lands {
  replace_terrain LEAVES ROAD
}
<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}
create_object GOLD {
  number_of_objects 7
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 18
}
'''
words = lambda t: [w.text for w in doctor.lex(t)[0]]


class Converter(unittest.TestCase):
    def test_kept_as_it_was(self):
        got = C.convert(OLD, C.KEEP); hill = C.blocks(got['text'])[1]
        self.assertEqual([w.text for w in hill.inside if 'scale' in w.text], ['set_scale_by_groups'])          # the last one counted, and it did the other's work
        self.assertEqual(len(got['done']), 3); self.assertIn('accumulate_connections', got['text']); self.assertRegex(got['text'], r'create_terrain FOREST \{[^}]*base_terrain GRASS'); self.assertNotIn('set_circular_placement', got['text'])
        again = C.convert(got['text'], C.KEEP); self.assertEqual((again['text'], again['done']), (got['text'], []))          # the hills are not turned over twice

    def test_improved(self):
        text = C.convert(OLD)['text']; by = {b.things[0]: [w.text for w in b.inside] for b in C.blocks(text) if b.name == 'create_object'}
        self.assertEqual(by['GOLD'][-5:], ['set_circular_placement', 'avoid_forest_zone', '2', 'avoid_cliff_zone', '3']); self.assertNotIn('set_circular_placement', by['TOWN_CENTER'] + by['VILLAGER']); self.assertIn('KING', by); self.assertIn('enable_balanced_elevation', text); self.assertEqual(doctor.examine(text), [])
        self.assertNotIn('set_circular_placement', C.convert(OLD + 'create_object PALISADE_WALL {\n  set_place_for_every_player\n}\n')['text'])          # walls are square

    def test_a_map_made_for_DE_keeps_its_hills(self):
        for text, made in ((OLD, 'DE'), ('if DE_AVAILABLE\nendif\n' + OLD, ''), (OLD.replace('  number_of_clumps 8', '  enable_balanced_elevation'), '')):
            self.assertFalse([c for c in C.convert(text, C.IMPROVE, made)['done'] if c.level == C.KEEP])

    def test_only_told(self):
        text = OLD.replace('random_placement', 'random_placement\nweather_type 4 0 0 0\neffect_amount ENABLE_TECH 22 8 22').replace('terrain_type DIRT', 'terrain_type WATER\n  base_elevation 3'); got = C.convert(text); said = ' '.join(c.what for c in got['yours'])
        for w in ('weather_type', 'MODIFY_TECH', 'DE cannot'): self.assertIn(w, said)
        self.assertIn('weather_type 4 0 0 0', got['text'])
        self.assertEqual(C.new_numbers()['936'], ('1301', 'Elephant')); self.assertIn('#const BEAST 1301', C.convert('#const BEAST 936\n' + OLD + 'create_object BEAST {\n  number_of_objects 2\n}\n')['text']); self.assertIn('#const KIND 936', C.convert('#const KIND 936\n' + OLD + 'effect_amount SET_ATTRIBUTE KIND 0 5\n')['text'])

    def test_real_maps_lose_nothing(self):
        """Nothing but the scale words may leave a map, no new fault may come, and a second time changes nothing."""
        old = 0
        for name, text in MAPS[3:560:7]:
            m = doctor.mend(text); got = C.convert(m['text']); old += got['era'][0] == 'old'; scale = {'set_scale_by_size', 'set_scale_by_groups'}
            rest = iter(words(got['text'])); new = {'base_terrain'} | C.only_de()
            self.assertTrue(all(any(x == w for x in rest) for w in words(m['text']) if w not in scale), name)          # every other word is still there, in the same order
            self.assertLessEqual(len(doctor.examine(got['text'])), len(doctor.examine(m['text'])), name); self.assertEqual(C.convert(got['text'])['done'], [], name)
        self.assertGreater(old, 30)

    def test_a_visit(self):
        with tempfile.TemporaryDirectory() as d:
            report, files = survey.consult(OLD, d, 'pass', convert='improve'); self.assertEqual([f.name for f in files], ['pass_DE.rms', 'pass_before_sketch.png', 'pass_sketch.png', 'pass_report.md']); self.assertIn('map of the old game', report)
            good = (ROOT / 'examples/The_Falling_River.rms').read_text(encoding='utf-8'); report, files = survey.consult(good, d, 'well', convert='keep'); self.assertIn('already made for DE', report); self.assertEqual(len(files), 2)


if __name__ == '__main__': unittest.main()
