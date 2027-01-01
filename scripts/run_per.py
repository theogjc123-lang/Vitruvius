"""A little stage for AI rules: plays the passes of a script with goals, timers and made-up facts, and tells what was said.

Only what the sums need: defconst, true/false, and/or/not/nand/nor/xor/xnor, goal, set-goal, up-modify-goal, up-compare-goal,
up-compare-const, up-modify-flag, up-compare-flag, game-time, timers, jumps, disable-self, chat-to-*, and facts of the form (name [what] >= n) from `world`.
Every other action is noted in `done`. Order as in the game: all rules from top to bottom, once in each pass."""
import operator, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_per as P
CMP = {'<': operator.lt, '<=': operator.le, '>': operator.gt, '>=': operator.ge, '==': operator.eq, '!=': operator.ne}
half = lambda a, b: int(a / b + (0.5 if a * b >= 0 else -0.5))          # the sign / rounds to the nearest
MATH = {'=': lambda a, b: b, '+': lambda a, b: a + b, '-': lambda a, b: a - b, '*': lambda a, b: a * b, '/': half, 'z/': lambda a, b: int(a / b), 'mod': lambda a, b: a % b,
        'min': min, 'max': max, 'neg': lambda a, b: -b, '%*': lambda a, b: int(a * b / 100), '%/': lambda a, b: int(a * 100 / b)}
AGES = {'dark-age': 0, 'feudal-age': 1, 'castle-age': 2, 'imperial-age': 3}


def play(code, times, world=lambda t: {}):
    """times: the game second of each pass. Returns (goals by name, [(pass, what was done)]). A world with a method `act` lives: it is told every action at once (see ai_stage.py)."""
    root, broken = P.tree(code)
    if broken: raise ValueError(broken)
    names, rules, goals, timers, dead, done = {}, [], {}, {}, set(), []
    for x in root:
        if isinstance(x, tuple): raise ValueError('no load-if on this stage')
        if x[0] == 'defconst': names[x[1]] = int(x[2])
        if x[0] == 'defrule': i = x.index('=>'); rules.append((x[1:i], x[i + 1:]))
    act, fired = getattr(world, 'act', None), getattr(world, 'fired', set())
    num = lambda w: names.get(w, AGES.get(w)) if w in names or w in AGES else int(w)

    def side(op, w):
        if op[1:2] == ':': return op[2:], goals.get(num(w), -1) if op[0] == 'g' else num(w)
        return op, num(w)

    def fact(x, t, facts):
        h = x[0]
        if h in P.LOGIC:
            v = [fact(y, t, facts) for y in x[1:]]
            return {'and': all(v), 'or': any(v), 'not': not v[0], 'nand': not all(v), 'nor': not any(v), 'xor': v[0] != v[-1], 'xnor': v[0] == v[-1]}[h]
        if h in ('true', 'false'): return h == 'true'
        if h == 'goal': return goals.get(num(x[1]), -1) == num(x[2])
        if h == 'timer-triggered': return num(x[1]) in timers and t >= timers[num(x[1])]
        if h == 'up-compare-flag': op, b = side(x[2], x[3]); return bool(goals.get(num(x[1]), -1) & b) == (op == '==')
        if h == 'up-compare-goal': op, b = side(x[2], x[3]); return CMP[op](goals.get(num(x[1]), -1), b)
        if h == 'up-compare-const': op, b = side(x[2], x[3]); return CMP[op](num(x[1]), b)
        if h == 'game-time': op, b = side(x[1], x[2]); return CMP[op](t, b)
        if act and not P.COMPARE.fullmatch(x[-2] if len(x) > 2 else ''): return bool(facts[' '.join(x)])
        key = ' '.join(x[:-2]) if len(x) > 2 else x[0]
        if key not in facts: raise KeyError(f'the world says nothing of `{key}`')
        if len(x) < 3: return bool(facts[key])
        op, b = side(x[-2], x[-1]); return CMP[op](facts[key], b)

    for n, t in enumerate(times, 1):
        i = steps = 0; facts = world(t)
        while i < len(rules):
            steps += 1
            if steps > 5000: raise RuntimeError('a loop without end')
            when, then = rules[i]; jump = 0
            if i not in dead and all(fact(x, t, facts) for x in when):
                fired.add(i)
                for x in then:
                    h = x[0]
                    if h == 'set-goal': goals[num(x[1])] = num(x[2])
                    elif h == 'up-modify-goal': op, b = side(x[2], x[3]); g = num(x[1]); goals[g] = MATH[op](goals.get(g, -1), b)
                    elif h == 'up-modify-flag': op, b = side(x[2], x[3]); g = num(x[1]); goals[g] = goals.get(g, -1) | b if op == '+' else goals.get(g, -1) & ~b
                    elif h == 'enable-timer': timers[num(x[1])] = t + num(x[2])
                    elif h == 'disable-timer': timers.pop(num(x[1]), None)
                    elif h == 'disable-self': dead.add(i)
                    elif h == 'up-jump-rule': jump = num(x[1])
                    elif h != 'do-nothing':
                        done.append((n, ' '.join(x)))
                        if act: act(x, num, goals)
            i += 1 + jump
    return {k: goals.get(v, -1) for k, v in names.items()}, done
