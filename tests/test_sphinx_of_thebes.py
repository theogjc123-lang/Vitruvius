"""Run with the Python that has AoE2ScenarioParser: python -m unittest tests/test_sphinx_of_thebes.py   (needs g++)
Plays both versions outside the game, and gives the riddle list the mistakes that people make in it."""
import re, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'projects/sphinx_of_thebes'; OLD = P / 'first_version'
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'tests')]
import check_project
from scenario_game import Game, E


def play(folder, wise, seed=1):
    """`wise(n)` says whether the n-th riddle is answered rightly. Returns the game and the riddles asked."""
    g = Game(folder, 'sphinxTick', seed); stand = [0]; g.places = lambda c: stand[0] > 0 and c.area_x1 == {1: 11, 2: 19, 3: 27}[stand[0]]; asked = []
    while g.winner is None and g.now < 600:
        g.second(); now = g['ASK']
        if now and (not asked or asked[-1] != now): asked.append(now); stand[0] = g['CORRECT'] if wise(len(asked)) else g['CORRECT'] % 3 + 1
    return g, asked


@unittest.skipUnless(shutil.which('g++'), 'needs g++')
class Sphinx(unittest.TestCase):
    def test_links(self):
        for f in (P, OLD): self.assertEqual(check_project.check(f)[0], [])

    def test_wise_foolish_and_between(self):
        for f in (P, OLD):
            g, asked = play(f, lambda n: True); self.assertEqual((g.winner, len(asked), g['RIGHT'], g['LIVES']), (1, 5, 5, 3)); self.assertEqual(g.times('Wrong'), [])
            g, asked = play(f, lambda n: False); self.assertEqual((g.winner, len(asked), g['RIGHT'], g['LIVES']), (2, 3, 0, 0)); self.assertEqual(len(g.times('Wrong')), 3)
            g, asked = play(f, lambda n: n not in (2, 4)); self.assertEqual((g.winner, len(asked), g['LIVES']), (1, 7, 1))       # the most that can be asked

    def test_no_riddle_twice_and_every_riddle_comes(self):
        first = set()
        for seed in range(60):
            g, asked = play(P, lambda n: n not in (2, 4), seed); self.assertEqual(len(set(asked)), 7); self.assertEqual(g.faults.value, 0); first |= set(asked[:1])
        self.assertEqual(first, set(range(1, 9)))

    def test_time_and_standing_nowhere(self):
        g = Game(P, 'sphinxTick')
        while g.winner is None: g.second()
        self.assertEqual(g.winner, 2); self.assertEqual(g.times('Riddle')[0], 6); self.assertEqual(g.times('Wrong')[0], 36)

    def test_both_versions_ask_the_same_and_the_answers_are_right(self):
        def riddles(f):
            out = {}
            for t in Game(f, 'sphinxTick').triggers:
                if not re.fullmatch(r'Riddle \d+', t.name): continue
                lines = next(e.message for e in t.effects if e.effect_type == E.DISPLAY_INSTRUCTIONS).split('\n'); right = next(e.quantity for e in t.effects if e.effect_type == E.CHANGE_VARIABLE)
                out[lines[0]] = (lines[right][3:], sorted(l[3:] for l in lines[1:4])); squares.add(right)
            return out
        squares = set(); self.assertEqual(riddles(P), riddles(OLD)); self.assertEqual(len(riddles(P)), 8); self.assertEqual(squares, {1, 2, 3})

    def build(self, change):
        with tempfile.TemporaryDirectory() as d:
            for f in ('build.py', 'sphinx.xs', 'riddles.csv'): shutil.copy(P / f, d)
            f = Path(d) / 'riddles.csv'; f.write_bytes(change(f.read_text())); r = subprocess.run([sys.executable, '-W', 'ignore', 'build.py'], cwd=d, capture_output=True, text=True); return r.returncode, r.stdout + r.stderr

    def test_mistakes_in_the_list_are_named(self):
        cut = lambda t, n: '\n'.join(t.split('\n')[:n]) + '\n'
        for change, words in ((lambda t: t.replace('"I eat and I grow. Give me drink, and I die. What am I?"', 'I eat and I grow. Give me drink, and I die. What am I?').encode(), 'line 7: needs a riddle'),
                              (lambda t: t.replace('Man,A lame horse,The sun', 'Man,man,The sun').encode(), 'line 2: two answers'), (lambda t: cut(t, 6).encode(), 'only 5 good riddles'),
                              (lambda t: (t + t.split('\n')[2] + '\n').encode(), 'line 10: this riddle is in the list twice'), (lambda t: t.replace('An echo', 'Un écho').encode('cp1252'), 'CSV UTF-8')):
            with self.subTest(words): code, said = self.build(change); self.assertNotEqual(code, 0); self.assertIn(words, said)

    def test_spreadsheets_of_every_country(self):
        more = 'What has roots as nobody sees?,A mountain,A tooth,A lie\n\n'
        code, said = self.build(lambda t: ('\ufeff' + t + more).replace('\n', '\r\n').encode()); self.assertEqual(code, 0, said); self.assertIn('9 riddles', said)
        import csv, io
        def semicolons(t): o = io.StringIO(); csv.writer(o, delimiter=';').writerows(csv.reader(t.splitlines())); return o.getvalue().encode()
        code, said = self.build(semicolons); self.assertEqual(code, 0, said); self.assertIn('8 riddles', said)


if __name__ == '__main__': unittest.main()
