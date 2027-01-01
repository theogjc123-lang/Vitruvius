"""How to write a map of 100,000 characters and more: real giants, chapter by chapter. Writes training/great_v1.jsonl, its _sources.csv and exam/great.jsonl.

    python3 scripts/great_lessons.py
    python3 scripts/great_lessons.py mark answers.jsonl

Every chapter is cut from a real map by colab/great.py, and all chapters joined give that map back letter for letter. The questions are those
that the great workshop asks him. Tables of contents are read from the chapters by program."""
import collections, csv, json, random, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import great as G, split_packs as S, variant_lessons as V
KNOWN = G.library.check_rms.load_names(); fence = lambda c: f'```rms\n{c.strip(chr(10))}\n```'
DULL = re.compile(r'PLACEHOLDER|LAYER|TERRAIN_|_TERRAIN|SPAWN|TILE|DUMMY|BLOCKER|INVISIBLE|^MAP_|^[A-Z]$|_[A-Z]$|\d{3}')


def read(task):
    """One map as the workshop would have written it: (name, title, wish, contents, [chapter], [state before is clean, faults])"""
    name, t = task; t = t.replace('\r\n', '\n').replace('\r', '\n'); chapters = G.chapters(t)
    if ''.join(chapters) != t or len(chapters) < 3: return
    title = re.sub(r'^(?:[A-Za-z]{2,5}@|[A-Z]{2,4}\d?_|BR_|real_world_)|_?v[\d.]+.*$|\(.*?\)', '', Path(name).stem); title = re.sub(r'(?<=[a-z])(?=[A-Z])|_', ' ', title).strip().title(); bare = re.sub(r'/\*.*?\*/', ' ', t, flags=re.S)
    soils = [x for x, _ in collections.Counter(re.findall(r'(?:create_terrain|base_terrain|terrain_type)\s+([A-Z]\w+)', bare)).most_common(30) if x.lower() in KNOWN and not DULL.search(x)][:3]; things = [x for x, _ in collections.Counter(re.findall(r'create_object\s+([A-Z]\w+)', bare)).most_common(40) if x.lower() in KNOWN and not DULL.search(x) and x not in ('TOWN_CENTER', 'VILLAGER', 'KING', 'CASTLE', 'GOLD', 'STONE', 'SCOUT', 'LUMBER_CAMP', 'MILL', 'MINING_CAMP', 'HOUSE', 'BARRACKS', 'BLACKSMITH', 'FARM', 'DOCK', 'STUMP', 'PALISADE_WALL', 'RELIC')][:3]
    if not title: return
    theme = re.search(r'^\s*#define\s+THEME_([A-Z]+)', t, re.M)          # the studio's maps name their grounds themselves, but say here how they look
    low = lambda xs: V.both([x.lower().replace('dlc_', '').replace('_', ' ') for x in xs]); wish = f'{title}' + (f': {low(soils)}' if soils else f', in the {theme[1].title()} manner' if theme else '') + (f', with {low(things)}' if things else '') + ('. It should also work as Empire Wars' if 'EMPIRE_WARS' in bare else '') + '.'
    contents, before, faults, section = [], '', [], ''
    for c in chapters: contents.append(G.heading(c, {'section': section})); section = G.state(c)['section'] or section; contents[-1] += f' (part {sum(x.split(" (part")[0] == contents[-1] for x in contents)})' if contents[-1] in [x.split(' (part')[0] for x in contents[:-1]] else ''; faults.append(G.chapter_faults(c, before, KNOWN) + (['address'] if V.LINK.search(c) or '\ufffd' in c else [])); before += c
    return name, title, wish, contents, chapters, faults


def question(m, k):
    _, _, wish, contents, chapters, _ = m; before = ''.join(chapters[:k - 1]); uses = set(re.findall(r'\b[A-Z][A-Z0-9_]{2,}\b', chapters[k - 1])); return G.chapter_question(wish, contents, k, before, uses)


def hurt(c, rng):
    """(how, broken chapter)"""
    how = rng.choice(['cut', 'endif', 'brace', 'name'])
    if how == 'cut': n = int(len(c) * rng.uniform(.5, .9)); return c[:n].rstrip()
    if how == 'endif' and len(re.findall(r'^\s*endif\b', c, re.M)): m = rng.choice(list(re.finditer(r'^\s*endif\b', c, re.M))); return c[:m.end()] + '\nendif' + c[m.end():]
    if how == 'brace' and '}' in c: m = rng.choice(list(re.finditer(r'\}', c))); return c[:m.start()] + c[m.end():]
    m = [x for x in re.finditer(r'create_(?:object|terrain)\s+([A-Z]\w+)', c) if x[1].lower() in KNOWN]
    if m: m = rng.choice(m); return c[:m.end(1)] + rng.choice(['_GREAT', '_ANCIENT', '_SACRED']) + c[m.end(1):]


def why(big):
    """What the giants themselves tell, counted from the files"""
    lines = lambda t: {l.strip() for l in t.split('\n') if len(l.strip()) > 3}; studio = [(n, t) for n, t in big if n.startswith('rms/misc/') and len(t) > 140000 and '#include' not in t]; held = collections.Counter(l for _, t in studio for l in lines(t)); rows = []
    for n, t in studio: own = sum(len(l) + 1 for l in t.split('\n') if held[l.strip()] <= 3); rows.append((len(t), own, Path(n).stem.replace('_', ' ')))
    rows = [r for r in rows if r[1] < r[0] / 4]; rows.sort(reverse=True); r = {x[2]: x for x in rows}; a, b = rows[0], rows[len(rows) // 2]; mid = sorted(x[1] for x in rows)[len(rows) // 2]; switches = collections.Counter(x for _, t in studio for x in set(re.findall(r'^\s*(?:/\*\s*)?#define\s+([A-Z_]+)', t[:6000], re.M))); common = [s for s, c in switches.most_common(40) if c > len(studio) // 2][:12]
    out = [
     ('How do the people of the studio write maps of 200,000 characters? Nobody can think of so much.', f'They do not think of so much. I measured {len(rows)} of their large maps. {a[2]} has {a[0]:,} characters. Only about {a[1]:,} of them are its own; the rest stands in other maps of the studio too. In {b[2]} it is {b[1]:,} of {b[0]:,}. In the middle one, about {mid:,} characters are its own.\n\nThe rest is one machine that they all share: switches at the top, blocks under `if`, and the same order in every file. So a giant is built in two parts:\n\n1. **The machine**, written once and tested well: start, food, mines, animals, Empire Wars, Death Match, Regicide.\n2. **The map**: its lands, its woods, its ground, its looks.'),
     ('What stands at the top of such a large official map?', f'A list of switches. Each is a `#define`, and the ones that are off stand in a remark:\n\n```rms\n#define ENABLE_FORAGERS\n/* #define ENABLE_HUNTERS */\n/* #define NOMAD_MAP */\n```\n\nFurther down, `if NOMAD_MAP` decides what is built. To make another map from the same machine, one takes the remark marks away. In the large maps that I read, more than half have these: {", ".join("`" + c + "`" for c in common)}.'),
     ('I want one script with 300,000 characters. Can you write it in one answer?', 'No, and be wary of anyone who says yes: no answer is that long, and a map that breaks off in the middle is no map.\n\nWe do it as one builds an aqueduct, arch by arch:\n\n1. I write the **table of contents**, 30 to 50 chapters.\n2. I write one chapter at a time, about 6,000 characters. Before each I am shown which `if` is open, which names exist, and which actor areas are taken.\n3. A program checks each chapter and joins it to the rest.\n\nAt the end you have one file, whole. In Colab, the great workshop does these steps by itself.'),
     ('What goes wrong most when a long map is written in pieces?', 'Four things, and each has its remedy:\n\n- **An `if` that is never closed.** Everything after it is then part of it. Note what is open at the end of each chapter.\n- **A name that nobody defined.** Put all `#const` and `#define` into the first chapters, and look there before you use one.\n- **The same number for two actor areas.** Then mines avoid things that they should not. Keep a list of the numbers.\n- **A section that comes back.** The order is fixed: players, land, hills, cliffs, terrain, roads, objects.'),
     ('My large map has 400 blocks. How do I keep it readable?', 'Do as the large maps do. Give each part a title in a remark, such as `/* ------------ Far Distance ------------ */`. Name your numbers at the top with `#const`, so that one change reaches every block. Put everything for one mode of the game into one `if`. And build from near to far: what stands beside the Town Center first, then the mines at home, then the middle, then the ornaments.'),
     ('Is a longer map a better map?', 'No. Length has two honest sources: **more cases** (other modes, sizes, numbers of players) and **more variety** (several layouts, several looks). If a block serves neither, it only makes your map slower and harder to mend. A fine Arabia fits into 15,000 characters.'),
     ('Where should I begin when I want to write a really large map?', 'With a small one that works. Lands, one forest, Town Center, villagers, gold, stone, food. Play it. Then add one thing at a time and play again:\n\n1. names and switches at the top\n2. the king for Regicide\n3. hills, cliffs, roads\n4. the middle and its prizes\n5. Empire Wars, Death Match, Nomad\n6. ornaments last\n\nIf something breaks, it was the last thing you added. With 200,000 characters at once you would search for a week.'),
     ('Two chapters of my map both use `actor_area 20`. Is that bad?', 'Only if they mean different things. An area belongs to a number, not to a chapter. Whatever says `avoid_actor_area 20` avoids both. If that is what you want, good. If not, give the second another number, and use ranges: 20 to 29 for mines, 30 to 39 for animals, and so on.'),
     ('Can I put the chapters of my map into several files with `#include`?', 'Not for others to play. A file of your own can be included only if everyone in the lobby has it, which in truth means a mod that all have installed. So write in chapters, but hand out **one** file.')]
    return [(q, x, 'why', 'rules', '') for q, x in out]


def build():
    rng = random.Random(300); teach, _, fresh, family = S.halls(); big = sorted([(n, t) for n, t in teach if len(t) > 40000], key=lambda x: -len(x[1])); mid = [(n, t) for n, t in teach if 15000 < len(t) <= 40000 and n.startswith('rms/')]
    with ProcessPoolExecutor(4) as pool: B = [m for m in pool.map(read, big) if m]; M = [m for m in pool.map(read, mid, chunksize=4) if m]; F = [m for m in pool.map(read, fresh, chunksize=4) if m]
    shown = collections.Counter(); out = []; spare = []; table = []
    def take(maps, most, each):
        todo = [(m, k) for m in maps for k in range(1, len(m[4]) + 1)]; rng.shuffle(todo); per = collections.Counter(); n = 0
        # by turns through the maps, so that no giant speaks for all
        order = collections.defaultdict(list)
        for m, k in todo: order[m[0]].append((m, k))
        while n < most and any(order.values()):
            for name in list(order):
                while order[name]:
                    m, k = order[name].pop(); c = m[4][k - 1]; ls = [l.strip() for l in c.split('\n') if len(l.strip()) > 3 and not l.strip().startswith('/*')]
                    if per[name] >= each: order[name] = []; break
                    if m[5][k - 1] or not 1200 < len(c) < 9000 or len(ls) < 15 or sum(shown[l] < 2 for l in set(ls)) * 10 < 3 * len(set(ls)): continue
                    q = question(m, k)
                    if len(q) > 9000: continue
                    shown.update(set(ls)); per[name] += 1; n += 1; (spare if rng.random() < .2 and len(c) < 6500 else out).append((q, fence(c), 'chapter', f'chapter {k} of {len(m[4])}', name)); break
                if n >= most: return
    take(B, 420, 40); take(M, 170, 2)
    for q, a, _, kind, name in spare:
        c = G.code_of(a); before = ''; m = next(x for x in B + M if x[0] == name); k = int(kind.split()[1]); before = ''.join(m[4][:k - 1])
        for _ in range(8):
            bad = hurt(c, rng); found = bad and G.chapter_faults(bad, before, KNOWN)
            if found: table.append(((q, fence(bad), G.sent_back(found), a), 'mended', kind, name)); break
    for m in B + rng.sample(M, 30):
        lines = m[3]; n = len(lines)
        if n > 45 or G.contents_faults(lines, n) or V.LINK.search(' '.join(lines)) or sum(map(len, lines)) > 9000: continue
        table.append(((G.contents_question(m[2], n), '\n'.join(f'{i}. {l}' for i, l in enumerate(lines, 1))), 'contents', f'{n} chapters', m[0]))
    rows = [((q, a), f, k, n) for q, a, f, k, n in out + why(big)] + table; rng.shuffle(rows); return rows, F, (len(B), len(M))


def paper(F):
    """4 tables for new wishes, chapters of maps that no lesson uses, and the same chapters to mend"""
    rng = random.Random(7); wishes = [('A drowned valley: one long lake with three fords, old woods on both banks, and relics on the islands', 24), ('A great desert with oases, where trade roads cross and wolves guard the gold', 30), ('Four highlands around a marsh, for two teams of four', 20), ('A frozen coast with fishing bays, pine forests and one pass through the mountains, also for Empire Wars', 36)]
    out = [{'id': f'T{i}', 'kind': 'contents', 'question': G.contents_question(w + '.', n), 'count': n} for i, (w, n) in enumerate(wishes, 1)]; todo = [(m, k) for m in F for k in range(2, len(m[4]) + 1) if not m[5][k - 1] and 900 < len(m[4][k - 1]) < 9000]; rng.shuffle(todo); held = S.taught('training'); used = collections.Counter(); share = lambda c: len(S.shapes(c) & held) / max(1, len(S.shapes(c))); todo.sort(key=lambda x: round(share(x[0][4][x[1] - 1]), 1))
    for m, k in todo:
        c = m[4][k - 1]; b = S.shapes(c)
        if used[m[0]] == 2 or not b or len(b & held) * 3 > 2 * len(b): continue          # the furniture of GigaRandom may be known, the map is not
        used[m[0]] += 1; out.append({'id': f'K{sum(used.values())}', 'kind': 'chapter', 'map': m[0], 'question': question(m, k), 'before': ''.join(m[4][:k - 1]), 'line': m[3][k - 1], 'model_answer': fence(c)})
        if sum(used.values()) == 8: break
    for t in [t for t in out if t['kind'] == 'chapter']:          # the same chapters, broken: he must see it and give the whole chapter back
        for _ in range(20):
            bad = hurt(G.code_of(t['model_answer']), rng); found = G.chapter_faults(bad, t['before'], KNOWN)
            if found: out.append({**t, 'id': 'M' + t['id'][1:], 'question': t['question'] + f'\n\nThis was the first try:\n{fence(bad)}\n\n{G.sent_back(found)}'}); break
    return out


def mark(answers, tasks=None):
    """A table: read, in order, every line different. A chapter: nothing would hurt when it is joined; it holds most of what the table promises; it is no stub (a third of the real one)."""
    out = {}
    for t in tasks or [json.loads(l) for l in (ROOT / 'exam/great.jsonl').read_text(encoding='utf-8').splitlines()]:
        a = answers.get(t['id'], '')
        if t['kind'] == 'contents': lines = G.read_contents(a); f = G.contents_faults(lines, t['count']); out[t['id']] = [len(lines) == t['count'], bool(lines) and not f, bool(lines) and not f and sum(len(l) > 40 for l in lines) * 3 > 2 * len(lines)]; continue
        c = G.code_of(a); fine = bool(c) and not G.chapter_faults(c, t['before'], KNOWN); asked = [x for g in re.findall(r'\(([^)]*)\)', t['line']) for x in re.findall(r'\b[A-Z][A-Z0-9_]{2,}\b', g)]; has = sum(x in c for x in asked) * 2 >= len(asked); out[t['id']] = [fine, fine and has, fine and has and len(c) * 3 >= len(G.code_of(t['model_answer']))]
    return out


if __name__ == '__main__':
    if sys.argv[1:2] == ['mark']:
        got = mark({r['id']: r['answer'] for r in map(json.loads, filter(str.strip, Path(sys.argv[2]).read_text(encoding='utf-8').splitlines()))})
        for i, v in got.items(): print(i, *('+' if x else '-' for x in v))
        print(f'{sum(map(sum, got.values()))} of {3 * len(got)}'); sys.exit()
    rows, F, n = build(); turn = lambda i, x: {'role': 'model' if i % 2 else 'user', 'parts': [{'text': x}]}
    (ROOT / 'training/great_v1.jsonl').write_text(''.join(json.dumps({'contents': [turn(i, x) for i, x in enumerate(r[0])]}, ensure_ascii=False) + '\n' for r in rows), encoding='utf-8')
    with (ROOT / 'training/great_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'form', 'kind', 'map']); w.writerows([i, *r[1:]] for i, r in enumerate(rows, 1))
    tasks = paper(F); (ROOT / 'exam/great.jsonl').write_text(''.join(json.dumps(t, ensure_ascii=False) + '\n' for t in tasks), encoding='utf-8')
    size = [sum(map(len, r[0])) for r in rows]; print(n, 'maps;', len(rows), 'lessons', collections.Counter(r[1] for r in rows), len({r[3] for r in rows}), 'maps used; average', sum(size) // len(size), 'longest', max(size), 'all', sum(size)); print(len(tasks), 'tasks')
