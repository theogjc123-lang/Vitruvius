"""Run: python3 -m unittest tests/test_seven_hills.py     (needs pillow; the mock battle needs g++)
Checks the finished mod, and runs seven_hills.xs outside the game against stand-ins for the
game's functions. That tests the rules of the hills, not the game itself."""
import csv, itertools, json, math, re, shutil, subprocess, sys, tempfile, unittest, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'projects/seven_hills'
sys.path[:0] = [str(ROOT / 'scripts'), str(P)]
import build as seven
from check_rms import check
MOD = P / 'out/Seven Hills of Rome'
RMS = (MOD / 'resources/_common/random-map-scripts/Seven Hills of Rome.rms').read_text()
XS = (MOD / 'resources/_common/xs/seven_hills.xs').read_text()

STAND_INS = r"""
#include <cstdio>
#include <cstdlib>
#include <string>
#include <map>
typedef std::string string;
struct vector { float x, y; };
struct Unit { int id, owner, kind; float x, y; bool alive; };
std::map<int, Unit> units; std::map<int, std::map<int, int> > ints; std::map<int, std::map<int, float> > floats;
std::map<int, std::map<int, string> > strings; std::map<int, int> sizes;
int arrays = 0, now = 0, width = 200; bool inGame[9]; float gold[9]; string said;
const int cInfantryClass = 906, cArcherClass = 900, cCavalryClass = 912, cScoutCavalryClass = 947, cCavalryArcherClass = 936,
    cElephantArcherClass = 926, cConquistadorClass = 923, cHandCannoneerClass = 944, cAttributeGold = 3;
int xsArrayCreateInt(int n, int v, string s) { arrays++; sizes[arrays] = n; for (int i = 0; i < n; i++) ints[arrays][i] = v; return arrays; }
int xsArrayCreateFloat(int n, float v, string s) { arrays++; sizes[arrays] = n; return arrays; }
int xsArrayCreateString(int n, string v, string s) { arrays++; sizes[arrays] = n; return arrays; }
void in(int a, int i) { if (i < 0 || i >= sizes[a]) { printf("outside array %d at %d\n", a, i); exit(9); } }
int xsArrayGetInt(int a, int i) { in(a, i); return ints[a][i]; }
void xsArraySetInt(int a, int i, int v) { in(a, i); ints[a][i] = v; }
float xsArrayGetFloat(int a, int i) { in(a, i); return floats[a][i]; }
void xsArraySetFloat(int a, int i, float v) { in(a, i); floats[a][i] = v; }
string xsArrayGetString(int a, int i) { in(a, i); return strings[a][i]; }
void xsArraySetString(int a, int i, string v) { in(a, i); strings[a][i] = v; }
int xsArrayGetSize(int a) { return sizes[a]; }
// The harsh reading of the documents: the list only grows, and old numbers stay at the end.
int xsGetPlayerUnitIds(int p, int kind, int a) {
    int n = 0;
    for (auto& u : units) if (u.second.alive && u.second.owner == p && u.second.kind == kind) { if (n >= sizes[a]) sizes[a] = n + 1; ints[a][n++] = u.first; }
    return a;
}
bool xsDoesUnitExist(int id) { return units.count(id) && units[id].alive; }
int xsGetUnitOwner(int id) { return units[id].owner; }
vector xsGetUnitPosition(int id) { vector v = {units[id].x, units[id].y}; return v; }
float xsVectorGetX(vector v) { return v.x; }
float xsVectorGetY(vector v) { return v.y; }
int xsGetMapWidth() { return width; }
int xsGetGameTime() { return now; }
bool xsGetPlayerInGame(int p) { return inGame[p]; }
float xsPlayerAttribute(int p, int r) { return gold[p]; }
void xsSetPlayerAttribute(int p, int r, float v) { gold[p] = v; }
void xsChatData(string s, int v) { char b[300]; snprintf(b, 300, s.c_str(), v); said += string(b) + "|"; }
"""
DRIVER = r"""
void put(int id, int owner, int kind, float x, float y) { Unit u = {id, owner, kind, x * width / 100, y * width / 100, true}; units[id] = u; }
void run(int seconds) { for (int s = 0; s < seconds; s++) { now++; sevenHillsWatch(); } }
int owner(int hill) { return xsArrayGetInt(hillOwner, hill); }
int main(int n, char** a) {
    int test = atoi(a[1]); inGame[1] = inGame[2] = true; run(3);
    if (test == 0) { put(1, 1, 906, 50, 50); run(3); printf("%d %s", owner(0), said.c_str()); }                    // one man takes the Palatine
    if (test == 1) { put(1, 1, 906, 50, 50); put(2, 2, 900, 51, 50); run(9); printf("%d", owner(0)); }             // contested: nobody's
    if (test == 2) { put(1, 1, 906, 50, 50); run(3); units[1].x = 0; run(9); printf("%d ", owner(0));              // he leaves: still his
                     put(2, 2, 947, 50, 50); run(3); printf("%d", owner(0)); }                                     // until a rival comes
    if (test == 3) { put(1, 1, 906, 50, 50); run(3); units[1].x = 0; float g = gold[1]; run(600); printf("%.0f %.0f", gold[1] - g, gold[2]); }
    if (test == 4) { for (int h = 0; h < 4; h++) put(h + 1, 1, 912, floats[hillX][h] * 100 / width, floats[hillY][h] * 100 / width);
                     run(3); float g = gold[1]; run(600); printf("%.0f", gold[1] - g); }                           // master of Rome
    if (test == 5) { put(1, 1, 906, 50, 50); run(3); inGame[1] = false; units[1].alive = false; run(4); float g = gold[1]; run(60); printf("%d %.0f", owner(0), gold[1] - g); }
    if (test == 6) { put(1, 1, 906, 50, 50); run(3); int before = arrays; run(5000); printf("%d", arrays - before); }   // no new arrays
    if (test == 7) { put(1, 1, 904, 50, 50); run(6); printf("%d", owner(0)); }                                     // a villager is not enough
    if (test == 8) { put(1, 1, 906, 50, 50); put(2, 1, 906, 51, 51); run(3); units[1].alive = units[2].alive = false; put(3, 2, 906, 50, 50); run(3); printf("%d", owner(0)); }  // the dead do not contest
    if (test == 9) { inGame[8] = true; put(1, 8, 906, 50, 50); run(4); printf("%d", owner(0)); }                   // seats 3 to 7 empty
}
"""


class SevenHills(unittest.TestCase):
    def test_map_script_is_sound(self):
        self.assertEqual(check(RMS), [])
        self.assertNotRegex(RMS + XS, r'@\w+@')

    def test_finished_mod_is_what_the_program_builds(self):
        self.assertEqual(RMS, seven.fill('Seven Hills of Rome.rms', {'@HILLS@': seven.lands(), '@FLAGS@': seven.flags()}))
        self.assertEqual(XS, seven.fill('seven_hills.xs', {'@HILLS@': seven.xs_hills()}))

    def test_map_and_script_agree(self):
        lands = re.findall(r'/\* (The \w+) \*/.*?land_position (\d+) (\d+).*?land_id (\d+)', RMS, re.S)
        self.assertEqual([(n, x, y) for n, x, y, _ in lands], re.findall(r'addHill\(\d, "([\w ]+)", (\d+), (\d+)\)', XS))
        self.assertEqual([i for *_, i in lands], re.findall(r'place_on_specific_land_id (\d+)', RMS))
        included = re.search(r'#includeXS (\S+)', RMS)[1]
        self.assertTrue((MOD / 'resources/_common/xs' / included).is_file())

    def test_real_compass_order(self):
        """On screen: right = x + y, up = x - y."""
        at = {n: (x + y - 100, x - y) for n, b, _ in seven.HILLS for x, y in [seven.position(b)]}
        self.assertTrue(at['The Quirinal'][1] > 25 and at['The Caelian'][1] < -25)
        self.assertTrue(at['The Esquiline'][0] > 0 and at['The Viminal'][0] > 0 and at['The Aventine'][0] < 0 and at['The Capitoline'][0] < 0)

    def test_hills_have_room_on_every_size(self):
        half = 5 + 2 + 3                     # origin square, growth, slope: a rough reach in tiles
        spots = [seven.position(b) for _, b, _ in seven.HILLS]
        for size in (120, 144, 168, 200, 220, 240, 480):
            nearest = min(math.dist(a, b) for a, b in itertools.combinations(spots, 2)) * size / 100
            self.assertGreater(nearest, 2 * half, size)
            home = (38 - seven.RING - 1) * size / 100                     # closest a town can stand to a hill
            self.assertGreater(home, half + 8, size)
            self.assertGreater(size / 2 - .38 * size, 8, size)            # the town fits inside the map

    def test_zip_layout(self):
        names = zipfile.ZipFile(P / 'out/Seven Hills of Rome.zip').namelist()
        self.assertIn('info.json', names)
        self.assertIn('resources/_common/xs/seven_hills.xs', names)
        self.assertFalse([n for n in names if n.startswith('Seven Hills')])
        self.assertEqual(json.loads((MOD / 'info.json').read_text())['Title'], 'Seven Hills of Rome')

    def test_xs_uses_real_functions(self):
        known = {r['name'] for f in ('functions', 'constants') for r in csv.DictReader((ROOT / f'knowledge/xs/{f}.csv').read_text().splitlines())}
        code = re.sub(r'//[^\n]*', '', XS)
        self.assertEqual({w for w in re.findall(r'\b(?:xs|c)[A-Z]\w+', code)} - known, set())
        self.assertNotIn('TriggerVariable', code, 'scenario variables do not exist on a random map')

    @unittest.skipUnless(shutil.which('g++'), 'needs g++')
    def test_mock_battle(self):
        code = re.sub(r'rule (\w+)\s+active\s+minInterval \d+\s+maxInterval \d+', r'void \1()', XS)
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / 't.cpp').write_text(STAND_INS + code + DRIVER)
            subprocess.run(['g++', '-o', f'{d}/t', f'{d}/t.cpp'], check=True)
            got = [subprocess.run([f'{d}/t', str(i)], capture_output=True, text=True).stdout for i in range(10)]
        self.assertTrue(got[0].startswith('1 Seven hills, one city. Hold 4') and got[0].endswith('The Palatine now obeys player 1.|'), got[0])
        #                      contested  kept, taken  1 hill 10 min  4 hills x1.5  defeated  arrays villager dead  seat 8
        self.assertEqual(got[1:], ['0',      '1 2',       '200 0',       '1200',       '0 0',    '0',   '0',     '2',  '8'])


if __name__ == '__main__': unittest.main()
