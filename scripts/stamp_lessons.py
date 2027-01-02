"""Lessons from modern maps on GitHub (next_class/github_2026, MIT), and whole maps of our own drawn with their technique: a shape of many small lands, each with its own calculated place. Writes next_class/stamps_v1.jsonl (ours) and modern_v1.jsonl (maps of others: that name belongs in class_notes.REAL), with their _sources.csv.
python3 scripts/stamp_lessons.py
Each of our maps is laid out on the seven sizes: the line must be unbroken, the fords must really cross it, and the players must stand clear of it. check_rms.py reads it too. None was played in the game.
Sources: the files themselves; the rules of maths, guard_state, height_limits and hill bias as in Zetnus' guide (own words)."""
import collections, csv, json, math, random, re
from pathlib import Path
import check_rms
ROOT = Path(__file__).resolve().parent.parent; GIT = ROOT / 'next_class/github_2026'
read = lambda p: (GIT / p).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
SIZES = (120, 144, 168, 200, 220, 240)


# ---- arithmetic as in the game: strictly from left to right
def value(expr, names=None):
    t = expr.strip().strip('()').split(); num = lambda x: float((names or {}).get(x, x)); v = num(t[0])
    for op, x in zip(t[1::2], t[2::2]): x = num(x); v = v + x if op == '+' else v - x if op == '-' else v * x if op == '*' else (0 if x == 0 else v / x) if op == '/' else math.fmod(int(v), int(x)) if int(x) else float(int(v))
    return v
MATHS = [('(2 + 3 * 4)', '(3 * 4 + 2)', 'two and three times four'), ('(100 - 20 / 2)', '(20 / 2 * -1 + 100)', 'a hundred less half of twenty'), ('(10 + 6 / 2)', '(6 / 2 + 10)', 'ten and half of six'), ('(50 - 5 * 3)', '(5 * 3 * -1 + 50)', 'fifty less three times five'), ('(8 + 4 * 10 / 5)', '(4 * 10 / 5 + 8)', 'eight and four fifths of ten'), ('(30 - 10 - 4 * 2)', '(4 * 2 * -1 + 30 - 10)', 'thirty less ten less twice four')]


# ---- shapes: points in percent of the map
def walk(f, a, b, n=2000):
    out = []
    for i in range(n + 1):
        x, y = f(a + (b - a) * i / n); p = (round(x), round(y))
        if not out or p != out[-1]:
            if len(out) > 1 and max(abs(p[0] - out[-2][0]), abs(p[1] - out[-2][1])) <= 1: out[-1] = p; continue
            out.append(p)
    return out[::2] + ([out[-1]] if len(out) % 2 == 0 else [])       # a line may cross itself: once() leaves out the second stamp there
once = lambda p: list(dict.fromkeys(p))
c, s = math.cos, math.sin
SHAPES = {
 'ring': ('a ring around the middle', lambda t: (50 + 19 * c(t), 50 + 19 * s(t)), 0, 2 * math.pi, 'x = 50 + 19 cos t, y = 50 + 19 sin t'),
 'spiral': ('a spiral that winds into the middle', lambda t: (50 + (3 + 2.3 * t) * c(t), 50 + (3 + 2.3 * t) * s(t)), .8, 7.6, 'x = 50 + (3 + 2.3 t) cos t, y = 50 + (3 + 2.3 t) sin t'),
 'snake': ('a snake across the middle', lambda t: (50 + 12 * s(2 * t), 50 + 7 * t), -3.1, 3.1, 'x = 50 + 12 sin 2t, y = 50 + 7 t'),
 'eight': ('a figure of eight', lambda t: (50 + 21 * s(t), 50 + 13 * s(2 * t)), 0, 2 * math.pi, 'x = 50 + 21 sin t, y = 50 + 13 sin 2t'),
 'heart': ('a heart', lambda t: (50 + 1.25 * 16 * s(t) ** 3, 48 - 1.25 * (13 * c(t) - 5 * c(2 * t) - 2 * c(3 * t) - c(4 * t))), 0, 2 * math.pi, 'the well known heart curve, x = 16 sin³ t and y = 13 cos t - 5 cos 2t - 2 cos 3t - cos 4t, made larger'),
 'flower': ('a flower with five petals', lambda t: (50 + (16 + 5 * c(5 * t)) * c(t), 50 + (16 + 5 * c(5 * t)) * s(t)), 0, 2 * math.pi, 'x = 50 + (16 + 5 cos 5t) cos t, y = 50 + (16 + 5 cos 5t) sin t'),
}
# The game shows the map standing on its corner (0 0 left, 100 0 top, 100 100 right, 0 100 bottom), so a figure with a top and a bottom is turned by 45 degrees to stand upright on the screen
def upright(f): return lambda t: (lambda x, y: (50 + (x - y) / 2 ** .5, 50 + (x + y) / 2 ** .5))(*(v - 50 for v in f(t)))
for _k in ('snake', 'eight', 'heart', 'flower'): _w, _f, _a, _b, _t = SHAPES[_k]; SHAPES[_k] = (_w, upright(_f), _a, _b, _t + '. Then everything is turned by 45 degrees about the middle, because the game shows the map standing on its corner; otherwise the figure would lie crooked on the screen')
KIND = {'water': ('a river in the shape of {}', 'MED_WATER', 'SHALLOW', 'ford', 'GRASS', 'enable_waves 0\n'), 'forest': ('a wall of forest in the shape of {}', 'FOREST', 'DIRT', 'gap', 'GRASS', '')}
def stamp(x, y, terrain): return f'create_land {{ terrain_type {terrain} number_of_tiles 0 base_size 3 land_position {x} {y} left_border {x - 3} right_border {97 - x} top_border {y - 3} bottom_border {97 - y} border_fuzziness 100 clumping_factor 100 other_zone_avoidance_distance 0 zone 50 }}'
def gates(pts):
    """Three pairs of crossings; each crossing is four neighbouring stamps"""
    n = len(pts); at = [round(n * k / 6 + n / 14) for k in range(6)]; return [[i % n for j in (at[k], at[k + 3]) for i in range(j, j + 4)] for k in range(3)]
def rms(shape, kind):
    what, f, a, b, _ = SHAPES[shape]; _, line, door, dw, ground, extra = KIND[kind]; pts = once(walk(f, a, b)); g = gates(pts); gate = {i: k for k, x in enumerate(g) for i in x}; names = ('FIRST', 'SECOND', 'THIRD')
    L = [f'/* {shape.title()} of {kind} */', f'/* {len(pts)} small lands, each with its own place, draw {what} */', '#const LINE ' + line, '#const DOOR ' + door, '', '/* One pair of crossings is shut in every game, and nobody knows which */', 'start_random', *(f'  percent_chance {p} #define {n}_SHUT' for p, n in zip((33, 34, 33), names)), 'end_random', '', *(f'if {n}_SHUT\n  #const {n}_GATE LINE\nelse\n  #const {n}_GATE DOOR\nendif' for n in names), '', '<PLAYER_SETUP>', 'random_placement', 'behavior_version 1', '', '<LAND_GENERATION>', f'base_terrain {ground}', extra.strip()]
    L += ['', '/* The players, in a wide circle */', f'create_player_lands {{ terrain_type {ground} land_percent 10 base_size 9 circle_radius 40 border_fuzziness 20 set_zone_by_team other_zone_avoidance_distance 4 }}', '', '/* The line, stamp by stamp */'] + [stamp(x, y, f'{names[gate[i]]}_GATE' if i in gate else 'LINE') for i, (x, y) in enumerate(pts)]
    L += ['', '<ELEVATION_GENERATION>', f'create_elevation 4 {{ base_terrain {ground} number_of_tiles 1500 number_of_clumps 10 set_scale_by_groups enable_balanced_elevation spacing 2 }}', '', '<TERRAIN_GENERATION>', f'create_terrain FOREST {{ base_terrain {ground} land_percent 9 number_of_clumps 14 set_scale_by_groups spacing_to_other_terrain_types 4 set_avoid_player_start_areas 14 }}', f'create_terrain LEAVES {{ base_terrain {ground} land_percent 5 number_of_clumps 40 set_scale_by_groups spacing_to_other_terrain_types 1 }}', '', '<OBJECTS_GENERATION>', '''create_object TOWN_CENTER { set_place_for_every_player max_distance_to_players 0 }
create_object VILLAGER { set_place_for_every_player min_distance_to_players 5 max_distance_to_players 6 }
create_object SCOUT { set_place_for_every_player min_distance_to_players 7 max_distance_to_players 9 }
if REGICIDE
  create_object KING { set_place_for_every_player min_distance_to_players 5 max_distance_to_players 6 }
endif

create_object SHEEP { set_place_for_every_player set_gaia_object_only number_of_objects 4 set_loose_grouping min_distance_to_players 6 max_distance_to_players 8 }
create_object SHEEP { set_place_for_every_player set_gaia_object_only number_of_groups 2 number_of_objects 2 set_loose_grouping min_distance_to_players 12 max_distance_to_players 16 }
create_object FORAGE { set_place_for_every_player set_gaia_object_only number_of_objects 6 set_tight_grouping min_distance_to_players 10 max_distance_to_players 12 min_distance_group_placement 5 }
create_object GOLD { set_place_for_every_player set_gaia_object_only number_of_objects 7 set_tight_grouping min_distance_to_players 11 max_distance_to_players 14 min_distance_group_placement 6 }
create_object STONE { set_place_for_every_player set_gaia_object_only number_of_objects 5 set_tight_grouping min_distance_to_players 13 max_distance_to_players 16 min_distance_group_placement 6 }
create_object GOLD { set_place_for_every_player set_gaia_object_only number_of_groups 2 number_of_objects 4 set_tight_grouping min_distance_to_players 17 max_distance_to_players 23 min_distance_group_placement 7 }
create_object BOAR { set_place_for_every_player set_gaia_object_only number_of_groups 2 number_of_objects 1 min_distance_to_players 15 max_distance_to_players 20 min_distance_group_placement 5 }
create_object DEER { set_place_for_every_player set_gaia_object_only number_of_objects 4 set_loose_grouping min_distance_to_players 16 max_distance_to_players 22 min_distance_group_placement 5 }

/* Inside and around the figure */
create_object RELIC { set_gaia_object_only number_of_groups 5 number_of_objects 1 min_distance_to_players 24 temp_min_distance_group_placement 20 avoid_forest_zone 2 }
create_object GOLD { set_gaia_object_only number_of_groups 4 number_of_objects 4 set_tight_grouping set_scaling_to_map_size min_distance_to_players 24 temp_min_distance_group_placement 18 min_distance_group_placement 5 }
create_object STONE { set_gaia_object_only number_of_groups 3 number_of_objects 3 set_tight_grouping set_scaling_to_map_size min_distance_to_players 24 temp_min_distance_group_placement 18 min_distance_group_placement 5 }''']
    if kind == 'water': L.append('create_object FISH { set_gaia_object_only number_of_groups 8 number_of_objects 1 set_scaling_to_map_size temp_min_distance_group_placement 6 }')
    return '\n'.join(L) + '\n\n/* Vitruvio Factum */\n', pts, g
def prove(shape, kind):
    text, pts, g = rms(shape, kind); raw = walk(*SHAPES[shape][1:4]); assert text.rstrip().endswith('/* Vitruvio Factum */')
    places = [tuple(map(int, m)) for m in re.findall(r'terrain_type (?:LINE|\w+_GATE) .*?land_position (\d+) (\d+)', text)]; assert places == pts and len(set(pts)) == len(pts) and all(3 <= v <= 97 for p in pts for v in p), (shape, len(places), len(pts))
    for n in SIZES:
        sq = [(round(x * n / 100), round(y * n / 100)) for x, y in pts]
        line = [(round(x * n / 100), round(y * n / 100)) for x, y in raw]
        for a, b in zip(line, line[1:]): assert max(abs(a[0] - b[0]), abs(a[1] - b[1])) <= 7, (shape, n, a, b)
        for shut in range(3):         # with one pair shut, the others really cut the line
            cells = {}
            for i, (x, y) in enumerate(sq):
                door = any(i in h for k, h in enumerate(g) if k != shut)
                for dx in range(-3, 4):
                    for dy in range(-3, 4): cells[(x + dx, y + dy)] = door
            shutc = {p for p, d in cells.items() if not d}; parts = 0
            while shutc:
                parts += 1; todo = [shutc.pop()]
                while todo:
                    x, y = todo.pop()
                    for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                        if q in shutc: shutc.remove(q); todo.append(q)
            assert parts >= 3, (shape, n, shut, parts)
        for k in range(360): q = (50 + 40 * c(math.radians(k)), 50 + 40 * s(math.radians(k))); assert min(math.dist(q, p) for p in pts) * n / 100 > 14, (shape, n)
    return text
def checked(text, known=()): return [f for f in check_rms.check(text) if not any(k in str(f) for k in known)]


ASK = {'ring': 'I want {} in the middle of my map', 'spiral': 'can you make a map with {}? whole rms please', 'snake': 'Map idea: {} splits the map. Full script.', 'eight': 'Draw {} on a random map', 'heart': 'For Valentine: a map with {}', 'flower': 'I want something pretty. Maybe {}?'}
WHAT = {'water': {k: f'a river in the shape of {v[0]}' for k, v in SHAPES.items()}, 'forest': {k: f'a wall of forest in the shape of {v[0]}' for k, v in SHAPES.items()}}
def own():
    out = []
    for shape in SHAPES:
        for kind in KIND:
            text = prove(shape, kind); bad = checked(text); assert not bad, (shape, kind, bad[:3]); n = text.count('zone 50'); dw = KIND[kind][3]
            w = WHAT[kind][shape]; q = ASK[shape].format(w); a = f'''A shape like this cannot be left to chance. One draws it with many small lands, each of which has its own calculated place, like the stones of a mosaic.

- The line, in percent of the map: {SHAPES[shape][4]}. That gives {n} stamps.
- A stamp is seven tiles wide, and the next one comes before it ends. So the line stays whole on every size of map.
- The borders around each stamp are so narrow that it cannot wander.
- There are six {dw}s in three pairs. In every game one pair is shut, and nobody knows which until he has scouted.

```
{text.strip()}
```

I have laid out the stamps for map sizes from Tiny to Gigantic: the line is whole, the open {dw}s cut it, and the towns stand clear of it. I have not played it in the game. The technique is that of Henri Hallik's *Charybdis*, a map with two spirals; the lines here are our own.'''
            t = [q, a]; k = 'a whole map from stamps'
            if kind == 'water' and shape in ('ring', 'snake', 'heart'): t += ['All crossings should be open in every game.', 'Then the dice go. Remove everything from `start_random` to the last `endif` above `<PLAYER_SETUP>` and write instead:\n\n```\n#const FIRST_GATE DOOR\n#const SECOND_GATE DOOR\n#const THIRD_GATE DOOR\n```\n\nThe stamps themselves stay as they are, for they only name the gate. That is why I gave the gates names and did not write the terrain into each stamp.']; k = 'a whole map, then a change'
            if kind == 'forest' and shape in ('ring', 'spiral', 'eight'): t += ['Can the wall be made of rock-hard palms instead? Desert style.', 'Two words at the top make the wall and the gaps, and three places make the ground:\n\n```\n#const LINE PALM_DESERT\n#const DOOR DESERT\n```\n\nThen replace `GRASS` by `DESERT` everywhere: in `base_terrain`, in `terrain_type` of the players, in the hills and in the two lines of `<TERRAIN_GENERATION>`. Change the `FOREST` there into `PALM_DESERT` as well, and take out the line with `LEAVES`, which do not lie in a desert.\n\nAll stamps follow by themselves, because they say only `LINE`.']; k = 'a whole map, then a change'
            out.append((t, k))
    return out
def credit(who): return f'The script is by {who}, published under the MIT licence. Keep the name in it if you pass it on.'
def others():
    F = read('TechChariot/Forced_Sudden_Death.rms'); M = read('TravisWestura/Math Trig July 2026.rms'); H = read('TechChariot/Shooty_Gaia_Tower.rms'); H2 = re.sub(r'\bmin_distance_map_edge\b', 'min_distance_to_map_edge', H); fixed = H.count('min_distance_map_edge'); assert fixed and len(H2) < 24000
    out = [(['I want sudden death on my map: lose your Town Center and you are out. No data mod, and not as a lobby setting.', f'A real map can do that. TechChariot has shown a beautiful way:\n\n1. With each Town Center stands an **invisible object** (1291).\n2. `guard_state` with the flag 1 says: whoever no longer has this object, loses.\n3. When a Town Center falls, it leaves a **Saboteur** where others leave rubble (`ATTR_BLOOD_ID 706`). He has no hit points, bursts at once and silently, and destroys the invisible object.\n4. Nobody can build a second Town Center, for its technology (187) is switched off.\n\n```\n{F.strip()}\n```\n\n{credit("TechChariot")}', 'I want to use the same thing in my own map. What exactly must I take over?', 'Four pieces:\n\n- the block from `/* Initializing Objects */` to the line that disables `TC_TECH`. It belongs into `<PLAYER_SETUP>`.\n- your Town Center must bring the object along:\n\n```\ncreate_object TOWN_CENTER { set_place_for_every_player find_closest second_object SPECIAL_OBJECT }\n```\n\n- nothing else on your map may give players another Town Center.\n- `#const ROCK2` and the blocks about trade and rocks are his own taste. You do not need them.\n\nThe important word is `second_object`. Without it nobody has the invisible object, and then `guard_state` would let everyone lose at the beginning.'], 'a whole map by TechChariot'),
           (['Can an rms calculate sine and cosine? I want to place things on a circle.', f'Yes, and Travis Westura has shown how. The game only knows `+ - * / %`, so he uses an old approximation by the Indian mathematician Bhaskara: for 0 to 180 degrees, sin x is about 4x(180 - x) / (40500 - x(180 - x)).\n\n```\n{M.strip()}\n```\n\nThe map is a demonstration for a Tiny map: the wood you own is the angle, the food and gold are cosine and sine times 10000, and the flag stands at the place that results.\n\n{credit("Travis Westura")}', 'Why does he write (S * 4 * P / D) and not 4 * P / D * S?', 'Both would be the same here, for there are only multiplications and a division. What matters is what he does **not** write: brackets within brackets, which the game does not allow, and a sum behind a product, which it would calculate in the wrong order.\n\nThat is why he cuts the formula into small named pieces, `R`, `S`, `P` and `D`. Each is one pair of brackets, and each is calculated strictly from left to right. `S` is the sign: 1 for the first half of the circle and -1 for the second.'], 'a whole map by Travis Westura'),
           (['I want a tower in the middle of the map that belongs to nobody and shoots at everyone.', f'A tower of Gaia normally does not fight. TechChariot takes a unit that does, the hero 686, and dresses him as a tower: picture, name, size, hit points, arrows. His speed is 0, so he cannot walk away.\n\nTwo more objects help: one that is seen through the fog, and one that makes the white dot on the small map.\n\n```\n{H2.strip()}\n```\n\n{credit("TechChariot")} I have changed one word at {fixed} places: `min_distance_map_edge` is not in the guide, `min_distance_to_map_edge` is.'], 'a whole map by TechChariot')]
    names = {'DEGREES': 0}
    for d in (0, 30, 45, 90, 137, 180, 250, 300, 359):      # his formula, calculated as the game does
        v = {'DEGREES': d}
        for line in re.findall(r'^#const (\w+) (\([^)]*\))', M, re.M):
            if line[0] in ('X', 'Y'): break
            v[line[0]] = value(line[1], v)
        assert abs(v['SIN'] - s(math.radians(d))) < .002 and abs(v['COS'] - c(math.radians(d))) < .002, (d, v)
    for i, (bad, good, w) in enumerate(MATHS):
        want = {0: 14, 1: 90, 2: 13, 3: 35, 4: 16, 5: 12}[i]; assert value(good) == want != value(bad); out.append(([f'In my rms I wrote `#const N {bad}`, {w}. I expected {want} but the map behaves as if it were something else.', f'The game calculates strictly **from left to right**. Multiplication does not come first. So `{bad}` is {value(bad):g}.\n\nWrite the product or the division at the front:\n\n```\n#const N {good}\n```\n\nThat gives {want}. ' + ('To subtract the result, multiply it by -1 and then add the other number. ' if '* -1' in good else '') + 'Brackets within brackets are not allowed, so for longer sums make a `#const` for each step.'], 'arithmetic'))
    return out
HAND = [
 ('How do I see where the hills of my map are while I test it?', 'Dye them. TechChariot does this in an example:\n\n```\ncreate_terrain DIRT\n{\n  base_terrain GRASS3\n  land_percent 100\n  number_of_clumps 9320\n  set_scale_by_groups\n  height_limits 4 7\n}\n```\n\n`height_limits 4 7` colours only the high tiles, from height 4 to 7. Put it at the end of `<TERRAIN_GENERATION>`, with the ground of your map as `base_terrain`. One look at the small map and you know all.\n\nTake it out again before you publish the map.'),
 ('I generated my map many times and there are always more hills in the south. Am I imagining it?', 'No. The game prefers the south when it places hills. `enable_balanced_elevation` makes it better, and it belongs into every `create_elevation`. A little of it remains even so.\n\nTechChariot tried to split one great block of hills into two and then into four equal ones, each with fewer tiles and fewer clumps. He keeps these maps in his folder of **bad** examples, so that did not cure it.\n\nIf fairness matters, as on a tournament map, do not leave important hills to chance: let small lands carry them (`base_elevation`), at places you choose.'),
 ('What is wrong here?\n\n```\ncreate_object GOLD {\n  set_gaia_object_only\n  number_of_groups 5\n  min_distance_map_edge 3\n}\n```', 'The word is `min_distance_to_map_edge`. Two letters are missing, and an unknown word does not do what you wished:\n\n```\ncreate_object GOLD {\n  set_gaia_object_only\n  number_of_groups 5\n  min_distance_to_map_edge 3\n}\n```\n\nDo not be ashamed: the same slip stands in the template of a very experienced map maker. One does not notice it, for the gold appears all the same, only sometimes at the very edge.'),
 ('Why do some modern maps write the same create_terrain line eight times in a row?', 'To convert a terrain completely. One `create_terrain` with `land_percent 100` and 9320 clumps should turn all of it, but single tiles are left over. The same line once more takes the rest, and so on.\n\n```\ncreate_terrain DESERT { base_terrain DIRT3 land_percent 100 number_of_clumps 9320 set_scale_by_groups }\ncreate_terrain DESERT { base_terrain DIRT3 land_percent 100 number_of_clumps 9320 set_scale_by_groups }\n```\n\nTechChariot repeats it eight times, and Henri Hallik notes the same about his *Charybdis*: the repetition is intended. It is needed most where the terrain was only a placeholder and nobody may see it in the end.'),
 ('How can a circle grow step by step around each player, without lands?', 'With placeholders, as TechChariot does in *Outbound Crawl*. One plays with terrains that nobody will see:\n\n1. Around each start lies terrain A, everywhere else B.\n2. `create_terrain C { base_terrain A land_percent 100 number_of_clumps 1 }` takes **one** of the circles of A.\n3. Turn B into D, except near C: `spacing_to_specific_terrain C 1`.\n4. The B that is left is a thin rim around C. Turn it into C. The circle has grown by one tile.\n5. Turn D back into B, and begin again.\n\nThe rim must also keep away from the other circles, so that they do not run into each other. In the end all placeholders become real ground.\n\nThe price is length: his script has over 300,000 characters. I would only do it if circles of lands are not enough.'),
 ('How does a map make something different every game, but still fair?', 'Roll the dice about **pairs**. In *Charybdis* by Henri Hallik there are three pairs of short cuts, and the two of a pair lie opposite each other. The dice shut one whole pair:\n\n```\nstart_random\n    percent_chance 33 #define OUTER_LOCKED\n    percent_chance 34 #define MIDDLE_LOCKED\n    percent_chance 33 #define INNER_LOCKED\nend_random\n```\n\nEach player therefore has the same shut door on his side. A second throw decides who starts on which side, so that no colour always has the same place.\n\nFairness means: whatever the dice give to one, they give to the other too.'),
 ('A shut short cut made of trees, how is that done?', 'A land with a terrain of forest, just as wide as the passage. In *Charybdis* it is mangrove, 55: ships cannot pass and soldiers cannot pass, until somebody cuts a way through.\n\n```\ncreate_land\n{\n  terrain_type 55\n  number_of_tiles 0\n  base_size 3\n  land_position 48 80\n  left_border 45\n  right_border 49\n  top_border 77\n  bottom_border 17\n  other_zone_avoidance_distance 0\n  zone 40\n}\n```\n\nThe other short cuts get shallows (4) instead. So the map changes while one plays, without a single line of XS. Whoever cuts first, owns the new road.'),
 ('What do the borders in a small create_land do? left_border 45 right_border 49 top_border 77 bottom_border 17', 'They build a fence around the land. The place is 48 80 and the land is small, so each border ends three percent beside it:\n\n- left: 48 - 3 = 45\n- right: 100 - 48 - 3 = 49\n- top: 80 - 3 = 77\n- bottom: 100 - 80 - 3 = 17\n\nThe right and the bottom border are counted from their own edge of the map, which is why one subtracts from 100.\n\nWith `number_of_tiles 0` the land stays as large as its `base_size` and does not grow. So it lies exactly where you want it. A hundred of these in a row, and you can draw whatever you like.'),
 ('How do I draw a curved road or river on a random map?', 'As a mosaic. Take the curve, for example a ring: x = 50 + 20 cos t, y = 50 + 20 sin t. Go along it in small steps, and put a little land at each step:\n\n```\ncreate_land { terrain_type SHALLOW number_of_tiles 0 base_size 3 land_position 70 50 left_border 67 right_border 27 top_border 47 bottom_border 47 other_zone_avoidance_distance 0 zone 50 }\n```\n\nThree rules:\n- The steps must be smaller than the stamp, or the line has holes. With `base_size 3` a stamp is seven tiles wide, and two percent of a Gigantic map are almost five tiles. So do not go further than two percent at a time.\n- All stamps get the **same zone**, or they push each other away.\n- Place the players first, and the line far enough from them.\n\nTell me the shape and I will write the whole map.'),
]
def rows():
    R = own() + others() + [(list(h), 'by hand') for h in HAND]; assert len({t[0] for t, _ in R}) == len(R) and max(sum(map(len, t)) for t, _ in R) < 30000, max(sum(map(len, t)) for t, _ in R); return R
if __name__ == '__main__':
  ALL = rows(); random.Random(2).shuffle(ALL)
  for FILE, R in (('stamps_v1', [r for r in ALL if 'map by' not in r[1]]), ('modern_v1', [r for r in ALL if 'map by' in r[1]])):
    (ROOT / f'next_class/{FILE}.jsonl').write_text(''.join(json.dumps({'contents': [{'role': 'model' if i % 2 else 'user', 'parts': [{'text': x}]} for i, x in enumerate(t)]}, ensure_ascii=False) + '\n' for t, _ in R), encoding='utf-8')
    with (ROOT / f'next_class/{FILE}_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'kind', 'source']); w.writerows([i, k, 'next_class/github_2026 (MIT, authors named there)' if ' by ' in k and k != 'by hand' else 'our own; technique from next_class/github_2026, rules from the guide by Zetnus'] for i, (_, k) in enumerate(R, 1))
    print(FILE, len(R), 'lessons; longest', max(sum(map(len, t)) for t, _ in R), dict(collections.Counter(k for _, k in R)))
