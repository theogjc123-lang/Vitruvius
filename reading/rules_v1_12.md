# For the next class: real rules of real AIs, to read, write, change and mend, page 12 of 25

### 776

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the population limit of the game is at least 150
> - I have fewer than 3 of `town-center`, those under construction included
> - the goal `gl-my-villager-count` is below 45
> - at least one of these:
>   - the goal `gl-trade-unit-count-total` is at least 2
>   - the goal `gl-my-villager-count` is below 10
> - the goal `gl-trade-unit-count-total` is at least 7
> - I have less than 375 wood
>
> then:
>
> - skip the next 4 rules of the file
>
> Already defined in my file: `gl-my-villager-count`, `gl-trade-unit-count-total`.

**Vitruvius:** ```per
(defrule
	(population-cap >= 150)
	(building-type-count-total town-center < 3)
	(up-compare-goal gl-my-villager-count < 45)
	(or
		(up-compare-goal gl-trade-unit-count-total >= 2)
		(up-compare-goal gl-my-villager-count < 10)
	)
	(up-compare-goal gl-trade-unit-count-total >= 7)
	(wood-amount < 375)
=>
	(up-jump-rule 4)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 777

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(or
> 		(and
> 			(goal gl-strategy grush)
> 			(and
> 				(warboat-count < 5)
> 				(up-compare-goal gl-target-navy-count > 0)
> 			)
> 		)
> 		(players-unit-type-count focus-player boarding-galley > 0)
> 	)
> =>
> 	(up-modify-goal gl-target-navy-count c:+ 2)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - all of these:
    - the goal `gl-strategy` is `grush`
    - all of these:
      - I have fewer than 5 warships
      - the goal `gl-target-navy-count` is above 0
  - the focus player has more than 0 of `boarding-galley`, as far as I have seen

then:

- add 2 to the goal `gl-target-navy-count`

`gl-strategy`, `grush`, `gl-target-navy-count`, `boarding-galley`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 778

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(goal strategy-goal boom)
> 	(or
> 		(goal unit-goal archer)
> 		(and
> 			(goal unit-goal scorpion)
> 			(research-completed ri-light-cavalry)
> 		)
> 	)
> 	(current-age-time < 600)
> 	(building-type-count-total town-center >= tc-level-three)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 42)
> 	(set-strategic-number sn-wood-gatherer-percentage 43)
> 	(set-strategic-number sn-gold-gatherer-percentage 15)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(goal strategy-goal boom)
	(or
		(goal unit-goal archer)
		(and
			(goal unit-goal scorpion)
			(research-completed ri-light-cavalry)
		)
	)
	(current-age-time < 600)
	(building-type-count-total town-center >= tc-level-three)
=>
	(set-strategic-number sn-food-gatherer-percentage 42)
	(set-strategic-number sn-wood-gatherer-percentage 43)
	(set-strategic-number sn-gold-gatherer-percentage 15)
	(set-strategic-number sn-stone-gatherer-percentage 0)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 779

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `g-resign` is `gv-yes`
>
> then:
>
> - delete one `watch-tower`
> - delete one `guard-tower`
> - delete one `keep`
> - delete one `bombard-tower`
> - delete one `castle`
>
> Already defined in my file: `g-resign`, `gv-yes`.

**Vitruvius:** ```per
(defrule
	(goal g-resign gv-yes)
=>
	(delete-building watch-tower)
	(delete-building guard-tower)
	(delete-building keep)
	(delete-building bombard-tower)
	(delete-building castle)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 780

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(current-age == dark-age)
> 	(building-type-count town-center > 0)
> 	(building-type-count-total mill == 0)
> 	(unit-type-count villager-hunter == 0)
> 	(unit-type-count sheep == 0)
> 	(unit-type-count scout-unit == 0)
> 	(building-type-count lumber-camp > 0)
> =>
> 	(build mill)
> 	(set-strategic-number sn-allow-adjacent-dropsites 0)
> )
> ```

**Vitruvius:** It gives the order without asking whether it can be obeyed. `(can-build mill)` belongs among the conditions: it asks for the price, the age and the building at once.

```per
(defrule
	(current-age == dark-age)
	(building-type-count town-center > 0)
	(building-type-count-total mill == 0)
	(unit-type-count villager-hunter == 0)
	(unit-type-count sheep == 0)
	(unit-type-count scout-unit == 0)
	(building-type-count lumber-camp > 0)
	(can-build mill)
=>
	(build mill)
	(set-strategic-number sn-allow-adjacent-dropsites 0)
)
```

I have read it, not run it.

---

### 781

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `unit-goal` is `my-unique-unit-line`
> - I have more than 1 of `castle`, those under construction included
> - I have more than 20 of `villager` alive
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to `uu-food2`
> - set the strategic number `sn-wood-gatherer-percentage` to `uu-wood2`
> - set the strategic number `sn-gold-gatherer-percentage` to `uu-gold2`
> - set the strategic number `sn-stone-gatherer-percentage` to `uu-stone2`
>
> Already defined in my file: `unit-goal`, `uu-food2`, `uu-wood2`, `uu-gold2`, `uu-stone2`.

**Vitruvius:** ```per
(defrule
	(goal unit-goal my-unique-unit-line)
	(building-type-count-total castle > 1)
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

### 782

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(game-time > 1200)
> 	(food-amount > 400)
> 	(gold-amount < 50)
> 	(wood-amount > 400)
> 	(unit-type-count trade-cart > 0)
> 	(unit-type-count trade-cart < max-trade-cart)
> 	(unit-type-count trade-cart < max-trade-pop)
> 	(unit-type-count trade-cart < 20)
> 	(can-sell-commodity food)
> =>
> 	(sell-commodity food)
> 	(chat-local-to-self "sell food")
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted more than 1200 seconds (20 minutes)
- I have more than 400 food
- I have less than 50 gold
- I have more than 400 wood
- I have more than 0 of `trade-cart` alive
- I have fewer than `max-trade-cart` of `trade-cart` alive
- I have fewer than `max-trade-pop` of `trade-cart` alive
- I have fewer than 20 of `trade-cart` alive
- the market will buy a lot of food from me

then:

- sell a lot of food
- write "sell food" on my own screen only

`max-trade-cart`, `max-trade-pop`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 783

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal gl-strategy eew-strategy)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(wood-amount < 235)
> 	(building-type-count-total farm > 30)
> 	(building-type-count-total barracks < 6)
> =>
> 	(set-goal gl-farming 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-strategy eew-strategy)
	(up-compare-goal gl-current-age >= gv-castle-up)
	(wood-amount < 235)
	(building-type-count-total farm > 30)
	(building-type-count-total barracks < 6)
=>
	(set-goal gl-farming 0)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 784

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I am in the Castle Age or later
> - the goal `increase-town-size-goal` is 0
> - at least one of these:
>   - the goal `strategy-goal` is `fast-imp`
>   - at least one of these:
>     - the goal `control-goal` is `shot`
>     - the goal `unit-goal` is `monk`
> - I have fewer than 1 of `siege-workshop`, those under construction included
> - I have at least 200 wood
>
> then:
>
> - set the goal `increase-town-size-goal` to `siege-workshop`
> - start the timer `increase-town-size-timer` with 3 seconds
>
> Already defined in my file: `increase-town-size-goal`, `strategy-goal`, `fast-imp`, `control-goal`, `shot`, `unit-goal`, `increase-town-size-timer`.

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(goal increase-town-size-goal 0)
	(or
		(goal strategy-goal fast-imp)
		(or
			(goal control-goal shot)
			(goal unit-goal monk)
		)
	)
	(building-type-count-total siege-workshop < 1)
	(wood-amount >= 200)
=>
	(set-goal increase-town-size-goal siege-workshop)
	(enable-timer increase-town-size-timer 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 785

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I have at most 50 food.
>
> ```per
> (defrule
> 	(can-research ri-loom)
> 	(food-amount 50)
> 	(unit-type-count-total villager > 10)
> 	(current-age == dark-age)
> =>
> 	(research ri-loom)
> )
> ```

**Vitruvius:** `food-amount` lacks its comparison. It has to say how it compares: `(food-amount <= 50)`.

```per
(defrule
	(can-research ri-loom)
	(food-amount <= 50)
	(unit-type-count-total villager > 10)
	(current-age == dark-age)
=>
	(research ri-loom)
)
```

I have read it, not run it.

---

### 786

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `escrow-purpose-goal` is `my-unique-research`
> - I have exactly 0 finished `castle`
>
> then:
>
> - free all saved resources
> - save 0 percent of the wood that comes in
> - save 0 percent of the gold that comes in
> - set the goal `escrow-purpose-goal` to 0
>
> Already defined in my file: `escrow-purpose-goal`.

**Vitruvius:** ```per
(defrule
	(goal escrow-purpose-goal my-unique-research)
	(building-type-count castle == 0)
=>
	(up-release-escrow)
	(set-escrow-percentage wood 0)
	(set-escrow-percentage gold 0)
	(set-goal escrow-purpose-goal 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 787

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal unit-goal cavalry-archer)
> 	(unit-type-count villager > 95)
> 	(building-type-count-total castle > 0)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 38)
> 	(set-strategic-number sn-wood-gatherer-percentage 33)
> 	(set-strategic-number sn-gold-gatherer-percentage 29)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `unit-goal` is `cavalry-archer`
- I have more than 95 of `villager` alive
- I have more than 0 of `castle`, those under construction included

then:

- set the strategic number `sn-food-gatherer-percentage` to 38
- set the strategic number `sn-wood-gatherer-percentage` to 33
- set the strategic number `sn-gold-gatherer-percentage` to 29
- set the strategic number `sn-stone-gatherer-percentage` to 0

`unit-goal`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 788

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(goal POSITION FLANK)
> 	(goal SLING 0)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(up-compare-goal gl-current-age <= gv-castle)
> 	(current-age-time < 420)
> 	(goal gl-panic-xbow-counter YES)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 28)
> 	(set-strategic-number sn-wood-gatherer-percentage 53)
> 	(set-strategic-number sn-gold-gatherer-percentage 19)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(goal POSITION FLANK)
	(goal SLING 0)
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(up-compare-goal gl-current-age <= gv-castle)
	(current-age-time < 420)
	(goal gl-panic-xbow-counter YES)
=>
	(set-strategic-number sn-food-gatherer-percentage 28)
	(set-strategic-number sn-wood-gatherer-percentage 53)
	(set-strategic-number sn-gold-gatherer-percentage 19)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 789

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I am in the Dark Age
> - at least one of these:
>   - I have fewer than `max-num-villagers-feudal-age` of `villager`, those in training included
>   - this is not so:
>     - `feudal-age` can be researched now
> - this is not so:
>   - `feudal-age` can be researched now
> - `villager` can be trained now
>
> then:
>
> - train `villager`
>
> Already defined in my file: `max-num-villagers-feudal-age`.

**Vitruvius:** ```per
(defrule
	(current-age == dark-age)
	(or
		(unit-type-count-total villager < max-num-villagers-feudal-age)
		(not (can-research feudal-age))
	)
	(not (can-research feudal-age))
	(can-train villager)
=>
	(train villager)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 790

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal gl-strategy eternal-drush)
> 	(gold-amount > 150)
> 	(strategic-number sn-gold-gatherer-percent > 3)
> =>
> 	(set-strategic-number sn-gold-gatherer-percent 3)
> )
> ```

**Vitruvius:** `sn-gold-gatherer-percent` is not a strategic number. It is called `sn-gold-gatherer-percentage`.

```per
(defrule
	(goal gl-strategy eternal-drush)
	(gold-amount > 150)
	(strategic-number sn-gold-gatherer-percentage > 3)
=>
	(set-strategic-number sn-gold-gatherer-percentage 3)
)
```

I have read it, not run it.

---

### 791

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I am in the Castle Age or later
> - the goal `g-unique-unit-type` is `gv-infantry`
> - the goal `g-train-unique` is `gv-no`
>
> then:
>
> - set the goal `g-train-unique` to `gv-yes`
>
> Already defined in my file: `g-unique-unit-type`, `gv-infantry`, `g-train-unique`, `gv-no`, `gv-yes`.

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(goal g-unique-unit-type gv-infantry)
	(goal g-train-unique gv-no)
=>
	(set-goal g-train-unique gv-yes)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 792

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-dark-up)
> 	(up-compare-goal gl-current-age <= gv-feudal)
> 	(or
> 		(building-type-count-total blacksmith > 0)
> 		(wood-amount > 360)
> 	)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 67)
> 	(set-strategic-number sn-wood-gatherer-percentage 33)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is at least `gv-dark-up`
- the goal `gl-current-age` is at most `gv-feudal`
- at least one of these:
  - I have more than 0 of `blacksmith`, those under construction included
  - I have more than 360 wood

then:

- set the strategic number `sn-food-gatherer-percentage` to 67
- set the strategic number `sn-wood-gatherer-percentage` to 33

`gl-current-age`, `gv-dark-up`, `gv-feudal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 793

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(building-type-count-total town-center < 3)
> 	(building-type-count-total town-center < preferred-TC-number)
> 	(strategic-number sn-stone-gatherer-percentage == 0)
> 	(stone-amount < 100)
> 	(can-buy-commodity stone)
> =>
> 	(buy-commodity stone)
> 	(chat-to-player my-player-number "Buy stone for TC")
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(building-type-count-total town-center < 3)
	(building-type-count-total town-center < preferred-TC-number)
	(strategic-number sn-stone-gatherer-percentage == 0)
	(stone-amount < 100)
	(can-buy-commodity stone)
=>
	(buy-commodity stone)
	(chat-to-player my-player-number "Buy stone for TC")
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 794

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - I have more than 10 of `scout-cavalry-line`, those in training included
>   - the constant `late-game-scout-amount` is at least 25
> - the goal `gl-enemy-cavalry-count` is below 5
>
> then:
>
> - skip the next rule of the file
>
> Already defined in my file: `late-game-scout-amount`, `gl-enemy-cavalry-count`.

**Vitruvius:** ```per
(defrule
	(or
		(unit-type-count-total scout-cavalry-line > 10)
		(up-compare-const late-game-scout-amount >= 25)
	)
	(up-compare-goal gl-enemy-cavalry-count < 5)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 795

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(players-civ focus-player indian)
> 	(goal gl-strategy default)
> 	(up-compare-goal gl-current-age >= gv-castle)
> =>
> 	(set-goal gl-advanced-cavalry heavy-camels)
> 	(up-jump-rule 1)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(players-civ focus-player indian)
	(goal gl-strategy default)
	(up-compare-goal gl-current-age >= gv-castle)
=>
	(set-goal gl-advanced-cavalry heavy-camels)
	(up-jump-rule 1)
)
```

I have read it, not run it.

---

### 796

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I am in the Dark Age
> - the goal `dark-build-order-goal` is 2
> - the goal `farming-goal` is 1
> - I have more than 1 finished `lumber-camp`
> - at least one of these:
>   - all of these:
>     - I have more than 1 finished `mill`
>     - I have fewer than 4 of `farm`, those under construction included
>   - all of these:
>     - I have more than 200 wood
>     - I have exactly 1 of `mill`, those under construction included
>
> then:
>
> - skip the next rule of the file
>
> Already defined in my file: `dark-build-order-goal`, `farming-goal`.

**Vitruvius:** ```per
(defrule
	(current-age == dark-age)
	(goal dark-build-order-goal 2)
	(goal farming-goal 1)
	(building-type-count lumber-camp > 1)
	(or
		(and
			(building-type-count mill > 1)
			(building-type-count-total farm < 4)
		)
		(and
			(wood-amount > 200)
			(building-type-count-total mill == 1)
		)
	)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 797

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(can-research-with-escrow my-unique-research)
> =>
> 	(set-escrow-percentage wood 0)
> 	(set-escrow-percentage gold 0)
> 	(release-escrow wood)
> 	(release-escrow gold)
> 	(research my-unique-research)
> )
> ```

**Vitruvius:** When all of this is true:

- `my-unique-research` can be researched now if the saved resources count

then:

- save 0 percent of the wood that comes in
- save 0 percent of the gold that comes in
- free the saved wood
- free the saved gold
- research `my-unique-research`

---

### 798

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(game-time > 1)
> 	(goal closest-enemy-goal -1)
> =>
> 	(set-strategic-number sn-focus-player-number 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(game-time > 1)
	(goal closest-enemy-goal -1)
=>
	(set-strategic-number sn-focus-player-number 1)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 799

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-strategy` is `default`
> - the focus player plays `aztec`
> - the goal `gl-current-age` is at least `gv-castle-up`
> - the constant `gv-maximum-age` is `imperial-age`
>
> then:
>
> - set the goal `gl-advanced-archery` to `heavy-cannoneers`
>
> Already defined in my file: `gl-unit-selection-block`, `gl-strategy`, `default`, `gl-current-age`, `gv-castle-up`, `gv-maximum-age`, `gl-advanced-archery`, `heavy-cannoneers`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(players-civ focus-player aztec)
	(up-compare-goal gl-current-age >= gv-castle-up)
	(up-compare-const gv-maximum-age == imperial-age)
=>
	(set-goal gl-advanced-archery heavy-cannoneers)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 800

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(town-under-attack)
> =>
> 	(research ri-fletching)
> 	(chat-to-allies "Researching fletching.")
> )
> ```

**Vitruvius:** It gives the order without asking whether it can be obeyed. `(can-research ri-fletching)` belongs among the conditions: it asks for the price, the age and the building at once.

```per
(defrule
	(town-under-attack)
	(can-research ri-fletching)
=>
	(research ri-fletching)
	(chat-to-allies "Researching fletching.")
)
```

I have read it, not run it.

---

### 801

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I am in the Imperial Age
> - at least one of these:
>   - at least one of these:
>     - I play `hun`
>     - I play `korean`
>   - at least one of these:
>     - I play `saracen`
>     - I play `spanish`
>
> then:
>
> - skip the next 6 rules of the file

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
	(or
		(or
			(civ-selected hun)
			(civ-selected korean)
		)
		(or
			(civ-selected saracen)
			(civ-selected spanish)
		)
	)
=>
	(up-jump-rule 6)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 802

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(can-research-with-escrow ri-heavy-plow)
> =>
> 	(release-escrow food)
> 	(release-escrow wood)
> 	(research ri-heavy-plow)
> )
> ```

**Vitruvius:** When all of this is true:

- `ri-heavy-plow` can be researched now if the saved resources count

then:

- free the saved food
- free the saved wood
- research `ri-heavy-plow`

---

### 803

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-strategy` is not `default`
>
> then:
>
> - skip the next 13 rules of the file
>
> Already defined in my file: `gl-strategy`, `default`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-strategy != default)
=>
	(up-jump-rule 13)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 804

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-current-age` is `gv-imperial`
> - the population limit of the game is at least 200
> - the strategic number `sn-minimum-water-body-size-for-dock` is `islands-map-landing-style`
> - I have fewer than 18 of `landing-navy-unit`, those in training included
> - `landing-navy-unit` can be trained now
>
> then:
>
> - train `landing-navy-unit`
>
> Already defined in my file: `gl-current-age`, `gv-imperial`, `islands-map-landing-style`, `landing-navy-unit`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-imperial)
	(population-cap >= 200)
	(strategic-number sn-minimum-water-body-size-for-dock == islands-map-landing-style)
	(unit-type-count-total landing-navy-unit < 18)
	(can-train landing-navy-unit)
=>
	(train landing-navy-unit)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 805

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum_water-body-size-for-dock != land-map-style)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(up-compare-goal gl-current-age <= gv-castle)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 8)
> 	(set-strategic-number sn-wood-gatherer-percentage 45)
> 	(set-strategic-number sn-gold-gatherer-percentage 42)
> 	(set-strategic-number sn-stone-gatherer-percentage 5)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock != land-map-style)
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(up-compare-goal gl-current-age <= gv-castle)
=>
	(set-strategic-number sn-food-gatherer-percentage 8)
	(set-strategic-number sn-wood-gatherer-percentage 45)
	(set-strategic-number sn-gold-gatherer-percentage 42)
	(set-strategic-number sn-stone-gatherer-percentage 5)
)
```

I have read it, not run it.

---

### 806

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `POSITION` is `FLANK`
> - the goal `gl-current-age` is `gv-castle`
> - I have been in this age for less than 420 seconds (7 minutes)
> - I have fewer than 2 of `barracks`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 40
> - set the strategic number `sn-wood-gatherer-percentage` to 50
> - set the strategic number `sn-gold-gatherer-percentage` to 10
>
> Already defined in my file: `POSITION`, `FLANK`, `gl-current-age`, `gv-castle`.

**Vitruvius:** ```per
(defrule
	(goal POSITION FLANK)
	(goal gl-current-age gv-castle)
	(current-age-time < 420)
	(building-type-count-total barracks < 2)
=>
	(set-strategic-number sn-food-gatherer-percentage 40)
	(set-strategic-number sn-wood-gatherer-percentage 50)
	(set-strategic-number sn-gold-gatherer-percentage 10)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 807

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(random-number >= 50)
> 	(goal nr-map-goal 1)
> 	(game-time > 15)
> 	(game-time < 60)
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> =>
> 	(set-goal strategy-goal boom)
> 	(set-goal uu-up-goal 1)
> 	(set-goal unit-goal my-unique-unit-line)
> 	(set-goal control-goal 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the random number is at least 50
- the goal `nr-map-goal` is 1
- the game has lasted more than 15 seconds
- the game has lasted less than 60 seconds (1 minute)
- the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`

then:

- set the goal `strategy-goal` to `boom`
- set the goal `uu-up-goal` to 1
- set the goal `unit-goal` to `my-unique-unit-line`
- set the goal `control-goal` to 0
- switch this rule off, so that it works only once

`nr-map-goal`, `water-islands`, `strategy-goal`, `boom`, `uu-up-goal`, `unit-goal` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 808

> **They ask:** Change one thing: it should ask whether the game has lasted less than 950 seconds (15 minutes 50).
>
> ```per
> (defrule
> 	(current-age == imperial-age)
> 	(population > seventy-five-percent-pop)
> 	(players-building-count any-enemy > 0)
> 	(unit-type-count paladin > 30)
> 	(game-time < 900)
> =>
> 	(set-goal attack-goal 2)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
	(population > seventy-five-percent-pop)
	(players-building-count any-enemy > 0)
	(unit-type-count paladin > 30)
	(game-time < 950)
=>
	(set-goal attack-goal 2)
)
```

The condition was "the game has lasted less than 900 seconds (15 minutes)". Only its number has changed, from 900 to 950.

---

### 809

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I am in the Castle Age
> - I have at least 300 gold
> - I have less than 200 food
> - food costs at most 155 gold at the market
> - the market will sell me a lot of food
>
> then:
>
> - buy a lot of food

**Vitruvius:** ```per
(defrule
	(current-age == castle-age)
	(gold-amount >= 300)
	(food-amount < 200)
	(commodity-buying-price food <= 155)
	(can-buy-commodity food)
=>
	(buy-commodity food)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 810

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(population-cap >= 70)
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(or
> 		(up-compare-goal gl-current-age >= gv-castle-up)
> 		(up-compare-goal gl-gathered-relics > 7)
> 	)
> =>
> 	(set-goal TC 1)
> 	(set-strategic-number sn-stone-gatherer-percent 6)
> 	(disable-self)
> )
> ```

**Vitruvius:** `sn-stone-gatherer-percent` is not a strategic number. It is called `sn-stone-gatherer-percentage`.

```per
(defrule
	(population-cap >= 70)
	(up-compare-goal gl-current-age >= gv-castle)
	(or
		(up-compare-goal gl-current-age >= gv-castle-up)
		(up-compare-goal gl-gathered-relics > 7)
	)
=>
	(set-goal TC 1)
	(set-strategic-number sn-stone-gatherer-percentage 6)
	(disable-self)
)
```

I have read it, not run it.

---

### 811

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `train-civ-goal` is 1
> - I have fewer than 60 of `villager` alive
> - I have fewer than `max-civ` of `villager` alive
> - `villager` can be trained now
>
> then:
>
> - train `villager`
>
> Already defined in my file: `train-civ-goal`, `max-civ`.

**Vitruvius:** ```per
(defrule
	(goal train-civ-goal 1)
	(unit-type-count villager < 60)
	(unit-type-count villager < max-civ)
	(can-train villager)
=>
	(train villager)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 812

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(true)
> =>
> 	(set-escrow-percentage wood 30)
> 	(set-escrow-percentage food 30)
> 	(set-escrow-percentage gold 30)
> 	(set-escrow-percentage stone 30)
> )
> ```

**Vitruvius:** When all of this is true:

- always

then:

- save 30 percent of the wood that comes in
- save 30 percent of the food that comes in
- save 30 percent of the gold that comes in
- save 30 percent of the stone that comes in

---

### 813

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(game-time > 1200)
> 	(players-building-count every-enemy == 0)
> 	(strategic-number sn-number-explore-groups < 1)
> =>
> 	(set-strategic-number sn-number-explore-groups 1)
> 	(set-strategic-number sn-total-number-explorers 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time > 1200)
	(players-building-count every-enemy == 0)
	(strategic-number sn-number-explore-groups < 1)
=>
	(set-strategic-number sn-number-explore-groups 1)
	(set-strategic-number sn-total-number-explorers 1)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 814

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I am in the Feudal Age
> - I have at least 1000 stone
> - at least one of these:
>   - I have less than 100 gold
>   - I have less than 100 wood
> - the market will buy a lot of stone from me
>
> then:
>
> - write "excess stone" on my own screen only
> - sell a lot of stone

**Vitruvius:** ```per
(defrule
	(current-age == feudal-age)
	(stone-amount >= 1000)
	(or
		(gold-amount < 100)
		(wood-amount < 100)
	)
	(can-sell-commodity stone)
=>
	(chat-local-to-self "excess stone")
	(sell-commodity stone)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 815

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(current-age == dark-age)
> 	(goal POSITION FLANK)
> 	(food-amount > 430)
> 	(or
> 		(up-compare-goal gl-lured-deer-count < 3)
> 		(up-compare-goal gl-my-villager-count-total > 27)
> 	)
> 	(up-compare-goal gl-my-villager-count-total > 26)
> =>
> 	(set-strategic-number sn-enable_training-queue 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** `sn-enable_training-queue` is not a strategic number. It is called `sn-enable-training-queue`.

```per
(defrule
	(current-age == dark-age)
	(goal POSITION FLANK)
	(food-amount > 430)
	(or
		(up-compare-goal gl-lured-deer-count < 3)
		(up-compare-goal gl-my-villager-count-total > 27)
	)
	(up-compare-goal gl-my-villager-count-total > 26)
=>
	(set-strategic-number sn-enable-training-queue 0)
	(disable-self)
)
```

I have read it, not run it.

---

### 816

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-dark-up`
> - the goal `SLING` is 3
> - I have fewer than 7 of `dock`, those under construction included
> - `dock` can be built now
>
> then:
>
> - build `dock`
> - set the goal `gl-strategy-control` to `GET-AGE-UP`
>
> Already defined in my file: `gl-current-age`, `gv-dark-up`, `SLING`, `gl-strategy-control`, `GET-AGE-UP`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-dark-up)
	(goal SLING 3)
	(building-type-count-total dock < 7)
	(can-build dock)
=>
	(build dock)
	(set-goal gl-strategy-control GET-AGE-UP)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 817

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(goal gl-strategy sling)
> 	(goal gl-current-age gv-feudal)
> 	(current-age-time < 270)
> =>
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-strategy` is `sling`
- the goal `gl-current-age` is `gv-feudal`
- I have been in this age for less than 270 seconds (4 minutes 30)

then:

- set the strategic number `sn-stone-gatherer-percentage` to 0

`gl-strategy`, `sling`, `gl-current-age`, `gv-feudal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 818

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(goal CASTLE 2)
> 	(players-civ focus-player gothic)
> 	(or
> 		(current-age-time > 700)
> 		(up-compare-goal gl-current-age >= gv-castle-up)
> 	)
> =>
> 	(set-goal CASTLE 4)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(goal CASTLE 2)
	(players-civ focus-player gothic)
	(or
		(current-age-time > 700)
		(up-compare-goal gl-current-age >= gv-castle-up)
	)
=>
	(set-goal CASTLE 4)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 819

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-castle`
> - I have more than 2 of `town-center`, those under construction included
> - I have more than 80 civilians
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 47
> - set the strategic number `sn-wood-gatherer-percentage` to 28
> - set the strategic number `sn-gold-gatherer-percentage` to 25
>
> Already defined in my file: `gl-current-age`, `gv-castle`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle)
	(building-type-count-total town-center > 2)
	(civilian-population > 80)
=>
	(set-strategic-number sn-food-gatherer-percentage 47)
	(set-strategic-number sn-wood-gatherer-percentage 28)
	(set-strategic-number sn-gold-gatherer-percentage 25)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 820

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal gl-strategy mayan-fi-counter)
> 	(building-type-count-total town-center > 1)
> 	(set-strategic-number sn-food-gatherer-percentage 35)
> 	(set-strategic-number sn-wood-gatherer-percentage 40)
> 	(set-strategic-number sn-gold-gatherer-percentage 17)
> 	(set-strategic-number sn-stone-gatherer-percentage 7)
> 	(disable-self)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(goal gl-strategy mayan-fi-counter)
	(building-type-count-total town-center > 1)
=>
	(set-strategic-number sn-food-gatherer-percentage 35)
	(set-strategic-number sn-wood-gatherer-percentage 40)
	(set-strategic-number sn-gold-gatherer-percentage 17)
	(set-strategic-number sn-stone-gatherer-percentage 7)
	(disable-self)
)
```

I have read it, not run it.

---

### 821

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - the goal `gl-enemy-castle-distance` is below 300
>   - at least one of these:
>     - the game has lasted more than 300 seconds (5 minutes)
>     - at least one of these:
>       - the target player has more than 0 of `bombard-tower`, as far as I have seen
>       - I have more than 0 of `battering-ram-line` alive
>
> then:
>
> - set the goal `target-system-rewriting` to `YES`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-enemy-castle-distance`, `target-system-rewriting`, `YES`.

**Vitruvius:** ```per
(defrule
	(or
		(up-compare-goal gl-enemy-castle-distance < 300)
		(or
			(game-time > 300)
			(or
				(players-building-type-count target-player bombard-tower > 0)
				(unit-type-count battering-ram-line > 0)
			)
		)
	)
=>
	(set-goal target-system-rewriting YES)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 822

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(up-compare-const gv-team-disadvantage == 1)
> 	(population-cap >= 65)
> =>
> 	(set-goal gl-strategy castle-drop)
> 	(set-goal gl-strategy-type FC2)
> 	(set-goal gl-strategy-aggressiveness-level LOW)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the constant `gv-team-disadvantage` is 1
- the population limit of the game is at least 65

then:

- set the goal `gl-strategy` to `castle-drop`
- set the goal `gl-strategy-type` to `FC2`
- set the goal `gl-strategy-aggressiveness-level` to `LOW`
- switch this rule off, so that it works only once

`gv-team-disadvantage`, `gl-strategy`, `castle-drop`, `gl-strategy-type`, `FC2`, `gl-strategy-aggressiveness-level` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 823

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(or
> 		(or
> 			(taunt-detected any-ally 3)
> 			(taunt-detected any-ally 4)
> 		)
> 		(or
> 			(taunt-detected any-ally 5)
> 			(taunt-detected any-ally 6)
> 		)
> 	)
> =>
> 	(acknowledge-taunt this-any-ally 3)
> 	(acknowledge-taunt this-any-ally 4)
> 	(acknowledge-taunt this-any-ally 5)
> 	(acknowledge-taunt this-any-ally 6)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(or
		(or
			(taunt-detected any-ally 3)
			(taunt-detected any-ally 4)
		)
		(or
			(taunt-detected any-ally 5)
			(taunt-detected any-ally 6)
		)
	)
=>
	(acknowledge-taunt this-any-ally 3)
	(acknowledge-taunt this-any-ally 4)
	(acknowledge-taunt this-any-ally 5)
	(acknowledge-taunt this-any-ally 6)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 824

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - always
>
> then:
>
> - set the strategic number `sn-special-attack-type2` to `special-attack-type2`
> - set the strategic number `sn-minimum-attack-group-size` to 1
> - set the strategic number `sn-zero-priority-distance` to 200
> - set the strategic number `sn-attack-group-gather-spacing` to 5
> - set the strategic number `sn-do-not-scale-for-difficulty-level` to 30
> - set the strategic number `sn-initial-exploration-required` to 0
> - set the strategic number `sn-gather-defense-units` to 0
> - set the strategic number `sn-object-repair-level` to `repair-level`
> - set the strategic number `sn-ignore-tower-elevation` to 1
> - set the strategic number `sn-dock-proximity-factor` to -3000
> - set the strategic number `sn-dock-placement-mode` to `dock-placement`
> - set the goal `escrow-purpose-goal` to 0
> - draw a random number from 1 to 100
> - switch this rule off, so that it works only once
>
> Already defined in my file: `special-attack-type2`, `repair-level`, `dock-placement`, `escrow-purpose-goal`.

**Vitruvius:** ```per
(defrule
	(true)
=>
	(set-strategic-number sn-special-attack-type2 special-attack-type2)
	(set-strategic-number sn-minimum-attack-group-size 1)
	(set-strategic-number sn-zero-priority-distance 200)
	(set-strategic-number sn-attack-group-gather-spacing 5)
	(set-strategic-number sn-do-not-scale-for-difficulty-level 30)
	(set-strategic-number sn-initial-exploration-required 0)
	(set-strategic-number sn-gather-defense-units 0)
	(set-strategic-number sn-object-repair-level repair-level)
	(set-strategic-number sn-ignore-tower-elevation 1)
	(set-strategic-number sn-dock-proximity-factor -3000)
	(set-strategic-number sn-dock-placement-mode dock-placement)
	(set-goal escrow-purpose-goal 0)
	(generate-random-number 100)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 825

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(current-age == dark-age)
> 	(building-type-count town-center > 1)
> 	(unit-type-count villager < 40)
> 	(food-amount < 430)
> =>
> 	(train villager)
> 	(set-strategic-number sn-total-number-explorers 2)
> 	(set-strategic-number sn-number-explore-groups 2)
> )
> ```

**Vitruvius:** It gives the order without asking whether it can be obeyed. `(can-train villager)` belongs among the conditions: it asks for the price, the age and the building at once.

```per
(defrule
	(current-age == dark-age)
	(building-type-count town-center > 1)
	(unit-type-count villager < 40)
	(food-amount < 430)
	(can-train villager)
=>
	(train villager)
	(set-strategic-number sn-total-number-explorers 2)
	(set-strategic-number sn-number-explore-groups 2)
)
```

I have read it, not run it.

---

### 826

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game has lasted less than 10 seconds
> - the strategic number `sn-minimum-water-body-size-for-dock` is at most `mixed-map-style`
>
> then:
>
> - set the goal `gl-strategy` to `ffa-strategy`
> - set the goal `gl-strategy-type` to `FC2`
> - set the goal `gl-strategy-aggressiveness-level` to `LOW`
> - set the strategic number `sn-home-exploration-time` to 480
>
> Already defined in my file: `mixed-map-style`, `gl-strategy`, `ffa-strategy`, `gl-strategy-type`, `FC2`, `gl-strategy-aggressiveness-level`, `LOW`.

**Vitruvius:** ```per
(defrule
	(game-time < 10)
	(strategic-number sn-minimum-water-body-size-for-dock <= mixed-map-style)
=>
	(set-goal gl-strategy ffa-strategy)
	(set-goal gl-strategy-type FC2)
	(set-goal gl-strategy-aggressiveness-level LOW)
	(set-strategic-number sn-home-exploration-time 480)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 827

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(players-unit-type-count focus-player monk < 14)
> 	(unit-type-count-total monk < 10)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** When all of this is true:

- the focus player has fewer than 14 of `monk`, as far as I have seen
- I have fewer than 10 of `monk`, those in training included

then:

- skip the next rule of the file

---

### 828

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal gl-eagles heavy-eagles)
> 	(building-type-count-total barracks > 2)
> 	(civ-selected aztec)
> =>
> 	(up-modify-sn sn-food-gatherer-percentage c:- 1)
> 	(up-modify-sn sn-wood-gatherer-percentage c:+ 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-eagles heavy-eagles)
	(building-type-count-total barracks > 2)
	(civ-selected aztec)
=>
	(up-modify-sn sn-food-gatherer-percentage c:- 1)
	(up-modify-sn sn-wood-gatherer-percentage c:+ 1)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 829

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - some ally has sent taunt 130
>
> then:
>
> - say "2" to the ally just found
> - say "No, thanks." to the allies
> - mark taunt 130 from the ally just found as heard
> - mark taunt 2 from my own player as heard

**Vitruvius:** ```per
(defrule
	(taunt-detected any-ally 130)
=>
	(chat-to-player this-any-ally "2")
	(chat-to-allies "No, thanks.")
	(acknowledge-taunt this-any-ally 130)
	(acknowledge-taunt my-player-number 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 830

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(strategic-number sn-minimum_water-body-size-for-dock < water-islands)
> 	(building-type-count-total town-center < tc-level-four)
> 	(goal unit-goal my-unique-unit-line)
> 	(goal strategy-goal boom)
> 	(or
> 		(or
> 			(or
> 				(civ-selected mongol)
> 				(civ-selected saracen)
> 			)
> 			(civ-selected spanish)
> 		)
> 		(or
> 			(civ-selected italian)
> 			(civ-selected teutonic)
> 		)
> 	)
> =>
> 	(up-jump-rule 11)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(goal increase-town-size-goal 0)
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(building-type-count-total town-center < tc-level-four)
	(goal unit-goal my-unique-unit-line)
	(goal strategy-goal boom)
	(or
		(or
			(or
				(civ-selected mongol)
				(civ-selected saracen)
			)
			(civ-selected spanish)
		)
		(or
			(civ-selected italian)
			(civ-selected teutonic)
		)
	)
=>
	(up-jump-rule 11)
)
```

I have read it, not run it.

---

### 831

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the random number is above 75
> - the game has lasted more than 13 seconds
> - the game has lasted less than 60 seconds (1 minute)
>
> then:
>
> - set the goal `strategy-goal` to `rush`
> - set the goal `unit-goal` to `archer`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `strategy-goal`, `rush`, `unit-goal`.

**Vitruvius:** ```per
(defrule
	(random-number > 75)
	(game-time > 13)
	(game-time < 60)
=>
	(set-goal strategy-goal rush)
	(set-goal unit-goal archer)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 832

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy-class basic-class)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> =>
> 	(set-goal gl-advanced-cavalry heavy-knights)
> 	(set-goal gl-strategy default)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-unit-selection-block` is not 1
- the goal `gl-strategy-class` is `basic-class`
- the goal `gl-current-age` is at least `gv-castle-up`

then:

- set the goal `gl-advanced-cavalry` to `heavy-knights`
- set the goal `gl-strategy` to `default`
- switch this rule off, so that it works only once

`gl-unit-selection-block`, `gl-strategy-class`, `basic-class`, `gl-current-age`, `gv-castle-up`, `gl-advanced-cavalry` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 833

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal g-age-status gv-advancing-to-feudal)
> 	(can-train militiaman-line)
> =>
> 	(train militiaman-line)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal g-age-status gv-advancing-to-feudal)
	(can-train militiaman-line)
=>
	(train militiaman-line)
	(chat-local-to-self "training")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 834

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - `ri-bow-saw` can be researched now
>
> then:
>
> - research `ri-bow-saw`

**Vitruvius:** ```per
(defrule
	(can-research ri-bow-saw)
=>
	(research ri-bow-saw)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 835

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I am in the Imperial Age.
>
> ```per
> (defrule
> 	(current-age imperial-age)
> 	(building-type-count-total watch-tower-line > 4)
> 	(can-research ri-keep)
> =>
> 	(research ri-keep)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age == imperial-age)`.

```per
(defrule
	(current-age == imperial-age)
	(building-type-count-total watch-tower-line > 4)
	(can-research ri-keep)
=>
	(research ri-keep)
)
```

I have read it, not run it.

---

### 836

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `enemy-goal` is `eagle-warrior`
> - I have fewer than 2 of `castle`, those under construction included
> - the goal `unit-goal` is not `my-unique-unit-line`
>
> then:
>
> - set the goal `unit-goal` to `militiaman-line`
> - set the goal `control-goal` to `militiaman-line`
> - set the goal `ranged-unit-type-goal` to `scorpion`
> - set the goal `uu-up-goal` to -1
> - switch this rule off, so that it works only once
>
> Already defined in my file: `enemy-goal`, `unit-goal`, `control-goal`, `ranged-unit-type-goal`, `uu-up-goal`.

**Vitruvius:** ```per
(defrule
	(goal enemy-goal eagle-warrior)
	(building-type-count-total castle < 2)
	(up-compare-goal unit-goal != my-unique-unit-line)
=>
	(set-goal unit-goal militiaman-line)
	(set-goal control-goal militiaman-line)
	(set-goal ranged-unit-type-goal scorpion)
	(set-goal uu-up-goal -1)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 837

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(strategic-number sn-maximum-town-size == 14)
> =>
> 	(set-strategic-number sn-maximum-town-size 16)
> 	(chat-local-to-self "TS 16.")
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-maximum-town-size` is 14

then:

- set the strategic number `sn-maximum-town-size` to 16
- write "TS 16." on my own screen only

---

### 838

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-DRUSH` is `NO`
> - the goal `gl-eternal-drush` is not `YES`
> - the goal `gl-strategy` is not `eternal-drush`
>
> then:
>
> - skip the next 19 rules of the file
>
> Already defined in my file: `gl-DRUSH`, `NO`, `gl-eternal-drush`, `YES`, `gl-strategy`, `eternal-drush`.

**Vitruvius:** ```per
(defrule
	(goal gl-DRUSH NO)
	(up-compare-goal gl-eternal-drush != YES)
	(up-compare-goal gl-strategy != eternal-drush)
=>
	(up-jump-rule 19)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 839

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `victory-time` is above 0
> - the goal `victory-time` is below 7
>
> then:
>
> - say "gg" to everyone
> - switch this rule off, so that it works only once
>
> Already defined in my file: `victory-time`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal victory-time > 0)
	(up-compare-goal victory-time < 7)
=>
	(chat-to-all "gg")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 840

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(or
> 		(civ-selected celtic)
> 		(civ-selected slavic)
> 	)
> 	(building-type-count castle > 1)
> =>
> 	(set-goal gl-strategy dm-UU-halb)
> 	(set-goal gl-dm-main-unit my-unique-unit)
> 	(disable-self)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(or
		(civ-selected celtic)
		(civ-selected slavic)
	)
	(building-type-count castle > 1)
=>
	(set-goal gl-strategy dm-UU-halb)
	(set-goal gl-dm-main-unit my-unique-unit)
	(disable-self)
)
```

I have read it, not run it.

---

### 841

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I am in the Feudal Age
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 49
> - set the strategic number `sn-wood-gatherer-percentage` to 49
> - set the strategic number `sn-gold-gatherer-percentage` to 0
> - set the strategic number `sn-stone-gatherer-percentage` to 2
> - set the strategic number `sn-maximum-town-size` to 14
> - set the strategic number `sn-cap-civilian-builders` to 4
> - write "Resources distribution: 38 48 14 0" on my own screen only
> - write "Maximum town size: 14" on my own screen only
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(current-age == feudal-age)
=>
	(set-strategic-number sn-food-gatherer-percentage 49)
	(set-strategic-number sn-wood-gatherer-percentage 49)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 2)
	(set-strategic-number sn-maximum-town-size 14)
	(set-strategic-number sn-cap-civilian-builders 4)
	(chat-local-to-self "Resources distribution: 38 48 14 0")
	(chat-local-to-self "Maximum town size: 14")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 842

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(timer-triggered t-gather-idle-soldiers)
> 	(town-under-attack)
> 	(strategic-number 215 < 0)
> 	(not (can-train militiaman-line))
> =>
> 	(set-goal g-train-spear gv-yes)
> )
> ```

**Vitruvius:** When all of this is true:

- the timer `t-gather-idle-soldiers` has run out
- my town is under attack
- the strategic number `215` is below 0
- this is not so:
  - `militiaman-line` can be trained now

then:

- set the goal `g-train-spear` to `gv-yes`

`t-gather-idle-soldiers`, `g-train-spear`, `gv-yes`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 843

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-castle)
> 	(up-compare-goal gl-my-villager-count-total > 70)
> 	(building-type-count-total town-center > 3)
> 	(civ-selected persian)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 53)
> 	(set-strategic-number sn-wood-gatherer-percentage 35)
> 	(set-strategic-number sn-gold-gatherer-percentage 12)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-castle)
	(up-compare-goal gl-my-villager-count-total > 70)
	(building-type-count-total town-center > 3)
	(civ-selected persian)
=>
	(set-strategic-number sn-food-gatherer-percentage 53)
	(set-strategic-number sn-wood-gatherer-percentage 35)
	(set-strategic-number sn-gold-gatherer-percentage 12)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 844

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I have exactly 2 of `lumber-camp`, those under construction included
>
> then:
>
> - set the strategic number `sn-maximum-wood-drop-distance` to 15
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(building-type-count-total lumber-camp == 2)
=>
	(set-strategic-number sn-maximum-wood-drop-distance 15)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 845

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(current-age == castle-age)
> 	(food-amount > 700)
> 	(current-age-time > 40)
> =>
> 	(set-escrow-percentage food 100)
> 	(set-goal gl-strategy wonder-race-blocked-vills)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle)
	(current-age == castle-age)
	(food-amount > 700)
	(current-age-time > 40)
=>
	(set-escrow-percentage food 100)
	(set-goal gl-strategy wonder-race-blocked-vills)
)
```

I have read it, not run it.

---

### 846

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-castle`
> - the goal `gl-gathered-relics` is above 0
>
> then:
>
> - take what stands in the goal `gl-gathered-relics` from the strategic number `sn-gold-gatherer-percentage`
>
> Already defined in my file: `gl-current-age`, `gv-castle`, `gl-gathered-relics`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle)
	(up-compare-goal gl-gathered-relics > 0)
=>
	(up-modify-sn sn-gold-gatherer-percentage g:- gl-gathered-relics)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 847

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(research-completed ri-hussar)
> 	(food-amount > 1200)
> 	(wood-amount > 600)
> 	(building-type-count-total stable < 6)
> 	(nand
> 		(research-available ri-heavy-scorpion)
> 		(unit-type-count scorpion-line > 5)
> 	)
> =>
> 	(set-goal increase-town-size-goal stable)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `increase-town-size-goal` is 0
- `ri-hussar` is researched
- I have more than 1200 food
- I have more than 600 wood
- I have fewer than 6 of `stable`, those under construction included
- not all of these together:
  - `ri-heavy-scorpion` is open to my civilization and its requirements are met
  - I have more than 5 of `scorpion-line` alive

then:

- set the goal `increase-town-size-goal` to `stable`
- start the timer `increase-town-size-timer` with 3 seconds

`increase-town-size-goal`, `increase-town-size-timer`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 848

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(up-compare-goal threat-time < 7000)
> 	(up-compare-goal gl-enemy-units-in-town > 0)
> 	(or
> 		(up-compare-goal gl-my-UU-count-total < 4)
> 		(game-time > 1600)
> 	)
> 	(up-compare-goal gl-my-UU-count-total < 6)
> 	(can-train my-unique-unit-line)
> =>
> 	(train my-unique-unit-line)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(up-compare-goal threat-time < 7000)
	(up-compare-goal gl-enemy-units-in-town > 0)
	(or
		(up-compare-goal gl-my-UU-count-total < 4)
		(game-time > 1600)
	)
	(up-compare-goal gl-my-UU-count-total < 6)
	(can-train my-unique-unit-line)
=>
	(train my-unique-unit-line)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

[Next page](rules_v1_13.md)
