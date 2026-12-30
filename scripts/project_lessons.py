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


def vesuvius():
    """A plain map first; then it learns to erupt."""
    first = ("hey can you do me a map with a big volcano in the middle? vesuvius. all the good gold should be up there so people HAVE to go. "
             "its for DE, we're usually 4 to 6 friends. nothing scripted please, just a map, i want to try it tonight")
    second = ("we played it!! ok now can you make it actually erupt 😂 it should warn everyone first so they can run, and hurt the ones who stay, "
              "but dont straight up kill them or Andrew will never stop complaining")
    a1 = '''A mountain with gold on its shoulders, and friends below who all want it. That is less a map than a temptation, and I approve.

## The plan
You asked for a map and nothing more, so there is one map script, and a small program that packs it.

1. `source/Vesuvius.rms`: the plain, the mountain, the homes and the treasure.
2. `build.py`: holds the size of the mountain, draws the icon and packs the mod.
3. `README.md`: how to install, play and change it.

**How the mountain is made**
- One land of 11 by 11 tiles in the exact middle, raised 7 levels with `base_elevation`. The ground around it makes the slopes by itself, about one tile for every level.
- `base_elevation` only works if the script has an `<ELEVATION_GENERATION>` section. Ours is empty, but it must be there.
- The ash and the dry grass are laid by height, with `height_limits`, so they follow the slopes. The woods may grow only at height 0. No tree will block the climb.
- The crater is square on purpose. The map guide warns that a circular base, when raised, has a fault: the whole square rises anyway.

**Why they will climb:** each home has 7 gold mines, which is a beginning, not an army. The mountain has 24, and two of the five relics.
'''
    a1 += files('vesuvius/first_version', ('source/Vesuvius.rms', 'build.py', 'README.md')) + '''
## Before you call your friends
Put the map script in a folder named `source`, run `python build.py`, and copy `out/Vesuvius` into your local mods. Load it once by yourself first, since I have checked it by program and not in the game. See whether villagers can walk up to the gold from every side.

Six friends should choose the Normal size. If the climb decides the game too early, lower `HEIGHT` in `build.py` from 7 to 5.'''
    a2 = '''Andrew shall have his warning, in writing, forty-five seconds in advance. After that he has only himself to blame. Here is the whole mod again, now with a temper.

## What has changed
1. `source/vesuvius.xs` is new. It warns, erupts, burns and falls asleep again.
2. `source/Vesuvius.rms` has one new line that matters, `#includeXS vesuvius.xs`. The land you played on is the same.
3. `build.py` now writes the reach of the ash into the script, and packs the script beside the map.
4. `README.md` has the times of the eruptions.

**What will happen:** the first eruption comes at ten minutes and lasts one minute. Everyone within 14 tiles of the crater loses 8 hit points every 5 seconds, but never the last one. A villager who stays will survive with a single hit point, and will then meet your archers. Afterwards the mountain sleeps for 7 to 11 minutes, and nobody knows how long.

**Three traps we step around**
- The size of the mountain is needed by the map and by the script. It is written once, in `build.py`. Make the mountain higher, and the ash reaches farther by itself.
- When the script looks for units again and again in the same list, old numbers may stay at its end, and somebody would burn twice. So the list is wiped before every search.
- In XS, a whole number divided by 2.0 stays a whole number. The middle of the map is therefore turned into a decimal first, and only then halved.
'''
    a2 += files('vesuvius', ('source/Vesuvius.rms', 'source/vesuvius.xs', 'build.py', 'README.md')) + '''
## Before the first eruption
Replace your files with these, run `python build.py` again, and copy the new `out/Vesuvius` over the old one. Everybody who plays needs the new version. Wait for 9:15 on the clock: if the mountain does not mutter, the script was not loaded.

I have rehearsed the burning outside the game, second by second, but have not seen it in play. If your friends grow too bold, raise `BURN`; if they never dare to climb, raise `WARNING`.

When Pliny the Elder sailed towards this very mountain, his helmsman begged him to turn back. *Fortes fortuna iuvat*, he said: fortune favours the brave. It did not, that day. Do tell Andrew.'''
    return first, a1, second, a2


def circus():
    """One race first; then a season of three, with wagers."""
    first = ("Chariot racing! Four teams like the real Circus Maximus. I drive one and the computer drives the other three. Laps, a starting gate, "
             "and it should tell me what place I am in. No fighting at all please. Definitive Edition scenario.")
    second = ("This is so good. Could we turn it into a season? Three races, and before each one I can bet gold on myself, "
              "with proper stakes, all-in allowed. I win if I finish rich.")
    a1 = '''Factionarius! The Blues have been looking for a driver. Lay your sword aside; today we need only good hands and no fear of corners.

## The plan
You install one file. The finished scenario carries the script and the AI inside it.

1. `circus.xs`: the countdown, the speed of the rivals, your place, and the winner.
2. `Drivers.per`: a very short AI that keeps the three computer players from giving orders of their own.
3. `build.py`: lays the sand, the spina, the stalls and the gate, makes the triggers, and joins the other two to them.
4. `README.md`: how to drive, change and rebuild it.

**How a race works**
- Four lines cross the track: the road, the far turn, the back straight and the near turn. Each driver has two variables: the line they must cross next, and their lap. Because the lines count only in order, nobody can win by turning round at the start.
- The rivals are driven by the same lines. The moment one crosses a line, a trigger sends that chariot to the next.
- The script counts lines, not distance. So your place on the screen changes when you cross one, not in between.

**How they connect**
- The script and the triggers speak through twelve scenario variables. Their numbers must match in `build.py` and `circus.xs`.
- When the countdown ends, the script sets `GO` to 1. A trigger answers: it takes away the gate, sends the rivals off, and sets `GO` back to 0.

**Two things made fair**
- The outer lanes are longer. In my first rehearsal the Reds, on the inside, won every race. Now each lane farther out gives a little more speed.
- All four are allies, so that no stray click starts a fight, and nobody is defeated for owning too little: each faction has a stable outside the walls.
'''
    order = ('circus.xs', 'Drivers.per', 'build.py', 'README.md')
    a1 += files('circus_maximus/first_version', order) + '''
## Before the cloth falls
Run `python build.py`; it stops if the XS checker finds a fault. Then drive one race, holding Shift to click your way round the spina.

I ran forty races outside the game, with chariots that roll in straight lines. A driver who keeps the inner lane won twenty-six of them. And one confession: we drive clockwise, while the Romans kept the spina on their left. Real chariots push each other and swing wide at the turns, so watch the first corner. If the rivals are too slow for you, raise `SLOWEST_RIVAL` in `circus.xs`.'''
    a2 = '''Now you have added the one thing that every Roman moralist complained about, and every Roman enjoyed. Three races, one purse, and a clerk with an honest face. Here are all the files again, complete.

## What has changed
**The wagers.** Your clerk stands south-east of the Circus, before three squares. One torch means 50 gold, two mean 100, three mean everything. When the gate opens, the square under his feet is your stake.
- `build.py` draws the squares, and in every second notes which one he stands on.
- `circus.xs` takes the stake at the start and pays at the finish: threefold for a victory, the stake alone for second place.

**The season.** After each race the script starts another, until there have been three. You need 500 gold at the end.
- `circus.xs` now lives in phases: betting, racing, resting. Between races it sets every lap and every line back to the beginning.
- `build.py` has a new trigger that takes away the old chariots, puts fresh ones in the stalls and shuts the gate.
- The triggers for the gate and for the winners must now work three times. So they loop, and each sets its variable back to 0 when it has answered.

`Drivers.per` is unchanged.

**Two traps, avoided**
- You begin with 100 gold. If you stake 50, lose it, lose 50 again, and then choose the square for 100, you own nothing to stake. The script never takes more than you have.
- With small stakes only, three victories bring you from 100 to 400. That is not enough, and it is meant so. At least once, you must be brave.

There are now seventeen shared variables.
'''
    a2 += files('circus_maximus', order) + '''
## Before you wager the house
Replace the files and run `python build.py` again. In the first season, look at three things: that the stake leaves your purse when the gate opens, that the prize arrives, and that the stalls are full again before the second race.

I rehearsed whole seasons outside the game: the bold driver who won everything ended with 2,700 gold, and the timid one with 400. If that is too generous, lower `WIN_PAYS`; if too hard, lower `GOLD_TO_WIN`, and the words on the screen in `build.py`.

*Panem et circenses*, said Juvenal, and he did not mean it kindly. He never had a clerk on the third square.'''
    return first, a1, second, a2


def fabius():
    """A merciless opponent first; then one who can also teach a child."""
    first = ("Salve Vitruvi. I always beat the computer the same way, I sit behind walls and let its army die on them. Make me one that fights like Fabius Maximus: "
             "it refuses the big battle unless it is winning, and just keeps stinging me and running off. As a mod, with the rules in tidy separate files.")
    second = ("he is EVIL and i love him. small problem, my daughter is 8 and wants to play against him too, and he ruins her day. "
              "can the difficulty setting in the lobby make him nicer? on the easy ones he should be more of a teacher")
    a1 = '''Salve! So you wish for the one Roman who won by not turning up. Hannibal begged him for a battle and got only stragglers cut off at dusk. Your walls will be very lonely.

## The plan
You install one folder, a mod. The game sees a single AI, but the rules live in six files.

1. `source/Fabius.per`: the door. It only loads the other five, in order.
2. `source/Fabius/names.per`: every shared number, with a name. This is where you change his character.
3. `source/Fabius/delayer.per`: when to wait, when to sting, when to strike.
4. `source/Fabius/economy.per`: who gathers what, the ages, the tools.
5. `source/Fabius/town.per`: houses, farms, camps, towers and workshops.
6. `source/Fabius/army.per`: the soldiers and their arms.
7. `build.py`: checks that the files agree, then packs the mod.
8. `README.md`: how to install, change and test him.

**How he thinks**
- One goal, `gl-state`, says whether he is watching, raiding or striking. Only `delayer.per` changes it.
- In every pass he reads two numbers: his soldiers and yours. From yours he works out how many he wants, three to every two.
- **The sting:** about a third of his men go out, and are called home after 75 seconds, or sooner if his own town is struck.
- **The great day:** with 30 soldiers and three to your two, he comes with nearly everyone. The moment he has fewer than you, he leaves.

**Two traps we step around**
- An AI order is easier to give than to take back. To bring men home from `attack-now`, he first uses `up-reset-attack-now` and only then `up-retreat-now`. Without the first, they would turn round and go back to you.
- The game quietly softens some settings on the lower difficulties. `sn-do-not-scale-for-difficulty-level` turns that off, so that the numbers in the files are the numbers he uses.
'''
    names = ['source/Fabius.per'] + [f'source/Fabius/{n}.per' for n in ('names', 'delayer', 'economy', 'town', 'army')] + ['build.py', 'README.md']
    a1 += files('fabius/first_version', names) + '''
## Before you shut your gates
Keep the folders exactly as they are named above, run `python build.py`, and copy `out/Fabius` into your local mods. If he greets you with "Take your time. I shall certainly take mine", all his files were found.

I have rehearsed his patience outside the game: raids at 9:00, 14:15 and 19:30, each home again after 75 seconds, and no great battle until the numbers were right. How well he manages his farms, only a real game can tell. If the raids annoy you too little, lower `raid-gap` in `names.per`.

*Unus homo nobis cunctando restituit rem*, wrote Ennius: one man, by delaying, gave us back the state. You may come to dislike him.'''
    a2 = '''Then he must learn a second art, and a harder one: to lose gracefully to somebody aged eight. The old Fabius is still there on Hard and above, untouched, for you. For her there is now a schoolmaster.

## What has changed
**He asks how hard the game is.** One new file, `level.per`, reads the difficulty from the lobby and sets six numbers. The other files use those numbers and never ask again.

| | Easiest, Standard | Moderate | Hard and above |
|---|---|---|---|
| First raid | 15:00 | 12:00 | 9:00 |
| Between raids | 10 minutes | 7 minutes | 4 minutes |
| Soldiers, at most | 14 | 60 | 200 |
| The great battle | never | with 2 to 1 | with 3 to 2 |

**He teaches.** On Easiest and Standard he announces every raid a minute before, and says what to do: put spearmen beside your villagers.

**He has mercy.** If she types **200** in the chat, he goes home and waits ten minutes more. The game lets an AI hear a chat message that begins with a number up to 255, so no special button is needed. On the higher levels he refuses. That part is for you.

- `names.per` has the new goals, and a new state, "warned".
- `delayer.per` has the warning and the mercy, and takes its times from the level.
- `economy.per` and `army.per` now ask how many villagers and soldiers he may own.
- `town.per` and `build.py` are unchanged, and are here so that you have the whole set.

**The trap, avoided.** The game counts difficulty backwards: Easiest is 4 and Hardest is 0. So "easy or gentler" is written `(difficulty >= easy)`. Written the way one would expect, it would have given your daughter the worst of him, and you the schoolmaster.
'''
    names.insert(2, 'source/Fabius/level.per')
    a2 += files('fabius', names) + '''
## Before the lesson begins
Run `python build.py` again and replace the mod. Then play the first sixteen minutes on Standard yourself. You should see the warning at 15:00 and a small raid at 16:00. Type 200, and he should turn round.

The rules were rehearsed outside the game on all six difficulties, but not played. If he is still too much for her, change only the first block of `level.per`: fewer soldiers, or a longer `gl-raid-gap`. When she beats him on Standard, try Moderate, where there is no warning.

*Festina lente*, hurry slowly: Augustus was fond of the saying, though he said it in Greek. It is good advice at any age.'''
    return first, a1, second, a2


def talk(*turns):
    return json.dumps({'contents': [{'role': ('user', 'model')[i % 2], 'parts': [{'text': t}]} for i, t in enumerate(turns)]}, ensure_ascii=False)


def lessons():
    return [line(*plataea()), line(*seven_hills()), talk(*cincinnatus()), talk(*nile()), talk(*camp()), talk(*vesuvius()), talk(*circus()), talk(*fabius())]


if __name__ == '__main__':
    path = ROOT / 'training/projects_v1.jsonl'
    forum = path.read_text(encoding='utf-8').splitlines()[0]
    if 'king-of-the-hill' not in forum: raise SystemExit('the first lesson should be Hold the Forum')
    made = [forum] + lessons()
    path.write_text('\n'.join(made) + '\n', encoding='utf-8')
    print(len(made), 'project lessons;', ', '.join(f'{len(l):,}' for l in made), 'characters')
