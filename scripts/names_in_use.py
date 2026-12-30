"""Write knowledge/rms/names_in_use.csv: names of objects and terrains that our tables lack, but that many real maps use undefined.

    python3 scripts/names_in_use.py
A name counts once for each different map that uses it without a #const or #define of its own. Being used by many does not
prove that the game knows it; the checker in colab/library.py only takes it as a reason not to accuse."""
import collections, csv, hashlib, re
from pathlib import Path
import check_rms

ROOT = Path(__file__).resolve().parent.parent


def survey(least=5):
    count, seen = collections.Counter(), set()
    commands, names = check_rms.load_commands(), check_rms.load_names()
    for f in sorted((ROOT / 'rms').rglob('*')):
        if f.suffix.lower() not in ('.rms', '.rms2', '.inc', '.txt') or not f.is_file(): continue
        text = f.read_text(encoding='utf-8', errors='replace')
        mark = hashlib.sha1(re.sub(r'\s+', ' ', text).encode()).digest()
        if mark in seen: continue
        seen.add(mark)
        used = {m.split()[0] for level, _, m in check_rms.check(text, commands, names) if level == 'name' and '(used by' in m}
        count.update(w for w in used if re.fullmatch(r'[A-Z][A-Z0-9_]+', w))
    return sorted(((n, c) for n, c in count.items() if c >= least), key=lambda x: (-x[1], x[0]))


if __name__ == '__main__':
    found = survey()
    with open(ROOT / 'knowledge/rms/names_in_use.csv', 'w', encoding='utf-8', newline='') as out:
        csv.writer(out, lineterminator='\n').writerows([('name', 'maps'), *found])
    print(len(found), 'names')
