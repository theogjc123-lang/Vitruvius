# For the next class: real rules of real AIs, to read, write, change and mend, page 6 of 25

### 355

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal MILITARY 1)
> 	(unit-type-count monk > 20)
> 	(unit-type-count spearman-line < 10)
> 	(players-unit-type-count focus-player scout-cavalry-line > 15)
> =>
> 	(chat-to-all "Does light cavalry counter monks?")
> 	(disable-self)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal MILITARY 1)
	(unit-type-count monk > 20)
	(unit-type-count spearman-line < 10)
	(players-unit-type-count focus-player scout-cavalry-line > 15)
=>
	(chat-to-all "Does light cavalry counter monks?")
	(disable-self)
)
```

I have read it, not run it.

---

### 356

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-strategy` is not `eternal-drush`
> - the target player has more than 0 of `lumber-camp`, as far as I have seen
> - the goal `gl-DRUSH-CONTROL` is not `MILITIAS-DONE`
> - the strategic number `sn-number-explore-groups` is above 0
> - I have fewer than 3 of `militiaman-line`, those in training included
> - the game has lasted less than 570 seconds (9 minutes 30)
> - the size of the map is `tiny`
> - I have exactly 1 of `scout-unit` alive
>
> then:
>
> - nothing
>
> Already defined in my file: `gl-strategy`, `eternal-drush`, `gl-DRUSH-CONTROL`, `MILITIAS-DONE`, `scout-unit`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-strategy != eternal-drush)
	(players-building-type-count target-player lumber-camp > 0)
	(up-compare-goal gl-DRUSH-CONTROL != MILITIAS-DONE)
	(strategic-number sn-number-explore-groups > 0)
	(unit-type-count-total militiaman-line < 3)
	(game-time < 570)
	(map-size tiny)
	(unit-type-count scout-unit == 1)
=>
	(do-nothing)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 357

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(players-unit-type-count every-enemy archer-line == 0)
> 	(players-unit-type-count every-enemy skirmisher-line == 0)
> 	(players-unit-type-count every-enemy knight-line == 0)
> 	(players-unit-type-count every-enemy mangonel-line == 0)
> 	(players-unit-type-count every-enemy scorpion-line == 0)
> 	(players-unit-type-count every-enemy trebuchet == 0)
> 	(players-unit-type-count every-enemy villager == 0)
> 	(players-unit-type-count every-enemy bombard-cannon == 0)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** When all of this is true:

- every enemy has exactly 0 of `archer-line`, as far as I have seen
- every enemy has exactly 0 of `skirmisher-line`, as far as I have seen
- every enemy has exactly 0 of `knight-line`, as far as I have seen
- every enemy has exactly 0 of `mangonel-line`, as far as I have seen
- every enemy has exactly 0 of `scorpion-line`, as far as I have seen
- every enemy has exactly 0 of `trebuchet`, as far as I have seen
- every enemy has exactly 0 of `villager`, as far as I have seen
- every enemy has exactly 0 of `bombard-cannon`, as far as I have seen

then:

- skip the next rule of the file

---

### 358

> **They ask:** Change one thing: it should ask whether I have more than 6 of `town-center`, those under construction included.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(game-time > 2100)
> 	(building-type-count-total stable > 5)
> 	(building-type-count-total town-center > 3)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 41)
> 	(set-strategic-number sn-wood-gatherer-percentage 25)
> 	(set-strategic-number sn-gold-gatherer-percentage 31)
> 	(set-strategic-number sn-stone-gatherer-percentage 3)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle-up)
	(game-time > 2100)
	(building-type-count-total stable > 5)
	(building-type-count-total town-center > 6)
=>
	(set-strategic-number sn-food-gatherer-percentage 41)
	(set-strategic-number sn-wood-gatherer-percentage 25)
	(set-strategic-number sn-gold-gatherer-percentage 31)
	(set-strategic-number sn-stone-gatherer-percentage 3)
)
```

The condition was "I have more than 3 of `town-center`, those under construction included". Only its number has changed, from 3 to 6.

---

### 359

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
> - the goal `increase-town-size-goal` is 0
> - the goal `strategy-goal` is `rush`
> - the goal `unit-goal` is `militiaman-line`
> - I have fewer than 2 of `barracks`, those under construction included
> - I have more than 0 of `blacksmith`, those under construction included
> - `ri-double-bit-axe` is researched
> - `ri-horse-collar` is researched
> - I have at least 175 wood
>
> then:
>
> - set the goal `increase-town-size-goal` to `barracks`
> - start the timer `increase-town-size-timer` with 3 seconds
>
> Already defined in my file: `water-islands`, `increase-town-size-goal`, `strategy-goal`, `rush`, `unit-goal`, `increase-town-size-timer`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(goal increase-town-size-goal 0)
	(goal strategy-goal rush)
	(goal unit-goal militiaman-line)
	(building-type-count-total barracks < 2)
	(building-type-count-total blacksmith > 0)
	(research-completed ri-double-bit-axe)
	(research-completed ri-horse-collar)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal barracks)
	(enable-timer increase-town-size-timer 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 360

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal gl-strategy mongol-boom)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(building-type-count-total castle == 0)
> 	(stone-amount < castle-stone)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 30)
> 	(set-strategic-number sn-wood-gatherer-percentage 36)
> 	(set-strategic-number sn-gold-gatherer-percentage 5)
> 	(set-strategic-number sn-stone-gatherer-percentage 29)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(goal gl-strategy mongol-boom)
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

I have read it, not run it.

---

### 361

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-strategy` is not `mongol-boom`
> - the game has lasted more than 1200 seconds (20 minutes)
>
> then:
>
> - skip the next 29 rules of the file
>
> Already defined in my file: `gl-strategy`, `mongol-boom`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-strategy != mongol-boom)
	(game-time > 1200)
=>
	(up-jump-rule 29)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 362

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(current-age == feudal-age)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 40)
> 	(set-strategic-number sn-wood-gatherer-percentage 50)
> 	(set-strategic-number sn-gold-gatherer-percentage 10)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> 	(chat-local-to-self "Resources distribution: 60 30 10 0")
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Feudal Age

then:

- set the strategic number `sn-food-gatherer-percentage` to 40
- set the strategic number `sn-wood-gatherer-percentage` to 50
- set the strategic number `sn-gold-gatherer-percentage` to 10
- set the strategic number `sn-stone-gatherer-percentage` to 0
- write "Resources distribution: 60 30 10 0" on my own screen only
- switch this rule off, so that it works only once

---

### 363

> **They ask:** Change one thing: it should ask whether I have more than 5 of `light-cavalry`, those in training included.
>
> ```per
> (defrule
> 	(goal combi 1)
> 	(goal military-techs 1)
> 	(unit-type-count-total light-cavalry > 3)
> 	(can-research-with-escrow ri-hussar)
> =>
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(release-escrow stone)
> 	(research ri-hussar)
> 	(chat-local-to-self "research hussar")
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal combi 1)
	(goal military-techs 1)
	(unit-type-count-total light-cavalry > 5)
	(can-research-with-escrow ri-hussar)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-hussar)
	(chat-local-to-self "research hussar")
)
```

The condition was "I have more than 3 of `light-cavalry`, those in training included". Only its number has changed, from 3 to 5.

---

### 364

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-unit-spreading-count` is 10
>
> then:
>
> - set the goal `gl-unit-spreading-count` to 11
> - set the strategic number `sn-task-ungrouped-soldiers` to 0
>
> Already defined in my file: `gl-unit-spreading-count`.

**Vitruvius:** ```per
(defrule
	(goal gl-unit-spreading-count 10)
=>
	(set-goal gl-unit-spreading-count 11)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 365

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(taunt-detected any-human-ally 36)
> 	(up-jump-rule 4)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(taunt-detected any-human-ally 36)
=>
	(up-jump-rule 4)
)
```

I have read it, not run it.

---

### 366

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the constant `wood-bonus-civ` is 1
> - the goal `gl-current-age` is at least `gv-castle`
>
> then:
>
> - add 3 to the strategic number `sn-food-gatherer-percentage`
> - take 3 from the strategic number `sn-wood-gatherer-percentage`
>
> Already defined in my file: `wood-bonus-civ`, `gl-current-age`, `gv-castle`.

**Vitruvius:** ```per
(defrule
	(up-compare-const wood-bonus-civ == 1)
	(up-compare-goal gl-current-age >= gv-castle)
=>
	(up-modify-sn sn-food-gatherer-percentage c:+ 3)
	(up-modify-sn sn-wood-gatherer-percentage c:- 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 367

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(or
> 		(goal unit-goal my-unique-unit-line)
> 		(goal unit-goal scorpion)
> 	)
> 	(goal monk-threat-goal 0)
> 	(game-time < 2700)
> 	(not (research-completed my-unique-unit-upgrade))
> =>
> 	(up-jump-rule 3)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - the goal `unit-goal` is `my-unique-unit-line`
  - the goal `unit-goal` is `scorpion`
- the goal `monk-threat-goal` is 0
- the game has lasted less than 2700 seconds (45 minutes)
- this is not so:
  - `my-unique-unit-upgrade` is researched

then:

- skip the next 3 rules of the file

`unit-goal`, `monk-threat-goal`, `my-unique-unit-upgrade`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 368

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal duc-control-goal pat-wp1)
> 	(up-compare-goal local-last-goal > 2)
> 	(or
> 		(up-compare-goal local-last-goal > 5)
> 		(military-population < 6)
> 	)
> 	(goal waypoint2-goal -1)
> =>
> 	(set-goal split-rule-goal 44)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal duc-control-goal pat-wp1)
	(up-compare-goal local-last-goal > 2)
	(or
		(up-compare-goal local-last-goal > 5)
		(military-population < 6)
	)
	(goal waypoint2-goal -1)
=>
	(set-goal split-rule-goal 44)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 369

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have more than `high-number-upgrade` of `spearman-line` alive
> - `ri-halberdier` is open to my civilization and its requirements are met
>
> then:
>
> - save 67 percent of the gold that comes in
> - set the goal `escrow-purpose-goal` to `ri-halberdier`
>
> Already defined in my file: `high-number-upgrade`, `escrow-purpose-goal`.

**Vitruvius:** ```per
(defrule
	(unit-type-count spearman-line > high-number-upgrade)
	(research-available ri-halberdier)
=>
	(set-escrow-percentage gold 67)
	(set-goal escrow-purpose-goal ri-halberdier)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 370

> **They ask:** Find the mistake in this rule, please. It should ask whether the game has lasted less than 1500 seconds (25 minutes).
>
> ```per
> (defrule
> 	(game-time 1500)
> 	(or
> 		(players-building-type-count every-enemy monastery > 1)
> 		(and
> 			(players-building-type-count every-enemy castle > 0)
> 			(players-unit-type-count every-enemy monk > 3)
> 		)
> 	)
> 	(can-research ri-light-cavalry)
> =>
> 	(research ri-light-cavalry)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time < 1500)`.

```per
(defrule
	(game-time < 1500)
	(or
		(players-building-type-count every-enemy monastery > 1)
		(and
			(players-building-type-count every-enemy castle > 0)
			(players-unit-type-count every-enemy monk > 3)
		)
	)
	(can-research ri-light-cavalry)
=>
	(research ri-light-cavalry)
)
```

I have read it, not run it.

---

### 371

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the strategic number `sn-target-player-number` is what stands in the goal `threat-player-goal`
> - the strategic number `sn-maximum-town-size` is at least 60
> - the goal `increase-town-size-goal` is 0
> - the goal `save-wood-goal` is 0
> - I have at least `tc-level-four` of `town-center`, those under construction included
> - I have more than 1400 wood
> - `ri-siege-ram` is researched
> - I have fewer than 3 of `siege-workshop`, those under construction included
> - `siege-workshop` can be built now
>
> then:
>
> - build `siege-workshop` near the enemy
>
> Already defined in my file: `threat-player-goal`, `increase-town-size-goal`, `save-wood-goal`, `tc-level-four`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-target-player-number g:== threat-player-goal)
	(strategic-number sn-maximum-town-size >= 60)
	(goal increase-town-size-goal 0)
	(goal save-wood-goal 0)
	(building-type-count-total town-center >= tc-level-four)
	(wood-amount > 1400)
	(research-completed ri-siege-ram)
	(building-type-count-total siege-workshop < 3)
	(can-build siege-workshop)
=>
	(build-forward siege-workshop)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 372

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
> 	(goal unit-goal my-unique-unit-line)
> 	(goal nr-map-goal -1)
> 	(or
> 		(or
> 			(civ-selected gothic)
> 			(civ-selected saracen)
> 		)
> 		(or
> 			(civ-selected turkish)
> 			(civ-selected spanish)
> 		)
> 	)
> 	(current-age-time < 600)
> =>
> 	(up-jump-rule 3)
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-minimum-water-body-size-for-dock` is below `water-mixed`
- the goal `unit-goal` is `my-unique-unit-line`
- the goal `nr-map-goal` is -1
- at least one of these:
  - at least one of these:
    - I play `gothic`
    - I play `saracen`
  - at least one of these:
    - I play `turkish`
    - I play `spanish`
- I have been in this age for less than 600 seconds (10 minutes)

then:

- skip the next 3 rules of the file

`water-mixed`, `unit-goal`, `nr-map-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 373

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(goal gl-eew-strategy-type boom)
> 	(goal gl-panic-xbow-counter YES)
> 	(unit-type-count-total scorpion-line < 7)
> 	(can-train-with-escrow scorpion-line)
> =>
> 	(release-escrow wood)
> 	(release-escrow gold)
> 	(train scorpion-line)
> 	(set-goal gl-panic-xbow-counter 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(goal gl-eew-strategy-type boom)
	(goal gl-panic-xbow-counter YES)
	(unit-type-count-total scorpion-line < 7)
	(can-train-with-escrow scorpion-line)
=>
	(release-escrow wood)
	(release-escrow gold)
	(train scorpion-line)
	(set-goal gl-panic-xbow-counter 0)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 374

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - this is not so:
>   - the goal `CASTLE` is 0
> - I play `persian`
> - I am in the Castle Age
> - I have been in this age for less than 200 seconds (3 minutes 20)
>
> then:
>
> - add 120 to the goal `gl-food-gp-points`
> - add 140 to the goal `gl-wood-gp-points`
> - add 10 to the goal `gl-gold-gp-points`
>
> Already defined in my file: `CASTLE`, `gl-food-gp-points`, `gl-wood-gp-points`, `gl-gold-gp-points`.

**Vitruvius:** ```per
(defrule
	(not (goal CASTLE 0))
	(civ-selected persian)
	(current-age == castle-age)
	(current-age-time < 200)
=>
	(up-modify-goal gl-food-gp-points c:+ 120)
	(up-modify-goal gl-wood-gp-points c:+ 140)
	(up-modify-goal gl-gold-gp-points c:+ 10)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 375

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I have at most 2 of `town-center`, those under construction included.
>
> ```per
> (defrule
> 	(building-type-count-total town-center 2)
> 	(or
> 		(goal gl-defending-ally YES)
> 		(or
> 			(goal gl-patrol-defence patrol-on)
> 			(up-compare-goal TSA >= 1)
> 		)
> 	)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total town-center <= 2)`.

```per
(defrule
	(building-type-count-total town-center <= 2)
	(or
		(goal gl-defending-ally YES)
		(or
			(goal gl-patrol-defence patrol-on)
			(up-compare-goal TSA >= 1)
		)
	)
=>
	(up-jump-rule 1)
)
```

I have read it, not run it.

---

### 376

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - at least one of these:
>   - I play `celtic`
>   - I play `mayan`
> - `ri-guilds` is researched
> - the goal `gl-gathered-relics` is below 5
> - at least one of these:
>   - the nearest gold lies exactly -1 tiles from a drop site
>   - the nearest gold lies more than 35 tiles from a drop site
>
> then:
>
> - add 60 to the goal `gl-food-gp-points`
>
> Already defined in my file: `gl-gathered-relics`, `gl-food-gp-points`.

**Vitruvius:** ```per
(defrule
	(or
		(civ-selected celtic)
		(civ-selected mayan)
	)
	(research-completed ri-guilds)
	(up-compare-goal gl-gathered-relics < 5)
	(or
		(dropsite-min-distance gold == -1)
		(dropsite-min-distance gold > 35)
	)
=>
	(up-modify-goal gl-food-gp-points c:+ 60)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 377

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(or
> 		(players-unit-type-count focus-player knight-line > 2)
> 		(goal gl-enemy-strategy KNIGHT-RUSH)
> 	)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 47)
> 	(set-strategic-number sn-wood-gatherer-percentage 36)
> 	(set-strategic-number sn-gold-gatherer-percentage 17)
> 	(up-modify-sn sn-gold-gatherer-percentage g:- gl-gathered-relics)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is at least `gv-feudal-up`
- at least one of these:
  - the focus player has more than 2 of `knight-line`, as far as I have seen
  - the goal `gl-enemy-strategy` is `KNIGHT-RUSH`

then:

- set the strategic number `sn-food-gatherer-percentage` to 47
- set the strategic number `sn-wood-gatherer-percentage` to 36
- set the strategic number `sn-gold-gatherer-percentage` to 17
- take what stands in the goal `gl-gathered-relics` from the strategic number `sn-gold-gatherer-percentage`

`gl-current-age`, `gv-feudal-up`, `gl-enemy-strategy`, `KNIGHT-RUSH`, `gl-gathered-relics`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 378

> **They ask:** Change one thing: it should ask whether I have fewer than 1 of `barracks`, those under construction included.
>
> ```per
> (defrule
> 	(or
> 		(current-age > dark-age)
> 		(goal g-age-status gv-advancing-to-feudal)
> 	)
> 	(building-type-count-total barracks < 2)
> 	(can-build barracks)
> =>
> 	(build barracks)
> 	(set-strategic-number sn-maximum-town-size 2)
> )
> ```

**Vitruvius:** ```per
(defrule
	(or
		(current-age > dark-age)
		(goal g-age-status gv-advancing-to-feudal)
	)
	(building-type-count-total barracks < 1)
	(can-build barracks)
=>
	(build barracks)
	(set-strategic-number sn-maximum-town-size 2)
)
```

The condition was "I have fewer than 2 of `barracks`, those under construction included". Only its number has changed, from 2 to 1.

---

### 379

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have more than 1 of `mangonel-line`, those in training included
> - not all of these together:
>   - the target player has more than 0 of `castle`, as far as I have seen
>   - I have fewer than 5 of `battering-ram-line`, those in training included
> - the goal `gl-my-UU-count-total` is below 9
> - `my-unique-unit-line` can be trained now
>
> then:
>
> - train `my-unique-unit-line`
>
> Already defined in my file: `gl-my-UU-count-total`.

**Vitruvius:** ```per
(defrule
	(unit-type-count-total mangonel-line > 1)
	(nand
		(players-building-type-count target-player castle > 0)
		(unit-type-count-total battering-ram-line < 5)
	)
	(up-compare-goal gl-my-UU-count-total < 9)
	(can-train my-unique-unit-line)
=>
	(train my-unique-unit-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 380

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy-class basic-class)
> 	(players-civ focus-player incan)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(set-goal gl-advanced-cavalry heavy-elephants)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy-class basic-class)
	(players-civ focus-player incan)
	(up-compare-goal gl-current-age >= gv-castle-up)
=>
	(set-goal gl-advanced-cavalry heavy-elephants)
)
```

I have read it, not run it.

---

### 381

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I am in the Castle Age or later
> - the constant `boom-type` is `paladin`
> - I have more than 2 of `town-center`, those under construction included
> - at least one of these:
>   - I have more than 3 of `town-center`, those under construction included
>   - I have at least 100 stone
>
> then:
>
> - set the strategic number `sn-stone-gatherer-percentage` to 0
>
> Already defined in my file: `boom-type`.

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(up-compare-const boom-type == paladin)
	(building-type-count-total town-center > 2)
	(or
		(building-type-count-total town-center > 3)
		(stone-amount >= 100)
	)
=>
	(set-strategic-number sn-stone-gatherer-percentage 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 382

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(goal gl-strategy-control MEN-AT-ARMS)
> 	(or
> 		(unit-type-count-total militiaman-line < 70)
> 		(players-military-population focus-player > 50)
> 	)
> 	(not (research-available ri-man-at-arms))
> 	(unit-type-count-total militiaman-line < 120)
> 	(can-train militiaman-line)
> =>
> 	(train militiaman-line)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-strategy-control` is `MEN-AT-ARMS`
- at least one of these:
  - I have fewer than 70 of `militiaman-line`, those in training included
  - the focus player has more than 50 soldiers
- this is not so:
  - `ri-man-at-arms` is open to my civilization and its requirements are met
- I have fewer than 120 of `militiaman-line`, those in training included
- `militiaman-line` can be trained now

then:

- train `militiaman-line`

`gl-strategy-control`, `MEN-AT-ARMS`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 383

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(can-research imperial-age)
> =>
> 	(research imperial-age)
> 	(set-goal g-age-status gv-advancing-to-imperial)
> 	(set-goal g-want-next-age gv-no)
> 	(chat-to-allies "Researching Imperial Age")
> )
> ```

**Vitruvius:** ```per
(defrule
	(can-research imperial-age)
=>
	(research imperial-age)
	(set-goal g-age-status gv-advancing-to-imperial)
	(set-goal g-want-next-age gv-no)
	(chat-to-allies "Researching Imperial Age")
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 384

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-market-build-priority` is at least 0
> - this is not so:
>   - `market` can be built now
>
> then:
>
> - set the goal `gl-market-build-priority` to -1
>
> Already defined in my file: `gl-market-build-priority`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-market-build-priority >= 0)
	(not (can-build market))
=>
	(set-goal gl-market-build-priority -1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 385

> **They ask:** Find the mistake in this rule, please. It should ask whether I am in the Dark Age.
>
> ```per
> (defrule
> 	(current-age dark-age)
> 	(goal nr-map-goal -1)
> 	(random-number < 67)
> =>
> 	(set-goal unit-goal archer)
> 	(set-goal ranged-unit-type-goal archer)
> 	(disable-self)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age == dark-age)`.

```per
(defrule
	(current-age == dark-age)
	(goal nr-map-goal -1)
	(random-number < 67)
=>
	(set-goal unit-goal archer)
	(set-goal ranged-unit-type-goal archer)
	(disable-self)
)
```

I have read it, not run it.

---

### 386

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-DRUSH` is `YES`
> - the goal `gl-target-player-distance` is at most 90
> - at least one of these:
>   - the target player has more than 0 of `lumber-camp`, as far as I have seen
>   - at least one of these:
>     - the target player has more than 0 of `mining-camp`, as far as I have seen
>     - the target player has more than 0 of `mill`, as far as I have seen
> - the game has lasted less than 600 seconds (10 minutes)
>
> then:
>
> - skip the next rule of the file
>
> Already defined in my file: `gl-DRUSH`, `YES`, `gl-target-player-distance`.

**Vitruvius:** ```per
(defrule
	(goal gl-DRUSH YES)
	(up-compare-goal gl-target-player-distance <= 90)
	(or
		(players-building-type-count target-player lumber-camp > 0)
		(or
			(players-building-type-count target-player mining-camp > 0)
			(players-building-type-count target-player mill > 0)
		)
	)
	(game-time < 600)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 387

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(building-type-count-total castle > 1)
> 	(goal unit-goal knight)
> =>
> 	(set-goal unit-goal my-unique-unit-line)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- I have more than 1 of `castle`, those under construction included
- the goal `unit-goal` is `knight`

then:

- set the goal `unit-goal` to `my-unique-unit-line`
- switch this rule off, so that it works only once

`unit-goal`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 388

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(research-completed ri-loom)
> 	(or
> 		(unit-type-count villager > 16)
> 		(unit-type-count villager-hunter == 0)
> 	)
> 	(dropsite-min-distance boar-hunting < 32)
> 	(up-compare-goal boar-hunting-goal < 1)
> =>
> 	(set-goal split-rule-goal 52)
> 	(chat-local-to-self "initialize boar hunting")
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(research-completed ri-loom)
	(or
		(unit-type-count villager > 16)
		(unit-type-count villager-hunter == 0)
	)
	(dropsite-min-distance boar-hunting < 32)
	(up-compare-goal boar-hunting-goal < 1)
=>
	(set-goal split-rule-goal 52)
	(chat-local-to-self "initialize boar hunting")
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 389

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-modern-build-order` is 1000
>
> then:
>
> - set the goal `gl-modern-build-order` to -1
> - nothing
>
> Already defined in my file: `gl-modern-build-order`.

**Vitruvius:** ```per
(defrule
	(goal gl-modern-build-order 1000)
=>
	(set-goal gl-modern-build-order -1)
	(do-nothing)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 390

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(population >= sixty-percent-pop)
> 	(players-building-count target-player > 0)
> 	(research-completed ri-elite-eagle-warrior)
> 	(unit-type-count eagle-warrior-line > 25)
> 	(players-current-age target-player <= castle-age)
> 	(or
> 		(unit-type-count battering-ram-line >= 2)
> 		(players-building-type-count target-player castle == 0)
> 	)
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> =>
> 	(set-goal attack-goal 2)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(population >= sixty-percent-pop)
	(players-building-count target-player > 0)
	(research-completed ri-elite-eagle-warrior)
	(unit-type-count eagle-warrior-line > 25)
	(players-current-age target-player <= castle-age)
	(or
		(unit-type-count battering-ram-line >= 2)
		(players-building-type-count target-player castle == 0)
	)
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
=>
	(set-goal attack-goal 2)
)
```

I have read it, not run it.

---

### 391

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `g-resign` is `gv-yes`
> - I have exactly 0 finished `watch-tower`
> - I have exactly 0 finished `guard-tower`
> - I have exactly 0 finished `keep`
> - I have exactly 0 finished `bombard-tower`
> - I have exactly 0 finished `castle`
>
> then:
>
> - say "GG!" to everyone
> - resign
> - switch this rule off, so that it works only once
>
> Already defined in my file: `g-resign`, `gv-yes`.

**Vitruvius:** ```per
(defrule
	(goal g-resign gv-yes)
	(building-type-count watch-tower == 0)
	(building-type-count guard-tower == 0)
	(building-type-count keep == 0)
	(building-type-count bombard-tower == 0)
	(building-type-count castle == 0)
=>
	(chat-to-all "GG!")
	(resign)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 392

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal TSA 1)
> 	(population > almost-full-pop)
> 	(unit-type-count unpacked-trebuchet > 5)
> =>
> 	(chat-to-all "Today's forecast says: Meteors.")
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `TSA` is 1
- my population is more than `almost-full-pop`
- I have more than 5 of `unpacked-trebuchet` alive

then:

- say "Today's forecast says: Meteors." to everyone
- switch this rule off, so that it works only once

`TSA`, `almost-full-pop`, `unpacked-trebuchet`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 393

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(unit-type-count cavalry-archer >= 20)
> 	(research-completed ri-leather-archer-armor)
> 	(or
> 		(research-completed ri-bloodlines)
> 		(not (research-available ri-bloodlines))
> 	)
> 	(can-research ri-husbandry)
> =>
> 	(research ri-husbandry)
> )
> ```

**Vitruvius:** ```per
(defrule
	(unit-type-count cavalry-archer >= 20)
	(research-completed ri-leather-archer-armor)
	(or
		(research-completed ri-bloodlines)
		(not (research-available ri-bloodlines))
	)
	(can-research ri-husbandry)
=>
	(research ri-husbandry)
	(chat-local-to-self "researching")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 394

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-late-villager-age`
> - the goal `gl-strategy` is not `michi-boom`
> - the goal `gl-strategy` is not `castle-sling`
>
> then:
>
> - set the strategic number `sn-enable-training-queue` to 0
>
> Already defined in my file: `gl-current-age`, `gv-late-villager-age`, `gl-strategy`, `michi-boom`, `castle-sling`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-late-villager-age)
	(up-compare-goal gl-strategy != michi-boom)
	(up-compare-goal gl-strategy != castle-sling)
=>
	(set-strategic-number sn-enable-training-queue 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 395

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(current-age == castle-age)
> 	(gold-amount >= 1000)
> 	(wood-amount <= 200)
> 	(commodity-buying-price wood <= 100)
> 	(can-buy-commodity wood)
> =>
> 	(chat-local-to-self "Wood panic")
> 	(buy-commodity wood)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(current-age == castle-age)
	(gold-amount >= 1000)
	(wood-amount <= 200)
	(commodity-buying-price wood <= 100)
	(can-buy-commodity wood)
=>
	(chat-local-to-self "Wood panic")
	(buy-commodity wood)
)
```

I have read it, not run it.

---

### 396

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `increase-town-size-goal` is 0
> - the goal `strategy-goal` is `flush`
> - I have at least `tc-level-two` finished `town-center`
> - the goal `unit-goal` is `default-ranged`
> - at least one of these:
>   - at least one of these:
>     - I play `frankish`
>     - I play `persian`
>   - at least one of these:
>     - I play `spanish`
>     - I play `teutonic`
> - I have fewer than 2 of `stable`, those under construction included
> - I have at least 175 wood
>
> then:
>
> - set the goal `increase-town-size-goal` to `stable`
> - start the timer `increase-town-size-timer` with 3 seconds
>
> Already defined in my file: `increase-town-size-goal`, `strategy-goal`, `flush`, `tc-level-two`, `unit-goal`, `default-ranged`, `increase-town-size-timer`.

**Vitruvius:** ```per
(defrule
	(goal increase-town-size-goal 0)
	(goal strategy-goal flush)
	(building-type-count town-center >= tc-level-two)
	(goal unit-goal default-ranged)
	(or
		(or
			(civ-selected frankish)
			(civ-selected persian)
		)
		(or
			(civ-selected spanish)
			(civ-selected teutonic)
		)
	)
	(building-type-count-total stable < 2)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal stable)
	(enable-timer increase-town-size-timer 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 397

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(game-time < 20)
> 	(goal gl-strategy eew-strategy)
> 	(goal gl-eew-strategy-type boom)
> 	(up-compare-const gv-meso-civ-enemy == 1)
> =>
> 	(set-goal gl-strategy eew-strategy)
> 	(set-goal gl-eew-strategy-type fast-imp)
> 	(set-goal gl-strategy-aggressiveness-level VERY-LOW)
> 	(set-goal gl-strategy-type FI)
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted less than 20 seconds
- the goal `gl-strategy` is `eew-strategy`
- the goal `gl-eew-strategy-type` is `boom`
- the constant `gv-meso-civ-enemy` is 1

then:

- set the goal `gl-strategy` to `eew-strategy`
- set the goal `gl-eew-strategy-type` to `fast-imp`
- set the goal `gl-strategy-aggressiveness-level` to `VERY-LOW`
- set the goal `gl-strategy-type` to `FI`

`gl-strategy`, `eew-strategy`, `gl-eew-strategy-type`, `boom`, `gv-meso-civ-enemy`, `fast-imp` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 398

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(or
> 		(and
> 			(unit-type-count villager >= villager-monastery)
> 			(or
> 				(goal position-goal pocket)
> 				(not (player-in-game any-ally))
> 			)
> 		)
> 		(unit-type-count villager >= 18)
> 	)
> 	(can-build monastery)
> 	(building-type-count-total monastery < 1)
> =>
> 	(build monastery)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(or
		(and
			(unit-type-count villager >= villager-monastery)
			(or
				(goal position-goal pocket)
				(not (player-in-game any-ally))
			)
		)
		(unit-type-count villager >= 18)
	)
	(can-build monastery)
	(building-type-count-total monastery < 1)
=>
	(build monastery)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 399

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - `castle-age` can be researched now
>
> then:
>
> - research `castle-age`
> - set the goal `g-age-status` to `gv-advancing-to-castle`
> - set the goal `g-want-next-age` to `gv-no`
> - say "Researching Castle Age" to the allies
>
> Already defined in my file: `g-age-status`, `gv-advancing-to-castle`, `g-want-next-age`, `gv-no`.

**Vitruvius:** ```per
(defrule
	(can-research castle-age)
=>
	(research castle-age)
	(set-goal g-age-status gv-advancing-to-castle)
	(set-goal g-want-next-age gv-no)
	(chat-to-allies "Researching Castle Age")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 400

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal combi 1)
> 	(goal military-techs 1)
> 	(unit-type-count archer > 6)
> 	(can-research-with-escrow ri-crossbow)
> =>
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(release-escrow stone)
> 	(research ri-crossbow)
> 	(chat-local-to-self "research crossbow")
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal combi 1)
	(goal military-techs 1)
	(unit-type-count archer > 6)
	(can-research-with-escrow ri-crossbow)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-crossbow)
	(chat-local-to-self "research crossbow")
)
```

I have read it, not run it.

---

### 401

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is at least `islands-map-landing-style`
> - the goal `MILITARY` is at least 1
> - at least one of these:
>   - I have more than 25 warships
>   - the game has lasted more than 600 seconds (10 minutes)
> - some enemy has more than 0 of `wonder`, as far as I have seen
> - the strategic number `sn-maximum-town-size` is below 250
>
> then:
>
> - set the strategic number `sn-maximum-town-size` to 250
>
> Already defined in my file: `islands-map-landing-style`, `MILITARY`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock >= islands-map-landing-style)
	(up-compare-goal MILITARY >= 1)
	(or
		(warboat-count > 25)
		(game-time > 600)
	)
	(players-building-type-count any-enemy wonder > 0)
	(strategic-number sn-maximum-town-size < 250)
=>
	(set-strategic-number sn-maximum-town-size 250)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 402

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
> 	(research-available ri-galleon)
> 	(building-type-count dock > 0)
> =>
> 	(set-escrow-percentage wood 20)
> 	(set-escrow-percentage food 20)
> 	(set-goal escrow-purpose-goal navy)
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-minimum-water-body-size-for-dock` is `water-islands`
- `ri-galleon` is open to my civilization and its requirements are met
- I have more than 0 finished `dock`

then:

- save 20 percent of the wood that comes in
- save 20 percent of the food that comes in
- set the goal `escrow-purpose-goal` to `navy`

`water-islands`, `escrow-purpose-goal`, `navy`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 403

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(or
> 		(strategic-number sn-stone-gatherer-percentage > 0)
> 		(game-time > 1770)
> 	)
> 	(strategic-number sn-stone-dropsite-distance > 3)
> =>
> 	(set-strategic-number sn-stone-dropsite-distance 3)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(or
		(strategic-number sn-stone-gatherer-percentage > 0)
		(game-time > 1770)
	)
	(strategic-number sn-stone-dropsite-distance > 3)
=>
	(set-strategic-number sn-stone-dropsite-distance 3)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 404

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the population limit of the game is at least 200
> - the goal `SLING` is 0
> - the focus player has a population of at least `almost-full-pop`
> - my population is more than 80
> - my population is fewer than 120
> - my town is under attack
> - the game has lasted more than 3000 seconds (50 minutes)
>
> then:
>
> - say "hmm" to everyone
> - switch this rule off, so that it works only once
>
> Already defined in my file: `SLING`, `almost-full-pop`.

**Vitruvius:** ```per
(defrule
	(population-cap >= 200)
	(goal SLING 0)
	(players-population focus-player >= almost-full-pop)
	(population > 80)
	(population < 120)
	(town-under-attack)
	(game-time > 3000)
=>
	(chat-to-all "hmm")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 405

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(up-compare-goal gl-eagles != 0)
> 	(research-available ri-elite-eagle-warrior)
> 	(up-compare-goal gl-enemy-units-in-town < 10)
> 	(up-compare-goal gl-enemy-gunpowder-count < 10)
> =>
> 	(up-jump-rule 2)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(up-compare-goal gl-eagles != 0)
	(research-available ri-elite-eagle-warrior)
	(up-compare-goal gl-enemy-units-in-town < 10)
	(up-compare-goal gl-enemy-gunpowder-count < 10)
=>
	(up-jump-rule 2)
)
```

I have read it, not run it.

---

### 406

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - this is not so:
>   - `ri-double-bit-axe` is open to my civilization and its requirements are met
> - `ri-gold-mining` can be researched now
>
> then:
>
> - research `ri-gold-mining`
> - say "Researching gold mining." to the allies

**Vitruvius:** ```per
(defrule
	(not (research-available ri-double-bit-axe))
	(can-research ri-gold-mining)
=>
	(research ri-gold-mining)
	(chat-to-allies "Researching gold mining.")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 407

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(or
> 		(goal gl-strategy war-galley-rush)
> 		(goal gl-strategy fire-ship-rush)
> 	)
> 	(warboat-count > 6)
> =>
> 	(set-strategic-number sn-enemy-sighted-response-distance 17)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - the goal `gl-strategy` is `war-galley-rush`
  - the goal `gl-strategy` is `fire-ship-rush`
- I have more than 6 warships

then:

- set the strategic number `sn-enemy-sighted-response-distance` to 17

`gl-strategy`, `war-galley-rush`, `fire-ship-rush`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 408

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(timer-triggered one-minute-timer)
> 	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
> 	(food-amount > 1500)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 0)
> 	(set-strategic-number sn-wood-gatherer-percentage 55)
> 	(set-strategic-number sn-gold-gatherer-percentage 40)
> 	(set-strategic-number sn-stone-gatherer-percentage 5)
> )
> ```

**Vitruvius:** ```per
(defrule
	(timer-triggered one-minute-timer)
	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
	(food-amount > 1500)
=>
	(set-strategic-number sn-food-gatherer-percentage 0)
	(set-strategic-number sn-wood-gatherer-percentage 55)
	(set-strategic-number sn-gold-gatherer-percentage 40)
	(set-strategic-number sn-stone-gatherer-percentage 5)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 409

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-current-age` is `gv-castle`
> - I play `teutonic`
> - at least one of these:
>   - the goal `TC` is below 1
>   - I have at least 75 civilians
>
> then:
>
> - add 2 to the strategic number `sn-food-gatherer-percentage`
> - take 4 from the strategic number `sn-wood-gatherer-percentage`
> - add 2 to the strategic number `sn-gold-gatherer-percentage`
>
> Already defined in my file: `gl-current-age`, `gv-castle`, `TC`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-castle)
	(civ-selected teutonic)
	(or
		(up-compare-goal TC < 1)
		(civilian-population >= 75)
	)
=>
	(up-modify-sn sn-food-gatherer-percentage c:+ 2)
	(up-modify-sn sn-wood-gatherer-percentage c:- 4)
	(up-modify-sn sn-gold-gatherer-percentage c:+ 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 410

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(game-time < 2400)
> 	(up-compare-goal second-enemy-goal != -1)
> 	(players-current-age any-enemy == imperial-age)
> =>
> 	(up-modify-sn sn-focus_player-number g:= second-enemy-goal)
> )
> ```

**Vitruvius:** `sn-focus_player-number` is not a strategic number. It is called `sn-focus-player-number`.

```per
(defrule
	(game-time < 2400)
	(up-compare-goal second-enemy-goal != -1)
	(players-current-age any-enemy == imperial-age)
=>
	(up-modify-sn sn-focus-player-number g:= second-enemy-goal)
)
```

I have read it, not run it.

---

### 411

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - some enemy is still playing
> - at least one of these:
>   - every enemy plays `aztec`
>   - at least one of these:
>     - every enemy plays `mayan`
>     - every enemy plays `incan`
>
> then:
>
> - set the goal `meso-enemy-goal` to 1
> - switch this rule off, so that it works only once
>
> Already defined in my file: `meso-enemy-goal`.

**Vitruvius:** ```per
(defrule
	(player-in-game any-enemy)
	(or
		(players-civ every-enemy aztec)
		(or
			(players-civ every-enemy mayan)
			(players-civ every-enemy incan)
		)
	)
=>
	(set-goal meso-enemy-goal 1)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 412

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(or
> 		(and
> 			(players-civ focus-player aztec)
> 			(players-unit-type-count focus-player knight-line > 9)
> 		)
> 		(and
> 			(civ-selected aztec)
> 			(unit-type-count knight-line > 9)
> 		)
> 	)
> =>
> 	(chat-to-all "Aztec krush?")
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - all of these:
    - the focus player plays `aztec`
    - the focus player has more than 9 of `knight-line`, as far as I have seen
  - all of these:
    - I play `aztec`
    - I have more than 9 of `knight-line` alive

then:

- say "Aztec krush?" to everyone
- switch this rule off, so that it works only once

---

### 413

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(game-time > 20)
> 	(game-time < 60)
> 	(goal strategy-goal boom)
> 	(goal unit-goal my-unique-unit-line)
> 	(up-compare-goal ranged-unit-type-goal != scorpion)
> 	(up-compare-goal ranged-unit-type-goal != monk)
> 	(up-compare-goal ranged-unit-type-goal != gunpowder-class)
> =>
> 	(set-goal ranged-unit-type-goal uu)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time > 20)
	(game-time < 60)
	(goal strategy-goal boom)
	(goal unit-goal my-unique-unit-line)
	(up-compare-goal ranged-unit-type-goal != scorpion)
	(up-compare-goal ranged-unit-type-goal != monk)
	(up-compare-goal ranged-unit-type-goal != gunpowder-class)
=>
	(set-goal ranged-unit-type-goal uu)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 414

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `TSA` is not 1
> - the strategic number `sn-minimum-water-body-size-for-dock` is `wood-exhaustion`
> - the strategic number `sn-number-civilian-militia` is not 0
>
> then:
>
> - set the strategic number `sn-allow-civilian-offense` to 0
> - set the strategic number `sn-allow-civilian-defense` to 3
> - set the strategic number `sn-number-civilian-militia` to 0
>
> Already defined in my file: `TSA`, `wood-exhaustion`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal TSA != 1)
	(strategic-number sn-minimum-water-body-size-for-dock == wood-exhaustion)
	(strategic-number sn-number-civilian-militia != 0)
=>
	(set-strategic-number sn-allow-civilian-offense 0)
	(set-strategic-number sn-allow-civilian-defense 3)
	(set-strategic-number sn-number-civilian-militia 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 415

> **They ask:** Find the mistake in this rule, please. It should ask whether I have more than 0 of `market`, those under construction included.
>
> ```per
> (defrule
> 	(goal gl-strategy sling)
> 	(up-compare-goal gl-current-age >= gv-feudal)
> 	(goal SLING 6)
> 	(strategic-number sn-minimum-water-body-size-for-dock == land-map-style)
> 	(building-type-count-total market 0)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 46)
> 	(set-strategic-number sn-wood-gatherer-percentage 38)
> 	(set-strategic-number sn-gold-gatherer-percentage 12)
> 	(set-strategic-number sn-stone-gatherer-percentage 4)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total market > 0)`.

```per
(defrule
	(goal gl-strategy sling)
	(up-compare-goal gl-current-age >= gv-feudal)
	(goal SLING 6)
	(strategic-number sn-minimum-water-body-size-for-dock == land-map-style)
	(building-type-count-total market > 0)
=>
	(set-strategic-number sn-food-gatherer-percentage 46)
	(set-strategic-number sn-wood-gatherer-percentage 38)
	(set-strategic-number sn-gold-gatherer-percentage 12)
	(set-strategic-number sn-stone-gatherer-percentage 4)
)
```

I have read it, not run it.

---

### 416

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - my population is at least `del-civ-pop`
> - I have more than 4 of `bombard-tower` alive
> - `my-unique-research` can be researched now if the saved resources count
>
> then:
>
> - free the saved gold
> - research `my-unique-research`
>
> Already defined in my file: `del-civ-pop`.

**Vitruvius:** ```per
(defrule
	(population >= del-civ-pop)
	(unit-type-count bombard-tower > 4)
	(can-research-with-escrow my-unique-research)
=>
	(release-escrow gold)
	(research my-unique-research)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 417

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(timer-triggered reset-town-size-timer)
> 	(population >= 60)
> =>
> 	(disable-timer reset-town-size-timer)
> 	(set-strategic-number sn-number-attack-groups 0)
> 	(set-strategic-number sn-disable-attack-groups 0)
> 	(set-strategic-number sn-maximum-town-size 16)
> 	(set-strategic-number sn-safe-town-size safe-town)
> )
> ```

**Vitruvius:** When all of this is true:

- the timer `reset-town-size-timer` has run out
- my population is at least 60

then:

- stop the timer `reset-town-size-timer`
- set the strategic number `sn-number-attack-groups` to 0
- set the strategic number `sn-disable-attack-groups` to 0
- set the strategic number `sn-maximum-town-size` to 16
- set the strategic number `sn-safe-town-size` to `safe-town`

`reset-town-size-timer`, `safe-town`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 418

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the population limit of the game is above 140
> - at least one of these:
>   - I have fewer than 60 civilians
>   - I have fewer than 3 of `town-center`, those under construction included
> - the focus player has fewer than 5 soldiers
> - the goal `gl-enemy-wall-count-total` is above 24
> - I have more than 0 of `stable`, those under construction included
>
> then:
>
> - skip the next 2 rules of the file
>
> Already defined in my file: `gl-enemy-wall-count-total`.

**Vitruvius:** ```per
(defrule
	(population-cap > 140)
	(or
		(civilian-population < 60)
		(building-type-count-total town-center < 3)
	)
	(players-military-population focus-player < 5)
	(up-compare-goal gl-enemy-wall-count-total > 24)
	(building-type-count-total stable > 0)
=>
	(up-jump-rule 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 419

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `g-age-status` is `gv-dark-age`
> - I have more than 0 of `mill`, those under construction included
> - I have more than 0 of `lumber-camp`, those under construction included
> - the nearest wood lies less than 6 tiles from a drop site
> - at least one of these:
>   - I have fewer than 15 of `farm`, those under construction included
>   - exactly 0 farms have no farmer
> - `farm` can be built now
>
> then:
>
> - build `farm`
>
> Already defined in my file: `g-age-status`, `gv-dark-age`.

**Vitruvius:** ```per
(defrule
	(goal g-age-status gv-dark-age)
	(building-type-count-total mill > 0)
	(building-type-count-total lumber-camp > 0)
	(dropsite-min-distance wood < 6)
	(or
		(building-type-count-total farm < 15)
		(idle-farm-count == 0)
	)
	(can-build farm)
=>
	(build farm)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 420

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(building-type-count town-center > 0)
> 	(current-age >= castle-age)
> 	(strategic-number sn-town_center-placement != mining-camp)
> 	(or
> 		(and
> 			(building-type-count-total town-center == 1)
> 			(dropsite-min-distance stone > 5)
> 		)
> 		(and
> 			(building-type-count-total castle == 0)
> 			(goal unit-goal my-unique-unit-line)
> 		)
> 	)
> =>
> 	(set-strategic-number sn-town_center-placement mining-camp)
> )
> ```

**Vitruvius:** `sn-town_center-placement` is not a strategic number. It is called `sn-town-center-placement`.

```per
(defrule
	(building-type-count town-center > 0)
	(current-age >= castle-age)
	(strategic-number sn-town-center-placement != mining-camp)
	(or
		(and
			(building-type-count-total town-center == 1)
			(dropsite-min-distance stone > 5)
		)
		(and
			(building-type-count-total castle == 0)
			(goal unit-goal my-unique-unit-line)
		)
	)
=>
	(set-strategic-number sn-town-center-placement mining-camp)
)
```

I have read it, not run it.

---

### 421

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I am in the Feudal Age
> - I have fewer than 1 of `blacksmith`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 40
> - set the strategic number `sn-wood-gatherer-percentage` to 50
> - set the strategic number `sn-gold-gatherer-percentage` to 10
> - set the strategic number `sn-stone-gatherer-percentage` to 0

**Vitruvius:** ```per
(defrule
	(current-age == feudal-age)
	(building-type-count-total blacksmith < 1)
=>
	(set-strategic-number sn-food-gatherer-percentage 40)
	(set-strategic-number sn-wood-gatherer-percentage 50)
	(set-strategic-number sn-gold-gatherer-percentage 10)
	(set-strategic-number sn-stone-gatherer-percentage 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 422

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(strategic-number sn-maximum-town-size == 18)
> 	(not (enemy-buildings-in-town))
> 	(or
> 		(current-age > feudal-age)
> 		(goal g-tsa gv-on)
> 	)
> =>
> 	(set-strategic-number sn-maximum-town-size 20)
> 	(chat-local-to-self "TS 20.")
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-maximum-town-size` is 18
- this is not so:
  - enemy buildings stand in my town
- at least one of these:
  - I am later than the Feudal Age
  - the goal `g-tsa` is `gv-on`

then:

- set the strategic number `sn-maximum-town-size` to 20
- write "TS 20." on my own screen only

`g-tsa`, `gv-on`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

[Next page](rules_v1_07.md)
