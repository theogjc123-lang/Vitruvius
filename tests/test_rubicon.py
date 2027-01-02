"""Run: python3 tests/test_rubicon.py     (building needs pillow; the mock river needs g++)
Checks the finished mod, the links between its files, who counts as having crossed, and when the Senate goes to war."""
import csv, itertools, math, re, shutil, subprocess, sys, tempfile, unittest, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'next_class/projects/rubicon'
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'tests')]
import ai_stage, check_per, xs_guide_lessons as xs
from test_seven_hills import STAND_INS
sys.path.insert(0, str(P)); sys.modules.pop('build', None)
import build as rubicon
from check_rms import check
from preview_lands import active
COMMON = P / 'out/Rubicon/resources/_common'
T = {n: (COMMON / f / n).read_text() for n, f in rubicon.FILES.items()}
RMS = T['Rubicon.rms']
USUAL_SIZE = {2: 120, 4: 168, 6: 200, 8: 220}

MORE = r"""
std::map<int, int> goals; const int cAttributeGold2 = 3;
void xsSetGoal(int id, int value) { goals[id] = value; }
"""
DRIVER = r"""
void put(int id, int owner, int kind, float x, float y) { Unit u = {id, owner, kind, x, y, true}; units[id] = u; }
int main(int n, char** a) {
    int test = atoi(a[1]); inGame[1] = inGame[2] = inGame[3] = true;                // 200 tiles wide; x > y is north
    put(1, 1, 109, 120, 80); put(2, 2, 109, 80, 120); put(3, 3, 109, 150, 110);
    if (test == 1) for (int i = 0; i < 4; i++) put(10 + i, 1, 906, 90, 110);         // four are not enough
    if (test == 2) for (int i = 0; i < 5; i++) put(10 + i, 1, i % 2 ? 900 : 912, 90, 110);
    if (test == 3) for (int i = 0; i < 9; i++) put(10 + i, 1, 906, 104, 104);        // standing in the river
    if (test == 4) for (int i = 0; i < 9; i++) put(10 + i, 2, 906, 140, 60);         // the south goes north
    if (test == 5) for (int i = 0; i < 9; i++) put(10 + i, 1, 83, 90, 110);          // villagers
    if (test == 6) { for (int i = 0; i < 5; i++) put(10 + i, 1, 906, 90, 110); units[1].alive = false; }   // the Town Center fell later
    if (test == 7) for (int i = 0; i < 5; i++) put(10 + i, 1, 906, 90 + i, 99 + i);  // 9 / 1.41 = 6.4 tiles from the middle: not yet ashore
    if (test == 8) for (int i = 0; i < 5; i++) put(10 + i, 1, 906, 90 + i, 100 + i); // 7.07 tiles: ashore
    TURN
}
"""
MAP_TURN = 'for (now = 1; now <= 40; now++) { rubiconWatch(); } int before = arrays; for (; now < 3000; now++) rubiconWatch(); printf("%.0f %.0f %d %s", gold[1], gold[2], arrays - before, said.substr(said.find("|") + 1).c_str());'
AI_TURN = 'int seen = 0; for (int i = 0; i < 16; i++) { askTheRiver(); if (goals[101]) seen = seen * 10 + goals[101]; } printf("%d", seen);'


class Rubicon(unittest.TestCase):
    def test_finished_mod_is_what_the_program_builds(self):
        self.assertEqual(T, rubicon.finished()); self.assertFalse(re.search(r'@\w+@', ''.join(T.values()))); self.assertEqual((COMMON / 'ai/Senatus.ai').read_text(), '')
        names = zipfile.ZipFile(P / 'out/Rubicon.zip').namelist(); self.assertIn('info.json', names); self.assertIn('resources/_common/ai/Senatus/town.per', names)

    def test_every_link(self):
        self.assertEqual(rubicon.check(T), [])
        for name, old, new, word in (('Rubicon.rms', 'rubicon.xs', 'rubikon.xs', 'does not exist'), ('senate.xs', 'askTheRiver', 'askRiver', 'no such function'), ('senate.xs', 'include "river.xs"', 'include "rivers.xs"', 'does not exist')):
            self.assertTrue(any(word in f for f in rubicon.check(T | {name: T[name].replace(old, new, 1) if name != 'Rubicon.rms' else T[name].replace('#includeXS rubicon.xs', '#includeXS rubikon.xs')})), name)
        late = T | {'Senatus.per': T['Senatus.per'].replace('(load "Senatus/town")\n', '') + '(load "Senatus/town")\n'}; self.assertTrue(any('before the include' in f for f in rubicon.check(late)))
        self.assertIn(f'GOAL_CROSSER = {rubicon.GOAL_CROSSER};', T['senate.xs']); self.assertIn(f'(defconst gl-crosser {rubicon.GOAL_CROSSER})', T['Senatus.per'])

    def test_scripts_are_sound(self):
        self.assertEqual(check(RMS), []); self.assertEqual(check_per.faults(T['Senatus/town.per'] + T['Senatus.per']), [])
        known = {r['name'] for f in ('functions', 'constants') for r in csv.DictReader((ROOT / f'knowledge/xs/{f}.csv').read_text().splitlines())}
        for n in ('river.xs', 'rubicon.xs', 'senate.xs'): self.assertEqual({w for w in re.findall(r'\b(?:xs|c)[A-Z]\w+', re.sub(r'//[^\n]*', '', T[n]))} - known, set(), n)
        goals = re.findall(r'\(defconst gl-\S+ (\d+)\)', T['Senatus/town.per'] + T['Senatus.per']); self.assertEqual(len(goals), len(set(goals)))
        self.assertNotRegex(T['senate.xs'] + T['river.xs'], r'xsSetPlayerAttribute|xsEffectAmount|xsChatData')         # an AI's script must not touch the game

    @unittest.skipUnless(xs.checker(), 'needs xs-check')
    def test_strict_xs_checker(self):
        for n in ('rubicon.xs', 'senate.xs'): self.assertEqual(xs.check(T[n].replace('include "river.xs";', T['river.xs'])), [], n)

    def test_connections_that_build_on_each_other(self):
        self.assertLess(RMS.index('accumulate_connections'), RMS.index('create_connect_')); self.assertTrue(rubicon.RIVER < rubicon.BEACH < rubicon.BANK)

    def test_every_number_of_players_has_a_fair_home(self):
        for players in range(2, 9):
            words = active(RMS, {f'{players}_PLAYER_GAME'}); size = USUAL_SIZE[players + players % 2]; at = {}
            for i, w in enumerate(words):
                if w == 'assign_to_player': k = max(j for j in range(i) if words[j] == 'land_position'); at[int(words[i + 1])] = (float(words[k + 1]) * size / 100, float(words[k + 2]) * size / 100)
            self.assertEqual(sorted(at), list(range(1, players + 1)))
            for seat, (x, y) in at.items():
                north = (x - y) / math.sqrt(2); self.assertEqual(north > 0, seat % 2 == 1); self.assertTrue(25 < abs(north) < 29, (players, seat, north)); self.assertGreater(min(x, y, size - x, size - y), 14)
            self.assertGreater(min(math.dist(a, b) for a, b in itertools.combinations(at.values(), 2)), 45, players)

    @unittest.skipUnless(shutil.which('g++'), 'needs g++')
    def test_mock_river(self):
        def play(name, turn):
            code = re.sub(r'rule (\w+)\s+active\s+minInterval \d+\s+maxInterval \d+', r'void \1()', T[name]).replace('include "river.xs";', T['river.xs'])
            with tempfile.TemporaryDirectory() as d:
                (Path(d) / 't.cpp').write_text(STAND_INS + MORE + code + DRIVER.replace('TURN', turn)); subprocess.run(['g++', '-o', f'{d}/t', f'{d}/t.cpp'], check=True)
                return [subprocess.run([f'{d}/t', str(i)], capture_output=True, text=True).stdout for i in range(9)]
        quiet = '0 0 0 '; first = '300 0 0 Alea iacta est! Player 1 has crossed the Rubicon.|'; second = '0 300 0 Alea iacta est! Player 2 has crossed the Rubicon.|'
        # test 6 begins with the centre already gone, so that home is unknown and nobody is accused
        self.assertEqual(play('rubicon.xs', MAP_TURN), [quiet, quiet, first, quiet, second, quiet, quiet, quiet, first])
        self.assertEqual(play('senate.xs', AI_TURN), ['0', '0', '11', '0', '22', '0', '0', '0', '11'])


class Senate(unittest.TestCase):
    """The AI on the practice stage. What askTheRiver answers is played by us, from the second `crossing` on."""
    def play(self, crossing=10**9, minutes=45, ally=False, gone=10**9):
        log = []
        class World(ai_stage.Stage):
            def act(s, x, num, goals):
                if x[0] == 'xs-script-call': goals[num('gl-crosser')] = 1 if crossing <= s.t < gone else 0
                elif x[0] == 'up-find-player': goals[num(x[3])] = 2
                elif x[0] == 'up-modify-sn': s.sn[x[1]] = goals[num(x[3])]
                else:
                    if x[0] in ('chat-to-all', 'attack-now', 'up-reset-attack-now'): log.append((s.t, x[0], str(x[1]).strip('"') if len(x) > 1 else s.sn.get('sn-target-player-number', 0)))
                    if x[0] != 'up-reset-attack-now': super().act(x, num, goals)
            def __getitem__(s, key):
                if key == 'stance-toward target-player enemy': return not (ally and s.sn.get('sn-target-player-number') == 1)
                if key == 'player-in-game target-player': return s.sn.get('sn-target-player-number', 0) > 0 and not (s.t >= gone and s.sn['sn-target-player-number'] == 1)
                return super().__getitem__(key)
        w = World(); w.goals, w.done = ai_stage.run_per.play(T['Senatus/town.per'] + T['Senatus.per'], range(0, minutes * 60, 1), w); return w, log
    def said(self, log, word): return [t for t, a, b in log if word in str(b)]
    def marches(self, log): return [(t, b) for t, a, b in log if a == 'attack-now']

    def test_he_keeps_the_peace_and_then_loses_patience(self):
        w, log = self.play(); self.assertEqual(self.said(log, 'long enough'), [1500]); self.assertEqual(len(self.said(log, 'consuls')), 1)
        self.assertGreaterEqual(self.marches(log)[0][0], 1500); self.assertEqual({b for _, b in self.marches(log)}, {2}); self.assertEqual(w.age, 3)

    def test_a_crossing_is_war_with_that_player(self):
        w, log = self.play(crossing=900); at = self.said(log, 'consuls'); self.assertEqual(len(at), 1); self.assertTrue(900 <= at[0] <= 903, at)
        M = self.marches(log); self.assertEqual({b for _, b in M}, {1}); self.assertTrue(all(b[0] - a[0] >= 180 for a, b in zip(M, M[1:]))); self.assertEqual(self.said(log, 'long enough'), [])

    def test_an_ally_may_cross(self):
        _, log = self.play(crossing=600, minutes=24, ally=True); self.assertEqual(self.said(log, 'consuls') + self.marches(log), [])

    def test_peace_returns(self):
        w, log = self.play(crossing=900, gone=1800, minutes=50); self.assertEqual(self.said(log, 'peace again'), [1800]); self.assertEqual([t for t, _ in self.marches(log) if 1800 <= t < 3300], [])
        self.assertIn((1800, 'up-reset-attack-now', 1), log)


if __name__ == '__main__': unittest.main()
