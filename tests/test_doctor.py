"""python3 tests/test_doctor.py: the lessons of the map doctor say what the scripts say."""
import csv, json, re, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import doctor_lessons as D, giant_plans, library, workshop as W

def lessons(file, kind=''):
    rows = list(csv.DictReader(open(ROOT / f'training/{file}_sources.csv', encoding='utf-8')))
    talks = [[c['parts'][0]['text'] for c in json.loads(l)['contents']] for l in (ROOT / f'training/{file}.jsonl').read_text(encoding='utf-8').splitlines()]
    assert len(rows) == len(talks)
    return [(r['kind'], r['map'], t) for r, t in zip(rows, talks) if r['kind'].startswith(kind)]
code = lambda text: library.FENCE.search(text)[2].strip('\n')


class Doctor(unittest.TestCase):
    def test_every_answer_is_sound(self):
        for file in ('doctor_v1', 'part_v3'):
            for kind, name, t in lessons(file):
                if '```' in t[-1] and not kind.endswith('endif'): self.assertEqual([f for f in library.faults('```rms\n' + code(t[-1]) + '\n```') if not (file == 'part_v3' and 'needs a land with' in f)], [], (kind, name))       # a part may name a land of the part before it

    def test_mending_makes_the_script_whole(self):
        """The line he names is the line with the fault, and the mended piece belongs to this script."""
        for kind, name, (q, a) in lessons('doctor_v1', 'mend'):
            broken, piece, found = code(q), code(a), library.faults(q, asked=True)
            head = next(l for l in piece.split('\n') if l.startswith('create_')); line = re.search(r'[Ll]ine (\d+)', a)
            if line:
                self.assertLessEqual(int(line[1]), broken.count('\n') + 1)
                said = re.findall(r'`([^`\n]+)`', a)[0] if kind != 'mend: remark' else '/*'
                self.assertIn(said, broken.split('\n')[int(line[1]) - 1], (kind, name))
            if found and kind in ('mend: word', 'mend: name', 'mend: place'): self.assertTrue(any(f'Line {line[1]}:' in f or f'Line {int(line[1]) - 1}:' in f and 'used by' in f for f in found), (kind, found, a[:80]))
            if kind != 'mend: name': self.assertIn(head.split('{')[0].strip(), broken)

    def test_the_complaint_is_true(self):
        for kind, name, (q, a) in lessons('doctor_v1', 'mend'):
            if kind.split(': ')[1] in ('distance', 'gaia', 'road'): self.assertEqual(len(re.findall(r'create_object ' + re.search(r'create_object (\w+)', a)[1] + r'\b', code(q))), 1, name)

    def test_sums(self):
        for kind, name, (q, a) in lessons('doctor_v1', 'count'):
            total, lines = int(re.search(r'\*\*(\d+)', a)[1]), 0
            for l in re.findall(r'^- (.*)$', a, re.M):
                m = re.search(r': ([\d ×]+) = (\d+)$', l)
                if m: self.assertEqual(eval(m[1].replace('×', '*')), int(m[2])); lines += int(m[2])
                else: lines += int(re.match(r'\d+', l)[0])
            self.assertEqual(lines, total, name)

    def test_a_new_look_keeps_every_number(self):
        for kind, name, (q, a) in lessons('doctor_v1', 'look'):
            old, new = code(q), re.sub(r'color_correction \w+\n', '', code(a)); self.assertEqual(re.findall(r'-?\d+', re.sub(r'[A-Z]\w+', '', old)), re.findall(r'-?\d+', re.sub(r'[A-Z]\w+', '', new)), name)
            self.assertEqual(re.sub(r'\b[A-Z]\w+', 'X', old), re.sub(r'\b[A-Z]\w+', 'X', new)); self.assertNotEqual(old, new)
            for a_, b_ in re.findall(r'^- `(\w+)` to `(\w+)`', a, re.M): self.assertNotRegex(new.replace('`', ''), rf'\b{a_}\b' if a_ not in [y for _, y in re.findall(r'^- `(\w+)` to `(\w+)`', a, re.M)] else r'^$a'); self.assertIn(b_, new)

    def test_resources_stand_where_they_can(self):
        """What the study of the guide taught: nothing of value on a road, no gold on rock, and none laid on a beach."""
        for name, row in giant_plans.plans().items(): self.assertNotRegex(row[4], r'(?:gold|stone|relics) on (?:road|rock|beach)', name)
        for file in ('doctor_v1', 'part_v3'):
            for kind, name, t in lessons(file):
                for b in re.findall(r'create_object (?:GOLD|STONE)\b[^{}]*\{([^{}]*)\}', t[-1]): self.assertNotRegex(b, r'terrain_to_place_on \w*(?:ROAD|ROCK|BEACH)', name)

    def test_no_map_of_the_exam(self):
        names = {t['map'] for t in D.L.EXAM}
        for file in ('doctor_v1', 'part_v3'):
            for kind, name, t in lessons(file): self.assertNotIn(name, names); self.assertFalse(D.like_exam(code(t[-1])) if file == 'part_v3' else False, name)

    def test_plans(self):
        for kind, name, (q, a) in lessons('giant_v2'): self.assertEqual(list(W.read_plan(a)), W.PLAN); self.assertIn(name, q)

    def test_flat_ground_is_allowed(self):
        plan = dict(W.ORDINARY, Heights=giant_plans.plans()['The Flat Green'][0]); job = next(j for j in W.JOBS if j[0] == 'heights')
        self.assertEqual(W.one_part(lambda m: self.fail('he was asked'), 3, job, 'x', plan, '')['code'], '')


if __name__ == '__main__': unittest.main()
