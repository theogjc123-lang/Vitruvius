# For the next class: real rules of real AIs, to read, write, change and mend, page 22 of 25

### 1482

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy-class basic-class)
> 	(players-civ any-enemy incan)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> =>
> 	(set-goal gl-advanced-cavalry heavy-elephants)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-unit-selection-block` is not 1
- the goal `gl-strategy-class` is `basic-class`
- some enemy plays `incan`
- the goal `gl-current-age` is at least `gv-castle-up`

then:

- set the goal `gl-advanced-cavalry` to `heavy-elephants`

`gl-unit-selection-block`, `gl-strategy-class`, `basic-class`, `gl-current-age`, `gv-castle-up`, `gl-advanced-cavalry` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1483

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(or
> 		(goal gl-advanced-cavalry light-elephants)
> 		(or
> 			(goal gl-advanced-cavalry heavy-elephants)
> 			(goal gl-strategy eles)
> 		)
> 	)
> =>
> 	(up-modify-goal gl-food-gp-points c:+ 120)
> 	(up-modify-goal gl-wood-gp-points c:+ 105)
> 	(up-modify-goal gl-gold-gp-points c:+ 50)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(or
		(goal gl-advanced-cavalry light-elephants)
		(or
			(goal gl-advanced-cavalry heavy-elephants)
			(goal gl-strategy eles)
		)
	)
=>
	(up-modify-goal gl-food-gp-points c:+ 120)
	(up-modify-goal gl-wood-gp-points c:+ 105)
	(up-modify-goal gl-gold-gp-points c:+ 50)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1484

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is not `islands-map-landing-style`
> - the strategic number `sn-minimum-water-body-size-for-dock` is not `islands-map-water-style`
>
> then:
>
> - skip the next rule of the file
>
> Already defined in my file: `islands-map-landing-style`, `islands-map-water-style`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock != islands-map-landing-style)
	(strategic-number sn-minimum-water-body-size-for-dock != islands-map-water-style)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1485

> **They ask:** Find the mistake in this rule, please. It should ask whether I have more than 2 of `barracks`, those under construction included.
>
> ```per
> (defrule
> 	(goal gl-eagles heavy-eagles)
> 	(building-type-count-total barracks 2)
> 	(research-completed my-unique-research)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 37)
> 	(set-strategic-number sn-wood-gatherer-percentage 22)
> 	(set-strategic-number sn-gold-gatherer-percentage 38)
> 	(set-strategic-number sn-stone-gatherer-percentage 3)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total barracks > 2)`.

```per
(defrule
	(goal gl-eagles heavy-eagles)
	(building-type-count-total barracks > 2)
	(research-completed my-unique-research)
=>
	(set-strategic-number sn-food-gatherer-percentage 37)
	(set-strategic-number sn-wood-gatherer-percentage 22)
	(set-strategic-number sn-gold-gatherer-percentage 38)
	(set-strategic-number sn-stone-gatherer-percentage 3)
)
```

I have read it, not run it.

---

### 1486

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is at least `water-mixed`
> - the goal `strategy-goal` is `flush`
> - the goal `increase-town-size-goal` is 0
> - I have more than 0 finished `town-center`
> - I have fewer than 1 of `blacksmith`, those under construction included
> - I have more than 0 finished `dock`
> - I can pay for `blacksmith`
>
> then:
>
> - start the timer `increase-town-size-timer` with 3 seconds
> - set the goal `increase-town-size-goal` to `blacksmith`
>
> Already defined in my file: `water-mixed`, `strategy-goal`, `flush`, `increase-town-size-goal`, `increase-town-size-timer`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock >= water-mixed)
	(goal strategy-goal flush)
	(goal increase-town-size-goal 0)
	(building-type-count town-center > 0)
	(building-type-count-total blacksmith < 1)
	(building-type-count dock > 0)
	(can-afford-building blacksmith)
=>
	(enable-timer increase-town-size-timer 3)
	(set-goal increase-town-size-goal blacksmith)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1487

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(up-compare-goal gv-wonder-race == 0)
> 	(or
> 		(and
> 			(current-age == imperial-age)
> 			(research-completed ri-heavy-plow)
> 		)
> 		(goal gl-strategy scorpion-rush)
> 	)
> 	(building-type-count-total farm g:< gl-max-farm-count)
> =>
> 	(set-goal gl-farming 1)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is at least `gv-castle`
- the goal `gv-wonder-race` is 0
- at least one of these:
  - all of these:
    - I am in the Imperial Age
    - `ri-heavy-plow` is researched
  - the goal `gl-strategy` is `scorpion-rush`
- I have fewer than what stands in the goal `gl-max-farm-count` of `farm`, those under construction included

then:

- set the goal `gl-farming` to 1

`gl-current-age`, `gv-castle`, `gv-wonder-race`, `gl-strategy`, `scorpion-rush`, `gl-max-farm-count` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1488

> **They ask:** Change one thing: it should ask whether the game has lasted less than 15 seconds.
>
> ```per
> (defrule
> 	(game-time < 10)
> 	(unit-type-count monastery-class == 0)
> 	(soldier-count > 0)
> =>
> 	(set-goal gl-start-with-scout YES)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time < 15)
	(unit-type-count monastery-class == 0)
	(soldier-count > 0)
=>
	(set-goal gl-start-with-scout YES)
	(disable-self)
)
```

The condition was "the game has lasted less than 10 seconds". Only its number has changed, from 10 to 15.

---

### 1489

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is `land-map-style`
> - the goal `gl-current-age` is `gv-castle`
> - the focus player is in the Castle Age
> - the goal `gl-strategy` is `default`
> - the goal `gl-advanced-cavalry` is 0
> - the goal `gl-enemy-skirmisher-count` is above 5
>
> then:
>
> - set the goal `gl-castle-age-style` to `mangonel-defence`
>
> Already defined in my file: `land-map-style`, `gl-current-age`, `gv-castle`, `gl-strategy`, `default`, `gl-advanced-cavalry`, `gl-enemy-skirmisher-count`, `gl-castle-age-style`, `mangonel-defence`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock == land-map-style)
	(goal gl-current-age gv-castle)
	(players-current-age focus-player == castle-age)
	(goal gl-strategy default)
	(goal gl-advanced-cavalry 0)
	(up-compare-goal gl-enemy-skirmisher-count > 5)
=>
	(set-goal gl-castle-age-style mangonel-defence)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1490

> **They ask:** My AI script will not load since I added this rule. It should ask whether I have more than 1 of `archery-range`, those under construction included.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-feudal)
> 	(building-type-count-total archery-range 1)
> 	(building-type-count-total mining-camp > 0)
> 	(dropsite-min-distance stone < 5)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 43)
> 	(set-strategic-number sn-wood-gatherer-percentage 48)
> 	(set-strategic-number sn-stone-gatherer-percentage 5)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total archery-range > 1)`.

```per
(defrule
	(goal gl-current-age gv-feudal)
	(building-type-count-total archery-range > 1)
	(building-type-count-total mining-camp > 0)
	(dropsite-min-distance stone < 5)
=>
	(set-strategic-number sn-food-gatherer-percentage 43)
	(set-strategic-number sn-wood-gatherer-percentage 48)
	(set-strategic-number sn-stone-gatherer-percentage 5)
)
```

I have read it, not run it.

---

### 1491

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I am in the Castle Age
> - at least one of these:
>   - the focus player has more than 13 of `archer-line`, as far as I have seen
>   - all of these:
>     - the goal `gl-enemy-strategy` is `XBOW-RUSH`
>     - the game has lasted less than 1700 seconds (28 minutes 20)
> - I have fewer than 8 of `scorpion-line`, those in training included
> - `scorpion-line` can be trained now
>
> then:
>
> - train `scorpion-line`
>
> Already defined in my file: `gl-enemy-strategy`, `XBOW-RUSH`.

**Vitruvius:** ```per
(defrule
	(current-age == castle-age)
	(or
		(players-unit-type-count focus-player archer-line > 13)
		(and
			(goal gl-enemy-strategy XBOW-RUSH)
			(game-time < 1700)
		)
	)
	(unit-type-count-total scorpion-line < 8)
	(can-train scorpion-line)
=>
	(train scorpion-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1492

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(building-type-count-total stable < 1)
> 	(or
> 		(goal unit-goal knight)
> 		(and
> 			(goal strategy-goal boom)
> 			(goal monk-threat-goal 1)
> 		)
> 	)
> 	(wood-amount >= 175)
> =>
> 	(set-goal increase-town-size-goal stable)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `increase-town-size-goal` is 0
- I have fewer than 1 of `stable`, those under construction included
- at least one of these:
  - the goal `unit-goal` is `knight`
  - all of these:
    - the goal `strategy-goal` is `boom`
    - the goal `monk-threat-goal` is 1
- I have at least 175 wood

then:

- set the goal `increase-town-size-goal` to `stable`
- start the timer `increase-town-size-timer` with 3 seconds

`increase-town-size-goal`, `unit-goal`, `strategy-goal`, `boom`, `monk-threat-goal`, `increase-town-size-timer`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1493

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(game-time g:>= gl-anti-trush-time)
> 	(up-compare-goal gl-enemy-tower-distance > 28)
> =>
> 	(set-goal gl-anti-trush-time -1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time g:>= gl-anti-trush-time)
	(up-compare-goal gl-enemy-tower-distance > 28)
=>
	(set-goal gl-anti-trush-time -1)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1494

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-castle`
> - I have more than 2 of `town-center`, those under construction included
> - the goal `TC` is 1
> - I have fewer than 100 of `villager`, those in training included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 27
> - set the strategic number `sn-wood-gatherer-percentage` to 46
> - set the strategic number `sn-gold-gatherer-percentage` to 27
>
> Already defined in my file: `gl-current-age`, `gv-castle`, `TC`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle)
	(building-type-count-total town-center > 2)
	(goal TC 1)
	(unit-type-count-total villager < 100)
=>
	(set-strategic-number sn-food-gatherer-percentage 27)
	(set-strategic-number sn-wood-gatherer-percentage 46)
	(set-strategic-number sn-gold-gatherer-percentage 27)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1495

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(up-compare-goal gl-strategy != default)
> 	(up-compare-goal gl-strategy != michi-boom)
> 	(goal gl-strategy-class basic-class)
> 	(goal gl-current-age gv-castle)
> 	(building-type-count-total castle > 1)
> =>
> 	(set-goal gl-strategy default)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(up-compare-goal gl-strategy != default)
	(up-compare-goal gl-strategy != michi-boom)
	(goal gl-strategy-class basic-class)
	(goal gl-current-age gv-castle)
	(building-type-count-total castle > 1)
=>
	(set-goal gl-strategy default)
)
```

I have read it, not run it.

---

### 1496

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - all of these:
>     - I have exactly 0 military units
>     - some enemy has more than 10 soldiers
>   - at least one of these:
>     - all of these:
>       - I have fewer than 10 military units
>       - some enemy has more than 20 soldiers
>     - at least one of these:
>       - all of these:
>         - I have fewer than 20 military units
>         - some enemy has more than 30 soldiers
>       - all of these:
>         - I have fewer than 30 military units
>         - some enemy has more than 40 soldiers
>
> then:
>
> - set the strategic number `215` to -1

**Vitruvius:** ```per
(defrule
	(or
		(and
			(military-population == 0)
			(players-military-population any-enemy > 10)
		)
		(or
			(and
				(military-population < 10)
				(players-military-population any-enemy > 20)
			)
			(or
				(and
					(military-population < 20)
					(players-military-population any-enemy > 30)
				)
				(and
					(military-population < 30)
					(players-military-population any-enemy > 40)
				)
			)
		)
	)
=>
	(set-strategic-number 215 -1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1497

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-castle)
> 	(building-type-count-total town-center >= 3)
> =>
> 	(set-goal TC -1)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is `gv-castle`
- I have at least 3 of `town-center`, those under construction included

then:

- set the goal `TC` to -1
- set the strategic number `sn-stone-gatherer-percentage` to 0

`gl-current-age`, `gv-castle`, `TC`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1498

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(building-type-count-total archery-range > 1)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 35)
> 	(set-strategic-number sn-wood-gatherer-percentage 47)
> 	(set-strategic-number sn-gold-gatherer-percentage 18)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(up-compare-goal gl-current-age >= gv-castle-up)
	(building-type-count-total archery-range > 1)
=>
	(set-strategic-number sn-food-gatherer-percentage 35)
	(set-strategic-number sn-wood-gatherer-percentage 47)
	(set-strategic-number sn-gold-gatherer-percentage 18)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(disable-self)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1499

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `strategy-goal` is `boom`
> - the goal `unit-goal` is `monk`
> - at least one of these:
>   - I have fewer than 1 of `siege-workshop`, those under construction included
>   - I have fewer than `tc-level-three` of `town-center`, those under construction included
> - I have more than 0 of `monastery`, those under construction included
>
> then:
>
> - skip the next 2 rules of the file
>
> Already defined in my file: `strategy-goal`, `boom`, `unit-goal`, `tc-level-three`.

**Vitruvius:** ```per
(defrule
	(goal strategy-goal boom)
	(goal unit-goal monk)
	(or
		(building-type-count-total siege-workshop < 1)
		(building-type-count-total town-center < tc-level-three)
	)
	(building-type-count-total monastery > 0)
=>
	(up-jump-rule 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1500

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(can-research ri-chain-mail)
> =>
> 	(research ri-chain-mail)
> 	(chat-to-allies "Researching chain mail armor.")
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(can-research ri-chain-mail)
=>
	(research ri-chain-mail)
	(chat-to-allies "Researching chain mail armor.")
)
```

I have read it, not run it.

---

### 1501

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - `my-unique-research` can be researched now if the saved resources count
> - `my-unique-unit-upgrade` is researched
>
> then:
>
> - free the saved food
> - free the saved gold
> - research `my-unique-research`
>
> Already defined in my file: `my-unique-unit-upgrade`.

**Vitruvius:** ```per
(defrule
	(can-research-with-escrow my-unique-research)
	(research-completed my-unique-unit-upgrade)
=>
	(release-escrow food)
	(release-escrow gold)
	(research my-unique-research)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1502

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(current-age-time >= 240)
> 	(building-type-count-total town-center < 3)
> 	(up-compare-goal POSITION != POCKET)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 40)
> 	(set-strategic-number sn-wood-gatherer-percentage 49)
> 	(set-strategic-number sn-gold-gatherer-percentage 11)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is at least `gv-castle`
- I have been in this age for at least 240 seconds (4 minutes)
- I have fewer than 3 of `town-center`, those under construction included
- the goal `POSITION` is not `POCKET`

then:

- set the strategic number `sn-food-gatherer-percentage` to 40
- set the strategic number `sn-wood-gatherer-percentage` to 49
- set the strategic number `sn-gold-gatherer-percentage` to 11

`gl-current-age`, `gv-castle`, `POSITION`, `POCKET`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1503

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(goal nr-map-goal 1)
> 	(or
> 		(and
> 			(goal strategy-goal rush)
> 			(goal unit-goal archer)
> 		)
> 		(goal strategy-goal flush)
> 	)
> 	(game-time > 60)
> 	(game-time < 70)
> =>
> 	(set-goal strategy-goal boom)
> 	(set-goal unit-goal archer)
> 	(set-goal ranged-unit-type-goal archer)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(goal nr-map-goal 1)
	(or
		(and
			(goal strategy-goal rush)
			(goal unit-goal archer)
		)
		(goal strategy-goal flush)
	)
	(game-time > 60)
	(game-time < 70)
=>
	(set-goal strategy-goal boom)
	(set-goal unit-goal archer)
	(set-goal ranged-unit-type-goal archer)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1504

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `raid-goal` is 2
> - the goal `second-enemy-goal` is above 0
>
> then:
>
> - set the strategic number `sn-focus-player-number` to what stands in the goal `second-enemy-goal`
>
> Already defined in my file: `raid-goal`, `second-enemy-goal`.

**Vitruvius:** ```per
(defrule
	(goal raid-goal 2)
	(up-compare-goal second-enemy-goal > 0)
=>
	(up-modify-sn sn-focus-player-number g:= second-enemy-goal)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1505

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(strategic-number sn-minimum_water-body-size-for-dock == wood-exhaustion)
> =>
> 	(set-goal gl-advanced-archery 0)
> 	(set-goal CASTLE 2)
> 	(set-goal gl-advanced-infantry 0)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(strategic-number sn-minimum-water-body-size-for-dock == wood-exhaustion)
=>
	(set-goal gl-advanced-archery 0)
	(set-goal CASTLE 2)
	(set-goal gl-advanced-infantry 0)
)
```

I have read it, not run it.

---

### 1506

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the game has lasted more than 240 seconds (4 minutes)
>
> then:
>
> - set the strategic number `sn-maximum-town-size` to 20
> - set the strategic number `sn-camp-max-distance` to 50
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(game-time > 240)
=>
	(set-strategic-number sn-maximum-town-size 20)
	(set-strategic-number sn-camp-max-distance 50)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1507

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(building-type-count-total town-center > 2)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 48)
> 	(set-strategic-number sn-wood-gatherer-percentage 40)
> 	(set-strategic-number sn-gold-gatherer-percentage 7)
> 	(set-strategic-number sn-stone-gatherer-percentage 5)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is at least `gv-castle`
- I have more than 2 of `town-center`, those under construction included

then:

- set the strategic number `sn-food-gatherer-percentage` to 48
- set the strategic number `sn-wood-gatherer-percentage` to 40
- set the strategic number `sn-gold-gatherer-percentage` to 7
- set the strategic number `sn-stone-gatherer-percentage` to 5

`gl-current-age`, `gv-castle`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1508

> **They ask:** Change one thing: it should ask whether I have at least 950 food.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-castle)
> 	(building-type-count-total monastery > 1)
> 	(gold-amount < 800)
> 	(food-amount >= 900)
> 	(commodity-selling-price wood >= 55)
> 	(can-sell-commodity wood)
> =>
> 	(sell-commodity wood)
> 	(chat-to-player my-player-number "Sell wood for up")
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-castle)
	(building-type-count-total monastery > 1)
	(gold-amount < 800)
	(food-amount >= 950)
	(commodity-selling-price wood >= 55)
	(can-sell-commodity wood)
=>
	(sell-commodity wood)
	(chat-to-player my-player-number "Sell wood for up")
)
```

The condition was "I have at least 900 food". Only its number has changed, from 900 to 950.

---

### 1509

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-slinging` is `shot`
> - none of these:
>   - the goal `gl-strategy` is `grush`
>   - the goal `gl-strategy` is `landing`
> - the strategic number `sn-minimum-water-body-size-for-dock` is `islands-map-water-style`
>
> then:
>
> - set the goal `gl-strategy` to `war-galley-rush`
> - set the goal `gl-strategy-aggressiveness-level` to `LOW`
> - set the goal `gl-strategy-type` to `FC2`
> - set the strategic number `sn-dock-proximity-factor` to 200
>
> Already defined in my file: `gl-slinging`, `shot`, `gl-strategy`, `grush`, `landing`, `islands-map-water-style`, `war-galley-rush`, `gl-strategy-aggressiveness-level`, `LOW`, `gl-strategy-type`, `FC2`.

**Vitruvius:** ```per
(defrule
	(goal gl-slinging shot)
	(nor
		(goal gl-strategy grush)
		(goal gl-strategy landing)
	)
	(strategic-number sn-minimum-water-body-size-for-dock == islands-map-water-style)
=>
	(set-goal gl-strategy war-galley-rush)
	(set-goal gl-strategy-aggressiveness-level LOW)
	(set-goal gl-strategy-type FC2)
	(set-strategic-number sn-dock-proximity-factor 200)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1510

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(not (death-match-game))
> 	(population > 150)
> 	(stance-toward focus-player enemy)
> 	(unit-type-count monastery-class > 10)
> 	(players-unit-type-count focus-player war-elephant-line > 10)
> 	(chat-to-all "Maybe those elephants want to join me instead.")
> 	(disable-self)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(not (death-match-game))
	(population > 150)
	(stance-toward focus-player enemy)
	(unit-type-count monastery-class > 10)
	(players-unit-type-count focus-player war-elephant-line > 10)
=>
	(chat-to-all "Maybe those elephants want to join me instead.")
	(disable-self)
)
```

I have read it, not run it.

---

### 1511

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `raid-goal` is 3
> - at least one of these:
>   - the focus player has more than 0 of `watch-tower`, as far as I have seen
>   - the focus player has more than 0 of `castle`, as far as I have seen
> - at least one of these:
>   - the focus player has more than 0 of `palisade-wall`, as far as I have seen
>   - at least one of these:
>     - the focus player has more than 0 of `fortified-wall`, as far as I have seen
>     - the focus player has more than 0 of `stone-wall`, as far as I have seen
> - I have fewer than 2 of `battering-ram-line` alive
>
> then:
>
> - set the goal `raid-goal` to 2
> - set the goal `attack-goal` to 0
> - set the goal `split-rule-goal` to 0
>
> Already defined in my file: `raid-goal`, `attack-goal`, `split-rule-goal`.

**Vitruvius:** ```per
(defrule
	(goal raid-goal 3)
	(or
		(players-building-type-count focus-player watch-tower > 0)
		(players-building-type-count focus-player castle > 0)
	)
	(or
		(players-building-type-count focus-player palisade-wall > 0)
		(or
			(players-building-type-count focus-player fortified-wall > 0)
			(players-building-type-count focus-player stone-wall > 0)
		)
	)
	(unit-type-count battering-ram-line < 2)
=>
	(set-goal raid-goal 2)
	(set-goal attack-goal 0)
	(set-goal split-rule-goal 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1512

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal gl-advanced-archery light-CAs)
> 	(up-compare-goal gl-castle-age-style < mangonel-push)
> =>
> 	(up-modify-goal gl-food-gp-points c:+ 40)
> 	(up-modify-goal gl-wood-gp-points c:+ 70)
> 	(up-modify-goal gl-gold-gp-points c:+ 70)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-advanced-archery` is `light-CAs`
- the goal `gl-castle-age-style` is below `mangonel-push`

then:

- add 40 to the goal `gl-food-gp-points`
- add 70 to the goal `gl-wood-gp-points`
- add 70 to the goal `gl-gold-gp-points`

`gl-advanced-archery`, `light-CAs`, `gl-castle-age-style`, `mangonel-push`, `gl-food-gp-points`, `gl-wood-gp-points` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1513

> **They ask:** Change one thing: it should ask whether the game has lasted more than 3000 seconds (50 minutes).
>
> ```per
> (defrule
> 	(game-time > 1500)
> 	(up-compare-goal gl-migration-progress < 8)
> 	(map-type migration)
> 	(unit-type-count-total transport-ship < 1)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time > 3000)
	(up-compare-goal gl-migration-progress < 8)
	(map-type migration)
	(unit-type-count-total transport-ship < 1)
=>
	(up-jump-rule 1)
)
```

The condition was "the game has lasted more than 1500 seconds (25 minutes)". Only its number has changed, from 1500 to 3000.

---

### 1514

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-castle-age-style` is not -1
> - at least one of these:
>   - the goal `gl-current-age` is not `gv-castle`
>   - the target player has more than 0 of `castle`, as far as I have seen
>
> then:
>
> - set the goal `gl-castle-age-style` to -1
>
> Already defined in my file: `gl-castle-age-style`, `gl-current-age`, `gv-castle`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-castle-age-style != -1)
	(or
		(up-compare-goal gl-current-age != gv-castle)
		(players-building-type-count target-player castle > 0)
	)
=>
	(set-goal gl-castle-age-style -1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1515

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(or
> 		(and
> 			(goal unit-goal scorpion)
> 			(goal control-goal my-unique-unit-line)
> 		)
> 		(goal unit-goal skirmisher)
> 	)
> 	(building-type-count-total castle > 1)
> =>
> 	(set-goal unit-goal my-unique-unit-line)
> 	(set-goal uu-up-goal 1)
> 	(set-goal ranged-unit-type-goal scorpion)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(or
		(and
			(goal unit-goal scorpion)
			(goal control-goal my-unique-unit-line)
		)
		(goal unit-goal skirmisher)
	)
	(building-type-count-total castle > 1)
=>
	(set-goal unit-goal my-unique-unit-line)
	(set-goal uu-up-goal 1)
	(set-goal ranged-unit-type-goal scorpion)
)
```

I have read it, not run it.

---

### 1516

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - my houses have room for fewer than 4 more
> - the population limit leaves room for more than 3 more
> - `house` can be built now
>
> then:
>
> - build `house`

**Vitruvius:** ```per
(defrule
	(housing-headroom < 4)
	(population-headroom > 3)
	(can-build house)
=>
	(build house)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1517

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-feudal)
> 	(goal gl-strategy flush)
> 	(starting-age == feudal-age)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 30)
> 	(set-strategic-number sn-wood-gatherer-percentage 70)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is `gv-feudal`
- the goal `gl-strategy` is `flush`
- the game began in the Feudal Age

then:

- set the strategic number `sn-food-gatherer-percentage` to 30
- set the strategic number `sn-wood-gatherer-percentage` to 70
- switch this rule off, so that it works only once

`gl-current-age`, `gv-feudal`, `gl-strategy`, `flush`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1518

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(or
> 		(or
> 			(unit-type-count genoese-crossbowman > 14)
> 			(unit-type-count kamayuk > 14)
> 		)
> 		(or
> 			(unit-type-count magyar-huszar > 14)
> 			(or
> 				(unit-type-count elephant-archer > 14)
> 				(unit-type-count boyar > 14)
> 			)
> 		)
> 	)
> 	(can-research-with-escrow my-unique-unit-upgrade)
> =>
> 	(up-release-escrow)
> 	(research my-unique-unit-upgrade)
> 	(set-goal uu-up-goal 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(or
		(or
			(unit-type-count genoese-crossbowman > 14)
			(unit-type-count kamayuk > 14)
		)
		(or
			(unit-type-count magyar-huszar > 14)
			(or
				(unit-type-count elephant-archer > 14)
				(unit-type-count boyar > 14)
			)
		)
	)
	(can-research-with-escrow my-unique-unit-upgrade)
=>
	(up-release-escrow)
	(research my-unique-unit-upgrade)
	(set-goal uu-up-goal 0)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1519

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-strategy` is `default`
> - the goal `gl-current-age` is at least `gv-castle`
> - I have less than `castle-stone` stone
> - the game has lasted more than 2300 seconds (38 minutes 20)
> - at least one of these:
>   - the game has lasted more than 2400 seconds (40 minutes)
>   - the goal `gl-current-age` is at least `gv-castle-up`
> - the strategic number `sn-stone-gatherer-percentage` is 0
>
> then:
>
> - set the strategic number `sn-stone-gatherer-percentage` to 6
>
> Already defined in my file: `gl-strategy`, `default`, `gl-current-age`, `gv-castle`, `castle-stone`, `gv-castle-up`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy default)
	(up-compare-goal gl-current-age >= gv-castle)
	(stone-amount < castle-stone)
	(game-time > 2300)
	(or
		(game-time > 2400)
		(up-compare-goal gl-current-age >= gv-castle-up)
	)
	(strategic-number sn-stone-gatherer-percentage == 0)
=>
	(set-strategic-number sn-stone-gatherer-percentage 6)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1520

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(current-age == dark-age)
> 	(goal nr-map-goal -1)
> 	(game-time > 13)
> =>
> 	(set-goal strategy-goal flush)
> 	(set-goal unit-goal scout-cavalry)
> 	(disable-self)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(current-age == dark-age)
	(goal nr-map-goal -1)
	(game-time > 13)
=>
	(set-goal strategy-goal flush)
	(set-goal unit-goal scout-cavalry)
	(disable-self)
)
```

I have read it, not run it.

---

### 1521

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I am in the Imperial Age
> - `ri-fortified-wall` can be researched now
>
> then:
>
> - research `ri-fortified-wall`

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
	(can-research ri-fortified-wall)
=>
	(research ri-fortified-wall)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1522

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(current-age > feudal-age)
> 	(up-compare-goal gl-current-age > gv-feudal-up)
> 	(game-time > 2100)
> =>
> 	(up-jump-rule 13)
> )
> ```

**Vitruvius:** When all of this is true:

- I am later than the Feudal Age
- the goal `gl-current-age` is above `gv-feudal-up`
- the game has lasted more than 2100 seconds (35 minutes)

then:

- skip the next 13 rules of the file

`gl-current-age`, `gv-feudal-up`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1523

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal barracks)
> 	(goal strategy-goal fast-imp)
> 	(building-type-count-total barracks > 0)
> 	(not (research-available imperial-age))
> =>
> 	(set-goal increase-town-size-goal 0)
> 	(disable-timer increase-town-size-timer)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal increase-town-size-goal barracks)
	(goal strategy-goal fast-imp)
	(building-type-count-total barracks > 0)
	(not (research-available imperial-age))
=>
	(set-goal increase-town-size-goal 0)
	(disable-timer increase-town-size-timer)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1524

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `castle-dropped-timer` is above 0
> - not all of these together:
>   - the game has lasted less than 120 seconds (2 minutes)
>   - the game is a Death Match
>
> then:
>
> - take 1 from the goal `castle-dropped-timer`
>
> Already defined in my file: `castle-dropped-timer`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal castle-dropped-timer > 0)
	(nand
		(game-time < 120)
		(death-match-game)
	)
=>
	(up-modify-goal castle-dropped-timer c:- 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1525

> **They ask:** Find the mistake in this rule, please. It should ask whether I have fewer than 2 of `monk`, those in training included.
>
> ```per
> (defrule
> 	(unit-type-count-total monk 2)
> 	(can-train monk)
> =>
> 	(train monk)
> )
> ```

**Vitruvius:** `unit-type-count-total` lacks its comparison. It has to say how it compares: `(unit-type-count-total monk < 2)`.

```per
(defrule
	(unit-type-count-total monk < 2)
	(can-train monk)
=>
	(train monk)
)
```

I have read it, not run it.

---

### 1526

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - at least one of these:
>   - the game has lasted more than 1200 seconds (20 minutes)
>   - at least one of these:
>     - I have exactly 0 of `scout-unit` alive
>     - all of these:
>       - the strategic number `sn-number-explore-groups` is 0
>       - the goal `gl-boar-stealing` is at most -1
> - the goal `gl-dodging-TC` is -1
>
> then:
>
> - skip the next 15 rules of the file
>
> Already defined in my file: `scout-unit`, `gl-boar-stealing`, `gl-dodging-TC`.

**Vitruvius:** ```per
(defrule
	(or
		(game-time > 1200)
		(or
			(unit-type-count scout-unit == 0)
			(and
				(strategic-number sn-number-explore-groups == 0)
				(up-compare-goal gl-boar-stealing <= -1)
			)
		)
	)
	(goal gl-dodging-TC -1)
=>
	(up-jump-rule 15)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1527

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal gl-current-age gv-castle)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 44)
> 	(set-strategic-number sn-wood-gatherer-percentage 42)
> 	(set-strategic-number sn-gold-gatherer-percentage 14)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is `gv-castle`

then:

- set the strategic number `sn-food-gatherer-percentage` to 44
- set the strategic number `sn-wood-gatherer-percentage` to 42
- set the strategic number `sn-gold-gatherer-percentage` to 14

`gl-current-age`, `gv-castle`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1528

> **They ask:** Change one thing: it should ask whether I have more than 550 wood.
>
> ```per
> (defrule
> 	(goal g-age-status gv-castle-age)
> 	(current-age-time > 60)
> 	(wood-amount > 500)
> 	(or
> 		(food-amount < 667)
> 		(gold-amount < 536)
> 	)
> 	(can-sell-commodity wood)
> =>
> 	(sell-commodity wood)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal g-age-status gv-castle-age)
	(current-age-time > 60)
	(wood-amount > 550)
	(or
		(food-amount < 667)
		(gold-amount < 536)
	)
	(can-sell-commodity wood)
=>
	(sell-commodity wood)
)
```

The condition was "I have more than 500 wood". Only its number has changed, from 500 to 550.

---

### 1529

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I am in the Feudal Age or later
> - I have more than 0 of `blacksmith`, those under construction included
> - at least one of these:
>   - I have more than 0 of `archery-range`, those under construction included
>   - I have more than 0 of `market`, those under construction included
> - I have found stone
> - I have fewer than 4 finished `mining-camp`
> - the nearest stone lies more than 5 tiles from a drop site
> - I have fewer than 2 of `mining-camp`, those under construction included
> - `mining-camp` can be built now
>
> then:
>
> - build `mining-camp`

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
	(building-type-count-total mining-camp < 2)
	(can-build mining-camp)
=>
	(build mining-camp)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1530

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-castle)
> 	(up-compare-const boom-type == champion)
> 	(up-compare-goal gl-my-villager-count-total > 56)
> 	(building-type-count-total town-center > 2)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 51)
> 	(set-strategic-number sn-wood-gatherer-percentage 31)
> 	(set-strategic-number sn-gold-gatherer-percentage 18)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(goal gl-current-age gv-castle)
	(up-compare-const boom-type == champion)
	(up-compare-goal gl-my-villager-count-total > 56)
	(building-type-count-total town-center > 2)
=>
	(set-strategic-number sn-food-gatherer-percentage 51)
	(set-strategic-number sn-wood-gatherer-percentage 31)
	(set-strategic-number sn-gold-gatherer-percentage 18)
)
```

I have read it, not run it.

---

### 1531

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I am in the Dark Age
> - I have fewer than `max-num-villager-start` of `villager`, those in training included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 100
> - set the strategic number `sn-wood-gatherer-percentage` to 0
> - set the strategic number `sn-gold-gatherer-percentage` to 0
> - set the strategic number `sn-stone-gatherer-percentage` to 0
> - set the strategic number `sn-maximum-town-size` to 8
> - set the strategic number `sn-maximum-hunt-drop-distance` to 10
> - write "Resources distribution: 100 0 0 0" on my own screen only
> - switch this rule off, so that it works only once
>
> Already defined in my file: `max-num-villager-start`.

**Vitruvius:** ```per
(defrule
	(current-age == dark-age)
	(unit-type-count-total villager < max-num-villager-start)
=>
	(set-strategic-number sn-food-gatherer-percentage 100)
	(set-strategic-number sn-wood-gatherer-percentage 0)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(set-strategic-number sn-maximum-town-size 8)
	(set-strategic-number sn-maximum-hunt-drop-distance 10)
	(chat-local-to-self "Resources distribution: 100 0 0 0")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1532

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(or
> 		(or
> 			(goal team-coordination-goal 0)
> 			(game-time > 2100)
> 		)
> 		(timer-triggered attack-timer)
> 	)
> 	(up-compare-goal raid-goal != 0)
> =>
> 	(up-modify-sn sn-target-player-number g:= closest-enemy-goal)
> 	(set-goal raid-goal 0)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - at least one of these:
    - the goal `team-coordination-goal` is 0
    - the game has lasted more than 2100 seconds (35 minutes)
  - the timer `attack-timer` has run out
- the goal `raid-goal` is not 0

then:

- set the strategic number `sn-target-player-number` to what stands in the goal `closest-enemy-goal`
- set the goal `raid-goal` to 0

`team-coordination-goal`, `attack-timer`, `raid-goal`, `closest-enemy-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1533

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(goal combi 1)
> 	(goal monastery-techs 1)
> 	(unit-type-count-total monk > 2)
> 	(can-research-with-escrow ri-fervor)
> =>
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(release-escrow stone)
> 	(research ri-fervor)
> 	(chat-local-to-self "research fervor")
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(goal combi 1)
	(goal monastery-techs 1)
	(unit-type-count-total monk > 2)
	(can-research-with-escrow ri-fervor)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-fervor)
	(chat-local-to-self "research fervor")
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1534

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - some ally has sent taunt 96
> - some ally has sent taunt 176
> - this is not so:
>   - my own player has sent taunt 175
>
> then:
>
> - mark taunt 96 from every ally as heard
> - mark taunt 176 from every ally as heard

**Vitruvius:** ```per
(defrule
	(taunt-detected any-ally 96)
	(taunt-detected any-ally 176)
	(not (taunt-detected my-player-number 175))
=>
	(acknowledge-taunt every-ally 96)
	(acknowledge-taunt every-ally 176)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1535

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(current-age == castle-age)
> 	(building-type-count-total town-center == 2)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 35)
> 	(set-strategic-number sn-wood-gatherer-percentage 45)
> 	(set-strategic-number sn-gold-gatherer-percentage 20)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(current-age == castle-age)
	(building-type-count-total town-center == 2)
=>
	(set-strategic-number sn-food-gatherer-percentage 35)
	(set-strategic-number sn-wood-gatherer-percentage 45)
	(set-strategic-number sn-gold-gatherer-percentage 20)
)
```

I have read it, not run it.

---

### 1536

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-eew-strategy-type` is at least `fast-imp`
> - the goal `gl-current-age` is `gv-castle-up`
> - I have more than 2 of `barracks`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 47
> - set the strategic number `sn-wood-gatherer-percentage` to 27
> - set the strategic number `sn-gold-gatherer-percentage` to 26
> - set the strategic number `sn-stone-gatherer-percentage` to 0
>
> Already defined in my file: `gl-eew-strategy-type`, `fast-imp`, `gl-current-age`, `gv-castle-up`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-eew-strategy-type >= fast-imp)
	(goal gl-current-age gv-castle-up)
	(building-type-count-total barracks > 2)
=>
	(set-strategic-number sn-food-gatherer-percentage 47)
	(set-strategic-number sn-wood-gatherer-percentage 27)
	(set-strategic-number sn-gold-gatherer-percentage 26)
	(set-strategic-number sn-stone-gatherer-percentage 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1537

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(or
> 		(goal position-goal pocket)
> 		(goal nr-map-goal 1)
> 	)
> 	(random-number <= 15)
> 	(game-time > 13)
> 	(game-time < 60)
> 	(not (players-civ any-enemy teutonic))
> =>
> 	(set-goal strategy-goal rush)
> 	(set-goal unit-goal monk)
> 	(set-goal ranged-unit-type-goal monk)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - the goal `position-goal` is `pocket`
  - the goal `nr-map-goal` is 1
- the random number is at most 15
- the game has lasted more than 13 seconds
- the game has lasted less than 60 seconds (1 minute)
- this is not so:
  - some enemy plays `teutonic`

then:

- set the goal `strategy-goal` to `rush`
- set the goal `unit-goal` to `monk`
- set the goal `ranged-unit-type-goal` to `monk`
- switch this rule off, so that it works only once

`position-goal`, `pocket`, `nr-map-goal`, `strategy-goal`, `rush`, `unit-goal` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1538

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-feudal-up)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 40)
> 	(set-strategic-number sn-wood-gatherer-percentage 57)
> 	(set-strategic-number sn-gold-gatherer-percentage 3)
> 	(set-goal TC 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-feudal-up)
=>
	(set-strategic-number sn-food-gatherer-percentage 40)
	(set-strategic-number sn-wood-gatherer-percentage 57)
	(set-strategic-number sn-gold-gatherer-percentage 3)
	(set-goal TC 1)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1539

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-current-age` is `gv-feudal`
> - I have less than 200 gold
> - I have at least 200 stone
> - the market will buy a lot of stone from me
>
> then:
>
> - sell a lot of stone
>
> Already defined in my file: `gl-current-age`, `gv-feudal`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-feudal)
	(gold-amount < 200)
	(stone-amount >= 200)
	(can-sell-commodity stone)
=>
	(sell-commodity stone)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1540

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I have fewer than 20 of `monk-set`, those in training included.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(unit-type-count-total monk-set 20)
> 	(can-train monk)
> =>
> 	(train monk)
> )
> ```

**Vitruvius:** `unit-type-count-total` lacks its comparison. It has to say how it compares: `(unit-type-count-total monk-set < 20)`.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle-up)
	(unit-type-count-total monk-set < 20)
	(can-train monk)
=>
	(train monk)
)
```

I have read it, not run it.

---

### 1541

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I am later than the Castle Age
> - `knight-line` can be trained now
>
> then:
>
> - train `knight-line`

**Vitruvius:** ```per
(defrule
	(current-age > castle-age)
	(can-train knight-line)
=>
	(train knight-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1542

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(current-age >= castle-age)
> 	(food-amount < 200)
> 	(gold-amount > 500)
> 	(commodity-buying-price food < 140)
> 	(can-buy-commodity food)
> =>
> 	(buy-commodity food)
> 	(chat-to-player my-player-number "Buy food")
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Castle Age or later
- I have less than 200 food
- I have more than 500 gold
- food costs less than 140 gold at the market
- the market will sell me a lot of food

then:

- buy a lot of food
- say "Buy food" to my own player

---

### 1543

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(up-compare-goal gl-my-villager-count-total > 70)
> 	(building-type-count-total town-center >= michi-TCs)
> 	(players-building-type-count any-ally market > 0)
> 	(up-compare-goal gl-current-age >= gv-castle)
> =>
> 	(up-modify-sn sn-food-gatherer-percentage c:- 3)
> 	(up-modify-sn sn-wood-gatherer-percentage c:+ 2)
> 	(up-modify-sn sn-gold-gatherer-percentage c:+ 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-my-villager-count-total > 70)
	(building-type-count-total town-center >= michi-TCs)
	(players-building-type-count any-ally market > 0)
	(up-compare-goal gl-current-age >= gv-castle)
=>
	(up-modify-sn sn-food-gatherer-percentage c:- 3)
	(up-modify-sn sn-wood-gatherer-percentage c:+ 2)
	(up-modify-sn sn-gold-gatherer-percentage c:+ 1)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1544

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-current-age` is `gv-castle`
> - the goal `TC` is not 1
> - I have more than 1 of `stable`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 49
> - set the strategic number `sn-wood-gatherer-percentage` to 25
> - set the strategic number `sn-gold-gatherer-percentage` to 26
>
> Already defined in my file: `gl-current-age`, `gv-castle`, `TC`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-castle)
	(up-compare-goal TC != 1)
	(building-type-count-total stable > 1)
=>
	(set-strategic-number sn-food-gatherer-percentage 49)
	(set-strategic-number sn-wood-gatherer-percentage 25)
	(set-strategic-number sn-gold-gatherer-percentage 26)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1545

> **They ask:** Find the mistake in this rule, please. It should ask whether the game has lasted more than 1200 seconds (20 minutes).
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(building-type-count castle == 0)
> 	(game-time 1200)
> 	(goal gl-advanced-archery 0)
> 	(current-age == imperial-age)
> 	(goal gl-current-age gv-imperial)
> =>
> 	(set-goal gl-advanced-archery heavy-cannoneers)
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
	(current-age == imperial-age)
	(goal gl-current-age gv-imperial)
=>
	(set-goal gl-advanced-archery heavy-cannoneers)
)
```

I have read it, not run it.

---

### 1546

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I have found wood
> - I have at least 20 of `villager` alive
> - at least one of these:
>   - I have fewer than 2 of `lumber-camp`, those under construction included
>   - I have at least 50 of `villager` alive
> - at least one of these:
>   - I have fewer than 3 of `lumber-camp`, those under construction included
>   - I have at least 70 of `villager` alive
> - I have fewer than 4 of `lumber-camp`, those under construction included
> - `lumber-camp` can be built now
>
> then:
>
> - build `lumber-camp`
> - set the strategic number `sn-dropsite-separation-distance` to 3
> - set the strategic number `sn-maximum-wood-drop-distance` to 30
> - set the strategic number `sn-allow-adjacent-dropsites` to 1

**Vitruvius:** ```per
(defrule
	(resource-found wood)
	(unit-type-count villager >= 20)
	(or
		(building-type-count-total lumber-camp < 2)
		(unit-type-count villager >= 50)
	)
	(or
		(building-type-count-total lumber-camp < 3)
		(unit-type-count villager >= 70)
	)
	(building-type-count-total lumber-camp < 4)
	(can-build lumber-camp)
=>
	(build lumber-camp)
	(set-strategic-number sn-dropsite-separation-distance 3)
	(set-strategic-number sn-maximum-wood-drop-distance 30)
	(set-strategic-number sn-allow-adjacent-dropsites 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1547

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(or
> 		(and
> 			(unit-type-count-total scorpion-line >= relative-6-units)
> 			(current-age-time > 30)
> 		)
> 		(goal gl-advanced-archery scorpions)
> 	)
> 	(can-research-with-escrow ri-heavy-scorpion)
> =>
> 	(up-release-escrow)
> 	(research ri-heavy-scorpion)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - all of these:
    - I have at least `relative-6-units` of `scorpion-line`, those in training included
    - I have been in this age for more than 30 seconds
  - the goal `gl-advanced-archery` is `scorpions`
- `ri-heavy-scorpion` can be researched now if the saved resources count

then:

- free all saved resources
- research `ri-heavy-scorpion`

`relative-6-units`, `gl-advanced-archery`, `scorpions`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1548

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(building-type-count-total archery-range < 2)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 30)
> 	(set-strategic-number sn-wood-gatherer-percentage 56)
> 	(set-strategic-number sn-gold-gatherer-percentage 14)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(up-compare-goal gl-current-age >= gv-castle-up)
	(building-type-count-total archery-range < 2)
=>
	(set-strategic-number sn-food-gatherer-percentage 30)
	(set-strategic-number sn-wood-gatherer-percentage 56)
	(set-strategic-number sn-gold-gatherer-percentage 14)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(disable-self)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1549

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - at least one of these:
>   - the goal `gl-enemy-scorpion-count` is at least 3
>   - the focus player has at least 2 of `mangonel-line`, as far as I have seen
> - the goal `gl-advanced-infantry` is 0
> - the goal `CASTLE` is not 4
> - this is not so:
>   - `ri-onager` is researched
>
> then:
>
> - skip the next 2 rules of the file
>
> Already defined in my file: `gl-enemy-scorpion-count`, `gl-advanced-infantry`, `CASTLE`.

**Vitruvius:** ```per
(defrule
	(or
		(up-compare-goal gl-enemy-scorpion-count >= 3)
		(players-unit-type-count focus-player mangonel-line >= 2)
	)
	(goal gl-advanced-infantry 0)
	(up-compare-goal CASTLE != 4)
	(not (research-completed ri-onager))
=>
	(up-jump-rule 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1550

> **They ask:** Find the mistake in this rule, please. It should ask whether I am in the Castle Age.
>
> ```per
> (defrule
> 	(current-age castle-age)
> 	(or
> 		(goal unit-goal archer)
> 		(goal unit-goal skirmisher)
> 	)
> 	(building-type-count siege-workshop > 0)
> =>
> 	(set-goal ranged-unit-type-goal scorpion)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age == castle-age)`.

```per
(defrule
	(current-age == castle-age)
	(or
		(goal unit-goal archer)
		(goal unit-goal skirmisher)
	)
	(building-type-count siege-workshop > 0)
=>
	(set-goal ranged-unit-type-goal scorpion)
)
```

I have read it, not run it.

---

[Next page](rules_v1_23.md)
