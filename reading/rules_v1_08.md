# For the next class: real rules of real AIs, to read, write, change and mend, page 8 of 25

### 493

> **They ask:** Change one thing: it should ask whether I have less than 1700 food.
>
> ```per
> (defrule
> 	(building-type-count-total town-center > 3)
> 	(food-amount < 850)
> 	(gold-amount > 750)
> 	(goal gl-current-age gv-castle)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 55)
> 	(set-strategic-number sn-wood-gatherer-percentage 43)
> 	(set-strategic-number sn-gold-gatherer-percentage 2)
> )
> ```

**Vitruvius:** ```per
(defrule
	(building-type-count-total town-center > 3)
	(food-amount < 1700)
	(gold-amount > 750)
	(goal gl-current-age gv-castle)
=>
	(set-strategic-number sn-food-gatherer-percentage 55)
	(set-strategic-number sn-wood-gatherer-percentage 43)
	(set-strategic-number sn-gold-gatherer-percentage 2)
)
```

The condition was "I have less than 850 food". Only its number has changed, from 850 to 1700.

---

### 494

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I have exactly 1 of `town-center`, those under construction included
> - the game has lasted less than `relative-gt-2100` seconds
> - the target player has more than 0 of `castle`, as far as I have seen
> - the goal `TC` is not -1
>
> then:
>
> - set the goal `TC` to -1
>
> Already defined in my file: `relative-gt-2100`, `TC`.

**Vitruvius:** ```per
(defrule
	(building-type-count-total town-center == 1)
	(game-time < relative-gt-2100)
	(players-building-type-count target-player castle > 0)
	(up-compare-goal TC != -1)
=>
	(set-goal TC -1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 495

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal gl-strategy grush)
> 	(players-current-age-time focus-player > 35)
> 	(players-current-age focus-player >= castle-age)
> 	(strategic-number sn-focus_player-number > 0)
> =>
> 	(up-modify-goal gl-target-navy-count c:* 3)
> )
> ```

**Vitruvius:** `sn-focus_player-number` is not a strategic number. It is called `sn-focus-player-number`.

```per
(defrule
	(goal gl-strategy grush)
	(players-current-age-time focus-player > 35)
	(players-current-age focus-player >= castle-age)
	(strategic-number sn-focus-player-number > 0)
=>
	(up-modify-goal gl-target-navy-count c:* 3)
)
```

I have read it, not run it.

---

### 496

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - I play `korean`
> - the goal `gl-strategy` is `default`
> - the goal `CASTLE` is not 0
>
> then:
>
> - add 50 to the goal `gl-food-gp-points`
> - add 100 to the goal `gl-wood-gp-points`
> - add 100 to the goal `gl-gold-gp-points`
>
> Already defined in my file: `gl-strategy`, `default`, `CASTLE`, `gl-food-gp-points`, `gl-wood-gp-points`, `gl-gold-gp-points`.

**Vitruvius:** ```per
(defrule
	(civ-selected korean)
	(goal gl-strategy default)
	(up-compare-goal CASTLE != 0)
=>
	(up-modify-goal gl-food-gp-points c:+ 50)
	(up-modify-goal gl-wood-gp-points c:+ 100)
	(up-modify-goal gl-gold-gp-points c:+ 100)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 497

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(research-completed ri-elite-eagle-warrior)
> 	(research-completed my-unique-unit-upgrade)
> 	(research-available ri-arbalest)
> 	(unit-type-count archer-line < 5)
> =>
> 	(set-goal unit-goal eagle-warrior)
> 	(set-goal strategy-goal rush)
> 	(set-goal ranged-unit-type-goal uu)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- `ri-elite-eagle-warrior` is researched
- `my-unique-unit-upgrade` is researched
- `ri-arbalest` is open to my civilization and its requirements are met
- I have fewer than 5 of `archer-line` alive

then:

- set the goal `unit-goal` to `eagle-warrior`
- set the goal `strategy-goal` to `rush`
- set the goal `ranged-unit-type-goal` to `uu`
- switch this rule off, so that it works only once

`my-unique-unit-upgrade`, `unit-goal`, `strategy-goal`, `rush`, `ranged-unit-type-goal`, `uu`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 498

> **They ask:** Change one thing: it should ask whether I have more than 7 soldiers on land.
>
> ```per
> (defrule
> 	(current-age >= castle-age)
> 	(players-military-population any-enemy < 8)
> 	(soldier-count > 5)
> 	(strategic-number sn-maximum-town-size < 20)
> =>
> 	(set-strategic-number sn-maximum-town-size 255)
> 	(set-strategic-number sn-percent-enemy-sighted-response 100)
> 	(set-strategic-number sn-enemy-sighted-response-distance 50)
> 	(set-goal MILITARY 1)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(players-military-population any-enemy < 8)
	(soldier-count > 7)
	(strategic-number sn-maximum-town-size < 20)
=>
	(set-strategic-number sn-maximum-town-size 255)
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-enemy-sighted-response-distance 50)
	(set-goal MILITARY 1)
)
```

The condition was "I have more than 5 soldiers on land". Only its number has changed, from 5 to 7.

---

### 499

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - at least one of these:
>   - this is not so:
>     - the goal `gl-DRUSH` is `YES`
>   - at least one of these:
>     - the goal `gl-strategy` is `eternal-drush`
>     - this is not so:
>       - the goal `gl-DRUSH-CONTROL` is `MILITIAS-DONE`
>
> then:
>
> - skip the next 6 rules of the file
> - set the goal `gl-drush-waypoint-required` to 0
>
> Already defined in my file: `gl-DRUSH`, `YES`, `gl-strategy`, `eternal-drush`, `gl-DRUSH-CONTROL`, `MILITIAS-DONE`, `gl-drush-waypoint-required`.

**Vitruvius:** ```per
(defrule
	(or
		(not (goal gl-DRUSH YES))
		(or
			(goal gl-strategy eternal-drush)
			(not (goal gl-DRUSH-CONTROL MILITIAS-DONE))
		)
	)
=>
	(up-jump-rule 6)
	(set-goal gl-drush-waypoint-required 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 500

> **They ask:** My AI script will not load since I added this rule.
>
> ```per
> (defrule
> 	(goal combi 1)
> 	(goal dock-techs 1)
> 	(or
> 		(unit-type-count galley-line > 2)
> 		(or
> 			(unit-type-count-total cannon-galleon-line > 1)
> 			(unit-type-count-total fire-ship-line > 1)
> 		)
> 	)
> 	(can-research-with-escrow ri-shipwright)
> 	(release-escrow wood)
> 	(release-escrow food)
> 	(release-escrow gold)
> 	(release-escrow stone)
> 	(research ri-shipwright)
> 	(chat-local-to-self "research shipwright ")
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(goal combi 1)
	(goal dock-techs 1)
	(or
		(unit-type-count galley-line > 2)
		(or
			(unit-type-count-total cannon-galleon-line > 1)
			(unit-type-count-total fire-ship-line > 1)
		)
	)
	(can-research-with-escrow ri-shipwright)
=>
	(release-escrow wood)
	(release-escrow food)
	(release-escrow gold)
	(release-escrow stone)
	(research ri-shipwright)
	(chat-local-to-self "research shipwright ")
)
```

I have read it, not run it.

---

### 501

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I am in the Castle Age
>
> then:
>
> - set the goal `g-age-status` to `gv-castle-age`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `g-age-status`, `gv-castle-age`.

**Vitruvius:** ```per
(defrule
	(current-age == castle-age)
=>
	(set-goal g-age-status gv-castle-age)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 502

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(or
> 		(or
> 			(and
> 				(current-age == dark-age)
> 				(unit-type-count villager < villager-wonder-dark)
> 			)
> 			(and
> 				(current-age >= feudal-age)
> 				(unit-type-count villager < villager-wonder-feudal)
> 			)
> 		)
> 		(current-age == imperial-age)
> 	)
> 	(goal train-civ-goal 1)
> 	(can-train villager)
> =>
> 	(train villager)
> )
> ```

**Vitruvius:** When all of this is true:

- at least one of these:
  - at least one of these:
    - all of these:
      - I am in the Dark Age
      - I have fewer than `villager-wonder-dark` of `villager` alive
    - all of these:
      - I am in the Feudal Age or later
      - I have fewer than `villager-wonder-feudal` of `villager` alive
  - I am in the Imperial Age
- the goal `train-civ-goal` is 1
- `villager` can be trained now

then:

- train `villager`

`villager-wonder-dark`, `villager-wonder-feudal`, `train-civ-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 503

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(game-time > 150)
> 	(up-compare-const dm-UU-type == archer-type)
> 	(or
> 		(up-compare-goal gl-enemy-infantry-count > 6)
> 		(or
> 			(players-unit-type-count focus-player cavalry-archer-line > 6)
> 			(up-compare-goal gl-enemy-gunpowder-count > 4)
> 		)
> 	)
> =>
> 	(set-goal gl-dm-allow-UU-training 1)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(game-time > 150)
	(up-compare-const dm-UU-type == archer-type)
	(or
		(up-compare-goal gl-enemy-infantry-count > 6)
		(or
			(players-unit-type-count focus-player cavalry-archer-line > 6)
			(up-compare-goal gl-enemy-gunpowder-count > 4)
		)
	)
=>
	(set-goal gl-dm-allow-UU-training 1)
	(disable-self)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 504

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - at least one of these:
>   - the game has lasted more than 2100 seconds (35 minutes)
>   - the nearest wood lies more than 15 tiles from a drop site
> - the strategic number `sn-camp-max-distance` is below 60
>
> then:
>
> - set the strategic number `sn-camp-max-distance` to 60
> - set the strategic number `sn-defer-dropsite-update` to 1

**Vitruvius:** ```per
(defrule
	(or
		(game-time > 2100)
		(dropsite-min-distance wood > 15)
	)
	(strategic-number sn-camp-max-distance < 60)
=>
	(set-strategic-number sn-camp-max-distance 60)
	(set-strategic-number sn-defer-dropsite-update 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 505

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(goal g-age-status gv-dark-age)
> 	(unit-type-count villager > 9)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 60)
> 	(set-strategic-number sn-wood-gatherer-percentage 40)
> 	(set-strategic-number sn-gold-gatherer-percentage 0)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> ```

**Vitruvius:** The last bracket is missing. Every `(defrule` needs its own `)` at the end, and without it the whole file is refused.

```per
(defrule
	(goal g-age-status gv-dark-age)
	(unit-type-count villager > 9)
=>
	(set-strategic-number sn-food-gatherer-percentage 60)
	(set-strategic-number sn-wood-gatherer-percentage 40)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
)
```

I have read it, not run it.

---

### 506

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - this is not so:
>   - `ri-wheel-barrow` is open to my civilization and its requirements are met
> - this is not so:
>   - `ri-man-at-arms` is open to my civilization and its requirements are met
> - `ri-double-bit-axe` can be researched now
>
> then:
>
> - research `ri-double-bit-axe`
> - say "Researching double bit axe." to the allies

**Vitruvius:** ```per
(defrule
	(not (research-available ri-wheel-barrow))
	(not (research-available ri-man-at-arms))
	(can-research ri-double-bit-axe)
=>
	(research ri-double-bit-axe)
	(chat-to-allies "Researching double bit axe.")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 507

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(taunt-detected any-human-ally 199)
> =>
> 	(delete-unit galley)
> 	(delete-unit war-galley)
> 	(delete-unit galleon)
> 	(delete-unit fire-ship)
> 	(delete-unit fast-fire-ship)
> 	(acknowledge-taunt every-human 199)
> 	(chat-to-allies "Deleting some ships.")
> 	(set-goal gl-ship-timer 600)
> )
> ```

**Vitruvius:** When all of this is true:

- some human ally has sent taunt 199

then:

- delete one `galley`
- delete one `war-galley`
- delete one `galleon`
- delete one `fire-ship`
- delete one `fast-fire-ship`
- mark taunt 199 from every human player as heard
- say "Deleting some ships." to the allies
- set the goal `gl-ship-timer` to 600

`gl-ship-timer`: this name is not the game's own. The author must have defined it elsewhere with `defconst`, so look there for the meaning.

---

### 508

> **They ask:** This rule must wait until I am in the Imperial Age.
>
> ```per
> (defrule
> 	(population > 150)
> 	(up-compare-goal gl-trade-unit-count-total > 30)
> =>
> 	(set-goal gl-dm-allow-counter-halbs 0)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= imperial-age)
	(population > 150)
	(up-compare-goal gl-trade-unit-count-total > 30)
=>
	(set-goal gl-dm-allow-counter-halbs 0)
)
```

`(current-age >= imperial-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 509

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - my own player has sent taunt 237
>
> then:
>
> - set the goal `unit-goal` to `my-unique-unit-line`
> - set the goal `strategy-goal` to `sling`
> - set the goal `ranged-unit-type-goal` to 0
> - set the goal `control-goal` to 0
> - mark taunt 237 from my own player as heard
> - say "I sling" to the allies
>
> Already defined in my file: `unit-goal`, `strategy-goal`, `sling`, `ranged-unit-type-goal`, `control-goal`.

**Vitruvius:** ```per
(defrule
	(taunt-detected my-player-number 237)
=>
	(set-goal unit-goal my-unique-unit-line)
	(set-goal strategy-goal sling)
	(set-goal ranged-unit-type-goal 0)
	(set-goal control-goal 0)
	(acknowledge-taunt my-player-number 237)
	(chat-to-allies "I sling")
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 510

> **They ask:** Find the mistake in this rule, please. It should ask whether I have fewer than 3 of `town-center`, those under construction included.
>
> ```per
> (defrule
> 	(goal POSITION POCKET)
> 	(or
> 		(building-type-count-total town-center 3)
> 		(civilian-population < 90)
> 	)
> =>
> 	(up-jump-rule 7)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total town-center < 3)`.

```per
(defrule
	(goal POSITION POCKET)
	(or
		(building-type-count-total town-center < 3)
		(civilian-population < 90)
	)
=>
	(up-jump-rule 7)
)
```

I have read it, not run it.

---

### 511

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `attack-goal` is 1
> - the goal `strategy-goal` is `flush`
> - I am in the Feudal Age
> - the focus player has more than 0 of `watch-tower`, as far as I have seen
> - at least one of these:
>   - all of these:
>     - the focus player has more than 9 soldiers
>     - the focus player is in the Castle Age or later
>   - the focus player has more than 1 of `watch-tower`, as far as I have seen
>
> then:
>
> - set the goal `attack-goal` to 0
>
> Already defined in my file: `attack-goal`, `strategy-goal`, `flush`.

**Vitruvius:** ```per
(defrule
	(goal attack-goal 1)
	(goal strategy-goal flush)
	(current-age == feudal-age)
	(players-building-type-count focus-player watch-tower > 0)
	(or
		(and
			(players-military-population focus-player > 9)
			(players-current-age focus-player >= castle-age)
		)
		(players-building-type-count focus-player watch-tower > 1)
	)
=>
	(set-goal attack-goal 0)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 512

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(resource-found gold)
> =>
> 	(chat-local-to-self "Resource found: Gold")
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- I have found gold

then:

- write "Resource found: Gold" on my own screen only
- switch this rule off, so that it works only once

---

### 513

> **They ask:** Change one thing: it should ask whether the game has lasted more than 240 seconds (4 minutes).
>
> ```per
> (defrule
> 	(goal gl-strategy castle-drop)
> 	(game-time > 120)
> 	(building-type-count-total castle < 2)
> 	(strategic-number sn-percent-building-cancellation > 20)
> 	(strategic-number sn-percent-building-cancellation < 100)
> 	(not (player-in-game any-human-enemy))
> =>
> 	(set-strategic-number sn-percent-building-cancellation 10)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-strategy castle-drop)
	(game-time > 240)
	(building-type-count-total castle < 2)
	(strategic-number sn-percent-building-cancellation > 20)
	(strategic-number sn-percent-building-cancellation < 100)
	(not (player-in-game any-human-enemy))
=>
	(set-strategic-number sn-percent-building-cancellation 10)
)
```

The condition was "the game has lasted more than 120 seconds (2 minutes)". Only its number has changed, from 120 to 240.

---

### 514

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `unit-goal` is `gunpowder-class`
> - the goal `strategy-goal` is `boom`
> - I have more than `tc-level-two` of `town-center`, those under construction included
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
>
> then:
>
> - set the goal `strategy-goal` to `fast-imp`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `unit-goal`, `gunpowder-class`, `strategy-goal`, `boom`, `tc-level-two`, `water-islands`, `fast-imp`.

**Vitruvius:** ```per
(defrule
	(goal unit-goal gunpowder-class)
	(goal strategy-goal boom)
	(building-type-count-total town-center > tc-level-two)
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
=>
	(set-goal strategy-goal fast-imp)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 515

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(true)
> =>
> 	(set-strategic-number sn-stone_dropsite-distance 100)
> 	(set-strategic-number sn-gold-dropsite-distance 35)
> 	(disable-self)
> )
> ```

**Vitruvius:** `sn-stone_dropsite-distance` is not a strategic number. It is called `sn-stone-dropsite-distance`.

```per
(defrule
	(true)
=>
	(set-strategic-number sn-stone-dropsite-distance 100)
	(set-strategic-number sn-gold-dropsite-distance 35)
	(disable-self)
)
```

I have read it, not run it.

---

### 516

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `avoid-tc-goal` is at least 1
>
> then:
>
> - add 3 to the goal `temp-goal2`
>
> Already defined in my file: `avoid-tc-goal`, `temp-goal2`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal avoid-tc-goal >= 1)
=>
	(up-modify-goal temp-goal2 c:+ 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 517

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(goal gl-enemy-strategy NOT-EAGLERUSH)
> 	(or
> 		(players-unit-type-count any-enemy militiaman-line > 2)
> 		(players-unit-type-count any-enemy man-at-arms > 0)
> 	)
> =>
> 	(set-goal gl-enemy-strategy MAA-FLUSH)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-enemy-strategy` is `NOT-EAGLERUSH`
- at least one of these:
  - some enemy has more than 2 of `militiaman-line`, as far as I have seen
  - some enemy has more than 0 of `man-at-arms`, as far as I have seen

then:

- set the goal `gl-enemy-strategy` to `MAA-FLUSH`
- switch this rule off, so that it works only once

`gl-enemy-strategy`, `NOT-EAGLERUSH`, `MAA-FLUSH`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 518

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal gl-strategy fi-castle-drop)
> 	(or
> 		(unit-type-count-total trebuchet-set > 1)
> 		(gold-amount >= 300)
> 	)
> 	(unit-type-count-total monk-set < 6)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> 	(can-train monk)
> =>
> 	(train monk)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-strategy fi-castle-drop)
	(or
		(unit-type-count-total trebuchet-set > 1)
		(gold-amount >= 300)
	)
	(unit-type-count-total monk-set < 6)
	(up-compare-goal gl-current-age >= gv-castle-up)
	(can-train monk)
=>
	(train monk)
	(chat-local-to-self "training")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 519

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the game has lasted at least 1800 seconds (30 minutes)
> - the strategic number `sn-target-player-number` is what stands in the goal `closest-enemy-goal`
> - the target player has a population of fewer than `twenty-five-percent-pop`
> - at least one of these:
>   - the target player has a population of fewer than 10
>   - the strategic number `sn-maximum-town-size` is above 270
> - some enemy has a population of more than `fourty-percent-pop`
> - the goal `team-coordination-goal` is 1
>
> then:
>
> - set the strategic number `sn-focus-player-number` to what stands in the goal `second-enemy-goal`
> - set the strategic number `sn-target-player-number` to what stands in the goal `second-enemy-goal`
>
> Already defined in my file: `closest-enemy-goal`, `twenty-five-percent-pop`, `fourty-percent-pop`, `team-coordination-goal`, `second-enemy-goal`.

**Vitruvius:** ```per
(defrule
	(game-time >= 1800)
	(strategic-number sn-target-player-number g:== closest-enemy-goal)
	(players-population target-player < twenty-five-percent-pop)
	(or
		(players-population target-player < 10)
		(strategic-number sn-maximum-town-size > 270)
	)
	(players-population any-enemy > fourty-percent-pop)
	(goal team-coordination-goal 1)
=>
	(up-modify-sn sn-focus-player-number g:= second-enemy-goal)
	(up-modify-sn sn-target-player-number g:= second-enemy-goal)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 520

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy-class basic-class)
> 	(or
> 		(goal gl-strategy default)
> 		(up-compare-goal gl-current-age >= gv-castle-up)
> 	)
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(set-goal gl-advanced-archery heavy-archers)
> 	(disable-self)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy-class basic-class)
	(or
		(goal gl-strategy default)
		(up-compare-goal gl-current-age >= gv-castle-up)
	)
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(set-goal gl-advanced-archery heavy-archers)
	(disable-self)
)
```

I have read it, not run it.

---

### 521

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-current-age` is at least `gv-castle`
> - I have more than 0 of `castle`, those under construction included
> - I have more than 2 of `town-center`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 56
> - set the strategic number `sn-wood-gatherer-percentage` to 29
> - set the strategic number `sn-gold-gatherer-percentage` to 9
> - set the strategic number `sn-stone-gatherer-percentage` to 6
>
> Already defined in my file: `gl-current-age`, `gv-castle`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle)
	(building-type-count-total castle > 0)
	(building-type-count-total town-center > 2)
=>
	(set-strategic-number sn-food-gatherer-percentage 56)
	(set-strategic-number sn-wood-gatherer-percentage 29)
	(set-strategic-number sn-gold-gatherer-percentage 9)
	(set-strategic-number sn-stone-gatherer-percentage 6)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 522

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(or
> 		(building-type-count-total castle > 0)
> 		(stone-amount >= castle-stone)
> 	)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 32)
> 	(set-strategic-number sn-wood-gatherer-percentage 29)
> 	(set-strategic-number sn-gold-gatherer-percentage 19)
> 	(set-strategic-number sn-stone-gatherer-percentage 11)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-current-age` is at least `gv-feudal-up`
- at least one of these:
  - I have more than 0 of `castle`, those under construction included
  - I have at least `castle-stone` stone

then:

- set the strategic number `sn-food-gatherer-percentage` to 32
- set the strategic number `sn-wood-gatherer-percentage` to 29
- set the strategic number `sn-gold-gatherer-percentage` to 19
- set the strategic number `sn-stone-gatherer-percentage` to 11

`gl-current-age`, `gv-feudal-up`, `castle-stone`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 523

> **They ask:** Change one thing: it should ask whether I have fewer than 4 of `town-center`, those under construction included.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(building-type-count-total town-center < 2)
> 	(stone-amount < 200)
> =>
> 	(set-strategic-number sn-stone-gatherer-percentage 4)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(building-type-count-total town-center < 4)
	(stone-amount < 200)
=>
	(set-strategic-number sn-stone-gatherer-percentage 4)
)
```

The condition was "I have fewer than 2 of `town-center`, those under construction included". Only its number has changed, from 2 to 4.

---

### 524

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - `my-unique-research` can be researched now if the saved resources count
> - at least one of these:
>   - `my-unique-unit-upgrade` is researched
>   - I have more than 4 of `my-unique-unit-line` alive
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
		(unit-type-count my-unique-unit-line > 4)
	)
=>
	(release-escrow food)
	(release-escrow gold)
	(research my-unique-research)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 525

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock >= mixed-map-style)
> 	(wood-amount < 150)
> 	(up-compare-goal gl-food-villagers > 17)
> 	(or
> 		(building-type-count town-center < 2)
> 		(up-compare-goal gl-food-villagers > 25)
> 	)
> 	(up-compare-goal gl-wood-villagers < 18)
> 	(building-type-count-total dock == 0)
> 	(up-jump-rule 1)
> )
> ```

**Vitruvius:** The arrow `=>` is missing. Above it stand the conditions, below it the actions, and without it the game cannot tell them apart.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock >= mixed-map-style)
	(wood-amount < 150)
	(up-compare-goal gl-food-villagers > 17)
	(or
		(building-type-count town-center < 2)
		(up-compare-goal gl-food-villagers > 25)
	)
	(up-compare-goal gl-wood-villagers < 18)
	(building-type-count-total dock == 0)
=>
	(up-jump-rule 1)
)
```

I have read it, not run it.

---

### 526

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - `ri-fast-fire-ship` can be researched now if the saved resources count
>
> then:
>
> - free the saved wood
> - free the saved gold
> - save 0 percent of the wood that comes in
> - save 0 percent of the gold that comes in
> - research `ri-fast-fire-ship`
>
> Already defined in my file: `ri-fast-fire-ship`.

**Vitruvius:** ```per
(defrule
	(can-research-with-escrow ri-fast-fire-ship)
=>
	(release-escrow wood)
	(release-escrow gold)
	(set-escrow-percentage wood 0)
	(set-escrow-percentage gold 0)
	(research ri-fast-fire-ship)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 527

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(goal gl-eagles flush-counter-eagles)
> 	(goal gl-enemy-strategy MAA-FLUSH)
> 	(players-unit-type-count every-enemy archer-line < 3)
> 	(up-compare-goal gl-my-UU-count-total > 0)
> 	(building-type-count-total castle > 0)
> =>
> 	(set-goal gl-eagles 0)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-eagles` is `flush-counter-eagles`
- the goal `gl-enemy-strategy` is `MAA-FLUSH`
- every enemy has fewer than 3 of `archer-line`, as far as I have seen
- the goal `gl-my-UU-count-total` is above 0
- I have more than 0 of `castle`, those under construction included

then:

- set the goal `gl-eagles` to 0
- switch this rule off, so that it works only once

`gl-eagles`, `flush-counter-eagles`, `gl-enemy-strategy`, `MAA-FLUSH`, `gl-my-UU-count-total`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 528

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(goal gl-strategy turkish-fast-imp)
> 	(current-age == imperial-age)
> 	(game-time > 2200)
> =>
> 	(set-strategic-number sn-stone-gatherer-percentage 5)
> 	(set-strategic-number sn-stone-dropsite-distance 3)
> )
> ```

**Vitruvius:** ```per
(defrule
	(goal gl-strategy turkish-fast-imp)
	(current-age == imperial-age)
	(game-time > 2200)
=>
	(set-strategic-number sn-stone-gatherer-percentage 5)
	(set-strategic-number sn-stone-dropsite-distance 3)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 529

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is at least `islands-map-landing-style`
>
> then:
>
> - skip the next 3 rules of the file
>
> Already defined in my file: `islands-map-landing-style`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock >= islands-map-landing-style)
=>
	(up-jump-rule 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 530

> **They ask:** Find the mistake in this rule, please. It should ask whether I have at least `tc-level-three` of `town-center`, those under construction included.
>
> ```per
> (defrule
> 	(goal strategy-goal boom)
> 	(or
> 		(goal unit-goal archer)
> 		(and
> 			(goal unit-goal scorpion)
> 			(research-completed ri-light-cavalry)
> 		)
> 	)
> 	(building-type-count-total town-center tc-level-three)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 40)
> 	(set-strategic-number sn-wood-gatherer-percentage 43)
> 	(set-strategic-number sn-gold-gatherer-percentage 15)
> 	(set-strategic-number sn-stone-gatherer-percentage 2)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total town-center >= tc-level-three)`.

```per
(defrule
	(goal strategy-goal boom)
	(or
		(goal unit-goal archer)
		(and
			(goal unit-goal scorpion)
			(research-completed ri-light-cavalry)
		)
	)
	(building-type-count-total town-center >= tc-level-three)
=>
	(set-strategic-number sn-food-gatherer-percentage 40)
	(set-strategic-number sn-wood-gatherer-percentage 43)
	(set-strategic-number sn-gold-gatherer-percentage 15)
	(set-strategic-number sn-stone-gatherer-percentage 2)
)
```

I have read it, not run it.

---

### 531

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - the goal `gl-eagles` is `heavy-eagles`
> - I have more than 2 of `barracks`, those under construction included
> - I have more than 2 of `jaguar-man-line`, those in training included
> - I play `aztec`
> - I have been in this age for more than 300 seconds (5 minutes)
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 45
> - set the strategic number `sn-wood-gatherer-percentage` to 22
> - set the strategic number `sn-gold-gatherer-percentage` to 30
> - set the strategic number `sn-stone-gatherer-percentage` to 3
>
> Already defined in my file: `gl-eagles`, `heavy-eagles`.

**Vitruvius:** ```per
(defrule
	(goal gl-eagles heavy-eagles)
	(building-type-count-total barracks > 2)
	(unit-type-count-total jaguar-man-line > 2)
	(civ-selected aztec)
	(current-age-time > 300)
=>
	(set-strategic-number sn-food-gatherer-percentage 45)
	(set-strategic-number sn-wood-gatherer-percentage 22)
	(set-strategic-number sn-gold-gatherer-percentage 30)
	(set-strategic-number sn-stone-gatherer-percentage 3)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 532

> **They ask:** Explain this AI rule to me, line by line but without jargon.
>
> ```per
> (defrule
> 	(nand
> 		(or
> 			(unit-type-count-total mangonel-line > 0)
> 			(unit-type-count-total battering-ram-line > 0)
> 		)
> 		(population > almost-full-pop)
> 	)
> 	(up-compare-goal gl-my-UU-count-total < 150)
> 	(can-train my-unique-unit-line)
> =>
> 	(train my-unique-unit-line)
> )
> ```

**Vitruvius:** When all of this is true:

- not all of these together:
  - at least one of these:
    - I have more than 0 of `mangonel-line`, those in training included
    - I have more than 0 of `battering-ram-line`, those in training included
  - my population is more than `almost-full-pop`
- the goal `gl-my-UU-count-total` is below 150
- `my-unique-unit-line` can be trained now

then:

- train `my-unique-unit-line`

`almost-full-pop`, `gl-my-UU-count-total`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 533

> **They ask:** This rule must wait until I am in the Feudal Age.
>
> ```per
> (defrule
> 	(building-type-count-total mining-camp > 0)
> 	(dropsite-min-distance gold <= 5)
> =>
> 	(set-strategic-number sn-gold-dropsite-distance -1)
> 	(set-strategic-number sn-stone-dropsite-distance -1)
> 	(disable-self)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= feudal-age)
	(building-type-count-total mining-camp > 0)
	(dropsite-min-distance gold <= 5)
=>
	(set-strategic-number sn-gold-dropsite-distance -1)
	(set-strategic-number sn-stone-dropsite-distance -1)
	(disable-self)
)
```

`(current-age >= feudal-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 534

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - I am in the Imperial Age
> - I have less than 1000 food
> - I have more than 3000 wood
> - this is not so:
>   - the strategic number `sn-food-gatherer-percentage` is 40
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 40
> - set the strategic number `sn-wood-gatherer-percentage` to 30
> - set the strategic number `sn-gold-gatherer-percentage` to 10
> - set the strategic number `sn-stone-gatherer-percentage` to 10

**Vitruvius:** ```per
(defrule
	(current-age == imperial-age)
	(food-amount < 1000)
	(wood-amount > 3000)
	(not (strategic-number sn-food-gatherer-percentage == 40))
=>
	(set-strategic-number sn-food-gatherer-percentage 40)
	(set-strategic-number sn-wood-gatherer-percentage 30)
	(set-strategic-number sn-gold-gatherer-percentage 10)
	(set-strategic-number sn-stone-gatherer-percentage 10)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 535

> **They ask:** My AI script will not load since I added this rule. It should ask whether I have more than 0 of `university`, those under construction included.
>
> ```per
> (defrule
> 	(building-type-count-total university 0)
> 	(goal increase-town-size-goal 0)
> 	(research-available ri-man-at-arms)
> 	(players-unit-type-count every-enemy skirmisher-line > 24)
> 	(or
> 		(building-type-count-total stable < 1)
> 		(unit-type-count-total villager > 90)
> 	)
> 	(building-type-count-total stable < 2)
> 	(wood-amount >= 175)
> =>
> 	(set-goal increase-town-size-goal stable)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total university > 0)`.

```per
(defrule
	(building-type-count-total university > 0)
	(goal increase-town-size-goal 0)
	(research-available ri-man-at-arms)
	(players-unit-type-count every-enemy skirmisher-line > 24)
	(or
		(building-type-count-total stable < 1)
		(unit-type-count-total villager > 90)
	)
	(building-type-count-total stable < 2)
	(wood-amount >= 175)
=>
	(set-goal increase-town-size-goal stable)
	(enable-timer increase-town-size-timer 3)
)
```

I have read it, not run it.

---

### 536

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-strategy` is `sling`
> - the goal `gl-current-age` is at least `gv-feudal`
> - the map is `migration`
> - I have more than 0 of `market`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 32
> - set the strategic number `sn-wood-gatherer-percentage` to 44
> - set the strategic number `sn-gold-gatherer-percentage` to 20
> - set the strategic number `sn-stone-gatherer-percentage` to 4
>
> Already defined in my file: `gl-strategy`, `sling`, `gl-current-age`, `gv-feudal`.

**Vitruvius:** ```per
(defrule
	(goal gl-strategy sling)
	(up-compare-goal gl-current-age >= gv-feudal)
	(map-type migration)
	(building-type-count-total market > 0)
=>
	(set-strategic-number sn-food-gatherer-percentage 32)
	(set-strategic-number sn-wood-gatherer-percentage 44)
	(set-strategic-number sn-gold-gatherer-percentage 20)
	(set-strategic-number sn-stone-gatherer-percentage 4)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 537

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(goal gl-strategy mongol-boom)
> 	(current-age >= castle-age)
> 	(building-type-count-total town-center > 3)
> 	(up-compare-goal gl-current-age >= gv-castle-up)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 41)
> 	(set-strategic-number sn-wood-gatherer-percentage 40)
> 	(set-strategic-number sn-gold-gatherer-percentage 23)
> 	(set-strategic-number sn-stone-gatherer-percentage 6)
> )
> ```

**Vitruvius:** When all of this is true:

- the goal `gl-strategy` is `mongol-boom`
- I am in the Castle Age or later
- I have more than 3 of `town-center`, those under construction included
- the goal `gl-current-age` is at least `gv-castle-up`

then:

- set the strategic number `sn-food-gatherer-percentage` to 41
- set the strategic number `sn-wood-gatherer-percentage` to 40
- set the strategic number `sn-gold-gatherer-percentage` to 23
- set the strategic number `sn-stone-gatherer-percentage` to 6

`gl-strategy`, `mongol-boom`, `gl-current-age`, `gv-castle-up`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 538

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-feudal-up)
> 	(building-type-count-total barracks > 2)
> 	(goal TC 0)
> 	(current-age >= castle-age)
> 	(current-age-time > 170)
> =>
> 	(set-strategic-number sn-food-gatherer-percentage 39)
> 	(set-strategic-number sn-wood-gatherer-percentage 28)
> 	(set-strategic-number sn-gold-gatherer-percentage 33)
> 	(up-modify-sn sn-gold-gatherer-percentage g:- gl-gathered-relics)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-current-age >= gv-feudal-up)
	(building-type-count-total barracks > 2)
	(goal TC 0)
	(current-age >= castle-age)
	(current-age-time > 170)
=>
	(set-strategic-number sn-food-gatherer-percentage 39)
	(set-strategic-number sn-wood-gatherer-percentage 28)
	(set-strategic-number sn-gold-gatherer-percentage 33)
	(up-modify-sn sn-gold-gatherer-percentage g:- gl-gathered-relics)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 539

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - none of these:
>   - `ri-galleon` is open to my civilization and its requirements are met
>   - `ri-fast-fire-ship` is open to my civilization and its requirements are met
> - `ri-cannon-galleon` can be researched now if the saved resources count
>
> then:
>
> - free the saved food
> - free the saved wood
> - research `ri-cannon-galleon`
>
> Already defined in my file: `ri-fast-fire-ship`, `ri-cannon-galleon`.

**Vitruvius:** ```per
(defrule
	(nor
		(research-available ri-galleon)
		(research-available ri-fast-fire-ship)
	)
	(can-research-with-escrow ri-cannon-galleon)
=>
	(release-escrow food)
	(release-escrow wood)
	(research ri-cannon-galleon)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 540

> **They ask:** Find the mistake in this rule, please. It should ask whether I have exactly 0 of `castle`, those under construction included.
>
> ```per
> (defrule
> 	(up-compare-goal gl-current-age >= gv-castle)
> 	(building-type-count-total castle 0)
> 	(strategic-number sn-stone-gatherer-percentage < 25)
> =>
> 	(up-modify-sn sn-food-gatherer-percentage c:- 6)
> 	(up-modify-sn sn-wood-gatherer-percentage c:- 7)
> 	(up-modify-sn sn-gold-gatherer-percentage c:- 8)
> 	(set-strategic-number sn-stone-gatherer-percentage 25)
> )
> ```

**Vitruvius:** `building-type-count-total` lacks its comparison. It has to say how it compares: `(building-type-count-total castle == 0)`.

```per
(defrule
	(up-compare-goal gl-current-age >= gv-castle)
	(building-type-count-total castle == 0)
	(strategic-number sn-stone-gatherer-percentage < 25)
=>
	(up-modify-sn sn-food-gatherer-percentage c:- 6)
	(up-modify-sn sn-wood-gatherer-percentage c:- 7)
	(up-modify-sn sn-gold-gatherer-percentage c:- 8)
	(set-strategic-number sn-stone-gatherer-percentage 25)
)
```

I have read it, not run it.

---

### 541

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the game has lasted less than 10 seconds
> - the goal `gl-rush-suitability-on-map` is not `GOOD`
>
> then:
>
> - set the goal `gl-strategy` to `regicide-strategy`
> - set the goal `gl-strategy-aggressiveness-level` to `LOW`
> - set the goal `gl-strategy-type` to `FC2`
> - switch this rule off, so that it works only once
>
> Already defined in my file: `gl-rush-suitability-on-map`, `GOOD`, `gl-strategy`, `regicide-strategy`, `gl-strategy-aggressiveness-level`, `LOW`, `gl-strategy-type`, `FC2`.

**Vitruvius:** ```per
(defrule
	(game-time < 10)
	(up-compare-goal gl-rush-suitability-on-map != GOOD)
=>
	(set-goal gl-strategy regicide-strategy)
	(set-goal gl-strategy-aggressiveness-level LOW)
	(set-goal gl-strategy-type FC2)
	(disable-self)
)
```

It works once and then switches itself off.

---

### 542

> **They ask:** What does this rule do?
>
> ```per
> (defrule
> 	(game-time > 180)
> =>
> 	(set-strategic-number sn-maximum-town-size 15)
> 	(disable-self)
> )
> ```

**Vitruvius:** When all of this is true:

- the game has lasted more than 180 seconds (3 minutes)

then:

- set the strategic number `sn-maximum-town-size` to 15
- switch this rule off, so that it works only once

---

### 543

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - the goal `gl-villager-micro-function` is at least 0
>
> then:
>
> - skip the next 29 rules of the file
>
> Already defined in my file: `gl-villager-micro-function`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-villager-micro-function >= 0)
=>
	(up-jump-rule 29)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 544

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-eew-strategy-type` is at least `fast-imp`
> - the goal `SLING` is 0
> - the goal `gl-current-age` is at least `gv-castle-up`
> - I have more than 2 of `barracks`, those under construction included
> - I have fewer than what stands in the goal `gl-max-farm-count` of `farm`, those under construction included
>
> then:
>
> - set the goal `gl-farming` to 1
>
> Already defined in my file: `gl-eew-strategy-type`, `fast-imp`, `SLING`, `gl-current-age`, `gv-castle-up`, `gl-max-farm-count`, `gl-farming`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-eew-strategy-type >= fast-imp)
	(goal SLING 0)
	(up-compare-goal gl-current-age >= gv-castle-up)
	(building-type-count-total barracks > 2)
	(building-type-count-total farm g:< gl-max-farm-count)
=>
	(set-goal gl-farming 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 545

> **They ask:** This rule breaks my AI. What is wrong?
>
> ```per
> (defrule
> 	(strategic-number sn-minimum_water-body-size-for-dock == wood-exhaustion)
> =>
> 	(set-goal gl-advanced-archery 0)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock == wood-exhaustion)
=>
	(set-goal gl-advanced-archery 0)
)
```

I have read it, not run it.

---

### 546

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `gl-current-age` is `gv-castle`
> - I have been in this age for at least 270 seconds (4 minutes 30)
> - I have more than 2 of `town-center`, those under construction included
>
> then:
>
> - set the strategic number `sn-food-gatherer-percentage` to 48
> - set the strategic number `sn-wood-gatherer-percentage` to 35
> - set the strategic number `sn-gold-gatherer-percentage` to 17
>
> Already defined in my file: `gl-current-age`, `gv-castle`.

**Vitruvius:** ```per
(defrule
	(goal gl-current-age gv-castle)
	(current-age-time >= 270)
	(building-type-count-total town-center > 2)
=>
	(set-strategic-number sn-food-gatherer-percentage 48)
	(set-strategic-number sn-wood-gatherer-percentage 35)
	(set-strategic-number sn-gold-gatherer-percentage 17)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 547

> **They ask:** I found this rule in an AI script. Tell me in plain words what it does.
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock < water-mixed)
> 	(current-age == dark-age)
> 	(game-time > 30)
> 	(game-time < 300)
> 	(up-compare-goal strategy-goal != boom)
> 	(goal unit-goal knight)
> 	(building-type-count gate > 0)
> =>
> 	(set-goal control-goal 0)
> 	(set-goal ranged-unit-type-goal 0)
> 	(set-goal strategy-goal boom)
> 	(set-goal unit-goal knight)
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-minimum-water-body-size-for-dock` is below `water-mixed`
- I am in the Dark Age
- the game has lasted more than 30 seconds
- the game has lasted less than 300 seconds (5 minutes)
- the goal `strategy-goal` is not `boom`
- the goal `unit-goal` is `knight`
- I have more than 0 finished `gate`

then:

- set the goal `control-goal` to 0
- set the goal `ranged-unit-type-goal` to 0
- set the goal `strategy-goal` to `boom`
- set the goal `unit-goal` to `knight`

`water-mixed`, `strategy-goal`, `boom`, `unit-goal`, `control-goal`, `ranged-unit-type-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 548

> **They ask:** I want to see on my screen when this rule works, but the other players must not see it.
>
> ```per
> (defrule
> 	(up-compare-goal gl-unit-selection-block != 1)
> 	(goal gl-strategy default)
> 	(goal CASTLE 4)
> 	(up-compare-goal gl-enemy-eew-count < 4)
> 	(players-civ focus-player mayan)
> =>
> 	(set-goal CASTLE 2)
> )
> ```

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(goal CASTLE 4)
	(up-compare-goal gl-enemy-eew-count < 4)
	(players-civ focus-player mayan)
=>
	(set-goal CASTLE 2)
	(chat-local-to-self "rule worked")
)
```

`chat-local-to-self` writes on your own screen only. Take the line out again before you give the AI to others.

---

### 549

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - I have more than 2 of `town-center`, those under construction included
> - I have fewer than 100 civilians
> - I play `mayan`
>
> then:
>
> - add 2 to the strategic number `sn-food-gatherer-percentage`
> - take 1 from the strategic number `sn-wood-gatherer-percentage`
> - take 1 from the strategic number `sn-gold-gatherer-percentage`

**Vitruvius:** ```per
(defrule
	(building-type-count-total town-center > 2)
	(civilian-population < 100)
	(civ-selected mayan)
=>
	(up-modify-sn sn-food-gatherer-percentage c:+ 2)
	(up-modify-sn sn-wood-gatherer-percentage c:- 1)
	(up-modify-sn sn-gold-gatherer-percentage c:- 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 550

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(up-compare-goal strategy-goal != boom)
> 	(goal unit-goal knight)
> 	(dropsite-min-distance stone <= 6)
> 	(building-type-count-total town-center >= tc-level-three)
> 	(goal control-goal my-unique-unit-line)
> 	(civilian-population < 100)
> =>
> 	(set-strategic-number sn-food-gatherer-percent 46)
> 	(set-strategic-number sn-wood-gatherer-percentage 30)
> 	(set-strategic-number sn-gold-gatherer-percentage 18)
> 	(set-strategic-number sn-stone-gatherer-percentage 6)
> )
> ```

**Vitruvius:** `sn-food-gatherer-percent` is not a strategic number. It is called `sn-food-gatherer-percentage`.

```per
(defrule
	(up-compare-goal strategy-goal != boom)
	(goal unit-goal knight)
	(dropsite-min-distance stone <= 6)
	(building-type-count-total town-center >= tc-level-three)
	(goal control-goal my-unique-unit-line)
	(civilian-population < 100)
=>
	(set-strategic-number sn-food-gatherer-percentage 46)
	(set-strategic-number sn-wood-gatherer-percentage 30)
	(set-strategic-number sn-gold-gatherer-percentage 18)
	(set-strategic-number sn-stone-gatherer-percentage 6)
)
```

I have read it, not run it.

---

### 551

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
> - I have more than 0 of `siege-workshop`, those under construction included
> - I have more than 0 of `watch-tower`, those under construction included
> - I have exactly 0 of `castle`, those under construction included
> - the goal `unit-goal` is `my-unique-unit-line`
>
> then:
>
> - set the strategic number `sn-wood-modifier-percentage` to -15
> - set the strategic number `sn-gold-modifier-percentage` to 15
>
> Already defined in my file: `water-islands`, `unit-goal`.

**Vitruvius:** ```per
(defrule
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(building-type-count-total siege-workshop > 0)
	(building-type-count-total watch-tower > 0)
	(building-type-count-total castle == 0)
	(goal unit-goal my-unique-unit-line)
=>
	(set-strategic-number sn-wood-modifier-percentage -15)
	(set-strategic-number sn-gold-modifier-percentage 15)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 552

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(strategic-number sn-minimum-water-body-size-for-dock != wood-exhaustion)
> 	(up-compare-const gv-michi-style == 1)
> 	(soldier-count > 100)
> 	(civilian-population < 70)
> 	(population-cap < 240)
> =>
> 	(up-jump-rule 106)
> )
> ```

**Vitruvius:** When all of this is true:

- the strategic number `sn-minimum-water-body-size-for-dock` is not `wood-exhaustion`
- the constant `gv-michi-style` is 1
- I have more than 100 soldiers on land
- I have fewer than 70 civilians
- the population limit of the game is below 240

then:

- skip the next 106 rules of the file

`wood-exhaustion`, `gv-michi-style`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 553

> **They ask:** This rule must wait until I am in the Castle Age.
>
> ```per
> (defrule
> 	(or
> 		(up-compare-goal gl-current-age >= gv-castle-up)
> 		(or
> 			(game-time > 2400)
> 			(and
> 				(up-compare-goal gl-target-player-distance < 33)
> 				(population > 90)
> 			)
> 		)
> 	)
> =>
> 	(set-goal gl-strategy default)
> )
> ```

**Vitruvius:** ```per
(defrule
	(current-age >= castle-age)
	(or
		(up-compare-goal gl-current-age >= gv-castle-up)
		(or
			(game-time > 2400)
			(and
				(up-compare-goal gl-target-player-distance < 33)
				(population > 90)
			)
		)
	)
=>
	(set-goal gl-strategy default)
)
```

`(current-age >= castle-age)` is one more condition. `>=` keeps it true in every later age; `==` would hold in that age alone.

---

### 554

> **They ask:** I need a rule for my `.per` file. When all of this is true:
>
> - the goal `gl-unit-selection-block` is not 1
> - the goal `gl-strategy` is `default`
> - the constant `gv-michi-style` is not 1
> - I have more than 5 of `knight-line`, those in training included
> - I have exactly 0 of `castle`, those under construction included
> - the goal `gl-current-age` is at least `gv-feudal-up`
>
> then:
>
> - set the goal `gl-advanced-cavalry` to `heavy-knights`
> - skip the next rule of the file
>
> Already defined in my file: `gl-unit-selection-block`, `gl-strategy`, `default`, `gv-michi-style`, `gl-current-age`, `gv-feudal-up`, `gl-advanced-cavalry`, `heavy-knights`.

**Vitruvius:** ```per
(defrule
	(up-compare-goal gl-unit-selection-block != 1)
	(goal gl-strategy default)
	(up-compare-const gv-michi-style != 1)
	(unit-type-count-total knight-line > 5)
	(building-type-count-total castle == 0)
	(up-compare-goal gl-current-age >= gv-feudal-up)
=>
	(set-goal gl-advanced-cavalry heavy-knights)
	(up-jump-rule 1)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 555

> **They ask:** Find the mistake in this rule, please.
>
> ```per
> (defrule
> 	(goal increase-town-size-goal 0)
> 	(strategic-number sn-minimum_water-body-size-for-dock < water-islands)
> 	(goal unit-goal knight)
> 	(goal strategy-goal rush)
> 	(or
> 		(research-completed ri-elite-skirmisher)
> 		(unit-type-count hand-cannoneer > 2)
> 	)
> 	(building-type-count-total town-center >= tc-level-four)
> 	(building-type-count-total archery-range < 4)
> 	(not (goal control-goal my-unique-unit-line))
> 	(wood-amount >= 500)
> =>
> 	(set-goal increase-town-size-goal archery-range)
> 	(enable-timer increase-town-size-timer 3)
> )
> ```

**Vitruvius:** `sn-minimum_water-body-size-for-dock` is not a strategic number. It is called `sn-minimum-water-body-size-for-dock`.

```per
(defrule
	(goal increase-town-size-goal 0)
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(goal unit-goal knight)
	(goal strategy-goal rush)
	(or
		(research-completed ri-elite-skirmisher)
		(unit-type-count hand-cannoneer > 2)
	)
	(building-type-count-total town-center >= tc-level-four)
	(building-type-count-total archery-range < 4)
	(not (goal control-goal my-unique-unit-line))
	(wood-amount >= 500)
=>
	(set-goal increase-town-size-goal archery-range)
	(enable-timer increase-town-size-timer 3)
)
```

I have read it, not run it.

---

### 556

> **They ask:** Write me one rule for my AI script. When all of this is true:
>
> - I have at least 15 of `camel` alive
> - `ri-heavy-camel` can be researched now
>
> then:
>
> - research `ri-heavy-camel`

**Vitruvius:** ```per
(defrule
	(unit-type-count camel >= 15)
	(can-research ri-heavy-camel)
=>
	(research ri-heavy-camel)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 557

> **They ask:** hey what is this rule for
>
> ```per
> (defrule
> 	(research-available imperial-age)
> 	(civilian-population >= max-civ)
> 	(players-unit-type-count any-ally villager > fourty-percent-pop)
> 	(food-amount < 500)
> 	(gold-amount >= 800)
> =>
> 	(set-goal tribute-goal 3)
> )
> ```

**Vitruvius:** When all of this is true:

- `imperial-age` is open to my civilization and its requirements are met
- I have at least `max-civ` civilians
- some ally has more than `fourty-percent-pop` of `villager`, as far as I have seen
- I have less than 500 food
- I have at least 800 gold

then:

- set the goal `tribute-goal` to 3

`max-civ`, `fourty-percent-pop`, `tribute-goal`: these names are not the game's own. The author must have defined them elsewhere with `defconst`, so look there for the meaning.

---

### 558

> **They ask:** Can you put this into an AI rule? When all of this is true:
>
> - none of these:
>   - `ri-padded-archer-armor` is open to my civilization and its requirements are met
>   - `ri-leather-archer-armor` is open to my civilization and its requirements are met
> - this is not so:
>   - `ri-ring-archer-armor` is open to my civilization and its requirements are met
>
> then:
>
> - skip the next 2 rules of the file

**Vitruvius:** ```per
(defrule
	(nor
		(research-available ri-padded-archer-armor)
		(research-available ri-leather-archer-armor)
	)
	(not (research-available ri-ring-archer-armor))
=>
	(up-jump-rule 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

### 559

> **They ask:** One AI rule, please, for Definitive Edition. When all of this is true:
>
> - the goal `increase-town-size-goal` is 0
> - the strategic number `sn-minimum-water-body-size-for-dock` is below `water-islands`
> - the goal `unit-goal` is `knight`
> - the goal `strategy-goal` is `rush`
> - I have at least `tc-level-two` of `town-center`, those under construction included
> - I have exactly 0 finished `siege-workshop`
> - I am in the Castle Age or later
> - the goal `anti-cavalry-threat-goal` is 0
>
> then:
>
> - skip the next 2 rules of the file
>
> Already defined in my file: `increase-town-size-goal`, `water-islands`, `unit-goal`, `strategy-goal`, `rush`, `tc-level-two`, `anti-cavalry-threat-goal`.

**Vitruvius:** ```per
(defrule
	(goal increase-town-size-goal 0)
	(strategic-number sn-minimum-water-body-size-for-dock < water-islands)
	(goal unit-goal knight)
	(goal strategy-goal rush)
	(building-type-count-total town-center >= tc-level-two)
	(building-type-count siege-workshop == 0)
	(current-age >= castle-age)
	(goal anti-cavalry-threat-goal 0)
=>
	(up-jump-rule 2)
)
```

It is asked again in every pass, for nothing in it switches it off.

---

[Next page](rules_v1_09.md)
