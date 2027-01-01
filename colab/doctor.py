"""The Map Doctor: reads any random map script, says what is broken, and mends what can be mended safely. No model is needed.

    python3 colab/doctor.py map.rms [MEDIUM_MAP] [4] [improve]      # also writes map_mended.rms, map_sketch.png and map_report.md

With `improve` or `keep` at the end, an old map is made fit for the Definitive Edition (converter.py).

Three things are kept apart, for 618 of 667 real maps hold something that a strict checker dislikes, and most of them play well:
  broken       the map, or a part of it, is not built as it was meant
  passed over  the game skips that word; the line does nothing
  unknown      a name that stands in none of our tables; a mod or a file that the map includes may know it
Rules come from Zetnus's guide (see books/) and knowledge/rms/de_commands.csv. It reads; only the game can prove."""
import bisect, collections, difflib, functools, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [p for p in (str(ROOT / 'colab'), str(ROOT / 'scripts')) if p not in sys.path]
import library
check_rms = library.check_rms
Word = collections.namedtuple('Word', 'text line at end')
Find = collections.namedtuple('Find', 'kind line what edits guess')       # kind: broken, passed over, unknown, look; edits: [(start, end, new text)]
BROKEN, PASSED, UNKNOWN, LOOK = 'broken', 'passed over', 'unknown', 'look'
EACH, GAIA = 'set_place_for_every_player', 'set_gaia_object_only'
NOBODYS = re.compile(r'GOLD|STONE|FORAGE|FRUIT_BUSH|DEER|BOAR|RELIC')
find = lambda kind, line, what, edits=(), guess=False: Find(kind, line, what, tuple(edits), guess)


@functools.lru_cache(None)
def tables():
    commands = check_rms.load_commands(); names = check_rms.load_names() | {n.lower() for n in library.used_names()}
    ground = {n.upper() for r in library.rows('knowledge/rms/terrains_in_use.csv') for n in [r['name']]}
    return commands, names, ground


def lex(text):
    """([words outside remarks], [remarks: (first mark, last mark or None)], [(place, is it an opening mark)] of marks that stick to a word)
    The game splits at spaces. A remark begins with a free `/*` and ends with a free `*/`, and one may stand inside another."""
    words, notes, stuck, depth, first, line, last = [], [], [], 0, None, 1, 0
    for m in re.finditer(r'\S+', text):
        line += text.count('\n', last, m.start()); last = m.start(); w = m[0]
        if w == '/*':
            if not depth: first = m.start()
            depth += 1
        elif w == '*/' and depth:
            depth -= 1
            if not depth: notes.append((first, m.end()))
        elif depth:
            if w.endswith('*/'): stuck.append((m.end() - 2, False, line))
        else:
            if w.startswith('/*'): stuck.append((m.start() + 2, True, line))
            if w.endswith('*/') and len(w) > 2: stuck.append((m.end() - 2, False, line))
            words.append(Word(w, line, m.start(), m.end()))
    if depth: notes.append((first, None))
    return words, notes, stuck


def start_of_line(text, at): return text.rfind('\n', 0, at) + 1
def end_of_line(text, at): n = text.find('\n', at); return len(text) if n < 0 else n
def alone(text, a, b): return not text[start_of_line(text, a):a].strip() and not text[b:end_of_line(text, b)].strip()
def without(text, a, b):
    """The edit that takes this out, with its line if nothing else stands there."""
    return (start_of_line(text, a), min(len(text), end_of_line(text, b) + 1), '') if alone(text, a, b) else (a, b, '')


# ---------------------------------------------------------------- 1. remarks, braces, conditions: what holds the script together
def frame(text):
    """The first thing that is wrong in the build of the script. Mend it and look again, for one lost mark makes many others look wrong."""
    commands, _, _ = tables(); words, notes, stuck = lex(text)
    if stuck:
        lines = [l for *_, l in stuck]
        return [find(BROKEN, lines[0], f"The mark of a remark sticks to a word{f' in {len(stuck)} places' if len(stuck) > 1 else ''}. `/*` and `*/` need a space on both sides, or the game does not see them.", [(at, at, ' ') for at, _, _ in stuck])]
    if notes and notes[-1][1] is None:
        a = notes[-1][0]; line = text.count('\n', 0, a) + 1; b = end_of_line(text, a)
        while b < len(text):          # it may run over several lines of prose
            nxt = text[b + 1:end_of_line(text, b + 1)].split()
            if not nxt or nxt[0] in '{}' or nxt[0][0] in '<#' or nxt[0].lower() in commands or nxt[0].lower() in check_rms.GLOBAL or nxt[0] == '/*': break
            b = end_of_line(text, b + 1)
        return [find(BROKEN, line, f'The remark that begins here is never closed, so the game reads nothing after it. I closed it at the end of {"its line" if text.count(chr(10), a, b) == 0 else "its text"}.', [(b, b, ' */')])]
    out, stack, block, i, before, section = [], [], None, 0, None, ''
    def last_inside(i):
        """Where the lost `}` belongs: behind the last word of the block, and before conditions that only open what comes next."""
        j = i - 1
        while j > block[1]:
            if words[j].text in ('if', 'start_random', 'else', 'endif', 'end_random'): j -= 1; continue
            if words[j - 1].text in ('if', 'elseif', 'percent_chance'): j -= 2; continue
            break
        depth = 0
        for k in range(block[1] + 1, j + 1):          # a condition that closes more than the block opened ends the block
            t = words[k].text; depth += (t in ('if', 'start_random')) - (t in ('endif', 'end_random'))
            if depth < 0: return words[k - 1].end
        while depth > 0 and j + 1 < i:          # a condition inside the block takes its own end with it
            j += 1; depth -= words[j].text in ('endif', 'end_random')
        return words[j].end
    while i < len(words):
        w, line, a, b = words[i]; i += 1; key = w.lower()
        new = re.fullmatch(r'<[A-Z_]+>', w) or key.startswith('create_') and key in commands
        if block and new:
            at = last_inside(i - 1); head = block[0]
            return [find(BROKEN, head.line, f'The block of `{head.text}`, which opens here, is never closed: its `}}` is missing before line {line}.', [(at, at, '\n}')])]
        if new and not w.startswith('<'): before = (words[i - 1], i - 1)
        if re.fullmatch(r'<[A-Z_]+>', w): section = w
        if w == '{':
            if block: out.append(find(BROKEN, line, 'A `{` stands inside a block that is already open. Is there one too many, or is a `}` missing before it?')); continue
            block = (before[0] if before else words[i - 1], i - 1)
        elif w == '}':
            if not block:
                out.append(find(BROKEN, line, 'This `}` closes nothing: there is one too many.', [without(text, a, b)])); return out
            block = before = None
        elif key == 'start' and i < len(words) and words[i].text == 'random':
            return [find(BROKEN, line, '`start random` is one word: `start_random`. As it stands, the lots after it are not drawn.', [(a, words[i].end, 'start_random')])]
        elif key in ('if', 'start_random'): stack.append((key, i - 1, section)); i += key == 'if'
        elif key in ('elseif', 'else', 'endif', 'percent_chance', 'end_random'):
            want = 'if' if key in ('elseif', 'else', 'endif') else 'start_random'
            if stack and stack[-1][0] != want and want in [s[0] for s in stack]:          # the one within was not closed
                lost = stack[-1]; end = {'if': 'endif', 'start_random': 'end_random'}[lost[0]]; at = words[i - 2].end
                return [find(BROKEN, words[lost[1]].line, f'The `{lost[0]}` that begins here is not closed before the `{w}` on line {line}: `{end}` is missing.', [(at, at, '\n' + end)])]
            if not stack or stack[-1][0] != want: out.append(find(BROKEN, line, f'`{w}` stands here without a `{want}` before it. Either the `{want}` is lost, or this line is one too many. Only you know which.'))
            elif key in ('endif', 'end_random'): stack.pop()
            i += check_rms.GLOBAL[key]
        elif key in check_rms.GLOBAL: i += check_rms.GLOBAL[key]
    if block: at = words[-1].end; return [find(BROKEN, block[0].line, f'The last block, `{block[0].text}`, is never closed: its `}}` is missing.', [(at, at, '\n}')])]
    if stack:
        kind, n, _ = stack[-1]; end = {'if': 'endif', 'start_random': 'end_random'}[kind]; at, opened = None, False
        for j in range(n + 1, len(words)):
            if words[j].text == '{': opened = True
            if words[j].text == '}' and opened or words[j].text.startswith('<') and j > n + 2: at = words[j].end if words[j].text == '}' else words[j - 1].end; break
        at = at or words[-1].end
        what = f"`if {words[n + 1].text}`" if kind == 'if' and n + 1 < len(words) else f'`{kind}`'
        return [find(BROKEN, words[n].line, f'{what} is opened here and never closed, so {"where it is not true the game skips everything that follows" if kind == "if" else "the lots never end"}. I wrote `{end}` after the first block that follows. If more belongs to it, move that line down.', [(at, at, '\n' + end)], True)] + out
    return out


# ---------------------------------------------------------------- 2. names of his own: #const gives a number a name, #define raises a flag
@functools.lru_cache(None)
def numbered():
    """{predefined object name: its number}, where two sources agree."""
    return {r['constant']: r['id'] for r in library.rows('knowledge/rms/object_constants.csv') if r['status'] == 'two_sources_agree' and r['id'].isdigit()}


@functools.lru_cache(None)
def extra():
    """Names from UserPatch's own list of definitions: a script may use them only after it has defined them."""
    return {r['constant'].lower() for r in library.rows('knowledge/rms/userpatch_constants.csv') if r['kind'] == 'Extra'} - {n.lower() for n in numbered()} - {n.lower() for n in library.used_names()}


def naming(text):
    """The mix-ups of #const and #define. A name asked only by `if` is a flag; a name that stands anywhere else must have a number."""
    words, _, _ = lex(text); out = []; n = len(words); word = lambda i: words[i].text if i < n else ''; is_name = lambda w: bool(re.fullmatch(r'[^\W\d]\w*', w)) and w.lower() not in tables()[0]
    marks = ('#const', '#define', '#undefine'); at = lambda i: word(i).lower(); flags, things = set(), set(); consts = {word(i + 1) for i in range(n) if at(i) == '#const'}
    for i in range(1, n):
        if at(i - 1) in ('if', 'elseif'): flags.add(word(i))
    for i in range(n):          # a name is used only where a command waits for its value
        if at(i) in tables()[0] and not word(i).isupper():
            for j in range(i + 1, min(n, i + 1 + max(len(r['arguments'].split()) for r in tables()[0][at(i)]))):
                if words[j].line != words[i].line or not is_name(word(j)): break
                things.add(word(j))
    for i in range(n):
        w, key = words[i], at(i); same = lambda j: j < n and words[j].line == w.line; a, b = word(i + 1), word(i + 2); number = lambda x: bool(re.fullmatch(r'-?\d+(\.\d+)?', x))
        if key in ('const', 'define', '#constant', '#def', '#defined') and same(i + 1) and is_name(a) and a.isupper() and (number(b) or key != 'const') and (i == 0 or words[i - 1].line != w.line):
            right = '#const' if key.startswith(('const', '#const')) else '#define'
            out.append(find(BROKEN, w.line, f'`{w.text}` is no word of this language. It is written `{right}`.', [(w.at, w.end, right)]))
        elif key in ('#const', '#define') and same(i + 2) and b == '=':
            out.append(find(BROKEN, w.line, f'`{key}` takes no `=`. Only spaces stand between the name and the number.', [(words[i + 1].end, words[i + 2].end, '')]))
        elif key == '#const' and number(a) and same(i + 2) and is_name(b):
            out.append(find(BROKEN, w.line, f'The name comes first and the number after it: `#const {b} {a}`.', [(words[i + 1].at, words[i + 2].end, f'{b} {a}')]))
        elif key == '#define' and is_name(a) and a in things and a not in consts:
            if same(i + 2) and number(b): out.append(find(BROKEN, w.line, f'`#define` only raises a flag for `if` to ask about, and the number after it is lost. `{a}` is used as a thing or a number, so it needs `#const {a} {b}`.', [(w.at, w.end, '#const')] if a not in flags else [(w.at, w.at, f'#const {a} {b}\n')]))
            elif (a.lower() not in tables()[1] or a.lower() in extra()) and not same(i + 2): out.append(find(BROKEN, w.line, f'`#define {a}` only raises a flag, and further on `{a}` is used as a thing. It needs its number: `#const {a}` and then the number of the object or terrain. Which one you meant, I cannot know.'))
        elif key == '#const' and is_name(a) and (i + 2 >= n or not same(i + 2) or b in marks):
            if a in flags and a not in things: out.append(find(BROKEN, w.line, f'`#const {a}` has no number, and only `if` asks about `{a}`. That is a flag: `#define {a}`.', [(w.at, w.end, '#define')]))
            elif '#include' not in text.lower() and (i + 2 >= n or b.startswith(('#', '<', 'create_')) or at(i + 2) in ('if', 'endif', 'start_random')): out.append(find(BROKEN, w.line, f'`#const {a}` has no number. A name without a number means nothing.'))
        elif key == '#const' and number(b) and numbered().get(a, b) != b and a in things:
            out.append(find(LOOK, w.line, f'The game already knows `{a}`, by our tables as number {numbered()[a]}. A name that it knows cannot be given to another number ({b}). Choose a name of your own, such as `MY_{a}`.'))
    return out


# ---------------------------------------------------------------- 3. words and names
def alike(word, among):
    """The one real name that was surely meant, or ''."""
    word = word.lower(); near = sorted(((difflib.SequenceMatcher(None, word, n).ratio(), n) for n in among if abs(len(n) - len(word)) <= 3 and n[:1] == word[:1]), reverse=True)[:2]
    if not near or near[0][0] < .86 or len(near) > 1 and near[0][0] - near[1][0] < .02: return ''
    digits = lambda s: re.sub(r'\D', '', s) + re.sub(r'.*_([a-z])$', r'\1', s) * bool(re.search(r'_[a-z]$', s))
    parts = {p for n in tables()[0] for p in n.split('_')}; good = near[0][1]; mine, his = word.split('_'), good.split('_')
    if len(mine) == len(his) and any(x != y and x in parts and y in parts and x + 's' != y and x != y + 's' for x, y in zip(mine, his)): return ''      # max is no misspelt min
    return good if digits(good) == digits(word) else ''          # YURT9 is no misspelt YURT8


def spelling(text):
    """Words that are no command, commands in the wrong place, names that we do not know."""
    commands, names, ground = tables(); words, _, _ = lex(text); out = []; includes = '#include' in text.lower()
    own = {words[i + 1].text.lower() for i, w in enumerate(words[:-1]) if w.text.lower() in ('#const', '#define', 'create_object_group')}
    section, block, head, i = '', None, None, 0; twice = collections.Counter()
    fits = lambda key: [r for r in commands.get(key, []) if (r['kind'] == 'attribute' and block in r['belongs_to'].split() if block else r['kind'] == 'command' and r['section'] == section)]
    here = lambda: {k for k in commands if fits(k)}
    near_memo = {}
    def meant(word):
        k = (word.lower(), block, section)
        if k not in near_memo: near_memo[k] = alike(word, here())
        return near_memo[k]
    while i < len(words):
        w, line, a, b = words[i]; i += 1; key = w.lower()
        if re.fullmatch(r'<[A-Z_]+>', w, re.I): section, block, head = w[1:-1].upper(), None, None; continue
        if w == '{': block = head or '?'; continue
        if w == '}': block = head = None; continue
        if key in check_rms.GLOBAL: i += check_rms.GLOBAL[key]; continue
        if key in ('set_loose', 'set_tight') and i < len(words) and words[i].text.lower() == 'grouping':
            out.append(find(BROKEN, line, f'`{w} grouping` is one word: `{key}_grouping`. As it stands, the setting is lost.', [(a, words[i].end, key + '_grouping')])); i += 1; continue
        if w.startswith('//'):
            end = end_of_line(text, a); rest = text[a + len(re.match('/+', w)[0]):end].strip()
            while i < len(words) and words[i].at < end: i += 1
            if '*/' not in rest and '/*' not in rest: out.append(find(BROKEN, line, '`//` begins no remark in a map script, so the game reads these words as commands. I wrote `/* so */`.', [(a, end, f'/* {rest} */' if rest else '')], bool(re.search(r'[{}]|create_|set_', rest))))
            continue
        if key not in commands:
            if re.fullmatch(r'[-+\d.()*/%=~|#]+', w) or len(w) < 4: continue          # a number or an ornament without a command
            good = meant(w) if '_' in w else ''
            if good: out.append(find(BROKEN, line, f'`{w}` is no command, so the game passes over it and the setting is lost. The name is `{good}`.', [(a, b, good)]))
            elif key not in names and key not in own and ('_' in w or not w.isupper()):
                twice[key] += 1
                if twice[key] == 1: out.append(find(PASSED, line, f'`{w}` is no command that I know. The game passes over such words.'))
            continue
        if w.isupper() and len(w) > 1 and (key in names or key in own): continue          # a name where a command should stand
        rows = fits(key)
        if not rows:
            other = commands[key]; homes = sorted({h for r in other if r['kind'] == 'attribute' for h in r['belongs_to'].split()}); last = i
            types = other[0]['arguments'].split()
            while last < len(words) and last - i < len(types) and re.fullmatch(r'-?\d+|[A-Z][A-Z0-9_]*', words[last].text) and words[last].line == line: last += 1
            if key.startswith('create_'): out.append(find(LOOK, line, f"`{w}` stands in `<{section or 'no section'}>`, and it belongs in `<{other[0]['section']}>`. Is a heading missing?"))
            elif block: out.append(find(PASSED, line, f"`{' '.join(x.text for x in words[i - 1:last])}` has no meaning inside `{block}`" + (f". It belongs in {' or '.join(f'`{h}`' for h in homes[:4])}." if homes else '.'), [without(text, a, words[last - 1].end)]))
            else: out.append(find(PASSED, line, f"`{w}` stands outside every block. It belongs inside {' or '.join(f'`{h}`' for h in homes[:4])}." if homes else f'`{w}` does not belong in `<{section}>`.'))
            rows = other
        if not block: head = key
        types = rows[0]['arguments'].split(); required = len(types) - int(rows[0]['optional_arguments'])
        for k, kind in enumerate(types):
            if i >= len(words): break
            t = words[i].text; low = t.lower()
            if t in '{}' or t.startswith(('<', '/')) or low in check_rms.GLOBAL or low in commands and not t.isupper():
                if k < required and low not in check_rms.GLOBAL: out.append(find(BROKEN, line, f'`{w}` needs {required} value{"s" if required > 1 else ""} and has {k}.'))
                break
            if t.startswith('('):          # a sum
                while i < len(words) and ')' not in words[i].text: i += 1
                i += 1; continue
            if re.match(r'rnd\($|rnd\([^)]*$', low):
                j = i
                while j < len(words) and j - i < 6 and ')' not in words[j].text: j += 1
                whole = ''.join(x.text for x in words[i:j + 1])
                if re.fullmatch(r'rnd\(-?[\w.]+,-?[\w.]+\)', whole, re.I): out.append(find(BROKEN, line, f'`{text[words[i].at:words[j].end]}` is cut apart by its space, for the game splits at every space. In one piece: `{whole}`.', [(words[i].at, words[j].end, whole)]))
                i = j + 1; continue
            if k >= required and '_' in t and not t.isupper() and not check_rms.is_number(t): break          # the next word is a (misspelt) command, not a value
            i += 1
            if check_rms.is_number(t) or low in own or low in names or not re.fullmatch(r'[A-Za-z]\w*', t): continue
            soil = re.search('terrain|layer', kind.lower()) or 'terrain' in key
            good = '' if includes else alike(t, {g.lower() for g in ground} if soil else names)
            if good: out.append(find(BROKEN, words[i - 1].line, f'`{t}` is not a name that I know, and `{good.upper()}` is. The game does not complain of an unknown name, so the map only looks wrong.', [(words[i - 1].at, words[i - 1].end, good.upper())], True))
            else:
                twice[low] += 1
                if twice[low] == 1: out.append(find(UNKNOWN, words[i - 1].line, f'`{t}`, used by `{w}`'))
    return out


# ---------------------------------------------------------------- 4. settings that undo each other
def sense(text):
    words, _, _ = lex(text); out, i = [], 0
    while i < len(words):
        if words[i].text.lower() not in ('create_object', 'create_player_lands') : i += 1; continue
        head = words[i]; j = i + 1
        while j < len(words) and words[j].text not in '{}' and not words[j].text.startswith(('create_', '<')): j += 1
        if j >= len(words) or words[j].text != '{': i = j; continue
        k = j + 1
        while k < len(words) and words[k].text != '}': k += 1
        inside = words[j + 1:k]; thing = ' '.join(w.text for w in words[i + 1:j]); said = {}; free = not any(w.text in ('if', 'start_random') for w in inside)
        for n, w in enumerate(inside):
            if '_' in w.text and w.text.islower(): said.setdefault(w.text, (w, inside[n + 1] if n + 1 < len(inside) else None))
        number = lambda key: int(said[key][1].text) if key in said and said[key][1] and re.fullmatch(r'-?\d+', said[key][1].text) else None
        if head.text == 'create_player_lands':
            if 'land_id' in said and free:
                w, v = said['land_id']; out.append(find(BROKEN, w.line, f'`land_id` inside `create_player_lands`: a land with an id no longer counts as the land of a player, so nothing that uses `{EACH}` is placed, not even the Town Centers.', [without(text, w.at, v.end if v else w.end)]))
        else:
            near, far = number('min_distance_to_players'), number('max_distance_to_players')
            if free and near is not None and far is not None and 0 <= far < near:
                a, b = said['min_distance_to_players'][1], said['max_distance_to_players'][1]
                out.append(find(BROKEN, head.line, f'`{thing}`: no place lies both beyond {near} and within {far} tiles, so none is placed. I let the two numbers change places.', [(a.at, a.end, b.text), (b.at, b.end, a.text)], True))
            soil = said.get('terrain_to_place_on'); nobody = bool(NOBODYS.fullmatch(thing))
            if nobody and EACH in said and GAIA not in said and free:
                at = said[EACH][0]; pad = re.match(r'\s*', text[start_of_line(text, at.at):])[0]
                out.append(find(BROKEN, head.line, f'`{thing}` can belong to no player, so `{EACH}` also needs `{GAIA}`. Without it the players get none.', [(at.end, at.end, f'\n{pad}{GAIA}')]))
            if thing in ('GOLD', 'STONE', 'FORAGE') and soil and soil[1] and re.fullmatch(r'ROAD\d?', soil[1].text) and 'ignore_terrain_restrictions' not in said:
                out.append(find(BROKEN, soil[0].line, f'`{thing}` cannot stand on `{soil[1].text}`: resources are barred from roads. None is placed. Name the ground beside the road instead.'))
            if thing == 'TOWN_CENTER' and free and EACH not in said and not {'place_on_specific_land_id', 'actor_area_to_place_in'} & set(said): out.append(find(LOOK, head.line, f'This `TOWN_CENTER` has no `{EACH}`: whose is it?'))
            for a, b in ((EACH, 'place_on_specific_land_id'), ('set_tight_grouping', 'set_loose_grouping'), ('set_scaling_to_map_size', 'set_scaling_to_player_number')):
                if free and a in said and b in said: out.append(find(LOOK, head.line, f'`{thing}`: `{a}` and `{b}` exclude each other. Keep one of them.'))
        i = k + 1
    return out


def examine(text):
    """Every finding. While the build is broken only that is shown, for the rest cannot be read yet."""
    built = frame(text)
    if any(f.edits for f in built): return built
    named = naming(text)
    if any(f.edits for f in named): return built + named
    spelt = spelling(text); lost = {f.line for f in spelt if f.kind == BROKEN and f.edits}
    return built + sorted(named + spelt + [f for f in sense(text) if not lost], key=lambda f: f.line)          # a misspelt line may be the very one that seems to be missing


# ---------------------------------------------------------------- mending
def apply(text, edits, lines):
    """(new text, for each of its lines the line of the patient's script that it comes from)"""
    out, now, at, old = [], [], 0, 0
    starts = [m.start() + 1 for m in re.finditer('\n', text)]; source = lambda p: lines[min(len(lines) - 1, bisect.bisect_right(starts, p))]
    done = []
    for a, b, new in sorted(set(edits)):
        if a < at: continue          # two edits in one place: the second waits for the next round
        out += [(text[at:a], at), (new, a)]; at = b
    out.append((text[at:], at)); whole = ''.join(t for t, _ in out); fresh = True
    for t, p in out:
        for n, piece in enumerate(t.split('\n')):
            if n: fresh = True
            if fresh: now.append(source(min(p, len(text)))); fresh = False
            p += len(piece) + 1
    return whole, now


def mend(text, tidy=False):
    """{'text', 'done': [(line in the script as it came, what, guess)], 'left': [findings], 'lines'}. With `tidy`, lines that do nothing are taken out too."""
    text = text.replace('\r\n', '\n').replace('\r', '\n'); lines, done = list(range(1, text.count('\n') + 2)), []; seen = {text}
    for _ in range(400):
        todo = [f for f in examine(text) if f.edits and (tidy or f.kind == BROKEN)]
        if not todo: break
        new, now = apply(text, [e for f in todo for e in f.edits], lines)
        if new in seen: break          # it goes in circles: stop
        done += [(lines[min(f.line, len(lines)) - 1], f.what, f.guess) for f in todo]; text, lines = new, now; seen.add(text)
    left = [f._replace(line=lines[min(f.line, len(lines)) - 1]) for f in examine(text)]
    return {'text': text, 'done': list(dict.fromkeys(done)), 'left': left, 'lines': lines}


if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    import survey          # it imports this file again, under its own name
    file = Path(sys.argv[1]); print(survey.consult(survey.read_file(file.read_bytes()), file.parent, file.stem, *(sys.argv[2:3] or ['MEDIUM_MAP']), players=int((sys.argv[3:4] or [4])[0]), convert=(sys.argv[4:5] or [''])[0])[0])
