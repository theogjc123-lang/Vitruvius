# Projects of several files, page 1 of 1

### 1

> **They ask:** Vitruvius, make me a king-of-the-hill scenario for Definitive Edition: Romans holding a forum against waves of Goths that come faster and faster. Show the score on screen.

**Vitruvius:** Salve! A forum worth holding deserves a sound foundation, so let us draw the plan before we lay a stone.

## The plan
Four files make the work, yet the player installs only one: the finished scenario carries the script and the AI inside it.

1. `forum.xs`: counts the score and decides when a wave is due.
2. `Forum Goths.per`: keeps the computer from overriding the waves' orders.
3. `build.py`: makes the map, players and triggers, and puts the other two files inside the scenario.
4. `README.md`: how to play, change and rebuild it.

**How they connect:** think of two offices passing wax tablets. The triggers and the script speak only through five scenario variables, whose numbers must match in `build.py` and `forum.xs`. Each second the triggers run in order: clear, look, count, send a wave, check for a winner.

## `forum.xs`
````xs
// Hold the Forum: scoring and wave timing.
// build.py puts this text inside the scenario, so players install one file only.
//
// The triggers and this script talk through scenario variables, and nothing else.
// The numbers below must match VARIABLES in build.py (check_project.py compares them).

const int VAR_ROMANS_IN = 0;      // 1 while a Roman soldier stands in the Forum
const int VAR_GOTHS_IN = 1;       // 1 while a Gothic soldier stands in the Forum
const int VAR_ROMAN_SCORE = 2;
const int VAR_GOTH_SCORE = 3;
const int VAR_SEND_WAVE = 4;      // set to 1 here, set back to 0 by the wave trigger

const int FIRST_WAVE_DELAY = 45;  // game seconds
const int LONGEST_GAP = 60;
const int SHORTEST_GAP = 25;
const int GAP_STEP = 5;           // each wave comes this much sooner than the last

int secondsToWave = FIRST_WAVE_DELAY;
int waveGap = LONGEST_GAP;

// One point a second to whoever holds the Forum alone. Contested or empty: nobody scores.
void scoreForum() {
    int romans = xsTriggerVariable(VAR_ROMANS_IN);
    int goths = xsTriggerVariable(VAR_GOTHS_IN);
    if (romans == 1 && goths == 0) {
        xsSetTriggerVariable(VAR_ROMAN_SCORE, xsTriggerVariable(VAR_ROMAN_SCORE) + 1);
    }
    if (goths == 1 && romans == 0) {
        xsSetTriggerVariable(VAR_GOTH_SCORE, xsTriggerVariable(VAR_GOTH_SCORE) + 1);
    }
}

void countDownToWave() {
    secondsToWave = secondsToWave - 1;
    if (secondsToWave <= 0) {
        xsSetTriggerVariable(VAR_SEND_WAVE, 1);
        secondsToWave = waveGap;
        waveGap = waveGap - GAP_STEP;
        if (waveGap < SHORTEST_GAP) {
            waveGap = SHORTEST_GAP;
        }
    }
}

// Called once every game second by the "Tick" trigger.
void forumTick() {
    scoreForum();
    countDownToWave();
}
````

## `Forum Goths.per`
````per
; Forum Goths: keeps the computer player from giving its soldiers orders of its own,
; so that the marching orders in the wave trigger are not overridden.
; build.py puts this text inside the scenario.

(defrule
	(true)
=>
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(disable-self)
)
````

## `build.py`
> *[File of 6,157 characters, whole in the lesson itself.]*

## `README.md`
````markdown
# Hold the Forum

A two-player scenario for Age of Empires II: Definitive Edition. You are the Romans. Stand alone in the Forum to score a point a second; first to 300 wins. The Goths send a wave after 45 seconds, then faster and faster.

**Status: built and checked by program. Not yet played in the game.**

## Play
Copy `out/Hold the Forum.aoe2scenario` into your game's scenario folder. The script and the computer player's AI are inside it, so there is nothing else to install.

## Files
| File | Job |
|---|---|
| `build.py` | Makes the map, players, triggers and the finished scenario |
| `forum.xs` | Counts the score and decides when a wave is due |
| `Forum Goths.per` | Stops the computer giving its soldiers other orders |
| `out/` | The finished scenario |

## Change and rebuild
`pip install AoE2ScenarioParser==0.9.9`, then `python build.py`. On Linux, the XS checker inside that package may first need permission to run (`chmod +x`).
`forum.xs` and `build.py` share five variable numbers; change them in both. From the main folder, `python scripts/check_project.py projects/hold_the_forum` checks that everything still fits.
````

## Before you open the gates
Run `python build.py`; it stops if the XS checker finds a fault. Then play a round yourself. A checker can prove that the stones fit, but only battle shows whether the fight is fair.

If the Goths come too quickly, raise `SHORTEST_GAP` in `forum.xs` and build again. *Festina lente*: make haste slowly.

---

### 2

> **They ask:** Vitruvius, build me a complete scenario about the escape from Plataea, as Thucydides tells it. I want the wall measured, the towers taken in a storm, and an enemy who reacts. Definitive Edition.

**Vitruvius:** Salve! Few escapes are finer: men who measured a wall by counting its bricks, and went over it in a storm. Thucydides has done half our work.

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

## `plataea.xs`
> *[File of 3,131 characters, whole in the lesson itself.]*

## `Besiegers.per`
````per
; Besiegers: the computer player holds its posts, so that the scenario's own marching
; orders are not overridden. build.py puts this text inside the scenario.

(defrule
	(true)
=>
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(disable-self)
)

; The "Alarm" trigger sends event 1 to this AI.
(defrule
	(event-detected trigger 1)
=>
	(chat-to-all "To arms! Someone is on the wall!")
	(acknowledge-event trigger 1)
	(disable-self)
)
````

## `build.py`
> *[File of 16,408 characters, whole in the lesson itself.]*

## `README.md`
````markdown
# Escape from Plataea

A single-player scenario for Age of Empires II: Definitive Edition, after Thucydides 3.20-24. The town is walled in and starving. Count the bricks, build the ladders, take the two towers in a storm, and lead fourteen soldiers to the hills.

**Status: built and checked by program. Not yet played in the game.**

## Play
Copy `out/Escape from Plataea.aoe2scenario` into your game's scenario folder. The script and the computer player's AI are inside it.

## Files
| File | Job |
|---|---|
| `build.py` | Makes the map, players, triggers and the finished scenario |
| `plataea.xs` | Counts bricks, food, noise and the enemy's answer |
| `Besiegers.per` | Keeps the guards at their posts, and shouts at the alarm |
| `out/` | The finished scenario |

## What history gave us
| Thucydides | In the scenario |
|---|---|
| Ladders measured by counting bricks | Stand a man by the wall for 30 uninterrupted counts |
| Two walls with towers between | A double ring, opened by the story |
| Six men to each of two towers | Twelve militia against eight sentinels |
| A falling tile gives the alarm | The alarm comes 40 seconds after the wall is climbed |
| The town attacks the opposite side | Four skirmishers delay the reserve by 45 seconds |
| False beacons confuse Thebes | A villager at the torches prevents the horsemen |
| They took the Thebes road | A wood and a guarded Athens road make it the better way |

Invented for play: the number of men, the wood and food, the patrol and the timings.

## Watch for these when you first play it
1. Do the guards fight back when attacked, although they start neutral?
2. Do old objectives leave the screen when a new one appears?
3. Can the twelve militia beat the sentinels before the alarm?
4. Does the patrol walk around the towers in the ring?

## Change and rebuild
`pip install AoE2ScenarioParser==0.9.9`, then `python build.py`. On Linux, the XS checker inside that package may first need permission to run (`chmod +x`).
`plataea.xs` and `build.py` share ten variable numbers, and the amounts of wood and men; change them in both. Check with `python scripts/check_project.py projects/escape_from_plataea` and `python -m unittest tests/test_plataea.py`.
````

## Before you open the gates
Run `python build.py`; it stops if the XS checker finds a fault. Then play it, watching for the four things listed at the end of the README. The one I trust least is the first: whether guards who begin neutral will fight back when struck.

If the storm is too easy, lower `NOISE_SECONDS` in `plataea.xs` and build again. *Alea iacta est*, but the dice are yours to weigh.

---

### 3

> **They ask:** Vitruvius, make me a random map mod for Definitive Edition: the seven hills of Rome, where holding a hill earns you gold. I want everything needed to install it.

**Vitruvius:** Salve! You ask me to build upon my own doorstep, and I can hardly refuse. Seven hills, one city, and a purse for whoever stands on top.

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

## `source/Seven Hills of Rome.rms`
> *[Map of 3,324 characters, whole in the lesson itself.]*

## `source/seven_hills.xs`
> *[File of 5,801 characters, whole in the lesson itself.]*

## `build.py`
> *[File of 4,342 characters, whole in the lesson itself.]*

## `README.md`
````markdown
# The Seven Hills of Rome

A random map for Age of Empires II: Definitive Edition. Seven raised hills stand in the middle of the map, in their true order around the Palatine. Put soldiers on a hill, with no other player's soldiers there, and it is yours. It pays 20 gold a minute until someone takes it from you. Hold four and every hill pays half as much again.

**Status: built and checked by program. Not yet played in the game.**

## Install
Copy the folder `out/Seven Hills of Rome` into `Games\Age of Empires 2 DE\<your number>\mods\local` in your Windows user folder. Turn the mod on in the game and restart, so that the icon appears. `out/Seven Hills of Rome.zip` is the same mod, ready to upload to the official mods website.

## Files
| File | Job |
|---|---|
| `source/Seven Hills of Rome.rms` | The land, forests and starting objects |
| `source/seven_hills.xs` | Decides who holds each hill, and pays them |
| `build.py` | Holds the list of hills; writes it into both; draws the icon; packs the mod |
| `out/` | The finished mod and its zip |

Change the files in `source` or `build.py`, never those in `out`. To move the hills, change `RING` or `HILLS`, then run `python build.py` (it needs `pip install pillow`).

## Good to know
- The Tiber is missing, and the distances between the hills are regular. Only their order is Rome's.
- Allies count as rivals: a hill with two players' soldiers on it changes nothing.
- Villagers, monks and siege weapons cannot claim a hill.
- Computer players do not know about the hills. They may take one by accident.
- The map guide warns that XS files are not stored inside recorded games, so replays may need the mod installed.

## Watch for these when you first play it
1. Does the opening message appear? If not, the script was not loaded.
2. Does a hill change hands within a few seconds?
3. Is the message sent to every player?
4. Does the game stay smooth late on, with large armies?
5. Is each flag on top of its hill?

Check with `python -m unittest tests/test_seven_hills.py`.
````

## Before you march
Put the two source files in a folder named `source`, run `python build.py`, and copy the finished folder into your local mods. Then start a game and look for the opening message. If it does not appear, the script was not loaded, and nothing else is worth testing yet.

I have not played this map. If gold flows too freely, lower `GOLD_PER_MINUTE` and build again. *Roma uno die non est condita*: Rome was not built in a day.

---

[Back to the list](README.md)
