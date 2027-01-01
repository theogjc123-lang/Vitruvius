# For the next class: real rules of real AIs, to read, write, change and mend, page 9 of 25

### 560

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(up-compare-goal gl-enemy-archer-count > 0)
> 	(players-current-age focus-player >= castle-age)
> 	(or
> 		(up-compare-goal gl-enemy-archery-count > 2)
> 		(players-unit-type-count focus-player crossbowman > 0)
> 	)
> 	(goal gl-feudal-infantry men-at-arms)
> =>
> 	(set-goal gl-feudal-infantry 0)
> 	(set-goal gl-feudal-archery archer-skirm)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(up-compare-goal gl-enemy-archer-count > 0)
	(players-current-age focus-player >= castle-age)
	(or
		(up-compare-goal gl-enemy-archery-count > 2)
		(players-unit-type-count focus-player crossbowman > 0)
	)
	(goal gl-feudal-infantry men-at-arms)
=>
	(set-goal gl-feudal-infantry 0)
	(set-goal gl-feudal-archery archer-skirm)
)
```

I have read it, not run it.

---

### 561

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is at least `water-islands`
> - `cannon-galleon-line` can be trained now
> - I have at least 20 warships
> - at least one of these:
>   - I have fewer than 8 of `cannon-galleon-line` alive
>   - I have at least 50 warships
> - I have fewer than 16 of `cannon-galleon-line` alive
>
> then:
>
> - train `cannon-galleon-line`
>
> Already defined in my file: `water-islands`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock >= water-islands)
	(can-train cannon-galleon-line)
	(warboat-count >= 20)
	(or
		(unit-type-count cannon-galleon-line < 8)
		(warboat-count >= 50)
	)
	(unit-type-count cannon-galleon-line < 16)
=>
	(train cannon-galleon-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 562

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(research-completed ri-paladin)
> 	(up-compare-goal TSA >= 1)
> 	(player-valid 3)
> 	(game-time < 3000)
> 	(strategic-number sn-maximum-town-size < 253)
> =>
> 	(set-strategic-number sn-maximum-town-size 254)
> 	(set-strategic-number sn-special-attack-type2 villager)
> 	(set-strategic-number sn-special-attack-influence2 255)
> )
> ```

**Vitruvius:** When all of this is true:

- `ri-paladin` is researched
- the goal `TSA` is at least 1
- player 3 is a valid player
- the game has lasted less than 3000 seconds (50 minutes)
- the strategic number `sn-maximum-town-size` is below 253

then:

- set the strategic number `sn-maximum-town-size` to 254
- set the strategic number `sn-special-attack-type2` to `villager`
- set the strategic number `sn-special-attack-influence2` to 255

`TSA`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 563

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal g-age-status gv-feudal-age)
> 	(wood-amount > 400)
> 	(or
> 		(gold-amount < 200)
> 		(food-amount < 800)
> 	)
> 	(can-sell-commodity wood)
> =>
> 	(sell-commodity wood)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal g-age-status gv-feudal-age)
	(wood-amount > 400)
	(or
		(gold-amount < 200)
		(food-amount < 800)
	)
	(can-sell-commodity wood)
=>
	(sell-commodity wood)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 564

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - at least one of these:
>   - the goal `gl-current-age` is at least `gv-castle-up`
>   - the game has lasted more than 2400 seconds (40 minutes)
>
> then:
>
> - set the goal `gl-strategy` to `default`
>
> Already defined in my file: `gl-current-age`, `gv-castle-up`, `gl-strategy`, `default`.

**Vitruvius:** ```per
(defrule
	(or
		(up-compare-goal gl-current-age >= gv-castle-up)
		(game-time > 2400)
	)
=>
	(set-goal gl-strategy default)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 565

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(up-compare-goal threat-time-goal < 2000)
> 	(up-compare-goal threat-target-goal != warship-class)
> 	(up-compare-goal threat-source-goal != warship-class)
> 	(up-compare-goal threat-source-goal != tower-class)
> =>
> 	(up-modify-sn sn-focus_player-number g:= temp-goal)
> )
> ```

**Vitruvius:** `sn-focus_player-number` is not a strategic number. It is called `sn-focus-player-number`.

```per
(defrule
	(up-compare-goal threat-time-goal < 2000)
	(up-compare-goal threat-target-goal != warship-class)
	(up-compare-goal threat-source-goal != warship-class)
	(up-compare-goal threat-source-goal != tower-class)
=>
	(up-modify-sn sn-focus-player-number g:= temp-goal)
)
```

I have read it, not run it.

---

### 566

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `increase-town-size-goal` is 0
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
> - I have fewer than 3 of `barracks`, those under construction included
> - I have more than 0 of `blacksmith`, those under construction included
> - I have more than 0 finished `town-center`
> - at least one of these:
>   - the goal `strategy-goal` is `boom`
>   - the goal `strategy-goal` is `fast-imp`
> - I have more than 0 of `siege-workshop`, those under construction included
> - the goal `unit-goal` is `eagle-warrior`
> - I have at least 175 wood
>
> then:
>
> - set the goal `increase-town-size-goal` to `barracks`
> - start the timer `increase-town-size-timer` with 3 seconds
>
> Already defined in my file: `increase-town-size-goal`, `water-islands`, `strategy-goal`, `boom`, `fast-imp`, `unit-goal`, `increase-town-size-timer`.

**Vitruvius:** ```per
(defrule
	(goal increase-town-size-goal 0)
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(building-type-count-total barracks < 3)
	(building-type-count-total blacksmith > 0)
	(building-type-count town-center > 0)
	(or
		(goal strategy-goal boom)
		(goal strategy-goal fast-imp)
	)
	(building-type-count-total siege-workshop > 0)
	(goal unit-goal eagle-warrior)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal barracks)
	(enable-timer increase-town-size-timer 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 567

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(current-age == feudal-age)
> 	(building-type-count-total blacksmith > 0)
> 	(or
> 		(building-type-count-total archery-range > 0)
> 		(building-type-count-total market > 0)
> 	)
> 	(building-type-count-total lumber-camp < 2)
> 	(can-build lumber-camp)
> =>
> 	(build lumber-camp)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Feudal Age
- I have more than 0 of `blacksmith`, those under construction included
- at least one of these:
  - I have more than 0 of `archery-range`, those under construction included
  - I have more than 0 of `market`, those under construction included
- I have fewer than 2 of `lumber-camp`, those under construction included
- `lumber-camp` can be built now

then:

- build `lumber-camp`

---

### 568

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal enemy-goal eagle-warrior)
> 	(building-type-count-total castle == 0)
> =>
> 	(set-goal unit-goal militiaman-line)
> 	(set-goal control-goal militiaman-line)
> 	(set-goal ranged-unit-type-goal scorpion)
> 	(set-goal uu-up-goal -1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal enemy-goal eagle-warrior)
	(building-type-count-total castle == 0)
=>
	(set-goal unit-goal militiaman-line)
	(set-goal control-goal militiaman-line)
	(set-goal ranged-unit-type-goal scorpion)
	(set-goal uu-up-goal -1)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 569

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I am in the Feudal Age
> - I have more than 0 of `blacksmith`, those under construction included
> - at least one of these:
>   - I have more than 0 of `archery-range`, those under construction included
>   - I have more than 0 of `market`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 55
> - set the strategic number `sn-wood-gatherer-percentage` to 30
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
=>
	(set-strategic-number sn-food-gatherer-percentage 55)
	(set-strategic-number sn-wood-gatherer-percentage 30)
	(set-strategic-number sn-gold-gatherer-percentage 10)
	(set-strategic-number sn-stone-gatherer-percentage 5)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 570

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(goal control-goal my-unique-unit-line)
> 	(building-type-count castle > 0)
> 	(not (goal unit-goal gunpowder-class))
> =>
> 	(set-goal unit-goal my-unique-unit-line)
> 	(set-goal control-goal 0)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal control-goal my-unique-unit-line)
	(building-type-count castle > 0)
	(not (goal unit-goal gunpowder-class))
=>
	(set-goal unit-goal my-unique-unit-line)
	(set-goal control-goal 0)
)
```

I have read it, not run it.

---

### 571

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-current-age` is `gv-dark-up`
> - I am in the Feudal Age
>
> then:
>
> - set the goal `gl-castle-sling-order` to `castle-sling-priority3`
> - set the goal `gl-current-age` to `gv-feudal`
> - set the goal `gl-current-age-time-for-farms` to 125
> - take `farm-time-substraction` from the goal `gl-current-age-time-for-farms`
> - set the goal `gl-gold-score-last` to 0
>
> Already defined in my file: `gl-current-age`, `gv-dark-up`, `gl-castle-sling-order`, `castle-sling-priority3`, `gv-feudal`, `gl-current-age-time-for-farms`, `farm-time-substraction`, `gl-gold-score-last`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-dark-up)
	(current-age == feudal-age)
=>
	(set-goal gl-castle-sling-order castle-sling-priority3)
	(set-goal gl-current-age gv-feudal)
	(set-goal gl-current-age-time-for-farms 125)
	(up-modify-goal gl-current-age-time-for-farms c:- farm-time-substraction)
	(set-goal gl-gold-score-last 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 572

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(current-age == dark-age)
> 	(game-time < 60)
> 	(goal nr-map-goal -1)
> =>
> 	(set-goal unit-goal archer)
> 	(set-goal strategy-goal flush)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Dark Age
- the game has lasted less than 60 seconds (1 minute)
- the goal `nr-map-goal` is -1

then:

- set the goal `unit-goal` to `archer`
- set the goal `strategy-goal` to `flush`
- switch this rule off, so that it works only once

`nr-map-goal`, `unit-goal`, `strategy-goal`, `flush`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 573

> **They ask:** Change one thing: it should ask whether the game has lasted less than 120 seconds (2 minutes).
>
> ```per
> (defrule
> 	(or
> 		(and
> 			(random-number < 15)
> 			(goal position-goal pocket)
> 		)
> 		(or
> 			(goal nr-map-goal 1)
> 			(building-type-count gate > 0)
> 		)
> 	)
> 	(random-number < 40)
> 	(game-time > 13)
> 	(game-time < 60)
> =>
> 	(set-goal unit-goal scorpion)
> 	(set-goal strategy-goal boom)
> 	(set-goal control-goal 0)
> 	(set-goal ranged-unit-type-goal scorpion)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(or
		(and
			(random-number < 15)
			(goal position-goal pocket)
		)
		(or
			(goal nr-map-goal 1)
			(building-type-count gate > 0)
		)
	)
	(random-number < 40)
	(game-time > 13)
	(game-time < 120)
=>
	(set-goal unit-goal scorpion)
	(set-goal strategy-goal boom)
	(set-goal control-goal 0)
	(set-goal ranged-unit-type-goal scorpion)
	(disable-self)
)
```

The condition was "the game has lasted less than 60 seconds (1 minute)". Only its number has changed, from 60 to 120.

---

### 574

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-advanced-archery` is `light-cannoneers`
> - the goal `gl-enemy-spearman-count` is below 8
> - the goal `gl-enemy-camelry-count` is below 4
> - the target player has fewer than 4 of `teutonic-knight-line`, as far as I have seen
> - the focus player has fewer than 4 of `teutonic-knight-line`, as far as I have seen
>
> then:
>
> - set the goal `gl-advanced-archery` to 0
>
> Already defined in my file: `gl-advanced-archery`, `light-cannoneers`, `gl-enemy-spearman-count`, `gl-enemy-camelry-count`.

**Vitruvius:** ```per
(defrule
	(goal gl-advanced-archery light-cannoneers)
	(up-compare-goal gl-enemy-spearman-count < 8)
	(up-compare-goal gl-enemy-camelry-count < 4)
	(players-unit-type-count target-player teutonic-knight-line < 4)
	(players-unit-type-count focus-player teutonic-knight-line < 4)
=>
	(set-goal gl-advanced-archery 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 575

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(current-age == castle-age)
> 	(goal unit-goal my-unique-unit-line)
> 	(building-type-count-total castle > 1)
> 	(unit-type-count villager > 20)
> 	(or
> 		(or
> 			(civ-selected byzantine)
> 			(civ-selected spanish)
> 		)
> 		(or
> 			(civ-selected japanese)
> 			(civ-selected gothic)
> 		)
> 	)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 45)
> 	(set-strategic-number sn-wood-gatherer-percentage 27)
> 	(set-strategic-number sn-gold-gatherer-percentage 25)
> 	(set-strategic-number sn-stone-gatherer-percentage 3)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(current-age == castle-age)
	(goal unit-goal my-unique-unit-line)
	(building-type-count-total castle > 1)
	(unit-type-count villager > 20)
	(or
		(or
			(civ-selected byzantine)
			(civ-selected spanish)
		)
		(or
			(civ-selected japanese)
			(civ-selected gothic)
		)
	)
=>
	(set-strategic-number sn-food-gatherer-percentage 45)
	(set-strategic-number sn-wood-gatherer-percentage 27)
	(set-strategic-number sn-gold-gatherer-percentage 25)
	(set-strategic-number sn-stone-gatherer-percentage 3)
)
```

I have read it, not run it.

---

### 576

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the population limit of the game is at least 200
> - every enemy has a population of at least `pop-to-full-pop-attack`
> - every ally has a population of fewer than `almost-full-pop`
> - my population is fewer than 130
>
> then:
>
> - say "meh" to everyone
> - switch this rule off, so that it works only once
>
> Already defined in my file: `pop-to-full-pop-attack`, `almost-full-pop`.

**Vitruvius:** ```per
(defrule
	(population-cap >= 200)
	(players-population every-enemy >= pop-to-full-pop-attack)
	(players-population every-ally < almost-full-pop)
	(population < 130)
=>
	(chat-to-all "meh")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 577

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal combi 1)
> 	(goal university-techs 1)
> 	(can-research-with-escrow ri-hoardings)
> =>
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(release-escrow stone)
> 	(research ri-hoardings)
> 	(chat-local-to-self "research hoardings")
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `combi` is 1
- the goal `university-techs` is 1
- `ri-hoardings` can be researched now if the saved resources count

then:

- free the saved wood
- free the saved food
- free the saved gold
- free the saved stone
- research `ri-hoardings`
- write "research hoardings" on my own screen only

`combi`, `university-techs`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 578

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(timer-triggered attack-timer)
> 	(game-time < 1620)
> 	(goal attack-goal 0)
> 	(goal strategy-goal rush)
> 	(goal unit-goal knight)
> 	(research-completed ri-chain-barding)
> 	(unit-type-count knight-line > 8)
> 	(players-current-age focus-player == feudal-age)
> =>
> 	(set-goal attack-goal 1)
> 	(up-modify-sn sn-target-player-number g:= closest-enemy-goal)
> 	(set-goal raid-goal 1)
> 	(set-goal split-rule-goal 29)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(timer-triggered attack-timer)
	(game-time < 1620)
	(goal attack-goal 0)
	(goal strategy-goal rush)
	(goal unit-goal knight)
	(research-completed ri-chain-barding)
	(unit-type-count knight-line > 8)
	(players-current-age focus-player == feudal-age)
=>
	(set-goal attack-goal 1)
	(up-modify-sn sn-target-player-number g:= closest-enemy-goal)
	(set-goal raid-goal 1)
	(set-goal split-rule-goal 29)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 579

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-feudal-up`
>
> then:
>
> - take 20 from the goal `gl-town-size-increasing-time`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`, `gl-town-size-increasing-time`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(up-modify-goal gl-town-size-increasing-time c:- 20)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 580

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(unit-type-count main-ranged-unit > 15)
> 	(unit-type-count-total battering-ram-line < 10)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(can-train battering-ram-line)
> 	(train battering-ram-line)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(unit-type-count main-ranged-unit > 15)
	(unit-type-count-total battering-ram-line < 10)
	(up-compare-goal gl-current-age >= gv-castle-up)
	(can-train battering-ram-line)
=>
	(train battering-ram-line)
)
```

I have read it, not run it.

---

### 581

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-current-age` is `gv-feudal-up`
> - the nearest stone lies less than 4 tiles from a drop site
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 27
> - set the strategic number `sn-wood-gatherer-percentage` to 36
> - set the strategic number `sn-gold-gatherer-percentage` to 10
> - set the strategic number `sn-stone-gatherer-percentage` to 27
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-feudal-up)
	(dropsite-min-distance stone < 4)
=>
	(set-strategic-number sn-food-gatherer-percentage 27)
	(set-strategic-number sn-wood-gatherer-percentage 36)
	(set-strategic-number sn-gold-gatherer-percentage 10)
	(set-strategic-number sn-stone-gatherer-percentage 27)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 582

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(game-time > 1300)
> 	(game-time < 1800)
> 	(goal gl-strategy ranged-boom-strategy)
> 	(building-type-count town-center == 3)
> 	(building-type-count-total farm > 16)
> 	(goal POSITION POCKET)
> 	(goal gl-rush-suitability-on-map VERY-LOW)
> 	(strategic-number sn-stone-gatherer-percentage < 4)
> =>
> 	(set-strategic-number sn-stone-gatherer-percentage 4)
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted more than 1300 seconds (21 minutes 40)
- the game has lasted less than 1800 seconds (30 minutes)
- the goal `gl-strategy` is `ranged-boom-strategy`
- I have exactly 3 finished `town-center`
- I have more than 16 of `farm`, those under construction included
- the goal `POSITION` is `POCKET`
- the goal `gl-rush-suitability-on-map` is `VERY-LOW`
- the strategic number `sn-stone-gatherer-percentage` is below 4

then:

- set the strategic number `sn-stone-gatherer-percentage` to 4

`gl-strategy`, `ranged-boom-strategy`, `POSITION`, `POCKET`, `gl-rush-suitability-on-map`, `VERY-LOW`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 583

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(or
> 		(goal unit-goal knight)
> 		(goal unit-goal scorpion)
> 	)
> 	(building-type-count castle > 0)
> 	(or
> 		(building-type-count castle > 1)
> 		(goal unit-goal knight)
> 	)
> =>
> 	(set-goal unit-goal my-unique-unit-line)
> 	(set-goal uu-up-goal 1)
> 	(set-goal control-goal 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(or
		(goal unit-goal knight)
		(goal unit-goal scorpion)
	)
	(building-type-count castle > 0)
	(or
		(building-type-count castle > 1)
		(goal unit-goal knight)
	)
=>
	(set-goal unit-goal my-unique-unit-line)
	(set-goal uu-up-goal 1)
	(set-goal control-goal 0)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 584

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-eew-strategy-type` is at least `fast-imp`
> - the goal `gl-current-age` is at least `gv-castle-up`
> - I have more than 0 of `blacksmith`, those under construction included
> - I have more than 3 of `barracks`, those under construction included
> - I have fewer than `relative-5-camps` of `mining-camp`, those under construction included
> - I have found stone
> - `mining-camp` can be built now
>
> then:
>
> - set the strategic number `sn-allow-adjacent-dropsites` to 0
> - build `mining-camp`
>
> Already defined in my file: `gl-eew-strategy-type`, `fast-imp`, `gl-current-age`, `gv-castle-up`, `relative-5-camps`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-eew-strategy-type >= fast-imp)
	(up-compare-goal gl-current-age >= gv-castle-up)
	(building-type-count-total blacksmith > 0)
	(building-type-count-total barracks > 3)
	(building-type-count-total mining-camp < relative-5-camps)
	(resource-found stone)
	(can-build mining-camp)
=>
	(set-strategic-number sn-allow-adjacent-dropsites 0)
	(build mining-camp)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 585

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(civ-selected gothic)
> 	(strategic-number sn-minimum-water-body-size-for-dock == land-map-style)
> 	(population > almost-full-pop)
> 	(players-civ focus-player mayan)
> 	(research-completed ri-elite-huskarl)
> 	(chat-to-all "I doubt Mayans are the best choice against the Goths.")
> 	(disable-self)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(civ-selected gothic)
	(strategic-number sn-minimum-water-body-size-for-dock == land-map-style)
	(population > almost-full-pop)
	(players-civ focus-player mayan)
	(research-completed ri-elite-huskarl)
=>
	(chat-to-all "I doubt Mayans are the best choice against the Goths.")
	(disable-self)
)
```

I have read it, not run it.

---

### 586

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the constant `dm-eagle-threat-likelihood` is 1
>
> then:
>
> - set the goal `gl-dm-stable-number` to 0
> - set the goal `gl-dm-range-number` to 0
> - switch this rule off, so that it works only once
>
> Already defined in my file: `dm-eagle-threat-likelihood`, `gl-dm-stable-number`, `gl-dm-range-number`.

**Vitruvius:** ```per
(defrule
	(up-compare-const dm-eagle-threat-likelihood == 1)
=>
	(set-goal gl-dm-stable-number 0)
	(set-goal gl-dm-range-number 0)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 587

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(building-type-count-total castle > 1)
> =>
> 	(set-strategic-number sn-percent-building-cancellation 20)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- I have more than 1 of `castle`, those under construction included

then:

- set the strategic number `sn-percent-building-cancellation` to 20
- switch this rule off, so that it works only once

---

### 588

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I am in the Imperial Age
>
> then:
>
> - skip the next 6 rules of the file

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
=>
	(up-jump-rule 6)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 589

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have at least 20 of `scout-cavalry` alive
> - `ri-hussar` can be researched now
>
> then:
>
> - research `ri-hussar`

**Vitruvius:** ```per
(defrule
	(unit-type-count scout-cavalry >= 20)
	(can-research ri-hussar)
=>
	(research ri-hussar)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 590

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(can-research-with-escrow ri-galleon)
> =>
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(set-escrow-percentage wood 0)
> 	(set-escrow-percentage food 0)
> 	(research ri-galleon)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(can-research-with-escrow ri-galleon)
=>
	(release-escrow wood)
	(release-escrow food)
	(set-escrow-percentage wood 0)
	(set-escrow-percentage food 0)
	(research ri-galleon)
)
```

I have read it, not run it.

---

### 591

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-advanced-archery` is `heavy-archers`
> - the constant `gv-aofe-game` is 1
> - none of these:
>   - some enemy plays `berbers`
>   - some enemy plays `saracen`
> - this is not so:
>   - some enemy plays `indian`
>
> then:
>
> - set the goal `gl-advanced-archery` to `CAs`
>
> Already defined in my file: `gl-advanced-archery`, `heavy-archers`, `gv-aofe-game`, `CAs`.

**Vitruvius:** ```per
(defrule
	(goal gl-advanced-archery heavy-archers)
	(up-compare-const gv-aofe-game == 1)
	(nor
		(players-civ any-enemy berbers)
		(players-civ any-enemy saracen)
	)
	(not (players-civ any-enemy indian))
=>
	(set-goal gl-advanced-archery CAs)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 592

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(food-amount > 500)
> 	(food-amount < 1200)
> 	(wood-amount > 500)
> 	(building-type-count-total barracks > 7)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 54)
> 	(set-strategic-number sn-wood-gatherer-percentage 24)
> 	(set-strategic-number sn-gold-gatherer-percentage 18)
> 	(set-strategic-number sn-stone-gatherer-percentage 4)
> )
> ```

**Vitruvius:** When all of this is true:

- I have more than 500 food
- I have less than 1200 food
- I have more than 500 wood
- I have more than 7 of `barracks`, those under construction included

then:

- set the strategic number `sn-food-gatherer-percentage` to 54
- set the strategic number `sn-wood-gatherer-percentage` to 24
- set the strategic number `sn-gold-gatherer-percentage` to 18
- set the strategic number `sn-stone-gatherer-percentage` to 4

---

### 593

> **They ask:** Change one thing: it should ask whether the game has lasted more than 2200 seconds (36 minutes 40).
>
> ```per
> (defrule
> 	(game-time > 2100)
> =>
> 	(up-jump-rule 16)
> 	(set-goal gl-enemy-strategy NOT-EAGLERUSH)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time > 2200)
=>
	(up-jump-rule 16)
	(set-goal gl-enemy-strategy NOT-EAGLERUSH)
)
```

The condition was "the game has lasted more than 2100 seconds (35 minutes)". Only its number has changed, from 2100 to 2200.

---

### 594

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-current-age` is `gv-imperial`
> - I have fewer than 2 of `trebuchet-set`, those in training included
>
> then:
>
> - skip the next 2 rules of the file
>
> Already defined in my file: `gl-current-age`, `gv-imperial`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-imperial)
	(unit-type-count-total trebuchet-set < 2)
=>
	(up-jump-rule 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 595

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(unit-type-count-total monk > 4)
> 	(or
> 		(players-unit-type-count any-enemy monk > 3)
> 		(players-unit-type-count any-enemy missionary > 3)
> 	)
> 	(can-research ri-atonement)
> 	(research ri-atonement)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(unit-type-count-total monk > 4)
	(or
		(players-unit-type-count any-enemy monk > 3)
		(players-unit-type-count any-enemy missionary > 3)
	)
	(can-research ri-atonement)
=>
	(research ri-atonement)
)
```

I have read it, not run it.

---

### 596

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the population limit of the game is above 275
> - I have more than 500 gold
>
> then:
>
> - skip the next rule of the file

**Vitruvius:** ```per
(defrule
	(population-cap > 275)
	(gold-amount > 500)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 597

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(game-time > 10)
> =>
> 	(chat-to-all "Difficulty is set below hard, so my playing will be weaker.")
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted more than 10 seconds

then:

- say "Difficulty is set below hard, so my playing will be weaker." to everyone
- switch this rule off, so that it works only once

---

### 598

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal g-want-next-age gv-yes)
> 	(not (town-under-attack))
> 	(strategic-number 215 > -2)
> =>
> 	(set-goal g-train-sword gv-no)
> 	(set-goal g-train-spear gv-no)
> 	(set-goal g-train-skirm gv-no)
> 	(set-goal g-train-unique gv-no)
> 	(set-goal g-train-knight gv-no)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal g-want-next-age gv-yes)
	(not (town-under-attack))
	(strategic-number 215 > -2)
=>
	(set-goal g-train-sword gv-no)
	(set-goal g-train-spear gv-no)
	(set-goal g-train-skirm gv-no)
	(set-goal g-train-unique gv-no)
	(set-goal g-train-knight gv-no)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 599

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - the goal `gl-current-age` is at least `gv-dark-up`
>   - all of these:
>     - the goal `gl-total-food-amount` is at least 400
>     - the goal `gl-my-villager-count-total` is above 20
> - the goal `gl-feudal-infantry` is `men-at-arms`
>
> then:
>
> - set the goal `gl-DRUSH` to `YES`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-current-age`, `gv-dark-up`, `gl-total-food-amount`, `gl-my-villager-count-total`, `gl-feudal-infantry`, `men-at-arms`, `gl-DRUSH`, `YES`.

**Vitruvius:** ```per
(defrule
	(or
		(up-compare-goal gl-current-age >= gv-dark-up)
		(and
			(up-compare-goal gl-total-food-amount >= 400)
			(up-compare-goal gl-my-villager-count-total > 20)
		)
	)
	(goal gl-feudal-infantry men-at-arms)
=>
	(set-goal gl-DRUSH YES)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 600

> **They ask:** Find the mistake in this rule, please. It should ask whether I am in the Dark Age.
>
> ```per
> (defrule
> 	(current-age dark-age)
> 	(random-number > 50)
> 	(game-time > 13)
> 	(game-time < 60)
> 	(goal nr-map-goal -1)
> =>
> 	(set-goal unit-goal knight)
> 	(set-goal strategy-goal rush)
> 	(disable-self)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age == dark-age)`.

```per
(defrule
	(current-age == dark-age)
	(random-number > 50)
	(game-time > 13)
	(game-time < 60)
	(goal nr-map-goal -1)
=>
	(set-goal unit-goal knight)
	(set-goal strategy-goal rush)
	(disable-self)
)
```

I have read it, not run it.

---

### 601

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-strategy` is `war-galley-rush`
> - the goal `gl-current-age` is at least `gv-castle`
> - at least one of these:
>   - I have fewer than 10 of `fishing-ship` alive
>   - I have more than 2 of `town-center`, those under construction included
> - I have more than 1 of `town-center`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 20
> - set the strategic number `sn-wood-gatherer-percentage` to 65
> - set the strategic number `sn-gold-gatherer-percentage` to 15
>
> Already defined in my file: `gl-strategy`, `war-galley-rush`, `gl-current-age`, `gv-castle`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy war-galley-rush)
	(up-compare-goal gl-current-age >= gv-castle)
	(or
		(unit-type-count fishing-ship < 10)
		(building-type-count-total town-center > 2)
	)
	(building-type-count-total town-center > 1)
=>
	(set-strategic-number sn-food-gatherer-percentage 20)
	(set-strategic-number sn-wood-gatherer-percentage 65)
	(set-strategic-number sn-gold-gatherer-percentage 15)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 602

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(or
> 		(goal gl-cutter IN-PROGRESS)
> 		(goal gl-cutter YES)
> 	)
> 	(unit-type-count-total mangonel-line < 3)
> 	(can-train mangonel-line)
> =>
> 	(train mangonel-line)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - the goal `gl-cutter` is `IN-PROGRESS`
  - the goal `gl-cutter` is `YES`
- I have fewer than 3 of `mangonel-line`, those in training included
- `mangonel-line` can be trained now

then:

- train `mangonel-line`

`gl-cutter`, `IN-PROGRESS`, `YES`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 603

> **They ask:** Change one thing: it should ask whether I have at least 25 of `villager`, those in training included.
>
> ```per
> (defrule
> 	(current-age == dark-age)
> 	(building-type-count town-center > 0)
> 	(building-type-count-total mill == 0)
> 	(game-time > 180)
> 	(unit-type-count-total villager >= 20)
> 	(up-compare-goal dark-build-order-goal != 1)
> 	(or
> 		(wood-amount > 200)
> 		(building-type-count lumber-camp > 0)
> 	)
> 	(can-build mill)
> =>
> 	(build mill)
> 	(set-strategic-number sn-allow-adjacent-dropsites 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age == dark-age)
	(building-type-count town-center > 0)
	(building-type-count-total mill == 0)
	(game-time > 180)
	(unit-type-count-total villager >= 25)
	(up-compare-goal dark-build-order-goal != 1)
	(or
		(wood-amount > 200)
		(building-type-count lumber-camp > 0)
	)
	(can-build mill)
=>
	(build mill)
	(set-strategic-number sn-allow-adjacent-dropsites 1)
)
```

The condition was "I have at least 20 of `villager`, those in training included". Only its number has changed, from 20 to 25.

---

### 604

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the game has lasted more than 2400 seconds (40 minutes)
> - the nearest stone lies more than the strategic number `sn-maximum-stone-drop-distance` tiles from a drop site
> - the nearest stone lies less than 255 tiles from a drop site
> - the strategic number `sn-maximum-stone-drop-distance` is at least 0
> - the strategic number `sn-stone-gatherer-percentage` is above 0
>
> then:
>
> - set the strategic number `sn-stone-gatherer-percentage` to 1

**Vitruvius:** ```per
(defrule
	(game-time > 2400)
	(dropsite-min-distance stone s:> sn-maximum-stone-drop-distance)
	(dropsite-min-distance stone < 255)
	(strategic-number sn-maximum-stone-drop-distance >= 0)
	(strategic-number sn-stone-gatherer-percentage > 0)
=>
	(set-strategic-number sn-stone-gatherer-percentage 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 605

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I have more than 3 of `town-center`, those under construction included.
>
> ```per
> (defrule
> 	(goal TC 1)
> 	(building-type-count-total town-center 3)
> 	(game-time > 2100)
> 	(wood-amount > 500)
> 	(food-amount < 1000)
> 	(strategic-number sn-wood-gatherer-percentage >= 32)
> =>
> 	(set-strategic-number sn-wood-gatherer-percentage 26)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total town-center > 3)`.

```per
(defrule
	(goal TC 1)
	(building-type-count-total town-center > 3)
	(game-time > 2100)
	(wood-amount > 500)
	(food-amount < 1000)
	(strategic-number sn-wood-gatherer-percentage >= 32)
=>
	(set-strategic-number sn-wood-gatherer-percentage 26)
)
```

I have read it, not run it.

---

### 606

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I am in the Castle Age
> - I have at least 500 gold
> - I have at most 100 wood
> - the market will sell me a lot of wood
>
> then:
>
> - write "Wood panic" on my own screen only
> - buy a lot of wood

**Vitruvius:** ```per
(defrule
	(current-age == castle-age)
	(gold-amount >= 500)
	(wood-amount <= 100)
	(can-buy-commodity wood)
=>
	(chat-local-to-self "Wood panic")
	(buy-commodity wood)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 607

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(up-compare-goal gl-monastery-build-priority >= 0)
> 	(not (can-build monastery))
> =>
> 	(set-goal gl-monastery-build-priority -1)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-monastery-build-priority` is at least 0
- this is not so:
  - `monastery` can be built now

then:

- set the goal `gl-monastery-build-priority` to -1

`gl-monastery-build-priority`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 608

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `temp-goal5` is 65545
>
> then:
>
> - skip the next 5 rules of the file
>
> Already defined in my file: `temp-goal5`.

**Vitruvius:** ```per
(defrule
	(goal temp-goal5 65545)
=>
	(up-jump-rule 5)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 609

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `increase-town-size-goal` is not `town-center`
> - the game has lasted more than 1500 seconds (25 minutes)
> - the strategic number `sn-camp-max-distance` is below `camp-distance2`
>
> then:
>
> - set the strategic number `sn-camp-max-distance` to `camp-distance2`
>
> Already defined in my file: `increase-town-size-goal`, `camp-distance2`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal increase-town-size-goal != town-center)
	(game-time > 1500)
	(strategic-number sn-camp-max-distance < camp-distance2)
=>
	(set-strategic-number sn-camp-max-distance camp-distance2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 610

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal gl-strategy-control SCRUSH)
> 	(building-type-count-total archery-range > 0)
> 	(gold-amount < 150)
> 	(gold-amount >= 100)
> 	(wood-amount >= 170)
> 	(food-amount >= 170)
> 	(strategic-number sn-gold-gatherer-percentage <= 5)
> 	(current-age == feudal-age)
> 	(set-strategic-number sn-gold-gatherer-percentage 17)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(goal gl-strategy-control SCRUSH)
	(building-type-count-total archery-range > 0)
	(gold-amount < 150)
	(gold-amount >= 100)
	(wood-amount >= 170)
	(food-amount >= 170)
	(strategic-number sn-gold-gatherer-percentage <= 5)
	(current-age == feudal-age)
=>
	(set-strategic-number sn-gold-gatherer-percentage 17)
)
```

I have read it, not run it.

---

### 611

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-mixed`
> - I am in the Dark Age
> - the game has lasted more than 60 seconds (1 minute)
> - the game has lasted less than 600 seconds (10 minutes)
> - some ally has sent taunt 32
> - the goal `strategy-goal` is `boom`
> - the goal `unit-goal` is `archer`
>
> then:
>
> - mark taunt 32 from the ally just found as heard
> - set the goal `control-goal` to 0
> - set the goal `strategy-goal` to `rush`
> - say "xbow rush" to the allies
>
> Already defined in my file: `water-mixed`, `strategy-goal`, `boom`, `unit-goal`, `control-goal`, `rush`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
	(current-age == dark-age)
	(game-time > 60)
	(game-time < 600)
	(taunt-detected any-ally 32)
	(goal strategy-goal boom)
	(goal unit-goal archer)
=>
	(acknowledge-taunt this-any-ally 32)
	(set-goal control-goal 0)
	(set-goal strategy-goal rush)
	(chat-to-allies "xbow rush")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 612

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(or
> 		(up-compare-goal gl-interfered-scout < 0)
> 		(or
> 			(up-compare-goal gl-scout-target-id < 0)
> 			(unit-type-count scout-unit != 1)
> 		)
> 	)
> =>
> 	(up-jump-rule 11)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - the goal `gl-interfered-scout` is below 0
  - at least one of these:
    - the goal `gl-scout-target-id` is below 0
    - I have not exactly 1 of `scout-unit` alive

then:

- skip the next 11 rules of the file

`gl-interfered-scout`, `gl-scout-target-id`, `scout-unit`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 613

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(goal g-age-status gv-castle-age)
> 	(current-age-time > 60)
> 	(wood-amount > 500)
> 	(or
> 		(gold-amount < 800)
> 		(food-amount < 1000)
> 	)
> 	(can-sell-commodity wood)
> =>
> 	(sell-commodity wood)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(goal g-age-status gv-castle-age)
	(current-age-time > 60)
	(wood-amount > 500)
	(or
		(gold-amount < 800)
		(food-amount < 1000)
	)
	(can-sell-commodity wood)
=>
	(sell-commodity wood)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 614

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - `siege-workshop` can be built now
> - I have more than 8 military units
> - the goal `unit-goal` is `monk`
> - I have fewer than 1 of `siege-workshop`, those under construction included
> - the goal `position-goal` is `pocket`
>
> then:
>
> - set the goal `increase-town-size-goal` to `siege-workshop`
> - start the timer `increase-town-size-timer` with 3 seconds
> - build `siege-workshop`
>
> Already defined in my file: `unit-goal`, `position-goal`, `pocket`, `increase-town-size-goal`, `increase-town-size-timer`.

**Vitruvius:** ```per
(defrule
	(can-build siege-workshop)
	(military-population > 8)
	(goal unit-goal monk)
	(building-type-count-total siege-workshop < 1)
	(goal position-goal pocket)
=>
	(set-goal increase-town-size-goal siege-workshop)
	(enable-timer increase-town-size-timer 3)
	(build siege-workshop)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 615

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(random-number > 66)
> 	(game-time > 15)
> 	(game-time < 60)
> =>
> 	(set-goal unit-goal eagle-warrior)
> 	(set-goal strategy-goal boom)
> 	(set-goal nr-map-goal 1)
> 	(set-goal ranged-unit-type-goal 0)
> 	(set-goal uu-up-goal 1)
> 	(disable-self)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(random-number > 66)
	(game-time > 15)
	(game-time < 60)
=>
	(set-goal unit-goal eagle-warrior)
	(set-goal strategy-goal boom)
	(set-goal nr-map-goal 1)
	(set-goal ranged-unit-type-goal 0)
	(set-goal uu-up-goal 1)
	(disable-self)
)
```

I have read it, not run it.

---

### 616

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is at least `water-mixed`
> - `castle-age` is open to my civilization and its requirements are met
> - the goal `temp-goal6` is at least 800
> - the goal `temp-goal8` is below 150
> - the market will buy a lot of stone from me
>
> then:
>
> - sell a lot of stone
>
> Already defined in my file: `water-mixed`, `temp-goal6`, `temp-goal8`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock >= water-mixed)
	(research-available castle-age)
	(up-compare-goal temp-goal6 >= 800)
	(up-compare-goal temp-goal8 < 150)
	(can-sell-commodity stone)
=>
	(sell-commodity stone)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 617

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(research-completed ri-iron-casting)
> 	(not (research-available ri-bloodlines))
> 	(can-research ri-husbandry)
> =>
> 	(research ri-husbandry)
> )
> ```

**Vitruvius:** When all of this is true:

- `ri-iron-casting` is researched
- this is not so:
  - `ri-bloodlines` is open to my civilization and its requirements are met
- `ri-husbandry` can be researched now

then:

- research `ri-husbandry`

---

### 618

> **They ask:** Change one thing: it should ask whether I have at least 2000 stone.
>
> ```per
> (defrule
> 	(current-age == castle-age)
> 	(stone-amount >= 1000)
> 	(or
> 		(gold-amount < 200)
> 		(wood-amount < 200)
> 	)
> 	(can-sell-commodity stone)
> =>
> 	(chat-local-to-self "excess stone")
> 	(sell-commodity stone)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age == castle-age)
	(stone-amount >= 2000)
	(or
		(gold-amount < 200)
		(wood-amount < 200)
	)
	(can-sell-commodity stone)
=>
	(chat-local-to-self "excess stone")
	(sell-commodity stone)
)
```

The condition was "I have at least 1000 stone". Only its number has changed, from 1000 to 2000.

---

### 619

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I am in the Dark Age
> - the goal `POSITION` is `POCKET`
> - the goal `gl-current-age` is `gv-dark`
> - the map is `oasis`
>
> then:
>
> - set the goal `gl-strategy-control` to `gv-1-stable`
> - skip the next rule of the file
>
> Already defined in my file: `POSITION`, `POCKET`, `gl-current-age`, `gv-dark`, `gl-strategy-control`, `gv-1-stable`.

**Vitruvius:** ```per
(defrule
	(current-age == dark-age)
	(goal POSITION POCKET)
	(goal gl-current-age gv-dark)
	(map-type oasis)
=>
	(set-goal gl-strategy-control gv-1-stable)
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 620

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(or
> 		(or
> 			(players-unit-type-count any-enemy huskarl-line > 15)
> 			(players-unit-type-count any-enemy samurai-line > 15)
> 		)
> 		(strategic-number sn-minimum_water-body-size-for-dock == water-islands)
> 	)
> =>
> 	(set-goal ranged-unit-type-goal monk)
> 	(disable-self)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(or
		(or
			(players-unit-type-count any-enemy huskarl-line > 15)
			(players-unit-type-count any-enemy samurai-line > 15)
		)
		(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
	)
=>
	(set-goal ranged-unit-type-goal monk)
	(disable-self)
)
```

I have read it, not run it.

---

### 621

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have more than 4 finished `bombard-tower`
> - `my-unique-research` is open to my civilization and its requirements are met
>
> then:
>
> - skip the next 3 rules of the file

**Vitruvius:** ```per
(defrule
	(building-type-count bombard-tower > 4)
	(research-available my-unique-research)
=>
	(up-jump-rule 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 622

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(unit-type-count villager >= 7)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 94)
> 	(set-strategic-number sn-wood-gatherer-percentage 6)
> 	(set-strategic-number sn-gold-gatherer-percentage 0)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> 	(set-strategic-number sn-maximum-food-drop-distance 25)
> 	(set-strategic-number sn-maximum-wood-drop-distance wood-distance2)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- I have at least 7 of `villager` alive

then:

- set the strategic number `sn-food-gatherer-percentage` to 94
- set the strategic number `sn-wood-gatherer-percentage` to 6
- set the strategic number `sn-gold-gatherer-percentage` to 0
- set the strategic number `sn-stone-gatherer-percentage` to 0
- set the strategic number `sn-maximum-food-drop-distance` to 25
- set the strategic number `sn-maximum-wood-drop-distance` to `wood-distance2`
- switch this rule off, so that it works only once

`wood-distance2`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 623

> **They ask:** Change one thing: it should ask whether I have less than 200 stone.
>
> ```per
> (defrule
> 	(wood-amount >= 275)
> 	(stone-amount < 100)
> 	(building-type-count-total town-center == 0)
> 	(unit-type-count villager > 0)
> =>
> 	(set-goal tribute-goal 6)
> )
> ```

**Vitruvius:** ```per
(defrule
	(wood-amount >= 275)
	(stone-amount < 200)
	(building-type-count-total town-center == 0)
	(unit-type-count villager > 0)
=>
	(set-goal tribute-goal 6)
)
```

The condition was "I have less than 100 stone". Only its number has changed, from 100 to 200.

---

### 624

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I am in the Dark Age
> - I have at least 1 finished `town-center`
> - I have more than 0 of `lumber-camp`, those under construction included
> - I have at least 24 of `villager` alive
> - the nearest gold lies more than 24 tiles from a drop site
> - the nearest gold lies less than 64 tiles from a drop site
>
> then:
>
> - set the strategic number `sn-camp-max-distance` to 60
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(current-age == dark-age)
	(building-type-count town-center >= 1)
	(building-type-count-total lumber-camp > 0)
	(unit-type-count villager >= 24)
	(dropsite-min-distance gold > 24)
	(dropsite-min-distance gold < 64)
=>
	(set-strategic-number sn-camp-max-distance 60)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 625

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(strategic-number sn-dock-avoidance-factor == -2341)
> 	(set-strategic-number sn-dock-avoidance-factor gv-rivers-salt-avoidance)
> 	(set-strategic-number sn-dock-proximity-factor 1100)
> 	(set-strategic-number sn-dock-placement-mode 1)
> 	(disable-self)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(strategic-number sn-dock-avoidance-factor == -2341)
=>
	(set-strategic-number sn-dock-avoidance-factor gv-rivers-salt-avoidance)
	(set-strategic-number sn-dock-proximity-factor 1100)
	(set-strategic-number sn-dock-placement-mode 1)
	(disable-self)
)
```

I have read it, not run it.

---

### 626

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-current-age` is `gv-feudal-up`
> - I have more than 0 of `mining-camp`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 47
> - set the strategic number `sn-wood-gatherer-percentage` to 40
> - set the strategic number `sn-gold-gatherer-percentage` to 13
> - set the goal `target-system` to `raid`
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`, `target-system`, `raid`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-feudal-up)
	(building-type-count-total mining-camp > 0)
=>
	(set-strategic-number sn-food-gatherer-percentage 47)
	(set-strategic-number sn-wood-gatherer-percentage 40)
	(set-strategic-number sn-gold-gatherer-percentage 13)
	(set-goal target-system raid)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 627

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(building-type-count-total town-center >= tc-level-three)
> 	(or
> 		(goal unit-goal skirmisher)
> 		(and
> 			(players-unit-type-count focus-player skirmisher-line > 16)
> 			(goal unit-goal archer)
> 		)
> 	)
> 	(or
> 		(or
> 			(civ-selected mayan)
> 			(civ-selected mongol)
> 		)
> 		(or
> 			(civ-selected chinese)
> 			(civ-selected korean)
> 		)
> 	)
> =>
> 	(set-goal control-goal my-unique-unit-line)
> 	(set-goal uu-up-goal 1)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- I have at least `tc-level-three` of `town-center`, those under construction included
- at least one of these:
  - the goal `unit-goal` is `skirmisher`
  - all of these:
    - the focus player has more than 16 of `skirmisher-line`, as far as I have seen
    - the goal `unit-goal` is `archer`
- at least one of these:
  - at least one of these:
    - I play `mayan`
    - I play `mongol`
  - at least one of these:
    - I play `chinese`
    - I play `korean`

then:

- set the goal `control-goal` to `my-unique-unit-line`
- set the goal `uu-up-goal` to 1
- switch this rule off, so that it works only once

`tc-level-three`, `unit-goal`, `control-goal`, `uu-up-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 628

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(building-type-count-total blacksmith > 0)
> 	(or
> 		(building-type-count-total stable > 0)
> 		(building-type-count-total archery-range < 3)
> 	)
> 	(or
> 		(building-type-count-total siege-workshop > 0)
> 		(building-type-count-total archery-range < 4)
> 	)
> 	(building-type-count-total archery-range < 6)
> 	(goal unit-goal cavalry-archer)
> 	(goal control-goal aggressive-rush)
> 	(wood-amount >= 175)
> =>
> 	(set-goal increase-town-size-goal archery-range)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal increase-town-size-goal 0)
	(building-type-count-total blacksmith > 0)
	(or
		(building-type-count-total stable > 0)
		(building-type-count-total archery-range < 3)
	)
	(or
		(building-type-count-total siege-workshop > 0)
		(building-type-count-total archery-range < 4)
	)
	(building-type-count-total archery-range < 6)
	(goal unit-goal cavalry-archer)
	(goal control-goal aggressive-rush)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal archery-range)
	(enable-timer increase-town-size-timer 3)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 629

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - `ri-coinage` is researched
> - I have more than 180 food
> - the goal `strategy-goal` is `sling`
> - some computer ally has sent taunt 124
>
> then:
>
> - send 100 food to the computer ally just found
>
> Already defined in my file: `strategy-goal`, `sling`.

**Vitruvius:** ```per
(defrule
	(research-completed ri-coinage)
	(food-amount > 180)
	(goal strategy-goal sling)
	(taunt-detected any-computer-ally 124)
=>
	(tribute-to-player this-any-computer-ally food 100)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 630

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(strategic-number sn-number-civilian-militia != 0)
> 	(goal forward-threat-goal -1)
> 	(set-strategic-number sn-allow-civilian-offense 0)
> 	(set-strategic-number sn-number-civilian-militia 0)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(strategic-number sn-number-civilian-militia != 0)
	(goal forward-threat-goal -1)
=>
	(set-strategic-number sn-allow-civilian-offense 0)
	(set-strategic-number sn-number-civilian-militia 0)
)
```

I have read it, not run it.

---

### 631

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the game has lasted more than 150 seconds (2 minutes 30)
>
> then:
>
> - set the goal `gl-dm-allow-UU-training` to 1
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-dm-allow-UU-training`.

**Vitruvius:** ```per
(defrule
	(game-time > 150)
=>
	(set-goal gl-dm-allow-UU-training 1)
	(disable-self)
)
```

It works once and then switches itself off.

---

[Next page](rules_v1_10.md)
