# For the next class: real rules of real AIs, to read, write, change and mend, page 11 of 25

### 702

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(goal TC 0)
> 	(or
> 		(unit-type-count-total spearman-line > 3)
> 		(goal gl-enemy-strategy KNIGHT-RUSH)
> 	)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 44)
> 	(set-strategic-number sn-wood-gatherer-percentage 35)
> 	(set-strategic-number sn-gold-gatherer-percentage 21)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is at least `gv-feudal-up`
- the goal `TC` is 0
- at least one of these:
  - I have more than 3 of `spearman-line`, those in training included
  - the goal `gl-enemy-strategy` is `KNIGHT-RUSH`

then:

- set the strategic number `sn-food-gatherer-percentage` to 44
- set the strategic number `sn-wood-gatherer-percentage` to 35
- set the strategic number `sn-gold-gatherer-percentage` to 21

`gl-current-age`, `gv-feudal-up`, `TC`, `gl-enemy-strategy`, `KNIGHT-RUSH`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 703

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-feudal)
> 	(building-type-count town-center > 1)
> 	(strategic-number sn-maximum-town-size < 21)
> =>
> 	(set-strategic-number sn-maximum-town-size 21)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-feudal)
	(building-type-count town-center > 1)
	(strategic-number sn-maximum-town-size < 21)
=>
	(set-strategic-number sn-maximum-town-size 21)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 704

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game has lasted less than 20 seconds
> - at least one of these:
>   - the focus player plays `aztec`
>   - at least one of these:
>     - the focus player plays `mayan`
>     - the focus player plays `incan`
>
> then:
>
> - set the goal `gl-dm-wood-to-sell` to 500
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-dm-wood-to-sell`.

**Vitruvius:** ```per
(defrule
	(game-time < 20)
	(or
		(players-civ focus-player aztec)
		(or
			(players-civ focus-player mayan)
			(players-civ focus-player incan)
		)
	)
=>
	(set-goal gl-dm-wood-to-sell 500)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 705

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(current-age == castle-age)
> 	(building-type-count-total archery-range < 3)
> 	(building-type-count-total castle > 0)
> 	(building-type-count-total town-center >= max-num-of-town-centers-castle-age)
> =>
> 	(build archery-range)
> 	(chat-local-to-self "Building: Archery Range (3x)")
> )
> ```

**Vitruvius:** It gives the order without asking whether it can be obeyed. `(can-build archery-range)` belongs among the conditions: it asks for the price, the age and the building at once.

```per
(defrule
	(current-age == castle-age)
	(building-type-count-total archery-range < 3)
	(building-type-count-total castle > 0)
	(building-type-count-total town-center >= max-num-of-town-centers-castle-age)
	(can-build archery-range)
=>
	(build archery-range)
	(chat-local-to-self "Building: Archery Range (3x)")
)
```

I have read it, not run it.

---

### 706

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `unit-goal` is `knight`
> - the goal `strategy-goal` is `rush`
> - I have more than 0 finished `castle`
> - at least one of these:
>   - at least one of these:
>     - I play `mongol`
>     - I play `chinese`
>   - at least one of these:
>     - I play `briton`
>     - at least one of these:
>       - I play `korean`
>       - I play `italian`
> - the goal `ranged-unit-type-goal` is not `gunpowder-class`
>
> then:
>
> - set the goal `ranged-unit-type-goal` to `uu`
> - set the goal `uu-up-goal` to 1
> - switch this rule off, so that it works only once
>
> Already defined in my file: `unit-goal`, `strategy-goal`, `rush`, `ranged-unit-type-goal`, `gunpowder-class`, `uu`, `uu-up-goal`.

**Vitruvius:** ```per
(defrule
	(goal unit-goal knight)
	(goal strategy-goal rush)
	(building-type-count castle > 0)
	(or
		(or
			(civ-selected mongol)
			(civ-selected chinese)
		)
		(or
			(civ-selected briton)
			(or
				(civ-selected korean)
				(civ-selected italian)
			)
		)
	)
	(up-compare-goal ranged-unit-type-goal != gunpowder-class)
=>
	(set-goal ranged-unit-type-goal uu)
	(set-goal uu-up-goal 1)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 707

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(game-time > 13)
> 	(game-time < 60)
> 	(or
> 		(or
> 			(players-civ any-enemy hun)
> 			(players-civ any-enemy mongol)
> 		)
> 		(or
> 			(or
> 				(players-civ any-enemy persian)
> 				(players-civ any-enemy teutonic)
> 			)
> 			(or
> 				(players-civ any-enemy frankish)
> 				(players-civ any-enemy magyar)
> 			)
> 		)
> 	)
> =>
> 	(set-goal strategy-goal rush)
> 	(set-goal unit-goal knight)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted more than 13 seconds
- the game has lasted less than 60 seconds (1 minute)
- at least one of these:
  - at least one of these:
    - some enemy plays `hun`
    - some enemy plays `mongol`
  - at least one of these:
    - at least one of these:
      - some enemy plays `persian`
      - some enemy plays `teutonic`
    - at least one of these:
      - some enemy plays `frankish`
      - some enemy plays `magyar`

then:

- set the goal `strategy-goal` to `rush`
- set the goal `unit-goal` to `knight`
- switch this rule off, so that it works only once

`strategy-goal`, `rush`, `unit-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 708

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(goal g-age-status gv-feudal-age)
> 	(or
> 		(game-time > 1320)
> 		(and
> 			(players-civ any-enemy teutonic)
> 			(game-time > 1200)
> 		)
> 	)
> 	(players-building-type-count any-enemy castle > 0)
> 	(goal g-want-next-age gv-no)
> =>
> 	(set-goal g-want-next-age gv-yes)
> 	(set-goal g-need-siege gv-yes)
> 	(chat-to-allies "We need the castle age for battering rams.")
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(goal g-age-status gv-feudal-age)
	(or
		(game-time > 1320)
		(and
			(players-civ any-enemy teutonic)
			(game-time > 1200)
		)
	)
	(players-building-type-count any-enemy castle > 0)
	(goal g-want-next-age gv-no)
=>
	(set-goal g-want-next-age gv-yes)
	(set-goal g-need-siege gv-yes)
	(chat-to-allies "We need the castle age for battering rams.")
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 709

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the game has lasted at least `relative-gt-1800` seconds
> - the game has lasted less than `relative-gt-2100` seconds
> - the goal `gl-my-town-size` is at least 23
>
> then:
>
> - set the goal `gl-my-town-size` to 23
>
> Already defined in my file: `relative-gt-1800`, `relative-gt-2100`, `gl-my-town-size`.

**Vitruvius:** ```per
(defrule
	(game-time >= relative-gt-1800)
	(game-time < relative-gt-2100)
	(up-compare-goal gl-my-town-size >= 23)
=>
	(set-goal gl-my-town-size 23)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 710

> **They ask:** Find the mistake in this rule, please. It should ask whether the game has lasted more than 360 seconds (6 minutes).
>
> ```per
> (defrule
> 	(game-time 360)
> 	(strategic-number sn-minimum-water-body-size-for-dock == mixed-map-style)
> 	(warboat-count > relative-10-units)
> =>
> 	(set-strategic-number sn-dock-training-filter 2)
> 	(disable-self)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 360)`.

```per
(defrule
	(game-time > 360)
	(strategic-number sn-minimum-water-body-size-for-dock == mixed-map-style)
	(warboat-count > relative-10-units)
=>
	(set-strategic-number sn-dock-training-filter 2)
	(disable-self)
)
```

I have read it, not run it.

---

### 711

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `POSITION` is `FLANK`
> - the goal `gl-current-age` is at least `gv-feudal-up`
> - the goal `gl-current-age` is at most `gv-castle`
> - I have been in this age for less than 420 seconds (7 minutes)
> - I have more than 2 of `town-center`, those under construction included
> - I have more than 1 of `barracks`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 41
> - set the strategic number `sn-wood-gatherer-percentage` to 42
> - set the strategic number `sn-gold-gatherer-percentage` to 17
>
> Already defined in my file: `POSITION`, `FLANK`, `gl-current-age`, `gv-feudal-up`, `gv-castle`.

**Vitruvius:** ```per
(defrule
	(goal POSITION FLANK)
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(up-compare-goal gl-current-age <= gv-castle)
	(current-age-time < 420)
	(building-type-count-total town-center > 2)
	(building-type-count-total barracks > 1)
=>
	(set-strategic-number sn-food-gatherer-percentage 41)
	(set-strategic-number sn-wood-gatherer-percentage 42)
	(set-strategic-number sn-gold-gatherer-percentage 17)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 712

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(not (goal CASTLE 2))
> =>
> 	(set-goal CASTLE 2)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-unit-selection-block` is not 1
- the goal `gl-strategy` is `default`
- the goal `gl-current-age` is at least `gv-castle`
- the goal `gl-current-age` is at least `gv-castle-up`
- this is not so:
  - the goal `CASTLE` is 2

then:

- set the goal `CASTLE` to 2

`gl-unit-selection-block`, `gl-strategy`, `default`, `gl-current-age`, `gv-castle`, `gv-castle-up` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 713

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(game-time > 480)
> 	(strategic-number sn-maximum-town-size < 30)
> =>
> 	(set-strategic-number sn-maximum-town-size 30)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(game-time > 480)
	(strategic-number sn-maximum-town-size < 30)
=>
	(set-strategic-number sn-maximum-town-size 30)
	(disable-self)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 714

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I have more than 2 finished `castle`
>
> then:
>
> - set the goal `gl-dm-main-unit` to `my-unique-unit`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-dm-main-unit`.

**Vitruvius:** ```per
(defrule
	(building-type-count castle > 2)
=>
	(set-goal gl-dm-main-unit my-unique-unit)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 715

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(strategic-number sn-target_player-number g:== threat-player-goal)
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
> 	(strategic-number sn-maximum-town-size >= 60)
> 	(research-completed ri-heavy-scorpion)
> 	(gold-amount > 500)
> 	(wood-amount > 600)
> 	(building-type-count-total siege-workshop < 5)
> 	(can-build siege-workshop)
> =>
> 	(build-forward siege-workshop)
> )
> ```

**Vitruvius:** `sn-target_player-number` is not a strategic number. It is called `sn-target-player-number`.

```per
(defrule
	(strategic-number sn-target-player-number g:== threat-player-goal)
	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
	(strategic-number sn-maximum-town-size >= 60)
	(research-completed ri-heavy-scorpion)
	(gold-amount > 500)
	(wood-amount > 600)
	(building-type-count-total siege-workshop < 5)
	(can-build siege-workshop)
=>
	(build-forward siege-workshop)
)
```

I have read it, not run it.

---

### 716

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-house-build-priority` is at least 0
> - this is not so:
>   - `house` can be built now if the saved resources count
>
> then:
>
> - set the goal `gl-house-build-priority` to -1
>
> Already defined in my file: `gl-house-build-priority`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-house-build-priority >= 0)
	(not (can-build-with-escrow house))
=>
	(set-goal gl-house-build-priority -1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 717

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(unit-type-count villager == 12)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 65)
> 	(set-strategic-number sn-wood-gatherer-percentage 35)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- I have exactly 12 of `villager` alive

then:

- set the strategic number `sn-food-gatherer-percentage` to 65
- set the strategic number `sn-wood-gatherer-percentage` to 35
- switch this rule off, so that it works only once

---

### 718

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(goal combi 1)
> 	(goal blacksmith-techs 1)
> 	(or
> 		(unit-type-count-total archer-line > 3)
> 		(or
> 			(unit-type-count-total skirmisher-line > 3)
> 			(unit-type-count-total cavalry-archer-line > 3)
> 		)
> 	)
> 	(can-research-with-escrow ri-leather-archer-armor)
> =>
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(release-escrow stone)
> 	(research ri-leather-archer-armor)
> 	(chat-local-to-self "research leather-archer-armor")
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(goal combi 1)
	(goal blacksmith-techs 1)
	(or
		(unit-type-count-total archer-line > 3)
		(or
			(unit-type-count-total skirmisher-line > 3)
			(unit-type-count-total cavalry-archer-line > 3)
		)
	)
	(can-research-with-escrow ri-leather-archer-armor)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-leather-archer-armor)
	(chat-local-to-self "research leather-archer-armor")
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 719

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-trush-notice` is 1
>
> then:
>
> - take 1 from the goal `gl-trush-tower-order`
>
> Already defined in my file: `gl-trush-notice`, `gl-trush-tower-order`.

**Vitruvius:** ```per
(defrule
	(goal gl-trush-notice 1)
=>
	(up-modify-goal gl-trush-tower-order c:- 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 720

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(goal gl-current-age gv-feudal-up)
> 	(goal gl-strategy default)
> 	(or
> 		(goal gl-advanced-infantry heavy-swordsmen)
> 		(goal gl-advanced-archery light-archers)
> 	)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 40)
> 	(set-strategic-number sn-wood-gatherer-percentage 44)
> 	(set-strategic-number sn-gold-gatherer-percentage 16)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal gl-current-age gv-feudal-up)
	(goal gl-strategy default)
	(or
		(goal gl-advanced-infantry heavy-swordsmen)
		(goal gl-advanced-archery light-archers)
	)
=>
	(set-strategic-number sn-food-gatherer-percentage 40)
	(set-strategic-number sn-wood-gatherer-percentage 44)
	(set-strategic-number sn-gold-gatherer-percentage 16)
)
```

I have read it, not run it.

---

### 721

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `unit-goal` is `knight`
> - the nearest stone lies at most 6 tiles from a drop site
> - I have at least `tc-level-three` of `town-center`, those under construction included
> - I have fewer than 100 civilians
> - the goal `control-goal` is not `my-unique-unit-line`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 43
> - set the strategic number `sn-wood-gatherer-percentage` to 33
> - set the strategic number `sn-gold-gatherer-percentage` to 20
> - set the strategic number `sn-stone-gatherer-percentage` to 4
>
> Already defined in my file: `unit-goal`, `tc-level-three`, `control-goal`.

**Vitruvius:** ```per
(defrule
	(goal unit-goal knight)
	(dropsite-min-distance stone <= 6)
	(building-type-count-total town-center >= tc-level-three)
	(civilian-population < 100)
	(up-compare-goal control-goal != my-unique-unit-line)
=>
	(set-strategic-number sn-food-gatherer-percentage 43)
	(set-strategic-number sn-wood-gatherer-percentage 33)
	(set-strategic-number sn-gold-gatherer-percentage 20)
	(set-strategic-number sn-stone-gatherer-percentage 4)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 722

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(map-size tiny)
> 	(not (research-completed ri-onager))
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
- this is not so:
  - `ri-onager` is researched
- at least one of these:
  - the goal `CASTLE` is 4
  - the goal `gl-advanced-infantry` is `heavy-swordsmen`

then:

- skip the next rule of the file

`CASTLE`, `gl-advanced-infantry`, `heavy-swordsmen`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 723

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock == land-map-style)
> 	(game-time > 300)
> 	(building-type-count town-center > 0)
> 	(building-type-count-total dock > 0)
> =>
> 	(set-goal DOCK 1)
> 	(chat-to-player my-player-number "Placing dock was successful after all!")
> 	(set-strategic-number sn-minimum-water-body-size-for-dock mixed-map-style)
> )
> ```

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock == land-map-style)
	(game-time > 300)
	(building-type-count town-center > 0)
	(building-type-count-total dock > 0)
=>
	(set-goal DOCK 1)
	(chat-to-player my-player-number "Placing dock was successful after all!")
	(set-strategic-number sn-minimum-water-body-size-for-dock mixed-map-style)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 724

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - player 1 has sent taunt 59
>
> then:
>
> - mark taunt 58 from player 1 as heard
> - mark taunt 59 from player 1 as heard

**Vitruvius:** ```per
(defrule
	(taunt-detected 1 59)
=>
	(acknowledge-taunt 1 58)
	(acknowledge-taunt 1 59)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 725

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(population > del-civ-pop)
> 	(current-age-time > 300)
> =>
> 	(research my-unique-research)
> 	(set-strategic-number sn-allow-civilian-defense 3)
> )
> ```

**Vitruvius:** It gives the order without asking whether it can be obeyed. `(can-research my-unique-research)` belongs among the conditions: it asks for the price, the age and the building at once.

```per
(defrule
	(population > del-civ-pop)
	(current-age-time > 300)
	(can-research my-unique-research)
=>
	(research my-unique-research)
	(set-strategic-number sn-allow-civilian-defense 3)
)
```

I have read it, not run it.

---

### 726

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the random number is at least 75
> - the game has lasted more than 15 seconds
> - the game has lasted less than 60 seconds (1 minute)
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
>
> then:
>
> - set the goal `strategy-goal` to `rush`
> - set the goal `uu-up-goal` to 1
> - set the goal `unit-goal` to `my-unique-unit-line`
> - set the goal `control-goal` to 0
> - switch this rule off, so that it works only once
>
> Already defined in my file: `water-islands`, `strategy-goal`, `rush`, `uu-up-goal`, `unit-goal`, `control-goal`.

**Vitruvius:** ```per
(defrule
	(random-number >= 75)
	(game-time > 15)
	(game-time < 60)
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
=>
	(set-goal strategy-goal rush)
	(set-goal uu-up-goal 1)
	(set-goal unit-goal my-unique-unit-line)
	(set-goal control-goal 0)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 727

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(building-type-count-total bombard-tower > 7)
> 	(research-available my-unique-research)
> =>
> 	(up-jump-rule 2)
> )
> ```

**Vitruvius:** When all of this is true:

- I have more than 7 of `bombard-tower`, those under construction included
- `my-unique-research` is open to my civilization and its requirements are met

then:

- skip the next 2 rules of the file

---

### 728

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(not (research-available ri-squires))
> 	(can-research ri-tracking)
> 	(goal g-multiple-town-centers gv-done)
> =>
> 	(research ri-tracking)
> )
> ```

**Vitruvius:** ```per
(defrule
	(not (research-available ri-squires))
	(can-research ri-tracking)
	(goal g-multiple-town-centers gv-done)
=>
	(research ri-tracking)
	(chat-local-to-self "researching")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 729

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - some ally has sent taunt 222
>
> then:
>
> - set the goal `patrol-goal` to what stands in the goal `temp-goal`
> - set the strategic number `sn-focus-player-number` to 1
> - set the goal `split-rule-goal` to 15
> - skip the next 20 rules of the file
>
> Already defined in my file: `patrol-goal`, `temp-goal`, `split-rule-goal`.

**Vitruvius:** ```per
(defrule
	(taunt-detected any-ally 222)
=>
	(up-modify-goal patrol-goal g:= temp-goal)
	(set-strategic-number sn-focus-player-number 1)
	(set-goal split-rule-goal 15)
	(up-jump-rule 20)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 730

> **They ask:** My AI script will not load since I added this rule. It should ask whether I have less than 2000 gold.
>
> ```per
> (defrule
> 	(goal gl-fixed-eco-balancing NO)
> 	(or
> 		(gold-amount 2000)
> 		(game-time < 300)
> 	)
> 	(game-time < 600)
> =>
> 	(up-modify-goal gl-gold-gp-points c:+ 30)
> )
> ```

**Vitruvius:** `gold-amount` lacks its comparison. It has to say how it compares: `(gold-amount < 2000)`.

```per
(defrule
	(goal gl-fixed-eco-balancing NO)
	(or
		(gold-amount < 2000)
		(game-time < 300)
	)
	(game-time < 600)
=>
	(up-modify-goal gl-gold-gp-points c:+ 30)
)
```

I have read it, not run it.

---

### 731

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game has lasted less than 90 seconds (1 minute 30)
> - the constant `gv-michi-style` is 1
>
> then:
>
> - skip the next 24 rules of the file
>
> Already defined in my file: `gv-michi-style`.

**Vitruvius:** ```per
(defrule
	(game-time < 90)
	(up-compare-const gv-michi-style == 1)
=>
	(up-jump-rule 24)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 732

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(current-age == dark-age)
> 	(unit-type-count-total villager < max-num-dark-villagers)
> 	(can-train villager)
> =>
> 	(train villager)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Dark Age
- I have fewer than `max-num-dark-villagers` of `villager`, those in training included
- `villager` can be trained now

then:

- train `villager`

`max-num-dark-villagers`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 733

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(building-type-count castle == 0)
> 	(game-time > 1200)
> 	(goal gl-current-age gv-imperial)
> =>
> 	(set-goal gl-advanced-archery heavy-archers)
> 	(set-goal gl-advanced-cavalry LC)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(building-type-count castle == 0)
	(game-time > 1200)
	(goal gl-current-age gv-imperial)
=>
	(set-goal gl-advanced-archery heavy-archers)
	(set-goal gl-advanced-cavalry LC)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 734

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have less than 8000 food
> - at least one of these:
>   - I have fewer than 60 civilians
>   - I have less than 4500 food
> - I have fewer than 80 civilians
>
> then:
>
> - skip the next 4 rules of the file

**Vitruvius:** ```per
(defrule
	(food-amount < 8000)
	(or
		(civilian-population < 60)
		(food-amount < 4500)
	)
	(civilian-population < 80)
=>
	(up-jump-rule 4)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 735

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-feudal)
> 	(difficulty <= hard)
> 	(up-compare-goal gl-strategy-type <= controlled-flush)
> =>
> 	(set-strategic-number sn-enable_training-queue 0)
> )
> ```

**Vitruvius:** `sn-enable_training-queue` is not a strategic number. It is called `sn-enable-training-queue`.

```per
(defrule
	(goal gl-current-age gv-feudal)
	(difficulty <= hard)
	(up-compare-goal gl-strategy-type <= controlled-flush)
=>
	(set-strategic-number sn-enable-training-queue 0)
)
```

I have read it, not run it.

---

### 736

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-strategy` is `default`
> - the goal `gl-current-age` is at least `gv-feudal-up`
>
> then:
>
> - set the goal `gl-advanced-cavalry` to `heavy-knights`
>
> Already defined in my file: `gl-unit-selection-block`, `gl-strategy`, `default`, `gl-current-age`, `gv-feudal-up`, `gl-advanced-cavalry`, `heavy-knights`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(set-goal gl-advanced-cavalry heavy-knights)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 737

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(true)
> =>
> 	(set-goal g-age-status gv-dark-age)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- always

then:

- set the goal `g-age-status` to `gv-dark-age`
- switch this rule off, so that it works only once

`g-age-status`, `gv-dark-age`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 738

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(population < eighty-five-percent-pop)
> 	(strategic-number sn-maximum-town-size > 30)
> 	(strategic-number sn-maximum-town-size < 40)
> 	(timer-triggered one-minute-timer)
> =>
> 	(set-strategic-number sn-maximum-town-size 16)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(population < eighty-five-percent-pop)
	(strategic-number sn-maximum-town-size > 30)
	(strategic-number sn-maximum-town-size < 40)
	(timer-triggered one-minute-timer)
=>
	(set-strategic-number sn-maximum-town-size 16)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 739

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have more than 74 food
> - the goal `gl-current-age` is at least `gv-feudal-up`
> - I have fewer than 9 of `spearman-line`, those in training included
> - the goal `gl-enemy-cataphract-count` is above 2
> - the constant `gv-imperial-pikemen` is 1
> - `spearman-line` can be trained now
>
> then:
>
> - train `spearman-line`
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`, `gl-enemy-cataphract-count`, `gv-imperial-pikemen`.

**Vitruvius:** ```per
(defrule
	(food-amount > 74)
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(unit-type-count-total spearman-line < 9)
	(up-compare-goal gl-enemy-cataphract-count > 2)
	(up-compare-const gv-imperial-pikemen == 1)
	(can-train spearman-line)
=>
	(train spearman-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 740

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal gl-nothing-style-map YES)
> 	(players-building-type-count every-enemy watch-tower == 0)
> 	(players-current-age focus-player <= feudal-age)
> 	(soldier-count < 7)
> =>
> 	(set-strategic-number sn-allow-civilian-defense 3)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal gl-nothing-style-map YES)
	(players-building-type-count every-enemy watch-tower == 0)
	(players-current-age focus-player <= feudal-age)
	(soldier-count < 7)
=>
	(set-strategic-number sn-allow-civilian-defense 3)
)
```

I have read it, not run it.

---

### 741

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - at least one of these:
>   - the game has lasted less than 1800 seconds (30 minutes)
>   - the goal `gl-current-age` is below `gv-feudal`
> - the nearest live-boar lies at most 33 tiles from a drop site
> - at least one of these:
>   - the goal `gl-boar-hunting-stage` is 4
>   - the goal `gl-boar-hunting-stage` is 5
>
> then:
>
> - skip the next 4 rules of the file
>
> Already defined in my file: `gl-current-age`, `gv-feudal`, `gl-boar-hunting-stage`.

**Vitruvius:** ```per
(defrule
	(or
		(game-time < 1800)
		(up-compare-goal gl-current-age < gv-feudal)
	)
	(dropsite-min-distance live-boar <= 33)
	(or
		(goal gl-boar-hunting-stage 4)
		(goal gl-boar-hunting-stage 5)
	)
=>
	(up-jump-rule 4)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 742

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(current-age == castle-age)
> 	(current-age-time >= 240)
> 	(current-age-time < 600)
> 	(building-type-count-total town-center > 2)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 40)
> 	(set-strategic-number sn-wood-gatherer-percentage 39)
> 	(set-strategic-number sn-gold-gatherer-percentage 21)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Castle Age
- I have been in this age for at least 240 seconds (4 minutes)
- I have been in this age for less than 600 seconds (10 minutes)
- I have more than 2 of `town-center`, those under construction included

then:

- set the strategic number `sn-food-gatherer-percentage` to 40
- set the strategic number `sn-wood-gatherer-percentage` to 39
- set the strategic number `sn-gold-gatherer-percentage` to 21

---

### 743

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(true)
> =>
> 	(set-goal g-unique-unit-type gv-cavalry)
> 	(set-goal g-train-unique gv-no)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(true)
=>
	(set-goal g-unique-unit-type gv-cavalry)
	(set-goal g-train-unique gv-no)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 744

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-strategy-class` is `basic-class`
> - the goal `gl-current-age` is `gv-castle`
> - the strategic number `sn-minimum-water-body-size-for-dock` is not `islands-map-water-style`
> - I have been in this age for less than 200 seconds (3 minutes 20)
> - my town is under attack
> - the goal `gl-strategy` is `castle-drop`
> - `my-unique-unit-line` can be trained now
>
> then:
>
> - train `my-unique-unit-line`
>
> Already defined in my file: `gl-strategy-class`, `basic-class`, `gl-current-age`, `gv-castle`, `islands-map-water-style`, `gl-strategy`, `castle-drop`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy-class basic-class)
	(goal gl-current-age gv-castle)
	(strategic-number sn-minimum-water-body-size-for-dock != islands-map-water-style)
	(current-age-time < 200)
	(town-under-attack)
	(goal gl-strategy castle-drop)
	(can-train my-unique-unit-line)
=>
	(train my-unique-unit-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 745

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(research-completed ri-loom)
> 	(players-current-age focus-player == dark-age)
> 	(players-military-population focus-player > 1)
> 	(nand
> 		(strategic-number sn-allow_civilian-defense == 3)
> 		(strategic-number sn-allow-civilian-offense == 0)
> 	)
> 	(game-time < 900)
> =>
> 	(set-strategic-number sn-allow-civilian-offense 2)
> 	(set-strategic-number sn-allow_civilian-defense 3)
> )
> ```

**Vitruvius:** `sn-allow_civilian-defense` is not a strategic number. It is called `sn-allow-civilian-defense`.

```per
(defrule
	(research-completed ri-loom)
	(players-current-age focus-player == dark-age)
	(players-military-population focus-player > 1)
	(nand
		(strategic-number sn-allow-civilian-defense == 3)
		(strategic-number sn-allow-civilian-offense == 0)
	)
	(game-time < 900)
=>
	(set-strategic-number sn-allow-civilian-offense 2)
	(set-strategic-number sn-allow-civilian-defense 3)
)
```

I have read it, not run it.

---

### 746

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have been in this age for more than 300 seconds (5 minutes)
> - at least one of these:
>   - `ri-conscription` can be researched now
>   - `ri-perfusion` can be researched now
>
> then:
>
> - research `ri-conscription`
> - research `ri-perfusion`
>
> Already defined in my file: `ri-perfusion`.

**Vitruvius:** ```per
(defrule
	(current-age-time > 300)
	(or
		(can-research ri-conscription)
		(can-research ri-perfusion)
	)
=>
	(research ri-conscription)
	(research ri-perfusion)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 747

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(food-amount > 1000)
> 	(or
> 		(research-completed ri-paladin)
> 		(and
> 			(goal gl-advanced-cavalry 0)
> 			(unit-type-count-total knight-line < 5)
> 		)
> 	)
> 	(building-type-count-total castle > 3)
> 	(can-research my-unique-research)
> =>
> 	(research my-unique-research)
> )
> ```

**Vitruvius:** When all of this is true:

- I have more than 1000 food
- at least one of these:
  - `ri-paladin` is researched
  - all of these:
    - the goal `gl-advanced-cavalry` is 0
    - I have fewer than 5 of `knight-line`, those in training included
- I have more than 3 of `castle`, those under construction included
- `my-unique-research` can be researched now

then:

- research `my-unique-research`

`gl-advanced-cavalry`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 748

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - this is not so:
>   - some ally has sent taunt 42
>
> then:
>
> - skip the next 7 rules of the file

**Vitruvius:** ```per
(defrule
	(not (taunt-detected any-ally 42))
=>
	(up-jump-rule 7)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 749

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-enemy-strategy` is not `MONK-RUSH`
> - the goal `gl-strategy-control` is `gv-2-TC-knights`
>
> then:
>
> - skip the next 7 rules of the file
>
> Already defined in my file: `gl-enemy-strategy`, `MONK-RUSH`, `gl-strategy-control`, `gv-2-TC-knights`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-enemy-strategy != MONK-RUSH)
	(goal gl-strategy-control gv-2-TC-knights)
=>
	(up-jump-rule 7)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 750

> **They ask:** Find the mistake in this rule, please. It should ask whether I have more than 2 of `town-center`, those under construction included.
>
> ```per
> (defrule
> 	(or
> 		(goal gl-strategy war-galley-rush)
> 		(goal gl-strategy fire-ship-rush)
> 	)
> 	(or
> 		(building-type-count-total town-center 2)
> 		(building-type-count-total town-center >= preferred-TC-number)
> 	)
> =>
> 	(set-goal TC -1)
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total town-center > 2)`.

```per
(defrule
	(or
		(goal gl-strategy war-galley-rush)
		(goal gl-strategy fire-ship-rush)
	)
	(or
		(building-type-count-total town-center > 2)
		(building-type-count-total town-center >= preferred-TC-number)
	)
=>
	(set-goal TC -1)
	(up-jump-rule 1)
)
```

I have read it, not run it.

---

### 751

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - my population is at least `max-pop`
> - the population limit of the game is at most 250
> - I have more than 0 finished `siege-workshop`
> - I have fewer than 8 of `battering-ram-line`, those in training included
> - at least one of these:
>   - I have fewer than 1 of `trebuchet-set` alive
>   - I have fewer than 4 of `battering-ram-line`, those in training included
> - I am in the Imperial Age
> - I have been in this age for more than 180 seconds (3 minutes)
> - I have more than 175 wood
> - I have more than 75 gold
> - I have more than 6 of `villager` alive
>
> then:
>
> - delete one `villager`
> - write "delete villager to make room for rams" on my own screen only
>
> Already defined in my file: `max-pop`.

**Vitruvius:** ```per
(defrule
	(population >= max-pop)
	(population-cap <= 250)
	(building-type-count siege-workshop > 0)
	(unit-type-count-total battering-ram-line < 8)
	(or
		(unit-type-count trebuchet-set < 1)
		(unit-type-count-total battering-ram-line < 4)
	)
	(current-age == imperial-age)
	(current-age-time > 180)
	(wood-amount > 175)
	(gold-amount > 75)
	(unit-type-count villager > 6)
=>
	(delete-unit villager)
	(chat-local-to-self "delete villager to make room for rams")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 752

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal TC 1)
> 	(game-time > 2100)
> 	(food-amount > 600)
> 	(wood-amount < 200)
> 	(strategic-number sn-wood-gatherer-percentage < 32)
> =>
> 	(set-strategic-number sn-wood-gatherer-percentage 32)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `TC` is 1
- the game has lasted more than 2100 seconds (35 minutes)
- I have more than 600 food
- I have less than 200 wood
- the strategic number `sn-wood-gatherer-percentage` is below 32

then:

- set the strategic number `sn-wood-gatherer-percentage` to 32

`TC`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 753

> **They ask:** Change one thing: it should ask whether the game has lasted more than 30 seconds.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
> 	(game-time > 15)
> 	(game-time < 60)
> 	(goal nr-map-goal -1)
> =>
> 	(set-goal strategy-goal flush)
> 	(set-goal unit-goal skirmisher)
> 	(set-goal ranged-unit-type-goal archer)
> 	(set-goal control-goal 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
	(game-time > 30)
	(game-time < 60)
	(goal nr-map-goal -1)
=>
	(set-goal strategy-goal flush)
	(set-goal unit-goal skirmisher)
	(set-goal ranged-unit-type-goal archer)
	(set-goal control-goal 0)
	(disable-self)
)
```

The condition was "the game has lasted more than 15 seconds". Only its number has changed, from 15 to 30.

---

### 754

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `g-train-skirm` is `gv-no`
> - at least one of these:
>   - some enemy has more than 5 of `missionary`, as far as I have seen
>   - some enemy has more than 5 of `monk`, as far as I have seen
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
		(players-unit-type-count any-enemy missionary > 5)
		(players-unit-type-count any-enemy monk > 5)
	)
=>
	(set-goal g-train-skirm gv-yes)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 755

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(unit-type-count-total bombard-cannon < 3)
> 	(can-train bombard-cannon)
> 	(train bombard-cannon)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(unit-type-count-total bombard-cannon < 3)
	(can-train bombard-cannon)
=>
	(train bombard-cannon)
)
```

I have read it, not run it.

---

### 756

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - `ri-plate-barding` can be researched now
> - the goal `g-multiple-town-centers` is `gv-done`
>
> then:
>
> - research `ri-plate-barding`
>
> Already defined in my file: `g-multiple-town-centers`, `gv-done`.

**Vitruvius:** ```per
(defrule
	(can-research ri-plate-barding)
	(goal g-multiple-town-centers gv-done)
=>
	(research ri-plate-barding)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 757

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(goal gl-strategy fi-monk-rush)
> 	(player-valid 5)
> 	(population-cap >= 65)
> 	(current-age >= castle-age)
> 	(game-time > 2700)
> =>
> 	(set-goal gl-strategy default)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-strategy` is `fi-monk-rush`
- player 5 is a valid player
- the population limit of the game is at least 65
- I am in the Castle Age or later
- the game has lasted more than 2700 seconds (45 minutes)

then:

- set the goal `gl-strategy` to `default`

`gl-strategy`, `fi-monk-rush`, `default`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 758

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> =>
> 	(set-goal gl-advanced-cavalry heavy-knights)
> 	(set-goal gl-advanced-archery CAs)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(up-compare-goal gl-current-age >= gv-castle-up)
=>
	(set-goal gl-advanced-cavalry heavy-knights)
	(set-goal gl-advanced-archery CAs)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 759

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the strategic number `215` is below 1
> - the goal `g-tsa` is `gv-on`
>
> then:
>
> - set the goal `g-tsa` to `gv-off`
> - say "We lost military superiority.  Stopping TSA." to the allies
> - set the strategic number `sn-maximum-town-size` to 16
> - set the strategic number `sn-gather-idle-soldiers-at-center` to 1
> - stop the timer `t-gather-idle-soldiers`
> - start the timer `t-gather-idle-soldiers` with `tv-gather-idle-soldiers` seconds
>
> Already defined in my file: `g-tsa`, `gv-on`, `gv-off`, `t-gather-idle-soldiers`, `tv-gather-idle-soldiers`.

**Vitruvius:** ```per
(defrule
	(strategic-number 215 < 1)
	(goal g-tsa gv-on)
=>
	(set-goal g-tsa gv-off)
	(chat-to-allies "We lost military superiority.  Stopping TSA.")
	(set-strategic-number sn-maximum-town-size 16)
	(set-strategic-number sn-gather-idle-soldiers-at-center 1)
	(disable-timer t-gather-idle-soldiers)
	(enable-timer t-gather-idle-soldiers tv-gather-idle-soldiers)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 760

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(or
> 		(goal gl-feudal-archery skirmishers)
> 		(goal gl-strategy sling)
> 	)
> 	(up-compare-goal gl-food-villagers < 13)
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(or
		(goal gl-feudal-archery skirmishers)
		(goal gl-strategy sling)
	)
	(up-compare-goal gl-food-villagers < 13)
=>
	(up-jump-rule 1)
)
```

I have read it, not run it.

---

### 761

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I have fewer than 4 of `town-center`, those under construction included
> - I have more than 0 of `castle`, those under construction included
> - the game has lasted more than `relative-gt-2100` seconds
> - the goal `TC` is not 1
>
> then:
>
> - set the goal `TC` to 1
>
> Already defined in my file: `relative-gt-2100`, `TC`.

**Vitruvius:** ```per
(defrule
	(building-type-count-total town-center < 4)
	(building-type-count-total castle > 0)
	(game-time > relative-gt-2100)
	(up-compare-goal TC != 1)
=>
	(set-goal TC 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 762

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(up-compare-const scout-unit != scout-cavalry-line)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> =>
> 	(set-goal gl-strategy eagle-rush)
> )
> ```

**Vitruvius:** When all of this is true:

- the constant `scout-unit` is not `scout-cavalry-line`
- the goal `gl-current-age` is at least `gv-feudal-up`

then:

- set the goal `gl-strategy` to `eagle-rush`

`scout-unit`, `gl-current-age`, `gv-feudal-up`, `gl-strategy`, `eagle-rush`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 763

> **They ask:** Change one thing: it should ask whether I have fewer than 7 of `dock`, those under construction included.
>
> ```per
> (defrule
> 	(goal save-wood-goal 0)
> 	(goal strategy-goal flush)
> 	(strategic-number sn-minimum-water-body-size-for-dock >= water-mixed)
> 	(building-type-count-total lumber-camp > 0)
> 	(or
> 		(building-type-count-total mill > 0)
> 		(goal dark-build-order-goal 1)
> 	)
> 	(building-type-count-total dock < 2)
> 	(or
> 		(building-type-count-total dock < 1)
> 		(goal enemy-boats-goal 1)
> 	)
> 	(can-build dock)
> =>
> 	(build dock)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal save-wood-goal 0)
	(goal strategy-goal flush)
	(strategic-number sn-minimum-water-body-size-for-dock >= water-mixed)
	(building-type-count-total lumber-camp > 0)
	(or
		(building-type-count-total mill > 0)
		(goal dark-build-order-goal 1)
	)
	(building-type-count-total dock < 7)
	(or
		(building-type-count-total dock < 1)
		(goal enemy-boats-goal 1)
	)
	(can-build dock)
=>
	(build dock)
)
```

The condition was "I have fewer than 2 of `dock`, those under construction included". Only its number has changed, from 2 to 7.

---

### 764

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the timer `attack-timer` has run out
> - the game has lasted less than 1800 seconds (30 minutes)
> - I have more than 7 of `conquistador-line` alive
> - the focus player is in the Feudal Age
>
> then:
>
> - set the goal `attack-goal` to 1
> - set the strategic number `sn-target-player-number` to what stands in the goal `closest-enemy-goal`
> - set the goal `raid-goal` to 1
> - set the goal `split-rule-goal` to 29
>
> Already defined in my file: `attack-timer`, `attack-goal`, `closest-enemy-goal`, `raid-goal`, `split-rule-goal`.

**Vitruvius:** ```per
(defrule
	(timer-triggered attack-timer)
	(game-time < 1800)
	(unit-type-count conquistador-line > 7)
	(players-current-age focus-player == feudal-age)
=>
	(set-goal attack-goal 1)
	(up-modify-sn sn-target-player-number g:= closest-enemy-goal)
	(set-goal raid-goal 1)
	(set-goal split-rule-goal 29)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 765

> **They ask:** Find the mistake in this rule, please. It should ask whether I have more than 1 of `stable`, those under construction included.
>
> ```per
> (defrule
> 	(goal gl-strategy heavy-krush)
> 	(building-type-count-total stable 1)
> 	(nand
> 		(goal RAM 1)
> 		(wood-amount < 260)
> 	)
> 	(building-type-count-total farm g:< gl-max-farm-count)
> 	(building-type-count-total blacksmith > 0)
> =>
> 	(set-goal gl-farming 1)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total stable > 1)`.

```per
(defrule
	(goal gl-strategy heavy-krush)
	(building-type-count-total stable > 1)
	(nand
		(goal RAM 1)
		(wood-amount < 260)
	)
	(building-type-count-total farm g:< gl-max-farm-count)
	(building-type-count-total blacksmith > 0)
=>
	(set-goal gl-farming 1)
)
```

I have read it, not run it.

---

### 766

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - `ri-chain-mail` is researched
> - `ri-iron-casting` can be researched now
>
> then:
>
> - research `ri-iron-casting`

**Vitruvius:** ```per
(defrule
	(research-completed ri-chain-mail)
	(can-research ri-iron-casting)
=>
	(research ri-iron-casting)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 767

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(building-type-count-total town-center < 1)
> 	(wood-amount < town-center-wood)
> 	(can-buy-commodity wood)
> =>
> 	(buy-commodity wood)
> )
> ```

**Vitruvius:** When all of this is true:

- I have fewer than 1 of `town-center`, those under construction included
- I have less than `town-center-wood` wood
- the market will sell me a lot of wood

then:

- buy a lot of wood

`town-center-wood`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 768

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(goal gl-tower-defence -1)
> 	(up-compare-const gv-maximum-age != feudal-age)
> 	(or
> 		(goal gl-current-age gv-feudal)
> 		(and
> 			(stone-amount >= 200)
> 			(goal CASTLE 0)
> 		)
> 	)
> =>
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(goal gl-tower-defence -1)
	(up-compare-const gv-maximum-age != feudal-age)
	(or
		(goal gl-current-age gv-feudal)
		(and
			(stone-amount >= 200)
			(goal CASTLE 0)
		)
	)
=>
	(set-strategic-number sn-stone-gatherer-percentage 0)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 769

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - at least one of these:
>   - the game has lasted less than 3000 seconds (50 minutes)
>   - I have more than 15 of `trade-cart`, those in training included
> - I have more than 800 gold
> - I have fewer than 7 of `trebuchet-set`, those in training included
> - `trebuchet` can be trained now
>
> then:
>
> - train `trebuchet`

**Vitruvius:** ```per
(defrule
	(or
		(game-time < 3000)
		(unit-type-count-total trade-cart > 15)
	)
	(gold-amount > 800)
	(unit-type-count-total trebuchet-set < 7)
	(can-train trebuchet)
=>
	(train trebuchet)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 770

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum_water-body-size-for-dock < water-mixed)
> 	(current-age == dark-age)
> 	(goal unit-goal eagle-warrior)
> 	(or
> 		(players-civ every-enemy gothic)
> 		(players-civ every-enemy japanese)
> 	)
> 	(up-compare-goal control-goal != shot)
> 	(up-compare-goal position-goal != pocket)
> 	(goal nr-map-goal -1)
> =>
> 	(set-goal strategy-goal flush)
> 	(set-goal unit-goal default-flush-unit)
> 	(disable-self)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
	(current-age == dark-age)
	(goal unit-goal eagle-warrior)
	(or
		(players-civ every-enemy gothic)
		(players-civ every-enemy japanese)
	)
	(up-compare-goal control-goal != shot)
	(up-compare-goal position-goal != pocket)
	(goal nr-map-goal -1)
=>
	(set-goal strategy-goal flush)
	(set-goal unit-goal default-flush-unit)
	(disable-self)
)
```

I have read it, not run it.

---

### 771

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `SLING` is 0
> - the goal `POSITION` is `FLANK`
> - the goal `gl-current-age` is at least `gv-dark-up`
> - the goal `gl-strategy-control` is `SCRUSH`
> - the target player has exactly 0 of `stable`, as far as I have seen
> - the goal `gl-enemy-cavalry-count` is below 2
> - I have fewer than 2 of `archer-line`, those in training included
>
> then:
>
> - set the goal `gl-strategy-control` to `SCRUSH-SKIRM`
> - say "Go scout+skirm" to my own player
>
> Already defined in my file: `SLING`, `POSITION`, `FLANK`, `gl-current-age`, `gv-dark-up`, `gl-strategy-control`, `SCRUSH`, `gl-enemy-cavalry-count`, `SCRUSH-SKIRM`.

**Vitruvius:** ```per
(defrule
	(goal SLING 0)
	(goal POSITION FLANK)
	(up-compare-goal gl-current-age >= gv-dark-up)
	(goal gl-strategy-control SCRUSH)
	(players-building-type-count target-player stable == 0)
	(up-compare-goal gl-enemy-cavalry-count < 2)
	(unit-type-count-total archer-line < 2)
=>
	(set-goal gl-strategy-control SCRUSH-SKIRM)
	(chat-to-player my-player-number "Go scout+skirm")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 772

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal gl-strategy grush)
> 	(unit-type-count-total fishing-ship >= 6)
> 	(goal gl-strategy-control GET-AGE-UP)
> 	(goal gl-current-age gv-feudal)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 25)
> 	(set-strategic-number sn-wood-gatherer-percentage 58)
> 	(set-strategic-number sn-gold-gatherer-percentage 17)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-strategy` is `grush`
- I have at least 6 of `fishing-ship`, those in training included
- the goal `gl-strategy-control` is `GET-AGE-UP`
- the goal `gl-current-age` is `gv-feudal`

then:

- set the strategic number `sn-food-gatherer-percentage` to 25
- set the strategic number `sn-wood-gatherer-percentage` to 58
- set the strategic number `sn-gold-gatherer-percentage` to 17

`gl-strategy`, `grush`, `gl-strategy-control`, `GET-AGE-UP`, `gl-current-age`, `gv-feudal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 773

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal combi yes)
> 	(goal allow-advancing yes)
> 	(goal end-age imperial-age)
> 	(can-research-with-escrow imperial-age)
> =>
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(research imperial-age)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal combi yes)
	(goal allow-advancing yes)
	(goal end-age imperial-age)
	(can-research-with-escrow imperial-age)
=>
	(release-escrow food)
	(release-escrow gold)
	(research imperial-age)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 774

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-strategy` is `flush`
> - the goal `gl-current-age` is `gv-dark-up`
> - the goal `gl-feudal-infantry` is 0
> - the goal `gl-my-villager-count` is below 25
> - I play `mongol`
>
> then:
>
> - take 4 from the strategic number `sn-food-gatherer-percentage`
> - add 4 to the strategic number `sn-wood-gatherer-percentage`
>
> Already defined in my file: `gl-strategy`, `flush`, `gl-current-age`, `gv-dark-up`, `gl-feudal-infantry`, `gl-my-villager-count`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy flush)
	(goal gl-current-age gv-dark-up)
	(goal gl-feudal-infantry 0)
	(up-compare-goal gl-my-villager-count < 25)
	(civ-selected mongol)
=>
	(up-modify-sn sn-food-gatherer-percentage c:- 4)
	(up-modify-sn sn-wood-gatherer-percentage c:+ 4)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 775

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(or
> 		(goal SLING 0)
> 		(strategic-number sn-minimum_water-body-size-for-dock == mixed-map-style)
> 	)
> 	(goal gl-current-age gv-feudal-up)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 43)
> 	(set-strategic-number sn-wood-gatherer-percentage 47)
> 	(set-strategic-number sn-gold-gatherer-percentage 10)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(or
		(goal SLING 0)
		(strategic-number sn-minimum-water-body-size-for-dock == mixed-map-style)
	)
	(goal gl-current-age gv-feudal-up)
=>
	(set-strategic-number sn-food-gatherer-percentage 43)
	(set-strategic-number sn-wood-gatherer-percentage 47)
	(set-strategic-number sn-gold-gatherer-percentage 10)
)
```

I have read it, not run it.

---

[Next page](rules_v1_12.md)
