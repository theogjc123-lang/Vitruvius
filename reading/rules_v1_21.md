# For the next class: real rules of real AIs, to read, write, change and mend, page 21 of 25

### 1415

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal g-need-siege gv-yes)
> 	(unit-type-count battering-ram-line > 0)
> =>
> 	(set-goal g-need-siege gv-no)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal g-need-siege gv-yes)
	(unit-type-count battering-ram-line > 0)
=>
	(set-goal g-need-siege gv-no)
)
```

I have read it, not run it.

---

### 1416

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-current-age` is `gv-castle`
> - I have more than 2 of `town-center`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 58
> - set the strategic number `sn-wood-gatherer-percentage` to 40
> - set the strategic number `sn-gold-gatherer-percentage` to 2
> - set the goal `TC` to 0
>
> Already defined in my file: `gl-current-age`, `gv-castle`, `TC`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-castle)
	(building-type-count-total town-center > 2)
=>
	(set-strategic-number sn-food-gatherer-percentage 58)
	(set-strategic-number sn-wood-gatherer-percentage 40)
	(set-strategic-number sn-gold-gatherer-percentage 2)
	(set-goal TC 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1417

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(building-type-count town-center > 0)
> 	(goal gl-strategy sling)
> 	(building-type-count-total farm g:< gl-max-farm-count)
> =>
> 	(set-goal gl-farming 1)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is at least `gv-feudal-up`
- I have more than 0 finished `town-center`
- the goal `gl-strategy` is `sling`
- I have fewer than what stands in the goal `gl-max-farm-count` of `farm`, those under construction included

then:

- set the goal `gl-farming` to 1

`gl-current-age`, `gv-feudal-up`, `gl-strategy`, `sling`, `gl-max-farm-count`, `gl-farming`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1418

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal gl-strategy grush)
> 	(goal gl-strategy-control GRUSHING)
> 	(current-age-time >= 180)
> 	(unit-type-count-total fishing-ship > 3)
> 	(goal gl-current-age gv-feudal)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 13)
> 	(set-strategic-number sn-wood-gatherer-percentage 69)
> 	(set-strategic-number sn-gold-gatherer-percentage 18)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-strategy grush)
	(goal gl-strategy-control GRUSHING)
	(current-age-time >= 180)
	(unit-type-count-total fishing-ship > 3)
	(goal gl-current-age gv-feudal)
=>
	(set-strategic-number sn-food-gatherer-percentage 13)
	(set-strategic-number sn-wood-gatherer-percentage 69)
	(set-strategic-number sn-gold-gatherer-percentage 18)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1419

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - `ri-ballistics` can be researched now if the saved resources count
>
> then:
>
> - free the saved wood
> - free the saved gold
> - research `ri-ballistics`

**Vitruvius:** ```per
(defrule
	(can-research-with-escrow ri-ballistics)
=>
	(release-escrow wood)
	(release-escrow gold)
	(research ri-ballistics)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1420

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I have more than 0 of `castle`, those under construction included.
>
> ```per
> (defrule
> 	(or
> 		(building-type-count-total castle 0)
> 		(building-type-count-total watch-tower-line > 0)
> 	)
> 	(can-research ri-murder-holes)
> =>
> 	(research ri-murder-holes)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total castle > 0)`.

```per
(defrule
	(or
		(building-type-count-total castle > 0)
		(building-type-count-total watch-tower-line > 0)
	)
	(can-research ri-murder-holes)
=>
	(research ri-murder-holes)
)
```

I have read it, not run it.

---

### 1421

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - at least one of these:
>   - the starting resources compare as `!= low-resources`
>   - the goal `gl-my-villager-count-total` is at least 25
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 0
> - set the strategic number `sn-wood-gatherer-percentage` to 40
> - set the strategic number `sn-gold-gatherer-percentage` to 34
> - set the strategic number `sn-stone-gatherer-percentage` to 26
> - set the strategic number `sn-maximum-food-drop-distance` to 0
> - set the goal `gl-current-age` to `gv-imperial`
>
> Already defined in my file: `gl-my-villager-count-total`, `gl-current-age`, `gv-imperial`.

**Vitruvius:** ```per
(defrule
	(or
		(starting-resources != low-resources)
		(up-compare-goal gl-my-villager-count-total >= 25)
	)
=>
	(set-strategic-number sn-food-gatherer-percentage 0)
	(set-strategic-number sn-wood-gatherer-percentage 40)
	(set-strategic-number sn-gold-gatherer-percentage 34)
	(set-strategic-number sn-stone-gatherer-percentage 26)
	(set-strategic-number sn-maximum-food-drop-distance 0)
	(set-goal gl-current-age gv-imperial)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1422

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(goal TC 1)
> 	(building-type-count-total town-center > 2)
> 	(building-type-count-total monastery > 1)
> 	(gold-amount < 300)
> 	(food-amount < 300)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 35)
> 	(set-strategic-number sn-wood-gatherer-percentage 27)
> 	(set-strategic-number sn-gold-gatherer-percentage 33)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `TC` is 1
- I have more than 2 of `town-center`, those under construction included
- I have more than 1 of `monastery`, those under construction included
- I have less than 300 gold
- I have less than 300 food

then:

- set the strategic number `sn-food-gatherer-percentage` to 35
- set the strategic number `sn-wood-gatherer-percentage` to 27
- set the strategic number `sn-gold-gatherer-percentage` to 33

`TC`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 1423

> **They ask:** Change one thing: it should ask whether I have fewer than 10 of `mangonel-line`, those in training included.
>
> ```per
> (defrule
> 	(current-age == imperial-age)
> 	(unit-type-count-total mangonel-line < 8)
> 	(can-train mangonel-line)
> =>
> 	(train mangonel-line)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
	(unit-type-count-total mangonel-line < 10)
	(can-train mangonel-line)
=>
	(train mangonel-line)
)
```

The condition was "I have fewer than 8 of `mangonel-line`, those in training included". Only its number has changed, from 8 to 10.

---

### 1424

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-feudal`
> - the goal `gl-current-age` is at most `gv-castle`
> - at least one of these:
>   - the goal `gl-strategy` is `nothing-feudal-boom`
>   - all of these:
>     - the goal `gl-nothing-boom-style` is `1TC-4MARKET`
>     - the goal `gl-strategy` is `nothing-FC-boom`
> - the market will buy a lot of stone from me
>
> then:
>
> - sell a lot of stone
>
> Already defined in my file: `gl-current-age`, `gv-feudal`, `gv-castle`, `gl-strategy`, `nothing-feudal-boom`, `gl-nothing-boom-style`, `nothing-FC-boom`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal)
	(up-compare-goal gl-current-age <= gv-castle)
	(or
		(goal gl-strategy nothing-feudal-boom)
		(and
			(goal gl-nothing-boom-style 1TC-4MARKET)
			(goal gl-strategy nothing-FC-boom)
		)
	)
	(can-sell-commodity stone)
=>
	(sell-commodity stone)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1425

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(or
> 		(goal gl-nothing-caravan-status take-fast)
> 		(unit-type-count-total trade-cart > 10)
> 	)
> 	(can-research ri-caravan)
> 	(research ri-caravan)
> 	(set-goal gl-nothing-caravan-status taken)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(or
		(goal gl-nothing-caravan-status take-fast)
		(unit-type-count-total trade-cart > 10)
	)
	(can-research ri-caravan)
=>
	(research ri-caravan)
	(set-goal gl-nothing-caravan-status taken)
)
```

I have read it, not run it.

---

### 1426

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the game has lasted more than 300 seconds (5 minutes)
> - at least one of these:
>   - the game has lasted more than 2400 seconds (40 minutes)
>   - the game is a Death Match
>
> then:
>
> - skip the next 182 rules of the file

**Vitruvius:** ```per
(defrule
	(game-time > 300)
	(or
		(game-time > 2400)
		(death-match-game)
	)
=>
	(up-jump-rule 182)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1427

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal gl-strategy eternal-drush)
> 	(food-amount >= 110)
> 	(can-train militiaman-line)
> =>
> 	(train militiaman-line)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-strategy` is `eternal-drush`
- I have at least 110 food
- `militiaman-line` can be trained now

then:

- train `militiaman-line`

`gl-strategy`, `eternal-drush`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1428

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(population >= del-civ-pop)
> 	(strategic-number sn-maximum-town-size >= 40)
> 	(players-population every-enemy < fourty-percent-pop)
> =>
> 	(set-strategic-number sn-safe-town-size 255)
> 	(set-strategic-number sn-disable-defend-groups 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(population >= del-civ-pop)
	(strategic-number sn-maximum-town-size >= 40)
	(players-population every-enemy < fourty-percent-pop)
=>
	(set-strategic-number sn-safe-town-size 255)
	(set-strategic-number sn-disable-defend-groups 0)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1429

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the population limit of the game is at least 200
> - I have fewer than 3 of `battering-ram-line`, those in training included
> - I have fewer than 2 of `trebuchet-set`, those in training included
> - at least one of these:
>   - the goal `gl-population` is at least `pop-to-full-pop-attack`
>   - all of these:
>     - the goal `gl-population` is at least `almost-full-pop`
>     - I have fewer than 80 civilians
>
> then:
>
> - skip the next 96 rules of the file
>
> Already defined in my file: `gl-population`, `pop-to-full-pop-attack`, `almost-full-pop`.

**Vitruvius:** ```per
(defrule
	(population-cap >= 200)
	(unit-type-count-total battering-ram-line < 3)
	(unit-type-count-total trebuchet-set < 2)
	(or
		(up-compare-goal gl-population >= pop-to-full-pop-attack)
		(and
			(up-compare-goal gl-population >= almost-full-pop)
			(civilian-population < 80)
		)
	)
=>
	(up-jump-rule 96)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1430

> **They ask:** My AI script will not load since I added this rule. It should ask whether I have at least `tc-level-three` of `town-center`, those under construction included.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> 	(goal unit-goal knight)
> 	(goal strategy-goal rush)
> 	(or
> 		(building-type-count-total town-center tc-level-three)
> 		(goal enemy-goal eagle-warrior)
> 	)
> 	(or
> 		(research-completed ri-crossbow)
> 		(building-type-count-total archery-range < 1)
> 	)
> 	(building-type-count-total archery-range < 2)
> 	(wood-amount >= 175)
> 	(current-age >= castle-age)
> =>
> 	(set-goal increase-town-size-goal archery-range)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total town-center >= tc-level-three)`.

```per
(defrule
	(goal increase-town-size-goal 0)
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(goal unit-goal knight)
	(goal strategy-goal rush)
	(or
		(building-type-count-total town-center >= tc-level-three)
		(goal enemy-goal eagle-warrior)
	)
	(or
		(research-completed ri-crossbow)
		(building-type-count-total archery-range < 1)
	)
	(building-type-count-total archery-range < 2)
	(wood-amount >= 175)
	(current-age >= castle-age)
=>
	(set-goal increase-town-size-goal archery-range)
	(enable-timer increase-town-size-timer 3)
)
```

I have read it, not run it.

---

### 1431

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the game has lasted more than 45 seconds
> - the game has lasted less than 55 seconds
> - I have exactly 0 of `town-center`, those under construction included
>
> then:
>
> - say "I can't handle this many villagers." to everyone
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(game-time > 45)
	(game-time < 55)
	(building-type-count-total town-center == 0)
=>
	(chat-to-all "I can't handle this many villagers.")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1432

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(current-age == castle-age)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> =>
> 	(release-escrow food)
> 	(release-escrow wood)
> 	(set-escrow-percentage food 0)
> 	(set-escrow-percentage wood 0)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Castle Age
- the goal `gl-current-age` is at least `gv-castle-up`

then:

- free the saved food
- free the saved wood
- save 0 percent of the food that comes in
- save 0 percent of the wood that comes in

`gl-current-age`, `gv-castle-up`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1433

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy-class basic-class)
> 	(up-compare-goal gl-advanced-archery != 0)
> 	(building-type-count-total castle > 1)
> =>
> 	(set-goal gl-advanced-archery 0)
> 	(set-goal CASTLE 2)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy-class basic-class)
	(up-compare-goal gl-advanced-archery != 0)
	(building-type-count-total castle > 1)
=>
	(set-goal gl-advanced-archery 0)
	(set-goal CASTLE 2)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1434

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I play `turkish`
> - I have less than 500 gold
> - I have more than 0 finished `castle`
> - `my-unique-research` is open to my civilization and its requirements are met
> - I have at least 600 stone
> - the market will buy a lot of stone from me
>
> then:
>
> - sell a lot of stone

**Vitruvius:** ```per
(defrule
	(civ-selected turkish)
	(gold-amount < 500)
	(building-type-count castle > 0)
	(research-available my-unique-research)
	(stone-amount >= 600)
	(can-sell-commodity stone)
=>
	(sell-commodity stone)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1435

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(nor
> 		(research-available ri-galleon)
> 		(research-available ri-fast-fire-ship)
> 	)
> 	(or
> 		(can-research-with-escrow ri-shipwright)
> 		(or
> 			(can-research-with-escrow ri-dry-dock)
> 			(can-research-with-escrow ri-deck-guns)
> 		)
> 	)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(research ri-shipwright)
> 	(research ri-dry-dock)
> 	(research ri-deck-guns)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(nor
		(research-available ri-galleon)
		(research-available ri-fast-fire-ship)
	)
	(or
		(can-research-with-escrow ri-shipwright)
		(or
			(can-research-with-escrow ri-dry-dock)
			(can-research-with-escrow ri-deck-guns)
		)
	)
=>
	(release-escrow food)
	(release-escrow gold)
	(research ri-shipwright)
	(research ri-dry-dock)
	(research ri-deck-guns)
)
```

I have read it, not run it.

---

### 1436

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - at least one of these:
>   - the game has lasted more than 120 seconds (2 minutes)
>   - the goal `next-sheep-goal` is what stands in the goal `explore-sheep-goal`
> - the goal `explore-sheep-goal` is not -1
>
> then:
>
> - set the goal `explore-sheep-goal` to -1
>
> Already defined in my file: `next-sheep-goal`, `explore-sheep-goal`.

**Vitruvius:** ```per
(defrule
	(or
		(game-time > 120)
		(up-compare-goal next-sheep-goal g:== explore-sheep-goal)
	)
	(up-compare-goal explore-sheep-goal != -1)
=>
	(set-goal explore-sheep-goal -1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1437

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(goal gl-strategy mongol-boom)
> 	(building-type-count-total town-center < 4)
> 	(can-build-with-escrow town-center)
> =>
> 	(release-escrow wood)
> 	(build town-center)
> 	(chat-to-player my-player-number "Town center")
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-strategy` is `mongol-boom`
- I have fewer than 4 of `town-center`, those under construction included
- `town-center` can be built now if the saved resources count

then:

- free the saved wood
- build `town-center`
- say "Town center" to my own player

`gl-strategy`, `mongol-boom`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1438

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(research-completed ri-blast-furnace)
> 	(research-completed ri-plate-mail)
> 	(can-research-with-escrow my-unique-research)
> 	(nand
> 		(or
> 			(unit-type-count eagle-warrior-line > 15)
> 			(unit-type-count heavy-eagle-warrior > 15)
> 		)
> 		(research-available ri-elite-eagle-warrior)
> 	)
> =>
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(research my-unique-research)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(research-completed ri-blast-furnace)
	(research-completed ri-plate-mail)
	(can-research-with-escrow my-unique-research)
	(nand
		(or
			(unit-type-count eagle-warrior-line > 15)
			(unit-type-count heavy-eagle-warrior > 15)
		)
		(research-available ri-elite-eagle-warrior)
	)
=>
	(release-escrow food)
	(release-escrow gold)
	(research my-unique-research)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1439

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - at least one of these:
>   - at least one of these:
>     - I have more than 0 finished `castle`
>     - all of these:
>       - I have more than 0 finished `gate`
>       - the goal `position-goal` is `pocket`
>   - all of these:
>     - the goal `nr-map-goal` is 1
>     - the goal `unit-goal` is `skirmisher`
> - the game has lasted more than 13 seconds
> - the game has lasted less than 60 seconds (1 minute)
>
> then:
>
> - set the goal `strategy-goal` to `boom`
> - set the goal `unit-goal` to `my-unique-unit-line`
> - set the goal `uu-up-goal` to 1
> - set the goal `ranged-unit-type-goal` to `archer`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `position-goal`, `pocket`, `nr-map-goal`, `unit-goal`, `strategy-goal`, `boom`, `uu-up-goal`, `ranged-unit-type-goal`.

**Vitruvius:** ```per
(defrule
	(or
		(or
			(building-type-count castle > 0)
			(and
				(building-type-count gate > 0)
				(goal position-goal pocket)
			)
		)
		(and
			(goal nr-map-goal 1)
			(goal unit-goal skirmisher)
		)
	)
	(game-time > 13)
	(game-time < 60)
=>
	(set-goal strategy-goal boom)
	(set-goal unit-goal my-unique-unit-line)
	(set-goal uu-up-goal 1)
	(set-goal ranged-unit-type-goal archer)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1440

> **They ask:** Find the mistake in this rule, please. It should ask whether I have more than 0 of `lumber-camp`, those under construction included.
>
> ```per
> (defrule
> 	(building-type-count-total lumber-camp 0)
> 	(building-type-count-total stone-wall < 15)
> 	(or
> 		(dropsite-min-distance gold > 12)
> 		(building-type-count-total mining-camp > 0)
> 	)
> =>
> 	(set-strategic-number sn-maximum-food-drop-distance 15)
> 	(set-strategic-number sn-camp-max-distance 30)
> 	(set-strategic-number sn-wood-dropsite-distance 7)
> 	(disable-self)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total lumber-camp > 0)`.

```per
(defrule
	(building-type-count-total lumber-camp > 0)
	(building-type-count-total stone-wall < 15)
	(or
		(dropsite-min-distance gold > 12)
		(building-type-count-total mining-camp > 0)
	)
=>
	(set-strategic-number sn-maximum-food-drop-distance 15)
	(set-strategic-number sn-camp-max-distance 30)
	(set-strategic-number sn-wood-dropsite-distance 7)
	(disable-self)
)
```

I have read it, not run it.

---

### 1441

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-strategy` is `saracen-heavy-krush`
> - at least one of these:
>   - all of these:
>     - some enemy has at least 4 soldiers
>     - the target player has exactly 0 of `castle`, as far as I have seen
>   - I have more than 1 of `battering-ram-line`, those in training included
> - this is not so:
>   - the goal `RAM` is 0
>
> then:
>
> - set the goal `RAM` to 0
>
> Already defined in my file: `gl-strategy`, `saracen-heavy-krush`, `RAM`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy saracen-heavy-krush)
	(or
		(and
			(players-military-population any-enemy >= 4)
			(players-building-type-count target-player castle == 0)
		)
		(unit-type-count-total battering-ram-line > 1)
	)
	(not (goal RAM 0))
=>
	(set-goal RAM 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1442

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal gl-strategy fire-ship-rush)
> 	(up-compare-goal gl-current-age >= gv-dark-up)
> 	(strategic-number sn-minimum-water-body-size-for-dock == mixed-map-style)
> =>
> 	(set-goal DOCK 5)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-strategy` is `fire-ship-rush`
- the goal `gl-current-age` is at least `gv-dark-up`
- the strategic number `sn-minimum-water-body-size-for-dock` is `mixed-map-style`

then:

- set the goal `DOCK` to 5

`gl-strategy`, `fire-ship-rush`, `gl-current-age`, `gv-dark-up`, `mixed-map-style`, `DOCK`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1443

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-castle)
> 	(up-compare-goal gl-my-villager-count-total > 62)
> 	(building-type-count-total town-center > 2)
> 	(up-compare-const boom-type == hand-cannoneer)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 54)
> 	(set-strategic-number sn-wood-gatherer-percentage 34)
> 	(set-strategic-number sn-gold-gatherer-percentage 12)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(goal gl-current-age gv-castle)
	(up-compare-goal gl-my-villager-count-total > 62)
	(building-type-count-total town-center > 2)
	(up-compare-const boom-type == hand-cannoneer)
=>
	(set-strategic-number sn-food-gatherer-percentage 54)
	(set-strategic-number sn-wood-gatherer-percentage 34)
	(set-strategic-number sn-gold-gatherer-percentage 12)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1444

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I am in the Castle Age or later
> - the goal `increase-town-size-goal` is 0
> - the goal `save-wood-goal` is 0
> - I have at least `tc-level-four` of `town-center`, those under construction included
> - at least one of these:
>   - the goal `ranged-unit-type-goal` is `scorpion`
>   - `ri-heavy-scorpion` is researched
> - I have fewer than 3 of `siege-workshop`, those under construction included
> - I have at least 400 wood
>
> then:
>
> - set the goal `increase-town-size-goal` to `siege-workshop`
> - start the timer `increase-town-size-timer` with 3 seconds
>
> Already defined in my file: `increase-town-size-goal`, `save-wood-goal`, `tc-level-four`, `ranged-unit-type-goal`, `increase-town-size-timer`.

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(goal increase-town-size-goal 0)
	(goal save-wood-goal 0)
	(building-type-count-total town-center >= tc-level-four)
	(or
		(goal ranged-unit-type-goal scorpion)
		(research-completed ri-heavy-scorpion)
	)
	(building-type-count-total siege-workshop < 3)
	(wood-amount >= 400)
=>
	(set-goal increase-town-size-goal siege-workshop)
	(enable-timer increase-town-size-timer 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1445

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether the game has lasted more than 2400 seconds (40 minutes).
>
> ```per
> (defrule
> 	(game-time 2400)
> 	(food-amount > 2000)
> 	(wood-amount > 2000)
> 	(gold-amount > 2000)
> 	(stone-amount > 600)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 2400)`.

```per
(defrule
	(game-time > 2400)
	(food-amount > 2000)
	(wood-amount > 2000)
	(gold-amount > 2000)
	(stone-amount > 600)
=>
	(up-jump-rule 1)
)
```

I have read it, not run it.

---

### 1446

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I am in the Feudal Age or later
> - the game has lasted at most 1200 seconds (20 minutes)
> - the strategic number `215` is above 0
> - the goal `g-tsa` is `gv-off`
>
> then:
>
> - set the goal `g-tsa` to `gv-on`
> - say "We have military superiority.  Starting TSA." to the allies
>
> Already defined in my file: `g-tsa`, `gv-off`, `gv-on`.

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(game-time <= 1200)
	(strategic-number 215 > 0)
	(goal g-tsa gv-off)
=>
	(set-goal g-tsa gv-on)
	(chat-to-allies "We have military superiority.  Starting TSA.")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1447

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(gold-amount < 80)
> 	(food-amount > 100)
> 	(unit-type-count-total galley-line > 6)
> 	(building-type-count blacksmith > 0)
> 	(research-available ri-fletching)
> =>
> 	(up-jump-rule 4)
> )
> ```

**Vitruvius:** When all of this is true:

- I have less than 80 gold
- I have more than 100 food
- I have more than 6 of `galley-line`, those in training included
- I have more than 0 finished `blacksmith`
- `ri-fletching` is open to my civilization and its requirements are met

then:

- skip the next 4 rules of the file

---

### 1448

> **They ask:** Change one thing: it should ask whether the game has lasted less than 420 seconds (7 minutes).
>
> ```per
> (defrule
> 	(game-time < 210)
> 	(up-compare-goal gl-enemy-units-in-town > 0)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time < 420)
	(up-compare-goal gl-enemy-units-in-town > 0)
=>
	(up-jump-rule 1)
)
```

The condition was "the game has lasted less than 210 seconds (3 minutes 30)". Only its number has changed, from 210 to 420.

---

### 1449

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the focus player is in the Castle Age or earlier
> - I am in the Castle Age or later
> - I have been in this age for more than 50 seconds
> - I have more than 14 soldiers on land
> - at least one of these:
>   - I am in the Imperial Age
>   - the focus player is in the Feudal Age or earlier
>
> then:
>
> - skip the next 2 rules of the file

**Vitruvius:** ```per
(defrule
	(players-current-age focus-player <= castle-age)
	(current-age >= castle-age)
	(current-age-time > 50)
	(soldier-count > 14)
	(or
		(current-age == imperial-age)
		(players-current-age focus-player <= feudal-age)
	)
=>
	(up-jump-rule 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1450

> **They ask:** Find the mistake in this rule, please. It should ask whether I have less than 50 food.
>
> ```per
> (defrule
> 	(food-amount 50)
> 	(can-research ri-loom)
> =>
> 	(research ri-loom)
> 	(chat-to-allies "Researching loom.")
> )
> ```

**Vitruvius:** `food-amount` lacks its comparison. It has to say how it compares: `(food-amount < 50)`.

```per
(defrule
	(food-amount < 50)
	(can-research ri-loom)
=>
	(research ri-loom)
	(chat-to-allies "Researching loom.")
)
```

I have read it, not run it.

---

### 1451

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-feudal-up`
> - at least one of these:
>   - `ri-horse-collar` is researched
>   - I have been in this age for more than what stands in the goal `gl-current-age-time-for-farms` seconds
> - I have fewer than what stands in the goal `gl-max-farm-count` of `farm`, those under construction included
>
> then:
>
> - set the goal `gl-farming` to 1
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`, `gl-current-age-time-for-farms`, `gl-max-farm-count`, `gl-farming`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(or
		(research-completed ri-horse-collar)
		(current-age-time g:> gl-current-age-time-for-farms)
	)
	(building-type-count-total farm g:< gl-max-farm-count)
=>
	(set-goal gl-farming 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1452

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-imperial)
> 	(goal RAM 0)
> 	(unit-type-count-total scout-cavalry-line < 4)
> 	(building-type-count-total mining-camp > 1)
> 	(building-type-count-total archery-range > 2)
> 	(strategic-number sn-wood-gatherer-percentage != 25)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 45)
> 	(set-strategic-number sn-wood-gatherer-percentage 24)
> 	(set-strategic-number sn-gold-gatherer-percentage 31)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is `gv-imperial`
- the goal `RAM` is 0
- I have fewer than 4 of `scout-cavalry-line`, those in training included
- I have more than 1 of `mining-camp`, those under construction included
- I have more than 2 of `archery-range`, those under construction included
- the strategic number `sn-wood-gatherer-percentage` is not 25

then:

- set the strategic number `sn-food-gatherer-percentage` to 45
- set the strategic number `sn-wood-gatherer-percentage` to 24
- set the strategic number `sn-gold-gatherer-percentage` to 31

`gl-current-age`, `gv-imperial`, `RAM`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1453

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(goal g-train-skirm gv-yes)
> 	(can-research ri-elite-skirmisher)
> =>
> 	(research ri-elite-skirmisher)
> 	(chat-to-allies "Researching elite skirmisher.")
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(goal g-train-skirm gv-yes)
	(can-research ri-elite-skirmisher)
=>
	(research ri-elite-skirmisher)
	(chat-to-allies "Researching elite skirmisher.")
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1454

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - at least one of these:
>   - the goal `gl-strategy-control` is `HUSKS-CHAMPS`
>   - the goal `gl-strategy-control` is `CHAMPS`
> - `ri-two-handed-swordsman` can be researched now if the saved resources count
>
> then:
>
> - free the saved food
> - free the saved gold
> - save 0 percent of the food that comes in
> - save 0 percent of the gold that comes in
> - research `ri-two-handed-swordsman`
>
> Already defined in my file: `gl-strategy-control`, `HUSKS-CHAMPS`, `CHAMPS`.

**Vitruvius:** ```per
(defrule
	(or
		(goal gl-strategy-control HUSKS-CHAMPS)
		(goal gl-strategy-control CHAMPS)
	)
	(can-research-with-escrow ri-two-handed-swordsman)
=>
	(release-escrow food)
	(release-escrow gold)
	(set-escrow-percentage food 0)
	(set-escrow-percentage gold 0)
	(research ri-two-handed-swordsman)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1455

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether the game has lasted more than 2200 seconds (36 minutes 40).
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(goal gl-strategy castle-push)
> 	(or
> 		(game-time 2200)
> 		(up-compare-goal gl-current-age >= gv-castle-up)
> 	)
> 	(population-cap >= 65)
> =>
> 	(set-goal gl-strategy default)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 2200)`.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle)
	(goal gl-strategy castle-push)
	(or
		(game-time > 2200)
		(up-compare-goal gl-current-age >= gv-castle-up)
	)
	(population-cap >= 65)
=>
	(set-goal gl-strategy default)
)
```

I have read it, not run it.

---

### 1456

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `strategy-goal` is `flush`
> - the goal `unit-goal` is `militiaman-line`
> - I have at least `tc-level-three` of `town-center`, those under construction included
> - I have more than 20 of `villager` alive
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 45
> - set the strategic number `sn-wood-gatherer-percentage` to 35
> - set the strategic number `sn-gold-gatherer-percentage` to 15
> - set the strategic number `sn-stone-gatherer-percentage` to 5
>
> Already defined in my file: `strategy-goal`, `flush`, `unit-goal`, `tc-level-three`.

**Vitruvius:** ```per
(defrule
	(goal strategy-goal flush)
	(goal unit-goal militiaman-line)
	(building-type-count-total town-center >= tc-level-three)
	(unit-type-count villager > 20)
=>
	(set-strategic-number sn-food-gatherer-percentage 45)
	(set-strategic-number sn-wood-gatherer-percentage 35)
	(set-strategic-number sn-gold-gatherer-percentage 15)
	(set-strategic-number sn-stone-gatherer-percentage 5)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1457

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(up-compare-goal gl-boar-hunting-stage <= 0)
> 	(dropsite-min-distance live-boar >= 8)
> 	(dropsite-min-distance boar-hunting < 8)
> 	(goal gl-villagers-to-start-boar-hunt 3)
> =>
> 	(set-strategic-number sn-maximum-hunt-drop-distance 10)
> 	(set-strategic-number sn-minimum-boar-lure-group-size 4565)
> 	(set-strategic-number sn-minimum-boar-hunt-group-size 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-boar-hunting-stage` is at most 0
- the nearest live-boar lies at least 8 tiles from a drop site
- the nearest boar-hunting lies less than 8 tiles from a drop site
- the goal `gl-villagers-to-start-boar-hunt` is 3

then:

- set the strategic number `sn-maximum-hunt-drop-distance` to 10
- set the strategic number `sn-minimum-boar-lure-group-size` to 4565
- set the strategic number `sn-minimum-boar-hunt-group-size` to 0
- switch this rule off, so that it works only once

`gl-boar-hunting-stage`, `gl-villagers-to-start-boar-hunt`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1458

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(building-type-count-total barracks > 1)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 45)
> 	(set-strategic-number sn-wood-gatherer-percentage 31)
> 	(set-strategic-number sn-gold-gatherer-percentage 25)
> 	(up-modify-sn sn-gold-gatherer-percentage g:- gl-gathered-relics)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(building-type-count-total barracks > 1)
=>
	(set-strategic-number sn-food-gatherer-percentage 45)
	(set-strategic-number sn-wood-gatherer-percentage 31)
	(set-strategic-number sn-gold-gatherer-percentage 25)
	(up-modify-sn sn-gold-gatherer-percentage g:- gl-gathered-relics)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1459

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is `water-mixed`
> - the goal `strategy-goal` is not `flush`
> - I am before the Castle Age
>
> then:
>
> - set the goal `strategy-goal` to `rush`
> - set the goal `unit-goal` to `knight`
>
> Already defined in my file: `water-mixed`, `strategy-goal`, `flush`, `rush`, `unit-goal`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock == water-mixed)
	(up-compare-goal strategy-goal != flush)
	(current-age < castle-age)
=>
	(set-goal strategy-goal rush)
	(set-goal unit-goal knight)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1460

> **They ask:** My AI script will not load since I added this rule. It should ask whether the game has lasted more than 120 seconds (2 minutes).
>
> ```per
> (defrule
> 	(or
> 		(game-time 120)
> 		(or
> 			(up-compare-goal next-sheep-goal g:== explore-sheep-goal)
> 			(up-compare-goal next-sheep-goal g:== explore-sheep2-goal)
> 		)
> 	)
> 	(up-compare-goal explore-sheep2-goal != -1)
> =>
> 	(set-goal explore-sheep2-goal -1)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 120)`.

```per
(defrule
	(or
		(game-time > 120)
		(or
			(up-compare-goal next-sheep-goal g:== explore-sheep-goal)
			(up-compare-goal next-sheep-goal g:== explore-sheep2-goal)
		)
	)
	(up-compare-goal explore-sheep2-goal != -1)
=>
	(set-goal explore-sheep2-goal -1)
)
```

I have read it, not run it.

---

### 1461

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `save-wood-goal` is 0
> - the goal `increase-town-size-goal` is 0
> - I am in the Castle Age or later
> - I have more than 0 of `town-center`, those under construction included
> - the goal `unit-goal` is `wonder`
> - I have exactly 0 of `monastery`, those under construction included
> - I have at least 175 wood
>
> then:
>
> - set the goal `increase-town-size-goal` to `monastery`
> - start the timer `increase-town-size-timer` with 3 seconds
>
> Already defined in my file: `save-wood-goal`, `increase-town-size-goal`, `unit-goal`, `increase-town-size-timer`.

**Vitruvius:** ```per
(defrule
	(goal save-wood-goal 0)
	(goal increase-town-size-goal 0)
	(current-age >= castle-age)
	(building-type-count-total town-center > 0)
	(goal unit-goal wonder)
	(building-type-count-total monastery == 0)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal monastery)
	(enable-timer increase-town-size-timer 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1462

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(building-type-count castle > 1)
> 	(goal control-goal my-unique-unit-line)
> =>
> 	(set-goal unit-goal my-unique-unit-line)
> 	(set-goal control-goal 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- I have more than 1 finished `castle`
- the goal `control-goal` is `my-unique-unit-line`

then:

- set the goal `unit-goal` to `my-unique-unit-line`
- set the goal `control-goal` to 0
- switch this rule off, so that it works only once

`control-goal`, `unit-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1463

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal gl-strategy flush)
> 	(goal gl-current-age gv-dark-up)
> 	(goal gl-feudal-infantry 0)
> 	(up-compare-goal gl-feudal-archery != skirmishers)
> 	(up-compare-goal gl-feudal-archery != 0)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 30)
> 	(set-strategic-number sn-wood-gatherer-percentage 63)
> 	(set-strategic-number sn-gold-gatherer-percentage 7)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-strategy flush)
	(goal gl-current-age gv-dark-up)
	(goal gl-feudal-infantry 0)
	(up-compare-goal gl-feudal-archery != skirmishers)
	(up-compare-goal gl-feudal-archery != 0)
=>
	(set-strategic-number sn-food-gatherer-percentage 30)
	(set-strategic-number sn-wood-gatherer-percentage 63)
	(set-strategic-number sn-gold-gatherer-percentage 7)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1464

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is `water-mixed`
> - at least one of these:
>   - the goal `unit-goal` is `skirmisher`
>   - the goal `unit-goal` is `archer`
> - the goal `strategy-goal` is not `flush`
> - I am before the Castle Age
>
> then:
>
> - set the goal `strategy-goal` to `boom`
> - set the goal `unit-goal` to `my-unique-unit-line`
> - set the goal `ranged-unit-type-goal` to 0
>
> Already defined in my file: `water-mixed`, `unit-goal`, `strategy-goal`, `flush`, `boom`, `ranged-unit-type-goal`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock == water-mixed)
	(or
		(goal unit-goal skirmisher)
		(goal unit-goal archer)
	)
	(up-compare-goal strategy-goal != flush)
	(current-age < castle-age)
=>
	(set-goal strategy-goal boom)
	(set-goal unit-goal my-unique-unit-line)
	(set-goal ranged-unit-type-goal 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1465

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether the game has lasted more than 1300 seconds (21 minutes 40).
>
> ```per
> (defrule
> 	(warboat-count > 27)
> 	(players-current-age focus-player >= castle-age)
> 	(players-current-age-time focus-player > 35)
> 	(game-time 1300)
> 	(players-military-population focus-player > 20)
> =>
> 	(set-goal gl-strategy-control GET-AGE-UP)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 1300)`.

```per
(defrule
	(warboat-count > 27)
	(players-current-age focus-player >= castle-age)
	(players-current-age-time focus-player > 35)
	(game-time > 1300)
	(players-military-population focus-player > 20)
=>
	(set-goal gl-strategy-control GET-AGE-UP)
)
```

I have read it, not run it.

---

### 1466

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I have less than 275 wood
> - I have at least 100 stone
> - I have exactly 0 of `town-center`, those under construction included
> - I have more than 0 of `villager` alive
>
> then:
>
> - set the goal `tribute-goal` to 4
>
> Already defined in my file: `tribute-goal`.

**Vitruvius:** ```per
(defrule
	(wood-amount < 275)
	(stone-amount >= 100)
	(building-type-count-total town-center == 0)
	(unit-type-count villager > 0)
=>
	(set-goal tribute-goal 4)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1467

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal gl-strategy eagle-monk-rush)
> 	(goal gl-advanced-archery backup-xbows)
> 	(current-age == castle-age)
> 	(game-time < 2130)
> 	(players-current-age focus-player == imperial-age)
> 	(players-unit-type-count focus-player eagle-warrior-line > 5)
> 	(players-civ any-enemy aztec)
> =>
> 	(chat-to-player my-player-number "24Give up with xbows against fast imp+eew")
> 	(set-goal gl-advanced-archery 0)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-strategy` is `eagle-monk-rush`
- the goal `gl-advanced-archery` is `backup-xbows`
- I am in the Castle Age
- the game has lasted less than 2130 seconds (35 minutes 30)
- the focus player is in the Imperial Age
- the focus player has more than 5 of `eagle-warrior-line`, as far as I have seen
- some enemy plays `aztec`

then:

- say "24Give up with xbows against fast imp+eew" to my own player
- set the goal `gl-advanced-archery` to 0

`gl-strategy`, `eagle-monk-rush`, `gl-advanced-archery`, `backup-xbows`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1468

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(game-time > 2300)
> =>
> 	(set-goal gl-strategy default)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle)
	(game-time > 2300)
=>
	(set-goal gl-strategy default)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1469

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have at least 200 gold
>
> then:
>
> - set the strategic number `sn-gold-gatherer-percentage` to 0

**Vitruvius:** ```per
(defrule
	(gold-amount >= 200)
=>
	(set-strategic-number sn-gold-gatherer-percentage 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1470

> **They ask:** Find the mistake in this rule, please. It should ask whether I have more than 20 of `trade-cart`, those in training included.
>
> ```per
> (defrule
> 	(or
> 		(unit-type-count-total trade-cart 20)
> 		(and
> 			(civ-selected turkish)
> 			(gold-amount > 1000)
> 		)
> 	)
> 	(gold-amount > 800)
> 	(unit-type-count-total bombard-cannon < 10)
> 	(can-train bombard-cannon)
> =>
> 	(train bombard-cannon)
> )
> ```

**Vitruvius:** `unit-type-count-total` lacks its comparison. It has to say how it compares: `(unit-type-count-total trade-cart > 20)`.

```per
(defrule
	(or
		(unit-type-count-total trade-cart > 20)
		(and
			(civ-selected turkish)
			(gold-amount > 1000)
		)
	)
	(gold-amount > 800)
	(unit-type-count-total bombard-cannon < 10)
	(can-train bombard-cannon)
=>
	(train bombard-cannon)
)
```

I have read it, not run it.

---

### 1471

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-strategy` is `dm-pala-turtle`
> - this is not so:
>   - the focus player plays `hun`
> - at least one of these:
>   - the target player has more than 1 of `barracks`, as far as I have seen
>   - the target player has more than 1 of `archery-range`, as far as I have seen
>
> then:
>
> - set the goal `gl-dm-stable-number` to 5
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-strategy`, `dm-pala-turtle`, `gl-dm-stable-number`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy dm-pala-turtle)
	(not (players-civ focus-player hun))
	(or
		(players-building-type-count target-player barracks > 1)
		(players-building-type-count target-player archery-range > 1)
	)
=>
	(set-goal gl-dm-stable-number 5)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1472

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(true)
> =>
> 	(up-modify-sn sn-focus-player-number g:= closest-enemy-goal)
> )
> ```

**Vitruvius:** When all of this is true:

- always

then:

- set the strategic number `sn-focus-player-number` to what stands in the goal `closest-enemy-goal`

`closest-enemy-goal`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 1473

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal nr-map-goal 1)
> 	(goal strategy-goal rush)
> 	(goal unit-goal eagle-warrior)
> =>
> 	(set-goal strategy-goal boom)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal nr-map-goal 1)
	(goal strategy-goal rush)
	(goal unit-goal eagle-warrior)
=>
	(set-goal strategy-goal boom)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1474

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the game has lasted more than 1800 seconds (30 minutes)
> - at least one of these:
>   - I have more than 5 of `mining-camp`, those under construction included
>   - all of these:
>     - the game has lasted more than 2100 seconds (35 minutes)
>     - I have more than 2 of `town-center`, those under construction included
> - the strategic number `sn-defer-dropsite-update` is 0
>
> then:
>
> - set the strategic number `sn-defer-dropsite-update` to 1

**Vitruvius:** ```per
(defrule
	(game-time > 1800)
	(or
		(building-type-count-total mining-camp > 5)
		(and
			(game-time > 2100)
			(building-type-count-total town-center > 2)
		)
	)
	(strategic-number sn-defer-dropsite-update == 0)
=>
	(set-strategic-number sn-defer-dropsite-update 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1475

> **They ask:** My AI script will not load since I added this rule. It should ask whether I have more than 0 of `market`, those under construction included.
>
> ```per
> (defrule
> 	(goal gl-strategy sling)
> 	(up-compare-goal gl-current-age >= gv-feudal)
> 	(goal SLING 4)
> 	(building-type-count-total market 0)
> 	(strategic-number sn-minimum-water-body-size-for-dock == mixed-map-style)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 31)
> 	(set-strategic-number sn-wood-gatherer-percentage 48)
> 	(set-strategic-number sn-gold-gatherer-percentage 17)
> 	(set-strategic-number sn-stone-gatherer-percentage 4)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total market > 0)`.

```per
(defrule
	(goal gl-strategy sling)
	(up-compare-goal gl-current-age >= gv-feudal)
	(goal SLING 4)
	(building-type-count-total market > 0)
	(strategic-number sn-minimum-water-body-size-for-dock == mixed-map-style)
=>
	(set-strategic-number sn-food-gatherer-percentage 31)
	(set-strategic-number sn-wood-gatherer-percentage 48)
	(set-strategic-number sn-gold-gatherer-percentage 17)
	(set-strategic-number sn-stone-gatherer-percentage 4)
)
```

I have read it, not run it.

---

### 1476

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - I have more than 300 wood
>   - I have more than 2 of `town-center`, those under construction included
> - I have more than 100 wood
> - some ally has sent taunt 4
> - some ally has sent taunt 99
>
> then:
>
> - send 275 wood to the ally just found
> - mark taunt 99 from every ally as heard
> - mark taunt 4 from every ally as heard

**Vitruvius:** ```per
(defrule
	(or
		(wood-amount > 300)
		(building-type-count-total town-center > 2)
	)
	(wood-amount > 100)
	(taunt-detected any-ally 4)
	(taunt-detected any-ally 99)
=>
	(tribute-to-player this-any-ally wood 275)
	(acknowledge-taunt every-ally 99)
	(acknowledge-taunt every-ally 4)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1477

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(goal control-goal my-unique-unit-line)
> 	(or
> 		(or
> 			(players-unit-type-count any-enemy camel-line > 15)
> 			(players-unit-type-count any-enemy spearman-line > 30)
> 		)
> 		(and
> 			(players-civ focus-player gothic)
> 			(strategic-number sn-focus-player-number g:== closest-enemy-goal)
> 		)
> 	)
> 	(building-type-count-total castle > 1)
> 	(research-available ri-man-at-arms)
> =>
> 	(set-goal unit-goal my-unique-unit-line)
> 	(set-goal uu-up-goal 1)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `control-goal` is `my-unique-unit-line`
- at least one of these:
  - at least one of these:
    - some enemy has more than 15 of `camel-line`, as far as I have seen
    - some enemy has more than 30 of `spearman-line`, as far as I have seen
  - all of these:
    - the focus player plays `gothic`
    - the strategic number `sn-focus-player-number` is what stands in the goal `closest-enemy-goal`
- I have more than 1 of `castle`, those under construction included
- `ri-man-at-arms` is open to my civilization and its requirements are met

then:

- set the goal `unit-goal` to `my-unique-unit-line`
- set the goal `uu-up-goal` to 1

`control-goal`, `closest-enemy-goal`, `unit-goal`, `uu-up-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1478

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(up-compare-goal unit-goal != knight)
> =>
> 	(set-goal temp-goal8 -1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(up-compare-goal unit-goal != knight)
=>
	(set-goal temp-goal8 -1)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1479

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `g-age-status` is `gv-feudal-age`
> - I have more than 0 of `blacksmith`, those under construction included
> - at least one of these:
>   - I have more than 0 of `archery-range`, those under construction included
>   - I have more than 0 of `market`, those under construction included
> - I have more than 200 wood
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 60
> - set the strategic number `sn-wood-gatherer-percentage` to 20
> - set the strategic number `sn-gold-gatherer-percentage` to 15
> - set the strategic number `sn-stone-gatherer-percentage` to 5
>
> Already defined in my file: `g-age-status`, `gv-feudal-age`.

**Vitruvius:** ```per
(defrule
	(goal g-age-status gv-feudal-age)
	(building-type-count-total blacksmith > 0)
	(or
		(building-type-count-total archery-range > 0)
		(building-type-count-total market > 0)
	)
	(wood-amount > 200)
=>
	(set-strategic-number sn-food-gatherer-percentage 60)
	(set-strategic-number sn-wood-gatherer-percentage 20)
	(set-strategic-number sn-gold-gatherer-percentage 15)
	(set-strategic-number sn-stone-gatherer-percentage 5)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1480

> **They ask:** Find the mistake in this rule, please. It should ask whether I have exactly 0 of `castle`, those under construction included.
>
> ```per
> (defrule
> 	(goal gl-strategy castle-drop)
> 	(goal gl-current-age gv-feudal)
> 	(building-type-count-total castle 0)
> 	(strategic-number sn-stone-gatherer-percentage < 5)
> =>
> 	(set-strategic-number sn-stone-gatherer-percentage 5)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total castle == 0)`.

```per
(defrule
	(goal gl-strategy castle-drop)
	(goal gl-current-age gv-feudal)
	(building-type-count-total castle == 0)
	(strategic-number sn-stone-gatherer-percentage < 5)
=>
	(set-strategic-number sn-stone-gatherer-percentage 5)
)
```

I have read it, not run it.

---

### 1481

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is at least `water-mixed`
> - I have found wood
> - I have more than 9 of `villager`, those in training included
> - I have fewer than 1 of `lumber-camp`, those under construction included
> - at least one of these:
>   - the nearest deer-hunting lies less than 30 tiles from a drop site
>   - the nearest boar-hunting lies less than 30 tiles from a drop site
> - the goal `sheep-count-goal` is at least 5
> - I have exactly 0 of `mill`, those under construction included
> - `lumber-camp` can be built now
>
> then:
>
> - build `lumber-camp`
> - set the goal `dark-build-order-goal` to 1
> - set the strategic number `sn-allow-adjacent-dropsites` to 1
>
> Already defined in my file: `water-mixed`, `sheep-count-goal`, `dark-build-order-goal`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock >= water-mixed)
	(resource-found wood)
	(unit-type-count-total villager > 9)
	(building-type-count-total lumber-camp < 1)
	(or
		(dropsite-min-distance deer-hunting < 30)
		(dropsite-min-distance boar-hunting < 30)
	)
	(up-compare-goal sheep-count-goal >= 5)
	(building-type-count-total mill == 0)
	(can-build lumber-camp)
=>
	(build lumber-camp)
	(set-goal dark-build-order-goal 1)
	(set-strategic-number sn-allow-adjacent-dropsites 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

[Next page](rules_v1_22.md)
