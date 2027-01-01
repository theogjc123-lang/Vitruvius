# For the next class: real rules of real AIs, to read, write, change and mend, page 16 of 25

### 1056

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-fixed-eco-balancing` is `NO`
> - I have less than 2000 food
> - at least one of these:
>   - the game has lasted less than 600 seconds (10 minutes)
>   - I have fewer than 100 civilians
>
> then:
>
> - add 30 to the goal `gl-food-gp-points`
>
> Already defined in my file: `gl-fixed-eco-balancing`, `NO`, `gl-food-gp-points`.

**Vitruvius:** ```per
(defrule
	(goal gl-fixed-eco-balancing NO)
	(food-amount < 2000)
	(or
		(game-time < 600)
		(civilian-population < 100)
	)
=>
	(up-modify-goal gl-food-gp-points c:+ 30)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1057

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-castle)
> 	(wood-amount < 160)
> 	(building-type-count-total mining-camp == 0)
> 	(strategic-number sn-gold-gatherer-percentage > 0)
> =>
> 	(up-jump-rule 7)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is `gv-castle`
- I have less than 160 wood
- I have exactly 0 of `mining-camp`, those under construction included
- the strategic number `sn-gold-gatherer-percentage` is above 0

then:

- skip the next 7 rules of the file

`gl-current-age`, `gv-castle`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1058

> **They ask:** Change one thing: it should ask whether I have more than 1 of `militiaman-line`, those in training included.
>
> ```per
> (defrule
> 	(goal gl-feudal-infantry men-at-arms)
> 	(unit-type-count-total militiaman-line > 2)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-feudal-infantry men-at-arms)
	(unit-type-count-total militiaman-line > 1)
=>
	(up-jump-rule 1)
)
```

The condition was "I have more than 2 of `militiaman-line`, those in training included". Only its number has changed, from 2 to 1.

---

### 1059

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the strategic number `sn-target-player-number` is above 0
>
> then:
>
> - set the strategic number `sn-safe-town-size` to `safe-town`
>
> Already defined in my file: `safe-town`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-target-player-number > 0)
=>
	(set-strategic-number sn-safe-town-size safe-town)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1060

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal gl-strategy mayan-fi-counter)
> 	(building-type-count-total town-center > 2)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 39)
> 	(set-strategic-number sn-wood-gatherer-percentage 30)
> 	(set-strategic-number sn-gold-gatherer-percentage 23)
> 	(set-strategic-number sn-stone-gatherer-percentage 7)
> 	(set-goal gl-strategy castle-drop)
> 	(set-goal gl-fixed-eco-balancing NO)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(goal gl-strategy mayan-fi-counter)
	(building-type-count-total town-center > 2)
=>
	(set-strategic-number sn-food-gatherer-percentage 39)
	(set-strategic-number sn-wood-gatherer-percentage 30)
	(set-strategic-number sn-gold-gatherer-percentage 23)
	(set-strategic-number sn-stone-gatherer-percentage 7)
	(set-goal gl-strategy castle-drop)
	(set-goal gl-fixed-eco-balancing NO)
)
```

I have read it, not run it.

---

### 1061

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-strategy` is `default`
> - I have more than 85 civilians
> - I have more than 2 finished `town-center`
> - at least one of these:
>   - the goal `gl-enemy-skirmisher-count` is above 9
>   - the goal `gl-enemy-scorpion-count` is above 3
> - the goal `gl-current-age` is at least `gv-feudal-up`
>
> then:
>
> - set the goal `gl-advanced-cavalry` to `LC`
>
> Already defined in my file: `gl-unit-selection-block`, `gl-strategy`, `default`, `gl-enemy-skirmisher-count`, `gl-enemy-scorpion-count`, `gl-current-age`, `gv-feudal-up`, `gl-advanced-cavalry`, `LC`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(civilian-population > 85)
	(building-type-count town-center > 2)
	(or
		(up-compare-goal gl-enemy-skirmisher-count > 9)
		(up-compare-goal gl-enemy-scorpion-count > 3)
	)
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(set-goal gl-advanced-cavalry LC)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1062

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal gl-strategy-control HUSKS)
> 	(nand
> 		(goal gl-advanced-cavalry LC)
> 		(or
> 			(research-available ri-light-cavalry)
> 			(unit-type-count-total scout-cavalry-line < 10)
> 		)
> 	)
> 	(unit-type-count-total huskarl-line < 1)
> 	(can-train huskarl-line)
> =>
> 	(train huskarl-line)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-strategy-control` is `HUSKS`
- not all of these together:
  - the goal `gl-advanced-cavalry` is `LC`
  - at least one of these:
    - `ri-light-cavalry` is open to my civilization and its requirements are met
    - I have fewer than 10 of `scout-cavalry-line`, those in training included
- I have fewer than 1 of `huskarl-line`, those in training included
- `huskarl-line` can be trained now

then:

- train `huskarl-line`

`gl-strategy-control`, `HUSKS`, `gl-advanced-cavalry`, `LC`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1063

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(not (taunt-detected my-player-number 97))
> 	(taunt-detected any-ally 173)
> 	(taunt-detected my-player-number 175)
> =>
> 	(acknowledge-taunt every-ally 173)
> 	(set-goal gl-strategy default)
> 	(set-goal gl-slinging shot)
> 	(chat-to-player this-any-ally "123")
> 	(set-goal SLING 3)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(not (taunt-detected my-player-number 97))
	(taunt-detected any-ally 173)
	(taunt-detected my-player-number 175)
=>
	(acknowledge-taunt every-ally 173)
	(set-goal gl-strategy default)
	(set-goal gl-slinging shot)
	(chat-to-player this-any-ally "123")
	(set-goal SLING 3)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1064

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - at least one of these:
>   - I have less than 550 wood
>   - I have less than 550 food
> - the goal `gl-available-gold-amount` is above 900
>
> then:
>
> - take 10 from the goal `gl-gold-gp-points`
>
> Already defined in my file: `gl-available-gold-amount`, `gl-gold-gp-points`.

**Vitruvius:** ```per
(defrule
	(or
		(wood-amount < 550)
		(food-amount < 550)
	)
	(up-compare-goal gl-available-gold-amount > 900)
=>
	(up-modify-goal gl-gold-gp-points c:- 10)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1065

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(up-compare-goal gl-eew-strategy-type != fast-imp)
> 	(or
> 		(and
> 			(goal gl-strategy xbow-rush)
> 			(players-building-type-count target-player watch-tower > 0)
> 		)
> 		(goal gl-eagles extra-eagles)
> 	)
> 	(up-compare-goal gl-eagle-warrior-count-total < 5)
> 	(can-train eagle-warrior-line)
> =>
> 	(train eagle-warrior-line)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(up-compare-goal gl-eew-strategy-type != fast-imp)
	(or
		(and
			(goal gl-strategy xbow-rush)
			(players-building-type-count target-player watch-tower > 0)
		)
		(goal gl-eagles extra-eagles)
	)
	(up-compare-goal gl-eagle-warrior-count-total < 5)
	(can-train eagle-warrior-line)
=>
	(train eagle-warrior-line)
)
```

I have read it, not run it.

---

### 1066

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I am in the Imperial Age
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 33
> - set the strategic number `sn-wood-gatherer-percentage` to 30
> - set the strategic number `sn-gold-gatherer-percentage` to 22
> - set the strategic number `sn-stone-gatherer-percentage` to 15
> - set the strategic number `sn-maximum-town-size` to 22
> - write "Resources distribution: 20 30 30 20" on my own screen only
> - write "Maximum town size: 22" on my own screen only
> - set the strategic number `sn-camp-max-distance` to 60
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
=>
	(set-strategic-number sn-food-gatherer-percentage 33)
	(set-strategic-number sn-wood-gatherer-percentage 30)
	(set-strategic-number sn-gold-gatherer-percentage 22)
	(set-strategic-number sn-stone-gatherer-percentage 15)
	(set-strategic-number sn-maximum-town-size 22)
	(chat-local-to-self "Resources distribution: 20 30 30 20")
	(chat-local-to-self "Maximum town size: 22")
	(set-strategic-number sn-camp-max-distance 60)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1067

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(game-time > 2100)
> 	(soldier-count > 35)
> 	(up-compare-const gv-maximum-age >= castle-age)
> 	(players-current-age target-player == feudal-age)
> 	(players-current-age-time target-player > 1200)
> 	(goal gl-current-age gv-feudal)
> =>
> 	(chat-to-all "It's great to have long feudal age wars once in a while.")
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted more than 2100 seconds (35 minutes)
- I have more than 35 soldiers on land
- the constant `gv-maximum-age` is at least `castle-age`
- the target player is in the Feudal Age
- the target player has been in this age for more than 1200 seconds
- the goal `gl-current-age` is `gv-feudal`

then:

- say "It's great to have long feudal age wars once in a while." to everyone
- switch this rule off, so that it works only once

`gv-maximum-age`, `gl-current-age`, `gv-feudal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1068

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal gl-strategy mongol-boom)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 40)
> 	(set-strategic-number sn-wood-gatherer-percentage 35)
> 	(set-strategic-number sn-gold-gatherer-percentage 20)
> 	(set-strategic-number sn-stone-gatherer-percentage 5)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-strategy mongol-boom)
	(up-compare-goal gl-current-age >= gv-castle-up)
=>
	(set-strategic-number sn-food-gatherer-percentage 40)
	(set-strategic-number sn-wood-gatherer-percentage 35)
	(set-strategic-number sn-gold-gatherer-percentage 20)
	(set-strategic-number sn-stone-gatherer-percentage 5)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 1069

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `increase-town-size-goal` is `blacksmith`
> - I have more than 0 finished `town-center`
> - `blacksmith` can be built now
>
> then:
>
> - build `blacksmith`
> - set the goal `increase-town-size-goal` to 2
>
> Already defined in my file: `increase-town-size-goal`.

**Vitruvius:** ```per
(defrule
	(goal increase-town-size-goal blacksmith)
	(building-type-count town-center > 0)
	(can-build blacksmith)
=>
	(build blacksmith)
	(set-goal increase-town-size-goal 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1070

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(building-type-count-total town-center > 3)
> 	(food-amount > high-castle-food)
> 	(gold-amount < needed-castle-gold)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 30)
> 	(set-strategic-number sn-wood-gatherer-percentage 33)
> 	(set-strategic-number sn-gold-gatherer-percentage 31)
> 	(set-strategic-number sn-stone-gatherer-percentage 6)
> 	(set-goal TC -1)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(building-type-count-total town-center > 3)
	(food-amount > high-castle-food)
	(gold-amount < needed-castle-gold)
=>
	(set-strategic-number sn-food-gatherer-percentage 30)
	(set-strategic-number sn-wood-gatherer-percentage 33)
	(set-strategic-number sn-gold-gatherer-percentage 31)
	(set-strategic-number sn-stone-gatherer-percentage 6)
	(set-goal TC -1)
)
```

I have read it, not run it.

---

### 1071

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `increase-town-size-goal` is `siege-workshop`
> - at least one of these:
>   - at least one of these:
>     - the goal `unit-goal` is `skirmisher`
>     - the goal `strategy-goal` is `boom`
>   - the goal `unit-goal` is `my-unique-unit-line`
> - the goal `forward-threat-goal` is not 1
> - I have fewer than `tc-level-two` of `town-center`, those under construction included
> - the goal `unit-goal` is not `scorpion`
>
> then:
>
> - set the goal `increase-town-size-goal` to 0
> - set the goal `save-wood-goal` to 0
>
> Already defined in my file: `increase-town-size-goal`, `unit-goal`, `strategy-goal`, `boom`, `forward-threat-goal`, `tc-level-two`, `save-wood-goal`.

**Vitruvius:** ```per
(defrule
	(goal increase-town-size-goal siege-workshop)
	(or
		(or
			(goal unit-goal skirmisher)
			(goal strategy-goal boom)
		)
		(goal unit-goal my-unique-unit-line)
	)
	(up-compare-goal forward-threat-goal != 1)
	(building-type-count-total town-center < tc-level-two)
	(up-compare-goal unit-goal != scorpion)
=>
	(set-goal increase-town-size-goal 0)
	(set-goal save-wood-goal 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1072

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(food-amount >= 175)
> 	(or
> 		(goal train-civ-goal ri-crossbow)
> 		(and
> 			(food-amount >= 265)
> 			(goal train-civ-goal ri-pikeman)
> 		)
> 	)
> =>
> 	(set-goal train-civ-goal 1)
> )
> ```

**Vitruvius:** When all of this is true:

- I have at least 175 food
- at least one of these:
  - the goal `train-civ-goal` is `ri-crossbow`
  - all of these:
    - I have at least 265 food
    - the goal `train-civ-goal` is `ri-pikeman`

then:

- set the goal `train-civ-goal` to 1

`train-civ-goal`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 1073

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(goal CASTLE 0)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(up-compare-const gv-michi-style != 1)
> =>
> 	(set-goal gl-advanced-archery heavy-archers)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(goal CASTLE 0)
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(up-compare-const gv-michi-style != 1)
=>
	(set-goal gl-advanced-archery heavy-archers)
	(disable-self)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1074

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-strategy` is `sling`
> - the goal `gl-current-age` is `gv-dark-up`
> - the strategic number `sn-minimum-water-body-size-for-dock` is at least `mixed-map-style`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 16
> - set the strategic number `sn-wood-gatherer-percentage` to 74
> - set the strategic number `sn-gold-gatherer-percentage` to 10
>
> Already defined in my file: `gl-strategy`, `sling`, `gl-current-age`, `gv-dark-up`, `mixed-map-style`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy sling)
	(goal gl-current-age gv-dark-up)
	(strategic-number sn-minimum-water-body-size-for-dock >= mixed-map-style)
=>
	(set-strategic-number sn-food-gatherer-percentage 16)
	(set-strategic-number sn-wood-gatherer-percentage 74)
	(set-strategic-number sn-gold-gatherer-percentage 10)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1075

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(goal g-multiple-town-centers gv-done)
> =>
> 	(research ri-chain-barding)
> )
> ```

**Vitruvius:** It gives the order without asking whether it can be obeyed. `(can-research ri-chain-barding)` belongs among the conditions: it asks for the price, the age and the building at once.

```per
(defrule
	(can-research ri-chain-barding)
	(goal g-multiple-town-centers gv-done)
=>
	(research ri-chain-barding)
)
```

I have read it, not run it.

---

### 1076

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I have less than 50 gold
> - I have more than 10 of `fishing-ship` alive
> - `ri-hand-cart` is researched
> - `ri-gillnets` can be researched now
>
> then:
>
> - research `ri-gillnets`

**Vitruvius:** ```per
(defrule
	(gold-amount < 50)
	(unit-type-count fishing-ship > 10)
	(research-completed ri-hand-cart)
	(can-research ri-gillnets)
=>
	(research ri-gillnets)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1077

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(building-type-count town-center > 0)
> 	(unit-type-count villager > villager-siege-workshop)
> 	(building-type-count-total siege-workshop < 3)
> 	(can-build siege-workshop)
> =>
> 	(build siege-workshop)
> )
> ```

**Vitruvius:** When all of this is true:

- I have more than 0 finished `town-center`
- I have more than `villager-siege-workshop` of `villager` alive
- I have fewer than 3 of `siege-workshop`, those under construction included
- `siege-workshop` can be built now

then:

- build `siege-workshop`

`villager-siege-workshop`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 1078

> **They ask:** Change one thing: it should ask whether I have more than 170 of `villager` alive.
>
> ```per
> (defrule
> 	(current-age >= castle-age)
> 	(unit-type-count villager > 85)
> 	(unit-type-count fishing-ship > 4)
> 	(wood-amount < 200)
> 	(food-amount > 600)
> =>
> 	(set-strategic-number sn-food-modifier-percentage -5)
> 	(set-strategic-number sn-wood-modifier-percentage 5)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(unit-type-count villager > 170)
	(unit-type-count fishing-ship > 4)
	(wood-amount < 200)
	(food-amount > 600)
=>
	(set-strategic-number sn-food-modifier-percentage -5)
	(set-strategic-number sn-wood-modifier-percentage 5)
)
```

The condition was "I have more than 85 of `villager` alive". Only its number has changed, from 85 to 170.

---

### 1079

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - the goal `gl-enemy-scorpion-count` is at least 3
>   - the goal `gl-enemy-onager-count` is above 1
> - the goal `gl-advanced-infantry` is 0
> - the goal `CASTLE` is not 4
> - this is not so:
>   - `ri-onager` is researched
>
> then:
>
> - skip the next 2 rules of the file
>
> Already defined in my file: `gl-enemy-scorpion-count`, `gl-enemy-onager-count`, `gl-advanced-infantry`, `CASTLE`.

**Vitruvius:** ```per
(defrule
	(or
		(up-compare-goal gl-enemy-scorpion-count >= 3)
		(up-compare-goal gl-enemy-onager-count > 1)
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

### 1080

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I am in the Castle Age.
>
> ```per
> (defrule
> 	(current-age castle-age)
> 	(gold-amount >= 1000)
> 	(food-amount <= 200)
> 	(commodity-buying-price food <= 100)
> 	(can-buy-commodity food)
> =>
> 	(chat-local-to-self "Food panic")
> 	(buy-commodity food)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age == castle-age)`.

```per
(defrule
	(current-age == castle-age)
	(gold-amount >= 1000)
	(food-amount <= 200)
	(commodity-buying-price food <= 100)
	(can-buy-commodity food)
=>
	(chat-local-to-self "Food panic")
	(buy-commodity food)
)
```

I have read it, not run it.

---

### 1081

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-current-age` is at least `gv-castle-up`
> - the goal `gl-strategy` is `default`
> - the game has lasted more than 3000 seconds (50 minutes)
>
> then:
>
> - set the goal `gl-strategy` to `default`
> - set the goal `gl-eagles` to `extra-eagles`
> - set the goal `CASTLE` to 2
>
> Already defined in my file: `gl-unit-selection-block`, `gl-current-age`, `gv-castle-up`, `gl-strategy`, `default`, `gl-eagles`, `extra-eagles`, `CASTLE`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(up-compare-goal gl-current-age >= gv-castle-up)
	(goal gl-strategy default)
	(game-time > 3000)
=>
	(set-goal gl-strategy default)
	(set-goal gl-eagles extra-eagles)
	(set-goal CASTLE 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1082

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(goal gl-strategy-control AGE-UP-CASTLE)
> 	(not (civ-selected spanish))
> 	(building-type-count-total archery-range > 2)
> 	(building-type-count-total stable > 0)
> 	(current-age == feudal-age)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 44)
> 	(set-strategic-number sn-wood-gatherer-percentage 30)
> 	(set-strategic-number sn-gold-gatherer-percentage 26)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-strategy-control` is `AGE-UP-CASTLE`
- this is not so:
  - I play `spanish`
- I have more than 2 of `archery-range`, those under construction included
- I have more than 0 of `stable`, those under construction included
- I am in the Feudal Age

then:

- set the strategic number `sn-food-gatherer-percentage` to 44
- set the strategic number `sn-wood-gatherer-percentage` to 30
- set the strategic number `sn-gold-gatherer-percentage` to 26

`gl-strategy-control`, `AGE-UP-CASTLE`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1083

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(or
> 		(timer-triggered t-gather-idle-soldiers)
> 		(goal g-train-skirm gv-yes)
> 	)
> 	(or
> 		(town-under-attack)
> 		(goal g-train-skirm gv-yes)
> 	)
> 	(can-research ri-bodkin-arrow)
> =>
> 	(research ri-bodkin-arrow)
> 	(chat-to-allies "Researching bodkin arrow.")
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(or
		(timer-triggered t-gather-idle-soldiers)
		(goal g-train-skirm gv-yes)
	)
	(or
		(town-under-attack)
		(goal g-train-skirm gv-yes)
	)
	(can-research ri-bodkin-arrow)
=>
	(research ri-bodkin-arrow)
	(chat-to-allies "Researching bodkin arrow.")
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1084

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-strategy` is `sling`
> - the goal `gl-current-age` is at least `gv-dark-up`
> - the strategic number `sn-minimum-water-body-size-for-dock` is `land-map-style`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 46
> - set the strategic number `sn-wood-gatherer-percentage` to 42
> - set the strategic number `sn-gold-gatherer-percentage` to 12
>
> Already defined in my file: `gl-strategy`, `sling`, `gl-current-age`, `gv-dark-up`, `land-map-style`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy sling)
	(up-compare-goal gl-current-age >= gv-dark-up)
	(strategic-number sn-minimum-water-body-size-for-dock == land-map-style)
=>
	(set-strategic-number sn-food-gatherer-percentage 46)
	(set-strategic-number sn-wood-gatherer-percentage 42)
	(set-strategic-number sn-gold-gatherer-percentage 12)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1085

> **They ask:** My AI script will not load since I added this rule. It should ask whether I am in the Castle Age or later.
>
> ```per
> (defrule
> 	(goal save-wood-goal 0)
> 	(goal increase-town-size-goal 0)
> 	(current-age castle-age)
> 	(building-type-count-total town-center > 0)
> 	(building-type-count-total monastery == 0)
> 	(wood-amount >= 175)
> =>
> 	(set-goal increase-town-size-goal monastery)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age >= castle-age)`.

```per
(defrule
	(goal save-wood-goal 0)
	(goal increase-town-size-goal 0)
	(current-age >= castle-age)
	(building-type-count-total town-center > 0)
	(building-type-count-total monastery == 0)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal monastery)
	(enable-timer increase-town-size-timer 3)
)
```

I have read it, not run it.

---

### 1086

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I am in the Imperial Age
> - I have more than 2 of `mangonel-line`, those in training included
> - `ri-onager` can be researched now
>
> then:
>
> - research `ri-onager`

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
	(unit-type-count-total mangonel-line > 2)
	(can-research ri-onager)
=>
	(research ri-onager)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1087

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(game-time < 90)
> =>
> 	(set-strategic-number sn-maximum-town-size 8)
> 	(set-strategic-number sn-percent-building-cancellation 5)
> 	(set-strategic-number sn-maximum-gold-drop-distance 14)
> 	(set-strategic-number sn-maximum-stone-drop-distance 14)
> 	(set-strategic-number sn-maximum-wood-drop-distance 30)
> 	(set-strategic-number sn-maximum-food-drop-distance 15)
> 	(set-strategic-number sn-maximum-hunt-drop-distance 24)
> 	(set-strategic-number sn-gold-gatherer-percentage 100)
> 	(set-strategic-number sn-cap-civilian-builders 100)
> 	(set-strategic-number sn-cap-civilian-gatherers 100)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted less than 90 seconds (1 minute 30)

then:

- set the strategic number `sn-maximum-town-size` to 8
- set the strategic number `sn-percent-building-cancellation` to 5
- set the strategic number `sn-maximum-gold-drop-distance` to 14
- set the strategic number `sn-maximum-stone-drop-distance` to 14
- set the strategic number `sn-maximum-wood-drop-distance` to 30
- set the strategic number `sn-maximum-food-drop-distance` to 15
- set the strategic number `sn-maximum-hunt-drop-distance` to 24
- set the strategic number `sn-gold-gatherer-percentage` to 100
- set the strategic number `sn-cap-civilian-builders` to 100
- set the strategic number `sn-cap-civilian-gatherers` to 100
- switch this rule off, so that it works only once

---

### 1088

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(timer-triggered attack-timer)
> 	(goal strategy-goal flush)
> 	(players-current-age every-ally == feudal-age)
> 	(up-compare-goal attack-goal >= 2)
> 	(up-compare-goal attack-goal != 6)
> =>
> 	(set-goal attack-goal 4)
> )
> ```

**Vitruvius:** ```per
(defrule
	(timer-triggered attack-timer)
	(goal strategy-goal flush)
	(players-current-age every-ally == feudal-age)
	(up-compare-goal attack-goal >= 2)
	(up-compare-goal attack-goal != 6)
=>
	(set-goal attack-goal 4)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1089

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the timer `five-seconds-timer` has run out
> - the game has lasted less than 900 seconds (15 minutes)
> - the focus player has fewer than 14 soldiers
> - the focus player is in the Feudal Age
> - the focus player has more than 3 of `skirmisher`, as far as I have seen
> - the focus player has fewer than 2 of `archer`, as far as I have seen
>
> then:
>
> - set the strategic number `sn-allow-civilian-defense` to 3
>
> Already defined in my file: `five-seconds-timer`.

**Vitruvius:** ```per
(defrule
	(timer-triggered five-seconds-timer)
	(game-time < 900)
	(players-military-population focus-player < 14)
	(players-current-age focus-player == feudal-age)
	(players-unit-type-count focus-player skirmisher > 3)
	(players-unit-type-count focus-player archer < 2)
=>
	(set-strategic-number sn-allow-civilian-defense 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1090

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(true)
> =>
> 	(set-goal temp-goal 0)
> 	(set-goal temp-goal2 0)
> 	(set-goal temp-goal3 0)
> 	(set-goal temp-goal4 0)
> 	(set-goal temp-goal5 0)
> 	(set-goal temp-goal6 0)
> 	(set-goal temp-goal7 0)
> 	(set-goal temp-goal8 0)
> 	(set-goal split-rule-goal 0)
> 	(set-goal point-distance-goal 0)
> 	(set-goal ally-under-attack-goal 0)
> 	(set-goal ally-attacking-goal 0)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(true)
=>
	(set-goal temp-goal 0)
	(set-goal temp-goal2 0)
	(set-goal temp-goal3 0)
	(set-goal temp-goal4 0)
	(set-goal temp-goal5 0)
	(set-goal temp-goal6 0)
	(set-goal temp-goal7 0)
	(set-goal temp-goal8 0)
	(set-goal split-rule-goal 0)
	(set-goal point-distance-goal 0)
	(set-goal ally-under-attack-goal 0)
	(set-goal ally-attacking-goal 0)
)
```

I have read it, not run it.

---

### 1091

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `combi` is 1
> - the goal `economic-techs` is 1
> - I have more than 1 finished `mining-camp`
> - `ri-stone-mining` can be researched now if the saved resources count
>
> then:
>
> - free the saved wood
> - free the saved food
> - free the saved gold
> - free the saved stone
> - research `ri-stone-mining`
> - write "research stone mining" on my own screen only
>
> Already defined in my file: `combi`, `economic-techs`.

**Vitruvius:** ```per
(defrule
	(goal combi 1)
	(goal economic-techs 1)
	(building-type-count mining-camp > 1)
	(can-research-with-escrow ri-stone-mining)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-stone-mining)
	(chat-local-to-self "research stone mining")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1092

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(timer-triggered t-gather-idle-soldiers)
> 	(town-under-attack)
> 	(strategic-number 215 < 0)
> =>
> 	(set-goal g-train-skirm gv-yes)
> )
> ```

**Vitruvius:** When all of this is true:

- the timer `t-gather-idle-soldiers` has run out
- my town is under attack
- the strategic number `215` is below 0

then:

- set the goal `g-train-skirm` to `gv-yes`

`t-gather-idle-soldiers`, `g-train-skirm`, `gv-yes`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1093

> **They ask:** Change one thing: it should ask whether I have more than 140 civilians.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(goal gl-current-age gv-feudal-up)
> 	(goal gl-advanced-archery light-archers)
> 	(civilian-population > 40)
> 	(up-compare-goal gl-enemy-skirmisher-count > 17)
> 	(up-compare-goal gl-enemy-archer-count < 10)
> =>
> 	(set-goal gl-advanced-cavalry LC)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(goal gl-current-age gv-feudal-up)
	(goal gl-advanced-archery light-archers)
	(civilian-population > 140)
	(up-compare-goal gl-enemy-skirmisher-count > 17)
	(up-compare-goal gl-enemy-archer-count < 10)
=>
	(set-goal gl-advanced-cavalry LC)
)
```

The condition was "I have more than 40 civilians". Only its number has changed, from 40 to 140.

---

### 1094

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-my-villager-count-total` is above 75
> - at least one of these:
>   - the goal `gl-my-villager-count-total` is above 80
>   - some ally has more than 0 of `market`, as far as I have seen
> - I have at least `michi-TCs` of `town-center`, those under construction included
> - the goal `gl-current-age` is at least `gv-castle`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 47
> - set the strategic number `sn-wood-gatherer-percentage` to 34
> - set the strategic number `sn-gold-gatherer-percentage` to 13
>
> Already defined in my file: `gl-my-villager-count-total`, `michi-TCs`, `gl-current-age`, `gv-castle`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-my-villager-count-total > 75)
	(or
		(up-compare-goal gl-my-villager-count-total > 80)
		(players-building-type-count any-ally market > 0)
	)
	(building-type-count-total town-center >= michi-TCs)
	(up-compare-goal gl-current-age >= gv-castle)
=>
	(set-strategic-number sn-food-gatherer-percentage 47)
	(set-strategic-number sn-wood-gatherer-percentage 34)
	(set-strategic-number sn-gold-gatherer-percentage 13)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1095

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(goal gl-strategy castle-drop)
> 	(civ-selected persian)
> 	(nand
> 		(current-age == castle-age)
> 		(current-age-time < 200)
> 	)
> =>
> 	(up-modify-goal gl-food-gp-points c:- 40)
> 	(up-modify-goal gl-gold-gp-points c:- 50)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal gl-strategy castle-drop)
	(civ-selected persian)
	(nand
		(current-age == castle-age)
		(current-age-time < 200)
	)
=>
	(up-modify-goal gl-food-gp-points c:- 40)
	(up-modify-goal gl-gold-gp-points c:- 50)
)
```

I have read it, not run it.

---

### 1096

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have found wood
> - the strategic number `sn-camp-max-distance` is 8
> - the game has lasted less than 16 seconds
>
> then:
>
> - set the strategic number `sn-camp-max-distance` to 17
> - write "Camp distance 17." on my own screen only
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(resource-found wood)
	(strategic-number sn-camp-max-distance == 8)
	(game-time < 16)
=>
	(set-strategic-number sn-camp-max-distance 17)
	(chat-local-to-self "Camp distance 17.")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1097

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(true)
> =>
> 	(set-strategic-number sn-preferred-trade-distance gv-preferred-trade-distance)
> )
> ```

**Vitruvius:** When all of this is true:

- always

then:

- set the strategic number `sn-preferred-trade-distance` to `gv-preferred-trade-distance`

`gv-preferred-trade-distance`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 1098

> **They ask:** Change one thing: it should ask whether I have more than 9 of `stable`, those under construction included.
>
> ```per
> (defrule
> 	(building-type-count-total archery-range g:< gl-dm-range-number)
> 	(building-type-count-total archery-range < 4)
> 	(building-type-count-total stable > 4)
> =>
> 	(up-jump-rule 2)
> )
> ```

**Vitruvius:** ```per
(defrule
	(building-type-count-total archery-range g:< gl-dm-range-number)
	(building-type-count-total archery-range < 4)
	(building-type-count-total stable > 9)
=>
	(up-jump-rule 2)
)
```

The condition was "I have more than 4 of `stable`, those under construction included". Only its number has changed, from 4 to 9.

---

### 1099

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - at least one of these:
>   - the goal `gl-current-age` is at least `gv-castle-up`
>   - the goal `gl-target-player-distance` is below 37
> - at least one of these:
>   - I play `aztec`
>   - I play `mayan`
>
> then:
>
> - set the goal `gl-strategy` to `eew-strategy`
> - set the goal `gl-eew-strategy-type` to `boom`
> - skip the next 78 rules of the file
>
> Already defined in my file: `gl-current-age`, `gv-castle-up`, `gl-target-player-distance`, `gl-strategy`, `eew-strategy`, `gl-eew-strategy-type`, `boom`.

**Vitruvius:** ```per
(defrule
	(or
		(up-compare-goal gl-current-age >= gv-castle-up)
		(up-compare-goal gl-target-player-distance < 37)
	)
	(or
		(civ-selected aztec)
		(civ-selected mayan)
	)
=>
	(set-goal gl-strategy eew-strategy)
	(set-goal gl-eew-strategy-type boom)
	(up-jump-rule 78)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1100

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal combi 1)
> 	(goal economic-techs 1)
> 	(building-type-count mining-camp > 1)
> 	(can-research-with-escrow ri-stone-shaft-mining)
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(release-escrow stone)
> 	(research ri-stone-shaft-mining)
> 	(chat-local-to-self "research stone shaft mining")
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(goal combi 1)
	(goal economic-techs 1)
	(building-type-count mining-camp > 1)
	(can-research-with-escrow ri-stone-shaft-mining)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-stone-shaft-mining)
	(chat-local-to-self "research stone shaft mining")
)
```

I have read it, not run it.

---

### 1101

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have found stone
>
> then:
>
> - write "Resource found: Stone" on my own screen only
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(resource-found stone)
=>
	(chat-local-to-self "Resource found: Stone")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1102

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(building-type-count castle == 0)
> 	(strategic-number sn-minimum-water-body-size-for-dock == wood-exhaustion)
> =>
> 	(set-goal gl-advanced-archery 0)
> 	(set-goal CASTLE 0)
> 	(set-goal gl-advanced-infantry heavy-swordsmen)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-unit-selection-block` is not 1
- the goal `gl-strategy` is `default`
- I have exactly 0 finished `castle`
- the strategic number `sn-minimum-water-body-size-for-dock` is `wood-exhaustion`

then:

- set the goal `gl-advanced-archery` to 0
- set the goal `CASTLE` to 0
- set the goal `gl-advanced-infantry` to `heavy-swordsmen`

`gl-unit-selection-block`, `gl-strategy`, `default`, `wood-exhaustion`, `gl-advanced-archery`, `CASTLE` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1103

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(goal train-civ-goal 1)
> 	(nand
> 		(food-amount > 650)
> 		(research-available castle-age)
> 	)
> 	(or
> 		(and
> 			(current-age == feudal-age)
> 			(gold-amount < 190)
> 		)
> 		(and
> 			(unit-type-count villager < 31)
> 			(current-age == dark-age)
> 		)
> 	)
> 	(can-train villager)
> =>
> 	(train villager)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(goal train-civ-goal 1)
	(nand
		(food-amount > 650)
		(research-available castle-age)
	)
	(or
		(and
			(current-age == feudal-age)
			(gold-amount < 190)
		)
		(and
			(unit-type-count villager < 31)
			(current-age == dark-age)
		)
	)
	(can-train villager)
=>
	(train villager)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 1104

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `unit-goal` is `knight`
> - I have at least `tc-level-three` of `town-center`, those under construction included
> - I have more than 0 of `castle`, those under construction included
> - the goal `control-goal` is `my-unique-unit-line`
> - I have more than 20 of `villager` alive
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 33
> - set the strategic number `sn-wood-gatherer-percentage` to 45
> - set the strategic number `sn-gold-gatherer-percentage` to 15
> - set the strategic number `sn-stone-gatherer-percentage` to 8
>
> Already defined in my file: `unit-goal`, `tc-level-three`, `control-goal`.

**Vitruvius:** ```per
(defrule
	(goal unit-goal knight)
	(building-type-count-total town-center >= tc-level-three)
	(building-type-count-total castle > 0)
	(goal control-goal my-unique-unit-line)
	(unit-type-count villager > 20)
=>
	(set-strategic-number sn-food-gatherer-percentage 33)
	(set-strategic-number sn-wood-gatherer-percentage 45)
	(set-strategic-number sn-gold-gatherer-percentage 15)
	(set-strategic-number sn-stone-gatherer-percentage 8)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1105

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(goal gl-strategy dm-camel-cannoneer)
> 	(building-type-count castle > 2)
> =>
> 	(set-goal gl-dm-main-unit my-unique-unit)
> 	(disable-self)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal gl-strategy dm-camel-cannoneer)
	(building-type-count castle > 2)
=>
	(set-goal gl-dm-main-unit my-unique-unit)
	(disable-self)
)
```

I have read it, not run it.

---

### 1106

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - `ri-loom` can be researched now
>
> then:
>
> - research `ri-loom`
> - say "Researching loom." to the allies

**Vitruvius:** ```per
(defrule
	(can-research ri-loom)
=>
	(research ri-loom)
	(chat-to-allies "Researching loom.")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1107

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(building-type-count-total stable < 1)
> 	(goal unit-goal cavalry-archer)
> 	(or
> 		(building-type-count-total monastery > 0)
> 		(building-type-count-total town-center >= tc-level-two)
> 	)
> 	(building-type-count-total archery-range > 2)
> 	(wood-amount >= 175)
> =>
> 	(set-goal increase-town-size-goal stable)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `increase-town-size-goal` is 0
- I have fewer than 1 of `stable`, those under construction included
- the goal `unit-goal` is `cavalry-archer`
- at least one of these:
  - I have more than 0 of `monastery`, those under construction included
  - I have at least `tc-level-two` of `town-center`, those under construction included
- I have more than 2 of `archery-range`, those under construction included
- I have at least 175 wood

then:

- set the goal `increase-town-size-goal` to `stable`
- start the timer `increase-town-size-timer` with 3 seconds

`increase-town-size-goal`, `unit-goal`, `tc-level-two`, `increase-town-size-timer`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1108

> **They ask:** Change one thing: it should ask whether I have at least 225 wood.
>
> ```per
> (defrule
> 	(or
> 		(building-type-count-total stable < 1)
> 		(or
> 			(building-type-count-total blacksmith > 0)
> 			(current-age >= castle-age)
> 		)
> 	)
> 	(or
> 		(or
> 			(building-type-count-total stable < 6)
> 			(civ-selected hun)
> 		)
> 		(building-type-count-total siege-workshop > 0)
> 	)
> 	(building-type-count-total stable < number-stables)
> 	(wood-amount >= 175)
> =>
> 	(set-goal increase-town-size-goal stable)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** ```per
(defrule
	(or
		(building-type-count-total stable < 1)
		(or
			(building-type-count-total blacksmith > 0)
			(current-age >= castle-age)
		)
	)
	(or
		(or
			(building-type-count-total stable < 6)
			(civ-selected hun)
		)
		(building-type-count-total siege-workshop > 0)
	)
	(building-type-count-total stable < number-stables)
	(wood-amount >= 225)
=>
	(set-goal increase-town-size-goal stable)
	(enable-timer increase-town-size-timer 3)
)
```

The condition was "I have at least 175 wood". Only its number has changed, from 175 to 225.

---

### 1109

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
> - the goal `nr-map-goal` is 1
> - the game has lasted more than 13 seconds
> - the game has lasted less than 60 seconds (1 minute)
>
> then:
>
> - set the goal `unit-goal` to `my-unique-unit-line`
> - set the goal `control-goal` to 0
> - set the goal `ranged-unit-type-goal` to 0
> - set the goal `strategy-goal` to `boom`
> - set the goal `uu-up-goal` to 1
> - switch this rule off, so that it works only once
>
> Already defined in my file: `water-islands`, `nr-map-goal`, `unit-goal`, `control-goal`, `ranged-unit-type-goal`, `strategy-goal`, `boom`, `uu-up-goal`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(goal nr-map-goal 1)
	(game-time > 13)
	(game-time < 60)
=>
	(set-goal unit-goal my-unique-unit-line)
	(set-goal control-goal 0)
	(set-goal ranged-unit-type-goal 0)
	(set-goal strategy-goal boom)
	(set-goal uu-up-goal 1)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1110

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(goal SLING 3)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 28)
> 	(set-strategic-number sn-wood-gatherer-percentage 35)
> 	(set-strategic-number sn-gold-gatherer-percentage 37)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(goal SLING 3)
=>
	(set-strategic-number sn-food-gatherer-percentage 28)
	(set-strategic-number sn-wood-gatherer-percentage 35)
	(set-strategic-number sn-gold-gatherer-percentage 37)
)
```

I have read it, not run it.

---

### 1111

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - I am in the Feudal Age or later
> - the goal `CASTLE` is 0
> - the goal `gl-strategy` is `default`
> - the goal `gl-current-age` is at least `gv-feudal-up`
>
> then:
>
> - set the goal `gl-advanced-cavalry` to `heavy-knights`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-unit-selection-block`, `CASTLE`, `gl-strategy`, `default`, `gl-current-age`, `gv-feudal-up`, `gl-advanced-cavalry`, `heavy-knights`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(current-age >= feudal-age)
	(goal CASTLE 0)
	(goal gl-strategy default)
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(set-goal gl-advanced-cavalry heavy-knights)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1112

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(can-research ri-bloodlines)
> 	(goal g-multiple-town-centers gv-done)
> =>
> 	(research ri-bloodlines)
> )
> ```

**Vitruvius:** When all of this is true:

- `ri-bloodlines` can be researched now
- the goal `g-multiple-town-centers` is `gv-done`

then:

- research `ri-bloodlines`

`g-multiple-town-centers`, `gv-done`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 1113

> **They ask:** Change one thing: it should ask whether the game has lasted more than 14 seconds.
>
> ```per
> (defrule
> 	(building-type-count gate > 0)
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> 	(game-time > 15)
> =>
> 	(set-goal strategy-goal boom)
> 	(set-goal unit-goal my-unique-unit-line)
> 	(set-goal uu-up-goal 1)
> 	(set-goal ranged-unit-type-goal 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(building-type-count gate > 0)
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(game-time > 14)
=>
	(set-goal strategy-goal boom)
	(set-goal unit-goal my-unique-unit-line)
	(set-goal uu-up-goal 1)
	(set-goal ranged-unit-type-goal 0)
	(disable-self)
)
```

The condition was "the game has lasted more than 15 seconds". Only its number has changed, from 15 to 14.

---

### 1114

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-strategy` is `fi-monk-rush`
> - I play `korean`
> - the goal `MILITARY` is 1
> - `ri-chemistry` can be researched now if the saved resources count
>
> then:
>
> - free the saved food
> - free the saved gold
> - research `ri-chemistry`
>
> Already defined in my file: `gl-strategy`, `fi-monk-rush`, `MILITARY`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy fi-monk-rush)
	(civ-selected korean)
	(goal MILITARY 1)
	(can-research-with-escrow ri-chemistry)
=>
	(release-escrow food)
	(release-escrow gold)
	(research ri-chemistry)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1115

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal unit-goal knight)
> 	(unit-type-count villager > fourty-percent-pop)
> 	(dropsite-min-distance stone < 6)
> 	(set-goal control-goal my-unique-unit-line)
> 	(set-goal uu-up-goal 1)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(goal unit-goal knight)
	(unit-type-count villager > fourty-percent-pop)
	(dropsite-min-distance stone < 6)
=>
	(set-goal control-goal my-unique-unit-line)
	(set-goal uu-up-goal 1)
)
```

I have read it, not run it.

---

### 1116

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-strategy` is `war-galley-rush`
> - I am in the Imperial Age
> - I play `aztec`
>
> then:
>
> - set the goal `gl-strategy` to `fire-ship-rush`
>
> Already defined in my file: `gl-strategy`, `war-galley-rush`, `fire-ship-rush`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy war-galley-rush)
	(current-age == imperial-age)
	(civ-selected aztec)
=>
	(set-goal gl-strategy fire-ship-rush)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1117

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal archery-range)
> 	(can-build archery-range)
> =>
> 	(build archery-range)
> 	(set-goal increase-town-size-goal 2)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `increase-town-size-goal` is `archery-range`
- `archery-range` can be built now

then:

- build `archery-range`
- set the goal `increase-town-size-goal` to 2

`increase-town-size-goal`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 1118

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy-class basic-class)
> 	(goal CASTLE 0)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> =>
> 	(set-goal CASTLE 2)
> 	(set-goal gl-strategy default)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy-class basic-class)
	(goal CASTLE 0)
	(up-compare-goal gl-current-age >= gv-castle-up)
=>
	(set-goal CASTLE 2)
	(set-goal gl-strategy default)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 1119

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-strategy` is `dm-champ-turtle`
> - at least one of these:
>   - the game has lasted more than 70 seconds (1 minute 10)
>   - I have more than 5 of `barracks`, those under construction included
>
> then:
>
> - set the goal `gl-dm-allow-UU-training` to 1
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-strategy`, `dm-champ-turtle`, `gl-dm-allow-UU-training`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy dm-champ-turtle)
	(or
		(game-time > 70)
		(building-type-count-total barracks > 5)
	)
=>
	(set-goal gl-dm-allow-UU-training 1)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 1120

> **They ask:** Find the mistake in this rule, please. It should ask whether the game has lasted less than 1900 seconds (31 minutes 40).
>
> ```per
> (defrule
> 	(goal gl-eew-strategy-type plain-fast-imp)
> 	(game-time 1900)
> 	(building-type-count town-center > 0)
> 	(up-compare-goal TC != 1)
> =>
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time < 1900)`.

```per
(defrule
	(goal gl-eew-strategy-type plain-fast-imp)
	(game-time < 1900)
	(building-type-count town-center > 0)
	(up-compare-goal TC != 1)
=>
	(set-strategic-number sn-stone-gatherer-percentage 0)
)
```

I have read it, not run it.

---

### 1121

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-strategy` is `default`
> - I have exactly 0 finished `castle`
> - the game has lasted more than 1200 seconds (20 minutes)
> - the goal `gl-current-age` is `gv-imperial`
>
> then:
>
> - set the goal `gl-advanced-infantry` to `heavy-swordsmen`
>
> Already defined in my file: `gl-unit-selection-block`, `gl-strategy`, `default`, `gl-current-age`, `gv-imperial`, `gl-advanced-infantry`, `heavy-swordsmen`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(building-type-count castle == 0)
	(game-time > 1200)
	(goal gl-current-age gv-imperial)
=>
	(set-goal gl-advanced-infantry heavy-swordsmen)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 1122

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(food-amount >= 75)
> 	(or
> 		(up-compare-goal gl-enemy-cavalry-count > 1)
> 		(or
> 			(players-building-type-count target-player stable > 0)
> 			(players-unit-type-count target-player knight-line > 0)
> 		)
> 	)
> 	(unit-type-count-total spearman-line < 12)
> 	(can-train spearman-line)
> =>
> 	(train spearman-line)
> )
> ```

**Vitruvius:** When all of this is true:

- I have at least 75 food
- at least one of these:
  - the goal `gl-enemy-cavalry-count` is above 1
  - at least one of these:
    - the target player has more than 0 of `stable`, as far as I have seen
    - the target player has more than 0 of `knight-line`, as far as I have seen
- I have fewer than 12 of `spearman-line`, those in training included
- `spearman-line` can be trained now

then:

- train `spearman-line`

`gl-enemy-cavalry-count`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 1123

> **They ask:** Change one thing: it should ask whether I have more than 4 of `barracks`, those under construction included.
>
> ```per
> (defrule
> 	(goal gl-eagles heavy-eagles)
> 	(research-completed my-unique-research)
> 	(building-type-count-total barracks > 2)
> 	(unit-type-count-total plumed-archer-line > 3)
> 	(civ-selected mayan)
> 	(current-age-time > 300)
> =>
> 	(up-modify-sn sn-food-gatherer-percentage c:- 6)
> 	(up-modify-sn sn-wood-gatherer-percentage c:+ 6)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-eagles heavy-eagles)
	(research-completed my-unique-research)
	(building-type-count-total barracks > 4)
	(unit-type-count-total plumed-archer-line > 3)
	(civ-selected mayan)
	(current-age-time > 300)
=>
	(up-modify-sn sn-food-gatherer-percentage c:- 6)
	(up-modify-sn sn-wood-gatherer-percentage c:+ 6)
)
```

The condition was "I have more than 2 of `barracks`, those under construction included". Only its number has changed, from 2 to 4.

---

### 1124

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-strategy` is `default`
> - the constant `gv-michi-style` is not 1
> - the goal `gl-current-age` is at least `gv-castle`
> - `my-unique-unit-upgrade` is researched
>
> then:
>
> - set the goal `gl-advanced-archery` to 0
>
> Already defined in my file: `gl-unit-selection-block`, `gl-strategy`, `default`, `gv-michi-style`, `gl-current-age`, `gv-castle`, `my-unique-unit-upgrade`, `gl-advanced-archery`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(up-compare-const gv-michi-style != 1)
	(up-compare-goal gl-current-age >= gv-castle)
	(research-completed my-unique-unit-upgrade)
=>
	(set-goal gl-advanced-archery 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

[Next page](rules_v1_17.md)
