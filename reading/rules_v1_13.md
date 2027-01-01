# For the next class: real rules of real AIs, to read, write, change and mend, page 13 of 25

### 849

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `save-wood-goal` is 0
> - I am in the Castle Age or later
> - I can pay for `town-center`
> - I have fewer than 5 of `town-center`, those under construction included
> - the goal `increase-town-size-goal` is 0
>
> then:
>
> - start the timer `increase-town-size-timer` with 6 seconds
> - set the goal `increase-town-size-goal` to `town-center`
> - set the strategic number `sn-camp-max-distance` to `camp-distance-tc`
>
> Already defined in my file: `save-wood-goal`, `increase-town-size-goal`, `increase-town-size-timer`, `camp-distance-tc`.

**Vitruvius:** ```per
(defrule
	(goal save-wood-goal 0)
	(current-age >= castle-age)
	(can-afford-building town-center)
	(building-type-count-total town-center < 5)
	(goal increase-town-size-goal 0)
=>
	(enable-timer increase-town-size-timer 6)
	(set-goal increase-town-size-goal town-center)
	(set-strategic-number sn-camp-max-distance camp-distance-tc)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 850

> **They ask:** My AI script will not load since I added this rule. It should ask whether I have fewer than `tc-level-three` of `town-center`, those under construction included.
>
> ```per
> (defrule
> 	(goal strategy-goal boom)
> 	(or
> 		(goal unit-goal archer)
> 		(goal unit-goal scorpion)
> 	)
> 	(building-type-count-total town-center tc-level-three)
> 	(stone-amount < 100)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 23)
> 	(set-strategic-number sn-wood-gatherer-percentage 46)
> 	(set-strategic-number sn-gold-gatherer-percentage 28)
> 	(set-strategic-number sn-stone-gatherer-percentage 3)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total town-center < tc-level-three)`.

```per
(defrule
	(goal strategy-goal boom)
	(or
		(goal unit-goal archer)
		(goal unit-goal scorpion)
	)
	(building-type-count-total town-center < tc-level-three)
	(stone-amount < 100)
=>
	(set-strategic-number sn-food-gatherer-percentage 23)
	(set-strategic-number sn-wood-gatherer-percentage 46)
	(set-strategic-number sn-gold-gatherer-percentage 28)
	(set-strategic-number sn-stone-gatherer-percentage 3)
)
```

I have read it, not run it.

---

### 851

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - none of these:
>   - the goal `gl-enemy-strategy` is `KNIGHT-RUSH`
>   - player 3 is a valid player
>
> then:
>
> - skip the next 3 rules of the file
>
> Already defined in my file: `gl-enemy-strategy`, `KNIGHT-RUSH`.

**Vitruvius:** ```per
(defrule
	(nor
		(goal gl-enemy-strategy KNIGHT-RUSH)
		(player-valid 3)
	)
=>
	(up-jump-rule 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 852

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal increase-town-size-goal market)
> 	(building-type-count-total market < 1)
> 	(can-build-with-escrow market)
> =>
> 	(release-escrow wood)
> 	(build market)
> 	(set-goal increase-town-size-goal 2)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `increase-town-size-goal` is `market`
- I have fewer than 1 of `market`, those under construction included
- `market` can be built now if the saved resources count

then:

- free the saved wood
- build `market`
- set the goal `increase-town-size-goal` to 2

`increase-town-size-goal`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 853

> **They ask:** Change one thing: it should ask whether I have more than 3200 gold.
>
> ```per
> (defrule
> 	(current-age >= imperial-age)
> 	(game-time > 1800)
> 	(current-age-time > 180)
> 	(population > max-civ-pop)
> 	(gold-amount > 1600)
> 	(stone-amount < 650)
> 	(goal under-attack-goal 0)
> 	(building-type-count-total castle < 4)
> 	(or
> 		(research-completed my-unique-unit-upgrade)
> 		(building-type-count-total castle == 0)
> 	)
> 	(can-buy-commodity stone)
> =>
> 	(buy-commodity stone)
> 	(chat-local-to-self "6 buy stone for a castle")
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(game-time > 1800)
	(current-age-time > 180)
	(population > max-civ-pop)
	(gold-amount > 3200)
	(stone-amount < 650)
	(goal under-attack-goal 0)
	(building-type-count-total castle < 4)
	(or
		(research-completed my-unique-unit-upgrade)
		(building-type-count-total castle == 0)
	)
	(can-buy-commodity stone)
=>
	(buy-commodity stone)
	(chat-local-to-self "6 buy stone for a castle")
)
```

The condition was "I have more than 1600 gold". Only its number has changed, from 1600 to 3200.

---

### 854

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I am in the Dark Age
> - I have fewer than 10 of `villager`, those in training included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 100
> - set the strategic number `sn-wood-gatherer-percentage` to 0
> - set the strategic number `sn-gold-gatherer-percentage` to 0
> - set the strategic number `sn-stone-gatherer-percentage` to 0
> - write "Resources distribution: 100 0 0 0" on my own screen only
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(current-age == dark-age)
	(unit-type-count-total villager < 10)
=>
	(set-strategic-number sn-food-gatherer-percentage 100)
	(set-strategic-number sn-wood-gatherer-percentage 0)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(chat-local-to-self "Resources distribution: 100 0 0 0")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 855

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(building-type-count-total barracks > 2)
> 	(civ-selected aztec)
> =>
> 	(up-modify-sn sn-food-gatherer-percent c:- 3)
> 	(up-modify-sn sn-wood-gatherer-percentage c:+ 1)
> 	(up-modify-sn sn-gold-gatherer-percentage c:+ 2)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(building-type-count-total barracks > 2)
	(civ-selected aztec)
=>
	(up-modify-sn sn-food-gatherer-percentage c:- 3)
	(up-modify-sn sn-wood-gatherer-percentage c:+ 1)
	(up-modify-sn sn-gold-gatherer-percentage c:+ 2)
)
```

I have read it, not run it.

---

### 856

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-strategy` is `default`
> - the goal `gl-current-age` is at least `gv-feudal-up`
>
> then:
>
> - set the goal `gl-advanced-archery` to `scorpions`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-unit-selection-block`, `gl-strategy`, `default`, `gl-current-age`, `gv-feudal-up`, `gl-advanced-archery`, `scorpions`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(set-goal gl-advanced-archery scorpions)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 857

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(wood-amount > 500)
> 	(stone-amount < 100)
> 	(unit-type-count villager-stone == 0)
> 	(current-age-time > 120)
> 	(goal save-wood-goal 0)
> 	(building-type-count-total market == 0)
> 	(wood-amount >= 175)
> =>
> 	(set-goal increase-town-size-goal market)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `increase-town-size-goal` is 0
- I have more than 500 wood
- I have less than 100 stone
- I have exactly 0 of `villager-stone` alive
- I have been in this age for more than 120 seconds (2 minutes)
- the goal `save-wood-goal` is 0
- I have exactly 0 of `market`, those under construction included
- I have at least 175 wood

then:

- set the goal `increase-town-size-goal` to `market`
- start the timer `increase-town-size-timer` with 3 seconds

`increase-town-size-goal`, `save-wood-goal`, `increase-town-size-timer`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 858

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(current-age == dark-age)
> 	(goal strategy-goal flush)
> =>
> 	(set-goal unit-goal default-flush-unit)
> 	(set-goal ranged-unit-type-goal archer)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age == dark-age)
	(goal strategy-goal flush)
=>
	(set-goal unit-goal default-flush-unit)
	(set-goal ranged-unit-type-goal archer)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 859

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-my-villager-count-total` is 0
> - I have more than 0 finished `town-center`
>
> then:
>
> - skip the next 17 rules of the file
>
> Already defined in my file: `gl-my-villager-count-total`.

**Vitruvius:** ```per
(defrule
	(goal gl-my-villager-count-total 0)
	(building-type-count town-center > 0)
=>
	(up-jump-rule 17)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 860

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(stone-amount < castle-stone)
> 	(set-goal gl-controlled-forward-castle NO)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(stone-amount < castle-stone)
=>
	(set-goal gl-controlled-forward-castle NO)
)
```

I have read it, not run it.

---

### 861

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - all of these:
>     - I have exactly 0 finished `town-center`
>     - I have more than 0 of `town-center`, those under construction included
>   - I have at least 9 of `villager` alive
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 74
> - set the strategic number `sn-wood-gatherer-percentage` to 26
> - set the strategic number `sn-gold-gatherer-percentage` to 0
> - set the strategic number `sn-stone-gatherer-percentage` to 0
> - set the strategic number `sn-maximum-wood-drop-distance` to `wood-distance2`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `wood-distance2`.

**Vitruvius:** ```per
(defrule
	(or
		(and
			(building-type-count town-center == 0)
			(building-type-count-total town-center > 0)
		)
		(unit-type-count villager >= 9)
	)
=>
	(set-strategic-number sn-food-gatherer-percentage 74)
	(set-strategic-number sn-wood-gatherer-percentage 26)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(set-strategic-number sn-maximum-wood-drop-distance wood-distance2)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 862

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(up-compare-const gv-meso-civ-enemy == 1)
> 	(goal gl-current-age gv-castle)
> 	(up-compare-goal gl-enemy-eew-count > 4)
> 	(goal CASTLE 2)
> =>
> 	(set-goal CASTLE 4)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-unit-selection-block` is not 1
- the goal `gl-strategy` is `default`
- the goal `gl-current-age` is at least `gv-castle`
- the constant `gv-meso-civ-enemy` is 1
- the goal `gl-current-age` is `gv-castle`
- the goal `gl-enemy-eew-count` is above 4
- the goal `CASTLE` is 2

then:

- set the goal `CASTLE` to 4

`gl-unit-selection-block`, `gl-strategy`, `default`, `gl-current-age`, `gv-castle`, `gv-meso-civ-enemy` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 863

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(research-completed ri-hand-cart)
> =>
> 	(set-goal gl-villager-max-carry cart-carry)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(research-completed ri-hand-cart)
=>
	(set-goal gl-villager-max-carry cart-carry)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 864

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the game has lasted more than 1200 seconds (20 minutes)
> - I have more than 0 finished `town-center`
> - at least one of these:
>   - I have fewer than 15 of `villager` alive
>   - all of these:
>     - some ally has a population of more than `sixty-percent-pop`
>     - at least one of these:
>       - I have fewer than `twenty-five-percent-pop` of `villager` alive
>       - some ally has a population of more than `eighty-five-percent-pop`
> - I have fewer than `fourty-percent-pop` of `villager` alive
> - I have less than 250 food
> - the goal `under-attack-goal` is 0
>
> then:
>
> - set the goal `tribute-goal` to 3
>
> Already defined in my file: `sixty-percent-pop`, `twenty-five-percent-pop`, `eighty-five-percent-pop`, `fourty-percent-pop`, `under-attack-goal`, `tribute-goal`.

**Vitruvius:** ```per
(defrule
	(game-time > 1200)
	(building-type-count town-center > 0)
	(or
		(unit-type-count villager < 15)
		(and
			(players-population any-ally > sixty-percent-pop)
			(or
				(unit-type-count villager < twenty-five-percent-pop)
				(players-population any-ally > eighty-five-percent-pop)
			)
		)
	)
	(unit-type-count villager < fourty-percent-pop)
	(food-amount < 250)
	(goal under-attack-goal 0)
=>
	(set-goal tribute-goal 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 865

> **They ask:** My AI script will not load since I added this rule. It should ask whether I am in the Dark Age.
>
> ```per
> (defrule
> 	(goal g-enable-auto-resource-distribution gv-yes)
> 	(current-age dark-age)
> 	(unit-type-count villager >= 10)
> 	(or
> 		(or
> 			(strategic-number sn-food-gatherer-percentage != 50)
> 			(strategic-number sn-wood-gatherer-percentage != 50)
> 		)
> 		(or
> 			(strategic-number sn-gold-gatherer-percentage != 0)
> 			(strategic-number sn-stone-gatherer-percentage != 0)
> 		)
> 	)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 50)
> 	(set-strategic-number sn-wood-gatherer-percentage 50)
> 	(set-strategic-number sn-gold-gatherer-percentage 0)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> 	(chat-local-to-self "Set gatherer distribution: 50 50 0 0")
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age == dark-age)`.

```per
(defrule
	(goal g-enable-auto-resource-distribution gv-yes)
	(current-age == dark-age)
	(unit-type-count villager >= 10)
	(or
		(or
			(strategic-number sn-food-gatherer-percentage != 50)
			(strategic-number sn-wood-gatherer-percentage != 50)
		)
		(or
			(strategic-number sn-gold-gatherer-percentage != 0)
			(strategic-number sn-stone-gatherer-percentage != 0)
		)
	)
=>
	(set-strategic-number sn-food-gatherer-percentage 50)
	(set-strategic-number sn-wood-gatherer-percentage 50)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(chat-local-to-self "Set gatherer distribution: 50 50 0 0")
)
```

I have read it, not run it.

---

### 866

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - at least one of these:
>   - the goal `gl-advanced-infantry` is `heavy-swordsmen`
>   - the goal `CASTLE` is 4
>
> then:
>
> - add 150 to the goal `gl-food-gp-points`
> - add 70 to the goal `gl-wood-gp-points`
> - add 50 to the goal `gl-gold-gp-points`
>
> Already defined in my file: `gl-advanced-infantry`, `heavy-swordsmen`, `CASTLE`, `gl-food-gp-points`, `gl-wood-gp-points`, `gl-gold-gp-points`.

**Vitruvius:** ```per
(defrule
	(or
		(goal gl-advanced-infantry heavy-swordsmen)
		(goal CASTLE 4)
	)
=>
	(up-modify-goal gl-food-gp-points c:+ 150)
	(up-modify-goal gl-wood-gp-points c:+ 70)
	(up-modify-goal gl-gold-gp-points c:+ 50)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 867

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal split-rule-goal 18)
> 	(goal temp-goal 1)
> 	(up-compare-goal temp-goal g:== closest-enemy-goal)
> =>
> 	(up-modify-sn sn-focus-player-number g:= closest-enemy-goal)
> 	(up-modify-sn sn-target-player-number g:= closest-enemy-goal)
> 	(set-goal attack-goal 4)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `split-rule-goal` is 18
- the goal `temp-goal` is 1
- the goal `temp-goal` is what stands in the goal `closest-enemy-goal`

then:

- set the strategic number `sn-focus-player-number` to what stands in the goal `closest-enemy-goal`
- set the strategic number `sn-target-player-number` to what stands in the goal `closest-enemy-goal`
- set the goal `attack-goal` to 4

`split-rule-goal`, `temp-goal`, `closest-enemy-goal`, `attack-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 868

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(game-time > 300)
> 	(current-age == castle-age)
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(goal SLING 3)
> 	(goal gl-strategy turkish-fast-imp)
> 	(up-compare-goal gl-rush-suitability-on-map >= AVERAGE)
> 	(building-type-count-total monastery < 2)
> 	(can-build monastery)
> =>
> 	(build monastery)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time > 300)
	(current-age == castle-age)
	(up-compare-goal gl-current-age >= gv-castle)
	(goal SLING 3)
	(goal gl-strategy turkish-fast-imp)
	(up-compare-goal gl-rush-suitability-on-map >= AVERAGE)
	(building-type-count-total monastery < 2)
	(can-build monastery)
=>
	(build monastery)
	(chat-local-to-self "building")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 869

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - this is not so:
>   - the goal `gl-strategy` is `eew-strategy`
>
> then:
>
> - set the goal `gl-eew-strategy-type` to -1
>
> Already defined in my file: `gl-strategy`, `eew-strategy`, `gl-eew-strategy-type`.

**Vitruvius:** ```per
(defrule
	(not (goal gl-strategy eew-strategy))
=>
	(set-goal gl-eew-strategy-type -1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 870

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(taunt-detected any-human-enemy 250)
> =>
> 	(chat-to-player this-any-human-enemy "The Horde Artificial Intelligence Script 3.9")
> 	(acknowledge-taunt this-any-human-enemy 250)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(taunt-detected any-human-enemy 250)
=>
	(chat-to-player this-any-human-enemy "The Horde Artificial Intelligence Script 3.9")
	(acknowledge-taunt this-any-human-enemy 250)
)
```

I have read it, not run it.

---

### 871

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I am in the Imperial Age
>
> then:
>
> - set the strategic number `sn-camp-max-distance` to 360
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
=>
	(set-strategic-number sn-camp-max-distance 360)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 872

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(building-type-count-total town-center > 2)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 52)
> 	(set-strategic-number sn-wood-gatherer-percentage 40)
> 	(set-strategic-number sn-gold-gatherer-percentage 8)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is at least `gv-castle`
- I have more than 2 of `town-center`, those under construction included

then:

- set the strategic number `sn-food-gatherer-percentage` to 52
- set the strategic number `sn-wood-gatherer-percentage` to 40
- set the strategic number `sn-gold-gatherer-percentage` to 8

`gl-current-age`, `gv-castle`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 873

> **They ask:** Change one thing: it should ask whether I have more than 1550 wood.
>
> ```per
> (defrule
> 	(or
> 		(current-age == imperial-age)
> 		(goal g-age-status gv-advancing-to-imperial)
> 	)
> 	(wood-amount > 1500)
> 	(food-amount > 2000)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 45)
> 	(set-strategic-number sn-wood-gatherer-percentage 20)
> 	(set-strategic-number sn-gold-gatherer-percentage 30)
> 	(set-strategic-number sn-stone-gatherer-percentage 5)
> )
> ```

**Vitruvius:** ```per
(defrule
	(or
		(current-age == imperial-age)
		(goal g-age-status gv-advancing-to-imperial)
	)
	(wood-amount > 1550)
	(food-amount > 2000)
=>
	(set-strategic-number sn-food-gatherer-percentage 45)
	(set-strategic-number sn-wood-gatherer-percentage 20)
	(set-strategic-number sn-gold-gatherer-percentage 30)
	(set-strategic-number sn-stone-gatherer-percentage 5)
)
```

The condition was "I have more than 1500 wood". Only its number has changed, from 1500 to 1550.

---

### 874

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I have more than 3 of `town-center`, those under construction included
> - the strategic number `sn-gold-gatherer-percentage` is above 0
> - the goal `gl-current-age` is at least `gv-feudal-up`
> - `ri-gold-mining` can be researched now
>
> then:
>
> - research `ri-gold-mining`
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`.

**Vitruvius:** ```per
(defrule
	(building-type-count-total town-center > 3)
	(strategic-number sn-gold-gatherer-percentage > 0)
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(can-research ri-gold-mining)
=>
	(research ri-gold-mining)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 875

> **They ask:** Find the mistake in this rule, please. It should ask whether I have at least `relative-6-units` of `turtle-ship-line`, those in training included.
>
> ```per
> (defrule
> 	(or
> 		(up-compare-goal MILITARY >= 1)
> 		(unit-type-count-total turtle-ship-line relative-6-units)
> 	)
> 	(unit-type-count-total turtle-ship-line > relative-3-units)
> 	(can-research ri-elite-turtle-ship)
> =>
> 	(research ri-elite-turtle-ship)
> )
> ```

**Vitruvius:** `unit-type-count-total` lacks its comparison. It has to say how it compares: `(unit-type-count-total turtle-ship-line >= relative-6-units)`.

```per
(defrule
	(or
		(up-compare-goal MILITARY >= 1)
		(unit-type-count-total turtle-ship-line >= relative-6-units)
	)
	(unit-type-count-total turtle-ship-line > relative-3-units)
	(can-research ri-elite-turtle-ship)
=>
	(research ri-elite-turtle-ship)
)
```

I have read it, not run it.

---

### 876

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is at most `mixed-map-style`
> - the constant `gv-wonder-race` is 0
>
> then:
>
> - skip the next 2 rules of the file
>
> Already defined in my file: `mixed-map-style`, `gv-wonder-race`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock <= mixed-map-style)
	(up-compare-const gv-wonder-race == 0)
=>
	(up-jump-rule 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 877

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(building-type-count town-center > 0)
> 	(game-time > 360)
> 	(civilian-population >= imperial-villager-cap)
> 	(or
> 		(building-type-count-total mill < 2)
> 		(building-type-count-total farm > 8)
> 	)
> 	(building-type-count-total mill < 3)
> 	(can-build mill)
> =>
> 	(build mill)
> )
> ```

**Vitruvius:** When all of this is true:

- I have more than 0 finished `town-center`
- the game has lasted more than 360 seconds (6 minutes)
- I have at least `imperial-villager-cap` civilians
- at least one of these:
  - I have fewer than 2 of `mill`, those under construction included
  - I have more than 8 of `farm`, those under construction included
- I have fewer than 3 of `mill`, those under construction included
- `mill` can be built now

then:

- build `mill`

`imperial-villager-cap`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 878

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal g-train-villager gv-yes)
> 	(can-train villager)
> =>
> 	(train villager)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal g-train-villager gv-yes)
	(can-train villager)
=>
	(train villager)
	(chat-local-to-self "training")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 879

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the game has lasted less than 2100 seconds (35 minutes)
> - the goal `gl-strategy` is `nothing-FC-boom`
> - the market pays more than 44 gold for wood
> - the market pays less than 62 gold for wood
> - I have more than 0 finished `market`
> - the goal `gl-nothing-selling-started` is not `YES`
>
> then:
>
> - set the goal `gl-strategy` to `nothing-FC-rush`
>
> Already defined in my file: `gl-strategy`, `nothing-FC-boom`, `gl-nothing-selling-started`, `YES`, `nothing-FC-rush`.

**Vitruvius:** ```per
(defrule
	(game-time < 2100)
	(goal gl-strategy nothing-FC-boom)
	(commodity-selling-price wood > 44)
	(commodity-selling-price wood < 62)
	(building-type-count market > 0)
	(up-compare-goal gl-nothing-selling-started != YES)
=>
	(set-goal gl-strategy nothing-FC-rush)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 880

> **They ask:** Find the mistake in this rule, please. It should ask whether I have fewer than what stands in the goal `gl-max-farm-count` of `farm`, those under construction included.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-dark-up)
> 	(building-type-count-total farm g:gl-max-farm-count)
> =>
> 	(set-goal gl-farming 1)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total farm g:< gl-max-farm-count)`.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-dark-up)
	(building-type-count-total farm g:< gl-max-farm-count)
=>
	(set-goal gl-farming 1)
)
```

I have read it, not run it.

---

### 881

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I am in the Castle Age
> - I have at least 1200 food
> - at least one of these:
>   - I have less than 200 gold
>   - I have less than 200 wood
> - the market will buy a lot of food from me
>
> then:
>
> - write "excess food" on my own screen only
> - sell a lot of food

**Vitruvius:** ```per
(defrule
	(current-age == castle-age)
	(food-amount >= 1200)
	(or
		(gold-amount < 200)
		(wood-amount < 200)
	)
	(can-sell-commodity food)
=>
	(chat-local-to-self "excess food")
	(sell-commodity food)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 882

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(or
> 		(up-compare-goal gl-strategy != castle-drop)
> 		(not (map-type oasis))
> 	)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - the goal `gl-strategy` is not `castle-drop`
  - this is not so:
    - the map is `oasis`

then:

- skip the next rule of the file

`gl-strategy`, `castle-drop`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 883

> **They ask:** Change one thing: it should ask whether the game has lasted less than 160 seconds (2 minutes 40).
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> 	(random-number >= 80)
> 	(game-time > 13)
> 	(game-time < 60)
> 	(goal nr-map-goal 1)
> =>
> 	(set-goal strategy-goal boom)
> 	(set-goal uu-up-goal 1)
> 	(set-goal unit-goal my-unique-unit-line)
> 	(set-goal control-goal 0)
> 	(set-goal ranged-unit-type-goal monk)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(random-number >= 80)
	(game-time > 13)
	(game-time < 160)
	(goal nr-map-goal 1)
=>
	(set-goal strategy-goal boom)
	(set-goal uu-up-goal 1)
	(set-goal unit-goal my-unique-unit-line)
	(set-goal control-goal 0)
	(set-goal ranged-unit-type-goal monk)
	(disable-self)
)
```

The condition was "the game has lasted less than 60 seconds (1 minute)". Only its number has changed, from 60 to 160.

---

### 884

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `g-multiple-town-centers` is `gv-done`
> - I have more than 0 of `market`, those under construction included
> - I have more than 0 of `blacksmith`, those under construction included
> - I have exactly 0 of `barracks`, those under construction included
> - `barracks` can be built now
>
> then:
>
> - build `barracks`
> - write "Building: Barracks" on my own screen only
>
> Already defined in my file: `g-multiple-town-centers`, `gv-done`.

**Vitruvius:** ```per
(defrule
	(goal g-multiple-town-centers gv-done)
	(building-type-count-total market > 0)
	(building-type-count-total blacksmith > 0)
	(building-type-count-total barracks == 0)
	(can-build barracks)
=>
	(build barracks)
	(chat-local-to-self "Building: Barracks")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 885

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(up-compare-goal gl-strategy != default)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(gold-amount < 100)
> 	(up-compare-goal gl-trade-unit-count-total < 23)
> 	(food-amount > 600)
> 	(can-sell-commodity food)
> =>
> 	(sell-commodity food)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(up-compare-goal gl-strategy != default)
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(gold-amount < 100)
	(up-compare-goal gl-trade-unit-count-total < 23)
	(food-amount > 600)
	(can-sell-commodity food)
=>
	(sell-commodity food)
)
```

I have read it, not run it.

---

### 886

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `g-age-status` is `gv-dark-age`
> - I have at least 11 of `villager` alive
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 69
> - set the strategic number `sn-wood-gatherer-percentage` to 31
> - set the strategic number `sn-gold-gatherer-percentage` to 0
> - set the strategic number `sn-stone-gatherer-percentage` to 0
>
> Already defined in my file: `g-age-status`, `gv-dark-age`.

**Vitruvius:** ```per
(defrule
	(goal g-age-status gv-dark-age)
	(unit-type-count villager >= 11)
=>
	(set-strategic-number sn-food-gatherer-percentage 69)
	(set-strategic-number sn-wood-gatherer-percentage 31)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 887

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age <= gv-feudal)
> 	(dropsite-min-distance gold > 3)
> 	(gold-amount >= 112)
> 	(strategic-number sn-gold-gatherer-percentage != 0)
> 	(nor
> 		(goal gl-DRUSH YES)
> 		(goal gl-DRUSH-CONTROL DRUSH-OVER)
> 	)
> =>
> 	(set-strategic-number sn-maximum-gold-drop-distance 6)
> 	(set-strategic-number sn-gold-gatherer-percentage 0)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is at most `gv-feudal`
- the nearest gold lies more than 3 tiles from a drop site
- I have at least 112 gold
- the strategic number `sn-gold-gatherer-percentage` is not 0
- none of these:
  - the goal `gl-DRUSH` is `YES`
  - the goal `gl-DRUSH-CONTROL` is `DRUSH-OVER`

then:

- set the strategic number `sn-maximum-gold-drop-distance` to 6
- set the strategic number `sn-gold-gatherer-percentage` to 0

`gl-current-age`, `gv-feudal`, `gl-DRUSH`, `YES`, `gl-DRUSH-CONTROL`, `DRUSH-OVER`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 888

> **They ask:** Change one thing: it should ask whether the game has lasted less than 1850 seconds (30 minutes 50).
>
> ```per
> (defrule
> 	(game-time < 1800)
> 	(or
> 		(unit-type-count-total fishing-ship < 2)
> 		(building-type-count-total mill > 0)
> 	)
> 	(goal gl-target-navy-count 0)
> 	(unit-type-count-total fishing-ship < 3)
> 	(can-train fishing-ship)
> =>
> 	(train fishing-ship)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time < 1850)
	(or
		(unit-type-count-total fishing-ship < 2)
		(building-type-count-total mill > 0)
	)
	(goal gl-target-navy-count 0)
	(unit-type-count-total fishing-ship < 3)
	(can-train fishing-ship)
=>
	(train fishing-ship)
)
```

The condition was "the game has lasted less than 1800 seconds (30 minutes)". Only its number has changed, from 1800 to 1850.

---

### 889

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `DOCK` is 5
> - the strategic number `sn-minimum-water-body-size-for-dock` is `mixed-map-style`
> - the goal `gl-current-age` is at least `gv-feudal-up`
>
> then:
>
> - set the goal `DOCK` to 6
>
> Already defined in my file: `DOCK`, `mixed-map-style`, `gl-current-age`, `gv-feudal-up`.

**Vitruvius:** ```per
(defrule
	(goal DOCK 5)
	(strategic-number sn-minimum-water-body-size-for-dock == mixed-map-style)
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(set-goal DOCK 6)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 890

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I have more than 0 of `monastery`, those under construction included.
>
> ```per
> (defrule
> 	(goal save-wood-goal 0)
> 	(building-type-count-total monastery 0)
> 	(building-type-count-total siege-workshop > 0)
> 	(building-type-count-total town-center < 5)
> 	(goal increase-town-size-goal 0)
> 	(can-build town-center)
> =>
> 	(build town-center)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total monastery > 0)`.

```per
(defrule
	(goal save-wood-goal 0)
	(building-type-count-total monastery > 0)
	(building-type-count-total siege-workshop > 0)
	(building-type-count-total town-center < 5)
	(goal increase-town-size-goal 0)
	(can-build town-center)
=>
	(build town-center)
)
```

I have read it, not run it.

---

### 891

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the game has lasted more than 1500 seconds (25 minutes)
> - I am later than the Feudal Age
> - I have more than 0 finished `town-center`
> - the goal `gl-strategy` is not `grush`
>
> then:
>
> - skip the next 24 rules of the file
>
> Already defined in my file: `gl-strategy`, `grush`.

**Vitruvius:** ```per
(defrule
	(game-time > 1500)
	(current-age > feudal-age)
	(building-type-count town-center > 0)
	(up-compare-goal gl-strategy != grush)
=>
	(up-jump-rule 24)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 892

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(or
> 		(goal gl-advanced-archery slingers)
> 		(and
> 			(goal gl-strategy castle-drop)
> 			(goal SLING 3)
> 		)
> 	)
> =>
> 	(up-modify-goal gl-food-gp-points c:+ 100)
> 	(up-modify-goal gl-wood-gp-points c:+ 40)
> 	(up-modify-goal gl-gold-gp-points c:+ 60)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - the goal `gl-advanced-archery` is `slingers`
  - all of these:
    - the goal `gl-strategy` is `castle-drop`
    - the goal `SLING` is 3

then:

- add 100 to the goal `gl-food-gp-points`
- add 40 to the goal `gl-wood-gp-points`
- add 60 to the goal `gl-gold-gp-points`

`gl-advanced-archery`, `slingers`, `gl-strategy`, `castle-drop`, `SLING`, `gl-food-gp-points` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 893

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(up-compare-goal gl-trade-unit-count-total >= 20)
> 	(up-compare-goal gl-enemy-units-in-town > 4)
> 	(building-type-count-total town-center > 0)
> 	(or
> 		(goal gl-strategy nothing-FC-boom)
> 		(goal gl-strategy nothing-feudal-boom)
> 	)
> 	(building-type-count market > 0)
> =>
> 	(set-goal gl-strategy default)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(up-compare-goal gl-trade-unit-count-total >= 20)
	(up-compare-goal gl-enemy-units-in-town > 4)
	(building-type-count-total town-center > 0)
	(or
		(goal gl-strategy nothing-FC-boom)
		(goal gl-strategy nothing-feudal-boom)
	)
	(building-type-count market > 0)
=>
	(set-goal gl-strategy default)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 894

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `position-goal` is `pocket`
> - some enemy has exactly 0 buildings
>
> then:
>
> - skip the next 2 rules of the file
>
> Already defined in my file: `position-goal`, `pocket`.

**Vitruvius:** ```per
(defrule
	(goal position-goal pocket)
	(players-building-count any-enemy == 0)
=>
	(up-jump-rule 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 895

> **They ask:** My AI script will not load since I added this rule. It should ask whether I have less than 500 gold.
>
> ```per
> (defrule
> 	(not (player-in-game any-ally))
> 	(research-completed ri-champion)
> 	(players-unit-type-count every-enemy teutonic-knight-line < 10)
> 	(players-unit-type-count every-enemy jaguar-man-line < 10)
> 	(gold-amount 500)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** `gold-amount` lacks its comparison. It has to say how it compares: `(gold-amount < 500)`.

```per
(defrule
	(not (player-in-game any-ally))
	(research-completed ri-champion)
	(players-unit-type-count every-enemy teutonic-knight-line < 10)
	(players-unit-type-count every-enemy jaguar-man-line < 10)
	(gold-amount < 500)
=>
	(up-jump-rule 1)
)
```

I have read it, not run it.

---

### 896

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-strategy` is `mongol-boom`
> - the goal `gl-current-age` is at least `gv-castle`
> - I have more than 3 of `town-center`, those under construction included
> - the goal `gl-my-villager-count-total` is above 70
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 41
> - set the strategic number `sn-wood-gatherer-percentage` to 33
> - set the strategic number `sn-gold-gatherer-percentage` to 20
> - set the strategic number `sn-stone-gatherer-percentage` to 11
> - set the goal `CASTLE` to 2
>
> Already defined in my file: `gl-strategy`, `mongol-boom`, `gl-current-age`, `gv-castle`, `gl-my-villager-count-total`, `CASTLE`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy mongol-boom)
	(up-compare-goal gl-current-age >= gv-castle)
	(building-type-count-total town-center > 3)
	(up-compare-goal gl-my-villager-count-total > 70)
=>
	(set-strategic-number sn-food-gatherer-percentage 41)
	(set-strategic-number sn-wood-gatherer-percentage 33)
	(set-strategic-number sn-gold-gatherer-percentage 20)
	(set-strategic-number sn-stone-gatherer-percentage 11)
	(set-goal CASTLE 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 897

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(building-type-count-total town-center == 0)
> 	(stone-amount < 100)
> 	(building-type-count-total market == 0)
> 	(dropsite-min-distance wood < 10)
> 	(wood-amount >= 350)
> =>
> 	(set-goal increase-town-size-goal market)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** When all of this is true:

- I have exactly 0 of `town-center`, those under construction included
- I have less than 100 stone
- I have exactly 0 of `market`, those under construction included
- the nearest wood lies less than 10 tiles from a drop site
- I have at least 350 wood

then:

- set the goal `increase-town-size-goal` to `market`
- start the timer `increase-town-size-timer` with 3 seconds

`increase-town-size-goal`, `increase-town-size-timer`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 898

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal gl-TC-garrisoning shoot-stage2)
> =>
> 	(up-modify-sn sn-focus-player-number g:= gl-saved-focus-player)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-TC-garrisoning shoot-stage2)
=>
	(up-modify-sn sn-focus-player-number g:= gl-saved-focus-player)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 899

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - `ri-wheel-barrow` is researched
>
> then:
>
> - set the goal `gl-villager-max-carry` to `wheel-carry`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-villager-max-carry`, `wheel-carry`.

**Vitruvius:** ```per
(defrule
	(research-completed ri-wheel-barrow)
=>
	(set-goal gl-villager-max-carry wheel-carry)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 900

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal gl-strategy-control MEN-AT-ARMS)
> 	(building-type-count-total barracks > 4)
> 	(current-age == feudal-age)
> 	(set-strategic-number sn-food-gatherer-percentage 56)
> 	(set-strategic-number sn-wood-gatherer-percentage 27)
> 	(set-strategic-number sn-gold-gatherer-percentage 17)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(goal gl-strategy-control MEN-AT-ARMS)
	(building-type-count-total barracks > 4)
	(current-age == feudal-age)
=>
	(set-strategic-number sn-food-gatherer-percentage 56)
	(set-strategic-number sn-wood-gatherer-percentage 27)
	(set-strategic-number sn-gold-gatherer-percentage 17)
)
```

I have read it, not run it.

---

### 901

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-strategy` is `fi-castle-drop`
> - the goal `gl-current-age` is at least `gv-castle-up`
>
> then:
>
> - add 5 to the strategic number `sn-food-gatherer-percentage`
> - take 5 from the strategic number `sn-gold-gatherer-percentage`
> - set the goal `CASTLE` to 2
>
> Already defined in my file: `gl-strategy`, `fi-castle-drop`, `gl-current-age`, `gv-castle-up`, `CASTLE`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy fi-castle-drop)
	(up-compare-goal gl-current-age >= gv-castle-up)
=>
	(up-modify-sn sn-food-gatherer-percentage c:+ 5)
	(up-modify-sn sn-gold-gatherer-percentage c:- 5)
	(set-goal CASTLE 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 902

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(building-type-count-total town-center > 0)
> 	(up-compare-const gv-migration == 0)
> 	(taunt-detected my-player-number 99)
> 	(not (taunt-detected my-player-number 94))
> =>
> 	(chat-to-allies "98I have tc now")
> 	(acknowledge-taunt my-player-number 99)
> 	(acknowledge-taunt my-player-number 98)
> )
> ```

**Vitruvius:** When all of this is true:

- I have more than 0 of `town-center`, those under construction included
- the constant `gv-migration` is 0
- my own player has sent taunt 99
- this is not so:
  - my own player has sent taunt 94

then:

- say "98I have tc now" to the allies
- mark taunt 99 from my own player as heard
- mark taunt 98 from my own player as heard

`gv-migration`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 903

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal strategy-goal rush)
> 	(or
> 		(goal unit-goal scout-cavalry)
> 		(goal control-goal shot)
> 	)
> 	(current-age == feudal-age)
> 	(building-type-count-total stable > 0)
> 	(building-type-count-total blacksmith > 0)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 55)
> 	(set-strategic-number sn-wood-gatherer-percentage 32)
> 	(set-strategic-number sn-gold-gatherer-percentage 13)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal strategy-goal rush)
	(or
		(goal unit-goal scout-cavalry)
		(goal control-goal shot)
	)
	(current-age == feudal-age)
	(building-type-count-total stable > 0)
	(building-type-count-total blacksmith > 0)
=>
	(set-strategic-number sn-food-gatherer-percentage 55)
	(set-strategic-number sn-wood-gatherer-percentage 32)
	(set-strategic-number sn-gold-gatherer-percentage 13)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 904

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `unit-goal` is `monk`
> - I have more than 2 of `monastery`, those under construction included
> - at least one of these:
>   - the market pays more than 104 gold for stone
>   - I have exactly 0 of `castle`, those under construction included
> - I have more than 20 of `villager` alive
> - the game has lasted less than 1800 seconds (30 minutes)
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 25
> - set the strategic number `sn-wood-gatherer-percentage` to 20
> - set the strategic number `sn-gold-gatherer-percentage` to 30
> - set the strategic number `sn-stone-gatherer-percentage` to 25
>
> Already defined in my file: `unit-goal`.

**Vitruvius:** ```per
(defrule
	(goal unit-goal monk)
	(building-type-count-total monastery > 2)
	(or
		(commodity-selling-price stone > 104)
		(building-type-count-total castle == 0)
	)
	(unit-type-count villager > 20)
	(game-time < 1800)
=>
	(set-strategic-number sn-food-gatherer-percentage 25)
	(set-strategic-number sn-wood-gatherer-percentage 20)
	(set-strategic-number sn-gold-gatherer-percentage 30)
	(set-strategic-number sn-stone-gatherer-percentage 25)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 905

> **They ask:** My AI script will not load since I added this rule. It should ask whether I have more than 170 wood.
>
> ```per
> (defrule
> 	(research-completed ri-coinage)
> 	(wood-amount 170)
> 	(goal strategy-goal sling)
> 	(taunt-detected any-computer-ally 124)
> =>
> 	(tribute-to-player this-any-computer-ally wood 100)
> )
> ```

**Vitruvius:** `wood-amount` lacks its comparison. It has to say how it compares: `(wood-amount > 170)`.

```per
(defrule
	(research-completed ri-coinage)
	(wood-amount > 170)
	(goal strategy-goal sling)
	(taunt-detected any-computer-ally 124)
=>
	(tribute-to-player this-any-computer-ally wood 100)
)
```

I have read it, not run it.

---

### 906

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game has lasted more than 2300 seconds (38 minutes 20)
> - I play `hun`
> - the goal `gl-current-age` is at least `gv-castle-up`
> - I have fewer than 30 of `scout-cavalry-line`, those in training included
> - `scout-cavalry-line` can be trained now
>
> then:
>
> - train `scout-cavalry-line`
>
> Already defined in my file: `gl-current-age`, `gv-castle-up`.

**Vitruvius:** ```per
(defrule
	(game-time > 2300)
	(civ-selected hun)
	(up-compare-goal gl-current-age >= gv-castle-up)
	(unit-type-count-total scout-cavalry-line < 30)
	(can-train scout-cavalry-line)
=>
	(train scout-cavalry-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 907

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(goal gl-current-age gv-imperial)
> 	(goal RAM 0)
> 	(unit-type-count-total scout-cavalry-line > 3)
> 	(building-type-count-total mining-camp > 1)
> 	(building-type-count-total archery-range > 2)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 47)
> 	(set-strategic-number sn-wood-gatherer-percentage 25)
> 	(set-strategic-number sn-gold-gatherer-percentage 28)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is `gv-imperial`
- the goal `RAM` is 0
- I have more than 3 of `scout-cavalry-line`, those in training included
- I have more than 1 of `mining-camp`, those under construction included
- I have more than 2 of `archery-range`, those under construction included

then:

- set the strategic number `sn-food-gatherer-percentage` to 47
- set the strategic number `sn-wood-gatherer-percentage` to 25
- set the strategic number `sn-gold-gatherer-percentage` to 28

`gl-current-age`, `gv-imperial`, `RAM`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 908

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(goal gl-strategy fi-castle-drop)
> 	(food-amount >= uu-food-buffer)
> 	(players-unit-type-count focus-player battering-ram-line > 0)
> 	(up-compare-goal gl-my-UU-count-total < 5)
> 	(can-train my-unique-unit-line)
> =>
> 	(train my-unique-unit-line)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(goal gl-strategy fi-castle-drop)
	(food-amount >= uu-food-buffer)
	(players-unit-type-count focus-player battering-ram-line > 0)
	(up-compare-goal gl-my-UU-count-total < 5)
	(can-train my-unique-unit-line)
=>
	(train my-unique-unit-line)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 909

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-feudal-up`
> - the goal `gl-current-age` is at most `gv-castle`
>
> then:
>
> - take what stands in the goal `gl-gathered-relics` from the strategic number `sn-gold-gatherer-percentage`
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`, `gv-castle`, `gl-gathered-relics`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(up-compare-goal gl-current-age <= gv-castle)
=>
	(up-modify-sn sn-gold-gatherer-percentage g:- gl-gathered-relics)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 910

> **They ask:** My AI script will not load since I added this rule. It should ask whether the game has lasted more than 300 seconds (5 minutes).
>
> ```per
> (defrule
> 	(game-time 300)
> 	(building-type-count bombard-tower < 6)
> 	(game-time < 900)
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
> 	(can-build bombard-tower)
> =>
> 	(build bombard-tower)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 300)`.

```per
(defrule
	(game-time > 300)
	(building-type-count bombard-tower < 6)
	(game-time < 900)
	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
	(can-build bombard-tower)
=>
	(build bombard-tower)
)
```

I have read it, not run it.

---

### 911

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-current-age` is `gv-castle`
> - I have more than 2 of `town-center`, those under construction included
> - I have more than 75 civilians
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 41
> - set the strategic number `sn-wood-gatherer-percentage` to 32
> - set the strategic number `sn-gold-gatherer-percentage` to 27
>
> Already defined in my file: `gl-current-age`, `gv-castle`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-castle)
	(building-type-count-total town-center > 2)
	(civilian-population > 75)
=>
	(set-strategic-number sn-food-gatherer-percentage 41)
	(set-strategic-number sn-wood-gatherer-percentage 32)
	(set-strategic-number sn-gold-gatherer-percentage 27)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 912

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(true)
> =>
> 	(set-goal control-goal 0)
> 	(set-goal enemy-goal 0)
> 	(set-goal increase-town-size-goal 0)
> 	(set-goal strategy-goal default-strategy)
> 	(set-goal unit-goal default-unit)
> 	(set-goal ranged-unit-type-goal default-ranged)
> 	(set-goal under-attack-goal 0)
> 	(set-goal spread-military-goal 0)
> 	(set-goal id-goal horde)
> 	(enable-timer civ-explore-timer 1)
> 	(enable-timer attack-timer 1)
> 	(enable-timer scouting-timer 1)
> 	(enable-timer villager-timer 1)
> 	(enable-timer spread-military-timer 220)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- always

then:

- set the goal `control-goal` to 0
- set the goal `enemy-goal` to 0
- set the goal `increase-town-size-goal` to 0
- set the goal `strategy-goal` to `default-strategy`
- set the goal `unit-goal` to `default-unit`
- set the goal `ranged-unit-type-goal` to `default-ranged`
- set the goal `under-attack-goal` to 0
- set the goal `spread-military-goal` to 0
- set the goal `id-goal` to `horde`
- start the timer `civ-explore-timer` with 1 seconds
- start the timer `attack-timer` with 1 seconds
- start the timer `scouting-timer` with 1 seconds
- start the timer `villager-timer` with 1 seconds
- start the timer `spread-military-timer` with 220 seconds (3 minutes 40)
- switch this rule off, so that it works only once

`control-goal`, `enemy-goal`, `increase-town-size-goal`, `strategy-goal`, `default-strategy`, `unit-goal` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 913

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(game-time > 900)
> 	(strategic-number sn-maximum-food-drop-distance >= 0)
> 	(strategic-number sn-maximum-food-drop-distance < 10)
> =>
> 	(set-strategic-number sn-maximum-food-drop-distance 10)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(game-time > 900)
	(strategic-number sn-maximum-food-drop-distance >= 0)
	(strategic-number sn-maximum-food-drop-distance < 10)
=>
	(set-strategic-number sn-maximum-food-drop-distance 10)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 914

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is at least `water-mixed`
> - the goal `strategy-goal` is `flush`
> - at least one of these:
>   - I have less than 450 food
>   - I have been in this age for less than 30 seconds
> - I have more than 0 finished `dock`
>
> then:
>
> - skip the next rule of the file
>
> Already defined in my file: `water-mixed`, `strategy-goal`, `flush`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock >= water-mixed)
	(goal strategy-goal flush)
	(or
		(food-amount < 450)
		(current-age-time < 30)
	)
	(building-type-count dock > 0)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 915

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(military-population > 100)
> 	(chat-local-to-self "Military population reached 100, starting attack.")
> 	(disable-self)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(military-population > 100)
=>
	(chat-local-to-self "Military population reached 100, starting attack.")
	(disable-self)
)
```

I have read it, not run it.

---

### 916

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the timer `under-attack-timer` has run out
> - my town is under attack
> - my population is more than 25
>
> then:
>
> - stop the timer `under-attack-timer`
> - start the timer `under-attack-timer` with 30 seconds
> - set the goal `under-attack-goal` to 1
>
> Already defined in my file: `under-attack-timer`, `under-attack-goal`.

**Vitruvius:** ```per
(defrule
	(timer-triggered under-attack-timer)
	(town-under-attack)
	(population > 25)
=>
	(disable-timer under-attack-timer)
	(enable-timer under-attack-timer 30)
	(set-goal under-attack-goal 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 917

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(current-age == feudal-age)
> 	(not (research-available ri-man-at-arms))
> 	(goal g-train-sword gv-no)
> =>
> 	(set-goal g-train-sword gv-yes)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Feudal Age
- this is not so:
  - `ri-man-at-arms` is open to my civilization and its requirements are met
- the goal `g-train-sword` is `gv-no`

then:

- set the goal `g-train-sword` to `gv-yes`

`g-train-sword`, `gv-no`, `gv-yes`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

[Next page](rules_v1_14.md)
