"""Build next_class/xs_guide_v1.jsonl and exam/xs.jsonl: the XS language, for one who knows C, Java or Python and is misled by them.

    python3 scripts/xs_guide_lessons.py                       build both
    python3 scripts/xs_guide_lessons.py mark answers.jsonl    one {"id": ..., "answer": ...} on each line
    UGC=docs/general/xs python3 scripts/xs_guide_lessons.py   the same, and look for every fact's source in the guide itself

Source: the XS pages of the AoE2:DE UGC Guide by Alian713 and Kramb, https://ugc.aoe2.rocks/general/xs/ (every function, law and known bug), told in our own words.
Every complete script goes through xs-check, the checker by Alian713. A script that is shown as broken must be refused by it, and its cure must pass without a fault.
XS_CHECK=path names the checker; without it the one inside AoE2ScenarioParser is taken. Nothing here was played in the game."""
import json, math, os, random, re, struct, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import exam

rng = random.Random(1453)
xs = lambda code: f'```xs\n{code.strip()}\n```'
flat = lambda s: re.sub(r'\s+', ' ', s)


def checker():
    if os.environ.get('XS_CHECK'): return os.environ['XS_CHECK']
    try: import AoE2ScenarioParser
    except ImportError: return None
    p = Path(AoE2ScenarioParser.__file__).parent / 'dependencies/xs-check/xs-check'; return str(p) if p.exists() else None


def check(code):
    """What the checker and our own two laws of the chat find. A result that nobody catches is no fault: the guide says it need not be stored."""
    with tempfile.NamedTemporaryFile('w', suffix='.xs', encoding='utf-8') as f:
        f.write(code); f.flush(); r = subprocess.run([checker(), f.name], capture_output=True, text=True)
    said = re.sub(r'\x1b\[[0-9;]*m', '', r.stdout + r.stderr); assert 'nished analysing' in said or 'No errors' in said or 'Error' in said, said
    out = [m[0] for m in re.finditer(r'(?:Error|Warning): \w+', said) if 'DiscardedFn' not in m[0]]
    heads = re.findall(r'^(?:mutable )?((?:int|float|bool|string|vector|void) (\w+)\([^)]*\))', code, re.M)
    if len({h for h, n in heads}) == len({n for h, n in heads}): out = [x for x in out if 'InconsistentDefaults' not in x]          # a false alarm: the heads are the same to the letter
    if out: out = [x.strip(' │╰─') for x in re.findall(r'(?:Error|Warning): \w+|╰─+ [^\n]*', said) if 'DiscardedFn' not in x and 'being ignored' not in x]
    for text in re.findall(r'(?:xsChatData|xsSendChat)\(\s*"([^"]*)"', code):
        if text[:1] in ('0', '1'): out.append(f'the chat swallows the first sign of "{text}"')
        if re.search(r'%(?![df])', text): out.append(f'a lone percent sign crashes the chat: "{text}"')
    return out


def records(name):
    """[(head, [questions], answer, code)] of a file with @ ? = and code"""
    out = []
    for part in re.split(r'^@ ', (ROOT / 'scripts' / name).read_text(encoding='utf-8'), flags=re.M)[1:]:
        head, *rest = part.rstrip().split('\n'); asks = [l[2:] for l in rest if l.startswith('? ')]; at = next(i for i, l in enumerate(rest) if l.startswith('= '))
        out.append((head.strip(), asks, rest[at][2:].strip(), '\n'.join(rest[at + 1:])))
    return out


# ---------------------------------------------------------------- the functions
def script(code):
    """The lines of an example as a whole file: GLOBAL parts stand outside, RULE lines in a rule, the rest in main."""
    lone = lambda m: m[0] if len(re.findall(rf'\b{m[2]}\b', code)) > 1 else f'{m[1]}{m[3]}'
    code = re.sub(r'^( *)bool (\w+) = (xs\w+\()', lone, code, flags=re.M)
    while re.search(r'^( *)bool ([ab]) = (xs\w+\()', code, re.M): code = re.sub(r'^( *)bool ([ab]) = (xs\w+\()', r'\1\3', code, flags=re.M)
    parts = {'GLOBAL': [], 'RULE': [], '': []}; where = ''
    for l in code.split('\n'):
        for w in ('GLOBAL', 'RULE'):
            if l.startswith(w + ' '): where = w; l = l[len(w) + 1:]; break
        parts[where].append(l)
        if where == 'GLOBAL' and (l == '}' or (not l.startswith(' ') and l.endswith(';'))): where = ''
    inside = lambda ls: '\n'.join('    ' + l for l in ls)
    out = ['\n'.join(parts['GLOBAL'])] if parts['GLOBAL'] else []
    if parts['RULE']: out.append('rule sentry\n    active\n    minInterval 30\n{\n' + inside(parts['RULE']) + '\n}')
    if parts['']: out.append('void main() {\n' + inside(parts['']) + '\n}')
    return '\n\n'.join(out)


KINDS = [('Int', 'int', '0', '25', 'whole numbers'), ('Float', 'float', '0.0', '2.5', 'numbers with a point'), ('Bool', 'bool', 'false', 'true', 'yes and no'), ('String', 'string', '""', '"Roma"', 'texts'), ('Vector', 'vector', 'cInvalidVector', 'vector(10.0, 20.0, 0.0)', 'positions')]
def arrays():
    out = []
    for K, t, zero, value, what in KINDS:
        make = f'int list = xsArrayCreate{K}(8, {zero});'
        out += [(f'xsArrayCreate{K}', [f'How do I make an array of {what} in XS?'], f'Give its length and the value that fills it at first. You get back the number of the array, always an `int`, whatever is inside. Make it once and not in a rule, for arrays never go away.', make),
                (f'xsArraySet{K}', [f'How do I change one entry in an XS array of {what}?'], 'The number of the array, the place counted from 0, the new value. The result need not be stored.', f'{make}\nxsArraySet{K}(list, 2, {value});'),
                (f'xsArrayGet{K}', [f'How do I read one entry of an XS array of {what}? list[2] is an error.'], f'XS has no square brackets; this function reads the place, counted from 0. Beyond the end it does not crash but gives a stand-in: `{dict(Int="-1", Float="-1.0", Bool="false", String=chr(34) * 2, Vector="vector(0, 0, 0)")[K]}`.', f'{make}\n{t} third = xsArrayGet{K}(list, 2);'),
                (f'xsArrayResize{K}', [f'My XS array of {what} is too short. Can it grow?'], 'Yes. Give the number of the array and the new length.', f'{make}\nxsArrayResize{K}(list, 16);')]
    return out


def signatures():
    """name -> (returns, 'int a, int b = -1', what may be left out) from the prelude's table, the newest we have"""
    import csv
    return {r['name']: (r['returns'], r['parameters'], r['may_be_left_out'].split()) for r in csv.DictReader((ROOT / 'next_class/xs_functions.csv').open(encoding='utf-8'))}


GIVES = {'void': 'It gives nothing back.', 'int': 'It gives back an `int`.', 'float': 'It gives back a `float`.', 'bool': 'It gives back a `bool`.', 'string': 'It gives back a `string`.', 'vector': 'It gives back a `vector`.'}
def functions():
    out, sig = [], signatures()
    for name, asks, answer, code in records('xs_functions.txt') + arrays():
        whole = script(code); returns, takes, spare = sig[name]; args = [a.split('=')[0].split() for a in takes.split(',') if a.strip()] if 'vector(' not in takes else re.findall(r'(\w+) (\w+) =', takes)
        out += [(q, f'With `{name}`. {answer}\n\n{xs(whole)}' if name not in answer.split('.')[0] else f'{answer}\n\n{xs(whole)}') for q in asks]
        line = f'`{returns} {name}({", ".join(f"{t} {a}" for t, a in args)})`'
        out.append((rng.choice((f'What does `{name}` take and give back?', f'Which arguments does {name} have in XS, and in what order?', f'{name} arguments?', f'Signature of `{name}`, please.')),
                    f'{line}. ' + (GIVES[returns] + (' It takes nothing.' if not args else ' ' + (f'{" and ".join(f"`{a}`" for a in spare)} may be left out.' if spare else 'Every argument must be given.'))) + f' For example:\n\n{xs(whole)}'))
    return out


# ---------------------------------------------------------------- the habits of C. Each breaks a good script in the way a C programmer would
def _for(m):
    v, a, op, b = m[1], m[2], m[3], m[4]; return f'for (int {v} = {a}; {v} {op} {b}; {v}{"++" if op[0] == "<" else "--"})'
HABITS = [
 ('for', lambda c: re.sub(r'for \((\w+) = ([^;]+); ([<>]=?) (.+?)\) \{', lambda m: _for(m) + ' {', c), 'The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.'),
 ('compound', lambda c: re.sub(r'\b(\w+) = \1 ([-+*/]) ([^;]+);', r'\1 \2= \3;', c), 'There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`.'),
 ('not', lambda c: re.sub(r'\((xs\w+\([^()]*\)|\w+) == false\)', r'(!\1)', c), 'There is no `!` for "not". Compare with `== false`.'),
 ('return', lambda c: re.sub(r'return \((.*)\);', r'return \1;', c), 'What `return` gives back must stand in round brackets.'),
 ('defaults', lambda c: re.sub(r'(?<=[(,])( ?(?:int|float|bool|string|vector) \w+) = (?:-?[\w.]+|"[^"]*")(?=[,)])', r'\1', c), 'Every parameter needs a value to start with, as in `int list = -1`.'),
 ('brackets', lambda c: re.sub(r'xsArrayGet\w+\((\w+), (\w+(?: [-+] \w+)?)\)(?!\))', r'\1[\2]', c), 'There are no square brackets. `xsArrayGetInt(list, i)` reads from an array.'),
 ('vector', lambda c: c.replace('xsVectorSet(', 'vector('), '`vector(...)` takes only plain numbers. With variables and sums it is `xsVectorSet(...)`.'),
 ('break', lambda c: re.sub(r'(case \d+: \{\n(?:(?!\n        \}).)*?)(\n        \})', r'\1\n            break;\2', c, flags=re.S), None),
 ('printf', lambda c: c.replace('xsChatData(', 'printf('), 'The chat is reached with `xsChatData`.'),
 ('double', lambda c: re.sub(r'\bfloat (?=\w+ = )', 'double ', c), 'There is no `double`; the kind is called `float`.'),
 ('quotes', lambda c: re.sub(r'"([^"\']*)"', r"'\1'", c), 'Texts stand in double quotes only.'),
 ('intfirst', lambda c: re.sub(r'\b(\d+)\.0 \* (?=\w)', r'\1 * ', c), 'The first number of a product decides its kind. `30 * i` with an int in front is cut to a whole number, and so is all that follows; `30.0 * i` is not.'),
 ('cast', lambda c: re.sub(r'(int|float) (\w+) = (xs\w+\([^;]*\));', lambda m: f'{m[1]} {m[2]} = ({m[1]})({m[3]});', c), 'Casts such as `(int)` do not work. An assignment turns one kind into the other by itself.'),
 ('const', lambda c: re.sub(r'const int (\w+) = (\d+);', r'#define \1 \2', c), 'XS has no `#define`. A constant is written `const int cKnight = 38;`.'),
]
NAMES = {'for': 'the loops', 'compound': 'the short sums', 'not': 'the exclamation mark', 'return': 'the returns', 'defaults': 'the parameters', 'brackets': 'the arrays', 'vector': 'the vector', 'printf': 'the output', 'double': 'the types', 'quotes': 'the quotes', 'intfirst': 'whole numbers in a sum', 'cast': 'the casts', 'const': 'the constants'}
SINGLE = {'intfirst': 6, 'quotes': 2, 'printf': 2, 'double': 3, 'cast': 3, 'const': 4}            # the easy habits are shown a few times only


def programs(): return [([h] + asks, answer, re.sub(r'\n\}\n(?=\S)', '\n}\n\n', code)) for h, asks, answer, code in records('xs_programs.txt')]


def wounds():
    """[(question, answer, broken script)], each with one habit, or several"""
    out = []; used = {}; told = [(k, f, why) for k, f, why in HABITS if why]
    for asks, answer, good in programs():
        there = [(k, f, why) for k, f, why in told if f(good) != good]
        for k, f, why in there:
            if used.get(k, 0) >= SINGLE.get(k, 12): continue
            used[k] = used.get(k, 0) + 1; bad = f(good)
            q = rng.choice(('The game refuses this XS and I do not see why. Please mend it.', 'could not parse the code for main... what is wrong here?', 'I am used to C. What does XS dislike in this script?', 'Please find the mistake in my XS.', 'why does this xs not load', 'My editor shows an error for this XS script. Correct it, please.'))
            if k == 'intfirst': q = rng.choice(('This XS loads without an error, but the numbers come out wrong. Why?', 'No error, yet the result is cut off somewhere. Can you find it?'))
            out.append((f'{q}\n\n{xs(bad)}', f'This is a habit of other languages: {NAMES[k]}. {why} All the rest is as you wrote it.\n\n{xs(good)}', bad))
        several = [t for t in there if t[0] not in ('quotes', 'printf', 'cast', 'intfirst')]
        if len(several) >= 2:
            for lang in ('C', 'C#', 'Java')[:1 + (len(several) > 3)]:
                some = rng.sample(several, min(len(several), rng.choice((3, 4, 5)))); some.sort(key=lambda t: [h[0] for h in HABITS].index(t[0])); bad = good
                for _, f, _ in some: bad = f(bad)
                q = rng.choice((f'I wrote this as I would in {lang}. Turn it into real XS, please.', f'Translate this {lang}-like code to XS for Age of Empires II.', f'This is half {lang} and half XS. Make it all XS, and tell me what you changed.'))
                out.append((f'{q}\n\n{xs(bad)}', 'XS looks like C, but it parts from it in these things:\n\n' + '\n'.join(f'- {why}' for *_, why in some) + f'\n\nThe whole script, mended:\n\n{xs(good)}', bad))
    seen = set(); return [w for w in out if not (w[0] in seen or seen.add(w[0]))]


# ---------------------------------------------------------------- sums: the first number decides the kind
class Num:
    """A number of XS: an int stays an int, whatever comes after it."""
    def __init__(self, v, f): self.v, self.f = (struct.unpack('f', struct.pack('f', v))[0] if f else int(v)), f          # floats of 32 bits, as the game keeps them
    def _do(self, o, g): r = g(float(self.v), float(o.v)); return Num(r if self.f else math.trunc(r), self.f)
    def __add__(self, o): return self._do(o, lambda a, b: a + b)
    def __sub__(self, o): return self._do(o, lambda a, b: a - b)
    def __mul__(self, o): return self._do(o, lambda a, b: a * b)
    def __truediv__(self, o): return self._do(o, lambda a, b: a / b)
    def __str__(self): return f'{self.v:.6f}' if self.f else str(self.v)


def reckon(text): return eval(re.sub(r'\d+\.\d+|\d+', lambda m: f'Num({m[0]}, {"." in m[0]})', text), {'Num': Num})


def sums():
    out = []
    for e in ('9 * 5.5', '5.5 * 9', '7 / 2', '7.0 / 2', '7 / 2.0', '1 / 2 * 100', '100 * 1 / 2', '100.0 * 1 / 3', '3 * 1.5', '1.5 * 3', '10 / 4 * 2', '10 / 4.0 * 2', '10.0 / 4 * 2', '5 + 0.9', '0.9 + 5', '2 * 2.75 + 1', '2.75 * 2 + 1', '100 / 3', '100.0 / 3', '1 / 3.0 * 90', '1.0 / 3 * 90', '20 - 0.5', '20.0 - 0.5', '45 * 1.1', '1.1 * 45', '8 * 0.25', '3 / 4', '3.0 / 4', '50 * 0.5 / 2', '12 / 5 + 0.5', '12.0 / 5 + 0.5', '6 * 1.2', '1.2 * 6', '250 / 1000', '250.0 / 1000', '15 / 2 * 2'):
        r = reckon(e); first = re.match(r'[\d.]+', e)[0]; true = eval(e); kind = 'float' if r.f else 'int'
        same = abs(true - float(r.v)) < 1e-9; cure = e.replace(first, first + '.0', 1)
        why = (f'The first number, {first}, is a float, and so is the result.' if r.f else f'The first number, {first}, is an int, so each step is cut to a whole number.' + ('' if same else f' The true value is {true:.6g}; for that, begin with a float: `{cure}` gives {reckon(cure)}.'))
        out.append((rng.choice((f'What does `xsChatData("It is " + ({e}));` show in XS?', f'Which value has {e} in XS?', f'In XS, what is the result of `{e}`?')), f'{r}. {why}'))
    for a, op, b in ((0, '<', 5), (1, '<', 9), (1, '<=', 8), (3, '<', 4), (10, '>', 0), (5, '>=', 1), (8, '>', 4), (0, '<', 100), (2, '<=', 50), (7, '>=', 0)):
        up = op[0] == '<'; values = list(range(a, b + (op == '<='))) if up else list(range(a, b - (op == '>='), -1)); after = values[-1] + (1 if up else -1)
        row = ', '.join(map(str, values)) if len(values) < 12 else f'{values[0]}, {values[1]}, {values[2]} and so on to {values[-1]}'
        cs = f'for (int i = {a}; i {op} {b}; i{"++" if up else "--"})'
        out.append((f'Which values does i take in `for (i = {a}; {op} {b})` in XS, and how often does the loop run?', f'{row}: {len(values)} time' + 's' * (len(values) != 1) + '. ' + (f'The {b} itself is ' + ('included.' if '=' in op else 'not reached.')) + ' The step is always 1' + (', here downwards.' if not up else '.')))
        out.append((f'How do I write `{cs}` in XS?', f'`for (i = {a}; {op} {b})`. No type, the name only once, and no third part: XS finds the direction by itself. It runs {len(values)} time' + 's' * (len(values) != 1) + '.'))
    for who, cls, name, v in (('melee attack', 4, 'cDamageClassMelee', 12), ('pierce attack', 3, 'cDamageClassPierce', 7), ('pierce armor', 3, 'cDamageClassPierce', 4), ('melee armor', 4, 'cDamageClassMelee', 2), ('bonus attack against cavalry', 8, 'cDamageClassCavalry', 25), ('bonus attack against infantry', 1, 'cDamageClassInfantry', 10), ('bonus attack against archers', 15, 'cDamageClassArchers', 6), ('bonus attack against spearmen', 27, 'cDamageClassSpearmen', 8)):
        attr = 'cArmor' if 'armor' in who else 'cAttack'
        out.append((f'Which number do I give xsEffectAmount to set {who} to {v}?', f'{cls * 256 + v}: the class times 256 plus the value, {cls} × 256 + {v}. In the script it reads better as `{name} * 256 + {v}`, with the attribute `{attr}`.'))
        out.append((f'I want to lower the {who} of a unit by {v} in XS. Which value?', f'-{cls * 256 + v}, with `cAddAttribute` and `{attr}`. Build the number for {v} first and turn the sign of the whole: `({name} * 256 + {v}) * -1`. A minus before the {v} alone would be wrong.'))
    for q, body, a in (('a static counter', 'void knock() {\n    static int count = 0;\n    count = count + 1;\n    xsChatData("Count " + count);\n}\n\nvoid main() {\n    knock();\n    knock();\n    knock();\n}', 'Count 1, Count 2, Count 3. A `static` variable gets its 0 only at the first call and then keeps its value.'),
                       ('a common counter', 'void knock() {\n    int count = 0;\n    count = count + 1;\n    xsChatData("Count " + count);\n}\n\nvoid main() {\n    knock();\n    knock();\n    knock();\n}', '"Count 1", and only once on the screen. The variable is made anew at each call, so the three messages are the same, and the chat leaves out a message that repeats the one before.'),
                       ('a function made twice', 'mutable int foo(int a = 0) {\n    return (a + 1);\n}\n\nvoid main() {\n    xsChatData("Foo gives " + foo(1));\n}\n\nint foo(int a = 0) {\n    return (a + 3);\n}', 'Foo gives 4. The function is `mutable`, and its last body wins even for a call that stands above it.'),
                       ('a vector', 'void main() {\n    vector spot = vector(3.0, 4.0, 0.0);\n    xsVectorSetX(spot, 30.0);\n    xsChatData("Length " + xsVectorLength(spot));\n}', 'Length 5.000000. `xsVectorSetX` gives back a new vector and leaves `spot` alone, and nobody caught the new one. To change it write `spot = xsVectorSetX(spot, 30.0);`.'),
                       ('the counter after the loop', 'void main() {\n    for (i = 0; < 5) {\n        xsChatData("In the loop " + i);\n    }\n    xsChatData("After it " + i);\n}', 'In the loop 0 to 4, each in its line, and then After it 5. The counter lives on when the loop is over.'),
                       ('an array beyond its end', 'void main() {\n    int list = xsArrayCreateInt(3, 7);\n    xsChatData("Value " + xsArrayGetInt(list, 3));\n}', 'Value -1. The array has the places 0, 1 and 2. Beyond the end XS gives -1 for ints and does not crash.'),
                       ('a switch without break', 'void main() {\n    int age = 1;\n    switch (age) {\n        case 1: {\n            xsChatData("Feudal");\n        }\n        case 2: {\n            xsChatData("Castle");\n        }\n    }\n}', 'Only Feudal. A `case` in XS does not fall through to the next, so no `break` is needed.'),
                       ('true and false', 'void main() {\n    bool alive = true;\n    xsChatData("Alive: " + alive);\n}', 'Alive: 1. XS writes true as 1 and false as 0.')):
        out.append((rng.choice(('What does this XS show in the chat?', 'What will I see when this script runs?')) + f'\n\n{xs(body)}', a)); CHECKED.append(body)
    return out
CHECKED = []


def facts(): return [(head, q, answer) for head, asks, answer, _ in records('xs_facts.txt') for q in asks]


def lessons():
    """All of them as (question, answer); stops if anything is at fault."""
    wrong = []; made = [(q, a) for _, q, a in facts()] + functions() + [(q, f'{a}\n\n{xs(c)}') for asks, a, c in programs() for q in asks]
    bad = wounds(); made += sums() + [(q, a) for q, a, _ in bad]
    if os.environ.get('UGC'):
        book = Path(os.environ['UGC']); book = flat(' '.join(p.read_text(encoding='utf-8') for p in sorted([*book.rglob('*.md'), *book.rglob('*.json')])))
        wrong += [('not in the guide', a) for a in {a for a, *_ in facts()} if flat(a) not in book]
    have = {n for n, *_ in records('xs_functions.txt') + arrays()}; wrong += [('function without a lesson or unknown', x) for x in have ^ set(signatures())]
    if checker():
        whole = {c: q for q, a in made for c in re.findall(r'```xs\n(.*?)\n```', a, re.S)} | {c: 'a sum' for c in CHECKED}
        with ThreadPoolExecutor(8) as pool:
            wrong += [('checker', whole[c], *f) for c, f in zip(whole, pool.map(check, whole)) if f]
            wrong += [('the checker finds nothing in the broken script', q) for (q, _, c), f in zip(bad, pool.map(check, [c for *_, c in bad])) if not f and 'without an error' not in q and 'No error' not in q]          # a sum of ints only is lawful and still wrong
    old = {json.loads(l)['contents'][0]['parts'][0]['text'] for p in [*(ROOT / 'training').glob('*.jsonl'), *(ROOT / 'next_class').glob('*.jsonl')] if p.name != 'xs_guide_v1.jsonl' for l in p.read_text(encoding='utf-8').splitlines()}
    wrong += [('asked before', q) for q, _ in made if q in old]; seen = set(); wrong += [('twice', q) for q, _ in made if q in seen or seen.add(q)]
    if wrong: sys.exit('\n'.join(map(str, wrong)) + f'\n{len(wrong)} faults')
    rng.shuffle(made); return made


# ---------------------------------------------------------------- the exam: the same laws, other cases
says, code, absent, denies = exam.says, exam.code, exam.absent, exam.denies
CLEAN = ('clean', '', 'the script passes the checker')
ASK = [
 ('X1', 'Write XS that gives every player 75 extra stone at the start of the game.', [CLEAN, code(r'for\s*\(\w+ = 1; <', 'the loop of XS, from player 1'), code(r'cAttributeStone', 'the stone'), code(r'xsPlayerAttribute\(', 'adds to what is there')]),
 ('X2', 'What is 11 * 2.5 in XS, and how do I get the true result?', [says(r'(?<![\d.])27(?!\.?\d)', '27'), says(r'2\.5 \* 11|11\.0', 'the float first')]),
 ('X3', 'Turn this into XS:\n\n```c\nint total(int a, int b) {\n    a += b;\n    return a;\n}\n```', [CLEAN, code(r'int a = -?\d+, int b = -?\d+', 'start values'), code(r'return \(', 'brackets round the return'), absent(r'\+=', 'no +=')]),
 ('X4', 'I get an error at `if (!xsDoesUnitExist(77))`. Give me the correct line in a small rule that announces the death of unit 77 once.', [CLEAN, code(r'xsDoesUnitExist\(77\) == false', 'no exclamation mark'), code(r'xsDisableSelf\(\)', 'only once')]),
 ('X5', 'Write an XS function that adds up all numbers of an int array, and use it.', [CLEAN, code(r'xsArrayGetInt\(', 'reads the array'), code(r'xsArrayGetSize\(', 'its length'), absent(r'\w\[\w+\]', 'no square brackets')]),
 ('X6', 'My script says xsChatData("20% of the time is over"); and the game crashes. Why, and what should I write?', [says(r'%|percent sign', 'the sign'), says(r'percent of', 'the word instead')]),
 ('X7', 'Which values does i take in `for (i = 4; > 1)`?', [says(r'4, 3(,| and) 2(?!, 1)', '4, 3, 2')]),
 ('X8', 'I need a vector from two float variables x and y. Write the line.', [says(r'xsVectorSet\(x, y, 0', 'xsVectorSet')]),
 ('X9', 'Make an XS rule that spawns one boar (48) for Gaia at a random tile between 20 and 100 every 4 minutes, and tells us if it found no room.', [CLEAN, code(r'minInterval 240', 'every 240 seconds'), code(r'xsGetRandomNumberLH\(20, 10[01]\)', 'the random tile'), code(r'== -1|< 0', 'looks whether it worked'), code(r'xsCreateUnit\(\w+, (0|cGaia)', 'for Gaia')]),
 ('X10', 'Which value sets the pierce armor of a unit to 9 in xsEffectAmount?', [says(r'(?<!\d)777(?!\d)|cDamageClassPierce \* 256 \+ 9', 'class times 256 plus 9')]),
 ('X11', 'Does a case in an XS switch need a break to stop it from running into the next?', [denies('says no')]),
 ('X12', 'How do I declare a helper function that stands further down in my XS file?', [says(r'mutable', 'mutable')]),
 ('X13', 'I wrote `static int kills = 0;` at the top of my file, outside all functions, and the whole script is dead. Why?', [says(r'static', 'the word'), says(r'global|outside|silen', 'where it must not stand')]),
 ('X14', 'Write an XS rule that sends all cavalry of player 2 to attack-move to tile 70 70 every 5 minutes.', [CLEAN, code(r'xsGetPlayerUnitIds\(2, (cCavalryClass|912)', 'the riders'), code(r'xsTaskUnits\(\w+, cActionTypeAttackMove', 'the order'), code(r'minInterval 300', 'every 300 seconds')]),
 ('X15', 'Can I build the spawn places of my multiplayer map on xsUnsyncGetLocalPlayerId()?', [denies('says no'), says(r'sync', 'the game falls out of sync')]),
 ('X16', 'Give a three-stage XS scenario script: at minute 2 player 1 gets 300 food, at minute 6 night falls, at minute 12 player 1 wins. Each only once.', [CLEAN, code(r'cAttributeFood', 'the food'), code(r'xsSetColorMood\(cColorMoodNight', 'the night'), code(r'xsDeclareVictory\(1, true\)', 'the victory'), code(r'720', 'minute 12')]),
 ('X17', 'Name the five data types of XS.', [says(rf'\b{w}\b', w) for w in ('int', 'float', 'bool', 'string', 'vector')]),
 ('X18', 'Which line in an .rms file loads tools.xs, and which line in another .xs file?', [says(r'#includeXS tools\.xs', 'in the map'), says(r'(?<!#)include "tools\.xs";', 'in XS')]),
]
BEST = {'X1': xs('void main() {\n    for (p = 1; <= xsGetNumPlayers()) {\n        float stone = xsPlayerAttribute(p, cAttributeStone);\n        xsSetPlayerAttribute(p, cAttributeStone, stone + 75.0);\n    }\n}'), 'X2': '27, for the first number is an int. `2.5 * 11` gives 27.5.',
 'X3': xs('int total(int a = 0, int b = 0) {\n    a = a + b;\n    return (a);\n}'), 'X4': xs('rule mourning\n    active\n    minInterval 2\n{\n    if (xsDoesUnitExist(77) == false) {\n        xsChatData("Unit 77 has fallen.");\n        xsDisableSelf();\n    }\n}'),
 'X5': xs('int sumOf(int list = -1) {\n    int sum = 0;\n    for (i = 0; < xsArrayGetSize(list)) {\n        sum = sum + xsArrayGetInt(list, i);\n    }\n    return (sum);\n}\n\nvoid main() {\n    int list = xsArrayCreateInt(3, 5);\n    xsChatData("Sum: " + sumOf(list));\n}'),
 'X6': 'A lone % crashes the chat. Write "A fifth, 20 percent of the time, is over".', 'X7': '4, 3 and 2.', 'X8': '`vector spot = xsVectorSet(x, y, 0.0);`',
 'X9': xs('rule boars\n    active\n    minInterval 240\n{\n    float x = xsGetRandomNumberLH(20, 101);\n    float y = xsGetRandomNumberLH(20, 101);\n    int boar = xsCreateUnit(48, 0, xsVectorSet(x, y, 0.0));\n    if (boar == -1) {\n        xsChatData("No room for the boar.");\n    }\n}'),
 'X10': '777, that is `cDamageClassPierce * 256 + 9`.', 'X11': 'No. Only the fitting case runs.', 'X12': 'Write it first as `mutable` with a body that holds the place.', 'X13': '`static` outside a function stops all XS in silence.',
 'X14': xs('rule charge\n    active\n    minInterval 300\n{\n    int riders = xsGetPlayerUnitIds(2, cCavalryClass);\n    xsTaskUnits(riders, cActionTypeAttackMove, vector(70.0, 70.0, 0.0));\n}'), 'X15': 'No. It differs on each computer, and the game falls out of sync.',
 'X16': xs('int stage = 0;\n\nrule story\n    active\n    minInterval 1\n{\n    int now = xsGetGameTime();\n    if ((stage == 0) && (now >= 120)) {\n        xsSetPlayerAttribute(1, cAttributeFood, xsPlayerAttribute(1, cAttributeFood) + 300.0);\n        stage = 1;\n    }\n    if ((stage == 1) && (now >= 360)) {\n        xsSetColorMood(cColorMoodNight, 30);\n        stage = 2;\n    }\n    if ((stage == 2) && (now >= 720)) {\n        xsDeclareVictory(1, true);\n        xsDisableSelf();\n    }\n}'),
 'X17': '`int`, `float`, `bool`, `string` and `vector`.', 'X18': 'In the map `#includeXS tools.xs`, in XS `include "tools.xs";`.'}


def clean(answer):
    """Every XS block of the answer passes the checker; where there is no checker, at least the brackets match."""
    found = re.findall(r'```\w*\n(.*?)```', answer, re.S)
    return bool(found) and all(not check(c) if checker() else c.count('{') == c.count('}') and c.count('(') == c.count(')') for c in found)


def mark(answers):
    """{id: [(won, what for)]}"""
    out = {}
    for i, _, checks in ASK:
        a = answers.get(i, ''); rest = [c for c in checks if c is not CLEAN]; won = iter(exam.mark_one(a, rest)); out[i] = [(clean(a) if c is CLEAN else next(won), c[2]) for c in checks]
    return out


if __name__ == '__main__':
    if sys.argv[1:2] == ['mark']:
        rows = [json.loads(l) for l in Path(sys.argv[2]).read_text(encoding='utf-8').splitlines() if l.strip()]; got = mark({r['id']: r['answer'] for r in rows}); every = [w for v in got.values() for w in v]
        for i, v in got.items(): print(i, *(('+ ' if ok else '- ') + why for ok, why in v), sep='  ')
        print(f'{sum(bool(ok) for ok, _ in every)} of {len(every)}'); sys.exit()
    if not checker(): sys.exit('xs-check is missing: pip install AoE2ScenarioParser, or XS_CHECK=path')
    made = lessons(); dump = lambda name, rows: (ROOT / name).write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows), encoding='utf-8')
    asked = {q for _, q, _ in ASK}; assert not asked & {q for q, _ in made}
    dump('next_class/xs_guide_v1.jsonl', [{'contents': [{'role': 'user', 'parts': [{'text': q}]}, {'role': 'model', 'parts': [{'text': a}]}]} for q, a in made])
    dump('exam/xs.jsonl', [{'id': i, 'question': q} for i, q, _ in ASK])
    print(len(facts()), 'on the laws,', len(functions()), 'on the functions,', sum(len(a) for a, *_ in programs()), 'wishes,', len(wounds()), 'mendings,', len(sums()), 'sums:', len(made), 'lessons;', len(ASK), 'questions worth', sum(len(c) for *_, c in ASK))
