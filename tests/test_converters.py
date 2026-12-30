"""Run with a Python that has AoE2ScenarioParser, mgz and pillow: python -m unittest tests/test_converters.py
For the replay tests, set REPLAY to a .aoe2record file."""
import csv, json, os, re, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'projects/converters')]
import file_lessons, picture_to_scenario, replay_to_csv, replay_to_scenario, scenario_to_text, table_to_xs
from AoE2ScenarioParser import settings
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario
from PIL import Image
settings.PRINT_STATUS_UPDATES = False
P, REPLAY = ROOT / 'projects/escape_from_plataea', os.environ.get('REPLAY', '')


class Converters(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory(); self.addCleanup(d.cleanup); self.d = Path(d.name)

    def test_scenario_to_text(self):
        scenario_to_text.convert(next((P / 'out').glob('*.aoe2scenario')), self.d)
        self.assertEqual((self.d / 'player 2.per').read_text(), (P / 'Besiegers.per').read_text())
        self.assertIn((P / 'plataea.xs').read_text().strip(), (self.d / 'scripts.xs').read_text())
        self.assertRegex((self.d / 'triggers.txt').read_text(), r'effect CHANGE_VARIABLE: .*variable 4, value 1')
        self.assertIn('condition DESTROY_OBJECT', (self.d / 'triggers.txt').read_text())

    def test_picture_to_scenario(self):
        art = Image.new('RGB', (80, 80), (10, 150, 5)); art.paste((5, 0, 240), (0, 0, 40, 10)); art.save(self.d / 'a.png')
        picture_to_scenario.convert(self.d / 'a.png', self.d / 'a.aoe2scenario')
        ground = AoE2DEScenario.from_file(str(self.d / 'a.aoe2scenario')).map_manager
        self.assertEqual((ground.map_size, ground.get_tile(39, 9).terrain_id, ground.get_tile(9, 39).terrain_id), (80, 1, 0))

    def test_table_to_xs(self):
        (self.d / 'c.csv').write_text('player, unit_id, attribute, value\n1, 74, cHitpoints, 60\n')
        self.assertEqual(table_to_xs.convert(self.d / 'c.csv', self.d / 'c.xs'), 1)
        self.assertIn('xsEffectAmount(cSetAttribute, 74, cHitpoints, 60.0, 1);', (self.d / 'c.xs').read_text())

    @unittest.skipUnless(REPLAY, 'set REPLAY to a recorded game')
    def test_replay(self):
        from mgz.model import parse_match
        with open(REPLAY, 'rb') as f: match = parse_match(f)
        self.assertEqual(replay_to_csv.convert(REPLAY, self.d / 'o.csv'), len(list(csv.reader(open(self.d / 'o.csv')))) - 1)
        placed = replay_to_scenario.convert(REPLAY, self.d / 'r.aoe2scenario')
        made = AoE2DEScenario.from_file(str(self.d / 'r.aoe2scenario'))
        self.assertEqual(placed, sum(len(g) for g in made.unit_manager.units))
        ground = made.map_manager
        self.assertEqual([(t.terrain, t.elevation) for t in match.map.tiles],
                         [(g.terrain_id, g.elevation) for g in (ground.get_tile(t.position.x, t.position.y) for t in match.map.tiles)])

    def test_lessons_hold_the_current_programs(self):
        saved = (ROOT / 'training/files_v1.jsonl').read_text(encoding='utf-8').splitlines()
        self.assertEqual(saved, [file_lessons.line(q, file_lessons.fill(a)) for q, a in file_lessons.EXERCISES])
        projects = (ROOT / 'training/projects_v1.jsonl').read_text(encoding='utf-8').splitlines()
        self.assertEqual(projects[1:], [file_lessons.line(*file_lessons.plataea()), file_lessons.line(*file_lessons.seven_hills())])


if __name__ == '__main__': unittest.main()
