"""Run: python3 -m unittest tests/test_fabius.py
Checks both versions of the mod, and rehearses his patience, his raids, his one great battle, and his gentle manner."""
import csv, re, shutil, subprocess, sys, tempfile, unittest, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'projects/fabius'; OLD = P / 'first_version'
sys.path[:0] = [str(ROOT / 'scripts'), str(P)]; sys.modules.pop('build', None)
import build
from rehearse_ai import Rehearsal, read
WATCH, RAID, STRIKE, WARNED = 1, 2, 3, 4
EASIEST, STANDARD, MODERATE, HARD, HARDEST, EXTREME = 4, 3, 2, 1, 0, -1


def files(folder):
    first = folder / 'source/Fabius.per'; return [first] + [folder / f'source/{n}.per' for n in re.findall(r'^\(load "([^"]+)"\)', first.read_text(), re.M)]


def names(file, column): return {r[column] for r in csv.DictReader((ROOT / 'knowledge' / file).read_text(encoding='utf-8').splitlines())}


class Man(Rehearsal):
    def __init__(self, folder=OLD, level=HARD, mine=0, theirs=20):
        no = lambda *a: False; self.shout = False
        super().__init__(files(folder), {'difficulty': level, 'current-age': 2, 'town-under-attack': False, 'military-population': mine, 'their-military-population': theirs,
            'civilian-population': 30, 'player-in-game': lambda p: p == self.world['find-enemy'], 'find-enemy': 2, 'taunt-detected': lambda who, n: self.shout and who == 'any-enemy' and n == 'mercy',
            'building-type-count-total': lambda b: 1, 'unit-type-count-total': lambda u: 12, 'can-train': no, 'can-build': no, 'can-research': no,
            'can-sell-commodity': no, 'food-amount': 0, 'gold-amount': 0, 'housing-headroom': 10, 'population-headroom': 100, 'resource-found': True,
            'dropsite-min-distance': lambda r: 2, 'sheep-and-forage-too-far': False, 'idle-farm-count': 0}); self.log = []

    def wait(self, seconds):
        new = [(self.now - 1, o) for _ in range(seconds) for o in self.second()]; self.log += new
        if any(o.startswith('acknowledge-taunt') for _, o in new): self.shout = False
        return new
    def times(self, order): return [t for t, o in self.log if o == order]
    @property
    def state(self): return self.goals[1]


class Files(unittest.TestCase):
    def test_build_accepts_both_and_the_mod_is_current(self):
        self.assertEqual(build.check(), [])
        for folder in (P, OLD):
            ai = folder / 'out/Fabius/resources/_common/ai'; self.assertEqual((ai / 'Fabius.ai').read_bytes(), b'')
            for f in files(folder): self.assertEqual((ai / f.relative_to(folder / 'source')).read_bytes(), f.read_bytes())
            self.assertIn('info.json', zipfile.ZipFile(folder / 'out/Fabius.zip').namelist())
        self.assertEqual((OLD / 'build.py').read_bytes(), (P / 'build.py').read_bytes())

    def test_every_word_is_known_and_every_cost_is_asked(self):
        commands = names('ai/commands.csv', 'command') | {'defrule', 'defconst', 'and', 'or', 'not', 'true', 'false'}
        techs, numbers = names('technologies/technologies.csv', 'ai_name'), {n.lstrip('_') for n in names('ai/strategic_numbers.csv', 'name')}
        for f in files(P) + files(OLD):
            text = build.code(f)
            self.assertLessEqual(set(re.findall(r'\(\s*([a-z][\w-]*)', text)), commands, f.name); self.assertLessEqual(set(re.findall(r'\bsn-[\w-]+', text)), numbers, f.name)
            self.assertLessEqual(set(re.findall(r'\bri-[\w-]+', text)), techs, f.name)
            for item in read(f.read_text()):
                if item[0] != 'defrule': continue
                cut = item.index('=>'); self.assertLessEqual(len(item) - 1, 32, f.name)
                for order in item[cut:]:
                    if order[0] in ('build', 'train', 'research', 'sell-commodity'): self.assertIn(['can-' + order[0]] + order[1:], item[:cut])


class Patience(unittest.TestCase):
    def test_raids_come_and_go(self):
        for folder in (OLD, P):
            man = Man(folder, HARD, mine=12); man.wait(1500); out, home = man.times('attack-now'), man.times('up-retreat-now')
            self.assertEqual(out, [540, 855, 1170, 1485]); self.assertEqual(home, [615, 930, 1245]); self.assertEqual(man.sn['sn-percent-attack-soldiers'], 30)

    def test_too_few_stay_home(self):
        man = Man(mine=7); man.wait(1500); self.assertEqual(man.times('attack-now'), [])

    def test_a_raid_ends_when_his_own_town_is_struck(self):
        man = Man(mine=12); man.wait(560); self.assertEqual(man.state, RAID); man.world['town-under-attack'] = True; man.wait(2); self.assertEqual(man.state, WATCH); self.assertEqual(man.times('up-retreat-now'), [560])

    def test_he_strikes_only_when_stronger_and_leaves_when_weaker(self):
        man = Man(mine=44, theirs=30); man.wait(300); self.assertEqual(man.times('attack-now'), [])
        man.world['military-population'] = 45; man.wait(1); self.assertEqual((man.state, man.sn['sn-percent-attack-soldiers'], man.sn['sn-target-player-number']), (STRIKE, 90, 2))
        man.wait(250); self.assertEqual(man.times('attack-now'), [300, 420, 540])
        man.world['military-population'] = 29; man.wait(1); self.assertEqual(man.state, WATCH); self.assertEqual(len(man.times('up-retreat-now')), 1)
        poor = Man(mine=29, theirs=0); poor.wait(500); self.assertEqual(poor.times('attack-now'), [])

    def test_a_fallen_enemy_and_the_next(self):
        man = Man(mine=60, theirs=20); man.wait(10); man.world['find-enemy'] = 3; man.wait(1); self.assertEqual(man.state, WATCH); man.wait(1)
        self.assertEqual((man.state, man.sn['sn-target-player-number']), (STRIKE, 3))


class Gentleness(unittest.TestCase):
    def test_levels_run_the_right_way(self):
        got = {n: Man(P, n) for n in (EASIEST, STANDARD, MODERATE, HARD, HARDEST, EXTREME)}
        for n, man in got.items(): man.wait(1); got[n] = tuple(man.goals[g] for g in (6, 7, 8, 9, 10, 11))
        self.assertEqual(got[EASIEST], (1, 900, 600, 300, 14, 30)); self.assertEqual(got[STANDARD], got[EASIEST]); self.assertEqual(got[MODERATE], (0, 720, 420, 200, 60, 55))
        self.assertTrue(got[HARD] == got[HARDEST] == got[EXTREME] == (0, 540, 240, 150, 200, 90))

    def test_he_warns_the_child(self):
        man = Man(P, EASIEST, mine=14, theirs=2); man.wait(2500)
        warned = [t for t, o in man.log if 'My riders' in o]; self.assertEqual(warned[0], 900); self.assertEqual(man.times('attack-now')[:2], [960, 960 + 75 + 600 + 60]); self.assertNotEqual(man.state, STRIKE)
        hard = Man(P, HARD, mine=14); hard.wait(2500); self.assertFalse([o for _, o in hard.log if 'My riders' in o])

    def test_mercy(self):
        for start, state in ((910, WARNED), (970, RAID), (100, WATCH)):
            man = Man(P, STANDARD, mine=14); man.wait(start); self.assertEqual(man.state, state); man.shout = True; now = man.now; man.wait(1); man.wait(599)
            self.assertFalse(man.shout); self.assertEqual(man.state, WATCH); self.assertEqual([t for t in man.times('attack-now') if t > now], []); man.wait(62); self.assertEqual(man.state, RAID)
        hard = Man(P, HARD, mine=12); hard.wait(560); hard.shout = True; hard.wait(1); self.assertEqual(hard.state, RAID); self.assertTrue(any('Hannibal' in o for _, o in hard.log))

    def test_soldiers_and_villagers_are_capped(self):
        for level, soldiers, hands in ((EASIEST, 14, 30), (MODERATE, 60, 55), (HARD, 200, 90)):
            man = Man(P, level); man.world.update({'can-train': lambda u: True, 'unit-type-count-total': lambda u: 0 if u != 'villager' else man.hands}); man.hands = hands - 1; man.world['military-population'] = soldiers - 1
            orders = {o for _, o in man.wait(2)}; self.assertIn('train villager', orders); self.assertIn('train knight-line', orders)
            man.hands, man.world['military-population'] = hands, soldiers; self.assertFalse([o for _, o in man.wait(2) if o.startswith('train')])


if __name__ == '__main__': unittest.main()
