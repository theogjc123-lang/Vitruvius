# For the next class: real rules of real AIs, to read, write, change and mend, page 14 of 25

### 918

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy-class basic-class)
> 	(up-compare-const gv-maximum-age == imperial-age)
> 	(goal CASTLE 0)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> =>
> 	(set-goal gl-advanced-archery heavy-cannoneers)
> 	(set-goal gl-advanced-cavalry LC)
> 	(set-goal gl-strategy default)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy-class basic-class)
	(up-compare-const gv-maximum-age == imperial-age)
	(goal CASTLE 0)
	(up-compare-goal gl-current-age >= gv-castle-up)
=>
	(set-goal gl-advanced-archery heavy-cannoneers)
	(set-goal gl-advanced-cavalry LC)
	(set-goal gl-strategy default)
	(disable-self)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 919

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-strategy` is `default`
> - the focus player plays `ethiopian`
> - the goal `gl-current-age` is at least `gv-castle-up`
>
> then:
>
> - set the goal `gl-advanced-infantry` to `heavy-swordsmen`
> - set the goal `gl-advanced-cavalry` to 0
>
> Already defined in my file: `gl-unit-selection-block`, `gl-strategy`, `default`, `gl-current-age`, `gv-castle-up`, `gl-advanced-infantry`, `heavy-swordsmen`, `gl-advanced-cavalry`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(players-civ focus-player ethiopian)
	(up-compare-goal gl-current-age >= gv-castle-up)
=>
	(set-goal gl-advanced-infantry heavy-swordsmen)
	(set-goal gl-advanced-cavalry 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 920

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I am before the Imperial Age.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
> 	(or
> 		(current-age imperial-age)
> 		(current-age-time < 900)
> 	)
> =>
> 	(up-jump-rule 11)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age < imperial-age)`.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
	(or
		(current-age < imperial-age)
		(current-age-time < 900)
	)
=>
	(up-jump-rule 11)
)
```

I have read it, not run it.

---

### 921

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-mixed`
> - I am in the Dark Age
> - the game has lasted more than 60 seconds (1 minute)
> - the game has lasted less than 600 seconds (10 minutes)
> - some ally has sent taunt 32
> - the goal `strategy-goal` is `boom`
>
> then:
>
> - mark taunt 32 from the ally just found as heard
> - set the goal `control-goal` to 0
> - set the goal `strategy-goal` to `rush`
> - set the goal `unit-goal` to `archer`
> - set the goal `ranged-unit-type-goal` to `archer`
> - say "xbow rush" to the allies
>
> Already defined in my file: `water-mixed`, `strategy-goal`, `boom`, `control-goal`, `rush`, `unit-goal`, `ranged-unit-type-goal`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
	(current-age == dark-age)
	(game-time > 60)
	(game-time < 600)
	(taunt-detected any-ally 32)
	(goal strategy-goal boom)
=>
	(acknowledge-taunt this-any-ally 32)
	(set-goal control-goal 0)
	(set-goal strategy-goal rush)
	(set-goal unit-goal archer)
	(set-goal ranged-unit-type-goal archer)
	(chat-to-allies "xbow rush")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 922

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(goal gl-advanced-archery light-archers)
> 	(up-compare-const gv-migration == 0)
> 	(up-compare-goal gl-castle-age-style < mangonel-push)
> 	(building-type-count-total town-center < 3)
> =>
> 	(up-modify-goal gl-food-gp-points c:+ 50)
> 	(up-modify-goal gl-wood-gp-points c:+ 80)
> 	(up-modify-goal gl-gold-gp-points c:+ 60)
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-advanced-archery` is `light-archers`
- the constant `gv-migration` is 0
- the goal `gl-castle-age-style` is below `mangonel-push`
- I have fewer than 3 of `town-center`, those under construction included

then:

- add 50 to the goal `gl-food-gp-points`
- add 80 to the goal `gl-wood-gp-points`
- add 60 to the goal `gl-gold-gp-points`
- skip the next rule of the file

`gl-advanced-archery`, `light-archers`, `gv-migration`, `gl-castle-age-style`, `mangonel-push`, `gl-food-gp-points` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 923

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(goal g-enable-auto-resource-distribution gv-yes)
> 	(current-age == feudal-age)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 45)
> 	(set-strategic-number sn-wood-gatherer-percentage 50)
> 	(set-strategic-number sn-gold-gatherer-percentage 5)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> 	(chat-local-to-self "Set gatherer distribution: 45 50 5 0")
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal g-enable-auto-resource-distribution gv-yes)
	(current-age == feudal-age)
=>
	(set-strategic-number sn-food-gatherer-percentage 45)
	(set-strategic-number sn-wood-gatherer-percentage 50)
	(set-strategic-number sn-gold-gatherer-percentage 5)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(chat-local-to-self "Set gatherer distribution: 45 50 5 0")
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 924

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have at least 1500 food
> - at least one of these:
>   - I have less than 200 gold
>   - I have less than 200 wood
> - the market will buy a lot of food from me
>
> then:
>
> - write "excess food" on my own screen only
> - sell a lot of food

**Vitruvius:** ```per
(defrule
	(food-amount >= 1500)
	(or
		(gold-amount < 200)
		(wood-amount < 200)
	)
	(can-sell-commodity food)
=>
	(chat-local-to-self "excess food")
	(sell-commodity food)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 925

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(unit-type-count villager-shepherd == 0)
> 	(unit-type-count villager-hunter < 2)
> 	(research-available ri-loom)
> 	(set-goal force-res-drop-goal -1)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(unit-type-count villager-shepherd == 0)
	(unit-type-count villager-hunter < 2)
	(research-available ri-loom)
=>
	(set-goal force-res-drop-goal -1)
)
```

I have read it, not run it.

---

### 926

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the strategic number `sn-maximum-town-size` is 26
> - this is not so:
>   - enemy buildings stand in my town
> - at least one of these:
>   - I am later than the Castle Age
>   - the goal `g-tsa` is `gv-on`
>
> then:
>
> - set the strategic number `sn-maximum-town-size` to 28
> - write "TS 28." on my own screen only
>
> Already defined in my file: `g-tsa`, `gv-on`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-maximum-town-size == 26)
	(not (enemy-buildings-in-town))
	(or
		(current-age > castle-age)
		(goal g-tsa gv-on)
	)
=>
	(set-strategic-number sn-maximum-town-size 28)
	(chat-local-to-self "TS 28.")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 927

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal split-rule-goal 14)
> =>
> 	(set-strategic-number sn-maximum-town-size 12)
> 	(enable-timer retreat-timer 3)
> 	(set-goal split-rule-goal 0)
> 	(chat-local-to-self "DUC out of fortification fire 2")
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `split-rule-goal` is 14

then:

- set the strategic number `sn-maximum-town-size` to 12
- start the timer `retreat-timer` with 3 seconds
- set the goal `split-rule-goal` to 0
- write "DUC out of fortification fire 2" on my own screen only

`split-rule-goal`, `retreat-timer`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 928

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(up-compare-goal RAM != 0)
> 	(building-type-count-total stable > 1)
> 	(building-type-count-total mining-camp > 1)
> 	(commodity-selling-price stone < 105)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 30)
> 	(set-strategic-number sn-wood-gatherer-percentage 15)
> 	(set-strategic-number sn-gold-gatherer-percentage 40)
> 	(set-strategic-number sn-stone-gatherer-percentage 15)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(up-compare-goal RAM != 0)
	(building-type-count-total stable > 1)
	(building-type-count-total mining-camp > 1)
	(commodity-selling-price stone < 105)
=>
	(set-strategic-number sn-food-gatherer-percentage 30)
	(set-strategic-number sn-wood-gatherer-percentage 15)
	(set-strategic-number sn-gold-gatherer-percentage 40)
	(set-strategic-number sn-stone-gatherer-percentage 15)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 929

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-strategy` is `krush`
> - I have more than 50 civilians
> - at least one of these:
>   - I have more than 2 of `town-center`, those under construction included
>   - I have more than 9 of `knight-line`, those in training included
> - the goal `gl-current-age` is at least `gv-feudal-up`
>
> then:
>
> - set the goal `gl-strategy` to `eles`
> - set the goal `gl-advanced-cavalry` to `heavy-elephants`
>
> Already defined in my file: `gl-unit-selection-block`, `gl-strategy`, `krush`, `gl-current-age`, `gv-feudal-up`, `eles`, `gl-advanced-cavalry`, `heavy-elephants`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy krush)
	(civilian-population > 50)
	(or
		(building-type-count-total town-center > 2)
		(unit-type-count-total knight-line > 9)
	)
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(set-goal gl-strategy eles)
	(set-goal gl-advanced-cavalry heavy-elephants)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 930

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal gl-resources-on-map regular)
> 	(strategic-number sn-minimum_water-body-size-for-dock == land-map-style)
> 	(building-type-count-total farm < 5)
> 	(current-age == dark-age)
> 	(building-type-count-total lumber-camp > 1)
> =>
> 	(set-goal gl-farming 1)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(goal gl-resources-on-map regular)
	(strategic-number sn-minimum-water-body-size-for-dock == land-map-style)
	(building-type-count-total farm < 5)
	(current-age == dark-age)
	(building-type-count-total lumber-camp > 1)
=>
	(set-goal gl-farming 1)
)
```

I have read it, not run it.

---

### 931

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have at least 1500 gold
> - I have at most 200 stone
> - the market will sell me a lot of stone
>
> then:
>
> - write "need stone" on my own screen only
> - buy a lot of stone

**Vitruvius:** ```per
(defrule
	(gold-amount >= 1500)
	(stone-amount <= 200)
	(can-buy-commodity stone)
=>
	(chat-local-to-self "need stone")
	(buy-commodity stone)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 932

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(or
> 		(unit-type-count trebuchet-set > 0)
> 		(up-compare-goal victory-time-goal < 750)
> 	)
> 	(or
> 		(players-building-type-count any-enemy wonder > 0)
> 		(enemy-captured-relics)
> 	)
> 	(up-compare-goal victory-time-goal > 0)
> 	(up-compare-goal victory-time-goal < 1500)
> =>
> 	(set-goal attack-goal 2)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - I have more than 0 of `trebuchet-set` alive
  - the goal `victory-time-goal` is below 750
- at least one of these:
  - some enemy has more than 0 of `wonder`, as far as I have seen
  - the enemy holds all relics
- the goal `victory-time-goal` is above 0
- the goal `victory-time-goal` is below 1500

then:

- set the goal `attack-goal` to 2

`victory-time-goal`, `attack-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 933

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(true)
> =>
> 	(set-goal strategy-goal fast-imp)
> 	(set-goal unit-goal wonder)
> 	(set-goal control-goal wonder)
> )
> ```

**Vitruvius:** ```per
(defrule
	(true)
=>
	(set-goal strategy-goal fast-imp)
	(set-goal unit-goal wonder)
	(set-goal control-goal wonder)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 934

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I play `chinese`
> - I have more than 0 of `sheep` alive
> - I have exactly 0 of `villager-forager` alive
> - the goal `gl-my-villager-count` is below 9
> - I have less than 80 food
>
> then:
>
> - skip the next rule of the file
>
> Already defined in my file: `sheep`, `gl-my-villager-count`.

**Vitruvius:** ```per
(defrule
	(civ-selected chinese)
	(unit-type-count sheep > 0)
	(unit-type-count villager-forager == 0)
	(up-compare-goal gl-my-villager-count < 9)
	(food-amount < 80)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 935

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(strategic-number sn-target_player-number > 0)
> 	(players-building-count target-player > 0)
> 	(goal attack-goal 7)
> 	(timer-triggered attack-timer)
> =>
> 	(set-goal split-rule-goal 12)
> 	(set-goal attack-goal 0)
> )
> ```

**Vitruvius:** `sn-target_player-number` is not a strategic number. It is called `sn-target-player-number`.

```per
(defrule
	(strategic-number sn-target-player-number > 0)
	(players-building-count target-player > 0)
	(goal attack-goal 7)
	(timer-triggered attack-timer)
=>
	(set-goal split-rule-goal 12)
	(set-goal attack-goal 0)
)
```

I have read it, not run it.

---

### 936

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have more than 2 of `town-center`, those under construction included
> - the goal `SLING` is 5
> - the goal `gl-my-villager-count-total` is above 90
> - at least one of these:
>   - `ri-gold-shaft-mining` can be researched now
>   - `ri-stone-shaft-mining` can be researched now
>
> then:
>
> - research `ri-gold-shaft-mining`
> - research `ri-stone-shaft-mining`
>
> Already defined in my file: `SLING`, `gl-my-villager-count-total`.

**Vitruvius:** ```per
(defrule
	(building-type-count-total town-center > 2)
	(goal SLING 5)
	(up-compare-goal gl-my-villager-count-total > 90)
	(or
		(can-research ri-gold-shaft-mining)
		(can-research ri-stone-shaft-mining)
	)
=>
	(research ri-gold-shaft-mining)
	(research ri-stone-shaft-mining)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 937

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-dark-up)
> 	(up-compare-goal gl-current-age <= gv-feudal)
> 	(goal POSITION POCKET)
> 	(map-type migration)
> 	(unit-type-count-total fishing-ship > 9)
> 	(up-compare-goal gl-strategy-type >= FC)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 16)
> 	(set-strategic-number sn-wood-gatherer-percentage 70)
> 	(set-strategic-number sn-gold-gatherer-percentage 14)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is at least `gv-dark-up`
- the goal `gl-current-age` is at most `gv-feudal`
- the goal `POSITION` is `POCKET`
- the map is `migration`
- I have more than 9 of `fishing-ship`, those in training included
- the goal `gl-strategy-type` is at least `FC`

then:

- set the strategic number `sn-food-gatherer-percentage` to 16
- set the strategic number `sn-wood-gatherer-percentage` to 70
- set the strategic number `sn-gold-gatherer-percentage` to 14

`gl-current-age`, `gv-dark-up`, `gv-feudal`, `POSITION`, `POCKET`, `gl-strategy-type` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 938

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal gl-heavy-water-map YES)
> =>
> 	(set-goal gl-dm-water-strategy dm-water-plan)
> 	(up-modify-goal gl-dm-water-strategy c:+ 3)
> 	(set-strategic-number sn-percent-building-cancellation 85)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-heavy-water-map YES)
=>
	(set-goal gl-dm-water-strategy dm-water-plan)
	(up-modify-goal gl-dm-water-strategy c:+ 3)
	(set-strategic-number sn-percent-building-cancellation 85)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 939

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - my stance toward the focus player is ally
> - the focus player is human
> - the focus player has sent taunt 48
> - the goal `SLING` is 0
> - the goal `gl-rush-suitability-on-map` is `GOOD`
>
> then:
>
> - set the goal `gl-DRUSH` to `YES`
>
> Already defined in my file: `SLING`, `gl-rush-suitability-on-map`, `GOOD`, `gl-DRUSH`, `YES`.

**Vitruvius:** ```per
(defrule
	(stance-toward focus-player ally)
	(player-human focus-player)
	(taunt-detected focus-player 48)
	(goal SLING 0)
	(goal gl-rush-suitability-on-map GOOD)
=>
	(set-goal gl-DRUSH YES)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 940

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(goal MILITARY 1)
> 	(soldier-count > 60)
> 	(or
> 		(unit-type-count-total battering-ram-line > 2)
> 		(unit-type-count-total trebuchet-set > 0)
> 	)
> 	(players-military-population target-player < 10)
> 	(players-military-population focus-player < 10)
> 	(strategic-number sn-max-town-size < 255)
> =>
> 	(set-strategic-number sn-max-town-size 255)
> )
> ```

**Vitruvius:** `sn-max-town-size` is not a strategic number. It is called `sn-maximum-town-size`.

```per
(defrule
	(goal MILITARY 1)
	(soldier-count > 60)
	(or
		(unit-type-count-total battering-ram-line > 2)
		(unit-type-count-total trebuchet-set > 0)
	)
	(players-military-population target-player < 10)
	(players-military-population focus-player < 10)
	(strategic-number sn-maximum-town-size < 255)
=>
	(set-strategic-number sn-maximum-town-size 255)
)
```

I have read it, not run it.

---

### 941

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-mixed`
> - the game has lasted more than 13 seconds
> - the game has lasted less than 60 seconds (1 minute)
> - the goal `nr-map-goal` is -1
>
> then:
>
> - set the goal `strategy-goal` to `flush`
> - set the goal `unit-goal` to `archer`
> - set the goal `ranged-unit-type-goal` to `archer`
> - set the goal `control-goal` to 0
> - switch this rule off, so that it works only once
>
> Already defined in my file: `water-mixed`, `nr-map-goal`, `strategy-goal`, `flush`, `unit-goal`, `ranged-unit-type-goal`, `control-goal`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
	(game-time > 13)
	(game-time < 60)
	(goal nr-map-goal -1)
=>
	(set-goal strategy-goal flush)
	(set-goal unit-goal archer)
	(set-goal ranged-unit-type-goal archer)
	(set-goal control-goal 0)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 942

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(up-compare-goal unit-goal != militiaman-line)
> 	(goal control-goal my-unique-unit-line)
> 	(or
> 		(and
> 			(players-unit-type-count focus-player spearman-line > 20)
> 			(unit-type-count trade-cart == 0)
> 		)
> 		(or
> 			(players-unit-type-count focus-player camel-line > 12)
> 			(goal enemy-goal eagle-warrior)
> 		)
> 	)
> 	(unit-type-count villager > fifty-percent-pop)
> 	(building-type-count castle > 0)
> =>
> 	(set-goal unit-goal militiaman-line)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `unit-goal` is not `militiaman-line`
- the goal `control-goal` is `my-unique-unit-line`
- at least one of these:
  - all of these:
    - the focus player has more than 20 of `spearman-line`, as far as I have seen
    - I have exactly 0 of `trade-cart` alive
  - at least one of these:
    - the focus player has more than 12 of `camel-line`, as far as I have seen
    - the goal `enemy-goal` is `eagle-warrior`
- I have more than `fifty-percent-pop` of `villager` alive
- I have more than 0 finished `castle`

then:

- set the goal `unit-goal` to `militiaman-line`
- switch this rule off, so that it works only once

`unit-goal`, `control-goal`, `enemy-goal`, `fifty-percent-pop`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 943

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(or
> 		(current-age > dark-age)
> 		(goal g-age-status gv-advancing-to-feudal)
> 	)
> 	(building-type-count-total mining-camp > 0)
> 	(building-type-count-total barracks < 2)
> 	(can-build barracks)
> =>
> 	(build barracks)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(or
		(current-age > dark-age)
		(goal g-age-status gv-advancing-to-feudal)
	)
	(building-type-count-total mining-camp > 0)
	(building-type-count-total barracks < 2)
	(can-build barracks)
=>
	(build barracks)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 944

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have more than 2 finished `castle`
>
> then:
>
> - set the goal `gl-strategy` to `dm-UU`
> - set the goal `gl-dm-main-unit` to `my-unique-unit`
> - set the goal `gl-dm-stable-number` to 8
> - set the goal `gl-dm-allow-UU-training` to 1
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-strategy`, `dm-UU`, `gl-dm-main-unit`, `gl-dm-stable-number`, `gl-dm-allow-UU-training`.

**Vitruvius:** ```per
(defrule
	(building-type-count castle > 2)
=>
	(set-goal gl-strategy dm-UU)
	(set-goal gl-dm-main-unit my-unique-unit)
	(set-goal gl-dm-stable-number 8)
	(set-goal gl-dm-allow-UU-training 1)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 945

> **They ask:** Find the mistake in this rule, please. It should ask whether the game has lasted less than 240 seconds (4 minutes).
>
> ```per
> (defrule
> 	(game-time 240)
> 	(can-train monk)
> =>
> 	(train monk)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time < 240)`.

```per
(defrule
	(game-time < 240)
	(can-train monk)
=>
	(train monk)
)
```

I have read it, not run it.

---

### 946

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `strategy-goal` is not `boom`
> - the goal `uu-up-goal` is 1
> - the goal `unit-goal` is `my-unique-unit-line`
> - I have more than 1 of `castle`, those under construction included
> - I have more than 20 of `villager` alive
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 44
> - set the strategic number `sn-wood-gatherer-percentage` to 28
> - set the strategic number `sn-gold-gatherer-percentage` to 25
> - set the strategic number `sn-stone-gatherer-percentage` to 3
>
> Already defined in my file: `strategy-goal`, `boom`, `uu-up-goal`, `unit-goal`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal strategy-goal != boom)
	(goal uu-up-goal 1)
	(goal unit-goal my-unique-unit-line)
	(building-type-count-total castle > 1)
	(unit-type-count villager > 20)
=>
	(set-strategic-number sn-food-gatherer-percentage 44)
	(set-strategic-number sn-wood-gatherer-percentage 28)
	(set-strategic-number sn-gold-gatherer-percentage 25)
	(set-strategic-number sn-stone-gatherer-percentage 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 947

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(building-type-count-total mining-camp > 0)
> 	(dropsite-min-distance gold < 4)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 35)
> 	(set-strategic-number sn-wood-gatherer-percentage 43)
> 	(set-strategic-number sn-gold-gatherer-percentage 22)
> 	(set-strategic-number sn-maximum-gold-drop-distance 6)
> 	(set-goal target-system raid)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is at least `gv-feudal-up`
- I have more than 0 of `mining-camp`, those under construction included
- the nearest gold lies less than 4 tiles from a drop site

then:

- set the strategic number `sn-food-gatherer-percentage` to 35
- set the strategic number `sn-wood-gatherer-percentage` to 43
- set the strategic number `sn-gold-gatherer-percentage` to 22
- set the strategic number `sn-maximum-gold-drop-distance` to 6
- set the goal `target-system` to `raid`
- switch this rule off, so that it works only once

`gl-current-age`, `gv-feudal-up`, `target-system`, `raid`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 948

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(goal gl-eagles flush-counter-eagles)
> 	(up-compare-goal gl-eagle-warrior-count-total > 4)
> =>
> 	(set-strategic-number sn-percent-enemy-sighted-response 100)
> 	(set-strategic-number sn-enemy-sighted-response-distance 10)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(goal gl-eagles flush-counter-eagles)
	(up-compare-goal gl-eagle-warrior-count-total > 4)
=>
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-enemy-sighted-response-distance 10)
	(disable-self)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 949

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - at least one of these:
>   - all of these:
>     - I have fewer than 40 military units
>     - some enemy has more than 60 soldiers
>   - at least one of these:
>     - all of these:
>       - I have fewer than 50 military units
>       - some enemy has more than 70 soldiers
>     - at least one of these:
>       - all of these:
>         - I have fewer than 60 military units
>         - some enemy has more than 80 soldiers
>       - all of these:
>         - I have fewer than 70 military units
>         - some enemy has more than 90 soldiers
>
> then:
>
> - set the strategic number `215` to -2

**Vitruvius:** ```per
(defrule
	(or
		(and
			(military-population < 40)
			(players-military-population any-enemy > 60)
		)
		(or
			(and
				(military-population < 50)
				(players-military-population any-enemy > 70)
			)
			(or
				(and
					(military-population < 60)
					(players-military-population any-enemy > 80)
				)
				(and
					(military-population < 70)
					(players-military-population any-enemy > 90)
				)
			)
		)
	)
=>
	(set-strategic-number 215 -2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 950

> **They ask:** My AI script will not load since I added this rule. It should ask whether I have less than 1200 food.
>
> ```per
> (defrule
> 	(food-amount 1200)
> 	(gold-amount > high-castle-gold)
> =>
> 	(up-jump-rule 2)
> )
> ```

**Vitruvius:** `food-amount` lacks its comparison. It has to say how it compares: `(food-amount < 1200)`.

```per
(defrule
	(food-amount < 1200)
	(gold-amount > high-castle-gold)
=>
	(up-jump-rule 2)
)
```

I have read it, not run it.

---

### 951

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - at least one of these:
>   - the game has lasted less than 2100 seconds (35 minutes)
>   - `ri-horse-collar` is open to my civilization and its requirements are met
> - at least one of these:
>   - I have less than 120 food
>   - all of these:
>     - the goal `unit-goal` is not `monk`
>     - all of these:
>       - I have less than 200 food
>       - I have more than 275 gold
> - I have more than 200 gold
> - food costs less than 140 gold at the market
> - the market will sell me a lot of food
>
> then:
>
> - buy a lot of food
> - write "3 Special Saracen Market Rule" on my own screen only
>
> Already defined in my file: `unit-goal`.

**Vitruvius:** ```per
(defrule
	(or
		(game-time < 2100)
		(research-available ri-horse-collar)
	)
	(or
		(food-amount < 120)
		(and
			(up-compare-goal unit-goal != monk)
			(and
				(food-amount < 200)
				(gold-amount > 275)
			)
		)
	)
	(gold-amount > 200)
	(commodity-buying-price food < 140)
	(can-buy-commodity food)
=>
	(buy-commodity food)
	(chat-local-to-self "3 Special Saracen Market Rule")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 952

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(map-type oasis)
> 	(goal SLING 0)
> 	(goal POSITION FLANK)
> 	(goal gl-strategy castle-drop)
> 	(building-type-count castle > 0)
> 	(up-compare-const gv-wall-castle-push == 1)
> 	(goal gl-castle-control placed-forward)
> =>
> 	(set-goal gl-slinging 4001)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the map is `oasis`
- the goal `SLING` is 0
- the goal `POSITION` is `FLANK`
- the goal `gl-strategy` is `castle-drop`
- I have more than 0 finished `castle`
- the constant `gv-wall-castle-push` is 1
- the goal `gl-castle-control` is `placed-forward`

then:

- set the goal `gl-slinging` to 4001
- switch this rule off, so that it works only once

`SLING`, `POSITION`, `FLANK`, `gl-strategy`, `castle-drop`, `gv-wall-castle-push` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 953

> **They ask:** Change one thing: it should ask whether I have more than 3 of `trade-cart` alive.
>
> ```per
> (defrule
> 	(stone-amount < 650)
> 	(civilian-population < 80)
> 	(current-age >= imperial-age)
> 	(building-type-count-total castle == 0)
> 	(gold-amount > 400)
> 	(unit-type-count trade-cart > 4)
> 	(or
> 		(dropsite-min-distance stone > 20)
> 		(dropsite-min-distance stone < 0)
> 	)
> 	(can-buy-commodity stone)
> =>
> 	(buy-commodity stone)
> 	(chat-local-to-self "6")
> )
> ```

**Vitruvius:** ```per
(defrule
	(stone-amount < 650)
	(civilian-population < 80)
	(current-age >= imperial-age)
	(building-type-count-total castle == 0)
	(gold-amount > 400)
	(unit-type-count trade-cart > 3)
	(or
		(dropsite-min-distance stone > 20)
		(dropsite-min-distance stone < 0)
	)
	(can-buy-commodity stone)
=>
	(buy-commodity stone)
	(chat-local-to-self "6")
)
```

The condition was "I have more than 4 of `trade-cart` alive". Only its number has changed, from 4 to 3.

---

### 954

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `increase-town-size-goal` is `university`
> - I have fewer than 1 of `university`, those under construction included
> - `university` can be built now
>
> then:
>
> - build `university`
> - set the goal `increase-town-size-goal` to 2
>
> Already defined in my file: `increase-town-size-goal`.

**Vitruvius:** ```per
(defrule
	(goal increase-town-size-goal university)
	(building-type-count-total university < 1)
	(can-build university)
=>
	(build university)
	(set-goal increase-town-size-goal 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 955

> **They ask:** My AI script will not load since I added this rule. It should ask whether the game has lasted more than 3000 seconds (50 minutes).
>
> ```per
> (defrule
> 	(or
> 		(game-time 3000)
> 		(food-amount > 500)
> 	)
> 	(game-time > 1500)
> 	(unit-type-count villager < 80)
> 	(population-cap >= 200)
> 	(goal strategy-goal sling)
> =>
> 	(set-goal strategy-goal boom)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 3000)`.

```per
(defrule
	(or
		(game-time > 3000)
		(food-amount > 500)
	)
	(game-time > 1500)
	(unit-type-count villager < 80)
	(population-cap >= 200)
	(goal strategy-goal sling)
=>
	(set-goal strategy-goal boom)
)
```

I have read it, not run it.

---

### 956

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I play `turkish`
> - not all of these together:
>   - I have more than 5 of `bombard-cannon`, those in training included
>   - all of these:
>     - `my-unique-research` is open to my civilization and its requirements are met
>     - I have more than 0 finished `castle`
> - I have fewer than 30 of `bombard-cannon`, those in training included
> - `bombard-cannon` can be trained now
>
> then:
>
> - train `bombard-cannon`

**Vitruvius:** ```per
(defrule
	(civ-selected turkish)
	(nand
		(unit-type-count-total bombard-cannon > 5)
		(and
			(research-available my-unique-research)
			(building-type-count castle > 0)
		)
	)
	(unit-type-count-total bombard-cannon < 30)
	(can-train bombard-cannon)
=>
	(train bombard-cannon)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 957

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(goal gl-current-age gv-feudal)
> 	(goal gl-strategy nothing-feudal-boom)
> 	(game-time < 1800)
> 	(gold-amount < 600)
> 	(food-amount >= 150)
> 	(goal gl-nothing-selling-started YES)
> 	(commodity-selling-price food >= 45)
> 	(can-sell-commodity food)
> =>
> 	(sell-commodity food)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is `gv-feudal`
- the goal `gl-strategy` is `nothing-feudal-boom`
- the game has lasted less than 1800 seconds (30 minutes)
- I have less than 600 gold
- I have at least 150 food
- the goal `gl-nothing-selling-started` is `YES`
- the market pays at least 45 gold for food
- the market will buy a lot of food from me

then:

- sell a lot of food

`gl-current-age`, `gv-feudal`, `gl-strategy`, `nothing-feudal-boom`, `gl-nothing-selling-started`, `YES`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 958

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-imperial)
> 	(game-time > 2270)
> 	(civ-selected hun)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 37)
> 	(set-strategic-number sn-wood-gatherer-percentage 30)
> 	(set-strategic-number sn-gold-gatherer-percentage 29)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-imperial)
	(game-time > 2270)
	(civ-selected hun)
=>
	(set-strategic-number sn-food-gatherer-percentage 37)
	(set-strategic-number sn-wood-gatherer-percentage 30)
	(set-strategic-number sn-gold-gatherer-percentage 29)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 959

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the game has lasted less than 1800 seconds (30 minutes)
> - I am in the Castle Age or later
> - I have at least `tc-level-two` of `town-center`, those under construction included
>
> then:
>
> - set the strategic number `sn-town-center-placement` to `lumber-camp`
> - set the strategic number `sn-dropsite-separation-distance` to 10
>
> Already defined in my file: `tc-level-two`.

**Vitruvius:** ```per
(defrule
	(game-time < 1800)
	(current-age >= castle-age)
	(building-type-count-total town-center >= tc-level-two)
=>
	(set-strategic-number sn-town-center-placement lumber-camp)
	(set-strategic-number sn-dropsite-separation-distance 10)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 960

> **They ask:** My AI script will not load since I added this rule. It should ask whether I have at least 1500 wood.
>
> ```per
> (defrule
> 	(wood-amount 1500)
> 	(or
> 		(gold-amount < 200)
> 		(food-amount < 200)
> 	)
> 	(can-sell-commodity wood)
> =>
> 	(chat-local-to-self "Gold panic; sell wood")
> 	(sell-commodity wood)
> )
> ```

**Vitruvius:** `wood-amount` lacks its comparison. It has to say how it compares: `(wood-amount >= 1500)`.

```per
(defrule
	(wood-amount >= 1500)
	(or
		(gold-amount < 200)
		(food-amount < 200)
	)
	(can-sell-commodity wood)
=>
	(chat-local-to-self "Gold panic; sell wood")
	(sell-commodity wood)
)
```

I have read it, not run it.

---

### 961

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I am in the Feudal Age
> - I have at least 500 gold
> - I have at most 100 food
> - food costs at most 100 gold at the market
> - the market will sell me a lot of food
>
> then:
>
> - write "Food panic" on my own screen only
> - buy a lot of food

**Vitruvius:** ```per
(defrule
	(current-age == feudal-age)
	(gold-amount >= 500)
	(food-amount <= 100)
	(commodity-buying-price food <= 100)
	(can-buy-commodity food)
=>
	(chat-local-to-self "Food panic")
	(buy-commodity food)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 962

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
> 	(building-type-count wall-class > 15)
> 	(game-time > 25)
> =>
> 	(set-goal control-goal 0)
> 	(set-goal strategy-goal boom)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-minimum-water-body-size-for-dock` is below `water-mixed`
- I have more than 15 finished `wall-class`
- the game has lasted more than 25 seconds

then:

- set the goal `control-goal` to 0
- set the goal `strategy-goal` to `boom`
- switch this rule off, so that it works only once

`water-mixed`, `control-goal`, `strategy-goal`, `boom`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 963

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I have exactly 0 finished `town-center`
>
> then:
>
> - skip the next 5 rules of the file

**Vitruvius:** ```per
(defrule
	(building-type-count town-center == 0)
=>
	(up-jump-rule 5)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 964

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `g-train-skirm` is `gv-yes`
> - `ri-padded-archer-armor` can be researched now
>
> then:
>
> - research `ri-padded-archer-armor`
> - say "Researching padded archer armor." to the allies
>
> Already defined in my file: `g-train-skirm`, `gv-yes`.

**Vitruvius:** ```per
(defrule
	(goal g-train-skirm gv-yes)
	(can-research ri-padded-archer-armor)
=>
	(research ri-padded-archer-armor)
	(chat-to-allies "Researching padded archer armor.")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 965

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy-class basic-class)
> 	(up-compare-const gv-maximum-age == imperial-age)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(players-civ focus-player gothic)
> 	(goal CASTLE 0)
> =>
> 	(set-goal gl-advanced-archery heavy-cannoneers)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy-class basic-class)
	(up-compare-const gv-maximum-age == imperial-age)
	(up-compare-goal gl-current-age >= gv-castle-up)
	(players-civ focus-player gothic)
	(goal CASTLE 0)
=>
	(set-goal gl-advanced-archery heavy-cannoneers)
)
```

I have read it, not run it.

---

### 966

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have more than `villager-monastery` of `villager` alive
> - at least one of these:
>   - at least one of these:
>     - every enemy plays `indian`
>     - every enemy plays `slavic`
>   - at least one of these:
>     - at least one of these:
>       - every enemy plays `gothic`
>       - every enemy plays `persian`
>     - at least one of these:
>       - every enemy plays `korean`
>       - every enemy plays `chinese`
> - I have fewer than 5 of `monastery`, those under construction included
> - `monastery` can be built now
>
> then:
>
> - build `monastery`
>
> Already defined in my file: `villager-monastery`.

**Vitruvius:** ```per
(defrule
	(unit-type-count villager > villager-monastery)
	(or
		(or
			(players-civ every-enemy indian)
			(players-civ every-enemy slavic)
		)
		(or
			(or
				(players-civ every-enemy gothic)
				(players-civ every-enemy persian)
			)
			(or
				(players-civ every-enemy korean)
				(players-civ every-enemy chinese)
			)
		)
	)
	(building-type-count-total monastery < 5)
	(can-build monastery)
=>
	(build monastery)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 967

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(up-compare-goal gl-current-age <= gv-castle)
> 	(civilian-population < 100)
> 	(up-compare-goal gl-target-player-distance < 40)
> =>
> 	(set-goal gl-strategy ranged-boom-strategy)
> 	(set-goal gl-strategy-aggressiveness-level LOW)
> 	(up-jump-rule 36)
> 	(chat-to-player my-player-number "Switch strategy to enable counters.")
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is at least `gv-feudal-up`
- the goal `gl-current-age` is at most `gv-castle`
- I have fewer than 100 civilians
- the goal `gl-target-player-distance` is below 40

then:

- set the goal `gl-strategy` to `ranged-boom-strategy`
- set the goal `gl-strategy-aggressiveness-level` to `LOW`
- skip the next 36 rules of the file
- say "Switch strategy to enable counters." to my own player

`gl-current-age`, `gv-feudal-up`, `gv-castle`, `gl-target-player-distance`, `gl-strategy`, `ranged-boom-strategy` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 968

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-feudal-up)
> 	(goal gl-strategy default)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 33)
> 	(set-strategic-number sn-wood-gatherer-percentage 44)
> 	(set-strategic-number sn-gold-gatherer-percentage 23)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(goal gl-current-age gv-feudal-up)
	(goal gl-strategy default)
=>
	(set-strategic-number sn-food-gatherer-percentage 33)
	(set-strategic-number sn-wood-gatherer-percentage 44)
	(set-strategic-number sn-gold-gatherer-percentage 23)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 969

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the timer `one-minute-timer` has run out
> - I have less than 1500 food
> - I have less than 1500 wood
> - I have fewer than `fourty-percent-pop` of `villager`, those in training included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 47
> - set the strategic number `sn-wood-gatherer-percentage` to 25
> - set the strategic number `sn-gold-gatherer-percentage` to 25
> - set the strategic number `sn-stone-gatherer-percentage` to 3
>
> Already defined in my file: `one-minute-timer`, `fourty-percent-pop`.

**Vitruvius:** ```per
(defrule
	(timer-triggered one-minute-timer)
	(food-amount < 1500)
	(wood-amount < 1500)
	(unit-type-count-total villager < fourty-percent-pop)
=>
	(set-strategic-number sn-food-gatherer-percentage 47)
	(set-strategic-number sn-wood-gatherer-percentage 25)
	(set-strategic-number sn-gold-gatherer-percentage 25)
	(set-strategic-number sn-stone-gatherer-percentage 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 970

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(game-time < 1200)
> 	(building-type-count dock > 0)
> 	(goal strategy-goal flush)
> 	(or
> 		(or
> 			(map-type mediterranean)
> 			(map-type baltic)
> 		)
> 		(or
> 			(map-type rivers)
> 			(map-type highland)
> 		)
> 	)
> =>
> 	(set-goal enemy-boats-goal 1)
> 	(set-strategic-number sn-dock_training-filter 0)
> )
> ```

**Vitruvius:** `sn-dock_training-filter` is not a strategic number. It is called `sn-dock-training-filter`.

```per
(defrule
	(game-time < 1200)
	(building-type-count dock > 0)
	(goal strategy-goal flush)
	(or
		(or
			(map-type mediterranean)
			(map-type baltic)
		)
		(or
			(map-type rivers)
			(map-type highland)
		)
	)
=>
	(set-goal enemy-boats-goal 1)
	(set-strategic-number sn-dock-training-filter 0)
)
```

I have read it, not run it.

---

### 971

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-tower-defence` is 1
> - at least one of these:
>   - the goal `gl-current-age` is `gv-feudal-up`
>   - the goal `gl-military-percentage` is below 70
>
> then:
>
> - set the strategic number `sn-stone-gatherer-percentage` to 7
>
> Already defined in my file: `gl-tower-defence`, `gl-current-age`, `gv-feudal-up`, `gl-military-percentage`.

**Vitruvius:** ```per
(defrule
	(goal gl-tower-defence 1)
	(or
		(goal gl-current-age gv-feudal-up)
		(up-compare-goal gl-military-percentage < 70)
	)
=>
	(set-strategic-number sn-stone-gatherer-percentage 7)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 972

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(or
> 		(goal gl-strategy fi-monk-rush)
> 		(goal gl-strategy eagle-rush)
> 	)
> 	(building-type-count-total house > 45)
> 	(population-cap <= 200)
> =>
> 	(chat-to-all "Your town has a brand new paint, huh?")
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - the goal `gl-strategy` is `fi-monk-rush`
  - the goal `gl-strategy` is `eagle-rush`
- I have more than 45 of `house`, those under construction included
- the population limit of the game is at most 200

then:

- say "Your town has a brand new paint, huh?" to everyone
- switch this rule off, so that it works only once

`gl-strategy`, `fi-monk-rush`, `eagle-rush`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 973

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(true)
> =>
> 	(set-goal gl-point3-y -1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(true)
=>
	(set-goal gl-point3-y -1)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 974

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `ranged-unit-type-goal` is not 0
>
> then:
>
> - set the goal `ranged-unit-type-goal` to 0
>
> Already defined in my file: `ranged-unit-type-goal`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal ranged-unit-type-goal != 0)
=>
	(set-goal ranged-unit-type-goal 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 975

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy-class basic-class)
> 	(up-compare-goal gl-strategy != default)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(building-type-count-total castle > 1)
> =>
> 	(set-goal gl-strategy default)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy-class basic-class)
	(up-compare-goal gl-strategy != default)
	(up-compare-goal gl-current-age >= gv-castle-up)
	(building-type-count-total castle > 1)
=>
	(set-goal gl-strategy default)
)
```

I have read it, not run it.

---

### 976

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the strategic number `sn-focus-player-number` is what stands in the goal `closest-enemy-goal`
> - I have at least `tc-level-three` of `town-center`, those under construction included
> - at least one of these:
>   - at least one of these:
>     - the focus player plays `briton`
>     - the focus player plays `hun`
>   - at least one of these:
>     - at least one of these:
>       - the focus player plays `mongol`
>       - the focus player plays `mayan`
>     - at least one of these:
>       - the focus player plays `chinese`
>       - the focus player has more than 15 of `archer-line`, as far as I have seen
>
> then:
>
> - set the goal `control-goal` to `my-unique-unit-line`
> - set the goal `uu-up-goal` to 1
>
> Already defined in my file: `closest-enemy-goal`, `tc-level-three`, `control-goal`, `uu-up-goal`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-focus-player-number g:== closest-enemy-goal)
	(building-type-count-total town-center >= tc-level-three)
	(or
		(or
			(players-civ focus-player briton)
			(players-civ focus-player hun)
		)
		(or
			(or
				(players-civ focus-player mongol)
				(players-civ focus-player mayan)
			)
			(or
				(players-civ focus-player chinese)
				(players-unit-type-count focus-player archer-line > 15)
			)
		)
	)
=>
	(set-goal control-goal my-unique-unit-line)
	(set-goal uu-up-goal 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 977

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(civ-selected turkish)
> 	(goal gl-current-age gv-imperial)
> 	(game-time > 2100)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 39)
> 	(set-strategic-number sn-wood-gatherer-percentage 29)
> 	(set-strategic-number sn-gold-gatherer-percentage 28)
> )
> ```

**Vitruvius:** When all of this is true:

- I play `turkish`
- the goal `gl-current-age` is `gv-imperial`
- the game has lasted more than 2100 seconds (35 minutes)

then:

- set the strategic number `sn-food-gatherer-percentage` to 39
- set the strategic number `sn-wood-gatherer-percentage` to 29
- set the strategic number `sn-gold-gatherer-percentage` to 28

`gl-current-age`, `gv-imperial`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 978

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(or
> 		(goal gl-strategy-control HUSKS-CHAMPS)
> 		(goal gl-strategy-control CHAMPS)
> 	)
> 	(can-research-with-escrow ri-champion)
> =>
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(set-escrow-percentage food 0)
> 	(set-escrow-percentage gold 0)
> 	(research ri-champion)
> )
> ```

**Vitruvius:** ```per
(defrule
	(or
		(goal gl-strategy-control HUSKS-CHAMPS)
		(goal gl-strategy-control CHAMPS)
	)
	(can-research-with-escrow ri-champion)
=>
	(release-escrow food)
	(release-escrow gold)
	(set-escrow-percentage food 0)
	(set-escrow-percentage gold 0)
	(research ri-champion)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 979

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `under-attack-goal` is 0
> - the strategic number `sn-maximum-town-size` is below 40
> - some enemy has more than 1 soldiers
> - my town is under attack
>
> then:
>
> - set the goal `under-attack-goal` to 2
> - start the timer `under-attack-timer` with 18 seconds
>
> Already defined in my file: `under-attack-goal`, `under-attack-timer`.

**Vitruvius:** ```per
(defrule
	(goal under-attack-goal 0)
	(strategic-number sn-maximum-town-size < 40)
	(players-military-population any-enemy > 1)
	(town-under-attack)
=>
	(set-goal under-attack-goal 2)
	(enable-timer under-attack-timer 18)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 980

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-dark-up)
> 	(up-compare-goal gl-current-age <= gv-feudal)
> 	(up-compare-goal gl-strategy != saracen-heavy-krush)
> 	(up-compare-goal gl-strategy != eagle-rush)
> 	(up-compare-goal gl-strategy-type >= FC)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 44)
> 	(set-strategic-number sn-wood-gatherer-percentage 42)
> 	(set-strategic-number sn-gold-gatherer-percentage 14)
> 	(disable-self)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-dark-up)
	(up-compare-goal gl-current-age <= gv-feudal)
	(up-compare-goal gl-strategy != saracen-heavy-krush)
	(up-compare-goal gl-strategy != eagle-rush)
	(up-compare-goal gl-strategy-type >= FC)
=>
	(set-strategic-number sn-food-gatherer-percentage 44)
	(set-strategic-number sn-wood-gatherer-percentage 42)
	(set-strategic-number sn-gold-gatherer-percentage 14)
	(disable-self)
)
```

I have read it, not run it.

---

### 981

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the game has lasted more than 60 seconds (1 minute)
> - at least one of these:
>   - I have fewer than 1 of `archery-range`, those under construction included
>   - I have more than 0 of `blacksmith`, those under construction included
> - at least one of these:
>   - at least one of these:
>     - I have fewer than 4 of `archery-range`, those under construction included
>     - I play `hun`
>   - I have more than 0 of `university`, those under construction included
> - I have fewer than `number-archery-ranges` of `archery-range`, those under construction included
> - I have at least 175 wood
>
> then:
>
> - set the goal `increase-town-size-goal` to `archery-range`
> - start the timer `increase-town-size-timer` with 3 seconds
>
> Already defined in my file: `number-archery-ranges`, `increase-town-size-goal`, `increase-town-size-timer`.

**Vitruvius:** ```per
(defrule
	(game-time > 60)
	(or
		(building-type-count-total archery-range < 1)
		(building-type-count-total blacksmith > 0)
	)
	(or
		(or
			(building-type-count-total archery-range < 4)
			(civ-selected hun)
		)
		(building-type-count-total university > 0)
	)
	(building-type-count-total archery-range < number-archery-ranges)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal archery-range)
	(enable-timer increase-town-size-timer 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 982

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(up-compare-goal gl-SCRUSH-CONTROL <= 0)
> 	(unit-type-count scout-cavalry-line >= 5)
> =>
> 	(set-goal gl-SCRUSH-CONTROL SCOUTS-DONE)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-SCRUSH-CONTROL` is at most 0
- I have at least 5 of `scout-cavalry-line` alive

then:

- set the goal `gl-SCRUSH-CONTROL` to `SCOUTS-DONE`
- switch this rule off, so that it works only once

`gl-SCRUSH-CONTROL`, `SCOUTS-DONE`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 983

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal gl-scout-movement-tiles -1)
> =>
> 	(set-goal gl-scout-movement-tiles 15)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-scout-movement-tiles -1)
=>
	(set-goal gl-scout-movement-tiles 15)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 984

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-current-age` is `gv-castle`
> - I have more than 0 of `stable`, those under construction included
> - I have more than 1 of `villager-forager` alive
> - I have fewer than 60 civilians
> - I have exactly 2 of `town-center`, those under construction included
> - the goal `TC` is not 1
>
> then:
>
> - add 3 to the strategic number `sn-food-gatherer-percentage`
> - take 3 from the strategic number `sn-wood-gatherer-percentage`
>
> Already defined in my file: `gl-current-age`, `gv-castle`, `TC`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-castle)
	(building-type-count-total stable > 0)
	(unit-type-count villager-forager > 1)
	(civilian-population < 60)
	(building-type-count-total town-center == 2)
	(up-compare-goal TC != 1)
=>
	(up-modify-sn sn-food-gatherer-percentage c:+ 3)
	(up-modify-sn sn-wood-gatherer-percentage c:- 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

[Next page](rules_v1_15.md)
