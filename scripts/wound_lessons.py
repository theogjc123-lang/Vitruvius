"""Bug and cure: 1,000 lessons made from real maps. Writes next_class/wounds_v1.jsonl, wounds_v1_sources.csv and exam/wounds.jsonl.

    python3 scripts/wound_lessons.py                     # build
    python3 scripts/wound_lessons.py mark answers.jsonl  # mark the exam

A piece of a real map, in its maker's own words, is taken only if the Map Doctor and the five checks below find nothing wrong in it.
Then it is broken in one known way (or in several), and the same checks must find each wound on its very line. The cure is the original text.
Maps of the exams never teach: they make the exam here. The files in rms/ are only read. What a fault does: Zetnus's guide."""
import collections, csv, json, random, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import doctor as D, library
COMMANDS = D.tables()[0]; EACH, GAIA = D.EACH, D.GAIA
WANTED = 1000
Wound = collections.namedtuple('Wound', 'kind a b new ga gb why seen at bad good')          # text[a:b] becomes new; text[ga:gb] is the piece as it should be; `at`: where in `new` the fault is found; bad, good: the line, where one line tells all
fence = lambda code: f'```rms\n{code}\n```'
squeeze = lambda t: re.sub(r'\s+', ' ', t).strip()


# ---------------------------------------------------------------- what the Doctor does not look for yet
def own(text):
    """[(line, kind)]"""
    words, *_ = D.lex(text); out, block, lots = [], None, []
    for i, w in enumerate(words):
        t, low = w.text, w.text.lower(); after = words[i + 1].text if i + 1 < len(words) else ''
        if t != low and not t.isupper() and (low in COMMANDS or low in D.check_rms.GLOBAL) and low != '#includexs': out.append((w.line, 'case'))
        if t == 'else' and after == 'if' and words[i + 1].line == w.line: out.append((w.line, 'elseif'))
        if t == '{': block = {}
        elif t == '}': block = None
        elif t in ('land_percent', 'number_of_tiles'):
            if t == 'land_percent' and re.fullmatch(r'\d+', after) and int(after) > 100: out.append((w.line, 'percent'))
            if block is not None:
                block[t] = w.line
                if len(block) == 2: out.append((w.line, 'both'))
        elif t == 'start_random': lots.append([w.line, 0])
        elif t == 'percent_chance' and lots and re.fullmatch(r'\d+', after): lots[-1][1] += int(after)
        elif t == 'end_random' and lots:
            line, n = lots.pop()
            if not 99 <= n <= 100: out.append((line, 'lots'))
    return out


def found(text): return [(f.line, f.kind) for f in D.examine(text) if f.kind != D.UNKNOWN] + own(text)


# ---------------------------------------------------------------- pieces of real maps
def tidy(text): return re.sub(r'\n{3,}', '\n\n', '\n'.join(l.rstrip() for l in text.replace('\r\n', '\n').replace('\r', '\n').replace('\t', '  ').split('\n'))).strip('\n')


def cuts(text):
    """[(place, section)] of line ends where no block, condition, lot or remark is open"""
    words, notes, _ = D.lex(text); deep, section, out = 0, '', []
    for i, w in enumerate(words):
        low = w.text.lower()
        if re.fullmatch(r'<[A-Z_]+>', w.text): out.append((D.start_of_line(text, w.at), section)) if not deep else None; section = w.text
        deep += (low in ('{', 'if', 'start_random')) - (low in ('}', 'endif', 'end_random'))
        end = D.end_of_line(text, w.end); nxt = words[i + 1] if i + 1 < len(words) else None
        if not deep and (nxt is None or nxt.at > end and nxt.text != '{') and not any(a < end < (b or 10 ** 9) for a, b in notes): out.append((end, section))
    return sorted(set(out))


def pieces(text, rng):
    """Up to sixteen pieces that do not overlap, each beginning with the heading of its section"""
    places = cuts(text); out, taken = [], []
    for _ in range(200):
        if len(out) == 16 or len(places) < 3: break
        want = rng.choice([700, 1000, 1400, 1900, 2600, 3600]); i = rng.randrange(len(places) - 1); a, section = places[i]
        ends = [b for b, _ in places[i + 1:] if .6 * want <= b - a <= 1.3 * want]
        if not ends or any(a < y and x < ends[-1] for x, y in taken): continue
        code = text[a:ends[-1]].strip('\n'); first = (D.lex(code)[0] or [D.Word('', 0, 0, 0)])[0].text
        if not first.startswith('<'):
            if not section: continue
            code = f'{section}\n{code}'
        if re.search(r'@\w|https?:|www\.|\ufffd|discord', code, re.I) or len(re.findall(r'^create_|^\s+create_', code, re.M)) < 2: continue
        code = re.sub(r'(\s*(<[A-Z_]+>|/\*[^\n]*\*/))+\s*$', '', code); taken.append((a, ends[-1])); out.append(tidy(code))
    return out


# ---------------------------------------------------------------- the wounds
def wounds(text, rng):
    """One or two of every kind that this text allows"""
    words, notes, _ = D.lex(text); out = []; n = len(words)
    line_at = lambda p: (D.start_of_line(text, p), D.end_of_line(text, p)); said = lambda p: text[slice(*line_at(p))].strip()
    blocks = []
    for i, w in enumerate(words):
        if w.text == '{':
            h = i - 1
            while h >= 0 and not words[h].text.startswith('create_') and i - h < 6: h -= 1
            j = next((k for k in range(i, n) if words[k].text == '}'), None)
            if j and words[h].text.startswith('create_'): blocks.append((h, i, j))
    name = lambda b: ' '.join(w.text for w in words[b[0]:b[1]]); span = lambda b: (line_at(words[b[0]].at)[0], words[b[2]].end); inside = lambda b: words[b[1] + 1:b[2]]
    plain = lambda b: not any(w.text in ('if', 'start_random') for w in inside(b)); lone = lambda w: D.alone(text, w.at, w.end)
    def host(p): return next((span(b) for b in blocks if span(b)[0] <= p < span(b)[1]), None)
    def add(kind, a, b, new, good, why, seen, at=0, line=True, head=None):
        ga, gb = good
        if gb - ga > 1700 or text[a:b] == new: return
        s, e = line_at(a); wrong = (text[s:a] + new + text[b:e]).strip(); right = text[s:e].strip()
        out.append(Wound(kind, a, b, new, ga, gb, rng.choice(why), seen, at if head is None else head - a, wrong if line and '\n' not in wrong else '', right))
    def some(L, k=2): L = list(L); return rng.sample(L, min(k, len(L)))
    def value(b, key):
        ws = inside(b); return next((ws[i + 1] for i, w in enumerate(ws[:-1]) if w.text == key and re.fullmatch(r'\d+', ws[i + 1].text)), None)

    for b in some(blocks):
        w = words[b[2]]
        if lone(w): add('brace', D.start_of_line(text, w.at) - 1, w.end, '', span(b), [f'The block of `{name(b)}` is opened and never closed: its `}}` is missing. What follows is then read as if it still belonged to that block.', f'A `}}` has been lost at the end of `{name(b)}`. Every `{{` needs its partner, and here the next command begins while the block is still open.', f'`{name(b)}` has no closing `}}`. That one sign keeps the commands apart.'], ['Since my last edit the map is a mess after one point.', 'The first part works and the rest does not. Where is the break?', 'I deleted something by accident, and I do not know what.'], line=False, head=words[b[0]].at)
        add('spare brace', w.end, w.end, '\n}', span(b), [f'After `{name(b)}` stands a second `}}` that closes nothing. Take it out.', f'There is one `}}` too many: the block of `{name(b)}` is already closed when it comes.', f'Count the braces at `{name(b)}`: one is opened and two are closed.'], ['I pasted something and now the script is not read properly.', 'My editor marks a bracket in red, but I do not see why.', 'There must be one sign too many somewhere.'], at=1, line=False)
    for end, start in (('endif', 'if'), ('end_random', 'start_random')):
        stack, pairs = [], []
        for i, w in enumerate(words):
            if w.text in ('if', 'start_random'): stack.append(i)
            elif w.text in ('endif', 'end_random') and stack: pairs.append((stack.pop(), i)) if w.text == end else stack.pop()
        for s, e in some(pairs):
            what = f'if {words[s + 1].text}' if start == 'if' else 'start_random'; h = host(words[s].at); good = h if h and h[1] > words[e].end else (line_at(words[s].at)[0], line_at(words[e].at)[1])
            if lone(words[e]): add(end, D.start_of_line(text, words[e].at) - 1, words[e].end, '', good, [f'`{what}` is opened and never closed: `{end}` is missing.' + (' Without it the condition goes on, and where it is false the game skips far more than you meant.' if start == 'if' else ' Without it the lots do not end where you meant.'), f'The `{end}` that belongs to `{what}` is gone. ' + ('Each `if` needs one, however many `elseif` stand between.' if start == 'if' else 'Each `start_random` needs one after its last chance.')], ['It works on some settings and not on others.', 'Part of my map is only there sometimes.', 'I tidied up my conditions, and now half the map is missing.'] if start == 'if' else ['My random part has swallowed what comes after it.', 'Since I changed the lots, other things come and go too.'], line=False, head=words[s].at)
    for a, b in some([x for x in notes if x[1] and x[1] - x[0] < 300]):
        add('open remark', b - 3, b, '', (a, b), ['This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.', 'The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.'], ['Everything below a comment is ignored.', 'I only changed a comment!', 'The game acts as if the script ended in the middle.'], at=a - b + 3, line=False)
        if text[a:a + 3] == '/* ' and text[b - 3:b] == ' */' and '\n' not in text[a:b] and re.match(r'\w', text[a + 3:]):
            if rng.random() < .5: add('stuck remark', a + 2, a + 3, '', (a, b), ['`/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.', 'Between `/*` and the first word a space is missing. Without it this is no remark to the game.'], ['My comments seem to do things. Can that be?', 'Is a comment able to break a map?'])
            else: add('stuck remark', b - 3, b - 2, '', (a, b), ['`*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.', 'Before `*/` a space is missing. The mark must stand alone, or the remark never ends.'], ['The script looks fine in my editor, but the game ignores most of it.', 'Is a comment able to break a map?'], at=1)
            add('slashes', a, b, '// ' + text[a + 3:b - 3], (a, b), ['`//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.', 'That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.'], ['I write comments the way I know from programming. Is that all right here?', 'Is my comment style correct?'])
    attrs = [(b, w) for b in blocks for w in inside(b) if re.fullmatch(r'[a-z_]{8,}', w.text) and w.text in COMMANDS]
    for b, w in some(attrs):
        t = w.text; k = rng.randrange(2, len(t) - 2); bad = rng.choice([t[:k] + t[k + 1:], t[:k] + t[k] + t[k:], t[:k] + t[k + 1] + t[k] + t[k + 2:]])
        add('misspelt word', w.at, w.end, bad, span(b), [f'`{bad}` is no command; the name is `{t}`. The game says nothing about it: it passes over the word, and the setting is lost.', f'In `{name(b)}` the word `{bad}` is misspelt. It should be `{t}`. There is no error message for this, so the line simply does nothing.'], [f'One setting of {words[b[0] + 1].text if b[0] + 1 < b[1] else "the lands"} is not obeyed.', 'No error, and yet something is not as I wrote it.', 'One line here does nothing. Which?'])
        t = rng.choice(['_'.join(p.capitalize() for p in t.split('_')), t.capitalize()])
        add('case', w.at, w.end, t, span(b), [f'`{t}` has capitals, and this language tells large letters from small ones. Commands are written small: `{w.text}`.', f'Commands are written in small letters only. `{t}` is not the same word as `{w.text}`, so the game does not know it.'], ['The word is spelled right, I checked it, and still it does nothing.', 'Do capitals matter in a map script?'])
    ground = {g.upper() for g in D.tables()[2]}; lands = [(b, w) for b in blocks for w in words[b[0] + 1:b[2]] if w.text in ground and len(w.text) > 4]
    for b, w in some(lands):
        t = w.text; k = rng.randrange(1, len(t) - 1); bad = t[:k] + t[k + 1:] if rng.random() < .6 else t[:k] + t[k + 1] + t[k] + t[k + 2:]
        if bad.lower() not in D.tables()[1]: add('misspelt name', w.at, w.end, bad, span(b), [f'There is no `{bad}`. The name is `{t}`. The game does not complain of a name it does not know, so you only see it on the map.', f'`{bad}` is a slip for `{t}`. Names must be right to the last letter, and the game gives no warning.'], ['The ground is not as I ordered it.', 'One thing on this map looks wrong, and I get no error.', 'I think I mistyped a name somewhere.'])
    strange = {'create_terrain': [('number_of_objects 5', 'create_object'), ('min_distance_to_players 12', 'create_object'), ('terrain_to_place_on GRASS', 'create_object')], 'create_object': [('land_percent 10', 'create_land` or `create_terrain'), ('number_of_clumps 6', 'create_terrain` or `create_elevation'), ('clumping_factor 20', 'create_land` or `create_terrain')],
               'create_elevation': [('number_of_groups 4', 'create_object'), ('clumping_factor 15', 'create_land` or `create_terrain')], 'create_player_lands': [('number_of_clumps 4', 'create_terrain` or `create_elevation'), ('max_distance_to_players 20', 'create_object')], 'create_land': [('number_of_objects 3', 'create_object'), ('spacing_to_other_terrain_types 3', 'create_terrain')]}
    for b in some([b for b in blocks if words[b[0]].text in strange]):
        head = words[b[0]].text; extra, home = rng.choice(strange[head]); w = words[b[1]]
        if D.end_of_line(text, w.at) == w.end: add('wrong place', w.end, w.end, f'\n  {extra}', span(b), [f'`{extra}` has no meaning inside `{head}`. It belongs in `{home}`. Here the game passes over it, so I took it out.', f'In `{name(b)}` stands `{extra}`, a word for `{home}`. `{head}` does not know it.'], ['I added one line and nothing changes.', 'I mixed up something when I copied lines from another block.', 'Is every line here in its right place?'], at=1, line=False)
    for b in some([b for b in blocks if inside(b) and inside(b)[-1].line < words[b[2]].line and plain(b)]):
        ws = inside(b); w = next((x for x in reversed(ws) if x.text in COMMANDS), None); z = words[b[2]]
        if w and line_at(w.at)[1] >= ws[-1].end and lone(z) and w.line != words[b[1]].line: a = D.start_of_line(text, w.at) - 1; add('outside', a, z.end, f'\n}}\n{said(w.at)}', span(b), [f'`{said(w.at)}` stands below the `}}` of `{name(b)}`, outside every block, and there it means nothing. It belongs inside.', f'The block of `{name(b)}` is closed one line too early, and `{said(w.at)}` is left outside. A setting counts only between the braces.'], ['One of my settings is ignored, though it is spelled right.', f'Why has my `{w.text}` no effect?'], at=3, line=False)
    ok = [(b, value(b, 'min_distance_to_players'), value(b, 'max_distance_to_players')) for b in blocks if words[b[0]].text == 'create_object' and plain(b)]
    for b, lo, hi in some([x for x in ok if x[1] and x[2] and int(x[1].text) < int(x[2].text)]):
        p, q = sorted((lo, hi), key=lambda w: w.at); thing = words[b[0] + 1].text
        add('distances', p.at, q.end, q.text + text[p.end:q.at] + p.text, span(b), [f'`{thing}` must lie at least {hi.text} tiles from the players and at most {lo.text}. No tile does both, so none is placed. The two numbers have changed places.', f'In `{name(b)}` the least distance, {hi.text}, is greater than the greatest, {lo.text}. The game finds no such place and lays nothing, without a word.'], [f'There is no {thing} on my map at all.', f'My {thing} never appears, and the block looks right to me.'], line=False, head=words[b[0]].at)
    for b in some([b for b in blocks if words[b[0]].text == 'create_object' and plain(b) and D.NOBODYS.fullmatch(words[b[0] + 1].text) and {EACH, GAIA} <= {w.text for w in inside(b)}]):
        w = next(w for w in inside(b) if w.text == GAIA); thing = words[b[0] + 1].text
        if lone(w): add('gaia', D.start_of_line(text, w.at) - 1, w.end, '', span(b), [f'`{GAIA}` is missing. No player can own {thing}, so `{EACH}` needs it beside it, or nothing is placed.', f'For things that belong to nobody, such as {thing}, `{EACH}` works only together with `{GAIA}`. That line is gone.'], [f'I ask for {thing} for every player, and nobody gets any.', f'The {thing} near each town is missing.'], line=False, head=words[b[0]].at)
    for b in some([b for b in blocks if words[b[0]].text == 'create_player_lands' and not any(w.text in ('land_id', 'if', 'start_random') for w in inside(b))], 1):
        w = words[b[1]]
        if D.end_of_line(text, w.at) == w.end: add('land id', w.end, w.end, f'\n  land_id {rng.randint(1, 9)}', span(b), [f'`land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `{EACH}` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.', f'You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `{EACH}` finds nobody. Take the line out.'], ['The players have no Town Center any more! I only gave their lands a number.', 'Since my last change everyone starts with nothing.'], at=1, line=False)
    for b in some([b for b in blocks if words[b[0]].text == 'create_object' and value(b, 'number_of_objects')], 1):
        w = value(b, 'number_of_objects'); lo = max(1, int(w.text) - 1); hi = int(w.text) + 2; s, e = span(b)
        out.append(Wound('space in rnd', w.at, w.end, f'rnd({lo}, {hi})', s, e, f'The game splits the script at every space, so `rnd({lo}, {hi})` falls in two. Write it in one piece: `rnd({lo},{hi})`.', [f'I want {lo} to {hi} of these by lot, and it does not work.', 'Is my random number written correctly?'], 0, f'number_of_objects rnd({lo}, {hi})', f'number_of_objects rnd({lo},{hi})'))
    def around(w):
        """From the `if` or `start_random` that this word belongs to, to its end"""
        stack = []
        for x in words:
            if x.text in ('if', 'start_random'): stack.append([x, False])
            if x is w and stack: stack[-1][1] = True
            if x.text in ('endif', 'end_random') and stack:
                first, mine = stack.pop()
                if mine: return line_at(first.at)[0], line_at(x.at)[1]
        return line_at(w.at)
    for key, old, new in (('grouping', r'set_(loose|tight)_grouping', lambda t: t.replace('_grouping', ' grouping')), ('start random', r'start_random', lambda t: 'start random'), ('elseif', r'elseif', lambda t: 'else if')):
        for w in some([w for w in words if re.fullmatch(old, w.text)]):
            h = host(w.at); frame = around(w); good = h or frame if (h or frame)[1] - (h or frame)[0] <= 1700 else line_at(w.at)
            add(key, w.at, w.end, new(w.text), good, [f'`{new(w.text)}` must be one word: `{w.text}`.' + {'grouping': ' Cut in two, it is no command, and the setting is lost.', 'start random': ' Cut in two, no lot begins here.', 'elseif': ' With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.'}[key]] , {'grouping': ['The groups do not lie as I want them.', 'One setting is ignored.'], 'start random': ['The random part of my map is not random.', 'What is wrong with my lots?'], 'elseif': ['My conditions no longer match each other.', 'I get the wrong case on some settings.']}[key])
    for i, w in some([(i, w) for i, w in enumerate(words[:-1]) if w.text in ('number_of_objects', 'number_of_groups', 'number_of_clumps', 'base_size', 'min_distance_to_players', 'max_distance_to_players', 'group_placement_radius') and re.fullmatch(r'\d+', words[i + 1].text) and host(w.at)]):
        v = words[i + 1]; add('no value', w.end, v.end, '', host(w.at), [f'`{w.text}` stands there without its number. It needs one. Which you had, I cannot see; I wrote {v.text}, so change it if you meant another.', f'The value after `{w.text}` is missing. A word that waits for a number may not stand alone. The number itself is lost, so {v.text} is my choice and not my knowledge.'], ['I deleted a number by mistake, I think. Where?', 'Something is incomplete here.'], at=-1)
    for i, w in some([(i, w) for i, w in enumerate(words[:-2]) if w.text == '#const' and re.fullmatch(r'\d+', words[i + 2].text) and words[i + 2].line == w.line]):
        a, v = words[i + 1], words[i + 2]; whole = line_at(w.at)
        bad, why = rng.choice([(f'#const {a.text} = {v.text}', f'`#const` takes no `=`. Only spaces stand between the name and its number.'), (f'#const {v.text} {a.text}', f'Name and number have changed places. First comes the name: `#const {a.text} {v.text}`.'), (f'const {a.text} {v.text}', 'The `#` is missing. Without it `const` is no word of this language, and the name gets no number.')])
        add('const', w.at, v.end, bad, whole, [why], ['The name I defined is not known further down.', 'Did I define this rightly?'])
    for b in some([b for b in blocks if plain(b) and words[b[0]].text in ('create_terrain', 'create_land', 'create_player_lands') and value(b, 'land_percent')]):
        v = value(b, 'land_percent'); 
        if int(v.text) >= 2: add('percent', v.at, v.end, v.text + ('0' if int(v.text) > 10 else '00'), span(b), [f'`land_percent {v.text}{"0" if int(v.text) > 10 else "00"}` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote {v.text}; look whether that is what you wanted.', f'A percentage cannot pass 100, and here it does. I took the zeros away, which leaves {v.text}. If you meant another share, write that.'], ['One ground covers far too much.', 'Look at my numbers, please. Is one impossible?'])
        w = next(x for x in inside(b) if x.text == 'land_percent')
        if not value(b, 'number_of_tiles') and lone(D.Word('', 0, w.at, v.end)): add('both', v.end, v.end, f'\n  number_of_tiles {rng.choice([200, 400, 900])}', span(b), [f'`land_percent` and `number_of_tiles` exclude each other, and `{name(b)}` has both. Keep one. I kept the percentage, for that grows with the size of the map.', f'You give the size of `{name(b)}` twice, once in percent and once in tiles. Only one of them may stand there.'], ['How large will this get? I am confused by my own script.', 'I set the size in two ways, to be sure. Is that good?'], at=1, line=False)
    for i, w in some([(i, w) for i, w in enumerate(words) if w.text == 'start_random'], 1):
        j = next((k for k in range(i, n) if words[k].text == 'end_random'), None); mine = [k for k in range(i, j or i) if words[k].text == 'percent_chance' and re.fullmatch(r'\d+', words[k + 1].text)]
        if j and len(mine) > 1:
            total = sum(int(words[k + 1].text) for k in mine); v = words[mine[0] + 1]; up = rng.random() < .5 or int(v.text) < 15; new = str(int(v.text) + 30 if up else int(v.text) - 10); h = host(w.at); good = h if h and h[1] > words[j].end else (line_at(w.at)[0], line_at(words[j].at)[1]); now = total - int(v.text) + int(new)
            add('lots', v.at, v.end, new, good, [f'The chances add up to {now}. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.' if up else f'The chances add up to only {now}. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.'], ['The lots do not fall as I expect.', 'Are my chances right?'] + ([] if up else ['Sometimes this part is missing altogether.']), line=False, head=w.at)
    for b in some([b for b in blocks if plain(b) and words[b[0]].text == 'create_object' and len({'set_loose_grouping', 'set_tight_grouping'} & {w.text for w in inside(b)}) == 1], 1):
        w = next(w for w in inside(b) if w.text in ('set_loose_grouping', 'set_tight_grouping')); other = {'set_loose_grouping': 'set_tight_grouping', 'set_tight_grouping': 'set_loose_grouping'}[w.text]
        if lone(w): add('exclusive', w.end, w.end, f'\n  {other}', span(b), [f'`{w.text}` and `{other}` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `{w.text}`, which stands first; if you want the other, change the word.'], ['Tight or loose? I do not see what I get.', 'Do any of my settings contradict each other?'], line=False, head=words[b[0]].at)
    for i, w in some([(i, w) for i, w in enumerate(words) if i and re.fullmatch(r'<(OBJECTS|TERRAIN|ELEVATION)_GENERATION>', w.text) and lone(w)], 1):
        b = next((b for b in blocks if b[0] > i), None)
        if b and b[0] == i + 1: add('heading', D.start_of_line(text, w.at), w.end + 1, '', (D.start_of_line(text, w.at), span(b)[1]), [f'The heading `{w.text}` is missing before `{name(b)}`. Each command belongs to its section, and without the heading this one stands in the section above.', f'`{name(b)}` has no business in the section before it. Its own heading, `{w.text}`, has been lost.'], ['Everything after a certain point is missing on the map, though each block looks right.', 'I removed a line that looked like a title. Was that wrong?'], at=words[b[0]].at - w.end - 1, line=False)
    return out


def hurt(text, ws):
    """(the broken text, the line where each wound is found)"""
    out, at, marks = '', 0, {}
    for w in sorted(ws, key=lambda w: w.a): out += text[at:w.a]; marks[id(w)] = len(out) + w.at; out += w.new; at = w.b
    out += text[at:]; return out, [out.count('\n', 0, marks[id(w)]) + 1 for w in ws]


def proven(text, w):
    """The checks find this wound alone, on its line, and nothing else"""
    bad, (line,) = hurt(text, [w]); lines = {l for l, _ in found(bad)}; return bad != text and (lines == {line} or w.kind == 'elseif' and line in lines)          # a cut elseif also leaves its if open


# ---------------------------------------------------------------- the lessons
CLOSE = ['I have read it, not played it: generate it once and look.', 'The rest of the piece is sound. The game has the last word.', 'I found nothing else wrong in what you sent.', 'Everything else may stay as it is. Generate the map and see.', 'The rest is in order.', 'Nothing else here troubles me. Try it in the game.']
GIVE = ['Put this in its place:', 'So it should stand:', 'The piece mended:', 'Here it is as it should be:', 'Mended:']
NEUTRAL = ['What is wrong in this part of my map?', 'Please find the mistake.', 'Can you mend this?', 'Debug this piece of a random map script.', 'Something in here is broken.', 'check this please', 'This is out of a real map, and I spoiled it. Find out how.', 'Read this and tell me what the game will stumble over.']
MANY = ['There are several mistakes in here. Find them all.', 'Give me a full list of what is broken, and the cure for each.', 'I made a mess of this. What must I change?', 'Look this over from top to bottom, please. I fear it is more than one thing.', 'More than one thing is wrong here. Mend them.']
SHORT = ['Only the wrong line and the right one, please.', 'Short answer: which line, and what should it be?', 'Just show me the faulty line and its cure.']
ASKWELL = ['Is anything wrong here?', 'Please check this before I share the map.', 'Find the bug in this.', 'I think there is a mistake in this part. Where?', 'Does this hold together?', 'My map behaves oddly. Is it this part?', 'Check the braces and the spelling for me.']
WHOLE = ['Mend this map and give me the whole file back.', 'Repair this script, and send me all of it, not only the changes.', 'This map is broken. I need the complete mended file.']


def piece(text, w):
    lines = text[w.ga:w.gb].split('\n')
    if w.kind == 'space in rnd': lines = re.sub(r'number_of_objects\s+\d+', w.good, text[w.ga:w.gb], count=1).split('\n')
    s = D.start_of_line(text, w.ga); pad = min((len(l) - len(l.lstrip()) for l in lines[1:] + [text[s:w.ga] + lines[0]] if l.strip()), default=0)
    return '\n'.join([lines[0].strip()] + [l[min(pad, len(l) - len(l.lstrip())):] for l in lines[1:]]).strip('\n')


def count_text(code):
    words, notes, _ = D.lex(code); n = collections.Counter(w.text for w in words); said = []
    if n['{']: said.append(f'every one of the {n["{"]} blocks is closed' if n['{'] > 1 else 'the one block is closed')
    if n['if']: said.append('each `if` has its `endif`')
    if n['start_random']: said.append('the lots are closed and make a full hundred')
    return ', '.join(said[:-1]) + (' and ' if len(said) > 1 else '') + said[-1] if said else ''


def missing(code):
    """Names that this piece uses and another part must define"""
    return list(dict.fromkeys(re.match(r'`(\w+)`', f.what)[1] for f in D.examine(code) if f.kind == D.UNKNOWN))


def granted(code):
    m = missing(code); return f' I take for granted that {", ".join(f"`{x}`" for x in m)} {"is" if len(m) == 1 else "are"} defined in a part you did not send.' if m else ''


def well(code, rng):
    say = count_text(code); return (rng.choice(['I find no fault in it', 'Nothing is broken here', 'This piece is sound']) + (f': {say}, and every command is spelled rightly and stands where it belongs.' if say else ': every command is spelled rightly and stands where it belongs.') + granted(code) + ' ' + rng.choice(['If the map still misbehaves, the cause lies in another part: send me that one too.', 'So I change nothing. I will not invent a fault to please you.', 'Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.', 'Whether it plays well is another question, and that one the game must answer.']))


def one(code, w, rng, short):
    bad, _ = hurt(code, [w])
    if short: return f'{rng.choice(SHORT)}\n\n{fence(bad)}', f'Wrong:\n\n{fence(w.bad)}\n\nRight:\n\n{fence(w.good)}\n\n{w.why}'
    return f'{rng.choice(w.seen if rng.random() < .65 else NEUTRAL)}\n\n{fence(bad)}', f'{w.why}\n\n{rng.choice(GIVE)}\n\n{fence(piece(code, w))}\n\n{rng.choice(CLOSE)}{granted(code)}'


def many(code, ws, rng):
    ws = sorted(ws, key=lambda w: w.ga); bad, _ = hurt(code, ws); number = {2: 'Two', 3: 'Three', 4: 'Four'}[len(ws)]
    return f'{rng.choice(MANY)}\n\n{fence(bad)}', f'{number} things are wrong, from top to bottom.\n\n' + '\n\n'.join(f'**{i}.** {w.why}\n\n{fence(piece(code, w))}' for i, w in enumerate(ws, 1)) + f'\n\n{rng.choice(CLOSE)}{granted(code)}'


def whole(code, ws, rng):
    ws = sorted(ws, key=lambda w: w.ga); bad, _ = hurt(code, ws); fixed = code
    return f'{rng.choice(WHOLE)}\n\n{fence(bad)}', (f'{"One thing was" if len(ws) == 1 else {2: "Two", 3: "Three"}[len(ws)] + " things were"} wrong:\n\n' + '\n'.join(f'- {w.why}' for w in ws) + f'\n\nHere is the whole map, from its first line to its last:\n\n{fence(fixed)}\n\nI changed nothing else. I have read it, not played it.')


def apart(ws, rng, n):
    """n wounds that do not touch each other"""
    out = []
    for w in ws:
        if all(w.gb < x.ga or x.gb < w.ga for x in out) and w.kind not in [x.kind for x in out] and w.kind != 'space in rnd' and not ('remark' in w.kind and any('remark' in x.kind for x in out)): out.append(w)          # two sick remarks can heal each other
        if len(out) == n: break
    return out


def defined(raw, name): return bool(re.search(rf'#const\s+{re.escape(name)}\s|create_object_group\s+{re.escape(name)}\b|#include', raw, re.I))


def harvest(task):
    """Of one map: [(sound text, is it the whole map, its proven wounds)]"""
    name, raw = task; rng = random.Random('wounds' + name); text = tidy(raw); out = []; small = 900 < len(text) < 6500 and not re.search(r'@\w|https?:|www\.|\ufffd|discord', text, re.I)
    for code, all_of_it in [(text, True)] * small + [(c, False) for c in pieces(text, rng)]:
        if '```' in code or found(code) or len(missing(code)) > 5 or not all(defined(raw, m) for m in missing(code)): continue
        ws = [w for w in wounds(code, rng) if proven(code, w)]
        if len({w.kind for w in ws}) > 4: out.append((code, all_of_it, ws))
    return name, out


def sets():
    """(maps that may teach, fresh maps for the exams, blocks of the old exams). Packs are cut into single maps, and a map is held back with its whole family."""
    import split_packs as S, workshop as W
    teach, old, fresh, _ = S.halls(); tasks = [json.loads(l) for f in ('workshop', 'workshop_2') for l in (ROOT / f'exam/{f}.jsonl').read_text(encoding='utf-8').splitlines()]
    return teach, fresh, [{squeeze(b[1]) for b in W.BLOCK.finditer(t['model_answer'])} for t in tasks if t['kind'] == 'part']


def split_shapes(code):
    import split_packs; return split_packs.shapes(code)
_exam = None
def exam_shapes():
    """Every block of the bug exam that the old lessons have not shown already; the other batches must not show it. So this program runs before them."""
    global _exam; import split_packs
    if _exam is None: _exam = set().union(*(split_shapes(json.loads(l)['sound']) for l in (ROOT / 'exam/wounds.jsonl').read_text(encoding='utf-8').splitlines())) - split_packs.taught('training')
    return _exam


BLOCK = re.compile(r'create_\w+[^{}\n]*\n?\s*\{[^{}]*\}')
def shapes(code): return {squeeze(b) for b in BLOCK.findall(code)}


def build():
    teach, hold, papers = sets(); tasks = paper(hold); twins = [{x for x in shapes(t['sound']) if len(x) > 60} for t in tasks]          # the same code under another name may not teach
    rng = random.Random(1000); import split_packs; papers_own = set().union(*twins); family = split_packs.halls()[3]
    with ProcessPoolExecutor(4) as pool: got = [(n, *x) for n, xs in pool.map(harvest, teach, chunksize=4) for x in xs]
    exam_blocks = set().union(*papers) | {s for _, t in hold for s in shapes(tidy(t)) if len(s) > 150}          # long blocks that an exam map holds too
    rng.shuffle(got); got.sort(key=lambda g: not g[2]); seen = set(); used = collections.Counter(); kinds = collections.Counter(); out = []; forms = collections.Counter()
    for name, code, all_of_it, ws in got:
        mine = shapes(code)
        if len(out) == WANTED: break
        if used[family[name]] >= 6 or len(mine & exam_blocks) * 4 > len(mine) or len(mine & seen) * 2 > len(mine) or mine & papers_own: continue
        rare = sorted(ws, key=lambda w: (kinds[w.kind], rng.random())); k = len(out) % 20
        if all_of_it: picked = apart(rare, rng, rng.randint(1, 3)); form = 'whole map'; q, a = whole(code, picked, rng)
        elif k in (3, 12): picked = []; form = 'sound'; q, a = f'{rng.choice(ASKWELL)}\n\n{fence(code)}', well(code, rng)
        elif k in (1, 6, 10, 15, 18) and len(picked := apart(rare, rng, rng.randint(2, 4))) > 1: form = 'several'; q, a = many(code, picked, rng)
        else:
            short = k in (8, 14); picked = [next((w for w in rare if w.bad and w.good != w.bad), rare[0]) if short else rare[0]]; short = short and bool(picked[0].bad); form = 'two lines' if short else 'one'; q, a = one(code, picked[0], rng, short)
        seen |= mine; used[family[name]] += 1; kinds.update(w.kind for w in picked); forms[form] += 1; out.append((q, a, form, [w.kind for w in picked], name, code, picked))
    return out, tasks, kinds, forms


def paper(hold):
    """The exam: one broken piece from each of 24 exam maps, as many kinds as there are"""
    import split_packs; shown = split_packs.taught('training')
    with ProcessPoolExecutor(4) as pool: got = [(n, *x) for n, xs in pool.map(harvest, hold) for x in xs]
    rng = random.Random(24); rng.shuffle(got); out, kinds, names = [], collections.Counter(), set()
    for name, code, _, ws in got:
        blocks = split_packs.shapes(code)
        if name in names or len(code) > 3000 or len(out) == 24 or not blocks or len(blocks & shown) * 4 > len(blocks): continue
        names.add(name); i = len(out) + 1
        if i % 8 == 0: out.append({'id': f'W{i}', 'question': f'{ASKWELL[i // 8]}\n\n{fence(code)}', 'kind': 'sound', 'good': '', 'sound': code, 'map': name}); continue
        fair = [w for w in ws if w.kind != 'space in rnd' and squeeze(piece(code, w)) not in squeeze(hurt(code, [w])[0])]          # a sound twin in the same script would count as the cure
        if not fair: names.discard(name); continue
        w = min(fair, key=lambda w: (kinds[w.kind], rng.random())); kinds[w.kind] += 1; bad, _ = hurt(code, [w])
        out.append({'id': f'W{i}', 'question': f'{NEUTRAL[i % len(NEUTRAL)]}\n\n{fence(bad)}', 'kind': w.kind, 'good': piece(code, w), 'sound': code, 'map': name})
    return out


def mark(answers, rows=None):
    """Two marks each. Broken: the piece stands there as it should (1), and nothing in the scripts of the answer is broken (1). Sound: he says so (1), and offers no change (1)."""
    out = {}
    for r in rows or [json.loads(l) for l in (ROOT / 'exam/wounds.jsonl').read_text(encoding='utf-8').splitlines()]:
        a = answers.get(r['id'], ''); code = '\n'.join(re.findall(r'```\w*\n(.*?)```', a, re.S)); flat = lambda t: squeeze(re.sub(r'/\*.*?\*/', ' ', t, flags=re.S)) or squeeze(t)
        if r['kind'] == 'sound': said = bool(re.search(r'\b(no (fault|mistake|error|bug|problem)|nothing (is )?(broken|wrong)|sound|is (fine|correct|in order))\b', a[:400], re.I)); out[r['id']] = [said, said and (not code or squeeze(code) in squeeze(r['sound']))]
        else: hit = bool(code) and (flat(r['good']) in flat(code)); out[r['id']] = [hit, hit and not any(k not in (D.LOOK, D.PASSED) for _, k in found(code))]
    return out


if __name__ == '__main__':
    if sys.argv[1:2] == ['mark']:
        rows = [json.loads(l) for l in Path(sys.argv[2]).read_text(encoding='utf-8').splitlines() if l.strip()]; got = mark({r['id']: r['answer'] for r in rows})
        for i, v in got.items(): print(i, *('+' if x else '-' for x in v))
        print(f'{sum(sum(v) for v in got.values())} of {2 * len(got)}'); sys.exit()
    made, tasks, kinds, forms = build(); asked = [r[0] for r in made]
    old = {json.loads(l)['contents'][0]['parts'][0]['text'] for p in [*(ROOT / 'training').glob('*.jsonl'), *(ROOT / 'next_class').glob('*.jsonl')] if p.name != 'wounds_v1.jsonl' for l in p.read_text(encoding='utf-8').splitlines()}
    assert len(made) == WANTED and len(set(asked)) == WANTED and not set(asked) & (old | {t['question'] for t in tasks}), (len(made), len(set(asked)))
    (ROOT / 'next_class/wounds_v1.jsonl').write_text(''.join(json.dumps({'contents': [{'role': 'user', 'parts': [{'text': q}]}, {'role': 'model', 'parts': [{'text': a}]}]}, ensure_ascii=False) + '\n' for q, a, *_ in made), encoding='utf-8')
    with (ROOT / 'next_class/wounds_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'form', 'faults', 'map']); w.writerows([i, form, '; '.join(k), name] for i, (_, _, form, k, name, *_) in enumerate(made, 1))
    (ROOT / 'exam/wounds.jsonl').write_text(''.join(json.dumps(t, ensure_ascii=False) + '\n' for t in tasks), encoding='utf-8')
    print(len(made), 'lessons from', len({r[4] for r in made}), 'maps;', dict(forms)); print(dict(kinds.most_common())); print(len(tasks), 'exam tasks'); print('characters a lesson, on average:', sum(len(r[0]) + len(r[1]) for r in made) // len(made))
