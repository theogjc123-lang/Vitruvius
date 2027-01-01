"""Build next_class/names_v1.jsonl and exam/names.jsonl: #const and #define, the names that the game already knows, and animals or mines that hold more, less, or something at all.

    python3 scripts/names_lessons.py                       build both
    python3 scripts/names_lessons.py mark answers.jsonl    one {"id": ..., "answer": ...} on each line

Rules: Zetnus's guide (`#const`, `#define`, `resource_delta`, `effect_amount`). Numbers: knowledge/units/halfon_de.json, looked up below. Nothing here was played in the game."""
import json, random, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import doctor, exam, library

rng = random.Random(126)
UNITS = json.loads((ROOT / 'knowledge/units/halfon_de.json').read_text(encoding='utf-8'))['units_buildings']
def no(name, number):
    """The number, if it is truly the number of that object."""
    assert UNITS[str(number)]['localised_name'] == name, (name, number, UNITS[str(number)]['localised_name']); return number
OUTLAW, DIRE, RABID, MONKEY, REEDS, DOLPHIN, HORSE, FLAG = no('Outlaw', 158), no('Dire Wolf', 89), no('Rabid Wolf', 202), no('Furious the Monkey Boy', 860), no('Tree (Reeds)', 1350), no('Dolphin', 61), no('Horse B', 1356), no('Flag A', 600)
rms = lambda code: f'```rms\n{code.strip()}\n```'
def beasts(name, groups=6, each=2, more='', far=30):
    return f'create_object {name} {{\n  number_of_groups {groups}\n  number_of_objects {each}\n  set_loose_grouping\n  set_gaia_object_only\n  min_distance_to_players {far}\n{more}}}'
def start(name, each, near, far, more=''):
    return f'create_object {name} {{\n  number_of_objects {each}\n  set_tight_grouping\n  set_gaia_object_only\n  set_place_for_every_player\n  min_distance_to_players {near}\n  max_distance_to_players {far}\n{more}}}'
OBJ = '<OBJECTS_GENERATION>\n'
MEAT = '  resource_delta 100\n'

# ---------------------------------------------------------------- what the two words are
WHAT = [
 ('whats the difference between #const and #define', 'A name and a flag. `#const ROAD_FUNGUS 39` gives the number 39 a name that you can use. `#define WINTER` raises a flag, with no number, and only `if WINTER` ever looks at it.'),
 ('What does `#define` do in a random map script?', 'It raises a flag. After `#define WINTER`, `if WINTER` is true, and that is all. It carries no number, so it cannot name a unit or a terrain. For that there is `#const`.'),
 ('What does `#const` do in an .rms file?', 'It gives a number a name: first the name, then the number, with a space between and no `=`.\n\n' + rms('#const ROAD_FUNGUS 39') + '\n\nFrom there on `ROAD_FUNGUS` means terrain 39. You need it only for things the game has no name for.'),
 ('I know a bit of C. Is `#define` in map scripts the same as in C?', 'No, and the likeness is a trap. In C `#define SIZE 10` gives SIZE the value 10. Here `#define` only raises a flag for `if`, and a number behind it is lost. What you want is `#const SIZE 10`.'),
 ('When do I use #define and when #const? One rule please.', 'Ask what stands before the name when you use it. If it is `if`, write `#define`. If it is a command, such as `create_object` or `base_terrain`, write `#const`.'),
 ('I see `#define AUTUMN` inside a start_random. What is it for?', 'It is how a map remembers a throw of the dice. The dice fall once, near the top, and raise one flag; later parts of the script ask for it, so that they all agree.\n\n' + rms('start_random\n  percent_chance 50 #define WINTER\n  percent_chance 50 #define AUTUMN\nend_random\n\n<LAND_GENERATION>\nif WINTER\n  base_terrain SNOW\nelse\n  base_terrain LEAVES\nendif') + '\n\nWithout the flag each part would throw for itself, and snow could fall on an autumn wood.'),
 ('Where in the script do #const and #define belong?', 'Above the first line that uses them. Most mapmakers put them at the very top, before `<PLAYER_SETUP>`, where the next reader will look for them.'),
 ('can i use a #const for a number of things, like how many wolves', 'In Definitive Edition, yes:\n\n' + rms('#const WOLF_PACKS 6\n\n' + OBJ + beasts('WOLF', 'WOLF_PACKS')) + '\n\nThe old game does not read it so: there a constant names things only, never an amount.'),
 ('Can one script give the same object two names with #const?', 'Yes. Several names may share one number. The reverse fails: a name that the game already knows cannot be given to another number.'),
 ('Do constants know whether they are a terrain or an object?', 'No. A `#const` holds a bare number, and the command before it decides what it means. 39 after `base_terrain` is a mossy road; after `create_object` it is a Cavalry Archer. So name them clearly: `ROAD_FUNGUS`, not `THING`.'),
 ('Is it `#const WINTER` or `#define WINTER` if I only want to write `if WINTER`?', '`#define WINTER`. It is a flag, so it needs no number.'),
 ('Do AI files have #const too?', 'They have their own word, in brackets:\n\n```per\n(defconst attack-size 12)\n```\n\nThe thought is the same, a name for a number. `#const` belongs to map scripts only.'),
]

# ---------------------------------------------------------------- what the game knows already
KNOWN = [
 ('Do I need a #const to place wolves?', 'No. `WOLF` is a name that the game already knows. Write `create_object WOLF` and be done.'),
 ('my script says #const DLC_TIGER 1137. do i need that', 'Not in Definitive Edition, which knows `DLC_TIGER` already. The line does no harm there, for the number is the right one. You may strike it out.'),
 ('Which animals can I place without defining them first?', 'In Definitive Edition these among others: `SHEEP`, `TURKEY`, `DLC_COW`, `DLC_GOAT`, `DLC_PIG`, `DLC_GOOSE`, `DEER`, `GAZELLE`, `BOAR`, `JAVELINA`, `DLC_RHINO`, `DLC_ELEPHANT`, `WOLF`, `JAGUAR`, `DLC_LION`, `DLC_TIGER`. The full list stands in the game\'s own `random_map.def`. What is not there needs a `#const`.'),
 ('I want outlaws on my map, but OUTLAW does nothing.', f'The game has no name for them, so give it one. The Outlaw is object {OUTLAW}:\n\n' + rms(f'#const OUTLAW {OUTLAW}\n\n' + OBJ + beasts('OUTLAW', 4, 3))),
 ('How do I place Dire Wolves?', f'The Dire Wolf is object {DIRE}. Give it a name of your own, which can clash with nothing:\n\n' + rms(f'#const GREAT_WOLF {DIRE}\n\n' + OBJ + beasts('GREAT_WOLF', 3, 1, far=40))),
 ('place dolphins in the sea for decoration', f'The Dolphin is object {DOLPHIN}, and I know no ready name for it, so the script makes one:\n\n' + rms(f'#const SEA_FRIEND {DOLPHIN}\n\n' + OBJ + 'create_object SEA_FRIEND {\n  number_of_groups 8\n  number_of_objects 1\n  set_gaia_object_only\n  terrain_to_place_on WATER\n}')),
 ('I wrote `#const WOLF 158` so that my wolves become outlaws. They are still wolves!', 'The game knew the name `WOLF` first, and a name that it knows cannot be given to another number. Use a name of your own:\n\n' + rms(f'#const BANDIT {OUTLAW}\n\n' + OBJ + beasts('BANDIT', 4, 3))),
 ('My effect_amount on Loom does nothing. I wrote RI_LOOM.', 'The name is good, but the game does not know it: no technology has a ready name in map scripts. Loom is number 22, so say it first:\n\n' + rms('#const RI_LOOM 22\n\n<PLAYER_SETUP>\neffect_amount SET_TECH_COST RI_LOOM AMOUNT_GOLD 10') + '\n\nNow Loom costs 10 gold.'),
 ('How do I find out whether the game already has a name for something?', 'Open `random_map.def` in the game\'s own folder of random maps. Whatever stands there can be used at once; everything else needs `#const` and its number. Or ask me, and I will look in my tables and say so if I am not sure.'),
 ('What is the number of the mossy road, and has it a name?', 'Terrain 39. Mapmakers give it one themselves:\n\n' + rms('#const ROAD_FUNGUS 39') + '\n\nThen `create_terrain ROAD_FUNGUS` lays it.'),
]

# ---------------------------------------------------------------- meat, and other things to be gathered
FOOD = [
 ('I want wolves to give meat when they are killed. How?', 'One line inside the block does it: `resource_delta`. They need no `#const`, for the game knows `WOLF`.\n\n' + rms(OBJ + beasts('WOLF', more=MEAT)) + '\n\nEach wolf now holds 100 food. A warning from Zetnus\'s guide: a villager who runs into a wolf and kills it drops the work you gave him and gathers the meat.'),
 ('can wolves have food on them in aoe2', 'In Definitive Edition and with UserPatch, yes. Put `resource_delta 100` inside `create_object WOLF`, and each carries 100 food. The old game without UserPatch does not know that command.'),
 ('I defined `#define WOLF_MEAT 100` but the wolves still give nothing.', 'Nothing in the script uses `WOLF_MEAT`, and `#define` would not keep the 100 anyway; it only raises a flag. The food belongs inside the wolves\' own block:\n\n' + rms(OBJ + beasts('WOLF', more=MEAT))),
 ('Do tigers and lions give meat too if I use resource_delta?', 'I expect so, but I have it in writing only for wolves. The tiger, the lion and the jaguar are of the same class of animal, so the same line is worth a try:\n\n' + rms(OBJ + beasts('DLC_TIGER', 5, 1, MEAT, 35)) + '\n\nPlay one game, kill one tiger, and you will know more than my books do.'),
 ('My boars should have more food than usual.', rms(OBJ + start('BOAR', 1, 16, 22, '  resource_delta 150\n')) + '\n\nThe number is added to what the boar already holds.'),
 ('make the gold mines poorer', 'A minus sign does it. Each pile here holds 100 less than usual:\n\n' + rms(OBJ + start('GOLD', 7, 12, 17, '  resource_delta -100\n'))),
 ('What does `resource_delta` do?', 'It adds to what an object holds: food, wood, gold or stone. `resource_delta 100` adds a hundred, `resource_delta -100` takes a hundred away. It stands inside `create_object`, and only UserPatch and Definitive Edition know it. On farms it does not work.'),
 ('I added resource_delta but in the scenario editor the gold looks the same as before.', 'That is the editor, not your script. The change does not show when a map is tested from there. Start a real game and click on the gold.'),
 ('Fish near the shore with more food please', rms(OBJ + 'create_object SHORE_FISH {\n  number_of_groups 10\n  number_of_objects 1\n  set_scaling_to_map_size\n  set_gaia_object_only\n  resource_delta 100\n}') + '\n\nEach holds 100 food more than usual.'),
 ('Could the dire wolves drop more food than the small ones?', f'Yes, for each block has its own `resource_delta`. The grey wolf has a ready name; the Dire Wolf is object {DIRE} and gets one from you.\n\n' + rms(f'#const GREAT_WOLF {DIRE}\n\n' + OBJ + beasts('WOLF', more='  resource_delta 50\n') + '\n\n' + beasts('GREAT_WOLF', 3, 1, '  resource_delta 200\n', 40)) + '\n\nThe guide promises this for wolves; whether the Dire Wolf obeys as well, one hunt will show.'),
 ('I want a survival map where players hunt wolves for food. Is that a good idea?', 'A fine idea for a cold land, with one thorn in it: villagers who meet a wolf with meat on it stop their work to gather. So keep the packs well away from the towns, and let the hunt be a journey.\n\n' + rms(OBJ + beasts('WOLF', 10, 3, MEAT, 45))),
 ('How much food can I give one animal with resource_delta?', 'Far more than you need. Definitive Edition counts to about two thousand million. UserPatch runs over at 32,767. Between 50 and 300 the game still feels like the game.'),
 ('Some games the animals should be rich and some games poor. How?', 'Throw the dice once, raise a flag, and ask for it where the animals stand:\n\n' + rms('start_random\n  percent_chance 50 #define RICH_HUNT\nend_random\n\n' + OBJ + 'create_object DEER {\n  number_of_objects 4\n  set_loose_grouping\n  set_gaia_object_only\n  set_place_for_every_player\n  min_distance_to_players 14\n  max_distance_to_players 22\n  if RICH_HUNT\n    resource_delta 60\n  else\n    resource_delta -40\n  endif\n}') + '\n\nHere `#define` is the right word: `RICH_HUNT` is a question, not a number.'),
 ('I want one name for the predator, tigers in the jungle and wolves in the snow.', 'This is where both words work together. `#define` remembers the weather, and `#const` gives one name to a different beast in each:\n\n' + rms(f'start_random\n  percent_chance 50 #define WINTER\nend_random\n\nif WINTER\n  #const MY_LAND 32\n  #const MY_BEAST {no("Grey Wolf", 126)}\nelse\n  #const MY_LAND 0\n  #const MY_BEAST {no("Tiger", 1137)}\nendif\n\n<LAND_GENERATION>\nbase_terrain MY_LAND\n\n' + OBJ + beasts('MY_BEAST')) + '\n\nTerrain 32 is snow and 0 is grass. The blocks below need not know which it was.'),
]

# ---------------------------------------------------------------- mix-ups to be mended
THINGS = [('BANDIT', OUTLAW, 'Outlaws', beasts('BANDIT', 4, 3)), ('SICK_WOLF', RABID, 'Rabid Wolves', beasts('SICK_WOLF', 5, 2)), ('REEDS', REEDS, 'reeds', 'create_object REEDS {\n  number_of_objects 40\n  set_gaia_object_only\n  terrain_to_place_on SHALLOW\n}'),
          ('MONKEY_BOY', MONKEY, 'the Monkey Boy', beasts('MONKEY_BOY', 1, 1)), ('LOOSE_HORSE', HORSE, 'horses', beasts('LOOSE_HORSE', 4, 1, far=20)), ('BANNER', FLAG, 'flags', beasts('BANNER', 6, 1))]
GROUNDS = [('ROAD_FUNGUS', 39, 'mossy road', 'GRASS'), ('ROAD_SNOW', 38, 'snowy road', 'SNOW')]
def mixups():
    out, asks = [], ['There is not one {} on my map. Why?', 'Where are my {}? They never appear.', 'why dont the {} show up', 'I was promised {} and see none. What have I done wrong?', 'This should place {}. It does not.', 'pls fix, no {} anywhere']
    wounds = [lambda n, k: (f'#define {n} {k}', f'`#define` only raises a flag for `if`, and the number behind it is lost. To give {k} a name the word is `#const`.'),
              lambda n, k: (f'#const {n} = {k}', 'There is no `=` in a `#const`. Only a space stands between the name and the number.'),
              lambda n, k: (f'#const {k} {n}', 'The two had changed places. The name comes first and the number after it.'),
              lambda n, k: (f'const {n} {k}', 'The `#` is missing, and without it the word means nothing to the game.')]
    pairs = [(t, w) for w in range(len(wounds)) for t in THINGS]
    for m, ((name, k, called, block), w) in enumerate(pairs):
        bad, why = wounds[w](name, k); good = f'#const {name} {k}'
        if w and m % 2: continue
        out.append((asks[m % len(asks)].format(called) + '\n' + rms(f'{bad}\n\n{OBJ}{block}'), why + '\n\n' + rms(f'{good}\n\n{OBJ}{block}')))
    for (name, k, called, soil), ask in zip(GROUNDS, ('The {} is missing from my map. What is wrong?', 'no {} on the map, whats broken')):
        patch = f'<TERRAIN_GENERATION>\ncreate_terrain {name} {{\n  base_terrain {soil}\n  land_percent 3\n  number_of_clumps 10\n}}'
        out.append((ask.format(called) + '\n' + rms(f'#define {name} {k}\n\n{patch}'), f'`#define` raises a flag and keeps no number. `#const` is the word that says "{name} is terrain {k}".\n\n' + rms(f'#const {name} {k}\n\n{patch}')))
    for flag, a, b, ask in (('WINTER', 'SNOW', 'GRASS', 'It never snows on my map. Help?'), ('DROUGHT', 'DESERT', 'GRASS', 'The drought never comes, always grass')):
        body = f'<LAND_GENERATION>\nif {flag}\n  base_terrain {a}\nelse\n  base_terrain {b}\nendif'
        out.append((ask + '\n' + rms(f'#const {flag}\n\n{body}'), f'`#const` wants a number, and `{flag}` has none: it is a flag, and only `if` asks for it. The word for that is `#define`.\n\n' + rms(f'#define {flag}\n\n{body}')))
    out.append(('I get 0 wolves with this\n' + rms('#define PACKS 6\n\n' + OBJ + beasts('WOLF', 'PACKS')), '`#define` keeps no number, so `PACKS` stands for nothing. In Definitive Edition `#const` can hold an amount:\n\n' + rms('#const PACKS 6\n\n' + OBJ + beasts('WOLF', 'PACKS'))))
    out.append(('whats wrong here, there should be outlaws\n' + rms('#define OUTLAW\n\n' + OBJ + beasts('OUTLAW', 4, 3)), f'You raised a flag called `OUTLAW`, but the game still does not know which object is meant. It needs the number, and the Outlaw is {OUTLAW}.\n\n' + rms(f'#const OUTLAW {OUTLAW}\n\n' + OBJ + beasts('OUTLAW', 4, 3))))
    return out


def lessons():
    made = WHAT + KNOWN + FOOD + mixups()
    for q, a in made:
        assert not library.faults(a, q), (q, library.faults(a, q))
        for kind, code in library.FENCE.findall(a):
            if kind == 'rms': assert not [f for f in doctor.examine(code)], (q, doctor.examine(code))
    for q, a in mixups():          # the Doctor must see every wound that the lesson speaks of
        assert doctor.naming(library.FENCE.findall(q)[0][1]), q
    assert len({q for q, _ in made}) == len(made); rng.shuffle(made); return made


# ---------------------------------------------------------------- the exam: other words, other things than the lessons
says, code, absent = exam.says, exam.code, exam.absent
ASK = [
 ('N1', 'In one sentence each: what is `#define` for in a map script, and what is `#const` for?', [says(r'#define[^#]{0,120}(flag|condition|\bif\b|label)', 'a flag for if'), says(r'#const[^\n]{0,120}(number|\bID\b|identifier)', 'a name for a number')]),
 ('N2', 'My script begins with `#define VULTURE_BIRD 917` and then `create_object VULTURE_BIRD`. No bird is seen. Mend it.', [code(r'#const\s+VULTURE_BIRD\s+917', 'the right word'), absent(r'#define', 'the wrong word is gone')]),
 ('N3', 'I want `if SANDSTORM` to be true in about a third of all games. Write the lines that decide it.', [code(r'start_random.*percent_chance\s+3[0-5]\s+#define\s+SANDSTORM.*end_random', 'the dice raise a flag'), absent(r'#const', 'no number is given')]),
 ('N4', 'Put 5 packs of 3 wolves on my map, at least 35 tiles from the players, and let each wolf carry 80 food.', [exam.RMS, code(r'create_object\s+WOLF\b', 'by its ready name'), code(r'resource_delta\s+80\b', 'the food'), absent(r'#(const|define)\s+WOLF\b', 'no needless definition')]),
 ('N5', 'Every pile of stone near the towns should hold 60 less than usual. Write the block: 5 stone for each player.', [exam.RMS, code(r'create_object\s+STONE\b.*resource_delta\s+-60\b', 'less, not more')]),
 ('N6', 'I wrote `#const DEER 48` so that my deer turn into boars. Will that work?', [exam.denies('says no'), says(r'already|predefined|knows|own name|another name', 'why')]),
 ('N7', 'Is `#const TOWER_COUNT = 4` right?', [exam.denies('says no'), code(r'#const\s+TOWER_COUNT\s+4', 'without the sign')]),
 ('N8', 'The Stork is object 1028 and has no ready name that I know of. Place 6 single storks, belonging to nobody.', [exam.RMS, code(r'#const\s+(\w+)\s+1028.*create_object\s+\1\b', 'named, then used')]),
]
BEST = {'N1': '`#define` raises a flag that `if` can ask about. `#const` gives a number a name.', 'N2': rms('#const VULTURE_BIRD 917\n\n' + OBJ + beasts('VULTURE_BIRD', 4, 1)), 'N3': rms('start_random\n  percent_chance 33 #define SANDSTORM\nend_random'),
        'N4': rms(OBJ + beasts('WOLF', 5, 3, '  resource_delta 80\n', 35)), 'N5': rms(OBJ + start('STONE', 5, 14, 20, '  resource_delta -60\n')), 'N6': 'No. The game already knows `DEER`, and such a name cannot be given to another number.',
        'N7': 'No, without the sign: ' + '\n' + rms('#const TOWER_COUNT 4'), 'N8': rms(f'#const WADER {no("Stork", 1028)}\n\n' + OBJ + beasts('WADER', 6, 1))}


def mark(answers):
    """{id: [(won, what for)]}"""
    return {i: list(zip(exam.mark_one(answers.get(i, ''), checks), [c[2] for c in checks])) for i, _, checks in ASK}


if __name__ == '__main__':
    if sys.argv[1:2] == ['mark']:
        rows = [json.loads(l) for l in Path(sys.argv[2]).read_text(encoding='utf-8').splitlines() if l.strip()]; got = mark({r['id']: r['answer'] for r in rows}); flat = [w for v in got.values() for w in v]
        for i, v in got.items(): print(i, *(('+ ' if ok else '- ') + why for ok, why in v), sep='  ')
        print(f'{sum(ok for ok, _ in flat)} of {len(flat)}'); sys.exit()
    made = lessons(); dump = lambda name, rows: (ROOT / name).write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows), encoding='utf-8')
    dump('next_class/names_v1.jsonl', [{'contents': [{'role': 'user', 'parts': [{'text': q}]}, {'role': 'model', 'parts': [{'text': a}]}]} for q, a in made])
    dump('exam/names.jsonl', [{'id': i, 'question': q} for i, q, _ in ASK]); print(len(made), 'lessons,', len(ASK), 'questions worth', sum(len(c) for *_, c in ASK))
