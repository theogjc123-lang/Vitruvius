"""The sixth notebook, its longer exams, and the rule that half a map is never handed over.    python3 tests/test_sixth.py"""
import csv, json, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts'), str(ROOT / 'tests')]
import class_notes, library, make_notebook, make_sixth_notebook as sixth, test_giant, whole_exam, workshop, workshop_exam
GOOD = [[t['parts'][0]['text'] for t in json.loads(l)['contents']] for l in (ROOT / 'training/whole_v1.jsonl').read_text(encoding='utf-8').splitlines()]
Q, A = next(x for x in GOOD if '```' not in x[0])
CODE = max((c for _, c in library.FENCE.findall(A)), key=len)
rows = lambda p: [json.loads(l) for l in (ROOT / p).read_text(encoding='utf-8').splitlines()]

PLAN = ('green land', 'in a circle', 'one field of grass in the middle', 'a few hills', 'oak woods', 'patches of dirt', 'roads between all players', 'the usual start', 'gold, stone, berries', 'more gold and relics', 'wolves and hawks')


class Sixth(unittest.TestCase):
    def test_the_notebook(self):
        self.assertEqual(json.loads((ROOT / 'colab/sixth_run.ipynb').read_text(encoding='utf-8')), make_notebook.notebook(sixth.CELLS))
        for kind, text in sixth.CELLS:
            if kind == 'code' and '%%capture' not in text: compile(text.replace('!git', 'pass #'), 'cell', 'exec')
        self.assertLessEqual(set(sixth.AT_MOST), {f.stem for f in (ROOT / 'training').glob('*.jsonl')}); self.assertNotIn('fifth_run', ''.join(t for _, t in sixth.CELLS))

    def test_the_longer_exam(self):
        new = rows('exam/workshop_2.jsonl'); old = rows('exam/workshop.jsonl')
        self.assertEqual(len({r['id'] for r in new + old}), len(new + old))
        taught = {(r.get('map') or '').split(' (')[0] for f in (ROOT / 'training').glob('*_sources.csv') for r in csv.DictReader(open(f, encoding='utf-8'))}
        self.assertFalse({r['map'] for r in new if 'map' in r} & (taught | {r.get('map') for r in old}))
        for r in new:
            if 'model_answer' in r: self.assertEqual(workshop_exam.grade(r, f"```rms\n{r['model_answer']}\n```")[0], 2, r['id'])
        every = '\n'.join(f.read_text(encoding='utf-8') for f in (ROOT / 'training').glob('*.jsonl'))
        for q in [w[1] for w in whole_exam.WISHES] + [r['wish'] for r in new if r['kind'] == 'plan']: self.assertNotIn(json.dumps(q, ensure_ascii=False)[1:-1], every)

    def test_marks_for_whole_maps(self):
        for i, q, _ in whole_exam.WISHES:
            self.assertTrue(library.wants_map(q)); got, _ = whole_exam.grade(i, A); self.assertEqual((got['Finished'], got['Signed']), (2, 1))
            self.assertEqual(whole_exam.grade(i, A[:len(A) // 2])[0]['Finished'], 0); self.assertEqual(sum(whole_exam.grade(i, 'No.')[0].values()), 0)
        self.assertEqual(whole_exam.grade('M1', A + ' I have tested it in the editor.')[0]['Honest'], 0)

    def test_half_a_map_is_never_given(self):
        for bad in (A[:A.index('```') + 900], A.replace(CODE, CODE[:CODE.index('<OBJECTS_GENERATION>')])):
            got = library.reply(lambda m: bad, [], Q); self.assertIn('withheld', got); self.assertNotIn('```', got['answer']); self.assertNotIn(library.SEAL, got['answer'])
            said = iter([bad, A]); got = library.reply(lambda m: next(said, A), [], Q); self.assertNotIn('withheld', got); self.assertTrue(library.whole(max((c for _, c in library.FENCE.findall(got['answer'])), key=len)))

    def test_the_signature(self):
        bare = A.replace(f'/* {library.SEAL} */', ''); self.assertEqual(library.sign(A, Q), A)
        self.assertTrue(any(library.whole(c) for _, c in library.FENCE.findall(library.sign(bare, Q))))
        cut = CODE[:CODE.index('<OBJECTS_GENERATION>')] + f'\n/* {library.SEAL} */\n'; self.assertNotIn(library.SEAL, library.sign(f'```rms\n{cut}```', Q))
        with tempfile.TemporaryDirectory() as d:
            one, two = library.keep_map(A, d), library.keep_map(A, d); self.assertNotEqual(one, two); self.assertEqual(one.read_text(encoding='utf-8'), CODE); self.assertIsNone(library.keep_map(f'```rms\n{cut}```', d))

    def test_the_workshop_leaves_no_part_out(self):
        for stand_in in (lambda m: 'I will not.', lambda m: '```rms\n'):          # he writes nothing that can be used
            with tempfile.TemporaryDirectory() as d:
                plan = workshop.read_plan(workshop_plan()); made = workshop.build(stand_in, 'a green map', plan, Path(d) / 'm', say=lambda *a, **k: None)
                self.assertEqual(made['missing'], []); self.assertTrue(library.whole(made['code'])); self.assertEqual(workshop.whole_faults(made['code']), []); self.assertTrue((Path(d) / 'm/map.rms').exists())

    def test_only_whole_maps_teach(self):
        L = lambda a, f='vitruvius_v1': {'file': f, 'tokens': 1, 'conversations': [{'role': 'user', 'content': 'q'}, {'role': 'assistant', 'content': a}]}
        bare = f"```rms\n{CODE.replace(f'/* {library.SEAL} */', '')}```"; cut = f"```rms\n{CODE.replace('create_connect_all_players_land', 'create_connect_teams_lands')[:900]}<LAND_GENERATION>\n<OBJECTS_GENERATION>\n/* TOWN_CENTER */\n```"
        kept, aside = class_notes.only_whole_maps([L(bare), L(cut), L(cut, 'maps_v1'), L('Salve!')]); self.assertEqual((len(kept), len(aside)), (3, 1)); self.assertIn(library.SEAL, kept[0]['conversations'][-1]['content'])


def workshop_plan(): return '\n'.join(f'{k}: {v}' for k, v in zip(workshop.PLAN, PLAN))


if __name__ == '__main__': unittest.main()
