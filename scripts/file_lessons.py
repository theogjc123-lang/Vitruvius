"""Build training/files_v1.jsonl, and the Plataea and Seven Hills lines of training/projects_v1.jsonl.
Usage: python scripts/file_lessons.py
{{name.py}} is replaced by the tested program of that name in projects/converters.
"""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PLATAEA = ROOT / 'projects/escape_from_plataea'

EXERCISES = [
 ('What scripting languages does Age of Empires II: Definitive Edition use?', 'Three, each with its own office:\n\n| Language | File | Its work |\n|---|---|---|\n| Random map script | `.rms` | Lays out land, forests and starting objects |\n| XS | `.xs` | Runs calculations and changes the game while it is played |\n| AI rules | `.per` | Tells a computer player what to do |\n\nTo these add **triggers**, the conditions and effects inside a scenario. You build them in the editor rather than write them as text, but they can call XS.\n\nPython is not used by the game. Modders use it outside, to build and convert files.'),
 ('How many kinds of files does Age of Empires II use? I thought there were only three.', 'Three is the number of *scripts* you write as text: `.rms` builds a map, `.xs` runs during play, and `.per` commands a computer player. The whole household is far larger:\n\n| Work | Files |\n|---|---|\n| Scenarios and campaigns | `.aoe2scenario`, `.scx`, `.aoe2campaign` |\n| Recorded games | `.aoe2record`, `.mgz`, `.mgx`, `.mgl` |\n| Units and technologies | `.dat`, and `.json` for the technology trees |\n| Moving pictures | `.sld`, `.smx`, `.smp`, `.slp` |\n| Textures and icons | `.dds`, `.png` |\n| Colours | `.palx`, `.pal` |\n| Sound | `.wem`, `.bnk`, and `.wav` in the older games |\n| Words | `.txt`, one for each language |\n| Numbers saved by XS | `.xsdat` |\n| Archives of the older games | `.drs` |\n\nYou will seldom touch more than four or five of them in one project.'),
 ('Where does Definitive Edition keep the words it shows on screen?', 'In plain text, one file for each language: `resources/en/strings/key-value/key-value-strings-utf8.txt` for English, with `fr`, `de`, `es` and others in place of `en`. The older games locked their words inside `language.dll`, so this is a kindness.\n\nDo not edit the game\'s own copy. Put your changes in a mod, where an update cannot erase them.'),
 ('Which AoE2 files are plain text, and which are not?', '**Plain text, open in any editor:** `.rms`, `.rms2`, `.inc`, `.def`, `.xs`, `.per` and `.json`.\n\n**Binary, needing a tool:** `.aoe2scenario`, `.aoe2record`, `.dat`, `.drs`, `.slp`, `.smx`, `.sld`, `.wem` and `.bnk`.'),
 ('Is a .per file binary?', 'No. A `.per` file is plain text, made of rules such as `(defrule ...)`. Open it in any text editor.'),
 ('What is the .ai file beside a .per file?', 'A partner that goes with the rules in the `.per` file and carries the same name. In the Tetris project it is completely empty. All the instructions are in the `.per` file.'),
 ('What are .inc and .def files in random maps?', 'Shared pieces of map script. `random_map.def` holds the constants the game defines, and is always included. `.inc` files hold common sections, such as `GeneratingObjects.inc` and `F_seasons.inc`. You bring one in like this:\n\n```rms\n#include_drs F_seasons.inc\n```\n\nInclude only files that come with the game. Your own included files are not sent to other players in the lobby.'),
 ('What do .slp, .smp, .smx and .sld files hold?', 'Pictures of units and buildings, from different generations:\n- `.slp`: the older games and HD Edition.\n- `.smp`: the beta of Definitive Edition.\n- `.smx`: a compressed form of `.smp`, used earlier in Definitive Edition.\n- `.sld`: the format Definitive Edition has used since build 66692.\n\nSo for a current mod, look to `.sld`.'),
 ('What is the header of an SLD file?', '16 bytes:\n\n| Bytes | Type | Meaning |\n|---|---|---|\n| 4 | text | `SLDX` |\n| 2 | uint16 | version, 4 |\n| 2 | uint16 | number of frames |\n| 2 | uint16 | unknown, always 0 |\n| 2 | uint16 | unknown, always 16 |\n| 4 | uint32 | unknown, always `0xFF000000` |\n\nThis comes from the openage project\'s study of the format.'),
 ('How do I read what is inside a scenario file?', 'A scenario is a sealed chest, but it opens politely. This program writes out its triggers, its XS and the rules of each computer player:\n\n```python\n{{scenario_to_text.py}}```\n\nThe result is for reading and comparing. It cannot be turned back into a scenario, for it leaves out the map and the units. To change the scenario, edit it in the editor or with a build script.'),
 ('How do I turn a recorded game into a spreadsheet?', 'A recording keeps the players\' orders, so we can copy them out like a clerk at the census:\n\n```python\n{{replay_to_csv.py}}```\n\nOpen `orders.csv` in any spreadsheet and sort it by player.\n\n**Mind this:** an order is not a result. A queued villager may have been cancelled, and a house may never have been finished. The parser also needs updating when the game changes its recording format.'),
 ('Convert a replay into a scenario I can edit.', 'A pretty piece of alchemy: the battlefield of an old game, rebuilt so that you may alter it.\n\n**The road it travels**\n1. `mgz` reads the recording.\n2. We take the ground, the heights and the objects present at the start.\n3. `AoE2ScenarioParser` lays them out again in a new scenario.\n\n```python\n{{replay_to_scenario.py}}```\n\n**What does not come across:** the play itself, the civilizations and the players\' names. Set those in the editor afterwards.\n\nBoth libraries must understand your game version. Open the result in the editor and look over the edges before building upon it.'),
 ('Can I turn a picture into a map?', 'You can, and it is a pleasant way to work: you paint, and the ground obeys.\n\n```python\n{{picture_to_scenario.py}}```\n\n**Three hints**\n- Paint with solid colours. Soft edges give stray tiles of the wrong terrain.\n- The game turns the map like a diamond. The top left corner of your picture becomes the left corner on screen.\n- This sets terrain only. Forest ground needs trees placed on it as objects.\n\nIt makes a fixed scenario, not a random map. For land that changes every game, write an `.rms`.'),
 ('I keep my balance changes in a spreadsheet. Can that become XS?', 'By all means. Let the ledger rule, and the script follow. Give the sheet these columns:\n\n```csv\nplayer, unit_id, attribute, value\n1, 74, cHitpoints, 60\n2, 93, cHitpoints, 55\n```\n\nThen run:\n\n```python\n{{table_to_xs.py}}```\n\nThe first row above becomes `xsEffectAmount(cSetAttribute, 74, cHitpoints, 60.0, 1);`, which sets player 1\'s Militia to 60 hit points. Call `applyTable()` once at the start of the scenario.\n\nBegin with simple values such as hit points. Attack and armour also depend on a damage class, so they need more care.'),
 ('How do I convert an RMS file into a scenario?', 'Let the game do it. In the scenario editor, choose a random map, select your script and generate it. Then save the result as a scenario.\n\nYou keep one version of the map, frozen as it fell. The script\'s chance is lost. There is no tool I know that turns the finished scenario back into the original script.'),
 ('Can I convert a scenario back into a random map script?', 'Not faithfully. A scenario is a finished statue; a random map script is the instruction to the sculptor. The scenario says that a tree stands at 14, 60. It does not say why, or what might have stood there instead.\n\nWhat can be done is to measure it and write a new script in its spirit: how much water, how many forests, how far each player\'s gold lies from the town. Show me the scenario, and we can begin with those measurements.'),
 ('Can I turn JSON back into a replay?', 'No tool I know of does it. Exporting to JSON reads the recording into a convenient summary, and some of the original is left behind. If you want to preserve a game, keep the `.aoe2record` file itself.'),
 ('How do I update an old scenario to the newest version?', 'Open it in the scenario editor and save it. That brings it to the current version.\n\nLoading and saving it with AoE2ScenarioParser does not. An old scenario of version 1.41 is still 1.41 afterwards.'),
 ('How do I convert a WAV file to 48 kHz stereo?', 'With FFmpeg:\n```bash\nffmpeg -i input.wav -ar 48000 -sample_fmt s16 -ac 2 output.wav\n```\n`-ar` sets the sample rate, `-sample_fmt s16` gives 16-bit sound, and `-ac 2` makes it stereo. The original file is untouched.'),
 ('Plan a pipeline from a replay to a playable scenario with new rules.', 'Salve! A long road, but every milestone stands. *Per partes*, piece by piece.\n\n1. **Replay to scenario.** Copy the ground, heights and starting objects from the `.aoe2record`. Now you have a map you can edit.\n2. **Replay to spreadsheet.** Export the orders to `.csv`. See when each player reached for soldiers, and choose your timings from that.\n3. **Spreadsheet to XS.** Keep unit changes in a second `.csv`, and generate the script from it.\n4. **Build.** A Python program opens the scenario from step 1, adds the triggers and puts the XS and the `.per` inside.\n5. **Scenario to text.** Take the finished work apart again, and compare the script and the AI with your originals.\n\n**Where things go wrong**\n- Never edit a generated file. Change its source and run the step again.\n- Keep the map from step 1 separate from the finished scenario, or each build will add everything twice.\n- Step 5 proves the parts arrived. Only playing proves that they work.\n\nShall I write the build program first, or start with your replay?'),
]


def fill(answer):
    return re.sub(r'\{\{([\w.]+)\}\}', lambda m: (ROOT / 'projects/converters' / m[1]).read_text(encoding='utf-8'), answer)


def plataea():
    question = ('Vitruvius, build me a complete scenario about the escape from Plataea, as Thucydides tells it. I want the wall measured, '
                'the towers taken in a storm, and an enemy who reacts. Definitive Edition.')
    answer = '''Salve! Few escapes are finer: men who measured a wall by counting its bricks, and went over it in a storm. Thucydides has done half our work.

## The plan
You install one file. The finished scenario carries the script and the AI inside it.

1. `plataea.xs`: counts bricks, food and noise, and decides when the enemy answers.
2. `Besiegers.per`: keeps the guards at their posts, and shouts at the alarm.
3. `build.py`: makes the map, players and triggers, and joins the other two to them.
4. `README.md`: how to play, change and rebuild it.

**The story in four steps:** count the bricks while the patrol is away; cut wood for ladders before the food runs out; take both towers; reach the hills. Two choices help you: a sortie that delays the enemy reserve, and false beacons that keep the Thebans at home.

**How they connect**
- The triggers and the script speak through ten scenario variables. Their numbers must match in `build.py` and `plataea.xs`.
- Each second the triggers run in order: clear, look, count, then act.
- `PHASE` says where we are in the story. Each step switches on the next, so nothing can happen early.
- The alarm reaches the AI as event 1, sent by a trigger and detected in `Besiegers.per`.
'''
    for name, kind in (('plataea.xs', 'xs'), ('Besiegers.per', 'per'), ('build.py', 'python'), ('README.md', 'markdown')):
        text = (PLATAEA / name).read_text(encoding='utf-8')
        if name == 'README.md': text = text.replace('![The ground](map.png)\n\n', '')
        answer += f'\n## `{name}`\n````{kind}\n{text.rstrip()}\n````\n'
    return question, answer + '''
## Before you open the gates
Run `python build.py`; it stops if the XS checker finds a fault. Then play it, watching for the four things listed at the end of the README. The one I trust least is the first: whether guards who begin neutral will fight back when struck.

If the storm is too easy, lower `NOISE_SECONDS` in `plataea.xs` and build again. *Alea iacta est*, but the dice are yours to weigh.'''


def seven_hills():
    folder = ROOT / 'projects/seven_hills'
    question = ('Vitruvius, make me a random map mod for Definitive Edition: the seven hills of Rome, where holding a hill earns you gold. '
                'I want everything needed to install it.')
    answer = '''Salve! You ask me to build upon my own doorstep, and I can hardly refuse. Seven hills, one city, and a purse for whoever stands on top.

## The plan
You install one folder, a mod. It holds the map, its script and an icon.

1. `source/Seven Hills of Rome.rms`: the land, forests and starting objects.
2. `source/seven_hills.xs`: decides who holds each hill, and pays them.
3. `build.py`: keeps the list of hills, writes it into both files, draws the icon and packs the mod.
4. `README.md`: how to install, change and test it.

**How they connect**
- The map loads the script with `#includeXS seven_hills.xs`. The name has no spaces, because quotation marks do not work there.
- A random map has no scenario variables. So the script finds the hills by position: the same percentages the map uses, turned into tiles.
- Those positions must agree, so they are written once, in `build.py`. The marks `@HILLS@` and `@FLAGS@` show where they go.
- `land_id` ties each flag to its hill.

**How a hill is won:** the script examines one player each second, to spare the game. When all have been seen, a hill with only one player's soldiers passes to them. It stays theirs until a rival stands there alone.
'''
    for name, kind in (('source/Seven Hills of Rome.rms', 'rms'), ('source/seven_hills.xs', 'xs'), ('build.py', 'python'), ('README.md', 'markdown')):
        text = (folder / name).read_text(encoding='utf-8').replace('![The hills](map.png)\n\n', '')
        answer += f'\n## `{name}`\n````{kind}\n{text.rstrip()}\n````\n'
    return question, answer + '''
## Before you march
Put the two source files in a folder named `source`, run `python build.py`, and copy the finished folder into your local mods. Then start a game and look for the opening message. If it does not appear, the script was not loaded, and nothing else is worth testing yet.

I have not played this map. If gold flows too freely, lower `GOLD_PER_MINUTE` and build again. *Roma uno die non est condita*: Rome was not built in a day.'''


def line(q, a):
    return json.dumps({'contents': [{'role': 'user', 'parts': [{'text': q}]}, {'role': 'model', 'parts': [{'text': a}]}]}, ensure_ascii=False)


if __name__ == '__main__':
    (ROOT / 'training/files_v1.jsonl').write_text('\n'.join(line(q, fill(a)) for q, a in EXERCISES) + '\n', encoding='utf-8')
    path = ROOT / 'training/projects_v1.jsonl'
    others = [l for l in path.read_text(encoding='utf-8').splitlines() if 'escape from Plataea' not in l and 'seven hills of Rome' not in l]
    path.write_text('\n'.join(others + [line(*plataea()), line(*seven_hills())]) + '\n', encoding='utf-8')
    print(len(EXERCISES), 'file exercises;', len(others) + 2, 'project exercises')
