# Projects of several files, page 2 of 3

### 8

> **They ask:** Chariot racing! Four teams like the real Circus Maximus. I drive one and the computer drives the other three. Laps, a starting gate, and it should tell me what place I am in. No fighting at all please. Definitive Edition scenario.

**Vitruvius:** Factionarius! The Blues have been looking for a driver. Lay your sword aside; today we need only good hands and no fear of corners.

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

## `circus.xs`
> *[File of 3,763 characters, whole in the lesson itself.]*

## `Drivers.per`
````per
; Drivers: keeps the computer players from giving orders of their own,
; so that a chariot obeys only the scenario, which sends it from one turn to the next.
; build.py puts this text inside the scenario, for the Reds, the Greens and the Whites.

(defrule
	(true)
=>
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-gather-defense-units 0)
	(disable-self)
)
````

## `build.py`
> *[File of 8,933 characters, whole in the lesson itself.]*

## `README.md`
````markdown
# Circus Maximus

A single-player scenario for Age of Empires II: Definitive Edition. Four chariots, three laps, one spina, and no fighting. You drive for the Blues, against the Reds, the Greens and the Whites.

**Status: built and checked by program. Whole races were rehearsed outside the game. Not yet played in the game.**

## Play
Copy `out/Circus Maximus.aoe2scenario` into your game's scenario folder. The script and the rivals' AI are inside it.

- The gate opens after 20 seconds. Drive north-east from the stalls, and keep the spina on your right all the way: clockwise. (The Romans went the other way. If you mind, there is work for you in `LINES` and `aim`.)
- There are four lines: the road, the far turn, the back straight and the near turn. A line that you miss is not counted.
- Hold Shift and click ahead to give several orders at once. The inner lane is the shortest.
- A lap counts when you cross the road. The race ends when somebody crosses it after three full laps.
- You always drive 2.0 tiles a second. A rival's speed is drawn again on every lap, from 1.80 to 2.15, and those in the outer lanes get a little more, because their road is longer.

## Files
| File | Job |
|---|---|
| `build.py` | Makes the Circus, the triggers and the finished scenario |
| `circus.xs` | The countdown, the rivals' pace, the places and the winner |
| `Drivers.per` | Keeps the computer players from giving orders of their own |
| `out/` | The finished scenario |

## Change and rebuild
`pip install AoE2ScenarioParser==0.9.9`, then `python build.py`. On Linux, the XS checker inside that package may first need permission to run (`chmod +x`).
`circus.xs` and `build.py` share twelve variable numbers and the number of the chariot, 1962; change them in both. Check with `python scripts/check_project.py projects/circus_maximus/first_version` and `python -m unittest tests/test_circus_maximus.py`.

The chariot is the War Chariot of the Shu. If your game does not have it, use 448, the Scout Cavalry, in both files.

## Watch for these when you first play it
1. Do the rivals keep to their lanes, or do they jostle at the first turn?
2. Do they drive smoothly from line to line, or stop for a moment at each?
3. Can you win about every other race? If it is too easy, raise `SLOWEST_RIVAL` in `circus.xs`.
4. Does the war chariot truly run at the speed the script gives it?
````

## Before the cloth falls
Run `python build.py`; it stops if the XS checker finds a fault. Then drive one race, holding Shift to click your way round the spina.

I ran forty races outside the game, with chariots that roll in straight lines. A driver who keeps the inner lane won twenty-six of them. And one confession: we drive clockwise, while the Romans kept the spina on their left. Real chariots push each other and swing wide at the turns, so watch the first corner. If the rivals are too slow for you, raise `SLOWEST_RIVAL` in `circus.xs`.

> **They ask:** This is so good. Could we turn it into a season? Three races, and before each one I can bet gold on myself, with proper stakes, all-in allowed. I win if I finish rich.

**Vitruvius:** Now you have added the one thing that every Roman moralist complained about, and every Roman enjoyed. Three races, one purse, and a clerk with an honest face. Here are all the files again, complete.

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

## `circus.xs`
> *[File of 6,645 characters, whole in the lesson itself.]*

## `Drivers.per`
````per
; Drivers: keeps the computer players from giving orders of their own,
; so that a chariot obeys only the scenario, which sends it from one turn to the next.
; build.py puts this text inside the scenario, for the Reds, the Greens and the Whites.

(defrule
	(true)
=>
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-gather-defense-units 0)
	(disable-self)
)
````

## `build.py`
> *[File of 11,459 characters, whole in the lesson itself.]*

## `README.md`
> *[File of 3,105 characters, whole in the lesson itself.]*

## Before you wager the house
Replace the files and run `python build.py` again. In the first season, look at three things: that the stake leaves your purse when the gate opens, that the prize arrives, and that the stalls are full again before the second race.

I rehearsed whole seasons outside the game: the bold driver who won everything ended with 2,700 gold, and the timid one with 400. If that is too generous, lower `WIN_PAYS`; if too hard, lower `GOLD_TO_WIN`, and the words on the screen in `build.py`.

*Panem et circenses*, said Juvenal, and he did not mean it kindly. He never had a clerk on the third square.

---

### 9

> **They ask:** Salve Vitruvi. I always beat the computer the same way, I sit behind walls and let its army die on them. Make me one that fights like Fabius Maximus: it refuses the big battle unless it is winning, and just keeps stinging me and running off. As a mod, with the rules in tidy separate files.

**Vitruvius:** Salve! So you wish for the one Roman who won by not turning up. Hannibal begged him for a battle and got only stragglers cut off at dusk. Your walls will be very lonely.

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

## `source/Fabius.per`
````per
; Fabius the Delayer: a computer opponent who will not give you the battle you want.
; The game lists this file by its name. It does nothing but load the others, in this order.
; Names come first, because a name must exist before a rule uses it.

(load "Fabius/names")
(load "Fabius/delayer")
(load "Fabius/economy")
(load "Fabius/town")
(load "Fabius/army")
````

## `source/Fabius/names.per`
````per
; Every number the other files share. Change them here and nowhere else.

; Goals: the memory of the AI.
(defconst gl-state 1)
(defconst gl-enemy 2)           ; the player he watches
(defconst gl-mine 3)            ; soldiers on his side
(defconst gl-theirs 4)          ; soldiers on theirs
(defconst gl-needed 5)          ; how many he wants before a real battle

; The values gl-state can hold.
(defconst state-watch 1)        ; at home, growing
(defconst state-raid 2)         ; a small party is out, and will soon run
(defconst state-strike 3)       ; the whole army is out

; Timers.
(defconst t-raid 1)
(defconst t-home 2)
(defconst t-again 3)

; His temper.
(defconst first-raid 540)       ; game seconds
(defconst raid-gap 240)         ; seconds from the end of one raid to the next
(defconst raid-length 75)       ; seconds before the raiders turn back
(defconst raid-minimum 8)       ; soldiers he must own before he sends anyone
(defconst raid-share 30)        ; percent of them who go
(defconst strike-percent 150)   ; he fights when he has three soldiers to your two
(defconst strike-minimum 30)    ; and never with fewer than this
(defconst strike-again 120)     ; seconds between orders while he presses

; Villagers in each age.
(defconst hands-dark 24)
(defconst hands-feudal 38)
(defconst hands-castle 90)
````

## `source/Fabius/delayer.per`
> *[File of 3,126 characters, whole in the lesson itself.]*

## `source/Fabius/economy.per`
> *[File of 3,129 characters, whole in the lesson itself.]*

## `source/Fabius/town.per`
> *[File of 3,541 characters, whole in the lesson itself.]*

## `source/Fabius/army.per`
````per
; Soldiers. He never stops raising them; he only chooses when to use them.

(defrule
	(current-age >= feudal-age)
	(unit-type-count-total scout-cavalry-line < 6)
	(can-train scout-cavalry-line)
=>
	(train scout-cavalry-line)
)
(defrule
	(current-age >= feudal-age)
	(unit-type-count-total skirmisher-line < 8)
	(can-train skirmisher-line)
=>
	(train skirmisher-line)
)
(defrule
	(current-age >= feudal-age)
	(unit-type-count-total spearman-line < 8)
	(can-train spearman-line)
=>
	(train spearman-line)
)

; From the Castle Age he gathers for the great day.
(defrule
	(current-age >= castle-age)
	(unit-type-count-total knight-line < 20)
	(can-train knight-line)
=>
	(train knight-line)
)
(defrule
	(current-age >= castle-age)
	(unit-type-count-total skirmisher-line < 20)
	(can-train skirmisher-line)
=>
	(train skirmisher-line)
)
(defrule
	(current-age >= castle-age)
	(unit-type-count-total spearman-line < 20)
	(can-train spearman-line)
=>
	(train spearman-line)
)
(defrule
	(current-age >= castle-age)
	(unit-type-count-total battering-ram-line < 4)
	(can-train battering-ram-line)
=>
	(train battering-ram-line)
)
(defrule
	(current-age >= castle-age)
	(unit-type-count-total my-unique-unit-line < 15)
	(can-train my-unique-unit-line)
=>
	(train my-unique-unit-line)
)

; Better arms
(defrule
	(current-age >= feudal-age)
	(can-research ri-fletching)
=>
	(research ri-fletching)
)
(defrule
	(current-age >= feudal-age)
	(can-research ri-scale-mail)
=>
	(research ri-scale-mail)
)
(defrule
	(current-age >= feudal-age)
	(can-research ri-forging)
=>
	(research ri-forging)
)
(defrule
	(current-age >= castle-age)
	(can-research ri-bloodlines)
=>
	(research ri-bloodlines)
)
(defrule
	(current-age >= castle-age)
	(can-research ri-pikeman)
=>
	(research ri-pikeman)
)
````

## `build.py`
> *[File of 3,587 characters, whole in the lesson itself.]*

## `README.md`
````markdown
# Fabius

A computer opponent for Age of Empires II: Definitive Edition, after Quintus Fabius Maximus, whom Rome called the Delayer. He refuses the great battle. He sends a few soldiers, stings, and is gone again. Only when he is clearly the stronger does he come with everything.

**Status: checked by program, and his rules were rehearsed against a pretend world. Not yet played in the game.**

## Install
Copy the folder `out/Fabius` into your local mods folder:
`C:\Users\<you>\Games\Age of Empires 2 DE\<your number>\mods\local\`
Turn the mod on in the game, then choose **Fabius** as the AI of a computer player.

## His temper
| He sees | He does |
|---|---|
| Nine minutes gone, and 8 soldiers at home | Sends about a third of them to sting you for 75 seconds |
| Four minutes since the last raid ended | Does it again |
| His own town struck during a raid | Calls the raiders home |
| The Castle Age, 30 soldiers, and three to your two | Comes with nearly everyone |
| Fewer soldiers than you, in that battle | Goes home, and waits for another day |

## Files
| File | Job |
|---|---|
| `source/Fabius.per` | The door: loads the others in the right order |
| `source/Fabius/names.per` | Every shared number, with a name |
| `source/Fabius/delayer.per` | When to wait, sting and strike |
| `source/Fabius/economy.per` | Who works at what, new ages, better tools |
| `source/Fabius/town.per` | Houses, farms, camps, towers, workshops |
| `source/Fabius/army.per` | The soldiers and their arms |
| `build.py` | Checks that the files agree, then packs the mod |

Change the files in `source`, never those in `out`, then run `python build.py`. His temper is in `names.per`.

## Good to know
- He knows how many soldiers you have, even those he has not seen. The game gives this number to every AI that asks, and AI tournaments allow it.
- He takes no extra resources.
- He was written for land maps. He builds no ships.
- `attack-now` sends whoever is ready, so a raid may contain slow spearmen as well as horsemen.

## Watch for these when you first play him
1. Does he say "Take your time. I shall certainly take mine"? If not, his files were not found.
2. Do the raiders truly turn round after 75 seconds?
3. Does he reach the Castle Age?

From the main folder, `python -m unittest tests/test_fabius.py` runs the rehearsal.
````

## Before you shut your gates
Keep the folders exactly as they are named above, run `python build.py`, and copy `out/Fabius` into your local mods. If he greets you with "Take your time. I shall certainly take mine", all his files were found.

I have rehearsed his patience outside the game: raids at 9:00, 14:15 and 19:30, each home again after 75 seconds, and no great battle until the numbers were right. How well he manages his farms, only a real game can tell. If the raids annoy you too little, lower `raid-gap` in `names.per`.

*Unus homo nobis cunctando restituit rem*, wrote Ennius: one man, by delaying, gave us back the state. You may come to dislike him.

> **They ask:** he is EVIL and i love him. small problem, my daughter is 8 and wants to play against him too, and he ruins her day. can the difficulty setting in the lobby make him nicer? on the easy ones he should be more of a teacher

**Vitruvius:** Then he must learn a second art, and a harder one: to lose gracefully to somebody aged eight. The old Fabius is still there on Hard and above, untouched, for you. For her there is now a schoolmaster.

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

## `source/Fabius.per`
````per
; Fabius the Delayer: a computer opponent who will not give you the battle you want.
; The game lists this file by its name. It does nothing but load the others, in this order.
; Names come first, because a name must exist before a rule uses it.

(load "Fabius/names")
(load "Fabius/level")
(load "Fabius/delayer")
(load "Fabius/economy")
(load "Fabius/town")
(load "Fabius/army")
````

## `source/Fabius/names.per`
````per
; Every number the other files share. Change them here and nowhere else.

; Goals: the memory of the AI.
(defconst gl-state 1)
(defconst gl-enemy 2)           ; the player he watches
(defconst gl-mine 3)            ; soldiers on his side
(defconst gl-theirs 4)          ; soldiers on theirs
(defconst gl-needed 5)          ; how many he wants before a real battle

; Goals that level.per fills in from the difficulty setting.
(defconst gl-gentle 6)          ; gentle-on or gentle-off
(defconst gl-first-raid 7)      ; game seconds
(defconst gl-raid-gap 8)        ; seconds from the end of one raid to the next
(defconst gl-strike-percent 9)  ; soldiers he wants for every hundred of yours before a real battle
(defconst gl-most-soldiers 10)
(defconst gl-most-hands 11)     ; villagers, whatever the age
(defconst gl-hands 12)          ; villagers he has now
(defconst gentle-on 1)
(defconst gentle-off 0)

; The values gl-state can hold.
(defconst state-watch 1)        ; at home, growing
(defconst state-raid 2)         ; a small party is out, and will soon run
(defconst state-strike 3)       ; the whole army is out
(defconst state-warned 4)       ; a gentle Fabius has said that he is coming

; Timers.
(defconst t-raid 1)
(defconst t-home 2)
(defconst t-again 3)

; His temper.
(defconst fair-warning 60)      ; seconds between a gentle Fabius's warning and his raid
(defconst raid-length 75)       ; seconds before the raiders turn back
(defconst raid-minimum 8)       ; soldiers he must own before he sends anyone
(defconst raid-share 30)        ; percent of them who go
(defconst strike-minimum 30)    ; he never gives battle with fewer than this
(defconst strike-again 120)     ; seconds between orders while he presses
(defconst mercy 200)            ; the number a player types in the chat to send him home

; Villagers before the Castle Age.
(defconst hands-dark 24)
(defconst hands-feudal 38)
````

## `source/Fabius/level.per`
````per
; How hard he plays. The only file that asks for the difficulty.
; Beware: the game counts difficulty backwards. Easiest is 4, easy (Standard) 3, moderate 2, hard 1, hardest 0.
; So "easy or gentler" is written >= easy, and "hard or worse" is written <= hard.

; Easiest and Standard: a teacher. With 14 soldiers he can never reach strike-minimum, so there is no great battle.
(defrule
	(difficulty >= easy)
=>
	(set-goal gl-gentle gentle-on)
	(set-goal gl-first-raid 900)
	(set-goal gl-raid-gap 600)
	(set-goal gl-strike-percent 300)
	(set-goal gl-most-soldiers 14)
	(set-goal gl-most-hands 30)
	(disable-self)
)
; Moderate: he raids less often, and wants two soldiers to your one.
(defrule
	(difficulty == moderate)
=>
	(set-goal gl-gentle gentle-off)
	(set-goal gl-first-raid 720)
	(set-goal gl-raid-gap 420)
	(set-goal gl-strike-percent 200)
	(set-goal gl-most-soldiers 60)
	(set-goal gl-most-hands 55)
	(disable-self)
)
; Hard, Hardest and Extreme: Fabius as he was.
(defrule
	(difficulty <= hard)
=>
	(set-goal gl-gentle gentle-off)
	(set-goal gl-first-raid 540)
	(set-goal gl-raid-gap 240)
	(set-goal gl-strike-percent 150)
	(set-goal gl-most-soldiers 200)
	(set-goal gl-most-hands 90)
	(disable-self)
)
````

## `source/Fabius/delayer.per`
> *[File of 4,333 characters, whole in the lesson itself.]*

## `source/Fabius/economy.per`
> *[File of 3,225 characters, whole in the lesson itself.]*

## `source/Fabius/town.per`
> *[File of 3,541 characters, whole in the lesson itself.]*

## `source/Fabius/army.per`
````per
; Soldiers. He never stops raising them; he only chooses when to use them.
; level.per says how many he may own.

(defrule
	(current-age >= feudal-age)
	(unit-type-count-total scout-cavalry-line < 6)
	(up-compare-goal gl-mine g:< gl-most-soldiers)
	(can-train scout-cavalry-line)
=>
	(train scout-cavalry-line)
)
(defrule
	(current-age >= feudal-age)
	(unit-type-count-total skirmisher-line < 8)
	(up-compare-goal gl-mine g:< gl-most-soldiers)
	(can-train skirmisher-line)
=>
	(train skirmisher-line)
)
(defrule
	(current-age >= feudal-age)
	(unit-type-count-total spearman-line < 8)
	(up-compare-goal gl-mine g:< gl-most-soldiers)
	(can-train spearman-line)
=>
	(train spearman-line)
)

; From the Castle Age he gathers for the great day.
(defrule
	(current-age >= castle-age)
	(unit-type-count-total knight-line < 20)
	(up-compare-goal gl-mine g:< gl-most-soldiers)
	(can-train knight-line)
=>
	(train knight-line)
)
(defrule
	(current-age >= castle-age)
	(unit-type-count-total skirmisher-line < 20)
	(up-compare-goal gl-mine g:< gl-most-soldiers)
	(can-train skirmisher-line)
=>
	(train skirmisher-line)
)
(defrule
	(current-age >= castle-age)
	(unit-type-count-total spearman-line < 20)
	(up-compare-goal gl-mine g:< gl-most-soldiers)
	(can-train spearman-line)
=>
	(train spearman-line)
)
(defrule
	(current-age >= castle-age)
	(unit-type-count-total battering-ram-line < 4)
	(up-compare-goal gl-mine g:< gl-most-soldiers)
	(can-train battering-ram-line)
=>
	(train battering-ram-line)
)
(defrule
	(current-age >= castle-age)
	(unit-type-count-total my-unique-unit-line < 15)
	(up-compare-goal gl-mine g:< gl-most-soldiers)
	(can-train my-unique-unit-line)
=>
	(train my-unique-unit-line)
)

; Better arms
(defrule
	(current-age >= feudal-age)
	(can-research ri-fletching)
=>
	(research ri-fletching)
)
(defrule
	(current-age >= feudal-age)
	(can-research ri-scale-mail)
=>
	(research ri-scale-mail)
)
(defrule
	(current-age >= feudal-age)
	(can-research ri-forging)
=>
	(research ri-forging)
)
(defrule
	(current-age >= castle-age)
	(can-research ri-bloodlines)
=>
	(research ri-bloodlines)
)
(defrule
	(current-age >= castle-age)
	(can-research ri-pikeman)
=>
	(research ri-pikeman)
)
````

## `build.py`
> *[File of 3,587 characters, whole in the lesson itself.]*

## `README.md`
````markdown
# Fabius

A computer opponent for Age of Empires II: Definitive Edition, after Quintus Fabius Maximus, whom Rome called the Delayer. He refuses the great battle. He sends a few soldiers, stings, and is gone again. Only when he is clearly the stronger does he come with everything. On the lower difficulties he becomes a teacher.

**Status: checked by program, and his rules were rehearsed against a pretend world. Not yet played in the game.**

## Install
Copy the folder `out/Fabius` into your local mods folder:
`C:\Users\<you>\Games\Age of Empires 2 DE\<your number>\mods\local\`
Turn the mod on in the game, then choose **Fabius** as the AI of a computer player.

## His temper
| | Easiest, Standard | Moderate | Hard, Hardest, Extreme |
|---|---|---|---|
| First raid | 15:00, with a minute's warning in the chat | 12:00 | 9:00 |
| Between raids | 10 minutes | 7 minutes | 4 minutes |
| Soldiers, at most | 14 | 60 | 200 |
| Villagers, at most | 30 | 55 | 90 |
| The great battle | never | with 2 soldiers to your 1 | with 3 to your 2 |
| If you type **200** in the chat | goes home, and waits ten minutes | refuses | refuses |

He needs at least 8 soldiers to raid and at least 30 to give battle. A raid lasts 75 seconds.

## Files
| File | Job |
|---|---|
| `source/Fabius.per` | The door: loads the others in the right order |
| `source/Fabius/names.per` | Every shared number, with a name |
| `source/Fabius/level.per` | How hard he plays at each difficulty |
| `source/Fabius/delayer.per` | When to wait, sting and strike |
| `source/Fabius/economy.per` | Who works at what, new ages, better tools |
| `source/Fabius/town.per` | Houses, farms, camps, towers, workshops |
| `source/Fabius/army.per` | The soldiers and their arms |
| `build.py` | Checks that the files agree, then packs the mod |

Change the files in `source`, never those in `out`, then run `python build.py`. To make him kinder or crueller, change `level.per` only.

## Good to know
- He knows how many soldiers you have, even those he has not seen. The game gives this number to every AI that asks, and AI tournaments allow it.
- He takes no extra resources.
- He was written for land maps. He builds no ships.
- `attack-now` sends whoever is ready, so a raid may contain slow spearmen as well as horsemen.

## Watch for these when you first play him
1. Does he say "Take your time. I shall certainly take mine"? If not, his files were not found.
2. Do the raiders truly turn round after 75 seconds?
3. Does he reach the Castle Age?
4. On Standard, does the warning come a minute before the riders?
5. Type 200 in the chat, so that he can see it. Does he go home?

The folder `first_version` holds the Fabius who had no mercy.

From the main folder, `python -m unittest tests/test_fabius.py` runs the rehearsal.
````

## Before the lesson begins
Run `python build.py` again and replace the mod. Then play the first sixteen minutes on Standard yourself. You should see the warning at 15:00 and a small raid at 16:00. Type 200, and he should turn round.

The rules were rehearsed outside the game on all six difficulties, but not played. If he is still too much for her, change only the first block of `level.per`: fewer soldiers, or a longer `gl-raid-gap`. When she beats him on Standard, try Moderate, where there is no warning.

*Festina lente*, hurry slowly: Augustus was fond of the saying, though he said it in Greek. It is good advice at any age.

---

### 10

> **They ask:** I teach Latin to 12 year olds and they all play aoe2. Could you build me a scenario where the Sphinx asks riddles and you answer by walking to the right spot? No killing, it's for a classroom. A handful of riddles, some tension, a proper ending.

**Vitruvius:** Magister, or magistra, salve! You propose to smuggle learning into a game of conquest. The Trojans would have admired the method. Here is a Sphinx who eats nobody your pupils will miss.

## The plan
You install one file. The finished scenario carries the script inside it.

1. `sphinx.xs`: chooses the riddles, keeps the time, and judges.
2. `build.py`: holds the eight riddles, makes the rock, the three squares and the triggers, and joins the script to them.
3. `README.md`: how to play, change and rebuild it.

**How it plays:** a riddle stands at the top of the screen for half a minute, with three answers. The pupil sends a villager to the square with one, two or three torches. Five right answers win; the third mistake loses. The first two mistakes each cost him a friend, who quietly disappears. No blood.

**How they connect**
- The script cannot show a riddle, and the triggers cannot choose one well. So the script draws a number and puts it into the variable `ASK`. Riddle 4 has a trigger that waits for `ASK` to be 4. It shows the words, and tells the script which square is right, through `CORRECT`.
- In this way `sphinx.xs` never holds a single word of a riddle. We may change them all, and it will not notice.
- The numbers of the nine variables must match in both files.

**Two small cares**
- No riddle comes twice in a game. The script ticks off each one, and draws only among those that are left.
- Standing nowhere is a mistake. Otherwise the wisest strategy would be silence.

## `sphinx.xs`
> *[File of 3,048 characters, whole in the lesson itself.]*

## `build.py`
> *[File of 8,186 characters, whole in the lesson itself.]*

## `README.md`
````markdown
# The Sphinx of Thebes

A single-player scenario for Age of Empires II: Definitive Edition, without a single blow. The Sphinx asks, and you answer by standing on the right square. Solve five riddles before you have made three mistakes.

**Status: built and checked by program. Whole games were rehearsed outside the game. Not yet played in the game.**

## Play
Copy `out/The Sphinx of Thebes.aoe2scenario` into your game's scenario folder. The script is inside it.

- A riddle appears at the top of the screen with three answers. You have 30 seconds.
- Send your thinker, the villager, to the square with one, two or three torches. Where he stands at the last second is your answer. Nowhere is a wrong answer.
- Each of the first two mistakes costs you a friend. The third costs you everything.
- The riddles come in a new order each time, and none comes twice in one game.

## Files
| File | Job |
|---|---|
| `build.py` | Holds the riddles, makes the rock, the squares and the triggers |
| `sphinx.xs` | Chooses the riddles, keeps the time, judges |
| `out/` | The finished scenario |

## Change and rebuild
`pip install AoE2ScenarioParser==0.9.9`, then `python build.py`. On Linux, the XS checker inside that package may first need permission to run (`chmod +x`).
`sphinx.xs` and `build.py` share nine variable numbers; change them in both. If you change `TO_SOLVE` or `LIVES` in `sphinx.xs`, you need at least TO_SOLVE + LIVES - 1 riddles.
Check with `python scripts/check_project.py projects/sphinx_of_thebes/first_version` and `python -m unittest tests/test_sphinx_of_thebes.py`.

## Watch for these when you first play it
1. Does the whole riddle fit at the top of the screen, with its three answers?
2. Does it stay there long enough? It is set to 28 seconds.
3. Can you see which square has one torch, and which has three?
4. Does the old riddle vanish before the next one comes?
````

## Before the lesson
Run `python build.py`; it stops if the XS checker finds a fault. Then play it once yourself. I have rehearsed whole games outside the game, but have not seen the screen, so look whether the longest riddle fits.

If half a minute is too short for twelve-year-olds, raise `THINKING` in `sphinx.xs`, and `display_time` in `build.py` to two seconds less.

One of the riddles, the two sisters, was already old when Rome was young. They need not know.

> **They ask:** They LOVED it, one of them actually screamed. Now I want to put in my own questions, vocabulary and so on, a different set each week. But I really can't program. Is there a way to have them in a simple list, like a spreadsheet?

**Vitruvius:** A scream, over a riddle! Quintilian taught for twenty years and never records one. From now on you need no program, only a list. You change it on Sunday evening, and on Monday there is a new Sphinx.

## What has changed
1. `riddles.csv` is new. It opens in any spreadsheet. One line for each question: the question, the right answer, and two wrong ones.
2. `build.py` no longer contains a single riddle. It reads the list, checks it, and makes the triggers from it.
3. `sphinx.xs` is unchanged, for it never knew the words.

**Each week**
1. Open `riddles.csv` and write your questions over mine. Always put **the right answer first**. The program mixes the three, so nobody can learn that it is always the first square.
2. Save it as CSV UTF-8, so that accents and long vowels survive.
3. Run `python build.py`, and give the class the new file from `out`.

You need at least seven questions, because a pupil who solves four and misses two must be asked a seventh. Ten or twenty are better, since then every game is different.

**If something is wrong in the list**, nothing is built, and you are told where, in plain words: "line 7: needs a riddle and three answers", or "line 2: two answers are the same". Two other traps are dealt with quietly. In some countries Excel puts semicolons between the columns instead of commas, and it often leaves an invisible mark at the start of the file. Both are understood.

## `riddles.csv`
````csv
riddle,right,wrong,also wrong
"What goes on four feet in the morning, two at noon, and three in the evening?",Man,A lame horse,The sun
Two sisters: each gives birth to the other. Who are they?,Day and night,Rome and Carthage,Bread and wine
"My mother bore me, and soon I shall bear her. What am I?",Ice,An egg,A river
"The more you take, the more you leave behind. What are they?",Footsteps,Debts,Taxes
"I speak without a mouth, and know every language. What am I?",An echo,A god,A letter
"I eat and I grow. Give me drink, and I die. What am I?",Fire,A wolf,A miser
"It is yours alone, yet others use it more than you do. What is it?",Your name,Your purse,Your chair
I have cities without houses and rivers without water. What am I?,A map,A dream,An old man's story
````

## `sphinx.xs`
> *[File of 3,048 characters, whole in the lesson itself.]*

## `build.py`
> *[File of 9,262 characters, whole in the lesson itself.]*

## `README.md`
````markdown
# The Sphinx of Thebes

A single-player scenario for Age of Empires II: Definitive Edition, without a single blow. The Sphinx asks, and you answer by standing on the right square. Solve five riddles before you have made three mistakes. You can write the riddles yourself.

**Status: built and checked by program. Whole games were rehearsed outside the game. Not yet played in the game.**

## Play
Copy `out/The Sphinx of Thebes.aoe2scenario` into your game's scenario folder. The script is inside it.

- A riddle appears at the top of the screen with three answers. You have 30 seconds.
- Send your thinker, the villager, to the square with one, two or three torches. Where he stands at the last second is your answer. Nowhere is a wrong answer.
- Each of the first two mistakes costs you a friend. The third costs you everything.
- The riddles come in a new order each time, and none comes twice in one game.

## Write your own riddles
Open `riddles.csv` in any spreadsheet or text editor. One line for each riddle, in this order:

| riddle | right | wrong | also wrong |
|---|---|---|---|
| I eat and I grow. Give me drink, and I die. What am I? | Fire | A wolf | A miser |

- Always write the right answer first. The program mixes the three, so nobody can guess by the square.
- You need at least 7 riddles. There is no upper limit in the program.
- In a plain text editor, put a riddle with a comma in it between "quotation marks". A spreadsheet does this by itself.
- Save as CSV UTF-8, then run `python build.py`. If a line is wrong, it tells you which one, and builds nothing.

## Files
| File | Job |
|---|---|
| `riddles.csv` | The riddles and their answers |
| `build.py` | Reads the riddles, makes the rock, the squares and the triggers |
| `sphinx.xs` | Chooses the riddles, keeps the time, judges |
| `out/` | The finished scenario |

## Change and rebuild
`pip install AoE2ScenarioParser==0.9.9`, then `python build.py`. On Linux, the XS checker inside that package may first need permission to run (`chmod +x`).
`sphinx.xs` and `build.py` share nine variable numbers; change them in both. If you change `TO_SOLVE` or `LIVES` in `sphinx.xs`, you need at least TO_SOLVE + LIVES - 1 riddles.
Check with `python scripts/check_project.py projects/sphinx_of_thebes` and `python -m unittest tests/test_sphinx_of_thebes.py`.

## Watch for these when you first play it
1. Does the whole riddle fit at the top of the screen, with its three answers?
2. Does it stay there long enough? It is set to 28 seconds.
3. Can you see which square has one torch, and which has three?
4. Does the old riddle vanish before the next one comes?

The folder `first_version` holds the scenario with the riddles inside the program.
````

## Before Monday
Put the four files in one folder, change a single line of the list, and run `python build.py`. The program tells you how many riddles it found. If that number is right, the rest will be too.

For vocabulary, a line may be as short as this: `agricola,farmer,sailor,field`. Keep questions to about the length of mine, or they may not fit the screen.

*Docendo discimus*, they say: we learn by teaching. Your pupils will soon ask to write the list themselves. Let them.

---

### 11

> **They ask:** Map request! Teutoburg forest, like the whole map is dense woods and everybody sits in their own clearing, and theres only one little road out. good stuff hidden in the woods. standard resources at home so its still a normal game. DE, 2-8 players

**Vitruvius:** Three legions marched into that forest, and the forest kept them. Your friends will at least have a Town Center. Let us plant some trees.

## The plan
A map and nothing more, so there is one script and a small program that packs it.

1. `source/Teutoburg.rms`: the wood, the clearings, the roads and what is hidden.
2. `build.py`: draws the icon and packs the mod.
3. `README.md`: how to install, play and change it.

**How the forest is made:** backwards. The whole map is `base_terrain PINE_FOREST`, and the homes are clearings cut out of it. So there is no place where the woods are thin.

**The one road.** Here lies the trap of this map.
- The usual command, `create_connect_all_players_land`, joins every home to every other home. With eight players that is twenty-eight roads, and no forest left.
- Joining by zones does not help either, since lands that share a zone are all joined to each other.
- So we use `create_connect_to_nonplayer_land`. It joins homes to neutral lands only. There is exactly one neutral land, the grove in the middle, and therefore exactly one road from each home.

**The good stuff.** Four glades lie somewhere in the wood, each with five gold mines and a wolf, and with two relics among them. No road leads there. They are made after the roads, as a terrain of their own, so that the gold can be told to lie on that ground and nowhere else.

## `source/Teutoburg.rms`
> *[Map of 3,529 characters, whole in the lesson itself.]*

## `build.py`
````python
"""Build the mod folder and its zip: out/Teutoburg/ and out/Teutoburg.zip

Setup:  pip install pillow
Run:    python build.py
"""
import json, math, shutil, zipfile
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
NAME, OUT = "Teutoburg", HERE / "out"


def icon(forest="#24452b", ground="#7f9a4a", path="#8a6a3f", size=256, players=4):
    """The map seen from above, in the game's diamond shape, with clear corners."""
    big, tiles = size * 4, 168
    picture = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    draw, half = ImageDraw.Draw(picture), big / 2
    draw.polygon([(0, half), (half, 0), (big, half), (half, big)], fill=forest)
    spot = lambda angle, reach: (half + big * reach * math.cos(angle) / math.sqrt(2), half + big * reach * math.sin(angle) / math.sqrt(2))
    def clearing(at, radius):
        r = big * radius / tiles / math.sqrt(2)
        draw.ellipse([at[0] - r, at[1] - r, at[0] + r, at[1] + r], fill=ground)
    homes = [spot(math.pi / 4 + i * 2 * math.pi / players, .38) for i in range(players)]
    glades = [spot(i * math.pi / 2 + .2, .24) for i in range(4)]            # in the game they lie elsewhere every time
    for at in homes: draw.line([at, (half, half)], fill=path, width=26)
    for at in homes: clearing(at, 12)
    for at in glades: clearing(at, 5)
    clearing((half, half), 9)
    return picture.resize((size, size), Image.LANCZOS)


def main():
    mod = OUT / NAME
    if mod.exists(): shutil.rmtree(mod)
    maps = mod / "resources/_common/random-map-scripts"
    maps.mkdir(parents=True)
    shutil.copy(HERE / "source" / f"{NAME}.rms", maps)
    icon().save(maps / f"{NAME}.png")
    flat = Image.new("RGB", (256, 256), "#f4eddc"); flat.paste(icon(), mask=icon()); flat.save(mod / "thumbnail.jpg")
    info = {"Author": "Vitruvius", "CacheStatus": 0, "Description": "One great wood, one narrow road to every home.", "Title": NAME}
    (mod / "info.json").write_text(json.dumps(info), encoding="utf-8")
    # In the zip, the folders must sit at the top, not inside a folder with the mod's name.
    with zipfile.ZipFile(OUT / f"{NAME}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(p for p in mod.rglob("*") if p.is_file()):
            z.writestr(zipfile.ZipInfo(f.relative_to(mod).as_posix(), (2000, 1, 1, 0, 0, 0)), f.read_bytes(), zipfile.ZIP_DEFLATED)
    print("Built", NAME)


if __name__ == "__main__":
    main()
````

## `README.md`
````markdown
# Teutoburg

A random map for Age of Empires II: Definitive Edition, for 2 to 8 players. Every home is a clearing with a single narrow road, and all the roads meet in a grove in the middle.

**Status: built and checked by program. Not yet played in the game.**

## Install
Copy the folder `out/Teutoburg` into your local mods folder:
`C:\Users\<you>\Games\Age of Empires 2 DE\<your number>\mods\local\`
Or upload `out/Teutoburg.zip` to the official mods website. When you set up a game, look for **Teutoburg** among the custom maps.

## Play
| Where | What |
|---|---|
| Your clearing | 7 gold mines, 5 stone mines, berries, sheep, 2 boars |
| The grove, where all roads meet | 3 relics and the deer |
| Four hidden glades | 5 gold mines each, wolves, and 2 relics between them. No road leads there: cut your way in |

Your neighbour can only reach you by your own road, until he thinks of using an axe. Wood is everywhere, so watch your walls: they are made of trees.

## Files
| File | Job |
|---|---|
| `source/Teutoburg.rms` | The wood, the clearings, the roads and the objects |
| `build.py` | Draws the icon and packs the mod |
| `out/` | The finished mod and its zip |

Never change the files in `out`. Change those in `source`, then run `python build.py` (it needs `pip install pillow`).

## Watch for these when you first play it
1. Has every home exactly one road? The map guide says that the command we use joins homes to neutral lands only.
2. Are there four glades? On a small map with many players, some may find no room.
3. Does the gold lie in the glades, and not among the trees?
4. How soon do players cut through? If too soon, use a larger map.

Check with `python -m unittest tests/test_teutoburg.py`.
````

## Before the legions march
Put the script in a folder named `source`, run `python build.py`, and copy `out/Teutoburg` into your local mods. Start one game alone with the map revealed, and count the roads and the glades. I have checked the script by program, but not in the game.

If players cut through to each other too early, take the next larger map size. If the roads are too easy to wall, raise the 2 in `terrain_size`.

*Quintili Vare, legiones redde!* cried Augustus, and beat his head on the door: Varus, give me back my legions. Mind the trees.

> **They ask:** so good. my friends want a snowy version too. BUT please not two separate map files that i have to keep in sync, ive done that before, changed the gold in one and forgot the other and got yelled at

**Vitruvius:** You were yelled at for a fault of method, not of character, and we can cure the method. There will be two maps in the game and one map in your folder. Change the gold once, and it is changed in both.

## What has changed
**The script now has gaps.** Where summer and winter differ, `source/Teutoburg.rms` no longer says `PINE_FOREST` but `@FOREST@`, not `GRASS` but `@GROUND@`, and so on. Everything else, the roads, the glades, the gold, stands there once.

**`build.py` fills the gaps.** Near the top is a list named `SEASONS`, with one block for each map. The program goes through the list, fills in the words, and writes `Teutoburg.rms` and `Teutoburg Winter.rms` into the same mod, each with its own icon.

**So, where do I change what?**

| You want to change | Change it in |
|---|---|
| Something for both maps, like the gold | `source/Teutoburg.rms` |
| Something for one season, like the wolves | its block in `SEASONS` |
| Anything in `out` | never. It is written anew each time |

**Winter is a little different to play**, not only to look at: fewer berries and deer, two more sheep to make up for it, and three wolves in every glade. If you want pure decoration, give both blocks the same numbers.

**The trap, avoided.** If you add a gap to the map and forget it in one season, the game would find a word like `@DEER@` and make nonsense of it. So the program compares the gaps with each block, stops, and names the one that is missing.

The summer map is, word for word, the one your friends already know.

## `source/Teutoburg.rms`
> *[Map of 3,665 characters, whole in the lesson itself.]*

## `build.py`
> *[File of 3,797 characters, whole in the lesson itself.]*

## `README.md`
````markdown
# Teutoburg

Two random maps for Age of Empires II: Definitive Edition, for 2 to 8 players: the same great wood in summer and in winter. Every home is a clearing with a single narrow road, and all the roads meet in a grove in the middle.

**Status: built and checked by program. Not yet played in the game.**

## Install
Copy the folder `out/Teutoburg` into your local mods folder:
`C:\Users\<you>\Games\Age of Empires 2 DE\<your number>\mods\local\`
Or upload `out/Teutoburg.zip` to the official mods website. Both maps are in the one mod: look for **Teutoburg** and **Teutoburg Winter**.

## Play
| Where | What |
|---|---|
| Your clearing | 7 gold mines, 5 stone mines, berries, sheep, 2 boars |
| The grove, where all roads meet | 3 relics and the deer |
| Four hidden glades | 5 gold mines each, wolves, and 2 relics between them. No road leads there: cut your way in |

Your neighbour can only reach you by your own road, until he thinks of using an axe. Wood is everywhere, so watch your walls: they are made of trees.

| | Teutoburg | Teutoburg Winter |
|---|---|---|
| Berry bushes at home | 6 | 4 |
| Sheep at home | 8 | 10 |
| Deer in the grove | 6 | 3 |
| Wolves in each glade | 1 | 3 |

## Files
| File | Job |
|---|---|
| `source/Teutoburg.rms` | The wood, the clearings, the roads and the objects, for both seasons |
| `build.py` | Holds the list of seasons, makes one map for each, draws the icons and packs the mod |
| `out/` | The finished mod and its zip |

Never change the files in `out`. Change those in `source` or the list `SEASONS`, then run `python build.py` (it needs `pip install pillow`).

## One more season
Copy one block of `SEASONS` in `build.py`, give it a new name, and change its words. For autumn, for example, you need the name of a forest, a ground and a tree. If you forget a mark, the program tells you which.

## Watch for these when you first play it
1. Has every home exactly one road? The map guide says that the command we use joins homes to neutral lands only.
2. Are there four glades? On a small map with many players, some may find no room.
3. Does the gold lie in the glades, and not among the trees?
4. How soon do players cut through? If too soon, use a larger map.

Check with `python -m unittest tests/test_teutoburg.py`.

The folder `first_version` holds the single map, before winter came.
````

## Before the first snow
Replace your files with these, run `python build.py`, and copy the new `out/Teutoburg` over the old one. Then try your own misfortune on purpose: change the 7 of the home gold in the source to 8, build again, and look into both finished maps. Both should say 8.

I have checked both by program, not in the game. Look whether the roads are easy to see in the snow. If not, choose another number for `PATH` in the winter block.

Autumn would now cost you one more block of five lines. *Semel scribe, bis lege*, one might say: write once, read twice. Nobody ancient said it, but somebody should have.

---

[Next page](projects_v1_03.md)
