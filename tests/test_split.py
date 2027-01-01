"""The packs cut into single maps, and the wall between lessons and exams.    python3 tests/test_split.py"""
import collections, csv, json, random, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import split_packs as S
ROWS = S.index(); lines = lambda p: [json.loads(l) for l in (ROOT / p).read_text(encoding='utf-8').splitlines()]


class Split(unittest.TestCase):
    def prove(self, path, name, text):
        words, *_ = S.D.lex((ROOT / path).read_text(encoding='utf-8', errors='replace')); nodes = S.tree(words); found, thrown = S.selectors(nodes, words)
        out = S.outside_of(words, {words[i + 1].text for i, w in enumerate(words[:-1]) if w.text == '#define'}) - set(thrown); return S.proven(nodes, words, set(found[name][0]), thrown, text, out)

    def test_cuts(self):
        self.assertEqual({r['file'] for r in ROWS if r['file']}, {str(p.relative_to(ROOT)) for p in (ROOT / 'single_maps').rglob('*.rms')}); self.assertTrue(all(r['file'] or r['same_as'] for r in ROWS))
        pick = [r for r in ROWS if r['file'] and 'GigaRandom' not in r['pack']]
        for r in random.Random(9).sample(pick, 40):
            t = (ROOT / r['file']).read_text(encoding='utf-8'); self.assertTrue(self.prove(r['pack'], r['switch'], t), r['file'])
            m = re.search(r'<LAND_GENERATION>', t); self.assertFalse(self.prove(r['pack'], r['switch'], t[:m.end()] + ' base_terrain MUD ' + t[m.end():]), r['file'])          # the proof notices one strange word

    def test_small(self):
        pack = 'start_random\npercent_chance 50 #define A\npercent_chance 50 #define B\nend_random\n' + ''.join(f'if {x}\n<LAND_GENERATION>\nbase_terrain {t}\nif TINY_MAP\nland_percent 5\nendif\nendif\n' for x, t in (('A', 'GRASS'), ('B', 'SNOW'))) + '<OBJECTS_GENERATION>\nif A\ncreate_object RELIC { }\nelse\ncreate_object WOLF { }\nendif\n'
        words, *_ = S.D.lex(pack); nodes = S.tree(words); found, thrown = S.selectors(nodes, words); self.assertEqual(set(found), {'A', 'B'})
        t = S.write(S.cut(nodes, words, {'B'}, thrown, set()), words, pack); self.assertEqual(t.split(), '#define B <LAND_GENERATION> base_terrain SNOW if TINY_MAP land_percent 5 endif <OBJECTS_GENERATION> create_object WOLF { }'.split())

    def test_wall(self):
        """No exam map of the new papers, nor its kin, teaches; and their own code stands in no lesson"""
        teach, old, fresh, family = S.halls(); names = {n for n, _ in fresh}; away = {family[n] for n, _ in old + fresh}; held = collections.Counter(b for _, t in teach + old + fresh for b in S.shapes(t)); shown = S.taught('training', 'next_class')
        for f in ('wounds_v1', 'pieces_v1', 'joined_v1', 'variants_v1'):
            for r in csv.DictReader((ROOT / f'next_class/{f}_sources.csv').read_text(encoding='utf-8').splitlines()):
                for k in ('map', 'piece_from', 'pieces_from'):
                    for n in filter(None, (r.get(k) or '').split('; ')): self.assertIn(n, family, f); self.assertNotIn(family[n], away, (f, n))
        for f, key in (('wounds', 'sound'), ('workshop_3', 'model_answer'), ('variants', 'question')):
            for t in lines(f'exam/{f}.jsonl'):
                if key not in t or not t.get('map'): continue
                self.assertIn(t['map'], names); b = S.shapes(t[key]); self.assertFalse({x for x in b & shown if held[x] <= 2}, (f, t['id'])); self.assertLessEqual(len(b & shown) * 2, len(b) * (1.4 if f == 'variants' else 1), (f, t['id']))          # those maps come whole, with the home that all GigaRandom maps share


if __name__ == '__main__': unittest.main()
