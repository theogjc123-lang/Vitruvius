"""Run with the Python that has AoE2ScenarioParser and pillow: python -m unittest tests/test_projects_from_lessons.py
Takes the files out of each project lesson, puts them in an empty folder and builds them, as a reader would."""
import json, re, subprocess, sys, tempfile, unittest, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
TALKS = [json.loads(l)['contents'] for l in (ROOT / 'training/projects_v1.jsonl').read_text(encoding='utf-8').splitlines()]
ANSWERS = [t['parts'][0]['text'] for talk in TALKS for t in talk if t['role'] == 'model']


class FromLessons(unittest.TestCase):
    def test_every_answer_builds(self):
        self.assertEqual(len(ANSWERS), 13)
        for answer in ANSWERS:
            files = re.findall(r'^## `([^`]+)`\n````\w+\n(.*?)\n````$', answer, re.S | re.M)
            with self.subTest(files[0][0]), tempfile.TemporaryDirectory() as d:
                for name, body in files:
                    f = Path(d) / name; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(body + '\n', encoding='utf-8')
                r = subprocess.run([sys.executable, '-W', 'ignore', 'build.py'], cwd=d, capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, r.stderr[-800:])
                made = [p for p in (Path(d) / 'out').rglob('*') if p.suffix in ('.aoe2scenario', '.zip')]
                self.assertEqual(len(made), 1); self.assertGreater(made[0].stat().st_size, 1000)


if __name__ == '__main__': unittest.main()
