"""Check the structure of a Definitive Edition random map script.

Usage: python3 scripts/check_rms.py FILE.rms [...]
Reports; never changes a file. A clean report means the words, blocks and names are
recognised. It does NOT prove the map plays well: only the game can show that.
"""
import csv, re, sys
from collections import namedtuple
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
Token = namedtuple('Token', 'text line')
GLOBAL = {'if': 1, 'elseif': 1, 'else': 0, 'endif': 0, 'start_random': 0, 'percent_chance': 1,
          'end_random': 0, '#define': 1, '#undefine': 1, '#const': 2, '#include': 1,
          '#include_drs': 1, '#includeXS': 1}


def tokenise(text):
    """Split into words, dropping /* comments */. Returns (tokens, line of an unclosed comment)."""
    out, depth, opened = [], 0, None
    for n, line in enumerate(text.splitlines(), 1):
        for w in line.split():
            if w == '/*' or (w.startswith('/*') and not depth):
                if w.endswith('*/') and len(w) > 3: continue
                if not depth: opened = n
                depth = 1
            elif depth:
                if w.endswith('*/'): depth = 0
            else: out.append(Token(w, n))
    # join a maths expression, e.g. ( A + 1 ), into one value
    joined, i = [], 0
    while i < len(out):
        t = out[i]
        if t.text.startswith('('):
            words = [t.text]
            while ')' not in words[-1] and i + 1 < len(out) and len(words) < 60:
                i += 1; words.append(out[i].text)
            t = Token(' '.join(words), t.line)
        joined.append(t); i += 1
    return joined, opened if depth else None


def table_rows(name):
    with open(ROOT / name, encoding='utf-8') as f: return list(csv.DictReader(f))


def load_commands():
    table = {}
    for r in table_rows('knowledge/rms/de_commands.csv'):
        table.setdefault(r['name'], []).append(r)
    return table


def load_names():
    names = set()
    for r in table_rows('knowledge/rms/object_constants.csv'):
        names.add(r[next(iter(r))])
    for r in table_rows('knowledge/rms/de_constants.csv'):
        names.add(r['name'])
    for f in ('knowledge/terrain/terrains.csv', 'knowledge/rms/userpatch_constants.csv'):
        for r in table_rows(f):
            for v in r.values():
                names.update(re.findall(r'\b[A-Z][A-Z0-9_]{2,}\b', v or ''))
    return names


def is_number(s):
    return bool(re.fullmatch(r'[-+]?\d+(\.\d+)?|rnd\([^()\s]+,[^()\s]+\)|\(.*\)', s))


def check(text, commands=None, names=None):
    commands = commands or load_commands(); names = names or load_names()
    toks, unclosed = tokenise(text)
    found = []
    say = lambda level, line, msg: found.append((level, line, msg))
    if unclosed: say('error', unclosed, 'comment opened here is never closed')
    local = {toks[i + 1].text for i, t in enumerate(toks[:-1]) if t.text == '#const'}
    stack, section, command, block, i = [], None, None, None, 0
    while i < len(toks):
        w, line = toks[i]; i += 1
        if re.fullmatch(r'<[A-Z_]+>', w):
            if block: say('error', line, f'{w} starts inside an open {{ block'); block = None
            section, command = w[1:-1], None; continue
        if w == '{':
            if block: say('error', line, 'a { block opens inside another')
            if not command: say('error', line, '{ without a command before it')
            block = command or '?'; continue
        if w == '}':
            if not block: say('error', line, '} without a matching {')
            block = None; continue
        if w in GLOBAL:
            if w in ('if', 'start_random'): stack.append((w, line))
            elif w in ('elseif', 'else', 'endif') and (not stack or stack[-1][0] != 'if'):
                say('error', line, f'{w} without a matching if')
            elif w in ('percent_chance', 'end_random') and (not stack or stack[-1][0] != 'start_random'):
                say('error', line, f'{w} without a matching start_random')
            if w in ('endif', 'end_random') and stack: stack.pop()
            i += GLOBAL[w]; continue
        rows = commands.get(w)
        if not rows:
            say('unknown', line, w); continue
        inside = [r for r in rows if r['kind'] == 'attribute' and block in r['belongs_to'].split()]
        outside = [r for r in rows if r['kind'] == 'command' and r['section'] == section]
        row = (inside or [None])[0] if block else (outside or [None])[0]
        if not row:
            say('misplaced', line, f'{w} in {block or section}'); row = rows[0]
        if not block: command = w
        types = row['arguments'].split()
        required = len(types) - int(row['optional_arguments'])
        for k, kind in enumerate(types):
            if i >= len(toks) or toks[i].text in commands or toks[i].text in GLOBAL or toks[i].text in '{}':
                if k < required: say('argument', line, f'{w} has {k} of {len(types)} arguments')
                break
            v = toks[i].text; i += 1
            if not is_number(v) and v not in local and v not in names:
                say('name', line, f'{v} (used by {w}) is not a name this check knows')
    if block: say('error', toks[-1].line, 'a { block is never closed')
    for w, line in stack: say('error', line, f'{w} is never closed')
    return found


if __name__ == '__main__':
    bad = 0
    for p in sys.argv[1:]:
        f = check(Path(p).read_text(encoding='utf-8', errors='replace'))
        bad += bool(f)
        print(f'{p}: {len(f)} finding(s)')
        for level, line, msg in f[:40]: print(f'  line {line}: [{level}] {msg}')
        if len(f) > 40: print(f'  ... and {len(f) - 40} more')
    sys.exit(bad > 0)
