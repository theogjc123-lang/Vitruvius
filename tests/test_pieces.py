"""The shelf of map pieces and its lessons.    python3 tests/test_pieces.py"""
import csv, json, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import piece_shelf as P, wound_lessons as W
code = lambda t: re.findall(r'```rms\n(.*?)\n```', t, re.S)


class Pieces(unittest.TestCase):
    def test_lessons(self):
        rows = [[t['parts'][0]['text'] for t in json.loads(l)['contents']] for l in (ROOT / 'next_class/pieces_v1.jsonl').read_text(encoding='utf-8').splitlines()]; src = list(csv.DictReader((ROOT / 'next_class/pieces_v1_sources.csv').read_text(encoding='utf-8').splitlines()))
        self.assertEqual(len(rows), len(src)); raw = {n: W.squeeze(re.sub(r'/\*.*?\*/', ' ', W.tidy((ROOT / n).read_text(encoding='utf-8', errors='replace')), flags=re.S)) for n in {r['piece_from'] for r in src}}
        for i, ((q, a), r) in enumerate(zip(rows, src), 1):
            got = code(a)[0]; self.assertEqual(len(code(a)), 1, i); self.assertEqual(W.found(got if got.lstrip().startswith(('<', '/*', '#')) and r['form'] != 'piece' else f'<{P.KINDS[r["kind"]][1]}_GENERATION>\n{got}'), [], i)
            if r['form'] != 'piece':
                host = code(q)[0]; self.assertIsNone(re.search(P.LACKS[r['kind']], host), i)          # the map truly lacks it
                if r['form'] == 'whole':
                    left = W.squeeze(got)
                    for line in filter(str.strip, host.split('\n')): self.assertIn(W.squeeze(line), left, i)          # nothing of the map is lost
                continue
            for b in got.split('\n\n'):
                b = re.sub(r'^if REGICIDE\n|\nendif$|^<\w+>\n', '', b); self.assertIn(W.squeeze(b), raw[r['piece_from']], i)          # the piece is the real map's own

    def test_shelf(self):
        for f in (ROOT / 'pieces').glob('*.md'):
            for c in code(f.read_text(encoding='utf-8')): self.assertEqual(W.found(f'<{P.KINDS[f.stem][1]}_GENERATION>\n{c}'), [], f.name)


if __name__ == '__main__': unittest.main()
