# Projects of several files, page 2 of 2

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

[Back to the list](README.md)
