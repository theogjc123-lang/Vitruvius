"""Lessons for the workshop: a plan, and a part of a map that does exactly what the plan says.

The parts are real. For each map in training/maps*_v1.jsonl this program follows one path through its conditions and lots, as the
game does, takes the commands on that path, and sorts them into the ten parts of colab/workshop.py. Then it reads the commands and
writes the plan from them, so that the plan cannot say one thing and the script another. Only the layout and the remarks are ours.

    python3 scripts/plan_lessons.py        # plan_v1, part_v1, mending_v3
"""
import csv, json, random, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import library, workshop as W

TRUE = {'MEDIUM_MAP', '4_PLAYER_GAME', '2_TEAM_GAME', 'DE_AVAILABLE', 'UP_AVAILABLE', 'UP_EXTENSION'}      # the game we pretend to start
KNOWN = library.check_rms.load_names()                 # objects and grounds of the game, in small letters
NAMES = {r['name'] for r in library.rows('knowledge/rms/de_commands.csv')}


# ---------------------------------------------------------------- reading a real map
def one_path(text, pick):
    """The words that the game would read in one game, and the names that this map makes for itself."""
    words = re.findall(r'\S+', re.sub(r'/\*.*?\*/', ' ', text, flags=re.S))
    out, own, given, numbers = [], set(), set(TRUE), {}; stack = []; i = 0
    live = lambda: all(s[1] for s in stack)
    while i < len(words):
        w = words[i]; i += 1
        if w == 'if': stack.append(['if', words[i] in given, words[i] in given]); i += 1
        elif w == 'elseif' and stack: s = stack[-1]; s[1] = not s[2] and words[i] in given; s[2] |= s[1]; i += 1
        elif w == 'else' and stack: s = stack[-1]; s[1] = not s[2]; s[2] = True
        elif w == 'endif' and stack: stack.pop()
        elif w == 'start_random':
            depth, j, n = 1, i, 0
            while j < len(words) and depth:
                depth += (words[j] == 'start_random') - (words[j] == 'end_random'); n += depth == 1 and words[j] == 'percent_chance'; j += 1
            stack.append(['random', False, pick(n) if n else 0, -1])
        elif w == 'percent_chance' and stack: s = stack[-1]; i += 1; s[3] += 1; s[1] = s[3] == s[2]
        elif w == 'end_random' and stack: stack.pop()
        elif w in ('#define', '#undefine', '#const'):
            name = words[i]; i += 1 + (w == '#const')
            if w == '#const' and live() and re.fullmatch(r'\d+', words[i - 1]): numbers[name] = words[i - 1]
            if name.lower() not in KNOWN or re.search(r'LAYER|PLACEHOLDER|SPAWN|WOODIES|TILE|^ISLAND$|_TERRAIN', name): own.add(name)
            if live() and w != '#const': (given.add if w == '#define' else given.discard)(name)
        elif w.startswith('#include'): i += 1
        elif live(): out.append(w)
    # a number under a name of the map's own is read as the number; a unit or a ground under such a name stays unknown to us
    for i in range(1, len(out)):
        if out[i] in numbers and out[i] in own and re.match(r'number_of|min_|max_|land_|base_size|group_|set_|spacing|temp_|clumping|base_elev|circle|other_zone|zone|place_on', out[i - 1]): out[i] = numbers[out[i]]
    return out, own


def commands(words, own):
    """[(section, command with its arguments, [lines inside])], without those that need a name or a sum of this map's own."""
    out, section, i = [], '', 0
    while i < len(words):
        w = words[i]
        if re.fullmatch(r'<[A-Z_]+>', w): section = w[1:-1]; i += 1; continue
        if w not in NAMES: i += 1; continue
        j = i + 1
        while j < len(words) and words[j] not in NAMES and words[j] not in '{}' and not words[j].startswith('<'): j += 1
        head, inside = words[i:j], []
        if j < len(words) and words[j] == '{' and w.startswith('create_'):
            k = j + 1
            while k < len(words) and words[k] != '}':
                if words[k] in NAMES or not inside: inside.append([words[k]])
                else: inside[-1].append(words[k])
                k += 1
            j = k + 1
        elif j < len(words) and words[j] == '{': j += 1
        said = head + [x for line in inside for x in line]
        if not set(said) & own and not any(re.search(r'LAYER|PLACEHOLDER', x) for x in said) and not any(re.search(r'[()#]|rnd', x) for x in said): out.append((section, ' '.join(head), [' '.join(x) for x in inside]))
        i = j
    return out


# ---------------------------------------------------------------- saying in words what a command does
def value(inside, name, default=None):
    for line in inside:
        w = line.split()
        if w[0] == name: return int(w[1]) if len(w) > 1 and re.fullmatch(r'-?\d+', w[1]) else (w[1] if len(w) > 1 else True)
    return default


THINGS = {'FORAGE': 'berries', 'GOLD': 'gold', 'STONE': 'stone', 'BOAR': 'boars', 'DEER': 'deer', 'SHEEP': 'sheep', 'RELIC': 'relics', 'WOLF': 'wolves', 'HAWK': 'hawks'}
def called(name):
    """The name of a thing or a ground in plain words: DLC_WATER5 stays recognisable."""
    out = THINGS.get(name) or re.sub(r'^(?:DLC|SEN) ', '', re.sub(r'_', ' ', name)).lower()
    return re.sub(r'(?<=[a-z])(\d+)$', r' \1', re.sub(r'(?<=[a-z])tree\b', ' tree', out))


ONE = {'berries': 'berry bush', 'gold': 'gold mine', 'stone': 'stone mine', 'boars': 'boar', 'relics': 'relic', 'wolves': 'wolf', 'hawks': 'hawk'}
def many(n, name):
    what = called(name)
    if n == 1: return '1 ' + ONE.get(what, what)
    return f'{n} {what}' + ('s' if what.endswith(('tree', 'boat', 'ship', 'villager', 'turtle', 'crocodile', 'bear', 'jaguar', 'tiger', 'lion', 'elephant', 'horse', 'rhino', 'javelina', 'turkey', 'goat', 'llama', 'cow', 'pig', 'marlin', 'zebra', 'gazelle')) else '')


def total(inside): return (value(inside, 'number_of_objects', 1), value(inside, 'number_of_groups', 1))


def say_object(name, inside, rng, full):
    n, groups = total(inside); each = W.EACH in {x.split()[0] for x in inside}; what = called(name)
    if name in ('TOWN_CENTER', 'SCOUT', 'KING') and n == 1 and groups == 1: out = 'one ' + {'TOWN_CENTER': 'Town Center'}.get(name, what)
    elif name == 'VILLAGER' and value(inside, 'number_of_objects') is None: out = 'the usual villagers'
    elif groups == 1: out = many(n, name)
    elif n == 1: out = f'{many(groups, name)}, each apart'
    else: out = rng.choice([f'{groups} groups of {many(n, name)}', f'{many(n, name)} in each of {groups} groups'])
    if each and name not in ('TOWN_CENTER', 'VILLAGER', 'SCOUT', 'KING'): out += ' for each player'
    least, most = value(inside, 'min_distance_to_players'), value(inside, 'max_distance_to_players')
    if isinstance(value(inside, 'place_on_specific_land_id'), int): out += f" on land {value(inside, 'place_on_specific_land_id')}"
    if value(inside, 'terrain_to_place_on'): out += f" on {called(value(inside, 'terrain_to_place_on'))}"
    scale = {'set_scaling_to_map_size': 'more on larger maps', 'set_scaling_to_player_number': 'more with more players'}
    out += next((', ' + words for k, words in scale.items() if value(inside, k)), '')
    if full and name != 'TOWN_CENTER':
        if least and most and least < most: out += f', {least} to {most} tiles from the town'
        elif least and not most: out += f', at least {least} tiles from the towns'
    return out


def place(inside):
    at = next((x.split()[1:] for x in inside if x.startswith('land_position ')), None)
    if not at or len(at) != 2: return ''
    x, y = at
    return ' in the middle' if (x, y) == ('50', '50') else f' at {x} {y}'


def say(key, head, inside, rng, full=True):
    """What one command does, or None if we have no true words for it."""
    w = head.split(); g = lambda n, d=None: value(inside, n, d)
    if key == 'players': return {'random_placement': 'in a circle', 'grouped_by_team': 'grouped by team'}.get(w[0])
    if w[0] == 'base_terrain' and len(w) == 2: return f'{called(w[1])} everywhere'
    if w[0] in ('create_player_lands', 'create_land'):
        soil, size, tiles = g('terrain_type'), g('land_percent'), g('number_of_tiles')
        if not soil or not (size or tiles) or not re.fullmatch(r'\w+', str(soil)): return None
        much = f'{size} percent' if size is not None else f'{tiles} tiles'
        if w[0] == 'create_player_lands': return f'one {called(soil)} land of {much} ' + rng.choice(['for each player', 'for every player'])
        number = g('land_id')
        return f'a {called(soil)} land of {much}' + (f' as land {number}' if number is not None else '') + place(inside) + (f', {g("base_elevation")} steps high' if g('base_elevation') else '')
    if w[0] == 'create_elevation':
        n, most = g('number_of_clumps', 1), w[1] if len(w) == 2 else ''
        if not most.isdigit(): return None
        return f'{n} hill{"s" * (n != 1)} of up to {most} steps' + (f' on {called(g("base_terrain"))}' if full and g('base_terrain') else '') + (', more on larger maps' if g('set_scale_by_groups') or g('set_scale_by_size') else '')
    if w[0] == 'create_terrain' and len(w) == 2:
        size, tiles, n = g('land_percent'), g('number_of_tiles'), g('number_of_clumps', 1)
        if size is None and tiles is None: return None
        much = f'{size} percent' if size is not None else f'{tiles} tiles'
        return f'{called(w[1])} of {much} in {n} clump{"s" * (n != 1)}' + (f' on {called(g("base_terrain"))}' if g('base_terrain') else '')
    if w[0].startswith('create_connect_'):
        who = {'create_connect_all_players_land': 'all players', 'create_connect_teams_lands': 'the members of each team', 'create_connect_all_lands': 'all lands', 'create_connect_same_land_zones': 'lands of the same zone', 'create_connect_to_nonplayer_land': 'players and the other lands'}.get(w[0])
        turns = [x.split()[1:] for x in inside if x.startswith('replace_terrain ') and len(x.split()) == 3 and x.split()[1] != x.split()[2]]
        if not who or not turns: return None
        return f'a way that joins {who}; on it ' + ', '.join(f'{called(a)} becomes {called(b)}' for a, b in turns[:6])
    if w[0] == 'create_object' and 0 in total(inside): return None
    if w[0] == 'create_object' and len(w) == 2: return say_object(w[1], inside, rng, full)
    return None


# ---------------------------------------------------------------- the ten parts of one map
HERD = ('SHEEP', 'TURKEY', 'GOOSE', 'GOAT', 'PIG', 'LLAMA', 'COW')
HUNT = ('BOAR', 'JAVELINA', 'ELEPHANT', 'RHINO', 'DEER', 'OSTRICH', 'ZEBRA', 'GAZELLE', 'IBEX')
def part_of(section, head, inside):
    w = head.split()[0]
    if section == 'PLAYER_SETUP': return 'players' if w in ('random_placement', 'grouped_by_team') else None
    if section == 'LAND_GENERATION': return 'lands' if w in ('base_terrain', 'create_player_lands', 'create_land') else None
    if section == 'ELEVATION_GENERATION': return 'heights' if w == 'create_elevation' else None
    if section == 'TERRAIN_GENERATION': return ('forests' if W.FORESTS.search(head) else 'ground') if w == 'create_terrain' else None
    if section == 'CONNECTION_GENERATION': return 'roads' if w.startswith('create_connect') else None
    if section != 'OBJECTS_GENERATION' or w != 'create_object' or len(head.split()) != 2: return None
    name = head.split()[1]; most, least, each = value(inside, 'max_distance_to_players'), value(inside, 'min_distance_to_players', 0), W.EACH in {x.split()[0] for x in inside}
    base = name.split('_')[-1]
    if name in ('TOWN_CENTER', 'VILLAGER', 'SCOUT'): return 'town'
    if base in HERD: return 'town' if each and isinstance(most, int) and most <= 14 else 'near' if each else None
    if name == 'FORAGE' or base in HUNT: return 'near' if each else None
    if name in ('GOLD', 'STONE'):
        if each and isinstance(most, int) and most <= 21: return 'near'
        return 'far' if value(inside, 'place_on_specific_land_id') is not None or isinstance(least, int) and least >= 22 else None
    if name == 'RELIC': return 'far'
    if re.search(r'WALL|GATE|TOWER|CASTLE|HOUSE|MONK|KING|HERO|FLAG|MARKER|HORSE|BLOCK|INVIS', name): return None
    return 'wild'


def write(key, items, rng, full=True):
    """(script of one part, its line of the plan)"""
    lines, plan = [], []
    for head, inside in items:
        words = say(key, head, inside, rng, full); words = 'another ' * (words in plan) + words; plan.append(words)
        lines.append(f'/* {words} */\n{head}' + (' {\n' + ''.join(f'  {x}\n' for x in inside) + '}' if inside or head.startswith('create_') else ''))
    section = next(j[1] for j in W.JOBS if j[0] == key)
    return f'<{section}>\n' + '\n\n'.join(lines), ('; ' if any(',' in x for x in plan) or key == 'lands' else ', ').join(plan)


MOST = {'players': 1, 'lands': 5, 'heights': 3, 'forests': 4, 'ground': 5, 'roads': 1, 'town': 5, 'near': 6, 'far': 5, 'wild': 6}
ENOUGH = {'town': r'TOWN_CENTER[\s\S]*VILLAGER|VILLAGER[\s\S]*TOWN_CENTER', 'near': r'(?:create_object[\s\S]*){3}', 'lands': r'base_terrain\s[\s\S]*create_|create_player_lands'}
def wild_number(inside):
    """A number such as 9320 clumps means `fill it all`, and teaches nothing about how much."""
    return any(isinstance(n, int) and n > 400 for n in (value(inside, 'number_of_' + x) for x in ('objects', 'groups', 'clumps'))) or value(inside, 'land_percent') == 100


def parts(text, rng):
    """{key: (script, line of the plan, what the real map had laid before)}. A command that our checker questions is left out, and so is one we cannot describe."""
    words, own = one_path(text, lambda n: rng.randrange(n)); found = {j[0]: [] for j in W.JOBS}; laid = ''
    for section, head, inside in commands(words, own):
        key = part_of(section, head, inside)
        if key and not wild_number(inside) and say(key, head, inside, random.Random(1)) and (head, inside) not in [x[:2] for x in found[key]]: found[key].append((head, inside, laid))
        if section in ('LAND_GENERATION', 'TERRAIN_GENERATION') and re.match('base_terrain|create_(?:land|player_lands|terrain)', head):
            names = [x for x in soil_names(head, inside) if x.lower() in KNOWN]; number = value(inside, 'land_id')
            laid += ''.join(f'terrain_type {x}\n' for x in names if f' {x}\n' not in laid) + (f'land_id {number}\n' if isinstance(number, int) else '')
    if len([1 for h, *_ in found['lands'] if h.startswith('base_terrain')]) > 1: found['lands'] = []          # two maps in one file
    out = {}
    for job in W.JOBS:
        key, items, before = job[0], [], ''
        for head, inside, had in found[key]:
            if len(items) == MOST[key]: break
            if key == 'town' and head in [h for h, _ in items]: continue
            trial, _ = write(key, items + [(head, inside)], random.Random(1)); had = before if items and section_of(key) != 'OBJECTS_GENERATION' else had if key not in ('lands', 'players') else ''
            if not hard(job, trial, had): items.append((head, inside)); before = had
        if not items: continue
        code, line = write(key, items, rng, rng.random() < 0.6)
        if hard(job, code, before) or key in ENOUGH and not re.search(ENOUGH[key], code): continue
        out[key] = (code, line, before)
    return out


def section_of(key): return next(j[1] for j in W.JOBS if j[0] == key)
def soil_names(head, inside): return re.findall(r'\b[A-Z][A-Z0-9_]+\b', head) + [x.split()[1] for x in inside if x.startswith('terrain_type ') and len(x.split()) > 1]
def hard(job, code, before): return [f for f in W.part_faults(job, code, before) if not f.startswith('this part must')]


def real_maps():
    """[(name, request, script)] of the maps that already have a request in the words of a person."""
    talks = {f: [json.loads(l)['contents'] for l in (ROOT / f'training/{f}.jsonl').read_text(encoding='utf-8').splitlines()] for f in ('maps_v1', 'maps_long_v1')}
    out = []
    for r in csv.DictReader(open(ROOT / 'training/maps_v1_sources.csv', encoding='utf-8')):
        talk = talks[r['file']][int(r['line']) - 1]
        out.append((r['map'], talk[0]['parts'][0]['text'], library.FENCE.search(talk[-1]['parts'][0]['text'])[2]))
    return out


# ---------------------------------------------------------------- the lessons
HOME = '/home/user/vitruvius/'          # part of the lot that each map draws; do not change it, or the wishes in plan_wishes.py no longer fit
TAKE = {'players': 14, 'lands': 60, 'heights': 40, 'forests': 40, 'ground': 40, 'roads': 25, 'town': 25, 'near': 50, 'far': 55, 'wild': 45}
squeeze = lambda code: re.sub(r'\s+', ' ', W.bare(code)).strip()
line_of = {j[0]: j[2] for j in W.JOBS}


def distinct_maps():
    seen, out = set(), []
    for f in sorted((ROOT / 'rms').rglob('*.rms'), key=str):
        text = f.read_text(encoding='utf-8', errors='replace'); key = re.sub(r'\s+', '', W.bare(text))
        if key not in seen: seen.add(key); out.append((str(f.relative_to(ROOT)), text))
    return out


def plain_wish(p, rng):
    """A wish for a map that has none, made of what its plan holds."""
    bits = [p[k][1].split('; ')[0].split(', ')[0] for k in ('lands', 'forests', 'far', 'wild', 'heights') if k in p]
    bits = rng.sample(bits, min(len(bits), 2))
    return rng.choice(['A map with {}.', 'Make me a map with {}, please.', 'I would like {}.', 'something with {}']).format(' and '.join(bits))


def plan_of(p, theme): return {'Theme': theme, **{j[2]: p[j[0]][1] if j[0] in p else W.ORDINARY[j[2]] for j in W.JOBS}}


def question(n, job, wish, plan, before, code):
    """The very words of the workshop, but no example that comes from the answer itself."""
    mine = {squeeze(b[1]) for b in W.BLOCK.finditer(code)}; real = W.examples
    W.examples = lambda job, wish: [e for e in real(job, wish) if not mine & {squeeze(b[1]) for b in W.BLOCK.finditer(library.FENCE.search(e)[2])}]
    try: return W.part_question(n, job, wish, plan, before)
    finally: W.examples = real


def spoil(key, code, rng):
    """The same part with one thing not as planned."""
    blocks = [b[1] for b in W.BLOCK.finditer(code)]
    ways = []
    if key in ('near', 'far', 'town') and len(blocks) > 2: ways.append(lambda: code.replace(rng.choice(blocks), '', 1))
    for name in ('number_of_objects', 'number_of_clumps') if key in ('near', 'far', 'town', 'heights') else (): ways.append(lambda name=name: re.sub(rf'({name}) (\d+)', lambda m: f'{m[1]} {max(1, int(m[2]) // 3)}', code, count=1))
    if key == 'lands': ways.append(lambda: re.sub(r'base_terrain \w+', 'base_terrain GRASS', code, count=1))
    rng.shuffle(ways)
    return [re.sub(r'/\*[^*]*\*/\n(?=\s*(?:/\*|$))', '', w()) for w in ways]


def build():
    import plan_wishes
    rng = random.Random(77); maps = {}
    for name, text in distinct_maps():
        try: p = parts(text, random.Random(HOME + name))
        except IndexError: continue                          # a broken file
        if p: maps[name] = p
    asked = {name: wish for name, wish, _ in real_maps()}
    written = {next(n for n in maps if n.endswith(end)): (wish, theme) for end, wish, theme in plan_wishes.WISHES}
    exam = {re.sub(r'\W+', '', json.loads(l)['question']) for l in (ROOT / 'exam/questions.jsonl').read_text(encoding='utf-8').splitlines()}
    lessons, mending, plans, spare = [], [], [], []
    turn = lambda role, text: {'role': role, 'parts': [{'text': text}]}
    talk = lambda *t: {'contents': [turn('model' if i % 2 else 'user', x) for i, x in enumerate(t)]}
    fence = lambda code: f'```rms\n{code}\n```'
    for n, job in enumerate(W.JOBS, 1):
        key, seen, names = job[0], set(), list(maps); rng.shuffle(names); names.sort(key=lambda m: m not in written)      # maps with a wish by hand come first
        for name in names:
            p = maps[name]
            if key not in p: continue
            code, line, before = p[key]; shape = re.sub(r'\d+|every|each|another', '', line) if key not in ('near', 'town') else line
            if key == 'players': shape = f"{line} {sum(x.startswith(line) for x in seen)}" if sum(x.startswith(line) for x in seen) < 5 else line + ' 0'
            again = shape in seen; shape = squeeze(code) if again else shape
            if again and sum(x[1] == key for x in spare) >= 14: continue
            wish, theme = written.get(name, (asked.get(name) or plain_wish(p, rng), 'As the wish says'))
            plan = plan_of(p, theme)
            if shape in seen or again and key not in ('near', 'far', 'town', 'heights', 'lands') or len(code) > 3500 or W.part_faults(job, code, before, plan): continue
            q = question(n, job, wish, plan, before, code); item = (name, key, q, code, plan, before, job)
            if not again and sum(x[1] == key for x in lessons) < TAKE[key]: lessons.append(item); seen.add(shape)
            elif sum(x[1] == key for x in spare) < 14: spare.append(item); seen.add(shape)
    for name, key, q, code, plan, before, job in spare:
        for bad in spoil(key, code, rng):
            found = [f for f in W.part_faults(job, bad, before, plan)]
            if found and bad != code: mending.append((name, key, talk(q, fence(bad), library.sent_back(found), fence(code)))); break
    for name, (wish, theme) in written.items():
        plan = plan_of(maps[name], theme); ask = []
        W.make_plan(lambda m: ask.append(m[-1]['content']) or '', wish); plans.append((name, 'plan', talk(ask[0], W.show_plan(plan))))
        for want, line, old, new in rng.sample(plan_wishes.CHANGES, len(plan_wishes.CHANGES)):
            m = re.search(old, plan[line])
            if not m: continue
            k = int(m[1]) if m.groups() else 0
            if k and ('half' in new and (k < 4 or k % 2) or 'fewer' in new and k < 6 or 'more' in new and not 3 < k <= 20 or 'double' in new and k > 40 or '{n}' in want and k in (10,)): continue
            put = {'n': k, 'double': 2 * k, 'half': k // 2, 'more': k + k // 2, 'fewer': k - k // 3}
            after = {**plan, line: re.sub(old, new.format(**put), plan[line], count=1)}; ask = []
            W.make_plan(lambda m: ask.append(m[-1]['content']) or '', wish, want.format(**put), plan)
            plans.append((name, 'change', talk(ask[0], W.show_plan(after)))); break
    for *_, talked in mending + plans + [(talk(x[2]),) for x in lessons]: assert not any(re.sub(r'\W+', '', t['parts'][0]['text']) in exam for t in talked['contents'])
    out = {'plan_v1': [(name, kind, t) for name, kind, t in plans], 'part_v1': [(name, key, talk(q, fence(code))) for name, key, q, code, *_ in lessons], 'mending_v3': mending}
    for file, rows in out.items():
        rng.shuffle(rows)
        (ROOT / f'training/{file}.jsonl').write_text(''.join(json.dumps(t, ensure_ascii=False) + '\n' for *_, t in rows), encoding='utf-8')
        with open(ROOT / f'training/{file}_sources.csv', 'w', newline='', encoding='utf-8') as f: csv.writer(f, lineterminator='\n').writerows([('line', 'kind', 'map')] + [(i, kind, name) for i, (name, kind, _) in enumerate(rows, 1)])
        kinds = {}
        for _, kind, _ in rows: kinds[kind] = kinds.get(kind, 0) + 1
        print(file, len(rows), kinds)
    paper(maps, {name for rows in out.values() for name, *_ in rows}, {squeeze(b[1]) for *_, code, plan, before, job in lessons for b in W.BLOCK.finditer(code)}, asked)


def paper(maps, used, known, asked):
    """exam/workshop.jsonl: tasks from maps that no workshop lesson uses. Never teach them."""
    import plan_wishes
    rng = random.Random(5); rows = [{'id': f'W{i}', 'kind': 'plan', 'wish': w} for i, w in enumerate(plan_wishes.UNTAUGHT, 1)]
    for n, job in enumerate(W.JOBS, 1):
        names, taken = [m for m in maps if m not in used and job[0] in maps[m]], set(); rng.shuffle(names)
        for name in names:
            code, line, before = maps[name][job[0]]; shape = re.sub(r'\d+|every|each|another', '', line)
            blocks = {squeeze(b[1]) for b in W.BLOCK.finditer(code)}
            if job[0] == 'players' or shape in taken or len(line) < 25 or (len(blocks & known) * 2 > len(blocks) if job[0] not in ('near', 'town') else blocks <= known): continue
            wish = asked.get(name) or plain_wish(maps[name], rng); plan = plan_of(maps[name], 'As the wish says')
            if W.part_faults(job, code, before, plan): continue
            taken.add(shape); rows.append({'id': f'{job[0]}{len(taken)}', 'kind': 'part', 'part': n, 'map': name, 'before': before, 'plan': plan, 'question': question(n, job, wish, plan, before, code), 'model_answer': code})
            if len(taken) == 4: break
    (ROOT / 'exam/workshop.jsonl').write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows), encoding='utf-8'); print('exam/workshop.jsonl', len(rows))


if __name__ == '__main__': build()
