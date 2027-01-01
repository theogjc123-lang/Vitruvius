# AI scripts: every command, the laws, mendings, and whole AIs, page 9 of 10

### 1184

> **They ask:** Should my villagers fight soldiers in the town?

**Vitruvius:** `sn-allow-civilian-defense` decides: 0 against animals only, 1 against weak men without bows, 2 against all weak ones that are not faster than they, 3 against all weak ones. 1 is the usual.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-allow-civilian-defense 1)
    (disable-self)
)
```

---

### 1185

> **They ask:** Which fact tells me that we hold the monument in King of the Hill?

**Vitruvius:** `(hold-koh-ruin)`, for you or your team.

```per
(defrule
    (not (hold-koh-ruin))
    (game-time > 900)
=>
    (set-strategic-number sn-gather-idle-soldiers-at-center 1)
    (disable-self)
)
```

---

### 1186

> **They ask:** Which word holds the whole line of the Ghulam in an AI script?

**Vitruvius:** Use the line, `ghulam-line`. In it: Ghulam (`ghulam`, 1747), Elite Ghulam (`elite-ghulam`, 1749). They come from: Castle.

```per
(defrule
    (can-train ghulam-line)
    (unit-type-count-total ghulam-line < 15)
=>
    (train ghulam-line)
)
```

---

### 1187

> **They ask:** When -total and when not?

**Vitruvius:** `-total` includes what is being trained or built. Use it for limits, or you get too many. Use the plain count when something must already stand there.

```per
(defrule
    (can-build barracks)
    (building-type-count-total barracks < 1)
=>
    (build barracks)
)

(defrule
    (building-type-count barracks >= 1)
    (can-build archery-range)
    (building-type-count-total archery-range < 1)
=>
    (build archery-range)
)
```

---

### 1188

> **They ask:** What is the exact form of `players-current-age-time`?

**Vitruvius:** Three: `PlayerNumber`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(players-current-age-time target-player > 300)
```

---

### 1189

> **They ask:** Units from a far barracks never join the attack groups.

**Vitruvius:** `sn-group-form-distance` is how far apart men may stand and still form a group, 20 at first and 30 at most.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-group-form-distance 30)
    (disable-self)
)
```

---

### 1190

> **They ask:** I keep mixing up the parameters of `up-find-status-local`. Which come in which place?

**Vitruvius:** Four: `typeOp`, `UnitId`, `typeOp` and `Value`. It may stand on either side of `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-find-status-local c: castle c: 1)
```

---

### 1191

> **They ask:** How do I measure how long my rules take?

**Vitruvius:** Get a stamp with `(up-get-precise-time 0 gl-begin)` at the top, and at the end `(up-get-precise-time gl-begin gl-spent)`: that is the time since the stamp. A pass of more than 20 milliseconds begins to lag.

```per
(defconst gl-begin 101)
(defconst gl-spent 102)

(defrule
    (true)
=>
    (up-get-precise-time 0 gl-begin)
)

(defrule
    (true)
=>
    (up-get-precise-time gl-begin gl-spent)
)

(defrule
    (up-compare-goal gl-spent > 20)
=>
    (up-chat-data-to-self "Slow pass: %d ms" g: gl-spent)
    (disable-self)
)
```

---

### 1192

> **They ask:** Write the AI rule that researches Bracer.

**Vitruvius:** The name is `ri-bracer` (technology 201, Blacksmith, from the Imperial Age on).

```per
(defrule
    (can-research ri-bracer)
=>
    (research ri-bracer)
)
```

---

### 1193

> **They ask:** Is game-time in real seconds?

**Vitruvius:** `(game-time >= 600)`: game seconds since the start. At speed 2.0 that is five minutes on your own clock. The fact stays true afterwards, so end the rule with `(disable-self)` if it should act once.

```per
(defrule
    (game-time >= 600)
=>
    (set-strategic-number sn-maximum-town-size 30)
    (disable-self)
)
```

---

### 1194

> **They ask:** How does an AI script research Elite Genitour?

**Vitruvius:** The name is `ri-elite-genitour` (technology 599, Archery Range, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-genitour)
=>
    (research ri-elite-genitour)
)
```

---

### 1195

> **They ask:** Write the AI rule that researches Champion.

**Vitruvius:** The name is `ri-champion` (technology 264, Barracks, from the Imperial Age on).

```per
(defrule
    (can-research ri-champion)
=>
    (research ri-champion)
)
```

---

### 1196

> **They ask:** Do I really need can-train before train?

**Vitruvius:** Yes. Before `build`, `research`, `train`, `buy-commodity` and the walls stands the `can-` of the same name. Without it the order may be lost, or a building may block its queue for good.

```per
(defrule
    (can-train villager)
    (unit-type-count-total villager < 80)
=>
    (train villager)
)
```

---

### 1197

> **They ask:** How do I pull my AI's whole army back to the town center?

**Vitruvius:** `(up-retreat-now)`. Men within 6 tiles of the town center stay as they are, and scouts are not called. After an `attack-now`, reset that first. Do not call it in every pass.

```per
(defconst t-rest 2)

(defrule
    (true)
=>
    (enable-timer t-rest 60)
    (disable-self)
)

(defrule
    (timer-triggered t-rest)
    (defend-soldier-count < 5)
    (town-under-attack)
=>
    (up-reset-attack-now)
    (up-retreat-now)
    (enable-timer t-rest 60)
)
```

---

### 1198

> **They ask:** My AI researches nothing though the rule says (research ri-loom). What is missing?

**Vitruvius:** The condition `(can-research ri-loom)`. It asks for the civilization, the age, the free resources and a building with nothing in its queue. Technologies begin with `ri-`, but the ages do not.

```per
(defrule
    (can-research ri-loom)
    (unit-type-count villager >= 15)
=>
    (research ri-loom)
)
```

---

### 1199

> **They ask:** How does an AI script research Elite Jaguar Warrior?

**Vitruvius:** The name is `ri-elite-jaguar-man`, and DE also knows `ri-elite-jaguar-warrior` (technology 432, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-jaguar-man)
=>
    (research ri-elite-jaguar-man)
)
```

---

### 1200

> **They ask:** How many things does `up-compare-flag` take, and in which order?

**Vitruvius:** Three: `GoalId`, `compareOp` and `Flag`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-compare-flag gl-seen == saw-castle)
```

---

### 1201

> **They ask:** Does a taunt have to be cleared in an AI script?

**Vitruvius:** `acknowledge-taunt`, with the same player and the same number. Without it the taunt counts as still heard in each pass, and the answer repeats.

```per
(defrule
    (taunt-detected any-ally 3)
    (food-amount >= 300)
=>
    (acknowledge-taunt this-any-ally 3)
    (tribute-to-player this-any-ally food 200)
)
```

---

### 1202

> **They ask:** I set my variable at the top and it is refused.
>
> ```per
> (defrule
>     (true)
> =>
>     (defconst gl-plan 101)
>     (set-goal gl-plan 2)
>     (disable-self)
> )
> ```

**Vitruvius:** `defconst` stands outside of rules, and a goal is set by `set-goal`.

```per
(defconst gl-plan 101)

(defrule
    (true)
=>
    (set-goal gl-plan 2)
    (disable-self)
)
```

---

### 1203

> **They ask:** How does an AI script research Elite Shrivamsha Rider?

**Vitruvius:** The name is `ri-elite-shrivamsha-rider` (technology 843, Stable, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-shrivamsha-rider)
=>
    (research ri-elite-shrivamsha-rider)
)
```

---

### 1204

> **They ask:** What is the exact form of `up-set-placement-data`?

**Vitruvius:** Four: `PlayerNumber`, `ObjectId`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-set-placement-data my-player-number mining-camp c: 3)
```

---

### 1205

> **They ask:** What is the exact form of `up-get-focus-fact`?

**Vitruvius:** Three: `FactId`, `FactParameter` and `OutputGoalId`. It may stand on either side of `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. For example:

```per
(up-get-focus-fact current-score 0 gl-score)
```

---

### 1206

> **They ask:** Write the AI rule that researches Burgundian Vineyards.

**Vitruvius:** The name is `ri-burgundian-vineyards` (technology 754, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-burgundian-vineyards)
=>
    (research ri-burgundian-vineyards)
)
```

---

### 1207

> **They ask:** How does an AI script research Torsion Engines?

**Vitruvius:** The name is `ri-torsion`, and DE also knows `ri-torsion-engines` (technology 575, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-torsion)
=>
    (research ri-torsion)
)
```

---

### 1208

> **They ask:** My .per file is in the folder but the AI does not appear in the list. Why?

**Vitruvius:** Two with the same name: `Name.per` with the rules and an empty `Name.ai` beside it. The game lists the `.ai` files. Both lie in the ai folder, `resources/_common/ai` in a mod.

---

### 1209

> **They ask:** I order villagers to attack something far away and they give up. Why?

**Vitruvius:** The engine calls attacking villagers back. `sn-villager-attack-reset` 0 switches that off.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-villager-attack-reset 0)
    (disable-self)
)
```

---

### 1210

> **They ask:** How many things does `up-find-status-remote` take, and in which order?

**Vitruvius:** Four: `typeOp`, `UnitId`, `typeOp` and `Value`. It may stand on either side of `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-find-status-remote c: watch-tower c: 1)
```

---

### 1211

> **They ask:** How do I store the height of a tile in a goal?

**Vitruvius:** `(up-get-point-elevation gl-spot-x gl-height)`.

```per
(defconst gl-spot-x 101)
(defconst gl-spot-y 102)
(defconst gl-height 103)

(defrule
    (true)
=>
    (up-get-point position-self gl-spot-x)
    (up-get-point-elevation gl-spot-x gl-height)
    (disable-self)
)
```

---

### 1212

> **They ask:** A building blocks its own queue. How do I clear it?

**Vitruvius:** `(up-reset-placement c: market)` empties the waiting list for that type. Use it rarely, after a long wait and not in every pass.

```per
(defconst t-market 3)

(defrule
    (up-pending-placement c: market)
    (not (timer-triggered t-market))
    (up-timer-status t-market == timer-disabled)
=>
    (enable-timer t-market 120)
)

(defrule
    (timer-triggered t-market)
=>
    (up-reset-placement c: market)
    (disable-timer t-market)
)
```

---

### 1213

> **They ask:** I keep mixing up the parameters of `up-gaia-type-count`. Which come in which place?

**Vitruvius:** Four: `typeOp`, `Resource`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-gaia-type-count c: gold < 1)
```

---

### 1214

> **They ask:** The goal should be at least that much.
>
> ```per
> (defconst gl-wave 101)
> (defrule
>     (goal gl-wave >= 3)
> =>
>     (attack-now)
>     (set-goal gl-wave 0)
> )
> ```

**Vitruvius:** `goal` asks only for an exact value and takes no sign. For "at least" there is `up-compare-goal`.

```per
(defconst gl-wave 101)

(defrule
    (up-compare-goal gl-wave >= 3)
=>
    (attack-now)
    (set-goal gl-wave 0)
)
```

---

### 1215

> **They ask:** Write the AI rule that researches Shipwright.

**Vitruvius:** The name is `ri-shipwright` (technology 373, University, from the Imperial Age on).

```per
(defrule
    (can-research ri-shipwright)
=>
    (research ri-shipwright)
)
```

---

### 1216

> **They ask:** How do I write "Hard and above" in an AI rule?

**Vitruvius:** The numbers run backwards: easiest is 4, easy 3, moderate 2, hard 1, hardest 0 and extreme -1. So hard and above is `(difficulty <= hard)`. The screen calls easy "Standard".

```per
(defrule
    (difficulty <= hard)
=>
    (set-strategic-number sn-percent-attack-soldiers 100)
    (disable-self)
)
```

---

### 1217

> **They ask:** Write the AI rule that researches Horse Collar.

**Vitruvius:** The name is `ri-horse-collar` (technology 14, Mill, from the Feudal Age on).

```per
(defrule
    (can-research ri-horse-collar)
=>
    (research ri-horse-collar)
)
```

---

### 1218

> **They ask:** set-signal does nothing in my multiplayer scenario. What do I use?

**Vitruvius:** `fe-set-signal`, together with the condition Multiplayer AI Signal. It takes the signal and the value, each with its prefix. It works in single player as well, with that same condition.

```per
(defrule
    (current-age >= castle-age)
=>
    (fe-set-signal c: 4 c: 1)
    (disable-self)
)
```

---

### 1219

> **They ask:** My fishing ships sail into the enemy's bay. How do I keep them near the docks?

**Vitruvius:** `sn-maximum-fish-boat-drop-distance` is how far from a dock the fish may lie. Beware of 0, which sends all fishing ships exploring.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-maximum-fish-boat-drop-distance 30)
    (disable-self)
)
```

---

### 1220

> **They ask:** Should I use sn-tribute-amount in a DE script?

**Vitruvius:** `sn-tribute-amount` stands in the old lists of strategic numbers, but it has no effect in DE. Gifts are rules:

```per
(defrule
    (building-type-count market >= 1)
    (gold-amount > 2000)
    (taunt-detected any-ally 5)
=>
    (acknowledge-taunt this-any-ally 5)
    (tribute-to-player this-any-ally gold 200)
)
```

---

### 1221

> **They ask:** Which word holds the whole line of the Rattan Archer in an AI script?

**Vitruvius:** Use the line, `rattan-archer-line`. In it: Rattan Archer (`rattan-archer`, 1129), Elite Rattan Archer (`elite-rattan-archer`, 1131). They come from: Castle.

```per
(defrule
    (can-train rattan-archer-line)
    (unit-type-count-total rattan-archer-line < 15)
=>
    (train rattan-archer-line)
)
```

---

### 1222

> **They ask:** How do I use an .xs file in my AI?

**Vitruvius:** `(include "roads.xs")`, outside of rules, with the ending. All `load` lines must come before it, for a later `load` makes the include fail. The file belongs in the game's or the mod's xs folder.

```per
(include "roads.xs")

(defrule
    (true)
=>
    (xs-script-call "laySignposts")
    (disable-self)
)
```

---

### 1223

> **They ask:** Can the cheating amount depend on the age?

**Vitruvius:** Yes: `up-cc-add-resource` takes the amount from a goal, `g: gl-gift`.

```per
(defconst gl-gift 101)
(defconst t-gift 1)

(defrule
    (true)
=>
    (set-goal gl-gift 100)
    (enable-timer t-gift 60)
    (disable-self)
)

(defrule
    (current-age >= castle-age)
=>
    (set-goal gl-gift 300)
    (disable-self)
)

(defrule
    (timer-triggered t-gift)
=>
    (up-cc-add-resource c: amount-food g: gl-gift)
    (enable-timer t-gift 60)
)
```

---

### 1224

> **They ask:** How do I ask what the chosen unit is attacking?

**Vitruvius:** `(up-object-target-data object-data-class == villager-class)` asks about the target of the target object.

```per
(defconst object-data-class 2)
(defrule
    (up-enemy-units-in-town > 0)
    (strategic-number sn-target-player-number >= 1)
=>
    (up-full-reset-search)
    (up-modify-sn sn-focus-player-number s:= sn-target-player-number)
    (up-find-remote c: scout-cavalry-line c: 1)
    (up-set-target-object search-remote c: 0)
)

(defrule
    (up-enemy-units-in-town > 0)
    (up-object-target-data object-data-class == villager-class)
=>
    (chat-to-allies "He hunts my villagers.")
    (disable-self)
)
```

---

### 1225

> **They ask:** I want 40 percent of my people to be soldiers. How do I write that?

**Vitruvius:** There is no fact for shares. Store the population, take the percentage, and compare.

```per
(defconst gl-wanted 101)

(defrule
    (true)
=>
    (up-get-fact population 0 gl-wanted)
    (up-modify-goal gl-wanted c:%* 40)
)

(defrule
    (military-population g:< gl-wanted)
    (can-train spearman-line)
=>
    (train spearman-line)
)
```

---

### 1226

> **They ask:** How many things does `building-type-count-total` take, and in which order?

**Vitruvius:** Three: `BuildingId`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(building-type-count-total mill < 1)
```

---

### 1227

> **They ask:** My AI should build more castles when it plays the Franks. How do I ask?

**Vitruvius:** `(civ-selected frankish)`. The older civilizations use the adjective and not the plural. Where whole blocks depend on it, `#load-if-defined FRANKISH-CIV` is lighter.

```per
(defrule
    (civ-selected frankish)
    (can-build castle)
    (building-type-count-total castle < 3)
=>
    (build castle)
)
```

---

### 1228

> **They ask:** What is skybox-set-name-mode?

**Vitruvius:** A command from HD that lets the game give the AI a name of its civilization. It takes one number: 0 keeps the file's name, 1 takes a civilization name with the file's name in brackets. In DE it may be faulty, so `up-change-name` is the better tool.

```per
(defrule
    (true)
=>
    (skybox-set-name-mode 1)
    (disable-self)
)
```

---

### 1229

> **They ask:** Can a rule have no condition at all?

**Vitruvius:** Every rule needs at least one condition. `(true)` holds its place. Such a rule runs in each pass, about three times a second, unless `(disable-self)` ends it after the first.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-maximum-town-size 24)
    (disable-self)
)
```

---

### 1230

> **They ask:** I keep mixing up the parameters of `up-bound-point`. Which come in which place?

**Vitruvius:** Two: `Point` and `Point`. It is an action and stands after `=>`. It writes into `Point`, so that must be the number or name of a goal. For example:

```per
(up-bound-point gl-spot-x gl-spot-x)
```

---

### 1231

> **They ask:** How do I give a scenario AI endless gold?

**Vitruvius:** `(cc-add-resource gold 500)` on a timer. It is a cheat that works even with cheats off, so keep it for scenarios. A negative number takes away.

```per
(defconst t-pay 1)

(defrule
    (true)
=>
    (enable-timer t-pay 120)
    (disable-self)
)

(defrule
    (timer-triggered t-pay)
=>
    (cc-add-resource gold 500)
    (enable-timer t-pay 120)
)
```

---

### 1232

> **They ask:** I compare my goal and get an error.
>
> ```per
> (defconst gl-wave 101)
> (defrule
>     (up-compare-goal gl-wave = 3)
> =>
>     (attack-now)
>     (set-goal gl-wave 0)
> )
> ```

**Vitruvius:** A single `=` compares nothing. Write `==`.

```per
(defconst gl-wave 101)

(defrule
    (up-compare-goal gl-wave == 3)
=>
    (attack-now)
    (set-goal gl-wave 0)
)
```

---

### 1233

> **They ask:** How do I make my AI tear down one of its own houses?

**Vitruvius:** `(delete-building house)` destroys exactly one. Let the rule stop, or all of them will go.

```per
(defrule
    (population-headroom < 1)
    (building-type-count house > 30)
=>
    (delete-building house)
    (disable-self)
)
```

---

### 1234

> **They ask:** What do the three goals hold after the first pass?
>
> ```per
> (defconst gl-round 101)
> (defconst gl-cut 102)
> (defconst gl-rest 103)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-round 17)
>     (set-goal gl-cut 17)
>     (set-goal gl-rest 17)
>     (up-modify-goal gl-round c:/ 6)
>     (up-modify-goal gl-cut c:z/ 6)
>     (up-modify-goal gl-rest c:mod 6)
>     (disable-self)
> )
> ```

**Vitruvius:** `gl-round` 3, `gl-cut` 2, `gl-rest` 5. 17 by 6 is 2.83333; `/` rounds it to the nearest, `z/` cuts it off, and `mod` gives what is left.

---

### 1235

> **They ask:** What is the wish after this pass?
>
> ```per
> (defconst gl-wish 101)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-wish 91)
>     (up-modify-goal gl-wish c:max 20)
>     (up-modify-goal gl-wish c:min 90)
> )
> ```

**Vitruvius:** 90. `c:max 20` lets it be no less than 20, and `c:min 90` no more than 90; 91 is pushed back to the border.

---

### 1236

> **They ask:** Write the AI rule that researches Sappers.

**Vitruvius:** The name is `ri-sappers` (technology 321, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-sappers)
=>
    (research ri-sappers)
)
```

---

### 1237

> **They ask:** My rule (train eagle-warrior) gives me Eagle Scouts. Is that a fault of mine?

**Vitruvius:** No. The AI words are older than the names on the screen: `eagle-warrior` (751) is the unit that DE calls Eagle Scout, and the Eagle Warrior of DE is `heavy-eagle-warrior` (753). `eagle-warrior-line` holds all three.

```per
(defrule
    (can-train eagle-warrior-line)
    (unit-type-count-total eagle-warrior-line < 15)
=>
    (train eagle-warrior-line)
)
```

---

### 1238

> **They ask:** How does my AI send taunt 30 to its allies?

**Vitruvius:** `(taunt 30)`. Only allies get it, and another AI can hear it with `taunt-detected`. Let it happen once or on a timer.

```per
(defrule
    (current-age >= castle-age)
=>
    (taunt 30)
    (disable-self)
)
```

---

### 1239

> **They ask:** How do I add two positions, or find the way from one to the other?

**Vitruvius:** `(up-add-point gl-a-x gl-b-x c: 1)` adds point B to point A and keeps the sum in A. With `c: -1` it takes B away, which gives the distance in x and y.

```per
(defconst gl-a-x 101)
(defconst gl-a-y 102)
(defconst gl-b-x 103)
(defconst gl-b-y 104)

(defrule
    (true)
=>
    (up-get-point position-center gl-a-x)
    (up-get-point position-self gl-b-x)
    (up-add-point gl-a-x gl-b-x c: -1)
    (disable-self)
)
```

---

### 1240

> **They ask:** How do I let Serjeants build the Donjon, not villagers?

**Vitruvius:** `sn-allow-serjeant-building` 1. If no Serjeant is free, a villager does it.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-allow-serjeant-building 1)
    (disable-self)
)
```

---

### 1241

> **They ask:** Should I use #load-if-defined or a condition for my civilization?

**Vitruvius:** `#load-if-defined` for whole blocks: what does not apply costs nothing for the rest of the game. A condition when it is one rule, or when it can change, like the age.

```per
#load-if-defined BRITON-CIV

(defrule
    (can-train longbowman-line)
    (unit-type-count-total longbowman-line < 20)
=>
    (train longbowman-line)
)

#end-if
```

---

### 1242

> **They ask:** What is the AI word for ! or "not"?

**Vitruvius:** `(not (fact))`, with exactly one fact inside. There is no exclamation mark for this.

```per
(defrule
    (can-build mill)
    (building-type-count-total mill < 1)
    (not (town-under-attack))
=>
    (build mill)
)
```

---

### 1243

> **They ask:** How does my AI train the Boyar and count its upgrades too?

**Vitruvius:** Use the line, `boyar-line`. In it: Boyar (`boyar`, 876), Elite Boyar (`elite-boyar`, 878). They come from: Castle.

```per
(defrule
    (can-train boyar-line)
    (unit-type-count-total boyar-line < 15)
=>
    (train boyar-line)
)
```

---

### 1244

> **They ask:** What is the exact form of `cc-players-building-type-count`?

**Vitruvius:** Four: `PlayerNumber`, `BuildingId`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(cc-players-building-type-count 1 wonder > 0)
```

---

### 1245

> **They ask:** I keep mixing up the parameters of `up-get-point-elevation`. Which come in which place?

**Vitruvius:** Two: `Point` and `OutputGoalId`. It is an action and stands after `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. For example:

```per
(up-get-point-elevation gl-spot-x gl-height)
```

---

### 1246

> **They ask:** What is the exact form of `up-find-player`?

**Vitruvius:** Three: `PlayerStance`, `FindPlayerMethod` and `OutputGoalId`. It is an action and stands after `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. For example:

```per
(up-find-player enemy find-closest gl-enemy)
```

---

### 1247

> **They ask:** How do I make the nearest enemy my target?

**Vitruvius:** `(up-find-player enemy find-closest gl-enemy)` writes his number into a goal, and then `sn-target-player-number` takes it with `g:=`. In DE trust only `find-closest`: `find-ordered` gives -1, and `find-random` is no better than its name.

```per
(defconst gl-enemy 101)

(defrule
    (true)
=>
    (up-find-player enemy find-closest gl-enemy)
    (disable-self)
)

(defrule
    (up-compare-goal gl-enemy >= 1)
=>
    (up-modify-sn sn-target-player-number g:= gl-enemy)
    (disable-self)
)
```

---

### 1248

> **They ask:** I keep mixing up the parameters of `soldier-count`. Which come in which place?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(soldier-count >= 30)
```

---

### 1249

> **They ask:** Which word holds the whole line of the Liao Dao in an AI script?

**Vitruvius:** Use the line, `liao-dao-line`. In it: Liao Dao (`liao-dao`, 1920), Elite Liao Dao (`elite-liao-dao`, 1922). They come from: Castle.

```per
(defrule
    (can-train liao-dao-line)
    (unit-type-count-total liao-dao-line < 15)
=>
    (train liao-dao-line)
)
```

---

### 1250

> **They ask:** How does my AI train the Bombard Cannon and count its upgrades too?

**Vitruvius:** Use the line, `bombard-cannon-line`. In it: Bombard Cannon (`bombard-cannon`, 36), Houfnice (`houfnice`, 1709). They come from: Siege Workshop.

```per
(defrule
    (can-train bombard-cannon-line)
    (unit-type-count-total bombard-cannon-line < 15)
=>
    (train bombard-cannon-line)
)
```

---

### 1251

> **They ask:** Which word holds the whole line of the Mangudai in an AI script?

**Vitruvius:** Use the line, `mangudai-line`. In it: Mangudai (`mangudai`, 11), Elite Mangudai (`elite-mangudai`, 561). They come from: Castle.

```per
(defrule
    (can-train mangudai-line)
    (unit-type-count-total mangudai-line < 15)
=>
    (train mangudai-line)
)
```

---

### 1252

> **They ask:** My (log-trace 5) shows nothing anywhere.

**Vitruvius:** It is a command without effect. `chat-trace` shows a number in the chat, and `log` writes to a file if DE was started with logging on.

```per
(defrule
    (current-age >= castle-age)
=>
    (chat-trace 5)
    (disable-self)
)
```

---

### 1253

> **They ask:** Three alternatives, and the game refuses them.
>
> ```per
> (defrule
>     (can-train mangonel-line)
>     (or (wood-amount > 800) (town-under-attack) (military-population < 10))
> =>
>     (train mangonel-line)
> )
> ```

**Vitruvius:** `or` takes exactly two facts. Put the second and third into an `or` of their own.

```per
(defrule
    (can-train mangonel-line)
    (or (wood-amount > 800) (or (town-under-attack) (military-population < 10)))
=>
    (train mangonel-line)
)
```

---

### 1254

> **They ask:** The position is never right.
>
> ```per
> (defconst gl-spot-x 7)
> (defconst gl-spot-y 8)
> (defrule
>     (current-age >= castle-age)
> =>
>     (up-get-point position-target gl-spot-x)
>     (up-set-target-point gl-spot-x)
>     (disable-self)
> )
> ```

**Vitruvius:** A position needs two extended goals in a row, and those begin at 41.

```per
(defconst gl-spot-x 101)
(defconst gl-spot-y 102)

(defrule
    (current-age >= castle-age)
=>
    (up-get-point position-target gl-spot-x)
    (up-set-target-point gl-spot-x)
    (disable-self)
)
```

---

### 1255

> **They ask:** What is the target point?

**Vitruvius:** One remembered position that other commands share. `(up-set-target-point gl-spot-x)` sets it, safely inside the map. Distance filters measure from it, and position commands take it when you write 0.

```per
(defconst gl-spot-x 101)
(defconst gl-spot-y 102)

(defrule
    (military-population > 10)
=>
    (up-get-point position-center gl-spot-x)
    (up-set-target-point gl-spot-x)
    (up-full-reset-search)
    (up-filter-include cmdid-military -1 -1 -1)
    (up-filter-distance c: -1 c: 20)
    (up-find-local c: all-units-class c: 40)
    (disable-self)
)
```

---

### 1256

> **They ask:** Three alternatives in one (or) give me an error. Why?

**Vitruvius:** `or` takes exactly two facts. For three, put one `or` inside the other.

```per
(defrule
    (can-build house)
    (or (current-age == dark-age) (or (housing-headroom < 5) (wood-amount > 1000)))
=>
    (build house)
)
```

---

### 1257

> **They ask:** What is the exact form of `up-chat-data-to-all`?

**Vitruvius:** Three: `String`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-chat-data-to-all "My army counts %d" g: gl-army)
```

---

### 1258

> **They ask:** Is there an idle-farm-count for pastures?

**Vitruvius:** Yes, in DE: `(fe-idle-pasture-count < 1)` counts pastures without a herder.

```per
(defrule
    (fe-idle-pasture-count > 2)
=>
    (set-strategic-number sn-food-gatherer-percentage 60)
    (set-strategic-number sn-wood-gatherer-percentage 25)
    (set-strategic-number sn-gold-gatherer-percentage 15)
    (set-strategic-number sn-stone-gatherer-percentage 0)
)
```

---

### 1259

> **They ask:** What is the exact form of `up-build`?

**Vitruvius:** Four: `PlacementType`, `EscrowGoalId`, `typeOp` and `BuildingId`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-build place-control 0 c: castle)
```

---

### 1260

> **They ask:** How do I train a unit whose type is stored in a goal?

**Vitruvius:** `(up-train 0 g: gl-unit)`. The 0 means no escrow, and `g:` says that the type stands in the goal.

```per
(defconst gl-unit 101)

(defrule
    (true)
=>
    (set-goal gl-unit spearman)
    (disable-self)
)

(defrule
    (players-unit-type-count any-enemy archer-line > 10)
=>
    (set-goal gl-unit skirmisher)
    (disable-self)
)

(defrule
    (up-can-train 0 g: gl-unit)
    (military-population < 30)
=>
    (up-train 0 g: gl-unit)
)
```

---

### 1261

> **They ask:** I keep mixing up the parameters of `fe-cc-effect-percent`. Which come in which place?

**Vitruvius:** Four: `EffectId`, `ItemId`, `AttrId` and `Percent`. It is an action and stands after `=>`. For example:

```per
(fe-cc-effect-percent effect-mul-attribute spearman 0 150)
```

---

### 1262

> **They ask:** How does my AI train the Plumed Archer and count its upgrades too?

**Vitruvius:** Use the line, `plumed-archer-line`. In it: Plumed Archer (`plumed-archer`, 763), Elite Plumed Archer (`elite-plumed-archer`, 765). They come from: Castle.

```per
(defrule
    (can-train plumed-archer-line)
    (unit-type-count-total plumed-archer-line < 15)
=>
    (train plumed-archer-line)
)
```

---

### 1263

> **They ask:** What is Elite Shotel Warrior called in a .per file?

**Vitruvius:** The name is `ri-elite-shotel` (technology 569, Castle, from the Imperial Age on). Not `ri-elite-shotel-warrior`: the game keeps its own old word here.

```per
(defrule
    (can-research ri-elite-shotel)
=>
    (research ri-elite-shotel)
)
```

---

### 1264

> **They ask:** Which word holds the whole line of the Ratha (Melee) in an AI script?

**Vitruvius:** Use the line, `ratha-melee-line`. In it: Ratha (Melee) (`ratha-melee`, 1738), Elite Ratha (Melee) (`elite-ratha-melee`, 1740). They come from: Castle. Mind the name of the first: it is `ratha-melee`, not `ratha`.

```per
(defrule
    (can-train ratha-melee-line)
    (unit-type-count-total ratha-melee-line < 15)
=>
    (train ratha-melee-line)
)
```

---

### 1265

> **They ask:** The AI should greet the enemy it has found.
>
> ```per
> (defrule
>     (current-age >= feudal-age)
> =>
>     (chat-to-player this-any-enemy "Salve.")
>     (disable-self)
> )
> ```

**Vitruvius:** `this-any-enemy` has a meaning only if a condition of the same rule uses `any-enemy`.

```per
(defrule
    (players-current-age any-enemy >= feudal-age)
=>
    (chat-to-player this-any-enemy "Salve.")
    (disable-self)
)
```

---

### 1266

> **They ask:** My AI sends two of its three starting villagers to explore. How do I stop that?

**Vitruvius:** Set `sn-cap-civilian-explorers` to 0. The engine takes the smallest of three limits: a share of the villagers, rounded up, the cap, and `sn-total-number-explorers`. Leave the share at 100, so that the cap alone decides.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-percent-civilian-explorers 100)
    (set-strategic-number sn-cap-civilian-explorers 0)
    (disable-self)
)
```

---

### 1267

> **They ask:** Can the length of a jump come from a goal?

**Vitruvius:** Yes: `(up-jump-dynamic g: gl-skip)` passes over as many rules as the goal says.

```per
(defconst gl-skip 101)

(defrule
    (true)
=>
    (set-goal gl-skip 0)
)

(defrule
    (current-age < castle-age)
=>
    (set-goal gl-skip 1)
)

(defrule
    (true)
=>
    (up-jump-dynamic g: gl-skip)
)

(defrule
    (can-build castle)
    (building-type-count-total castle < 1)
=>
    (build castle)
)
```

---

### 1268

> **They ask:** Write the AI rule that researches Tusk Swords.

**Vitruvius:** The name is `ri-tusk-swords` (technology 622, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-tusk-swords)
=>
    (research ri-tusk-swords)
)
```

---

### 1269

> **They ask:** My trebuchets should shoot at castles first, then at town centers. Write it.

**Vitruvius:** Every five seconds the trebuchets are found, then a castle is looked for; only if none was seen, a town center. Both searches fill the same four goals.

```per
(defconst t-siege 1)
(defconst gl-local 101)
(defconst gl-local-last 102)
(defconst gl-remote 103)
(defconst gl-remote-last 104)
(defconst gl-siege 105)

(defrule
    (true)
=>
    (enable-timer t-siege 5)
    (disable-self)
)

(defrule
    (true)
=>
    (set-goal gl-siege 0)
)

(defrule
    (timer-triggered t-siege)
    (unit-type-count trebuchet >= 1)
    (strategic-number sn-target-player-number >= 1)
=>
    (set-goal gl-siege 1)
    (enable-timer t-siege 5)
)

(defrule
    (goal gl-siege 1)
=>
    (up-full-reset-search)
    (up-modify-sn sn-focus-player-number s:= sn-target-player-number)
    (up-find-local c: trebuchet c: 10)
    (up-find-remote c: castle c: 1)
    (up-get-search-state gl-local)
)

(defrule
    (goal gl-siege 1)
    (up-compare-goal gl-remote < 1)
=>
    (up-find-remote c: town-center c: 1)
    (up-get-search-state gl-local)
)

(defrule
    (goal gl-siege 1)
    (up-compare-goal gl-remote >= 1)
=>
    (up-target-objects 0 action-default -1 -1)
)
```

---

### 1270

> **They ask:** I want this to count up, but what does `gl-sum` hold after 3 passes?
>
> ```per
> (defconst gl-sum 101)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-sum 0)
> )
>
> (defrule
>     (true)
> =>
>     (up-modify-goal gl-sum c:+ 6)
> )
> ```

**Vitruvius:** 6, and it will never be more: the first rule has no `(disable-self)`, so it sets 0 anew in every pass. End it with `(disable-self)`, and after 3 passes you have 18.

---

### 1271

> **They ask:** My AI cancels buildings that are almost finished.

**Vitruvius:** `sn-percent-building-cancellation` is the degree of completion up to which it may cancel, 100 at first. With 10 only hardly begun ones are given up.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-percent-building-cancellation 10)
    (disable-self)
)
```

---

### 1272

> **They ask:** What is the exact form of `up-guard-unit`?

**Vitruvius:** Three: `ObjectId`, `typeOp` and `UnitId`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-guard-unit king c: knight)
```

---

### 1273

> **They ask:** How do I print a goal for testing only?

**Vitruvius:** `(up-chat-data-to-self "state %d" g: gl-state)`. Let it happen only when something changes, or the chat floods.

```per
(defconst gl-state 101)

(defrule
    (true)
=>
    (set-goal gl-state 1)
    (up-chat-data-to-self "state %d" g: gl-state)
    (disable-self)
)
```

---

### 1274

> **They ask:** My conditions and actions are mixed up, I think.
>
> ```per
> (defrule
>     (train camel-line)
>     (unit-type-count-total camel-line < 12)
> =>
>     (can-train camel-line)
> )
> ```

**Vitruvius:** `train` is an action and belongs after `=>`; `can-train` is the condition before it.

```per
(defrule
    (can-train camel-line)
    (unit-type-count-total camel-line < 12)
=>
    (train camel-line)
)
```

---

### 1275

> **They ask:** How does an AI script research Forging?

**Vitruvius:** The name is `ri-forging` (technology 67, Blacksmith, from the Feudal Age on).

```per
(defrule
    (can-research ri-forging)
=>
    (research ri-forging)
)
```

---

### 1276

> **They ask:** Which fact tells me that an enemy has a castle?

**Vitruvius:** `(players-building-type-count any-enemy castle > 0)`. Only seen castles count. Classes such as `tower-class` do not work here for enemies.

```per
(defrule
    (players-building-type-count any-enemy castle > 0)
    (can-build siege-workshop)
    (building-type-count-total siege-workshop < 1)
=>
    (build siege-workshop)
)
```

---

### 1277

> **They ask:** How does an AI script research Ballistics?

**Vitruvius:** The name is `ri-ballistics` (technology 93, University, from the Castle Age on).

```per
(defrule
    (can-research ri-ballistics)
=>
    (research ri-ballistics)
)
```

---

### 1278

> **They ask:** I keep mixing up the parameters of `up-build-line`. Which come in which place?

**Vitruvius:** Four: `Point`, `Point`, `typeOp` and `BuildingId`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-build-line gl-from-x gl-to-x c: palisade-wall)
```

---

### 1279

> **They ask:** How many things does `up-point-terrain` take, and in which order?

**Vitruvius:** Three: `Point`, `compareOp` and `Terrain`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-point-terrain gl-mid-x == 1)
```

---

### 1280

> **They ask:** How many things does `up-send-scout` take, and in which order?

**Vitruvius:** Two: `GroupType` and `ScoutMethod`. It is an action and stands after `=>`. For example:

```per
(up-send-scout group-type-land-explore scout-center)
```

---

### 1281

> **They ask:** How can my AI fire a trigger in the scenario?

**Vitruvius:** `(set-signal 4)` raises signal 4, and the scenario waits for it with the condition AI Signal, value 4. Signals go from 0 to 255 and stay raised. This works in single player; for multiplayer there is `fe-set-signal`.

```per
(defrule
    (current-age >= castle-age)
=>
    (set-signal 4)
    (disable-self)
)
```

---

### 1282

> **They ask:** Somebody told me to set sn-max-farms. Is that good advice?

**Vitruvius:** `sn-max-farms` stands in the old lists of strategic numbers, but it has no effect in DE. The limit stands in the rule:

```per
(defrule
    (can-build farm)
    (idle-farm-count < 1)
    (building-type-count-total farm < 24)
=>
    (build farm)
)
```

---

### 1283

> **They ask:** How does an AI script research Elite Kamayuk?

**Vitruvius:** The name is `ri-elite-kamayuk` (technology 509, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-kamayuk)
=>
    (research ri-elite-kamayuk)
)
```

---

### 1284

> **They ask:** How do I test whether the middle of the map is water?

**Vitruvius:** `(up-point-terrain gl-mid-x == water-medium)` compares the terrain with its number or its AI name. There are several kinds of water, so test for those you mean.

```per
(defconst gl-mid-x 101)
(defconst gl-mid-y 102)

(defrule
    (true)
=>
    (up-get-point position-center gl-mid-x)
    (disable-self)
)

(defrule
    (game-time > 2)
    (up-point-terrain gl-mid-x == 1)
=>
    (chat-to-allies "There is water in the middle.")
    (disable-self)
)
```

---

### 1285

> **They ask:** Write a complete defensive AI that walls, builds castles and towers, and wins by a wonder.

**Vitruvius:** A patient one. It grows behind palisades and then stone, keeps mixed guards, and raises its wonder when two castles stand. Save it as `Murus.per` with an empty `Murus.ai`. Checked against the language, not yet played.

> *[File of 7,088 characters, whole in the lesson itself.]*

---

### 1286

> **They ask:** What is the exact form of `defconst`?

**Vitruvius:** Two: `Defconst` and `Value`. It stands outside of rules. For example:

```per
(defconst most-farms 12)
```

---

### 1287

> **They ask:** My towers stand right beside the town center. How do I push them outward?

**Vitruvius:** `sn-minimum-town-size` counts for towers alone: it is the least distance at which `build` puts them from the first town center, 12 at the start. Houses and barracks are placed anywhere inside `sn-maximum-town-size`, except for the four tiles round a town center, which are kept for farms.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-minimum-town-size 16)
    (set-strategic-number sn-maximum-town-size 24)
    (disable-self)
)
```

---

### 1288

> **They ask:** I need more gold for knights. Which lever?

**Vitruvius:** `sn-gold-gatherer-percentage`. Lower another percentage by as much.

```per
(defrule
    (current-age >= castle-age)
=>
    (set-strategic-number sn-food-gatherer-percentage 45)
    (set-strategic-number sn-wood-gatherer-percentage 20)
    (set-strategic-number sn-gold-gatherer-percentage 35)
    (set-strategic-number sn-stone-gatherer-percentage 0)
    (disable-self)
)
```

---

### 1289

> **They ask:** Which word holds the whole line of the Turtle Ship in an AI script?

**Vitruvius:** Use the line, `turtle-ship-line`. In it: Turtle Ship (`turtle-ship`, 831), Elite Turtle Ship (`elite-turtle-ship`, 832). They come from: Dock.

```per
(defrule
    (can-train turtle-ship-line)
    (unit-type-count-total turtle-ship-line < 15)
=>
    (train turtle-ship-line)
)
```

---

### 1290

> **They ask:** What is the percent version of up-resource-amount for?

**Vitruvius:** Some inner numbers are fractions. `up-resource-percent` multiplies by 100 before it compares, so that 0.3 becomes 30.

```per
(defrule
    (up-resource-percent amount-kills >= 1000)
=>
    (chat-to-allies "Ten are down.")
    (disable-self)
)
```

---

### 1291

> **They ask:** How does my AI train the Iron Pagoda and count its upgrades too?

**Vitruvius:** Use the line, `iron-pagoda-line`. In it: Iron Pagoda (`iron-pagoda`, 1908), Elite Iron Pagoda (`elite-iron-pagoda`, 1910). They come from: Castle.

```per
(defrule
    (can-train iron-pagoda-line)
    (unit-type-count-total iron-pagoda-line < 15)
=>
    (train iron-pagoda-line)
)
```

---

### 1292

> **They ask:** What is in `gl-sum` at the end of one pass?
>
> ```per
> (defconst gl-turn 101)
> (defconst gl-sum 102)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-turn 0)
>     (set-goal gl-sum 0)
> )
>
> (defrule
>     (up-compare-goal gl-turn < 5)
> =>
>     (up-modify-goal gl-turn c:+ 1)
>     (up-modify-goal gl-sum g:+ gl-turn)
>     (up-jump-rule -1)
> )
> ```

**Vitruvius:** 15. `(up-jump-rule -1)` comes back to the same rule, which works 5 times while `gl-turn` climbs to 5: 1 + 2 + 3 + 4 + 5.

---

### 1293

> **They ask:** What is the exact form of `up-allied-resource-percent`?

**Vitruvius:** Four: `PlayerNumber`, `ResourceType`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-allied-resource-percent any-computer-ally amount-gold < 10000)
```

---

### 1294

> **They ask:** How does an AI script research Theocracy?

**Vitruvius:** The name is `ri-theocracy` (technology 438, Monastery, from the Imperial Age on).

```per
(defrule
    (can-research ri-theocracy)
=>
    (research ri-theocracy)
)
```

---

### 1295

> **They ask:** What is the exact form of `up-get-timer`?

**Vitruvius:** Three: `typeOp`, `TimerId` and `OutputGoalId`. It is an action and stands after `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-get-timer c: t-wave gl-ring)
```

---

### 1296

> **They ask:** My AI refuses to build a lumber camp close to the mill. Which number keeps them apart?

**Vitruvius:** `sn-dropsite-separation-distance`, 10 tiles at first. 3 or 4 lets camps stand where the resources are.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-dropsite-separation-distance 3)
    (disable-self)
)
```

---

### 1297

> **They ask:** Food is 500 and wood is 50. Does this rule speak?
>
> ```per
> (defrule
>     (and (food-amount > 200) (wood-amount > 200))
> =>
>     (chat-to-allies "Yes.")
> )
> ```

**Vitruvius:** No. The first fact is true, the second false, and `and` is true only if both are.

---

### 1298

> **They ask:** Write the AI rule that researches Medium Warships.

**Vitruvius:** The name is `ri-war-galley` (technology 34, Dock, from the Castle Age on). Not `ri-medium-warships`: the game keeps its own old word here.

```per
(defrule
    (can-research ri-war-galley)
=>
    (research ri-war-galley)
)
```

---

### 1299

> **They ask:** I keep mixing up the parameters of `up-target-objects`. Which come in which place?

**Vitruvius:** Four: `Option`, `DUCAction`, `Formation` and `AttackStance`. It is an action and stands after `=>`. For example:

```per
(up-target-objects 0 action-default -1 -1)
```

---

### 1300

> **They ask:** I keep mixing up the parameters of `event-detected`. Which come in which place?

**Vitruvius:** Two: `EventType` and `EventId`. It is a condition and stands before `=>`. For example:

```per
(event-detected trigger 3)
```

---

### 1301

> **They ask:** How does my AI know that its wall is closed?

**Vitruvius:** `(wall-completed-percentage 1 == 100)`. Trees and cliffs in the line count as wall. Ask only some passes after the ring was enabled. In DE the number has been seen to stop at 50, so do not let everything hang on 100.

```per
(defrule
    (true)
=>
    (enable-wall-placement 1)
    (disable-self)
)

(defrule
    (game-time > 60)
    (wall-completed-percentage 1 < 100)
    (can-build-wall 1 palisade-wall)
=>
    (build-wall 1 palisade-wall)
)
```

---

### 1302

> **They ask:** Which strategic numbers should every new AI set at the start?

**Vitruvius:** Those whose first values hinder more than they help: builders, exploration, drop distances, the scaling by difficulty. This rule is a sound beginning. The scaling comes first, for it changes numbers set after it.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-do-not-scale-for-difficulty-level 1)
    (set-strategic-number sn-cap-civilian-builders 200)
    (set-strategic-number sn-cap-civilian-explorers 0)
    (set-strategic-number sn-initial-exploration-required 0)
    (set-strategic-number sn-consecutive-idle-unit-limit 1)
    (set-strategic-number sn-enable-boar-hunting 1)
    (set-strategic-number sn-enable-offensive-priority 1)
    (set-strategic-number sn-enable-patrol-attack 1)
    (set-strategic-number sn-task-ungrouped-soldiers 0)
    (set-strategic-number sn-zero-priority-distance 255)
    (set-strategic-number sn-scale-minimum-attack-group-size 0)
    (set-strategic-number sn-dropsite-separation-distance 3)
    (disable-self)
)

(defrule
    (true)
=>
    (set-strategic-number sn-maximum-wood-drop-distance 20)
    (set-strategic-number sn-maximum-food-drop-distance 20)
    (set-strategic-number sn-maximum-gold-drop-distance 20)
    (set-strategic-number sn-maximum-stone-drop-distance 20)
    (set-strategic-number sn-maximum-hunt-drop-distance 30)
    (set-strategic-number sn-maximum-fish-boat-drop-distance 30)
    (disable-self)
)
```

---

### 1303

> **They ask:** How does my AI talk to everyone?

**Vitruvius:** `(chat-to-all "...")`. A number at the very beginning of the message is taken as a taunt and cut off. Begin with a word.

```per
(defrule
    (current-age >= imperial-age)
=>
    (chat-to-all "The empire stands.")
    (disable-self)
)
```

---

### 1304

> **They ask:** How many things does `up-resource-percent` take, and in which order?

**Vitruvius:** Three: `ResourceType`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-resource-percent amount-kills >= 1000)
```

---

### 1305

> **They ask:** Can wild horses and camels be used as scouts by my AI?

**Vitruvius:** `sn-wild-animal-exploration` 1 lets them explore in DE.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-wild-animal-exploration 1)
    (disable-self)
)
```

---

### 1306

> **They ask:** What is the exact form of `up-filter-distance`?

**Vitruvius:** Four: `typeOp`, `MinDistance`, `typeOp` and `MaxDistance`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-filter-distance c: -1 c: 10)
```

---

### 1307

> **They ask:** How do I make my AI place the mill at the deer and not at the berries?

**Vitruvius:** `sn-preferred-mill-placement`: 0 berries, 1 deer, 2 fish on the shore.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-preferred-mill-placement 0)
    (disable-self)
)

(defrule
    (building-type-count-total mill >= 1)
=>
    (set-strategic-number sn-preferred-mill-placement 1)
    (disable-self)
)
```

---

### 1308

> **They ask:** My attack groups grow larger as the game goes on, though I set the size once. Why?

**Vitruvius:** Every `sn-scaling-frequency` minutes, 10 at first, the engine adds `sn-scale-minimum-attack-group-size` to the least size. Set that to 0.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-minimum-attack-group-size 6)
    (set-strategic-number sn-maximum-attack-group-size 12)
    (set-strategic-number sn-scale-minimum-attack-group-size 0)
    (set-strategic-number sn-scale-maximum-attack-group-size 0)
    (disable-self)
)
```

---

### 1309

> **They ask:** Food is 50 and wood is 50. Does this rule speak?
>
> ```per
> (defrule
>     (or (food-amount > 200) (wood-amount > 200))
> =>
>     (chat-to-allies "Yes.")
> )
> ```

**Vitruvius:** No. The first fact is false, the second false, and `or` is true if at least one is.

---

### 1310

> **They ask:** How many things does `up-get-fact-sum` take, and in which order?

**Vitruvius:** Four: `PlayerNumber`, `FactId`, `FactParameter` and `OutputGoalId`. It may stand on either side of `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. For example:

```per
(up-get-fact-sum any-enemy military-population 0 gl-all)
```

---

### 1311

> **They ask:** How do I research with escrowed resources, without releasing them first?

**Vitruvius:** Put `with-escrow` into a goal and hand that goal to `up-can-research` and `up-research`. The word itself is not allowed in their first place.

```per
(defconst gl-use-escrow 101)

(defrule
    (true)
=>
    (set-goal gl-use-escrow with-escrow)
    (disable-self)
)

(defrule
    (up-can-research gl-use-escrow c: castle-age)
=>
    (up-research gl-use-escrow c: castle-age)
)
```

---

### 1312

> **They ask:** What is the exact form of `up-get-fact-max`?

**Vitruvius:** Four: `PlayerNumber`, `FactId`, `FactParameter` and `OutputGoalId`. It may stand on either side of `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. For example:

```per
(up-get-fact-max any-enemy military-population 0 gl-most)
```

---

### 1313

> **They ask:** The game does not know a word here.
>
> ```per
> (defrule
>     (can_train archer_line)
>     (unit_type_count_total archer_line < 25)
> =>
>     (train archer_line)
> )
> ```

**Vitruvius:** The words of this language are written with hyphens, not with underscores.

```per
(defrule
    (can-train archer-line)
    (unit-type-count-total archer-line < 25)
=>
    (train archer-line)
)
```

---

### 1314

> **They ask:** How many things does `clear-tribute-memory` take, and in which order?

**Vitruvius:** Two: `PlayerNumber` and `Resource`. It is an action and stands after `=>`. For example:

```per
(clear-tribute-memory this-any-ally food)
```

---

### 1315

> **They ask:** How does an AI script research Atonement?

**Vitruvius:** The name is `ri-atonement` (technology 319, Monastery, from the Castle Age on).

```per
(defrule
    (can-research ri-atonement)
=>
    (research ri-atonement)
)
```

---

### 1316

> **They ask:** My trebuchets shoot at buildings only. Can they shoot at units?

**Vitruvius:** `sn-free-siege-targeting` 1 frees the trebuchets, 2 the cannon galleons, 3 both.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-free-siege-targeting 1)
    (disable-self)
)
```

---

### 1317

> **They ask:** Two of my AIs should attack at the same moment. How do I write that?

**Vitruvius:** Both load the same script and use the same goal. Each raises its own goal to 2 when its army is ready; when both stand at 2, both march. Timers keep it from repeating at once.

```per
(defconst gl-stage 101)
(defconst growing 1)
(defconst ready 2)
(defconst t-after 1)

(defrule
    (true)
=>
    (set-goal gl-stage growing)
    (set-strategic-number sn-percent-attack-soldiers 90)
    (disable-self)
)

(defrule
    (goal gl-stage growing)
    (military-population >= 25)
    (up-timer-status t-after != timer-running)
=>
    (set-goal gl-stage ready)
    (chat-to-allies "My men stand ready.")
)

(defrule
    (goal gl-stage ready)
    (up-allied-goal any-computer-ally gl-stage == ready)
    (up-timer-status t-after != timer-running)
=>
    (attack-now)
    (enable-timer t-after 240)
)

(defrule
    (goal gl-stage ready)
    (up-timer-status t-after == timer-running)
    (military-population < 15)
=>
    (set-goal gl-stage growing)
)
```

---

### 1318

> **They ask:** How do I let my AI remove one old villager late in the game?

**Vitruvius:** `(delete-unit villager)` deletes exactly one. In a rule that repeats it deletes one in each pass, so keep a strict condition.

```per
(defrule
    (current-age >= imperial-age)
    (unit-type-count villager > 130)
    (population-headroom < 1)
    (housing-headroom < 1)
=>
    (delete-unit villager)
)
```

---

### 1319

> **They ask:** What is Wheelbarrow called in a .per file?

**Vitruvius:** The name is `ri-wheel-barrow` (technology 213, Town Center, from the Feudal Age on). Not `ri-wheelbarrow`: the game keeps its own old word here.

```per
(defrule
    (can-research ri-wheel-barrow)
=>
    (research ri-wheel-barrow)
)
```

---

### 1320

> **They ask:** How do I check the value of a strategic number in a rule?

**Vitruvius:** `(strategic-number sn-maximum-town-size < 30)`.

```per
(defrule
    (strategic-number sn-maximum-town-size < 30)
    (current-age >= castle-age)
=>
    (set-strategic-number sn-maximum-town-size 30)
)
```

---

### 1321

> **They ask:** What is wall-invisible-percentage good for?

**Vitruvius:** It says how much of the planned ring lies unexplored. While it is above 0, nobody knows whether trees close the gap there, so let the scout look first.

```per
(defrule
    (true)
=>
    (enable-wall-placement 1)
    (disable-self)
)

(defrule
    (game-time > 60)
    (wall-invisible-percentage 1 == 0)
    (can-build-wall 1 palisade-wall)
=>
    (build-wall 1 palisade-wall)
)
```

---

### 1322

> **They ask:** Write a complete AI for DE that goes up with archers and wins with crossbowmen and siege. One file, ready to load.

**Vitruvius:** Here is the whole of it, in the order in which it is read: names, settings, economy, ages, army, war. Save it as `Sagittarius.per` and lay an empty `Sagittarius.ai` beside it. It has passed my checker, but no game yet: watch its first match, and tell me where it stumbles.

> *[File of 11,391 characters, whole in the lesson itself.]*

---

### 1323

> **They ask:** I want the AI to change its plan after three lost attacks. How do I count them?

**Vitruvius:** An attack is counted as lost when the men who marched are nearly all dead. At the third loss the plan changes from archers to knights.

```per
(defconst gl-plan 101)
(defconst gl-losses 102)
(defconst gl-out 103)
(defconst t-next 1)

(defrule
    (true)
=>
    (set-goal gl-plan 1)
    (set-goal gl-losses 0)
    (set-goal gl-out 0)
    (set-strategic-number sn-percent-attack-soldiers 90)
    (enable-timer t-next 600)
    (disable-self)
)

(defrule
    (timer-triggered t-next)
    (goal gl-out 0)
    (military-population >= 20)
=>
    (attack-now)
    (set-goal gl-out 1)
    (disable-timer t-next)
)

(defrule
    (goal gl-out 1)
    (attack-soldier-count >= 10)
=>
    (set-goal gl-out 2)
)

(defrule
    (goal gl-out 2)
    (attack-soldier-count < 3)
=>
    (set-goal gl-out 0)
    (up-modify-goal gl-losses c:+ 1)
    (enable-timer t-next 180)
)

(defrule
    (up-compare-goal gl-losses >= 3)
    (goal gl-plan 1)
=>
    (set-goal gl-plan 2)
    (chat-to-allies "My bowmen have failed me. Now the knights.")
)

(defrule
    (goal gl-plan 1)
    (can-train archer-line)
    (unit-type-count-total archer-line < 30)
=>
    (train archer-line)
)

(defrule
    (goal gl-plan 2)
    (can-train knight-line)
    (unit-type-count-total knight-line < 25)
=>
    (train knight-line)
)

(defrule
    (can-build archery-range)
    (goal gl-plan 1)
    (building-type-count-total archery-range < 3)
=>
    (build archery-range)
)

(defrule
    (can-build stable)
    (goal gl-plan 2)
    (building-type-count-total stable < 3)
=>
    (build stable)
)
```

---

[Next page](ai_guide_v1_10.md)
