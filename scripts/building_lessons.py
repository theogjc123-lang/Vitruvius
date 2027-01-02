"""New buildings and arrows as a data mod. Writes next_class/buildings_v1.jsonl and its _sources.csv.
Run with the Python that has genieutils-py: python3 scripts/building_lessons.py
Each script is run on scripts/dat_stage.py; then we look what the new building is, who may build it and from which age, what it trains, and that nothing old has changed.
Sources: Advanced Genie Editor (pages of buttons, garrison, projectiles), openage (buildings are placed by unit 118; a building can set off a technology), genieutils-py (a unit has a list of places where it is trained), ugc.aoe2.rocks (attributes 16, 19, 42-44, 65, 102, 107, 158, 159), halfon (names of projectiles), aoe2techtree (numbers of buildings). All words and code our own."""
import collections, contextlib, copy, csv, io, json, os, random, tempfile
from pathlib import Path
from unittest import mock
from genieutils.datfile import DatFile
import dat_stage as S
from tech_lessons import AGE, LINE, name
ROOT = Path(__file__).resolve().parent.parent
TREE = json.loads((ROOT / 'knowledge/game/data.json').read_text(encoding='utf-8'))['data']
BLD = {int(k): v for k, v in TREE['buildings'].items()}
for i, x in BLD.items(): S.REAL.setdefault(i, {'Speed': 0, **x})
LIMIT = 'I have run this on a small stand-in for the data file, not on yours, and not in the game.'
BASE = {84: 'Market', 101: 'Stable', 12: 'Barracks', 87: 'Archery Range', 82: 'Castle', 79: 'Watch Tower', 104: 'Monastery', 49: 'Siege Workshop', 103: 'Blacksmith', 598: 'Outpost', 70: 'House'}
G = ('food', 'wood', 'stone', 'gold')
L = lambda *w: [LINE[x] for x in w]
# civilization, name, building we copy, age, price, hit points, room inside, seconds to build, what it trains (lines), what it is, how one asks for it
D = [
 ('Saracens', 'Camel Market', 84, 'Castle Age', dict(wood=200, gold=50), 1800, 0, 60, L('camel'), 'a market where one buys the riders along with the animals', 'a market that also trains camels'),
 ('Franks', 'Tournament Ground', 101, 'Castle Age', dict(wood=150, gold=75), 1500, 5, 45, L('knight'), 'a second school for knights, small and quickly built', 'a cheap second stable just for knights'),
 ('Romans', 'Castra', 12, 'Feudal Age', dict(wood=150, stone=50), 2000, 15, 60, L('militia', 'spearman'), 'the camp of a legion, with room for fifteen men', 'a fortified barracks where troops can garrison'),
 ('Mongols', 'Horse Camp', 101, 'Feudal Age', dict(wood=100), 700, 0, 20, L('scout'), 'a light camp that stands in twenty seconds', 'a cheap, weak stable that is built very fast'),
 ('Britons', 'Archery Butts', 87, 'Feudal Age', dict(wood=110), 900, 0, 30, L('archer'), 'an open field for practice, cheap and frail', 'a cheaper archery range'),
 ('Goths', 'Mead Hall', 12, 'Castle Age', dict(wood=200), 1600, 20, 50, L('huskarl'), 'a hall where Huskarls are trained without a Castle', 'a hall that trains huskarls so i dont need castles'),
 ('Teutons', 'Commandery', 104, 'Castle Age', dict(wood=175, stone=75), 2400, 10, 60, L('teutonic', 'monk') if 'teutonic' in LINE else L('monk', 'knight'), 'a monastery of fighting brothers', 'a monastery that also trains knights'),
 ('Byzantines', 'Hippodrome', 101, 'Imperial Age', dict(wood=250, gold=150), 3000, 10, 90, L('cataphract'), 'a race course where Cataphracts are trained', 'a late building that trains cataphracts'),
 ('Persians', 'Elephant Yard', 101, 'Imperial Age', dict(wood=300, stone=100), 2800, 0, 80, L('elephant'), 'a strong yard for War Elephants', 'a yard for war elephants outside the castle'),
 ('Vikings', 'Longhouse', 70, 'Dark Age', dict(wood=60), 900, 10, 35, [], 'a house with strong walls and room for ten', 'a bigger, sturdier house people can hide in'),
 ('Chinese', 'Ballista Yard', 49, 'Castle Age', dict(wood=150, gold=50), 1400, 0, 45, L('scorpion'), 'a workshop for scorpions alone', 'a workshop that makes only scorpions'),
 ('Malians', 'Caravan Post', 84, 'Castle Age', dict(wood=120), 1200, 5, 40, L('cart'), 'a small market for the long road', 'a small cheap market that makes trade carts'),
 ('Celts', 'Broch', 79, 'Feudal Age', dict(wood=50, stone=90), 1100, 10, 60, [], 'a round stone tower with room for ten', 'a cheaper tower with more room inside'),
 ('Japanese', 'Dojo', 12, 'Castle Age', dict(wood=175, gold=50), 1500, 5, 50, L('samurai') if 'samurai' in LINE else L('militia'), 'a school of the sword', 'a dojo that trains samurai' if 'samurai' in LINE else 'a dojo for swordsmen'),
 ('Ethiopians', 'Hill Fort', 82, 'Castle Age', dict(stone=450), 3200, 15, 130, [], 'a smaller castle for two thirds of the stone', 'a smaller, cheaper castle'),
]
C = lambda g: ', '.join(f'{k.upper()}: {v}' for k, v in g.items())
def goods(g): return ', '.join(f'{v} {k}' for k, v in g.items())
TRAIN = '''# {n}. What it trains. The old place stays, the new one is added
TRAINS = [{trains}]
button = 0
for line in TRAINS:
    button += 1
    for number in line:
        places = civ.units[number].creatable.train_locations
        extra = copy.deepcopy(places[0])
        extra.unit_id, extra.button_id = new_id, button
        places.append(extra)
'''
def script(d):
    civ, title, base, age, cost, hp, room, secs, trains, *_ = d; own = S.OWN[civ]; ot = S.TECHS[own]; n = 3; late = age != 'Dark Age'; shelter = f'    unit.garrison_capacity = {room}\n    unit.building.garrison_type = 1 + 2 + 4 + 8      # who may go in: villagers, infantry, riders, monks\n' if room else ''
    s = f'''import copy, json, re
from pathlib import Path
from genieutils.datfile import DatFile
{"from genieutils.effect import Effect, EffectCommand" + chr(10) if late else ""}from genieutils.unit import ResourceCost

dat = DatFile.parse('empires2_x2_p1.dat')
game_texts = Path('key-value-strings-utf8.txt').read_text(encoding='utf-8-sig')
BASE = {base}                    # {BASE[base]}, the building we copy
BUILDERS = (118, 212)          # the villagers while they build, man and woman
FOOD, WOOD, STONE, GOLD = range(4)
COST = {{{C(cost)}}}
owner = dat.techs[{own}].civ{" " * max(1, 11 - len(str(own)))}# {ot['localised_name'] or ot['internal_name']} belongs to the {civ}, so this is their number
civ = dat.civs[owner]
new_id = len(civ.units)

# 1. Free numbers for the texts, and a free button on the same page of the villager as the {BASE[base]}
used = {{int(n) for n in re.findall(r'^(\\d+) ', game_texts, re.M)}}
text = next(n for n in range(5900, 5990) if not {{n, n + 1000, n + 10000, n + 21000}} & used)
taken = {{p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id in BUILDERS}}
page = range(21, 36) if civ.units[BASE].creatable.train_locations[0].button_id > 20 else range(1, 16)
free = [b for b in page if b not in taken]
print('free buttons:', free)

# 2. The building. All must have it, only one people may build it
for number, people in enumerate(dat.civs):
    unit = copy.deepcopy(people.units[BASE])
    people.units.append(unit)
    if unit is None:
        continue
    unit.id = unit.copy_id = unit.base_id = new_id
    unit.name = {title!r}
    unit.enabled = {"0" if late else "int(number == owner)"}{"                       # it comes with its age, see below" if late else ""}
    unit.hit_points = {hp}
{shelter}    unit.building.tech_id = -1             # so that it does not count as a {BASE[base]} for anything that requires one
    unit.creatable.resource_costs = tuple([ResourceCost(good, n, 1) for good, n in COST.items()] + [ResourceCost(-1, 0, 0)] * (3 - len(COST)))
    place = unit.creatable.train_locations[0]
    place.button_id, place.train_time = free[0], {secs}      # for a building this is the time to build it
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = text, text + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = text + 100000, text + 150000
'''
    if late:
        s += f'''
# {n}. An unseen technology that allows it in the {age}, made like the game's own hidden bonuses
pattern = next(t for t in dat.techs if t.civ > 0 and t.name.startswith('C-Bonus') and not t.full_tech_mode and all(p.location_id <= 0 for p in t.research_locations))
dat.effects.append(Effect({title + ' (make avail)'!r}, [EffectCommand(2, new_id, 1, -1, 0.0)]))
tech = copy.deepcopy(pattern)
tech.name, tech.civ, tech.effect_id = {title + ' (make avail)'!r}, owner, len(dat.effects) - 1
tech.required_techs, tech.required_tech_count = ({AGE[age]}, -1, -1, -1, -1, -1), 1       # {age}
dat.techs.append(tech)
'''; n += 1
    if trains:
        w = ', '.join('(' + ', '.join(map(str, l)) + (',)' if len(l) == 1 else ')') for l in trains); s += '\n' + TRAIN.format(n=n, trains=w).replace(f'[{w}]', f'[{w}]' + '        # ' + '; '.join(', '.join(name(i) for i in l) for l in trains)); n += 1
    s += f'''
# {n}. Two mod folders
def folder(title):
    place = Path(title)
    place.mkdir(exist_ok=True)
    (place / 'info.json').write_text(json.dumps({{'Author': 'You', 'CacheStatus': 0, 'Description': {title!r} + ' for the {civ}', 'Title': title}}, indent=4), encoding='utf-8')
    return place
data = folder({title + ' - data'!r}) / 'resources/_common/dat'
data.mkdir(parents=True, exist_ok=True)
dat.save(str(data / 'empires2_x2_p1.dat'))
words = folder({title + ' - texts'!r}) / 'resources/en/strings/key-value'
words.mkdir(parents=True, exist_ok=True)
(words / 'key-value-modded-strings-utf8.txt').write_text(f\'\'\'{{text}} "{title}"
{{text + 1000}} "Build {title}"
{{text + 10000}} "Build {title}"
{{text + 21000}} "Build <b>{title}</b> (<cost>)<br>\\\\n{d[9][0].upper() + d[9][1:]}.<br>\\\\n<hp> <attack> <armor> <piercearmor> <range> <garrison>"
\'\'\', encoding='utf-8')
print('{title} is unit', new_id)
'''
    return s
def stage(d, extra=()):
    civ, _, base, *_ = d; dat = S.stand_in(('Franks' if civ != 'Franks' else 'Saracens', civ), sorted({base, 83, 109, 118, 212, 4, *extra} | {i for l in d[8] for i in l})); S.with_bonuses(dat)
    for c in dat.civs:
        for i in BASE:
            u = c.units[i]
            if u: p = u.creatable.train_locations[0]; p.unit_id, p.button_id, p.train_time = 118, 22 if i in (12, 79, 82, 87, 101) else 2, 50; u.garrison_capacity = int(BLD[i]['GarrisonCapacity']); u.building.garrison_type = 0; u.building.tech_id = 122
    return dat
def run(code, dat):
    before = copy.deepcopy(dat); said = io.StringIO(); saved = []; here = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            Path('key-value-strings-utf8.txt').write_text('5900 "x"\n26901 "x"\n', encoding='utf-8')
            with mock.patch.object(DatFile, 'parse', lambda p: dat), mock.patch.object(DatFile, 'save', lambda self, p: saved.append(str(p))), contextlib.redirect_stdout(said): exec(compile(code, 'lesson', 'exec'), {})
            made = {str(p): p.read_text(encoding='utf-8') for p in Path('.').rglob('*') if p.is_file() and len(p.parts) > 1}
        finally: os.chdir(here)
    assert len(saved) == 1; S.survives(dat); return before, dat, made
def open_to(dat, n, ages): x = copy.deepcopy(dat); S.play(x, ages); return [c.units[n].enabled for c in x.civs]
def prove(d, code):
    civ, title, base, age, cost, hp, room, secs, trains, *_ = d; a, b, made = run(code, stage(d)); n = len(a.civs[0].units); u = b.civs[2].units[n]; old = a.civs[2].units[base]
    assert all(len(c.units) == n + 1 for c in b.civs) and (u.id, u.name, u.hit_points, u.garrison_capacity, u.building.garrison_type, u.building.tech_id, u.type) == (n, title, hp, room or old.garrison_capacity, 15 if room else 0, -1, 80) and u.creatable.train_locations[0].train_time == secs and u.creatable.train_locations[0].unit_id == 118
    assert {G[c.type]: c.amount for c in u.creatable.resource_costs if c.type >= 0} == cost and all(c.flag == 1 for c in u.creatable.resource_costs if c.type >= 0) and u.language_dll_name == 5902 and '5902 "' in ''.join(made.values()) and '{' not in made[f'{title} - texts/resources/en/strings/key-value/key-value-modded-strings-utf8.txt'] and len(made) == 3
    bt = u.creatable.train_locations[0].button_id; same = old.creatable.train_locations[0].button_id; assert (bt > 20) == (same > 20) and bt != same
    order = ['Dark Age', 'Feudal Age', 'Castle Age', 'Imperial Age']; ages = [101, 102, 103]
    for k in range(4): assert open_to(b, n, ages[:k]) == [0, 0, int(k >= order.index(age))], (title, k)
    ids = {i for l in trains for i in l}
    for m, (c, e) in enumerate(zip(a.civs, b.civs)):
        for x, y in zip(c.units, e.units):
            if x is None: continue
            if m == 2 and x.id in ids: p = y.creatable.train_locations; assert p[:-1] == x.creatable.train_locations and p[-1].unit_id == n and p[-1].train_time == p[0].train_time; y = copy.deepcopy(y); y.creatable.train_locations.pop()
            assert x == y, (title, x.id)
    assert [x.creatable.train_locations[-1].button_id for l in trains for x in [b.civs[2].units[l[0]]]] == list(range(1, len(trains) + 1))
    return a, b, n
NOTE = lambda d: f'''- It looks like the {BASE[d[2]]}, and it does not change its look with the ages, because those changes name the old building and not the new one.
- No technology knows it yet. What makes buildings in general stronger works by class and reaches it too. What names the {BASE[d[2]]} itself does not.
- The computer player will not build it, for no script names it.'''
def full(d, lead):
    civ, title, base, age, cost, hp, room, secs, trains, sense, _ = d; o = BLD[base]; t = '; '.join(', '.join(name(i) for i in l) for l in trains); was = ', '.join(f'{v} {k.lower()}' for k, v in o['Cost'].items() if v)
    return f'''{lead}

I copy the {BASE[base]} and change:
- price {was} → {goods(cost)}
- hit points {o["HP"]} → {hp}
- time to build {o["TrainTime"]} → {secs} seconds{chr(10) + f"- room for {room} people inside: villagers, infantry, riders and monks" if room else ""}{chr(10) + "- it trains: " + t + ". Their old building keeps them too, and they still need what they needed before" if trains else ""}
- only the {civ} can build it, from the {age} on

Put `empires2_x2_p1.dat` and `key-value-strings-utf8.txt` from the game beside the script.

```python
{script(d).strip()}
```

You get two folders for `mods/local`, one with the data and one with the texts. Switch both on.

**Good to know**
{NOTE(d)}
- If `free buttons` is empty, the page of the villager is full. Then give up a building you do not need and take its button.

{LIMIT}'''
def designs():
    out = []; rng = random.Random(4)
    for k, d in enumerate(D):
        prove(d, script(d)); civ, title, *_, sense, ask = d; t = [[f'I want a new building for the {civ}: {ask}.', f'data mod, {civ}, {ask}', f'How do I make a building "{title}" for the {civ}? It should be {ask}.'][k % 3], full(d, f'The **{title}**, {sense}. A new building is made like a new unit: one copies the nearest relative. The only difference is who "trains" it, namely the villager.')]; kind = 'a new building'
        if k % 3 == 0:
            e = list(d); e[3] = {'Castle Age': 'Imperial Age', 'Feudal Age': 'Castle Age', 'Dark Age': 'Feudal Age', 'Imperial Age': 'Castle Age'}[d[3]]; e = tuple(e)
            if d[3] != 'Dark Age': prove(e, script(e)); t += [f'Better from the {e[3]} on.', f'One number in part 3:\n\n```python\ntech.required_techs, tech.required_tech_count = ({AGE[e[3]]}, -1, -1, -1, -1, -1), 1       # {e[3]}\n```\n\nThe ages are technologies: 101 is the Feudal Age, 102 the Castle Age and 103 the Imperial Age. Our hidden technology waits for that one. Run the script again on the untouched file.']; kind = 'a new building, then another age'
        elif k % 3 == 1:
            more = next(x for x in ('archer', 'scout', 'spearman', 'skirmisher') if LINE[x] not in d[8]); e = list(d); e[8] = d[8] + [LINE[more]]; e = tuple(e); prove(e, script(e)); w = ', '.join('(' + ', '.join(map(str, l)) + (',)' if len(l) == 1 else ')') for l in e[8]); ns = ', '.join(name(i) for i in LINE[more])
            add = f'Extend the list:\n\n```python\nTRAINS = [{w}]\n```\n\nEach bracket is one line of units and gets one button. All stages of a line must stand in it, or the button vanishes after the first upgrade.' if d[8] else 'So far it trains nobody, so a new part comes before the mod folders:\n\n```python\n' + TRAIN.format(n='', trains=w).replace('# . ', '# ').strip() + '\n```\n\nEach bracket is one line of units and gets one button. All stages of a line must stand in it.'
            t += [f'Can it also train {ns}?', f'{add}\n\nThe {civ} train them here only if they have them at all. This opens a second door, but it gives no new unit.']; kind = 'a new building, then more units'
        out.append((t, kind))
    return out


# ---- arrows
HEAD = "import copy\nfrom genieutils.datfile import DatFile\n\ndat = DatFile.parse('empires2_x2_p1.dat')\n"
SHOOT = {'Britons': ('longbow', 'Longbowman'), 'Mongols': ('mangudai', 'Mangudai'), 'Chinese': ('chukonu', 'Chu Ko Nu'), 'Saracens': ('archer', 'archers'), 'Huns': ('horse_archer', 'Cavalry Archers'), 'Ethiopians': ('archer', 'archers'), 'Mayans': ('archer', 'archers'), 'Byzantines': ('skirmisher', 'skirmishers'), 'Turks': ('horse_archer', 'Cavalry Archers'), 'Japanese': ('archer', 'archers')}
SHOOT = {c: v for c, v in SHOOT.items() if v[0] in LINE}
def own(civ): o = S.OWN[civ]; t = S.TECHS[o]; return f"owner = dat.techs[{o}].civ".ljust(36) + f"# {t['localised_name'] or t['internal_name']} belongs to the {civ}\n"
def shooters(civ, what, line):
    ids = LINE[line]; top = HEAD + own(civ) + 'civ = dat.civs[owner]\n' + f"SHOOTERS = ({', '.join(map(str, ids))}{',' if len(ids) == 1 else ''})".ljust(36) + f"# {', '.join(name(i) for i in ids)}\n"; end = "\ndat.save('changed.dat')\n"
    fire = top + '''
# every arrow is a unit of its own. The game has a burning sister for many of them, called "... (Fire)"
by_name = {u.name: u.id for u in civ.units if u}
for number in SHOOTERS:
    unit = civ.units[number]
    arrow = civ.units[unit.type_50.projectile_unit_id]
    burning = by_name.get(arrow.name + ' (Fire)')
    if burning is None:
        print('no burning arrow for', unit.name, '-', arrow.name)
    else:
        unit.type_50.projectile_unit_id = burning
''' + end
    many = top + '''
for number in SHOOTERS:
    unit = civ.units[number]
    unit.creatable.total_projectiles = 3.0
    unit.creatable.max_total_projectiles = 3
    unit.creatable.secondary_projectile_unit = unit.type_50.projectile_unit_id      # what the second and third arrow are
''' + end
    splash = top + '''
for number in SHOOTERS:
    unit = civ.units[number]
    unit.type_50.blast_width = 0.5             # in tiles around the target
    unit.type_50.blast_attack_level = 2 + 4    # 2: units nearby, 4: only those of the enemy
''' + end
    smart = top + '''
new = {}                                       # old arrow -> our own copy of it
for number in SHOOTERS:
    unit = civ.units[number]
    old = unit.type_50.projectile_unit_id
    if old not in new:
        new[old] = len(civ.units)
        for people in dat.civs:                # the lists must stay equally long
            arrow = copy.deepcopy(people.units[old])
            people.units.append(arrow)
            if arrow:
                arrow.id = arrow.copy_id = arrow.base_id = new[old]
                arrow.projectile.smart_mode |= 1          # 1: aim where the target will be
    unit.type_50.projectile_unit_id = new[old]
''' + end
    return dict(fire=fire, many=many, splash=splash, smart=smart)
def arrows_stage(civ, ids):
    dat = S.stand_in(('Franks' if civ != 'Franks' else 'Saracens', civ), sorted({*ids, 83, 109, 363, 466})); S.with_bonuses(dat)
    for c in dat.civs:
        for i in ids: u = c.units[i]; u.type_50.projectile_unit_id = 363; u.creatable.total_projectiles = 1.0; u.creatable.max_total_projectiles = 1; u.creatable.secondary_projectile_unit = -1; u.type_50.blast_width = 0.0; u.type_50.blast_attack_level = 3
    return dat
def arrows():
    out = []
    for civ, (line, w) in SHOOT.items():
        ids = LINE[line]; K = shooters(civ, w, line)
        for kind in (('fire', 'many') if len(out) % 4 == 0 else ('splash', 'smart')):
            a, b, _ = run(K[kind], arrows_stage(civ, ids)); n = len(a.civs[0].units)
            for m, (x, y) in enumerate(zip(a.civs, b.civs)):
                for p, q in zip(x.units, y.units):
                    if p is None: continue
                    if m == 2 and p.id in ids:
                        assert p != q; t, c = q.type_50, q.creatable; assert {'fire': t.projectile_unit_id == 466, 'many': c.total_projectiles == 3 and c.secondary_projectile_unit == 363, 'splash': (t.blast_width, t.blast_attack_level) == (.5, 6), 'smart': t.projectile_unit_id == n and y.units[n].projectile.smart_mode & 1 and not y.units[363].projectile.smart_mode}[kind]
                    else: assert p == q
            assert {len(c.units) for c in b.civs} == {n + (kind == 'smart')}
            q, say = {'fire': (f'I want the {w} of the {civ} to shoot fire arrows from the start.', 'Good news: the burning arrows are already in the game. One only has to point to them.\n\n```python\n{}\n```\n\nThis is for the eye. The damage is a number of the archer and stays as it was. If the fire shall also burn, raise his attack against buildings (class 11).\n\nI know the burning arrows by their names in a list of the game\'s units. If the script prints that there is none, send me the name it shows.'),
                'many': (f'How do I make the {w} of the {civ} shoot 3 arrows at once?', 'The Chu Ko Nu show the way. They have two numbers for it, and one field for what the further arrows are:\n\n```python\n{}\n```\n\n**Mind the further arrows.** The first does the damage of the archer. For the others, Advanced Genie Editor notes that the secondary projectile uses its own attack values. So look at the attack of that arrow in the editor: if it has none, the extra arrows will hardly hurt.\n\nThree arrows at once make a very strong unit. Raise the price, or begin with 2.'),
                'splash': (f'The {w} of the {civ} should hurt everyone standing close to the target too.', 'That is the property of mangonels, in small:\n\n```python\n{}\n```\n\nHalf a tile is enough for units that stand shoulder to shoulder. The level is a sum of signs: 2 for units nearby, and 4 so that only enemies are hurt. Without the 4 they would hit their own men.\n\nTry it against a dense crowd before you publish it. Such archers can wipe out an army of infantry.'),
                'smart': (f'I want the {w} of the {civ} to hit moving targets without Ballistics.', 'Ballistics only sets a sign on the arrows. I set it from the beginning, on an arrow of their own:\n\n```python\n{}\n```\n\nWhy a copy? Several units may use the same arrow. If I changed the old one, others of this people would learn to aim as well.\n\nOne consequence: technologies that name the old arrow no longer reach the new one. For Ballistics that does not matter, for they already have it.')}[kind]
            out.append(([q, say.format(K[kind].strip()) + f'\n\n{LIMIT}'], 'arrows'))
    return out


def faults():
    out = []; d = D[0]; good = script(d); prove(d, good)
    def bad(c):
        assert c != good
        try: prove(d, c)
        except Exception: return
        raise AssertionError('this is no fault')
    bad(good.replace('unit.enabled = 0', 'unit.enabled = 1')); out.append((['My new building can be built by every civ and already in the Dark Age.\n\n```python\nfor people in dat.civs:\n    unit = copy.deepcopy(people.units[BASE])\n    unit.enabled = 1\n    people.units.append(unit)\n```', '`enabled = 1` means: there from the first minute, and you wrote it for all. Set it to 0 for everyone and let a hidden technology of your one people allow it when the age comes:\n\n```python\nunit.enabled = 0\n\n# later, once:\ndat.effects.append(Effect(\'Camel Market (make avail)\', [EffectCommand(2, new_id, 1, -1, 0.0)]))\n```\n\nType 2 with a 1 behind it means "make this unit available". The technology with this effect needs your civilization in `tech.civ` and the age in `tech.required_techs`.'], 'a fault'))
    bad(good.replace('places.append(extra)', 'places[:] = [extra]')); out.append((['My new market trains camels, but now the stable cannot any more!\n\n```python\nplace = unit.creatable.train_locations[0]\nplace.unit_id = new_id\n```', 'You have moved the one place they had. A unit has a **list** of places, so add a second one:\n\n```python\nextra = copy.deepcopy(unit.creatable.train_locations[0])\nextra.unit_id, extra.button_id = new_id, 1\nunit.creatable.train_locations.append(extra)\n```\n\nThe copy is important. Without it both entries would be one and the same thing.'], 'a fault'))
    w = '(329, 330, 207)'; assert w in good, good[good.find('TRAINS'):][:200]; bad(good.replace(w, '(329,)')); out.append((['In my Camel Market the camel button disappears after I research Heavy Camel Rider.\n\n```python\nTRAINS = [(329,)]\n```', 'After the upgrade your people train another unit, number 330, and that one does not know the new building. Name the whole line:\n\n```python\nTRAINS = [(329, 330, 207)]        # Camel Rider, Heavy Camel Rider, Imperial Camel Rider\n```\n\nAll three get the same button. Only one of them is ever to be seen.'], 'a fault'))
    lh = next(x for x in D if x[1] == 'Longhouse'); g3 = script(lh); prove(lh, g3)
    try: prove(lh, g3.replace('unit.building.garrison_type = 1 + 2 + 4 + 8', 'pass #')); raise SystemExit('no fault')
    except AssertionError: pass
    out.append((['I copied a House and gave it `garrison_capacity = 10`, but nobody can go inside.', 'The number of places is one thing, who may enter is another. A House lets nobody in. Set the second field too:\n\n```python\nunit.garrison_capacity = 10\nunit.building.garrison_type = 1 + 2 + 4 + 8\n```\n\nIt is a sum of signs: 1 villagers, 2 infantry, 4 riders, 8 monks, 16 herdables, 32 siege, 64 ships. Add those you want to let in.\n\nThe unit must also know how to enter a building at all. Common soldiers and villagers do.'], 'a fault'))
    bad(good.replace('unit.building.tech_id = -1', 'pass #')); out.append((['Why do you set `unit.building.tech_id = -1` on a new building?', 'A finished building can set off a hidden technology. That is how the game notices that you now have such a building, and other things may wait for it. A copy inherits this, so your new one would count as the old one.\n\nWith -1 it sets off nothing. If you **want** it to count as the old one, for example a second kind of Barracks that opens the same doors, leave the line out.'], 'a fault'))
    return out
HAND = [
 ('I want to make a new building', 'Gladly. Three questions: **for which civilization**, **which building should it resemble**, and **what is it good for**: training, shelter, shooting, or trade?\n\nIf you leave it to me, tell me only the civilization, and I will propose something that fits it.'),
 ('Which building should I copy for my new one?', 'The one that **does** most nearly the same, and that stands on the same kind of ground.\n\n- to train soldiers: Barracks, Stable or Archery Range\n- to shoot: Watch Tower, or Castle if it shall fire many arrows\n- only shelter: House\n- to trade: Market\n\nKeep away from Town Centers, gates and farms. A Town Center consists of several parts, a gate has one form for each direction, and a farm is ground that is used up. I would not begin with those.'),
 ('How does a villager get a new building into his menu?', 'In the data file the villager "trains" buildings. The place of training of a House is not a building but the villager at work, number 118. The button is a number like everywhere: 1 to 15 is the first page, 21 to 35 the second.\n\nSo a new building needs 118 as its place, and a button that no other building uses on that page.'),
 ('Can my new building have its own 3D look?', 'Not by the data file alone. It can only point to pictures that are in the game. But there are many that one seldom sees, such as the Yurts (712 to 715), the Pavilions (624 to 626) or the Mosque (655) of the editor.\n\nTake over `standing_graphic` from one of them. Then take its size on the ground as well (`collision_size_x`, `collision_size_y`, `clearance_size`), or people will walk through its walls. I have not tried this in the game.'),
 ('Can a new building also research technologies?', 'Yes. A technology has a list of places, just as a unit has. Add one:\n\n```python\nplace = copy.deepcopy(dat.techs[22].research_locations[0])      # 22: Loom\nplace.location_id, place.button_id = new_id, 6\ndat.techs[22].research_locations.append(place)\n```\n\nA technology is the same for all peoples, but those who do not have the building never see the button. Take a button that no unit uses there.'),
 ('What is the difference between total_projectiles and max_total_projectiles?', '`total_projectiles` is how many arrows fly at each shot when nobody is inside. `max_total_projectiles` is the most that can fly when people are inside and help.\n\nA Castle fires 5 by itself and more with a garrison. If you raise only the first above the second, you leave it to the game to decide which one counts, so raise both.'),
]
def rows():
    R = designs() + arrows() + faults() + [(list(h), 'by hand') for h in HAND]; assert len({t[0] for t, _ in R}) == len(R); return R
if __name__ == '__main__':
    R = rows(); random.Random(2).shuffle(R)
    (ROOT / 'next_class/buildings_v1.jsonl').write_text(''.join(json.dumps({'contents': [{'role': 'model' if i % 2 else 'user', 'parts': [{'text': x}]} for i, x in enumerate(t)]}, ensure_ascii=False) + '\n' for t, _ in R), encoding='utf-8')
    with (ROOT / 'next_class/buildings_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'kind', 'source']); w.writerows([i, k, 'our own; Advanced Genie Editor, openage, genieutils-py, ugc.aoe2.rocks, halfon, aoe2techtree'] for i, (_, k) in enumerate(R, 1))
    print(len(R), 'lessons; longest', max(sum(map(len, t)) for t, _ in R), dict(collections.Counter(k for _, k in R)))
