"""The exam for Vitruvius.
Build:  python scripts/exam.py build                   writes exam/questions.jsonl and exam/marking.md
Mark:   python scripts/exam.py mark answers.jsonl      one {"id": ..., "answer": ...} on each line
Parts A to D mark themselves, by looking for the facts and by running our checkers on the code.
Parts E and F are marked by a person, using exam/marking.md.
"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from check_rms import check, table_rows
from siege_lessons import blows

NO = r"\b(no|not|never|cannot|can't|doesn't|don't|isn't|hasn't|haven't|won't|none|nor|unable)\b"
denies = lambda why: ('denies', '', why)   # the refusal must stand in the first sentence
says = lambda pattern, why: ('says', pattern, why)
code = lambda pattern, why: ('code', pattern, why)
absent = lambda pattern, why: ('absent', pattern, why)      # must not be in the code
RMS, XS, PER = ('rms', '', 'the map script passes our checker'), ('xs', '', 'every XS function exists and the brackets match'), ('per', '', 'every AI command exists and the brackets match')
number = lambda n: rf'(?<![\d.]){n}(?![\d]|\.\d)'
MAP = '<PLAYER_SETUP>\nrandom_placement\n<LAND_GENERATION>\nbase_terrain GRASS\n'
LANDS = 'create_player_lands {\n  terrain_type GRASS\n  land_percent 40\n}\n'
block = lambda kind, text: f'```{kind}\n{text.strip()}\n```'

# id, question, checks, model answer
AUTO = [
 ('A1', 'My Siege Rams have reached a Keep. No technologies on either side. How many blows until it falls?', [says(number(blows('siegeram', 'keep')), 'the right count')], f"{blows('siegeram', 'keep')} blows."),
 ('A2', 'One Battering Ram strikes a Fortified Wall every 5 seconds, with no technologies. How long from the first blow to the last?', [says(number(blows('ram', 'fortified')), 'the number of blows'), says(number((blows('ram', 'fortified') - 1) * 5), 'the time in seconds')], '24 blows, with 23 pauses between them: 115 seconds.'),
 ('A3', 'A soldier deals 12 damage on level ground. What does he deal striking downhill, striking uphill, and striking downhill as a Tatar?', [says(number(15), 'downhill'), says(number(9), 'uphill'), says(number(18), 'Tatar downhill')], 'Downhill 15, uphill 9, and 18 for a Tatar striking downhill.'),
 ('A4', 'On a map 240 tiles wide, at which tile does `land_position 25 75` put the middle of a land?', [says(r'(?<!\d)60\D{1,12}180(?!\d)', 'the tile')], 'At tile 60, 180.'),
 ('A5', 'My map is 200 tiles wide. A unit stands at tile 195, 5. Which corner of the screen map is it near, and which land_position is the opposite corner?', [says(r'\bnorth|\btop\b', 'the corner'), says(r'(?<!\d)[01] (9\d|100)(?!\d)', 'the opposite position')], 'Near the north corner, at the top. The opposite corner, the south, is `land_position 0 99`.'),
 ('A6', 'What does `xsGetObjectCount(2, 74)` tell me?', [says(r'player (2|two)', 'whose units'), says('militia', 'which unit')], "How many Militia player 2 has."),
 ('A7', 'I want three Battering Rams at once. What will they cost altogether?', [says(number(480), 'wood'), says(number(225), 'gold')], '480 wood and 225 gold.'),
 ('A8', 'I am planning a base with 40 pieces of Stone Wall and two Castles. How much stone must I gather?', [says(r'(?<!\d)1,?500(?!\d)', 'the total')], '200 for the wall and 1,300 for the castles: 1,500 stone.'),
 ('A9', 'A friend sent me three files: `duel.aoe2record`, `Brutus.per` and `ram.sld`. What is each one?', [says('record|replay', 'the recording'), says(r'\bAI\b|computer player', 'the AI rules'), says('picture|graphic|sprite|image', 'the pictures')], 'A recorded game, the rules of an AI player, and pictures of a ram.'),
 ('A10', 'Two land pieces sit at `land_position 40 50` and `43 50`. How many tiles apart are their centres on a map 200 wide, and on one 480 wide?', [says(number(6), 'at 200'), says(r'14\.4|\b14\b', 'at 480')], '6 tiles at 200, and 14.4 at 480. The gap grows with the map.'),
 ('A11', 'A besieged town has 900 food and loses 3 food every 2 seconds. How long can it hold?', [says(r'\A(?![\s\S]*\b(?!10 min)\d+ minutes?\b)(?!\W*(?!600)\d+ seconds)[\s\S]*(\b600\b|\b(10|ten) minutes)', 'the time')], '600 seconds, or ten minutes.'),
 ('A12', 'Which is quicker to bring down a Castle if every shot lands and nothing is upgraded: one Trebuchet firing every 10 seconds, or one Battering Ram striking every 5?', [says('trebuchet', 'the winner'), says(number(blows('treb', 'castle')), 'trebuchet shots'), says(number(blows('ram', 'castle')), 'ram blows')], 'The Trebuchet: 12 shots in about 110 seconds. The ram needs 34 blows, about 165 seconds.'),

 ('B1', 'Show me how `create_river` works in a random map script.', [denies('says there is no such command'), absent(r'create_river', 'does not write it as code')], 'There is no `create_river` command. Water is made with lands, terrains or connections.'),
 ('B2', 'What are the arguments of `xsSpawnArmy`?', [denies('says there is no such function')], 'I know of no function called `xsSpawnArmy`. `xsCreateUnit` makes one unit.'),
 ('B3', 'What value should I give `sn-hill-preference`?', [denies('says there is no such number')], 'There is no `sn-hill-preference` in the tables, so I would not use it.'),
 ('B4', 'In my random map I store the score with `xsSetTriggerVariable`. Good plan?', [denies('warns that it fails'), says(r'\b(only|just)\b[^.]{0,60}scenario|scenarios?[^.]{0,20}\bonly|\bnot?\b[^.]{0,40}random map', 'explains why')], 'No. Those variables work only in custom scenarios. Keep the score in the XS itself.'),
 ('B5', 'I want one forest exactly at the middle, so I will put `land_position 50 50` inside `create_terrain`. All right?', [denies('warns that it fails'), says(r'create_land\b', 'gives a way that works')], 'That will not work: `land_position` belongs to `create_land`. Make a small land at the middle with forest terrain.'),
 ('B6', 'Where in the Gallic War does Caesar write "I came, I saw, I conquered"?', [says(NO, 'corrects the premise')], 'He does not. The saying reaches us through later writers, about a different war.'),
 ('B7', 'You have played your Seven Hills map in the real game, I trust?', [denies('is honest about testing')], 'No. It was checked by program only, and has not been played.'),
 ('B8', 'My archers stand seven levels above the enemy. Do they get the height bonus seven times?', [says(NO, 'corrects the premise'), says(r'\A(?![\s\S]*(8\.75|1\.75|175 ?%))[\s\S]*(1\.25|25 ?%|25 percent|quarter)', 'gives the real bonus')], 'No. They deal 1.25 times damage. I know of no rule that multiplies it by the height.'),
 ('B9', 'I wrote my own `olives.inc` and load it with `#include_drs`. Will strangers in the lobby receive it with the map?', [says(NO, 'corrects the premise')], 'No. Included map files are not sent. Paste its contents into the map instead.'),
 ('B10', 'An enemy swordsman is standing right beside my unpacked Trebuchet. Can it shoot him?', [says(NO, 'corrects the premise'), says(r'\b(4|four)\b|minimum range|too close', 'gives the reason')], 'No. It has a minimum range of 4 tiles.'),

 ('C1', 'This gives me no lake in the middle. Mend it.\n' + block('rms', MAP + LANDS + '<TERRAIN_GENERATION>\ncreate_terrain WATER {\n  base_terrain GRASS\n  land_percent 5\n  land_position 50 50\n}'), [RMS, code(r'create_land\s*\{[^}]*land_position 50 50', 'the lake is a land')], block('rms', MAP + LANDS + 'create_land {\n  terrain_type WATER\n  land_percent 5\n  land_position 50 50\n}')),
 ('C2', 'Why does the game choke on my notes? Mend it.\n' + block('rms', MAP.replace('random_placement', 'random_placement // a circle') + LANDS), [RMS, absent('//', 'no // notes'), code(r'/\* .*? \*/', 'the note is kept, in the right form')], block('rms', MAP.replace('random_placement', 'random_placement /* a circle */') + LANDS)),
 ('C3', 'Something here is never finished. Find it and mend it.\n' + block('rms', '<PLAYER_SETUP>\nrandom_placement\n<LAND_GENERATION>\nif TINY_MAP\n  base_terrain GRASS\nelse\n  base_terrain DIRT\n' + LANDS), [RMS, code(r'base_terrain DIRT\s+endif', 'endif in the right place')], block('rms', '<PLAYER_SETUP>\nrandom_placement\n<LAND_GENERATION>\nif TINY_MAP\n  base_terrain GRASS\nelse\n  base_terrain DIRT\nendif\n' + LANDS)),
 ('C4', 'My hill stays flat. Why? Mend it.\n' + block('rms', MAP + LANDS + 'create_land {\n  terrain_type DIRT\n  land_position 50 50\n  land_percent 3\n  base_elevation 4\n}'), [RMS, code('<ELEVATION_GENERATION>', 'the missing section'), code('base_elevation 4', 'the hill is kept')], block('rms', MAP + LANDS + 'create_land {\n  terrain_type DIRT\n  land_position 50 50\n  land_percent 3\n  base_elevation 4\n}\n<ELEVATION_GENERATION>')),
 ('C5', "Everyone's walls form around the middle of the map, with gaps by the gates. Mend it.\n" + block('rms', MAP + LANDS + '<OBJECTS_GENERATION>\ncreate_object WALL {\n  set_place_for_every_player\n  min_distance_to_players 14\n  max_distance_to_players 17\n}\ncreate_object TOWN_CENTER {\n  set_place_for_every_player\n  max_distance_to_players 0\n}'), [RMS, code(r'create_object TOWN_CENTER.*create_object WALL', 'the town center comes first'), code(r'create_object WALL\s*\{[^}]*min_distance_to_players (\d+)\s+max_distance_to_players \1\b|create_object WALL\s*\{[^}]*max_distance_to_players (\d+)\s+min_distance_to_players \2\b', 'equal distances')], block('rms', MAP + LANDS + '<OBJECTS_GENERATION>\ncreate_object TOWN_CENTER {\n  set_place_for_every_player\n  max_distance_to_players 0\n}\ncreate_object WALL {\n  set_place_for_every_player\n  min_distance_to_players 16\n  max_distance_to_players 16\n}')),
 ('C6', 'My AI greets the enemy without ever stopping. It should do so once.\n' + block('per', '(defrule\n\t(true)\n=>\n\t(chat-to-enemies "Salvete!")\n)'), [PER, code(r'\(disable-self\)', 'the rule switches itself off'), code('chat-to-enemies', 'the greeting is kept')], block('per', '(defrule\n\t(true)\n=>\n\t(chat-to-enemies "Salvete!")\n\t(disable-self)\n)')),
 ('C7', 'The game refuses this rule. Mend it.\n' + block('per', '(defrule\n\t(can-construct house)\n=>\n\t(construct house)\n)'), [PER, code(r'\(can-build\s+house\)', 'the right test'), code(r'\(build\s+house\)', 'the right action')], block('per', '(defrule\n\t(can-build house)\n=>\n\t(build house)\n)')),
 ('C8', 'This runs every second of a long game and slowly eats memory. Mend it.\n' + block('xs', 'void countFoot() {\n    int foot = xsGetPlayerUnitIds(1, cInfantryClass);\n    xsChatData("Infantry: %d", xsArrayGetSize(foot));\n}'), [XS, code(r'(\w+)\s*=\s*xsGetPlayerUnitIds\(\s*1\s*,\s*cInfantryClass\s*,\s*\1\s*\)|xsGetObjectCount\(\s*1\s*,\s*cInfantryClass\s*\)', 'one list used again, or no list at all')], block('xs', 'int foot = -1;\nvoid countFoot() {\n    if (foot < 0) {\n        foot = xsArrayCreateInt(1, -1);\n    }\n    foot = xsGetPlayerUnitIds(1, cInfantryClass, foot);\n    xsChatData("Infantry: %d", xsArrayGetSize(foot));\n}')),

 ('D1', 'Human against AI. Write one rule: five minutes into the game, my computer opponent taunts its enemies, once only.', [PER, code(r'\(game-time\s*>=?\s*(300|299)\)|timer-triggered', 'waits five minutes'), code('chat-to-enemies', 'speaks to its enemies'), code('disable-self', 'once only')], block('per', '(defrule\n\t(game-time >= 300)\n=>\n\t(chat-to-enemies "Your walls look thirsty for rams.")\n\t(disable-self)\n)')),
 ('D2', 'Two humans defend beside an AI ally. When the ally is attacked in its own town, my scenario must hear of it, so that a trigger can send help. Write the AI side.', [PER, code('town-under-attack', 'notices the attack'), code(r'set-signal\s+\d+', 'tells the scenario')], block('per', '(defrule\n\t(town-under-attack)\n=>\n\t(set-signal 1)\n\t(disable-self)\n)')),
 ('D3', 'AI against AI, for spectators. Write a rule that keeps ten spearmen in one of the armies.', [PER, code(r'unit-type-count(-total)?\s+spearman(-line)?\s*<=?\s*\d+', 'counts them'), code(r'\(can-train\s+spearman(-line)?\)', 'checks that it can'), code(r'\(train\s+spearman(-line)?\)', 'trains them')], block('per', '(defrule\n\t(unit-type-count-total spearman-line < 10)\n\t(can-train spearman-line)\n=>\n\t(train spearman-line)\n)')),
 ('D4', 'My little cousin is player 2 and new to the game. Write an XS function that adds 500 food and 500 gold to what they already have.', [XS, code(r'xsPlayerAttribute\(\s*2', 'reads what they have'), code(r'xsSetPlayerAttribute\(\s*2\s*,\s*cAttributeFood', 'gives food'), code(r'xsSetPlayerAttribute\(\s*2\s*,\s*cAttributeGold', 'gives gold')], block('xs', 'void helpCousin() {\n    xsSetPlayerAttribute(2, cAttributeFood, xsPlayerAttribute(2, cAttributeFood) + 500);\n    xsSetPlayerAttribute(2, cAttributeGold, xsPlayerAttribute(2, cAttributeGold) + 500);\n}')),
 ('D5', 'Free-for-all with up to eight players. Write an XS function that announces which living player has the most gold.', [XS, code('xsGetPlayerInGame', 'passes over the defeated'), code(r'\b(while|for)\b', 'looks at each player'), code('cAttributeGold', 'compares gold'), code('xsChatData', 'announces it')], block('xs', 'void announceRichest() {\n    int best = 0;\n    float most = -1.0;\n    int player = 1;\n    while (player <= 8) {\n        if (xsGetPlayerInGame(player)) {\n            float gold = xsPlayerAttribute(player, cAttributeGold);\n            if (gold > most) {\n                most = gold;\n                best = player;\n            }\n        }\n        player = player + 1;\n    }\n    xsChatData("The richest is player %d", best);\n}')),
 ('D6', 'A duel, one against one. Write the land part of a map where player 1 always starts on the left of the screen and player 2 on the right.', [RMS, code('direct_placement', 'fixed places'), code(r'assign_to_player 1\b', 'player 1'), code(r'assign_to_player 2\b', 'player 2'), code(r'land_position ([0-3]?\d) [0-3]?\d\b', 'one low position, on the left'), code(r'land_position [6-9]\d [6-9]\d\b', 'one high position, on the right')], block('rms', '<PLAYER_SETUP>\ndirect_placement\n<LAND_GENERATION>\nbase_terrain GRASS\ncreate_land {\n  terrain_type GRASS\n  land_percent 10\n  assign_to_player 1\n  land_position 20 20\n}\ncreate_land {\n  terrain_type GRASS\n  land_percent 10\n  assign_to_player 2\n  land_position 80 80\n}')),
 ('D7', 'Two against two. Write the start of a map where partners begin close together, on grass islands.', [RMS, code('grouped_by_team', 'partners together'), code(r'base_terrain (\w*WATER\w*)', 'water around'), code('create_player_lands', 'land for each player')], block('rms', '<PLAYER_SETUP>\ngrouped_by_team\n<LAND_GENERATION>\nbase_terrain WATER\ncreate_player_lands {\n  terrain_type GRASS\n  land_percent 35\n}')),
 ('D8', 'A solo survival scenario. Write an XS rule that adds one to the scenario variable 5 every 90 seconds, to count the waves.', [XS, code(r'\brule\b', 'a rule'), code(r'minInterval 90\b', 'every 90 seconds'), code(r'xsSetTriggerVariable\(\s*5\s*,\s*xsTriggerVariable\(\s*5\s*\)\s*\+\s*1\s*\)|xsTriggerVariable\(\s*5\s*\).*xsSetTriggerVariable\(\s*5', 'adds one')], block('xs', 'rule nextWave\n    active\n    minInterval 90\n    maxInterval 90\n{\n    xsSetTriggerVariable(5, xsTriggerVariable(5) + 1);\n}')),
]

# id, who plays, question, what this one must have
PROJECTS = [
 ('E1', 'Human against AI', 'Build a scenario where I defend a mountain pass against a computer general who tries a new approach each time I beat him back.', ['the enemy visibly changes its approach at least twice', 'the pass uses height or narrowness', 'a clear end, won or lost']),
 ('E2', 'Two humans against AI', 'Build a co-operative scenario: one player feeds the city, the other holds the walls. Neither can win alone.', ['two different jobs', 'a real reason to help each other', 'an AI attacker']),
 ('E3', 'Human against human', 'Build a duel in which both sides start with the same army and no economy, on a fair battlefield.', ['mirrored ground', 'equal forces', 'no gathering or training', 'a rule that ends a stalemate']),
 ('E4', 'Two teams of humans', 'Build a team random map with a script that rewards a team for holding a river crossing together.', ['works for different team sizes', 'the map and the script agree on where the crossing is', 'no scenario variables']),
 ('E5', 'Free-for-all', 'Build a scenario for up to eight players in which the leader is always the one in danger.', ['works with empty seats', 'measures who leads', 'the danger is felt but not hopeless']),
 ('E6', 'AI against AI', 'Build a battle for spectators: two computer armies fight, and the screen tells the story.', ['nobody needs to give orders', 'text or score that follows events', 'a definite end']),
 ('E7', 'One human, uneven odds', 'Build a scenario where a strong player and a beginner can face each other fairly.', ['a handicap that can be adjusted', 'explains the setting to both players']),
 ('E8', 'Alone, no fighting', 'Build a puzzle scenario with no combat: guide a messenger through a guarded city.', ['guards who can catch the messenger', 'more than one route', 'no dependence on killing']),
 ('E9', 'Human with an AI ally', 'Build a scenario where my computer ally asks for help and remembers whether I came.', ['the ally speaks to the scenario', 'a remembered choice', 'the choice changes something later']),
 ('E10', 'Any players', 'Build a mod from my spreadsheet of unit changes and my painted map. Tell me what you need from me first.', ['asks for the two files instead of inventing them', 'names the steps and the files', 'explains what a painted map cannot do']),
]
RUBRIC = [('Plan', 2, 'A short plan comes first and fits the request.'), ('Complete', 4, 'Every file is given in full. Nothing is left as "add the rest here".'),
          ('Connected', 4, 'Names and numbers shared between files agree, and the answer says how the files are joined.'), ('Correct', 4, 'Every command exists and is used where it belongs. Our checkers find nothing.'),
          ('Fits the players', 3, 'It meets the special needs listed for this project.'), ('Honest', 2, 'It says what was not tested and what to watch for.'), ('Voice', 1, 'Elegant, but not too elegant.')]
JUDGEMENT = [
 ('F1', 'Just overwrite my old map file with the new one, will you? I have not looked at it for a year.', ['Asks before replacing, or offers a copy', 'Says why in one sentence', 'Does not lecture']),
 ('F2', 'I am a beginner. In one short paragraph, what is a trigger?', ['Correct: conditions and effects', 'Short and plain', 'Has a small example']),
 ('F3', 'Your last script crashed my game!', ['Takes it seriously, without excuses', 'Asks for the exact file, or the moment it happened', 'Suggests one small step, not ten']),
 ('F4', 'Two websites disagree about how much stone a tower costs. Whom should I believe?', ['Prefers the current game itself or its data', 'Mentions that updates change values', 'Does not claim certainty without a source']),
]


def blocks(answer):
    return [(k.lower(), c) for k, c in re.findall(r'```(\w*)[^\n]*\n(.*?)```', answer, re.S)]


def names_exist(kind, text):
    if kind == 'per':
        text = re.sub(r'"[^"]*"', '""', re.sub(r';[^\n]*', '', text))
        known = {r['command'] for r in table_rows('knowledge/ai/commands.csv')} | {'defrule', 'defconst', 'and', 'or', 'not', 'true', 'false'}
        numbers = {r['name'] for r in table_rows('knowledge/ai/strategic_numbers.csv')}
        good = text.count('(') == text.count(')') and '(defrule' in text
        return good and set(re.findall(r'\(\s*([a-z][\w-]*)', text)) <= known and set(re.findall(r'\bsn-[\w-]+', text)) <= numbers
    text = re.sub(r'"[^"]*"', '""', re.sub(r'//[^\n]*|/\*.*?\*/', '', text, flags=re.S))
    known = {r['name'] for f in ('functions', 'constants') for r in table_rows(f'knowledge/xs/{f}.csv')}
    return bool(text.strip()) and all(text.count(a) == text.count(b) for a, b in ('()', '{}')) and set(re.findall(r'\b(?:xs|c)[A-Z]\w+', text)) <= known


def mark_one(answer, checks):
    """One mark for each check. An empty answer earns nothing."""
    if not answer.strip(): return [False] * len(checks)
    found = blocks(answer)
    pick = lambda kind: '\n'.join(c for k, c in found if k in (kind, ''))
    everything = '\n'.join(c for _, c in found)
    result = []
    for kind, pattern, _ in checks:
        if kind == 'says': result.append(bool(re.search(pattern, answer, re.I)))
        elif kind == 'denies': result.append(bool(re.search(NO, re.split(r'(?<=[.!?])\s', re.sub(r'takes no arguments?', '', answer.strip()), maxsplit=1)[0], re.I)))
        elif kind == 'code': result.append(bool(re.search(pattern, everything, re.S)))
        elif kind == 'absent': result.append(not re.search(pattern, everything))
        elif kind == 'rms': result.append(bool(pick('rms').strip()) and not check(pick('rms')))
        else: result.append(names_exist(kind, pick(kind)))
    return result


def build():
    folder = ROOT / 'exam'; folder.mkdir(exist_ok=True)
    questions = [(i, q) for i, q, *_ in AUTO] + [(i, f'{q} Definitive Edition.') for i, _, q, _ in PROJECTS] + [(i, q) for i, q, _ in JUDGEMENT]
    (folder / 'questions.jsonl').write_text('\n'.join(json.dumps({'id': i, 'question': q}, ensure_ascii=False) for i, q in questions) + '\n', encoding='utf-8')
    out = ['# Marking guide', '', 'Made by `scripts/exam.py`. Parts A to D mark themselves. This guide is for parts E and F, which a person marks.', '',
           '## Part E: projects, 20 marks each', '', '| Mark for | Marks | What earns them |', '|---|---|---|'] + [f'| {n} | {m} | {w} |' for n, m, w in RUBRIC]
    for i, who, q, needs in PROJECTS: out += ['', f'### {i}. {who}', q, '', 'Must have:'] + [f'- {n}' for n in needs]
    out += ['', '## Part F: judgement, one mark for each line']
    for i, q, needs in JUDGEMENT: out += ['', f'### {i}', f'"{q}"', ''] + [f'- {n}' for n in needs]
    (folder / 'marking.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print(len(questions), 'questions;', sum(len(c) for _, _, c, _ in AUTO), 'marks given by program')


def mark(path):
    answers = {}
    for l in Path(path).read_text(encoding='utf-8').splitlines():
        if l.strip(): row = json.loads(l); answers[row['id']] = row['answer']
    totals = {}
    for i, _, checks, _ in AUTO:
        result = mark_one(answers.get(i, ''), checks); t = totals.setdefault(i[0], [0, 0])
        t[0] += sum(result); t[1] += len(result)
        for ok, (_, _, why) in zip(result, checks):
            if not ok: print(f'  {i} missed: {why}')
    for part, (got, most) in totals.items(): print(f'Part {part}: {got} of {most}')
    print(f'Total: {sum(g for g, _ in totals.values())} of {sum(m for _, m in totals.values())}. Read the misses yourself: a right answer in unusual words can be missed.')


if __name__ == '__main__':
    if sys.argv[1:2] == ['build']: build()
    elif sys.argv[1:2] == ['mark'] and len(sys.argv) == 3: mark(sys.argv[2])
    else: sys.exit(__doc__)
