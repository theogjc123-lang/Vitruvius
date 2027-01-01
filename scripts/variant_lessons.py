"""One real map, another game: Nomad, Regicide, Death Match, a duel, a team game, and the way back. Writes training/variants_v1.jsonl, its _sources.csv and exam/variants.jsonl.

    python3 scripts/variant_lessons.py
    python3 scripts/variant_lessons.py mark answers.jsonl

What each kind needs is from the chapter on game modes in Zetnus's guide; the choices beyond it (how far villagers scatter, how much more gold for eight) are ours and are called so in the answers. Every map is real."""
import collections, csv, json, random, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import doctor as D, split_packs as S, wound_lessons as W
E, G = D.EACH, D.GAIA
PREY = {'WOLF', 'JAGUAR', 'BEAR', 'LION', 'TIGER', 'CROCODILE', 'SNOW_LEOPARD', 'KOMODO_DRAGON', 'DIRE_WOLF'}
HERD = r'SHEEP|COW|DLC_COW\w*|GOAT|TURKEY|LLAMA|PIG|DLC_GOAT|DLC_PIG'
IDLE = re.compile(rf'FORAGE|DEER|BOAR|SHORE_FISH|\w*TREE|{HERD}')          # what Death Match has no use for
SAID = {'FORAGE': 'berries', 'DEER': 'deer', 'BOAR': 'boar', 'SHORE_FISH': 'shore fish', 'SHEEP': 'sheep', 'WOLF': 'wolves', 'JAGUAR': 'jaguars', 'GOLD': 'gold', 'STONE': 'stone', 'RELIC': 'relics', 'COW': 'cows', 'TURKEY': 'turkeys', 'LLAMA': 'llamas', 'GOAT': 'goats', 'PIG': 'pigs'}
def called(n): return 'loose trees' if n.endswith('TREE') else SAID.get(n, n.lower().replace('dlc_', '').replace('_', ' '))
def both(xs): xs = list(dict.fromkeys(xs)); return ', '.join(xs[:-1]) + (' and ' if len(xs) > 1 else '') + xs[-1]


def blocks(text):
    """Every create_ block: (command, name, body, first, last, arms it stands in). An arm is (name, which)."""
    words, *_ = D.lex(text); out, stack, i = [], [], 0
    while i < len(words):
        t = words[i].text
        if t == 'if': stack.append((words[i + 1].text if i + 1 < len(words) else '', 'if'))
        elif t in ('elseif', 'else') and stack: stack[-1] = (stack[-1][0], t if t == 'else' else 'elseif')
        elif t == 'start_random': stack.append(('dice', 'dice'))
        elif t in ('endif', 'end_random') and stack: stack.pop()
        elif t.startswith('create_'):
            j = next((j for j in range(i + 1, min(i + 4, len(words))) if words[j].text == '{'), None)
            if j:
                k = next((k for k in range(j, len(words)) if words[k].text == '}'), None)
                if k is None: break
                out.append((t, words[i + 1].text if j > i + 1 else '', text[words[j].end:words[k].at], words[i].at, words[k].end, list(stack))); i = k
        i += 1
    return out


def apply(text, edits):
    """edits: [(first, last, new text, why)]"""
    edits = sorted(edits, key=lambda e: e[0])
    if any(a[1] > b[0] for a, b in zip(edits, edits[1:])): return None
    for a, b, new, _ in reversed(edits): text = text[:a] + new + text[b:]
    return re.sub(r'\n{3,}', '\n\n', text).strip()


def has(body, word): return bool(re.search(rf'\b{word}\b', body))
def number(body, word): m = re.search(rf'\b{word}\s+(\d+)\b', body); return int(m[1]) if m else None
def setup(text): m = re.search(r'^[ \t]*<PLAYER_SETUP>[^\n]*', text, re.M); return m and m.end()


# ---------------------------------------------------------------- the five ways
def nomad(text, rng, cond=False):
    bs = blocks(text); at = setup(text); bare = re.sub(r'/\*.*?\*/', ' ', text, flags=re.S)
    if at is None or 'nomad_resources' in bare or re.search(r'EMPIRE_WARS|GUARD|AI_PLAYERS', bare): return
    tc = [b for b in bs if b[1] == 'TOWN_CENTER' and has(b[2], E)]; men = [b for b in bs if b[1] == 'VILLAGER' and has(b[2], E)]; main = [b for b in men if not any(a[0] == 'REGICIDE' for a in b[5])]
    if not tc or len(main) != 1 or any(a == ('REGICIDE', 'else') for b in men for a in b[5]) or any(has(b[2], 'actor_area') or has(b[2], 'second_object') for b in tc + main): return
    treaty = rng.random() < .5; lines = ['nomad_resources'] + ['force_nomad_treaty'] * treaty; edits = []; info = re.search(r'^[ \t]*ai_info_map_type\s+(\w+)\s+(\d)\s+(\d)\s+(\d)', text, re.M)
    if not info: lines.append('ai_info_map_type NOMAD 1 0 0')
    elif info[1] == 'CUSTOM' or info[2] != '1': edits.append((info.start(1), info.end(2), f'{"NOMAD" if info[1] == "CUSTOM" else info[1]} 1', 'The first number tells the computer players that this is a Nomad map. It must be 1.' + (' And `CUSTOM` was taken out of the game in September 2026, so the line names a type that exists.' if info[1] == 'CUSTOM' else '')))
    edits.append((at, at, '\n' + '\n'.join(lines), '`nomad_resources` gives each player the price of a Town Center.' + (' `force_nomad_treaty` forbids fighting until all have built one, five minutes at most.' if treaty else '') + (' `ai_info_map_type NOMAD 1 0 0` tells the computer players that it is a Nomad map.' if not info else '')))
    for b in tc: edits.append((b[3], b[4], '', 'No Town Center: each player builds his own.'))
    edits.append((main[0][3], main[0][4], f'create_object VILLAGER {{\n  {E}\n  min_distance_to_players 4\n  max_distance_to_players 30\n  temp_min_distance_group_placement 12\n  avoid_forest_zone 2\n}}', 'The villagers start scattered, 12 tiles or more from each other. No number is written, so each civilization gets its own.'))
    for b in bs:
        if b in tc or b is main[0] or b[0] != 'create_object': continue
        if b[1] == 'SCOUT' and has(b[2], E): edits.append((b[3], b[4], '', 'No scout: it would kill lonely villagers in the first minute.'))
        elif b[1] in PREY: edits.append((b[3], b[4], '', f'No {called(b[1])} either, for the same reason.' if any(x[1] == 'SCOUT' for x in bs) else f'No {called(b[1])}: they would eat lonely villagers.'))
        elif b in men or b[1] == 'CASTLE' and has(b[2], E): edits.append((b[3], b[4], '', 'In Regicide, a Nomad map may give the king without a castle' + (', and then the extra villagers would have no houses.' if b in men else '. Each player builds his own.')))
    return edits, ['How far the villagers scatter is my choice: change the 30 and the 12 as you like.', 'The mines and the food stay where they were, so a player who builds near his first villagers finds them.']


def king(text, rng, cond=False):
    bs = blocks(text); bare = re.sub(r'/\*.*?\*/', ' ', text, flags=re.S); mine = [b for b in bs if b[1] in ('TOWN_CENTER', 'VILLAGER', 'SCOUT') and has(b[2], E) and not b[5]]
    if 'KING' in bare or 'REGICIDE' in bare or not mine or 'nomad_resources' in bare: return
    at = mine[-1][4]; last = mine[-1][1]; d = rng.choice([8, 10, 12])
    new = f'\n\nif REGICIDE\ncreate_object VILLAGER {{\n  number_of_objects 7\n  {E}\n  min_distance_to_players 6\n  max_distance_to_players 6\n}}\n\ncreate_object KING {{\n  {E}\n  min_distance_to_players 6\n  max_distance_to_players 6\n}}\n\ncreate_object CASTLE {{\n  {E}\n  min_distance_to_players {d}\n  max_distance_to_players {d + 2}\n}}\nendif'
    return [(at, at, new, f'After the block of `{last}`. It counts only when Regicide is chosen; every other game stays as it was.')], REGAL
REGAL = ['**The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.', 'Seven more villagers and a castle are the custom, and the castle houses them.']


def crowned(text):
    """A map that has its king: (the map without him, the author's own block, what stands before it)"""
    words, *_ = D.lex(text); slips = set(); nodes = S.tree(words, slips); hits = [n for n in nodes if isinstance(n, tuple) and n[0] == 'if' and any(a == 'REGICIDE' for a, _ in n[1])]
    if slips or len(hits) != 1 or len(hits[0][1]) != 1 or 'KING' not in [words[i].text for i in S.everything(hits[0][1][0][1])]: return
    a, b = words[hits[0][2]].at, words[hits[0][3]].end; rest = text[:a].rstrip() + '\n\n' + text[b:].lstrip('\n')
    if re.search(r'\bKING\b|\bREGICIDE\b', re.sub(r'/\*.*?\*/', ' ', rest, flags=re.S)): return
    before = [x for x in blocks(text) if x[4] <= a]; return rest.strip(), text[a:b], before[-1][1] if before else '', a


def death(text, rng, cond=False):
    bare = re.sub(r'/\*.*?\*/', ' ', text, flags=re.S)
    if 'DEATH_MATCH' in bare: return
    bs = blocks(text); runs = []
    for i, b in enumerate(bs):
        if b[0] != 'create_object' or b[5] or not (IDLE.fullmatch(b[1]) or b[1] in PREY): continue
        gap = text[runs[-1][-1][4]:b[3]] if runs else 'x'
        if runs and not re.sub(r'/\*.*?\*/', '', gap, flags=re.S).strip(): runs[-1].append(b)
        else: runs.append([b])
    if not runs: return
    edits = []
    for r in runs:
        names = both(called(b[1]) for b in r); edits.append((r[0][3], r[0][3], 'if DEATH_MATCH\nelse\n', f'Around the {names}: this goes before the first of them.')); edits.append((r[-1][4], r[-1][4], '\nendif', 'And this after the last.'))
    return edits, ['In Death Match everyone starts with 20,000 food and wood. Nobody has time for berries and sheep, and they stand in the way.', 'The empty first half is right: when Death Match is chosen, nothing is placed. In every other game the `else` counts, and all stays as it was.']


def duel(text, rng, cond=False):
    bs = blocks(text); lands = [b for b in bs if b[0] == 'create_player_lands']
    if len(lands) != 1 or lands[0][5] or has(text, 'direct_placement') or len(re.findall('circle_radius', text)) > 1: return
    edits = []; b = lands[0]; m = re.search(r'circle_radius\s+(\d+)(?:[ \t]+(\d+))?', text); wrap = (lambda s, t=None: f'if 2_PLAYER_GAME\n    {s}\n  ' + (f'else\n    {t}\n  ' if t else '') + 'endif') if cond else (lambda s, t=None: s)
    if m and m[2] in (None, '0'): edits.append(None)
    elif m: edits.append((m.start(), m.end(), wrap(f'circle_radius {m[1]} 0', m[0]), f'Your players stood on a circle with a play of {m[2]}. With 0, both are equally far from the middle.'))
    else: i = text.index('{', b[3]) + 1; r = rng.choice([32, 34, 36]); edits.append((i, i, f'\n  {wrap(f"circle_radius {r} 0")}', f'Both players at {r} percent of the map from the middle, with no play. So neither of them begins nearer to it.'))
    close = []
    for x in bs:
        lo, hi = number(x[2], 'min_distance_to_players'), number(x[2], 'max_distance_to_players')
        if x[1] in ('GOLD', 'STONE', 'FORAGE', 'DEER', 'BOAR') and has(x[2], E) and lo and hi and hi - lo > 8 and len(re.findall('max_distance_to_players', x[2])) == 1 and 'if' not in x[2].split():
            k = re.search(r'max_distance_to_players\s+\d+', x[2]); a = x[4] - 1 - len(x[2]) + k.start()
            if text[a:a + len(k[0])] != k[0]: return
            close.append((a, a + len(k[0]), wrap(f'max_distance_to_players {lo + 6}', k[0]), f'The {called(x[1])} could lie {lo} to {hi} tiles away, so one player could be {hi - lo} tiles worse off. Now it is {lo} to {lo + 6}.'))
    edits = [e for e in edits if e] + close
    if not edits: return
    return edits, (['For three players and more, everything is as before.'] if cond else []) + ['The 6 tiles of play are my choice. Less is fairer, but if woods or water fill that ring, a mine may find no place.' if close else 'The mines at home were close enough already, so I left them.', 'Make ten maps and compare the two sides. That tells you more than any rule.']


def team(text, rng, cond=False):
    bare = re.sub(r'/\*.*?\*/', ' ', text, flags=re.S); at = setup(text)
    if at is None or 'grouped_by_team' in bare or 'direct_placement' in bare or 'nomad_resources' in bare: return
    m = list(re.finditer(r'^[ \t]*(random_placement)\b', text, re.M)); edits = []
    if len(m) > 1 or 'random_placement' in bare and not m: return
    base = [number(b[2], 'base_size') for b in blocks(text) if b[0] == 'create_player_lands']; near = f' They stand about {2 * base[0]} tiles apart, twice your `base_size` of {base[0]}.' if len(base) == 1 and base[0] else ''
    edits.append((m[0].start(1), m[0].end(1), 'grouped_by_team', 'Allies now stand side by side.' + near) if m else (at, at, '\ngrouped_by_team', 'Allies now stand side by side.' + near))
    scaled = []
    for b in blocks(text):
        if b[0] != 'create_object' or b[1] not in ('GOLD', 'STONE', 'RELIC') or has(b[2], E) or has(b[2], 'place_on_specific_land_id') or b[5] or 'if' in b[2].split() or 'start_random' in b[2]: continue
        if re.search('set_scaling_to', b[2]): scaled.append(called(b[1])); continue
        key = 'number_of_objects' if b[1] == 'RELIC' else 'number_of_groups'; n = number(b[2], key)
        if not n or len(re.findall(key, b[2])) != 1 or n > 12: continue
        k = re.search(rf'{key}\s+\d+', b[2]); a = b[4] - 1 - len(b[2]) + k.start()
        if text[a:a + len(k[0])] != k[0]: return
        new = n + 3 if b[1] == 'RELIC' else 2 * n; edits.append((a, a + len(k[0]), f'if 8_PLAYER_GAME\n    {key} {new}\n  else\n    {key} {n}\n  endif' if cond else f'{key} {new}', f'{new} {"relics" if b[1] == "RELIC" else called(b[1]) + " mines in the field"} for eight players, where there were {n}.'))
    return edits, ([f'The {both(scaled)} in the field already grow with the map or the players, so I left them.'] if scaled else []) + (['How much more for eight is my choice, not a rule.'] if len(edits) > 1 else []) + ['`grouped_by_team` works only when "Team Together" is ticked in the lobby. It is ticked unless someone takes it out.']


WAYS = {'nomad': nomad, 'king': king, 'death': death, 'duel': duel, 'team': team}
ASK = {'nomad': ['Make a Nomad version of this map.', 'I want to play this as Nomad. What has to change?', 'Turn this map into a Nomad start, with no Town Center.'], 'king': ['Make this map fit for Regicide.', 'We want to play Regicide on this map. Change what is needed.', 'This map has no king. Add what Regicide needs.'], 'death': ['Make this map fit for Death Match.', 'We play Death Match, and the sheep and berries are only in the way. Change that, but only for Death Match.'], 'duel': ['Make a 1v1 version of this map, as fair as you can.', 'Two of us want to duel on this map. Make it fairer.'], 'team': ['Make a 4v4 version of this map, with the allies together.', 'We are eight, in two teams. Change this map for us.'], 'back': ['This is a Nomad map. Give me a version with the usual start: Town Center, villagers, scout.', 'Turn this Nomad map back into an ordinary one.']}
TITLE = {'nomad': 'Nomad', 'king': 'Regicide', 'death': 'Death Match', 'duel': 'duel', 'team': 'four against four', 'back': 'the usual start'}


def fulfilled(kind, text):
    """Does the map have what this game needs?"""
    bs = blocks(text); own = lambda n: [b for b in bs if b[1] == n and has(b[2], E)]; bare = re.sub(r'/\*.*?\*/', ' ', text, flags=re.S)
    if kind == 'nomad': info = re.search(r'ai_info_map_type\s+\w+\s+(\d)', bare); return 'nomad_resources' in bare and not own('TOWN_CENTER') and not own('SCOUT') and not any(b[1] in PREY for b in bs) and bool(own('VILLAGER')) and (not info or info[1] == '1')
    if kind == 'king': return bool(own('KING'))
    if kind == 'death': return 'DEATH_MATCH' in bare and not any((IDLE.fullmatch(b[1]) or b[1] in PREY) and not any(a[0] == 'DEATH_MATCH' and a[1] != 'if' for a in b[5]) for b in bs if b[0] == 'create_object')
    if kind == 'duel': return bool(re.search(r'circle_radius\s+\d+(\s+0\b|\s*\n|\s+[a-z}])', bare))
    if kind == 'team': return 'grouped_by_team' in bare
    return 'nomad_resources' not in bare and bool(own('TOWN_CENTER')) and bool(own('SCOUT'))


def worse(new, old): return collections.Counter(k for _, k in W.found(new)) - collections.Counter(k for _, k in W.found(old))
def untangle(text):
    """Takes out words that stand in no block but end with a `}` (the common part of GigaRandom has one such heap). They belong to nothing, so the game cannot use them."""
    for _ in range(4):
        words, *_ = D.lex(text); deep, bad = 0, None
        for i, w in enumerate(words):
            if w.text == '{': deep += 1
            elif w.text == '}':
                if not deep: bad = i; break
                deep -= 1
        if bad is None: return text
        a = bad
        while a and (words[a - 1].text in W.COMMANDS and not words[a - 1].text.startswith(('create_', 'base_')) or re.fullmatch(r'-?\d+', words[a - 1].text)): a -= 1
        if bad - a > 24 or words[a - 1].text not in ('endif', '}', 'end_random'): return text
        text = text[:words[a].at].rstrip() + '\n' + text[words[bad].end:]
    return text


LINK = re.compile(r'https?:|www\.|discord|[\w.]+@[\w-]+\.[a-z]{2,}', re.I)
def host(task):
    """(name, text): a whole sound map, its stuck remarks loosened, one dead heap and remarks with addresses taken out; or None"""
    name, raw = task; t = W.tidy(raw)
    t = re.sub(r'/\*(?:(?!/\*|\*/).)*\*/[ \t]*\n?', lambda m: '' if LINK.search(m[0]) else m[0], t, flags=re.S)
    t = re.sub(r'(?<=\S)/\*|/\*(?=[^\s*])', lambda m: (' ' if m.start() and not t[m.start() - 1].isspace() else '') + '/*' + ' ', t); t = re.sub(r'(?<=[^\s*/])\*/', ' */', t); t = re.sub(r'\*/(?=[^\s*/])', '*/ ', t)
    if len(t) < 60000: t = untangle(t)
    bare = re.sub(r'/\*.*?\*/', ' ', t, flags=re.S)
    if not 700 < len(t) < 24000 or LINK.search(t) or '\ufffd' in t or '```' in t or not all(x in bare for x in ('create_player_lands', 'TOWN_CENTER', '<PLAYER_SETUP>', '<OBJECTS_GENERATION>')) or '#include ' in bare: return
    if {k for _, k in W.found(t)} - {D.LOOK, D.PASSED, 'lots'}: return
    return name, re.sub(r'\n{3,}', '\n\n', '\n'.join(l.rstrip() for l in t.split('\n'))).strip()


def fence(t): return W.fence(t.strip('\n'))
def where(text, a):
    inside = [b for b in blocks(text) if b[3] < a < b[4]]
    if inside: return f'inside `{inside[0][0]}`, right after its `{{`'
    before = [b for b in blocks(text) if b[4] <= a]; head = re.findall(r'<\w+>', text[:a]); return f'after the block of `{before[-1][1]}`' if before and before[-1][1] and (not head or text.rfind(head[-1], 0, a) < before[-1][3]) else f'under `{head[-1]}`' if head else 'at the top'
def told(text, edits):
    """The edits, one by one, for a reader who changes his file by hand"""
    out = []
    for a, b, new, why in sorted(edits, key=lambda e: e[0]):
        line = text.count('\n', 0, a) + 1; old = text[a:b]
        if a == b: nextline = text[b:].lstrip().split('\n')[0].strip(); part = f'{why}\n\nLine {line}, ' + (f'before `{nextline}`' if new.startswith('if DEATH') else where(text, a)) + f', add:\n\n{fence(new)}'
        elif not new: part = f'{why}\n\nTake out, from line {line}:\n\n{fence(old)}'
        elif '\n' not in old: whole = text[text.rfind('\n', 0, a) + 1:(text + '\n').index('\n', b)].strip(); part = f'{why}\n\nLine {line}, `{whole}`, becomes:\n\n{fence(whole.replace(old, new, 1))}'
        else: part = f'{why}\n\nFrom line {line}, this goes out:\n\n{fence(old)}\n\nand this comes in:\n\n{fence(new)}'
        out.append(part)
    return 'The line numbers are those of your file as it is now, so begin at the bottom and go up.\n\n' + '\n\n'.join(f'**{i}.** {p}' for i, p in enumerate(out, 1)) if len(out) > 1 else out[0]


def make(kind, name, t, seed, cond=False, full=None):
    """(question, answer, form, new map) or None"""
    rng = random.Random(f'{seed}{kind}{name}'); full = len(t) < 7000 and rng.random() < .55 if full is None else full; note = 'I have read it, not played it.'
    if kind == 'king' and (c := crowned(t)):
        old, code, before, _ = c; new = t; why = f'It belongs {"after the block of `" + before + "`" if before else "at the end of the objects"}, and counts only when Regicide is chosen.'; extra = ['**The king is the one thing you must not forget:** in Regicide a player without a king has lost at once.'] + (['The castle houses the extra villagers.'] if 'CASTLE' in code else []); short = f'{why}\n\n{fence(code)}'; points = [why]
    elif kind == 'back':
        got = nomad(t, rng)
        if not got: return
        old = apply(t, got[0]); new = t; points = ['The Town Center is back, on the spot where the player begins.', 'The villagers stand near it again, and the scout is there.', '`nomad_resources` is gone: nobody has to pay for a Town Center any more.'] + (['So is `force_nomad_treaty`.'] if 'force_nomad_treaty' in (old or '') else []); extra = []; full = True; short = ''
        if not old or not fulfilled('nomad', old) or not fulfilled('back', new): return
    else:
        got = WAYS[kind](t, rng, cond)
        if not got: return
        edits, extra = got; old = t; new = apply(t, edits); points = list(dict.fromkeys(e[3] for e in edits if not e[3].startswith('And this'))); points = [p.replace(': this goes before the first of them.', ': `if DEATH_MATCH`, `else`, and `endif` after the last.') for p in points]; short = told(t, edits)
        if not new: return
    if worse(new, old) or not fulfilled(kind, new) or kind in ('nomad', 'back', 'king', 'team') and fulfilled(kind, old): return
    ask = rng.choice(ASK[kind]) + (' It must stay as it is for other numbers of players.' if cond else '') + (rng.choice([' Give me the whole file.', ' The whole script, please.']) if full else rng.choice([' Only what changes.', ' Tell me what to change, I do it by hand.', ' Show me the changes one by one.']))
    bullets = lambda xs: '\n'.join('- ' + x for x in xs)
    a = f'{bullets(points)}\n\nThe whole map, for {TITLE[kind]}:\n\n{fence(new)}\n\n{bullets(extra)}\n\nThe rest I left as it was. {note}'.replace('\n\n\n\n', '\n\n') if full else f'{short}\n\n{bullets(extra)}\n\n{note}'.replace('\n\n\n\n', '\n\n')
    return f'{ask}\n\n{fence(old)}', a, 'whole' if full else 'changes', new, old


WHY = [
 ('What does a Nomad map need, besides taking the Town Center away?', 'Five things:\n\n1. `nomad_resources` in `<PLAYER_SETUP>`. It gives each player the price of a Town Center. Without it, they must first cut the wood for it.\n2. `ai_info_map_type NOMAD 1 0 0`. The first 1 tells the computer players that it is a Nomad map.\n3. **No scout and no wolves.** They would kill lonely villagers in the first minutes.\n4. Villagers scattered, not in a heap. Leave `number_of_objects` out, so that each civilization gets its right number.\n5. If you like, `force_nomad_treaty`: no fighting until all have a Town Center, five minutes at most. Tournaments often leave it out, because its borders betray where the others build.'),
 ('I started my map in Regicide and lost at once. Why?', 'Your map gives no king. In Regicide a player without a king has lost, at the first moment of the game. Every map should have this, even if you never play Regicide yourself:\n\n```rms\nif REGICIDE\ncreate_object KING {\n  set_place_for_every_player\n  min_distance_to_players 6\n  max_distance_to_players 6\n}\nendif\n```\n\nSeven more villagers and a castle are the custom too, but only the king is needed.'),
 ('Is Nomad a game mode? Can I write `if NOMAD`?', 'No. Nomad is not a mode that is chosen in the lobby, it is a kind of map: one where nobody starts with a Town Center. So there is nothing to ask for with `if`. Make a Nomad version as a file of its own.'),
 ('How do I write `if KING_OF_THE_HILL` correctly?', 'Write `if KING_OT_HILL`. It looks like a slip of the pen, but that is the name of the mode. `KING_OF_THE_HILL` is the name of a kind of map and is always true, so your block would count in every game. You need not place the monument yourself: in that mode it appears in the middle by itself.'),
 ('What should be different on my map in Death Match?', 'Take away what nobody has time for: berries, sheep, deer, boar, wolves, loose trees and shore fish. Everyone starts with 20,000 food and wood, 10,000 gold and 5,000 stone. Put those blocks between `if DEATH_MATCH`, `else` and `endif`, with nothing in the first half. Other games keep them all.'),
 ('Do I have to do anything for Empire Wars?', 'Yes, or it plays like an ordinary game: the mode places almost nothing by itself. The usual start is a Town Center, a scout, 28 villagers already at work, two farms, a mill at the berries, a mining camp at the gold, three lumber camps, a blacksmith, a barracks and six houses, all inside `if EMPIRE_WARS`. That is a large piece of work. Ask me for it one camp at a time.'),
 ('Which is better for a team map, `random_placement` or `grouped_by_team`?', 'For allies side by side, `grouped_by_team`. They then stand about twice the `base_size` from each other. It needs "Team Together" ticked in the lobby, which is the usual setting. The two exclude each other, so write only one. With neither, the game takes `random_placement`.'),
 ('I wrote `if 2_PLAYER_GAME` for my duel. Does it also work with `if 2_TEAM_GAME`?', 'They ask two different things. `2_PLAYER_GAME` is true when two players are in the game. `2_TEAM_GAME` is true when there are two teams, and a team counts only if it has at least two players. So a duel is `2_PLAYER_GAME` and `0_TEAM_GAME`. Four against four is `8_PLAYER_GAME` and `2_TEAM_GAME`.'),
 ('My gold in the field should grow with the players. How?', 'Put `set_scaling_to_player_number` into the block. It multiplies `number_of_groups`: two for two players, eight for eight. So write the number for **one** player. If the block has no groups, it multiplies `number_of_objects`. It excludes `set_scaling_to_map_size`, so use one of them.'),
 ('In what order do I make several versions of one map?', 'Keep one file as the mother of all, and change her first.\n\n1. **Modes of the lobby** (Regicide, Death Match, Empire Wars) go into the same file, with `if`.\n2. **Numbers of players** too: `if 2_PLAYER_GAME`, `if 8_PLAYER_GAME`.\n3. **Nomad** is a file of its own, because nothing in the lobby tells the map of it.\n\nWhen you mend something, mend it in the mother, and make the Nomad file again from her. Otherwise you have two maps that grow apart.'),
]
WANTED = {'nomad': 90, 'king': 80, 'death': 75, 'duel': 75, 'team': 75, 'back': 30}


def tries(task):
    name, t = task; out = []
    for kind in WANTED:
        for cond in ([False, True] if kind in ('duel', 'team') else [False]):
            r = make(kind, name, t, 1, cond)
            if r: out.append((kind, name, cond, r))
    return out


def build():
    teach, fresh, _ = W.sets(); family = S.halls()[3]; rng = random.Random(41)
    with ProcessPoolExecutor(4) as pool: hosts = [h for h in pool.map(host, teach, chunksize=16) if h]; got = [x for xs in pool.map(tries, hosts, chunksize=4) for x in xs]; exam = [h for h in pool.map(host, fresh) if h]
    rng.shuffle(got); used = collections.Counter(); texts = collections.Counter(); out = []; seen = set()
    secret = W.exam_shapes()
    pool_ = collections.defaultdict(list)
    for g in got: pool_[g[0]].append(g)
    while any(used[k] < WANTED[k] and pool_[k] for k in WANTED):          # by turns; the family least used first, and of those the shorter map
        for kind in WANTED:
            if used[kind] >= WANTED[kind] or not pool_[kind]: continue
            g = min(pool_[kind], key=lambda g: (texts[kind, family[g[1]]], texts[family[g[1]]], len(g[3][4]) // 3000)); pool_[kind].remove(g); _, name, cond, (q, a, form, new, old) = g
            if q in seen or len(old) > 24000 or texts[kind, family[name]] >= 7 or S.shapes(q) & secret: continue
            seen.add(q); used[kind] += 1; texts[kind, family[name]] += 1; texts[family[name]] += 1; out.append((q, a, form, kind + (' also for others' if cond else ''), name))
    out += [(q, a, 'why', 'rules', '') for q, a in WHY]; return out, exam, used, len(hosts)


def paper(exam):
    """12 tasks on maps that no lesson uses"""
    teach, old, fresh, _ = S.halls(); held = collections.Counter(b for _, t in teach + old + fresh for b in S.shapes(t)); shown = S.taught('training'); share = lambda t: len(S.shapes(t) & shown) / len(S.shapes(t))
    exam = [h for h in exam if not [b for b in S.shapes(h[1]) & shown if held[b] <= 2]]          # nothing of the map's own was ever shown; the common furniture of GigaRandom was
    out = []; rng = random.Random(12); exam = sorted(exam, key=lambda h: share(h[1]))[:14]; kinds = ['nomad', 'king', 'death', 'duel', 'team']
    for i in range(60):
        if len(out) == 12 or not exam: break
        kind = kinds[len(out) % 5] if i < 40 else rng.choice(kinds); name, t = exam[i % len(exam)]
        if (kind, name) in {(x['kind'], x['map']) for x in out}: continue
        r = make(kind, name, t, 2, full=True)
        if r: out.append({'id': f'V{len(out) + 1}', 'question': r[0], 'kind': kind, 'map': name, 'model_answer': r[1]})
    return out


def mark(answers, rows=None):
    """Three marks each: it is what that game needs; nine tenths of the other blocks are still there; nothing in it is newly broken"""
    out = {}; code = lambda t: max(re.findall(r'```\w*\n(.*?)```', t, re.S), key=len, default='')
    for r in rows or [json.loads(l) for l in (ROOT / 'exam/variants.jsonl').read_text(encoding='utf-8').splitlines()]:
        old, new = code(r['question']), code(answers.get(r['id'], '')); good = bool(new) and fulfilled(r['kind'], new); want = collections.Counter((b[0], b[1]) for b in blocks(code(r['model_answer']))); mine = collections.Counter((b[0], b[1]) for b in blocks(new)); kept = good and sum((want & mine).values()) * 10 >= 9 * sum(want.values())
        out[r['id']] = [good, kept, kept and not worse(new, old)]
    return out


if __name__ == '__main__':
    if sys.argv[1:2] == ['mark']:
        got = mark({r['id']: r['answer'] for r in map(json.loads, filter(str.strip, Path(sys.argv[2]).read_text(encoding='utf-8').splitlines()))})
        for i, v in got.items(): print(i, *('+' if x else '-' for x in v))
        print(f'{sum(map(sum, got.values()))} of {3 * len(got)}'); sys.exit()
    out, exam, used, n = build(); random.Random(4).shuffle(out)
    (ROOT / 'training/variants_v1.jsonl').write_text(''.join(json.dumps({'contents': [{'role': 'user', 'parts': [{'text': o[0]}]}, {'role': 'model', 'parts': [{'text': o[1]}]}]}, ensure_ascii=False) + '\n' for o in out), encoding='utf-8')
    with (ROOT / 'training/variants_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'form', 'kind', 'map']); w.writerows([i, *o[2:]] for i, o in enumerate(out, 1))
    tasks = paper(exam); (ROOT / 'exam/variants.jsonl').write_text(''.join(json.dumps(t, ensure_ascii=False) + '\n' for t in tasks), encoding='utf-8')
    print(n, 'hosts;', len(exam), 'exam hosts;', len(out), 'lessons', dict(used), collections.Counter(o[2] for o in out)); print(len({o[4] for o in out}), 'maps;', sum(len(o[0]) + len(o[1]) for o in out) // len(out), 'characters each;', len(tasks), 'tasks', [(t['kind']) for t in tasks])
