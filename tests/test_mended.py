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
# Lessons that need files of their own; test_file_lessons gives them small made-up ones
FOLDERS = {'more_objects', 'back_up_maps', 'number_the_frames', 'shared_numbers', 'constants_twice', 'sld_header', 'open_wem', 'compare_sounds', 'packed_files'}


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
            Path('score.xs').write_text('void main() {}\n')
            for n in ('my', 'base', 'extra', 'scenarios/a'): shutil.copy(source, f'{n}.aoe2scenario')
            for name, _, a in MENDED:
                for kind, text in blocks(a):
                    if kind == 'python' and 'genieutils' not in text and 'mgz' not in text and name not in FOLDERS:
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

    def test_file_lessons(self):
        import struct, wave, zlib
        lesson = lambda n: next(a for m, _, a in MENDED if m == n)
        out, here = io.StringIO(), os.getcwd()
        def run(name):
            out.seek(0); out.truncate()
            with contextlib.redirect_stdout(out): exec(compile(next(t for k, t in blocks(lesson(name)) if k == 'python'), name, 'exec'), {})
            return out.getvalue()
        with tempfile.TemporaryDirectory() as d:
            os.chdir(d); self.addCleanup(os.chdir, here)
            for f in ('maps', 'project/deep', 'frames', 'wem'): os.makedirs(f)
            Path('maps/a.rms').write_bytes(b'/* number_of_objects 10 \xe9 */\r\nnumber_of_objects 10\r\nnumber_of_objects  2\r\nnumber_of_objects rnd(3,5)')
            run('more_objects')
            self.assertEqual(Path('maps_new/a.rms').read_bytes(), b'/* number_of_objects 10 \xe9 */\r\nnumber_of_objects 12\r\nnumber_of_objects  2\r\nnumber_of_objects rnd(3,5)')
            Path('project/deep/b.rms').write_text('x'); self.assertIn('Could not copy: nothing', run('back_up_maps'))
            self.assertEqual(len(list(Path('.').glob('backup_*/deep/b.rms'))), 1)
            for f in ('walk2', 'walk10', 'odd name'): Path(f'frames/{f}.png').write_text(f)
            self.assertIn('Skipped: odd name.png', run('number_the_frames'))
            self.assertEqual(sorted(p.name for p in Path('frames_numbered').iterdir()), ['walk_002.png', 'walk_010.png'])
            for text, bad in (('50000,a,A\n50001,b,B\n', 0), ('50000,a,A\n50000,b,B\n', 1)):
                Path('ids.csv').write_text('id,name,owner\n' + text)
                with self.assertRaises(SystemExit) as end: run('shared_numbers')
                self.assertEqual(int(end.exception.code), bad)
            self.assertIn('id 50000 is used 2 times', out.getvalue())
            Path('my_map.rms').write_text('#const A 1\n/* #const A 9 */\n#const B 2\n#const A 3\n')
            self.assertEqual(run('constants_twice'), 'A: first 1, later 3\n2 constants read\n')
            Path('unit.sld').write_bytes(struct.pack('<4s4HI', b'SLDX', 4, 721, 0, 16, 0xFF000000) + struct.pack('<2H2h2BH', 200, 180, 100, 90, 0x17, 1, 0))
            self.assertEqual(run('sld_header'), 'Version 4 | frames 721\nFirst frame: 200 x 180 | anchor 100 90\nLayers: main picture, shadow, unknown, player colour mask\n')
            Path('empires2_x2_p1.dat').write_bytes(zlib.compress(b'VER 8.8\0' + bytes(92), wbits=-15))
            self.assertEqual(run('packed_files'), '100 bytes; version VER 8.8\n')
            if shutil.which('ffmpeg'):
                for f, rate, channels in (('from_the_game', 48000, 1), ('mine', 44100, 2)):
                    with wave.open(f'{f}.wav', 'wb') as w: w.setnchannels(channels); w.setsampwidth(2); w.setframerate(rate); w.writeframes(b'\x10\x20' * rate * channels)
                self.assertRegex(run('compare_sounds'), r'sample_rate 48000 \| mine: 44100 <- differs')
                for n, f in (('compare_sounds', 'mine_fixed'), ('equal_loudness', 'mine_even')):
                    command = next(t for k, t in blocks(lesson(n)) if k == 'bash').split()
                    subprocess.run(command, check=True, capture_output=True)
                    with wave.open(f'{f}.wav') as w: self.assertEqual((w.getframerate(), w.getsampwidth()), (48000, 2))
            Path('wem/one two.wem').write_text('x'); calls = []       # no .wem here: only the command itself is looked at
            from unittest import mock
            with mock.patch.object(subprocess, 'run', lambda c, **k: calls.append(c) or subprocess.CompletedProcess(c, 0, '', '')): run('open_wem')
            self.assertEqual(calls, [['vgmstream-cli', '-o', str(Path('wav/one two.wav')), str(Path('wem/one two.wem'))]])
            os.chdir(here)

    def test_damage_tables(self):
        units = json.load(open(ROOT / 'Reference/aoe2techtree-master/data/data.json'))['data']['units']
        table = lambda n, key: {x['Class']: x['Amount'] for x in units[n][key]}
        def damage(a, b): return sum(max(v - table(b, 'Armours')[k], 0) for k, v in table(a, 'Attacks').items() if k in table(b, 'Armours'))
        self.assertEqual([damage('359', n) for n in ('239', '38', '40', '553')], [65, 36, 24, 20])
        self.assertEqual([units[n]['HP'] for n in ('239', '38', '553')], [450, 100, 150])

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
            os.chdir(d); shutil.copy(source, 'game.aoe2record'); os.mkdir('games'); shutil.copy(source, 'games/good.aoe2record')
            Path('games/bad.aoe2record').write_bytes(source.read_bytes()[:3000]); out = io.StringIO()
            try:
                for name in ('replay_summary', 'replay_chat', 'replay_actions', 'replay_json', 'replay_whole'):
                    with contextlib.redirect_stdout(out): exec(compile(blocks(next(a for n, _, a in MENDED if n == name))[0][1], name, 'exec'), {})
                chat = Path('chat.txt').read_text(encoding='utf-8'); data = json.loads(Path('game.json').read_text(encoding='utf-8'))
            finally: os.chdir(here)
        self.assertRegex(out.getvalue(), r'Length: \d+:\d\d\nMap: \w+'); self.assertRegex(chat, r'^\d+:\d\d P\d: ')
        self.assertRegex(out.getvalue(), r'\nMOVE +\d+\n'); self.assertGreater(len(data['players']), 1)
        self.assertRegex(out.getvalue(), r'bad.aoe2record - could not be read: \w+\ngood.aoe2record - sound, length \d')

    def test_numbers_in_the_trigger_table(self):
        try:
            from AoE2ScenarioParser.datasets.conditions import ConditionId
            from AoE2ScenarioParser.datasets.effects import EffectId
        except ImportError: self.skipTest('needs AoE2ScenarioParser')
        a = next(a for n, _, a in MENDED if n == 'trigger_numbers')
        for c, cn, e, en in re.findall(r'\| ([A-Z_]+) \| (\d+) \| ([A-Z_]+) \| (\d+) \|', a): self.assertEqual((int(ConditionId[c]), int(EffectId[e])), (int(cn), int(en)))

    @unittest.skipUnless((FOLDER / 'review_1.csv').exists(), 'review not built')
    def test_review_and_files_agree(self):
        review = [dict(r, size=100 if n == 3 else 60) for n in (1, 2, 3) for r in csv.DictReader(open(FOLDER / f'review_{n}.csv', encoding='utf-8'))]
        names = {n for n, *_ in MENDED}
        self.assertEqual({r['replaced_by'] for r in review if r['verdict'] == 'mended'}, names)
        read = lambda f: [tuple(c['parts'][0]['text'] for c in json.loads(l)['contents']) for l in (FOLDER / f).read_text(encoding='utf-8').splitlines()]
        keep, repair, retired = read('keep.jsonl'), read('repair.jsonl'), read('retired.jsonl')
        start = lambda lesson, size: tuple(t[:n].replace('\n', ' ') for t, n in ((lesson[0], 100), (lesson[-1], size)))
        where = {(f, size): [start(l, size) for l in read(f'{f}.jsonl')] for f in ('keep', 'unchecked', 'retired') for size in (60, 100)}
        self.assertEqual(where['unchecked', 60], [])
        for r in review:
            if r['was'] == 'unchecked':
                self.assertNotIn((r['question'], r['answer']), where['unchecked', r['size']])
                self.assertEqual(where['keep' if r['verdict'] == 'keep' else 'retired', r['size']].count((r['question'], r['answer'])), 1)
        self.assertEqual(len(retired), sum(r['verdict'] != 'keep' for r in review))
        for lesson in retired: self.assertNotIn(lesson, keep + repair)      # question and answer: some questions occur twice
        self.assertEqual(len((ROOT / 'training/restored_v1.jsonl').read_text(encoding='utf-8').splitlines()), len(MENDED))


if __name__ == '__main__': unittest.main()
