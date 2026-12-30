"""Run with the Python that has AoE2ScenarioParser: python -m unittest tests/test_flame_of_vesta.py   (needs g++)
Plays both versions of the night outside the game: keepers, wood, rain, robbers, torches and dawn."""
import shutil, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'projects/flame_of_vesta'; OLD = P / 'first_version'
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'tests')]
import check_project
from scenario_game import Game, E, AoE2DEScenario
WOOD = 1


@unittest.skipUnless(shutil.which('g++'), 'needs g++')
class Vesta(unittest.TestCase):
    def night(self, folder, keeper, wood_each_second=1.2, start=200):
        """`keeper(game)` says whether a woman stands at the hearth in this second."""
        g = Game(folder, 'flameTick'); g.places = lambda c: keeper(g); g.R[WOOD] = start; g.seen = []
        while g.winner is None and g.now < 900:
            g.R[WOOD] += wood_each_second; g.second(); g.seen.append((g.now, int(__import__('ctypes').c_int.in_dll(g.xs, 'flame').value)))
        self.assertEqual(g.faults.value, 0); return g

    def test_links(self):
        for f in (P, OLD): self.assertEqual(check_project.check(f)[0], [])
        s = AoE2DEScenario.from_file(str(next((P / 'out').glob('*.aoe2scenario')))); self.assertTrue(all(s.unit_manager.units[p] for p in (1, 2)))

    def test_neglect_and_care(self):
        for f, dies in ((OLD, 171), (P, 180)):
            left = self.night(f, lambda g: False); self.assertEqual(left.winner, 2); self.assertLessEqual(abs(left.now - dies), 15, f)
            kept = self.night(f, lambda g: g.xs and kept_low(g)); self.assertEqual((kept.winner, kept.now), (1, 720))
            self.assertEqual(self.night(f, lambda g: True, 0, 90).winner, 2)          # no wood, no fire

    def test_robbers(self):
        for f in (P, OLD):
            g = self.night(f, kept_low); one, two = g.times('Robbers, 1'), g.times('Robbers, 2')
            self.assertEqual((one, two), ([210, 300, 390], [480, 570, 660]))

    def test_rain_only_in_the_first_version(self):
        g = self.night(OLD, kept_low); self.assertEqual(g.times('Rain begins'), [150, 330, 510, 690]); self.assertEqual(g.times('Rain ends'), [190, 370, 550])
        new = self.night(P, kept_low); self.assertEqual(new.times('Rain'), [])
        text = (P / 'flame.xs').read_text() + (P / 'build.py').read_text(); self.assertNotIn('RAIN', text); self.assertNotIn('raining', text)
        self.assertEqual([t.name for t in new.triggers if '<' in t.short_description], [])         # no numbers on the screen

    def test_the_torches_tell_the_truth_and_do_not_flicker(self):
        g = self.night(P, kept_low); fires = [(s, int(n[-1])) for s, n in g.log if n.startswith('Fire of')]; shown = 3
        made = {t.name: sum(e.effect_type == E.CREATE_OBJECT for e in t.effects) for t in g.triggers if t.name.startswith('Fire of')}
        self.assertEqual(made, {f'Fire of {i}': i for i in range(1, 6)})
        at = dict(fires)
        for s, flame in g.seen:
            shown = at.get(s, shown)
            if flame > 0: self.assertTrue(flame <= shown * 20 and flame > (shown - 1) * 20 - 5, (s, flame, shown))
        self.assertLess(len(fires), 40); self.assertEqual(self.night(P, lambda g: False).times('Fire of'), [75, 135])

    def test_stages(self):
        g = self.night(P, lambda g: True, 9); self.assertEqual([n for _, n in g.log if n.startswith('Fire')], ['Fire of 4', 'Fire of 5'])


def kept_low(g):
    """A player who feeds the fire when it is under 45 and stops above 75."""
    flame = g.seen[-1][1] if g.seen else 60; g.at = flame < 45 or (getattr(g, 'at', False) and flame < 75); return g.at


if __name__ == '__main__': unittest.main()
