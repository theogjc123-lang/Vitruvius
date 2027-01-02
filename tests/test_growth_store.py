"""Every stored growth still fits its map, and none comes from the map of an exam."""
import sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'colab')]
import check_per, course_words, growth_store as G, split_packs as S


class Store(unittest.TestCase):
    def test_all_fit_their_maps(self):
        whole = {}
        for g in G.load():
            W = whole.setdefault(g['map'], None) or whole.__setitem__(g['map'], G.read(g['map']).split('\n')) or whole[g['map']]
            for p in g['pieces']: self.assertEqual('\n'.join(W[p['line'] - 1:p['line'] - 1 + p['lines']]), p['text'], g['map'])

    def test_taken_out_it_is_smaller(self):
        for g in G.load()[-40:]: a, b = G.restore(g); self.assertNotEqual(a, b)

    def test_no_exam_map(self):
        teach, old, fresh, _ = S.halls(); self.assertLessEqual({g['map'] for g in G.load()}, {x[0] for x in teach}); self.assertFalse({g['map'] for g in G.load()} & {x[0] for x in old + fresh})

    def test_opponents(self):
        F = sorted((ROOT / 'examples/opponents').glob('*.per')); self.assertEqual(len(F), len(course_words.PLANS))
        for f in F: self.assertEqual(check_per.faults(f.read_text(encoding='utf-8')), [], f.name)
        for p in course_words.HIDDEN: self.assertFalse((ROOT / f"examples/opponents/Vitruvius_{p['name'].replace(' ', '_')}.per").exists())


if __name__ == '__main__': unittest.main()
