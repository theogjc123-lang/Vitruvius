"""Run with the Python that has AoE2ScenarioParser: python -m unittest tests/test_camp_on_the_rhine.py   (needs g++)
Plays both versions outside the game: the real triggers of the built scenario, the real camp.xs (compiled
by g++ against stand-ins) and the real rules of Tribes.per. Nobody fights; only the clockwork is tested."""
import ctypes, re, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'projects/camp_on_the_rhine'
sys.path.insert(0, str(ROOT / 'scripts'))
import check_project
from rehearse_ai import Rehearsal
from AoE2ScenarioParser import settings
from AoE2ScenarioParser.datasets.conditions import ConditionId as C
from AoE2ScenarioParser.datasets.effects import EffectId as E
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario
settings.PRINT_STATUS_UPDATES = False

READ = {}            # each scenario is read once
STAND_INS = r"""
extern "C" { int V[256]; float R[400]; int nextSide = 1; void campTick(); }
const int cAttributeFood = 0, cAttributeWood = 1, cAttributeGold = 3;
int xsTriggerVariable(int i) { return V[i]; }
void xsSetTriggerVariable(int i, int v) { V[i] = v; }
float xsPlayerAttribute(int p, int r) { return R[r]; }
void xsSetPlayerAttribute(int p, int r, float v) { R[r] = v; }
int xsGetRandomNumberLH(int low, int high) { return nextSide; }
"""


class Game:
    """The triggers from top to bottom once a second; the AI thinks only every `slow` seconds."""
    def __init__(self, folder, d, side=1, slow=1):
        self.folder, self.slow = folder, slow
        so = Path(d) / f'{abs(hash((folder, side, slow)))}.so'; (Path(d) / 't.cpp').write_text(STAND_INS + (folder / 'camp.xs').read_text())
        subprocess.run(['g++', '-shared', '-fPIC', '-o', str(so), f'{d}/t.cpp'], check=True)
        self.xs = ctypes.CDLL(str(so)); self.V = (ctypes.c_int * 256).in_dll(self.xs, 'V'); self.R = (ctypes.c_float * 400).in_dll(self.xs, 'R')
        ctypes.c_int.in_dll(self.xs, 'nextSide').value = side
        if folder not in READ: READ[folder] = AoE2DEScenario.from_file(str(next((folder / 'out').glob('*.aoe2scenario'))))
        self.triggers = READ[folder].trigger_manager.triggers
        self.on = [bool(t.enabled) for t in self.triggers]
        self.gold = 0; self.watcher = False; self.now = 0; self.log = []
        self.ai = Rehearsal([folder / 'Tribes.per'], {'players-tribute-memory': lambda p, r: self.gold})

    def true(self, c):
        k = c.condition_type
        if k == C.VARIABLE_VALUE: v = self.V[c.variable] == c.quantity
        elif k == C.AI_SIGNAL: v = self.ai.signals.get(c.ai_signal, 0) == 1
        elif k == C.OBJECTS_IN_AREA: v = self.watcher
        else: v = k not in (C.PLAYER_DEFEATED, C.DESTROY_OBJECT)
        return v != (c.inverted == 1)

    def run(self, until):
        while self.now < until:
            self.now += 1
            for i, t in enumerate(self.triggers):
                if not self.on[i] or not all(self.true(c) for c in t.conditions): continue
                if not t.looping: self.on[i] = False
                made = 0
                for e in t.effects:
                    k = e.effect_type
                    if k == E.CHANGE_VARIABLE: self.V[e.variable] = e.quantity
                    elif k == E.SCRIPT_CALL and 'campTick();' in e.message and len(e.message) < 100: self.xs.campTick()
                    elif k == E.AI_SCRIPT_GOAL: self.ai.events.add(e.ai_script_goal)
                    elif k == E.ACTIVATE_TRIGGER: self.on[e.trigger_id] = True
                    elif k == E.CREATE_OBJECT: made += 1
                    elif k == E.DECLARE_VICTORY: self.log.append((self.now, 'victory', e.source_player))
                if made: self.log.append((self.now, t.name, made))
                elif t.name in ('Sunset', 'Sunrise') or t.name.startswith('Seen'): self.log.append((self.now, t.name))
            if self.now % self.slow == 0:
                for order in self.ai.second():
                    if order == 'attack-now' or order == 'up-retreat-now' or 'Gold speaks' in order: self.log.append((self.now, order.split()[0]))
                    if order.startswith('clear-tribute-memory'): self.gold = 0
        return self

    def bands(self):
        """How many bands came on each night, and from where."""
        nights = []
        for x in self.log:
            if x[1] == 'Sunset': nights.append([])
            if x[1].startswith('Raid'): nights[-1].append(x[1].split()[-1][0])
        return [''.join(n) for n in nights]


@unittest.skipUnless(shutil.which('g++'), 'needs g++')
class Camp(unittest.TestCase):
    def setUp(self): self.d = tempfile.TemporaryDirectory(); self.addCleanup(self.d.cleanup)

    def test_links(self):
        for folder in (P, P / 'first_version'): self.assertEqual(check_project.check(folder)[0], [])

    def test_five_nights(self):
        for folder in (P, P / 'first_version'):
            g = Game(folder, self.d.name).run(1531)
            self.assertEqual([x[0] for x in g.log if x[1] == 'Sunset'], [180, 480, 780, 1080, 1380])
            self.assertEqual([x for x in g.log if x[1] == 'victory'][0], (1530, 'victory', 1))
            self.assertEqual(g.bands()[:5], ['nn', 'nnn', 'nnnn', 'nesne', 'nesnes'])
            self.assertTrue(all(x[2] == 4 for x in g.log if x[1].startswith('Raid')))
            self.assertEqual([x[0] for x in g.log if x[1] == 'attack-now'][:5], [180, 480, 780, 1080, 1380], 'the AI must notice every sunset')
            self.assertEqual([x[0] for x in g.log if x[1] == 'up-retreat-now'][:4], [330, 630, 930, 1230])
            self.assertEqual([g.R[i] for i in (0, 1, 3)], [800, 400, 400])      # four boats

    def test_every_band_comes_while_it_is_dark(self):
        g = Game(P, self.d.name, side=3).run(1530); dark = False
        for x in g.log:
            if x[1] in ('Sunset', 'Sunrise'): dark = x[1] == 'Sunset'
            if x[1].startswith('Raid'): self.assertTrue(dark)

    def test_one_bribe_buys_one_night_at_any_moment(self):
        """Pay at every second around the first sunset, with an AI that thinks quickly or slowly."""
        for slow in (1, 3):
            g = Game(P, self.d.name, slow=slow)
            for paid_at in range(172, 186):
                g = Game(P, tempfile.mkdtemp(dir=self.d.name), slow=slow).run(paid_at); g.gold = 200; g.run(1100)
                counts = [len(n) for n in g.bands()][:3]
                self.assertIn(counts, ([1, 3, 4], [2, 1, 4]), (slow, paid_at)); self.assertEqual(sum(x[1] == 'chat-to-enemies' for x in g.log), 1)

    def test_bribes_every_day(self):
        g = Game(P, self.d.name)
        for start in (100, 400, 700, 1000, 1300): g.run(start); g.gold = 200
        g.run(1600); self.assertEqual([len(n) for n in g.bands()][:5], [1, 1, 2, 2, 3])
        poor = Game(P, tempfile.mkdtemp(dir=self.d.name)).run(100); poor.gold = 199; poor.run(400); self.assertEqual(len(poor.bands()[0]), 2)

    def test_the_watcher(self):
        for side, name in ((1, 'north'), (2, 'east'), (3, 'south')):
            g = Game(P, tempfile.mkdtemp(dir=self.d.name), side=side); g.run(400); self.assertFalse([x for x in g.log if x[1].startswith('Seen')])
            g.watcher = True; g.run(600)
            self.assertEqual([x for x in g.log if x[1].startswith('Seen')], [(455, f'Seen in the {name}')]); self.assertEqual(g.bands()[1], name[0] * 3)

    def test_raiders_can_walk_to_the_camp(self):
        for folder in (P, P / 'first_version'):
            units = [u for group in AoE2DEScenario.from_file(str(next((folder / 'out').glob('*.aoe2scenario')))).unit_manager.units for u in group]
            shut = {(int(u.x), int(u.y)) for u in units if u.unit_const in (350, 72, 79)}
            seen, todo = {(48, 53)}, [(48, 53)]
            while todo:
                x, y = todo.pop()
                for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if q not in seen and q not in shut and 0 <= q[0] < 100 and 0 <= q[1] < 100: seen.add(q); todo.append(q)
            for spot in ((88, 10), (88, 88), (10, 88), (82, 50), (34, 48)): self.assertIn(spot, seen)
            for area in ((88, 10), (88, 88), (10, 88)): self.assertFalse([1 for x in (0, 1) for y in (0, 1) if (area[0] + x, area[1] + y) in shut])
            tiles = [(int(u.x), int(u.y)) for u in units if u.unit_const in (350, 72, 79)]; self.assertEqual(len(tiles), len(set(tiles)))


if __name__ == '__main__': unittest.main()
