"""Good sense: the checks, held against every real script we have, and the lessons made with them."""
import json, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import library, make_notebook, make_fourth_notebook as fourth

rms = lambda block: f'```rms\n<OBJECTS_GENERATION>\n{block}\n```'
talks = lambda name: [[t['parts'][0]['text'] for t in json.loads(l)['contents']] for l in (ROOT / f'training/{name}.jsonl').read_text(encoding='utf-8').splitlines()]


class Sense(unittest.TestCase):
    def test_real_scripts_are_left_in_peace(self):
        remarks = [(f.name, x) for kind in ('rms', 'per', 'xs') for f in ROOT.rglob(f'*.{kind}') if f.name != 'The_Sick_River.rms' and 'single_maps' not in f.parts for x in library.sense(kind, f.read_text(encoding='utf-8', errors='replace'))]
        self.assertLessEqual(len(remarks), 4, remarks)

    def test_what_it_sees(self):
        town = 'create_object TOWN_CENTER {\n  set_place_for_every_player\n  max_distance_to_players 0\n  number_of_objects 3\n}'
        rule = lambda name, wait, body: f'```xs\nrule {name}\n    active\n    minInterval {wait}\n{{\n{body}\n}}\n```'
        for answer, word in ((rms(town), '3 Town Centers'), (rms('create_object GOLD {\n  set_place_for_every_player\n  max_distance_to_players 9\n}'), 'set_gaia_object_only'),
                             (rms('create_object RELIC {\n  min_distance_to_players 30\n  max_distance_to_players 20\n}'), 'no place that fits'),
                             ('```rms\n<PLAYER_SETUP>\neffect_amount GAIA_SET_ATTRIBUTE WALL ATTR_HITPOINTS 1080\n```', 'changes nothing'),
                             ('```rms\n<OBJECTS_GENERATION>\ncreate_object VILLAGER\n```', 'whose it is'),
                             (rule('tell', 1, '    xsChatData("Minutes: %d", 3);'), 'every second'),
                             ('```per\n(defrule\n\t(current-age >= feudal-age)\n=>\n\t(chat-to-allies "Ho")\n)\n```', 'disable-self'),
                             ('```per\n(defrule\n\t(wood-amount > 200)\n=>\n\t(build barracks)\n)\n```', 'can-build barracks'),
                             ('```per\n(defrule\n\t(unit-count < 5)\n\t(unit-count >= 9)\n=>\n\t(attack-now)\n)\n```', 'never fire'),
                             ('I have tested it in the game.', 'cannot run the game'), ('Yes. I ran it twice, and it works.', 'cannot run the game'), ('I have run the maps through the preview mode of the editor.', 'cannot run the game'), ('Train more archers and build better walls. ' * 3, 'three times'), ('I am not a program, so I can be wrong.', 'you are one')):
            self.assertTrue(any(word in f for f in library.faults(answer)), (answer, library.faults(answer)))
        for answer, question in ((rms(town), 'Give every player three Town Centers.'), (rule('tell', 60, '    xsChatData("Minutes: %d", 3);'), ''), (rule('tell', 1, '    if (xsGetGameTime() > 60) xsChatData("Now");'), ''),
                                 ('I have not tested it.', ''), ('If I had tested it, I would say so.', ''), ('I cannot say that I ran it.', '')):
            self.assertEqual(library.faults(answer, question), [], answer)

    def test_play_is_answered_with_advice(self):
        notes = library.look_up('His walls are too strong for me. What should I do?')
        self.assertIn('no script', notes); self.assertNotIn('```', notes)
        self.assertIn('Battering Ram 9', notes); self.assertIn('Skirmisher (6 blows for one Archer', library.look_up('My enemy always beats me with archers. What do I do?'))
        self.assertNotIn('no script', library.look_up('Make a map where nobody can beat the walls.'))
        self.assertTrue(library.faults('```rms\n<PLAYER_SETUP>\neffect_amount GAIA_SET_ATTRIBUTE WALL ATTR_HITPOINTS 500\n```', 'Make the walls of my map weaker for my players: their walls are too good.'))

    def test_he_stops_when_he_goes_in_circles(self):
        a = 'Build a Mangonel, for it breaks archers well. If you have a castle, build another Mangonel too. '
        self.assertEqual(library.once('Listen to me. ' + a * 4), 'Listen to me. ' + a.strip()); self.assertEqual(library.once(a), a)
        code = '```per\n' + '(train archer-line) ; one more archer for us\n' * 5 + '```'; self.assertEqual(library.once(code), code)

    def test_lessons(self):
        for q, a in talks('sense_v1') + talks('sense_v2'): self.assertEqual(library.faults(a, q), [], q)
        broken = [t for t in talks('sense_v2') if not t[1].startswith('For each player')]
        for q, _ in broken: self.assertEqual(len(library.faults(q, asked=True)), 1, q)
        self.assertGreater(len(broken), 40)

    def test_notebook(self):
        self.assertEqual(json.loads((ROOT / 'colab/fourth_run.ipynb').read_text(encoding='utf-8')), make_notebook.notebook(fourth.CELLS))
        for kind, text in fourth.CELLS:
            if kind == 'code' and '%%capture' not in text: compile(text.replace('!git', 'pass #'), 'cell', 'exec')
            if kind == 'code': self.assertNotIn('Vitruvius/third_run', text)


if __name__ == '__main__': unittest.main()
