"""Run: python3 -m unittest tests/test_gift_of_the_nile.py     (needs pillow; the mock flood needs g++)
Checks the finished mod, that everyone gets a fair place, and what a flood pays."""
import csv, itertools, json, math, re, shutil, subprocess, sys, tempfile, unittest, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'projects/gift_of_the_nile'
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'tests'), str(P)]
from test_seven_hills import STAND_INS
sys.path.insert(0, str(P)); sys.modules.pop('build', None)
import build as nile
from check_rms import check
from preview_lands import active
MOD = P / 'out/Gift of the Nile'
RMS = (MOD / 'resources/_common/random-map-scripts/Gift of the Nile.rms').read_text()
XS = (MOD / 'resources/_common/xs/nile.xs').read_text()

MORE = r"""
int drawn[] = {14, 12, 16, 13, 15}, draws = 0;
const int cAttributeFood = 0;
int xsGetRandomNumberLH(int low, int high) { if (low != 12 || high != 17) exit(8); return drawn[draws++ % 5]; }
int xsGetUnitObjectId(int id) { return units[id].kind; }
"""
DRIVER = r"""
void farm(int id, int owner, float x, float y) { Unit u = {id, owner, 50, x, y, true}; units[id] = u; }
void run(int until) { while (now < until) { now++; nileYear(); } }
int main(int n, char** a) {
    int test = atoi(a[1]); inGame[1] = inGame[2] = inGame[8] = true;          // the map is 200 tiles wide: x + y = 200 is mid river
    if (test == 0) { farm(1, 1, 100, 100); farm(2, 1, 92, 92); farm(3, 1, 91, 91); farm(4, 2, 150, 62); farm(5, 8, 30, 160);
                     run(479); printf("%.0f ", gold[1]); run(480); printf("%.0f %.0f %.0f ", gold[1], gold[2], gold[8]);
                     run(780); printf("%.0f ", gold[1]); run(1080); printf("%.0f ", gold[1]); run(1380); printf("%.0f ", gold[1]); run(1680); printf("%.0f", gold[1]); }
    if (test == 1) { run(419); int before = said.size(); run(420); printf("%s", said.substr(before).c_str()); }
    if (test == 2) { farm(1, 1, 100, 100); farm(2, 1, 100, 101); run(480); units[1].alive = false; units[2].owner = 2; run(1080); printf("%.0f %.0f", gold[1], gold[2]); }
    if (test == 3) { farm(1, 2, 100, 100); inGame[2] = false; run(480); printf("%.0f", gold[2]); }
    if (test == 4) { run(1); int before = arrays; run(9000); printf("%d", arrays - before); }
}
"""


class Nile(unittest.TestCase):
    def test_map_script_is_sound(self):
        self.assertEqual(check(RMS), []); self.assertNotRegex(RMS + XS, r'@\w+@')

    def test_finished_mod_is_what_the_program_builds(self):
        self.assertEqual((RMS, XS), (nile.map_script(), nile.xs_script()))
        self.assertTrue((MOD / 'resources/_common/xs' / re.search(r'#includeXS (\S+)', RMS)[1]).is_file())
        names = zipfile.ZipFile(P / 'out/Gift of the Nile.zip').namelist()
        self.assertTrue({'info.json', 'resources/_common/xs/nile.xs'} <= set(names) and not [n for n in names if n.startswith('Gift')])

    def test_river_ends_and_sums_agree_with_the_script(self):
        ends = re.findall(r'land_position (\d+) (\d+)\n  base_size 1\n  number_of_tiles 9\n  zone 10[12]', RMS)
        self.assertEqual([int(x) + int(y) for x, y in ends], [100, 100])           # the river lies on x + y = the width
        self.assertTrue(all(0 < int(v) < 99 for pair in ends for v in pair))        # the guide: 99 or 100 can crash a connection
        self.assertTrue(nile.RIVER < nile.BEACH < nile.BLACK_LAND)

    def test_every_number_of_players_has_a_fair_home(self):
        for players in range(2, 9):
            words = active(RMS, {f'{players}_PLAYER_GAME'}); most = players + players % 2; size = nile.USUAL_SIZE[most]
            at = {}
            for i, w in enumerate(words):
                if w == 'assign_to_player':
                    k = max(j for j in range(i) if words[j] == 'land_position'); at[int(words[i + 1])] = (float(words[k + 1]) * size / 100, float(words[k + 2]) * size / 100)
            self.assertEqual(sorted(at), list(range(1, players + 1)))
            for seat, (x, y) in at.items():
                river = (x + y - size) / math.sqrt(2)
                self.assertEqual(river > 0, seat % 2 == 0); self.assertTrue(25 < abs(river) < 29, (players, seat, river))
                self.assertGreater(min(x, y, size - x, size - y), 14, (players, seat))
            self.assertGreater(min(math.dist(a, b) for a, b in itertools.combinations(at.values(), 2)), 45, players)

    def test_xs_uses_real_functions(self):
        known = {r['name'] for f in ('functions', 'constants') for r in csv.DictReader((ROOT / f'knowledge/xs/{f}.csv').read_text().splitlines())}
        code = re.sub(r'//[^\n]*', '', XS)
        self.assertEqual({w for w in re.findall(r'\b(?:xs|c)[A-Z]\w+', code)} - known, set()); self.assertNotIn('TriggerVariable', code)

    @unittest.skipUnless(shutil.which('g++'), 'needs g++')
    def test_mock_flood(self):
        code = re.sub(r'rule (\w+)\s+active\s+minInterval \d+\s+maxInterval \d+', r'void \1()', XS)
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / 't.cpp').write_text(STAND_INS + MORE + code + DRIVER)
            subprocess.run(['g++', '-o', f'{d}/t', f'{d}/t.cpp'], check=True)
            got = [subprocess.run([f'{d}/t', str(i)], capture_output=True, text=True).stdout for i in range(5)]
        # two farms of player 1 are near enough; heights drawn: 14, 12, 16, 13, 15
        self.assertEqual(got[0], '0 40 20 20 40 130 146 206')
        self.assertEqual(got[1], 'The Nilometer shows 14 cubits: good cheer. Sow by the river!|')
        self.assertEqual(got[2:], ['40 45', '0', '0'])          # lost and captured farms; a defeated player; no new arrays


if __name__ == '__main__': unittest.main()
