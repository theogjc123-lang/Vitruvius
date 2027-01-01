# For the next class: real rules of real AIs, to read, write, change and mend, page 23 of 25

### 1551

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `combi` is `yes`
> - the goal `allow-advancing` is `yes`
> - at least one of these:
>   - the goal `end-age` is `castle-age`
>   - the goal `end-age` is `imperial-age`
> - `castle-age` can be researched now if the saved resources count
>
> then:
>
> - free the saved food
> - free the saved gold
> - research `castle-age`
>
> Already defined in my file: `combi`, `yes`, `allow-advancing`, `end-age`.

**Vitruvius:** ```per
(defrule
	(goal combi yes)
	(goal allow-advancing yes)
	(or
		(goal end-age castle-age)
		(goal end-age imperial-age)
	)
	(can-research-with-escrow castle-age)
=>
	(release-escrow food)
	(release-escrow gold)
	(research castle-age)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1552

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(can-research ri-gold-shaft-mining)
> =>
> 	(research ri-gold-shaft-mining)
> )
> ```

**Vitruvius:** When all of this is true:

- `ri-gold-shaft-mining` can be researched now

then:

- research `ri-gold-shaft-mining`

---

### 1553

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
> 	(goal strategy-goal flush)
> 	(goal nr-map-goal 1)
> =>
> 	(set-goal unit-goal archer)
> 	(set-goal control-goal 0)
> 	(set-goal ranged-unit-type-goal archer)
> 	(set-goal strategy-goal boom)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
	(goal strategy-goal flush)
	(goal nr-map-goal 1)
=>
	(set-goal unit-goal archer)
	(set-goal control-goal 0)
	(set-goal ranged-unit-type-goal archer)
	(set-goal strategy-goal boom)
	(disable-self)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1554

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-strategy` is `default`
> - the goal `gl-current-age` is at least `gv-feudal-up`
> - I have more than 90 civilians
> - the constant `gv-pocket-value` is `FLANK`
> - I have more than 2 finished `town-center`
> - the goal `gl-enemy-skirmisher-count` is above 17
> - the goal `gl-enemy-archer-count` is below 10
>
> then:
>
> - set the goal `gl-advanced-cavalry` to `LC`
>
> Already defined in my file: `gl-unit-selection-block`, `gl-strategy`, `default`, `gl-current-age`, `gv-feudal-up`, `gv-pocket-value`, `FLANK`, `gl-enemy-skirmisher-count`, `gl-enemy-archer-count`, `gl-advanced-cavalry`, `LC`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(civilian-population > 90)
	(up-compare-const gv-pocket-value == FLANK)
	(building-type-count town-center > 2)
	(up-compare-goal gl-enemy-skirmisher-count > 17)
	(up-compare-goal gl-enemy-archer-count < 10)
=>
	(set-goal gl-advanced-cavalry LC)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1555

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether the game has lasted more than 6872 seconds (114 minutes 32).
>
> ```per
> (defrule
> 	(player-in-game every-ally)
> 	(game-time 6872)
> 	(game-time < 8500)
> 	(population > almost-full-pop)
> 	(players-population focus-player > almost-full-pop)
> 	(up-compare-goal gl-gold-income-per-minute > 700)
> =>
> 	(chat-to-all "I'm still full of power!")
> 	(disable-self)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 6872)`.

```per
(defrule
	(player-in-game every-ally)
	(game-time > 6872)
	(game-time < 8500)
	(population > almost-full-pop)
	(players-population focus-player > almost-full-pop)
	(up-compare-goal gl-gold-income-per-minute > 700)
=>
	(chat-to-all "I'm still full of power!")
	(disable-self)
)
```

I have read it, not run it.

---

### 1556

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-current-age` is `gv-feudal-up`
> - the goal `gl-strategy` is `default`
> - I have more than 400 wood
> - I have less than 300 gold
>
> then:
>
> - add 1 to the strategic number `sn-food-gatherer-percentage`
> - take 8 from the strategic number `sn-wood-gatherer-percentage`
> - add 7 to the strategic number `sn-gold-gatherer-percentage`
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`, `gl-strategy`, `default`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-feudal-up)
	(goal gl-strategy default)
	(wood-amount > 400)
	(gold-amount < 300)
=>
	(up-modify-sn sn-food-gatherer-percentage c:+ 1)
	(up-modify-sn sn-wood-gatherer-percentage c:- 8)
	(up-modify-sn sn-gold-gatherer-percentage c:+ 7)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1557

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(goal gl-advanced-archery heavy-cannoneers)
> 	(up-compare-goal gl-enemy-spearman-count < 40)
> 	(up-compare-goal gl-enemy-camelry-count < 23)
> =>
> 	(set-goal gl-advanced-archery medium-cannoneers)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-advanced-archery` is `heavy-cannoneers`
- the goal `gl-enemy-spearman-count` is below 40
- the goal `gl-enemy-camelry-count` is below 23

then:

- set the goal `gl-advanced-archery` to `medium-cannoneers`

`gl-advanced-archery`, `heavy-cannoneers`, `gl-enemy-spearman-count`, `gl-enemy-camelry-count`, `medium-cannoneers`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1558

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-dark)
> 	(wood-amount > 150)
> 	(building-type-count-total dock > 0)
> 	(unit-type-count villager-food < 11)
> 	(food-amount < 500)
> 	(building-type-count-total farm g:< gl-max-farm-count)
> =>
> 	(set-goal gl-farming 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(goal gl-current-age gv-dark)
	(wood-amount > 150)
	(building-type-count-total dock > 0)
	(unit-type-count villager-food < 11)
	(food-amount < 500)
	(building-type-count-total farm g:< gl-max-farm-count)
=>
	(set-goal gl-farming 1)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1559

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-strategy` is `dm-palas`
> - the market pays less than 65 gold for food
>
> then:
>
> - set the goal `gl-dm-food-to-sell` to 0
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-strategy`, `dm-palas`, `gl-dm-food-to-sell`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy dm-palas)
	(commodity-selling-price food < 65)
=>
	(set-goal gl-dm-food-to-sell 0)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1560

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(current-age == imperial-age)
> 	(building-type-count-total castle > 0)
> 	(building-type-count-total watch-tower-line < build-towers-in-imperial-age)
> =>
> 	(build watch-tower-line)
> 	(chat-local-to-self "Building: Tower")
> )
> ```

**Vitruvius:** It gives the order without asking whether it can be obeyed. `(can-build watch-tower-line)` belongs among the conditions: it asks for the price, the age and the building at once.

```per
(defrule
	(current-age == imperial-age)
	(building-type-count-total castle > 0)
	(building-type-count-total watch-tower-line < build-towers-in-imperial-age)
	(can-build watch-tower-line)
=>
	(build watch-tower-line)
	(chat-local-to-self "Building: Tower")
)
```

I have read it, not run it.

---

### 1561

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - all of these:
>     - the strategic number `sn-minimum-water-body-size-for-dock` is at least `water-mixed`
>     - I am before the Castle Age
>   - all of these:
>     - I am in the Castle Age
>     - I have exactly 0 of `villager-stone` alive
> - the goal `unit-goal` is `my-unique-unit-line`
> - I have exactly 0 of `castle`, those under construction included
>
> then:
>
> - set the goal `unit-goal` to `eagle-warrior`
>
> Already defined in my file: `water-mixed`, `unit-goal`.

**Vitruvius:** ```per
(defrule
	(or
		(and
			(strategic-number sn-minimum-water-body-size-for-dock >= water-mixed)
			(current-age < castle-age)
		)
		(and
			(current-age == castle-age)
			(unit-type-count villager-stone == 0)
		)
	)
	(goal unit-goal my-unique-unit-line)
	(building-type-count-total castle == 0)
=>
	(set-goal unit-goal eagle-warrior)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1562

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(current-age-time <= 120)
> 	(or
> 		(building-type-count-total town-center > 2)
> 		(stone-amount < 100)
> 	)
> 	(up-compare-goal gl-current-age >= gv-castle)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 58)
> 	(set-strategic-number sn-wood-gatherer-percentage 36)
> 	(set-strategic-number sn-gold-gatherer-percentage 0)
> )
> ```

**Vitruvius:** When all of this is true:

- I have been in this age for at most 120 seconds (2 minutes)
- at least one of these:
  - I have more than 2 of `town-center`, those under construction included
  - I have less than 100 stone
- the goal `gl-current-age` is at least `gv-castle`

then:

- set the strategic number `sn-food-gatherer-percentage` to 58
- set the strategic number `sn-wood-gatherer-percentage` to 36
- set the strategic number `sn-gold-gatherer-percentage` to 0

`gl-current-age`, `gv-castle`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1563

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(players-military-population focus-player > 2)
> 	(game-time > 360)
> 	(gold-amount >= 50)
> 	(research-available ri-loom)
> =>
> 	(set-strategic-number sn-enable-training-queue 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(players-military-population focus-player > 2)
	(game-time > 360)
	(gold-amount >= 50)
	(research-available ri-loom)
=>
	(set-strategic-number sn-enable-training-queue 0)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1564

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the game has lasted more than what stands in the goal `gl-military-rating-time` seconds
>
> then:
>
> - set the goal `gl-military-rating` to 0
>
> Already defined in my file: `gl-military-rating-time`, `gl-military-rating`.

**Vitruvius:** ```per
(defrule
	(game-time g:> gl-military-rating-time)
=>
	(set-goal gl-military-rating 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1565

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(not (death-match-game))
> 	(building-type-count town-center > 0)
> =>
> 	(enable-timer civ-explore-timer 75)
> 	(set-goal civ-explore-goal food)
> 	(chat-local-to-self "search for food as chinese")
> 	(disable-self)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(not (death-match-game))
	(building-type-count town-center > 0)
=>
	(enable-timer civ-explore-timer 75)
	(set-goal civ-explore-goal food)
	(chat-local-to-self "search for food as chinese")
	(disable-self)
)
```

I have read it, not run it.

---

### 1566

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - at least one of these:
>   - the game has lasted more than 2700 seconds (45 minutes)
>   - at least one of these:
>     - I have exactly 0 of `mangonel-line` alive
>     - the focus player has exactly 0 of `mangonel-line`, as far as I have seen
>
> then:
>
> - skip the next 7 rules of the file

**Vitruvius:** ```per
(defrule
	(or
		(game-time > 2700)
		(or
			(unit-type-count mangonel-line == 0)
			(players-unit-type-count focus-player mangonel-line == 0)
		)
	)
=>
	(up-jump-rule 7)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1567

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(current-age <= castle-age)
> 	(goal POSITION FLANK)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(up-compare-goal gl-current-age <= gv-castle)
> 	(players-military-population focus-player > 4)
> 	(players-current-age any-enemy == feudal-age)
> =>
> 	(set-goal gl-eagles flush-counter-eagles)
> 	(set-strategic-number sn-enemy-sighted-response-distance 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Castle Age or earlier
- the goal `POSITION` is `FLANK`
- the goal `gl-current-age` is at least `gv-feudal-up`
- the goal `gl-current-age` is at most `gv-castle`
- the focus player has more than 4 soldiers
- some enemy is in the Feudal Age

then:

- set the goal `gl-eagles` to `flush-counter-eagles`
- set the strategic number `sn-enemy-sighted-response-distance` to 0
- switch this rule off, so that it works only once

`POSITION`, `FLANK`, `gl-current-age`, `gv-feudal-up`, `gv-castle`, `gl-eagles` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1568

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-dark-up)
> 	(goal gl-FC-type gv-2-villagers)
> 	(up-compare-const all-techs-enabled == 0)
> =>
> 	(set-goal gl-FC-type gv-0-villagers)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(goal gl-current-age gv-dark-up)
	(goal gl-FC-type gv-2-villagers)
	(up-compare-const all-techs-enabled == 0)
=>
	(set-goal gl-FC-type gv-0-villagers)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1569

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - `ri-stone-shaft-mining` can be researched now
>
> then:
>
> - research `ri-stone-shaft-mining`
> - say "Researching stone shaft mining." to the allies

**Vitruvius:** ```per
(defrule
	(can-research ri-stone-shaft-mining)
=>
	(research ri-stone-shaft-mining)
	(chat-to-allies "Researching stone shaft mining.")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1570

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(unit-type-count trade-cart > 20)
> 	(goal anti-cavalry-threat-goal 1)
> 	(goal control-goal militiaman-line)
> =>
> 	(set-goal control-goal 0)
> 	(set-goal ranged-unit-type-goal scorpion)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(unit-type-count trade-cart > 20)
	(goal anti-cavalry-threat-goal 1)
	(goal control-goal militiaman-line)
=>
	(set-goal control-goal 0)
	(set-goal ranged-unit-type-goal scorpion)
)
```

I have read it, not run it.

---

### 1571

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `g-multiple-town-centers` is `gv-done`
> - I have exactly 0 of `stable`, those under construction included
> - `stable` can be built now
>
> then:
>
> - build `stable`
> - write "Building: Stable" on my own screen only
>
> Already defined in my file: `g-multiple-town-centers`, `gv-done`.

**Vitruvius:** ```per
(defrule
	(goal g-multiple-town-centers gv-done)
	(building-type-count-total stable == 0)
	(can-build stable)
=>
	(build stable)
	(chat-local-to-self "Building: Stable")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1572

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(players-civ focus-player celtic)
> 	(up-compare-const gv-maximum-age == imperial-age)
> =>
> 	(set-goal gl-advanced-archery 0)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-unit-selection-block` is not 1
- the goal `gl-strategy` is `default`
- the focus player plays `celtic`
- the constant `gv-maximum-age` is `imperial-age`

then:

- set the goal `gl-advanced-archery` to 0

`gl-unit-selection-block`, `gl-strategy`, `default`, `gv-maximum-age`, `gl-advanced-archery`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1573

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-feudal-up)
> 	(goal gl-strategy default)
> 	(goal gl-advanced-cavalry heavy-knights)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 40)
> 	(set-strategic-number sn-wood-gatherer-percentage 43)
> 	(set-strategic-number sn-gold-gatherer-percentage 17)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-feudal-up)
	(goal gl-strategy default)
	(goal gl-advanced-cavalry heavy-knights)
=>
	(set-strategic-number sn-food-gatherer-percentage 40)
	(set-strategic-number sn-wood-gatherer-percentage 43)
	(set-strategic-number sn-gold-gatherer-percentage 17)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1574

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have more than 4 finished `mining-camp`
> - the nearest stone lies less than 30 tiles from a drop site
> - the nearest stone lies more than the strategic number `sn-maximum-stone-drop-distance` tiles from a drop site
> - I have fewer than `preferred-TC-number` of `town-center`, those under construction included
> - I have less than 100 stone
> - the strategic number `sn-stone-gatherer-percentage` is above 3
>
> then:
>
> - set the strategic number `sn-maximum-stone-drop-distance` to 30
>
> Already defined in my file: `preferred-TC-number`.

**Vitruvius:** ```per
(defrule
	(building-type-count mining-camp > 4)
	(dropsite-min-distance stone < 30)
	(dropsite-min-distance stone s:> sn-maximum-stone-drop-distance)
	(building-type-count-total town-center < preferred-TC-number)
	(stone-amount < 100)
	(strategic-number sn-stone-gatherer-percentage > 3)
=>
	(set-strategic-number sn-maximum-stone-drop-distance 30)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1575

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal g-age-status gv-advancing-to-feudal)
> 	(research-available feudal-age)
> =>
> 	(chat-to-allies "Age research misfire!")
> 	(set-goal g-age-status gv-dark-age)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal g-age-status gv-advancing-to-feudal)
	(research-available feudal-age)
=>
	(chat-to-allies "Age research misfire!")
	(set-goal g-age-status gv-dark-age)
)
```

I have read it, not run it.

---

### 1576

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-enemy-gunpowder-count` is below 4
> - the goal `gl-enemy-archer-count` is below 35
> - at least one of these:
>   - the goal `gl-enemy-archer-count` is below 16
>   - all of these:
>     - I have more than 17 of `anti-skirmisher-unit`, those in training included
>     - the goal `gl-skirmisher-count-total` is above 20
> - I have at least 10 of `anti-skirmisher-unit`, those in training included
>
> then:
>
> - skip the next 3 rules of the file
>
> Already defined in my file: `gl-enemy-gunpowder-count`, `gl-enemy-archer-count`, `anti-skirmisher-unit`, `gl-skirmisher-count-total`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-enemy-gunpowder-count < 4)
	(up-compare-goal gl-enemy-archer-count < 35)
	(or
		(up-compare-goal gl-enemy-archer-count < 16)
		(and
			(unit-type-count-total anti-skirmisher-unit > 17)
			(up-compare-goal gl-skirmisher-count-total > 20)
		)
	)
	(unit-type-count-total anti-skirmisher-unit >= 10)
=>
	(up-jump-rule 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1577

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(current-age >= castle-age)
> 	(goal increase-town-size-goal 0)
> 	(building-type-count-total town-center >= tc-level-three)
> 	(goal save-wood-goal 0)
> 	(or
> 		(building-type-count-total town-center >= tc-level-four)
> 		(building-type-count-total siege-workshop == 0)
> 	)
> 	(building-type-count-total siege-workshop < 3)
> 	(wood-amount >= 200)
> =>
> 	(set-goal increase-town-size-goal siege-workshop)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Castle Age or later
- the goal `increase-town-size-goal` is 0
- I have at least `tc-level-three` of `town-center`, those under construction included
- the goal `save-wood-goal` is 0
- at least one of these:
  - I have at least `tc-level-four` of `town-center`, those under construction included
  - I have exactly 0 of `siege-workshop`, those under construction included
- I have fewer than 3 of `siege-workshop`, those under construction included
- I have at least 200 wood

then:

- set the goal `increase-town-size-goal` to `siege-workshop`
- start the timer `increase-town-size-timer` with 3 seconds

`increase-town-size-goal`, `tc-level-three`, `save-wood-goal`, `tc-level-four`, `increase-town-size-timer`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1578

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-anti-trush` is `YES`
>
> then:
>
> - skip the next 4 rules of the file
>
> Already defined in my file: `gl-anti-trush`, `YES`.

**Vitruvius:** ```per
(defrule
	(goal gl-anti-trush YES)
=>
	(up-jump-rule 4)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1579

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I have more than 0 of `town-center`, those under construction included
> - at least one of these:
>   - my houses have room for fewer than 3 more
>   - all of these:
>     - my population is more than 11
>     - my houses have room for fewer than 5 more
> - the population limit leaves room for more than 0 more
>
> then:
>
> - set the goal `housing-goal` to 1
>
> Already defined in my file: `housing-goal`.

**Vitruvius:** ```per
(defrule
	(building-type-count-total town-center > 0)
	(or
		(housing-headroom < 3)
		(and
			(population > 11)
			(housing-headroom < 5)
		)
	)
	(population-headroom > 0)
=>
	(set-goal housing-goal 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1580

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(strategic-number sn-minimum_water-body-size-for-dock < water-islands)
> 	(or
> 		(goal nr-map-goal 1)
> 		(building-type-count castle > 0)
> 	)
> 	(game-time > 17)
> 	(game-time < 60)
> =>
> 	(set-goal unit-goal my-unique-unit-line)
> 	(set-goal control-goal 0)
> 	(set-goal ranged-unit-type-goal 0)
> 	(set-goal strategy-goal boom)
> 	(set-goal uu-up-goal 1)
> 	(disable-self)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(or
		(goal nr-map-goal 1)
		(building-type-count castle > 0)
	)
	(game-time > 17)
	(game-time < 60)
=>
	(set-goal unit-goal my-unique-unit-line)
	(set-goal control-goal 0)
	(set-goal ranged-unit-type-goal 0)
	(set-goal strategy-goal boom)
	(set-goal uu-up-goal 1)
	(disable-self)
)
```

I have read it, not run it.

---

### 1581

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `g-tsa` is `gv-on`
> - `ri-murder-holes` is researched
> - `castle` can be built now
>
> then:
>
> - build `castle` near the enemy
>
> Already defined in my file: `g-tsa`, `gv-on`.

**Vitruvius:** ```per
(defrule
	(goal g-tsa gv-on)
	(research-completed ri-murder-holes)
	(can-build castle)
=>
	(build-forward castle)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1582

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(up-compare-const gv-aofe-game == 0)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(building-type-count-total castle == 0)
> 	(stone-amount < castle-stone)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 10)
> 	(set-strategic-number sn-wood-gatherer-percentage 47)
> 	(set-strategic-number sn-gold-gatherer-percentage 9)
> 	(set-strategic-number sn-stone-gatherer-percentage 33)
> )
> ```

**Vitruvius:** When all of this is true:

- the constant `gv-aofe-game` is 0
- the goal `gl-current-age` is at least `gv-feudal-up`
- I have exactly 0 of `castle`, those under construction included
- I have less than `castle-stone` stone

then:

- set the strategic number `sn-food-gatherer-percentage` to 10
- set the strategic number `sn-wood-gatherer-percentage` to 47
- set the strategic number `sn-gold-gatherer-percentage` to 9
- set the strategic number `sn-stone-gatherer-percentage` to 33

`gv-aofe-game`, `gl-current-age`, `gv-feudal-up`, `castle-stone`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1583

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal gl-eagles heavy-eagles)
> 	(research-completed ri-forging)
> 	(can-research-with-escrow ri-plate-mail)
> =>
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(research ri-plate-mail)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-eagles heavy-eagles)
	(research-completed ri-forging)
	(can-research-with-escrow ri-plate-mail)
=>
	(release-escrow food)
	(release-escrow gold)
	(research ri-plate-mail)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1584

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-strategy` is `mongol-boom`
> - I am in the Castle Age or later
> - the game has lasted more than 3000 seconds (50 minutes)
> - at least one of these:
>   - the game has lasted more than 3600 seconds (60 minutes)
>   - all of these:
>     - the goal `gl-trade-unit-count-total` is below 13
>     - I have less than 150 gold
>
> then:
>
> - set the goal `gl-strategy` to `default`
>
> Already defined in my file: `gl-strategy`, `mongol-boom`, `gl-trade-unit-count-total`, `default`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy mongol-boom)
	(current-age >= castle-age)
	(game-time > 3000)
	(or
		(game-time > 3600)
		(and
			(up-compare-goal gl-trade-unit-count-total < 13)
			(gold-amount < 150)
		)
	)
=>
	(set-goal gl-strategy default)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1585

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(game-time > 1200)
> 	(or
> 		(up-compare-goal gl-toughest-fought-enemy-military > 14)
> 		(soldier-count < 35)
> 	)
> 	(strategic-number sn-number_explore-groups > 9)
> =>
> 	(set-strategic-number sn-number_explore-groups 1)
> 	(set-strategic-number sn-total-number-explorers 1)
> 	(up-reset-scouts)
> )
> ```

**Vitruvius:** `sn-number_explore-groups` is not a strategic number. It is called `sn-number-explore-groups`.

```per
(defrule
	(game-time > 1200)
	(or
		(up-compare-goal gl-toughest-fought-enemy-military > 14)
		(soldier-count < 35)
	)
	(strategic-number sn-number-explore-groups > 9)
=>
	(set-strategic-number sn-number-explore-groups 1)
	(set-strategic-number sn-total-number-explorers 1)
	(up-reset-scouts)
)
```

I have read it, not run it.

---

### 1586

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - this is not so:
>   - `ri-bracer` is open to my civilization and its requirements are met
> - `ri-chemistry` can be researched now
>
> then:
>
> - research `ri-chemistry`

**Vitruvius:** ```per
(defrule
	(not (research-available ri-bracer))
	(can-research ri-chemistry)
=>
	(research ri-chemistry)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1587

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(goal g-age-status gv-dark-age)
> 	(unit-type-count-total villager >= max-num-dark-villagers)
> 	(goal g-train-villager gv-yes)
> =>
> 	(set-goal g-train-villager gv-no)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `g-age-status` is `gv-dark-age`
- I have at least `max-num-dark-villagers` of `villager`, those in training included
- the goal `g-train-villager` is `gv-yes`

then:

- set the goal `g-train-villager` to `gv-no`

`g-age-status`, `gv-dark-age`, `max-num-dark-villagers`, `g-train-villager`, `gv-yes`, `gv-no`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1588

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-mixed`
>
> then:
>
> - skip the next 13 rules of the file
>
> Already defined in my file: `water-mixed`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
=>
	(up-jump-rule 13)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1589

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - always
>
> then:
>
> - set the goal `g-age-status` to `gv-dark-age`
> - set the goal `g-tsa` to `gv-off`
> - start the timer `t-gather-idle-soldiers` with `tv-gather-idle-soldiers` seconds
> - set the goal `g-train-villager` to `gv-yes`
> - set the goal `g-train-sword` to `gv-yes`
> - set the goal `g-train-spear` to `gv-no`
> - set the goal `g-train-skirm` to `gv-no`
> - set the goal `g-train-knight` to `gv-no`
> - set the goal `g-want-next-age` to `gv-no`
> - set the goal `g-need-siege` to `gv-no`
> - set the goal `g-time-to-train` to `gv-ttt-sword`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `g-age-status`, `gv-dark-age`, `g-tsa`, `gv-off`, `t-gather-idle-soldiers`, `tv-gather-idle-soldiers`, `g-train-villager`, `gv-yes`, `g-train-sword`, `g-train-spear`, `gv-no`, `g-train-skirm`, `g-train-knight`, `g-want-next-age`, `g-need-siege`, `g-time-to-train`, `gv-ttt-sword`.

**Vitruvius:** ```per
(defrule
	(true)
=>
	(set-goal g-age-status gv-dark-age)
	(set-goal g-tsa gv-off)
	(enable-timer t-gather-idle-soldiers tv-gather-idle-soldiers)
	(set-goal g-train-villager gv-yes)
	(set-goal g-train-sword gv-yes)
	(set-goal g-train-spear gv-no)
	(set-goal g-train-skirm gv-no)
	(set-goal g-train-knight gv-no)
	(set-goal g-want-next-age gv-no)
	(set-goal g-need-siege gv-no)
	(set-goal g-time-to-train gv-ttt-sword)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1590

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(nand
> 		(civ-selected mayan)
> 		(building-type-count house < 2)
> 	)
> 	(up-compare-goal gl-my-villager-count-total < 50)
> 	(civilian-population < 70)
> 	(current-age == imperial-age)
> 	(up-modify-sn sn-enable-training-queue c:+ 1)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(nand
		(civ-selected mayan)
		(building-type-count house < 2)
	)
	(up-compare-goal gl-my-villager-count-total < 50)
	(civilian-population < 70)
	(current-age == imperial-age)
=>
	(up-modify-sn sn-enable-training-queue c:+ 1)
)
```

I have read it, not run it.

---

### 1591

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I have less than 200 wood
> - I have less than 200 food
> - the goal `gl-available-gold-amount` is above 400
>
> then:
>
> - take 10 from the goal `gl-gold-gp-points`
>
> Already defined in my file: `gl-available-gold-amount`, `gl-gold-gp-points`.

**Vitruvius:** ```per
(defrule
	(wood-amount < 200)
	(food-amount < 200)
	(up-compare-goal gl-available-gold-amount > 400)
=>
	(up-modify-goal gl-gold-gp-points c:- 10)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1592

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> 	(random-number < 40)
> 	(goal nr-map-goal 1)
> 	(game-time > 13)
> 	(or
> 		(goal position-goal pocket)
> 		(goal nr-map-goal 1)
> 	)
> =>
> 	(set-goal unit-goal archer)
> 	(set-goal control-goal 0)
> 	(set-goal strategy-goal boom)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
- the random number is below 40
- the goal `nr-map-goal` is 1
- the game has lasted more than 13 seconds
- at least one of these:
  - the goal `position-goal` is `pocket`
  - the goal `nr-map-goal` is 1

then:

- set the goal `unit-goal` to `archer`
- set the goal `control-goal` to 0
- set the goal `strategy-goal` to `boom`
- switch this rule off, so that it works only once

`water-islands`, `nr-map-goal`, `position-goal`, `pocket`, `unit-goal`, `control-goal` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1593

> **They ask:** Change one thing: it should ask whether I have more than 2100 food.
>
> ```per
> (defrule
> 	(game-time > 1200)
> 	(current-age >= imperial-age)
> 	(food-amount > 2000)
> 	(gold-amount < 1250)
> 	(population > eighty-five-percent-pop)
> 	(can-sell-commodity food)
> 	(commodity-buying-price wood < 120)
> =>
> 	(sell-commodity food)
> 	(chat-local-to-self "sell excess food")
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time > 1200)
	(current-age >= imperial-age)
	(food-amount > 2100)
	(gold-amount < 1250)
	(population > eighty-five-percent-pop)
	(can-sell-commodity food)
	(commodity-buying-price wood < 120)
=>
	(sell-commodity food)
	(chat-local-to-self "sell excess food")
)
```

The condition was "I have more than 2000 food". Only its number has changed, from 2000 to 2100.

---

### 1594

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the population limit leaves room for more than 0 more
> - I have more than 1 of `barracks`, those under construction included
> - my houses have room for fewer than 40 more
> - at least one of these:
>   - my houses have room for fewer than 20 more
>   - I have more than 2 of `barracks`, those under construction included
>
> then:
>
> - set the goal `housing-goal` to 1
>
> Already defined in my file: `housing-goal`.

**Vitruvius:** ```per
(defrule
	(population-headroom > 0)
	(building-type-count-total barracks > 1)
	(housing-headroom < 40)
	(or
		(housing-headroom < 20)
		(building-type-count-total barracks > 2)
	)
=>
	(set-goal housing-goal 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1595

> **They ask:** Find the mistake in this rule, please. It should ask whether I have exactly 0 of `monastery`, those under construction included.
>
> ```per
> (defrule
> 	(building-type-count-total monastery 0)
> 	(goal increase-town-size-goal monastery)
> 	(can-build monastery)
> =>
> 	(build monastery)
> 	(set-goal increase-town-size-goal 2)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total monastery == 0)`.

```per
(defrule
	(building-type-count-total monastery == 0)
	(goal increase-town-size-goal monastery)
	(can-build monastery)
=>
	(build monastery)
	(set-goal increase-town-size-goal 2)
)
```

I have read it, not run it.

---

### 1596

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - always
>
> then:
>
> - nothing

**Vitruvius:** ```per
(defrule
	(true)
=>
	(do-nothing)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1597

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(or
> 		(goal gl-heavy-water-map YES)
> 		(strategic-number sn-minimum-water-body-size-for-dock == islands-map-water-style)
> 	)
> 	(game-time < 300)
> 	(strategic-number sn-percent-building-cancellation < 85)
> =>
> 	(set-strategic-number sn-percent-building-cancellation 85)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - the goal `gl-heavy-water-map` is `YES`
  - the strategic number `sn-minimum-water-body-size-for-dock` is `islands-map-water-style`
- the game has lasted less than 300 seconds (5 minutes)
- the strategic number `sn-percent-building-cancellation` is below 85

then:

- set the strategic number `sn-percent-building-cancellation` to 85

`gl-heavy-water-map`, `YES`, `islands-map-water-style`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1598

> **They ask:** Change one thing: it should ask whether I have fewer than 6 of `militiaman-line`, those in training included.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age <= gv-feudal)
> 	(or
> 		(goal gl-strategy flush)
> 		(and
> 			(goal gl-strategy scrush)
> 			(up-compare-goal gl-strategy-control != MEN-AT-ARMS)
> 		)
> 	)
> 	(goal gl-feudal-infantry 0)
> 	(unit-type-count-total militiaman-line < 4)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age <= gv-feudal)
	(or
		(goal gl-strategy flush)
		(and
			(goal gl-strategy scrush)
			(up-compare-goal gl-strategy-control != MEN-AT-ARMS)
		)
	)
	(goal gl-feudal-infantry 0)
	(unit-type-count-total militiaman-line < 6)
=>
	(up-jump-rule 1)
)
```

The condition was "I have fewer than 4 of `militiaman-line`, those in training included". Only its number has changed, from 4 to 6.

---

### 1599

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - this is not so:
>   - `eagle-warrior` is open to my civilization and its requirements are met
>
> then:
>
> - skip the next 3 rules of the file

**Vitruvius:** ```per
(defrule
	(not (unit-available eagle-warrior))
=>
	(up-jump-rule 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1600

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(goal g-train-spear gv-no)
> 	(or
> 		(players-unit-type-count any-enemy knight-line > 0)
> 		(or
> 			(players-unit-type-count any-enemy camel-line > 0)
> 			(or
> 				(players-unit-type-count any-enemy war-elephant-line > 0)
> 				(or
> 					(players-unit-type-count any-enemy cataphract-line > 0)
> 					(or
> 						(players-unit-type-count any-enemy tarkan-line > 0)
> 						(or
> 							(players-unit-type-count any-enemy conquistador-line > 0)
> 							(players-unit-type-count any-enemy war-wagon-line > 0)
> 						)
> 					)
> 				)
> 			)
> 		)
> 	)
> 	(set-goal g-train-spear gv-yes)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(goal g-train-spear gv-no)
	(or
		(players-unit-type-count any-enemy knight-line > 0)
		(or
			(players-unit-type-count any-enemy camel-line > 0)
			(or
				(players-unit-type-count any-enemy war-elephant-line > 0)
				(or
					(players-unit-type-count any-enemy cataphract-line > 0)
					(or
						(players-unit-type-count any-enemy tarkan-line > 0)
						(or
							(players-unit-type-count any-enemy conquistador-line > 0)
							(players-unit-type-count any-enemy war-wagon-line > 0)
						)
					)
				)
			)
		)
	)
=>
	(set-goal g-train-spear gv-yes)
)
```

I have read it, not run it.

---

### 1601

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game has lasted less than 1500 seconds (25 minutes)
> - the goal `MILITARY` is 0
> - the goal `gl-current-age` is at most `gv-castle`
> - the target player is in the Imperial Age
> - the target player has been in this age for less than 10 seconds
>
> then:
>
> - say "hax" to everyone
> - switch this rule off, so that it works only once
>
> Already defined in my file: `MILITARY`, `gl-current-age`, `gv-castle`.

**Vitruvius:** ```per
(defrule
	(game-time < 1500)
	(goal MILITARY 0)
	(up-compare-goal gl-current-age <= gv-castle)
	(players-current-age target-player == imperial-age)
	(players-current-age-time target-player < 10)
=>
	(chat-to-all "hax")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1602

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(current-age == castle-age)
> =>
> 	(set-strategic-number sn-preferred-mill-placement 2)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Castle Age

then:

- set the strategic number `sn-preferred-mill-placement` to 2
- switch this rule off, so that it works only once

---

### 1603

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(or
> 		(current-age > castle-age)
> 		(goal g-age-status gv-advancing-to-imperial)
> 	)
> 	(can-research ri-squires)
> =>
> 	(research ri-squires)
> )
> ```

**Vitruvius:** ```per
(defrule
	(or
		(current-age > castle-age)
		(goal g-age-status gv-advancing-to-imperial)
	)
	(can-research ri-squires)
=>
	(research ri-squires)
	(chat-local-to-self "researching")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1604

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I am in the Imperial Age
> - `ri-murder-holes` can be researched now
>
> then:
>
> - research `ri-murder-holes`

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
	(can-research ri-murder-holes)
=>
	(research ri-murder-holes)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1605

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(building-type-count town-center > 0)
> 	(current-age >= castle-age)
> 	(goal increase-town-size-goal town-center)
> 	(strategic-number sn-minimum_water-body-size-for-dock < water-islands)
> 	(goal unit-goal archer)
> 	(goal strategy-goal rush)
> 	(players-building-type-count any-enemy watch-tower > 0)
> 	(building-type-count-total siege-workshop < 1)
> =>
> 	(set-goal increase-town-size-goal 0)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(building-type-count town-center > 0)
	(current-age >= castle-age)
	(goal increase-town-size-goal town-center)
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(goal unit-goal archer)
	(goal strategy-goal rush)
	(players-building-type-count any-enemy watch-tower > 0)
	(building-type-count-total siege-workshop < 1)
=>
	(set-goal increase-town-size-goal 0)
)
```

I have read it, not run it.

---

### 1606

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the focus player is human
> - the goal `gl-current-age` is `gv-feudal-up`
> - the goal `gl-enemy-cavalry-count` is above 2
> - at least one of these:
>   - I have fewer than 1 of `spearman-line`, those in training included
>   - the goal `gl-enemy-cavalry-count` is above 3
> - I have fewer than 2 of `spearman-line`, those in training included
> - `spearman-line` can be trained now
>
> then:
>
> - train `spearman-line`
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`, `gl-enemy-cavalry-count`.

**Vitruvius:** ```per
(defrule
	(player-human focus-player)
	(goal gl-current-age gv-feudal-up)
	(up-compare-goal gl-enemy-cavalry-count > 2)
	(or
		(unit-type-count-total spearman-line < 1)
		(up-compare-goal gl-enemy-cavalry-count > 3)
	)
	(unit-type-count-total spearman-line < 2)
	(can-train spearman-line)
=>
	(train spearman-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1607

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(can-research ri-loom)
> 	(current-age > dark-age)
> =>
> 	(research ri-loom)
> )
> ```

**Vitruvius:** When all of this is true:

- `ri-loom` can be researched now
- I am later than the Dark Age

then:

- research `ri-loom`

---

### 1608

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(current-age >= castle-age)
> 	(or
> 		(goal increase-town-size-goal market)
> 		(goal increase-town-size-goal barracks)
> 	)
> 	(wood-amount < 400)
> 	(goal save-wood-goal 1)
> =>
> 	(set-goal increase-town-size-goal 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(or
		(goal increase-town-size-goal market)
		(goal increase-town-size-goal barracks)
	)
	(wood-amount < 400)
	(goal save-wood-goal 1)
=>
	(set-goal increase-town-size-goal 0)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1609

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - `castle-age` can be researched now
>
> then:
>
> - research `castle-age`

**Vitruvius:** ```per
(defrule
	(can-research castle-age)
=>
	(research castle-age)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1610

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(current-age == feudal-age)
> 	(current-age-time > 90)
> =>
> 	(set-strategic-number sn-max-town-size 16)
> )
> ```

**Vitruvius:** `sn-max-town-size` is not a strategic number. It is called `sn-maximum-town-size`.

```per
(defrule
	(current-age == feudal-age)
	(current-age-time > 90)
=>
	(set-strategic-number sn-maximum-town-size 16)
)
```

I have read it, not run it.

---

### 1611

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-advanced-archery` is `scorpions`
> - not all of these together:
>   - I have fewer than 4 finished `barracks`
>   - the goal `gl-advanced-infantry` is not 0
> - not all of these together:
>   - I have fewer than 4 finished `stable`
>   - the goal `gl-advanced-cavalry` is not 0
>
> then:
>
> - skip the next rule of the file
>
> Already defined in my file: `gl-advanced-archery`, `scorpions`, `gl-advanced-infantry`, `gl-advanced-cavalry`.

**Vitruvius:** ```per
(defrule
	(goal gl-advanced-archery scorpions)
	(nand
		(building-type-count barracks < 4)
		(up-compare-goal gl-advanced-infantry != 0)
	)
	(nand
		(building-type-count stable < 4)
		(up-compare-goal gl-advanced-cavalry != 0)
	)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1612

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(or
> 		(goal gl-advanced-trash YES)
> 		(goal gl-advanced-archery elite-skirmishers)
> 	)
> =>
> 	(up-modify-goal gl-food-gp-points c:+ 160)
> 	(up-modify-goal gl-wood-gp-points c:+ 160)
> 	(up-modify-goal gl-gold-gp-points c:+ 40)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - the goal `gl-advanced-trash` is `YES`
  - the goal `gl-advanced-archery` is `elite-skirmishers`

then:

- add 160 to the goal `gl-food-gp-points`
- add 160 to the goal `gl-wood-gp-points`
- add 40 to the goal `gl-gold-gp-points`

`gl-advanced-trash`, `YES`, `gl-advanced-archery`, `elite-skirmishers`, `gl-food-gp-points`, `gl-wood-gp-points` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1613

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-castle)
> 	(or
> 		(goal SLING 0)
> 		(strategic-number sn-minimum-water-body-size-for-dock == mixed-map-style)
> 	)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 35)
> 	(set-strategic-number sn-wood-gatherer-percentage 50)
> 	(set-strategic-number sn-gold-gatherer-percentage 15)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-castle)
	(or
		(goal SLING 0)
		(strategic-number sn-minimum-water-body-size-for-dock == mixed-map-style)
	)
=>
	(set-strategic-number sn-food-gatherer-percentage 35)
	(set-strategic-number sn-wood-gatherer-percentage 50)
	(set-strategic-number sn-gold-gatherer-percentage 15)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1614

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game has lasted more than 600 seconds (10 minutes)
> - I have more than 20 of `monk` alive
>
> then:
>
> - say "30 30" to everyone
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(game-time > 600)
	(unit-type-count monk > 20)
=>
	(chat-to-all "30 30")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1615

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I have more than 0 of `mill`, those under construction included.
>
> ```per
> (defrule
> 	(goal g-age-status gv-dark-age)
> 	(building-type-count-total mill 0)
> 	(building-type-count-total lumber-camp > 0)
> 	(or
> 		(building-type-count-total farm < 15)
> 		(idle-farm-count == 0)
> 	)
> 	(can-build farm)
> =>
> 	(build farm)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total mill > 0)`.

```per
(defrule
	(goal g-age-status gv-dark-age)
	(building-type-count-total mill > 0)
	(building-type-count-total lumber-camp > 0)
	(or
		(building-type-count-total farm < 15)
		(idle-farm-count == 0)
	)
	(can-build farm)
=>
	(build farm)
)
```

I have read it, not run it.

---

### 1616

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `enemy-fortifications-goal` is 1
> - I have fewer than 1 of `trebuchet-set` alive
> - I have fewer than 4 of `battering-ram-line` alive
>
> then:
>
> - set the goal `attack-goal` to 0
>
> Already defined in my file: `enemy-fortifications-goal`, `attack-goal`.

**Vitruvius:** ```per
(defrule
	(goal enemy-fortifications-goal 1)
	(unit-type-count trebuchet-set < 1)
	(unit-type-count battering-ram-line < 4)
=>
	(set-goal attack-goal 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1617

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(goal SLING 0)
> 	(up-compare-goal POSITION != POCKET)
> 	(goal gl-enemy-strategy EAGLERUSH)
> =>
> 	(set-goal gl-strategy-control MEN-AT-ARMS)
> 	(chat-to-player my-player-number "1Switch to m@a vs eagles")
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `SLING` is 0
- the goal `POSITION` is not `POCKET`
- the goal `gl-enemy-strategy` is `EAGLERUSH`

then:

- set the goal `gl-strategy-control` to `MEN-AT-ARMS`
- say "1Switch to m@a vs eagles" to my own player
- switch this rule off, so that it works only once

`SLING`, `POSITION`, `POCKET`, `gl-enemy-strategy`, `EAGLERUSH`, `gl-strategy-control` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1618

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(not (research-available ri-elite-eagle-warrior))
> 	(can-research my-unique-research)
> =>
> 	(research my-unique-research)
> )
> ```

**Vitruvius:** ```per
(defrule
	(not (research-available ri-elite-eagle-warrior))
	(can-research my-unique-research)
=>
	(research my-unique-research)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1619

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-strategy` is `eagle-monk-rush`
> - I am in the Imperial Age
> - this is not so:
>   - `ri-elite-eagle-warrior` is open to my civilization and its requirements are met
>
> then:
>
> - set the goal `gl-eagles` to `heavy-eagles`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-strategy`, `eagle-monk-rush`, `gl-eagles`, `heavy-eagles`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy eagle-monk-rush)
	(current-age == imperial-age)
	(not (research-available ri-elite-eagle-warrior))
=>
	(set-goal gl-eagles heavy-eagles)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1620

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(or
> 		(or
> 			(goal strategy-goal flush)
> 			(goal strategy-goal sling)
> 		)
> 		(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
> 	)
> 	(nor
> 		(unit-type-count villager < villager-feudal)
> 		(food-amount < 430)
> 	)
> =>
> 	(up-jump-rule 1)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(or
		(or
			(goal strategy-goal flush)
			(goal strategy-goal sling)
		)
		(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
	)
	(nor
		(unit-type-count villager < villager-feudal)
		(food-amount < 430)
	)
=>
	(up-jump-rule 1)
)
```

I have read it, not run it.

---

### 1621

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I am in the Imperial Age
> - I have more than 0 finished `castle`
> - I have at least `tc-level-three` of `town-center`, those under construction included
> - I have more than 20 of `villager` alive
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to `uu-food2`
> - set the strategic number `sn-wood-gatherer-percentage` to `uu-wood2`
> - set the strategic number `sn-gold-gatherer-percentage` to `uu-gold2`
> - set the strategic number `sn-stone-gatherer-percentage` to `uu-stone2`
>
> Already defined in my file: `tc-level-three`, `uu-food2`, `uu-wood2`, `uu-gold2`, `uu-stone2`.

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
	(building-type-count castle > 0)
	(building-type-count-total town-center >= tc-level-three)
	(unit-type-count villager > 20)
=>
	(set-strategic-number sn-food-gatherer-percentage uu-food2)
	(set-strategic-number sn-wood-gatherer-percentage uu-wood2)
	(set-strategic-number sn-gold-gatherer-percentage uu-gold2)
	(set-strategic-number sn-stone-gatherer-percentage uu-stone2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1622

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal nr-map-goal -1)
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
> 	(game-time > 15)
> 	(game-time < 60)
> 	(up-compare-goal strategy-goal != flush)
> 	(up-compare-goal control-goal != shot)
> =>
> 	(set-goal strategy-goal flush)
> 	(set-goal unit-goal archer)
> 	(set-goal ranged-unit-type-goal archer)
> 	(set-goal control-goal 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `nr-map-goal` is -1
- the strategic number `sn-minimum-water-body-size-for-dock` is below `water-mixed`
- the game has lasted more than 15 seconds
- the game has lasted less than 60 seconds (1 minute)
- the goal `strategy-goal` is not `flush`
- the goal `control-goal` is not `shot`

then:

- set the goal `strategy-goal` to `flush`
- set the goal `unit-goal` to `archer`
- set the goal `ranged-unit-type-goal` to `archer`
- set the goal `control-goal` to 0
- switch this rule off, so that it works only once

`nr-map-goal`, `water-mixed`, `strategy-goal`, `flush`, `control-goal`, `shot` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1623

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(goal TSA 0)
> 	(warboat-count g:> gl-boats-required-to-spreading)
> 	(up-compare-goal gl-unit-spreading-count < 7)
> 	(goal gl-unit-spreading NO)
> =>
> 	(set-goal gl-unit-spreading YES)
> 	(up-modify-goal gl-unit-spreading-count c:+ 1)
> 	(up-modify-goal gl-boats-required-to-spreading c:+ 8)
> 	(set-strategic-number sn-task-ungrouped-soldiers 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(goal TSA 0)
	(warboat-count g:> gl-boats-required-to-spreading)
	(up-compare-goal gl-unit-spreading-count < 7)
	(goal gl-unit-spreading NO)
=>
	(set-goal gl-unit-spreading YES)
	(up-modify-goal gl-unit-spreading-count c:+ 1)
	(up-modify-goal gl-boats-required-to-spreading c:+ 8)
	(set-strategic-number sn-task-ungrouped-soldiers 1)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1624

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I am later than the Dark Age
> - I have at least 100 of `villager`, those in training included
> - the goal `g-train-villager` is `gv-yes`
>
> then:
>
> - set the goal `g-train-villager` to `gv-no`
>
> Already defined in my file: `g-train-villager`, `gv-yes`, `gv-no`.

**Vitruvius:** ```per
(defrule
	(current-age > dark-age)
	(unit-type-count-total villager >= 100)
	(goal g-train-villager gv-yes)
=>
	(set-goal g-train-villager gv-no)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

[Next page](rules_v1_24.md)
