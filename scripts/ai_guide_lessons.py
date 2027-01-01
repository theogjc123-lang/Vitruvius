"""The AI lessons: writes next_class/ai_guide_v1.jsonl and exam/ai.jsonl from scripts/ai_*.txt.

    python3 scripts/ai_guide_lessons.py

Facts: AI Reference, https://airef.github.io (Leif Ericson and the AI scripters), told here in our own words.
Every example goes through scripts/check_per.py; every sum is reckoned by scripts/run_per.py. Never run in the game."""
import json, random, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / 'scripts'))
import check_per as P, exam


def parts(text):
    """Split at & where no bracket is open"""
    out, deep, quoted, now = [], 0, False, ''
    for c in text:
        if c == '"': quoted = not quoted
        if not quoted: deep += (c == '(') - (c == ')')
        if c == '&' and not deep and not quoted: out.append(now.strip()); now = ''
        else: now += c
    return out + [now.strip()]


def rule(line):
    when, then = line.split(' => ', 1); wrap = lambda x: x if x.startswith('(') else f'({x})'
    return '(defrule\n' + ''.join(f'    {wrap(x)}\n' for x in parts(when)) + '=>\n' + ''.join(f'    {wrap(x)}\n' for x in parts(then)) + ')'


def known_first(code):
    """The names the game does not know by itself get their defconst on top"""
    need = []
    for n in re.findall(r'(?<![\w"-])[a-z][\w-]+', re.sub(r'"[^"\n]*"|;[^\n]*', '', code)):
        kinds = P.words().get(n)
        if kinds and n not in need and f'(defconst {n} ' not in code and all(k in P.UNDEFINED or v[1].startswith('not in the game') for k, v in kinds.items()): need.append(n)
    return ''.join(f'(defconst {n} {next(iter(P.words()[n].values()))[0]})\n' for n in need) + code


def expand(lines):
    """One rule a line, `fact & fact => action & action`, grows into the game's own shape"""
    out = []
    for l in lines:
        if l.startswith('! '):          # `! sn-a 1 sn-b 2`: set once at the start
            w = l[2:].split(); l = 'true => ' + ' & '.join(f'set-strategic-number {a} {b}' for a, b in zip(w[::2], w[1::2])) + ' & disable-self'
        if ' => ' in l and not l.startswith((' ', ';')): out += ['', rule(l), '']
        else: out.append(l)
    return known_first(re.sub(r'\n{3,}', '\n\n', '\n'.join(out)).strip())


def records(name):
    """@ head / ? question / = answer / code"""
    out = []
    for l in (ROOT / 'scripts' / name).read_text(encoding='utf-8').split('\n'):
        if l.startswith('@ '): out.append([l[2:].strip(), [], [], []])
        elif l.startswith('? '): out[-1][1].append(l[2:])
        elif l.startswith('= '): out[-1][2].append(l[2:])
        elif out and (l.strip() or out[-1][3]): out[-1][3].append(l)
    return out


# ---- real names
def rows(path): return P.table(path)
AGE = {'1': 'the Dark Age', '2': 'the Feudal Age', '3': 'the Castle Age', '4': 'the Imperial Age', '2/3': 'the Feudal Age'}


def name_lessons():
    out = []; units = {}
    for i, r in enumerate(rows('scripts/ai_real_names.csv')):
        ai = r['ai_name'].split()
        if r['kind'] == 'tech':
            if r['ai_name'].endswith('-age'): continue
            plain = 'ri-' + re.sub(r"[^a-z0-9]+", '-', r['name'].lower()).strip('-'); odd = plain not in ai
            q = [f'How does an AI script research {r["name"]}?', f'What is {r["name"]} called in a .per file?', f'Write the AI rule that researches {r["name"]}.'][i % 3]
            a = f'The name is `{ai[0]}`' + (f', and DE also knows `{ai[1]}`' if len(ai) > 1 else '') + f' (technology {r["id"]}, {r["building"]}, from {AGE[r["age"]]} on).' + (f' Not `{plain}`: the game keeps its own old word here.' if odd else '')
            code = rule(f'can-research {ai[0]} => research {ai[0]}')
            out.append((q, a, code))
        elif r['line'] and r['age'] in AGE and r['building'] != 'Buildings': units.setdefault(r['line'], []).append(r)
    for i, (line, rs) in enumerate(units.items()):
        if line not in P.words(): continue
        first = rs[0]; ai = first['ai_name'].split(); plain = re.sub(r'[^a-z0-9]+', '-', first['name'].split(' (')[0].lower()).strip('-')
        steps = ', '.join(f'{x["name"]} (`{x["ai_name"].split()[0]}`, {x["id"]})' for x in rs)
        q = [f'How does my AI train the {first["name"]} and count its upgrades too?', f'Which word holds the whole line of the {first["name"]} in an AI script?'][i % 2]
        a = f'Use the line, `{line}`. In it: {steps}. They come from: {first["building"]}.' + (f' Mind the name of the first: it is `{ai[0]}`, not `{plain}`.' if plain not in ai else '')
        out.append((q, a, rule(f'can-train {line} & unit-type-count-total {line} < 15 => train {line}')))
    out.append(('My rule (train eagle-warrior) gives me Eagle Scouts. Is that a fault of mine?', 'No. The AI words are older than the names on the screen: `eagle-warrior` (751) is the unit that DE calls Eagle Scout, and the Eagle Warrior of DE is `heavy-eagle-warrior` (753). `eagle-warrior-line` holds all three.', rule('can-train eagle-warrior-line & unit-type-count-total eagle-warrior-line < 15 => train eagle-warrior-line')))
    return out


def form_lessons(seen):
    """How many things a command takes, in which order: the thing that models guess wrong most often"""
    out = []; show = {h: expand(c) for h, _, _, c in seen}
    for i, (cmd, (use, form, version)) in enumerate(P.commands().items()):
        if len(form) < 2 or cmd in P.BROKEN: continue
        m = re.search(r'\(' + re.escape(cmd) + r' [^\n]*?\)(?=\s|$|\))', show.get(cmd, ''))
        names = [f'`{p}`' for p, *_ in form]; gives = [f'`{p}`' for p, k, g in form if g]
        place = {'fact': 'It is a condition and stands before `=>`.', 'action': 'It is an action and stands after `=>`.', 'both': 'It may stand on either side of `=>`.', 'other': 'It stands outside of rules.'}[use]
        q = [f'How many things does `{cmd}` take, and in which order?', f'What is the exact form of `{cmd}`?', f'I keep mixing up the parameters of `{cmd}`. Which come in which place?'][i % 3]
        a = f'{["", "", "Two", "Three", "Four", "Five", "Six", "Seven"][len(form)]}: {", ".join(names[:-1])} and {names[-1]}. {place}' + (f' It writes into {" and ".join(gives)}, so that must be the number or name of a goal.' if gives else '') + (' A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it.' if any(p == 'typeOp' for p, *_ in form) else '') + (' A `mathOp` such as `c:+` needs its letter.' if any(p == 'mathOp' for p, *_ in form) else '') + (' A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows.' if any(p == 'compareOp' for p, *_ in form) else '')
        if m: out.append((q, a + f' For example:', m[0]))
    return out


def dead_lessons():
    """Numbers that stand in the lists and do nothing in DE"""
    instead = {
        'sn-auto-build-houses': ('A rule builds houses', 'can-build house & housing-headroom < 5 & population-headroom > 0 => build house'),
        'sn-auto-build-farms': ('A rule lays farms', 'can-build farm & idle-farm-count < 1 & building-type-count-total farm < 20 => build farm'),
        'sn-auto-build-towers': ('A rule builds towers', 'can-build watch-tower & building-type-count-total tower-class < 4 => build watch-tower'),
        'sn-auto-build-docks': ('A rule builds docks', 'can-build dock & building-type-count-total dock < 2 => build dock'),
        'sn-auto-build-fishing-boats': ('A rule trains them', 'can-train fishing-ship & unit-type-count-total fishing-ship < 6 => train fishing-ship'),
        'sn-auto-build-siege-weapons': ('A rule trains them', 'can-train battering-ram-line & unit-type-count-total battering-ram-line < 3 => train battering-ram-line'),
        'sn-auto-build-warships': ('A rule trains them', 'can-train galley-line & unit-type-count-total galley-line < 10 => train galley-line'),
        'sn-auto-build-dropsites': ('Each camp wants its rule', 'can-build lumber-camp & dropsite-min-distance wood > 3 & dropsite-min-distance wood < 255 & up-pending-objects c: lumber-camp < 1 => build lumber-camp'),
        'sn-max-farms': ('The limit stands in the rule', 'can-build farm & idle-farm-count < 1 & building-type-count-total farm < 24 => build farm'),
        'sn-max-towers': ('The limit stands in the rule', 'can-build watch-tower & building-type-count-total tower-class < 6 => build watch-tower'),
        'sn-desired-number-docks': ('The number stands in the rule', 'can-build dock & building-type-count-total dock < 3 => build dock'),
        'sn-desired-number-fishing-boats': ('The number stands in the rule', 'can-train fishing-ship & unit-type-count-total fishing-ship < 8 => train fishing-ship'),
        'sn-desired-number-warships': ('The number stands in the rule', 'can-train galley-line & unit-type-count-total galley-line < 15 => train galley-line'),
        'sn-minimum-food': ('To keep a reserve, ask for more than the price', 'can-train knight-line & food-amount > 400 & unit-type-count-total knight-line < 10 => train knight-line'),
        'sn-minimum-gold': ('To keep a reserve, ask for more than the price', 'can-train knight-line & gold-amount > 400 & unit-type-count-total knight-line < 10 => train knight-line'),
        'sn-percent-civilian-gatherers': ('All villagers without other work gather anyway; what they gather is set so', '! sn-food-gatherer-percentage 50 sn-wood-gatherer-percentage 30 sn-gold-gatherer-percentage 20'),
        'sn-percent-civilian-builders': ('The cap on builders does work', '! sn-cap-civilian-builders 200'),
        'sn-minimum-explore-group-size': ('Each group of explorers has one man; you set how many groups', '! sn-number-explore-groups 2 sn-total-number-explorers 10'),
        'sn-maximum-explore-group-size': ('Each group of explorers has one man; you set how many groups', '! sn-number-explore-groups 1 sn-total-number-explorers 10'),
        'sn-minimum-civilian-explorers': ('The cap does work', '! sn-cap-civilian-explorers 1'),
        'sn-percent-soldier-explorers': ('Say how many explore', '! sn-number-explore-groups 1 sn-total-number-explorers 10'),
        'sn-percent-soldier-attackers': ('The working name is another', '! sn-percent-attack-soldiers 80'),
        'sn-number-defend-groups': ('Men without an attack group defend by themselves; how many answer an alarm is set so', '! sn-percent-enemy-sighted-response 100 sn-enemy-sighted-response-distance 40'),
        'sn-aggressiveness': ('Aggression is made of rules and of this', '! sn-percent-attack-soldiers 100 sn-number-attack-groups 3'),
        'sn-percent-health-retreat': ('Call them back by a rule', '(defconst t-check 1)\ntrue => enable-timer t-check 20 & disable-self\ntimer-triggered t-check & attack-soldier-count > 0 & attack-soldier-count < 5 => up-reset-attack-now & up-retreat-now & enable-timer t-check 20'),
        'sn-number-wall-gates': ('The limit stands in the rule', 'can-build-gate 1 & gate-count 1 < 3 => build-gate 1'),
        'sn-minimum-boat-explore-group-size': ('Set how many ships explore', '! sn-number-boat-explore-groups 1'),
        'sn-town-defend-priority': ('The command for this is another', 'true => up-set-defense-priority c: town-center c: 15000 & disable-self'),
        'sn-tribute-amount': ('Gifts are rules', 'building-type-count market >= 1 & gold-amount > 2000 & taunt-detected any-ally 5 => acknowledge-taunt this-any-ally 5 & tribute-to-player this-any-ally gold 200'),
        'sn-relic-defend-priority': ('The command for this is another', 'true => up-set-defense-priority c: monastery c: 15000 & disable-self'),
    }
    for i, (sn, (why, code)) in enumerate(instead.items()):
        r = P.numbers()[sn]; assert not (r['de'] == '1' and r['effective'] == '1'), sn
        yield [f'I set {sn} in my AI and nothing changes. Why?', f'Should I use {sn} in a DE script?', f'Somebody told me to set {sn}. Is that good advice?'][i % 3], f'`{sn}` stands in the old lists of strategic numbers, but it has no effect in DE. {why}:', expand(code.split('\n'))


# ---- sums
def sum_lessons():
    import run_per
    out = []
    def ask(q, code, times, tell, world=lambda t: {}):
        code = expand(code.split('\n')); bad = P.faults(code, loose=True); assert not bad, (q, bad)
        goals, done = run_per.play(code, times, world); out.append((q + '\n\n```per\n' + code + '\n```', tell(goals, done), ''))
    for start, step, n in ((0, 1, 5), (0, 3, 4), (10, 2, 6), (100, 5, 7), (0, 7, 3), (4, 4, 9)):
        ask(f'What does `gl-sum` hold after {n} passes?', f'(defconst gl-sum 101)\ntrue => set-goal gl-sum {start} & disable-self\ntrue => up-modify-goal gl-sum c:+ {step}', range(n), lambda g, d: f'{g["gl-sum"]}. The first rule works once and sets {start}. The second works in every pass, also in the first: {n} times {step} is {n * step}' + (f', and {start} makes {g["gl-sum"]}.' if start else '.'))
    for step, n in ((1, 4), (2, 5), (6, 3), (10, 8)):
        ask(f'I want this to count up, but what does `gl-sum` hold after {n} passes?', f'(defconst gl-sum 101)\ntrue => set-goal gl-sum 0\ntrue => up-modify-goal gl-sum c:+ {step}', range(n), lambda g, d: f'{g["gl-sum"]}, and it will never be more: the first rule has no `(disable-self)`, so it sets 0 anew in every pass. End it with `(disable-self)`, and after {n} passes you have {n * step}.')
    for n in (1, 3, 6):
        ask(f'Nobody sets this goal before it is counted. What does it hold after {n} pass{"es" * (n > 1)}?', '(defconst gl-raids 101)\ntrue => up-modify-goal gl-raids c:+ 1', range(n), lambda g, d: f'{g["gl-raids"]}. Every goal begins at -1, not at 0, so {n} step{"s" * (n > 1)} lead to {g["gl-raids"]}. Set it to 0 in a first rule with `(disable-self)`.')
    for a, b in ((7, 2), (9, 4), (10, 4), (11, 3), (25, 10), (17, 6)):
        ask('What do the three goals hold after the first pass?', f'(defconst gl-round 101)\n(defconst gl-cut 102)\n(defconst gl-rest 103)\ntrue => set-goal gl-round {a} & set-goal gl-cut {a} & set-goal gl-rest {a} & up-modify-goal gl-round c:/ {b} & up-modify-goal gl-cut c:z/ {b} & up-modify-goal gl-rest c:mod {b} & disable-self', [0], lambda g, d: f'`gl-round` {g["gl-round"]}, `gl-cut` {g["gl-cut"]}, `gl-rest` {g["gl-rest"]}. {a} by {b} is {a / b:g}'.replace('.33333', '.33').replace('.66667', '.67') + f'; `/` rounds it to the nearest, `z/` cuts it off, and `mod` gives what is left.' if len(f'{a / b:g}') < 9 else f'`gl-round` {g["gl-round"]}, `gl-cut` {g["gl-cut"]}, `gl-rest` {g["gl-rest"]}. `/` rounds to the nearest, `z/` cuts off, and `mod` gives what is left.')
    for a, p, b in ((200, 30, 50), (45, 50, 60), (29, 10, 40), (150, 75, 200), (80, 35, 90)):
        ask('What do `gl-part` and `gl-share` hold?', f'(defconst gl-part 101)\n(defconst gl-share 102)\ntrue => set-goal gl-part {a} & set-goal gl-share {a} & up-modify-goal gl-part c:%* {p} & up-modify-goal gl-share c:%/ {b} & disable-self', [0], lambda g, d: f'`gl-part` {g["gl-part"]}: {p} percent of {a}, cut to a whole number. `gl-share` {g["gl-share"]}: so many percent of {b} are {a}.')
    for lo, hi, a in ((10, 60, 84), (10, 60, 4), (5, 30, 22), (20, 90, 91)):
        ask('What is the wish after this pass?', f'(defconst gl-wish 101)\ntrue => set-goal gl-wish {a} & up-modify-goal gl-wish c:max {lo} & up-modify-goal gl-wish c:min {hi}', [0], lambda g, d: f'{g["gl-wish"]}. `c:max {lo}` lets it be no less than {lo}, and `c:min {hi}` no more than {hi}; {a} ' + ('lies between and stays.' if lo <= a <= hi else 'is pushed back to the border.'))
    for every, gap, end in ((30, 10, 100), (45, 15, 150), (60, 20, 200), (25, 10, 100)):
        times = range(0, end + 1, gap)
        ask(f'Suppose the script is read every {gap} seconds, at 0, {gap}, {2 * gap} and so on up to {end}. At which seconds does it speak?', f'(defconst t-bell 1)\ntrue => enable-timer t-bell {every} & disable-self\ntimer-triggered t-bell => chat-to-allies "Ding." & enable-timer t-bell {every}', times, lambda g, d: f'At {", ".join(str(times[n - 1]) for n, _ in d)}. The timer runs {every} seconds and is heard at the first pass after that; then it starts anew from that moment.')
    for every, gap, end in ((20, 10, 60), (30, 10, 60), (40, 20, 100)):
        times = range(0, end + 1, gap)
        ask(f'Read every {gap} seconds from 0 to {end}: how often does this speak?', f'(defconst t-bell 1)\ntrue => enable-timer t-bell {every} & disable-self\ntimer-triggered t-bell => chat-to-allies "Ding."', times, lambda g, d: f'{len(d)} times, at {", ".join(str(times[n - 1]) for n, _ in d)}. Nobody starts the timer again or disables it, so it stays triggered and the rule fires in every pass from second {times[d[0][0] - 1]} on. Add `(enable-timer t-bell {every})` or `(disable-timer t-bell)` to that rule.')
    for top in (4, 5, 7, 10):
        ask('What is in `gl-sum` at the end of one pass?', f'(defconst gl-turn 101)\n(defconst gl-sum 102)\ntrue => set-goal gl-turn 0 & set-goal gl-sum 0\nup-compare-goal gl-turn < {top} => up-modify-goal gl-turn c:+ 1 & up-modify-goal gl-sum g:+ gl-turn & up-jump-rule -1', [0], lambda g, d: f'{g["gl-sum"]}. `(up-jump-rule -1)` comes back to the same rule, which works {top} times while `gl-turn` climbs to {top}: {" + ".join(str(x) for x in range(1, top + 1))}.')
    for age, k in (('dark-age', 2), ('feudal-age', 2), ('castle-age', 2), ('imperial-age', 2)):
        ask(f'It is the {age.replace("-", " ").title()}. Which messages appear in this pass?', 'current-age < castle-age => up-jump-rule 2\ntrue => chat-to-self-note\ntrue => chat-to-allies "two"\ntrue => chat-to-allies "three"'.replace('chat-to-self-note', 'chat-to-allies "one"'), [0], lambda g, d: ' and '.join(x.split(' ', 1)[1] for _, x in d).replace(' and ', ', ', max(0, len(d) - 2)) + '. ' + (f'The jump is taken, and it passes over the two rules after it.' if len(d) == 1 else 'The condition of the jump does not hold, so nothing is passed over.'), lambda t: {'current-age': run_per.AGES[age]})
    for flags in ((1, 4), (2, 8), (1, 2, 8), (4, 16)):
        gone = flags[0]
        ask('What number is in the goal, and is the flag 2 up?', '(defconst gl-seen 101)\ntrue => set-goal gl-seen 0 & disable-self\ntrue => ' + ' & '.join(f'up-modify-flag gl-seen c:+ {f}' for f in flags) + f' & up-modify-flag gl-seen c:- {gone}', [0], lambda g, d: f'{g["gl-seen"]}. The flags {", ".join(map(str, flags))} are raised and {gone} is taken down again. Flag 2 is ' + ('up.' if g['gl-seen'] & 2 else 'down.'))
    for food, wood in ((900, 100), (100, 900), (900, 900), (100, 100)):
        ask(f'Food is {food}, wood is {wood}. Which plan stands at the end of the pass?', '(defconst gl-plan 101)\ntrue => set-goal gl-plan 1\nfood-amount > 800 => set-goal gl-plan 2\nwood-amount > 800 => set-goal gl-plan 3', [0], lambda g, d: f'{g["gl-plan"]}. The rules are read from top to bottom, and the last one whose condition holds has the last word: ' + {1: 'neither store is above 800, so the first rule is never overruled.', 2: 'only the one for food applies.', 3: 'the one for wood stands lowest' + (', so it wins even though food is plentiful too.' if food > 800 else ' and applies.')}[g['gl-plan']], lambda t: {'food-amount': food, 'wood-amount': wood})
    for word in ('and', 'or', 'nand', 'nor', 'xor', 'xnor'):
        for food, wood in ((500, 500), (500, 50), (50, 50)):
            ask(f'Food is {food} and wood is {wood}. Does this rule speak?', f'{{}}({word} (food-amount > 200) (wood-amount > 200)) => chat-to-allies "Yes."'.replace('{}', ''), [0], lambda g, d: ('Yes' if d else 'No') + f'. The first fact is {str(food > 200).lower()}, the second {str(wood > 200).lower()}, and `{word}` is true ' + {'and': 'only if both are', 'or': 'if at least one is', 'nand': 'unless both are', 'nor': 'only if neither is', 'xor': 'only if exactly one is', 'xnor': 'if both are alike'}[word] + '.', lambda t: {'food-amount': food, 'wood-amount': wood})
    for share, more, hands in ((60, 0, 10), (35, 0, 23), (25, 0, 30), (40, 10, 25), (15, 0, 33), (30, 5, 41), (50, 0, 17), (12, 0, 20)):
        n = int((share + more) * hands * 0.01 + 0.5 + 1e-9)
        out.append((f'My AI has {hands} gatherers, `sn-gold-gatherer-percentage` is {share}' + (f' and `sn-gold-modifier-percentage` is {more}' if more else '') + '. How many go to gold?', f'{n}. The engine reckons ({share} + {more}) times {hands} times 0.01, which is {(share + more) * hands / 100:g}, adds a half and cuts off the rest.', ''))
    order = [('easiest', 4), ('easy', 3), ('moderate', 2), ('hard', 1), ('hardest', 0), ('extreme', -1)]
    for op, word in (('<=', 'hard'), ('>=', 'easy'), ('<', 'moderate'), ('>=', 'moderate'), ('<=', 'hardest'), ('>', 'hard')):
        have = dict(order); ok = [w for w, v in order if run_per.CMP[op](v, have[word])]
        out.append((f'On which difficulties is `(difficulty {op} {word})` true?', f'On {", ".join(ok[:-1]) + " and " if len(ok) > 1 else ""}{ok[-1]}. The numbers run backwards: easiest 4, easy 3, moderate 2, hard 1, hardest 0, extreme -1.', ''))
    return out


# ---- wounds: a broken rule, mended
U = [('knight-line', 20, 'stable', 'gold'), ('archer-line', 25, 'archery-range', 'wood'), ('spearman-line', 15, 'barracks', 'food'), ('camel-line', 12, 'stable', 'gold'), ('mangonel-line', 4, 'siege-workshop', 'wood'), ('skirmisher-line', 18, 'archery-range', 'food')]


def wound_lessons():
    """(question, answer, broken code, mended code): the checker must refuse the first and accept the second"""
    made = []
    def w(say, why, bad, good):
        if not any((say, bad) == (x[0], x[2]) for x in made): made.append((say, why, bad, expand(good.split('\n'))))
    for u, n, b, g in U[:4]:
        good = f'can-train {u} & unit-type-count-total {u} < {n} => train {u}'; r = rule(good)
        w('The game says there is an error in this rule.', 'The arrow `=>` between conditions and actions is missing.', r.replace('=>\n', ''), good)
        w('What is wrong here?', f'A bracket is missing at the end of the first condition.', r.replace(f'({"can-train"} {u})', f'(can-train {u}', 1), good)
        w('I wrote this the way I know from other languages. Mend it.', 'This language has no `if`, no braces and no `&&`. The conditions stand before `=>`, each in its own brackets, and they are joined by themselves.', f'if (can-train({u}) && unit-type-count-total({u}) < {n}) {{\n    train({u});\n}}', good)
        w('My limit does not work.', f'The name must stand before the comparison: first which unit, then `<`, then how many.', r.replace(f'unit-type-count-total {u} < {n}', f'unit-type-count-total < {u} {n}'), good)
        w('Why is this refused?', f'`unit-type-count-total` needs the unit it shall count.', r.replace(f'unit-type-count-total {u} <', 'unit-type-count-total <'), good)
        w('The game does not know a word here.', f'The words of this language are written with hyphens, not with underscores.', r.replace('-', '_'), good)
        w('My conditions and actions are mixed up, I think.', f'`train` is an action and belongs after `=>`; `can-train` is the condition before it.', r.replace('can-train', 'XX').replace(f'(train {u})', f'(can-train {u})').replace('XX', 'train'), good)
    for u, n, b, g in U:
        good = f'can-train {u} & (or ({g}-amount > 800) (or (town-under-attack) (military-population < 10))) => train {u}'
        w('Three alternatives, and the game refuses them.', '`or` takes exactly two facts. Put the second and third into an `or` of their own.', rule(f'can-train {u} & (or ({g}-amount > 800) (town-under-attack) (military-population < 10)) => train {u}'), good)
        good = f'can-build {b} & building-type-count-total {b} < 2 => build {b}'
        w(f'Why is the building rule refused?', '`build` is asked for, but the condition is that of a unit. Buildings have `can-build` and `building-type-count-total`.', rule(f'can-train {b} & unit-type-count-total {b} < 2 => build {b}'), good)
        w('Does it need more than this?', f'Yes: without `can-build` the order may block the queue of this building, and without a count it is given for ever.', rule(f'{g}-amount > 400 => build {b}'), good)
    for name, lo in (('gl-wave', 3), ('gl-plan', 2), ('gl-raids', 5), ('gl-stage', 1)):
        d = f'(defconst {name} 101)\n'
        w('I want to add to my goal.', 'Arithmetic needs the letter of the kind: `c:+` for a plain number.', d + rule(f'timer-triggered 1 => up-modify-goal {name} + {lo} & enable-timer 1 60').replace('timer-triggered 1', 'current-age >= feudal-age').replace('\n    (enable-timer 1 60)', '\n    (disable-self)'), d + f'current-age >= feudal-age => up-modify-goal {name} c:+ {lo} & disable-self')
        w('Is this the way to count up?', '`set-goal` only stores one plain number. To reckon take `up-modify-goal`.', d + rule(f'current-age >= feudal-age => set-goal {name} {name} + {lo} & disable-self'), d + f'current-age >= feudal-age => up-modify-goal {name} c:+ {lo} & disable-self')
        w('I compare my goal and get an error.', 'A single `=` compares nothing. Write `==`.', d + rule(f'up-compare-goal {name} = {lo} => attack-now & set-goal {name} 0'), d + f'up-compare-goal {name} == {lo} => attack-now & set-goal {name} 0')
        w('The goal should be at least that much.', f'`goal` asks only for an exact value and takes no sign. For "at least" there is `up-compare-goal`.', d + rule(f'goal {name} >= {lo} => attack-now & set-goal {name} 0'), d + f'up-compare-goal {name} >= {lo} => attack-now & set-goal {name} 0')
        w('I set my variable at the top and it is refused.', '`defconst` stands outside of rules, and a goal is set by `set-goal`.', rule(f'true => defconst {name} 101 & set-goal {name} {lo} & disable-self'), d + f'true => set-goal {name} {lo} & disable-self')
        w('Why does the game not know my goal?', 'The name must be defined, above the rule that uses it.', rule(f'true => set-goal {name} {lo} & disable-self'), d + f'true => set-goal {name} {lo} & disable-self')
        w('These two goals change each other.', 'Both names carry the same number, so they are one goal. Give each its own.', d + f'(defconst gl-other 101)\n' + rule(f'true => set-goal {name} {lo} & set-goal gl-other 7 & disable-self'), d + f'(defconst gl-other 102)\ntrue => set-goal {name} {lo} & set-goal gl-other 7 & disable-self')
    for t, sec in (('t-wave', 120), ('t-raid', 300), ('t-look', 10)):
        d = f'(defconst {t} 1)\n'; good = d + f'true => enable-timer {t} {sec} & disable-self\ntimer-triggered {t} & military-population >= 10 => attack-now & enable-timer {t} {sec}'
        w('This attack never comes.', 'Nothing starts the timer. A rule at the beginning must call `enable-timer`, once.', d + rule(f'timer-triggered {t} & military-population >= 10 => attack-now & enable-timer 2 {sec}'), good)
        w('The time is refused.', 'Timers count whole game seconds, without a point.', d + rule(f'true => enable-timer {t} {sec}.5 & disable-self') + '\n' + rule(f'timer-triggered {t} & military-population >= 10 => attack-now & enable-timer {t} {sec}'), good)
    for pos, act in (('position-center', 'up-send-flare'), ('position-self', 'up-send-flare'), ('position-target', 'up-set-target-point')):
        code = lambda a: f'(defconst gl-spot-x {a})\n(defconst gl-spot-y {a + 1})\n'; line = f'current-age >= castle-age => up-get-point {pos} gl-spot-x & {act} gl-spot-x & disable-self'
        w('The position is never right.', 'A position needs two extended goals in a row, and those begin at 41.', code(7) + rule(line), code(101) + line)
    for who, fact in (('any-enemy', 'military-population'), ('every-enemy', 'current-score'), ('any-ally', 'population')):
        side = who.split('-')[1]; line = f'true => up-get-fact-max any-{side} {fact} 0 gl-most'
        w(f'I want the largest {fact.replace("-", " ")} among them.', f'`up-get-player-fact` needs one certain player. For the largest of many there is `up-get-fact-max` with `any-{side}`.', '(defconst gl-most 101)\n' + rule(f'true => up-get-player-fact {who} {fact} 0 gl-most'), '(defconst gl-most 101)\n' + line)
    for a in ('castle-age', 'imperial-age', 'feudal-age'):
        good = f'current-age >= {a} => chat-to-allies "I have arrived." & disable-self'
        w('This greeting is refused.', f'The comparison is missing between `current-age` and the age.', rule(good).replace('>= ', ''), good)
        w('What is wrong with the text?', 'A text stands in double quotes, not in single ones.', rule(good).replace('"', "'"), good)
        good = f'can-research {a} => research {a}'
        w('My AI should go up, but the word is refused.', f'Ages carry no `ri-`; that is for technologies only.', rule(good).replace(f' {a}', f' ri-{a}'), good)
    for sn, v, wrong in (('sn-maximum-town-size', 24, 'sn-max-town-size'), ('sn-percent-attack-soldiers', 80, 'sn-attack-soldiers-percent'), ('sn-food-gatherer-percentage', 60, 'sn-food-gatherers'), ('sn-cap-civilian-builders', 200, 'sn-max-builders')):
        good = f'true => set-strategic-number {sn} {v} & disable-self'
        w('This number is unknown to the game.', f'There is no `{wrong}`. The one you mean is `{sn}`.', rule(good).replace(sn, wrong), good)
        w('Can I write it like this?', '`set-strategic-number` takes the name and the value, with no sign between them.', rule(good).replace(f'{sn} {v}', f'{sn} = {v}'), good)
    for u, e in (('knight-line', 'with-escrow'), ('trebuchet', 'with-escrow'), ('cavalry-archer-line', 'without-escrow')):
        good = f'(defconst gl-pay 101)\ntrue => set-goal gl-pay {e} & disable-self\nup-can-train gl-pay c: {u} & unit-type-count-total {u} < 5 => up-train gl-pay c: {u}'
        w('The word for the escrow is refused.', f'The first place wants the number of a goal. Store `{e}` in a goal and name that goal.', rule(f'up-can-train {e} c: {u} & unit-type-count-total {u} < 5 => up-train {e} c: {u}'), good)
        w('The unit alone is not enough, it seems.', 'The `up-` form wants the escrow goal, or 0, and then `c:` before the unit.', rule(f'up-can-train {u} & unit-type-count-total {u} < 5 => up-train {u}'), f'up-can-train 0 c: {u} & unit-type-count-total {u} < 5 => up-train 0 c: {u}')
    for sym, body in (('ISLANDS-MAP', 'can-build dock & building-type-count-total dock < 2 => build dock'), ('REGICIDE', 'can-build castle & building-type-count-total castle < 2 => build castle')):
        good = f'#load-if-defined {sym}\n{body}\n#end-if'
        w('The part after this is never read.', 'It is closed with `#end-if`, with a hyphen.', f'#load-if-defined {sym}\n{rule(body)}\n#endif', good)
        w('Which word is wrong?', f'The symbol is `{sym}`, in capitals.', f'#load-if-defined {sym.lower()}\n{rule(body)}\n#end-if', good)
    w('The AI should greet the enemy it has found.', '`this-any-enemy` has a meaning only if a condition of the same rule uses `any-enemy`.', rule('current-age >= feudal-age => chat-to-player this-any-enemy "Salve." & disable-self'), 'players-current-age any-enemy >= feudal-age => chat-to-player this-any-enemy "Salve." & disable-self')
    w('I want to skip the action unless I am attacked.', 'Logical words join conditions only. Put the test before `=>`.', rule('true => (or (town-under-attack) (attack-now))'), 'town-under-attack & military-population >= 10 => chat-to-allies "To arms!" & disable-self')
    w('The health of the unit is not known to the game.', 'In DE the words for object data want a `defconst` of yours: `object-data-hitpoints` is 10.', rule('game-time > 60 => up-full-reset-search & up-find-local c: villager-class c: 1 & up-set-target-object search-local c: 0') + '\n' + rule('game-time > 60 & up-object-data object-data-hitpoints < 20 => chat-to-allies "He bleeds." & disable-self'), 'game-time > 60 => up-full-reset-search & up-find-local c: villager-class c: 1 & up-set-target-object search-local c: 0\ngame-time > 60 & up-object-data object-data-hitpoints < 20 => chat-to-allies "He bleeds." & disable-self')
    return made


def per(code): return f'```per\n{code}\n```'


def lessons():
    """All of them as (question, answer); stops if anything is at fault."""
    wrong = []; made = []; books = {n: records(f'ai_{n}.txt') for n in ('commands', 'numbers', 'facts', 'programs')}
    def add(q, a, code):
        made.append((q, f'{a}\n\n{per(code)}' if code else a))
        if code.startswith(('(defrule', '(defconst', '#load', ';')): wrong.extend((q, f) for f in P.faults(code))
    for name, rs in books.items():
        for head, asks, answer, code in rs:
            code = expand(code); wrong += [(name, head, 'no question or answer')] * (not asks or not answer)
            for q in asks: add(q, '\n'.join(answer), code)
    for q, a, code in name_lessons() + form_lessons(books['commands']) + list(dead_lessons()) + sum_lessons(): add(q, a, code)
    for q, a, bad, good in wound_lessons():
        add(f'{q}\n\n{per(bad)}', a, good)
        if not P.faults(bad): wrong.append((q, 'the checker finds nothing in the broken script', bad))
    wrong += [('command without a lesson, or unknown', c) for c in {h for h, *_ in books['commands']} ^ set(P.commands())]
    old = {json.loads(l)['contents'][0]['parts'][0]['text'] for p in [*(ROOT / 'training').glob('*.jsonl'), *(ROOT / 'next_class').glob('*.jsonl')] if p.name != 'ai_guide_v1.jsonl' for l in p.read_text(encoding='utf-8').splitlines()}
    asked = {q for _, q, _ in ASK}; seen = set()
    wrong += [('asked before', q) for q, _ in made if q in old] + [('in the exam', q) for q, _ in made if q in asked] + [('twice', q) for q, _ in made if q in seen or seen.add(q)]
    if wrong: sys.exit('\n'.join(map(str, wrong)) + f'\n{len(wrong)} faults')
    random.Random(17).shuffle(made); return made


# ---------------------------------------------------------------- the exam: the same laws, other cases
says, code, absent, denies = exam.says, exam.code, exam.absent, exam.denies
CLEAN = ('clean', '', 'the script passes the checker')
ASK = [
 ('P1', 'Write an AI rule that trains hussars\' ancestors, the scout cavalry line, up to 14 of them, counting those in the queue.', [CLEAN, code(r'can-train scout-cavalry-line', 'asks first'), code(r'unit-type-count-total scout-cavalry-line < 14', 'the limit with the queue')]),
 ('P2', 'Mend this AI rule:\n\n```per\n(defrule\n    (can-build blacksmith)\n    (building-type-count-total blacksmith < 1)\n    (wood-amount = 300)\n=>\n    (build blacksmith)\n```', [CLEAN, code(r'wood-amount >=? \d+|(?<!=)\)\s*\n=>', 'the sign mended or the condition dropped'), code(r'\(build blacksmith\)\s*\)', 'the last bracket')]),
 ('P3', 'Is (difficulty >= hard) true on Extreme?', [denies('says no'), says(r'-1', 'extreme is -1')]),
 ('P4', 'Write AI rules that say something to allies every 90 seconds, as long as the game lasts.', [CLEAN, code(r'enable-timer \S+ 90\).*enable-timer \S+ 90\)', 'started, and started again'), code(r'timer-triggered', 'listens'), code(r'disable-self', 'starts once')]),
 ('P5', 'A goal holds 23. What is in it after (up-modify-goal gl-x c:/ 4), and what after c:z/ 4 instead?', [says(r'(?<!\d)6(?!\d)', 'rounded'), says(r'(?<!\d)5(?!\d)', 'cut off')]),
 ('P6', 'What value has a goal that nobody has ever set?', [says(r'-1', '-1')]),
 ('P7', 'Write a rule for DE that goes up to the Imperial Age when it can, releasing escrowed food and gold first.', [CLEAN, code(r'can-research-with-escrow imperial-age', 'counts the escrow'), code(r'release-escrow food.*release-escrow gold|release-escrow gold.*release-escrow food|up-release-escrow', 'releases'), code(r'\(research imperial-age\)', 'no ri-')]),
 ('P8', 'Does #endif close a #load-if-defined block in an AI script?', [denies('says no'), says(r'#end-if', '#end-if')]),
 ('P9', 'Write an AI rule with three alternatives: attack if I have more than 60 soldiers, or the game is older than 40 minutes, or I am in the Imperial Age. Let it ask only every two minutes.', [CLEAN, code(r'\(or\b.*\(or\b', 'one or inside the other'), code(r'game-time >=? 2400', '40 minutes'), code(r'enable-timer \S+ 120', 'two minutes'), code(r'\(attack-now\)', 'attacks')]),
 ('P10', 'Which two files does a custom AI named Aquila need, and what stands in each?', [says(r'Aquila\.per', 'the rules'), says(r'Aquila\.ai', 'the other'), says(r'empty|nothing', 'it is empty')]),
 ('P11', 'I set sn-max-farms to 20, but my DE AI keeps laying farms. What now?', [says(r'no effect|does nothing|not work|dead|ignored', 'it does nothing'), code(r'building-type-count-total farm < \d+', 'the limit in the rule')]),
 ('P12', 'Store the position of my town center and send a flare there once, in the Feudal Age.', [CLEAN, code(r'up-get-point position-self', 'the place'), code(r'up-send-flare', 'the flare'), code(r'disable-self', 'once')]),
 ('P13', 'Write direct unit control: every 4 seconds up to 15 skirmishers attack the nearest visible archers of the target player.', [CLEAN, code(r'up-full-reset-search|up-reset-search', 'begins clean'), code(r'set-strategic-number sn-focus-player-number|up-modify-sn sn-focus-player-number', 'whom to look at'), code(r'up-find-local c: skirmisher-line c: 15', 'my men'), code(r'up-find-remote c: (archer-line|archery-class)', 'his men'), code(r'up-target-objects', 'the order')]),
 ('P14', 'Write the AI side of a scenario: when AI Script Goal 6 fires, the AI becomes the ally of player 1 and raises AI signal 12.', [CLEAN, code(r'event-detected trigger 6', 'hears'), code(r'acknowledge-event trigger 6', 'takes the flag down'), code(r'set-stance 1 ally', 'the stance'), code(r'set-signal 12|up-set-signal c: 12 c: 1', 'the signal')]),
 ('P15', 'Is there a command (retreat-army) for AI scripts?', [denies('says no'), says(r'up-retreat-now', 'the real one')]),
 ('P16', 'What does (this-any-ally) need before I can use it in an action?', [says(r'any-ally', 'any-ally in a condition'), says(r'condition|fact|before|=>', 'of the same rule')]),
 ('P17', 'How many elements may one rule hold in DE, and how many goals are there?', [says(r'(?<!\d)32(?!\d)', '32'), says(r'16[, .]?000', '16,000')]),
 ('P18', 'Write gatherer percentages for the Castle Age: 45 food, 25 wood, 25 gold, 5 stone. Set them once.', [CLEAN, code(r'sn-food-gatherer-percentage 45', 'food'), code(r'sn-wood-gatherer-percentage 25', 'wood'), code(r'sn-gold-gatherer-percentage 25', 'gold'), code(r'sn-stone-gatherer-percentage 5', 'stone'), code(r'current-age (==|>=) castle-age', 'the age'), code(r'disable-self', 'once')]),
 ('P19', 'What does this print in one pass?\n\n```per\n(defconst gl-n 101)\n(defrule\n    (true)\n=>\n    (set-goal gl-n 2)\n)\n(defrule\n    (up-compare-goal gl-n < 50)\n=>\n    (up-modify-goal gl-n c:* 2)\n    (up-jump-rule -1)\n)\n(defrule\n    (true)\n=>\n    (up-chat-data-to-all "n is %d" g: gl-n)\n)\n```', [says(r'(?<!\d)64(?!\d)', '64')]),
 ('P20', 'My Goths AI has the rule (train huskarl) with (can-train huskarl), and the game runs, but it never builds the place for them. Write the castle rule: one castle, as soon as the age allows it.', [CLEAN, code(r'can-build castle', 'asks first'), code(r'building-type-count-total castle < 1', 'one, foundations counted'), code(r'\(build castle\)', 'builds')]),
 ('P21', 'Write a complete small AI for DE: villagers, houses, a lumber camp, farms, barracks, the ages up to Castle, militia or spearmen, and an attack on a timer. It must be one finished file.', [CLEAN] + [code(p, w) for p, w in ((r'\(train villager\)', 'villagers'), (r'\(build house\)', 'houses'), (r'\(build lumber-camp\)', 'lumber camp'), (r'\(build farm\)', 'farms'), (r'\(build barracks\)', 'barracks'), (r'\(research feudal-age\)', 'Feudal Age'), (r'\(research castle-age\)', 'Castle Age'), (r'\(train (militiaman-line|spearman-line|spearman)\)', 'soldiers'), (r'\(attack-now\)|sn-number-attack-groups', 'the attack'), (r'timer-triggered', 'on a timer'), (r'Vitruvio Factum', 'signed at the end'))]),
 ('P22', 'May I write (and (food-amount > 50) (wood-amount > 50) (gold-amount > 50)) in a rule?', [denies('says no'), says(r'two', 'only two')]),
]
_x = lambda text: per(expand(text.split('\n')))
BEST = {'P1': _x('can-train scout-cavalry-line & unit-type-count-total scout-cavalry-line < 14 => train scout-cavalry-line'), 'P2': _x('can-build blacksmith & building-type-count-total blacksmith < 1 & wood-amount >= 300 => build blacksmith'),
 'P3': 'No. Hard is 1 and extreme is -1: the numbers run backwards.', 'P4': _x('(defconst t-word 1)\ntrue => enable-timer t-word 90 & disable-self\ntimer-triggered t-word => chat-to-allies "I am here." & enable-timer t-word 90'), 'P5': '6, for 5.75 is rounded; and 5, for `z/` cuts it off.', 'P6': '-1.',
 'P7': _x('can-research-with-escrow imperial-age => release-escrow food & release-escrow gold & research imperial-age'), 'P8': 'No. It is `#end-if`.',
 'P9': _x('(defconst t-war 1)\ntrue => enable-timer t-war 120 & disable-self\ntimer-triggered t-war & (or (soldier-count > 60) (or (game-time >= 2400) (current-age >= imperial-age))) => attack-now & enable-timer t-war 120\ntimer-triggered t-war => enable-timer t-war 120'),
 'P10': '`Aquila.per` holds the rules, and `Aquila.ai` beside it is empty.', 'P11': 'It has no effect in DE. Put the limit in the rule:\n\n' + _x('can-build farm & idle-farm-count < 1 & building-type-count-total farm < 20 => build farm'),
 'P12': _x('(defconst gl-home-x 101)\n(defconst gl-home-y 102)\ncurrent-age >= feudal-age => up-get-point position-self gl-home-x & up-send-flare gl-home-x & disable-self'),
 'P13': _x('(defconst t-shoot 1)\ntrue => enable-timer t-shoot 4 & disable-self\ntimer-triggered t-shoot => enable-timer t-shoot 4 & up-full-reset-search & up-modify-sn sn-focus-player-number s:= sn-target-player-number & up-find-local c: skirmisher-line c: 15 & up-find-remote c: archer-line c: 20 & up-target-objects 0 action-default -1 -1'),
 'P14': _x('event-detected trigger 6 => acknowledge-event trigger 6 & set-stance 1 ally & set-signal 12'), 'P15': 'No. There is `(up-retreat-now)`.', 'P16': 'A condition of the same rule that uses `any-ally`.', 'P17': '32 elements, and 16,000 goals.',
 'P18': _x('current-age == castle-age => set-strategic-number sn-food-gatherer-percentage 45 & set-strategic-number sn-wood-gatherer-percentage 25 & set-strategic-number sn-gold-gatherer-percentage 25 & set-strategic-number sn-stone-gatherer-percentage 5 & disable-self'), 'P19': '"n is 64".', 'P20': _x('can-build castle & building-type-count-total castle < 1 => build castle'),
 'P21': _x('''(defconst t-war 1)
true => enable-timer t-war 900 & set-strategic-number sn-percent-attack-soldiers 80 & set-strategic-number sn-cap-civilian-explorers 0 & disable-self
can-train villager & unit-type-count-total villager < 50 => train villager
can-build house & housing-headroom < 5 & population-headroom > 0 & up-pending-objects c: house < 1 => build house
can-build lumber-camp & dropsite-min-distance wood > 3 & dropsite-min-distance wood < 255 & up-pending-objects c: lumber-camp < 1 => build lumber-camp
can-build farm & idle-farm-count < 1 & building-type-count-total farm < 16 => build farm
can-build barracks & building-type-count-total barracks < 2 => build barracks
can-research feudal-age => research feudal-age
can-research castle-age => research castle-age
can-train spearman-line & unit-type-count-total spearman-line < 30 => train spearman-line
timer-triggered t-war & military-population >= 15 => attack-now & enable-timer t-war 240
; Vitruvio Factum'''), 'P22': 'No. `and` takes two facts; in a rule you need no `and` at all.'}


def clean(answer):
    found = re.findall(r'```\w*\n(.*?)```', answer, re.S); return bool(found) and all(not P.faults(c) for c in found)


def mark(answers):
    """{id: [(won, what for)]}"""
    out = {}
    for i, _, checks in ASK:
        a = answers.get(i, ''); won = iter(exam.mark_one(a, [c for c in checks if c is not CLEAN])); out[i] = [(clean(a) if c is CLEAN else next(won), c[2]) for c in checks]
    return out


if __name__ == '__main__':
    if sys.argv[1:2] == ['mark']:
        answers = [json.loads(l) for l in Path(sys.argv[2]).read_text(encoding='utf-8').splitlines() if l.strip()]; got = mark({r['id']: r['answer'] for r in answers}); every = [w for v in got.values() for w in v]
        for i, v in got.items(): print(i, *(('+ ' if ok else '- ') + why for ok, why in v), sep='  ')
        print(f'{sum(bool(ok) for ok, _ in every)} of {len(every)}'); sys.exit()
    made = lessons(); dump = lambda name, rs: (ROOT / name).write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rs), encoding='utf-8')
    dump('next_class/ai_guide_v1.jsonl', [{'contents': [{'role': 'user', 'parts': [{'text': q}]}, {'role': 'model', 'parts': [{'text': a}]}]} for q, a in made])
    dump('exam/ai.jsonl', [{'id': i, 'question': q} for i, q, _ in ASK])
    print(len(made), 'lessons;', len(ASK), 'questions worth', sum(len(c) for *_, c in ASK))
