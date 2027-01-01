# For the next class: real rules of real AIs, to read, write, change and mend, page 15 of 25

### 985

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(goal save-wood-goal 0)
> 	(building-type-count-total town-center >= tc-level-two)
> 	(or
> 		(building-type-count-total town-center >= tc-level-three)
> 		(building-type-count-total monastery < 2)
> 	)
> 	(or
> 		(building-type-count-total town-center >= tc-level-four)
> 		(building-type-count-total monastery < 3)
> 	)
> 	(building-type-count-total monastery < 5)
> 	(goal ranged-unit-type-goal monk)
> =>
> 	(build monastery)
> )
> ```

**Vitruvius:** It gives the order without asking whether it can be obeyed. `(can-build monastery)` belongs among the conditions: it asks for the price, the age and the building at once.

```per
(defrule
	(goal increase-town-size-goal 0)
	(goal save-wood-goal 0)
	(building-type-count-total town-center >= tc-level-two)
	(or
		(building-type-count-total town-center >= tc-level-three)
		(building-type-count-total monastery < 2)
	)
	(or
		(building-type-count-total town-center >= tc-level-four)
		(building-type-count-total monastery < 3)
	)
	(building-type-count-total monastery < 5)
	(goal ranged-unit-type-goal monk)
	(can-build monastery)
=>
	(build monastery)
)
```

I have read it, not run it.

---

### 986

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have more than 3 of `town-center`, those under construction included
> - the goal `gl-current-age` is at least `gv-castle`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 48
> - set the strategic number `sn-wood-gatherer-percentage` to 38
> - set the strategic number `sn-gold-gatherer-percentage` to 14
> - set the strategic number `sn-stone-gatherer-percentage` to 0
> - set the goal `TC` to -1
>
> Already defined in my file: `gl-current-age`, `gv-castle`, `TC`.

**Vitruvius:** ```per
(defrule
	(building-type-count-total town-center > 3)
	(up-compare-goal gl-current-age >= gv-castle)
=>
	(set-strategic-number sn-food-gatherer-percentage 48)
	(set-strategic-number sn-wood-gatherer-percentage 38)
	(set-strategic-number sn-gold-gatherer-percentage 14)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(set-goal TC -1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 987

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> 	(current-age == dark-age)
> 	(goal nr-map-goal -1)
> 	(up-compare-goal position-goal != pocket)
> 	(game-time > 13)
> 	(game-time < 60)
> =>
> 	(set-goal strategy-goal flush)
> 	(set-goal unit-goal default-flush-unit)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
- I am in the Dark Age
- the goal `nr-map-goal` is -1
- the goal `position-goal` is not `pocket`
- the game has lasted more than 13 seconds
- the game has lasted less than 60 seconds (1 minute)

then:

- set the goal `strategy-goal` to `flush`
- set the goal `unit-goal` to `default-flush-unit`
- switch this rule off, so that it works only once

`water-islands`, `nr-map-goal`, `position-goal`, `pocket`, `strategy-goal`, `flush` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 988

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-dark-up)
> 	(up-compare-goal gl-current-age <= gv-feudal)
> 	(or
> 		(goal gl-strategy-class basic-class)
> 		(goal gl-strategy-type FC2)
> 	)
> 	(up-compare-goal gl-strategy-type >= FC)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 44)
> 	(set-strategic-number sn-wood-gatherer-percentage 42)
> 	(set-strategic-number sn-gold-gatherer-percentage 14)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-dark-up)
	(up-compare-goal gl-current-age <= gv-feudal)
	(or
		(goal gl-strategy-class basic-class)
		(goal gl-strategy-type FC2)
	)
	(up-compare-goal gl-strategy-type >= FC)
=>
	(set-strategic-number sn-food-gatherer-percentage 44)
	(set-strategic-number sn-wood-gatherer-percentage 42)
	(set-strategic-number sn-gold-gatherer-percentage 14)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 989

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-feudal-up`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 37
> - set the strategic number `sn-wood-gatherer-percentage` to 63
> - set the strategic number `sn-gold-gatherer-percentage` to 0
> - set the strategic number `sn-enable-training-queue` to 1
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(set-strategic-number sn-food-gatherer-percentage 37)
	(set-strategic-number sn-wood-gatherer-percentage 63)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-enable-training-queue 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 990

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(current-age-time > 120)
> 	(up-compare-goal gl-current-age >= gv-castle)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 52)
> 	(set-strategic-number sn-wood-gatherer-percentage 42)
> 	(set-strategic-number sn-gold-gatherer-percentage 0)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(current-age-time > 120)
	(up-compare-goal gl-current-age >= gv-castle)
=>
	(set-strategic-number sn-food-gatherer-percentage 52)
	(set-strategic-number sn-wood-gatherer-percentage 42)
	(set-strategic-number sn-gold-gatherer-percentage 0)
)
```

I have read it, not run it.

---

### 991

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - at least one of these:
>   - at least one of these:
>     - `ri-wheel-barrow` is open to my civilization and its requirements are met
>     - I play `viking`
>   - all of these:
>     - I have more than 220 gold
>     - I have less than 730 food
> - I am in the Feudal Age or later
> - `ri-loom` can be researched now
>
> then:
>
> - research `ri-loom`

**Vitruvius:** ```per
(defrule
	(or
		(or
			(research-available ri-wheel-barrow)
			(civ-selected viking)
		)
		(and
			(gold-amount > 220)
			(food-amount < 730)
		)
	)
	(current-age >= feudal-age)
	(can-research ri-loom)
=>
	(research ri-loom)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 992

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(research-available imperial-age)
> 	(wood-amount > 400)
> 	(food-amount > 800)
> 	(gold-amount < 700)
> 	(dropsite-min-distance wood < 7)
> 	(nand
> 		(gold-amount < 500)
> 		(population < max-civ-pop)
> 	)
> 	(can-sell-commodity wood)
> =>
> 	(sell-commodity wood)
> 	(chat-local-to-self "5 Sell Wood - need gold for imperial-age")
> )
> ```

**Vitruvius:** When all of this is true:

- `imperial-age` is open to my civilization and its requirements are met
- I have more than 400 wood
- I have more than 800 food
- I have less than 700 gold
- the nearest wood lies less than 7 tiles from a drop site
- not all of these together:
  - I have less than 500 gold
  - my population is fewer than `max-civ-pop`
- the market will buy a lot of wood from me

then:

- sell a lot of wood
- write "5 Sell Wood - need gold for imperial-age" on my own screen only

`max-civ-pop`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 993

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `increase-town-size-goal` is 0
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
> - I have fewer than `tc-level-four` of `town-center`, those under construction included
> - I have more than 0 of `barracks`, those under construction included
> - the goal `unit-goal` is `knight`
> - the goal `strategy-goal` is `boom`
>
> then:
>
> - skip the next 12 rules of the file
>
> Already defined in my file: `increase-town-size-goal`, `water-islands`, `tc-level-four`, `unit-goal`, `strategy-goal`, `boom`.

**Vitruvius:** ```per
(defrule
	(goal increase-town-size-goal 0)
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(building-type-count-total town-center < tc-level-four)
	(building-type-count-total barracks > 0)
	(goal unit-goal knight)
	(goal strategy-goal boom)
=>
	(up-jump-rule 12)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 994

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have fewer than 18 of `villager-farmer` alive
> - I have less than 250 food
> - at least one of these:
>   - I have fewer than 13 of `villager-farmer` alive
>   - I have more than 1 finished `town-center`
>
> then:
>
> - skip the next rule of the file

**Vitruvius:** ```per
(defrule
	(unit-type-count villager-farmer < 18)
	(food-amount < 250)
	(or
		(unit-type-count villager-farmer < 13)
		(building-type-count town-center > 1)
	)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 995

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum_water-body-size-for-dock < water-islands)
> 	(game-time > 15)
> 	(game-time < 60)
> 	(goal nr-map-goal -1)
> =>
> 	(set-goal strategy-goal flush)
> 	(set-goal unit-goal skirmisher)
> 	(set-goal ranged-unit-type-goal archer)
> 	(disable-self)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(game-time > 15)
	(game-time < 60)
	(goal nr-map-goal -1)
=>
	(set-goal strategy-goal flush)
	(set-goal unit-goal skirmisher)
	(set-goal ranged-unit-type-goal archer)
	(disable-self)
)
```

I have read it, not run it.

---

### 996

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-castle-age-style` is not -1
> - at least one of these:
>   - the goal `gl-advanced-cavalry` is not 0
>   - at least one of these:
>     - the goal `gl-enemy-skirmisher-count` is below 6
>     - the goal `gl-current-age` is not `gv-castle`
>
> then:
>
> - set the goal `gl-castle-age-style` to -1
>
> Already defined in my file: `gl-castle-age-style`, `gl-advanced-cavalry`, `gl-enemy-skirmisher-count`, `gl-current-age`, `gv-castle`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-castle-age-style != -1)
	(or
		(up-compare-goal gl-advanced-cavalry != 0)
		(or
			(up-compare-goal gl-enemy-skirmisher-count < 6)
			(up-compare-goal gl-current-age != gv-castle)
		)
	)
=>
	(set-goal gl-castle-age-style -1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 997

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(up-compare-const gv-maximum-age == imperial-age)
> =>
> 	(set-goal gl-advanced-archery 0)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is at least `gv-castle-up`
- the constant `gv-maximum-age` is `imperial-age`

then:

- set the goal `gl-advanced-archery` to 0

`gl-current-age`, `gv-castle-up`, `gv-maximum-age`, `gl-advanced-archery`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 998

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(building-type-count-total town-center >= tc-level-three)
> 	(goal strategy-goal boom)
> 	(goal unit-goal monk)
> 	(goal position-goal pocket)
> =>
> 	(set-goal strategy-goal rush)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(building-type-count-total town-center >= tc-level-three)
	(goal strategy-goal boom)
	(goal unit-goal monk)
	(goal position-goal pocket)
=>
	(set-goal strategy-goal rush)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 999

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the game has lasted more than 300 seconds (5 minutes)
> - I have fewer than 6 finished `bombard-tower`
> - I have more than 0 finished `wonder`
> - `bombard-tower` can be built now
>
> then:
>
> - build `bombard-tower`

**Vitruvius:** ```per
(defrule
	(game-time > 300)
	(building-type-count bombard-tower < 6)
	(building-type-count wonder > 0)
	(can-build bombard-tower)
=>
	(build bombard-tower)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1000

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(research-completed ri-leather-archer-armor)
> =>
> 	(research ri-ballistics)
> )
> ```

**Vitruvius:** It gives the order without asking whether it can be obeyed. `(can-research ri-ballistics)` belongs among the conditions: it asks for the price, the age and the building at once.

```per
(defrule
	(research-completed ri-leather-archer-armor)
	(can-research ri-ballistics)
=>
	(research ri-ballistics)
)
```

I have read it, not run it.

---

### 1001

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - at least one of these:
>   - I am later than the Dark Age
>   - the goal `g-age-status` is `gv-advancing-to-feudal`
> - exactly 0 farms have no farmer
> - `farm` can be built now
>
> then:
>
> - build `farm`
>
> Already defined in my file: `g-age-status`, `gv-advancing-to-feudal`.

**Vitruvius:** ```per
(defrule
	(or
		(current-age > dark-age)
		(goal g-age-status gv-advancing-to-feudal)
	)
	(idle-farm-count == 0)
	(can-build farm)
=>
	(build farm)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1002

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(or
> 		(current-age > feudal-age)
> 		(goal g-age-status gv-advancing-to-castle)
> 	)
> 	(goal g-train-skirm gv-yes)
> 	(building-type-count-total archery-range < 2)
> 	(can-build archery-range)
> =>
> 	(build archery-range)
> 	(set-strategic-number sn-maximum-town-size 2)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - I am later than the Feudal Age
  - the goal `g-age-status` is `gv-advancing-to-castle`
- the goal `g-train-skirm` is `gv-yes`
- I have fewer than 2 of `archery-range`, those under construction included
- `archery-range` can be built now

then:

- build `archery-range`
- set the strategic number `sn-maximum-town-size` to 2

`g-age-status`, `gv-advancing-to-castle`, `g-train-skirm`, `gv-yes`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1003

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(current-age >= castle-age)
> 	(or
> 		(unit-type-count-total trade-cart > 35)
> 		(or
> 			(up-compare-goal gl-current-age >= gv-castle-up)
> 			(goal gl-strategy-selection-notice 1)
> 		)
> 	)
> =>
> 	(set-goal gl-strategy default)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(or
		(unit-type-count-total trade-cart > 35)
		(or
			(up-compare-goal gl-current-age >= gv-castle-up)
			(goal gl-strategy-selection-notice 1)
		)
	)
=>
	(set-goal gl-strategy default)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1004

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - not all of these together:
>   - at least one of these:
>     - `ri-bloodlines` is researched
>     - I play `frankish`
>   - `ri-paladin` is researched
>
> then:
>
> - set the goal `unit-goal` to `my-unique-unit-line`
>
> Already defined in my file: `unit-goal`.

**Vitruvius:** ```per
(defrule
	(nand
		(or
			(research-completed ri-bloodlines)
			(civ-selected frankish)
		)
		(research-completed ri-paladin)
	)
=>
	(set-goal unit-goal my-unique-unit-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1005

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(research-available imperial-age)
> 	(food-amount > 1100)
> 	(gold-amount < 800)
> 	(or
> 		(unit-type-count villager >= fourty-percent-pop)
> 		(goal strategy-goal fast-imp)
> 	)
> 	(can-sell-commodity food)
> =>
> 	(sell-commodity food)
> 	(chat-local-to-self "5 Sell Food - need gold for imperial-age")
> 	(set-goal tribute-goal 5)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(research-available imperial-age)
	(food-amount > 1100)
	(gold-amount < 800)
	(or
		(unit-type-count villager >= fourty-percent-pop)
		(goal strategy-goal fast-imp)
	)
	(can-sell-commodity food)
=>
	(sell-commodity food)
	(chat-local-to-self "5 Sell Food - need gold for imperial-age")
	(set-goal tribute-goal 5)
)
```

I have read it, not run it.

---

### 1006

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the game has lasted more than 1200 seconds (20 minutes)
> - the goal `gl-strategy` is not `fc-notice`
>
> then:
>
> - skip the next 24 rules of the file
>
> Already defined in my file: `gl-strategy`, `fc-notice`.

**Vitruvius:** ```per
(defrule
	(game-time > 1200)
	(up-compare-goal gl-strategy != fc-notice)
=>
	(up-jump-rule 24)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1007

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(nor
> 		(goal gl-advanced-archery CAs)
> 		(goal gl-strategy sling)
> 	)
> =>
> 	(up-jump-rule 5)
> )
> ```

**Vitruvius:** When all of this is true:

- none of these:
  - the goal `gl-advanced-archery` is `CAs`
  - the goal `gl-strategy` is `sling`

then:

- skip the next 5 rules of the file

`gl-advanced-archery`, `CAs`, `gl-strategy`, `sling`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1008

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal g-enable-auto-resource-distribution gv-yes)
> 	(current-age == imperial-age)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 35)
> 	(set-strategic-number sn-wood-gatherer-percentage 45)
> 	(set-strategic-number sn-gold-gatherer-percentage 15)
> 	(set-strategic-number sn-stone-gatherer-percentage 5)
> 	(chat-local-to-self "Set gatherer distribution: 35 45 15 5")
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal g-enable-auto-resource-distribution gv-yes)
	(current-age == imperial-age)
=>
	(set-strategic-number sn-food-gatherer-percentage 35)
	(set-strategic-number sn-wood-gatherer-percentage 45)
	(set-strategic-number sn-gold-gatherer-percentage 15)
	(set-strategic-number sn-stone-gatherer-percentage 5)
	(chat-local-to-self "Set gatherer distribution: 35 45 15 5")
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1009

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I have more than 0 of `lumber-camp`, those under construction included
> - the strategic number `sn-camp-max-distance` is below 35
>
> then:
>
> - set the strategic number `sn-camp-max-distance` to 35
> - write "Camp distance 35." on my own screen only
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(building-type-count-total lumber-camp > 0)
	(strategic-number sn-camp-max-distance < 35)
=>
	(set-strategic-number sn-camp-max-distance 35)
	(chat-local-to-self "Camp distance 35.")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1010

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I have less than 3000 gold.
>
> ```per
> (defrule
> 	(goal gl-strategy dm-pala-turtle)
> 	(building-type-count castle > 1)
> 	(or
> 		(gold-amount 3000)
> 		(building-type-count castle > 2)
> 	)
> =>
> 	(set-goal gl-dm-main-unit my-unique-unit)
> 	(set-goal gl-strategy dm-UU)
> 	(disable-self)
> )
> ```

**Vitruvius:** `gold-amount` lacks its comparison. It has to say how it compares: `(gold-amount < 3000)`.

```per
(defrule
	(goal gl-strategy dm-pala-turtle)
	(building-type-count castle > 1)
	(or
		(gold-amount < 3000)
		(building-type-count castle > 2)
	)
=>
	(set-goal gl-dm-main-unit my-unique-unit)
	(set-goal gl-strategy dm-UU)
	(disable-self)
)
```

I have read it, not run it.

---

### 1011

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I am in the Feudal Age
> - I have more than 0 of `blacksmith`, those under construction included
> - at least one of these:
>   - I have more than 0 of `archery-range`, those under construction included
>   - I have more than 0 of `market`, those under construction included
> - I have more than 200 wood
> - I have more than 200 gold
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 65
> - set the strategic number `sn-wood-gatherer-percentage` to 20
> - set the strategic number `sn-gold-gatherer-percentage` to 10
> - set the strategic number `sn-stone-gatherer-percentage` to 5

**Vitruvius:** ```per
(defrule
	(current-age == feudal-age)
	(building-type-count-total blacksmith > 0)
	(or
		(building-type-count-total archery-range > 0)
		(building-type-count-total market > 0)
	)
	(wood-amount > 200)
	(gold-amount > 200)
=>
	(set-strategic-number sn-food-gatherer-percentage 65)
	(set-strategic-number sn-wood-gatherer-percentage 20)
	(set-strategic-number sn-gold-gatherer-percentage 10)
	(set-strategic-number sn-stone-gatherer-percentage 5)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1012

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-imperial)
> 	(wood-amount > 400)
> 	(food-amount < 300)
> 	(gold-amount < 300)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 21)
> 	(set-strategic-number sn-wood-gatherer-percentage 30)
> 	(set-strategic-number sn-gold-gatherer-percentage 29)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is `gv-imperial`
- I have more than 400 wood
- I have less than 300 food
- I have less than 300 gold

then:

- set the strategic number `sn-food-gatherer-percentage` to 21
- set the strategic number `sn-wood-gatherer-percentage` to 30
- set the strategic number `sn-gold-gatherer-percentage` to 29

`gl-current-age`, `gv-imperial`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1013

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> 	(game-time > market-time)
> 	(building-type-count town-center > tc-level-three)
> 	(building-type-count-total market < 1)
> 	(can-build market)
> =>
> 	(build market)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(game-time > market-time)
	(building-type-count town-center > tc-level-three)
	(building-type-count-total market < 1)
	(can-build market)
=>
	(build market)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1014

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `combi` is 1
> - the goal `monastery-techs` is 1
> - I have more than 3 of `monk`, those in training included
> - `ri-theocracy` can be researched now if the saved resources count
>
> then:
>
> - free the saved wood
> - free the saved food
> - free the saved gold
> - free the saved stone
> - research `ri-theocracy`
> - write "research theocracy" on my own screen only
>
> Already defined in my file: `combi`, `monastery-techs`.

**Vitruvius:** ```per
(defrule
	(goal combi 1)
	(goal monastery-techs 1)
	(unit-type-count-total monk > 3)
	(can-research-with-escrow ri-theocracy)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-theocracy)
	(chat-local-to-self "research theocracy")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1015

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(goal gl-current-age gv-feudal)
> 	(current-age == feudal-age)
> 	(goal DOCK 0)
> 	(building-type-count-total farm < 11)
> 	(building-type-count-total market > 0)
> 	(building-type-count-total blacksmith > 0)
> 	(set-goal gl-farming 1)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(goal gl-current-age gv-feudal)
	(current-age == feudal-age)
	(goal DOCK 0)
	(building-type-count-total farm < 11)
	(building-type-count-total market > 0)
	(building-type-count-total blacksmith > 0)
=>
	(set-goal gl-farming 1)
)
```

I have read it, not run it.

---

### 1016

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I have more than 20 of `trade-cart` alive
> - the goal `anti-cavalry-threat-goal` is 1
> - the goal `unit-goal` is `militiaman-line`
> - `ri-cavalier` is researched
>
> then:
>
> - set the goal `unit-goal` to `knight`
> - set the goal `control-goal` to 0
> - set the goal `ranged-unit-type-goal` to `scorpion`
>
> Already defined in my file: `anti-cavalry-threat-goal`, `unit-goal`, `control-goal`, `ranged-unit-type-goal`.

**Vitruvius:** ```per
(defrule
	(unit-type-count trade-cart > 20)
	(goal anti-cavalry-threat-goal 1)
	(goal unit-goal militiaman-line)
	(research-completed ri-cavalier)
=>
	(set-goal unit-goal knight)
	(set-goal control-goal 0)
	(set-goal ranged-unit-type-goal scorpion)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1017

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal gl-strategy eternal-drush)
> 	(game-time > 1000)
> 	(building-type-count-total barracks > 1)
> 	(resource-found wood)
> 	(can-build lumber-camp)
> 	(building-type-count-total lumber-camp < 3)
> =>
> 	(set-strategic-number sn-allow-adjacent-dropsites 1)
> 	(build lumber-camp)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-strategy` is `eternal-drush`
- the game has lasted more than 1000 seconds (16 minutes 40)
- I have more than 1 of `barracks`, those under construction included
- I have found wood
- `lumber-camp` can be built now
- I have fewer than 3 of `lumber-camp`, those under construction included

then:

- set the strategic number `sn-allow-adjacent-dropsites` to 1
- build `lumber-camp`

`gl-strategy`, `eternal-drush`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1018

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(goal gl-strategy fi-monk-rush)
> 	(unit-type-count trebuchet-set > 0)
> 	(current-age-time > 600)
> 	(can-research ri-conscription)
> =>
> 	(research ri-conscription)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(goal gl-strategy fi-monk-rush)
	(unit-type-count trebuchet-set > 0)
	(current-age-time > 600)
	(can-research ri-conscription)
=>
	(research ri-conscription)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1019

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the constant `gv-death-match` is 0
> - at least one of these:
>   - the goal `gl-current-age` is at least `gv-castle-up`
>   - the game has lasted more than 2340 seconds (39 minutes)
>
> then:
>
> - set the goal `gl-castle-age-style` to -1
>
> Already defined in my file: `gv-death-match`, `gl-current-age`, `gv-castle-up`, `gl-castle-age-style`.

**Vitruvius:** ```per
(defrule
	(up-compare-const gv-death-match == 0)
	(or
		(up-compare-goal gl-current-age >= gv-castle-up)
		(game-time > 2340)
	)
=>
	(set-goal gl-castle-age-style -1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1020

> **They ask:** Find the mistake in this rule, please. It should ask whether I have more than 0 of `house`, those under construction included.
>
> ```per
> (defrule
> 	(building-type-count-total house 0)
> 	(building-type-count-total lumber-camp == 0)
> 	(building-type-count-total mill == 0)
> 	(unit-type-count villager == 3)
> =>
> 	(set-goal housing-goal 0)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total house > 0)`.

```per
(defrule
	(building-type-count-total house > 0)
	(building-type-count-total lumber-camp == 0)
	(building-type-count-total mill == 0)
	(unit-type-count villager == 3)
=>
	(set-goal housing-goal 0)
)
```

I have read it, not run it.

---

### 1021

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - `my-unique-research` is researched
> - the strategic number `sn-minimum-water-body-size-for-dock` is not `wood-exhaustion`
> - at least one of these:
>   - the strategic number `sn-allow-civilian-defense` is below 3
>   - the strategic number `sn-allow-civilian-offense` is above 0
>
> then:
>
> - set the strategic number `sn-allow-civilian-offense` to 0
> - set the strategic number `sn-allow-civilian-defense` to 3
> - set the strategic number `sn-number-civilian-militia` to 0
>
> Already defined in my file: `wood-exhaustion`.

**Vitruvius:** ```per
(defrule
	(research-completed my-unique-research)
	(strategic-number sn-minimum-water-body-size-for-dock != wood-exhaustion)
	(or
		(strategic-number sn-allow-civilian-defense < 3)
		(strategic-number sn-allow-civilian-offense > 0)
	)
=>
	(set-strategic-number sn-allow-civilian-offense 0)
	(set-strategic-number sn-allow-civilian-defense 3)
	(set-strategic-number sn-number-civilian-militia 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1022

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(civ-selected turkish)
> 	(or
> 		(up-compare-goal gl-enemy-heavy-cavalry-count > 15)
> 		(players-unit-type-count focus-player war-elephant-line > 5)
> 	)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(unit-type-count-total camel-line < 30)
> 	(can-train camel-line)
> =>
> 	(train camel-line)
> )
> ```

**Vitruvius:** When all of this is true:

- I play `turkish`
- at least one of these:
  - the goal `gl-enemy-heavy-cavalry-count` is above 15
  - the focus player has more than 5 of `war-elephant-line`, as far as I have seen
- the goal `gl-current-age` is at least `gv-castle-up`
- I have fewer than 30 of `camel-line`, those in training included
- `camel-line` can be trained now

then:

- train `camel-line`

`gl-enemy-heavy-cavalry-count`, `gl-current-age`, `gv-castle-up`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1023

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(can-build watch-tower)
> 	(current-age == feudal-age)
> 	(building-type-count-total watch-tower == 1)
> 	(goal unit-goal my-unique-unit-line)
> =>
> 	(set-goal increase-town-size-goal watch-tower)
> )
> ```

**Vitruvius:** ```per
(defrule
	(can-build watch-tower)
	(current-age == feudal-age)
	(building-type-count-total watch-tower == 1)
	(goal unit-goal my-unique-unit-line)
=>
	(set-goal increase-town-size-goal watch-tower)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1024

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I am in the Castle Age
> - I have at least 1200 gold
> - I have at most 200 stone
> - stone costs at most 200 gold at the market
> - the market will sell me a lot of stone
>
> then:
>
> - write "need stone" on my own screen only
> - buy a lot of stone

**Vitruvius:** ```per
(defrule
	(current-age == castle-age)
	(gold-amount >= 1200)
	(stone-amount <= 200)
	(commodity-buying-price stone <= 200)
	(can-buy-commodity stone)
=>
	(chat-local-to-self "need stone")
	(buy-commodity stone)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1025

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal combi 1)
> 	(goal military-techs 1)
> 	(unit-type-count-total spearman > 2)
> 	(can-research-with-escrow ri-pikeman)
> =>
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(release-escrow stone)
> 	(research ri-pikeman)
> 	(chat-local-to-self "research pike")
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal combi 1)
	(goal military-techs 1)
	(unit-type-count-total spearman > 2)
	(can-research-with-escrow ri-pikeman)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-pikeman)
	(chat-local-to-self "research pike")
)
```

I have read it, not run it.

---

### 1026

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-current-age` is `gv-castle`
> - the game has lasted less than 1700 seconds (28 minutes 20)
> - the goal `gl-enemy-strategy` is `XBOW-RUSH`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 29
> - set the strategic number `sn-wood-gatherer-percentage` to 44
> - set the strategic number `sn-gold-gatherer-percentage` to 27
>
> Already defined in my file: `gl-current-age`, `gv-castle`, `gl-enemy-strategy`, `XBOW-RUSH`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-castle)
	(game-time < 1700)
	(goal gl-enemy-strategy XBOW-RUSH)
=>
	(set-strategic-number sn-food-gatherer-percentage 29)
	(set-strategic-number sn-wood-gatherer-percentage 44)
	(set-strategic-number sn-gold-gatherer-percentage 27)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1027

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(current-age == dark-age)
> 	(game-time > 13)
> 	(unit-type-count siege-onager > 0)
> =>
> 	(chat-to-all ".")
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Dark Age
- the game has lasted more than 13 seconds
- I have more than 0 of `siege-onager` alive

then:

- say "." to everyone
- switch this rule off, so that it works only once

---

### 1028

> **They ask:** Change one thing: it should ask whether I have fewer than 4 of `siege-workshop`, those under construction included.
>
> ```per
> (defrule
> 	(current-age >= castle-age)
> 	(or
> 		(building-type-count-total town-center >= max-num-of-town-centers-castle-age)
> 		(current-age == imperial-age)
> 	)
> 	(building-type-count-total siege-workshop < 2)
> 	(building-type-count-total archery-range > 0)
> 	(building-type-count-total stable > 0)
> 	(can-build siege-workshop)
> =>
> 	(build siege-workshop)
> 	(chat-local-to-self "Building: Siege Workshop")
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(or
		(building-type-count-total town-center >= max-num-of-town-centers-castle-age)
		(current-age == imperial-age)
	)
	(building-type-count-total siege-workshop < 4)
	(building-type-count-total archery-range > 0)
	(building-type-count-total stable > 0)
	(can-build siege-workshop)
=>
	(build siege-workshop)
	(chat-local-to-self "Building: Siege Workshop")
)
```

The condition was "I have fewer than 2 of `siege-workshop`, those under construction included". Only its number has changed, from 2 to 4.

---

### 1029

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have more than 40 civilians
> - at least one of these:
>   - I have more than 1 of `villager-forager` alive
>   - I have more than 1 of `villager-hunter` alive
> - the goal `gl-current-age` is at least `gv-castle`
>
> then:
>
> - add 2 to the strategic number `sn-food-gatherer-percentage`
> - take 2 from the strategic number `sn-wood-gatherer-percentage`
>
> Already defined in my file: `gl-current-age`, `gv-castle`.

**Vitruvius:** ```per
(defrule
	(civilian-population > 40)
	(or
		(unit-type-count villager-forager > 1)
		(unit-type-count villager-hunter > 1)
	)
	(up-compare-goal gl-current-age >= gv-castle)
=>
	(up-modify-sn sn-food-gatherer-percentage c:+ 2)
	(up-modify-sn sn-wood-gatherer-percentage c:- 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1030

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(building-type-count bombard-tower > 20)
> =>
> 	(chat-to-all "Do you like my fort?")
> 	(disable-self)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(building-type-count bombard-tower > 20)
=>
	(chat-to-all "Do you like my fort?")
	(disable-self)
)
```

I have read it, not run it.

---

### 1031

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have more than 0 of `castle`, those under construction included
> - at least one of these:
>   - the strategic number `sn-stone-gatherer-percentage` is above 4
>   - all of these:
>     - at least one of these:
>       - the game has lasted more than 1800 seconds (30 minutes)
>       - the goal `gl-current-age` is at least `gv-castle-up`
>     - I have more than 2 finished `town-center`
>
> then:
>
> - set the strategic number `sn-stone-gatherer-percentage` to 4
>
> Already defined in my file: `gl-current-age`, `gv-castle-up`.

**Vitruvius:** ```per
(defrule
	(building-type-count-total castle > 0)
	(or
		(strategic-number sn-stone-gatherer-percentage > 4)
		(and
			(or
				(game-time > 1800)
				(up-compare-goal gl-current-age >= gv-castle-up)
			)
			(building-type-count town-center > 2)
		)
	)
=>
	(set-strategic-number sn-stone-gatherer-percentage 4)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1032

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal gl-current-age gv-castle)
> 	(or
> 		(building-type-count-total town-center > 1)
> 		(strategic-number sn-minimum-water-body-size-for-dock == mixed-map-style)
> 	)
> =>
> 	(up-modify-goal gl-food-gp-points c:+ 80)
> 	(up-modify-goal gl-wood-gp-points c:+ 30)
> 	(up-modify-goal gl-gold-gp-points c:+ 40)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is `gv-castle`
- at least one of these:
  - I have more than 1 of `town-center`, those under construction included
  - the strategic number `sn-minimum-water-body-size-for-dock` is `mixed-map-style`

then:

- add 80 to the goal `gl-food-gp-points`
- add 30 to the goal `gl-wood-gp-points`
- add 40 to the goal `gl-gold-gp-points`

`gl-current-age`, `gv-castle`, `mixed-map-style`, `gl-food-gp-points`, `gl-wood-gp-points`, `gl-gold-gp-points`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1033

> **They ask:** Change one thing: it should ask whether I have less than 9050 wood.
>
> ```per
> (defrule
> 	(wood-amount < 9000)
> 	(or
> 		(civilian-population < 60)
> 		(wood-amount < 6500)
> 	)
> 	(civilian-population < 80)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(wood-amount < 9050)
	(or
		(civilian-population < 60)
		(wood-amount < 6500)
	)
	(civilian-population < 80)
=>
	(up-jump-rule 1)
)
```

The condition was "I have less than 9000 wood". Only its number has changed, from 9000 to 9050.

---

### 1034

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - at least one of these:
>   - the goal `gl-super-pocket` is `YES`
>   - the goal `gl-rush-suitability-on-map` is below `AVERAGE`
> - I have less than 100 gold
> - I have fewer than 4 of `town-center`, those under construction included
> - the constant `boom-type` is not `champion`
> - the constant `boom-type` is not `hand-cannoneer`
>
> then:
>
> - skip the next rule of the file
>
> Already defined in my file: `gl-super-pocket`, `YES`, `gl-rush-suitability-on-map`, `AVERAGE`, `boom-type`.

**Vitruvius:** ```per
(defrule
	(or
		(goal gl-super-pocket YES)
		(up-compare-goal gl-rush-suitability-on-map < AVERAGE)
	)
	(gold-amount < 100)
	(building-type-count-total town-center < 4)
	(up-compare-const boom-type != champion)
	(up-compare-const boom-type != hand-cannoneer)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1035

> **They ask:** Find the mistake in this rule, please. It should ask whether I have more than 170 gold.
>
> ```per
> (defrule
> 	(research-completed ri-coinage)
> 	(gold-amount 170)
> 	(goal strategy-goal sling)
> 	(taunt-detected any-computer-ally 124)
> =>
> 	(tribute-to-player this-any-computer-ally gold 100)
> )
> ```

**Vitruvius:** `gold-amount` lacks its comparison. It has to say how it compares: `(gold-amount > 170)`.

```per
(defrule
	(research-completed ri-coinage)
	(gold-amount > 170)
	(goal strategy-goal sling)
	(taunt-detected any-computer-ally 124)
=>
	(tribute-to-player this-any-computer-ally gold 100)
)
```

I have read it, not run it.

---

### 1036

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-strategy` is `turkish-fast-imp`
> - I have fewer than 4 of `scout-cavalry-line`, those in training included
> - I am in the Imperial Age
> - I have more than 1 of `mining-camp`, those under construction included
> - I have more than 1 of `archery-range`, those under construction included
> - the game has lasted more than 1800 seconds (30 minutes)
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 41
> - set the strategic number `sn-wood-gatherer-percentage` to 30
> - set the strategic number `sn-gold-gatherer-percentage` to 29
>
> Already defined in my file: `gl-strategy`, `turkish-fast-imp`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy turkish-fast-imp)
	(unit-type-count-total scout-cavalry-line < 4)
	(current-age == imperial-age)
	(building-type-count-total mining-camp > 1)
	(building-type-count-total archery-range > 1)
	(game-time > 1800)
=>
	(set-strategic-number sn-food-gatherer-percentage 41)
	(set-strategic-number sn-wood-gatherer-percentage 30)
	(set-strategic-number sn-gold-gatherer-percentage 29)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1037

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(goal gl-advanced-infantry heavy-swordsmen)
> 	(current-age < imperial-age)
> 	(building-type-count castle == 0)
> =>
> 	(set-goal gl-advanced-cavalry 0)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-unit-selection-block` is not 1
- the goal `gl-strategy` is `default`
- the goal `gl-advanced-infantry` is `heavy-swordsmen`
- I am before the Imperial Age
- I have exactly 0 finished `castle`

then:

- set the goal `gl-advanced-cavalry` to 0

`gl-unit-selection-block`, `gl-strategy`, `default`, `gl-advanced-infantry`, `heavy-swordsmen`, `gl-advanced-cavalry`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1038

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(current-age >= castle-age)
> 	(unit-type-count-total knight-line < max-num-monks)
> 	(can-train monk)
> =>
> 	(train monk)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(unit-type-count-total knight-line < max-num-monks)
	(can-train monk)
=>
	(train monk)
	(chat-local-to-self "training")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1039

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - I play `persian`
>   - the constant `boom-type` is `my-unique-unit`
> - the goal `gl-current-age` is at least `gv-castle-up`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 54
> - set the strategic number `sn-wood-gatherer-percentage` to 21
> - set the strategic number `sn-gold-gatherer-percentage` to 25
> - set the goal `CASTLE` to 2
>
> Already defined in my file: `boom-type`, `gl-current-age`, `gv-castle-up`, `CASTLE`.

**Vitruvius:** ```per
(defrule
	(or
		(civ-selected persian)
		(up-compare-const boom-type == my-unique-unit)
	)
	(up-compare-goal gl-current-age >= gv-castle-up)
=>
	(set-strategic-number sn-food-gatherer-percentage 54)
	(set-strategic-number sn-wood-gatherer-percentage 21)
	(set-strategic-number sn-gold-gatherer-percentage 25)
	(set-goal CASTLE 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1040

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(game-time > 2100)
> 	(current-age > feudal-age)
> =>
> 	(up-jump-rule 11)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(game-time > 2100)
	(current-age > feudal-age)
=>
	(up-jump-rule 11)
)
```

I have read it, not run it.

---

### 1041

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `combi` is 1
> - the goal `blacksmith-techs` is 1
> - at least one of these:
>   - I have more than 3 of `archer-line`, those in training included
>   - at least one of these:
>     - I have more than 3 of `skirmisher-line`, those in training included
>     - I have more than 3 of `cavalry-archer-line`, those in training included
> - `ri-thumb-ring` can be researched now if the saved resources count
>
> then:
>
> - free the saved wood
> - free the saved food
> - free the saved gold
> - free the saved stone
> - research `ri-thumb-ring`
> - write "research thumb ring" on my own screen only
>
> Already defined in my file: `combi`, `blacksmith-techs`.

**Vitruvius:** ```per
(defrule
	(goal combi 1)
	(goal blacksmith-techs 1)
	(or
		(unit-type-count-total archer-line > 3)
		(or
			(unit-type-count-total skirmisher-line > 3)
			(unit-type-count-total cavalry-archer-line > 3)
		)
	)
	(can-research-with-escrow ri-thumb-ring)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-thumb-ring)
	(chat-local-to-self "research thumb ring")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1042

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(civ-selected turkish)
> 	(goal gl-current-age gv-imperial)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 38)
> 	(set-strategic-number sn-wood-gatherer-percentage 32)
> 	(set-strategic-number sn-gold-gatherer-percentage 30)
> )
> ```

**Vitruvius:** When all of this is true:

- I play `turkish`
- the goal `gl-current-age` is `gv-imperial`

then:

- set the strategic number `sn-food-gatherer-percentage` to 38
- set the strategic number `sn-wood-gatherer-percentage` to 32
- set the strategic number `sn-gold-gatherer-percentage` to 30

`gl-current-age`, `gv-imperial`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1043

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(up-compare-goal gl-eew-strategy-type >= fast-imp)
> 	(soldier-count > 25)
> 	(current-age-time > 400)
> 	(not (town-under-attack))
> 	(unit-type-count-total battering-ram-line < 3)
> 	(can-train battering-ram-line)
> =>
> 	(train battering-ram-line)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-eew-strategy-type >= fast-imp)
	(soldier-count > 25)
	(current-age-time > 400)
	(not (town-under-attack))
	(unit-type-count-total battering-ram-line < 3)
	(can-train battering-ram-line)
=>
	(train battering-ram-line)
	(chat-local-to-self "training")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1044

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the focus player plays `turkish`
> - the game has lasted more than 2100 seconds (35 minutes)
> - the focus player is in the Castle Age or later
> - the focus player has more than 14 of `skirmisher-line`, as far as I have seen
>
> then:
>
> - say "Skirmisher, the Turkish unique unit." to everyone
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(players-civ focus-player turkish)
	(game-time > 2100)
	(players-current-age focus-player >= castle-age)
	(players-unit-type-count focus-player skirmisher-line > 14)
=>
	(chat-to-all "Skirmisher, the Turkish unique unit.")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1045

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(or
> 		(unit-type-count spearman-line > mid-number-upgrade)
> 		(strategic-number sn-minimum_water-body-size-for-dock > water-mixed)
> 	)
> 	(can-research-with-escrow ri-halberdier)
> =>
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(set-escrow-percentage food 0)
> 	(set-escrow-percentage gold 0)
> 	(research ri-halberdier)
> 	(set-goal escrow-purpose-goal 0)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(or
		(unit-type-count spearman-line > mid-number-upgrade)
		(strategic-number sn-minimum-water-body-size-for-dock > water-mixed)
	)
	(can-research-with-escrow ri-halberdier)
=>
	(release-escrow food)
	(release-escrow gold)
	(set-escrow-percentage food 0)
	(set-escrow-percentage gold 0)
	(research ri-halberdier)
	(set-goal escrow-purpose-goal 0)
)
```

I have read it, not run it.

---

### 1046

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-strategy` is `eew-strategy`
> - the goal `gl-eagles` is `heavy-eagles`
> - the goal `TSA` is 0
> - every enemy is in the Castle Age or earlier
> - the strategic number `sn-maximum-town-size` is at least 254
>
> then:
>
> - set the strategic number `sn-maximum-town-size` to 25
> - set the strategic number `sn-special-attack-type2` to `villager`
> - set the strategic number `sn-special-attack-influence2` to 255
>
> Already defined in my file: `gl-strategy`, `eew-strategy`, `gl-eagles`, `heavy-eagles`, `TSA`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy eew-strategy)
	(goal gl-eagles heavy-eagles)
	(goal TSA 0)
	(players-current-age every-enemy <= castle-age)
	(strategic-number sn-maximum-town-size >= 254)
=>
	(set-strategic-number sn-maximum-town-size 25)
	(set-strategic-number sn-special-attack-type2 villager)
	(set-strategic-number sn-special-attack-influence2 255)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1047

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(civ-selected mayan)
> 	(random-number >= 1)
> 	(random-number < 1)
> 	(up-compare-goal gl-slinging < 1005)
> =>
> 	(set-goal gl-slinging 1001)
> )
> ```

**Vitruvius:** When all of this is true:

- I play `mayan`
- the random number is at least 1
- the random number is below 1
- the goal `gl-slinging` is below 1005

then:

- set the goal `gl-slinging` to 1001

`gl-slinging`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 1048

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-feudal-up)
> 	(goal CASTLE 2)
> 	(building-type-count-total castle > 0)
> =>
> 	(up-modify-sn sn-food-gatherer-percentage c:+ 5)
> 	(up-modify-sn sn-wood-gatherer-percentage c:- 5)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-feudal-up)
	(goal CASTLE 2)
	(building-type-count-total castle > 0)
=>
	(up-modify-sn sn-food-gatherer-percentage c:+ 5)
	(up-modify-sn sn-wood-gatherer-percentage c:- 5)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1049

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `strategy-goal` is not `flush`
> - the goal `increase-town-size-goal` is 0
> - I have more than 300 food
> - not all of these together:
>   - the goal `strategy-goal` is `sling`
>   - I have been in this age for less than 600 seconds (10 minutes)
> - I have more than 0 finished `town-center`
> - at least one of these:
>   - at least one of these:
>     - I have more than 0 of `stable`, those under construction included
>     - I have more than 0 of `archery-range`, those under construction included
>   - I have more than 0 of `market`, those under construction included
> - I have fewer than `number-blacksmiths` of `blacksmith`, those under construction included
> - I can pay for `blacksmith`
>
> then:
>
> - start the timer `increase-town-size-timer` with 3 seconds
> - set the goal `increase-town-size-goal` to `blacksmith`
>
> Already defined in my file: `strategy-goal`, `flush`, `increase-town-size-goal`, `sling`, `number-blacksmiths`, `increase-town-size-timer`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal strategy-goal != flush)
	(goal increase-town-size-goal 0)
	(food-amount > 300)
	(nand
		(goal strategy-goal sling)
		(current-age-time < 600)
	)
	(building-type-count town-center > 0)
	(or
		(or
			(building-type-count-total stable > 0)
			(building-type-count-total archery-range > 0)
		)
		(building-type-count-total market > 0)
	)
	(building-type-count-total blacksmith < number-blacksmiths)
	(can-afford-building blacksmith)
=>
	(enable-timer increase-town-size-timer 3)
	(set-goal increase-town-size-goal blacksmith)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1050

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(goal gl-strategy-control defences-needed)
> 	(unit-type-count-total mangonel-line < 1)
> =>
> 	(train mangonel-line)
> )
> ```

**Vitruvius:** It gives the order without asking whether it can be obeyed. `(can-train mangonel-line)` belongs among the conditions: it asks for the price, the age and the building at once.

```per
(defrule
	(goal gl-strategy-control defences-needed)
	(unit-type-count-total mangonel-line < 1)
	(can-train mangonel-line)
=>
	(train mangonel-line)
)
```

I have read it, not run it.

---

### 1051

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I have at least 8 of `villager` alive
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 83
> - set the strategic number `sn-wood-gatherer-percentage` to 17
> - set the strategic number `sn-gold-gatherer-percentage` to 0
> - set the strategic number `sn-stone-gatherer-percentage` to 0
> - set the strategic number `sn-maximum-wood-drop-distance` to `wood-distance2`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `wood-distance2`.

**Vitruvius:** ```per
(defrule
	(unit-type-count villager >= 8)
=>
	(set-strategic-number sn-food-gatherer-percentage 83)
	(set-strategic-number sn-wood-gatherer-percentage 17)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(set-strategic-number sn-maximum-wood-drop-distance wood-distance2)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1052

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(goal gl-advanced-cavalry LC)
> =>
> 	(up-modify-goal gl-food-gp-points c:+ 160)
> 	(up-modify-goal gl-wood-gp-points c:+ 80)
> 	(up-modify-goal gl-gold-gp-points c:+ 40)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-advanced-cavalry` is `LC`

then:

- add 160 to the goal `gl-food-gp-points`
- add 80 to the goal `gl-wood-gp-points`
- add 40 to the goal `gl-gold-gp-points`

`gl-advanced-cavalry`, `LC`, `gl-food-gp-points`, `gl-wood-gp-points`, `gl-gold-gp-points`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1053

> **They ask:** Change one thing: it should ask whether I have less than 400 wood.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-imperial)
> 	(wood-amount < 300)
> 	(food-amount < 300)
> 	(gold-amount > 400)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 23)
> 	(set-strategic-number sn-wood-gatherer-percentage 37)
> 	(set-strategic-number sn-gold-gatherer-percentage 20)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-imperial)
	(wood-amount < 400)
	(food-amount < 300)
	(gold-amount > 400)
=>
	(set-strategic-number sn-food-gatherer-percentage 23)
	(set-strategic-number sn-wood-gatherer-percentage 37)
	(set-strategic-number sn-gold-gatherer-percentage 20)
)
```

The condition was "I have less than 300 wood". Only its number has changed, from 300 to 400.

---

### 1054

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I am in the Castle Age
>
> then:
>
> - set the strategic number `sn-camp-max-distance` to `half-map-size`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `half-map-size`.

**Vitruvius:** ```per
(defrule
	(current-age == castle-age)
=>
	(set-strategic-number sn-camp-max-distance half-map-size)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1055

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(current-age == castle-age)
> 	(current-age-time >= 120)
> 	(current-age-time < 240)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 32)
> 	(set-strategic-number sn-wood-gatherer-percentage 47)
> 	(set-strategic-number sn-gold-gatherer-percentage 21)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(current-age == castle-age)
	(current-age-time >= 120)
	(current-age-time < 240)
=>
	(set-strategic-number sn-food-gatherer-percentage 32)
	(set-strategic-number sn-wood-gatherer-percentage 47)
	(set-strategic-number sn-gold-gatherer-percentage 21)
)
```

I have read it, not run it.

---

[Next page](rules_v1_16.md)
