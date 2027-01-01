"""Whole maps of our own in one answer: every section written, every wish of the land drawn, and signed only because they are complete.

    python3 scripts/whole_lessons.py          # writes training/whole_v1.jsonl
The layouts and plans are ours (giant_wishes.py, giant_plans.py, whole_plans.py); this program turns them into script in a form short enough to write by hand.
Every script passes the checker, the plan and library.whole. None has been played in the game."""
import collections, csv, json, math, random, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import drawing as D, giant_lessons as L, giant_plans, giant_wishes, library, plan_lessons as P, whole_plans, workshop as W

SEAL = library.SEAL
plain = lambda s: re.sub(r'\s+', '', s.lower())
SOILS = {}
for r in library.rows('knowledge/rms/terrains_in_use.csv'): SOILS.setdefault(plain(P.called(r['name'])), r['name'])
SOILS.update({'grass': 'GRASS', 'dirt': 'DIRT', 'desert': 'DESERT', 'snow': 'SNOW', 'forest': 'FOREST', 'water': 'WATER'})
THINGS = {}
for n in [r['name'] for r in library.rows('knowledge/rms/names_in_use.csv')] + sorted(x.upper() for x in P.KNOWN): THINGS.setdefault(plain(P.called(n)), n)
THINGS.update({'gold': 'GOLD', 'stone': 'STONE', 'relic': 'RELIC', 'wolf': 'WOLF', 'wolve': 'WOLF', 'hawk': 'HAWK'})
TREE = {'PINE_FOREST': 'PINETREE', 'PALM_DESERT': 'PALMTREE', 'JUNGLE': 'JUNGLETREE', 'SNOW_FOREST': 'SNOWPINETREE', 'BAMBOO': 'BAMBOO_TREE', 'FOREST': 'OAKTREE'}
EACH, GAIA = 'set_place_for_every_player', 'set_gaia_object_only'


def soil(words): return SOILS[plain(words)]
def thing(words):
    w = plain(words)
    for x in (w, w.rstrip('s'), w[:-2] if w.endswith('es') else w):
        if x in THINGS: return THINGS[x]
    raise KeyError(words)


def block(head, *inside, say): return f'/* {say} */\n{head} {{\n' + ''.join(f'  {x}\n' for x in inside if x) + '}'


# ---------------------------------------------------------------- the land, in few pieces
def chain(points, width):
    """Places along a smooth way, so close that the squares of this width always touch."""
    way = [(min(99, max(0, round(x))), min(99, max(0, round(y)))) for x, y in D.bend(points)]; out, last = [way[0]], way[0]
    for c in way:
        if math.dist(out[-1], c) > width: out.append(last)
        last = c
    return out + [last] * (math.dist(out[-1], last) > width / 2)


def around(s):
    (cx, cy), r, w, gaps = s.points[0], s.n['radius'], s.n['width'], s.n.get('gaps', 0); n = math.ceil(6.2832 * r / (w * .85)); turn = math.pi / 4 if gaps in (2, 4) else 0
    return [(round(cx + r * math.cos(a)), round(cy + r * math.sin(a))) for a in (6.2832 * k / n for k in range(n)) if not any(abs((a - turn - 6.2832 * g / gaps + math.pi) % 6.2832 - math.pi) * r < 3.5 + w / 2 for g in range(gaps))]


def draw(text):
    """(the widths as constants, the lands), or None if the drawing needs shapes that lie over one another."""
    shapes = D.read(text)[0]; widths, out = {}, []
    spots = [(s, s.points[0], s.n['radius']) for s in shapes if s.verb == 'spot']
    fords = [x for x in spots if 'SHALLOW' in x[0].soil or x[0].soil == 'ICE']
    under = lambda c: next((s.soil for s, at, r in fords if math.dist(c, at) <= r), None)
    for i, s in enumerate(shapes):
        high = f" base_elevation {s.n['height']}" if s.n.get('height') else ''; said = D.lines_of(text)[i]
        if s.verb == 'spot':
            x, y = s.points[0]; r = s.n['radius']
            on = [t for t in shapes if t is not s and t.verb in ('line', 'ring') and any(math.dist((x, y), c) < r + t.n['width'] / 2 - 1 for c in (chain(t.points, t.n['width']) if t.verb == 'line' else around(t)))]
            if on and (s, (x, y), r) in fords and all(D.sea(t.soil) for t in on): continue                 # the river writes its own fords
            if on and not all(t.soil == s.soil for t in on) or any(t is not s and math.dist((x, y), c) < r + q - 2 for t, c, q in spots): return None
            out.append(f"/* {said} */\ncreate_land {{\n  terrain_type {s.soil}\n  land_position {x} {y}\n  land_percent {max(1, round(math.pi * r * r / 100))}\n  base_size 4\n  clumping_factor 15\n" + (f'  base_elevation {s.n["height"]}\n' if high else '') + '}'); continue
        if s.verb == 'edge':
            if s.side not in ('southwest', 'northeast', 'northwest', 'southeast'): return None
            d = s.n['depth']; w = d; near = {'southwest': lambda t: (d / 2, t), 'northeast': lambda t: (99 - d / 2, t), 'northwest': lambda t: (t, d / 2), 'southeast': lambda t: (t, 99 - d / 2)}[s.side]
            places = chain([near(d / 2), near(99 - d / 2)], w); places += [] if max(places[-1]) >= 99 - d / 2 - 1 else [tuple(map(round, near(99 - d / 2)))]
        else: w = s.n['width']; places = chain(s.points, w) if s.verb == 'line' else around(s)
        if not places: return None
        name = ('RIVER' if s.soil == 'WATER' and s.verb == 'line' else 'COAST' if s.verb == 'edge' else 'RING' if s.verb == 'ring' else 'ROAD_WIDTH' if 'ROAD' in s.soil else 'RIDGE' if high else 'BELT'); name += '' if widths.get(name, w) == w else f'_{w}'; widths[name] = w
        rows = [f'create_land {{ terrain_type {(D.sea(s.soil) and under(c)) or s.soil} land_position {c[0]} {c[1]} base_size {name} number_of_tiles 0{high} }}' for c in places]
        crossed = len([1 for f in fords if any(math.dist(c, f[1]) <= f[2] for c in places)])
        out.append(f"/* {said}{'; where it says ' + fords[0][0].soil + ' an army can cross' if crossed and D.sea(s.soil) else ''} */\n" + '\n'.join(rows))
    return widths, out


def constants(widths):
    sizes = list(D.SIZES.items()); rows = []
    for i, (label, size) in enumerate(sizes): rows += [f"{'if' if i == 0 else 'elseif'} {label}"] + [f'  #const {n} {D.base_for(w, size)}' for n, w in widths.items()]
    return '/* Half the width of one piece, in tiles, for each size of map: so no gap opens on a large one */\n' + '\n'.join(rows + ['else'] + [f'  #const {n} {D.base_for(w, 480)}' for n, w in widths.items()] + ['endif'])


# ---------------------------------------------------------------- the other parts, from the words of the plan
def heights(line, ground):
    if line.startswith('no hills'): return ''
    n, most = re.search(r'\b(\d+|a few)\b.*?up to (\d+) steps?', line).groups(); n = 4 if n == 'a few' else int(n); on = re.search(r'steps? on ([a-z0-9 ]+)', line); on = soil(on[1]) if on else ground
    return block(f'create_elevation {most}', f'base_terrain {on}', f'number_of_tiles {n * 130}', f'number_of_clumps {n}', 'set_scale_by_size', 'enable_balanced_elevation', say=line)


def patches(line, woods, ground):
    out = []
    for x in line.split(', '):
        m = re.match(r'([a-z0-9 ]+?) of (\d+) percent in (\d+) clumps?(?: on ([a-z0-9 ]+))?$', x)
        if not m: raise KeyError(x)
        out.append(block(f'create_terrain {soil(m[1])}', f'base_terrain {soil(m[4]) if m[4] else ground}', f'land_percent {m[2]}', f'number_of_clumps {m[3]}', *(['spacing_to_other_terrain_types 4', 'set_avoid_player_start_areas 12'] if woods else ['spacing_to_other_terrain_types 1']), 'set_scale_by_groups', say=x))
    return '\n\n'.join(out)


def town(sheep, tree):
    return '\n\n'.join([block('create_object TOWN_CENTER', EACH, 'min_distance_to_players 0', 'max_distance_to_players 0', say='one Town Center'), block('create_object VILLAGER', EACH, 'min_distance_to_players 6', 'max_distance_to_players 7', say='the usual villagers'),
        block('create_object SCOUT', 'number_of_objects 1', EACH, 'min_distance_to_players 7', 'max_distance_to_players 9', say='one scout'),
        block('create_object SHEEP', f'number_of_objects {sheep}', 'set_loose_grouping', GAIA, EACH, 'min_distance_to_players 7', 'max_distance_to_players 9', 'set_circular_placement', say=f'{sheep} sheep'),
        block(f'create_object {tree}', 'number_of_objects 8', GAIA, EACH, 'min_distance_to_players 5', 'max_distance_to_players 11', 'set_circular_placement', say='loose trees for the first wood')])


NEAR = {'gold': ('GOLD', 'set_tight_grouping', 12, 15), 'stone': ('STONE', 'set_tight_grouping', 14, 18), 'berries': ('FORAGE', 'set_tight_grouping', 10, 13), 'boars': ('BOAR', None, 16, 21), 'deer': ('DEER', 'set_loose_grouping', 15, 23)}
def near(line):
    out = []
    for x in line.split(', '):
        n, what = x.split(' ', 1); name, how, a, b = NEAR[what]
        out.append(block(f'create_object {name}', f'number_of_objects {n}', how, 'group_placement_radius 2' if how == 'set_tight_grouping' else '', GAIA, EACH, f'min_distance_to_players {a}', f'max_distance_to_players {b}', 'set_circular_placement', 'max_distance_to_other_zones 3' if name in ('GOLD', 'STONE') else '', say=x))
    return '\n\n'.join(out)


def far(line):
    every = re.search(r', all (at least \d+ tiles from the towns)$', line); line = line[:every.start()] if every else line; out = []
    for x in line.split(', '):
        m = re.match(r'(?:(\d+) groups? of )?(\d+) ([a-z]+)(?: on ([a-z0-9 ]+?))?(?: at least (\d+) tiles from the towns)?$', x)
        if not m: raise KeyError(x)
        groups, n, what, on, least = m.groups(); least = least or (re.search(r'\d+', every[1])[0] if every else 24); name = thing(what)
        out.append(block(f'create_object {name}', f'number_of_groups {groups}' if groups else '', f'number_of_objects {n}', 'set_tight_grouping' if groups else '', GAIA, f'min_distance_to_players {least}', f'terrain_to_place_on {soil(on)}' if on else '',
            f'min_distance_group_placement {8 if groups else 10}', 'max_distance_to_other_zones 2' if groups else '', say=x + (' ' + every[1] if every else '')))
    return '\n\n'.join(out)


def wild(line):
    out = []
    for x in line.split(', '):
        n, what = x.split(' ', 1); name = thing(what); beast = name in ('WOLF', 'JAGUAR'); grows = not beast and int(n) < 13
        out.append(block(f'create_object {name}', f'number_of_objects {n}', GAIA, 'set_scaling_to_map_size' if grows else '', 'min_distance_to_players 30' if beast else '', 'min_distance_group_placement 5', say=x + (', more on larger maps' if grows else '')))
    return '\n\n'.join(out)


def roads(text, ground, woods, sea):
    """All players can walk to each other; on a map of islands nothing is laid, for there the ships do it."""
    if sea: return ''
    soils = {s.soil for s in D.read(text)[0]}; wet = any(D.sea(s) for s in soils); trees = sorted({s for s in soils if D.wood(s)} | {soil(re.match(r'([a-z0-9 ]+?) of', x)[1]) for x in woods.split(', ')})
    bare_ground = {'SNOW': 'DIRT_SNOW', 'GRASS_SNOW': 'DIRT_SNOW', 'DESERT': 'DIRT', 'DIRT': 'DIRT3'}.get(ground, 'LEAVES')
    return block('create_connect_all_players_land', *[x for t in trees for x in (f'replace_terrain {t} {bare_ground}', f'terrain_cost {t} 7', f'terrain_size {t} 2 1')], *(['replace_terrain WATER SHALLOW', 'terrain_cost WATER 15', 'terrain_size WATER 2 1'] if wet else []), say='a way between all players: it cuts through woods' + (', and prefers the dry road or the ford to deep water' if wet else ''))


# ---------------------------------------------------------------- one whole map
def whole(name, looks, ground, text, h, f, g, n, r, w, wish, teams):
    """(script, plan), or None with the reason."""
    sea = D.sea(ground); drawn = draw(text)
    if not drawn: return None, 'shapes over shapes'
    widths, pieces = drawn; towns = D.towns(text, ground, name)
    if not towns: return None, 'no room for the towns'
    if sum(p.count('create_land') for p in pieces) > 48: return None, 'too many pieces'
    woods = [soil(re.match(r'([a-z0-9 ]+?) of', x)[1]) for x in f.split(', ')]; home = 'GRASS' if sea else ground
    seats = D.seats(towns, home, 6 if sea else 3, 9)
    if not teams: seats = re.sub(r'^  ', '', seats.split('\nelse\n')[1].rsplit('\nendif', 1)[0], flags=re.M)
    raised = any(s.n.get('height') for s in D.read(text)[0]); hills = heights(h, ground)
    parts = [f'/* {name}\n   Wish: {wish}\n   Read by a program, not yet tried in the game. */', D.GUARD if teams else '', constants(widths) if widths else '',
        '<PLAYER_SETUP>\n/* every player gets his own place below */\ndirect_placement',
        f'<LAND_GENERATION>\n/* {L.SOIL[ground]} everywhere */\nbase_terrain {ground}\n\n/* the towns{": two teams of at most four stand on their own sides" if teams else ""} */\n{seats}\n\n' + '\n\n'.join(pieces),
        ('<ELEVATION_GENERATION>\n' + (hills or '/* no hills besides the land that is raised above; the section must stand here for that */')) if hills or raised else '',
        '<TERRAIN_GENERATION>\n' + patches(f, True, ground) + '\n\n' + patches(g, False, ground)]
    way = roads(text, ground, f, sea); parts += ['<CONNECTION_GENERATION>\n' + way] if way else []
    tree = next((t for k, t in TREE.items() if k in woods), 'OAKTREE')
    parts.append('<OBJECTS_GENERATION>\n' + '\n\n'.join([town(4, tree), near(n), far(r), wild(w)])); parts.append(f'/* {SEAL} */')
    code = '\n\n'.join(filter(None, parts)); wrong = library.unfinished(code) + W.whole_faults(code)
    plan = dict(zip(W.PLAN, [name, 'x', looks, h, f, g, 'x', 'x', n, r, w]))
    for key, section, line in (('heights', 'ELEVATION_GENERATION', h), ('far', 'OBJECTS_GENERATION', r)):
        part = re.search(rf'<{section}>[\s\S]*?(?=\n<|\Z)', code)
        if part and not (key == 'heights' and not hills): wrong += [x for x in W.against_plan(key, part[0] if key == 'heights' else '<OBJECTS_GENERATION>\n' + far(r), plan)]
    return (code, '; '.join(wrong)) if not wrong else (None, '; '.join(wrong[:3]))


# ---------------------------------------------------------------- the words around it
ASK = ['Write me a map: {}.', 'I want a whole map, ready to play: {}.', 'map request: {}', 'Could you make this? {}. The full script please.', 'Vitruvius, build {}.', 'I have an idea for a map. {}. Can you write all of it?', 'Make a random map for Definitive Edition with {}.', 'for me and my friends: {}. do the whole thing please']
OPEN = ['Here is the whole script.', 'It is done, from the first section to the last.', 'The whole map follows.', 'Ecce! The full script.', 'Here it is, complete.', 'The plan is simple, and the script keeps to it.']
END = ['I have not seen it in the game. Generate it a few times on the size you play before you trust it.', 'A program can read this, but only the game can judge it: generate it two or three times and look at the small map.', 'Untested in the game. If a town stands badly or the gold is too near, tell me and I will change that line.', 'I cannot open the game, so the first test is yours. Look at the crossings and the towns first.']
def words(name, looks, text, teams, code, rng):
    shapes = D.read(text)[0]; fords = code.count('terrain_type SHALLOW land_position'); high = sorted({s.n['height'] for s in shapes if s.n.get('height')}, reverse=True); wet = [s for s in shapes if D.sea(s.soil)]
    out = [f'- **The land:** {looks}.']
    if high and any(s.verb == 'line' and D.sea(s.soil) for s in shapes) and len(high) > 1: out.append(f"- **The fall of the river:** the game cannot raise water, so the banks do the work: they stand {', then '.join(map(str, high))} steps high, and then the land is flat. The river only seems to descend.")
    elif high: out.append(f"- **The high ground:** it stands {' and '.join(map(str, high))} steps above the plain, with `base_elevation`.")
    out.append('- **The towns:** ' + ('each side has its own ground when there are two teams of at most four.' if teams else 'eight fixed places, clear of the drawing.'))
    if fords and wet: out.append('- **The crossings:** the pieces that say `SHALLOW` can be walked over.')
    return f'{rng.choice(OPEN)}\n\n' + '\n'.join(out) + f'\n\n```rms\n{code}\n```\n\n{rng.choice(END)}'


def layouts():
    """Ours, each with a plan: its own if one was written, else that of a sister on the same ground."""
    told = giant_plans.plans()
    for wish, rows in giant_wishes.giants():
        for name, looks, ground, text in rows:
            own = [told[name]] if name in told else [told[a] for a, _, b, _ in rows if b == ground and a in told] + [told[a] for _, more in giant_wishes.giants() for a, _, b, _ in more if b == ground and a in told]
            yield name, looks, ground, text, own, name in giant_plans.TEAMS


def cut_short(code, rng):
    """The same script as it looks when it was never finished, and where it stops."""
    at = [m.start() for m in re.finditer(r'^create_object \w+ \{\n(?:  .*\n){1,2}', code, re.M)]; ends = [m.end() for m in re.finditer(r'^create_object \w+ \{\n(?:  .*\n){1,2}', code, re.M)]
    k = rng.randrange(2, max(3, len(at) - 2)); return code[:ends[k]].rstrip(), re.match(r'create_object \w+', code[at[k]:])[0]


def build():
    rng = random.Random(1215); rows, why = [], collections.Counter()
    for wish, name, looks, ground, text, h, f, g, n, r, w in whole_plans.maps():
        bad = D.faults(text, ground, name); teams = 'team' in wish + looks; code, wrong = whole(name, looks, ground, text, h, f, g, n, r, w, wish, teams)
        if not code or bad: print('NOT YET', name, bad, wrong); continue
        rows.append((name, 'whole', L.talk(wish, words(name, looks, text, teams, code, rng))))
    for name, looks, ground, text, plans, teams in layouts():
        for plan in plans:
            wish = ASK[len(rows) % len(ASK)].format(looks)
            try: code, wrong = whole(name, looks, ground, text, *plan, looks, teams)
            except KeyError as e: code, wrong = None, f'no name for {e}'
            if code: rows.append((name, 'whole', L.talk(wish, words(name, looks, text, teams, code, rng)))); break
        else: why[wrong] += 1
    short = []
    for name, _, t in rng.sample(rows, 24):
        code = library.FENCE.search(t['contents'][-1]['parts'][0]['text'])[2].strip(); bad, where = cut_short(code, rng)
        q = rng.choice(['Is this map finished?', 'You gave me this. Is that all of it??', 'the script stops here. can you give me the whole thing?', 'Something is missing at the end, I think. Please complete it.'])
        short.append((name, 'finished', L.talk(f'{q}\n```rms\n{bad}\n```', f'No, it is not finished. It stops inside `{where}`: that block is never closed, what should follow it is missing, and it does not bear the signature. Half a map is no map, so here is all of it.\n\n```rms\n{code}\n```\n\n{rng.choice(END)}')))
    for name, _, t in rng.sample(rows, 12):
        code = library.FENCE.search(t['contents'][-1]['parts'][0]['text'])[2].strip(); have = [s.strip('<>') for s in re.findall(r'<\w+>', W.bare(code))]
        short.append((name, 'finished', L.talk(f"{rng.choice(['Is this one complete?', 'did you finish this one?', 'Check that nothing is missing here, please.'])}\n```rms\n{code}\n```", f"Yes, it is whole: {len(have)} sections, {len(re.findall('create_object', W.bare(code)))} `create_object` blocks, every block closed, and the signature as the last line. {rng.choice(END)}")))
    rows += short; rng.shuffle(rows)
    (ROOT / 'training/whole_v1.jsonl').write_text(''.join(json.dumps(t, ensure_ascii=False) + '\n' for *_, t in rows), encoding='utf-8')
    with open(ROOT / 'training/whole_v1_sources.csv', 'w', newline='', encoding='utf-8') as f: csv.writer(f, lineterminator='\n').writerows([('line', 'kind', 'map')] + [(i, kind, name) for i, (name, kind, _) in enumerate(rows, 1)])
    sizes = sorted(len(t['contents'][-1]['parts'][0]['text']) for _, k, t in rows if k == 'whole'); print(len(rows), collections.Counter(k for _, k, _ in rows), 'characters', sizes[0], sizes[len(sizes) // 2], sizes[-1]); print('left out:', dict(why))


if __name__ == '__main__': build()
