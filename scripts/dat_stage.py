"""A small stand-in for the game's data file, and the researching of technologies in it.   from dat_stage import stand_in, research
We have no empires2_x2_p1.dat here. The stand-in is made of genieutils-py's own classes (pip install genieutils-py), with the real numbers, names and costs of units and technologies from knowledge/units. Graphics and the like are empty. Places of civilizations are our own: a script must not rely on them, and ours do not.
Effect types and the packing of attack and armour follow Advanced Genie Editor."""
import copy, csv, dataclasses, json, types, typing
from pathlib import Path
from genieutils import civ, datfile, effect, tech, unit, unitheaders
from genieutils.common import ByteHandler
from genieutils.versions import Version
ROOT = Path(__file__).resolve().parent.parent
UNITS = {int(r['id']): r for r in csv.DictReader((ROOT / 'knowledge/units/halfon_de_units.csv').open(encoding='utf-8'))}
TECHS = {int(r['id']): r for r in csv.DictReader((ROOT / 'knowledge/units/halfon_de_techs.csv').open(encoding='utf-8'))}
REAL = {int(k): v for k, v in json.loads((ROOT / 'knowledge/game/data.json').read_text(encoding='utf-8'))['data']['units'].items()}
GOODS = {'food': 0, 'wood': 1, 'stone': 2, 'gold': 3}
# the first own technology of each civilization, from the tech tree project (data.json)
OWN = {'Armenians': 922, 'Aztecs': 460, 'Bengalis': 833, 'Berbers': 578, 'Bohemians': 784, 'Britons': 3, 'Bulgarians': 685, 'Burgundians': 754, 'Burmese': 627, 'Byzantines': 464, 'Celts': 482, 'Chinese': 462, 'Cumans': 689, 'Dravidians': 831, 'Ethiopians': 574, 'Franks': 83, 'Georgians': 923, 'Goths': 16, 'Gurjaras': 835, 'Hindustanis': 506, 'Huns': 483, 'Incas': 516, 'Italians': 499, 'Japanese': 484, 'Khmer': 622, 'Koreans': 486, 'Lithuanians': 691, 'Magyars': 514, 'Malay': 624, 'Malians': 576, 'Mayans': 485, 'Mongols': 487, 'Persians': 488, 'Poles': 782, 'Portuguese': 572, 'Romans': 883, 'Saracens': 28, 'Sicilians': 756, 'Slavs': 455, 'Spanish': 492, 'Tatars': 687, 'Teutons': 489, 'Turks': 491, 'Vietnamese': 628, 'Vikings': 463}


def make(c):
    hints = typing.get_type_hints(c); out = {}
    for f in dataclasses.fields(c):
        h = hints[f.name]
        if typing.get_origin(h) in (types.UnionType, typing.Union): h = next(x for x in typing.get_args(h) if x is not type(None))
        o = typing.get_origin(h) or h
        out[f.name] = tuple(make(x) if dataclasses.is_dataclass(x) else x() for x in typing.get_args(h)) if o is tuple else make(o) if dataclasses.is_dataclass(o) else o() if o in (int, float, str, list, tuple) else None
    return c(**out)


def stand_in(civs=('Saracens', 'Franks'), ids=()):
    dat = make(datfile.DatFile); dat.version = 'VER 8.8'; names = ['Gaia', *civs]; size = max(UNITS) + 1
    def row():
        out = [None] * size
        for i in ids:
            r = UNITS[i]; u = make(unit.Unit); u.id, u.name, u.class_, u.type, u.hit_points, u.line_of_sight, u.speed = i, r['internal_name'], int(r['class']), int(r['type']), int(r['hit_points']), float(r['line_of_sight']), 1.0; u.enabled = 1
            u.type_50.attacks = [unit.AttackOrArmor(4, int(r['attack'] or 0))]; u.type_50.armours = [unit.AttackOrArmor(4, int(r['melee_armor'] or 0)), unit.AttackOrArmor(3, int(r['pierce_armor'] or 0))]; u.type_50.max_range, u.type_50.reload_time = 4.0, 2.0
            u.creatable.resource_costs = tuple((unit.ResourceCost(GOODS[k], int(float(r[k] or 0)), 1) if float(r[k] or 0) else unit.ResourceCost(-1, 0, 0)) for k in sorted(GOODS, key=lambda k: -float(r[k] or 0))[:3]); u.creatable.train_locations = [unit.TrainLocation(30, 82, 1, 0)]; u.bird.work_rate = 1.0
            u.creatable.resource_costs = tuple(c if c.type >= 0 else unit.ResourceCost(4, 1, 0) for c in u.creatable.resource_costs); u.copy_id = u.base_id = i; u.icon_id = i; u.standing_graphic = (10 * i, -1); u.dying_graphic = 10 * i + 1; u.dead_fish.walking_graphic = 10 * i + 2; u.type_50.attack_graphic = 10 * i + 3; u.dead_unit_id = -1
            if (x := REAL.get(i)):
                u.type_50.attacks = [unit.AttackOrArmor(a['Class'], a['Amount']) for a in x['Attacks']]; u.type_50.armours = [unit.AttackOrArmor(a['Class'], a['Amount']) for a in x['Armours']]; u.speed, u.type_50.max_range, u.type_50.reload_time = float(x['Speed']), float(x['Range']), float(x['ReloadTime']); u.creatable.train_locations[0].train_time = x['TrainTime']
            out[i] = u
        return out
    dat.civs = [civ.Civ(1, n, 0, 0, [0.0] * 500, 0, row()) for n in names]; dat.unit_headers = [unitheaders.UnitHeaders(1, []) for _ in range(size)]; empty = tech.ResearchResourceCost(-1, -1, 0)
    for i in range(max(TECHS) + 1):
        r = TECHS.get(i); dat.effects.append(effect.Effect(r['internal_name'] if r else '', [])); costs = [tech.ResearchResourceCost(GOODS[k], int(r[k]), 1) for k in GOODS if r and int(r[k] or 0)][:3]; own = next((names.index(c) for c, t in OWN.items() if t == i and c in names), -1)
        dat.techs.append(tech.Tech((102, -1, -1, -1, -1, -1), tuple(costs + [empty] * (3 - len(costs))), 1, own, 0, 7000 + i, 8000 + i, i, 0, 33, 107000 + i, 157000 + i, r['internal_name'] if r else '', 0, [tech.ResearchLocation(82, 40, 7, 0) if own > 0 else tech.ResearchLocation(0, 40, 0, 0)]))
    return dat


def unpack(d): a = abs(int(d)); return a >> 8, (a & 255) * (1 if d >= 0 else -1)
def spot(u, attribute, d):
    """(read, write) for an attribute of a unit; for attack and armour the class is inside d"""
    if attribute in (8, 9):
        k, _ = unpack(d); rows = u.type_50.armours if attribute == 8 else u.type_50.attacks; r = next((x for x in rows if x.class_ == k), None)
        if r is None: r = unit.AttackOrArmor(k, 0); rows.append(r)
        return lambda: r.amount, lambda v: setattr(r, 'amount', round(v))
    if attribute in (103, 104, 105, 106):
        r = next((x for x in u.creatable.resource_costs if x.type == {103: 0, 104: 1, 105: 3, 106: 2}[attribute]), None); return (lambda: r.amount if r else 0), (lambda v: setattr(r, 'amount', round(v)) if r else None)
    o, n = {0: (u, 'hit_points'), 1: (u, 'line_of_sight'), 2: (u, 'garrison_capacity'), 5: (u, 'speed'), 10: (u.type_50, 'reload_time'), 12: (u.type_50, 'max_range'), 13: (u.bird, 'work_rate'), 14: (u, 'resource_capacity'), 20: (u.type_50, 'min_range'), 22: (u.type_50, 'blast_width'), 109: (None, 'regeneration')}[attribute]
    if o is None: box = u.__dict__ if hasattr(u, '__dict__') else EXTRA.setdefault(id(u), {}); return lambda: box.get(n, 0), lambda v: box.__setitem__(n, v)
    if attribute == 101: return None
    return lambda: getattr(o, n), lambda v: setattr(o, n, round(v) if n in ('hit_points', 'garrison_capacity', 'resource_capacity') else v)
EXTRA = {}


def research(dat, civ_number, tech_number, done=(101, 102, 103)):
    """Applies a technology for one civilization. Refuses what that civilization could not research."""
    t = dat.techs[tech_number]; c = dat.civs[civ_number]
    if t.civ not in (-1, civ_number): raise PermissionError('belongs to another civilization')
    if sum(r in done for r in t.required_techs if r != -1) < t.required_tech_count: raise PermissionError('something must be researched first')
    if not any(p.location_id >= 0 for p in t.research_locations): raise PermissionError('no building offers it')
    if t.effect_id != -1: apply(dat, c, dat.effects[t.effect_id])
def apply(dat, c, e):
    for k in e.effect_commands:
        if k.type in (0, 4, 5, 10, 14, 15):
            for who in ([c] if k.type < 10 else dat.civs[1:]):
                for u in who.units:
                    if u is None or not (u.id == k.a if k.b == -1 else u.class_ == k.b): continue
                    get, put = spot(u, k.c, k.d); v = unpack(k.d)[1] if k.c in (8, 9) else k.d; put({0: v, 4: get() + v, 5: get() * v}[k.type % 10])
            continue
        if k.type in (101, 102, 103): RULES.setdefault(id(c), []).append((k.type, int(k.a), int(k.b), int(k.c), k.d)); continue
        if k.type not in (1, 2, 3, 6, 11, 12, 13, 16): raise NotImplementedError(k.type)
        for who in ([c] if k.type < 10 else dat.civs[1:]):        # every civilization here is an ally
            if k.type % 10 == 1: who.resources[k.a] = k.d if k.b == 0 else who.resources[k.a] + k.d
            elif k.type % 10 == 6: who.resources[k.a] *= k.d
            elif k.type % 10 == 2: who.units[k.a].enabled = k.b
            else: who.units[k.a] = copy.deepcopy(who.units[k.b])


def survives(dat):
    """What we add can be written and read back"""
    for x, cls in [(t, tech.Tech) for t in dat.techs[-3:]] + [(e, effect.Effect) for e in dat.effects[-3:]]:
        v = Version(dat.version); once = x.to_bytes(v); h = ByteHandler(memoryview(once)); h.version = v; y = cls.from_bytes(h); assert y.to_bytes(v) == once and (cls is effect.Effect or y == x), x
        if cls is effect.Effect: assert all((p.type, p.a, p.b, p.c) == (q.type, q.a, q.b, q.c) and abs(p.d - q.d) < 1e-4 for p, q in zip(x.effect_commands, y.effect_commands)), x
RULES = {}        # what a civilization has changed about technologies: id(civ) -> [(101 cost, 102 away, 103 time ...)]


def with_bonuses(dat):
    """Gives each civilization of the stand-in the three places where bonuses live: its own effect for the start, a team bonus, and one unseen technology "C-Bonus", as in the game"""
    for n, c in enumerate(dat.civs):
        c.tech_tree_id = len(dat.effects); dat.effects.append(effect.Effect(c.name + ' Tech Tree', [])); c.team_bonus_id = len(dat.effects); dat.effects.append(effect.Effect(c.name + ' Team Bonus', []))
    for i, t in enumerate(dat.techs):
        if t.name.startswith('C-Bonus'): t.civ, t.full_tech_mode, t.required_techs, t.required_tech_count, t.research_locations = 1, 0, (101, -1, -1, -1, -1, -1), 1, [tech.ResearchLocation(-1, 0, 0, 0)]
def play(dat, ages=(), allies=()):
    """The start of a game and the ages that follow, for all civilizations. Team bonuses reach the civilization itself and its allies (pairs of numbers)."""
    for n, c in enumerate(dat.civs):
        if not n: continue
        apply(dat, c, dat.effects[c.tech_tree_id])
        for m, o in enumerate(dat.civs):
            if m and (m == n or (m, n) in allies or (n, m) in allies): apply(dat, c, dat.effects[o.team_bonus_id])
    done = set(); used = set()
    for a in (None, *ages):
        done.add(a)
        for i, t in enumerate(dat.techs):
            if t.civ > 0 and i not in used and t.effect_id >= 0 and all(p.location_id < 0 for p in t.research_locations) and t.required_tech_count and sum(r in done for r in t.required_techs if r != -1) >= t.required_tech_count: used.add(i); apply(dat, dat.civs[t.civ], dat.effects[t.effect_id])
