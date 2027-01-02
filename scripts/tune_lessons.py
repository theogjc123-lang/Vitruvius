"""Small wishes about a real map: more gold, fewer wolves, thinner woods, lower hills. Writes next_class/tune_v1.jsonl, its _sources.csv and next_class/exam_tune.jsonl.

    python3 scripts/tune_lessons.py
    python3 scripts/tune_lessons.py mark answers.jsonl

Every map is real and changed by program in one to three numbers. What each number does is from Zetnus's guide, command by command; where the asker named no number, the answer says that the choice is ours."""
import collections, csv, json, random, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import grow_lessons as L
W, G, S, V, D = L.W, L.G, L.S, L.V, L.D; EACH, OUT, fence, KNOWN = L.EACH, L.OUT, L.fence, L.KNOWN
MINE = ' The number is my choice; change it as you like.'
NAMES = {'GOLD': 'gold', 'STONE': 'stone', 'FORAGE': 'berry bushes', 'SHEEP': 'sheep', 'DEER': 'deer', 'BOAR': 'boars', 'RELIC': 'relics', 'WOLF': 'wolves'}
def name(o): return NAMES.get(o) or V.called(o) + ('' if V.called(o).endswith(('s', 'fish')) else 's')


def bare(t): return re.sub(r'/\*.*?\*/', lambda m: ' ' * len(m[0]), t, flags=re.S)
def get(t, a):
    """The one plain number behind this attribute, or None"""
    m = re.findall(rf'\b{a}\s+(-?\d+)\b', bare(t)); return int(m[0]) if len(m) == 1 and len(re.findall(rf'\b{a}\b', bare(t))) == 1 else None
def put(t, a, n):
    m = re.search(rf'\b{a}\s+(-?\d+)\b', bare(t)); return t[:m.start(1)] + str(n) + t[m.end(1):]
def add(t, line):
    """A new line at the end of the block"""
    i = t.rindex('}'); before = t[:i].rstrip(); last = before.split('\n')[-1]; gap = re.match(r'\s*', last)[0] if '{' not in last else '  '; return f'{before}\n{gap}{line}\n{re.match(r"[ ]*", t[i - len(t[:i]) + len(t[:i].rstrip(" ")):])[0]}}}'
def many(t): return ' The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.' if 'set_scaling_to_map_size' in bare(t) else ' That is for one player: `set_scaling_to_player_number` multiplies it.' if 'set_scaling_to_player_number' in bare(t) else ''


# Each way: (kind, new block, exact wish, vague wish, what changed, (attribute, number)) for a block that stands alone in its map
def ways(x, rng):
    t = x['text']; w = bare(t).split(); o = x['names'][0]; out = []; say = lambda *a: out.append(a); plain = not {'if', 'start_random'} & set(w) and 'rnd(' not in t; n, g, lo, hi = (get(t, a) for a in ('number_of_objects', 'number_of_groups', 'min_distance_to_players', 'max_distance_to_players'))
    if x['section'] == 'OBJECTS_GENERATION' and plain and x['kind'] == 'block':
        each = EACH in w; who = name(o)
        if o == 'RELIC':
            k, a = (g, 'number_of_groups') if g and (n or 1) == 1 else (n, 'number_of_objects')
            if k and k < 30 and not (g and n and g > 1 and n > 1):
                m = rng.choice([v for v in (3, 5, 7, 8, 9, 11) if v != k]); say('relics', put(t, a, m), f'I want {m} relics instead of {k}.', f'{"More" if m > k else "Fewer"} relics, please.', f'`{a}` was {k} and is now {m}.' + many(t), (a, m))
            if lo: m = lo + rng.choice([8, 10, 15]); say('relics farther', put(t, 'min_distance_to_players', m), f'The relics must lie at least {m} tiles from every town.', 'The relics lie too near the towns. Push them out.', f'`min_distance_to_players` was {lo} and is now {m}. It is measured from the middle of each player\'s land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play.', ('min_distance_to_players', m))
            s = get(t, 'temp_min_distance_group_placement')
            if s: m = s + rng.choice([6, 10, 12]); say('relics scattered', put(t, 'temp_min_distance_group_placement', m), f'Keep the relics {m} tiles apart.', 'The relics lie in a heap. Scatter them.', f'`temp_min_distance_group_placement` was {s} and is now {m}. It keeps the relics apart from each other, and troubles nothing that is placed later.', ('temp_min_distance_group_placement', m))
        elif o in ('GOLD', 'STONE', 'FORAGE', 'SHEEP', 'DEER', 'BOAR') and each:
            if n and n > 1 and not (g and g > 1) and 'group_variance' not in w:
                m = n + rng.choice([v for v in (-2, -1, 1, 2, 3) if n + v > 1]); more = m > n; say(f'{who} at home', put(t, 'number_of_objects', m), f'Every player should have {m} {who}{" piles" if o in ("GOLD", "STONE") else ""} here, not {n}.', f'{("A little more" if more else "A little less") if o in ("GOLD", "STONE") else ("A few more" if more else "Fewer")} {who} for every player.', f'`number_of_objects` was {n} and is now {m}. `{EACH}` gives it to all alike, so the game stays fair.', ('number_of_objects', m))
            if lo and hi and hi > lo and o in ('GOLD', 'STONE', 'FORAGE', 'DEER', 'BOAR'):
                d = rng.choice([-4, -3, 3, 4, 6]); a, b = lo + d, hi + d
                if a >= 6: say(f'{who} nearer or farther', put(put(t, 'min_distance_to_players', a), 'max_distance_to_players', b), f'The {who} should lie {a} to {b} tiles from the town.', f'Bring the {who} {"nearer to" if d < 0 else "farther from"} the towns.', f'The ring was {lo} to {hi} tiles and is now {a} to {b}. I moved both numbers: if the least were greater than the most, nothing would be placed at all.', ('min_distance_to_players', a))
            if o in ('GOLD', 'STONE') and 'resource_delta' not in w and 'second_object' not in w: m = rng.choice([100, 200, 300, -100]); say('richer piles', add(t, f'resource_delta {m}'), f'Each pile of this {who} should hold {abs(m)} {"more" if m > 0 else "less"}.', f'Make these {who} piles {"richer" if m > 0 else "poorer"}, but not more of them.' if m > 0 else f'Make these {who} piles poorer, but keep their number.', f'`resource_delta {m}` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.', ('resource_delta', m))
        elif o in V.PREY and not each:
            k, a = (g, 'number_of_groups') if g else (n, 'number_of_objects')
            if k and 1 < k < 60: m = rng.choice([max(1, k // 2), max(1, k - 2), k + 2, k * 2]); say('beasts', put(t, a, m), f'Set the {who} from {k} to {m}{" packs" if a.endswith("groups") and n and n > 1 else ""}.', f'There are too {"many" if m < k else "few"} {who}.', f'`{a}` was {k} and is now {m}.' + many(t), (a, m)) if m != k else None
            if lo: m = lo + rng.choice([5, 10, 15]); say('beasts farther', put(t, 'min_distance_to_players', m), f'No {who} within {m} tiles of a town.', f'The {who} eat my villagers in the first minute. Keep them away from the towns.', f'`min_distance_to_players` was {lo} and is now {m}. They begin that far away; they may still walk nearer.', ('min_distance_to_players', m))
        elif L.FISH.fullmatch(o) and not each:
            k, a = (g, 'number_of_groups') if g else (n, 'number_of_objects')
            if k and 3 < k < 900: m = rng.choice([k * 2, k + k // 2, max(2, k // 2)]); say('fish', put(t, a, m), f'Change the {who} from {k} to {m}.', f'The water has too {"few" if m > k else "many"} {who}.', f'`{a}` was {k} and is now {m}.' + many(t), (a, m))
        if o in ('RELIC', 'GOLD', 'STONE') and not each and not re.search('set_scaling_to|place_on_specific', bare(t)) and (g or n) and (g or n) < 20:
            f = rng.choice(['map_size', 'player_number']); what = '`number_of_groups`' if g else '`number_of_objects`'; say('scaling', add(t, f'set_scaling_to_{f}'), f'Let the {who} in the field grow with the {"size of the map" if f == "map_size" else "number of players"}.', f'On {"large maps" if f == "map_size" else "full servers"} there is too little {who} for everyone.' if o != 'RELIC' else f'{"Large maps" if f == "map_size" else "Games with eight players"} need more relics.', f'`set_scaling_to_{f}` multiplies {what}' + (', and the number you have now counts for a map of 100 by 100 tiles. So every larger map gets more.' if f == 'map_size' else ': twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much.'), (f'set_scaling_to_{f}', None))
    if x['section'] == 'TERRAIN_GENERATION' and plain and x['kind'] == 'block' and w[0] == 'create_terrain':
        p, c, away = get(t, 'land_percent'), get(t, 'number_of_clumps'), get(t, 'set_avoid_player_start_areas'); TREES = 'FOREST|JUNGLE|BAMBOO|PALM|PINE|OAK|WOOD'; on = re.findall(r'base_terrain\s+(\w+)', bare(t)); wood = bool(re.search(TREES, o)) and len(on) == 1 and not re.search(TREES, on[0]); grows = [v for v in w if v.startswith('set_scale_by')][-1:] == ['set_scale_by_groups']; q = f'`{o}`'
        if wood and p and 2 < p < 60: m = rng.choice([max(1, round(p * .6)), round(p * 1.5), p + 2, max(1, p - 2)]); say('woods more or less', put(t, 'land_percent', m), f'Change {q} from {p} to {m} percent.', f'{"The woods are too thick" if m < p else "There is too little wood"}. Look at {q}.', f'`land_percent` was {p} and is now {m}. It is a share of the whole map, divided among the clumps, and only ground of `{(re.search(r"base_terrain\s+(\w+)", bare(t)) or [0, "the base terrain"])[1]}` can become wood.', ('land_percent', m)) if m != p else None
        if wood and c and 5 < c < 400 and (p or get(t, 'number_of_tiles')): m = rng.choice([c // 2, c * 2, max(2, c // 3)]); say('woods in larger or smaller pieces', put(t, 'number_of_clumps', m), f'{q} should stand in {m} pieces, not {c}.', f'I want {"fewer but larger woods" if m < c else "many small woods instead of a few large ones"}. Look at {q}.', f'`number_of_clumps` was {c} and is now {m}. The trees stay about as many: the same ground is divided into {"fewer, so each wood is larger" if m < c else "more pieces, so each is smaller"}.' + (' `set_scale_by_groups` still multiplies the number on larger maps.' if grows else ''), ('number_of_clumps', m))
        if wood and away is not None: m = away + rng.choice([3, 5, 7]); say('woods farther', put(t, 'set_avoid_player_start_areas', m), f'Keep {q} {m} tiles away from the middle of the towns.', f'The woods stand too close to the towns. Look at {q}.', f'`set_avoid_player_start_areas` was {away} and is now {m} tiles, a little more or less. Other terrains have their own number.', ('set_avoid_player_start_areas', m))
        elif wood and 'set_avoid_player_start_areas' not in w: m = rng.choice([10, 12, 15]); say('woods farther', add(t, f'set_avoid_player_start_areas {m}'), f'Keep {q} {m} tiles away from the middle of the towns.', f'Sometimes {q} grows right beside my Town Center. Stop that.', f'`set_avoid_player_start_areas {m}` keeps this wood about {m} tiles from the middle of each player\'s land. The number behind it works only in the Definitive Edition.', ('set_avoid_player_start_areas', m))
    if x['section'] == 'ELEVATION_GENERATION' and plain and x['kind'] == 'block' and w[0] == 'create_elevation' and w[1].isdigit():
        h, c = int(w[1]), get(t, 'number_of_clumps'); grows = [v for v in w if v.startswith('set_scale_by')][-1:] == ['set_scale_by_groups']
        if 1 <= h <= 7: m = rng.choice([v for v in (2, 3, 4, 5, 6, 7) if v != h]); say('hills higher or lower', re.sub(r'(create_elevation\s+)\d+', rf'\g<1>{m}', t, count=1), f'The hills should rise at most {m} steps, not {h}.', f'The hills are too {"low" if m > h else "high"}.', f'The number behind `create_elevation` is the greatest height. It was {h} and is now {m}.' + (' Hills on little ground cannot rise so high, so a few stay lower.' if m > h else ''), ('create_elevation', m))
        if c and 1 < c < 200: m = rng.choice([c * 2, max(1, c // 2)]); say('hills more or fewer', put(t, 'number_of_clumps', m), f'{m} hills instead of {c}.', f'{"More" if m > c else "Fewer"} hills, but the same ground for all of them together.', f'`number_of_clumps` was {c} and is now {m}. `number_of_tiles` stays and is divided among them, so each hill is {"smaller" if m > c else "broader"} now.' + (' `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.' if grows else ''), ('number_of_clumps', m))
    if x['section'] == 'LAND_GENERATION' and plain and w[0] == 'create_player_lands' and x['kind'] == 'block':
        p, r = get(t, 'land_percent'), re.findall(r'\bcircle_radius\s+(\d+)', bare(t))
        if p and 8 < p < 90: m = rng.choice([round(p * .7), round(p * 1.3), p + 10]); say('player lands', put(t, 'land_percent', m), f'Give the lands of the players {m} percent of the map, not {p}.', f'The players have too {"little" if m > p else "much"} land of their own.', f'`land_percent` was {p} and is now {m}. That is for all players together: with eight, each has an eighth of it.', ('land_percent', m)) if m != p and m <= 100 else None
        if len(r) == 1 and len(re.findall('circle_radius', t)) == 1 and 10 < int(r[0]) < 50: k = int(r[0]); m = rng.choice([v for v in (k - 6, k - 4, k + 3, k + 5) if 12 < v < 48] or [k]); say('players on the circle', put(t, r'circle_radius', m) if get(t, 'circle_radius') is not None else re.sub(r'(circle_radius\s+)\d+', rf'\g<1>{m}', t, count=1), f'Set the circle of the players to {m} percent.', f'The players start too {"far from" if m < k else "near to"} the middle.', f'`circle_radius` was {k} and is now {m}: percent of the map\'s width, from the middle to each player. So {"they stand closer together, and fighting begins sooner" if m < k else "they stand nearer to the edge, and the middle grows"}.', ('circle_radius', m)) if m != k else None
    return out


def cliffs(text, its, rng):
    """The four numbers of the cliffs are no block; each stands on a line of its own"""
    here = [x for x in its if x['section'] == 'CLIFF_GENERATION' and x['kind'] == 'line']; a, b = ([x for x in here if re.fullmatch(rf'{k}_number_of_cliffs \d+', x['label'])] for k in ('min', 'max'))
    if len(a) != 1 or len(b) != 1 or abs(b[0]['first'] - a[0]['first']) != 1: return
    lo, hi = int(a[0]['label'].split()[1]), int(b[0]['label'].split()[1]); m = rng.choice([v for v in (3, 5, 8, 10, 12) if v != lo]); k = m + rng.choice([2, 3, 4]); first, last = sorted((a[0]['first'], b[0]['first'])); old = '\n'.join(text.split('\n')[first - 1:last])
    if lo >= hi: return
    new = put(put(old, 'min_number_of_cliffs', m), 'max_number_of_cliffs', k + 1)
    return ('cliffs', new, f'I want {m} to {k} cliffs.', f'{"More" if m > lo else "Fewer"} cliffs, please.', f'Now there are {m} to {k}. The second number is {k + 1} on purpose: **the greatest number is never reached**, so one writes one more than one wants. Cliffs do not grow with the map.', ('max_number_of_cliffs', k + 1)), first, last, old, a[0]


def tunings(task, seed=''):
    """All small changes that this map allows: [(kind, map, [(first, last, new, exact, vague, what, check, item)], name)]"""
    got = L.unpacked(V.host(task) if len(task[1]) < 24000 else L.host_large(task))
    if not got: return []
    nm, t = got; rng = random.Random('tune' + seed + nm); its = W.items(t); lines = t.split('\n'); out = []; here = collections.defaultdict(list)
    for x in its:
        if x['kind'] in ('block', 'if') and x['names'] and x['section'] in ('OBJECTS_GENERATION', 'TERRAIN_GENERATION', 'ELEVATION_GENERATION', 'LAND_GENERATION'):
            for o in set(x['names']): here[x['section'], o if x['section'] != 'ELEVATION_GENERATION' else 'hill', EACH in x['text']].append(x)
            if x['section'] == 'OBJECTS_GENERATION' and x['names'][0] in V.PREY: here['beasts'].append(x)
    alone = [xs[0] for k, xs in here.items() if k != 'beasts' and len(xs) == 1 and xs[0]['kind'] == 'block']; seen = set()
    for x in its:          # `create_player_lands` has no name of its own
        if x['kind'] == 'block' and x['section'] == 'LAND_GENERATION' and x['text'].startswith('create_player_lands') and sum(y['text'].startswith('create_player_lands') for y in its) == 1: alone.append({**x, 'names': ['lands']})
    for x in alone:
        if (x['first'], x['label']) in seen or not L.lone(t, x): continue
        seen.add((x['first'], x['label'])); old = '\n'.join(lines[x['first'] - 1:x['last']]); pad = old[:len(old) - len(old.lstrip())]; tail = old[len(pad) + len(x['text']):]
        if not old[len(pad):].startswith(x['text']): continue
        for w in ways(x, rng): out.append((w[0], nm, t, (x['first'], x['last'], pad + w[1] + tail, *w[2:], x)))
    c = cliffs(t, its, rng)
    if c: w, a, b, old, x = c; out.append((w[0], nm, t, (a, b, w[1], *w[2:], x)))
    good = []
    for kind, n, text, e in (rng.sample(out, min(9, len(out)))):
        new, why = W.put(text, L.say(*e[:3]), KNOWN)
        if new and L.words(new) != L.words(text) and not V.worse(new, text): good.append((kind, n, text, e))
    return good


def exact_or_not(e, rng): exact = rng.random() < .6; return e[3] if exact else e[4], e[5] + ('' if exact else MINE)
def called(e): x = e[7]; return 'The cliffs' if x['section'] == 'CLIFF_GENERATION' else '`' + ' '.join(bare(x['text']).split('{')[0].split()[:2]) + '`'
def lesson(group, rng, short):
    """One to three wishes about one map"""
    _, nm, t, _ = group[0]; es = sorted((g[3] for g in group), key=lambda e: e[0]); asked = [exact_or_not(e, rng) for e in es]; wish = ' '.join(a for a, _ in asked); told = [b for _, b in asked] if len(es) == 1 else [f'**{called(e)}:** {b[0].lower() + b[1:] if b[1].islower() else b}' for e, (_, b) in zip(es, asked)]; points = told[0] if len(told) == 1 else '\n'.join('- ' + b for b in told); lines = t.split('\n')
    if short:
        parts = [f'This goes out:\n\n{fence(chr(10).join(lines[e[0] - 1:e[1]]))}\n\nand this comes in:\n\n{fence(e[2])}' for e in es]; body = parts[0] if len(parts) == 1 else '\n\n'.join(f'**{i}.** {p}' for i, p in enumerate(parts, 1)); return f'{wish}\n\n{fence(t)}', f'{points}\n\n{body}\n\nAll else stays as it was. I have read it, not played it.'
    its = [e[7] for e in es]; return W.question(wish, t, L.sections_of(its), [e[:2] for e in es], near=es[0][0]), f'{points}\n\n' + '\n\n'.join(L.say(*e[:3]) for e in es)


WHY = [
 ('I wrote `max_number_of_cliffs 10` and never get ten cliffs. Why?', 'Because the greatest number is never reached. The game takes a number from the least up to, but not including, the most. For up to ten, write 11:\n\n```rms\n<CLIFF_GENERATION>\nmin_number_of_cliffs 6\nmax_number_of_cliffs 11\n```\n\nIf both numbers are the same, you get exactly that many. The lengths of the cliffs are different: there the greatest counts as well.'),
 ('I raised `min_distance_to_players` and now the gold is gone. What happened?', 'The least is now greater than the most, and then nothing is placed, without any warning. If your block says `max_distance_to_players 12`, a least of 15 leaves no ring at all. Move both numbers together: 15 and 19, for instance.'),
 ('My gold in the field has `max_distance_to_players 30`, but it lies anywhere. Why?', 'The most works only together with `set_place_for_every_player` or `place_on_specific_land_id`. For gold that belongs to nobody, only the least distance counts. Take the line out, or place the gold for every player.'),
 ('More trees: shall I raise `number_of_clumps` or `land_percent`?', '`land_percent`. It says how much of the map becomes wood. `number_of_clumps` only says into how many pieces that wood is divided: with twice the clumps you have smaller woods, not more trees.'),
 ('Does `set_scaling_to_map_size` change the number on a Medium map too?', 'Yes. The number you write is for a map of 100 by 100 tiles, and even Tiny is 120 by 120. So five relics with this line are more than five on every usual size; only the new Mini, 80 by 80, gets fewer. Count them in the game, and write a smaller number if it is too much.'),
 ('I gave my player lands 20 percent. Does each player get 20?', 'No, they share it. With `create_player_lands`, the percentage is divided equally among all players: with eight, each has 2.5 percent. If everyone shall have the same land whatever the number of players, use `number_of_tiles`, for that is counted for each.'),
 ('How do I keep relics apart without pushing everything else away?', 'With `temp_min_distance_group_placement`. It counts only within its own block. `min_distance_group_placement` also holds for everything placed later, so a large number there leaves no room for what follows.'),
 ('In what order should I tune a map that feels wrong?', 'One number at a time, from large to small: first the lands, then the woods and hills, then the mines and the food, last the relics and beasts. Make ten maps after every change. If you turn three numbers at once and it gets better, you do not know which one helped.')]


def choose(every, families, rng, each=62):
    """By turns through the kinds; the family least used first"""
    heap = collections.defaultdict(list); used = collections.Counter(); out = []; seen = set()
    for g in every: heap[g[0]].append(g)
    for k in heap: rng.shuffle(heap[k])
    left = {k: each for k in heap}
    while any(left[k] and heap[k] for k in heap):
        for k in sorted(heap):
            while left[k] and heap[k]:
                g = min(heap[k], key=lambda g: used[families[g[1]]]); heap[k].remove(g); sign = V.W.squeeze(bare(g[3][2]))
                if sign in seen or used[families[g[1]]] >= 8: continue
                seen.add(sign); used[families[g[1]]] += 1; left[k] -= 1; out.append(g); break
    return out


def bundles(chosen, rng):
    """Some wishes come two or three at a time"""
    by = collections.defaultdict(list)
    for g in chosen: by[g[1]].append(g)
    for gs in by.values():
        gs = gs[:]
        while gs:
            want = rng.choice([1, 1, 1, 2, 3]); take = []
            for g in list(gs):
                if len(take) < want and all(g[3][1] < h[3][0] or h[3][1] < g[3][0] for h in take): take.append(g); gs.remove(g)
            yield take


def paper(exam, known):
    """14 exact wishes about maps that no lesson uses"""
    rng = random.Random(12); rng.shuffle(exam); out = []; kinds = collections.Counter(); maps = collections.Counter()
    for kind, nm, t, e in exam:
        if kinds[kind] or maps[nm] > 1 or len(out) == 14: continue
        q = W.question(e[3], t, L.sections_of([e[7]]), [e[:2]], near=e[0])
        if len(q) > 9000 or re.sub(r'\W+', '', q).lower() in known: continue
        kinds[kind] += 1; maps[nm] += 1; out.append({'id': f'N{len(out) + 1}', 'kind': kind, 'map': nm, 'question': q, 'small': t, 'lines': e[:2], 'check': e[6], 'model_answer': L.say(*e[:3])})
    return out


def mark(answers, tasks=None):
    """Three marks: the piece can be put in and hurts nothing; the number that was wished stands there; nothing else was changed"""
    out = {}
    for t in tasks or [json.loads(l) for l in (OUT / 'exam_tune.jsonl').read_text(encoding='utf-8').splitlines()]:
        new, _ = W.put(t['small'], answers.get(t['id'], ''), KNOWN); right = W.put(t['small'], t['model_answer'], KNOWN)[0]
        if new is None or L.words(new) == L.words(t['small']): out[t['id']] = [False] * 3; continue
        a, n = t['check']; piece = '\n'.join(c for *_, c in W.pieces(answers[t['id']])); there = bool(re.search(rf'\b{a}' + (rf'\s+{n}\b' if n is not None else r'\b'), bare(piece))); same = collections.Counter(L.words(new)) == collections.Counter(L.words(right)); out[t['id']] = [True, there, there and same]
    return out


def build():
    teach, _, fresh, _ = S.halls()
    with ProcessPoolExecutor(4) as pool: run = lambda xs: [g for gs in pool.map(tunings, sorted(xs, key=lambda x: -len(x[1])), chunksize=4) for g in gs]; return run(teach), run(fresh)


def save(every, exam):
    families = S.halls()[3]; rng = random.Random(314); tasks = paper(exam, set()); (OUT / 'exam_tune.jsonl').write_text(''.join(json.dumps(t, ensure_ascii=False) + '\n' for t in tasks), encoding='utf-8'); rows = []; hidden = L.paper_shapes()
    for g in bundles(choose(every, families, rng), rng):
        short = len(g[0][2]) < 13000 and rng.random() < .6; q, a = lesson(g, rng, short)
        if len(q + a) < 30000 and not (short and S.shapes(q) & hidden): rows.append((q, a, 'by hand' if short else 'by line', ', '.join(x[0] for x in g), g[0][1]))
    rows += [(q, a, 'why', 'rules', '') for q, a in WHY]; rng.shuffle(rows)
    (OUT / 'tune_v1.jsonl').write_text(''.join(json.dumps({'contents': [{'role': 'user', 'parts': [{'text': q}]}, {'role': 'model', 'parts': [{'text': a}]}]}, ensure_ascii=False) + '\n' for q, a, *_ in rows), encoding='utf-8')
    with (OUT / 'tune_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'form', 'kind', 'map']); w.writerows([i, *r[2:]] for i, r in enumerate(rows, 1))
    print(len(every), 'changes found;', len(rows), 'lessons', collections.Counter(r[2] for r in rows), 'from', len({r[4] for r in rows}), 'maps;', sum(len(r[0] + r[1]) for r in rows), 'characters'); print(collections.Counter(k for r in rows for k in r[3].split(', ')).most_common()); print(len(tasks), 'tasks', [t['kind'] for t in tasks])


if __name__ == '__main__':
    if sys.argv[1:2] == ['mark']:
        got = mark({r['id']: r['answer'] for r in map(json.loads, filter(str.strip, Path(sys.argv[2]).read_text(encoding='utf-8').splitlines()))})
        for i, v in got.items(): print(i, *('+' if x else '-' for x in v))
        print(f'{sum(map(sum, got.values()))} of {3 * len(got)}'); sys.exit()
    OUT.mkdir(exist_ok=True); save(*build())
