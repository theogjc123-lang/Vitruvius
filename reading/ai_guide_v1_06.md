# AI scripts: every command, the laws, mendings, and whole AIs, page 6 of 10

### 741

> **They ask:** Which word holds the whole line of the Eagle Scout (non-TC)/ Eagle Warrior (TC) in an AI script?

**Vitruvius:** Use the line, `eagle-warrior-line`. In it: Eagle Scout (non-TC)/ Eagle Warrior (TC) (`eagle-warrior`, 751), Eagle Warrior (`heavy-eagle-warrior`, 753), Elite Eagle Warrior (`elite-eagle-warrior`, 752). They come from: Barracks. Mind the name of the first: it is `eagle-warrior`, not `eagle-scout`.

```per
(defrule
    (can-train eagle-warrior-line)
    (unit-type-count-total eagle-warrior-line < 15)
=>
    (train eagle-warrior-line)
)
```

---

### 742

> **They ask:** I keep mixing up the parameters of `up-store-tech-name`. Which come in which place?

**Vitruvius:** Two: `typeOp` and `TechId`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-store-tech-name c: my-unique-research)
```

---

### 743

> **They ask:** What is the exact form of `acknowledge-event`?

**Vitruvius:** Two: `EventType` and `EventId`. It is an action and stands after `=>`. For example:

```per
(acknowledge-event trigger 5)
```

---

### 744

> **They ask:** How do I end all hunting in my AI?

**Vitruvius:** Set `sn-minimum-number-hunters` to 0 and `sn-maximum-hunt-drop-distance` to -2. Both together leave deer and boar in peace.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-minimum-number-hunters 0)
    (set-strategic-number sn-maximum-hunt-drop-distance -2)
    (disable-self)
)
```

---

### 745

> **They ask:** The health of the unit is not known to the game.
>
> ```per
> (defrule
>     (game-time > 60)
> =>
>     (up-full-reset-search)
>     (up-find-local c: villager-class c: 1)
>     (up-set-target-object search-local c: 0)
> )
> (defrule
>     (game-time > 60)
>     (up-object-data object-data-hitpoints < 20)
> =>
>     (chat-to-allies "He bleeds.")
>     (disable-self)
> )
> ```

**Vitruvius:** In DE the words for object data want a `defconst` of yours: `object-data-hitpoints` is 10.

```per
(defconst object-data-hitpoints 10)
(defrule
    (game-time > 60)
=>
    (up-full-reset-search)
    (up-find-local c: villager-class c: 1)
    (up-set-target-object search-local c: 0)
)

(defrule
    (game-time > 60)
    (up-object-data object-data-hitpoints < 20)
=>
    (chat-to-allies "He bleeds.")
    (disable-self)
)
```

---

### 746

> **They ask:** The game says there is an error in this rule.
>
> ```per
> (defrule
>     (can-train knight-line)
>     (unit-type-count-total knight-line < 20)
>     (train knight-line)
> )
> ```

**Vitruvius:** The arrow `=>` between conditions and actions is missing.

```per
(defrule
    (can-train knight-line)
    (unit-type-count-total knight-line < 20)
=>
    (train knight-line)
)
```

---

### 747

> **They ask:** Far targets seem to be ignored by my AI.

**Vitruvius:** `sn-zero-priority-distance` is the distance at which an order loses all weight, 50 at first. Set it to 255.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-zero-priority-distance 255)
    (disable-self)
)
```

---

### 748

> **They ask:** I want to add to my goal.
>
> ```per
> (defconst gl-raids 101)
> (defrule
>     (current-age >= feudal-age)
> =>
>     (up-modify-goal gl-raids + 5)
>     (disable-self)
> )
> ```

**Vitruvius:** Arithmetic needs the letter of the kind: `c:+` for a plain number.

```per
(defconst gl-raids 101)

(defrule
    (current-age >= feudal-age)
=>
    (up-modify-goal gl-raids c:+ 5)
    (disable-self)
)
```

---

### 749

> **They ask:** How do I get my AI to hunt boars?

**Vitruvius:** `sn-enable-boar-hunting` 1 allows deer and boar, 2 boar only, 0 deer only. Then somebody must be told to hunt: `sn-minimum-number-hunters`, and `sn-minimum-boar-hunt-group-size` must not be larger than what you can spare.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-enable-boar-hunting 1)
    (set-strategic-number sn-minimum-number-hunters 0)
    (set-strategic-number sn-minimum-boar-hunt-group-size 3)
    (set-strategic-number sn-minimum-boar-lure-group-size 1)
    (disable-self)
)

(defrule
    (unit-type-count villager >= 7)
    (dropsite-min-distance live-boar > 0)
    (dropsite-min-distance live-boar < 30)
=>
    (set-strategic-number sn-minimum-number-hunters 1)
)
```

---

### 750

> **They ask:** My AI has 25 gatherers, `sn-gold-gatherer-percentage` is 40 and `sn-gold-modifier-percentage` is 10. How many go to gold?

**Vitruvius:** 13. The engine reckons (40 + 10) times 25 times 0.01, which is 12.5, adds a half and cuts off the rest.

---

### 751

> **They ask:** What is the exact form of `up-lerp-tiles`?

**Vitruvius:** Four: `Point`, `Point`, `typeOp` and `Value`. It is an action and stands after `=>`. It writes into `Point`, so that must be the number or name of a goal. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-lerp-tiles gl-spot-x gl-mid-x c: 12)
```

---

### 752

> **They ask:** Which ways are there to make an AI attack?

**Vitruvius:** Four. `attack-now` sends a share of the army once. Attack groups, by `sn-number-attack-groups`, go out again and again. The town-size attack enlarges the "town" to the enemy. And direct unit control gives each order itself: strongest, and the most work. Begin with the first.

---

### 753

> **They ask:** What is Elite Ghulam called in a .per file?

**Vitruvius:** The name is `ri-elite-ghulam` (technology 840, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-ghulam)
=>
    (research ri-elite-ghulam)
)
```

---

### 754

> **They ask:** Do allied AIs tell each other what they have seen?

**Vitruvius:** Yes, while `sn-coop-share-information` is 1, as it is at first.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-coop-share-information 1)
    (disable-self)
)
```

---

### 755

> **They ask:** How does an AI script research Siege Elephant?

**Vitruvius:** The name is `ri-siege-elephant` (technology 838, Siege Workshop, from the Imperial Age on).

```per
(defrule
    (can-research ri-siege-elephant)
=>
    (research ri-siege-elephant)
)
```

---

### 756

> **They ask:** Can escrowed stone pay for a gate?

**Vitruvius:** Yes, if you ask `can-build-gate-with-escrow` and release the stone before building.

```per
(defrule
    (can-build-gate-with-escrow 1)
    (gate-count 1 < 1)
=>
    (release-escrow stone)
    (build-gate 1)
)
```

---

### 757

> **They ask:** How do I keep several yes-or-no facts in one goal?

**Vitruvius:** With flags, the powers of two: 1, 2, 4, 8 and so on. `(up-modify-flag gl-seen c:+ 2)` raises one, and `c:- 2` takes it down. Nothing but + and - is allowed.

```per
(defconst gl-seen 101)
(defconst saw-castle 1)
(defconst saw-market 2)

(defrule
    (true)
=>
    (set-goal gl-seen 0)
    (disable-self)
)

(defrule
    (players-building-type-count any-enemy castle > 0)
=>
    (up-modify-flag gl-seen c:+ saw-castle)
    (disable-self)
)

(defrule
    (players-building-type-count any-enemy market > 0)
=>
    (up-modify-flag gl-seen c:+ saw-market)
    (disable-self)
)
```

---

### 758

> **They ask:** Write the AI rule that researches Siege Onager.

**Vitruvius:** The name is `ri-siege-onager` (technology 320, Siege Workshop, from the Imperial Age on).

```per
(defrule
    (can-research ri-siege-onager)
=>
    (research ri-siege-onager)
)
```

---

### 759

> **They ask:** My raiders die under the enemy's town center, because they attack it first.

**Vitruvius:** `sn-disable-tower-priority` 1 takes away the special draw of towers, town centers and castles for men who choose a target nearby.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-disable-tower-priority 1)
    (set-strategic-number sn-ignore-attack-group-under-attack 1)
    (disable-self)
)
```

---

### 760

> **They ask:** How do I notice that my team holds all relics?

**Vitruvius:** `(hold-relics)`. It takes nothing. Then the monasteries want guarding.

```per
(defrule
    (hold-relics)
    (can-build castle)
=>
    (build castle)
)
```

---

### 761

> **They ask:** How does my AI notice an enemy tower in its town?

**Vitruvius:** `(enemy-buildings-in-town)` takes nothing and is true if a sighted enemy building, even a wall, lies within `sn-maximum-town-size` of the town center. With a large town size it speaks of the enemy's own town.

```per
(defrule
    (enemy-buildings-in-town)
    (strategic-number sn-maximum-town-size < 40)
    (can-train militiaman-line)
=>
    (train militiaman-line)
)
```

---

### 762

> **They ask:** Three alternatives, and the game refuses them.
>
> ```per
> (defrule
>     (can-train knight-line)
>     (or (gold-amount > 800) (town-under-attack) (military-population < 10))
> =>
>     (train knight-line)
> )
> ```

**Vitruvius:** `or` takes exactly two facts. Put the second and third into an `or` of their own.

```per
(defrule
    (can-train knight-line)
    (or (gold-amount > 800) (or (town-under-attack) (military-population < 10)))
=>
    (train knight-line)
)
```

---

### 763

> **They ask:** building-count or building-count-total, when do I need which?

**Vitruvius:** `building-count-total` adds the ones still under construction. Use it when you limit what is to be built, and the plain one when you need something finished.

```per
(defrule
    (building-count-total < 15)
    (current-age >= castle-age)
    (can-build house)
=>
    (build house)
)
```

---

### 764

> **They ask:** up-build place-control puts my castle a little away from the spot I named. Why?

**Vitruvius:** It looks inside a zone around the spot, `sn-placement-zone-size` tiles at first, and widens it while nothing fits. Make it smaller for more exactness.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-placement-zone-size 4)
    (disable-self)
)
```

---

### 765

> **They ask:** How does an AI script research Elite Berserk?

**Vitruvius:** The name is `ri-elite-berserk` (technology 398, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-berserk)
=>
    (research ri-elite-berserk)
)
```

---

### 766

> **They ask:** What is Andean Sling called in a .per file?

**Vitruvius:** The name is `ri-andean-sling` (technology 516, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-andean-sling)
=>
    (research ri-andean-sling)
)
```

---

### 767

> **They ask:** I keep mixing up the parameters of `up-chat-data-to-player`. Which come in which place?

**Vitruvius:** Four: `PlayerNumber`, `String`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-chat-data-to-player 1 "You owe me %d gold" g: gl-debt)
```

---

### 768

> **They ask:** I set my variable at the top and it is refused.
>
> ```per
> (defrule
>     (true)
> =>
>     (defconst gl-stage 101)
>     (set-goal gl-stage 1)
>     (disable-self)
> )
> ```

**Vitruvius:** `defconst` stands outside of rules, and a goal is set by `set-goal`.

```per
(defconst gl-stage 101)

(defrule
    (true)
=>
    (set-goal gl-stage 1)
    (disable-self)
)
```

---

### 769

> **They ask:** Which word holds the whole line of the Longbowman in an AI script?

**Vitruvius:** Use the line, `longbowman-line`. In it: Longbowman (`longbowman`, 8), Elite Longbowman (`elite-longbowman`, 530). They come from: Castle.

```per
(defrule
    (can-train longbowman-line)
    (unit-type-count-total longbowman-line < 15)
=>
    (train longbowman-line)
)
```

---

### 770

> **They ask:** What is the exact form of `load-random`?

**Vitruvius:** Two: `Value` and `String`. It stands outside of rules. For example:

```per
(load-random 30 "MyAI/rush" 30 "MyAI/boom" "MyAI/normal")
```

---

### 771

> **They ask:** Should I use sn-percent-civilian-builders in a DE script?

**Vitruvius:** `sn-percent-civilian-builders` stands in the old lists of strategic numbers, but it has no effect in DE. The cap on builders does work:

```per
(defrule
    (true)
=>
    (set-strategic-number sn-cap-civilian-builders 200)
    (disable-self)
)
```

---

### 772

> **They ask:** On which difficulties is `(difficulty >= moderate)` true?

**Vitruvius:** On easiest, easy and moderate. The numbers run backwards: easiest 4, easy 3, moderate 2, hard 1, hardest 0, extreme -1.

---

### 773

> **They ask:** How does my AI train the Knight and count its upgrades too?

**Vitruvius:** Use the line, `knight-line`. In it: Knight (`knight`, 38), Cavalier (`cavalier`, 283), Paladin (`paladin`, 569), Savar (`savar`, 1813). They come from: Stable.

```per
(defrule
    (can-train knight-line)
    (unit-type-count-total knight-line < 15)
=>
    (train knight-line)
)
```

---

### 774

> **They ask:** Food is 50 and wood is 50. Does this rule speak?
>
> ```per
> (defrule
>     (xor (food-amount > 200) (wood-amount > 200))
> =>
>     (chat-to-allies "Yes.")
> )
> ```

**Vitruvius:** No. The first fact is false, the second false, and `xor` is true only if exactly one is.

---

### 775

> **They ask:** What is the exact form of `up-clean-search`?

**Vitruvius:** Three: `SearchSource`, `ObjectData` and `SearchOrder`. It is an action and stands after `=>`. For example:

```per
(up-clean-search search-remote object-data-hitpoints search-order-asc)
```

---

### 776

> **They ask:** Suppose the script is read every 15 seconds, at 0, 15, 30 and so on up to 150. At which seconds does it speak?
>
> ```per
> (defconst t-bell 1)
>
> (defrule
>     (true)
> =>
>     (enable-timer t-bell 45)
>     (disable-self)
> )
>
> (defrule
>     (timer-triggered t-bell)
> =>
>     (chat-to-allies "Ding.")
>     (enable-timer t-bell 45)
> )
> ```

**Vitruvius:** At 45, 90, 135. The timer runs 45 seconds and is heard at the first pass after that; then it starts anew from that moment.

---

### 777

> **They ask:** What do the three goals hold after the first pass?
>
> ```per
> (defconst gl-round 101)
> (defconst gl-cut 102)
> (defconst gl-rest 103)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-round 25)
>     (set-goal gl-cut 25)
>     (set-goal gl-rest 25)
>     (up-modify-goal gl-round c:/ 10)
>     (up-modify-goal gl-cut c:z/ 10)
>     (up-modify-goal gl-rest c:mod 10)
>     (disable-self)
> )
> ```

**Vitruvius:** `gl-round` 3, `gl-cut` 2, `gl-rest` 5. 25 by 10 is 2.5; `/` rounds it to the nearest, `z/` cuts it off, and `mod` gives what is left.

---

### 778

> **They ask:** Three alternatives, and the game refuses them.
>
> ```per
> (defrule
>     (can-train skirmisher-line)
>     (or (food-amount > 800) (town-under-attack) (military-population < 10))
> =>
>     (train skirmisher-line)
> )
> ```

**Vitruvius:** `or` takes exactly two facts. Put the second and third into an `or` of their own.

```per
(defrule
    (can-train skirmisher-line)
    (or (food-amount > 800) (or (town-under-attack) (military-population < 10)))
=>
    (train skirmisher-line)
)
```

---

### 779

> **They ask:** What number is in the goal, and is the flag 2 up?
>
> ```per
> (defconst gl-seen 101)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-seen 0)
>     (disable-self)
> )
>
> (defrule
>     (true)
> =>
>     (up-modify-flag gl-seen c:+ 4)
>     (up-modify-flag gl-seen c:+ 16)
>     (up-modify-flag gl-seen c:- 4)
> )
> ```

**Vitruvius:** 16. The flags 4, 16 are raised and 4 is taken down again. Flag 2 is down.

---

### 780

> **They ask:** What is the exact form of `up-get-point-distance`?

**Vitruvius:** Three: `Point`, `Point` and `OutputGoalId`. It is an action and stands after `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. For example:

```per
(up-get-point-distance gl-a-x gl-b-x gl-far)
```

---

### 781

> **They ask:** How can a scenario AI give its own knights 50 more hit points?

**Vitruvius:** `(fe-cc-effect-amount effect-add-attribute knight 0 50)`: the effect, the unit, the attribute by its number (0 is hit points) and the amount. It counts as a cheat and changes only this AI's own units. Each step of the line needs its own line of code.

```per
(defrule
    (true)
=>
    (fe-cc-effect-amount effect-add-attribute knight 0 50)
    (fe-cc-effect-amount effect-add-attribute cavalier 0 50)
    (disable-self)
)
```

---

### 782

> **They ask:** My scout runs about for the whole game. How do I call it off?

**Vitruvius:** `(up-reset-scouts)` ends all land scouting by soldiers. To keep it so, set `sn-number-explore-groups` to 0 as well.

```per
(defrule
    (game-time > 900)
=>
    (set-strategic-number sn-number-explore-groups 0)
    (up-reset-scouts)
    (disable-self)
)
```

---

### 783

> **They ask:** This greeting is refused.
>
> ```per
> (defrule
>     (current-age feudal-age)
> =>
>     (chat-to-allies "I have arrived.")
>     (disable-self)
> )
> ```

**Vitruvius:** The comparison is missing between `current-age` and the age.

```per
(defrule
    (current-age >= feudal-age)
=>
    (chat-to-allies "I have arrived.")
    (disable-self)
)
```

---

### 784

> **They ask:** How does an AI script research Loom?

**Vitruvius:** The name is `ri-loom` (technology 22, Town Center, from the Dark Age on).

```per
(defrule
    (can-research ri-loom)
=>
    (research ri-loom)
)
```

---

### 785

> **They ask:** Is there one command for both the garrison and the distance filter?

**Vitruvius:** `(up-filter-range -1 -1 0 15)`: least and greatest garrison, then least and greatest distance from the target point; -1 leaves one open.

```per
(defconst gl-home-x 101)
(defconst gl-home-y 102)

(defrule
    (town-under-attack)
=>
    (up-get-point position-self gl-home-x)
    (up-set-target-point gl-home-x)
    (up-full-reset-search)
    (up-filter-range -1 -1 0 15)
    (up-find-local c: villager-class c: 15)
    (disable-self)
)
```

---

### 786

> **They ask:** What is Elite Cataphract called in a .per file?

**Vitruvius:** The name is `ri-elite-cataphract` (technology 361, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-cataphract)
=>
    (research ri-elite-cataphract)
)
```

---

### 787

> **They ask:** What is Keep called in a .per file?

**Vitruvius:** The name is `ri-keep` (technology 63, University, from the Imperial Age on).

```per
(defrule
    (can-research ri-keep)
=>
    (research ri-keep)
)
```

---

### 788

> **They ask:** How does my AI know whether a tile lies on a hill?

**Vitruvius:** `(up-point-elevation gl-spot-x >= 2)` compares the height of the tile.

```per
(defconst gl-spot-x 101)
(defconst gl-spot-y 102)

(defrule
    (true)
=>
    (up-get-point position-center gl-spot-x)
    (disable-self)
)

(defrule
    (game-time > 2)
    (up-point-elevation gl-spot-x >= 2)
=>
    (chat-to-allies "The middle lies high. Let us take it.")
    (disable-self)
)
```

---

### 789

> **They ask:** What is the exact form of `chat-to-player-using-range`?

**Vitruvius:** Three: `PlayerNumber`, `LanguageId` and `Value`. It is an action and stands after `=>`. For example:

```per
(chat-to-player-using-range 1 22322 1)
```

---

### 790

> **They ask:** How many things does `up-get-projectile-player` take, and in which order?

**Vitruvius:** Two: `ProjectileType` and `OutputGoalId`. It is an action and stands after `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. For example:

```per
(up-get-projectile-player projectile-watch-tower gl-who)
```

---

### 791

> **They ask:** Which word holds the whole line of the Steppe Lancer in an AI script?

**Vitruvius:** Use the line, `steppe-lancer-line`. In it: Steppe Lancer (`steppe-lancer`, 1370), Elite Steppe Lancer (`elite-steppe-lancer`, 1372). They come from: Stable.

```per
(defrule
    (can-train steppe-lancer-line)
    (unit-type-count-total steppe-lancer-line < 15)
=>
    (train steppe-lancer-line)
)
```

---

### 792

> **They ask:** My AI stops loading after I added #load-if-defined MAYAN-CIV. What may be missing?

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

### 793

> **They ask:** The game shows an error with a line number when my AI loads. What are the usual causes?

**Vitruvius:** A bracket too few or too many, a missing `=>`, a word that is not defined, a wrong count of values, text without its closing quote. Look at the line named and the rule just above it: the game notices a missing bracket only when the next rule begins.

---

### 794

> **They ask:** Food is 100, wood is 900. Which plan stands at the end of the pass?
>
> ```per
> (defconst gl-plan 101)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-plan 1)
> )
>
> (defrule
>     (food-amount > 800)
> =>
>     (set-goal gl-plan 2)
> )
>
> (defrule
>     (wood-amount > 800)
> =>
>     (set-goal gl-plan 3)
> )
> ```

**Vitruvius:** 3. The rules are read from top to bottom, and the last one whose condition holds has the last word: the one for wood stands lowest and applies.

---

### 795

> **They ask:** Write the AI rule that researches Aznauri Cavalry.

**Vitruvius:** The name is `ri-aznauri-cavalry` (technology 924, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-aznauri-cavalry)
=>
    (research ri-aznauri-cavalry)
)
```

---

### 796

> **They ask:** How do I tell that there is no easy food left near my town center?

**Vitruvius:** `(sheep-and-forage-too-far)` is true when neither sheep nor berries lie within 8 tiles of a drop-off place. Then it is time for farms.

```per
(defrule
    (sheep-and-forage-too-far)
    (can-build farm)
    (building-type-count-total farm < 8)
=>
    (build farm)
)
```

---

### 797

> **They ask:** In my campaign the guards should walk back to their barracks when idle.

**Vitruvius:** `sn-gather-idle-soldiers-at-spawn-point` 1, and `sn-gather-defense-units` 1 with it, for it needs that.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-gather-defense-units 1)
    (set-strategic-number sn-gather-idle-soldiers-at-spawn-point 1)
    (disable-self)
)
```

---

### 798

> **They ask:** How many villagers go out to lure the boar?

**Vitruvius:** As many as `sn-minimum-boar-lure-group-size` says. A very high number keeps the AI from luring a new one while the old is being eaten.

```per
(defrule
    (up-remaining-boar-amount > 100)
    (up-remaining-boar-amount < 65535)
=>
    (set-strategic-number sn-minimum-boar-lure-group-size 8)
)

(defrule
    (up-remaining-boar-amount <= 100)
=>
    (set-strategic-number sn-minimum-boar-lure-group-size 1)
)
```

---

### 799

> **They ask:** I wrote (commodity-selling-price >= 30) and get an error.

**Vitruvius:** The good is missing. The form is `(commodity-selling-price wood >= 30)`: how much gold 100 wood bring now.

```per
(defrule
    (can-sell-commodity wood)
    (commodity-selling-price wood >= 30)
    (wood-amount > 1500)
=>
    (sell-commodity wood)
)
```

---

### 800

> **They ask:** What is Gold Shaft Mining called in a .per file?

**Vitruvius:** The name is `ri-gold-shaft-mining` (technology 182, Mining Camp, from the Castle Age on).

```per
(defrule
    (can-research ri-gold-shaft-mining)
=>
    (research ri-gold-shaft-mining)
)
```

---

### 801

> **They ask:** Is this the way to count up?
>
> ```per
> (defconst gl-wave 101)
> (defrule
>     (current-age >= feudal-age)
> =>
>     (set-goal gl-wave gl-wave + 3)
>     (disable-self)
> )
> ```

**Vitruvius:** `set-goal` only stores one plain number. To reckon take `up-modify-goal`.

```per
(defconst gl-wave 101)

(defrule
    (current-age >= feudal-age)
=>
    (up-modify-goal gl-wave c:+ 3)
    (disable-self)
)
```

---

### 802

> **They ask:** What do the parts of (up-build place-control 0 c: castle) mean?

**Vitruvius:** First the way of placing: `place-normal`, `place-forward`, `place-control` or `place-point`. Then a goal that says whether escrow may be used, or 0 for no. Then the building with its prefix. `place-control` needs `up-set-placement-data` first.

```per
(defrule
    (up-can-build 0 c: castle)
    (building-type-count-total castle < 1)
=>
    (up-set-placement-data my-player-number town-center c: 12)
    (up-build place-control 0 c: castle)
)
```

---

### 803

> **They ask:** I keep mixing up the parameters of `game-time`. Which come in which place?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(game-time >= 600)
```

---

### 804

> **They ask:** How many things does `building-count` take, and in which order?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(building-count > 60)
```

---

### 805

> **They ask:** Which word holds the whole line of the Urumi Swordsman in an AI script?

**Vitruvius:** Use the line, `urumi-swordsman-line`. In it: Urumi Swordsman (`urumi-swordsman`, 1735), Elite Urumi Swordsman (`elite-urumi-swordsman`, 1737). They come from: Castle.

```per
(defrule
    (can-train urumi-swordsman-line)
    (unit-type-count-total urumi-swordsman-line < 15)
=>
    (train urumi-swordsman-line)
)
```

---

### 806

> **They ask:** How does my AI break its alliance with player 1?

**Vitruvius:** `(set-stance 1 enemy)`. It changes your side only; his stance toward you is his own affair.

```per
(defrule
    (event-detected trigger 12)
=>
    (acknowledge-event trigger 12)
    (set-stance 1 enemy)
    (chat-to-player 1 "Our treaty is ashes.")
)
```

---

### 807

> **They ask:** I keep mixing up the parameters of `fe-idle-pasture-count`. Which come in which place?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(fe-idle-pasture-count > 2)
```

---

### 808

> **They ask:** How does an XS script give a number to an AI, and how does the AI start it?

**Vitruvius:** The AI starts it with `xs-script-call`, and the XS function writes with `xsSetGoal(101, value)` into the AI's goal 101. The function must have no parameters, and the `include` must come after every `load`.

```per
(include "census.xs")
(defconst gl-census 101)
(defconst t-census 1)

(defrule
    (true)
=>
    (enable-timer t-census 30)
    (disable-self)
)

(defrule
    (timer-triggered t-census)
=>
    (xs-script-call "takeCensus")
    (enable-timer t-census 30)
)

(defrule
    (up-compare-goal gl-census > 20)
=>
    (chat-to-allies "The census is done.")
    (disable-self)
)
```

---

### 809

> **They ask:** How do I copy a shared goal into one of my own?

**Vitruvius:** `(up-get-shared-goal c: 1 gl-copy)`. Then it can be compared with `>` and `<`.

```per
(defconst gl-copy 101)

(defrule
    (true)
=>
    (up-get-shared-goal c: 1 gl-copy)
)

(defrule
    (up-compare-goal gl-copy > 3)
=>
    (attack-now)
    (disable-self)
)
```

---

### 810

> **They ask:** How does an AI script research Padded Archer Armor?

**Vitruvius:** The name is `ri-padded-archer-armor` (technology 211, Blacksmith, from the Feudal Age on).

```per
(defrule
    (can-research ri-padded-archer-armor)
=>
    (research ri-padded-archer-armor)
)
```

---

### 811

> **They ask:** I want different gatherer percentages for each age. Write the rules.

**Vitruvius:** One rule for each age, each firing once as the age begins. Every set makes 100.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-food-gatherer-percentage 70)
    (set-strategic-number sn-wood-gatherer-percentage 30)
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

(defrule
    (current-age >= castle-age)
=>
    (set-strategic-number sn-food-gatherer-percentage 45)
    (set-strategic-number sn-wood-gatherer-percentage 22)
    (set-strategic-number sn-gold-gatherer-percentage 28)
    (set-strategic-number sn-stone-gatherer-percentage 5)
    (disable-self)
)

(defrule
    (current-age >= imperial-age)
=>
    (set-strategic-number sn-food-gatherer-percentage 45)
    (set-strategic-number sn-wood-gatherer-percentage 18)
    (set-strategic-number sn-gold-gatherer-percentage 32)
    (set-strategic-number sn-stone-gatherer-percentage 5)
    (disable-self)
)
```

---

### 812

> **They ask:** My AI loads but does nothing. How do I look for the fault?

**Vitruvius:** First a rule that speaks: if the message comes, the file is read. Then put a message into the rule you doubt, and take its conditions away one by one. Most often it is a condition that can never be true, a timer nobody starts, or an `#load-if` with a wrong symbol.

```per
(defrule
    (game-time > 3)
=>
    (chat-to-all "I am awake.")
    (disable-self)
)
```

---

### 813

> **They ask:** What does `gl-sum` hold after 3 passes?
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
>     (up-modify-goal gl-sum c:+ 7)
> )
> ```

**Vitruvius:** 21. The first rule works once and sets 0. The second works in every pass, also in the first: 3 times 7 is 21.

---

### 814

> **They ask:** How does an AI script research Heavy Warships?

**Vitruvius:** The name is `ri-galleon` (technology 35, Dock, from the Imperial Age on). Not `ri-heavy-warships`: the game keeps its own old word here.

```per
(defrule
    (can-research ri-galleon)
=>
    (research ri-galleon)
)
```

---

### 815

> **They ask:** How can my AI announce which technology it is going to research?

**Vitruvius:** `up-store-tech-name` puts the name into the text buffer, and `%s` with 7031232 prints it in the same rule.

```per
(defrule
    (can-research my-unique-research)
=>
    (up-store-tech-name c: my-unique-research)
    (up-chat-data-to-self "Next comes %s" c: 7031232)
    (research my-unique-research)
)
```

---

### 816

> **They ask:** What number is in the goal, and is the flag 2 up?
>
> ```per
> (defconst gl-seen 101)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-seen 0)
>     (disable-self)
> )
>
> (defrule
>     (true)
> =>
>     (up-modify-flag gl-seen c:+ 1)
>     (up-modify-flag gl-seen c:+ 4)
>     (up-modify-flag gl-seen c:- 1)
> )
> ```

**Vitruvius:** 4. The flags 1, 4 are raised and 1 is taken down again. Flag 2 is down.

---

### 817

> **They ask:** I wrote this the way I know from other languages. Mend it.
>
> ```per
> if (can-train(knight-line) && unit-type-count-total(knight-line) < 20) {
>     train(knight-line);
> }
> ```

**Vitruvius:** This language has no `if`, no braces and no `&&`. The conditions stand before `=>`, each in its own brackets, and they are joined by themselves.

```per
(defrule
    (can-train knight-line)
    (unit-type-count-total knight-line < 20)
=>
    (train knight-line)
)
```

---

### 818

> **They ask:** I keep mixing up the parameters of `attack-soldier-count`. Which come in which place?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(attack-soldier-count > 0)
```

---

### 819

> **They ask:** What is the exact form of `set-stance`?

**Vitruvius:** Two: `PlayerNumber` and `PlayerStance`. It is an action and stands after `=>`. For example:

```per
(set-stance 1 enemy)
```

---

### 820

> **They ask:** Write the AI rule that researches Greek Fire.

**Vitruvius:** The name is `ri-greek-fire` (technology 464, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-greek-fire)
=>
    (research ri-greek-fire)
)
```

---

### 821

> **They ask:** How does my AI train the Keshik and count its upgrades too?

**Vitruvius:** Use the line, `keshik-line`. In it: Keshik (`keshik`, 1228), Elite Keshik (`elite-keshik`, 1230). They come from: Castle.

```per
(defrule
    (can-train keshik-line)
    (unit-type-count-total keshik-line < 15)
=>
    (train keshik-line)
)
```

---

### 822

> **They ask:** What is the exact form of `up-get-point-zone`?

**Vitruvius:** Two: `Point` and `OutputGoalId`. It is an action and stands after `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. For example:

```per
(up-get-point-zone gl-my-x gl-my-zone)
```

---

### 823

> **They ask:** How many rules, goals and timers does a DE script have?

**Vitruvius:** In DE: 10,000 rules, 32 elements in a rule, counted together, 16,000 goals, 100 timers, 256 shared goals, 511 strategic numbers, 20 search groups. Older versions have less: UserPatch 16 elements, 512 goals and 50 timers, the first Conquerors only 40 goals.

---

### 824

> **They ask:** My scenario has a trigger that wakes the AI with AI Script Goal 1, and a second with goal 2 that makes it surrender to the player. Write the AI side.

**Vitruvius:** The state lives in a goal. Each event is acknowledged in its rule; the surrender changes the stance and raises signal 9, for which your trigger can wait with AI Signal 9.

```per
(defconst gl-state 101)
(defconst asleep 0)
(defconst awake 1)
(defconst yielded 2)

(defrule
    (true)
=>
    (set-goal gl-state asleep)
    (set-strategic-number sn-number-attack-groups 0)
    (set-strategic-number sn-percent-attack-soldiers 80)
    (disable-self)
)

(defrule
    (event-detected trigger 1)
    (goal gl-state asleep)
=>
    (acknowledge-event trigger 1)
    (set-goal gl-state awake)
    (attack-now)
    (chat-to-player 1 "You have woken us. Regret it.")
)

(defrule
    (event-detected trigger 2)
    (not (goal gl-state yielded))
=>
    (acknowledge-event trigger 2)
    (set-goal gl-state yielded)
    (up-reset-attack-now)
    (up-retreat-now)
    (set-stance 1 ally)
    (set-signal 9)
    (chat-to-player 1 "Enough. The town is yours.")
)

(defrule
    (goal gl-state awake)
    (can-train militiaman-line)
    (unit-type-count-total militiaman-line < 15)
=>
    (train militiaman-line)
)
```

---

### 825

> **They ask:** I keep mixing up the parameters of `up-filter-range`. Which come in which place?

**Vitruvius:** Four: `MinGarrison`, `MaxGarrison`, `MinDistance` and `MaxDistance`. It is an action and stands after `=>`. For example:

```per
(up-filter-range -1 -1 0 15)
```

---

### 826

> **They ask:** Food is 500 and wood is 500. Does this rule speak?
>
> ```per
> (defrule
>     (and (food-amount > 200) (wood-amount > 200))
> =>
>     (chat-to-allies "Yes.")
> )
> ```

**Vitruvius:** Yes. The first fact is true, the second true, and `and` is true only if both are.

---

### 827

> **They ask:** Which word holds the whole line of the Serjeant in an AI script?

**Vitruvius:** Use the line, `serjeant-line`. In it: Serjeant (`serjeant`, 1658), Elite Serjeant (`elite-serjeant`, 1659). They come from: Castle.

```per
(defrule
    (can-train serjeant-line)
    (unit-type-count-total serjeant-line < 15)
=>
    (train serjeant-line)
)
```

---

### 828

> **They ask:** up-target-objects spreads my men too thin. Can I ask for groups of five for each target?

**Vitruvius:** `sn-number-tasked-units` 5. At 0 they are spread evenly over all targets.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-number-tasked-units 5)
    (disable-self)
)
```

---

### 829

> **They ask:** What is the difference between any-enemy and every-enemy?

**Vitruvius:** `any-enemy` is true if at least one enemy fits, `every-enemy` only if all do. And after `any-enemy` the actions may say `this-any-enemy`, the one who was found.

```per
(defrule
    (players-current-age every-enemy >= castle-age)
    (can-build castle)
=>
    (build castle)
)
```

---

### 830

> **They ask:** How does my AI train the War Elephant and count its upgrades too?

**Vitruvius:** Use the line, `war-elephant-line`. In it: War Elephant (`war-elephant`, 239), Elite War Elephant (`elite-war-elephant`, 558). They come from: Castle.

```per
(defrule
    (can-train war-elephant-line)
    (unit-type-count-total war-elephant-line < 15)
=>
    (train war-elephant-line)
)
```

---

### 831

> **They ask:** How do I make my AI give up when it is beaten?

**Vitruvius:** With `(resign)`. Ask several things at once, so that it does not quit after one lost fight, and let it say goodbye in the same rule.

```per
(defrule
    (game-time > 1200)
    (military-population < 3)
    (civilian-population < 5)
    (building-type-count-total town-center < 1)
=>
    (chat-to-all "Vae victis. I yield.")
    (resign)
)
```

---

### 832

> **They ask:** Write the AI rule that researches Steppe Husbandry.

**Vitruvius:** The name is `ri-steppe-husbandry` (technology 689, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-steppe-husbandry)
=>
    (research ri-steppe-husbandry)
)
```

---

### 833

> **They ask:** Why does my unit search still return the men of the last one?

**Vitruvius:** Searches remember their results and filters. Begin each new piece of unit control with `(up-full-reset-search)`, which empties both lists and takes off all filters.

```per
(defrule
    (game-time > 60)
=>
    (up-full-reset-search)
    (up-find-local c: villager-class c: 5)
    (disable-self)
)
```

---

### 834

> **They ask:** I keep mixing up the parameters of `up-allied-goal`. Which come in which place?

**Vitruvius:** Four: `PlayerNumber`, `GoalId`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-allied-goal any-computer-ally gl-stage == 2)
```

---

### 835

> **They ask:** How do I add the price of a technology to my savings plan?

**Vitruvius:** `(up-add-research-cost c: ri-chain-mail c: 1)` adds it to the cost goals. A negative count takes it off again.

```per
(defconst gl-cost-food 101)
(defconst gl-cost-wood 102)
(defconst gl-cost-stone 103)
(defconst gl-cost-gold 104)

(defrule
    (true)
=>
    (up-setup-cost-data 1 gl-cost-food)
    (up-add-research-cost c: ri-chain-mail c: 1)
)

(defrule
    (food-amount g:>= gl-cost-food)
    (gold-amount g:>= gl-cost-gold)
    (can-research ri-chain-mail)
=>
    (research ri-chain-mail)
)
```

---

### 836

> **They ask:** Write the AI rule that researches Royal Heirs.

**Vitruvius:** The name is `ri-royal-heirs` (technology 574, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-royal-heirs)
=>
    (research ri-royal-heirs)
)
```

---

### 837

> **They ask:** How does my AI see that an enemy has reached the Castle Age?

**Vitruvius:** `(players-current-age any-enemy >= castle-age)`.

```per
(defrule
    (players-current-age any-enemy >= castle-age)
    (can-train spearman-line)
    (unit-type-count-total spearman-line < 10)
=>
    (train spearman-line)
)
```

---

### 838

> **They ask:** How do I test a defconst in a rule, for example a switch at the top of my file?

**Vitruvius:** `(up-compare-const name == 1)`. So one constant at the top of the file can switch whole groups of rules on and off.

```per
(defconst talkative 1)

(defrule
    (up-compare-const talkative == 1)
    (town-under-attack)
=>
    (chat-to-allies "They are inside my town!")
    (disable-self)
)
```

---

### 839

> **They ask:** Three alternatives, and the game refuses them.
>
> ```per
> (defrule
>     (can-train camel-line)
>     (or (gold-amount > 800) (town-under-attack) (military-population < 10))
> =>
>     (train camel-line)
> )
> ```

**Vitruvius:** `or` takes exactly two facts. Put the second and third into an `or` of their own.

```per
(defrule
    (can-train camel-line)
    (or (gold-amount > 800) (or (town-under-attack) (military-population < 10)))
=>
    (train camel-line)
)
```

---

### 840

> **They ask:** One number for Regicide and another for all other games, decided at load time. How?

**Vitruvius:** Yes: `#else` stands between `#load-if-defined` and `#end-if`. Here a constant gets one value in Regicide and another everywhere else, and the rules below use the name alone.

```per
#load-if-defined REGICIDE
(defconst guard-size 12)
#else
(defconst guard-size 4)
#end-if

(defrule
    (can-train spearman-line)
    (unit-type-count-total spearman-line < guard-size)
=>
    (train spearman-line)
)
```

---

### 841

> **They ask:** What is the wish after this pass?
>
> ```per
> (defconst gl-wish 101)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-wish 22)
>     (up-modify-goal gl-wish c:max 5)
>     (up-modify-goal gl-wish c:min 30)
> )
> ```

**Vitruvius:** 22. `c:max 5` lets it be no less than 5, and `c:min 30` no more than 30; 22 lies between and stays.

---

### 842

> **They ask:** How do I count enemy towers inside my town?

**Vitruvius:** `(up-building-type-in-town c: watch-tower > 0)`. Town means the circle of `sn-maximum-town-size`.

```per
(defrule
    (up-building-type-in-town c: watch-tower > 0)
    (can-train battering-ram-line)
    (unit-type-count-total battering-ram-line < 2)
=>
    (train battering-ram-line)
)
```

---

### 843

> **They ask:** What is the exact form of `wall-invisible-percentage`?

**Vitruvius:** Three: `Perimeter`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(wall-invisible-percentage 1 == 0)
```

---

### 844

> **They ask:** Should I use sn-auto-build-fishing-boats in a DE script?

**Vitruvius:** `sn-auto-build-fishing-boats` stands in the old lists of strategic numbers, but it has no effect in DE. A rule trains them:

```per
(defrule
    (can-train fishing-ship)
    (unit-type-count-total fishing-ship < 6)
=>
    (train fishing-ship)
)
```

---

### 845

> **They ask:** Write the part that always keeps a living enemy as the target, the nearest first.

**Vitruvius:** It looks when there is no target or when he is beaten, and it checks that one was found before it uses the number.

```per
(defconst gl-foe 101)

(defrule
    (true)
=>
    (set-goal gl-foe -1)
    (disable-self)
)

(defrule
    (strategic-number sn-target-player-number >= 1)
    (not (player-in-game target-player))
=>
    (set-strategic-number sn-target-player-number 0)
    (chat-to-all "Sic transit gloria. Who is next?")
)

(defrule
    (strategic-number sn-target-player-number < 1)
=>
    (up-find-player enemy find-closest gl-foe)
)

(defrule
    (strategic-number sn-target-player-number < 1)
    (up-compare-goal gl-foe >= 1)
=>
    (up-modify-sn sn-target-player-number g:= gl-foe)
    (up-modify-sn sn-focus-player-number g:= gl-foe)
)
```

---

### 846

> **They ask:** What is the exact form of `unit-type-count-total`?

**Vitruvius:** Three: `UnitId`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(unit-type-count-total villager < 20)
```

---

### 847

> **They ask:** How many things does `wood-amount` take, and in which order?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(wood-amount > 300)
```

---

### 848

> **They ask:** How do I get the position of my town into goals?

**Vitruvius:** `(up-get-point position-self gl-home-x)` writes x into that goal and y into the next one. Name the y goal too and keep it free. Both must lie at 41 or higher. Other places are position-center, -enemy, -target, -object and so on. If there is none, both are -1.

```per
(defconst gl-home-x 101)
(defconst gl-home-y 102)

(defrule
    (game-time > 5)
=>
    (up-get-point position-self gl-home-x)
    (up-chat-data-to-self "home x is %d" g: gl-home-x)
    (disable-self)
)
```

---

### 849

> **They ask:** How do I send villagers to stone only until the castle is paid?

**Vitruvius:** Raise `sn-stone-gatherer-percentage` while the stone is short and put it back to 0. Take the same share from another good, so that the sum stays 100.

```per
(defrule
    (current-age >= castle-age)
    (stone-amount < 650)
    (building-type-count-total castle < 1)
=>
    (set-strategic-number sn-stone-gatherer-percentage 20)
    (set-strategic-number sn-wood-gatherer-percentage 20)
)

(defrule
    (building-type-count-total castle >= 1)
=>
    (set-strategic-number sn-stone-gatherer-percentage 0)
    (set-strategic-number sn-wood-gatherer-percentage 40)
    (disable-self)
)
```

---

### 850

> **They ask:** My villagers cross the whole map for a few trees. How do I forbid that?

**Vitruvius:** Each kind of food and good has a longest distance from the drop-off place, and all are -1 at first: no limit. Good values are 30 for fish and hunt and 20 for the others. -2 forbids that kind of gathering altogether.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-maximum-wood-drop-distance 20)
    (set-strategic-number sn-maximum-food-drop-distance 20)
    (set-strategic-number sn-maximum-gold-drop-distance 20)
    (set-strategic-number sn-maximum-stone-drop-distance 20)
    (set-strategic-number sn-maximum-hunt-drop-distance 30)
    (set-strategic-number sn-maximum-fish-boat-drop-distance 30)
    (disable-self)
)
```

---

### 851

> **They ask:** I keep mixing up the parameters of `up-get-event`. Which come in which place?

**Vitruvius:** Three: `typeOp`, `EventId` and `Value`. It is an action and stands after `=>`. It writes into `Value`, so that must be the number or name of a goal. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-get-event c: 7 gl-called)
```

---

### 852

> **They ask:** What do the three goals hold after the first pass?
>
> ```per
> (defconst gl-round 101)
> (defconst gl-cut 102)
> (defconst gl-rest 103)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-round 9)
>     (set-goal gl-cut 9)
>     (set-goal gl-rest 9)
>     (up-modify-goal gl-round c:/ 4)
>     (up-modify-goal gl-cut c:z/ 4)
>     (up-modify-goal gl-rest c:mod 4)
>     (disable-self)
> )
> ```

**Vitruvius:** `gl-round` 2, `gl-cut` 2, `gl-rest` 1. 9 by 4 is 2.25; `/` rounds it to the nearest, `z/` cuts it off, and `mod` gives what is left.

---

### 853

> **They ask:** Food is 500 and wood is 500. Does this rule speak?
>
> ```per
> (defrule
>     (nand (food-amount > 200) (wood-amount > 200))
> =>
>     (chat-to-allies "Yes.")
> )
> ```

**Vitruvius:** No. The first fact is true, the second true, and `nand` is true unless both are.

---

### 854

> **They ask:** What is Elite Mangudai called in a .per file?

**Vitruvius:** The name is `ri-elite-mangudai` (technology 371, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-mangudai)
=>
    (research ri-elite-mangudai)
)
```

---

### 855

> **They ask:** How do I ask for my own population, all together?

**Vitruvius:** `(population >= 100)`. For another player there is `players-population`.

```per
(defrule
    (population >= 100)
    (current-age >= castle-age)
=>
    (set-strategic-number sn-percent-attack-soldiers 90)
    (disable-self)
)
```

---

### 856

> **They ask:** What is Bloodlines called in a .per file?

**Vitruvius:** The name is `ri-bloodlines` (technology 435, Stable, from the Feudal Age on).

```per
(defrule
    (can-research ri-bloodlines)
=>
    (research ri-bloodlines)
)
```

---

### 857

> **They ask:** My AI has 33 gatherers, `sn-gold-gatherer-percentage` is 15. How many go to gold?

**Vitruvius:** 5. The engine reckons (15 + 0) times 33 times 0.01, which is 4.95, adds a half and cuts off the rest.

---

### 858

> **They ask:** I want this to count up, but what does `gl-sum` hold after 4 passes?
>
> ```per
> (defconst gl-sum 101)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-sum 0)
> )
>
> (defrule
>     (true)
> =>
>     (up-modify-goal gl-sum c:+ 1)
> )
> ```

**Vitruvius:** 1, and it will never be more: the first rule has no `(disable-self)`, so it sets 0 anew in every pass. End it with `(disable-self)`, and after 4 passes you have 4.

---

### 859

> **They ask:** Nobody sets this goal before it is counted. What does it hold after 1 pass?
>
> ```per
> (defconst gl-raids 101)
>
> (defrule
>     (true)
> =>
>     (up-modify-goal gl-raids c:+ 1)
> )
> ```

**Vitruvius:** 0. Every goal begins at -1, not at 0, so 1 step lead to 0. Set it to 0 in a first rule with `(disable-self)`.

---

### 860

> **They ask:** What is Elite Longboat called in a .per file?

**Vitruvius:** The name is `ri-elite-longboat` (technology 372, Dock, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-longboat)
=>
    (research ri-elite-longboat)
)
```

---

### 861

> **They ask:** How do two AIs of a team share a number?

**Vitruvius:** `(set-shared-goal 1 5)` writes into one of 256 boxes that all AIs in the game can read and change, the enemy's too. Among allies `up-allied-goal` is safer.

```per
(defrule
    (current-age >= castle-age)
=>
    (set-shared-goal 1 1)
    (disable-self)
)
```

---

### 862

> **They ask:** What is the exact form of `up-buy-commodity`?

**Vitruvius:** Four: `typeOp`, `ResourceType`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-buy-commodity c: food c: 500)
```

---

### 863

> **They ask:** Can a shared goal take its value from my own goal?

**Vitruvius:** Yes: `(up-set-shared-goal c: 2 g: gl-mine)`.

```per
(defconst gl-mine 101)

(defrule
    (true)
=>
    (up-get-fact military-population 0 gl-mine)
    (up-set-shared-goal c: 2 g: gl-mine)
)
```

---

### 864

> **They ask:** Somebody told me to set sn-minimum-explore-group-size. Is that good advice?

**Vitruvius:** `sn-minimum-explore-group-size` stands in the old lists of strategic numbers, but it has no effect in DE. Each group of explorers has one man; you set how many groups:

```per
(defrule
    (true)
=>
    (set-strategic-number sn-number-explore-groups 2)
    (set-strategic-number sn-total-number-explorers 10)
    (disable-self)
)
```

---

### 865

> **They ask:** How does my AI know that the game began in the Castle Age?

**Vitruvius:** `(starting-age >= castle-age)`. Here `post-imperial-age` is a value of its own, which `current-age` never has.

```per
(defrule
    (starting-age >= castle-age)
=>
    (set-strategic-number sn-maximum-town-size 30)
    (disable-self)
)
```

---

### 866

> **They ask:** What is Elite Battle Elephant called in a .per file?

**Vitruvius:** The name is `ri-elite-battle-elephant` (technology 631, Stable, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-battle-elephant)
=>
    (research ri-elite-battle-elephant)
)
```

---

### 867

> **They ask:** chat-local or chat-to-all?

**Vitruvius:** `chat-to-all`. `chat-local` reaches everyone too, but in white instead of the AI's color.

```per
(defrule
    (game-time > 60)
=>
    (chat-local "The game has begun.")
    (disable-self)
)
```

---

### 868

> **They ask:** Why is (players-unit-type-count any-enemy cavalry-class > 5) never true?

**Vitruvius:** For enemies this fact knows units and lines but no classes. Write `(players-unit-type-count any-enemy knight-line > 5)`. It counts only what was seen.

```per
(defrule
    (players-unit-type-count any-enemy knight-line > 5)
    (can-train spearman-line)
    (unit-type-count-total spearman-line < 25)
=>
    (train spearman-line)
)
```

---

### 869

> **They ask:** Which word holds the whole line of the Conquistador in an AI script?

**Vitruvius:** Use the line, `conquistador-line`. In it: Conquistador (`conquistador`, 771), Elite Conquistador (`elite-conquistador`, 773). They come from: Castle.

```per
(defrule
    (can-train conquistador-line)
    (unit-type-count-total conquistador-line < 15)
=>
    (train conquistador-line)
)
```

---

### 870

> **They ask:** My AI should go up, but the word is refused.
>
> ```per
> (defrule
>     (can-research ri-feudal-age)
> =>
>     (research ri-feudal-age)
> )
> ```

**Vitruvius:** Ages carry no `ri-`; that is for technologies only.

```per
(defrule
    (can-research feudal-age)
=>
    (research feudal-age)
)
```

---

### 871

> **They ask:** How do I know that an archery range is free?

**Vitruvius:** `(up-train-site-ready c: archer)` asks by a unit it trains. Name the plain unit; a line such as `archer-line` can crash the game here.

```per
(defrule
    (up-train-site-ready c: archer)
    (can-train archer-line)
    (unit-type-count-total archer-line < 20)
=>
    (train archer-line)
)
```

---

### 872

> **They ask:** How many villagers really go to wood at 35 percent?

**Vitruvius:** (percent + modifier) times all gatherers, times 0.01, plus a half, and then cut off. With 23 gatherers and 35 percent that is 8.55, so 8.

---

### 873

> **They ask:** How do I return to the same unit in a later pass?

**Vitruvius:** Store its `object-data-id` in a goal once, and then `(up-set-target-by-id g: gl-who)`. If it is dead, the old target object stays, so compare the id afterwards.

```per
(defconst object-data-id 0)
(defconst object-data-hitpoints 10)
(defconst gl-who 101)

(defrule
    (game-time > 30)
=>
    (up-full-reset-search)
    (up-find-local c: scout-cavalry-line c: 1)
    (up-set-target-object search-local c: 0)
    (up-get-object-data object-data-id gl-who)
    (disable-self)
)

(defrule
    (up-compare-goal gl-who >= 0)
    (up-set-target-by-id g: gl-who)
    (up-object-data object-data-hitpoints < 15)
=>
    (up-full-reset-search)
    (up-add-object-by-id search-local g: gl-who)
    (up-garrison town-center c: scout-cavalry-line)
    (disable-self)
)
```

---

### 874

> **They ask:** What is Elite Ballista Elephant called in a .per file?

**Vitruvius:** The name is `ri-elite-ballista-elephant` (technology 615, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-ballista-elephant)
=>
    (research ri-elite-ballista-elephant)
)
```

---

### 875

> **They ask:** I keep mixing up the parameters of `idle-farm-count`. Which come in which place?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(idle-farm-count < 1)
```

---

### 876

> **They ask:** I keep mixing up the parameters of `up-pending-placement`. Which come in which place?

**Vitruvius:** Two: `typeOp` and `BuildingId`. It is a condition and stands before `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-pending-placement c: castle)
```

---

### 877

> **They ask:** What is the fact for a Regicide game?

**Vitruvius:** `(regicide-game)`. It takes nothing. Where whole blocks depend on it, use `#load-if-defined REGICIDE`.

```per
(defconst king 434)

(defrule
    (regicide-game)
    (town-under-attack)
    (building-type-count castle >= 1)
=>
    (up-garrison castle c: king)
)
```

---

### 878

> **They ask:** What is the exact form of `up-get-player-fact`?

**Vitruvius:** Four: `PlayerNumber`, `FactId`, `FactParameter` and `OutputGoalId`. It may stand on either side of `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. For example:

```per
(up-get-player-fact 2 population 0 gl-his)
```

---

### 879

> **They ask:** How do I ask whether player 2 has more than 5000 points?

**Vitruvius:** `(players-score 2 > 5000)`.

```per
(defrule
    (players-score any-enemy > 5000)
=>
    (chat-to-allies "One of them grows too great.")
    (disable-self)
)
```

---

### 880

> **They ask:** How does an AI script research Elite Composite Bowman?

**Vitruvius:** The name is `ri-elite-composite-bowman` (technology 918, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-composite-bowman)
=>
    (research ri-elite-composite-bowman)
)
```

---

### 881

> **They ask:** How does an AI script research Comitatenses?

**Vitruvius:** The name is `ri-comitatenses` (technology 884, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-comitatenses)
=>
    (research ri-comitatenses)
)
```

---

### 882

> **They ask:** How does an AI script research Banking?

**Vitruvius:** The name is `ri-banking` (technology 17, Market, from the Castle Age on).

```per
(defrule
    (can-research ri-banking)
=>
    (research ri-banking)
)
```

---

### 883

> **They ask:** How do I keep a band of men together for later orders?

**Vitruvius:** After a search, `(up-create-group 0 0 c: 1)` puts up to 40 of the local list into group 1. In DE keep both first values at 0. There are the groups 0 to 19.

```per
(defrule
    (unit-type-count knight-line >= 10)
    (up-group-size c: 1 < 1)
=>
    (up-full-reset-search)
    (up-find-local c: knight-line c: 10)
    (up-create-group 0 0 c: 1)
)
```

---

### 884

> **They ask:** How do I find out the range of a unit type, upgrades included?

**Vitruvius:** `(up-get-object-type-data c: archer object-data-range gl-reach)` reads a value of the type and not of one unit. It is heavy, so ask once in a while.

```per
(defconst object-data-range 12)
(defconst gl-reach 101)

(defrule
    (current-age >= castle-age)
=>
    (up-get-object-type-data c: crossbowman object-data-range gl-reach)
    (disable-self)
)
```

---

### 885

> **They ask:** How do I garrison only ten units with up-garrison?

**Vitruvius:** `sn-number-garrison-units` 10 is the most for each command; 0 means 40. `sn-maximum-garrison-fill` is the most for each building.

```per
(defrule
    (town-under-attack)
    (up-enemy-units-in-town > 5)
=>
    (set-strategic-number sn-number-garrison-units 10)
    (set-strategic-number sn-maximum-garrison-fill 5)
    (up-garrison town-center c: villager-class)
)
```

---

### 886

> **They ask:** How do I tell my AI whom to attack?

**Vitruvius:** `sn-target-player-number` holds the number of the player. At 0 the engine chooses. Never put in an ally or yourself.

```per
(defrule
    (player-in-game 2)
    (players-stance 2 enemy)
=>
    (set-strategic-number sn-target-player-number 2)
    (disable-self)
)
```

---

### 887

> **They ask:** Is skybox-clear-signal the right way to reset an AI signal in DE?

**Vitruvius:** It should clear the signal you name, but nobody has tested it in DE. The proven way is `up-set-signal` with the value 0.

```per
(defrule
    (event-detected trigger 8)
=>
    (acknowledge-event trigger 8)
    (up-set-signal c: 4 c: 0)
    (skybox-clear-signal 4)
)
```

---

### 888

> **They ask:** I keep mixing up the parameters of `fe-sub-game-type`. Which come in which place?

**Vitruvius:** Two: `compareOp` and `SubGameType`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(fe-sub-game-type == sub-game-type-sudden-death)
```

---

[Next page](ai_guide_v1_07.md)
