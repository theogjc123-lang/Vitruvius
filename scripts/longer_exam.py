"""More tasks for the workshop's paper: exam/workshop_2.jsonl, from real maps that no lesson of any kind has used. Never teach them."""
import csv, json, random, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import library, plan_lessons as P, workshop as W
PLANS = ['Two lakes, one bigger than the other, and a dry road between them.', 'i want an open map but with really big forests in the corners', 'A cold map for four players, hardly any gold, lots of deer to hunt.', 'Green hills in the north, desert in the south.',
         'islands but small ones, and a big empty one in the middle that nobody owns', 'Something like the Alps: high, narrow, snow on top, woods below.']


def read(task):
    name, text = task
    try: return name, P.parts(text, random.Random('longer' + name))
    except IndexError: return name, {}


def build(each=5):
    used = {t.get('map') for t in map(json.loads, (ROOT / 'exam/workshop.jsonl').read_text(encoding='utf-8').splitlines())}
    for f in (ROOT / 'training').glob('*_sources.csv'): used |= {(r.get('map') or '').split(' (')[0] for r in csv.DictReader(open(f, encoding='utf-8'))}
    blocks = lambda code: {P.squeeze(b[1]) for b in W.BLOCK.finditer(code)}; known = set()
    for f in [*(ROOT / 'training').glob('*.jsonl'), ROOT / 'exam/workshop.jsonl']:
        for l in f.read_text(encoding='utf-8').splitlines():
            r = json.loads(l)
            for c in [x for t in r['contents'] for _, x in library.FENCE.findall(t['parts'][0]['text'])] if 'contents' in r else [r.get('model_answer', '')]: known |= blocks(c)
    with ProcessPoolExecutor(4) as pool: maps = {n: p for n, p in pool.map(read, [x for x in P.distinct_maps() if x[0] not in used], chunksize=4) if p}
    rng = random.Random(6); rows = [{'id': f'W{i}', 'kind': 'plan', 'wish': w} for i, w in enumerate(PLANS, 7)]; seen = {}
    for n, job in enumerate(W.JOBS, 1):
        names, got, shapes = sorted(m for m in maps if job[0] in maps[m]), 0, set(); rng.shuffle(names)
        for name in names:
            code, line, before = maps[name][job[0]]; shape = re.sub(r'\d+|every|each|another', '', line); here = blocks(code); plan = P.plan_of(maps[name], 'As the wish says')
            if job[0] == 'players' or got == each or shape in shapes or len(line) < 25 or seen.get(name, 0) == 2 or not here or len(here & known) * 2 > len(here) or W.part_faults(job, code, before, plan): continue
            row = {'id': f'{job[0]}{got + 5}', 'kind': 'part', 'part': n, 'map': name, 'before': before, 'plan': plan, 'question': P.question(n, job, P.plain_wish(maps[name], rng), plan, before, code), 'model_answer': code}
            import workshop_exam
            if workshop_exam.grade(row, f'```rms\n{code}\n```')[0] != 2: continue
            got += 1; shapes.add(shape); known |= here; seen[name] = seen.get(name, 0) + 1; rows.append(row)
        print(job[0], got)
    (ROOT / 'exam/workshop_2.jsonl').write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows), encoding='utf-8'); print(len(rows), 'tasks')


if __name__ == '__main__': build()
