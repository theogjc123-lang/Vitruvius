import json, re, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import drawing as D, giant as G, giant_wishes, make_giant_notebook, make_notebook, workshop as W

talks = lambda name: [[t['parts'][0]['text'] for t in json.loads(l)['contents']] for l in (ROOT / f'training/{name}.jsonl').read_text(encoding='utf-8').splitlines()]
RIVER = 'line WATER width 4 through 0 30, 30 42, 50 50, 70 58, 99 70\nspot SHALLOW radius 4 at 30 42'


def stand_in(bad=False):
    """Someone who answers every question of the giant workshop, soundly or not."""
    calls = []
    def ask(m):
        q = m[1]['content']; calls.append(q)
        if 'one for each layout' in q: return '\n'.join(f'{i}. {a}: the water and the woods and what is worth a fight' for i, a in enumerate(('The Ford', 'The Ring', 'The Shore', 'The Isles', 'The Lakes', 'The Ridge'), 1))
        if 'Plan a random map' in q: return W.show_plan(list(W.SAMPLES.values())[len(calls) % 6])
        if 'We draw the land' in q: return '```draw\n' + ('line WATER width 4 through 0 50, 99 50\nline MARBLE width 3 through 0 0, 9 9' if bad else list(G.SHOWN.values())[len(calls) % 6][1]) + '\n```'
        key = W.JOBS[int(re.search(r'write part (\d+) of', q)[1]) - 1]
        return f"```rms\n{W.SPARE.get(key[0], '<' + key[1] + '>')}\n```"
    ask.calls = calls
    return ask


class Drawing(unittest.TestCase):
    def test_nothing_leaks(self):
        for text in (RIVER, 'ring WATER width 2 radius 30 around 50 50', 'edge WATER depth 12 from north rough 6', 'line WATER width 2 through 0 0, 99 99'): self.assertEqual(set(D.tight(text).values()), {0}, text)

    def test_river_bars_the_way_and_the_ford_opens_it(self):
        alone = RIVER.split('\n')[0]; found = D.faults(alone); self.assertEqual(len(found), 1); ford = re.search(r'`(spot SHALLOW [^`]+)`', found[0])[1]
        self.assertEqual(D.faults(alone + '\n' + ford), []); self.assertEqual(D.faults(RIVER), [])

    def test_towns(self):
        places, seen = D.towns(RIVER, 'GRASS'), D.paint(RIVER); self.assertEqual(len(set(places)), 8)
        for x, y in places: self.assertFalse(any((x + a, y + b) in seen for a in range(-5, 6) for b in range(-5, 6)), (x, y))
        above = [y < 30 + .4 * x for x, y in places]; self.assertEqual(len(set(above[:4])), 1); self.assertEqual(len(set(above[4:])), 1); self.assertNotEqual(above[0], above[4])      # each side has its bank
        self.assertEqual(D.towns('ring WATER width 20 radius 40 around 50 50\nspot WATER radius 32 at 50 50', 'GRASS'), [])

    def test_what_it_refuses(self):
        for text, word in (('river WATER 4', 'no drawing line'), ('line WATER through 0 0, 9 9', 'not complete'), ('line MARBLE width 3 through 0 0, 9 9', 'no terrain'), ('spot WATER radius 8 at 50 150', '0 to 99'), ('spot WATER radius 8 height 3 at 50 50', 'height'),
                           ('spot GRASS radius 9 at 50 50', 'not seen'), ('spot DIRT radius 5 at 50 50\nspot SNOW radius 9 at 50 50', 'hidden'), ('', 'no drawing'), ('edge WATER depth 9 from above', 'not complete')): self.assertTrue(any(word in f for f in D.faults(text)), (text, D.faults(text)))

    def test_script(self):
        code = D.lands(RIVER); self.assertEqual(code, D.lands(RIVER)); self.assertTrue(code.isascii())
        frame = f"{D.GUARD}\n{D.CONSTANTS}\n<PLAYER_SETUP>\ndirect_placement\n<LAND_GENERATION>\nbase_terrain GRASS\n{D.seats(D.towns(RIVER, 'GRASS'), 'GRASS', 5)}\n{code}"
        self.assertEqual([f for f in W.whole_faults(frame) if 'ODD_TEAMS' not in f], [])
        self.assertEqual(sorted(re.findall(r'assign_to_player (\d)', frame)), list('12345678')); self.assertEqual(frame.count('AT_TEAM 1 '), 4); self.assertEqual(frame.count('AT_TEAM 2 '), 4)


class Giant(unittest.TestCase):
    def test_whole(self):
        with tempfile.TemporaryDirectory() as t:
            ask = stand_in(); names = G.make_layouts(ask, 'Six lands', 5); self.assertEqual(len(names), 5); quiet = lambda s: None
            made = G.build(ask, 'Six lands', names, t, say=quiet); self.assertEqual(made['faults'], []); code = made['code']; text = W.bare(code)
            self.assertEqual(sum(map(int, re.findall(r'percent_chance\s+(\d+)\s+#define LAYOUT', text))), 100); self.assertEqual(len(re.findall(r'\belseif LAYOUT_\d', text)), 3)
            self.assertEqual(text.count('<LAND_GENERATION>'), 5); self.assertEqual(sum('Now write part 7 of' in c for c in ask.calls), 1)          # the town is written once
            self.assertTrue(all((Path(t) / f).exists() for f in ('map.rms', 'report.md', 'giant.json'))); before = len(ask.calls)
            self.assertEqual(G.build(ask, 'Six lands', names, t, say=quiet)['code'], code); self.assertEqual(len(ask.calls), before)               # nothing is written twice

    def test_a_bad_drawing_is_mended_by_the_program(self):
        d = G.one_drawing(stand_in(bad=True), 'x', 'The Ford', 'a river', W.ORDINARY, 'GRASS'); self.assertEqual(D.faults(d['text'], 'GRASS', 'The Ford'), [])
        self.assertIn('WATER', d['text']); self.assertEqual(len(d['fords']), 1); self.assertEqual(len(d['gone']), 1)

    def test_the_sample_is_not_taken_for_an_answer(self):
        shown = []; ask = lambda m: shown.append(m[-1]['content']) or '```draw\n' + m[1]['content'].split('```draw\n')[1]
        d = G.one_drawing(ask, 'x', 'The Ford', 'a river', W.ORDINARY, 'GRASS'); self.assertIn('another map', shown[1]); self.assertNotIn(d['text'], [x for _, x in G.SHOWN.values()])

    def test_reading_the_list(self):
        got = G.read_layouts("Name: The Rhine's Reach, where the river winds through the forest.\n1. **The Ford**: a river with a ford, and gold beside it\n- Short: no\nThe Ford: the same name a second time, which is left out")
        self.assertEqual([a for a, _ in got], ["The Rhine's Reach", 'The Ford'])

    def test_notebook(self):
        self.assertEqual(json.loads((ROOT / 'colab/giant.ipynb').read_text(encoding='utf-8')), make_notebook.notebook(make_giant_notebook.CELLS))
        for kind, text in make_giant_notebook.CELLS:
            if kind == 'code' and '%%capture' not in text: compile(text.replace('!git', 'pass #'), 'cell', 'exec')


class Lessons(unittest.TestCase):
    def test_drawings(self):
        rows = {n: (g, d) for _, ls in giant_wishes.giants() for n, _, g, d in ls} | {n: (g, d) for _, n, _, g, d in giant_wishes.turned()}; self.assertEqual(len(rows), 168); taught = [t for t in talks('giant_v1') if t[1].startswith('```draw')]; self.assertEqual(len(taught), 168)
        for t in taught:
            name = re.search(r'This layout is ([^:]+):', t[0])[1]; ground, drawing = rows[name]; self.assertEqual(t[1], f'```draw\n{drawing}\n```'); self.assertEqual(D.faults(drawing, ground, name), [], name)
            shown = t[0].split('```draw\n')[1].split('\n```')[0]; self.assertNotEqual(shown, drawing)
        for q, wrong, back, right in talks('mending_v4'): self.assertIn('cannot draw', back); self.assertNotEqual(wrong, right)

    def test_turning(self):
        row = {n: (looks, d) for _, n, looks, _, d in giant_wishes.turned()}
        self.assertIn('from the north corner to the south corner', row['The Old Border'][0]); self.assertTrue(row['The Old Border'][1].startswith('line WATER width 4 through 99 0, 49 50, 0 99'), row['The Old Border'][1])
        self.assertIn('along the northeast side', row['The Salt Wind'][0]); self.assertIn('from northeast', row['The Salt Wind'][1])

    def test_no_map_of_the_exam(self):
        import giant_lessons as L, json
        self.assertTrue({'tsunami', 'nomad', 'shorelands', 'duopoly', 'madagascar'} <= L.EXAM_NAMES, L.EXAM_NAMES)
        for file in ('giant_v1', 'part_v2'):
            for row in (L.ROOT / f'training/{file}_sources.csv').read_text().splitlines():
                if '.rms (' in row: self.assertNotIn(L.plain(re.sub(r'^.*RMS_ECL_|RMS$|_$', '', row.split('.rms (')[1].rstrip(')"'))), L.EXAM_NAMES)

    def test_plans(self):
        plans = [a for q, a in talks('giant_v1') if 'Plan a random map' in q]; self.assertEqual(len(plans), 40)
        for a in plans: self.assertEqual(list(W.read_plan(a)), W.PLAN)

    def test_parts(self):
        exam = [json.loads(l) for l in (ROOT / 'exam/workshop.jsonl').read_text(encoding='utf-8').splitlines()]; answers = {re.sub(r'\s+', ' ', W.bare(t.get('model_answer', ''))) for t in exam}
        for q, a in talks('part_v2'):
            job = W.JOBS[int(re.search(r'write part (\d+) of', q)[1]) - 1]; code = W.cut(a, job[1]); self.assertEqual(W.part_faults(job, code, 'terrain_type ' + '\nterrain_type '.join(re.search(r'the ground is ([^.]+)\.', q)[1].split(', ')) + ''.join(f'\nland_id {n}' for n in re.findall(r'\d+', (re.search(r'Lands with numbers: ([\d, ]+)', q) or ['', ''])[1])), W.read_plan(q)), [])
            self.assertNotIn(re.sub(r'\s+', ' ', W.bare(code)), answers)


if __name__ == '__main__': unittest.main()
