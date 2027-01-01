"""A clean workshop paper for the run after Sextus: exam/workshop_3.jsonl. The first paper shares much code with the lessons, because packs hid the same map under many names.

    python3 scripts/clean_exam.py
Only fresh maps (split_packs.halls) give tasks, and no task may hold more than a quarter of blocks that any lesson shows, nor one of its map's own. Never teach them. Marked by scripts/workshop_exam.py."""
import json, random, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import longer_exam, plan_lessons as P, split_packs as S, workshop as W, workshop_exam
WISHES = ['A river that splits in two around a hill, with gold on the hill.', 'dark woods everywhere and only three clearings, and you never know who is in the next one', 'A dry coast: sea on one side, desert on the other, one green strip between.', 'I want something that plays well with two players and has no water at all.', 'Snow in the north, and it gets greener the further south you go.', 'a ring of cliffs with a few gaps, and all the good stuff inside']


def build(each=4):
    fresh = S.halls()[2]; known = S.taught('training', 'next_class')
    with ProcessPoolExecutor(4) as pool: maps = {n: p for n, p in pool.map(longer_exam.read, fresh, chunksize=4) if p}
    rng = random.Random(33); rows = [{'id': f'C{i}', 'kind': 'plan', 'wish': w} for i, w in enumerate(WISHES, 1)]; seen, used = {}, set()
    for n, job in enumerate(W.JOBS, 1):
        names, got, kinds = sorted(m for m in maps if job[0] in maps[m]), 0, set(); rng.shuffle(names)
        for name in names:
            code, line, before = maps[name][job[0]]; kind = re.sub(r'\d+|every|each|another', '', line); here = S.shapes(code); plan = P.plan_of(maps[name], 'As the wish says')
            if job[0] == 'players' or got == each or kind in kinds or len(line) < 25 or seen.get(name, 0) == 2 or not here or len(here & (known | used)) * 4 > len(here) or W.part_faults(job, code, before, plan): continue
            row = {'id': f'{job[0]}-c{got + 1}', 'kind': 'part', 'part': n, 'map': name, 'before': before, 'plan': plan, 'question': P.question(n, job, P.plain_wish(maps[name], rng), plan, before, code), 'model_answer': code}
            if workshop_exam.grade(row, f'```rms\n{code}\n```')[0] != 2: continue
            got += 1; kinds.add(kind); used |= here; seen[name] = seen.get(name, 0) + 1; rows.append(row)
        print(job[0], got, end='; ')
    (ROOT / 'exam/workshop_3.jsonl').write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows), encoding='utf-8'); print(len(rows), 'tasks')


if __name__ == '__main__': build()
