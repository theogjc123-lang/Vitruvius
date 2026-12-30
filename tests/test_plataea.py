"""Run with the Python that has AoE2ScenarioParser: python -m unittest tests/test_plataea.py
Checks the sealed walls on the built map, and runs plataea.xs outside the game.
XS is close enough to C++ here that g++ can compile the script against stand-ins for the
game's functions. That tests the counting and timing, not the game itself."""
import shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'projects/escape_from_plataea'
sys.path[:0] = [str(ROOT / 'scripts'), str(P)]
import build, check_project
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

WALLS, SOLID, REMOVE = {117}, {117, 79, 349, 70, 562}, 15
STAND_INS = r"""
#include <cstdio>
#include <cstdlib>
int V[256]; float R[400]; int soldiers = 34;
const int cAttributeFood = 0, cAttributeWood = 1;
int xsTriggerVariable(int i) { return V[i]; }
void xsSetTriggerVariable(int i, int v) { V[i] = v; }
float xsPlayerAttribute(int p, int r) { return R[r]; }
void xsSetPlayerAttribute(int p, int r, float v) { R[r] = v; }
int xsGetObjectCount(int p, int id) { return id == 74 ? soldiers : 0; }
"""
DRIVER = r"""
int until(int variable, int value, int limit) {           // seconds until a variable reaches a value
    for (int s = 1; s <= limit; s++) { plataeaTick(); if (V[variable] == value) return s; }
    return -1;
}
int main(int n, char** a) {
    R[0] = 600; int test = atoi(a[1]);
    if (test == 0) { V[0] = 1; V[1] = 1; printf("%d", until(3, 30, 700)); }                      // counting
    if (test == 1) { V[0] = 1; V[1] = 1; V[2] = 1; until(3, 30, 100); printf("%d", V[3]); }     // patrol above
    if (test == 2) { V[0] = 2; printf("%d", until(9, 1, 2000)); }                                 // hunger
    if (test == 3) { V[0] = 4; printf("%d", until(4, 1, 700)); }                                  // noise
    if (test == 4) { V[0] = 4; V[4] = 1; printf("%d", until(7, 1, 700)); }                       // reserve
    if (test == 5) { V[0] = 4; V[4] = 1; V[5] = 1; printf("%d", until(7, 1, 700)); }            // after a sortie
    if (test == 6) { V[0] = 4; V[4] = 1; printf("%d", until(8, 1, 700)); }                       // Thebans
    if (test == 7) { V[0] = 4; V[4] = 1; V[6] = 1; printf("%d", until(8, 1, 700)); }            // beacons lit
    if (test == 8) { V[0] = 3; soldiers = 13; printf("%d", until(9, 2, 10)); }                    // too few
    if (test == 9) { V[0] = 3; soldiers = 14; printf("%d", until(9, 2, 10)); }                    // just enough
    if (test == 10) { R[1] = 230; spendLadderWood(); printf("%d", (int)R[1]); }
}
"""


class Plataea(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s = AoE2DEScenario.from_file(str(next((P / 'out').glob('*.aoe2scenario'))))
        cls.triggers = {t.name: t for t in cls.s.trigger_manager.triggers}
        cls.units = [u for group in cls.s.unit_manager.units for u in group]

    def removed(self, *names):
        return {i for n in names for e in self.triggers[n].effects if e.effect_type == REMOVE for i in e.selected_object_ids}

    def reaches(self, start, area, gone=()):
        blocked = {(int(u.x), int(u.y)) for u in self.units if u.unit_const in SOLID and u.reference_id not in gone}
        seen, todo = {start}, [start]
        while todo:
            x, y = todo.pop()
            if area['area_x1'] <= x <= area['area_x2'] and area['area_y1'] <= y <= area['area_y2']: return True
            for q in [(x + i, y + j) for i in (-1, 0, 1) for j in (-1, 0, 1)]:       # corners count as open: the harder test for a wall
                if q not in seen and q not in blocked and 0 <= q[0] < 120 and 0 <= q[1] < 120: seen.add(q); todo.append(q)
        return False

    def test_links(self):
        self.assertEqual(check_project.check(P)[0], [])

    def test_the_walls_hold_until_the_story_opens_them(self):
        town = (47, 60)
        for place in (build.COUNTING_PLACE, build.FOOT_OF_WALL, build.FAR_SIDE, build.SIGNAL_HILL):
            self.assertTrue(self.reaches(town, place), place)
        one, both = self.removed('Over the first wall'), self.removed('Over the first wall', 'Towers taken')
        self.assertEqual((len(one), len(both)), (3, 6))
        self.assertFalse(self.reaches(town, build.HILLS))
        self.assertFalse(self.reaches(town, build.HILLS, one))
        self.assertTrue(self.reaches(town, build.HILLS, both))
        self.assertFalse(self.reaches(town, build.PATROL_ABOVE, one), 'the towers must seal the crossing from the rest of the ring')

    def test_nobody_starts_where_a_trigger_is_looking(self):
        for area in (build.COUNTING_PLACE, build.FOOT_OF_WALL, build.FAR_SIDE, build.SIGNAL_HILL, build.HILLS):
            here = [u.unit_const for u in self.units if u.player != 0 and u.unit_const != 837
                    and area['area_x1'] <= u.x <= area['area_x2'] + 1 and area['area_y1'] <= u.y <= area['area_y2'] + 1]
            self.assertEqual(here, [], area)

    def test_nothing_shares_a_tile_with_a_wall(self):
        walls = [(int(u.x), int(u.y)) for u in self.units if u.unit_const in WALLS]
        others = {(int(u.x), int(u.y)) for u in self.units if u.unit_const not in WALLS}
        self.assertEqual((len(walls), set(walls) & others), (len(set(walls)), set()))

    @unittest.skipUnless(shutil.which('g++'), 'needs g++')
    def test_counting_and_timing(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / 't.cpp').write_text(STAND_INS + (P / 'plataea.xs').read_text() + DRIVER)
            subprocess.run(['g++', '-o', f'{d}/t', f'{d}/t.cpp'], check=True)
            got = [int(subprocess.run([f'{d}/t', str(i)], capture_output=True, text=True).stdout) for i in range(11)]
        #          count patrol hunger noise reserve sortie Thebans beacons few enough wood
        self.assertEqual(got, [30, 0, 600, 40, 10, 55, 60, -1, 1, -1, 30])


if __name__ == '__main__': unittest.main()
