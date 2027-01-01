"""One rule of an AI script in plain words. Every phrase follows the reference (knowledge/ai/commands.csv); a command without a phrase here makes the whole rule untellable, and it is left out."""
import re
import check_per as P
AGES = {'dark-age': 'the Dark Age', 'feudal-age': 'the Feudal Age', 'castle-age': 'the Castle Age', 'imperial-age': 'the Imperial Age', 'post-imperial-age': 'the post-Imperial Age'}
THAN = {'<': 'fewer than', '<=': 'at most', '>': 'more than', '>=': 'at least', '==': 'exactly', '!=': 'not exactly', 'less-than': 'fewer than', 'less-or-equal': 'at most', 'greater-than': 'more than', 'greater-or-equal': 'at least', 'equal': 'exactly', 'not-equal': 'not exactly'}
SIGN = {'less-than': '<', 'less-or-equal': '<=', 'greater-than': '>', 'greater-or-equal': '>=', 'equal': '==', 'not-equal': '!='}
WHO = {'any-enemy': 'some enemy', 'any-ally': 'some ally', 'every-enemy': 'every enemy', 'every-ally': 'every ally', 'any-human-enemy': 'some human enemy', 'any-human-ally': 'some human ally', 'any-human': 'some human player', 'any-computer': 'some computer player', 'any-computer-ally': 'some computer ally', 'any-computer-enemy': 'some computer enemy', 'focus-player': 'the focus player', 'target-player': 'the target player',
       'my-player-number': 'my own player', 'this-any-enemy': 'the enemy just found', 'this-any-ally': 'the ally just found', 'this-any-human-ally': 'the human ally just found', 'this-any-computer-ally': 'the computer ally just found', 'this-any-human': 'the human player just found', 'this-any-human-enemy': 'the human enemy just found', 'any-neutral': 'some neutral player', 'this-any-computer-enemy': 'the computer enemy just found', 'every-human': 'every human player', 'every-computer': 'every computer player'}
class Untold(Exception): pass


def who(w):
    if w in WHO: return WHO[w]
    if w.isdigit() and 1 <= int(w) <= 8: return f'player {w}'
    raise Untold(w)
def item(w):
    """A unit, building, technology and so on: its own name where the game knows it"""
    if w.startswith('"') or w.lstrip('-').isdigit(): raise Untold(w)
    return f'`{w}`'
def clock(w):
    if not w.isdigit(): return f'`{w}` seconds'
    n = int(w); return f'{n} seconds' + (f' ({n // 60} minute{"s" * (n >= 120)}' + (f' {n % 60}' if n % 60 else '') + ')' if n >= 60 else '')
def value(op, w):
    """(sign, what it is measured by): c: a plain number, g: what stands in a goal, s: a strategic number"""
    kind = op[:2] if re.match('[cgs]:', op) else ''; sign = SIGN.get(op[2:] if kind else op, op[2:] if kind else op)
    return sign, f'what stands in the goal `{w}`' if kind == 'g:' else f'the strategic number `{w}`' if kind == 's:' else w if re.fullmatch(r'-?\d+', w) else f'`{w}`'
def than(op, w, of=''): s, v = value(op, w); return f'{THAN[s]} {v}{of}'
def less(op, w, of=''): s, v = value(op, w); return {'<': 'less than', '>': 'more than'}.get(s, THAN[s]) + f' {v}{of}'
def isit(op, w): s, v = value(op, w); return {'==': f'is {v}', '!=': f'is not {v}', '<': f'is below {v}', '<=': f'is at most {v}', '>': f'is above {v}', '>=': f'is at least {v}'}[s]
def age(op, w):
    if w not in AGES: raise Untold(w)
    a = AGES[w]; return {'==': f'in {a}', '>=': f'in {a} or later', '<=': f'in {a} or earlier', '<': f'before {a}', '>': f'later than {a}', '!=': f'not in {a}'}[value(op, w)[0]]
def own(w):
    if w.lstrip('-').isdigit(): raise Untold('a goal without a name')
    return f'`{w}`'


FACT = {
 'true': lambda: 'always', 'goal': lambda g, v: f'the goal {own(g)} is {value("==", v)[1]}', 'up-compare-goal': lambda g, o, v: f'the goal {own(g)} {isit(o, v)}', 'up-compare-const': lambda g, o, v: f'the constant {own(g)} {isit(o, v)}', 'strategic-number': lambda n, o, v: f'the strategic number `{n}` {isit(o, v)}',
 'game-time': lambda o, v: f'the game has lasted {less(o, v)} seconds' if not v.isdigit() else f'the game has lasted {less(o, "#").replace("`#`", clock(v))}', 'current-age': lambda o, v: f'I am {age(o, v)}', 'current-age-time': lambda o, v: f'I have been in this age for {less(o, "#").replace("`#`", clock(v)) if v.isdigit() else less(o, v) + " seconds"}', 'starting-age': lambda o, v: f'the game began {age(o, v)}',
 'building-type-count-total': lambda b, o, v: f'I have {than(o, v)} of {item(b)}, those under construction included', 'building-type-count': lambda b, o, v: f'I have {than(o, v)} finished {item(b)}', 'unit-type-count-total': lambda b, o, v: f'I have {than(o, v)} of {item(b)}, those in training included', 'unit-type-count': lambda b, o, v: f'I have {than(o, v)} of {item(b)} alive',
 **{f'{r}-amount': (lambda r: lambda o, v: f'I have {less(o, v)} {r}')(r) for r in ('food', 'wood', 'gold', 'stone')}, 'can-train': lambda u: f'{item(u)} can be trained now', 'can-build': lambda b: f'{item(b)} can be built now', 'can-research': lambda t: f'{item(t)} can be researched now', 'can-train-with-escrow': lambda u: f'{item(u)} can be trained now if the saved resources count', 'can-build-with-escrow': lambda b: f'{item(b)} can be built now if the saved resources count', 'can-research-with-escrow': lambda t: f'{item(t)} can be researched now if the saved resources count',
 'research-completed': lambda t: f'{item(t)} is researched', 'research-available': lambda t: f'{item(t)} is open to my civilization and its requirements are met', 'unit-available': lambda u: f'{item(u)} is open to my civilization and its requirements are met', 'building-available': lambda u: f'{item(u)} is open to my civilization and its requirements are met', 'can-afford-building': lambda b: f'I can pay for {item(b)}',
 'players-building-type-count': lambda p, b, o, v: f'{who(p)} has {than(o, v)} of {item(b)}, as far as I have seen', 'players-unit-type-count': lambda p, b, o, v: f'{who(p)} has {than(o, v)} of {item(b)}, as far as I have seen', 'players-military-population': lambda p, o, v: f'{who(p)} has {than(o, v)} soldiers', 'players-population': lambda p, o, v: f'{who(p)} has a population of {than(o, v)}', 'players-building-count': lambda p, o, v: f'{who(p)} has {than(o, v)} buildings', 'players-civ': lambda p, c: f'{who(p)} plays {item(c)}', 'players-current-age': lambda p, o, v: f'{who(p)} is {age(o, v)}', 'players-current-age-time': lambda p, o, v: f'{who(p)} has been in this age for {less(o, v)} seconds',
 'civ-selected': lambda c: f'I play {item(c)}', 'civilian-population': lambda o, v: f'I have {than(o, v)} civilians', 'military-population': lambda o, v: f'I have {than(o, v)} military units', 'soldier-count': lambda o, v: f'I have {than(o, v)} soldiers on land', 'warboat-count': lambda o, v: f'I have {than(o, v)} warships', 'population': lambda o, v: f'my population is {than(o, v)}', 'population-cap': lambda o, v: f'the population limit of the game {isit(o, v)}', 'housing-headroom': lambda o, v: f'my houses have room for {than(o, v)} more', 'population-headroom': lambda o, v: f'the population limit leaves room for {than(o, v)} more', 'idle-farm-count': lambda o, v: f'{than(o, v)} farms have no farmer',
 'timer-triggered': lambda t: f'the timer {own(t)} has run out', 'dropsite-min-distance': lambda r, o, v: f'the nearest {r} lies {less(o, v)} tiles from a drop site', 'resource-found': lambda r: f'I have found {r}', 'taunt-detected': lambda p, n: f'{who(p)} has sent taunt {n}', 'enemy-buildings-in-town': lambda: 'enemy buildings stand in my town', 'town-under-attack': lambda: 'my town is under attack', 'stance-toward': lambda p, s: f'my stance toward {who(p)} is {s}',
 'player-valid': lambda p: f'{who(p)} is a valid player', 'player-in-game': lambda p: f'{who(p)} is still playing', 'player-human': lambda p: f'{who(p)} is human', 'map-type': lambda m: f'the map is {item(m)}', 'map-size': lambda m: f'the size of the map is {item(m)}', 'death-match-game': lambda: 'the game is a Death Match', 'difficulty': lambda o, v: f'the difficulty compares as `{SIGN.get(o, o)} {v}`', 'random-number': lambda o, v: f'the random number {isit(o, v)}', 'starting-resources': lambda o, v: f'the starting resources compare as `{SIGN.get(o, o)} {v}`',
 'can-sell-commodity': lambda r: f'the market will buy a lot of {r} from me', 'can-buy-commodity': lambda r: f'the market will sell me a lot of {r}', 'commodity-selling-price': lambda r, o, v: f'the market pays {less(o, v)} gold for {r}', 'commodity-buying-price': lambda r, o, v: f'{r} costs {less(o, v)} gold at the market', 'enemy-captured-relics': lambda: 'the enemy holds all relics',
}
SUM = {'=': 'set {g} to {v}', '+': 'add {v} to {g}', '-': 'take {v} from {g}', '*': 'multiply {g} by {v}'}
def change(what, g, o, v):
    sign, x = value(o, v)
    if sign not in SUM: raise Untold(sign)
    return SUM[sign].format(g=f'{what} {own(g)}', v=x)
def text(s):
    if not s.startswith('"') or '%' in s: raise Untold(s)
    return s
DEED = {
 'set-goal': lambda g, v: f'set the goal {own(g)} to {value("=", v)[1]}', 'up-modify-goal': lambda g, o, v: change('the goal', g, o, v), 'set-strategic-number': lambda n, v: f'set the strategic number `{n}` to {value("=", v)[1]}', 'up-modify-sn': lambda n, o, v: change('the strategic number', n, o, v), 'disable-self': lambda: 'switch this rule off, so that it works only once',
 'train': lambda u: f'train {item(u)}', 'build': lambda b: f'build {item(b)}', 'build-forward': lambda b: f'build {item(b)} near the enemy', 'research': lambda t: f'research {item(t)}', 'enable-timer': lambda t, v: f'start the timer {own(t)} with {clock(v)}', 'disable-timer': lambda t: f'stop the timer {own(t)}', 'release-escrow': lambda r: f'free the saved {r}', 'set-escrow-percentage': lambda r, v: f'save {value("=", v)[1]} percent of the {r} that comes in',
 'chat-local-to-self': lambda s: f'write {text(s)} on my own screen only', 'chat-to-player': lambda p, s: f'say {text(s)} to {who(p)}', 'chat-to-allies': lambda s: f'say {text(s)} to the allies', 'chat-to-all': lambda s: f'say {text(s)} to everyone', 'acknowledge-taunt': lambda p, n: f'mark taunt {n} from {who(p)} as heard', 'sell-commodity': lambda r: f'sell a lot of {r}', 'buy-commodity': lambda r: f'buy a lot of {r}', 'tribute-to-player': lambda p, r, v: f'send {value("=", v)[1]} {r} to {who(p)}',
 'attack-now': lambda: 'attack with the soldiers at hand', 'delete-unit': lambda u: f'delete one {item(u)}', 'delete-building': lambda u: f'delete one {item(u)}', 'set-stance': lambda p, s: f'set my stance toward {who(p)} to {s}', 'up-reset-scouts': lambda: 'call back the scouting soldiers', 'do-nothing': lambda: 'nothing', 'resign': lambda: 'resign', 'generate-random-number': lambda n: f'draw a random number from 1 to {n}', 'up-release-escrow': lambda: 'free all saved resources',
 'up-jump-rule': lambda n: (_ for _ in ()).throw(Untold(n)) if not n.isdigit() or n == '0' else f'skip the next {"rule" if n == "1" else n + " rules"} of the file',
}
GROUP = {'and': 'all of these', 'or': 'at least one of these', 'nand': 'not all of these together', 'nor': 'none of these'}


def fact(x, deep=0):
    """[lines] of one condition; what stands in a group is set in"""
    pad = '  ' * deep
    if x[0] in GROUP:
        return [f'{pad}- {GROUP[x[0]]}:'] + [l for y in x[1:] for l in fact(y, deep + 1)]
    if x[0] == 'not':
        if x[1][0] in ('not',): raise Untold('not not')
        return [f'{pad}- this is not so:'] + fact(x[1], deep + 1)
    if x[0] not in FACT: raise Untold(x[0])
    return [f'{pad}- {FACT[x[0]](*x[1:])}']
def tell(rule):
    """(conditions, actions) as lines, for a parsed rule"""
    i = rule.index('=>')
    for x in rule[i + 1:]:
        if x[0] not in DEED: raise Untold(x[0])
    return [l for x in rule[1:i] for l in fact(x)], [f'- {DEED[x[0]](*x[1:])}' for x in rule[i + 1:]]


def show(x): return '(' + ' '.join(show(y) if isinstance(y, list) else y for y in x) + ')'
def lay(x, deep=1):
    """A condition over several lines if it is a group"""
    pad = '\t' * deep; return pad + show(x) if x[0] not in GROUP else f'{pad}({x[0]}\n' + '\n'.join(lay(y, deep + 1) for y in x[1:]) + f'\n{pad})'
def write(rule):
    """The rule in one clean form"""
    i = rule.index('=>'); return '(defrule\n' + '\n'.join(lay(x) for x in rule[1:i]) + '\n=>\n' + '\n'.join(lay(x) for x in rule[i + 1:]) + '\n)'
