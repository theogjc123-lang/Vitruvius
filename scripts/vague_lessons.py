"""Wishes that do not say what they want: when to decide, and when to ask one question. Writes next_class/vague_v1.jsonl and its _sources.csv.   python3 scripts/vague_lessons.py

unfair   a program looks for five causes in a real map, and the answer names only what it found there
mood     'nobody ever fights': he says how he takes it, and decides; the changes come from tune_lessons.py, which proves each
ask      'my friends don't like it': the map cannot answer that, so he asks one question, and the reply decides
by hand  short talks, and four whole maps for 'make me anything'
The causes are from Zetnus's guide: group_variance (each group varies independently), set_circular_placement (a square puts things on the diagonal far away), enable_balanced_elevation (hills lean south)."""
import collections, csv, json, random, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import check_rms, library, tune_lessons as T, wish_lessons as W
L, S, V, bare, get, put, add, EACH = T.L, T.S, T.V, T.bare, T.get, T.put, T.add, T.EACH
fence, swap = W.fence, W.swap
HOME = ('GOLD', 'STONE', 'FORAGE', 'BOAR', 'DEER', 'SHEEP')


# ---- unfair ----
def causes(t):
    """[(weight, item, new block, [what is wrong])] for every block that gives one player more than another"""
    out = []; walls = 'WALL' in bare(t)
    for x in T.W.items(t):
        if x['kind'] != 'block' or not x['names'] or not L.lone(t, x) and t.count(x['text']) != 1 or t.count(x['text']) != 1: continue
        old = new = x['text']; w = bare(old).split(); o = x['names'][0]; why = []; weight = 0
        if {'if', 'start_random'} & set(w) or 'rnd(' in old: continue
        if x['section'] == 'OBJECTS_GENERATION' and o in HOME and EACH in w:
            lo, hi, v = (get(old, a) for a in ('min_distance_to_players', 'max_distance_to_players', 'group_variance'))
            if v: new = re.sub(r'[ \t]*\bgroup_variance\s+\d+[ \t]*\n?', '', new, count=1); why.append(f'`group_variance {v}` throws the dice for each player apart, so one gets more {T.name(o)} than another. I took it out'); weight += 9
            if lo and hi and hi - lo >= 8 and o in ('GOLD', 'STONE', 'FORAGE'): new = put(new, 'max_distance_to_players', lo + 4); why.append(f'it may lie anywhere from {lo} to {hi} tiles away, so one player may have to go {hi - lo} tiles farther than another. I drew the ring tighter, {lo} to {lo + 4}'); weight += hi - lo - 3
            hi = get(new, 'max_distance_to_players')
            if hi and hi >= 12 and 'set_circular_placement' not in w and not walls: new = add(new, 'set_circular_placement'); why.append(f'the distance is measured as a square, so at {hi} tiles a place on the diagonal can be {round(hi * 2 ** .5)} tiles away. `set_circular_placement` makes the ring round'); weight += 2
        if x['section'] == 'ELEVATION_GENERATION' and w[0] == 'create_elevation' and 'enable_balanced_elevation' not in w: new = add(new, 'enable_balanced_elevation'); why.append('without `enable_balanced_elevation` the hills gather in the south, and whoever lives there has them at his door'); weight += 4
        if why: out.append((weight, x, new, why))
    return sorted(out, key=lambda c: -c[0])
UNFAIR = ["My friends say this map is unfair. Is it?", "Every time we play this, somebody complains that the others have it better. Can you look?", "one of us always gets a worse start on this map. why", "Is this map fair? Be honest.", "They call my map unfair, and I don't see why. Please help.", "I lost again and I blame the map. Am I right?", "Can I use this for a small tournament, or is somebody at a disadvantage?", "My brother refuses to play this map again because he \"always gets the bad spot\".", "make it fairer pls"]
VERDICT = ["It is not quite fair, and that can be shown.", "Not wholly fair. I can name the cause:", "Some of it is left to luck that should not be.", "The map leaves too much to luck in some places."]
def unfair(name, t, rng):
    found = causes(t)
    if not found: return
    told = []; now = t; parts = []
    for _, x, new, why in found[:rng.choice([1, 2, 3, 3])]:
        say = []
        for y in why:
            short = 'the ring is made round here too' if 'set_circular' in y else 'the dice are taken out here too' if 'group_variance' in y else 'the hills are balanced here too' if 'enable_balanced' in y else None
            key = short or ''; say.append(short if short and key in told else y); told.append(key)
        now = now.replace(x['text'], new); head = T.called((0,) * 7 + (x,)); parts.append(f'{head}: {"; ".join(say)}.\n\n{swap(x["text"], new)}')
    rest = [T.called((0,) * 7 + (x,)) for _, x, *_ in found[len(parts):]]; rest = list(dict.fromkeys(r for r in rest if not any(p.startswith(r) for p in parts)))
    more = (f'\n\nSmaller faults against fairness are in {V.both(rest[:5])}' + (' and others' if len(rest) > 5 else '') + '. Say the word, and I go on.') if rest else ''
    body = parts[0] if len(parts) == 1 else '\n\n'.join(f'**{i}.** {p}' for i, p in enumerate(parts, 1))
    turns = [f'{rng.choice(UNFAIR)}\n\n{fence(t)}', f'{rng.choice(VERDICT)}\n\n{body}{more}\n\nThis is what the script can tell me. Whether someone starts beside a better enemy or a worse one, no script can mend.']
    if len(t) < 12500 and rng.random() < .45: turns += [rng.choice(['Do that and give me the whole map.', 'Good, put it in. Whole file please.', 'Agreed. The complete map, then.']), f'{fence(now)}\n\nChanged: {V.both([T.called((0,) * 7 + (x,)) for _, x, *_ in found[:len(parts)]])}. Make it ten times and write down how far each player has to his gold. That list will silence your friends, or prove them right.']
    return ['unfair'], name, turns, t, now


# ---- moods ----
def who(k): return k.split(' ')[0]
# mood: (how the asker says it, how he takes it, kind -> (sign, why), its name in the question)
MOODS = {
 'fight': (["Nobody ever fights on this map. We all just sit at home.", "Make this map more exciting.", "It's boring. Everybody builds until someone falls asleep.", "This needs more action!", "spice it up a bit"],
  'I take it so: the players have too little reason to leave their walls.', {'gold at home': (-1, 'Who has less gold at home must go and fetch it outside.'), 'stone at home': (-1, 'Less stone at home means fewer castles to hide in.'), 'relics': (1, 'Every relic is a reason to march.'), 'players on the circle': (-1, 'The towns lie closer, so the first visit comes sooner.'), 'scaling': (1, 'More of it in the field, and it belongs to whoever holds it.')}, 'reasons to fight'),
 'calm': (["My little brother wants to play with us. Make this gentler for him.", "This map is too cruel for beginners.", "We just want a quiet evening. Calm it down a little.", "too stressful for my dad, can you soften it"],
  'I take it so: more time before trouble comes, and no lack at home.', {'beasts': (-1, 'Fewer of them, fewer lost villagers.'), 'beasts farther': (1, 'So they meet soldiers first, not villagers.'), 'gold at home': (1, 'More at home, less need to go out early.'), 'stone at home': (1, 'Enough for a castle and some towers.'), 'berry bushes at home': (1, 'Food without danger.'), 'sheep at home': (1, 'Food without danger.')}, 'a gentler start'),
 'room': (["I can hardly build anything here.", "It feels cramped.", "There's never space for my farms!", "My base never fits. Do something.", "too tight everywhere"],
  'I take it so: the towns need more open ground.', {'woods more or less': (-1, 'Fewer trees, more meadow.'), 'woods farther': (1, 'Nothing grows where the houses should stand.'), 'player lands': (1, 'Each town gets more ground of its own.'), 'cliffs': (-1, 'Cliffs can never be built over.'), 'hills more or fewer': (-1, 'Fewer slopes to build around.')}, 'room to build'),
 'wild': (["It looks so empty.", "This map has no character. Just a big field.", "You see the enemy coming from everywhere. Too open!", "give it more life"],
  'I take it so: the land is too bare and too open.', {'woods more or less': (1, 'More wood hides an army and narrows the ways.'), 'cliffs': (1, 'Cliffs give the land a shape that one remembers.'), 'hills higher or lower': (1, 'Higher ground is worth holding.'), 'hills more or fewer': (1, 'More places to look down from.'), 'beasts': (1, 'Something should live out there.')}, 'a wilder land'),
 'hungry': (["We run out of everything too soon.", "After half an hour there's nothing left on this map.", "I'm always poor here.", "not enough stuff"],
  'I take it so: there is too little to live on.', {'gold at home': (1, 'More to begin with.'), 'stone at home': (1, 'More to begin with.'), 'berry bushes at home': (1, 'A longer table in the first age.'), 'deer at home': (1, 'More meat within reach.'), 'sheep at home': (1, 'More meat at the door.'), 'richer piles': (1, 'The same piles last longer.'), 'fish': (1, 'The water feeds whoever builds ships.'), 'scaling': (1, 'So that it is enough on larger maps as well.')}, 'food and gold'),
 'slow': (["The beginning takes forever.", "My villagers walk more than they work.", "The start is such a slog. Speed it up.", "first ten minutes = boring"],
  'I take it so: what one needs early lies too far away, or is too little.', {'gold nearer or farther': (-1, 'A shorter way for every miner.'), 'stone nearer or farther': (-1, 'A shorter way here too.'), 'berry bushes nearer or farther': (-1, 'The mill stands near the town.'), 'deer nearer or farther': (-1, 'The hunters are back sooner.'), 'berry bushes at home': (1, 'More food at the start.'), 'sheep at home': (1, 'More food at the start.')}, 'a quicker start')}
def sign(e, old):
    """+1 if the number rises, -1 if it falls; a number that was not there before counts from nought"""
    a, n = e[6]
    if n is None: return 1
    m = re.findall(rf'\b{a}\s+(-?\d+)', bare(old)) if re.fullmatch(r'[\w ]+', a) else re.findall(r'create_elevation\s+(\d+)', bare(old)); was = int(m[0]) if m else int(re.findall(r'create_elevation\s+(\d+)', bare(old))[0]) if 'create_elevation' in old and 'number_of' not in a else 0; return (n > was) - (n < was)
def offers(task):
    """mood -> [(kind, item, old, new, told, why)] that this map allows"""
    out = collections.defaultdict(dict); name = text = None
    for seed in ('', 'a', 'b'):
        try: found = T.tunings(task, seed)
        except (IndexError, ValueError, KeyError): return None
        for kind, name, text, e in found:
            old = '\n'.join(text.split('\n')[e[0] - 1:e[1]])
            if text.count(old) != 1: continue
            for mood, (_, _, ways, _) in MOODS.items():
                if kind in ways and not (mood == 'hungry' and kind == 'scaling' and e[7]['names'][0] == 'RELIC') and ways[kind][0] == sign(e, old) and kind not in out[mood]: out[mood][kind] = (e, old, e[2], e[5], ways[kind][1])
    return name, text, {m: list(v.items()) for m, v in out.items()}
def act(mood, offered, text, rng):
    """(the paragraphs of two or three changes, the map after them)"""
    took = []
    for kind, o in rng.sample(offered, len(offered)):
        if all(o[0][1] < p[0][0] or p[0][1] < o[0][0] for _, p in took): took.append((kind, o))
    took = took[:rng.choice([2, 2, 3])]
    if len(took) < 2: return None
    now = text; parts = []; said = set()
    for kind, (e, old, new, told, why) in took:
        for x in W.STOCK[1:]: told = told.replace(x, '') if x in said else told; said |= {x} if x in told else set()
        now = now.replace(old, new); head = T.called(e); parts.append(f'{head}: {why} {told}\n\n{swap(old, new)}')
    return '\n\n'.join(f'**{i}.** {p}' for i, p in enumerate(parts, 1)), now
END = ['The numbers are my choice. Play it twice and tell me which one to turn back.', 'I chose the numbers; they are easily changed. If you meant something else, one word is enough.', 'I chose small steps on purpose. If it is not enough, say "more".', 'Try it. If one of these goes too far, tell me which.']
def mood(task_offers, rng, want):
    name, text, out = task_offers; got = act(want, out[want], text, rng)
    if not got: return
    phrases, take, *_ = MOODS[want]; return ['mood: ' + want], name, [f'{rng.choice(phrases)}\n\n{fence(text)}', f'{take} {"Two" if "**3.**" not in got[0] else "Three"} changes:\n\n{got[0]}\n\n{rng.choice(END)}'], text, got[1]
OPEN = ["My friends don't like this map.", "Make it better.", "Something is off with this map, but I can't say what.", "We played this yesterday and nobody wants a second round.", "what would you change here?", "Improve my map please.", "It's not fun. Help."]
REPLY = {'fight': ['Nobody attacks, they only build.', 'The fighting. There is none.'], 'calm': ['It is too hard at the start, two of us are new.', 'the gentler start, we have beginners'], 'room': ['They never find space to build.', 'room!'], 'wild': ['It looks dull, like an empty field.', 'the land itself, it is so bare'], 'hungry': ['We always run dry.', 'not enough gold and food'], 'slow': ['The beginning. It drags on and on.', 'The start takes too long.']}
def ask(task_offers, rng, want):
    name, text, out = task_offers; others = [m for m in out if m != want and len(out[m]) > 1 and {m, want} != {'room', 'wild'} and {m, want} != {'hungry', 'slow'}]; got = act(want, out[want], text, rng)
    if len(others) < 2 or not got: return
    three = rng.sample(others, 2) + [want]; rng.shuffle(three); names = [f'**{MOODS[m][3]}**' for m in three]; free = next((c for c in causes(text) if c[1]['section'] == 'ELEVATION_GENERATION' and c[2] not in got[0] and c[1]['text'] not in got[0]), None)
    first = rng.choice(['The script runs soundly; what your players felt, it cannot tell me.', 'I can read the map, but not the faces at your table.', 'I could change twenty things, and nineteen would be wrong.']) + f' So one question: what do they miss most, {names[0]}, {names[1]} or {names[2]}?'; now = got[1]
    if free: first += f'\n\nOne thing I can mend without asking. The hills lean to the south, and `enable_balanced_elevation` cures most of that:\n\n{swap(free[1]["text"], free[2])}'; now = now.replace(free[1]['text'], free[2])
    return ['ask: ' + want], name, [f'{rng.choice(OPEN)}\n\n{fence(text)}', first, rng.choice(REPLY[want]), f'Then I know where to cut. {"Two" if "**3.**" not in got[0] else "Three"} changes:\n\n{got[0]}\n\n{rng.choice(END)}'], text, now


def work(task):
    out = []; h = L.unpacked(V.host(task))
    if h:
        rng = random.Random('unfair' + task[0]); g = unfair(*h, rng); out += [g] if g else []
    o = offers(task)
    if o and o[0]:
        rng = random.Random('vague' + task[0]); good = [m for m, v in o[2].items() if len(v) > 1]; rng.shuffle(good)
        for m in good: out += [g for g in (mood(o, rng, m), ask(o, rng, m)) if g]
    return out
def sound(new, old): return not V.worse(new, old) and len(check_rms.check(new)) <= len(check_rms.check(old))
CAPS = {'unfair': 110, **{'mood: ' + m: 20 for m in MOODS}, **{'ask: ' + m: 12 for m in MOODS}}
def real():
    teach, _, _, families = S.halls(); hidden = L.paper_shapes(); short = sorted((x for x in teach if len(x[1]) < 21500), key=lambda x: -len(x[1])); used = collections.defaultdict(set); load = collections.Counter(); left = dict(CAPS); out = []
    with ProcessPoolExecutor(4) as pool: every = [g for gs in pool.map(work, short, chunksize=4) for g in gs]
    random.Random(21).shuffle(every); rare = collections.Counter(g[0][0] for g in every); every.sort(key=lambda g: (g[0][0] != 'unfair', rare[g[0][0]]))
    for g in every:
        k, f = g[0][0], families[g[1]]; what = k.split(':')[0]
        if not left[k] or what in used[f] or (what != 'unfair' and load[f] >= 2) or sum(map(len, g[2])) > 30000 or S.shapes('\n'.join(g[2])) & hidden or not sound(g[4], g[3]): continue
        left[k] -= 1; used[f].add(what); load[f] += what != 'unfair'; out.append(g)
    return out


# ---- by hand ----
START = """create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 9
}
"""
def near(o, n, lo, hi, groups=1): return f'create_object {o} {{\n  number_of_objects {n}\n' + (f'  number_of_groups {groups}\n' if groups > 1 else '') + ('  set_loose_grouping\n' if n > 1 and groups > 1 or o == 'DEER' else '  set_tight_grouping\n' if n > 1 and o != 'SHEEP' else '') + f'  set_place_for_every_player\n  set_gaia_object_only\n  set_circular_placement\n  min_distance_to_players {lo}\n  max_distance_to_players {hi}\n  min_distance_group_placement 3\n}}\n'
def field(o, n, groups, away, apart): return f'create_object {o} {{\n  number_of_objects {n}\n' + (f'  number_of_groups {groups}\n' if groups > 1 else '') + ('  set_tight_grouping\n' if o in ('GOLD', 'STONE') else '  set_loose_grouping\n' if n > 1 and groups > 1 else '') + ('  set_scaling_to_map_size\n' if groups > 1 else '') + f'  set_gaia_object_only\n  min_distance_to_players {away}\n  temp_min_distance_group_placement {apart}\n}}\n'
def wood(t, on, p, c): return f'create_terrain {t} {{\n  base_terrain {on}\n  land_percent {p}\n  number_of_clumps {c}\n  set_scale_by_groups\n  spacing_to_other_terrain_types 3\n  set_avoid_player_start_areas 12\n}}\n'
def hills(on, h, tiles, c): return f'<ELEVATION_GENERATION>\ncreate_elevation {h} {{\n  base_terrain {on}\n  number_of_tiles {tiles}\n  number_of_clumps {c}\n  set_scale_by_groups\n  enable_balanced_elevation\n}}\n'
def lands(on, r=36): return f'<PLAYER_SETUP>\nrandom_placement\n\n<LAND_GENERATION>\nbase_terrain {on}\ncreate_player_lands {{\n  terrain_type {on}\n  land_percent 25\n  base_size 10\n  circle_radius {r}\n}}\n'
def middle(t, n, *more): return 'create_land {\n  ' + '\n  '.join([f'terrain_type {t}', 'land_position 50 50', 'base_size 4', f'number_of_tiles {n}', *more]) + '\n}\n'
def larder(gold=7, stone=5): return START + near('SHEEP', 4, 7, 9) + near('SHEEP', 2, 14, 19, 2) + near('FORAGE', 6, 9, 12) + near('BOAR', 1, 14, 19, 2) + near('DEER', 4, 17, 22) + near('GOLD', gold, 11, 14) + near('STONE', stone, 13, 17)
def centre(o, n, r=6): return f'create_object {o} {{\n  number_of_objects {n}\n' + ('  set_tight_grouping\n' if o == 'GOLD' else '  set_loose_grouping\n') + f'  group_placement_radius {r}\n  set_gaia_object_only\n  place_on_specific_land_id 50\n  max_distance_to_players {r}\n}}\n'
def signed(title, *parts): return f'/* {title}, for Definitive Edition */\n\n' + '\n'.join(p.strip('\n') + '\n' for p in parts) + '\n/* Vitruvio Factum */'
MAPS = {
 'Fons': signed('Fons', lands('DESERT') + middle('WATER', 260, 'border_fuzziness 20', 'zone 50'), hills('DESERT', 3, 900, 9), '<TERRAIN_GENERATION>\n' + wood('PALM_DESERT', 'DESERT', 9, 12), '<OBJECTS_GENERATION>\n' + larder() + 'create_object SHORE_FISH {\n  number_of_objects 8\n  set_gaia_object_only\n  temp_min_distance_group_placement 4\n}\n' + field('GOLD', 4, 4, 30, 14) + field('STONE', 3, 2, 30, 16) + field('RELIC', 5, 1, 28, 20)),
 'Collis': signed('Collis', lands('GRASS') + middle('GRASS2', 300, 'base_elevation 5', 'land_id 50', 'zone 50'), hills('GRASS', 3, 700, 8), '<TERRAIN_GENERATION>\n' + wood('FOREST', 'GRASS', 11, 14), '<OBJECTS_GENERATION>\n' + larder() + centre('RELIC', 3) + field('GOLD', 4, 4, 30, 14) + field('RELIC', 2, 1, 30, 30)),
 'Silva': signed('Silva', lands('LEAVES'), hills('LEAVES', 2, 600, 8), '<TERRAIN_GENERATION>\n' + wood('PINE_FOREST', 'LEAVES', 12, 10) + wood('FOREST', 'LEAVES', 16, 12), '<OBJECTS_GENERATION>\n' + larder() + field('GOLD', 4, 4, 28, 14) + field('DEER', 4, 3, 26, 18) + field('WOLF', 2, 3, 30, 18) + field('RELIC', 5, 1, 28, 18)),
 'Aurum': signed('Aurum', lands('DIRT', 34) + middle('DIRT2', 260, 'land_id 50', 'zone 50'), hills('DIRT', 4, 1000, 10), '<TERRAIN_GENERATION>\n' + wood('PALM_DESERT', 'DIRT', 9, 13), '<OBJECTS_GENERATION>\n' + larder(4, 4) + centre('GOLD', 12, 4) + field('STONE', 4, 3, 28, 14) + field('RELIC', 5, 1, 26, 18))}
NOTE = '\n\nI have read it with care, but not played it. Make it a few times before you invite anyone.'
ANY = [('Make me a map. I don\'t care what, surprise me!', 'Fons', 'You leave it to me? A rare trust. Then a desert, and in its middle one spring, *fons*, the only water far and wide. The towns stand in a ring around it, and the fish belong to whoever dares to build a dock there.', '\n\nIf you would rather have green land or an island, one word, and I begin anew.'),
 ('build something cool for me and my friends', 'Collis', 'Then I build you a quarrel. In the middle rises one high hill, *Collis*, and on it lie three of the five relics. Whoever holds the hill strikes downward at all the others.', '\n\nIt works for two players as for eight. If you want to play in teams, write `grouped_by_team` instead of `random_placement`.'),
 ('I want a map that feels like a dark fairy tale. That\'s all I know.', 'Silva', 'That is enough for me. Deep woods of oak and pine on fallen leaves, narrow ways between them, wolves in pairs, and deer where the trees open. I call it *Silva*.', '\n\nThe woods are two kinds on purpose: the pines are laid first, and the oaks fill what is left. If an army cannot get through, lower the 16 before you touch anything else.'),
 ('something like Arabia but not Arabia, you know?', 'Aurum', 'I think so: open land, hills, and a war that begins early. What makes it another map: each town has little gold of its own, and twelve piles lie together in the middle. Hence *Aurum*.', '\n\nIf the middle decides the game too soon, give the towns more: the `4` in the gold block that has `set_place_for_every_player`.')]
SHORT = [
 [('Make my map bigger.', 'One question first, for the two answers have nothing in common: should the **whole map** grow, or only the **open land around each town**?'), ('the whole map', 'Then one line before `<LAND_GENERATION>`:\n\n```rms\n<PLAYER_SETUP>\noverride_map_size 240\n```\n\n240 tiles to a side is what the lobby calls Huge, and the script `GIGANTIC_MAP`. The number may go from 36 to 480, and the map stays a square. Whatever the players choose in the lobby is then overruled.')],
 [('make my map bigger', 'Gladly. Do you mean the **whole map**, or only the **open land around each town**?'), ('around the towns. they have no space', 'Then the map keeps its size, and the players get a larger share of it. In `create_player_lands`, raise `land_percent`; it is divided among all players:\n\n```rms\ncreate_player_lands {\n  terrain_type GRASS\n  land_percent 45\n  base_size 12\n}\n```\n\nWrite the terrain that your map uses already. If woods still press on the houses, add `set_avoid_player_start_areas 14` to each `create_terrain` with trees. Send me the file, and I place the numbers myself.')],
 [('fix my map', 'With pleasure, but it has not reached me. Paste the whole script here, and add one sentence: what happens, and what should happen? If you do not know, send it all the same, and I shall look from top to bottom.')],
 [('Is my map any good?', 'I cannot see it yet. Paste the whole script, and I shall tell you three things: whether it is sound, whether every player has the same chances, and what I would change first. Flattery is not among them.')],
 [('Delete everything useless from my map.', 'Send it to me, and I shall make a list first. I cut only after you have seen it.\n\nIn a map script the quietest line can carry the most: without `accumulate_connections` a river may vanish, and a `#const` that looks idle may be needed a thousand lines below. What nothing uses, I can find. What you no longer want, only you know.')],
 [('I want a map with no trees at all but with big forests to hide in.', 'Both at once cannot be, so one question: may the forests stand **only in the middle**, with bare towns around them, or do you want **no wood near the towns at the start, but some everywhere else**?'), ('only in the middle', 'So be it: a wood in the heart of the map, and open ground around it. The land comes first, and the trees grow only upon it:\n\n```rms\n<LAND_GENERATION>\ncreate_land {\n  terrain_type GRASS2\n  land_position 50 50\n  base_size 6\n  number_of_tiles 1200\n  border_fuzziness 20\n  zone 50\n}\n\n<TERRAIN_GENERATION>\ncreate_terrain FOREST {\n  base_terrain GRASS2\n  land_percent 6\n  number_of_clumps 6\n  spacing_to_other_terrain_types 1\n}\n```\n\nRemember that everyone needs wood to build. With no tree near the towns the first house is the last, so give each player a few single trees, or a stock of wood at the start. Which would you like?')],
 [('Add that thing we talked about.', 'I find nothing of the kind in this conversation, and I would rather admit it than invent it. What was it? A few words are enough: a river, a relic, a rule.')],
 [('make it harder', 'For whom? I can make the **land** harder, with less gold and more wolves, or the **computer opponent**, if he is one of your own, with a `.per` file. The difficulty of the game\'s own opponent is set in the lobby, not in a map.'), ('the land', 'Then these two do most. Wolves that roam in pairs:\n\n```rms\ncreate_object WOLF {\n  number_of_objects 2\n  number_of_groups 5\n  set_scaling_to_map_size\n  set_loose_grouping\n  set_gaia_object_only\n  min_distance_to_players 28\n}\n```\n\nAnd less gold at home: in the block `create_object GOLD` that has `set_place_for_every_player`, write `number_of_objects 4`. Leave the food as it is. Hunger at the start is not hard, only slow.')],
 [('I want ancient Rome as a map. Make it realistic!', 'One question decides everything: should the **coast and the rivers be true**, so that one recognises Italy from above, or should it **feel** like Rome, with seven hills, a river and roads?\n\nThe first is long work, for each piece of the coast must be set by hand. The second I can write today.')],
 [('should my map have wolves?', 'Yes, a few. They teach the players to keep their villagers together, and give the scout something to fear. Two or three pairs, at least 30 tiles from the towns. Leave them out only if beginners play, or if the woods are so dense that no one sees them coming.')],
 [('How many relics do I need?', 'Five. That is what most of the maps in my library have, and an odd number leaves no tie between two sides. Keep them apart, and away from the towns:\n\n```rms\ncreate_object RELIC {\n  number_of_objects 5\n  set_gaia_object_only\n  min_distance_to_players 25\n  temp_min_distance_group_placement 20\n}\n```')],
 [('give my map a good name. its a river with woods on both sides', '*Inter Silvas*, "between the woods". Short enough for the list in the lobby, and true to the land. If Latin is too solemn for your friends: *Two Banks*.')],
 [('Do whatever you think is best.', 'Dangerous words to say to a Roman! I accept, with one condition: I need something to be best *for*. Send me the map, or tell me in one sentence who will play and what they enjoy. The rest I decide.')],
 [('The water looks boring.', 'Then give it depth. A darker middle makes any lake look like more:\n\n```rms\ncreate_terrain MED_WATER {\n  base_terrain WATER\n  land_percent 40\n  number_of_clumps 10\n  spacing_to_other_terrain_types 2\n}\n```\n\nIt belongs in `<TERRAIN_GENERATION>`, and it keeps two tiles from the shore. If your lake is large, do the same once more with `DEEP_WATER` upon `MED_WATER`. If it is still dull, put fish into it: something that moves is worth more than any colour.')],
 [('When you don\'t know what I want, do you ask or do you guess?', 'I ask when the answer would lead me to build a different thing, and when something would be lost for good. Then it is one question, not ten.\n\nIn everything else I decide, tell you what I chose, and make it easy to take back. A builder who asks about every brick is no help, and one who never asks builds a bath where you wanted a bridge.')],
]


def by_hand(): return [('a whole map', 'Vitruvius', [q, f'{a}\n\n{fence(MAPS[m])}{z}{NOTE}']) for q, m, a, z in ANY] + [('by hand', 'Vitruvius', [x for pair in t for x in pair]) for t in SHORT]


if __name__ == '__main__':
    for n, m in MAPS.items(): assert library.whole(m) and not check_rms.check(m) and not [f for f in T.D.examine(m) if f.kind == T.D.BROKEN], (n, check_rms.check(m), [(f.line, f.what) for f in T.D.examine(m)])
    rows = [(k[0], n, t) for k, n, t, *_ in real()] + by_hand(); random.Random(8).shuffle(rows); turn = lambda i, x: {'role': 'model' if i % 2 else 'user', 'parts': [{'text': x}]}
    (ROOT / 'next_class/vague_v1.jsonl').write_text(''.join(json.dumps({'contents': [turn(i, x) for i, x in enumerate(t)]}, ensure_ascii=False) + '\n' for *_, t in rows), encoding='utf-8')
    with (ROOT / 'next_class/vague_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'kind', 'map']); w.writerows([i, k, n] for i, (k, n, _) in enumerate(rows, 1))
    print(len(rows), 'lessons; the longest', max(sum(map(len, t)) for *_, t in rows), 'characters'); print(collections.Counter(k for k, *_ in rows).most_common())
