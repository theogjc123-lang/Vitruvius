# For the next class: real rules of real AIs, to read, write, change and mend, page 3 of 25

### 140

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I have fewer than 10 of `bombard-tower`, those under construction included.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> 	(research-completed ri-bombard-tower)
> 	(or
> 		(building-type-count-total bombard-tower 10)
> 		(gold-amount > 2500)
> 	)
> 	(unit-type-count trade-cart > 14)
> 	(unit-type-count unpacked-trebuchet > 0)
> 	(population > del-civ-pop)
> 	(can-buy-commodity stone)
> 	(gold-amount >= 900)
> 	(stone-amount < 100)
> 	(commodity-buying-price stone < 400)
> =>
> 	(buy-commodity stone)
> 	(chat-local-to-self "6 buy stone to push with bbt")
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total bombard-tower < 10)`.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(research-completed ri-bombard-tower)
	(or
		(building-type-count-total bombard-tower < 10)
		(gold-amount > 2500)
	)
	(unit-type-count trade-cart > 14)
	(unit-type-count unpacked-trebuchet > 0)
	(population > del-civ-pop)
	(can-buy-commodity stone)
	(gold-amount >= 900)
	(stone-amount < 100)
	(commodity-buying-price stone < 400)
=>
	(buy-commodity stone)
	(chat-local-to-self "6 buy stone to push with bbt")
)
```

I have read it, not run it.

---

### 141

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the timer `one-minute-timer` has run out
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
> - I have more than 1500 food
> - I have more than 1500 wood
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to `pidm-food`
> - set the strategic number `sn-wood-gatherer-percentage` to `pidm-wood`
> - set the strategic number `sn-gold-gatherer-percentage` to `pidm-gold`
> - set the strategic number `sn-stone-gatherer-percentage` to `pidm-stone`
>
> Already defined in my file: `one-minute-timer`, `water-islands`, `pidm-food`, `pidm-wood`, `pidm-gold`, `pidm-stone`.

**Vitruvius:** ```per
(defrule
	(timer-triggered one-minute-timer)
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(food-amount > 1500)
	(wood-amount > 1500)
=>
	(set-strategic-number sn-food-gatherer-percentage pidm-food)
	(set-strategic-number sn-wood-gatherer-percentage pidm-wood)
	(set-strategic-number sn-gold-gatherer-percentage pidm-gold)
	(set-strategic-number sn-stone-gatherer-percentage pidm-stone)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 142

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal train-civ-goal 1)
> 	(current-age == feudal-age)
> 	(or
> 		(goal strategy-goal rush)
> 		(goal strategy-goal boom)
> 	)
> 	(or
> 		(or
> 			(current-age-time < 40)
> 			(food-amount < 760)
> 		)
> 		(starting-age == feudal-age)
> 	)
> 	(can-train villager)
> =>
> 	(train villager)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `train-civ-goal` is 1
- I am in the Feudal Age
- at least one of these:
  - the goal `strategy-goal` is `rush`
  - the goal `strategy-goal` is `boom`
- at least one of these:
  - at least one of these:
    - I have been in this age for less than 40 seconds
    - I have less than 760 food
  - the game began in the Feudal Age
- `villager` can be trained now

then:

- train `villager`

`train-civ-goal`, `strategy-goal`, `rush`, `boom`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 143

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(or
> 		(can-research ri-crop-rotation)
> 		(can-research ri-two-man-saw)
> 	)
> =>
> 	(research ri-crop-rotation)
> 	(research ri-two-man-saw)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(or
		(can-research ri-crop-rotation)
		(can-research ri-two-man-saw)
	)
=>
	(research ri-crop-rotation)
	(research ri-two-man-saw)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 144

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-DRUSH` is `YES`
> - the goal `POSITION` is `POCKET`
>
> then:
>
> - nothing
>
> Already defined in my file: `gl-DRUSH`, `YES`, `POSITION`, `POCKET`.

**Vitruvius:** ```per
(defrule
	(goal gl-DRUSH YES)
	(goal POSITION POCKET)
=>
	(do-nothing)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 145

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(research-completed ri-elite-eagle-warrior)
> 	(current-age-time < 600)
> 	(population < del-civ-pop)
> =>
> 	(release-escrow food)
> 	(release-escrow wood)
> 	(release-escrow gold)
> 	(set-escrow-percentage food 0)
> 	(set-escrow-percentage wood 0)
> 	(set-escrow-percentage gold 0)
> 	(set-goal escrow-purpose-goal 0)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(research-completed ri-elite-eagle-warrior)
	(current-age-time < 600)
	(population < del-civ-pop)
=>
	(release-escrow food)
	(release-escrow wood)
	(release-escrow gold)
	(set-escrow-percentage food 0)
	(set-escrow-percentage wood 0)
	(set-escrow-percentage gold 0)
	(set-goal escrow-purpose-goal 0)
)
```

I have read it, not run it.

---

### 146

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `combi` is 1
> - the goal `dock-techs` is 1
> - at least one of these:
>   - I have more than 0 of `transport-ship` alive
>   - I have more than 2 of `galley-line` alive
> - `ri-careening` can be researched now if the saved resources count
>
> then:
>
> - free the saved wood
> - free the saved food
> - free the saved gold
> - free the saved stone
> - research `ri-careening`
> - write "research careening " on my own screen only
>
> Already defined in my file: `combi`, `dock-techs`.

**Vitruvius:** ```per
(defrule
	(goal combi 1)
	(goal dock-techs 1)
	(or
		(unit-type-count transport-ship > 0)
		(unit-type-count galley-line > 2)
	)
	(can-research-with-escrow ri-careening)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-careening)
	(chat-local-to-self "research careening ")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 147

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(or
> 		(goal split-rule-goal 5)
> 		(goal split-rule-goal 13)
> 	)
> 	(or
> 		(up-compare-goal duc-control-goal < move-target)
> 		(up-compare-goal temp-goal7 g:<= temp-goal8)
> 	)
> =>
> 	(enable-timer attack-timer 5)
> 	(enable-timer reset-units-timer 5)
> 	(enable-timer disable-defend-groups-timer 3)
> 	(set-strategic-number sn-disable-defend-groups 1)
> 	(set-goal split-rule-goal 14)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - the goal `split-rule-goal` is 5
  - the goal `split-rule-goal` is 13
- at least one of these:
  - the goal `duc-control-goal` is below `move-target`
  - the goal `temp-goal7` is at most what stands in the goal `temp-goal8`

then:

- start the timer `attack-timer` with 5 seconds
- start the timer `reset-units-timer` with 5 seconds
- start the timer `disable-defend-groups-timer` with 3 seconds
- set the strategic number `sn-disable-defend-groups` to 1
- set the goal `split-rule-goal` to 14

`split-rule-goal`, `duc-control-goal`, `move-target`, `temp-goal7`, `temp-goal8`, `attack-timer` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 148

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(building-type-count-total siege-workshop > 0)
> 	(building-type-count-total university > 0)
> 	(building-type-count-total monastery < 1)
> 	(can-build monastery)
> =>
> 	(build monastery)
> 	(set-strategic-number sn-maximum-town-size 2)
> )
> ```

**Vitruvius:** ```per
(defrule
	(building-type-count-total siege-workshop > 0)
	(building-type-count-total university > 0)
	(building-type-count-total monastery < 1)
	(can-build monastery)
=>
	(build monastery)
	(set-strategic-number sn-maximum-town-size 2)
	(chat-local-to-self "building")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 149

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I am in the Castle Age or later
> - at least one of these:
>   - my town is under attack
>   - the goal `gl-enemy-units-in-town` is above 4
> - the goal `gl-my-UU-count-total` is below `castle-drop-uu-amount`
> - `my-unique-unit-line` can be trained now
>
> then:
>
> - train `my-unique-unit-line`
>
> Already defined in my file: `gl-enemy-units-in-town`, `gl-my-UU-count-total`, `castle-drop-uu-amount`.

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(or
		(town-under-attack)
		(up-compare-goal gl-enemy-units-in-town > 4)
	)
	(up-compare-goal gl-my-UU-count-total < castle-drop-uu-amount)
	(can-train my-unique-unit-line)
=>
	(train my-unique-unit-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 150

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(true)
> =>
> 	(set-strategic-number sn-camp_max-distance 8)
> 	(set-strategic-number sn-initial-exploration-required 0)
> 	(set-strategic-number sn-food-dropsite-distance -1)
> 	(set-strategic-number sn-wood-dropsite-distance -1)
> 	(set-strategic-number sn-stone-dropsite-distance 100)
> 	(set-strategic-number sn-gold-dropsite-distance 35)
> 	(set-strategic-number sn-maximum-food-drop-distance 15)
> 	(set-strategic-number sn-maximum-wood-drop-distance 15)
> 	(set-strategic-number sn-maximum-stone-drop-distance 25)
> 	(set-strategic-number sn-maximum-gold-drop-distance 25)
> 	(set-strategic-number sn-maximum-hunt-drop-distance 15)
> 	(set-strategic-number sn-maximum-fish-boat-drop-distance 15)
> 	(set-strategic-number sn-mill-max-distance 15)
> 	(disable-self)
> )
> ```

**Vitruvius:** `sn-camp_max-distance` is not a strategic number. It is called `sn-camp-max-distance`.

```per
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
	(disable-self)
)
```

I have read it, not run it.

---

### 151

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I am in the Feudal Age or later
> - I have more than 1 of `barracks`, those under construction included
> - I have fewer than 1 of `blacksmith`, those under construction included
> - `blacksmith` can be built now
>
> then:
>
> - build `blacksmith`

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(building-type-count-total barracks > 1)
	(building-type-count-total blacksmith < 1)
	(can-build blacksmith)
=>
	(build blacksmith)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 152

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(warboat-count > 4)
> 	(or
> 		(game-time < 1260)
> 		(warboat-count > 7)
> 	)
> 	(or
> 		(game-time < 1620)
> 		(warboat-count > 15)
> 	)
> 	(or
> 		(game-time < 2000)
> 		(warboat-count > 21)
> 	)
> 	(or
> 		(or
> 			(game-time < 2400)
> 			(strategic-number sn-minimum-water-body-size-for-dock == water-mixed)
> 		)
> 		(warboat-count > 30)
> 	)
> =>
> 	(set-goal attack-goal 6)
> )
> ```

**Vitruvius:** When all of this is true:

- I have more than 4 warships
- at least one of these:
  - the game has lasted less than 1260 seconds (21 minutes)
  - I have more than 7 warships
- at least one of these:
  - the game has lasted less than 1620 seconds (27 minutes)
  - I have more than 15 warships
- at least one of these:
  - the game has lasted less than 2000 seconds (33 minutes 20)
  - I have more than 21 warships
- at least one of these:
  - at least one of these:
    - the game has lasted less than 2400 seconds (40 minutes)
    - the strategic number `sn-minimum-water-body-size-for-dock` is `water-mixed`
  - I have more than 30 warships

then:

- set the goal `attack-goal` to 6

`water-mixed`, `attack-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 153

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(starting-age < post-imperial-age)
> 	(up-compare-goal gl-dm-food-to-sell > 0)
> =>
> 	(set-goal gl-dm-food-to-sell 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(starting-age < post-imperial-age)
	(up-compare-goal gl-dm-food-to-sell > 0)
=>
	(set-goal gl-dm-food-to-sell 0)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 154

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `g-age-status` is `gv-feudal-age`
> - I have more than 0 of `blacksmith`, those under construction included
> - at least one of these:
>   - I have more than 0 of `archery-range`, those under construction included
>   - I have more than 0 of `market`, those under construction included
> - I have more than 200 wood
> - I have more than 200 gold
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 65
> - set the strategic number `sn-wood-gatherer-percentage` to 20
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
	(wood-amount > 200)
	(gold-amount > 200)
=>
	(set-strategic-number sn-food-gatherer-percentage 65)
	(set-strategic-number sn-wood-gatherer-percentage 20)
	(set-strategic-number sn-gold-gatherer-percentage 10)
	(set-strategic-number sn-stone-gatherer-percentage 5)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 155

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal g-train-sword gv-yes)
> 	(goal g-time-to-train gv-ttt-sword)
> 	(can-train militiaman-line)
> =>
> 	(train militiaman-line)
> 	(set-goal g-time-to-train gv-ttt-spear)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal g-train-sword gv-yes)
	(goal g-time-to-train gv-ttt-sword)
	(can-train militiaman-line)
=>
	(train militiaman-line)
	(set-goal g-time-to-train gv-ttt-spear)
)
```

I have read it, not run it.

---

### 156

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-current-age` is `gv-castle`
> - the goal `gl-my-villager-count-total` is above 75
> - I have more than 2 of `town-center`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 45
> - set the strategic number `sn-wood-gatherer-percentage` to 30
> - set the strategic number `sn-gold-gatherer-percentage` to 25
>
> Already defined in my file: `gl-current-age`, `gv-castle`, `gl-my-villager-count-total`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-castle)
	(up-compare-goal gl-my-villager-count-total > 75)
	(building-type-count-total town-center > 2)
=>
	(set-strategic-number sn-food-gatherer-percentage 45)
	(set-strategic-number sn-wood-gatherer-percentage 30)
	(set-strategic-number sn-gold-gatherer-percentage 25)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 157

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(up-compare-goal gl-my-villager-count < 57)
> 	(up-compare-goal gl-military-percentage3 > 70)
> 	(up-compare-goal gl-pair-player-military > 23)
> 	(or
> 		(up-compare-goal gl-closest-enemy-military < 10)
> 		(up-compare-goal gl-pair-player-military > 30)
> 	)
> 	(up-compare-goal gl-closest-enemy-military < 16)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-my-villager-count` is below 57
- the goal `gl-military-percentage3` is above 70
- the goal `gl-pair-player-military` is above 23
- at least one of these:
  - the goal `gl-closest-enemy-military` is below 10
  - the goal `gl-pair-player-military` is above 30
- the goal `gl-closest-enemy-military` is below 16

then:

- skip the next rule of the file

`gl-my-villager-count`, `gl-military-percentage3`, `gl-pair-player-military`, `gl-closest-enemy-military`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 158

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(or
> 		(goal nr-map-goal 1)
> 		(building-type-count gate > 0)
> 	)
> 	(random-number >= 40)
> 	(goal strategy-goal rush)
> 	(goal unit-goal knight)
> 	(game-time > 60)
> =>
> 	(set-goal strategy-goal boom)
> 	(set-goal control-goal 0)
> 	(set-goal ranged-unit-type-goal 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(or
		(goal nr-map-goal 1)
		(building-type-count gate > 0)
	)
	(random-number >= 40)
	(goal strategy-goal rush)
	(goal unit-goal knight)
	(game-time > 60)
=>
	(set-goal strategy-goal boom)
	(set-goal control-goal 0)
	(set-goal ranged-unit-type-goal 0)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 159

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the game has lasted less than 600 seconds (10 minutes)
>
> then:
>
> - skip the next 14 rules of the file

**Vitruvius:** ```per
(defrule
	(game-time < 600)
=>
	(up-jump-rule 14)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 160

> **They ask:** My AI script will not load since I added this rule. It should ask whether I have at least `tc-level-two` of `town-center`, those under construction included.
>
> ```per
> (defrule
> 	(goal train-civ-goal 1)
> 	(building-type-count-total town-center tc-level-two)
> 	(gold-amount > 250)
> 	(food-amount < 50)
> 	(civilian-population < max-civ)
> 	(civilian-population < 85)
> 	(commodity-buying-price food < 150)
> 	(can-buy-commodity food)
> =>
> 	(buy-commodity food)
> 	(chat-local-to-self "3 buy food for villagers")
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total town-center >= tc-level-two)`.

```per
(defrule
	(goal train-civ-goal 1)
	(building-type-count-total town-center >= tc-level-two)
	(gold-amount > 250)
	(food-amount < 50)
	(civilian-population < max-civ)
	(civilian-population < 85)
	(commodity-buying-price food < 150)
	(can-buy-commodity food)
=>
	(buy-commodity food)
	(chat-local-to-self "3 buy food for villagers")
)
```

I have read it, not run it.

---

### 161

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-strategy` is `castle-drop`
> - the goal `gl-current-age` is at least `gv-castle-up`
>
> then:
>
> - set the goal `gl-strategy` to `default`
>
> Already defined in my file: `gl-strategy`, `castle-drop`, `gl-current-age`, `gv-castle-up`, `default`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy castle-drop)
	(up-compare-goal gl-current-age >= gv-castle-up)
=>
	(set-goal gl-strategy default)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 162

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(timer-triggered one-minute-timer)
> 	(food-amount < 2500)
> 	(or
> 		(food-amount < 1500)
> 		(unit-type-count-total villager < fourty-percent-pop)
> 	)
> 	(wood-amount > 1500)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 50)
> 	(set-strategic-number sn-wood-gatherer-percentage 10)
> 	(set-strategic-number sn-gold-gatherer-percentage 35)
> 	(set-strategic-number sn-stone-gatherer-percentage 5)
> )
> ```

**Vitruvius:** When all of this is true:

- the timer `one-minute-timer` has run out
- I have less than 2500 food
- at least one of these:
  - I have less than 1500 food
  - I have fewer than `fourty-percent-pop` of `villager`, those in training included
- I have more than 1500 wood

then:

- set the strategic number `sn-food-gatherer-percentage` to 50
- set the strategic number `sn-wood-gatherer-percentage` to 10
- set the strategic number `sn-gold-gatherer-percentage` to 35
- set the strategic number `sn-stone-gatherer-percentage` to 5

`one-minute-timer`, `fourty-percent-pop`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 163

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(up-compare-goal gl-blacksmith-build-priority >= 0)
> 	(not (can-build blacksmith))
> =>
> 	(set-goal gl-blacksmith-build-priority -1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-blacksmith-build-priority >= 0)
	(not (can-build blacksmith))
=>
	(set-goal gl-blacksmith-build-priority -1)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 164

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the game has lasted less than 1800 seconds (30 minutes)
> - the game has lasted more than 600 seconds (10 minutes)
> - I have been in this age for less than 10 seconds
> - I am in the Imperial Age
> - every enemy is in the Castle Age or earlier
>
> then:
>
> - say "What's up?" to everyone
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(game-time < 1800)
	(game-time > 600)
	(current-age-time < 10)
	(current-age == imperial-age)
	(players-current-age every-enemy <= castle-age)
=>
	(chat-to-all "What's up?")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 165

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(difficulty <= moderate)
> 	(goal combi 1)
> 	(goal university-techs 1)
> 	(or
> 		(building-type-count-total castle > 0)
> 		(building-type-count-total watch-tower-line > 2)
> 	)
> 	(can-research-with-escrow ri-murder-holes)
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(release-escrow stone)
> 	(research ri-murder-holes)
> 	(chat-local-to-self "research murder-holes")
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(difficulty <= moderate)
	(goal combi 1)
	(goal university-techs 1)
	(or
		(building-type-count-total castle > 0)
		(building-type-count-total watch-tower-line > 2)
	)
	(can-research-with-escrow ri-murder-holes)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-murder-holes)
	(chat-local-to-self "research murder-holes")
)
```

I have read it, not run it.

---

### 166

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-feudal-up`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 39
> - set the strategic number `sn-wood-gatherer-percentage` to 40
> - set the strategic number `sn-gold-gatherer-percentage` to 21
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(set-strategic-number sn-food-gatherer-percentage 39)
	(set-strategic-number sn-wood-gatherer-percentage 40)
	(set-strategic-number sn-gold-gatherer-percentage 21)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 167

> **They ask:** What does this rule do?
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
> 	(can-research ri-fletching)
> =>
> 	(research ri-fletching)
> 	(chat-to-allies "Researching fletching.")
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - the timer `t-gather-idle-soldiers` has run out
  - the goal `g-train-skirm` is `gv-yes`
- at least one of these:
  - my town is under attack
  - the goal `g-train-skirm` is `gv-yes`
- `ri-fletching` can be researched now

then:

- research `ri-fletching`
- say "Researching fletching." to the allies

`t-gather-idle-soldiers`, `g-train-skirm`, `gv-yes`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 168

> **They ask:** Change one thing: it should ask whether I have fewer than 6 of `archery-range`, those under construction included.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> 	(building-type-count-total blacksmith > 0)
> 	(or
> 		(goal strategy-goal rush)
> 		(goal strategy-goal flush)
> 	)
> 	(building-type-count-total archery-range < 4)
> 	(or
> 		(building-type-count-total archery-range < 3)
> 		(building-type-count-total town-center >= tc-level-three)
> 	)
> 	(goal unit-goal archer)
> 	(wood-amount >= 175)
> =>
> 	(set-goal increase-town-size-goal archery-range)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal increase-town-size-goal 0)
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(building-type-count-total blacksmith > 0)
	(or
		(goal strategy-goal rush)
		(goal strategy-goal flush)
	)
	(building-type-count-total archery-range < 6)
	(or
		(building-type-count-total archery-range < 3)
		(building-type-count-total town-center >= tc-level-three)
	)
	(goal unit-goal archer)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal archery-range)
	(enable-timer increase-town-size-timer 3)
)
```

The condition was "I have fewer than 4 of `archery-range`, those under construction included". Only its number has changed, from 4 to 6.

---

### 169

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `increase-town-size-goal` is 0
> - I am in the Feudal Age
> - none of these:
>   - the goal `unit-goal` is `knight`
>   - all of these:
>     - the goal `unit-goal` is `scout-cavalry`
>     - the goal `strategy-goal` is `rush`
> - I have fewer than 1 of `market`, those under construction included
> - I have fewer than 1 of `archery-range`, those under construction included
> - I have more than 0 finished `barracks`
> - I have at least 175 wood
>
> then:
>
> - set the goal `increase-town-size-goal` to `archery-range`
> - start the timer `increase-town-size-timer` with 3 seconds
>
> Already defined in my file: `increase-town-size-goal`, `unit-goal`, `strategy-goal`, `rush`, `increase-town-size-timer`.

**Vitruvius:** ```per
(defrule
	(goal increase-town-size-goal 0)
	(current-age == feudal-age)
	(nor
		(goal unit-goal knight)
		(and
			(goal unit-goal scout-cavalry)
			(goal strategy-goal rush)
		)
	)
	(building-type-count-total market < 1)
	(building-type-count-total archery-range < 1)
	(building-type-count barracks > 0)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal archery-range)
	(enable-timer increase-town-size-timer 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 170

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(not (player-valid focus-player))
> 	(goal TSA 0)
> 	(set-goal gl-enemy-units-in-town 0)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(not (player-valid focus-player))
	(goal TSA 0)
=>
	(set-goal gl-enemy-units-in-town 0)
)
```

I have read it, not run it.

---

### 171

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - at least one of these:
>   - the constant `gv-team-disadvantage` is 1
>   - the game began in the Castle Age or later
> - the population limit of the game is at least 65
>
> then:
>
> - set the goal `gl-strategy` to `castle-drop`
> - set the goal `gl-strategy-type` to `FC2`
> - set the goal `gl-strategy-aggressiveness-level` to `LOW`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gv-team-disadvantage`, `gl-strategy`, `castle-drop`, `gl-strategy-type`, `FC2`, `gl-strategy-aggressiveness-level`, `LOW`.

**Vitruvius:** ```per
(defrule
	(or
		(up-compare-const gv-team-disadvantage == 1)
		(starting-age >= castle-age)
	)
	(population-cap >= 65)
=>
	(set-goal gl-strategy castle-drop)
	(set-goal gl-strategy-type FC2)
	(set-goal gl-strategy-aggressiveness-level LOW)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 172

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock <= mixed-map-style)
> =>
> 	(set-goal POSITION POCKET)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-minimum-water-body-size-for-dock` is at most `mixed-map-style`

then:

- set the goal `POSITION` to `POCKET`
- switch this rule off, so that it works only once

`mixed-map-style`, `POSITION`, `POCKET`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 173

> **They ask:** Change one thing: it should ask whether the game has lasted less than 1300 seconds (21 minutes 40).
>
> ```per
> (defrule
> 	(goal gl-fixed-eco-balancing NO)
> 	(game-time < 1200)
> 	(gold-amount > 1000)
> 	(strategic-number sn-minimum-water-body-size-for-dock >= islands-map-landing-style)
> =>
> 	(up-modify-goal gl-wood-gp-points c:+ 35)
> 	(up-modify-goal gl-food-gp-points c:- 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-fixed-eco-balancing NO)
	(game-time < 1300)
	(gold-amount > 1000)
	(strategic-number sn-minimum-water-body-size-for-dock >= islands-map-landing-style)
=>
	(up-modify-goal gl-wood-gp-points c:+ 35)
	(up-modify-goal gl-food-gp-points c:- 1)
)
```

The condition was "the game has lasted less than 1200 seconds (20 minutes)". Only its number has changed, from 1200 to 1300.

---

### 174

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `TC` is 1
> - I have fewer than 3 of `town-center`, those under construction included
> - at least one of these:
>   - I have more than 3 of `spearman-line`, those in training included
>   - the goal `gl-enemy-strategy` is `KNIGHT-RUSH`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 41
> - set the strategic number `sn-wood-gatherer-percentage` to 39
> - set the strategic number `sn-gold-gatherer-percentage` to 15
>
> Already defined in my file: `TC`, `gl-enemy-strategy`, `KNIGHT-RUSH`.

**Vitruvius:** ```per
(defrule
	(goal TC 1)
	(building-type-count-total town-center < 3)
	(or
		(unit-type-count-total spearman-line > 3)
		(goal gl-enemy-strategy KNIGHT-RUSH)
	)
=>
	(set-strategic-number sn-food-gatherer-percentage 41)
	(set-strategic-number sn-wood-gatherer-percentage 39)
	(set-strategic-number sn-gold-gatherer-percentage 15)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 175

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(unit-type-count monk > 14)
> 	(up-compare-goal TSA >= 1)
> 	(strategic-number sn-minimum_water-body-size-for-dock <= mixed-map-style)
> 	(research-completed ri-theocracy)
> 	(not (goal gl-strategy fi-monk-rush))
> 	(players-building-count target-player > 0)
> =>
> 	(chat-to-all "18 18")
> 	(disable-self)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(unit-type-count monk > 14)
	(up-compare-goal TSA >= 1)
	(strategic-number sn-minimum-water-body-size-for-dock <= mixed-map-style)
	(research-completed ri-theocracy)
	(not (goal gl-strategy fi-monk-rush))
	(players-building-count target-player > 0)
=>
	(chat-to-all "18 18")
	(disable-self)
)
```

I have read it, not run it.

---

### 176

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-dark-up`
> - the goal `gl-current-age` is at most `gv-feudal`
> - I have at least 200 gold
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 56
> - set the strategic number `sn-wood-gatherer-percentage` to 44
> - set the strategic number `sn-gold-gatherer-percentage` to 0
>
> Already defined in my file: `gl-current-age`, `gv-dark-up`, `gv-feudal`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-dark-up)
	(up-compare-goal gl-current-age <= gv-feudal)
	(gold-amount >= 200)
=>
	(set-strategic-number sn-food-gatherer-percentage 56)
	(set-strategic-number sn-wood-gatherer-percentage 44)
	(set-strategic-number sn-gold-gatherer-percentage 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 177

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(current-age == imperial-age)
> 	(wood-amount < 1000)
> 	(food-amount > 3000)
> 	(not (strategic-number sn-wood-gatherer-percentage == 40))
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 30)
> 	(set-strategic-number sn-wood-gatherer-percentage 40)
> 	(set-strategic-number sn-gold-gatherer-percentage 10)
> 	(set-strategic-number sn-stone-gatherer-percentage 10)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Imperial Age
- I have less than 1000 wood
- I have more than 3000 food
- this is not so:
  - the strategic number `sn-wood-gatherer-percentage` is 40

then:

- set the strategic number `sn-food-gatherer-percentage` to 30
- set the strategic number `sn-wood-gatherer-percentage` to 40
- set the strategic number `sn-gold-gatherer-percentage` to 10
- set the strategic number `sn-stone-gatherer-percentage` to 10

---

### 178

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(unit-type-count-total battering-ram-line < 5)
> 	(strategic-number 215 > -1)
> 	(can-train battering-ram-line)
> =>
> 	(train battering-ram-line)
> )
> ```

**Vitruvius:** ```per
(defrule
	(unit-type-count-total battering-ram-line < 5)
	(strategic-number 215 > -1)
	(can-train battering-ram-line)
=>
	(train battering-ram-line)
	(chat-local-to-self "training")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 179

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `attack-goal` is at least 2
> - some human ally has sent taunt 36
>
> then:
>
> - set the goal `attack-goal` to 0
>
> Already defined in my file: `attack-goal`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal attack-goal >= 2)
	(taunt-detected any-human-ally 36)
=>
	(set-goal attack-goal 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 180

> **They ask:** My AI script will not load since I added this rule. It should ask whether I am before the Castle Age.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
> 	(or
> 		(goal unit-goal skirmisher)
> 		(goal unit-goal archer)
> 	)
> 	(current-age castle-age)
> =>
> 	(set-goal strategy-goal rush)
> 	(set-goal unit-goal militiaman-line)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age < castle-age)`.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
	(or
		(goal unit-goal skirmisher)
		(goal unit-goal archer)
	)
	(current-age < castle-age)
=>
	(set-goal strategy-goal rush)
	(set-goal unit-goal militiaman-line)
)
```

I have read it, not run it.

---

### 181

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `escrow-purpose-goal` is `my-unique-unit-line`
> - I have exactly 0 of `female-gold-miner` alive
> - I have exactly 0 of `male-gold-miner` alive
> - I have exactly 0 of `trade-cart` alive
>
> then:
>
> - free the saved food
> - save 0 percent of the food that comes in
>
> Already defined in my file: `escrow-purpose-goal`, `female-gold-miner`, `male-gold-miner`.

**Vitruvius:** ```per
(defrule
	(goal escrow-purpose-goal my-unique-unit-line)
	(unit-type-count female-gold-miner == 0)
	(unit-type-count male-gold-miner == 0)
	(unit-type-count trade-cart == 0)
=>
	(release-escrow food)
	(set-escrow-percentage food 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 182

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(building-type-count-total university < 1)
> 	(can-build university)
> =>
> 	(build university)
> 	(set-strategic-number sn-maximum-town-size 2)
> )
> ```

**Vitruvius:** When all of this is true:

- I have fewer than 1 of `university`, those under construction included
- `university` can be built now

then:

- build `university`
- set the strategic number `sn-maximum-town-size` to 2

---

### 183

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(goal gl-dm-main-unit camel)
> 	(building-type-count castle > 1)
> 	(civ-selected byzantine)
> =>
> 	(set-goal gl-strategy dm-UU-halb)
> 	(set-goal gl-dm-main-unit my-unique-unit)
> 	(set-goal gl-dm-range-number 6)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(goal gl-dm-main-unit camel)
	(building-type-count castle > 1)
	(civ-selected byzantine)
=>
	(set-goal gl-strategy dm-UU-halb)
	(set-goal gl-dm-main-unit my-unique-unit)
	(set-goal gl-dm-range-number 6)
	(disable-self)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 184

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `nr-map-goal` is 1
> - the goal `unit-goal` is `knight`
> - the goal `monk-threat-goal` is 0
> - the game has lasted less than 2400 seconds (40 minutes)
> - this is not so:
>   - `ri-paladin` is researched
>
> then:
>
> - skip the next 2 rules of the file
>
> Already defined in my file: `nr-map-goal`, `unit-goal`, `monk-threat-goal`.

**Vitruvius:** ```per
(defrule
	(goal nr-map-goal 1)
	(goal unit-goal knight)
	(goal monk-threat-goal 0)
	(game-time < 2400)
	(not (research-completed ri-paladin))
=>
	(up-jump-rule 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 185

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(or
> 		(unit-type-count-total monastery-class > relative-6-units)
> 		(goal gl-strategy fi-monk-rush)
> 	)
> =>
> 	(research ri-inquisition)
> )
> ```

**Vitruvius:** It gives the order without asking whether it can be obeyed. `(can-research ri-inquisition)` belongs among the conditions: it asks for the price, the age and the building at once.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle-up)
	(or
		(unit-type-count-total monastery-class > relative-6-units)
		(goal gl-strategy fi-monk-rush)
	)
	(can-research ri-inquisition)
=>
	(research ri-inquisition)
)
```

I have read it, not run it.

---

### 186

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - player 1 has sent taunt 50
>
> then:
>
> - mark taunt 50 from player 1 as heard
> - mark taunt 51 from player 1 as heard
> - mark taunt 55 from player 1 as heard
> - mark taunt 57 from player 1 as heard
> - mark taunt 57 from player 2 as heard

**Vitruvius:** ```per
(defrule
	(taunt-detected 1 50)
=>
	(acknowledge-taunt 1 50)
	(acknowledge-taunt 1 51)
	(acknowledge-taunt 1 55)
	(acknowledge-taunt 1 57)
	(acknowledge-taunt 2 57)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 187

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(true)
> =>
> 	(up-jump-rule 5)
> )
> ```

**Vitruvius:** When all of this is true:

- always

then:

- skip the next 5 rules of the file

---

### 188

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(up-compare-goal gl-eew-strategy-type >= fast-imp)
> 	(goal gl-current-age gv-castle-up)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 43)
> 	(set-strategic-number sn-wood-gatherer-percentage 35)
> 	(set-strategic-number sn-gold-gatherer-percentage 22)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> 	(set-goal gl-eagles extra-eagles)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(up-compare-goal gl-eew-strategy-type >= fast-imp)
	(goal gl-current-age gv-castle-up)
=>
	(set-strategic-number sn-food-gatherer-percentage 43)
	(set-strategic-number sn-wood-gatherer-percentage 35)
	(set-strategic-number sn-gold-gatherer-percentage 22)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(set-goal gl-eagles extra-eagles)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 189

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I play `saracen`
>
> then:
>
> - skip the next 18 rules of the file

**Vitruvius:** ```per
(defrule
	(civ-selected saracen)
=>
	(up-jump-rule 18)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 190

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether the game has lasted more than 16 seconds.
>
> ```per
> (defrule
> 	(game-time 16)
> 	(game-time < 60)
> 	(goal unit-goal knight)
> 	(goal strategy-goal rush)
> =>
> 	(set-goal ranged-unit-type-goal scorpion)
> 	(disable-self)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 16)`.

```per
(defrule
	(game-time > 16)
	(game-time < 60)
	(goal unit-goal knight)
	(goal strategy-goal rush)
=>
	(set-goal ranged-unit-type-goal scorpion)
	(disable-self)
)
```

I have read it, not run it.

---

### 191

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-strategy` is `default`
> - `ri-forced-levy` is researched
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
	(research-completed ri-forced-levy)
	(goal gl-current-age gv-imperial)
=>
	(set-goal gl-advanced-infantry heavy-swordsmen)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 192

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal gl-strategy grush)
> 	(goal gl-current-age gv-feudal-up)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 22)
> 	(set-strategic-number sn-wood-gatherer-percentage 60)
> 	(set-strategic-number sn-gold-gatherer-percentage 18)
> 	(set-strategic-number sn-total-number-explorers 1)
> 	(set-strategic-number sn-number-boat-explore-groups 0)
> 	(up-reset-scouts)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-strategy` is `grush`
- the goal `gl-current-age` is `gv-feudal-up`

then:

- set the strategic number `sn-food-gatherer-percentage` to 22
- set the strategic number `sn-wood-gatherer-percentage` to 60
- set the strategic number `sn-gold-gatherer-percentage` to 18
- set the strategic number `sn-total-number-explorers` to 1
- set the strategic number `sn-number-boat-explore-groups` to 0
- call back the scouting soldiers

`gl-strategy`, `grush`, `gl-current-age`, `gv-feudal-up`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 193

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(up-compare-goal gl-eagles != 0)
> 	(nand
> 		(up-compare-goal TSA >= 1)
> 		(goal gl-castle-age-style mangonel-push)
> 	)
> =>
> 	(set-goal gl-advanced-archery 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-eagles != 0)
	(nand
		(up-compare-goal TSA >= 1)
		(goal gl-castle-age-style mangonel-push)
	)
=>
	(set-goal gl-advanced-archery 0)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 194

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I have at least 275 wood
> - I have less than 100 stone
> - I have exactly 0 of `town-center`, those under construction included
> - the market will sell me a lot of stone
> - I have more than 0 of `villager` alive
>
> then:
>
> - buy a lot of stone

**Vitruvius:** ```per
(defrule
	(wood-amount >= 275)
	(stone-amount < 100)
	(building-type-count-total town-center == 0)
	(can-buy-commodity stone)
	(unit-type-count villager > 0)
=>
	(buy-commodity stone)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 195

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(or
> 		(goal increase-town-size-goal siege-workshop)
> 		(or
> 			(or
> 				(goal increase-town-size-goal barracks)
> 				(goal increase-town-size-goal archery-range)
> 			)
> 			(goal increase-town-size-goal stable)
> 		)
> 	)
> 	(building-type-count-total town-center == 0)
> 	(set-goal increase-town-size-goal 0)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(or
		(goal increase-town-size-goal siege-workshop)
		(or
			(or
				(goal increase-town-size-goal barracks)
				(goal increase-town-size-goal archery-range)
			)
			(goal increase-town-size-goal stable)
		)
	)
	(building-type-count-total town-center == 0)
=>
	(set-goal increase-town-size-goal 0)
)
```

I have read it, not run it.

---

### 196

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - some human player has sent taunt 200
>
> then:
>
> - say "Difficulty has been increased." to everyone
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(taunt-detected any-human 200)
=>
	(chat-to-all "Difficulty has been increased.")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 197

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(game-time < 10)
> 	(goal gl-rush-suitability-on-map GOOD)
> =>
> 	(set-goal gl-strategy ew-boom)
> 	(set-goal gl-strategy-aggressiveness-level HIGH)
> 	(set-goal gl-strategy-type FC2)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted less than 10 seconds
- the goal `gl-rush-suitability-on-map` is `GOOD`

then:

- set the goal `gl-strategy` to `ew-boom`
- set the goal `gl-strategy-aggressiveness-level` to `HIGH`
- set the goal `gl-strategy-type` to `FC2`
- switch this rule off, so that it works only once

`gl-rush-suitability-on-map`, `GOOD`, `gl-strategy`, `ew-boom`, `gl-strategy-aggressiveness-level`, `HIGH` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 198

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(building-type-count wonder == 0)
> 	(unit-type-count-total trebuchet-set < 1)
> 	(can-train trebuchet)
> =>
> 	(train trebuchet)
> )
> ```

**Vitruvius:** ```per
(defrule
	(building-type-count wonder == 0)
	(unit-type-count-total trebuchet-set < 1)
	(can-train trebuchet)
=>
	(train trebuchet)
	(chat-local-to-self "training")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 199

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-strategy` is `default`
> - I have been in this age for less than 300 seconds (5 minutes)
> - at least one of these:
>   - I have more than 1 finished `stable`
>   - the goal `gl-advanced-archery` is not 0
> - the goal `gl-current-age` is `gv-imperial`
> - I have exactly 0 finished `castle`
>
> then:
>
> - skip the next rule of the file
>
> Already defined in my file: `gl-strategy`, `default`, `gl-advanced-archery`, `gl-current-age`, `gv-imperial`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy default)
	(current-age-time < 300)
	(or
		(building-type-count stable > 1)
		(up-compare-goal gl-advanced-archery != 0)
	)
	(goal gl-current-age gv-imperial)
	(building-type-count castle == 0)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 200

> **They ask:** Find the mistake in this rule, please. It should ask whether I have less than 550 gold.
>
> ```per
> (defrule
> 	(or
> 		(up-compare-goal gl-available-wood-amount > 900)
> 		(up-compare-goal gl-available-food-amount > 950)
> 	)
> 	(gold-amount 550)
> =>
> 	(up-modify-goal gl-gold-gp-points c:+ 10)
> )
> ```

**Vitruvius:** `gold-amount` lacks its comparison. It has to say how it compares: `(gold-amount < 550)`.

```per
(defrule
	(or
		(up-compare-goal gl-available-wood-amount > 900)
		(up-compare-goal gl-available-food-amount > 950)
	)
	(gold-amount < 550)
=>
	(up-modify-goal gl-gold-gp-points c:+ 10)
)
```

I have read it, not run it.

---

### 201

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-dark-up`
> - I have fewer than 3 of `mining-camp`, those under construction included
> - the nearest stone lies more than 3 tiles from a drop site
> - `mining-camp` can be built now
>
> then:
>
> - set the strategic number `sn-allow-adjacent-dropsites` to 0
> - build `mining-camp`
>
> Already defined in my file: `gl-current-age`, `gv-dark-up`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-dark-up)
	(building-type-count-total mining-camp < 3)
	(dropsite-min-distance stone > 3)
	(can-build mining-camp)
=>
	(set-strategic-number sn-allow-adjacent-dropsites 0)
	(build mining-camp)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 202

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(goal strategy-goal boom)
> 	(goal unit-goal archer)
> =>
> 	(up-jump-rule 3)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `strategy-goal` is `boom`
- the goal `unit-goal` is `archer`

then:

- skip the next 3 rules of the file

`strategy-goal`, `boom`, `unit-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 203

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-migration-notice` is 1
> - the goal `gl-migration-progress` is above 3
>
> then:
>
> - skip the next 31 rules of the file
>
> Already defined in my file: `gl-migration-notice`, `gl-migration-progress`.

**Vitruvius:** ```per
(defrule
	(goal gl-migration-notice 1)
	(up-compare-goal gl-migration-progress > 3)
=>
	(up-jump-rule 31)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 204

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `g-age-status` is `gv-advancing-to-castle`
> - `castle-age` is open to my civilization and its requirements are met
>
> then:
>
> - say "Age research misfire!" to the allies
> - set the goal `g-age-status` to `gv-feudal-age`
>
> Already defined in my file: `g-age-status`, `gv-advancing-to-castle`, `gv-feudal-age`.

**Vitruvius:** ```per
(defrule
	(goal g-age-status gv-advancing-to-castle)
	(research-available castle-age)
=>
	(chat-to-allies "Age research misfire!")
	(set-goal g-age-status gv-feudal-age)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 205

> **They ask:** My AI script will not load since I added this rule. It should ask whether I have more than 500 food.
>
> ```per
> (defrule
> 	(players-building-type-count any-ally market > 0)
> 	(food-amount 500)
> 	(gold-amount > 400)
> 	(wood-amount < 150)
> =>
> 	(set-goal tribute-goal 4)
> )
> ```

**Vitruvius:** `food-amount` lacks its comparison. It has to say how it compares: `(food-amount > 500)`.

```per
(defrule
	(players-building-type-count any-ally market > 0)
	(food-amount > 500)
	(gold-amount > 400)
	(wood-amount < 150)
=>
	(set-goal tribute-goal 4)
)
```

I have read it, not run it.

---

### 206

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - all of these:
>     - at least one of these:
>       - the game has lasted more than 3000 seconds (50 minutes)
>       - I have more than 500 food
>     - the game has lasted more than 1500 seconds (25 minutes)
>   - at least one of these:
>     - some ally has sent taunt 97
>     - some human ally has sent taunt 33
> - the goal `strategy-goal` is `sling`
>
> then:
>
> - set the goal `strategy-goal` to `fast-imp`
> - say "96I stop slinging now" to the allies
>
> Already defined in my file: `strategy-goal`, `sling`, `fast-imp`.

**Vitruvius:** ```per
(defrule
	(or
		(and
			(or
				(game-time > 3000)
				(food-amount > 500)
			)
			(game-time > 1500)
		)
		(or
			(taunt-detected any-ally 97)
			(taunt-detected any-human-ally 33)
		)
	)
	(goal strategy-goal sling)
=>
	(set-goal strategy-goal fast-imp)
	(chat-to-allies "96I stop slinging now")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 207

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(population >= 180)
> 	(food-amount > 2300)
> 	(gold-amount > 1300)
> 	(wood-amount > 500)
> =>
> 	(set-goal SLING 0)
> 	(set-goal gl-slinging 1002)
> )
> ```

**Vitruvius:** When all of this is true:

- my population is at least 180
- I have more than 2300 food
- I have more than 1300 gold
- I have more than 500 wood

then:

- set the goal `SLING` to 0
- set the goal `gl-slinging` to 1002

`SLING`, `gl-slinging`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 208

> **They ask:** Change one thing: it should ask whether the game has lasted less than 19 seconds.
>
> ```per
> (defrule
> 	(game-time < 20)
> 	(building-type-count-total town-center == 0)
> =>
> 	(enable-timer civ-explore-timer 150)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time < 19)
	(building-type-count-total town-center == 0)
=>
	(enable-timer civ-explore-timer 150)
	(disable-self)
)
```

The condition was "the game has lasted less than 20 seconds". Only its number has changed, from 20 to 19.

---

### 209

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I have fewer than 12 of `trade-cart` alive
> - some ally is still playing
> - `ri-silk-road` can be researched now
>
> then:
>
> - research `ri-silk-road`

**Vitruvius:** ```per
(defrule
	(unit-type-count trade-cart < 12)
	(player-in-game any-ally)
	(can-research ri-silk-road)
=>
	(research ri-silk-road)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 210

> **They ask:** Find the mistake in this rule, please. It should ask whether the game has lasted more than 180 seconds (3 minutes).
>
> ```per
> (defrule
> 	(game-time 180)
> 	(up-compare-const dm-UU-type == anti-infantry-type)
> 	(or
> 		(up-compare-goal gl-enemy-infantry-count > 6)
> 		(up-compare-goal gl-enemy-eagle-count > 7)
> 	)
> =>
> 	(set-goal gl-dm-allow-UU-training 1)
> 	(disable-self)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time > 180)`.

```per
(defrule
	(game-time > 180)
	(up-compare-const dm-UU-type == anti-infantry-type)
	(or
		(up-compare-goal gl-enemy-infantry-count > 6)
		(up-compare-goal gl-enemy-eagle-count > 7)
	)
=>
	(set-goal gl-dm-allow-UU-training 1)
	(disable-self)
)
```

I have read it, not run it.

---

### 211

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-advanced-cavalry` is `LC`
> - I have fewer than 30 of `scout-cavalry-line`, those in training included
> - `scout-cavalry-line` can be trained now
>
> then:
>
> - train `scout-cavalry-line`
>
> Already defined in my file: `gl-advanced-cavalry`, `LC`.

**Vitruvius:** ```per
(defrule
	(goal gl-advanced-cavalry LC)
	(unit-type-count-total scout-cavalry-line < 30)
	(can-train scout-cavalry-line)
=>
	(train scout-cavalry-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

[Next page](rules_v1_04.md)
