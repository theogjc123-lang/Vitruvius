"""The chapters of the real giants that no lesson has shown and that are at least half new. Writes next_class/great_v2.jsonl and its _sources.csv.    python3 scripts/great_lessons_2.py"""
import csv, json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / 'scripts')]
import great_lessons as L, split_packs as S


def lines(c): return {l.strip() for l in c.split('\n') if len(l.strip()) > 3 and not l.strip().startswith('/*')}
def build():
    used = {}; big = sorted([(n, t) for n, t in S.halls()[0] if len(t) > 40000], key=lambda x: -len(x[1])); out = []; have = set()
    for r in csv.DictReader((ROOT / 'training/great_v1_sources.csv').open(encoding='utf-8')):
        if r['form'] in ('chapter', 'mended'): used.setdefault(r['map'], set()).add(int(r['kind'].split()[1]))
    with ProcessPoolExecutor(4) as pool: maps = [m for m in pool.map(L.read, big) if m]
    for m in maps:
        for k in used.get(m[0], ()): have |= lines(m[4][k - 1])
    for m in maps:
        for k, c in enumerate(m[4], 1):
            if k in used.get(m[0], ()) or m[5][k - 1] or len(c) > 11000: continue
            own = lines(c); q = L.question(m, k)
            if len(own) >= 15 and 2 * len(own - have) >= len(own) and len(q) < 9000: have |= own; out.append((q, L.fence(c), f'chapter {k} of {len(m[4])}', m[0]))
    return out


if __name__ == '__main__':
    rows = build(); turn = lambda who, x: {'role': who, 'parts': [{'text': x}]}
    (ROOT / 'next_class/great_v2.jsonl').write_text(''.join(json.dumps({'contents': [turn('user', q), turn('model', a)]}, ensure_ascii=False) + '\n' for q, a, *_ in rows), encoding='utf-8')
    with (ROOT / 'next_class/great_v2_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'form', 'kind', 'map']); w.writerows([i, 'chapter', k, n] for i, (_, _, k, n) in enumerate(rows, 1))
    print(len(rows), 'chapters', [(r[3].split('/')[-1], r[2]) for r in rows])
