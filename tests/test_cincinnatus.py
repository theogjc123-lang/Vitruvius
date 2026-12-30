"""Run: python3 -m unittest tests/test_cincinnatus.py
Checks the mod's files, and rehearses his temper: peace, a wolf, a raid, the march, and the way home."""
import csv, re, shutil, subprocess, sys, tempfile, unittest, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'projects/cincinnatus'
sys.path[:0] = [str(ROOT / 'scripts'), str(P)]
sys.modules.pop('build', None)
import build
from rehearse_ai import Rehearsal, read
FILES = build.files_in_order()
MARCH, HOME, PLOUGH, SWORD = 'attack-now', 'up-retreat-now', 1, 3


def names(file, column): return {r[column] for r in csv.DictReader((ROOT / 'knowledge' / file).read_text(encoding='utf-8').splitlines())}


class Man(Rehearsal):
    """Cincinnatus in a quiet Feudal town, where nothing can be bought unless the test says so."""
    def __init__(self):
        no = lambda *a: False
        super().__init__(FILES, {'current-age': 1, 'town-under-attack': False, 'up-enemy-units-in-town': 0, 'military-population': 12,
            'civilian-population': 30, 'player-in-game': lambda p: p in (1, 2, 3), 'stance-toward': lambda p, s: (s == 'enemy') == (p != 2),
            'taunt-detected': no, 'building-type-count-total': lambda b: 1, 'unit-type-count-total': lambda u: 0, 'can-train': no, 'can-build': no,
            'can-research': no, 'can-sell-commodity': no, 'food-amount': 0, 'gold-amount': 0, 'housing-headroom': 10, 'population-headroom': 100,
            'resource-found': True, 'dropsite-min-distance': lambda r: 2, 'sheep-and-forage-too-far': False, 'idle-farm-count': 0})
        self.second()

    def attack(self, player, units):
        self.world.update({'town-under-attack': True, 'up-enemy-units-in-town': units}); self.threat = (self.now, player, 906, 904)
        said = self.second(); self.world.update({'town-under-attack': False, 'up-enemy-units-in-town': 0}); return said

    def wait(self, seconds): return [(self.now - 1, o) for _ in range(seconds) for o in self.second()]
    state = property(lambda self: self.goals[1])


class Files(unittest.TestCase):
    def test_build_accepts_them(self): self.assertEqual(build.check(), [])

    def test_build_catches_the_usual_slips(self):
        slips = {'missing file': ('Cincinnatus.per', 'Cincinnatus/town', 'Cincinnatus/city', 'does not exist'),
                 'wrong order': ('Cincinnatus.per', '(load "Cincinnatus/names")\n(load "Cincinnatus/dictator")', '(load "Cincinnatus/dictator")\n(load "Cincinnatus/names")', 'before it is defined'),
                 'lost bracket': ('Cincinnatus/army.per', '(train spearman-line)', '(train spearman-line', 'brackets'),
                 'lost arrow': ('Cincinnatus/army.per', '=>', '', 'no =>'),
                 'gatherers': ('Cincinnatus/economy.per', 'food-gatherer-percentage 65', 'food-gatherer-percentage 60', 'not 100'),
                 'misspelt name': ('Cincinnatus/dictator.per', '(goal gl-state state-called)', '(goal gl-state state-caled)', 'state-caled')}
        for title, (name, old, new, message) in slips.items():
            with self.subTest(title), tempfile.TemporaryDirectory() as d:
                shutil.copytree(P, Path(d) / 'p'); f = Path(d) / 'p/source' / name; text = f.read_text(); self.assertIn(old, text)
                f.write_text(text.replace(old, new, 1))
                r = subprocess.run([sys.executable, 'build.py'], cwd=Path(d) / 'p', capture_output=True, text=True)
                self.assertNotEqual(r.returncode, 0); self.assertIn(message, r.stderr)

    def test_every_word_is_known(self):
        commands = names('ai/commands.csv', 'command') | {'defrule', 'defconst', 'and', 'or', 'not', 'true', 'false'}
        techs = names('technologies/technologies.csv', 'ai_name')
        numbers = {n.lstrip('_') for n in names('ai/strategic_numbers.csv', 'name')}
        for f in FILES:
            text = build.code(f)
            self.assertLessEqual(set(re.findall(r'\(\s*([a-z][\w-]*)', text)), commands, f.name)
            self.assertLessEqual(set(re.findall(r'\bsn-[\w-]+', text)), numbers, f.name)
            self.assertLessEqual(set(re.findall(r'\bri-[\w-]+', text)), techs, f.name)

    def test_every_order_that_costs_asks_first(self):
        for f in FILES:
            for item in read(f.read_text()):
                if item[0] != 'defrule': continue
                cut = item.index('=>')
                for order in item[cut:]:
                    if order[0] in ('build', 'train', 'research', 'sell-commodity'): self.assertIn(['can-' + order[0]] + order[1:], item[:cut])

    def test_mod_is_current_and_complete(self):
        mod = P / 'out/Cincinnatus'; ai = mod / 'resources/_common/ai'
        self.assertEqual((ai / 'Cincinnatus.ai').read_bytes(), b'')
        for f in FILES: self.assertEqual((ai / f.relative_to(P / 'source')).read_bytes(), f.read_bytes())
        with zipfile.ZipFile(P / 'out/Cincinnatus.zip') as z:
            self.assertEqual(set(z.namelist()), {p.relative_to(mod).as_posix() for p in mod.rglob('*') if p.is_file()})


class Temper(unittest.TestCase):
    def test_peace_and_small_troubles(self):
        man = Man()
        self.assertEqual(man.wait(2000), [])
        self.assertEqual(man.attack(0, 5), []); self.assertEqual(man.state, PLOUGH)        # wolves
        self.assertEqual(man.attack(1, 1), []); self.assertEqual(man.state, PLOUGH)        # a scout
        self.assertEqual(man.attack(2, 9), []); self.assertEqual(man.state, PLOUGH)        # an ally's stray arrow

    def test_raid_march_and_home(self):
        man = Man(); man.wait(100); said = man.attack(3, 4); began = man.now - 1
        self.assertIn('plough', said[0]); self.assertEqual((man.state, man.sn['sn-target-player-number'], man.sn['sn-percent-attack-soldiers']), (SWORD, 3, 90))
        self.assertEqual(man.wait(120), [])                                                # 12 soldiers are too few
        man.world['military-population'] = 14
        orders = man.wait(1000); marches = [t - began for t, o in orders if o == MARCH]
        self.assertEqual(marches[0], 121); self.assertTrue(all(b - a == 180 for a, b in zip(marches, marches[1:]))); self.assertLess(marches[-1], 960)
        self.assertEqual([t - began for t, o in orders if o == HOME], [960])
        self.assertEqual((man.state, man.sn['sn-percent-attack-soldiers']), (PLOUGH, 0))
        self.assertEqual(man.wait(1000), [])
        man.attack(1, 6); self.assertEqual((man.state, man.sn['sn-target-player-number']), (SWORD, 1))    # he can be called again

    def test_he_does_not_leave_a_burning_town(self):
        man = Man(); man.world['military-population'] = 20; man.attack(3, 4)
        man.world['town-under-attack'] = True; self.assertEqual(man.wait(1100), []); self.assertEqual(man.state, SWORD)
        man.world['town-under-attack'] = False; self.assertIn(HOME, [o for _, o in man.wait(1)] + [o for _, o in man.wait(1)])

    def test_he_stops_when_the_enemy_falls(self):
        man = Man(); man.attack(3, 4); man.wait(30); man.world['player-in-game'] = lambda p: p == 1
        self.assertIn(HOME, [o for _, o in man.wait(1)]); self.assertEqual(man.state, PLOUGH)


if __name__ == '__main__': unittest.main()
