"""Lessons from Forest Nothing with exploding kings by hszemi: chains of dead units, and attack numbers before and after January 2022. Writes next_class/blast_v1.jsonl
python3 scripts/blast_lessons.py
The numbers of both ways are reckoned here. Source of the change: guide by Zetnus, January Update (2022); classes: knowledge/xs/constants.csv; the numbers in newer maps agree (262145 = 4 * 65536 + 1). Nothing was played."""
import collections, csv, io, contextlib, json, random, re, subprocess, sys, tempfile
from pathlib import Path
import check_rms
ROOT = Path(__file__).resolve().parent.parent; MAP = (ROOT / 'next_class/given_maps/Forest_Nothing_256x_Exploding_Kings.rms').read_text(encoding='utf-8')
ID = {r[0]: r[1] for r in csv.reader((ROOT / 'knowledge/rms/object_constants.csv').open(encoding='utf-8'))}
CLASS = {1: 'infantry', 2: 'capital ships', 3: 'pierce', 4: 'melee', 11: 'all buildings', 26: 'castles'}
con = (ROOT / 'knowledge/xs/constants.csv').read_text(encoding='utf-8')
for k, w in ((1, 'Infantry'), (2, 'CapitalShips'), (3, 'Pierce'), (4, 'Melee'), (11, 'AllBuildings'), (26, 'Castles')): assert f'cDamageClass{w},int,{k},' in con
lines = lambda who: [int(x) for x in re.findall(rf'^effect_amount ADD_ATTRIBUTE {who} ATTR_ATTACK (\d+)', MAP, flags=re.M)]
def total(who):
    c = collections.Counter()
    for v in lines(who): c[v // 256] += v % 256
    return c
SHIP, SAB = total('HEAVY_DEMOLITION_SHIP'), total('SABOTEUR'); assert set(SHIP) | set(SAB) <= set(CLASS) and {v % 256 for w in ('HEAVY_DEMOLITION_SHIP', 'SABOTEUR') for v in lines(w)} == {0, 250}
dead = dict(re.findall(r'SET_ATTRIBUTE (\w+) ATTR_DEAD_ID (\d+)', MAP)); num = {**ID, 'FARMDROP': '1195', 'FARMSTACK': '1194'}; back = {num[k]: k for k in ('KING', 'FARMDROP', 'DLC_GOAT', 'SABOTEUR', 'HEAVY_DEMOLITION_SHIP', 'FARMSTACK')}
chain = ['KING']
while chain[-1] in dead: chain.append(back[dead[chain[-1]]])
assert chain == ['KING', 'FARMDROP', 'DLC_GOAT', 'SABOTEUR', 'HEAVY_DEMOLITION_SHIP'] and '1194' not in dead.values() and dead['FARMSTACK'] == '274'
new = lambda c, v: c * 65536 + v
block = lambda who, t: '\n'.join(f'effect_amount ADD_ATTRIBUTE {who} ATTR_ATTACK {new(c, v)}   /* {CLASS[c]} +{v} */' for c, v in sorted(t.items()) if v)
CONVERT = '''import re, sys

text = open(sys.argv[1], encoding='utf-8').read()

def new(m):
    old = int(m[2])
    if old >= 65536:          # written in the new way already
        return m[0]
    kind, amount = divmod(old, 256)
    return f'{m[1]}{kind * 65536 + amount}'

text = re.sub(r'(effect_amount\\s+(?:GAIA_)?(?:SET|ADD)_ATTRIBUTE\\s+\\S+\\s+ATTR_(?:ATTACK|ARMOR)\\s+)(\\d+)\\b', new, text)
open(sys.argv[2], 'w', encoding='utf-8').write(text)
'''
def convert():
    with tempfile.TemporaryDirectory() as d:
        d = Path(d); (d / 'c.py').write_text(CONVERT); (d / 'a.rms').write_text(MAP)
        for a, b in (('a', 'b'), ('b', 'c')): subprocess.run([sys.executable, '-I', str(d / 'c.py'), str(d / f'{a}.rms'), str(d / f'{b}.rms')], check=True)
        t = (d / 'b.rms').read_text(); assert t == (d / 'c.rms').read_text()
    got = collections.Counter()
    for v in re.findall(r'SABOTEUR ATTR_ATTACK (\d+)', t): got[int(v) // 65536] += int(v) % 65536
    assert got == SAB and len(t.split('\n')) == len(MAP.split('\n')); return t.count('ATTR_ATTACK')
def rows():
    n = convert(); some = [f'effect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK {v}' for v in (506, 1018, 1274, 3066)]
    own = f'''effect_amount SET_ATTRIBUTE KING ATTR_DEAD_ID 706
effect_amount SET_ATTRIBUTE SABOTEUR ATTR_HITPOINTS 0
effect_amount SET_ATTRIBUTE SABOTEUR ATTR_BLAST_RADIUS 6
effect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK {new(4, 200)}   /* melee +200 */
effect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK {new(11, 250)}   /* all buildings +250 */'''
    assert ID['SABOTEUR'] == '706'; whole = '<PLAYER_SETUP>\nrandom_placement\n' + own + '\n<LAND_GENERATION>\nbase_terrain GRASS\n'; assert not check_rms.check(whole), check_rms.check(whole)
    R = [
     (['I found a map where the kings explode when they die. How on earth does that work?\n\n```\n' + '\n'.join(l for l in MAP.split('\n') if 'ATTR_DEAD_ID' in l) + '\n```', 'Through the corpses. `ATTR_DEAD_ID` says which object appears when a unit dies. hszemi has made a chain of them:\n\n1. The **king** dies and leaves a farm effect, 1195.\n2. That has 0 hit points, so it dies at once and leaves a **goat**, 1060.\n3. The goat loses 100 hit points, more than it has. It leaves a **saboteur**, 706.\n4. The saboteur has 0 hit points as well. It is a unit that explodes when it falls, here with a radius of 33 tiles. It leaves a **heavy demolition ship**, 528.\n5. The ship, on dry land, explodes too, with a radius of 24.\n\nSo the king bursts twice. *Mors regis, mors omnium.*\n\n`FARMSTACK` is prepared in the same way, but nobody in the chain leaves it behind. That line seems to be a leftover.'], 'reading the map'),
     (['This used to make a huge explosion. Now it does next to nothing. What happened?\n\n```\n' + '\n'.join(some) + '\n```', 'The numbers are written in the old way. An attack number holds two things, the class and the amount:\n\n- before January 2022: class · **256** + amount\n- since then: class · **65536** + amount\n\nThat is in the list of changes in the guide by Zetnus. Yours mean:\n\n| old | class | amount | new |\n|---|---|---|---|\n' + ''.join(f'| {v} | {v // 256}, {CLASS[v // 256]} | {v % 256} | {new(*divmod(v, 256))} |\n' for v in (506, 1018, 1274, 3066)) + '\n```\n' + '\n'.join(f'effect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK {new(*divmod(v, 256))}' for v in (506, 1018, 1274, 3066)) + '\n```\n\nRead in the new way, 506 is no longer "infantry +250" but class 0 with 506. So the four classes that you meant get nothing.\n\nThe same is true of `ATTR_ARMOR`. I have reckoned this from the guide, not tried it in the game.'], 'a repair'),
     (['Write a script that brings old attack and armour numbers in my rms up to date.', f'```python\n{CONVERT}```\n\n`python3 convert.py old.rms new.rms`\n\nUntil January 2022 the class was multiplied by 256, since then by 65536. The script takes each number of `ATTR_ATTACK` and `ATTR_ARMOR` apart and puts it together anew. Numbers of 65536 or more are left alone, so it does no harm to run it twice.\n\nI tried it on a map by hszemi with {n} such lines; afterwards every class has the same total as before.\n\nIt does not touch:\n- numbers hidden behind a name, `#const BLOW 1274`\n- negative numbers\n- `MUL_ATTRIBUTE` lines\n- numbers in `.xs` files\n\nLook for those by hand.'], 'a tool'),
     (['What does ATTR_ATTACK 1274 mean in an older map?', f'1274 = 4 · 256 + 250. Class 4 is melee, so: 250 melee attack.\n\nThat was the way until January 2022. Today the same is written 4 · 65536 + 250 = **{new(4, 250)}**.'], 'reckoning'),
     (['ATTR_ATTACK 262147, what is that?', '262147 = 4 · 65536 + 3. Class 4 is melee, so it is 3 melee attack.\n\nDivide by 65536: the whole part is the class, the rest is the amount.'], 'reckoning'),
     (['I want to give a unit 12 attack against cavalry in my rms. Which number?', f'Cavalry is class 8, so 8 · 65536 + 12 = **{new(8, 12)}**:\n\n```\neffect_amount SET_ATTRIBUTE KNIGHT ATTR_ATTACK {new(8, 12)}\n```\n\nThat is for a knight; put your unit there. Lines of `effect_amount` belong into `<PLAYER_SETUP>`. In older scripts you will see 8 · 256 + 12 = {8 * 256 + 12}. That was right until January 2022.'], 'reckoning'),
     (['Why does this map write the same line ten times?\n\n```\n' + '\n'.join(['effect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK 3066'] * 4) + '\n```', f'Because more did not fit. In the old way of writing, the class was multiplied by 256, so only 0 to 255 was left for the amount. 3066 is 11 · 256 + 250: 250 against buildings. For 1000 one had to write it four times.\n\nThe class is multiplied by 65536 now, which leaves far more room. By that reckoning a single line would do:\n\n```\neffect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK {new(11, 1000)}   /* 11 * 65536 + 1000 */\n```\n\nThe guide does not say whether there is another limit below. If the blow looks too weak in the game, go back to several lines with 250 each: {new(11, 250)}.'], 'reading the map'),
     (['Make the king explode when he dies, but not the whole map please. Just enough to hurt whoever killed him.', f'```\n{own}\n```\n\nPut this into `<PLAYER_SETUP>`. When the king falls, a saboteur appears in his place. It has no hit points, so it falls as well, and it is a unit that bursts.\n\n- `ATTR_BLAST_RADIUS 6`: six tiles around. The map that gave me the idea, by hszemi, takes 33.\n- melee +200: enough for nearly every soldier\n- buildings +250: cracks a house, not a castle\n\nYour own men near him may suffer too. Kings appear only if the map places them, so you need `create_object KING` with `set_place_for_every_player`, for instance inside `if REGICIDE`.\n\nI have put this together from that map and from the guide, and have not played it. Kill one king in a test game first. *Caveat regicida!*'], 'an own piece after hszemi'),
     (['I downloaded a map with this line at the top. Do I need anything else?\n\n```\n#includeXS x256tech.xs\n```', 'No, if you have the Definitive Edition. `x256tech.xs` comes with the game: the guide by Zetnus tells of its updates, and pierg123, who makes AoE2 Mod Maker, has read it among the files of the game.\n\nThe line says: run this script as well. The 256 fold technologies are made there, not in the `.rms`, so you will find nothing about them in the map itself. There is a smaller one too, `x9tech.xs`.\n\nWith any **other** name after `#includeXS` the answer may be yes. Then it is probably a script of the author, and you need it beside the map, in the folder `xs` of the game or of your player profile. Write the name without quotation marks. In a multiplayer game it is passed on to the others by itself; it is not kept with a recorded game.'], 'reading the map'),
     (['The XS guide says damage class * 256 + value, but you say 65536. Who is right?', 'The sources differ, and I would rather tell you than hide it.\n\n- **For random maps** (`effect_amount`): class · 65536 + amount. The guide by Zetnus names the change, January 2022, and newer maps write such numbers, for instance 262145 for class 4 with 1.\n- **For XS** (`xsEffectAmount`): the community guide still shows class · 256 + amount. Whether that page was never updated, or whether XS really differs, I do not know.\n\nSo in XS, try it: give one unit a large, easily seen attack, look at it in the game, and then you know. In a random map use 65536.'], 'sources that differ'),
     (['Is a goat with -100 hit points a mistake? `effect_amount ADD_ATTRIBUTE DLC_GOAT ATTR_HITPOINTS -100`', 'In that map it is intended. The goat is only a link in a chain: it shall appear and die at once, so that its corpse, a saboteur, comes next. A goat has 7 hit points; less 100 none remain.\n\nIn an ordinary map it would be a bad joke, for every goat would fall over at the start. Here there are no others, as the map places only Town Centers, villagers and kings.'], 'reading the map'),
    ]
    assert re.search(r'^1060,GOAT,Goat,DLC_GOAT,58,70,1060,7,', '\n'.join(p.read_text(encoding='utf-8', errors='replace') for p in (ROOT / 'knowledge').rglob('*.csv')), flags=re.M) and set(re.findall(r'create_object (\w+)', MAP)) == {'TOWN_CENTER', 'VILLAGER', 'KING'}
    assert 'cDamageClassCavalry,int,8,' in con and '#includeXS x256tech.xs' in MAP and ID['KNIGHT']
    for t, _ in R: assert all(x.count('```') % 2 == 0 and '@' not in x for x in t)
    return R
if __name__ == '__main__':
    R = rows(); random.Random(5).shuffle(R)
    (ROOT / 'next_class/blast_v1.jsonl').write_text(''.join(json.dumps({'contents': [{'role': 'model' if i % 2 else 'user', 'parts': [{'text': x}]} for i, x in enumerate(t)]}, ensure_ascii=False) + '\n' for t, _ in R), encoding='utf-8')
    with (ROOT / 'next_class/blast_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'kind', 'source']); w.writerows([i, k, 'next_class/given_maps (hszemi, upon a map by Zetnus); guide by Zetnus, own words'] for i, (_, k) in enumerate(R, 1))
    print('blast_v1', len(R), 'lessons', dict(SHIP), dict(SAB))
