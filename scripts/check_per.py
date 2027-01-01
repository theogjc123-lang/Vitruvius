"""A strict checker for AI scripts (.per): reads every rule and holds every word of it against the tables.

    python3 scripts/check_per.py file.per [more.per ...]

What it knows: every command, how many things it takes and of which kind, and where it may stand (knowledge/ai/command_forms.csv);
every word the game's AI engine knows (knowledge/ai/known_names.csv, knowledge/ai/strategic_numbers.csv). Both come from AI Reference, https://airef.github.io.
What it does not know: whether the plan is good. It never runs the game.
faults(code) gives a list of sentences. loose=True forgives what other files may supply: unknown names and timers that nobody starts."""
import csv, functools, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

LOGIC = {'and': 2, 'or': 2, 'nand': 2, 'nor': 2, 'xor': 2, 'xnor': 2, 'not': 1}
COMPARE = re.compile(r'(?:[cgs]:)?(?:<=?|>=?|==|!=)|less-than|less-or-equal|greater-than|greater-or-equal|equal|not-equal')
MATH = re.compile(r'[cgs]:(?:=|\+|-|\*|z?/|%\*|%/|mod|min|max|neg)')
NUMBER = re.compile(r'-?\d+')
# what the engine does not know by itself in DE, by the list of known bugs (26 January 2024) and the page on game types
UNDEFINED = {'ExploredState', 'ObjectList', 'ObjectStatus', 'SearchOrder', 'ObjectData', 'GameType'}
ONE_ONLY = 'up-get-player-color up-get-player-fact up-get-upgrade-id up-set-placement-data up-store-player-chat up-store-player-name'.split()
ANY_ONLY = 'up-get-fact-max up-get-fact-min up-get-fact-sum'.split()
FOUR = {'up-get-search-state': 0, 'up-get-guard-state': 0, 'up-get-cost-delta': 0, 'up-reset-cost-data': 0, 'up-setup-cost-data': 1, 'up-add-cost-data': 0}
NOT_TYPES = 'train can-train can-train-with-escrow can-afford-unit unit-available delete-unit build build-forward can-build can-build-with-escrow can-afford-building building-available delete-building up-train up-can-train up-build up-can-build up-train-site-ready'.split()
PAIRS = {'build': 'can-build', 'build-forward': 'can-build', 'train': 'can-train', 'research': 'can-research', 'up-build': 'up-can-build', 'up-train': 'up-can-train', 'up-research': 'up-can-research', 'build-wall': 'can-build-wall', 'build-gate': 'can-build-gate', 'buy-commodity': 'can-buy-commodity', 'sell-commodity': 'can-sell-commodity'}
BROKEN = {'disable-rule': 'was never finished', 'enable-rule': 'was never finished', 'trace-fact': 'does nothing', 'log-trace': 'does nothing', 'up-can-search': 'crashes DE'}
KINDS = {'UnitId': ('unit', 'line', 'ClassId', 'SetId'), 'BuildingId': ('building', 'line', 'ClassId'), 'ObjectId': ('unit', 'building', 'line', 'ClassId', 'SetId'), 'TypeId': ('unit', 'building', 'line', 'ClassId'), 'TechId': ('tech',), 'ItemId': ('unit', 'building', 'tech', 'line', 'ClassId'), 'WallId': ('WallId', 'line'), 'Age': ('Age',), 'Resource': ('Resource', 'ClassId', 'unit'), 'ResourceType': ('ResourceType', 'Resource')}
OPEN = {'FactParameter', 'Value', 'LanguageId', 'TauntId', 'Defconst', 'LoadIfSymbol', 'Id', 'Flag', 'GroupId', 'Index', 'Percent', 'Option', 'SignalId', 'EventId', 'RuleId', 'RuleDelta', 'GoalId', 'SharedGoalId', 'TimerId', 'Perimeter', 'OnMainland', 'LocalIndex', 'LocalList', 'RemoteIndex', 'RemoteList', 'MinGarrison', 'MaxGarrison', 'MinDistance', 'MaxDistance', 'Terrain'}
OWN = {'my-unique-unit', 'my-elite-unique-unit', 'my-unique-unit-line', 'my-unique-research', 'my-second-unique-research', 'my-civ', 'town-center-foundation', 'with-escrow', 'without-escrow', 'flare', 'post-imperial-age', 'my-player-number'}


def table(path): return list(csv.DictReader((ROOT / path).read_text(encoding='utf-8').splitlines()))
@functools.cache
def commands(): return {r['command']: (r['use'], [(re.sub(r':.*|>', '', p), (re.search(r':(\w+)', p) or ['', ''])[1], p.endswith('>')) for p in r['takes'].split()], r['version']) for r in table('knowledge/ai/command_forms.csv')}
@functools.cache
def words():
    out = {}
    for r in table('knowledge/ai/known_names.csv'): out.setdefault(r['name'], {})[r['kind']] = (r['id'], r['note'])
    return out
@functools.cache
def numbers(): return {r['name']: r for r in table('knowledge/ai/strategic_numbers.csv')}
@functools.cache
def symbols(): return {r['symbol'] for r in table('knowledge/ai/load_if_symbols.csv')}


def near(w, among):
    import difflib
    found = difflib.get_close_matches(w, among, 2, 0.7); return f' (there is {" and ".join(f"`{x}`" for x in found)})' if found else ''


def tokens(code):
    """[(text, line)]; comments fall away, texts stay whole"""
    for m in re.finditer(r';[^\n]*|"[^"\n]*"?|[()]|[^\s()";]+', code):
        if m[0][0] != ';': yield m[0], code.count('\n', 0, m.start()) + 1


def tree(code):
    """Nested lists: ['train', 'villager'] with .line kept beside; and what is wrong with the brackets"""
    class Node(list): line = 0
    root, out = Node(), []; stack = [root]
    for t, n in tokens(code):
        if t == '(': node = Node(); node.line = n; stack[-1].append(node); stack.append(node)
        elif t == ')':
            if len(stack) == 1: out.append(f'line {n}: a closing bracket that nothing opened')
            else: stack.pop()
        else:
            if len(stack) == 1: root.append((t, n))
            else: stack[-1].append(t)
    if len(stack) > 1: out.append(f'line {stack[-1].line}: a bracket is opened and never closed')
    return root, out


def size(node):
    """What one fact counts toward the limit of 32: itself, and all that stands inside a logical word"""
    return 1 + (sum(size(x) for x in node[1:] if isinstance(x, list)) if node and node[0] in LOGIC else 0)


def faults(code, loose=False, known=()):
    out = []; say = lambda n, text: out.append(f'line {n}: {text}')
    for i, l in enumerate(code.split('\n'), 1):
        if len(l) > 255: say(i, 'longer than 255 characters')
    root, broken = tree(code); out += broken
    if broken: return out
    own = dict.fromkeys(known, None); deep = 0; goals, timers, started, heard, text = {}, {}, set(), {}, set()

    def value(w): return int(w) if NUMBER.fullmatch(w) else own.get(w) if w in own else None

    def simple(n, cmd, name, kind, w, here):
        """One plain value in the place of `name`"""
        if isinstance(w, list): return say(n, f'`{cmd}` takes a value here, and not another command in brackets')
        if w.startswith('"'): return say(n, f'`{cmd}` takes no text for {name}')
        if re.fullmatch(r'-?\d+\.\d+', w): return say(n, f'{w}: AI scripts know only whole numbers')
        if NUMBER.fullmatch(w) or w in own: return
        if w.startswith('sn-'):
            if w not in numbers(): say(n, f'`{w}` is not a strategic number{near(w, numbers())}')
            return
        if w in text: return
        have = words().get(w, {}); wanted = KINDS.get(name, (name,))
        if name == 'UnitId' and re.search('find|count|filter|guard|delete-objects', cmd): wanted = KINDS['ObjectId']          # searches and counts take buildings as well
        if not have and w not in OWN:
            if not loose: say(n, f'nobody has defined `{w}`{near(w, [x for x in words() if set(words()[x]) & set(wanted)] or words())}')
            return
        if w in OWN or name in OPEN: pass
        elif not set(have) & set(wanted): return say(n, f'`{cmd}` wants a {name}, and `{w}` is a {"/".join(have)}')
        if not loose and have and all(k in UNDEFINED or note.startswith('not in the game') for k, (_, note) in have.items()): say(n, f'the game does not know `{w}` by itself: write `(defconst {w} {next(iter(have.values()))[0]})` first')
        if cmd in NOT_TYPES and set(have) <= {'ClassId', 'SetId'} and have: say(n, f'`{cmd}` does not work with a class or a set such as `{w}`')

    def goal(n, cmd, w, low=1, high=16000, zero=False):
        if isinstance(w, list) or w.startswith(('"', 'sn-')): return say(n, f'`{cmd}` wants a goal here, not `{w}`')
        if w in ('with-escrow', 'without-escrow'): return say(n, f'`{cmd}` wants a goal that holds `{w}`, or 0, and not the word itself')
        if not (NUMBER.fullmatch(w) or w in own):
            return None if loose else say(n, f'nobody has defined the goal `{w}`')
        v = value(w)
        if v is None or (zero and v in (0, -1)): return
        if not low <= v <= high: return say(n, f'`{cmd}` needs a goal from {low} to {high}, and `{w}` is {v}')
        if w in own: goals.setdefault(v, {}).setdefault(w, n)

    def command(node, place, anys):
        n = node.line
        if not node: return say(n, 'empty brackets')
        cmd = node[0]
        if isinstance(cmd, list): return say(n, 'brackets inside brackets without a word in front')
        rest = node[1:]
        if cmd in LOGIC:
            if place != 'fact': say(n, f'`{cmd}` may stand only among the conditions, before `=>`')
            if len(rest) != LOGIC[cmd]: say(n, f'`{cmd}` takes exactly {"one fact" if cmd == "not" else "two facts"}, and here are {len(rest)}' + ('' if cmd == 'not' else f': nest them, `({cmd} (a) ({cmd} (b) (c)))`'))
            for x in rest: command(x, place, anys) if isinstance(x, list) else say(n, f'`{x}` needs brackets of its own')
            return
        if cmd not in commands():
            if cmd == 'if': return say(n, 'there is no `if`: the conditions stand before `=>`')
            return say(n, f'`{cmd}` is not a command of the AI language{near(cmd, commands())}')
        use, form, _ = commands()[cmd]
        if use == 'other' and cmd not in ('true', 'false', 'disable-self', 'do-nothing'): return say(n, f'`{cmd}` stands outside of rules')
        if use == 'fact' and place == 'action': return say(n, f'`{cmd}` is a condition and cannot stand after `=>`')
        if use == 'action' and place == 'fact': return say(n, f'`{cmd}` is an action and cannot stand before `=>`')
        if cmd in BROKEN: say(n, f'`{cmd}` {BROKEN[cmd]}: do not use it')
        shape = ' '.join([cmd] + [p for p, *_ in form]); rest = list(rest)
        if cmd in ('up-target-point',) and len(rest) == 4 and rest[2] in ('c:', 'g:', 's:'): form = [form[0], form[1], ('typeOp', '', False), ('UnitId', 'op', False)]          # action-train c: unit
        if cmd == 'up-change-name' and rest == ['-1']: return
        for i, (name, *_) in enumerate(form):          # a comparison may leave out the c:, and nothing else
            if name in ('compareOp', 'mathOp', 'typeOp') and i < len(rest) and isinstance(rest[i], str):
                good = {'compareOp': COMPARE, 'mathOp': MATH, 'typeOp': re.compile(r'[cgs]:')}[name]
                if not good.fullmatch(rest[i]):
                    hint = {'compareOp': ' such as `>=` or `==`', 'mathOp': ' such as `c:+` or `c:=`', 'typeOp': ', that is `c:`, `g:` or `s:`'}[name]
                    return say(n, f'`({" ".join(map(str, node))})`: the form is `({shape})`, and `{rest[i]}` stands where a {name} belongs{hint}')
        if len(rest) != len(form): return say(n, f'`{cmd}` takes {len(form)} thing{"s" * (len(form) != 1)}, and here {"is" if len(rest) == 1 else "are"} {len(rest)}: the form is `({shape})`')
        sign = 'c'
        for (name, kind, gives), w in zip(form, rest):
            if name in ('compareOp', 'mathOp', 'typeOp'): sign = w[0] if w[1:2] == ':' else 'c'; continue
            if kind == 'text':
                if isinstance(w, list) or not (w.startswith('"') or w in text): say(n, f'`{cmd}` wants a text in double quotes, not `{w}`')
                elif w.startswith('"') and not w.endswith('"') or w == '"': say(n, 'a text that is never closed')
            elif kind == 'player':
                if isinstance(w, list): say(n, f'`{cmd}` wants a player here'); continue
                wild = re.match(r'(this-any|any|every)-', w)
                if wild:
                    if wild[1] == 'this-any':
                        if place == 'fact': say(n, f'`{w}` may stand only after `=>`')
                        elif w[5:] not in anys: say(n, f'`{w}` is empty: no condition of this rule uses `{w[5:]}`')
                    elif cmd in ONE_ONLY: say(n, f'`{cmd}` needs one certain player, not `{w}`')
                    elif cmd in ANY_ONLY and wild[1] != 'any': say(n, f'`{cmd}` takes only the `any-` players')
                    elif not re.fullmatch(r'(any|every)-((human|computer)|((human|computer)-)?(ally|enemy|neutral|enemy-treaty)|player)?', w) and not loose: say(n, f'`{w}` is no kind of player')
                    if wild[1] == 'any': anys.add(w)
                elif not (w in ('my-player-number', 'target-player', 'focus-player') or re.fullmatch(r'(lobby|scenario)-player-[1-8]', w) or (value(w) is not None and 0 <= value(w) <= 8) or (w in own and own[w] is None) or loose): say(n, f'`{w}` is not a player: write 1 to 8, `my-player-number`, `any-enemy` and so on')
            elif kind == 'goal':
                pair = name == 'Point'; zero = name in ('EscrowGoalId', 'OptionGoalId', 'Point') and not gives or cmd in ('up-create-group',) or cmd == 'up-target-point'
                if cmd in FOUR: goal(n, cmd, w, 41, 15996, zero)
                else: goal(n, cmd, w, *((41, 15998) if pair else (1, 16000)), zero=zero)
            elif kind == 'sn':
                if isinstance(w, list) or not (w in numbers() or w in own or (NUMBER.fullmatch(w) and 0 <= int(w) <= 510)): say(n, f'`{w}` is not a strategic number{near(str(w), numbers())}')
            elif kind == 'op' and sign == 'g': goal(n, cmd, w)
            elif kind == 'op' and sign == 's':
                if not (w in numbers() or w in own or NUMBER.fullmatch(str(w))): say(n, f'after `s:` stands a strategic number, not `{w}`')
            elif name == 'GoalId' and cmd in ('set-goal', 'goal'): goal(n, cmd, w)
            elif name == 'SnId':
                if isinstance(w, list) or not (w in numbers() or w in own or NUMBER.fullmatch(w)): say(n, f'`{w}` is not a strategic number{near(str(w), numbers())}')
            else:
                simple(n, cmd, name, kind, w, place)
                v = value(w) if isinstance(w, str) else None
                if name == 'TimerId' and v is not None:
                    if not 1 <= v <= 100: say(n, f'timers go from 1 to 100, not {v}')
                    elif w in own: timers.setdefault(v, set()).add(w)
                if name == 'Perimeter' and v not in (None, 1, 2): say(n, 'walls have only the perimeters 1 and 2')
                if name == 'GroupId' and v is not None and not 0 <= v <= 19: say(n, f'search groups go from 0 to 19, not {v}')
                if name == 'SharedGoalId' and v is not None and not 1 <= v <= 256: say(n, f'shared goals go from 1 to 256, not {v}')
                if cmd == 'generate-random-number' and v is not None and v < 1: say(n, 'a random number below 1 crashes the game')
                if cmd == 'set-escrow-percentage' and name == 'Value' and v is not None and not 0 <= v <= 100: say(n, f'an escrow percentage goes from 0 to 100, not {v}')
        if cmd in ('enable-timer', 'up-set-timer'): started.add(str(rest[0] if cmd == 'enable-timer' else rest[1]))
        if cmd in ('timer-triggered', 'up-timer-status'): heard.setdefault(str(rest[0]), n) if cmd == 'timer-triggered' else None

    flat = lambda node: [node] + [y for x in node if isinstance(x, list) for y in flat(x)]
    after = None
    for node in root:
        if isinstance(node, tuple):
            t, n = node
            if after:
                after = None
                if t not in symbols() and not loose: say(n, f'`{t}` is no load-if symbol{near(t, symbols())}, so this part is never read')
            elif t in ('#load-if-defined', '#load-if-not-defined'): deep += 1; after = t
            elif t == '#end-if':
                deep -= 1
                if deep < 0: say(n, '`#end-if` without a `#load-if`'); deep = 0
            elif t == '#else':
                if not deep: say(n, '`#else` without a `#load-if`')
            else: say(n, f'`{t}` stands outside of all brackets')
            continue
        n = node.line; head = node[0] if node else None
        if head == 'defconst':
            if len(node) != 3: say(n, '`defconst` takes a name and a value: `(defconst gl-state 101)`'); continue
            _, name, v = node
            if isinstance(v, list) or isinstance(name, list): say(n, '`defconst` takes a name and one plain value, no sum and no command'); continue
            if NUMBER.fullmatch(name): say(n, 'a `defconst` needs a name first'); continue
            if v.startswith('"'): text.add(name); own[name] = None
            elif NUMBER.fullmatch(v):
                if not -32768 <= int(v) <= 32767: say(n, f'a `defconst` holds -32768 to 32767, not {v}')
                own[name] = int(v)
            else:
                known_id = next((i for i, _ in words().get(v, {}).values()), None)
                if v in own: own[name] = own[v]
                elif known_id is not None or v in numbers(): own[name] = int(known_id) if known_id and NUMBER.fullmatch(known_id) else None
                elif re.fullmatch(r'-?\d+\.\d+', v): say(n, f'{v}: a `defconst` holds whole numbers only'); own[name] = None
                else:
                    own[name] = None
                    if not loose: say(n, f'nobody has defined `{v}`')
        elif head in ('load', 'include'):
            if len(node) != 2 or not str(node[1]).startswith('"'): say(n, f'`{head}` takes one name in double quotes')
            elif head == 'load' and node[1].strip('"').endswith('.per'): say(n, '`load` wants the name without its ending `.per`')
            elif head == 'include' and not node[1].strip('"').endswith('.xs'): say(n, '`include` wants the name with its ending `.xs`')
            elif head == 'load': loose = True
        elif head == 'load-random': loose = True
        elif head == 'defrule':
            arrow = [i for i, x in enumerate(node) if x == '=>']
            if len(arrow) != 1: say(n, 'a rule needs exactly one `=>` between its conditions and its actions'); continue
            when, then = node[1:arrow[0]], node[arrow[0] + 1:]
            for x in when + then:
                if isinstance(x, str): say(n, f'`{x}` stands bare in a rule: every condition and every action has brackets of its own')
            when = [x for x in when if isinstance(x, list)]; then = [x for x in then if isinstance(x, list)]
            if not when: say(n, 'a rule needs at least one condition: write `(true)`')
            if not then: say(n, 'a rule needs at least one action: write `(do-nothing)`')
            total = sum(map(size, when)) + len(then)
            if total > 32: say(n, f'{total} elements in one rule; DE allows 32')
            anys = set()
            for x in when: command(x, 'fact', anys)
            for x in then: command(x, 'action', anys)
            asked = {(x[0], *[str(y) for y in x[1:]]) for w in when for x in flat(w) if x and isinstance(x[0], str)}; heads = {a[0] for a in asked}
            for x in then:
                if x and isinstance(x[0], str) and x[0] in PAIRS and not any(h.startswith(('can-', 'up-can-')) and PAIRS[x[0]].split('can-')[1].split('-')[0] in h for h in heads): say(x.line, f'`{x[0]}` in a rule that never asks `{PAIRS[x[0]]}`')
        elif isinstance(head, str) and head in commands(): say(n, f'`{head}` must stand inside a rule')
        elif head == 'deffacts' or isinstance(head, str): say(n, f'`{head}` is not a command of the AI language{near(head, [*commands(), "defrule"])}')
        else: say(n, 'brackets without a word in front')
    if deep: out.append(f'{deep} `#load-if` without its `#end-if`')
    for v, who in goals.items():
        if len(who) > 1: say(max(who.values()), f'{" and ".join(f"`{w}`" for w in who)} are the same goal, number {v}')
    for v, who in timers.items():
        if len(who) > 1: out.append(f'{" and ".join(f"`{w}`" for w in sorted(who))} are the same timer, number {v}')
    same = {str(own.get(w, w)) for w in started}
    for t, n in heard.items():
        if not loose and t not in started and str(own.get(t, t)) not in same: say(n, f'nothing ever starts the timer `{t}`')
    return out


if __name__ == '__main__':
    bad = 0
    for p in sys.argv[1:]:
        found = faults(Path(p).read_text(encoding='utf-8', errors='replace')); bad += bool(found); print(p + ':', 'no fault found' if not found else ''); [print('  ' + f) for f in found]
    sys.exit(bool(bad))
