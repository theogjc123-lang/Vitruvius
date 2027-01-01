"""The workshop: Vitruvius builds a long map in parts. First a plan, then one part after another, each read by the checker, then the whole.

    import workshop
    plan = workshop.make_plan(ask, 'A map of islands with a rich middle')
    made = workshop.build(ask, 'A map of islands with a rich middle', plan, Path('my_map'))
`ask` takes a list of messages and returns his answer. Nothing here knows whether the map is fun: only the game shows that.
"""
import collections, functools, json, re
from pathlib import Path
import library
from library import FENCE, ROOT, Shelf, check_rms, rows

# key, section, words of the plan, what he is asked to write, what must stand in it, which real blocks may serve as examples
EACH = 'set_place_for_every_player'
JOBS = [
 ('players', 'PLAYER_SETUP', 'Players', 'how the players are placed: `random_placement` for a circle, or `grouped_by_team`. One or two lines, no more', [r'\b(?:random_placement|grouped_by_team|direct_placement)\b'], ''),
 ('lands', 'LAND_GENERATION', 'Lands', 'first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards', [r'\bbase_terrain\b', r'\bcreate_player_lands\b'], ''),
 ('heights', 'ELEVATION_GENERATION', 'Heights', 'the hills, with `create_elevation`', [r'\bcreate_elevation\b'], ''),
 ('forests', 'TERRAIN_GENERATION', 'Forests', 'the forests, with two or three `create_terrain` of forest: great woods first, then small groves', [r'\bcreate_terrain\s+\w*(?:FOREST|JUNGLE|BAMBOO|MANGROVE|WOODS|PALM|PINE|OAK)\w*'], 'FOREST'),
 ('ground', 'TERRAIN_GENERATION', 'Ground', 'the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests', [r'\bcreate_terrain\b'], 'DIRT|GRASS|DESERT|SNOW|SHALLOW|WATER|ROAD'),
 ('roads', 'CONNECTION_GENERATION', 'Roads and fords', 'one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way', [r'\bcreate_connect_\w+'], ''),
 ('town', 'OBJECTS_GENERATION', 'Town', 'what every player begins with: TOWN_CENTER, VILLAGER, SCOUT, then SHEEP near the town', [r'create_object\s+TOWN_CENTER\b', r'create_object\s+VILLAGER\b', r'create_object\s+SCOUT\b', r'create_object\s+SHEEP\b'], 'TOWN_CENTER|VILLAGER|SCOUT|SHEEP'),
 ('near', 'OBJECTS_GENERATION', 'Near resources', 'what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`', [r'create_object\s+GOLD\b', r'create_object\s+STONE\b', r'create_object\s+FORAGE\b'], 'GOLD|STONE|FORAGE|BOAR|DEER'),
 ('far', 'OBJECTS_GENERATION', 'Far resources', 'what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC', [r'create_object\s+RELIC\b'], 'GOLD|STONE|RELIC'),
 ('wild', 'OBJECTS_GENERATION', 'Wild things', 'beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks', [r'create_object\b'], 'WOLF|HAWK|FISH|PLANT|ROCK|TREE'),
]
FORESTS = re.compile(JOBS[3][4][0])
PLAN = ['Theme'] + [j[2] for j in JOBS]
def _plan(*lines): return dict(zip(['Theme'] + [j[2] for j in JOBS], lines))


# Plans to show the form. He leans on what he is shown, so he gets the one nearest to the wish.
SAMPLES = {
 'snow ice frozen cold winter north valley pine mountain': _plan('A frozen valley where wood is plentiful and gold is not', 'in a circle, each team on its own side', 'snow everywhere; one land of 40 percent for each player; a frozen lake as land 11 in the middle', 'ten steep hills of up to 5 steps, away from the towns',
    'a great pine wood of 12 percent in 8 clumps, then 20 small snowy groves', 'patches of dirt and grass where the snow has melted, and small ice ponds', 'a road from every town to the others, through forest where it must', 'one Town Center, villagers, a scout and 4 sheep', '6 berries, 7 gold, 5 stone, 2 boars and 3 deer', 'two more gold mines of 4 for each player, one stone mine, and 5 relics on the hills', 'packs of wolves in the woods, hawks, and rocks on the snow'),
 'island islands sea water ship ships navy coast archipelago ocean two great': _plan('Green islands in a warm sea, with a rich one in the middle', 'grouped by team, so that allies are neighbours', 'water everywhere; one grass island of 45 percent for each player or team; a small island of 4 percent as land 11 in the middle', 'four low hills on the islands, of up to 3 steps',
    'woods of 8 percent in 12 clumps, then palm groves on the shores', 'patches of dirt inland and shallows near the shores', 'a ford of shallows from every island to the others', 'one Town Center, villagers, a scout and 4 sheep', '6 berries, 7 gold, 5 stone, 2 boars and 4 deer', '10 gold and 6 stone on land 11 in the middle, and 5 relics', 'fish in the sea, wolves on the islands, and hawks'),
 'river rivers ford crossing bridge shallow stream rubicon tiber rhine border': _plan('Two countries divided by a river, with a few fords', 'grouped by team, one team on each bank', 'grass everywhere; one land of 45 percent for each player; a ford of shallows as land 11 in the middle', 'six gentle hills that look down on the river, of up to 3 steps',
    'woods of 10 percent in 10 clumps on both banks, then small groves by the water', 'patches of dirt where armies have marched, and shallows', 'a road from every town to the others, with shallows where it meets the river', 'one Town Center, villagers, a scout and 4 sheep', '6 berries, 7 gold, 5 stone, 2 boars and 3 deer', 'a rich mine of 10 gold at the ford on land 11, two gold mines for each player on the banks, and 5 relics', 'fish in the river, a few wolves, hawks and reeds'),
 'desert sand oasis dry hot egypt africa palm nile': _plan('A desert with one great oasis', 'in a circle around the oasis', 'desert everywhere; one land of 40 percent for each player; the oasis as land 11 in the middle, 5 percent', 'eight dunes of up to 3 steps', 'palm woods of 6 percent in 14 clumps, then small groves',
    'patches of dirt and of thin grass, and small ponds', 'open ground: all players can reach each other', 'one Town Center, villagers, a scout and 4 sheep', '6 berries, 7 gold, 5 stone, 2 boars and 4 gazelles', 'much gold and stone near the oasis, and 5 relics in the sand', 'hawks, wolves, dead trees and rocks'),
 'forest woods jungle dark trees black wild': _plan('Clearings in an endless forest', 'in a circle, each in a clearing', 'dirt everywhere; one round clearing of 35 percent for each player; a hidden glade as land 11 in the middle', 'a few low hills inside the woods, of up to 2 steps', 'forest of 35 percent in few great clumps, then small groves in the clearings',
    'patches of grass and leaves on the forest floor', 'one narrow road through the forest from every town to the others', 'one Town Center, villagers, a scout and 4 sheep', '6 berries, 7 gold, 5 stone, 2 boars and 4 deer', 'gold and 3 relics in the hidden glade, and stone at the edges', 'many wolves, hawks, and bushes'),
 'open plain plains land arena hill gold battle duel arabia': _plan('An open plain for quick battles', 'in a circle', 'grass everywhere; one land of 45 percent for each player', 'twelve small hills of up to 3 steps, away from the towns', 'woods of 9 percent in 12 clumps, then 15 small groves', 'patches of dirt, and longer grass', 'open ground: all players can reach each other',
    'one Town Center, villagers, a scout and 4 sheep', '6 berries, 7 gold, 5 stone, 2 boars and 3 deer', 'two gold mines of 4 and one stone mine for each player, and 5 relics', 'a few wolves, hawks and flowers')}


def nearest_sample(wish): return (Shelf([(words, i) for i, words in enumerate(SAMPLES)]).find(wish, 1, 1) or [(len(SAMPLES) - 1, 0)])[0][0]


ORDINARY = {'Theme': 'an open land map', 'Players': 'in a circle', 'Lands': 'grass everywhere, one land for each player', 'Heights': 'a few gentle hills', 'Forests': 'woods in clumps, away from the towns', 'Ground': 'patches of dirt in the grass',
            'Roads and fords': 'all players can reach each other', 'Town': 'one Town Center, villagers, a scout and sheep', 'Near resources': 'berries, gold, stone, boars and deer', 'Far resources': 'more gold and stone, and five relics', 'Wild things': 'wolves and hawks'}
# If he fails at a part that the map cannot do without, this plain one takes its place, and the report says so.
SPARE = {
 'players': '<PLAYER_SETUP>\nrandom_placement',
 'lands': '<LAND_GENERATION>\nbase_terrain GRASS\ncreate_player_lands {\n  terrain_type GRASS\n  land_percent 45\n  base_size 9\n  circle_radius 36\n}',
 'forests': '<TERRAIN_GENERATION>\ncreate_terrain FOREST {\n  base_terrain GRASS\n  land_percent 9\n  number_of_clumps 12\n  set_scale_by_groups\n  spacing_to_other_terrain_types 4\n  set_avoid_player_start_areas\n}',
 'town': '<OBJECTS_GENERATION>\n' + '\n'.join(f'create_object {n} {{\n  {EACH}\n{b}}}' for n, b in (('TOWN_CENTER', '  max_distance_to_players 0\n'), ('VILLAGER', '  min_distance_to_players 6\n  max_distance_to_players 7\n'), ('SCOUT', '  min_distance_to_players 8\n  max_distance_to_players 9\n'), ('SHEEP', '  set_gaia_object_only\n  number_of_objects 4\n  set_loose_grouping\n  min_distance_to_players 8\n  max_distance_to_players 10\n'))),
 'near': '<OBJECTS_GENERATION>\n' + '\n'.join(f'create_object {n} {{\n  number_of_objects {k}\n  set_tight_grouping\n  set_gaia_object_only\n  {EACH}\n  min_distance_to_players {a}\n  max_distance_to_players {b}\n}}' for n, k, a, b in (('FORAGE', 6, 10, 13), ('GOLD', 7, 12, 16), ('STONE', 5, 14, 18))),
 'far': '<OBJECTS_GENERATION>\ncreate_object RELIC {\n  number_of_objects 5\n  set_gaia_object_only\n  min_distance_to_players 25\n  temp_min_distance_group_placement 20\n}'}
# The rules here that library.py does not have stay out of it on purpose: the lessons quote the library's checker, and a training may be under way.
@functools.lru_cache(None)
def quarrels():
    """{(the command that holds them, or ''): {(a, b)}}: words that exclude each other, from the table."""
    out = collections.defaultdict(set)
    for r in library.rows('knowledge/rms/de_commands.csv'):
        for other in filter(None, r['mutually_exclusive_with'].split(' / ')):
            if 'set_scale' in r['name']: continue                  # 462 of 988 real maps use both, the official ones among them; the other pairs meet in 12 files at most
            for home in r['belongs_to'].split() or ['']: out[home].add(tuple(sorted((r['name'], other))))
    return out


def sense(code):
    text, out = bare(code), library.rms_sense(code)
    for home, inside in [('', m[1]) for m in re.finditer(r'<PLAYER_SETUP>([^<]*)', text)] + re.findall(r'\b(create_\w+)[^{}]*\{([^{}]*)\}', text):
        if re.search(r'\bif\b|\bpercent_chance\b', inside): continue
        out += [f"`{a}` and `{b}` exclude each other{f' inside {home}' if home else ''}: keep one of them" for a, b in sorted(quarrels()[home]) if re.search(rf'\b{a}\b', inside) and re.search(rf'\b{b}\b', inside)]
    return out


USUAL = ('number_of_objects', 'number_of_groups', 'group_variance', 'group_placement_radius', 'set_tight_grouping', 'set_loose_grouping', 'set_scaling_to_map_size', 'set_scaling_to_player_number', EACH, 'place_on_specific_land_id', 'set_gaia_object_only',
         'min_distance_to_players', 'max_distance_to_players', 'min_distance_group_placement', 'temp_min_distance_group_placement', 'terrain_to_place_on', 'max_distance_to_other_zones', 'find_closest')
REMARK = {'players': 'the teams stand together', 'lands': 'one land for every player', 'heights': 'hills behind the towns', 'forests': 'the great wood', 'ground': 'bare earth', 'roads': 'the way between the towns', 'town': 'the Town Center', 'near': 'berries by the town', 'far': 'gold worth fighting for', 'wild': 'wolves'}
BLOCK = re.compile(r'(?:^[ \t]*/\*[^\n]*\*/[ \t]*\n)*^[ \t]*(create_\w+[^\n{]*\{[^{}]*\})', re.M)
bare = lambda code: re.sub(r'/\*.*?\*/', ' ', code, flags=re.S)


# ---------------------------------------------------------------- what lies before him
@functools.lru_cache(None)
def section_words(section):
    """The commands of one section and what may stand inside each, from the table."""
    table, inside = rows('knowledge/rms/de_commands.csv'), {}
    for r in table:
        if r['kind'] == 'attribute' and 'Do Not Use' not in str(r):
            for home in r['belongs_to'].split(): inside.setdefault(home, []).append((r['name'] + ' ' + r['arguments']).strip())
    return {r['name']: list(dict.fromkeys(inside.get(r['name'], []))) for r in table if r['kind'] == 'command' and r['section'] == section}


@functools.lru_cache(None)
def real_sections(section):
    """Whole sections of real maps that our checker passes, short enough to show."""
    out = {}
    import split_packs                       # single maps only, each under its own name, and none of an exam
    for name, text in split_packs.halls()[0]:
        f = Path(name); text = text.replace('\r', '')
        own = set(re.findall(r'#(?:const|define)\s+(\w+)', text))
        for part in re.split(r'(?=^<[A-Z_]+>)', text, flags=re.M):
            if not part.startswith(f'<{section}>') or not 150 < len(part) < 1700 or not part.isascii() or own & set(re.findall(r'\w+', part)) or '#include' in part or 'if ' in part or re.search(r'\d{4,}|LAYER_', part): continue
            key = re.sub(r'\d+|\s+', '', bare(part))
            if key not in out and not library.rms_faults(part) and not sense(part): out[key] = (part.strip(), f.stem)
    return Shelf([(p.replace('_', ' ') + ' ' + name.replace('_', ' '), f'From the map {name}:\n```rms\n{p}\n```') for p, name in out.values()])


def examples(job, wish):
    key, section, *_, names = job
    if names:
        fits = lambda s: re.search(rf'create_\w+\s+\w*(?:{names})', s) and (key != 'ground' or not FORESTS.search(s)) and (key not in ('town', 'near') or EACH in s)
        good = lambda s: s.count('\n') > 4 and not re.search(r'\bif\b|percent_chance|actor_area|STONE_WALL|\b(?:number_of_clumps|number_of_objects|number_of_groups) \d{3,}|land_percent (?:[4-9]\d|100)|assign_to|Do Not', s) and (key not in ('forests', 'ground') or re.search(r'base_terrain (?:GRASS|DIRT|DESERT|SNOW|WATER)', s)) and (key != 'forests' or re.search('spacing_to|set_avoid', s))
        found, seen = [], set()
        for show, _ in library.example_shelf('rms').find(wish + ' ' + names.replace('|', ' ').replace('_', ' '), 60, 1, fits=lambda s: fits(s) and good(s)):
            name = re.search(r'create_\w+\s+(\w+)', show)[1]
            if name not in seen: seen.add(name); found.append(show)
        return found[:5 if section == 'OBJECTS_GENERATION' else 3]
    shelf = real_sections(section)
    return [s for s, _ in shelf.find(wish + ' ' + section.replace('_', ' '), 2, 1)] or [s for _, s in shelf.entries[:1]]


def land_ids(code): return {int(n) for n in re.findall(r'\bland_id\s+(\d+)', re.sub(r'place_on_specific_land_id', ' ', bare(code)))}
def soils(code): return list(dict.fromkeys(t for m in re.findall(r'\b(?:base_terrain|terrain_type|create_terrain)\s+([A-Z]\w*)|\breplace_terrain\s+\w+\s+([A-Z]\w*)', bare(code)) for t in m if t))


# ---------------------------------------------------------------- the plan
def read_plan(text):
    out = {}
    for line in re.sub(r'[*#`]', '', text).splitlines():
        m = re.match(r'\s*(?:[-•]|\d+[.)])?\s*([A-Z][A-Za-z ]+?)\s*:\s*(.+)', line)
        if m:
            name = next((p for p in PLAN if p.lower() == m[1].strip().lower()), None)
            if name and name not in out: out[name] = m[2].strip()
    return out


def show_plan(plan): return '\n'.join(f'{k}: {plan[k]}' for k in PLAN)


def make_plan(ask, wish, change='', earlier=None):
    """{line of the plan: words}. With `change`, the earlier plan is altered as the user asks."""
    task = ('Plan a random map for Age of Empires II: Definitive Edition. Write no script yet. Give exactly these lines, each saying in plain words what stands there and how much of it. This is a plan for another map, to show the form:\n\n'
            + show_plan(list(SAMPLES.values())[nearest_sample(wish)]) + f'\n\nNow the plan for this wish. Choose everything anew, so that it fits:\n{wish}')
    if earlier: task += f'\n\nThe plan so far:\n{show_plan(earlier)}\n\nChange it like this, and leave the other lines as they are: {change}'
    found = read_plan(library.once(ask([{'role': 'system', 'content': library.SYSTEM}, {'role': 'user', 'content': task}])))
    return {k: found[k] if len(found.get(k, '')) > 11 else (earlier or ORDINARY)[k] for k in PLAN}          # a bare number is no plan


# ---------------------------------------------------------------- one part
def cut(answer, section, line=''):
    """Only the part that was asked for, whatever else he wrote around it."""
    code = '\n'.join(c for _, c in FENCE.findall(answer)) or (answer if 'create_' in answer or '<' in answer else '')
    if '<' in bare(code):
        pieces = [p for p in re.split(r'(?=^[ \t]*<[A-Z_]+>)', code, flags=re.M) if re.match(rf'\s*<{section}>', p)]
        if not pieces and not re.search(rf'<{section}>', code): return ''
        code = '\n'.join(re.sub(rf'^\s*<{section}>[^\n]*\n?', '', p) for p in pieces)
    code = '\n'.join(l if '/*' in l else re.sub(r'(\d),(?=\s+\d)', r'\1', l) for l in code.split('\n'))                       # the game writes 50 50, not 50, 50
    if section == 'PLAYER_SETUP' and 'random_placement' in bare(code) and 'grouped_by_team' in bare(code):      # they exclude each other, and the plan decides
        code = re.sub(r'^[^\n]*\b' + ('random_placement' if re.search(r'\bteams?\b', line) else 'grouped_by_team') + r'\b[^\n]*\n?', '', code, flags=re.M)
    code = re.sub(r'\n{3,}', '\n\n', code).strip()
    return f'<{section}>\n{code}' if code else ''


# conditions that the game defines by itself, gathered from the real maps
GIVEN = re.compile(r'(?:TINY|SMALL|MEDIUM|LARGE|HUGE|GIGANTIC|LUDIKRIS|MAPSIZE_\w+)(?:_MAP)?|\d_(?:PLAYER|TEAM)_GAME|TEAM\d_SIZE\d|PLAYER\d_TEAM\d|REGICIDE|DEATH_MATCH|DEATHMATCH|EMPIRE_WARS|KING_OT_HILL|CAPTURE_THE_RELIC|DEFEND_WONDER|INFINITE_RESOURCES|(?:LOW|MEDIUM|HIGH)_RESOURCES|FIXED_POSITIONS|DE_AVAILABLE|UP_AVAILABLE|UP_EXTENSION')
SEA = re.compile(r'\b(?:islands?|archipelago|water everywhere|sea everywhere|ocean)\b', re.I)
CALLED = {'berries': 'FORAGE', 'berry': 'FORAGE', 'gold': 'GOLD', 'stone': 'STONE', 'boars': 'BOAR', 'boar': 'BOAR', 'deer': 'DEER', 'sheep': 'SHEEP'}


NUMBER = {w: str(i) for i, w in enumerate('one two three four five six seven eight nine ten eleven twelve'.split(), 1)}
def digits(line): return re.sub(r'\b(?:' + '|'.join(NUMBER) + r')\b', lambda m: NUMBER[m[0]], line)


def against_plan(key, code, plan):
    """Where a part does not do what the plan says. Only what can be counted."""
    out, text = [], bare(code)
    if key == 'lands' and SEA.search(plan['Theme'] + ' ' + plan['Lands']) and not re.search(r'\bbase_terrain\s+\w*WATER', text): out.append('the plan speaks of islands, so the ground under everything must be the sea: `base_terrain WATER`')
    if key == 'lands':
        for b in re.findall(r'\bcreate_land\b[^{}]*\{([^{}]*)\}', text):
            if 'land_id' not in b or 'assign_to' in b: continue
            size = re.search(r'\bland_percent\s+(\d+)', b)
            if size and int(size[1]) > 30: out.append(f'`land_percent {size[1]}` for the extra land swallows the lands of the players: write `land_percent 5`')
            if 'middle' in plan['Lands'] and 'land_position' not in b: out.append('the extra land must lie in the middle: write `land_position 50 50`')
    blocks = re.findall(r'\bcreate_object\s+(\w+)[^{}]*\{([^{}]*)\}', text)
    if key in ('town', 'near'):
        for n, word in re.findall(r'\b(\d+) (berries|berry|gold|stone|boars?|deer|sheep)\b', plan['Town' if key == 'town' else 'Near resources']):
            mine = [b for name, b in blocks if name == CALLED[word]]
            made = sum(int((re.search(r'\bnumber_of_objects\s+(\d+)', b) or [0, 1])[1]) * int((re.search(r'\bnumber_of_groups\s+(\d+)', b) or [0, 1])[1]) for b in mine)
            if mine and any('every_player' in b and 'gaia_object_only' not in b for b in mine): out.append(f'{CALLED[word]} needs the line `set_gaia_object_only`')
            if mine and made != int(n): out.append(f'the plan gives every player {n} {word}, but {CALLED[word]} here gives {made}: write `number_of_objects {n}`')
    if key == 'heights':
        want = [int(n) for n in re.findall(r'\b(\d+) (?:\w+ )?hills?\b', digits(plan['Heights']))]
        here = [int(n) for n in re.findall(r'\bnumber_of_clumps\s+(\d+)', text)] or [1]
        if want and sum(want) != sum(here): out.append(f"the plan has {' and '.join(map(str, want))} hills, but `number_of_clumps` here gives {' and '.join(map(str, here))}: write the numbers of the plan")
    if key == 'far':
        line = digits(plan['Far resources']); names = [name for name, _ in blocks]
        for word, name in (('gold', 'GOLD'), ('stone', 'STONE'), ('relics?', 'RELIC')):
            if re.search(rf'\b{word}\b', line) and name not in names: out.append(f'the plan speaks of {name.lower()} here, but there is no `create_object {name}`')
        relics = re.findall(r'\b(\d+) relics?\b(?! in each)', re.sub(r'\d+ groups of \d+ relics?', '', line)); mine = [b for name, b in blocks if name == 'RELIC']
        if relics and mine and 'in each of' not in line:
            made = sum(int((re.search(r'\bnumber_of_objects\s+(\d+)', b) or [0, 1])[1]) * int((re.search(r'\bnumber_of_groups\s+(\d+)', b) or [0, 1])[1]) for b in mine)
            if made != sum(map(int, relics)): out.append(f'the plan has {sum(map(int, relics))} relics, but here are {made}')
        for name, b in blocks:
            if 'land_id' in b and 'max_distance_to_players' in b: out.append(f'{name} lies on its own land, so take out `max_distance_to_players`: it would tie {name} to a town')
            near = re.search(r'\bmin_distance_to_players\s+(\d+)', b)
            if name in ('GOLD', 'STONE') and 'land_id' not in b and (not near or int(near[1]) < 22): out.append(f'{name} should lie far from the towns: write `min_distance_to_players 30`' + (', and take out `max_distance_to_players`' if 'max_distance_to_players' in b else ''))
    same = [re.sub(r'\s+', ' ', m[1]) for m in BLOCK.finditer(code)]
    for s in dict.fromkeys(same):
        if same.count(s) > 1: out.append(f"`{s.split(' {')[0]}` stands here {same.count(s)} times with the same words: write it once" + (', with more `number_of_groups`' if key in ('far', 'wild') else ''))
    return out


def part_faults(job, code, before, plan=None):
    """What is wrong in one part, seen beside the parts that stand before it."""
    key, section, _, _, must, _ = job
    if not code: return [f'there is no script for <{section}>']
    text = bare(code)
    out = [f for f in library.rms_faults(code) if 'needs a land with' not in f] + sense(code)
    for want in must:
        if not re.search(want, text): out.append('this part must have ' + ('`create_object ' + re.search(r'\\s\+(\w+)', want)[1] + '`' if 'object' in want and r'\s+' in want else {'forests': 'a `create_terrain` of a forest, such as `create_terrain FOREST`'}.get(key, '`' + re.sub(r'\\\w\+?|\(\?:|\)', '', want).split('|')[0] + '`')))
    if plan: out += against_plan(key, code, plan)
    known = set(re.findall(r'#(?:define|const)\s+(\w+)', before + code))
    for label in dict.fromkeys(re.findall(r'\b(?:else)?if\s+(\w+)', text)):
        if label not in known and not GIVEN.fullmatch(label): out.append(f'`if {label}`: nothing on this map defines {label}, so take the condition out')
    ids = land_ids(before + '\n' + code)
    for n in dict.fromkeys(int(n) for n in re.findall(r'\bplace_on_specific_land_id\s+(\d+)', text)):
        if n not in ids: out.append(f'`place_on_specific_land_id {n}`: no land of this map has that number' + (f". The numbers are {', '.join(map(str, sorted(ids)))}" if ids else ', so take the line out'))
    have = soils(before) + ['GRASS']
    wet = any(re.search('WATER|SHALLOW', h) for h in have)
    for name, block in re.findall(r'\bcreate_(?:terrain|elevation)\s+(\S+)[^{}]*\{([^{}]*)\}', text):
        for soil in re.findall(r'\bbase_terrain\s+([A-Z]\w*)', block):
            if section != 'LAND_GENERATION' and soil not in have and not (wet and re.search('WATER|BEACH|SHALLOW', soil)) and not re.search(r'#(?:const|define)', before + code) and soil not in soils(code[:code.find(name)]):
                out.append(f"`base_terrain {soil}`: there is no {soil} on this map yet, so nothing would be laid. The ground so far: {', '.join(dict.fromkeys(have))}")
    if key == 'ground' and FORESTS.search(text): out.append('the forests are already written: this part is for other ground')
    if section == 'OBJECTS_GENERATION' and key != 'town':
        for n in ('TOWN_CENTER', 'VILLAGER', 'SCOUT'):
            if re.search(rf'create_object\s+{n}\b', text): out.append(f'{n} is already written in the part about the town: take it out here')
    return list(dict.fromkeys(out))


def prune(job, code, before, plan=None):
    """What he would not mend is taken out, line by line and then block by block. Returns (code, what went)."""
    if not code: return code, []
    fenced, gone = library.take_out(f'```rms\n{code}\n```'); code = FENCE.search(fenced)[2].rstrip('\n')
    small = lambda c: [f for f in part_faults(job, c, before, plan) if not f.startswith('this part must')]
    for _ in range(12):                                           # first single lines that the checker names
        at = next((int(m[1]) for m in map(re.compile(r'Line (\d+): ').match, small(code)) if m), None)
        lines = code.split('\n')
        if not at or at > len(lines) or set(lines[at - 1]) & set('{}<') or not lines[at - 1].strip(): break
        less = '\n'.join(lines[:at - 1] + lines[at:])
        if len(small(less)) >= len(small(code)): break
        gone.append('`' + ' '.join(lines[at - 1].split()) + '`'); code = less
    if small(code):
        for m in list(BLOCK.finditer(code)):
            less = code.replace(m[0], '', 1)
            if m[0] in code and len(small(less)) < len(small(code)): code = less; gone.append(re.match(r'[^\n{]*', m[1])[0].strip() + ' {...}')
            if not small(code): break
    return re.sub(r'\n{3,}', '\n\n', code).strip(), gone


def part_question(n, job, wish, plan, before, other=''):
    key, section, line, task, *_ = job
    ids, words = sorted(land_ids(before)), section_words(section)
    want = {'players': ['random_placement', 'grouped_by_team'], 'lands': ['base_terrain', 'create_player_lands', 'create_land'], 'heights': ['create_elevation'], 'forests': ['create_terrain'], 'ground': ['create_terrain'],
            'roads': ['create_connect_all_players_land', 'create_connect_teams_lands', 'create_connect_all_lands']}.get(key, ['create_object'])
    usual = [w for w in words.get('create_object', []) if w.split()[0] in USUAL]
    inside = '\n'.join(f"- `{c}`" + (f" may hold: {'; '.join(usual if c == 'create_object' else [w for w in words[c] if w.split()[0] not in ('assign_to', 'assign_to_player', 'generate_mode', 'number_of_tiles', 'land_conformity', 'terrain_mask', 'base_layer')][:20])}" if words[c] else '') for c in want if c in words)
    shown = '\n'.join(examples(job, f'{wish} {plan[line]}'))
    text = (f"We build a map script together, part by part. The wish: {wish}\n\nThe plan:\n{show_plan(plan)}\n\n"
            f"Already on the map: the ground is {', '.join(soils(before)) or 'not yet laid'}." + (f" Lands with numbers: {', '.join(map(str, ids))}." if ids else '')
            + f"\n\nThe words of `<{section}>`:\n{inside}" + (f"\n\nExamples from real maps. Learn the form; the choice must fit the plan:\n{shown}" if shown else '')
            + f"\n\nNow write part {n} of {len(JOBS)} and nothing else: {task}. The plan says: {plan[line]}\n")
    if other: text += f'\nThis is a second version, which the game will sometimes choose in place of the first. Make it clearly different from this one:\n```rms\n{other}\n```\n'
    return text + f'\nGive one ```rms block that begins with `<{section}>`, with a short remark above each command that says what it is for, such as `/* {REMARK[key]} */`. No words outside the block.'


NEXT = {'GRASS': 'GRASS2', 'DIRT': 'DIRT3', 'DESERT': 'DIRT', 'SNOW': 'GRASS_SNOW', 'GRASS_SNOW': 'DIRT_SNOW'}
def plain_part(key, before, plan):
    """A plain part in place of one that he could not write, on the ground that is there, so that no planned part is ever missing."""
    have = [s for s in soils(before) if not re.search('WATER|SHALLOW|BEACH|ICE|ROAD', s) and not FORESTS.search('create_terrain ' + s)] or ['GRASS']; ground = have[0]
    if key == 'heights': return f'<ELEVATION_GENERATION>\n/* a few low hills */\ncreate_elevation 2 {{\n  base_terrain {ground}\n  number_of_tiles 500\n  number_of_clumps 4\n  set_scale_by_size\n  enable_balanced_elevation\n}}'
    if key == 'ground': return f"<TERRAIN_GENERATION>\n/* patches of other ground */\ncreate_terrain {NEXT.get(ground, 'GRASS2' if ground != 'GRASS2' else 'GRASS3')} {{\n  base_terrain {ground}\n  land_percent 6\n  number_of_clumps 12\n  set_scale_by_groups\n}}"
    if key == 'wild': return '<OBJECTS_GENERATION>\n/* hawks, only for the eye */\ncreate_object HAWK {\n  number_of_objects 5\n  set_gaia_object_only\n}'
    if key == 'roads':
        turns = [f'  replace_terrain {s} LEAVES' for s in soils(before) if FORESTS.search('create_terrain ' + s)] + [f'  replace_terrain {s} SHALLOW' for s in soils(before) if re.search('WATER', s) and not re.search('SHALLOW', s)]
        return '<CONNECTION_GENERATION>\n/* a way between all players */\ncreate_connect_all_players_land {\n' + '\n'.join(turns or [f'  replace_terrain {ground} {ground}']) + '\n}'
    return ''


def one_part(ask, n, job, wish, plan, before, other='', tries=2):
    if job[0] == 'heights' and plan['Heights'].lower().startswith('no hills'): return {'code': '', 'mended': 0, 'gone': [], 'faults': [], 'spare': False, 'unwanted': True}      # flat ground is a wish too
    start = [{'role': 'system', 'content': library.SYSTEM}, {'role': 'user', 'content': part_question(n, job, wish, plan, before, other)}]
    best, rounds, talk = None, 0, start
    while True:
        answer = library.once(ask(talk)); code = cut(answer, job[1], plan[job[2]]); found = part_faults(job, code, before, plan)
        if other and re.sub(r'\d+|\s+', '', bare(code)) == re.sub(r'\d+|\s+', '', bare(other)): found.append('this is the first version over again')
        if best is None or len(found) < best[0]: best = (len(found), code, found)
        if not found or rounds == tries: break
        rounds += 1
        talk = start + [{'role': 'assistant', 'content': f'```rms\n{code}\n```' if code else answer[:1500]}, {'role': 'user', 'content': library.sent_back(found)}]
    code, gone = prune(job, best[1], before, plan) if best[2] else (best[1], [])
    left, spare = part_faults(job, code, before, plan), False
    if left and other: return {'code': '', 'mended': rounds, 'gone': gone, 'faults': left, 'spare': False}      # a second version is a luxury
    if left and not any(re.match('Line|this part must|there is no script|`', f) for f in left): return {'code': code, 'mended': rounds, 'gone': gone, 'faults': left, 'spare': False}      # sound, though not quite the plan
    if left and job[0] in SPARE:
        missing = [m for m in job[4] if not re.search(m, bare(code))]
        if code and missing and all(f.startswith('this part must') for f in left):       # keep what is good, and add only what is missing
            code += ''.join('\n' + b[1] for b in BLOCK.finditer(SPARE[job[0]]) if any(re.search(m, b[1]) for m in missing))
        else: code = SPARE[job[0]].replace('base_terrain GRASS', 'base_terrain WATER', 1) if job[0] == 'lands' and SEA.search(plan['Theme'] + ' ' + plan['Lands']) else 'grouped_by_team'.join(SPARE['players'].split('random_placement')) if job[0] == 'players' and 'team' in plan['Players'] else SPARE[job[0]]
        spare, left = True, part_faults(job, code, before)
    if left and not spare and any('must have' in f or 'there is no script' in f for f in left):
        sea = job[0] == 'roads' and SEA.search(plan['Theme'] + ' ' + plan['Lands'] + ' ' + plan['Roads and fords'])
        if sea: return {'code': '', 'mended': rounds, 'gone': gone, 'faults': [], 'spare': False, 'unwanted': True}      # between islands the ships are the road
        code = plain_part(job[0], before, plan); spare, left = bool(code), []
    return {'code': code, 'mended': rounds, 'gone': gone, 'faults': left, 'spare': spare}


# ---------------------------------------------------------------- the whole
TWICE = ('forests', 'ground', 'far', 'wild')           # parts that may have a second version without disturbing the others


def body(code): return re.sub(r'^<[A-Z_]+>\n?', '', code)


def join(wish, plan, parts, by='Vitruvius'):
    safe = lambda t: re.sub(r'\*/|/\*', '', t)
    out, last = [f"/* {safe(plan['Theme'])}\n   Wish: {safe(wish)}\n   Built in parts by {by}, checked by a program and not yet by the game. */"], None
    for key, section, line, *_ in JOBS:
        one, two = parts.get(key, {}).get('code', ''), parts.get(key + '_2', {}).get('code', '')
        if not one: continue
        if section != last: out.append(f'<{section}>')
        last = section
        text = f'/* ===== {line} ===== */\n' + body(one)
        if two and not re.search(r'\b(?:start_random|if)\b|#', bare(one + two)):       # the game cannot put one start_random inside another
            text = f'/* ===== {line}, in one of two ways ===== */\nstart_random\npercent_chance 50\n{body(one)}\npercent_chance 50\n{body(two)}\nend_random'
        out.append(text)
    return '\n\n'.join(out) + '\n'


def missing(code, parts, plan):
    """Why this is not the whole map that was planned; [] if it is."""
    lost = [f'the part about {j[2].lower()}' for j in JOBS if not parts.get(j[0], {}).get('code') and not parts.get(j[0], {}).get('unwanted')]
    return lost + library.unfinished(code)


def whole_faults(code):
    return list(dict.fromkeys(library.rms_faults(code) + sense(code)))


def count(code):
    """What the finished script holds, counted by the program and not remembered by him."""
    text = bare(code); n = lambda w: len(re.findall(w, text))
    return {'lines': code.count('\n'), 'lands': n(r'\bcreate_(?:player_lands|land)\b'), 'kinds of ground': n(r'\bcreate_terrain\b'), 'hills': n(r'\bcreate_elevation\b'), 'connections': n(r'\bcreate_connect_'), 'objects': n(r'\bcreate_object\b'), 'parts with two versions': n(r'\bstart_random\b')}


def build(ask, wish, plan, folder, versions=1, say=print):
    """Writes folder/map.rms and folder/report.md. Every finished part is saved, so that a second call goes on where the first stopped."""
    folder = Path(folder); folder.mkdir(parents=True, exist_ok=True)
    store, mark = folder / 'parts.json', {'wish': wish, 'plan': plan}
    kept = json.loads(store.read_text(encoding='utf-8')) if store.exists() else {}
    parts = kept.get('parts', {}) if kept.get('mark') == mark else {}
    for n, job in enumerate(JOBS, 1):
        for name in [job[0]] + ([job[0] + '_2'] if versions > 1 and job[0] in TWICE else []):
            if name in parts: continue
            second = name.endswith('_2')
            if second and not parts[job[0]]['code']: continue
            before = '\n'.join(parts[j[0]]['code'] for j in JOBS[:n - 1])
            say(f"Part {n} of {len(JOBS)}: {job[2]}{', second version' if second else ''} ...")
            parts[name] = one_part(ask, n, job, wish, plan, before, parts[job[0]]['code'] if second else '')
            store.write_text(json.dumps({'mark': mark, 'parts': parts}, ensure_ascii=False), encoding='utf-8')
    code = join(wish, plan, parts); left = whole_faults(code); held = count(code); lost = missing(code, parts, plan)
    if not lost: code += f'\n/* {library.SEAL} */\n'          # the signature: nothing is missing
    label = {j[0] + e: j[2] + (', second version' if e else '') for j in JOBS for e in ('', '_2')}
    notes = []
    for name, p in parts.items():
        if p['spare']: notes.append(f'{label[name]}: he did not manage it, so all or some of it is our plain spare part.')
        elif not p['code'] and not p.get('unwanted'): notes.append(f'{label[name]}: left out, for he did not write it soundly.')
        if p['faults'] and p['code']: notes.append(f"{label[name]}: not quite as planned: {'; '.join(p['faults'])}.")
        if p['gone']: notes.append(f"{label[name]}: the checker took out {'; '.join(p['gone'])}.")
    report = ['# ' + plan['Theme'], '', f'**The wish:** {wish}', '', '## The plan', ''] + [f'- **{k}:** {plan[k]}' for k in PLAN[1:]] + ['', '## What the script holds', ''] + [f'- {k}: {v}' for k, v in held.items()]
    report += ['', '## What happened on the way', ''] + ([f'- {x}' for x in notes] or ['- He wrote every part himself.'])
    report += ['', '## What the checker still finds', ''] + ([f'- {x}' for x in left] or ['- Nothing. It reads names, places and a little sense; only the game shows whether the map works and whether it is fun.'])
    if lost: report[1:1] = ['', f"**This map is not finished, so there is no `map.rms`.** Missing: {', '.join(lost)}. What there is lies in `draft.txt`."]; (folder / 'map.rms').unlink(missing_ok=True)
    (folder / ('draft.txt' if lost else 'map.rms')).write_text(code, encoding='utf-8'); (folder / 'report.md').write_text('\n'.join(report) + '\n', encoding='utf-8')
    return {'code': code, 'faults': left, 'notes': notes, 'count': held, 'parts': parts, 'missing': lost}


def room_for(place, wish, plan):
    """The folder for this map. The same wish with the same plan goes on in its old folder; anything else gets a new one, so no map is lost."""
    name = '_'.join(re.findall(r'[a-z0-9]+', (plan['Theme'] if plan['Theme'] != ORDINARY['Theme'] else wish).lower())[:6]) or 'map'
    n = 1
    while True:
        folder = Path(place) / (name + (f'_{n}' if n > 1 else ''))
        store = folder / 'parts.json'
        if not folder.exists() or store.exists() and json.loads(store.read_text(encoding='utf-8')).get('mark') == {'wish': wish, 'plan': plan}: return folder
        n += 1
