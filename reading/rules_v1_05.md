# For the next class: real rules of real AIs, to read, write, change and mend, page 5 of 25

### 285

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(goal gl-current-age gv-castle-up)
> 	(player-in-game any-human-ally)
> 	(goal gl-cutter -1)
> =>
> 	(chat-to-allies "Taunt 187 if you want me to cut.")
> 	(disable-self)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal gl-current-age gv-castle-up)
	(player-in-game any-human-ally)
	(goal gl-cutter -1)
=>
	(chat-to-allies "Taunt 187 if you want me to cut.")
	(disable-self)
)
```

I have read it, not run it.

---

### 286

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - at least one of these:
>   - the focus player has more than 3 of `scorpion-line`, as far as I have seen
>   - at least one of these:
>     - the goal `gl-enemy-onager-count` is above 1
>     - the focus player has more than 0 of `bombard-cannon`, as far as I have seen
> - I have more than 4 of `monk`, those in training included
> - `ri-redemption` can be researched now
>
> then:
>
> - research `ri-redemption`
>
> Already defined in my file: `gl-enemy-onager-count`.

**Vitruvius:** ```per
(defrule
	(or
		(players-unit-type-count focus-player scorpion-line > 3)
		(or
			(up-compare-goal gl-enemy-onager-count > 1)
			(players-unit-type-count focus-player bombard-cannon > 0)
		)
	)
	(unit-type-count-total monk > 4)
	(can-research ri-redemption)
=>
	(research ri-redemption)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 287

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal unit-goal my-unique-unit-line)
> 	(players-unit-type-count focus-player eagle-warrior-line > 20)
> 	(civilian-population > 80)
> 	(building-type-count castle > 0)
> =>
> 	(set-goal unit-goal militiaman-line)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `unit-goal` is `my-unique-unit-line`
- the focus player has more than 20 of `eagle-warrior-line`, as far as I have seen
- I have more than 80 civilians
- I have more than 0 finished `castle`

then:

- set the goal `unit-goal` to `militiaman-line`
- switch this rule off, so that it works only once

`unit-goal`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 288

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(game-time > 2700)
> 	(goal ffa-game-goal -1)
> 	(goal increase-town-size-goal 0)
> 	(strategic-number sn-camp-max-distance < 90)
> =>
> 	(set-strategic-number sn-camp-max-distance 90)
> 	(set-strategic-number sn-defer-dropsite-update 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time > 2700)
	(goal ffa-game-goal -1)
	(goal increase-town-size-goal 0)
	(strategic-number sn-camp-max-distance < 90)
=>
	(set-strategic-number sn-camp-max-distance 90)
	(set-strategic-number sn-defer-dropsite-update 1)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 289

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the game began not in the post-Imperial Age
>
> then:
>
> - set the strategic number `sn-enable-training-queue` to 0
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(starting-age != post-imperial-age)
=>
	(set-strategic-number sn-enable-training-queue 0)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 290

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(or
> 		(goal gl-advanced-archery heavy-cannoneers)
> 		(goal gl-advanced-archery medium-cannoneers)
> 	)
> 	(up-compare-goal gl-enemy-spearman-count < 25)
> 	(up-compare-goal gl-enemy-camelry-count < 16)
> 	(players-unit-type-count focus-player teutonic-knight-line < 12)
> 	(set-goal gl-advanced-archery light-cannoneers)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(or
		(goal gl-advanced-archery heavy-cannoneers)
		(goal gl-advanced-archery medium-cannoneers)
	)
	(up-compare-goal gl-enemy-spearman-count < 25)
	(up-compare-goal gl-enemy-camelry-count < 16)
	(players-unit-type-count focus-player teutonic-knight-line < 12)
=>
	(set-goal gl-advanced-archery light-cannoneers)
)
```

I have read it, not run it.

---

### 291

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - always
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 42
> - set the strategic number `sn-wood-gatherer-percentage` to 44
> - set the strategic number `sn-gold-gatherer-percentage` to 14
> - set the goal `gl-eagles` to `extra-eagles`
>
> Already defined in my file: `gl-eagles`, `extra-eagles`.

**Vitruvius:** ```per
(defrule
	(true)
=>
	(set-strategic-number sn-food-gatherer-percentage 42)
	(set-strategic-number sn-wood-gatherer-percentage 44)
	(set-strategic-number sn-gold-gatherer-percentage 14)
	(set-goal gl-eagles extra-eagles)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 292

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(game-time > 15)
> 	(game-time < 60)
> 	(goal nr-map-goal -1)
> =>
> 	(set-goal strategy-goal flush)
> 	(set-goal unit-goal scout-cavalry)
> 	(set-goal ranged-unit-type-goal archer)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted more than 15 seconds
- the game has lasted less than 60 seconds (1 minute)
- the goal `nr-map-goal` is -1

then:

- set the goal `strategy-goal` to `flush`
- set the goal `unit-goal` to `scout-cavalry`
- set the goal `ranged-unit-type-goal` to `archer`
- switch this rule off, so that it works only once

`nr-map-goal`, `strategy-goal`, `flush`, `unit-goal`, `ranged-unit-type-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 293

> **They ask:** Change one thing: it should ask whether I have fewer than 6 of `town-center`, those under construction included.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(goal TC 1)
> 	(building-type-count-total town-center < 3)
> 	(building-type-count-total monastery > 1)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 34)
> 	(set-strategic-number sn-wood-gatherer-percentage 39)
> 	(set-strategic-number sn-gold-gatherer-percentage 27)
> 	(up-modify-sn sn-gold-gatherer-percentage g:- gl-gathered-relics)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(goal TC 1)
	(building-type-count-total town-center < 6)
	(building-type-count-total monastery > 1)
=>
	(set-strategic-number sn-food-gatherer-percentage 34)
	(set-strategic-number sn-wood-gatherer-percentage 39)
	(set-strategic-number sn-gold-gatherer-percentage 27)
	(up-modify-sn sn-gold-gatherer-percentage g:- gl-gathered-relics)
)
```

The condition was "I have fewer than 3 of `town-center`, those under construction included". Only its number has changed, from 3 to 6.

---

### 294

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is at most `mixed-map-style`
>
> then:
>
> - set the goal `gl-strategy` to `backup-strategy`
> - set the goal `gl-strategy-type` to `FC2`
> - set the goal `gl-strategy-aggressiveness-level` to `LOW`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `mixed-map-style`, `gl-strategy`, `backup-strategy`, `gl-strategy-type`, `FC2`, `gl-strategy-aggressiveness-level`, `LOW`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock <= mixed-map-style)
=>
	(set-goal gl-strategy backup-strategy)
	(set-goal gl-strategy-type FC2)
	(set-goal gl-strategy-aggressiveness-level LOW)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 295

> **They ask:** My AI script will not load since I added this rule. It should ask whether the game has lasted more than 2700 seconds (45 minutes).
>
> ```per
> (defrule
> 	(or
> 		(and
> 			(game-time 2700)
> 			(strategic-number sn-minimum-water-body-size-for-dock >= islands-map-landing-style)
> 		)
> 		(game-time > 4800)
> 	)
> =>
> 	(set-strategic-number sn-dropsite-separation-distance 10)
> 	(disable-self)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 2700)`.

```per
(defrule
	(or
		(and
			(game-time > 2700)
			(strategic-number sn-minimum-water-body-size-for-dock >= islands-map-landing-style)
		)
		(game-time > 4800)
	)
=>
	(set-strategic-number sn-dropsite-separation-distance 10)
	(disable-self)
)
```

I have read it, not run it.

---

### 296

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - all of these:
>     - I have more than 120 military units
>     - every enemy has fewer than 110 soldiers
>   - at least one of these:
>     - all of these:
>       - I have more than 110 military units
>       - every enemy has fewer than 100 soldiers
>     - at least one of these:
>       - all of these:
>         - I have more than 100 military units
>         - every enemy has fewer than 90 soldiers
>       - all of these:
>         - I have more than 90 military units
>         - every enemy has fewer than 80 soldiers
>
> then:
>
> - set the strategic number `215` to 1

**Vitruvius:** ```per
(defrule
	(or
		(and
			(military-population > 120)
			(players-military-population every-enemy < 110)
		)
		(or
			(and
				(military-population > 110)
				(players-military-population every-enemy < 100)
			)
			(or
				(and
					(military-population > 100)
					(players-military-population every-enemy < 90)
				)
				(and
					(military-population > 90)
					(players-military-population every-enemy < 80)
				)
			)
		)
	)
=>
	(set-strategic-number 215 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 297

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(goal RAM 1)
> 	(unit-type-count-total battering-ram-line < 1)
> 	(current-age == castle-age)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 37)
> 	(set-strategic-number sn-wood-gatherer-percentage 40)
> 	(set-strategic-number sn-gold-gatherer-percentage 23)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is at least `gv-feudal-up`
- the goal `RAM` is 1
- I have fewer than 1 of `battering-ram-line`, those in training included
- I am in the Castle Age

then:

- set the strategic number `sn-food-gatherer-percentage` to 37
- set the strategic number `sn-wood-gatherer-percentage` to 40
- set the strategic number `sn-gold-gatherer-percentage` to 23

`gl-current-age`, `gv-feudal-up`, `RAM`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 298

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal gl-advanced-archery heavy-cannoneers)
> 	(up-compare-goal gl-enemy-spearman-count < 25)
> 	(up-compare-goal gl-enemy-camelry-count < 14)
> 	(players-unit-type-count focus-player teutonic-knight-line < 12)
> =>
> 	(set-goal gl-advanced-archery light-cannoneers)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-advanced-archery heavy-cannoneers)
	(up-compare-goal gl-enemy-spearman-count < 25)
	(up-compare-goal gl-enemy-camelry-count < 14)
	(players-unit-type-count focus-player teutonic-knight-line < 12)
=>
	(set-goal gl-advanced-archery light-cannoneers)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 299

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have more than 0 of `mining-camp`, those under construction included
> - the goal `gl-current-age` is at least `gv-dark-up`
> - I have fewer than what stands in the goal `gl-max-farm-count` of `farm`, those under construction included
>
> then:
>
> - set the goal `gl-farming` to 1
>
> Already defined in my file: `gl-current-age`, `gv-dark-up`, `gl-max-farm-count`, `gl-farming`.

**Vitruvius:** ```per
(defrule
	(building-type-count-total mining-camp > 0)
	(up-compare-goal gl-current-age >= gv-dark-up)
	(building-type-count-total farm g:< gl-max-farm-count)
=>
	(set-goal gl-farming 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 300

> **They ask:** My AI script will not load since I added this rule. It should ask whether I am in the Dark Age.
>
> ```per
> (defrule
> 	(current-age dark-age)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 60)
> 	(set-strategic-number sn-wood-gatherer-percentage 40)
> 	(set-strategic-number sn-gold-gatherer-percentage 0)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age == dark-age)`.

```per
(defrule
	(current-age == dark-age)
=>
	(set-strategic-number sn-food-gatherer-percentage 60)
	(set-strategic-number sn-wood-gatherer-percentage 40)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
)
```

I have read it, not run it.

---

### 301

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I have more than 30 civilians
> - the strategic number `sn-minimum-water-body-size-for-dock` is `islands-map-water-style`
>
> then:
>
> - set the goal `DOCK` to 2
> - set the goal `gl-strategy` to `default`
> - set the goal `gl-current-age` to `gv-imperial`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `islands-map-water-style`, `DOCK`, `gl-strategy`, `default`, `gl-current-age`, `gv-imperial`.

**Vitruvius:** ```per
(defrule
	(civilian-population > 30)
	(strategic-number sn-minimum-water-body-size-for-dock == islands-map-water-style)
=>
	(set-goal DOCK 2)
	(set-goal gl-strategy default)
	(set-goal gl-current-age gv-imperial)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 302

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(current-age >= castle-age)
> 	(current-age-time > 60)
> 	(food-amount > 400)
> 	(gold-amount < 75)
> 	(can-train scout-cavalry-line)
> =>
> 	(train scout-cavalry-line)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Castle Age or later
- I have been in this age for more than 60 seconds (1 minute)
- I have more than 400 food
- I have less than 75 gold
- `scout-cavalry-line` can be trained now

then:

- train `scout-cavalry-line`

---

### 303

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
> 	(not (can-build dock))
> 	(unit-type-count eagle-warrior-line > 0)
> 	(building-type-count-total barracks == 0)
> 	(can-build barracks)
> =>
> 	(build barracks)
> )
> ```

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
	(not (can-build dock))
	(unit-type-count eagle-warrior-line > 0)
	(building-type-count-total barracks == 0)
	(can-build barracks)
=>
	(build barracks)
	(chat-local-to-self "building")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 304

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the game has lasted at least 20 seconds
> - the game has lasted less than 40 seconds
> - the strategic number `sn-maximum-gold-drop-distance` is 0
>
> then:
>
> - set the strategic number `sn-maximum-food-drop-distance` to `default-food-drop-distance`
> - set the strategic number `sn-maximum-wood-drop-distance` to 6
> - set the strategic number `sn-maximum-gold-drop-distance` to 6
> - set the strategic number `sn-maximum-stone-drop-distance` to 6
> - switch this rule off, so that it works only once
>
> Already defined in my file: `default-food-drop-distance`.

**Vitruvius:** ```per
(defrule
	(game-time >= 20)
	(game-time < 40)
	(strategic-number sn-maximum-gold-drop-distance == 0)
=>
	(set-strategic-number sn-maximum-food-drop-distance default-food-drop-distance)
	(set-strategic-number sn-maximum-wood-drop-distance 6)
	(set-strategic-number sn-maximum-gold-drop-distance 6)
	(set-strategic-number sn-maximum-stone-drop-distance 6)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 305

> **They ask:** My AI script will not load since I added this rule. It should ask whether I have fewer than 2 of `siege-workshop`, those under construction included.
>
> ```per
> (defrule
> 	(building-type-count-total siege-workshop 2)
> 	(building-type-count-total siege-workshop g:< gl-dm-workshop-number)
> 	(building-type-count-total barracks > 1)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total siege-workshop < 2)`.

```per
(defrule
	(building-type-count-total siege-workshop < 2)
	(building-type-count-total siege-workshop g:< gl-dm-workshop-number)
	(building-type-count-total barracks > 1)
=>
	(up-jump-rule 1)
)
```

I have read it, not run it.

---

### 306

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `unit-goal` is `knight`
> - `ri-long-swordsman` is researched
>
> then:
>
> - set the goal `unit-goal` to `militiaman-line`
> - set the goal `control-goal` to 0
>
> Already defined in my file: `unit-goal`, `control-goal`.

**Vitruvius:** ```per
(defrule
	(goal unit-goal knight)
	(research-completed ri-long-swordsman)
=>
	(set-goal unit-goal militiaman-line)
	(set-goal control-goal 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 307

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(true)
> =>
> 	(set-strategic-number sn-focus-player-number 0)
> 	(set-goal temp-goal2 11)
> )
> ```

**Vitruvius:** When all of this is true:

- always

then:

- set the strategic number `sn-focus-player-number` to 0
- set the goal `temp-goal2` to 11

`temp-goal2`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 308

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(goal gl-eternal-drush YES)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 15)
> 	(set-strategic-number sn-wood-gatherer-percentage 48)
> 	(set-strategic-number sn-gold-gatherer-percentage 8)
> 	(set-strategic-number sn-stone-gatherer-percentage 27)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(goal gl-eternal-drush YES)
=>
	(set-strategic-number sn-food-gatherer-percentage 15)
	(set-strategic-number sn-wood-gatherer-percentage 48)
	(set-strategic-number sn-gold-gatherer-percentage 8)
	(set-strategic-number sn-stone-gatherer-percentage 27)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 309

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the constant `gv-maximum-age` is above `feudal-age`
> - the goal `gl-feudal-infantry` is `men-at-arms`
> - at least one of these:
>   - the goal `gl-enemy-strategy` is `TRUSH`
>   - all of these:
>     - the goal `gl-current-age` is `gv-dark`
>     - I have exactly 0 military units
>
> then:
>
> - set the goal `gl-feudal-archery` to `archer-skirm`
> - set the goal `gl-feudal-infantry` to 0
>
> Already defined in my file: `gv-maximum-age`, `gl-feudal-infantry`, `men-at-arms`, `gl-enemy-strategy`, `TRUSH`, `gl-current-age`, `gv-dark`, `gl-feudal-archery`, `archer-skirm`.

**Vitruvius:** ```per
(defrule
	(up-compare-const gv-maximum-age > feudal-age)
	(goal gl-feudal-infantry men-at-arms)
	(or
		(goal gl-enemy-strategy TRUSH)
		(and
			(goal gl-current-age gv-dark)
			(military-population == 0)
		)
	)
=>
	(set-goal gl-feudal-archery archer-skirm)
	(set-goal gl-feudal-infantry 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 310

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I have more than 4 of `spearman-line`, those in training included.
>
> ```per
> (defrule
> 	(or
> 		(unit-type-count-total spearman-line 4)
> 		(goal gl-enemy-strategy KNIGHT-RUSH)
> 	)
> 	(can-research-with-escrow ri-pikeman)
> =>
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(set-escrow-percentage food 0)
> 	(set-escrow-percentage gold 0)
> 	(research ri-pikeman)
> )
> ```

**Vitruvius:** `unit-type-count-total` lacks its comparison. It has to say how it compares: `(unit-type-count-total spearman-line > 4)`.

```per
(defrule
	(or
		(unit-type-count-total spearman-line > 4)
		(goal gl-enemy-strategy KNIGHT-RUSH)
	)
	(can-research-with-escrow ri-pikeman)
=>
	(release-escrow food)
	(release-escrow gold)
	(set-escrow-percentage food 0)
	(set-escrow-percentage gold 0)
	(research ri-pikeman)
)
```

I have read it, not run it.

---

### 311

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the strategic number `sn-number-explore-groups` is above 1
> - my town is under attack
>
> then:
>
> - set the strategic number `sn-number-explore-groups` to 1
> - set the strategic number `sn-total-number-explorers` to 1
> - call back the scouting soldiers
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(strategic-number sn-number-explore-groups > 1)
	(town-under-attack)
=>
	(set-strategic-number sn-number-explore-groups 1)
	(set-strategic-number sn-total-number-explorers 1)
	(up-reset-scouts)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 312

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(gold-amount >= 1500)
> 	(wood-amount <= 200)
> 	(can-buy-commodity wood)
> =>
> 	(chat-local-to-self "Wood panic")
> 	(buy-commodity wood)
> )
> ```

**Vitruvius:** When all of this is true:

- I have at least 1500 gold
- I have at most 200 wood
- the market will sell me a lot of wood

then:

- write "Wood panic" on my own screen only
- buy a lot of wood

---

### 313

> **They ask:** Change one thing: it should ask whether the game has lasted more than 18 seconds.
>
> ```per
> (defrule
> 	(or
> 		(goal nr-map-goal 1)
> 		(building-type-count castle > 0)
> 	)
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> 	(game-time > 13)
> =>
> 	(set-goal strategy-goal rush)
> 	(set-goal unit-goal my-unique-unit-line)
> 	(set-goal uu-up-goal 1)
> 	(set-goal ranged-unit-type-goal 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(or
		(goal nr-map-goal 1)
		(building-type-count castle > 0)
	)
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(game-time > 18)
=>
	(set-goal strategy-goal rush)
	(set-goal unit-goal my-unique-unit-line)
	(set-goal uu-up-goal 1)
	(set-goal ranged-unit-type-goal 0)
	(disable-self)
)
```

The condition was "the game has lasted more than 13 seconds". Only its number has changed, from 13 to 18.

---

### 314

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-strategy` is `default`
> - I have exactly 0 finished `castle`
> - the game has lasted more than 1200 seconds (20 minutes)
> - the goal `gl-advanced-archery` is 0
> - the goal `gl-current-age` is `gv-imperial`
>
> then:
>
> - set the goal `gl-advanced-archery` to `heavy-archers`
>
> Already defined in my file: `gl-unit-selection-block`, `gl-strategy`, `default`, `gl-advanced-archery`, `gl-current-age`, `gv-imperial`, `heavy-archers`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(building-type-count castle == 0)
	(game-time > 1200)
	(goal gl-advanced-archery 0)
	(goal gl-current-age gv-imperial)
=>
	(set-goal gl-advanced-archery heavy-archers)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 315

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I have fewer than 1 of `archer-line`, those in training included.
>
> ```per
> (defrule
> 	(goal SLING 0)
> 	(goal POSITION FLANK)
> 	(up-compare-goal gl-current-age >= gv-dark-up)
> 	(goal gl-strategy-control SCRUSH)
> 	(up-compare-goal gl-enemy-cavalry-count < 2)
> 	(up-compare-const gv-meso-civ-enemy == 1)
> 	(unit-type-count-total archer-line 1)
> =>
> 	(set-goal gl-strategy-control SCRUSH-SKIRM)
> )
> ```

**Vitruvius:** `unit-type-count-total` lacks its comparison. It has to say how it compares: `(unit-type-count-total archer-line < 1)`.

```per
(defrule
	(goal SLING 0)
	(goal POSITION FLANK)
	(up-compare-goal gl-current-age >= gv-dark-up)
	(goal gl-strategy-control SCRUSH)
	(up-compare-goal gl-enemy-cavalry-count < 2)
	(up-compare-const gv-meso-civ-enemy == 1)
	(unit-type-count-total archer-line < 1)
=>
	(set-goal gl-strategy-control SCRUSH-SKIRM)
)
```

I have read it, not run it.

---

### 316

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `increase-town-size-goal` is 0
> - at least one of these:
>   - the goal `unit-goal` is `scout-cavalry`
>   - the goal `monk-threat-goal` is 1
> - I have fewer than 1 of `stable`, those under construction included
> - I have at least 175 wood
>
> then:
>
> - set the goal `increase-town-size-goal` to `stable`
> - start the timer `increase-town-size-timer` with 3 seconds
>
> Already defined in my file: `increase-town-size-goal`, `unit-goal`, `monk-threat-goal`, `increase-town-size-timer`.

**Vitruvius:** ```per
(defrule
	(goal increase-town-size-goal 0)
	(or
		(goal unit-goal scout-cavalry)
		(goal monk-threat-goal 1)
	)
	(building-type-count-total stable < 1)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal stable)
	(enable-timer increase-town-size-timer 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 317

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(or
> 		(goal gl-advanced-cavalry light-elephants)
> 		(goal gl-advanced-cavalry heavy-elephants)
> 	)
> 	(can-research-with-escrow ri-elite-battle-elephant)
> =>
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(research ri-elite-battle-elephant)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - the goal `gl-advanced-cavalry` is `light-elephants`
  - the goal `gl-advanced-cavalry` is `heavy-elephants`
- `ri-elite-battle-elephant` can be researched now if the saved resources count

then:

- free the saved food
- free the saved gold
- research `ri-elite-battle-elephant`

`gl-advanced-cavalry`, `light-elephants`, `heavy-elephants`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 318

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(building-type-count-total town-center >= tc-level-two)
> 	(goal unit-goal my-unique-unit-line)
> 	(or
> 		(and
> 			(goal monk-threat-goal 1)
> 			(map-type arena)
> 		)
> 		(or
> 			(players-unit-type-count any-enemy mangonel-line > 1)
> 			(players-unit-type-count any-enemy scorpion-line > 4)
> 		)
> 	)
> 	(wood-amount >= 200)
> 	(current-age >= castle-age)
> 	(building-type-count-total siege-workshop < 1)
> =>
> 	(set-goal increase-town-size-goal siege-workshop)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** ```per
(defrule
	(building-type-count-total town-center >= tc-level-two)
	(goal unit-goal my-unique-unit-line)
	(or
		(and
			(goal monk-threat-goal 1)
			(map-type arena)
		)
		(or
			(players-unit-type-count any-enemy mangonel-line > 1)
			(players-unit-type-count any-enemy scorpion-line > 4)
		)
	)
	(wood-amount >= 200)
	(current-age >= castle-age)
	(building-type-count-total siege-workshop < 1)
=>
	(set-goal increase-town-size-goal siege-workshop)
	(enable-timer increase-town-size-timer 3)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 319

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I am in the Castle Age or later
> - I have fewer than `max-num-cavalry-archers-in-castle-age` of `cavalry-archer-line`, those in training included
> - the goal `g-multiple-town-centers` is `gv-done`
> - `cavalry-archer-line` can be trained now
>
> then:
>
> - train `cavalry-archer-line`
>
> Already defined in my file: `max-num-cavalry-archers-in-castle-age`, `g-multiple-town-centers`, `gv-done`.

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(unit-type-count-total cavalry-archer-line < max-num-cavalry-archers-in-castle-age)
	(goal g-multiple-town-centers gv-done)
	(can-train cavalry-archer-line)
=>
	(train cavalry-archer-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 320

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(taunt-detected 1 66)
> 	(acknowledge-taunt 1 66)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(taunt-detected 1 66)
=>
	(acknowledge-taunt 1 66)
)
```

I have read it, not run it.

---

### 321

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-strategy` is `fc-notice`
> - the target player has at least 3 soldiers
> - the goal `gl-current-age` is `gv-dark`
>
> then:
>
> - set the goal `gl-strategy` to `flush`
> - set the goal `gl-strategy-type` to `basic-flush`
> - set the goal `gl-feudal-infantry` to `FLUSH-DEFENCE-MAA`
> - set the goal `gl-feudal-archery` to `FLUSH-DEFENCE-ARCHER`
>
> Already defined in my file: `gl-strategy`, `fc-notice`, `gl-current-age`, `gv-dark`, `flush`, `gl-strategy-type`, `basic-flush`, `gl-feudal-infantry`, `FLUSH-DEFENCE-MAA`, `gl-feudal-archery`, `FLUSH-DEFENCE-ARCHER`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy fc-notice)
	(players-military-population target-player >= 3)
	(goal gl-current-age gv-dark)
=>
	(set-goal gl-strategy flush)
	(set-goal gl-strategy-type basic-flush)
	(set-goal gl-feudal-infantry FLUSH-DEFENCE-MAA)
	(set-goal gl-feudal-archery FLUSH-DEFENCE-ARCHER)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 322

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(can-research ri-hand-cart)
> =>
> 	(research ri-hand-cart)
> )
> ```

**Vitruvius:** When all of this is true:

- `ri-hand-cart` can be researched now

then:

- research `ri-hand-cart`

---

### 323

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(game-time > 600)
> 	(building-type-count-total town-center > 0)
> 	(building-type-count town-center == 0)
> 	(building-type-count farm > 0)
> 	(population < 20)
> =>
> 	(delete-building farm)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(game-time > 600)
	(building-type-count-total town-center > 0)
	(building-type-count town-center == 0)
	(building-type-count farm > 0)
	(population < 20)
=>
	(delete-building farm)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 324

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have more than 1 finished `castle`
> - none of these:
>   - the goal `unit-goal` is `militiaman-line`
>   - the goal `unit-goal` is `my-unique-unit-line`
>
> then:
>
> - set the goal `unit-goal` to `my-unique-unit-line`
> - set the goal `uu-up-goal` to 1
> - switch this rule off, so that it works only once
>
> Already defined in my file: `unit-goal`, `uu-up-goal`.

**Vitruvius:** ```per
(defrule
	(building-type-count castle > 1)
	(nor
		(goal unit-goal militiaman-line)
		(goal unit-goal my-unique-unit-line)
	)
=>
	(set-goal unit-goal my-unique-unit-line)
	(set-goal uu-up-goal 1)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 325

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(building-type-count town-center > 0)
> 	(goal increase-town-size-goal town-center)
> 	(building-type-count-total town-center < 5)
> 	(can-build town-center)
> =>
> 	(build town-center)
> 	(set-strategic-number sn-allow_adjacent-dropsites 1)
> )
> ```

**Vitruvius:** `sn-allow_adjacent-dropsites` is not a strategic number. It is called `sn-allow-adjacent-dropsites`.

```per
(defrule
	(building-type-count town-center > 0)
	(goal increase-town-size-goal town-center)
	(building-type-count-total town-center < 5)
	(can-build town-center)
=>
	(build town-center)
	(set-strategic-number sn-allow-adjacent-dropsites 1)
)
```

I have read it, not run it.

---

### 326

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - this is not so:
>   - the goal `g-multiple-town-centers` is `gv-done`
> - I have more than 200 gold
> - I have less than 275 wood
> - the market will sell me a lot of wood
>
> then:
>
> - buy a lot of wood
>
> Already defined in my file: `g-multiple-town-centers`, `gv-done`.

**Vitruvius:** ```per
(defrule
	(not (goal g-multiple-town-centers gv-done))
	(gold-amount > 200)
	(wood-amount < 275)
	(can-buy-commodity wood)
=>
	(buy-commodity wood)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 327

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal gl-eew-strategy-type fast-imp)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(dropsite-min-distance stone < 4)
> 	(building-type-count-total castle == 0)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 32)
> 	(set-strategic-number sn-wood-gatherer-percentage 34)
> 	(set-strategic-number sn-gold-gatherer-percentage 8)
> 	(set-strategic-number sn-stone-gatherer-percentage 26)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-eew-strategy-type` is `fast-imp`
- the goal `gl-current-age` is at least `gv-feudal-up`
- the nearest stone lies less than 4 tiles from a drop site
- I have exactly 0 of `castle`, those under construction included

then:

- set the strategic number `sn-food-gatherer-percentage` to 32
- set the strategic number `sn-wood-gatherer-percentage` to 34
- set the strategic number `sn-gold-gatherer-percentage` to 8
- set the strategic number `sn-stone-gatherer-percentage` to 26

`gl-eew-strategy-type`, `fast-imp`, `gl-current-age`, `gv-feudal-up`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 328

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(current-age >= castle-age)
> 	(research-completed ri-scale-mail)
> 	(goal gl-advanced-infantry heavy-swordsmen)
> 	(up-compare-goal gl-military-percentage > 35)
> 	(players-unit-type-count focus-player slinger < 7)
> 	(up-compare-goal gl-enemy-gunpowder-count < 8)
> 	(up-compare-goal gl-enemy-archer-count < 8)
> =>
> 	(set-goal gl-enable-skirmishers 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(research-completed ri-scale-mail)
	(goal gl-advanced-infantry heavy-swordsmen)
	(up-compare-goal gl-military-percentage > 35)
	(players-unit-type-count focus-player slinger < 7)
	(up-compare-goal gl-enemy-gunpowder-count < 8)
	(up-compare-goal gl-enemy-archer-count < 8)
=>
	(set-goal gl-enable-skirmishers 0)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 329

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-current-age` is `gv-dark`
> - the goal `gl-my-villager-count-total` is below 25
> - not all of these together:
>   - the difficulty compares as `== hardest`
>   - the goal `gl-my-villager-count-total` is above 20
> - the goal `gl-loomless-boar-hunting` is `YES`
> - the goal `gl-uncommon-settings` is not `YES`
> - the starting resources compare as `== low-resources`
>
> then:
>
> - set the strategic number `sn-enable-training-queue` to 1
>
> Already defined in my file: `gl-current-age`, `gv-dark`, `gl-my-villager-count-total`, `gl-loomless-boar-hunting`, `YES`, `gl-uncommon-settings`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-dark)
	(up-compare-goal gl-my-villager-count-total < 25)
	(nand
		(difficulty == hardest)
		(up-compare-goal gl-my-villager-count-total > 20)
	)
	(goal gl-loomless-boar-hunting YES)
	(up-compare-goal gl-uncommon-settings != YES)
	(starting-resources == low-resources)
=>
	(set-strategic-number sn-enable-training-queue 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 330

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(current-age == castle-age)
> 	(current-age-time < 240)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 34)
> 	(set-strategic-number sn-wood-gatherer-percentage 42)
> 	(set-strategic-number sn-gold-gatherer-percentage 24)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(current-age == castle-age)
	(current-age-time < 240)
=>
	(set-strategic-number sn-food-gatherer-percentage 34)
	(set-strategic-number sn-wood-gatherer-percentage 42)
	(set-strategic-number sn-gold-gatherer-percentage 24)
)
```

I have read it, not run it.

---

### 331

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the game has lasted less than `relative-gt-1800` seconds
>
> then:
>
> - set the goal `gl-my-town-size` to `min-added-tc-distance`
>
> Already defined in my file: `relative-gt-1800`, `gl-my-town-size`, `min-added-tc-distance`.

**Vitruvius:** ```per
(defrule
	(game-time < relative-gt-1800)
=>
	(set-goal gl-my-town-size min-added-tc-distance)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 332

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(players-building-type-count target-player stone-wall-line > 4)
> 	(goal POSITION POCKET)
> 	(or
> 		(building-type-count-total town-center < 3)
> 		(game-time < 1260)
> 	)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** When all of this is true:

- the target player has more than 4 of `stone-wall-line`, as far as I have seen
- the goal `POSITION` is `POCKET`
- at least one of these:
  - I have fewer than 3 of `town-center`, those under construction included
  - the game has lasted less than 1260 seconds (21 minutes)

then:

- skip the next rule of the file

`POSITION`, `POCKET`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 333

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
> 	(research-available ri-fast-fire-ship)
> 	(building-type-count dock > 0)
> =>
> 	(set-escrow-percentage wood 20)
> 	(set-escrow-percentage gold 20)
> 	(set-goal escrow-purpose-goal navy)
> )
> ```

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
	(research-available ri-fast-fire-ship)
	(building-type-count dock > 0)
=>
	(set-escrow-percentage wood 20)
	(set-escrow-percentage gold 20)
	(set-goal escrow-purpose-goal navy)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 334

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-strategy` is `castle-drop`
> - I am in the Castle Age
> - the nearest stone lies more than 3 tiles from a drop site
> - I have exactly 0 of `castle`, those under construction included
> - I have been in this age for less than 40 seconds
> - I have less than 201 stone
>
> then:
>
> - set the goal `gl-strategy` to `knight-rush`
> - say "The castle drop was a total failure" to my own player
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-strategy`, `castle-drop`, `knight-rush`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy castle-drop)
	(current-age == castle-age)
	(dropsite-min-distance stone > 3)
	(building-type-count-total castle == 0)
	(current-age-time < 40)
	(stone-amount < 201)
=>
	(set-goal gl-strategy knight-rush)
	(chat-to-player my-player-number "The castle drop was a total failure")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 335

> **They ask:** My AI script will not load since I added this rule. It should ask whether I am in the Feudal Age.
>
> ```per
> (defrule
> 	(current-age feudal-age)
> 	(gold-amount >= 600)
> 	(stone-amount <= 100)
> 	(commodity-buying-price stone <= 200)
> 	(can-buy-commodity stone)
> =>
> 	(chat-local-to-self "need stone")
> 	(buy-commodity stone)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age == feudal-age)`.

```per
(defrule
	(current-age == feudal-age)
	(gold-amount >= 600)
	(stone-amount <= 100)
	(commodity-buying-price stone <= 200)
	(can-buy-commodity stone)
=>
	(chat-local-to-self "need stone")
	(buy-commodity stone)
)
```

I have read it, not run it.

---

### 336

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `strategy-goal` is not `boom`
> - the goal `unit-goal` is `knight`
> - the nearest stone lies at most 6 tiles from a drop site
> - I have at least `tc-level-four` of `town-center`, those under construction included
> - the goal `control-goal` is not `my-unique-unit-line`
> - I have fewer than 100 civilians
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 48
> - set the strategic number `sn-wood-gatherer-percentage` to 31
> - set the strategic number `sn-gold-gatherer-percentage` to 18
> - set the strategic number `sn-stone-gatherer-percentage` to 3
>
> Already defined in my file: `strategy-goal`, `boom`, `unit-goal`, `tc-level-four`, `control-goal`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal strategy-goal != boom)
	(goal unit-goal knight)
	(dropsite-min-distance stone <= 6)
	(building-type-count-total town-center >= tc-level-four)
	(up-compare-goal control-goal != my-unique-unit-line)
	(civilian-population < 100)
=>
	(set-strategic-number sn-food-gatherer-percentage 48)
	(set-strategic-number sn-wood-gatherer-percentage 31)
	(set-strategic-number sn-gold-gatherer-percentage 18)
	(set-strategic-number sn-stone-gatherer-percentage 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 337

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(strategic-number sn-maximum-town-size < 40)
> 	(town-under-attack)
> 	(not (timer-triggered under-attack-timer))
> 	(goal under-attack-goal 3)
> =>
> 	(set-goal under-attack-goal 1)
> 	(chat-local-to-self "attack was not over yet")
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-maximum-town-size` is below 40
- my town is under attack
- this is not so:
  - the timer `under-attack-timer` has run out
- the goal `under-attack-goal` is 3

then:

- set the goal `under-attack-goal` to 1
- write "attack was not over yet" on my own screen only

`under-attack-timer`, `under-attack-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 338

> **They ask:** Change one thing: it should ask whether the game has lasted more than 1010 seconds (16 minutes 50).
>
> ```per
> (defrule
> 	(game-time > 960)
> 	(up-compare-goal kill-scouts-goal < 1)
> =>
> 	(up-jump-rule 7)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time > 1010)
	(up-compare-goal kill-scouts-goal < 1)
=>
	(up-jump-rule 7)
)
```

The condition was "the game has lasted more than 960 seconds (16 minutes)". Only its number has changed, from 960 to 1010.

---

### 339

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I play `turkish`
> - player 3 is a valid player
> - the goal `gl-strategy` is `turkish-fast-imp`
> - the goal `gl-rush-suitability-on-map` is at least `LOW`
> - the goal `SLING` is 0
> - the goal `POSITION` is `FLANK`
>
> then:
>
> - set the goal `gl-strategy` to `castle-drop`
> - set the goal `gl-strategy-type` to `FC2`
> - set the goal `gl-strategy-aggressiveness-level` to `LOW`
>
> Already defined in my file: `gl-strategy`, `turkish-fast-imp`, `gl-rush-suitability-on-map`, `LOW`, `SLING`, `POSITION`, `FLANK`, `castle-drop`, `gl-strategy-type`, `FC2`, `gl-strategy-aggressiveness-level`.

**Vitruvius:** ```per
(defrule
	(civ-selected turkish)
	(player-valid 3)
	(goal gl-strategy turkish-fast-imp)
	(up-compare-goal gl-rush-suitability-on-map >= LOW)
	(goal SLING 0)
	(goal POSITION FLANK)
=>
	(set-goal gl-strategy castle-drop)
	(set-goal gl-strategy-type FC2)
	(set-goal gl-strategy-aggressiveness-level LOW)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 340

> **They ask:** My AI script will not load since I added this rule. It should ask whether the game has lasted more than 1500 seconds (25 minutes).
>
> ```per
> (defrule
> 	(goal gl-strategy sling)
> 	(up-compare-goal gl-current-age >= gv-feudal)
> 	(map-type migration)
> 	(game-time 1500)
> =>
> 	(up-modify-sn sn-food-gatherer-percentage c:- 1)
> 	(up-modify-sn sn-wood-gatherer-percentage c:- 2)
> 	(up-modify-sn sn-gold-gatherer-percentage c:- 1)
> 	(up-modify-sn sn-stone-gatherer-percentage c:+ 4)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 1500)`.

```per
(defrule
	(goal gl-strategy sling)
	(up-compare-goal gl-current-age >= gv-feudal)
	(map-type migration)
	(game-time > 1500)
=>
	(up-modify-sn sn-food-gatherer-percentage c:- 1)
	(up-modify-sn sn-wood-gatherer-percentage c:- 2)
	(up-modify-sn sn-gold-gatherer-percentage c:- 1)
	(up-modify-sn sn-stone-gatherer-percentage c:+ 4)
)
```

I have read it, not run it.

---

### 341

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-dark-up`
>
> then:
>
> - set the goal `gl-strategy-control` to `RESET`
> - set the goal `gl-disable-mining-upgrades` to `YES`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-current-age`, `gv-dark-up`, `gl-strategy-control`, `RESET`, `gl-disable-mining-upgrades`, `YES`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-dark-up)
=>
	(set-goal gl-strategy-control RESET)
	(set-goal gl-disable-mining-upgrades YES)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 342

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(goal gl-eternal-drush YES)
> 	(game-time > 2400)
> 	(or
> 		(game-time > 2800)
> 		(current-age-time > 750)
> 	)
> =>
> 	(set-goal gl-strategy default)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-eternal-drush` is `YES`
- the game has lasted more than 2400 seconds (40 minutes)
- at least one of these:
  - the game has lasted more than 2800 seconds (46 minutes 40)
  - I have been in this age for more than 750 seconds (12 minutes 30)

then:

- set the goal `gl-strategy` to `default`
- switch this rule off, so that it works only once

`gl-eternal-drush`, `YES`, `gl-strategy`, `default`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 343

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(current-age == dark-age)
> 	(random-number > 70)
> 	(building-type-count gate > 0)
> 	(game-time < 60)
> =>
> 	(set-goal unit-goal monk)
> 	(set-goal strategy-goal fast-imp)
> 	(set-goal control-goal 0)
> 	(set-goal ranged-unit-type-goal monk)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age == dark-age)
	(random-number > 70)
	(building-type-count gate > 0)
	(game-time < 60)
=>
	(set-goal unit-goal monk)
	(set-goal strategy-goal fast-imp)
	(set-goal control-goal 0)
	(set-goal ranged-unit-type-goal monk)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 344

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-strategy` is `krush`
> - at least one of these:
>   - the goal `gl-current-age` is at least `gv-castle-up`
>   - at least one of these:
>     - the game has lasted more than 2400 seconds (40 minutes)
>     - all of these:
>       - the constant `dm-pala-in-tech-tree` is 0
>       - the game has lasted more than 2160 seconds (36 minutes)
>
> then:
>
> - set the goal `gl-strategy` to `default`
>
> Already defined in my file: `gl-strategy`, `krush`, `gl-current-age`, `gv-castle-up`, `dm-pala-in-tech-tree`, `default`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy krush)
	(or
		(up-compare-goal gl-current-age >= gv-castle-up)
		(or
			(game-time > 2400)
			(and
				(up-compare-const dm-pala-in-tech-tree == 0)
				(game-time > 2160)
			)
		)
	)
=>
	(set-goal gl-strategy default)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 345

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal gl-DRUSH-CONTROL MILITIAS-DONE)
> 	(unit-type-count scout-unit == 1)
> 	(unit-type-count militiaman-line > 0)
> 	(goal gl-dodging-TC -1)
> 	(goal gl-scout-added-to-drush added)
> =>
> 	(set-strategic-number sn-number_explore-groups 0)
> 	(set-strategic-number sn-total-number-explorers 0)
> 	(up-reset-scouts)
> )
> ```

**Vitruvius:** `sn-number_explore-groups` is not a strategic number. It is called `sn-number-explore-groups`.

```per
(defrule
	(goal gl-DRUSH-CONTROL MILITIAS-DONE)
	(unit-type-count scout-unit == 1)
	(unit-type-count militiaman-line > 0)
	(goal gl-dodging-TC -1)
	(goal gl-scout-added-to-drush added)
=>
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-total-number-explorers 0)
	(up-reset-scouts)
)
```

I have read it, not run it.

---

### 346

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
> - the goal `increase-town-size-goal` is 0
> - I have more than 0 of `blacksmith`, those under construction included
> - I have fewer than 3 of `barracks`, those under construction included
> - at least one of these:
>   - I have fewer than 2 of `barracks`, those under construction included
>   - I have more than 0 of `monastery`, those under construction included
> - the goal `unit-goal` is `eagle-warrior`
> - the goal `strategy-goal` is `rush`
> - I have at least 175 wood
>
> then:
>
> - set the goal `increase-town-size-goal` to `barracks`
> - start the timer `increase-town-size-timer` with 3 seconds
>
> Already defined in my file: `water-islands`, `increase-town-size-goal`, `unit-goal`, `strategy-goal`, `rush`, `increase-town-size-timer`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(goal increase-town-size-goal 0)
	(building-type-count-total blacksmith > 0)
	(building-type-count-total barracks < 3)
	(or
		(building-type-count-total barracks < 2)
		(building-type-count-total monastery > 0)
	)
	(goal unit-goal eagle-warrior)
	(goal strategy-goal rush)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal barracks)
	(enable-timer increase-town-size-timer 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 347

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(game-time > 120)
> 	(up-compare-goal increase-town-size-goal != siege-workshop)
> 	(building-type-count-total siege-workshop == 0)
> 	(wood-amount >= 200)
> 	(current-age == castle-age)
> =>
> 	(set-goal increase-town-size-goal siege-workshop)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted more than 120 seconds (2 minutes)
- the goal `increase-town-size-goal` is not `siege-workshop`
- I have exactly 0 of `siege-workshop`, those under construction included
- I have at least 200 wood
- I am in the Castle Age

then:

- set the goal `increase-town-size-goal` to `siege-workshop`
- start the timer `increase-town-size-timer` with 3 seconds

`increase-town-size-goal`, `increase-town-size-timer`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 348

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(up-compare-const gv-2-player-game == 1)
> 	(civ-selected persian)
> 	(players-civ any-enemy aztec)
> 	(game-time > 30)
> =>
> 	(chat-to-all "Expected.")
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(up-compare-const gv-2-player-game == 1)
	(civ-selected persian)
	(players-civ any-enemy aztec)
	(game-time > 30)
=>
	(chat-to-all "Expected.")
	(disable-self)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 349

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the game has lasted less than 2100 seconds (35 minutes)
> - the goal `hostilities-goal` is 0
> - the timer `attack-timer` has run out
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
>
> then:
>
> - set the goal `raid-goal` to 2
>
> Already defined in my file: `hostilities-goal`, `attack-timer`, `water-islands`, `raid-goal`.

**Vitruvius:** ```per
(defrule
	(game-time < 2100)
	(goal hostilities-goal 0)
	(timer-triggered attack-timer)
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
=>
	(set-goal raid-goal 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 350

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-castle-up)
> 	(goal TC 1)
> =>
> 	(up-modify-sn sn-food-gatherer-percent c:+ 5)
> 	(up-modify-sn sn-wood-gatherer-percentage c:+ 5)
> 	(up-modify-sn sn-gold-gatherer-percentage c:- 10)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(goal gl-current-age gv-castle-up)
	(goal TC 1)
=>
	(up-modify-sn sn-food-gatherer-percentage c:+ 5)
	(up-modify-sn sn-wood-gatherer-percentage c:+ 5)
	(up-modify-sn sn-gold-gatherer-percentage c:- 10)
)
```

I have read it, not run it.

---

### 351

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-castle-up`
> - the constant `mush-strength` is below 50
> - the population limit of the game is at least 70
>
> then:
>
> - set the goal `gl-strategy` to `default`
> - skip the next 45 rules of the file
>
> Already defined in my file: `gl-current-age`, `gv-castle-up`, `mush-strength`, `gl-strategy`, `default`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle-up)
	(up-compare-const mush-strength < 50)
	(population-cap >= 70)
=>
	(set-goal gl-strategy default)
	(up-jump-rule 45)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 352

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(not (goal g-multiple-town-centers gv-done))
> 	(wood-amount > 2000)
> =>
> 	(set-goal g-multiple-town-centers gv-done)
> 	(chat-local-to-self "Overriding TC goal, got too much spare wood.")
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- this is not so:
  - the goal `g-multiple-town-centers` is `gv-done`
- I have more than 2000 wood

then:

- set the goal `g-multiple-town-centers` to `gv-done`
- write "Overriding TC goal, got too much spare wood." on my own screen only
- switch this rule off, so that it works only once

`g-multiple-town-centers`, `gv-done`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 353

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - at least one of these:
>   - I have at least 200 gold
>   - I have not exactly 1 finished `town-center`
>
> then:
>
> - take what stands in the goal `gl-gold-villagers` from the goal `gl-sum-villagers`
> - set the goal `gl-gold-villagers` to 0
> - skip the next 3 rules of the file
>
> Already defined in my file: `gl-sum-villagers`, `gl-gold-villagers`.

**Vitruvius:** ```per
(defrule
	(or
		(gold-amount >= 200)
		(building-type-count town-center != 1)
	)
=>
	(up-modify-goal gl-sum-villagers g:- gl-gold-villagers)
	(set-goal gl-gold-villagers 0)
	(up-jump-rule 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 354

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-sling-counter-type` is `anti-sling`
> - the goal `gl-enemy-sling` is at least 1
> - the goal `gl-enemy-sling` is at most 8
>
> then:
>
> - skip the next 5 rules of the file
>
> Already defined in my file: `gl-sling-counter-type`, `anti-sling`, `gl-enemy-sling`.

**Vitruvius:** ```per
(defrule
	(goal gl-sling-counter-type anti-sling)
	(up-compare-goal gl-enemy-sling >= 1)
	(up-compare-goal gl-enemy-sling <= 8)
=>
	(up-jump-rule 5)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

[Next page](rules_v1_06.md)
