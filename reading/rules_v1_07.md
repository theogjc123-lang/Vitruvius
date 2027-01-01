# For the next class: real rules of real AIs, to read, write, change and mend, page 7 of 25

### 423

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(building-type-count castle > 2)
> =>
> 	(set-goal gl-strategy dm-UU-scorpion)
> 	(set-goal gl-dm-workshop-number 6)
> 	(set-goal gl-dm-main-unit my-unique-unit)
> 	(set-goal gl-dm-allow-UU-training 1)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(building-type-count castle > 2)
=>
	(set-goal gl-strategy dm-UU-scorpion)
	(set-goal gl-dm-workshop-number 6)
	(set-goal gl-dm-main-unit my-unique-unit)
	(set-goal gl-dm-allow-UU-training 1)
	(disable-self)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 424

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-feudal-up`
> - I have more than 0 of `monastery`, those under construction included
> - I have more than 0 of `siege-workshop`, those under construction included
> - I have more than 3 of `town-center`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 43
> - set the strategic number `sn-wood-gatherer-percentage` to 34
> - set the strategic number `sn-gold-gatherer-percentage` to 15
> - set the strategic number `sn-stone-gatherer-percentage` to 6
> - set the goal `TC` to -1
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`, `TC`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(building-type-count-total monastery > 0)
	(building-type-count-total siege-workshop > 0)
	(building-type-count-total town-center > 3)
=>
	(set-strategic-number sn-food-gatherer-percentage 43)
	(set-strategic-number sn-wood-gatherer-percentage 34)
	(set-strategic-number sn-gold-gatherer-percentage 15)
	(set-strategic-number sn-stone-gatherer-percentage 6)
	(set-goal TC -1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 425

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(civilian-population > 60)
> 	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
> 	(unit-type-count-total trade-cart < 11)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 21)
> 	(set-strategic-number sn-wood-gatherer-percentage 50)
> 	(set-strategic-number sn-gold-gatherer-percentage 26)
> 	(set-strategic-number sn-stone-gatherer-percentage 3)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(civilian-population > 60)
	(strategic-number sn-minimum-water-body-size-for-dock == water-islands)
	(unit-type-count-total trade-cart < 11)
=>
	(set-strategic-number sn-food-gatherer-percentage 21)
	(set-strategic-number sn-wood-gatherer-percentage 50)
	(set-strategic-number sn-gold-gatherer-percentage 26)
	(set-strategic-number sn-stone-gatherer-percentage 3)
)
```

I have read it, not run it.

---

### 426

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `g-train-skirm` is `gv-yes`
> - `skirmisher-line` can be trained now
>
> then:
>
> - train `skirmisher-line`
>
> Already defined in my file: `g-train-skirm`, `gv-yes`.

**Vitruvius:** ```per
(defrule
	(goal g-train-skirm gv-yes)
	(can-train skirmisher-line)
=>
	(train skirmisher-line)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 427

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(building-type-count dock > 0)
> 	(or
> 		(players-building-type-count any-enemy dock > 0)
> 		(players-unit-type-count any-enemy fishing-ship > 0)
> 	)
> =>
> 	(set-goal enemy-boats-goal 1)
> )
> ```

**Vitruvius:** When all of this is true:

- I have more than 0 finished `dock`
- at least one of these:
  - some enemy has more than 0 of `dock`, as far as I have seen
  - some enemy has more than 0 of `fishing-ship`, as far as I have seen

then:

- set the goal `enemy-boats-goal` to 1

`enemy-boats-goal`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 428

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(current-age >= feudal-age)
> 	(strategic-number 215 > 0)
> 	(goal g-tsa gv-off)
> =>
> 	(set-goal g-tsa gv-on)
> 	(chat-to-allies "We have military superiority.  Starting TSA.")
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(strategic-number 215 > 0)
	(goal g-tsa gv-off)
=>
	(set-goal g-tsa gv-on)
	(chat-to-allies "We have military superiority.  Starting TSA.")
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 429

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I have more than 16 of `mining-camp`, those under construction included
> - the strategic number `sn-dropsite-separation-distance` is below 15
>
> then:
>
> - set the strategic number `sn-dropsite-separation-distance` to 15

**Vitruvius:** ```per
(defrule
	(building-type-count-total mining-camp > 16)
	(strategic-number sn-dropsite-separation-distance < 15)
=>
	(set-strategic-number sn-dropsite-separation-distance 15)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 430

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(or
> 		(and
> 			(goal gl-strategy-class basic-class)
> 			(up-compare-goal gl-current-age >= gv-feudal-up)
> 		)
> 		(goal gl-strategy sling)
> 	)
> 	(set-goal gl-strategy-type default)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(or
		(and
			(goal gl-strategy-class basic-class)
			(up-compare-goal gl-current-age >= gv-feudal-up)
		)
		(goal gl-strategy sling)
	)
=>
	(set-goal gl-strategy-type default)
)
```

I have read it, not run it.

---

### 431

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have fewer than 100 of `villager`, those in training included
> - `villager` can be trained now
>
> then:
>
> - train `villager`

**Vitruvius:** ```per
(defrule
	(unit-type-count-total villager < 100)
	(can-train villager)
=>
	(train villager)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 432

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(or
> 		(taunt-detected any-computer-ally 31)
> 		(taunt-detected any-computer-ally 222)
> 	)
> 	(up-compare-goal temp-goal g:== closest-ally-goal)
> 	(players-population target-player < sixty-percent-pop)
> 	(nand
> 		(up-compare-goal temp-goal7 >= fourty-percent-pop)
> 		(players-population target-player < fourty-percent-pop)
> 	)
> 	(goal team-coordination-goal 1)
> =>
> 	(up-jump-rule 3)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - some computer ally has sent taunt 31
  - some computer ally has sent taunt 222
- the goal `temp-goal` is what stands in the goal `closest-ally-goal`
- the target player has a population of fewer than `sixty-percent-pop`
- not all of these together:
  - the goal `temp-goal7` is at least `fourty-percent-pop`
  - the target player has a population of fewer than `fourty-percent-pop`
- the goal `team-coordination-goal` is 1

then:

- skip the next 3 rules of the file

`temp-goal`, `closest-ally-goal`, `sixty-percent-pop`, `temp-goal7`, `fourty-percent-pop`, `team-coordination-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 433

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal gl-strategy fi-monk-rush)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(unit-type-count-total trebuchet-set > 3)
> 	(civ-selected japanese)
> 	(can-research-with-escrow my-unique-research)
> =>
> 	(release-escrow wood)
> 	(release-escrow gold)
> 	(research my-unique-research)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-strategy fi-monk-rush)
	(up-compare-goal gl-current-age >= gv-castle-up)
	(unit-type-count-total trebuchet-set > 3)
	(civ-selected japanese)
	(can-research-with-escrow my-unique-research)
=>
	(release-escrow wood)
	(release-escrow gold)
	(research my-unique-research)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 434

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the strategic number `sn-enable-training-queue` is 1
> - the strategic number `sn-minimum-water-body-size-for-dock` is at least `mixed-map-style`
> - I have fewer than 2 of `dock`, those under construction included
> - at least one of these:
>   - the goal `gl-strategy` is `sling`
>   - all of these:
>     - the goal `gl-strategy` is `grush`
>     - the goal `POSITION` is `POCKET`
>
> then:
>
> - set the strategic number `sn-enable-training-queue` to 0
>
> Already defined in my file: `mixed-map-style`, `gl-strategy`, `sling`, `grush`, `POSITION`, `POCKET`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-enable-training-queue == 1)
	(strategic-number sn-minimum-water-body-size-for-dock >= mixed-map-style)
	(building-type-count-total dock < 2)
	(or
		(goal gl-strategy sling)
		(and
			(goal gl-strategy grush)
			(goal POSITION POCKET)
		)
	)
=>
	(set-strategic-number sn-enable-training-queue 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 435

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I am in the Castle Age.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
> 	(goal strategy-goal rush)
> 	(goal unit-goal monk)
> 	(current-age castle-age)
> 	(commodity-selling-price stone < 105)
> 	(unit-type-count villager > 20)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 28)
> 	(set-strategic-number sn-wood-gatherer-percentage 28)
> 	(set-strategic-number sn-gold-gatherer-percentage 44)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age == castle-age)`.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(goal strategy-goal rush)
	(goal unit-goal monk)
	(current-age == castle-age)
	(commodity-selling-price stone < 105)
	(unit-type-count villager > 20)
=>
	(set-strategic-number sn-food-gatherer-percentage 28)
	(set-strategic-number sn-wood-gatherer-percentage 28)
	(set-strategic-number sn-gold-gatherer-percentage 44)
	(set-strategic-number sn-stone-gatherer-percentage 0)
)
```

I have read it, not run it.

---

### 436

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-wonder-assault` is `YES`
> - the strategic number `sn-minimum-water-body-size-for-dock` is `land-map-style`
>
> then:
>
> - set the goal `gl-strategy` to `default`
> - set the goal `gl-current-age` to `gv-imperial`
> - set the goal `CASTLE` to 2
>
> Already defined in my file: `gl-wonder-assault`, `YES`, `land-map-style`, `gl-strategy`, `default`, `gl-current-age`, `gv-imperial`, `CASTLE`.

**Vitruvius:** ```per
(defrule
	(goal gl-wonder-assault YES)
	(strategic-number sn-minimum-water-body-size-for-dock == land-map-style)
=>
	(set-goal gl-strategy default)
	(set-goal gl-current-age gv-imperial)
	(set-goal CASTLE 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 437

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-feudal-up)
> 	(up-compare-goal gl-my-villager-count > 35)
> 	(building-type-count-total stable > 1)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 51)
> 	(set-strategic-number sn-wood-gatherer-percentage 23)
> 	(set-strategic-number sn-gold-gatherer-percentage 26)
> 	(set-goal gl-disable-mining-upgrades NO)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is `gv-feudal-up`
- the goal `gl-my-villager-count` is above 35
- I have more than 1 of `stable`, those under construction included

then:

- set the strategic number `sn-food-gatherer-percentage` to 51
- set the strategic number `sn-wood-gatherer-percentage` to 23
- set the strategic number `sn-gold-gatherer-percentage` to 26
- set the goal `gl-disable-mining-upgrades` to `NO`

`gl-current-age`, `gv-feudal-up`, `gl-my-villager-count`, `gl-disable-mining-upgrades`, `NO`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 438

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(building-type-count castle == 0)
> 	(game-time > 1200)
> 	(goal gl-advanced-archery 0)
> 	(goal gl-current-age gv-imperial)
> 	(current-age-time > 300)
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
	(goal gl-advanced-archery 0)
	(goal gl-current-age gv-imperial)
	(current-age-time > 300)
=>
	(set-goal gl-advanced-archery heavy-archers)
	(set-goal gl-advanced-cavalry LC)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 439

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the game began in the Feudal Age
> - the game has lasted at most 600 seconds (10 minutes)
>
> then:
>
> - skip the next 6 rules of the file

**Vitruvius:** ```per
(defrule
	(starting-age == feudal-age)
	(game-time <= 600)
=>
	(up-jump-rule 6)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 440

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(stone-amount > 120)
> 	(taunt-detected any-ally 6)
> 	(taunt-detected any-ally 99)
> =>
> 	(tribute-to-player this-any-ally stone 100)
> 	(acknowledge-taunt every-ally 99)
> 	(acknowledge-taunt every-ally 6)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(stone-amount > 120)
	(taunt-detected any-ally 6)
	(taunt-detected any-ally 99)
=>
	(tribute-to-player this-any-ally stone 100)
	(acknowledge-taunt every-ally 99)
	(acknowledge-taunt every-ally 6)
)
```

I have read it, not run it.

---

### 441

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-DRUSH-CONTROL` is `MILITIAS-DONE`
> - the target player has exactly 0 buildings
> - the target player has fewer than 1 of `palisade-wall`, as far as I have seen
> - the target player has fewer than 1 of `stone-wall`, as far as I have seen
>
> then:
>
> - skip the next 82 rules of the file
>
> Already defined in my file: `gl-DRUSH-CONTROL`, `MILITIAS-DONE`.

**Vitruvius:** ```per
(defrule
	(goal gl-DRUSH-CONTROL MILITIAS-DONE)
	(players-building-count target-player == 0)
	(players-building-type-count target-player palisade-wall < 1)
	(players-building-type-count target-player stone-wall < 1)
=>
	(up-jump-rule 82)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 442

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(or
> 		(goal gl-nothing-caravan-status take-fast)
> 		(and
> 			(goal gl-nothing-caravan-status take-late)
> 			(unit-type-count-total trade-cart > 9)
> 		)
> 	)
> 	(can-research ri-cartography)
> =>
> 	(research ri-cartography)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is at least `gv-feudal-up`
- at least one of these:
  - the goal `gl-nothing-caravan-status` is `take-fast`
  - all of these:
    - the goal `gl-nothing-caravan-status` is `take-late`
    - I have more than 9 of `trade-cart`, those in training included
- `ri-cartography` can be researched now

then:

- research `ri-cartography`

`gl-current-age`, `gv-feudal-up`, `gl-nothing-caravan-status`, `take-fast`, `take-late`, `ri-cartography`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 443

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - some enemy plays `incan`
>
> then:
>
> - skip the next rule of the file

**Vitruvius:** ```per
(defrule
	(players-civ any-enemy incan)
=>
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 444

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-current-age` is `real-starting-age`
> - the game has lasted less than 500 seconds (8 minutes 20)
> - the constant `gv-defend-wonder` is 0
> - not all of these together:
>   - the game began in the Imperial Age or later
>   - the constant `gv-wonder-race` is 1
> - the goal `gl-my-villager-count-total` is below `initial-flush-villagers`
> - the goal `gl-my-villager-count-total` is below `imperial-villager-cap`
>
> then:
>
> - set the goal `gl-current-age` to `gv-dark`
>
> Already defined in my file: `gl-current-age`, `real-starting-age`, `gv-defend-wonder`, `gv-wonder-race`, `gl-my-villager-count-total`, `initial-flush-villagers`, `imperial-villager-cap`, `gv-dark`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age real-starting-age)
	(game-time < 500)
	(up-compare-const gv-defend-wonder == 0)
	(nand
		(starting-age >= imperial-age)
		(up-compare-const gv-wonder-race == 1)
	)
	(up-compare-goal gl-my-villager-count-total < initial-flush-villagers)
	(up-compare-goal gl-my-villager-count-total < imperial-villager-cap)
=>
	(set-goal gl-current-age gv-dark)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 445

> **They ask:** My AI script will not load since I added this rule. It should ask whether I have fewer than 1 of `barracks`, those under construction included.
>
> ```per
> (defrule
> 	(or
> 		(building-type-count-total barracks 1)
> 		(or
> 			(or
> 				(building-type-count-total lumber-camp > 0)
> 				(building-type-count-total mill > 0)
> 			)
> 			(building-type-count-total blacksmith > 0)
> 		)
> 	)
> 	(or
> 		(building-type-count-total barracks < 5)
> 		(building-type-count-total siege-workshop > 0)
> 	)
> 	(building-type-count-total barracks < number-barracks)
> 	(wood-amount >= 175)
> 	(unit-type-count villager g:> temp-goal5)
> =>
> 	(set-goal increase-town-size-goal barracks)
> 	(enable-timer increase-town-size-timer 3)
> 	(up-modify-goal temp-goal5 c:+ 1)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total barracks < 1)`.

```per
(defrule
	(or
		(building-type-count-total barracks < 1)
		(or
			(or
				(building-type-count-total lumber-camp > 0)
				(building-type-count-total mill > 0)
			)
			(building-type-count-total blacksmith > 0)
		)
	)
	(or
		(building-type-count-total barracks < 5)
		(building-type-count-total siege-workshop > 0)
	)
	(building-type-count-total barracks < number-barracks)
	(wood-amount >= 175)
	(unit-type-count villager g:> temp-goal5)
=>
	(set-goal increase-town-size-goal barracks)
	(enable-timer increase-town-size-timer 3)
	(up-modify-goal temp-goal5 c:+ 1)
)
```

I have read it, not run it.

---

### 446

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the nearest live-boar lies more than 10 tiles from a drop site
> - the strategic number `sn-maximum-hunt-drop-distance` is 5
> - the strategic number `sn-enable-boar-hunting` is 1
>
> then:
>
> - set the strategic number `sn-maximum-hunt-drop-distance` to 10

**Vitruvius:** ```per
(defrule
	(dropsite-min-distance live-boar > 10)
	(strategic-number sn-maximum-hunt-drop-distance == 5)
	(strategic-number sn-enable-boar-hunting == 1)
=>
	(set-strategic-number sn-maximum-hunt-drop-distance 10)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 447

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(death-match-game)
> 	(game-time < 300)
> =>
> 	(set-goal increase-town-size-goal 0)
> )
> ```

**Vitruvius:** When all of this is true:

- the game is a Death Match
- the game has lasted less than 300 seconds (5 minutes)

then:

- set the goal `increase-town-size-goal` to 0

`increase-town-size-goal`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 448

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(players-civ focus-player turkish)
> 	(game-time > 1500)
> 	(players-current-age focus-player >= castle-age)
> 	(players-unit-type-count focus-player spearman-line > 14)
> =>
> 	(chat-to-all "Turkish spearmen, so strong.")
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(players-civ focus-player turkish)
	(game-time > 1500)
	(players-current-age focus-player >= castle-age)
	(players-unit-type-count focus-player spearman-line > 14)
=>
	(chat-to-all "Turkish spearmen, so strong.")
	(disable-self)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 449

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I am in the Dark Age
> - I have more than 200 wood
> - my population is more than 15
> - I have exactly 0 of `lumber-camp`, those under construction included
>
> then:
>
> - set the strategic number `sn-camp-max-distance` to 35
> - say "Wood further away than 22 tiles!" to the allies
> - write "Camp distance 35." on my own screen only
> - switch this rule off, so that it works only once

**Vitruvius:** ```per
(defrule
	(current-age == dark-age)
	(wood-amount > 200)
	(population > 15)
	(building-type-count-total lumber-camp == 0)
=>
	(set-strategic-number sn-camp-max-distance 35)
	(chat-to-allies "Wood further away than 22 tiles!")
	(chat-local-to-self "Camp distance 35.")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 450

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(resource-found wood)
> 	(unit-type-count-total villager >= 10)
> 	(or
> 		(dropsite-min-distance wood > 5)
> 		(building-type-count-total lumber-camp == 0)
> 	)
> 	(dropsite-min-distance wood < 255)
> 	(can-build lumber-camp)
> 	(build lumber-camp)
> 	(chat-local-to-self "Building: Lumber Camp")
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(resource-found wood)
	(unit-type-count-total villager >= 10)
	(or
		(dropsite-min-distance wood > 5)
		(building-type-count-total lumber-camp == 0)
	)
	(dropsite-min-distance wood < 255)
	(can-build lumber-camp)
=>
	(build lumber-camp)
	(chat-local-to-self "Building: Lumber Camp")
)
```

I have read it, not run it.

---

### 451

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-fixed-eco-balancing` is `NO`
> - the game has lasted less than 2600 seconds (43 minutes 20)
> - the constant `gv-michi-style` is 1
>
> then:
>
> - skip the next 39 rules of the file
>
> Already defined in my file: `gl-fixed-eco-balancing`, `NO`, `gv-michi-style`.

**Vitruvius:** ```per
(defrule
	(goal gl-fixed-eco-balancing NO)
	(game-time < 2600)
	(up-compare-const gv-michi-style == 1)
=>
	(up-jump-rule 39)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 452

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(food-amount > 109)
> 	(unit-type-count-total knight-line < 10)
> 	(can-train knight-line)
> =>
> 	(train knight-line)
> )
> ```

**Vitruvius:** When all of this is true:

- I have more than 109 food
- I have fewer than 10 of `knight-line`, those in training included
- `knight-line` can be trained now

then:

- train `knight-line`

---

### 453

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(not (research-available ri-plate-mail))
> 	(can-research ri-blast-furnace)
> 	(goal g-multiple-town-centers gv-done)
> =>
> 	(research ri-blast-furnace)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(not (research-available ri-plate-mail))
	(can-research ri-blast-furnace)
	(goal g-multiple-town-centers gv-done)
=>
	(research ri-blast-furnace)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 454

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-castle`
> - I have been in this age for at least 240 seconds (4 minutes)
> - I have exactly 1 of `town-center`, those under construction included
> - the goal `POSITION` is `POCKET`
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 32
> - set the strategic number `sn-wood-gatherer-percentage` to 56
> - set the strategic number `sn-gold-gatherer-percentage` to 12
>
> Already defined in my file: `gl-current-age`, `gv-castle`, `POSITION`, `POCKET`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle)
	(current-age-time >= 240)
	(building-type-count-total town-center == 1)
	(goal POSITION POCKET)
=>
	(set-strategic-number sn-food-gatherer-percentage 32)
	(set-strategic-number sn-wood-gatherer-percentage 56)
	(set-strategic-number sn-gold-gatherer-percentage 12)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 455

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(game-time > 1500)
> 	(building-type-count-total town-center < 3)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 16)
> 	(set-strategic-number sn-wood-gatherer-percentage 45)
> 	(set-strategic-number sn-gold-gatherer-percentage 39)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle)
	(game-time > 1500)
	(building-type-count-total town-center < 3)
=>
	(set-strategic-number sn-food-gatherer-percentage 16)
	(set-strategic-number sn-wood-gatherer-percentage 45)
	(set-strategic-number sn-gold-gatherer-percentage 39)
)
```

I have read it, not run it.

---

### 456

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - `feudal-age` is open to my civilization and its requirements are met
> - I have at least `villager-flush` of `villager`, those in training included
> - at least one of these:
>   - the goal `strategy-goal` is `flush`
>   - at least one of these:
>     - I have more than 3 of `fishing-ship` alive
>     - I have at least `dark-age-villager` of `villager`, those in training included
> - I have less than 500 food
> - the goal `temp-goal6` is at least 470
>
> then:
>
> - set the goal `train-civ-goal` to -1
>
> Already defined in my file: `villager-flush`, `strategy-goal`, `flush`, `dark-age-villager`, `temp-goal6`, `train-civ-goal`.

**Vitruvius:** ```per
(defrule
	(research-available feudal-age)
	(unit-type-count-total villager >= villager-flush)
	(or
		(goal strategy-goal flush)
		(or
			(unit-type-count fishing-ship > 3)
			(unit-type-count-total villager >= dark-age-villager)
		)
	)
	(food-amount < 500)
	(up-compare-goal temp-goal6 >= 470)
=>
	(set-goal train-civ-goal -1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 457

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(or
> 		(players-building-type-count target-player castle == 0)
> 		(unit-type-count-total battering-ram-line > 3)
> 	)
> 	(or
> 		(unit-type-count-total mangonel-line < 14)
> 		(up-compare-goal gl-current-age >= gv-castle-up)
> 	)
> 	(unit-type-count-total mangonel-line < 20)
> 	(can-train mangonel-line)
> =>
> 	(train mangonel-line)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - the target player has exactly 0 of `castle`, as far as I have seen
  - I have more than 3 of `battering-ram-line`, those in training included
- at least one of these:
  - I have fewer than 14 of `mangonel-line`, those in training included
  - the goal `gl-current-age` is at least `gv-castle-up`
- I have fewer than 20 of `mangonel-line`, those in training included
- `mangonel-line` can be trained now

then:

- train `mangonel-line`

`gl-current-age`, `gv-castle-up`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 458

> **They ask:** It should work only once in the whole game.
>
> ```per
> (defrule
> 	(game-time < 630)
> 	(strategic-number sn-target-player-number > 0)
> =>
> 	(up-modify-goal gl-rush-target-player s:= sn-target-player-number)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time < 630)
	(strategic-number sn-target-player-number > 0)
=>
	(up-modify-goal gl-rush-target-player s:= sn-target-player-number)
	(disable-self)
)
```

`(disable-self)` switches the rule off after it has worked for the first time. Before that it was asked again in every pass.

---

### 459

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - at least one of these:
>   - I have more than 0 of `house`, those under construction included
>   - I play `hun`
> - I have fewer than 1 of `mill`, those under construction included
> - I have found food
> - `mill` can be built now
>
> then:
>
> - build `mill`

**Vitruvius:** ```per
(defrule
	(or
		(building-type-count-total house > 0)
		(civ-selected hun)
	)
	(building-type-count-total mill < 1)
	(resource-found food)
	(can-build mill)
=>
	(build mill)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 460

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I am in the Dark Age.
>
> ```per
> (defrule
> 	(goal nr-map-goal -1)
> 	(current-age dark-age)
> 	(or
> 		(random-number > 60)
> 		(map-type arabia)
> 	)
> 	(game-time > 13)
> 	(game-time < 60)
> =>
> 	(set-goal unit-goal knight)
> 	(set-goal strategy-goal rush)
> 	(set-goal ranged-unit-type-goal scorpion)
> 	(chat-local-to-self "knight rush")
> 	(disable-self)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age == dark-age)`.

```per
(defrule
	(goal nr-map-goal -1)
	(current-age == dark-age)
	(or
		(random-number > 60)
		(map-type arabia)
	)
	(game-time > 13)
	(game-time < 60)
=>
	(set-goal unit-goal knight)
	(set-goal strategy-goal rush)
	(set-goal ranged-unit-type-goal scorpion)
	(chat-local-to-self "knight rush")
	(disable-self)
)
```

I have read it, not run it.

---

### 461

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `MILITARY` is 1
> - this is not so:
>   - some ally has a population of fewer than 150
> - the game has lasted more than 3600 seconds (60 minutes)
> - the game has lasted less than 3700 seconds (61 minutes 40)
>
> then:
>
> - say "28 28" to everyone
> - switch this rule off, so that it works only once
>
> Already defined in my file: `MILITARY`.

**Vitruvius:** ```per
(defrule
	(goal MILITARY 1)
	(not (players-population any-ally < 150))
	(game-time > 3600)
	(game-time < 3700)
=>
	(chat-to-all "28 28")
	(disable-self)
)
```

It works once and then switches itself off.

---

### 462

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(current-age >= castle-age)
> 	(or
> 		(and
> 			(and
> 				(or
> 					(civ-selected briton)
> 					(civ-selected mayan)
> 				)
> 				(goal unit-goal my-unique-unit-line)
> 			)
> 			(goal strategy-goal rush)
> 		)
> 		(building-type-count castle >= 2)
> 	)
> =>
> 	(set-goal ranged-unit-type-goal 0)
> 	(set-goal uu-up-goal 1)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- I am in the Castle Age or later
- at least one of these:
  - all of these:
    - all of these:
      - at least one of these:
        - I play `briton`
        - I play `mayan`
      - the goal `unit-goal` is `my-unique-unit-line`
    - the goal `strategy-goal` is `rush`
  - I have at least 2 finished `castle`

then:

- set the goal `ranged-unit-type-goal` to 0
- set the goal `uu-up-goal` to 1
- switch this rule off, so that it works only once

`unit-goal`, `strategy-goal`, `rush`, `ranged-unit-type-goal`, `uu-up-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 463

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(game-time > 700)
> 	(game-time g:> gl-game-time-required)
> 	(or
> 		(up-compare-goal gl-my-maximum-town-size < max-ts)
> 		(population > 350)
> 	)
> 	(up-compare-goal gl-my-maximum-town-size < 41)
> =>
> 	(up-modify-goal gl-my-maximum-town-size c:+ 1)
> 	(up-modify-goal gl-game-time-required g:+ gl-town-size-increasing-time)
> )
> ```

**Vitruvius:** ```per
(defrule
	(game-time > 700)
	(game-time g:> gl-game-time-required)
	(or
		(up-compare-goal gl-my-maximum-town-size < max-ts)
		(population > 350)
	)
	(up-compare-goal gl-my-maximum-town-size < 41)
=>
	(up-modify-goal gl-my-maximum-town-size c:+ 1)
	(up-modify-goal gl-game-time-required g:+ gl-town-size-increasing-time)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 464

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - `ri-iron-casting` is researched
> - `ri-squires` can be researched now
>
> then:
>
> - research `ri-squires`

**Vitruvius:** ```per
(defrule
	(research-completed ri-iron-casting)
	(can-research ri-squires)
=>
	(research ri-squires)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 465

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I am in the Feudal Age.
>
> ```per
> (defrule
> 	(current-age feudal-age)
> =>
> 	(set-goal g-age-status gv-feudal-age)
> 	(disable-self)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age == feudal-age)`.

```per
(defrule
	(current-age == feudal-age)
=>
	(set-goal g-age-status gv-feudal-age)
	(disable-self)
)
```

I have read it, not run it.

---

### 466

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I have more than 1 finished `castle`
> - the goal `unit-goal` is `militiaman-line`
> - the goal `control-goal` is `my-unique-unit-line`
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
	(building-type-count castle > 1)
	(goal unit-goal militiaman-line)
	(goal control-goal my-unique-unit-line)
=>
	(set-goal unit-goal my-unique-unit-line)
	(set-goal control-goal militiaman-line)
	(set-goal uu-up-goal 1)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 467

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(goal combi 1)
> 	(goal blacksmith-techs 1)
> 	(or
> 		(unit-type-count-total knight-line > 3)
> 		(unit-type-count-total scout-cavalry-line > 3)
> 	)
> 	(can-research-with-escrow ri-chain-barding)
> =>
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(release-escrow stone)
> 	(research ri-chain-barding)
> 	(chat-local-to-self "research chain-barding")
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `combi` is 1
- the goal `blacksmith-techs` is 1
- at least one of these:
  - I have more than 3 of `knight-line`, those in training included
  - I have more than 3 of `scout-cavalry-line`, those in training included
- `ri-chain-barding` can be researched now if the saved resources count

then:

- free the saved wood
- free the saved food
- free the saved gold
- free the saved stone
- research `ri-chain-barding`
- write "research chain-barding" on my own screen only

`combi`, `blacksmith-techs`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 468

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal gl-current-age gv-feudal-up)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 25)
> 	(set-strategic-number sn-wood-gatherer-percentage 60)
> 	(set-strategic-number sn-gold-gatherer-percentage 10)
> 	(set-strategic-number sn-stone-gatherer-percentage 5)
> 	(set-goal TC 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-feudal-up)
=>
	(set-strategic-number sn-food-gatherer-percentage 25)
	(set-strategic-number sn-wood-gatherer-percentage 60)
	(set-strategic-number sn-gold-gatherer-percentage 10)
	(set-strategic-number sn-stone-gatherer-percentage 5)
	(set-goal TC 1)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 469

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-current-age` is `gv-feudal`
> - the game has lasted more than 840 seconds (14 minutes)
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 37
> - set the strategic number `sn-wood-gatherer-percentage` to 43
> - set the strategic number `sn-stone-gatherer-percentage` to 20
>
> Already defined in my file: `gl-current-age`, `gv-feudal`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-feudal)
	(game-time > 840)
=>
	(set-strategic-number sn-food-gatherer-percentage 37)
	(set-strategic-number sn-wood-gatherer-percentage 43)
	(set-strategic-number sn-stone-gatherer-percentage 20)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 470

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal g-multiple-town-centers gv-done)
> =>
> 	(research ri-fletching)
> )
> ```

**Vitruvius:** It gives the order without asking whether it can be obeyed. `(can-research ri-fletching)` belongs among the conditions: it asks for the price, the age and the building at once.

```per
(defrule
	(can-research ri-fletching)
	(goal g-multiple-town-centers gv-done)
=>
	(research ri-fletching)
)
```

I have read it, not run it.

---

### 471

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-dark-up`
> - the goal `gl-current-age` is at most `gv-feudal`
> - I have fewer than 2 of `mining-camp`, those under construction included
> - I have found stone
> - `mining-camp` can be built now
>
> then:
>
> - set the strategic number `sn-allow-adjacent-dropsites` to 0
> - build `mining-camp`
>
> Already defined in my file: `gl-current-age`, `gv-dark-up`, `gv-feudal`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-dark-up)
	(up-compare-goal gl-current-age <= gv-feudal)
	(building-type-count-total mining-camp < 2)
	(resource-found stone)
	(can-build mining-camp)
=>
	(set-strategic-number sn-allow-adjacent-dropsites 0)
	(build mining-camp)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 472

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(goal gl-islands-style YES)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(strategic-number sn-minimum-water-body-size-for-dock == mixed-map-style)
> 	(goal gl-heavy-water-map YES)
> =>
> 	(set-goal gl-islands-style NO)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-islands-style` is `YES`
- the goal `gl-current-age` is at least `gv-feudal-up`
- the strategic number `sn-minimum-water-body-size-for-dock` is `mixed-map-style`
- the goal `gl-heavy-water-map` is `YES`

then:

- set the goal `gl-islands-style` to `NO`

`gl-islands-style`, `YES`, `gl-current-age`, `gv-feudal-up`, `mixed-map-style`, `gl-heavy-water-map` and the others like them: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 473

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(up-compare-goal gl-feudal-archery != skirmishers)
> 	(building-type-count-total mining-camp > 0)
> 	(strategic-number sn-food-gatherer-percentage == 54)
> 	(strategic-number sn-gold-gatherer-percentage == 8)
> 	(food-amount > 250)
> 	(gold-amount < 200)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 51)
> 	(set-strategic-number sn-wood-gatherer-percentage 35)
> 	(set-strategic-number sn-gold-gatherer-percentage 14)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(up-compare-goal gl-feudal-archery != skirmishers)
	(building-type-count-total mining-camp > 0)
	(strategic-number sn-food-gatherer-percentage == 54)
	(strategic-number sn-gold-gatherer-percentage == 8)
	(food-amount > 250)
	(gold-amount < 200)
=>
	(set-strategic-number sn-food-gatherer-percentage 51)
	(set-strategic-number sn-wood-gatherer-percentage 35)
	(set-strategic-number sn-gold-gatherer-percentage 14)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 474

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - this is not so:
>   - some human ally is still playing
> - the goal `gl-disable-market-placing` is `YES`
>
> then:
>
> - set the goal `gl-disable-market-placing` to `NO`
>
> Already defined in my file: `gl-disable-market-placing`, `YES`, `NO`.

**Vitruvius:** ```per
(defrule
	(not (player-in-game any-human-ally))
	(goal gl-disable-market-placing YES)
=>
	(set-goal gl-disable-market-placing NO)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 475

> **They ask:** This rule breaks my AI. What is wrong? It should ask whether I am in the Feudal Age.
>
> ```per
> (defrule
> 	(current-age feudal-age)
> 	(building-type-count town-center > 0)
> 	(game-time > 1200)
> 	(up-compare-goal gl-my-villager-count < 25)
> 	(or
> 		(building-type-count-total farm g:< gl-max-farm-count)
> 		(building-type-count-total farm < 5)
> 	)
> =>
> 	(set-goal gl-farming 1)
> )
> ```

**Vitruvius:** `current-age` lacks its comparison. It has to say how it compares: `(current-age == feudal-age)`.

```per
(defrule
	(current-age == feudal-age)
	(building-type-count town-center > 0)
	(game-time > 1200)
	(up-compare-goal gl-my-villager-count < 25)
	(or
		(building-type-count-total farm g:< gl-max-farm-count)
		(building-type-count-total farm < 5)
	)
=>
	(set-goal gl-farming 1)
)
```

I have read it, not run it.

---

### 476

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `g-age-status` is `gv-castle-age`
> - I have more than 736 gold
> - I have less than 667 food
> - the market will sell me a lot of food
>
> then:
>
> - buy a lot of food
>
> Already defined in my file: `g-age-status`, `gv-castle-age`.

**Vitruvius:** ```per
(defrule
	(goal g-age-status gv-castle-age)
	(gold-amount > 736)
	(food-amount < 667)
	(can-buy-commodity food)
=>
	(buy-commodity food)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 477

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(goal increase-town-size-goal barracks)
> 	(can-build barracks)
> =>
> 	(build barracks)
> 	(set-goal increase-town-size-goal 2)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `increase-town-size-goal` is `barracks`
- `barracks` can be built now

then:

- build `barracks`
- set the goal `increase-town-size-goal` to 2

`increase-town-size-goal`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 478

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(goal gl-strategy grush)
> 	(unit-type-count-total fishing-ship < 6)
> 	(goal gl-strategy-control GET-AGE-UP)
> 	(goal gl-current-age gv-feudal)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 42)
> 	(set-strategic-number sn-wood-gatherer-percentage 40)
> 	(set-strategic-number sn-gold-gatherer-percentage 18)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(goal gl-strategy grush)
	(unit-type-count-total fishing-ship < 6)
	(goal gl-strategy-control GET-AGE-UP)
	(goal gl-current-age gv-feudal)
=>
	(set-strategic-number sn-food-gatherer-percentage 42)
	(set-strategic-number sn-wood-gatherer-percentage 40)
	(set-strategic-number sn-gold-gatherer-percentage 18)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 479

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-feudal-up`
> - at least one of these:
>   - the goal `gl-enemy-cavalry-count` is above 1
>   - the focus player has more than 0 of `stable`, as far as I have seen
>
> then:
>
> - add 15 to the strategic number `sn-food-gatherer-percentage`
> - take 5 from the strategic number `sn-wood-gatherer-percentage`
> - take 10 from the strategic number `sn-gold-gatherer-percentage`
>
> Already defined in my file: `gl-current-age`, `gv-feudal-up`, `gl-enemy-cavalry-count`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(or
		(up-compare-goal gl-enemy-cavalry-count > 1)
		(players-building-type-count focus-player stable > 0)
	)
=>
	(up-modify-sn sn-food-gatherer-percentage c:+ 15)
	(up-modify-sn sn-wood-gatherer-percentage c:- 5)
	(up-modify-sn sn-gold-gatherer-percentage c:- 10)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 480

> **They ask:** Find the mistake in this rule, please. It should ask whether the game has lasted less than 210 seconds (3 minutes 30).
>
> ```per
> (defrule
> 	(goal gl-strategy dm-halb-scorpion)
> 	(game-time 210)
> =>
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time < 210)`.

```per
(defrule
	(goal gl-strategy dm-halb-scorpion)
	(game-time < 210)
=>
	(up-jump-rule 1)
)
```

I have read it, not run it.

---

### 481

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have less than 200 wood
> - I have less than 200 gold
> - the goal `gl-available-food-amount` is above 350
> - the goal `gl-my-villager-count-total` is above 65
> - at least one of these:
>   - the goal `gl-available-food-amount` is above 500
>   - the goal `gl-my-villager-count-total` is above 85
>
> then:
>
> - take 10 from the goal `gl-food-gp-points`
>
> Already defined in my file: `gl-available-food-amount`, `gl-my-villager-count-total`, `gl-food-gp-points`.

**Vitruvius:** ```per
(defrule
	(wood-amount < 200)
	(gold-amount < 200)
	(up-compare-goal gl-available-food-amount > 350)
	(up-compare-goal gl-my-villager-count-total > 65)
	(or
		(up-compare-goal gl-available-food-amount > 500)
		(up-compare-goal gl-my-villager-count-total > 85)
	)
=>
	(up-modify-goal gl-food-gp-points c:- 10)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 482

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(up-compare-goal ranged-unit-type-goal != archer)
> 	(research-completed ri-halberdier)
> 	(food-amount < 300)
> 	(gold-amount > 700)
> 	(wood-amount > 400)
> =>
> 	(set-goal ranged-unit-type-goal archer)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `ranged-unit-type-goal` is not `archer`
- `ri-halberdier` is researched
- I have less than 300 food
- I have more than 700 gold
- I have more than 400 wood

then:

- set the goal `ranged-unit-type-goal` to `archer`

`ranged-unit-type-goal`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 483

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(resource-found wood)
> 	(unit-type-count villager >= 15)
> 	(building-type-count-total lumber-camp < 2)
> 	(building-type-count-total mill > 0)
> 	(can-build lumber-camp)
> =>
> 	(build lumber-camp)
> 	(set-strategic-number sn-dropsite-separation-distance 3)
> 	(set-strategic-number sn-maximum-wood-drop-distance 30)
> 	(set-strategic-number sn-allow-adjacent-dropsites 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(resource-found wood)
	(unit-type-count villager >= 15)
	(building-type-count-total lumber-camp < 2)
	(building-type-count-total mill > 0)
	(can-build lumber-camp)
=>
	(build lumber-camp)
	(set-strategic-number sn-dropsite-separation-distance 3)
	(set-strategic-number sn-maximum-wood-drop-distance 30)
	(set-strategic-number sn-allow-adjacent-dropsites 1)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 484

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game has lasted more than 2700 seconds (45 minutes)
> - I have at least 40 of `trade-cart` alive
> - at least one of these:
>   - the goal `ranged-unit-type-goal` is `uu`
>   - the goal `ranged-unit-type-goal` is `scorpion`
>
> then:
>
> - set the strategic number `sn-wood-modifier-percentage` to 15
> - set the strategic number `sn-gold-modifier-percentage` to -15
>
> Already defined in my file: `ranged-unit-type-goal`, `uu`.

**Vitruvius:** ```per
(defrule
	(game-time > 2700)
	(unit-type-count trade-cart >= 40)
	(or
		(goal ranged-unit-type-goal uu)
		(goal ranged-unit-type-goal scorpion)
	)
=>
	(set-strategic-number sn-wood-modifier-percentage 15)
	(set-strategic-number sn-gold-modifier-percentage -15)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 485

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal g-initial-attack-rush gv-done)
> =>
> 	(set-strategic-number sn-gather_idle-soldiers-at-center 1)
> 	(disable-self)
> )
> ```

**Vitruvius:** `sn-gather_idle-soldiers-at-center` is not a strategic number. It is called `sn-gather-idle-soldiers-at-center`.

```per
(defrule
	(goal g-initial-attack-rush gv-done)
=>
	(set-strategic-number sn-gather-idle-soldiers-at-center 1)
	(disable-self)
)
```

I have read it, not run it.

---

### 486

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `increase-town-size-goal` is 0
> - I am in the Castle Age or later
> - I have more than 0 of `town-center`, those under construction included
> - the strategic number `sn-minimum-water-body-size-for-dock` is at least `water-mixed`
> - I have more than 0 of `monastery`, those under construction included
> - I have exactly 0 of `university`, those under construction included
> - I have at least 200 wood
> - I have more than 500 food
> - I have more than 400 gold
>
> then:
>
> - set the goal `increase-town-size-goal` to `university`
> - start the timer `increase-town-size-timer` with 3 seconds
>
> Already defined in my file: `increase-town-size-goal`, `water-mixed`, `increase-town-size-timer`.

**Vitruvius:** ```per
(defrule
	(goal increase-town-size-goal 0)
	(current-age >= castle-age)
	(building-type-count-total town-center > 0)
	(strategic-number sn-minimum-water-body-size-for-dock >= water-mixed)
	(building-type-count-total monastery > 0)
	(building-type-count-total university == 0)
	(wood-amount >= 200)
	(food-amount > 500)
	(gold-amount > 400)
=>
	(set-goal increase-town-size-goal university)
	(enable-timer increase-town-size-timer 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 487

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
> 	(current-age == dark-age)
> 	(game-time > 60)
> 	(game-time < 600)
> 	(taunt-detected any-ally 33)
> 	(goal strategy-goal rush)
> 	(goal unit-goal knight)
> =>
> 	(acknowledge-taunt this-any-ally 33)
> 	(set-goal control-goal 0)
> 	(set-goal strategy-goal boom)
> 	(chat-to-allies "one stable knights")
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-minimum-water-body-size-for-dock` is below `water-mixed`
- I am in the Dark Age
- the game has lasted more than 60 seconds (1 minute)
- the game has lasted less than 600 seconds (10 minutes)
- some ally has sent taunt 33
- the goal `strategy-goal` is `rush`
- the goal `unit-goal` is `knight`

then:

- mark taunt 33 from the ally just found as heard
- set the goal `control-goal` to 0
- set the goal `strategy-goal` to `boom`
- say "one stable knights" to the allies

`water-mixed`, `strategy-goal`, `rush`, `unit-goal`, `control-goal`, `boom`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 488

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(strategic-number sn-minimum-water-body-size-for-dock == mixed-map-style)
> 	(building-type-count town-center > 0)
> =>
> 	(set-goal gl-heavy-water-map YES)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(strategic-number sn-minimum-water-body-size-for-dock == mixed-map-style)
	(building-type-count town-center > 0)
=>
	(set-goal gl-heavy-water-map YES)
	(disable-self)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 489

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-slinging` is `shot`
> - the goal `POSITION` is `FLANK`
> - at least one of these:
>   - the goal `gl-strategy` is `scrush`
>   - I play `spanish`
>
> then:
>
> - set the goal `gl-strategy-aggressiveness-level` to `HIGH`
> - set the goal `gl-strategy-type` to `controlled-flush`
> - set the goal `gl-strategy` to `scrush`
> - skip the next rule of the file
>
> Already defined in my file: `gl-slinging`, `shot`, `POSITION`, `FLANK`, `gl-strategy`, `scrush`, `gl-strategy-aggressiveness-level`, `HIGH`, `gl-strategy-type`, `controlled-flush`.

**Vitruvius:** ```per
(defrule
	(goal gl-slinging shot)
	(goal POSITION FLANK)
	(or
		(goal gl-strategy scrush)
		(civ-selected spanish)
	)
=>
	(set-goal gl-strategy-aggressiveness-level HIGH)
	(set-goal gl-strategy-type controlled-flush)
	(set-goal gl-strategy scrush)
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 490

> **They ask:** Find the mistake in this rule, please. It should ask whether the game has lasted less than 10 seconds.
>
> ```per
> (defrule
> 	(game-time 10)
> 	(building-type-count town-center == 1)
> =>
> 	(set-goal gl-strategy fi-monk-rush)
> 	(set-goal gl-strategy-aggressiveness-level VERY-LOW)
> 	(set-goal gl-strategy-type FI2)
> 	(disable-self)
> )
> ```

**Vitruvius:** `game-time` lacks its comparison. It has to say how it compares: `(game-time < 10)`.

```per
(defrule
	(game-time < 10)
	(building-type-count town-center == 1)
=>
	(set-goal gl-strategy fi-monk-rush)
	(set-goal gl-strategy-aggressiveness-level VERY-LOW)
	(set-goal gl-strategy-type FI2)
	(disable-self)
)
```

I have read it, not run it.

---

### 491

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game has lasted more than 1200 seconds (20 minutes)
> - at least one of these:
>   - the strategic number `215` is below 1
>   - the goal `g-need-siege` is `gv-yes`
> - the goal `g-tsa` is `gv-on`
>
> then:
>
> - set the goal `g-tsa` to `gv-off`
> - say "Stopping TSA." to the allies
> - set the strategic number `sn-maximum-town-size` to 16
> - set the strategic number `sn-gather-idle-soldiers-at-center` to 1
> - stop the timer `t-gather-idle-soldiers`
> - start the timer `t-gather-idle-soldiers` with `tv-gather-idle-soldiers` seconds
>
> Already defined in my file: `g-need-siege`, `gv-yes`, `g-tsa`, `gv-on`, `gv-off`, `t-gather-idle-soldiers`, `tv-gather-idle-soldiers`.

**Vitruvius:** ```per
(defrule
	(game-time > 1200)
	(or
		(strategic-number 215 < 1)
		(goal g-need-siege gv-yes)
	)
	(goal g-tsa gv-on)
=>
	(set-goal g-tsa gv-off)
	(chat-to-allies "Stopping TSA.")
	(set-strategic-number sn-maximum-town-size 16)
	(set-strategic-number sn-gather-idle-soldiers-at-center 1)
	(disable-timer t-gather-idle-soldiers)
	(enable-timer t-gather-idle-soldiers tv-gather-idle-soldiers)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 492

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(goal strategy-goal rush)
> 	(building-type-count gate > 0)
> =>
> 	(set-goal unit-goal knight)
> 	(set-goal strategy-goal boom)
> 	(set-goal ranged-unit-type-goal scorpion)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `strategy-goal` is `rush`
- I have more than 0 finished `gate`

then:

- set the goal `unit-goal` to `knight`
- set the goal `strategy-goal` to `boom`
- set the goal `ranged-unit-type-goal` to `scorpion`
- switch this rule off, so that it works only once

`strategy-goal`, `rush`, `unit-goal`, `boom`, `ranged-unit-type-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

[Next page](rules_v1_08.md)
