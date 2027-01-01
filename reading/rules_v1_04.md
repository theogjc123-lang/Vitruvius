# For the next class: real rules of real AIs, to read, write, change and mend, page 4 of 25

### 212

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
> 	(goal attack-goal 6)
> 	(timer-triggered attack-timer)
> 	(players-unit-type-count target-player galley-line < 15)
> 	(players-unit-type-count target-player fire-ship-line < 15)
> 	(unit-type-count transport-ship > 0)
> 	(soldier-count >= 20)
> =>
> 	(set-strategic-number sn-percent-attack-soldiers 100)
> 	(attack-now)
> 	(enable-timer attack-timer 300)
> 	(set-strategic-number sn-special-attack-type2 -1)
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-minimum-water-body-size-for-dock` is `water-islands`
- the goal `attack-goal` is 6
- the timer `attack-timer` has run out
- the target player has fewer than 15 of `galley-line`, as far as I have seen
- the target player has fewer than 15 of `fire-ship-line`, as far as I have seen
- I have more than 0 of `transport-ship` alive
- I have at least 20 soldiers on land

then:

- set the strategic number `sn-percent-attack-soldiers` to 100
- attack with the soldiers at hand
- start the timer `attack-timer` with 300 seconds (5 minutes)
- set the strategic number `sn-special-attack-type2` to -1

`water-islands`, `attack-goal`, `attack-timer`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 213

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(research-completed my-unique-unit-upgrade)
> 	(unit-type-count trebuchet-set >= 4)
> 	(can-research-with-escrow my-unique-research)
> =>
> 	(release-escrow wood)
> 	(release-escrow gold)
> 	(research my-unique-research)
> )
> ```

**Vitruvius:** ```per
(defrule
	(research-completed my-unique-unit-upgrade)
	(unit-type-count trebuchet-set >= 4)
	(can-research-with-escrow my-unique-research)
=>
	(release-escrow wood)
	(release-escrow gold)
	(research my-unique-research)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 214

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-current-age` is `gv-castle`
> - the game has lasted more than 1500 seconds (25 minutes)
> - at least one of these:
>   - I have more than 2 of `town-center`, those under construction included
>   - the goal `TC` is at most 0
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 40
> - set the strategic number `sn-wood-gatherer-percentage` to 29
> - set the strategic number `sn-gold-gatherer-percentage` to 31
>
> Already defined in my file: `gl-current-age`, `gv-castle`, `TC`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-castle)
	(game-time > 1500)
	(or
		(building-type-count-total town-center > 2)
		(up-compare-goal TC <= 0)
	)
=>
	(set-strategic-number sn-food-gatherer-percentage 40)
	(set-strategic-number sn-wood-gatherer-percentage 29)
	(set-strategic-number sn-gold-gatherer-percentage 31)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 215

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(set-goal gl-strategy default)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle-up)
=>
	(set-goal gl-strategy default)
)
```

I have read it, not run it.

---

### 216

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the timer `attack-timer` has run out
> - the game has lasted less than 1500 seconds (25 minutes)
> - the goal `attack-goal` is 0
> - the goal `unit-goal` is `knight`
> - `ri-scale-barding` is researched
> - I have more than 5 of `knight-line` alive
> - my stance toward the focus player is enemy
> - the focus player is in the Feudal Age
> - the focus player has fewer than 6 of `spearman-line`, as far as I have seen
> - the focus player has fewer than 26 soldiers
>
> then:
>
> - set the goal `attack-goal` to 2
> - set the strategic number `sn-target-player-number` to what stands in the goal `closest-enemy-goal`
> - set the goal `raid-goal` to 1
> - set the goal `split-rule-goal` to 29
>
> Already defined in my file: `attack-timer`, `attack-goal`, `unit-goal`, `closest-enemy-goal`, `raid-goal`, `split-rule-goal`.

**Vitruvius:** ```per
(defrule
	(timer-triggered attack-timer)
	(game-time < 1500)
	(goal attack-goal 0)
	(goal unit-goal knight)
	(research-completed ri-scale-barding)
	(unit-type-count knight-line > 5)
	(stance-toward focus-player enemy)
	(players-current-age focus-player == feudal-age)
	(players-unit-type-count focus-player spearman-line < 6)
	(players-military-population focus-player < 26)
=>
	(set-goal attack-goal 2)
	(up-modify-sn sn-target-player-number g:= closest-enemy-goal)
	(set-goal raid-goal 1)
	(set-goal split-rule-goal 29)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 217

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(goal nr-map-goal -1)
> 	(game-time > 15)
> =>
> 	(set-goal strategy-goal flush)
> 	(set-goal unit-goal archer)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `nr-map-goal` is -1
- the game has lasted more than 15 seconds

then:

- set the goal `strategy-goal` to `flush`
- set the goal `unit-goal` to `archer`
- switch this rule off, so that it works only once

`nr-map-goal`, `strategy-goal`, `flush`, `unit-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 218

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal g-age-status gv-castle-age)
> 	(wood-amount > 200)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 55)
> 	(set-strategic-number sn-wood-gatherer-percentage 20)
> 	(set-strategic-number sn-gold-gatherer-percentage 20)
> 	(set-strategic-number sn-stone-gatherer-percentage 5)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal g-age-status gv-castle-age)
	(wood-amount > 200)
=>
	(set-strategic-number sn-food-gatherer-percentage 55)
	(set-strategic-number sn-wood-gatherer-percentage 20)
	(set-strategic-number sn-gold-gatherer-percentage 20)
	(set-strategic-number sn-stone-gatherer-percentage 5)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 219

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - `fire-ship-line` is open to my civilization and its requirements are met
> - the goal `gl-fire-ship-count-total` is below 7
>
> then:
>
> - skip the next rule of the file
>
> Already defined in my file: `gl-fire-ship-count-total`.

**Vitruvius:** ```per
(defrule
	(unit-available fire-ship-line)
	(up-compare-goal gl-fire-ship-count-total < 7)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 220

> **They ask:** Find the mistake in this rule, please. It should ask whether I have more than 150 food.
>
> ```per
> (defrule
> 	(food-amount 150)
> 	(or
> 		(gold-amount < 50)
> 		(food-amount > 300)
> 	)
> 	(unit-type-count villager > thirty-percent-pop)
> 	(goal unit-goal eagle-warrior)
> 	(goal enemy-goal eagle-warrior)
> 	(building-type-count-total castle == 0)
> =>
> 	(set-goal control-goal militiaman-line)
> 	(disable-self)
> )
> ```

**Vitruvius:** `food-amount` lacks its comparison. It has to say how it compares: `(food-amount > 150)`.

```per
(defrule
	(food-amount > 150)
	(or
		(gold-amount < 50)
		(food-amount > 300)
	)
	(unit-type-count villager > thirty-percent-pop)
	(goal unit-goal eagle-warrior)
	(goal enemy-goal eagle-warrior)
	(building-type-count-total castle == 0)
=>
	(set-goal control-goal militiaman-line)
	(disable-self)
)
```

I have read it, not run it.

---

### 221

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - always
>
> then:
>
> - set the strategic number `sn-camp-max-distance` to 8
> - set the strategic number `sn-initial-exploration-required` to 0
> - set the strategic number `sn-food-dropsite-distance` to -1
> - set the strategic number `sn-wood-dropsite-distance` to -1
> - set the strategic number `sn-stone-dropsite-distance` to 100
> - set the strategic number `sn-gold-dropsite-distance` to 35
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(true)
=>
	(set-strategic-number sn-camp-max-distance 8)
	(set-strategic-number sn-initial-exploration-required 0)
	(set-strategic-number sn-food-dropsite-distance -1)
	(set-strategic-number sn-wood-dropsite-distance -1)
	(set-strategic-number sn-stone-dropsite-distance 100)
	(set-strategic-number sn-gold-dropsite-distance 35)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 222

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(game-time > 15)
> 	(game-time < 60)
> 	(goal nr-map-goal -1)
> 	(building-type-count castle == 0)
> =>
> 	(set-goal unit-goal knight)
> 	(set-goal strategy-goal rush)
> 	(set-goal control-goal 0)
> 	(set-goal ranged-unit-type-goal 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted more than 15 seconds
- the game has lasted less than 60 seconds (1 minute)
- the goal `nr-map-goal` is -1
- I have exactly 0 finished `castle`

then:

- set the goal `unit-goal` to `knight`
- set the goal `strategy-goal` to `rush`
- set the goal `control-goal` to 0
- set the goal `ranged-unit-type-goal` to 0
- switch this rule off, so that it works only once

`nr-map-goal`, `unit-goal`, `strategy-goal`, `rush`, `control-goal`, `ranged-unit-type-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 223

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-DRUSH` is `NO`
> - I am later than the Dark Age
> - the goal `gl-eternal-drush` is not `YES`
> - the goal `gl-strategy` is not `eternal-drush`
>
> then:
>
> - skip the next 31 rules of the file
>
> Already defined in my file: `gl-DRUSH`, `NO`, `gl-eternal-drush`, `YES`, `gl-strategy`, `eternal-drush`.

**Vitruvius:** ```per
(defrule
	(goal gl-DRUSH NO)
	(current-age > dark-age)
	(up-compare-goal gl-eternal-drush != YES)
	(up-compare-goal gl-strategy != eternal-drush)
=>
	(up-jump-rule 31)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 224

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-feudal-up`
> - the goal `SLING` is 3
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 27
> - set the strategic number `sn-wood-gatherer-percentage` to 37
> - set the strategic number `sn-gold-gatherer-percentage` to 3
> - set the strategic number `sn-stone-gatherer-percentage` to 33
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`, `SLING`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(goal SLING 3)
=>
	(set-strategic-number sn-food-gatherer-percentage 27)
	(set-strategic-number sn-wood-gatherer-percentage 37)
	(set-strategic-number sn-gold-gatherer-percentage 3)
	(set-strategic-number sn-stone-gatherer-percentage 33)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 225

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(or
> 		(or
> 			(goal under-attack-goal 1)
> 			(or
> 				(up-compare-goal patrol-goal >= 0)
> 				(up-compare-goal duc-control-goal > 0)
> 			)
> 		)
> 		(or
> 			(and
> 				(strategic-number sn-max-town-size >= 40)
> 				(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> 			)
> 			(strategic-number sn-number-attack-groups > 0)
> 		)
> 	)
> 	(building-type-count-total town-center > 0)
> =>
> 	(set-goal hostilities-goal 1)
> )
> ```

**Vitruvius:** `sn-max-town-size` is not a strategic number. It is called `sn-maximum-town-size`.

```per
(defrule
	(or
		(or
			(goal under-attack-goal 1)
			(or
				(up-compare-goal patrol-goal >= 0)
				(up-compare-goal duc-control-goal > 0)
			)
		)
		(or
			(and
				(strategic-number sn-maximum-town-size >= 40)
				(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
			)
			(strategic-number sn-number-attack-groups > 0)
		)
	)
	(building-type-count-total town-center > 0)
=>
	(set-goal hostilities-goal 1)
)
```

I have read it, not run it.

---

### 226

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-castle-up`
>
> then:
>
> - set the goal `gl-strategy` to `default`
> - set the strategic number `sn-enable-training-queue` to 0
>
> Already defined in my file: `gl-current-age`, `gv-castle-up`, `gl-strategy`, `default`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle-up)
=>
	(set-goal gl-strategy default)
	(set-strategic-number sn-enable-training-queue 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 227

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(building-type-count town-center > 0)
> 	(building-type-count-total blacksmith > 0)
> 	(dropsite-min-distance deer-hunting > 8)
> 	(dropsite-min-distance deer-hunting < 38)
> 	(can-build mill)
> 	(building-type-count-total mill == 3)
> =>
> 	(set-strategic-number sn-preferred-mill-placement 1)
> 	(set-strategic-number sn-dropsite-separation-distance 10)
> 	(set-strategic-number sn-mill-max-distance 29)
> 	(build mill)
> )
> ```

**Vitruvius:** When all of this is true:

- I have more than 0 finished `town-center`
- I have more than 0 of `blacksmith`, those under construction included
- the nearest deer-hunting lies more than 8 tiles from a drop site
- the nearest deer-hunting lies less than 38 tiles from a drop site
- `mill` can be built now
- I have exactly 3 of `mill`, those under construction included

then:

- set the strategic number `sn-preferred-mill-placement` to 1
- set the strategic number `sn-dropsite-separation-distance` to 10
- set the strategic number `sn-mill-max-distance` to 29
- build `mill`

---

### 228

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(civ-selected turkish)
> 	(can-research my-unique-research)
> =>
> 	(research my-unique-research)
> )
> ```

**Vitruvius:** ```per
(defrule
	(civ-selected turkish)
	(can-research my-unique-research)
=>
	(research my-unique-research)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 229

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-current-age` is at least `gv-castle-up`
>
> then:
>
> - set the goal `gl-advanced-cavalry` to `indian-camels`
>
> Already defined in my file: `gl-unit-selection-block`, `gl-current-age`, `gv-castle-up`, `gl-advanced-cavalry`, `indian-camels`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(up-compare-goal gl-current-age >= gv-castle-up)
=>
	(set-goal gl-advanced-cavalry indian-camels)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 230

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(current-age == feudal-age)
> 	(building-type-count-total blacksmith > 0)
> 	(building-type-count farm > 19)
> 	(building-type-count-total mill < 2)
> 	(can-build mill)
> =>
> 	(build mill)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(current-age == feudal-age)
	(building-type-count-total blacksmith > 0)
	(building-type-count farm > 19)
	(building-type-count-total mill < 2)
	(can-build mill)
=>
	(build mill)
)
```

I have read it, not run it.

---

### 231

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the game has lasted more than 900 seconds (15 minutes)
> - I have more than 10 of `farm`, those under construction included
> - the strategic number `sn-maximum-food-drop-distance` is at least 0
> - the strategic number `sn-maximum-food-drop-distance` is below 14
>
> then:
>
> - set the strategic number `sn-maximum-food-drop-distance` to 14

**Vitruvius:** ```per
(defrule
	(game-time > 900)
	(building-type-count-total farm > 10)
	(strategic-number sn-maximum-food-drop-distance >= 0)
	(strategic-number sn-maximum-food-drop-distance < 14)
=>
	(set-strategic-number sn-maximum-food-drop-distance 14)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 232

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(not (research-completed ri-loom))
> =>
> 	(up-jump-rule 2)
> )
> ```

**Vitruvius:** When all of this is true:

- this is not so:
  - `ri-loom` is researched

then:

- skip the next 2 rules of the file

---

### 233

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal gl-strategy grush)
> 	(building-type-count-total mill == 0)
> 	(building-type-count-total lumber-camp > 0)
> 	(unit-type-count-total fishing-ship > 2)
> 	(goal gl-current-age gv-dark-up)
> =>
> 	(set-goal gl-normal-milling 3)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-strategy grush)
	(building-type-count-total mill == 0)
	(building-type-count-total lumber-camp > 0)
	(unit-type-count-total fishing-ship > 2)
	(goal gl-current-age gv-dark-up)
=>
	(set-goal gl-normal-milling 3)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 234

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - always
>
> then:
>
> - set the strategic number `sn-camp-max-distance` to 8
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(true)
=>
	(set-strategic-number sn-camp-max-distance 8)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 235

> **They ask:** Find the mistake in this rule, please. It should ask whether I have more than 1 of `lumber-camp`, those under construction included.
>
> ```per
> (defrule
> 	(building-type-count-total lumber-camp 1)
> 	(building-type-count-total mining-camp == 0)
> 	(dropsite-min-distance gold > 3)
> 	(dropsite-min-distance gold < 12)
> =>
> 	(set-strategic-number sn-camp-max-distance 12)
> 	(set-strategic-number sn-wood-dropsite-distance 4)
> 	(disable-self)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total lumber-camp > 1)`.

```per
(defrule
	(building-type-count-total lumber-camp > 1)
	(building-type-count-total mining-camp == 0)
	(dropsite-min-distance gold > 3)
	(dropsite-min-distance gold < 12)
=>
	(set-strategic-number sn-camp-max-distance 12)
	(set-strategic-number sn-wood-dropsite-distance 4)
	(disable-self)
)
```

I have read it, not run it.

---

### 236

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - `ri-light-cavalry` is researched
> - I have more than 5 of `scout-cavalry-line`, those in training included
> - at least one of these:
>   - `ri-bloodlines` can be researched now
>   - `ri-husbandry` can be researched now
>
> then:
>
> - research `ri-bloodlines`
> - research `ri-husbandry`

**Vitruvius:** ```per
(defrule
	(research-completed ri-light-cavalry)
	(unit-type-count-total scout-cavalry-line > 5)
	(or
		(can-research ri-bloodlines)
		(can-research ri-husbandry)
	)
=>
	(research ri-bloodlines)
	(research ri-husbandry)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 237

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(civ-selected mongol)
> 	(can-research ri-nomads)
> =>
> 	(research ri-nomads)
> )
> ```

**Vitruvius:** When all of this is true:

- I play `mongol`
- `ri-nomads` can be researched now

then:

- research `ri-nomads`

---

### 238

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal train-civ-goal 1)
> 	(current-age >= castle-age)
> 	(civilian-population < max-civ)
> 	(or
> 		(population < max-civ-pop)
> 		(game-time < 1800)
> 	)
> 	(can-train villager)
> =>
> 	(train villager)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal train-civ-goal 1)
	(current-age >= castle-age)
	(civilian-population < max-civ)
	(or
		(population < max-civ-pop)
		(game-time < 1800)
	)
	(can-train villager)
=>
	(train villager)
	(chat-local-to-self "training")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 239

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-gathering-inside` is `ALL`
> - the goal `gl-target-navy-count` is at most 0
>
> then:
>
> - set the goal `gl-gathering-inside` to `LAND-ARMY`
> - skip the next rule of the file
>
> Already defined in my file: `gl-gathering-inside`, `ALL`, `gl-target-navy-count`, `LAND-ARMY`.

**Vitruvius:** ```per
(defrule
	(goal gl-gathering-inside ALL)
	(up-compare-goal gl-target-navy-count <= 0)
=>
	(set-goal gl-gathering-inside LAND-ARMY)
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 240

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(or
> 		(research-completed ri-bow-saw)
> 		(or
> 			(civ-selected viking)
> 			(unit-type-count galley-line > 4)
> 		)
> 	)
> 	(can-research-with-escrow ri-war-galley)
> =>
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(research ri-war-galley)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(or
		(research-completed ri-bow-saw)
		(or
			(civ-selected viking)
			(unit-type-count galley-line > 4)
		)
	)
	(can-research-with-escrow ri-war-galley)
=>
	(release-escrow food)
	(release-escrow gold)
	(research ri-war-galley)
)
```

I have read it, not run it.

---

### 241

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `RAM` is 1
> - the strategic number `sn-wood-gatherer-percentage` is not 30
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 25
> - set the strategic number `sn-wood-gatherer-percentage` to 30
> - set the strategic number `sn-gold-gatherer-percentage` to 25
> - set the strategic number `sn-stone-gatherer-percentage` to 20
>
> Already defined in my file: `RAM`.

**Vitruvius:** ```per
(defrule
	(goal RAM 1)
	(strategic-number sn-wood-gatherer-percentage != 30)
=>
	(set-strategic-number sn-food-gatherer-percentage 25)
	(set-strategic-number sn-wood-gatherer-percentage 30)
	(set-strategic-number sn-gold-gatherer-percentage 25)
	(set-strategic-number sn-stone-gatherer-percentage 20)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 242

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(civ-selected korean)
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(game-time > 3000)
> 	(goal gl-strategy default)
> 	(or
> 		(dropsite-min-distance gold == -1)
> 		(dropsite-min-distance gold > 35)
> 	)
> 	(goal gl-trade-unit-count-total 0)
> =>
> 	(up-modify-goal gl-food-gp-points c:+ 70)
> )
> ```

**Vitruvius:** When all of this is true:

- I play `korean`
- the goal `gl-current-age` is at least `gv-castle`
- the game has lasted more than 3000 seconds (50 minutes)
- the goal `gl-strategy` is `default`
- at least one of these:
  - the nearest gold lies exactly -1 tiles from a drop site
  - the nearest gold lies more than 35 tiles from a drop site
- the goal `gl-trade-unit-count-total` is 0

then:

- add 70 to the goal `gl-food-gp-points`

`gl-current-age`, `gv-castle`, `gl-strategy`, `default`, `gl-trade-unit-count-total`, `gl-food-gp-points`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 243

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal combi 1)
> 	(goal university-techs 1)
> 	(building-type-count-total guard-tower > 1)
> 	(can-research-with-escrow ri-keep)
> =>
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(release-escrow stone)
> 	(research ri-keep)
> 	(chat-local-to-self "research keep")
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal combi 1)
	(goal university-techs 1)
	(building-type-count-total guard-tower > 1)
	(can-research-with-escrow ri-keep)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-keep)
	(chat-local-to-self "research keep")
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 244

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-current-age` is at least `gv-castle-up`
>
> then:
>
> - set the goal `gl-advanced-cavalry` to `indian-camels`
> - set the goal `gl-advanced-archery` to `heavy-cannoneers`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-unit-selection-block`, `gl-current-age`, `gv-castle-up`, `gl-advanced-cavalry`, `indian-camels`, `gl-advanced-archery`, `heavy-cannoneers`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(up-compare-goal gl-current-age >= gv-castle-up)
=>
	(set-goal gl-advanced-cavalry indian-camels)
	(set-goal gl-advanced-archery heavy-cannoneers)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 245

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal gl-strategy-control HUSKS-PIKS)
> 	(or
> 		(can-research-with-escrow ri-pikeman)
> 		(can-research-with-escrow ri-halberdier)
> 	)
> =>
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(research ri-pikeman)
> 	(research ri-halberdier)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal gl-strategy-control HUSKS-PIKS)
	(or
		(can-research-with-escrow ri-pikeman)
		(can-research-with-escrow ri-halberdier)
	)
=>
	(release-escrow food)
	(release-escrow gold)
	(research ri-pikeman)
	(research ri-halberdier)
)
```

I have read it, not run it.

---

### 246

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `enemy-goal` is `eagle-warrior`
> - I have more than `fifty-percent-pop` of `villager` alive
> - none of these:
>   - the goal `unit-goal` is `militiaman-line`
>   - the goal `control-goal` is `militiaman-line`
>
> then:
>
> - set the goal `unit-goal` to `militiaman-line`
> - set the goal `control-goal` to `my-unique-unit-line`
> - set the goal `uu-up-goal` to 1
> - switch this rule off, so that it works only once
>
> Already defined in my file: `enemy-goal`, `fifty-percent-pop`, `unit-goal`, `control-goal`, `uu-up-goal`.

**Vitruvius:** ```per
(defrule
	(goal enemy-goal eagle-warrior)
	(unit-type-count villager > fifty-percent-pop)
	(nor
		(goal unit-goal militiaman-line)
		(goal control-goal militiaman-line)
	)
=>
	(set-goal unit-goal militiaman-line)
	(set-goal control-goal my-unique-unit-line)
	(set-goal uu-up-goal 1)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 247

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(current-age == imperial-age)
> 	(can-research ri-keep)
> =>
> 	(research ri-keep)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Imperial Age
- `ri-keep` can be researched now

then:

- research `ri-keep`

---

### 248

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal gl-strategy fi-monk-rush)
> 	(current-age == imperial-age)
> 	(up-compare-goal gl-eagle-warrior-count-total > 9)
> 	(can-research-with-escrow ri-elite-eagle-warrior)
> =>
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(research ri-elite-eagle-warrior)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-strategy fi-monk-rush)
	(current-age == imperial-age)
	(up-compare-goal gl-eagle-warrior-count-total > 9)
	(can-research-with-escrow ri-elite-eagle-warrior)
=>
	(release-escrow food)
	(release-escrow gold)
	(research ri-elite-eagle-warrior)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 249

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `strategy-goal` is `flush`
>
> then:
>
> - set the goal `unit-goal` to `scout-cavalry`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `strategy-goal`, `flush`, `unit-goal`.

**Vitruvius:** ```per
(defrule
	(goal strategy-goal flush)
=>
	(set-goal unit-goal scout-cavalry)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 250

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(current-age == castle-age)
> 	(gold-amount >= 500)
> 	(food-amount <= 100)
> 	(can-buy-commodity food)
> =>
> 	(chat-local-to-self "Food panic")
> 	(buy-commodity food)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(current-age == castle-age)
	(gold-amount >= 500)
	(food-amount <= 100)
	(can-buy-commodity food)
=>
	(chat-local-to-self "Food panic")
	(buy-commodity food)
)
```

I have read it, not run it.

---

### 251

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the game has lasted more than 240 seconds (4 minutes)
> - I have more than 2 finished `castle`
> - at least one of these:
>   - the goal `gl-enemy-infantry-count` is above 8
>   - at least one of these:
>     - the goal `gl-enemy-eagle-count` is above 8
>     - the goal `gl-enemy-huskarl-count` is above 8
>
> then:
>
> - set the goal `gl-strategy` to `dm-UU`
>
> Already defined in my file: `gl-enemy-infantry-count`, `gl-enemy-eagle-count`, `gl-enemy-huskarl-count`, `gl-strategy`, `dm-UU`.

**Vitruvius:** ```per
(defrule
	(game-time > 240)
	(building-type-count castle > 2)
	(or
		(up-compare-goal gl-enemy-infantry-count > 8)
		(or
			(up-compare-goal gl-enemy-eagle-count > 8)
			(up-compare-goal gl-enemy-huskarl-count > 8)
		)
	)
=>
	(set-goal gl-strategy dm-UU)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 252

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(research-completed my-unique-unit-upgrade)
> =>
> 	(set-goal unit-goal gunpowder-class)
> 	(set-goal control-goal my-unique-unit-line)
> 	(set-goal ranged-unit-type-goal 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- `my-unique-unit-upgrade` is researched

then:

- set the goal `unit-goal` to `gunpowder-class`
- set the goal `control-goal` to `my-unique-unit-line`
- set the goal `ranged-unit-type-goal` to 0
- switch this rule off, so that it works only once

`my-unique-unit-upgrade`, `unit-goal`, `gunpowder-class`, `control-goal`, `ranged-unit-type-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 253

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(current-age >= feudal-age)
> 	(building-type-count-total blacksmith > 0)
> 	(or
> 		(building-type-count-total archery-range > 0)
> 		(building-type-count-total market > 0)
> 	)
> 	(resource-found stone)
> 	(building-type-count mining-camp < 4)
> 	(dropsite-min-distance stone > 5)
> 	(dropsite-min-distance stone < 255)
> 	(can-build mining-camp)
> =>
> 	(build mining-camp)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(building-type-count-total blacksmith > 0)
	(or
		(building-type-count-total archery-range > 0)
		(building-type-count-total market > 0)
	)
	(resource-found stone)
	(building-type-count mining-camp < 4)
	(dropsite-min-distance stone > 5)
	(dropsite-min-distance stone < 255)
	(can-build mining-camp)
=>
	(build mining-camp)
	(chat-local-to-self "building")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 254

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-current-age` is `gv-feudal-up`
> - I am in the Castle Age
>
> then:
>
> - set the goal `gl-current-age` to `gv-castle`
> - set the goal `gl-direction-switch` to -1
> - set the goal `gl-current-age-time-for-farms` to 0
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`, `gv-castle`, `gl-direction-switch`, `gl-current-age-time-for-farms`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-feudal-up)
	(current-age == castle-age)
=>
	(set-goal gl-current-age gv-castle)
	(set-goal gl-direction-switch -1)
	(set-goal gl-current-age-time-for-farms 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 255

> **They ask:** My AI script will not load since I added this rule. It should ask whether the game has lasted more than 900 seconds (15 minutes).
>
> ```per
> (defrule
> 	(or
> 		(game-time 900)
> 		(and
> 			(current-age >= castle-age)
> 			(current-age-time > 150)
> 		)
> 	)
> 	(up-compare-goal gl-TC-garrisoning <= 0)
> =>
> 	(up-jump-rule 6)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 900)`.

```per
(defrule
	(or
		(game-time > 900)
		(and
			(current-age >= castle-age)
			(current-age-time > 150)
		)
	)
	(up-compare-goal gl-TC-garrisoning <= 0)
=>
	(up-jump-rule 6)
)
```

I have read it, not run it.

---

### 256

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-eagles` is `heavy-eagles`
> - I have more than 2 of `barracks`, those under construction included
> - I have more than 2 of `spearman-line`, those in training included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 43
> - set the strategic number `sn-wood-gatherer-percentage` to 28
> - set the strategic number `sn-gold-gatherer-percentage` to 26
> - set the strategic number `sn-stone-gatherer-percentage` to 3
>
> Already defined in my file: `gl-eagles`, `heavy-eagles`.

**Vitruvius:** ```per
(defrule
	(goal gl-eagles heavy-eagles)
	(building-type-count-total barracks > 2)
	(unit-type-count-total spearman-line > 2)
=>
	(set-strategic-number sn-food-gatherer-percentage 43)
	(set-strategic-number sn-wood-gatherer-percentage 28)
	(set-strategic-number sn-gold-gatherer-percentage 26)
	(set-strategic-number sn-stone-gatherer-percentage 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 257

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(civ-selected turkish)
> =>
> 	(up-modify-sn sn-food-gatherer-percentage c:+ 2)
> 	(up-modify-sn sn-wood-gatherer-percentage c:+ 1)
> 	(up-modify-sn sn-gold-gatherer-percentage c:- 3)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is at least `gv-feudal-up`
- I play `turkish`

then:

- add 2 to the strategic number `sn-food-gatherer-percentage`
- add 1 to the strategic number `sn-wood-gatherer-percentage`
- take 3 from the strategic number `sn-gold-gatherer-percentage`

`gl-current-age`, `gv-feudal-up`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 258

> **They ask:** Change one thing: it should ask whether I have more than 2100 food.
>
> ```per
> (defrule
> 	(goal gl-fixed-eco-balancing NO)
> 	(wood-amount < 600)
> 	(food-amount > 2000)
> =>
> 	(up-modify-goal gl-wood-gp-points c:+ 22)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-fixed-eco-balancing NO)
	(wood-amount < 600)
	(food-amount > 2100)
=>
	(up-modify-goal gl-wood-gp-points c:+ 22)
)
```

The condition was "I have more than 2000 food". Only its number has changed, from 2000 to 2100.

---

### 259

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game has lasted more than 1800 seconds (30 minutes)
> - I have more than 1200 food
> - I have less than 250 wood
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 44
> - set the strategic number `sn-wood-gatherer-percentage` to 34
> - set the strategic number `sn-gold-gatherer-percentage` to 18
> - set the strategic number `sn-stone-gatherer-percentage` to 4

**Vitruvius:** ```per
(defrule
	(game-time > 1800)
	(food-amount > 1200)
	(wood-amount < 250)
=>
	(set-strategic-number sn-food-gatherer-percentage 44)
	(set-strategic-number sn-wood-gatherer-percentage 34)
	(set-strategic-number sn-gold-gatherer-percentage 18)
	(set-strategic-number sn-stone-gatherer-percentage 4)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 260

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I have more than 2 of `town-center`, those under construction included.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(or
> 		(civ-selected teutonic)
> 		(and
> 			(civ-selected celtic)
> 			(building-type-count-total town-center 2)
> 		)
> 	)
> =>
> 	(up-modify-sn sn-food-gatherer-percentage c:+ 3)
> 	(up-modify-sn sn-wood-gatherer-percentage c:- 3)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total town-center > 2)`.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(or
		(civ-selected teutonic)
		(and
			(civ-selected celtic)
			(building-type-count-total town-center > 2)
		)
	)
=>
	(up-modify-sn sn-food-gatherer-percentage c:+ 3)
	(up-modify-sn sn-wood-gatherer-percentage c:- 3)
)
```

I have read it, not run it.

---

### 261

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - at least one of these:
>   - the goal `SLING` is 0
>   - the strategic number `sn-minimum-water-body-size-for-dock` is `mixed-map-style`
> - the goal `POSITION` is `POCKET`
> - the goal `gl-current-age` is `gv-feudal-up`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 41
> - set the strategic number `sn-wood-gatherer-percentage` to 54
> - set the strategic number `sn-gold-gatherer-percentage` to 5
>
> Already defined in my file: `SLING`, `mixed-map-style`, `POSITION`, `POCKET`, `gl-current-age`, `gv-feudal-up`.

**Vitruvius:** ```per
(defrule
	(or
		(goal SLING 0)
		(strategic-number sn-minimum-water-body-size-for-dock == mixed-map-style)
	)
	(goal POSITION POCKET)
	(goal gl-current-age gv-feudal-up)
=>
	(set-strategic-number sn-food-gatherer-percentage 41)
	(set-strategic-number sn-wood-gatherer-percentage 54)
	(set-strategic-number sn-gold-gatherer-percentage 5)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 262

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 32)
> 	(set-strategic-number sn-wood-gatherer-percentage 50)
> 	(set-strategic-number sn-gold-gatherer-percentage 18)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is at least `gv-feudal-up`

then:

- set the strategic number `sn-food-gatherer-percentage` to 32
- set the strategic number `sn-wood-gatherer-percentage` to 50
- set the strategic number `sn-gold-gatherer-percentage` to 18
- switch this rule off, so that it works only once

`gl-current-age`, `gv-feudal-up`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 263

> **They ask:** Change one thing: it should ask whether the game has lasted at least 1900 seconds (31 minutes 40).
>
> ```per
> (defrule
> 	(game-time >= 1800)
> 	(strategic-number sn-target-player-number g:== second-enemy-goal)
> 	(players-population target-player > eighty-five-percent-pop)
> 	(population < eighty-five-percent-pop)
> 	(goal team-coordination-goal 1)
> 	(players-population any-enemy < 30)
> =>
> 	(up-modify-sn sn-target-player-number g:= closest-enemy-goal)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time >= 1900)
	(strategic-number sn-target-player-number g:== second-enemy-goal)
	(players-population target-player > eighty-five-percent-pop)
	(population < eighty-five-percent-pop)
	(goal team-coordination-goal 1)
	(players-population any-enemy < 30)
=>
	(up-modify-sn sn-target-player-number g:= closest-enemy-goal)
)
```

The condition was "the game has lasted at least 1800 seconds (30 minutes)". Only its number has changed, from 1800 to 1900.

---

### 264

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-strategy` is `flush`
> - the goal `gl-current-age` is `gv-feudal`
> - I have more than 1 of `archery-range`, those under construction included
> - the goal `gl-feudal-archery` is `pure-archers`
> - I play `turkish`
>
> then:
>
> - add 1 to the strategic number `sn-food-gatherer-percentage`
> - add 2 to the strategic number `sn-wood-gatherer-percentage`
> - take 3 from the strategic number `sn-gold-gatherer-percentage`
>
> Already defined in my file: `gl-strategy`, `flush`, `gl-current-age`, `gv-feudal`, `gl-feudal-archery`, `pure-archers`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy flush)
	(goal gl-current-age gv-feudal)
	(building-type-count-total archery-range > 1)
	(goal gl-feudal-archery pure-archers)
	(civ-selected turkish)
=>
	(up-modify-sn sn-food-gatherer-percentage c:+ 1)
	(up-modify-sn sn-wood-gatherer-percentage c:+ 2)
	(up-modify-sn sn-gold-gatherer-percentage c:- 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 265

> **They ask:** My AI script will not load since I added this rule. It should ask whether I have more than `fourty-percent-pop` of `villager`, those in training included.
>
> ```per
> (defrule
> 	(unit-type-count-total villager fourty-percent-pop)
> =>
> 	(set-goal train-civ-goal -1)
> )
> ```

**Vitruvius:** `unit-type-count-total` lacks its comparison. It has to say how it compares: `(unit-type-count-total villager > fourty-percent-pop)`.

```per
(defrule
	(unit-type-count-total villager > fourty-percent-pop)
=>
	(set-goal train-civ-goal -1)
)
```

I have read it, not run it.

---

### 266

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - at least one of these:
>   - all of these:
>     - I am in the Dark Age
>     - I have fewer than 33 of `villager` alive
>   - I am in the Feudal Age
> - the goal `unit-goal` is not `wonder`
> - I have fewer than 35 of `villager` alive
> - the goal `strategy-goal` is `fast-imp`
> - the goal `train-civ-goal` is 1
> - `villager` can be trained now
>
> then:
>
> - train `villager`
>
> Already defined in my file: `unit-goal`, `strategy-goal`, `fast-imp`, `train-civ-goal`.

**Vitruvius:** ```per
(defrule
	(or
		(and
			(current-age == dark-age)
			(unit-type-count villager < 33)
		)
		(current-age == feudal-age)
	)
	(up-compare-goal unit-goal != wonder)
	(unit-type-count villager < 35)
	(goal strategy-goal fast-imp)
	(goal train-civ-goal 1)
	(can-train villager)
=>
	(train villager)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 267

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(unit-type-count-total villager == 0)
> 	(or
> 		(and
> 			(food-amount < 50)
> 			(not (player-in-game any-ally))
> 		)
> 		(building-type-count town-center == 0)
> 	)
> 	(military-population == 0)
> 	(building-type-count market == 0)
> 	(building-type-count monastery == 0)
> =>
> 	(resign)
> )
> ```

**Vitruvius:** When all of this is true:

- I have exactly 0 of `villager`, those in training included
- at least one of these:
  - all of these:
    - I have less than 50 food
    - this is not so:
      - some ally is still playing
  - I have exactly 0 finished `town-center`
- I have exactly 0 military units
- I have exactly 0 finished `market`
- I have exactly 0 finished `monastery`

then:

- resign

---

### 268

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(can-sell-commodity stone)
> 	(commodity-selling-price stone > 70)
> =>
> 	(sell-commodity stone)
> 	(sell-commodity stone)
> 	(sell-commodity stone)
> 	(sell-commodity stone)
> 	(sell-commodity stone)
> 	(sell-commodity stone)
> 	(sell-commodity stone)
> 	(sell-commodity stone)
> 	(sell-commodity stone)
> 	(sell-commodity stone)
> 	(sell-commodity stone)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(can-sell-commodity stone)
	(commodity-selling-price stone > 70)
=>
	(sell-commodity stone)
	(sell-commodity stone)
	(sell-commodity stone)
	(sell-commodity stone)
	(sell-commodity stone)
	(sell-commodity stone)
	(sell-commodity stone)
	(sell-commodity stone)
	(sell-commodity stone)
	(sell-commodity stone)
	(sell-commodity stone)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 269

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I am later than the Dark Age
> - this is not so:
>   - `ri-man-at-arms` is open to my civilization and its requirements are met
> - `militiaman-line` can be trained now
>
> then:
>
> - train `militiaman-line`

**Vitruvius:** ```per
(defrule
	(current-age > dark-age)
	(not (research-available ri-man-at-arms))
	(can-train militiaman-line)
=>
	(train militiaman-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 270

> **They ask:** Find the mistake in this rule, please. It should ask whether I have fewer than 1 of `barracks`, those under construction included.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> 	(building-type-count-total barracks 1)
> 	(building-type-count town-center > 0)
> 	(or
> 		(goal unit-goal monk)
> 		(map-type gold-rush)
> 	)
> 	(or
> 		(goal anti-monk-threat-goal 1)
> 		(building-type-count town-center >= tc-level-three)
> 	)
> 	(wood-amount >= 175)
> =>
> 	(set-goal increase-town-size-goal barracks)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total barracks < 1)`.

```per
(defrule
	(goal increase-town-size-goal 0)
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(building-type-count-total barracks < 1)
	(building-type-count town-center > 0)
	(or
		(goal unit-goal monk)
		(map-type gold-rush)
	)
	(or
		(goal anti-monk-threat-goal 1)
		(building-type-count town-center >= tc-level-three)
	)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal barracks)
	(enable-timer increase-town-size-timer 3)
)
```

I have read it, not run it.

---

### 271

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the map is `migration`
> - the game has lasted less than 2100 seconds (35 minutes)
> - the goal `gl-super-pocket` is `YES`
>
> then:
>
> - skip the next 2 rules of the file
>
> Already defined in my file: `gl-super-pocket`, `YES`.

**Vitruvius:** ```per
(defrule
	(map-type migration)
	(game-time < 2100)
	(goal gl-super-pocket YES)
=>
	(up-jump-rule 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 272

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(current-age == castle-age)
> 	(up-compare-goal gl-my-villager-count-total > 65)
> 	(building-type-count-total siege-workshop > 0)
> 	(building-type-count-total town-center > 2)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 43)
> 	(set-strategic-number sn-wood-gatherer-percentage 34)
> 	(set-strategic-number sn-gold-gatherer-percentage 23)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Castle Age
- the goal `gl-my-villager-count-total` is above 65
- I have more than 0 of `siege-workshop`, those under construction included
- I have more than 2 of `town-center`, those under construction included

then:

- set the strategic number `sn-food-gatherer-percentage` to 43
- set the strategic number `sn-wood-gatherer-percentage` to 34
- set the strategic number `sn-gold-gatherer-percentage` to 23

`gl-my-villager-count-total`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 273

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal enemy-goal eagle-warrior)
> 	(can-research-with-escrow ri-chemistry)
> 	(nand
> 		(civ-selected byzantine)
> 		(building-type-count castle > 0)
> 	)
> =>
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(research ri-chemistry)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal enemy-goal eagle-warrior)
	(can-research-with-escrow ri-chemistry)
	(nand
		(civ-selected byzantine)
		(building-type-count castle > 0)
	)
=>
	(release-escrow food)
	(release-escrow gold)
	(research ri-chemistry)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 274

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the constant `UU-type` is not `archery-cannon-class`
> - the constant `UU-type` is not `cavalry-cannon-class`
>
> then:
>
> - skip the next 3 rules of the file
>
> Already defined in my file: `UU-type`.

**Vitruvius:** ```per
(defrule
	(up-compare-const UU-type != archery-cannon-class)
	(up-compare-const UU-type != cavalry-cannon-class)
=>
	(up-jump-rule 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 275

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal gl-eternal-drush YES)
> 	(current-age-time < 360)
> 	(up-compare-goal gl-eagle-warrior-count-total < 50)
> =>
> 	(train eagle-warrior-line)
> )
> ```

**Vitruvius:** It gives the order without asking whether it can be obeyed. `(can-train eagle-warrior-line)` belongs among the conditions: it asks for the price, the age and the building at once.

```per
(defrule
	(goal gl-eternal-drush YES)
	(current-age-time < 360)
	(up-compare-goal gl-eagle-warrior-count-total < 50)
	(can-train eagle-warrior-line)
=>
	(train eagle-warrior-line)
)
```

I have read it, not run it.

---

### 276

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have found wood
> - the strategic number `sn-camp-max-distance` is 8
> - the game has lasted more than 25 seconds
>
> then:
>
> - set the strategic number `sn-camp-max-distance` to 22
> - write "Camp distance 22." on my own screen only
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(resource-found wood)
	(strategic-number sn-camp-max-distance == 8)
	(game-time > 25)
=>
	(set-strategic-number sn-camp-max-distance 22)
	(chat-local-to-self "Camp distance 22.")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 277

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(strategic-number sn-camp-max-distance > 23)
> =>
> 	(set-strategic-number sn-camp-max-distance 23)
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-camp-max-distance` is above 23

then:

- set the strategic number `sn-camp-max-distance` to 23

---

### 278

> **They ask:** Change one thing: it should ask whether I have exactly 7 of `archery-range`, those under construction included.
>
> ```per
> (defrule
> 	(goal strategy-goal rush)
> 	(goal unit-goal archer)
> 	(building-type-count-total archery-range == 2)
> 	(or
> 		(building-type-count-total town-center < tc-level-four)
> 		(building-type-count-total siege-workshop < 1)
> 	)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal strategy-goal rush)
	(goal unit-goal archer)
	(building-type-count-total archery-range == 7)
	(or
		(building-type-count-total town-center < tc-level-four)
		(building-type-count-total siege-workshop < 1)
	)
=>
	(up-jump-rule 1)
)
```

The condition was "I have exactly 2 of `archery-range`, those under construction included". Only its number has changed, from 2 to 7.

---

### 279

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-strategy-class` is `basic-class`
> - the goal `gl-current-age` is at least `gv-castle`
> - the goal `CASTLE` is 12
> - some enemy plays `celtic`
>
> then:
>
> - set the goal `CASTLE` to 2
> - set the goal `gl-advanced-archery` to `heavy-archers`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-unit-selection-block`, `gl-strategy-class`, `basic-class`, `gl-current-age`, `gv-castle`, `CASTLE`, `gl-advanced-archery`, `heavy-archers`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy-class basic-class)
	(up-compare-goal gl-current-age >= gv-castle)
	(goal CASTLE 12)
	(players-civ any-enemy celtic)
=>
	(set-goal CASTLE 2)
	(set-goal gl-advanced-archery heavy-archers)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 280

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(game-time > 60)
> =>
> 	(set-goal enemy-goal flush)
> 	(set-goal strategy-goal flush)
> 	(set-goal unit-goal default-flush-unit)
> 	(disable-self)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(game-time > 60)
=>
	(set-goal enemy-goal flush)
	(set-goal strategy-goal flush)
	(set-goal unit-goal default-flush-unit)
	(disable-self)
)
```

I have read it, not run it.

---

### 281

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - at least one of these:
>   - the goal `increase-town-size-goal` is 0
>   - I am in the Feudal Age or earlier
> - I have more than 0 finished `town-center`
> - at least one of these:
>   - all of these:
>     - I have more than 0 finished `lumber-camp`
>     - the nearest wood lies more than 3 tiles from a drop site
>   - all of these:
>     - I have at least `villager-feudal` of `villager`, those in training included
>     - I have exactly 0 of `lumber-camp`, those under construction included
> - the strategic number `sn-camp-max-distance` is below 35
> - `lumber-camp` can be built now
>
> then:
>
> - set the strategic number `sn-camp-max-distance` to 35
> - set the strategic number `sn-dropsite-separation-distance` to 3
> - write "bad lumber camp placement!" on my own screen only
>
> Already defined in my file: `increase-town-size-goal`, `villager-feudal`.

**Vitruvius:** ```per
(defrule
	(or
		(goal increase-town-size-goal 0)
		(current-age <= feudal-age)
	)
	(building-type-count town-center > 0)
	(or
		(and
			(building-type-count lumber-camp > 0)
			(dropsite-min-distance wood > 3)
		)
		(and
			(unit-type-count-total villager >= villager-feudal)
			(building-type-count-total lumber-camp == 0)
		)
	)
	(strategic-number sn-camp-max-distance < 35)
	(can-build lumber-camp)
=>
	(set-strategic-number sn-camp-max-distance 35)
	(set-strategic-number sn-dropsite-separation-distance 3)
	(chat-local-to-self "bad lumber camp placement!")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 282

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(up-compare-const gv-migration == 0)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> =>
> 	(set-goal gl-advanced-archery heavy-archers)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-unit-selection-block` is not 1
- the goal `gl-strategy` is `default`
- the constant `gv-migration` is 0
- the goal `gl-current-age` is at least `gv-feudal-up`

then:

- set the goal `gl-advanced-archery` to `heavy-archers`
- switch this rule off, so that it works only once

`gl-unit-selection-block`, `gl-strategy`, `default`, `gv-migration`, `gl-current-age`, `gv-feudal-up` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 283

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal combi yes)
> 	(goal allow-advancing yes)
> 	(or
> 		(or
> 			(goal end-age feudal-age)
> 			(goal end-age castle-age)
> 		)
> 		(goal end-age imperial-age)
> 	)
> 	(can-research-with-escrow feudal-age)
> =>
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(research feudal-age)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal combi yes)
	(goal allow-advancing yes)
	(or
		(or
			(goal end-age feudal-age)
			(goal end-age castle-age)
		)
		(goal end-age imperial-age)
	)
	(can-research-with-escrow feudal-age)
=>
	(release-escrow food)
	(release-escrow gold)
	(research feudal-age)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 284

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the game has lasted less than 10 seconds
> - I have more than 0 of `castle`, those under construction included
>
> then:
>
> - set the goal `gl-start-with-castle` to `YES`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-start-with-castle`, `YES`.

**Vitruvius:** ```per
(defrule
	(game-time < 10)
	(building-type-count-total castle > 0)
=>
	(set-goal gl-start-with-castle YES)
	(disable-self)
)
```

It works once and then switches itself off.

---

[Next page](rules_v1_05.md)
