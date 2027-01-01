"""Build training/guide_v1.jsonl and exam/guide.jsonl from Zetnus's Definitive Random Map Scripting Guide, read from the first page to the last.

    python3 scripts/guide_lessons.py                       build both
    python3 scripts/guide_lessons.py mark answers.jsonl    one {"id": ..., "answer": ...} on each line
    GUIDE=guide.txt python3 scripts/guide_lessons.py       the same, and look for every lesson's source in the guide itself

Four parts: facts (scripts/guide_facts.txt, our words, each under a few words of the guide that bear it out), sums (worked here, by the guide's rules),
broken scripts with their cure, and wishes in plain words for the commands he has seldom seen. The guide is not copied into this repository; it is at https://docs.google.com/document/d/1jnhZXoeL9mkRUJxcGlKnO98fIwFKStP_OBozpr0CHXo
Nothing here was played in the game."""
import json, math, os, random, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import doctor, exam, library

rng = random.Random(127)
rms = lambda code: f'```rms\n{code.strip()}\n```'
n = lambda x: f'{x:,}'
flat = lambda s: re.sub(r'\s+', ' ', s.replace('\\n', ' '))


def facts():
    """[(words of the guide, question, answer)]"""
    out = []
    for part in re.split(r'^@ ', (ROOT / 'scripts/guide_facts.txt').read_text(encoding='utf-8'), flags=re.M)[1:]:
        anchor, rest = part.split('\n', 1); asks, answer = rest.split('\n= ', 1) if '\n= ' in rest else (None, None); assert asks, anchor
        out += [(anchor, q.removeprefix('? ').strip(), answer.strip()) for q in asks.split('\n')]
    return out


# ---------------------------------------------------------------- sums. SIZES: the lobby's name, the old label, the new label, the side
SIZES = [('Miniature', None, 'MAPSIZE_MINI', 80), ('Tiny', 'TINY_MAP', 'MAPSIZE_TINY', 120), ('Small', 'SMALL_MAP', 'MAPSIZE_SMALL', 144), ('Medium', 'MEDIUM_MAP', 'MAPSIZE_MEDIUM', 168), ('Normal', 'LARGE_MAP', 'MAPSIZE_NORMAL', 200),
         ('Large', 'HUGE_MAP', 'MAPSIZE_LARGE', 220), ('Huge', 'GIGANTIC_MAP', 'MAPSIZE_HUGE', 240), ('Giant', None, 'MAPSIZE_GIANT', 252), ('Massive', None, 'MAPSIZE_MASSIVE', 276), ('Enormous', None, 'MAPSIZE_ENORMOUS', 300),
         ('Colossal', None, 'MAPSIZE_COLOSSAL', 320), ('Incredible', None, 'MAPSIZE_INCREDIBLE', 360), ('Monstrous', None, 'MAPSIZE_MONSTROUS', 400), ('Ludicrous', 'LUDIKRIS_MAP', 'MAPSIZE_LUDICROUS', 480)]
USUAL = [s for s in SIZES if s[1] and s[3] < 480]
ratio = lambda side: round(side * side / 10000, 1)

def sums():
    out = []; add = lambda q, a: out.append((q, a))
    for name, old, new, side in SIZES:
        add(f'How many tiles wide is a {name} map, and what is it called in a script?', f'{side} by {side} tiles, {n(side * side)} in all. ' + (f'The labels are `{old}`, the old one, and `{new}`.' if old else f'Its only label is `{new}`, and it appears in the lobby only with the launch option MORE_MAP_SIZES.'))
        if old: add(f'Which size in the lobby is `{old}`?', f'{name}, {side} tiles on each side.' + (' The old labels run one step ahead of the lobby here, so do not trust the sound of the word.' if name in ('Normal', 'Large', 'Huge') else ''))
        add(f'What must I multiply by when something scales with the map on {name}?', f'By about {ratio(side)}. The measure is a map of 100 by 100, which has 10,000 tiles, and {name} has {n(side * side)}.')
        add(f'Where is the middle of a {name} map in tiles?', f'At {side // 2} {side // 2}, for the map is {side} tiles wide. In hundredths, as `land_position` wants it, the middle is 50 50 on every map.')
    for b in (2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 15):
        w = 2 * b + 1; add(rng.choice((f'How many tiles does a land with base_size {b} start with?', f'base_size {b}: how big is the square?', f'I want to know how large the base of a land is at base_size {b}.')), f'{w} by {w}, so {w * w} tiles: {b} to each side of the middle tile, and the middle itself.')
    for b, t in ((3, 100), (5, 300), (8, 400), (10, 600), (12, 250), (13, 900), (7, 500), (9, 0)):
        w = (2 * b + 1) ** 2; add(f'How large does a land become with base_size {b} and number_of_tiles {t}?', f'{n(w + t)} tiles: the base of {n(w)} and {n(t)} more.' + (f' With `behavior_version 1` the base is counted in, and the land has {n(max(t, w))}' + ('.' if t >= w else ', since it cannot be smaller than its base.')))
        add(f'I am adding behavior_version 1 to an old map. The land has base_size {b} and number_of_tiles {t}. What must I write to keep its size?', f'`number_of_tiles {t + w}`. The base of {2 * b + 1} by {2 * b + 1} is {n(w)} tiles, which used to come on top and is now included. {n(t)} + {n(w)} = {n(t + w)}.')
    for pc, players, s in ((60, 4, USUAL[2]), (80, 8, USUAL[4]), (40, 2, USUAL[0]), (48, 6, USUAL[3]), (30, 3, USUAL[1]), (100, 8, USUAL[5]), (36, 2, USUAL[0]), (56, 8, USUAL[4])):
        each = pc / players; add(rng.choice((f'My create_player_lands has land_percent {pc}. How much does each of {players} players get on a {s[0]} map?', f'{players} players, {s[0]} map, land_percent {pc} for the player lands. How big is one player\'s land?')), f'{each:g}% of the map, about {n(round(s[3] ** 2 * each / 100))} tiles. The {pc}% are shared among the {players}, and {s[0]} has {n(s[3] ** 2)} tiles. Borders and neighbours may leave less.')
    for clumps, tiles, s, what in ((6, 600, USUAL[2], 'lakes'), (10, 1500, USUAL[3], 'forests'), (4, 400, USUAL[1], 'lakes'), (12, 1800, USUAL[4], 'forests'), (8, 1000, USUAL[0], 'forests'), (15, 900, USUAL[5], 'patches of dirt')):
        k = ratio(s[3]); base = f'number_of_clumps {clumps} and number_of_tiles {tiles}'
        add(f'How many {what} do I get on {s[0]} with {base}, scaled by groups?', f'About {math.floor(clumps * k)}, of some {round(tiles / clumps)} tiles each. {s[0]} is {k} times the measure of 100 by 100, and for terrains `set_scale_by_groups` multiplies both the number and the tiles: {clumps} × {k} = {clumps * k:g}, and {n(tiles)} × {k} = {n(round(tiles * k))} tiles in all.')
        add(f'I have {base} with set_scale_by_size for my {what}. What does a {s[0]} map get?', f'{clumps} of them, as written, and each larger: {n(tiles)} × {k} = {n(round(tiles * k))} tiles, divided by {clumps}, is about {round(tiles * k / clumps)} each.')
        add(f'I use {base} with set_scale_by_groups in create_elevation on {s[0]}. What comes out?', f'About {math.floor(clumps * k)} hills, but still only {n(tiles)} tiles for all of them, so about {round(tiles / math.floor(clumps * k))} for each. For hills `set_scale_by_groups` raises the number and not the tiles. With `set_scale_by_size` it would be {clumps} hills on {n(round(tiles * k))} tiles.')
    for g, each, s, what in ((3, 4, USUAL[2], 'GOLD'), (2, 1, USUAL[3], 'WOLF'), (5, 3, USUAL[1], 'STONE'), (4, 1, USUAL[4], 'HAWK'), (30, 1, USUAL[0], 'OAKTREE'), (2, 2, USUAL[5], 'DEER')):
        k = ratio(s[3]); grouped = each > 1
        add(f'How many {what} will a {s[0]} map have with ' + (f'number_of_groups {g}, number_of_objects {each}' if grouped else f'number_of_objects {g}') + ' and set_scaling_to_map_size?', (f'About {math.floor(g * k)} groups of {each}, so near {math.floor(g * k) * each}. Only the groups are multiplied: {g} × {k} = {g * k:g}.' if grouped else f'About {math.floor(g * k)}. Without groups the objects themselves are multiplied: {g} × {k} = {g * k:g}.') + ' It can be fewer if they do not all find room.')
    for v, var in ((5, 2), (7, 3), (4, 1), (8, 4), (3, 3), (6, 3), (10, 2), (2, 3)):
        lo, hi = max(1, v - var), v + var - 1; add(f'What are the least and the most objects with number_of_objects {v} and group_variance {var}?', f'{lo} and {hi}. Downwards the whole variation counts' + (', though never below one' if v - var < 1 else '') + f'; upwards it is one less, so {v} + {var} - 1 = {hi}.')
    for l in (3, 4, 6, 7, 8, 10, 12): add(f'How long is a cliff of length {l}?', f'{3 * l + 3} tiles. Length 3 is 12 tiles, and each further piece adds 3. It may be shorter if it runs out of space.')
    for a, b in ((3, 5), (6, 9), (4, 11), (5, 8), (10, 10), (7, 13)): add(f'min_number_of_cliffs {a}, max_number_of_cliffs {b}. How many cliffs can appear?', f'Exactly {a}, since both are the same.' if a == b else f'{a} to {b - 1}' + ('' if b - a > 2 else f', that is {a} or {b - 1}') + f'. The upper number itself is never drawn. If you want {b} to be possible, write {b + 1}.')
    for t in (3, 5, 6, 9, 10, 12): u = math.ceil(t / 3); add(f'I want cliffs to stay at least {t} tiles from water. What number?', f'`min_terrain_distance {u}`. It is counted in pieces of cliff, and each is 3 tiles: {u} × 3 = {u * 3}.' + (' There is nothing between, so you get a little more than you asked.' if u * 3 > t else ''))
    for r in (0, 1, 2, 3, 4, 5): add(f'How wide is a path with terrain_size GRASS {r} 0?', f'{2 * r + 1} tile' + ('s' if r else '') + ('.' if not r else f': the tile that the path runs over, and {r} on each side.'))
    for r, v in ((3, 1), (2, 2), (4, 2), (1, 2), (5, 1)): add(f'What does terrain_size WATER {r} {v} do to the width?', f'For every tile of the way the radius is drawn between {r - v} and {r + v}, so the width goes from ' + (f'{2 * (r - v) + 1} to {2 * (r + v) + 1} tiles. It looks natural.' if r >= v else f'nothing to {2 * (r + v) + 1} tiles. Below zero nothing is replaced, so the crossing will have gaps. Keep the second number no larger than the first.'))
    for r in (1, 2, 3, 4, 5): w = 2 * r + 1; add(f'How many objects fit into a group with group_placement_radius {r}?', f'At most {w * w}, for the group has {w} by {w} tiles and each object takes one. Whatever goes beyond that is not placed.')
    for side_i, x, y in ((1, 25, 75), (2, 50, 20), (3, 30, 30), (4, 80, 50), (5, 10, 90), (0, 50, 50)):
        s = USUAL[side_i]; f = lambda p: round(s[3] * p / 100); add(f'On a {s[0]} map, which tile is land_position {x} {y}?', f'About tile {f(x)} {f(y)}: {x}% and {y}% of {s[3]}.')
    for (x, y), side in (((20, 20), 'west, on the left'), ((80, 20), 'north, at the top'), ((80, 80), 'east, on the right'), ((20, 80), 'south, at the bottom')):
        add(f'Where on my screen is land_position {x} {y}?', f'In the {side}. 0 0 is the west corner, 99 0 north, 99 99 east, 0 99 south.')
        add(f'I want a lake near the {side.split(",")[0]} corner. What position?', f'`land_position {x} {y}`, for example:\n\n' + rms(f'<LAND_GENERATION>\ncreate_land {{\n  terrain_type WATER\n  land_percent 4\n  land_position {x} {y}\n}}'))
    for a, b in ((1, 2), (3, 5), (2, 7), (4, 8), (1, 6)): add(f'How do I connect only player {a} with player {b}?', f'By their zones. Lands of `create_player_lands` have the number of the player less 10, so {a - 10} and {b - 10}:\n\n' + rms(f'<CONNECTION_GENERATION>\ncreate_connect_land_zones {a - 10} {b - 10} {{\n  replace_terrain GRASS ROAD\n  replace_terrain WATER SHALLOW\n}}') + '\n\nThis is for Definitive Edition, and it holds only if you gave those lands no `zone` yourself.')
    for ps in ((30, 30, 20), (50, 25), (20, 20, 20, 20), (10, 15, 40), (33, 33, 33), (60, 40)):
        t = sum(ps); said = ', '.join(map(str, ps[:-1])) + f' and {ps[-1]}'
        add(f'I have percent_chance {said} in one block. Is something always chosen?', (f'Yes. They make {t}, and that is enough; the hundredth part is never drawn.' if t >= 99 else f'No. They make {t}, so in about {100 - t} games of a hundred nothing is chosen. Raise them to 99 or 100, or write an `else` for the case where no flag was raised.'))
    for e in ((2, '+', 3, '*', 4), (10, '-', 4, '/', 2), (6, '*', 5, '+', 1), (100, '/', 4, '-', 5), (8, '+', 8, '/', 4), (3, '*', 4, '-', 2), (20, '-', 5, '*', 2), (1, '+', 1, '*', 50)):
        a, o1, b, o2, c = e; f = {'+': lambda x, y: x + y, '-': lambda x, y: x - y, '*': lambda x, y: x * y, '/': lambda x, y: x / y}
        got = f[o2](f[o1](a, b), c); school = eval(f'{a}{o1}{b}{o2}{c}'); add(f'What does `({a} {o1} {b} {o2} {c})` give in a map script?', f'{got:g}. The game goes from left to right: {a} {o1} {b} is {f[o1](a, b):g}, and then {o2} {c} makes {got:g}.' + (f' At school it would be {school:g}.' if school != got else ' Here school would say the same.'))
    for side, div in ((USUAL[1], 4), (USUAL[2], 12), (USUAL[3], 10), (USUAL[4], 20)): add(f'With `#const SIDE {side[3]}`, what is `(SIDE / {div})`?', f'{side[3] / div:g}. A word that wants whole numbers rounds it, if there is anything to round.' if side[3] % div else f'{side[3] // div}.')
    for d in (10, 15, 20, 25, 30): add(f'min_distance_to_players {d}: how far away can the object really be at the corner of that square?', f'About {round(d * math.sqrt(2))} tiles. The distance is a square, and its corners lie farther out than its sides. With `set_circular_placement` it is {d} in every direction.')
    return out


# ---------------------------------------------------------------- scripts that go wrong in silence, each with the reason and the cure
def objects(name, n_, near, far, more='', whose='  set_gaia_object_only\n'):
    return f'<OBJECTS_GENERATION>\ncreate_object {name} {{\n  number_of_objects {n_}\n{whose}  set_place_for_every_player\n  min_distance_to_players {near}\n  max_distance_to_players {far}\n{more}}}'
def land(more, kind='DIRT'): return f'<LAND_GENERATION>\ncreate_land {{\n  terrain_type {kind}\n{more}}}'
def grow(kind, more, base='GRASS'): return f'<TERRAIN_GENERATION>\ncreate_terrain {kind} {{\n  base_terrain {base}\n{more}}}'

def wounds():
    """[(question with the script, what is wrong, the script made whole)]"""
    out = []; add = lambda ask, bad, why, good: out.append((ask + '\n' + rms(bad), why + '\n\n' + rms(good)))
    for t, h, xy in (('DIRT', 3, '50 50'), ('GRASS2', 5, '30 70'), ('DESERT', 2, '70 30'), ('PALM_DESERT', 4, '50 20')):
        b = f'  land_percent 6\n  land_position {xy}\n  base_elevation {h}\n'; add(rng.choice(('This land stays flat.', 'base_elevation has no effect, why?', 'Why isn\'t my plateau raised?')), land(b, t), '`base_elevation` needs the section `<ELEVATION_GENERATION>`, even an empty one.', land(b, t) + '\n\n<ELEVATION_GENERATION>')
    for p, xy, i in ((1, '20 50', 7), (2, '80 50', 12), (3, '50 20', 21)):
        h = '<PLAYER_SETUP>\ndirect_placement\n\n'; rest = f'  land_percent 5\n  land_position {xy}\n'
        add(rng.choice((f'Nothing is placed on land {i}.', f'place_on_specific_land_id {i} finds no land')), h + land(f'{rest}  land_id {i}\n  assign_to_player {p}\n'), '`assign_to_player` wipes the number away if it comes later. Write `land_id` below it.', h + land(f'{rest}  assign_to_player {p}\n  land_id {i}\n'))
        add(rng.choice((f'Player {p} does not stand where I put them.', 'the land ignores my land_position')), land(f'{rest}  assign_to_player {p}\n'), 'A player\'s land goes to the circle unless you write `direct_placement`. Then your position counts, and each of the other players needs such a land too.', h + land(f'{rest}  assign_to_player {p}\n'))
    for o, k, a, b in (('GOLD', 7, 12, 16), ('STONE', 5, 14, 20), ('FORAGE', 6, 10, 12), ('BOAR', 1, 16, 22)):
        tight = '' if o == 'BOAR' else '  set_tight_grouping\n'; add(rng.choice((f'No {o} next to any player.', f'the players get no {o}, why')), objects(o, k, a, b, tight, ''), f'{o} cannot belong to a player. Say that it is Gaia\'s, and each player receives theirs.', objects(o, k, a, b, tight))
        add(rng.choice((f'{o} never appears with this.', f'This block places no {o}.')), objects(o, k, b, a, tight), f'The distances are turned round: at least {b} and at most {a} leaves no tile. Exchange them.', objects(o, k, a, b, tight))
    for o, d, k in (('RELIC', 40, 5), ('RELIC', 35, 7), ('GOLD', 38, 6)):
        f = lambda w: f'<OBJECTS_GENERATION>\ncreate_object {o} {{\n  number_of_objects {k}\n  set_gaia_object_only\n  min_distance_to_players 25\n  {w} {d}\n}}\ncreate_object STONE {{\n  number_of_groups 6\n  number_of_objects 3\n  set_tight_grouping\n  set_gaia_object_only\n  min_distance_to_players 30\n}}'
        add(rng.choice((f'Since I spread out the {o} objects, the stone is missing.', f'stone disappears after the {o} block')), f('min_distance_group_placement'), f'`min_distance_group_placement {d}` binds everything that comes after it, so the stone must also stay {d} tiles away and finds no room. The form with `temp_` ends with its block.', f('temp_min_distance_group_placement'))
    for f, l, c in (('FOREST', 20, 30), ('PINE_FOREST', 14, 24), ('PALM_DESERT', 12, 18), ('BAMBOO', 16, 40)):
        add(rng.choice(('I wanted many woods and got a single one.', 'one huge forest instead of several')), grow(f, f'  land_percent {l}\n  spacing_to_other_terrain_types 3\n'), 'Without `number_of_clumps` there is only one clump, and it takes all the tiles. Divide them:', grow(f, f'  land_percent {l}\n  number_of_clumps {c}\n  spacing_to_other_terrain_types 3\n'))
        add(rng.choice(('My towns are full of trees at the start.', 'forest grows under the town center')), grow(f, f'  land_percent {l}\n  number_of_clumps {c}\n'), 'Nothing keeps the trees away from the players. `set_avoid_player_start_areas` does; the number is the distance in tiles and is read by Definitive Edition only.', grow(f, f'  land_percent {l}\n  number_of_clumps {c}\n  set_avoid_player_start_areas 15\n'))
    for t, d in (('DESERT', 2), ('DIRT', 1), ('SNOW', 3)):
        b = f'  land_percent 100\n  number_of_clumps 9320\n'; add(rng.choice((f'{t} still covers the slopes.', 'set_flat_terrain_only does nothing')), grow(t, b + '  set_flat_terrain_only\n'), '`set_flat_terrain_only` takes its distance from `spacing_to_other_terrain_types`, and without one it does nothing.', grow(t, b + f'  spacing_to_other_terrain_types {d}\n  set_flat_terrain_only\n'))
    for new, t, k in (('FOREST', 18, 30), ('DIRT', 10, 60)):
        add(f'The {new} should stay 5 tiles from the water, but it comes as single tiles.', grow(new, f'  land_percent {t}\n  number_of_clumps {k}\n  spacing_to_specific_terrain WATER 5\n  spacing_to_specific_terrain {new} 5\n'), f'It is told to avoid itself: each tile of {new} flees from the one before. Strike that line out.', grow(new, f'  land_percent {t}\n  number_of_clumps {k}\n  spacing_to_specific_terrain WATER 5\n'))
    for f, to in (('FOREST', 'LEAVES'), ('PINE_FOREST', 'LEAVES'), ('BAMBOO', 'DIRT2')):
        c = f'<CONNECTION_GENERATION>\ncreate_connect_all_players_land {{\n  replace_terrain GRASS ROAD\n'; add(f'My road stops at the {f} trees and goes on behind them.', c + '}', f'The way does pass through the forest, but only what you name is changed. Name {f} too, and the trees give way.', c + f'  replace_terrain {f} {to}\n  terrain_size {f} 2 0\n}}')
        add(f'I made {f} free for my roads with cost 0, and now there are none.', c + f'  replace_terrain {f} {to}\n  terrain_cost {f} 0\n}}', '0 does not mean free but forbidden. Where every way leads through the forest, no road is built at all. 1 is the cheapest, and a higher number makes the road prefer a detour.', c + f'  replace_terrain {f} {to}\n  terrain_cost GRASS 1\n  terrain_cost {f} 7\n}}')
    for r, v in ((1, 3), (2, 4), (1, 2)):
        f = lambda a, b: f'<CONNECTION_GENERATION>\ncreate_connect_all_lands {{\n  replace_terrain WATER SHALLOW\n  terrain_size WATER {a} {b}\n}}'; add(rng.choice(('The crossing has holes, units can\'t get over.', 'my shallows are interrupted in places')), f(r, v), f'The variation is greater than the radius: {r} - {v} is below zero, and there nothing is replaced. Turn the two round.', f(v, r))
    c = '<CONNECTION_GENERATION>\n'; gap = 'create_connect_all_players_land {\n  replace_terrain FOREST LEAVES\n  terrain_size FOREST 6 0\n}\n'; road = 'create_connect_all_players_land {\n  replace_terrain LEAVES ROAD\n  terrain_size LEAVES 1 0\n}'
    add('The gap in the forest is there, but the road inside it is missing in DE.', c + gap + road, 'In Definitive Edition each connection sees the ground as it was before the first, so the second finds no leaves. `accumulate_connections` lets it build on the first.', c + 'accumulate_connections\n' + gap + road)
    for o, far in (('GOLD', 40), ('WOLF', 50)):
        f = lambda m: f'<OBJECTS_GENERATION>\ncreate_object {o} {{\n  number_of_groups 8\n  number_of_objects 3\n  set_loose_grouping\n  set_gaia_object_only\n  min_distance_to_players 25\n{m}}}'; add(f'Neutral {o} should lie between 25 and {far} tiles from the towns, but it is everywhere.', f(f'  max_distance_to_players {far}\n'), 'Without `set_place_for_every_player` the greatest distance has no meaning: there is no one town to measure from. Place it for each player.', f(f'  set_place_for_every_player\n  max_distance_to_players {far}\n'))
    for w, d in (('WALL', 15), ('PALISADE_WALL', 20), ('FORTIFIED_WALL', 18)):
        tc = 'create_object TOWN_CENTER {\n  set_place_for_every_player\n  max_distance_to_players 0\n}'; f = lambda m: f'create_object {w} {{\n  set_place_for_every_player\n  min_distance_to_players {d}\n{m}}}'; full = f(f'  max_distance_to_players {d}\n'); O = '<OBJECTS_GENERATION>\n'
        add(rng.choice(('There are no walls at all.', 'walls dont show up')), O + tc + '\n' + f(''), f'Walls need both distances. Set them equal and the wall stands in a square of {d}, with its gates.', O + tc + '\n' + full)
        add('The walls stand around the middle of the map.', O + full + '\n' + tc, 'The walls come first, so there is nothing yet to build around. Place the Town Center before them.', O + tc + '\n' + full)
    f = lambda m: '<OBJECTS_GENERATION>\ncreate_object HOUSE {\n  number_of_objects 4\n' + m + '  set_place_for_every_player\n  min_distance_to_players 8\n  max_distance_to_players 14\n}'
    add('The players should start with four houses, and none is there.', f('  set_tight_grouping\n'), 'Tight means on neighbouring tiles, and a house is wider than a tile. Let them stand loosely:', f('  set_loose_grouping\n  group_placement_radius 5\n'))
    for a in ('SHEEP', 'VILLAGER'):
        f = lambda m: f'<OBJECTS_GENERATION>\ncreate_object {a} {{\n  number_of_objects 20\n  set_place_for_every_player\n  max_distance_to_players 1\n{m}  force_placement\n}}'; add(f'I want 20 {a} on a few tiles, but only 9 come.', f('  set_loose_grouping\n'), '`set_loose_grouping` switches `force_placement` off, and then each tile holds only one. Without it they stand on top of each other.', f(''))
    for z in (1, 4):
        f = lambda m: f'<LAND_GENERATION>\nbase_terrain WATER\ncreate_player_lands {{\n  terrain_type GRASS\n  land_percent 50\n{m}  other_zone_avoidance_distance 8\n}}'; add(rng.choice(('Everyone should have an island of their own, but all are on one.', 'islands map but the land is all connected')), f(f'  zone {z}\n'), f'`zone {z}` puts all players into one zone, and lands of one zone grow together. Leave the line out, and each has a zone of its own.', f(''))
    for t, k in (('GRASS', 20), ('DIRT3', 14)):
        f = lambda m, kk: f'<ELEVATION_GENERATION>\ncreate_elevation 7 {{\n  base_terrain {t}\n  number_of_tiles {kk}\n  number_of_clumps {k}\n{m}}}'; add('I asked for hills of height 7 but they are only bumps, and most are in the south.', f('', 400), f'400 tiles for {k} hills make {400 // k} each, far too few for seven steps. Give them more ground, and put in `enable_balanced_elevation` against the leaning to the south.', f('  enable_balanced_elevation\n', k * 300))
    f = lambda m: f'<LAND_GENERATION>\ncreate_land {{\n  terrain_type WATER\n  land_percent 2\n  land_position {m}\n  land_id 4\n}}\n\n<OBJECTS_GENERATION>\ncreate_object SALMON {{\n  number_of_objects 3\n  set_gaia_object_only\n  place_on_specific_land_id 4\n}}'
    for xy, ok in (('100 50', '95 50'), ('50 99', '50 95'), ('100 100', '95 95')): add('The game crashes when this map is made.', f(xy), f'`land_position {xy}` lies at or beyond the edge. With objects placed on that land by its number, this brings the game down. Move it inside:', f(ok))
    f = lambda m: f'<OBJECTS_GENERATION>\ncreate_object CASTLE {{\n  number_of_objects 3\n  set_gaia_object_only\n{m}  min_distance_to_players 40\n}}'
    add('The neutral castles join whoever finds them.', f(''), 'That is the custom with everything of Gaia\'s. `set_gaia_unconvertible` keeps them hostile; it must stand below `set_gaia_object_only`. The editor does not show it, so test in a real game.', f('  set_gaia_unconvertible\n'))
    for t in ('GRASS', 'DIRT'):
        f = lambda s: f'<TERRAIN_GENERATION>\ncreate_terrain FOREST {{\n  base_terrain {t}\n  land_percent 15\n  number_of_clumps 12\n{s}}}'; add('My forests have both scalings, as in the official maps. Is that right?', f('  set_scale_by_size\n  set_scale_by_groups\n'), 'Only the last one counts, so the first is idle. For forests `set_scale_by_groups` is the right one: it gives more of them on a larger map.', f('  set_scale_by_groups\n'))
    f = lambda m: f'<OBJECTS_GENERATION>\ncreate_object GOLD {{\n  number_of_objects 4\n  set_tight_grouping\n  set_gaia_object_only\n  set_place_for_every_player\n  min_distance_to_players 18\n  find_closest\n{m}}}'
    add('The gold always lies in the same four directions from the town.', f(''), '`find_closest` measures in a circle and the distance in a square, so the nearest points are always the middles of its sides. Make the distance round and shuffle the tiles:', f('  set_circular_placement\n  enable_tile_shuffling\n'))
    return out


# ---------------------------------------------------------------- wishes in plain words, for the words of the guide that he has seldom seen at work
SMALL = {3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven'}
def wishes():
    """[(wish, block and a word on what is not plain in it)]. Every condition of the wish has its line, and no line is without a wish, but for what Gaia's things always need."""
    out = []; pick = rng.choice
    def add(wish, block, why): out.append((wish, rms(block) + '\n\n' + ' '.join(dict.fromkeys(w for w in why if w))))
    # for each player
    own = [('GOLD', 'gold mines', (4, 7), 12, 1), ('STONE', 'stone mines', (4, 5), 14, 1), ('FORAGE', 'berry bushes', (5, 6), 10, 1), ('DEER', 'deer', (3, 4), 15, 0), ('BOAR', 'boar', (1,), 16, 0), ('SHEEP', 'sheep', (4,), 8, 0), ('RELIC', 'relic', (1,), 24, 0)]
    extra = [(('with an open way to it from the town', 'never locked in behind trees'), 'require_path 1', '`require_path 1` asks for a mostly straight way from the town.'),
             (('at least {k} tiles from any cliff', 'not within {k} tiles of a cliff'), 'avoid_cliff_zone {k}', 'For cliffs take at least 2, since they are broader than one tile.'),
             (('{k} tiles clear of the woods', 'at least {k} tiles from any tree'), 'avoid_forest_zone {k}', ''),
             (('at least {m} tiles from the edge of the map',), 'min_distance_to_map_edge {m}', ''),
             (('only on ground that belongs to the player\'s own land, {k} tiles from its edge',), 'avoid_other_land_zones {k}', '`avoid_other_land_zones` holds it on the land; without the word it may lie beyond.'),
             (('on the side towards the middle of the map', 'facing the centre of the map'), 'find_closest_to_map_center', 'Of all allowed tiles `find_closest_to_map_center` takes the one nearest to the middle.'),
             (('on the safe side, towards the edge of the map', 'behind the town, seen from the middle'), 'find_closest_to_map_edge', '`find_closest_to_map_edge` draws it away from the enemy.')]
    for i in range(84):
        name, word, many, near, tight = own[i % len(own)]; k_ = pick(many); near += pick((0, 1, 2, 4)); far = near + pick((4, 5, 6, 8)); ring = i % 3 != 2
        two = rng.sample(extra[:5], 2) if i % 4 else [pick(extra[:4]), pick(extra[5:])]; k, m = pick((2, 3, 4)), pick((6, 8, 10, 12)); said = [pick(w).format(k=k, m=m) for w, *_ in two]; group = '' if k_ == 1 else '  set_tight_grouping\n' if tight else f'  set_loose_grouping\n  group_placement_radius {pick((3, 4))}\n'
        what = (f'one {word}' if k_ == 1 else f'{SMALL[k_]} {word}' + (' in one pile' if tight and name != 'FORAGE' else ' together')); dist = f'{near} to {far} tiles from the town' + (', measured in a circle' if ring else '')
        wish = pick((f'Give every player {what}, {dist}, {said[0]}, and {said[1]}.', f'I need a block: {what} for each player, {dist}. They should lie {said[0]} and {said[1]}.' if k_ > 1 else f'I need a block: {what} for each player, {dist}. It should lie {said[0]} and {said[1]}.', f'{what} per player, {dist}, {said[0]}, {said[1]}. how do I write that'))
        add(wish[0].upper() + wish[1:], f'<OBJECTS_GENERATION>\ncreate_object {name} {{\n  number_of_objects {k_}\n{group}  set_gaia_object_only\n  set_place_for_every_player\n  min_distance_to_players {near}\n  max_distance_to_players {far}\n' + ('  set_circular_placement\n' if ring else '') + ''.join(f'  {l.format(k=k, m=m)}\n' for _, l, _ in two) + '}',
            [w for *_, w in two] + (['`set_circular_placement` makes the distances a circle; otherwise they are a square.'] if ring and i % 2 else []) + (['In a tight group such distances are asked of its middle, so the outermost may lie a little nearer.'] if k_ > 1 and tight and any('avoid_' in l or '_edge {m}' in l for _, l, _ in two) else []))
    # belonging to nobody
    free = [('RELIC', 'relics', 1), ('GOLD', 'gold', 4), ('STONE', 'stone', 3), ('WOLF', 'wolves', 2), ('DEER', 'deer', 4)]
    for i in range(50):
        name, word, each = free[i % 5]; g, near, apart, k, m = pick((4, 5, 6, 8)), pick((25, 30, 35, 40)), pick((20, 26, 32, 38)), pick((2, 3, 4)), pick((5, 8, 10)); two = rng.sample(extra[1:4], 2) if i % 2 else [pick(extra[1:4])]; said = [pick(w).format(k=k, m=m) for w, *_ in two]; scale = i % 3 == 0
        group = f'  number_of_objects {g}\n' if each == 1 else f'  number_of_groups {g}\n  number_of_objects {each}\n' + ('  set_tight_grouping\n' if name in ('GOLD', 'STONE') else '  set_loose_grouping\n')
        what = f'{g} {word}' if each == 1 else f'{g} groups of {each} {word}'; more = ', more of them on larger maps' if scale else ''
        q = pick((f'Scatter {what} over the map{more}: {near} tiles or more from the players, {apart} from each other, {" and ".join(said)}.', f'I want {what}{more}. Nobody owns them. At least {near} tiles from every town and {apart} tiles apart, {" and ".join(said)}.'))
        if scale: q = q.replace(what, f'{what}, counted for a map of 100 by 100,').replace(',,', ',').replace(',:', ':').replace(',.', '.')
        add(q, f'<OBJECTS_GENERATION>\ncreate_object {name} {{\n{group}' + ('  set_scaling_to_map_size\n' if scale else '') + f'  set_gaia_object_only\n  min_distance_to_players {near}\n  temp_min_distance_group_placement {apart}\n' + ''.join(f'  {l.format(k=k, m=m)}\n' for _, l, _ in two) + '}',
            [f'`temp_min_distance_group_placement {apart}` ends with this block, so what comes later is not hindered.'] + [w for *_, w in two] + (['`set_scaling_to_map_size` multiplies the ' + ('relics.' if each == 1 else 'groups, not what is in each.')] if scale else []))
    # areas
    for i, (a, aw, o, ow, c, rad) in enumerate((('RELIC', 'relic', 'WOLF', 'wolves', 2, 4), ('GOLD', 'gold mine', 'WOLF', 'wolves', 3, 5), ('RELIC', 'relic', 'DEER', 'deer', 4, 6), ('STONE', 'stone mine', 'WOLF', 'wolves', 2, 6), ('GOLD', 'gold mine', 'DEER', 'deer', 3, 7), ('RELIC', 'relic', 'BOAR', 'boars', 1, 5))):
        no_, apart = 50 + i * 7, pick((30, 36, 40)); add(f'Put a {aw} on my map for each player, 28 to 40 tiles out, and {c} {ow if c > 1 else ow[:-1]} within {rad} tiles of it.',
            f'<OBJECTS_GENERATION>\ncreate_object {a} {{\n  number_of_objects 1\n  set_gaia_object_only\n  set_place_for_every_player\n  min_distance_to_players 28\n  max_distance_to_players 40\n  actor_area {no_}\n  actor_area_radius {rad}\n}}\ncreate_object {o} {{\n  number_of_objects {c}\n  set_gaia_object_only\n  set_place_for_every_player\n  actor_area_to_place_in {no_}\n}}', [f'The first block marks an area with the number {no_}, the second stays in it. Both must be placed for each player, or they do not find each other.'])
        add(f'Neutral {ow} everywhere, but none within {rad * 3} tiles of a {aw}.', f'<OBJECTS_GENERATION>\ncreate_object {a} {{\n  number_of_objects 5\n  set_gaia_object_only\n  min_distance_to_players 25\n  temp_min_distance_group_placement {apart}\n  actor_area {no_}\n  actor_area_radius {rad * 3}\n}}\ncreate_object {o} {{\n  number_of_objects 12\n  set_gaia_object_only\n  min_distance_to_players 30\n  avoid_actor_area {no_}\n}}', [f'Each {aw} carries an area of {rad * 3} tiles, and `avoid_actor_area` keeps out of all that bear the number {no_}. So the {aw}s must be placed first.'])
    for name, old, new, side in USUAL:
        rad = side // 6; c = side // 2; add(f'No relic within {rad} tiles of the centre on a {name} map, please.', f'<OBJECTS_GENERATION>\ncreate_actor_area {c} {c} 900 {rad}\ncreate_object RELIC {{\n  number_of_objects 5\n  set_gaia_object_only\n  min_distance_to_players 25\n  temp_min_distance_group_placement 30\n  avoid_actor_area 900\n}}', [f'The first two numbers are tiles, and the middle of {side} is {c}. Another size needs others, so write them with `if` when the map is played on several.'])
    # the ground
    for i, (f_, b_) in enumerate((('FOREST', 'GRASS'), ('PINE_FOREST', 'GRASS'), ('BAMBOO', 'GRASS2'), ('PALM_DESERT', 'DESERT'), ('FOREST', 'DIRT'), ('SNOW_FOREST', 'SNOW'), ('PINE_FOREST', 'DIRT3'), ('PALM_DESERT', 'DIRT'))):
        pc, cl, sp, wa, aw = pick((12, 15, 18, 22)), pick((16, 20, 28, 34)), pick((2, 3, 4)), pick((6, 7, 9)), pick((12, 14, 17, 20))
        add(f'Woods of {f_} on {b_}: {pc} percent of the map in {cl} pieces, {sp} tiles between them and other ground, {wa} from WATER, and {aw} from the towns.', grow(f_, f'  land_percent {pc}\n  number_of_clumps {cl}\n  spacing_to_other_terrain_types {sp}\n  spacing_to_specific_terrain WATER {wa}\n  set_avoid_player_start_areas {aw}\n', b_), ['`spacing_to_specific_terrain` is for the one ground that needs more room than the rest. Water must already be there when the woods are laid.'])
        lo, hi = pick(((1, 7), (3, 7), (4, 7), (5, 7), (0, 0), (1, 3))); cov = ('DIRT2', 'DIRT', 'GRASS3', 'DIRT2', 'GRASS2', 'GRASS_SNOW', 'GRASS2', 'DIRT3')[i]
        add((f'All {b_} that lies flat at height 0 should become {cov}.' if hi == 0 else f'Cover the {b_} with {cov} wherever the height is {lo} to {hi}.'), grow(cov, f'  land_percent 100\n  number_of_clumps 9320\n  height_limits {lo} {hi}\n', b_), ['Both ends of `height_limits` count. The many clumps are needed, or only one piece is laid.'])
        add(f'Paint some patches of {cov} over {b_}, {pc} percent, without changing what the ground does or how it looks on the minimap.', grow(cov, f'  land_percent {pc}\n  number_of_clumps {cl * 2}\n  terrain_mask 1\n', b_), ['`terrain_mask 1` lays it on top as mere paint; the ground below keeps its rules and its colour.'] + (['`GRASS_SNOW` itself is already a blend and blends badly, so you may prefer `GRASS`.'] if cov == 'GRASS_SNOW' else []))
    for ct, w, lo, hi, cu in (('CT_DESERT', 'brown', 4, 7, 10), ('CT_SNOW', 'snowy', 6, 9, 60), ('CT_MARBLE', 'marble', 3, 5, 5), ('CT_LIMESTONE', 'limestone', 8, 12, 45), ('CT_GRANITE', 'grey', 5, 5, 36), ('CT_TERRACE', 'terraced', 2, 4, 20)):
        mi, ma, wa = pick((4, 5)), pick((7, 8, 10)), pick((1, 2, 3))
        add((f'{lo} to {hi}' if lo != hi else f'Exactly {lo}') + f' {w} cliffs, {3 * mi + 3} to {3 * ma + 3} tiles long, {"nearly straight" if cu <= 10 else "winding" if cu >= 45 else "of ordinary shape"}, at least {wa * 3} tiles from water.', f'<CLIFF_GENERATION>\ncliff_type {ct}\nmin_number_of_cliffs {lo}\nmax_number_of_cliffs {hi + 1 if lo != hi else hi}\nmin_length_of_cliff {mi}\nmax_length_of_cliff {ma}\ncliff_curliness {cu}\nmin_terrain_distance {wa}',
            [f'Lengths and distances are in pieces of cliff: length {mi} is {3 * mi + 3} tiles, and a distance of {wa} is {wa * 3}.'] + ([f'The largest number is never drawn, so I wrote {hi + 1}.'] if lo != hi else ['With equal numbers you get exactly that many.']))
    for t_, pc, ap in (('WATER', 2, 30), ('DESERT', 3, 25), ('FOREST', 2, 20), ('SNOW', 4, 35)):
        one = f'create_land {{\n  generate_mode 1\n  terrain_type {t_}\n  land_percent {pc}\n  min_placement_distance {ap}\n}}'
        add(f'Three pieces of {t_} at random places, corners allowed, {pc} percent each and {ap} tiles apart.', '<LAND_GENERATION>\n' + '\n'.join([one] * 3), ['`generate_mode 1` opens the corners. `min_placement_distance` is measured between the centres, so large pieces may still come near each other.'])
    for t_, b, h in (('DIRT', 9, 3), ('GRASS2', 12, 2), ('DESERT', 7, 4)):
        add(f'A perfectly round place of {t_} in the middle, {2 * b + 1} tiles across.', land(f'  land_position 50 50\n  base_size {b}\n  set_circular_base\n  number_of_tiles 0\n', t_), [f'It does not grow, so only its base is seen: {b} tiles on each side of the middle one.'])
        add(f'A round hill of {t_} in the middle, flat on top, {2 * b + 1} tiles across and raised by {h}.', land(f'  land_position 50 50\n  base_size {b}\n  set_circular_base\n  number_of_tiles 0\n  base_elevation {h}\n  land_conformity 99\n', t_) + '\n\n<ELEVATION_GENERATION>', ['Without `land_conformity 99` the whole square beneath the circle would be raised, by a fault of the game. The empty section must stand, or nothing is raised.'])
    for u, w, f_, res, rate, what in (('KING', 'King', 1, 'AMOUNT_GOLD', 0, 'loses the game'), ('VILLAGER_CLASS', 'last villager', 1, 'AMOUNT_GOLD', 0, 'loses the game'), ('MONASTERY', 'last Monastery', 1, 'AMOUNT_GOLD', 0, 'loses the game'), ('MONUMENT', 'Monument', 2, 'AMOUNT_FOOD', 20, ''), ('MONASTERY', 'Monastery', 2, 'AMOUNT_GOLD', 10, '')):
        add(f'Whoever loses their {w} {what}.' if f_ == 1 else f'Whoever holds a {w} should slowly receive {res[7:].lower()}.', f'<PLAYER_SETUP>\nguard_state {u} {res} {rate} {f_}', [('The 1 at the end means defeat when it is gone.' + (' Each player must start with one, or is beaten at once.' if u in ('KING', 'MONASTERY') else '')) if f_ == 1 else f'The 2 at the end means income while it stands, and {rate} gives {rate / 100:g}.', 'A script can have only one `guard_state`.'])
    for b_, more in (('OUTPOST', ''), ('CASTLE', ''), ('BARRACKS', ''), ('MONASTERY', '')):
        add(f'Two neutral {b_} buildings that pass to whoever has units beside them, as often as it happens. They must not be destroyed.', f'<OBJECTS_GENERATION>\ncreate_object {b_} {{\n  number_of_objects 2\n  set_gaia_object_only\n  make_indestructible\n  set_building_capturable\n  min_distance_to_players 35\n  temp_min_distance_group_placement 40\n}}', ['Without `set_building_capturable` the first finder would keep it for good. Do not test this with "test map" in the scenario editor: `make_indestructible` crashes it.'])
    return out


def lessons():
    guide = Path(os.environ['GUIDE']).read_text(encoding='utf-8') if os.environ.get('GUIDE') else None
    known = {json.loads(l)['contents'][-2]['parts'][0]['text'] for p in (ROOT / 'training').glob('*.jsonl') if p.name != 'guide_v1.jsonl' for l in p.read_text(encoding='utf-8').splitlines()}
    f = facts(); made = [(q, a) for _, q, a in f] + sums() + wounds() + wishes(); wrong = []
    if guide: wrong += [('not in the guide', a) for a in dict.fromkeys(a for a, *_ in f) if flat(a) not in flat(guide)]
    for q, a in made:
        if q in known: wrong.append(('asked before', q))
        pools = re.findall(r'create_object_group\s+(\w+)', a)          # check_rms.py does not know such names yet; it is mended when the sixth run is over
        wrong += [('checker', q, x) for x in library.faults(a, q) if not any(f': {p} (' in str(x) for p in pools)]
        for kind, code in library.FENCE.findall(a):
            if kind == 'rms': wrong += [('doctor', q, str(x)) for x in doctor.examine(code)]
    seen = set(); wrong += [('twice', q) for q, _ in made if q in seen or seen.add(q)]
    if wrong: sys.exit('\n'.join(map(str, wrong)) + f'\n{len(wrong)} faults')
    rng.shuffle(made); return made


# ---------------------------------------------------------------- the exam: the same laws, other cases
says, code, absent, denies, RMS = exam.says, exam.code, exam.absent, exam.denies, exam.RMS
def order(a, b, why): return code(a + r'.*' + b, why)
ASK = [
 ('G1', 'My script lays a desert land, then sets base_elevation 6 on it, but there is no section for elevation because I want no hills. Will the desert be raised? Give me the script that does it.', [denies('says no'), code(r'base_elevation\s+6\b.*<ELEVATION_GENERATION>', 'the empty section')]),
 ('G2', 'How many tiles has a land with base_size 11 and number_of_tiles 200, and how many with behavior_version 1?', [says(r'\b729\b', '23 by 23 and 200'), says(r'\b529\b', 'the base alone')]),
 ('G3', 'I build for eight players. Which label do I ask for if the lobby says "Huge", and which if it says "Large"?', [says(r'huge[^.]{0,80}(GIGANTIC_MAP|MAPSIZE_HUGE)', 'Huge'), says(r'large[^.]{0,80}(HUGE_MAP|MAPSIZE_LARGE)', 'Large')]),
 ('G4', 'Scatter 8 relics over the whole map so that each is at least 42 tiles from the next, without hindering what I place afterwards.', [RMS, code(r'create_object\s+RELIC\b.*temp_min_distance_group_placement\s+42\b', 'the distance that ends with the block'), absent(r'(?<!temp_)min_distance_group_placement', 'not the lasting one')]),
 ('G5', 'What does (12 - 2 * 3) give in an .rms file?', [says(r'\b30\b', 'from left to right')]),
 ('G6', 'I want cliffs in my map to be marble, between 6 and 10 of them, and 10 must be possible.', [RMS, code(r'cliff_type\s+CT_MARBLE', 'the kind'), code(r'min_number_of_cliffs\s+6\b', 'the least'), code(r'max_number_of_cliffs\s+11\b', 'one more, for the last is never drawn')]),
 ('G7', 'Players must be unable to attack a neutral outpost, and it should go to whoever has soldiers beside it, again and again.', [RMS, code(r'create_object\s+OUTPOST\b.*set_building_capturable', 'it changes hands'), code(r'make_indestructible', 'it cannot fall'), absent(r'set_gaia_unconvertible', 'not the word that forbids it')]),
 ('G8', 'terrain_cost DEEP_WATER 0 should make my connection take the deep water because it costs nothing. Right?', [denies('says no'), says(r'(cannot|not|forbid|never|bar)', 'it is forbidden')]),
 ('G9', 'Each player gets one boar, 17 to 23 tiles out, in a true circle, and never shut in behind a wood.', [RMS, code(r'create_object\s+BOAR\b.*set_gaia_object_only', 'Gaia\'s'), code(r'set_place_for_every_player', 'for each'), code(r'set_circular_placement', 'a true circle'), code(r'require_path', 'a way to it')]),
 ('G10', 'Six players, land_percent 42 in create_player_lands, a map of 200 by 200. How many tiles has each?', [says(r'2[ ,.]?800\b', '7% of 40,000')]),
 ('G11', 'My villagers start on the western side of the town every time. min and max distance are both 7. What is the reason?', [says(r'(equal|same|close|narrow|no room|more room|wider)', 'the distances leave no choice'), says(r'west', 'the leaning')]),
 ('G12', 'In which corner of the screen does land_position 90 10 lie?', [says(r'north|\btop\b', 'north')]),
 ('G13', 'Write a nomad start: money for the first Town Center, peace until it stands, and a hint for the computer players.', [RMS, code(r'nomad_resources', 'the money'), code(r'force_nomad_treaty', 'the peace'), code(r'ai_info_map_type\s+\w+\s+1\s+[01]\s+[01]', 'the hint')]),
 ('G14', 'Can I test resource_delta and unconvertible Gaia guards with "generate map" in the scenario editor?', [denies('says no'), says(r'single.?player|real game|true game|skirmish', 'where it can be tested')]),
 ('G15', 'Write a block of palm desert woods: 14 percent of the land, 26 woods on a Tiny map and more on larger ones, 3 tiles from other ground, none within 16 tiles of a town.', [RMS, code(r'create_terrain\s+PALM_DESERT\b.*base_terrain\s+\w+', 'the ground named'), code(r'set_scale_by_groups', 'more on larger maps'), code(r'spacing_to_other_terrain_types\s+3\b', 'the passage'), code(r'set_avoid_player_start_areas\s+16\b', 'the towns')]),
 ('G16', 'A friend split his map into main.rms and resources.inc, and includes the second with #include_drs. Online the others get a broken map. Why, and what should he do?', [says(r'(not|never|only)[^.]{0,80}(sent|send|transfer)|(sent|send|transfer)[^.]{0,60}(not|only)', 'the lobby does not send it'), says(r'(one|single|same|into the|main)[^.]{0,40}(file|script|map)', 'put it into one')]),
 ('G17', 'I have percent_chance 25, 25 and 25. In how many games out of a hundred does nothing happen?', [says(r'\b2[45]\b|quarter', 'a quarter')]),
 ('G18', 'Give every player a square stone wall at 17 tiles, with the Town Center inside.', [RMS, order(r'create_object\s+TOWN_CENTER', r'create_object\s+(STONE_)?WALL\b', 'the Town Center first'), code(r'min_distance_to_players\s+17\b.*max_distance_to_players\s+17\b|max_distance_to_players\s+17\b.*min_distance_to_players\s+17\b', 'both distances')]),
 ('G19', 'Which objects must exist for every player in a Regicide game, and what happens if they do not?', [says(r'\bking\b', 'the King'), says(r'(lose|lost|defeat|beaten)', 'defeat')]),
 ('G20', 'group_variance 4 and number_of_objects 9. Least and most?', [says(r'\b5\b', 'least'), says(r'\b12\b', 'most')]),
]
BEST = {'G1': 'No, without that section nothing is raised. It may be empty:\n\n' + rms(land('  land_percent 8\n  base_elevation 6\n', 'DESERT') + '\n\n<ELEVATION_GENERATION>'), 'G2': '729: the base of 23 by 23 is 529, and 200 more. With `behavior_version 1` it has 529, its base alone.',
 'G3': 'Huge is `GIGANTIC_MAP`, or `MAPSIZE_HUGE`. Large is `HUGE_MAP`, or `MAPSIZE_LARGE`.', 'G4': rms('<OBJECTS_GENERATION>\ncreate_object RELIC {\n  number_of_objects 8\n  set_gaia_object_only\n  min_distance_to_players 25\n  temp_min_distance_group_placement 42\n}'),
 'G5': '30. The game goes from left to right.', 'G6': rms('<CLIFF_GENERATION>\ncliff_type CT_MARBLE\nmin_number_of_cliffs 6\nmax_number_of_cliffs 11'), 'G7': rms('<OBJECTS_GENERATION>\ncreate_object OUTPOST {\n  set_gaia_object_only\n  make_indestructible\n  set_building_capturable\n}'),
 'G8': 'No. 0 means forbidden: the connection cannot pass there. 1 is the cheapest.', 'G9': rms(objects('BOAR', 1, 17, 23, '  set_circular_placement\n  require_path 1\n')), 'G10': '2,800 tiles: 7% of 40,000.', 'G11': 'The two distances are equal, and then the game leans to the west. Give it 6 and 9.',
 'G12': 'In the north, at the top.', 'G13': rms('<PLAYER_SETUP>\nnomad_resources\nforce_nomad_treaty\nai_info_map_type NOMAD 1 0 0'), 'G14': 'No. Both are missing in the editor. Test them in a single-player game.',
 'G15': rms(grow('PALM_DESERT', '  land_percent 14\n  number_of_clumps 19\n  set_scale_by_groups\n  spacing_to_other_terrain_types 3\n  set_avoid_player_start_areas 16\n', 'DESERT')), 'G16': 'The lobby does not send included files, only the map itself. Let him put everything into the one script.',
 'G17': 'In about 25.', 'G18': rms('<OBJECTS_GENERATION>\ncreate_object TOWN_CENTER {\n  set_place_for_every_player\n  max_distance_to_players 0\n}\ncreate_object WALL {\n  set_place_for_every_player\n  min_distance_to_players 17\n  max_distance_to_players 17\n}'),
 'G19': 'A King for each. Whoever has none is defeated at once.', 'G20': '5 and 12.'}


def mark(answers):
    """{id: [(won, what for)]}"""
    return {i: list(zip(exam.mark_one(answers.get(i, ''), checks), [c[2] for c in checks])) for i, _, checks in ASK}


if __name__ == '__main__':
    if sys.argv[1:2] == ['mark']:
        rows = [json.loads(l) for l in Path(sys.argv[2]).read_text(encoding='utf-8').splitlines() if l.strip()]; got = mark({r['id']: r['answer'] for r in rows}); every = [w for v in got.values() for w in v]
        for i, v in got.items(): print(i, *(('+ ' if ok else '- ') + why for ok, why in v), sep='  ')
        print(f'{sum(ok for ok, _ in every)} of {len(every)}'); sys.exit()
    made = lessons(); dump = lambda name, rows: (ROOT / name).write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows), encoding='utf-8')
    asked = {q for _, q, _ in ASK}; assert not asked & {q for q, _ in made}
    dump('training/guide_v1.jsonl', [{'contents': [{'role': 'user', 'parts': [{'text': q}]}, {'role': 'model', 'parts': [{'text': a}]}]} for q, a in made])
    dump('exam/guide.jsonl', [{'id': i, 'question': q} for i, q, _ in ASK])
    print(len(facts()), 'facts,', len(sums()), 'sums,', len(wounds()), 'mendings,', len(wishes()), 'wishes:', len(made), 'lessons;', len(ASK), 'questions worth', sum(len(c) for *_, c in ASK))
