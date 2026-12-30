"""Write training/vitruvius_v1.jsonl: exercises built only from the verified tables.

Usage: python3 scripts/build_training_data.py
Same chat layout as the earlier VitruviusAI.jsonl. Every map script in an answer must pass
check_rms.py with no findings, and every broken script must be caught by it, or the build stops.
training/vitruvius_v1_sources.csv says, line by line, what kind each exercise is and where it came from.
"""
import collections, csv, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_rms as chk

ROOT, OUT = chk.ROOT, []
CMD, NAMES = chk.load_commands(), chk.load_names()
TYPES = {'N': 'a whole number', '%': 'a percentage', 'TYPE': 'a constant name', 'F': 'a number that may have decimals'}


def add(kind, source, q, a): OUT.append((kind, source, q, a))
def pick(options, n): return options[n % len(options)]
def verdict(s): return chk.check(s, CMD, NAMES)
def script(s):
    if verdict(s): sys.exit(f'Answer fails the checker: {verdict(s)}\n{s}')
    return f'```\n{s.strip()}\n```'


def commands():
    src = 'knowledge/rms/de_commands.csv'
    count = collections.Counter(r['name'] for v in CMD.values() for r in v)
    for i, r in enumerate(r for v in CMD.values() for r in v):
        if r['versions'] == 'not_stated': continue
        n, args, opt = r['name'], r['arguments'].split(), int(r['optional_arguments'])
        where = f"inside a {' or '.join('`%s`' % b for b in r['belongs_to'].split())} block" if r['belongs_to'] else 'as a command of its own'
        a = f"`{n}` goes in `<{r['section']}>`, {where}. "
        a += (f"It takes {len(args)} argument{'s' * (len(args) > 1)}: " + ', then '.join(TYPES[x] for x in args) + '.') if args else 'It takes no arguments.'
        if opt: a += ' The last argument may be left out.'
        a += f" Game versions: {r['versions']}."
        if r['mutually_exclusive_with']: a += f" Do not combine it with: {r['mutually_exclusive_with']}."
        if r['requires']: a += f" Requires: {r['requires']}."
        ctx = f" in <{r['section']}>" if count[n] > 1 else ''
        add('rms_command', src, pick([f'How do I use `{n}`{ctx} in a random map script?', f'Where does `{n}`{ctx} belong in an .rms file, and what does it take?',
                                      f'Explain the syntax of `{n}`{ctx} for map scripting.', f'how does {n}{ctx} work', f'where do i put {n}{ctx}?? the game ignores it',
                                      f'whats {n}{ctx} and how many numbers does it need', f"Someone's map uses `{n}`{ctx}. What does it expect, and where does it go?"], i), a)


def strategic_numbers():
    for i, r in enumerate(chk.table_rows('knowledge/ai/strategic_numbers.csv')):
        if r['de'] != '1' or not r['summary']: continue
        a = f"{r['summary']} It is strategic number {r['id']}"
        if re.fullmatch(r'-?\d+', r['default']): a += f", and its default is {r['default']}"
        a += '.'
        if re.fullmatch(r'-?\d+', r['min']) and re.fullmatch(r'-?\d+', r['max']): a += f" Allowed range: {r['min']} to {r['max']}."
        if r['effective'] == '0': a += ' The reference marks it as having no effect, so setting it in Definitive Edition should change nothing.'
        add('ai_strategic_number', 'knowledge/ai/strategic_numbers.csv',
            pick([f"What does `{r['name']}` do in an AI script?", f"Explain the strategic number `{r['name']}`.", f"In a .per file, what is `{r['name']}` for?",
                  f"whats {r['name']} do", f"found {r['name']} in someones ai file, what is it?", f"should i touch {r['name']} or leave it alone, what does it even do",
                  f"I keep seeing `{r['name']}` in AI scripts. Could you tell me what it controls?"], i), a)


def ai_commands():
    for i, r in enumerate(chk.table_rows('knowledge/ai/commands.csv')):
        if not r['summary']: continue
        p = [x for x in re.split(r'[;,|]\s*|\s+', r['parameters']) if x]
        a = r['summary'] + (' Parameters, in order: ' + ', '.join(f'`{x}`' for x in p) + '.' if p else ' It takes no parameters.')
        a += f" Type: {r['type']}. Introduced in: {r['version']}."
        add('ai_command', 'knowledge/ai/commands.csv',
            pick([f"What does `{r['command']}` do in a .per file?", f"How is the AI command `{r['command']}` used?",
                  f"what does {r['command']} do", f"how do i use {r['command']} in my ai", f"{r['command']}?", f"Can you explain `{r['command']}` to me? Writing my first AI.",
                  f"whats the order of the things after {r['command']}"], i), a)


def ids(path, thing, kind, limit):
    rows = [r for r in chk.table_rows(path) if r['game_mode'] == 'standard' and 'DE' in r['versions'].split() and r['id'].isdigit()]
    # The source gives a few IDs to two different names in DE; one must be wrong, so neither is taught.
    clash = {k for k in {r['id'] for r in rows} if len({r['name'] for r in rows if r['id'] == k}) > 1}
    if clash: print('left out, ID claimed twice:', thing, sorted(clash, key=int))
    rows = [r for r in rows if r['id'] not in clash]
    for r in rows:
        if r['building'] == 'Buildings': r['building'] = ''
    groups = collections.defaultdict(list)
    for r in rows: groups[r['name']].append(r)
    made = 0
    for i, (name, g) in enumerate(groups.items()):
        if made == limit: break
        if not any(r['building'] or r['class'].startswith('building') for r in g if 'class' in r) and thing == 'object': continue
        made += 1
        if len(g) == 1:
            r = g[0]; a = f"In Definitive Edition, {name} is {thing} ID {r['id']}."
            if r['building'] : a += f" Building: {r['building']}."
            if r['civilization']: a += f" Civilization: {r['civilization']}."
        else:
            a = f"Definitive Edition has {len(g)} {thing} entries called {name}, so choose by purpose: " + '; '.join(
                f"{r['id']}" + (f" ({', '.join(x for x in (r['building'], r['civilization'], r['notes']) if x)})" if r['building'] or r['civilization'] or r['notes'] else '') for r in g) + '.'
        a += ' IDs differ between game versions, so check again for older ones.'
        add(kind, path, pick([f'What is the {thing} ID of {name} in Definitive Edition?', f'I need the DE {thing} ID for {name}.',
                       f'{name.lower()} {thing} id?', f'whats the {thing} id for {name.lower()} in de', f"Quick one: {name}, {thing} ID, DE?", f"hey can u tell me the number for {name.lower()} ({thing}, DE)",
                       f"What number do I type for {name} in DE? The {thing} one, please."], i), a)


def version_traps():
    src = 'knowledge/units/objects.csv'; by = collections.defaultdict(list)
    for r in chk.table_rows(src):
        if r['game_mode'] == 'standard': by[r['id']].append(r)
    for k, g in by.items():
        if len({r['name'] for r in g}) < 2: continue
        versions = [v for r in g for v in r['versions'].split()]
        if len(versions) != len(set(versions)): continue       # contradictory within one version
        add('version_trap', src, f'Which unit is object ID {k}?', 'It depends on the game version. ' + ' '.join(
            f"In {', '.join(r['versions'].split())} it is {r['name']}." for r in g) + ' Tell me which version you are modding before I use this number.')


def res(o, n, lo, hi, extra=''):
    return (f'create_object {o} {{\n  number_of_objects {n}\n  set_tight_grouping\n  set_gaia_object_only\n  set_place_for_every_player\n'
            f'  min_distance_to_players {lo}\n  max_distance_to_players {hi}\n  set_circular_placement\n  min_distance_group_placement 3\n{extra}}}\n')


START = '''<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
'''
# The voice rules are in training/README.md: one flourish, plain steps, no doubt hidden. Order: open, lake, islands, team islands, coast; flat, then hilly.
OPENERS = [
    ('Salve! Open ground, then, where a commander has nowhere to hide. Here is the complete script.', 'Salve! Open ground, with hills for those wise enough to take them first. Here is the complete script.'),
    ('A lake at the heart of the map: every road must bend around it. Here is the complete script.', 'Water in the middle and high ground about it, a natural amphitheatre. Here is the complete script.'),
    ('To each player an island, and to the bold a fleet. Here is the complete script.', 'Islands with hills, so that each shore has its watchtower. Here is the complete script.'),
    ('Allies on common soil, with the sea as their wall. Here is the complete script.', 'Allies on common soil, with hills behind them and the sea before. Here is the complete script.'),
    ('One continent with the sea all around, much as we Romans liked to picture the world. Here is the complete script.', 'One continent, ringed by sea and roughened by hills. Here is the complete script.')]
CLOSERS = [' *Vale!*', '', ' Measure twice, build once.', '', ' *Festina lente*: make haste slowly.', '', '']
UNTESTED = 'This has passed a structure check only. Generate it in the scenario editor before relying on it.'


def writing():
    src = 'template, checked by scripts/check_rms.py'
    words = {'GOLD': 'gold mines', 'STONE': 'stone mines', 'FORAGE': 'forage bushes'}
    for i, (o, n, lo, hi) in enumerate((o, n, lo, lo + 5) for o in words for n in (4, 5, 7) for lo in (10, 16)):
        add('write_block', src, pick([f'Give every player a group of {n} {words[o]}, {lo} to {hi} tiles from the town center.',
            f'Write the RMS for {n} {words[o]} per player between {lo} and {hi} tiles away.', f'need {n} {words[o]} for each player, like {lo}-{hi} tiles from their tc',
            f'how do i give everyone {n} {words[o]}? not too close, {lo} to {hi} tiles'], i),
            script('<OBJECTS_GENERATION>\n' + res(o, n, lo, hi)) + f'\n`set_gaia_object_only` keeps the {words[o]} neutral, and `set_place_for_every_player` repeats the group for each player.')
    grounds = [('GRASS', 'grassy', 'PINE_FOREST', 'pine'), ('DESERT', 'desert', 'PALM_DESERT', 'palm'), ('DIRT', 'dry', 'FOREST', 'oak')]
    for g, look, f, tree in grounds:
        shapes = {
            f'an open {look} land map with {tree} woods': (g, f'create_player_lands {{\n  terrain_type {g}\n  land_percent 40\n  base_size 9\n  circle_radius 36\n}}\n', ''),
            f'a {look} map with a lake in the middle and {tree} woods': (g, f'create_player_lands {{\n  terrain_type {g}\n  land_percent 40\n  base_size 9\n  circle_radius 38\n}}\ncreate_land {{\n  terrain_type WATER\n  land_percent 10\n  land_position 50 50\n}}\n', 'The lake is a non-player land placed at 50 50, the centre of the map.'),
            f'a {look} islands map, one island per player, with {tree} woods': ('WATER', f'create_player_lands {{\n  terrain_type {g}\n  land_percent 50\n  base_size 9\n  other_zone_avoidance_distance 9\n}}\n', 'Each player land has its own zone by default, so `other_zone_avoidance_distance 9` keeps the islands apart.'),
            f'a {look} team islands map with {tree} woods': ('WATER', f'create_player_lands {{\n  terrain_type {g}\n  land_percent 60\n  base_size 9\n  set_zone_by_team\n  other_zone_avoidance_distance 10\n}}\n', '`set_zone_by_team` lets allied lands join, while other teams stay 10 tiles away.'),
            f'a {look} coastal map with one shared continent, sea around it and {tree} woods': ('WATER', f'create_player_lands {{\n  terrain_type {g}\n  land_percent 65\n  base_size 9\n  zone 1\n  left_border 8\n  right_border 8\n  top_border 8\n  bottom_border 8\n}}\n', 'All lands share zone 1, so they may join, and the borders leave sea at the edges.')}
        for shape, (want, (b, land, why)) in enumerate(shapes.items()):
            for hills in (False, True):
                s = f'<PLAYER_SETUP>\nrandom_placement\n\n<LAND_GENERATION>\nbase_terrain {b}\n{land}\n'
                if hills: s += f'<ELEVATION_GENERATION>\ncreate_elevation 4 {{\n  base_terrain {g}\n  number_of_tiles 800\n  number_of_clumps 10\n  set_scale_by_groups\n  enable_balanced_elevation\n}}\n\n'
                s += (f'<TERRAIN_GENERATION>\ncreate_terrain {f} {{\n  base_terrain {g}\n  land_percent 10\n  number_of_clumps 12\n  set_scale_by_groups\n  spacing_to_other_terrain_types 4\n  set_avoid_player_start_areas 11\n}}\n\n'
                      + START + res('FORAGE', 6, 10, 14) + res('GOLD', 7, 11, 16) + res('STONE', 5, 13, 19)
                      + 'create_object SHEEP {\n  number_of_objects 4\n  set_loose_grouping\n  set_gaia_object_only\n  set_place_for_every_player\n  min_distance_to_players 7\n  max_distance_to_players 9\n}\ncreate_object RELIC {\n  number_of_objects 5\n  min_distance_to_players 22\n  temp_min_distance_group_placement 18\n}\n')
                add('write_map', src, pick([f"Make me {want}{', plus hills' if hills else ''}. Definitive Edition.",
                    f"can u make {want}{' and hills' if hills else ''}? for DE", f"Me and some friends want to play {want}{', with hills' if hills else ''}. We're on DE. Could you write it?",
                    f"i want {want}{' with hills too' if hills else ''} (DE)", f"Hello! Would you write {want}{', with a few hills' if hills else ''}, for Definitive Edition? Thank you!"], len(OUT)), ' '.join(x for x in (OPENERS[shape][hills], why) if x) + '\n' + script(s) + '\n' + UNTESTED + CLOSERS[(grounds.index((g, look, f, tree)) * 2 + shape + 5 * hills) % len(CLOSERS)])


def fixing():
    src = 'broken on purpose; fault confirmed by scripts/check_rms.py'
    goods = []
    for o, n, lo in (('GOLD', 7, 10), ('STONE', 5, 12), ('FORAGE', 6, 10), ('GOLD', 4, 18)):
        goods.append('<OBJECTS_GENERATION>\nif REGICIDE\n  create_object KING {\n    set_place_for_every_player\n  }\nendif\n' + res(o, n, lo, lo + 5))
    for t, p in (('GRASS', 30), ('DESERT', 45), ('DIRT', 60)):
        goods.append(f'<LAND_GENERATION>\nif TINY_MAP\n  base_terrain WATER\nelse\n  base_terrain {t}\nendif\ncreate_player_lands {{\n  terrain_type {t}\n  land_percent {p}\n  base_size 9\n}}\n')
    drop = lambda s, x: s[:s.rindex(x)] + s[s.rindex(x) + len(x):]
    faults = [
        ('error', lambda s: drop(s, '}'), 'The last block was never closed. I added the missing `}`.'),
        ('error', lambda s: drop(s, 'endif\n'), 'The `if` had no `endif`, so the condition never ended. I added it.'),
        ('unknown', lambda s: '#import land_resources.inc\n' + s, '`#import` is not a map-script command, so I removed that line. The real include commands are `#include_drs` and `#includeXS`.'),
        ('misplaced', lambda s: s.replace('<OBJECTS_GENERATION>', '<TERRAIN_GENERATION>').replace('<LAND_GENERATION>', '<ELEVATION_GENERATION>'), None),
        ('argument', lambda s: re.sub(r'(min_distance_to_players|land_percent) \d+', r'\1', s), None)]
    for i, good in enumerate(goods):
        for level, harm, why in faults:
            bad = harm(good)
            if level not in {f[0] for f in verdict(bad)}: sys.exit(f'Fault not detected: {level}\n{bad}')
            sec = re.search(r'<\w+>', good).group()
            m = re.search(r'(min_distance_to_players|land_percent) (\d+)', good)
            w = why or (f'The commands were under the wrong heading. They belong in `{sec}`.' if level == 'misplaced'
                        else f'`{m[1]}` was missing its number. I used {m[2]}; change it if you had another value in mind.')
            add('fix_script', src, pick(['What is wrong with this script?', 'My map script misbehaves. Please fix it.', 'Find the mistake:', 'why wont this work', 'help, the map is broken and i cant see why', 'Been staring at this for an hour. What did I do wrong?'], i + len(OUT)) + f'\n```\n{bad.strip()}\n```', w + '\n' + script(good))


commands(); strategic_numbers(); ai_commands()
ids('knowledge/units/objects.csv', 'object', 'unit_id', 250); ids('knowledge/technologies/technologies.csv', 'technology', 'technology_id', 150)
version_traps(); writing(); fixing()
qs = collections.Counter(q for _, _, q, _ in OUT)
if max(qs.values()) > 1: sys.exit(f'Repeated questions: {[q for q, n in qs.items() if n > 1][:5]}')
(ROOT / 'training').mkdir(exist_ok=True)
with open(ROOT / 'training/vitruvius_v1.jsonl', 'w', encoding='utf-8') as f:
    for _, _, q, a in OUT:
        f.write(json.dumps({'contents': [{'role': 'user', 'parts': [{'text': q}]}, {'role': 'model', 'parts': [{'text': a}]}]}, ensure_ascii=False) + '\n')
with open(ROOT / 'training/vitruvius_v1_sources.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'kind', 'source']); w.writerows((i, k, s) for i, (k, s, _, _) in enumerate(OUT, 1))
print(len(OUT), 'exercises', dict(collections.Counter(k for k, *_ in OUT)))
