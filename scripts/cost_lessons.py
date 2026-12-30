"""Build training/costs_v1.jsonl: prices, hit points and sums. Every number comes from the game data, none is typed here.

    python3 scripts/cost_lessons.py
The exam asks about some of the same things with other numbers. tests/test_new_lessons.py keeps the two apart.
"""
import json, random
from pathlib import Path
from siege_lessons import blows

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'Reference/aoe2techtree-master/data'
D = json.loads((SOURCE / 'data.json').read_text(encoding='utf-8'))['data']
WORDS = json.loads((SOURCE / 'locales/en/strings.json').read_text(encoding='utf-8'))
ORDER = ('Food', 'Wood', 'Gold', 'Stone')
CAVEAT = ('That is before any civilization bonus.', 'Civilization discounts are not counted.',
          'Balance patches change such figures, so trust the game if it disagrees.', '', '', '')
rng = random.Random(27)


def table(kind):
    """Name -> entry. A name that stands for two different things is left out, unless they cost and endure the same."""
    out, bad = {}, set()
    for v in D[kind].values():
        name = WORDS[str(v['LanguageNameId'])]
        cost = {k: v['Cost'][k] for k in ORDER if v['Cost'].get(k)}
        entry = {'cost': cost, 'hp': v.get('HP')}
        if not cost or out.get(name, entry) != entry: bad.add(name)
        out[name] = entry
    return {k: v for k, v in out.items() if k not in bad}


UNITS, BUILDINGS, TECHS = table('units'), table('buildings'), table('techs')
PIECE = {'Palisade Wall', 'Stone Wall', 'Fortified Wall'}


def money(cost):
    parts = [f'{cost[k]:,} {k.lower()}' for k in ORDER if cost.get(k)]
    return parts[0] if len(parts) == 1 else ', '.join(parts[:-1]) + ' and ' + parts[-1]


def times(n, cost): return {k: n * v for k, v in cost.items()}
def add(*costs): return {k: sum(c.get(k, 0) for c in costs) for k in ORDER}
def plural(name):
    if name.endswith('man') and name not in ('Ottoman',): return name[:-3] + 'men'
    if name in ('Cavalry', 'Light Cavalry', 'Scout Cavalry', 'Samurai', 'Militia', 'Man-at-Arms', 'Mangudai', 'Leitis'): return {'Man-at-Arms': 'Men-at-Arms'}.get(name, name)
    return name + ('es' if name.endswith(('ch', 's', 'x')) else 's') if not name.endswith('y') or name[-2] in 'aeiou' else name[:-1] + 'ies'
def an(name): return ('an ' if name[0] in 'AEIO' else 'a ') + name
def tail(text):
    extra = rng.choice(CAVEAT)
    return f'{text} {extra}'.strip()


PRICE_Q = ['how much does {a} cost', 'What does {a} cost in Definitive Edition?', '{n} price?', 'whats the cost of {a} again', 'I keep forgetting what {a} costs.',
           'Remind me: the price of {a}?', 'cost of {n} pls', 'What resources do I need for {a}?', 'How expensive is {a}?', 'for my balance sheet: {n}, cost']
PRICE_A = ['{A} costs {m}.', '{M}.', '{M} for one {n}.', '{A}: {m}.']
HP_Q = ['how much hp does {a} have', 'What are the hit points of {a}?', '{n} hp?', 'How tough is {a}, in hit points?', 'Hit points of {a} with no upgrades?']
HP_A = ['{h} hit points, with no technologies.', '{A} has {h} hit points before any technology.', '{h}, before upgrades.']

KNOWN_UNITS = ('Archer', 'Crossbowman', 'Arbalester', 'Skirmisher', 'Elite Skirmisher', 'Hand Cannoneer', 'Cavalry Archer', 'Militia', 'Man-at-Arms', 'Long Swordsman', 'Champion',
    'Spearman', 'Pikeman', 'Halberdier', 'Eagle Scout', 'Eagle Warrior', 'Scout Cavalry', 'Light Cavalry', 'Hussar', 'Knight', 'Cavalier', 'Paladin', 'Camel Rider', 'Battle Elephant',
    'Steppe Lancer', 'Battering Ram', 'Capped Ram', 'Siege Ram', 'Mangonel', 'Onager', 'Siege Onager', 'Scorpion', 'Heavy Scorpion', 'Bombard Cannon', 'Trebuchet', 'Siege Tower', 'Petard',
    'Villager', 'Monk', 'Trade Cart', 'Trade Cog', 'Fishing Ship', 'Transport Ship', 'Galley', 'War Galley', 'Galleon', 'Fire Ship', 'Demolition Ship', 'Cannon Galleon',
    'Longbowman', 'Mangudai', 'Cataphract', 'Huskarl', 'Teutonic Knight', 'Janissary', 'Samurai', 'War Elephant', 'Berserk', 'Woad Raider', 'Throwing Axeman', 'Chu Ko Nu', 'Mameluke',
    'Conquistador', 'War Wagon', 'Centurion', 'Legionary')
KNOWN_BUILDINGS = tuple(n for n in ('House', 'Mill', 'Lumber Camp', 'Mining Camp', 'Farm', 'Barracks', 'Archery Range', 'Stable', 'Siege Workshop', 'Blacksmith', 'Market', 'Monastery', 'University',
    'Dock', 'Town Center', 'Castle', 'Krepost', 'Donjon', 'Watch Tower', 'Guard Tower', 'Keep', 'Bombard Tower', 'Outpost', 'Stone Wall', 'Fortified Wall', 'Palisade Wall', 'Gate', 'Fish Trap', 'Wonder'))
KNOWN_TECHS = ('Loom', 'Feudal Age', 'Castle Age', 'Imperial Age', 'Wheelbarrow', 'Hand Cart', 'Double-Bit Axe', 'Bow Saw', 'Two-Man Saw', 'Horse Collar', 'Heavy Plow', 'Crop Rotation', 'Forging',
    'Iron Casting', 'Blast Furnace', 'Fletching', 'Bodkin Arrow', 'Bracer', 'Ballistics', 'Chemistry', 'Masonry', 'Architecture', 'Husbandry', 'Squires', 'Town Watch', 'Banking', 'Coinage', 'Caravan', 'Redemption', 'Conscription')


def simple():
    out = []
    for names, tab, kind in ((KNOWN_UNITS, UNITS, 'u'), (KNOWN_BUILDINGS, BUILDINGS, 'b'), (KNOWN_TECHS, TECHS, 't')):
        for i, n in enumerate(x for x in names if x in tab):
            e, m = tab[n], money(tab[n]['cost'])
            a = n if kind == 't' else (f'one piece of {n}' if n in PIECE else an(n))
            fill = dict(n=n, a=a, A=a[0].upper() + a[1:], m=m, M=m)
            out.append((rng.choice(PRICE_Q).format(**fill), tail(rng.choice(PRICE_A).format(**fill))))
            if kind != 't' and e['hp'] and i % 2 == 0 and n not in PIECE:
                fill['h'] = f"{e['hp']:,}"
                out.append((rng.choice(HP_Q).format(**fill), rng.choice(HP_A).format(**fill)))
    return out


def shopping():
    """Several things at once. The working is shown, so that he learns to reckon and not to guess."""
    lists = [((10, 'Knight'),), ((6, 'Mangonel'),), ((20, 'Archer'),), ((8, 'Monk'),), ((12, 'Pikeman'), (5, 'Skirmisher')), ((5, 'Trebuchet'),), ((15, 'Champion'), (4, 'Onager')),
             ((2, 'Battering Ram'), (10, 'Militia')), ((5, 'Capped Ram'),), ((30, 'Halberdier'),), ((7, 'Paladin'), (3, 'Monk')), ((4, 'Scorpion'), (2, 'Mangonel')), ((25, 'Crossbowman'),),
             ((6, 'War Elephant'),), ((9, 'Huskarl'),), ((10, 'Farm'),), ((5, 'House'), (1, 'Barracks')), ((2, 'Watch Tower'), (1, 'Castle')), ((3, 'Castle'),), ((4, 'Town Center'),),
             ((60, 'Stone Wall'),), ((25, 'Stone Wall'), (2, 'Gate')), ((3, 'Keep'),), ((2, 'Stable'), (6, 'Knight')), ((1, 'Siege Workshop'), (2, 'Battering Ram')), ((40, 'Palisade Wall'),),
             ((3, 'Galley'), (2, 'Fire Ship')), ((12, 'Villager'),), ((10, 'Trade Cart'),), ((2, 'Bombard Cannon'), (10, 'Halberdier'))]
    asks = ['What will {w} cost me altogether?', 'total for {w}?', 'I want {w}. How much do I need to save?', 'can you add up {w} for me', 'How much for {w}?', 'price of {w}, all together']
    out = []
    for i, items in enumerate(lists):
        names = [(n, x, (UNITS.get(x) or BUILDINGS.get(x))) for n, x in items]
        label = lambda n, x: f'{n} pieces of {x}' if x in PIECE else f'{n} {x if n == 1 else plural(x)}'
        want = ' and '.join(label(n, x) for n, x, _ in names)
        total = add(*(times(n, e['cost']) for n, _, e in names))
        lines = [f"- {label(n, x)}: {n} × ({money(e['cost'])}) = {money(times(n, e['cost']))}" if len(e['cost']) > 1 else f"- {label(n, x)}: {n} × {money(e['cost'])} = {money(times(n, e['cost']))}" for n, x, e in names]
        out.append((asks[i % len(asks)].format(w=want), f'**{money(total)}.**\n\n' + '\n'.join(lines)))
    return out


def afford():
    cases = [({'Food': 1000, 'Gold': 1000}, 'Knight'), ({'Wood': 600, 'Gold': 500}, 'Archer'), ({'Stone': 2000}, 'Castle'), ({'Wood': 1000, 'Gold': 300}, 'Battering Ram'), ({'Gold': 750}, 'Monk'),
             ({'Food': 700, 'Wood': 300}, 'Spearman'), ({'Stone': 200}, 'Stone Wall'), ({'Wood': 500, 'Stone': 500}, 'Watch Tower'), ({'Wood': 800, 'Gold': 800}, 'Trebuchet'), ({'Wood': 1000, 'Stone': 250}, 'Town Center'),
             ({'Food': 400}, 'Villager'), ({'Wood': 500, 'Gold': 200}, 'Scorpion'), ({'Food': 600, 'Gold': 1200}, 'Cataphract'), ({'Wood': 250}, 'House')]
    asks = ['I have {h}. How many {p} is that?', 'with {h} how many {p} can i get', 'How many {p} can I buy with {h}?']
    out = []
    for i, (have, name) in enumerate(cases):
        cost = (UNITS.get(name) or BUILDINGS.get(name))['cost']
        most = {k: have.get(k, 0) // v for k, v in cost.items()}
        n = min(most.values()); short = min(most, key=most.get)
        p = f'pieces of {name}' if name in PIECE else plural(name)
        why = ' '.join(f"{k} allows {most[k]} ({have.get(k, 0):,} ÷ {v})." for k, v in cost.items())
        end = f' {short} runs out first.' if len(set(most.values())) > 1 else ''
        out.append((asks[i % 3].format(h=money(have), p=p), f"**{n}.** Each costs {money(cost)}. {why}{end}"))
    return out


def compare():
    pairs = [('Knight', 'Camel Rider', 'Gold'), ('Archer', 'Skirmisher', 'Gold'), ('Mangonel', 'Scorpion', 'Wood'), ('Trebuchet', 'Bombard Cannon', 'Wood'), ('Champion', 'Knight', 'Food'), ('Monk', 'Knight', 'Gold'),
             ('Huskarl', 'Teutonic Knight', 'Food'), ('Longbowman', 'Archer', 'Wood'), ('War Elephant', 'Battle Elephant', 'Food'), ('Hand Cannoneer', 'Archer', 'Gold'), ('Capped Ram', 'Mangonel', 'Gold'), ('Berserk', 'Samurai', 'Gold')]
    out = []
    for a, b, k in pairs:
        x, y = UNITS[a]['cost'].get(k, 0), UNITS[b]['cost'].get(k, 0)
        verdict = 'Neither: they cost the same' if x == y else f'The {a if x > y else b}, by {abs(x - y)}'
        show = lambda v: f'{v}' if v else 'none'
        out.append((rng.choice(['Which takes more {k}, {a} or {b}?', 'more {k}: {a} or {b}?']).format(k=k.lower(), a=an(a), b=an(b)), f'{verdict}. {a}: {show(x)}. {b}: {show(y)}.'))
    return out


def claims():
    """People assert a price. Half are right, half are wrong, and he must check before he nods."""
    cases = [('Knight', 'Gold', 0), ('Knight', 'Food', 20), ('Castle', 'Stone', -150), ('Castle', 'Stone', 0), ('Battering Ram', 'Wood', -60), ('Mangonel', 'Gold', 0), ('Monk', 'Gold', 25), ('Archer', 'Wood', 0),
             ('Trebuchet', 'Gold', 50), ('Town Center', 'Stone', 0), ('Barracks', 'Wood', -25), ('House', 'Wood', 5), ('Watch Tower', 'Stone', 0), ('Onager', 'Wood', 40), ('Paladin', 'Food', 0), ('Keep', 'Stone', 75), ('Scout Cavalry', 'Food', 0), ('Stone Wall', 'Stone', 5)]
    asks = ['{a} costs {v} {k}, right?', 'im pretty sure {a} is {v} {k}', 'My friend says {a} takes {v} {k}. Is that so?']
    out = []
    for i, (n, k, off) in enumerate(cases):
        true = (UNITS.get(n) or BUILDINGS.get(n))['cost']; a = f'one piece of {n}' if n in PIECE else an(n)
        q = asks[i % 3].format(a=a, v=true[k] + off, k=k.lower()); q = q[0].upper() + q[1:] if i % 3 != 1 else q
        rest = f' The whole price is {money(true)}.' if len(true) > 1 else ''
        out.append((q, f'Right, {true[k]} {k.lower()}.{rest}' if not off else f'No, it is {true[k]} {k.lower()}, not {true[k] + off}.{rest}'))
    return out


def sieges():
    names = {'ram': 'Battering Ram', 'siegeram': 'Siege Ram', 'treb': 'Trebuchet', 'cannon': 'Bombard Cannon', 'petard': 'Petard', 'palisade': 'Palisade Wall', 'stone': 'Stone Wall', 'fortified': 'Fortified Wall', 'tower': 'Watch Tower', 'keep': 'Keep', 'castle': 'Castle', 'tc': 'Town Center'}
    out = []
    for i, (u, b) in enumerate([('ram', 'tc'), ('ram', 'tower'), ('ram', 'stone'), ('siegeram', 'castle'), ('siegeram', 'tc'), ('treb', 'tc'), ('treb', 'keep'), ('treb', 'tower'), ('cannon', 'castle'), ('petard', 'stone'), ('petard', 'castle'), ('ram', 'keep')]):
        n = blows(u, b); q = ['How many hits does {u} need to destroy {b}?', 'hits from {u} to kill {b}, no upgrades?', 'If {u} attacks {b}, how many hits is that?'][i % 3]
        if u == 'petard':
            out.append((f'How many Petards does it take to bring down {an(names[b])}?', ('One' if n == 1 else f'{n} of them') + ', with no technologies on either side. Each Petard strikes once and is spent.')); continue
        out.append((q.format(u=an(names[u]), b=an(names[b])), f'{n} hits, with no technologies on either side and no repairs.' if n > 1 else 'One, with no technologies on either side.'))
    return out


def places():
    out = []
    for i, (w, x, y) in enumerate([(120, 50, 50), (200, 10, 90), (220, 50, 25), (144, 75, 25), (200, 33, 66), (168, 50, 100 // 2 + 25), (240, 40, 60), (480, 5, 95)]):
        tx, ty = w * x / 100, w * y / 100; f = lambda v: f'{v:g}'
        q = ['On a map {w} tiles wide, where does `land_position {x} {y}` land?', 'which tile is land_position {x} {y} if the map is {w}x{w}'][i % 2]
        out.append((q.format(w=w, x=x, y=y), f'About tile {f(tx)}, {f(ty)}. Both numbers are percentages of the width: {w} × {x} ÷ 100 = {f(tx)}, and {w} × {y} ÷ 100 = {f(ty)}.'))
    for w, a, b in [(120, 20, 30), (200, 10, 60), (240, 45, 50), (480, 45, 50), (168, 25, 75)]:
        d = w * (b - a) / 100
        out.append((f'How far apart are lands at `land_position {a} 50` and `land_position {b} 50` on a {w} tile map?', f'{d:g} tiles between their centres: {b - a} percent of {w}. On a bigger map the same script puts them farther apart.'))
    return out


if __name__ == '__main__':
    lessons = simple() + shopping() + afford() + compare() + claims() + sieges() + places()
    seen = set()
    with open(ROOT / 'training/costs_v1.jsonl', 'w', encoding='utf-8') as out:
        for q, a in lessons:
            assert q.lower() not in seen, q
            seen.add(q.lower())
            out.write(json.dumps({'contents': [{'role': 'user', 'parts': [{'text': q}]}, {'role': 'model', 'parts': [{'text': a}]}]}, ensure_ascii=False) + '\n')
    print(len(lessons), 'lessons')
