# For the next class: real rules of real AIs, to read, write, change and mend, page 1 of 25

### 1

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have at least 18 of `eagle-warrior` alive
> - `ri-eagle-warrior` can be researched now
>
> then:
>
> - research `ri-eagle-warrior`

**Vitruvius:** ```per
(defrule
	(unit-type-count eagle-warrior >= 18)
	(can-research ri-eagle-warrior)
=>
	(research ri-eagle-warrior)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 2

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(dropsite-min-distance boar-hunting > 9)
> 	(dropsite-min-distance live-boar > 9)
> =>
> 	(set-strategic-number sn-minimum-number-hunters 0)
> )
> ```

**Vitruvius:** When all of this is true:

- the nearest boar-hunting lies more than 9 tiles from a drop site
- the nearest live-boar lies more than 9 tiles from a drop site

then:

- set the strategic number `sn-minimum-number-hunters` to 0

---

### 3

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(goal combi 1)
> 	(goal military-techs 1)
> 	(unit-type-count capped-ram > 2)
> 	(can-research-with-escrow ri-siege-ram)
> =>
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(release-escrow stone)
> 	(research ri-siege-ram)
> 	(chat-local-to-self "research siege-ram")
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(goal combi 1)
	(goal military-techs 1)
	(unit-type-count capped-ram > 2)
	(can-research-with-escrow ri-siege-ram)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-siege-ram)
	(chat-local-to-self "research siege-ram")
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 4

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-mixed`
> - I am in the Dark Age
> - the game has lasted more than 60 seconds (1 minute)
> - the game has lasted less than 600 seconds (10 minutes)
> - some ally has sent taunt 33
> - the goal `strategy-goal` is `boom`
> - the goal `unit-goal` is `knight`
> - the goal `nr-map-goal` is -1
>
> then:
>
> - mark taunt 33 from the ally just found as heard
> - set the goal `nr-map-goal` to 1
> - say "I boom into pala" to the allies
>
> Already defined in my file: `water-mixed`, `strategy-goal`, `boom`, `unit-goal`, `nr-map-goal`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
	(current-age == dark-age)
	(game-time > 60)
	(game-time < 600)
	(taunt-detected any-ally 33)
	(goal strategy-goal boom)
	(goal unit-goal knight)
	(goal nr-map-goal -1)
=>
	(acknowledge-taunt this-any-ally 33)
	(set-goal nr-map-goal 1)
	(chat-to-allies "I boom into pala")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 5

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether the game has lasted more than 13 seconds.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
> 	(game-time 13)
> 	(game-time < 60)
> 	(or
> 		(goal strategy-goal flush)
> 		(random-number <= 20)
> 	)
> 	(goal nr-map-goal 1)
> =>
> 	(set-goal strategy-goal boom)
> 	(set-goal unit-goal archer)
> 	(set-goal ranged-unit-type-goal archer)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 13)`.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
	(game-time > 13)
	(game-time < 60)
	(or
		(goal strategy-goal flush)
		(random-number <= 20)
	)
	(goal nr-map-goal 1)
=>
	(set-goal strategy-goal boom)
	(set-goal unit-goal archer)
	(set-goal ranged-unit-type-goal archer)
)
```

I have read it, not run it.

---

### 6

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `combi` is 1
> - the goal `military-techs` is 1
> - I have more than 6 of `man-at-arms` alive
> - `ri-long-swordsman` can be researched now if the saved resources count
>
> then:
>
> - free the saved wood
> - free the saved food
> - free the saved gold
> - free the saved stone
> - research `ri-long-swordsman`
> - write "research long swordsman " on my own screen only
>
> Already defined in my file: `combi`, `military-techs`.

**Vitruvius:** ```per
(defrule
	(goal combi 1)
	(goal military-techs 1)
	(unit-type-count man-at-arms > 6)
	(can-research-with-escrow ri-long-swordsman)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-long-swordsman)
	(chat-local-to-self "research long swordsman ")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 7

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(population >= del-civ-pop)
> 	(current-age-time >= 10)
> 	(or
> 		(or
> 			(unit-type-count trebuchet-set < 2)
> 			(and
> 				(game-time < 1200)
> 				(population >= eighty-five-percent-pop)
> 			)
> 		)
> 		(or
> 			(goal enemy-fortifications-goal 1)
> 			(players-building-type-count any-enemy castle > 1)
> 		)
> 	)
> 	(unit-type-count trebuchet-set < 4)
> 	(can-train trebuchet)
> =>
> 	(train trebuchet)
> )
> ```

**Vitruvius:** When all of this is true:

- my population is at least `del-civ-pop`
- I have been in this age for at least 10 seconds
- at least one of these:
  - at least one of these:
    - I have fewer than 2 of `trebuchet-set` alive
    - all of these:
      - the game has lasted less than 1200 seconds (20 minutes)
      - my population is at least `eighty-five-percent-pop`
  - at least one of these:
    - the goal `enemy-fortifications-goal` is 1
    - some enemy has more than 1 of `castle`, as far as I have seen
- I have fewer than 4 of `trebuchet-set` alive
- `trebuchet` can be trained now

then:

- train `trebuchet`

`del-civ-pop`, `eighty-five-percent-pop`, `enemy-fortifications-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 8

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(goal g-age-status gv-advancing-to-castle)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 54)
> 	(set-strategic-number sn-wood-gatherer-percentage 39)
> 	(set-strategic-number sn-gold-gatherer-percentage 0)
> 	(set-strategic-number sn-stone-gatherer-percentage 2)
> 	(chat-local-to-self "Resources distribution: 55 35 5 0")
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(goal g-age-status gv-advancing-to-castle)
=>
	(set-strategic-number sn-food-gatherer-percentage 54)
	(set-strategic-number sn-wood-gatherer-percentage 39)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 2)
	(chat-local-to-self "Resources distribution: 55 35 5 0")
	(disable-self)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 9

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - I have at least 10 of `cavalry-archer` alive
>   - I have at least 10 of `conquistador-line` alive
> - `ri-bloodlines` can be researched now
>
> then:
>
> - research `ri-bloodlines`

**Vitruvius:** ```per
(defrule
	(or
		(unit-type-count cavalry-archer >= 10)
		(unit-type-count conquistador-line >= 10)
	)
	(can-research ri-bloodlines)
=>
	(research ri-bloodlines)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 10

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(or
> 		(research-completed ri-bloodlines)
> 		(civ-selected frankish)
> 	)
> 	(research-completed ri-paladin)
> 	(set-goal unit-goal knight)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(or
		(research-completed ri-bloodlines)
		(civ-selected frankish)
	)
	(research-completed ri-paladin)
=>
	(set-goal unit-goal knight)
)
```

I have read it, not run it.

---

### 11

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have exactly 0 of `town-center`, those under construction included
>
> then:
>
> - set the strategic number `sn-camp-max-distance` to 255
> - set the strategic number `sn-maximum-town-size` to 255
> - set the strategic number `sn-mill-max-distance` to 255
> - set the strategic number `sn-maximum-food-drop-distance` to 30
> - set the strategic number `sn-wood-gatherer-percentage` to 100
> - set the strategic number `sn-food-gatherer-percentage` to 0
> - set the strategic number `sn-gold-gatherer-percentage` to 0
> - save 100 percent of the wood that comes in
> - set the goal `escrow-purpose-goal` to `town-center`
>
> Already defined in my file: `escrow-purpose-goal`.

**Vitruvius:** ```per
(defrule
	(building-type-count-total town-center == 0)
=>
	(set-strategic-number sn-camp-max-distance 255)
	(set-strategic-number sn-maximum-town-size 255)
	(set-strategic-number sn-mill-max-distance 255)
	(set-strategic-number sn-maximum-food-drop-distance 30)
	(set-strategic-number sn-wood-gatherer-percentage 100)
	(set-strategic-number sn-food-gatherer-percentage 0)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-escrow-percentage wood 100)
	(set-goal escrow-purpose-goal town-center)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 12

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(up-compare-goal temp-goal < -4)
> =>
> 	(up-modify-goal temp-goal3 c:* 6)
> 	(up-modify-goal temp-goal2 c:* 5)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `temp-goal` is below -4

then:

- multiply the goal `temp-goal3` by 6
- multiply the goal `temp-goal2` by 5

`temp-goal`, `temp-goal3`, `temp-goal2`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 13

> **They ask:** Change one thing: it should ask whether I have less than 2000 gold.
>
> ```per
> (defrule
> 	(can-sell-commodity stone)
> 	(stone-amount > 750)
> 	(food-amount > 2000)
> 	(wood-amount > 2000)
> 	(gold-amount < 1000)
> 	(commodity-selling-price stone > 40)
> 	(building-type-count-total castle > 1)
> =>
> 	(sell-commodity stone)
> )
> ```

**Vitruvius:** ```per
(defrule
	(can-sell-commodity stone)
	(stone-amount > 750)
	(food-amount > 2000)
	(wood-amount > 2000)
	(gold-amount < 2000)
	(commodity-selling-price stone > 40)
	(building-type-count-total castle > 1)
=>
	(sell-commodity stone)
)
```

The condition was "I have less than 1000 gold". Only its number has changed, from 1000 to 2000.

---

### 14

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I am in the Feudal Age
> - I have at least 1000 food
> - at least one of these:
>   - I have less than 100 gold
>   - I have less than 100 wood
> - the market will buy a lot of food from me
>
> then:
>
> - write "excess food" on my own screen only
> - sell a lot of food

**Vitruvius:** ```per
(defrule
	(current-age == feudal-age)
	(food-amount >= 1000)
	(or
		(gold-amount < 100)
		(wood-amount < 100)
	)
	(can-sell-commodity food)
=>
	(chat-local-to-self "excess food")
	(sell-commodity food)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 15

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I am in the Feudal Age or later.
>
> ```per
> (defrule
> 	(current-age feudal-age)
> 	(goal g-need-siege gv-no)
> 	(game-time > 1200)
> 	(strategic-number 215 > 0)
> 	(goal g-tsa gv-off)
> =>
> 	(set-goal g-tsa gv-on)
> 	(chat-to-allies "We have military superiority.  Starting TSA.")
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age >= feudal-age)`.

```per
(defrule
	(current-age >= feudal-age)
	(goal g-need-siege gv-no)
	(game-time > 1200)
	(strategic-number 215 > 0)
	(goal g-tsa gv-off)
=>
	(set-goal g-tsa gv-on)
	(chat-to-allies "We have military superiority.  Starting TSA.")
)
```

I have read it, not run it.

---

### 16

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-current-age` is `gv-dark-up`
>
> then:
>
> - set the goal `gl-FC-type` to `2-villagers`
> - set the goal `gl-required-current-age-time` to 45
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-current-age`, `gv-dark-up`, `gl-FC-type`, `gl-required-current-age-time`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-dark-up)
=>
	(set-goal gl-FC-type 2-villagers)
	(set-goal gl-required-current-age-time 45)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 17

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(goal gl-strategy-control PICK-A-STRATEGY)
> 	(players-civ focus-player mayan)
> =>
> 	(set-goal gl-strategy-control FULL-HUSKS)
> 	(chat-to-player my-player-number "=> Husk")
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-strategy-control` is `PICK-A-STRATEGY`
- the focus player plays `mayan`

then:

- set the goal `gl-strategy-control` to `FULL-HUSKS`
- say "=> Husk" to my own player

`gl-strategy-control`, `PICK-A-STRATEGY`, `FULL-HUSKS`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 18

> **They ask:** Change one thing: it should ask whether I have more than 1100 gold.
>
> ```per
> (defrule
> 	(civ-selected gothic)
> 	(gold-amount > 1000)
> =>
> 	(set-goal gl-dm-allow-counter-skirms 0)
> 	(up-jump-rule 6)
> )
> ```

**Vitruvius:** ```per
(defrule
	(civ-selected gothic)
	(gold-amount > 1100)
=>
	(set-goal gl-dm-allow-counter-skirms 0)
	(up-jump-rule 6)
)
```

The condition was "I have more than 1000 gold". Only its number has changed, from 1000 to 1100.

---

### 19

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `attack-goal` is 1
> - the goal `strategy-goal` is `flush`
> - I am in the Castle Age or later
> - at least one of these:
>   - all of these:
>     - I have at least 6 of `spearman-line` alive
>     - `ri-pikeman` is open to my civilization and its requirements are met
>   - all of these:
>     - I have at least 12 of `militiaman-line` alive
>     - `ri-long-swordsman` is open to my civilization and its requirements are met
>
> then:
>
> - set the goal `attack-goal` to 0
>
> Already defined in my file: `attack-goal`, `strategy-goal`, `flush`.

**Vitruvius:** ```per
(defrule
	(goal attack-goal 1)
	(goal strategy-goal flush)
	(current-age >= castle-age)
	(or
		(and
			(unit-type-count spearman-line >= 6)
			(research-available ri-pikeman)
		)
		(and
			(unit-type-count militiaman-line >= 12)
			(research-available ri-long-swordsman)
		)
	)
=>
	(set-goal attack-goal 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 20

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-dark)
> 	(not (goal DOCK 0))
> 	(up-compare-goal gl-my-villager-count-total > 23)
> 	(food-amount > 460)
> 	(building-type-count-total town-center == 1)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 42)
> 	(set-strategic-number sn-wood-gatherer-percentage 58)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal gl-current-age gv-dark)
	(not (goal DOCK 0))
	(up-compare-goal gl-my-villager-count-total > 23)
	(food-amount > 460)
	(building-type-count-total town-center == 1)
=>
	(set-strategic-number sn-food-gatherer-percentage 42)
	(set-strategic-number sn-wood-gatherer-percentage 58)
)
```

I have read it, not run it.

---

### 21

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-strategy` is not `default`
> - the goal `gl-current-age` is at least `gv-feudal-up`
> - I have more than 500 wood
> - I have less than 200 food
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 60
> - set the strategic number `sn-wood-gatherer-percentage` to 40
> - set the strategic number `sn-gold-gatherer-percentage` to 0
> - set the strategic number `sn-stone-gatherer-percentage` to 0
>
> Already defined in my file: `gl-strategy`, `default`, `gl-current-age`, `gv-feudal-up`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-strategy != default)
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(wood-amount > 500)
	(food-amount < 200)
=>
	(set-strategic-number sn-food-gatherer-percentage 60)
	(set-strategic-number sn-wood-gatherer-percentage 40)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 22

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(up-compare-goal split-rule-goal != 29)
> =>
> 	(up-modify-sn sn-focus-player-number g:= closest-enemy-goal)
> 	(set-goal split-rule-goal 0)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `split-rule-goal` is not 29

then:

- set the strategic number `sn-focus-player-number` to what stands in the goal `closest-enemy-goal`
- set the goal `split-rule-goal` to 0

`split-rule-goal`, `closest-enemy-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 23

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(building-type-count-total blacksmith > 0)
> =>
> 	(set-strategic-number sn-mill-max-distance 35)
> 	(set-strategic-number sn-maximum-hunt-drop-distance 25)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(building-type-count-total blacksmith > 0)
=>
	(set-strategic-number sn-mill-max-distance 35)
	(set-strategic-number sn-maximum-hunt-drop-distance 25)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 24

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-feudal`
> - the strategic number `sn-maximum-town-size` is below 41
>
> then:
>
> - set the strategic number `sn-camp-max-distance` to 41
>
> Already defined in my file: `gl-current-age`, `gv-feudal`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal)
	(strategic-number sn-maximum-town-size < 41)
=>
	(set-strategic-number sn-camp-max-distance 41)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 25

> **They ask:** My AI script will not load since I added this rule. It should ask whether I am in the Castle Age or later.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(current-age castle-age)
> 	(goal save-wood-goal 0)
> 	(building-type-count-total town-center >= tc-level-four)
> 	(building-type-count-total siege-workshop < 1)
> 	(wood-amount >= 200)
> =>
> 	(set-goal increase-town-size-goal siege-workshop)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age >= castle-age)`.

```per
(defrule
	(goal increase-town-size-goal 0)
	(current-age >= castle-age)
	(goal save-wood-goal 0)
	(building-type-count-total town-center >= tc-level-four)
	(building-type-count-total siege-workshop < 1)
	(wood-amount >= 200)
=>
	(set-goal increase-town-size-goal siege-workshop)
	(enable-timer increase-town-size-timer 3)
)
```

I have read it, not run it.

---

### 26

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `g-age-status` is `gv-feudal-age`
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
=>
	(set-strategic-number sn-food-gatherer-percentage 55)
	(set-strategic-number sn-wood-gatherer-percentage 30)
	(set-strategic-number sn-gold-gatherer-percentage 10)
	(set-strategic-number sn-stone-gatherer-percentage 5)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 27

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal g-train-skirm gv-yes)
> 	(can-research ri-leather-archer-armor)
> =>
> 	(research ri-leather-archer-armor)
> 	(chat-to-allies "Researching leather archer armor.")
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `g-train-skirm` is `gv-yes`
- `ri-leather-archer-armor` can be researched now

then:

- research `ri-leather-archer-armor`
- say "Researching leather archer armor." to the allies

`g-train-skirm`, `gv-yes`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 28

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> 	(goal increase-town-size-goal 0)
> 	(goal strategy-goal flush)
> 	(goal unit-goal militiaman-line)
> 	(or
> 		(and
> 			(goal enemy-goal eagle-warrior)
> 			(current-age == feudal-age)
> 		)
> 		(and
> 			(research-completed ri-elite-skirmisher)
> 			(building-type-count-total town-center >= tc-level-two)
> 		)
> 	)
> 	(building-type-count-total barracks < 2)
> 	(building-type-count-total blacksmith > 0)
> 	(wood-amount >= 175)
> =>
> 	(set-goal increase-town-size-goal barracks)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(goal increase-town-size-goal 0)
	(goal strategy-goal flush)
	(goal unit-goal militiaman-line)
	(or
		(and
			(goal enemy-goal eagle-warrior)
			(current-age == feudal-age)
		)
		(and
			(research-completed ri-elite-skirmisher)
			(building-type-count-total town-center >= tc-level-two)
		)
	)
	(building-type-count-total barracks < 2)
	(building-type-count-total blacksmith > 0)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal barracks)
	(enable-timer increase-town-size-timer 3)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 29

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-mixed`
> - I am in the Dark Age
> - the game has lasted more than 60 seconds (1 minute)
> - the game has lasted less than 600 seconds (10 minutes)
> - some ally has sent taunt 33
> - the goal `strategy-goal` is `boom`
> - the goal `unit-goal` is `knight`
>
> then:
>
> - mark taunt 33 from the ally just found as heard
> - set the goal `nr-map-goal` to 1
> - say "full boom" to the allies
>
> Already defined in my file: `water-mixed`, `strategy-goal`, `boom`, `unit-goal`, `nr-map-goal`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
	(current-age == dark-age)
	(game-time > 60)
	(game-time < 600)
	(taunt-detected any-ally 33)
	(goal strategy-goal boom)
	(goal unit-goal knight)
=>
	(acknowledge-taunt this-any-ally 33)
	(set-goal nr-map-goal 1)
	(chat-to-allies "full boom")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 30

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(or
> 		(players-civ focus-player gothic)
> 		(or
> 			(players-civ focus-player malay)
> 			(players-civ focus-player celtic)
> 		)
> 	)
> 	(set-goal gl-advanced-archery slingers)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(up-compare-goal gl-current-age >= gv-castle-up)
	(or
		(players-civ focus-player gothic)
		(or
			(players-civ focus-player malay)
			(players-civ focus-player celtic)
		)
	)
=>
	(set-goal gl-advanced-archery slingers)
)
```

I have read it, not run it.

---

### 31

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have at least 1500 stone
> - at least one of these:
>   - at least one of these:
>     - I have less than 200 gold
>     - I have less than 200 wood
>   - I have less than 200 food
> - the market will buy a lot of stone from me
>
> then:
>
> - write "excess stone" on my own screen only
> - sell a lot of stone

**Vitruvius:** ```per
(defrule
	(stone-amount >= 1500)
	(or
		(or
			(gold-amount < 200)
			(wood-amount < 200)
		)
		(food-amount < 200)
	)
	(can-sell-commodity stone)
=>
	(chat-local-to-self "excess stone")
	(sell-commodity stone)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 32

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(up-compare-goal gl-stable-build-priority >= 0)
> 	(not (can-build stable))
> =>
> 	(set-goal gl-stable-build-priority -1)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-stable-build-priority` is at least 0
- this is not so:
  - `stable` can be built now

then:

- set the goal `gl-stable-build-priority` to -1

`gl-stable-build-priority`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 33

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(not (research-available ri-man-at-arms))
> 	(can-research ri-scale-mail)
> =>
> 	(research ri-scale-mail)
> 	(chat-to-allies "Researching scale mail armor.")
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(not (research-available ri-man-at-arms))
	(can-research ri-scale-mail)
=>
	(research ri-scale-mail)
	(chat-to-allies "Researching scale mail armor.")
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 34

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - `bombard-tower` is open to my civilization and its requirements are met
> - at least one of these:
>   - the strategic number `sn-minimum-water-body-size-for-dock` is at most `mixed-map-style`
>   - I have more than 0 of `wonder`, those under construction included
> - I have more than 40 civilians
> - the strategic number `sn-stone-gatherer-percentage` is below 10
>
> then:
>
> - set the strategic number `sn-stone-gatherer-percentage` to 10
>
> Already defined in my file: `mixed-map-style`.

**Vitruvius:** ```per
(defrule
	(building-available bombard-tower)
	(or
		(strategic-number sn-minimum-water-body-size-for-dock <= mixed-map-style)
		(building-type-count-total wonder > 0)
	)
	(civilian-population > 40)
	(strategic-number sn-stone-gatherer-percentage < 10)
=>
	(set-strategic-number sn-stone-gatherer-percentage 10)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 35

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I have exactly 1 of `town-center`, those under construction included.
>
> ```per
> (defrule
> 	(building-type-count-total town-center 1)
> 	(goal strategy-goal flush)
> 	(wood-amount < 130)
> 	(building-type-count-total farm > 17)
> 	(building-type-count-total mill < 2)
> 	(goal farming-goal 1)
> =>
> 	(set-goal farming-goal 0)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total town-center == 1)`.

```per
(defrule
	(building-type-count-total town-center == 1)
	(goal strategy-goal flush)
	(wood-amount < 130)
	(building-type-count-total farm > 17)
	(building-type-count-total mill < 2)
	(goal farming-goal 1)
=>
	(set-goal farming-goal 0)
)
```

I have read it, not run it.

---

### 36

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the game has lasted more than 25 seconds
> - the game has lasted less than 60 seconds (1 minute)
> - I have more than 0 finished `castle`
>
> then:
>
> - set the goal `unit-goal` to `my-unique-unit-line`
> - set the goal `control-goal` to 0
> - set the goal `ranged-unit-type-goal` to `archer`
> - set the goal `strategy-goal` to `boom`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `unit-goal`, `control-goal`, `ranged-unit-type-goal`, `strategy-goal`, `boom`.

**Vitruvius:** ```per
(defrule
	(game-time > 25)
	(game-time < 60)
	(building-type-count castle > 0)
=>
	(set-goal unit-goal my-unique-unit-line)
	(set-goal control-goal 0)
	(set-goal ranged-unit-type-goal archer)
	(set-goal strategy-goal boom)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 37

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal gl-eew-strategy-type plain-fast-imp)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(building-type-count-total siege-workshop == 0)
> 	(not (research-available imperial-age))
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 46)
> 	(set-strategic-number sn-wood-gatherer-percentage 38)
> 	(set-strategic-number sn-gold-gatherer-percentage 16)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-eew-strategy-type` is `plain-fast-imp`
- the goal `gl-current-age` is at least `gv-feudal-up`
- I have exactly 0 of `siege-workshop`, those under construction included
- this is not so:
  - `imperial-age` is open to my civilization and its requirements are met

then:

- set the strategic number `sn-food-gatherer-percentage` to 46
- set the strategic number `sn-wood-gatherer-percentage` to 38
- set the strategic number `sn-gold-gatherer-percentage` to 16

`gl-eew-strategy-type`, `plain-fast-imp`, `gl-current-age`, `gv-feudal-up`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 38

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(game-time > 30)
> 	(building-type-count-total mill > 0)
> 	(building-type-count-total lumber-camp < 1)
> 	(resource-found wood)
> 	(can-build lumber-camp)
> =>
> 	(build lumber-camp)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(game-time > 30)
	(building-type-count-total mill > 0)
	(building-type-count-total lumber-camp < 1)
	(resource-found wood)
	(can-build lumber-camp)
=>
	(build lumber-camp)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 39

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-current-age` is `gv-castle`
> - I have more than 2 finished `town-center`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 36
> - set the strategic number `sn-wood-gatherer-percentage` to 34
> - set the strategic number `sn-gold-gatherer-percentage` to 30
>
> Already defined in my file: `gl-current-age`, `gv-castle`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-castle)
	(building-type-count town-center > 2)
=>
	(set-strategic-number sn-food-gatherer-percentage 36)
	(set-strategic-number sn-wood-gatherer-percentage 34)
	(set-strategic-number sn-gold-gatherer-percentage 30)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 40

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal unit-goal gunpowder-class)
> 	(goal strategy-goal fast-imp)
> =>
> 	(up-jump-rule 7)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal unit-goal gunpowder-class)
	(goal strategy-goal fast-imp)
=>
	(up-jump-rule 7)
)
```

I have read it, not run it.

---

### 41

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - always
>
> then:
>
> - set the goal `gl-local-total` to `sheep`
> - set the goal `gl-local-last` to -1
> - set the goal `gl-remote-total` to -2
>
> Already defined in my file: `gl-local-total`, `sheep`, `gl-local-last`, `gl-remote-total`.

**Vitruvius:** ```per
(defrule
	(true)
=>
	(set-goal gl-local-total sheep)
	(set-goal gl-local-last -1)
	(set-goal gl-remote-total -2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 42

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age-time-for-farms > 100)
> 	(goal gl-FC-type gv-2-villagers)
> =>
> 	(set-goal gl-current-age-time-for-farms 100)
> 	(up-modify-goal gl-current-age-time-for-farms c:- farm-time-substraction)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age-time-for-farms` is above 100
- the goal `gl-FC-type` is `gv-2-villagers`

then:

- set the goal `gl-current-age-time-for-farms` to 100
- take `farm-time-substraction` from the goal `gl-current-age-time-for-farms`
- switch this rule off, so that it works only once

`gl-current-age-time-for-farms`, `gl-FC-type`, `gv-2-villagers`, `farm-time-substraction`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 43

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game has lasted more than 1 seconds
> - the strategic number `sn-minimum-water-body-size-for-dock` is not `land-map-style`
>
> then:
>
> - skip the next 15 rules of the file
>
> Already defined in my file: `land-map-style`.

**Vitruvius:** ```per
(defrule
	(game-time > 1)
	(strategic-number sn-minimum-water-body-size-for-dock != land-map-style)
=>
	(up-jump-rule 15)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 44

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the strategic number `sn-disable-villager-garrison` is not 1
>
> then:
>
> - set the strategic number `sn-disable-villager-garrison` to 1

**Vitruvius:** ```per
(defrule
	(strategic-number sn-disable-villager-garrison != 1)
=>
	(set-strategic-number sn-disable-villager-garrison 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 45

> **They ask:** Find the mistake in this rule, please. It should ask whether the game has lasted more than 2400 seconds (40 minutes).
>
> ```per
> (defrule
> 	(game-time 2400)
> 	(or
> 		(and
> 			(up-compare-goal gl-current-age <= gv-castle)
> 			(game-time > 2700)
> 		)
> 		(or
> 			(players-current-age focus-player == imperial-age)
> 			(game-time > 3000)
> 		)
> 	)
> =>
> 	(set-goal gl-strategy default)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 2400)`.

```per
(defrule
	(game-time > 2400)
	(or
		(and
			(up-compare-goal gl-current-age <= gv-castle)
			(game-time > 2700)
		)
		(or
			(players-current-age focus-player == imperial-age)
			(game-time > 3000)
		)
	)
=>
	(set-goal gl-strategy default)
)
```

I have read it, not run it.

---

### 46

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I am in the Castle Age or later
> - the strategic number `sn-minimum-water-body-size-for-dock` is `water-islands`
> - I have fewer than 61 civilians
> - the nearest stone lies at most 6 tiles from a drop site
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 18
> - set the strategic number `sn-wood-gatherer-percentage` to 53
> - set the strategic number `sn-gold-gatherer-percentage` to 24
> - set the strategic number `sn-stone-gatherer-percentage` to 4
>
> Already defined in my file: `water-islands`.

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
	(civilian-population < 61)
	(dropsite-min-distance stone <= 6)
=>
	(set-strategic-number sn-food-gatherer-percentage 18)
	(set-strategic-number sn-wood-gatherer-percentage 53)
	(set-strategic-number sn-gold-gatherer-percentage 24)
	(set-strategic-number sn-stone-gatherer-percentage 4)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 47

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(game-time < 10)
> 	(goal gl-current-age gv-dark)
> 	(up-compare-goal gl-rush-suitability-on-map <= LOW)
> =>
> 	(set-goal gl-strategy scorpion-boom)
> 	(set-goal gl-strategy-aggressiveness-level VERY-LOW)
> 	(set-goal gl-strategy-type FC2)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted less than 10 seconds
- the goal `gl-current-age` is `gv-dark`
- the goal `gl-rush-suitability-on-map` is at most `LOW`

then:

- set the goal `gl-strategy` to `scorpion-boom`
- set the goal `gl-strategy-aggressiveness-level` to `VERY-LOW`
- set the goal `gl-strategy-type` to `FC2`
- switch this rule off, so that it works only once

`gl-current-age`, `gv-dark`, `gl-rush-suitability-on-map`, `LOW`, `gl-strategy`, `scorpion-boom` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 48

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal gl-TC-lost YES)
> 	(building-type-count town-center == 0)
> 	(building-type-count-total town-center > 0)
> =>
> 	(set-strategic-number sn-percent-building-cancellation 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-TC-lost YES)
	(building-type-count town-center == 0)
	(building-type-count-total town-center > 0)
=>
	(set-strategic-number sn-percent-building-cancellation 1)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 49

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `g-age-status` is `gv-dark-age`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 100
> - set the strategic number `sn-wood-gatherer-percentage` to 0
> - set the strategic number `sn-gold-gatherer-percentage` to 0
> - set the strategic number `sn-stone-gatherer-percentage` to 0
>
> Already defined in my file: `g-age-status`, `gv-dark-age`.

**Vitruvius:** ```per
(defrule
	(goal g-age-status gv-dark-age)
=>
	(set-strategic-number sn-food-gatherer-percentage 100)
	(set-strategic-number sn-wood-gatherer-percentage 0)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 50

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(research-completed ri-scale-mail)
> 	(can-research ri-forging)
> 	(research ri-forging)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(research-completed ri-scale-mail)
	(can-research ri-forging)
=>
	(research ri-forging)
)
```

I have read it, not run it.

---

### 51

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game has lasted more than 2100 seconds (35 minutes)
> - I have more than 0 finished `town-center`
>
> then:
>
> - skip the next 21 rules of the file
> - set the strategic number `sn-cap-civilian-explorers` to 0
> - set the strategic number `sn-percent-civilian-explorers` to 0

**Vitruvius:** ```per
(defrule
	(game-time > 2100)
	(building-type-count town-center > 0)
=>
	(up-jump-rule 21)
	(set-strategic-number sn-cap-civilian-explorers 0)
	(set-strategic-number sn-percent-civilian-explorers 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 52

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(can-sell-commodity wood)
> 	(commodity-selling-price wood > 40)
> =>
> 	(sell-commodity wood)
> 	(sell-commodity wood)
> 	(sell-commodity wood)
> 	(sell-commodity wood)
> 	(sell-commodity wood)
> 	(sell-commodity wood)
> 	(sell-commodity wood)
> 	(sell-commodity wood)
> 	(sell-commodity wood)
> 	(sell-commodity wood)
> 	(sell-commodity wood)
> 	(sell-commodity wood)
> 	(sell-commodity wood)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the market will buy a lot of wood from me
- the market pays more than 40 gold for wood

then:

- sell a lot of wood
- sell a lot of wood
- sell a lot of wood
- sell a lot of wood
- sell a lot of wood
- sell a lot of wood
- sell a lot of wood
- sell a lot of wood
- sell a lot of wood
- sell a lot of wood
- sell a lot of wood
- sell a lot of wood
- sell a lot of wood
- switch this rule off, so that it works only once

---

### 53

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(or
> 		(up-compare-goal gl-my-villager-count-total > 24)
> 		(up-compare-goal gl-strategy-type <= controlled-flush)
> 	)
> 	(up-compare-goal gl-my-villager-count-total > 19)
> 	(goal gl-current-age gv-dark)
> 	(strategic-number sn-enable-training-queue == 1)
> =>
> 	(set-strategic-number sn-enable-training-queue 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(or
		(up-compare-goal gl-my-villager-count-total > 24)
		(up-compare-goal gl-strategy-type <= controlled-flush)
	)
	(up-compare-goal gl-my-villager-count-total > 19)
	(goal gl-current-age gv-dark)
	(strategic-number sn-enable-training-queue == 1)
=>
	(set-strategic-number sn-enable-training-queue 0)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 54

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I am later than the Dark Age
> - I have fewer than 100 of `villager`, those in training included
> - `villager` can be trained now
>
> then:
>
> - train `villager`

**Vitruvius:** ```per
(defrule
	(current-age > dark-age)
	(unit-type-count-total villager < 100)
	(can-train villager)
=>
	(train villager)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 55

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I have more than 1 of `castle`, those under construction included.
>
> ```per
> (defrule
> 	(building-type-count-total castle 1)
> =>
> 	(set-goal unit-goal my-unique-unit-line)
> 	(set-goal ranged-unit-type-goal uu)
> 	(set-goal control-goal 0)
> 	(set-goal uu-up-goal 1)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total castle > 1)`.

```per
(defrule
	(building-type-count-total castle > 1)
=>
	(set-goal unit-goal my-unique-unit-line)
	(set-goal ranged-unit-type-goal uu)
	(set-goal control-goal 0)
	(set-goal uu-up-goal 1)
)
```

I have read it, not run it.

---

### 56

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - some enemy plays `gothic`
> - the constant `gv-maximum-age` is `imperial-age`
> - the goal `gl-advanced-archery` is `heavy-archers`
> - `ri-chemistry` is researched
>
> then:
>
> - set the goal `gl-advanced-archery` to `heavy-cannoneers`
>
> Already defined in my file: `gv-maximum-age`, `gl-advanced-archery`, `heavy-archers`, `heavy-cannoneers`.

**Vitruvius:** ```per
(defrule
	(players-civ any-enemy gothic)
	(up-compare-const gv-maximum-age == imperial-age)
	(goal gl-advanced-archery heavy-archers)
	(research-completed ri-chemistry)
=>
	(set-goal gl-advanced-archery heavy-cannoneers)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 57

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(taunt-detected any-ally 31)
> 	(strategic-number sn-focus-player-number > 0)
> 	(players-building-type-count focus-player castle > 0)
> 	(or
> 		(players-building-type-count focus-player castle > 1)
> 		(players-building-type-count focus-player stone-wall-line > 10)
> 	)
> 	(unit-type-count trebuchet-set < 1)
> 	(unit-type-count battering-ram-line < 2)
> =>
> 	(acknowledge-taunt this-any-ally 31)
> 	(chat-to-player this-any-ally "2")
> )
> ```

**Vitruvius:** When all of this is true:

- some ally has sent taunt 31
- the strategic number `sn-focus-player-number` is above 0
- the focus player has more than 0 of `castle`, as far as I have seen
- at least one of these:
  - the focus player has more than 1 of `castle`, as far as I have seen
  - the focus player has more than 10 of `stone-wall-line`, as far as I have seen
- I have fewer than 1 of `trebuchet-set` alive
- I have fewer than 2 of `battering-ram-line` alive

then:

- mark taunt 31 from the ally just found as heard
- say "2" to the ally just found

---

### 58

> **They ask:** Change one thing: it should ask whether I have exactly 4 of `town-center`, those under construction included.
>
> ```per
> (defrule
> 	(current-age == castle-age)
> 	(current-age-time >= 240)
> 	(current-age-time < 600)
> 	(building-type-count-total town-center == 2)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 37)
> 	(set-strategic-number sn-wood-gatherer-percentage 42)
> 	(set-strategic-number sn-gold-gatherer-percentage 21)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age == castle-age)
	(current-age-time >= 240)
	(current-age-time < 600)
	(building-type-count-total town-center == 4)
=>
	(set-strategic-number sn-food-gatherer-percentage 37)
	(set-strategic-number sn-wood-gatherer-percentage 42)
	(set-strategic-number sn-gold-gatherer-percentage 21)
)
```

The condition was "I have exactly 2 of `town-center`, those under construction included". Only its number has changed, from 2 to 4.

---

### 59

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
> - the random number is at least 40
> - at least one of these:
>   - the goal `position-goal` is `pocket`
>   - the goal `nr-map-goal` is 1
> - the game has lasted more than 13 seconds
>
> then:
>
> - set the goal `unit-goal` to `my-unique-unit-line`
> - set the goal `control-goal` to 0
> - set the goal `strategy-goal` to `boom`
> - set the goal `ranged-unit-type-goal` to `archer`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `water-islands`, `position-goal`, `pocket`, `nr-map-goal`, `unit-goal`, `control-goal`, `strategy-goal`, `boom`, `ranged-unit-type-goal`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(random-number >= 40)
	(or
		(goal position-goal pocket)
		(goal nr-map-goal 1)
	)
	(game-time > 13)
=>
	(set-goal unit-goal my-unique-unit-line)
	(set-goal control-goal 0)
	(set-goal strategy-goal boom)
	(set-goal ranged-unit-type-goal archer)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 60

> **They ask:** My AI script will not load since I added this rule. It should ask whether I have less than 200 gold.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-feudal-up)
> 	(up-compare-goal gl-strategy-type > controlled-flush)
> 	(up-compare-goal gl-trade-unit-count-total < 10)
> 	(gold-amount 200)
> =>
> 	(set-goal gl-nothing-caravan-status take-late)
> )
> ```

**Vitruvius:** `gold-amount` lacks its comparison. It has to say how it compares: `(gold-amount < 200)`.

```per
(defrule
	(goal gl-current-age gv-feudal-up)
	(up-compare-goal gl-strategy-type > controlled-flush)
	(up-compare-goal gl-trade-unit-count-total < 10)
	(gold-amount < 200)
=>
	(set-goal gl-nothing-caravan-status take-late)
)
```

I have read it, not run it.

---

### 61

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-DRUSH` is `YES`
> - not all of these together:
>   - the goal `gl-food-villagers` is above 11
>   - all of these:
>     - the goal `gl-strategy-type` is at least `FC`
>     - the goal `gl-wood-villagers` is below 7
> - the goal `gl-food-villagers` is above 9
> - the goal `gl-food-villagers` is below 17
>
> then:
>
> - skip the next 8 rules of the file
>
> Already defined in my file: `gl-DRUSH`, `YES`, `gl-food-villagers`, `gl-strategy-type`, `FC`, `gl-wood-villagers`.

**Vitruvius:** ```per
(defrule
	(goal gl-DRUSH YES)
	(nand
		(up-compare-goal gl-food-villagers > 11)
		(and
			(up-compare-goal gl-strategy-type >= FC)
			(up-compare-goal gl-wood-villagers < 7)
		)
	)
	(up-compare-goal gl-food-villagers > 9)
	(up-compare-goal gl-food-villagers < 17)
=>
	(up-jump-rule 8)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 62

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(goal gl-enable-camels 3)
> 	(up-compare-goal gl-strategy != krush)
> 	(building-type-count stable > 0)
> 	(up-compare-goal gl-enemy-cavalry-count > 5)
> 	(unit-type-count-total camel-line g:< gl-enemy-cavalry-count)
> 	(game-time < 2700)
> =>
> 	(up-modify-goal gl-food-gp-points c:+ 45)
> 	(up-modify-goal gl-wood-gp-points c:+ 10)
> 	(up-modify-goal gl-gold-gp-points c:+ 45)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-enable-camels` is 3
- the goal `gl-strategy` is not `krush`
- I have more than 0 finished `stable`
- the goal `gl-enemy-cavalry-count` is above 5
- I have fewer than what stands in the goal `gl-enemy-cavalry-count` of `camel-line`, those in training included
- the game has lasted less than 2700 seconds (45 minutes)

then:

- add 45 to the goal `gl-food-gp-points`
- add 10 to the goal `gl-wood-gp-points`
- add 45 to the goal `gl-gold-gp-points`

`gl-enable-camels`, `gl-strategy`, `krush`, `gl-enemy-cavalry-count`, `gl-food-gp-points`, `gl-wood-gp-points` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 63

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-dark-up)
> 	(gold-amount == 100)
> 	(strategic-number sn-gold-gatherer-percentage == 0)
> =>
> 	(set-strategic-number sn-maximum-gold-drop-distance 20)
> 	(set-strategic-number sn-gold-gatherer-percentage 5)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-dark-up)
	(gold-amount == 100)
	(strategic-number sn-gold-gatherer-percentage == 0)
=>
	(set-strategic-number sn-maximum-gold-drop-distance 20)
	(set-strategic-number sn-gold-gatherer-percentage 5)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 64

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the strategic number `sn-number-civilian-militia` is not 0
> - the goal `forward-threat-goal` is above 0
> - at least one of these:
>   - at least one of these:
>     - the goal `temp-goal7` is above 5
>     - at least one of these:
>       - the focus player has more than 0 of `palisade-wall`, as far as I have seen
>       - the focus player has more than 2 of `watch-tower`, as far as I have seen
>   - at least one of these:
>     - the focus player has more than 0 of `stone-wall`, as far as I have seen
>     - the focus player has more than 0 of `gate`, as far as I have seen
>
> then:
>
> - set the strategic number `sn-allow-civilian-offense` to 0
> - set the strategic number `sn-number-civilian-militia` to 0
>
> Already defined in my file: `forward-threat-goal`, `temp-goal7`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-number-civilian-militia != 0)
	(up-compare-goal forward-threat-goal > 0)
	(or
		(or
			(up-compare-goal temp-goal7 > 5)
			(or
				(players-building-type-count focus-player palisade-wall > 0)
				(players-building-type-count focus-player watch-tower > 2)
			)
		)
		(or
			(players-building-type-count focus-player stone-wall > 0)
			(players-building-type-count focus-player gate > 0)
		)
	)
=>
	(set-strategic-number sn-allow-civilian-offense 0)
	(set-strategic-number sn-number-civilian-militia 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 65

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(unit-type-count-total villager < twenty-five-percent-pop)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 40)
> 	(set-strategic-number sn-wood-gatherer-percentage 50)
> 	(set-strategic-number sn-gold-gatherer-percentage 8)
> 	(set-strategic-number sn-stone-gatherer-percentage 3)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(unit-type-count-total villager < twenty-five-percent-pop)
=>
	(set-strategic-number sn-food-gatherer-percentage 40)
	(set-strategic-number sn-wood-gatherer-percentage 50)
	(set-strategic-number sn-gold-gatherer-percentage 8)
	(set-strategic-number sn-stone-gatherer-percentage 3)
)
```

I have read it, not run it.

---

### 66

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I have found stone
> - I am in the Feudal Age or later
> - the nearest stone lies more than 10 tiles from a drop site
> - the nearest stone lies less than 255 tiles from a drop site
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
	(resource-found stone)
	(current-age >= feudal-age)
	(dropsite-min-distance stone > 10)
	(dropsite-min-distance stone < 255)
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

### 67

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal unit-goal my-unique-unit-line)
> 	(building-type-count-total castle == 0)
> 	(building-type-count watch-tower != 2)
> 	(building-type-count gate == 0)
> 	(goal nr-map-goal -1)
> 	(unit-type-count villager-stone > 0)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `unit-goal` is `my-unique-unit-line`
- I have exactly 0 of `castle`, those under construction included
- I have not exactly 2 finished `watch-tower`
- I have exactly 0 finished `gate`
- the goal `nr-map-goal` is -1
- I have more than 0 of `villager-stone` alive

then:

- skip the next rule of the file

`unit-goal`, `nr-map-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 68

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal CASTLE 0)
> 	(goal gl-strategy default)
> 	(building-type-count-total castle == 0)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(up-compare-const gv-michi-style != 1)
> =>
> 	(set-goal gl-advanced-archery heavy-archers)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal CASTLE 0)
	(goal gl-strategy default)
	(building-type-count-total castle == 0)
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(up-compare-const gv-michi-style != 1)
=>
	(set-goal gl-advanced-archery heavy-archers)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 69

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is `land-map-style`
> - the goal `gl-DRUSH` is `YES`
> - the goal `gl-DRUSH-CONTROL` is `MILITIAS-DONE`
> - I have fewer than 1 of `scout-unit` alive
> - the target player has more than 0 buildings
>
> then:
>
> - set the strategic number `sn-number-explore-groups` to 0
> - set the strategic number `sn-total-number-explorers` to 0
> - call back the scouting soldiers
> - switch this rule off, so that it works only once
>
> Already defined in my file: `land-map-style`, `gl-DRUSH`, `YES`, `gl-DRUSH-CONTROL`, `MILITIAS-DONE`, `scout-unit`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock == land-map-style)
	(goal gl-DRUSH YES)
	(goal gl-DRUSH-CONTROL MILITIAS-DONE)
	(unit-type-count scout-unit < 1)
	(players-building-count target-player > 0)
=>
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-total-number-explorers 0)
	(up-reset-scouts)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 70

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(or
> 		(and
> 			(strategic-number sn-max-town-size < 40)
> 			(goal increase-town-size-goal 2)
> 		)
> 		(goal increase-town-size-goal house)
> 	)
> =>
> 	(set-goal increase-town-size-goal 0)
> 	(disable-timer increase-town-size-timer)
> )
> ```

**Vitruvius:** `sn-max-town-size` is not a strategic number. It is called `sn-maximum-town-size`.

```per
(defrule
	(or
		(and
			(strategic-number sn-maximum-town-size < 40)
			(goal increase-town-size-goal 2)
		)
		(goal increase-town-size-goal house)
	)
=>
	(set-goal increase-town-size-goal 0)
	(disable-timer increase-town-size-timer)
)
```

I have read it, not run it.

---

[Next page](rules_v1_02.md)
