# For the next class: real rules of real AIs, to read, write, change and mend, page 10 of 25

### 632

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
> 	(or
> 		(goal unit-goal skirmisher)
> 		(goal unit-goal archer)
> 	)
> 	(current-age < castle-age)
> =>
> 	(set-goal strategy-goal rush)
> 	(set-goal unit-goal knight)
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-minimum-water-body-size-for-dock` is `water-islands`
- at least one of these:
  - the goal `unit-goal` is `skirmisher`
  - the goal `unit-goal` is `archer`
- I am before the Castle Age

then:

- set the goal `strategy-goal` to `rush`
- set the goal `unit-goal` to `knight`

`water-islands`, `unit-goal`, `strategy-goal`, `rush`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 633

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(building-type-count-total town-center > 2)
> =>
> 	(set-goal TC -1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(building-type-count-total town-center > 2)
=>
	(set-goal TC -1)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 634

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
> - at least one of these:
>   - the goal `nr-map-goal` is 1
>   - the goal `position-goal` is `pocket`
> - the random number is below 80
> - the random number is above 60
> - the game has lasted more than 13 seconds
> - the game has lasted less than 60 seconds (1 minute)
>
> then:
>
> - set the goal `unit-goal` to `scorpion`
> - set the goal `control-goal` to 0
> - set the goal `ranged-unit-type-goal` to `scorpion`
> - set the goal `strategy-goal` to `boom`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `water-islands`, `nr-map-goal`, `position-goal`, `pocket`, `unit-goal`, `control-goal`, `ranged-unit-type-goal`, `strategy-goal`, `boom`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(or
		(goal nr-map-goal 1)
		(goal position-goal pocket)
	)
	(random-number < 80)
	(random-number > 60)
	(game-time > 13)
	(game-time < 60)
=>
	(set-goal unit-goal scorpion)
	(set-goal control-goal 0)
	(set-goal ranged-unit-type-goal scorpion)
	(set-goal strategy-goal boom)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 635

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(up-compare-goal gl-strategy-type >= FC)
> 	(up-compare-goal gl-current-age >= gv-dark-up)
> 	(up-compare-goal gl-current-age <= gv-feudal)
> 	(strategic-number sn-gold-gatherer-percentage < 17)
> 	(dropsite-min-distance gold < 4)
> 	(or
> 		(goal gl-DRUSH-CONTROL MILITIAS-DONE)
> 		(goal gl-DRUSH-CONTROL DRUSH-OVER)
> 	)
> =>
> 	(set-strategic-number sn-gold-gatherer-percentage 17)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(up-compare-goal gl-strategy-type >= FC)
	(up-compare-goal gl-current-age >= gv-dark-up)
	(up-compare-goal gl-current-age <= gv-feudal)
	(strategic-number sn-gold-gatherer-percentage < 17)
	(dropsite-min-distance gold < 4)
	(or
		(goal gl-DRUSH-CONTROL MILITIAS-DONE)
		(goal gl-DRUSH-CONTROL DRUSH-OVER)
	)
=>
	(set-strategic-number sn-gold-gatherer-percentage 17)
)
```

I have read it, not run it.

---

### 636

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is `water-islands`
> - I have fewer than 12 of `dock`, those under construction included
> - `dock` can be built now
>
> then:
>
> - build `dock`
>
> Already defined in my file: `water-islands`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
	(building-type-count-total dock < 12)
	(can-build dock)
=>
	(build dock)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 637

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(goal escrow-purpose-goal navy)
> 	(or
> 		(nor
> 			(research-available ri-fast-fire-ship)
> 			(research-available ri-galleon)
> 		)
> 		(building-type-count dock == 0)
> 	)
> =>
> 	(set-goal escrow-purpose-goal 0)
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(set-escrow-percentage wood 0)
> 	(set-escrow-percentage food 0)
> 	(set-escrow-percentage gold 0)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `escrow-purpose-goal` is `navy`
- at least one of these:
  - none of these:
    - `ri-fast-fire-ship` is open to my civilization and its requirements are met
    - `ri-galleon` is open to my civilization and its requirements are met
  - I have exactly 0 finished `dock`

then:

- set the goal `escrow-purpose-goal` to 0
- free the saved wood
- free the saved food
- free the saved gold
- save 0 percent of the wood that comes in
- save 0 percent of the food that comes in
- save 0 percent of the gold that comes in

`escrow-purpose-goal`, `navy`, `ri-fast-fire-ship`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 638

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(current-age >= castle-age)
> 	(or
> 		(game-time > 2700)
> 		(death-match-game)
> 	)
> 	(nand
> 		(goal strategy-goal fast-imp)
> 		(current-age-time < 900)
> 	)
> 	(goal control-goal 0)
> =>
> 	(set-goal control-goal militiaman-line)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(or
		(game-time > 2700)
		(death-match-game)
	)
	(nand
		(goal strategy-goal fast-imp)
		(current-age-time < 900)
	)
	(goal control-goal 0)
=>
	(set-goal control-goal militiaman-line)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 639

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - at least one of these:
>   - all of these:
>     - the goal `unit-goal` is `knight`
>     - the game has lasted more than 1800 seconds (30 minutes)
>   - all of these:
>     - the goal `unit-goal` is `scorpion`
>     - I have at least `tc-level-four` of `town-center`, those under construction included
> - the nearest stone lies less than 6 tiles from a drop site
>
> then:
>
> - set the goal `control-goal` to `my-unique-unit-line`
> - set the goal `uu-up-goal` to 1
> - switch this rule off, so that it works only once
>
> Already defined in my file: `unit-goal`, `tc-level-four`, `control-goal`, `uu-up-goal`.

**Vitruvius:** ```per
(defrule
	(or
		(and
			(goal unit-goal knight)
			(game-time > 1800)
		)
		(and
			(goal unit-goal scorpion)
			(building-type-count-total town-center >= tc-level-four)
		)
	)
	(dropsite-min-distance stone < 6)
=>
	(set-goal control-goal my-unique-unit-line)
	(set-goal uu-up-goal 1)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 640

> **They ask:** Find the mistake in this rule, please. It should ask whether I have at least `tc-level-five` of `town-center`, those under construction included.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(building-type-count-total town-center tc-level-five)
> 	(building-type-count-total stable < 8)
> 	(goal unit-goal knight)
> 	(wood-amount >= 175)
> =>
> 	(set-goal increase-town-size-goal stable)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total town-center >= tc-level-five)`.

```per
(defrule
	(goal increase-town-size-goal 0)
	(building-type-count-total town-center >= tc-level-five)
	(building-type-count-total stable < 8)
	(goal unit-goal knight)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal stable)
	(enable-timer increase-town-size-timer 3)
)
```

I have read it, not run it.

---

### 641

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `MILITARY` is 0
> - my town is under attack
> - the goal `gl-enemy-units-in-town` is above 10
>
> then:
>
> - set the goal `gl-town-under-attack` to 1
>
> Already defined in my file: `MILITARY`, `gl-enemy-units-in-town`, `gl-town-under-attack`.

**Vitruvius:** ```per
(defrule
	(goal MILITARY 0)
	(town-under-attack)
	(up-compare-goal gl-enemy-units-in-town > 10)
=>
	(set-goal gl-town-under-attack 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 642

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(gold-amount >= 1500)
> 	(food-amount <= 200)
> 	(can-buy-commodity food)
> =>
> 	(chat-local-to-self "Food panic")
> 	(buy-commodity food)
> )
> ```

**Vitruvius:** When all of this is true:

- I have at least 1500 gold
- I have at most 200 food
- the market will sell me a lot of food

then:

- write "Food panic" on my own screen only
- buy a lot of food

---

### 643

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(up-compare-goal strategy-goal != boom)
> 	(goal unit-goal knight)
> 	(dropsite-min-distance stone <= 6)
> 	(building-type-count-total town-center < tc-level-three)
> 	(stone-amount < 100)
> 	(civilian-population < 100)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 43)
> 	(set-strategic-number sn-wood-gatherer-percentage 31)
> 	(set-strategic-number sn-gold-gatherer-percentage 22)
> 	(set-strategic-number sn-stone-gatherer-percentage 4)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal strategy-goal != boom)
	(goal unit-goal knight)
	(dropsite-min-distance stone <= 6)
	(building-type-count-total town-center < tc-level-three)
	(stone-amount < 100)
	(civilian-population < 100)
=>
	(set-strategic-number sn-food-gatherer-percentage 43)
	(set-strategic-number sn-wood-gatherer-percentage 31)
	(set-strategic-number sn-gold-gatherer-percentage 22)
	(set-strategic-number sn-stone-gatherer-percentage 4)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 644

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - at least one of these:
>   - I play `japanese`
>   - I play `viking`
> - the goal `CASTLE` is not 0
> - `my-unique-unit-upgrade` is open to my civilization and its requirements are met
>
> then:
>
> - add 35 to the goal `gl-gold-gp-points`
>
> Already defined in my file: `CASTLE`, `my-unique-unit-upgrade`, `gl-gold-gp-points`.

**Vitruvius:** ```per
(defrule
	(or
		(civ-selected japanese)
		(civ-selected viking)
	)
	(up-compare-goal CASTLE != 0)
	(research-available my-unique-unit-upgrade)
=>
	(up-modify-goal gl-gold-gp-points c:+ 35)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 645

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(strategic-number sn-minimum_water-body-size-for-dock < water-islands)
> 	(current-age == dark-age)
> 	(random-number < 60)
> 	(game-time > 13)
> 	(game-time < 60)
> 	(goal nr-map-goal -1)
> =>
> 	(set-goal strategy-goal flush)
> 	(set-goal unit-goal skirmisher)
> 	(disable-self)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(current-age == dark-age)
	(random-number < 60)
	(game-time > 13)
	(game-time < 60)
	(goal nr-map-goal -1)
=>
	(set-goal strategy-goal flush)
	(set-goal unit-goal skirmisher)
	(disable-self)
)
```

I have read it, not run it.

---

### 646

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the timer `t-gather-idle-soldiers` has run out
> - the strategic number `sn-gather-idle-soldiers-at-center` is 1
>
> then:
>
> - set the strategic number `sn-gather-idle-soldiers-at-center` to 0
>
> Already defined in my file: `t-gather-idle-soldiers`.

**Vitruvius:** ```per
(defrule
	(timer-triggered t-gather-idle-soldiers)
	(strategic-number sn-gather-idle-soldiers-at-center == 1)
=>
	(set-strategic-number sn-gather-idle-soldiers-at-center 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 647

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(strategic-number sn-maximum-town-size >= 40)
> 	(goal unit-goal archer)
> 	(or
> 		(players-building-type-count target-player lumber-camp > 0)
> 		(players-building-type-count target-player mining-camp > 0)
> 	)
> 	(players-unit-type-count target-player mangonel-line < 1)
> 	(game-time < 2100)
> =>
> 	(set-goal split-rule-goal 29)
> 	(chat-local-to-self "switch to DUC")
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-maximum-town-size` is at least 40
- the goal `unit-goal` is `archer`
- at least one of these:
  - the target player has more than 0 of `lumber-camp`, as far as I have seen
  - the target player has more than 0 of `mining-camp`, as far as I have seen
- the target player has fewer than 1 of `mangonel-line`, as far as I have seen
- the game has lasted less than 2100 seconds (35 minutes)

then:

- set the goal `split-rule-goal` to 29
- write "switch to DUC" on my own screen only

`unit-goal`, `split-rule-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 648

> **They ask:** Change one thing: it should ask whether the game has lasted less than 110 seconds (1 minute 50).
>
> ```per
> (defrule
> 	(current-age == dark-age)
> 	(game-time > 13)
> 	(game-time < 60)
> 	(goal strategy-goal flush)
> 	(random-number < 40)
> 	(goal nr-map-goal -1)
> =>
> 	(set-goal unit-goal archer)
> 	(set-goal ranged-unit-type-goal archer)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age == dark-age)
	(game-time > 13)
	(game-time < 110)
	(goal strategy-goal flush)
	(random-number < 40)
	(goal nr-map-goal -1)
=>
	(set-goal unit-goal archer)
	(set-goal ranged-unit-type-goal archer)
	(disable-self)
)
```

The condition was "the game has lasted less than 60 seconds (1 minute)". Only its number has changed, from 60 to 110.

---

### 649

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-strategy-control` is `defences-needed`
> - I have fewer than 4 of `scorpion-line`, those in training included
> - `scorpion-line` can be trained now
>
> then:
>
> - train `scorpion-line`
>
> Already defined in my file: `gl-strategy-control`, `defences-needed`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy-control defences-needed)
	(unit-type-count-total scorpion-line < 4)
	(can-train scorpion-line)
=>
	(train scorpion-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 650

> **They ask:** Find the mistake in this rule, please. It should ask whether I have more than 0 of `castle`, those under construction included.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(or
> 		(building-type-count-total castle 0)
> 		(stone-amount >= castle-stone)
> 	)
> 	(up-compare-goal gl-my-villager-count-total >= 40)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 25)
> 	(set-strategic-number sn-wood-gatherer-percentage 32)
> 	(set-strategic-number sn-gold-gatherer-percentage 23)
> 	(set-strategic-number sn-stone-gatherer-percentage 8)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total castle > 0)`.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(or
		(building-type-count-total castle > 0)
		(stone-amount >= castle-stone)
	)
	(up-compare-goal gl-my-villager-count-total >= 40)
=>
	(set-strategic-number sn-food-gatherer-percentage 25)
	(set-strategic-number sn-wood-gatherer-percentage 32)
	(set-strategic-number sn-gold-gatherer-percentage 23)
	(set-strategic-number sn-stone-gatherer-percentage 8)
)
```

I have read it, not run it.

---

### 651

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - at least one of these:
>   - I am in the Imperial Age
>   - the goal `g-age-status` is `gv-advancing-to-imperial`
> - I have more than 1500 wood
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 55
> - set the strategic number `sn-wood-gatherer-percentage` to 20
> - set the strategic number `sn-gold-gatherer-percentage` to 20
> - set the strategic number `sn-stone-gatherer-percentage` to 5
>
> Already defined in my file: `g-age-status`, `gv-advancing-to-imperial`.

**Vitruvius:** ```per
(defrule
	(or
		(current-age == imperial-age)
		(goal g-age-status gv-advancing-to-imperial)
	)
	(wood-amount > 1500)
=>
	(set-strategic-number sn-food-gatherer-percentage 55)
	(set-strategic-number sn-wood-gatherer-percentage 20)
	(set-strategic-number sn-gold-gatherer-percentage 20)
	(set-strategic-number sn-stone-gatherer-percentage 5)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 652

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(true)
> =>
> 	(set-goal gl-feudal-archery archers)
> 	(set-goal gl-feudal-infantry men-at-arms)
> 	(set-goal gl-strategy-aggressiveness-level HIGH)
> 	(set-goal gl-strategy-type basic-flush)
> 	(set-goal gl-strategy flush)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- always

then:

- set the goal `gl-feudal-archery` to `archers`
- set the goal `gl-feudal-infantry` to `men-at-arms`
- set the goal `gl-strategy-aggressiveness-level` to `HIGH`
- set the goal `gl-strategy-type` to `basic-flush`
- set the goal `gl-strategy` to `flush`
- switch this rule off, so that it works only once

`gl-feudal-archery`, `archers`, `gl-feudal-infantry`, `men-at-arms`, `gl-strategy-aggressiveness-level`, `HIGH` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 653

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(or
> 		(goal gl-strategy-class basic-class)
> 		(and
> 			(building-type-count-total farm < 6)
> 			(up-compare-goal gl-strategy-type >= FC)
> 		)
> 	)
> 	(goal gl-current-age gv-feudal-up)
> 	(research-completed ri-horse-collar)
> 	(building-type-count-total farm g:< gl-max-farm-count)
> =>
> 	(set-goal gl-farming 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(or
		(goal gl-strategy-class basic-class)
		(and
			(building-type-count-total farm < 6)
			(up-compare-goal gl-strategy-type >= FC)
		)
	)
	(goal gl-current-age gv-feudal-up)
	(research-completed ri-horse-collar)
	(building-type-count-total farm g:< gl-max-farm-count)
=>
	(set-goal gl-farming 1)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 654

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the constant `UU-type` is not `archery-class`
> - the constant `UU-type` is not `cavalry-archer-class`
>
> then:
>
> - skip the next 6 rules of the file
>
> Already defined in my file: `UU-type`.

**Vitruvius:** ```per
(defrule
	(up-compare-const UU-type != archery-class)
	(up-compare-const UU-type != cavalry-archer-class)
=>
	(up-jump-rule 6)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 655

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal combi 1)
> 	(goal economic-techs 1)
> 	(can-research-with-escrow ri-double-bit-axe)
> =>
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(release-escrow stone)
> 	(research ri-double-bit-axe)
> 	(chat-local-to-self "research double bit axe")
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal combi 1)
	(goal economic-techs 1)
	(can-research-with-escrow ri-double-bit-axe)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-double-bit-axe)
	(chat-local-to-self "research double bit axe")
)
```

I have read it, not run it.

---

### 656

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-current-age` is `gv-dark-up`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 48
> - set the strategic number `sn-wood-gatherer-percentage` to 38
> - set the strategic number `sn-gold-gatherer-percentage` to 14
> - set the goal `gl-disable-mining-upgrades` to `YES`
>
> Already defined in my file: `gl-current-age`, `gv-dark-up`, `gl-disable-mining-upgrades`, `YES`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-dark-up)
=>
	(set-strategic-number sn-food-gatherer-percentage 48)
	(set-strategic-number sn-wood-gatherer-percentage 38)
	(set-strategic-number sn-gold-gatherer-percentage 14)
	(set-goal gl-disable-mining-upgrades YES)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 657

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(unit-type-count villager >= 12)
> =>
> 	(set-strategic-number sn-maximum-food-drop-distance 15)
> 	(set-strategic-number sn-maximum-gold-drop-distance 14)
> 	(set-strategic-number sn-maximum-stone-drop-distance 14)
> 	(set-strategic-number sn-maximum-hunt-drop-distance 24)
> 	(set-strategic-number sn-cap-civilian-builders 100)
> 	(set-strategic-number sn-cap-civilian-gatherers 100)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- I have at least 12 of `villager` alive

then:

- set the strategic number `sn-maximum-food-drop-distance` to 15
- set the strategic number `sn-maximum-gold-drop-distance` to 14
- set the strategic number `sn-maximum-stone-drop-distance` to 14
- set the strategic number `sn-maximum-hunt-drop-distance` to 24
- set the strategic number `sn-cap-civilian-builders` to 100
- set the strategic number `sn-cap-civilian-gatherers` to 100
- switch this rule off, so that it works only once

---

### 658

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(up-compare-goal strategy-goal != sling)
> 	(nand
> 		(goal under-attack-goal 1)
> 		(population < 45)
> 	)
> 	(taunt-detected any-ally 130)
> 	(or
> 		(food-amount < 1000)
> 		(or
> 			(wood-amount < 800)
> 			(gold-amount < 700)
> 		)
> 	)
> 	(building-type-count-total town-center > 0)
> =>
> 	(chat-to-player this-any-ally "1")
> 	(chat-to-allies "Yes, I do.")
> 	(acknowledge-taunt this-any-ally 130)
> 	(acknowledge-taunt my-player-number 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal strategy-goal != sling)
	(nand
		(goal under-attack-goal 1)
		(population < 45)
	)
	(taunt-detected any-ally 130)
	(or
		(food-amount < 1000)
		(or
			(wood-amount < 800)
			(gold-amount < 700)
		)
	)
	(building-type-count-total town-center > 0)
=>
	(chat-to-player this-any-ally "1")
	(chat-to-allies "Yes, I do.")
	(acknowledge-taunt this-any-ally 130)
	(acknowledge-taunt my-player-number 1)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 659

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - `imperial-age` can be researched now
>
> then:
>
> - research `imperial-age`
> - set the goal `g-age-status` to `gv-advancing-to-imperial`
> - say "Researching Imperial Age" to the allies
>
> Already defined in my file: `g-age-status`, `gv-advancing-to-imperial`.

**Vitruvius:** ```per
(defrule
	(can-research imperial-age)
=>
	(research imperial-age)
	(set-goal g-age-status gv-advancing-to-imperial)
	(chat-to-allies "Researching Imperial Age")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 660

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(can-research ri-wheel-barrow)
> 	(research ri-wheel-barrow)
> 	(chat-to-allies "Researching wheel barrow.")
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(can-research ri-wheel-barrow)
=>
	(research ri-wheel-barrow)
	(chat-to-allies "Researching wheel barrow.")
)
```

I have read it, not run it.

---

### 661

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-castle`
> - I have fewer than 3 of `town-center`, those under construction included
> - the goal `TC` is 1
> - I have fewer than 100 of `villager`, those in training included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 17
> - set the strategic number `sn-wood-gatherer-percentage` to 53
> - set the strategic number `sn-gold-gatherer-percentage` to 30
>
> Already defined in my file: `gl-current-age`, `gv-castle`, `TC`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle)
	(building-type-count-total town-center < 3)
	(goal TC 1)
	(unit-type-count-total villager < 100)
=>
	(set-strategic-number sn-food-gatherer-percentage 17)
	(set-strategic-number sn-wood-gatherer-percentage 53)
	(set-strategic-number sn-gold-gatherer-percentage 30)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 662

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(goal g-train-spear gv-no)
> 	(goal g-time-to-train gv-ttt-spear)
> =>
> 	(set-goal g-time-to-train gv-ttt-sword)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `g-train-spear` is `gv-no`
- the goal `g-time-to-train` is `gv-ttt-spear`

then:

- set the goal `g-time-to-train` to `gv-ttt-sword`

`g-train-spear`, `gv-no`, `g-time-to-train`, `gv-ttt-spear`, `gv-ttt-sword`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 663

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(goal CASTLE 2)
> 	(or
> 		(up-compare-goal gl-enemy-huskarl-count > 0)
> 		(research-completed ri-long-swordsman)
> 	)
> 	(players-civ every-enemy gothic)
> =>
> 	(set-goal CASTLE 4)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(goal CASTLE 2)
	(or
		(up-compare-goal gl-enemy-huskarl-count > 0)
		(research-completed ri-long-swordsman)
	)
	(players-civ every-enemy gothic)
=>
	(set-goal CASTLE 4)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 664

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is at most `mixed-map-style`
> - at least one of these:
>   - the goal `gl-strategy` is at most `controlled-flush`
>   - the goal `gl-strategy` is `ranged-rush-strategy`
>
> then:
>
> - set the goal `gl-strategy` to `backup-strategy`
> - set the goal `gl-strategy-type` to `FC2`
> - set the goal `gl-strategy-aggressiveness-level` to `LOW`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `mixed-map-style`, `gl-strategy`, `controlled-flush`, `ranged-rush-strategy`, `backup-strategy`, `gl-strategy-type`, `FC2`, `gl-strategy-aggressiveness-level`, `LOW`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock <= mixed-map-style)
	(or
		(up-compare-goal gl-strategy <= controlled-flush)
		(goal gl-strategy ranged-rush-strategy)
	)
=>
	(set-goal gl-strategy backup-strategy)
	(set-goal gl-strategy-type FC2)
	(set-goal gl-strategy-aggressiveness-level LOW)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 665

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I am in the Feudal Age.
>
> ```per
> (defrule
> 	(goal gl-feudal-archery skirmishers)
> 	(up-compare-goal gl-current-age >= gv-dark-up)
> 	(or
> 		(and
> 			(current-age feudal-age)
> 			(game-time < 1170)
> 		)
> 		(wood-amount > 400)
> 	)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 43)
> 	(set-strategic-number sn-wood-gatherer-percentage 57)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age == feudal-age)`.

```per
(defrule
	(goal gl-feudal-archery skirmishers)
	(up-compare-goal gl-current-age >= gv-dark-up)
	(or
		(and
			(current-age == feudal-age)
			(game-time < 1170)
		)
		(wood-amount > 400)
	)
=>
	(set-strategic-number sn-food-gatherer-percentage 43)
	(set-strategic-number sn-wood-gatherer-percentage 57)
)
```

I have read it, not run it.

---

### 666

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - at least one of these:
>   - all of these:
>     - I have more than 0 of `sheep` alive
>     - all of these:
>       - the nearest food lies at most 5 tiles from a drop site
>       - I have more than 0 of `villager-shepherd` alive
>   - the nearest boar-hunting lies at most 6 tiles from a drop site
> - fewer than 1 farms have no farmer
>
> then:
>
> - set the strategic number `sn-maximum-food-drop-distance` to 5
>
> Already defined in my file: `sheep`.

**Vitruvius:** ```per
(defrule
	(or
		(and
			(unit-type-count sheep > 0)
			(and
				(dropsite-min-distance food <= 5)
				(unit-type-count villager-shepherd > 0)
			)
		)
		(dropsite-min-distance boar-hunting <= 6)
	)
	(idle-farm-count < 1)
=>
	(set-strategic-number sn-maximum-food-drop-distance 5)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 667

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(building-type-count-total barracks < 12)
> 	(wood-amount >= 175)
> 	(unit-type-count-total villager > 13)
> 	(building-type-count-total mill > 0)
> 	(building-type-count-total lumber-camp > 0)
> =>
> 	(set-goal increase-town-size-goal barracks)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `increase-town-size-goal` is 0
- I have fewer than 12 of `barracks`, those under construction included
- I have at least 175 wood
- I have more than 13 of `villager`, those in training included
- I have more than 0 of `mill`, those under construction included
- I have more than 0 of `lumber-camp`, those under construction included

then:

- set the goal `increase-town-size-goal` to `barracks`
- start the timer `increase-town-size-timer` with 3 seconds

`increase-town-size-goal`, `increase-town-size-timer`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 668

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal MILITARY 1)
> 	(up-compare-goal gl-skirmisher-count-total > 8)
> 	(can-research ri-horse-collar)
> =>
> 	(research ri-horse-collar)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal MILITARY 1)
	(up-compare-goal gl-skirmisher-count-total > 8)
	(can-research ri-horse-collar)
=>
	(research ri-horse-collar)
	(chat-local-to-self "researching")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 669

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-castle`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 28
> - set the strategic number `sn-wood-gatherer-percentage` to 38
> - set the strategic number `sn-gold-gatherer-percentage` to 24
> - set the strategic number `sn-stone-gatherer-percentage` to 10
>
> Already defined in my file: `gl-current-age`, `gv-castle`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle)
=>
	(set-strategic-number sn-food-gatherer-percentage 28)
	(set-strategic-number sn-wood-gatherer-percentage 38)
	(set-strategic-number sn-gold-gatherer-percentage 24)
	(set-strategic-number sn-stone-gatherer-percentage 10)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 670

> **They ask:** Find the mistake in this rule, please. It should ask whether I have more than 0 of `stable`, those under construction included.
>
> ```per
> (defrule
> 	(goal strategy-goal flush)
> 	(goal increase-town-size-goal 0)
> 	(or
> 		(or
> 			(and
> 				(building-type-count-total stable 0)
> 				(building-type-count-total archery-range > 0)
> 			)
> 			(research-completed ri-man-at-arms)
> 		)
> 		(or
> 			(building-type-count-total archery-range > 1)
> 			(building-type-count-total market > 0)
> 		)
> 	)
> 	(building-type-count-total blacksmith < 1)
> 	(can-afford-building blacksmith)
> =>
> 	(enable-timer increase-town-size-timer 3)
> 	(set-goal increase-town-size-goal blacksmith)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total stable > 0)`.

```per
(defrule
	(goal strategy-goal flush)
	(goal increase-town-size-goal 0)
	(or
		(or
			(and
				(building-type-count-total stable > 0)
				(building-type-count-total archery-range > 0)
			)
			(research-completed ri-man-at-arms)
		)
		(or
			(building-type-count-total archery-range > 1)
			(building-type-count-total market > 0)
		)
	)
	(building-type-count-total blacksmith < 1)
	(can-afford-building blacksmith)
=>
	(enable-timer increase-town-size-timer 3)
	(set-goal increase-town-size-goal blacksmith)
)
```

I have read it, not run it.

---

### 671

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have more than 0 of `blacksmith`, those under construction included
> - I have exactly 1 of `mining-camp`, those under construction included
> - the nearest stone lies more than 3 tiles from a drop site
> - `mining-camp` can be built now
>
> then:
>
> - build `mining-camp`

**Vitruvius:** ```per
(defrule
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

### 672

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(or
> 		(up-compare-const boom-type != paladin)
> 		(up-compare-const mangonel-shot-time == 4)
> 	)
> 	(up-compare-goal gl-current-age <= gv-castle)
> 	(up-compare-goal gl-target-player-distance < 37)
> =>
> 	(set-goal gl-strategy scorpion-boom)
> 	(up-jump-rule 76)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - the constant `boom-type` is not `paladin`
  - the constant `mangonel-shot-time` is 4
- the goal `gl-current-age` is at most `gv-castle`
- the goal `gl-target-player-distance` is below 37

then:

- set the goal `gl-strategy` to `scorpion-boom`
- skip the next 76 rules of the file

`boom-type`, `mangonel-shot-time`, `gl-current-age`, `gv-castle`, `gl-target-player-distance`, `gl-strategy` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 673

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(goal gl-advanced-archery heavy-archers)
> 	(up-compare-const gv-maximum-age == imperial-age)
> 	(or
> 		(up-compare-goal gl-military-percentage > 135)
> 		(civilian-population > 75)
> 	)
> =>
> 	(set-goal gl-advanced-archery light-archers)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(goal gl-advanced-archery heavy-archers)
	(up-compare-const gv-maximum-age == imperial-age)
	(or
		(up-compare-goal gl-military-percentage > 135)
		(civilian-population > 75)
	)
=>
	(set-goal gl-advanced-archery light-archers)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 674

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have more than 0 of `wonder`, those under construction included
>
> then:
>
> - delete one `blacksmith`
> - delete one `market`
> - delete one `university`
> - delete one `monastery`
> - delete one `town-center`
> - set the goal `increase-town-size-goal` to 2
>
> Already defined in my file: `increase-town-size-goal`.

**Vitruvius:** ```per
(defrule
	(building-type-count-total wonder > 0)
=>
	(delete-building blacksmith)
	(delete-building market)
	(delete-building university)
	(delete-building monastery)
	(delete-building town-center)
	(set-goal increase-town-size-goal 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 675

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> 	(game-time > 13)
> 	(game-time < 60)
> 	(goal nr-map-goal 1)
> 	(set-goal control-goal 0)
> 	(set-goal strategy-goal boom)
> 	(set-goal unit-goal knight)
> 	(set-goal ranged-unit-type-goal scorpion)
> 	(disable-self)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(game-time > 13)
	(game-time < 60)
	(goal nr-map-goal 1)
=>
	(set-goal control-goal 0)
	(set-goal strategy-goal boom)
	(set-goal unit-goal knight)
	(set-goal ranged-unit-type-goal scorpion)
	(disable-self)
)
```

I have read it, not run it.

---

### 676

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - at least one of these:
>   - some ally has sent taunt 31
>   - some ally has sent taunt 222
> - I have fewer than 6 military units
> - I have fewer than 4 of `monastery-class` alive
> - I have fewer than 3 of `war-wagon-line` alive
> - I have exactly 0 of `scorpion-line` alive
> - I have exactly 0 of `mangonel-line` alive
>
> then:
>
> - skip the next rule of the file

**Vitruvius:** ```per
(defrule
	(or
		(taunt-detected any-ally 31)
		(taunt-detected any-ally 222)
	)
	(military-population < 6)
	(unit-type-count monastery-class < 4)
	(unit-type-count war-wagon-line < 3)
	(unit-type-count scorpion-line == 0)
	(unit-type-count mangonel-line == 0)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 677

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(current-age >= castle-age)
> 	(unit-type-count-total knight-line < max-num-knights-in-castle-age)
> 	(goal g-multiple-town-centers gv-done)
> 	(can-train knight-line)
> =>
> 	(train knight-line)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Castle Age or later
- I have fewer than `max-num-knights-in-castle-age` of `knight-line`, those in training included
- the goal `g-multiple-town-centers` is `gv-done`
- `knight-line` can be trained now

then:

- train `knight-line`

`max-num-knights-in-castle-age`, `g-multiple-town-centers`, `gv-done`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 678

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(goal gl-farming 1)
> 	(building-type-count town-center > 0)
> 	(nand
> 		(building-type-count-total farm > 19)
> 		(and
> 			(building-type-count-total town-center < 2)
> 			(building-type-count-total mill < 2)
> 		)
> 	)
> 	(can-build farm)
> =>
> 	(build farm)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(goal gl-farming 1)
	(building-type-count town-center > 0)
	(nand
		(building-type-count-total farm > 19)
		(and
			(building-type-count-total town-center < 2)
			(building-type-count-total mill < 2)
		)
	)
	(can-build farm)
=>
	(build farm)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 679

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I am in the Imperial Age
> - I have fewer than 4 of `trebuchet`, those in training included
> - `trebuchet` can be trained now
>
> then:
>
> - train `trebuchet`

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
	(unit-type-count-total trebuchet < 4)
	(can-train trebuchet)
=>
	(train trebuchet)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 680

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(current-age <= castle-age)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(up-compare-goal gl-current-age <= gv-castle)
> 	(players-military-population focus-player > 4)
> 	(players-current-age focus-player == feudal-age)
> 	(set-goal gl-eagles flush-counter-eagles)
> 	(chat-to-player my-player-number "Enemy flushing!")
> 	(disable-self)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(current-age <= castle-age)
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(up-compare-goal gl-current-age <= gv-castle)
	(players-military-population focus-player > 4)
	(players-current-age focus-player == feudal-age)
=>
	(set-goal gl-eagles flush-counter-eagles)
	(chat-to-player my-player-number "Enemy flushing!")
	(disable-self)
)
```

I have read it, not run it.

---

### 681

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I am in the Feudal Age
> - I have more than 9 of `fishing-ship`, those in training included
> - the focus player is human
> - my stance toward the focus player is ally
>
> then:
>
> - say "Ask for food with taunt 113 for up." to the allies
> - say "I'll send 100f/time." to the allies
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(current-age == feudal-age)
	(unit-type-count-total fishing-ship > 9)
	(player-human focus-player)
	(stance-toward focus-player ally)
=>
	(chat-to-allies "Ask for food with taunt 113 for up.")
	(chat-to-allies "I'll send 100f/time.")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 682

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(building-type-count market == 0)
> =>
> 	(up-jump-rule 5)
> )
> ```

**Vitruvius:** When all of this is true:

- I have exactly 0 finished `market`

then:

- skip the next 5 rules of the file

---

### 683

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(game-time < 600)
> 	(up-compare-goal gl-my-villager-count-total > 60)
> 	(up-compare-goal gl-military-percentage < 80)
> =>
> 	(set-goal gl-required-food 300)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time < 600)
	(up-compare-goal gl-my-villager-count-total > 60)
	(up-compare-goal gl-military-percentage < 80)
=>
	(set-goal gl-required-food 300)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 684

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-castle`
> - none of these:
>   - the goal `gl-strategy-control` is `HUSKS`
>   - the goal `gl-strategy-control` is `HUSKS-PIKS`
> - I have more than 5 of `barracks`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 51
> - set the strategic number `sn-wood-gatherer-percentage` to 27
> - set the strategic number `sn-gold-gatherer-percentage` to 18
> - set the strategic number `sn-stone-gatherer-percentage` to 4
>
> Already defined in my file: `gl-current-age`, `gv-castle`, `gl-strategy-control`, `HUSKS`, `HUSKS-PIKS`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle)
	(nor
		(goal gl-strategy-control HUSKS)
		(goal gl-strategy-control HUSKS-PIKS)
	)
	(building-type-count-total barracks > 5)
=>
	(set-strategic-number sn-food-gatherer-percentage 51)
	(set-strategic-number sn-wood-gatherer-percentage 27)
	(set-strategic-number sn-gold-gatherer-percentage 18)
	(set-strategic-number sn-stone-gatherer-percentage 4)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 685

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal gl-strategy mongol-boom)
> 	(current-age == castle-age)
> 	(town-under-attack)
> 	(unit-type-count-total my-unique-unit-line < 7)
> =>
> 	(train my-unique-unit-line)
> )
> ```

**Vitruvius:** It gives the order without asking whether it can be obeyed. `(can-train my-unique-unit-line)` belongs among the conditions: it asks for the price, the age and the building at once.

```per
(defrule
	(goal gl-strategy mongol-boom)
	(current-age == castle-age)
	(town-under-attack)
	(unit-type-count-total my-unique-unit-line < 7)
	(can-train my-unique-unit-line)
=>
	(train my-unique-unit-line)
)
```

I have read it, not run it.

---

### 686

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the constant `gv-aofe-game` is 1
> - the strategic number `sn-stone-gatherer-percentage` is 5
>
> then:
>
> - add 2 to the strategic number `sn-food-gatherer-percentage`
> - add 3 to the strategic number `sn-wood-gatherer-percentage`
> - set the strategic number `sn-stone-gatherer-percentage` to 0
>
> Already defined in my file: `gv-aofe-game`.

**Vitruvius:** ```per
(defrule
	(up-compare-const gv-aofe-game == 1)
	(strategic-number sn-stone-gatherer-percentage == 5)
=>
	(up-modify-sn sn-food-gatherer-percentage c:+ 2)
	(up-modify-sn sn-wood-gatherer-percentage c:+ 3)
	(set-strategic-number sn-stone-gatherer-percentage 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 687

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(current-age == feudal-age)
> 	(building-type-count-total blacksmith > 0)
> 	(or
> 		(building-type-count-total archery-range > 0)
> 		(building-type-count-total market > 0)
> 	)
> 	(wood-amount > 200)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 60)
> 	(set-strategic-number sn-wood-gatherer-percentage 20)
> 	(set-strategic-number sn-gold-gatherer-percentage 15)
> 	(set-strategic-number sn-stone-gatherer-percentage 5)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Feudal Age
- I have more than 0 of `blacksmith`, those under construction included
- at least one of these:
  - I have more than 0 of `archery-range`, those under construction included
  - I have more than 0 of `market`, those under construction included
- I have more than 200 wood

then:

- set the strategic number `sn-food-gatherer-percentage` to 60
- set the strategic number `sn-wood-gatherer-percentage` to 20
- set the strategic number `sn-gold-gatherer-percentage` to 15
- set the strategic number `sn-stone-gatherer-percentage` to 5

---

### 688

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(unit-type-count sheep == 0)
> 	(strategic-number sn-maximum-food-drop-distance == 5)
> =>
> 	(set-strategic-number sn-maximum-food-drop-distance 10)
> )
> ```

**Vitruvius:** ```per
(defrule
	(unit-type-count sheep == 0)
	(strategic-number sn-maximum-food-drop-distance == 5)
=>
	(set-strategic-number sn-maximum-food-drop-distance 10)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 689

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game has lasted less than 40 seconds
> - the game has lasted more than 30 seconds
> - the strategic number `sn-minimum-water-body-size-for-dock` is `land-map-style`
> - I play `korean`
> - some enemy plays `aztec`
>
> then:
>
> - say "What are these civs trying to be? 11" to everyone
> - switch this rule off, so that it works only once
>
> Already defined in my file: `land-map-style`.

**Vitruvius:** ```per
(defrule
	(game-time < 40)
	(game-time > 30)
	(strategic-number sn-minimum-water-body-size-for-dock == land-map-style)
	(civ-selected korean)
	(players-civ any-enemy aztec)
=>
	(chat-to-all "What are these civs trying to be? 11")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 690

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(building-type-count-total archery-range < 8)
> 	(wood-amount >= 175)
> 	(building-type-count-total blacksmith > 0)
> =>
> 	(set-goal increase-town-size-goal archery-range)
> 	(enable-timer increase-town-size-timer 3)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal increase-town-size-goal 0)
	(building-type-count-total archery-range < 8)
	(wood-amount >= 175)
	(building-type-count-total blacksmith > 0)
=>
	(set-goal increase-town-size-goal archery-range)
	(enable-timer increase-town-size-timer 3)
)
```

I have read it, not run it.

---

### 691

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - some ally has sent taunt 32
> - at least one of these:
>   - the goal `strategy-goal` is `sling`
>   - the goal `control-goal` is `shot`
>
> then:
>
> - mark taunt 32 from the ally just found as heard
> - say "The strategy can't be changed" to the allies
>
> Already defined in my file: `strategy-goal`, `sling`, `control-goal`, `shot`.

**Vitruvius:** ```per
(defrule
	(taunt-detected any-ally 32)
	(or
		(goal strategy-goal sling)
		(goal control-goal shot)
	)
=>
	(acknowledge-taunt this-any-ally 32)
	(chat-to-allies "The strategy can't be changed")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 692

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(building-type-count town-center > 1)
> 	(goal gl-castle-age-style one-workshop-mangonels)
> =>
> 	(set-goal gl-castle-age-style mangonel-push)
> )
> ```

**Vitruvius:** When all of this is true:

- I have more than 1 finished `town-center`
- the goal `gl-castle-age-style` is `one-workshop-mangonels`

then:

- set the goal `gl-castle-age-style` to `mangonel-push`

`gl-castle-age-style`, `one-workshop-mangonels`, `mangonel-push`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 693

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(not (research-available ri-gold-mining))
> 	(can-research ri-horse-collar)
> =>
> 	(research ri-horse-collar)
> 	(chat-to-allies "Researching horse collar.")
> )
> ```

**Vitruvius:** ```per
(defrule
	(not (research-available ri-gold-mining))
	(can-research ri-horse-collar)
=>
	(research ri-horse-collar)
	(chat-to-allies "Researching horse collar.")
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 694

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the timer `reset-town-size-timer` has run out
>
> then:
>
> - stop the timer `reset-town-size-timer`
> - set the strategic number `sn-number-attack-groups` to 0
> - set the strategic number `sn-disable-attack-groups` to 0
> - set the strategic number `sn-maximum-town-size` to 10
> - set the strategic number `sn-safe-town-size` to `safe-town`
>
> Already defined in my file: `reset-town-size-timer`, `safe-town`.

**Vitruvius:** ```per
(defrule
	(timer-triggered reset-town-size-timer)
=>
	(disable-timer reset-town-size-timer)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-disable-attack-groups 0)
	(set-strategic-number sn-maximum-town-size 10)
	(set-strategic-number sn-safe-town-size safe-town)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 695

> **They ask:** Find the mistake in this rule, please. It should ask whether I am in the Feudal Age.
>
> ```per
> (defrule
> 	(goal attack-goal 1)
> 	(goal strategy-goal flush)
> 	(current-age feudal-age)
> 	(players-unit-type-count focus-player knight-line > 8)
> =>
> 	(set-goal attack-goal 0)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age == feudal-age)`.

```per
(defrule
	(goal attack-goal 1)
	(goal strategy-goal flush)
	(current-age == feudal-age)
	(players-unit-type-count focus-player knight-line > 8)
=>
	(set-goal attack-goal 0)
)
```

I have read it, not run it.

---

### 696

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-strategy` is `grush`
> - I have at least 3 of `fishing-ship`, those in training included
> - I have at least 800 food
> - the goal `gl-current-age` is `gv-feudal`
>
> then:
>
> - take 5 from the strategic number `sn-wood-gatherer-percentage`
> - add the strategic number `sn-food-gatherer-percentage` to the strategic number `sn-wood-gatherer-percentage`
> - add 5 to the strategic number `sn-gold-gatherer-percentage`
> - set the strategic number `sn-food-gatherer-percentage` to 0
>
> Already defined in my file: `gl-strategy`, `grush`, `gl-current-age`, `gv-feudal`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy grush)
	(unit-type-count-total fishing-ship >= 3)
	(food-amount >= 800)
	(goal gl-current-age gv-feudal)
=>
	(up-modify-sn sn-wood-gatherer-percentage c:- 5)
	(up-modify-sn sn-wood-gatherer-percentage s:+ sn-food-gatherer-percentage)
	(up-modify-sn sn-gold-gatherer-percentage c:+ 5)
	(set-strategic-number sn-food-gatherer-percentage 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 697

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(current-age == dark-age)
> 	(unit-type-count-total villager >= 10)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 50)
> 	(set-strategic-number sn-wood-gatherer-percentage 50)
> 	(set-strategic-number sn-gold-gatherer-percentage 0)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> 	(chat-local-to-self "Resources distribution: 70 30 0 0")
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Dark Age
- I have at least 10 of `villager`, those in training included

then:

- set the strategic number `sn-food-gatherer-percentage` to 50
- set the strategic number `sn-wood-gatherer-percentage` to 50
- set the strategic number `sn-gold-gatherer-percentage` to 0
- set the strategic number `sn-stone-gatherer-percentage` to 0
- write "Resources distribution: 70 30 0 0" on my own screen only
- switch this rule off, so that it works only once

---

### 698

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(current-age == imperial-age)
> 	(building-type-count-total watch-tower-line > 2)
> 	(can-research ri-guard-tower)
> =>
> 	(research ri-guard-tower)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
	(building-type-count-total watch-tower-line > 2)
	(can-research ri-guard-tower)
=>
	(research ri-guard-tower)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 699

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have at least 1 finished `town-center`
> - the game has lasted at least 15 seconds
> - at least one of these:
>   - this is not so:
>     - I have found wood
>   - I have more than 15 of `stone-wall`, those under construction included
> - the strategic number `sn-mill-max-distance` is below 30
>
> then:
>
> - set the strategic number `sn-camp-max-distance` to 18
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(building-type-count town-center >= 1)
	(game-time >= 15)
	(or
		(not (resource-found wood))
		(building-type-count-total stone-wall > 15)
	)
	(strategic-number sn-mill-max-distance < 30)
=>
	(set-strategic-number sn-camp-max-distance 18)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 700

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(stone-amount >= 900)
> 	(or
> 		(stone-amount >= 1100)
> 		(civ-selected incan)
> 	)
> 	(can-sell-commodity stone)
> =>
> 	(sell-commodity stone)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(stone-amount >= 900)
	(or
		(stone-amount >= 1100)
		(civ-selected incan)
	)
	(can-sell-commodity stone)
=>
	(sell-commodity stone)
)
```

I have read it, not run it.

---

### 701

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - at least one of these:
>   - the goal `gl-heavy-water-map` is `YES`
>   - the strategic number `sn-minimum-water-body-size-for-dock` is `islands-map-water-style`
> - the game has lasted more than 300 seconds (5 minutes)
>
> then:
>
> - set the strategic number `sn-percent-building-cancellation` to 20
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-heavy-water-map`, `YES`, `islands-map-water-style`.

**Vitruvius:** ```per
(defrule
	(or
		(goal gl-heavy-water-map YES)
		(strategic-number sn-minimum-water-body-size-for-dock == islands-map-water-style)
	)
	(game-time > 300)
=>
	(set-strategic-number sn-percent-building-cancellation 20)
	(disable-self)
)
```

It works once and then switches itself off.

---

[Next page](rules_v1_11.md)
