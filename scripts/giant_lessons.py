"""Lessons for the giant workshop: a list of layouts, a drawing for each, and one layout's part of a real map pack.

    python3 scripts/giant_lessons.py        # giant_v1, part_v2, mending_v4
The wishes, layouts and drawings are ours, written by hand in giant_wishes.py; every drawing is tried by colab/drawing.py on eight
sizes of map. The parts are real: the program opens a map pack, chooses one of its layouts as the game would, and goes on as plan_lessons.py does."""
import csv, json, random, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import drawing as D, giant as G, giant_wishes, library, plan_lessons as P, workshop as W

SOIL = {'GRASS': 'grass', 'DIRT': 'dry earth', 'DESERT': 'desert', 'SNOW': 'snow', 'GRASS_SNOW': 'thin snow on grass', 'WATER': 'water', 'GRASS3': 'long grass', 'LEAVES': 'fallen leaves', 'DLC_SAVANNAH': 'savannah'}
PACKS = [      # end of the file's name | the wish, by hand | what the names of its layouts begin with
 ('CM_Map_Pack_v2.rms', 'One map file for our tournament, with two dozen different lands in it.', 'CM_'),
 ('SLU_Map_Pack_v2.rms', 'We are a small league and want all our maps in one, so nobody knows what comes.', '(?:SY|LR|COT)_'),
 ('Turk Map Pack.rms', 'A pack for a national cup: the classic lands, one drawn by lot.', 'TURK_'),
 ('WiC_Map_Pack_v4.rms', 'I want one map that can be anything: islands, forests, nomads, gold hills.', ''),
 ('HC2_Mappack.rms', 'Maps for a hidden cup. Eleven or so, all fair, all different.', 'HC2_'),
 ('SY_Map_Pack_v5.rms', 'As many layouts as you can fit, and please keep every one playable.', 'SY_'),
 ('Water Map Pack.rms', 'All the water you have, in one file.', ''),
 ('WiC Contest Map Pack v1.0.rms', 'We held a contest for the best map. Put all the entries into one.', ''),
 ('ECL_Americas_Map_Pack.rms', 'The two Americas in one map: deserts, jungles, gold, cenotes.', r'ECL_AMERICAS_MAP_PACKRMS_ECL_'),
 ('ECL_Map_Pack.rms', 'A whole league season in a single file, please. Open maps, closed maps, water, everything.', r'ECL_MAP_PACKRMS_ECL_'),
 ('DA_Map_Pack.rms', 'Every kind of land in one map, and gold in different places each time.', r'DA_MAP_PACKRMS_ECL_'),
 ('NAC_Mappack.rms', 'Eleven good maps for a national championship, behind one name.', 'NAC')]
TAKE = {'lands': 24, 'heights': 12, 'forests': 18, 'ground': 18, 'far': 18, 'near': 10, 'wild': 16, 'roads': 6}


def lot(text):
    """The part of a pack that chooses the layout, and the names it can choose."""
    bare = re.sub(r'/\*.*?\*/', lambda m: ' ' * len(m[0]), text, flags=re.S)
    best = max(re.finditer(r'\bstart_random\b(.*?)\bend_random\b', bare[:60000], re.S), key=lambda m: len(re.findall('#define', m[1])))
    return best.span(), list(dict.fromkeys(re.findall(r'#define\s+(\w+)', best[1])))


def pack_layouts():
    """[(file, layout, its wish, its name, parts)]"""
    from concurrent.futures import ProcessPoolExecutor
    files = {str(f.relative_to(ROOT)): f for top in ('rms', 'Reference') for f in sorted((ROOT / top).rglob('*.rms'))}
    with ProcessPoolExecutor(4) as pool: return [x for got in pool.map(one_pack, [(pack, files) for pack in PACKS]) for x in got]


def plain(name): return re.sub(r'[^a-z]', '', re.sub(r'\(.*?\)|_v\d+$|^(?:real_world|[A-Z][A-Za-z]{1,3}\d?)_', '', name).lower())


EXAM = [t for t in map(json.loads, (ROOT / 'exam/workshop.jsonl').read_text(encoding='utf-8').splitlines()) if t['kind'] == 'part']
EXAM_NAMES = {plain(Path(t['map']).stem) for t in EXAM}


def in_exam(title, p):
    """A map of the exam may stand in a pack too, under the same name or with the same words in its plan."""
    mine = {b[1] for b in p.values() if len(b[1]) > 60}
    return plain(title) in EXAM_NAMES or any(sum(x in t['question'] for x in mine) > 1 for t in EXAM)


def one_pack(task):
    ((ends, wish, prefix), files), out = task, []
    for name in [next(n for n in files if n.endswith('/' + ends))]:
        text = files[name].read_text(encoding='utf-8', errors='replace'); (a, b), labels = lot(text)
        for label in labels:
            try: p = P.parts(text[:a] + f'#define {label}\n' + text[b:], random.Random(name + label))
            except IndexError: continue
            title = re.sub(rf'^{prefix}|_?(?:V\d+)?(?:_?(?:RMS|WIC))?_?$', '', label).strip('_').replace('_', ' ').title()
            if 'lands' in p and len(p) > 4 and not in_exam(title, p): out.append((name, label, wish, title, p))
    return out


def talk(*t): return {'contents': [{'role': 'model' if i % 2 else 'user', 'parts': [{'text': x}]} for i, x in enumerate(t)]}


def drawing_talk(wish, name, looks, ground, drawing):
    plan = {**W.ORDINARY, 'Theme': name, 'Lands': f'{SOIL[ground]} everywhere, one land for each player, and {looks}', 'Roads and fords': 'ships and shallows between the lands' if ground == 'WATER' else 'all players can reach each other on foot'}
    return G.drawing_question(wish, name, looks, plan, ground)


def spoiled(drawing, ground, name):
    """The drawing with one thing that the program cannot take, and what it says about it."""
    lines = drawing.split('\n'); ways = [l for l in ('\n'.join(x for x in lines if ' SHALLOW ' not in x or not x.startswith('spot')), '\n'.join(x for x in lines if ' ICE ' not in x),
        re.sub(r'radius \d+ (?=.*at)', '', drawing, count=1), re.sub(r'through (\d+) (\d+)', r'from \1 \2 to', drawing, count=1), re.sub(r'\b(?:GRASS|DIRT)\b', 'HILL', drawing, count=1), re.sub(r'width \d+', 'width 30', drawing, count=1)) if l and l != drawing]
    return [(w, f) for w in ways for f in [D.faults(w, ground, name)] if f]


def build():
    rng = random.Random(12); lists, mending = [], []
    for i, (wish, rows) in enumerate(giant_wishes.giants()):
        pairs = [(a, b) for a, b, *_ in rows]; write = lambda some: '\n'.join(f'{a}: {b}' for a, b in some)
        lists.append((f'giant {i + 1}', 'layouts', talk(G.layouts_question(wish, 6), write(pairs)))); half = rng.sample(pairs, 3)
        lists.append((f'giant {i + 1}', 'more layouts', talk(G.layouts_question(wish, 3, half), write([p for p in pairs if p not in half]))))
        broken = rng.sample(rows, len(rows)); done = 0
        for name, looks, ground, drawing in rows:
            assert not D.faults(drawing, ground, name), (name, D.faults(drawing, ground, name)); assert drawing not in [d for _, d in G.SHOWN.values()], name
            lists.append((name, 'drawing', talk(drawing_talk(wish, name, looks, ground, drawing), f'```draw\n{drawing}\n```')))
        for name, looks, ground, drawing in broken:
            bad = spoiled(drawing, ground, name); bad = bad[:-1] if len(bad) > 1 and 'width 30' in bad[-1][0] else bad
            if not bad or done == 2: continue
            wrong, found = bad[(i + done) % len(bad)]; done += 1
            mending.append((name, 'drawing', talk(drawing_talk(wish, name, looks, ground, drawing), f'```draw\n{wrong}\n```', G.send_back(found), f'```draw\n{drawing}\n```')))
    for wish, name, looks, ground, drawing in giant_wishes.turned():
        assert not D.faults(drawing, ground, name), name
        lists.append((name, 'compass', talk(drawing_talk(wish, name, looks, ground, drawing), f'```draw\n{drawing}\n```')))
    old = ''.join((ROOT / f'training/{f}.jsonl').read_text(encoding='utf-8') for f in ('part_v1', 'mending_v3')); had = {P.squeeze(b[1]) for l in old.splitlines() for t in json.loads(l)['contents'][-1:] for b in W.BLOCK.finditer(t['parts'][0]['text'])}
    exam = [{P.squeeze(b[1]) for b in W.BLOCK.finditer(t['model_answer'])} for t in map(json.loads, (ROOT / 'exam/workshop.jsonl').read_text(encoding='utf-8').splitlines()) if t['kind'] == 'part']
    parts, count, seen, per = [], {}, set(), {}
    layouts = pack_layouts(); rng.shuffle(layouts)
    for name, label, wish, title, p in layouts:
        for n, job in sorted(enumerate(W.JOBS, 1), key=lambda x: count.get(x[1][0], 0) - TAKE.get(x[1][0], 0)):
            key = job[0]
            if key not in p or count.get(key, 0) >= TAKE.get(key, 0) or per.get(label, 0) == 2 or per.get(name, 0) == 16: continue
            code, line, before = p[key]; blocks = {P.squeeze(b[1]) for b in W.BLOCK.finditer(code)}; shape = re.sub(r'\d+', '', line)
            here = f"{wish}\nThis layout is {title}: {p['lands'][1]}"; plan = P.plan_of(p, title)
            if not blocks or len(blocks & had) * 2 > len(blocks) or any(len(blocks & e) * 2 > min(len(blocks), len(e)) for e in exam if e) or shape in seen or len(code) > 3500 or W.part_faults(job, code, before, plan): continue
            seen.add(shape); had |= blocks; count[key] = count.get(key, 0) + 1; per[label] = per.get(label, 0) + 1; per[name] = per.get(name, 0) + 1
            parts.append((f'{name} ({label})', key, talk(P.question(n, job, here, plan, before, code), f'```rms\n{code}\n```')))
    shapes, plans = set(), {}
    for name, label, wish, title, p in layouts:                 # from one layout to its whole plan
        shape = re.sub(r'\d+', '', p['lands'][1])
        if len(p) < 7 or shape in shapes or plans.get(name, 0) == 6 or sum(plans.values()) == 40: continue
        shapes.add(shape); plans[name] = plans.get(name, 0) + 1; ask = []
        W.make_plan(lambda m: ask.append(m[-1]['content']) or '', f"{wish}\nThis layout is {title}: {p['lands'][1]}")
        lists.append((f'{name} ({label})', 'plan', talk(ask[0], W.show_plan(P.plan_of(p, f'{title}, one land among many')))))
    for file, rows in (('giant_v1', lists), ('part_v2', parts), ('mending_v4', mending)):
        rng.shuffle(rows)
        (ROOT / f'training/{file}.jsonl').write_text(''.join(json.dumps(t, ensure_ascii=False) + '\n' for *_, t in rows), encoding='utf-8')
        with open(ROOT / f'training/{file}_sources.csv', 'w', newline='', encoding='utf-8') as f: csv.writer(f, lineterminator='\n').writerows([('line', 'kind', 'map')] + [(i, kind, name) for i, (name, kind, _) in enumerate(rows, 1)])
        kinds = {}
        for _, kind, _ in rows: kinds[kind] = kinds.get(kind, 0) + 1
        print(file, len(rows), kinds)


if __name__ == '__main__': build()
