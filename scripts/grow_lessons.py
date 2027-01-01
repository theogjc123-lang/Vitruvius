"""How a finished map grows: a real map without one of its parts, a wish, and the author's own part. Writes next_class/grow_v1.jsonl, its _sources.csv and next_class/exam_grow.jsonl.

    python3 scripts/grow_lessons.py
    python3 scripts/grow_lessons.py mark answers.jsonl

Nothing is invented: every piece stood in that map. Each is put back by colab/grow.py before it may become a lesson, and the map must then read, word for word, as its author wrote it."""
import collections, csv, json, random, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import grow as W, great as G, split_packs as S, variant_lessons as V
D = G.D; KNOWN = G.library.check_rms.load_names(); EACH = 'set_place_for_every_player'; OUT = ROOT / 'next_class'; fence = lambda c: f'```rms\n{c}\n```'
SIZES = S.SIZES; SIZE = set(SIZES) | {'MAPSIZE_' + x for x in 'MINI TINY SMALL MEDIUM NORMAL LARGE HUGE GIANT MASSIVE ENORMOUS COLOSSAL INCREDIBLE MONSTROUS LUDICROUS'.split()}
FISH = re.compile(r'SHORE_FISH|TUNA|SALMON|SNAPPER|DORADO|PERCH|MARLIN\d|GREAT_FISH\w*|(?:DLC_)?TURTLE\w*|(?:DLC_)?BOX_?TURTLE\w*')
TREE = re.compile(r'\w*TREE|S_STRAGGLER|STRAGGLER\w*'); HUNT = re.compile(r'DEER|BOAR|ELEPHANT|RHINO\w*|ZEBRA|OSTRICH|IBEX|JAVELINA|GAZELLE|DLC_\w*(?:DEER|BOAR|RHINO|IBEX|OSTRICH|ZEBRA|ELEPHANT)')
BIRD = re.compile(r'HAWK|\w*EAGLE|CROW|VULTURE|MACAW|STORK|BUTTERFLY\w*|\w*FALCON|SEAGULLS'); MODES = {'EMPIRE_WARS': 'Empire Wars', 'DEATH_MATCH': 'Death Match', 'REGICIDE': 'Regicide', 'KING_OT_HILL': 'King of the Hill', 'CAPTURE_THE_RELIC': 'Capture the Relic', 'BATTLE_ROYALE': 'Battle Royale', 'INFINITE_RESOURCES': 'infinite resources', 'AI_PLAYERS': 'computer players', 'WONDER_RACE': 'Wonder Race', 'SUDDEN_DEATH': 'Sudden Death', 'ANTIQUITY_MODE': 'Antiquity Mode'}


def theme(x):
    """What one item of the script is for, or None"""
    t = x['text']; n = [o for o in x['names'] if o not in ('SCOUT',)]
    if x['kind'] == 'if':
        arms = set(re.findall(r'\b(?:if|elseif)\s+(\w+)', t)); first = re.match(r'if\s+(\w+)', t); first = first and first[1]
        if first in MODES and n: return 'mode ' + first if len(arms) == 1 and not re.search(r'\b(?:else|elseif)\b', t) else None
    if x['section'] == 'OBJECTS_GENERATION' and n and x['kind'] in ('block', 'if'):
        every = lambda test: all(test(o) for o in n); near = EACH in t
        if every(lambda o: o == 'RELIC'): return 'relics'
        if every(lambda o: o in V.PREY): return 'beasts'
        if every(lambda o: FISH.fullmatch(o)): return 'fish'
        if every(lambda o: o in ('GOLD', 'STONE')): return 'mines at home' if near else 'mines in the field'
        if every(lambda o: HUNT.fullmatch(o)): return 'game at home' if near else 'game in the field'
        if every(lambda o: re.fullmatch(V.HERD, o)): return 'herds' + ('' if near else ' in the field')
        if every(lambda o: BIRD.fullmatch(o)): return 'birds'
        if every(lambda o: TREE.fullmatch(o)): return 'loose trees'
        if every(lambda o: o.lower() in KNOWN and re.search('FLOWER|PLANT|GRASS|ROCK|BUSH|SHRUB|CACTUS|RUIN|SKELETON|STATUE|PATH|LILY|REEDS?|STUMP|FERN|WRECK|CRATER|MOUNTAIN', o)): return 'ornaments'
    if x['section'] == 'TERRAIN_GENERATION' and x['kind'] in ('block', 'if') and n:
        return 'woods' if all(re.search('FOREST|JUNGLE|BAMBOO|PALM|PINE|OAK|WOOD|ACACIA|MANGROVE|BAOBAB', o) for o in n) else 'ground'


ASK = {'relics': ['There are no relics yet. Give monks something to do.', 'Add relics, please.', 'I want relics on this map, out in the open.'], 'beasts': ['It is too safe out there. Add wild beasts.', 'Put some wolves or other beasts into the field.', 'A lone scout should be in danger. Add predators.'],
 'fish': ['The water is empty. Put fish into it.', 'Make fishing worth the boats.', 'Add fish, please.'], 'mines at home': ['Each player needs more to mine at home.', 'Add mines near every town.', 'The players have too little gold or stone at home. Help them, all alike.'], 'mines in the field': ['Give the players something in the field to fight for.', 'There should be mines outside the towns, for the later game.', 'When the mines at home are empty, nothing is left. Change that.'],
 'game at home': ['Give every player something to hunt.', 'The early food is thin. Add game near every town.', 'Add hunting for each player.'], 'game in the field': ['Put game into the open country.', 'I want hunting out in the field, for whoever gets there first.'], 'herds': ['Every player should have a herd.', 'The herds are missing. Add them for every player.'], 'herds in the field': ['Scatter some herds for the scouts to find.', 'Reward good scouting with animals out on the map.'],
 'birds': ['Make the sky alive.', 'Add some birds, only for beauty.'], 'loose trees': ['The open ground is too bare. Scatter single trees.', 'Add loose trees.', 'Every builder needs a little wood at hand. Add single trees.'], 'ornaments': ['It works, but it looks empty. Add ornaments.', 'Make the ground prettier with small things.', 'Dress the map up a little.'],
 'woods': ['Add woods.', 'There is too little forest. Add more.', 'I want more trees to cut, and walls of forest.'], 'ground': ['The ground looks painted with one brush. Mix it.', 'Make the ground more varied.', 'Add patches of other ground.'],
 'cliffs': ['Add cliffs.', 'I want steep rock that armies must walk around.', 'Give the map cliffs.'], 'hills': ['It is flat as a table. Add hills.', 'Add hills, so that high ground counts.', 'Give the land some height.'], 'roads': ['Make sure that the players can reach each other.', 'Connect the players.', 'Add the connections between the lands.'],
 'sizes': ['On Medium it is right, but it does not change with the size of the map. Mend that.', 'Make this fit for every map size.', 'We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.'], 'players': ['Let this follow the number of players.', 'It is made for one number of players only. Make it fit for the others.'], 'looks': ['It always looks the same. Let the game choose between several looks.', 'Give this map other looks beside this one, chosen by dice.', 'I am tired of always the same ground. Let it change from game to game.']}
MODE = ['Make the map fit for {m} too.', 'We also want to play {m} on it. Add what is missing.', 'Let it work with {m} as well. Other games must stay as they are.']
SAID = {'mines at home': 'mines near every town', 'mines in the field': 'mines in the field', 'game at home': 'game near every town', 'game in the field': 'game in the open', 'herds': 'the herds of the players', 'herds in the field': 'herds in the field', 'beasts': 'the wild beasts', 'ground': 'patches of other ground', 'hills': 'the hills', 'cliffs': 'the cliffs', 'roads': 'the connections', 'woods': 'the woods'}


# ---------------------------------------------------------------- taking a part out
def lone(text, x):
    """Does the item have its lines for itself?"""
    L = text.split('\n'); return L[x['first'] - 1].strip().startswith(x['text'].split('\n')[0].strip()[:30]) and re.sub(r'/\*.*?\*/', '', L[x['last'] - 1]).rstrip().endswith(x['text'].split('\n')[-1].strip()[-20:])
def remark_above(L, a):
    """The first line of a remark that belongs to line a"""
    b = a
    while b > 1 and re.fullmatch(r'\s*/\*(?:(?!\*/).)*[A-Za-z](?:(?!\*/).)*\*/\s*', L[b - 2]) and '---' not in L[b - 2] and '***' not in L[b - 2]: b -= 1
    return b


def cut_out(text, a, b):
    """(the map without the lines a to b, the line after which they stood, the piece)"""
    L = text.split('\n'); head, piece, tail = L[:a - 1], L[a - 1:b], L[b:]
    while tail and not tail[0].strip() and (not head or not head[-1].strip()): tail = tail[1:]
    return '\n'.join(head + tail), len(head), '\n'.join(piece).strip('\n')


def words(t): return [w.text for w in D.lex(t)[0]]
def free(piece, rest):
    """Does nothing outside need what this piece defines?"""
    names = set(re.findall(r'#(?:define|const)\s+(\w+)', piece)) | {f'actor_area {n}' for n in re.findall(r'(?<!avoid_)\bactor_area\s+(\d+)', piece)}; areas = {n.split()[1] for n in names if n.startswith('actor_area ')}; bare = re.sub(r'/\*.*?\*/', ' ', rest, flags=re.S)
    if any(re.search(rf'\b{n}\b', bare) for n in names if not n.startswith('actor_area ')): return False
    if areas & set(re.findall(r'(?:avoid_actor_area|actor_area_to_place_in)\s+(\d+)', bare)): return False
    soils = set(re.findall(r'create_terrain\s+(\w+)', piece)); there = set(re.findall(r'(?:create_terrain|terrain_type|base_terrain)\s+(\w+)', re.sub(r'(?s)create_terrain\s+\w+\s*\{[^}]*\}', lambda m: 'create_terrain ' + m[0].split()[1], bare)))
    return not any(s not in there and re.search(rf'\b{s}\b', bare) for s in soils)


def removals(text):
    """[(theme, first, last, its items)]: runs of items of one kind, and whole sections"""
    its = W.items(text); out = []; L = text.split('\n'); i = 0
    while i < len(its):
        k = theme(its[i]); j = i
        while k and j + 1 < len(its) and theme(its[j + 1]) == k and its[j + 1]['deep'] == its[i]['deep'] and j - i < 5: j += 1
        if k and all(lone(text, x) for x in its[i:j + 1]): out.append((k, remark_above(L, its[i]['first']), its[j]['last'], its[i:j + 1]))
        i = max(i, j) + 1
    for i, x in enumerate(its):          # a long part for one mode, which the outline shows from the inside
        m = x['kind'] == 'arm' and re.fullmatch(r'if (\w+)', x['label'])
        if not m or m[1] not in MODES: continue
        j = next((j for j in range(i + 1, len(its)) if its[j]['deep'] == x['deep'] and its[j]['kind'] == 'arm'), None)
        if j and its[j]['label'].startswith('endif') and sum(len(l) + 1 for l in L[x['first'] - 1:its[j]['last']]) < 7500 and any(y['names'] for y in its[i:j]): out.append(('mode ' + m[1], remark_above(L, x['first']), its[j]['last'], its[i:j + 1]))
    heads = [x for x in its if x['kind'] == 'section']
    for k, h in enumerate(heads):
        name = {'CLIFF_GENERATION': 'cliffs', 'ELEVATION_GENERATION': 'hills', 'CONNECTION_GENERATION': 'roads'}.get(h['label'].strip('<>')); end = heads[k + 1]['first'] - 1 if k + 1 < len(heads) else len(L); inside = [x for x in its if h['first'] < x['first'] <= end]
        if name and inside and not h['deep'] and sum(x['label'] == h['label'] for x in heads) == 1 and not any(x['deep'] or x['kind'] == 'arm' for x in inside): out.append((name, h['first'], inside[-1]['last'], inside))
    return out


def collapse(text, names, rng):
    """Edits that leave one arm of every condition that asks only these names: [(first line, last line, old, new)], for whole items"""
    L = text.split('\n'); out = []
    for x in W.items(text):
        if x['kind'] not in ('block', 'if') or not lone(text, x): continue
        ws, *_ = D.lex(x['text']); slips = set(); tree = S.tree(ws, slips); hit = 0
        if slips: return []
        def walk(ns):
            nonlocal hit; got = []
            for n in ns:
                if isinstance(n, tuple) and n[0] == 'if':
                    asked = {a for a, _ in n[1] if a}
                    if asked & names:
                        if not asked <= names or len(n[1]) < 2: hit = -99; got.append(n); continue
                        arm = None if names <= set(MODES) and len(n[1]) > 2 else next((b for a, b in n[1] if a in KEEP), None) or next((b for a, b in n[1] if a is None), None)
                        if arm is None: hit = -99; continue
                        hit += 1; got += walk(arm); continue
                    got.append(('if', [(a, walk(b)) for a, b in n[1]], n[2], n[3]))
                elif isinstance(n, tuple) and n[0] == 'dice': got.append(('dice', [(c, walk(b)) for c, b in n[1]], n[2], n[3], walk(n[4])))
                else: got.append(n)
            return got
        new = walk(tree)
        if hit < 0: return [] if names is not SIZE else out
        if hit: out.append((x['first'], x['last'], '\n'.join(L[x['first'] - 1:x['last']]), S.write(new, ws, x['text']).strip('\n'), x))
    return out
KEEP = {'MEDIUM_MAP', 'MAPSIZE_MEDIUM', 'MAPSIZE_NORMAL', '4_PLAYER_GAME'}


def smaller(text, edits):
    """The map before it grew, and where each new piece belongs in it: (small, [(first, last, piece)])"""
    L = text.split('\n'); places = []; move = 0
    for a, b, old, new, *_ in sorted(edits):
        n = new.split('\n') if new else []; a2, b2 = a + move, b + move; L[a2 - 1:b2] = n; places.append((a2, a2 + len(n) - 1, old)); move += len(n) - (b - a + 1)
    return '\n'.join(L), places


def detail(items_):
    """What the piece holds, said in a few words with its numbers"""
    out = []
    for x in items_:
        for b in V.blocks(x['text']):
            if b[5] or b[0] not in ('create_object', 'create_terrain') or 'if' in b[2].split() or 'rnd(' in b[2] or 'start_random' in b[2]: continue
            n, g, low, share = V.number(b[2], 'number_of_objects'), V.number(b[2], 'number_of_groups'), V.number(b[2], 'min_distance_to_players'), V.number(b[2], 'land_percent'); who = b[1].lower().replace('dlc_', '').replace('_', ' ')
            if b[0] == 'create_terrain': out.append(f'{who}' + (f', {share} percent' if share else '') + (f' in {V.number(b[2], "number_of_clumps")} clumps' if V.number(b[2], 'number_of_clumps') else '')); continue
            out.append(who + (', as many as find room' if max(n or 0, g or 0) > 900 else f': {g} groups of {n}' if g and n and g > 1 and n > 1 else f': {n or g}' if n or g else '') + (' for every player' if EACH in b[2] else '') + (f', at least {low} tiles from the players' if low else ''))
    return '; '.join(out[:5])


def mode_way(m, t):
    """'without': the mode leaves something out; 'other': it has its own instead; 'more': it has something besides"""
    bare = re.sub(r'/\*.*?\*/', ' ', t, flags=re.S); return 'without' if re.search(rf'\bif\s+{m}\s+else\b', bare) else 'other' if re.search(rf'\bif\s+{m}\b', bare) and not re.match(rf'\s*if\s+{m}\b', bare) or re.search(r'\belse\b', bare) else 'more'
def sections_of(items_): return list(dict.fromkeys(x['section'] for x in items_))
def reason(kind, its):
    """One or two true sentences about the place and the piece"""
    t = '\n'.join(x['text'] for x in its); ws = set(re.findall(r'[a-z_]+', t)); out = []
    if kind.startswith('mode '):
        m = kind[5:]; way = mode_way(m, t); out.append({'without': f'There is no word for "not", so the first half after `if {m}` stays empty, and `else` serves every other game. They stay as they were.', 'other': f'What stands after `if {m}` counts in that mode, and what stands after `else` in all other games. They stay as they were.'}.get(way, f'All of it stands in `if {m}`, so every other game stays as it was.'))
    elif kind == 'sizes': out.append('The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.')
    elif kind == 'players': out.append('The game asks the numbers of players in order and takes the first that is true. For four players nothing changes.')
    elif kind == 'looks': out.append('The dice are thrown once, at the top. Every place below asks for the same name, so the ground and the woods always belong together.')
    elif kind in ('cliffs', 'hills', 'roads'): out.append('It is a section of its own, and it stands where the game expects it.')
    elif sections_of(its) == ['OBJECTS_GENERATION']: out.append('Objects are placed in the order of the script, so what stands above has already taken its ground.')
    elif sections_of(its) == ['TERRAIN_GENERATION']: out.append('Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.')
    if 'temp_min_distance_group_placement' in ws: out.append('`temp_min_distance_group_placement` keeps the groups of one block apart.')
    elif EACH in ws: out.append(f'`{EACH}` gives the same to each player.')
    elif 'set_scaling_to_map_size' in ws: out.append('`set_scaling_to_map_size` makes the number grow with the map.')
    elif 'set_avoid_player_start_areas' in ws: out.append('`set_avoid_player_start_areas` keeps it away from the towns.')
    return ' '.join(out[:2])


def growths(task):
    """Every way in which this map can have grown: [(kind, small map, [(first, last, piece)], items, name)]"""
    name, t = task; out = []; bare = re.sub(r'/\*.*?\*/', ' ', t, flags=re.S); rng = random.Random(name)
    def add(kind, edits, its):
        small, places = smaller(t, edits); ans = '\n\n'.join(say(a, b, c) for a, b, c in places)
        if not 60 < sum(len(c) for _, _, c in places) < 7500 or any('```' in c for *_, c in places): return
        again, why = W.put(small, ans, KNOWN)
        if again is None or words(again) != words(t) or V.worse(small, t) and not kind.startswith('mode') and not kind == 'sizes': return
        if [x for x in G.library.unfinished(small) if x not in G.library.unfinished(t) and not (kind == 'relics' and 'relics' in x)]: return
        out.append((kind, small, places, its, name))
    todo = removals(t); by = collections.defaultdict(list)          # of a giant, some of each kind are enough
    for x in todo: by[x[0]].append(x)
    for kind, a, b, its in [x for xs in by.values() for x in rng.sample(xs, min(3 if len(t) < 60000 else 2, len(xs)))]:
        small, n, piece = cut_out(t, a, b)
        if free(piece, small): add(kind, [(a, b, piece, '')], its)
    for m in MODES:
        for e in (collapse(t, {m}, rng) if re.search(rf'\bif {m}\b', bare) else [])[:2]:
            real = [n for n in e[4]['names'] if not re.search('PLACEHOLDER|^PH_|BLOCKER', n)]; m2 = re.search(rf'\bif\s+{m}\b(.*?)\belse\b(.*?)\bendif\b', re.sub(r'/\*.*?\*/', ' ', e[2], flags=re.S), re.S)
            if e[3].strip() and real and not (m2 and m2[1].split() == m2[2].split()): add('mode ' + m, [e[:4]], [e[4]])
    one = collapse(t, SIZE, rng)
    for e in rng.sample(one, min(3, len(one))): add('sizes', [e[:4]], [e[4]])
    if 2 <= len(one) <= 4: add('sizes', [e[:4] for e in one], [e[4] for e in one])
    many = {f'{n}_PLAYER_GAME' for n in range(1, 9)}
    for e in collapse(t, many, rng)[:2]: add('players', [e[:4]], [e[4]])
    for x in W.items(t):          # dice that choose a look
        if x['kind'] != 'dice' or x['section'] and x['section'] not in ('PLAYER_SETUP', 'LAND_GENERATION') or not lone(t, x): continue
        looks = re.findall(r'percent_chance\s+\d+\s+#define\s+(\w+)', x['text'])
        if len(looks) < 2 or len(re.findall('#', x['text'])) != len(looks): continue
        KEEP.clear(); KEEP.update({'MEDIUM_MAP', 'MAPSIZE_MEDIUM', 'MAPSIZE_NORMAL', '4_PLAYER_GAME', looks[0]}); got = collapse(t, set(looks), rng)
        if 1 <= len(got) <= 9 and not any(re.search(rf'\b{n}\b', smaller(t, [e[:4] for e in got] + [(x['first'], x['last'], '', '')])[0]) for n in looks): add('looks', [(x['first'], x['last'], '\n'.join(t.split('\n')[x['first'] - 1:x['last']]), '')] + [e[:4] for e in got], [x] + [e[4] for e in got])
        KEEP.discard(looks[0]); break
    return out


def say(a, b, piece): return (f'After line {b}:' if a > b else f'Instead of lines {a} to {b}:') + '\n' + fence(piece)
def nth(small, a):
    """A place for a reader without line numbers"""
    its = [x for x in W.items(small) if x['last'] < a]
    if not its: return 'At the very top'
    x = its[-1]; same = [y for y in W.items(small) if y['label'] == x['label']]; n = same.index(x) + 1
    which = '' if len(same) == 1 else f'{ {1: "first", 2: "second", 3: "third"}.get(n, f"{n}th") } '
    what = {'section': f'Right below the {which}line `{x["label"]}`', 'block': f'After the {which}block `{x["label"].replace(" for every player", "")}`', 'dice': f'After the {which}`end_random`', 'line': f'After the line `{x["label"]}`', 'arm': f'After the line `{x["label"]}`'}.get(x['kind'], f'After the {which}`endif` of `{x["label"].split(":")[0].split(" / ")[0]}`')
    return what
def up(t): return t[0].upper() + t[1:]
def wish_of(kind, its, rng, small=''):
    if kind.startswith('mode '):
        m = MODES[kind[5:]]; t = '\n'.join(x['text'] for x in its); way = mode_way(kind[5:], t); what = G.tell([n.lower().replace('dlc_', '').replace('_', ' ') for x in its for n in x['names'] if not re.search('PLACEHOLDER|^PH_|BLOCKER', n)], 4); what = f'the part with {what}'
        if way == 'without': return up(rng.choice([f'In {m}, leave out {what}.', f'With {m} nobody needs {what}. Take it away there, but only there.', f'{m} should do without {what}. Every other game keeps it.']))
        if way == 'other': return rng.choice([f'In {m}, {what} should be different from the other games.', f'Give {m} its own version of {what}.'])
        if re.search(rf'\b{kind[5:]}\b', small): return rng.choice([f'For {m} something is still missing: {what}.', f'The map knows {m} already. Now add {what} for it.'])
        return rng.choice(MODE).format(m=m)
    w = rng.choice(ASK[kind]); d = detail(its) if kind not in ('sizes', 'players', 'looks') and rng.random() < .6 else ''
    if kind in ('sizes', 'players') and len(its) == 1: w = rng.choice([w, f'Look at `{its[0]["label"].replace(" for every player", "")}`. ' + w])
    return w + (f' I think of this: {d}.' if d else '')


def lines_of(t): return {re.sub(r'\s+', ' ', l).strip() for l in t.split('\n') if len(l.strip()) > 3 and not l.strip().startswith(('/*', 'elseif', 'if ', 'endif', 'set_', 'number_of', 'min_dist', 'max_dist'))}
def host_large(task):
    name, raw = task; t = V.W.tidy(raw)
    t = re.sub(r'/\*(?:(?!/\*|\*/).)*\*/[ \t]*\n?', lambda m: '' if V.LINK.search(m[0]) else m[0], t, flags=re.S)
    return None if V.LINK.search(t) or '\ufffd' in t or '```' in t or '#include ' in t else (name, t)
PACKED = re.compile(r'(?i)giga ?random|mega ?random|map ?pack|maps? in this|thank|MAPS USED|http|credit')
def unpacked(got):
    """A map that was cut out of a pack is one map: the remarks about the pack do not belong to it."""
    if not got: return got
    name, t = got; t = t.replace('\ufeff', '')
    if name.startswith('single_maps/'): t = re.sub(r'/\*(?:(?!/\*|\*/).)*\*/[ \t]*\n?', lambda m: '' if PACKED.search(m[0]) else m[0], t, flags=re.S)
    return name, re.sub(r'\n{3,}', '\n\n', t).strip()
def work(task):
    """All growths of one map, or none if it is not sound"""
    got = unpacked(V.host(task) if len(task[1]) < 24000 else host_large(task))
    try: return growths(got) if got else []
    except (IndexError, ValueError, KeyError): return []


def lesson_lines(g, rng):
    kind, small, places, its, name = g; wish = wish_of(kind, its, rng, small); uses = {w for *_, c in places for w in re.findall(r'\b[A-Z][A-Z0-9_]{2,}\b', c)}; show = [(a, b) for a, b, _ in places if a <= b]
    return W.question(wish, small, sections_of(its), show, uses, near=places[0][0]), f'{reason(kind, its)}\n\n' + '\n\n'.join(say(*p) for p in places)
def lesson_chat(g, rng):
    """The map stands in the question, and the reader changes it by hand"""
    kind, small, places, its, name = g; wish = wish_of(kind, its, rng, small); parts = []
    for a, b, c in places: old = '\n'.join(small.split('\n')[a - 1:b]); parts.append(f'{nth(small, a)}, put this in:\n\n{fence(c)}' if a > b else f'Take this out:\n\n{fence(old)}\n\nand put this in its place:\n\n{fence(c)}')
    out = parts[0] if len(parts) == 1 else '\n\n'.join(f'**{i}.** {p}' for i, p in enumerate(parts, 1)); return f'{wish}\n\n{fence(small)}', f'{out}\n\n{reason(kind, its)} I have read it, not played it.'
def lesson_whole(g, rng, t):
    kind, small, places, its, name = g; return f'{wish_of(kind, its, rng, small)} Give me the whole map.\n\n{fence(small)}', f'{fence(t)}\n\n{reason(kind, its)} The rest is as it was. I have read it, not played it.'


def steps(task):
    """One small map that grows in three or four steps, a wish at a time, and is then given whole"""
    got = unpacked(V.host(task))
    if not got or len(got[1]) > 11500: return
    name, t = got; rng = random.Random('steps' + name); parts = [p for p in removals(t) if p[0] not in ('mines at home',)]; rng.shuffle(parts); took = []; seen = set()
    for p in parts:
        if p[0] in seen or any(a <= p[2] and p[1] <= b for _, a, b, _ in took): continue
        L = t.split('\n'); gone = [(a, b, '\n'.join(L[a - 1:b]), '') for _, a, b, _ in took + [p]]; small, _ = smaller(t, gone); pieces_ = [x[2] for x in gone]
        if not all(free(x, small + '\n' + '\n'.join(y for y in pieces_ if y is not x)) and 60 < len(x) < 3000 for x in pieces_) or G.library.unfinished(small) != G.library.unfinished(t) or V.worse(small, t): continue
        took.append(p); seen.add(p[0])
        if len(took) == 4: break
    if len(took) < 3: return
    rng.shuffle(took); L = t.split('\n'); turns = []; now = [(a, b, '\n'.join(L[a - 1:b]), '') for _, a, b, _ in took]; first = smaller(t, now)[0]
    for i, (kind, a, b, its) in enumerate(took):
        small = smaller(t, [x for x in now if x[0] not in [y[1] for y in took[:i]]]); order = sorted(x[0] for x in now if x[0] not in [y[1] for y in took[:i]]); place = small[1][order.index(a)]; wish = wish_of(kind, its, rng, small[0])
        full, why = W.put(small[0], say(*place), KNOWN)
        if full is None: return
        turns += [(wish + f'\n\n{fence(small[0])}') if i == 0 else rng.choice(['Good. ', 'That works. ', 'Now this: ', 'Thank you. Next: ']) + wish, f'{nth(small[0], place[0])}, put this in:\n\n{fence(place[2].strip(chr(10)))}\n\n{reason(kind, its)}']
    if words(full) != words(t): return
    turns += [rng.choice(['That is all. Give me the whole map now, please.', 'Now the whole file, with everything in it.']), f'Here it is, with {V.both([SAID.get(k, MODES.get(k[5:], k)) if k.startswith("mode ") or k in SAID else k for k, *_ in took])} in their places:\n\n{fence(t)}\n\nI have read it, not played it. Make it a few times and look at it before you show it to friends.']
    return [k for k, *_ in took], turns, name


def build():
    teach, _, fresh, family = S.halls(); rng = random.Random(2027)
    with ProcessPoolExecutor(4) as pool: big = sorted(teach, key=lambda x: -len(x[1])); every = [g for gs in pool.map(work, big, chunksize=2) for g in gs]; walks = [x for x in pool.map(steps, [x for x in teach if len(x[1]) < 14000], chunksize=8) if x]; exam = [g for gs in pool.map(work, fresh, chunksize=2) for g in gs]
    return every, walks, exam


WHY = [
 ('I have a small map that works. How do I make a large one out of it without breaking it?', 'One thing at a time, and the map stays whole after every step.\n\n1. Say what the map still lacks: relics, hills, another game mode.\n2. Add that one piece, in the section where it belongs.\n3. Make the map ten times and look at it.\n4. Keep a copy before the next step.\n\nIf something breaks, it was the last thing you added. Whoever adds ten things at once must search ten places.'),
 ('In which order do the sections of a map script stand?', 'The game generates in this order:\n\n1. `<PLAYER_SETUP>`\n2. `<LAND_GENERATION>`\n3. `<ELEVATION_GENERATION>`\n4. `<CLIFF_GENERATION>`\n5. `<TERRAIN_GENERATION>`\n6. `<CONNECTION_GENERATION>`\n7. `<OBJECTS_GENERATION>`\n\nWhen your map grows, put a new piece into its section. Do not hang it on the end of the file because there is room.'),
 ('Where do I write what shall happen only in one game mode?', 'Between `if` and `endif`, with the name of the mode:\n\n```rms\nif EMPIRE_WARS\n/* what only Empire Wars needs */\nendif\n```\n\nThe names are `DEATH_MATCH`, `REGICIDE`, `EMPIRE_WARS`, `BATTLE_ROYALE`, `SUDDEN_DEATH`, `WONDER_RACE`, `DEFEND_WONDER`, `CAPTURE_THE_RELIC` and `KING_OT_HILL`. The last one is really written so: `KING_OF_THE_HILL` is a kind of map, and always true.'),
 ('How do I say that something shall be there except in one mode?', 'There is no word for "not". Leave the first half empty and use `else`:\n\n```rms\nif INFINITE_RESOURCES\nelse\ncreate_object GOLD {\n  set_place_for_every_player\n  number_of_objects 7\n  min_distance_to_players 10\n  max_distance_to_players 14\n}\nendif\n```'),
 ('My map has several looks, and now I add a new forest. What must I watch?', 'That every look gets its own. If the dice at the top choose between `WINTER` and `SUMMER`, a new wood needs a tree for each:\n\n```rms\nif WINTER\ncreate_terrain SNOW_FOREST {\n  base_terrain SNOW\n  land_percent 5\n}\nelse\ncreate_terrain FOREST {\n  base_terrain GRASS\n  land_percent 5\n}\nendif\n```\n\nThe names of the looks are your own; use those that stand in your dice. And `base_terrain` must be ground that this look really has, or the wood finds no place.'),
 ('I want to add a second `start_random` inside the first one. May I?', 'No, they cannot stand inside each other. Throw the first dice only for a name, with `#define`, and ask for that name later:\n\n```rms\nstart_random\npercent_chance 50 #define DRY\npercent_chance 50 #define WET\nend_random\n\nif WET\nstart_random\npercent_chance 50 #define ONE_LAKE\npercent_chance 50 #define TWO_LAKES\nend_random\nendif\n```'),
 ('My script is half a million characters long. Do you have to read all of it to add one thing?', 'No. I need the list of what stands where, with its line numbers; the names that exist; the actor areas that are taken; and the few lines that will change. Then I write only the new piece and say where it goes. The map itself is not written again, so nothing in it can be lost.\n\nFor this there is a program in our library, `colab/grow.py`. It puts the piece in and reads the whole map again before the change counts.'),
 ('I added a piece and now the game places less than before. Why?', 'Most often because the new piece came first. Objects are placed in the order of the script, and each keeps its ground. So put what every player must have, the Town Center, the mines and the food, before what is only beautiful. If the new piece has an `actor_area`, look also at its number: everything that avoids that number now keeps away from it.')]
WANTED = {'ground': 75, 'fish': 50, 'woods': 65, 'mines in the field': 60, 'sizes': 110, 'loose trees': 45, 'game at home': 45, 'mines at home': 45, 'herds': 40, 'hills': 55, 'beasts': 45, 'birds': 25, 'cliffs': 50, 'roads': 45, 'players': 50, 'ornaments': 45, 'game in the field': 25, 'looks': 40, 'herds in the field': 15, 'relics': 50}


def choose(every, families, rng, secret):
    """By turns through the kinds; the map least used first; a piece that says little new is passed over"""
    heap = collections.defaultdict(list); shown = collections.Counter(); used = collections.Counter(); out = []; seen = set()
    for g in every: heap[g[0]].append(g)
    for k in heap: rng.shuffle(heap[k])
    left = {k: WANTED.get(k, 45) for k in heap}
    while any(left[k] > 0 and heap[k] for k in heap):
        for k in sorted(heap):
            while left[k] > 0 and heap[k]:
                g = min(heap[k], key=lambda g: used[families[g[4]]]); heap[k].remove(g); piece = '\n'.join(c for *_, c in g[2]); ls = lines_of(piece); sign = V.W.squeeze(re.sub(r'/\*.*?\*/', ' ', piece, flags=re.S))
                if sign in seen or used[families[g[4]]] >= 9 or S.shapes(piece) & secret or sum(shown[l] < 4 for l in ls) * 2 < len(ls): continue
                seen.add(sign); shown.update(ls); used[families[g[4]]] += 1; left[k] -= 1; out.append(g); break
    return out


def lessons(every, walks, teach, families, count=lambda s: len(s) / 2.6):
    rng = random.Random(77); rows = []; secret = V.W.exam_shapes() | paper_shapes()
    for g in choose(every, families, rng, secret):
        small = g[1]; roll = rng.random()
        if len(small) < 9500 and roll < .45 and not G.library.unfinished(whole_of(g)): q, a = lesson_whole(g, rng, whole_of(g)); form = 'whole'
        elif len(small) < 15000 and roll < .9: q, a = lesson_chat(g, rng); form = 'by hand'
        else: q, a = lesson_lines(g, rng); form = 'by line'
        if count(q + a) < 11500: rows.append(([q, a], form, g[0], g[4]))
    seen = collections.Counter()
    for kinds, turns, name in walks:
        if not G.library.unfinished(G.code_of(turns[-1])) and seen[families[name]] < 2 and not S.shapes(turns[0]) & secret: seen[families[name]] += 1; rows.append((turns, 'steps', ', '.join(kinds), name))
    f = OUT / 'exam_grow.jsonl'; hidden = [json.loads(l)['piece'] for l in f.read_text(encoding='utf-8').splitlines()] if f.exists() else []          # an exam piece may stand in no lesson, not even in the map around it
    rows = [r for r in rows if not any(h in t for h in hidden for t in r[0])]; rows += [([q, a], 'why', 'rules', '') for q, a in WHY]; rng.shuffle(rows); return rows
def whole_of(g): return W.put(g[1], '\n\n'.join(say(*p) for p in g[2]), KNOWN)[0]


def paper_shapes():
    f = OUT / 'exam_grow.jsonl'; return set().union(*(S.shapes(json.loads(l)['piece']) for l in f.read_text(encoding='utf-8').splitlines())) if f.exists() else set()
def paper(exam, known):
    """16 tasks from maps that no lesson uses, each of another kind where it can be; the piece itself must not stand in a lesson of any class"""
    rng = random.Random(5); rng.shuffle(exam); out = []; kinds = collections.Counter(); maps = collections.Counter()
    for most in (1, 2):
        for g in exam:
            kind, small, places, its, name = g; piece = '\n'.join(c for *_, c in places)
            if len(out) == 16 or kinds[kind] >= most or maps[name] >= 2 or not S.shapes(piece) or len(V.W.squeeze(piece)) < 130 or S.shapes(piece) & known: continue
            q, a = lesson_lines(g, rng)
            if len(q) > 9000 or V.W.squeeze(piece) in [V.W.squeeze(t['piece']) for t in out]: continue
            kinds[kind] += 1; maps[name] += 1; out.append({'id': f'W{len(out) + 1}', 'kind': kind, 'map': name, 'question': q, 'small': small, 'notes': len(D.examine(whole_of(g))), 'piece': piece, 'model_answer': a})
    return out


def mark(answers, tasks=None):
    """Three marks: the piece can be put in and hurts nothing; it is of the kind that was wished; the Map Doctor finds nothing new that is worse"""
    out = {}
    for t in tasks or [json.loads(l) for l in (OUT / 'exam_grow.jsonl').read_text(encoding='utf-8').splitlines()]:
        a = answers.get(t['id'], ''); new, _ = W.put(t['small'], a, KNOWN); fine = new is not None and words(new) != words(t['small']); got = '\n'.join(c for *_, c in W.pieces(a)); k = t['kind']
        if not fine: out[t['id']] = [False] * 3; continue
        if k.startswith('mode '): right = bool(re.search(rf'\bif\s+{k[5:]}\b', got))
        elif k in ('sizes', 'players'): asked = re.findall(r'\b(?:if|elseif)\s+(\w+)', got); right = any(x in SIZE if k == 'sizes' else x.endswith('_PLAYER_GAME') for x in asked)
        elif k == 'looks': right = 'start_random' in got and bool(re.search(r'\bif\b', got))
        elif k in ('cliffs', 'hills', 'roads'): right = bool(re.search({'cliffs': 'cliffs', 'hills': 'create_elevation', 'roads': 'create_connect'}[k], got))
        else: fresh = collections.Counter(theme(x) for x in W.items(new)) - collections.Counter(theme(x) for x in W.items(t['small'])); right = k in fresh
        good = len(D.examine(new)) <= t['notes'] + 1; out[t['id']] = [True, right, right and good]
    return out


def save(every, walks, exam):
    families = S.halls()[3]; known = S.taught('training'); tasks = paper(exam, known); (OUT / 'exam_grow.jsonl').write_text(''.join(json.dumps(t, ensure_ascii=False) + '\n' for t in tasks), encoding='utf-8')
    rows = lessons(every, walks, None, families); turn = lambda i, x: {'role': 'model' if i % 2 else 'user', 'parts': [{'text': x}]}
    (OUT / 'grow_v1.jsonl').write_text(''.join(json.dumps({'contents': [turn(i, x) for i, x in enumerate(r[0])]}, ensure_ascii=False) + '\n' for r in rows), encoding='utf-8')
    with (OUT / 'grow_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'form', 'kind', 'map']); w.writerows([i, *r[1:]] for i, r in enumerate(rows, 1))
    size = [sum(map(len, r[0])) for r in rows]; print(len(rows), 'lessons', collections.Counter(r[1] for r in rows), 'from', len({r[3] for r in rows}), 'maps; longest', max(size), 'all', sum(size)); print(collections.Counter(r[2] for r in rows if r[1] != 'steps').most_common()); print(len(tasks), 'tasks', [t['kind'] for t in tasks])


if __name__ == '__main__':
    if sys.argv[1:2] == ['mark']:
        got = mark({r['id']: r['answer'] for r in map(json.loads, filter(str.strip, Path(sys.argv[2]).read_text(encoding='utf-8').splitlines()))})
        for i, v in got.items(): print(i, *('+' if x else '-' for x in v))
        print(f'{sum(map(sum, got.values()))} of {3 * len(got)}'); sys.exit()
    OUT.mkdir(exist_ok=True); save(*build())
