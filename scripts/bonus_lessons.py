"""Civilization bonuses as a data mod. Writes next_class/bonus_v1.jsonl and its _sources.csv.
Run with the Python that has genieutils-py: python3 scripts/bonus_lessons.py
Each script is run on scripts/dat_stage.py, then a game is played there through the ages, and we look who got what.
Sources: the 350 unseen technologies "C-Bonus" in the game's own list (halfon), openage (which technologies are passive bonuses; the team bonus), Advanced Genie Editor (effect types, 101-103 only at the start), aoe2techtree (real bonuses, number of a civilization's description), auto-mods. All words our own."""
import collections, contextlib, copy, csv, io, json, random
from pathlib import Path
from unittest import mock
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand
import dat_stage as S
from tech_lessons import LINE, AGE, LIMIT, lines, name, values, packed, KLASS, ATTR
from unit_lessons import pair
ROOT = Path(__file__).resolve().parent.parent
TREE = json.loads((ROOT / 'knowledge/game/data.json').read_text(encoding='utf-8'))
HELP = {'Saracens': 120158, 'Franks': 120151, 'Goths': 120152}
def run(code, civs, ids, prepare=None):
    dat = S.stand_in(civs, sorted(set(ids) | {83, 109})); S.with_bonuses(dat); prepare and prepare(dat); before = copy.deepcopy(dat); saved = []; said = io.StringIO()
    with mock.patch.object(DatFile, 'parse', lambda path: dat), mock.patch.object(DatFile, 'save', lambda self, path: saved.append(path)), contextlib.redirect_stdout(said): exec(compile(code, 'lesson', 'exec'), {})
    assert saved == ['changed.dat'] or 'dat.save' not in code; S.survives(dat); return before, dat, said.getvalue()
C2 = (101, 102, 103)
# civilization, what, steps [(age or None, ops)]
M = lambda f, *who: [(w, g, 'x', f) for w in who for g in GOODS_OF[w]]
GOODS_OF = {w: [g.lower() for g, v in S.REAL[i[0]]['Cost'].items() if v] for w, i in LINE.items() if i[0] in S.REAL}
D = [
 ('Saracens', 'camels cost 10 percent less', [(None, M(.9, 'camel'))]),
 ('Saracens', 'Mamelukes cost 10 percent less in the Castle Age and 20 percent less in the Imperial Age', [('Castle Age', M(.9, 'mameluke')), ('Imperial Age', M(.8, 'mameluke'))]),
 ('Romans', 'the militia line has 5, then 10 more hit points in the Feudal and Castle Age', [('Feudal Age', [('militia', 'hp', '+', 5)]), ('Castle Age', [('militia', 'hp', '+', 10)])]),
 ('Romans', 'scorpions move 10 percent faster', [(None, [('scorpion', 'speed', 'x', 1.1)])]),
 ('Franks', 'Throwing Axemen have 5 more hit points from the Imperial Age on', [('Imperial Age', [('axeman', 'hp', '+', 5)])]),
 ('Britons', 'archers cost 10 percent less', [(None, M(.9, 'archer'))]),
 ('Britons', 'archers see one tile farther in the Feudal Age and two in the Castle Age', [('Feudal Age', [('archer', 'sight', '+', 1)]), ('Castle Age', [('archer', 'sight', '+', 2)])]),
 ('Goths', 'Huskarls are 5 percent faster', [(None, [('huskarl', 'speed', 'x', 1.05)])]),
 ('Teutons', 'knights have 1 more pierce armour from the Imperial Age on', [('Imperial Age', [('knight', 'armour', '+', 1, 3)])]),
 ('Japanese', 'the militia line moves 5 percent faster', [(None, [('militia', 'speed', 'x', 1.05)])]),
 ('Chinese', 'scorpions cost 15 percent less', [(None, M(.85, 'scorpion'))]),
 ('Byzantines', 'Cataphracts have 10, then 20 more hit points in the Castle and Imperial Age', [('Castle Age', [('cataphract', 'hp', '+', 10)]), ('Imperial Age', [('cataphract', 'hp', '+', 20)])]),
 ('Persians', 'War Elephants cost 10 percent less', [(None, M(.9, 'elephant'))]),
 ('Turks', 'Janissaries have 1 more melee armour in the Castle Age and 2 in the Imperial Age', [('Castle Age', [('janissary', 'armour', '+', 1, 4)]), ('Imperial Age', [('janissary', 'armour', '+', 2, 4)])]),
 ('Vikings', 'Berserks do 2 more damage to buildings', [(None, [('berserk', 'attack', '+', 2, 11)])]),
 ('Mongols', 'scouts cost 10 percent less', [(None, M(.9, 'scout'))]),
 ('Celts', 'rams have 10, then 20 percent more hit points in the Castle and Imperial Age', [('Castle Age', [('ram', 'hp', 'x', 1.1)]), ('Imperial Age', [('ram', 'hp', 'x', 1.2)])]),
 ('Huns', 'Cavalry Archers see 2 tiles farther', [(None, [('horse_archer', 'sight', '+', 2)])]),
 ('Spanish', 'Conquistadors reload 10 percent faster from the Imperial Age on', [('Imperial Age', [('conquistador', 'reload', 'x', .9)])]),
 ('Slavs', 'Boyars cost 10 percent less', [(None, M(.9, 'boyar'))]),
 ('Magyars', 'scouts do 1 more melee damage in the Feudal Age and 2 in the Castle Age', [('Feudal Age', [('scout', 'attack', '+', 1, 4)]), ('Castle Age', [('scout', 'attack', '+', 2, 4)])]),
 ('Malians', 'Gbetos have 1 more range', [(None, [('gbeto', 'range', '+', 1)])]),
 ('Ethiopians', 'skirmishers cost 15 percent less', [(None, M(.85, 'skirmisher'))]),
 ('Aztecs', 'Jaguar Warriors have 5 more hit points in the Castle Age and 15 in the Imperial Age', [('Castle Age', [('jaguar', 'hp', '+', 5)]), ('Imperial Age', [('jaguar', 'hp', '+', 15)])]),
 ('Mayans', 'eagles have 1 more pierce armour from the Imperial Age on', [('Imperial Age', [('eagle', 'armour', '+', 1, 3)])]),
 ('Koreans', 'mangonels cost 10 percent less', [(None, M(.9, 'mangonel'))]),
 ('Italians', 'Trade Carts are 10 percent faster', [(None, [('cart', 'speed', 'x', 1.1)])]),
]
def differ(steps):
    """What each step must add so that the whole is right: +5 then +10 in all means 5 and 5; x0.9 then x0.8 in all means 0.9 and 0.8889"""
    out = []; had = {}
    for age, ops in steps:
        L = []
        for w, at, op, v, *k in ops: key = (w, at, op, *k); p = had.get(key, 0 if op == '+' else 1); L.append((w, at, op, v - p if op == '+' else round(v / p, 4), *k)); had[key] = v
        out.append((age, L))
    return out
def cmds(ops, pad): return '\n'.join(pad + l.strip() for l in lines(ops)[0])
def script(d):
    civ, what, steps = d; own = S.OWN[civ]; ot = S.TECHS[own]; st = differ(steps); ages = [a for a, _ in st if a]; L = ['import copy\n' if ages else '', 'from genieutils.datfile import DatFile\nfrom genieutils.effect import ' + ('Effect, ' if ages else '') + "EffectCommand\n\ndat = DatFile.parse('empires2_x2_p1.dat')\n", f"owner = dat.techs[{own}].civ".ljust(36) + f"# {ot['localised_name'] or ot['internal_name']} belongs to the {civ}, so this is their number\n"]
    for a, ops in st:
        if a is None: L.append(f"\nstart = dat.effects[dat.civs[owner].tech_tree_id]      # what the {civ} get when the game begins\nstart.effect_commands += [\n{cmds(ops, '    ')}\n]\n")
    if ages:
        L.append(f'''
# one of the game's own bonuses serves as pattern: a technology of one civilization that no building offers
pattern = next(t for t in dat.techs if t.civ > 0 and t.name.startswith('C-Bonus') and not t.full_tech_mode and all(p.location_id <= 0 for p in t.research_locations))

def bonus(age, commands):
    dat.effects.append(Effect('C-Bonus, {civ}', commands))
    tech = copy.deepcopy(pattern)
    tech.name, tech.civ, tech.effect_id = 'C-Bonus, {civ}', owner, len(dat.effects) - 1
    tech.required_techs, tech.required_tech_count = (age, -1, -1, -1, -1, -1), 1
    dat.techs.append(tech)
''')
        for a, ops in st:
            if a: L.append(f"\nbonus({AGE[a]}, [{' ' * 30}# {a}\n{cmds(ops, '    ')}\n])\n")
    return ''.join(L) + "\ndat.save('changed.dat')\n"
def prove(d, code):
    civ, what, steps = d; ids = {i for _, o in steps for w, *_ in o for i in LINE[w]}; spare = {4, 38, 74} - ids; a, b, _ = run(code, pair(civ), ids | spare); ages = [x for x in C2]
    for upto in range(4):
        x, y = copy.deepcopy(a), copy.deepcopy(b); S.play(x, ages[:upto]); S.play(y, ages[:upto]); now = [(ag, o) for ag, o in steps if ag is None or AGE[ag] in ages[:upto]]; final = {}
        for _, o in now:
            for w, at, op, v, *k in o: final[(w, at, op, *k)] = v
        for (w, at, op, *k), v in final.items():
            for i in LINE[w]:
                p, n = (S.spot(z.civs[2].units[i], ATTR[at][0], packed(k[0], 0) if k else 0)[0]() for z in (x, y)); assert abs(n - (p + v if op == '+' else p * v)) <= (1.01 if at in ('hp', 'food', 'wood', 'gold', 'stone') else 1e-3), (civ, what, i, p, n, v)
        if not now: assert all(values(x.civs[2].units[i]) == values(y.civs[2].units[i]) for i in ids)
        assert all(values(x.civs[2].units[i]) == values(y.civs[2].units[i]) for i in spare) and all(values(x.civs[1].units[i]) == values(y.civs[1].units[i]) for i in ids | spare)
def about(civ): return f"\n\nThe players read the bonuses in the description of the civilization, which is a text of its own (number {HELP[civ]}). Change it in a second mod, in `key-value-modded-strings-utf8.txt`." if civ in HELP else '\n\nThe description of the civilization, which the players read, is a text in a file of its own. Change it too, in a second mod beside the data mod.'
def explain(d):
    civ, what, steps = d; st = differ(steps); ages = [a for a, _ in steps if a]; t = ''
    if ages and len(ages) > 1:
        op, whole, part = steps[1][1][0][2], steps[1][1][0][3], st[1][1][0][3]; t = f'\n\nMind the second step. The first one remains, so the second only adds the difference: {"+" + format(part, "g") + ", which makes " + format(whole, "g") + " in all" if op == "+" else format(part, "g") + ", because " + format(st[0][1][0][3], "g") + " x " + format(part, "g") + " = " + format(whole, "g")}. The game itself builds its rising bonuses from separate steps too.'
    return ('The effect `tech_tree_id` of a civilization is applied when the game begins. I add my commands at its end.' if not ages else 'The game keeps such bonuses as technologies that nobody sees: they belong to one civilization, stand in no building, and come by themselves when their age is reached. In its own list they are called "C-Bonus". I copy one of them, so that everything I do not understand stays as the game wants it.') + t
ASK = ['I want the {c} to get a new bonus: {w}.', 'New civ bonus for the {c}: {w}. Data mod, please.', 'How do I give the {c} this bonus in a data mod: {w}?']
def designs():
    out = []; rng = random.Random(3)
    for d in D:
        code = script(d); prove(d, code); civ, what, steps = d; out.append(([rng.choice(ASK).format(c=civ, w=what), f'{explain(d)}\n\n```python\n{code.strip()}\n```\n\nSave the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. Everyone in the game needs the mod.{about(civ)}\n\n{LIMIT}'], 'a new bonus'))
    return out


HEAD = "from genieutils.datfile import DatFile\nfrom genieutils.effect import EffectCommand\n\ndat = DatFile.parse('empires2_x2_p1.dat')\n"
def owner(civ): own = S.OWN[civ]; ot = S.TECHS[own]; return f"owner = dat.techs[{own}].civ".ljust(36) + f"# {ot['localised_name'] or ot['internal_name']} belongs to the {civ}\n"
TEAM = [('Saracens', 'camels see 2 tiles farther', [('camel', 'sight', '+', 2)]), ('Franks', 'the spearman line has 5 more hit points', [('spearman', 'hp', '+', 5)]), ('Goths', 'the militia line moves 5 percent faster', [('militia', 'speed', 'x', 1.05)]), ('Mongols', 'Cavalry Archers see 2 tiles farther', [('horse_archer', 'sight', '+', 2)]), ('Celts', 'rams are 10 percent faster', [('ram', 'speed', 'x', 1.1)]), ('Britons', 'skirmishers have 5 more hit points', [('skirmisher', 'hp', '+', 5)]), ('Slavs', 'monks have 5 more hit points', [('monk', 'hp', '+', 5)]), ('Turks', 'Bombard Cannons cost 5 percent less', M(.95, 'cannon'))]
FREE = [('Saracens', 22, 'Loom'), ('Romans', 67, 'Forging'), ('Franks', 39, 'Husbandry'), ('Huns', 435, 'Bloodlines'), ('Byzantines', 93, 'Ballistics'), ('Chinese', 47, 'Chemistry'), ('Vikings', 50, 'Masonry'), ('Japanese', 213, 'Wheelbarrow')]
def others():
    out = []; rng = random.Random(6)
    for civ, what, ops in TEAM:
        code = HEAD + owner(civ) + f"\nteam = dat.effects[dat.civs[owner].team_bonus_id]\nteam.effect_commands += [\n{cmds(ops, '    ')}\n]\n\ndat.save('changed.dat')\n"; ids = [i for w in {o[0] for o in ops} for i in LINE[w]]; a, b, _ = run(code, pair(civ), ids)
        for al in ((), ((1, 2),)):
            x, y = copy.deepcopy(a), copy.deepcopy(b); S.play(x, allies=al); S.play(y, allies=al); assert all(values(x.civs[2].units[i]) != values(y.civs[2].units[i]) for i in ids) and all((values(x.civs[1].units[i]) != values(y.civs[1].units[i])) == bool(al) for i in ids)
        out.append(([rng.choice([f'Add this to the team bonus of the {civ}: {what}.', f'data mod: {civ} team bonus, {what}', f'I want the allies of the {civ} to profit too: {what} as a team bonus.']), f'Each civilization names one effect as its team bonus, by the number in `team_bonus_id`. What stands in it reaches the {civ} and all their allies.\n\n```python\n{code.strip()}\n```\n\n`+=` keeps the old team bonus. If you want to **replace** it, write `=` instead, and look first at what you throw away.\n\nHere the usual command types are enough, 4 to add and 5 to multiply. The effect belongs to the whole team already.\n\n{LIMIT}'], 'a team bonus'))
    for civ, t, n in FREE:
        assert n.lower() in (S.TECHS[t]['localised_name'] or S.TECHS[t]['internal_name']).lower(), n; r = S.TECHS[t]; goods = [(g, i) for g, i in S.GOODS.items() if int(r[g] or 0)]; L = '\n'.join(f'    EffectCommand(101, {t}, {i}, 0, 0.0),'.ljust(44) + f'# {n}: {g} cost is set to 0' for g, i in goods) + '\n' + f'    EffectCommand(103, {t}, -1, 0, 0.0),'.ljust(44) + f'# {n}: time is set to 0'; code = HEAD + owner(civ) + f"\nstart = dat.effects[dat.civs[owner].tech_tree_id]\nstart.effect_commands += [\n{L}\n]\n\ndat.save('changed.dat')\n"; S.RULES.clear(); a, b, _ = run(code, pair(civ), [74]); S.play(b); got = S.RULES.get(id(b.civs[2]), []); assert {(x[0], x[2]) for x in got} == {(101, i) for _, i in goods} | {(103, -1)} and {x[1] for x in got} == {t} and id(b.civs[1]) not in S.RULES and b.techs[t] == a.techs[t]
        out.append(([rng.choice([f'{n} should be free and instant for the {civ}, but not for the others.', f'How do I make {n} free for the {civ} only? Data mod.']), f'Leave the technology itself alone, for it is the same for all. Change its price **for one civilization**, in the effect that is applied when the game begins:\n\n```python\n{code.strip()}\n```\n\n101 is for the price of a technology and 103 for its time. The third number of 101 is the good (0 food, 1 wood, 2 stone, 3 gold), and the 0 after it means "set". These two types belong into the effect for the beginning or the team bonus. The notes of Advanced Genie Editor say they do not work later in the game.\n\nI expect that one must still click on it, only it costs nothing and takes no time. {LIMIT}'], 'a free technology'))
        code = HEAD + owner(civ) + f"\nstart = dat.effects[dat.civs[owner].tech_tree_id]\nstart.effect_commands.append(EffectCommand(102, -1, -1, -1, {float(t)}))      # {n}\n\ndat.save('changed.dat')\n"; S.RULES.clear(); a, b, _ = run(code, pair(civ), [74]); S.play(b); assert [(x[0], x[4]) for x in S.RULES[id(b.civs[2])]] == [(102, float(t))] and id(b.civs[1]) not in S.RULES
        out.append(([rng.choice([f'Take {n} away from the {civ}.', f'The {civ} should not have {n} any more, to balance their new bonus.']), f'The technology tree of a civilization is for the most part a list of what it does **not** have. One more command of type 102 takes {n} away:\n\n```python\n{code.strip()}\n```\n\nHere the number of the technology stands in the last place, not in the first. If the {civ} have no {n} in your version anyway, nothing changes. The picture of the tree comes from `civTechTrees.json` and will still show it. {LIMIT}'], 'a technology taken away'))
    for civ in ('Saracens', 'Franks', 'Goths', 'Romans', 'Mayans', 'Teutons'):
        code = "from genieutils.datfile import DatFile\n\ndat = DatFile.parse('empires2_x2_p1.dat')\n" + owner(civ) + "\ndef show(effect):\n    for c in effect.effect_commands:\n        print('     ', c.type, c.a, c.b, c.c, c.d)\n\nfor number, tech in enumerate(dat.techs):\n    hidden = all(p.location_id <= 0 for p in tech.research_locations)\n    if tech.civ == owner and hidden and tech.effect_id >= 0:\n        print(number, tech.name, '| needs', [t for t in tech.required_techs if t >= 0])\n        show(dat.effects[tech.effect_id])\n\nprint('at the start:')\nshow(dat.effects[dat.civs[owner].tech_tree_id])\nprint('for the team:')\nshow(dat.effects[dat.civs[owner].team_bonus_id])\n"
        def prep(dat): dat.techs[29].civ = 2; dat.effects[29].effect_commands = [EffectCommand(4, 125, -1, 0, 5.0)]
        _, _, said = run(code, pair(civ), [125], prep); assert '29 C-Bonus, +5 monk HP | needs [101]' in said and '4 125 -1 0 5.0' in said and '30 C-Bonus' not in said
        out.append(([f'Where do I find the existing bonuses of the {civ} in the data file?', f'In three places: unseen technologies, the effect for the beginning, and the team bonus. This script only reads and changes nothing:\n\n```python\n{code.strip()}\n```\n\nThe five numbers of a command are: what is done, to which unit, to which class, which property, how much. So `4 125 -1 0 5.0` means: add, Monk, no class, hit points, 5. In the effect for the beginning expect a long list of 102, the technologies they lack.\n\nTo **change** a bonus, take its number from this list and change the last figure of the command. To **remove** it, set `dat.techs[number].effect_id = -1`. Never delete it from the list. {LIMIT}'], 'finding bonuses'))
    return out


good2 = script(D[1])
def faults():
    out = []; d = D[1]
    def bad(code):
        try: prove(d, code)
        except Exception: return
        raise AssertionError('this is no fault')
    prove(d, good2); part = '0.8889'; assert part in good2; bad(good2.replace(part, '0.8'))
    out.append((['My Mamelukes should cost 10 percent less in the Castle Age and 20 percent less in the Imperial Age. In the Imperial Age it is 28 percent!\n\n```python\nbonus(102, [EffectCommand(5, 282, -1, 103, 0.9)])\nbonus(103, [EffectCommand(5, 282, -1, 103, 0.8)])\n```', 'The first step remains when the second comes, and 0.9 x 0.8 = 0.72. The second must only add what is missing: 0.8 / 0.9 = 0.8889.\n\n```python\nbonus(102, [EffectCommand(5, 282, -1, 103, 0.9)])\nbonus(103, [EffectCommand(5, 282, -1, 103, 0.8889)])\n```\n\nThe same for gold (105), and for the Elite Mameluke, 556.'], 'a fault'))
    c = good2.replace("'C-Bonus, Saracens', owner, len", "'C-Bonus, Saracens', pattern.civ, len"); assert c != good2; bad(c); out.append((['I copied a C-Bonus and changed its effect, but another civilization gets my bonus and the Saracens get nothing.\n\n```python\ntech = copy.deepcopy(pattern)\ntech.effect_id = len(dat.effects) - 1\n```', 'The copy still belongs to the civilization whose bonus you took as a pattern. Give it its new owner:\n\n```python\ntech = copy.deepcopy(pattern)\ntech.civ = dat.techs[28].civ            # Bimaristan belongs to the Saracens\ntech.effect_id = len(dat.effects) - 1\n```'], 'a fault'))
    c = good2.replace('(age, -1, -1, -1, -1, -1), 1', '(age, -1, -1, -1, -1, -1), 2'); assert c != good2; bad(c); out.append((['My bonus for the Castle Age never comes.\n\n```python\ntech.required_techs = (102, -1, -1, -1, -1, -1)\ntech.required_tech_count = 2\n```', 'It waits for two finished technologies, and only one is named. The pattern probably needed two. Set the count as well:\n\n```python\ntech.required_techs = (102, -1, -1, -1, -1, -1)      # Castle Age\ntech.required_tech_count = 1\n```'], 'a fault'))
    out.append((['I set the tech cost with type 101 in a bonus for the Imperial Age, and nothing happens.', 'The notes of Advanced Genie Editor say that the types 101, 102 and 103 only work at the start of a game. They belong into the effect of the technology tree, `dat.civs[owner].tech_tree_id`, or into the team bonus.\n\nFor a later age choose something else, for example a cheaper unit or a faster building.'], 'a fault'))
    out.append((['I changed the HP of the unit in `dat.civs[x].units` directly instead of writing a bonus. Is that wrong?', 'No, for a bonus from the first minute it is even the simplest way. Each civilization has its own copy of every unit, so this changes the knights of one alone:\n\n```python\nknight = dat.civs[owner].units[38]\nknight.hit_points += 10\n```\n\nTwo differences. It cannot wait for an age. And who reads the bonuses later will not find it among them, so write it down somewhere.\n\nRemember the Cavalier (283) and the Paladin (569). They are units of their own.'], 'a fault'))
    return out


HAND = [
 ('How do civilization bonuses work in the data file?', 'There are three drawers:\n\n1. **For the beginning:** the effect whose number stands in `civ.tech_tree_id`. It is applied when the game begins. Here stands also what the civilization lacks.\n2. **For an age:** unseen technologies. They belong to one civilization, no building offers them, and they come by themselves when their age is reached. The game\'s own are called "C-Bonus", and there are about 350.\n3. **For the team:** the effect whose number stands in `civ.team_bonus_id`.\n\nAll three are made of the same commands as any technology. Who can write a technology can write a bonus.'),
 ('I want to give a civ a new bonus', 'Gladly. Three questions: **which civilization**, **what should be better**, and **from which age on**?\n\nIf you leave the second to me, I will look for something that fits them and that they do not have yet.'),
 ('Can I add a completely new civilization?', 'I cannot show you a way that I could vouch for. In the data file a civilization is an entry in `dat.civs` with its own copy of every unit. But the game also has to offer it in the menu, give it a name, an emblem, a technology tree and a language, and those live in other files. I have no reliable source for that.\n\nWhat works with the means I know: **rebuild an existing one**. Take a civilization you never play, give it new bonuses, a new unique unit, new technologies, and change its texts. To the player it is a new people.'),
 ('How big should a civ bonus be?', 'Look at real ones. The Franks have 20 percent more hit points on their riders from the Feudal Age on. Saracen camels have 25 percent more. The Goths pay 15 to 30 percent less for infantry, age by age.\n\nSo 5 percent is a courtesy, 10 to 20 percent is a bonus, and above 30 you should ask what you take away in return. A cheap way to balance it is to remove one technology.'),
 ('Can I give a civ a bonus without a data mod?', 'Yes, for a map or a scenario, and that is often the better way, for nobody has to install anything.\n\nIn XS you ask each player for his civilization and change only his units:\n\n```xs\nvoid main() {\n  for (p = 1; <= xsGetNumPlayers()) {\n    if (xsGetPlayerCivilization(p) == cSaracens) {\n      xsEffectAmount(cMulAttribute, 329, cHitpoints, 1.1, p);      // Camel Rider\n    }\n  }\n}\n```\n\nBut it holds only on this map. For all maps and games you need the data mod.'),
 ('Where do the bonuses in the civ description come from? They did not change with my mod.', 'They are only a text, and the game does not compare it with the data. You write it yourself, in `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`. For the Saracens it is number 120158, for the Franks 120151, for the Goths 120152.\n\nCopy the old text from `key-value-strings-utf8.txt`, change the line in question and leave the signs such as `<br>` as they are. Put it into a mod of its own, not into the data mod.'),
]
def rows():
    R = designs() + others() + faults() + [(list(h), 'by hand') for h in HAND]; seen = set()
    return [(t, k) for t, k in R if not (t[0] in seen or seen.add(t[0]))]
if __name__ == '__main__':
    R = rows(); random.Random(2).shuffle(R)
    (ROOT / 'next_class/bonus_v1.jsonl').write_text(''.join(json.dumps({'contents': [{'role': 'model' if i % 2 else 'user', 'parts': [{'text': x}]} for i, x in enumerate(t)]}, ensure_ascii=False) + '\n' for t, _ in R), encoding='utf-8')
    with (ROOT / 'next_class/bonus_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'kind', 'source']); w.writerows([i, k, 'our own; halfon, openage, Advanced Genie Editor, aoe2techtree, genieutils-py, auto-mods'] for i, (_, k) in enumerate(R, 1))
    print(len(R), 'lessons', dict(collections.Counter(k for _, k in R)))
