"""Septimus's notebook: its boxes, its lessons, its exams, and the box of marks rehearsed with pretended answers.    python3 tests/test_seventh.py"""
import contextlib, io, json, re, shutil, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import class_notes, helpers, library, make_notebook, make_seventh_notebook as seventh, new_exams, whole_exam, workshop_exam


class Seventh(unittest.TestCase):
    def test_the_notebook(self):
        self.assertEqual(json.loads((ROOT / 'colab/seventh_run.ipynb').read_text(encoding='utf-8')), make_notebook.notebook(seventh.CELLS)); every = ''.join(t for _, t in seventh.CELLS)
        for kind, text in seventh.CELLS:
            if kind == 'code' and '%%capture' not in text: compile(text.replace('!git', 'pass #'), 'cell', 'exec')
        self.assertFalse(re.search(r'sixth|sext[ue]|fifth_run', every, re.I)); self.assertLessEqual(set(seventh.AT_MOST), {f.stem for f in (ROOT / 'training').glob('*.jsonl')}); self.assertIn('TIMES = 1 ', every)

    def test_no_question_of_an_exam_is_a_lesson(self):
        asked = {re.sub(r'\W+', '', t['question']).lower() for t in new_exams.tasks()} | {re.sub(r'\W+', '', q['question']).lower() for q in helpers.questions()}
        for f in (ROOT / 'training').glob('*.jsonl'):
            for l in f.read_text(encoding='utf-8').splitlines():
                for c in json.loads(l)['contents']: self.assertNotIn(re.sub(r'\W+', '', c['parts'][0]['text']).lower(), asked, f.name)

    def test_maps_of_others_are_never_signed(self):
        """What the notebook adds to the lessons on real maps"""
        L, _ = helpers.choose_lessons(lambda t: 1, 2); real = [x for x in L if x['file'] in ('variants_v1', 'wounds_v1', 'great_v1', 'pieces_v1')]; self.assertGreater(len(real), 1900); before = sum(json.dumps(x['conversations']).count(library.SEAL) for x in real)
        kept, aside = class_notes.only_whole_maps(real); self.assertEqual(len(kept), len(real)); self.assertEqual(sum(json.dumps(x['conversations']).count(library.SEAL) for x in kept), before)

    def test_box_of_marks(self):
        box = seventh.CELLS[7][1]; self.assertIn('two crowns', box); box = box[:box.index('\nput_in(HIM, STRENGTH)')]
        with tempfile.TemporaryDirectory() as d:
            P = Path(d) / 'seventh_run'; P.mkdir(); (Path(d) / 'third_run').mkdir(); keep = workshop_exam.PAPERS; workshop_exam.PAPERS = ['workshop_2', 'workshop_3']
            write = lambda f, rows: f.write_text('\n'.join(json.dumps({'id': i, 'answer': a, 'stopped': False, 'faults': [], 'mended': 0}) for i, a in rows) + '\n', encoding='utf-8')
            try:
                for who in ('untrained', 'half', 'full'):
                    good = who == 'full'; write(P / f'workshop_{who}.jsonl', [(t['id'], f"```rms\n{t['model_answer']}\n```" if good and 'model_answer' in t else 'no') for t in workshop_exam.tasks()]); whole = json.loads((ROOT / 'training/whole_v1.jsonl').read_text(encoding='utf-8').splitlines()[0])['contents'][-1]['parts'][0]['text']
                    write(P / f'whole_{who}.jsonl', [(t['id'], whole if good else 'no') for t in whole_exam.tasks()]); write(P / f'new_{who}.jsonl', [(t['id'], t.get('model_answer', 'no') if good else 'no') for t in new_exams.tasks()])
                    if who != 'untrained': write(P / f'exam_{who}.jsonl', [(q['id'], 'no') for q in helpers.questions()])
                shutil.copy(P / 'exam_half.jsonl', Path(d) / 'third_run/after.jsonl'); room = {'PLACE': P, 'json': json, 'helpers': helpers, 'workshop_exam': workshop_exam, 'whole_exam': whole_exam, 'new_exams': new_exams, 'BEAT': 67, 'lessons_table': 'x', 'Path': Path}
                with contextlib.redirect_stdout(io.StringIO()): exec(compile(box, 'box 7', 'exec'), room)
            finally: workshop_exam.PAPERS = keep
            self.assertEqual((room['WHICH'], room['builder'], room['talker']), ('full', True, False)); said = (P / 'report.md').read_text(encoding='utf-8'); self.assertIn('Ave, Septime', said); self.assertIn('| Giant maps, by chapters |', said); self.assertIn('36 of 36', said)


if __name__ == '__main__': unittest.main()
