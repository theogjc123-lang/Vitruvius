"""Whole civilizations rebuilt from one wish: a new unit, a new technology, a new bonus and a weakness, in one script that builds both mod folders. Writes next_class/rebuilt_v1.jsonl and its _sources.csv.
Run with the Python that has genieutils-py: python3 scripts/rebuilt_lessons.py
Each script is run in an empty folder with a stand-in data file and a small text file; then the folders are read, the game is played through the ages and the technology researched.
Sources: as in tech_lessons, unit_lessons and bonus_lessons; what each civilization has: aoe2techtree."""
import collections, contextlib, copy, csv, io, json, os, random, re, tempfile
from pathlib import Path
from unittest import mock
from genieutils.datfile import DatFile
import bonus_lessons as B, dat_stage as S, tech_lessons as T, unit_lessons as U
ROOT = Path(__file__).resolve().parent.parent
# description text of each civilization, and a technology it has and can lose (aoe2techtree)
CIV = {'Saracens': (120158, 377, 'Siege Engineers'), 'Romans': (120192, 51, 'Architecture'), 'Franks': (120151, 377, 'Siege Engineers'), 'Britons': (120150, 380, 'Heated Shot'), 'Goths': (120152, 219, 'Ring Archer Armor'), 'Teutons': (120153, 380, 'Heated Shot'), 'Japanese': (120154, 436, 'Parthian Tactics'), 'Chinese': (120155, 51, 'Architecture'), 'Byzantines': (120156, 379, 'Hoardings'), 'Persians': (120157, 219, 'Ring Archer Armor'), 'Turks': (120159, 51, 'Architecture'), 'Vikings': (120160, 377, 'Siege Engineers'), 'Mongols': (120161, 379, 'Hoardings'), 'Celts': (120162, 380, 'Heated Shot'), 'Huns': (120166, 602, 'Arson'), 'Spanish': (120163, 219, 'Ring Archer Armor'), 'Slavs': (120172, 377, 'Siege Engineers'), 'Magyars': (120171, 380, 'Heated Shot'), 'Malians': (120175, 51, 'Architecture'), 'Ethiopians': (120174, 377, 'Siege Engineers'), 'Aztecs': (120164, 608, 'Arrowslits'), 'Mayans': (120165, 51, 'Architecture'), 'Koreans': (120167, 608, 'Arrowslits'), 'Italians': (120168, 51, 'Architecture')}
first = lambda rows, c: next(r for r in rows if r[0] == c)
def joined(d, t):
    """The commands of the technology, and the same for the new unit if its model is among those who gain"""
    code = T.lines(t[2])[0]; seen = []
    for l in list(code):
        m = re.match(r'(    EffectCommand\(\d+, )(\d+)(, .*?\),)\s+# [^:]+: (.*)', l)
        if int(m[2]) == d[2]: seen.append((m[1] + 'new_id' + m[3]).ljust(52) + f'# {d[1]}: {m[4]}')
    return code + seen, bool(seen)
def script(c):
    d, t, b = first(U.D, c), first(T.T, c), first(B.D, c); helpn, weak, wname = CIV[c]; own = S.OWN[c]; ot = S.TECHS[own]; k = d[-1]; st = B.differ(b[2]); ages = [a for a, _ in st if a]; C = list(t[5].items()); q = lambda s: repr(s)
    costs = '\n'.join([f'    ResearchResourceCost({g.upper()}, {v}, 1),' for g, v in C] + ['    ResearchResourceCost(-1, -1, 0),'] * (3 - len(C))); cmd = '\n'.join(joined(d, t)[0]); wishes = '; '.join(f'{", ".join(T.name(i) for i in ids)}: {say}' for ids, say in T.lines(t[2])[1]); bon = ''
    for a, ops in st:
        if a is None: bon += f"\ndat.effects[civ.tech_tree_id].effect_commands += [\n{B.cmds(ops, '    ')}\n]\n"
    if ages:
        bon += '''
pattern = next(t for t in dat.techs if t.civ > 0 and t.name.startswith('C-Bonus') and not t.full_tech_mode and all(p.location_id <= 0 for p in t.research_locations))

def bonus(age, commands):
    """An unseen technology that comes by itself with its age, as the game's own bonuses do"""
    dat.effects.append(Effect('C-Bonus, ' + CIV, commands))
    tech = copy.deepcopy(pattern)
    tech.name, tech.civ, tech.effect_id = 'C-Bonus, ' + CIV, owner, len(dat.effects) - 1
    tech.required_techs, tech.required_tech_count = (age, -1, -1, -1, -1, -1), 1
    dat.techs.append(tech)
'''
        for a, ops in st:
            if a: bon += f"\nbonus({T.AGE[a]}, [                              # {a}\n{B.cmds(ops, '    ')}\n])\n"
    return f'''import copy, json, re
from pathlib import Path
from genieutils.datfile import DatFile
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost
from genieutils.unit import AttackOrArmor

CIV = '{c}'
FOOD, WOOD, STONE, GOLD = range(4)
dat = DatFile.parse('empires2_x2_p1.dat')
game_texts = Path('key-value-strings-utf8.txt').read_text(encoding='utf-8-sig')
owner = dat.techs[{own}].civ           # {ot['localised_name'] or ot['internal_name']} belongs to the {c}, so this is their number
civ = dat.civs[owner]
new_texts = {{}}

# ---------- helpers ----------
used = {{int(n) for n in re.findall(r'^(\\d+) ', game_texts, re.M)}}

def free_text(number):
    """The first number from here on whose four texts are all free: name, button, tree, long description"""
    while any(number + more in used for more in (0, 1000, 10000, 21000)):
        number += 1
    used.update(number + more for more in (0, 1000, 10000, 21000))
    return number

def free_button(building):
    taken = {{p.button_id for t in dat.techs if t.civ in (-1, owner) for p in t.research_locations if p.location_id == building}}
    taken |= {{p.button_id for u in civ.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == building}}
    return next(b for b in range(1, 16) if b not in taken)

def put(rows, kind, amount):
    row = next((r for r in rows if r.class_ == kind), None)
    if row is None:
        rows.append(AttackOrArmor(kind, amount))
    else:
        row.amount = amount

# ---------- 1. the new unit: {d[1]} ----------
BASE, BUILDING = {d[2]}, {T.PLACE[d[3]]}                  # {T.name(d[2])}; {d[3]}
COST = {{{", ".join(f"{g.upper()}: {v}" for g, v in k["cost"].items())}}}
new_id, button, text = len(civ.units), free_button(BUILDING), free_text(5900)
for number, people in enumerate(dat.civs):
    unit = copy.deepcopy(people.units[BASE])
    people.units.append(unit)               # all must have it, only one may train it
    if unit is None:
        continue
    unit.id = unit.copy_id = unit.base_id = new_id
    unit.name, unit.enabled = {q(d[1])}, int(number == owner)
{U.body(d)}
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = BUILDING, button, {k.get("train", U.was(d[2], "train"))}
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = text, text + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = text + 100000, text + 150000
new_texts[text] = {q(d[1])}
new_texts[text + 1000] = new_texts[text + 10000] = {q('Create ' + d[1])}
new_texts[text + 21000] = {q(f"Create <b>{d[1]}</b> (<cost>)<br>" + chr(92) + f"n{d[4][0].upper() + d[4][1:]}.<br>" + chr(92) + "n<hp> <attack> <armor> <piercearmor> <range>")}

# ---------- 2. the new technology: {t[1]} ----------
BUILDING = {T.PLACE[t[4]]}                              # {t[4]}
dat.effects.append(Effect({q(t[1])}, [
{cmd}
]))
tech, text = copy.deepcopy(dat.techs[{own}]), free_text(7900)
tech.name, tech.effect_id = {q(t[1])}, len(dat.effects) - 1
tech.required_techs, tech.required_tech_count = ({T.AGE[t[3]]}, -1, -1, -1, -1, -1), 1       # {t[3]}
tech.resource_costs = (
{costs}
)
tech.research_locations = [ResearchLocation(BUILDING, {t[6]}, free_button(BUILDING), 0)]
tech.language_dll_name, tech.language_dll_description = text, text + 1000
tech.language_dll_help, tech.language_dll_tech_tree = text + 100000, text + 150000
dat.techs.append(tech)
new_texts[text] = {q(t[1])}
new_texts[text + 1000] = {q('Research ' + t[1])}
new_texts[text + 21000] = {q(f"Research <b>{t[1]}</b> (<cost>)<br>" + chr(92) + f"n{wishes}")}
new_texts[text + 10000] = {q(f"{t[1]}: {wishes}")}

# ---------- 3. the new bonus: {b[1]} ----------{bon}
# ---------- 4. the price of it all: no {wname} any more ----------
dat.effects[civ.tech_tree_id].effect_commands.append(EffectCommand(102, -1, -1, -1, {float(weak)}))

# ---------- 5. the description that players read ----------
old = re.search(r'^{helpn} "(.*)"', game_texts, re.M)
if old:
    new_texts[{helpn}] = old.group(1) + {q("<br>" + chr(92) + "n<b>New:</b><br>" + chr(92) + f"n• {d[1]} ({d[3]})<br>" + chr(92) + f"n• {t[1]} ({t[4]})<br>" + chr(92) + f"n• {b[1][0].upper() + b[1][1:]}<br>" + chr(92) + f"n• No {wname}")}

# ---------- 6. two mod folders ----------
def folder(title, about):
    place = Path(title)
    place.mkdir(exist_ok=True)
    (place / 'info.json').write_text(json.dumps({{'Author': 'You', 'CacheStatus': 0, 'Description': about, 'Title': title}}, indent=4), encoding='utf-8')
    return place

data = folder(CIV + ' Reborn - data', 'New unit, technology and bonus for the ' + CIV) / 'resources/_common/dat'
data.mkdir(parents=True, exist_ok=True)
dat.save(str(data / 'empires2_x2_p1.dat'))
words = folder(CIV + ' Reborn - texts', 'The texts for ' + CIV + ' Reborn - data') / 'resources/en/strings/key-value'
words.mkdir(parents=True, exist_ok=True)
(words / 'key-value-modded-strings-utf8.txt').write_text(''.join(f'{{n}} "{{t}}"\\n' for n, t in sorted(new_texts.items())), encoding='utf-8')
print('Done. New unit:', new_id, '- new technology:', dat.techs.index(tech))
'''
def prove(c, code, scale=1):
    d, t, b = first(U.D, c), first(T.T, c), first(B.D, c); helpn, weak, _ = CIV[c]; ids = {d[2], 4, 38, 74, 83, 109} | set(T.ids_of(t[2])) | {i for _, o in b[2] for w, *_ in o for i in T.LINE[w]}; dat = S.stand_in(U.pair(c), sorted(ids)); S.with_bonuses(dat); a = copy.deepcopy(dat); S.RULES.clear(); here = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            Path('key-value-strings-utf8.txt').write_text(f'5900 "taken"\n28900 "taken"\n{helpn} "The {c}<br>\\nOld"\n', encoding='utf-8')
            with mock.patch.object(DatFile, 'parse', lambda path: dat), mock.patch.object(DatFile, 'save', lambda self, path: Path(path).write_text('dat')), contextlib.redirect_stdout(io.StringIO()) as said: exec(compile(code, c, 'exec'), {})
            files = sorted(str(p) for p in Path('.').rglob('*') if p.is_file()); text = Path(f'{c} Reborn - texts/resources/en/strings/key-value/key-value-modded-strings-utf8.txt').read_text(encoding='utf-8'); infos = [json.loads(Path(f).read_text()) for f in files if f.endswith('info.json')]
        finally: os.chdir(here)
    S.survives(dat); assert len(files) == 5 and {i['Title'] for i in infos} == {f'{c} Reborn - data', f'{c} Reborn - texts'}; got = dict(re.findall(r'^(\d+) "(.*)"$', text, re.M)); u = dat.civs[2].units[-1]; x = next(z for z in dat.techs if z.name == t[1]); n = u.id
    assert n == len(a.civs[0].units) and dat.civs[1].units[-1].enabled == 0 and u.enabled == 1 and u.language_dll_name == 5901 and x.language_dll_name == 7901 and len(got) == 9
    for o, k in ((u, 21000), (x, 21000)): assert got[str(o.language_dll_name)] in (d[1], t[1]) and '<cost>' in got[str(o.language_dll_name + k)] and o.language_dll_help == o.language_dll_name + 100000
    assert got[str(helpn)].startswith(f'The {c}<br>\\nOld<br>\\n<b>New:') and d[1] in got[str(helpn)]; p, q = x.research_locations[0], u.creatable.train_locations[0]; assert (p.location_id, p.button_id) != (q.unit_id, q.button_id)
    S.play(a); S.play(dat)
    assert [(r[0], r[4]) for r in S.RULES[id(dat.civs[2])]] == [(102, float(weak))] and id(dat.civs[1]) not in S.RULES and all(T.values(a.civs[1].units[i]) == T.values(dat.civs[1].units[i]) for i in ids)
    try: S.research(dat, 1, dat.techs.index(x)); raise AssertionError('wrong civilization')
    except PermissionError: pass
    before = T.values(u); S.research(dat, 2, dat.techs.index(x)); assert all(T.values(a.civs[2].units[i]) != T.values(dat.civs[2].units[i]) for i in T.ids_of(t[2])) and (T.values(u) != before) == joined(d, t)[1]
def prove_bonus(c, code):
    """The bonus part once more by itself, through all the ages"""
    b = first(B.D, c); B.prove(b, B.script(b)); ids = [i for _, o in b[2] for w, *_ in o for i in T.LINE[w]]
    for l in '\n'.join(B.cmds(o, '    ') for _, o in B.differ(b[2])).split('\n'): assert l in code, l
def plan(c):
    d, t, b = first(U.D, c), first(T.T, c), first(B.D, c); w = '; '.join(f'{", ".join(T.name(i) for i in ids)} {say}' for ids, say in T.lines(t[2])[1])
    return f'''| | | |
|---|---|---|
| Unit | **{d[1]}**, {d[3]} | {d[5]} |
| Technology | **{t[1]}**, {t[4]}, {t[3]} | {w}{"; the " + d[1] + " gains too" if joined(d, t)[1] else ""} |
| Bonus | for the {c} alone | {b[1]} |
| In return | | no {CIV[c][2]} any more |'''
NEED = '''**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.'''
def answer(c, code, lead): return f'''{lead}

{plan(c)}

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

{NEED}

```python
{code.strip()}
```

**What comes out**

```text
{c} Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
{c} Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the {T.name(first(U.D, c)[2])}, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*'''
VAGUE = ['redesign the {} for me', 'I want to rework the {}. New unit, new tech, new bonus, surprise me', 'Make the {} interesting again. A whole mod please.', 'Build me a data mod that gives the {} a new identity.', 'the {} are boring, can you remake them completely', 'I want a mod called {} Reborn. You decide what is in it.']
LEADS = ['With pleasure. You leave the choice to me, so here is my plan, and every line of it can be changed.', 'A noble task. This is what I propose, and what it costs them.', 'Gladly. Whoever receives three gifts must give something back, so I also take one thing away.']
def rows():
    out = []; rng = random.Random(4)
    for n, c in enumerate(CIV):
        code = script(c); prove(c, code); prove_bonus(c, code); d, t, b = first(U.D, c), first(T.T, c), first(B.D, c); q = VAGUE[n % 6].format(c); full = answer(c, code, LEADS[n % 3]); kind = n % 4
        out.append(([q, full], 'a civilization rebuilt'))
        asked = f'I want a complete data mod for the {c}: a new unit "{d[1]}" ({d[5]}), a technology "{t[1]}" ({t[8]}), and the bonus that {b[1]}. They should lose {CIV[c][2]} for it.'; full2 = answer(c, code, 'You know what you want, and that makes my work light. In short:')
        if kind == 0:
            old, hp = re.search(r'    unit\.hit_points = (\d+)\n', code) or [None, None], None
            costs = d[-1]['cost']; more = {g: int(round(v * 1.2 / 5) * 5) for g, v in costs.items()}; a0 = 'COST = {' + ', '.join(f'{g.upper()}: {v}' for g, v in costs.items()) + '}'; a1 = 'COST = {' + ', '.join(f'{g.upper()}: {v}' for g, v in more.items()) + '}'; assert code.count(a0) == 1; prove(c, code.replace(a0, a1)); out.append(([asked, full2, f'We tried it. The {d[1]} is too good for his price.', f'Then let him pay for it before we make him weaker: it is the gentler cure, and you still keep the unit you wanted. One line in part 1:\n\n```python\n{a1}\n```\n\nThat is about a fifth more. Run `build.py` again. It always starts from the untouched data file beside it and replaces both folders, so nothing is added twice.\n\nIf he is still too good, take the number that wins his fights and lower it a little. Change only one thing at a time, or you will not know which one helped.'], 'rebuilt, then balanced'))
        elif kind == 1: out.append(([asked, full2, 'How do I give this mod to my friends?', f'Publish both folders; everyone who plays needs the data mod, and the texts so that he can read it.\n\n1. Move both into `mods/local` and play a round yourself.\n2. Open the Mod centre in the game and go to **My mods**. Your local mods are listed there.\n3. Choose `{c} Reborn - data` and press **Publish Mod**. You must be signed in with your Xbox Live account.\n4. Do the same with `{c} Reborn - texts`, and name each in the description of the other.\n\nYour friends subscribe to both and switch them on. After an update of the game mods are switched off by themselves. Then run `build.py` again with the new files of the game, and use **Update Mod**.'], 'rebuilt, then published'))
        elif kind == 2:
            w = f"dat.effects[civ.tech_tree_id].effect_commands.append(EffectCommand(102, -1, -1, -1, {float(CIV[c][1])}))\n"; c2 = code.replace(w, '').replace(f'n• No {CIV[c][2]}', 'n'); assert code.count(w) == 1
            try: prove(c, c2); raise SystemExit('the weakness was not taken out')
            except KeyError: pass
            out.append(([asked, full2, f'Hmm, let them keep {CIV[c][2]} after all.', f'As you wish. Take out part 4, this line:\n\n```python\n{w.strip()}\n```\n\nIn part 5 also remove the piece at the end that says `No {CIV[c][2]}`, or the description will lie.\n\nThen they have received three gifts and given nothing. Against friends that is pleasant for one of you. If the others complain, make the bonus smaller.'], 'rebuilt, then changed'))
        else: out.append(([asked, full2], 'a civilization rebuilt'))
    return out
if __name__ == '__main__':
    R = rows(); random.Random(2).shuffle(R); assert len({t[0] for t, _ in R}) == len(R)
    (ROOT / 'next_class/rebuilt_v1.jsonl').write_text(''.join(json.dumps({'contents': [{'role': 'model' if i % 2 else 'user', 'parts': [{'text': x}]} for i, x in enumerate(t)]}, ensure_ascii=False) + '\n' for t, _ in R), encoding='utf-8')
    with (ROOT / 'next_class/rebuilt_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'kind', 'source']); w.writerows([i, k, 'our own; auto-mods, genieutils-py, Advanced Genie Editor, openage, aoe2techtree, halfon, ugc.aoe2.rocks'] for i, (_, k) in enumerate(R, 1))
    print(len(R), 'lessons; longest', max(sum(map(len, t)) for t, _ in R), dict(collections.Counter(k for _, k in R)))
