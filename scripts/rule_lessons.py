"""Real rules of real AIs: read them, write them, change them, mend them. Writes next_class/rules_v1.jsonl, its _sources.csv and next_class/exam_rules.jsonl.

    python3 scripts/rule_lessons.py FOLDER          # the folder that holds the repositories aoe2-ai and AoE2DE_AIBuilder
    python3 scripts/rule_lessons.py mark answers.jsonl

Sources: https://github.com/darkeclipz/aoe2-ai (Barbarian by II2N/TheMax, The Horde by Archon, the Training AIs by BearTheGreat, Kaia by darkeclipz) and https://github.com/JackkelDragon/AoE2DE_AIBuilder (MIT, libraries by Jan1302).
Only single rules are quoted, set in one clean form. Each passes check_per.py, and its words are made by rule_words.py from the reference."""
import collections, csv, json, random, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / 'scripts')]
import check_per as P, rule_words as W
OUT = ROOT / 'next_class'; fence = lambda c: f'```per\n{c.strip()}\n```'; FENCE = re.compile(r'```\w*\n(.*?)```', re.S)
FROM = {'Barbarian': 'Barbarian by II2N/TheMax', 'horde': 'The Horde by Archon', 'Training': 'Training AIs by BearTheGreat', 'kaia': 'Kaia by darkeclipz', 'AIBuilder': 'AI Builder libraries by Jan1302 and JackkelDragon'}
IGNORED = {r['name'] for r in P.table('knowledge/ai/de_ignored.csv')}


def cut(text):
    """Every rule of a file, with strings and remarks minded"""
    out, end = [], 0
    for m in re.finditer(r'^[ \t]*\(defrule\b', text, re.M):
        if m.start() < end: continue
        k = text.index('(', m.start()); start = k; deep = 0; quoted = False
        while k < len(text):
            c = text[k]
            if quoted: quoted = c != '"'
            elif c == '"': quoted = True
            elif c == ';':
                k = text.find('\n', k)
                if k < 0: break
                continue
            elif c == '(': deep += 1
            elif c == ')':
                deep -= 1
                if not deep: out.append(text[start:k + 1]); end = k + 1; break
            k += 1
    return out


def words_of(x): return [w for y in x for w in (words_of(y) if isinstance(y, list) else [y])]
def strange(x):
    """Names that the game does not know: the author has defined them, so a question has to name them"""
    return list(dict.fromkeys(w for w in words_of(x[1:]) if re.fullmatch(r'[A-Za-z][\w-]*', w) and w not in P.words() and w not in P.OWN and w not in P.numbers() and w not in P.commands() and w not in P.LOGIC and w not in W.WHO and not P.COMPARE.fullmatch(w) and w not in W.AGES))
def plain(x): return [plain(y) if isinstance(y, list) else str(y) for y in x]
def work(task):
    path, name = task; out = []
    for raw in cut(Path(path).read_text(encoding='latin-1').replace('\r\n', '\n')):
        root, bad = P.tree(raw)
        if bad or len(root) != 1 or '=>' not in root[0]: continue
        x = plain(root[0]); code = W.write(x)
        try: when, then = W.tell(x)
        except (W.Untold, TypeError, KeyError, ValueError): continue
        if P.faults(code, loose=True) or set(words_of(x)) & IGNORED or not all(ord(c) < 127 for c in code): continue
        if not 2 <= len(when) + len(then) <= 16 or len(code) > 1100 or re.search(r'(?i)fuck|shit|noob|idiot|stupid|suck|damn|gay', code): continue
        out.append((name, x, code, when, then))
    return out


def shape(x): return ' '.join('#' if re.fullmatch(r'-?\d+|"[^"]*"', w) else 'own' if w in set(strange(x)) else w for w in words_of(x))
def gather(folder):
    files = [(str(f), next(v for k, v in FROM.items() if k in str(f))) for f in sorted(Path(folder).glob('*/**/*.per'), key=lambda f: -f.stat().st_size) if any(k in str(f) for k in FROM)]
    with ProcessPoolExecutor(4) as pool: rules = [r for rs in pool.map(work, files) for r in rs]
    rng = random.Random(21); rng.shuffle(rules); rules.sort(key=lambda r: r[0].startswith(('Barb', 'The H'))); seen = set(); kin = collections.Counter(); out = []          # the small teaching AIs come first
    for r in rules:
        s = shape(r[1]); k = ' '.join(sorted({y[0] for y in r[1][1:] if isinstance(y, list)}))
        if s in seen or kin[k] >= 5 or r[0].startswith('Barb') and (kin['Barbarian'] >= 1200 or len(r[3]) + len(r[4]) > 9 or 'temp' in r[2] or re.search(r'(?<!sn-)\b\d{5}', r[2])): continue
        seen.add(s); kin[k] += 1; kin['Barbarian'] += r[0].startswith('Barb'); out.append(r)
    return rules, out


def given(x): n = strange(x); return f'\n\nAlready defined in my file: {", ".join(f"`{w}`" for w in n)}.' if n else ''
def lines(when, then): return 'When all of this is true:\n\n' + '\n'.join(when) + '\n\nthen:\n\n' + '\n'.join(then)
ASK = ['Write me one rule for my AI script.', 'I need a rule for my `.per` file.', 'One AI rule, please, for Definitive Edition.', 'Can you put this into an AI rule?']
READ = ['What does this rule do?', 'I found this rule in an AI script. Tell me in plain words what it does.', 'Explain this AI rule to me, line by line but without jargon.', 'hey what is this rule for']


def write_lesson(r, rng): _, x, code, when, then = r; return f'{rng.choice(ASK)} {lines(when, then)}{given(x)}', fence(code) + ('\n\nIt works once and then switches itself off.' if ['disable-self'] in x else '\n\nIt is asked again in every pass, for nothing in it switches it off.')
def read_lesson(r, rng):
    _, x, code, when, then = r; n = strange(x); tail = f'\n\n{", ".join(f"`{w}`" for w in n[:6])}{" and the others like them" if len(n) > 6 else ""}: {"this name is" if len(n) == 1 else "these names are"} not the game\'s own. The author must have defined {"it" if len(n) == 1 else "them"} elsewhere with `defconst`, so look there for the meaning.' if n else ''
    return f'{rng.choice(READ)}\n\n{fence(code)}', lines(when, then) + tail


def change_lesson(r, rng):
    """One wish and the rule with just that changed"""
    _, x, code, when, then = r; i = x.index('=>'); facts, deeds = x[1:i], x[i + 1:]; names = {y[0] for y in x[1:] if isinstance(y, list)}; ways = []
    for k, y in enumerate(facts):
        if y[0] in ('unit-type-count-total', 'building-type-count-total', 'unit-type-count', 'food-amount', 'wood-amount', 'gold-amount', 'stone-amount', 'game-time', 'civilian-population', 'military-population', 'soldier-count') and y[-1].isdigit() and int(y[-1]) > 1:
            n = int(y[-1]); new = rng.choice([v for v in (n + 2, n + 5, n - 1, n * 2) if v != n]) if n < 40 else rng.choice([n + 50, n + 100, n * 2]); z = y[:-1] + [str(new)]; old = ''.join(W.fact(y)).strip('- '); ways.append((f'Change one thing: it should ask whether {W.fact(z)[0].strip("- ")}.', facts[:k] + [z] + facts[k + 1:], deeds, f'The condition was "{old}". Only its number has changed, from {n} to {new}.'))
    if 'disable-self' not in names and not {'train', 'build', 'true', 'up-jump-rule'} & names: ways.append(('It should work only once in the whole game.', facts, deeds + [['disable-self']], '`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.'))
    if not {'current-age', 'true', 'starting-age', 'up-jump-rule'} & names: a = rng.choice(['feudal-age', 'castle-age', 'imperial-age']); ways.append((f'This rule must wait until I am in {W.AGES[a]}.', [['current-age', '>=', a]] + facts, deeds, f'`(current-age >= {a})` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.'))
    if not [n for n in names if n.startswith('chat')] and 'up-jump-rule' not in names: what = {'train': 'training', 'build': 'building', 'research': 'researching', 'attack-now': 'attack'}.get(deeds[0][0], 'rule worked'); ways.append(('I want to see on my screen when this rule works, but the other players must not see it.', facts, deeds + [['chat-local-to-self', f'"{what}"']], '`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.'))
    if 'enable-timer' in names:
        k = next(k for k, y in enumerate(deeds) if y[0] == 'enable-timer')
        if deeds[k][2].isdigit(): v = str(max(5, int(deeds[k][2]) * 2)); ways.append((f'The timer should run {W.clock(v)}.', facts, deeds[:k] + [deeds[k][:2] + [v]] + deeds[k + 1:], f'The second number of `enable-timer` counts seconds of the game. It was {deeds[k][2]}.'))
    rng.shuffle(ways)
    for wish, f, d, why in ways:
        new = W.write(['defrule'] + f + ['=>'] + d)
        if not P.faults(new, loose=True): return f'{wish}\n\n{fence(code)}', f'{fence(new)}\n\n{why}'


def mend_lesson(r, rng):
    """One real kind of slip, and only if the checker sees it"""
    _, x, code, *_ = r; ways = []; cans = re.findall(r'^\t\(can-(?:train|build|research) [^()]+\)\n', code, re.M)
    if len(cans) == 1 and code.count('(can-') == 1 and x.index('=>') > 2: ways.append((code.replace(cans[0], ''), f'It gives the order without asking whether it can be obeyed. `{cans[0].strip()}` belongs among the conditions: it asks for the price, the age and the building at once.'))
    ways.append((code[:-2], 'The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.')); ways.append((code.replace('\n=>\n', '\n'), 'The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.'))
    sn = re.findall(r'\bsn-[\w-]+', code)
    if sn: n = sn[0]; bad = n.replace('percentage', 'percent') if 'percentage' in n else n.replace('maximum', 'max') if 'maximum' in n else n.replace('-', '_', 2).replace('_', '-', 1); ways.append((code.replace(n, bad), f'`{bad}` is not a strategic number. It is called `{n}`.')) if bad != n else None
    m = re.search(r'\(((?:unit|building)-type-count-total|current-age|game-time|food-amount|wood-amount|gold-amount) ([^()]*?)(>=|<=|==|<|>) ([^()]+)\)', code)
    if m: ways.append((code.replace(m[0], f'({m[1]} {m[2]}{m[4]})', 1), f'`{m[1]}` lacks its comparison. It has to say how it compares: `{m[0]}`.', ' It should ask whether ' + W.fact(P.tree(m[0])[0][0])[0].strip('- ') + '.'))
    rng.shuffle(ways); ways.sort(key=lambda w: w[1].startswith(('The last', 'The arrow')) and rng.random() < .7)
    for bad, why, *more in ways:
        if P.faults(bad, loose=True): return f'{rng.choice(["This rule breaks my AI. What is wrong?", "My AI script will not load since I added this rule.", "Find the mistake in this rule, please."])}{"".join(more)}\n\n{fence(bad)}', f'{why}\n\n{fence(code)}\n\nI have read it, not run it.'


MAKE = {'write': write_lesson, 'read': read_lesson, 'change': change_lesson, 'mend': mend_lesson}
def key(x):
    """What a rule says, whatever the order of its conditions; > 4 and >= 5 stay different words for the same thing and are made one"""
    def even(y):
        if not isinstance(y, list): return y
        z = [W.SIGN.get(w, w) if isinstance(w, str) else even(w) for w in y]
        for a, b, d in (('>', '>=', 1), ('<', '<=', -1)):
            if len(z) > 2 and z[-2] in (a, 'c:' + a) and isinstance(z[-1], str) and z[-1].isdigit(): z[-2], z[-1] = z[-2].replace(a, b), str(int(z[-1]) + d)
        return [z[0]] + sorted(z[1:], key=str) if z[0] in P.LOGIC else z
    i = x.index('=>'); return sorted(map(str, map(even, x[1:i]))), [str(even(y)) for y in x[i + 1:]]
def mark(answers, tasks=None):
    """Three marks: one sound rule; the right conditions; the right actions in their order"""
    out = {}
    for t in tasks or [json.loads(l) for l in (OUT / 'exam_rules.jsonl').read_text(encoding='utf-8').splitlines()]:
        m = FENCE.search(answers.get(t['id'], '')); root, bad = P.tree(m[1]) if m else ([], ['nothing']); right = P.tree(FENCE.search(t['model_answer'])[1])[0][0]
        if bad or len(root) != 1 or '=>' not in root[0] or P.faults(m[1], loose=True): out[t['id']] = [False] * 3; continue
        a, b = key(root[0]), key(right); out[t['id']] = [True, a[0] == b[0], a[1] == b[1]]
    return out


if __name__ == '__main__':
    if sys.argv[1] == 'mark':
        got = mark({r['id']: r['answer'] for r in map(json.loads, filter(str.strip, Path(sys.argv[2]).read_text(encoding='utf-8').splitlines()))})
        for i, v in got.items(): print(i, *('+' if x else '-' for x in v))
        print(f'{sum(map(sum, got.values()))} of {3 * len(got)}'); sys.exit()
    every, chosen = gather(sys.argv[1]); rng = random.Random(8); rng.shuffle(chosen); hidden, chosen = [r for r in chosen if 4 <= len(r[3]) + len(r[4]) <= 9][:20], chosen; secret = {r[2] for r in hidden}; chosen = [r for r in chosen if r[2] not in secret]
    tasks = []
    for i, r in enumerate(hidden): q, a = (MAKE['write'] if i % 2 else MAKE['mend'])(r, rng); tasks.append({'id': f'A{i + 1}', 'kind': 'write' if i % 2 else 'mend', 'question': q, 'model_answer': a})
    rows = []; turn = ['write', 'read', 'change', 'write', 'mend']
    for i, r in enumerate(chosen):
        kind = turn[i % 5]; got = MAKE[kind](r, rng)
        if not got: kind = 'write'; got = write_lesson(r, rng)
        rows.append((*got, kind, r[0]))
    names = {q for q, *_ in rows}; assert len(names) == len(rows); say = lambda who, t: {'role': who, 'parts': [{'text': t}]}
    (OUT / 'rules_v1.jsonl').write_text(''.join(json.dumps({'contents': [say('user', q), say('model', a)]}, ensure_ascii=False) + '\n' for q, a, *_ in rows), encoding='utf-8'); (OUT / 'exam_rules.jsonl').write_text(''.join(json.dumps(t, ensure_ascii=False) + '\n' for t in tasks), encoding='utf-8')
    with (OUT / 'rules_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'form', 'kind', 'map']); w.writerows([i, 'rule', k, n] for i, (_, _, k, n) in enumerate(rows, 1))
    print(len(every), 'rules can be told;', len(rows), 'lessons', collections.Counter(r[2] for r in rows), collections.Counter(r[3] for r in rows), len(tasks), 'tasks')
