"""The giant workshop: one wish becomes a map with many layouts, and the game chooses one each time.

    import giant
    layouts = giant.make_layouts(ask, wish, 12)
    made = giant.build(ask, wish, layouts, Path('my_giant'))
For every layout he makes a plan, writes the parts, and says in a few lines what is to be drawn; the program draws it point by point.
The layouts stand in one file like the maps of a real map pack: each is a whole map inside its own `if`.
"""
import json, re
from pathlib import Path
import drawing as D, library, workshop as W
from library import Shelf

# Drawings to show the form. As with the plans, he gets the one nearest to his layout.
SHOWN = {
 'river ford crossing border two banks countries divided bridge': ('a river from corner to corner with two fords', 'line WATER width 4 through 0 30, 30 42, 50 50, 70 58, 99 70\nspot SHALLOW radius 4 at 30 42\nspot SHALLOW radius 4 at 70 58'),
 'forest woods wall ring clearing arena palisade circle fortress': ('a ring of forest around a pond, with four gates', 'ring FOREST width 4 radius 24 around 50 50 gaps 4\nspot WATER radius 6 at 50 50'),
 'coast sea shore harbour bay gulf beach peninsula cape': ('a coast in the northwest with a strip of beach, and a stream that runs to it', 'edge BEACH depth 20 from northwest rough 4\nedge WATER depth 17 from northwest rough 4\nline WATER width 3 through 55 12, 52 50, 70 99\nspot SHALLOW radius 4 at 52 50'),
 'islands isles sea archipelago ocean water': ('an island in the middle of the sea, and four small ones around it', 'spot GRASS radius 9 at 50 50 rough 4\nspot GRASS radius 4 at 50 22\nspot GRASS radius 4 at 78 50\nspot GRASS radius 4 at 50 78\nspot GRASS radius 4 at 22 50'),
 'lakes lake ponds pond marsh swamp wetland oasis': ('three lakes with shallow edges', 'spot SHALLOW radius 10 at 50 50 rough 3\nspot WATER radius 7 at 50 50 rough 3\nspot SHALLOW radius 7 at 25 50\nspot WATER radius 4 at 25 50\nspot SHALLOW radius 7 at 75 50\nspot WATER radius 4 at 75 50'),
 'mountain hills ridge pass valley highland cliff plateau': ('a high ridge with a pass through the middle', 'line DIRT width 6 height 4 through 10 90, 30 68, 42 57\nline DIRT width 6 height 4 through 58 43, 70 32, 90 10\nspot DIRT3 radius 5 at 50 50')}


# ---------------------------------------------------------------- the list of layouts
def layouts_question(wish, n, had=()):
    text = (f'We build a giant random map for Age of Empires II: Definitive Edition. It holds {n} layouts, and the game chooses one of them each time it is played. The wish: {wish}\n\n'
            f'Write no script yet. Give {n} lines, one for each layout: its own name, a colon, then where the water, the woods and the heights lie, and what is worth fighting for. '
            'The layouts share the wish, but no two may have the same shape of land. Two lines of another map, to show the form:\n'
            'The Long Lake: a narrow lake from west to east that keeps the towns apart, with gold on its two shores\n'
            'The Broken Ring: a ring of dark pines around the middle, open at four places, and the relics inside it')
    if had: text += '\n\nThese we have already. Give others:\n' + '\n'.join(f'{a}: {b}' for a, b in had)
    return text


def read_layouts(text, had=()):
    out, names = [], {a.lower() for a, _ in had}
    for line in re.sub(r'[*#`]', '', text).splitlines():
        line = re.sub(r'^\s*Name\s*:\s*([^,:]{3,40}),\s*', r'\1: ', line)           # he sometimes writes the word Name itself
        m = re.match(r'\s*(?:[-•]|(?:Layout\s*)?\d+\s*[.):-])?\s*([A-Z][^:]{2,40}?)\s*:\s*(.{25,})', line)
        if m and m[1].lower() not in names and m[1].lower() not in ('name', 'the wish'): names.add(m[1].lower()); out.append((m[1].strip(), m[2].strip()))
    return out


def make_layouts(ask, wish, n, had=()):
    """[(name, what it looks like)]; he is asked again while some are missing, but not for ever."""
    had, out = list(had), []
    for _ in range(3 + n // 8):
        few = min(n - len(out), 8)                   # more than eight at once, and he begins to repeat himself
        if few < 1: break
        answer = library.once(ask([{'role': 'system', 'content': library.SYSTEM}, {'role': 'user', 'content': layouts_question(wish, few, had + out)}]))
        out += read_layouts(answer, had + out)[:few]
    return out


# ---------------------------------------------------------------- the drawing of one layout
def drawing_question(wish, name, looks, plan, ground):
    keys = list(SHOWN); near = (Shelf([(k, i) for i, k in enumerate(keys)]).find(f'{name} {looks} {plan["Lands"]}', 1, 1) or [(0, 0)])[0][0]
    about, lines = SHOWN[keys[near]]
    kinds = 'WATER, DEEP_WATER, SHALLOW, BEACH, GRASS, GRASS3, DIRT, DIRT3, DESERT, SNOW, ICE, ROAD, FOREST, PINE_FOREST, SNOW_FOREST, PALM_DESERT (a palm wood), JUNGLE, BAMBOO, MEDITERRANEAN_FOREST, DLC_MANGROVEFOREST, DLC_FORESTDEAD, LEAVES, GRASS_SNOW, DIRT_SNOW, DLC_CRACKED, ROAD2'
    return (f'We draw the land of a map. The wish: {wish}\nThis layout is {name}: {looks}\nThe plan says of the lands: {plan["Lands"]}\nThe plan says of the roads and fords: {plan["Roads and fords"]}\n\n'
            f'The ground everywhere is {ground}. Say in two to eight lines what is drawn on it, and a program will work out every point. The kinds of line:\n'
            + '\n'.join(f'- `{f}`' for f in D.FORM.values())
            + f'\n\nAny line may also end with `height 3` for high ground or `rough 4` for a ragged edge. Places are two numbers from 0 to 99: `0 0` is the west corner, `99 0` the north corner, `99 99` the east corner, `0 99` the south corner, `50 50` the middle. A later line lies over an earlier one. '
            + f'Terrains: {kinds}. Leave open ground for eight towns, and a ford or a gap wherever water would part the players.\n\nThis is a drawing for another map, {about}, to show the form:\n```draw\n{lines}\n```\n\nGive one ```draw block for this layout, and no words outside it.')



def drawing_faults(text, ground, seed, earlier=()):
    out = D.faults(text, ground, seed)
    if not out and any(D.lines_of(text) == D.lines_of(e) for e in earlier): out.append('this very drawing belongs to another map: draw what this layout says, with other shapes and places')
    return out


def send_back(found): return 'The program cannot draw this yet:\n' + '\n'.join('- ' + f for f in found[:6]) + '\n\nWrite the whole drawing again with these things mended.'


def one_drawing(ask, wish, name, looks, plan, ground, earlier=(), tries=2):
    """{'text', 'mended', 'gone', 'faults'}; '' if nothing sound came of it, and then the towns stand in a circle."""
    start = [{'role': 'system', 'content': library.SYSTEM}, {'role': 'user', 'content': drawing_question(wish, name, looks, plan, ground)}]
    talk, best = start, None
    earlier = list(earlier) + [start[1]['content'].split('```draw\n')[1].split('\n```')[0]]          # he likes to hand back the very drawing that he was shown
    for rounds in range(tries + 1):
        text = '\n'.join(D.lines_of(ask(talk))[:12]); found = drawing_faults(text, ground, name, earlier)
        if best is None or len(found) < len(best[1]): best = (text, found)
        if not found: return {'text': text, 'mended': rounds, 'gone': [], 'faults': []}
        talk = start + [{'role': 'assistant', 'content': f'```draw\n{text}\n```'}, {'role': 'user', 'content': send_back(found)}]
    lines, gone, fords = best[0].split('\n'), [], []
    for _ in range(3):                                # a missing ford the program can lay by itself, and he keeps his river
        want = [m[1] for f in drawing_faults('\n'.join(lines), ground, name, earlier) for m in [re.search(r'add a ford across the water, such as `([^`]+)`', f)] if m]
        if not want: break
        lines.append(want[0]); fords.append(want[0])
    while lines and drawing_faults('\n'.join(lines), ground, name, earlier):
        at = min(range(len(lines)), key=lambda i: (len(drawing_faults('\n'.join(lines[:i] + lines[i + 1:]), ground, name, earlier)) if len(lines) > 1 else 0, i))
        gone.append(lines.pop(at))                    # what he would not mend goes, line by line
    return {'text': '\n'.join(lines), 'mended': tries, 'gone': [g for g in gone if g not in fords], 'fords': [f for f in fords if f in lines], 'faults': []}


# ---------------------------------------------------------------- one layout
def settle(parts, text, seed):
    """The lands with the drawing in them, and the towns at places that the drawing leaves free."""
    code = parts['lands']['code']; ground = (re.search(r'\bbase_terrain\s+(\w+)', W.bare(code)) or [0, 'GRASS'])[1]
    if not text: return parts['players']['code'], code
    own = re.search(r'(?:^[ \t]*/\*[^\n]*\*/[ \t]*\n)?^[ \t]*create_player_lands\s*\{([^{}]*)\}', code, re.M); inside = own[1] if own else ''
    soil = (re.search(r'\bterrain_type\s+(\w+)', inside) or [0, 'GRASS'])[1]; all_of_it = (re.search(r'\bland_percent\s+(\d+)', inside) or [0, 45])[1]
    each = max(2, min(8, round(int(all_of_it) / 8))); base = min(12, max(6, int((re.search(r'\bbase_size\s+(\d+)', inside) or [0, 9])[1])))
    towns = '/* The towns, at places that the drawing leaves free */\n' + D.seats(D.towns(text, ground, seed), soil, each, base)
    code = code.replace(own[0], towns, 1) if own else code + '\n' + towns
    return '<PLAYER_SETUP>\ndirect_placement', code + '\n\n/* The drawing: each remark is a line that he wrote, and under it the points that the program worked out */\n' + D.lands(text, seed)


def script_of(wish, layout, by='Vitruvius'):
    parts = dict(layout['parts']); players, lands = settle(parts, layout['drawing']['text'], layout['name'])
    parts['players'], parts['lands'] = dict(parts['players'], code=players), dict(parts['lands'], code=lands)
    code = W.join(wish, layout['plan'], parts, by).split('*/', 1)[1].strip()
    return code if '<ELEVATION_GENERATION>' in code or 'base_elevation' not in code else code.replace('<TERRAIN_GENERATION>', '<ELEVATION_GENERATION>\n\n<TERRAIN_GENERATION>', 1)


def join(wish, layouts, by='Vitruvius'):
    """One file. The last layout stands under `else`, so that the game always finds one."""
    safe, n = (lambda t: re.sub(r'\*/|/\*', '', t)), len(layouts); share = 100 // n
    out = [f'/* {n} layouts from one wish: {safe(wish)}\n   Written in parts by {by} and drawn point by point by a program. Checked by a program and not yet by the game.\n\n' + '\n'.join(f"   LAYOUT_{i}  {safe(l['name'])}: {safe(l['looks'])}" for i, l in enumerate(layouts, 1)) + ' */',
           '/* The game draws one lot */\nstart_random\n' + '\n'.join(f'  percent_chance {share + (i <= 100 - share * n)} #define LAYOUT_{i}' for i in range(1, n + 1)) + '\nend_random' if n > 1 else '',
           '/* Two teams of at most four each: then every team has its own side */\n' + D.GUARD, '/* How large one drawn piece must be on each size of map, so that no gap opens */\n' + D.CONSTANTS]
    for i, l in enumerate(layouts, 1):
        if n > 1: out.append('else' if i == n else f"{'if' if i == 1 else 'elseif'} LAYOUT_{i}")
        out.append(f"/* ################ LAYOUT {i}: {safe(l['name'])} ################ */\n\n" + script_of(wish, l, by))
    return '\n\n'.join(filter(None, out + (['endif'] if n > 1 else []))) + '\n'


def whole_faults(wish, layouts):
    """Each layout is read as a map of its own; then the frame that holds them."""
    out = []
    for i, l in enumerate(layouts, 1): out += [f"Layout {i}, {l['name']}: {f}" for f in W.whole_faults(D.GUARD + '\n' + D.CONSTANTS + '\n' + script_of(wish, l)) if 'ODD_TEAMS' not in f]
    text = W.bare(join(wish, layouts)); n = lambda w: len(re.findall(rf'(?<![\w]){w}\b', text))
    if n('if') != n('endif'): out.append('some `if` is never closed')
    if n('start_random') != n('end_random'): out.append('some `start_random` is never closed')
    return out


def build(ask, wish, names, folder, versions=1, say=print):
    """Writes folder/map.rms, folder/report.md and a picture of each layout. A second call goes on where the first stopped."""
    folder = Path(folder); folder.mkdir(parents=True, exist_ok=True); store = folder / 'giant.json'; mark = {'wish': wish, 'names': [list(x) for x in names]}
    kept = json.loads(store.read_text(encoding='utf-8')) if store.exists() else {}
    kept = kept if kept.get('mark') == mark else {'mark': mark, 'town': None, 'layouts': {}}
    save = lambda: store.write_text(json.dumps(kept, ensure_ascii=False), encoding='utf-8')
    for i, (name, looks) in enumerate(names, 1):
        l = kept['layouts'].setdefault(str(i), {'name': name, 'looks': looks, 'plan': None, 'drawing': None, 'parts': {}}); parts = l['parts']
        here = f'{wish}\nThis layout is {name}: {looks}'; tell = lambda what: say(f'Layout {i} of {len(names)}, {name}: {what} ...')
        if not l['plan']: tell('the plan'); l['plan'] = W.make_plan(ask, here); save()
        plan = l['plan']
        def part(key, second=False):
            n, job = next((n, j) for n, j in enumerate(W.JOBS, 1) if j[0] == key); at = key + '_2' * second
            if at in parts or second and not parts[key]['code']: return
            before = '\n'.join([parts[j[0]]['code'] for j in W.JOBS[:n - 1] if j[0] in parts] + [f"create_land {{ terrain_type {s} }}" for s in dict.fromkeys(x.soil for x in D.read((l['drawing'] or {}).get('text', ''))[0])])
            tell(job[2] + ', second version' * second); parts[at] = W.one_part(ask, n, job, here, plan, before, parts[key]['code'] if second else ''); save()
        part('players'); part('lands')
        ground = (re.search(r'\bbase_terrain\s+(\w+)', W.bare(parts['lands']['code'])) or [0, 'GRASS'])[1]
        if not l['drawing']:
            tell('the drawing'); l['drawing'] = one_drawing(ask, wish, name, looks, plan, ground, [x['drawing']['text'] for k, x in kept['layouts'].items() if x['drawing'] and k != str(i)]); save()
        for job in W.JOBS[2:]:
            if job[0] == 'town':
                if not kept['town']: part('town'); kept['town'] = parts['town']; save()
                parts['town'] = kept['town']                  # every layout begins alike, so it is written once
                continue
            part(job[0])
            if versions > 1 and job[0] in W.TWICE: part(job[0], True)
        try: D.picture(l['drawing']['text'], ground, D.towns(l['drawing']['text'], ground, name) if l['drawing']['text'] else [], folder / f'layout_{i:02}.png', name)
        except ImportError: pass
    done = [kept['layouts'][str(i)] for i in range(1, len(names) + 1)]
    code = join(wish, done); lost = [f"{l['name']}: {x}" for l in done for x in W.missing(script_of(wish, l), l['parts'], l['plan'])]
    if not lost: code += f'\n/* {library.SEAL} */\n'
    left = whole_faults(wish, done); held = dict(W.count(code), characters=len(code), **{'points drawn': len(re.findall(r'base_size PIECE_', code))})
    notes = []
    for i, l in enumerate(done, 1):
        d, tag = l['drawing'], f"Layout {i}, {l['name']}"
        if not d['text']: notes.append(f'{tag}: no sound drawing came of it, so the towns stand in a circle on open ground.')
        elif d['gone']: notes.append(f"{tag}: these lines of the drawing were taken out: {'; '.join('`' + g + '`' for g in d['gone'])}.")
        if d.get('fords'): notes.append(f"{tag}: the program laid {'a ford' if len(d['fords']) == 1 else 'fords'} so that the players can meet: {'; '.join('`' + f + '`' for f in d['fords'])}.")
        for key, p in l['parts'].items():
            what = next(j[2] for j in W.JOBS if j[0] == key.replace('_2', ''))
            if key == 'town' and i > 1: continue
            if p['spare']: notes.append(f'{tag}, {what}: all or some of it is our plain spare part.')
            elif not p['code'] and '_2' not in key and not p.get('unwanted'): notes.append(f'{tag}, {what}: left out, for he did not write it soundly.')
            if p['faults'] and p['code']: notes.append(f"{tag}, {what}: not quite as planned: {'; '.join(p['faults'])}.")
            if p['gone']: notes.append(f"{tag}, {what}: the checker took out {'; '.join(p['gone'])}.")
    report = [f'# A map with {len(done)} layouts', '', f'**The wish:** {wish}', '', '## The layouts', ''] + [f"{i}. **{l['name']}**: {l['looks']}" for i, l in enumerate(done, 1)]
    report += ['', '## What the script holds', ''] + [f'- {k}: {v:,}' for k, v in held.items()] + ['', '## What happened on the way', ''] + ([f'- {x}' for x in notes] or ['- He wrote every part himself.'])
    report += ['', '## What the checker still finds', ''] + ([f'- {x}' for x in left] or ['- Nothing. It reads names, places and a little sense; only the game shows whether the map works and whether it is fun.'])
    for i, l in enumerate(done, 1): report += ['', f"## Layout {i}: {l['name']}", ''] + [f'- **{k}:** {v}' for k, v in l['plan'].items()] + (['', '```draw', l['drawing']['text'], '```'] if l['drawing']['text'] else [])
    if lost: report[1:1] = ['', f"**This map is not finished, so there is no `map.rms`.** Missing: {'; '.join(lost)}. What there is lies in `draft.txt`."]; (folder / 'map.rms').unlink(missing_ok=True)
    (folder / ('draft.txt' if lost else 'map.rms')).write_text(code, encoding='utf-8'); (folder / 'report.md').write_text('\n'.join(report) + '\n', encoding='utf-8')
    return {'code': code, 'faults': left, 'notes': notes, 'count': held, 'layouts': done, 'missing': lost}
