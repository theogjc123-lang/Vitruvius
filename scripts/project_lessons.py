"""Build training/projects_v1.jsonl: whole projects of several files, each from one request or two.

    python3 scripts/project_lessons.py

The files are read from projects/, where they are built and tested, so a lesson can never show an old copy.
The first lesson (Hold the Forum) is kept as it stands in the file.
"""
import re
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from file_lessons import ROOT, line, plataea, seven_hills
import json

KINDS = {'.xs': 'xs', '.per': 'per', '.py': 'python', '.md': 'markdown', '.rms': 'rms'}


def files(folder, names):
    """Every file whole. A picture in a README is dropped, because an answer cannot carry it."""
    text = ''
    for name in names:
        body = (ROOT / 'projects' / folder / name).read_text(encoding='utf-8')
        if name.endswith('.md'): body = re.sub(r'!\[[^\]]*\]\([^)]*\)\n\n', '', body)
        text += f'\n## `{name}`\n````{KINDS[Path(name).suffix]}\n{body.rstrip()}\n````\n'
    return text


def cincinnatus():
    question = ("can you write me a computer opponent with an actual personality? i'm thinking cincinnatus. minds his own farm, never starts anything, "
                "but if somebody raids him he goes after THAT person and then goes back to farming like nothing happened. "
                "and please split it into several files, my last AI was one giant scroll and i couldn't find anything in it")
    answer = '''Cincinnatus! You could not have named a better neighbour. The senators found him at his plough, he saved them, and he was back in his field on the sixteenth day. Let us give the computer his temper, and you a set of files in which everything has its own shelf.

## The plan
You install one folder, a mod. Inside it the game sees a single AI, but the rules live in six files.

1. `source/Cincinnatus.per`: the door. It only loads the other five, in order.
2. `source/Cincinnatus/names.per`: every shared number, with a name. This is where you change his character.
3. `source/Cincinnatus/dictator.per`: war and peace.
4. `source/Cincinnatus/economy.per`: who gathers what, the ages, the tools.
5. `source/Cincinnatus/town.per`: houses, farms, camps and workshops.
6. `source/Cincinnatus/army.per`: a small guard in peace, a levy in war.
7. `build.py`: checks that the files agree, then packs the mod.
8. `README.md`: how to install, change and test him.

**How they connect**
- `(load "Cincinnatus/names")` pulls in a file from the folder beside the first one, without `.per`. Names must be loaded first, since a name has to exist before a rule uses it.
- One goal, `gl-state`, holds the whole of his mood: plough, called or sword. Only `dictator.per` changes it. The others merely read it, so a fault in his temper can be in one place only.
- An empty file, `Cincinnatus.ai`, puts him in the game's list. `build.py` makes it.

**Three traps we step around**
- `town-under-attack` is also true when a wolf bites a villager. So he waits until he sees at least three enemy units in town as well.
- The last blow may have come from an ally's stray arrow. So he pauses in the state "called", asks whether that player is truly an enemy, and only then draws the sword.
- `attack-now` should not be repeated every second, because each order makes the whole army look for its road again. He marches at most once in three minutes.
'''
    names = ['source/Cincinnatus.per'] + [f'source/Cincinnatus/{n}.per' for n in ('names', 'dictator', 'economy', 'town', 'army')] + ['build.py', 'README.md']
    return question, answer + files('cincinnatus', names) + '''
## Before you invite him over
Keep the folders exactly as they are named above, run `python build.py`, and copy `out/Cincinnatus` into your local mods. If he greets you with "I ask for four acres and a quiet road", all his files were found.

His rules have been rehearsed outside the game: he ignored the wolf, the scout and the ally, marched only with fourteen men, and went home at the end of his term. How good a farmer he is, only a real game can tell. If he reaches the Castle Age too late, look first at the gatherer shares in `economy.per`.

And do test the raid yourself, with four horsemen. *Cave agricolam*: beware of the farmer.'''


def nile():
    question = ("Salvete! I'd like a random map of Egypt where the Nile actually floods every so often and it's GOOD for you, "
                "farms near the river should earn extra. Maybe some years are better than others? Give me the whole mod please, map + script + whatever else it needs. DE")
    answer = '''Salve! The Nile is the one flood a farmer prays for, and old Pliny has already written your rules. At twelve cubits, he says, Egypt goes hungry; at thirteen she is hungry still; fourteen brings good cheer, fifteen security, and sixteen delight. We shall let the river draw one of the five each year, and announce it a minute early, so that everyone may hurry to sow.

## The plan
You install one folder, a mod.

1. `source/Gift of the Nile.rms`: the desert, the river, the green banks, three fords and the starting objects.
2. `source/nile.xs`: reads the height of the water, counts the riverside farms and pays the food.
3. `build.py`: holds the widths and the players' places, writes them into both files, draws the icon and packs the mod.
4. `README.md`: how to install, play, change and test it.

**How the river is made:** not from land, but from a connection. Two tiny lands lie at the south and north corners, and the path between them is painted three times, each time narrower: green, then beach, then water. The order matters, since each layer is painted upon the one before.

**How the files connect**
- The map loads the script with `#includeXS nile.xs`. The name has no spaces, because quotation marks do not work there.
- The script must know where the river is. It runs from corner to corner, so in the middle of the water x + y equals the width of the map, on every map size. The distance of a farm is then a simple sum.
- The width of the black land is needed by both. It is written once, in `build.py`, and the mark `@BLACK_LAND@` shows where it goes.

**What it does to the game:** your town stands about 27 tiles from the river, but only farms within 12 are paid. The richest fields are therefore the hardest to defend, and that, I think, is where the fighting will be.
'''
    return question, answer + files('gift_of_the_nile', ('source/Gift of the Nile.rms', 'source/nile.xs', 'build.py', 'README.md')) + '''
## Before you sow
Put the two source files in a folder named `source`, run `python build.py`, and copy `out/Gift of the Nile` into your local mods. If the message about the gift of the river does not appear at the start, the script was not loaded.

I have tested the payments outside the game, but have not seen the river with my own eyes. Look at the width of the green land first; the README tells you what to do if it is broader than the paid strip. If food becomes too plentiful, lower the numbers in `foodPerFarm`.

*Aegyptus donum fluminis*, as Herodotus nearly said. He wrote it in Greek, of course: Egypt is the gift of the river.'''


def camp():
    """Two requests: a scenario, and then a change to it. The second answer gives every changed file whole."""
    first = ("Vitruvius I need a scenario for DE. I'm a roman commander with a camp on the wrong side of the Rhine, by day its quiet and I build, "
             "and at night the tribes come out of the woods. 5 nights. should get properly dark. worse every night")
    second = ("ok this is brilliant. two more things!! 1) i want to be able to bribe one of the chieftains, just send him gold and he stays home that night, "
              "and 2) some way to scout which side theyre coming from. can you give me the files again with that in")
    a1 = '''Ave, commander. Five nights, a palisade, and a forest that listens. Let us build it so that the darkness itself gives the orders.

## The plan
You install one file. The finished scenario carries the script and the AI inside it.

1. `camp.xs`: the clock. It decides when the sun sets, how many bands come, and from where.
2. `Tribes.per`: sends the village out at sunset and calls the survivors home at sunrise.
3. `build.py`: makes the forest, the camp and the triggers, and joins the other two to them.
4. `README.md`: how to play, change and rebuild it.

**How they connect**
- The script and the triggers speak through six scenario variables. Their numbers must match in `build.py` and `camp.xs`.
- When the script sets `SUNSET` to 1, a trigger answers: it darkens the sky, warns you, tells the AI, and sets `SUNSET` back to 0. `SUNRISE` and `RAID` work the same way, like a flag that is raised and then lowered.
- The AI hears of it through an **AI Script Goal** effect: 1 for sunset, 2 for sunrise. It must acknowledge each one, or it would never notice the second night.

**Worse every night:** two bands of four on the first night, and one band more each night after. On the fourth and fifth nights they come from changing sides. By night their village stands nearly empty, should you be feeling bold.
'''
    order = ('camp.xs', 'Tribes.per', 'build.py', 'README.md')
    a1 += files('camp_on_the_rhine/first_version', order) + '''
## Before the first sunset
Run `python build.py`; it stops if the XS checker finds a fault. Then play the first two nights and watch the four things at the end of the README. I have rehearsed the clock and the orders outside the game, but not the fighting.

If the nights are too hard, raise `BAND_GAP` in `camp.xs`, so that the bands arrive farther apart.'''
    a2 = '''Now it becomes a proper Roman campaign: one eye on the forest and one hand in the purse. Here are all four files again, complete, with both wishes granted.

## What has changed
**The bribe.** Send 200 gold to the Tribes with the ordinary tribute button. One chieftain keeps his half of the men at home for that night.
- `Tribes.per` watches for the gold, since triggers cannot easily see a tribute but an AI can. It raises signal 1.
- `build.py` has a new trigger that sees the signal, sets the variable `BOUGHT`, and answers the AI with event 3. The AI then lowers its signal, ready for another day. The camp also has a market now, for without one nobody can send tribute.
- `camp.xs` halves the bands at sunset and spends the bribe.

**The watch hill.** Keep one man between the four flags, north-west of the camp.
- `build.py` raises the hill, looks whether anybody stands there, and shouts the warning.
- `camp.xs` now chooses the side 25 seconds before sunset instead of at sunset, or there would be nothing to see.

**One trap, avoided.** The AI needs a moment to lower its signal. If the bribe trigger simply looped, and the sun set in that very moment, one payment could buy two nights. So the trigger fires once, and is made ready again only when the signal is down.

There are now nine shared variables. Everything else is as you liked it.
'''
    a2 += files('camp_on_the_rhine', order) + '''
## Before you pay anyone
Replace all four files and run `python build.py` again. Then try three things: pay in the afternoon, pay after dark (it should count for the next night), and leave the hill empty at sunset to hear the silence.

If the chieftain is too cheap, raise `price` in `Tribes.per` and `PRICE` in `build.py`. The first is what he asks; the second is only what the screen says. *Pecunia non olet*, as Vespasian is said to have remarked: money does not smell.'''
    return first, a1, second, a2


def talk(*turns):
    return json.dumps({'contents': [{'role': ('user', 'model')[i % 2], 'parts': [{'text': t}]} for i, t in enumerate(turns)]}, ensure_ascii=False)


def lessons():
    return [line(*plataea()), line(*seven_hills()), talk(*cincinnatus()), talk(*nile()), talk(*camp())]


if __name__ == '__main__':
    path = ROOT / 'training/projects_v1.jsonl'
    forum = path.read_text(encoding='utf-8').splitlines()[0]
    if 'king-of-the-hill' not in forum: raise SystemExit('the first lesson should be Hold the Forum')
    made = [forum] + lessons()
    path.write_text('\n'.join(made) + '\n', encoding='utf-8')
    print(len(made), 'project lessons;', ', '.join(f'{len(l):,}' for l in made), 'characters')
