# For the next class: real rules of real AIs, to read, write, change and mend, page 2 of 25

### 71

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the game has lasted less than 480 seconds (8 minutes)
> - at least one of these:
>   - the game is a Death Match
>   - the game has lasted less than 300 seconds (5 minutes)
>
> then:
>
> - set the goal `farming-goal` to 0
>
> Already defined in my file: `farming-goal`.

**Vitruvius:** ```per
(defrule
	(game-time < 480)
	(or
		(death-match-game)
		(game-time < 300)
	)
=>
	(set-goal farming-goal 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 72

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(unit-type-count-total mangonel-line < 7)
> 	(or
> 		(up-compare-goal gl-enemy-scorpion-count > 1)
> 		(or
> 			(players-unit-type-count focus-player battering-ram-line > 0)
> 			(up-compare-goal gl-enemy-onager-count > 0)
> 		)
> 	)
> 	(can-train mangonel-line)
> =>
> 	(train mangonel-line)
> )
> ```

**Vitruvius:** When all of this is true:

- I have fewer than 7 of `mangonel-line`, those in training included
- at least one of these:
  - the goal `gl-enemy-scorpion-count` is above 1
  - at least one of these:
    - the focus player has more than 0 of `battering-ram-line`, as far as I have seen
    - the goal `gl-enemy-onager-count` is above 0
- `mangonel-line` can be trained now

then:

- train `mangonel-line`

`gl-enemy-scorpion-count`, `gl-enemy-onager-count`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 73

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(game-time >= 180)
> 	(or
> 		(and
> 			(players-building-count every-enemy > 0)
> 			(strategic-number sn-number-explore-groups > 1)
> 		)
> 		(strategic-number sn-number-explore-groups == 0)
> 	)
> =>
> 	(set-strategic-number sn-number-explore-groups 1)
> 	(set-strategic-number sn-total-number-explorers 1)
> 	(up-reset-scouts)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time >= 180)
	(or
		(and
			(players-building-count every-enemy > 0)
			(strategic-number sn-number-explore-groups > 1)
		)
		(strategic-number sn-number-explore-groups == 0)
	)
=>
	(set-strategic-number sn-number-explore-groups 1)
	(set-strategic-number sn-total-number-explorers 1)
	(up-reset-scouts)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 74

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-current-age` is above `gv-castle`
> - I have more than 40 of `trade-cart`, those in training included
> - I have less than `castle-stone` stone
> - I have fewer than 1 of `castle`, those under construction included
> - the market will sell me a lot of stone
>
> then:
>
> - buy a lot of stone
>
> Already defined in my file: `gl-current-age`, `gv-castle`, `castle-stone`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age > gv-castle)
	(unit-type-count-total trade-cart > 40)
	(stone-amount < castle-stone)
	(building-type-count-total castle < 1)
	(can-buy-commodity stone)
=>
	(buy-commodity stone)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 75

> **They ask:** My AI script will not load since I added this rule. It should ask whether I am in the Feudal Age or earlier.
>
> ```per
> (defrule
> 	(current-age feudal-age)
> 	(building-type-count lumber-camp == 1)
> 	(dropsite-min-distance wood > 5)
> =>
> 	(chat-to-allies "Bad lumber camp.")
> 	(set-strategic-number sn-camp-max-distance 45)
> 	(chat-local-to-self "Camp distance 45.")
> 	(set-strategic-number sn-maximum-wood-drop-distance -1)
> 	(disable-self)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age <= feudal-age)`.

```per
(defrule
	(current-age <= feudal-age)
	(building-type-count lumber-camp == 1)
	(dropsite-min-distance wood > 5)
=>
	(chat-to-allies "Bad lumber camp.")
	(set-strategic-number sn-camp-max-distance 45)
	(chat-local-to-self "Camp distance 45.")
	(set-strategic-number sn-maximum-wood-drop-distance -1)
	(disable-self)
)
```

I have read it, not run it.

---

### 76

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-enemy-strategy` is not `MONK-RUSH`
> - the goal `gl-strategy-control` is `gv-1-stable`
> - the goal `gl-my-villager-count` is at least what stands in the goal `gl-local-last`
>
> then:
>
> - set the goal `TC` to 1
> - skip the next 10 rules of the file
>
> Already defined in my file: `gl-enemy-strategy`, `MONK-RUSH`, `gl-strategy-control`, `gv-1-stable`, `gl-my-villager-count`, `gl-local-last`, `TC`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-enemy-strategy != MONK-RUSH)
	(goal gl-strategy-control gv-1-stable)
	(up-compare-goal gl-my-villager-count g:>= gl-local-last)
=>
	(set-goal TC 1)
	(up-jump-rule 10)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 77

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(goal gl-current-age gv-imperial)
> 	(research-completed ri-paladin)
> =>
> 	(set-goal gl-advanced-cavalry heavy-knights)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-unit-selection-block` is not 1
- the goal `gl-strategy` is `default`
- the goal `gl-current-age` is `gv-imperial`
- `ri-paladin` is researched

then:

- set the goal `gl-advanced-cavalry` to `heavy-knights`

`gl-unit-selection-block`, `gl-strategy`, `default`, `gl-current-age`, `gv-imperial`, `gl-advanced-cavalry` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 78

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(game-time g:> gl-interfered-scout)
> 	(goal gl-scout-target-id -2)
> =>
> 	(set-goal gl-interfered-scout -1)
> 	(set-goal gl-scout-target-id -1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time g:> gl-interfered-scout)
	(goal gl-scout-target-id -2)
=>
	(set-goal gl-interfered-scout -1)
	(set-goal gl-scout-target-id -1)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 79

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - the goal `gl-eew-strategy-type` is at least `fast-imp`
>   - the goal `gl-strategy` is `turkish-fast-imp`
> - the constant `gv-meso-civ-enemy` is 0
> - the focus player has more than 4 soldiers
> - some enemy is in the Castle Age
> - I have more than 0 of `monk`, those in training included
> - `ri-sanctity` can be researched now
>
> then:
>
> - research `ri-sanctity`
>
> Already defined in my file: `gl-eew-strategy-type`, `fast-imp`, `gl-strategy`, `turkish-fast-imp`, `gv-meso-civ-enemy`.

**Vitruvius:** ```per
(defrule
	(or
		(up-compare-goal gl-eew-strategy-type >= fast-imp)
		(goal gl-strategy turkish-fast-imp)
	)
	(up-compare-const gv-meso-civ-enemy == 0)
	(players-military-population focus-player > 4)
	(players-current-age any-enemy == castle-age)
	(unit-type-count-total monk > 0)
	(can-research ri-sanctity)
=>
	(research ri-sanctity)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 80

> **They ask:** My AI script will not load since I added this rule. It should ask whether I am in the Feudal Age or later.
>
> ```per
> (defrule
> 	(current-age feudal-age)
> 	(not (research-available ri-man-at-arms))
> 	(goal g-train-sword gv-no)
> =>
> 	(set-goal g-train-sword gv-yes)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age >= feudal-age)`.

```per
(defrule
	(current-age >= feudal-age)
	(not (research-available ri-man-at-arms))
	(goal g-train-sword gv-no)
=>
	(set-goal g-train-sword gv-yes)
)
```

I have read it, not run it.

---

### 81

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - the game has lasted less than 1800 seconds (30 minutes)
>   - the goal `gl-current-age` is below `gv-feudal`
> - the nearest live-boar lies less than 11 tiles from a drop site
> - the strategic number `sn-enable-boar-hunting` is 1
>
> then:
>
> - set the strategic number `sn-maximum-hunt-drop-distance` to 5
>
> Already defined in my file: `gl-current-age`, `gv-feudal`.

**Vitruvius:** ```per
(defrule
	(or
		(game-time < 1800)
		(up-compare-goal gl-current-age < gv-feudal)
	)
	(dropsite-min-distance live-boar < 11)
	(strategic-number sn-enable-boar-hunting == 1)
=>
	(set-strategic-number sn-maximum-hunt-drop-distance 5)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 82

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(up-compare-goal gl-nothing-style-map != YES)
> 	(strategic-number sn-minimum-water-body-size-for-dock != land-map-style)
> 	(up-compare-const gv-yucatan == 0)
> 	(up-compare-const gv-baltic-style == 0)
> =>
> 	(up-jump-rule 6)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-nothing-style-map` is not `YES`
- the strategic number `sn-minimum-water-body-size-for-dock` is not `land-map-style`
- the constant `gv-yucatan` is 0
- the constant `gv-baltic-style` is 0

then:

- skip the next 6 rules of the file

`gl-nothing-style-map`, `YES`, `land-map-style`, `gv-yucatan`, `gv-baltic-style`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 83

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(or
> 		(current-age > castle-age)
> 		(goal g-age-status gv-advancing-to-imperial)
> 	)
> 	(can-research ri-tracking)
> =>
> 	(research ri-tracking)
> )
> ```

**Vitruvius:** ```per
(defrule
	(or
		(current-age > castle-age)
		(goal g-age-status gv-advancing-to-imperial)
	)
	(can-research ri-tracking)
=>
	(research ri-tracking)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 84

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-current-age` is at least `gv-castle-up`
> - the goal `gl-strategy` is `default`
>
> then:
>
> - set the goal `gl-eagles` to 0
> - set the goal `CASTLE` to 2
> - set the goal `gl-advanced-infantry` to 0
> - set the goal `gl-advanced-monastery` to `monks`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-unit-selection-block`, `gl-current-age`, `gv-castle-up`, `gl-strategy`, `default`, `gl-eagles`, `CASTLE`, `gl-advanced-infantry`, `gl-advanced-monastery`, `monks`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(up-compare-goal gl-current-age >= gv-castle-up)
	(goal gl-strategy default)
=>
	(set-goal gl-eagles 0)
	(set-goal CASTLE 2)
	(set-goal gl-advanced-infantry 0)
	(set-goal gl-advanced-monastery monks)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 85

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(can-research feudal-age)
> 	(research feudal-age)
> 	(set-goal g-age-status gv-advancing-to-feudal)
> 	(chat-to-allies "Researching Feudal Age")
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(can-research feudal-age)
=>
	(research feudal-age)
	(set-goal g-age-status gv-advancing-to-feudal)
	(chat-to-allies "Researching Feudal Age")
)
```

I have read it, not run it.

---

### 86

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have more than 3 of `battering-ram-line` alive
> - `ri-siege-ram` is researched
> - `my-unique-research` can be researched now
>
> then:
>
> - research `my-unique-research`

**Vitruvius:** ```per
(defrule
	(unit-type-count battering-ram-line > 3)
	(research-completed ri-siege-ram)
	(can-research my-unique-research)
=>
	(research my-unique-research)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 87

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(current-age == castle-age)
> 	(not (goal g-multiple-town-centers gv-done))
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 20)
> 	(set-strategic-number sn-wood-gatherer-percentage 60)
> 	(set-strategic-number sn-gold-gatherer-percentage 0)
> 	(set-strategic-number sn-stone-gatherer-percentage 20)
> 	(chat-local-to-self "Resources distribution: 20 60 0 20")
> 	(chat-local-to-self "Focussing on gathering resources for building Town Center.")
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Castle Age
- this is not so:
  - the goal `g-multiple-town-centers` is `gv-done`

then:

- set the strategic number `sn-food-gatherer-percentage` to 20
- set the strategic number `sn-wood-gatherer-percentage` to 60
- set the strategic number `sn-gold-gatherer-percentage` to 0
- set the strategic number `sn-stone-gatherer-percentage` to 20
- write "Resources distribution: 20 60 0 20" on my own screen only
- write "Focussing on gathering resources for building Town Center." on my own screen only
- switch this rule off, so that it works only once

`g-multiple-town-centers`, `gv-done`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 88

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 30)
> 	(set-strategic-number sn-wood-gatherer-percentage 50)
> 	(set-strategic-number sn-gold-gatherer-percentage 20)
> 	(set-strategic-number sn-stone-dropsite-distance 50)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(set-strategic-number sn-food-gatherer-percentage 30)
	(set-strategic-number sn-wood-gatherer-percentage 50)
	(set-strategic-number sn-gold-gatherer-percentage 20)
	(set-strategic-number sn-stone-dropsite-distance 50)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 89

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-castle-up`
> - I have more than 25 civilians
> - I have fewer than 3 of `mining-camp`, those under construction included
> - the nearest gold lies at least 0 tiles from a drop site
> - the nearest gold lies less than 255 tiles from a drop site
> - I have found gold
> - `mining-camp` can be built now
>
> then:
>
> - set the strategic number `sn-allow-adjacent-dropsites` to what stands in the goal `gl-mining-camp-backup`
> - build `mining-camp`
>
> Already defined in my file: `gl-current-age`, `gv-castle-up`, `gl-mining-camp-backup`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle-up)
	(civilian-population > 25)
	(building-type-count-total mining-camp < 3)
	(dropsite-min-distance gold >= 0)
	(dropsite-min-distance gold < 255)
	(resource-found gold)
	(can-build mining-camp)
=>
	(up-modify-sn sn-allow-adjacent-dropsites g:= gl-mining-camp-backup)
	(build mining-camp)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 90

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(strategic-number sn-minimum_water-body-size-for-dock == water-islands)
> 	(players-building-count every-enemy == 0)
> 	(goal under-attack-goal 0)
> 	(warboat-count > 0)
> =>
> 	(set-strategic-number sn-number-boat-explore-groups 5)
> 	(set-strategic-number sn-total-number-explorers 6)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
	(players-building-count every-enemy == 0)
	(goal under-attack-goal 0)
	(warboat-count > 0)
=>
	(set-strategic-number sn-number-boat-explore-groups 5)
	(set-strategic-number sn-total-number-explorers 6)
)
```

I have read it, not run it.

---

### 91

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the game has lasted less than 60 seconds (1 minute)
> - the game has lasted more than 13 seconds
> - the goal `nr-map-goal` is 1
>
> then:
>
> - set the goal `strategy-goal` to `boom`
> - set the goal `unit-goal` to `my-unique-unit-line`
> - set the goal `uu-up-goal` to 1
> - set the goal `ranged-unit-type-goal` to 0
> - switch this rule off, so that it works only once
>
> Already defined in my file: `nr-map-goal`, `strategy-goal`, `boom`, `unit-goal`, `uu-up-goal`, `ranged-unit-type-goal`.

**Vitruvius:** ```per
(defrule
	(game-time < 60)
	(game-time > 13)
	(goal nr-map-goal 1)
=>
	(set-goal strategy-goal boom)
	(set-goal unit-goal my-unique-unit-line)
	(set-goal uu-up-goal 1)
	(set-goal ranged-unit-type-goal 0)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 92

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal gl-strategy michi-boom)
> 	(up-compare-goal gl-my-villager-count-total >= michi-boom-vills)
> 	(goal gl-resources-on-map plenty)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-strategy` is `michi-boom`
- the goal `gl-my-villager-count-total` is at least `michi-boom-vills`
- the goal `gl-resources-on-map` is `plenty`

then:

- skip the next rule of the file

`gl-strategy`, `michi-boom`, `gl-my-villager-count-total`, `michi-boom-vills`, `gl-resources-on-map`, `plenty`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 93

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal gl-enable-skirmishers 3)
> 	(up-compare-goal gl-enable-skirmishers != 2)
> 	(up-compare-goal gl-trade-unit-count-total < 25)
> 	(building-type-count-total archery-range > 0)
> 	(up-compare-goal gl-enemy-archery-count > 10)
> =>
> 	(up-modify-goal gl-food-gp-points c:+ 40)
> 	(up-modify-goal gl-wood-gp-points c:+ 60)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-enable-skirmishers 3)
	(up-compare-goal gl-enable-skirmishers != 2)
	(up-compare-goal gl-trade-unit-count-total < 25)
	(building-type-count-total archery-range > 0)
	(up-compare-goal gl-enemy-archery-count > 10)
=>
	(up-modify-goal gl-food-gp-points c:+ 40)
	(up-modify-goal gl-wood-gp-points c:+ 60)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 94

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-feudal-up`
> - I have more than 2 of `town-center`, those under construction included
> - the goal `POSITION` is `POCKET`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 47
> - set the strategic number `sn-wood-gatherer-percentage` to 41
> - set the strategic number `sn-gold-gatherer-percentage` to 12
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`, `POSITION`, `POCKET`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(building-type-count-total town-center > 2)
	(goal POSITION POCKET)
=>
	(set-strategic-number sn-food-gatherer-percentage 47)
	(set-strategic-number sn-wood-gatherer-percentage 41)
	(set-strategic-number sn-gold-gatherer-percentage 12)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 95

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal gl-advanced-monastery monks)
> 	(research-available ri-onager)
> 	(or
> 		(up-compare-goal gl-enemy-archery-count > 25)
> 		(up-compare-goal gl-enemy-gunpowder-count > 23)
> 	)
> =>
> 	(up-jump-rule 1)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal gl-advanced-monastery monks)
	(research-available ri-onager)
	(or
		(up-compare-goal gl-enemy-archery-count > 25)
		(up-compare-goal gl-enemy-gunpowder-count > 23)
	)
=>
	(up-jump-rule 1)
)
```

I have read it, not run it.

---

### 96

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I am in the Dark Age
> - I have more than 0 finished `town-center`
> - the goal `gl-gathered-relics` is above 4
> - I have less than 1300 food
> - at least one of these:
>   - I have less than 800 food
>   - the goal `gl-current-age` is `gv-dark`
> - the market will sell me a lot of food
>
> then:
>
> - buy a lot of food
>
> Already defined in my file: `gl-gathered-relics`, `gl-current-age`, `gv-dark`.

**Vitruvius:** ```per
(defrule
	(current-age == dark-age)
	(building-type-count town-center > 0)
	(up-compare-goal gl-gathered-relics > 4)
	(food-amount < 1300)
	(or
		(food-amount < 800)
		(goal gl-current-age gv-dark)
	)
	(can-buy-commodity food)
=>
	(buy-commodity food)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 97

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(game-time < 900)
> 	(starting-age == dark-age)
> 	(up-compare-const gv-regicide == 0)
> 	(up-compare-goal gl-uncommon-settings != YES)
> 	(players-current-age-time focus-player < 5)
> 	(players-current-age focus-player == castle-age)
> 	(starting-resources == low-resources)
> =>
> 	(chat-to-all "Fast player.")
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted less than 900 seconds (15 minutes)
- the game began in the Dark Age
- the constant `gv-regicide` is 0
- the goal `gl-uncommon-settings` is not `YES`
- the focus player has been in this age for less than 5 seconds
- the focus player is in the Castle Age
- the starting resources compare as `== low-resources`

then:

- say "Fast player." to everyone
- switch this rule off, so that it works only once

`gv-regicide`, `gl-uncommon-settings`, `YES`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 98

> **They ask:** Change one thing: it should ask whether the game has lasted at least 380 seconds (6 minutes 20).
>
> ```per
> (defrule
> 	(goal gl-DRUSH YES)
> 	(or
> 		(up-compare-goal gl-target-player-distance > 90)
> 		(players-building-count target-player < 1)
> 	)
> 	(game-time >= 330)
> =>
> 	(up-jump-rule 8)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-DRUSH YES)
	(or
		(up-compare-goal gl-target-player-distance > 90)
		(players-building-count target-player < 1)
	)
	(game-time >= 380)
=>
	(up-jump-rule 8)
)
```

The condition was "the game has lasted at least 330 seconds (5 minutes 30)". Only its number has changed, from 330 to 380.

---

### 99

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `save-wood-goal` is 0
> - the goal `increase-town-size-goal` is 0
> - I am in the Castle Age or later
> - I have more than 0 of `town-center`, those under construction included
> - the strategic number `sn-minimum-water-body-size-for-dock` is at least `water-mixed`
> - I have exactly 0 of `monastery`, those under construction included
> - I have at least 175 wood
> - I have more than 500 food
> - I have more than 400 gold
>
> then:
>
> - set the goal `increase-town-size-goal` to `monastery`
> - start the timer `increase-town-size-timer` with 3 seconds
>
> Already defined in my file: `save-wood-goal`, `increase-town-size-goal`, `water-mixed`, `increase-town-size-timer`.

**Vitruvius:** ```per
(defrule
	(goal save-wood-goal 0)
	(goal increase-town-size-goal 0)
	(current-age >= castle-age)
	(building-type-count-total town-center > 0)
	(strategic-number sn-minimum-water-body-size-for-dock >= water-mixed)
	(building-type-count-total monastery == 0)
	(wood-amount >= 175)
	(food-amount > 500)
	(gold-amount > 400)
=>
	(set-goal increase-town-size-goal monastery)
	(enable-timer increase-town-size-timer 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 100

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(current-age == feudal-age)
> 	(research-available ri-man-at-arms)
> 	(goal g-train-sword gv-yes)
> =>
> 	(set-goal g-train-sword gv-no)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(current-age == feudal-age)
	(research-available ri-man-at-arms)
	(goal g-train-sword gv-yes)
=>
	(set-goal g-train-sword gv-no)
)
```

I have read it, not run it.

---

### 101

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - at least one of these:
>   - I play `persian`
>   - the constant `boom-type` is `paladin`
>
> then:
>
> - set the goal `gl-strategy-aggressiveness-level` to `VERY-LOW`
> - set the goal `gl-strategy-type` to `FC2`
> - set the goal `gl-strategy` to `knight-boom`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `boom-type`, `gl-strategy-aggressiveness-level`, `VERY-LOW`, `gl-strategy-type`, `FC2`, `gl-strategy`, `knight-boom`.

**Vitruvius:** ```per
(defrule
	(or
		(civ-selected persian)
		(up-compare-const boom-type == paladin)
	)
=>
	(set-goal gl-strategy-aggressiveness-level VERY-LOW)
	(set-goal gl-strategy-type FC2)
	(set-goal gl-strategy knight-boom)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 102

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(players-civ focus-player celtic)
> 	(up-compare-const gv-maximum-age == imperial-age)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-unit-selection-block` is not 1
- the goal `gl-strategy` is `default`
- the focus player plays `celtic`
- the constant `gv-maximum-age` is `imperial-age`

then:

- skip the next rule of the file

`gl-unit-selection-block`, `gl-strategy`, `default`, `gv-maximum-age`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 103

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(up-compare-const gv-pocket-position == 0)
> 	(up-compare-goal TSA >= 1)
> 	(players-current-age target-player == feudal-age)
> 	(up-compare-goal gl-target-player-distance > 50)
> 	(player-human target-player)
> 	(players-building-type-count target-player watch-tower > 2)
> 	(building-type-count watch-tower < 2)
> =>
> 	(chat-to-all "What for do you need all those towers?")
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(up-compare-const gv-pocket-position == 0)
	(up-compare-goal TSA >= 1)
	(players-current-age target-player == feudal-age)
	(up-compare-goal gl-target-player-distance > 50)
	(player-human target-player)
	(players-building-type-count target-player watch-tower > 2)
	(building-type-count watch-tower < 2)
=>
	(chat-to-all "What for do you need all those towers?")
	(disable-self)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 104

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - this is not so:
>   - my town is under attack
> - the goal `under-attack-goal` is 1
>
> then:
>
> - start the timer `under-attack-timer` with 10 seconds
> - set the goal `under-attack-goal` to 3
>
> Already defined in my file: `under-attack-goal`, `under-attack-timer`.

**Vitruvius:** ```per
(defrule
	(not (town-under-attack))
	(goal under-attack-goal 1)
=>
	(enable-timer under-attack-timer 10)
	(set-goal under-attack-goal 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 105

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(goal gl-advanced-cavalry heavy-knights)
> 	(research-completed ri-paladin)
> 	(up-compare-goal gl-trade-unit-count-total > 25)
> 	(up-compare-goal gl-gold-income-per-minute > 500)
> 	(up-compare-goal gl-enemy-camelry-count < 7)
> 	(up-compare-goal gl-population > 182)
> 	(population-cap <= 250)
> 	(up-compare-goal gl-enable-pikemen > 0)
> =>
> 	(set-goal gl-enable-pikemen 4)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal gl-advanced-cavalry heavy-knights)
	(research-completed ri-paladin)
	(up-compare-goal gl-trade-unit-count-total > 25)
	(up-compare-goal gl-gold-income-per-minute > 500)
	(up-compare-goal gl-enemy-camelry-count < 7)
	(up-compare-goal gl-population > 182)
	(population-cap <= 250)
	(up-compare-goal gl-enable-pikemen > 0)
=>
	(set-goal gl-enable-pikemen 4)
)
```

I have read it, not run it.

---

### 106

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I have more than 1100 food
> - the goal `gl-current-age` is `gv-castle`
> - the goal `gl-my-villager-count-total` is above 90
> - `imperial-age` is open to my civilization and its requirements are met
>
> then:
>
> - take 20 from the goal `gl-food-gp-points`
>
> Already defined in my file: `gl-current-age`, `gv-castle`, `gl-my-villager-count-total`, `gl-food-gp-points`.

**Vitruvius:** ```per
(defrule
	(food-amount > 1100)
	(goal gl-current-age gv-castle)
	(up-compare-goal gl-my-villager-count-total > 90)
	(research-available imperial-age)
=>
	(up-modify-goal gl-food-gp-points c:- 20)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 107

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal g-age-status gv-feudal-age)
> 	(building-type-count-total barracks < 2)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 40)
> 	(set-strategic-number sn-wood-gatherer-percentage 50)
> 	(set-strategic-number sn-gold-gatherer-percentage 10)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `g-age-status` is `gv-feudal-age`
- I have fewer than 2 of `barracks`, those under construction included

then:

- set the strategic number `sn-food-gatherer-percentage` to 40
- set the strategic number `sn-wood-gatherer-percentage` to 50
- set the strategic number `sn-gold-gatherer-percentage` to 10
- set the strategic number `sn-stone-gatherer-percentage` to 0

`g-age-status`, `gv-feudal-age`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 108

> **They ask:** Change one thing: it should ask whether the game has lasted at least 3000 seconds (50 minutes).
>
> ```per
> (defrule
> 	(game-time >= 1500)
> =>
> 	(up-jump-rule 17)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time >= 3000)
=>
	(up-jump-rule 17)
)
```

The condition was "the game has lasted at least 1500 seconds (25 minutes)". Only its number has changed, from 1500 to 3000.

---

### 109

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-advanced-archery` is 0
> - the goal `CASTLE` is 0
> - the goal `gl-advanced-infantry` is `pikemen`
> - the constant `gv-michi-style` is 1
>
> then:
>
> - add 20 to the goal `gl-wood-gp-points`
> - add 60 to the goal `gl-gold-gp-points`
>
> Already defined in my file: `gl-advanced-archery`, `CASTLE`, `gl-advanced-infantry`, `pikemen`, `gv-michi-style`, `gl-wood-gp-points`, `gl-gold-gp-points`.

**Vitruvius:** ```per
(defrule
	(goal gl-advanced-archery 0)
	(goal CASTLE 0)
	(goal gl-advanced-infantry pikemen)
	(up-compare-const gv-michi-style == 1)
=>
	(up-modify-goal gl-wood-gp-points c:+ 20)
	(up-modify-goal gl-gold-gp-points c:+ 60)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 110

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(research-completed ri-heavy-scorpion)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 20)
> 	(set-strategic-number sn-wood-gatherer-percentage 44)
> 	(set-strategic-number sn-gold-gatherer-percentage 36)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle)
	(research-completed ri-heavy-scorpion)
=>
	(set-strategic-number sn-food-gatherer-percentage 20)
	(set-strategic-number sn-wood-gatherer-percentage 44)
	(set-strategic-number sn-gold-gatherer-percentage 36)
)
```

I have read it, not run it.

---

### 111

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I have exactly 0 of `sheep` alive
> - I have exactly 0 of `mill`, those under construction included
> - I have more than 0 finished `town-center`
> - the goal `gl-boar-hunting-stage` is above 1
> - the strategic number `sn-maximum-food-drop-distance` is below 17
>
> then:
>
> - set the strategic number `sn-maximum-food-drop-distance` to 17
>
> Already defined in my file: `sheep`, `gl-boar-hunting-stage`.

**Vitruvius:** ```per
(defrule
	(unit-type-count sheep == 0)
	(building-type-count-total mill == 0)
	(building-type-count town-center > 0)
	(up-compare-goal gl-boar-hunting-stage > 1)
	(strategic-number sn-maximum-food-drop-distance < 17)
=>
	(set-strategic-number sn-maximum-food-drop-distance 17)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 112

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock == land-map-style)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(up-compare-goal gl-current-age <= gv-castle)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 39)
> 	(set-strategic-number sn-wood-gatherer-percentage 27)
> 	(set-strategic-number sn-gold-gatherer-percentage 34)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-minimum-water-body-size-for-dock` is `land-map-style`
- the goal `gl-current-age` is at least `gv-feudal-up`
- the goal `gl-current-age` is at most `gv-castle`

then:

- set the strategic number `sn-food-gatherer-percentage` to 39
- set the strategic number `sn-wood-gatherer-percentage` to 27
- set the strategic number `sn-gold-gatherer-percentage` to 34
- set the strategic number `sn-stone-gatherer-percentage` to 0

`land-map-style`, `gl-current-age`, `gv-feudal-up`, `gv-castle`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 113

> **They ask:** Change one thing: it should ask whether I have more than 4 of `castle`, those under construction included.
>
> ```per
> (defrule
> 	(current-age == imperial-age)
> 	(building-type-count-total castle > 2)
> =>
> 	(set-strategic-number sn-maximum-town-size 30)
> 	(chat-local-to-self "Maximum town size: 30")
> 	(set-strategic-number sn-camp-max-distance 120)
> 	(chat-local-to-self "Maximum camp distance: 30")
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
	(building-type-count-total castle > 4)
=>
	(set-strategic-number sn-maximum-town-size 30)
	(chat-local-to-self "Maximum town size: 30")
	(set-strategic-number sn-camp-max-distance 120)
	(chat-local-to-self "Maximum camp distance: 30")
	(disable-self)
)
```

The condition was "I have more than 2 of `castle`, those under construction included". Only its number has changed, from 2 to 4.

---

### 114

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I am in the Imperial Age
> - `ri-guard-tower` can be researched now
>
> then:
>
> - research `ri-guard-tower`

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
	(can-research ri-guard-tower)
=>
	(research ri-guard-tower)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 115

> **They ask:** Find the mistake in this rule, please. It should ask whether the game has lasted less than what stands in the goal `gl-anti-trush-time` seconds.
>
> ```per
> (defrule
> 	(game-time g:gl-anti-trush-time)
> =>
> 	(up-jump-rule 17)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time g:< gl-anti-trush-time)`.

```per
(defrule
	(game-time g:< gl-anti-trush-time)
=>
	(up-jump-rule 17)
)
```

I have read it, not run it.

---

### 116

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `g-train-skirm` is `gv-no`
> - at least one of these:
>   - some enemy has more than 0 of `archer-line`, as far as I have seen
>   - at least one of these:
>     - some enemy has more than 0 of `cavalry-archer-line`, as far as I have seen
>     - at least one of these:
>       - some enemy has more than 0 of `longbowman-line`, as far as I have seen
>       - at least one of these:
>         - some enemy has more than 0 of `war-wagon-line`, as far as I have seen
>         - at least one of these:
>           - some enemy has more than 0 of `chu-ko-nu-line`, as far as I have seen
>           - at least one of these:
>             - some enemy has more than 0 of `plumed-archer-line`, as far as I have seen
>             - some enemy has more than 0 of `mangudai-line`, as far as I have seen
>
> then:
>
> - set the goal `g-train-skirm` to `gv-yes`
>
> Already defined in my file: `g-train-skirm`, `gv-no`, `gv-yes`.

**Vitruvius:** ```per
(defrule
	(goal g-train-skirm gv-no)
	(or
		(players-unit-type-count any-enemy archer-line > 0)
		(or
			(players-unit-type-count any-enemy cavalry-archer-line > 0)
			(or
				(players-unit-type-count any-enemy longbowman-line > 0)
				(or
					(players-unit-type-count any-enemy war-wagon-line > 0)
					(or
						(players-unit-type-count any-enemy chu-ko-nu-line > 0)
						(or
							(players-unit-type-count any-enemy plumed-archer-line > 0)
							(players-unit-type-count any-enemy mangudai-line > 0)
						)
					)
				)
			)
		)
	)
=>
	(set-goal g-train-skirm gv-yes)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 117

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(current-age == dark-age)
> 	(building-type-count-total mill > 0)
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

**Vitruvius:** When all of this is true:

- I am in the Dark Age
- I have more than 0 of `mill`, those under construction included
- I have more than 0 of `lumber-camp`, those under construction included
- at least one of these:
  - I have fewer than 15 of `farm`, those under construction included
  - exactly 0 farms have no farmer
- `farm` can be built now

then:

- build `farm`

---

### 118

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(or
> 		(and
> 			(military-population > 40)
> 			(players-military-population every-enemy < 30)
> 		)
> 		(or
> 			(and
> 				(military-population > 30)
> 				(players-military-population every-enemy < 20)
> 			)
> 			(or
> 				(and
> 					(military-population > 20)
> 					(players-military-population every-enemy < 10)
> 				)
> 				(and
> 					(military-population > 10)
> 					(players-military-population every-enemy == 0)
> 				)
> 			)
> 		)
> 	)
> =>
> 	(set-strategic-number 215 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(or
		(and
			(military-population > 40)
			(players-military-population every-enemy < 30)
		)
		(or
			(and
				(military-population > 30)
				(players-military-population every-enemy < 20)
			)
			(or
				(and
					(military-population > 20)
					(players-military-population every-enemy < 10)
				)
				(and
					(military-population > 10)
					(players-military-population every-enemy == 0)
				)
			)
		)
	)
=>
	(set-strategic-number 215 1)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 119

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `strategy-goal` is not `boom`
> - the goal `unit-goal` is `knight`
> - the nearest stone lies at most 6 tiles from a drop site
> - I have exactly 0 finished `castle`
> - I have at least `tc-level-three` of `town-center`, those under construction included
> - the goal `control-goal` is `my-unique-unit-line`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 44
> - set the strategic number `sn-wood-gatherer-percentage` to 28
> - set the strategic number `sn-gold-gatherer-percentage` to 22
> - set the strategic number `sn-stone-gatherer-percentage` to 6
>
> Already defined in my file: `strategy-goal`, `boom`, `unit-goal`, `tc-level-three`, `control-goal`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal strategy-goal != boom)
	(goal unit-goal knight)
	(dropsite-min-distance stone <= 6)
	(building-type-count castle == 0)
	(building-type-count-total town-center >= tc-level-three)
	(goal control-goal my-unique-unit-line)
=>
	(set-strategic-number sn-food-gatherer-percentage 44)
	(set-strategic-number sn-wood-gatherer-percentage 28)
	(set-strategic-number sn-gold-gatherer-percentage 22)
	(set-strategic-number sn-stone-gatherer-percentage 6)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 120

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal under-attack-goal 1)
> 	(up-compare-goal attacking-enemy-goal != closest-enemy-goal)
> 	(up-compare-goal attacking-enemy-goal != second-enemy-goal)
> =>
> 	(up-modify-goal second-enemy-goal g:= attacking-enemy-goal)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal under-attack-goal 1)
	(up-compare-goal attacking-enemy-goal != closest-enemy-goal)
	(up-compare-goal attacking-enemy-goal != second-enemy-goal)
=>
	(up-modify-goal second-enemy-goal g:= attacking-enemy-goal)
)
```

I have read it, not run it.

---

### 121

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-strategy` is `eew-strategy`
> - the goal `gl-eew-strategy-type` is -1
>
> then:
>
> - set the goal `gl-eew-strategy-type` to `boom`
>
> Already defined in my file: `gl-strategy`, `eew-strategy`, `gl-eew-strategy-type`, `boom`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy eew-strategy)
	(goal gl-eew-strategy-type -1)
=>
	(set-goal gl-eew-strategy-type boom)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 122

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(timer-triggered under-attack-timer)
> 	(town-under-attack)
> 	(or
> 		(population < 26)
> 		(not (player-in-game any-ally))
> 	)
> =>
> 	(disable-timer under-attack-timer)
> 	(enable-timer under-attack-timer 30)
> 	(set-goal under-attack-goal 1)
> )
> ```

**Vitruvius:** When all of this is true:

- the timer `under-attack-timer` has run out
- my town is under attack
- at least one of these:
  - my population is fewer than 26
  - this is not so:
    - some ally is still playing

then:

- stop the timer `under-attack-timer`
- start the timer `under-attack-timer` with 30 seconds
- set the goal `under-attack-goal` to 1

`under-attack-timer`, `under-attack-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 123

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal g-train-spear gv-yes)
> 	(can-research ri-pikeman)
> =>
> 	(research ri-pikeman)
> 	(chat-to-allies "Researching pikeman.")
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal g-train-spear gv-yes)
	(can-research ri-pikeman)
=>
	(research ri-pikeman)
	(chat-to-allies "Researching pikeman.")
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 124

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-my-villager-count-total` is below 40
> - the goal `gl-current-age` is at least `gv-feudal-up`
> - I have exactly 0 of `castle`, those under construction included
> - I have less than `castle-stone` stone
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 30
> - set the strategic number `sn-wood-gatherer-percentage` to 36
> - set the strategic number `sn-gold-gatherer-percentage` to 5
> - set the strategic number `sn-stone-gatherer-percentage` to 29
>
> Already defined in my file: `gl-my-villager-count-total`, `gl-current-age`, `gv-feudal-up`, `castle-stone`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-my-villager-count-total < 40)
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(building-type-count-total castle == 0)
	(stone-amount < castle-stone)
=>
	(set-strategic-number sn-food-gatherer-percentage 30)
	(set-strategic-number sn-wood-gatherer-percentage 36)
	(set-strategic-number sn-gold-gatherer-percentage 5)
	(set-strategic-number sn-stone-gatherer-percentage 29)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 125

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal gl-strategy fi-monk-rush)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> =>
> 	(research ri-illumination)
> )
> ```

**Vitruvius:** It gives the order without asking whether it can be obeyed. `(can-research ri-illumination)` belongs among the conditions: it asks for the price, the age and the building at once.

```per
(defrule
	(goal gl-strategy fi-monk-rush)
	(up-compare-goal gl-current-age >= gv-castle-up)
	(can-research ri-illumination)
=>
	(research ri-illumination)
)
```

I have read it, not run it.

---

### 126

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - at least one of these:
>   - I am later than the Dark Age
>   - all of these:
>     - the goal `g-age-status` is `gv-advancing-to-feudal`
>     - I have more than 1 of `barracks`, those under construction included
> - my houses have room for fewer than 10 more
> - the population limit leaves room for more than 3 more
> - `house` can be built now
>
> then:
>
> - build `house`
>
> Already defined in my file: `g-age-status`, `gv-advancing-to-feudal`.

**Vitruvius:** ```per
(defrule
	(or
		(current-age > dark-age)
		(and
			(goal g-age-status gv-advancing-to-feudal)
			(building-type-count-total barracks > 1)
		)
	)
	(housing-headroom < 10)
	(population-headroom > 3)
	(can-build house)
=>
	(build house)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 127

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(building-type-count town-center > 2)
> 	(goal gl-strategy default)
> 	(not (player-in-game any-ally))
> =>
> 	(set-goal gl-advanced-cavalry LC)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-unit-selection-block` is not 1
- the goal `gl-current-age` is at least `gv-castle-up`
- I have more than 2 finished `town-center`
- the goal `gl-strategy` is `default`
- this is not so:
  - some ally is still playing

then:

- set the goal `gl-advanced-cavalry` to `LC`

`gl-unit-selection-block`, `gl-current-age`, `gv-castle-up`, `gl-strategy`, `default`, `gl-advanced-cavalry` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 128

> **They ask:** Change one thing: it should ask whether the game has lasted less than 400 seconds (6 minutes 40).
>
> ```per
> (defrule
> 	(current-age == dark-age)
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
> 	(game-time >= 15)
> 	(game-time < 300)
> 	(taunt-detected any-human-ally 38)
> =>
> 	(chat-to-player this-any-human-ally "1")
> 	(chat-to-player my-player-number "237")
> 	(chat-local-to-self "request accepted")
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age == dark-age)
	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
	(game-time >= 15)
	(game-time < 400)
	(taunt-detected any-human-ally 38)
=>
	(chat-to-player this-any-human-ally "1")
	(chat-to-player my-player-number "237")
	(chat-local-to-self "request accepted")
	(disable-self)
)
```

The condition was "the game has lasted less than 300 seconds (5 minutes)". Only its number has changed, from 300 to 400.

---

### 129

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `g-want-next-age` is `gv-yes`
> - the strategic number `215` is above -2
> - I have at least `max-num-dark-villagers` of `villager`, those in training included
>
> then:
>
> - set the goal `g-train-villager` to `gv-no`
>
> Already defined in my file: `g-want-next-age`, `gv-yes`, `max-num-dark-villagers`, `g-train-villager`, `gv-no`.

**Vitruvius:** ```per
(defrule
	(goal g-want-next-age gv-yes)
	(strategic-number 215 > -2)
	(unit-type-count-total villager >= max-num-dark-villagers)
=>
	(set-goal g-train-villager gv-no)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 130

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(research-completed ri-elite-battle-elephant)
> 	(set-goal gl-advanced-cavalry heavy-elephants)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(up-compare-goal gl-current-age >= gv-castle-up)
	(research-completed ri-elite-battle-elephant)
=>
	(set-goal gl-advanced-cavalry heavy-elephants)
)
```

I have read it, not run it.

---

### 131

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I play `turkish`
> - I have more than 129 food
> - the goal `gl-current-age` is at least `gv-castle-up`
> - `scout-cavalry-line` can be trained now
>
> then:
>
> - train `scout-cavalry-line`
>
> Already defined in my file: `gl-current-age`, `gv-castle-up`.

**Vitruvius:** ```per
(defrule
	(civ-selected turkish)
	(food-amount > 129)
	(up-compare-goal gl-current-age >= gv-castle-up)
	(can-train scout-cavalry-line)
=>
	(train scout-cavalry-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 132

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(building-type-count-total monastery > 0)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 35)
> 	(set-strategic-number sn-wood-gatherer-percentage 33)
> 	(set-strategic-number sn-gold-gatherer-percentage 32)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is at least `gv-castle`
- I have more than 0 of `monastery`, those under construction included

then:

- set the strategic number `sn-food-gatherer-percentage` to 35
- set the strategic number `sn-wood-gatherer-percentage` to 33
- set the strategic number `sn-gold-gatherer-percentage` to 32
- switch this rule off, so that it works only once

`gl-current-age`, `gv-castle`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 133

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
> 	(population >= del-civ-pop)
> 	(or
> 		(civilian-population > 70)
> 		(game-time > 5400)
> 	)
> 	(players-unit-type-count every-enemy fire-ship-line < 12)
> 	(players-unit-type-count every-enemy galley-line < 12)
> 	(warboat-count > 40)
> 	(or
> 		(and
> 			(soldier-count > 19)
> 			(unit-type-count transport-ship < 2)
> 		)
> 		(soldier-count < 21)
> 	)
> 	(population-cap <= 250)
> =>
> 	(set-goal train-civ-goal -1)
> 	(delete-unit villager)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
	(population >= del-civ-pop)
	(or
		(civilian-population > 70)
		(game-time > 5400)
	)
	(players-unit-type-count every-enemy fire-ship-line < 12)
	(players-unit-type-count every-enemy galley-line < 12)
	(warboat-count > 40)
	(or
		(and
			(soldier-count > 19)
			(unit-type-count transport-ship < 2)
		)
		(soldier-count < 21)
	)
	(population-cap <= 250)
=>
	(set-goal train-civ-goal -1)
	(delete-unit villager)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 134

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - at least one of these:
>   - the goal `gl-trush-tower-order` is above 9
>   - the goal `gl-enemy-units-in-town` is at least 3
> - `watch-tower` can be built now
>
> then:
>
> - build `watch-tower`
>
> Already defined in my file: `gl-trush-tower-order`, `gl-enemy-units-in-town`.

**Vitruvius:** ```per
(defrule
	(or
		(up-compare-goal gl-trush-tower-order > 9)
		(up-compare-goal gl-enemy-units-in-town >= 3)
	)
	(can-build watch-tower)
=>
	(build watch-tower)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 135

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal gl-strategy-control MEN-AT-ARMS)
> 	(building-type-count-total barracks > 1)
> 	(food-amount < 350)
> 	(current-age == feudal-age)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 55)
> 	(set-strategic-number sn-wood-gatherer-percentage 30)
> 	(set-strategic-number sn-gold-gatherer-percentage 15)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(goal gl-strategy-control MEN-AT-ARMS)
	(building-type-count-total barracks > 1)
	(food-amount < 350)
	(current-age == feudal-age)
=>
	(set-strategic-number sn-food-gatherer-percentage 55)
	(set-strategic-number sn-wood-gatherer-percentage 30)
	(set-strategic-number sn-gold-gatherer-percentage 15)
)
```

I have read it, not run it.

---

### 136

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I am in the Castle Age or later
> - the game has lasted more than 1500 seconds (25 minutes)
> - at least one of these:
>   - the game has lasted more than 1800 seconds (30 minutes)
>   - the goal `TC` is 1
>
> then:
>
> - set the strategic number `sn-stone-gatherer-percentage` to 7
> - set the strategic number `sn-stone-dropsite-distance` to 3
> - switch this rule off, so that it works only once
>
> Already defined in my file: `TC`.

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(game-time > 1500)
	(or
		(game-time > 1800)
		(goal TC 1)
	)
=>
	(set-strategic-number sn-stone-gatherer-percentage 7)
	(set-strategic-number sn-stone-dropsite-distance 3)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 137

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(population >= del-civ-pop)
> 	(goal increase-town-size-goal 0)
> 	(goal save-wood-goal 0)
> 	(building-type-count-total town-center >= tc-level-four)
> 	(wood-amount > 400)
> 	(research-completed ri-capped-ram)
> 	(building-type-count-total siege-workshop < 2)
> 	(can-build siege-workshop)
> =>
> 	(build siege-workshop)
> )
> ```

**Vitruvius:** When all of this is true:

- my population is at least `del-civ-pop`
- the goal `increase-town-size-goal` is 0
- the goal `save-wood-goal` is 0
- I have at least `tc-level-four` of `town-center`, those under construction included
- I have more than 400 wood
- `ri-capped-ram` is researched
- I have fewer than 2 of `siege-workshop`, those under construction included
- `siege-workshop` can be built now

then:

- build `siege-workshop`

`del-civ-pop`, `increase-town-size-goal`, `save-wood-goal`, `tc-level-four`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 138

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(research-completed ri-hoardings)
> 	(building-type-count castle > 1)
> 	(can-research my-unique-research)
> =>
> 	(research my-unique-research)
> )
> ```

**Vitruvius:** ```per
(defrule
	(research-completed ri-hoardings)
	(building-type-count castle > 1)
	(can-research my-unique-research)
=>
	(research my-unique-research)
	(chat-local-to-self "researching")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 139

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I have more than 1 of `town-center`, those under construction included
> - the focus player has more than 8 of `monk`, as far as I have seen
>
> then:
>
> - set the goal `gl-advanced-cavalry` to `LC`
> - say "Add scouts!" to my own player
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-advanced-cavalry`, `LC`.

**Vitruvius:** ```per
(defrule
	(building-type-count-total town-center > 1)
	(players-unit-type-count focus-player monk > 8)
=>
	(set-goal gl-advanced-cavalry LC)
	(chat-to-player my-player-number "Add scouts!")
	(disable-self)
)
```

It works once and then switches itself off.

---

[Next page](rules_v1_03.md)
