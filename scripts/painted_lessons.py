"""Lessons from three maps the owner brought (next_class/given_maps): arcs from the numbers of a shape tool, pictures painted with lands, repairs. Writes next_class/painted_v1.jsonl
python3 scripts/painted_lessons.py
Proofs: the arc formula gives all 432 places of the six ribs of Fossil exactly; the directions on the screen are read from two pictures of the game; the shrinking script leaves the painting of Comet the same; painted maps have no holes, lock nobody in and keep clear of the players. Our own maps were not played.
Acropolif stands upon an Acropolis map, and that family is kept for exams: only its painted f is used here."""
import contextlib, csv, io, json, math, random, re, subprocess, sys, tempfile
from pathlib import Path
import stamp_lessons as L
ROOT = Path(__file__).resolve().parent.parent; GIVEN = ROOT / 'next_class/given_maps'
read = lambda f: (GIVEN / f).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
FOSSIL, COMET, ACRO = read('Fossil_Nomad.rms'), read('Comet_V2.rms'), read('Acropolif.rms')
SIZES = (120, 144, 168, 200, 220, 240)

# ---- the arc tool
ARC = '''import math

def arc(radius, offset=0, turn=135, stretch=1, step=2.5, sweep=180):
    """Places on an arc, in percent of the map. offset moves it along its own axis, turn rotates it about the middle."""
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    places = []
    for k in range(int(sweep / step)):
        a = math.radians(k * step)
        x, y = radius * stretch * math.cos(a), radius * math.sin(a) + offset
        place = (math.floor(50 + x * c - y * s + .5), math.floor(50 + x * s + y * c + .5))
        if place not in places:
            places.append(place)
    return places

def lands(places, terrain, base=4):
    return '\\n'.join(f'create_land {{ base_size {base} land_position {x} {y} terrain_type {terrain} number_of_tiles 0 }}' for x, y in places)
'''
T = {}; exec(ARC, T); arc, lands = T['arc'], T['lands']
RIBS = []
for m in re.finditer(r'/\* (Rib \w+) v5: I: ([\d.]+) R: ([\d.]+) XO: 0 YO: (-?[\d.]+) OA: (\d+) XS: ([\d.]+) YS: 1 .*?\*/\n((?:create_land.*\n)+)', FOSSIL):
    pts = [tuple(map(int, p)) for p in re.findall(r'land_position (\d+) (\d+)', m[7])]; I, R, YO, OA, XS = map(float, m.groups()[1:6])
    assert len(pts) == 72 and arc(R, YO, OA, XS, I) == list(dict.fromkeys(pts)), m[1]; RIBS.append((m[1], R, YO, XS, len(set(pts))))
assert len(RIBS) == 6
n = lambda v: f'{v:g}'

# ---- pictures painted upright on the screen
def place(col, row, w, h):
    u, v = col - w // 2, row - h // 2; return 50 + u - 2 * v, 50 + u + 2 * v      # twice the step for the height: the screen shows the map half as high as wide
PICS = {
 'V': ('the letter V', 'FOREST', 'forest', '''
###...........###
###...........###
.###.........###.
.###.........###.
..###.......###..
..###.......###..
...###.....###...
...###.....###...
....###...###....
....####.####....
....#########....
.....#######.....
......#####......
......#####......
.......###.......
.......###.......
........#........'''),
 'anchor': ('an anchor', 'MED_WATER', 'water', '''
......###......
.....#####.....
......###......
......###......
...#########...
...#########...
......###......
......###......
......###......
......###......
##....###....##
###...###...###
####..###..####
.#############.
..###########..
....#######....
......###......'''),
 'sword': ('a sword', 'FOREST', 'forest', '''
......#......
.....###.....
.....###.....
.....###.....
.....###.....
.....###.....
.....###.....
.....###.....
.....###.....
.....###.....
.....###.....
.....###.....
.###########.
.###########.
.....###.....
.....###.....
....#####....
.....###.....'''),
 'trident': ('the trident of Neptune', 'MED_WATER', 'water', '''
##......##......##
##......##......##
##......##......##
##......##......##
##......##......##
##......##......##
##################
##################
........##........
........##........
........##........
........##........
........##........
........##........
........##........
........##........'''),
}
PAINT = '''def paint(picture, terrain, base='DOT'):
    rows = picture.strip().split('\\n')
    h, w = len(rows), max(map(len, rows))
    out = []
    for r, row in enumerate(rows):
        for c, sign in enumerate(row):
            if sign == '#':
                u, v = c - w // 2, r - h // 2
                out.append(f'create_land {{ terrain_type {terrain} number_of_tiles 0 base_size {base} land_position {50 + u - 2 * v} {50 + u + 2 * v} other_zone_avoidance_distance 0 zone 50 }}')
    return '\\n'.join(out)
'''
T2 = {}; exec(PAINT, T2); paint = T2['paint']
DOTS = {120: 2, 144: 2, 168: 2, 200: 3, 220: 3, 240: 4, 480: 7}      # smallest squares that leave no gap with these steps
DOT = '''/* The little squares grow with the map, so that the strokes have no gaps */
if LUDIKRIS_MAP
  #const DOT 7
elseif GIGANTIC_MAP
  #const DOT 4
elseif HUGE_MAP
  #const DOT 3
elseif LARGE_MAP
  #const DOT 3
else
  #const DOT 2
endif
'''
def prove(pic):
    rows = pic.strip().split('\n'); h, w = len(rows), max(map(len, rows)); pts = [place(c, r, w, h) for r, row in enumerate(rows) for c, q in enumerate(row) if q == '#']
    assert [tuple(map(int, m)) for m in re.findall(r'land_position (\d+) (\d+)', paint(pic, 'X'))] == pts
    for x, y in pts:
        assert math.hypot(x - 50, y - 50) <= 26, (x, y)      # players stand at 40
    holes = False
    for size, b0 in DOTS.items():
        on = {(round(x * size / 100) + i, round(y * size / 100) + j) for x, y in pts for i in range(-b0, b0 + 1) for j in range(-b0, b0 + 1)}
        seen, todo = {(0, 0)}, [(0, 0)]
        while todo:
            a, b = todo.pop()
            for q in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if 0 <= q[0] < size and 0 <= q[1] < size and q not in on and q not in seen: seen.add(q); todo.append(q)
        hole = [(a, b) for a in range(size) for b in range(size) if (a, b) not in on and (a, b) not in seen]; assert len(hole) <= size // 12, (size, len(hole)); holes |= bool(hole)
        for a, b in hole:       # shut in, but never inside a stroke: one of the four signs around it must be empty
            x, y = a * 100 / size - 50, b * 100 / size - 50; u, v = math.floor((x + y) / 2 + w // 2), math.floor((y - x) / 4 + h // 2)
            assert not all(0 <= q < h and 0 <= p < len(rows[q]) and rows[q][p] == '#' for p in (u, u + 1) for q in (v, v + 1)), (size, 'a gap in a stroke', u, v)
        start = next(iter(on)); got, todo = {start}, [start]
        while todo:
            a, b = todo.pop()
            for q in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if q in on and q not in got: got.add(q); todo.append(q)
        assert got == on, 'the picture falls into pieces'
    return len(pts), holes
def frame(title, note, body, hills=''):
    t = L.rms('ring', 'forest')[0]; head = f'/* {title} */\n/* {note} */\n\n'; i = t.index('<PLAYER_SETUP>'); j = t.index('/* The line, stamp by stamp */'); k = t.index('<ELEVATION_GENERATION>')
    t = head + t[i:j] + body + '\n\n' + t[k:]
    if hills: t = t.replace('<ELEVATION_GENERATION>\n', '<ELEVATION_GENERATION>\n' + hills + '\n', 1)
    assert t.rstrip().endswith('/* Vitruvio Factum */') and not L.checked(t), L.checked(t); return t
SCREEN = 'The map stands on its corner on the screen: `0 0` is the left tip, `100 0` the top, `100 100` the right tip, `0 100` the bottom.'
def maps():
    out = []
    for name, (what, terrain, kind, pic) in PICS.items():
        pic = pic.strip(); k, holes = prove(pic); body = DOT + f'\n/* The picture: {k} small lands */\n' + paint(pic, terrain)
        t = frame(f'{name.title()} of {kind}', f'{k} small lands paint {what}, upright on the screen', body)
        out.append(([f'Paint {what} in {kind} in the middle of a random map. It should stand upright when I look at the map.',
          f'I drew it first with signs:\n\n```\n{pic}\n```\n\nEach `#` becomes one little land. ' + SCREEN + f' Therefore a step to the right adds 1 to both numbers, and a step down takes 2 from the first and adds 2 to the second. Two, because the screen shows the map only half as high as it is wide. So the picture stands upright, not askew and not squashed.\n\n```rms\n{t.strip()}\n```\n\n'
          f'The lands overlap, and `DOT` makes them larger on larger maps, so the strokes have no gaps on any size from Tiny to Ludicrous{" (on some sizes a few tiles of ground remain enclosed in a narrow corner)" if holes else ""}. The players stand in a circle well outside, and {"the wood can be cut, so a shape of forest opens in the late game" if kind == "forest" else "ships have little use here: the water is a picture and an obstacle"}. I calculated all this; I have not played it.'], 'a whole painted map'))
    ribs = [('spine', [(50 + d, 50 + d) for d in range(-17, 18, 1)])] + [(f'rib {i}', arc(r, o, 135, 1.6)) for i, (r, o) in enumerate(((5, 13), (7, 4), (7, -5), (5, -13)), 1)]
    for _, p in ribs:
        for x, y in p: assert math.hypot(x - 50, y - 50) <= 27, (x, y)
    body = '\n\n'.join(f'/* {a.capitalize()} */\n' + lands(p, 'DIRT', 2 if a != 'spine' else 3) for a, p in ribs)
    for size in SIZES:
        for a, p in ribs:
            q = [(round(x * size / 100), round(y * size / 100)) for x, y in p]; assert all(max(abs(b[0] - c[0]), abs(b[1] - c[1])) <= 5 for b, c in zip(q, q[1:])), (size, a)
    t = frame('Bones of the Titan', 'A spine and four ribs rise out of the grass; technique from Fossil by BPDrej', body, 'create_elevation 5 { base_terrain DIRT number_of_tiles 10000 number_of_clumps 9320 set_scale_by_size set_scale_by_groups enable_balanced_elevation }')
    out.append((['I saw a map with a giant skeleton in the ground, a spine with ribs that are ridges. Make me a smaller one in the middle of the map, for a normal start with a Town Center.',
      f'You speak of *Fossil* by BPDrej, I believe. This one is my own, built with that idea:\n\n```rms\n{t.strip()}\n```\n\nHow the bones are made:\n- The spine is a row of little lands with equal numbers, `33 33` to `67 67`. ' + SCREEN + ' So it lies level from left to right.\n- Each rib is half an ellipse, calculated and turned by 135 degrees, so that it is open to the right.\n- All bones are `DIRT` and the rest is grass. `create_elevation` with `base_terrain DIRT` therefore lifts only the bones. That works because the dirt was laid in `<LAND_GENERATION>`; the hills do not see terrains made later.\n\nUnits walk over the bones. They are high ground, not walls: whoever holds a rib fights from above. I have calculated the places, not played the map.'], 'a whole map after an idea of BPDrej'))
    return out

# ---- arcs on demand
def arcs():
    out = []
    for name, r, o, xs, k in (RIBS[0], RIBS[2], RIBS[5]):
        p = arc(r, o, 135, xs); out.append(([f'In the map Fossil I found the comment `{name} v5: I: 2.5 R: {n(r)} XO: 0 YO: {n(o)} OA: 135 XS: {n(xs)} YS: 1`. What do these numbers mean, and can you give me the lands?',
          f'They are what the author, BPDrej, fed to a shape tool. I tested this reading on the map itself, and it gives every place of all six ribs exactly:\n\n- **I**: one land every 2.5 degrees, 72 for half a circle\n- **R**: the radius, {n(r)} percent of the map\n- **XS, YS**: stretch; {n(xs)} times as wide as deep\n- **XO, YO**: moved before the turn; {n(o)} here\n- **OA**: the whole turned by 135 degrees about the middle\n\nThe steps for each angle a = 0, 2.5, 5 ...:\n1. x = {n(r)} · {n(xs)} · cos a, y = {n(r)} · sin a {"+" if o >= 0 else "-"} {n(abs(o))}\n2. turn: X = x · cos 135° - y · sin 135°, Y = x · sin 135° + y · cos 135°\n3. add 50 to both and round\n\nRounding makes some places equal. I leave the doubles out, so {k} lands remain of 72:\n\n```\n{lands(p, "GRAVEL")}\n```\n\n`GRAVEL` needs `#const GRAVEL 70` above, as in that map. What A, F and SF stand for I do not know; they are 0 everywhere in it.'], 'numbers of Fossil by BPDrej'))
    for ask, terrain, kw, why in (('a crescent of forest, open to the right of the screen, in the middle of the map', 'FOREST', dict(radius=14, turn=135, offset=0, stretch=1.3, step=4), 'open to the right'), ('a crescent of water, open to the left of the screen, in the middle of the map', 'MED_WATER', dict(radius=14, turn=315, offset=0, stretch=1.3, step=4), 'open to the left'), ('an arch of forest, open to the bottom of the screen, like a bridge', 'FOREST', dict(radius=14, turn=225, offset=0, stretch=1.3, step=4), 'open to the bottom'), ('a bowl of water, open to the top of the screen', 'MED_WATER', dict(radius=14, turn=45, offset=0, stretch=1.3, step=4), 'open to the top')):
        p = arc(**kw); mid, end = p[len(p) // 2], [(p[0][i] + p[-1][i]) / 2 for i in (0, 1)]; dx, dy = end[0] - mid[0], end[1] - mid[1]; right, up = dx + dy, dx - dy
        got = ('right' if right > 0 else 'left') if abs(right) > abs(up) else ('top' if up > 0 else 'bottom'); assert why.endswith(got), (why, got, mid, end)
        for size in SIZES:
            q = [(round(x * size / 100), round(y * size / 100)) for x, y in p]; assert all(max(abs(a[0] - b[0]), abs(a[1] - b[1])) <= 9 for a, b in zip(q, q[1:])), (ask, size)
        out.append(([f'Give me only the lands for {ask}.', f'```\n{lands(p, terrain)}\n```\n\nPut them into `<LAND_GENERATION>`, after the players.\n\nIt is half an ellipse, {n(kw["radius"] * kw["stretch"])} percent to each side and {kw["radius"]} deep, with a land every {kw["step"]} degrees, turned by {kw["turn"]} degrees. ' + SCREEN + f' With this turn the arc is {why}. Add 90 to the turn and it opens on the next side.'], 'an arc on demand'))
    return out

# ---- shrinking a painted map
SHRINK = '''import re, sys

text = open(sys.argv[1], encoding='utf-8', errors='replace').read()
parts = re.split(r'^(?:if|elseif) (P\\d)\\n', text, flags=re.M)
head, names, bodies = parts[0], parts[1::2], parts[2::2]
bodies[-1], tail = bodies[-1].split('\\nendif\\n', 1)

def split(body):
    lines = [l for l in body.strip().split('\\n') if l.strip()]
    return [l for l in lines if 'assign_to' not in l], [l for l in lines if 'assign_to' in l]

pictures, players = zip(*(split(b) for b in bodies))
common = set(pictures[0]).intersection(*pictures[1:])
out = head + '/* The picture, the same for every number of players */\\n'
out += '\\n'.join(l for l in dict.fromkeys(pictures[0]) if l in common) + '\\n/* What differs */\\n'
for i, name in enumerate(names):
    extra = [l for l in dict.fromkeys(pictures[i]) if l not in common]
    out += ('if ' if i == 0 else 'elseif ') + name + '\\n' + '\\n'.join(extra + players[i]) + '\\n'
open(sys.argv[2], 'w', encoding='utf-8').write(out + 'endif\\n' + tail)
'''
def branches(t):
    P = re.split(r'^(?:if|elseif) (P\d)\n', t, flags=re.M); first = [l for l in P[0].split('\n') if l.startswith('L {')]; out = {}
    for a, b in zip(P[1::2], P[2::2]):
        l = [x for x in first + b.split('\nendif\n')[0].split('\n') if x.startswith('L {')]; out[a] = ({x for x in l if 'assign_to' not in x}, [x for x in l if 'assign_to' in x])
    return out
def shrink():
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / 's.py').write_text(SHRINK); subprocess.run([sys.executable, '-I', str(Path(d) / 's.py'), str(GIVEN / 'Comet_V2.rms'), str(Path(d) / 'o.rms')], check=True); new = (Path(d) / 'o.rms').read_text()
    a, b = branches(COMET), branches(new); assert set(a) == {'P2', 'P4', 'P6', 'P8'} == set(b) and all(a[k] == b[k] for k in a); assert new.count('\nendif\n') == COMET.count('\nendif\n') and new.rstrip().split('\n')[-1] == COMET.rstrip().split('\n')[-1]; return len(COMET), len(new)
def hand():
    big, small = shrink(); assert re.search(r'#const L 32\n', COMET) and 'create_land' not in COMET and set(re.findall(r'create_object (\w+)', COMET)) == {'TOWN_CENTER'}
    f = re.findall(r'create_land\s*\{\s*terrain_type\s+(WATER|SNOW)\s+land_position (\d+) (\d+)\s+base_size 1\s+number_of_tiles 0\s*\}', ACRO); assert len(f) == 787 and sum(x[0] == 'SNOW' for x in f) == 175
    vil = FOSSIL[FOSSIL.index('create_object VILLAGER'):FOSSIL.index('create_object DLC_GOAT')].rstrip(); assert vil.endswith('}\nendif') and len(re.findall(r'\bif\b', vil)) == 1 and vil.count('endif') == 2
    rock = re.findall(r'create_object ROCK2\n\{.*?\n\}', FOSSIL, re.S)[1]; assert 'number_of_objects \n' in rock
    assert len(re.findall(r'\bactor_area\b', FOSSIL)) == 0 and 'avoid_actor_area 66' in FOSSIL
    L1, L2 = (next(l for l in COMET.split('\n') if l.startswith(a)) for a in ('L { land_percent', 'L { terrain_type DIRT'))
    return [
     (['Where on the screen is land_position 20 80? I never know which corner is which.', SCREEN + '\n\nSo `20 80` lies near the bottom, a little above the lowest tip.\n\nA simple way to reckon it:\n- **right or left:** add the two numbers. Above 100 is right of the middle, below is left.\n- **up or down:** first minus second. Positive is above the middle, negative below.\n\nFor `20 80`: the sum is 100, so neither left nor right; 20 - 80 = -60, so well down.'], 'directions on the screen'),
     (['I painted a letter with lands and in the game it lies askew. Why?', 'Because you drew on a square with level edges, and the game shows that square standing on its corner. Everything is turned by 45 degrees.\n\nTurn the picture beforehand. Count from the middle of your drawing: `u` steps to the right, `v` steps down. Then\n\n```\nland_position (50 + u - 2v) (50 + u + 2v)\n```\n\nReckon the two numbers and write only the results into the script. One step right adds 1 to both; one step down takes 2 from the first and adds 2 to the second. The 2 is there because the map is shown half as high as it is wide; with 1 your letter would be upright but squashed.'], 'directions on the screen'),
     (['Write me a little Python tool that turns a drawing made of # signs into lands for a random map.', f'```python\n{PAINT}\n\nprint(paint("""\n#####\n#....\n###..\n#....\n#....\n""", \'FOREST\'))\n```\n\nEach `#` becomes a land. ' + SCREEN + ' The tool takes that into account, and also that the screen shows everything half as high, so the picture stands upright in its true form.\n\n- `DOT` is the size of the little squares. One step of the picture is 1 percent to the side and 2 down, which is more tiles on a larger map, so the squares must grow with it. Write this above the lands:\n\n```\n' + DOT + '```\n\n- Make the strokes two or three signs thick, or thin gaps close up on a small map.\n- Keep the drawing within about 17 signs each way, if the players stand in a circle of radius 40.\n- Lands that come later lie on top. Paint the background first.\n\nPut the output into `<LAND_GENERATION>` after the players.'], 'a tool'),
     (['I need a Python script that gives me curved ridges or rivers as lands for my map.', f'```python\n{ARC}\n\nprint(lands(arc(radius=18, stretch=2.25), \'DIRT\'))\n```\n\nThe arguments:\n- `radius`: how deep the arc is, in percent of the map\n- `stretch`: how many times wider it is\n- `offset`: pushes it along its axis, so that several stand one behind the other\n- `turn`: 135 opens it to the right of the screen, 225 to the bottom, 315 to the left, 45 to the top\n- `step`: degrees between two lands. Large arcs need small steps.\n\nI tested it against a real map, *Fossil* by BPDrej. With the numbers in the comments there it gives every one of its six ribs, place for place.'], 'a tool'),
     (['How can the ribs in BPDrej\'s Fossil map be hills, exactly in the shape of the ribs?', 'In two steps. First the bones are laid as lands of gravel. Then the hills are allowed only there:\n\n```\n<ELEVATION_GENERATION>\ncreate_elevation 5\n{\n  base_terrain GRAVEL\n  number_of_tiles 10000\n  number_of_clumps 9320\n  set_scale_by_size\n  set_scale_by_groups\n  enable_balanced_elevation\n}\n```\n\nThere are far more tiles and clumps than the gravel has room for, so nearly all of it is lifted. Around it lies dry grass, which is not `GRAVEL`, and stays flat.\n\nThe gravel must come from `<LAND_GENERATION>`. Hills are made before `<TERRAIN_GENERATION>`, so they do not see a terrain that is painted there.\n\nAfterwards the map paints the high parts in another colour with `height_limits 5 7`. That makes the ridges easy to see.'], 'reading Fossil by BPDrej'),
     ([f'Something is off in this piece of a nomad map, but I do not see it.\n\n```\n{vil}\n```', 'One `endif` too many. There is one `if` (`LUDIKRIS_MAP`) and its `endif` stands inside the brackets. The second, after the closing bracket, closes nothing.\n\n```\n' + vil[:-len('\nendif')] + '\n```\n\nPerhaps the villagers once stood inside a condition themselves. If that was the wish, put the `if` back in front and keep the `endif`.\n\nCount them whenever you remove a condition: as many `endif` as `if`. An `elseif` or `else` needs none.'], 'a repair from Fossil by BPDrej'),
     ([f'Check this please.\n\n```\n{rock}\n```', '`number_of_objects` has no number. The game expects one there, and the next thing it finds is the word `number_of_groups`. I cannot promise what it makes of that, so do not leave it to chance:\n\n```\n' + rock.replace('number_of_objects ', 'number_of_objects 3') + '\n```\n\nI took 3 because the other rocks of that map, those with `set_loose_grouping`, also come in threes. For single rocks write 1.'], 'a repair from Fossil by BPDrej'),
     (['My berries have `avoid_actor_area 66`, but they stand right beside the other things. I have no other line with 66.', 'Then there is nothing to avoid. The number is only a name, and somebody must first bear it:\n\n```\ncreate_object GOLD\n{\n  set_place_for_every_player\n  set_gaia_object_only\n  number_of_objects 7\n  set_tight_grouping\n  min_distance_to_players 11\n  max_distance_to_players 14\n  actor_area 66\n  actor_area_radius 8\n}\ncreate_object FORAGE\n{\n  set_gaia_object_only\n  number_of_objects 6\n  set_tight_grouping\n  avoid_actor_area 66\n}\n```\n\n`actor_area 66` draws the circle around the gold, `avoid_actor_area 66` keeps the berries out of it. The gold must be created **first**. Such a lonely `avoid_actor_area` is often left behind when one copies an object from another map.'], 'from Fossil by BPDrej'),
     ([f'This map file is {big // 1000} KB long. It has four parts, `if P2`, `elseif P4`, `elseif P6`, `elseif P8`, and each paints the same picture with 3,700 lands. Only the player lands differ. Can it be made smaller?', f'Yes. Paint once, and let only the players depend on the condition:\n\n```\n/* the picture, once */\nL {{ ... }}\n\nif P2\n  /* player lands for two */\nelseif P4\n  /* player lands for four */\nendif\n```\n\nThis script does it, and looks for itself which lands are common to all parts:\n\n```python\n{SHRINK}```\n\n`python3 shrink.py Comet_V2.rms Comet_small.rms`\n\nI ran it on *Comet V2* by BPDrej: {big:,} signs became {small:,}, and for each number of players exactly the same lands remain. One part had a land more than the others, and that is kept as well. Their **order** changes, which matters only where lands of different terrain lie on top of each other, so look at the map once afterwards. Keep the author\'s name in it.'], 'shrinking Comet by BPDrej'),
     ([f'What does `L` mean in this map?\n\n```\n#const L 32\n...\n{L1}\n{L2}\n```', 'It stands for `create_land`. The author, BPDrej, gives the name `L` the number 32 and then writes `L { ... }` for every land; the word `create_land` occurs nowhere in the file. With thousands of lands this saves much space.\n\nI must be honest: I know this from that one map. The guide by Zetnus does not describe it, and none of the other maps I have read does it. So it seems that the game takes the number of a command in place of its word, but I would not build upon it. In my own maps I write `create_land`. A checker would also call every such line unknown.'], 'reading Comet by BPDrej'),
     (['Is Comet V2 by BPDrej a complete map for playing?', 'As I read the file: no, rather a painting with players in it. It paints a comet with a green tail and a ring of dirt, and sets each player down at a fixed place. But its only object is `TOWN_CENTER`. I find no villagers, no scout, no gold, no stone, no wood, no sheep. `<ELEVATION_GENERATION>` and `<TERRAIN_GENERATION>` are empty.\n\nTo play on it one would have to add at least the villagers, a scout, food, gold, stone and forests. The comet can stay as it is. Tell me if I shall write that part; the name of the author remains in the file.'], 'reading Comet by BPDrej'),
     (['If I paint with one land per percent of the map, how large must base_size be?', 'The squares must be at least as wide as the steps. One percent is a hundredth of the side; a land is 2 · `base_size` + 1 tiles wide.\n\n| map | side | 1 percent | smallest base_size for a full grid |\n|---|---|---|---|\n| Tiny | 120 | 1.2 tiles | 1 (3 tiles) |\n| Medium | 168 | 1.7 | 1 |\n| Large | 220 | 2.2 | 1 |\n| Giant | 240 | 2.4 | 1 |\n| Ludicrous | 480 | 4.8 | 2 (5 tiles) |\n\nWith `base_size 1` a picture would therefore break into a grid of dots on Ludicrous.\n\nThis is for a grid in which every percent is filled. If the picture is turned so as to stand upright on the screen, its points lie like the black fields of a chessboard and the gaps are wider. Then take 2, and 5 on Ludicrous. If you also draw the height with double steps, so that the picture is not squashed, take 2 up to Medium, 3 on the next two sizes, 4 on Giant and 7 on Ludicrous.\n\nAlso write `number_of_tiles 0`. Otherwise each land grows beyond its square, and the edges blur.'], 'reckoning'),
     (['How did somebody get the Facebook logo into an Acropolis map?', 'With very many small lands. In *Acropolif* by hszemi the picture consists of 787: 612 of water for the blue disc and 175 of snow for the white f. Each looks like this:\n\n```\ncreate_land\n{\n  terrain_type  SNOW\n  land_position 33 64\n  base_size 1\n  number_of_tiles 0\n}\n```\n\nNobody typed that. The head of the file says that it was made with a tool, image-to-rms.aoe2.se, which turns a picture into such lands. The guide by Zetnus mentions a tool of this kind too.\n\nIf you want to do the same:\n- Use few colours and broad strokes. One percent of the map is the finest point.\n- Each colour becomes a terrain. Water and snow give a strong contrast; snow is also walkable.\n- Keep the picture away from the players.\n- Be careful with trademarks if you publish it. Your own badge is safer, and more beautiful.'], 'reading Acropolif by hszemi'),
    ]
def rows():
    R = maps() + arcs() + hand(); assert len({t[0] for t, _ in R}) == len(R) and max(sum(map(len, t)) for t, _ in R) < 30000
    for t, _ in R:
        assert all(x.count('```') % 2 == 0 for x in t)
        assert not any(w in x for x in t for w in ('{DOT}', '{SHRINK}', '{SCREEN}', '{ARC}', '{PAINT}'))
    return R
if __name__ == '__main__':
    R = rows(); random.Random(4).shuffle(R)
    (ROOT / 'next_class/painted_v1.jsonl').write_text(''.join(json.dumps({'contents': [{'role': 'model' if i % 2 else 'user', 'parts': [{'text': x}]} for i, x in enumerate(t)]}, ensure_ascii=False) + '\n' for t, _ in R), encoding='utf-8')
    with (ROOT / 'next_class/painted_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'kind', 'source']); w.writerows([i, k, 'next_class/given_maps (authors named there); rules from the guide by Zetnus, own words'] for i, (_, k) in enumerate(R, 1))
    print('painted_v1', len(R), 'lessons; longest', max(sum(map(len, t)) for t, _ in R), 'comet', shrink())
