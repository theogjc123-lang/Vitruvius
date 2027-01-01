# For the next class: real rules of real AIs, to read, write, change and mend, page 18 of 25

### 1201

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - `ri-chain-barding` is researched
> - `ri-iron-casting` can be researched now
>
> then:
>
> - research `ri-iron-casting`

**Vitruvius:** ```per
(defrule
	(research-completed ri-chain-barding)
	(can-research ri-iron-casting)
=>
	(research ri-iron-casting)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1202

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(game-time > 600)
> 	(strategic-number sn-minimum-water-body-size-for-dock == mixed-map-style)
> 	(warboat-count < 13)
> 	(or
> 		(goal gl-strategy war-galley-rush)
> 		(goal gl-strategy fire-ship-rush)
> 	)
> =>
> 	(set-strategic-number sn-dock-training-filter 0)
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted more than 600 seconds (10 minutes)
- the strategic number `sn-minimum-water-body-size-for-dock` is `mixed-map-style`
- I have fewer than 13 warships
- at least one of these:
  - the goal `gl-strategy` is `war-galley-rush`
  - the goal `gl-strategy` is `fire-ship-rush`

then:

- set the strategic number `sn-dock-training-filter` to 0

`mixed-map-style`, `gl-strategy`, `war-galley-rush`, `fire-ship-rush`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1203

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(game-time > 120)
> 	(building-type-count castle > 1)
> =>
> 	(set-goal gl-strategy dm-UU)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(game-time > 120)
	(building-type-count castle > 1)
=>
	(set-goal gl-strategy dm-UU)
	(disable-self)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1204

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `strategy-goal` is `rush`
> - the goal `unit-goal` is `cavalry-archer`
> - I have at least `tc-level-two` of `town-center`, those under construction included
> - I have more than 2 of `archery-range`, those under construction included
> - I have more than 20 of `villager` alive
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 37
> - set the strategic number `sn-wood-gatherer-percentage` to 35
> - set the strategic number `sn-gold-gatherer-percentage` to 28
> - set the strategic number `sn-stone-gatherer-percentage` to 0
>
> Already defined in my file: `strategy-goal`, `rush`, `unit-goal`, `tc-level-two`.

**Vitruvius:** ```per
(defrule
	(goal strategy-goal rush)
	(goal unit-goal cavalry-archer)
	(building-type-count-total town-center >= tc-level-two)
	(building-type-count-total archery-range > 2)
	(unit-type-count villager > 20)
=>
	(set-strategic-number sn-food-gatherer-percentage 37)
	(set-strategic-number sn-wood-gatherer-percentage 35)
	(set-strategic-number sn-gold-gatherer-percentage 28)
	(set-strategic-number sn-stone-gatherer-percentage 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1205

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I have more than 400 wood.
>
> ```per
> (defrule
> 	(goal gl-strategy-control MEN-AT-ARMS)
> 	(wood-amount 400)
> 	(current-age == feudal-age)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 59)
> 	(set-strategic-number sn-wood-gatherer-percentage 22)
> 	(set-strategic-number sn-gold-gatherer-percentage 19)
> )
> ```

**Vitruvius:** `wood-amount` lacks its comparison. It has to say how it compares: `(wood-amount > 400)`.

```per
(defrule
	(goal gl-strategy-control MEN-AT-ARMS)
	(wood-amount > 400)
	(current-age == feudal-age)
=>
	(set-strategic-number sn-food-gatherer-percentage 59)
	(set-strategic-number sn-wood-gatherer-percentage 22)
	(set-strategic-number sn-gold-gatherer-percentage 19)
)
```

I have read it, not run it.

---

### 1206

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `patrol-goal` is above 0
> - the goal `threat-time-goal` is at least 3000
>
> then:
>
> - set the strategic number `sn-focus-player-number` to what stands in the goal `patrol-goal`
>
> Already defined in my file: `patrol-goal`, `threat-time-goal`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal patrol-goal > 0)
	(up-compare-goal threat-time-goal >= 3000)
=>
	(up-modify-sn sn-focus-player-number g:= patrol-goal)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1207

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal gl-strategy eagle-rush)
> 	(unit-type-count-total spearman-line > 4)
> 	(can-research-with-escrow ri-pikeman)
> =>
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(set-escrow-percentage food 0)
> 	(set-escrow-percentage gold 0)
> 	(research ri-pikeman)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-strategy` is `eagle-rush`
- I have more than 4 of `spearman-line`, those in training included
- `ri-pikeman` can be researched now if the saved resources count

then:

- free the saved food
- free the saved gold
- save 0 percent of the food that comes in
- save 0 percent of the gold that comes in
- research `ri-pikeman`

`gl-strategy`, `eagle-rush`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1208

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 0)
> 	(set-strategic-number sn-wood-gatherer-percentage 29)
> 	(set-strategic-number sn-gold-gatherer-percentage 32)
> 	(set-strategic-number sn-stone-gatherer-percentage 39)
> 	(set-strategic-number sn-maximum-food-drop-distance 0)
> 	(set-strategic-number sn-maximum-hunt-drop-distance 0)
> 	(set-goal gl-disable-mining-upgrades NO)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(up-compare-goal gl-current-age >= gv-castle-up)
=>
	(set-strategic-number sn-food-gatherer-percentage 0)
	(set-strategic-number sn-wood-gatherer-percentage 29)
	(set-strategic-number sn-gold-gatherer-percentage 32)
	(set-strategic-number sn-stone-gatherer-percentage 39)
	(set-strategic-number sn-maximum-food-drop-distance 0)
	(set-strategic-number sn-maximum-hunt-drop-distance 0)
	(set-goal gl-disable-mining-upgrades NO)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1209

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `g-train-unique` is `gv-yes`
> - at least one of these:
>   - I am in the Imperial Age
>   - the goal `g-age-status` is `gv-advancing-to-imperial`
> - `my-unique-unit-line` can be trained now
>
> then:
>
> - train `my-unique-unit-line`
>
> Already defined in my file: `g-train-unique`, `gv-yes`, `g-age-status`, `gv-advancing-to-imperial`.

**Vitruvius:** ```per
(defrule
	(goal g-train-unique gv-yes)
	(or
		(current-age == imperial-age)
		(goal g-age-status gv-advancing-to-imperial)
	)
	(can-train my-unique-unit-line)
=>
	(train my-unique-unit-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1210

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal g-age-status gv-advancing-to-imperial)
> 	(research-available imperial-age)
> 	(chat-to-allies "Age research misfire!")
> 	(set-goal g-age-status gv-castle-age)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(goal g-age-status gv-advancing-to-imperial)
	(research-available imperial-age)
=>
	(chat-to-allies "Age research misfire!")
	(set-goal g-age-status gv-castle-age)
)
```

I have read it, not run it.

---

### 1211

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I am later than the Feudal Age
> - I have more than 0 of `mill`, those under construction included
> - I have more than 0 of `lumber-camp`, those under construction included
>
> then:
>
> - skip the next 32 rules of the file

**Vitruvius:** ```per
(defrule
	(current-age > feudal-age)
	(building-type-count-total mill > 0)
	(building-type-count-total lumber-camp > 0)
=>
	(up-jump-rule 32)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1212

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(goal combi 1)
> 	(goal economic-techs 1)
> 	(current-age >= castle-age)
> 	(can-research-with-escrow ri-loom)
> =>
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(release-escrow stone)
> 	(research ri-loom)
> 	(chat-local-to-self "research loom")
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `combi` is 1
- the goal `economic-techs` is 1
- I am in the Castle Age or later
- `ri-loom` can be researched now if the saved resources count

then:

- free the saved wood
- free the saved food
- free the saved gold
- free the saved stone
- research `ri-loom`
- write "research loom" on my own screen only

`combi`, `economic-techs`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1213

> **They ask:** Change one thing: it should ask whether I have less than 3000 food.
>
> ```per
> (defrule
> 	(timer-triggered one-minute-timer)
> 	(food-amount < 1500)
> 	(wood-amount < 1500)
> 	(unit-type-count-total villager >= fourty-percent-pop)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage pidm-food2)
> 	(set-strategic-number sn-wood-gatherer-percentage pidm-wood2)
> 	(set-strategic-number sn-gold-gatherer-percentage pidm-gold2)
> 	(set-strategic-number sn-stone-gatherer-percentage pidm-stone2)
> )
> ```

**Vitruvius:** ```per
(defrule
	(timer-triggered one-minute-timer)
	(food-amount < 3000)
	(wood-amount < 1500)
	(unit-type-count-total villager >= fourty-percent-pop)
=>
	(set-strategic-number sn-food-gatherer-percentage pidm-food2)
	(set-strategic-number sn-wood-gatherer-percentage pidm-wood2)
	(set-strategic-number sn-gold-gatherer-percentage pidm-gold2)
	(set-strategic-number sn-stone-gatherer-percentage pidm-stone2)
)
```

The condition was "I have less than 1500 food". Only its number has changed, from 1500 to 3000.

---

### 1214

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-current-age` is `gv-castle`
> - the game has lasted more than 1260 seconds (21 minutes)
> - I have more than 400 food
> - at least one of these:
>   - I have fewer than 1 of `siege-workshop`, those under construction included
>   - I have fewer than 1 of `monastery`, those under construction included
>
> then:
>
> - skip the next rule of the file
>
> Already defined in my file: `gl-current-age`, `gv-castle`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-castle)
	(game-time > 1260)
	(food-amount > 400)
	(or
		(building-type-count-total siege-workshop < 1)
		(building-type-count-total monastery < 1)
	)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1215

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(game-time > 900)
> 	(strategic-number sn-max-fish-boat-drop-distance != -1)
> =>
> 	(set-strategic-number sn-max-fish-boat-drop-distance -1)
> )
> ```

**Vitruvius:** `sn-max-fish-boat-drop-distance` is not a strategic number. It is called `sn-maximum-fish-boat-drop-distance`.

```per
(defrule
	(game-time > 900)
	(strategic-number sn-maximum-fish-boat-drop-distance != -1)
=>
	(set-strategic-number sn-maximum-fish-boat-drop-distance -1)
)
```

I have read it, not run it.

---

### 1216

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have fewer than `relative-6-units` of `archer-line`, those in training included
> - the goal `gl-skirmisher-count-total` is below `relative-6-units`
> - at least one of these:
>   - the constant `cannons-available` is 0
>   - all of these:
>     - the constant `cannon-galleons-available` is 0
>     - the strategic number `sn-minimum-water-body-size-for-dock` is `land-map-style`
>
> then:
>
> - skip the next rule of the file
>
> Already defined in my file: `relative-6-units`, `gl-skirmisher-count-total`, `cannons-available`, `cannon-galleons-available`, `land-map-style`.

**Vitruvius:** ```per
(defrule
	(unit-type-count-total archer-line < relative-6-units)
	(up-compare-goal gl-skirmisher-count-total < relative-6-units)
	(or
		(up-compare-const cannons-available == 0)
		(and
			(up-compare-const cannon-galleons-available == 0)
			(strategic-number sn-minimum-water-body-size-for-dock == land-map-style)
		)
	)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1217

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(or
> 		(or
> 			(game-time < 1)
> 			(game-time > 600)
> 		)
> 		(and
> 			(unit-type-count villager-shepherd > 9)
> 			(unit-type-count villager > 18)
> 		)
> 	)
> =>
> 	(up-jump-rule 28)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - at least one of these:
    - the game has lasted less than 1 seconds
    - the game has lasted more than 600 seconds (10 minutes)
  - all of these:
    - I have more than 9 of `villager-shepherd` alive
    - I have more than 18 of `villager` alive

then:

- skip the next 28 rules of the file

---

### 1218

> **They ask:** Change one thing: it should ask whether the game has lasted more than 2200 seconds (36 minutes 40).
>
> ```per
> (defrule
> 	(goal gl-strategy eew-strategy)
> 	(game-time > 2100)
> 	(or
> 		(building-type-count-total mining-camp < relative-7-camps)
> 		(game-time > 2400)
> 	)
> 	(building-type-count-total mining-camp < relative-9-camps)
> 	(can-build mining-camp)
> =>
> 	(set-strategic-number sn-allow-adjacent-dropsites 0)
> 	(build mining-camp)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-strategy eew-strategy)
	(game-time > 2200)
	(or
		(building-type-count-total mining-camp < relative-7-camps)
		(game-time > 2400)
	)
	(building-type-count-total mining-camp < relative-9-camps)
	(can-build mining-camp)
=>
	(set-strategic-number sn-allow-adjacent-dropsites 0)
	(build mining-camp)
)
```

The condition was "the game has lasted more than 2100 seconds (35 minutes)". Only its number has changed, from 2100 to 2200.

---

### 1219

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game began before the Imperial Age
>
> then:
>
> - set the goal `unit-goal` to `my-unique-unit-line`
> - set the goal `control-goal` to `militiaman-line`
> - set the goal `uu-up-goal` to 1
> - switch this rule off, so that it works only once
>
> Already defined in my file: `unit-goal`, `control-goal`, `uu-up-goal`.

**Vitruvius:** ```per
(defrule
	(starting-age < imperial-age)
=>
	(set-goal unit-goal my-unique-unit-line)
	(set-goal control-goal militiaman-line)
	(set-goal uu-up-goal 1)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1220

> **They ask:** My AI script will not load since I added this rule. It should ask whether I have more than 0 of `market`, those under construction included.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(or
> 		(building-type-count-total market 0)
> 		(wood-amount >= 235)
> 	)
> 	(or
> 		(research-completed ri-horse-collar)
> 		(current-age-time g:> gl-current-age-time-for-farms)
> 	)
> 	(building-type-count-total farm g:< gl-max-farm-count)
> =>
> 	(set-goal gl-farming 1)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total market > 0)`.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(or
		(building-type-count-total market > 0)
		(wood-amount >= 235)
	)
	(or
		(research-completed ri-horse-collar)
		(current-age-time g:> gl-current-age-time-for-farms)
	)
	(building-type-count-total farm g:< gl-max-farm-count)
=>
	(set-goal gl-farming 1)
)
```

I have read it, not run it.

---

### 1221

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - not all of these together:
>   - `ri-crossbow` is researched
>   - the game has lasted less than 2400 seconds (40 minutes)
> - at least one of these:
>   - at least one of these:
>     - I have more than 0 finished `siege-workshop`
>     - the strategic number `sn-minimum-water-body-size-for-dock` is `water-islands`
>   - the goal `strategy-goal` is `boom`
> - the goal `unit-goal` is not what stands in the goal `ranged-unit-type-goal`
> - the goal `ranged-unit-type-goal` is not `scorpion`
> - the goal `ranged-unit-type-goal` is not `monk`
> - the goal `ranged-unit-type-goal` is not `gunpowder-class`
>
> then:
>
> - set the goal `ranged-unit-type-goal` to 0
>
> Already defined in my file: `water-islands`, `strategy-goal`, `boom`, `unit-goal`, `ranged-unit-type-goal`, `gunpowder-class`.

**Vitruvius:** ```per
(defrule
	(nand
		(research-completed ri-crossbow)
		(game-time < 2400)
	)
	(or
		(or
			(building-type-count siege-workshop > 0)
			(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
		)
		(goal strategy-goal boom)
	)
	(up-compare-goal unit-goal g:!= ranged-unit-type-goal)
	(up-compare-goal ranged-unit-type-goal != scorpion)
	(up-compare-goal ranged-unit-type-goal != monk)
	(up-compare-goal ranged-unit-type-goal != gunpowder-class)
=>
	(set-goal ranged-unit-type-goal 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1222

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(up-compare-goal threat-time-goal >= 3000)
> 	(up-compare-goal patrol-goal > 0)
> =>
> 	(up-modify-sn sn-focus-player-number g:= closest-enemy-goal)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `threat-time-goal` is at least 3000
- the goal `patrol-goal` is above 0

then:

- set the strategic number `sn-focus-player-number` to what stands in the goal `closest-enemy-goal`

`threat-time-goal`, `patrol-goal`, `closest-enemy-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1223

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
> 	(building-type-count-total dock < 8)
> 	(or
> 		(civilian-population > 80)
> 		(death-match-game)
> 	)
> 	(can-build dock)
> =>
> 	(build dock)
> )
> ```

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
	(building-type-count-total dock < 8)
	(or
		(civilian-population > 80)
		(death-match-game)
	)
	(can-build dock)
=>
	(build dock)
	(chat-local-to-self "building")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1224

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `enemy-fortifications-goal` is 1
> - every enemy has fewer than 2 of `castle`, as far as I have seen
> - at least one of these:
>   - every enemy has fewer than 10 of `stone-wall`, as far as I have seen
>   - all of these:
>     - I have more than 0 finished `gate`
>     - I have more than 0 of `battering-ram-line` alive
>
> then:
>
> - set the goal `enemy-fortifications-goal` to -1
>
> Already defined in my file: `enemy-fortifications-goal`.

**Vitruvius:** ```per
(defrule
	(goal enemy-fortifications-goal 1)
	(players-building-type-count every-enemy castle < 2)
	(or
		(players-building-type-count every-enemy stone-wall < 10)
		(and
			(building-type-count gate > 0)
			(unit-type-count battering-ram-line > 0)
		)
	)
=>
	(set-goal enemy-fortifications-goal -1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1225

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(goal gl-current-age gv-castle)
> 	(gold-amount >= very-high-castle-gold)
> 	(food-amount < needed-castle-food)
> 	(can-buy-commodity food)
> =>
> 	(buy-commodity food)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal gl-current-age gv-castle)
	(gold-amount >= very-high-castle-gold)
	(food-amount < needed-castle-food)
	(can-buy-commodity food)
=>
	(buy-commodity food)
)
```

I have read it, not run it.

---

### 1226

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game has lasted less than 10 seconds
> - at least one of these:
>   - the goal `gl-rush-suitability-on-map` is `VERY-LOW`
>   - the goal `gl-super-pocket` is `YES`
>
> then:
>
> - set the goal `gl-strategy` to `regicide-strategy`
> - set the goal `gl-strategy-aggressiveness-level` to `LOW`
> - set the goal `gl-strategy-type` to `FC2`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-rush-suitability-on-map`, `VERY-LOW`, `gl-super-pocket`, `YES`, `gl-strategy`, `regicide-strategy`, `gl-strategy-aggressiveness-level`, `LOW`, `gl-strategy-type`, `FC2`.

**Vitruvius:** ```per
(defrule
	(game-time < 10)
	(or
		(goal gl-rush-suitability-on-map VERY-LOW)
		(goal gl-super-pocket YES)
	)
=>
	(set-goal gl-strategy regicide-strategy)
	(set-goal gl-strategy-aggressiveness-level LOW)
	(set-goal gl-strategy-type FC2)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1227

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(goal g-multiple-town-centers gv-done)
> 	(unit-type-count-total archer-line > 4)
> 	(can-research ri-thumb-ring)
> =>
> 	(research ri-thumb-ring)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `g-multiple-town-centers` is `gv-done`
- I have more than 4 of `archer-line`, those in training included
- `ri-thumb-ring` can be researched now

then:

- research `ri-thumb-ring`

`g-multiple-town-centers`, `gv-done`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1228

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(strategic-number sn-maximum-town-size < 36)
> 	(population > eighty-five-percent-pop)
> 	(building-type-count-total castle > 0)
> =>
> 	(set-strategic-number sn-maximum-town-size 36)
> 	(set-strategic-number sn-enemy-sighted-response-distance 30)
> )
> ```

**Vitruvius:** ```per
(defrule
	(strategic-number sn-maximum-town-size < 36)
	(population > eighty-five-percent-pop)
	(building-type-count-total castle > 0)
=>
	(set-strategic-number sn-maximum-town-size 36)
	(set-strategic-number sn-enemy-sighted-response-distance 30)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1229

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game has lasted more than 1200 seconds (20 minutes)
> - my population is more than 170
>
> then:
>
> - say "107" to the allies
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(game-time > 1200)
	(population > 170)
=>
	(chat-to-allies "107")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1230

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal gl-fixed-target-player YES)
> 	(strategic-number sn-minimum-water-body-size-for-dock >= islands-map-landing-style)
> 	(players-building-type-count any-enemy wonder > 0)
> 	(players-building-count any-enemy > 0)
> 	(strategic-number sn-disable-attack-groups == 1)
> 	(set-strategic-number sn-disable-attack-groups 0)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(goal gl-fixed-target-player YES)
	(strategic-number sn-minimum-water-body-size-for-dock >= islands-map-landing-style)
	(players-building-type-count any-enemy wonder > 0)
	(players-building-count any-enemy > 0)
	(strategic-number sn-disable-attack-groups == 1)
=>
	(set-strategic-number sn-disable-attack-groups 0)
)
```

I have read it, not run it.

---

### 1231

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `combi` is 1
> - the goal `military-techs` is 1
> - I have more than 6 of `two-handed-swordsman` alive
> - `ri-champion` can be researched now if the saved resources count
>
> then:
>
> - free the saved wood
> - free the saved food
> - free the saved gold
> - free the saved stone
> - research `ri-champion`
> - write "research champion" on my own screen only
>
> Already defined in my file: `combi`, `military-techs`.

**Vitruvius:** ```per
(defrule
	(goal combi 1)
	(goal military-techs 1)
	(unit-type-count two-handed-swordsman > 6)
	(can-research-with-escrow ri-champion)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-champion)
	(chat-local-to-self "research champion")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1232

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(true)
> =>
> 	(up-modify-sn sn-focus-player-number s:= sn-target-player-number)
> )
> ```

**Vitruvius:** When all of this is true:

- always

then:

- set the strategic number `sn-focus-player-number` to the strategic number `sn-target-player-number`

---

### 1233

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(game-time < 300)
> 	(or
> 		(players-unit-type-count focus-player knight-line > 0)
> 		(players-unit-type-count focus-player camel-line > 0)
> 	)
> 	(unit-type-count camel-line < high-number-upgrade)
> 	(can-train camel-line)
> =>
> 	(train camel-line)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time < 300)
	(or
		(players-unit-type-count focus-player knight-line > 0)
		(players-unit-type-count focus-player camel-line > 0)
	)
	(unit-type-count camel-line < high-number-upgrade)
	(can-train camel-line)
=>
	(train camel-line)
	(chat-local-to-self "training")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1234

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-DRUSH` is `YES`
> - I am in the Dark Age
> - I play `japanese`
> - the goal `gl-my-villager-count-total` is above 11
> - I have more than 0 of `lumber-camp`, those under construction included
> - I have fewer than 1 of `farm`, those under construction included
>
> then:
>
> - set the goal `gl-farming` to 1
>
> Already defined in my file: `gl-DRUSH`, `YES`, `gl-my-villager-count-total`, `gl-farming`.

**Vitruvius:** ```per
(defrule
	(goal gl-DRUSH YES)
	(current-age == dark-age)
	(civ-selected japanese)
	(up-compare-goal gl-my-villager-count-total > 11)
	(building-type-count-total lumber-camp > 0)
	(building-type-count-total farm < 1)
=>
	(set-goal gl-farming 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1235

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock >= water-mixed)
> 	(goal save-wood-goal 0)
> 	(goal enemy-boats-goal 1)
> 	(building-type-count-total blacksmith > 0)
> 	(building-type-count-total dock > 0)
> 	(building-type-count-total dock < 5)
> 	(or
> 		(building-type-count-total dock < 2)
> 		(civilian-population > 60)
> 	)
> 	(or
> 		(building-type-count-total dock < 4)
> 		(civilian-population > 80)
> 	)
> =>
> 	(build dock)
> )
> ```

**Vitruvius:** It gives the order without asking whether it can be obeyed. `(can-build dock)` belongs among the conditions: it asks for the price, the age and the building at once.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock >= water-mixed)
	(goal save-wood-goal 0)
	(goal enemy-boats-goal 1)
	(building-type-count-total blacksmith > 0)
	(building-type-count-total dock > 0)
	(building-type-count-total dock < 5)
	(or
		(building-type-count-total dock < 2)
		(civilian-population > 60)
	)
	(or
		(building-type-count-total dock < 4)
		(civilian-population > 80)
	)
	(can-build dock)
=>
	(build dock)
)
```

I have read it, not run it.

---

### 1236

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I am in the Castle Age
> - the goal `gl-current-age` is `gv-castle`
> - the goal `gl-start-with-castle` is not `YES`
> - at least one of these:
>   - I have fewer than 1 of `siege-workshop`, those under construction included
>   - I have fewer than 1 of `monastery`, those under construction included
>
> then:
>
> - save 100 percent of the wood that comes in
>
> Already defined in my file: `gl-current-age`, `gv-castle`, `gl-start-with-castle`, `YES`.

**Vitruvius:** ```per
(defrule
	(current-age == castle-age)
	(up-compare-goal gl-current-age == gv-castle)
	(up-compare-goal gl-start-with-castle != YES)
	(or
		(building-type-count-total siege-workshop < 1)
		(building-type-count-total monastery < 1)
	)
=>
	(set-escrow-percentage wood 100)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1237

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(taunt-detected any-human-ally 31)
> 	(taunt-detected any-human-ally 36)
> =>
> 	(acknowledge-taunt this-any-human-ally 36)
> )
> ```

**Vitruvius:** When all of this is true:

- some human ally has sent taunt 31
- some human ally has sent taunt 36

then:

- mark taunt 36 from the human ally just found as heard

---

### 1238

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-rush-suitability-on-map` is `GOOD`
> - the constant `camp-raid-time-variance` is below 777
> - the constant `scout-unit` is not `eagle-warrior-line`
>
> then:
>
> - skip the next rule of the file
>
> Already defined in my file: `gl-rush-suitability-on-map`, `GOOD`, `camp-raid-time-variance`, `scout-unit`.

**Vitruvius:** ```per
(defrule
	(goal gl-rush-suitability-on-map GOOD)
	(up-compare-const camp-raid-time-variance < 777)
	(up-compare-const scout-unit != eagle-warrior-line)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1239

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-feudal-up`
> - I have fewer than 3 of `town-center`, those under construction included
> - at least one of these:
>   - I have less than 100 stone
>   - I have fewer than 3 of `town-center`, those under construction included
> - I have less than 200 stone
> - the strategic number `sn-stone-gatherer-percentage` is 0
>
> then:
>
> - set the strategic number `sn-stone-gatherer-percentage` to 7
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(building-type-count-total town-center < 3)
	(or
		(stone-amount < 100)
		(building-type-count-total town-center < 3)
	)
	(stone-amount < 200)
	(strategic-number sn-stone-gatherer-percentage == 0)
=>
	(set-strategic-number sn-stone-gatherer-percentage 7)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1240

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(current-age-time > 120)
> 	(building-type-count-total town-center < michi-TCs)
> 	(stone-amount >= 100)
> 	(up-compare-goal gl-current-age >= gv-castle)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 45)
> 	(set-strategic-number sn-wood-gatherer-percentage 49)
> 	(set-strategic-number sn-gold-gatherer-percentage 0)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(current-age-time > 120)
	(building-type-count-total town-center < michi-TCs)
	(stone-amount >= 100)
	(up-compare-goal gl-current-age >= gv-castle)
=>
	(set-strategic-number sn-food-gatherer-percentage 45)
	(set-strategic-number sn-wood-gatherer-percentage 49)
	(set-strategic-number sn-gold-gatherer-percentage 0)
)
```

I have read it, not run it.

---

### 1241

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-fixed-eco-balancing` is `NO`
> - I have less than 1500 wood
> - the game has lasted less than 600 seconds (10 minutes)
>
> then:
>
> - add 30 to the goal `gl-wood-gp-points`
>
> Already defined in my file: `gl-fixed-eco-balancing`, `NO`, `gl-wood-gp-points`.

**Vitruvius:** ```per
(defrule
	(goal gl-fixed-eco-balancing NO)
	(wood-amount < 1500)
	(game-time < 600)
=>
	(up-modify-goal gl-wood-gp-points c:+ 30)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1242

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(game-time >= 480)
> 	(research-completed ri-heavy-scorpion)
> 	(up-compare-goal ranged-unit-type-goal != gunpowder-class)
> =>
> 	(set-goal ranged-unit-type-goal scorpion)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted at least 480 seconds (8 minutes)
- `ri-heavy-scorpion` is researched
- the goal `ranged-unit-type-goal` is not `gunpowder-class`

then:

- set the goal `ranged-unit-type-goal` to `scorpion`
- switch this rule off, so that it works only once

`ranged-unit-type-goal`, `gunpowder-class`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1243

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(unit-type-count fishing-ship < 5)
> =>
> 	(up-modify-sn sn-food-gatherer-percentage c:+ 14)
> 	(up-modify-sn sn-wood-gatherer-percentage c:- 8)
> 	(up-modify-sn sn-gold-gatherer-percentage c:- 6)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(unit-type-count fishing-ship < 5)
=>
	(up-modify-sn sn-food-gatherer-percentage c:+ 14)
	(up-modify-sn sn-wood-gatherer-percentage c:- 8)
	(up-modify-sn sn-gold-gatherer-percentage c:- 6)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1244

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I am in the Castle Age or later
> - I have exactly 0 of `monastery`, those under construction included
> - I have more than 0 of `archery-range`, those under construction included
> - I have more than 0 of `stable`, those under construction included
> - at least one of these:
>   - I have at least `max-num-of-town-centers-castle-age` of `town-center`, those under construction included
>   - I am in the Imperial Age
> - `monastery` can be built now
>
> then:
>
> - build `monastery`
> - write "Building: Monastery" on my own screen only
>
> Already defined in my file: `max-num-of-town-centers-castle-age`.

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(building-type-count-total monastery == 0)
	(building-type-count-total archery-range > 0)
	(building-type-count-total stable > 0)
	(or
		(building-type-count-total town-center >= max-num-of-town-centers-castle-age)
		(current-age == imperial-age)
	)
	(can-build monastery)
=>
	(build monastery)
	(chat-local-to-self "Building: Monastery")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1245

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(goal CASTLE 2)
> 	(players-civ any-enemy gothic)
> 	(up-compare-goal gl-enemy-huskarl-count > 0)
> 	(or
> 		(current-age-time > 700)
> 		(up-compare-goal gl-current-age >= gv-castle-up)
> 	)
> =>
> 	(set-goal CASTLE 4)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(goal CASTLE 2)
	(players-civ any-enemy gothic)
	(up-compare-goal gl-enemy-huskarl-count > 0)
	(or
		(current-age-time > 700)
		(up-compare-goal gl-current-age >= gv-castle-up)
	)
=>
	(set-goal CASTLE 4)
)
```

I have read it, not run it.

---

### 1246

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-strategy` is `default`
> - the goal `gl-enemy-spearman-count` is below 8
> - the goal `gl-enemy-camelry-count` is below 4
>
> then:
>
> - set the goal `CASTLE` to 0
>
> Already defined in my file: `gl-strategy`, `default`, `gl-enemy-spearman-count`, `gl-enemy-camelry-count`, `CASTLE`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy default)
	(up-compare-goal gl-enemy-spearman-count < 8)
	(up-compare-goal gl-enemy-camelry-count < 4)
=>
	(set-goal CASTLE 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1247

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(food-amount >= 75)
> 	(can-train skirmisher-line)
> =>
> 	(train skirmisher-line)
> )
> ```

**Vitruvius:** When all of this is true:

- I have at least 75 food
- `skirmisher-line` can be trained now

then:

- train `skirmisher-line`

---

### 1248

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(game-time > 2400)
> =>
> 	(set-goal gl-group-state-flag 0)
> 	(set-goal gl-group0-state-flag 0)
> 	(set-goal gl-group1-state-flag 0)
> 	(set-goal gl-group2-state-flag 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(game-time > 2400)
=>
	(set-goal gl-group-state-flag 0)
	(set-goal gl-group0-state-flag 0)
	(set-goal gl-group1-state-flag 0)
	(set-goal gl-group2-state-flag 0)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1249

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - `my-unique-research` can be researched now if the saved resources count
> - at least one of these:
>   - `my-unique-unit-upgrade` is researched
>   - at least one of these:
>     - I have more than 4 of `my-unique-unit-line` alive
>     - I have more than 10 of `camel-line` alive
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
	(or
		(research-completed my-unique-unit-upgrade)
		(or
			(unit-type-count my-unique-unit-line > 4)
			(unit-type-count camel-line > 10)
		)
	)
=>
	(release-escrow food)
	(release-escrow gold)
	(research my-unique-research)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1250

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I have less than 1300 wood.
>
> ```per
> (defrule
> 	(wood-amount 1300)
> 	(unit-type-count-total trade-cart > 0)
> 	(unit-type-count-total trade-cart < max-trade-cart)
> 	(unit-type-count-total trade-cart < max-trade-pop)
> =>
> 	(up-jump-rule 2)
> )
> ```

**Vitruvius:** `wood-amount` lacks its comparison. It has to say how it compares: `(wood-amount < 1300)`.

```per
(defrule
	(wood-amount < 1300)
	(unit-type-count-total trade-cart > 0)
	(unit-type-count-total trade-cart < max-trade-cart)
	(unit-type-count-total trade-cart < max-trade-pop)
=>
	(up-jump-rule 2)
)
```

I have read it, not run it.

---

### 1251

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I am in the Castle Age
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 17
> - set the strategic number `sn-wood-gatherer-percentage` to 50
> - set the strategic number `sn-gold-gatherer-percentage` to 33
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(current-age == castle-age)
=>
	(set-strategic-number sn-food-gatherer-percentage 17)
	(set-strategic-number sn-wood-gatherer-percentage 50)
	(set-strategic-number sn-gold-gatherer-percentage 33)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1252

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(building-type-count castle > 1)
> =>
> 	(set-goal unit-goal my-unique-unit-line)
> 	(set-goal control-goal 0)
> 	(set-goal uu-up-goal 1)
> 	(set-goal ranged-unit-type-goal uu)
> )
> ```

**Vitruvius:** When all of this is true:

- I have more than 1 finished `castle`

then:

- set the goal `unit-goal` to `my-unique-unit-line`
- set the goal `control-goal` to 0
- set the goal `uu-up-goal` to 1
- set the goal `ranged-unit-type-goal` to `uu`

`unit-goal`, `control-goal`, `uu-up-goal`, `ranged-unit-type-goal`, `uu`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1253

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(building-type-count-total town-center == 1)
> 	(or
> 		(goal strategy-goal flush)
> 		(building-type-count farm > 18)
> 	)
> 	(building-type-count farm > 15)
> 	(building-type-count-total mill < 2)
> 	(goal save-wood-goal 0)
> 	(building-type-count blacksmith > 0)
> 	(can-build mill)
> =>
> 	(set-strategic-number sn-mill-max-distance 20)
> 	(set-strategic-number sn-dropsite-separation-distance 10)
> 	(set-strategic-number sn-preferred-mill-placement 1)
> 	(build mill)
> )
> ```

**Vitruvius:** ```per
(defrule
	(building-type-count-total town-center == 1)
	(or
		(goal strategy-goal flush)
		(building-type-count farm > 18)
	)
	(building-type-count farm > 15)
	(building-type-count-total mill < 2)
	(goal save-wood-goal 0)
	(building-type-count blacksmith > 0)
	(can-build mill)
=>
	(set-strategic-number sn-mill-max-distance 20)
	(set-strategic-number sn-dropsite-separation-distance 10)
	(set-strategic-number sn-preferred-mill-placement 1)
	(build mill)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1254

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I am in the Imperial Age
>
> then:
>
> - set the goal `g-age-status` to `gv-imperial-age`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `g-age-status`, `gv-imperial-age`.

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
=>
	(set-goal g-age-status gv-imperial-age)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1255

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(goal gl-strategy turkish-fast-imp)
> 	(unit-type-count-total scout-cavalry-line > 3)
> 	(current-age == imperial-age)
> 	(building-type-count-total mining-camp > 1)
> 	(building-type-count-total archery-range > 1)
> 	(game-time < 1800)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 41)
> 	(set-strategic-number sn-wood-gatherer-percentage 39)
> 	(set-strategic-number sn-gold-gatherer-percentage 20)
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
	(game-time < 1800)
=>
	(set-strategic-number sn-food-gatherer-percentage 41)
	(set-strategic-number sn-wood-gatherer-percentage 39)
	(set-strategic-number sn-gold-gatherer-percentage 20)
)
```

I have read it, not run it.

---

### 1256

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-strategy` is `heavy-krush`
> - at least one of these:
>   - all of these:
>     - the goal `MILITARY` is 0
>     - the target player has exactly 0 of `castle`, as far as I have seen
>   - I have more than 1 of `battering-ram-line` alive
> - this is not so:
>   - the goal `RAM` is 0
>
> then:
>
> - set the goal `RAM` to 0
>
> Already defined in my file: `gl-strategy`, `heavy-krush`, `MILITARY`, `RAM`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy heavy-krush)
	(or
		(and
			(goal MILITARY 0)
			(players-building-type-count target-player castle == 0)
		)
		(unit-type-count battering-ram-line > 1)
	)
	(not (goal RAM 0))
=>
	(set-goal RAM 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1257

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(current-age == feudal-age)
> 	(gold-amount >= 500)
> 	(wood-amount <= 100)
> 	(commodity-buying-price wood <= 100)
> 	(can-buy-commodity wood)
> =>
> 	(chat-local-to-self "Wood panic")
> 	(buy-commodity wood)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Feudal Age
- I have at least 500 gold
- I have at most 100 wood
- wood costs at most 100 gold at the market
- the market will sell me a lot of wood

then:

- write "Wood panic" on my own screen only
- buy a lot of wood

---

### 1258

> **They ask:** Change one thing: it should ask whether the game has lasted more than 15 seconds.
>
> ```per
> (defrule
> 	(current-age == dark-age)
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> 	(or
> 		(building-type-count gate > 0)
> 		(and
> 			(goal nr-map-goal 1)
> 			(goal position-goal pocket)
> 		)
> 	)
> 	(game-time > 13)
> 	(random-number < 50)
> =>
> 	(set-goal strategy-goal boom)
> 	(set-goal unit-goal gunpowder-class)
> 	(set-goal ranged-unit-type-goal gunpowder-class)
> 	(set-goal control-goal 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age == dark-age)
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(or
		(building-type-count gate > 0)
		(and
			(goal nr-map-goal 1)
			(goal position-goal pocket)
		)
	)
	(game-time > 15)
	(random-number < 50)
=>
	(set-goal strategy-goal boom)
	(set-goal unit-goal gunpowder-class)
	(set-goal ranged-unit-type-goal gunpowder-class)
	(set-goal control-goal 0)
	(disable-self)
)
```

The condition was "the game has lasted more than 13 seconds". Only its number has changed, from 13 to 15.

---

### 1259

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-feudal-up`
>
> then:
>
> - set the goal `RAM` to 0
> - set the goal `TC` to -1
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`, `RAM`, `TC`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(set-goal RAM 0)
	(set-goal TC -1)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1260

> **They ask:** My AI script will not load since I added this rule. It should ask whether the game has lasted less than 1800 seconds (30 minutes).
>
> ```per
> (defrule
> 	(game-time 1800)
> 	(nor
> 		(goal strategy-goal sling)
> 		(and
> 			(goal unit-goal my-unique-unit-line)
> 			(building-type-count castle == 0)
> 		)
> 	)
> 	(commodity-selling-price stone > 95)
> 	(or
> 		(wood-amount < 300)
> 		(stone-amount >= 200)
> 	)
> 	(can-sell-commodity stone)
> =>
> 	(sell-commodity stone)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time < 1800)`.

```per
(defrule
	(game-time < 1800)
	(nor
		(goal strategy-goal sling)
		(and
			(goal unit-goal my-unique-unit-line)
			(building-type-count castle == 0)
		)
	)
	(commodity-selling-price stone > 95)
	(or
		(wood-amount < 300)
		(stone-amount >= 200)
	)
	(can-sell-commodity stone)
=>
	(sell-commodity stone)
)
```

I have read it, not run it.

---

### 1261

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-feudal-up`
> - I have more than 1 of `stable`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 54
> - set the strategic number `sn-wood-gatherer-percentage` to 33
> - set the strategic number `sn-gold-gatherer-percentage` to 13
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(building-type-count-total stable > 1)
=>
	(set-strategic-number sn-food-gatherer-percentage 54)
	(set-strategic-number sn-wood-gatherer-percentage 33)
	(set-strategic-number sn-gold-gatherer-percentage 13)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1262

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-feudal)
> 	(goal gl-strategy scorpion-rush)
> 	(can-sell-commodity stone)
> =>
> 	(sell-commodity stone)
> 	(sell-commodity stone)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is `gv-feudal`
- the goal `gl-strategy` is `scorpion-rush`
- the market will buy a lot of stone from me

then:

- sell a lot of stone
- sell a lot of stone

`gl-current-age`, `gv-feudal`, `gl-strategy`, `scorpion-rush`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1263

> **They ask:** Change one thing: it should ask whether I have at least 300 wood.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(building-type-count-total university < 1)
> 	(current-age == castle-age)
> 	(wood-amount >= 200)
> =>
> 	(set-goal increase-town-size-goal university)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal increase-town-size-goal 0)
	(building-type-count-total university < 1)
	(current-age == castle-age)
	(wood-amount >= 300)
=>
	(set-goal increase-town-size-goal university)
	(enable-timer increase-town-size-timer 3)
)
```

The condition was "I have at least 200 wood". Only its number has changed, from 200 to 300.

---

### 1264

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `farming-goal` is 1
> - the goal `temp-goal2` is above what stands in the goal `temp-goal`
> - not all of these together:
>   - all of these:
>     - I have exactly 0 of `male-gold-miner` alive
>     - I have exactly 0 of `female-gold-miner` alive
>   - fewer than 3 farms have no farmer
>
> then:
>
> - set the goal `farming-goal` to 0
>
> Already defined in my file: `farming-goal`, `temp-goal2`, `temp-goal`, `male-gold-miner`, `female-gold-miner`.

**Vitruvius:** ```per
(defrule
	(goal farming-goal 1)
	(up-compare-goal temp-goal2 g:> temp-goal)
	(nand
		(and
			(unit-type-count male-gold-miner == 0)
			(unit-type-count female-gold-miner == 0)
		)
		(idle-farm-count < 3)
	)
=>
	(set-goal farming-goal 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1265

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-castle)
> 	(game-time < 1700)
> 	(goal gl-enemy-strategy XBOW-RUSH)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 30)
> 	(set-strategic-number sn-wood-gatherer-percentage 38)
> 	(set-strategic-number sn-gold-gatherer-percentage 32)
> 	(up-modify-sn sn-gold-gatherer-percentage g:- gl-gathered-relics)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(goal gl-current-age gv-castle)
	(game-time < 1700)
	(goal gl-enemy-strategy XBOW-RUSH)
=>
	(set-strategic-number sn-food-gatherer-percentage 30)
	(set-strategic-number sn-wood-gatherer-percentage 38)
	(set-strategic-number sn-gold-gatherer-percentage 32)
	(up-modify-sn sn-gold-gatherer-percentage g:- gl-gathered-relics)
)
```

I have read it, not run it.

---

### 1266

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I play `turkish`
>
> then:
>
> - skip the next 6 rules of the file

**Vitruvius:** ```per
(defrule
	(civ-selected turkish)
=>
	(up-jump-rule 6)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1267

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(or
> 		(not (goal gl-DRUSH YES))
> 		(not (goal gl-DRUSH-CONTROL MILITIAS-DONE))
> 	)
> =>
> 	(up-jump-rule 28)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - this is not so:
    - the goal `gl-DRUSH` is `YES`
  - this is not so:
    - the goal `gl-DRUSH-CONTROL` is `MILITIAS-DONE`

then:

- skip the next 28 rules of the file

`gl-DRUSH`, `YES`, `gl-DRUSH-CONTROL`, `MILITIAS-DONE`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1268

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(or
> 		(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
> 		(goal enemy-boats-goal 1)
> 	)
> 	(goal save-wood-goal 0)
> 	(building-type-count-total dock < 3)
> 	(building-type-count-total town-center >= tc-level-three)
> 	(can-build dock)
> =>
> 	(build dock)
> )
> ```

**Vitruvius:** ```per
(defrule
	(or
		(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
		(goal enemy-boats-goal 1)
	)
	(goal save-wood-goal 0)
	(building-type-count-total dock < 3)
	(building-type-count-total town-center >= tc-level-three)
	(can-build dock)
=>
	(build dock)
	(chat-local-to-self "building")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1269

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `combi` is 1
> - the goal `military-techs` is 1
> - I have more than 2 of `camel`, those in training included
> - `ri-heavy-camel` can be researched now if the saved resources count
>
> then:
>
> - free the saved wood
> - free the saved food
> - free the saved gold
> - free the saved stone
> - research `ri-heavy-camel`
> - write "research heavy camel" on my own screen only
>
> Already defined in my file: `combi`, `military-techs`.

**Vitruvius:** ```per
(defrule
	(goal combi 1)
	(goal military-techs 1)
	(unit-type-count-total camel > 2)
	(can-research-with-escrow ri-heavy-camel)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-heavy-camel)
	(chat-local-to-self "research heavy camel")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1270

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(not (goal gl-eagles heavy-eagles))
> =>
> 	(up-jump-rule 1)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(not (goal gl-eagles heavy-eagles))
=>
	(up-jump-rule 1)
)
```

I have read it, not run it.

---

### 1271

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `g-multiple-town-centers` is `gv-done`
> - I have exactly 0 of `archery-range`, those under construction included
> - `archery-range` can be built now
>
> then:
>
> - build `archery-range`
> - write "Building: Archery Range" on my own screen only
>
> Already defined in my file: `g-multiple-town-centers`, `gv-done`.

**Vitruvius:** ```per
(defrule
	(goal g-multiple-town-centers gv-done)
	(building-type-count-total archery-range == 0)
	(can-build archery-range)
=>
	(build archery-range)
	(chat-local-to-self "Building: Archery Range")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1272

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(unit-type-count-total scout-cavalry-line < 4)
> 	(current-age == imperial-age)
> 	(building-type-count-total mining-camp > 1)
> 	(building-type-count-total archery-range > 1)
> 	(game-time < 1800)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 37)
> 	(set-strategic-number sn-wood-gatherer-percentage 39)
> 	(set-strategic-number sn-gold-gatherer-percentage 24)
> )
> ```

**Vitruvius:** When all of this is true:

- I have fewer than 4 of `scout-cavalry-line`, those in training included
- I am in the Imperial Age
- I have more than 1 of `mining-camp`, those under construction included
- I have more than 1 of `archery-range`, those under construction included
- the game has lasted less than 1800 seconds (30 minutes)

then:

- set the strategic number `sn-food-gatherer-percentage` to 37
- set the strategic number `sn-wood-gatherer-percentage` to 39
- set the strategic number `sn-gold-gatherer-percentage` to 24

---

### 1273

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(strategic-number sn-target-player-number < 1)
> 	(players-building-count any-enemy > 0)
> =>
> 	(up-modify-sn sn-target-player-number g:= closest-enemy-goal)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(strategic-number sn-target-player-number < 1)
	(players-building-count any-enemy > 0)
=>
	(up-modify-sn sn-target-player-number g:= closest-enemy-goal)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1274

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `control-goal` is `shot`
> - I have fewer than `tc-level-three` of `town-center`, those under construction included
> - I have at least 100 stone
>
> then:
>
> - skip the next 3 rules of the file
>
> Already defined in my file: `control-goal`, `shot`, `tc-level-three`.

**Vitruvius:** ```per
(defrule
	(goal control-goal shot)
	(building-type-count-total town-center < tc-level-three)
	(stone-amount >= 100)
=>
	(up-jump-rule 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1275

> **They ask:** Find the mistake in this rule, please. It should ask whether I am later than the Dark Age.
>
> ```per
> (defrule
> 	(or
> 		(current-age dark-age)
> 		(goal g-age-status gv-advancing-to-feudal)
> 	)
> 	(goal g-train-villager gv-no)
> =>
> 	(set-goal g-train-villager gv-yes)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age > dark-age)`.

```per
(defrule
	(or
		(current-age > dark-age)
		(goal g-age-status gv-advancing-to-feudal)
	)
	(goal g-train-villager gv-no)
=>
	(set-goal g-train-villager gv-yes)
)
```

I have read it, not run it.

---

[Next page](rules_v1_19.md)
