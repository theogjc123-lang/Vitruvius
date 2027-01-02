"""New units as a data mod. Writes next_class/units_v1.jsonl and its _sources.csv.
Run with the Python that has genieutils-py: python3 scripts/unit_lessons.py
Each script is run on scripts/dat_stage.py, which has the real DE numbers; then we look who has the unit, what it can do, and that the old one is unharmed.
Sources: auto-mods (HSZemi, MIT: Elite Petard, Rewarding Snipes, Exploding Kings, Pocket Horse, Flying Dutchman, Matryoshka), Advanced Genie Editor (fields, text numbers, which pictures belong to a unit), genieutils-py, aoe2techtree (numbers), ugc.aoe2.rocks. All words our own."""
import collections, contextlib, copy, csv, io, json, random, re
from pathlib import Path
from unittest import mock
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand
import dat_stage as S
from tech_lessons import PLACE, GOOD, KLASS, LIMIT, name, FILES
ROOT = Path(__file__).resolve().parent.parent
CLASS = {**KLASS, 19: 'unique units', 21: 'ordinary buildings', 29: 'eagle warriors'}
def U(*a, **k): return a + (k,)
# civilization, name, base, building, sense, how one asks, {what: value}; att/arm: {class: amount}
D = [
 U('Saracens', 'Ansar', 282, 'Castle', 'the chosen riders of the guard', 'a tougher Mameluke, better still against cavalry', hp=95, att={8: 12}, train=26, cost=dict(food=70, gold=95)),
 U('Saracens', 'Camel Courier', 329, 'Stable', 'who brings the news before the enemy does', 'a very fast camel that sees far but fights badly', speed=1.65, sight=9, hp=70, att={4: 4}, cost=dict(food=45, gold=40)),
 U('Romans', 'Praetorian', 75, 'Castle', 'the guard of the emperor, and sometimes his heir', 'an elite swordsman from the Castle', hp=80, att={4: 11}, arm={4: 3, 3: 2}, train=18, cost=dict(food=70, gold=45)),
 U('Romans', 'Speculator', 448, 'Stable', 'who sees and is not seen', 'a better scout', speed=1.5, sight=9, cost=dict(food=90)),
 U('Franks', 'Gendarme', 38, 'Castle', 'iron from crest to hoof', 'a heavy knight from the Castle', hp=130, att={4: 12}, arm={4: 3, 3: 3}, speed=1.3, train=32, cost=dict(food=85, gold=95)),
 U('Britons', 'Forester', 24, 'Castle', 'he knows every tree, and every deer', 'a crossbowman with longer range but fewer HP', range=6, sight=8, hp=32, train=24, cost=dict(wood=35, gold=50)),
 U('Goths', 'Oathsworn', 41, 'Castle', 'he will not leave the field before his lord', 'a stronger Huskarl, but slower to train', hp=75, att={4: 12}, train=20, cost=dict(food=80, gold=45)),
 U('Teutons', 'Halfbrother', 38, 'Castle', 'who fights for the Order without the white cloak', 'a cheap knight with fewer HP', hp=85, att={4: 9}, train=22, cost=dict(food=55, gold=55)),
 U('Japanese', 'Ronin', 291, 'Castle', 'a man without a lord, and without mercy', 'a Samurai with more attack and less armour', att={4: 13}, arm={4: 0, 3: 0}, speed=1.1, cost=dict(food=50, gold=35)),
 U('Chinese', 'Heavy Repeater', 279, 'Siege Workshop', 'many bolts and a patient crew', 'a faster shooting but weaker scorpion', reload=2.4, att={3: 8}, hp=45, cost=dict(wood=85, gold=85)),
 U('Byzantines', 'Axe Guard', 692, 'Castle', 'northmen in the pay of the emperor', 'their own Berserk', hp=65, arm={4: 2, 3: 2}, train=18, cost=dict(food=70, gold=35)),
 U('Byzantines', 'Border Spearman', 93, 'Barracks', 'who sleeps with his boots on', 'a spearman with more HP', hp=60, arm={3: 1}, cost=dict(food=40, wood=30)),
 U('Persians', 'Shield Rider', 40, 'Castle', 'a wall that gallops', 'a heavy rider who is good against infantry', hp=125, att={1: 15}, arm={4: 3}, speed=1.25, cost=dict(food=75, gold=85)),
 U('Turks', 'Solak', 46, 'Castle', 'the bodyguard, who walks beside the sultan', 'a Janissary with armour', hp=45, arm={4: 2, 3: 2}, range=6, cost=dict(food=65, gold=60)),
 U('Vikings', 'Wolfskin', 692, 'Castle', 'he bites his shield before the battle', 'a Berserk with much attack and no armour', att={4: 16}, arm={4: 0, 3: 0}, speed=1.15, cost=dict(food=70, gold=30)),
 U('Mongols', 'Night Guard', 11, 'Castle', 'whoever passes the tent after dusk is arrested', 'a Mangudai with more HP but less speed', hp=80, speed=1.35, arm={3: 1}, cost=dict(wood=60, gold=75)),
 U('Celts', 'Gallowglass', 75, 'Castle', 'a hired axe from the western isles', 'a slow, strong foot soldier', hp=85, att={4: 13}, speed=0.9, arm={4: 2}, train=16, cost=dict(food=65, gold=35)),
 U('Huns', 'Ring Rider', 448, 'Stable', 'who circles the herd and the enemy alike', 'a light rider who hurts villagers and archers', att={4: 6, 15: 4}, hp=55, cost=dict(food=95)),
 U('Spanish', 'Rodelero', 75, 'Castle', 'sword and small round shield', 'a swordsman who stands arrows well', hp=60, arm={3: 5}, att={4: 9}, train=14, cost=dict(food=60, gold=35)),
 U('Slavs', 'Hearth Companion', 876, 'Castle', 'he eats at the table of the prince', 'a Boyar with more pierce armour', arm={3: 4}, hp=110, cost=dict(food=65, gold=85)),
 U('Magyars', 'Black Rider', 869, 'Castle', 'paid on time, and therefore loyal', 'a Magyar Huszar with more armour', hp=90, arm={4: 2, 3: 3}, speed=1.4, cost=dict(food=45, gold=60)),
 U('Malians', 'Gold Coast Archer', 4, 'Archery Range', 'whose bow is worth less than his bracelet', 'an archer with more range', range=5, sight=7, cost=dict(wood=30, gold=55)),
 U('Ethiopians', 'Lion Blade', 1016, 'Castle', 'with the mane on his shoulders', 'a Shotel Warrior who lives longer', hp=60, arm={4: 1, 3: 1}, train=11, cost=dict(food=60, gold=35)),
 U('Aztecs', 'Shorn One', 725, 'Castle', 'who has sworn never to step back', 'a Jaguar Warrior with more HP and attack', hp=80, att={4: 17}, train=16, cost=dict(food=70, gold=40)),
 U('Mayans', 'Holkan', 93, 'Barracks', 'the brave ones of the town', 'a fast spearman', speed=1.15, att={4: 4}, cost=dict(food=40, wood=25)),
 U('Italians', 'Bridge Guard', 24, 'Castle', 'paid by the day, and the day is long', 'a crossbowman with armour', hp=45, arm={4: 1, 3: 2}, speed=0.9, train=22, cost=dict(wood=30, gold=55)),
 U('Portuguese', 'Harbour Gunner', 5, 'Castle', 'more powder than patience', 'a hand cannoneer who reloads faster', reload=2.8, att={3: 15}, cost=dict(food=50, gold=60)),
 U('Koreans', 'River Lancer', 39, 'Archery Range', 'who shoots across the water', 'a cavalry archer with longer range', range=5, hp=45, cost=dict(wood=45, gold=70)),
 U('Khmer', 'Royal Scout', 448, 'Stable', 'who counts the elephants of the others', 'a scout with more HP', hp=65, sight=7, cost=dict(food=90)),
 U('Lithuanians', 'Forest Lancer', 38, 'Stable', 'who rides where there is no road', 'a light, fast knight', speed=1.45, hp=90, arm={4: 1}, cost=dict(food=60, gold=65)),
]
OLDNAMES = {v.lower() for r in S.UNITS.values() for v in (r['localised_name'], r['internal_name']) if v}
for d in D: assert d[1].lower() not in OLDNAMES, d[1]
def was(b, k, c=None):
    x = S.REAL[b]; return {'hp': x['HP'], 'speed': x['Speed'], 'sight': x['LineOfSight'], 'range': x['Range'], 'reload': x['ReloadTime'], 'train': x['TrainTime']}[k] if c is None else next((a['Amount'] for a in x['Attacks' if k == 'att' else 'Armours'] if a['Class'] == c), 0)
WORD = dict(hp='hit points', speed='speed', sight='line of sight', range='range', reload='seconds between two attacks', train='seconds to train')
def changes(d):
    L = []; b, k = d[2], d[-1]
    for a in ('hp', 'speed', 'range', 'reload', 'sight', 'train'):
        if a in k: L.append(f'{WORD[a]} {was(b, a):g} → {k[a]:g}')
    for c, v in k.get('att', {}).items(): L.append(f'{dict([(3, "pierce attack"), (4, "melee attack")]).get(c, "attack against " + CLASS[c])} {was(b, "att", c)} → {v}')
    for c, v in k.get('arm', {}).items(): L.append(f'{CLASS[c]} armour {was(b, "arm", c)} → {v}')
    old = {g.lower(): v for g, v in S.REAL[b]['Cost'].items() if v}; assert set(old) == set(k['cost']), (d[1], old); L.append('price ' + ', '.join(f'{v} {g}' for g, v in old.items()) + ' → ' + ', '.join(f'{k["cost"][g]} {g}' for g in old)); return L
def body(d, pad='    '):
    """The lines that make the copy a new unit"""
    k, L = d[-1], []
    if 'hp' in k: L.append(f'unit.hit_points = {k["hp"]}')
    if 'speed' in k: L.append(f'unit.speed = {k["speed"]}')
    if 'sight' in k: L.append(f'unit.line_of_sight = {float(k["sight"])}')
    if 'range' in k: L.append(f'unit.type_50.max_range = unit.type_50.displayed_range = {float(k["range"])}')
    if 'reload' in k: L.append(f'unit.type_50.reload_time = unit.type_50.displayed_reload_time = {k["reload"]}')
    for c, v in k.get('att', {}).items():
        L.append(f'put(unit.type_50.attacks, {c}, {v})'.ljust(40) + f'# {CLASS[c]}')
        if c == (3 if was(d[2], 'att', 3) > was(d[2], 'att', 4) else 4): L.append(f'unit.type_50.displayed_attack = {v}')
    for c, v in k.get('arm', {}).items():
        L.append(f'put(unit.type_50.armours, {c}, {v})'.ljust(40) + f'# {CLASS[c]}'); L.append(f'unit.type_50.displayed_melee_armour = {v}' if c == 4 else f'unit.creatable.displayed_pierce_armour = {v}')
    L += ['for cost in unit.creatable.resource_costs:', '    cost.amount = COST.get(cost.type, cost.amount)']; return '\n'.join(pad + x for x in L)
const = lambda x: x.upper().replace(' ', '_')
def script(d):
    civ, title, base, place, *_ , k = d; P = const(place); own = S.OWN[civ]; ot = S.TECHS[own]; helper = '''
def put(rows, kind, amount):
    """Sets an attack or an armour; adds the line if the unit has none of this class"""
    row = next((r for r in rows if r.class_ == kind), None)
    if row is None:
        rows.append(AttackOrArmor(kind, amount))
    else:
        row.amount = amount

''' if 'att' in k or 'arm' in k else ''
    return f'''import copy
from genieutils.datfile import DatFile
{"from genieutils.unit import AttackOrArmor" + chr(10) if helper else ""}
dat = DatFile.parse('empires2_x2_p1.dat')
BASE = {base}                    # {name(base)}, the unit we copy
{P} = {PLACE[place]}
FOOD, WOOD, STONE, GOLD = range(4)
COST = {{{", ".join(f"{g.upper()}: {v}" for g, v in k["cost"].items())}}}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[{own}].civ{" " * max(1, 11 - len(str(own)))}# {ot['localised_name'] or ot['internal_name']} belongs to the {civ}, so this is their number
new_id = len(dat.civs[0].units)        # the next free place is the number of the new unit
{helper}
# 1. A button that nobody uses in this building
taken = {{p.button_id for t in dat.techs if t.civ in (-1, owner) for p in t.research_locations if p.location_id == {P}}}
taken |= {{p.button_id for u in dat.civs[owner].units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == {P}}}
free = [b for b in range(1, 16) if b not in taken]
print('free buttons:', free)

# 2. The copy. Every civilization gets it, but only one may train it
for number, civ in enumerate(dat.civs):
    unit = copy.deepcopy(civ.units[BASE])
    civ.units.append(unit)
    if unit is None:
        continue
    unit.id = unit.copy_id = unit.base_id = new_id
    unit.name = '{title}'
    unit.enabled = 1 if number == owner else 0
{body(d)}
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = {P}, free[0], {k.get("train", was(base, "train"))}
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('{title} is unit', new_id)
'''
def run(code, civs, ids, prepare=None):
    dat = S.stand_in(civs, sorted(set(ids) | {83, 109})); prepare and prepare(dat); before = copy.deepcopy(dat); saved = []
    with mock.patch.object(DatFile, 'parse', lambda path: dat), mock.patch.object(DatFile, 'save', lambda self, path: saved.append(path)), contextlib.redirect_stdout(io.StringIO()): exec(compile(code, 'lesson', 'exec'), {})
    assert saved == ['changed.dat']; S.survives(dat); return before, dat
def pair(civ): return ('Franks' if civ != 'Franks' else 'Saracens', civ)
def prove(d, code, everyone=False, prepare=None, more=(), enabled=True):
    civ, title, base, place, *_, k = d; a, b = run(code, pair(civ), [base, *more], prepare); n = len(a.civs[0].units); u, o, old = b.civs[2].units[n], b.civs[1].units[n], a.civs[2].units[base]
    assert all(len(c.units) == len(b.civs[0].units) for c in b.civs) and u.id == n and u.name == title and u.enabled == int(enabled) and o.enabled == int(everyone), title
    assert [x for c in b.civs for x in c.units[:n]] == [x for c in a.civs for x in c.units], 'an old unit has changed'
    got = dict(hp=u.hit_points, speed=u.speed, sight=u.line_of_sight, range=u.type_50.max_range, reload=u.type_50.reload_time, train=u.creatable.train_locations[0].train_time)
    for w in got: assert abs(got[w] - k.get(w, was(base, w))) < 1e-6, (title, w, got[w])
    for w, rows, before in (('att', u.type_50.attacks, old.type_50.attacks), ('arm', u.type_50.armours, old.type_50.armours)):
        want = {r.class_: r.amount for r in before}; want.update(k.get(w, {})); assert {r.class_: r.amount for r in rows} == want and len(rows) == len(before) + len(set(k.get(w, {})) - {r.class_ for r in before}), (title, w, rows, before)
    assert {c.type: c.amount for c in u.creatable.resource_costs if c.type in (0, 1, 2, 3)} == {GOOD[g]: v for g, v in k['cost'].items()} and [c for c in u.creatable.resource_costs if c.type == 4] == [c for c in old.creatable.resource_costs if c.type == 4]
    l = u.creatable.train_locations; assert len(l) == 1 and l[0].unit_id == PLACE[place] and l[0].button_id not in {p.button_id for x in a.civs[2].units if x for p in x.creatable.train_locations if p.unit_id == PLACE[place]}
    return a, b, n
def texts(d): return f'5900 "{d[1]}"\n6900 "Create {d[1]}"\n26900 "Create <b>{d[1]}</b> (<cost>)<br>\\n{d[4][0].upper() + d[4][1:]}.<br>\\n<hp> <attack> <armor> <piercearmor> <range>"\n15900 "Create {d[1]}"'
def full(d, lead):
    civ, title, base, place, *_ = d; when = 'It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.' if place == 'Castle' else f'It can be trained as soon as you have the building ({place}), in whatever age that is. If you want it later in the game, tell me from which age.'
    return f'{lead}\n\nI copy the {name(base)} and change:\n' + '\n'.join('- ' + x for x in changes(d)) + f'\n\n{when}\n\n```python\n{script(d).strip()}\n```\n\n{FILES.format(texts=texts(d))}\n**Before you trust it**\n1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.\n2. It looks and sounds like the {name(base)}. New pictures are work of their own; borrowing those of another unit is easy.\n3. Technologies that name the {name(base)} by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.\n4. Everyone in a multiplayer game needs both mods.\n\n{LIMIT}'
OPEN = ['I want to make a new unit for the {c}', 'How do I add a new unit for the {c}?', 'make me a new unique unit for {c}', 'Can you design a new unit for the {c}? Surprise me.', 'The {c} should get a second unique unit.']
CLOSED = ['I want a new unit for the {c}: {w}.', 'New unit for the {c} please, called "{n}": {w}.', 'How do I make a unit "{n}" that only the {c} can train? It should be {w}.', 'data mod, {c}, {w}, trained at the {p}']
LEAD = ['With pleasure. You leave the choice to me, so I propose the **{}**, {}. Name and numbers are easy to change.', 'Gladly. Here is the **{}**, {}. If you had something else in mind, say so.', 'A proposal: the **{}**, {}.']


def designs():
    out = []; rng = random.Random(5); seen = set()
    for n, d in enumerate(D):
        prove(d, script(d)); civ, title, _, place, sense, ask, _ = d
        if civ not in seen: out.append(([rng.choice(OPEN).format(c=civ), full(d, rng.choice(LEAD).format(title, sense))], 'a new unit'))
        if civ in seen or n % 2: out.append(([rng.choice(CLOSED).format(c=civ, n=title, w=ask, p=place), full(d, f'The **{title}**, {sense}. One does not build a unit from nothing: one copies the nearest relative and changes what is different.')], 'a new unit'))
        seen.add(civ)
    return out


LOOK = {282: 329, 329: 282, 75: 232, 448: 869, 38: 40, 24: 8, 41: 692, 291: 75, 279: 279, 692: 41, 93: 74, 40: 38, 46: 5, 11: 39, 876: 38, 869: 448, 4: 8, 1016: 725, 725: 1016, 5: 46, 39: 11}
PICTURES = '''LOOK = {look}                    # {lname}
other = civ.units[LOOK]
unit.icon_id = other.icon_id
unit.standing_graphic, unit.dying_graphic, unit.undead_graphic = other.standing_graphic, other.dying_graphic, other.undead_graphic
unit.damage_graphics = copy.deepcopy(other.damage_graphics)
unit.dead_fish.walking_graphic, unit.dead_fish.running_graphic = other.dead_fish.walking_graphic, other.dead_fish.running_graphic
unit.type_50.attack_graphic = other.type_50.attack_graphic
unit.dead_unit_id = other.dead_unit_id        # the body that remains'''
REACH = '''# every command that names the BASE gets a twin for the new unit
for effect in dat.effects:
    for command in list(effect.effect_commands):
        if command.type in (0, 4, 5, 10, 14, 15) and command.a == BASE and command.b == -1:
            twin = copy.deepcopy(command)
            twin.a = new_id
            effect.effect_commands.append(twin)'''
def put_in(code, block, before): assert code.count(before) == 1, before; return code.replace(before, block + before)
def indent(t): return '\n'.join('    ' + x if x else x for x in t.split('\n'))
def follow():
    out = []; rng = random.Random(8)
    for n, d in enumerate(D):
        civ, title, base, place, sense, ask, k = d; code = script(d); P = const(place); kind = ('elite', 'look', 'reach', 'later', 'everyone', 'map')[n % 6]
        if kind == 'look' and LOOK[base] == base: kind = 'reach'
        if kind == 'elite':
            main = 3 if was(base, 'att', 3) > was(base, 'att', 4) else 4; cur = k.get('att', {}).get(main, was(base, 'att', main)); hp = k.get('hp', was(base, 'hp')) + 15
            block = f'''# 3. The elite version, and the technology that leads to it
elite_id = new_id + 1
for civ in dat.civs:
    elite = copy.deepcopy(civ.units[new_id])
    civ.units.append(elite)
    if elite is None:
        continue
    elite.id = elite.copy_id = elite.base_id = elite_id
    elite.name, elite.enabled = 'Elite {title}', 0
    elite.hit_points = {hp}
    for attack in elite.type_50.attacks:
        if attack.class_ == {main}:
            attack.amount = elite.type_50.displayed_attack = {cur + 2}

dat.effects.append(Effect('Elite {title}', [
    EffectCommand(3, new_id, elite_id, -1, -1.0),      # all of them become the elite version
    EffectCommand(2, elite_id, 1, -1, 0.0),            # and that one may now be trained
]))
tech = copy.deepcopy(dat.techs[{S.OWN[civ]}])
tech.name, tech.effect_id = 'Elite {title}', len(dat.effects) - 1
tech.required_techs, tech.required_tech_count = (103, -1, -1, -1, -1, -1), 1       # Imperial Age
tech.resource_costs = (ResearchResourceCost(FOOD, 800, 1), ResearchResourceCost(GOLD, 600, 1), ResearchResourceCost(-1, -1, 0))
tech.research_locations = [ResearchLocation({P}, 50, free[1], 0)]
tech.language_dll_name, tech.language_dll_description = 7900, 8900
tech.language_dll_help, tech.language_dll_tech_tree = 107900, 157900
dat.techs.append(tech)

'''
            imp = 'from genieutils.effect import Effect, EffectCommand\nfrom genieutils.tech import ResearchLocation, ResearchResourceCost'; c2 = put_in(code, block, "dat.save('changed.dat')").replace('from genieutils.datfile import DatFile\n', 'from genieutils.datfile import DatFile\n' + imp + '\n', 1); a, b, i = prove(d, c2); t = len(b.techs) - 1
            try: S.research(b, 1, t); raise AssertionError
            except PermissionError: pass
            S.research(b, 2, t); e = b.civs[2].units[i]; assert e.name == 'Elite ' + title and e.hit_points == hp and next(x.amount for x in e.type_50.attacks if x.class_ == main) == cur + 2 and b.civs[2].units[i + 1].enabled == 1 and b.civs[1].units[i].name == title
            q = 'Splendid. And an elite version in the Imperial Age?'; a = f'Gladly: {hp} hit points and {cur + 2} attack, for 800 food and 600 gold. It needs a second copy and a technology that turns the one into the other. Put these lines at the top, under the first `from genieutils`:\n\n```python\n{imp}\n```\n\nand this directly above `dat.save`:\n\n```python\n{block.strip()}\n```\n\nThe name of the technology is a text of its own, for example `7900 "Elite {title}"`. And the elite unit still bears the name of the first: give `elite.language_dll_name` a free number too if it shall be called "Elite {title}".'
        elif kind == 'look':
            l = LOOK[base]; block = PICTURES.format(look=l, lname=name(l)); c2 = put_in(code, indent(block) + '\n', '    place = unit.creatable.train_locations[0]\n'); a, b, i = prove(d, c2, more=[l]); x, y = b.civs[2].units[i], b.civs[2].units[l]; assert x.standing_graphic == y.standing_graphic and x.icon_id == l and x.type_50.attack_graphic == y.type_50.attack_graphic and x.standing_graphic != b.civs[2].units[base].standing_graphic
            q = rng.choice([f'Can it look different from the {name(base)}?', f'I do not want it to look like the {name(base)}. Could it look like a {name(l)}?']); a = f'Yes, it can borrow the pictures of another unit. I take the {name(l)}, number {l}. Put this inside the loop, directly above `place = ...`:\n\n```python\n{indent(block)}\n```\n\nChoose a unit that moves and fights in the same manner. A foot soldier with the pictures of a rider would shoot from the wrong height, and keep the small body of a man. The voice remains that of the {name(base)}.'
        elif kind == 'reach':
            def prep(dat, base=base): dat.effects[67].effect_commands = [EffectCommand(4, base, -1, 0, 20.0), EffectCommand(4, 83, -1, 0, 5.0), EffectCommand(4, -1, 12, 0, 1.0)]
            c2 = put_in(code, REACH + '\n\n', "dat.save('changed.dat')"); a, b, i = prove(d, c2, prepare=prep); assert [(c.a, c.b) for c in b.effects[67].effect_commands] == [(base, -1), (83, -1), (-1, 12), (i, -1)]; h = b.civs[2].units[i].hit_points; S.research(b, 2, 67); assert b.civs[2].units[i].hit_points == h + 20 + (b.civs[2].units[i].class_ == 12)
            q = f'Does it get the upgrades of the {name(base)}?'; a = f'Only those meant for a whole class of units. Where an effect names unit {base}, it means exactly that one. This block gives every such command a twin for the {title}. Put it directly above `dat.save`:\n\n```python\n{REACH}\n```\n\n`list(...)` is necessary: one must not lengthen a list while walking through it. I leave out the commands that turn one unit into another (type 3). Otherwise an upgrade of the {name(base)} would also swallow your {title}.'
        elif kind == 'later':
            block = f'''# 3. Only from the Imperial Age, for a fee
dat.effects.append(Effect('{title}', [EffectCommand(2, new_id, 1, -1, 0.0)]))      # 2 with a 1: may be trained
tech = copy.deepcopy(dat.techs[{S.OWN[civ]}])
tech.name, tech.effect_id = '{title}', len(dat.effects) - 1
tech.required_techs, tech.required_tech_count = (103, -1, -1, -1, -1, -1), 1
tech.resource_costs = (ResearchResourceCost(FOOD, 300, 1), ResearchResourceCost(GOLD, 200, 1), ResearchResourceCost(-1, -1, 0))
tech.research_locations = [ResearchLocation({P}, 30, free[1], 0)]
tech.language_dll_name, tech.language_dll_description = 7900, 8900
tech.language_dll_help, tech.language_dll_tech_tree = 107900, 157900
dat.techs.append(tech)

'''
            imp = 'from genieutils.effect import Effect, EffectCommand\nfrom genieutils.tech import ResearchLocation, ResearchResourceCost'; c2 = put_in(code, block, "dat.save('changed.dat')").replace('from genieutils.datfile import DatFile\n', 'from genieutils.datfile import DatFile\n' + imp + '\n', 1).replace('unit.enabled = 1 if number == owner else 0', 'unit.enabled = 0'); a, b, i = prove(d, c2, enabled=False); t = len(b.techs) - 1
            try: S.research(b, 2, t, (101, 102)); raise AssertionError
            except PermissionError: pass
            S.research(b, 2, t); assert b.civs[2].units[i].enabled == 1 and b.civs[1].units[i].enabled == 0
            q = 'It should only come in the Imperial Age.'; a = f'Then nobody has it at first, and a technology unlocks it. Three changes.\n\nAt the top, under the first `from genieutils`:\n\n```python\n{imp}\n```\n\nIn the loop, instead of the line with `unit.enabled`:\n\n```python\n    unit.enabled = 0\n```\n\nAnd directly above `dat.save`:\n\n```python\n{block.strip()}\n```\n\nI have set a fee of 300 food and 200 gold for the permission. The technology stands in the same building, one button further, and needs texts of its own from number 7900 on.'
        elif kind == 'everyone':
            c2 = code.replace('unit.enabled = 1 if number == owner else 0', 'unit.enabled = 1').replace('for t in dat.techs if t.civ in (-1, owner) for p', 'for t in dat.techs for p').replace('for u in dat.civs[owner].units if u', 'for c in dat.civs for u in c.units if u'); prove(d, c2, everyone=True); new = [l for l in c2.split('\n') if l.startswith('taken')]; assert len(new) == 2 and new[0] not in code and new[1] not in code
            q = 'On second thought, let every civilization have it.'; a = f'In the loop, one line:\n\n```python\n    unit.enabled = 1\n```\n\nAnd the button must now be free for **all**, so the search looks at every civilization:\n\n```python\n' + '\n'.join(new) + '\n```\n\nIf `free` is empty after that, this building is full for somebody. Then choose another one.'
        else:
            c = const(title); q = 'Can I also put it on my random map, a few for each player at the start?'; a = f'Yes. The script prints its number at the end, `{title} is unit ...`. Write that number into the map in place of 9999:\n\n```\n#const {c} 9999\n```\n\nThis line goes to the top. And this goes into `<OBJECTS_GENERATION>`, behind the Town Centers:\n\n```\ncreate_object {c} {{\n  number_of_objects 3\n  set_place_for_every_player\n  min_distance_to_players 6\n  max_distance_to_players 10\n}}\n```\n\nThese are lines for your own map, not a whole one. Two warnings. Without the data mod the number is empty or belongs to something else, so say in the name of the map that it needs the mod. And after an update of the game the script may print another number, for the makers add units too. Then the map must change with it.'
        out.append(([f'I want a new unit for the {civ}, "{title}": {ask}.', full(d, f'The **{title}**, {sense}.'), q, a], 'two wishes'))
    return out


HEAD = "from genieutils.datfile import DatFile\n\ndat = DatFile.parse('empires2_x2_p1.dat')\n"
def tricks():
    """What the published mods do, told with our own small scripts"""
    out = []; credit = 'The published mod "{}" by HSZemi does it in this way.'
    for x, y in [(77, 38), (93, 329), (24, 39), (291, 38), (5, 771), (7, 39)]:
        code = HEAD + f"FOOT, HORSE = {x}, {y}              # {name(x)}, {name(y)}\n\nfor civ in dat.civs:\n    for unit_id, becomes in ((FOOT, HORSE), (HORSE, FOOT)):\n        unit = civ.units[unit_id]\n        if unit is not None:\n            unit.trait |= 8              # may change its form\n            unit.nothing = becomes       # into this one\n\ndat.save('changed.dat')\n"; a, b = run(code, ('Franks', 'Saracens'), (x, y)); assert b.civs[1].units[x].nothing == y and b.civs[2].units[y].nothing == x and b.civs[1].units[x].trait & 8 and b.civs[1].units[83] == a.civs[1].units[83]
        out.append(([f'I want the {name(x)} to be able to mount and become a {name(y)}, and back again.', f'The game can already do that; the Ratha of the Bengalis changes its form. Two fields are enough:\n\n```python\n{code.strip()}\n```\n\n`trait` holds eight small switches in one number, and 8 is the one for changing. `|=` turns it on without touching the others. `nothing` is an unlucky name for the number of the other form.\n\nThink of the price: whoever trains the cheaper one gets the dearer one for nothing. {credit.format("Pocket Horse Mod")} {LIMIT}'], 'from published mods'))
    for x, y in [(38, 75), (283, 74), (40, 93), (282, 4), (1258, 74), (239, 74)]:
        code = HEAD + f"RIDER, MAN = {x}, {y}              # {name(x)}, {name(y)}\n\nfor civ in dat.civs:\n    if civ.units[RIDER] is not None:\n        civ.units[RIDER].dead_unit_id = MAN\n\ndat.save('changed.dat')\n"; a, b = run(code, ('Franks', 'Saracens'), (x, y)); assert b.civs[1].units[x].dead_unit_id == y and b.civs[1].units[y] == a.civs[1].units[y]
        out.append(([f'When a {name(x)} dies, {"an" if name(y)[0] in "AEIOU" else "a"} {name(y)} should climb out and fight on. Data mod.', f'`dead_unit_id` is the unit that appears when one dies, normally a dead body. It may just as well be a living one:\n\n```python\n{code.strip()}\n```\n\nOnly the {name(x)} himself does this. His upgrades are units of their own; repeat the lines for their numbers. {credit.format("Matryoshka Mod")} {LIMIT}'], 'from published mods'))
    for x in (38, 93, 125, 280, 279):
        code = HEAD + f"UNIT = {x}                         # {name(x)}\n\nfor civ in dat.civs:\n    if civ.units[UNIT] is not None:\n        civ.units[UNIT].enabled = 0\nfor effect in dat.effects:\n    for command in effect.effect_commands:\n        if command.type in (2, 12) and command.a == UNIT:\n            command.b = 0                # no technology may switch it on again\n\ndat.save('changed.dat')\n"
        def prep(dat, x=x): dat.effects[67].effect_commands = [EffectCommand(2, x, 1, -1, 0.0), EffectCommand(2, 4, 1, -1, 0.0)]
        a, b = run(code, ('Franks', 'Saracens'), (x, 4), prep); S.research(b, 1, 67); assert b.civs[1].units[x].enabled == 0 and b.civs[1].units[4].enabled == 1
        out.append(([f'How do I take the {name(x)} out of the game with a data mod?', f'Switch it off twice: for the beginning, and wherever a technology would switch it on.\n\n```python\n{code.strip()}\n```\n\nThe first loop alone is not enough. Many units begin with `enabled = 0` and come with an age or a building, by a command of type 2. Do not delete the unit from the list, for then all numbers behind it would be wrong.\n\n{"" if x == 125 else "Upgrades of the " + name(x) + " are units of their own. If the game gives them in another way, they must be treated likewise. "}{LIMIT}'], 'from published mods'))
    code = HEAD + "TRANSPORT = 545\n\nfor civ in dat.civs:\n    ship = civ.units[TRANSPORT]\n    if ship is not None:\n        ship.fly_mode = 1\n        ship.terrain_restriction = 0        # may go anywhere\n        ship.collision_size_x = ship.collision_size_y = ship.collision_size_z = 0\n\ndat.save('changed.dat')\n"; a, b = run(code, ('Franks', 'Saracens'), (545,)); assert b.civs[1].units[545].fly_mode == 1 and name(545) == 'Transport Ship'
    out.append((['Can Transport Ships fly over land?', f'In the mod "Flying Dutchman" by HSZemi they do:\n\n```python\n{code.strip()}\n```\n\n`terrain_restriction` chooses a table that says where a unit may go, and table 0 allows everything. The size of zero is probably there so that it does not get stuck on trees and houses. {LIMIT}'], 'from published mods'))
    code = HEAD + "HOUSE = 70\nHEADROOM, WHILE_IT_STANDS = 4, 2\n\nfor civ in dat.civs:\n    house = civ.units[HOUSE]\n    if house is not None:\n        for store in house.resource_storages:\n            if store.type == HEADROOM and store.flag == WHILE_IT_STANDS:\n                store.amount = 10\n\ndat.save('changed.dat')\n"
    def prep(dat):
        for c in dat.civs: c.units[70].resource_storages[0].type, c.units[70].resource_storages[0].amount, c.units[70].resource_storages[0].flag = 4, 5.0, 2
    a, b = run(code, ('Franks', 'Saracens'), (70,), prep); assert b.civs[1].units[70].resource_storages[0].amount == 10 and b.civs[1].units[70].resource_storages[1:] == a.civs[1].units[70].resource_storages[1:]
    out.append((['Houses should give 10 population instead of 5.', f'What a building gives while it stands is in `resource_storages`. Type 4 is the room for population, and the flag 2 means "given, and taken away again when it is lost".\n\n```python\n{code.strip()}\n```\n\nI know the two numbers from the mod "Rewarding Snipes" by HSZemi, where a cart gives 50 in this way. If nothing changes in your game, print `house.resource_storages` and look what stands there. {LIMIT}'], 'from published mods'))
    return out


FIELD = [('hit points', 'unit.hit_points', 'A whole number. The editor\'s note says that -1 makes a unit that dies at once.'), ('speed', 'unit.speed', 'In tiles per second. The Knight has 1.35, the Militia 0.9.'), ('range', 'unit.type_50.max_range', 'In tiles. Set `unit.type_50.displayed_range` to the same number, for that is the one the player reads.'), ('time between two attacks', 'unit.type_50.reload_time', 'In seconds, so **smaller is faster**. `displayed_reload_time` is the number for the eyes.'), ('training time', 'unit.creatable.train_locations[0].train_time', 'It belongs to the building, because one unit may be trained in several places, each with its own time and button.'), ('price', 'unit.creatable.resource_costs', 'Three entries of `type`, `amount` and `flag`. 0 is food, 1 wood, 2 stone, 3 gold. Change the amounts and leave other entries alone; they may be population.'), ('attack', 'unit.type_50.attacks', 'A list, one entry for each class: 4 melee, 3 pierce, and the bonuses, such as 8 against cavalry. The number on the screen is another field, `displayed_attack`.'), ('armour', 'unit.type_50.armours', 'A list by class, as with the attacks. For the screen there are `unit.type_50.displayed_melee_armour` and `unit.creatable.displayed_pierce_armour`, in two different places.'), ('line of sight', 'unit.line_of_sight', 'In tiles. The editor\'s note gives 20 as the highest that has an effect.'), ('training building', 'unit.creatable.train_locations[0].unit_id', 'The number of the building, 82 for the Castle. `button_id` beside it is the place of the button, 1 to 15 on the first page.'), ('area of damage', 'unit.type_50.blast_width', 'The radius in tiles. `blast_attack_level` beside it says whom it hits: 3 only the target, 2 also units near it, 1 trees as well, 0 everything.'), ('icon', 'unit.icon_id', 'The small picture on the button. The figure on the map has fields of its own, such as `standing_graphic`.'), ('name on the screen', 'unit.language_dll_name', 'This is not a name but the **number** of a text. `unit.name` is only for us modders.'), ('dead body', 'unit.dead_unit_id', 'The number of another unit that appears when this one dies.'), ('garrison space', 'unit.garrison_capacity', 'How many may go inside. Whether they are allowed at all is another question, answered by the tasks of the unit.'), ('accuracy', 'unit.type_50.accuracy_percent', 'In percent, 0 to 100, for those who shoot.'), ('smallest range', 'unit.type_50.min_range', 'In tiles. Whoever stands nearer cannot be hit; that is why siege engines fear riders.'), ('missiles in one shot', 'unit.creatable.total_projectiles', 'With `max_total_projectiles` as the limit when men are garrisoned inside.'), ('availability at the start', 'unit.enabled', '1 means it is there from the beginning, 0 that a technology must allow it. The building must stand in both cases.'), ('place in the scenario editor', 'unit.hide_in_editor', '0 shows it, 1 hides it. In DE 2 shows it in the list of the others.')]
def fields():
    dat = S.stand_in(ids=(38, 83)); out = []; rng = random.Random(4)
    for w, path, a in FIELD:
        eval(path, {'unit': dat.civs[1].units[38]}); out.append(([rng.choice([f'Where in the data file is the {w} of a unit? I use genieutils-py.', f'genieutils: which field holds the {w} of a unit?', f'unit {w} in the dat with Python?']), f'`{path}`\n\n{a}\n\nEvery civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.'], 'fields of a unit'))
    return out


good = script(D[0])
def faults():
    out = []
    def add(q, old, new, shown_bad, a, shown_good, test):
        assert good.count(old) == 1, old; bad = good.replace(old, new)
        for code, ok in ((bad, False), (good, True)):
            try: r = bool(test(*run(code, ('Franks', 'Saracens'), (282,))))
            except Exception: r = False
            assert r == ok, (q, r)
        out.append(([f'{q}\n\n```python\n{shown_bad}\n```', f'{a}\n\n```python\n{shown_good}\n```'], 'a fault'))
    n = lambda a: len(a.civs[0].units)
    add('My new unit has changed the Mameluke too. Both have 95 HP now!', 'copy.deepcopy(civ.units[BASE])', 'civ.units[BASE]', 'unit = civ.units[BASE]\nciv.units.append(unit)\nunit.hit_points = 95', 'You have put the **same** unit into the list a second time, not a copy. Whatever you do to one happens to the other.', 'import copy\n\nunit = copy.deepcopy(civ.units[BASE])\nciv.units.append(unit)\nunit.hit_points = 95', lambda a, b: b.civs[2].units[282].hit_points == 80)
    add('The Franks can train my Saracen unit as well.', 'unit.enabled = 1 if number == owner else 0', 'unit.enabled = 1', 'for civ in dat.civs:\n    ...\n    unit.enabled = 1', 'You switch it on for everybody. All must **have** the copy, or the numbers no longer agree, but only one may train it:', 'owner = dat.techs[28].civ            # the Saracens\nfor number, civ in enumerate(dat.civs):\n    ...\n    unit.enabled = 1 if number == owner else 0', lambda a, b: not b.civs[1].units[n(a)].enabled)
    add('I press the button of my new unit and out comes a plain Mameluke. Or is it the other way round? One of the two buttons is missing.', 'place.button_id, place.train_time = CASTLE, free[0], 26', 'place.button_id, place.train_time = CASTLE, 1, 26', 'place.unit_id, place.button_id = CASTLE, 1', 'Button 1 of the Castle already belongs to the unique unit, and two things on one button hide each other. Look for a free one first:', 'taken = {p.button_id for u in dat.civs[owner].units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}\ntaken |= {p.button_id for t in dat.techs if t.civ in (-1, owner) for p in t.research_locations if p.location_id == CASTLE}\nfree = [b for b in range(1, 16) if b not in taken]\nplace.unit_id, place.button_id = CASTLE, free[0]', lambda a, b: b.civs[2].units[n(a)].creatable.train_locations[0].button_id not in {p.button_id for u in a.civs[2].units if u for p in u.creatable.train_locations})
    add('The new unit should only exist for the Saracens, so I only added it to them.', '    civ.units.append(unit)\n', '    if number == owner:\n        civ.units.append(unit)\n', "saracens = dat.civs[owner]\nsaracens.units.append(unit)", 'Add it to **every** civilization, and let only the Saracens train it. A unit\'s number is its place in the list, and the lists of all civilizations must be equally long. Every published mod that adds a unit gives it to all.', 'for number, civ in enumerate(dat.civs):\n    unit = copy.deepcopy(civ.units[BASE])\n    civ.units.append(unit)\n    if unit is None:\n        continue\n    unit.enabled = 1 if number == owner else 0', lambda a, b: len({len(c.units) for c in b.civs}) == 1)
    add('I gave my unit number 3000, because that was surely free.', 'new_id = len(dat.civs[0].units)', 'new_id = 3000', 'new_id = 3000\nunit.id = new_id\nciv.units.append(unit)', 'You cannot choose the number. It **is** the place in the list, and `append` puts the unit at the end. Ask how long the list is before you add:', 'new_id = len(dat.civs[0].units)\nunit.id = unit.copy_id = unit.base_id = new_id\nciv.units.append(unit)', lambda a, b: b.civs[2].units[n(a)].id == n(a))
    add('My unit has +12 against cavalry twice, once from the old one and once from mine.', "put(unit.type_50.attacks, 8, 12)", "unit.type_50.attacks.append(AttackOrArmor(8, 12))", 'unit.type_50.attacks.append(AttackOrArmor(8, 12))', 'The Mameluke already has an attack of class 8, and your copy has inherited it. Change the line that is there:', 'for attack in unit.type_50.attacks:\n    if attack.class_ == 8:\n        attack.amount = 12', lambda a, b: [x.class_ for x in b.civs[2].units[n(a)].type_50.attacks].count(8) == 1)
    out.append((['`AttributeError: \'NoneType\' object has no attribute \'hit_points\'` when I change units in all civs\n\n```python\nfor civ in dat.civs:\n    civ.units[38].hit_points += 20\n```', 'Not every civilization has an entry for every unit. Where there is none, the list holds `None`. Step over it:\n\n```python\nfor civ in dat.civs:\n    unit = civ.units[38]\n    if unit is None:\n        continue\n    unit.hit_points += 20\n```'], 'a fault'))
    out.append((['The attack of my unit is 14 in the fight but the game shows 8.', 'The fight and the screen read two different fields. You have changed only the first:\n\n```python\nfor attack in unit.type_50.attacks:\n    if attack.class_ == 4:\n        attack.amount = 14                  # this strikes\nunit.type_50.displayed_attack = 14          # this is shown\n```\n\nThe same is true of range, armour and the time between two attacks.'], 'a fault'))
    return out


HAND = [
 ('Can I make a new unit without a data mod?', 'A wholly new one, no: its number has to be in the data file. But you can give an existing unit, which nobody meets in an ordinary game, a second life. Choose a hero, for example.\n\nIn a scenario, triggers can change its name, its numbers, its price and the building that trains it. In a random map, `effect_amount` can do much of the same: `ENABLE_OBJECT` makes a unit available, and `SET_ATTRIBUTE` with `ATTR_TRAIN_LOCATION` and `ATTR_TRAIN_BUTTON` gives it a building and a button. XS has the same under names such as `cTrainLocation`.\n\nFor most wishes this is enough, and your friends need not install anything. Mind that a hero may heal himself or refuse conversion. I have not tried it in the game.'),
 ('Why does every civilization have to get the new unit if only one can train it?', 'Because a unit has no name that the game knows, only a place in a list. Each civilization has its own list, and place 282 must mean the Mameluke in all of them. If one list grows by one and the others do not, they no longer agree. All published mods that add a unit therefore add it everywhere.\n\nSo: all have it, one may train it.'),
 ('What is the best unit to copy for my new unit?', 'The one that **moves and fights** most like yours, not the one with the nearest numbers. Numbers are changed in a minute. How a unit walks, shoots, gathers or builds is hard to change.\n\n- an archer on a horse: the Cavalry Archer, 39\n- a foot soldier: the Man-at-Arms, 75, or a unique one\n- a rider: the Knight, 38\n- an engine that throws: the Mangonel, 280\n- someone who heals: the Monk, 125'),
 ('Can I use my own 3D model for a new unit?', 'Not directly. The game draws units from finished pictures, one for every direction and every step, and not from a model. You would have to render your model from all sides, turn the pictures into the format of the game, and give them to the unit in the data file. That is a long work, and another craft than mine.\n\nBegin with the pictures of an existing unit. If the unit is fun to play, the picture can follow.'),
 ('How strong may a new unit be?', 'Strong in **one** thing, and weak in another that the enemy can use. The Mameluke beats riders and falls to archers. That is why one may like him and still beat him.\n\nI take the nearest relative, change two or three numbers, and let the price rise with them. A rule of thumb: whoever is better in everything must cost more in everything. Then play against the computer, and afterwards against someone who wants to win.'),
 ('My new unit does not appear in the technology tree.', 'The tree is drawn from another file, `civTechTrees.json`, which lies beside the data file. The unit works without standing in it. How to add it there I cannot tell you reliably, so I would rather not guess. Mention the unit in the description of your mod.'),
 ('Will the AI use my new unit?', 'Do not count on it. A computer player trains what its script names, and no script knows your unit. If you write your own AI, you can name it there by its number. For a first test play the civilization yourself.'),
 ('What is the difference between unit.name and the name I see in the game?', '`unit.name` is a note for modders. The player sees the text with the number in `unit.language_dll_name`. Usually the texts of a unit belong together:\n\n| In the data file | In the text file | For |\n|---|---|---|\n| N | N | name |\n| N + 1000 | N + 1000 | "Create ..." |\n| N + 100000 | N + 21000 | the long description |\n| N + 150000 | N + 10000 | hotkey text |\n\nFor the game\'s own units N lies mostly between 5000 and 5999.'),
 ('Should I add the new unit to unit_headers as well?', 'For Definitive Edition I would leave that list alone. The published mods by HSZemi that add units only lengthen the unit lists of the civilizations, and Advanced Genie Editor lengthens the headers only for older versions of the game. In DE each unit carries its tasks itself, in `unit.bird.tasks`.'),
 ('I want to make a new unit', 'Gladly. Tell me two things: **for which civilization**, and **which unit it should resemble most**.\n\nThe rest I can propose: name, strength, price and building. And we need a copy of your `empires2_x2_p1.dat` on a computer, for a new unit cannot be made in a map script alone.'),
 ('After the game update my new unit has another number. Why?', 'The makers have added units of their own, so the list was longer when your script ran, and yours stands further back. That is right and necessary.\n\nBut everything of yours that names the old number must follow: maps with a `#const`, AIs, scenarios, other scripts. So let the script print the number at the end, and read it after each update.'),
]


def rows():
    R = designs() + follow() + tricks() + fields() + faults() + [(list(h), 'by hand') for h in HAND]; seen = set()
    return [(t, k) for t, k in R if not (len(t) == 2 and t[0] in seen or seen.add(t[0]))]
if __name__ == '__main__':
    R = rows(); random.Random(2).shuffle(R)
    (ROOT / 'next_class/units_v1.jsonl').write_text(''.join(json.dumps({'contents': [{'role': 'model' if i % 2 else 'user', 'parts': [{'text': x}]} for i, x in enumerate(t)]}, ensure_ascii=False) + '\n' for t, _ in R), encoding='utf-8')
    with (ROOT / 'next_class/units_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'kind', 'source']); w.writerows([i, k, 'our own; auto-mods (MIT), genieutils-py, Advanced Genie Editor, aoe2techtree, halfon, ugc.aoe2.rocks'] for i, (_, k) in enumerate(R, 1))
    print(len(R), 'lessons; longest', max(sum(map(len, t)) for t, _ in R), dict(collections.Counter(k for _, k in R)))
