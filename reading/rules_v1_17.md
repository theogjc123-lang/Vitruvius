# For the next class: real rules of real AIs, to read, write, change and mend, page 17 of 25

### 1125

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> 	(goal unit-goal monk)
> 	(goal strategy-goal fast-imp)
> 	(current-age == castle-age)
> 	(commodity-selling-price stone < 105)
> 	(unit-type-count villager > 20)
> 	(set-strategic-number sn-food-gatherer-percentage 32)
> 	(set-strategic-number sn-wood-gatherer-percentage 24)
> 	(set-strategic-number sn-gold-gatherer-percentage 44)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(goal unit-goal monk)
	(goal strategy-goal fast-imp)
	(current-age == castle-age)
	(commodity-selling-price stone < 105)
	(unit-type-count villager > 20)
=>
	(set-strategic-number sn-food-gatherer-percentage 32)
	(set-strategic-number sn-wood-gatherer-percentage 24)
	(set-strategic-number sn-gold-gatherer-percentage 44)
	(set-strategic-number sn-stone-gatherer-percentage 0)
)
```

I have read it, not run it.

---

### 1126

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the strategic number `sn-focus-player-number` is what stands in the goal `second-enemy-goal`
> - at least one of these:
>   - the focus player plays `aztec`
>   - at least one of these:
>     - the focus player plays `mayan`
>     - the focus player plays `incan`
>
> then:
>
> - set the goal `meso-enemy-goal` to 1
> - switch this rule off, so that it works only once
>
> Already defined in my file: `second-enemy-goal`, `meso-enemy-goal`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-focus-player-number g:== second-enemy-goal)
	(or
		(players-civ focus-player aztec)
		(or
			(players-civ focus-player mayan)
			(players-civ focus-player incan)
		)
	)
=>
	(set-goal meso-enemy-goal 1)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1127

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(up-compare-goal gl-my-villager-count-total >= imperial-villager-cap)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-my-villager-count-total` is at least `imperial-villager-cap`

then:

- skip the next rule of the file

`gl-my-villager-count-total`, `imperial-villager-cap`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1128

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal CASTLE 0)
> 	(goal gl-current-age gv-imperial)
> 	(or
> 		(research-completed my-unique-unit-upgrade)
> 		(strategic-number sn-minimum-water-body-size-for-dock == islands-map-landing-style)
> 	)
> =>
> 	(set-goal CASTLE 2)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(up-compare-goal gl-unit-selection-block != 1)
	(goal CASTLE 0)
	(goal gl-current-age gv-imperial)
	(or
		(research-completed my-unique-unit-upgrade)
		(strategic-number sn-minimum-water-body-size-for-dock == islands-map-landing-style)
	)
=>
	(set-goal CASTLE 2)
	(disable-self)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1129

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the constant `gv-aofe-game` is 0
> - I have fewer than 1 of `castle`, those under construction included
> - the goal `gl-current-age` is `gv-dark-up`
>
> then:
>
> - set the strategic number `sn-stone-gatherer-percentage` to 7
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gv-aofe-game`, `gl-current-age`, `gv-dark-up`.

**Vitruvius:** ```per
(defrule
	(up-compare-const gv-aofe-game == 0)
	(building-type-count-total castle < 1)
	(goal gl-current-age gv-dark-up)
=>
	(set-strategic-number sn-stone-gatherer-percentage 7)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1130

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-dark-up)
> 	(up-compare-goal gl-current-age <= gv-feudal)
> 	(dropsite-min-distance stone > 3)
> 	(building-type-count-total mining-camp < 2)
> 	(resource-found stone)
> =>
> 	(set-strategic-number sn-allow-adjacent-dropsites 0)
> 	(build mining-camp)
> )
> ```

**Vitruvius:** It gives the order without asking whether it can be obeyed. `(can-build mining-camp)` belongs among the conditions: it asks for the price, the age and the building at once.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-dark-up)
	(up-compare-goal gl-current-age <= gv-feudal)
	(dropsite-min-distance stone > 3)
	(building-type-count-total mining-camp < 2)
	(resource-found stone)
	(can-build mining-camp)
=>
	(set-strategic-number sn-allow-adjacent-dropsites 0)
	(build mining-camp)
)
```

I have read it, not run it.

---

### 1131

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the random number is above 50
> - the goal `nr-map-goal` is -1
> - the game has lasted more than 15 seconds
> - the game has lasted less than 60 seconds (1 minute)
>
> then:
>
> - set the goal `unit-goal` to `knight`
> - set the goal `strategy-goal` to `rush`
> - set the goal `control-goal` to 0
> - set the goal `ranged-unit-type-goal` to 0
> - switch this rule off, so that it works only once
>
> Already defined in my file: `nr-map-goal`, `unit-goal`, `strategy-goal`, `rush`, `control-goal`, `ranged-unit-type-goal`.

**Vitruvius:** ```per
(defrule
	(random-number > 50)
	(goal nr-map-goal -1)
	(game-time > 15)
	(game-time < 60)
=>
	(set-goal unit-goal knight)
	(set-goal strategy-goal rush)
	(set-goal control-goal 0)
	(set-goal ranged-unit-type-goal 0)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1132

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(or
> 		(players-unit-type-count any-enemy monk > 4)
> 		(players-unit-type-count any-enemy missionary > 4)
> 	)
> 	(or
> 		(can-research ri-heresy)
> 		(can-research ri-faith)
> 	)
> =>
> 	(research ri-heresy)
> 	(research ri-faith)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - some enemy has more than 4 of `monk`, as far as I have seen
  - some enemy has more than 4 of `missionary`, as far as I have seen
- at least one of these:
  - `ri-heresy` can be researched now
  - `ri-faith` can be researched now

then:

- research `ri-heresy`
- research `ri-faith`

---

### 1133

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I play `mayan`
> - the goal `SLING` is 3
> - I have more than 1 of `town-center`, those under construction included
> - at least one of these:
>   - I have more than 2 of `town-center`, those under construction included
>   - all of these:
>     - the goal `gl-current-age` is `gv-castle`
>     - the goal `gl-strategy` is `castle-drop`
>
> then:
>
> - skip the next 6 rules of the file
>
> Already defined in my file: `SLING`, `gl-current-age`, `gv-castle`, `gl-strategy`, `castle-drop`.

**Vitruvius:** ```per
(defrule
	(civ-selected mayan)
	(goal SLING 3)
	(building-type-count-total town-center > 1)
	(or
		(building-type-count-total town-center > 2)
		(and
			(goal gl-current-age gv-castle)
			(goal gl-strategy castle-drop)
		)
	)
=>
	(up-jump-rule 6)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1134

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - at least one of these:
>   - the target player has exactly 0 of `castle`, as far as I have seen
>   - I have more than 3 of `battering-ram-line`, those in training included
> - I have fewer than 8 of `mangonel-line`, those in training included
> - `mangonel-line` can be trained now
>
> then:
>
> - train `mangonel-line`

**Vitruvius:** ```per
(defrule
	(or
		(players-building-type-count target-player castle == 0)
		(unit-type-count-total battering-ram-line > 3)
	)
	(unit-type-count-total mangonel-line < 8)
	(can-train mangonel-line)
=>
	(train mangonel-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1135

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(or
> 		(current-age-time > 500)
> 		(up-compare-goal gl-current-age >= gv-castle-up)
> 	)
> 	(up-compare-goal gl-enemy-infantry-count > 4)
> 	(set-goal CASTLE 2)
> 	(disable-self)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(up-compare-goal gl-current-age >= gv-castle)
	(or
		(current-age-time > 500)
		(up-compare-goal gl-current-age >= gv-castle-up)
	)
	(up-compare-goal gl-enemy-infantry-count > 4)
=>
	(set-goal CASTLE 2)
	(disable-self)
)
```

I have read it, not run it.

---

### 1136

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-TC-build-priority` is at least 0
> - this is not so:
>   - `town-center` can be built now
>
> then:
>
> - set the goal `gl-TC-build-priority` to -1
> - skip the next rule of the file
>
> Already defined in my file: `gl-TC-build-priority`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-TC-build-priority >= 0)
	(not (can-build town-center))
=>
	(set-goal gl-TC-build-priority -1)
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1137

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(up-compare-goal gl-advanced-cavalry != heavy-knights)
> =>
> 	(set-goal gl-advanced-cavalry heavy-knights)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-unit-selection-block` is not 1
- the goal `gl-strategy` is `default`
- the goal `gl-current-age` is at least `gv-feudal-up`
- the goal `gl-advanced-cavalry` is not `heavy-knights`

then:

- set the goal `gl-advanced-cavalry` to `heavy-knights`

`gl-unit-selection-block`, `gl-strategy`, `default`, `gl-current-age`, `gv-feudal-up`, `gl-advanced-cavalry` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1138

> **They ask:** Change one thing: it should ask whether the game has lasted more than 9 seconds.
>
> ```per
> (defrule
> 	(game-time < 120)
> 	(game-time > 10)
> 	(soldier-count > 1)
> 	(players-building-count every-enemy == 0)
> =>
> 	(set-strategic-number sn-number-explore-groups 6)
> 	(set-strategic-number sn-total-number-explorers 6)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time < 120)
	(game-time > 9)
	(soldier-count > 1)
	(players-building-count every-enemy == 0)
=>
	(set-strategic-number sn-number-explore-groups 6)
	(set-strategic-number sn-total-number-explorers 6)
	(disable-self)
)
```

The condition was "the game has lasted more than 10 seconds". Only its number has changed, from 10 to 9.

---

### 1139

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the strategic number `sn-maximum-town-size` is below 24
> - at least one of these:
>   - my population is more than `fifty-percent-pop`
>   - at least one of these:
>     - at least one of these:
>       - I have more than 0 of `castle-arrow` alive
>       - I have more than 0 of `castle-arrow-chemistry` alive
>     - at least one of these:
>       - I have more than 0 of `tc-arrow` alive
>       - I have more than 0 of `tc-arrow-chemistry` alive
>
> then:
>
> - set the strategic number `sn-maximum-town-size` to 24
> - set the strategic number `sn-enemy-sighted-response-distance` to 30
>
> Already defined in my file: `fifty-percent-pop`, `castle-arrow`, `castle-arrow-chemistry`, `tc-arrow`, `tc-arrow-chemistry`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-maximum-town-size < 24)
	(or
		(population > fifty-percent-pop)
		(or
			(or
				(unit-type-count castle-arrow > 0)
				(unit-type-count castle-arrow-chemistry > 0)
			)
			(or
				(unit-type-count tc-arrow > 0)
				(unit-type-count tc-arrow-chemistry > 0)
			)
		)
	)
=>
	(set-strategic-number sn-maximum-town-size 24)
	(set-strategic-number sn-enemy-sighted-response-distance 30)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1140

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(unit-type-count villager >= 13)
> 	(building-type-count-total town-center < 6)
> =>
> 	(build town-center)
> )
> ```

**Vitruvius:** It gives the order without asking whether it can be obeyed. `(can-build town-center)` belongs among the conditions: it asks for the price, the age and the building at once.

```per
(defrule
	(unit-type-count villager >= 13)
	(can-build town-center)
	(building-type-count-total town-center < 6)
=>
	(build town-center)
)
```

I have read it, not run it.

---

### 1141

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is not `wood-exhaustion`
> - the strategic number `sn-minimum-water-body-size-for-dock` is at least `islands-map-landing-style`
>
> then:
>
> - set the strategic number `sn-disable-attack-groups` to 0
>
> Already defined in my file: `wood-exhaustion`, `islands-map-landing-style`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock != wood-exhaustion)
	(strategic-number sn-minimum-water-body-size-for-dock >= islands-map-landing-style)
=>
	(set-strategic-number sn-disable-attack-groups 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1142

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(game-time > 3000)
> 	(goal gl-strategy default)
> 	(or
> 		(dropsite-min-distance gold == -1)
> 		(dropsite-min-distance gold > 35)
> 	)
> 	(goal gl-trade-unit-count-total 0)
> 	(goal gl-advanced-cavalry LC)
> =>
> 	(up-modify-goal gl-food-gp-points c:+ 580)
> 	(up-modify-goal gl-wood-gp-points c:+ 180)
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted more than 3000 seconds (50 minutes)
- the goal `gl-strategy` is `default`
- at least one of these:
  - the nearest gold lies exactly -1 tiles from a drop site
  - the nearest gold lies more than 35 tiles from a drop site
- the goal `gl-trade-unit-count-total` is 0
- the goal `gl-advanced-cavalry` is `LC`

then:

- add 580 to the goal `gl-food-gp-points`
- add 180 to the goal `gl-wood-gp-points`

`gl-strategy`, `default`, `gl-trade-unit-count-total`, `gl-advanced-cavalry`, `LC`, `gl-food-gp-points` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1143

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(can-research-with-escrow ri-perfusion)
> =>
> 	(release-escrow wood)
> 	(release-escrow gold)
> 	(research ri-perfusion)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(can-research-with-escrow ri-perfusion)
=>
	(release-escrow wood)
	(release-escrow gold)
	(research ri-perfusion)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1144

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `unit-goal` is `skirmisher`
> - I have at least `tc-level-three` of `town-center`, those under construction included
> - the nearest stone lies less than 6 tiles from a drop site
>
> then:
>
> - set the goal `control-goal` to `my-unique-unit-line`
> - set the goal `uu-up-goal` to 1
> - switch this rule off, so that it works only once
>
> Already defined in my file: `unit-goal`, `tc-level-three`, `control-goal`, `uu-up-goal`.

**Vitruvius:** ```per
(defrule
	(goal unit-goal skirmisher)
	(building-type-count-total town-center >= tc-level-three)
	(dropsite-min-distance stone < 6)
=>
	(set-goal control-goal my-unique-unit-line)
	(set-goal uu-up-goal 1)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1145

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum_water-body-size-for-dock >= mixed-map-style)
> 	(up-compare-goal gl-water-retreating != YES)
> 	(up-compare-goal MILITARY >= 1)
> =>
> 	(set-goal gl-water-retreating YES)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock >= mixed-map-style)
	(up-compare-goal gl-water-retreating != YES)
	(up-compare-goal MILITARY >= 1)
=>
	(set-goal gl-water-retreating YES)
)
```

I have read it, not run it.

---

### 1146

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - the goal `g-tsa` is `gv-off`
>   - this is not so:
>     - `ri-murder-holes` is researched
> - `castle` can be built now
>
> then:
>
> - build `castle`
> - set the strategic number `sn-maximum-town-size` to 2
>
> Already defined in my file: `g-tsa`, `gv-off`.

**Vitruvius:** ```per
(defrule
	(or
		(goal g-tsa gv-off)
		(not (research-completed ri-murder-holes))
	)
	(can-build castle)
=>
	(build castle)
	(set-strategic-number sn-maximum-town-size 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1147

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(resource-found wood)
> 	(unit-type-count-total villager > 12)
> 	(building-type-count-total lumber-camp < 1)
> 	(dropsite-min-distance boar-hunting < 30)
> 	(up-compare-goal sheep-count-goal >= 5)
> 	(can-build lumber-camp)
> =>
> 	(build lumber-camp)
> 	(set-strategic-number sn-allow-adjacent-dropsites 1)
> )
> ```

**Vitruvius:** When all of this is true:

- I have found wood
- I have more than 12 of `villager`, those in training included
- I have fewer than 1 of `lumber-camp`, those under construction included
- the nearest boar-hunting lies less than 30 tiles from a drop site
- the goal `sheep-count-goal` is at least 5
- `lumber-camp` can be built now

then:

- build `lumber-camp`
- set the strategic number `sn-allow-adjacent-dropsites` to 1

`sheep-count-goal`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 1148

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(building-type-count-total castle > 3)
> =>
> 	(set-goal gl-dm-allow-counter-halbs 1)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(building-type-count-total castle > 3)
=>
	(set-goal gl-dm-allow-counter-halbs 1)
	(disable-self)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1149

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have more than 0 of `barracks`, those under construction included
>
> then:
>
> - set the goal `gl-dm-range-number` to 10
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-dm-range-number`.

**Vitruvius:** ```per
(defrule
	(building-type-count-total barracks > 0)
=>
	(set-goal gl-dm-range-number 10)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1150

> **They ask:** My AI script will not load since I added this rule. It should ask whether I am in the Feudal Age.
>
> ```per
> (defrule
> 	(current-age feudal-age)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 37)
> 	(set-strategic-number sn-wood-gatherer-percentage 45)
> 	(set-strategic-number sn-gold-gatherer-percentage 18)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age == feudal-age)`.

```per
(defrule
	(current-age == feudal-age)
=>
	(set-strategic-number sn-food-gatherer-percentage 37)
	(set-strategic-number sn-wood-gatherer-percentage 45)
	(set-strategic-number sn-gold-gatherer-percentage 18)
)
```

I have read it, not run it.

---

### 1151

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - `wonder` can be built now
>
> then:
>
> - build `wonder`

**Vitruvius:** ```per
(defrule
	(can-build wonder)
=>
	(build wonder)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1152

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-current-age gv-imperial)
> 	(current-age == imperial-age)
> 	(building-type-count castle == 0)
> 	(goal gl-advanced-archery 0)
> =>
> 	(set-goal gl-advanced-archery heavy-cannoneers)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-unit-selection-block` is not 1
- the goal `gl-current-age` is `gv-imperial`
- I am in the Imperial Age
- I have exactly 0 finished `castle`
- the goal `gl-advanced-archery` is 0

then:

- set the goal `gl-advanced-archery` to `heavy-cannoneers`

`gl-unit-selection-block`, `gl-current-age`, `gv-imperial`, `gl-advanced-archery`, `heavy-cannoneers`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1153

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(can-research ri-bracer)
> 	(goal g-multiple-town-centers gv-done)
> =>
> 	(research ri-bracer)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(can-research ri-bracer)
	(goal g-multiple-town-centers gv-done)
=>
	(research ri-bracer)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1154

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the game has lasted more than 1200 seconds (20 minutes)
> - I am in the Imperial Age or later
> - I have more than 600 food
> - I have less than 800 gold
> - at least one of these:
>   - all of these:
>     - I have less than 150 gold
>     - at least one of these:
>       - I have more than 1100 food
>       - the market pays more than 40 gold for food
>   - I have more than 1650 food
> - wood costs less than 135 gold at the market
> - the market will buy a lot of food from me
>
> then:
>
> - sell a lot of food
> - write "sell excess food" on my own screen only

**Vitruvius:** ```per
(defrule
	(game-time > 1200)
	(current-age >= imperial-age)
	(food-amount > 600)
	(gold-amount < 800)
	(or
		(and
			(gold-amount < 150)
			(or
				(food-amount > 1100)
				(commodity-selling-price food > 40)
			)
		)
		(food-amount > 1650)
	)
	(commodity-buying-price wood < 135)
	(can-sell-commodity food)
=>
	(sell-commodity food)
	(chat-local-to-self "sell excess food")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1155

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal gl-strategy turkish-fast-imp)
> 	(unit-type-count-total scout-cavalry-line > 3)
> 	(current-age == imperial-age)
> 	(building-type-count-total mining-camp > 1)
> 	(building-type-count-total archery-range > 1)
> 	(game-time > 1800)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 43)
> 	(set-strategic-number sn-wood-gatherer-percentage 34)
> 	(set-strategic-number sn-gold-gatherer-percentage 22)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(goal gl-strategy turkish-fast-imp)
	(unit-type-count-total scout-cavalry-line > 3)
	(current-age == imperial-age)
	(building-type-count-total mining-camp > 1)
	(building-type-count-total archery-range > 1)
	(game-time > 1800)
=>
	(set-strategic-number sn-food-gatherer-percentage 43)
	(set-strategic-number sn-wood-gatherer-percentage 34)
	(set-strategic-number sn-gold-gatherer-percentage 22)
)
```

I have read it, not run it.

---

### 1156

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I am in the Castle Age
> - I have exactly 0 of `castle`, those under construction included
> - I have at least 450 stone
> - I have less than 650 stone
> - the market will sell me a lot of stone
> - my town is under attack
>
> then:
>
> - buy a lot of stone
> - say "Buy stone for castle" to my own player

**Vitruvius:** ```per
(defrule
	(current-age == castle-age)
	(building-type-count-total castle == 0)
	(stone-amount >= 450)
	(stone-amount < 650)
	(can-buy-commodity stone)
	(town-under-attack)
=>
	(buy-commodity stone)
	(chat-to-player my-player-number "Buy stone for castle")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1157

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal gl-strategy grush)
> 	(goal gl-current-age gv-feudal)
> 	(game-time > 900)
> 	(warboat-count < 6)
> 	(strategic-number sn-minimum-water-body-size-for-dock <= mixed-map-style)
> 	(up-compare-goal gl-target-navy-count > 11)
> =>
> 	(set-goal gl-strategy flush)
> 	(set-goal gl-feudal-archery archer-skirm)
> 	(set-goal gl-strategy-type basic-flush)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-strategy` is `grush`
- the goal `gl-current-age` is `gv-feudal`
- the game has lasted more than 900 seconds (15 minutes)
- I have fewer than 6 warships
- the strategic number `sn-minimum-water-body-size-for-dock` is at most `mixed-map-style`
- the goal `gl-target-navy-count` is above 11

then:

- set the goal `gl-strategy` to `flush`
- set the goal `gl-feudal-archery` to `archer-skirm`
- set the goal `gl-strategy-type` to `basic-flush`

`gl-strategy`, `grush`, `gl-current-age`, `gv-feudal`, `mixed-map-style`, `gl-target-navy-count` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1158

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(up-compare-goal gl-my-villager-count-total > 50)
> 	(can-research-with-escrow ri-wheel-barrow)
> =>
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(research ri-wheel-barrow)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(up-compare-goal gl-my-villager-count-total > 50)
	(can-research-with-escrow ri-wheel-barrow)
=>
	(release-escrow wood)
	(release-escrow food)
	(research ri-wheel-barrow)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1159

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-strategy-selection-notice` is 1
> - the game has lasted less than 2400 seconds (40 minutes)
>
> then:
>
> - skip the next 2 rules of the file
>
> Already defined in my file: `gl-strategy-selection-notice`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy-selection-notice 1)
	(game-time < 2400)
=>
	(up-jump-rule 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1160

> **They ask:** Find the mistake in this rule, please. It should ask whether the game has lasted more than 1200 seconds (20 minutes).
>
> ```per
> (defrule
> 	(game-time 1200)
> 	(up-compare-goal SLING >= 1)
> 	(up-compare-goal SLING <= 3)
> 	(building-type-count-total town-center == 0)
> =>
> 	(chat-to-allies "97")
> 	(acknowledge-taunt my-player-number 95)
> 	(set-goal gl-slinging 1002)
> 	(set-goal SLING 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 1200)`.

```per
(defrule
	(game-time > 1200)
	(up-compare-goal SLING >= 1)
	(up-compare-goal SLING <= 3)
	(building-type-count-total town-center == 0)
=>
	(chat-to-allies "97")
	(acknowledge-taunt my-player-number 95)
	(set-goal gl-slinging 1002)
	(set-goal SLING 0)
	(disable-self)
)
```

I have read it, not run it.

---

### 1161

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `POSITION` is `FLANK`
> - the goal `gl-current-age` is at least `gv-feudal-up`
> - the goal `gl-current-age` is at most `gv-castle`
> - I have been in this age for less than 420 seconds (7 minutes)
> - I have more than 1 of `barracks`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 38
> - set the strategic number `sn-wood-gatherer-percentage` to 45
> - set the strategic number `sn-gold-gatherer-percentage` to 17
>
> Already defined in my file: `POSITION`, `FLANK`, `gl-current-age`, `gv-feudal-up`, `gv-castle`.

**Vitruvius:** ```per
(defrule
	(goal POSITION FLANK)
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(up-compare-goal gl-current-age <= gv-castle)
	(current-age-time < 420)
	(building-type-count-total barracks > 1)
=>
	(set-strategic-number sn-food-gatherer-percentage 38)
	(set-strategic-number sn-wood-gatherer-percentage 45)
	(set-strategic-number sn-gold-gatherer-percentage 17)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1162

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(unit-type-count villager < 15)
> 	(goal increase-town-size-goal town-center)
> =>
> 	(set-goal increase-town-size-goal 0)
> )
> ```

**Vitruvius:** When all of this is true:

- I have fewer than 15 of `villager` alive
- the goal `increase-town-size-goal` is `town-center`

then:

- set the goal `increase-town-size-goal` to 0

`increase-town-size-goal`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 1163

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(military-population > 5)
> 	(game-time < 300)
> 	(or
> 		(goal ally-under-attack-goal 1)
> 		(goal ally-attacking-goal 1)
> 	)
> =>
> 	(set-goal attack-goal 4)
> 	(up-modify-sn sn-target-player-number g:= closest-enemy-goal)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(military-population > 5)
	(game-time < 300)
	(or
		(goal ally-under-attack-goal 1)
		(goal ally-attacking-goal 1)
	)
=>
	(set-goal attack-goal 4)
	(up-modify-sn sn-target-player-number g:= closest-enemy-goal)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1164

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - `castle-age` can be researched now
>
> then:
>
> - research `castle-age`
> - set the goal `g-age-status` to `gv-advancing-to-castle`
> - say "Researching Castle Age" to the allies
>
> Already defined in my file: `g-age-status`, `gv-advancing-to-castle`.

**Vitruvius:** ```per
(defrule
	(can-research castle-age)
=>
	(research castle-age)
	(set-goal g-age-status gv-advancing-to-castle)
	(chat-to-allies "Researching Castle Age")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1165

> **They ask:** My AI script will not load since I added this rule. It should ask whether the game has lasted less than 2100 seconds (35 minutes).
>
> ```per
> (defrule
> 	(map-type migration)
> 	(game-time 2100)
> 	(goal gl-super-pocket YES)
> 	(building-type-count-total dock > 3)
> =>
> 	(up-jump-rule 3)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time < 2100)`.

```per
(defrule
	(map-type migration)
	(game-time < 2100)
	(goal gl-super-pocket YES)
	(building-type-count-total dock > 3)
=>
	(up-jump-rule 3)
)
```

I have read it, not run it.

---

### 1166

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-strategy-control` is `gv-2-TC-knights`
> - I have fewer than 4 of `stable`, those under construction included
> - `ri-gold-shaft-mining` is open to my civilization and its requirements are met
> - I have fewer than 3 of `town-center`, those under construction included
> - at least one of these:
>   - I have fewer than 3 of `stable`, those under construction included
>   - the goal `gl-point2-x` is above 70
>
> then:
>
> - skip the next rule of the file
>
> Already defined in my file: `gl-strategy-control`, `gv-2-TC-knights`, `gl-point2-x`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy-control gv-2-TC-knights)
	(building-type-count-total stable < 4)
	(research-available ri-gold-shaft-mining)
	(building-type-count-total town-center < 3)
	(or
		(building-type-count-total stable < 3)
		(up-compare-goal gl-point2-x > 70)
	)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1167

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(current-age == feudal-age)
> 	(wood-amount >= 500)
> 	(or
> 		(gold-amount < 100)
> 		(food-amount < 100)
> 	)
> 	(commodity-selling-price wood >= 50)
> 	(can-sell-commodity wood)
> =>
> 	(chat-local-to-self "Gold panic; sell wood")
> 	(sell-commodity wood)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Feudal Age
- I have at least 500 wood
- at least one of these:
  - I have less than 100 gold
  - I have less than 100 food
- the market pays at least 50 gold for wood
- the market will buy a lot of wood from me

then:

- write "Gold panic; sell wood" on my own screen only
- sell a lot of wood

---

### 1168

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(unit-type-count spearman >= 10)
> 	(can-research ri-pikeman)
> =>
> 	(research ri-pikeman)
> )
> ```

**Vitruvius:** ```per
(defrule
	(unit-type-count spearman >= 10)
	(can-research ri-pikeman)
=>
	(research ri-pikeman)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1169

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-current-age` is `gv-castle`
> - I have more than 2 of `town-center`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 50
> - set the strategic number `sn-wood-gatherer-percentage` to 36
> - set the strategic number `sn-gold-gatherer-percentage` to 14
>
> Already defined in my file: `gl-current-age`, `gv-castle`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-castle)
	(building-type-count-total town-center > 2)
=>
	(set-strategic-number sn-food-gatherer-percentage 50)
	(set-strategic-number sn-wood-gatherer-percentage 36)
	(set-strategic-number sn-gold-gatherer-percentage 14)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1170

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(or
> 		(goal gl-strategy war-galley-rush)
> 		(goal gl-strategy fire-ship-rush)
> 	)
> 	(strategic-number sn-minimum_water-body-size-for-dock == land-map-style)
> =>
> 	(set-goal gl-strategy regicide-strategy)
> 	(set-strategic-number sn-enemy-sighted-response-distance 7)
> 	(set-goal gl-islands-style NO)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(or
		(goal gl-strategy war-galley-rush)
		(goal gl-strategy fire-ship-rush)
	)
	(strategic-number sn-minimum-water-body-size-for-dock == land-map-style)
=>
	(set-goal gl-strategy regicide-strategy)
	(set-strategic-number sn-enemy-sighted-response-distance 7)
	(set-goal gl-islands-style NO)
)
```

I have read it, not run it.

---

### 1171

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-mixed`
> - I am in the Dark Age
> - the game has lasted more than 30 seconds
> - the game has lasted less than 300 seconds (5 minutes)
> - some ally has sent taunt 33
> - at least one of these:
>   - the goal `strategy-goal` is `flush`
>   - the goal `strategy-goal` is `rush`
>
> then:
>
> - mark taunt 33 from the ally just found as heard
> - set the goal `control-goal` to 0
> - set the goal `ranged-unit-type-goal` to 0
> - set the goal `strategy-goal` to `boom`
> - set the goal `uu-up-goal` to 1
> - set the goal `unit-goal` to `my-unique-unit-line`
> - say "strategy changed to booming with UU." to the allies
>
> Already defined in my file: `water-mixed`, `strategy-goal`, `flush`, `rush`, `control-goal`, `ranged-unit-type-goal`, `boom`, `uu-up-goal`, `unit-goal`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
	(current-age == dark-age)
	(game-time > 30)
	(game-time < 300)
	(taunt-detected any-ally 33)
	(or
		(goal strategy-goal flush)
		(goal strategy-goal rush)
	)
=>
	(acknowledge-taunt this-any-ally 33)
	(set-goal control-goal 0)
	(set-goal ranged-unit-type-goal 0)
	(set-goal strategy-goal boom)
	(set-goal uu-up-goal 1)
	(set-goal unit-goal my-unique-unit-line)
	(chat-to-allies "strategy changed to booming with UU.")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1172

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(can-research imperial-age)
> =>
> 	(research imperial-age)
> )
> ```

**Vitruvius:** When all of this is true:

- `imperial-age` can be researched now

then:

- research `imperial-age`

---

### 1173

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 30)
> 	(set-strategic-number sn-wood-gatherer-percentage 40)
> 	(set-strategic-number sn-gold-gatherer-percentage 15)
> 	(set-strategic-number sn-stone-gatherer-percentage 15)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(set-strategic-number sn-food-gatherer-percentage 30)
	(set-strategic-number sn-wood-gatherer-percentage 40)
	(set-strategic-number sn-gold-gatherer-percentage 15)
	(set-strategic-number sn-stone-gatherer-percentage 15)
	(disable-self)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1174

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `RAM` is not 0
> - I have more than 1 of `stable`, those under construction included
> - I have more than 1 of `mining-camp`, those under construction included
> - the market pays at least 105 gold for stone
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 17
> - set the strategic number `sn-wood-gatherer-percentage` to 13
> - set the strategic number `sn-gold-gatherer-percentage` to 38
> - set the strategic number `sn-stone-gatherer-percentage` to 32
>
> Already defined in my file: `RAM`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal RAM != 0)
	(building-type-count-total stable > 1)
	(building-type-count-total mining-camp > 1)
	(commodity-selling-price stone >= 105)
=>
	(set-strategic-number sn-food-gatherer-percentage 17)
	(set-strategic-number sn-wood-gatherer-percentage 13)
	(set-strategic-number sn-gold-gatherer-percentage 38)
	(set-strategic-number sn-stone-gatherer-percentage 32)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1175

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(up-compare-goal gl-strategy != castle-push)
> 	(up-compare-goal gl-strategy != fi-monk-rush)
> =>
> 	(up-jump-rule 48)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(up-compare-goal gl-strategy != castle-push)
	(up-compare-goal gl-strategy != fi-monk-rush)
=>
	(up-jump-rule 48)
)
```

I have read it, not run it.

---

### 1176

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I am in the Castle Age
> - I have more than 2 of `town-center`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 54
> - set the strategic number `sn-wood-gatherer-percentage` to 41
> - set the strategic number `sn-gold-gatherer-percentage` to 5
> - set the goal `TC` to -1
>
> Already defined in my file: `TC`.

**Vitruvius:** ```per
(defrule
	(current-age == castle-age)
	(building-type-count-total town-center > 2)
=>
	(set-strategic-number sn-food-gatherer-percentage 54)
	(set-strategic-number sn-wood-gatherer-percentage 41)
	(set-strategic-number sn-gold-gatherer-percentage 5)
	(set-goal TC -1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1177

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal TC 1)
> 	(building-type-count-total town-center > 2)
> 	(gold-amount > 300)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 41)
> 	(set-strategic-number sn-wood-gatherer-percentage 31)
> 	(set-strategic-number sn-gold-gatherer-percentage 23)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `TC` is 1
- I have more than 2 of `town-center`, those under construction included
- I have more than 300 gold

then:

- set the strategic number `sn-food-gatherer-percentage` to 41
- set the strategic number `sn-wood-gatherer-percentage` to 31
- set the strategic number `sn-gold-gatherer-percentage` to 23

`TC`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 1178

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(current-age == dark-age)
> 	(building-type-count-total mill > 0)
> 	(resource-found wood)
> 	(building-type-count-total lumber-camp < 1)
> 	(can-build lumber-camp)
> =>
> 	(build lumber-camp)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age == dark-age)
	(building-type-count-total mill > 0)
	(resource-found wood)
	(building-type-count-total lumber-camp < 1)
	(can-build lumber-camp)
=>
	(build lumber-camp)
	(chat-local-to-self "building")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1179

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the strategic number `sn-maximum-town-size` is 268
> - this is not so:
>   - enemy buildings stand in my town
> - the goal `g-tsa` is `gv-on`
>
> then:
>
> - set the strategic number `sn-maximum-town-size` to 270
> - write "TS 270." on my own screen only
>
> Already defined in my file: `g-tsa`, `gv-on`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-maximum-town-size == 268)
	(not (enemy-buildings-in-town))
	(goal g-tsa gv-on)
=>
	(set-strategic-number sn-maximum-town-size 270)
	(chat-local-to-self "TS 270.")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1180

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(research-completed ri-coinage)
> 	(stone-amount > 170)
> 	(goal strategy-goal sling)
> 	(taunt-detected any-computer-ally 124)
> =>
> 	(tribute-to-player this-any-computer-ally stone 100)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(research-completed ri-coinage)
	(stone-amount > 170)
	(goal strategy-goal sling)
	(taunt-detected any-computer-ally 124)
=>
	(tribute-to-player this-any-computer-ally stone 100)
)
```

I have read it, not run it.

---

### 1181

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-mixed`
> - the game has lasted more than 10 seconds
>
> then:
>
> - set the goal `position-goal` to `flank`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `water-mixed`, `position-goal`, `flank`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
	(game-time > 10)
=>
	(set-goal position-goal flank)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1182

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(current-age == dark-age)
> 	(goal strategy-goal flush)
> 	(random-number < 50)
> 	(game-time > 13)
> 	(goal nr-map-goal -1)
> =>
> 	(set-goal strategy-goal flush)
> 	(set-goal unit-goal archer)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Dark Age
- the goal `strategy-goal` is `flush`
- the random number is below 50
- the game has lasted more than 13 seconds
- the goal `nr-map-goal` is -1

then:

- set the goal `strategy-goal` to `flush`
- set the goal `unit-goal` to `archer`
- switch this rule off, so that it works only once

`strategy-goal`, `flush`, `nr-map-goal`, `unit-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1183

> **They ask:** Change one thing: it should ask whether I have fewer than 120 civilians.
>
> ```per
> (defrule
> 	(nand
> 		(civ-selected mayan)
> 		(building-type-count house < 2)
> 	)
> 	(up-compare-goal gl-my-villager-count-total < 50)
> 	(civilian-population < 70)
> 	(current-age == imperial-age)
> =>
> 	(up-modify-sn sn-enable-training-queue c:- 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(nand
		(civ-selected mayan)
		(building-type-count house < 2)
	)
	(up-compare-goal gl-my-villager-count-total < 50)
	(civilian-population < 120)
	(current-age == imperial-age)
=>
	(up-modify-sn sn-enable-training-queue c:- 1)
)
```

The condition was "I have fewer than 70 civilians". Only its number has changed, from 70 to 120.

---

### 1184

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - my population is more than `eighty-five-percent-pop`
> - `my-unique-research` is open to my civilization and its requirements are met
> - at least one of these:
>   - I have more than 9 of `my-unique-unit-line` alive
>   - I have more than 9 of `scorpion-line` alive
> - I have more than 0 finished `castle`
> - I have more than 20 of `trade-cart` alive
>
> then:
>
> - save 20 percent of the wood that comes in
> - save 20 percent of the gold that comes in
> - set the goal `escrow-purpose-goal` to `my-unique-research`
>
> Already defined in my file: `eighty-five-percent-pop`, `escrow-purpose-goal`.

**Vitruvius:** ```per
(defrule
	(population > eighty-five-percent-pop)
	(research-available my-unique-research)
	(or
		(unit-type-count my-unique-unit-line > 9)
		(unit-type-count scorpion-line > 9)
	)
	(building-type-count castle > 0)
	(unit-type-count trade-cart > 20)
=>
	(set-escrow-percentage wood 20)
	(set-escrow-percentage gold 20)
	(set-goal escrow-purpose-goal my-unique-research)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1185

> **They ask:** Find the mistake in this rule, please. It should ask whether the game has lasted more than 50 seconds.
>
> ```per
> (defrule
> 	(game-time 50)
> 	(nor
> 		(players-civ focus-player malay)
> 		(players-civ focus-player khmer)
> 	)
> 	(nor
> 		(players-civ focus-player burmese)
> 		(players-civ focus-player vietnamese)
> 	)
> =>
> 	(set-goal gl-dm-allow-UU-training 1)
> 	(disable-self)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 50)`.

```per
(defrule
	(game-time > 50)
	(nor
		(players-civ focus-player malay)
		(players-civ focus-player khmer)
	)
	(nor
		(players-civ focus-player burmese)
		(players-civ focus-player vietnamese)
	)
=>
	(set-goal gl-dm-allow-UU-training 1)
	(disable-self)
)
```

I have read it, not run it.

---

### 1186

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I have at least 20 of `pikeman` alive
> - `ri-halberdier` can be researched now
>
> then:
>
> - research `ri-halberdier`

**Vitruvius:** ```per
(defrule
	(unit-type-count pikeman >= 20)
	(can-research ri-halberdier)
=>
	(research ri-halberdier)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1187

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(true)
> =>
> 	(set-strategic-number 215 0)
> )
> ```

**Vitruvius:** When all of this is true:

- always

then:

- set the strategic number `215` to 0

---

### 1188

> **They ask:** Change one thing: it should ask whether I have fewer than 8 of `stable`, those under construction included.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(building-type-count-total stable < 4)
> 	(wood-amount >= 175)
> 	(building-type-count-total blacksmith > 0)
> 	(goal unit-goal scout-cavalry)
> =>
> 	(set-goal increase-town-size-goal stable)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal increase-town-size-goal 0)
	(building-type-count-total stable < 8)
	(wood-amount >= 175)
	(building-type-count-total blacksmith > 0)
	(goal unit-goal scout-cavalry)
=>
	(set-goal increase-town-size-goal stable)
	(enable-timer increase-town-size-timer 3)
)
```

The condition was "I have fewer than 4 of `stable`, those under construction included". Only its number has changed, from 4 to 8.

---

### 1189

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-strategy` is `turkish-fast-imp`
> - at least one of these:
>   - the focus player has more than 3 of `monk`, as far as I have seen
>   - the focus player has more than 3 of `missionary`, as far as I have seen
> - `scout-cavalry-line` can be trained now
>
> then:
>
> - train `scout-cavalry-line`
>
> Already defined in my file: `gl-strategy`, `turkish-fast-imp`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy turkish-fast-imp)
	(or
		(players-unit-type-count focus-player monk > 3)
		(players-unit-type-count focus-player missionary > 3)
	)
	(can-train scout-cavalry-line)
=>
	(train scout-cavalry-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1190

> **They ask:** My AI script will not load since I added this rule. It should ask whether I have more than 700 gold.
>
> ```per
> (defrule
> 	(civ-selected turkish)
> 	(gold-amount 700)
> 	(building-type-count castle > 0)
> 	(research-available my-unique-research)
> 	(stone-amount < 500)
> 	(can-buy-commodity stone)
> =>
> 	(buy-commodity stone)
> )
> ```

**Vitruvius:** `gold-amount` lacks its comparison. It has to say how it compares: `(gold-amount > 700)`.

```per
(defrule
	(civ-selected turkish)
	(gold-amount > 700)
	(building-type-count castle > 0)
	(research-available my-unique-research)
	(stone-amount < 500)
	(can-buy-commodity stone)
=>
	(buy-commodity stone)
)
```

I have read it, not run it.

---

### 1191

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I am in the Castle Age or later
> - I have exactly 0 of `university`, those under construction included
> - I have more than 0 of `archery-range`, those under construction included
> - I have more than 0 of `stable`, those under construction included
> - at least one of these:
>   - I have more than `max-num-of-town-centers-castle-age` of `town-center`, those under construction included
>   - I am in the Imperial Age
> - `university` can be built now
>
> then:
>
> - build `university`
> - write "Building: University" on my own screen only
>
> Already defined in my file: `max-num-of-town-centers-castle-age`.

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(building-type-count-total university == 0)
	(building-type-count-total archery-range > 0)
	(building-type-count-total stable > 0)
	(or
		(building-type-count-total town-center > max-num-of-town-centers-castle-age)
		(current-age == imperial-age)
	)
	(can-build university)
=>
	(build university)
	(chat-local-to-self "Building: University")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1192

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(unit-type-count cavalry-class > 4)
> 	(goal split-rule-goal 7)
> 	(up-compare-goal temp-goal3 > 4)
> 	(or
> 		(up-compare-goal temp-goal2 < 1)
> 		(up-compare-goal temp-goal3 > 8)
> 	)
> 	(or
> 		(up-compare-goal temp-goal2 < 5)
> 		(up-compare-goal temp-goal3 > 12)
> 	)
> 	(up-compare-goal temp-goal2 < 20)
> =>
> 	(set-goal raid-goal 3)
> )
> ```

**Vitruvius:** When all of this is true:

- I have more than 4 of `cavalry-class` alive
- the goal `split-rule-goal` is 7
- the goal `temp-goal3` is above 4
- at least one of these:
  - the goal `temp-goal2` is below 1
  - the goal `temp-goal3` is above 8
- at least one of these:
  - the goal `temp-goal2` is below 5
  - the goal `temp-goal3` is above 12
- the goal `temp-goal2` is below 20

then:

- set the goal `raid-goal` to 3

`split-rule-goal`, `temp-goal3`, `temp-goal2`, `raid-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1193

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(can-research ri-man-at-arms)
> =>
> 	(research ri-man-at-arms)
> 	(chat-to-allies "Researching man at arms.")
> )
> ```

**Vitruvius:** ```per
(defrule
	(can-research ri-man-at-arms)
=>
	(research ri-man-at-arms)
	(chat-to-allies "Researching man at arms.")
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1194

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `g-age-status` is `gv-dark-age`
> - I have more than 0 of `lumber-camp`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 70
> - set the strategic number `sn-wood-gatherer-percentage` to 30
> - set the strategic number `sn-gold-gatherer-percentage` to 0
> - set the strategic number `sn-stone-gatherer-percentage` to 0
>
> Already defined in my file: `g-age-status`, `gv-dark-age`.

**Vitruvius:** ```per
(defrule
	(goal g-age-status gv-dark-age)
	(building-type-count-total lumber-camp > 0)
=>
	(set-strategic-number sn-food-gatherer-percentage 70)
	(set-strategic-number sn-wood-gatherer-percentage 30)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1195

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether the game has lasted more than 3000 seconds (50 minutes).
>
> ```per
> (defrule
> 	(strategic-number sn-safe-town-size < 75)
> 	(population >= max-civ-pop)
> 	(or
> 		(death-match-game)
> 		(game-time 3000)
> 	)
> =>
> 	(set-strategic-number sn-safe-town-size 75)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 3000)`.

```per
(defrule
	(strategic-number sn-safe-town-size < 75)
	(population >= max-civ-pop)
	(or
		(death-match-game)
		(game-time > 3000)
	)
=>
	(set-strategic-number sn-safe-town-size 75)
)
```

I have read it, not run it.

---

### 1196

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - `ri-bodkin-arrow` is researched
> - `ri-crossbow` is researched
> - I have fewer than 22 of `archer-line`, those in training included
> - `archer-line` can be trained now
>
> then:
>
> - train `archer-line`

**Vitruvius:** ```per
(defrule
	(research-completed ri-bodkin-arrow)
	(research-completed ri-crossbow)
	(unit-type-count-total archer-line < 22)
	(can-train archer-line)
=>
	(train archer-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1197

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(true)
> =>
> 	(up-modify-goal gl-point-x g:= gl-food-villagers)
> 	(up-modify-goal gl-point-y g:= gl-wood-villagers)
> 	(up-modify-goal gl-point2-x g:= gl-gold-villagers)
> 	(up-modify-goal gl-point2-y g:= gl-stone-villagers)
> 	(up-modify-goal gl-point3-x g:= gl-sum-villagers)
> )
> ```

**Vitruvius:** When all of this is true:

- always

then:

- set the goal `gl-point-x` to what stands in the goal `gl-food-villagers`
- set the goal `gl-point-y` to what stands in the goal `gl-wood-villagers`
- set the goal `gl-point2-x` to what stands in the goal `gl-gold-villagers`
- set the goal `gl-point2-y` to what stands in the goal `gl-stone-villagers`
- set the goal `gl-point3-x` to what stands in the goal `gl-sum-villagers`

`gl-point-x`, `gl-food-villagers`, `gl-point-y`, `gl-wood-villagers`, `gl-point2-x`, `gl-gold-villagers` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1198

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(game-time > 13)
> 	(random-number > 50)
> =>
> 	(set-goal strategy-goal boom)
> 	(set-goal unit-goal my-unique-unit-line)
> 	(set-goal uu-up-goal 1)
> 	(set-goal ranged-unit-type-goal uu)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time > 13)
	(random-number > 50)
=>
	(set-goal strategy-goal boom)
	(set-goal unit-goal my-unique-unit-line)
	(set-goal uu-up-goal 1)
	(set-goal ranged-unit-type-goal uu)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1199

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I am later than the Castle Age
> - `cavalry-archer-line` can be trained now
>
> then:
>
> - train `cavalry-archer-line`

**Vitruvius:** ```per
(defrule
	(current-age > castle-age)
	(can-train cavalry-archer-line)
=>
	(train cavalry-archer-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1200

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal g-train-skirm gv-yes)
> =>
> 	(set-goal g-train-skirm gv-no)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal g-train-skirm gv-yes)
=>
	(set-goal g-train-skirm gv-no)
)
```

I have read it, not run it.

---

[Next page](rules_v1_18.md)
