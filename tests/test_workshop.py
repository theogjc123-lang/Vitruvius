"""The workshop: a map built in parts. A pretended Vitruvius answers, sometimes badly."""
import json, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import library, make_notebook, make_workshop_notebook as maker, workshop as W

GOOD = {**W.SPARE, 'far': W.SPARE['far'] + ''.join(f'\ncreate_object {x} {{\n  number_of_objects 4\n  set_gaia_object_only\n  min_distance_to_players 30\n}}' for x in ('GOLD', 'STONE')), 'heights': '<ELEVATION_GENERATION>\ncreate_elevation 4 {\n  base_terrain GRASS\n  number_of_tiles 900\n  number_of_clumps 10\n}',
        'ground': '<TERRAIN_GENERATION>\ncreate_terrain DIRT {\n  base_terrain GRASS\n  land_percent 5\n  number_of_clumps 9\n}',
        'roads': '<CONNECTION_GENERATION>\ncreate_connect_all_players_land {\n  replace_terrain WATER SHALLOW\n}', 'wild': '<OBJECTS_GENERATION>\ncreate_object WOLF {\n  number_of_objects 3\n  set_gaia_object_only\n  min_distance_to_players 30\n}'}
KEY = {j[3][:40]: j[0] for j in W.JOBS}


def pretend(change=lambda key, n, code: f'```rms\n{code}\n```'):
    asked = []
    def ask(messages):
        q = next(m['content'] for m in messages if m['role'] == 'user')
        if 'Write no script yet' in q: return '\n'.join(f'- **{k}**: {v}' for k, v in list(W.SAMPLES.values())[0].items() if k != 'Ground') + '\nGround: 1'
        key = next(k for t, k in KEY.items() if t in q); asked.append(key)
        return change(key, asked.count(key), GOOD[key])
    ask.asked = asked; return ask


class Workshop(unittest.TestCase):
    def make(self, ask, **more):
        with tempfile.TemporaryDirectory() as d: return W.build(ask, 'a test', W.make_plan(ask, 'a test'), Path(d) / 'm', say=lambda s: None, **more)

    def test_plan(self):
        plan = W.make_plan(pretend(), 'a test')
        self.assertEqual(list(plan), W.PLAN); self.assertEqual(plan['Lands'], list(W.SAMPLES.values())[0]['Lands']); self.assertEqual(plan['Ground'], W.ORDINARY['Ground'])     # "1" is no plan
        self.assertEqual(W.make_plan(lambda m: 'I would rather not.', 'x'), {k: W.ORDINARY[k] for k in W.PLAN})

    def test_the_nearest_sample(self):
        for plan in W.SAMPLES.values(): self.assertEqual(list(plan), W.PLAN)
        got = [list(W.SAMPLES.values())[W.nearest_sample(w)]['Theme'] for w in ('Make it feel like the crossing of the Rubicon, with a ford', 'a winter map with ice', 'whatever you like')]
        self.assertEqual(got, ['Two countries divided by a river, with a few fords', 'A frozen valley where wood is plentiful and gold is not', 'An open plain for quick battles'])

    def test_good_parts_are_joined(self):
        made = self.make(pretend())
        self.assertEqual((made['faults'], made['notes']), ([], [])); self.assertEqual(made['count']['connections'], 1)
        self.assertEqual([made['code'].count(f'<{s}>') for s in ('PLAYER_SETUP', 'LAND_GENERATION', 'TERRAIN_GENERATION', 'OBJECTS_GENERATION')], [1] * 4)

    def test_two_versions(self):
        made = self.make(pretend(lambda key, n, code: f'```rms\n{code if n == 1 else code.replace("GRASS", "GRASS", 1).replace("FOREST {", "PINE_FOREST {").replace("DIRT {", "DIRT2 {").replace("WOLF", "JAGUAR")}\n```'), versions=2)
        self.assertGreaterEqual(made['count']['parts with two versions'], 3); self.assertEqual(made['faults'], [])
        self.assertEqual(made['code'].count('start_random'), made['code'].count('end_random'))

    def test_a_poor_builder_still_leaves_a_sound_map(self):
        for bad in (lambda *a: '', lambda *a: 'I cannot.', lambda key, n, code: '```rms\n<OBJECTS_GENERATION>\ncreate_volcano { big_boom 4 }\n```',
                    lambda key, n, code: f'```rms\n{code.replace("land_percent", "land_prcent")}\ncreate_object GOLD {{\n  {W.EACH}\n  max_distance_to_players 9\n}}\n```'):
            made = self.make(pretend(bad))
            self.assertEqual(made['faults'], []); self.assertTrue(made['notes'])
            for word in ('TOWN_CENTER', 'VILLAGER', 'base_terrain', 'GOLD'): self.assertIn(word, made['code'])

    def test_he_mends(self):
        made = self.make(pretend(lambda key, n, code: f'```rms\n{code.replace("GRASS", "GRAS", 1) if n == 1 else code}\n```'))
        self.assertEqual((made['faults'], made['notes']), ([], [])); self.assertEqual(made['parts']['lands']['mended'], 1)

    def test_what_a_part_must_not_do(self):
        job = {j[0]: j for j in W.JOBS}; before = W.SPARE['lands']
        said = lambda key, code: ' '.join(W.part_faults(job[key], code, before))
        self.assertIn('no DESERT on this map', said('ground', '<TERRAIN_GENERATION>\ncreate_terrain DIRT {\n  base_terrain DESERT\n  land_percent 5\n}'))
        self.assertIn('no land of this map', said('far', '<OBJECTS_GENERATION>\ncreate_object RELIC {\n  place_on_specific_land_id 11\n}'))
        self.assertIn('already written', said('wild', W.SPARE['town'])); self.assertIn('exclude each other', said('players', '<PLAYER_SETUP>\nrandom_placement\ngrouped_by_team'))
        self.assertEqual(W.cut('Here:\n```rms\n<PLAYER_SETUP>\nrandom_placement\n<LAND_GENERATION>\nbase_terrain GRASS\n```', 'LAND_GENERATION'), '<LAND_GENERATION>\nbase_terrain GRASS')

    def test_he_is_held_to_his_plan(self):
        plan = {**W.ORDINARY, 'Theme': 'Two islands', 'Players': 'grouped by team', 'Town': 'one Town Center and 4 sheep', 'Near resources': '7 gold'}
        said = lambda key, code: ' '.join(W.against_plan(key, code, plan))
        self.assertIn('base_terrain WATER', said('lands', W.SPARE['lands'])); self.assertEqual(said('town', W.SPARE['town']), ''); self.assertEqual(said('near', W.SPARE['near']), '')
        lands = said('lands', '<LAND_GENERATION>\nbase_terrain WATER\ncreate_land {\n  terrain_type SHALLOW\n  land_percent 100\n  land_id 11\n}')
        self.assertIn('swallows', lands); self.assertEqual('land_position' in lands, 'middle' in plan['Lands'])
        self.assertIn('own land', said('far', '<OBJECTS_GENERATION>\ncreate_object GOLD {\n  place_on_specific_land_id 11\n  max_distance_to_players 20\n}'))
        self.assertIn('6 hills', ' '.join(W.against_plan('heights', GOOD['heights'], {**plan, 'Heights': 'six gentle hills'}))); self.assertEqual(W.against_plan('heights', GOOD['heights'], {**plan, 'Heights': 'ten steep hills'}), [])
        far = {**plan, 'Far resources': 'two gold mines for each player and 5 relics'}
        self.assertIn('create_object GOLD', ' '.join(W.against_plan('far', W.SPARE['far'], far))); self.assertEqual(W.against_plan('far', GOOD['far'], far), [])
        self.assertIn('4 sheep', said('town', W.SPARE['town'].replace('  number_of_objects 4\n', ''))); self.assertIn('far from the towns', said('far', '<OBJECTS_GENERATION>\ncreate_object GOLD {\n  min_distance_to_players 10\n}'))
        self.assertIn('nothing on this map defines', ' '.join(W.part_faults(W.JOBS[9], GOOD['wild'].replace('  min_dis', '  if FRONT_GOLD\n  endif\n  min_dis'), ''))); self.assertNotIn('defines', ' '.join(W.part_faults(W.JOBS[9], GOOD['wild'].replace('  min_dis', '  if TINY_MAP\n  endif\n  min_dis'), '')))
        self.assertIn('land_position 50 50', W.cut('```rms\n<LAND_GENERATION>\nland_position 50, 50\n```', 'LAND_GENERATION'))
        self.assertEqual(W.cut('```rms\n<PLAYER_SETUP>\nrandom_placement\ngrouped_by_team\n```', 'PLAYER_SETUP', 'grouped by team'), '<PLAYER_SETUP>\ngrouped_by_team')
        ask = pretend(lambda key, n, code: '' if key in ('lands', 'players') else f'```rms\n{code}\n```')
        with tempfile.TemporaryDirectory() as d: made = W.build(ask, 'w', plan, Path(d) / 'm', say=lambda s: None)
        self.assertIn('base_terrain WATER', made['code']); self.assertIn('grouped_by_team', made['code'])

    def test_it_goes_on_where_it_stopped(self):
        with tempfile.TemporaryDirectory() as d:
            ask = pretend(); plan = W.make_plan(ask, 'w'); room = W.room_for(d, 'w', plan)
            def stops(messages):
                if len(ask.asked) == 4: raise KeyboardInterrupt
                return ask(messages)
            with self.assertRaises(KeyboardInterrupt): W.build(stops, 'w', plan, room, say=lambda s: None)
            self.assertEqual(W.room_for(d, 'w', plan), room); again = pretend(); W.build(again, 'w', plan, room, say=lambda s: None)
            self.assertEqual(len(again.asked), 6); self.assertNotEqual(W.room_for(d, 'w', {**plan, 'Lands': 'another thing'}), room)

    def test_examples_and_spares(self):
        before = ''
        for n, job in enumerate(W.JOBS, 1):
            q = W.part_question(n, job, 'islands', W.ORDINARY, before); self.assertTrue('Examples from real maps' in q or job[0] == 'players'); self.assertLess(len(q), 7000)
            if job[0] in W.SPARE: self.assertEqual(W.part_faults(job, W.SPARE[job[0]], before), []); before += '\n' + W.SPARE[job[0]]

    def test_notebook(self):
        self.assertEqual(json.loads((ROOT / 'colab/workshop.ipynb').read_text(encoding='utf-8')), make_notebook.notebook(maker.CELLS))
        for kind, text in maker.CELLS:
            if kind == 'code' and '%%capture' not in text: compile(text.replace('!git', 'pass #'), 'cell', 'exec')


if __name__ == '__main__': unittest.main()
