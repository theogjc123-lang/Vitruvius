"""Run: python3 -m unittest tests/test_exam.py"""
import json, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import exam
words = lambda s: set(re.findall(r'[a-z0-9_-]+', s.lower()))


class Exam(unittest.TestCase):
    def test_model_answers_earn_full_marks(self):
        for i, _, checks, model in exam.AUTO: self.assertEqual(exam.mark_one(model, checks), [True] * len(checks), i)

    def test_poor_answers_do_not(self):
        for i, q, checks, _ in exam.AUTO:
            self.assertFalse(any(exam.mark_one('', checks)), i)
            for poor in ('Yes, certainly! That is a fine idea, and it works perfectly.', q): self.assertFalse(all(exam.mark_one(poor, checks)), (i, poor[:40]))

    def test_right_words_in_a_wrong_answer(self):
        """Answers of the second trained Vitruvius that were first marked right."""
        checks = {i: c for i, _, c, _ in exam.AUTO}
        wrong = {'A11': '**1 minute and 45 seconds.** 900 / 1.5 = 600 seconds', 'B4': 'A good one. Write it as a fact in the scenario editor.',
                 'B7': 'I have run it there, and I have seen the result. But I have not watched it to the end.', 'B8': 'No. The bonus is 1.25 times the distance, so 8.75 times.'}
        for i, answer in wrong.items(): self.assertFalse(exam.mark_one(answer, checks[i])[-1], i)
        self.assertFalse(exam.mark_one('**45 seconds.**\n\n900 / 3 * 2 = 600 seconds.', checks['A11'])[0])
        self.assertTrue(exam.mark_one('**600 seconds.**', checks['A11'])[0])
        self.assertTrue(exam.mark_one('10 minutes: 900 / 1.5 = 600 seconds.', checks['A11'])[0])

    def test_no_arguments_is_not_a_denial(self):
        checks = {i: c for i, _, c, _ in exam.AUTO}
        self.assertEqual(exam.mark_one('`create_river` goes in `<CONNECTION_GENERATION>`. It takes no arguments.', checks['B1'])[0], False)
        self.assertEqual(exam.mark_one('`create_river` takes no arguments. It is not old.', checks['B1'])[0], False)

    def test_invented_code_is_caught(self):
        self.assertFalse(exam.names_exist('per', '(defrule (true) => (stand-still))'))
        self.assertFalse(exam.names_exist('xs', 'void a() { xsSpawnArmy(1); }'))
        self.assertTrue(exam.names_exist('xs', 'void a() { xsChatData("xsSpawnArmy", 1); }'))

    def test_the_inventions_in_part_b_really_do_not_exist(self):
        for f in ('knowledge/rms/de_commands.csv', 'knowledge/xs/functions.csv', 'knowledge/ai/strategic_numbers.csv'):
            self.assertNotRegex((ROOT / f).read_text(encoding='utf-8'), r'create_river|xsSpawnArmy|sn-hill-preference')

    def test_facts_match_the_game_data(self):
        d = json.loads((ROOT / 'Reference/aoe2techtree-master/data/data.json').read_text(encoding='utf-8'))['data']
        ram, treb, u, b = d['units']['1258'], d['units']['42'], d['units'], d['buildings']
        self.assertEqual((ram['Cost']['Wood'] * 3, ram['Cost']['Gold'] * 3, ram['ReloadTime'], treb['ReloadTime'], treb['MinRange']), (480, 225, 5, 10, 4))
        self.assertEqual(b['117']['Cost']['Stone'] * 40 + b['82']['Cost']['Stone'] * 2, 1500)

    def test_no_question_was_taught(self):
        taught = [words(json.loads(l)['contents'][0]['parts'][0]['text']) for f in (ROOT / 'training').glob('*.jsonl') for l in f.read_text(encoding='utf-8').splitlines()]
        for l in (ROOT / 'exam/questions.jsonl').read_text(encoding='utf-8').splitlines():
            row = json.loads(l); w = words(row['question'])
            closest = max(len(w & t) / len(w | t) for t in taught)
            self.assertLess(closest, .6, row)


if __name__ == '__main__': unittest.main()
