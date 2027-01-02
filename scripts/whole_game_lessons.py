"""Data mods that change the whole game at once, reports on the data file, and carrying a mod over after an update of the game. Writes next_class/wholegame_v1.jsonl and its _sources.csv.
Run with the Python that has genieutils-py: python3 scripts/whole_game_lessons.py
Every script is run on scripts/dat_stage.py and the result compared, unit by unit, with what the rule promises, and everything else with what it was.
Sources: auto-mods (random costs, 3x techs, 200 wood in trees, switching things off), Advanced Genie Editor, genieutils-py, the unit lists of halfon, ugc.aoe2.rocks (mods), the game's own "C-Bonus, +50f +50w". All words and code our own."""
import collections, contextlib, copy, csv, io, json, os, random, tempfile
from pathlib import Path
from unittest import mock
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand
from genieutils.unit import ResourceStorage
import dat_stage as S
ROOT = Path(__file__).resolve().parent.parent
LIMIT = 'I have run this on a small stand-in for the data file, not on yours, and not in the game.'
IDS = [4, 5, 7, 38, 74, 75, 83, 93, 125, 280, 293, 329, 349, 594, 79, 236, 82, 87, 109, 705]
def stage():
    dat = S.stand_in(('Franks', 'Saracens'), IDS); S.with_bonuses(dat)
    for c in dat.civs:
        for u in c.units:
            if not u: continue
            if u.bird: u.bird.work_rate = 1.0
            u.garrison_capacity = int(S.UNITS[u.id]['garrison_capacity'] or 0); u.type_50.displayed_range = u.type_50.max_range; u.resource_storages = tuple(ResourceStorage(k, v, 0) for k, v in {594: [(0, 100.0)], 705: [(0, 150.0)], 349: [(1, 100.0)]}.get(u.id, [])) + tuple(ResourceStorage(-1, 0.0, 0) for _ in range(3 - (u.id in (594, 705, 349))))
            for p in u.creatable.train_locations: p.train_time = 30
    for t in dat.techs: t.repeatable = 1
    dat.effects[dat.techs[101].effect_id].effect_commands = [EffectCommand(2, 125, 1, -1, 0.0)]; dat.effects[dat.techs[100].effect_id].effect_commands = [EffectCommand(3, 4, 24, -1, -1.0)]; return dat
def facts(dat):
    """All that can change, as one flat table"""
    F = {}
    for n, c in enumerate(dat.civs):
        for u in c.units:
            if not u: continue
            k = (n, u.id); F[k + ('hp',)] = u.hit_points; F[k + ('speed',)] = round(u.speed, 5); F[k + ('on',)] = u.enabled; F[k + ('sight',)] = u.line_of_sight; F[k + ('room',)] = u.garrison_capacity; F[k + ('work',)] = round(u.bird.work_rate, 5); F[k + ('range',)] = u.type_50.max_range; F[k + ('reload',)] = round(u.type_50.reload_time, 5)
            for i, x in enumerate(u.creatable.resource_costs): F[k + ('cost', x.type, i)] = x.amount
            for i, x in enumerate(u.resource_storages): F[k + ('store', x.type, i)] = x.amount
            for i, x in enumerate(u.creatable.train_locations): F[k + ('train', i)] = x.train_time
        F[(n, 'start')] = tuple((e.type, e.a, e.b, e.c, e.d) for e in dat.effects[c.tech_tree_id].effect_commands)
    for i, t in enumerate(dat.techs):
        F[('tech', i, 'name')] = t.name; F[('tech', i, 'effect')] = t.effect_id
        for j, x in enumerate(t.resource_costs): F[('tech', i, 'cost', x.type, j)] = x.amount
        for j, x in enumerate(t.research_locations): F[('tech', i, 'time', j)] = x.research_time
    for i, e in enumerate(dat.effects): F[('effect', i)] = tuple((k.type, k.a, k.b) for k in e.effect_commands) if not e.name.endswith('Tech Tree') else 0
    return F
whole = lambda x, f: max(1, round(x * f))
U = lambda k: S.UNITS[k[1]] if len(k) > 2 and isinstance(k[1], int) and k[0] != 'tech' else None
ty = lambda k, v: bool(U(k)) and int(U(k)['type']) == v
cl = lambda k, *v: bool(U(k)) and int(U(k)['class']) in v
pc = lambda f: f'{abs(round((f - 1) * 100))} percent ' + ('more' if f > 1 else 'less')
# key: (values, what it says, code, what a changed entry must be (None: unchanged), a word of advice)
R = {
 'unit_cost': ([.5, .75, 1.5, 2], lambda f: f'all units cost {pc(f)}', lambda f: f'''for unit in all_units(70):                      # 70: everything that moves and fights, villagers too
    for cost in unit.creatable.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:      # food, wood, stone, gold. Not the population
            cost.amount = max(1, round(cost.amount * {f}))''', lambda f, k, v: whole(v, f) if ty(k, 70) and k[2] == 'cost' and 0 <= k[3] <= 3 and v > 0 else None, 'The third cost of a unit is often its place in the population. It must stay 1, and so I only touch the four goods.'),
 'building_cost': ([.5, .8, 1.5], lambda f: f'all buildings cost {pc(f)}', lambda f: f'''for building in all_units(80):                  # 80: buildings
    for cost in building.creatable.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:
            cost.amount = max(1, round(cost.amount * {f}))''', lambda f, k, v: whole(v, f) if ty(k, 80) and k[2] == 'cost' and 0 <= k[3] <= 3 and v > 0 else None, 'Farms and walls are buildings too. If walls should stay dear, leave out the classes 27 and 39 (walls and gates).'),
 'tech_cost': ([.5, .25, 2], lambda f: f'all technologies cost {pc(f)}', lambda f: f'''for tech in dat.techs:
    for cost in tech.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:
            cost.amount = max(1, round(cost.amount * {f}))''', lambda f, k, v: whole(v, f) if k[0] == 'tech' and k[2] == 'cost' and 0 <= k[3] <= 3 and v > 0 else None, 'The ages are technologies as well, so the way up changes its price too. To spare them, skip the numbers 101, 102 and 103.'),
 'tech_time': ([.5, .1, 2], lambda f: f'all research takes {pc(f)} time', lambda f: f'''for tech in dat.techs:
    for place in tech.research_locations:
        if place.research_time > 1:
            place.research_time = max(1, round(place.research_time * {f}))''', lambda f, k, v: whole(v, f) if k[0] == 'tech' and k[2] == 'time' and v > 1 else None, 'The ages come faster or slower with it.'),
 'train_time': ([.5, .25, 1.5], lambda f: f'all units take {pc(f)} time to train', lambda f: f'''for unit in all_units(70):
    for place in unit.creatable.train_locations:
        if place.train_time > 1:
            place.train_time = max(1, round(place.train_time * {f}))''', lambda f, k, v: whole(v, f) if ty(k, 70) and k[2] == 'train' and v > 1 else None, 'If villagers should grow up as slowly as before, add `and unit.class_ != 4`.'),
 'hp': ([2, 1.5, .5], lambda f: f'all units have {pc(f)} hit points', lambda f: f'''for unit in all_units(70):
    if unit.hit_points > 1:
        unit.hit_points = min(32767, max(1, round(unit.hit_points * {f})))''', lambda f, k, v: min(32767, whole(v, f)) if ty(k, 70) and k[2] == 'hp' and v > 1 else None, 'The number is stored in a field that ends at 32767, hence the `min`. Technologies that add hit points still add what they did before.'),
 'work': ([1.5, 2, 3, .75], lambda f: f'villagers work {pc(f)} quickly' if f > 1 else f'villagers work {round((1 - f) * 100)} percent more slowly', lambda f: f'''for unit in all_units(70):
    if unit.class_ == 4:                        # 4: civilians. Each trade is a unit of its own: farmer, woodcutter ...
        unit.bird.work_rate *= {f}''', lambda f, k, v: round(v * f, 5) if cl(k, 4) and k[2] == 'work' else None, 'A villager becomes another unit whenever he changes his trade. That is why one changes the whole class and not only number 83. They carry as much as before, so they also walk more often.'),
 'speed': ([1.2, 1.5, .8], lambda f: f'everything that moves is {round(abs(f - 1) * 100)} percent {"faster" if f > 1 else "slower"}', lambda f: f'''for unit in all_units(70):
    if unit.speed:
        unit.speed *= {f}''', lambda f, k, v: round(v * f, 5) if ty(k, 70) and k[2] == 'speed' else None, 'Arrows do not become faster with it, so archers hit fast targets less often.'),
 'archer_range': ([1, 2], lambda n: f'foot archers shoot {n} tile{"s" * (n > 1)} farther', lambda n: f'''for unit in all_units(70):
    if unit.class_ == 0:                        # 0: archers on foot
        unit.type_50.max_range += {n}
        unit.type_50.displayed_range += {n}''', lambda n, k, v: v + n if cl(k, 0) and ty(k, 70) and k[2] == 'range' else None, 'They need eyes for it: if the line of sight is smaller than the range, raise `line_of_sight` too.'),
 'sheep': ([2, 3], lambda f: f'sheep and other herdables hold {f} times as much food', lambda f: f'''for unit in all_units():
    if unit.class_ == 58:                       # 58: sheep, turkeys, cows, goats ...
        for store in unit.resource_storages:
            if store.type == 0:
                store.amount *= {f}''', lambda f, k, v: v * f if cl(k, 58) and k[2] == 'store' and k[3] == 0 else None, 'The food lies in a store on the animal itself. Mind that the animals belong to Gaia, people number 0, which is why `all_units` begins there.'),
 'trees': ([200, 300, 500], lambda n: f'every tree holds {n} wood', lambda n: f'''for unit in all_units():
    for store in unit.resource_storages:
        if store.type == 1 and store.amount > 50:        # 1: wood
            store.amount = {n}''', lambda n, k, v: n if k[2:3] == ('store',) and k[3] == 1 and v > 50 else None, 'A published mod, "Community Games", finds the trees in the same way: everything that holds more than 50 wood.'),
 'tower_sight': ([2, 4], lambda n: f'all buildings see {n} tiles farther', lambda n: f'''for building in all_units(80):
    if building.line_of_sight:
        building.line_of_sight += {n}''', lambda n, k, v: v + n if ty(k, 80) and k[2] == 'sight' and v else None, 'They only see farther. Their range stays.'),
 'room': ([2, 3], lambda f: f'buildings hold {f} times as many people inside', lambda f: f'''for building in all_units(80):
    if building.garrison_capacity:
        building.garrison_capacity = min(250, building.garrison_capacity * {f})''', lambda f, k, v: min(250, v * f) if ty(k, 80) and k[2] == 'room' and v else None, 'More people inside can also mean more arrows outside. Play a siege before you publish it.'),
 'start': ([200, 500, 1000], lambda n: f'everyone begins with {n} more food and wood', lambda n: f'''for civ in dat.civs[1:]:                        # not Gaia
    dat.effects[civ.tech_tree_id].effect_commands += [
        EffectCommand(1, 0, 1, -1, {float(n)}),       # 1: change goods; 0: food; 1: add
        EffectCommand(1, 1, 1, -1, {float(n)}),       # the same for wood
    ]''', lambda n, k, v: v + ((1, 0, 1, -1, float(n)), (1, 1, 1, -1, float(n))) if k[1:] == ('start',) and k[0] else None, 'The game\'s own list has hidden bonuses such as "+50f +50w", so goods can be given in this way. Do it once for each `tech_tree_id`: if two civilizations shared one, they would get it twice.'),
 'no_monks': ([125], lambda n: 'there are no Monks', lambda n: f'''for civ in dat.civs:
    civ.units[{n}].enabled = 0
for effect in dat.effects:                      # and no technology may bring them back
    effect.effect_commands = [c for c in effect.effect_commands if not (c.type == 2 and c.a == {n} and c.b == 1)]''', lambda n, k, v: 0 if U(k) and k[1:] == (n, 'on') else tuple(x for x in v if x[:3] != (2, n, 1)) if k[0] == 'effect' and v else None, 'Without Monks nobody can carry relics. Say so in the description.'),
 'no_rams': ([35], lambda n: 'there are no Battering Rams', lambda n: '', None, ''),
 'triple': ([3, 9], lambda n: f'every technology can be researched {n} times', lambda n: f'''def improves_a_unit(tech):
    return tech.effect_id >= 0 and any(c.type == 3 for c in dat.effects[tech.effect_id].effect_commands)
again = [t for t in dat.techs if t.repeatable and not improves_a_unit(t)]
for tech in again:
    dat.techs += [copy.deepcopy(tech) for _ in range({n - 1})]''', 'grow', 'The idea is that of the published "3x Tech Mod", which also leaves out the technologies that turn one unit into another. Those work only once.'),
}
del R['no_rams']
HEAD = '''import copy
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit
'''
def head(keys):
    h = HEAD
    if 'triple' not in keys: h = h.replace('import copy\n', '')
    if 'start' not in keys: h = h.replace('from genieutils.effect import EffectCommand\n', '')
    if all('all_units' not in R[k][2](R[k][0][0]) for k in keys): h = h.split('\ndef all_units')[0]
    return h
def script(rules, save="dat.save('changed.dat')"): return head([k for k, _ in rules]) + ''.join(f'\n# {n}. {R[k][1](v)}\n{R[k][2](v)}\n' if len(rules) > 1 else f'\n{R[k][2](v)}\n' for n, (k, v) in enumerate(rules, 1)) + f'\n{save}\n'
def run(code, dat=None, files=()):
    dat = dat or stage(); before = copy.deepcopy(dat); out = io.StringIO(); here = os.getcwd(); saved = []
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            with mock.patch.object(DatFile, 'parse', lambda p: files[p] if files else dat), mock.patch.object(DatFile, 'save', lambda self, p: saved.append((str(p), self))), contextlib.redirect_stdout(out): exec(compile(code, 'lesson', 'exec'), {})
            made = {str(p): p.read_text(encoding='utf-8') for p in Path('.').rglob('*') if p.is_file()}
        finally: os.chdir(here)
    for _, d in saved: S.survives(d)
    return before, dat, out.getvalue(), saved, made
def prove(rules, code):
    a, b, _, saved, _ = run(code); assert len(saved) == 1; A, B = facts(a), facts(b); n = len(a.techs); hit = collections.Counter()
    for k, v in A.items():
        want = v
        for r, x in rules:
            if R[r][3] == 'grow': continue
            w = R[r][3](x, k, want)
            if w is not None and w != want: want = w; hit[r] += 1
        assert B[k] == want, (rules, k, v, want, B[k])
    for r, x in rules:
        if R[r][3] == 'grow': up = sum(any(c.type == 3 for c in a.effects[t.effect_id].effect_commands) for t in a.techs); assert up == 1 and len(b.techs) == n + (x - 1) * (n - up); hit[r] += 1
    assert set(hit) == {r for r, _ in rules}, hit
    assert any(r == 'triple' for r, _ in rules) or len(b.techs) == n


WHERE = 'Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod.'
ASK = ['Data mod: {}.', 'I want a mod where {}.', 'how do i make it so that {}', 'Can you write me a mod so that {}?']
MODS = [
 ('Turbo', 'I want really fast games, 20 minutes at most. Data mod please.', [('train_time', .5), ('tech_time', .5), ('work', 2), ('start', 500)], 'For short games everything before the battle must shrink: gathering, training, research and the first minutes.'),
 ('Titans', 'make fights feel epic, units die way too fast', [('hp', 2), ('tower_sight', 2), ('unit_cost', 1.5)], 'Longer lives make longer battles. I let the units cost more, or the map would fill up and nobody would ever fall.'),
 ('Plenty', 'A relaxed mod for building beautiful cities. Nobody should run out of stuff.', [('trees', 500), ('sheep', 3), ('building_cost', .5), ('start', 1000)], 'For a peaceful builder: full forests, fat sheep, cheap walls and houses.'),
 ('Old School', 'I want a slow, epic game like when I was a kid, 3 hours long', [('tech_cost', 2), ('tech_time', 2), ('work', .75), ('trees', 300)], 'Slowness has to come from the economy, not from weak soldiers. The woods hold more, so that they last through the long evening.'),
 ('Blitz', 'Mod idea: super aggressive early game, tons of units', [('unit_cost', .5), ('train_time', .25), ('start', 200)], 'Cheap and quick soldiers, and a little more in the store so that the first ones come at once.'),
 ('Archery Contest', 'I just want a silly archer war mod for me and my brother', [('archer_range', 2), ('unit_cost', .75), ('tower_sight', 4)], 'Then the bow shall rule. The buildings see farther, so that you notice the arrows before they land.'),
 ('Scholars', 'mod where tech matters more than army', [('tech_cost', .5), ('tech_time', .5), ('unit_cost', 1.5)], 'Cheap knowledge and dear soldiers: whoever studies first, wins.'),
 ('Madness', 'Give me the craziest mod you can think of', [('triple', 9), ('speed', 1.5), ('start', 1000)], 'You asked for it. Each technology can be bought nine times, and everyone runs.'),
 ('Godless', 'I hate monks. and everything takes too long', [('no_monks', 125), ('train_time', .5), ('tech_time', .5)], 'The temples fall silent, and the rest goes twice as fast.'),
 ('Fortress', 'I want sieges to be the heart of the game. Defenders should have a chance.', [('room', 2), ('building_cost', .8), ('tower_sight', 2)], 'The defender gets room, eyes and cheaper stone work. The attacker keeps what he has.'),
 ('Long March', 'big maps are boring because walking takes ages', [('speed', 1.2), ('train_time', .5)], 'A fifth more speed is felt, and still looks natural.'),
 ('Hard Times', 'a survival-ish mod. scarce, expensive, tough', [('unit_cost', 2), ('work', .75), ('building_cost', 1.5)], 'Everything costs more and comes more slowly. Each soldier is then worth saving.'),
 ('Renaissance', 'I want to see all the late game stuff without waiting 40 minutes', [('tech_cost', .25), ('tech_time', .1), ('work', 1.5)], 'The quickest road to the Imperial Age is cheap and quick research, for the ages are technologies too.'),
 ('Shepherds', 'my friends always lose in the first 10 minutes, something more forgiving for beginners?', [('sheep', 2), ('start', 500), ('room', 2), ('hp', 1.5)], 'Beginners fail from hunger and from the first raid. So there is more food at the start, and more room inside when danger comes.'),
]
def packed(name, rules, about): return f'''
import json
from pathlib import Path

place = Path('{name}')
(place / 'resources/_common/dat').mkdir(parents=True, exist_ok=True)
(place / 'info.json').write_text(json.dumps({{'Author': 'You', 'CacheStatus': 0, 'Description': {about!r}, 'Title': '{name}'}}, indent=4), encoding='utf-8')
dat.save(str(place / 'resources/_common/dat/empires2_x2_p1.dat'))
print('Done:', place)'''.strip()
def singles():
    out = []; rng = random.Random(8)
    for k, (vals, say, code, want, tip) in R.items():
        for v in vals:
            c = script([(k, v)]); prove([(k, v)], c); out.append(([rng.choice(ASK).format(say(v)), f'```python\n{c.strip()}\n```\n\n{tip}\n\n{WHERE} {LIMIT}'], 'one rule for the whole game'))
    return out
def whole_mods():
    out = []
    for n, (name, ask, rules, why) in enumerate(MODS):
        about = '; '.join(R[k][1](v) for k, v in rules); code = script(rules, packed(name, rules, about[0].upper() + about[1:])); prove(rules, code); made = run(code)[4]; assert list(made) == [f'{name}/info.json'] and json.loads(made[f'{name}/info.json'])['Title'] == name
        plan = '\n'.join(f'{i}. {R[k][1](v)[0].upper() + R[k][1](v)[1:]}' for i, (k, v) in enumerate(rules, 1)); tips = '\n'.join(f'- {R[k][4]}' for k, _ in rules)
        t = [ask, f'{why} I call it **{name}**:\n\n{plan}\n\nPut `empires2_x2_p1.dat` from the game (`resources/_common/dat`) into an empty folder and this beside it as `build.py`. You need Python and `pip install genieutils-py`.\n\n```python\n{code.strip()}\n```\n\nMove the folder `{name}` into `mods/local` and switch it on. All players need it.\n\n**Good to know**\n{tips}\n\n{LIMIT}\n\n*Vitruvio Factum.*']; kind = 'a whole mod'
        k, v = rules[0]; vals = R[k][0]
        if n % 3 == 0:
            nv = next(x for x in vals if x != v); new = [(k, nv)] + rules[1:]; c2 = script(new, packed(name, new, '')); prove(new, c2); t += [f'Good, but the first point is the wrong measure. Make it so that {R[k][1](nv)}.', f'Only the first part changes:\n\n```python\n# 1. {R[k][1](nv)}\n{R[k][2](nv)}\n```\n\nRun `build.py` again. It begins each time with the untouched file, so the old measure does not remain underneath. Change the line in `Description` too, for that is what the others read.']; kind = 'a whole mod, then another measure'
        elif n % 3 == 1:
            k2 = next(x for x in ('trees', 'tower_sight', 'room', 'speed') if x not in dict(rules)); v2 = R[k2][0][0]; new = rules + [(k2, v2)]; c2 = script(new, packed(name, new, '')); prove(new, c2); t += [f'Nice! One more thing: {R[k2][1](v2)}.', f'Add this before `import json`:\n\n```python\n# {len(new)}. {R[k2][1](v2)}\n{R[k2][2](v2)}\n```\n\n{R[k2][4]}\n\nRun `build.py` again and add the new rule to the `Description`.']; kind = 'a whole mod, then one more rule'
        out.append((t, kind))
    return out


READ = "from genieutils.datfile import DatFile\n\ndat = DatFile.parse('empires2_x2_p1.dat')\n"
REPORTS = [
 ('Which units in the data file have the most hit points? Top 20.', "units = [u for u in dat.civs[1].units if u and u.type == 70]\nfor u in sorted(units, key=lambda u: -u.hit_points)[:20]:\n    print(u.hit_points, u.id, u.name)", lambda d, o: o.split('\n')[0].split()[0] == str(max(u.hit_points for u in d.civs[1].units if u and u.type == 70)), 'I look at one people only, number 1. The others have the same units, sometimes with other numbers. Heroes and units from the editor are among them.'),
 ('I have the number of a unit. How do I find out which technologies change it?', "UNIT = 4\nkind = dat.civs[1].units[UNIT].class_\nfor number, tech in enumerate(dat.techs):\n    if tech.effect_id < 0:\n        continue\n    for c in dat.effects[tech.effect_id].effect_commands:\n        if c.type % 10 in (0, 2, 3, 4, 5) and c.type < 50 and (c.a == UNIT or c.type % 10 in (0, 4, 5) and c.a == -1 and c.b == kind):\n            print(number, tech.name, '|', c.type, c.a, c.b, c.c, c.d)", lambda d, o: o.startswith('100 ') and '3 4 24' in o and len(o.strip().split('\n')) == 1, 'A technology can name the unit itself or its whole class. In the second case the place of the unit holds -1, and the class stands behind it. The script finds both.'),
 ('Make me a spreadsheet of all units and their costs from the data file', "import csv\n\nGOODS = {0: 'food', 1: 'wood', 2: 'stone', 3: 'gold'}\nwith open('units.csv', 'w', newline='', encoding='utf-8') as f:\n    w = csv.writer(f)\n    w.writerow(['id', 'name', 'hit points', 'speed', *GOODS.values()])\n    for u in dat.civs[1].units:\n        if u and u.creatable and u.type == 70:\n            cost = {c.type: c.amount for c in u.creatable.resource_costs}\n            w.writerow([u.id, u.name, u.hit_points, round(u.speed, 3), *(cost.get(g, 0) for g in GOODS)])", lambda d, o: 'id,name,hit points,speed,food,wood,stone,gold' in o and '\n38,' in o, 'Open `units.csv` with any program for tables.'),
 ('How can I see which civilizations differ in a unit? Like, who has a stronger knight from the start.', "UNIT = 38\nfor civ in dat.civs:\n    u = civ.units[UNIT]\n    if u:\n        print(civ.name, '|', u.hit_points, 'hp', '| speed', round(u.speed, 3), '| cost', [(c.type, c.amount) for c in u.creatable.resource_costs if c.type >= 0])", lambda d, o: o.count('hp') == len(d.civs), 'Mind what this does not show: most bonuses are added later by hidden technologies and by the effect for the beginning. If all lines are alike, that does not mean that all knights are alike in a game.'),
 ('I only know the name of a unit. How do I find its number in my data file?', "WORD = 'sheep'\nfor u in dat.civs[0].units:\n    if u and WORD.lower() in u.name.lower():\n        print(u.id, u.name, '| class', u.class_, '| type', u.type)", lambda d, o: '594 SHEEPG' in o, 'The names inside the file are short names of the makers, such as SHEEPG or VMBAS. If you find nothing, try a part of the word, or ask me for the number.'),
 ('Which units has my data file that no civ can train?', "for u in dat.civs[1].units:\n    if u and u.type == 70 and (not u.creatable or all(p.unit_id < 0 for p in u.creatable.train_locations)):\n        print(u.id, u.name)", None, 'Among them are heroes, units of the editor and the trades of the villagers. They are a treasure for modders: take one of them as a pattern instead of inventing a look.'),
 ('Show me all technologies that cost more than 1000 in total', "for number, tech in enumerate(dat.techs):\n    total = sum(c.amount for c in tech.resource_costs if 0 <= c.type <= 3)\n    if total > 1000:\n        print(total, number, tech.name)", lambda d, o: o and all(int(l.split()[0]) > 1000 for l in o.strip().split('\n')) and len(o.strip().split('\n')) == sum(sum(c.amount for c in t.resource_costs if 0 <= c.type <= 3) > 1000 for t in d.techs), 'Counted are only the four goods, 0 to 3. Empty places have the type -1.'),
]
DIFF = '''from genieutils.datfile import DatFile

old = DatFile.parse('old.dat')
new = DatFile.parse('new.dat')

def look(u):
    return {
        'name': u.name, 'hit points': u.hit_points, 'speed': round(u.speed or 0, 3), 'sight': u.line_of_sight, 'enabled': u.enabled,
        'attack': [(a.class_, a.amount) for a in u.type_50.attacks] if u.type_50 else None,
        'armour': [(a.class_, a.amount) for a in u.type_50.armours] if u.type_50 else None,
        'cost': [(c.type, c.amount) for c in u.creatable.resource_costs] if u.creatable else None,
    }

for a, b in zip(old.civs, new.civs):
    for number in range(max(len(a.units), len(b.units))):
        x = a.units[number] if number < len(a.units) else None
        y = b.units[number] if number < len(b.units) else None
        if not x or not y:
            if x or y:
                print(a.name, number, 'is new' if y else 'is gone', (y or x).name)
            continue
        p, q = look(x), look(y)
        for what in p:
            if p[what] != q[what]:
                print(a.name, number, y.name, '|', what, ':', p[what], '->', q[what])

for number in range(min(len(old.techs), len(new.techs))):
    x, y = old.techs[number], new.techs[number]
    p, q = [[(c.type, c.amount) for c in t.resource_costs] for t in (x, y)]
    if x.name != y.name or p != q:
        print('technology', number, x.name, '->', y.name, '|', p, '->', q)
if len(old.techs) != len(new.techs):
    print('technologies before and now:', len(old.techs), len(new.techs))
'''
MERGE = '''import copy
from genieutils.datfile import DatFile

game = DatFile.parse('game.dat')        # the untouched file of the game
first = DatFile.parse('first.dat')      # the mod that we keep as it is
second = DatFile.parse('second.dat')    # from here we take what differs from the game

taken, quarrels = 0, []
for g, a, b in zip(game.civs, first.civs, second.civs):
    for number, unit in enumerate(g.units):
        if unit == b.units[number]:
            continue                    # the second mod did not touch it
        if unit == a.units[number]:
            a.units[number] = copy.deepcopy(b.units[number])
            taken += 1
        elif a.units[number] != b.units[number]:
            quarrels.append((g.name, number, unit.name if unit else 'new'))
for name in ('techs', 'effects'):
    for number, (g, a, b) in enumerate(zip(getattr(game, name), getattr(first, name), getattr(second, name))):
        if g == b:
            continue
        if g == a:
            getattr(first, name)[number] = copy.deepcopy(b)
            taken += 1
        elif a != b:
            quarrels.append((name, number, g.name))

grown = any(len(getattr(second, n)) != len(getattr(game, n)) for n in ('techs', 'effects')) or len(second.civs[0].units) != len(game.civs[0].units)
print('taken over:', taken)
print('changed by both, kept as in the first:', quarrels)
if grown:
    print('The second mod has NEW units, technologies or effects. They are not in the result.')
first.save('both.dat')
'''
def by_reading():
    out = []
    for q, body, ok, tip in REPORTS:
        code = READ + '\n' + body + '\n'; a, b, said, saved, made = run(code); assert not saved and facts(a) == facts(b) and (ok is None or ok(b, made.get('units.csv', '').replace('\r', '') or said)), (q, said[:300]); out.append(([q, f'This only reads, so nothing can break:\n\n```python\n{code.strip()}\n```\n\n{tip}\n\n{LIMIT}'], 'a report'))
    a, b = stage(), stage(); b.civs[2].units[38].hit_points += 5; b.techs[22].resource_costs[0].amount += 25; b.civs[1].units[4].speed += .1; said = run(DIFF, a, {'old.dat': a, 'new.dat': b})[2]; L = said.strip().split('\n'); assert len(L) == 3 and 'hit points : 100 -> 105' in said and 'technology 22' in said and 'Franks 4' in said, said
    assert run(DIFF, a, {'old.dat': a, 'new.dat': a})[2] == ''
    for q, lead in (('The game was updated. How do I see what they changed in the data file?', 'Keep the data file from before the update. Name it `old.dat` and the one of today `new.dat`, and let this compare them:'), ('I have a data mod by someone else without any description. What does it change?', 'Lay it beside the untouched file of the same version of the game. Name the game\'s file `old.dat` and the mod\'s file `new.dat`:')): out.append(([q, f'{lead}\n\n```python\n{DIFF.strip()}\n```\n\nIt compares the most important things, not all: effects of technologies, pictures and sounds are missing. If it prints nothing, the change must be in one of those.\n\n{LIMIT}'], 'comparing'))
    g, x, y = stage(), stage(), stage(); x.civs[1].units[38].hit_points = 120; x.civs[1].units[4].hit_points = 40; y.civs[2].units[83].hit_points = 50; y.civs[1].units[4].hit_points = 45; y.techs[22].resource_costs[0].amount = 5
    _, _, said, saved, _ = run(MERGE, x, {'game.dat': g, 'first.dat': x, 'second.dat': y}); r = saved[0][1]; assert saved[0][0] == 'both.dat' and [r.civs[1].units[38].hit_points, r.civs[1].units[4].hit_points, r.civs[2].units[83].hit_points, r.techs[22].resource_costs[0].amount] == [120, 40, 50, 5] and 'taken over: 2' in said and "[('Franks', 4, 'ARCHR')]" in said and 'NEW' not in said, said
    y.techs.append(y.techs[0]); assert 'NEW' in run(MERGE, x, {'game.dat': g, 'first.dat': x, 'second.dat': y})[2]
    out.append((['Can I use two data mods at once? I want to merge them.', f'Both replace the same file, so they must become one. This takes the first mod and adds what the second changed. You need three files of **the same version of the game**: the untouched `game.dat`, `first.dat` and `second.dat`.\n\n```python\n{MERGE.strip()}\n```\n\nWhat both have changed, stays as in the first, and the list tells you where. Look at those by hand.\n\nNew units and technologies of the second mod are **not** taken over, because both mods give them the same numbers. If both have such things, run the two build scripts one after the other on one file instead, if you have them.\n\nIf the mods are by others, ask them before you publish the result. {LIMIT}'], 'two mods into one'))
    return out
def bad(rules, code, error=AssertionError):
    try: prove(rules, code)
    except error as e: return e
    raise AssertionError('this is no fault')
def faults():
    out = []; r = [('unit_cost', .5)]; good = script(r); prove(r, good)
    c = good.replace('if 0 <= cost.type <= 3 and cost.amount > 0:', 'if cost.amount > 0:').replace('max(1, round(cost.amount * 0.5))', 'round(cost.amount * 0.5)'); bad(r, c); assert round(1 * .5) == 0
    out.append((['I halved all unit costs and now I can train way more units than the population limit.\n\n```python\nfor cost in unit.creatable.resource_costs:\n    if cost.amount > 0:\n        cost.amount = round(cost.amount * 0.5)\n```', 'The place in the population is a cost like the others, of type 4. You have halved 1, and Python rounds 0.5 to 0. So I suspect your units now ask for no place at all.\n\nTouch only the four goods:\n\n```python\nfor cost in unit.creatable.resource_costs:\n    if 0 <= cost.type <= 3 and cost.amount > 0:\n        cost.amount = max(1, round(cost.amount * 0.5))\n```'], 'a fault'))
    c = good.replace('max(1, round(cost.amount * 0.5))', 'cost.amount * 0.5'); bad(r, c, Exception)
    out.append((['My script crashes at `dat.save` with a struct error.\n\n```python\ncost.amount = cost.amount * 0.5\n```', 'The file wants a whole number there, and `35 * 0.5` is 17.5. Round it:\n\n```python\ncost.amount = max(1, round(cost.amount * 0.5))\n```\n\nThe same is true for hit points, train time and research time. Speed, range, line of sight and work rate may have a fraction.'], 'a fault'))
    h = [('hp', 2)]; g2 = script(h); c = g2.replace('min(32767, max(1, round(unit.hit_points * 2)))', 'unit.hit_points * 500'); bad(h, c, Exception)
    out.append((['I gave everything 500 times the hit points and the script does not save.\n\n```python\nunit.hit_points = unit.hit_points * 500\n```', 'The number of hit points ends at 32767, and a Knight with 100 would have 50000. Set a limit:\n\n```python\nunit.hit_points = min(32767, unit.hit_points * 500)\n```\n\nEven that is too much for play. A unit that goes over the limit during the game, through a technology, may fall dead at once. 10 times is already absurd enough.'], 'a fault'))
    c = HEAD.replace('import copy\n', '').split('\ndef all_units')[0] + "\nfor unit in dat.civs[1].units:\n    if unit and unit.type == 70:\n        for cost in unit.creatable.resource_costs:\n            if 0 <= cost.type <= 3 and cost.amount > 0:\n                cost.amount = max(1, round(cost.amount * 0.5))\n\ndat.save('changed.dat')\n"; bad(r, c)
    out.append((['I changed all units but only one civ got it.\n\n```python\nfor unit in dat.civs[1].units:\n    if unit and unit.type == 70:\n        unit.hit_points *= 2\n```', 'Each people has its own copy of every unit, and you changed only people number 1. Go through all:\n\n```python\nfor civ in dat.civs:\n    for unit in civ.units:\n        if unit and unit.type == 70:\n            unit.hit_points = min(32767, unit.hit_points * 2)\n```\n\nNumber 0 is Gaia. Keep it in, for wolves and units that wait to be found belong to it.'], 'a fault'))
    d = stage(); shared = d.civs[1].units[38].creatable.resource_costs; a0 = shared[0].amount
    for c_ in d.civs: c_.units[38].creatable.resource_costs = shared
    for c_ in d.civs: c_.units[38].creatable.resource_costs[0].amount *= 2
    assert shared[0].amount == a0 * 2 ** len(d.civs)
    out.append((['First I gave all civs the same knight cost, then I doubled it in a loop. Now a knight costs a fortune!\n\n```python\ncost = dat.civs[1].units[38].creatable.resource_costs\nfor civ in dat.civs:\n    civ.units[38].creatable.resource_costs = cost\nfor civ in dat.civs:\n    civ.units[38].creatable.resource_costs[0].amount *= 2\n```', 'All peoples now point to **one** price, not to equal prices. Your second loop doubles this one price again for each people.\n\nGive each its own copy:\n\n```python\nimport copy\n\nfor civ in dat.civs:\n    civ.units[38].creatable.resource_costs = copy.deepcopy(cost)\n```\n\nThen the second loop does what you meant.'], 'a fault'))
    x = stage(); y0 = x.civs[1].units[38].hit_points; run(g2, x); run(g2, x); assert x.civs[1].units[38].hit_points == 4 * y0
    out.append((['I ran my script three times while testing and now the numbers are insane.', 'The script has read its own result each time, and doubled what was already doubled. Always begin with the untouched file and save under another name:\n\n```python\ndat = DatFile.parse(\'original.dat\')        # never written to\n# ... your changes ...\ndat.save(\'empires2_x2_p1.dat\')\n```\n\nIf the original is lost, take it again from the game. If you saved over that one as well, let Steam or the Xbox app repair the game files.'], 'a fault'))
    return out
HAND = [
 ('My data mod stopped working after the last game update. What do I do?', 'That is the usual fate. Mods are switched off by themselves after an update, and a data mod carries the **whole** data file, so yours still holds the numbers of the old version.\n\nDo not just switch it on again. Instead:\n\n1. Take the new `empires2_x2_p1.dat` from the game.\n2. Run your build script on it again.\n3. Play a short round against the computer.\n4. Publish it with **Update Mod**.\n\nIf reading the new file fails, the update has probably changed its form. Then look for a newer `genieutils-py`: `pip install -U genieutils-py`.\n\nYou have no script, only the finished file? Then compare it with the old file of the game to see what you had changed, and write these changes as a script. You do it once, and the next update costs you a minute.'),
 ('Should I use a script or Advanced Genie Editor for my data mod?', 'The editor is good for looking. You see every field, and for one or two numbers it is the quickest way.\n\nThe script is better as soon as\n- many units change at once,\n- you want to know in a month what you did,\n- the game gets an update. Then you run it again, while in the editor you begin anew.\n\nUse both: look in the editor, write in the script. The makers of several well known mods build them with scripts for just this reason.'),
 ('I want to make a mod that changes the whole game but I have no idea what', 'Then begin with the feeling, not with the numbers. Which of these would you like to play tonight?\n\n- **Turbo:** everything goes twice as fast, over in half an hour.\n- **Titans:** soldiers live long, battles last.\n- **Plenty:** full forests, cheap buildings, time for beautiful cities.\n- **Madness:** every technology nine times.\n\nName one, and I will write it whole. Three or four rules are enough. With ten nobody can tell why he lost.'),
 ('What can a data mod not do?', 'It can change **numbers and links**: costs, strength, speed, who trains what, what a technology does.\n\nIt cannot\n- invent new **behaviour**. A unit can only do what some unit already does.\n- change the **map**. That is the work of an `.rms` file.\n- change how the **computer player** thinks. That is a `.per` file.\n- write **names and descriptions**. Those are in the text files, in a mod of their own.\n- bring new **pictures or sounds** by itself. It can only point to those that are there.\n\nAnd all players must have it. If your idea needs only one map, XS inside the map is kinder, for nobody has to install anything.'),
]
def rows():
    L = singles() + whole_mods() + by_reading() + faults() + [(list(h), 'by hand') for h in HAND]; assert len({t[0] for t, _ in L}) == len(L), [k for k, v in collections.Counter(t[0] for t, _ in L).items() if v > 1]; return L
if __name__ == '__main__':
    L = rows(); random.Random(2).shuffle(L)
    (ROOT / 'next_class/wholegame_v1.jsonl').write_text(''.join(json.dumps({'contents': [{'role': 'model' if i % 2 else 'user', 'parts': [{'text': x}]} for i, x in enumerate(t)]}, ensure_ascii=False) + '\n' for t, _ in L), encoding='utf-8')
    with (ROOT / 'next_class/wholegame_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'kind', 'source']); w.writerows([i, k, 'our own; auto-mods, Advanced Genie Editor, genieutils-py, halfon, ugc.aoe2.rocks'] for i, (_, k) in enumerate(L, 1))
    print(len(L), 'lessons; longest', max(sum(map(len, t)) for t, _ in L), dict(collections.Counter(k for _, k in L)))
