# For the next class: real rules of real AIs, to read, write, change and mend, page 25 of 25

### 1694

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I am in the Feudal Age
> - this is not so:
>   - `castle-age` can be researched now
> - `villager` can be trained now
>
> then:
>
> - train `villager`

**Vitruvius:** ```per
(defrule
	(current-age == feudal-age)
	(not (can-research castle-age))
	(can-train villager)
=>
	(train villager)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1695

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I am in the Castle Age or later.
>
> ```per
> (defrule
> 	(current-age castle-age)
> 	(building-type-count-total town-center >= tc-level-three)
> 	(unit-type-count-total villager >= fifty-percent-pop)
> 	(can-afford-building university)
> 	(building-type-count-total university == 0)
> 	(goal increase-town-size-goal 0)
> =>
> 	(set-goal increase-town-size-goal university)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age >= castle-age)`.

```per
(defrule
	(current-age >= castle-age)
	(building-type-count-total town-center >= tc-level-three)
	(unit-type-count-total villager >= fifty-percent-pop)
	(can-afford-building university)
	(building-type-count-total university == 0)
	(goal increase-town-size-goal 0)
=>
	(set-goal increase-town-size-goal university)
	(enable-timer increase-town-size-timer 3)
)
```

I have read it, not run it.

---

### 1696

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have at least 20 of `cavalry-archer` alive
> - `ri-heavy-cavalry-archer` is researched
> - `ri-parthian-tactics` can be researched now
>
> then:
>
> - research `ri-parthian-tactics`

**Vitruvius:** ```per
(defrule
	(unit-type-count cavalry-archer >= 20)
	(research-completed ri-heavy-cavalry-archer)
	(can-research ri-parthian-tactics)
=>
	(research ri-parthian-tactics)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1697

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal gl-strategy grush)
> 	(game-time > 1030)
> 	(building-type-count-total lumber-camp == 2)
> 	(can-build lumber-camp)
> =>
> 	(build lumber-camp)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-strategy` is `grush`
- the game has lasted more than 1030 seconds (17 minutes 10)
- I have exactly 2 of `lumber-camp`, those under construction included
- `lumber-camp` can be built now

then:

- build `lumber-camp`

`gl-strategy`, `grush`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1698

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(or
> 		(up-compare-goal gl-enemy-cavalry-count > 1)
> 		(players-building-type-count focus-player stable > 0)
> 	)
> 	(unit-type-count-total spearman-line < 20)
> 	(nand
> 		(unit-type-count-total spearman-line > 5)
> 		(research-available ri-pikeman)
> 	)
> 	(can-train spearman-line)
> =>
> 	(train spearman-line)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(or
		(up-compare-goal gl-enemy-cavalry-count > 1)
		(players-building-type-count focus-player stable > 0)
	)
	(unit-type-count-total spearman-line < 20)
	(nand
		(unit-type-count-total spearman-line > 5)
		(research-available ri-pikeman)
	)
	(can-train spearman-line)
=>
	(train spearman-line)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1699

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game has lasted less than 3000 seconds (50 minutes)
> - the nearest wood lies less than 4 tiles from a drop site
> - the strategic number `sn-maximum-wood-drop-distance` is 19
>
> then:
>
> - set the strategic number `sn-maximum-wood-drop-distance` to 6

**Vitruvius:** ```per
(defrule
	(game-time < 3000)
	(dropsite-min-distance wood < 4)
	(strategic-number sn-maximum-wood-drop-distance == 19)
=>
	(set-strategic-number sn-maximum-wood-drop-distance 6)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1700

> **They ask:** My AI script will not load since I added this rule. It should ask whether the game has lasted more than 25 seconds.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> 	(or
> 		(and
> 			(goal nr-map-goal 1)
> 			(random-number <= 80)
> 		)
> 		(building-type-count wall-class > 0)
> 	)
> 	(game-time 25)
> 	(game-time < 60)
> =>
> 	(set-goal unit-goal scorpion)
> 	(set-goal control-goal 0)
> 	(set-goal ranged-unit-type-goal scorpion)
> 	(set-goal strategy-goal boom)
> 	(disable-self)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 25)`.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(or
		(and
			(goal nr-map-goal 1)
			(random-number <= 80)
		)
		(building-type-count wall-class > 0)
	)
	(game-time > 25)
	(game-time < 60)
=>
	(set-goal unit-goal scorpion)
	(set-goal control-goal 0)
	(set-goal ranged-unit-type-goal scorpion)
	(set-goal strategy-goal boom)
	(disable-self)
)
```

I have read it, not run it.

---

### 1701

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-anti-trush-time` is not -1
> - the game has lasted at least what stands in the goal `gl-anti-trush-time` seconds
>
> then:
>
> - set the goal `gl-anti-trush-time` to -1
>
> Already defined in my file: `gl-anti-trush-time`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-anti-trush-time != -1)
	(game-time g:>= gl-anti-trush-time)
=>
	(set-goal gl-anti-trush-time -1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1702

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(not (goal gl-strategy-control CHAMPS))
> 	(can-research-with-escrow my-unique-unit-upgrade)
> =>
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(set-escrow-percentage food 0)
> 	(set-escrow-percentage gold 0)
> 	(research my-unique-unit-upgrade)
> )
> ```

**Vitruvius:** When all of this is true:

- this is not so:
  - the goal `gl-strategy-control` is `CHAMPS`
- `my-unique-unit-upgrade` can be researched now if the saved resources count

then:

- free the saved food
- free the saved gold
- save 0 percent of the food that comes in
- save 0 percent of the gold that comes in
- research `my-unique-unit-upgrade`

`gl-strategy-control`, `CHAMPS`, `my-unique-unit-upgrade`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1703

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I am in the Imperial Age
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 30
> - set the strategic number `sn-wood-gatherer-percentage` to 30
> - set the strategic number `sn-gold-gatherer-percentage` to 20
> - set the strategic number `sn-stone-gatherer-percentage` to 20
> - write "Resources distribution: 30 30 20 20" on my own screen only
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
=>
	(set-strategic-number sn-food-gatherer-percentage 30)
	(set-strategic-number sn-wood-gatherer-percentage 30)
	(set-strategic-number sn-gold-gatherer-percentage 20)
	(set-strategic-number sn-stone-gatherer-percentage 20)
	(chat-local-to-self "Resources distribution: 30 30 20 20")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1704

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-enable-pikemen` is below 2
> - this is not so:
>   - I play `turkish`
>
> then:
>
> - skip the next 2 rules of the file
>
> Already defined in my file: `gl-enable-pikemen`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-enable-pikemen < 2)
	(not (civ-selected turkish))
=>
	(up-jump-rule 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1705

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(up-compare-goal gl-strategy != default)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(wood-amount < 200)
> 	(food-amount > 700)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 30)
> 	(set-strategic-number sn-wood-gatherer-percentage 70)
> 	(set-strategic-number sn-gold-gatherer-percentage 0)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(up-compare-goal gl-strategy != default)
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(wood-amount < 200)
	(food-amount > 700)
=>
	(set-strategic-number sn-food-gatherer-percentage 30)
	(set-strategic-number sn-wood-gatherer-percentage 70)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
)
```

I have read it, not run it.

---

### 1706

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I am in the Imperial Age
> - I have more than 20 of `monastery-class` alive
> - the goal `unit-goal` is `monk`
> - I have less than 200 wood
> - I have exactly 0 of `trebuchet-set`, those in training included
> - I have more than 0 finished `castle`
>
> then:
>
> - set the goal `save-wood-goal` to 1
>
> Already defined in my file: `unit-goal`, `save-wood-goal`.

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
	(unit-type-count monastery-class > 20)
	(goal unit-goal monk)
	(wood-amount < 200)
	(unit-type-count-total trebuchet-set == 0)
	(building-type-count castle > 0)
=>
	(set-goal save-wood-goal 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1707

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(goal g-train-spear gv-yes)
> 	(can-train spearman-line)
> =>
> 	(train spearman-line)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `g-train-spear` is `gv-yes`
- `spearman-line` can be trained now

then:

- train `spearman-line`

`g-train-spear`, `gv-yes`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1708

> **They ask:** Change one thing: it should ask whether the game has lasted more than 3600 seconds (60 minutes).
>
> ```per
> (defrule
> 	(game-time > 1800)
> 	(food-amount > 1500)
> 	(wood-amount > 1200)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 54)
> 	(set-strategic-number sn-wood-gatherer-percentage 24)
> 	(set-strategic-number sn-gold-gatherer-percentage 18)
> 	(set-strategic-number sn-stone-gatherer-percentage 4)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time > 3600)
	(food-amount > 1500)
	(wood-amount > 1200)
=>
	(set-strategic-number sn-food-gatherer-percentage 54)
	(set-strategic-number sn-wood-gatherer-percentage 24)
	(set-strategic-number sn-gold-gatherer-percentage 18)
	(set-strategic-number sn-stone-gatherer-percentage 4)
)
```

The condition was "the game has lasted more than 1800 seconds (30 minutes)". Only its number has changed, from 1800 to 3600.

---

### 1709

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - always
>
> then:
>
> - set the goal `g-age-status` to `gv-dark-age`
> - set the goal `g-tsa` to `gv-off`
> - start the timer `t-gather-idle-soldiers` with `tv-gather-idle-soldiers` seconds
> - switch this rule off, so that it works only once
>
> Already defined in my file: `g-age-status`, `gv-dark-age`, `g-tsa`, `gv-off`, `t-gather-idle-soldiers`, `tv-gather-idle-soldiers`.

**Vitruvius:** ```per
(defrule
	(true)
=>
	(set-goal g-age-status gv-dark-age)
	(set-goal g-tsa gv-off)
	(enable-timer t-gather-idle-soldiers tv-gather-idle-soldiers)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1710

> **They ask:** Find the mistake in this rule, please. It should ask whether I have more than 0 of `blacksmith`, those under construction included.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(goal strategy-goal flush)
> 	(building-type-count barracks > 0)
> 	(or
> 		(goal unit-goal archer)
> 		(goal unit-goal skirmisher)
> 	)
> 	(or
> 		(and
> 			(building-type-count-total blacksmith 0)
> 			(wood-amount >= 235)
> 		)
> 		(building-type-count-total archery-range < 2)
> 	)
> 	(building-type-count-total archery-range < 3)
> 	(wood-amount >= 175)
> =>
> 	(set-goal increase-town-size-goal archery-range)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total blacksmith > 0)`.

```per
(defrule
	(goal increase-town-size-goal 0)
	(goal strategy-goal flush)
	(building-type-count barracks > 0)
	(or
		(goal unit-goal archer)
		(goal unit-goal skirmisher)
	)
	(or
		(and
			(building-type-count-total blacksmith > 0)
			(wood-amount >= 235)
		)
		(building-type-count-total archery-range < 2)
	)
	(building-type-count-total archery-range < 3)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal archery-range)
	(enable-timer increase-town-size-timer 3)
)
```

I have read it, not run it.

---

### 1711

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - all of these:
>     - I have fewer than 10 of `spearman-line` alive
>     - the goal `escrow-purpose-goal` is `ri-halberdier`
>   - all of these:
>     - all of these:
>       - I have fewer than 10 of `infantry-class` alive
>       - I have fewer than 10 of `cavalry-class` alive
>     - the goal `escrow-purpose-goal` is `blacksmith`
>
> then:
>
> - free the saved food
> - free the saved gold
> - save 0 percent of the food that comes in
> - save 0 percent of the gold that comes in
> - set the goal `escrow-purpose-goal` to 0
>
> Already defined in my file: `escrow-purpose-goal`.

**Vitruvius:** ```per
(defrule
	(or
		(and
			(unit-type-count spearman-line < 10)
			(goal escrow-purpose-goal ri-halberdier)
		)
		(and
			(and
				(unit-type-count infantry-class < 10)
				(unit-type-count cavalry-class < 10)
			)
			(goal escrow-purpose-goal blacksmith)
		)
	)
=>
	(release-escrow food)
	(release-escrow gold)
	(set-escrow-percentage food 0)
	(set-escrow-percentage gold 0)
	(set-goal escrow-purpose-goal 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1712

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(goal gl-advanced-archery 0)
> 	(building-type-count castle == 0)
> 	(game-time > 1200)
> 	(goal gl-current-age gv-imperial)
> =>
> 	(set-goal gl-advanced-archery heavy-archers)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-unit-selection-block` is not 1
- the goal `gl-strategy` is `default`
- the goal `gl-advanced-archery` is 0
- I have exactly 0 finished `castle`
- the game has lasted more than 1200 seconds (20 minutes)
- the goal `gl-current-age` is `gv-imperial`

then:

- set the goal `gl-advanced-archery` to `heavy-archers`

`gl-unit-selection-block`, `gl-strategy`, `default`, `gl-advanced-archery`, `gl-current-age`, `gv-imperial` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1713

> **They ask:** Change one thing: it should ask whether I have less than 435 wood.
>
> ```per
> (defrule
> 	(current-age == castle-age)
> 	(strategic-number sn-minimum-water-body-size-for-dock >= water-mixed)
> 	(wood-amount < 335)
> 	(food-amount > 400)
> 	(unit-type-count fishing-ship > 3)
> 	(current-age-time < 600)
> =>
> 	(set-goal farming-goal 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age == castle-age)
	(strategic-number sn-minimum-water-body-size-for-dock >= water-mixed)
	(wood-amount < 435)
	(food-amount > 400)
	(unit-type-count fishing-ship > 3)
	(current-age-time < 600)
=>
	(set-goal farming-goal 0)
)
```

The condition was "I have less than 335 wood". Only its number has changed, from 335 to 435.

---

### 1714

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I am in the Castle Age
> - I have fewer than 3 of `stable`, those under construction included
> - I have more than 0 of `castle`, those under construction included
> - I have at least `max-num-of-town-centers-castle-age` of `town-center`, those under construction included
> - `stable` can be built now
>
> then:
>
> - build `stable`
> - write "Building: Stable (3x)" on my own screen only
>
> Already defined in my file: `max-num-of-town-centers-castle-age`.

**Vitruvius:** ```per
(defrule
	(current-age == castle-age)
	(building-type-count-total stable < 3)
	(building-type-count-total castle > 0)
	(building-type-count-total town-center >= max-num-of-town-centers-castle-age)
	(can-build stable)
=>
	(build stable)
	(chat-local-to-self "Building: Stable (3x)")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1715

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(taunt-detected my-player-number 237)
> 	(set-goal unit-goal gunpowder-class)
> 	(set-goal strategy-goal sling)
> 	(set-goal ranged-unit-type-goal 0)
> 	(set-goal control-goal 0)
> 	(acknowledge-taunt my-player-number 237)
> 	(chat-to-allies "I sling")
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(taunt-detected my-player-number 237)
=>
	(set-goal unit-goal gunpowder-class)
	(set-goal strategy-goal sling)
	(set-goal ranged-unit-type-goal 0)
	(set-goal control-goal 0)
	(acknowledge-taunt my-player-number 237)
	(chat-to-allies "I sling")
)
```

I have read it, not run it.

---

### 1716

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - at least one of these:
>   - the game has lasted more than 1320 seconds (22 minutes)
>   - all of these:
>     - some enemy plays `teutonic`
>     - the game has lasted more than 1200 seconds (20 minutes)
> - some enemy has more than 0 of `castle`, as far as I have seen
> - the goal `g-need-siege` is `gv-no`
>
> then:
>
> - set the goal `g-need-siege` to `gv-yes`
>
> Already defined in my file: `g-need-siege`, `gv-no`, `gv-yes`.

**Vitruvius:** ```per
(defrule
	(or
		(game-time > 1320)
		(and
			(players-civ any-enemy teutonic)
			(game-time > 1200)
		)
	)
	(players-building-type-count any-enemy castle > 0)
	(goal g-need-siege gv-no)
=>
	(set-goal g-need-siege gv-yes)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1717

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(food-amount > 74)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(unit-type-count-total spearman-line < 7)
> 	(up-compare-goal gl-enemy-cavalry-count > 2)
> 	(can-train spearman-line)
> =>
> 	(train spearman-line)
> )
> ```

**Vitruvius:** When all of this is true:

- I have more than 74 food
- the goal `gl-current-age` is at least `gv-feudal-up`
- I have fewer than 7 of `spearman-line`, those in training included
- the goal `gl-enemy-cavalry-count` is above 2
- `spearman-line` can be trained now

then:

- train `spearman-line`

`gl-current-age`, `gv-feudal-up`, `gl-enemy-cavalry-count`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1718

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal gl-eew-strategy-type fast-imp)
> 	(goal gl-current-age gv-feudal)
> 	(dropsite-min-distance stone < 4)
> 	(building-type-count-total castle == 0)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 33)
> 	(set-strategic-number sn-wood-gatherer-percentage 31)
> 	(set-strategic-number sn-gold-gatherer-percentage 10)
> 	(set-strategic-number sn-stone-gatherer-percentage 26)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-eew-strategy-type fast-imp)
	(goal gl-current-age gv-feudal)
	(dropsite-min-distance stone < 4)
	(building-type-count-total castle == 0)
=>
	(set-strategic-number sn-food-gatherer-percentage 33)
	(set-strategic-number sn-wood-gatherer-percentage 31)
	(set-strategic-number sn-gold-gatherer-percentage 10)
	(set-strategic-number sn-stone-gatherer-percentage 26)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1719

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - this is not so:
>   - `ri-bracer` is open to my civilization and its requirements are met
> - `ri-ring-archer-armor` can be researched now
>
> then:
>
> - research `ri-ring-archer-armor`

**Vitruvius:** ```per
(defrule
	(not (research-available ri-bracer))
	(can-research ri-ring-archer-armor)
=>
	(research ri-ring-archer-armor)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1720

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether the game has lasted more than 1800 seconds (30 minutes).
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(game-time 1800)
> 	(building-type-count-total town-center >= tc-level-three)
> 	(current-age-time > 120)
> 	(goal save-wood-goal 0)
> 	(building-type-count-total market == 0)
> 	(building-type-count-total siege-workshop > 0)
> 	(wood-amount >= 175)
> =>
> 	(set-goal increase-town-size-goal market)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 1800)`.

```per
(defrule
	(goal increase-town-size-goal 0)
	(game-time > 1800)
	(building-type-count-total town-center >= tc-level-three)
	(current-age-time > 120)
	(goal save-wood-goal 0)
	(building-type-count-total market == 0)
	(building-type-count-total siege-workshop > 0)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal market)
	(enable-timer increase-town-size-timer 3)
)
```

I have read it, not run it.

---

### 1721

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - every enemy has exactly 0 of `dock`, as far as I have seen
> - I have more than 0 warships
> - the strategic number `sn-number-boat-explore-groups` is below 1
> - not all of these together:
>   - I have fewer than 12 warships
>   - I have more than 0 of `revealer` alive
>
> then:
>
> - set the strategic number `sn-number-boat-explore-groups` to 1
> - set the strategic number `sn-total-number-explorers` to 2
> - write "search enemy docks" on my own screen only
>
> Already defined in my file: `revealer`.

**Vitruvius:** ```per
(defrule
	(players-building-type-count every-enemy dock == 0)
	(warboat-count > 0)
	(strategic-number sn-number-boat-explore-groups < 1)
	(nand
		(warboat-count < 12)
		(unit-type-count revealer > 0)
	)
=>
	(set-strategic-number sn-number-boat-explore-groups 1)
	(set-strategic-number sn-total-number-explorers 2)
	(chat-local-to-self "search enemy docks")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1722

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal TC 1)
> 	(building-type-count-total town-center > 2)
> 	(building-type-count-total monastery > 1)
> 	(gold-amount < 300)
> 	(food-amount > 300)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 32)
> 	(set-strategic-number sn-wood-gatherer-percentage 20)
> 	(set-strategic-number sn-gold-gatherer-percentage 43)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `TC` is 1
- I have more than 2 of `town-center`, those under construction included
- I have more than 1 of `monastery`, those under construction included
- I have less than 300 gold
- I have more than 300 food

then:

- set the strategic number `sn-food-gatherer-percentage` to 32
- set the strategic number `sn-wood-gatherer-percentage` to 20
- set the strategic number `sn-gold-gatherer-percentage` to 43

`TC`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 1723

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(building-type-count-total town-center > 2)
> 	(up-compare-goal gl-my-villager-count > 45)
> 	(research-completed ri-banking)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 40)
> 	(set-strategic-number sn-wood-gatherer-percentage 35)
> 	(set-strategic-number sn-gold-gatherer-percentage 19)
> 	(set-strategic-number sn-stone-gatherer-percentage 6)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle)
	(building-type-count-total town-center > 2)
	(up-compare-goal gl-my-villager-count > 45)
	(research-completed ri-banking)
=>
	(set-strategic-number sn-food-gatherer-percentage 40)
	(set-strategic-number sn-wood-gatherer-percentage 35)
	(set-strategic-number sn-gold-gatherer-percentage 19)
	(set-strategic-number sn-stone-gatherer-percentage 6)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1724

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the game has lasted more than 540 seconds (9 minutes)
>
> then:
>
> - set the strategic number `sn-maximum-fish-boat-drop-distance` to 27
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(game-time > 540)
=>
	(set-strategic-number sn-maximum-fish-boat-drop-distance 27)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1725

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(current-age >= castle-age)
> 	(building-type-count-total town-center >= tc-level-five)
> 	(building-type-count-total monastery == 0)
> 	(wood-amount >= 175)
> 	(set-goal increase-town-size-goal monastery)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(goal increase-town-size-goal 0)
	(current-age >= castle-age)
	(building-type-count-total town-center >= tc-level-five)
	(building-type-count-total monastery == 0)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal monastery)
	(enable-timer increase-town-size-timer 3)
)
```

I have read it, not run it.

---

### 1726

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-strategy` is `castle-drop`
> - the goal `SLING` is 0
>
> then:
>
> - add 80 to the goal `gl-food-gp-points`
> - add 100 to the goal `gl-wood-gp-points`
> - take 40 from the goal `gl-gold-gp-points`
>
> Already defined in my file: `gl-strategy`, `castle-drop`, `SLING`, `gl-food-gp-points`, `gl-wood-gp-points`, `gl-gold-gp-points`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy castle-drop)
	(goal SLING 0)
=>
	(up-modify-goal gl-food-gp-points c:+ 80)
	(up-modify-goal gl-wood-gp-points c:+ 100)
	(up-modify-goal gl-gold-gp-points c:- 40)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1727

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(current-age == castle-age)
> 	(goal g-multiple-town-centers gv-done)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 40)
> 	(set-strategic-number sn-wood-gatherer-percentage 35)
> 	(set-strategic-number sn-gold-gatherer-percentage 20)
> 	(set-strategic-number sn-stone-gatherer-percentage 5)
> 	(set-strategic-number sn-maximum-town-size 18)
> 	(set-strategic-number sn-cap-civilian-builders 6)
> 	(chat-local-to-self "Resources distribution: 30 35 25 10")
> 	(chat-local-to-self "Maximum town size: 18")
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Castle Age
- the goal `g-multiple-town-centers` is `gv-done`

then:

- set the strategic number `sn-food-gatherer-percentage` to 40
- set the strategic number `sn-wood-gatherer-percentage` to 35
- set the strategic number `sn-gold-gatherer-percentage` to 20
- set the strategic number `sn-stone-gatherer-percentage` to 5
- set the strategic number `sn-maximum-town-size` to 18
- set the strategic number `sn-cap-civilian-builders` to 6
- write "Resources distribution: 30 35 25 10" on my own screen only
- write "Maximum town size: 18" on my own screen only
- switch this rule off, so that it works only once

`g-multiple-town-centers`, `gv-done`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1728

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(game-time < 10)
> 	(goal POSITION FLANK)
> 	(research-completed ri-paladin)
> =>
> 	(set-goal gl-dm-stable-number 2)
> 	(set-goal gl-dm-food-to-sell 1000)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(game-time < 10)
	(goal POSITION FLANK)
	(research-completed ri-paladin)
=>
	(set-goal gl-dm-stable-number 2)
	(set-goal gl-dm-food-to-sell 1000)
	(disable-self)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1729

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-feudal-up`
> - I have fewer than 6 of `trebuchet-set`, those in training included
> - at least one of these:
>   - I have fewer than 2 of `trebuchet-set`, those in training included
>   - I have more than 20 of `monk-set`, those in training included
> - I have more than 8 of `monk-set`, those in training included
> - `trebuchet` can be trained now
>
> then:
>
> - train `trebuchet`
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(unit-type-count-total trebuchet-set < 6)
	(or
		(unit-type-count-total trebuchet-set < 2)
		(unit-type-count-total monk-set > 20)
	)
	(unit-type-count-total monk-set > 8)
	(can-train trebuchet)
=>
	(train trebuchet)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1730

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal gl-feudal-infantry men-at-arms)
> 	(or
> 		(building-type-count-total barracks < 1)
> 		(and
> 			(dropsite-min-distance gold > 3)
> 			(building-type-count-total mining-camp < 1)
> 		)
> 	)
> =>
> 	(up-jump-rule 1)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal gl-feudal-infantry men-at-arms)
	(or
		(building-type-count-total barracks < 1)
		(and
			(dropsite-min-distance gold > 3)
			(building-type-count-total mining-camp < 1)
		)
	)
=>
	(up-jump-rule 1)
)
```

I have read it, not run it.

---

### 1731

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I am in the Castle Age
> - I have at least 1000 wood
> - at least one of these:
>   - I have less than 200 gold
>   - I have less than 200 food
> - the market pays at least 25 gold for wood
> - the market will buy a lot of wood from me
>
> then:
>
> - write "Gold panic; sell wood" on my own screen only
> - sell a lot of wood

**Vitruvius:** ```per
(defrule
	(current-age == castle-age)
	(wood-amount >= 1000)
	(or
		(gold-amount < 200)
		(food-amount < 200)
	)
	(commodity-selling-price wood >= 25)
	(can-sell-commodity wood)
=>
	(chat-local-to-self "Gold panic; sell wood")
	(sell-commodity wood)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1732

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(goal gl-strategy default)
> 	(current-age == imperial-age)
> 	(goal gl-current-age gv-imperial)
> 	(players-unit-type-count focus-player teutonic-knight-line > 4)
> =>
> 	(set-goal gl-advanced-archery heavy-cannoneers)
> 	(set-goal CASTLE 0)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-strategy` is `default`
- I am in the Imperial Age
- the goal `gl-current-age` is `gv-imperial`
- the focus player has more than 4 of `teutonic-knight-line`, as far as I have seen

then:

- set the goal `gl-advanced-archery` to `heavy-cannoneers`
- set the goal `CASTLE` to 0

`gl-strategy`, `default`, `gl-current-age`, `gv-imperial`, `gl-advanced-archery`, `heavy-cannoneers` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1733

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I am in the Feudal Age
> - the goal `strategy-goal` is not `flush`
>
> then:
>
> - skip the next rule of the file
>
> Already defined in my file: `strategy-goal`, `flush`.

**Vitruvius:** ```per
(defrule
	(current-age == feudal-age)
	(up-compare-goal strategy-goal != flush)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1734

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-advanced-cavalry` is `LC`
> - I have exactly 0 finished `stable`
>
> then:
>
> - take 40 from the goal `gl-food-gp-points`
>
> Already defined in my file: `gl-advanced-cavalry`, `LC`, `gl-food-gp-points`.

**Vitruvius:** ```per
(defrule
	(goal gl-advanced-cavalry LC)
	(building-type-count stable == 0)
=>
	(up-modify-goal gl-food-gp-points c:- 40)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1735

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(current-age == imperial-age)
> 	(wood-amount > 1100)
> 	(can-sell-commodity wood)
> =>
> 	(sell-commodity wood)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(current-age == imperial-age)
	(wood-amount > 1100)
	(can-sell-commodity wood)
=>
	(sell-commodity wood)
)
```

I have read it, not run it.

---

### 1736

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-mixed`
> - at least one of these:
>   - all of these:
>     - the goal `strategy-goal` is `flush`
>     - the goal `position-goal` is `pocket`
>   - the goal `nr-map-goal` is 1
> - the game has lasted more than 60 seconds (1 minute)
>
> then:
>
> - set the goal `strategy-goal` to `boom`
> - set the goal `unit-goal` to `archer`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `water-mixed`, `strategy-goal`, `flush`, `position-goal`, `pocket`, `nr-map-goal`, `boom`, `unit-goal`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
	(or
		(and
			(goal strategy-goal flush)
			(goal position-goal pocket)
		)
		(goal nr-map-goal 1)
	)
	(game-time > 60)
=>
	(set-goal strategy-goal boom)
	(set-goal unit-goal archer)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1737

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(game-time < 2100)
> 	(goal gl-strategy nothing-FC-boom)
> 	(commodity-selling-price wood < 40)
> 	(commodity-selling-price food <= 55)
> 	(up-compare-goal gl-nothing-selling-started != YES)
> =>
> 	(set-goal gl-strategy nothing-feudal-boom)
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted less than 2100 seconds (35 minutes)
- the goal `gl-strategy` is `nothing-FC-boom`
- the market pays less than 40 gold for wood
- the market pays at most 55 gold for food
- the goal `gl-nothing-selling-started` is not `YES`

then:

- set the goal `gl-strategy` to `nothing-feudal-boom`

`gl-strategy`, `nothing-FC-boom`, `gl-nothing-selling-started`, `YES`, `nothing-feudal-boom`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1738

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - at least one of these:
>   - the game has lasted at least 2200 seconds (36 minutes 40)
>   - the constant `gv-michi-style` is 1
> - the focus player has fewer than `high-monks` of `monk`, as far as I have seen
> - the focus player has fewer than `high-monks` of `missionary`, as far as I have seen
>
> then:
>
> - skip the next rule of the file
>
> Already defined in my file: `gv-michi-style`, `high-monks`.

**Vitruvius:** ```per
(defrule
	(or
		(game-time >= 2200)
		(up-compare-const gv-michi-style == 1)
	)
	(players-unit-type-count focus-player monk < high-monks)
	(players-unit-type-count focus-player missionary < high-monks)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1739

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the game has lasted more than 10 seconds
>
> then:
>
> - set the goal `position-goal` to `pocket`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `position-goal`, `pocket`.

**Vitruvius:** ```per
(defrule
	(game-time > 10)
=>
	(set-goal position-goal pocket)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1740

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(goal gl-strategy dm-cannoneers)
> 	(building-type-count castle > 2)
> =>
> 	(set-goal gl-dm-main-unit champion)
> 	(disable-self)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal gl-strategy dm-cannoneers)
	(building-type-count castle > 2)
=>
	(set-goal gl-dm-main-unit champion)
	(disable-self)
)
```

I have read it, not run it.

---

### 1741

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the game has lasted at most 1200 seconds (20 minutes)
> - the strategic number `215` is below 1
> - the goal `g-tsa` is `gv-on`
>
> then:
>
> - set the goal `g-tsa` to `gv-off`
> - say "We lost military superiority.  Stopping TSA." to the allies
> - set the strategic number `sn-maximum-town-size` to 16
> - set the strategic number `sn-gather-idle-soldiers-at-center` to 1
> - stop the timer `t-gather-idle-soldiers`
> - start the timer `t-gather-idle-soldiers` with `tv-gather-idle-soldiers` seconds
>
> Already defined in my file: `g-tsa`, `gv-on`, `gv-off`, `t-gather-idle-soldiers`, `tv-gather-idle-soldiers`.

**Vitruvius:** ```per
(defrule
	(game-time <= 1200)
	(strategic-number 215 < 1)
	(goal g-tsa gv-on)
=>
	(set-goal g-tsa gv-off)
	(chat-to-allies "We lost military superiority.  Stopping TSA.")
	(set-strategic-number sn-maximum-town-size 16)
	(set-strategic-number sn-gather-idle-soldiers-at-center 1)
	(disable-timer t-gather-idle-soldiers)
	(enable-timer t-gather-idle-soldiers tv-gather-idle-soldiers)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1742

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(up-compare-const dm-infantry-threat-likelihood == 1)
> =>
> 	(set-goal gl-dm-workshop-number 4)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the constant `dm-infantry-threat-likelihood` is 1

then:

- set the goal `gl-dm-workshop-number` to 4
- switch this rule off, so that it works only once

`dm-infantry-threat-likelihood`, `gl-dm-workshop-number`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1743

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-feudal-up)
> 	(or
> 		(current-age-time > 120)
> 		(goal gl-strategy-control defences-needed)
> 	)
> 	(current-age == castle-age)
> =>
> 	(set-goal CASTLE 2)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-feudal-up)
	(or
		(current-age-time > 120)
		(goal gl-strategy-control defences-needed)
	)
	(current-age == castle-age)
=>
	(set-goal CASTLE 2)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1744

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the game has lasted more than 1200 seconds (20 minutes)
> - this is not so:
>   - the game is a Death Match
> - the goal `gl-current-age` is at least `gv-castle`
>
> then:
>
> - skip the next 6 rules of the file
>
> Already defined in my file: `gl-current-age`, `gv-castle`.

**Vitruvius:** ```per
(defrule
	(game-time > 1200)
	(not (death-match-game))
	(up-compare-goal gl-current-age >= gv-castle)
=>
	(up-jump-rule 6)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1745

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(timer-triggered one-minute-timer)
> 	(food-amount > 1500)
> 	(wood-amount < 1500)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 14)
> 	(set-strategic-number sn-wood-gatherer-percentage 40)
> 	(set-strategic-number sn-gold-gatherer-percentage 41)
> 	(set-strategic-number sn-stone-gatherer-percentage 5)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(timer-triggered one-minute-timer)
	(food-amount > 1500)
	(wood-amount < 1500)
=>
	(set-strategic-number sn-food-gatherer-percentage 14)
	(set-strategic-number sn-wood-gatherer-percentage 40)
	(set-strategic-number sn-gold-gatherer-percentage 41)
	(set-strategic-number sn-stone-gatherer-percentage 5)
)
```

I have read it, not run it.

---

### 1746

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `MILITARY` is 1
> - the target player is human
> - the goal `gl-strategy` is `turkish-bombardment`
> - I have more than 5 of `bombard-cannon` alive
> - the target player has more than 0 buildings
>
> then:
>
> - say "This is the Turkish Bombardment." to everyone
> - switch this rule off, so that it works only once
>
> Already defined in my file: `MILITARY`, `gl-strategy`, `turkish-bombardment`.

**Vitruvius:** ```per
(defrule
	(goal MILITARY 1)
	(player-human target-player)
	(goal gl-strategy turkish-bombardment)
	(unit-type-count bombard-cannon > 5)
	(players-building-count target-player > 0)
=>
	(chat-to-all "This is the Turkish Bombardment.")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1747

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(or
> 		(up-compare-goal gl-enemy-cavalry-count > 1)
> 		(players-building-type-count focus-player stable > 0)
> 	)
> 	(goal TSA 0)
> 	(unit-type-count-total spearman-line < 6)
> =>
> 	(up-jump-rule 4)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - the goal `gl-enemy-cavalry-count` is above 1
  - the focus player has more than 0 of `stable`, as far as I have seen
- the goal `TSA` is 0
- I have fewer than 6 of `spearman-line`, those in training included

then:

- skip the next 4 rules of the file

`gl-enemy-cavalry-count`, `TSA`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1748

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(resource-found wood)
> =>
> 	(chat-local-to-self "Resource found: Wood")
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(resource-found wood)
=>
	(chat-local-to-self "Resource found: Wood")
	(disable-self)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1749

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have found food
>
> then:
>
> - write "Resource found: Food" on my own screen only
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(resource-found food)
=>
	(chat-local-to-self "Resource found: Food")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1750

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal combi 1)
> 	(goal economic-techs 1)
> 	(can-research-with-escrow ri-two-man-saw)
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(release-escrow stone)
> 	(research ri-two-man-saw)
> 	(chat-local-to-self "research 2 man saw")
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(goal combi 1)
	(goal economic-techs 1)
	(can-research-with-escrow ri-two-man-saw)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-two-man-saw)
	(chat-local-to-self "research 2 man saw")
)
```

I have read it, not run it.

---

### 1751

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-feudal-up`
> - the goal `RAM` is 1
> - I have fewer than 1 of `battering-ram-line`, those in training included
> - I am in the Castle Age
> - the strategic number `sn-gold-gatherer-percentage` is not 27
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 33
> - set the strategic number `sn-wood-gatherer-percentage` to 40
> - set the strategic number `sn-gold-gatherer-percentage` to 27
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`, `RAM`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(goal RAM 1)
	(unit-type-count-total battering-ram-line < 1)
	(current-age == castle-age)
	(strategic-number sn-gold-gatherer-percentage != 27)
=>
	(set-strategic-number sn-food-gatherer-percentage 33)
	(set-strategic-number sn-wood-gatherer-percentage 40)
	(set-strategic-number sn-gold-gatherer-percentage 27)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1752

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(strategic-number sn-allow-civilian-defense <= 1)
> 	(strategic-number sn-allow-civilian-offense == 0)
> =>
> 	(set-strategic-number sn-number-civilian-militia 0)
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-allow-civilian-defense` is at most 1
- the strategic number `sn-allow-civilian-offense` is 0

then:

- set the strategic number `sn-number-civilian-militia` to 0

---

### 1753

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(building-type-count-total mill > 0)
> =>
> 	(set-strategic-number sn-mill-max-distance 25)
> 	(set-strategic-number sn-maximum-hunt-drop-distance 15)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(building-type-count-total mill > 0)
=>
	(set-strategic-number sn-mill-max-distance 25)
	(set-strategic-number sn-maximum-hunt-drop-distance 15)
	(disable-self)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1754

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the game has lasted more than 5 seconds
> - at least one of these:
>   - I have more than 0 of `town-center`, those under construction included
>   - I have at least 275 wood
>
> then:
>
> - skip the next 6 rules of the file

**Vitruvius:** ```per
(defrule
	(game-time > 5)
	(or
		(building-type-count-total town-center > 0)
		(wood-amount >= 275)
	)
=>
	(up-jump-rule 6)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1755

> **They ask:** Find the mistake in this rule, please. It should ask whether I have more than 2 of `town-center`, those under construction included.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-castle)
> 	(or
> 		(civilian-population > 90)
> 		(population >= almost-full-pop)
> 	)
> 	(building-type-count-total town-center 2)
> =>
> 	(up-modify-goal gl-food-gp-points c:+ 80)
> 	(up-modify-goal gl-wood-gp-points c:+ 30)
> 	(up-modify-goal gl-gold-gp-points c:+ 40)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total town-center > 2)`.

```per
(defrule
	(goal gl-current-age gv-castle)
	(or
		(civilian-population > 90)
		(population >= almost-full-pop)
	)
	(building-type-count-total town-center > 2)
=>
	(up-modify-goal gl-food-gp-points c:+ 80)
	(up-modify-goal gl-wood-gp-points c:+ 30)
	(up-modify-goal gl-gold-gp-points c:+ 40)
)
```

I have read it, not run it.

---

### 1756

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I play `turkish`
> - I have more than 800 food
> - `my-unique-research` is researched
> - `ri-bombard-tower` can be researched now
>
> then:
>
> - research `ri-bombard-tower`

**Vitruvius:** ```per
(defrule
	(civ-selected turkish)
	(food-amount > 800)
	(research-completed my-unique-research)
	(can-research ri-bombard-tower)
=>
	(research ri-bombard-tower)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

[Back to the list](README.md)
