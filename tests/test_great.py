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
            calls[0] += 1; q = talk[0]['content']
            if 'Write no script yet' in q: return '\n'.join(f'{i}. {l}' for i, l in enumerate(m[3], 1))
            k = int(re.search(r'Write chapter (\d+) of', q)[1]); c = m[4][k - 1]
            return f'```rms\n{c[:len(c) // 2]}' if calls[0] % 7 == 0 else L.fence(c)
        with tempfile.TemporaryDirectory() as d:
            got = G.build(ask, m[2], d, len(m[3]), say=lambda *_: None); self.assertEqual(got['chapters'], len(m[3])); t = Path(got['file']).read_text(encoding='utf-8'); self.assertGreater(len(t), 150000); self.assertTrue(t.rstrip().endswith('/* Vitruvio Factum */'))
            self.assertEqual([w.text for w in G.D.lex(t)[0]], [w.text for w in G.D.lex(m[4] and ''.join(m[4]))[0]])
        with tempfile.TemporaryDirectory() as d:          # he fails at chapter 4: no map, and later he goes on there
            bad = lambda talk: '```rms\ncreate_object GOLD {\n```' if 'Write chapter 4 of' in talk[0]['content'] else ask(talk); got = G.build(bad, m[2], d, len(m[3]), say=lambda *_: None); self.assertIsNone(got['file']); self.assertEqual(got['chapters'], 3); self.assertFalse(list(Path(d).glob('*.rms')))
            self.assertEqual(G.build(ask, m[2], d, len(m[3]), say=lambda *_: None)['chapters'], len(m[3]))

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
