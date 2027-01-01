"""A finished map grows, piece by piece. The program shows what stands where, with line numbers; he writes only the new piece and its place; the program puts it in and reads the whole map again.
A map of 500,000 characters can grow in this way: he never needs to see or write all of it."""
import bisect, collections, re, sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent / 'scripts')]
import great as G, library, split_packs as S
D = G.D


LONG = 60          # lines: a longer `if` is shown from the inside
def items(text):
    """What stands by itself in the script: [{'first', 'last' (lines from 1), 'section', 'kind': 'section', 'arm', 'block', 'if', 'dice' or 'line', 'label', 'names', 'text', 'deep'}]"""
    words, *_ = D.lex(text); nodes = S.tree(words, set()); out = []; now = ['']; starts = [0] + [m.end() for m in re.finditer('\n', text)]; line = lambda at: bisect.bisect_right(starts, at)
    def names(a, b): return [words[k + 1].text for k in range(a, b) if words[k].text.startswith('create_') and words[k + 1].text != '{']
    def add(kind, a, b, label, deep): out.append({'first': line(words[a].at), 'last': line(words[b].end - 1), 'section': now[0], 'kind': kind, 'label': label, 'names': names(a, b) if kind != 'arm' else [], 'text': text[words[a].at:words[b].end], 'deep': deep})
    def arms(a, b):
        """Where the `elseif` and `else` of this `if` stand"""
        d = 0; got = []
        for k in range(a, b):
            t = words[k].text; d += (t == 'if') - (t == 'endif')
            if d == 1 and t in ('elseif', 'else'): got.append(k)
        return got
    def walk(nodes, deep):
        i = 0
        while i < len(nodes):
            n = nodes[i]
            if isinstance(n, tuple):
                if n[0] == 'if' and line(words[n[3]].at) - line(words[n[2]].at) > LONG:
                    heads = [n[2]] + arms(n[2], n[3])
                    for h, (name, b) in zip(heads, n[1]): add('arm', h, h + (name is not None), words[h].text + (f' {name}' if name else ''), deep); walk(b, deep + 1)
                    add('arm', n[3], n[3], f'endif of {n[1][0][0]}', deep)
                elif n[0] == 'if': inside = names(n[2], n[3]); add('if', n[2], n[3], 'if ' + ' / '.join(a or 'else' for a, _ in n[1][:5]) + (' / ...' if len(n[1]) > 5 else '') + (': ' + G.tell(inside, 4) if inside else ''), deep)
                elif n[0] == 'dice': add('dice', n[2], n[3], 'dice: ' + (G.tell([d for _, b in n[1] for d in S.defines(b, words)], 6) or f'{len(n[1])} chances'), deep)
                i += 1; continue
            t = words[n].text
            if re.fullmatch(r'<\w+>', t): now[0] = t[1:-1]; add('section', n, n, t, deep); i += 1; continue
            if t.startswith('create_'):
                j = i; depth = 0; seen = False; whole = False
                while j < len(nodes):
                    w = words[nodes[j]].text if isinstance(nodes[j], int) else ''
                    if j > i and not depth and w.startswith(('create_', '<')): break
                    depth += (w == '{') - (w == '}'); seen |= w == '{'
                    if seen and not depth: whole = True; break
                    j += 1
                if whole: b = text[words[n].at:words[nodes[j]].end]; head = re.sub(r'/\*.*?\*/', ' ', b.split('{')[0], flags=re.S).split(); add('block', n, nodes[j], ' '.join(head[:2]) + (' for every player' if 'set_place_for_every_player' in b else ''), deep); i = j + 1; continue
            j = i          # a plain line
            while j + 1 < len(nodes) and isinstance(nodes[j + 1], int) and line(words[nodes[j + 1]].at) == line(words[n].at) and not words[nodes[j + 1]].text.startswith(('create_', '<')): j += 1
            add('line', n, nodes[j], ' '.join(w.text for w in words[n:nodes[j] + 1])[:60], deep); i = j + 1
    walk(nodes, 0); return out


def outline(text, sections, most=45, near=0):
    """All sections in one line each, and those that matter item by item"""
    its = items(text); out = []; total = text.count('\n') + 1; heads = [x for x in its if x['kind'] == 'section']; top = [x for x in its if not x['section']]
    groups = ([('before the first section', 1, (heads[0]['first'] if heads else total + 1) - 1, top)] if top else []) + [(h['label'], h['first'], (heads[k + 1]['first'] if k + 1 < len(heads) else total + 1) - 1, [x for x in its if h['last'] <= x['first'] and x['kind'] != 'section' and (k + 1 == len(heads) or x['first'] < heads[k + 1]['first'])]) for k, h in enumerate(heads)]
    for name, a, b, here in groups:
        out.append(f'{a}-{b} {name}: {sum(x["kind"] == "block" for x in here)} blocks, {sum(x["kind"] == "if" for x in here)} `if`')
        if name.strip('<>') in sections or name.startswith('before') and '' in sections:
            at = next((i for i, x in enumerate(here) if x['first'] >= near), len(here)) if near else len(here); a0 = max(0, min(at - most // 2, len(here) - most)); shown = here if len(here) <= most else [None] * (a0 > 0) + here[a0:a0 + most] + [None] * (a0 + most < len(here))
            out += ['  ... more ...' if x is None else "  " * (1 + x["deep"]) + (f'{x["first"]}-{x["last"]} ' if x['last'] > x['first'] else f'{x["first"]} ') + x["label"] for x in shown]
    return '\n'.join(out)


def question(wish, text, sections, show=(), uses=(), near=0):
    """What he sees. `show`: (first, last) lines to give in full, because they will change."""
    s = G.state(text); names = G.needed(text, s['names']); first = [x for x in names if x.split(' = ')[0] in uses]; rest = [x for x in names if x not in first]; names = first + rest[:max(0, 16 - len(first))]; areas = list(s['areas'].items())[-16:]; lines = text.split('\n')
    out = [f'A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: {wish}', f'The script has {len(text):,} characters in {len(lines):,} lines. What stands where:\n{outline(text, sections, near=near)}']
    if names: out.append('Names that exist: ' + ', '.join(names) + '.')
    if areas: out.append('Actor areas that are taken: ' + ', '.join(f'{a} ({o})' for a, o in areas) + '.')
    for a, b in show: out.append(f'Lines {a} to {b}:\n```rms\n' + '\n'.join(lines[a - 1:b]) + '\n```')
    out.append('Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.'); return '\n\n'.join(out)


PIECE = re.compile(r'(?:After line (\d+)|Instead of lines (\d+) to (\d+)):\s*\n+```(?:rms)?[ \t]*\n(.*?)\n?```', re.S)
def pieces(answer):
    """[(first, last, code)]; to put something after line 9 is (10, 9, code). [] when the answer broke off."""
    if answer.count('```') % 2: return []
    return [(int(n) + 1, int(n), c) if n else (int(a), int(b), c) for n, a, b, c in PIECE.findall(answer)]


def put(text, answer, known=None):
    """(the map with the pieces, faults). It is None when there is a fault: the map that stood before is then left as it was."""
    got = sorted(pieces(answer)); lines = text.split('\n'); faults = []
    if not got: return None, ['there is no piece under `After line N:` or `Instead of lines A to B:`, or its end is missing']
    its = items(text)
    for a, b, c in got:
        if a < 1 or b > len(lines) or a > b + 1: faults.append(f'the lines {a} to {b} do not exist'); continue
        cut = [x for x in its if x['first'] < a <= x['last'] or x['first'] <= b < x['last']]
        if cut: faults.append(f'line {b if a > b else a} lies inside `{cut[0]["label"]}` (lines {cut[0]["first"]} to {cut[0]["last"]})')
    faults += [f'line {a - 1} lies inside a block `{{ }}`' for a, _, _ in got if not faults and a > 1 and G.state('\n'.join(lines[:a - 1]))['inside']]
    if any(x[1] >= y[0] for x, y in zip(got, got[1:])): faults.append('two pieces want the same lines')
    if faults: return None, faults
    before = [f for a, b, c in got for f in G.chapter_faults(c, '\n'.join([*(f'#define {n}' for n in G.state(text)['names'] | {k: 1 for _, _, o in got for k in G.state(o)['names']}), f'<{(next((x["section"] for x in reversed(its) if x["last"] < a), "") or "PLAYER_SETUP")}>']), known)]
    if before: return None, before
    for a, b, c in reversed(got): lines[a - 1:b] = c.split('\n')
    new = '\n'.join(lines); count = lambda t: collections.Counter(re.sub(r'\d+', '', f.what) for f in D.examine(t) if f.kind == D.BROKEN); worse = count(new) - count(text); lost = [x for x in library.unfinished(new) if x not in library.unfinished(text)]
    if worse or lost: return None, [*worse, *lost]
    return new, []
