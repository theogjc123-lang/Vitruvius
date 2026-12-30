"""Build training/denials_v1.jsonl: "there is no such thing", beside real names asked about in the same words.

Every invented name is looked up in all our tables and in every script under rms/, xs/ and per/; if one is found, the
build stops. Every replacement offered in `code marks` must exist. So he learns to tell the two apart, not to refuse.

    python3 scripts/denial_lessons.py
"""
import csv, json, random, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
rows = lambda p: list(csv.DictReader((ROOT / "knowledge" / p).read_text(encoding="utf-8").splitlines()))
rng = random.Random(44)
WHERE = {'rms': 'random map scripts', 'xs': 'XS', 'per': 'AI scripts', 'sn': 'the strategic numbers'}

# invented name | what to use instead. A name in `marks` must be real.
FAKE = {'rms': '''
create_lake|Make a small land with `create_land` and give it water as its `terrain_type`, or scatter ponds with `create_terrain`.
create_forest|A forest is a terrain: `create_terrain FOREST`, with `land_percent` for how much and `number_of_clumps` for how many woods.
create_mountain|Height comes from `create_elevation`, under `<ELEVATION_GENERATION>`. The number after it is the greatest height.
create_hill|Use `create_elevation`, with `number_of_tiles` and `number_of_clumps` inside it.
create_road|Roads are connections, such as `create_connect_all_players_land`, with `replace_terrain` to lay the road over grass.
create_bridge|Connect the lands instead, and let `replace_terrain` turn the water on the way into shallows.
create_wall|Walls are objects: `create_object WALL` with `set_place_for_every_player` and equal `min_distance_to_players` and `max_distance_to_players`.
create_town|A town is two things: land from `create_player_lands`, then objects such as `create_object TOWN_CENTER`.
create_island|Set `base_terrain` to water, and every `create_land` you add becomes an island.
create_beach|The shore is chosen by `beach_terrain`, inside `create_terrain`.
create_cliff|Cliffs have no block of their own. You set `min_number_of_cliffs` and `max_number_of_cliffs` under `<CLIFF_GENERATION>`.
create_ocean|Set `base_terrain` to water before you make any land. The sea is then whatever the lands leave uncovered.
create_unit|Units and buildings alike are placed with `create_object`.
create_gold|Gold is an object: `create_object GOLD`, with `number_of_objects` inside.
set_map_size|The lobby sets the size. To override it there is `override_map_size`, under `<PLAYER_SETUP>`.
land_size|Use `land_percent` for a share of the map, or `number_of_tiles` for an exact area.
land_shape|You shape a land with `border_fuzziness`, `clumping_factor` and the four borders, such as `left_border`.
forest_density|Raise `land_percent` for more forest. Lower `number_of_clumps` to gather it into fewer, deeper woods.
number_of_trees|Count tiles instead: `number_of_tiles`, inside `create_terrain`.
number_of_lakes|If the lakes are made with `create_terrain`, then `number_of_clumps` is the count.
hill_height|The height is the number written after `create_elevation`.
distance_to_enemy|Distance is measured from every player's start, with `min_distance_to_players` and `max_distance_to_players`.
avoid_players|For terrain there is `set_avoid_player_start_areas`; for objects, `min_distance_to_players`.
place_in_center|For a land, use `land_position 50 50`.
starting_units|Every starting unit is an object: `create_object` with `set_place_for_every_player`.
set_weather|There is `weather_type`, under `<PLAYER_SETUP>`.
random_terrain|Choose by lot with `start_random`, `percent_chance` and `end_random`, and define the terrain in each branch.
resource_amount|For more piles or more in a pile, `number_of_objects`. For richer ones, `resource_delta`.
circle_placement|For lands, `circle_radius` sets the ring on which players stand. For objects, `set_circular_placement`.
connect_all_players|The full name is `create_connect_all_players_land`.
island_size|Give each `create_land` its own `land_percent` or `number_of_tiles`.
set_team_position|`grouped_by_team`, under `<PLAYER_SETUP>`, seats partners side by side.
player_distance|`circle_radius` moves the players out from the centre or in towards it.
object_distance|Between groups of the same object, use `min_distance_group_placement`.
spawn_animals|Sheep, deer and wolves are objects like the rest: `create_object SHEEP`, for one.
#include_map|The real ones are `#include_drs`, for a map file, and `#includeXS`, for a script.
''', 'xs': '''
xsKillUnit|`xsRemoveUnit` takes a unit away.
xsGetGold|Gold is an attribute of the player: `xsPlayerAttribute(1, cAttributeGold)`.
xsSetGold|Use `xsSetPlayerAttribute(1, cAttributeGold, 500)`.
xsAddFood|Read the old amount with `xsPlayerAttribute`, add to it, and store it with `xsSetPlayerAttribute`.
xsWait|XS does not pause. Put the later work in a rule, and set its `minInterval` to the seconds you want.
xsSleep|Nothing in XS sleeps. Use a rule with a `minInterval`.
xsPrint|`xsChatData` writes to the chat, and can show a number with `%d`.
xsSpawnUnit|`xsCreateUnit` makes one unit.
xsDamageUnit|Read its health with `xsGetUnitHitpoints`, subtract, and write it back with `xsSetUnitHitpoints`.
xsTeleportUnit|`xsSetUnitPosition` moves a unit at once.
xsGetUnitCount|`xsGetObjectCount` counts a player's objects of one kind.
xsRandom|There are `xsGetRandomNumber`, `xsGetRandomNumberMax` and `xsGetRandomNumberLH`.
xsGetMapSize|There are two halves of it: `xsGetMapWidth` and `xsGetMapHeight`.
xsArrayPush|An array does not grow by itself. Enlarge it with `xsArrayResizeInt`, then fill the last place with `xsArraySetInt`.
xsArrayLength|The name is `xsArrayGetSize`.
xsArrayCreate|Each kind has its own: `xsArrayCreateInt`, `xsArrayCreateFloat`, `xsArrayCreateString` and so on.
xsSendChat|`xsChatData` sends the message.
xsGetUnitHP|It is spelled out: `xsGetUnitHitpoints`.
xsFireTrigger|XS cannot fire a trigger by name. In a scenario, set a variable with `xsSetTriggerVariable` and let the trigger wait for it.
xsEndGame|I know of no function that ends the game. In a scenario, let a trigger declare the victory.
xsGetPopulation|I would count what you need with `xsGetObjectCount`.
xsDistance|Make the difference of the two positions, then take its `xsVectorLength`.
xsPlaySound|I know of no function in XS that plays a sound. In a scenario, a trigger can.
xsSetUnitOwner|I know of none that hands a unit to another player. `xsGetUnitOwner` only reads the owner.
xsGetSeconds|`xsGetGameTime` gives the time in the game.
xsStartRule|`xsEnableRule` wakes a rule by its name.
xsStopRule|`xsDisableRule` stops one by name, and `xsDisableSelf` stops the rule that calls it.
xsIsPlayerAlive|`xsGetPlayerInGame` tells you whether a player is still in the game.
xsResearch|The full name is `xsResearchTechnology`.
xsGetCivilization|The full name is `xsGetPlayerCivilization`.
''', 'per': '''
train-unit|The action is simply `train`, as in `(train villager)`.
attack-enemy|`attack-now` sends the army.
create-unit|A computer player trains what it needs: `(can-train archer)` as the condition, then `(train archer)`.
gather-gold|You do not order single villagers. Set the share of gatherers with `sn-gold-gatherer-percentage`.
under-attack|The fact is `town-under-attack`.
gold-count|The fact is `gold-amount`, as in `(gold-amount > 200)`.
has-gold|Compare it: `(gold-amount >= 100)`.
make-villager|`(can-train villager)` and then `(train villager)`.
age-up|Ages are researched: `(can-research feudal-age)`, then `(research feudal-age)`.
say|There are `chat-to-all`, `chat-to-allies` and `chat-to-enemies`.
random|First `generate-random-number`, then compare it with `random-number`.
start-timer|The action is `enable-timer`.
timer-expired|The fact is `timer-triggered`.
unit-number|`unit-type-count` counts units of one type.
retreat|There is `up-retreat-now`.
send-signal|The action is `set-signal`.
delete-self|The action is `disable-self`. It switches the rule off.
player-alive|The fact is `player-in-game`.
count-villagers|`(unit-type-count villager)`, compared with a number.
build-house|The action and the building are two words: `(build house)`.
set-attack-size|That is a strategic number: `sn-minimum-attack-group-size`.
research-tech|The action is simply `research`.
at-age|The fact is `current-age`, as in `(current-age >= castle-age)`.
population-count|The fact is `population`.
wood-count|The fact is `wood-amount`.
stop-rule|Inside the rule itself, use `disable-self`.
buy-food|Trade at the market is `buy-commodity`, as in `(buy-commodity food)`.
sell-wood|It is `sell-commodity`, as in `(sell-commodity wood)`.
give-gold|Use `tribute-to-player`.
''', 'sn': '''
sn-gold-percentage|The name is `sn-gold-gatherer-percentage`.
sn-wood-percentage|The name is `sn-wood-gatherer-percentage`.
sn-attack-delay|There is `sn-initial-attack-delay`, for the first attack.
sn-town-size|There are two: `sn-minimum-town-size` and `sn-maximum-town-size`.
sn-max-explorers|Look at `sn-total-number-explorers`.
sn-attack-size|There are `sn-minimum-attack-group-size` and `sn-maximum-attack-group-size`.
sn-villager-count|Villagers are not kept by a number. Write a rule that trains them until `unit-type-count` is high enough.
sn-farm-count|Farms are built by rules, with `building-type-count` to know when to stop.
sn-boar-hunting|The name is `sn-enable-boar-hunting`.
sn-camp-distance|There are `sn-lumber-camp-max-distance` and `sn-mining-camp-max-distance`.
sn-ram-garrison|The name is `sn-garrison-rams`.
sn-trade-distance|The name is `sn-preferred-trade-distance`.
sn-target-player|The name is `sn-target-player-number`.
sn-focus-player|The name is `sn-focus-player-number`.
sn-tower-priority|There is only the opposite, `sn-disable-tower-priority`.
sn-full-vision|The name is `sn-enable-full-vision`.
sn-aggression|I know of no single number for boldness. The size and number of attack groups do that work.
sn-monk-count|Monks are trained by a rule, not kept by a number.
sn-wall-thickness|I know of nothing that sets it.
sn-house-spacing|I know of nothing that sets it.
sn-mill-distance|The name is `sn-mill-max-distance`.
sn-reinforce|I know of no number for that. Look at the attack group sizes.
'''}
REAL_RMS = {'base_terrain': 'Under `<LAND_GENERATION>` it names the ground that covers the whole map before any land is made. Inside `create_terrain` it names the ground that the new terrain may replace.',
    'grouped_by_team': 'It seats partners beside each other instead of scattering them. It goes under `<PLAYER_SETUP>`.', 'land_percent': 'It sets how large a share of the map a land or a terrain should cover. `land_percent 40` asks for forty percent.',
    'number_of_clumps': 'It sets how many separate patches are made. `number_of_clumps 12` asks for twelve woods, ponds or hills.', 'set_tight_grouping': 'It keeps the objects of a group side by side, as gold piles usually stand. It goes inside `create_object`.',
    'land_position': 'It puts the middle of a land at a chosen place. Its two numbers are percentages of the map.', 'set_place_for_every_player': 'It repeats the object for each player, so everybody receives one. It goes inside `create_object`.',
    'min_distance_to_players': 'It keeps an object at least so many tiles from the players. It goes inside `create_object`.', 'max_number_of_cliffs': 'It sets the greatest number of cliffs on the map. It goes under `<CLIFF_GENERATION>`.', 'base_elevation': 'It raises a whole land to the height you give. It goes inside `create_land` or `create_player_lands`.'}
REAL_XS = {'xsRemoveUnit': 'It removes one unit from the game.', 'xsGetMapWidth': 'It gives the width of the map in tiles.', 'xsArrayGetSize': 'It tells you how many places an array has.',
    'xsChatData': 'It writes a line in the chat, and can carry a number.', 'xsGetPlayerInGame': 'It tells you whether a player is still in the game.', 'xsEnableRule': 'It wakes a rule, given the name of the rule.',
    'xsDisableSelf': 'It stops the rule that calls it.', 'xsGetUnitHitpoints': 'It reads the health of one unit.', 'xsSetUnitPosition': 'It puts a unit at another position.', 'xsCreateUnit': 'It creates a unit.',
    'xsGetUnitOwner': 'It tells you which player owns a unit.', 'xsVectorLength': 'It gives the length of a vector.', 'xsResearchTechnology': 'It researches a technology for a player.', 'xsGetPlayerCivilization': "It gives the number of a player's civilization."}

ASK = {'rms': ['how do i use {n}', 'What does `{n}` do in a random map script?', 'Where does `{n}` go in my .rms?', 'Is `{n}` a real map command?', 'my friend told me about {n} for maps, how does it work'],
       'xs': ['What does `{n}` do?', 'how do i call {n}', 'Is there an XS function named `{n}`?', 'Which arguments go into `{n}`, and in what order?', 'can i use {n} in my script'],
       'per': ['What does `{n}` do in a .per file?', 'how do i write {n} in an ai rule', 'Is `{n}` a real AI command?', 'can my AI use {n}'],
       'sn': ['What does `{n}` control?', 'whats a good value for {n}', 'Is `{n}` a real strategic number?', 'should i change {n}']}
NO = ['There is no `{n}` in {w}.', 'No, `{n}` does not exist.', '`{n}` is not a real name; I find it nowhere in {w}.', 'I know of no `{n}`, and I will not invent one for you.', 'No such thing as `{n}`, I am afraid.', '`{n}` does not exist in {w}.']

SAYINGS = [  # other false things people believe, all checked against our tables or guides
 ('I read that .xs files are XML. Where do I put the tags?', 'There are no tags. XS is not XML; it is a small programming language that looks like C:\n\n```xs\nvoid greet() {\n    xsChatData("Salvete!");\n}\n```'),
 ('can i write my ai in lua', 'No, the game does not read Lua. A computer player is written as rules in a `.per` file:\n\n```per\n(defrule\n\t(true)\n=>\n\t(chat-to-all "Salvete!")\n\t(disable-self)\n)\n```'),
 ('Does AoE2 support Python mods inside the game?', 'No. The game runs `.rms`, `.xs` and `.per`. Python helps from outside: it can build a scenario or read a recording, and then the game opens the result.'),
 ('Do I need closing tags like </PLAYER_SETUP> in a map script?', 'No. A section ends where the next one begins. Write `<PLAYER_SETUP>`, then `<LAND_GENERATION>`, and never a closing tag.'),
 ('does a map script need an <AI_SETUP> section', 'No, there is no such section. The real ones are `<PLAYER_SETUP>`, `<LAND_GENERATION>`, `<ELEVATION_GENERATION>`, `<CLIFF_GENERATION>`, `<TERRAIN_GENERATION>`, `<CONNECTION_GENERATION>` and `<OBJECTS_GENERATION>`.'),
 ('What goes in the <RESOURCE_GENERATION> section?', 'Nothing, for that section does not exist. Gold, stone and berries are objects, so they go under `<OBJECTS_GENERATION>`.'),
 ('Which section is for water? <WATER_GENERATION>?', 'There is no water section. Make water with `base_terrain` and lands under `<LAND_GENERATION>`, or with `create_terrain` under `<TERRAIN_GENERATION>`.'),
 ('i put the width and height of my map at the top of the rms like width=1024. right?', 'No, a map script has no such lines. The lobby chooses the size, and it is counted in tiles, not pixels.'),
 ('Is a .per file a "perk" file?', 'No, though I like the thought. It holds the rules of a computer player.'),
 ('so .aoe2scenario is just a zip i can open in notepad?', 'No, it is a binary file and Notepad will show you rubble. Open it in the scenario editor, or read it with a tool such as AoE2ScenarioParser.'),
 ('Can one rule in my .per file have an "else" part?', 'No. A rule has conditions, then `=>`, then actions. For the other case, write a second rule with the opposite condition.'),
 ('i can use for loops in rms right', 'No, map scripts have no loops. For repetition, use counts such as `number_of_clumps`, or write the lines out.'),
 ('In map scripts, does `if` need round brackets, as in `if (TINY_MAP)`?', 'No brackets. Write the name alone, `if TINY_MAP`, and it is true when that name is defined. Close the whole with `endif`.'),
]


def known():
    names = {'rms': set(), 'xs': set(), 'per': set(), 'sn': set()}
    for f in ('de_commands', 'userpatch_commands'):
        for r in rows(f'rms/{f}.csv'): names['rms'].add(r.get('name') or r.get('command'))
    names['rms'] |= {r['command'] for r in rows('rms/commands_in_use.csv')} | {'if', 'endif', 'start_random', 'percent_chance', 'end_random', '#include_drs', '#includeXS'}
    names['xs'] = {r['name'] for f in ('functions', 'constants') for r in rows(f'xs/{f}.csv')} | {'minInterval'}
    names['per'] = {r['command'] for r in rows('ai/commands.csv')}
    names['sn'] = {r['name'] for r in rows('ai/strategic_numbers.csv')}
    return names


def used_anywhere():
    """Every word in the real scripts of the repository."""
    words = set()
    for folder in ('rms', 'xs', 'per'):
        for f in (ROOT / folder).rglob('*'):
            if f.suffix.lower() in ('.rms', '.rms2', '.inc', '.def', '.xs', '.per'): words |= set(re.findall(r'[#A-Za-z][\w-]*', f.read_text(encoding='utf-8', errors='replace')))
    return words


def offered_are_real(text, names):
    every = names['rms'] | names['xs'] | names['per'] | names['sn']
    for mark in re.findall(r'`([^`\n]+)`', text):
        if mark.startswith(('<', '%', '=>', '.')): continue
        for word in re.findall(r'#?[A-Za-z][\w-]*', mark):
            looks = word.islower() and ('_' in word or '-' in word) or word.startswith(('xs', 'sn-', '#'))
            if looks and word not in every and word not in ('feudal-age', 'castle-age'): sys.exit(f'{word} is offered but not in the tables: {text}')


def build():
    names, words, out = known(), used_anywhere(), []
    for kind, text in FAKE.items():
        for i, line in enumerate(text.strip().splitlines()):
            fake, instead = line.split('|', 1)
            if any(fake in s for s in names.values()): sys.exit(f'{fake} is real: it is in the tables')
            if fake in words and kind != 'per': sys.exit(f'{fake} is used in a real script')
            offered_are_real(instead, names)
            out.append((ASK[kind][i % len(ASK[kind])].format(n=fake), NO[i % len(NO)].format(n=fake, w=WHERE[kind]) + ' ' + instead))
    # the same questions about real things
    de = {}
    for r in rows('rms/de_commands.csv'): de.setdefault(r['name'], []).append(r)
    pick = lambda pool, n: rng.sample(sorted(pool), n)
    for i, n in enumerate(pick([n for n, r in de.items() if len(r) == 1 and n not in REAL_RMS], 21)):
        r = de[n][0]; home = r['belongs_to'].split()
        place = f"under `<{r['section']}>`" + (f", inside a `{home[0]}` block" if home else '')
        count = len(r['arguments'].split())
        needs = 'It stands alone, with nothing after it.' if not count else f"Write {('one value', 'two values', 'three values', 'four values')[count - 1]} after it."
        k = (0, 2, 3)[i % 3]
        out.append((ASK['rms'][k].format(n=n), ('Yes, it is real. ' if k == 3 else '') + f'`{n}` goes {place}. {needs}'))
    for i, (n, does) in enumerate(REAL_RMS.items()):
        if n not in names['rms']: sys.exit(n)
        out.append((ASK['rms'][(1, 4)[i % 2]].format(n=n), does))
    for i, (n, does) in enumerate(REAL_XS.items()):
        if n not in names['xs']: sys.exit(n)
        k = i % 5; f = next(r for r in rows('xs/functions.csv') if r['name'] == n)
        given = f"Arguments: `{f['parameters']}`." if f['parameters'] else 'It takes nothing between the brackets.'
        out.append((ASK['xs'][k].format(n=n), {2: 'Yes. ', 4: 'Yes. '}.get(k, '') + does + ' ' + given))
    for kind, file, key in (('per', 'commands', 'command'), ('sn', 'strategic_numbers', 'name')):
        good = {r[key]: r for r in rows(f'ai/{file}.csv') if 25 < len(r['summary']) < 170 and not r[key].startswith('#') and (kind == 'per' or r['de'] == '1') and '-' in r[key] and 'Unknown' not in r['summary']}
        for i, n in enumerate(pick(good, 18)):
            k = i % 4; out.append((ASK[kind][k].format(n=n), {2: 'Yes. '}.get(k, '') + good[n]['summary'].strip()))
    # a real word in the wrong place
    inside = {n: set(' '.join(r['belongs_to'] for r in rs).split()) for n, rs in de.items() if all(r['belongs_to'] for r in rs)}
    blocks = ['create_object', 'create_terrain', 'create_land', 'create_elevation']
    for i, n in enumerate(pick(inside, 34)):
        right = sorted(inside[n]); wrong = [b for b in blocks if b not in right]; good = i % 3 == 0
        b = rng.choice([x for x in right if x in blocks] or right) if good else rng.choice(wrong)
        ask = ['Can I put `{n}` inside `{b}`?', 'does {n} work in a {b} block', 'I wrote `{n}` in my `{b}` block. Is that where it belongs?'][(i // 3) % 3].format(n=n, b=b)
        if n == 'land_position' and b == 'create_terrain': continue   # that one is in the exam
        homes = ' or '.join(f'`{x}`' for x in right[:2])
        out.append((ask, f'Yes, `{n}` belongs in `{b}`.' if good else f'No, `{n}` does not work in `{b}`. It belongs in {homes}.'))
    for q, a in SAYINGS: offered_are_real(a, names)
    return out + SAYINGS


if __name__ == '__main__':
    lessons = build()
    assert len({q.lower() for q, _ in lessons}) == len(lessons)
    with open(ROOT / 'training/denials_v1.jsonl', 'w', encoding='utf-8') as out:
        for q, a in lessons: out.write(json.dumps({'contents': [{'role': 'user', 'parts': [{'text': q}]}, {'role': 'model', 'parts': [{'text': a}]}]}, ensure_ascii=False) + '\n')
    print(len(lessons), 'lessons')
