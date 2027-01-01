"""Septimus on Kaggle: the boxes, and his sittings rehearsed with a pretended trainer: cut short, its input forgotten, gone on, examined, marked.    python3 tests/test_kaggle.py"""
import contextlib, io, json, os, sys, tempfile, textwrap, time, types, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import helpers, make_kaggle_notebook as kaggle, make_seventh_notebook as seventh, new_exams, whole_exam, workshop_exam
BOX = [t for _, t in kaggle.CELLS]


class Kaggle(unittest.TestCase):
    def test_the_notebook(self):
        self.assertEqual(json.loads((ROOT / 'colab/seventh_run_kaggle.ipynb').read_text(encoding='utf-8')), kaggle.notebook()); every = '\n'.join(BOX)
        for kind, t in kaggle.CELLS:
            if kind == 'code' and '%%capture' not in t: compile(t.replace('!git', 'pass #'), 'box', 'exec')
        for w in ('google.colab', 'your Drive', '/content/'): self.assertNotIn(w, every)
        self.assertEqual(BOX[3], seventh.CELLS[3][1]); self.assertEqual(BOX[4], seventh.CELLS[4][1]); self.assertIn(json.dumps(seventh.AT_MOST), BOX[2])          # the same lessons, chosen in the same way
        marks = textwrap.dedent(BOX[7].split('\nelse:\n', 1)[1]); self.assertEqual(marks, seventh.CELLS[7][1].split('\n', 1)[1][:len(marks)])

    def sitting(self, d, number, hours, per_step=0, earlier=None, slow=0):
        """One whole run of boxes 2, 5, 6, 7 and 8 on a fresh machine: (what was said, the room)"""
        work = Path(d) / f'work{number}'; work.mkdir(); now = [0.0]; outside = dict(sys.modules); said = io.StringIO()
        real = time.time; time.time = lambda: now[0]
        torch = types.ModuleType('torch'); torch.cuda = types.SimpleNamespace(is_available=lambda: True, get_device_name=lambda i: 'T4'); torch.OutOfMemoryError = MemoryError
        change = lambda t: t.replace('/kaggle/working', str(work)).replace('/kaggle/input', str(earlier or work / 'none')).replace('!git', 'pass #').replace('/tmp/Vitruvius', str(ROOT)).replace('/tmp/for_drive', str(work / 'for_drive'))
        trf = types.ModuleType('transformers'); trf.TrainerCallback = object; sys.modules.update(torch=torch, transformers=trf)
        class Trainer:
            train_dataset = {'input_ids': [[1, 2, 9, 3]] * 3}
            def __init__(t, folder): t.folder = Path(folder); t.state = types.SimpleNamespace(global_step=0, max_steps=427, log_history=[{'loss': 1.0}]); t.calls = []
            def add_callback(t, c): t.calls.append(c)
            def train(t, resume_from_checkpoint=None):
                t.state.global_step = int(resume_from_checkpoint.split('-')[-1]) if resume_from_checkpoint else 0; control = types.SimpleNamespace(should_save=False, should_training_stop=False)
                while t.state.global_step < 427 and not control.should_training_stop:
                    t.state.global_step += 1; now[0] += per_step
                    for c in t.calls: c.on_step_end(None, t.state, control)
                    if control.should_save or t.state.global_step % 25 == 0: p = t.folder / f'checkpoint-{t.state.global_step}'; p.mkdir(parents=True, exist_ok=True); (p / 'trainer_state.json').write_text('{}')
        def save(folder): Path(folder).mkdir(exist_ok=True); (Path(folder) / 'adapter_config.json').write_text('{}'); (Path(folder) / 'adapter_model.safetensors').write_text('x')
        room = {'model': types.SimpleNamespace(save_pretrained=save), 'tokenizer': types.SimpleNamespace(save_pretrained=lambda f: None, convert_tokens_to_ids=lambda t: 9), 'kept': [{'tokens': 4}] * 3, 'LONGEST': 8192, 'FastLanguageModel': types.SimpleNamespace(for_training=lambda m: 0, for_inference=lambda m: 0), 'make_trainer': lambda k, l, **s: Trainer(s['output_dir']), 'lessons_table': 'x'}
        papers = workshop_exam.PAPERS
        try:
            with contextlib.redirect_stdout(said):
                exec(change(BOX[2].replace(kaggle.GUARD, '')).replace('util.find_spec(', '(lambda name: True)(').replace('SITTING = 1 ', f'SITTING = {number} ').replace('HOURS = 8.5', f'HOURS = {hours}'), room); (room['PLACE'] / 'longest.json').write_text('8192')
                for name in ('safetensors', 'peft'): sys.modules[name] = types.ModuleType(name)
                st = sys.modules['safetensors.torch'] = types.ModuleType('safetensors.torch'); st.load_file = lambda f: {}; st.save_file = lambda d, f, **k: Path(f).write_text('x'); sys.modules['peft'].set_peft_model_state_dict = lambda m, l: types.SimpleNamespace(unexpected_keys=[])
                exec(change(BOX[5]), room)
                six = change(BOX[6]); a, b = six.index('    import torch'), six.index('    from peft import'); six = six[:a] + '    put_in = lambda *a: None\n    def ask(*a, **k): return "no"\n    import json\n' + six[b:]          # a pretended voice; all else is the box itself
                a, b = six.index('    if not (PLACE.parent'), six.index('    FastLanguageModel.for_inf'); six = six[:a] + six[b:]
                def tick(*a, **k): now[0] += slow; return {'answer': 'no', 'faults': [], 'mended': 0}
                room['library'] = types.SimpleNamespace(reply=tick, once=lambda x: tick() and x, SYSTEM='', with_notes=lambda q, n: q, look_up=lambda q: '')
                exec(six, room)
                seven = BOX[7]; exec(change(seven), {**room, 'library': helpers}) if not room['EXAMINED'] else exec(change(seven).replace('max(v for n, v in m.items() if not n.startswith("Septimus"))', 'max([v for n, v in m.items() if not n.startswith("Septimus")] or [0])'), room)
                exec(change(BOX[8]), room)
        finally:
            workshop_exam.PAPERS = papers; time.time = real
            for k in ('torch', 'transformers', 'safetensors', 'safetensors.torch', 'peft'): sys.modules.pop(k, None)
            sys.modules.update({k: v for k, v in outside.items() if k not in sys.modules})
        return said.getvalue(), room

    def test_guard(self):
        """Good tools pass; crashing ones are told and stop him, after xformers was taken out; the diary is written"""
        import re, subprocess
        from unittest import mock
        self.assertIn(kaggle.GUARD, BOX[2]); self.assertLess(BOX[2].index(kaggle.GUARD), BOX[2].index('import torch\n')); real = subprocess.run
        for trial, good in (("print('ONE STEP DONE')", True), ('import os; os.abort()', False)):
            with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ), mock.patch('shutil.which', return_value='x'), mock.patch('faulthandler.enable'), contextlib.redirect_stdout(io.StringIO()) as said:
                calls = []
                def run(c, **k): calls.append(c); return real(c, **k) if '-c' in c else types.SimpleNamespace(returncode=0, stdout='900 MiB\n')
                code = re.sub(r'(?s)TRIAL = """.*?"""', lambda m: f'TRIAL = {trial!r}', kaggle.GUARD).replace('/kaggle/working', d)
                with mock.patch('subprocess.run', run):
                    if good:
                        room = {'sys': sys, 'time': time, 'os': os}; exec(code, room); time.sleep(.5); self.assertRegex((Path(d) / 'DIARY.txt').read_text(), r'memory [\d.]+ of [\d.]+ GB, card 900 MiB\n'); room['DIARY'].flush()
                    else: self.assertRaises(SystemExit, exec, code, {'sys': sys, 'time': time, 'os': os}); self.assertIn('uninstall', sum(calls, [])); self.assertEqual(said.getvalue().count('The trial failed'), 3); compile(re.search(r'(?s)TRIAL = """(.*?)"""', kaggle.GUARD)[1], 'trial', 'exec')

    def test_magic_lines_stand_first(self):
        """Colab forgives a title above %%capture. Kaggle does not: the whole box would fail."""
        cells = ["".join(c["source"]) for c in json.loads((ROOT / "colab/seventh_run_kaggle.ipynb").read_text(encoding="utf-8"))["cells"] if c["cell_type"] == "code"]
        for c in cells: self.assertFalse([l for l in c.split("\n")[1:] if l.startswith("%%")])
        self.assertTrue(cells[0].startswith("%%capture\n")); self.assertIn('find_spec("unsloth")', cells[1])

    def test_sittings(self):
        with tempfile.TemporaryDirectory() as d:
            said, one = self.sitting(d, 1, 8.5, per_step=120); self.assertFalse(one['TRAINED']); self.assertIn('no exams yet', said); step = one['how_far'](one['PLACE'])[1]; self.assertEqual(step, 256); self.assertIn(f'step {step}', (Path(d) / 'work1/HOW_FAR.md').read_text()); self.assertIn('SITTING = 2', said)
            with self.assertRaises(SystemExit): self.sitting(d, 2, 8.5)          # the input was forgotten: he stops before he wastes the hours
            said, three = self.sitting(d, 3, 8.5, per_step=120, earlier=Path(d) / 'work1', slow=90); self.assertIn(f'step {step} of his training', said); self.assertTrue(three['TRAINED']); self.assertFalse(three['EXAMINED']); self.assertIn('no marks yet', said); n = three['how_far'](three['PLACE'])[2]; self.assertGreater(n, 50); self.assertIn('exam answers', (Path(d) / 'work3/HOW_FAR.md').read_text())
            box = Path(d) / 'input'; box.mkdir(); (box / 'old').symlink_to(Path(d) / 'work1'); import shutil; (box / 'old').unlink(); shutil.copytree(Path(d) / 'work1', box / 'old'); shutil.copytree(Path(d) / 'work3', box / 'new')          # both versions are attached: the one that is further counts
            said, four = self.sitting(d, 4, 8.5, earlier=box); self.assertIn('trained to the end', said); self.assertIn(f'{n} answers', said); self.assertTrue(four['EXAMINED']); self.assertIn('All is done', (Path(d) / 'work4/HOW_FAR.md').read_text()); self.assertTrue((Path(d) / 'work4/septimus.zip').exists()); self.assertIn('Septimus', (Path(d) / 'work4/report.md').read_text())


if __name__ == '__main__': unittest.main()
