"""What one game would make of a map script: the facts for the players, how even it is, and a sketch. A model of the game, not the game."""
import collections, heapq, math, random, re
import doctor, drawing, library
from doctor import EACH, GAIA, lex

SIZES = {'TINY_MAP': 120, 'SMALL_MAP': 144, 'MEDIUM_MAP': 168, 'LARGE_MAP': 200, 'HUGE_MAP': 220, 'GIGANTIC_MAP': 240, 'LUDIKRIS_MAP': 480}
OTHER = {'TINY_MAP': 'MAPSIZE_TINY', 'SMALL_MAP': 'MAPSIZE_SMALL', 'MEDIUM_MAP': 'MAPSIZE_MEDIUM', 'LARGE_MAP': 'MAPSIZE_NORMAL', 'HUGE_MAP': 'MAPSIZE_LARGE', 'GIGANTIC_MAP': 'MAPSIZE_HUGE', 'LUDIKRIS_MAP': 'MAPSIZE_LUDICROUS'}
LOBBY = {'TINY_MAP': 'Tiny', 'SMALL_MAP': 'Small', 'MEDIUM_MAP': 'Medium', 'LARGE_MAP': 'Normal', 'HUGE_MAP': 'Large', 'GIGANTIC_MAP': 'Huge', 'LUDIKRIS_MAP': 'Ludicrous'}
Order = collections.namedtuple('Order', 'section name args has line')          # has: {attribute: [values]}
KINDS = [('gold', r'GOLD(_MINE)?\w*', 'gold mines', 15), ('stone', r'STONE(_MINE)?\w*', 'stone mines', 9), ('berries', r'FORAGE\w*|FRUIT_BUSH\w*', 'berry bushes', 6),
         ('herd', r'(DLC_)?(SHEEP|COW|GOAT|PIG|LLAMA|TURKEY|GOOSE|WATER_?BUFFALO|CHICKEN)\w*', 'sheep or other herd animals', 8), ('boar', r'(DLC_)?(BOAR|JAVELINA|ELEPHANT|RHINO\w*|ARABIAN_BOAR|IRON_BOAR)\w*', 'boars or the like', 2),
         ('deer', r'(DLC_)?(DEER|ZEBRA|OSTRICH|IBEX|GAZELLE|ARGALI|HARE|MOUFLON)\w*', 'deer or the like', 3), ('relic', r'RELIC\w*', 'relics', 0)]
def kind_of(name): return next((k for k, want, _, _ in KINDS if re.fullmatch(want, name) and not re.search('WALL|TOWER|HEAD|GATE|PILE|STONEHENGE', name)), None)


def play(text, size='MEDIUM_MAP', players=4, rng=None):
    """([Order], {things we could not follow}) for one game: conditions, lots, sums and random numbers are settled as the game would."""
    rng = rng or random.Random(1); commands, names, _ = doctor.tables(); words = [w for w in lex(text)[0]]
    given = {size, OTHER[size], f'{players}_PLAYER_GAME', '2_TEAM_GAME', 'DE_AVAILABLE', 'UP_AVAILABLE', 'UP_EXTENSION', 'DLC_AVAILABLE', 'RANDOM_MAP'} | {f'PLAYER{n}_TEAM{1 + (n - 1) % 2}' for n in range(1, players + 1)}
    made, stack, out, missing, section, i = {}, [], [], set(), '', 0; block = last = None
    live = lambda: all(s[1] for s in stack)
    def number(t):
        m = re.fullmatch(r'rnd\((-?\d+),(-?\d+)\)', t)
        if m: a, b = sorted(map(int, m.groups())); return rng.randint(a, b)
        if re.fullmatch(r'-?\d+', t): return int(t)
        if re.fullmatch(r'-?\d*\.\d+', t): return float(t)
        return made.get(t, t)
    while i < len(words):
        w, line = words[i].text, words[i].line; i += 1; key = w.lower(); nxt = words[i].text if i < len(words) else ''
        if key == 'if': yes = nxt in given; stack.append(['if', yes, yes]); i += 1
        elif key == 'elseif' and stack: s = stack[-1]; s[1] = not s[2] and nxt in given; s[2] |= s[1]; i += 1
        elif key == 'else' and stack: s = stack[-1]; s[1] = not s[2]; s[2] = True
        elif key in ('endif', 'end_random'): stack and stack.pop()
        elif key == 'start_random': stack.append(['random', False, rng.randint(0, 98) if live() else 999, 0])          # the hundredth percent is never drawn
        elif key == 'percent_chance':
            i += 1
            if stack and len(stack[-1]) > 3: s = stack[-1]; p = number(nxt); p = p if isinstance(p, (int, float)) else 0; s[1] = s[3] <= s[2] < s[3] + p; s[3] += p
        elif key in ('#define', '#undefine'):
            i += 1
            if live(): (given.add if key == '#define' else given.discard)(nxt)
        elif key == '#const':
            i += 1; t, i = (words[i].text if i < len(words) else ''), i + 1
            if t.startswith('('):
                while i < len(words) and ')' not in t: t += ' ' + words[i].text; i += 1
            if live(): v = total(t, number); made.setdefault(nxt, v) if isinstance(v, (int, float)) else None
        elif key.startswith('#include'):
            i += 1
            if live(): missing.add(nxt)
        elif not live(): continue
        elif re.fullmatch(r'<[A-Z_]+>', w): section, block, last = w[1:-1], None, None
        elif w == '{': block = last
        elif w == '}': block = last = None
        elif key in commands:
            args = []
            while i < len(words) and len(args) < 9:
                t = words[i].text; low = t.lower()
                if t in '{}' or t[0] in '<#' or low in doctor.check_rms.GLOBAL or low in commands and not t.isupper(): break
                i += 1
                if t.startswith('('):
                    while ')' not in t and i < len(words): t += ' ' + words[i].text; i += 1
                    args.append(total(t, number))
                else: args.append(number(t) if not (t.isupper() and key in ('create_object', 'create_terrain', 'terrain_type', 'base_terrain', 'terrain_to_place_on', 'replace_terrain', 'second_object')) else t)
            if block is not None and not key.startswith('create_'): block.has[key] = args if key != 'replace_terrain' else block.has.get(key, []) + args[:2]
            else: last = Order(section, key, args, {}, line); out.append(last)
    return out, missing


def total(t, number):
    """A sum, from left to right, as the game reckons it."""
    bits = t.strip('()').split(); v = number(bits[0]) if bits else 0
    for op, x in zip(bits[1::2], bits[2::2]):
        x = number(x)
        if not isinstance(v, (int, float)) or not isinstance(x, (int, float)): return t
        v = v + x if op == '+' else v - x if op == '-' else v * x if op == '*' else v / (x or 1) if op == '/' else v % (x or 1) if op == '%' else v
    return v


def val(o, key, default=None):
    v = o.has.get(key); v = v[0] if v else default
    return v if isinstance(v, (int, float)) or default is None else default
def amount(o, size, players):
    """(least, most) of this thing: for one player if it is placed for each, else on the whole map."""
    n, g, spread = val(o, 'number_of_objects', 1), val(o, 'number_of_groups', 1), val(o, 'group_variance', 0); by = 1
    if 'set_scaling_to_map_size' in o.has: by = SIZES[size] ** 2 / 10000
    if 'set_scaling_to_player_number' in o.has: by = players
    if 'number_of_groups' in o.has: g = int(g * by)
    else: n = int(n * by)
    return max(1, n - spread) * g, max(1, n + max(0, spread - 1)) * g


def games(text, size, players, n=40): return [play(text, size, players, random.Random(f'{size}{players}{k}')) for k in range(n if 'random' in text or 'rnd(' in text else 1)]
def span(a, b, tail=''): return (f'{int(a)}' if int(a) == int(b) else f'{int(a)} to {int(b)}') + tail


def seats(orders):
    """[(player, x, y)] in percent for towns that the script sets at a fixed place."""
    if not any(o.name == 'direct_placement' for o in orders): return []
    return [(o.has.get('assign_to_player', o.has.get('assign_to', [0, 0]))[-1], *o.has['land_position'][:2]) for o in orders if o.name == 'create_land' and ({'assign_to_player', 'assign_to'} & set(o.has)) and len(o.has.get('land_position', [])) == 2 and all(isinstance(v, (int, float)) for v in o.has['land_position'])]


def even(text, size='MEDIUM_MAP', players=4):
    """([what each player gets], [(verdict, words)]): what the script settles, and what it leaves to chance. Verdicts: even, chance, uneven, missing, cannot tell."""
    every = games(text, size, players); rows, said = [], []; say = lambda verdict, words: said.append((verdict, words)) if (verdict, words) not in said else None
    included = set().union(*(m for _, m in every)) - {'random_map.def'}; mine = [[o for o in g if o.name == 'create_object' and EACH in o.has] for g, _ in every]
    if included: say('cannot tell', f"The map takes in {len(included)} file{'s' if len(included) > 1 else ''} of the game ({', '.join(sorted(included)[:4])}). Whatever is placed there I cannot see, so the numbers here may be too low.")
    square = {}
    towns = [sum(1 for o in g if o.args[:1] == ['TOWN_CENTER'] or o.args[:1] == ['TOWN_CENTER_I']) for g in mine]
    if not any(towns) and not included: say('look', 'No player starts with a Town Center. That is right for a nomad map, and wrong for any other.')
    for kind, _, called, usual in KINDS:
        each = []; bands = []; wild = False
        for g in mine:
            these = [o for o in g if o.args and isinstance(o.args[0], str) and kind_of(o.args[0]) == kind]; got = [amount(o, size, players) for o in these]; each.append((sum(a for a, _ in got), sum(b for _, b in got))); wild |= any(a != b for a, b in got)
            bands += [(o.line, val(o, 'min_distance_to_players', 0), val(o, 'max_distance_to_players', -1), 'set_circular_placement' in o.has, 'find_closest' in o.has) for o in these]
        least, most = min(a for a, _ in each), max(b for _, b in each); bands = sorted(set(bands))
        if most: rows.append((called, span(least, most), f'{usual}' if usual else ''))
        if wild: say('uneven', f'**{called.capitalize()}**: `group_variance` draws the number for each group by itself, so one player may get more than another. For things that belong to a start, draw once with `start_random` or `rnd(a,b)` instead.')
        if not most and usual and any(towns) and kind in ('gold', 'stone') and not included: say('missing', f'No player has {called} of his own near home. The usual start has {usual}.')
        if kind in ('gold', 'stone', 'berries', 'boar'):
            for line, near, far, circle, closest in bands:
                if closest: continue
                if far < 0: say('chance', f'**{called.capitalize()}** (line {line}): there is no `max_distance_to_players`, so they may lie anywhere beyond {span(near, near)} tiles: near for one, far for another.')
                elif far - near >= 8: say('chance', f'**{called.capitalize()}** (line {line}): anywhere from {near} to {far} tiles from home. One player may have them {round(far - near)} tiles nearer than another.')
                elif not circle and far >= 15: square[called] = max(far, square.get(called, 0))
    if square: far = max(square.values()); say('chance', f"**{', '.join(square).capitalize()}**: their distance is counted as a square, so {far} tiles toward a corner are really {round(far * 1.414)}. `set_circular_placement` ends that.")
    first = every[0][0]; orders = [o for g, _ in every for o in g]
    setup = {o.name for o in orders if o.section == 'PLAYER_SETUP'}; ground = {o.has.get('terrain_type', [''])[0] for o in orders if o.name == 'create_player_lands'}
    for o in orders:
        if o.name in ('create_player_lands', 'create_land') and len(o.has.get('circle_radius', [])) > 1 and isinstance(o.has['circle_radius'][1], (int, float)) and o.has['circle_radius'][1] > 0: say('chance', f"The circle of the towns has a play of {o.has['circle_radius'][1]} percent, so some towns stand nearer to the middle.")
    at = seats(first); at = [s for s in at if not isinstance(s[0], int) or s[0] <= players]
    if len(at) > 2:
        side = SIZES[size]; near = {p: min(math.dist(a, b) for q, *b in at if b != a) * side / 100 for p, *a in at if any(b != a for _, *b in at)}
        if near and max(near.values()) > 1.15 * min(near.values()): a, b = max(near, key=near.get), min(near, key=near.get); say('uneven', f'The towns have fixed places. Player {a} stands {near[a]:.0f} tiles from the nearest neighbour, player {b} only {near[b]:.0f}.')
        elif near: say('even', f'The towns have fixed places, and every one has its nearest neighbour at about {sum(near.values()) / len(near):.0f} tiles.')
    lands = {(val(o, 'base_size', 3), val(o, 'land_percent', 100), val(o, 'number_of_tiles', 0), val(o, 'base_elevation', 0)) for o in first if o.name == 'create_land' and {'assign_to_player', 'assign_to'} & set(o.has)}
    if len(lands) > 1: say('uneven', 'The lands of the players do not all have the same size or height in the script.')
    hills = [o for o in orders if o.name == 'create_elevation']
    if any('enable_balanced_elevation' not in o.has for o in hills): say('uneven', 'The hills lean to the south of the map: `enable_balanced_elevation` is missing from `create_elevation`. Zetnus: "you should always include this attribute".')
    woods = [o for o in orders if o.name == 'create_terrain' and o.args and drawing.wood(str(o.args[0])) and 'set_avoid_player_start_areas' not in o.has and o.has.get('base_terrain', ['?'])[0] in ground]
    if woods: say('chance', f'The woods on line {woods[0].line} may grow close around a town: they stand on the ground of the towns, and `set_avoid_player_start_areas` is missing.')
    free = [o for o in orders if o.name == 'create_object' and EACH not in o.has and 'place_on_specific_land_id' not in o.has and o.args and isinstance(o.args[0], str) and kind_of(o.args[0]) in ('gold', 'stone', 'relic')]
    for o in {o.line: o for o in free}.values():
        called = next(c for k, _, c, _ in KINDS if k == kind_of(o.args[0]))
        if val(o, 'min_distance_to_players', 0) < 20: say('chance', f"**{called.capitalize()}** for nobody (line {o.line}): no `min_distance_to_players` of 20 or more, so they may fall beside one town.")
        elif amount(o, size, players)[1] > 1 and not {'temp_min_distance_group_placement', 'min_distance_group_placement'} & set(o.has): say('chance', f'**{called.capitalize()}** for nobody (line {o.line}): nothing keeps them apart (`temp_min_distance_group_placement`), so they may lie together on one side.')
    return rows, said


def briefing(text, size='MEDIUM_MAP', players=4):
    """What the players will meet, in plain words, from the script alone."""
    every = games(text, size, players); orders = every[0][0]; word = lambda s: re.sub(r'^(dlc|sen) ', '', re.sub(r'_', ' ', str(s)).lower()); out = []
    base = [o.args[0] for o in orders if o.name == 'base_terrain' and not o.has and o.args][-1:] or ['GRASS']; lands = [o for o in orders if o.name == 'create_land' and not {'assign_to_player', 'assign_to'} & set(o.has)]
    soils = collections.Counter(word(o.has.get('terrain_type', ['GRASS'])[0]) for o in lands); home = [word(o.has.get('terrain_type', ['GRASS'])[0]) for o in orders if o.name == 'create_player_lands'][:1]
    out.append(('The land', f'{word(base[0])} everywhere' + (f', the towns on {home[0]}' if home and home[0] != word(base[0]) else '') + (f"; besides, {', '.join(f'one piece of {s}' if n == 1 else s for s, n in soils.most_common(5))}" if soils else '')))
    setup = {o.name for o in orders if o.section == 'PLAYER_SETUP'}
    out.append(('The towns', 'at fixed places' if 'direct_placement' in setup else 'allies side by side, in a circle' if 'grouped_by_team' in setup else 'in a circle around the middle, with a little variation'))
    hills = [o for o in orders if o.name == 'create_elevation' and o.args]; high = max([val(o, 'base_elevation', 0) for o in orders if 'land' in o.name] + [0])
    tops = [o.args[0] for o in hills if isinstance(o.args[0], (int, float))]; out.append(('Heights', (f'hills up to {max(tops)} steps high' if tops else 'no hills') + (f'; raised land up to {high} steps' if high else '')))
    woods = list(dict.fromkeys(word(o.args[0]) for o in orders if o.name == 'create_terrain' and o.args and drawing.wood(str(o.args[0])))); water = list(dict.fromkeys(word(o.args[0]) for o in orders if o.name == 'create_terrain' and o.args and drawing.sea(str(o.args[0]))))
    out.append(('Woods', ', '.join(woods[:6]) or 'none that the script names'))
    if water: out.append(('Ponds and water', ', '.join(water[:5])))
    ways = {o.name for o in orders if o.name.startswith('create_connect')}; 
    if ways: turn = [o.has.get('replace_terrain', []) for o in orders if o.name.startswith('create_connect')]; ford = any('SHALLOW' in str(t) for t in turn); out.append(('Ways', 'the script opens ways ' + ('between all players' if {'create_connect_all_players_land', 'create_connect_all_lands'} & ways else 'between some of the lands') + (', with fords through the water' if ford else '')))
    far = []
    for kind, _, called, _ in KINDS:
        got = [[amount(o, size, players) for o in g if o.name == 'create_object' and EACH not in o.has and o.args and isinstance(o.args[0], str) and kind_of(o.args[0]) == kind] for g, _ in every]; a, b = min(sum(x for x, _ in g) for g in got), max(sum(y for _, y in g) for g in got)
        if b: far.append(f'{span(a, b)} {called}' if b < 2000 else f'{called} wherever there is room')
    if far: out.append(('For whoever takes it', ', '.join(far)))
    beasts = sorted({word(o.args[0]) for o in orders if o.name == 'create_object' and o.args and re.search('WOLF|BEAR|TIGER|LION|JAGUAR|CROCODILE|KOMODO|SNOW_LEOPARD', str(o.args[0]))})
    if beasts: out.append(('Beware of', ', '.join(beasts)))
    return out


# ---------------------------------------------------------------- the sketch
DOTS = {'gold': (250, 205, 40), 'stone': (165, 165, 170), 'berries': (225, 70, 130), 'boar': (110, 60, 30), 'deer': (190, 130, 70), 'herd': (245, 240, 225), 'relic': (175, 70, 235)}
TEAM = [(40, 90, 230), (225, 40, 40), (30, 170, 50), (240, 225, 40), (40, 200, 200), (190, 60, 200), (140, 140, 140), (245, 140, 30)]
def colour(soil): return next((c for want, c in drawing.COLOURS if re.search(want, str(soil))), (120, 150, 80))


def grow(seeds, want, allowed, clump, rng, N):
    """Lands or woods that grow from their seeds, each to its size, in turns: {place: number of the seed}"""
    took, heaps, size = {}, [], [0] * len(seeds)
    for k, (x, y) in enumerate(seeds): heaps.append([(0, x, y)])
    busy = [k for k in range(len(seeds))]; tight = max(.05, min(2.5, clump / 12))
    while busy:
        for k in list(busy):
            h, step = heaps[k], 0
            while h and step < 12 and size[k] < want[k]:
                _, x, y = heapq.heappop(h)
                if (x, y) in took or not (0 <= x < N and 0 <= y < N) or not allowed(k, x, y): continue
                took[x, y] = k; size[k] += 1; step += 1
                for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if (a, b) not in took: heapq.heappush(h, (math.dist((a, b), seeds[k]) * tight + rng.random() * 9, a, b))
            if not step: busy.remove(k)
    return took


def sketch(text, file, size='MEDIUM_MAP', players=4, seed=1):
    """Draws one game of this map. Returns what the sketch had to pass over."""
    from PIL import Image, ImageDraw
    rng = random.Random(seed); orders, missing = play(text, size, players, rng); N = SIZES[size]; area = N * N; skipped = collections.Counter(); num = lambda v, d: v if isinstance(v, (int, float)) else d
    base = ([o.args[0] for o in orders if o.name == 'base_terrain' and o.section == 'LAND_GENERATION' and o.args] or ['GRASS'])[-1]; T = [[base] * N for _ in range(N)]; H = [[0] * N for _ in range(N)]; whose = {}; towns, origins = {}, {}
    setup = {o.name for o in orders if o.section == 'PLAYER_SETUP'}; fixed = 'direct_placement' in setup; turn = rng.uniform(0, 6.28); seat = list(range(players))
    if 'grouped_by_team' not in setup: pass
    else: seat = sorted(seat, key=lambda p: (p % 2, p))
    def town(p, o):
        left, right, top, low = (num(val(o, k), 0) for k in ('left_border', 'right_border', 'top_border', 'bottom_border')); r = num((o.has.get('circle_radius') or [40])[0], 40) or 40
        play_ = (o.has.get('circle_radius') or [0, 0])[1:] or [0]; r *= 1 - rng.random() * num(play_[0], 0) / 100 if 'circle_radius' in o.has else rng.uniform(.85, 1)          # `random_placement` is this same circle, "with some variation"
        a = turn + 6.2832 * seat.index(p) / players; cx, cy = (left + 100 - right) / 2, (top + 100 - low) / 2; r = min(r, (100 - left - right) / 2, (100 - top - low) / 2)
        return int((cx + r * math.cos(a)) * N / 100), int((cy + r * math.sin(a)) * N / 100)
    todo = []
    for o in orders:
        if o.name not in ('create_player_lands', 'create_land'): continue
        soil = (o.has.get('terrain_type') or ['GRASS'])[0]; half = int(val(o, 'base_size', 3)); n = val(o, 'number_of_tiles'); pc = val(o, 'land_percent'); who = o.has.get('assign_to_player') or o.has.get('assign_to')
        if o.name == 'create_player_lands': which = [p for p in range(players) if p not in towns]; tiles = n if n is not None else (100 if pc is None else pc) * area / 100 / players
        else:
            which = [None]; tiles = n if n is not None else (100 if pc is None else pc) * area / 100
            if who:
                p = who[-1] if o.has.get('assign_to_player') else (who[1] if len(who) > 1 else 0); p = p - 1 if isinstance(p, int) and 1 <= p <= players else next((q for q in range(players) if q not in towns), None)
                if p is None or p in towns or o.has.get('assign_to_player') and isinstance(who[-1], int) and who[-1] > players: continue
                which = [p]
        for p in which:
            spot = o.has.get('land_position')
            if spot and len(spot) == 2 and all(isinstance(v, (int, float)) for v in spot) and (p is None or fixed): x, y = int(spot[0] * N / 100), int(spot[1] * N / 100)
            elif p is not None: x, y = town(p, o)
            else: m = half + 2; x, y = rng.randint(max(m, int(N * num(val(o, 'left_border'), 0) / 100)), max(m, min(N - m, int(N * (1 - num(val(o, 'right_border'), 0) / 100))))), rng.randint(max(m, int(N * num(val(o, 'top_border'), 0) / 100)), max(m, min(N - m, int(N * (1 - num(val(o, 'bottom_border'), 0) / 100)))))
            x, y = min(max(x, 1), N - 2), min(max(y, 1), N - 2)
            if p is not None: towns[p] = (x, y)
            k = len(todo); todo.append((x, y, soil, half, tiles, o, p)); origins[k] = (x, y)
            for a in range(max(0, x - half), min(N, x + half + 1)):
                for b in range(max(0, y - half), min(N, y + half + 1)):
                    if 'set_circular_base' in o.has and math.dist((a, b), (x, y)) > half + .5: continue
                    T[a][b] = soil; H[a][b] = int(num(val(o, 'base_elevation'), 0)); whose[a, b] = k
    grown = [k for k, t in enumerate(todo) if t[4] > 0]
    if grown:
        zone = lambda k: (todo[k][5].has.get('zone') or [f'own{k}'])[0] if 'zone' in todo[k][5].has else ('team', todo[k][6] % 2) if 'set_zone_by_team' in todo[k][5].has and todo[k][6] is not None else k
        gap = [int(num(val(t[5], 'other_zone_avoidance_distance'), 0)) for t in todo]; edge = [tuple(num(val(t[5], b), 0) * N / 100 for b in ('left_border', 'right_border', 'top_border', 'bottom_border')) for t in todo]; grid = {}
        for c, k in whose.items(): grid[c] = k
        def allowed(j, x, y):
            k = grown[j]; l, r, t, b = edge[k]
            if x < l or x >= N - r or y < t or y >= N - b or whose.get((x, y), k) != k: return False
            g = gap[k]
            if g:
                for a, c in ((g, 0), (-g, 0), (0, g), (0, -g), (g * .7, g * .7), (-g * .7, g * .7), (g * .7, -g * .7), (-g * .7, -g * .7)):
                    q = grid.get((int(x + a), int(y + c)))
                    if q is not None and q != k and zone(q) != zone(k) and gap[q]: return False
            if (x, y) not in grid: grid[x, y] = k
            return grid[x, y] == k
        for c, j in grow([todo[k][:2] for k in grown], [min(area, todo[k][4]) for k in grown], allowed, 8 if len(grown) != 1 else num(val(todo[grown[0]][5], 'clumping_factor'), 8), rng, N).items():
            k = grown[j]; T[c[0]][c[1]] = todo[k][2]; H[c[0]][c[1]] = int(num(val(todo[k][5], 'base_elevation'), 0))
    scale = area / 10000
    def patches(o, height=False):
        soil = (o.has.get('base_terrain') or ['GRASS'])[0]; pc = val(o, 'land_percent'); tiles = val(o, 'number_of_tiles', 120) if pc is None or height else pc * area / 100; clumps = max(1, int(val(o, 'number_of_clumps', 1)))
        last = next((k for k in reversed(list(o.has)) if k.startswith('set_scale_by')), '')          # where both stand, the last one counts
        if last == 'set_scale_by_groups': clumps = int(clumps * scale); tiles *= scale if pc is None and not height else 1
        elif last == 'set_scale_by_size' and (pc is None or height): tiles *= scale
        away = num((o.has.get('set_avoid_player_start_areas') or [13])[0], 13) if 'set_avoid_player_start_areas' in o.has else 9 if height else 0
        ok = lambda k, x, y: T[x][y] == soil and (not away or all(math.dist((x, y), t) > away for t in towns.values()))
        clumps = min(clumps, 600); spots = [(x, y) for x in range(N) for y in range(N) if ok(0, x, y)]
        if not spots: return {}
        picks = [rng.choice(spots) for _ in range(clumps)]
        return grow(picks, [tiles / clumps] * clumps, ok, num(val(o, 'clumping_factor'), 20), rng, N)
    for o in orders:
        if o.name == 'create_elevation' and o.args and not drawing.sea(str((o.has.get('base_terrain') or ['GRASS'])[0])):          # water cannot be raised
            got = patches(o, True); top = int(num(o.args[0], 1))
            edge_of = {c for c in got if any((c[0] + a, c[1] + b) not in got for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))}; level, ring = 1, edge_of; left = set(got) - edge_of
            for c in edge_of: H[c[0]][c[1]] += 1
            while left and level < top:
                level += 1; ring = {c for c in left if any((c[0] + a, c[1] + b) not in left for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))}
                for c in ring: H[c[0]][c[1]] += level
                left -= ring
            for c in left: H[c[0]][c[1]] += top
    for o in orders:
        if o.name != 'create_terrain' or not o.args: continue
        if re.search('LAYER|PLACEHOLDER|MASK', str(o.args[0])) or {'terrain_mask', 'base_layer'} & set(o.has): skipped['thin layers of ground, for the eye'] += 1; continue
        for x, y in patches(o): T[x][y] = o.args[0]
    for o in orders:
        if not o.name.startswith('create_connect') or not towns: continue
        turns = dict(zip(o.has.get('replace_terrain', [])[::2], o.has.get('replace_terrain', [])[1::2])); every = (o.has.get('default_terrain_replacement') or [None])[0]; p = list(towns)
        ends = [(towns[a], towns[b]) for i, a in enumerate(p) for b in p[i + 1:] if 'team' not in o.name or a % 2 == b % 2]
        for a, b in ends:
            far = max(1, int(math.dist(a, b)))
            for s in range(far + 1):
                x, y = (int(a[k] + (b[k] - a[k]) * s / far) for k in (0, 1))
                for u in range(max(0, x - 1), min(N, x + 2)):
                    for v in range(max(0, y - 1), min(N, y + 2)): T[u][v] = turns.get(T[u][v], every or T[u][v])
    dots, hard = [], lambda s: drawing.sea(str(s)) or drawing.wood(str(s))
    for o in orders:
        kind = kind_of(o.args[0]) if o.name == 'create_object' and o.args and isinstance(o.args[0], str) else None
        if not kind: continue
        n, g = int(val(o, 'number_of_objects', 1)), int(val(o, 'number_of_groups', 1)); lo, hi = num(val(o, 'min_distance_to_players'), 0), num(val(o, 'max_distance_to_players'), -1); apart = num(val(o, 'temp_min_distance_group_placement', val(o, 'min_distance_group_placement', 0)), 0); soil = (o.has.get('terrain_to_place_on') or [None])[0]; here = []
        by = scale if 'set_scaling_to_map_size' in o.has else players if 'set_scaling_to_player_number' in o.has else 1
        if 'number_of_groups' in o.has: g = int(g * by)
        else: g, n = (min(300, int(n * by)), 1) if not {'set_tight_grouping', 'set_loose_grouping', 'group_placement_radius'} & set(o.has) else (1, int(n * by))
        if not towns and EACH in o.has: continue
        measure = math.dist if 'set_circular_placement' in o.has else (lambda a, b: max(abs(a[0] - b[0]), abs(a[1] - b[1])))
        for home in (list(towns.values()) if EACH in o.has else [None]):
            for _ in range(min(g, 300)):
                for _ in range(60):
                    if home: r = hi if hi >= 0 else N; x, y = (rng.randint(max(0, int(c - r)), min(N - 1, int(c + r))) for c in home); ok = measure((x, y), home) >= lo and (hi < 0 or measure((x, y), home) <= hi)
                    else: x, y = rng.randrange(N), rng.randrange(N); ok = all(measure((x, y), t) >= lo for t in towns.values()) and (hi < 0 or any(measure((x, y), t) <= hi for t in towns.values()))
                    if ok and (T[x][y] == soil if soil else not hard(T[x][y])) and all(math.dist((x, y), h) >= apart for h in here): here.append((x, y)); dots.append((kind, x, y, n)); break
    px = max(3, 900 // N); flat = Image.new('RGB', (N * px, N * px)); d = ImageDraw.Draw(flat)
    for x in range(N):
        for y in range(N):
            c = colour(T[x][y]); h = H[x][y]; slope = h - (H[x - 1][y] if x else h)
            f = 1 + .035 * min(h, 7) + .12 * max(-1, min(1, slope)); d.rectangle([x * px, y * px, x * px + px - 1, y * px + px - 1], fill=tuple(int(max(0, min(255, v * f))) for v in c))
    for kind, x, y, n in dots: r = px * (1 + .35 * min(n, 9) ** .5); d.ellipse([x * px - r, y * px - r, x * px + r, y * px + r], fill=DOTS[kind], outline=(30, 30, 30))
    for p, (x, y) in towns.items(): r = px * 3.5; d.rectangle([x * px - r, y * px - r, x * px + r, y * px + r], fill=TEAM[p % 8], outline=(10, 10, 10), width=3)
    turned = flat.rotate(45, expand=True, fillcolor=(245, 243, 238), resample=Image.BICUBIC).resize((1000, 1000)); page = Image.new('RGB', (1000, 1050), (245, 243, 238)); page.paste(turned, (0, 0)); d = ImageDraw.Draw(page); x = 20
    from PIL import ImageFont
    font = ImageFont.load_default(size=22)
    for kind in ['town'] + list(DOTS):
        if kind != 'town' and not any(k == kind for k, *_ in dots): continue
        d.ellipse([x, 1012, x + 18, 1030], fill=DOTS.get(kind, TEAM[0]), outline=(30, 30, 30)); d.text((x + 24, 1008), kind, fill=(30, 30, 30), font=font); x += 44 + int(d.textlength(kind, font=font))
    page.save(file); return dict(skipped), missing


# ---------------------------------------------------------------- the whole visit
MARK = {'even': 'Even', 'chance': 'Left to chance', 'uneven': 'Uneven', 'missing': 'Missing', 'look': 'Look at this', 'cannot tell': 'I cannot tell'}
def gather(rows):
    """[(lines, words)]: the same finding in many places is told once."""
    out = collections.OrderedDict()
    for line, what, *more in rows: out.setdefault((what, *more), []).append(line)
    return [(f"Line {n[0]}" if len(n) == 1 else f"Lines {', '.join(map(str, n[:4]))}" + (f' and {len(n) - 4} more' if len(n) > 4 else ''), *k) for k, n in out.items()]


def consult(text, folder, name='map', size='MEDIUM_MAP', players=4, tidy=False, convert='', made_for=''):
    """Writes NAME_mended.rms (if anything was mended), NAME_sketch.png and NAME_report.md into the folder. Returns (report, files).
    With `convert` ('keep' or 'improve', see converter.py) the map is NAME_DE.rms, and a second sketch shows it as it was before."""
    from pathlib import Path
    folder = Path(folder); folder.mkdir(parents=True, exist_ok=True); got = doctor.mend(text, tidy); new = got['text']; files = []; out = [f'# The Map Doctor on {name}', '']
    if not re.search(r'<[A-Z_]+>|\bcreate_\w+', new): return 'This does not look like a random map script: I find no `<SECTION>` and no `create_` command in it.', []
    wounds, left = gather(got['done']), {k: gather([(f.line, f.what) for f in got['left'] if f.kind == k]) for k in (doctor.BROKEN, doctor.LOOK, doctor.PASSED, doctor.UNKNOWN)}
    sure, guess = [w for w in wounds if not w[2]], [w for w in wounds if w[2]]
    if not wounds and not left[doctor.BROKEN]: out += ['**I find nothing broken.**', '']
    if wounds:
        file = folder / f'{name}_mended.rms'
        if not convert: file.write_text(new, encoding='utf-8'); files.append(file)
        out += [f"**Mended: {len(wounds)} thing{'s' * (len(wounds) > 1)}.** {"All of it is in the converted copy" if convert else f"The mended copy is `{file.name}`"}; your own file is untouched. Lines are counted in your file.", ''] + [f'- **{a}:** {w}' for a, w, _ in sure]
        if guess: out += ['', 'Here I had to guess what you meant. Please look:', ''] + [f'- **{a}:** {w}' for a, w, _ in guess]
        out.append('')
    for kind, head in ((doctor.BROKEN, '## Still broken: only you can decide'), (doctor.LOOK, '## Worth a look'), (doctor.PASSED, '## Lines that do nothing (harmless)')):
        if left[kind]: out += [head, ''] + [f'- **{a}:** {w}' for a, w in left[kind][:15]] + ([f'- and {len(left[kind]) - 15} more'] if len(left[kind]) > 15 else []) + ['']
    if left[doctor.UNKNOWN]: n = len(left[doctor.UNKNOWN]); out += ['## Names I do not know', '', f"{n} name{'s' * (n > 1)} that stand{'s' * (n == 1)} in none of my tables. That is no proof of a mistake: " + ', '.join(w.split(',')[0] for _, w in left[doctor.UNKNOWN][:12]) + (' and more' if n > 12 else '') + '.', '']
    before = None
    if convert:
        import converter
        was = new; c = converter.convert(new, convert, made_for, got['lines']); new = c['text']; keep, better = (gather([(x.line, x.what) for x in c['done'] if x.level == k]) for k in (converter.KEEP, converter.IMPROVE))
        out += ['## For the Definitive Edition', '', f"I take this for {'a map of the old game' if c['era'][0] == 'old' else 'a map that was already made for DE'}: {c['era'][1]}."]
        if c['era'][0] == 'old' and not made_for: out.append('If it was written for DE after all, say so and press again, for then its hills must stay as they are.')
        if c['done'] or wounds: file = folder / f'{name}_DE.rms'; file.write_text(new, encoding='utf-8'); files.append(file); out.append(f'The converted copy is `{file.name}`.')
        out += ['', '**So that it plays as it was made:**', ''] + ([f'- **{a}:** {w}' for a, w in keep] or ['- Nothing had to change.']) + ['']
        if convert == converter.IMPROVE: out += ['**What DE offers besides:**', ''] + ([f'- **{a}:** {w}' for a, w in better] or ['- It already has it.']) + ['']
        if c['yours']: out += ['**Yours to decide:**', ''] + [f'- **{a}:** {w}' for a, w in gather([(x.line, x.what) for x in c['yours']])] + ['']
        if new != was: before = folder / f'{name}_before_sketch.png'; sketch(was, before, size, players)
    rows, said = even(new, size, players)
    out += [f'## Is it fair? ({LOBBY[size]} map, {players} players)', '']
    if rows: out += ['| Each player gets | near home | the usual start |', '|---|---|---|'] + [f'| {a} | {b} | {c} |' for a, b, c in rows] + ['']
    order = list(MARK)
    for verdict, words in sorted(said, key=lambda s: order.index(s[0]) if s[0] in ('missing', 'look') else {'uneven': -3, 'chance': -2, 'even': -1}.get(s[0], 9)): out.append(f'- *{MARK[verdict]}.* {words}')
    if not any(v in ('uneven', 'chance', 'missing') for v, _ in said): out.append('- I see nothing in the script that favours one player.')
    out += ['', '## For the players', ''] + [f'- **{a}:** {w}' for a, w in briefing(new, size, players)] + ['']
    picture = folder / f'{name}_sketch.png'; skipped, _ = sketch(new, picture, size, players); files += ([before] if before else []) + [picture]
    if before: out += [f'Two sketches: `{before.name}` shows what DE would make of the map as it came, `{picture.name}` what it makes of it now.', '']
    out += ['I have read the script, not played it. The sketch shows one possible game: the shapes and places are my model of what the script asks for, and the game rolls its own each time.']
    report = '\n'.join(out) + '\n'; file = folder / f'{name}_report.md'; file.write_text(report, encoding='utf-8'); return report, files + [file]


def read_file(data):
    """The script in a file as it comes: plain text in any of the usual codes, or a zipped map."""
    if data[:2] == b'PK':
        import io, zipfile
        box = zipfile.ZipFile(io.BytesIO(data)); inside = [i for i in box.infolist() if i.filename.lower().endswith('.rms') and i.file_size < 30_000_000]
        if not inside: raise ValueError('there is no .rms in this zip')
        data = box.read(inside[0])
    if data[:2] in (b'\xff\xfe', b'\xfe\xff'): return data.decode('utf-16', errors='replace')
    try: return data.decode('utf-8-sig')
    except UnicodeDecodeError: return data.decode('cp1252', errors='replace')
