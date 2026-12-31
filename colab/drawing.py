"""Drawings: he says in a few lines what is to be drawn, and this program works out every point.

    river:  line WATER width 4 through 0 30, 30 42, 50 50, 70 58, 99 70
            spot SHALLOW radius 4 at 30 42
Places are percentages of the map: 0 0 is the west corner, 99 0 the north, 99 99 the east, 0 99 the south.
Every shape becomes many small `create_land` with `land_position`, as Zetnus drew Sheepfold and HenkDeSuperNerd his round worlds.
The pieces grow with the map, so that no gap opens on a large one. All this is a model of the game, not the game.
"""
import collections, functools, math, random, re
from pathlib import Path
import library

SIZES = {'TINY_MAP': 120, 'SMALL_MAP': 144, 'MEDIUM_MAP': 168, 'LARGE_MAP': 200, 'HUGE_MAP': 220, 'GIGANTIC_MAP': 240, 'LUDIKRIS_MAP': 480}
PIECES = (15, 9, 5, 3, 1)                    # percent of the map; how wide one piece may be
N = 100
FORM = {
 'line': 'line TERRAIN width 4 through 0 30, 50 50, 99 70',
 'ring': 'ring TERRAIN width 3 radius 24 around 50 50 gaps 4',
 'spot': 'spot TERRAIN radius 8 at 50 50',
 'edge': 'edge TERRAIN depth 15 from north'}
SIDES = {'southwest': lambda x, y: x, 'northeast': lambda x, y: 99 - x, 'northwest': lambda x, y: y, 'southeast': lambda x, y: 99 - y,      # the four sides
         'west': lambda x, y: (x + y) / 1.414, 'east': lambda x, y: (198 - x - y) / 1.414, 'north': lambda x, y: (99 - x + y) / 1.414, 'south': lambda x, y: (99 - y + x) / 1.414}      # the four corners
@functools.lru_cache(None)
def grounds(): return {r['name'] for r in library.rows('knowledge/rms/terrains_in_use.csv')}


Shape = collections.namedtuple('Shape', 'verb soil n points side')
base_for = lambda piece, size: math.ceil(piece * size / 100 / 2)        # 2 * base + 1 tiles cover the piece and one tile more
sea = lambda s: bool(re.search(r'WATER|OCEAN', s)) and not re.search(r'SHALLOW|BEACH', s)
wood = lambda s: bool(re.search(r'FOREST|JUNGLE|BAMBOO|MANGROVE|WOODS|PINE|OAK|PALM', s))
HARD = {'BLACK', 'DLC_BLACK'}                  # DLC_ROCK is no wall: Zetnus sets whole towns upon it in Sheepfold
wall = lambda s: sea(s) or s in HARD


def lines_of(text):
    fence = re.search(r'```\w*\n(.*?)```', text, re.S)
    return [l for l in (re.sub(r'/\*.*?\*/|^\s*(?:[-*•]|\d+[.)])\s+|\s*#.*$', '', l).strip().rstrip('.;') for l in (fence[1] if fence else text).splitlines()) if l]


def read(text):
    """([shapes], [what is wrong])"""
    shapes, wrong = [], []
    for l in lines_of(text):
        m = re.match(r'([a-z]+)\s+([A-Z][A-Z0-9_]*)\b(.*)', l)
        if not m or m[1] not in FORM:
            wrong.append(f"`{l[:70]}` is no drawing line. Each line begins with {', '.join(f'`{v}`' for v in FORM)}, then a terrain in capitals"); continue
        verb, soil, rest = m.groups(); n = {w: int(v) for w, v in re.findall(r'\b(width|radius|depth|height|gaps|rough)\s+(\d+)', rest)}
        place = re.split(r'\b(?:through|around|at)\b', rest, maxsplit=1); side = (re.search(r'\bfrom\s+(?:the\s+)?([a-z]+)', rest) or [0, ''])[1]
        points = [(int(a), int(b)) for a, b in re.findall(r'(\d+)\s+(\d+)', re.sub(r'\b(?:width|radius|depth|height|gaps|rough)\s+\d+', ' ', place[1]).replace(',', ' , '))] if len(place) > 1 else []
        need = {'line': ['width'], 'ring': ['width', 'radius'], 'spot': ['radius'], 'edge': ['depth']}[verb]
        lost = [w for w in need if w not in n]
        if soil not in grounds(): wrong.append(f'`{soil}` is no terrain that we know'); continue
        if lost or verb == 'line' and len(points) < 2 or verb in ('ring', 'spot') and len(points) != 1 or verb == 'edge' and side not in SIDES:
            wrong.append(f'`{l[:70]}` is not complete. Write it like this: `{FORM[verb]}`' + (f". The sides are {', '.join(SIDES)}" if verb == 'edge' else '')); continue
        if any(max(p) > 99 for p in points): wrong.append(f'`{l[:70]}`: places go from 0 to 99'); continue
        for w, low, high in (('width', 2, 20), ('radius', 2, 45), ('depth', 2, 45), ('height', 0, 7), ('gaps', 0, 12), ('rough', 0, 6)):
            if w in n and not low <= n[w] <= high: wrong.append(f'`{l[:70]}`: {w} goes from {low} to {high}'); n[w] = min(max(n[w], low), high)
        if n.get('height') and sea(soil): wrong.append(f'`{l[:70]}`: water cannot have a height')
        shapes.append(Shape(verb, soil, n, points, side))
    if not shapes and not wrong: wrong.append('there is no drawing')
    return shapes, wrong


def wave(rng, rough):
    """A slow, uneven swell, so that nothing looks drawn with a ruler."""
    parts = [(rough * rng.uniform(.3, .7) / k, k * rng.uniform(.8, 1.2), rng.uniform(0, 6.28)) for k in (1, 2, 3)]
    return lambda t: sum(a * math.sin(6.28 * f * t + p) for a, f, p in parts)


def bend(points):
    """A smooth way through all the points (Catmull-Rom), in small steps."""
    p = [points[0]] + points + [points[-1]]; out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        steps = max(4, int(math.dist(b, c) * 2))
        for i in range(steps):
            t = i / steps
            out.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return out + [points[-1]]


def cells(shape, seed):
    """All the places, as whole percentages, that the shape covers."""
    rng = random.Random(f'{seed} {shape}'); rough = shape.n.get('rough', 0 if shape.verb in ('ring', 'spot') else 2); swell = wave(rng, rough)
    grid = [(x, y) for x in range(N) for y in range(N)]
    if shape.verb == 'edge': return {(x, y) for x, y in grid if SIDES[shape.side](x, y) < shape.n['depth'] + swell((x - y) / 99 if shape.side in ('west', 'east') else (x + y) / 99 if shape.side in ('north', 'south') else (y if 'west' in shape.side and shape.side == 'southwest' or shape.side == 'northeast' else x) / 99)}
    if shape.verb in ('ring', 'spot'):
        cx, cy = shape.points[0]; r, half, out = shape.n['radius'], shape.n.get('width', 0) / 2, set(); gaps, turn = shape.n.get('gaps', 0), rng.uniform(0, 6.28)
        turn = math.pi / 4 if gaps in (2, 4) else turn; hole = 3.5 / max(r, 4)          # about seven percent of the map wide
        for x, y in grid:
            d, angle = math.dist((x, y), (cx, cy)), math.atan2(y - cy, x - cx)
            line = r + sum(rough * .5 * math.sin(k * angle + rng_p) / k for k, rng_p in ((2, turn), (3, turn * 2), (5, turn * 3)))
            if shape.verb == 'spot': inside = d <= line
            else: inside = abs(d - line) <= half and not any(abs((angle - turn - 6.2832 * g / gaps + math.pi) % 6.2832 - math.pi) < hole for g in range(gaps))
            if inside: out.add((x, y))
        return out
    way, half, out = bend(shape.points), shape.n['width'] / 2, set()
    for i, (x, y) in enumerate(way):
        a, b = way[max(0, i - 1)], way[min(len(way) - 1, i + 1)]; l = math.dist(a, b) or 1; t = i / len(way); s = swell(t) * min(1, 6 * t, 6 * (1 - t))     # it keeps its two ends
        x, y = x - (b[1] - a[1]) / l * s, y + (b[0] - a[0]) / l * s
        for u in range(int(x - half) - 1, int(x + half) + 3):
            for v in range(int(y - half) - 1, int(y + half) + 3):
                if 0 <= u < N and 0 <= v < N and math.dist((u, v), (x, y)) <= half + .2: out.add((u, v))
    return out


@functools.lru_cache(64)
def paint(text, seed=''):
    """{place: number of the shape that is seen there}: the later shape lies over the earlier."""
    seen = {}
    for i, s in enumerate(read(text)[0]):
        for c in cells(s, seed): seen[c] = i
    return seen


def cover(places):
    """[(middle, piece)]: few pieces that cover these places and nothing else."""
    left, out = set(places), []
    for piece in PIECES:
        h = piece // 2; around = [(a, b) for a in range(-h, h + 1) for b in range(-h, h + 1)]
        for x, y in sorted(left):
            block = {(x + a, y + b) for a, b in around}
            if block <= places and len(block & left) * 2 > len(block): out.append(((x, y), piece)); left -= block
    return out


# ---------------------------------------------------------------- where the towns can stand
def rooms(text, ground, seed=''):
    """([places apart from every sea and rock], how to tell which country a place belongs to)"""
    shapes, seen = read(text)[0], paint(text, seed); barred = {c for c, i in seen.items() if wall(shapes[i].soil)} if not sea(ground) else set()
    country, n = {}, 0
    for start in ((x, y) for x in range(N) for y in range(N)):
        if start in barred or start in country: continue
        n += 1; country[start] = n; row = collections.deque([start])
        while row:
            x, y = row.popleft()
            for c in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if 0 <= c[0] < N and 0 <= c[1] < N and c not in barred and c not in country: country[c] = n; row.append(c)
    return country


def towns(text, ground, seed='', apart=10):
    """Eight places for towns, the first four for one side and the last four for the other; [] if there is no room."""
    shapes, seen = read(text)[0], paint(text, seed)
    no = lambda s: wood(s) or wall(s) or bool(re.search('SHALLOW|BEACH|ICE', s))
    bad = {c for c, i in seen.items() if no(shapes[i].soil) or shapes[i].n.get('height')}
    # fords and woods bar the way here, so that the two sides are seen
    barred = {c for c, i in seen.items() if wall(shapes[i].soil) or 'SHALLOW' in shapes[i].soil or wood(shapes[i].soil)}
    n = 0; country = {}; size = collections.Counter()
    for start in ((x, y) for x in range(0, N) for y in range(0, N)):
        if start in barred or start in country: continue
        n += 1; country[start] = n; row = collections.deque([start])
        while row:
            x, y = row.popleft(); size[n] += 1
            for c in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if 0 <= c[0] < N and 0 <= c[1] < N and c not in barred and c not in country: country[c] = n; row.append(c)
    free = [(x, y) for x in range(12, 89, 2) for y in range(12, 89, 2) if (x, y) not in bad and not any((x + a, y + b) in bad for a in range(-apart, apart + 1, 2) for b in range(-apart, apart + 1, 2) if a * a + b * b <= apart * apart)]
    if len(free) < 8: return []
    def spread(options, many, taken=(), mirror=None):
        """Greedy: each next place as far as can be from the others. With `mirror`, each place comes with the one that faces it."""
        taken, mine = list(taken), []
        for _ in range(many):
            far = lambda c: min([math.dist(c, t) for t in taken] + ([math.dist(c, facing(c))] if mirror else []) or [99])
            best = max(options, key=lambda c: (min(far(c), 40), -abs(math.dist(c, (50, 50)) - 38)), default=None)
            if best is None or far(best) < 17: return None
            mine.append(best); taken += [best] + ([facing(best)] if mirror else [])
        return mine
    facing, open_ground = lambda c: (100 - c[0], 100 - c[1]), set(free)
    room = collections.Counter(country[c] for c in free); two = [c for c, k in room.most_common(2)]
    if len(two) == 2 and room[two[1]] > .4 * room[two[0]]:                 # a map in two halves: four towns in each, face to face if the land allows it
        one = spread([c for c in free if country[c] == two[0] and country.get(facing(c)) == two[1] and facing(c) in open_ground], 4, mirror=True)
        if one: return pairs(one, [facing(c) for c in one])
        one = spread([c for c in free if country[c] == two[0]], 4); other = one and spread([c for c in free if country[c] == two[1]], 4, one)
        if one and other: return pairs(one, other)
    ring = [c for c in free if 27 <= math.dist(c, (50, 50)) <= 48] or free
    half = spread([c for c in ring if facing(c) in open_ground], 4, mirror=True)
    eight = half + [facing(c) for c in half] if half else spread(ring, 8) or spread(free, 8)
    if not eight: return []
    eight.sort(key=lambda c: math.atan2(c[1] - 50, c[0] - 50))
    middle = lambda g: (sum(c[0] for c in g) / 4, sum(c[1] for c in g) / 4)
    cut = max(range(4), key=lambda k: math.dist(middle(eight[k:k + 4]), middle((eight * 2)[k + 4:k + 8])))
    return pairs((eight * 2)[cut:cut + 4], (eight * 2)[cut + 4:cut + 8])


def pairs(one, other):
    """The first of each side are the two that lie farthest apart: they play when there are only two."""
    a, b = max(((a, b) for a in one for b in other), key=lambda p: math.dist(*p))
    return [a] + [c for c in one if c != a] + [b] + [c for c in other if c != b]


def ford(country, sites):
    """The line that would lay a ford where two countries with towns come nearest to each other, as near the middle as may be."""
    places = sorted(((x, y) for x in range(4, 96) for y in range(4, 96) if (x, y) not in country), key=lambda c: math.dist(c, (50, 50)))
    for r in range(3, 13):
        round_it = [(a, b) for a in range(-r, r + 1) for b in range(-r, r + 1) if a * a + b * b <= (r - 1) ** 2]
        for x, y in places:
            if len({country.get((x + a, y + b)) for a, b in round_it} & sites) > 1: return f'spot SHALLOW radius {r} at {x} {y}'
    return 'spot SHALLOW radius 5 at 50 50'


# ---------------------------------------------------------------- what is wrong with a drawing
def faults(text, ground='GRASS', seed=''):
    shapes, out = read(text); out = list(dict.fromkeys(out))
    if not shapes: return out
    seen = paint(text, seed); much = collections.Counter(shapes[i].soil for i in seen.values())
    for soil, n in much.items():
        if n > 4500 and soil != ground: out.append(f'{soil} covers {n // 100} percent of the map: make it smaller')
    for i, s in enumerate(shapes):
        if s.soil == ground and not s.n.get('height') and not any(j < i and shapes[j].soil != ground for j in range(len(shapes))): out.append(f'`{s.verb} {s.soil}` is not seen, for the ground there is {ground} already')
        elif i not in seen.values(): out.append(f'`{s.verb} {s.soil}` is wholly hidden under a later line')
    if not towns(text, ground, seed): out.append('there is no room left for eight towns: leave more open ground, or make the shapes narrower')
    elif not sea(ground):
        country = rooms(text, ground, seed); sites = {country.get(t) for t in towns(text, ground, seed)}
        if len(sites) > 1: out.append(f'the players cannot reach each other on foot: add a ford across the water, such as `{ford(country, sites)}`, as the last line, or leave gaps')
    return out


# ---------------------------------------------------------------- the script
CONSTANTS = '\n'.join(f'{w} {label}\n' + '\n'.join(f'  #const PIECE_{p} {base_for(p, size)}' for p in PIECES) for w, (label, size) in zip(['if'] + ['elseif'] * 9, SIZES.items())) + '\nelse\n' + '\n'.join(f'  #const PIECE_{p} {base_for(p, 400)}' for p in PIECES) + '\nendif'
GUARD = """if 2_TEAM_GAME
  if TEAM0_SIZE0
    if TEAM1_SIZE5
      #define ODD_TEAMS
    elseif TEAM1_SIZE6
      #define ODD_TEAMS
    elseif TEAM2_SIZE5
      #define ODD_TEAMS
    elseif TEAM2_SIZE6
      #define ODD_TEAMS
    else
      #define TWO_SIDES
    endif
  endif
endif"""


def lands(text, seed=''):
    """The shapes as map script, one remark and many small lands for each."""
    shapes, seen, out = read(text)[0], paint(text, seed), []
    for i, s in enumerate(shapes):
        mine = {c for c, j in seen.items() if j == i}
        if not mine: continue
        high = f" base_elevation {s.n['height']}" if s.n.get('height') else ''
        out.append(f"/* {lines_of(text)[i] if len(lines_of(text)) == len(shapes) else s.verb + ' ' + s.soil} */")
        out += [f'create_land {{ terrain_type {s.soil} land_position {x} {y} base_size PIECE_{p} number_of_tiles 0{high} }}' for (x, y), p in cover(mine)]
    return '\n'.join(out)


def seats(places, soil, percent, base=9):
    """The eight towns at fixed places. Two teams of at most four stand on their own sides; all others take turns."""
    land = lambda c, whose: f'create_land {{ terrain_type {soil} land_position {c[0]} {c[1]} land_percent {percent} base_size {base} {whose} }}'
    turns = [c for pair in zip(places[:4], places[4:]) for c in pair]
    return ('if TWO_SIDES\n' + '\n'.join('  ' + land(c, f'assign_to AT_TEAM {1 + i // 4} 0 0') for i, c in enumerate(places)) + '\nelse\n' + '\n'.join('  ' + land(c, f'assign_to_player {i}') for i, c in enumerate(turns, 1)) + '\nendif')


def tight(text, seed=''):
    """Does every piece meet its neighbour on every size of map? {size: places left open}"""
    seen, out = paint(text, seed), {}
    for size in list(SIZES.values()) + [400]:
        tiles = set()
        for i in set(seen.values()):
            for (x, y), p in cover({c for c, j in seen.items() if j == i}):
                b = base_for(p, size); a, c = x * size // 100, y * size // 100
                tiles |= {(u, v) for u in range(a - b, a + b + 1) for v in range(c - b, c + b + 1)}
        out[size] = sum((x * size // 100 + k, y * size // 100 + l) not in tiles for x, y in seen for k in range(math.ceil(size / 100)) for l in range(math.ceil(size / 100)) if (x + 1, y) in seen and (x, y + 1) in seen and (x + 1, y + 1) in seen and len({seen[c] for c in ((x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1))}) == 1)
    return out


# ---------------------------------------------------------------- a picture, as the small map in the game stands
COLOURS = (('SHALLOW', (110, 170, 190)), ('WATER|OCEAN', (40, 85, 160)), ('BEACH', (225, 205, 150)), ('FOREST|JUNGLE|BAMBOO|MANGROVE|WOODS|PINE|OAK|PALM', (30, 85, 40)), ('GRASS_SNOW|DIRT_SNOW', (200, 212, 205)), ('SNOW', (235, 240, 245)), ('ICE', (175, 212, 235)), ('LEAVES', (135, 130, 60)), ('GRASS3', (130, 165, 80)), ('ROAD', (150, 130, 105)), ('ROCK|CLIFF|BLACK', (95, 90, 90)), ('DESERT|SAND', (222, 190, 125)), ('DIRT|CRACK|SAVANNAH', (160, 125, 80)), ('', (105, 150, 70)))
def picture(text, ground, places, file, seed='', px=6):
    from PIL import Image, ImageDraw
    colour = lambda s: next(c for want, c in COLOURS if re.search(want, s))
    shapes, seen = read(text)[0] if text else [], paint(text, seed) if text else {}
    flat = Image.new('RGB', (N * px, N * px), colour(ground)); d = ImageDraw.Draw(flat)
    for (x, y), i in seen.items():
        c, high = colour(shapes[i].soil), shapes[i].n.get('height', 0)
        if high and (x - y) % 4 == 0: c = tuple(int(v * .72) for v in c)                # high ground is hatched
        d.rectangle([x * px, y * px, x * px + px - 1, y * px + px - 1], fill=c)
    for i, (x, y) in enumerate(places): d.ellipse([(x - 2.5) * px, (y - 2.5) * px, (x + 2.5) * px, (y + 2.5) * px], fill=(190, 40, 40) if i < 4 else (240, 200, 40), outline=(20, 20, 20), width=2)
    flat.rotate(45, expand=True, fillcolor=(245, 243, 238), resample=Image.BICUBIC).save(file)      # 0 0 stands at the left, 99 0 at the top
