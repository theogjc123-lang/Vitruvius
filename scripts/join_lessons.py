"""Blocks that must work together: guarded relics, prizes, islands, camps, and whole maps made of them. Writes next_class/joined_v1.jsonl, its _sources.csv and exam/joined.jsonl.

    python3 scripts/join_lessons.py
    python3 scripts/join_lessons.py mark answers.jsonl

The rules are those of Zetnus's guide (actor areas, zones, land_id, the two kinds of spacing); joined() reads a script against them. The home blocks of the whole maps are real ones from the shelf (piece_shelf.py),
and the maps that receive guards are real. What is composed here has been read by programs, never played."""
import collections, csv, json, random, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import doctor as D, library, piece_shelf as P, wound_lessons as W
E, G, U = D.EACH, D.GAIA, 'set_gaia_unconvertible'
BEASTS = {'WOLF', 'JAGUAR'}
SIDES = {'TINY_MAP': 120, 'SMALL_MAP': 144, 'MEDIUM_MAP': 168, 'LARGE_MAP': 200, 'HUGE_MAP': 220, 'GIGANTIC_MAP': 240, 'LUDIKRIS_MAP': 480}


# ---------------------------------------------------------------- reading a script against the rules
def blocks(text):
    """[(command, name, {attribute: [arguments]}, [attributes in order])] of every create_ block, remarks left out"""
    words, *_ = D.lex(text); out, i = [], 0; names = W.COMMANDS
    while i < len(words):
        if words[i].text.startswith('create_') and i + 1 < len(words):
            j = next((j for j in range(i + 1, min(i + 4, len(words))) if words[j].text == '{'), None)
            if j:
                k = next((k for k in range(j, len(words)) if words[k].text == '}'), len(words)); at, order = {}, []
                for w in words[j + 1:k]:
                    if w.text in names and not w.text.isupper(): order.append(w.text); at[w.text] = []
                    elif order: at[order[-1]].append(w.text)
                out.append((words[i].text, words[i + 1].text if j > i + 1 else '', at, order)); i = k
            elif words[i].text == 'create_actor_area': out.append(('create_actor_area', '', {'actor_area': [words[i + 3].text], 'actor_area_radius': [words[i + 4].text]}, []))
        i += 1
    return out


def joined(text):
    """The names of the rules that are broken"""
    bad, areas, lands = set(), {}, {}; num = lambda a, k, d=0: int(a[k][0]) if a.get(k) and a[k][0].isdigit() else d
    wet = bool(re.search(r'^\s*base_terrain\s+\w*WATER', text, re.M)); sea_lands = []
    for command, name, a, order in blocks(text):
        if command in ('create_land', 'create_player_lands'):
            if 'land_id' in a and command == 'create_player_lands': bad.add('land_id on players')
            if 'land_id' in a: lands[a['land_id'][0]] = name
            sea_lands.append((command, a))
        if command == 'create_actor_area': areas[a['actor_area'][0]] = ('land', num(a, 'actor_area_radius'), 0, 0)
        if command != 'create_object': continue
        if E in a and 'place_on_specific_land_id' in a: bad.add('two masters')
        if 'place_on_specific_land_id' in a and a['place_on_specific_land_id'][0] not in lands and not a['place_on_specific_land_id'][0].startswith('-'): bad.add('no such land')
        if U in a and (G not in a or order.index(U) < order.index(G)): bad.add('hostile before gaia' if G in a else 'hostile without gaia')
        if 'actor_area_to_place_in' in a:
            n = a['actor_area_to_place_in'][0]
            if n not in areas: bad.add('no such area')
            else:
                whose, r, d, m = areas[n]; me = 'player' if E in a else 'land' if 'place_on_specific_land_id' in a else 'generic'
                if whose == 'generic' and me != 'generic' or whose == 'player' and me != 'player': bad.add('wrong kind of area')
                if m and m > r: bad.add('pushed out')
                g = num(a, 'temp_min_distance_group_placement')
                if g and d and me == whose == 'generic' and g > d - 2 * r: bad.add('guards too far apart')
                if whose == 'generic' and me == 'generic' and G in a and U not in a and name not in BEASTS and name.isupper() and name in SOLDIERS: bad.add('guards desert')
        elif num(a, 'number_of_objects') == 9320 and name in BEASTS | set(SOLDIERS) and not {'avoid_all_actor_areas', 'avoid_actor_area', 'min_distance_to_players'} & set(a): bad.add('guards everywhere')
        if 'actor_area' in a: areas.setdefault(a['actor_area'][0], ('player' if E in a else 'land' if 'place_on_specific_land_id' in a else 'generic', num(a, 'actor_area_radius', 1), max(num(a, 'temp_min_distance_group_placement'), num(a, 'min_distance_group_placement')), num(a, 'min_distance_group_placement')))
    if wet and not all('other_zone_avoidance_distance' in a for _, a in sea_lands if 'zone' not in a or len(sea_lands) > 1): bad.add('no water kept between')
    return bad


SOLDIERS = {'LIGHT_CAVALRY': 'light cavalry', 'ARCHER': 'archer', 'SPEARMAN': 'spearman', 'KNIGHT': 'knight', 'CROSSBOWMAN': 'crossbowman', 'SKIRMISHER': 'skirmisher', 'LONG_SWORDSMAN': 'long swordsman', 'WATCH_TOWER': 'watch tower'}
SAID = {**SOLDIERS, 'WOLF': 'wolf', 'JAGUAR': 'jaguar'}
MANY = lambda n: {'WOLF': 'wolves', 'SPEARMAN': 'spearmen', 'CROSSBOWMAN': 'crossbowmen', 'LONG_SWORDSMAN': 'long swordsmen', 'LIGHT_CAVALRY': 'light cavalry'}.get(n, SAID[n] + 's')
COUNT = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight']
def block(head, *lines): return head + ' {\n' + ''.join(f'  {x}\n' for x in lines if x) + '}'
def sound(text): return not W.found(text) and not W.missing(text) and not joined(text)
def both(*names): names = [n for n in names if n]; return ', '.join(names[:-1]) + (' and ' if len(names) > 1 else '') + names[-1]


# ---------------------------------------------------------------- the pieces
def guards(who, area, g): return [block(f'create_object {x}', 'number_of_objects 9320', G, U if x not in BEASTS else '', f'actor_area_to_place_in {area}', f'temp_min_distance_group_placement {g}') for x in who]
def company(who): c = collections.Counter(who); return both(*(f'{COUNT[n]} {MANY(x) if n > 1 else SAID[x] if x != "LIGHT_CAVALRY" else "rider of the light cavalry"}' for x, n in c.items()))


def camp(rng, held=False):
    """A treasure with guards about it: (code, dict of what it is)"""
    prize = rng.choice(['RELIC', 'RELIC', 'RELIC', 'GOLD', 'STONE']); who = rng.choice([['WOLF'], ['WOLF'] * 2, ['WOLF'] * 3, ['JAGUAR'] * 2, ['SPEARMAN', 'ARCHER'], ['LONG_SWORDSMAN'] * 2 + ['ARCHER'], ['LIGHT_CAVALRY'] * 2, ['KNIGHT', 'CROSSBOWMAN'], ['SKIRMISHER'] * 2 + ['SPEARMAN'], ['WATCH_TOWER'], ['WATCH_TOWER', 'SPEARMAN'], ['KNIGHT'] * 2, ['CROSSBOWMAN'] * 2 + ['SPEARMAN']])
    r = rng.choice([4, 5, 6]); d = rng.choice([32, 35, 38, 40, 42, 45]); g = rng.choice([x for x in (18, 20, 22, 25, 28) if 3 * r <= x <= d - 2 * r]); n = rng.choice([4, 5, 6, 7]); away = rng.choice([30, 35, 40]); area = rng.choice([1201, 1234, 2100, 3050, 4400, 5150, 6060, 7300]) + (7 if held else 0); size = rng.choice([5, 6, 7])
    body = [f'number_of_objects {n}'] if prize == 'RELIC' else [f'number_of_objects {size}', f'number_of_groups {n}', 'set_tight_grouping']
    top = block(f'create_object {prize}', *body, G, f'min_distance_to_players {away}', f'temp_min_distance_group_placement {d}', f'actor_area {area}', f'actor_area_radius {r}')
    return '\n\n'.join([top, *guards(who, area, g)]), dict(kind='camp', prize=prize, who=who, r=r, d=d, g=g, n=n, away=away, area=area, size=size)


def tell_camp(f):
    what = f'{f["n"]} relics' if f['prize'] == 'RELIC' else f'{f["n"]} mines of {f["size"]} {f["prize"].lower()}'
    return [f'**The treasure first.** {what[0].upper() + what[1:]}, {f["d"]} tiles from each other and at least {f["away"]} from the players. Each is the middle of an area with the number {f["area"]}, {f["r"]} tiles wide on every side.',
            f'**The guards after it.** `actor_area_to_place_in {f["area"]}` lets them stand only inside such an area: {company(f["who"])} for each treasure. Each block gives one guard to a camp.',
            f'**Why 9320 is not too many.** Guards of one block keep {f["g"]} tiles apart. An area is only {2 * f["r"]} tiles from side to side, so a second one of the same block finds no room there, and when every camp has its guard, the rest are not placed.'] + \
           ([] if set(f['who']) <= BEASTS else [f'**`{U}`** makes them enemies of everyone. Without it they join whoever finds them first. It must stand after `{G}`.'])


def isles(rng, held=False, shape=None):
    """The lands of an island map: (code, dict)"""
    shape = shape or rng.choice(['own', 'team', 'centre', 'treasure', 'shared']); soil = rng.choice(['GRASS', 'GRASS2', 'DIRT', 'DESERT', 'GRASS3', 'SNOW']); gap = rng.choice([7, 8, 9, 10, 12]); base = rng.choice([9, 10, 12]); circle = rng.choice([34, 36, 38]); edge = rng.choice([5, 6, 7, 8]); pct = rng.choice([45, 50, 55]) if shape in ('own', 'team') else rng.choice([35, 40, 45]); mid = rng.choice([4, 5, 6, 8]); k = rng.choice([3, 4, 5]); ident = rng.choice([13, 21, 40, 77]) + (5 if held else 0)
    other = rng.choice([s for s in ('GRASS', 'DIRT', 'DESERT', 'GRASS2') if s != soil])
    edges = ' '.join(f'{s}_border {edge}' for s in ('left', 'right', 'top', 'bottom'))
    lands = [block('create_player_lands', f'terrain_type {soil}', f'land_percent {pct}', f'base_size {base}', *edges.replace(' top', '\ntop').replace(' right', '\nright').replace(' bottom', '\nbottom').split('\n'), f'circle_radius {circle} 0' if shape != 'team' else '', 'clumping_factor 15', {'team': 'set_zone_by_team', 'shared': 'zone 1'}.get(shape, ''), f'other_zone_avoidance_distance {gap}')]
    if shape in ('centre', 'shared'): lands.append(block('create_land', f'terrain_type {other}', f'land_percent {mid}', 'base_size 5', 'land_position 50 50', 'zone 2', f'land_id {ident}', f'other_zone_avoidance_distance {gap}'))
    if shape == 'treasure': lands += [block('create_land', f'terrain_type {other}', 'land_percent 1', 'base_size 4', f'zone {i + 2}', f'land_id {ident}', f'other_zone_avoidance_distance {gap}') for i in range(k)]
    return 'base_terrain WATER\n\n' + '\n\n'.join(lands), dict(kind='isles', shape=shape, soil=soil, other=other, gap=gap, pct=pct, mid=mid, k=k, ident=ident, circle=circle, base=base)


TITLE = {'own': 'an island for each player', 'team': 'one island for each team', 'centre': 'an island for each player and a neutral one in the middle', 'treasure': 'an island for each player and small ones between them for treasure', 'shared': 'one ring of land shared by all the players, with an island in the middle'}
def tell_isles(f):
    s = f['shape']; out = [{'own': 'No `zone` is written. That is the secret: each player then has a zone of his own, and lands of different zones keep apart.', 'centre': 'The players have no `zone` of theirs written, so each has his own. The middle land has `zone 2`, which no player has.', 'treasure': f'The players have no `zone` written, so each has his own. The {COUNT[f["k"]]} small lands each have a different `zone`: without it they would all share one and could grow together.',
        'team': '`set_zone_by_team` gives allies the same zone, so their lands may touch. Enemies have another zone and stay apart.', 'shared': '`zone 1` is the same for all players, so their lands grow together. The middle has `zone 2` and stays apart.'}[s]]
    out.append(f'`other_zone_avoidance_distance {f["gap"]}` stops the growth {f["gap"]} tiles before a land of another zone.' + (' Every land must have this line, or it does not hold.' if s in ('centre', 'treasure', 'shared') else ''))
    if s != 'team': out.append(f'`circle_radius {f["circle"]} 0` sets all players at the same distance from the middle. That, and the same size for all, is what makes it fair.')
    if s in ('centre', 'treasure', 'shared'): out.append(f'`land_id {f["ident"]}` is the name by which you place objects on {"these islands" if s == "treasure" else "this island"} later.')
    return out


def prize(f, rng):
    """What stands on the neutral lands"""
    n = rng.choice([5, 6, 7, 8]); rel = rng.choice([0, 1, 2]) if f['shape'] != 'treasure' else rng.choice([0, 1]); wolf = rng.choice([0, 2, 3]); on = f'place_on_specific_land_id {f["ident"]}'
    code = [block('create_object GOLD', f'number_of_objects {n}', 'set_tight_grouping', G, on)] + ([block('create_object RELIC', f'number_of_objects {rel}', G, on)] if rel else []) + ([block('create_object WOLF', f'number_of_objects {wolf}', 'set_loose_grouping', G, on)] if wolf else [])
    where = 'each small island' if f['shape'] == 'treasure' else 'the island in the middle'
    return '\n\n'.join(code), f'On {where}: {both(f"{n} gold", f"{COUNT[rel]} relic" + "s" * (rel > 1) if rel else "", f"{COUNT[wolf]} wolves" if wolf else "")}.' + (' All the small islands have the same `land_id`, so each of them gets all of this.' if f['shape'] == 'treasure' else '')


def home(rng, held=False):
    """A player's own camp, in the area of his own first block"""
    kind = rng.choice(['mill', 'lumber', 'mine']); area = rng.choice([61, 8, 140, 220, 305]) + (3 if held else 0); lo = rng.choice([14, 15, 16, 17]); hi = lo + rng.choice([3, 4, 5]); r = rng.choice([4, 5, 6, 7]); n = rng.choice([3, 4, 5, 6, 7])
    if kind == 'mill': code = [block('create_object MILL', E, f'min_distance_to_players {lo}', f'max_distance_to_players {hi}', f'actor_area {area}', f'actor_area_radius {r}'), block('create_object DEER', f'number_of_objects {n}', E, G, f'actor_area_to_place_in {area}')]; facts = [f'Each player gets a mill {lo} to {hi} tiles from home, with the area {area} around it.', f'His {n} deer may stand only in that area, {r} tiles on every side of the mill.']
    if kind == 'lumber': far = rng.choice([45, 50, 60]); v = rng.choice([2, 3, 4]); code = [block('create_object LUMBER_CAMP', E, f'max_distance_to_players {far}', 'place_on_forest_zone', 'find_closest', f'actor_area {area}', f'actor_area_radius {r}'), block('create_object VILLAGER', E, f'number_of_objects {v}', f'actor_area_to_place_in {area}', 'find_closest')]; facts = ['`place_on_forest_zone` and `find_closest` together put the lumber camp at the nearest wood.', f'{COUNT[v].capitalize()} villagers stand in its area, ready to cut.']
    if kind == 'mine': code = [block('create_object GOLD', f'number_of_objects {n}', 'set_tight_grouping', E, G, f'min_distance_to_players {lo}', f'max_distance_to_players {hi}', f'actor_area {area}', f'actor_area_radius {r}'), block('create_object MINING_CAMP', E, f'actor_area_to_place_in {area}', 'override_actor_radius_if_required')]; facts = [f'Each player gets {n} gold, {lo} to {hi} tiles from home.', 'His mining camp may stand only in the area of that gold. `override_actor_radius_if_required` widens the area if the building does not fit.']
    return '\n\n'.join(code), dict(kind='home', what=kind), facts + [f'Both blocks have `{E}`, and that is needed: only objects of a player may be put into the area of a player.']


def clear(rng, held=False):
    """A middle that an object must avoid, for every size of map"""
    part = rng.choice([5, 6, 8]) if not held else 7; area = rng.choice([900, 950, 1500]) + (1 if held else 0); thing = rng.choice(['RELIC', 'GOLD', 'STONE', 'WOLF']); n = rng.choice([5, 6, 8]); far = rng.choice([25, 30])
    lines = [f'{"if" if i == 0 else "elseif"} {m}\n  create_actor_area {s // 2} {s // 2} {area} {s // part}' for i, (m, s) in enumerate(SIDES.items())] + ['endif']
    obj = block(f'create_object {thing}', f'number_of_objects {n}' if thing in ('RELIC', 'WOLF') else f'number_of_objects 4\n  number_of_groups {n}\n  set_tight_grouping', G, f'min_distance_to_players {far}', 'temp_min_distance_group_placement 20', f'avoid_actor_area {area}')
    return '\n'.join(lines) + '\n\n' + obj, dict(kind='clear', thing=thing), ['`create_actor_area` counts in tiles, not in percent. So each size of map needs its own line, and the middle is half the side: 60 on a Tiny map of 120, 120 on a Gigantic one of 240.', f'The last number is how far the area reaches: here the side divided by {part}.', f'`avoid_actor_area {area}` then keeps {P.NAME.get(thing, thing.lower())} out of it.']


# ---------------------------------------------------------------- the faults
def spoil(code, f, rng):
    """[(name, spoiled code, what goes wrong, the cure)]"""
    out = []; sub = lambda a, b, n=1: re.sub(a, b, code, count=n)
    def add(name, bad, why, cure): out.append((name, bad, why, cure)) if bad != code else None
    if f['kind'] == 'camp':
        bs = code.split('\n\n'); who = MANY(f['who'][0]); a = f['area']; p = 'relic' if f['prize'] == 'RELIC' else f'{f["prize"].lower()} mine'
        add('no such area', '\n\n'.join(bs[1:] + bs[:1]), f'The {who} are asked to stand in the area {a}, but no area {a} exists yet: the block that makes it comes later. The game places objects in the order of the file.', f'Put the {p} first and the guards after it.')
        add('no such area', sub(rf'  actor_area {a}\n  actor_area_radius \d+\n', ''), f'The guards look for the area {a}, and nobody makes it.', f'Give the {p} `actor_area {a}` and a radius.')
        add('no such area', sub(rf'actor_area_to_place_in {a}', f'actor_area_to_place_in {a + 1}', 9), f'The {p} makes the area {a}, but the guards look for {a + 1}. Two numbers, so two strangers.', 'Write the same number in both.')
        add('guards too far apart', sub(rf'(actor_area_to_place_in {a}\n  temp_min_distance_group_placement) \d+', rf'\1 {f["d"] + 10}', 9), f'The guards of one block keep {f["d"] + 10} tiles apart, but the treasures may be only {f["d"]} tiles from each other. When one has its guard, its neighbour is too near to get another, and stays bare.', f'Lower it to {f["g"]}: more than the {2 * f["r"]} tiles across one area, and no more than {f["d"]} less {2 * f["r"]}.')
        add('pushed out', code.replace(f'temp_min_distance_group_placement {f["d"]}', f'min_distance_group_placement {f["d"]}', 1), f'`min_distance_group_placement {f["d"]}` on the {p} holds for every object that comes later too. So the guards must stay {f["d"]} tiles away, and the area reaches only {f["r"]}. No place satisfies both, and no guard appears.', '`temp_min_distance_group_placement` keeps the distance for this one block only.')
        add('wrong kind of area', code.replace('number_of_objects 9320', f'number_of_objects 9320\n  {E}'), f'The {p} belongs to no player, so its area is a common one. Objects with `{E}` do not belong in a common area: the guide warns against it, and you cannot count on where they will stand.', f'Take `{E}` out of the guards.')
        add('guards everywhere', sub(rf'  actor_area_to_place_in {a}\n', '', 9), f'Nothing ties the guards to the {p}. With 9320 asked for, they fill the whole map, one every {f["g"]} tiles, towns included.', f'Put `actor_area_to_place_in {a}` back.')
        if not set(f['who']) <= BEASTS:
            add('guards desert', sub(f'  {U}\n', '', 9), 'These guards guard nothing: soldiers of Gaia join the first player who finds them, and he gets the men and the treasure.', f'Add `{U}` after `{G}`.')
            add('hostile before gaia', sub(f'  {G}\n  {U}\n', f'  {U}\n  {G}\n', 9), f'`{U}` stands before `{G}`, and the guide says plainly that it must come after it. Placed so, you cannot count on it.', 'Change the two lines round.')
    if f['kind'] == 'isles':
        s = f['shape']
        if s in ('own', 'centre', 'treasure'): add('one zone', code.replace('  clumping_factor 15\n', '  clumping_factor 15\n  zone 1\n', 1), '`zone 1` stands on the lands of the players. The same zone for all means that their lands may grow together, so you get one continent and not islands.', 'Take the line out. With no zone written, each player has his own.')
        if s in ('centre', 'treasure', 'shared'):
            i = code.index('create_land {'); add('no water kept between', code[:i] + code[i:].replace(f'  other_zone_avoidance_distance {f["gap"]}\n', '', 1), 'One of the neutral lands has no `other_zone_avoidance_distance`. Both lands must have it, or nothing keeps them apart, and the coasts may touch.', f'Give it `other_zone_avoidance_distance {f["gap"]}` like the others.')
        add('no sea', code.replace('base_terrain WATER', f'base_terrain {f["soil"]}'), f'`base_terrain {f["soil"]}` fills the map with the same ground as the lands. The gaps are there, but there is no water in them.', 'The ground between islands must be water: `base_terrain WATER`.')
        add('land_id on players', code.replace('  clumping_factor 15\n', f'  clumping_factor 15\n  land_id {f["ident"] + 30}\n', 1), f'`land_id` in `create_player_lands` takes the lands away from `{E}`. The islands appear, but no Town Center, no villagers and no mines.', 'Take `land_id` out of the players\' lands. It belongs on neutral lands only.')
    return out


def wrong(name, bad, good):
    """A spoiled piece must be caught: by the rules, or by what it must have"""
    if name == 'one zone': return any('zone' in a and c == 'create_player_lands' for c, _, a, _ in blocks(bad)) and not any('zone' in a and c == 'create_player_lands' for c, _, a, _ in blocks(good))
    if name == 'no sea': return 'WATER' not in bad and 'WATER' in good
    return name in joined(bad) and name not in joined(good)


# ---------------------------------------------------------------- guards for a real map
RELIC = re.compile(r'^([ \t]*)create_object\s+RELIC\s*\{([^{}]*)\}', re.M)
def guard(host, rng):
    """(the map with guards, the old block, the new blocks, facts), or None"""
    sick = {k for _, k in W.found(host)}
    if sick - {D.LOOK, D.PASSED}: return
    hits = list(RELIC.finditer(host))
    if len(hits) != 1: return
    m = hits[0]; before = re.sub(r'/\*.*?\*/', ' ', host[:m.start()], flags=re.S); toks = before.split()
    if before.count('/*') or sum(t == 'if' for t in toks) != sum(t == 'endif' for t in toks) or toks.count('start_random') != toks.count('end_random') or '/*' in m[2] or re.search(r'\b(if|start_random|rnd|actor_area\w*)\b', m[2]): return
    _, _, a, order = blocks(m[0])[0]; 
    if E in a or 'place_on_specific_land_id' in a or 'second_object' in a or 'number_of_objects' not in a or not all(x[0].isdigit() for x in a.values() if x): return
    who = rng.choice([['WOLF'] * 2, ['WOLF'] * 3, ['WOLF'], ['SPEARMAN', 'ARCHER'], ['LONG_SWORDSMAN', 'ARCHER'], ['KNIGHT'], ['LIGHT_CAVALRY'] * 2, ['WATCH_TOWER']]); r = rng.choice([4, 5]); was = max(int(a.get(k, ['0'])[0]) for k in ('temp_min_distance_group_placement', 'min_distance_group_placement')); d = max(30, was)
    if was > 60: return
    g = rng.choice([x for x in (16, 18, 20, 22, 25) if 3 * r <= x <= d - 2 * r]); area = next(x for x in (1234, 4321, 7007) if str(x) not in host)
    lines = [f'{k} {" ".join(v)}'.strip() for k, v in a.items() if k not in ('temp_min_distance_group_placement', 'min_distance_group_placement', G)]
    new = '\n\n'.join([block('create_object RELIC', *lines, G, f'temp_min_distance_group_placement {d}', f'actor_area {area}', f'actor_area_radius {r}'), *guards(who, area, g)]); whole = host[:m.start()] + new + host[m.end():]
    if collections.Counter(k for _, k in W.found(whole)) - collections.Counter(k for _, k in W.found(host)) or joined(whole) - joined(host): return
    facts = [f'The relics come first, and each makes an area {area}, {r} tiles on every side.', f'After them stand the guards, {company(who)} for each relic, bound to that area by `actor_area_to_place_in {area}`.']
    if 'min_distance_group_placement' in a and int(a['min_distance_group_placement'][0]) > r: facts.append(f'Your relics had `min_distance_group_placement {a["min_distance_group_placement"][0]}`. That holds off every later object too, so the guards could never have come near. I made it `temp_min_distance_group_placement {d}`, which holds for the relics alone.')
    elif was != d: facts.append(f'I set the relics {d} tiles apart' + (f', where they had {was}' if was else '') + ', so that the camps do not run into each other.')
    if not set(who) <= BEASTS: facts.append(f'`{U}` keeps them enemies of everyone. Without it they would join the first player who finds them.')
    return whole, m[0], new, facts, who


# ---------------------------------------------------------------- whole maps
WOOD = {'GRASS': ('FOREST', 'OAKTREE'), 'GRASS2': ('PINE_FOREST', 'PINETREE'), 'GRASS3': ('FOREST', 'OAKTREE'), 'DIRT': ('FOREST', 'OAKTREE'), 'DESERT': ('PALM_DESERT', 'PALMTREE'), 'SNOW': ('SNOW_FOREST', 'SNOWPINETREE')}
GROUND = {'GRASS': 'green', 'GRASS2': 'green', 'GRASS3': 'green', 'DIRT': 'dry', 'DESERT': 'desert', 'SNOW': 'snowy'}
NAMES = 'Insulae Fortunatae,Mare Clausum,Custodes,Thesaurus Neptuni,Lupi et Aurum,Arx Insularum,Portus Novus,Corona Maris,Silva Custodum,Vigiles,Aurea Meta,Litora Quieta,Fretum,Sacra Via,Hiberna,Castra Lupina,Cyclades,Sinus Arabicus,Ultima Thule,Nemus Sacrum,Aquae Mediae,Reliquiae,Turris Sola,Campus Martius,Stagnum,Ora Ferrata,Tres Insulae,Mons Custos,Ager Publicus,Nauarchus'.split(',')


def whole_map(shelf, rng, name, held=False):
    """(brief, script, facts, sources)"""
    sea = rng.random() < .6; src = []
    lands, f = isles(rng, held) if sea else (None, None); soil = f['soil'] if sea else rng.choice(list(WOOD)); wood, tree = WOOD[soil]
    if not sea: pct = 100; lands = f'base_terrain {soil}\n\n' + block('create_player_lands', f'terrain_type {soil}', f'land_percent {rng.choice([60, 70, 80])}', f'base_size {rng.choice([9, 10, 12])}', f'circle_radius {rng.choice([34, 36, 38])} 2', 'clumping_factor 15', 'zone 1')
    def from_shelf(k, reach):
        code, n = rng.choice([(c, n) for c, n in shelf[k] if all(int(x) <= reach for x in re.findall(r'max_distance_to_players (\d+)', c)) and 'terrain_to_place_on' not in c and 'second_object' not in c and not W.missing(c)]); src.append(n); return code
    want, facts, objects = [], [], []
    objects.append(('the start of each player', block('create_object TOWN_CENTER', E, 'min_distance_to_players 0', 'max_distance_to_players 0') + '\n\n' + block('create_object VILLAGER', E, 'min_distance_to_players 6', 'max_distance_to_players 6') + '\n\n' + block('create_object SCOUT', 'number_of_objects 1', E, 'min_distance_to_players 7', 'max_distance_to_players 9')))
    objects.append(('gold, stone and berries at home', from_shelf('home_mines', 26))); objects.append(('sheep', from_shelf('herd', 26)))
    if rng.random() < .8: objects.append(('deer and boar', from_shelf('hunt', 26)))
    hilly, hunters = rng.random() < .5, False
    if sea:
        want.append(TITLE[f['shape']]); facts.append(('**The lands:** ' + tell_isles(f)[0]))
        if f['shape'] in ('centre', 'treasure', 'shared'):
            c, t = prize(f, rng); objects.append(('the prize on the neutral land', c)); want.append('a prize of ' + ('gold' if 'RELIC' not in c else 'gold and relics') + (' on each small island' if f['shape'] == 'treasure' else ' on the middle one') + (', watched by wolves' if 'WOLF' in c else '')); facts.append('**The prize:** ' + t)
        objects.append(('fish', block('create_object TUNA', f'number_of_objects {rng.choice([10, 12, 14])}', 'set_scaling_to_map_size', G, 'temp_min_distance_group_placement 6', 'max_distance_to_other_zones 4') + '\n\n' + block('create_object SHORE_FISH', f'number_of_objects {rng.choice([10, 12, 15])}', 'set_scaling_to_map_size', G, 'temp_min_distance_group_placement 5'))); want.append('fish in the sea')
    if not sea or f['shape'] in ('own', 'team') and rng.random() < .6:
        while True:
            c, k = camp(rng, held)
            if not sea or k['prize'] == 'RELIC' and k['away'] <= 30 or sea and k['away'] > 30: break
        if sea: c = re.sub(r'min_distance_to_players \d+', 'min_distance_to_players 20', c); k['away'] = 20
        objects.append(('the guarded treasure', c)); want.append(f'{"relics" if k["prize"] == "RELIC" else k["prize"].lower() + " mines"} guarded by {both(*dict.fromkeys(MANY(x) for x in k["who"]))}'); facts.append('**The guards:** ' + company(k['who']) + f' for each {"relic" if k["prize"] == "RELIC" else "mine"}, bound to it by the area {k["area"]}.')
    if not sea:
        if rng.random() < .5:
            c, h, t = home(rng, held)
            if h['what'] != 'mine': objects.append(('a camp for each player', c)); want.append('a mill with deer for each player' if h['what'] == 'mill' else 'a lumber camp with villagers at the nearest wood for each player'); facts.append('**The camps:** ' + t[0])
        objects.append(('gold and stone in the field', from_shelf('far_mines', 99)))
    elif all('RELIC' not in c for _, c in objects): objects.append(('relics', block('create_object RELIC', 'number_of_objects 5', G, 'min_distance_to_players 15', 'temp_min_distance_group_placement 25')))
    if not sea and all('create_object RELIC' not in c for _, c in objects): objects.append(('relics', block('create_object RELIC', 'number_of_objects 5', G, 'min_distance_to_players 30', 'temp_min_distance_group_placement 30')))
    objects.append(('loose trees near the towns', block(f'create_object {tree}', f'number_of_objects {rng.choice([6, 8, 10])}', G, E, 'min_distance_to_players 5', 'max_distance_to_players 11')))
    if hilly: want.append('some hills')
    hills = f'<ELEVATION_GENERATION>\n/* low hills */\n' + block(f'create_elevation {rng.choice([2, 3])}', f'base_terrain {soil}', f'number_of_tiles {rng.choice([500, 700, 900])}', f'number_of_clumps {rng.choice([5, 6, 8])}', 'set_scale_by_size', 'enable_balanced_elevation') + '\n\n' if hilly else ''
    trees = block(f'create_terrain {wood}', f'base_terrain {soil}', f'land_percent {rng.choice([5, 6, 7]) if sea else rng.choice([10, 12, 14])}', f'number_of_clumps {rng.choice([10, 12, 14])}', 'spacing_to_other_terrain_types 3', 'set_avoid_player_start_areas', 'set_scale_by_groups')
    if sea: trees += '\n\n/* deep water, away from the coasts */\n' + block('create_terrain DEEP_WATER', 'base_terrain WATER', f'land_percent {rng.choice([10, 15, 20])}', f'number_of_clumps {rng.choice([6, 8, 10])}', 'spacing_to_other_terrain_types 4', 'set_scale_by_groups')
    ways = '' if sea else '<CONNECTION_GENERATION>\n/* every player can reach every other on foot */\n' + block('create_connect_all_players_land', f'replace_terrain {wood} {soil}', f'terrain_cost {wood} 7', f'terrain_cost {soil} 1', f'terrain_size {wood} 2 1', f'terrain_size {soil} 0 0') + '\n\n'
    place = f'{GROUND[soil]} {"islands" if sea else "land"}'; brief = f'{place}: {both(*want)}'
    code = f'/* {name}\n   Wish: {brief}\n   Read by a program, not yet tried in the game. */\n\n<PLAYER_SETUP>\nrandom_placement\n\n<LAND_GENERATION>\n/* the lands */\n{lands}\n\n{hills}<TERRAIN_GENERATION>\n/* the woods */\n{trees}\n\n{ways}<OBJECTS_GENERATION>\n' + '\n\n'.join(f'/* {t} */\n{c}' for t, c in objects) + f'\n\n/* {library.SEAL} */'
    return brief, code, facts, src


# ---------------------------------------------------------------- the lessons
HOME = {'camp': 'OBJECTS', 'home': 'OBJECTS', 'clear': 'OBJECTS', 'isles': 'LAND'}
LAST = {'camp': 'The order matters: nothing may stand in the file between the treasure and its guards that could take their places. On a small map fewer camps may fit than you ask for. Untested in the game.', 'isles': 'Untested in the game. On a small map with many players, lower the gap or the islands will be thin.', 'home': 'Untested in the game.', 'clear': 'Untested in the game.'}
def wish(f, rng):
    """One way to ask for a piece"""
    if f['kind'] == 'isles': return rng.choice(['Write the land section for {}.', 'I want {}. How do I lay out the lands?', 'How do I make a fair water map with {}?', 'Give me the lands for this: {}.']).format(TITLE[f['shape']])
    if f['kind'] == 'camp':
        what = {'RELIC': 'relic', 'GOLD': 'neutral gold mine', 'STONE': 'neutral stone mine'}[f['prize']]; who = company(f['who'])
        return rng.choice([f'I want every {what} guarded by {who}. Write it.', f'How do I put {who} beside each {what}?', f'Guard each {what}: {who}. There should be {f["n"]} of them on the map.', f'Make {f["n"]} {what}s, each with {who} around it, so that nobody takes one for free.'])
    if f['kind'] == 'home': return rng.choice({'mill': ['Give each player a mill with deer around it.', 'I want deer to stand right beside each player\'s mill. How?'], 'lumber': ['Each player should start with a lumber camp at the nearest wood, and villagers there.', 'How do I place a lumber camp at the nearest forest with villagers beside it?'], 'mine': ['Put a mining camp beside the main gold of each player.', 'How do I make a mining camp stand next to the gold?']}[f['what']])
    t = {'RELIC': 'relics', 'GOLD': 'gold', 'STONE': 'stone', 'WOLF': 'wolves'}[f['thing']]; return rng.choice([f'Keep the {t} out of the middle of the map, on every map size.', f'I do not want {t} near the centre. How do I forbid it?'])


def sums(rng):
    """Reckoning the two spacings, and the why of the rules"""
    out = []
    for r, d in rng.sample([(r, d) for r in (3, 4, 5, 6, 7, 8) for d in (30, 32, 36, 40, 44, 46, 50, 55, 60)], 24):
        lo, hi = 2 * r, d - 2 * r; out.append((rng.choice([f'My relics stand {d} tiles apart, each with an actor area of radius {r}. How far apart should I keep the guards, if each relic is to get one?', f'Relics: `temp_min_distance_group_placement {d}`, `actor_area_radius {r}`. What spacing do I give the guards so that no relic stays bare and none gets two from one block?']),
            f'More than {lo}, and at most {hi}.\n\n- **More than {lo}:** the area reaches {r} tiles on each side, so it is {lo} tiles across. Guards farther apart than that cannot both stand in it. (Measured from corner to corner it is a little more, so do not go close to {lo}.)\n- **At most {hi}:** two relics are {d} tiles apart or more, and each guard may stand up to {r} tiles to the wrong side. {d} less {r} less {r} is {hi}. Above that, a guard at one relic can keep the next relic from getting one.\n\nI would take {max(lo + 2, min(hi, (lo + hi) // 2 + 1))}. This is reckoning on the rules of the guide, not a measurement in the game.', 'sum', 'camp', '', ''))
    for q, a in WHY: out.append((q, a, 'why', 'rules', '', ''))
    return out


WHY = [
 ('What is the difference between `min_distance_group_placement` and `temp_min_distance_group_placement`, and why does it matter for guarded relics?', 'The first holds for this block **and for every object that comes later**. The second holds for this block only.\n\nSuppose your relics have `min_distance_group_placement 30`. Then the wolves that come after them must also stay 30 tiles away, and a relic can never have a guard beside it. With `temp_min_distance_group_placement 30` the relics are spread in the same way, and the guards are free to come near.'),
 ('I gave my neutral islands no `zone`. Is that a problem?', 'It can be. Lands made with `create_land` all share one zone, -10, unless you say otherwise. Lands of the same zone may grow into each other, so two islands that start near one another can become one. Give each its own: `zone 2`, `zone 3`, `zone 4`. The lands of `create_player_lands` are different: without a zone, each player has his own.'),
 ('Why do my islands touch, although one of them has `other_zone_avoidance_distance 10`?', 'Because **both** lands need the line. If only one has it, nothing keeps them apart. If both have it with different numbers, the smaller one counts. And if the two lands share a zone, the distance does not hold for their growth at all.'),
 ('How do I let allies share an island?', 'Put `set_zone_by_team` into `create_player_lands`. Allies then have the same zone, and their lands may grow together. Enemies have another zone, and `other_zone_avoidance_distance` keeps them apart. Write no `zone` beside it: the two exclude each other.'),
 ('I put `land_id 5` into `create_player_lands` and now nobody has a Town Center. Why?', '`land_id` there disables `set_place_for_every_player`. The lands stand, but the game no longer takes them for the lands of players, and everything that should be placed for each player is lost. Take the line out. Use `land_id` only on neutral lands from `create_land`.'),
 ('Can I place a player\'s villagers into the actor area of a neutral relic?', 'Better not. A relic without a player or a land id makes a common area, and only common objects belong there. For things of a player, let an object of that player make the area, with `set_place_for_every_player` on both blocks. An area made by an object placed with `place_on_specific_land_id` accepts both kinds.'),
 ('My gaia knights left the relic they should guard and joined my enemy. What did I forget?', '`set_gaia_unconvertible`, after `set_gaia_object_only`. Without it, units of Gaia join the first player who finds them. With it, they are enemies of everyone and attack what comes near. One warning: it does not work when you test the map from the scenario editor, so start a real game to see it.'),
 ('Do wolves need `set_gaia_unconvertible` to guard a relic?', 'No. Wolves attack by nature and nobody can win them over by finding them. `set_gaia_object_only` is enough. Soldiers and towers of Gaia are the ones that need it.'),
 ('What makes an island map fair?', 'Four things you can write:\n\n1. **Equal distance from the middle:** `circle_radius 36 0`. The 0 means no variance.\n2. **Equal size:** one `create_player_lands` with one `land_percent` and one `base_size` for all.\n3. **Equal mines at home:** everything with `set_place_for_every_player`, and narrow distances.\n4. **The prize in the middle or on many equal islands**, not on one island at the side.\n\nThe growth of the coasts stays a matter of luck, so make a few maps and compare them.'),
 ('In what order do I write a guarded treasure?', 'The treasure first, its guards straight after it. The game places objects from the top of the file to the bottom, so the area must exist before anyone can be told to stand in it. And the fewer blocks stand between the two, the better: something else could take the ground beside the relic.'),
 ('`place_on_specific_land_id 13` with `set_place_for_every_player` in one block: is that allowed?', 'No, they exclude each other. The first places the object on the lands with the number 13, the second on the land of each player. Write two blocks if you want both.'),
 ('I have four islands with the same `land_id 21`. Where does one block of 6 gold go?', 'To all four. When several lands share an id, the block is carried out for each of them, so you get 6 gold on every island, 24 in all. If you want it on one only, give that island its own number, or add `generate_for_first_land_only`.'),
 ('Two blocks make the same `actor_area 50`, one with radius 4 and one with radius 9. Which counts?', 'The radius of the first object that was placed. All areas with the same number share it. If you need two sizes, use two numbers.'),
 ('I left `actor_area_radius` out. How big is the area?', 'Radius 1, so 3 by 3 tiles. That is enough for a wolf beside a relic, and very little for a tower with soldiers. Write the radius yourself when more than one guard must fit.'),
 ('Why do my `create_actor_area` numbers fit one map size and not the others?', 'Because they are tiles, not percent. The middle is `60 60` on a Tiny map of 120 tiles, but `100 100` on a Large one of 200. Write one line for each size, inside `if TINY_MAP`, `elseif SMALL_MAP` and so on.'),
 ('I want a big map with islands, guards and a prize in the middle. How do I keep such a long script in order?', 'Build it from pieces, each finished before the next:\n\n1. **The lands**, with a zone and a `land_id` for every neutral one.\n2. **Hills and woods**, by the grounds you have really laid.\n3. **The home of each player:** Town Center, villagers, scout, mines, food.\n4. **The prize**, on its `land_id`.\n5. **The guarded treasures**, each with its guards directly after it, and each with its own area number.\n6. **Fish, relics, loose trees.**\n\nKeep a small list of the numbers in a remark at the top: which `land_id` and which `actor_area` belongs to what. In long scripts the faults come mostly from two pieces that use the same number.'),
]
WANTED = {'piece': 130, 'wound': 120, 'whole': 120}
def fence(t): return W.fence(t)


def write(made, rng):
    code, f, facts = made; return f'Under `<{HOME[f["kind"]]}_GENERATION>`:\n\n{fence(code)}\n\n' + '\n'.join('- ' + x for x in facts) + f'\n\n{LAST[f["kind"]]}'
def make(kind, rng, held=False):
    if kind == 'camp': c, f = camp(rng, held); return c, f, tell_camp(f)
    if kind == 'isles': c, f = isles(rng, held); return c, f, tell_isles(f)
    return {'home': home, 'clear': clear}[kind](rng, held)
def shelf_of(teach):
    shelf = collections.defaultdict(dict)
    with ProcessPoolExecutor(4) as pool:
        for name, xs in pool.map(P.harvest, teach, chunksize=8):
            for k, c in xs:
                if k in ('home_mines', 'herd', 'hunt', 'far_mines') and P.plain(k, c) and not W.split_shapes(c) & W.exam_shapes(): shelf[k].setdefault(W.squeeze(c), (c, name))
    return {k: list(v.values()) for k, v in shelf.items()}


def build():
    rng = random.Random(77); teach, hold, *_ = W.sets(); out, asked, codes = [], set(), set()
    def put(q, a, form, kind, host='', src=''):
        if q in asked: return False
        asked.add(q); out.append((q, a, form, kind, host, src)); return True
    while sum(o[2] == 'piece' for o in out) < WANTED['piece']:
        made = make(rng.choice(['camp'] * 5 + ['isles'] * 4 + ['home'] * 2 + ['clear']), rng); assert sound(f'<{HOME[made[1]["kind"]]}_GENERATION>\n{made[0]}'), made[0]
        q = wish(made[1], rng)
        if q in asked: q += ' ' + rng.choice([f'The gap between them: {made[1].get("gap")} tiles.' if 'gap' in made[1] else 'Explain the numbers.', f'The ground should be {P.NAME.get(made[1].get("soil"), str(made[1].get("soil")).lower())}.' if 'soil' in made[1] else 'Tell me where it goes.', 'And tell me why it works.'])
        put(q, write(made, rng), 'piece', made[1]['kind'])
    kinds = collections.Counter()
    while sum(o[2] == 'wound' for o in out) < WANTED['wound']:
        code, f, _ = make(rng.choice(['camp', 'camp', 'isles']), rng); name, bad, why, cure = min(spoil(code, f, rng), key=lambda x: (kinds[x[0]], rng.random())); assert wrong(name, bad, code), name; kinds[name] += 1
        ask = rng.choice({'camp': ['My guarded treasures do not come out right. What is wrong?', 'I expected guards at every treasure, and it does not work. Find the fault.', 'Look over this block before I use it.'], 'isles': ['These should be islands, but something is wrong. What?', 'Find the fault in my land section.', 'Check these lands, please.']}[f['kind']])
        put(f'{ask}\n\n{fence(bad)}', f'{why}\n\n{cure}\n\n{fence(code)}\n\nEverything else was sound, and I left it alone.', 'wound', name)
    hosts = [(n, W.tidy(t)) for n, t in teach if len(t) < 16000 and not re.search(r'@\w|https?:|www\.|discord', t, re.I)]; rng.shuffle(hosts)
    for n, t in hosts:
        if W.split_shapes(t) & W.exam_shapes(): continue
        got = guard(t, rng)
        if not got: continue
        whole, old, new, facts, who = got; full = len(t) < 6500 and rng.random() < .5; facts = '\n'.join('- ' + x for x in facts)
        ask = rng.choice(['Let {} guard the relics of this map.', 'The relics on this map are too easy to take. Put {} beside each.']).format(company(who)) + (' Give me the whole file.' if full else ' Only the part that changes.')
        put(f'{ask}\n\n{fence(t)}', (f'{facts}\n\nThe whole map:\n\n{fence(whole)}\n\nThe rest I left as it was.' if full else f'This block goes out:\n\n{fence(old.strip())}\n\nThese go in, at the same place:\n\n{fence(new)}\n\n{facts}') + ' I have read it, not played it.', 'guarded whole' if full else 'guarded', 'camp', n)
    for x in sums(rng): put(*x)
    shelf = shelf_of(teach); names = []; briefs = set(); tries = 0
    while sum(o[2] == 'whole' for o in out) < WANTED['whole']:
        name = rng.choice(NAMES); brief, code, facts, src = whole_map(shelf, rng, name); tries += 1; assert tries < 3000
        assert sound(code) and not library.unfinished(code) if hasattr(library, 'unfinished') else sound(code), (W.found(code), W.missing(code), joined(code), code)
        if brief in briefs: continue
        briefs.add(brief); q = rng.choice(['Make me a whole map: {}.', 'I want a complete map with {}.', 'Build this for me, finished and ready to paste: {}.', 'A whole script, please: {}.']).format(brief)
        put(q, f'{rng.choice(["Here it is, complete.", "Finished, from the first section to the last line.", "Dictum, factum. The whole map:", "Every section is there."])}\n\n' + '\n'.join('- ' + x for x in facts) + f'\n\n{fence(code)}\n\nThe home mines and herds come from real maps: {both(*sorted({Path(x).stem for x in src}))}. The whole is read by a program, not yet played. Make one map of each size you care for, and tell me what stands badly.', 'whole', 'whole', '', '; '.join(sorted(set(src))))
    return out, asked, codes, kinds


# ---------------------------------------------------------------- the exam
def paper(asked):
    """18 tasks with numbers that no lesson has"""
    rng = random.Random(501); out = []
    def add(q, kind, **k): assert q not in asked, q; out.append({'id': f'J{len(out) + 1}', 'question': q, 'kind': kind, **k})
    for who, what, n in ((['WOLF'] * 4, 'RELIC', 3), (['KNIGHT'] * 3, 'RELIC', 4), (['ARCHER'] * 2, 'STONE', 3), (['WATCH_TOWER'] * 2, 'GOLD', 3)): add(f'Write the objects for {COUNT[n]} {"relics" if what == "RELIC" else what.lower() + " mines"}, each of them guarded by {company(who)}.', 'camp', prize=what, who=who)
    for shape, gap in (('own', 15), ('team', 14), ('centre', 13), ('treasure', 11)): add(f'Write the land section of a water map: {TITLE[shape]}. Keep {gap} tiles of water between them.', 'isles', shape=shape, gap=gap)
    seen = set()
    while len(out) < 14:
        code, f, _ = make(['camp', 'camp', 'isles'][len(out) % 3], rng, True); xs = [x for x in spoil(code, f, rng) if x[0] not in seen]
        if not xs: continue
        name, bad, *_ = rng.choice(xs); seen.add(name); add(f'Something is wrong here. Find it and give me the sound block.\n\n{fence(bad)}', 'wound', fault=name, good=code)
    for q, k in (('a green map of islands, one for each player, with a neutral island in the middle that holds gold and is watched by jaguars', 'own'), ('a desert land map where three wolves guard each relic and every player has a mill with deer', 'camp'), ('a snowy map with one island for each team and relics guarded by skirmishers', 'team'), ('a dry land map where watch towers guard the neutral gold, with some hills', 'camp')): add(f'Make me a whole map, finished: {q}.', 'whole', needs=k)
    return out


def mark(answers, rows=None):
    """Three marks each: it is there, it obeys the rules of the guide, nothing in it is broken"""
    out = {}
    for r in rows or [json.loads(l) for l in (ROOT / 'exam/joined.jsonl').read_text(encoding='utf-8').splitlines()]:
        code = max(re.findall(r'```\w*\n(.*?)```', answers.get(r['id'], ''), re.S), key=len, default=''); bs = blocks(code); k = r['kind']; there = False
        text = code if re.search(r'^<\w+>', code, re.M) else f'<{"LAND" if "create_land" in code or "create_player_lands" in code else "OBJECTS"}_GENERATION>\n{code}'
        if k == 'camp': tied = collections.Counter(n for c, n, a, _ in bs if 'actor_area_to_place_in' in a); there = any(n == r['prize'] and 'actor_area' in a for c, n, a, _ in bs) and set(tied) >= set(r['who'])
        if k == 'isles':
            p = next((a for c, _, a, _ in bs if c == 'create_player_lands'), None); there = bool(p) and 'WATER' in code and (['set_zone_by_team' in p] if r['shape'] == 'team' else ['zone' not in p])[0] and all(a.get('other_zone_avoidance_distance') == [str(r['gap'])] for c, _, a, _ in bs if c in ('create_land', 'create_player_lands')) and sum(c == 'create_land' for c, *_ in bs) >= {'centre': 1, 'treasure': 2}.get(r['shape'], 0)
        if k == 'wound': there = bool(bs) and wrong(r['fault'], re.search(r'```rms\n(.*?)```', r['question'], re.S)[1], code) and {(c, n) for c, n, *_ in bs} >= {(c, n) for c, n, *_ in blocks(r['good'])}
        if k == 'whole': there = all(f'<{s}>' in code for s in ('PLAYER_SETUP', 'LAND_GENERATION', 'TERRAIN_GENERATION', 'OBJECTS_GENERATION')) and code.rstrip().endswith(f'/* {library.SEAL} */') and 'TOWN_CENTER' in code and {'own': 'WATER' in code, 'team': 'set_zone_by_team' in code, 'camp': 'actor_area_to_place_in' in code}[r['needs']]
        out[r['id']] = [there, there and not joined(text), there and not any(x not in (D.LOOK, D.PASSED) for _, x in W.found(text)) and not W.missing(text)]
    return out


if __name__ == '__main__':
    if sys.argv[1:2] == ['mark']:
        got = mark({r['id']: r['answer'] for r in map(json.loads, filter(str.strip, Path(sys.argv[2]).read_text(encoding='utf-8').splitlines()))})
        for i, v in got.items(): print(i, *('+' if x else '-' for x in v))
        print(f'{sum(map(sum, got.values()))} of {3 * len(got)}'); sys.exit()
    out, asked, _, kinds = build(); tasks = paper(asked); random.Random(4).shuffle(out)
    old = {json.loads(l)['contents'][0]['parts'][0]['text'] for p in [*(ROOT / 'training').glob('*.jsonl'), *(ROOT / 'next_class').glob('*.jsonl')] if p.name != 'joined_v1.jsonl' for l in p.read_text(encoding='utf-8').splitlines()}; assert not old & (asked | {t['question'] for t in tasks})
    (ROOT / 'next_class/joined_v1.jsonl').write_text(''.join(json.dumps({'contents': [{'role': 'user', 'parts': [{'text': o[0]}]}, {'role': 'model', 'parts': [{'text': o[1]}]}]}, ensure_ascii=False) + '\n' for o in out), encoding='utf-8')
    with (ROOT / 'next_class/joined_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'form', 'kind', 'map', 'pieces_from']); w.writerows([i, *o[2:]] for i, o in enumerate(out, 1))
    (ROOT / 'exam/joined.jsonl').write_text(''.join(json.dumps(t, ensure_ascii=False) + '\n' for t in tasks), encoding='utf-8')
    print(len(out), 'lessons', dict(collections.Counter(o[2] for o in out))); print(dict(kinds)); print(len(tasks), 'tasks')
