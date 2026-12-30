"""Run: python3 -m unittest tests/test_vesuvius.py     (needs pillow; the mock eruption needs g++)
Checks both versions of the mod, the size of the mountain, and what an eruption does to those who stay."""
import csv, math, re, shutil, subprocess, sys, tempfile, unittest, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'projects/vesuvius'; OLD = P / 'first_version'
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'tests')]
from test_seven_hills import STAND_INS
sys.path.insert(0, str(P)); sys.modules.pop('build', None)
import build as vesuvius
from check_rms import check
MAP, SCRIPT = 'resources/_common/random-map-scripts/Vesuvius.rms', 'resources/_common/xs/vesuvius.xs'
RMS, XS = (P / 'out/Vesuvius' / MAP).read_text(), (P / 'out/Vesuvius' / SCRIPT).read_text()

MORE = r"""
std::map<int, float> health; int lastDraw = 0;
const int cVillagerClass = 904, cMonkClass = 918, cMonkWithRelicClass = 943, cSiegeWeaponClass = 913, cScorpionClass = 955;
int xsGetRandomNumberLH(int low, int high) { if (low != 420 || high != 661) exit(8); return lastDraw = (lastDraw ? 660 : 420); }
float xsGetUnitHitpoints(int id) { return health[id]; }
bool xsSetUnitHitpoints(int id, float v) { health[id] = v; return true; }
void xsChatData(string s) { said += s + "|"; }
"""
DRIVER = r"""
void man(int id, int owner, int kind, float x, float y, float hp) { Unit u = {id, owner, kind, x, y, true}; units[id] = u; health[id] = hp; }
void run(int until) { while (now < until) { now++; vesuviusWakes(); } }
int main(int n, char** a) {
    int test = atoi(a[1]); inGame[1] = inGame[2] = inGame[8] = true;           // 200 tiles wide: the crater is at 100, 100
    if (test == 0) { man(1, 1, 904, 100, 100, 25); man(2, 2, 912, 114, 86, 200); man(3, 8, 906, 114.5, 100, 40); man(4, 1, 903, 100, 100, 500);
                     run(599); printf("%.0f ", health[1]); run(600); printf("%.0f ", health[1]); run(614); printf("%.0f ", health[1]); run(1000); printf("%.0f %.0f %.0f %.0f", health[1], health[2], health[3], health[4]); }
    if (test == 1) { run(554); printf("[%s]", said.c_str()); run(700); printf("%s", said.c_str()); }
    if (test == 2) { man(1, 1, 906, 100, 100, 1000); run(660 + 419); float one = health[1]; run(660 + 420); printf("%.0f %.0f ", one, health[1]); run(660 + 420 + 60 + 659); one = health[1]; run(now + 1); printf("%.0f %.0f", one, health[1]); }
    if (test == 3) { man(1, 1, 906, 100, 100, 100); man(2, 1, 906, 101, 100, 100); run(600); units[2].alive = false; run(605); printf("%.0f %.0f", health[1], health[2]); }
    if (test == 4) { run(1); int before = arrays; run(9000); printf("%d", arrays - before); }
    if (test == 5) { man(1, 2, 906, 100, 100, 100); inGame[2] = false; run(700); printf("%.0f", health[1]); }
}
"""


class Vesuvius(unittest.TestCase):
    def test_both_maps_are_sound_and_current(self):
        self.assertEqual(check(RMS), []); self.assertEqual(check((OLD / 'out/Vesuvius' / MAP).read_text()), [])
        self.assertEqual((RMS, XS), (vesuvius.fill('Vesuvius.rms'), vesuvius.fill('vesuvius.xs')))
        names = zipfile.ZipFile(P / 'out/Vesuvius.zip').namelist(); self.assertTrue({'info.json', MAP, SCRIPT} <= set(names))
        self.assertNotIn('includeXS', (OLD / 'out/Vesuvius' / MAP).read_text()); self.assertFalse((OLD / 'out/Vesuvius' / SCRIPT).exists())
        self.assertIn('#includeXS vesuvius.xs', RMS)

    def test_the_script_is_the_only_change_to_the_map(self):
        old = [l for l in (OLD / 'source/Vesuvius.rms').read_text().splitlines()]; new = (P / 'source/Vesuvius.rms').read_text().splitlines()
        self.assertEqual([l for l in new if l not in old], ['   Now and then it erupts: see vesuvius.xs. */' if '*/' in new[2] else '   Now and then it erupts: see vesuvius.xs.', '#includeXS vesuvius.xs'])

    def test_homes_stand_clear_of_the_ash(self):
        for size, players in ((120, 2), (144, 3), (168, 4), (200, 6), (220, 8), (240, 8)):
            home = .38 * size; self.assertGreater(home * math.cos(math.pi / 4) - 8, vesuvius.ASH_REACH, size)     # the nearest edge of a town, on the diagonal
        self.assertLessEqual(max(int(d) for d in re.findall(r'place_on_specific_land_id 20\n(?:.*\n){1,2}?  max_distance_to_players (\d+)', RMS)), vesuvius.SLOPE_ENDS)

    def test_xs_uses_real_functions(self):
        known = {r['name'] for f in ('functions', 'constants') for r in csv.DictReader((ROOT / f'knowledge/xs/{f}.csv').read_text().splitlines())}
        code = re.sub(r'//[^\n]*', '', XS); self.assertEqual({w for w in re.findall(r'\b(?:xs|c)[A-Z]\w+', code)} - known, set()); self.assertNotIn('TriggerVariable', code)
        self.assertEqual(code.count('addKind(c'), int(re.search(r'kinds = xsArrayCreateInt\((\d+)', code)[1]))

    @unittest.skipUnless(shutil.which('g++'), 'needs g++')
    def test_mock_eruption(self):
        code = re.sub(r'rule (\w+)\s+active\s+minInterval \d+\s+maxInterval \d+', r'void \1()', XS)
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / 't.cpp').write_text(STAND_INS + MORE + code + DRIVER); subprocess.run(['g++', '-o', f'{d}/t', f'{d}/t.cpp'], check=True)
            got = [subprocess.run([f'{d}/t', str(i)], capture_output=True, text=True).stdout for i in range(6)]
        self.assertEqual(got[0], '25 17 1 1 104 40 500')                  # a villager is spared at 1; the corner burns; one step beyond does not; nor do buildings
        self.assertEqual(got[1], '[]Vesuvius mutters. You have 45 seconds to come down!|Vesuvius erupts! The ash falls for 60 seconds.|The mountain sleeps. Its gold is waiting.|')
        self.assertEqual(got[2], '904 896 808 800')                       # the rest lasts from 420 to 660 seconds
        self.assertEqual(got[3:], ['84 92', '0', '100'])                  # nobody burns twice; no new lists; a defeated player


if __name__ == '__main__': unittest.main()
