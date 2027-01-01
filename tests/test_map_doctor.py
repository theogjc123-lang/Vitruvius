"""The Map Doctor: he heals what is broken, leaves healthy maps alone, and counts rightly.    python3 tests/test_map_doctor.py"""
import contextlib, io, json, random, re, sys, tempfile, unittest, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import doctor, doctor_lessons, library, make_doctor_notebook as book, make_notebook, plan_lessons, survey
SICK, WELL = ((ROOT / f'examples/{n}.rms').read_text(encoding='utf-8') for n in ('The_Sick_River', 'The_Falling_River'))
squeeze = lambda t: re.sub(r'\s+', ' ', t).strip()
words = lambda t: sorted(w.text for w in doctor.lex(t)[0])
OWN = [c for l in (ROOT / 'training/whole_v1.jsonl').read_text(encoding='utf-8').splitlines() for _, c in library.FENCE.findall(json.loads(l)['contents'][-1]['parts'][0]['text']) if library.whole(c)]


class Doctor(unittest.TestCase):
    def test_the_sick_river_is_healed(self):
        got = doctor.mend(SICK); self.assertEqual(len(got['done']), 8); self.assertEqual(got['left'], [])
        self.assertEqual(words(got['text'].replace('rnd(3,5)', '4')), words(WELL))
        for line, what, _ in got['done']:          # the line that he names is the line in the file as it came
            name = re.search(r'`(GRAS2|set_scale_by_group|rnd\(3, 5\))`', what)
            if name: self.assertIn(name[1], SICK.split('\n')[line - 1])

    def test_healthy_maps_are_left_alone(self):
        for code in [WELL] + OWN:
            got = doctor.mend(code, tidy=True); self.assertEqual(got['text'], code); self.assertEqual([f for f in got['left'] if f.kind == 'broken'], [])

    def test_wounds_made_by_our_lessons(self):
        tried, healed = {}, {}
        for name, text in sorted(plan_lessons.distinct_maps(), key=lambda m: len(m[1]))[100:400:12]:
            p = plan_lessons.parts(text, random.Random('test' + name))
            if not p: continue
            code = doctor_lessons.script(p, list(p))
            if doctor.mend(code)['done']: continue
            for kind, bad, _, _, good in doctor_lessons.breaks(code, random.Random(name)):
                if kind == 'road': continue          # only the person knows the right ground
                got = doctor.mend(bad, tidy=kind == 'place'); tried[kind] = tried.get(kind, 0) + 1; healed[kind] = healed.get(kind, 0) + (words(got['text']) == words(code) or squeeze(good) in squeeze(got['text']))
        self.assertEqual(len(tried), 10); print(healed, 'of', tried)
        for k, n in tried.items(): self.assertGreaterEqual(healed[k] / n, .95, k)

    def test_he_does_not_guess_wildly(self):
        for word in ('max_distance_group_placement', 'set_everything_right'): self.assertEqual(doctor.alike(word, {'min_distance_group_placement', 'set_tight_grouping'}), '')
        self.assertEqual(doctor.alike('YURT9', {'yurt8'}), ''); self.assertEqual(doctor.alike('group_varience', {'group_variance'}), 'group_variance')
        got = doctor.mend('<OBJECTS_GENERATION>\ncreate_object GOLD {\n  number_of_objects 3\n  terrain_to_place_on ROAD\n}\n'); self.assertEqual(got['done'], []); self.assertEqual([f.kind for f in got['left']], ['broken'])
        self.assertEqual([f.kind for f in doctor.mend('#const MY_OWN 55\n<OBJECTS_GENERATION>\ncreate_object MY_OWN {\n  number_of_objects 3\n}\n')['left']], [])

    def test_the_game_is_played_as_written(self):
        text = '#const N 4\n<OBJECTS_GENERATION>\nif TINY_MAP\n#define SMALLISH\nelseif MEDIUM_MAP\nendif\nif SMALLISH create_object GOLD\nelse create_object STONE\nendif\n{\n  number_of_objects (N * 2 + 1)\n  number_of_groups 2\n  set_place_for_every_player\n}\n'
        for size, thing in (('TINY_MAP', 'GOLD'), ('MEDIUM_MAP', 'STONE')):
            o = survey.play(text.replace('(N * 2 + 1)', '(N * 2 + 1)'), size, 4)[0][-1]; self.assertEqual((o.args, survey.amount(o, size, 4)), ([thing], (18, 18)))
        lot = '<OBJECTS_GENERATION>\nstart_random\npercent_chance 50\ncreate_object GOLD {\n  number_of_objects 3\n  set_place_for_every_player\n}\npercent_chance 50\ncreate_object GOLD {\n  number_of_objects 9\n  set_place_for_every_player\n}\nend_random\n'
        self.assertEqual(survey.even(lot)[0][0][:2], ('gold mines', '3 to 9'))

    def test_what_is_fair(self):
        rows, said = survey.even(WELL); self.assertEqual(dict((a, b) for a, b, _ in rows)['gold mines'], '7'); self.assertFalse([w for v, w in said if v in ('uneven', 'missing')])
        talk = lambda text: ' '.join(w for _, w in survey.even(text)[1])
        self.assertIn('group_variance', talk(WELL.replace('number_of_objects 7', 'number_of_objects 7\n  group_variance 2', 1))); self.assertIn('enable_balanced_elevation', talk(WELL.replace('enable_balanced_elevation', '')))
        self.assertNotIn('random place', talk(WELL.replace('direct_placement', 'random_placement')))          # it is the usual circle
        self.assertIn('gold', talk(re.sub(r'create_object GOLD \{.*?\}', '', WELL, flags=re.S)))

    def test_a_visit(self):
        with tempfile.TemporaryDirectory() as d:
            report, files = survey.consult(SICK, d, 'river'); self.assertEqual({f.name for f in files}, {'river_mended.rms', 'river_sketch.png', 'river_report.md'}); self.assertTrue(all(f.stat().st_size for f in files)); self.assertIn('not played', report); self.assertNotIn(library.SEAL, files[0].read_text())
            report, files = survey.consult(WELL, d, 'well'); self.assertIn('nothing broken', report); self.assertEqual(len(files), 2); self.assertEqual(survey.consult('Hello there', d)[1], [])

    def test_files_of_all_kinds(self):
        box = io.BytesIO()
        with zipfile.ZipFile(box, 'w') as z: z.writestr('a/b.rms', WELL)
        for data in (WELL.encode(), WELL.encode('utf-8-sig'), WELL.encode('utf-16'), box.getvalue()): self.assertEqual(survey.read_file(data), WELL)
        self.assertEqual(survey.read_file('caf\xe9'.encode('cp1252')), 'caf\xe9'); self.assertEqual(doctor.mend(WELL.replace('\n', '\r\n'))['done'], [])

    def test_the_notebook(self):
        made = json.loads((ROOT / 'colab/doctor.ipynb').read_text(encoding='utf-8')); self.assertEqual([''.join(c['source']) for c in made['cells']], [t for _, t in book.CELLS]); self.assertNotIn('accelerator', made['metadata'])
        compile(book.CELLS[2][1].replace('!git', 'pass #'), 'cell', 'exec')


if __name__ == '__main__': unittest.main()
