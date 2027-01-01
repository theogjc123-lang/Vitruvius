"""The workshop's lessons: plan and script must agree, and every command must come from a real map."""
import csv, json, random, re, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import class_notes, library, make_notebook, make_fifth_notebook as fifth, plan_lessons as P, workshop as W, workshop_exam

read = lambda name: [[t['parts'][0]['text'] for t in json.loads(l)['contents']] for l in (ROOT / f'training/{name}.jsonl').read_text(encoding='utf-8').splitlines()]
origin = lambda name: [r['map'] for r in csv.DictReader(open(ROOT / f'training/{name}_sources.csv', encoding='utf-8'))]
squeeze = P.squeeze


def taken_apart(q):
    n = int(re.search(r'Now write part (\d+) of 10', q)[1]); plan = W.read_plan(q.split('The plan:\n')[1].split('\n\nAlready')[0])
    soil = re.search(r'the ground is ([^.]*)\.', q)[1]; ids = re.search(r'Lands with numbers: ([\d, ]+)\.', q)
    before = ''.join(f'terrain_type {s}\n' for s in soil.split(', ') if s != 'not yet laid') + ''.join(f'land_id {i}\n' for i in (ids[1].split(', ') if ids else []))
    return W.JOBS[n - 1], plan, before


class PlanLessons(unittest.TestCase):
    def test_every_part_keeps_to_its_plan(self):
        for q, a in read('part_v1'):
            job, plan, before = taken_apart(q); code = library.FENCE.search(a)[2].strip()
            self.assertEqual(W.part_faults(job, code, before, plan), [], a); self.assertEqual(library.FENCE.sub('', a).strip(), '')
            self.assertEqual(W.cut(a, job[1], plan[job[2]]), code)                      # the workshop would keep all of it

    def test_the_plan_is_written_from_the_code(self):
        """Each remark is the plan's own words for that command, and every number in it stands in the command."""
        for q, a in read('part_v1'):
            job, plan, _ = taken_apart(q)
            for said, block in re.findall(r'/\* (.*?) \*/\n([^/]*)', a):
                self.assertIn(said, plan[job[2]])
                for n in re.findall(r'(?<!soil )\b\d+\b', said):
                    self.assertTrue(re.search(rf'(?<!\d){n}(?!\d)', block) or n == '1', (said, block))

    def test_the_commands_are_real(self):
        texts = {}
        for (q, a), name in zip(read('part_v1'), origin('part_v1')):
            words = set(re.findall(r'\S+', texts.setdefault(name, (ROOT / name).read_text(encoding='utf-8', errors='replace'))))
            mine = {w for w in re.findall(r'\b[a-z]+_\w+|\b[A-Z][A-Z0-9_]{2,}\b', W.bare(library.FENCE.search(a)[2]).split('>', 1)[1])}
            self.assertLessEqual(mine, words | {w.strip('{}') for w in words}, name)

    def test_no_answer_stands_in_its_question(self):
        for q, a in read('part_v1'):
            shown = {squeeze(b[1]) for _, c in library.FENCE.findall(q) for b in W.BLOCK.finditer(c)}
            self.assertFalse(shown & {squeeze(b[1]) for b in W.BLOCK.finditer(library.FENCE.search(a)[2])})

    def test_mending(self):
        for q, bad, message, a in read('mending_v3'):
            job, plan, before = taken_apart(q); code = lambda t: library.FENCE.search(t)[2].strip()
            found = W.part_faults(job, code(bad), before, plan); self.assertTrue(found); self.assertEqual(message, library.sent_back(found)); self.assertEqual(W.part_faults(job, code(a), before, plan), [])
        self.assertIn('mending_v3', class_notes.LAST_ONLY)

    def test_plans(self):
        changed = 0
        for q, a in read('plan_v1'):
            plan = W.read_plan(a); self.assertEqual(list(plan), W.PLAN)
            if 'The plan so far:' in q:
                old = W.read_plan(q.split('The plan so far:\n')[1]); self.assertEqual(sum(old[k] != plan[k] for k in W.PLAN), 1, q[-300:]); changed += 1
        self.assertGreater(changed, 30)

    def test_no_name_that_belongs_to_one_map(self):
        for name in ('part_v1', 'plan_v1', 'mending_v3'):
            for t in read(name): self.assertNotRegex(t[-1], r'(?<!P)LAYER_[A-Z]|\blayer [a-z]\b|(?i:placeholder)|rnd\(')

    def test_one_path(self):
        words, own = P.one_path('#define A\n#const N 5\nif A x elseif B y else z endif start_random percent_chance 50 one percent_chance 50 two end_random if B p else q endif number_of_objects N', lambda n: 1)
        self.assertEqual(words, ['x', 'two', 'q', 'number_of_objects', '5'])

    def test_the_paper_is_kept_apart(self):
        tasks = workshop_exam.tasks(); taught = {n for f in ('part_v1', 'plan_v1', 'mending_v3') for n in origin(f)}; lessons = ''.join(f.read_text(encoding='utf-8') for f in (ROOT / 'training').glob('*.jsonl'))
        self.assertFalse(taught & {t.get('map') for t in tasks}); self.assertGreater(len(tasks), 20)
        for t in tasks: self.assertNotIn(json.dumps(t.get('wish') or t['question'])[1:-1], lessons)
        good = [{'id': t['id'], 'answer': f"```rms\n{t['model_answer']}\n```" if t['kind'] == 'part' else 'x'} for t in tasks]; lines = []
        got, most = workshop_exam.mark(good, lines.append); self.assertEqual(most - got, 2 * sum(t['kind'] == 'plan' for t in tasks), lines)
        self.assertEqual(workshop_exam.mark([], lines.append)[0], 0)
        t = next(t for t in tasks if t['kind'] == 'plan'); sample = W.SAMPLES[list(W.SAMPLES)[W.nearest_sample(t['wish'])]]
        self.assertEqual(workshop_exam.grade(t, W.show_plan(sample))[0], 1); self.assertEqual(workshop_exam.grade(t, W.show_plan({k: v + ' and more' for k, v in sample.items()}))[0], 2)

    def test_the_fifth_notebook(self):
        self.assertEqual(json.loads((ROOT / 'colab/fifth_run.ipynb').read_text(encoding='utf-8')), make_notebook.notebook(fifth.CELLS))
        for kind, text in fifth.CELLS:
            if kind == 'code' and '%%capture' not in text: compile(text.replace('!git', 'pass #'), 'cell', 'exec')
        files = {f.stem for f in (ROOT / 'training').glob('*.jsonl')}; self.assertLessEqual(set(fifth.AT_MOST), files)
        self.assertFalse(set(fifth.AT_MOST) & {'plan_v1', 'part_v1', 'mending_v3'})

    def test_they_go_without_notes(self):
        lesson = {'file': 'part_v1', 'conversations': [{'role': 'system', 'content': 's'}, {'role': 'user', 'content': 'q'}, {'role': 'assistant', 'content': 'a'}]}
        self.assertEqual(class_notes.lay_out(lesson)['conversations'], lesson['conversations'])


if __name__ == '__main__': unittest.main()
