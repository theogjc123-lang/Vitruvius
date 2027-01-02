"""New technologies and changed ones: data mods. Writes next_class/tech_v1.jsonl and its _sources.csv.
Run with the Python that has genieutils-py: python3 scripts/tech_lessons.py
Every script is run on scripts/dat_stage.py; the new technology is then researched there, and we look who has changed and who has not.
Sources: genieutils-py (HSZemi), auto-mods (HSZemi, MIT: how a real mod adds a technology), Advanced Genie Editor (effect types, packing, text numbers), aoe2techtree (own technologies, where the files lie), halfon (numbers), ugc.aoe2.rocks (mod folders). All words our own."""
import csv, json, random, re, tempfile, contextlib, io, collections, copy
from pathlib import Path
from unittest import mock
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand
import dat_stage as S
ROOT = Path(__file__).resolve().parent.parent
LINE = dict(mameluke=(282, 556), camel=(329, 330, 207), knight=(38, 283, 569), scout=(448, 546, 441), archer=(4, 24, 492), skirmisher=(7, 6, 1155), horse_archer=(39, 474), militia=(74, 75, 77, 473, 567), spearman=(93, 358, 359), mangonel=(280, 550, 588), scorpion=(279, 542), ram=(1258, 422, 548), trebuchet=(331, 42), monk=(125,), longbow=(8, 530), samurai=(291, 560), cart=(128, 204), galley=(539, 21, 442), tower=(79, 234, 235), castle=(82,), house=(70,), cannon=(36,), axeman=(281, 531), teutonic=(25, 554), huskarl=(41, 555), mangudai=(11, 561), cataphract=(40, 553), berserk=(692, 694), raider=(232, 534), janissary=(46, 557), chukonu=(73, 559), tarkan=(755, 757), elephant=(239, 558), conquistador=(771, 773), centurion=(1790, 1792), boyar=(876, 878), huszar=(869, 871), gbeto=(1013, 1015), shotel=(1016, 1018), jaguar=(725, 726), plumed=(763, 765), wagon=(827, 829), fire=(1103, 529, 532), eagle=(751, 753, 752), town=(109,))
PLACE = dict(Castle=82, Stable=101, Barracks=12, Monastery=104, University=209, Market=84, Dock=45, Mill=68, Blacksmith=103); PLACE['Archery Range'] = 87; PLACE['Siege Workshop'] = 49; PLACE['Town Center'] = 109
AGE = {'Feudal Age': 101, 'Castle Age': 102, 'Imperial Age': 103}; GOOD = dict(food=0, wood=1, stone=2, gold=3)
ATTR = dict(hp=(0, 'hit points'), sight=(1, 'line of sight'), garrison=(2, 'garrison space'), speed=(5, 'speed'), armour=(8, ''), attack=(9, ''), reload=(10, 'time between two attacks'), range=(12, 'range'), work=(13, 'work rate'), blast=(22, 'blast width'), food=(103, 'food cost'), wood=(104, 'wood cost'), gold=(105, 'gold cost'), stone=(106, 'stone cost'), carry=(14, 'carry capacity'))
KLASS = {3: 'pierce', 4: 'melee', 8: 'cavalry', 11: 'buildings', 1: 'infantry', 5: 'elephants', 15: 'archers', 16: 'ships', 30: 'camels', 27: 'spearmen', 20: 'siege units'}
name = lambda i: S.UNITS[i]['localised_name']
def packed(k, v): return (abs(v) + 256 * k) * (1 if v >= 0 else -1)
def lines(ops):
    """Spec -> Python lines and plain words. A spec: (line, attribute, '+' | 'x', value[, class])"""
    code, words = [], []
    for who, attr, op, v, *k in ops:
        n, label = ATTR[attr]; ids = LINE[who]; t = 4 if op == '+' else 5
        if k: label = f'{KLASS[k[0]]} armour' if attr == 'armour' else {3: 'pierce attack', 4: 'melee attack'}.get(k[0], f'attack against {KLASS[k[0]]}'); d = f'{"-" if v < 0 else ""}({k[0]} * 256 + {abs(v)})'
        else: d = repr(float(v))
        say = f'{v:+g} {label}' if op == '+' else f'{label} {(v - 1) * 100:+.0f} percent'
        for i in ids: code.append(f'    EffectCommand({t}, {i}, -1, {n}, {d}),'.ljust(52) + f'# {name(i)}: {say}')
        if words and words[-1][0] == ids: words[-1] = (ids, words[-1][1] + ', ' + say)
        else: words.append((ids, say))
    return code, words


# (civilization, name, ops, age, building, costs, seconds, what it means, how a player would ask)
T = [
 ('Saracens', 'Furusiyya', [('mameluke', 'hp', '+', 15), ('mameluke', 'attack', '+', 2, 4)], 'Imperial Age', 'Castle', dict(food=600, gold=450), 50, 'the art of the horseman, as the Mamelukes learned it', 'something that makes Mamelukes stronger'),
 ('Saracens', 'Caravanserai Oaths', [('camel', 'armour', '+', 1, 3), ('camel', 'speed', 'x', 1.05)], 'Castle Age', 'Stable', dict(food=300, gold=200), 40, 'camels that fear arrows a little less', 'camels with more pierce armour and a bit more speed'),
 ('Saracens', 'House of Wisdom', [('trebuchet', 'range', '+', 1), ('mangonel', 'range', '+', 1)], 'Imperial Age', 'University', dict(wood=500, gold=500), 60, 'scholars who measure before they throw', 'one more range for trebuchets and mangonels'),
 ('Franks', 'Oath of the Peers', [('knight', 'hp', '+', 10)], 'Imperial Age', 'Stable', dict(food=700, gold=500), 60, 'knights who swore not to fall first', '10 more HP for the knight line'),
 ('Franks', 'Weighted Axes', [('axeman', 'attack', '+', 3, 11)], 'Castle Age', 'Castle', dict(food=250, gold=250), 40, 'axes that bite into gates', 'Throwing Axemen with +3 attack against buildings'),
 ('Britons', 'Village Butts', [('longbow', 'reload', 'x', .9)], 'Imperial Age', 'Castle', dict(wood=600, gold=400), 50, 'practice every Sunday, by order of the king', 'Longbowmen who shoot faster'),
 ('Britons', "Sheriff's Watch", [('tower', 'hp', 'x', 1.25), ('tower', 'sight', '+', 2)], 'Castle Age', 'University', dict(wood=200, stone=200), 45, 'towers that see who comes', 'tougher towers that see farther'),
 ('Goths', 'Spoils of Rome', [('huskarl', 'attack', '+', 4, 11), ('militia', 'attack', '+', 2, 11)], 'Imperial Age', 'Barracks', dict(food=500, gold=300), 40, 'they know where the gold lies', 'infantry that tears down buildings'),
 ('Teutons', 'Rule of the Order', [('teutonic', 'speed', 'x', 1.1)], 'Imperial Age', 'Castle', dict(food=500, gold=600), 60, 'the slow march, a little less slow', 'faster Teutonic Knights'),
 ('Japanese', 'Folded Steel', [('samurai', 'attack', '+', 2, 4), ('samurai', 'armour', '+', 1, 4)], 'Imperial Age', 'Castle', dict(food=500, gold=500), 50, 'a blade beaten and folded many times', 'better Samurai, attack and melee armour'),
 ('Chinese', 'Repeating Mechanism', [('chukonu', 'reload', 'x', .85)], 'Imperial Age', 'Castle', dict(wood=500, gold=500), 50, 'a smoother lever', 'Chu Ko Nu with a shorter pause between volleys'),
 ('Byzantines', 'Strategikon', [('cataphract', 'attack', '+', 6, 1), ('spearman', 'hp', '+', 5)], 'Imperial Age', 'Castle', dict(food=600, gold=600), 60, 'the old book on how to win', 'Cataphracts even better against infantry, and spearmen with 5 more HP'),
 ('Persians', 'Royal Stables', [('elephant', 'speed', 'x', 1.15), ('elephant', 'food', '+', -30)], 'Imperial Age', 'Castle', dict(food=800, gold=500), 60, 'the king feeds them himself', 'cheaper and faster War Elephants'),
 ('Turks', 'Corps of the Hearth', [('janissary', 'range', '+', 1)], 'Imperial Age', 'Castle', dict(food=500, gold=700), 60, 'steady hands', 'Janissaries with one more range'),
 ('Vikings', 'Shield Wall', [('berserk', 'armour', '+', 1, 3), ('militia', 'armour', '+', 1, 3)], 'Castle Age', 'Barracks', dict(food=300, gold=200), 40, 'shoulder to shoulder', 'infantry that stands arrows better'),
 ('Mongols', 'The Great Hunt', [('mangudai', 'sight', '+', 2), ('mangudai', 'attack', '+', 2, 20)], 'Imperial Age', 'Castle', dict(food=500, gold=500), 50, 'the hunt is a school of war', 'Mangudai with +2 against siege units and more sight'),
 ('Celts', 'Painted Warriors', [('raider', 'hp', '+', 10), ('raider', 'speed', 'x', 1.05)], 'Castle Age', 'Castle', dict(food=350, gold=150), 40, 'blue, loud and quick', 'Woad Raiders with 10 more HP and a little more speed'),
 ('Huns', 'Scourge', [('tarkan', 'attack', '+', 5, 11), ('tarkan', 'speed', 'x', 1.05)], 'Imperial Age', 'Castle', dict(food=500, gold=400), 50, 'where they ride, no house stands', 'Tarkans that burn buildings faster'),
 ('Spanish', 'Tercio', [('conquistador', 'armour', '+', 2, 4)], 'Imperial Age', 'Castle', dict(food=500, gold=500), 50, 'pike and shot together', 'Conquistadors with 2 more melee armour'),
 ('Romans', 'Marius\' Mules', [('centurion', 'hp', '+', 15), ('militia', 'speed', 'x', 1.05)], 'Castle Age', 'Barracks', dict(food=400, gold=200), 45, 'every man carries his own baggage', 'faster infantry and tougher Centurions'),
 ('Romans', 'Testudo', [('militia', 'armour', '+', 2, 3), ('militia', 'speed', 'x', .95)], 'Imperial Age', 'Barracks', dict(food=500, gold=350), 50, 'a roof of shields, and slower feet under it', 'infantry with +2 pierce armour but 5 percent slower'),
 ('Slavs', 'Druzhina Oath', [('boyar', 'hp', '+', 20)], 'Imperial Age', 'Castle', dict(food=600, gold=500), 50, 'the prince\'s own company', 'Boyars with 20 more HP'),
 ('Magyars', 'Parthian Shot', [('huszar', 'sight', '+', 2), ('horse_archer', 'speed', 'x', 1.05)], 'Imperial Age', 'Castle', dict(food=400, gold=500), 50, 'to flee, and to turn in the saddle', 'faster Cavalry Archers, and Magyar Huszars that see farther'),
 ('Malians', 'Gold of Bambuk', [('gbeto', 'gold', '+', -10)], 'Castle Age', 'Castle', dict(food=300, gold=300), 40, 'there is enough of it', 'Gbetos that cost 10 gold less'),
 ('Ethiopians', 'Lion of Judah', [('shotel', 'hp', '+', 10)], 'Imperial Age', 'Castle', dict(food=450, gold=450), 45, 'the banner goes before them', 'Shotel Warriors with 10 more HP'),
 ('Aztecs', 'Flower War', [('jaguar', 'attack', '+', 3, 1)], 'Castle Age', 'Castle', dict(food=300, gold=250), 40, 'a war for captives, not for land', 'Jaguar Warriors with +3 against infantry'),
 ('Mayans', 'Quetzal Feathers', [('plumed', 'speed', 'x', 1.05), ('eagle', 'hp', '+', 5)], 'Castle Age', 'Castle', dict(food=300, gold=300), 40, 'light as their crest', 'Plumed Archers and Eagles that are a bit better'),
 ('Koreans', 'Iron Wagons', [('wagon', 'armour', '+', 2, 3)], 'Imperial Age', 'Castle', dict(wood=500, gold=500), 50, 'plates on the wood', 'War Wagons with 2 more pierce armour'),
 ('Italians', 'Banco di San Giorgio', [('cart', 'speed', 'x', 1.1), ('cart', 'hp', '+', 50)], 'Castle Age', 'Market', dict(food=200, wood=200), 40, 'merchants who can pay for guards', 'faster Trade Carts that survive longer'),
 ('Portuguese', 'School of Sagres', [('galley', 'sight', '+', 2), ('galley', 'hp', 'x', 1.1)], 'Castle Age', 'Dock', dict(wood=400, gold=200), 50, 'pilots with charts', 'galleys with more HP and more sight'),
]
ids_of = lambda ops: [i for w, *_ in ops for i in LINE[w]]
HEAD = "from genieutils.datfile import DatFile\n\ndat = DatFile.parse('empires2_x2_p1.dat')\n"
def script(t, number=7900, buttons=True):
    civ, title, ops, age, place, costs, secs, *_ = t; c, _ = lines(ops); own = S.OWN[civ]; ot = S.TECHS[own]; C = list(costs.items()); rows = [f'    ResearchResourceCost({k.upper()}, {v}, 1),' for k, v in C] + ['    ResearchResourceCost(-1, -1, 0),'] * (3 - len(C)); q = '"' if "'" in title else "'"
    return f'''import copy
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
PATTERN = {own}                 # {ot['localised_name'] or ot['internal_name']}, which only the {civ} have
{age.upper().replace(' ', '_')}, {place.upper().replace(' ', '_')} = {AGE[age]}, {PLACE[place]}
FOOD, WOOD, STONE, GOLD = range(4)
TEXT = {number}                    # check that this number is free, see below

# 1. What it does
dat.effects.append(Effect({q}{title}{q}, [
{chr(10).join(c)}
]))

# 2. The technology: a copy of one that belongs to this civilization
tech = copy.deepcopy(dat.techs[PATTERN])
tech.name = {q}{title}{q}
tech.effect_id = len(dat.effects) - 1
tech.required_techs = ({age.upper().replace(' ', '_')}, -1, -1, -1, -1, -1)
tech.required_tech_count = 1
tech.resource_costs = (
{chr(10).join(rows)}
)
tech.language_dll_name, tech.language_dll_description = TEXT, TEXT + 1000
tech.language_dll_help, tech.language_dll_tech_tree = TEXT + 100000, TEXT + 150000

# 3. A button that nobody uses in this building
civ = dat.civs[tech.civ]
taken = {{p.button_id for t in dat.techs if t.civ in (-1, tech.civ) for p in t.research_locations if p.location_id == {place.upper().replace(' ', '_')}}}
taken |= {{p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == {place.upper().replace(' ', '_')}}}
free = [b for b in range(1, 16) if b not in taken]
print(civ.name, 'has these free buttons:', free)
tech.research_locations = [ResearchLocation(location_id={place.upper().replace(' ', '_')}, research_time={secs}, button_id=free[0], hot_key_id=0)]

dat.techs.append(tech)
dat.save('changed.dat')
print({q}{title} is technology{q}, len(dat.techs) - 1)
'''
def run(code, civs=('Saracens', 'Franks'), ids=()):
    """Runs a script on the stand-in and returns what it would have saved"""
    dat = S.stand_in(civs, sorted(set(ids) | {83, 109})); before = copy.deepcopy(dat); saved = []
    with mock.patch.object(DatFile, 'parse', lambda path: dat), mock.patch.object(DatFile, 'save', lambda self, path: saved.append(path)), contextlib.redirect_stdout(io.StringIO()): exec(compile(code, 'lesson', 'exec'), {})
    assert saved == ['changed.dat']; S.survives(dat); return before, dat
def values(u): return (u.hit_points, u.line_of_sight, round(u.speed, 4), u.garrison_capacity, tuple(sorted((a.class_, a.amount) for a in u.type_50.attacks if a.amount)), tuple(sorted((a.class_, a.amount) for a in u.type_50.armours if a.amount)), round(u.type_50.reload_time, 4), round(u.type_50.max_range, 4), tuple((c.type, c.amount) for c in u.creatable.resource_costs))
def prove(t, code, everyone=False, age=None, costs=None):
    civ, title, ops, age0, place, costs0, secs, *_ = t; other = 'Franks' if civ != 'Franks' else 'Saracens'; want = ids_of(ops); spare = [i for i in (4, 38, 74) if i not in want]; a, b = run(code, (other, civ), want + spare); new = len(b.techs) - 1; x = b.techs[new]
    assert x.name == title and len(b.techs) == len(a.techs) + 1 and len(b.effects) == len(a.effects) + 1 and b.civs[2].name == civ and x.civ == (-1 if everyone else 2), (title, x.civ)
    assert {c.type: c.amount for c in x.resource_costs if c.type >= 0} == {GOOD[k]: v for k, v in (costs or costs0).items()} and x.research_locations[0].location_id == PLACE[place] and x.research_locations[0].research_time == secs
    need = AGE[age or age0]
    try: S.research(b, 2, new, [r for r in (101, 102, 103) if r < need]); raise AssertionError('too early')
    except PermissionError: pass
    if not everyone:
        try: S.research(b, 1, new); raise AssertionError('wrong civilization')
        except PermissionError: pass
    S.research(b, 2, new)
    for i in want: assert values(a.civs[2].units[i]) != values(b.civs[2].units[i]), (title, i)
    for i in spare: assert values(a.civs[2].units[i]) == values(b.civs[2].units[i])
    for i in want: assert values(a.civs[1].units[i]) == values(b.civs[1].units[i])
    # the numbers themselves, reckoned here a second time from the spec
    for who, attr, op, v, *k in ops:
        for i in LINE[who]:
            p, n = (S.spot(z.civs[2].units[i], ATTR[attr][0], packed(k[0], v) if k else 0)[0]() for z in (a, b)); assert abs(n - (p + v if op == '+' else p * v)) <= (.51 if attr == 'hp' else 1e-4), (title, i, p, n)
    return b
def texts(t, number=7900):
    civ, title, ops, *_ = t; w = '; '.join(f'{", ".join(name(i) for i in ids)}: {say}' for ids, say in lines(ops)[1]); return f'{number} "{title}"\n{number + 1000} "Research {title}"\n{number + 21000} "Research <b>{title}</b> (<cost>)<br>\\n{w}"\n{number + 10000} "{title}: {w}"'
FILES = '''**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
{texts}
```
'''
LIMIT = 'I have run the script on a small stand-in for the data file, not on yours, and not in the game.'
def spoken(ops):
    L = []
    for ids, say in lines(ops)[1]: L.append(f'- {", ".join(name(i) for i in ids)}: {say}')
    return '\n'.join(L)
def full(t, lead): return f'{lead}\n\n{spoken(t[2])}\n- {t[4]}, {t[3]}, {" and ".join(f"{v} {k}" for k, v in t[5].items())}, {t[6]} seconds\n\n```python\n{script(t).strip()}\n```\n\n{FILES.format(texts=texts(t))}\n**Before you trust it**\n1. Look in `key-value-strings-utf8.txt` of the game whether 7900, 8900, 17900 and 28900 are free. If not, choose another `TEXT`.\n2. Work on a **copy** of the data file, and start a game against the computer as the {t[0]}.\n3. Everyone in a multiplayer game needs both mods.\n\nThe technology works without standing in the technology tree. That picture comes from another file, `civTechTrees.json`, which I have left alone. {LIMIT}'
OPEN = ['I want to make a new technology for the {c} civ', 'How do I add a new technology for the {c}?', 'make me a new unique tech for {c}', 'Can you design a new technology for the {c}? I have no idea yet what it should do.', 'I want {c} to have a third unique technology.']
MISSPELT = {'Saracens': 'I want to make a new technology for the Seracen civ'}
CLOSED = ['I want a new technology for the {c}: {w}.', 'New tech for the {c} please, called "{n}": {w}.', 'How do I make a technology "{n}" that only the {c} can research? It should give {w}.', '{c} data mod: {w}, as something you research in the {p}.']


def designs():
    out = []; rng = random.Random(7); seen = set()
    for n, t in enumerate(T):
        civ, title, ops, age, place, costs, secs, sense, ask = t; prove(t, script(t))
        if civ not in seen: q = MISSPELT.get(civ) or rng.choice(OPEN).format(c=civ); lead = rng.choice(['With pleasure. You have not said what it should do, so I propose one, and we can change it: **{}**, {}.', 'Gladly. Since the choice is mine, I give them **{}**: {}. If you had something else in mind, say so, and I change it.', 'Here is a proposal: **{}**, {}. Name, price and effect are easy to change afterwards.']).format(title, sense); out.append(([q, full(t, lead)], 'a new technology'))
        seen.add(civ)
        if n % 3 != 1 or civ == 'Saracens': out.append(([rng.choice(CLOSED).format(c=civ, n=title, w=ask, p=place), full(t, f'**{title}**, {sense}. A new technology needs two things in the data file: an **effect**, which says what changes, and the **technology** itself, which says who, where, when and for how much.')], 'a new technology'))
    return out
def follow():
    """A second wish about the same technology: only the lines that change, proved in the whole script"""
    out = []; rng = random.Random(11)
    for n, t in enumerate(T):
        civ, title, ops, age, place, costs, secs, sense, ask = t; code = script(t); kind = ('cheaper', 'everyone', 'earlier', 'also', 'team')[n % 5]
        if kind == 'cheaper': half = {k: v // 2 for k, v in costs.items()}; C = list(half.items()); new = 'tech.resource_costs = (\n' + '\n'.join([f'    ResearchResourceCost({k.upper()}, {v}, 1),' for k, v in C] + ['    ResearchResourceCost(-1, -1, 0),'] * (3 - len(C))) + '\n)'; old = code[code.index('tech.resource_costs'):code.index('\n)\n', code.index('tech.resource_costs')) + 2]; code2 = code.replace(old, new); prove(t, code2, costs=half); q = 'Good, but make it half the price.'; a = f'Gladly. Replace the block with the costs:\n\n```python\n{new}\n```\n\nIt always has three places; an empty one is `(-1, -1, 0)`.'
        elif kind == 'everyone': line = "tech.civ = -1                  # every civilization"; code2 = code.replace('dat.techs.append(tech)', line + '\ndat.techs.append(tech)'); prove(t, code2, everyone=True); q = 'And if all civilizations should have it?'; a = f'One line, directly above `dat.techs.append(tech)`:\n\n```python\n{line}\n```\n\n`-1` means nobody in particular, so everybody. Then look for a button that is free for **all**: in the line that begins with `taken`, take away `if t.civ in (-1, tech.civ)`. Otherwise it may cover the button of another civilization.'
        elif kind == 'earlier':
            to = 'Feudal Age' if age == 'Castle Age' else 'Castle Age'; v = to.upper().replace(' ', '_'); new = f'tech.required_techs = ({AGE[to]}, -1, -1, -1, -1, -1)     # {to}'; old = re.search(r'tech\.required_techs = .*', code)[0]; code2 = code.replace(old, new); prove(t, code2, age=to); q = f'Can I have it in the {to} already?'; a = f'Yes. The ages are technologies too, and this is the one it waits for:\n\n```python\n{new}\n```\n\n{"Mind that one cannot build a Castle before the Castle Age, so there it would wait in vain." if place == "Castle" and to == "Feudal Age" else f"Mind the balance: what is fair in the {age} may decide the game one age earlier. I would make it a little weaker or dearer."}'
        elif kind == 'also':
            extra = ('monk', 'hp', '+', 10) if 'monk' not in str(ops) else None; L = lines([extra])[0][0]; code2 = code.replace('\n]))', '\n' + L + '\n]))'); prove((civ, title, ops + [extra], *t[3:]), code2); q = 'Let it also give Monks 10 more hit points.'; a = f'One more line in the list of effects:\n\n```python\n{L}\n```\n\nAn effect may hold as many commands as you like, for units that have nothing to do with each other. Add it to the description in the text file as well, or the player will never learn of it.'
        else:
            types = {int(x) for x in re.findall(r'EffectCommand\((\d)', code)}; code2 = re.sub(r'EffectCommand\((\d),', lambda m: f'EffectCommand({int(m[1]) + 10},', code); a_, b_ = run(code2, ('Franks', civ) if civ != 'Franks' else ('Saracens', civ), ids_of(ops)); S.research(b_, 2, len(b_.techs) - 1); assert all(values(a_.civs[1].units[i]) != values(b_.civs[1].units[i]) for i in ids_of(ops)); q = 'Could my allies get the bonus too?'; a = 'Yes. Add 10 to the first number of each `EffectCommand`: ' + ' and '.join(f'{x} becomes {x + 10}' for x in sorted(types)) + f'. These are the same commands "for the team". You research it, and the allies have it as well.\n\n```python\n{chr(10).join(re.sub(r"Command[(](\d),", lambda m: f"Command({int(m[1]) + 10},", l) for l in lines(ops)[0])}\n```\n\nAn ally gains only if he has such units: these are {", ".join(name(i) for i in ids_of(ops)[:2])}{" and more" if len(ids_of(ops)) > 2 else ""}.'
        out.append(([f'I want a new technology for the {civ}, "{title}": {ask}.', full(t, f'**{title}**, {sense}. First the effect, then the technology.'), q, a], 'two wishes'))
    return out


OLD = [(28, 'Bimaristan'), (454, 'Counterweights'), (39, 'Husbandry'), (22, 'Loom'), (93, 'Ballistics'), (47, 'Chemistry'), (435, 'Bloodlines'), (213, 'Wheelbarrow'), (8, 'Town Watch'), (436, 'Parthian Tactics'), (140, 'Guard Tower'), (67, 'Forging'), (48, 'Caravan'), (50, 'Masonry')]
def changes():
    out = []; rng = random.Random(3)
    for i, n in OLD:
        assert n.lower() in (S.TECHS[i]['localised_name'] or S.TECHS[i]['internal_name']).lower(), (i, n, S.TECHS[i])
        f, g = rng.choice([50, 100, 150, 250]), rng.choice([25, 50, 75, 100]); s = rng.choice([15, 20, 25, 30])
        code = f"{HEAD.replace('from genieutils.datfile import DatFile', 'from genieutils.datfile import DatFile' + chr(10) + 'from genieutils.tech import ResearchResourceCost')}FOOD, GOLD = 0, 3\n\ntech = dat.techs[{i}]          # {n}\ntech.resource_costs = (\n    ResearchResourceCost(FOOD, {f}, 1),\n    ResearchResourceCost(GOLD, {g}, 1),\n    ResearchResourceCost(-1, -1, 0),\n)\nfor place in tech.research_locations:\n    place.research_time = {s}\n\ndat.save('changed.dat')\n"
        a, b = run(code); assert [(c.type, c.amount) for c in b.techs[i].resource_costs[:2]] == [(0, f), (3, g)] and sum(x != y for x, y in zip(a.techs, b.techs)) == 1
        out.append(([rng.choice([f'In my data mod {n} should cost {f} food and {g} gold and take {s} seconds.', f'Change the price of {n} to {f} food, {g} gold, research time {s} s. Python.']), f'{n} is technology {i}, and its number is its place in the list.\n\n```python\n{code.strip()}\n```\n\nA technology is there only once, for all civilizations; you need no loop over them, as you do with units. Only this one entry changes. {LIMIT}'], 'a changed technology'))
        code = f"{HEAD}\nfor place in dat.techs[{i}].research_locations:     # {n}\n    place.location_id = -1                     # no building offers it any more\ndat.techs[{i}].effect_id = -1                     # and it does nothing, whatever happens\n\ndat.save('changed.dat')\n"; a, b = run(code)
        try: S.research(b, 1, i); raise AssertionError
        except PermissionError: pass
        out.append(([rng.choice([f'How do I remove {n} from the game with a data mod?', f'Nobody should be able to research {n} in my mod.']), f'Take it out of its building, but leave the technology itself where it is:\n\n```python\n{code.strip()}\n```\n\nThe second step matters: the game has technologies without a building that it applies by itself, such as civilization bonuses. Without an effect nothing can happen either way.\n\nNever delete it from `dat.techs`. All technologies behind it would move up by one place, and every number in the game that points to them would then mean something else. {LIMIT}'], 'a changed technology'))
    return out


def reading():
    out = []; rng = random.Random(9); seen = set(); R = 'What does this line in a technology\'s effect do?\n\n`{}`'
    for _ in range(400):
        w = rng.choice(list(LINE)); i = rng.choice(LINE[w]); k = rng.randint(0, 6); team = rng.random() < .25; who = f'the {name(i)}'; z = 10 if team else 0; whose = ' of the whole team' if team else ''
        if k == 0: v = rng.choice([5, 10, 15, 20, 40]); L = f'EffectCommand({4 + z}, {i}, -1, 0, {float(v)})'; a = f'It gives {who}{whose} {v} more hit points. {4 + z} means "add"{" for the team" if team else ""}, {i} is the unit, 0 the hit points.'
        elif k == 1: v = rng.choice([.8, .9, 1.1, 1.15, 1.2]); at, n = rng.choice([(5, 'speed'), (10, 'pause between two attacks'), (0, 'number of hit points')]); L = f'EffectCommand({5 + z}, {i}, -1, {at}, {v})'; a = f'It multiplies the {n} of {who}{whose} by {v}, so it {"grows" if v > 1 else "falls"} by {abs(v - 1) * 100:.0f} percent.' + (' A shorter pause means that he attacks faster.' if at == 10 and v < 1 else ' A longer pause means that he attacks more slowly.' if at == 10 else '')
        elif k == 2: c, v, at = rng.choice(list(KLASS)), rng.randint(1, 12), rng.choice([8, 9]); d = packed(c, v); L = f'EffectCommand({4 + z}, {i}, -1, {at}, {float(d)})'; assert S.unpack(d) == (c, v); a = f'It gives {who}{whose} {v} more {"armour" if at == 8 else "attack"} of class {c} ({KLASS[c]}).\n\nIn the attributes 8 and 9 the last number holds two things at once: {d} = {c} x 256 + {v}.'
        elif k == 3: L = f'EffectCommand({2 + z}, {i}, 1, -1, 0.0)'; a = f'It makes {who} available{" to the whole team" if team else ""}. Type 2 switches a unit on (1) or off (0).'
        elif k == 4 and len(LINE[w]) > 1: i, j = LINE[w][:2]; L = f'EffectCommand({3 + z}, {i}, {j}, -1, 0.0)'; a = f'It turns every {name(i)}{whose} into {name(j)}, those on the map and those to come.'
        elif k == 5: g, v = rng.choice(list(GOOD.items())), 0; v = rng.choice([100, 200, 300, 500]); L = f'EffectCommand({1 + z}, {g[1]}, 1, -1, {float(v)})'; a = f'It gives {"each player of the team" if team else "the player"} {v} {g[0]}, once. {1 + z} is the resource command; the third number, 1, means "add". With 0 there it would **set** the {g[0]} to {v}.'
        else: c, n = rng.choice([(6, 'infantry'), (0, 'foot archers'), (12, 'cavalry'), (18, 'monks')]); v = rng.choice([5, 10, 15]); L = f'EffectCommand({4 + z}, -1, {c}, 0, {float(v)})'; a = f'It gives all units of class {c}, the {n}{whose}, {v} more hit points. Here the second number is -1, so no single unit is meant, and the third names a class.'
        if L in seen: continue
        seen.add(L); ids = [x for x in LINE[w]]; dat = S.stand_in(('Saracens', 'Franks'), set(ids) | {74, 4, 38, 125}); e = eval(L, {'EffectCommand': EffectCommand}); dat.effects[0].effect_commands = [e]; dat.techs[39].effect_id = 0
        for c in dat.civs:
            for u in c.units:
                if u: u.enabled = 0
        old = copy.deepcopy(dat); S.research(dat, 1, 39)
        mine, ally = (any(x != y for x, y in zip(dat.civs[n].units, old.civs[n].units) if x) or dat.civs[n].resources != old.civs[n].resources for n in (1, 2)); assert mine and ally == team, L
        if k == 5: assert dat.civs[1].resources[g[1]] == v
        out.append(([R.format(L), a], 'reading an effect'))
        if len(out) == 36: break
    for c, v in [(4, 2), (3, 1), (8, 10), (1, 5), (11, 20), (30, 9), (5, 15), (16, 4), (4, -1), (3, -2)]:
        d = packed(c, v); assert S.unpack(d) == (c, v); out.append(([rng.choice([f'I want {v:+d} {KLASS[c]} attack in an effect command. What number goes into d?', f'What is the packed value for {v:+d} attack of class {c} ({KLASS[c]})?']), f'{d}.\n\nThe class times 256, plus the amount: {c} x 256 + {abs(v)} = {abs(d)}.' + (' For a loss the whole number is negative, not the amount alone.' if v < 0 else '') + f' In Python I would write it so that one can read it later: `{"-" if v < 0 else ""}({c} * 256 + {abs(v)})`.'], 'packed numbers'))
    return out


good = script(T[0])
def faults():
    def cut(a, b): assert good.count(a) == 1, a; return good.replace(a, b)
    want = ids_of(T[0][2]); new = lambda d: d.techs[-1]; out = []
    def add(q, broken, a, old, fix, test):
        """`test` must fail on the broken script and hold on the good one"""
        for code, ok in ((broken, False), (good, True)):
            try: r = bool(test(run(code, ('Franks', 'Saracens'), want + [38])[1]))
            except Exception: r = False
            assert r == ok, (q, r)
        out.append(([f'{q}\n\n```python\n{old}\n```', f'{a}\n\n```python\n{fix}\n```'], 'a fault'))
    hp = lambda d: (S.research(d, 2, len(d.techs) - 1), d.civs[2].units[282].hit_points == int(S.UNITS[282]['hit_points']) + 15)[1]
    i = good.index('dat.effects.append'); eff = good[i:good.index('# 2.')].strip(); L = lines(T[0][2])[0]
    add('I research my technology and it does something completely different from what I wrote.', cut('tech.effect_id = len(dat.effects) - 1', ''), 'It is a copy of Bimaristan, and it still has the effect of Bimaristan. Give it your own:', "tech = copy.deepcopy(dat.techs[28])\ntech.name = 'Furusiyya'\ndat.techs.append(tech)", "tech = copy.deepcopy(dat.techs[28])\ntech.name = 'Furusiyya'\ntech.effect_id = len(dat.effects) - 1     # the effect I have just added\ndat.techs.append(tech)", hp)
    add('Bimaristan is gone! In its place stands my new technology.', cut('copy.deepcopy(dat.techs[PATTERN])', 'dat.techs[PATTERN]'), 'You have not made a copy. `tech` **is** Bimaristan, under a second name, so every change strikes the original. Copy it:', "tech = dat.techs[28]\ntech.name = 'Furusiyya'\ndat.techs.append(tech)", "import copy\n\ntech = copy.deepcopy(dat.techs[28])\ntech.name = 'Furusiyya'\ndat.techs.append(tech)", lambda d: d.techs[28].name == 'Bimaristan')
    add('The technology shows up for the Franks too, and it was meant for the Saracens.', cut('dat.techs.append(tech)', 'tech.civ = -1\ndat.techs.append(tech)'), '`-1` means every civilization. Leave the value that the copy brought with it, or take it from a technology that only they have:', 'tech.civ = -1', 'tech.civ = dat.techs[28].civ        # Bimaristan belongs to the Saracens', lambda d: new(d).civ == 2)
    add('My technology is available from the first second of the game.', cut('tech.required_tech_count = 1', 'tech.required_tech_count = 0'), 'The list says what is needed, but the count says **how many** of them must be done, and yours says none:', 'tech.required_techs = (103, -1, -1, -1, -1, -1)\ntech.required_tech_count = 0', 'tech.required_techs = (103, -1, -1, -1, -1, -1)\ntech.required_tech_count = 1', lambda d: new(d).required_tech_count == 1)
    add('The technology can never be researched, its button stays away even in the Imperial Age.', cut('tech.required_tech_count = 1', 'tech.required_tech_count = 2'), 'It waits for two finished technologies, but only one stands in the list. Two can never be reached:', 'tech.required_techs = (103, -1, -1, -1, -1, -1)\ntech.required_tech_count = 2', 'tech.required_techs = (103, -1, -1, -1, -1, -1)\ntech.required_tech_count = 1', hp)
    add('Only the normal Mameluke gets the 15 HP. As soon as I upgrade to Elite the bonus is gone.', cut(L[1] + '\n', ''), 'The Elite Mameluke is a unit of its own, number 556. An effect reaches only the units it names, so name both:', 'EffectCommand(4, 282, -1, 0, 15.0)', 'EffectCommand(4, 282, -1, 0, 15.0),    # Mameluke\nEffectCommand(4, 556, -1, 0, 15.0),    # Elite Mameluke', lambda d: (S.research(d, 2, len(d.techs) - 1), d.civs[2].units[556].hit_points == int(S.UNITS[556]['hit_points']) + 15)[1])
    add('I wanted +2 melee attack for the Mameluke but nothing happens when I research it.', good.replace('(4 * 256 + 2)', '2.0'), 'For attack and armour the last number must also say **which class**. Your 2 means two points of class 0, but melee is class 4:', 'EffectCommand(4, 282, -1, 9, 2.0)', 'EffectCommand(4, 282, -1, 9, 4 * 256 + 2)', lambda d: (S.research(d, 2, len(d.techs) - 1), next(a.amount for a in d.civs[2].units[282].type_50.attacks if a.class_ == 4) == int(S.UNITS[282]['attack']) + 2)[1])
    add('Instead of 15 more HP my Mameluke has 15 HP in all and dies at once.', good.replace('EffectCommand(4, 282, -1, 0', 'EffectCommand(0, 282, -1, 0'), 'The first number says what is done: 0 **sets** the value, 4 **adds** to it, 5 **multiplies** it. You have set it to 15:', 'EffectCommand(0, 282, -1, 0, 15.0)', 'EffectCommand(4, 282, -1, 0, 15.0)', hp)
    out.append((['I deleted a technology from `dat.techs` with `del` and now half of the technologies do the wrong thing.\n\n```python\ndel dat.techs[28]\n```', 'A technology\'s number is its place in the list. When you take one out, all behind it move up, and everything that points to them by number now points to a neighbour.\n\nTake a fresh copy of the data file and only hide the one you do not want:\n\n```python\nfor place in dat.techs[28].research_locations:\n    place.location_id = -1\ndat.techs[28].effect_id = -1\n```\n\nNew ones always go to the end, with `append`.'], 'a fault'))
    return out


HAND = [
 ('What is the difference between an effect and a technology in the data file?', 'The **effect** says what changes: "Mamelukes get 15 hit points". The **technology** says who may have it, where, in which age, for how much and how long, and it names its effect by number.\n\nThey are separate because not every effect is researched. Civilization bonuses and the technology trees are effects as well. For a new technology you need one of each, and you add the effect first, so that you know its number.'),
 ('Can I make a new technology without a data mod, only with a random map script or a scenario?', 'Not a wholly new one, but you can dress up a **blank** one. The data file of DE holds many unused technologies called "New Research", without any effect, for example number 73.\n\n**In a scenario**, triggers can give it a face: `Change Technology Name`, `Change Technology Description`, `Change Technology Icon` and `Change Research Location`. Then a trigger with the condition `Research Technology` waits for it and does what you want, for example `Modify Attribute` on the Mamelukes. The editor does not show these blank ones in its list, so write the triggers with AoE2ScenarioParser in Python. The adex tools of Anton Yashchenko work this way.\n\n**In a random map**, `effect_amount MODIFY_TECH` and XS with `cModifyTech` know `ATTR_SET_LOCATION`, `ATTR_SET_BUTTON`, `ATTR_SET_ICON` and `ATTR_SET_NAME` (in XS `cAttrSetLocation` and so on). The name there is the number of a text that the game already has.\n\n**The price is the weak point.** In a scenario, `Change Technology Cost` lets you choose the goods and the amounts, but the modders\' guide knows two bugs there: the price changes for all players, and you must first set the old costs to -1. In XS, the guide says, you can change only the amounts of goods that a technology already costs, and a blank one costs nothing. So try the price first, before you build on it.\n\nWith a data mod you have none of these limits, but everyone must install it. I have not tried the blank ones in the game myself.'),
 ('What do I need to make a data mod?', '1. A computer with the game, and a **copy** of `empires2_x2_p1.dat`. It lies in the game folder under `resources/_common/dat`.\n2. Either Advanced Genie Editor, where you click through the entries, or Python with `pip install genieutils-py`.\n3. A mod folder of your own under `mods/local`, in which the same folders stand as in the game.\n\nI would take Python for anything you may want to do again. After an update of the game you run the script once more on the new data file, instead of clicking everything again.'),
 ('Where do I find out which number a civilization has in the data file?', 'Do not trust a list, ask the file:\n\n```python\nfrom genieutils.datfile import DatFile\n\ndat = DatFile.parse(\'empires2_x2_p1.dat\')\nfor number, civ in enumerate(dat.civs):\n    print(number, civ.name)\n```\n\nIf you only want to know whose a technology is, it is even shorter: `dat.techs[28].civ` is the number of the civilization that has Bimaristan, the Saracens.'),
 ('My new technology has no name in the game, the button is there but the text is empty or wrong.', 'The name in `tech.name` is only for us modders. The player sees the text whose **number** stands in `language_dll_name`, and that text belongs into a mod of its own beside the data mod, in `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`:\n\n```text\n7900 "Furusiyya"\n8900 "Research Furusiyya"\n28900 "Research <b>Furusiyya</b> (<cost>)<br>\\nMamelukes have 15 more hit points."\n```\n\nTake care with the help text: in the data file stands 107900, in the text file 28900. It is always 79000 less. The technology tree text is 157900 in the data file and 17900 in the text file.\n\nThe `en` in that path stands for English. For players in other languages I would expect the same file to be needed in their folder, but I have not been able to check it.'),
 ('Will my data mod work after the next game update?', 'The game switches mods off after an update, so you must at least switch it on again. And it carries the **old** data file, with the old prices and without what is new. That can go wrong quietly, or loudly.\n\nSo keep the script, not only the result. After each update: copy the new `empires2_x2_p1.dat`, run the script again, test, publish. If the script finds things by their number, look whether the numbers still name the same things; print the names.'),
 ('Can I put my data mod into a random map?', 'No, they are two different things. The map is an `.rms` file, which the host sends to everyone. A data mod changes the data file, and every player must have it installed and switched on before the game.\n\nYou can build a map **for** your mod, and say so in its name. But ask yourself first whether you need the mod: prices, hit points, starting goods and much else can be changed from the map script itself.'),
 ('How strong should a new technology be?', 'Compare it with one that exists. Counterweights costs 650 food and 500 gold and gives the trebuchets and mangonels 15 percent more attack, in the Imperial Age. Husbandry costs 150 food and makes riders 10 percent faster.\n\nMy rule: one clear thing, for one kind of unit, that one can feel but that does not decide the game alone. If you need the word "and" three times in its description, it is two technologies.'),
 ('Should I use Advanced Genie Editor or Python for a new technology?', 'For a single change that you want to **see**, the editor: it shows each entry with its name, and you learn how the file is built. For a mod you want to keep, Python: the script is at the same time the list of what you have done, and after an update of the game it runs again.\n\nMany do both: look in the editor, write in Python.'),
 ('Can one technology require another one of mine?', 'Yes. Put the number of the first into the list of the second:\n\n```python\nfirst_number = len(dat.techs)\ndat.techs.append(first)\n\nsecond.required_techs = (first_number, 103, -1, -1, -1, -1)     # the first one and the Imperial Age\nsecond.required_tech_count = 2\ndat.techs.append(second)\n```\n\nThere are six places. The count says how many of them must be done, so with a count of 1 **either** would be enough. That is useful too.'),
 ('I want a technology that gives 300 gold once. Possible?', 'Yes, with the resource command in its effect:\n\n```python\nEffectCommand(1, 3, 1, -1, 300.0)      # resource 3 is gold; the 1 after it means "add"\n```\n\nThink of the price. A technology for 200 food that gives 300 gold will be bought by everyone in every game, and then it is no longer a decision but a duty.'),
 ('I want to make a new technology', 'Gladly, and I need one thing from you: **for which civilization, or for all?**\n\nIf you already know what it should do, tell me that too. If not, I will propose something that fits them. The age, the price and the building we can settle afterwards.'),
]


def rows():
    R = designs() + follow() + changes() + reading() + faults() + [(list(h), 'by hand') for h in HAND]; seen = set()
    return [(t, k) for t, k in R if not (len(t) == 2 and t[0] in seen or seen.add(t[0]))]
if __name__ == '__main__':
    R = rows(); random.Random(2).shuffle(R)
    (ROOT / 'next_class/tech_v1.jsonl').write_text(''.join(json.dumps({'contents': [{'role': 'model' if i % 2 else 'user', 'parts': [{'text': x}]} for i, x in enumerate(t)]}, ensure_ascii=False) + '\n' for t, _ in R), encoding='utf-8')
    with (ROOT / 'next_class/tech_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'kind', 'source']); w.writerows([i, k, 'our own; genieutils-py, auto-mods (MIT), Advanced Genie Editor, aoe2techtree, halfon, ugc.aoe2.rocks'] for i, (_, k) in enumerate(R, 1))
    print(len(R), 'lessons; longest', max(sum(map(len, t)) for t, _ in R), dict(collections.Counter(k for _, k in R)))
