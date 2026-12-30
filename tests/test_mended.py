"""Run with a Python that has AoE2ScenarioParser: python -m unittest tests/test_mended.py
Checks every script in the mended lessons, and really runs the Python ones on a scenario."""
import contextlib, csv, glob, io, json, os, re, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from check_rms import check
from exam import blocks, names_exist
from mended_lessons import MENDED
FOLDER = ROOT / 'training/old_sorted'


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
                    if kind == 'python':
                        with contextlib.redirect_stdout(io.StringIO()): exec(compile(text, name, 'exec'), {})
            with contextlib.redirect_stdout(io.StringIO()):
                count = lambda f: AoE2DEScenario.from_file(f).trigger_manager.triggers
                before, merged, strong = count('my.aoe2scenario'), count('merged.aoe2scenario'), count('stronger.aoe2scenario')
            self.assertEqual(len(merged), 2 * len(before)); self.assertEqual(strong[-1].name, 'Stronger militia')
            self.assertGreater(len(Path('units.csv').read_text().splitlines()), 10)
            os.chdir(here)

    def test_numbers_in_the_trigger_table(self):
        try:
            from AoE2ScenarioParser.datasets.conditions import ConditionId
            from AoE2ScenarioParser.datasets.effects import EffectId
        except ImportError: self.skipTest('needs AoE2ScenarioParser')
        a = next(a for n, _, a in MENDED if n == 'trigger_numbers')
        for c, cn, e, en in re.findall(r'\| ([A-Z_]+) \| (\d+) \| ([A-Z_]+) \| (\d+) \|', a): self.assertEqual((int(ConditionId[c]), int(EffectId[e])), (int(cn), int(en)))

    @unittest.skipUnless((FOLDER / 'review_1.csv').exists(), 'review not built')
    def test_review_and_files_agree(self):
        review = list(csv.DictReader(open(FOLDER / 'review_1.csv', encoding='utf-8')))
        names = {n for n, *_ in MENDED}
        self.assertEqual({r['replaced_by'] for r in review if r['verdict'] == 'mended'}, names)
        read = lambda f: [json.loads(l)['contents'][0]['parts'][0]['text'] for l in (FOLDER / f).read_text(encoding='utf-8').splitlines()]
        keep, repair, retired = read('keep.jsonl'), read('repair.jsonl'), read('retired.jsonl')
        self.assertEqual(len(retired), sum(r['verdict'] != 'keep' for r in review))
        for q in retired: self.assertNotIn(q, keep + repair)
        self.assertEqual(len((ROOT / 'training/restored_v1.jsonl').read_text(encoding='utf-8').splitlines()), len(MENDED))


if __name__ == '__main__': unittest.main()
