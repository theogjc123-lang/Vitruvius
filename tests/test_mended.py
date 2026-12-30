"""Run with a Python that has AoE2ScenarioParser: python -m unittest tests/test_mended.py
Checks every script in the mended lessons, and really runs the Python ones on a scenario.
The lessons on the game's data file run on a small stand-in made of the library's own classes (needs genieutils-py).
For the lessons on recorded games, set REPLAY to a .aoe2record file.
For the lesson on ADEX, set ADEX to its adex.py."""
import contextlib, csv, glob, io, json, os, re, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from check_rms import check
from exam import blocks, names_exist
from review_old_training import LESSONS as MENDED
FOLDER = ROOT / 'training/old_sorted'


def stand_in():
    """A tiny data file: every field real and filled by its type, 600 units for each of two civilizations."""
    import copy, dataclasses, types, typing
    from genieutils import datfile, unit, unitheaders, civ
    from genieutils.versions import Version
    def make(c):
        hints = typing.get_type_hints(c); out = {}
        for f in dataclasses.fields(c):
            h = hints[f.name]
            if typing.get_origin(h) in (types.UnionType, typing.Union): h = next(x for x in typing.get_args(h) if x is not type(None))
            o = typing.get_origin(h) or h
            out[f.name] = tuple(make(x) if dataclasses.is_dataclass(x) else x() for x in typing.get_args(h)) if o is tuple else make(o) if dataclasses.is_dataclass(o) else o() if o in (int, float, str, list, tuple) else None
        return c(**out)
    base = make(unit.Unit); base.hit_points, base.class_ = 100, 6
    base.type_50.armours = [unit.AttackOrArmor(4, 2), unit.AttackOrArmor(3, 2)]; base.type_50.attacks = [unit.AttackOrArmor(4, 10)]
    base.creatable.train_locations = [make(unit.TrainLocation)]
    base.creatable.resource_costs = (unit.ResourceCost(0, 60, 1), unit.ResourceCost(3, 20, 1), unit.ResourceCost(4, 1, 0))
    def units():
        row = [None] * 600
        for i in (38, 74, 280): row[i] = copy.deepcopy(base); row[i].id = i
        row[74].creatable.resource_costs = (unit.ResourceCost(0, 60, 1), unit.ResourceCost(4, 1, 0), unit.ResourceCost(-1, 0, 0))
        return row
    dat = make(datfile.DatFile); dat.version = 'VER 8.8'
    dat.unit_headers = [unitheaders.UnitHeaders(1, []) for _ in range(600)]
    dat.civs = [civ.Civ(1, f'civ{n}', 0, 0, [], 0, units()) for n in range(2)]
    return dat


class Mended(unittest.TestCase):
    def test_scripts_pass_our_checkers(self):
        self.assertEqual(len({n for n, *_ in MENDED}), len(MENDED))
        for name, _, a in MENDED:
            self.assertEqual(a.count('```') % 2, 0, name)
            for kind, text in blocks(a):
                if kind == 'rms': self.assertEqual(check(text), [], name)
                if kind in ('xs', 'per'): self.assertTrue(names_exist(kind, text), name)
                if kind == 'per': self.assertNotRegex(text, r'\(defrule\s+[a-z]', name)

    def test_xs_with_the_real_checker(self):
        try: import AoE2ScenarioParser
        except ImportError: self.skipTest('needs AoE2ScenarioParser')
        tool = Path(AoE2ScenarioParser.__file__).parent / 'dependencies/xs-check/xs-check'
        with tempfile.TemporaryDirectory() as d:
            for name, _, a in MENDED:
                for i, (kind, text) in enumerate(blocks(a)):
                    if kind != 'xs': continue
                    f = Path(d) / f'{name}{i}.xs'; f.write_text(text)
                    out = subprocess.run([str(tool), str(f)], capture_output=True, text=True)
                    self.assertIn('No errors found', out.stdout + out.stderr, name + out.stdout + out.stderr)

    def test_python_really_runs(self):
        try: from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario
        except ImportError: self.skipTest('needs AoE2ScenarioParser')
        source = next((ROOT / 'projects/hold_the_forum').rglob('*.aoe2scenario')); here = os.getcwd()
        with tempfile.TemporaryDirectory() as d:
            os.chdir(d); self.addCleanup(os.chdir, here); os.mkdir('scenarios')
            for n in ('my', 'base', 'extra', 'scenarios/a'): shutil.copy(source, f'{n}.aoe2scenario')
            for name, _, a in MENDED:
                for kind, text in blocks(a):
                    if kind == 'python' and 'genieutils' not in text and 'mgz' not in text:
                        with contextlib.redirect_stdout(io.StringIO()): exec(compile(text, name, 'exec'), {})
            with contextlib.redirect_stdout(io.StringIO()):
                count = lambda f: AoE2DEScenario.from_file(f).trigger_manager.triggers
                before, merged, strong = count('my.aoe2scenario'), count('merged.aoe2scenario'), count('stronger.aoe2scenario')
                changed = {n: AoE2DEScenario.from_file(f'{n}.aoe2scenario') for n in ('my', 'with_units', 'painted', 'hill', 'texts', 'players', 'locked')}
            size = lambda n: len(changed[n].unit_manager.units[1])
            self.assertEqual(size('with_units'), size('my') + 6)
            self.assertEqual({u.unit_const for u in changed['with_units'].unit_manager.units[1][-6:]}, {38, 83})
            self.assertNotIn(0, {t.terrain_id for t in changed['painted'].map_manager.terrain})
            self.assertEqual(changed['hill'].map_manager.get_tile(22, 22).elevation, 3)
            self.assertIn('third hour', changed['texts'].message_manager.instructions)
            two = changed['players'].player_manager.players[2]
            self.assertEqual((two.food, two.stone, int(two.diplomacy[0])), (1000, 1000, 3))
            last = changed['locked'].trigger_manager.triggers[-1]
            self.assertEqual((last.conditions[0].condition_type, last.effects[0].effect_type), (5, 7))
            self.assertEqual(check(Path('made.rms').read_text()), [])
            self.assertEqual(len(merged), 2 * len(before)); self.assertEqual(strong[-1].name, 'Stronger militia')
            self.assertGreater(len(Path('units.csv').read_text().splitlines()), 10)
            os.chdir(here)

    def test_data_file_lessons(self):
        try: from genieutils.datfile import DatFile
        except ImportError: self.skipTest('needs genieutils-py')
        from unittest import mock
        def run(name):
            dat = stand_in(); text = next(t for k, t in blocks(next(a for n, _, a in MENDED if n == name)) if k == 'python')
            with mock.patch.object(DatFile, 'parse', lambda path: dat), mock.patch.object(DatFile, 'save', lambda self, path: None), contextlib.redirect_stdout(io.StringIO()):
                exec(compile(text, name, 'exec'), {})
            for c in dat.civs:
                for u in c.units:
                    if u is not None: u.to_bytes(__import__('genieutils.versions').versions.Version.VER_88)      # can still be written
            return dat
        run('dat_open')
        for c in run('dat_stats').civs:
            k = c.units[38]; self.assertEqual((k.hit_points, k.type_50.armours[0].amount, k.type_50.armours[1].amount, k.creatable.train_locations[0].train_time), (120, 3, 2, 25))
        self.assertEqual(run('dat_bonus').civs[1].units[74].type_50.attacks[-1].class_, 8)
        self.assertEqual(run('dat_blast').civs[1].units[280].type_50.blast_width, 1.5)
        c = run('dat_costs').civs[1]; pay = lambda u: [(x.type, x.amount) for x in u.creatable.resource_costs]
        self.assertEqual((pay(c.units[38])[:2], pay(c.units[74])[0]), ([(0, 0), (3, 80)], (3, 60)))
        dat = run('dat_clone'); self.assertEqual((len(dat.unit_headers), {len(c.units) for c in dat.civs}), (601, {601}))
        self.assertEqual((dat.civs[1].units[600].id, dat.civs[1].units[600].hit_points, dat.civs[1].units[38].hit_points), (600, 120, 100))

    @unittest.skipUnless(os.environ.get('ADEX'), 'set ADEX to adex.py')
    def test_adex_joins_only_the_hash_form(self):
        with tempfile.TemporaryDirectory() as d:
            for line, joined in (('#include "helpers.xs"', True), ('include "helpers.xs";', False)):
                for sub in ('xs', 'my_includes', 'more_includes'): (Path(d) / sub).mkdir(exist_ok=True)
                (Path(d) / 'xs/main.xs').write_text(line + '\nvoid main() {}\n'); (Path(d) / 'my_includes/helpers.xs').write_text('const int A = 1;\n')
                command = next(a for n, _, a in MENDED if n == 'adex_join').split('```bash\n')[1].split('\n')[1].split()
                subprocess.run([sys.executable, '-I', os.path.abspath(os.environ['ADEX'])] + command[2:], cwd=d, check=True, capture_output=True)
                self.assertEqual('const int A' in (Path(d) / 'xs/output.xs').read_text(), joined)

    @unittest.skipUnless(os.environ.get('REPLAY'), 'set REPLAY to a recorded game')
    def test_replay_lessons(self):
        source, here = Path(os.environ['REPLAY']).resolve(), os.getcwd()
        with tempfile.TemporaryDirectory() as d:
            os.chdir(d); shutil.copy(source, 'game.aoe2record'); out = io.StringIO()
            try:
                for name in ('replay_summary', 'replay_chat'):
                    with contextlib.redirect_stdout(out): exec(compile(blocks(next(a for n, _, a in MENDED if n == name))[0][1], name, 'exec'), {})
                chat = Path('chat.txt').read_text(encoding='utf-8')
            finally: os.chdir(here)
        self.assertRegex(out.getvalue(), r'Length: \d+:\d\d\nMap: \w+'); self.assertRegex(chat, r'^\d+:\d\d P\d: ')

    def test_numbers_in_the_trigger_table(self):
        try:
            from AoE2ScenarioParser.datasets.conditions import ConditionId
            from AoE2ScenarioParser.datasets.effects import EffectId
        except ImportError: self.skipTest('needs AoE2ScenarioParser')
        a = next(a for n, _, a in MENDED if n == 'trigger_numbers')
        for c, cn, e, en in re.findall(r'\| ([A-Z_]+) \| (\d+) \| ([A-Z_]+) \| (\d+) \|', a): self.assertEqual((int(ConditionId[c]), int(EffectId[e])), (int(cn), int(en)))

    @unittest.skipUnless((FOLDER / 'review_1.csv').exists(), 'review not built')
    def test_review_and_files_agree(self):
        review = [r for n in (1, 2) for r in csv.DictReader(open(FOLDER / f'review_{n}.csv', encoding='utf-8'))]
        names = {n for n, *_ in MENDED}
        self.assertEqual({r['replaced_by'] for r in review if r['verdict'] == 'mended'}, names)
        read = lambda f: [tuple(c['parts'][0]['text'] for c in json.loads(l)['contents']) for l in (FOLDER / f).read_text(encoding='utf-8').splitlines()]
        keep, repair, retired = read('keep.jsonl'), read('repair.jsonl'), read('retired.jsonl')
        start = lambda l: tuple(json.loads(l)['contents'][i]['parts'][0]['text'][:n].replace('\n', ' ') for i, n in ((0, 100), (-1, 60)))
        where = {f: [start(l) for l in (FOLDER / f'{f}.jsonl').read_text(encoding='utf-8').splitlines()] for f in ('keep', 'unchecked', 'retired')}
        for r in review:
            if r['was'] == 'unchecked':
                self.assertNotIn((r['question'], r['answer']), where['unchecked'])
                self.assertEqual(where['keep' if r['verdict'] == 'keep' else 'retired'].count((r['question'], r['answer'])), 1)
        self.assertEqual(len(retired), sum(r['verdict'] != 'keep' for r in review))
        for lesson in retired: self.assertNotIn(lesson, keep + repair)      # question and answer: some questions occur twice
        self.assertEqual(len((ROOT / 'training/restored_v1.jsonl').read_text(encoding='utf-8').splitlines()), len(MENDED))


if __name__ == '__main__': unittest.main()
