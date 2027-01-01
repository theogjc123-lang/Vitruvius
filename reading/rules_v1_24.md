# For the next class: real rules of real AIs, to read, write, change and mend, page 24 of 25

### 1625

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(strategic-number sn-number_boat-attack-groups > 0)
> 	(strategic-number sn-minimum-water-body-size-for-dock >= water-mixed)
> 	(up-compare-goal attack-goal != 6)
> =>
> 	(set-strategic-number sn-minimum-boat-attack-group-size 0)
> 	(set-strategic-number sn-maximum-boat-attack-group-size 0)
> 	(set-strategic-number sn-number_boat-attack-groups 0)
> )
> ```

**Vitruvius:** `sn-number_boat-attack-groups` is not a strategic number. It is called `sn-number-boat-attack-groups`.

```per
(defrule
	(strategic-number sn-number-boat-attack-groups > 0)
	(strategic-number sn-minimum-water-body-size-for-dock >= water-mixed)
	(up-compare-goal attack-goal != 6)
=>
	(set-strategic-number sn-minimum-boat-attack-group-size 0)
	(set-strategic-number sn-maximum-boat-attack-group-size 0)
	(set-strategic-number sn-number-boat-attack-groups 0)
)
```

I have read it, not run it.

---

### 1626

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have less than 200 wood
> - at least one of these:
>   - the goal `increase-town-size-goal` is `siege-workshop`
>   - all of these:
>     - I have less than 175 wood
>     - at least one of these:
>       - at least one of these:
>         - the goal `increase-town-size-goal` is `barracks`
>         - the goal `increase-town-size-goal` is `archery-range`
>       - the goal `increase-town-size-goal` is `stable`
>
> then:
>
> - set the goal `increase-town-size-goal` to 0
> - write "not enough wood to build" on my own screen only
>
> Already defined in my file: `increase-town-size-goal`.

**Vitruvius:** ```per
(defrule
	(wood-amount < 200)
	(or
		(goal increase-town-size-goal siege-workshop)
		(and
			(wood-amount < 175)
			(or
				(or
					(goal increase-town-size-goal barracks)
					(goal increase-town-size-goal archery-range)
				)
				(goal increase-town-size-goal stable)
			)
		)
	)
=>
	(set-goal increase-town-size-goal 0)
	(chat-local-to-self "not enough wood to build")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1627

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(up-compare-goal gl-my-villager-count-total > 140)
> =>
> 	(set-strategic-number sn-enable-training-queue 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-my-villager-count-total` is above 140

then:

- set the strategic number `sn-enable-training-queue` to 0
- switch this rule off, so that it works only once

`gl-my-villager-count-total`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 1628

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal control-goal shot)
> 	(or
> 		(and
> 			(population < 20)
> 			(game-time > 900)
> 		)
> 		(and
> 			(current-age == imperial-age)
> 			(or
> 				(goal train-civ-goal -1)
> 				(and
> 					(research-completed ri-elite-eagle-warrior)
> 					(population > del-civ-pop)
> 				)
> 			)
> 		)
> 	)
> =>
> 	(set-goal control-goal 0)
> 	(chat-to-allies "97")
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal control-goal shot)
	(or
		(and
			(population < 20)
			(game-time > 900)
		)
		(and
			(current-age == imperial-age)
			(or
				(goal train-civ-goal -1)
				(and
					(research-completed ri-elite-eagle-warrior)
					(population > del-civ-pop)
				)
			)
		)
	)
=>
	(set-goal control-goal 0)
	(chat-to-allies "97")
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1629

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game has lasted more than 120 seconds (2 minutes)
> - the game has lasted less than 300 seconds (5 minutes)
> - I have exactly 0 of `market`, those under construction included
> - `market` can be built now
>
> then:
>
> - build `market`

**Vitruvius:** ```per
(defrule
	(game-time > 120)
	(game-time < 300)
	(building-type-count-total market == 0)
	(can-build market)
=>
	(build market)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1630

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(goal combi 1)
> 	(goal economic-techs 1)
> 	(can-research-with-escrow ri-wheel-barrow)
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(release-escrow stone)
> 	(research ri-wheel-barrow)
> 	(chat-local-to-self "research wheelbarrow")
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(goal combi 1)
	(goal economic-techs 1)
	(can-research-with-escrow ri-wheel-barrow)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-wheel-barrow)
	(chat-local-to-self "research wheelbarrow")
)
```

I have read it, not run it.

---

### 1631

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is `islands-map-water-style`
>
> then:
>
> - set the goal `gl-dm-water-strategy` to `dm-water-plan`
> - set the strategic number `sn-percent-building-cancellation` to 85
> - switch this rule off, so that it works only once
>
> Already defined in my file: `islands-map-water-style`, `gl-dm-water-strategy`, `dm-water-plan`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock == islands-map-water-style)
=>
	(set-goal gl-dm-water-strategy dm-water-plan)
	(set-strategic-number sn-percent-building-cancellation 85)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1632

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(goal duc-control-goal move-wp2)
> 	(up-compare-goal local-last-goal > 2)
> 	(or
> 		(up-compare-goal local-last-goal > 5)
> 		(military-population < 6)
> 	)
> =>
> 	(set-goal split-rule-goal 43)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `duc-control-goal` is `move-wp2`
- the goal `local-last-goal` is above 2
- at least one of these:
  - the goal `local-last-goal` is above 5
  - I have fewer than 6 military units

then:

- set the goal `split-rule-goal` to 43

`duc-control-goal`, `move-wp2`, `local-last-goal`, `split-rule-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1633

> **They ask:** Change one thing: it should ask whether I have more than 6000 food.
>
> ```per
> (defrule
> 	(current-age == imperial-age)
> 	(food-amount > 3000)
> 	(wood-amount > 3000)
> 	(not (strategic-number sn-food-gatherer-percentage == 33))
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 33)
> 	(set-strategic-number sn-wood-gatherer-percentage 30)
> 	(set-strategic-number sn-gold-gatherer-percentage 10)
> 	(set-strategic-number sn-stone-gatherer-percentage 10)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
	(food-amount > 6000)
	(wood-amount > 3000)
	(not (strategic-number sn-food-gatherer-percentage == 33))
=>
	(set-strategic-number sn-food-gatherer-percentage 33)
	(set-strategic-number sn-wood-gatherer-percentage 30)
	(set-strategic-number sn-gold-gatherer-percentage 10)
	(set-strategic-number sn-stone-gatherer-percentage 10)
)
```

The condition was "I have more than 3000 food". Only its number has changed, from 3000 to 6000.

---

### 1634

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-strategy-control` is `gv-2-TC-knights`
> - the goal `gl-point2-x` is above 55
> - at least one of these:
>   - I have fewer than 3 of `stable`, those under construction included
>   - the goal `gl-point2-x` is above 75
> - I have fewer than 4 of `stable`, those under construction included
>
> then:
>
> - skip the next 2 rules of the file
>
> Already defined in my file: `gl-strategy-control`, `gv-2-TC-knights`, `gl-point2-x`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy-control gv-2-TC-knights)
	(up-compare-goal gl-point2-x > 55)
	(or
		(building-type-count-total stable < 3)
		(up-compare-goal gl-point2-x > 75)
	)
	(building-type-count-total stable < 4)
=>
	(up-jump-rule 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1635

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(can-research-with-escrow my-unique-research)
> =>
> 	(up-release-escrow)
> 	(set-escrow-percentage wood 0)
> 	(set-escrow-percentage gold 0)
> 	(research my-unique-research)
> 	(set-goal escrow-purpose-goal 0)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(can-research-with-escrow my-unique-research)
=>
	(up-release-escrow)
	(set-escrow-percentage wood 0)
	(set-escrow-percentage gold 0)
	(research my-unique-research)
	(set-goal escrow-purpose-goal 0)
)
```

I have read it, not run it.

---

### 1636

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `CASTLE` is 12
>
> then:
>
> - set the goal `CASTLE` to 1
>
> Already defined in my file: `CASTLE`.

**Vitruvius:** ```per
(defrule
	(goal CASTLE 12)
=>
	(set-goal CASTLE 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1637

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(research-completed my-unique-unit-upgrade)
> 	(building-type-count castle > 2)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** When all of this is true:

- `my-unique-unit-upgrade` is researched
- I have more than 2 finished `castle`

then:

- skip the next rule of the file

`my-unique-unit-upgrade`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 1638

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal gl-strategy sling)
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(building-type-count-total town-center < 3)
> 	(stone-amount < 100)
> 	(can-buy-commodity stone)
> =>
> 	(buy-commodity stone)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-strategy sling)
	(up-compare-goal gl-current-age >= gv-castle)
	(building-type-count-total town-center < 3)
	(stone-amount < 100)
	(can-buy-commodity stone)
=>
	(buy-commodity stone)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1639

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-feudal-up`
> - the goal `gl-trade-unit-count-total` is below 20
> - the goal `gl-enemy-units-in-town` is above 4
> - I have more than 0 of `town-center`, those under construction included
> - at least one of these:
>   - the goal `gl-strategy` is `nothing-FC-boom`
>   - the goal `gl-strategy` is `nothing-feudal-boom`
> - I have more than 0 finished `market`
>
> then:
>
> - set the goal `gl-strategy` to `nothing-FC-rush`
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`, `gl-trade-unit-count-total`, `gl-enemy-units-in-town`, `gl-strategy`, `nothing-FC-boom`, `nothing-feudal-boom`, `nothing-FC-rush`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(up-compare-goal gl-trade-unit-count-total < 20)
	(up-compare-goal gl-enemy-units-in-town > 4)
	(building-type-count-total town-center > 0)
	(or
		(goal gl-strategy nothing-FC-boom)
		(goal gl-strategy nothing-feudal-boom)
	)
	(building-type-count market > 0)
=>
	(set-goal gl-strategy nothing-FC-rush)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1640

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(goal gl-eagles 0)
> 	(up-compare-const gv-migration == 0)
> 	(goal CASTLE 0)
> =>
> 	(set-goal gl-advanced-archery heavy-archers)
> 	(disable-self)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(goal gl-eagles 0)
	(up-compare-const gv-migration == 0)
	(goal CASTLE 0)
=>
	(set-goal gl-advanced-archery heavy-archers)
	(disable-self)
)
```

I have read it, not run it.

---

### 1641

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I play `aztec`
> - the focus player has more than 5 of `elite-plumed-archer`, as far as I have seen
>
> then:
>
> - skip the next 6 rules of the file

**Vitruvius:** ```per
(defrule
	(civ-selected aztec)
	(players-unit-type-count focus-player elite-plumed-archer > 5)
=>
	(up-jump-rule 6)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1642

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(game-time < 1140)
> 	(up-compare-goal gl-enemy-cavalry-count < 2)
> 	(up-compare-goal gl-enemy-infantry-count < 2)
> 	(players-building-type-count focus-player stable == 0)
> 	(players-current-age focus-player == castle-age)
> 	(players-current-age-time focus-player < 20)
> 	(players-military-population focus-player > 6)
> =>
> 	(set-goal gl-enemy-strategy XBOW-RUSH)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted less than 1140 seconds (19 minutes)
- the goal `gl-enemy-cavalry-count` is below 2
- the goal `gl-enemy-infantry-count` is below 2
- the focus player has exactly 0 of `stable`, as far as I have seen
- the focus player is in the Castle Age
- the focus player has been in this age for less than 20 seconds
- the focus player has more than 6 soldiers

then:

- set the goal `gl-enemy-strategy` to `XBOW-RUSH`
- switch this rule off, so that it works only once

`gl-enemy-cavalry-count`, `gl-enemy-infantry-count`, `gl-enemy-strategy`, `XBOW-RUSH`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1643

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(current-age >= feudal-age)
> 	(building-type-count-total barracks > 1)
> 	(building-type-count-total blacksmith < 1)
> 	(can-build blacksmith)
> =>
> 	(build blacksmith)
> 	(set-strategic-number sn-maximum-town-size 2)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(building-type-count-total barracks > 1)
	(building-type-count-total blacksmith < 1)
	(can-build blacksmith)
=>
	(build blacksmith)
	(set-strategic-number sn-maximum-town-size 2)
	(chat-local-to-self "building")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1644

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
> - the goal `nr-map-goal` is 1
> - the random number is below 67
> - the game has lasted more than 13 seconds
> - the game has lasted less than 60 seconds (1 minute)
>
> then:
>
> - set the goal `strategy-goal` to `boom`
> - set the goal `uu-up-goal` to 1
> - set the goal `unit-goal` to `my-unique-unit-line`
> - set the goal `control-goal` to 0
> - switch this rule off, so that it works only once
>
> Already defined in my file: `water-islands`, `nr-map-goal`, `strategy-goal`, `boom`, `uu-up-goal`, `unit-goal`, `control-goal`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(goal nr-map-goal 1)
	(random-number < 67)
	(game-time > 13)
	(game-time < 60)
=>
	(set-goal strategy-goal boom)
	(set-goal uu-up-goal 1)
	(set-goal unit-goal my-unique-unit-line)
	(set-goal control-goal 0)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1645

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal gl-unit-spreading YES)
> =>
> 	(set-goal gl-unit-spreading NO)
> 	(set-strategic-number sn-task_ungrouped-soldiers 0)
> )
> ```

**Vitruvius:** `sn-task_ungrouped-soldiers` is not a strategic number. It is called `sn-task-ungrouped-soldiers`.

```per
(defrule
	(goal gl-unit-spreading YES)
=>
	(set-goal gl-unit-spreading NO)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
)
```

I have read it, not run it.

---

### 1646

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-strategy-class` is `basic-class`
> - the goal `gl-strategy` is not `castle-drop`
> - the goal `CASTLE` is 2
> - the constant `gv-meso-civ-enemy` is 1
>
> then:
>
> - set the goal `CASTLE` to 0
> - set the goal `gl-advanced-archery` to `heavy-archers`
>
> Already defined in my file: `gl-unit-selection-block`, `gl-strategy-class`, `basic-class`, `gl-strategy`, `castle-drop`, `CASTLE`, `gv-meso-civ-enemy`, `gl-advanced-archery`, `heavy-archers`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy-class basic-class)
	(up-compare-goal gl-strategy != castle-drop)
	(goal CASTLE 2)
	(up-compare-const gv-meso-civ-enemy == 1)
=>
	(set-goal CASTLE 0)
	(set-goal gl-advanced-archery heavy-archers)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1647

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal increase-town-size-goal siege-workshop)
> 	(can-build siege-workshop)
> =>
> 	(build siege-workshop)
> 	(set-goal increase-town-size-goal 2)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `increase-town-size-goal` is `siege-workshop`
- `siege-workshop` can be built now

then:

- build `siege-workshop`
- set the goal `increase-town-size-goal` to 2

`increase-town-size-goal`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 1648

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(building-type-count-total siege-workshop > 0)
> 	(building-type-count-total university < 1)
> 	(can-build university)
> =>
> 	(build university)
> 	(set-strategic-number sn-maximum-town-size 2)
> )
> ```

**Vitruvius:** ```per
(defrule
	(building-type-count-total siege-workshop > 0)
	(building-type-count-total university < 1)
	(can-build university)
=>
	(build university)
	(set-strategic-number sn-maximum-town-size 2)
	(chat-local-to-self "building")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1649

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - always
>
> then:
>
> - set the goal `gl-strategy-aggressiveness-level` to `LOW`
> - set the goal `gl-strategy-type` to `FC2`
> - set the goal `gl-strategy` to `krush`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-strategy-aggressiveness-level`, `LOW`, `gl-strategy-type`, `FC2`, `gl-strategy`, `krush`.

**Vitruvius:** ```per
(defrule
	(true)
=>
	(set-goal gl-strategy-aggressiveness-level LOW)
	(set-goal gl-strategy-type FC2)
	(set-goal gl-strategy krush)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1650

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(up-compare-const scout-unit == scout-cavalry-line)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(set-goal gl-strategy knight-rush)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(up-compare-const scout-unit == scout-cavalry-line)
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(set-goal gl-strategy knight-rush)
)
```

I have read it, not run it.

---

### 1651

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game has lasted more than 840 seconds (14 minutes)
> - the timer `one-minute-timer` has run out
> - the goal `avoid-tc-goal` is below 1
> - the goal `kill-villager-goal` is not 1
> - some enemy has exactly 0 buildings
> - the strategic number `sn-number-explore-groups` is 0
> - the goal `under-attack-goal` is 0
>
> then:
>
> - set the strategic number `sn-number-explore-groups` to 1
> - set the strategic number `sn-total-number-explorers` to 1
> - write "restart scouting, not all enemies found" on my own screen only
>
> Already defined in my file: `one-minute-timer`, `avoid-tc-goal`, `kill-villager-goal`, `under-attack-goal`.

**Vitruvius:** ```per
(defrule
	(game-time > 840)
	(timer-triggered one-minute-timer)
	(up-compare-goal avoid-tc-goal < 1)
	(up-compare-goal kill-villager-goal != 1)
	(players-building-count any-enemy == 0)
	(strategic-number sn-number-explore-groups == 0)
	(goal under-attack-goal 0)
=>
	(set-strategic-number sn-number-explore-groups 1)
	(set-strategic-number sn-total-number-explorers 1)
	(chat-local-to-self "restart scouting, not all enemies found")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1652

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(true)
> =>
> 	(do-nothing)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- always

then:

- nothing
- switch this rule off, so that it works only once

---

### 1653

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(up-compare-const gv-michi-style == 0)
> 	(building-type-count castle > 0)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> =>
> 	(set-goal gl-advanced-cavalry 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(up-compare-const gv-michi-style == 0)
	(building-type-count castle > 0)
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(set-goal gl-advanced-cavalry 0)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1654

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-strategy-class` is `basic-class`
> - I have more than 1 of `castle`, those under construction included
>
> then:
>
> - set the goal `gl-advanced-archery` to 0
> - set the goal `gl-strategy` to `default`
>
> Already defined in my file: `gl-unit-selection-block`, `gl-strategy-class`, `basic-class`, `gl-advanced-archery`, `gl-strategy`, `default`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy-class basic-class)
	(building-type-count-total castle > 1)
=>
	(set-goal gl-advanced-archery 0)
	(set-goal gl-strategy default)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1655

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(civ-selected viking)
> 	(or
> 		(up-compare-goal gl-enemy-heavy-cavalry-count > 8)
> 		(or
> 			(up-compare-goal gl-enemy-cataphract-count > 5)
> 			(players-unit-type-count focus-player war-elephant-line > 4)
> 		)
> 	)
> =>
> 	(up-modify-sn sn-wood-gatherer-percent c:+ 5)
> 	(up-modify-sn sn-gold-gatherer-percentage c:- 5)
> )
> ```

**Vitruvius:** `sn-wood-gatherer-percent` is not a strategic number. It is called `sn-wood-gatherer-percentage`.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle-up)
	(civ-selected viking)
	(or
		(up-compare-goal gl-enemy-heavy-cavalry-count > 8)
		(or
			(up-compare-goal gl-enemy-cataphract-count > 5)
			(players-unit-type-count focus-player war-elephant-line > 4)
		)
	)
=>
	(up-modify-sn sn-wood-gatherer-percentage c:+ 5)
	(up-modify-sn sn-gold-gatherer-percentage c:- 5)
)
```

I have read it, not run it.

---

### 1656

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have found gold
> - I am in the Feudal Age or later
> - the nearest gold lies more than 5 tiles from a drop site
> - the nearest gold lies less than 255 tiles from a drop site
> - `mining-camp` can be built now
> - all of these:
>   - the goal `g-multiple-town-centers` is `gv-done`
>   - I have fewer than 2 finished `mining-camp`
>
> then:
>
> - build `mining-camp`
> - write "Building: Mining Camp" on my own screen only
>
> Already defined in my file: `g-multiple-town-centers`, `gv-done`.

**Vitruvius:** ```per
(defrule
	(resource-found gold)
	(current-age >= feudal-age)
	(dropsite-min-distance gold > 5)
	(dropsite-min-distance gold < 255)
	(can-build mining-camp)
	(and
		(goal g-multiple-town-centers gv-done)
		(building-type-count mining-camp < 2)
	)
=>
	(build mining-camp)
	(chat-local-to-self "Building: Mining Camp")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1657

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(building-type-count farm > 25)
> 	(or
> 		(building-type-count farm > 37)
> 		(building-type-count-total town-center == 1)
> 	)
> 	(building-type-count-total mill < 3)
> 	(goal save-wood-goal 0)
> 	(can-build mill)
> =>
> 	(set-strategic-number sn-mill-max-distance 23)
> 	(set-strategic-number sn-dropsite-separation-distance 10)
> 	(set-strategic-number sn-preferred-mill-placement 0)
> 	(build mill)
> )
> ```

**Vitruvius:** When all of this is true:

- I have more than 25 finished `farm`
- at least one of these:
  - I have more than 37 finished `farm`
  - I have exactly 1 of `town-center`, those under construction included
- I have fewer than 3 of `mill`, those under construction included
- the goal `save-wood-goal` is 0
- `mill` can be built now

then:

- set the strategic number `sn-mill-max-distance` to 23
- set the strategic number `sn-dropsite-separation-distance` to 10
- set the strategic number `sn-preferred-mill-placement` to 0
- build `mill`

`save-wood-goal`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 1658

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal POSITION POCKET)
> 	(goal gl-slinging shot)
> 	(up-compare-const base-scout-unit == eagle-warrior)
> =>
> 	(set-goal gl-strategy eew-strategy)
> 	(set-goal gl-strategy-type FC2)
> 	(set-goal gl-eew-strategy-type boom)
> 	(set-goal gl-strategy-aggressiveness-level VERY-LOW)
> 	(set-goal SLING 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal POSITION POCKET)
	(goal gl-slinging shot)
	(up-compare-const base-scout-unit == eagle-warrior)
=>
	(set-goal gl-strategy eew-strategy)
	(set-goal gl-strategy-type FC2)
	(set-goal gl-eew-strategy-type boom)
	(set-goal gl-strategy-aggressiveness-level VERY-LOW)
	(set-goal SLING 1)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1659

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `nr-map-goal` is -1
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-mixed`
> - the random number is at most 40
> - the game has lasted more than 13 seconds
> - at least one of these:
>   - the goal `strategy-goal` is `flush`
>   - the game has lasted less than 60 seconds (1 minute)
>
> then:
>
> - set the goal `strategy-goal` to `flush`
> - set the goal `unit-goal` to `skirmisher`
> - set the goal `ranged-unit-type-goal` to `monk`
>
> Already defined in my file: `nr-map-goal`, `water-mixed`, `strategy-goal`, `flush`, `unit-goal`, `ranged-unit-type-goal`.

**Vitruvius:** ```per
(defrule
	(goal nr-map-goal -1)
	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
	(random-number <= 40)
	(game-time > 13)
	(or
		(goal strategy-goal flush)
		(game-time < 60)
	)
=>
	(set-goal strategy-goal flush)
	(set-goal unit-goal skirmisher)
	(set-goal ranged-unit-type-goal monk)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1660

> **They ask:** Find the mistake in this rule, please. It should ask whether I have more than 6000 food.
>
> ```per
> (defrule
> 	(food-amount 6000)
> 	(can-sell-commodity food)
> 	(commodity-selling-price food > 50)
> =>
> 	(sell-commodity food)
> 	(sell-commodity food)
> 	(sell-commodity food)
> 	(sell-commodity food)
> 	(sell-commodity food)
> 	(sell-commodity food)
> 	(sell-commodity food)
> 	(sell-commodity food)
> 	(sell-commodity food)
> 	(sell-commodity food)
> )
> ```

**Vitruvius:** `food-amount` lacks its comparison. It has to say how it compares: `(food-amount > 6000)`.

```per
(defrule
	(food-amount > 6000)
	(can-sell-commodity food)
	(commodity-selling-price food > 50)
=>
	(sell-commodity food)
	(sell-commodity food)
	(sell-commodity food)
	(sell-commodity food)
	(sell-commodity food)
	(sell-commodity food)
	(sell-commodity food)
	(sell-commodity food)
	(sell-commodity food)
	(sell-commodity food)
)
```

I have read it, not run it.

---

### 1661

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-modern-build-order` is 1
>
> then:
>
> - nothing
>
> Already defined in my file: `gl-modern-build-order`.

**Vitruvius:** ```per
(defrule
	(goal gl-modern-build-order 1)
=>
	(do-nothing)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1662

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> 	(game-time > 10)
> =>
> 	(set-goal position-goal pocket)
> 	(set-goal strategy-goal pocket-strategy)
> 	(set-goal unit-goal pocket-unit)
> 	(set-goal ranged-unit-type-goal pocket-ranged)
> 	(set-goal control-goal 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
- the game has lasted more than 10 seconds

then:

- set the goal `position-goal` to `pocket`
- set the goal `strategy-goal` to `pocket-strategy`
- set the goal `unit-goal` to `pocket-unit`
- set the goal `ranged-unit-type-goal` to `pocket-ranged`
- set the goal `control-goal` to 0
- switch this rule off, so that it works only once

`water-islands`, `position-goal`, `pocket`, `strategy-goal`, `pocket-strategy`, `unit-goal` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1663

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal SLING 0)
> 	(goal POSITION FLANK)
> 	(up-compare-goal gl-current-age >= gv-dark-up)
> 	(goal gl-strategy-control SCRUSH)
> 	(players-building-type-count target-player stable == 0)
> 	(up-compare-goal gl-enemy-cavalry-count < 2)
> 	(unit-type-count-total archer-line < 1)
> =>
> 	(set-goal gl-strategy-control SCRUSH-SKIRM)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal SLING 0)
	(goal POSITION FLANK)
	(up-compare-goal gl-current-age >= gv-dark-up)
	(goal gl-strategy-control SCRUSH)
	(players-building-type-count target-player stable == 0)
	(up-compare-goal gl-enemy-cavalry-count < 2)
	(unit-type-count-total archer-line < 1)
=>
	(set-goal gl-strategy-control SCRUSH-SKIRM)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1664

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `attack-goal` is 1
> - the goal `strategy-goal` is `flush`
> - I am in the Feudal Age
> - I have fewer than 6 of `militiaman-line` alive
> - the goal `enemy-goal` is `eagle-warrior`
> - every enemy has more than 4 soldiers
>
> then:
>
> - set the goal `attack-goal` to 0
>
> Already defined in my file: `attack-goal`, `strategy-goal`, `flush`, `enemy-goal`.

**Vitruvius:** ```per
(defrule
	(goal attack-goal 1)
	(goal strategy-goal flush)
	(current-age == feudal-age)
	(unit-type-count militiaman-line < 6)
	(goal enemy-goal eagle-warrior)
	(players-military-population every-enemy > 4)
=>
	(set-goal attack-goal 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1665

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(or
> 		(building-type-count-total town-center >= tc-level-four)
> 		(or
> 			(goal monk-threat-goal 1)
> 			(and
> 				(goal meso-enemy-goal 1)
> 				(or
> 					(goal enemy-goal rush)
> 					(goal enemy-goal eagle-warrior)
> 				)
> 			)
> 		)
> 	)
> 	(building-type-count-total stable < 1)
> 	(current-age >= castle-age)
> 	(goal unit-goal skirmisher)
> 	(wood-amount >= 175)
> 	(set-goal increase-town-size-goal stable)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(goal increase-town-size-goal 0)
	(or
		(building-type-count-total town-center >= tc-level-four)
		(or
			(goal monk-threat-goal 1)
			(and
				(goal meso-enemy-goal 1)
				(or
					(goal enemy-goal rush)
					(goal enemy-goal eagle-warrior)
				)
			)
		)
	)
	(building-type-count-total stable < 1)
	(current-age >= castle-age)
	(goal unit-goal skirmisher)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal stable)
	(enable-timer increase-town-size-timer 3)
)
```

I have read it, not run it.

---

### 1666

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - the goal `gl-strategy` is `fire-ship-rush`
>   - the goal `gl-strategy` is `war-galley-rush`
> - I have fewer than 5 of `fishing-ship` alive
> - the goal `gl-current-age` is at least `gv-feudal-up`
>
> then:
>
> - add 11 to the strategic number `sn-food-gatherer-percentage`
> - take 8 from the strategic number `sn-wood-gatherer-percentage`
> - take 3 from the strategic number `sn-gold-gatherer-percentage`
>
> Already defined in my file: `gl-strategy`, `fire-ship-rush`, `war-galley-rush`, `gl-current-age`, `gv-feudal-up`.

**Vitruvius:** ```per
(defrule
	(or
		(goal gl-strategy fire-ship-rush)
		(goal gl-strategy war-galley-rush)
	)
	(unit-type-count fishing-ship < 5)
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(up-modify-sn sn-food-gatherer-percentage c:+ 11)
	(up-modify-sn sn-wood-gatherer-percentage c:- 8)
	(up-modify-sn sn-gold-gatherer-percentage c:- 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1667

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(goal uu-up-goal 1)
> 	(population > eighty-five-percent-pop)
> 	(research-available my-unique-unit-upgrade)
> 	(building-type-count castle > 0)
> 	(or
> 		(or
> 			(unit-type-count female-gold-miner > 0)
> 			(unit-type-count male-gold-miner > 0)
> 		)
> 		(unit-type-count trade-cart > 5)
> 	)
> =>
> 	(set-escrow-percentage food 30)
> 	(set-escrow-percentage gold 30)
> 	(set-goal escrow-purpose-goal my-unique-unit-line)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `uu-up-goal` is 1
- my population is more than `eighty-five-percent-pop`
- `my-unique-unit-upgrade` is open to my civilization and its requirements are met
- I have more than 0 finished `castle`
- at least one of these:
  - at least one of these:
    - I have more than 0 of `female-gold-miner` alive
    - I have more than 0 of `male-gold-miner` alive
  - I have more than 5 of `trade-cart` alive

then:

- save 30 percent of the food that comes in
- save 30 percent of the gold that comes in
- set the goal `escrow-purpose-goal` to `my-unique-unit-line`

`uu-up-goal`, `eighty-five-percent-pop`, `my-unique-unit-upgrade`, `female-gold-miner`, `male-gold-miner`, `escrow-purpose-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1668

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(population >= del-civ-pop)
> 	(current-age-time > 300)
> 	(gold-amount > 2000)
> 	(can-research-with-escrow my-unique-research)
> =>
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(research my-unique-research)
> )
> ```

**Vitruvius:** ```per
(defrule
	(population >= del-civ-pop)
	(current-age-time > 300)
	(gold-amount > 2000)
	(can-research-with-escrow my-unique-research)
=>
	(release-escrow food)
	(release-escrow gold)
	(research my-unique-research)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1669

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-dark-up`
> - the goal `gl-current-age` is at most `gv-feudal`
> - I have more than 400 gold
> - the goal `gl-strategy-type` is at least `FC`
>
> then:
>
> - add 6 to the strategic number `sn-food-gatherer-percentage`
> - add 7 to the strategic number `sn-wood-gatherer-percentage`
> - set the strategic number `sn-gold-gatherer-percentage` to 0
>
> Already defined in my file: `gl-current-age`, `gv-dark-up`, `gv-feudal`, `gl-strategy-type`, `FC`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-dark-up)
	(up-compare-goal gl-current-age <= gv-feudal)
	(gold-amount > 400)
	(up-compare-goal gl-strategy-type >= FC)
=>
	(up-modify-sn sn-food-gatherer-percentage c:+ 6)
	(up-modify-sn sn-wood-gatherer-percentage c:+ 7)
	(set-strategic-number sn-gold-gatherer-percentage 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1670

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether the game has lasted less than 1200 seconds (20 minutes).
>
> ```per
> (defrule
> 	(goal gl-fixed-eco-balancing NO)
> 	(or
> 		(civ-selected saracen)
> 		(civ-selected spanish)
> 	)
> 	(game-time 1200)
> 	(wood-amount > 4000)
> =>
> 	(set-goal gl-wood-gp-points 0)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time < 1200)`.

```per
(defrule
	(goal gl-fixed-eco-balancing NO)
	(or
		(civ-selected saracen)
		(civ-selected spanish)
	)
	(game-time < 1200)
	(wood-amount > 4000)
=>
	(set-goal gl-wood-gp-points 0)
)
```

I have read it, not run it.

---

### 1671

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game has lasted more than 8374 seconds (139 minutes 34)
> - my population is at least `almost-full-pop`
> - some enemy has a population of at least `almost-full-pop`
>
> then:
>
> - say "Not the fastest game I've played :D" to everyone
> - switch this rule off, so that it works only once
>
> Already defined in my file: `almost-full-pop`.

**Vitruvius:** ```per
(defrule
	(game-time > 8374)
	(population >= almost-full-pop)
	(players-population any-enemy >= almost-full-pop)
=>
	(chat-to-all "Not the fastest game I've played :D")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1672

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(civilian-population > 70)
> 	(or
> 		(or
> 			(up-compare-goal gl-enemy-huskarl-count > 4)
> 			(up-compare-goal gl-enemy-eagle-count > 4)
> 		)
> 		(players-unit-type-count focus-player condottiero > 4)
> 	)
> =>
> 	(set-goal gl-advanced-infantry heavy-swordsmen)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-unit-selection-block` is not 1
- the goal `gl-strategy` is `default`
- I have more than 70 civilians
- at least one of these:
  - at least one of these:
    - the goal `gl-enemy-huskarl-count` is above 4
    - the goal `gl-enemy-eagle-count` is above 4
  - the focus player has more than 4 of `condottiero`, as far as I have seen

then:

- set the goal `gl-advanced-infantry` to `heavy-swordsmen`

`gl-unit-selection-block`, `gl-strategy`, `default`, `gl-enemy-huskarl-count`, `gl-enemy-eagle-count`, `gl-advanced-infantry` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1673

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 35)
> 	(set-strategic-number sn-wood-gatherer-percentage 57)
> 	(set-strategic-number sn-gold-gatherer-percentage 8)
> 	(set-goal TC 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(set-strategic-number sn-food-gatherer-percentage 35)
	(set-strategic-number sn-wood-gatherer-percentage 57)
	(set-strategic-number sn-gold-gatherer-percentage 8)
	(set-goal TC 1)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1674

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I am in the Imperial Age
> - I have fewer than `build-castles-in-imperial-age` of `castle`, those under construction included
> - `castle` can be built now
>
> then:
>
> - build `castle`
> - write "Building: Castle (Imperial)" on my own screen only
>
> Already defined in my file: `build-castles-in-imperial-age`.

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
	(building-type-count-total castle < build-castles-in-imperial-age)
	(can-build castle)
=>
	(build castle)
	(chat-local-to-self "Building: Castle (Imperial)")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1675

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I have at least `tc-level-four` of `town-center`, those under construction included.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(goal unit-goal my-unique-unit-line)
> 	(building-type-count-total town-center tc-level-four)
> 	(unit-type-count-total villager > 90)
> 	(building-type-count-total stable < 2)
> 	(wood-amount >= 175)
> 	(food-amount > 600)
> 	(gold-amount < 75)
> =>
> 	(set-goal increase-town-size-goal stable)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total town-center >= tc-level-four)`.

```per
(defrule
	(goal increase-town-size-goal 0)
	(goal unit-goal my-unique-unit-line)
	(building-type-count-total town-center >= tc-level-four)
	(unit-type-count-total villager > 90)
	(building-type-count-total stable < 2)
	(wood-amount >= 175)
	(food-amount > 600)
	(gold-amount < 75)
=>
	(set-goal increase-town-size-goal stable)
	(enable-timer increase-town-size-timer 3)
)
```

I have read it, not run it.

---

### 1676

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the game has lasted more than `lumber-delay` seconds
> - I have found wood
> - at least one of these:
>   - I have more than 13 of `villager`, those in training included
>   - the starting resources compare as `> low-resources`
> - I have more than 0 of `mill`, those under construction included
> - I have exactly 0 of `lumber-camp`, those under construction included
> - `lumber-camp` can be built now
>
> then:
>
> - build `lumber-camp`
> - set the strategic number `sn-allow-adjacent-dropsites` to 1
>
> Already defined in my file: `lumber-delay`.

**Vitruvius:** ```per
(defrule
	(game-time > lumber-delay)
	(resource-found wood)
	(or
		(unit-type-count-total villager > 13)
		(starting-resources > low-resources)
	)
	(building-type-count-total mill > 0)
	(building-type-count-total lumber-camp == 0)
	(can-build lumber-camp)
=>
	(build lumber-camp)
	(set-strategic-number sn-allow-adjacent-dropsites 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1677

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(goal CASTLE 0)
> =>
> 	(set-goal gl-advanced-archery heavy-archers)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-unit-selection-block` is not 1
- the goal `gl-strategy` is `default`
- the goal `gl-current-age` is at least `gv-feudal-up`
- the goal `CASTLE` is 0

then:

- set the goal `gl-advanced-archery` to `heavy-archers`
- switch this rule off, so that it works only once

`gl-unit-selection-block`, `gl-strategy`, `default`, `gl-current-age`, `gv-feudal-up`, `CASTLE` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1678

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(not (goal g-multiple-town-centers gv-done))
> 	(building-type-count town-center >= max-num-of-town-centers-castle-age)
> =>
> 	(set-goal g-multiple-town-centers gv-done)
> 	(chat-local-to-self "Multiple Town Centers goal completed.")
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(not (goal g-multiple-town-centers gv-done))
	(building-type-count town-center >= max-num-of-town-centers-castle-age)
=>
	(set-goal g-multiple-town-centers gv-done)
	(chat-local-to-self "Multiple Town Centers goal completed.")
	(disable-self)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1679

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-feudal-infantry` is `men-at-arms`
> - I have fewer than 1 of `barracks`, those under construction included
>
> then:
>
> - skip the next 3 rules of the file
>
> Already defined in my file: `gl-feudal-infantry`, `men-at-arms`.

**Vitruvius:** ```per
(defrule
	(goal gl-feudal-infantry men-at-arms)
	(building-type-count-total barracks < 1)
=>
	(up-jump-rule 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1680

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal stable)
> =>
> 	(build stable)
> 	(set-goal increase-town-size-goal 2)
> )
> ```

**Vitruvius:** It gives the order without asking whether it can be obeyed. `(can-build stable)` belongs among the conditions: it asks for the price, the age and the building at once.

```per
(defrule
	(goal increase-town-size-goal stable)
	(can-build stable)
=>
	(build stable)
	(set-goal increase-town-size-goal 2)
)
```

I have read it, not run it.

---

### 1681

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I have at least 1 finished `town-center`
> - the game has lasted at least 18 seconds
> - this is not so:
>   - I have found wood
> - the strategic number `sn-mill-max-distance` is below 30
>
> then:
>
> - set the strategic number `sn-camp-max-distance` to 21
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(building-type-count town-center >= 1)
	(game-time >= 18)
	(not (resource-found wood))
	(strategic-number sn-mill-max-distance < 30)
=>
	(set-strategic-number sn-camp-max-distance 21)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1682

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(game-time < 10)
> 	(building-type-count town-center == 1)
> 	(strategic-number sn-minimum-water-body-size-for-dock >= mixed-map-style)
> 	(strategic-number sn-minimum-water-body-size-for-dock != wood-exhaustion)
> =>
> 	(set-goal gl-normal-milling 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted less than 10 seconds
- I have exactly 1 finished `town-center`
- the strategic number `sn-minimum-water-body-size-for-dock` is at least `mixed-map-style`
- the strategic number `sn-minimum-water-body-size-for-dock` is not `wood-exhaustion`

then:

- set the goal `gl-normal-milling` to 0
- switch this rule off, so that it works only once

`mixed-map-style`, `wood-exhaustion`, `gl-normal-milling`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1683

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(game-time > 120)
> =>
> 	(set-strategic-number sn-maximum-town-size 14)
> 	(set-strategic-number sn-maximum-wood-drop-distance 30)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(game-time > 120)
=>
	(set-strategic-number sn-maximum-town-size 14)
	(set-strategic-number sn-maximum-wood-drop-distance 30)
	(disable-self)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1684

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the game has lasted less than 1500 seconds (25 minutes)
> - the goal `gl-enemy-strategy` is `NOT-EAGLERUSH`
> - the focus player is in the Castle Age
> - at least one of these:
>   - the focus player has more than 1 of `archery-range`, as far as I have seen
>   - the goal `gl-enemy-archery-count` is above 4
>
> then:
>
> - set the goal `gl-enemy-strategy` to `RANGED-STRATEGY`
> - say "Enemy ranged strategy detected." to my own player
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-enemy-strategy`, `NOT-EAGLERUSH`, `gl-enemy-archery-count`, `RANGED-STRATEGY`.

**Vitruvius:** ```per
(defrule
	(game-time < 1500)
	(goal gl-enemy-strategy NOT-EAGLERUSH)
	(players-current-age focus-player == castle-age)
	(or
		(players-building-type-count focus-player archery-range > 1)
		(up-compare-goal gl-enemy-archery-count > 4)
	)
=>
	(set-goal gl-enemy-strategy RANGED-STRATEGY)
	(chat-to-player my-player-number "Enemy ranged strategy detected.")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1685

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum_water-body-size-for-dock < water-mixed)
> 	(goal unit-goal eagle-warrior)
> 	(goal strategy-goal rush)
> 	(or
> 		(players-building-type-count every-enemy castle > 0)
> 		(or
> 			(players-unit-type-count any-enemy teutonic-knight-line > 0)
> 			(players-unit-type-count any-enemy cataphract-line > 0)
> 		)
> 	)
> 	(game-time < 1500)
> =>
> 	(set-goal unit-goal eagle-warrior)
> 	(set-goal strategy-goal fast-imp)
> 	(set-goal ranged-unit-type-goal 0)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
	(goal unit-goal eagle-warrior)
	(goal strategy-goal rush)
	(or
		(players-building-type-count every-enemy castle > 0)
		(or
			(players-unit-type-count any-enemy teutonic-knight-line > 0)
			(players-unit-type-count any-enemy cataphract-line > 0)
		)
	)
	(game-time < 1500)
=>
	(set-goal unit-goal eagle-warrior)
	(set-goal strategy-goal fast-imp)
	(set-goal ranged-unit-type-goal 0)
)
```

I have read it, not run it.

---

### 1686

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `TSA` is at least 1
> - I have more than 9 of `monk` alive
>
> then:
>
> - say "Wololo?" to everyone
> - switch this rule off, so that it works only once
>
> Already defined in my file: `TSA`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal TSA >= 1)
	(unit-type-count monk > 9)
=>
	(chat-to-all "Wololo?")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1687

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(or
> 		(players-building-type-count target-player castle > 0)
> 		(players-building-type-count target-player bombard-tower > 0)
> 	)
> 	(goal MILITARY 1)
> 	(unit-type-count-total battering-ram-line < 4)
> 	(unit-type-count-total trebuchet-set < 2)
> =>
> 	(up-jump-rule 15)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - the target player has more than 0 of `castle`, as far as I have seen
  - the target player has more than 0 of `bombard-tower`, as far as I have seen
- the goal `MILITARY` is 1
- I have fewer than 4 of `battering-ram-line`, those in training included
- I have fewer than 2 of `trebuchet-set`, those in training included

then:

- skip the next 15 rules of the file

`MILITARY`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 1688

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - at least one of these:
>     - the game has lasted more than 900 seconds (15 minutes)
>     - I have not exactly 1 of `scout-unit` alive
>   - at least one of these:
>     - at least one of these:
>       - the goal `avoid-tc-goal` is above 0
>       - the goal `deer-luring-goal` is above 0
>     - every enemy has exactly 0 of `villager`, as far as I have seen
> - the goal `kill-villager-goal` is -1
>
> then:
>
> - skip the next 7 rules of the file
>
> Already defined in my file: `scout-unit`, `avoid-tc-goal`, `deer-luring-goal`, `kill-villager-goal`.

**Vitruvius:** ```per
(defrule
	(or
		(or
			(game-time > 900)
			(unit-type-count scout-unit != 1)
		)
		(or
			(or
				(up-compare-goal avoid-tc-goal > 0)
				(up-compare-goal deer-luring-goal > 0)
			)
			(players-unit-type-count every-enemy villager == 0)
		)
	)
	(goal kill-villager-goal -1)
=>
	(up-jump-rule 7)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1689

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-strategy` is `default`
> - the goal `gl-eagles` is 0
> - the constant `gv-migration` is 0
> - the constant `gv-FFA-like-game` is 0
> - the goal `gl-current-age` is at least `gv-feudal-up`
>
> then:
>
> - set the goal `gl-advanced-archery` to `heavy-archers`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-unit-selection-block`, `gl-strategy`, `default`, `gl-eagles`, `gv-migration`, `gv-FFA-like-game`, `gl-current-age`, `gv-feudal-up`, `gl-advanced-archery`, `heavy-archers`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(goal gl-eagles 0)
	(up-compare-const gv-migration == 0)
	(up-compare-const gv-FFA-like-game == 0)
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(set-goal gl-advanced-archery heavy-archers)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1690

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(population >= max-pop)
> 	(population-cap <= 250)
> 	(building-type-count castle > 0)
> 	(unit-type-count-total battering-ram-line < 4)
> 	(unit-type-count trebuchet-set < 1)
> 	(current-age == imperial-age)
> 	(current-age-time > 180)
> 	(wood-amount > 200)
> 	(gold-amount > 200)
> 	(unit-type-count villager > 6)
> 	(delete-unit villager)
> 	(chat-local-to-self "delete villager to make room for treb")
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(population >= max-pop)
	(population-cap <= 250)
	(building-type-count castle > 0)
	(unit-type-count-total battering-ram-line < 4)
	(unit-type-count trebuchet-set < 1)
	(current-age == imperial-age)
	(current-age-time > 180)
	(wood-amount > 200)
	(gold-amount > 200)
	(unit-type-count villager > 6)
=>
	(delete-unit villager)
	(chat-local-to-self "delete villager to make room for treb")
)
```

I have read it, not run it.

---

### 1691

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-strategy` is `grush`
> - the goal `gl-grush-control` is `adding-archers`
> - I have exactly 0 of `archery-range`, those under construction included
> - the goal `gl-current-age` is `gv-feudal`
>
> then:
>
> - take 2 from the strategic number `sn-food-gatherer-percentage`
> - add 7 to the strategic number `sn-wood-gatherer-percentage`
> - take 5 from the strategic number `sn-gold-gatherer-percentage`
>
> Already defined in my file: `gl-strategy`, `grush`, `gl-grush-control`, `adding-archers`, `gl-current-age`, `gv-feudal`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy grush)
	(goal gl-grush-control adding-archers)
	(building-type-count-total archery-range == 0)
	(goal gl-current-age gv-feudal)
=>
	(up-modify-sn sn-food-gatherer-percentage c:- 2)
	(up-modify-sn sn-wood-gatherer-percentage c:+ 7)
	(up-modify-sn sn-gold-gatherer-percentage c:- 5)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1692

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal g-age-status gv-castle-age)
> 	(gold-amount < 800)
> 	(food-amount > 1200)
> 	(can-sell-commodity food)
> =>
> 	(sell-commodity food)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `g-age-status` is `gv-castle-age`
- I have less than 800 gold
- I have more than 1200 food
- the market will buy a lot of food from me

then:

- sell a lot of food

`g-age-status`, `gv-castle-age`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1693

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(goal unit-goal knight)
> 	(players-unit-type-count any-enemy spearman-line > 6)
> 	(building-type-count-total archery-range < 1)
> 	(wood-amount >= 175)
> =>
> 	(set-goal increase-town-size-goal archery-range)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal increase-town-size-goal 0)
	(goal unit-goal knight)
	(players-unit-type-count any-enemy spearman-line > 6)
	(building-type-count-total archery-range < 1)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal archery-range)
	(enable-timer increase-town-size-timer 3)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

[Next page](rules_v1_25.md)
