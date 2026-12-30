"""Run with the Python that has AoE2ScenarioParser: python -m unittest tests/test_circus_maximus.py   (needs g++)
Runs whole races outside the game: the real triggers and circus.xs, with chariots that roll in straight
lines at the speed the script gives them. Real driving, turning and jostling only the game can show."""
import ctypes, math, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'projects/circus_maximus'
sys.path[:0] = [str(ROOT / 'scripts'), str(P)]; sys.modules.pop('build', None)
import build, check_project
from AoE2ScenarioParser.datasets.conditions import ConditionId as C
from AoE2ScenarioParser.datasets.effects import EffectId as E
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

STAND_INS = r"""
#include <map>
int xsCeilToInt(float v) { return (int)__builtin_ceilf(v); }
extern "C" { int V[256]; float R[400]; float speed[9]; int seed = 1; int faults = 0; void circusTick(); }
std::map<int, int> A; int arrays = 0;
const int cSetAttribute = 0, cMovementSpeed = 5, cAttributeGold = 3;
int xsTriggerVariable(int i) { return V[i]; }
void xsSetTriggerVariable(int i, int v) { V[i] = v; }
float xsPlayerAttribute(int p, int r) { return R[r]; }
void xsSetPlayerAttribute(int p, int r, float v) { R[r] = v; }
int xsArrayCreateInt(int n, int v, const char* s) { if (arrays++) faults++; for (int i = 0; i < n; i++) A[i] = v; return 0; }
int xsArrayGetInt(int a, int i) { return A[i]; }
void xsArraySetInt(int a, int i, int v) { A[i] = v; }
int xsGetRandomNumberLH(int low, int high) { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return low + (seed >> 8) % (high - low); }
void xsEffectAmount(int e, int unit, int attribute, float v, int p) { if (e != 0 || unit != 1962 || attribute != 5) faults++; speed[p] = v; }
"""
READ = {}


class Race:
    def __init__(self, folder, d, seed, pace=None, square=0):
        so = Path(tempfile.mkdtemp(dir=d)) / 'c.so'; key = Path(d) / f'{folder.name}.so'
        if not key.exists():
            (Path(d) / 't.cpp').write_text(STAND_INS + (folder / 'circus.xs').read_text())
            subprocess.run(['g++', '-shared', '-fPIC', '-o', str(key), f'{d}/t.cpp'], check=True)
            READ[folder] = AoE2DEScenario.from_file(str(next((folder / 'out').glob('*.aoe2scenario'))))
        shutil.copy(key, so); self.xs = ctypes.CDLL(str(so))
        get = lambda kind, name: kind.in_dll(self.xs, name)
        self.V, self.R, self.speed, self.faults = get(ctypes.c_int * 256, 'V'), get(ctypes.c_float * 400, 'R'), get(ctypes.c_float * 9, 'speed'), get(ctypes.c_int, 'faults')
        get(ctypes.c_int, 'seed').value = seed; self.R[3] = READ[folder].player_manager.players[1].gold
        self.triggers = READ[folder].trigger_manager.triggers; self.on = [bool(t.enabled) for t in self.triggers]
        self.at = {u.player: [u.x, u.y] for g in READ[folder].unit_manager.units for u in g if u.unit_const == build.CHARIOT}
        self.goal = {}; self.gate = True; self.square, self.pace = square, pace; self.now = 0; self.log = []; self.over = None; self.purse = []; self.lines = []

    def true(self, c):
        k = c.condition_type
        if k == C.VARIABLE_VALUE: return self.V[c.variable] == c.quantity
        if k == C.OBJECTS_IN_AREA:
            if c.object_list != build.CHARIOT: return self.square > 0 and c.area_x1 == build.SQUARES[self.square]['area_x1']
            x, y = self.at[c.source_player]; return c.area_x1 <= x < c.area_x2 + 1 and c.area_y1 <= y < c.area_y2 + 1
        return k != C.PLAYER_DEFEATED

    def roll(self):
        for p, goal in self.goal.items():
            left = self.pace if p == 1 and self.pace else self.speed[p]
            (x, y), (gx, gy) = self.at[p], goal; far = math.dist((x, y), goal); step = min(1, left / far) if far else 0
            self.at[p] = [x + (gx - x) * step, y + (gy - y) * step]

    def second(self):
        self.now += 1
        if not self.gate:                                   # you steer for the next line along the inner lane
            self.goal[1] = build.aim(self.V[0], 2)
        self.roll()
        for i, t in enumerate(self.triggers):
            if not self.on[i] or not all(self.true(c) for c in t.conditions): continue
            if not t.looping: self.on[i] = False
            for e in t.effects:
                k = e.effect_type
                if k == E.CHANGE_VARIABLE: self.V[e.variable] = e.quantity + (self.V[e.variable] if e.operation == 2 else 0)
                elif k == E.SCRIPT_CALL and len(e.message) < 100: self.xs.circusTick()
                elif k == E.TASK_OBJECT: self.goal[e.source_player] = (e.location_x, e.location_y)
                elif k == E.REMOVE_OBJECT and e.source_player == 0: self.gate = False
                elif k == E.REMOVE_OBJECT: self.goal.pop(e.source_player, None)
                elif k == E.CREATE_OBJECT and e.object_list_unit_id == build.CHARIOT: self.at[e.source_player] = [e.location_x + .5, e.location_y + .5]
                elif k == E.CREATE_OBJECT: self.gate = True
                elif k == E.DECLARE_VICTORY: self.over = e.source_player
            if t.name.endswith(' win') or t.name in ('Open the gate', 'Back to the stalls'): self.log.append((self.now, t.name)); self.purse.append(round(self.R[3]))

    def run(self, limit=1500):
        while self.over is None and self.now < limit: self.second()
        return self


@unittest.skipUnless(shutil.which('g++'), 'needs g++')
class Circus(unittest.TestCase):
    def setUp(self): self.t = tempfile.TemporaryDirectory(); self.d = self.t.name; self.addCleanup(self.t.cleanup)

    def test_links_and_the_chariot_number(self):
        for f in (P, P / 'first_version'):
            self.assertEqual(check_project.check(f)[0], []); self.assertIn(f'const int CHARIOT = {build.CHARIOT};', (f / 'circus.xs').read_text())

    def test_nobody_wins_except_by_a_trigger_and_nobody_is_left_with_nothing(self):
        for f in (P, P / 'first_version'):
            s = AoE2DEScenario.from_file(str(next((f / 'out').glob('*.aoe2scenario')))); self.assertEqual(int(s.option_manager.victory_condition), 4)
            for p in range(1, 5): self.assertIn(101, [u.unit_const for u in s.unit_manager.units[p]])
            self.assertTrue(all(s.player_manager.players[p].active for p in range(1, 5)))
            walls = {(int(u.x), int(u.y)) for u in s.unit_manager.units[0] if u.unit_const == 117}; x1, y1, x2, y2 = build.TRACK
            for x in range(x1, x2 + 1): self.assertTrue((x, y1 - 1) in walls and (x, y2 + 1) in walls)
            for p, y in build.LANES.items(): self.assertNotIn((build.STALLS_X, y), walls)

    def test_a_fast_driver_wins_and_a_slow_one_loses(self):
        fast, slow = Race(P / 'first_version', self.d, 5, 2.2).run(), Race(P / 'first_version', self.d, 5, 1.5).run()
        self.assertEqual(fast.over, 1); self.assertIn(slow.over, (2, 3, 4)); self.assertEqual(fast.log[0], (20, 'Open the gate')); self.assertEqual(fast.faults.value + slow.faults.value, 0)

    def test_an_even_driver_sometimes_wins(self):
        wins = [Race(P / 'first_version', self.d, seed).run().over for seed in range(40)]; print('winners of 40 races:', {p: wins.count(p) for p in range(1, 5)})
        self.assertTrue(all(w is not None for w in wins)); self.assertGreater(wins.count(1), 0); self.assertGreater(40 - wins.count(1), 0)

    def test_rivals_steer_around_the_spina(self):
        sx1, sy1, sx2, sy2 = build.SPINA
        for p in (2, 3, 4):
            for i in range(4):
                a, b = build.aim(i, p), build.aim((i + 1) % 4, p)
                for k in range(101):
                    x, y = (a[j] + (b[j] - a[j]) * k / 100 for j in (0, 1)); self.assertFalse(sx1 <= x <= sx2 + 1 and sy1 <= y <= sy2 + 1, (p, i, x, y))
                    self.assertTrue(build.TRACK[0] <= x <= build.TRACK[2] + 1 and build.TRACK[1] <= y <= build.TRACK[3] + 1)

    def test_a_line_that_is_missed_is_not_counted(self):
        r = Race(P / 'first_version', self.d, 1)
        while r.V[4] == 0: r.second()
        r.goal[1] = None; r.at[1] = [51, 40]; r.goal.pop(1); r.gate = True      # you wait on the finish line
        for _ in range(20): r.second()
        self.assertEqual((r.V[4], r.V[0]), (1, 1))

    def test_the_season(self):
        rich = Race(P, self.d, 3, 2.3, square=3).run(); self.assertEqual(rich.over, 1); self.assertEqual(round(rich.R[3]), 2700)
        self.assertEqual([n for _, n in rich.log].count('Open the gate'), 3); self.assertEqual([n for _, n in rich.log].count('The Blues win'), 3)
        self.assertEqual(Race(P, self.d, 3, 2.3, square=1).run().over, 2)                    # 100, 200, 300, 400: too timid
        careful = Race(P, self.d, 3, 2.3, square=1).run(); self.assertEqual(round(careful.R[3]), 400)
        ruined = Race(P, self.d, 3, 1.4, square=3).run(); self.assertEqual((round(ruined.R[3]), ruined.over), (0, 2))
        idle = Race(P, self.d, 3, 2.3).run(); self.assertEqual((round(idle.R[3]), idle.over), (100, 2))
        for r in (rich, careful, ruined, idle): self.assertEqual(r.faults.value, 0)

    def test_second_place_returns_the_stake(self):
        seen = False
        for seed in range(30):
            r = Race(P, self.d, seed, 1.92, square=2)
            while len(r.log) < 2: r.second()
            place = r.V[8]; expect = {True: 300, False: 100 if place == 2 else 0}[r.log[1][1] == 'The Blues win']; self.assertEqual(round(r.R[3]), expect); seen |= expect == 100
        self.assertTrue(seen)


if __name__ == '__main__': unittest.main()
