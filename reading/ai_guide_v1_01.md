# AI scripts: every command, the laws, mendings, and whole AIs, page 1 of 10

### 1

> **They ask:** Which word holds the whole line of the Teutonic Knight in an AI script?

**Vitruvius:** Use the line, `teutonic-knight-line`. In it: Teutonic Knight (`teutonic-knight`, 25), Elite Teutonic Knight (`elite-teutonic-knight`, 554). They come from: Castle.

```per
(defrule
    (can-train teutonic-knight-line)
    (unit-type-count-total teutonic-knight-line < 15)
=>
    (train teutonic-knight-line)
)
```

---

### 2

> **They ask:** Which condition counts the soldiers who stayed at home?

**Vitruvius:** `defend-soldier-count`: all land soldiers who are not attacking. Together with `attack-soldier-count` it gives `soldier-count`.

```per
(defrule
    (defend-soldier-count < 5)
    (can-train spearman-line)
=>
    (train spearman-line)
)
```

---

### 3

> **They ask:** I set the gold escrow to 50 but my stockpile is still free. Why?

**Vitruvius:** `(set-escrow-percentage food 50)` sets aside half of what villagers bring from now on. What already lies in store stays free. Escrowed goods are shown in the same total, and `train` and `build` cannot touch them until they are released.

```per
(defrule
    (current-age == feudal-age)
    (building-type-count-total market >= 1)
=>
    (set-escrow-percentage food 50)
    (set-escrow-percentage gold 50)
    (disable-self)
)

(defrule
    (can-research-with-escrow castle-age)
=>
    (release-escrow food)
    (release-escrow gold)
    (research castle-age)
)
```

---

### 4

> **They ask:** How does my AI train the Kipchak and count its upgrades too?

**Vitruvius:** Use the line, `kipchak-line`. In it: Kipchak (`kipchak`, 1231), Elite Kipchak (`elite-kipchak`, 1233). They come from: Castle.

```per
(defrule
    (can-train kipchak-line)
    (unit-type-count-total kipchak-line < 15)
=>
    (train kipchak-line)
)
```

---

### 5

> **They ask:** How many things does `up-add-cost-data` take, and in which order?

**Vitruvius:** Three: `GoalId`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-add-cost-data gl-army-food c: 2)
```

---

### 6

> **They ask:** Can I give my scenario AI more gold at the start through a strategic number?

**Vitruvius:** `sn-add-starting-resource-gold`, and the like for food, wood and stone. It is a cheat, so only for scenarios.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-add-starting-resource-gold 500)
    (set-strategic-number sn-add-starting-resource-food 500)
    (disable-self)
)
```

---

### 7

> **They ask:** In DE, Regicide can be ticked as an extra mode. How does my AI see it?

**Vitruvius:** `(fe-sub-game-type == sub-game-type-regicide)`. There are also empire-wars, sudden-death and king-of-the-hill, and several can be on at once.

```per
(defrule
    (fe-sub-game-type == sub-game-type-sudden-death)
=>
    (up-assign-builders c: castle c: 8)
    (disable-self)
)
```

---

### 8

> **They ask:** I keep mixing up the parameters of `up-get-fact-min`. Which come in which place?

**Vitruvius:** Four: `PlayerNumber`, `FactId`, `FactParameter` and `OutputGoalId`. It may stand on either side of `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. For example:

```per
(up-get-fact-min any-enemy military-population 0 gl-least)
```

---

### 9

> **They ask:** What is the exact form of `building-count-total`?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(building-count-total < 15)
```

---

### 10

> **They ask:** What is the exact form of `players-tribute-memory`?

**Vitruvius:** Four: `PlayerNumber`, `Resource`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(players-tribute-memory 1 gold >= 200)
```

---

### 11

> **They ask:** Which word holds the whole line of the Militia in an AI script?

**Vitruvius:** Use the line, `militiaman-line`. In it: Militia (`militiaman`, 74), Man-at-Arms (`man-at-arms`, 75), Long Swordsman (`long-swordsman`, 77), Two-Handed Swordsman (`two-handed-swordsman`, 473), Champion (`champion`, 567), Legionary (`legionary`, 1793). They come from: Barracks.

```per
(defrule
    (can-train militiaman-line)
    (unit-type-count-total militiaman-line < 15)
=>
    (train militiaman-line)
)
```

---

### 12

> **They ask:** What is Winged Hussar called in a .per file?

**Vitruvius:** The name is `ri-winged-hussar` (technology 786, Stable, from the Imperial Age on).

```per
(defrule
    (can-research ri-winged-hussar)
=>
    (research ri-winged-hussar)
)
```

---

### 13

> **They ask:** How do I attack when my army is larger than the enemy's?

**Vitruvius:** Store his number in a goal and compare with `g:`. `players-military-population` counts all his soldiers, seen or not; kings are left out.

```per
(defconst gl-his-army 101)
(defconst t-look 1)

(defrule
    (true)
=>
    (enable-timer t-look 30)
    (disable-self)
)

(defrule
    (timer-triggered t-look)
=>
    (up-get-target-fact military-population 0 gl-his-army)
    (up-modify-goal gl-his-army c:+ 10)
    (enable-timer t-look 30)
)

(defrule
    (military-population g:> gl-his-army)
    (players-military-population target-player > 0)
=>
    (set-strategic-number sn-percent-attack-soldiers 90)
)
```

---

### 14

> **They ask:** How do I send my army after relics?

**Vitruvius:** `sn-special-attack-type1` 1 makes monasteries and monks with relics a target, and `sn-special-attack-influence1` above 0 says how much they draw.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-special-attack-type1 1)
    (set-strategic-number sn-special-attack-influence1 100)
    (disable-self)
)
```

---

### 15

> **They ask:** Which fact counts everything I have trained?

**Vitruvius:** `unit-count`, villagers and soldiers alike. Units still in the queue are left out.

```per
(defrule
    (unit-count > 100)
=>
    (set-strategic-number sn-maximum-town-size 34)
    (disable-self)
)
```

---

### 16

> **They ask:** What is Treadmill Crane called in a .per file?

**Vitruvius:** The name is `ri-stonecutting`, and DE also knows `ri-treadmill-crane` (technology 54, University, from the Castle Age on).

```per
(defrule
    (can-research ri-stonecutting)
=>
    (research ri-stonecutting)
)
```

---

### 17

> **They ask:** What is Halberdier called in a .per file?

**Vitruvius:** The name is `ri-halberdier` (technology 429, Barracks, from the Imperial Age on).

```per
(defrule
    (can-research ri-halberdier)
=>
    (research ri-halberdier)
)
```

---

### 18

> **They ask:** What is the exact form of `can-build-wall`?

**Vitruvius:** Two: `Perimeter` and `WallId`. It is a condition and stands before `=>`. For example:

```per
(can-build-wall 2 palisade-wall)
```

---

### 19

> **They ask:** What is the use of sn-food-modifier-percentage, when there is sn-food-gatherer-percentage?

**Vitruvius:** The two are added. So one part of your script can hold the basic plan, and another can add 10 for a while and take it off again. In DE the modifier itself must not be below 0.

```per
(defrule
    (food-amount < 100)
=>
    (set-strategic-number sn-food-modifier-percentage 10)
)

(defrule
    (food-amount > 400)
=>
    (set-strategic-number sn-food-modifier-percentage 0)
)
```

---

### 20

> **They ask:** How does an AI script research Howdah?

**Vitruvius:** The name is `ri-howdah` (technology 626, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-howdah)
=>
    (research ri-howdah)
)
```

---

### 21

> **They ask:** How does an AI script research Paiks?

**Vitruvius:** The name is `ri-paiks` (technology 833, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-paiks)
=>
    (research ri-paiks)
)
```

---

### 22

> **They ask:** How can I put 200 gold aside at once, without waiting for new gold?

**Vitruvius:** `(up-modify-escrow gold c:+ 200)` moves it into escrow now. `c:- 200` frees it again, and `c:= 0` frees all.

```per
(defrule
    (gold-amount > 1000)
    (escrow-amount gold < 200)
=>
    (up-modify-escrow gold c:= 200)
)
```

---

### 23

> **They ask:** Can the size of my attack groups vary a little?

**Vitruvius:** `sn-attack-group-size-randomness` adds a chance number between 0 and its value to the least size, once for each group.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-attack-group-size-randomness 3)
    (disable-self)
)
```

---

### 24

> **They ask:** Write the AI rule that researches Scale Mail Armor.

**Vitruvius:** The name is `ri-scale-mail` (technology 74, Blacksmith, from the Feudal Age on). Not `ri-scale-mail-armor`: the game keeps its own old word here.

```per
(defrule
    (can-research ri-scale-mail)
=>
    (research ri-scale-mail)
)
```

---

### 25

> **They ask:** How do I order the units of my search to attack those I found?

**Vitruvius:** `(up-target-objects 0 action-default -1 -1)`: 0 spreads your men over all the targets found, 1 sends them at the target object alone. `action-default` is a right click. The last two are formation and stance, -1 for no change.

```per
(defrule
    (unit-type-count trebuchet >= 2)
    (players-building-type-count target-player castle > 0)
=>
    (up-full-reset-search)
    (up-modify-sn sn-focus-player-number s:= sn-target-player-number)
    (up-find-local c: trebuchet c: 10)
    (up-find-remote c: castle c: 1)
    (up-target-objects 0 action-default -1 -1)
    (disable-self)
)
```

---

### 26

> **They ask:** I keep mixing up the parameters of `up-gather-inside`. Which come in which place?

**Vitruvius:** Four: `typeOp`, `BuildingId`, `typeOp` and `Option`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-gather-inside c: castle c: 1)
```

---

### 27

> **They ask:** How do I send selected units to a place?

**Vitruvius:** `(up-target-point gl-spot-x action-patrol -1 -1)`: the point, the action, the formation, the stance. `action-move` walks without fighting, and `action-attack-move` and `action-patrol` fight on the way.

```per
(defconst gl-spot-x 101)
(defconst gl-spot-y 102)

(defrule
    (unit-type-count knight-line >= 6)
=>
    (up-get-point position-center gl-spot-x)
    (up-full-reset-search)
    (up-find-local c: knight-line c: 20)
    (up-target-point gl-spot-x action-patrol -1 -1)
    (disable-self)
)
```

---

### 28

> **They ask:** Does it need more than this?
>
> ```per
> (defrule
>     (food-amount > 400)
> =>
>     (build archery-range)
> )
> ```

**Vitruvius:** Yes: without `can-build` the order may block the queue of this building, and without a count it is given for ever.

```per
(defrule
    (can-build archery-range)
    (building-type-count-total archery-range < 2)
=>
    (build archery-range)
)
```

---

### 29

> **They ask:** How do I ask whether the game is conquest only?

**Vitruvius:** `(victory-condition conquest)`. The others are standard, time-limit, score and custom.

```per
(defrule
    (not (victory-condition conquest))
    (can-build wonder)
    (military-population > 80)
    (building-type-count-total wonder < 1)
=>
    (build wonder)
)
```

---

### 30

> **They ask:** Write the AI rule that researches Forced Levy.

**Vitruvius:** The name is `ri-forced-levy` (technology 625, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-forced-levy)
=>
    (research ri-forced-levy)
)
```

---

### 31

> **They ask:** How does an AI script research Ironclad?

**Vitruvius:** The name is `ri-ironclad` (technology 489, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-ironclad)
=>
    (research ri-ironclad)
)
```

---

### 32

> **They ask:** What is the exact form of `fe-filter-garrisoned`?

**Vitruvius:** Two: `typeOp` and `Option`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(fe-filter-garrisoned c: 2)
```

---

### 33

> **They ask:** My AI has 10 gatherers, `sn-gold-gatherer-percentage` is 60. How many go to gold?

**Vitruvius:** 6. The engine reckons (60 + 0) times 10 times 0.01, which is 6, adds a half and cuts off the rest.

---

### 34

> **They ask:** How do I get hold of the object that stands on a tile?

**Vitruvius:** `(up-get-point-contains gl-spot-x gl-thing c: gold-mine)` stores its id, which `up-set-target-by-id` can use.

```per
(defconst gl-spot-x 101)
(defconst gl-spot-y 102)
(defconst gl-thing 103)
(defconst gold-mine 66)

(defrule
    (true)
=>
    (up-get-point position-center gl-spot-x)
    (up-get-point-contains gl-spot-x gl-thing c: gold-mine)
    (disable-self)
)
```

---

### 35

> **They ask:** How do I write "A, or B and C together" in a .per file?

**Vitruvius:** Conditions in a row are already joined by "and". The word itself is needed only inside another logical word, as here within `or`. It takes exactly two facts.

```per
(defrule
    (can-train skirmisher-line)
    (or (food-amount > 1500) (and (current-age >= castle-age) (town-under-attack)))
=>
    (train skirmisher-line)
)
```

---

### 36

> **They ask:** How do I delete my nearly dead castle so the enemy gains nothing?

**Vitruvius:** `(up-delete-objects c: castle c: 200)` deletes every castle with less than 200 hit points.

```per
(defrule
    (town-under-attack)
    (building-type-count castle >= 1)
=>
    (up-delete-objects c: castle c: 200)
)
```

---

### 37

> **They ask:** For my campaign I need an AI that only holds its town: it trains guards, replaces the fallen, and never attacks.

**Vitruvius:** No economy and no attack: the scenario gives it its store. Each kind of guard has its number, and small town size keeps them at home.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-maximum-town-size 24)
    (set-strategic-number sn-number-attack-groups 0)
    (set-strategic-number sn-number-explore-groups 0)
    (set-strategic-number sn-total-number-explorers 0)
    (set-strategic-number sn-cap-civilian-explorers 0)
    (set-strategic-number sn-percent-enemy-sighted-response 100)
    (set-strategic-number sn-task-ungrouped-soldiers 0)
    (disable-self)
)

(defrule
    (can-train spearman-line)
    (unit-type-count-total spearman-line < 8)
=>
    (train spearman-line)
)

(defrule
    (can-train archer-line)
    (unit-type-count-total archer-line < 8)
=>
    (train archer-line)
)

(defrule
    (can-train knight-line)
    (unit-type-count-total knight-line < 3)
=>
    (train knight-line)
)
```

---

### 38

> **They ask:** How do I ask whether two positions are more than 50 tiles apart?

**Vitruvius:** `(up-point-distance gl-a-x gl-b-x > 50)`, by the straight line.

```per
(defconst gl-a-x 101)
(defconst gl-a-y 102)
(defconst gl-b-x 103)
(defconst gl-b-y 104)

(defrule
    (true)
=>
    (up-get-point position-self gl-a-x)
    (up-get-point position-center gl-b-x)
    (disable-self)
)

(defrule
    (game-time > 2)
    (up-point-distance gl-a-x gl-b-x > 50)
=>
    (set-strategic-number sn-total-number-explorers 2)
    (disable-self)
)
```

---

### 39

> **They ask:** What is Maghrebi Camels called in a .per file?

**Vitruvius:** The name is `ri-maghrebi-camels` (technology 579, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-maghrebi-camels)
=>
    (research ri-maghrebi-camels)
)
```

---

### 40

> **They ask:** How many things does `up-find-remote` take, and in which order?

**Vitruvius:** Four: `typeOp`, `UnitId`, `typeOp` and `Value`. It may stand on either side of `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-find-remote c: villager-class c: 10)
```

---

### 41

> **They ask:** What closes a #load-if-defined block? I wrote #endif.

**Vitruvius:** `#end-if`, with a hyphen. `#endif` is not a word of this language. Each `#load-if-...` needs exactly one.

```per
#load-if-defined MAYAN-CIV

(defrule
    (can-train eagle-warrior-line)
    (unit-type-count-total eagle-warrior-line < 10)
=>
    (train eagle-warrior-line)
)

#end-if
```

---

### 42

> **They ask:** I keep mixing up the parameters of `chat-to-player`. Which come in which place?

**Vitruvius:** Two: `PlayerNumber` and `String`. It is an action and stands after `=>`. For example:

```per
(chat-to-player 1 "This is between you and me.")
```

---

### 43

> **They ask:** What is can-afford-unit for, when can-train exists?

**Vitruvius:** It looks at the free resources and nothing else. So it can tell you that you are rich enough for another stable.

```per
(defrule
    (can-afford-unit knight)
    (building-type-count stable >= 1)
    (building-type-count-total stable < 4)
    (can-build stable)
=>
    (build stable)
)
```

---

### 44

> **They ask:** My AI trains 24 villagers though I wrote a limit of 20 with unit-type-count. Why?

**Vitruvius:** The ones in the queue were not counted. Limits belong to `unit-type-count-total`.

```per
(defrule
    (can-train villager)
    (unit-type-count-total villager < 20)
=>
    (train villager)
)
```

---

### 45

> **They ask:** What does a complete AI rule look like?

**Vitruvius:** `(defrule`, one or more conditions, `=>`, one or more actions, and a closing bracket. Each condition and action stands in its own brackets. All conditions must be true. In DE a rule may hold 32 elements, and an AI 10,000 rules.

```per
(defrule
    (can-build barracks)
    (building-type-count-total barracks < 1)
=>
    (build barracks)
)
```

---

### 46

> **They ask:** All my docks stand in the same lake. Can I spread them over several waters?

**Vitruvius:** `sn-dock-avoidance-factor` above 0 avoids waters that already have a dock. `sn-dock-proximity-factor` above 0 keeps docks far from each other.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-dock-avoidance-factor 10000)
    (set-strategic-number sn-dock-proximity-factor 10000)
    (disable-self)
)
```

---

### 47

> **They ask:** What is the exact form of `up-can-research`?

**Vitruvius:** Three: `EscrowGoalId`, `typeOp` and `TechId`. It is a condition and stands before `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-can-research gl-free-only c: imperial-age)
```

---

### 48

> **They ask:** I want the largest current score among them.
>
> ```per
> (defconst gl-most 101)
> (defrule
>     (true)
> =>
>     (up-get-player-fact every-enemy current-score 0 gl-most)
> )
> ```

**Vitruvius:** `up-get-player-fact` needs one certain player. For the largest of many there is `up-get-fact-max` with `any-enemy`.

```per
(defconst gl-most 101)

(defrule
    (true)
=>
    (up-get-fact-max any-enemy current-score 0 gl-most)
)
```

---

### 49

> **They ask:** How do I stop my AI from ordering ten houses at once?

**Vitruvius:** `(up-pending-objects c: house < 1)` is true only if no house is waiting or under construction. It works for units in training too.

```per
(defrule
    (can-build house)
    (housing-headroom < 5)
    (up-pending-objects c: house < 1)
=>
    (build house)
)
```

---

### 50

> **They ask:** How many things does `fe-break-point` take, and in which order?

**Vitruvius:** Four: `Value`, `compareOp`, `Value` and `OptionGoalId`. It is an action and stands after `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(fe-break-point 1 == 1 -1)
```

---

### 51

> **They ask:** How does my AI train the Fire Archer and count its upgrades too?

**Vitruvius:** Use the line, `fire-archer-line`. In it: Fire Archer (`fire-archer`, 1968), Elite Fire Archer (`elite-fire-archer`, 1970). They come from: Castle.

```per
(defrule
    (can-train fire-archer-line)
    (unit-type-count-total fire-archer-line < 15)
=>
    (train fire-archer-line)
)
```

---

### 52

> **They ask:** Which word holds the whole line of the Gbeto in an AI script?

**Vitruvius:** Use the line, `gbeto-line`. In it: Gbeto (`gbeto`, 1013), Elite Gbeto (`elite-gbeto`, 1015). They come from: Castle.

```per
(defrule
    (can-train gbeto-line)
    (unit-type-count-total gbeto-line < 15)
=>
    (train gbeto-line)
)
```

---

### 53

> **They ask:** What is the exact form of `up-defender-count`?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-defender-count < 2)
```

---

### 54

> **They ask:** What makes (can-train archer-line) false?

**Vitruvius:** No archery range or a busy one, too little food, wood or gold outside of escrow, no room in the houses, the wrong age, or a civilization without the unit.

```per
(defrule
    (can-train archer-line)
    (unit-type-count-total archer-line < 30)
=>
    (train archer-line)
)
```

---

### 55

> **They ask:** My conditions and actions are mixed up, I think.
>
> ```per
> (defrule
>     (train spearman-line)
>     (unit-type-count-total spearman-line < 15)
> =>
>     (can-train spearman-line)
> )
> ```

**Vitruvius:** `train` is an action and belongs after `=>`; `can-train` is the condition before it.

```per
(defrule
    (can-train spearman-line)
    (unit-type-count-total spearman-line < 15)
=>
    (train spearman-line)
)
```

---

### 56

> **They ask:** Camps always leave one tile free around them. Can I change that?

**Vitruvius:** `sn-allow-adjacent-dropsites` 1 takes away that border for mills, lumber camps and mining camps.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-allow-adjacent-dropsites 1)
    (disable-self)
)
```

---

### 57

> **They ask:** I keep mixing up the parameters of `up-remaining-boar-amount`. Which come in which place?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-remaining-boar-amount < 120)
```

---

### 58

> **They ask:** On which difficulties is `(difficulty <= hard)` true?

**Vitruvius:** On hard, hardest and extreme. The numbers run backwards: easiest 4, easy 3, moderate 2, hard 1, hardest 0, extreme -1.

---

### 59

> **They ask:** What do `gl-part` and `gl-share` hold?
>
> ```per
> (defconst gl-part 101)
> (defconst gl-share 102)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-part 200)
>     (set-goal gl-share 200)
>     (up-modify-goal gl-part c:%* 30)
>     (up-modify-goal gl-share c:%/ 50)
>     (disable-self)
> )
> ```

**Vitruvius:** `gl-part` 60: 30 percent of 200, cut to a whole number. `gl-share` 400: so many percent of 50 are 200.

---

### 60

> **They ask:** I keep mixing up the parameters of `up-set-timer`. Which come in which place?

**Vitruvius:** Four: `typeOp`, `TimerId`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-set-timer c: t-wave g: gl-pause)
```

---

### 61

> **They ask:** How many things does `up-lerp-percent` take, and in which order?

**Vitruvius:** Four: `Point`, `Point`, `typeOp` and `Percent`. It is an action and stands after `=>`. It writes into `Point`, so that must be the number or name of a goal. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-lerp-percent gl-spot-x gl-foe-x c: 50)
```

---

### 62

> **They ask:** players-unit-type-count with cavalry-class always gives 0 for my enemy. Why?

**Vitruvius:** For other players this fact takes units and lines, no classes. Ask for the lines and join them with `or`, or add them up in a goal.

```per
(defconst gl-horse 101)
(defconst gl-more-horse 102)

(defrule
    (strategic-number sn-target-player-number >= 1)
=>
    (up-get-target-fact unit-type-count knight-line gl-horse)
    (up-get-target-fact unit-type-count scout-cavalry-line gl-more-horse)
    (up-modify-goal gl-horse g:+ gl-more-horse)
)
```

---

### 63

> **They ask:** What is the difference between focus-player and target-player?

**Vitruvius:** They are two strategic numbers of your choice: `sn-focus-player-number` for looking, `sn-target-player-number` for attacking. `up-get-focus-fact` reads a fact about the first.

```per
(defconst gl-score 101)

(defrule
    (player-in-game 1)
=>
    (set-strategic-number sn-focus-player-number 1)
    (up-get-focus-fact current-score 0 gl-score)
)
```

---

### 64

> **They ask:** What is the exact form of `up-point-zone`?

**Vitruvius:** Three: `Point`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-point-zone gl-foe-x g:!= gl-my-zone)
```

---

### 65

> **They ask:** unit-count and unit-count-total, what is the difference?

**Vitruvius:** The second adds the units waiting in the queues.

```per
(defrule
    (unit-count-total >= 150)
=>
    (set-strategic-number sn-percent-attack-soldiers 90)
    (disable-self)
)
```

---

### 66

> **They ask:** How does my AI train the Chakram Thrower and count its upgrades too?

**Vitruvius:** Use the line, `chakram-thrower-line`. In it: Chakram Thrower (`chakram-thrower`, 1741), Elite Chakram Thrower (`elite-chakram-thrower`, 1743). They come from: Castle.

```per
(defrule
    (can-train chakram-thrower-line)
    (unit-type-count-total chakram-thrower-line < 15)
=>
    (train chakram-thrower-line)
)
```

---

### 67

> **They ask:** Food is 500 and wood is 50. Does this rule speak?
>
> ```per
> (defrule
>     (nand (food-amount > 200) (wood-amount > 200))
> =>
>     (chat-to-allies "Yes.")
> )
> ```

**Vitruvius:** Yes. The first fact is true, the second false, and `nand` is true unless both are.

---

### 68

> **They ask:** How do I take an AI signal back?

**Vitruvius:** `(up-set-signal c: 4 c: 0)` lowers signal 4, and a 1 at the end raises it. It serves the AI Signal condition of single player scenarios.

```per
(defrule
    (town-under-attack)
=>
    (up-set-signal c: 4 c: 1)
)

(defrule
    (not (town-under-attack))
=>
    (up-set-signal c: 4 c: 0)
)
```

---

### 69

> **They ask:** How do I put all target priorities back to normal?

**Vitruvius:** `(up-reset-target-priorities priority-offense 0)` restores the usual ones. With 1 at the end it empties them, and that has a known crash: do it once, before you set any priority, and never in every pass.

```per
(defrule
    (true)
=>
    (up-reset-target-priorities priority-offense 1)
    (set-strategic-number sn-enable-offensive-priority 1)
    (up-set-offense-priority c: villager-class c: 11)
    (disable-self)
)
```

---

### 70

> **They ask:** My AI says "2 towers fell" but the 2 is missing. Why?

**Vitruvius:** `(chat-to-all "...")`. A number at the very beginning of the message is taken as a taunt and cut off. Begin with a word.

```per
(defrule
    (current-age >= imperial-age)
=>
    (chat-to-all "The empire stands.")
    (disable-self)
)
```

---

### 71

> **They ask:** How do I choose what my AI repairs?

**Vitruvius:** `sn-object-repair-level` is a sum of flags: 1 castle and monastery, 2 town center, 4 barracks, 4096 towers, 8192 walls and gates, 16384 siege weapons, and others between. Here 1 + 2 + 4096 makes 4099.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-object-repair-level 4099)
    (disable-self)
)
```

---

### 72

> **They ask:** Can my AI see the population limit of the game?

**Vitruvius:** Yes, `(population-cap >= 200)`. So one script can plan for 75 and for 200.

```per
(defconst gl-most-villagers 101)

(defrule
    (true)
=>
    (set-goal gl-most-villagers 50)
    (disable-self)
)

(defrule
    (population-cap >= 200)
=>
    (set-goal gl-most-villagers 110)
    (disable-self)
)

(defrule
    (can-train villager)
    (unit-type-count-total villager g:< gl-most-villagers)
=>
    (train villager)
)
```

---

### 73

> **They ask:** How does an AI script research Wagenburg Tactics?

**Vitruvius:** The name is `ri-wagenburg-tactics` (technology 784, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-wagenburg-tactics)
=>
    (research ri-wagenburg-tactics)
)
```

---

### 74

> **They ask:** Write the sea part of an AI for island maps: docks, fishing, war galleys, fire ships.

**Vitruvius:** All of it stands in `#load-if-defined ISLANDS-MAP`, so that it costs nothing on land. Fishing ends where there is no fish, and warships go in groups.

```per
#load-if-defined ISLANDS-MAP

(defrule
    (true)
=>
    (set-strategic-number sn-minimum-water-body-size-for-dock 600)
    (set-strategic-number sn-dock-training-filter 1)
    (set-strategic-number sn-maximum-fish-boat-drop-distance 35)
    (disable-self)
)

(defrule
    (can-build dock)
    (building-type-count-total dock < 1)
=>
    (build dock)
)

(defrule
    (can-build dock)
    (current-age >= feudal-age)
    (building-type-count-total dock < 3)
    (unit-type-count villager >= 24)
=>
    (build dock)
)

(defrule
    (can-train fishing-ship)
    (unit-type-count-total fishing-ship < 6)
    (up-gaia-type-count c: ocean-fish-class > 0)
=>
    (train fishing-ship)
)

(defrule
    (can-train galley-line)
    (current-age >= feudal-age)
    (unit-type-count-total galley-line < 12)
=>
    (train galley-line)
)

(defrule
    (can-train fire-ship-line)
    (current-age >= castle-age)
    (unit-type-count-total fire-ship-line < 8)
=>
    (train fire-ship-line)
)

(defrule
    (can-research ri-war-galley)
    (warboat-count >= 5)
=>
    (research ri-war-galley)
)

(defrule
    (warboat-count >= 10)
    (current-age >= castle-age)
=>
    (set-strategic-number sn-number-boat-attack-groups 2)
    (set-strategic-number sn-minimum-boat-attack-group-size 4)
    (set-strategic-number sn-maximum-boat-attack-group-size 8)
    (disable-self)
)

#end-if
```

---

### 75

> **They ask:** How do I let my AI reckon what ten knights cost?

**Vitruvius:** `(up-setup-cost-data 1 gl-cost-food)` lays out four goals in a row for food, wood, stone and gold, and the 1 empties them. Then add things with `up-add-object-cost`. The first goal must be 41 or higher.

```per
(defconst gl-cost-food 101)
(defconst gl-cost-wood 102)
(defconst gl-cost-stone 103)
(defconst gl-cost-gold 104)

(defrule
    (true)
=>
    (up-setup-cost-data 1 gl-cost-food)
    (up-add-object-cost c: knight c: 10)
)

(defrule
    (food-amount g:>= gl-cost-food)
    (gold-amount g:>= gl-cost-gold)
    (can-train knight-line)
=>
    (train knight-line)
)
```

---

### 76

> **They ask:** What is Chieftains called in a .per file?

**Vitruvius:** The name is `ri-chieftains` (technology 463, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-chieftains)
=>
    (research ri-chieftains)
)
```

---

### 77

> **They ask:** What is Hill Forts called in a .per file?

**Vitruvius:** The name is `ri-hill-forts` (technology 691, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-hill-forts)
=>
    (research ri-hill-forts)
)
```

---

### 78

> **They ask:** What is Fletching called in a .per file?

**Vitruvius:** The name is `ri-fletching` (technology 199, Blacksmith, from the Feudal Age on).

```per
(defrule
    (can-research ri-fletching)
=>
    (research ri-fletching)
)
```

---

### 79

> **They ask:** Can my AI write to a log file?

**Vitruvius:** In DE `(log "...")` does, if the game was started with the options LOGSYSTEMS=AIScript and VERBOSELOGGING.

```per
(defrule
    (true)
=>
    (log "my AI begins")
    (disable-self)
)
```

---

### 80

> **They ask:** How does an AI script research Double Crossbow?

**Vitruvius:** The name is `ri-double-crossbow` (technology 623, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-double-crossbow)
=>
    (research ri-double-crossbow)
)
```

---

### 81

> **They ask:** How does an AI script research Elite Leitis?

**Vitruvius:** The name is `ri-elite-leitis` (technology 684, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-leitis)
=>
    (research ri-elite-leitis)
)
```

---

### 82

> **They ask:** Write the AI rule that researches Caravan.

**Vitruvius:** The name is `ri-caravan` (technology 48, Market, from the Castle Age on).

```per
(defrule
    (can-research ri-caravan)
=>
    (research ri-caravan)
)
```

---

### 83

> **They ask:** Three alternatives, and the game refuses them.
>
> ```per
> (defrule
>     (can-train spearman-line)
>     (or (food-amount > 800) (town-under-attack) (military-population < 10))
> =>
>     (train spearman-line)
> )
> ```

**Vitruvius:** `or` takes exactly two facts. Put the second and third into an `or` of their own.

```per
(defrule
    (can-train spearman-line)
    (or (food-amount > 800) (or (town-under-attack) (military-population < 10)))
=>
    (train spearman-line)
)
```

---

### 84

> **They ask:** What is in `gl-sum` at the end of one pass?
>
> ```per
> (defconst gl-turn 101)
> (defconst gl-sum 102)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-turn 0)
>     (set-goal gl-sum 0)
> )
>
> (defrule
>     (up-compare-goal gl-turn < 7)
> =>
>     (up-modify-goal gl-turn c:+ 1)
>     (up-modify-goal gl-sum g:+ gl-turn)
>     (up-jump-rule -1)
> )
> ```

**Vitruvius:** 28. `(up-jump-rule -1)` comes back to the same rule, which works 7 times while `gl-turn` climbs to 7: 1 + 2 + 3 + 4 + 5 + 6 + 7.

---

### 85

> **They ask:** What does `gl-sum` hold after 4 passes?
>
> ```per
> (defconst gl-sum 101)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-sum 0)
>     (disable-self)
> )
>
> (defrule
>     (true)
> =>
>     (up-modify-goal gl-sum c:+ 3)
> )
> ```

**Vitruvius:** 12. The first rule works once and sets 0. The second works in every pass, also in the first: 4 times 3 is 12.

---

### 86

> **They ask:** How do I halt all my archers?

**Vitruvius:** `(up-reset-unit c: archer-line)`, the same as pressing "stop" for all of them.

```per
(defrule
    (up-enemy-units-in-town < 1)
    (game-time > 600)
=>
    (up-reset-unit c: archer-line)
    (disable-self)
)
```

---

### 87

> **They ask:** I keep mixing up the parameters of `taunt-using-range`. Which come in which place?

**Vitruvius:** Two: `TauntId` and `Value`. It is an action and stands after `=>`. For example:

```per
(taunt-using-range 12 5)
```

---

### 88

> **They ask:** What is Elite Kipchak called in a .per file?

**Vitruvius:** The name is `ri-elite-kipchak` (technology 682, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-kipchak)
=>
    (research ri-elite-kipchak)
)
```

---

### 89

> **They ask:** How many things does `goal` take, and in which order?

**Vitruvius:** Two: `GoalId` and `Value`. It is a condition and stands before `=>`. For example:

```per
(goal gl-stage 1)
```

---

### 90

> **They ask:** What is in `gl-sum` at the end of one pass?
>
> ```per
> (defconst gl-turn 101)
> (defconst gl-sum 102)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-turn 0)
>     (set-goal gl-sum 0)
> )
>
> (defrule
>     (up-compare-goal gl-turn < 4)
> =>
>     (up-modify-goal gl-turn c:+ 1)
>     (up-modify-goal gl-sum g:+ gl-turn)
>     (up-jump-rule -1)
> )
> ```

**Vitruvius:** 10. `(up-jump-rule -1)` comes back to the same rule, which works 4 times while `gl-turn` climbs to 4: 1 + 2 + 3 + 4.

---

### 91

> **They ask:** Food is 500 and wood is 50. Does this rule speak?
>
> ```per
> (defrule
>     (xnor (food-amount > 200) (wood-amount > 200))
> =>
>     (chat-to-allies "Yes.")
> )
> ```

**Vitruvius:** No. The first fact is true, the second false, and `xnor` is true if both are alike.

---

### 92

> **They ask:** My sheep gather at the mill and not at the town center.

**Vitruvius:** `sn-livestock-to-town-center` 1 sends all sheep to the town center.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-livestock-to-town-center 1)
    (disable-self)
)
```

---

### 93

> **They ask:** What is the exact form of `up-object-type-count`?

**Vitruvius:** Four: `typeOp`, `ObjectId`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-object-type-count g: gl-wanted < 10)
```

---

### 94

> **They ask:** Why does the game not know my goal?
>
> ```per
> (defrule
>     (true)
> =>
>     (set-goal gl-plan 2)
>     (disable-self)
> )
> ```

**Vitruvius:** The name must be defined, above the rule that uses it.

```per
(defconst gl-plan 101)

(defrule
    (true)
=>
    (set-goal gl-plan 2)
    (disable-self)
)
```

---

### 95

> **They ask:** How does an AI script research Elite Rattan Archer?

**Vitruvius:** The name is `ri-elite-rattan-archer` (technology 621, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-rattan-archer)
=>
    (research ri-elite-rattan-archer)
)
```

---

### 96

> **They ask:** Write the AI rule that researches Arbalest.

**Vitruvius:** The name is `ri-arbalest`, and DE also knows `ri-arbalester` (technology 237, Archery Range, from the Imperial Age on).

```per
(defrule
    (can-research ri-arbalest)
=>
    (research ri-arbalest)
)
```

---

### 97

> **They ask:** My villagers all stand around and gather nothing. What did I forget?

**Vitruvius:** All four gatherer percentages are 0 until you set them. Give numbers that make 100 together: here 60 of 100 on food and 40 on wood for the first minutes. Change them as the game goes on.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-food-gatherer-percentage 60)
    (set-strategic-number sn-wood-gatherer-percentage 40)
    (set-strategic-number sn-gold-gatherer-percentage 0)
    (set-strategic-number sn-stone-gatherer-percentage 0)
    (disable-self)
)

(defrule
    (current-age >= feudal-age)
=>
    (set-strategic-number sn-food-gatherer-percentage 50)
    (set-strategic-number sn-wood-gatherer-percentage 35)
    (set-strategic-number sn-gold-gatherer-percentage 15)
    (disable-self)
)
```

---

### 98

> **They ask:** My random map uses guard_state. How can the AI see that?

**Vitruvius:** `(up-get-guard-state gl-guard-type)` fills four goals in a row: the unit to guard, the resource, its change, and the flags. The first goal must be 41 or higher, and the next three must be free.

```per
(defconst gl-guard-type 101)
(defconst gl-guard-resource 102)
(defconst gl-guard-delta 103)
(defconst gl-guard-flags 104)

(defrule
    (true)
=>
    (up-get-guard-state gl-guard-type)
    (disable-self)
)

(defrule
    (up-compare-flag gl-guard-flags == guard-flag-victory)
=>
    (set-strategic-number sn-maximum-town-size 20)
    (disable-self)
)
```

---

### 99

> **They ask:** What is the exact form of `civilian-population`?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(civilian-population >= 30)
```

---

### 100

> **They ask:** What is Silk Road called in a .per file?

**Vitruvius:** The name is `ri-silk-road` (technology 499, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-silk-road)
=>
    (research ri-silk-road)
)
```

---

### 101

> **They ask:** How do I let the AI speak of a player by his color?

**Vitruvius:** `(up-get-player-color 2 gl-color)` gives 1 to 8 and stores the color's name for `%s`. It wants one certain player.

```per
(defconst gl-color 101)

(defrule
    (player-in-game 2)
    (game-time > 30)
=>
    (up-get-player-color 2 gl-color)
    (up-chat-data-to-all "I see you, %s." c: 7031232)
    (disable-self)
)
```

---

### 102

> **They ask:** How do I keep a rule out of my AI on the hardest difficulty?

**Vitruvius:** `#load-if-not-defined SYMBOL` reads the part up to `#end-if` only if the game does not have the symbol. Take care with the spelling: an unknown symbol is never defined, so the part is then always read.

```per
#load-if-not-defined DIFFICULTY-HARDEST

(defrule
    (true)
=>
    (set-strategic-number sn-percent-attack-soldiers 50)
    (disable-self)
)

#end-if
```

---

### 103

> **They ask:** How many things does `players-building-type-count` take, and in which order?

**Vitruvius:** Four: `PlayerNumber`, `BuildingId`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(players-building-type-count any-enemy castle > 0)
```

---

### 104

> **They ask:** How do I check whether goal 101 holds 3?

**Vitruvius:** It is a box for a whole number, your variable. There are 16,000 in DE, and each holds -1 at the start. `(goal gl-stage 3)` asks whether it is exactly 3; for "more than" use `up-compare-goal`.

```per
(defconst gl-stage 101)

(defrule
    (true)
=>
    (set-goal gl-stage 1)
    (disable-self)
)

(defrule
    (goal gl-stage 1)
    (current-age >= feudal-age)
=>
    (set-goal gl-stage 2)
)

(defrule
    (goal gl-stage 2)
    (can-build archery-range)
    (building-type-count-total archery-range < 2)
=>
    (build archery-range)
)
```

---

### 105

> **They ask:** How do I get rid of fishing ships that have nothing to do?

**Vitruvius:** `(up-delete-idle-units idle-type-fishing-ship)`. The other kinds are villager, trade-cart and trade-cog. It deletes all idle ones of that kind.

```per
(defrule
    (current-age >= castle-age)
    (up-idle-unit-count idle-type-fishing-ship > 5)
    (up-gaia-type-count c: ocean-fish-class < 1)
=>
    (up-delete-idle-units idle-type-fishing-ship)
    (disable-self)
)
```

---

### 106

> **They ask:** What is the exact form of `build-wall`?

**Vitruvius:** Two: `Perimeter` and `WallId`. It is an action and stands after `=>`. For example:

```per
(build-wall 1 stone-wall)
```

---

### 107

> **They ask:** What is Elite Chakram Thrower called in a .per file?

**Vitruvius:** The name is `ri-elite-chakram-thrower` (technology 830, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-chakram-thrower)
=>
    (research ri-elite-chakram-thrower)
)
```

---

### 108

> **They ask:** How many things does `up-modify-group-flag` take, and in which order?

**Vitruvius:** Three: `Option`, `typeOp` and `GroupId`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-modify-group-flag 1 c: 2)
```

---

### 109

> **They ask:** How does my AI know that it has found gold?

**Vitruvius:** `(resource-found gold)` turns true when a mine near enough has been seen, and stays true. For wood it wants a forest and not single trees, for food berries.

```per
(defrule
    (resource-found gold)
    (can-build mining-camp)
    (building-type-count-total mining-camp < 1)
=>
    (build mining-camp)
)
```

---

### 110

> **They ask:** I want to skip the action unless I am attacked.
>
> ```per
> (defrule
>     (true)
> =>
>     (or (town-under-attack) (attack-now))
> )
> ```

**Vitruvius:** Logical words join conditions only. Put the test before `=>`.

```per
(defrule
    (town-under-attack)
    (military-population >= 10)
=>
    (chat-to-allies "To arms!")
    (disable-self)
)
```

---

### 111

> **They ask:** My AI should build docks only on water maps. Which directive do I need?

**Vitruvius:** `#load-if-defined SYMBOL` begins a part that is read only when the game has that symbol, and `#end-if` closes it. It is decided once, when the game loads, and stands outside of rules. The symbols are written in capitals, and a misspelled one gives no error: the part is silently left out.

```per
#load-if-defined ISLANDS-MAP

(defrule
    (can-build dock)
    (building-type-count-total dock < 2)
=>
    (build dock)
)

#end-if
```

---

### 112

> **They ask:** How do I skip the next two rules when they are not needed?

**Vitruvius:** `(up-jump-rule 2)` passes over the two rules that follow. Count from the rule after this one: so -1 comes back to this very rule, which makes a loop as long as its conditions hold, and -2 goes to the one before. Rules that disabled themselves still count, and `#load-if` blocks make the count unsafe.

```per
(defrule
    (current-age < castle-age)
=>
    (up-jump-rule 2)
)

(defrule
    (can-train knight-line)
    (unit-type-count-total knight-line < 10)
=>
    (train knight-line)
)

(defrule
    (can-build castle)
    (building-type-count-total castle < 1)
=>
    (build castle)
)
```

---

### 113

> **They ask:** Somebody told me to set sn-minimum-boat-explore-group-size. Is that good advice?

**Vitruvius:** `sn-minimum-boat-explore-group-size` stands in the old lists of strategic numbers, but it has no effect in DE. Set how many ships explore:

```per
(defrule
    (true)
=>
    (set-strategic-number sn-number-boat-explore-groups 1)
    (disable-self)
)
```

---

### 114

> **They ask:** Somebody told me to set sn-auto-build-siege-weapons. Is that good advice?

**Vitruvius:** `sn-auto-build-siege-weapons` stands in the old lists of strategic numbers, but it has no effect in DE. A rule trains them:

```per
(defrule
    (can-train battering-ram-line)
    (unit-type-count-total battering-ram-line < 3)
=>
    (train battering-ram-line)
)
```

---

### 115

> **They ask:** How does an AI script research Elite Boyar?

**Vitruvius:** The name is `ri-elite-boyar` (technology 504, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-boyar)
=>
    (research ri-elite-boyar)
)
```

---

### 116

> **They ask:** How do I send more villagers to a boar that is being lured?

**Vitruvius:** `(up-request-hunters c: 4)`. It works only if the boar was lured by strategic numbers and not by direct unit control.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-enable-boar-hunting 1)
    (set-strategic-number sn-minimum-number-hunters 1)
    (disable-self)
)

(defrule
    (dropsite-min-distance live-boar < 4)
    (dropsite-min-distance live-boar > 0)
=>
    (up-request-hunters c: 4)
)
```

---

### 117

> **They ask:** How do I find the weakest enemy army?

**Vitruvius:** `(up-get-fact-min any-enemy military-population 0 gl-least)`. It takes only `any-` players.

```per
(defconst gl-least 101)

(defrule
    (true)
=>
    (up-get-fact-min any-enemy military-population 0 gl-least)
)

(defrule
    (up-compare-goal gl-least < 5)
    (military-population > 20)
=>
    (set-strategic-number sn-percent-attack-soldiers 90)
)
```

---

### 118

> **They ask:** For Regicide I need rules that keep the king safe.

**Vitruvius:** The king sleeps in the castle whenever there is one, and the AI builds its castle early. Before that he takes cover in the town center when enemies come.

```per
#load-if-defined REGICIDE
(defconst king 434)

(defrule
    (building-type-count castle >= 1)
    (unit-type-count king >= 1)
=>
    (up-garrison castle c: king)
)

(defrule
    (building-type-count castle < 1)
    (up-enemy-units-in-town > 3)
=>
    (up-garrison town-center c: king)
)

(defrule
    (can-build castle)
    (building-type-count-total castle < 2)
=>
    (build castle)
)

#end-if
```

---

### 119

> **They ask:** What does `gl-sum` hold after 5 passes?
>
> ```per
> (defconst gl-sum 101)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-sum 0)
>     (disable-self)
> )
>
> (defrule
>     (true)
> =>
>     (up-modify-goal gl-sum c:+ 1)
> )
> ```

**Vitruvius:** 5. The first rule works once and sets 0. The second works in every pass, also in the first: 5 times 1 is 5.

---

### 120

> **They ask:** Write the AI rule that researches Fabric Shields/Couriers.

**Vitruvius:** The name is `ri-fabric-shields` (technology 517, Castle, from the Imperial Age on). Not `ri-fabric-shields-couriers`: the game keeps its own old word here.

```per
(defrule
    (can-research ri-fabric-shields)
=>
    (research ri-fabric-shields)
)
```

---

### 121

> **They ask:** What is Long Swordsman called in a .per file?

**Vitruvius:** The name is `ri-long-swordsman` (technology 207, Barracks, from the Castle Age on).

```per
(defrule
    (can-research ri-long-swordsman)
=>
    (research ri-long-swordsman)
)
```

---

### 122

> **They ask:** Is this the way to count up?
>
> ```per
> (defconst gl-stage 101)
> (defrule
>     (current-age >= feudal-age)
> =>
>     (set-goal gl-stage gl-stage + 1)
>     (disable-self)
> )
> ```

**Vitruvius:** `set-goal` only stores one plain number. To reckon take `up-modify-goal`.

```per
(defconst gl-stage 101)

(defrule
    (current-age >= feudal-age)
=>
    (up-modify-goal gl-stage c:+ 1)
    (disable-self)
)
```

---

### 123

> **They ask:** How does my AI train the Berserk and count its upgrades too?

**Vitruvius:** Use the line, `berserk-line`. In it: Berserk (`berserk`, 692), Elite Berserk (`elite-berserk`, 694). They come from: Castle.

```per
(defrule
    (can-train berserk-line)
    (unit-type-count-total berserk-line < 15)
=>
    (train berserk-line)
)
```

---

### 124

> **They ask:** I want to add to my goal.
>
> ```per
> (defconst gl-stage 101)
> (defrule
>     (current-age >= feudal-age)
> =>
>     (up-modify-goal gl-stage + 1)
>     (disable-self)
> )
> ```

**Vitruvius:** Arithmetic needs the letter of the kind: `c:+` for a plain number.

```per
(defconst gl-stage 101)

(defrule
    (current-age >= feudal-age)
=>
    (up-modify-goal gl-stage c:+ 1)
    (disable-self)
)
```

---

### 125

> **They ask:** What is Blast Furnace called in a .per file?

**Vitruvius:** The name is `ri-blast-furnace` (technology 75, Blacksmith, from the Imperial Age on).

```per
(defrule
    (can-research ri-blast-furnace)
=>
    (research ri-blast-furnace)
)
```

---

### 126

> **They ask:** What does trace-fact do?

**Vitruvius:** Nothing. It is a leftover from the makers of the game. To watch a rule, use `chat-trace` or `up-chat-data-to-self`.

```per
(defrule
    (current-age >= feudal-age)
=>
    (chat-trace 4)
    (disable-self)
)
```

---

### 127

> **They ask:** Which word holds the whole line of the Elephant Archer in an AI script?

**Vitruvius:** Use the line, `elephant-archer-line`. In it: Elephant Archer (`elephant-archer`, 873), Elite Elephant Archer (`elite-elephant-archer`, 875). They come from: Archery Range.

```per
(defrule
    (can-train elephant-archer-line)
    (unit-type-count-total elephant-archer-line < 15)
=>
    (train elephant-archer-line)
)
```

---

### 128

> **They ask:** How many soldiers do all my enemies have together?

**Vitruvius:** `(up-get-fact-sum any-enemy military-population 0 gl-all)` adds them up.

```per
(defconst gl-all 101)

(defrule
    (true)
=>
    (up-get-fact-sum any-enemy military-population 0 gl-all)
)

(defrule
    (up-compare-goal gl-all > 100)
    (can-build castle)
=>
    (build castle)
)
```

---

### 129

> **They ask:** The game says there is an error in this rule.
>
> ```per
> (defrule
>     (can-train archer-line)
>     (unit-type-count-total archer-line < 25)
>     (train archer-line)
> )
> ```

**Vitruvius:** The arrow `=>` between conditions and actions is missing.

```per
(defrule
    (can-train archer-line)
    (unit-type-count-total archer-line < 25)
=>
    (train archer-line)
)
```

---

### 130

> **They ask:** The word for the escrow is refused.
>
> ```per
> (defrule
>     (up-can-train with-escrow c: trebuchet)
>     (unit-type-count-total trebuchet < 5)
> =>
>     (up-train with-escrow c: trebuchet)
> )
> ```

**Vitruvius:** The first place wants the number of a goal. Store `with-escrow` in a goal and name that goal.

```per
(defconst gl-pay 101)

(defrule
    (true)
=>
    (set-goal gl-pay with-escrow)
    (disable-self)
)

(defrule
    (up-can-train gl-pay c: trebuchet)
    (unit-type-count-total trebuchet < 5)
=>
    (up-train gl-pay c: trebuchet)
)
```

---

### 131

> **They ask:** My AI got stuck and never builds another market. Could (build market) be at fault?

**Vitruvius:** Yes, if the rule does not ask `can-build` first: without it the building can block its own queue for the rest of the game. Limit the number too, with `building-type-count-total`, which also counts foundations. Walls, gates and fish traps have commands of their own.

```per
(defrule
    (can-build stable)
    (building-type-count-total stable < 2)
=>
    (build stable)
)
```

---

### 132

> **They ask:** I keep mixing up the parameters of `up-reset-group`. Which come in which place?

**Vitruvius:** Two: `typeOp` and `GroupId`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-reset-group c: 1)
```

---

### 133

> **They ask:** How do I store the distance between two points?

**Vitruvius:** `(up-get-point-distance gl-a-x gl-b-x gl-far)`. It is the straight line; for the way on foot there is `up-get-path-distance`.

```per
(defconst gl-a-x 101)
(defconst gl-a-y 102)
(defconst gl-b-x 103)
(defconst gl-b-y 104)
(defconst gl-far 105)

(defrule
    (true)
=>
    (up-get-point position-self gl-a-x)
    (up-get-point position-center gl-b-x)
    (up-get-point-distance gl-a-x gl-b-x gl-far)
    (disable-self)
)
```

---

### 134

> **They ask:** What is the exact form of `up-jump-dynamic`?

**Vitruvius:** Two: `typeOp` and `RuleDelta`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-jump-dynamic g: gl-skip)
```

---

### 135

> **They ask:** Which word holds the whole line of the Scorpion in an AI script?

**Vitruvius:** Use the line, `scorpion-line`. In it: Scorpion (`scorpion`, 279), Heavy Scorpion (`heavy-scorpion`, 542). They come from: Siege Workshop.

```per
(defrule
    (can-train scorpion-line)
    (unit-type-count-total scorpion-line < 15)
=>
    (train scorpion-line)
)
```

---

### 136

> **They ask:** How do I compare a strategic number with a goal?

**Vitruvius:** `(up-compare-sn sn-target-player-number g:== gl-enemy)`.

```per
(defconst gl-enemy 101)

(defrule
    (true)
=>
    (up-find-player enemy find-closest gl-enemy)
    (disable-self)
)

(defrule
    (up-compare-goal gl-enemy >= 1)
    (up-compare-sn sn-target-player-number g:!= gl-enemy)
=>
    (up-modify-sn sn-target-player-number g:= gl-enemy)
)
```

---

### 137

> **They ask:** How many things does `up-get-upgrade-id` take, and in which order?

**Vitruvius:** Four: `PlayerNumber`, `Option`, `GoalId` and `OutputGoalId`. It is an action and stands after `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. For example:

```per
(up-get-upgrade-id my-player-number 0 gl-type gl-now)
```

---

### 138

> **They ask:** What is Hoardings called in a .per file?

**Vitruvius:** The name is `ri-hoardings` (technology 379, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-hoardings)
=>
    (research ri-hoardings)
)
```

---

### 139

> **They ask:** Write the AI rule that researches Bombard Tower.

**Vitruvius:** The name is `ri-bombard-tower` (technology 64, University, from the Imperial Age on).

```per
(defrule
    (can-research ri-bombard-tower)
=>
    (research ri-bombard-tower)
)
```

---

### 140

> **They ask:** Write the AI rule that researches Chivalry.

**Vitruvius:** The name is `ri-chivalry` (technology 493, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-chivalry)
=>
    (research ri-chivalry)
)
```

---

### 141

> **They ask:** What do `gl-part` and `gl-share` hold?
>
> ```per
> (defconst gl-part 101)
> (defconst gl-share 102)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-part 80)
>     (set-goal gl-share 80)
>     (up-modify-goal gl-part c:%* 35)
>     (up-modify-goal gl-share c:%/ 90)
>     (disable-self)
> )
> ```

**Vitruvius:** `gl-part` 28: 35 percent of 80, cut to a whole number. `gl-share` 88: so many percent of 90 are 80.

---

### 142

> **They ask:** Should I limit the number of gatherers?

**Vitruvius:** No. Leave `sn-cap-civilian-gatherers` at -1, which is no limit. A cap leaves villagers standing idle.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-cap-civilian-gatherers -1)
    (disable-self)
)
```

---

### 143

> **They ask:** How does an AI script research Elite Monaspa?

**Vitruvius:** The name is `ri-elite-monaspa` (technology 920, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-monaspa)
=>
    (research ri-elite-monaspa)
)
```

---

### 144

> **They ask:** What is Guilds called in a .per file?

**Vitruvius:** The name is `ri-guilds` (technology 15, Market, from the Imperial Age on).

```per
(defrule
    (can-research ri-guilds)
=>
    (research ri-guilds)
)
```

---

### 145

> **They ask:** What is Chatras called in a .per file?

**Vitruvius:** The name is `ri-chatras` (technology 628, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-chatras)
=>
    (research ri-chatras)
)
```

---

### 146

> **They ask:** Write the AI rule that researches Plate Barding Armor.

**Vitruvius:** The name is `ri-plate-barding` (technology 80, Blacksmith, from the Imperial Age on). Not `ri-plate-barding-armor`: the game keeps its own old word here.

```per
(defrule
    (can-research ri-plate-barding)
=>
    (research ri-plate-barding)
)
```

---

### 147

> **They ask:** What is Coinage called in a .per file?

**Vitruvius:** The name is `ri-coinage` (technology 23, Market, from the Feudal Age on).

```per
(defrule
    (can-research ri-coinage)
=>
    (research ri-coinage)
)
```

---

### 148

> **They ask:** Write the AI rule that researches Siege Ram.

**Vitruvius:** The name is `ri-siege-ram` (technology 255, Siege Workshop, from the Imperial Age on).

```per
(defrule
    (can-research ri-siege-ram)
=>
    (research ri-siege-ram)
)
```

---

### 149

> **They ask:** How do I know how many men of my group still live?

**Vitruvius:** `(up-group-size c: 1 >= 5)`.

```per
(defrule
    (unit-type-count knight-line >= 6)
=>
    (up-full-reset-search)
    (up-find-local c: knight-line c: 6)
    (up-create-group 0 0 c: 1)
    (disable-self)
)

(defrule
    (up-group-size c: 1 >= 1)
    (up-group-size c: 1 < 3)
=>
    (up-reset-group c: 1)
    (chat-to-allies "My riders are broken.")
)
```

---

### 150

> **They ask:** I want the map to react when the AI reaches the Castle Age. How?

**Vitruvius:** `(set-signal 4)` raises signal 4, and the scenario waits for it with the condition AI Signal, value 4. Signals go from 0 to 255 and stay raised. This works in single player; for multiplayer there is `fe-set-signal`.

```per
(defrule
    (current-age >= castle-age)
=>
    (set-signal 4)
    (disable-self)
)
```

---

### 151

> **They ask:** How do I let warships explore the sea?

**Vitruvius:** `sn-number-boat-explore-groups` is the number of warships that explore. The limits for explorers on land do not touch it.

```per
(defrule
    (warboat-count >= 2)
=>
    (set-strategic-number sn-number-boat-explore-groups 1)
    (disable-self)
)
```

---

### 152

> **They ask:** How does my AI train the Composite Bowman and count its upgrades too?

**Vitruvius:** Use the line, `composite-bowman-line`. In it: Composite Bowman (`composite-bowman`, 1800), Elite Composite Bowman (`elite-composite-bowman`, 1802). They come from: Castle.

```per
(defrule
    (can-train composite-bowman-line)
    (unit-type-count-total composite-bowman-line < 15)
=>
    (train composite-bowman-line)
)
```

---

[Next page](ai_guide_v1_02.md)
