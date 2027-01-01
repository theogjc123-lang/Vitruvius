"""Lessons for the map doctor: mend a broken script, tell players what a script lays down, count it, and give it another look.

    python3 scripts/doctor_lessons.py        # doctor_v1, part_v3, giant_v2
Every script is made of commands cut from a real map (plan_lessons.py), from maps that no earlier lesson of the workshop used and that
are not in the exam. What an answer says about a script is read from the script by this program. The reasons come from Zetnus's guide."""
import csv, json, random, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import giant_lessons as L, giant_plans, giant_wishes, library, plan_lessons as P, plan_wishes, workshop as W

talk, squeeze = L.talk, P.squeeze
GROUNDS = {r['name'] for r in library.rows('knowledge/rms/terrains_in_use.csv')}
EXAM = [{squeeze(b[1]) for b in W.BLOCK.finditer(t['model_answer'])} for t in L.EXAM]
fence = lambda code: f'```rms\n{code}\n```'
EACH, GAIA = 'set_place_for_every_player', 'set_gaia_object_only'


def read(task):
    name, text = task
    try: return name, P.parts(text, random.Random('doctor' + name))
    except IndexError: return name, {}


def maps(unused=True):
    """{map: parts}. Maps under the name of an exam map stay out, and so do those with its words."""
    used = set()
    for f in ('part_v1', 'plan_v1', 'mending_v3', 'maps_v1'):
        used |= {r['map'] for r in csv.DictReader(open(ROOT / f'training/{f}_sources.csv', encoding='utf-8'))}
    here = [(n, t) for n, t in P.distinct_maps() if (n not in used) == unused and L.plain(Path(n).stem) not in L.EXAM_NAMES and n not in {t['map'] for t in L.EXAM}]
    with ProcessPoolExecutor(4) as pool: got = list(pool.map(read, here, chunksize=8))
    got = [(n, {k: v for k, v in p.items() if not like_exam(v[0])}) for n, p in got if p and not L.in_exam(Path(n).stem, p)]      # a part that stands in the exam stays out, the rest of the map may teach
    return {n: p for n, p in got if len(p) > 1}


def like_exam(code):
    blocks = {squeeze(b[1]) for b in W.BLOCK.finditer(code)}
    return any(len(blocks & e) * 2 > min(len(blocks), len(e)) for e in EXAM if e and blocks)


def script(p, keys):
    """These parts as one script, without our remarks, each section once."""
    out, last = [], ''
    for j in W.JOBS:
        if j[0] not in keys or j[0] not in p: continue
        body = re.sub(r'^<\w+>\n', '', re.sub(r'/\*.*?\*/\n?', '', p[j[0]][0])).replace('\n\n', '\n'); body = body.replace('\n}\n', '\n}\n\n') if j[0] == 'lands' else body
        out.append((f'\n<{j[1]}>\n' if j[1] != last else '') + body.strip()); last = j[1]
    return '\n'.join(out).strip()


def sound(code): return not library.faults(fence(code))


# ---------------------------------------------------------------- 1. broken scripts
BYE = ['I have read it, not played it: generate it once and look.', 'Only the game can confirm it, so generate the map two or three times.', 'The checker is content with it now. Let the game have the last word.', 'Try it in the game before you trust it; I can only read.', 'Fiat lux. Generate it and see.']
def block_of(code, at):
    """The block around a place in the script: (first character, last character)."""
    for m in re.finditer(r'^create_\w+[^\n{]*\{[^{}]*\}', code, re.M):
        if m.start() <= at < m.end(): return m.span()


def breaks(code, rng):
    """[(kind, broken script, what the person sees, what is wrong, the piece as it should be)]"""
    out, blocks = [], list(re.finditer(r'^(create_\w+)([^\n{]*)\{\n([^{}]*)\}', code, re.M))
    line = lambda text, at: text.count('\n', 0, at) + 1
    def put(kind, a, b, new, seen, wrong, good): out.append((kind, code[:a] + new + code[b:], seen, wrong, good))
    if len(blocks) > 2:
        m = rng.choice(blocks[:-1]); put('brace', m.end() - 2, m.end(), '', ['Half of my map is missing since I edited this.', 'Everything after one point is ignored. Where is the mistake?', 'It loads, but it looks nothing like what I wrote.'],
            f'The block `{(m[1] + m[2]).strip()}`, which opens on line {line(code, m.start())}, is never closed: its `}}` is missing. From there on the script no longer says what you meant.', m[0])
    m = rng.choice(blocks); words = [w for w in re.finditer(r'^ *([a-z_]{9,})', m[3], re.M)]
    if words:
        w = rng.choice(words); name = w[1]; k = rng.randrange(3, len(name) - 2); bad = rng.choice([name[:k] + name[k + 1:], name[:k] + name[k] + name[k:], name[:k] + name[k + 1] + name[k] + name[k + 2:]])
        if bad != name:
            a = m.start(3) + w.start(1); put('word', a, a + len(name), bad, ['One line here does nothing at all. Which?', 'The game gives no error, but something is not obeyed.', 'why does this not work'],
                f'On line {line(code, a)} stands `{bad}`, which is no command. The name is `{name}`. The game gives no warning: it passes over words that it does not know, and the setting is lost.', m[0])
    names = [(m, w) for m in blocks for w in re.finditer(r'\b[A-Z][A-Z0-9_]{4,}\b', m[0]) if w[0] in GROUNDS]
    if names:
        m, w = rng.choice(names); name = w[0]; k = rng.randrange(2, len(name) - 1); bad = name[:k] + name[k + 1:]; a = m.start() + w.start()
        if bad.lower() not in P.KNOWN: put('name', a, a + len(name), bad, ['The ground is not what I asked for.', 'I get the wrong terrain in one place.', 'Some terrain is missing. I checked three times.'],
            f'On line {line(code, a)} the ground is called `{bad}`. There is no such terrain; the name is `{name}`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.', m[0])
    put_in = [('create_terrain', 'number_of_objects 5', '`create_object`'), ('create_object', 'land_percent 10', '`create_land`, `create_player_lands` or `create_terrain`'), ('create_elevation', 'number_of_groups 4', '`create_object`'), ('create_player_lands', 'number_of_clumps 4', '`create_terrain` or `create_elevation`')]
    for head, extra, home in rng.sample(put_in, 4):
        mine = [m for m in blocks if m[1] == head]
        if mine:
            m = rng.choice(mine); a = m.start(3); put('place', a, a, f'  {extra}\n', ['I added one line and it changes nothing.', 'Is every line here in its right place?', 'I think I mixed something up when I copied pieces together.'],
                f'Line {line(code, a)}, `{extra}`, stands inside `{head}`, where it has no meaning. That word belongs inside {home}. I took it out.', m[0]); break
    m = rng.choice(blocks); note = rng.choice(['tournament version', 'changed this on Sunday', 'do not touch', 'looks better so']); a = m.start()
    put('remark', a, a, f'/* {note}\n', ['My map is suddenly empty after one point.', 'I only added a comment, and now the rest is gone!', 'Nothing below my note happens any more.'],
        f'The remark that begins on line {line(code, a)} is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.', f'/* {note} */\n' + m[0])
    m = rng.choice(blocks); size = rng.choice(['TINY_MAP', 'HUGE_MAP', 'LARGE_MAP', 'GIGANTIC_MAP'])
    put('endif', m.start(), m.end(), f'if {size}\n{m[0]}', ['It works on one map size and is broken on the others.', 'On some sizes half of it is gone.', 'This only works when I pick one size. Why?'],
        f'Line {line(code, m.start())} opens `if {size}`, and no `endif` closes it. On every other size the game skips all that follows.', f'if {size}\n{m[0]}\nendif')
    mine = [m for m in blocks if m[1] == 'create_object']; alone = [m for m in mine if sum(x[2] == m[2] for x in mine) == 1]      # `there is none` must be true
    far = [m for m in alone if re.search(r'min_distance_to_players \d+', m[3]) and re.search(r'max_distance_to_players \d+', m[3]) and EACH in m[3]]
    far = [m for m in far if int(P.value(m[3].split('\n')[:-1], 'min_distance_to_players')) < int(P.value(m[3].split('\n')[:-1], 'max_distance_to_players'))]
    if far:
        m = rng.choice(far); n, x = (re.search(rf'{k}_distance_to_players (\d+)', m[3])[1] for k in ('min', 'max')); thing = m[2].strip()
        bad = re.sub(r'min_distance_to_players \d+', f'min_distance_to_players {x}', re.sub(r'max_distance_to_players \d+', f'max_distance_to_players {n}', m[0]))
        put('distance', m.start(), m.end(), bad, [f'I see no {P.called(thing)} on my map, and nobody tells me why.', f'My {P.called(thing)} never appears. The script looks right to me.', f'Where is my {P.called(thing)}?'],
            f'Look at `create_object {thing}`: `min_distance_to_players {x}` is larger than `max_distance_to_players {n}`. No tile lies both beyond {x} and within {n}, so nothing is placed. The two numbers have changed places.', m[0])
    own = [m for m in alone if m[2].strip() in ('GOLD', 'STONE', 'FORAGE', 'DEER', 'BOAR') and GAIA in m[3] and EACH in m[3]]
    if own:
        m = rng.choice(own); thing = m[2].strip(); g = re.search(rf' *{GAIA}\n', m[0])
        put('gaia', m.start(), m.end(), m[0][:g.start()] + m[0][g.end():], [f'The players get no {P.called(thing)} near home. Why not?', f'{P.called(thing).capitalize()} for each player does not work.', f'I ask for {P.called(thing)} for every player, and I get nothing.'],
            f'In `create_object {thing}` the line `{GAIA}` is missing. No player can own {P.called(thing)}, so `{EACH}` alone is not enough: the two lines go together.', m[0])
    own = [m for m in alone if m[2].strip() in ('GOLD', 'STONE') and re.search(r'terrain_to_place_on [A-Z]\w+', m[3])]
    if own:
        m = rng.choice(own); thing = m[2].strip(); soil = re.search(r'terrain_to_place_on (\w+)', m[0])[1]
        put('road', m.start(), m.end(), m[0].replace(f'terrain_to_place_on {soil}', 'terrain_to_place_on ROAD'), [f'I want the {P.called(thing)} on the road, but there is none.', f'No {P.called(thing)} at all since I changed the ground it lies on.'],
            f'`create_object {thing}` asks for `terrain_to_place_on ROAD`, and resources cannot stand on a road. So the game finds no place and lays nothing. I put it on `{soil}`. If you want it beside a road, lay the road through that ground.', m[0])
    own = [m for m in blocks if m[1] == 'create_player_lands' and 'land_id' not in m[3]]
    if own and mine and any(EACH in m[3] for m in mine):
        m = own[0]; a = m.end() - 1; put('id', a, a, '  land_id 1\n', ['Nobody has a Town Center any more! I only gave the lands a number.', 'Since my last change the players start with nothing.', 'no towns, no villagers, no gold at home. help'],
            f'The line `land_id 1` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player for `{EACH}`, and every object placed in that way is lost. Use `land_id` only in `create_land`.', m[0])
    if mine:
        m = rng.choice([m for m in mine if re.search(r'number_of_objects \d+', m[3])] or [None])
        if m:
            n = int(re.search(r'number_of_objects (\d+)', m[3])[1]); a, b = max(1, n - 1), n + 2
            put('random', m.start(), m.end(), re.sub(r'number_of_objects \d+', f'number_of_objects rnd({a}, {b})', m[0], count=1), [f'I want between {a} and {b} of these, by lot, and I get something odd.', 'My random number is not random.'],
                f'In `create_object {m[2].strip()}` there is a space inside `rnd({a}, {b})`. The game splits words at every space, so it must be written in one piece: `rnd({a},{b})`.', re.sub(r'number_of_objects \d+', f'number_of_objects rnd({a},{b})', m[0], count=1))
    return out


SILENT = ('distance', 'gaia', 'road', 'id', 'random')       # faults in the sense, which the checker may not see
def mend_talk(kind, bad, seen, wrong, good, rng):
    ask = f"{rng.choice(seen)}\n\n{fence(bad)}"
    return talk(ask, f"{wrong}\n\n{rng.choice(['Put this in its place:', 'So it should stand:', 'This piece mended, and the rest can stay as it is:', 'The mended piece:'])}\n\n{fence(good)}\n\n{rng.choice(BYE)}")


# ---------------------------------------------------------------- 2. what a script lays down, told to players
def briefing(p, rng):
    line = lambda k: p[k][1] if k in p else ''
    told = lambda key: P.write(key, [(re.match(r'[^\n{]+', b)[0].strip(), [x.strip() for x in b.split('{\n', 1)[1].split('\n')[:-1] if x.strip()] if '{' in b else []) for b in re.split(r'\n\n', re.sub(r'^<\w+>\n', '', re.sub(r'/\*.*?\*/\n', '', p[key][0])))], random.Random(3), True)[1]
    rows = [('The land', line('lands') and told('lands')), ('Hills', 'heights' in p and told('heights')), ('Woods', 'forests' in p and told('forests')), ('Ways between the lands', 'roads' in p and told('roads')), ('In the town', 'town' in p and told('town')),
            ('Near home', 'near' in p and told('near')), ('Out in the field', 'far' in p and told('far')), ('Beasts and the rest', 'wild' in p and told('wild'))]
    return [(a, re.sub(r'\banother an? ', 'another ', re.sub(r'\bmarlin [12]\b', 'marlin', b))) for a, b in rows if b]


OPEN = ['Here is what the script lays down.', 'I have read it from top to bottom. This is what your players will meet.', 'A short briefing, taken from the script alone.', 'So stands the land, as the script orders it.']
def advice(p):
    """Only what follows from the numbers."""
    out, near, far = [], blocks(p, 'near'), blocks(p, 'far')
    gold = [b for n, b in near if n == 'GOLD']
    if gold and any(n == 'GOLD' for n, _ in far): out.append('There is gold beyond the home mines, so whoever holds the open ground may outlast the other.')
    elif gold and far: out.append('This script lays no second gold in the field, so guard the home mine well.')
    if any(n == 'RELIC' for n, _ in far): out.append('The relics lie outside the towns: a monastery in good time may pay.')
    away = [v for n, b in near for v in [P.value(b, 'max_distance_to_players')] if isinstance(v, int) and n in ('GOLD', 'STONE')]
    if away: out.append(f"The home mines lie within {max(away)} tiles of the Town Center{'' if all(P.value(b, 'set_circular_placement') for n, b in near if n in ('GOLD', 'STONE')) else ', counted as a square, so a mine at a corner is farther than it sounds'}.")
    return out


def blocks(p, key): return [(m[2].strip(), [x.strip() for x in m[3].split('\n') if x.strip()]) for m in re.finditer(r'^(create_object)([^\n{]*)\{\n([^{}]*)\}', p[key][0], re.M)] if key in p else []


def brief_talk(p, keys, rng):
    told = [(a, b) for a, b in briefing({k: v for k, v in p.items() if k in keys}, rng)]
    ask = rng.choice(['We play this on Saturday. Can you tell the players in plain words what to expect?', 'What does this map give each player? No code please.', 'I am casting a game on this map. Give me the facts.', 'Explain this script to me like I have never seen one.', 'what is on this map??', 'Write a short briefing for the players from this script.', 'My friend sent me this. What kind of map is it?'])
    tail = rng.choice(['What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.', 'The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.', 'How it plays, I cannot read here. Generate it a few times and walk round it.'])
    return talk(f'{ask}\n\n{fence(script(p, keys))}', rng.choice(OPEN) + '\n\n' + '\n'.join(f'- **{a}:** {b}' for a, b in told) + ('\n\n' + ' '.join(advice({k: v for k, v in p.items() if k in keys})) if advice({k: v for k, v in p.items() if k in keys}) else '') + '\n\n' + tail)


# ---------------------------------------------------------------- 3. counting
def count_talk(p, rng):
    every = [(n, b, k) for k in ('near', 'far', 'wild', 'town') for n, b in blocks(p, k)]
    plain = [(n, b) for n, b, k in every if not any(P.value(b, x) for x in ('set_scaling_to_map_size', 'set_scaling_to_player_number', 'group_variance')) and not isinstance(P.value(b, 'number_of_objects', 1), str) and not isinstance(P.value(b, 'place_on_specific_land_id'), int) and n in ('GOLD', 'STONE', 'FORAGE', 'DEER', 'BOAR', 'SHEEP', 'RELIC', 'WOLF')]
    names = [n for n in dict.fromkeys(n for n, _ in plain) if sum(x == n for x, _, _ in every) == sum(x == n for x, _ in plain)]
    if not names: return None
    twice = [n for n in names if sum(x == n for x, _ in plain) > 1]; thing = rng.choice(twice or names); players = rng.choice([2, 4, 6, 8]); steps, total = [], 0
    for n, b in plain:
        if n != thing: continue
        size, groups = P.total(b); each = EACH in b; mine = size * groups * (players if each else 1); total += mine
        steps.append(f"- {size}" + (f' in each of {groups} groups' if groups > 1 else '') + (f', for each of {players} players' if each else ', once for the whole map') + f": {' × '.join(map(str, [size] + ([groups] if groups > 1 else []) + ([players] if each else [])))} = {mine}" if groups > 1 or each else f'- {size}, once for the whole map')
    keys = [k for k in ('town', 'near', 'far', 'wild') if any(n == thing for n, _ in blocks(p, k))]; what = {'gold': 'gold mines', 'stone': 'stone mines', 'berries': 'berry bushes'}.get(P.called(thing), P.called(thing))
    ask = rng.choice([f'How many {what} are on this map with {players} players?', f'{players} players. How many {what} in all?', f'Count the {what} for me, we are {players}.'])
    answer = f'**{total} {P.many(total, thing).split(" ", 1)[1]}** with {players} players, if the game finds room for all of them.' if total == 1 else f'**{total} {what}** with {players} players, if the game finds room for all of them.'
    return thing, talk(f'{ask}\n\n{fence(script(p, keys))}', answer + '\n\n' + '\n'.join(steps) + (f'\n\nTogether: {total}.' if len(steps) > 1 else '')) if total else None


# ---------------------------------------------------------------- 4. another look, the same map
LOOKS = {      # theme: (how people ask, grounds in order, forest, tree, light, a word)
 'winter': (['Turn this into a winter map, but do not touch the resources.', 'same map but snow everywhere pls', 'I love how this plays. Can it be the far north?'], ['SNOW', 'GRASS_SNOW', 'DIRT_SNOW'], 'SNOW_FOREST', 'SNOWPINETREE', 'CC_WINTER', 'Hiems venit: winter has come.'),
 'desert': (['Make it a desert map. Same distances, same gold.', 'Can this be in the desert instead?', 'I want sand and palms, and the same game.'], ['DESERT', 'DIRT3', 'DIRT'], 'PALM_DESERT', 'PALMTREE', 'CC_DESERT', 'Sand and palms, and the same game beneath them.'),
 'autumn': (['Give this an autumn look, please.', 'Red leaves and brown ground, but play it exactly as before.'], ['LEAVES', 'GRASS3', 'DIRT'], 'DLC_FORESTAUTUMN', 'DLC_AUTUMNTREE', 'CC_AUTUMN', 'The leaves have turned.'),
 'jungle': (['Put this map in the jungle. Nothing else may change.', 'Jungle version of this?', 'same thing but tropical'], ['DLC_JUNGLEGRASS', 'GRASS2', 'DLC_JUNGLELEAVES'], 'JUNGLE', 'JUNGLETREE', 'CC_JUNGLE', 'The jungle has closed over it.'),
 'savannah': (['An African savannah look for this one, with the same numbers.', 'Can you reskin this to savannah?'], ['DLC_SAVANNAH', 'DLC_DRYGRASS', 'DIRT3'], 'DLC_ACACIAFOREST', 'DLC_ACACIATREE', 'CC_SAVANNAH', 'Dry grass and acacias, and the same bones.')}
TREES = {'OAKTREE', 'PINETREE', 'PALMTREE', 'JUNGLETREE', 'SNOWPINETREE', 'DLC_AUTUMNTREE', 'DLC_ACACIATREE', 'FOREST_TREE', 'BAMBOO_TREE'}
LAND = {'GRASS', 'GRASS2', 'GRASS3', 'DIRT', 'DIRT2', 'DIRT3', 'DESERT', 'SNOW', 'GRASS_SNOW', 'DIRT_SNOW', 'LEAVES', 'DLC_JUNGLEGRASS', 'DLC_JUNGLELEAVES', 'DLC_SAVANNAH', 'DLC_DRYGRASS'}
WOODS = re.compile('FOREST|JUNGLE$|BAMBOO|^PALM')
KEEP = {'WATER', 'MED_WATER', 'DEEP_WATER', 'SHALLOW', 'BEACH', 'ROAD', 'ROAD2', 'ICE'}


def reskin_talk(p, theme, rng):
    asks, soils, wood, tree, light, word = LOOKS[theme]; keys = [k for k in ('lands', 'heights', 'forests', 'ground', 'roads', 'far') if k in p] + (['wild'] if 'wild' in p and TREES & {n for n, _ in blocks(p, 'wild')} else [])
    code = script(p, keys); used = list(dict.fromkeys(x for x in re.findall(r'\b[A-Z][A-Z0-9_]+\b', re.sub(r'<\w+>', '', code)) if x in GROUNDS)); rest = {n for k in ('far', 'wild') for n, _ in blocks(p, k)} if 'wild' in keys else {n for n, _ in blocks(p, 'far')}
    laid = set(re.findall(r'(?:base_terrain|terrain_type|create_terrain) +(\w+)', p['lands'][0] if 'lands' in p else '')) | set(re.findall(r'create_terrain +(\w+)', code)) | set(re.findall(r'replace_terrain +\w+ +(\w+)', code))
    if set(used) - laid: return None                  # the piece must lay the ground that it speaks of
    land, woods = [x for x in used if x in LAND], [x for x in used if WOODS.search(x)]
    if set(used) - set(land) - set(woods) - KEEP or not land or len(land) > len(soils) or not woods: return None
    if set(re.findall(r'\b[A-Z][A-Z0-9_]+\b', re.sub(r'<\w+>', '', code))) - set(used) - rest: return None
    swap = dict(zip(land, soils)) | {x: wood for x in woods} | {x: tree for x in TREES if re.search(rf'\b{x}\b', code)}
    swap = {a: b for a, b in swap.items() if a != b}
    if len(swap) < 2 or len(woods) > 1 and re.search(r'(?:base_terrain|replace_terrain|terrain_cost|terrain_size) (?:' + '|'.join(woods) + r')\b', code): return None
    new = re.sub(r'\b[A-Z][A-Z0-9_]+\b', lambda m: swap.get(m[0], m[0]), code)
    bones = lambda t: re.sub(r'\b[A-Z][A-Z0-9_]+\b', 'X', t); assert bones(new) == bones(code)
    new = new.replace('<TERRAIN_GENERATION>', f'<TERRAIN_GENERATION>\ncolor_correction {light}', 1)
    if not sound(code) or not sound(new): return None
    same = [f'`{k}`' for k in sorted(KEEP & set(used))]
    return talk(f'{rng.choice(asks)}\n\n{fence(code)}', f"{word} Only names have changed; every number stands as it stood.\n\n{fence(new)}\n\nWhat I changed:\n" + '\n'.join(f'- `{a}` to `{b}`' for a, b in swap.items())
                + f"\n- the light, with `color_correction {light}` (Definitive Edition only)\n\n" + (f"I left {' and '.join(same) if len(same) < 3 else ', '.join(same[:-1]) + ' and ' + same[-1]} alone. " if same else '') + rng.choice(['I also left the animals, for another beast may carry another amount of food. ', '']) + 'Generate it once and see whether the new colours please you.')


# ---------------------------------------------------------------- all of it
def size(t): return sum(len(c['parts'][0]['text']) for c in t['contents'])


def doctor(mine, every, rng):
    out, seen, kinds = [], set(), {}
    names = list(mine)
    for turn in range(3):
        rng.shuffle(names)
        for name in names:
            p = mine[name]; have = [k for k in p if k not in ('players',)]
            if len(have) < 3: continue
            keys = [j[0] for j in W.JOBS if j[0] in rng.sample(have, min(len(have), rng.choice([2, 3, 3, 4])))]; code = script(p, keys)
            if len(code) > 4200 or code.count('create_') < 3 or code in seen or not sound(code): continue
            options = breaks(code, rng); options.sort(key=lambda o: (kinds.get(o[0], 0), rng.random()))
            for kind, bad, said, wrong, good in options:
                found = library.faults(fence(bad), asked=True)
                if kinds.get(kind, 0) >= 18 or not found and kind not in SILENT: continue
                if f'line {0}' in wrong: continue
                seen.add(code); kinds[kind] = kinds.get(kind, 0) + 1; out.append((name, 'mend: ' + kind, mend_talk(kind, bad, said, wrong, good, rng))); break
    rng.shuffle(names); briefs = counts = 0; per = {}
    for name in names:
        p = mine[name]; keys = [k for k in ('lands', 'heights', 'forests', 'roads', 'town', 'near', 'far', 'wild') if k in p]; code = script(p, keys)
        shape = re.sub(r'\d+', '', ''.join(p[k][1] for k in keys))
        if len(keys) >= 5 and 'near' in keys and len(code) < 9000 and sound(code) and shape not in seen and briefs < 80: seen.add(shape); briefs += 1; out.append((name, 'briefing', brief_talk(p, keys, rng)))
        got = count_talk(p, rng)
        if got and got[1] and per.get(got[0], 0) < 14 and counts < 70:
            text = got[1]['contents'][0]['parts'][0]['text'].split('```rms')[1]
            if text in seen: continue
            seen.add(text); per[got[0]] = per.get(got[0], 0) + 1; counts += 1; out.append((name, 'count', got[1]))
    themes = {}; names = list(every); rng.shuffle(names)
    for name in names:
        for theme in sorted(LOOKS, key=lambda t: (themes.get(t, 0), rng.random())):
            if themes.get(theme, 0) >= 20: continue
            t = reskin_talk(every[name], theme, rng)
            if not t: continue
            key = re.sub(r'\b[A-Z][A-Z0-9_]+\b|\d+', '', t['contents'][0]['parts'][0]['text'].split('```rms')[1])
            if key in seen or size(t) > 24000: break
            seen.add(key); themes[theme] = themes.get(theme, 0) + 1; out.append((name, 'look: ' + theme, t)); break
    return out


TAKE = {'lands': 50, 'heights': 18, 'forests': 30, 'ground': 40, 'roads': 20, 'far': 50, 'near': 30, 'wild': 40}
def parts(mine, rng):
    """More parts of real maps, none with the shape or the blocks of an earlier lesson."""
    had, lines = set(), set()
    for f in ('part_v1', 'mending_v3', 'part_v2'):
        for l in (ROOT / f'training/{f}.jsonl').read_text(encoding='utf-8').splitlines():
            a = json.loads(l)['contents'][-1]['parts'][0]['text']; had |= {squeeze(b[1]) for b in W.BLOCK.finditer(a)}; lines |= {re.sub(r'\d+', '', x) for x in re.findall(r'/\* (.*?) \*/', a)}
    out, per, seen = [], {}, set()
    names = list(mine); rng.shuffle(names)
    for n, job in enumerate(W.JOBS, 1):
        key, got = job[0], 0
        for name in names:
            p = mine[name]
            if got == TAKE.get(key, 0): break
            if key not in p or per.get(name, 0) == 4: continue
            code, line, before = p[key]; here = {squeeze(b[1]) for b in W.BLOCK.finditer(code)}; shape = (key, re.sub(r'\d+|every|each|another', '', line) if key != 'near' else line); plan = P.plan_of(p, 'As the wish says')
            if not here or shape in seen or len(here & had) * 2 > len(here) or len(code) > 3500 or W.part_faults(job, code, before, plan): continue
            seen.add(shape); had |= here; per[name] = per.get(name, 0) + 1; got += 1; wish = P.plain_wish(p, rng)
            out.append((name, key, talk(*(re.sub(r'\banother an? ', 'another ', x) for x in (P.question(n, job, wish, plan, before, code), fence(code))))))
    return out


def plans(rng):
    """One of our own layouts becomes a whole plan, and then the person changes his mind."""
    told, out = giant_plans.plans(), []
    for wish, rows in giant_wishes.giants():
        for name, looks, ground, _ in rows:
            if name not in told: continue
            h, f, g, near, far, wild = told[name]; sea = ground == 'WATER'
            plan = dict(zip(W.PLAN, [name, 'grouped by team' if name in giant_plans.TEAMS else 'in a circle', f"{L.SOIL[ground]} everywhere, one {'grass' if sea or ground != 'GRASS' else 'grass'} land for each player, and {looks}", h, f, g,
                'ships between the lands' if sea else 'all players can reach each other on foot', 'one Town Center, villagers, a scout and 4 sheep', near, far, wild])); ask = []
            here = f'{wish}\nThis layout is {name}: {looks}'
            W.make_plan(lambda m: ask.append(m[-1]['content']) or '', here); out.append((name, 'plan', talk(ask[0], W.show_plan(plan))))
            for want, line, old, new in rng.sample(plan_wishes.CHANGES, len(plan_wishes.CHANGES)):
                m = re.search(old, plan[line])
                if not m or line == 'Players': continue
                k = int(m[1]) if m.groups() else 0
                if k and ('half' in new and (k < 4 or k % 2) or 'fewer' in new and k < 6 or 'more' in new and not 3 < k <= 20 or 'double' in new and k > 40): continue
                put = {'n': k, 'double': 2 * k, 'half': k // 2, 'more': k + k // 2, 'fewer': k - k // 3}; ask = []
                W.make_plan(lambda m: ask.append(m[-1]['content']) or '', here, want.format(**put), plan)
                out.append((name, 'change', talk(ask[0], W.show_plan({**plan, line: re.sub(old, new.format(**put), plan[line], count=1)})))); break
    return out


def build():
    rng = random.Random(41); fresh = maps(); print(len(fresh), 'maps that no earlier lesson used')
    every = {**fresh, **maps(False)}      # a new look may be given to any map, for no earlier lesson did so
    files = {'giant_v2': plans(rng), 'part_v3': parts(fresh, rng), 'doctor_v1': doctor(fresh, every, rng)}
    for file, rows in files.items():
        rng.shuffle(rows)
        (ROOT / f'training/{file}.jsonl').write_text(''.join(json.dumps(t, ensure_ascii=False) + '\n' for *_, t in rows), encoding='utf-8')
        with open(ROOT / f'training/{file}_sources.csv', 'w', newline='', encoding='utf-8') as f: csv.writer(f, lineterminator='\n').writerows([('line', 'kind', 'map')] + [(i, kind, name) for i, (name, kind, _) in enumerate(rows, 1)])
        kinds = {}
        for _, kind, _ in rows: kinds[kind] = kinds.get(kind, 0) + 1
        print(file, len(rows), kinds)


if __name__ == '__main__': build()
