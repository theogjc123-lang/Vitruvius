"""The lessons for the third run, and how the library's notes are laid beside them."""
import json, re, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import class_notes, exam, fog_lessons, helpers, library, make_notebook, make_third_notebook


def talks(name):
    return [[t['parts'][0]['text'] for t in json.loads(l)['contents']] for l in (ROOT / f'training/{name}.jsonl').read_text(encoding='utf-8').splitlines()]


class ThirdRun(unittest.TestCase):
    def test_mending_lessons(self):
        """The first answer has a fault, the message is the checker's own, and the last answer has none."""
        for q, draft, message, answer in talks('mending_v1') + talks('mending_v2'):
            found = library.faults(draft, q)
            self.assertTrue(found, q); self.assertEqual(message, library.sent_back(found)); self.assertEqual(library.faults(answer, q), [], q)

    def test_scripts_mended_for_him(self):
        n = 0
        for t in talks('library_v1'):
            if len(t) == 2 and '```' in t[0]:
                n += 1; self.assertTrue(library.faults(t[0], asked=True), t[0]); self.assertEqual(library.faults(t[1], t[0]), [], t[1])
        self.assertGreater(n, 80)

    def test_no_exam_question(self):
        flat = lambda s: re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()
        asked = {flat(q['question']) for q in helpers.questions('ABCDEF')}
        for f in ('library_v1', 'mending_v1', 'fog_v1', 'sense_v1', 'sense_v2', 'mending_v2', 'plan_v1', 'part_v1', 'mending_v3', 'giant_v1', 'part_v2', 'mending_v4', 'giant_v2', 'part_v3', 'doctor_v1', 'whole_v1'):
            for t in talks(f): self.assertNotIn(flat(t[0]), asked)

    def test_the_book_agrees_with_the_game_data(self): self.assertEqual(fog_lessons.check(), [])

    def test_only_the_last_answer_is_learned(self):
        self.assertEqual(class_notes.only_the_last([-100, 1, 2, -100, -100, 3, 4]), [-100] * 5 + [3, 4])
        self.assertEqual(class_notes.only_the_last([-100, 3, 4, -100]), [-100, 3, 4, -100])
        self.assertEqual(class_notes.only_the_last([-100, -100]), [-100, -100])

    def test_notes_beside_a_lesson(self):
        everything, _ = helpers.choose_lessons(lambda talk: 1, 10)
        some = [x for x in everything if x['file'] in ('mending_v1', 'restored_v1', 'talk_v1', 'vitruvius_v1')][::25]
        laid = 0
        for x in some:
            done = class_notes.lay_out(x)
            if not done: continue
            a, b = x['conversations'], done['conversations']
            self.assertEqual(len(a), len(b)); self.assertEqual(a[-1], b[-1])                    # the answers are never touched
            changed = [i for i in range(len(a)) if a[i] != b[i]]; laid += bool(changed)
            self.assertLessEqual(changed, [1 if x['file'] == 'mending_v1' else len(a) - 2])
            self.assertNotIn(f"Asked: {a[1]['content']}\nAnswered: {a[-1]['content']}", b[1]['content'])      # his own answer does not lie before him
            for i in changed: self.assertTrue(b[i]['content'].endswith(a[i]['content']))
        self.assertGreater(laid, 20)

    def test_notebook(self):
        self.assertEqual(json.loads((ROOT / 'colab/third_run.ipynb').read_text(encoding='utf-8')), make_notebook.notebook(make_third_notebook.CELLS))
        for kind, text in make_third_notebook.CELLS:
            if kind == 'code' and '%%capture' not in text: compile(text.replace('!git', 'pass #'), 'cell', 'exec')

    def test_publish_notebook(self):
        import make_publish_notebook as maker
        self.assertEqual(json.loads((ROOT / 'colab/publish.ipynb').read_text(encoding='utf-8')), maker.notebook())
        for kind, text in maker.CELLS:
            if kind == 'code': compile(text, 'cell', 'exec')


if __name__ == '__main__': unittest.main()
