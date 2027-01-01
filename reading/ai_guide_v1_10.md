# AI scripts: every command, the laws, mendings, and whole AIs, page 10 of 10

### 1324

> **They ask:** Write an AI part that looks every half minute what is scarce and moves the gatherers there.

**Vitruvius:** It starts from a basic plan kept in goals, changes it by what lies in store, and hands the result to the engine. What is added to one is taken from another, so the sum stays 100.

```per
(defconst t-balance 1)
(defconst gl-food-share 101)
(defconst gl-wood-share 102)
(defconst gl-gold-share 103)

(defrule
    (true)
=>
    (enable-timer t-balance 30)
    (disable-self)
)

; the basic plan, laid out anew each pass

(defrule
    (true)
=>
    (set-goal gl-food-share 50)
    (set-goal gl-wood-share 30)
    (set-goal gl-gold-share 20)
)

(defrule
    (current-age == dark-age)
=>
    (set-goal gl-food-share 65)
    (set-goal gl-wood-share 35)
    (set-goal gl-gold-share 0)
)

; much food and little wood: ten in the hundred change places

(defrule
    (food-amount > 800)
    (wood-amount < 200)
=>
    (up-modify-goal gl-food-share c:- 10)
    (up-modify-goal gl-wood-share c:+ 10)
)

(defrule
    (wood-amount > 800)
    (food-amount < 200)
=>
    (up-modify-goal gl-wood-share c:- 10)
    (up-modify-goal gl-food-share c:+ 10)
)

(defrule
    (current-age >= castle-age)
    (gold-amount < 150)
    (wood-amount > 500)
=>
    (up-modify-goal gl-wood-share c:- 10)
    (up-modify-goal gl-gold-share c:+ 10)
)

; now and then the plan becomes an order

(defrule
    (timer-triggered t-balance)
=>
    (up-modify-sn sn-food-gatherer-percentage g:= gl-food-share)
    (up-modify-sn sn-wood-gatherer-percentage g:= gl-wood-share)
    (up-modify-sn sn-gold-gatherer-percentage g:= gl-gold-share)
    (enable-timer t-balance 30)
)
```

---

### 1325

> **They ask:** I keep mixing up the parameters of `up-find-player-flare`. Which come in which place?

**Vitruvius:** Two: `PlayerNumber` and `Point`. It is an action and stands after `=>`. It writes into `Point`, so that must be the number or name of a goal. For example:

```per
(up-find-player-flare 1 gl-flare-x)
```

---

### 1326

> **They ask:** My AI walls itself in. How does it make a gate?

**Vitruvius:** `(build-gate 1)` replaces four pieces of the ring with a gate, so the wall must stand first. Limit it with `gate-count`. In DE `sn-gate-type-for-wall` 1 means palisade gates, and 0 stone gates.

```per
(defrule
    (true)
=>
    (enable-wall-placement 1)
    (set-strategic-number sn-gate-type-for-wall 1)
    (disable-self)
)

(defrule
    (can-build-wall 1 palisade-wall)
=>
    (build-wall 1 palisade-wall)
)

(defrule
    (can-build-gate 1)
    (gate-count 1 < 3)
=>
    (build-gate 1)
)
```

---

### 1327

> **They ask:** My AI never has more than two builders, even when it is rich. Why?

**Vitruvius:** `sn-cap-civilian-builders` stands at 2 until you raise it. Set it to 200 at the start. How many work on one building you say with `up-assign-builders`.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-cap-civilian-builders 200)
    (disable-self)
)
```

---

### 1328

> **They ask:** How do I react when an enemy has many knights?

**Vitruvius:** For enemies this fact knows units and lines but no classes. Write `(players-unit-type-count any-enemy knight-line > 5)`. It counts only what was seen.

```per
(defrule
    (players-unit-type-count any-enemy knight-line > 5)
    (can-train spearman-line)
    (unit-type-count-total spearman-line < 25)
=>
    (train spearman-line)
)
```

---

### 1329

> **They ask:** How do I start a timer with a time that stands in a goal?

**Vitruvius:** `(up-set-timer c: t-wave g: gl-pause)`. A value of -1 switches the timer off.

```per
(defconst t-wave 1)
(defconst gl-pause 101)

(defrule
    (true)
=>
    (set-goal gl-pause 300)
    (up-set-timer c: t-wave g: gl-pause)
    (disable-self)
)

(defrule
    (timer-triggered t-wave)
=>
    (up-modify-goal gl-pause c:- 30)
    (up-modify-goal gl-pause c:max 60)
    (up-set-timer c: t-wave g: gl-pause)
    (attack-now)
)
```

---

### 1330

> **They ask:** Only half of my soldiers help when one is attacked. Why?

**Vitruvius:** `sn-percent-enemy-sighted-response` is 50 at first, for men within `sn-enemy-sighted-response-distance`. Set 100 to let all near ones come.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-percent-enemy-sighted-response 100)
    (set-strategic-number sn-enemy-sighted-response-distance 50)
    (disable-self)
)
```

---

### 1331

> **They ask:** up-find-resource c: gold finds nothing. Why?

**Vitruvius:** Mines have another status than living things. Put `(up-filter-status c: status-resource c: list-active)` before the search. Standing trees and animals want `status-ready`. The finds go to the remote list.

```per
(defconst status-resource 3)
(defconst list-active 0)
(defrule
    (unit-type-count villager >= 10)
=>
    (up-full-reset-search)
    (up-filter-status c: status-resource c: list-active)
    (up-find-resource c: gold c: 5)
    (up-set-target-object search-remote c: 0)
    (disable-self)
)
```

---

### 1332

> **They ask:** How do I copy a position?

**Vitruvius:** `(up-copy-point gl-spot-x gl-home-x)` copies the pair: the second into the first.

```per
(defconst gl-home-x 101)
(defconst gl-home-y 102)
(defconst gl-spot-x 103)
(defconst gl-spot-y 104)

(defrule
    (true)
=>
    (up-get-point position-self gl-home-x)
    (up-copy-point gl-spot-x gl-home-x)
    (up-modify-goal gl-spot-x c:+ 8)
    (disable-self)
)
```

---

### 1333

> **They ask:** Write the AI rule that researches Paper Money.

**Vitruvius:** The name is `ri-paper-money` (technology 629, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-paper-money)
=>
    (research ri-paper-money)
)
```

---

### 1334

> **They ask:** I keep mixing up the parameters of `up-villager-type-in-town`. Which come in which place?

**Vitruvius:** Four: `typeOp`, `UnitId`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-villager-type-in-town c: villager-builder > 0)
```

---

### 1335

> **They ask:** Why is this refused?
>
> ```per
> (defrule
>     (can-train archer-line)
>     (unit-type-count-total < 25)
> =>
>     (train archer-line)
> )
> ```

**Vitruvius:** `unit-type-count-total` needs the unit it shall count.

```per
(defrule
    (can-train archer-line)
    (unit-type-count-total archer-line < 25)
=>
    (train archer-line)
)
```

---

### 1336

> **They ask:** Write the AI rule that researches Stone Shaft Mining.

**Vitruvius:** The name is `ri-stone-shaft-mining` (technology 279, Mining Camp, from the Castle Age on).

```per
(defrule
    (can-research ri-stone-shaft-mining)
=>
    (research ri-stone-shaft-mining)
)
```

---

### 1337

> **They ask:** How do I store the population of player 2 in a goal?

**Vitruvius:** `(up-get-player-fact 2 population 0 gl-his)`. It wants one certain player and no `any-`. Ask `player-in-game` first: in DE a slot that is not in the game can crash it.

```per
(defconst gl-his 101)

(defrule
    (player-in-game 2)
=>
    (up-get-player-fact 2 population 0 gl-his)
)
```

---

### 1338

> **They ask:** I keep mixing up the parameters of `up-compare-const`. Which come in which place?

**Vitruvius:** Three: `Defconst`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-compare-const talkative == 1)
```

---

### 1339

> **They ask:** What is the exact form of `up-pending-objects`?

**Vitruvius:** Four: `typeOp`, `ObjectId`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-pending-objects c: house < 1)
```

---

### 1340

> **They ask:** What is the wish after this pass?
>
> ```per
> (defconst gl-wish 101)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-wish 84)
>     (up-modify-goal gl-wish c:max 10)
>     (up-modify-goal gl-wish c:min 60)
> )
> ```

**Vitruvius:** 60. `c:max 10` lets it be no less than 10, and `c:min 60` no more than 60; 84 is pushed back to the border.

---

### 1341

> **They ask:** What does (random-number == 2) compare with?

**Vitruvius:** With the last number that `generate-random-number` made. Each new roll replaces it, so read it soon, or store it with `up-get-fact`.

```per
(defconst t-mood 1)

(defrule
    (true)
=>
    (enable-timer t-mood 300)
    (disable-self)
)

(defrule
    (timer-triggered t-mood)
=>
    (generate-random-number 4)
    (enable-timer t-mood 300)
)

(defrule
    (random-number == 4)
    (not (town-under-attack))
=>
    (set-strategic-number sn-percent-attack-soldiers 90)
)
```

---

### 1342

> **They ask:** What is the exact form of `dropsite-min-distance`?

**Vitruvius:** Three: `Resource`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(dropsite-min-distance wood > 3)
```

---

### 1343

> **They ask:** How do I know that my AI needs a new lumber camp?

**Vitruvius:** `(dropsite-min-distance wood > 3)` compares how far the nearest tree is from the nearest drop-off place. -1 means that none was found yet and 255 that none can be reached, so set an upper limit too.

```per
(defrule
    (can-build lumber-camp)
    (dropsite-min-distance wood > 3)
    (dropsite-min-distance wood < 255)
    (up-pending-objects c: lumber-camp < 1)
=>
    (build lumber-camp)
)
```

---

### 1344

> **They ask:** My direct orders are overridden by town defense. How do I switch it off?

**Vitruvius:** `sn-disable-defend-groups` is made of flags: 1 switches off the targeting of enemies in town, 2, 4 and 8 the help in the inner, middle and outer ring. Put it back to 0 when your order is done.

```per
(defrule
    (up-enemy-units-in-town < 1)
    (unit-type-count knight-line >= 6)
=>
    (set-strategic-number sn-disable-defend-groups 1)
)

(defrule
    (up-enemy-units-in-town > 3)
=>
    (set-strategic-number sn-disable-defend-groups 0)
)
```

---

### 1345

> **They ask:** Write palisades with gates for a small town in the Dark and Feudal Age.

**Vitruvius:** The ring must be enabled in the first pass. Walls begin when the economy can bear it, gates when the ring has some pieces, and the rules end by themselves at the limits.

```per
(defrule
    (true)
=>
    (enable-wall-placement 1)
    (set-strategic-number sn-gate-type-for-wall 1)
    (disable-self)
)

(defrule
    (can-build-wall 1 palisade-wall)
    (unit-type-count villager >= 16)
    (current-age <= feudal-age)
    (wood-amount > 150)
=>
    (build-wall 1 palisade-wall)
)

(defrule
    (can-build-gate 1)
    (gate-count 1 < 4)
    (wall-completed-percentage 1 > 20)
=>
    (build-gate 1)
)
```

---

### 1346

> **They ask:** How do I select only the villagers near a certain place?

**Vitruvius:** Set the target point, then `(up-filter-distance c: -1 c: 10)`: no least distance, 10 tiles at most.

```per
(defconst gl-home-x 101)
(defconst gl-home-y 102)

(defrule
    (town-under-attack)
=>
    (up-get-point position-self gl-home-x)
    (up-set-target-point gl-home-x)
    (up-full-reset-search)
    (up-filter-distance c: -1 c: 10)
    (up-find-local c: villager-class c: 15)
    (disable-self)
)
```

---

### 1347

> **They ask:** What does the cc- in cc-players-building-count mean?

**Vitruvius:** That it cheats: it sees through the fog. It works even if cheats are off and belongs in scenarios only. Otherwise use `players-building-count`.

```per
(defrule
    (cc-players-building-count 1 < 5)
=>
    (chat-to-player 1 "Your city is nearly gone.")
    (disable-self)
)
```

---

### 1348

> **They ask:** Food is 900, wood is 900. Which plan stands at the end of the pass?
>
> ```per
> (defconst gl-plan 101)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-plan 1)
> )
>
> (defrule
>     (food-amount > 800)
> =>
>     (set-goal gl-plan 2)
> )
>
> (defrule
>     (wood-amount > 800)
> =>
>     (set-goal gl-plan 3)
> )
> ```

**Vitruvius:** 3. The rules are read from top to bottom, and the last one whose condition holds has the last word: the one for wood stands lowest, so it wins even though food is plentiful too.

---

### 1349

> **They ask:** This attack never comes.
>
> ```per
> (defconst t-raid 1)
> (defrule
>     (timer-triggered t-raid)
>     (military-population >= 10)
> =>
>     (attack-now)
>     (enable-timer 2 300)
> )
> ```

**Vitruvius:** Nothing starts the timer. A rule at the beginning must call `enable-timer`, once.

```per
(defconst t-raid 1)

(defrule
    (true)
=>
    (enable-timer t-raid 300)
    (disable-self)
)

(defrule
    (timer-triggered t-raid)
    (military-population >= 10)
=>
    (attack-now)
    (enable-timer t-raid 300)
)
```

---

### 1350

> **They ask:** The game does not know a word here.
>
> ```per
> (defrule
>     (can_train camel_line)
>     (unit_type_count_total camel_line < 12)
> =>
>     (train camel_line)
> )
> ```

**Vitruvius:** The words of this language are written with hyphens, not with underscores.

```per
(defrule
    (can-train camel-line)
    (unit-type-count-total camel-line < 12)
=>
    (train camel-line)
)
```

---

### 1351

> **They ask:** Which word holds the whole line of the Shrivamsha Rider in an AI script?

**Vitruvius:** Use the line, `shrivamsha-rider-line`. In it: Shrivamsha Rider (`shrivamsha-rider`, 1751), Elite Shrivamsha Rider (`elite-shrivamsha-rider`, 1753). They come from: Stable.

```per
(defrule
    (can-train shrivamsha-rider-line)
    (unit-type-count-total shrivamsha-rider-line < 15)
=>
    (train shrivamsha-rider-line)
)
```

---

### 1352

> **They ask:** My rule has conditions but no action yet and the AI will not load. What can I write?

**Vitruvius:** A rule needs at least one action, and `(do-nothing)` is the one for that. The rule is still looked at in each pass.

```per
(defrule
    (current-age >= imperial-age)
=>
    (do-nothing)
)
```

---

### 1353

> **They ask:** Does it need more than this?
>
> ```per
> (defrule
>     (wood-amount > 400)
> =>
>     (build archery-range)
> )
> ```

**Vitruvius:** Yes: without `can-build` the order may block the queue of this building, and without a count it is given for ever.

```per
(defrule
    (can-build archery-range)
    (building-type-count-total archery-range < 2)
=>
    (build archery-range)
)
```

---

### 1354

> **They ask:** I compare my goal and get an error.
>
> ```per
> (defconst gl-raids 101)
> (defrule
>     (up-compare-goal gl-raids = 5)
> =>
>     (attack-now)
>     (set-goal gl-raids 0)
> )
> ```

**Vitruvius:** A single `=` compares nothing. Write `==`.

```per
(defconst gl-raids 101)

(defrule
    (up-compare-goal gl-raids == 5)
=>
    (attack-now)
    (set-goal gl-raids 0)
)
```

---

### 1355

> **They ask:** When do I need (and) in an AI rule? Conditions are joined anyway.

**Vitruvius:** Conditions in a row are already joined by "and". The word itself is needed only inside another logical word, as here within `or`. It takes exactly two facts.

```per
(defrule
    (can-train skirmisher-line)
    (or (food-amount > 1500) (and (current-age >= castle-age) (town-under-attack)))
=>
    (train skirmisher-line)
)
```

---

### 1356

> **They ask:** What is Ring Archer Armor called in a .per file?

**Vitruvius:** The name is `ri-ring-archer-armor` (technology 219, Blacksmith, from the Imperial Age on).

```per
(defrule
    (can-research ri-ring-archer-armor)
=>
    (research ri-ring-archer-armor)
)
```

---

### 1357

> **They ask:** Which numbers may I give to my goals?

**Vitruvius:** 1 to 16,000 in DE. For positions, cost lists and search results start at 41 or higher, because those need the extended ones. Simplest: begin all at 101. Give each goal a name with `defconst`, and never the same number twice.

```per
(defconst gl-plan 101)
(defconst gl-home-x 102)
(defconst gl-home-y 103)
```

---

### 1358

> **They ask:** What is the exact form of `up-set-attack-stance`?

**Vitruvius:** Three: `UnitId`, `typeOp` and `AttackStance`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-set-attack-stance trebuchet c: stance-stand-ground)
```

---

### 1359

> **They ask:** What is the exact form of `up-reset-unit`?

**Vitruvius:** Two: `typeOp` and `UnitId`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-reset-unit c: archer-line)
```

---

### 1360

> **They ask:** (up-can-train knight-line) is an error. What is missing?

**Vitruvius:** Two things: the escrow goal, or 0, and the prefix. `(up-can-train 0 c: knight-line)`.

```per
(defrule
    (up-can-train 0 c: knight-line)
    (unit-type-count-total knight-line < 12)
=>
    (up-train 0 c: knight-line)
)
```

---

### 1361

> **They ask:** What is Chain Mail Armor called in a .per file?

**Vitruvius:** The name is `ri-chain-mail` (technology 76, Blacksmith, from the Castle Age on). Not `ri-chain-mail-armor`: the game keeps its own old word here.

```per
(defrule
    (can-research ri-chain-mail)
=>
    (research ri-chain-mail)
)
```

---

### 1362

> **They ask:** How do I jump to a certain rule?

**Vitruvius:** `(up-jump-direct g: gl-top)`, with the rule's number from `up-get-rule-id`. Jumping back makes a loop inside one pass, so be sure that it ends.

```per
(defconst gl-top 101)
(defconst gl-turn 102)

(defrule
    (true)
=>
    (set-goal gl-turn 0)
)

(defrule
    (true)
=>
    (up-get-rule-id gl-top)
    (up-modify-goal gl-turn c:+ 1)
)

(defrule
    (up-compare-goal gl-turn < 3)
=>
    (up-jump-direct g: gl-top)
)
```

---

### 1363

> **They ask:** What is Elite Skirmisher called in a .per file?

**Vitruvius:** The name is `ri-elite-skirmisher` (technology 98, Archery Range, from the Castle Age on).

```per
(defrule
    (can-research ri-elite-skirmisher)
=>
    (research ri-elite-skirmisher)
)
```

---

### 1364

> **They ask:** How does an AI script research Flemish Revolution?

**Vitruvius:** The name is `ri-flemish-revolution` (technology 755, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-flemish-revolution)
=>
    (research ri-flemish-revolution)
)
```

---

### 1365

> **They ask:** I want an AI that answers what the enemy trains: spears against horses, skirmishers against archers. Write it.

**Vitruvius:** Every ten seconds it compares what it has seen of the three branches and keeps the answer in a goal. The training rules look only at that goal. Remember that it knows only what its men have seen.

```per
(defconst gl-answer 101)
(defconst gl-horse 102)
(defconst gl-bows 103)
(defconst gl-foot 104)
(defconst t-look 1)
(defconst answer-spears 1)
(defconst answer-skirmishers 2)
(defconst answer-archers 3)

(defrule
    (true)
=>
    (set-goal gl-answer answer-archers)
    (enable-timer t-look 10)
    (disable-self)
)

(defrule
    (timer-triggered t-look)
    (strategic-number sn-target-player-number >= 1)
=>
    (up-get-target-fact unit-type-count knight-line gl-horse)
    (up-get-target-fact unit-type-count archer-line gl-bows)
    (up-get-target-fact unit-type-count militiaman-line gl-foot)
    (enable-timer t-look 10)
)

(defrule
    (up-compare-goal gl-foot >= 1)
    (up-compare-goal gl-foot g:>= gl-horse)
    (up-compare-goal gl-foot g:>= gl-bows)
=>
    (set-goal gl-answer answer-archers)
)

(defrule
    (up-compare-goal gl-bows >= 1)
    (up-compare-goal gl-bows g:> gl-foot)
    (up-compare-goal gl-bows g:>= gl-horse)
=>
    (set-goal gl-answer answer-skirmishers)
)

(defrule
    (up-compare-goal gl-horse >= 1)
    (up-compare-goal gl-horse g:> gl-foot)
    (up-compare-goal gl-horse g:> gl-bows)
=>
    (set-goal gl-answer answer-spears)
)

(defrule
    (goal gl-answer answer-spears)
    (can-train spearman-line)
    (unit-type-count-total spearman-line < 30)
=>
    (train spearman-line)
)

(defrule
    (goal gl-answer answer-skirmishers)
    (can-train skirmisher-line)
    (unit-type-count-total skirmisher-line < 30)
=>
    (train skirmisher-line)
)

(defrule
    (goal gl-answer answer-archers)
    (can-train archer-line)
    (unit-type-count-total archer-line < 30)
=>
    (train archer-line)
)
```

---

### 1366

> **They ask:** Why is this refused?
>
> ```per
> (defrule
>     (can-train spearman-line)
>     (unit-type-count-total < 15)
> =>
>     (train spearman-line)
> )
> ```

**Vitruvius:** `unit-type-count-total` needs the unit it shall count.

```per
(defrule
    (can-train spearman-line)
    (unit-type-count-total spearman-line < 15)
=>
    (train spearman-line)
)
```

---

### 1367

> **They ask:** Should infantry ride in the rams of my AI?

**Vitruvius:** `sn-garrison-rams` is 1 already: the engine tries to put infantry into rams before the group departs. 0 stops it.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-garrison-rams 0)
    (disable-self)
)
```

---

### 1368

> **They ask:** How do I let my AI greet human players only?

**Vitruvius:** `(player-human any-enemy)` finds one, and `this-any-enemy` in the action is that very player.

```per
(defrule
    (player-human any-enemy)
=>
    (chat-to-player this-any-enemy "Salve, mortal.")
    (disable-self)
)
```

---

### 1369

> **They ask:** How many things does `up-get-threat-data` take, and in which order?

**Vitruvius:** Four: `ThreatTime`, `ThreatPlayer`, `ThreatSource` and `ThreatTarget`. It is an action and stands after `=>`. It writes into `ThreatTime` and `ThreatPlayer` and `ThreatSource` and `ThreatTarget`, so that must be the number or name of a goal. For example:

```per
(up-get-threat-data gl-threat-time gl-threat-player gl-threat-source gl-threat-target)
```

---

### 1370

> **They ask:** This greeting is refused.
>
> ```per
> (defrule
>     (current-age imperial-age)
> =>
>     (chat-to-allies "I have arrived.")
>     (disable-self)
> )
> ```

**Vitruvius:** The comparison is missing between `current-age` and the age.

```per
(defrule
    (current-age >= imperial-age)
=>
    (chat-to-allies "I have arrived.")
    (disable-self)
)
```

---

### 1371

> **They ask:** How many things does `up-group-size` take, and in which order?

**Vitruvius:** Four: `typeOp`, `GroupId`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-group-size c: 1 >= 1)
```

---

### 1372

> **They ask:** Should I use sn-minimum-civilian-explorers in a DE script?

**Vitruvius:** `sn-minimum-civilian-explorers` stands in the old lists of strategic numbers, but it has no effect in DE. The cap does work:

```per
(defrule
    (true)
=>
    (set-strategic-number sn-cap-civilian-explorers 1)
    (disable-self)
)
```

---

### 1373

> **They ask:** How do I aim at a point between two tiles?

**Vitruvius:** With a precise point: both goals times 100, and then `(up-set-precise-target-point gl-spot-x)`. It is not checked against the edge of the map, so bound it yourself.

```per
(defconst gl-spot-x 101)
(defconst gl-spot-y 102)

(defrule
    (true)
=>
    (up-get-point position-center gl-spot-x)
    (up-modify-goal gl-spot-x c:* 100)
    (up-modify-goal gl-spot-y c:* 100)
    (up-modify-goal gl-spot-x c:+ 50)
    (up-bound-precise-point gl-spot-x 1 c: 100)
    (up-set-precise-target-point gl-spot-x)
    (disable-self)
)
```

---

### 1374

> **They ask:** What do c:, g: and s: mean in AI commands?

**Vitruvius:** They say what the next word is: `c:` a plain number or a name for one, `g:` a goal whose value is meant, `s:` a strategic number. Arithmetic always needs one: `c:+ 5`. In a comparison `c:` may be left out.

```per
(defconst gl-sum 101)
(defconst gl-more 102)

(defrule
    (true)
=>
    (set-goal gl-sum 10)
    (set-goal gl-more 7)
    (up-modify-goal gl-sum c:+ 5)
    (up-modify-goal gl-sum g:+ gl-more)
    (disable-self)
)
```

---

### 1375

> **They ask:** What does the -total in up-object-type-count-total add?

**Vitruvius:** Units in training and foundations. In DE it counts waiting villagers twice, so for villagers use `unit-type-count-total`.

```per
(defrule
    (up-object-type-count-total c: stable < 2)
    (up-can-build 0 c: stable)
=>
    (up-build place-normal 0 c: stable)
)
```

---

### 1376

> **They ask:** How do I write a for loop in an AI script?

**Vitruvius:** Most of the time you need none, since the whole script is a loop. Inside one pass you make one with a counter and `(up-jump-rule -1)`, which returns to the same rule as long as its conditions hold.

```per
(defconst gl-turn 101)
(defconst gl-sum 102)

(defrule
    (true)
=>
    (set-goal gl-turn 0)
    (set-goal gl-sum 0)
)

(defrule
    (up-compare-goal gl-turn < 5)
=>
    (up-modify-goal gl-turn c:+ 1)
    (up-modify-goal gl-sum g:+ gl-turn)
    (up-jump-rule -1)
)
```

---

### 1377

> **They ask:** How do I put five villagers on a castle?

**Vitruvius:** `(up-assign-builders c: castle c: 5)`. It holds for all later castles until you change it. To send no helpers at all write -1, not 0.

```per
(defrule
    (true)
=>
    (up-assign-builders c: castle c: 5)
    (up-assign-builders c: town-center c: 4)
    (disable-self)
)
```

---

### 1378

> **They ask:** How does an AI script research Elite Huskarl?

**Vitruvius:** The name is `ri-elite-huskarl` (technology 365, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-huskarl)
=>
    (research ri-elite-huskarl)
)
```

---

### 1379

> **They ask:** How many things does `up-compare-text` take, and in which order?

**Vitruvius:** Four: `typeOp`, `Defconst`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-compare-text c: word-help >= 0)
```

---

### 1380

> **They ask:** The unit alone is not enough, it seems.
>
> ```per
> (defrule
>     (up-can-train knight-line)
>     (unit-type-count-total knight-line < 5)
> =>
>     (up-train knight-line)
> )
> ```

**Vitruvius:** The `up-` form wants the escrow goal, or 0, and then `c:` before the unit.

```per
(defrule
    (up-can-train 0 c: knight-line)
    (unit-type-count-total knight-line < 5)
=>
    (up-train 0 c: knight-line)
)
```

---

### 1381

> **They ask:** How do I make the scout stop exploring after the Feudal Age?

**Vitruvius:** Set `sn-number-explore-groups` to 0, and call in those who are still out with `up-reset-scouts`.

```per
(defrule
    (current-age >= castle-age)
=>
    (set-strategic-number sn-number-explore-groups 0)
    (up-reset-scouts)
    (disable-self)
)
```

---

### 1382

> **They ask:** How many things does `up-jump-direct` take, and in which order?

**Vitruvius:** Two: `typeOp` and `RuleId`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-jump-direct g: gl-top)
```

---

### 1383

> **They ask:** How do I let something happen after ten minutes?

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

### 1384

> **They ask:** How do I send a third of my ships to the whales?

**Vitruvius:** `sn-fishing-boat-whaling-percentage` 33. The rest fish for food.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-fishing-boat-whaling-percentage 33)
    (set-strategic-number sn-whaling-max-distance 40)
    (disable-self)
)
```

---

### 1385

> **They ask:** What is Sanctity called in a .per file?

**Vitruvius:** The name is `ri-sanctity` (technology 231, Monastery, from the Castle Age on).

```per
(defrule
    (can-research ri-sanctity)
=>
    (research ri-sanctity)
)
```

---

### 1386

> **They ask:** How does an AI notice that a scenario trigger has fired?

**Vitruvius:** `(event-detected trigger 3)`. The first word is always `trigger`, and the number is the one you chose in the effect, 0 to 255. It stays true until you acknowledge it.

```per
(defrule
    (event-detected trigger 3)
=>
    (acknowledge-event trigger 3)
    (set-strategic-number sn-percent-attack-soldiers 100)
    (attack-now)
)
```

---

### 1387

> **They ask:** What is the exact form of `up-set-group`?

**Vitruvius:** Three: `SearchSource`, `typeOp` and `GroupId`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-set-group search-local c: 1)
```

---

### 1388

> **They ask:** What is Tigui called in a .per file?

**Vitruvius:** The name is `ri-tigui` (technology 576, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-tigui)
=>
    (research ri-tigui)
)
```

---

### 1389

> **They ask:** What is the exact form of `chat-to-allies-using-range`?

**Vitruvius:** Two: `LanguageId` and `Value`. It is an action and stands after `=>`. For example:

```per
(chat-to-allies-using-range 22322 1)
```

---

### 1390

> **They ask:** What does (can-build-gate 2) look at?

**Vitruvius:** Whether the gate is allowed and paid for, and whether the existing wall of that ring has room, at least 3 tiles from other gates. In DE it asks about the kind of gate named by `sn-gate-type-for-wall`.

```per
(defrule
    (can-build-gate 2)
    (gate-count 2 < 2)
=>
    (build-gate 2)
)
```

---

### 1391

> **They ask:** Write the AI rule that researches Medical Corps.

**Vitruvius:** The name is `ri-medical-corps` (technology 831, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-medical-corps)
=>
    (research ri-medical-corps)
)
```

---

### 1392

> **They ask:** building-type-count gate gives me nonsense. How do I count gates?

**Vitruvius:** With `gate-count` and the perimeter: `(gate-count 1 < 2)`. It includes gates still being built.

```per
(defrule
    (can-build-gate 1)
    (gate-count 1 < 2)
=>
    (build-gate 1)
)
```

---

### 1393

> **They ask:** I keep mixing up the parameters of `up-research`. Which come in which place?

**Vitruvius:** Three: `EscrowGoalId`, `typeOp` and `TechId`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-research gl-use-escrow c: castle-age)
```

---

### 1394

> **They ask:** Write the AI rule that researches Recurve Bow.

**Vitruvius:** The name is `ri-recurve-bow` (technology 515, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-recurve-bow)
=>
    (research ri-recurve-bow)
)
```

---

### 1395

> **They ask:** Which word holds the whole line of the Jaguar Warrior in an AI script?

**Vitruvius:** Use the line, `jaguar-man-line`. In it: Jaguar Warrior (`jaguar-man`, 725), Elite Jaguar Warrior (`elite-jaguar-man`, 726). They come from: Castle.

```per
(defrule
    (can-train jaguar-man-line)
    (unit-type-count-total jaguar-man-line < 15)
=>
    (train jaguar-man-line)
)
```

---

### 1396

> **They ask:** What must every rule in a .per file have?

**Vitruvius:** `(defrule`, one or more conditions, `=>`, one or more actions, and a closing bracket. Each condition and action stands in its own brackets. All conditions must be true. In DE a rule may hold 32 elements, and an AI 10,000 rules.

```per
(defrule
    (can-build barracks)
    (building-type-count-total barracks < 1)
=>
    (build barracks)
)
```

---

### 1397

> **They ask:** How does an AI script research Conscription?

**Vitruvius:** The name is `ri-conscription` (technology 315, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-conscription)
=>
    (research ri-conscription)
)
```

---

### 1398

> **They ask:** What is the exact form of `stone-amount`?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(stone-amount >= 650)
```

---

### 1399

> **They ask:** What is Capped Ram called in a .per file?

**Vitruvius:** The name is `ri-capped-ram` (technology 96, Siege Workshop, from the Imperial Age on).

```per
(defrule
    (can-research ri-capped-ram)
=>
    (research ri-capped-ram)
)
```

---

### 1400

> **They ask:** The goal should be at least that much.
>
> ```per
> (defconst gl-stage 101)
> (defrule
>     (goal gl-stage >= 1)
> =>
>     (attack-now)
>     (set-goal gl-stage 0)
> )
> ```

**Vitruvius:** `goal` asks only for an exact value and takes no sign. For "at least" there is `up-compare-goal`.

```per
(defconst gl-stage 101)

(defrule
    (up-compare-goal gl-stage >= 1)
=>
    (attack-now)
    (set-goal gl-stage 0)
)
```

---

### 1401

> **They ask:** How does my AI call a player by name?

**Vitruvius:** `up-store-player-name` and then `%s` with 7031232, in the same rule. The player must be one certain one, or the `this-any-` of the rule.

```per
(defrule
    (player-human any-enemy)
=>
    (up-store-player-name this-any-enemy)
    (up-chat-data-to-all "Salve, %s. Dig your grave well." c: 7031232)
    (disable-self)
)
```

---

### 1402

> **They ask:** Somebody told me to set sn-desired-number-fishing-boats. Is that good advice?

**Vitruvius:** `sn-desired-number-fishing-boats` stands in the old lists of strategic numbers, but it has no effect in DE. The number stands in the rule:

```per
(defrule
    (can-train fishing-ship)
    (unit-type-count-total fishing-ship < 8)
=>
    (train fishing-ship)
)
```

---

### 1403

> **They ask:** Can I write it like this?
>
> ```per
> (defrule
>     (true)
> =>
>     (set-strategic-number sn-percent-attack-soldiers = 80)
>     (disable-self)
> )
> ```

**Vitruvius:** `set-strategic-number` takes the name and the value, with no sign between them.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-percent-attack-soldiers 80)
    (disable-self)
)
```

---

### 1404

> **They ask:** I keep mixing up the parameters of `cc-add-resource`. Which come in which place?

**Vitruvius:** Two: `Resource` and `Value`. It is an action and stands after `=>`. For example:

```per
(cc-add-resource gold 500)
```

---

### 1405

> **They ask:** What is the exact form of `taunt-detected`?

**Vitruvius:** Two: `PlayerNumber` and `TauntId`. It is a condition and stands before `=>`. For example:

```per
(taunt-detected any-ally 31)
```

---

### 1406

> **They ask:** How do I write "go to the Castle Age" in an AI?

**Vitruvius:** `castle` is the building. The age is `castle-age`: `(research castle-age)`, with `can-research` before it.

```per
(defrule
    (can-research castle-age)
    (unit-type-count villager >= 30)
=>
    (research castle-age)
)
```

---

### 1407

> **They ask:** What is Onager called in a .per file?

**Vitruvius:** The name is `ri-onager` (technology 257, Siege Workshop, from the Imperial Age on).

```per
(defrule
    (can-research ri-onager)
=>
    (research ri-onager)
)
```

---

### 1408

> **They ask:** Write rules for a monastery, a few monks, and the news when my team holds every relic or has lost them all.

**Vitruvius:** `hold-relics` and `enemy-captured-relics` look at whole teams. In the second case the army is sent at the monasteries, by the special attack for them.

```per
(defrule
    (can-build monastery)
    (current-age >= castle-age)
    (building-type-count-total monastery < 1)
=>
    (build monastery)
)

(defrule
    (can-train monk)
    (unit-type-count-total monk < 4)
=>
    (train monk)
)

(defrule
    (can-research ri-sanctity)
    (unit-type-count monk >= 3)
=>
    (research ri-sanctity)
)

(defrule
    (hold-relics)
=>
    (chat-to-allies "Every relic is ours. Guard them.")
    (disable-self)
)

(defrule
    (enemy-captured-relics)
=>
    (set-strategic-number sn-special-attack-type1 1)
    (set-strategic-number sn-special-attack-influence1 100)
    (chat-to-allies "They hold all the relics. To their monasteries!")
    (disable-self)
)
```

---

### 1409

> **They ask:** How do I buy more than 100 at once?

**Vitruvius:** `(up-buy-commodity c: food c: 500)`. You get as much as the gold allows.

```per
(defrule
    (building-type-count market >= 1)
    (food-amount < 300)
    (gold-amount > 2500)
=>
    (up-buy-commodity c: food c: 500)
)
```

---

### 1410

> **They ask:** Food is 500 and wood is 50. Does this rule speak?
>
> ```per
> (defrule
>     (nor (food-amount > 200) (wood-amount > 200))
> =>
>     (chat-to-allies "Yes.")
> )
> ```

**Vitruvius:** No. The first fact is true, the second false, and `nor` is true only if neither is.

---

### 1411

> **They ask:** How do I make my AI's archers dodge missiles?

**Vitruvius:** `(set-difficulty-parameter ability-to-dodge-missiles 0)`. The scale is turned round: 0 is full skill and 100 is none. The other one is ability-to-maintain-distance, for archers who step back.

```per
(defrule
    (difficulty <= hard)
=>
    (set-difficulty-parameter ability-to-dodge-missiles 0)
    (set-difficulty-parameter ability-to-maintain-distance 0)
    (disable-self)
)
```

---

### 1412

> **They ask:** How many things does `up-gaia-type-count-total` take, and in which order?

**Vitruvius:** Four: `typeOp`, `Resource`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-gaia-type-count-total c: stone > 0)
```

---

### 1413

> **They ask:** What is Scale Barding Armor called in a .per file?

**Vitruvius:** The name is `ri-scale-barding` (technology 81, Blacksmith, from the Feudal Age on). Not `ri-scale-barding-armor`: the game keeps its own old word here.

```per
(defrule
    (can-research ri-scale-barding)
=>
    (research ri-scale-barding)
)
```

---

### 1414

> **They ask:** How long is the way on foot from my villager to the gold?

**Vitruvius:** Make him the target object and read `(up-get-path-distance gl-spot-x 0 gl-way)`. The 0 is content with a free tile close to the goal, and 1 wants the very tile.

```per
(defconst gl-spot-x 101)
(defconst gl-spot-y 102)
(defconst gl-way 103)

(defrule
    (game-time > 30)
=>
    (up-get-point position-center gl-spot-x)
    (up-full-reset-search)
    (up-find-local c: villager-class c: 1)
    (up-set-target-object search-local c: 0)
    (up-get-path-distance gl-spot-x 0 gl-way)
    (disable-self)
)
```

---

### 1415

> **They ask:** The time is refused.
>
> ```per
> (defconst t-raid 1)
> (defrule
>     (true)
> =>
>     (enable-timer t-raid 300.5)
>     (disable-self)
> )
> (defrule
>     (timer-triggered t-raid)
>     (military-population >= 10)
> =>
>     (attack-now)
>     (enable-timer t-raid 300)
> )
> ```

**Vitruvius:** Timers count whole game seconds, without a point.

```per
(defconst t-raid 1)

(defrule
    (true)
=>
    (enable-timer t-raid 300)
    (disable-self)
)

(defrule
    (timer-triggered t-raid)
    (military-population >= 10)
=>
    (attack-now)
    (enable-timer t-raid 300)
)
```

---

### 1416

> **They ask:** I keep mixing up the parameters of `up-log-data`. Which come in which place?

**Vitruvius:** Four: `Option`, `String`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-log-data 0 "hands: %d" g: gl-hands)
```

---

### 1417

> **They ask:** I keep mixing up the parameters of `up-filter-exclude`. Which come in which place?

**Vitruvius:** Four: `CmdId`, `ActionId`, `OrderId` and `ClassId`. It is an action and stands after `=>`. For example:

```per
(up-filter-exclude -1 -1 -1 siege-weapon-class)
```

---

### 1418

> **They ask:** How much time is left on my timer?

**Vitruvius:** `(up-get-timer c: t-wave gl-ring)` stores the moment at which it rings, in milliseconds.

```per
(defconst t-wave 1)
(defconst gl-ring 101)

(defrule
    (true)
=>
    (enable-timer t-wave 240)
    (up-get-timer c: t-wave gl-ring)
    (disable-self)
)
```

---

### 1419

> **They ask:** How do I find the foundation of an enemy tower?

**Vitruvius:** Filter for `status-pending` and use `up-find-status-remote`, after setting the focus player.

```per
(defconst status-pending 0)
(defconst list-active 0)
(defrule
    (up-enemy-villagers-in-town > 0)
    (strategic-number sn-target-player-number >= 1)
=>
    (up-full-reset-search)
    (up-modify-sn sn-focus-player-number s:= sn-target-player-number)
    (up-find-local c: militiaman-line c: 5)
    (up-filter-status c: status-pending c: list-active)
    (up-find-status-remote c: watch-tower c: 1)
    (up-target-objects 0 action-default -1 -1)
)
```

---

### 1420

> **They ask:** How do I find the strongest enemy?

**Vitruvius:** `(up-get-fact-max any-enemy military-population 0 gl-most)` stores the highest number, and `this-any-enemy` is the one who has it, for the rest of the rule.

```per
(defconst gl-most 101)
(defconst t-look 1)

(defrule
    (true)
=>
    (enable-timer t-look 60)
    (disable-self)
)

(defrule
    (timer-triggered t-look)
    (players-population any-enemy > 0)
=>
    (up-get-fact-max any-enemy military-population 0 gl-most)
    (up-chat-data-to-self "The largest enemy army: %d" g: gl-most)
    (enable-timer t-look 60)
)
```

---

### 1421

> **They ask:** How do I make my villagers take cover in the town center?

**Vitruvius:** `(up-garrison town-center c: villager-class)`: first the shelter, then who goes in. The shelter must be one plain type and no line or class.

```per
(defrule
    (town-under-attack)
    (up-enemy-units-in-town > 8)
=>
    (up-garrison town-center c: villager-class)
)
```

---

### 1422

> **They ask:** I keep mixing up the parameters of `up-get-precise-time`. Which come in which place?

**Vitruvius:** Two: `OptionGoalId` and `OutputGoalId`. It is an action and stands after `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. For example:

```per
(up-get-precise-time 0 gl-begin)
```

---

### 1423

> **They ask:** How do I go on from the nearest enemy to the next one?

**Vitruvius:** `(up-find-next-player enemy find-closest gl-enemy)` starts from the player that stands in the goal. After the farthest it gives -1 in DE and does not begin again, so test for that.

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
    (not (player-in-game target-player))
=>
    (up-find-next-player enemy find-closest gl-enemy)
    (up-modify-sn sn-target-player-number g:= gl-enemy)
)
```

---

### 1424

> **They ask:** Write the AI rule that researches Gold Mining.

**Vitruvius:** The name is `ri-gold-mining` (technology 55, Mining Camp, from the Feudal Age on).

```per
(defrule
    (can-research ri-gold-mining)
=>
    (research ri-gold-mining)
)
```

---

### 1425

> **They ask:** This attack never comes.
>
> ```per
> (defconst t-wave 1)
> (defrule
>     (timer-triggered t-wave)
>     (military-population >= 10)
> =>
>     (attack-now)
>     (enable-timer 2 120)
> )
> ```

**Vitruvius:** Nothing starts the timer. A rule at the beginning must call `enable-timer`, once.

```per
(defconst t-wave 1)

(defrule
    (true)
=>
    (enable-timer t-wave 120)
    (disable-self)
)

(defrule
    (timer-triggered t-wave)
    (military-population >= 10)
=>
    (attack-now)
    (enable-timer t-wave 120)
)
```

---

### 1426

> **They ask:** Food is 500 and wood is 50. Does this rule speak?
>
> ```per
> (defrule
>     (xor (food-amount > 200) (wood-amount > 200))
> =>
>     (chat-to-allies "Yes.")
> )
> ```

**Vitruvius:** Yes. The first fact is true, the second false, and `xor` is true only if exactly one is.

---

### 1427

> **They ask:** Write a full scenario AI for a rival lord, player 2, in a campaign: he builds up, trades insults with player 1, raids every few minutes, and turns to all-out war when a trigger says so.

**Vitruvius:** The economy is real, so that the player can starve him. Your scenario speaks to him with AI Script Goal 1 for open war, and he raises signal 1 when he is broken, for your victory trigger. Save it as `Rival.per` with an empty `Rival.ai`. Checked, not yet played.

> *[File of 5,083 characters, whole in the lesson itself.]*

---

### 1428

> **They ask:** What is the exact form of `set-goal`?

**Vitruvius:** Two: `GoalId` and `Value`. It is an action and stands after `=>`. For example:

```per
(set-goal gl-wave 0)
```

---

### 1429

> **They ask:** My idle soldiers wander all over the town. How do I keep them together?

**Vitruvius:** `sn-task-ungrouped-soldiers` 0. At 1, as it is at first, idle men keep their distance from each other and drift apart.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-task-ungrouped-soldiers 0)
    (disable-self)
)
```

---

### 1430

> **They ask:** How does an AI script research Town Patrol?

**Vitruvius:** The name is `ri-town-patrol` (technology 280, Town Center, from the Castle Age on).

```per
(defrule
    (can-research ri-town-patrol)
=>
    (research ri-town-patrol)
)
```

---

### 1431

> **They ask:** Write the AI rule that researches Hauberk.

**Vitruvius:** The name is `ri-hauberk` (technology 757, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-hauberk)
=>
    (research ri-hauberk)
)
```

---

### 1432

> **They ask:** My army stands before a palisade and does nothing.

**Vitruvius:** `sn-wall-targeting-mode` 1 lets soldiers attack walls and gates near them. It suits attack groups better than `attack-now`.

```per
(defrule
    (players-building-type-count target-player gate > 0)
=>
    (set-strategic-number sn-wall-targeting-mode 1)
    (disable-self)
)
```

---

### 1433

> **They ask:** My (xs-script-call "helper") does nothing and shows no error. Why?

**Vitruvius:** `(xs-script-call "name")` calls a function without parameters from an included `.xs` file. A wrong name gives no error and does nothing. As a condition it counts as false when the function gives back 0, false or nothing, so let it return true. Numbers come back to the AI through `xsSetGoal`.

```per
(include "counting.xs")
(defconst t-count 1)

(defrule
    (true)
=>
    (enable-timer t-count 30)
    (disable-self)
)

(defrule
    (timer-triggered t-count)
=>
    (xs-script-call "countWolves")
    (enable-timer t-count 30)
)
```

---

### 1434

> **They ask:** How do I count the enemy's units that I have seen?

**Vitruvius:** `(players-unit-count any-enemy >= 50)`. Dead enemies stay on the list for some minutes, so the number can be too high.

```per
(defrule
    (players-unit-count any-enemy >= 50)
    (can-build castle)
=>
    (build castle)
)
```

---

### 1435

> **They ask:** How do I keep a goal between 10 and 60?

**Vitruvius:** `c:max 10` keeps the larger of the two and so makes a floor; `c:min 60` makes a ceiling.

```per
(defconst gl-wish 101)

(defrule
    (true)
=>
    (up-get-fact military-population 0 gl-wish)
    (up-modify-goal gl-wish c:max 10)
    (up-modify-goal gl-wish c:min 60)
)
```

---

### 1436

> **They ask:** My limit does not work.
>
> ```per
> (defrule
>     (can-train camel-line)
>     (unit-type-count-total < camel-line 12)
> =>
>     (train camel-line)
> )
> ```

**Vitruvius:** The name must stand before the comparison: first which unit, then `<`, then how many.

```per
(defrule
    (can-train camel-line)
    (unit-type-count-total camel-line < 12)
=>
    (train camel-line)
)
```

---

### 1437

> **They ask:** What is the exact form of `up-garrison`?

**Vitruvius:** Three: `ObjectId`, `typeOp` and `UnitId`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-garrison town-center c: villager-class)
```

---

### 1438

> **They ask:** How do I send a sentence of the language files to allies only?

**Vitruvius:** `(chat-to-allies-using-id 22322)`, with the number of the sentence.

```per
(defrule
    (military-population < 3)
    (current-age >= castle-age)
=>
    (chat-to-allies-using-id 22322)
    (disable-self)
)
```

---

### 1439

> **They ask:** What is a TSA?

**Vitruvius:** A town-size attack: you raise `sn-maximum-town-size` until the enemy's buildings lie inside your "town", and your army goes to defend it, there. Lower it again and the men come home. It costs little time and can be stopped, unlike `attack-now`. While it lasts, `town-under-attack` and the building rules think the town is that large, so build with a small one.

```per
(defconst t-assault 1)

(defrule
    (military-population >= 30)
    (up-timer-status t-assault == timer-disabled)
=>
    (set-strategic-number sn-maximum-town-size 255)
    (enable-timer t-assault 240)
)

(defrule
    (timer-triggered t-assault)
=>
    (set-strategic-number sn-maximum-town-size 28)
    (up-update-targets)
    (disable-timer t-assault)
)
```

---

### 1440

> **They ask:** How does an AI script research Elite Genoese Crossbowman?

**Vitruvius:** The name is `ri-elite-genoese-crossbowman` (technology 468, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-genoese-crossbowman)
=>
    (research ri-elite-genoese-crossbowman)
)
```

---

### 1441

> **They ask:** Why does my AI build only one house at a time?

**Vitruvius:** Without `sn-enable-new-building-system` the engine takes no second building of a type while one is waiting or under construction. Set it to 1 at the top, and then limit the number yourself with `up-pending-objects`.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-enable-new-building-system 1)
    (disable-self)
)

(defrule
    (can-build house)
    (housing-headroom < 8)
    (population-headroom > 0)
    (up-pending-objects c: house < 2)
=>
    (build house)
)
```

---

### 1442

> **They ask:** What is Savar called in a .per file?

**Vitruvius:** The name is `ri-savar` (technology 526, Stable, from the Imperial Age on).

```per
(defrule
    (can-research ri-savar)
=>
    (research ri-savar)
)
```

---

### 1443

> **They ask:** How many things does `up-can-train` take, and in which order?

**Vitruvius:** Three: `EscrowGoalId`, `typeOp` and `UnitId`. It is a condition and stands before `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-can-train 0 c: knight-line)
```

---

[Back to the list](README.md)
