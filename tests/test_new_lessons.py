"""Run: python3 -m unittest tests.test_new_lessons"""
import json, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import cost_lessons as costs, denial_lessons as denials, exam, talk_lessons as talk

read = lambda name: [[t['parts'][0]['text'] for t in json.loads(l)['contents']] for l in (ROOT / f'training/{name}.jsonl').read_text(encoding='utf-8').splitlines()]


class NewLessons(unittest.TestCase):
    def test_files_are_up_to_date(self):
        self.assertEqual(read('talk_v1'), talk.TALKS)
        self.assertEqual(len(read('denials_v1')), len(denials.build()))      # build() also stops if an invented name is real

    def test_talk_hands_over_no_scripts(self):
        for t in talk.TALKS: self.assertNotIn('```', ''.join(t)); self.assertNotIn('create_', ''.join(t))

    def test_prices_agree_with_a_second_reading(self):
        data = json.loads((ROOT / 'Reference/aoe2techtree-master/data/data.json').read_text(encoding='utf-8'))['data']
        for name, number, kind in (('Knight', '38', 'units'), ('Battering Ram', '1258', 'units'), ('Castle', '82', 'buildings')):
            real = {k: v for k, v in data[kind][number]['Cost'].items() if v}
            self.assertEqual({**costs.UNITS, **costs.BUILDINGS}[name]['cost'], real)
        self.assertEqual(costs.money(costs.times(3, {'Food': 500, 'Gold': 5})), '1,500 food and 15 gold')

    def test_sums_add_up(self):
        for q, a in costs.shopping():
            total, lines = a.split('\n\n')
            for k in ('food', 'wood', 'gold', 'stone'):
                num = lambda s: sum(int(x.replace(',', '')) for x in re.findall(rf'([\d,]+) {k}', s))
                self.assertEqual(num(total), sum(num(l.split(' = ')[1]) for l in lines.splitlines()), q)

    def test_answers_of_the_exam_are_not_given_away(self):
        """No new lesson may name a thing that the exam invented, or ask one of its sums."""
        text = '\n'.join('\n'.join(t) for f in ('talk_v1', 'denials_v1', 'costs_v1') for t in read(f))
        for name in ('create_river', 'xsSpawnArmy', 'sn-hill-preference', 'can-construct', '(construct ', 'olives.inc'): self.assertNotIn(name, text)
        for sum_ in ('3 Battering Rams', '40 pieces of Stone Wall', '25 75` land'): self.assertNotIn(sum_, text)

    def test_spoken_code_exists(self):
        for q, a in denials.SAYINGS:
            for kind, code in exam.blocks(a): self.assertTrue(exam.names_exist(kind, code), code)


if __name__ == '__main__':
    unittest.main()
