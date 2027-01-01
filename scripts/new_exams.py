"""The eight newer papers under one roof: the questions, the marks, one table. The notebooks use it.

    python3 scripts/new_exams.py mark answers.jsonl        # lines of {"id": "wounds W1", "answer": ...}"""
import importlib, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
PAPERS = {'great': ('great_lessons', 'Giant maps, by chapters'), 'joined': ('join_lessons', 'Pieces that work together'), 'variants': ('variant_lessons', 'Map variants'), 'wounds': ('wound_lessons', 'Bug and cure'), 'names': ('names_lessons', 'Names and animals'), 'guide': ('guide_lessons', "Zetnus's guide"), 'xs': ('xs_guide_lessons', 'XS'), 'ai': ('ai_guide_lessons', 'AI scripts')}
BARE = {'great'}          # asked as the workshop asks: without notes and without mending


def tasks(papers=PAPERS): return [{**json.loads(l), 'id': f'{p} {json.loads(l)["id"]}', 'paper': p} for p in papers for l in (ROOT / f'exam/{p}.jsonl').read_text(encoding='utf-8').splitlines()]


def mark(answers):
    """{paper: (won, of)}. An entry of a mark is True/False, or (True/False, what for)."""
    out = {}
    for p, (module, _) in PAPERS.items():
        mine = {i.split(' ', 1)[1]: a for i, a in answers.items() if i.startswith(p + ' ')}
        if not mine: continue
        m = importlib.import_module(module).mark(mine); won = [x[0] if isinstance(x, tuple) else x for v in m.values() for x in v]; out[p] = (sum(map(bool, won)), len(won))
    return out


def report(sets):
    """(table, every answer, {name: sum}) for [(name, file of answers)]; files that are not there are passed over"""
    given = {n: {r['id']: r['answer'] for r in map(json.loads, Path(f).read_text(encoding='utf-8').splitlines())} for n, f in sets if Path(f).exists()}; marks = {n: mark(a) for n, a in given.items()}
    lines = ['| Paper | ' + ' | '.join(given) + ' |', '|---' * (len(given) + 1) + '|'] + [f'| {say} | ' + ' | '.join('{} of {}'.format(*marks[n][p]) if p in marks[n] else '-' for n in given) + ' |' for p, (_, say) in PAPERS.items() if any(p in m for m in marks.values())]
    every = '\n\n'.join(f'### {t["id"]}\n\n' + '\n\n'.join(f'**{n}:**\n\n{a[t["id"]]}' for n, a in given.items() if t['id'] in a) for t in tasks() if any(t['id'] in a for a in given.values())); return '\n'.join(lines), every, {n: sum(w for w, _ in m.values()) for n, m in marks.items()}


if __name__ == '__main__':
    if sys.argv[1:2] != ['mark']: sys.exit(__doc__)
    got = mark({r['id']: r['answer'] for r in map(json.loads, filter(str.strip, Path(sys.argv[2]).read_text(encoding='utf-8').splitlines()))})
    for p, (a, b) in got.items(): print(f'{PAPERS[p][1]}: {a} of {b}')
