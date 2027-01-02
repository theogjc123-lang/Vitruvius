"""Check the structure of a Definitive Edition random map script.

Usage: python3 scripts/check_rms.py FILE.rms [...]
Reports; never changes a file. A clean report means the words, blocks and names are
recognised. It does NOT prove the map plays well: only the game can show that.

A name finding means the name is not in the tables and not defined with #const in
this file. #include and #include_drs are not opened, so a name that lives in an
included file is reported even when the map works. Command words are matched
without regard to case, as the game does.
"""
import csv, re, sys
from collections import namedtuple
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
Token = namedtuple('Token', 'text line')
GLOBAL = {'if': 1, 'elseif': 1, 'else': 0, 'endif': 0, 'start_random': 0, 'percent_chance': 1,
          'end_random': 0, '#define': 1, '#undefine': 1, '#const': 2, '#include': 1,
          '#include_drs': 1, '#includeXS': 1, '#includexs': 1}   # both spellings: check() looks in small letters


SEAL = 'Vitruvio Factum'
SIGNED = re.compile(r'/\*\s*Vitruvio Factum\s*\*/')

def unfinished(code):
    """Unclosed constructs. Required objects are style-dependent (Nomad has no starting TC)."""
    bare = re.sub(r'/\*.*?\*/', ' ', code, flags=re.S)
    out = []
    if '/*' in bare: out.append('a remark is never closed')
    if bare.count('{') != bare.count('}'): out.append('a block is never closed')
    count = lambda w: len(re.findall(rf'(?<![\w#]){w}\b', bare))
    if count('if') != count('endif'): out.append('an if is never closed')
    if count('start_random') != count('end_random'): out.append('a start_random is never closed')

    # style detection
    nomad = bool(re.search(r'\bnomad\b|\bset_nomad\b|\bNOMAD\b', bare, re.I))
    has_tc = bool(re.search(r'\bcreate_object\s+TOWN_CENTER\b', bare))

    here = {}
    for name, inside in re.findall(r'<(\w+)>([^<]*)', bare):
        here[name] = here.get(name, '') + inside

    # always expect land
    if 'LAND_GENERATION' in here and not re.search(r'\bbase_terrain\b|\bcreate_(?:player_lands|land)\b', here['LAND_GENERATION']):
        out.append('the land is missing')
    # woods/ground optional on pure water or snow maps; only flag if section present and empty of create_terrain when other land exists
    if 'TERRAIN_GENERATION' in here and 'LAND_GENERATION' in here and not re.search(r'\bcreate_terrain\b', here['TERRAIN_GENERATION']) and not nomad:
        out.append('the woods and the ground are missing')

    # objects: only demand TC/villagers when the map is not Nomad and claims to place starting units
    if 'OBJECTS_GENERATION' in here and not nomad and not has_tc:
        # soft: do not hard-fail; many custom maps place TC via other means or none
        pass
    return out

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
        table.setdefault(r['name'].lower(), []).append(r)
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
    return {n.lower() for n in names if n}


def is_number(s):
    return bool(re.fullmatch(r'[-+]?\d+(\.\d+)?|rnd\([^()\s]+,[^()\s]+\)|\(.*\)', s))


def check(text, commands=None, names=None):
    commands = commands or load_commands(); names = names or load_names()
    toks, unclosed = tokenise(text)
    found = []
    say = lambda level, line, msg: found.append((level, line, msg))
    if unclosed: say('error', unclosed, 'comment opened here is never closed')
    local = {toks[i + 1].text.lower() for i, t in enumerate(toks[:-1]) if t.text.lower() in ('#const', 'create_object_group')}          # a group of objects gets a name too
    stack, section, command, block, i = [], None, None, None, 0
    while i < len(toks):
        w, line = toks[i]; i += 1
        if re.fullmatch(r'<[A-Z_]+>', w, flags=re.I):
            if block: say('error', line, f'{w} starts inside an open {{ block'); block = None
            section, command = w[1:-1].upper(), None; continue
        if w == '{':
            if block: say('error', line, 'a { block opens inside another')
            if not command: say('error', line, '{ without a command before it')
            block = command or '?'; continue
        if w == '}':
            if not block: say('error', line, '} without a matching {')
            block = None; continue
        key = w.lower()
        if key in GLOBAL:
            if key in ('if', 'start_random'): stack.append((key, line))
            elif key in ('elseif', 'else', 'endif') and (not stack or stack[-1][0] != 'if'):
                say('error', line, f'{w} without a matching if')
            elif key in ('percent_chance', 'end_random') and (not stack or stack[-1][0] != 'start_random'):
                say('error', line, f'{w} without a matching start_random')
            if key in ('endif', 'end_random') and stack: stack.pop()
            i += GLOBAL[key]; continue
        if key in ('set_loose', 'set_tight') and i < len(toks) and toks[i].text.lower() == 'grouping':
            say('error', line, f'{w} grouping is two words; the command is {key}_grouping')
            i += 1
            continue
        if w.isupper() and len(w) > 1 and key in commands:
            if key not in local and key not in names:
                say('name', line, f'{w} is not a name this check knows')
            else:
                say('misplaced', line, f'{w} where a command was expected')
            continue
        rows = commands.get(key)
        if not rows:
            say('unknown', line, w); continue
        inside = [r for r in rows if r['kind'] == 'attribute' and block in r['belongs_to'].split()]
        outside = [r for r in rows if r['kind'] == 'command' and r['section'] == section]
        row = (inside or [None])[0] if block else (outside or [None])[0]
        if not row:
            say('misplaced', line, f'{w} in {block or section}'); row = rows[0]
        if not block: command = key
        types = row['arguments'].split()
        required = len(types) - int(row['optional_arguments'])
        for k, kind in enumerate(types):
            if i >= len(toks):
                if k < required: say('argument', line, f'{w} has {k} of {len(types)} arguments')
                break
            nxt = toks[i].text
            if nxt in '{}' or nxt.startswith('<') or nxt.lower() in GLOBAL or (nxt.lower() in commands and not nxt.isupper()):
                if k < required: say('argument', line, f'{w} has {k} of {len(types)} arguments')
                break
            v = toks[i].text; i += 1
            if not is_number(v) and v.lower() not in local and v.lower() not in names:
                say('name', line, f'{v} (used by {w}) is not a name this check knows')
    if block: say('error', toks[-1].line, 'a { block is never closed')
    for w, line in stack: say('error', line, f'{w} is never closed')
    # GOLDEN RULE: no truncation. An unfinished map is worse than any other fault.
    if '<OBJECTS_GENERATION>' in text or '<LAND_GENERATION>' in text:
        for msg in unfinished(text):
            say('truncation', 1, 'GOLDEN RULE broken — ' + msg + '. Write the whole script again, to the last line.')
        if not re.search(SIGNED.pattern + r'\s*\Z', text):
            say('truncation', 1, f'GOLDEN RULE broken — missing signature. Last line must be /* {SEAL} */')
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
