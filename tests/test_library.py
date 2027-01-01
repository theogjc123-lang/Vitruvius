"""Run: python3 -m unittest tests.test_library"""
import json, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import helpers, library, make_library_notebook as maker, make_notebook, names_in_use


class Library(unittest.TestCase):
    def test_talk_gets_no_notes(self):
        for q in ('Hello, Vitruvius! How are you today?', 'I had a bad day at work.', 'thanks', 'good night'): self.assertEqual(library.look_up(q), '', q)

    def test_prices_and_sums_come_from_the_game_data(self):
        notes = library.look_up('What do 4 Mangonels cost, and how many blows does a Mangonel need for a House?')
        self.assertIn('4 × Mangonel = 640 wood and 540 gold', notes)
        from siege_lessons import blows
        d = library.things()
        for u, b, short in (('battering ram', 'castle', ('ram', 'castle')), ('siege ram', 'castle', ('siegeram', 'castle')), ('trebuchet', 'keep', ('treb', 'keep'))):
            v, w = d[u][2], d[b][2]
            self.assertEqual(-(-w['HP'] // library.damage(v, w)), blows(*short), (u, b))

    def test_invented_and_real_names(self):
        self.assertIn('`create_lava`: NOT in our tables', library.look_up('What does `create_lava` do?'))
        self.assertIn('xsRemoveUnit', library.look_up('What does xsKillUnit take?'))
        self.assertNotIn('NOT in our tables', library.look_up('Where does `set_gaia_object_only` go?'))

    def test_every_name_can_be_looked_up(self):
        for n, (_, text) in library.names().items(): self.assertTrue(library.is_real(n) or library.kind_of(n) is None, n)

    def test_good_scripts_are_not_accused(self):
        for f in list(ROOT.glob('per/*.per')) + list(ROOT.glob('projects/*/**/*.per')): self.assertEqual(library.per_faults(f.read_text(encoding='utf-8', errors='replace')), [], f)
        for f in ROOT.glob('projects/*/**/*.xs'): self.assertEqual(library.xs_faults(f.read_text(encoding='utf-8')), [], f)

    def test_faults_are_named(self):
        bad = 'Use `create_lava`.\n```rms\n<OBJECTS_GENERATION>\ncreate_object GOLD {\n land_percent 3\n number_of_objcts 4\n}\n```\n```per\n(defrule\n (can-trian archer)\n=>\n (train archer)\n)\n```\n```xs\nvoid a() { xsKillUnit(4); }\n```\nThere is no `create_terrain`.'
        found = '\n'.join(library.faults(bad))
        for word in ('create_lava', 'land_percent', 'number_of_objects', 'can-train', 'xsKillUnit', 'You deny `create_terrain`'): self.assertIn(word, found)

    def test_comparisons_and_open_ifs(self):
        found = '\n'.join(library.faults('```per\n(defrule\n (current-age-time 5 0)\n (game-time >= 300)\n=>\n (do-nothing)\n)\n```\n```rms\n<LAND_GENERATION>\nif TINY_MAP\nbase_terrain GRASS\n```'))
        self.assertIn('(current-age-time compareOp Value)', found); self.assertNotIn('game-time >=', found); self.assertIn('write `endif`', found)

    def test_keep_is_not_always_a_building(self):
        self.assertEqual(library.things_in('I keep losing to raids'), [])
        for q in ('How strong is a keep?', 'Price of 3 Keeps?', 'My rams reached a Keep.'): self.assertEqual(len(library.things_in(q)), 1, q)

    def test_all_numbers_of_a_name(self):
        notes = library.look_up('elite war elephant object id?')
        self.assertIn('object number 558', notes); self.assertIn('technology number 367', notes)

    def test_he_knows_the_game(self):
        for q, *facts in (('How fast does a Paladin move?', 'speed 1.35 tiles', 'armour 2 melee and 3 pierce', 'trained in 30 seconds', 'Franks'),
                          ('What bonuses do the Danes have?', 'Loot 25%', 'Jomsviking', 'do not have'), ('Which ship is the fastest?', 'Of all ships', 'highest first'),
                          ('Knight or Pikeman, who wins?', 'Knight against Pikeman: 10 damage a blow, so 6 blows'), ('how fast is a Trebuchet', 'when packed'), ('how long does a Town Center take', 'in 150 seconds')):
            for f in facts: self.assertIn(f, library.look_up(q), q)
        self.assertNotIn('own words', library.look_up('What did Caesar write of the Franks and the Danes?'))

    def test_a_stubborn_line_is_taken_out(self):
        bad = 'Here.\n```rms\n<TERRAIN_GENERATION>\ncreate_terrain FOREST {\n  number_of_objects 4\n  land_percent 9\n}\n```\nThe end.'
        got = library.reply(lambda m: bad, [], 'Write the terrain section of a forest map.')
        self.assertEqual(got['taken_out'], ['number_of_objects 4']); self.assertEqual(got['faults'], [])
        self.assertEqual(got['answer'], bad.replace('  number_of_objects 4\n', ''))

    def test_he_mends_and_the_best_attempt_is_kept(self):
        said = []
        def ask(messages):
            said.append(messages)
            return ['```per\n(defrule\n (can-trian archer)\n=>\n (trian archer)\n)\n```', '```per\n(defrule\n (can-trian archer)\n=>\n (train archer)\n)\n```', '```per\n(defrule\n (can-trian archer)\n=>\n (trian archer)\n)\n```'][len(said) - 1]
        got = library.reply(ask, [], 'Write an AI rule that trains archers.')
        self.assertEqual((got['mended'], len(got['faults']), len(said)), (2, 1, 3))
        self.assertIn('can-train', said[1][-1]['content'])
        self.assertEqual(library.reply(lambda m: 'Salve!', [], 'Hello!')['mended'], 0)

    def test_names_in_use_is_up_to_date(self):
        rows = (ROOT / 'knowledge/rms/names_in_use.csv').read_text(encoding='utf-8').splitlines()[1:]
        self.assertEqual([tuple(r.split(',')) for r in rows], [(n, str(c)) for n, c in names_in_use.survey()])

    def test_notebook(self):
        nb = json.loads((ROOT / 'colab/vitruvius.ipynb').read_text(encoding='utf-8'))
        self.assertEqual(nb, make_notebook.notebook(maker.CELLS))
        for c in nb['cells']:
            code = ''.join(c['source'])
            if c['cell_type'] == 'code' and '%%capture' not in code: compile(code.replace('    !git', '    pass #'), 'cell', 'exec')

    def test_compare(self):
        with tempfile.TemporaryDirectory() as d:
            for n in ('a', 'b'): (Path(d) / n).write_text('\n'.join(json.dumps({'id': q['id'], 'answer': 'No.', 'mended': 1, 'faults': []}) for q in helpers.questions()), encoding='utf-8')
            short = helpers.compare(Path(d) / 'r.md', 'T', [('A', Path(d) / 'a'), ('B', Path(d) / 'b'), ('missing', Path(d) / 'c')])
            self.assertIn('| | A | B |', short); self.assertIn('Sent back 1', (Path(d) / 'r.md').read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
