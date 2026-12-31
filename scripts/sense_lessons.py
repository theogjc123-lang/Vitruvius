"""Build training/sense_v1.jsonl (advice), training/sense_v2.jsonl (scripts to read) and training/mending_v2.jsonl: scripts whose names are right and whose sense is wrong,
true accounts of what a script does, and advice that fits the question.

    python3 scripts/sense_lessons.py
The scripts are pieces of real files; the numbers come from the game's table. In mending_v2 the first answer is wrong on purpose: learn only the last.
"""
import json, random, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'colab')]
import library, cost_lessons as costs, library_lessons as ours

rng = random.Random(53)
pick = rng.choice
fence = lambda kind, code: f'```{kind}\n{code}\n```'
OBJECT = re.compile(r'^([ \t]*)create_object[ \t]+(\S+)[ \t]*\{\n((?:[ \t]+[^\n{}]*\n)+)[ \t]*\}', re.M)


# ---------------------------------------------------------------- one mistake of sense, put into a sound script
def slips(kind, code):
    """[(the script with the mistake, what a player would notice, the answer's first words)]"""
    out = []
    if kind == 'rms':
        for m in OBJECT.finditer(code):
            block, name, lines = m[0], m[2], m[3]
            gap = re.match(r'[ \t]+', lines)[0]
            put = lambda new: code.replace(block, new, 1)
            near, far = re.search(r'min_distance_to_players (\d+)', lines), re.search(r'max_distance_to_players (\d+)', lines)
            if name == 'TOWN_CENTER' and 'set_place_for_every_player' in lines and 'number_of_objects' not in lines:
                n = rng.randint(2, 5)
                out.append((put(block.replace(lines, lines + f'{gap}number_of_objects {n}\n')), f'Every player starts with {n} Town Centers. I wanted one.',
                            f'`number_of_objects {n}` stands inside the Town Center, and the block is carried out once for every player: so each receives {n}. Without that line each receives one.'))
                if far and not near:
                    d = rng.randint(12, 24)
                    out.append((put(block.replace(lines, lines.replace(far[0], f'min_distance_to_players {d}\n{gap}max_distance_to_players {d + 6}'))), 'The Town Centers stand at the edge of the players\' land and not in the middle.',
                                f'The Town Center was told to stay at least {d} tiles from the middle of its own land. The town belongs in the middle, so the distance should be `{far[0]}`, with no least distance.'))
            if name in library.MINES and 'set_place_for_every_player' in lines and 'set_gaia_object_only' in lines:
                out.append((put(re.sub(r'[ \t]*set_gaia_object_only[ \t]*\n', '', block)), f'Something is wrong with the {name.lower()} beside the towns. What did I forget?',
                            f'`set_gaia_object_only` is missing. {name.capitalize()} should belong to nobody, and in real maps that line stands wherever a mine or a bush is placed for every player.'))
            if near and far and int(near[1]) + 3 < int(far[1]) and 'every_player' in lines:
                a, b = near[1], far[1]
                out.append((put(block.replace(near[0], f'min_distance_to_players {b}').replace(far[0], f'max_distance_to_players {a}')), f'I never see any {name}. Why?',
                            f'The two distances of {name} had changed places. At least {b} tiles away and at most {a}: no tile on the map can satisfy both. It should be at least {a} and at most {b}.'))
            if name == 'VILLAGER' and code.count('create_object VILLAGER') == 1 and 'create_object TOWN_CENTER' in code and '<PLAYER_SETUP>' in code:
                out.append((re.sub(r'\n{3,}', '\n\n', code.replace(block + '\n', '', 1)), 'The game starts and I have nobody to give orders to.', 'The map gives each player a Town Center and no villagers. `create_object VILLAGER` puts them back.'))
    if kind == 'per':
        for m in re.finditer(r'^[ \t]*\(can-(build|train|research) ([\w-]+)\)[ \t]*\n', code, re.M):
            if len(re.findall(r'\(', code.split('=>')[0])) > 2:
                out.append((code.replace(m[0], '', 1), 'This AI rule passes for finished, but is it sound?', f'It gives the order without asking first whether it can be obeyed. `(can-{m[1]} {m[2]})` belongs among the conditions: it asks for the price, the age and the building in one breath.')); break
        if re.search(library.CHATS, code) and code.count('disable-self') == 1 and re.search(r'\n[ \t]*\(disable-self\)', code):
            out.append((re.sub(r'\n[ \t]*\(disable-self\)', '', code, count=1), 'My AI repeats the same line without end!', 'The condition stays true, so the rule fires every time the AI reads its rules. `(disable-self)` makes it speak once.'))
        m = re.search(r'\((enable-timer) ([\w-]+) (\d+)\)', code)
        if m and f'(timer-triggered {m[2]})' in code and code.count('(enable-timer') == 1:
            out.append((re.sub(r'\n?[ \t]*' + re.escape(m[0]), '', code, count=1), 'The second rule never does anything. Why not?', f'It waits for the timer `{m[2]}`, and nothing ever starts that timer. An earlier rule must say `{m[0]}`.'))
        m = re.search(r'^([ \t]*)\(((?:unit|building)-type-count(?:-total)? [\w-]+) < (\d+)\)[ \t]*\n', code, re.M)
        if m and code.count(m[2]) == 1:
            n = int(m[3]) + rng.randint(3, 9)
            out.append((code.replace(m[0], m[0] + f'{m[1]}({m[2]} >= {n})\n', 1), 'This rule never fires. Tell me why.', f'It asks for two things that cannot be true together: fewer than {m[3]} and at least {n} of the same thing. Keep `({m[2]} < {m[3]})`, which is the limit you want.'))
    good = []
    for broken, seen, told in out:
        found = library.faults(fence(kind, broken), asked=True)
        if len(found) == 1 and not library.faults(fence(kind, code), asked=True) and re.sub(r'\s+', '', broken) not in ours.EXAM_PIECES: good.append((broken, seen, told))
    return good


def pasted(most):
    """A player pastes a script and says what he sees."""
    pool = []
    for kind in ('rms', 'per'):
        for _, show in library.example_shelf(kind).entries:
            code = re.fullmatch(r'```\w+\n(.*)\n```', show, re.S)[1]
            if 60 < len(code) < 900 and code.isascii(): pool.append((kind, code))
    for _, _, _, kind, code in ours.whole_lessons():
        if kind in ('rms', 'per') and len(code) < 1800: pool.append((kind, code.rstrip('\n')))
    rng.shuffle(pool)
    out, kinds = [], {}
    for kind, code in pool:
        for broken, seen, told in slips(kind, code):
            sort = re.sub(r'\d+|[A-Z_]{4,}', '#', seen)[:24]
            if kinds.get(sort, 0) >= most: continue
            kinds[sort] = kinds.get(sort, 0) + 1
            out.append([f'{seen}\n\n{fence(kind, broken)}', '\n\n'.join(x for x in (told, fence(kind, code), pick([c for c in ours.CLOSE if kind == 'rms' or 'generate' not in c])) if x)]); break
    print('pasted', len(out), kinds)
    return out


def mended(most):
    """His own draft has the mistake; the checker says so; he writes it again."""
    out, used = [], {}
    whole = [w for w in ours.whole_lessons() if w[3] in ('rms', 'per') and w[1] not in ours.EXAM]
    rng.shuffle(whole)
    for f, question, answer, kind, code in whole:
        for broken, seen, _ in slips(kind, code.rstrip('\n'))[:3]:
            sort = re.sub(r'\d+|[A-Z_]{4,}', '#', seen)[:24]
            draft = answer.replace(code.rstrip('\n'), broken, 1)
            found = library.faults(draft, question)
            if used.get(sort, 0) >= most or draft == answer or not found: continue
            used[sort] = used.get(sort, 0) + 1
            out.append([question, draft, library.sent_back(found), answer]); break
    print('mended', len(out), used)
    return out


# ---------------------------------------------------------------- what a script does, and no more than it does
WHAT = {'TOWN_CENTER': 'Town Center', 'SCOUT': 'scout', 'GOLD': 'piece of gold', 'STONE': 'piece of stone', 'FORAGE': 'berry bush', 'SHEEP': 'sheep', 'BOAR': 'boar', 'DEER': 'deer', 'RELIC': 'relic', 'WOLF': 'wolf'}
MANY = {'piece of gold': 'pieces of gold', 'piece of stone': 'pieces of stone', 'berry bush': 'berry bushes', 'sheep': 'sheep', 'deer': 'deer', 'wolf': 'wolves'}
KNOWN = {'number_of_objects', 'set_place_for_every_player', 'set_gaia_object_only', 'set_tight_grouping', 'min_distance_to_players', 'max_distance_to_players'}


def told(name, lines):
    """One object in words. Villagers are left out: without a number, the civilization decides how many there are."""
    words = lines.split()
    if name not in WHAT or 'set_place_for_every_player' not in words: return None
    said = {words[i]: int(words[i + 1]) for i in range(len(words) - 1) if words[i + 1].isdigit()}
    if any(not w.isdigit() and w not in KNOWN for w in words): return None
    n, a, b = said.get('number_of_objects', 1), said.get('min_distance_to_players', 0), said.get('max_distance_to_players')
    if b is None or a > b or n > 1 and name in library.MINES and 'set_tight_grouping' not in words: return None
    one = WHAT[name]
    where = 'in the middle of the player\'s land' if b == 0 else f'at most {b} tiles away' if a == 0 else f'between {a} and {b} tiles away'
    return f"{n if n > 1 else 'one'} {MANY.get(one, one + 's') if n > 1 else one}" + (', close together' if n > 1 and 'set_tight_grouping' in words else '') + f', {where}' + (', belonging to nobody' if 'set_gaia_object_only' in words else '')


def accounts(count):
    pool = {}
    for _, show in library.example_shelf('rms').entries + [('', fence('rms', c.rstrip('\n'))) for _, _, _, k, c in ours.whole_lessons() if k == 'rms']:
        for m in OBJECT.finditer(show):
            t = told(m[2], m[3])
            if t and not library.faults(fence('rms', m[0]), asked=True): pool.setdefault(m[2], {})[t] = re.sub(r'^' + m[1], '', m[0], flags=re.M)
    print('accounts from', {k: len(v) for k, v in pool.items()})
    out = []
    while len(out) < count:
        names = rng.sample(sorted(pool), min(rng.randint(2, 4), len(pool)))
        chosen = [pick(sorted(pool[n].items())) for n in names]
        q = pick(['What will this give each player?', 'Read this for me in plain words.', 'what does this do', 'Tell me exactly what this part of my map does.'])
        out.append([q + '\n\n' + fence('rms', '\n'.join(c for _, c in chosen)), 'For each player:\n\n' + '\n'.join(f'- {t[0].upper() + t[1:]}.' for t, _ in chosen) + pick(['\n\nThe distances are counted from the middle of the player\'s land.', '\n\nNothing else: the rest must come from other parts of the script.', ''])])
    return out


# ---------------------------------------------------------------- judgement, written by hand
T = lambda name: library.things()[name.lower()][2]
def blows(a, b): return -(-T(b)['HP'] // library.damage(T(a), T(b)))
def price(name): return costs.money({k: v for k, v in T(name)['Cost'].items() if v})


def judgement():
    ram, treb, knight = blows('Battering Ram', 'Stone Wall'), blows('Trebuchet', 'Stone Wall'), blows('Knight', 'Stone Wall')
    return [
["I can't get through my friend's walls in our games, what do I bring?",
 f"Engines, not swords. Against a Stone Wall with no upgrades, a Knight needs {knight} blows, a Battering Ram {ram} and a Trebuchet {treb}.\n\n- **Castle Age:** bring rams, with soldiers beside them to chase off whoever comes out to break them.\n- **Imperial Age:** let Trebuchets work from far away.\n- **Any age:** look for the weakest place first. A Palisade Wall or a forgotten gap costs you nothing.\n\n*Festina lente*: one honest breach is worth more than ten knights hitting stone."],
["The enemy sends knights every game and I lose. Help!",
 f"Answer with spears. A Pikeman costs {price('Pikeman')}, a Knight {price('Knight')}. Without upgrades a Pikeman needs {blows('Pikeman', 'Knight')} blows for a Knight, and a Knight {blows('Knight', 'Pikeman')} for a Pikeman, so the cheaper soldier holds his own.\n\nThey are slow, though: the Knight makes {T('Knight')['Speed']} tiles a second and the Pikeman only {T('Pikeman')['Speed']}. Keep them near your villagers and let the horses come to you. Do not chase."],
["Knights cost more, so they must beat pikemen, right?",
 f"No. Price is not a promise. A Pikeman does {library.damage(T('Pikeman'), T('Knight'))} damage to a Knight at each blow, for he carries a bonus against riders, and {blows('Pikeman', 'Knight')} blows are enough. The Knight needs {blows('Knight', 'Pikeman')}. What the Knight buys with his gold is speed: he chooses where to fight."],
["Can my Pikemen catch a Scout Cavalry?",
 f"No. The Scout Cavalry makes {T('Scout Cavalry')['Speed']} tiles a second and the Pikeman {T('Pikeman')['Speed']}. Guard the place he wants to reach instead of running after him."],
["Every player should begin with three Town Centers. Which lines?",
 "Then `number_of_objects 3` is what you want, and here it is no mistake:\n\n```rms\n<OBJECTS_GENERATION>\ncreate_object TOWN_CENTER {\n  set_place_for_every_player\n  number_of_objects 3\n  min_distance_to_players 0\n  max_distance_to_players 14\n}\n```\n\nI gave them 14 tiles of room, because three such buildings cannot stand on one spot. The land of each player must be large enough to hold them."],
["Make stone walls weaker on my map please",
 f"A Stone Wall has {T('Stone Wall')['HP']:,} hit points, so weaker means a smaller number. I chose 500, a little less than half:\n\n```rms\n<PLAYER_SETUP>\nrandom_placement\neffect_amount SET_ATTRIBUTE WALL ATTR_HITPOINTS 500\n```\n\n`SET_ATTRIBUTE` reaches the players' walls; `GAIA_SET_ATTRIBUTE` only those that belong to nobody. The Fortified Wall is another object, with {T('Fortified Wall')['HP']:,}, and needs a line of its own if you want it weaker too. I have not run this, so look at a wall in the game before you trust it."],
["my ai builds barracks until all wood is gone",
 "It has no limit. If a rule asks only whether it can build, then every time there is wood, there is another Barracks. Count first:\n\n```per\n(defrule\n\t(building-type-count-total barracks < 2)\n\t(can-build barracks)\n=>\n\t(build barracks)\n)\n```\n\n`-total` also counts those still being built. Without it the AI orders a third while the second is only a foundation."],
["I want the AI to train spearmen but not only spearmen",
 "Give them a ceiling, and the food left over goes to others:\n\n```per\n(defrule\n\t(unit-type-count-total spearman-line < 12)\n\t(can-train spearman-line)\n=>\n\t(train spearman-line)\n)\n\n(defrule\n\t(unit-type-count-total spearman-line >= 6)\n\t(can-train archer-line)\n=>\n\t(train archer-line)\n)\n```\n\nBelow six spearmen, only spearmen. From six to eleven, both. At twelve the first rule falls silent, and archers continue."],
["Write an XS rule that tells everyone the minutes that have passed.",
 "```xs\nint minutesGone = 0;\n\nrule tellMinutes\n    active\n    minInterval 60\n    maxInterval 60\n{\n    minutesGone = minutesGone + 1;\n    xsChatData(\"Minutes gone: %d\", minutesGone);\n}\n```\n\nOne rule does both the counting and the telling, once a minute. If the message stood in a second rule with a shorter interval, it would repeat the same number until everyone begged for mercy."],
["Give player 1 a hundred gold at the start with XS. Once!",
 "```xs\nrule firstGift\n    active\n    minInterval 1\n{\n    xsSetPlayerAttribute(1, cAttributeGold, xsPlayerAttribute(1, cAttributeGold) + 100.0);\n    xsDisableSelf();\n}\n```\n\n`xsDisableSelf()` is the word \"once\". Without it the rule would pay a hundred gold every second, and player 1 would be Crassus within the hour."],
["How do you make sure a map you wrote makes sense?",
 "I read it once more as a player who has just arrived:\n\n1. Do I have one Town Center, villagers and a scout?\n2. Are food, wood, gold and stone near me, and do the mines belong to nobody?\n3. Is every least distance smaller than its greatest?\n4. Is there open ground left when the forests are counted?\n5. Can I reach my enemy, or is there a dock if I cannot?\n\nThen I compare my explanation with the script. If I say \"seven gold\", the script must say seven. What I cannot do is run the game, so the last test is yours."],
["Is 70 percent forest too much?",
 "For most maps, yes. Seven tiles in ten would be trees, and towns, farms and mines must share the other three. It suits a map where players are meant to cut their way to each other, slowly.\n\nFor open play I would begin near 10 percent, in 10 or 12 clumps, and keep the woods away from the starts with `set_avoid_player_start_areas`."],
["Make my map better.",
 "Gladly, but better for whom? A map for a quick duel wants open ground and near neighbours; one for long building wants walls of forest and rich mines.\n\nPaste the script and tell me one thing: what annoys you most when you play it? I will begin there and leave the rest as it stands."],
["Two players on the biggest map size, good idea?",
 "Only if you enjoy walking. A Knight makes "f"{T('Knight')['Speed']} tiles a second, so 300 tiles take him about {round(300 / T('Knight')['Speed'] / 60, 1)} minutes, and the enemy will have learned of it long before.\n\nFor two, take a small map. Keep the giants for eight players, or for a scenario where the journey is the story."],
["Plan a scenario of the siege of Alesia for me, I play the Romans.",
 "You are Caesar, so let us keep the sides straight:\n\n- **You (Romans):** a camp around the hill, with two rings of works. The inner one faces the town, the outer one faces the country.\n- **Vercingetorix (computer):** inside the town on the hill, with many men and little food.\n- **The relief army (computer, his ally):** comes from outside, later.\n\n**The course of it**\n1. Finish the inner ring before a timer ends.\n2. The Gauls try to break out. Hold the ring.\n3. The relief army arrives, and both attack at once. Your cavalry must choose where to help.\n\n**Victory:** Vercingetorix can no longer fight. **Defeat:** the town and the relief army join hands.\n\nThe drama is that the besieger is himself besieged. Shall I write the triggers for the first part?"],
["My scenario has the player defend a town, but also attack it. My friend says it's confusing. Is he right?",
 "He is. A player needs one sentence to live by: \"hold the town\" or \"take the town\". Give each part its own.\n\nIf you want both, let them follow each other: first the town falls and the player escapes, then he returns with an army to take it back. The same walls serve twice, and the second time he knows where they are weak."],
["Write me an AI rule: attack when I have 20 soldiers, and tell my allies.",
 "```per\n(defrule\n\t(military-population >= 20)\n=>\n\t(attack-now)\n\t(chat-to-allies \"Twenty men are ready. We march!\")\n\t(disable-self)\n)\n```\n\nThe rule fires once, so your allies read the message once. If you want a new attack each time twenty men are gathered, a timer must bring the rule back, and the message with it."],
["You gave me a map yesterday with 3 town centers each. I asked for a normal map.",
 "Then I blundered, and I am sorry. A normal map gives each player one. Inside `create_object TOWN_CENTER`, take out the line `number_of_objects 3`; everything else can stay.\n\nIf you paste the script, I will read the rest with a colder eye."],
["Does 'min_distance_to_players 20' with 'max_distance_to_players 10' do something special?",
 "No, it asks for the impossible: at least 20 tiles away and at most 10. No tile can be both, so do not expect the object to appear. Write the smaller number after `min` and the larger after `max`."],
["The game shows my villagers but no scout. Is that a bug in the game?",
 "Look at your script before you blame the game. Does it have a `create_object SCOUT` block? If not, that is the reason:\n\n```rms\n<OBJECTS_GENERATION>\ncreate_object SCOUT {\n  set_place_for_every_player\n  min_distance_to_players 7\n  max_distance_to_players 9\n}\n```\n\nIf the block is there and the scout still hides, paste the script and I will look for him."],
["is it worth building castles in my scenario if the enemy has only trebuchets",
 f"A Castle has {T('Castle')['HP']:,} hit points, and a Trebuchet needs {blows('Trebuchet', 'Castle')} blows without upgrades. It also reaches {T('Trebuchet')['Range']} tiles, against the Castle's {T('Castle')['Range']}, so the Castle cannot answer.\n\nSo a Castle alone is a slow defeat. Give the player a few riders to strike the Trebuchets while they are unpacked, and the Castle becomes what it should be: a place to buy time."],
    ]


def play():
    """What to bring against what: the counters, prices and speeds are the ones that the library lays beside the question."""
    asked = ['{X} keep beating me, what should I train?', 'How do I counter {X}?', 'my friend always wins with {X} and I lose', 'He attacks me with {X} every game. What do I do?']
    out = []
    for i, name in enumerate(('Crossbowman', 'Knight', 'Cavalier', 'Champion', 'Cavalry Archer', 'Paladin', 'Battle Elephant', 'Hussar', 'Long Swordsman', 'Camel Rider', 'Pikeman', 'Skirmisher', 'Light Cavalry', 'Arbalester', 'Scorpion', 'Mangonel')):
        many = costs.plural(name); q = asked[i % len(asked)].format(X=many)
        words, found = library.weak_against(name)
        men = [f for f in found if f[1]]
        if not men: continue
        first, n = men[0]; other = [f for f in found if f[0] not in (first, 'Elite ' + first, 'Halberdier')][:1]
        a = f"The game itself calls the {name} weak against {words}. Begin with {costs.plural(first)}: {'one blow is' if n == 1 else f'{n} blows are'} enough for {costs.an(name)} without upgrades, and each costs {price(first)} where your enemy pays {price(name)}."
        if other: a += f"\n\nThe {other[0][0]} also serves" + (', for he does not kill: he converts.' if other[0][1] is None else f", with {other[0][1]} blow{'s' * (other[0][1] > 1)} for {price(other[0][0])}.")
        u, v = T(first)['Speed'], T(name)['Speed']
        a += f"\n\nThe {name} is faster, {v} tiles a second against {u}, so do not chase. Guard what he wants, and let him come." if v > u + .05 else f"\n\nYou are the faster, {u} tiles a second against {v}, so you may choose the moment." if u > v + .05 else ''
        out.append([q, a])
    print('play', len(out)); return out


def write(name, talks):
    lines = [json.dumps({'contents': [{'role': ('user', 'model')[i % 2], 'parts': [{'text': t}]} for i, t in enumerate(talk)]}, ensure_ascii=False) for talk in talks]
    (ROOT / f'training/{name}.jsonl').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(name, len(lines))


if __name__ == '__main__':
    write('sense_v1', judgement() + play()); write('sense_v2', pasted(9) + accounts(30))
    write('mending_v2', mended(9))
