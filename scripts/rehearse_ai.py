"""Play the rules of an AI against a pretend world, outside the game.

    ai = Rehearsal(["names.per", "dictator.per"])      # files in loading order
    ai.world["military-population"] = 14               # what the AI would see
    orders = ai.second()                               # one pass a second; returns the orders given

Goals, timers, strategic numbers, events, signals, disable-self and the last threat are kept here, as in the game.
Everything else is a fact read from `world`: a number, True or False, or a function of the arguments.
A fact that `world` does not mention stops the rehearsal, so nothing is assumed in silence.
This tests the logic of the rules. Whether the game obeys them well, only the game can show.
"""
import operator, re
from pathlib import Path

COMPARE = {'<': operator.lt, '<=': operator.le, '>': operator.gt, '>=': operator.ge, '==': operator.eq, '!=': operator.ne,
           'less-than': operator.lt, 'less-or-equal': operator.le, 'greater-than': operator.gt, 'greater-or-equal': operator.ge, 'equal': operator.eq}
AGES = {'dark-age': 0, 'feudal-age': 1, 'castle-age': 2, 'imperial-age': 3}


def read(text):
    """Turn AI text into nested lists."""
    words = [w for w in re.findall(r';[^\n]*|"[^"]*"|[()]|[^\s()";]+', text) if w[0] != ';']
    top, stack = [], []
    for w in words:
        if w == '(': stack.append([])
        elif w == ')':
            done = stack.pop(); (stack[-1] if stack else top).append(done)
        else: (stack[-1] if stack else top).append(w)
    if stack: raise ValueError('a bracket is not closed')
    return top


class Rehearsal:
    def __init__(self, files, world=None):
        self.const, self.rules, self.world = dict(AGES), [], dict(world or {})
        for f in files:
            for item in read(Path(f).read_text(encoding='utf-8')):
                if item[0] == 'defconst': self.const[item[1]] = self.number(item[2])
                elif item[0] == 'defrule':
                    cut = item.index('=>'); self.rules.append([item[1:cut], item[cut + 1:], True, f'{Path(f).name}: {item[1:cut]}'])
                elif item[0] != 'load': raise ValueError(f'{f}: {item[0]} is not supported')
        self.goals, self.sn, self.timers, self.now, self.threat = {}, {}, {}, 0, (0, 0, 0, 0)
        self.events, self.signals = set(), {}        # what the scenario sent, and what the AI answered

    def number(self, w):
        return self.const[w] if w in self.const else int(w)

    def fact(self, f):
        name, args = f[0], f[1:]
        if name == 'true': return True
        if name == 'not': return not self.fact(args[0])
        if name == 'and': return all(self.fact(a) for a in args)
        if name == 'or': return any(self.fact(a) for a in args)
        if name == 'goal': return self.goals.get(self.number(args[0]), -1) == self.number(args[1])
        if name == 'up-compare-goal': return COMPARE[args[1]](self.goals.get(self.number(args[0]), -1), self.number(args[2]))
        if name == 'timer-triggered': return self.timers.get(self.number(args[0]), self.now + 1) <= self.now
        if name == 'event-detected': return self.number(args[1]) in self.events
        if name == 'game-time': return COMPARE[args[0]](self.now, self.number(args[1]))
        if name not in self.world: raise KeyError(f'the pretend world does not say anything about {name}')
        seen = self.world[name]
        subject = [{'focus-player': self.sn.get('sn-focus-player-number', 0), 'target-player': self.sn.get('sn-target-player-number', 0)}.get(a, a)
                   for a in (args[:-2] if len(args) > 1 and args[-2] in COMPARE else args)]
        if callable(seen): seen = seen(*subject)
        return COMPARE[args[-2]](seen, self.number(args[-1])) if len(args) > 1 and args[-2] in COMPARE else bool(seen)

    def second(self):
        """One pass through all the rules, top to bottom, then one second goes by."""
        given = []
        for rule in self.rules:
            facts, orders, awake, _ = rule
            if not awake or not all(self.fact(f) for f in facts): continue
            for o in orders:
                name, args = o[0], o[1:]
                if name == 'set-goal': self.goals[self.number(args[0])] = self.number(args[1])
                elif name == 'enable-timer': self.timers[self.number(args[0])] = self.now + self.number(args[1])
                elif name == 'disable-timer': self.timers.pop(self.number(args[0]), None)
                elif name == 'set-strategic-number': self.sn[args[0]] = self.number(args[1])
                elif name == 'up-modify-sn' and args[1] == 'g:=': self.sn[args[0]] = self.goals.get(self.number(args[2]), -1)
                elif name == 'up-get-threat-data': self.goals.update(zip(map(self.number, args), self.threat))
                elif name == 'acknowledge-event': self.events.discard(self.number(args[1]))
                elif name == 'set-signal': self.signals[self.number(args[0])] = 1
                elif name == 'up-set-signal': self.signals[self.number(args[1])] = self.number(args[3])
                elif name == 'disable-self': rule[2] = False
                else: given.append(' '.join(o))
        self.now += 1
        return given
