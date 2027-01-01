"""Many files in rms/ hold a whole pack of maps behind a throw of dice. This cuts each map out into a file of its own. Writes single_maps/ and single_maps/index.csv; rms/ is only read.

    python3 scripts/split_packs.py

A cut is kept only if it is proven: pack and cut are both walked as the game walks them, on seven sizes with many throws of the same dice, and must read the very same words."""
import collections, csv, random, re, shutil, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import doctor as D
SIZES = ['TINY_MAP', 'SMALL_MAP', 'MEDIUM_MAP', 'LARGE_MAP', 'HUGE_MAP', 'GIGANTIC_MAP', 'LUDIKRIS_MAP']
WALL = {'if', 'elseif', 'else', 'endif', 'start_random', 'percent_chance', 'end_random'}


# ---------------------------------------------------------------- the script as a tree
def tree(words, slips=None):
    """Plain words as their number; ('if', [(name or None, body)], first, last); ('dice', [(chance, body)], first, last, loose words before the first chance).
    Slips of the author are read past: a stray end is passed over, and what was never closed ends where the block around it ends. The first word of such a block goes into slips.
    Two names of one throw can never both be true, so an `if` with one inside an `if` with the other means that an endif was forgotten (the CM pack): the first ends there."""
    slips = set() if slips is None else slips; n = len(words)
    MINE = {'if': {'elseif', 'else', 'endif'}, 'start_random': {'percent_chance', 'end_random'}}
    group, k = {}, 0
    for i, w in enumerate(words):
        if w.text == 'if': break
        k += w.text == 'start_random'
        if w.text == '#define' and i + 1 < n: group[words[i + 1].text] = k
    clash = lambda name, open_: name in group and any(x != name and group.get(x) == group[name] for _, x in open_)
    def body(i, open_):
        """Until a word that belongs to an open block"""
        out = []
        while i < n:
            t = words[i].text
            if t in WALL and t not in MINE and any(t in MINE[o] for o, _ in open_): return out, i
            if t == 'if':
                if i + 1 < n and clash(words[i + 1].text, open_): return out, i
                arms, a = [], i; name = words[i + 1].text if i + 1 < n else ''; i += 2
                while True:
                    b, i = body(i, open_ + [('if', name)]); arms.append((name, b))
                    if i >= n or words[i].text not in MINE['if']: slips.add(a); i -= 1; break          # never closed
                    if words[i].text == 'endif': break
                    name = words[i + 1].text if words[i].text == 'elseif' else None; i += 2 if name else 1
                out.append(('if', arms, a, i)); i += 1
            elif t == 'start_random':
                a = i; loose, i = body(i + 1, open_ + [('start_random', '')]); arms = []
                while i < n and words[i].text == 'percent_chance':
                    num = i + 1 < n and re.fullmatch(r'\d+', words[i + 1].text); c = int(words[i + 1].text) if num else 0; b, i = body(i + (2 if num else 1), open_ + [('start_random', '')]); arms.append((c, b))
                if i >= n or words[i].text != 'end_random': slips.add(a); i -= 1
                out.append(('dice', arms, a, i, loose)); i += 1
            elif t in WALL: i += 1 + (t in ('elseif', 'percent_chance')); slips.add(i - 1) if t not in ('endif', 'end_random') else None; out.append(('slip', [], i - 1)) if t not in ('endif', 'end_random') else None
            else: out.append(i); i += 1
        return out, i
    return body(0, [])[0]


def slipped(nodes, slips):
    return any(not isinstance(n, int) and (n[0] == 'slip' or n[2] in slips or any(slipped(b, slips) for _, b in n[1]) or n[0] == 'dice' and slipped(n[4], slips)) for n in nodes)


def everything(nodes):
    """All plain words under these nodes"""
    for n in nodes:
        if isinstance(n, int): yield n
        else:
            for x in n[1]: yield from everything(x[1])
            if n[0] == 'dice': yield from everything(n[4])


def defines(nodes, words): return [words[n + 1].text for n in everything(nodes) if words[n].text == '#define' and n + 1 < len(words)]
def has_land(nodes, words): return any(words[n].text == '<LAND_GENERATION>' for n in everything(nodes))


# ---------------------------------------------------------------- which maps are in it
def selectors(nodes, words):
    """{name of a map: the names that must be thrown to reach it}. Dice stand before the first `if`; the map is an `if` branch with a land section."""
    thrown = {}; first = []
    for n in nodes:
        if isinstance(n, tuple) and n[0] == 'if': break
        if isinstance(n, tuple):
            first.append(n); left = 100
            for chance, b in n[1]:
                for d in defines(b, words): thrown[d] = max(thrown.get(d, 0), min(chance, left))
                left = max(0, left - chance)
    out = {}
    def walk(nodes, path):
        for n in nodes:
            if isinstance(n, int) or n[0] == 'slip': continue
            if n[0] == 'dice':
                for _, b in n[1]: walk(b, path)
                continue
            for name, b in n[1]:
                if name in thrown and has_land(b, words):
                    deeper = any(x in thrown and has_land(c, words) for m in b if isinstance(m, tuple) and m[0] == 'if' for x, c in m[1])
                    if deeper: walk(b, path + [name])
                    elif name not in out: out[name] = (path + [name], min(thrown[x] for x in path + [name]))
    walk(nodes, []); return out, thrown


# ---------------------------------------------------------------- cutting
def cut(nodes, words, want, thrown, outside):
    """The tree with only what can happen when these names are thrown. outside: names that the game or an included file may give"""
    sure, maybe = set(), set(); every = {words[i + 1].text for i, w in enumerate(words[:-1]) if w.text == '#define'}
    def walk(nodes, certain, top):
        nonlocal sure, maybe
        out = []
        for n in nodes:
            if isinstance(n, int):
                out.append(n)
                if words[n].text == '#define' and n + 1 < len(words): (sure if certain else maybe).add(words[n + 1].text)
            elif n[0] == 'slip': out.append(n)
            elif n[0] == 'dice':
                names = {d for _, b in n[1] for d in defines(b, words)}
                if top and names & set(thrown):          # the dice that choose the map
                    hit = next((b for _, b in n[1] if set(defines(b, words)) & want), None)
                    if hit: out += walk(hit, certain, False)
                    continue
                arms, left = [], 100
                for chance, b in n[1]:
                    c = min(chance, left); left -= c
                    if c > 0: arms.append((chance, b))
                if not arms: continue
                if len(arms) == 1 and arms[0][0] >= 100: out += walk(arms[0][1], certain, False)
                else: out.append(('dice', [(c, walk(b, False, False)) for c, b in arms], n[2], n[3], walk(n[4], certain, False)))
            else:
                arms, done = [], False; before = set(sure); each = []
                for name, b in n[1]:
                    if done: break
                    known = name in before
                    never = name is not None and not known and name not in maybe and name in every and name not in outside
                    if never: continue
                    if (known or name is None) and not arms: out += walk(b, certain, False); done = True; break
                    sure = set(before); arms.append((name, walk(b, True, False))); each.append(sure - before); done = known or name is None
                if arms:
                    always = set.intersection(*each) if done else set(); maybe |= set().union(*each) - always; sure = before | (always if certain else set()); maybe |= set() if certain else always
                    out.append(('if', arms, n[2], n[3]))
        return out
    return walk(nodes, True, True)


def write(nodes, words, text):
    """The tree as a script again, with the spaces and remarks that stood between the words"""
    out = []; last = [None]
    def put(i, t=None):
        a = last[0]; gap = text[words[i - 1].end if i else 0:words[i].at]          # what stood before this word
        out.append((gap if a is None or a == i - 1 or '\n' in gap else ' ') + (t or words[i].text)); last[0] = i
    def line(t): out.append('\n' + t); last[0] = -9
    def walk(nodes):
        for n in nodes:
            if isinstance(n, int): put(n)
            elif n[0] == 'slip': pass
            elif n[0] == 'if':
                for k, (name, b) in enumerate(n[1]): line('if ' + name if k == 0 else f'elseif {name}' if name else 'else'); walk(b)
                line('endif\n')
            else:
                line('start_random'); walk(n[4])
                for c, b in n[1]: line(f'percent_chance {c}'); walk(b)
                line('end_random\n')
    walk(nodes); t = ''.join(out).replace('\r\n', '\n').replace('\r', '\n')
    return re.sub(r'\n[ \t]*(\n[ \t]*)+\n', '\n\n', '\n'.join(l.rstrip() for l in t.split('\n'))).strip() + '\n'


# ---------------------------------------------------------------- the proof
def walked(nodes, words, given, dice):
    """The words that the game would read, in order"""
    have, out = set(given), []
    def walk(nodes):
        for n in nodes:
            if isinstance(n, int):
                out.append(words[n].text)
                if words[n].text == '#define' and n + 1 < len(words): have.add(words[n + 1].text)
            elif n[0] == 'slip': pass
            elif n[0] == 'if':
                b = next((b for name, b in n[1] if name is None or name in have), None)
                if b is not None: walk(b)
            else:
                walk(n[4]); b = dice(n, words)
                if b is not None: walk(b)
    walk(nodes); return out


def proven(nodes, words, want, thrown, text, outside):
    """Same words from the pack and from the written cut? The dice fall alike because they are keyed by what stands on them."""
    w2, _, sick = D.lex(text); n2 = tree(w2)
    def die(seed, steer):
        def dice(n, words):
            names = {d for _, b in n[1] for d in defines(b, words)}
            if steer and names & set(thrown) and n[2] in heads: return next((b for _, b in n[1] if set(defines(b, words)) & want), None)
            left, arms = 100, []
            for c, b in n[1]:
                c = min(c, left); left -= c
                if c: arms.append((c, b))
            if not arms: return None
            key = str([c for c, _ in arms]); roll = random.Random(f'{seed}{key}').randrange(100)
            for c, b in arms:
                if roll < c: return b
                roll -= c
        return dice
    heads = set()
    for n in nodes:
        if isinstance(n, tuple) and n[0] == 'if': break
        if isinstance(n, tuple): heads.add(n[2])
    for k in range(42):
        rng = random.Random(k); given = {SIZES[k % 7], *rng.sample(['REGICIDE', 'DEATH_MATCH', '2_PLAYER_GAME', '4_PLAYER_GAME', 'TEAM_GAME', *sorted(outside)], 3)}
        if walked(nodes, words, given, die(k, True)) != walked(n2, w2, given, die(k, False)): return False
    return True


def outside_of(words, every):
    """Names that an included file of the game may define: the themes of random_map.def, if anything is included"""
    return {n for n in every if re.fullmatch(r'\w*_MAP|\w*_SEASON|\w*_GAME|REGICIDE|DEATH_MATCH|NOMAD|UP_\w+|DE_AVAILABLE', n)}


def split(path):
    """[(name, text, names thrown)] of one file; [] if it is a single map"""
    text = (ROOT / path).read_text(encoding='utf-8', errors='replace'); words, *_ = D.lex(text)
    slips = set(); nodes = tree(words, slips)
    found, thrown = selectors(nodes, words)
    if len(found) < 2: return path, [], 'single', len(found)
    live = {n: p for n, (p, c) in found.items() if c > 0}; out, bad = [], 0; outside = outside_of(words, {words[i + 1].text for i, w in enumerate(words[:-1]) if w.text == '#define'}) - set(thrown)
    for name, path_ in live.items():
        want = set(path_); kept = cut(nodes, words, want, thrown, outside); got = write(kept, words, text)
        if proven(nodes, words, want, thrown, got, outside): out.append((name, got, slipped(kept, slips)))
        else: bad += 1
    return path, out, f'{bad} cuts not proven' if bad else '', len(found)


# ---------------------------------------------------------------- the shelf of single maps
squeeze = lambda t: ' '.join(t.split())
def bare(text): return squeeze(' '.join(w.text for w in D.lex(text)[0]))
def shapes(text): return {squeeze(b) for b in re.findall(r'create_\w+[^{}\n]*\n?\s*\{[^{}]*\}', re.sub(r'/\*.*?\*/', ' ', text, flags=re.S)) if len(squeeze(b)) > 60}


def index(): return list(csv.DictReader((ROOT / 'single_maps/index.csv').read_text(encoding='utf-8').splitlines()))
def all_maps():
    """[(path, text, family)]: every file of rms/ that is one map, and every sound cut of a pack; each script once. Maps of one family share at least half of the blocks that shape their land; blocks that more than 12 maps hold are common property and prove nothing."""
    rows = index(); packs = {r['pack'] for r in rows}; out, seen = [], set()
    names = [str(f.relative_to(ROOT)) for f in sorted((ROOT / 'rms').rglob('*.rms'), key=str)]
    for n in [n for n in names if n not in packs] + [r['file'] for r in rows if r['file'] and r['slip'] == 'no']:
        t = (ROOT / n).read_text(encoding='utf-8', errors='replace'); key = re.sub(r'\s+', '', re.sub(r'/\*.*?\*/', '', t, flags=re.S))
        if key not in seen: seen.add(key); out.append((n, t))
    sets_ = [{b for b in shapes(t) if not b.startswith('create_object')} for _, t in out]; held = collections.Counter(b for s in sets_ for b in s); sets_ = [{b for b in s if held[b] <= 12} for s in sets_]; where = collections.defaultdict(list); boss = list(range(len(out)))
    def top(i):
        while boss[i] != i: boss[i] = boss[boss[i]]; i = boss[i]
        return i
    for i, s in enumerate(sets_):
        for b in s: where[b].append(i)
    for i, s in enumerate(sets_):
        near = collections.Counter(j for b in s for j in where[b] if j < i)
        for j, c in near.items():
            if c >= 2 and c * 2 >= min(len(s), len(sets_[j])) and c * 4 >= max(len(s), len(sets_[j])): boss[top(i)] = top(j)
    return [(n, t, top(i)) for i, (n, t) in enumerate(out)]


def taught(*folders):
    """Every block of script that the lessons show"""
    import json
    out = set()
    for d in folders:
        for f in (ROOT / d).glob('*.jsonl'):
            for l in f.read_text(encoding='utf-8').splitlines():
                for c in json.loads(l)['contents']:
                    for x in c['parts']: out |= shapes(x['text']) if 'create_' in x['text'] else set()
    return out


_halls = None
def halls():
    """(maps that may teach, maps of the old exams, fresh maps for new exams), each [(path, text)], and {path: family}. A family is never in two of them.
    Old: families that the two workshop exams touch. Fresh: 60 families of which no lesson in training/ has shown a block of their own."""
    global _halls
    if _halls: return _halls
    fixed = ROOT / 'single_maps/halls.csv'          # settled once, so that new lessons cannot move a map from one hall to another. Delete it only to settle anew.
    if fixed.exists():
        rows = list(csv.DictReader(fixed.open(encoding='utf-8'))); read = lambda h: [(r['file'], (ROOT / r['file']).read_text(encoding='utf-8', errors='replace')) for r in rows if r['hall'] == h]
        _halls = read('teach'), read('old exams'), read('new exams'), {r['file']: r['family'] for r in rows}; return _halls
    import json
    M = all_maps(); S = [shapes(t) for _, t, _ in M]; held = collections.Counter(b for s in S for b in s); own = [{b for b in s if held[b] <= 12} for s in S]
    tasks = [json.loads(l) for f in ('workshop', 'workshop_2') for l in (ROOT / f'exam/{f}.jsonl').read_text(encoding='utf-8').splitlines()]; old = {k for (n, _, k) in M if n in {t.get('map') for t in tasks}}
    for t in tasks:
        b = {x for x in shapes(t.get('model_answer') or '') if held[x] <= 12}
        old |= {k for (_, _, k), s in zip(M, own) if b and len(b & s) * 2 >= len(b)}
    shown = taught('training'); spoilt = {k for (_, _, k), s in zip(M, own) if s & shown}; free = sorted({k for (_, _, k), s in zip(M, own) if len(s) >= 5} - spoilt - old); fresh = set(random.Random(60).sample(free, 60))
    _halls = [(n, t) for n, t, k in M if k not in old | fresh], [(n, t) for n, t, k in M if k in old], [(n, t) for n, t, k in M if k in fresh], {n: k for n, _, k in M}
    return _halls


if __name__ == '__main__':
    files = [str(p.relative_to(ROOT)) for p in sorted((ROOT / 'rms').rglob('*.rms'), key=str)]; files.sort(key=lambda f: -(ROOT / f).stat().st_size)
    with ProcessPoolExecutor(4) as pool: got = [g for g in pool.map(split, files) if g[3] > 1]
    assert all(g[1] and not g[2] for g in got), [(g[0], g[2]) for g in got if g[2]]
    home = ROOT / 'single_maps'; shutil.rmtree(home, ignore_errors=True); rows, kept, used = [], {}, set()
    cuts = [(path, name, text, slip, len(cs)) for path, cs, _, _ in got for name, text, slip in cs]; cuts.sort(key=lambda c: (c[3], c[4] > 1, 'aoc-rms-master' in c[0], c[0], c[1]))          # sound ones first, then those with a name of their own
    for path, name, text, slip, many in cuts:
        key = bare(text); f = kept.get(key)
        if not f:
            f = f'single_maps/{re.sub(r"[^A-Za-z0-9]+", "_", Path(path).stem if many > 1 else Path(path).parent.name).strip("_")}/{re.sub(r"[^A-Za-z0-9_()@. -]+", "_", name if many > 1 else Path(path).stem)}.rms'
            while f in used: f = f[:-4] + '_b.rms'
            used.add(f); kept[key] = f; (ROOT / f).parent.mkdir(parents=True, exist_ok=True); (ROOT / f).write_text(text, encoding='utf-8'); rows.append([f, name, path, 'yes' if slip else 'no', ''])
        else: rows.append(['', name, path, 'yes' if slip else 'no', f])
    with (home / 'index.csv').open('w', newline='', encoding='utf-8') as h: w = csv.writer(h, lineterminator='\n'); w.writerow(['file', 'switch', 'pack', 'slip', 'same_as']); w.writerows(rows)
    shelf = collections.Counter(Path(r[0]).parent.name for r in rows if r[0]); slips = sum(r[3] == 'yes' for r in rows if r[0])
    (home / 'README.md').write_text(f'# Single maps, cut out of the packs\n\n{len(got)} files in `rms/` hold several maps each and throw dice to choose one. Here every map stands alone: **{len(kept)} different maps** from {len(rows)} cuts. They are the work of their authors, named in the packs; only the switch that chooses between them is gone.\n\nEach cut was proven by program: pack and cut read the same words, on seven map sizes, with the same dice. None was played again in the game. {slips} have a slip of their author in them, such as an `if` that is never closed; they are marked in `index.csv` and do not teach.\n\nMade by `scripts/split_packs.py`. The originals in `rms/` are untouched.\n\n| Folder | Maps |\n|---|---|\n' + '\n'.join(f'| [{k}]({k}) | {v} |' for k, v in sorted(shelf.items())) + '\n', encoding='utf-8')
    M = all_maps(); print(len(got), 'packs;', len(rows), 'cuts;', len(kept), 'different;', slips, 'with slips;', len(M), 'maps in all, in', len({f for *_, f in M}), 'families', collections.Counter(f for *_, f in M).most_common(4)); print(dict(shelf))
