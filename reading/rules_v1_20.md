# For the next class: real rules of real AIs, to read, write, change and mend, page 20 of 25

### 1345

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I have fewer than 4 of `fishing-ship`, those in training included.
>
> ```per
> (defrule
> 	(goal gl-strategy grush)
> 	(goal gl-strategy-control GRUSHING)
> 	(current-age-time >= 240)
> 	(unit-type-count-total fishing-ship 4)
> 	(goal gl-current-age gv-feudal)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 38)
> 	(set-strategic-number sn-wood-gatherer-percentage 45)
> 	(set-strategic-number sn-gold-gatherer-percentage 17)
> )
> ```

**Vitruvius:** `unit-type-count-total` lacks its comparison. It has to say how it compares: `(unit-type-count-total fishing-ship < 4)`.

```per
(defrule
	(goal gl-strategy grush)
	(goal gl-strategy-control GRUSHING)
	(current-age-time >= 240)
	(unit-type-count-total fishing-ship < 4)
	(goal gl-current-age gv-feudal)
=>
	(set-strategic-number sn-food-gatherer-percentage 38)
	(set-strategic-number sn-wood-gatherer-percentage 45)
	(set-strategic-number sn-gold-gatherer-percentage 17)
)
```

I have read it, not run it.

---

### 1346

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `g-age-status` is `gv-castle-age`
> - I have more than 200 wood
> - I have more than 800 gold
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 65
> - set the strategic number `sn-wood-gatherer-percentage` to 15
> - set the strategic number `sn-gold-gatherer-percentage` to 15
> - set the strategic number `sn-stone-gatherer-percentage` to 5
>
> Already defined in my file: `g-age-status`, `gv-castle-age`.

**Vitruvius:** ```per
(defrule
	(goal g-age-status gv-castle-age)
	(wood-amount > 200)
	(gold-amount > 800)
=>
	(set-strategic-number sn-food-gatherer-percentage 65)
	(set-strategic-number sn-wood-gatherer-percentage 15)
	(set-strategic-number sn-gold-gatherer-percentage 15)
	(set-strategic-number sn-stone-gatherer-percentage 5)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1347

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(up-compare-const SO-in-tech-tree == 0)
> =>
> 	(up-jump-rule 19)
> )
> ```

**Vitruvius:** When all of this is true:

- the constant `SO-in-tech-tree` is 0

then:

- skip the next 19 rules of the file

`SO-in-tech-tree`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 1348

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal SLING 3)
> 	(goal POSITION POCKET)
> 	(up-compare-goal gl-enemy-heavy-cavalry-count < 40)
> 	(players-unit-type-count focus-player cavalier < 14)
> 	(players-unit-type-count focus-player paladin < 5)
> =>
> 	(set-goal gl-enable-pikemen 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal SLING 3)
	(goal POSITION POCKET)
	(up-compare-goal gl-enemy-heavy-cavalry-count < 40)
	(players-unit-type-count focus-player cavalier < 14)
	(players-unit-type-count focus-player paladin < 5)
=>
	(set-goal gl-enable-pikemen 0)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1349

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I have more than 200 food
> - the goal `train-civ-goal` is `ri-bodkin-arrow`
>
> then:
>
> - set the goal `train-civ-goal` to 1
>
> Already defined in my file: `train-civ-goal`.

**Vitruvius:** ```per
(defrule
	(food-amount > 200)
	(goal train-civ-goal ri-bodkin-arrow)
=>
	(set-goal train-civ-goal 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1350

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal MILITARY 1)
> 	(game-time >= dtw-blind-attack-time)
> 	(strategic-number sn-max-town-size < 250)
> =>
> 	(set-strategic-number sn-max-town-size 250)
> )
> ```

**Vitruvius:** `sn-max-town-size` is not a strategic number. It is called `sn-maximum-town-size`.

```per
(defrule
	(goal MILITARY 1)
	(game-time >= dtw-blind-attack-time)
	(strategic-number sn-maximum-town-size < 250)
=>
	(set-strategic-number sn-maximum-town-size 250)
)
```

I have read it, not run it.

---

### 1351

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I have exactly 1 of `mining-camp`, those under construction included
> - the goal `under-attack-goal` is 1
> - the goal `remote-total-goal` is above 5
> - `mining-camp` can be built now
>
> then:
>
> - build `mining-camp`
> - set the strategic number `sn-maximum-stone-drop-distance` to 40
> - set the strategic number `sn-stone-dropsite-distance` to 40
> - set the strategic number `sn-maximum-gold-drop-distance` to 3
> - set the strategic number `sn-gold-dropsite-distance` to 3
>
> Already defined in my file: `under-attack-goal`, `remote-total-goal`.

**Vitruvius:** ```per
(defrule
	(building-type-count-total mining-camp == 1)
	(goal under-attack-goal 1)
	(up-compare-goal remote-total-goal > 5)
	(can-build mining-camp)
=>
	(build mining-camp)
	(set-strategic-number sn-maximum-stone-drop-distance 40)
	(set-strategic-number sn-stone-dropsite-distance 40)
	(set-strategic-number sn-maximum-gold-drop-distance 3)
	(set-strategic-number sn-gold-dropsite-distance 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1352

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(current-age == imperial-age)
> 	(players-unit-type-count focus-player heavy-scorpion == 0)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Imperial Age
- the focus player has exactly 0 of `heavy-scorpion`, as far as I have seen

then:

- skip the next rule of the file

---

### 1353

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I play `persian`
> - at least one of these:
>   - I have less than 2000 food
>   - the population limit of the game is below 275
> - I have more than 2 finished `castle`
> - the goal `CASTLE` is not 0
>
> then:
>
> - skip the next 15 rules of the file
>
> Already defined in my file: `CASTLE`.

**Vitruvius:** ```per
(defrule
	(civ-selected persian)
	(or
		(food-amount < 2000)
		(population-cap < 275)
	)
	(building-type-count castle > 2)
	(up-compare-goal CASTLE != 0)
=>
	(up-jump-rule 15)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1354

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - at least one of these:
>     - I have more than 11 of `eagle-warrior-line` alive
>     - all of these:
>       - this is not so:
>         - I play `aztec`
>       - I have been in this age for at least 300 seconds (5 minutes)
>   - the goal `unit-goal` is `eagle-warrior`
> - `ri-elite-eagle-warrior` can be researched now if the saved resources count
>
> then:
>
> - free the saved food
> - free the saved gold
> - save 0 percent of the food that comes in
> - save 0 percent of the gold that comes in
> - research `ri-elite-eagle-warrior`
>
> Already defined in my file: `unit-goal`.

**Vitruvius:** ```per
(defrule
	(or
		(or
			(unit-type-count eagle-warrior-line > 11)
			(and
				(not (civ-selected aztec))
				(current-age-time >= 300)
			)
		)
		(goal unit-goal eagle-warrior)
	)
	(can-research-with-escrow ri-elite-eagle-warrior)
=>
	(release-escrow food)
	(release-escrow gold)
	(set-escrow-percentage food 0)
	(set-escrow-percentage gold 0)
	(research ri-elite-eagle-warrior)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1355

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(goal POSITION POCKET)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 36)
> 	(set-strategic-number sn-wood-gatherer-percentage 51)
> 	(set-strategic-number sn-gold-gatherer-percentage 13)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(goal POSITION POCKET)
=>
	(set-strategic-number sn-food-gatherer-percentage 36)
	(set-strategic-number sn-wood-gatherer-percentage 51)
	(set-strategic-number sn-gold-gatherer-percentage 13)
)
```

I have read it, not run it.

---

### 1356

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `unit-goal` is `my-unique-unit-line`
> - `my-unique-unit-line` can be trained now
> - at least one of these:
>   - all of these:
>     - I have fewer than 5 of `my-unique-unit-line`, those in training included
>     - I play `byzantine`
>   - I play `gothic`
> - I have fewer than 12 of `my-unique-unit-line`, those in training included
> - I am in the Castle Age
>
> then:
>
> - train `my-unique-unit-line`
>
> Already defined in my file: `unit-goal`.

**Vitruvius:** ```per
(defrule
	(goal unit-goal my-unique-unit-line)
	(can-train my-unique-unit-line)
	(or
		(and
			(unit-type-count-total my-unique-unit-line < 5)
			(civ-selected byzantine)
		)
		(civ-selected gothic)
	)
	(unit-type-count-total my-unique-unit-line < 12)
	(current-age == castle-age)
=>
	(train my-unique-unit-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1357

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal g-train-spear gv-yes)
> 	(goal g-time-to-train gv-ttt-spear)
> 	(can-train spearman-line)
> =>
> 	(train spearman-line)
> 	(set-goal g-time-to-train gv-ttt-sword)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `g-train-spear` is `gv-yes`
- the goal `g-time-to-train` is `gv-ttt-spear`
- `spearman-line` can be trained now

then:

- train `spearman-line`
- set the goal `g-time-to-train` to `gv-ttt-sword`

`g-train-spear`, `gv-yes`, `g-time-to-train`, `gv-ttt-spear`, `gv-ttt-sword`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1358

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal gl-strategy-control MEN-AT-ARMS)
> 	(current-age == feudal-age)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 48)
> 	(set-strategic-number sn-wood-gatherer-percentage 37)
> 	(set-strategic-number sn-gold-gatherer-percentage 15)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-strategy-control MEN-AT-ARMS)
	(current-age == feudal-age)
=>
	(set-strategic-number sn-food-gatherer-percentage 48)
	(set-strategic-number sn-wood-gatherer-percentage 37)
	(set-strategic-number sn-gold-gatherer-percentage 15)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1359

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the map is `arabia`
>
> then:
>
> - set the goal `gl-strategy-aggressiveness-level` to `HIGH`
> - set the goal `gl-strategy-type` to `controlled-flush`
> - set the goal `gl-strategy` to `trush`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-strategy-aggressiveness-level`, `HIGH`, `gl-strategy-type`, `controlled-flush`, `gl-strategy`, `trush`.

**Vitruvius:** ```per
(defrule
	(map-type arabia)
=>
	(set-goal gl-strategy-aggressiveness-level HIGH)
	(set-goal gl-strategy-type controlled-flush)
	(set-goal gl-strategy trush)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1360

> **They ask:** My AI script will not load since I added this rule. It should ask whether the game has lasted more than 300 seconds (5 minutes).
>
> ```per
> (defrule
> 	(game-time 300)
> =>
> 	(up-jump-rule 20)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 300)`.

```per
(defrule
	(game-time > 300)
=>
	(up-jump-rule 20)
)
```

I have read it, not run it.

---

### 1361

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-current-age` is `gv-castle`
> - I have more than 2 of `town-center`, those under construction included
> - I have exactly 0 of `monastery`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 42
> - set the strategic number `sn-wood-gatherer-percentage` to 48
> - set the strategic number `sn-gold-gatherer-percentage` to 10
>
> Already defined in my file: `gl-current-age`, `gv-castle`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-castle)
	(building-type-count-total town-center > 2)
	(building-type-count-total monastery == 0)
=>
	(set-strategic-number sn-food-gatherer-percentage 42)
	(set-strategic-number sn-wood-gatherer-percentage 48)
	(set-strategic-number sn-gold-gatherer-percentage 10)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1362

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(goal gl-current-age gv-castle)
> 	(civilian-population > 70)
> 	(building-type-count-total town-center > 2)
> 	(building-type-count-total monastery > 0)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 46)
> 	(set-strategic-number sn-wood-gatherer-percentage 25)
> 	(set-strategic-number sn-gold-gatherer-percentage 29)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is `gv-castle`
- I have more than 70 civilians
- I have more than 2 of `town-center`, those under construction included
- I have more than 0 of `monastery`, those under construction included

then:

- set the strategic number `sn-food-gatherer-percentage` to 46
- set the strategic number `sn-wood-gatherer-percentage` to 25
- set the strategic number `sn-gold-gatherer-percentage` to 29

`gl-current-age`, `gv-castle`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1363

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(up-compare-goal gl-current-age <= gv-castle)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 42)
> 	(set-strategic-number sn-wood-gatherer-percentage 34)
> 	(set-strategic-number sn-gold-gatherer-percentage 24)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(up-compare-goal gl-current-age <= gv-castle)
=>
	(set-strategic-number sn-food-gatherer-percentage 42)
	(set-strategic-number sn-wood-gatherer-percentage 34)
	(set-strategic-number sn-gold-gatherer-percentage 24)
	(set-strategic-number sn-stone-gatherer-percentage 0)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1364

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I am in the Feudal Age
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 55
> - set the strategic number `sn-wood-gatherer-percentage` to 35
> - set the strategic number `sn-gold-gatherer-percentage` to 10
> - set the strategic number `sn-stone-gatherer-percentage` to 0

**Vitruvius:** ```per
(defrule
	(current-age == feudal-age)
=>
	(set-strategic-number sn-food-gatherer-percentage 55)
	(set-strategic-number sn-wood-gatherer-percentage 35)
	(set-strategic-number sn-gold-gatherer-percentage 10)
	(set-strategic-number sn-stone-gatherer-percentage 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1365

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(population-cap < 70)
> 	(up-compare-const gv-maximum-age == imperial-age)
> 	(strategic-number sn-minimum_water-body-size-for-dock <= mixed-map-style)
> 	(starting-age > castle-age)
> =>
> 	(set-goal gl-strategy fi-monk-rush)
> 	(set-goal gl-strategy-aggressiveness-level VERY-LOW)
> 	(set-goal gl-strategy-type FI2)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(population-cap < 70)
	(up-compare-const gv-maximum-age == imperial-age)
	(strategic-number sn-minimum-water-body-size-for-dock <= mixed-map-style)
	(starting-age > castle-age)
=>
	(set-goal gl-strategy fi-monk-rush)
	(set-goal gl-strategy-aggressiveness-level VERY-LOW)
	(set-goal gl-strategy-type FI2)
)
```

I have read it, not run it.

---

### 1366

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the game has lasted less than 900 seconds (15 minutes)
> - the strategic number `sn-minimum-water-body-size-for-dock` is at least `islands-map-landing-style`
>
> then:
>
> - skip the next 4 rules of the file
>
> Already defined in my file: `islands-map-landing-style`.

**Vitruvius:** ```per
(defrule
	(game-time < 900)
	(strategic-number sn-minimum-water-body-size-for-dock >= islands-map-landing-style)
=>
	(up-jump-rule 4)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1367

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(building-type-count-total siege-workshop < 1)
> 	(can-build siege-workshop)
> =>
> 	(build siege-workshop)
> 	(set-strategic-number sn-maximum-town-size 2)
> )
> ```

**Vitruvius:** When all of this is true:

- I have fewer than 1 of `siege-workshop`, those under construction included
- `siege-workshop` can be built now

then:

- build `siege-workshop`
- set the strategic number `sn-maximum-town-size` to 2

---

### 1368

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(or
> 		(current-age >= feudal-age)
> 		(strategic-number sn-camp-max-distance == 45)
> 	)
> 	(dropsite-min-distance wood > 5)
> 	(can-build lumber-camp)
> =>
> 	(build lumber-camp)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(or
		(current-age >= feudal-age)
		(strategic-number sn-camp-max-distance == 45)
	)
	(dropsite-min-distance wood > 5)
	(can-build lumber-camp)
=>
	(build lumber-camp)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1369

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-advanced-cavalry` is `heavy-knights`
> - at least one of these:
>   - the goal `gl-enemy-spearman-count` is above 15
>   - at least one of these:
>     - the focus player has more than 4 of `teutonic-knight-line`, as far as I have seen
>     - the goal `gl-enemy-camelry-count` is above 6
> - the goal `gl-current-age` is at least `gv-castle`
>
> then:
>
> - set the goal `gl-advanced-archery` to `hun-CAs`
>
> Already defined in my file: `gl-unit-selection-block`, `gl-advanced-cavalry`, `heavy-knights`, `gl-enemy-spearman-count`, `gl-enemy-camelry-count`, `gl-current-age`, `gv-castle`, `gl-advanced-archery`, `hun-CAs`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-advanced-cavalry heavy-knights)
	(or
		(up-compare-goal gl-enemy-spearman-count > 15)
		(or
			(players-unit-type-count focus-player teutonic-knight-line > 4)
			(up-compare-goal gl-enemy-camelry-count > 6)
		)
	)
	(up-compare-goal gl-current-age >= gv-castle)
=>
	(set-goal gl-advanced-archery hun-CAs)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1370

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(players-unit-type-count focus-player teutonic-knight-line > 6)
> 	(up-compare-goal gl-enemy-heavy-cavalry-count < 5)
> 	(set-goal CASTLE 0)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(players-unit-type-count focus-player teutonic-knight-line > 6)
	(up-compare-goal gl-enemy-heavy-cavalry-count < 5)
=>
	(set-goal CASTLE 0)
)
```

I have read it, not run it.

---

### 1371

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I have more than 12 warships
> - the goal `MILITARY` is at least 1
> - the focus player has fewer than 3 of `galley-line`, as far as I have seen
> - the goal `gl-enemy-fire-ship-count` is below 2
> - the focus player has fewer than 2 of `longboat-line`, as far as I have seen
> - the focus player has fewer than 1 of `turtle-ship-line`, as far as I have seen
>
> then:
>
> - set the goal `gl-strategy-control` to `GET-AGE-UP`
>
> Already defined in my file: `MILITARY`, `gl-enemy-fire-ship-count`, `gl-strategy-control`, `GET-AGE-UP`.

**Vitruvius:** ```per
(defrule
	(warboat-count > 12)
	(up-compare-goal MILITARY >= 1)
	(players-unit-type-count focus-player galley-line < 3)
	(up-compare-goal gl-enemy-fire-ship-count < 2)
	(players-unit-type-count focus-player longboat-line < 2)
	(players-unit-type-count focus-player turtle-ship-line < 1)
=>
	(set-goal gl-strategy-control GET-AGE-UP)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1372

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-advanced-cavalry heavy-knights)
> 	(goal gl-advanced-archery hun-CAs)
> 	(up-compare-goal gl-enemy-spearman-count < 25)
> 	(players-unit-type-count focus-player teutonic-knight-line < 11)
> 	(players-unit-type-count target-player teutonic-knight-line < 11)
> 	(up-compare-goal gl-enemy-camelry-count < 16)
> 	(up-compare-goal gl-current-age >= gv-castle)
> =>
> 	(set-goal gl-advanced-archery light-CAs)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-unit-selection-block` is not 1
- the goal `gl-advanced-cavalry` is `heavy-knights`
- the goal `gl-advanced-archery` is `hun-CAs`
- the goal `gl-enemy-spearman-count` is below 25
- the focus player has fewer than 11 of `teutonic-knight-line`, as far as I have seen
- the target player has fewer than 11 of `teutonic-knight-line`, as far as I have seen
- the goal `gl-enemy-camelry-count` is below 16
- the goal `gl-current-age` is at least `gv-castle`

then:

- set the goal `gl-advanced-archery` to `light-CAs`

`gl-unit-selection-block`, `gl-advanced-cavalry`, `heavy-knights`, `gl-advanced-archery`, `hun-CAs`, `gl-enemy-spearman-count` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1373

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(goal unit-goal cavalry-archer)
> 	(unit-type-count villager > 95)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 36)
> 	(set-strategic-number sn-wood-gatherer-percentage 32)
> 	(set-strategic-number sn-gold-gatherer-percentage 29)
> 	(set-strategic-number sn-stone-gatherer-percentage 2)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(goal unit-goal cavalry-archer)
	(unit-type-count villager > 95)
=>
	(set-strategic-number sn-food-gatherer-percentage 36)
	(set-strategic-number sn-wood-gatherer-percentage 32)
	(set-strategic-number sn-gold-gatherer-percentage 29)
	(set-strategic-number sn-stone-gatherer-percentage 2)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1374

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-strategy` is `war-galley-rush`
> - the goal `gl-current-age` is at least `gv-dark-up`
> - the strategic number `sn-minimum-water-body-size-for-dock` is at least `islands-map-water-style`
>
> then:
>
> - set the goal `DOCK` to 3
>
> Already defined in my file: `gl-strategy`, `war-galley-rush`, `gl-current-age`, `gv-dark-up`, `islands-map-water-style`, `DOCK`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy war-galley-rush)
	(up-compare-goal gl-current-age >= gv-dark-up)
	(strategic-number sn-minimum-water-body-size-for-dock >= islands-map-water-style)
=>
	(set-goal DOCK 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1375

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(taunt-detected any-computer 222)
> =>
> 	(acknowledge-taunt every-computer 222)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(taunt-detected any-computer 222)
=>
	(acknowledge-taunt every-computer 222)
)
```

I have read it, not run it.

---

### 1376

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have more than 2 finished `castle`
> - at least one of these:
>   - the goal `unit-goal` is `militiaman-line`
>   - the goal `control-goal` is `militiaman-line`
>
> then:
>
> - set the goal `unit-goal` to `my-unique-unit-line`
> - set the goal `control-goal` to `militiaman-line`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `unit-goal`, `control-goal`.

**Vitruvius:** ```per
(defrule
	(building-type-count castle > 2)
	(or
		(goal unit-goal militiaman-line)
		(goal control-goal militiaman-line)
	)
=>
	(set-goal unit-goal my-unique-unit-line)
	(set-goal control-goal militiaman-line)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1377

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(current-age >= feudal-age)
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> 	(or
> 		(and
> 			(goal strategy-goal flush)
> 			(game-time > 1200)
> 		)
> 		(current-age == castle-age)
> 	)
> =>
> 	(set-strategic-number sn-dock-training-filter 2)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Feudal Age or later
- the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
- at least one of these:
  - all of these:
    - the goal `strategy-goal` is `flush`
    - the game has lasted more than 1200 seconds (20 minutes)
  - I am in the Castle Age

then:

- set the strategic number `sn-dock-training-filter` to 2
- switch this rule off, so that it works only once

`water-islands`, `strategy-goal`, `flush`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1378

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(or
> 		(current-age > feudal-age)
> 		(goal g-age-status gv-advancing-to-castle)
> 	)
> 	(can-research ri-stone-mining)
> =>
> 	(research ri-stone-mining)
> 	(chat-to-allies "Researching stone mining.")
> )
> ```

**Vitruvius:** ```per
(defrule
	(or
		(current-age > feudal-age)
		(goal g-age-status gv-advancing-to-castle)
	)
	(can-research ri-stone-mining)
=>
	(research ri-stone-mining)
	(chat-to-allies "Researching stone mining.")
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1379

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-strategy` is `war-galley-rush`
> - the goal `gl-current-age` is at least `gv-feudal-up`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 17
> - set the strategic number `sn-wood-gatherer-percentage` to 67
> - set the strategic number `sn-gold-gatherer-percentage` to 16
> - set the goal `gl-islands-style` to `YES`
>
> Already defined in my file: `gl-strategy`, `war-galley-rush`, `gl-current-age`, `gv-feudal-up`, `gl-islands-style`, `YES`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy war-galley-rush)
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(set-strategic-number sn-food-gatherer-percentage 17)
	(set-strategic-number sn-wood-gatherer-percentage 67)
	(set-strategic-number sn-gold-gatherer-percentage 16)
	(set-goal gl-islands-style YES)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1380

> **They ask:** Find the mistake in this rule, please. It should ask whether the game has lasted more than 360 seconds (6 minutes).
>
> ```per
> (defrule
> 	(or
> 		(unit-type-count fishing-ship > 1)
> 		(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
> 	)
> 	(game-time 360)
> 	(or
> 		(goal dark-build-order-goal 1)
> 		(goal dark-build-order-goal 3)
> 	)
> =>
> 	(set-goal dark-build-order-goal 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 360)`.

```per
(defrule
	(or
		(unit-type-count fishing-ship > 1)
		(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
	)
	(game-time > 360)
	(or
		(goal dark-build-order-goal 1)
		(goal dark-build-order-goal 3)
	)
=>
	(set-goal dark-build-order-goal 0)
	(disable-self)
)
```

I have read it, not run it.

---

### 1381

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - at least one of these:
>   - the goal `unit-goal` is `my-unique-unit-line`
>   - the goal `unit-goal` is `wonder`
> - I have more than 0 of `blacksmith`, those under construction included
> - I have exactly 1 of `mining-camp`, those under construction included
> - the nearest stone lies more than 3 tiles from a drop site
> - `mining-camp` can be built now
>
> then:
>
> - build `mining-camp`
>
> Already defined in my file: `unit-goal`.

**Vitruvius:** ```per
(defrule
	(or
		(goal unit-goal my-unique-unit-line)
		(goal unit-goal wonder)
	)
	(building-type-count-total blacksmith > 0)
	(building-type-count-total mining-camp == 1)
	(dropsite-min-distance stone > 3)
	(can-build mining-camp)
=>
	(build mining-camp)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1382

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(food-amount < 800)
> 	(research-available castle-age)
> 	(gold-amount > 330)
> 	(can-buy-commodity food)
> =>
> 	(buy-commodity food)
> 	(chat-local-to-self "3 buy food for age up")
> )
> ```

**Vitruvius:** When all of this is true:

- I have less than 800 food
- `castle-age` is open to my civilization and its requirements are met
- I have more than 330 gold
- the market will sell me a lot of food

then:

- buy a lot of food
- write "3 buy food for age up" on my own screen only

---

### 1383

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(goal gl-strategy heavy-krush)
> 	(civ-selected saracen)
> 	(nand
> 		(goal TC 1)
> 		(stone-amount < 300)
> 	)
> 	(can-sell-commodity stone)
> =>
> 	(sell-commodity stone)
> 	(sell-commodity stone)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(goal gl-strategy heavy-krush)
	(civ-selected saracen)
	(nand
		(goal TC 1)
		(stone-amount < 300)
	)
	(can-sell-commodity stone)
=>
	(sell-commodity stone)
	(sell-commodity stone)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1384

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I have more than 2 of `archery-range`, those under construction included
> - the goal `gl-current-age` is at least `gv-feudal-up`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 40
> - set the strategic number `sn-wood-gatherer-percentage` to 34
> - set the strategic number `sn-gold-gatherer-percentage` to 26
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`.

**Vitruvius:** ```per
(defrule
	(building-type-count-total archery-range > 2)
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(set-strategic-number sn-food-gatherer-percentage 40)
	(set-strategic-number sn-wood-gatherer-percentage 34)
	(set-strategic-number sn-gold-gatherer-percentage 26)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1385

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(or
> 		(research-completed my-unique-unit-upgrade)
> 		(research-completed ri-champion)
> 	)
> 	(research-completed ri-halberdier)
> 	(unit-type-count villager > 20)
> 	(set-strategic-number sn-food-gatherer-percentage 36)
> 	(set-strategic-number sn-wood-gatherer-percentage 40)
> 	(set-strategic-number sn-gold-gatherer-percentage 20)
> 	(set-strategic-number sn-stone-gatherer-percentage 4)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(or
		(research-completed my-unique-unit-upgrade)
		(research-completed ri-champion)
	)
	(research-completed ri-halberdier)
	(unit-type-count villager > 20)
=>
	(set-strategic-number sn-food-gatherer-percentage 36)
	(set-strategic-number sn-wood-gatherer-percentage 40)
	(set-strategic-number sn-gold-gatherer-percentage 20)
	(set-strategic-number sn-stone-gatherer-percentage 4)
)
```

I have read it, not run it.

---

### 1386

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `CASTLE` is not 0
> - the focus player plays `korean`
> - the goal `gl-enemy-archery-count` is above 14
> - the goal `gl-enemy-cavalry-count` is below 8
> - the goal `gl-enemy-infantry-count` is at most 8
> - the goal `gl-enemy-eew-count` is at most 5
>
> then:
>
> - set the goal `CASTLE` to 2
>
> Already defined in my file: `CASTLE`, `gl-enemy-archery-count`, `gl-enemy-cavalry-count`, `gl-enemy-infantry-count`, `gl-enemy-eew-count`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal CASTLE != 0)
	(players-civ focus-player korean)
	(up-compare-goal gl-enemy-archery-count > 14)
	(up-compare-goal gl-enemy-cavalry-count < 8)
	(up-compare-goal gl-enemy-infantry-count <= 8)
	(up-compare-goal gl-enemy-eew-count <= 5)
=>
	(set-goal CASTLE 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1387

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal g-resign gv-yes)
> 	(players-population any-ally > 10)
> =>
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(release-escrow stone)
> 	(tribute-to-player this-any-ally wood 100000)
> 	(tribute-to-player this-any-ally food 100000)
> 	(tribute-to-player this-any-ally gold 100000)
> 	(tribute-to-player this-any-ally stone 100000)
> 	(chat-to-allies "Take my resources, I have been defeated.")
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `g-resign` is `gv-yes`
- some ally has a population of more than 10

then:

- free the saved wood
- free the saved food
- free the saved gold
- free the saved stone
- send 100000 wood to the ally just found
- send 100000 food to the ally just found
- send 100000 gold to the ally just found
- send 100000 stone to the ally just found
- say "Take my resources, I have been defeated." to the allies
- switch this rule off, so that it works only once

`g-resign`, `gv-yes`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1388

> **They ask:** Change one thing: it should ask whether the game has lasted less than 110 seconds (1 minute 50).
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
> 	(goal nr-map-goal 1)
> 	(random-number <= 40)
> 	(game-time > 13)
> 	(game-time < 60)
> =>
> 	(set-goal unit-goal knight)
> 	(set-goal control-goal 0)
> 	(set-goal ranged-unit-type-goal scorpion)
> 	(set-goal strategy-goal boom)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
	(goal nr-map-goal 1)
	(random-number <= 40)
	(game-time > 13)
	(game-time < 110)
=>
	(set-goal unit-goal knight)
	(set-goal control-goal 0)
	(set-goal ranged-unit-type-goal scorpion)
	(set-goal strategy-goal boom)
	(disable-self)
)
```

The condition was "the game has lasted less than 60 seconds (1 minute)". Only its number has changed, from 60 to 110.

---

### 1389

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - at least one of these:
>   - the timer `t-gather-idle-soldiers` has run out
>   - the goal `g-train-skirm` is `gv-yes`
> - at least one of these:
>   - my town is under attack
>   - the goal `g-train-skirm` is `gv-yes`
> - `ri-ballistics` can be researched now
>
> then:
>
> - research `ri-ballistics`
> - say "Researching ballistics." to the allies
>
> Already defined in my file: `t-gather-idle-soldiers`, `g-train-skirm`, `gv-yes`.

**Vitruvius:** ```per
(defrule
	(or
		(timer-triggered t-gather-idle-soldiers)
		(goal g-train-skirm gv-yes)
	)
	(or
		(town-under-attack)
		(goal g-train-skirm gv-yes)
	)
	(can-research ri-ballistics)
=>
	(research ri-ballistics)
	(chat-to-allies "Researching ballistics.")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1390

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(or
> 		(and
> 			(goal gl-drush-reaction 0)
> 			(goal gl-remote-last 0)
> 		)
> 		(up-compare-goal gl-drush-waypoint >= 3)
> 	)
> 	(set-goal gl-drush-reaction 2)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(or
		(and
			(goal gl-drush-reaction 0)
			(goal gl-remote-last 0)
		)
		(up-compare-goal gl-drush-waypoint >= 3)
	)
=>
	(set-goal gl-drush-reaction 2)
)
```

I have read it, not run it.

---

### 1391

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `increase-town-size-goal` is 0
> - I have fewer than 2 of `stable`, those under construction included
> - I have more than 0 of `blacksmith`, those under construction included
> - the goal `strategy-goal` is not `boom`
> - at least one of these:
>   - not all of these together:
>     - the goal `strategy-goal` is `flush`
>     - I have fewer than 3 of `town-center`, those under construction included
>   - I have fewer than 1 of `stable`, those under construction included
> - the goal `unit-goal` is `knight`
> - I have at least 175 wood
>
> then:
>
> - set the goal `increase-town-size-goal` to `stable`
> - start the timer `increase-town-size-timer` with 3 seconds
>
> Already defined in my file: `increase-town-size-goal`, `strategy-goal`, `boom`, `flush`, `unit-goal`, `increase-town-size-timer`.

**Vitruvius:** ```per
(defrule
	(goal increase-town-size-goal 0)
	(building-type-count-total stable < 2)
	(building-type-count-total blacksmith > 0)
	(up-compare-goal strategy-goal != boom)
	(or
		(nand
			(goal strategy-goal flush)
			(building-type-count-total town-center < 3)
		)
		(building-type-count-total stable < 1)
	)
	(goal unit-goal knight)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal stable)
	(enable-timer increase-town-size-timer 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1392

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(goal g-enable-auto-resource-distribution gv-yes)
> 	(current-age == dark-age)
> 	(unit-type-count villager < 10)
> 	(or
> 		(or
> 			(strategic-number sn-food-gatherer-percentage != 50)
> 			(strategic-number sn-wood-gatherer-percentage != 0)
> 		)
> 		(or
> 			(strategic-number sn-gold-gatherer-percentage != 0)
> 			(strategic-number sn-stone-gatherer-percentage != 0)
> 		)
> 	)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 50)
> 	(set-strategic-number sn-wood-gatherer-percentage 0)
> 	(set-strategic-number sn-gold-gatherer-percentage 0)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> 	(chat-local-to-self "Set gatherer distribution: 50 0 0 0")
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `g-enable-auto-resource-distribution` is `gv-yes`
- I am in the Dark Age
- I have fewer than 10 of `villager` alive
- at least one of these:
  - at least one of these:
    - the strategic number `sn-food-gatherer-percentage` is not 50
    - the strategic number `sn-wood-gatherer-percentage` is not 0
  - at least one of these:
    - the strategic number `sn-gold-gatherer-percentage` is not 0
    - the strategic number `sn-stone-gatherer-percentage` is not 0

then:

- set the strategic number `sn-food-gatherer-percentage` to 50
- set the strategic number `sn-wood-gatherer-percentage` to 0
- set the strategic number `sn-gold-gatherer-percentage` to 0
- set the strategic number `sn-stone-gatherer-percentage` to 0
- write "Set gatherer distribution: 50 0 0 0" on my own screen only

`g-enable-auto-resource-distribution`, `gv-yes`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1393

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I am in the Castle Age
>
> then:
>
> - set the strategic number `sn-maximum-fish-boat-drop-distance` to 0
> - set the strategic number `sn-maximum-town-size` to 12
> - set the strategic number `sn-maximum-hunt-drop-distance` to 1
> - set the strategic number `sn-maximum-gold-drop-distance` to 6
> - set the strategic number `sn-maximum-stone-drop-distance` to 6
> - set the strategic number `sn-maximum-food-drop-distance` to 6
> - set the strategic number `sn-wood-dropsite-distance` to 15
> - set the strategic number `sn-camp-max-distance` to 40
> - write "Max camp distance 35 (Castle age reached)" on my own screen only
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(current-age == castle-age)
=>
	(set-strategic-number sn-maximum-fish-boat-drop-distance 0)
	(set-strategic-number sn-maximum-town-size 12)
	(set-strategic-number sn-maximum-hunt-drop-distance 1)
	(set-strategic-number sn-maximum-gold-drop-distance 6)
	(set-strategic-number sn-maximum-stone-drop-distance 6)
	(set-strategic-number sn-maximum-food-drop-distance 6)
	(set-strategic-number sn-wood-dropsite-distance 15)
	(set-strategic-number sn-camp-max-distance 40)
	(chat-local-to-self "Max camp distance 35 (Castle age reached)")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1394

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `combi` is 1
> - the goal `blacksmith-techs` is 1
> - `ri-forging` can be researched now if the saved resources count
>
> then:
>
> - free the saved wood
> - free the saved food
> - free the saved gold
> - free the saved stone
> - research `ri-forging`
> - write "research forging" on my own screen only
>
> Already defined in my file: `combi`, `blacksmith-techs`.

**Vitruvius:** ```per
(defrule
	(goal combi 1)
	(goal blacksmith-techs 1)
	(can-research-with-escrow ri-forging)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-forging)
	(chat-local-to-self "research forging")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1395

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(players-civ any-enemy gothic)
> 	(or
> 		(and
> 			(current-age-time > 700)
> 			(up-compare-goal gl-enemy-huskarl-count > 0)
> 		)
> 		(up-compare-goal gl-current-age >= gv-castle-up)
> 	)
> 	(set-goal gl-advanced-infantry heavy-swordsmen)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(players-civ any-enemy gothic)
	(or
		(and
			(current-age-time > 700)
			(up-compare-goal gl-enemy-huskarl-count > 0)
		)
		(up-compare-goal gl-current-age >= gv-castle-up)
	)
=>
	(set-goal gl-advanced-infantry heavy-swordsmen)
)
```

I have read it, not run it.

---

### 1396

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I am in the Imperial Age
> - I have fewer than 8 of `stable`, those under construction included
> - I have more than 0 of `castle`, those under construction included
> - `stable` can be built now
>
> then:
>
> - build `stable`
> - write "Building: Stable (8x)" on my own screen only

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
	(building-type-count-total stable < 8)
	(building-type-count-total castle > 0)
	(can-build stable)
=>
	(build stable)
	(chat-local-to-self "Building: Stable (8x)")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1397

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(nand
> 		(goal gl-DRUSH YES)
> 		(not (goal gl-DRUSH-CONTROL DRUSH-OVER))
> 	)
> 	(players-building-count any-enemy > 0)
> =>
> 	(set-strategic-number sn-group-form-distance 29)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- not all of these together:
  - the goal `gl-DRUSH` is `YES`
  - this is not so:
    - the goal `gl-DRUSH-CONTROL` is `DRUSH-OVER`
- some enemy has more than 0 buildings

then:

- set the strategic number `sn-group-form-distance` to 29
- switch this rule off, so that it works only once

`gl-DRUSH`, `YES`, `gl-DRUSH-CONTROL`, `DRUSH-OVER`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1398

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-farm-function` is above 0
>
> then:
>
> - skip the next 26 rules of the file
>
> Already defined in my file: `gl-farm-function`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-farm-function > 0)
=>
	(up-jump-rule 26)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1399

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-wonder-placement-at-back` is above 0
>
> then:
>
> - take 1 from the goal `gl-wonder-placement-at-back`
>
> Already defined in my file: `gl-wonder-placement-at-back`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-wonder-placement-at-back > 0)
=>
	(up-modify-goal gl-wonder-placement-at-back c:- 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1400

> **They ask:** Find the mistake in this rule, please. It should ask whether I have exactly 0 of `stable`, those under construction included.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
> 	(not (can-build dock))
> 	(building-type-count-total stable 0)
> 	(can-build stable)
> =>
> 	(build stable)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total stable == 0)`.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
	(not (can-build dock))
	(building-type-count-total stable == 0)
	(can-build stable)
=>
	(build stable)
)
```

I have read it, not run it.

---

### 1401

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - `ri-wheel-barrow` can be researched now
> - at least one of these:
>   - the goal `g-multiple-town-centers` is `gv-yes`
>   - I am in the Imperial Age
>
> then:
>
> - research `ri-wheel-barrow`
>
> Already defined in my file: `g-multiple-town-centers`, `gv-yes`.

**Vitruvius:** ```per
(defrule
	(can-research ri-wheel-barrow)
	(or
		(goal g-multiple-town-centers gv-yes)
		(current-age == imperial-age)
	)
=>
	(research ri-wheel-barrow)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1402

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age != gv-castle-up)
> 	(building-type-count-total blacksmith > 0)
> =>
> 	(up-jump-rule 5)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is not `gv-castle-up`
- I have more than 0 of `blacksmith`, those under construction included

then:

- skip the next 5 rules of the file

`gl-current-age`, `gv-castle-up`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1403

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(or
> 		(building-type-count-total town-center > 1)
> 		(game-time > 1620)
> 	)
> 	(building-type-count-total mining-camp < 3)
> 	(resource-found gold)
> 	(can-build mining-camp)
> =>
> 	(set-strategic-number sn-allow-adjacent-dropsites 0)
> 	(set-strategic-number sn-camp-max-distance 32)
> 	(build mining-camp)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(or
		(building-type-count-total town-center > 1)
		(game-time > 1620)
	)
	(building-type-count-total mining-camp < 3)
	(resource-found gold)
	(can-build mining-camp)
=>
	(set-strategic-number sn-allow-adjacent-dropsites 0)
	(set-strategic-number sn-camp-max-distance 32)
	(build mining-camp)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1404

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - the strategic number `sn-maximum-town-size` is at least 40
>   - at least one of these:
>     - all of these:
>       - the timer `under-attack-timer` has run out
>       - the goal `under-attack-goal` is 3
>     - all of these:
>       - this is not so:
>         - my town is under attack
>       - the goal `under-attack-goal` is 2
>
> then:
>
> - stop the timer `under-attack-timer`
> - set the goal `under-attack-goal` to 0
>
> Already defined in my file: `under-attack-timer`, `under-attack-goal`.

**Vitruvius:** ```per
(defrule
	(or
		(strategic-number sn-maximum-town-size >= 40)
		(or
			(and
				(timer-triggered under-attack-timer)
				(goal under-attack-goal 3)
			)
			(and
				(not (town-under-attack))
				(goal under-attack-goal 2)
			)
		)
	)
=>
	(disable-timer under-attack-timer)
	(set-goal under-attack-goal 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1405

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(nor
> 		(up-compare-const gv-meso-civ-enemy == 1)
> 		(players-civ focus-player gothic)
> 	)
> 	(goal CASTLE 12)
> 	(set-goal gl-advanced-infantry pikemen)
> 	(set-goal gl-advanced-archery scorpions)
> 	(set-goal CASTLE 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(nor
		(up-compare-const gv-meso-civ-enemy == 1)
		(players-civ focus-player gothic)
	)
	(goal CASTLE 12)
=>
	(set-goal gl-advanced-infantry pikemen)
	(set-goal gl-advanced-archery scorpions)
	(set-goal CASTLE 0)
	(disable-self)
)
```

I have read it, not run it.

---

### 1406

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-strategy` is `default`
> - at least one of these:
>   - the goal `CASTLE` is 0
>   - I have exactly 0 finished `castle`
> - the goal `gl-current-age` is at least `gv-feudal-up`
>
> then:
>
> - set the goal `gl-advanced-trash` to `YES`
>
> Already defined in my file: `gl-unit-selection-block`, `gl-strategy`, `default`, `CASTLE`, `gl-current-age`, `gv-feudal-up`, `gl-advanced-trash`, `YES`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(or
		(goal CASTLE 0)
		(building-type-count castle == 0)
	)
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(set-goal gl-advanced-trash YES)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1407

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(goal g-enable-auto-resource-distribution gv-yes)
> 	(current-age == castle-age)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 40)
> 	(set-strategic-number sn-wood-gatherer-percentage 40)
> 	(set-strategic-number sn-gold-gatherer-percentage 10)
> 	(set-strategic-number sn-stone-gatherer-percentage 10)
> 	(chat-local-to-self "Set gatherer distribution: 40 40 10 10")
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `g-enable-auto-resource-distribution` is `gv-yes`
- I am in the Castle Age

then:

- set the strategic number `sn-food-gatherer-percentage` to 40
- set the strategic number `sn-wood-gatherer-percentage` to 40
- set the strategic number `sn-gold-gatherer-percentage` to 10
- set the strategic number `sn-stone-gatherer-percentage` to 10
- write "Set gatherer distribution: 40 40 10 10" on my own screen only

`g-enable-auto-resource-distribution`, `gv-yes`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1408

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(building-type-count-total monastery < 1)
> 	(can-build monastery)
> =>
> 	(build monastery)
> 	(set-strategic-number sn-maximum-town-size 2)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(building-type-count-total monastery < 1)
	(can-build monastery)
=>
	(build monastery)
	(set-strategic-number sn-maximum-town-size 2)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1409

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-current-age` is at least `gv-castle-up`
> - `ri-heavy-cavalry-archer` is researched
> - the goal `gl-advanced-archery` is `heavy-archers`
>
> then:
>
> - set the goal `gl-advanced-archery` to `CAs`
>
> Already defined in my file: `gl-unit-selection-block`, `gl-current-age`, `gv-castle-up`, `gl-advanced-archery`, `heavy-archers`, `CAs`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(up-compare-goal gl-current-age >= gv-castle-up)
	(research-completed ri-heavy-cavalry-archer)
	(goal gl-advanced-archery heavy-archers)
=>
	(set-goal gl-advanced-archery CAs)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1410

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal gl-scout-movement-tiles -1)
> =>
> 	(set-goal gl-scout-movement-tiles 15)
> 	(set-strategic-number sn-home_exploration-time 480)
> 	(disable-self)
> )
> ```

**Vitruvius:** `sn-home_exploration-time` is not a strategic number. It is called `sn-home-exploration-time`.

```per
(defrule
	(goal gl-scout-movement-tiles -1)
=>
	(set-goal gl-scout-movement-tiles 15)
	(set-strategic-number sn-home-exploration-time 480)
	(disable-self)
)
```

I have read it, not run it.

---

### 1411

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the game has lasted more than 3000 seconds (50 minutes)
> - the goal `ranged-unit-type-goal` is `monk`
> - I have fewer than 6 of `trade-cart` alive
> - the nearest gold lies more than 10 tiles from a drop site
>
> then:
>
> - set the goal `ranged-unit-type-goal` to 0
>
> Already defined in my file: `ranged-unit-type-goal`.

**Vitruvius:** ```per
(defrule
	(game-time > 3000)
	(goal ranged-unit-type-goal monk)
	(unit-type-count trade-cart < 6)
	(dropsite-min-distance gold > 10)
=>
	(set-goal ranged-unit-type-goal 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1412

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(building-type-count-total town-center >= 3)
> 	(game-time > 1920)
> 	(or
> 		(game-time > 2100)
> 		(up-compare-goal gl-enemy-infantry-count > 3)
> 	)
> =>
> 	(set-strategic-number sn-stone-gatherer-percentage 8)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is at least `gv-castle`
- I have at least 3 of `town-center`, those under construction included
- the game has lasted more than 1920 seconds (32 minutes)
- at least one of these:
  - the game has lasted more than 2100 seconds (35 minutes)
  - the goal `gl-enemy-infantry-count` is above 3

then:

- set the strategic number `sn-stone-gatherer-percentage` to 8

`gl-current-age`, `gv-castle`, `gl-enemy-infantry-count`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1413

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(goal combi 1)
> 	(goal military-techs 1)
> 	(unit-type-count militiaman > 3)
> 	(can-research-with-escrow ri-man-at-arms)
> =>
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(release-escrow stone)
> 	(research ri-man-at-arms)
> 	(chat-local-to-self "research man-at-arms")
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(goal combi 1)
	(goal military-techs 1)
	(unit-type-count militiaman > 3)
	(can-research-with-escrow ri-man-at-arms)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-man-at-arms)
	(chat-local-to-self "research man-at-arms")
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1414

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
> - I am in the Dark Age
> - the random number is at least 60
> - the game has lasted more than 13 seconds
> - the game has lasted less than 60 seconds (1 minute)
> - the goal `nr-map-goal` is -1
>
> then:
>
> - set the goal `strategy-goal` to `flush`
> - set the goal `unit-goal` to `default-flush-unit`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `water-islands`, `nr-map-goal`, `strategy-goal`, `flush`, `unit-goal`, `default-flush-unit`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(current-age == dark-age)
	(random-number >= 60)
	(game-time > 13)
	(game-time < 60)
	(goal nr-map-goal -1)
=>
	(set-goal strategy-goal flush)
	(set-goal unit-goal default-flush-unit)
	(disable-self)
)
```

It works once and then switches itself off.

---

[Next page](rules_v1_21.md)
