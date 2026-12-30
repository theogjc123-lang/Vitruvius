"""Read every distinct .rms in the given folders and record which commands real scripts use.

Usage: python3 scripts/survey_rms.py OUT_DIR FOLDER [...]
Writes commands_in_use.csv (known commands, with counts) and words_not_in_table.csv
(words the command table does not have, for a person to look at).
"""
import collections, csv, hashlib, multiprocessing, re, sys, zipfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_rms as chk
CMD, NAMES = chk.load_commands(), chk.load_names()


def survey(job):
    path, text = job
    toks, _ = chk.tokenise(text); used, section, block, command, i = set(), None, None, None, 0
    while i < len(toks):
        w = toks[i].text; i += 1
        if re.fullmatch(r'<[A-Z_]+>', w): section = w[1:-1]
        elif w == '{': block = command
        elif w == '}': block = None
        elif w in chk.GLOBAL: used.add((w, 'anywhere')); i += chk.GLOBAL[w]
        elif w in CMD:
            used.add((w, block or section or 'before any section'))
            if not block: command = w
    return path, used, chk.check(text, CMD, NAMES)


if __name__ == '__main__':
    jobs, seen = [], set()
    for d in sys.argv[2:]:
        for p in sorted(Path(d).rglob('*')):
            if p.suffix.lower() not in ('.rms', '.rms2') or not p.is_file() or zipfile.is_zipfile(p): continue
            b = p.read_bytes(); h = hashlib.sha256(b).digest()
            if h not in seen: seen.add(h); jobs.append((str(p), b.decode('utf-8', 'replace')))
    with multiprocessing.Pool() as pool: results = pool.map(survey, jobs, 8)
    use, other, eg, clean = collections.Counter(), collections.Counter(), {}, 0
    for path, used, found in results:
        for k in used: use[k] += 1; eg.setdefault(k, path)
        clean += not [f for f in found if f[0] == 'error']
        for w in {m for l, _, m in found if l == 'unknown'}: other[w] += 1; eg.setdefault(w, path)
    for name, head, data in (('commands_in_use', ('command', 'used_in', 'scripts', 'example'), [(*k, n, eg[k]) for k, n in use.most_common()]),
                             ('words_not_in_table', ('word', 'scripts', 'example'), [(k, n, eg[k]) for k, n in other.most_common() if n > 1])):
        with open(f'{sys.argv[1]}/{name}.csv', 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\n'); w.writerow(head); w.writerows(data)
    print(len(jobs), 'distinct scripts read;', clean, 'without unbalanced blocks or conditions;', len({k[0] for k in use} & set(CMD)), 'of', len(CMD), 'commands seen in use')
    print('never seen:', sorted(set(CMD) - {k[0] for k in use}))
    print('frequent words not in table:', [(w, n) for w, n in other.most_common(45)])
