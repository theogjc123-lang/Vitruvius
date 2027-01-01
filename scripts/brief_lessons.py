"""From a place or a battle in plain words to a plan, a whole map, or the table of contents of a giant. Writes next_class/brief_v1.jsonl, its _sources.csv and next_class/exam_brief.jsonl.

    python3 scripts/brief_lessons.py
    python3 scripts/brief_lessons.py mark answers.jsonl

The briefs are written by hand (brief_words.py), backwards from real maps. A program checks that what a brief asks for stands in its map, and reads the explanations from the script."""
import csv, json, random, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import brief_words as B, great as G, great_lessons as GL, library, plan_lessons as P, split_packs as S, survey, workshop as W
OUT = ROOT / 'next_class'; fence = lambda c: f'```rms\n{c.strip()}\n```'; bare = lambda t: re.sub(r'/\*.*?\*/', ' ', t, flags=re.S)
SIGNS = {r'wol(?:f|ves)': 'WOLF', 'jaguar': 'JAGUAR', 'crocodile': 'CROCODILE', r'tigers?': 'TIGER', r'fords?|fordable|wade[ds]?|shallows?|causeways?': 'SHALLOW|ICE|TERRAIN_FORD', 'palms?': 'PALM', 'pines?': 'PINE', 'bamboo': 'BAMBOO', 'jungle': 'JUNGLE',
         'deer': 'DEER|IBEX|ZEBRA|OSTRICH|GAZELLE|HUNT', 'boars?': 'BOAR', 'flocks?|sheep': 'SHEEP|TURKEY|LLAMA|COW|GOAT|HERD', 'berries': 'FORAGE|BERR', 'snow': 'SNOW', 'ic[ey]|frozen': 'ICE', 'fish|fisherman': 'FISH|TUNA|SALMON|SNAPPER|DORADO|MARLIN|PERCH', 'hills?|slopes?': 'create_elevation|base_elevation|CLIFF',
         r'castles?|fortress': 'CASTLE|FORTRESS', 'walls?': 'WALL', 'pavilion': 'PAVILION', 'pyramid': 'PYR', 'lava': 'LAVA', 'mangroves?': 'MANGROVE', 'roads?': 'ROAD|create_connect', 'swamp': 'SWAMP|SHALLOW|MARSH|BOG'}
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); COUNT = {w: i for i, w in enumerate(ONES) if i} | {t + ('-' + ONES[i] if i else ''): 20 + 10 * k + i for k, t in enumerate('twenty thirty forty fifty sixty seventy eighty'.split()) for i in range(10)}
NO = r'(?:\b(?:no|nothing|hardly an?y?|not|without|instead of|in place of)\b[^.,;:]{0,30})'
def asked(brief):
    """What the brief asks for that a script must name: [(word, what to look for)]"""
    low = re.sub(NO, ' ', brief.lower()); return [(m[0], want) for word, want in SIGNS.items() if (m := re.search(rf'\b(?:{word})\b', low))]
def relics(brief): m = re.search(r'\b(one|five|six|seven|eight|ten|twenty-two) relics?\b', brief.lower()); return dict(one=1, five=5, six=6, seven=7, eight=8, ten=10).get(m[1], 22) if m else None
def unfit(brief, text):
    """What the brief promises and the script does not hold"""
    b = bare(text); out = [w for w, want in asked(brief) if not re.search(want, b)]; flat = re.search(r'\bno hills\b|\bquite flat\b|everything is flat', brief.lower())
    if flat and re.search(r'^\s*create_elevation', b, re.M): out.append('flat, but there are hills')
    n = relics(brief); far = dict(survey.briefing(text)).get('For whoever takes it', '')
    if n and not re.search(rf'\b{n} relics', far): out.append(f'{n} relics, but: {far[-40:]}')
    for what, pattern in (('gold', r'([a-z-]+) gold(?: mines)?\b'), ('stone', r'([a-z-]+) (?:of )?stone(?: mines)?\b')):
        for said in re.findall(pattern, brief.lower()):
            k = COUNT.get(said); got = re.search(rf'(\d+)(?: to (\d+))? {what} mines', far)
            if k and not (got and int(got[1]) <= k <= int(got[2] or got[1])): out.append(f'{said} {what}, but: {far[:60]}')
    return out


def clean(t):
    """The script as it stands, without addresses and without what its collection wrote above it"""
    t = re.sub(r'/\*[^*]*(?:Map.?Pack|more information visit)[^*]*\*/\s*', '', t.replace('\r\n', '\n').replace('\r', '\n'), flags=re.I); return re.sub(r'[ \t]*(?:https?://|www\.)[^\s*)]*|[\w.]+@[\w.]+\.(?:com|net|org|de)\b', '', t).strip()


def one(t, pattern): m = re.search(pattern, bare(t), re.M); return re.sub(r'\s+', ' ', m[0]).strip() if m else None
def reading(t):
    """How the words became script: each line names a command that stands in this very map"""
    out = []; b = bare(t); section = lambda n: (re.search(rf'<{n}>(.*?)(?=<[A-Z_]+>|\Z)', b, re.S) or ['', ''])[1]; add = lambda what, x: out.append(f'- **{what}:** `{x}`') if x else None
    add('What lies everywhere at first', one(t, r'^\s*base_terrain\s+\w+')); own = re.search(r'create_player_lands\s*\{(.*?)\}', b, re.S); soil = own and re.search(r'terrain_type\s+\w+', own[1]); size = own and re.search(r'(?:land_percent|number_of_tiles)\s+\d+', own[1])
    if own: out.append('- **The towns:** `create_player_lands`' + (f' with `{re.sub(chr(92) + "s+", " ", soil[0])}`' if soil else '') + (f', `{re.sub(chr(92) + "s+", " ", size[0])}`' if size else '') + (' for all players together' if size and 'percent' in size[0] else ' for each player' if size else ''))
    n = len(re.findall(r'\bcreate_land\b', section('LAND_GENERATION')));
    if n: out.append(f'- **Other land:** `create_land`, {n if n > 1 else "one"} block{"s" * (n > 1)} of it')
    high = [int(x) for x in re.findall(r'^\s*create_elevation\s+(\d+)', b, re.M)]; add('The hills', f'create_elevation {max(high)}' if high else '')
    woods = list(dict.fromkeys(x for x in re.findall(r'^\s*create_terrain\s+(\w+)', b, re.M) if re.search('FOREST|JUNGLE|BAMBOO|PALM_DESERT', x)))[:3]; 
    if woods: out.append('- **The woods:** ' + ', '.join(f'`create_terrain {x}`' for x in woods))
    add('The ways', one(t, r'^\s*create_connect_\w+')); far = dict(survey.briefing(t)).get('For whoever takes it')
    if far: out.append(f'- **Away from the towns**, on a medium map for four: {far}')
    return out if len(out) > 2 else []


TOLD = {'Zetnus': 'by Zetnus', 'The_Prophet': 'by The_Prophet', 'PleaseBeGentle_': 'by PleaseBeGentle_', 'Carlos Ferdinand': 'by Carlos Ferdinand', '@author Biz': 'by Biz', 'I3LITZKI2IEG': 'by I3LITZKI2IEG', 'Yo-Dan': 'by Yo-Dan'}
def credit(name, t):
    who = next((v for k, v in TOLD.items() if k in t[:3000]), None); title = re.sub(r'\.rms$', '', name.split('/')[-1]); return f'This is the real map *{title}*' + (f' {who}' if who else '') + ', whole and unchanged in its commands. ' + ('' if who else 'Its file does not name the author. ') + 'I chose it because it answers your brief; I did not write it.'


def honest_plan(p, theme, brief, t):
    """The plan read from the map, or None where a line would be a guess or a wish of the brief would be lost"""
    plan = P.plan_of(p, theme); b = bare(t); lost = [j for j in W.JOBS if j[0] not in p]
    for j in lost:
        if j[0] == 'heights' and not re.search('create_elevation|base_elevation', b): plan[j[2]] = 'no hills; the ground is flat'
        elif j[0] == 'roads' and 'create_connect' not in b: plan[j[2]] = 'none; nothing is opened by the script'
        elif j[0] == 'ground' and all(P.part_of('TERRAIN_GENERATION', f'create_terrain {x}', []) == 'forests' for x in re.findall(r'create_terrain\s+(\w+)', b)): plan[j[2]] = 'nothing that needs a word of its own'
        elif j[0] == 'wild': plan[j[2]] = 'nothing that needs a word of its own'
        elif j[0] != 'players': return
    words = W.show_plan(plan).lower()
    for word, stem in (('wol(?:f|ves)', 'wol'), ('jaguar', 'jaguar'), ('tiger', 'tiger'), ('bamboo', 'bamboo'), ('palm', 'palm'), ('jungle', 'jungle'), ('pines?', 'pine'), ('snow', 'snow'), ('deer', 'deer|ibex|zebra|ostrich'), ('boars?', 'boar'), ('sheep|flocks', 'sheep|turkey|llama|cow|goat'), ('berries', 'berr'), ('relics?', 'relic'), ('fords?|shallows?|waded?', 'shallow|ice'), ('three towns', 'three town centers')):
        if re.search(rf'\b(?:{word})\b', re.sub(NO, ' ', brief.lower())) and not re.search(stem, words): return
    n = relics(brief); return None if n and sum(int(a) * int(c or 1) for a, c in re.findall(r'(\d+) relics?(?: in each of (\d+) groups)?', words)) != n else plan


def _whole(x):
    (end, theme, brief, first), got = x
    if not got: return [], (end, 'not among the teaching maps')
    name, t = got[0], clean(got[1]); bad = unfit(brief, t) + library.unfinished(t) + G.lacks(t)
    if bad: return [], (end, bad)
    how = reading(t); rows = [(brief, f'{first} {credit(name, got[1])}\n\n' + ('\n'.join(['How I read your brief:', ''] + how) + '\n\n' if how else '') + fence(t) + '\n\nI have read it, not played it.', 'whole', theme, name)]
    try: p = P.parts(t, random.Random(P.HOME + name))
    except IndexError: p = {}
    if p and (line := honest_plan(p, theme, brief, t)): ask = []; W.make_plan(lambda m: ask.append(m[-1]['content']) or '', brief); rows.append((ask[0], W.show_plan(line), 'plan', theme, name))
    return rows, None


def _giant(x):
    (end, brief), got = x; m = got and GL.read(got)
    if not m: return [], (end, 'no giant')
    bad = unfit(brief, got[1]); return ([], (end, bad)) if bad else ([(G.contents_question(brief, len(m[3])), '\n'.join(f'{i}. {c}' for i, c in enumerate(m[3], 1)), 'contents', brief.split(':')[0][:60], m[0])], None)


def build():
    teach = S.halls()[0]; find = lambda end: next(((n, t) for n, t in teach if n.endswith(end)), None)
    with ProcessPoolExecutor(4) as pool: a = pool.map(_whole, [(x, find(x[0])) for x in B.WHOLE]); b = pool.map(_giant, [(x, find('/' + x[0])) for x in B.GIANT]); got = list(a) + list(b)
    return [r for rows, _ in got for r in rows] + [(q, a, 'what a brief cannot have', '', '') for q, a in B.LIMITS], [t for _, t in got if t]


def mark(answers, tasks=None):
    """One mark for a whole map that lacks nothing, one for each thing the brief names"""
    out = {}
    for t in tasks or [json.loads(l) for l in (OUT / 'exam_brief.jsonl').read_text(encoding='utf-8').splitlines()]:
        m = library.FENCE.search(answers.get(t['id'], '')); code = m[2] if m else ''; whole = bool(code) and not library.unfinished(code) and not G.lacks(code); out[t['id']] = [whole] + [whole and bool(re.search(w, bare(code))) for _, w in t['checks']]          # words alone, without a map, earn nothing
    return out


if __name__ == '__main__':
    if sys.argv[1:2] == ['mark']:
        got = mark({r['id']: r['answer'] for r in map(json.loads, filter(str.strip, Path(sys.argv[2]).read_text(encoding='utf-8').splitlines()))})
        for i, v in got.items(): print(i, *('+' if x else '-' for x in v))
        print(f'{sum(map(sum, got.values()))} of {sum(map(len, got.values()))}'); sys.exit()
    rows, told = build(); turn = lambda who, x: {'role': who, 'parts': [{'text': x}]}
    for x in told: print('LEFT OUT', x)
    (OUT / 'brief_v1.jsonl').write_text(''.join(json.dumps({'contents': [turn('user', q), turn('model', a)]}, ensure_ascii=False) + '\n' for q, a, *_ in rows), encoding='utf-8')
    with (OUT / 'brief_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'form', 'kind', 'map']); w.writerows([i, *r[2:]] for i, r in enumerate(rows, 1))
    tasks = [{'id': f'B{i}', 'question': q, 'checks': asked(q)} for i, q in enumerate(B.EXAM, 1)]; (OUT / 'exam_brief.jsonl').write_text(''.join(json.dumps(t, ensure_ascii=False) + '\n' for t in tasks), encoding='utf-8')
    import collections; print(len(rows), collections.Counter(r[2] for r in rows), sum(len(q + a) for q, a, *_ in rows), 'characters;', len(tasks), 'tasks', sum(1 + len(t['checks']) for t in tasks), 'marks')
