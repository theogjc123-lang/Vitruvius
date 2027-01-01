"""The great map: real giants cut into chapters and joined again, the lessons, and the builder that never hands out half a map."""
import csv, json, re, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'colab')]
import great as G, great_lessons as L, split_packs as S
LESSONS = [[t['parts'][0]['text'] for t in json.loads(l)['contents']] for l in (ROOT / 'training/great_v1.jsonl').read_text(encoding='utf-8').splitlines()]; ROWS = list(csv.DictReader((ROOT / 'training/great_v1_sources.csv').open(encoding='utf-8')))
TASKS = [json.loads(l) for l in (ROOT / 'exam/great.jsonl').read_text(encoding='utf-8').splitlines()]; MAPS = dict(S.halls()[0]); SMALL = '<PLAYER_SETUP>\nrandom_placement\n'


class Great(unittest.TestCase):
    def test_lessons_are_the_real_chapters(self):
        cut = {}; n = 0
        for turns, r in zip(LESSONS, ROWS):
            if r['form'] not in ('chapter', 'mended'): continue
            t = MAPS[r['map']].replace('\r\n', '\n').replace('\r', '\n')
            if r['map'] not in cut: cut[r['map']] = G.chapters(t); self.assertEqual(''.join(cut[r['map']]), t)
            k, of = map(int, re.findall(r'\d+', r['kind'])); self.assertEqual(of, len(cut[r['map']])); c = cut[r['map']][k - 1]; self.assertEqual(G.code_of(turns[-1]), c.strip('\n')); n += 1
            self.assertFalse(c.lstrip().startswith('{'), r['line']); self.assertIn(f'Write chapter {k} of {of}', turns[0])
            if r['form'] == 'mended': self.assertTrue(G.chapter_faults(G.code_of(turns[1]), ''.join(cut[r['map']][:k - 1]), L.KNOWN), r['line'])
        self.assertGreater(n, 300)

    def test_contents(self):
        for turns, r in zip(LESSONS, ROWS):
            if r['form'] == 'contents': lines = G.read_contents(turns[1]); self.assertEqual(G.contents_faults(lines, int(r['kind'].split()[0])), [], r['line'])

    def test_builder(self):
        """A pretended Vitruvius who knows one real giant by heart, and now and then breaks off"""
        name = next(n for n in MAPS if n.endswith('Dunesprings.rms')); m = L.read((name, MAPS[name])); calls = [0]
        def ask(talk):
            calls[0] += 1; q = talk[1]['content']
            if 'Write no script yet' in q: return '\n'.join(f'{i}. {l}' for i, l in enumerate(m[3], 1))
            k = int(re.search(r'Write chapter (\d+) of', q)[1]); c = m[4][k - 1]
            return f'```rms\n{c[:len(c) // 2]}' if calls[0] % 7 == 0 else L.fence(c)
        with tempfile.TemporaryDirectory() as d:
            got = G.build(ask, m[2], d, len(m[3]), say=lambda *_: None, own=False); self.assertEqual(got['chapters'], len(m[3])); t = Path(got['file']).read_text(encoding='utf-8'); self.assertGreater(len(t), 150000); self.assertTrue(t.rstrip().endswith('/* Vitruvio Factum */'))
            self.assertEqual([w.text for w in G.D.lex(t)[0]], [w.text for w in G.D.lex(m[4] and ''.join(m[4]))[0]])
        with tempfile.TemporaryDirectory() as d:          # he fails at chapter 4: no map, and later he goes on there
            bad = lambda talk: '```rms\ncreate_object GOLD {\n```' if 'Write chapter 4 of' in talk[1]['content'] else ask(talk); got = G.build(bad, m[2], d, len(m[3]), say=lambda *_: None, own=False); self.assertIsNone(got['file']); self.assertEqual(got['chapters'], 3); self.assertFalse(list(Path(d).glob('*.rms')))
            self.assertEqual(G.build(ask, m[2], d, len(m[3]), say=lambda *_: None, own=False)['chapters'], len(m[3]))

    def test_his_own(self):
        """A weak pupil: he forgets sections, leaves an `if` open, repeats himself, breaks off, and forgets the king. The map is whole all the same, or there is none."""
        C = ['before the first section: the names of the map', 'PLAYER_SETUP: how the players stand', 'LAND_GENERATION: the ground and the lands of the players', 'TERRAIN_GENERATION: oak woods', 'OBJECTS_GENERATION: the home of every player', 'OBJECTS_GENERATION: relics in the field']; each = 'set_place_for_every_player\nmin_distance_to_players 6\nmax_distance_to_players 9\n'
        good = ['#define RICH', '<PLAYER_SETUP>\nrandom_placement', '<LAND_GENERATION>\nbase_terrain GRASS\ncreate_player_lands {\nterrain_type GRASS\nland_percent 20\n}', '<TERRAIN_GENERATION>\nif TINY_MAP\ncreate_terrain FOREST {\nbase_terrain GRASS\nland_percent 9\n}', '<OBJECTS_GENERATION>\n' + ''.join(f'create_object {o} {{\n{each}}}\n' for o in ('TOWN_CENTER', 'VILLAGER', 'GOLD', 'STONE', 'FORAGE')), 'create_object RELIC {\nnumber_of_objects 5\n}', f'if REGICIDE\ncreate_object KING {{\n{each}}}\nendif']
        asked = []
        def weak(talk):
            self.assertEqual(talk[0]['role'], 'system'); q = talk[1]['content']; asked.append(q)
            if 'Write no script yet' in q: return '\n'.join(f'{i}. {l}' for i, l in enumerate(C, 1))
            k = int(re.search(r'Write chapter (\d+) of', q)[1]); c = good[k - 1]; back = len(talk) > 2
            if k == 3 and 'failed' not in q: return '```rms\n' + c[:60]                          # breaks off until he is asked for less
            if k == 4 and not back: return L.fence(c.replace('<TERRAIN_GENERATION>\n', ''))
            if k == 6 and not back: return L.fence(good[4])
            return L.fence(c)
        with tempfile.TemporaryDirectory() as d:
            got = G.build(weak, 'A small green map.', d, 6, say=lambda *_: None); t = Path(got['file']).read_text(encoding='utf-8'); self.assertEqual(got['chapters'], 7); self.assertEqual(G.lacks(t), []); self.assertTrue(G.library.whole(t)); self.assertEqual(G.state(t)['open'], []); self.assertEqual(t.count('<OBJECTS_GENERATION>'), 1); self.assertTrue(any('This chapter failed 1 time.' in q for q in asked))
            said, picture = G.report(d); self.assertIn('Nobody has played it yet', said); self.assertTrue(picture.exists()); self.assertIn('the program closed 1 `if`', said)
        never = lambda talk: L.fence(SMALL + '<LAND_GENERATION>\nbase_terrain GRASS') if 'Write chapter 3 of' in talk[1]['content'] else weak(talk)
        with tempfile.TemporaryDirectory() as d:
            one = G.build(never, 'x', d, 6, say=lambda *_: None); self.assertIsNone(one['file']); self.assertEqual(one['chapters'], 2); before = len(asked); self.assertIsNone(G.build(never, 'x', d, 6, say=lambda *_: None)['file']); self.assertEqual(json.loads((Path(d) / 'great.json').read_text())['failed'], {'3': 4}); self.assertFalse(list(Path(d).glob('*.rms')))

    def test_the_page(self):
        """Every box can be read by Python, and boxes 4 and 5 are rehearsed: a real giant, stopped once, then finished"""
        import make_great_notebook as page, make_notebook, types
        self.assertEqual(json.loads((ROOT / 'colab/great.ipynb').read_text(encoding='utf-8')), make_notebook.notebook(page.CELLS))
        for kind, t in page.CELLS:
            if kind == 'code' and '%%capture' not in t: compile(t.replace('!git', 'pass #'), 'box', 'exec')
        self.assertIn('"seventh_run"', page.CELLS[2][1]); self.assertNotIn('sixth_run', page.CELLS[2][1]); shown = []; stop = [True]
        C = ['PLAYER_SETUP: how the players stand', 'LAND_GENERATION: the ground and the lands of the players', 'TERRAIN_GENERATION: dark oak woods on the far bank', 'OBJECTS_GENERATION: the home of every player']; each = 'set_place_for_every_player\nmin_distance_to_players 6\nmax_distance_to_players 9\n'
        text = ['<PLAYER_SETUP>\nrandom_placement', '<LAND_GENERATION>\nbase_terrain GRASS\ncreate_player_lands {\nterrain_type GRASS\nland_percent 20\n}', '<TERRAIN_GENERATION>\ncreate_terrain FOREST {\nbase_terrain GRASS\nland_percent 9\n}', '<OBJECTS_GENERATION>\n' + ''.join(f'create_object {o} {{\n{each}}}\n' for o in ('TOWN_CENTER', 'VILLAGER', 'KING', 'GOLD', 'STONE', 'FORAGE', 'RELIC'))]
        def ask(talk, most=0, aloud=False):
            q = talk[1]['content']
            if 'Write no script yet' in q: return '\n'.join(f'{i}. {l}' for i, l in enumerate(C, 1))
            k = int(re.search(r'Write chapter (\d+) of', q)[1])
            if k == 3 and stop.pop() if stop else False: raise KeyboardInterrupt
            return L.fence(text[k - 1])
        sys.modules.setdefault('IPython', types.ModuleType('IPython')); show = types.ModuleType('IPython.display'); show.Image = lambda **k: k; show.display = shown.append; kept = sys.modules.get('IPython.display'); sys.modules['IPython.display'] = show
        try:
            with tempfile.TemporaryDirectory() as d:
                room = {'DRIVE': Path(d), 'RUN': 'seventh_run', 'json': json, 'ask': ask, 'print': lambda *a, **k: shown.append(' '.join(map(str, a)))}; four = page.CELLS[4][1].replace('chapters = 12', 'chapters = 4'); exec(four, room)
                with self.assertRaises(SystemExit): exec(page.CELLS[5][1], room)
                exec(four, room); exec(page.CELLS[5][1], room); self.assertTrue(Path(room['made']['file']).exists()); self.assertEqual(room['made']['chapters'], 4); self.assertTrue(any('sketch' in str(x) for x in shown)); self.assertTrue(G.library.whole(Path(room['made']['file']).read_text(encoding='utf-8')))
        finally:
            if kept: sys.modules['IPython.display'] = kept

    def test_faults(self):
        self.assertEqual(G.code_of('```rms\nrandom_placement\n'), ''); self.assertEqual(G.code_of('```rms\nrandom_placement\n```'), 'random_placement')
        self.assertEqual(G.chapter_faults('<LAND_GENERATION>\ncreate_player_lands {\n  terrain_type GRASS\n}', SMALL, L.KNOWN), [])
        for bad in ('create_object GOLD {\n number_of_objects 4', 'endif', '<LAND_GENERATION>\ncreate_land { terrain_type MOONSTONE }', '/* half', ''): self.assertTrue(G.chapter_faults(bad, SMALL, L.KNOWN), bad)
        self.assertTrue(G.chapter_faults(SMALL, '<OBJECTS_GENERATION>\ncreate_object RELIC { }\n', L.KNOWN))

    def test_exam(self):
        self.assertEqual(len(TASKS), 12); _, old, fresh, family = S.halls(); names = {n for n, _ in fresh}; away = {family[n] for n, _ in old + fresh}
        self.assertTrue(all(t['map'] in names for t in TASKS if t['kind'] == 'chapter')); self.assertFalse([r['map'] for r in ROWS if r['map'] and family[r['map']] in away])
        good = L.mark({t['id']: t.get('model_answer', '') for t in TASKS}, TASKS); self.assertTrue(all(all(good[t['id']]) for t in TASKS if t['kind'] == 'chapter'), good); self.assertFalse(any(any(v) for v in L.mark({}, TASKS).values()))


if __name__ == '__main__': unittest.main()
