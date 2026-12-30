"""Run with the Python that has AoE2ScenarioParser: python -m unittest tests/test_check_project.py
Builds the example project, then breaks one link at a time and expects each to be caught."""
import shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import check_project

BREAKS = {
    'variable number differs': ('forum.xs', 'VAR_GOTH_SCORE = 3', 'VAR_GOTH_SCORE = 2', True, 'variable GOTH_SCORE'),
    'xs edited, not rebuilt': ('forum.xs', 'GAP_STEP = 5', 'GAP_STEP = 9', False, 'older copy'),
    'invented strategic number': ('Forum Goths.per', 'sn-number-attack-groups', 'sn-wall-build-priority', True, 'sn-wall-build-priority'),
    'invented AI command': ('Forum Goths.per', '(disable-self)', '(stand-still)', True, 'stand-still'),
    'scoreboard names a missing value': ('build.py', '<GOTH_SCORE>', '<GOTH_POINTS>', True, 'GOTH_POINTS'),
    'direct call with a value': ('build.py', 'message="void _forumTick() {\\n    forumTick();\\n}"', 'message="forumTick();"); tick.new_effect.script_call(message="xsChatData(1);"', True, None),
    'trigger calls a missing function': ('build.py', '    forumTick();', '    forumTock();', True, None)}


class Project(unittest.TestCase):
    def run_with(self, change=None):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'p'; shutil.copytree(ROOT / 'projects/hold_the_forum', p)
            build = lambda: subprocess.run([sys.executable, 'build.py'], cwd=p, capture_output=True, text=True)
            if change:
                name, old, new, rebuild, _ = change; text = (p / name).read_text(); self.assertIn(old, text)
                if not rebuild: build()
                (p / name).write_text(text.replace(old, new, 1))
                if not rebuild: return check_project.check(p)[0]
            r = build()
            if r.returncode: return ['build stopped: ' + r.stderr.strip().splitlines()[-1]]
            return check_project.check(p)[0]

    def test_sound(self): self.assertEqual(self.run_with(), [])

    def test_breaks_are_caught(self):
        for title, change in BREAKS.items():
            with self.subTest(title):
                found = self.run_with(change); print(f'{title}: {found[:1]}')
                self.assertTrue(found)
                if change[4]: self.assertIn(change[4], ' '.join(found))


if __name__ == '__main__': unittest.main()
