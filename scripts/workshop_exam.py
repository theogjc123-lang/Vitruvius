"""The second paper: work for the workshop, from real maps that no lesson has used. Marked by program.

    python3 scripts/workshop_exam.py mark answers.jsonl        # lines of {"id": ..., "answer": ...}
    python3 scripts/workshop_exam.py model                     # the real maps' own answers must earn full marks

A part earns one mark if our checker finds no fault in the script itself, and one more if it also keeps to its plan.
A plan earns one mark if all eleven lines are there, and one more if at most two of them are copied from the sample.
It is the FIRST answer that counts here, without mending. Nothing here knows whether a map is fun."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'colab'))
import library, workshop as W


PAPERS = ['workshop']          # the sixth run adds 'workshop_2', and so makes the paper longer
def tasks(): return [json.loads(l) for p in PAPERS for l in (ROOT / f'exam/{p}.jsonl').read_text(encoding='utf-8').splitlines()]


def prompt(task):
    if task['kind'] == 'part': return [{'role': 'system', 'content': library.SYSTEM}, {'role': 'user', 'content': task['question']}]
    seen = []; W.make_plan(lambda m: seen.append(m) or '', task['wish']); return seen[0]


def grade(task, answer):
    """(marks, what was missed); at most 2 marks."""
    if task['kind'] == 'plan':
        plan = W.read_plan(answer); lines = [k for k in W.PLAN if len(plan.get(k, '')) > 11 or k == 'Players' and plan.get(k)]
        if len(lines) < len(W.PLAN): return 0, [f'lines missing: {", ".join(k for k in W.PLAN if k not in lines)}']
        sample = list(W.SAMPLES.values())[W.nearest_sample(task['wish'])]; same = [k for k in W.PLAN if k not in ('Players', 'Town') and plan[k].lower().rstrip('.') == sample[k].lower()]
        return (2, []) if len(same) < 3 else (1, [f'copied from the sample: {", ".join(same)}'])
    job = W.JOBS[task['part'] - 1]; code = W.cut(answer, job[1], task['plan'][job[2]])
    alone = W.part_faults(job, code, task['before'])
    if job[0] in ('near', 'lands', 'far'): alone = [f for f in alone if not f.startswith('this part must')]      # a real map may leave out what the plan leaves out
    if alone: return 0, alone
    broken = W.against_plan(job[0], code, task['plan']); here = set(re.findall(r'\d+', W.bare(code)))
    gone = [n for n in dict.fromkeys(re.findall(r'\d+', task['plan'][job[2]])) if n not in here and n != '1']
    if gone: broken.append(f"numbers of the plan that are nowhere in the script: {', '.join(gone)}")
    return (1, broken) if broken else (2, [])


def mark(answers, say=print):
    given = {r['id']: r['answer'] for r in answers}; got, most = {}, {}
    for t in tasks():
        n, missed = grade(t, given.get(t['id'], '')); kind = 'Plans' if t['kind'] == 'plan' else W.JOBS[t['part'] - 1][2]
        got[kind] = got.get(kind, 0) + n; most[kind] = most.get(kind, 0) + 2
        for m in missed[:3]: say(f"  {t['id']} missed: {m}")
    for k in got: say(f'{k}: {got[k]} of {most[k]}')
    say(f'Total: {sum(got.values())} of {sum(most.values())}'); return sum(got.values()), sum(most.values())


def report(sets):
    """(table of marks, every answer) for [(name, file of answers)]; files that are not there are passed over."""
    given = {n: {r['id']: r['answer'] for r in map(json.loads, Path(f).read_text(encoding='utf-8').splitlines())} for n, f in sets if Path(f).exists()}
    lines, totals = {}, {}
    for n, answers in given.items():
        said = []; totals[n] = mark([{'id': i, 'answer': a} for i, a in answers.items()], said.append)
        lines[n] = dict(s.split(': ', 1) for s in said if not s.startswith('  '))
    kinds = list(next(iter(lines.values())))
    out = ['| | ' + ' | '.join(given) + ' |', '|---' * (len(given) + 1) + '|'] + [f'| {k} | ' + ' | '.join(lines[n][k] for n in given) + ' |' for k in kinds]
    every = []
    for t in tasks():
        every += [f"### {t['id']}", '', '> ' + (t['wish'] if t['kind'] == 'plan' else 'The plan says: ' + t['plan'][W.JOBS[t['part'] - 1][2]]), '']
        for n in given:
            a = given[n].get(t['id'], '(not asked)'); m, missed = grade(t, a)
            every += [f'**{n}: {m} of 2.** ' + '; '.join(missed[:3]), '', a if t['kind'] == 'part' else '\n'.join('- ' + x for x in a.splitlines() if x.strip()), '']
    return '\n'.join(out), '\n'.join(every), {n: totals[n][0] for n in given}


if __name__ == '__main__':
    if sys.argv[1:] == ['model']: mark([{'id': t['id'], 'answer': f"```rms\n{t['model_answer']}\n```"} for t in tasks() if t['kind'] == 'part'])
    elif sys.argv[1:2] == ['mark']: mark([json.loads(l) for l in Path(sys.argv[2]).read_text(encoding='utf-8').splitlines()])
    else: sys.exit(__doc__)
