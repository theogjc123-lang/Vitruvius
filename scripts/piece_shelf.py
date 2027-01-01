"""A shelf of map pieces cut from real maps, and the lessons on fitting them in. Writes pieces/, next_class/pieces_v1.jsonl and its _sources.csv.

    python3 scripts/piece_shelf.py

A piece goes on the shelf only if it stands on its own: the checks of wound_lessons.py find nothing wrong in it and every name in it is known to the game.
It is fitted into a real map only if that map lacks it and has every ground that the piece names; the whole is checked again. Maps of the exams stay out. The maps in rms/ are only read."""
import collections, csv, json, random, re, shutil, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import doctor as D, wound_lessons as W
E, G = D.EACH, D.GAIA
obj = lambda names: lambda head, body: head[0] == 'create_object' and re.fullmatch(names, head[1] if len(head) > 1 else '')
mine = lambda names: lambda head, body: obj(names)(head, body) and E in body
field = lambda names: lambda head, body: obj(names)(head, body) and E not in body
LINKS = r'create_connect_\w+'
# kind: (title, section, blocks that may stand in it, blocks that must, most blocks, questions)
KINDS = {
 'start': ('The start: Town Center, villagers, scout', 'OBJECTS', mine(r'TOWN_CENTER|VILLAGER|SCOUT'), ['TOWN_CENTER', 'VILLAGER', 'SCOUT'], 4, ['Give me the block that sets up each player: Town Center, villagers and scout.', 'How do I place the start of every player?']),
 'home_mines': ('Gold, stone and berries at home', 'OBJECTS', mine(r'GOLD|STONE|FORAGE'), ['GOLD', 'STONE', 'FORAGE'], 6, ['I need fair gold, stone and berries near every town.', 'Write the home resources: gold, stone, berries, the same for everyone.']),
 'hunt': ('Deer and boar at home', 'OBJECTS', mine(r'DEER|BOAR'), ['DEER', 'BOAR'], 5, ['Give each player deer and boar.', 'Which block gives every player some hunt?']),
 'herd': ('Sheep at home', 'OBJECTS', mine(r'SHEEP'), ['SHEEP'], 4, ['Each player needs sheep at the start. Write it.', 'How do I place sheep for everybody, some close and some farther off?']),
 'far_mines': ('Gold and stone in the open field', 'OBJECTS', field(r'GOLD|STONE'), ['GOLD', 'STONE'], 4, ['I want extra gold and stone out in the field, more on larger maps.', 'Write neutral gold and stone for the middle of the game.']),
 'relics': ('Relics', 'OBJECTS', field(r'RELIC'), ['RELIC'], 1, ['Place relics far from the towns and from each other.', 'Give me a relic block.']),
 'wolves': ('Wolves', 'OBJECTS', field(r'WOLF'), ['WOLF'], 2, ['Let some wolves roam, but not at the town gates.', 'How do I add wolves?']),
 'trees': ('Single trees', 'OBJECTS', lambda h, b: h[0] == 'create_object' and len(h) > 1 and re.fullmatch(r'\w*TREE', h[1]), ['TREE'], 3, ['I want single trees here and there, some near the towns.', 'Write straggler trees.']),
 'fish': ('Fish', 'OBJECTS', field(r'FISH|SHORE_FISH|TUNA|SALMON|SNAPPER|DORADO|MARLIN[12]'), ['FISH|TUNA|SALMON|SNAPPER|DORADO|MARLIN'], 6, ['My map has water and no fish. Write some.', 'Put deep fish and shore fish into the sea.']),
 'fords': ('Fords: shallows where a way crosses water', 'CONNECTION', lambda h, b: re.fullmatch(LINKS, h[0]) and re.search(r'replace_terrain \w*WATER\w* \w*SHALLOW\w*', b), ['create_connect'], 1, ['A river parts the players. Make fords so that they can walk across.', 'How do I make a shallow crossing?']),
 'roads': ('Ways through the woods', 'CONNECTION', lambda h, b: re.fullmatch(LINKS, h[0]) and re.search(r'replace_terrain \w*(FOREST|JUNGLE|BAMBOO)\w* ', b) and not re.search('WATER', b), ['create_connect'], 1, ['My forests wall the players in. Cut ways through them.', 'Make sure that everybody can reach everybody on foot.']),
 'hills': ('Hills', 'ELEVATION', lambda h, b: h[0] == 'create_elevation', ['create_elevation'], 3, ['The land is flat as a table. Give me hills.', 'Write a hills section.']),
 'center': ('A land in the middle', 'LAND', lambda h, b: h[0] == 'create_land' and re.search(r'land_position 50 50', b), ['create_land'], 1, ['I want a piece of land of its own in the exact middle.', 'Put one central land on the map, at the same distance from all.']),
 'regicide': ('Regicide: king and castle', 'OBJECTS', mine(r'KING|CASTLE|VILLAGER'), ['KING', 'CASTLE'], 4, ['Make my map fit for Regicide.', 'What must I add so that Regicide works, with a king and a castle?']),
 'cliffs': ('Cliffs', 'CLIFF', None, [], 0, ['I want some cliffs.', 'Write the cliff section.']),
}


def runs(text):
    """{kind: [piece]} of one map"""
    words, notes, _ = D.lex(text); bare = text
    for a, b in reversed(notes): bare = bare[:a] + bare[b or len(bare):]          # some sections are switched off by a remark
    blocks, section, i, out = [], '', 0, collections.defaultdict(list)
    while i < len(words):
        t = words[i].text
        if re.fullmatch(r'<[A-Z_]+>', t): section = t; blocks.append(None)
        elif t.startswith('create_'):
            j = i + 1
            while j < len(words) and words[j].text != '{' and not words[j].text.startswith(('create_', '<')) and j - i < 4: j += 1
            if j < len(words) and words[j].text == '{':
                k = next((k for k in range(j, len(words)) if words[k].text == '}'), None)
                if k is None: break
                blocks.append((section, [w.text for w in words[i:j]], ' '.join(w.text for w in words[j + 1:k]), words[i].at, words[k].end)); i = k
        elif t in ('if', 'elseif', 'else', 'endif', 'start_random', 'percent_chance', 'end_random'): blocks.append((t, words[i].at, words[i].end))
        i += 1
    for kind, (_, home, fits, must, most, _) in KINDS.items():
        if kind == 'cliffs':
            m = re.search(r'^<CLIFF_GENERATION>\n(.*?)(?=^<|\Z)', bare, re.M | re.S)
            if m and 'min_number_of_cliffs' in m[1]: out[kind].append('\n'.join(l for l in m[1].split('\n') if l.strip()))
            continue
        run = []
        for b in blocks + [None]:
            if b and len(b) == 5 and b[0] == f'<{home}_GENERATION>' and fits(b[1], b[2]) and not re.search(r'\b(if|start_random|actor_area\w*|avoid_actor_area|place_on_specific_land_id)\b', b[2]) and len(run) < most: run.append(b); continue
            if run and all(any(re.search(m, ' '.join(x[1])) for x in run) for m in must): out[kind].append('\n\n'.join(shape(text[x[3]:x[4]]) for x in run))
            run = []
    return out


def shape(code):
    """The same words in an even dress"""
    words = [w for w in D.lex(code)[0]]; head = [w.text for w in words[:next(i for i, w in enumerate(words) if w.text == '{')]]; lines = collections.defaultdict(list)
    n = 0
    for w in words[len(head) + 1:-1]:
        if w.text in W.COMMANDS and not w.text.isupper(): n += 1
        lines[n].append(w.text)
    return ' '.join(head) + ' {\n' + '\n'.join('  ' + ' '.join(l) for l in lines.values()) + '\n}'


def sound(kind, code): text = f'<{KINDS[kind][1]}_GENERATION>\n{code}'; return not W.found(text) and not W.missing(text)
def harvest(task):
    name, raw = task; text = W.tidy(raw)
    return name, [(k, c) for k, cs in runs(text).items() for c in dict.fromkeys(cs) if len(c) < 1600 and sound(k, c)]



def plain(kind, code):
    """No freaks: no lots, no giant numbers, and what the piece needs to do its work"""
    if re.search(r'rnd\(|resource_delta|\(', code) or kind not in ('hills', 'cliffs', 'fords', 'roads') and any(int(x) > 120 for x in re.findall(r'number_of_(?:objects|groups) (\d+)', code)): return False
    blocks = [b for b in code.split('\n\n')]
    if any('set_scale_by_size' in b and 'set_scale_by_groups' in b or 'set_scaling_to_map_size' in b and 'set_scaling_to_player_number' in b for b in blocks): return False          # they exclude each other
    each = lambda key: [int(m[1]) if (m := re.search(rf'{key} (\d+)', b)) else None for b in blocks]
    if kind in ('home_mines', 'hunt', 'herd'): return all(G in b for b in blocks) and all(x and 3 <= x <= 40 for x in each('max_distance_to_players')) and all(x and x <= 12 for x in each('number_of_objects'))
    if kind in ('relics', 'wolves', 'far_mines'): return all(G in b for b in blocks) and all(x and 15 <= x <= 60 for x in each('min_distance_to_players')) and all(each('number_of_objects'))
    if kind == 'start': return len(blocks) == 3 and 'max_distance_to_players 0' in code
    if kind == 'hills': return all(x and x <= 3000 for x in each('number_of_tiles'))
    if kind == 'trees': return all(G in b for b in blocks) and all(each('number_of_objects'))
    if kind == 'fish': return all(G in b for b in blocks) and len(blocks) > 1 and 'SHORE_FISH' in code
    return True


NAME = {'TOWN_CENTER': 'Town Center', 'VILLAGER': 'villagers', 'SCOUT': 'the scout', 'GOLD': 'gold', 'STONE': 'stone', 'FORAGE': 'berries', 'RELIC': 'relics', 'WOLF': 'wolves', 'SHEEP': 'sheep', 'DEER': 'deer', 'BOAR': 'boar', 'KING': 'the king', 'CASTLE': 'the castle'}
def tell(kind, code):
    """What the numbers of the piece say, and nothing more"""
    out = []
    for b in code.split('\n\n'):
        head = re.match(r'create_object (\w+)', b); num = lambda key: (re.search(rf'\b{key} (\d+)', b) or [0, ''])[1]
        if not head: continue
        who = NAME.get(head[1], f'`{head[1]}`'); n, g, lo, hi = num('number_of_objects'), num('number_of_groups'), num('min_distance_to_players'), num('max_distance_to_players')
        t = f'{who[0].upper() + who[1:]}: ' + (f'{g} groups of {n}' if g and n and g != '1' else n or ('as many as the civilization should have (no number is written),' if head[1] == 'VILLAGER' else 'one')) + (' for each player' if E in b else ' before scaling, and the number grows with the size of the map' if 'set_scaling_to_map_size' in b else ' for every player in the game' if 'set_scaling_to_player_number' in b else '')
        if hi == '0': t += ', on the very spot where the player begins'
        elif lo and hi: t += f', {lo} to {hi} tiles away' if lo != hi else f', {lo} tiles away'
        elif lo: t += f', at least {lo} tiles from the players'
        elif hi: t += f', at most {hi} tiles away'
        apart = num('temp_min_distance_group_placement'); t += f', and {apart} tiles between the groups' if apart else ''
        out.append('- ' + t + '.')
    if kind == 'fords': out = ['Where the way crosses water, the water turns to shallows, and units walk through. ' + ('It joins the lands of all players.' if 'all_players' in code else 'It joins the lands of each team.' if 'teams' in code else 'It joins the lands that the command names.')]
    if kind == 'roads': out = ['Wherever the way meets a wood, the trees give place to open ground.']
    if kind == 'hills': out = [f'- Hills up to {h} high' + (f', in {c[1]} groups' if (c := re.search(r'number_of_clumps (\d+)', b)) else '') + (f', on {t[1]} only' if (t := re.search(r'base_terrain (\w+)', b)) else '') + '.' for b in code.split('\n\n') for h in re.findall(r'create_elevation (\d+)', b)]
    if kind == 'center': out = [f'The land begins on the exact middle, `land_position 50 50`, and is made of `{re.search(r"terrain_type (\w+)", code)[1]}`.' if 'terrain_type' in code else 'The land begins on the exact middle, `land_position 50 50`.']
    if kind == 'cliffs': v = dict(re.findall(r'(\w+_\w+) +(\d+)', code)); out = [f'Between {v["min_number_of_cliffs"]} and {v.get("max_number_of_cliffs", "?")} cliffs.'] if 'max_number_of_cliffs' in v else ['How many, the first line says.']
    return '\n'.join(out)


NEED = {'start': 'The players need a land of their own, `create_player_lands`, or nobody is placed.', 'home_mines': f'`{G}` must stand beside `{E}`, for no player owns a mine.', 'hunt': 'Keep the beasts out of each other\'s way by the order: what stands first takes its place first.', 'herd': 'Nearer sheep are found at once, farther ones must be scouted.', 'far_mines': 'The least distance to the players keeps this gold out of the towns, so it must be fought for.', 'relics': 'Relics belong to nobody, so no player line is needed.',
 'wolves': 'The distance keeps them off the first villagers.', 'trees': 'Place them after the mines, so that they do not take the best ground.', 'fish': 'It needs water on the map, or nothing is placed.', 'fords': 'Write a `replace_terrain` for every kind of water the way may meet: a kind that is not named stays as it is.', 'roads': 'Each kind of forest on your map wants a line of its own here.', 'hills': 'Hills see only the grounds laid in `<LAND_GENERATION>`, for the forests come later.', 'center': 'The land of the players must leave room for it in the middle.', 'regicide': 'With `if REGICIDE` around it, other games do not notice it.', 'cliffs': 'The section stands between the hills and the terrains.'}
def dress(kind, code): return f'if REGICIDE\n{code}\nendif' if kind == 'regicide' else code


# ---------------------------------------------------------------- fitting a piece into a real map
ORDER = ['PLAYER_SETUP', 'LAND', 'ELEVATION', 'CLIFF', 'TERRAIN', 'CONNECTION', 'OBJECTS']
GROUND = {g.upper() for g in D.tables()[2]}
LACKS = {'start': r'TOWN_CENTER', 'home_mines': r'\b(GOLD|STONE|FORAGE)\b', 'hunt': r'\b(DEER|BOAR)\b', 'herd': r'SHEEP|COW|GOAT|TURKEY|LLAMA', 'relics': r'RELIC', 'wolves': r'WOLF|BEAR|JAGUAR|TIGER|LION', 'fish': r'FISH', 'trees': r'create_object \w*TREE', 'fords': r'create_connect', 'roads': r'create_connect', 'hills': r'ELEVATION_GENERATION|base_elevation', 'center': r'land_position', 'regicide': r'REGICIDE|KING|CASTLE', 'cliffs': r'CLIFF_GENERATION'}


def fit(host, kind, code):
    """(the map with the piece in it, the line after which it stands, is the heading new), or None"""
    if kind not in LACKS or re.search(LACKS[kind], host): return
    heads = [(m[1], m.start()) for m in re.finditer(r'^<(\w+?)(?:_GENERATION)?>', host, re.M)]; names = [h for h, _ in heads]; home = KINDS[kind][1]
    if len(set(names)) != len(names) or not set(names) <= set(ORDER): return
    ends = [a for _, a in heads] + [len(host)]; lands = next((host[a:min(e for e in ends if e > a)] for n, a in heads if n == 'LAND'), ''); asked = {w for w in re.findall(r'\b[A-Z][A-Z0-9_]+\b', re.sub(r'create_object \w+', '', code)) if w in GROUND}
    if kind == 'hills' and not (asked and all(re.search(rf'\b{t}\b', lands) for t in asked)): return
    if kind in ('fords', 'roads') and not any(re.search(rf'create_terrain {t}\b|(terrain_type|base_terrain) {t}\b', host) and a != b and re.search('WATER' if kind == 'fords' else 'FOREST|JUNGLE|BAMBOO', a) for a, b in re.findall(r'replace_terrain (\w+) (\w+)', code) for t in [a]): return
    if kind in ('fords', 'roads') and set(re.findall(r'(?:create_terrain|terrain_type|base_terrain) (\w*(?:WATER|FOREST|JUNGLE)\w*)' if kind == 'fords' else r'create_terrain (\w*(?:FOREST|JUNGLE|BAMBOO)\w*)', host)) & ({x for x in GROUND if 'WATER' in x} if kind == 'fords' else GROUND) - set(re.findall(r'replace_terrain (\w+)', code)): return
    if kind not in ('hills', 'fords', 'roads') and not all(re.search(rf'\b{t}\b', host) for t in asked): return
    if kind == 'fish' and 'WATER' not in host: return
    new = home not in names; later = [a for n, a in heads if (ORDER.index(n) > ORDER.index(home) if new else a > dict(heads)[home])]; at = min(later) if later else len(host)
    before = re.sub(r'(\s*/\*[^\n]*\*/)+\s*$', '', host[:at]).rstrip() if later else host.rstrip(); rest = host[len(before):].strip('\n'); put = (f'<{home}_GENERATION>\n' if new else '') + dress(kind, code)
    whole = f'{before}\n\n{put}\n\n{rest}'.rstrip(); last = before.split('\n')[-1].strip()
    return (whole, put, next((n for n, a in heads if a == at), ''), new) if not W.found(whole) else None


def strip(host, kind):
    """The map without its own pieces of this kind"""
    names = {'home_mines': 'GOLD|STONE|FORAGE', 'hunt': 'DEER|BOAR', 'herd': 'SHEEP', 'relics': 'RELIC', 'wolves': 'WOLF', 'fish': r'\w*FISH|TUNA|SALMON|SNAPPER|DORADO|MARLIN[12]?', 'trees': r'\w*TREE', 'start': 'TOWN_CENTER|VILLAGER|SCOUT'}.get(kind)
    return re.sub(r'\n{3,}', '\n\n', re.sub(rf'^[ ]*create_object\s+(?:{names})\s*\{{[^{{}}]*\}}[ ]*\n?', '', host, flags=re.M)) if names else host


def heading(n): return f'<{n}>' if n == 'PLAYER_SETUP' else f'<{n}_GENERATION>'
def placed(kind, nxt, new):
    home = heading(KINDS[kind][1])
    return (f'Your map has no `{home}` section yet, so it comes with its heading' if new else f'It goes to the end of `{home}`') + (f', before `{heading(nxt)}`.' if nxt else ', at the end of the file.')


WISH = {'home_mines': 'gold, stone and berries for each player', 'hunt': 'deer and boar for each player', 'herd': 'sheep for each player', 'relics': 'relics', 'wolves': 'wolves', 'fish': 'fish', 'trees': 'single trees', 'fords': 'fords through the water', 'roads': 'ways through the woods', 'hills': 'hills', 'center': 'a land in the middle', 'regicide': 'what Regicide needs', 'cliffs': 'cliffs', 'start': 'the start of the players'}


def build():
    rng = random.Random(15); teach, *_ = W.sets(); shelf = collections.defaultdict(dict); out = []; fence = W.fence
    with ProcessPoolExecutor(4) as pool:
        for name, xs in pool.map(harvest, teach, chunksize=8):
            for k, c in xs:
                if plain(k, c) and not W.split_shapes(c) & W.exam_shapes(): shelf[k].setdefault(W.squeeze(c), (c, name))
    shelf = {k: rng.sample(list(shelf[k].values()), len(shelf[k])) for k in KINDS}
    for k, (title, home, _, _, _, asks) in KINDS.items():
        seen = set()
        for c, name in shelf[k]:
            if len(seen) == 8: break
            facts = tell(k, c)
            if facts in seen and k not in ('fords', 'roads', 'center'): continue
            seen.add(facts if facts not in seen else facts + c); i = len(seen)
            q = asks[i % 2] if i < 3 else rng.choice(asks) + rng.choice([' Another version than the usual one.', ' Something from a real map, please.', ' Keep it short.', ' And tell me what the numbers do.', ' One I can paste as it is.'])
            out.append((q, f'Under `<{home}_GENERATION>`:\n\n{fence(dress(k, c))}\n\n{facts}\n\n{NEED[k]} This piece comes from the real map {Path(name).stem}.', 'piece', k, name, name))
    hosts = [(n, W.tidy(t)) for n, t in teach]; hosts = [(n, t) for n, t in hosts if 900 < len(t) < 6500 and not W.found(t) and not W.missing(t) and not W.split_shapes(t) & W.exam_shapes() and '#include' not in t and 'TOWN_CENTER' in t and not re.search(r'@\w|https?:|www\.|discord', t, re.I)]; rng.shuffle(hosts); done = collections.Counter(); busy = collections.Counter()
    for turn in range(7):
        for n, whole_host in hosts:
            for k in sorted(LACKS, key=lambda k: (done[k], rng.random())):
                if (n, k) in busy or done[k] > 16: continue
                t = strip(whole_host, k)
                hit = next(((c, src, got) for c, src in rng.sample(shelf[k], min(25, len(shelf[k]))) if src != n and (got := fit(t, k, c))), None)
                if not hit: continue
                c, src, (whole, put, nxt, new) = hit; done[k] += 1; busy[(n, k)] += 1; full = rng.random() < .4
                ask = (rng.choice(['Add {} to this map and give me the whole file back.', 'I want {} on this map. Send me the complete script, please.']) if full else rng.choice(['Add {} to this map. Only the new part, and tell me where it goes.', 'This map lacks {}. What do I paste, and where?', 'Where and how do I put {} into this map?'])).format(WISH[k])
                out.append((f'{ask}\n\n{fence(t)}', f'{placed(k, nxt, new)}\n\n{tell(k, c)}\n\n' + (f'The whole map, from its first line to its last:\n\n{fence(whole)}\n\nThe rest I left as it was.' if full else f'{fence(put)}\n\n{NEED[k]}') + ' I have read it, not played it: generate the map and look.', 'whole' if full else 'fitted', k, n, src)); break
    return shelf, out, done


if __name__ == '__main__':
    shelf, out, done = build(); asked = [o[0] for o in out]; uniq = {}
    for o in out: uniq.setdefault(o[0], o)
    out = list(uniq.values()); old = {json.loads(l)['contents'][0]['parts'][0]['text'] for p in [*(ROOT / 'training').glob('*.jsonl'), *(ROOT / 'next_class').glob('*.jsonl')] if p.name != 'pieces_v1.jsonl' for l in p.read_text(encoding='utf-8').splitlines()}
    assert not old & set(uniq); random.Random(2).shuffle(out)
    (ROOT / 'next_class/pieces_v1.jsonl').write_text(''.join(json.dumps({'contents': [{'role': 'user', 'parts': [{'text': o[0]}]}, {'role': 'model', 'parts': [{'text': o[1]}]}]}, ensure_ascii=False) + '\n' for o in out), encoding='utf-8')
    with (ROOT / 'next_class/pieces_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'form', 'kind', 'map', 'piece_from']); w.writerows([i, *o[2:]] for i, o in enumerate(out, 1))
    (ROOT / 'pieces').mkdir(exist_ok=True); index = ['# A shelf of map pieces', '', 'Cut from real maps, each sound by itself; the map it comes from is named. Checked by program, not played one by one. Made by `scripts/piece_shelf.py`.', '']
    for k, (title, home, *_) in KINDS.items():
        some = shelf[k][:12]; index.append(f'- [{title}]({k}.md): {len(some)} pieces'); (ROOT / f'pieces/{k}.md').write_text(f'# {title}\n\nSection `<{home}_GENERATION>`. {NEED[k]}\n\n' + '\n\n'.join(f'## {i}. From {Path(n).stem}\n\n{tell(k, c)}\n\n{W.fence(dress(k, c))}' for i, (c, n) in enumerate(some, 1)) + '\n', encoding='utf-8')
    (ROOT / 'pieces/README.md').write_text('\n'.join(index) + '\n', encoding='utf-8')
    print({k: len(v) for k, v in shelf.items()}); print(len(out), 'lessons', collections.Counter(o[2] for o in out)); print(dict(done))
