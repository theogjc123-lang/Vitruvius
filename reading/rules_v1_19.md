# For the next class: real rules of real AIs, to read, write, change and mend, page 19 of 25

### 1276

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I have fewer than 4 of `battering-ram-line`, those in training included
> - I have more than 7 of `mangonel-line`, those in training included
> - `battering-ram-line` can be trained now
>
> then:
>
> - train `battering-ram-line`

**Vitruvius:** ```per
(defrule
	(unit-type-count-total battering-ram-line < 4)
	(unit-type-count-total mangonel-line > 7)
	(can-train battering-ram-line)
=>
	(train battering-ram-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1277

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(up-compare-goal strategy-goal != boom)
> 	(goal unit-goal knight)
> 	(dropsite-min-distance stone <= 6)
> 	(building-type-count-total town-center == tc-level-three)
> 	(up-compare-goal control-goal != my-unique-unit-line)
> 	(civilian-population < 100)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 47)
> 	(set-strategic-number sn-wood-gatherer-percentage 26)
> 	(set-strategic-number sn-gold-gatherer-percentage 24)
> 	(set-strategic-number sn-stone-gatherer-percentage 2)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `strategy-goal` is not `boom`
- the goal `unit-goal` is `knight`
- the nearest stone lies at most 6 tiles from a drop site
- I have exactly `tc-level-three` of `town-center`, those under construction included
- the goal `control-goal` is not `my-unique-unit-line`
- I have fewer than 100 civilians

then:

- set the strategic number `sn-food-gatherer-percentage` to 47
- set the strategic number `sn-wood-gatherer-percentage` to 26
- set the strategic number `sn-gold-gatherer-percentage` to 24
- set the strategic number `sn-stone-gatherer-percentage` to 2

`strategy-goal`, `boom`, `unit-goal`, `tc-level-three`, `control-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1278

> **They ask:** Change one thing: it should ask whether the game has lasted more than 15 seconds.
>
> ```per
> (defrule
> 	(current-age == dark-age)
> 	(game-time > 16)
> 	(goal strategy-goal rush)
> 	(goal unit-goal monk)
> 	(goal position-goal pocket)
> 	(building-type-count gate > 0)
> =>
> 	(set-goal strategy-goal boom)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age == dark-age)
	(game-time > 15)
	(goal strategy-goal rush)
	(goal unit-goal monk)
	(goal position-goal pocket)
	(building-type-count gate > 0)
=>
	(set-goal strategy-goal boom)
)
```

The condition was "the game has lasted more than 16 seconds". Only its number has changed, from 16 to 15.

---

### 1279

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have fewer than 7 of `mangonel-line`, those in training included
> - at least one of these:
>   - the goal `gl-enemy-archery-count` is above 7
>   - the goal `gl-enemy-gunpowder-count` is above 7
> - `mangonel-line` can be trained now
>
> then:
>
> - train `mangonel-line`
>
> Already defined in my file: `gl-enemy-archery-count`, `gl-enemy-gunpowder-count`.

**Vitruvius:** ```per
(defrule
	(unit-type-count-total mangonel-line < 7)
	(or
		(up-compare-goal gl-enemy-archery-count > 7)
		(up-compare-goal gl-enemy-gunpowder-count > 7)
	)
	(can-train mangonel-line)
=>
	(train mangonel-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1280

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum_water-body-size-for-dock < water-islands)
> 	(goal train-civ-goal -1)
> 	(or
> 		(and
> 			(unit-type-count-total trebuchet-set > 0)
> 			(or
> 				(unit-type-count-total trebuchet-set > 2)
> 				(goal enemy-fortifications-goal -1)
> 			)
> 		)
> 		(unit-type-count battering-ram-line > 5)
> 	)
> 	(civilian-population < 90)
> =>
> 	(set-goal train-civ-goal 1)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(goal train-civ-goal -1)
	(or
		(and
			(unit-type-count-total trebuchet-set > 0)
			(or
				(unit-type-count-total trebuchet-set > 2)
				(goal enemy-fortifications-goal -1)
			)
		)
		(unit-type-count battering-ram-line > 5)
	)
	(civilian-population < 90)
=>
	(set-goal train-civ-goal 1)
)
```

I have read it, not run it.

---

### 1281

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I have more than 0 finished `town-center`
> - the goal `increase-town-size-goal` is 0
> - the goal `unit-goal` is `monk`
> - at least one of these:
>   - all of these:
>     - I have fewer than 3 of `monastery`, those under construction included
>     - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
>   - all of these:
>     - I am in the Imperial Age
>     - I have been in this age for more than 180 seconds (3 minutes)
> - the goal `save-wood-goal` is 0
> - I have fewer than 5 of `monastery`, those under construction included
> - `monastery` can be built now
>
> then:
>
> - build `monastery`
> - set the goal `increase-town-size-goal` to 2
>
> Already defined in my file: `increase-town-size-goal`, `unit-goal`, `water-islands`, `save-wood-goal`.

**Vitruvius:** ```per
(defrule
	(building-type-count town-center > 0)
	(goal increase-town-size-goal 0)
	(goal unit-goal monk)
	(or
		(and
			(building-type-count-total monastery < 3)
			(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
		)
		(and
			(current-age == imperial-age)
			(current-age-time > 180)
		)
	)
	(goal save-wood-goal 0)
	(building-type-count-total monastery < 5)
	(can-build monastery)
=>
	(build monastery)
	(set-goal increase-town-size-goal 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1282

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(or
> 		(goal unit-goal archer)
> 		(goal unit-goal cavalry-archer)
> 	)
> 	(goal strategy-goal boom)
> 	(building-type-count-total town-center >= tc-level-three)
> 	(or
> 		(building-type-count-total archery-range < 3)
> 		(building-type-count-total town-center >= tc-level-four)
> 	)
> 	(building-type-count-total archery-range < 5)
> 	(wood-amount >= 175)
> =>
> 	(set-goal increase-town-size-goal archery-range)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `increase-town-size-goal` is 0
- at least one of these:
  - the goal `unit-goal` is `archer`
  - the goal `unit-goal` is `cavalry-archer`
- the goal `strategy-goal` is `boom`
- I have at least `tc-level-three` of `town-center`, those under construction included
- at least one of these:
  - I have fewer than 3 of `archery-range`, those under construction included
  - I have at least `tc-level-four` of `town-center`, those under construction included
- I have fewer than 5 of `archery-range`, those under construction included
- I have at least 175 wood

then:

- set the goal `increase-town-size-goal` to `archery-range`
- start the timer `increase-town-size-timer` with 3 seconds

`increase-town-size-goal`, `unit-goal`, `strategy-goal`, `boom`, `tc-level-three`, `tc-level-four` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1283

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(true)
> =>
> 	(set-goal g-allow-building gv-no)
> 	(set-goal g-allow-research gv-no)
> 	(set-goal g-allow-training gv-no)
> 	(set-goal g-enable-auto-resource-distribution gv-no)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(true)
=>
	(set-goal g-allow-building gv-no)
	(set-goal g-allow-research gv-no)
	(set-goal g-allow-training gv-no)
	(set-goal g-enable-auto-resource-distribution gv-no)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1284

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the game has lasted more than 1800 seconds (30 minutes)
> - I have less than 500 food
> - I have more than 450 wood
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 60
> - set the strategic number `sn-wood-gatherer-percentage` to 18
> - set the strategic number `sn-gold-gatherer-percentage` to 18
> - set the strategic number `sn-stone-gatherer-percentage` to 4

**Vitruvius:** ```per
(defrule
	(game-time > 1800)
	(food-amount < 500)
	(wood-amount > 450)
=>
	(set-strategic-number sn-food-gatherer-percentage 60)
	(set-strategic-number sn-wood-gatherer-percentage 18)
	(set-strategic-number sn-gold-gatherer-percentage 18)
	(set-strategic-number sn-stone-gatherer-percentage 4)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1285

> **They ask:** My AI script will not load since I added this rule. It should ask whether the game has lasted more than 1200 seconds (20 minutes).
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(building-type-count castle == 0)
> 	(game-time 1200)
> 	(goal gl-advanced-archery 0)
> 	(current-age != imperial-age)
> 	(goal gl-current-age gv-imperial)
> =>
> 	(set-goal gl-advanced-archery heavy-archers)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 1200)`.

```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(building-type-count castle == 0)
	(game-time > 1200)
	(goal gl-advanced-archery 0)
	(current-age != imperial-age)
	(goal gl-current-age gv-imperial)
=>
	(set-goal gl-advanced-archery heavy-archers)
)
```

I have read it, not run it.

---

### 1286

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-current-age` is `gv-castle`
> - the goal `gl-my-villager-count` is above 90
> - `imperial-age` is open to my civilization and its requirements are met
> - I have less than 800 gold
> - the goal `gl-available-food-amount` is above 1300
>
> then:
>
> - take 10 from the goal `gl-food-gp-points`
>
> Already defined in my file: `gl-current-age`, `gv-castle`, `gl-my-villager-count`, `gl-available-food-amount`, `gl-food-gp-points`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-castle)
	(up-compare-goal gl-my-villager-count > 90)
	(research-available imperial-age)
	(gold-amount < 800)
	(up-compare-goal gl-available-food-amount > 1300)
=>
	(up-modify-goal gl-food-gp-points c:- 10)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1287

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(unit-type-count-total galley-line > 11)
> 	(or
> 		(up-compare-goal gl-target-navy-count < 3)
> 		(unit-type-count-total galley-line > 17)
> 	)
> 	(up-compare-goal gl-target-navy-count < 7)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** When all of this is true:

- I have more than 11 of `galley-line`, those in training included
- at least one of these:
  - the goal `gl-target-navy-count` is below 3
  - I have more than 17 of `galley-line`, those in training included
- the goal `gl-target-navy-count` is below 7

then:

- skip the next rule of the file

`gl-target-navy-count`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 1288

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(research-completed ri-scale-mail)
> 	(can-research ri-forging)
> =>
> 	(research ri-forging)
> 	(chat-to-allies "Researching forging.")
> )
> ```

**Vitruvius:** ```per
(defrule
	(research-completed ri-scale-mail)
	(can-research ri-forging)
=>
	(research ri-forging)
	(chat-to-allies "Researching forging.")
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1289

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I have less than 50 food
> - `ri-loom` can be researched now
>
> then:
>
> - research `ri-loom`
> - write "Researching loom." on my own screen only

**Vitruvius:** ```per
(defrule
	(food-amount < 50)
	(can-research ri-loom)
=>
	(research ri-loom)
	(chat-local-to-self "Researching loom.")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1290

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy-class basic-class)
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(goal gl-advanced-infantry heavy-swordsmen)
> 	(building-type-count castle > 1)
> 	(research-completed my-unique-unit-upgrade)
> 	(set-goal gl-advanced-infantry 0)
> 	(set-goal CASTLE 2)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy-class basic-class)
	(up-compare-goal gl-current-age >= gv-castle)
	(goal gl-advanced-infantry heavy-swordsmen)
	(building-type-count castle > 1)
	(research-completed my-unique-unit-upgrade)
=>
	(set-goal gl-advanced-infantry 0)
	(set-goal CASTLE 2)
)
```

I have read it, not run it.

---

### 1291

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `g-age-status` is `gv-advancing-to-feudal`
> - I have more than 1 of `barracks`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 55
> - set the strategic number `sn-wood-gatherer-percentage` to 35
> - set the strategic number `sn-gold-gatherer-percentage` to 10
> - set the strategic number `sn-stone-gatherer-percentage` to 0
>
> Already defined in my file: `g-age-status`, `gv-advancing-to-feudal`.

**Vitruvius:** ```per
(defrule
	(goal g-age-status gv-advancing-to-feudal)
	(building-type-count-total barracks > 1)
=>
	(set-strategic-number sn-food-gatherer-percentage 55)
	(set-strategic-number sn-wood-gatherer-percentage 35)
	(set-strategic-number sn-gold-gatherer-percentage 10)
	(set-strategic-number sn-stone-gatherer-percentage 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1292

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal SLING 0)
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(or
> 		(wood-amount > 430)
> 		(gold-amount > 400)
> 	)
> 	(current-age-time > 120)
> =>
> 	(set-goal gl-strategy krush)
> 	(set-goal TC -1)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `SLING` is 0
- the goal `gl-current-age` is at least `gv-castle`
- at least one of these:
  - I have more than 430 wood
  - I have more than 400 gold
- I have been in this age for more than 120 seconds (2 minutes)

then:

- set the goal `gl-strategy` to `krush`
- set the goal `TC` to -1

`SLING`, `gl-current-age`, `gv-castle`, `gl-strategy`, `krush`, `TC`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1293

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(up-compare-const gv-FFA-like-game == 1)
> 	(goal gl-current-age gv-castle)
> 	(current-age-time < 400)
> 	(building-type-count-total siege-workshop == 0)
> =>
> 	(up-modify-sn sn-food-gatherer-percentage c:- 3)
> 	(up-modify-sn sn-wood-gatherer-percentage c:- 2)
> 	(up-modify-sn sn-gold-gatherer-percentage c:+ 5)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(up-compare-const gv-FFA-like-game == 1)
	(goal gl-current-age gv-castle)
	(current-age-time < 400)
	(building-type-count-total siege-workshop == 0)
=>
	(up-modify-sn sn-food-gatherer-percentage c:- 3)
	(up-modify-sn sn-wood-gatherer-percentage c:- 2)
	(up-modify-sn sn-gold-gatherer-percentage c:+ 5)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1294

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `second-enemy-goal` is not -1
>
> then:
>
> - set the goal `temp-goal` to the strategic number `sn-focus-player-number`
> - set the strategic number `sn-focus-player-number` to what stands in the goal `second-enemy-goal`
>
> Already defined in my file: `second-enemy-goal`, `temp-goal`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal second-enemy-goal != -1)
=>
	(up-modify-goal temp-goal s:= sn-focus-player-number)
	(up-modify-sn sn-focus-player-number g:= second-enemy-goal)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1295

> **They ask:** My AI script will not load since I added this rule. It should ask whether the game has lasted more than 3600 seconds (60 minutes).
>
> ```per
> (defrule
> 	(game-time 3600)
> 	(dropsite-min-distance gold == -1)
> 	(dropsite-min-distance stone == -1)
> 	(dropsite-min-distance wood == -1)
> =>
> 	(set-strategic-number sn-dropsite-separation-distance 50)
> 	(disable-self)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 3600)`.

```per
(defrule
	(game-time > 3600)
	(dropsite-min-distance gold == -1)
	(dropsite-min-distance stone == -1)
	(dropsite-min-distance wood == -1)
=>
	(set-strategic-number sn-dropsite-separation-distance 50)
	(disable-self)
)
```

I have read it, not run it.

---

### 1296

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-fixed-eco-balancing` is `NO`
> - I play `mayan`
> - the goal `gl-enemy-cavalry-count` is below 5
> - the goal `gl-enemy-cataphract-count` is below 5
> - the game has lasted less than 1200 seconds (20 minutes)
> - I have more than 5000 food
>
> then:
>
> - set the goal `gl-food-gp-points` to 0
>
> Already defined in my file: `gl-fixed-eco-balancing`, `NO`, `gl-enemy-cavalry-count`, `gl-enemy-cataphract-count`, `gl-food-gp-points`.

**Vitruvius:** ```per
(defrule
	(goal gl-fixed-eco-balancing NO)
	(civ-selected mayan)
	(up-compare-goal gl-enemy-cavalry-count < 5)
	(up-compare-goal gl-enemy-cataphract-count < 5)
	(game-time < 1200)
	(food-amount > 5000)
=>
	(set-goal gl-food-gp-points 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1297

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(or
> 		(military-population > 200)
> 		(or
> 			(and
> 				(military-population > 190)
> 				(players-military-population every-enemy < 170)
> 			)
> 			(or
> 				(and
> 					(military-population > 180)
> 					(players-military-population every-enemy < 160)
> 				)
> 				(and
> 					(military-population > 170)
> 					(players-military-population every-enemy < 150)
> 				)
> 			)
> 		)
> 	)
> =>
> 	(set-strategic-number 215 2)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - I have more than 200 military units
  - at least one of these:
    - all of these:
      - I have more than 190 military units
      - every enemy has fewer than 170 soldiers
    - at least one of these:
      - all of these:
        - I have more than 180 military units
        - every enemy has fewer than 160 soldiers
      - all of these:
        - I have more than 170 military units
        - every enemy has fewer than 150 soldiers

then:

- set the strategic number `215` to 2

---

### 1298

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(goal combi 1)
> 	(goal university-techs 1)
> 	(building-type-count-total watch-tower > 1)
> 	(can-research-with-escrow ri-guard-tower)
> =>
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(release-escrow stone)
> 	(research ri-guard-tower)
> 	(chat-local-to-self "research guard tower")
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(goal combi 1)
	(goal university-techs 1)
	(building-type-count-total watch-tower > 1)
	(can-research-with-escrow ri-guard-tower)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-guard-tower)
	(chat-local-to-self "research guard tower")
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1299

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-next-villager-target` is `food`
> - the goal `gl-food-villagers` is at most 6
>
> then:
>
> - nothing
>
> Already defined in my file: `gl-next-villager-target`, `gl-food-villagers`.

**Vitruvius:** ```per
(defrule
	(goal gl-next-villager-target food)
	(up-compare-goal gl-food-villagers <= 6)
=>
	(do-nothing)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1300

> **They ask:** My AI script will not load since I added this rule. It should ask whether I have exactly 1 of `town-center`, those under construction included.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-castle)
> 	(current-age-time >= 240)
> 	(building-type-count-total town-center 1)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 40)
> 	(set-strategic-number sn-wood-gatherer-percentage 49)
> 	(set-strategic-number sn-gold-gatherer-percentage 11)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total town-center == 1)`.

```per
(defrule
	(goal gl-current-age gv-castle)
	(current-age-time >= 240)
	(building-type-count-total town-center == 1)
=>
	(set-strategic-number sn-food-gatherer-percentage 40)
	(set-strategic-number sn-wood-gatherer-percentage 49)
	(set-strategic-number sn-gold-gatherer-percentage 11)
)
```

I have read it, not run it.

---

### 1301

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - `ri-wheel-barrow` is researched
> - `ri-loom` can be researched now
>
> then:
>
> - research `ri-loom`
> - say "Researching loom." to the allies

**Vitruvius:** ```per
(defrule
	(research-completed ri-wheel-barrow)
	(can-research ri-loom)
=>
	(research ri-loom)
	(chat-to-allies "Researching loom.")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1302

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> 	(goal increase-town-size-goal 0)
> 	(building-type-count-total town-center >= tc-level-three)
> 	(building-type-count-total barracks < 4)
> 	(or
> 		(research-completed ri-halberdier)
> 		(research-completed ri-anarchy)
> 	)
> 	(wood-amount >= 175)
> =>
> 	(set-goal increase-town-size-goal barracks)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
- the goal `increase-town-size-goal` is 0
- I have at least `tc-level-three` of `town-center`, those under construction included
- I have fewer than 4 of `barracks`, those under construction included
- at least one of these:
  - `ri-halberdier` is researched
  - `ri-anarchy` is researched
- I have at least 175 wood

then:

- set the goal `increase-town-size-goal` to `barracks`
- start the timer `increase-town-size-timer` with 3 seconds

`water-islands`, `increase-town-size-goal`, `tc-level-three`, `ri-anarchy`, `increase-town-size-timer`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1303

> **They ask:** Change one thing: it should ask whether I have more than 120 civilians.
>
> ```per
> (defrule
> 	(up-compare-goal gl-feudal-archery != 0)
> 	(civilian-population > 70)
> 	(goal gl-feudal-infantry men-at-arms)
> 	(goal gl-current-age gv-feudal)
> 	(building-type-count-total archery-range > 0)
> 	(building-type-count-total blacksmith > 0)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 46)
> 	(set-strategic-number sn-wood-gatherer-percentage 42)
> 	(set-strategic-number sn-gold-gatherer-percentage 12)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-feudal-archery != 0)
	(civilian-population > 120)
	(goal gl-feudal-infantry men-at-arms)
	(goal gl-current-age gv-feudal)
	(building-type-count-total archery-range > 0)
	(building-type-count-total blacksmith > 0)
=>
	(set-strategic-number sn-food-gatherer-percentage 46)
	(set-strategic-number sn-wood-gatherer-percentage 42)
	(set-strategic-number sn-gold-gatherer-percentage 12)
)
```

The condition was "I have more than 70 civilians". Only its number has changed, from 70 to 120.

---

### 1304

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game began in the Feudal Age
> - I have more than 0 finished `town-center`
> - the goal `gl-my-villager-count` is above 6
> - at least one of these:
>   - the goal `gl-my-villager-count` is above 15
>   - I have at least 150 food
> - `ri-double-bit-axe` can be researched now
>
> then:
>
> - research `ri-double-bit-axe`
>
> Already defined in my file: `gl-my-villager-count`.

**Vitruvius:** ```per
(defrule
	(starting-age == feudal-age)
	(building-type-count town-center > 0)
	(up-compare-goal gl-my-villager-count > 6)
	(or
		(up-compare-goal gl-my-villager-count > 15)
		(food-amount >= 150)
	)
	(can-research ri-double-bit-axe)
=>
	(research ri-double-bit-axe)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1305

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether the game has lasted less than 3600 seconds (60 minutes).
>
> ```per
> (defrule
> 	(up-compare-const gv-real-FFA == 1)
> 	(up-compare-goal gl-my-villager-count > 0)
> 	(game-time 3600)
> =>
> 	(up-jump-rule 7)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time < 3600)`.

```per
(defrule
	(up-compare-const gv-real-FFA == 1)
	(up-compare-goal gl-my-villager-count > 0)
	(game-time < 3600)
=>
	(up-jump-rule 7)
)
```

I have read it, not run it.

---

### 1306

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-dm-stone-to-sell` is at least 100
> - the market pays more than 60 gold for stone
> - the market will buy a lot of stone from me
>
> then:
>
> - sell a lot of stone
> - take 100 from the goal `gl-dm-stone-to-sell`
>
> Already defined in my file: `gl-dm-stone-to-sell`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-dm-stone-to-sell >= 100)
	(commodity-selling-price stone > 60)
	(can-sell-commodity stone)
=>
	(sell-commodity stone)
	(up-modify-goal gl-dm-stone-to-sell c:- 100)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1307

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal gl-early-raid direct-raid)
> =>
> 	(up-jump-rule 6)
> 	(set-goal gl-attacking-with-ally NO)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-early-raid` is `direct-raid`

then:

- skip the next 6 rules of the file
- set the goal `gl-attacking-with-ally` to `NO`

`gl-early-raid`, `direct-raid`, `gl-attacking-with-ally`, `NO`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1308

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is `islands-map-water-style`
>
> then:
>
> - skip the next 40 rules of the file
>
> Already defined in my file: `islands-map-water-style`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock == islands-map-water-style)
=>
	(up-jump-rule 40)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1309

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-DRUSH` is `YES`
> - the goal `gl-my-villager-count-total` is above 19
> - the goal `gl-feudal-infantry` is `men-at-arms`
>
> then:
>
> - set the strategic number `sn-maximum-gold-drop-distance` to 24
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-DRUSH`, `YES`, `gl-my-villager-count-total`, `gl-feudal-infantry`, `men-at-arms`.

**Vitruvius:** ```per
(defrule
	(goal gl-DRUSH YES)
	(up-compare-goal gl-my-villager-count-total > 19)
	(goal gl-feudal-infantry men-at-arms)
=>
	(set-strategic-number sn-maximum-gold-drop-distance 24)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1310

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(goal gl-strategy flush)
> 	(up-compare-goal gl-current-age >= gv-dark-up)
> 	(goal gl-feudal-infantry 0)
> 	(goal gl-feudal-archery pure-archers)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 24)
> 	(set-strategic-number sn-wood-gatherer-percentage 62)
> 	(set-strategic-number sn-gold-gatherer-percentage 14)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal gl-strategy flush)
	(up-compare-goal gl-current-age >= gv-dark-up)
	(goal gl-feudal-infantry 0)
	(goal gl-feudal-archery pure-archers)
=>
	(set-strategic-number sn-food-gatherer-percentage 24)
	(set-strategic-number sn-wood-gatherer-percentage 62)
	(set-strategic-number sn-gold-gatherer-percentage 14)
)
```

I have read it, not run it.

---

### 1311

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `TC` is 1
> - I have more than 2 of `town-center`, those under construction included
> - at least one of these:
>   - I have more than 3 of `spearman-line`, those in training included
>   - the goal `gl-enemy-strategy` is `KNIGHT-RUSH`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 43
> - set the strategic number `sn-wood-gatherer-percentage` to 34
> - set the strategic number `sn-gold-gatherer-percentage` to 18
>
> Already defined in my file: `TC`, `gl-enemy-strategy`, `KNIGHT-RUSH`.

**Vitruvius:** ```per
(defrule
	(goal TC 1)
	(building-type-count-total town-center > 2)
	(or
		(unit-type-count-total spearman-line > 3)
		(goal gl-enemy-strategy KNIGHT-RUSH)
	)
=>
	(set-strategic-number sn-food-gatherer-percentage 43)
	(set-strategic-number sn-wood-gatherer-percentage 34)
	(set-strategic-number sn-gold-gatherer-percentage 18)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1312

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(map-size tiny)
> 	(or
> 		(goal CASTLE 4)
> 		(goal gl-advanced-infantry heavy-swordsmen)
> 	)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** When all of this is true:

- the size of the map is `tiny`
- at least one of these:
  - the goal `CASTLE` is 4
  - the goal `gl-advanced-infantry` is `heavy-swordsmen`

then:

- skip the next rule of the file

`CASTLE`, `gl-advanced-infantry`, `heavy-swordsmen`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1313

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(current-age == castle-age)
> 	(building-type-count-total siege-workshop > 2)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 15)
> 	(set-strategic-number sn-wood-gatherer-percentage 47)
> 	(set-strategic-number sn-gold-gatherer-percentage 38)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age == castle-age)
	(building-type-count-total siege-workshop > 2)
=>
	(set-strategic-number sn-food-gatherer-percentage 15)
	(set-strategic-number sn-wood-gatherer-percentage 47)
	(set-strategic-number sn-gold-gatherer-percentage 38)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1314

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-feudal-up`
> - I have more than 1 of `stable`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 37
> - set the strategic number `sn-wood-gatherer-percentage` to 38
> - set the strategic number `sn-gold-gatherer-percentage` to 25
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(building-type-count-total stable > 1)
=>
	(set-strategic-number sn-food-gatherer-percentage 37)
	(set-strategic-number sn-wood-gatherer-percentage 38)
	(set-strategic-number sn-gold-gatherer-percentage 25)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1315

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-imperial)
> 	(not (goal gl-eagles heavy-eagles))
> 	(gold-amount > 400)
> 	(food-amount < 200)
> 	(wood-amount > 200)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 50)
> 	(set-strategic-number sn-wood-gatherer-percentage 30)
> 	(set-strategic-number sn-gold-gatherer-percentage 20)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(goal gl-current-age gv-imperial)
	(not (goal gl-eagles heavy-eagles))
	(gold-amount > 400)
	(food-amount < 200)
	(wood-amount > 200)
=>
	(set-strategic-number sn-food-gatherer-percentage 50)
	(set-strategic-number sn-wood-gatherer-percentage 30)
	(set-strategic-number sn-gold-gatherer-percentage 20)
)
```

I have read it, not run it.

---

### 1316

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - at least one of these:
>   - I have more than 400 food
>   - I have at least `max-num-dark-villagers` of `villager` alive
> - `ri-loom` can be researched now
>
> then:
>
> - research `ri-loom`
> - say "Researching loom." to the allies
>
> Already defined in my file: `max-num-dark-villagers`.

**Vitruvius:** ```per
(defrule
	(or
		(food-amount > 400)
		(unit-type-count villager >= max-num-dark-villagers)
	)
	(can-research ri-loom)
=>
	(research ri-loom)
	(chat-to-allies "Researching loom.")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1317

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(civ-selected hun)
> =>
> 	(set-goal gl-my-house-count 9000)
> )
> ```

**Vitruvius:** When all of this is true:

- I play `hun`

then:

- set the goal `gl-my-house-count` to 9000

`gl-my-house-count`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 1318

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(game-time > 300)
> 	(strategic-number sn-maximum-town-size < 26)
> =>
> 	(set-strategic-number sn-maximum-town-size 26)
> 	(set-strategic-number sn-percent-building-cancellation 75)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time > 300)
	(strategic-number sn-maximum-town-size < 26)
=>
	(set-strategic-number sn-maximum-town-size 26)
	(set-strategic-number sn-percent-building-cancellation 75)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1319

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-feudal-up`
> - I have more than 0 of `castle`, those under construction included
> - this is not so:
>   - the goal `gl-strategy-control` is `HUSKS`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 48
> - set the strategic number `sn-wood-gatherer-percentage` to 37
> - set the strategic number `sn-gold-gatherer-percentage` to 10
> - set the strategic number `sn-stone-gatherer-percentage` to 5
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`, `gl-strategy-control`, `HUSKS`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(building-type-count-total castle > 0)
	(not (goal gl-strategy-control HUSKS))
=>
	(set-strategic-number sn-food-gatherer-percentage 48)
	(set-strategic-number sn-wood-gatherer-percentage 37)
	(set-strategic-number sn-gold-gatherer-percentage 10)
	(set-strategic-number sn-stone-gatherer-percentage 5)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1320

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(wood-amount < 700)
> 	(gold-amount < 700)
> 	(up-compare-goal gl-available-food-amount > 1400)
> =>
> 	(up-modify-goal gl-food-gp-points c:- 10)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(wood-amount < 700)
	(gold-amount < 700)
	(up-compare-goal gl-available-food-amount > 1400)
=>
	(up-modify-goal gl-food-gp-points c:- 10)
)
```

I have read it, not run it.

---

### 1321

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the game has lasted more than 4379 seconds (72 minutes 59)
> - my population is fewer than 150
> - every enemy has a population of at least `almost-full-pop`
>
> then:
>
> - say "pff" to everyone
> - switch this rule off, so that it works only once
>
> Already defined in my file: `almost-full-pop`.

**Vitruvius:** ```per
(defrule
	(game-time > 4379)
	(population < 150)
	(players-population every-enemy >= almost-full-pop)
=>
	(chat-to-all "pff")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1322

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy-class basic-class)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(nor
> 		(goal gl-advanced-cavalry heavy-knights)
> 		(goal CASTLE 2)
> 	)
> =>
> 	(set-goal gl-advanced-cavalry heavy-knights)
> 	(set-goal gl-strategy default)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-unit-selection-block` is not 1
- the goal `gl-strategy-class` is `basic-class`
- the goal `gl-current-age` is at least `gv-castle-up`
- none of these:
  - the goal `gl-advanced-cavalry` is `heavy-knights`
  - the goal `CASTLE` is 2

then:

- set the goal `gl-advanced-cavalry` to `heavy-knights`
- set the goal `gl-strategy` to `default`

`gl-unit-selection-block`, `gl-strategy-class`, `basic-class`, `gl-current-age`, `gv-castle-up`, `gl-advanced-cavalry` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1323

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `strategy-goal` is not `boom`
> - the goal `strategy-goal` is not `fast-imp`
> - the goal `unit-goal` is not `my-unique-unit-line`
> - the goal `unit-goal` is not `eagle-warrior`
> - I have fewer than `tc-level-three` of `town-center`, those under construction included
> - I have been in this age for less than 300 seconds (5 minutes)
>
> then:
>
> - skip the next rule of the file
>
> Already defined in my file: `strategy-goal`, `boom`, `fast-imp`, `unit-goal`, `tc-level-three`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal strategy-goal != boom)
	(up-compare-goal strategy-goal != fast-imp)
	(up-compare-goal unit-goal != my-unique-unit-line)
	(up-compare-goal unit-goal != eagle-warrior)
	(building-type-count-total town-center < tc-level-three)
	(current-age-time < 300)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1324

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the game has lasted less than 5 seconds
> - I have more than 1 finished `town-center`
>
> then:
>
> - set the strategic number `sn-camp-max-distance` to 30
> - set the strategic number `sn-maximum-town-size` to 16
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(game-time < 5)
	(building-type-count town-center > 1)
=>
	(set-strategic-number sn-camp-max-distance 30)
	(set-strategic-number sn-maximum-town-size 16)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1325

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal gl-strategy ew-boom)
> =>
> 	(up-modify-goal gl-wood-gp-points c:+ 15)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal gl-strategy ew-boom)
=>
	(up-modify-goal gl-wood-gp-points c:+ 15)
)
```

I have read it, not run it.

---

### 1326

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game has lasted at least what stands in the goal `gl-anti-trush-time` seconds
> - I have fewer than 50 civilians
> - I have fewer than 8 soldiers on land
> - I have fewer than 1 of `battering-ram-line` alive
> - I have fewer than 1 of `trebuchet-set` alive
> - the goal `gl-enemy-tower-distance` is below 16
> - the goal `gl-enemy-castle-distance` is above 27
>
> then:
>
> - nothing
>
> Already defined in my file: `gl-anti-trush-time`, `gl-enemy-tower-distance`, `gl-enemy-castle-distance`.

**Vitruvius:** ```per
(defrule
	(game-time g:>= gl-anti-trush-time)
	(civilian-population < 50)
	(soldier-count < 8)
	(unit-type-count battering-ram-line < 1)
	(unit-type-count trebuchet-set < 1)
	(up-compare-goal gl-enemy-tower-distance < 16)
	(up-compare-goal gl-enemy-castle-distance > 27)
=>
	(do-nothing)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1327

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(game-time < 10)
> 	(building-type-count town-center == 1)
> 	(up-compare-const mush-strength >= mush-resistance)
> 	(up-compare-const mush-resistance < 100)
> 	(strategic-number sn-minimum-water-body-size-for-dock == land-map-style)
> =>
> 	(set-goal gl-strategy fi-monk-rush)
> 	(set-goal gl-strategy-aggressiveness-level VERY-LOW)
> 	(set-goal gl-strategy-type FI2)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted less than 10 seconds
- I have exactly 1 finished `town-center`
- the constant `mush-strength` is at least `mush-resistance`
- the constant `mush-resistance` is below 100
- the strategic number `sn-minimum-water-body-size-for-dock` is `land-map-style`

then:

- set the goal `gl-strategy` to `fi-monk-rush`
- set the goal `gl-strategy-aggressiveness-level` to `VERY-LOW`
- set the goal `gl-strategy-type` to `FI2`
- switch this rule off, so that it works only once

`mush-strength`, `mush-resistance`, `land-map-style`, `gl-strategy`, `fi-monk-rush`, `gl-strategy-aggressiveness-level` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1328

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock == wood-exhaustion)
> 	(goal gl-advanced-cavalry heavy-knights)
> 	(goal gl-strategy default)
> =>
> 	(set-goal gl-advanced-archery 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock == wood-exhaustion)
	(goal gl-advanced-cavalry heavy-knights)
	(goal gl-strategy default)
=>
	(set-goal gl-advanced-archery 0)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1329

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `MILITARY` is 0
> - I have fewer than 10 soldiers on land
> - I have been in this age for more than 360 seconds (6 minutes)
> - I am in the Imperial Age
> - I have fewer than 40 of `villager`, those in training included
>
> then:
>
> - say "24 24" to everyone
> - switch this rule off, so that it works only once
>
> Already defined in my file: `MILITARY`.

**Vitruvius:** ```per
(defrule
	(goal MILITARY 0)
	(soldier-count < 10)
	(current-age-time > 360)
	(current-age == imperial-age)
	(unit-type-count-total villager < 40)
=>
	(chat-to-all "24 24")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1330

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(up-compare-goal gl-my-villager-count-total < 25)
> 	(starting-resources == low-resources)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 15)
> 	(set-strategic-number sn-wood-gatherer-percentage 37)
> 	(set-strategic-number sn-gold-gatherer-percentage 29)
> 	(set-strategic-number sn-stone-gatherer-percentage 19)
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle-up)
	(up-compare-goal gl-my-villager-count-total < 25)
	(starting-resources == low-resources)
=>
	(set-strategic-number sn-food-gatherer-percentage 15)
	(set-strategic-number sn-wood-gatherer-percentage 37)
	(set-strategic-number sn-gold-gatherer-percentage 29)
	(set-strategic-number sn-stone-gatherer-percentage 19)
	(up-jump-rule 1)
)
```

I have read it, not run it.

---

### 1331

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I am in the Castle Age
> - the goal `strategy-goal` is `boom`
> - I have at least `tc-level-three` of `town-center`, those under construction included
> - I have more than 0 finished `monastery`
>
> then:
>
> - set the goal `strategy-goal` to `fast-imp`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `strategy-goal`, `boom`, `tc-level-three`, `fast-imp`.

**Vitruvius:** ```per
(defrule
	(current-age == castle-age)
	(goal strategy-goal boom)
	(building-type-count-total town-center >= tc-level-three)
	(building-type-count monastery > 0)
=>
	(set-goal strategy-goal fast-imp)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1332

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock == islands-map-water-style)
> 	(up-compare-goal gl-strategy != grush)
> =>
> 	(set-goal gl-strategy grush)
> 	(set-goal gl-strategy-type controlled-flush)
> 	(set-goal gl-strategy-aggressiveness-level HIGH)
> 	(set-goal DOCK 11)
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-minimum-water-body-size-for-dock` is `islands-map-water-style`
- the goal `gl-strategy` is not `grush`

then:

- set the goal `gl-strategy` to `grush`
- set the goal `gl-strategy-type` to `controlled-flush`
- set the goal `gl-strategy-aggressiveness-level` to `HIGH`
- set the goal `DOCK` to 11

`islands-map-water-style`, `gl-strategy`, `grush`, `gl-strategy-type`, `controlled-flush`, `gl-strategy-aggressiveness-level` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1333

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-castle-age-style` is `mangonel-defence`
> - the focus player is in the Castle Age or earlier
> - at least one of these:
>   - I have less than 400 food
>   - the goal `gl-military-percentage` is above 135
>
> then:
>
> - skip the next rule of the file
>
> Already defined in my file: `gl-castle-age-style`, `mangonel-defence`, `gl-military-percentage`.

**Vitruvius:** ```per
(defrule
	(goal gl-castle-age-style mangonel-defence)
	(players-current-age focus-player <= castle-age)
	(or
		(food-amount < 400)
		(up-compare-goal gl-military-percentage > 135)
	)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1334

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `attack-goal` is 1
> - the game has lasted less than 1800 seconds (30 minutes)
> - the goal `monk-threat-goal` is 1
> - I have fewer than 4 of `eagle-warrior-line` alive
> - I have fewer than 4 of `scout-cavalry-line` alive
> - none of these:
>   - `ri-heresy` is researched
>   - the goal `unit-goal` is `archer`
>
> then:
>
> - set the goal `attack-goal` to 0
>
> Already defined in my file: `attack-goal`, `monk-threat-goal`, `unit-goal`.

**Vitruvius:** ```per
(defrule
	(goal attack-goal 1)
	(game-time < 1800)
	(goal monk-threat-goal 1)
	(unit-type-count eagle-warrior-line < 4)
	(unit-type-count scout-cavalry-line < 4)
	(nor
		(research-completed ri-heresy)
		(goal unit-goal archer)
	)
=>
	(set-goal attack-goal 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1335

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(true)
> =>
> 	(up-modify-goal temp-goal s:= sn-focus_player-number)
> 	(set-strategic-number sn-focus_player-number 1)
> 	(set-goal remote-total-goal 0)
> )
> ```

**Vitruvius:** `sn-focus_player-number` is not a strategic number. It is called `sn-focus-player-number`.

```per
(defrule
	(true)
=>
	(up-modify-goal temp-goal s:= sn-focus-player-number)
	(set-strategic-number sn-focus-player-number 1)
	(set-goal remote-total-goal 0)
)
```

I have read it, not run it.

---

### 1336

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `kill-villager-goal` is -1
>
> then:
>
> - set the strategic number `sn-focus-player-number` to 1
>
> Already defined in my file: `kill-villager-goal`.

**Vitruvius:** ```per
(defrule
	(goal kill-villager-goal -1)
=>
	(set-strategic-number sn-focus-player-number 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1337

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(or
> 		(players-civ any-enemy aztec)
> 		(players-civ any-enemy gothic)
> 	)
> 	(up-compare-const gv-maximum-age == imperial-age)
> =>
> 	(set-goal gl-advanced-archery heavy-cannoneers)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-unit-selection-block` is not 1
- the goal `gl-strategy` is `default`
- the goal `gl-current-age` is at least `gv-castle-up`
- at least one of these:
  - some enemy plays `aztec`
  - some enemy plays `gothic`
- the constant `gv-maximum-age` is `imperial-age`

then:

- set the goal `gl-advanced-archery` to `heavy-cannoneers`

`gl-unit-selection-block`, `gl-strategy`, `default`, `gl-current-age`, `gv-castle-up`, `gv-maximum-age` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1338

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal gl-strategy turkish-fast-imp)
> 	(up-compare-goal gl-current-age == gv-castle)
> 	(building-type-count-total siege-workshop > 0)
> 	(wood-amount >= 250)
> 	(commodity-selling-price wood >= 50)
> 	(gold-amount < 800)
> 	(can-sell-commodity wood)
> =>
> 	(sell-commodity wood)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-strategy turkish-fast-imp)
	(up-compare-goal gl-current-age == gv-castle)
	(building-type-count-total siege-workshop > 0)
	(wood-amount >= 250)
	(commodity-selling-price wood >= 50)
	(gold-amount < 800)
	(can-sell-commodity wood)
=>
	(sell-commodity wood)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1339

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the strategic number `sn-number-boat-explore-groups` is above 1
> - every enemy has more than 0 of `dock`, as far as I have seen
>
> then:
>
> - set the strategic number `sn-number-boat-explore-groups` to 1

**Vitruvius:** ```per
(defrule
	(strategic-number sn-number-boat-explore-groups > 1)
	(players-building-type-count every-enemy dock > 0)
=>
	(set-strategic-number sn-number-boat-explore-groups 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1340

> **They ask:** My AI script will not load since I added this rule. It should ask whether the game has lasted more than 1500 seconds (25 minutes).
>
> ```per
> (defrule
> 	(game-time 1500)
> 	(building-type-count-total mill < 3)
> 	(building-type-count-total farm > 15)
> 	(strategic-number sn-maximum-food-drop-distance >= 0)
> 	(strategic-number sn-maximum-food-drop-distance < 18)
> =>
> 	(set-strategic-number sn-maximum-food-drop-distance 18)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 1500)`.

```per
(defrule
	(game-time > 1500)
	(building-type-count-total mill < 3)
	(building-type-count-total farm > 15)
	(strategic-number sn-maximum-food-drop-distance >= 0)
	(strategic-number sn-maximum-food-drop-distance < 18)
=>
	(set-strategic-number sn-maximum-food-drop-distance 18)
)
```

I have read it, not run it.

---

### 1341

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I am in the Dark Age
> - the goal `nr-map-goal` is -1
>
> then:
>
> - set the goal `strategy-goal` to `flush`
> - set the goal `unit-goal` to `default-flush-unit`
> - set the goal `ranged-unit-type-goal` to `archer`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `nr-map-goal`, `strategy-goal`, `flush`, `unit-goal`, `default-flush-unit`, `ranged-unit-type-goal`.

**Vitruvius:** ```per
(defrule
	(current-age == dark-age)
	(goal nr-map-goal -1)
=>
	(set-goal strategy-goal flush)
	(set-goal unit-goal default-flush-unit)
	(set-goal ranged-unit-type-goal archer)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1342

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(goal combi 1)
> 	(goal university-techs 1)
> 	(building-type-count-total watch-tower-line > 3)
> 	(can-research-with-escrow ri-heated-shot)
> =>
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(release-escrow stone)
> 	(research ri-heated-shot)
> 	(chat-local-to-self "research heated-shot")
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `combi` is 1
- the goal `university-techs` is 1
- I have more than 3 of `watch-tower-line`, those under construction included
- `ri-heated-shot` can be researched now if the saved resources count

then:

- free the saved wood
- free the saved food
- free the saved gold
- free the saved stone
- research `ri-heated-shot`
- write "research heated-shot" on my own screen only

`combi`, `university-techs`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1343

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(current-age == imperial-age)
> 	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
> 	(or
> 		(and
> 			(unit-type-count villager > twenty-five-percent-pop)
> 			(game-time > 2700)
> 		)
> 		(and
> 			(and
> 				(players-unit-type-count every-enemy galley-line < 15)
> 				(players-unit-type-count every-enemy fire-ship-line < 15)
> 			)
> 			(warboat-count > 25)
> 		)
> 	)
> =>
> 	(set-goal train-civ-goal -1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
	(or
		(and
			(unit-type-count villager > twenty-five-percent-pop)
			(game-time > 2700)
		)
		(and
			(and
				(players-unit-type-count every-enemy galley-line < 15)
				(players-unit-type-count every-enemy fire-ship-line < 15)
			)
			(warboat-count > 25)
		)
	)
=>
	(set-goal train-civ-goal -1)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1344

> **They ask:** Write me one rule for my AI script. When all of this is true:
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
> - set the strategic number `sn-maximum-food-drop-distance` to 15
> - set the strategic number `sn-maximum-wood-drop-distance` to 15
> - set the strategic number `sn-maximum-stone-drop-distance` to 25
> - set the strategic number `sn-maximum-gold-drop-distance` to 25
> - set the strategic number `sn-maximum-hunt-drop-distance` to 15
> - set the strategic number `sn-maximum-fish-boat-drop-distance` to 15
> - set the strategic number `sn-mill-max-distance` to 15
> - set the strategic number `sn-cap-civilian-builders` to 100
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
	(set-strategic-number sn-maximum-food-drop-distance 15)
	(set-strategic-number sn-maximum-wood-drop-distance 15)
	(set-strategic-number sn-maximum-stone-drop-distance 25)
	(set-strategic-number sn-maximum-gold-drop-distance 25)
	(set-strategic-number sn-maximum-hunt-drop-distance 15)
	(set-strategic-number sn-maximum-fish-boat-drop-distance 15)
	(set-strategic-number sn-mill-max-distance 15)
	(set-strategic-number sn-cap-civilian-builders 100)
	(disable-self)
)
```

It works once and then switches itself off.

---

[Next page](rules_v1_20.md)
