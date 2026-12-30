"""Sort the earlier VitruviusAI.jsonl by checking each answer against the reference tables.

Usage: python3 scripts/sort_old_training.py OLD.jsonl SCENARIO_PARSER_SOURCE_DIR OUT_DIR SCRIPT_DIR [...]
The old file is only read. Writes to OUT_DIR:
  keep.jsonl       at least one check applied and none found a fault (not proof that all is true)
  repair.jsonl     a specific fault was found; see report.csv
  discard.jsonl    exact repeats, or built on functions/commands that do not exist
  unchecked.jsonl  nothing here can check it yet
  copied.jsonl     the answer is mostly a file by somebody else, found in SCRIPT_DIRs
  report.csv       every line: where it went, which checks ran, and why
"""
import ast, collections, csv, json, multiprocessing, re, sys, warnings
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_rms as chk
warnings.simplefilter('ignore')

rows = chk.table_rows
CMD, NAMES = chk.load_commands(), chk.load_names()
XC = {r['name']: r for r in rows('knowledge/xs/constants.csv')}
XF = {r['name']: int(r['max_arguments']) for r in rows('knowledge/xs/functions.csv')}
SN = {r['name']: r for r in rows('knowledge/ai/strategic_numbers.csv')}
PER = {r['command'] for r in rows('knowledge/ai/commands.csv')} | {'defrule', 'defconst', 'and', 'or', 'not', 'nand', 'nor', 'xor', 'xnor', 'load', 'load-random', 'include', 'true', 'false'}
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
squash = lambda s: re.sub(r'\s+', ' ', s).strip()


def id_table(path, col='name'):
    t = collections.defaultdict(set)
    for r in rows(path):
        if r.get('game_mode', 'standard') == 'standard': t[norm(r[col])].add(r['id'])
    return t


TECH, UNIT = id_table('knowledge/technologies/technologies.csv'), id_table('knowledge/units/objects.csv')
for r in rows('knowledge/rms/object_constants.csv'): UNIT[norm(r['constant'])].add(r['id'])


OBJ = collections.defaultdict(set)
for r in rows('knowledge/units/objects.csv'):
    if r['game_mode'] == 'standard' and 'DE' in r['versions'].split(): OBJ[r['id']].add(r['name'])


def check_object_ids(code, bad):
    """int GUARD_TOWER_ID = 88; must agree with the object table."""
    for name, v in re.findall(r'\bint (\w+?)_ID = (\d+)', code):
        if re.search(r'TERRAIN|TECH|RESEARCH|TRIGGER|VARIABLE|GOAL|ARRAY|PLAYER|SOUND|GRAPHIC|EFFECT|CIV', name): continue
        real = OBJ.get(v); words = set(name.lower().split('_'))
        if not real: bad.append(f'{name}_ID = {v}: that object ID is not in the DE table')
        elif not any(words & set(re.findall('[a-z]+', x.lower())) for x in real): bad.append(f'{name}_ID = {v}: in DE that is {"/".join(sorted(real))}')


def split_args(code, i):
    """Arguments of the call whose '(' is at i, or None if it never closes."""
    depth, args, cur, quote = 0, [], '', False
    for ch in code[i:i + 3000]:
        if ch == '"': quote = not quote
        if not quote:
            if ch == '(':
                depth += 1
                if depth == 1: continue
            elif ch == ')':
                depth -= 1
                if not depth: return args + [cur.strip()] if cur.strip() or args else []
            elif ch == ',' and depth == 1: args.append(cur.strip()); cur = ''; continue
        cur += ch
    return None


def blocks(text):
    """[(language, code)], from fences, or else the part of the text that looks like code."""
    f = re.findall(r'```(\w*)[^\n]*\n(.*?)(?:```|\Z)', text, re.S)
    if f: return [(l.lower(), c) for l, c in f]
    m = re.search(r'^\s*(#(define|const|include)|<[A-Z_]+>|/\*|//|\(def|;|create_|if [A-Z]|start_random|void |int |extern |rule |xs[A-Z])', text, re.M)
    return [('', text[m.start():])] if m else []


def strip(code): return re.sub(r'//[^\n]*', '', re.sub(r'/\*.*?(\*/|\Z)', '', code, flags=re.S))


def check_xs(code, bad, dead, answer):
    code = strip(code); own = set(re.findall(r'\b(?:void|int|float|bool|string|vector|rule)\s+(\w+)', answer))   # defined anywhere in the answer
    for m in re.finditer(r'\b(xs[A-Z]\w*)\s*\(', code):
        n = m[1]
        if n in own: continue
        if n not in XF: dead.append(f'XS function {n} does not exist'); continue
        a = split_args(code, m.end() - 1)
        if a is None: bad.append(f'{n}( is never closed'); continue
        if len(a) > XF[n]: bad.append(f'{n} given {len(a)} arguments, takes at most {XF[n]}')
        if n == 'xsEffectAmount' and len(a) >= 3:
            k = [XC.get(x, {}).get('kind') for x in a]
            if a[0] in XC and k[0] != 'effect': bad.append(f'xsEffectAmount: {a[0]} is not an effect')
            if k[1] == 'object_attribute': bad.append(f'xsEffectAmount: second argument should be the unit, not {a[1]}')
            if a[0] in XC and XC[a[0]]['works'] == 'no': bad.append(f'{a[0]} no longer works in DE')
    for n in set(re.findall(r'\bc[A-Z][A-Za-z]\w+\b', code)) - own - set(XC): bad.append(f'constant {n} is neither in the game nor defined here')


def check_definitions(q, a, bad):
    n = 0
    for name, v in re.findall(r'extern const int (c[A-Z]\w+) = (-?\d+)', a) + re.findall(r'Constant: (c[A-Z]\w+)\. Value: (-?\d+)', q):
        n += 1
        if name not in XC: bad.append(f'constant {name} does not exist')
        elif XC[name]['value'] != v: bad.append(f'{name} is {XC[name]["value"]}, not {v}')
    m = re.search(r'Strategic Number: (sn-[\w-]+)\. ID: (\d+)\..*?Default: (-?\d+)', q)
    if m:
        n += 1; r = SN.get(m[1])
        if not r: bad.append(f'{m[1]} is not a known strategic number')
        else:
            if r['id'] != m[2]: bad.append(f'{m[1]} has ID {r["id"]}, not {m[2]}')
            if r['default'] != m[3]: bad.append(f'{m[1]} has default {r["default"]}, not {m[3]}')
            if r['effective'] == '0' and not re.search(r'no effect|AoE1 only|obsolete|ineffective', a, re.I): bad.append(f'{m[1]} has no effect in DE, and the answer does not say so')
    table = TECH if re.search(r'\btech(nology|nologies)?\b.*\bIDs?\b', q, re.I) else UNIT if re.search(r'\b(unit|building|object)s?\b.*\bIDs?\b', q, re.I) else None
    if table:
        for name, v in re.findall(r'\b([A-Z][A-Z_]{3,})\s*=\s*(\d+)', a):
            ids = table.get(norm(name)) or table.get(norm(re.sub(r'_(ID|TECH)$', '', name)))
            if ids:
                n += 1
                if v not in ids: bad.append(f'{name} is {"/".join(sorted(ids))}, not {v}')
    return n


def check_per(code, bad, dead):
    code = re.sub(r';[^\n]*', '', code); code = re.sub(r'"[^"]*"', '""', code)
    for w in sorted(set(re.findall(r'\(\s*([a-z][\w-]*)', code)) - PER):
        if not re.search(r'\d$', w): dead.append(f'AI command {w} does not exist')
    own = set(re.findall(r'\(defconst\s+(\S+)', code))
    for w in sorted(set(re.findall(r'\bsn-[\w-]+', code)) - set(SN) - own): bad.append(f'{w} is not a known strategic number')
    if code.count('(') != code.count(')'): bad.append(f'{code.count("(")} "(" but {code.count(")")} ")"')


def check_map(code, bad, dead):
    for level, line, msg in chk.check(code, CMD, NAMES):
        if level == 'name' or (level == 'misplaced' and msg.endswith(' in None')): continue
        if level == 'unknown':
            if re.fullmatch(r'#?[a-z]+(_[a-z]+)+|#[a-z]+', msg): dead.append(f'map command {msg} does not exist')
            else: bad.append(f'map script contains a stray "{msg[:30]}"')
        else: bad.append(f'map script: {msg}')


def library(folder):
    names = {p.stem for p in Path(folder).rglob('*')}
    for p in Path(folder).rglob('*.py'):
        t = p.read_text(encoding='utf-8', errors='replace'); names.update(re.findall(r'[A-Za-z_]\w*', t))
    return names


def check_python(code, lib, bad, dead):
    """True if library names could be checked; parsing alone proves little."""
    try: tree = ast.parse(code)
    except SyntaxError as e: bad.append(f'Python does not parse: {e.msg}'); return True
    if 'AoE2ScenarioParser' not in code and not re.search(r'(trigger|unit|map|player|variable)_manager\.', code): return False
    for x in ast.walk(tree):
        if isinstance(x, ast.Attribute):
            base = x.value
            root = base.attr if isinstance(base, ast.Attribute) else base.id if isinstance(base, ast.Name) else ''
            if (root.endswith('_manager') or root in ('new_effect', 'new_condition', 'scenario', 'AoE2DEScenario')) and x.attr not in lib:
                dead.append(f'AoE2ScenarioParser has no {root}.{x.attr}')
        elif isinstance(x, ast.ImportFrom) and (x.module or '').startswith('AoE2ScenarioParser'):
            for part in x.module.split('.')[1:] + [n.name for n in x.names]:
                if part != '*' and part not in lib: dead.append(f'AoE2ScenarioParser has no {part}')
    return True


def recover(s):
    """Rebuild lines whose inner quotation marks were not escaped. Returns [(question, answer)]."""
    try:
        out, i, dec = [], 0, json.JSONDecoder()
        while i < len(s):
            d, i = dec.raw_decode(s, i); out.append(pair(d))
            while i < len(s) and s[i] in ' \r\n,' or s[i:i + 2] == '\\n': i += 1 if s[i] != '\\' else 2
        return out
    except (ValueError, KeyError): pass
    m = re.fullmatch(r'\s*\{"contents": \[\{"role": "user", "parts": \[\{"text": "(.*?)\\?"\}\]\}, \{"role": "model", "parts": \[\{"text": "(.*)"\}\]\}\]\}\s*', s, re.S)
    if not m or '"role": "user"' in m[2]: return None
    try: return [tuple(json.loads('"' + re.sub(r'(?<!\\)((?:\\\\)*)"', r'\1\\"', g) + '"') for g in m.groups())]
    except ValueError: return None


def pair(d): return d['contents'][0]['parts'][0]['text'], d['contents'][-1]['parts'][0]['text']


def probes_of(a):
    code = max((c for _, c in blocks(a)), key=len, default='')
    if len(code) <= 1500 or len(code) <= .7 * len(a): return []
    s = squash(code); return [p for p in (s[int(len(s) * f):][:160] for f in (.1, .3, .5, .7, .9)) if len(p) > 80]


def in_corpus(p): return p in CORPUS


KNOWN_WRONG = {      # words from an old answer -> what a test or reference showed
    'PER format is version-dependent binary': 'says .per files are binary; they are plain text',
    '# Save as current version': 'saving with the library keeps the old scenario version; tested',
    '-soxr_precision 20': 'FFmpeg refuses this command; tested',
    'Opacity: uint32': 'SLD header has two other fields before this one; see openage sld-files.md'}


def judge(q, a, seen, lib, copied):
    bad, dead, ran = [], [], []
    key = squash(q + a)
    if key in seen: return 'discard', ['repeat'], [f'repeats line {seen[key]}']
    if '\ufffd' in q + a: ran.append('encoding'); bad.append('damaged characters')
    bl = blocks(a)
    hit = sum(p in copied for p in probes_of(a))
    if hit >= 3: return 'copied', ['copied file'], [f'{hit} of 5 samples match a file in the collection']
    if check_definitions(q, a, bad): ran.append('values')
    for lang, c in bl:
        if lang in ('python', 'py'): ran += ['python library'] * check_python(c, lib, bad, dead)
        elif lang in ('per', 'lisp') or (lang in ('', 'text') and re.search(r'\(def(rule|const)', c)): ran.append('ai'); check_per(c, bad, dead)
        elif lang in ('rms', '') and re.search(r'<[A-Z_]+_(GENERATION|SETUP)>|\bcreate_(object|terrain|land|player_lands|elevation)\b', strip(c)) and not re.search(r'\b(void|int) \w+\(', c): ran.append('map'); check_map(c, bad, dead)
        elif lang in ('xs', '') and re.search(r'\bxs[A-Z]\w+\s*\(|\bc[A-Z][a-z]\w+', strip(c)): ran.append('xs'); check_xs(c, bad, dead, a); check_object_ids(c, bad)
    for words, reason in KNOWN_WRONG.items():
        if words in a: ran.append('tested claim'); bad.append(reason)
    if a.count('```') % 2: ran.append('complete'); bad.append('code block is never closed: the answer is cut off')
    if 'map' in ran and re.search(r'land_position|_border\b', a) and re.search(r'\b(north|south|east|west)(ern)?\b|latitude', q + a, re.I):
        bad.append('links compass directions to positions: 0 0 is the west corner, 99 0 north, 99 99 east, 0 99 south; check by hand')
    if 'ai' in ran and 'not symbols' in a: bad.append('says >= is refused, but the parameter table lists symbols such as >= for UserPatch and DE')
    ran = list(dict.fromkeys(ran)); why = list(dict.fromkeys(dead + bad))
    return ('discard' if dead else 'repair' if bad else 'keep' if ran else 'unchecked'), ran, why


if __name__ == '__main__':
    old, LIB, out = sys.argv[1], sys.argv[2], Path(sys.argv[3]); out.mkdir(parents=True, exist_ok=True)
    lib = library(LIB)
    files = {}                                   # each distinct file once: the collection has many copies
    for d in sys.argv[4:]:
        for p in Path(d).rglob('*'):
            if p.is_file() and p.suffix.lower() in ('.rms', '.xs', '.per', '.inc', '.py', '.cpp', '.h', '.hpp', '.md'):
                b = p.read_bytes(); files[hash(b)] = b
    CORPUS = ' '.join(squash(b.decode('utf-8', 'replace')) for b in files.values())
    lines = []
    for n, raw in enumerate(open(old, encoding='utf-8', errors='replace').read().split('\n'), 1):
        if not raw.strip(): continue
        try: lines.append((n, raw, '', [pair(json.loads(raw))]))
        except ValueError: lines.append((n, raw, 'yes', recover(raw)))
    probes = sorted({p for _, _, _, items in lines for _, a in items or [] for p in probes_of(a)})
    with multiprocessing.get_context('fork').Pool() as pool:
        copied = {p for p, found in zip(probes, pool.imap(in_corpus, probes, 8)) if found}
    seen, groups, report = {}, collections.defaultdict(list), []
    for n, raw, fixed, items in lines:
        if items is None: report.append((n, 'unreadable', '', 'no', 'could not be rebuilt', raw[60:160])); continue
        for q, a in items:
            g, ran, why = judge(q, a, seen, lib, copied); seen.setdefault(squash(q + a), n)
            groups[g].append(json.dumps({'contents': [{'role': 'user', 'parts': [{'text': q}]}, {'role': 'model', 'parts': [{'text': a}]}]}, ensure_ascii=False))
            report.append((n, g, ', '.join(ran), fixed, '; '.join(why[:6]), q[:100].replace('\n', ' ')))
    for g in ('keep', 'repair', 'discard', 'unchecked', 'copied'): (out / f'{g}.jsonl').write_text(''.join(x + '\n' for x in groups[g]), encoding='utf-8')
    with open(out / 'report.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['old_line', 'result', 'checks_run', 'rebuilt', 'reason', 'question']); w.writerows(report)
    print(collections.Counter(r[1] for r in report), 'rebuilt', sum(r[3] == 'yes' for r in report))
