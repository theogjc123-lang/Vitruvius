"""A map grows by one piece, and nothing else in it changes."""
import collections, csv, json, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'colab')]
import grow as W, grow_lessons as L, split_packs as S
ROWS = list(csv.DictReader((ROOT / 'next_class/grow_v1_sources.csv').open(encoding='utf-8'))); TEXT = [[c['parts'][0]['text'] for c in json.loads(l)['contents']] for l in (ROOT / 'next_class/grow_v1.jsonl').read_text(encoding='utf-8').splitlines()]; TASKS = [json.loads(l) for l in (ROOT / 'next_class/exam_grow.jsonl').read_text(encoding='utf-8').splitlines()]
MAP = '<PLAYER_SETUP>\nrandom_placement\n<LAND_GENERATION>\nbase_terrain GRASS\ncreate_player_lands {\n  terrain_type GRASS\n}\n<OBJECTS_GENERATION>\ncreate_object TOWN_CENTER {\n  set_place_for_every_player\n}\ncreate_object GOLD {\n  number_of_objects 7\n}'
RELIC = 'create_object RELIC {\n  number_of_objects 5\n}'


class Grow(unittest.TestCase):
    def test_put(self):
        new, why = W.put(MAP, f'So:\n\nAfter line 11:\n```rms\n{RELIC}\n```'); self.assertEqual(why, []); self.assertEqual(new.replace(RELIC + '\n', ''), MAP)
        new, _ = W.put(MAP, 'Instead of lines 12 to 14:\n```rms\ncreate_object STONE {\n  number_of_objects 5\n}\n```'); self.assertNotIn('GOLD', new or 'GOLD') if new else None
        for bad in (f'After line 10:\n```rms\n{RELIC}\n```', f'After line 99:\n```rms\n{RELIC}\n```', f'After line 11:\n```rms\n{RELIC}', 'After line 11:\n```rms\ncreate_object RELIC {\n```', 'After line 11:\n```rms\ncreate_object DRAGON_KING { }\n```', 'After line 11:\n```rms\nendif\n```', 'Nothing.', f'Instead of lines 9 to 11:\n```rms\n{RELIC}\n```'):
            self.assertIsNone(W.put(MAP, bad)[0], bad); self.assertTrue(W.put(MAP, bad)[1])

    def test_a_giant(self):
        t = next(t for n, t in S.halls()[0] if n.endswith('MountainRange.rms')).replace('\r\n', '\n'); its = W.items(t); self.assertGreater(len(its), 1500); q = W.question('Add relics.', t, ['OBJECTS_GENERATION'], near=21000); self.assertLess(len(q), 9000); self.assertIn('484,', q)

    def test_lessons(self):
        """Every piece that stands under a line number is sound in itself; nothing speaks of packs; no lesson twice"""
        self.assertEqual(len(ROWS), len(TEXT)); self.assertGreater(len(ROWS), 600); self.assertEqual(len({t[0] for t in TEXT}), len(TEXT)); teach = {n for n, _ in S.halls()[0]}
        for r, t in zip(ROWS, TEXT):
            self.assertTrue(not r['map'] or r['map'] in teach, r['map']); self.assertFalse(re.search(r'(?i)map pack|made by HJ - 350|https?:|@[\w-]+\.[a-z]', ' '.join(t)), r); self.assertTrue(all(x.count('```') % 2 == 0 for x in t))
            if r['form'] == 'by line': self.assertTrue(W.pieces(t[1]), r)
            if r['form'] == 'steps': self.assertGreaterEqual(len(t), 8); self.assertIn('<OBJECTS_GENERATION>', t[-1]); self.assertEqual(L.G.library.unfinished(L.G.code_of(t[-1])), [])

    def test_exam(self):
        self.assertEqual(len(TASKS), 16); _, old, fresh, family = S.halls(); new = {n for n, _ in fresh}; away = {family[n] for n, _ in old + fresh}; self.assertTrue(all(t['map'] in new for t in TASKS)); self.assertFalse([r for r in ROWS if r['map'] and family[r['map']] in away])
        got = L.mark({t['id']: t['model_answer'] for t in TASKS}); self.assertTrue(all(all(v) for v in got.values()), got); self.assertEqual(sum(map(sum, L.mark({}).values())), 0)
        every = '\n'.join(x for t in TEXT for x in t); self.assertFalse([t['id'] for t in TASKS if t['piece'] in every])
        answers = collections.Counter(t['model_answer'] for t in TASKS); self.assertEqual(max(answers.values()), 1)


if __name__ == '__main__': unittest.main()
