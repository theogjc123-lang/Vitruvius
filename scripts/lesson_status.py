"""What has been checked about each file of new lessons. Writes next_class/STATUS.csv
python3 scripts/lesson_status.py
checker: the script that writes the lessons, or their test, calls our checkers for .rms, .per or whole projects. 'no' means only that; many scripts have proofs of their own, told at their head. tests: the test file that reads the lessons, if any.
played in the game: only what the owner has reported. Add a name to PLAYED when that happens, never on a guess."""
import csv, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; NEXT = ROOT / 'next_class'
PLAYED = {}       # lesson file: what was played, by whom, when
HEAD = ['file', 'lessons', 'source list', 'written by', 'checker', 'tests', 'played in the game']
count = lambda p: sum(1 for l in p.open(encoding='utf-8') if l.strip())
def teaching(): return sorted(p for p in NEXT.glob('*.jsonl') if not p.name.startswith('exam_'))
def rows():
    out = []
    for p in teaching():
        name = re.compile(rf'(?<!\w){p.stem}(?!\w)'); has = lambda d, pat, skip=(): [q for q in sorted((ROOT / d).glob(pat)) if q.name not in skip and name.search(q.read_text(encoding='utf-8'))]
        made = has('scripts', '*.py', ('make_reading_copy.py', 'lesson_status.py', 'growth_store.py')); tests = has('tests', 'test_*.py', ('test_house.py',))
        check = any(re.search(r'check_(rms|per|project)|\bchecked\(', q.read_text(encoding='utf-8')) for q in made + tests)
        src = NEXT / f'{p.stem}_sources.csv'; out.append([p.name, str(count(p)), src.name if src.exists() else 'none', ' '.join(q.name for q in made) or 'unknown', 'yes' if check else 'no', ' '.join(q.name for q in tests) or 'none', PLAYED.get(p.name, 'no')])
    return out
if __name__ == '__main__':
    R = rows()
    with (NEXT / 'STATUS.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(HEAD); w.writerows(R)
    for r in R: print(' | '.join(r))
