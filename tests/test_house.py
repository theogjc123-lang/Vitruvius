"""python tests/test_house.py
The house in order: the numbers in the papers are the real ones, every file of new lessons names its sources, and the folders that Septimus uses have not been touched. Three of these ideas came from Copilot."""
import csv, json, re, subprocess, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts')]
import lesson_status as S
read = lambda p: (ROOT / p).read_text(encoding='utf-8')
OLD = sum(S.count(p) for p in (ROOT / 'training').glob('*.jsonl')); NEW = sum(S.count(p) for p in S.teaching())


class House(unittest.TestCase):
    def test_the_papers_tell_the_real_numbers(self):
        h = read('process/HANDOFF.md')
        for what, n in (('| `training/` | {} |', OLD), ('| `next_class/` | {} |', NEW), ('| **Together** | **{}** |', OLD + NEW)): self.assertIn(what.format(f'{n:,}'), h)
        self.assertIn(f'All {OLD + NEW:,} lessons', read('reading/README.md'), 'run scripts/make_reading_copy.py')
        self.assertIn(f"all {len(list((ROOT / 'tests').glob('test_*.py'))) - (ROOT / 'tests/test_italy.py').exists()} test files", h)
        self.assertIn(f'There are {OLD + NEW:,} lessons: {OLD:,} in `training/` (frozen) and {NEW:,} in `next_class/`', read('process/COPILOT_HANDOFF.md'))

    def test_every_file_of_new_lessons_has_its_sources_line_by_line(self):
        for p in S.teaching():
            src = p.with_name(f'{p.stem}_sources.csv'); self.assertTrue(src.exists(), p.name); r = list(csv.DictReader(src.open(encoding='utf-8')))
            self.assertEqual([int(x['line']) for x in r], list(range(1, S.count(p) + 1)), p.name); self.assertTrue(all(any((v or '').strip() for k, v in x.items() if k != 'line') for x in r), p.name)

    def test_every_new_lesson_is_a_proper_conversation(self):
        for p in S.teaching():
            for i, l in enumerate(p.open(encoding='utf-8'), 1):
                t = json.loads(l)['contents']; self.assertEqual([x['role'] for x in t], ['user', 'model'] * (len(t) // 2), (p.name, i)); self.assertTrue(t and all(x['parts'][0]['text'].strip() for x in t), (p.name, i))

    def test_the_status_list_is_up_to_date(self):
        self.assertEqual(list(csv.reader((S.NEXT / 'STATUS.csv').open(encoding='utf-8'))), [S.HEAD] + S.rows(), 'run scripts/lesson_status.py')

    def test_what_septimus_uses_is_untouched(self):
        """next_class/FROZEN.csv holds git's fingerprint of each folder. Delete this test and that file when Septimus is done"""
        git = lambda *a: subprocess.run(['git', '-C', str(ROOT), *a], capture_output=True, text=True, check=True).stdout.strip()
        for r in csv.DictReader((S.NEXT / 'FROZEN.csv').open(encoding='utf-8')):
            self.assertEqual(git('rev-parse', f"HEAD:{r['folder']}"), r['fingerprint'], r['folder']); self.assertEqual(git('status', '--porcelain', '--', r['folder']), '', r['folder'])


if __name__ == '__main__': unittest.main()
