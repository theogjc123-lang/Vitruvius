# AI scripts: every command, the laws, mendings, and whole AIs, page 4 of 10

### 447

> **They ask:** Why are flags 1, 2, 4, 8 and not 1, 2, 3, 4?

**Vitruvius:** Each flag is one switch in the number, and only powers of two are a single switch. 3 would be the switches 1 and 2 together. As `defconst` the largest is 16384.

```per
(defconst gl-seen 101)
(defconst saw-horse 1)
(defconst saw-bows 2)
(defconst saw-rams 4)

(defrule
    (true)
=>
    (set-goal gl-seen 0)
    (disable-self)
)

(defrule
    (players-unit-type-count any-enemy battering-ram-line > 0)
=>
    (up-modify-flag gl-seen c:+ saw-rams)
    (disable-self)
)
```

---

### 448

> **They ask:** Write the AI rule that researches Sipahi.

**Vitruvius:** The name is `ri-sipahi` (technology 491, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-sipahi)
=>
    (research ri-sipahi)
)
```

---

### 449

> **They ask:** What is the exact form of `up-sell-commodity`?

**Vitruvius:** Four: `typeOp`, `ResourceType`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-sell-commodity c: wood g: gl-spare)
```

---

### 450

> **They ask:** My forward tower finds no room. Can the distance change by itself?

**Vitruvius:** Yes: `sn-placement-fail-delta` is added to the distance of `up-set-placement-data` at each failure. With -1 it comes nearer to home step by step.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-placement-fail-delta -1)
    (disable-self)
)
```

---

### 451

> **They ask:** I divide a negative goal and the result is off by one. Is that me?

**Vitruvius:** No, that is a fault of DE when a negative number is divided by a positive one. Reckon the difference the other way round, so that it is positive, or test the sign first.

---

### 452

> **They ask:** My AI has 23 gatherers, `sn-gold-gatherer-percentage` is 35. How many go to gold?

**Vitruvius:** 8. The engine reckons (35 + 0) times 23 times 0.01, which is 8.05, adds a half and cuts off the rest.

---

### 453

> **They ask:** What is Squires called in a .per file?

**Vitruvius:** The name is `ri-squires` (technology 215, Barracks, from the Castle Age on).

```per
(defrule
    (can-research ri-squires)
=>
    (research ri-squires)
)
```

---

### 454

> **They ask:** How many things does `up-retreat-to` take, and in which order?

**Vitruvius:** Three: `ObjectId`, `typeOp` and `UnitId`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-retreat-to castle c: archer-line)
```

---

### 455

> **They ask:** My scouts never return to places they have already seen. How do I make them look again?

**Vitruvius:** Keep `sn-blot-exploration-map` at 1: then known regions are explored again. `sn-blot-size` is how large an area is marked for it. 0 ends the second look.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-blot-exploration-map 1)
    (set-strategic-number sn-blot-size 15)
    (disable-self)
)
```

---

### 456

> **They ask:** How do I forbid mining gold for a while?

**Vitruvius:** `sn-maximum-gold-drop-distance` -2 stops it, and the percentage for gold should be 0 as well.

```per
(defrule
    (current-age == dark-age)
=>
    (set-strategic-number sn-maximum-gold-drop-distance -2)
    (set-strategic-number sn-gold-gatherer-percentage 0)
)

(defrule
    (current-age >= feudal-age)
=>
    (set-strategic-number sn-maximum-gold-drop-distance 20)
    (disable-self)
)
```

---

### 457

> **They ask:** What is the wish after this pass?
>
> ```per
> (defconst gl-wish 101)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-wish 4)
>     (up-modify-goal gl-wish c:max 10)
>     (up-modify-goal gl-wish c:min 60)
> )
> ```

**Vitruvius:** 10. `c:max 10` lets it be no less than 10, and `c:min 60` no more than 60; 4 is pushed back to the border.

---

### 458

> **They ask:** Can escrowed gold pay for a trebuchet?

**Vitruvius:** Yes, if you ask `can-train-with-escrow` and release the gold in the same rule, because `train` spends only what is free.

```per
(defrule
    (can-train-with-escrow trebuchet)
    (unit-type-count-total trebuchet < 3)
=>
    (release-escrow gold)
    (release-escrow wood)
    (train trebuchet)
)
```

---

### 459

> **They ask:** How do I find enemy objects with direct unit control?

**Vitruvius:** Set `sn-focus-player-number` to the player first, then `(up-find-remote c: villager-class c: 10)`. The list holds 40. An enemy's men are found only if they were in sight within the last 5 seconds; his buildings once they have been seen.

```per
(defrule
    (unit-type-count knight-line >= 4)
    (strategic-number sn-target-player-number >= 1)
=>
    (up-full-reset-search)
    (up-modify-sn sn-focus-player-number s:= sn-target-player-number)
    (up-find-local c: knight-line c: 10)
    (up-find-remote c: villager-class c: 10)
    (up-target-objects 0 action-default -1 -1)
)
```

---

### 460

> **They ask:** How does my AI train the Archer and count its upgrades too?

**Vitruvius:** Use the line, `archer-line`. In it: Archer (`archer`, 4), Crossbowman (`crossbowman`, 24), Arbalest (`arbalest`, 492). They come from: Archery Range.

```per
(defrule
    (can-train archer-line)
    (unit-type-count-total archer-line < 15)
=>
    (train archer-line)
)
```

---

### 461

> **They ask:** Food is 500 and wood is 500. Does this rule speak?
>
> ```per
> (defrule
>     (xor (food-amount > 200) (wood-amount > 200))
> =>
>     (chat-to-allies "Yes.")
> )
> ```

**Vitruvius:** No. The first fact is true, the second true, and `xor` is true only if exactly one is.

---

### 462

> **They ask:** What is the exact form of `up-compare-goal`?

**Vitruvius:** Three: `GoalId`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-compare-goal gl-mine g:> gl-his)
```

---

### 463

> **They ask:** I want to add to my goal.
>
> ```per
> (defconst gl-wave 101)
> (defrule
>     (current-age >= feudal-age)
> =>
>     (up-modify-goal gl-wave + 3)
>     (disable-self)
> )
> ```

**Vitruvius:** Arithmetic needs the letter of the kind: `c:+` for a plain number.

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

### 464

> **They ask:** Which AI commands can crash DE?

**Vitruvius:** Keep away from `up-can-search` and from very long jumps such as `(up-jump-rule 10000)`. Use with care: `up-guard-unit`, `generate-random-number` below 1, `up-get-player-fact` for a slot that is not in the game, and `up-train-site-ready` with a line in place of a unit.

---

### 465

> **They ask:** Write the AI rule that researches Elite Camel Archer.

**Vitruvius:** The name is `ri-elite-camel-archer` (technology 565, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-camel-archer)
=>
    (research ri-elite-camel-archer)
)
```

---

### 466

> **They ask:** How does an AI script research Redemption?

**Vitruvius:** The name is `ri-redemption` (technology 316, Monastery, from the Castle Age on).

```per
(defrule
    (can-research ri-redemption)
=>
    (research ri-redemption)
)
```

---

### 467

> **They ask:** I use (up-can-research 0 c: imperial-age) and it spends my escrow. Is that my fault?

**Vitruvius:** No, it is a known fault of DE: here 0 lets the escrow be used. Give it a goal that holds `without-escrow` instead.

```per
(defconst gl-free-only 101)

(defrule
    (true)
=>
    (set-goal gl-free-only without-escrow)
    (disable-self)
)

(defrule
    (up-can-research gl-free-only c: imperial-age)
=>
    (up-research gl-free-only c: imperial-age)
)
```

---

### 468

> **They ask:** What does clear-tribute-memory change?

**Vitruvius:** Only the count that `players-tribute-memory` reads, for one player and one good. The total in `players-tribute` stays.

```per
(defrule
    (players-tribute-memory any-ally food >= 100)
=>
    (clear-tribute-memory this-any-ally food)
    (chat-to-player this-any-ally "Your grain arrived. Gratias.")
)
```

---

### 469

> **They ask:** How do I look into a goal of my AI ally?

**Vitruvius:** `(up-allied-goal any-computer-ally gl-stage == 2)` reads his goal of the same number. So both scripts must mean the same by that number. It works for no human and no enemy.

```per
(defconst gl-stage 101)

(defrule
    (true)
=>
    (set-goal gl-stage 1)
    (disable-self)
)

(defrule
    (military-population > 25)
=>
    (set-goal gl-stage 2)
    (disable-self)
)

(defrule
    (goal gl-stage 2)
    (up-allied-goal any-computer-ally gl-stage == 2)
=>
    (attack-now)
    (disable-self)
)
```

---

### 470

> **They ask:** Which word holds the whole line of the Chu Ko Nu in an AI script?

**Vitruvius:** Use the line, `chu-ko-nu-line`. In it: Chu Ko Nu (`chu-ko-nu`, 73), Elite Chu Ko Nu (`elite-chu-ko-nu`, 559). They come from: Castle.

```per
(defrule
    (can-train chu-ko-nu-line)
    (unit-type-count-total chu-ko-nu-line < 15)
=>
    (train chu-ko-nu-line)
)
```

---

### 471

> **They ask:** Somebody told me to set sn-aggressiveness. Is that good advice?

**Vitruvius:** `sn-aggressiveness` stands in the old lists of strategic numbers, but it has no effect in DE. Aggression is made of rules and of this:

```per
(defrule
    (true)
=>
    (set-strategic-number sn-percent-attack-soldiers 100)
    (set-strategic-number sn-number-attack-groups 3)
    (disable-self)
)
```

---

### 472

> **They ask:** When must I enable walls in my AI?

**Vitruvius:** `(enable-wall-placement 1)`, or 2 for the outer ring, once at the very start. Only then does the game plan a ring, and it keeps other buildings a tile away from it.

```per
(defrule
    (true)
=>
    (enable-wall-placement 2)
    (disable-self)
)
```

---

### 473

> **They ask:** How does my AI build a siege workshop near the enemy?

**Vitruvius:** `(build-forward siege-workshop)`. It goes near the player in `sn-target-player-number`, out of sight of his buildings. A villager has to walk there, so ask whether the town is quiet.

```per
(defrule
    (can-build siege-workshop)
    (building-type-count-total siege-workshop < 1)
    (military-population >= 15)
    (not (town-under-attack))
=>
    (build-forward siege-workshop)
)
```

---

### 474

> **They ask:** What is Elite Coustillier called in a .per file?

**Vitruvius:** The name is `ri-elite-coustillier` (technology 751, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-coustillier)
=>
    (research ri-elite-coustillier)
)
```

---

### 475

> **They ask:** How do I dissolve the attack groups of my AI?

**Vitruvius:** `(up-disband-group-type group-type-land-attack)`, after you set `sn-number-attack-groups` to 0, or they form again.

```per
(defrule
    (town-under-attack)
    (attack-soldier-count > 10)
=>
    (set-strategic-number sn-number-attack-groups 0)
    (up-disband-group-type group-type-land-attack)
)
```

---

### 476

> **They ask:** How do I ask what 100 food cost right now?

**Vitruvius:** `(commodity-buying-price food < 120)` compares the gold you would pay for 100.

```per
(defrule
    (can-buy-commodity food)
    (commodity-buying-price food < 120)
    (gold-amount > 1000)
=>
    (buy-commodity food)
)
```

---

### 477

> **They ask:** Food is 500 and wood is 500. Does this rule speak?
>
> ```per
> (defrule
>     (xnor (food-amount > 200) (wood-amount > 200))
> =>
>     (chat-to-allies "Yes.")
> )
> ```

**Vitruvius:** Yes. The first fact is true, the second true, and `xnor` is true if both are alike.

---

### 478

> **They ask:** How many things does `up-filter-garrison` take, and in which order?

**Vitruvius:** Four: `typeOp`, `MinGarrison`, `typeOp` and `MaxGarrison`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-filter-garrison c: 1 c: -1)
```

---

### 479

> **They ask:** What is wrong with the text?
>
> ```per
> (defrule
>     (current-age >= feudal-age)
> =>
>     (chat-to-allies 'I have arrived.')
>     (disable-self)
> )
> ```

**Vitruvius:** A text stands in double quotes, not in single ones.

```per
(defrule
    (current-age >= feudal-age)
=>
    (chat-to-allies "I have arrived.")
    (disable-self)
)
```

---

### 480

> **They ask:** How many things does `up-player-distance` take, and in which order?

**Vitruvius:** Three: `PlayerNumber`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-player-distance any-enemy < 40)
```

---

### 481

> **They ask:** I set sn-maximum-explore-group-size in my AI and nothing changes. Why?

**Vitruvius:** `sn-maximum-explore-group-size` stands in the old lists of strategic numbers, but it has no effect in DE. Each group of explorers has one man; you set how many groups:

```per
(defrule
    (true)
=>
    (set-strategic-number sn-number-explore-groups 1)
    (set-strategic-number sn-total-number-explorers 10)
    (disable-self)
)
```

---

### 482

> **They ask:** My AI built its mill at the far end of the world. What limits it?

**Vitruvius:** `sn-mill-max-distance`, which is 100 at first. Set it to 25 or so.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-mill-max-distance 25)
    (disable-self)
)
```

---

### 483

> **They ask:** I keep mixing up the parameters of `commodity-selling-price`. Which come in which place?

**Vitruvius:** Three: `Commodity`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(commodity-selling-price wood >= 30)
```

---

### 484

> **They ask:** What does `gl-sum` hold after 9 passes?
>
> ```per
> (defconst gl-sum 101)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-sum 4)
>     (disable-self)
> )
>
> (defrule
>     (true)
> =>
>     (up-modify-goal gl-sum c:+ 4)
> )
> ```

**Vitruvius:** 40. The first rule works once and sets 4. The second works in every pass, also in the first: 9 times 4 is 36, and 4 makes 40.

---

### 485

> **They ask:** Which files does a custom AI need in DE?

**Vitruvius:** Two with the same name: `Name.per` with the rules and an empty `Name.ai` beside it. The game lists the `.ai` files. Both lie in the ai folder, `resources/_common/ai` in a mod.

---

### 486

> **They ask:** The game says there is an error in this rule.
>
> ```per
> (defrule
>     (can-train spearman-line)
>     (unit-type-count-total spearman-line < 15)
>     (train spearman-line)
> )
> ```

**Vitruvius:** The arrow `=>` between conditions and actions is missing.

```per
(defrule
    (can-train spearman-line)
    (unit-type-count-total spearman-line < 15)
=>
    (train spearman-line)
)
```

---

### 487

> **They ask:** How many things does `set-escrow-percentage` take, and in which order?

**Vitruvius:** Two: `Resource` and `Value`. It is an action and stands after `=>`. For example:

```per
(set-escrow-percentage food 50)
```

---

### 488

> **They ask:** How do I build a new farm only if all farms are in use?

**Vitruvius:** `(idle-farm-count < 1)`: that is the number of farms without a farmer. On maps with rice farms the number can go below 0, so always set a limit to the farms as well.

```per
(defrule
    (can-build farm)
    (idle-farm-count < 1)
    (building-type-count-total farm < 24)
=>
    (build farm)
)
```

---

### 489

> **They ask:** I keep mixing up the parameters of `acknowledge-taunt`. Which come in which place?

**Vitruvius:** Two: `PlayerNumber` and `TauntId`. It is an action and stands after `=>`. For example:

```per
(acknowledge-taunt this-any-ally 3)
```

---

### 490

> **They ask:** How do I write a factor of 1.5 in an AI effect, when there are only whole numbers?

**Vitruvius:** With `fe-cc-effect-percent`, which divides by 100: 150 means 1.5. Here the spearman's hit points are multiplied by it.

```per
(defrule
    (true)
=>
    (fe-cc-effect-percent effect-mul-attribute spearman 0 150)
    (disable-self)
)
```

---

### 491

> **They ask:** I keep mixing up the parameters of `players-military-population`. Which come in which place?

**Vitruvius:** Three: `PlayerNumber`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(players-military-population target-player > 0)
```

---

### 492

> **They ask:** Where may this-any-enemy stand?

**Vitruvius:** Only after `=>`, and only if the same rule has `any-enemy` among its conditions. In another rule it means nothing.

```per
(defrule
    (players-current-age any-enemy >= castle-age)
=>
    (chat-to-player this-any-enemy "A castle of your own? I shall visit it.")
    (disable-self)
)
```

---

### 493

> **They ask:** What is Kamandaran called in a .per file?

**Vitruvius:** The name is `ri-kamandaran` (technology 488, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-kamandaran)
=>
    (research ri-kamandaran)
)
```

---

### 494

> **They ask:** How many things does `up-reset-target-priorities` take, and in which order?

**Vitruvius:** Two: `PriorityType` and `Option`. It is an action and stands after `=>`. For example:

```per
(up-reset-target-priorities priority-offense 1)
```

---

### 495

> **They ask:** What is map-type on my own random map?

**Vitruvius:** `(map-type black-forest)`. Your own map counts as `custom_map`, with an underscore, unless its script says another type with `ai_info_map_type`.

```per
(defrule
    (map-type black-forest)
    (can-build siege-workshop)
    (building-type-count-total siege-workshop < 3)
=>
    (build siege-workshop)
)
```

---

### 496

> **They ask:** What is wrong with the text?
>
> ```per
> (defrule
>     (current-age >= castle-age)
> =>
>     (chat-to-allies 'I have arrived.')
>     (disable-self)
> )
> ```

**Vitruvius:** A text stands in double quotes, not in single ones.

```per
(defrule
    (current-age >= castle-age)
=>
    (chat-to-allies "I have arrived.")
    (disable-self)
)
```

---

### 497

> **They ask:** What is the exact form of `gold-amount`?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(gold-amount >= 500)
```

---

### 498

> **They ask:** How do I split my AI over several files?

**Vitruvius:** `(load "MyAI/army")`: folder and name, seen from the game's ai folder, without the ending `.per`. It stands between rules and never inside one, and it happens once, when the game starts. Files may load files up to 10 deep.

```per
(load "MyAI/names")
(load "MyAI/economy")
```

---

### 499

> **They ask:** What is Dry Dock called in a .per file?

**Vitruvius:** The name is `ri-dry-dock` (technology 375, University, from the Imperial Age on).

```per
(defrule
    (can-research ri-dry-dock)
=>
    (research ri-dry-dock)
)
```

---

### 500

> **They ask:** I keep mixing up the parameters of `up-projectile-detected`. Which come in which place?

**Vitruvius:** Three: `ProjectileType`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-projectile-detected projectile-castle < 2000)
```

---

### 501

> **They ask:** I keep mixing up the parameters of `up-reset-search`. Which come in which place?

**Vitruvius:** Four: `LocalIndex`, `LocalList`, `RemoteIndex` and `RemoteList`. It is an action and stands after `=>`. For example:

```per
(up-reset-search 0 0 1 1)
```

---

### 502

> **They ask:** How does an AI script research Elite Plumed Archer?

**Vitruvius:** The name is `ri-elite-plumed-archer` (technology 27, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-plumed-archer)
=>
    (research ri-elite-plumed-archer)
)
```

---

### 503

> **They ask:** Do fishing ships count as warboats?

**Vitruvius:** No. `warboat-count` counts only ships that can attack; fishing ships, transports and trade cogs are left out.

```per
(defrule
    (warboat-count < 8)
    (can-train galley-line)
=>
    (train galley-line)
)
```

---

### 504

> **They ask:** How do I print messages for testing that my opponents do not see?

**Vitruvius:** `(chat-local-to-self "...")`. You see it only when you sit in the AI's own place, so it is made for testing.

```per
(defrule
    (can-build barracks)
    (building-type-count-total barracks < 1)
=>
    (chat-local-to-self "barracks ordered")
    (build barracks)
)
```

---

### 505

> **They ask:** Can I write it like this?
>
> ```per
> (defrule
>     (true)
> =>
>     (set-strategic-number sn-cap-civilian-builders = 200)
>     (disable-self)
> )
> ```

**Vitruvius:** `set-strategic-number` takes the name and the value, with no sign between them.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-cap-civilian-builders 200)
    (disable-self)
)
```

---

### 506

> **They ask:** How do I attack again and again without calling attack-now?

**Vitruvius:** With attack groups: `sn-number-attack-groups` is how many there should be, and the next two are how large they are. As long as the number is above 0, new ones form.

```per
(defrule
    (current-age >= castle-age)
=>
    (set-strategic-number sn-number-attack-groups 3)
    (set-strategic-number sn-minimum-attack-group-size 5)
    (set-strategic-number sn-maximum-attack-group-size 10)
    (set-strategic-number sn-scale-minimum-attack-group-size 0)
    (disable-self)
)
```

---

### 507

> **They ask:** How do I send 200 gold to an ally?

**Vitruvius:** `(tribute-to-player any-ally gold 200)`, with a market. The fee is taken from the sum. If you have less, what there is gets sent.

```per
(defrule
    (building-type-count market >= 1)
    (gold-amount > 2000)
    (taunt-detected any-ally 5)
=>
    (acknowledge-taunt this-any-ally 5)
    (tribute-to-player this-any-ally gold 200)
)
```

---

### 508

> **They ask:** Where do my idle soldiers wait, and can I gather them at home?

**Vitruvius:** `sn-gather-defense-units` 1 gathers them more or less at the town center.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-gather-defense-units 1)
    (set-strategic-number sn-task-ungrouped-soldiers 0)
    (disable-self)
)
```

---

### 509

> **They ask:** What is the exact form of `random-number`?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(random-number == 4)
```

---

### 510

> **They ask:** How many things does `game-type` take, and in which order?

**Vitruvius:** Two: `compareOp` and `GameType`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(game-type == king-of-the-hill)
```

---

### 511

> **They ask:** Write the AI rule that researches Architecture.

**Vitruvius:** The name is `ri-architecture` (technology 51, University, from the Imperial Age on).

```per
(defrule
    (can-research ri-architecture)
=>
    (research ri-architecture)
)
```

---

### 512

> **They ask:** After I place a lumber camp my AI thinks at once that the wood is near. Can it wait until the camp stands?

**Vitruvius:** `sn-defer-dropsite-update` 1 changes `dropsite-min-distance` only when the building is finished. Then hold back a second camp with `up-pending-objects`.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-defer-dropsite-update 1)
    (disable-self)
)

(defrule
    (can-build lumber-camp)
    (dropsite-min-distance wood > 3)
    (dropsite-min-distance wood < 255)
    (up-pending-objects c: lumber-camp < 1)
=>
    (build lumber-camp)
)
```

---

### 513

> **They ask:** How do I see whether my town-size attack is really fighting?

**Vitruvius:** `(up-defender-count > 5)` counts the units that are engaged in the defence system. If it stays near 0 while enemies are in reach of the town size, the target cannot be reached.

```per
(defrule
    (up-enemy-buildings-in-town > 0)
    (up-defender-count < 2)
    (strategic-number sn-maximum-town-size > 100)
=>
    (set-strategic-number sn-maximum-town-size 26)
)
```

---

### 514

> **They ask:** How does my AI train the Leitis and count its upgrades too?

**Vitruvius:** Use the line, `leitis-line`. In it: Leitis (`leitis`, 1234), Elite Leitis (`elite-leitis`, 1236). They come from: Castle.

```per
(defrule
    (can-train leitis-line)
    (unit-type-count-total leitis-line < 15)
=>
    (train leitis-line)
)
```

---

### 515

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
>     (set-goal gl-round 7)
>     (set-goal gl-cut 7)
>     (set-goal gl-rest 7)
>     (up-modify-goal gl-round c:/ 2)
>     (up-modify-goal gl-cut c:z/ 2)
>     (up-modify-goal gl-rest c:mod 2)
>     (disable-self)
> )
> ```

**Vitruvius:** `gl-round` 4, `gl-cut` 3, `gl-rest` 1. 7 by 2 is 3.5; `/` rounds it to the nearest, `z/` cuts it off, and `mod` gives what is left.

---

### 516

> **They ask:** Write the AI rule that researches Cavalier.

**Vitruvius:** The name is `ri-cavalier` (technology 209, Stable, from the Imperial Age on).

```per
(defrule
    (can-research ri-cavalier)
=>
    (research ri-cavalier)
)
```

---

### 517

> **They ask:** What is Houfnice called in a .per file?

**Vitruvius:** The name is `ri-houfnice` (technology 787, Siege Workshop, from the Imperial Age on).

```per
(defrule
    (can-research ri-houfnice)
=>
    (research ri-houfnice)
)
```

---

### 518

> **They ask:** How do I check whether my civilization has camels?

**Vitruvius:** `(unit-available camel-line)` is true when civilization and age allow it, whether or not you can pay. Before the needed age it is false for everyone.

```per
(defrule
    (current-age >= castle-age)
    (unit-available camel-line)
    (can-train camel-line)
    (unit-type-count-total camel-line < 10)
=>
    (train camel-line)
)
```

---

### 519

> **They ask:** How many things does `up-set-shared-goal` take, and in which order?

**Vitruvius:** Four: `typeOp`, `SharedGoalId`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-set-shared-goal c: 2 g: gl-mine)
```

---

### 520

> **They ask:** I keep mixing up the parameters of `up-delete-distant-farms`. Which come in which place?

**Vitruvius:** Two: `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-delete-distant-farms c: 8)
```

---

### 521

> **They ask:** How do I find out how much gold player 1 has sent in the whole game?

**Vitruvius:** `(players-tribute 1 gold >= 500)`: all his tribute of that kind since the start.

```per
(defrule
    (players-tribute 1 gold >= 500)
=>
    (set-stance 1 ally)
    (chat-to-player 1 "You have bought my friendship.")
    (disable-self)
)
```

---

### 522

> **They ask:** How do I print a goal and a text in the same message?

**Vitruvius:** `up-chat-data-to-all` with `%d` for the number. One message takes one value. For a name use `%s` with `c: 7031232`, after an `up-store-...` command.

```per
(defconst gl-hands 101)

(defrule
    (game-time > 600)
=>
    (up-get-fact unit-type-count villager gl-hands)
    (up-chat-data-to-all "After ten minutes I have %d villagers." g: gl-hands)
    (disable-self)
)
```

---

### 523

> **They ask:** How do I test whether one certain tile is free for a tower?

**Vitruvius:** `(up-can-build-line 0 gl-spot-x c: watch-tower)`. Know a fault of DE: here the first value is read as it stands, and 0 lets escrowed resources count.

```per
(defconst gl-spot-x 105)
(defconst gl-spot-y 106)

(defrule
    (true)
=>
    (up-get-point position-self gl-spot-x)
    (up-modify-goal gl-spot-x c:+ 9)
    (up-bound-point gl-spot-x gl-spot-x)
    (disable-self)
)

(defrule
    (up-can-build-line 0 gl-spot-x c: watch-tower)
    (building-type-count-total watch-tower < 1)
=>
    (up-build-line gl-spot-x gl-spot-x c: watch-tower)
)
```

---

### 524

> **They ask:** How does an AI script research Stone Mining?

**Vitruvius:** The name is `ri-stone-mining` (technology 278, Mining Camp, from the Feudal Age on).

```per
(defrule
    (can-research ri-stone-mining)
=>
    (research ri-stone-mining)
)
```

---

### 525

> **They ask:** What is the exact form of `unit-count`?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(unit-count > 100)
```

---

### 526

> **They ask:** How does my AI train the Janissary and count its upgrades too?

**Vitruvius:** Use the line, `janissary-line`. In it: Janissary (`janissary`, 46), Elite Janissary (`elite-janissary`, 557). They come from: Castle.

```per
(defrule
    (can-train janissary-line)
    (unit-type-count-total janissary-line < 15)
=>
    (train janissary-line)
)
```

---

### 527

> **They ask:** How do I store the id of the enemy my knight is fighting?

**Vitruvius:** With the knight as the target object: `(up-get-object-target-data object-data-id gl-prey)`.

```per
(defconst object-data-id 0)
(defconst gl-prey 101)

(defrule
    (attack-soldier-count > 0)
    (unit-type-count knight-line >= 1)
=>
    (up-full-reset-search)
    (up-find-local c: knight-line c: 1)
    (up-set-target-object search-local c: 0)
    (up-get-object-target-data object-data-id gl-prey)
)
```

---

### 528

> **They ask:** Food is 50 and wood is 50. Does this rule speak?
>
> ```per
> (defrule
>     (nor (food-amount > 200) (wood-amount > 200))
> =>
>     (chat-to-allies "Yes.")
> )
> ```

**Vitruvius:** Yes. The first fact is false, the second false, and `nor` is true only if neither is.

---

### 529

> **They ask:** My AI should go up, but the word is refused.
>
> ```per
> (defrule
>     (can-research ri-imperial-age)
> =>
>     (research ri-imperial-age)
> )
> ```

**Vitruvius:** Ages carry no `ri-`; that is for technologies only.

```per
(defrule
    (can-research imperial-age)
=>
    (research imperial-age)
)
```

---

### 530

> **They ask:** Why does my AI always attack the strongest enemy?

**Vitruvius:** Because `sn-attack-winning-player` is 1 and no target is set. Turn it to 0, or name a target with `sn-target-player-number`.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-attack-winning-player 0)
    (disable-self)
)
```

---

### 531

> **They ask:** I keep mixing up the parameters of `up-enemy-units-in-town`. Which come in which place?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-enemy-units-in-town > 5)
```

---

### 532

> **They ask:** I wrote this the way I know from other languages. Mend it.
>
> ```per
> if (can-train(camel-line) && unit-type-count-total(camel-line) < 12) {
>     train(camel-line);
> }
> ```

**Vitruvius:** This language has no `if`, no braces and no `&&`. The conditions stand before `=>`, each in its own brackets, and they are joined by themselves.

```per
(defrule
    (can-train camel-line)
    (unit-type-count-total camel-line < 12)
=>
    (train camel-line)
)
```

---

### 533

> **They ask:** I saved food in escrow for the next age, but can-research feudal-age stays false.

**Vitruvius:** It looks at free resources only. Ask `can-research-with-escrow` and release the food in the same rule.

```per
(defrule
    (can-research-with-escrow feudal-age)
=>
    (release-escrow food)
    (research feudal-age)
)
```

---

### 534

> **They ask:** sn-enable-boar-hunting 1 is set, and still nobody lures a boar.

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

### 535

> **They ask:** How do I shorten the time my scout spends around my own town?

**Vitruvius:** `sn-home-exploration-time` is the most seconds given to the home region, 300 at first.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-home-exploration-time 120)
    (disable-self)
)
```

---

### 536

> **They ask:** How many things does `up-setup-cost-data` take, and in which order?

**Vitruvius:** Two: `Option` and `GoalId`. It is an action and stands after `=>`. It writes into `GoalId`, so that must be the number or name of a goal. For example:

```per
(up-setup-cost-data 1 gl-cost-food)
```

---

### 537

> **They ask:** How do I make one part of my AI load only on islands?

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

### 538

> **They ask:** How many things does `enable-timer` take, and in which order?

**Vitruvius:** Two: `TimerId` and `Value`. It is an action and stands after `=>`. For example:

```per
(enable-timer t-wave 120)
```

---

### 539

> **They ask:** What is the EscrowGoalId in up-can-train and its kin?

**Vitruvius:** The number of a goal that holds `with-escrow` or `without-escrow`, or 0 for "without". You cannot write the two words there. In DE take care with technologies: for `up-can-research` and `up-research` 0 does spend the escrow.

```per
(defconst gl-all-of-it 101)

(defrule
    (true)
=>
    (set-goal gl-all-of-it with-escrow)
    (disable-self)
)

(defrule
    (up-can-train gl-all-of-it c: trebuchet)
    (unit-type-count-total trebuchet < 2)
=>
    (up-train gl-all-of-it c: trebuchet)
)
```

---

### 540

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
>     (up-compare-goal gl-turn < 10)
> =>
>     (up-modify-goal gl-turn c:+ 1)
>     (up-modify-goal gl-sum g:+ gl-turn)
>     (up-jump-rule -1)
> )
> ```

**Vitruvius:** 55. `(up-jump-rule -1)` comes back to the same rule, which works 10 times while `gl-turn` climbs to 10: 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 + 10.

---

### 541

> **They ask:** Can I write 0.5 in an AI script?

**Vitruvius:** No, there are whole numbers only. Reckon in percent: `c:%* 50` takes half.

```per
(defconst gl-half 101)

(defrule
    (true)
=>
    (up-get-fact food-amount 0 gl-half)
    (up-modify-goal gl-half c:%* 50)
)
```

---

### 542

> **They ask:** How do I ask whether the game started with high resources?

**Vitruvius:** `(starting-resources >= high-resources)`. The steps are low, medium, high and, in DE, ultra-high, infinite and random, each with `-resources` behind it.

```per
(defrule
    (starting-resources >= high-resources)
    (can-build barracks)
    (building-type-count-total barracks < 2)
=>
    (build barracks)
)
```

---

### 543

> **They ask:** Write the AI rule that researches Elite Steppe Lancer.

**Vitruvius:** The name is `ri-elite-steppe-lancer` (technology 715, Stable, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-steppe-lancer)
=>
    (research ri-elite-steppe-lancer)
)
```

---

### 544

> **They ask:** How does my AI train the Genoese Crossbowman and count its upgrades too?

**Vitruvius:** Use the line, `genoese-crossbowman-line`. In it: Genoese Crossbowman (`genoese-crossbowman`, 866), Elite Genoese Crossbowman (`elite-genoese-crossbowman`, 868). They come from: Castle.

```per
(defrule
    (can-train genoese-crossbowman-line)
    (unit-type-count-total genoese-crossbowman-line < 15)
=>
    (train genoese-crossbowman-line)
)
```

---

### 545

> **They ask:** Write the AI rule that researches Light Cavalry.

**Vitruvius:** The name is `ri-light-cavalry` (technology 254, Stable, from the Castle Age on).

```per
(defrule
    (can-research ri-light-cavalry)
=>
    (research ri-light-cavalry)
)
```

---

### 546

> **They ask:** How do I build a stone wall around the town with an AI?

**Vitruvius:** First `(enable-wall-placement 1)` once at the start of the game, then `build-wall` with the perimeter and the kind of wall. Perimeter 1 lies about 10 to 20 tiles from the town center, perimeter 2 about 18 to 30.

```per
(defrule
    (true)
=>
    (enable-wall-placement 1)
    (disable-self)
)

(defrule
    (can-build-wall 1 stone-wall)
    (current-age >= feudal-age)
    (stone-amount > 300)
=>
    (build-wall 1 stone-wall)
)
```

---

### 547

> **They ask:** (research castle) does not work.

**Vitruvius:** `castle` is the building. The age is `castle-age`: `(research castle-age)`, with `can-research` before it.

```per
(defrule
    (can-research castle-age)
    (unit-type-count villager >= 30)
=>
    (research castle-age)
)
```

---

### 548

> **They ask:** What is the up- version of can-build, and why would I use it?

**Vitruvius:** `(up-can-build 0 c: market)`. The building may come from a goal, with `g:`, and the first value says by a goal whether escrow counts; 0 means it does not.

```per
(defrule
    (up-can-build 0 c: market)
    (building-type-count-total market < 1)
=>
    (up-build place-normal 0 c: market)
)
```

---

### 549

> **They ask:** How do I set a variable in a .per file?

**Vitruvius:** `(set-goal gl-wave 3)` stores one plain number. It cannot reckon; to count up write `(up-modify-goal gl-wave c:+ 1)`.

```per
(defconst gl-wave 101)

(defrule
    (true)
=>
    (set-goal gl-wave 0)
    (disable-self)
)
```

---

### 550

> **They ask:** What does sn-maximum-town-size do besides building?

**Vitruvius:** It is the circle around the town center in which the AI builds, and also the one it defends. Small at the start, perhaps 16, and larger as the town fills. Raised to 255, it turns the whole army on enemies anywhere: that is the town-size attack.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-maximum-town-size 16)
    (disable-self)
)

(defrule
    (current-age >= feudal-age)
=>
    (set-strategic-number sn-maximum-town-size 22)
    (disable-self)
)

(defrule
    (current-age >= castle-age)
=>
    (set-strategic-number sn-maximum-town-size 28)
    (disable-self)
)
```

---

### 551

> **They ask:** What is the exact form of `up-request-hunters`?

**Vitruvius:** Two: `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-request-hunters c: 4)
```

---

### 552

> **They ask:** How many things does `players-population` take, and in which order?

**Vitruvius:** Three: `PlayerNumber`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(players-population target-player < 20)
```

---

### 553

> **They ask:** The word for the escrow is refused.
>
> ```per
> (defrule
>     (up-can-train without-escrow c: cavalry-archer-line)
>     (unit-type-count-total cavalry-archer-line < 5)
> =>
>     (up-train without-escrow c: cavalry-archer-line)
> )
> ```

**Vitruvius:** The first place wants the number of a goal. Store `without-escrow` in a goal and name that goal.

```per
(defconst gl-pay 101)

(defrule
    (true)
=>
    (set-goal gl-pay without-escrow)
    (disable-self)
)

(defrule
    (up-can-train gl-pay c: cavalry-archer-line)
    (unit-type-count-total cavalry-archer-line < 5)
=>
    (up-train gl-pay c: cavalry-archer-line)
)
```

---

### 554

> **They ask:** It is the Imperial Age. Which messages appear in this pass?
>
> ```per
> (defrule
>     (current-age < castle-age)
> =>
>     (up-jump-rule 2)
> )
>
> (defrule
>     (true)
> =>
>     (chat-to-allies "one")
> )
>
> (defrule
>     (true)
> =>
>     (chat-to-allies "two")
> )
>
> (defrule
>     (true)
> =>
>     (chat-to-allies "three")
> )
> ```

**Vitruvius:** "one", "two" and "three". The condition of the jump does not hold, so nothing is passed over.

---

### 555

> **They ask:** The word for the escrow is refused.
>
> ```per
> (defrule
>     (up-can-train with-escrow c: knight-line)
>     (unit-type-count-total knight-line < 5)
> =>
>     (up-train with-escrow c: knight-line)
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
    (up-can-train gl-pay c: knight-line)
    (unit-type-count-total knight-line < 5)
=>
    (up-train gl-pay c: knight-line)
)
```

---

### 556

> **They ask:** What is the exact form of `up-tribute-to-player`?

**Vitruvius:** Four: `PlayerNumber`, `ResourceType`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-tribute-to-player this-any-ally amount-food g: gl-gift)
```

---

### 557

> **They ask:** How does an AI script research Kasbah?

**Vitruvius:** The name is `ri-kasbah` (technology 578, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-kasbah)
=>
    (research ri-kasbah)
)
```

---

### 558

> **They ask:** Food is 100, wood is 100. Which plan stands at the end of the pass?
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

**Vitruvius:** 1. The rules are read from top to bottom, and the last one whose condition holds has the last word: neither store is above 800, so the first rule is never overruled.

---

### 559

> **They ask:** This number is unknown to the game.
>
> ```per
> (defrule
>     (true)
> =>
>     (set-strategic-number sn-max-builders 200)
>     (disable-self)
> )
> ```

**Vitruvius:** There is no `sn-max-builders`. The one you mean is `sn-cap-civilian-builders`.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-cap-civilian-builders 200)
    (disable-self)
)
```

---

### 560

> **They ask:** What is Elite Mameluke called in a .per file?

**Vitruvius:** The name is `ri-elite-mameluke` (technology 368, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-mameluke)
=>
    (research ri-elite-mameluke)
)
```

---

### 561

> **They ask:** Which word holds the whole line of the Skirmisher in an AI script?

**Vitruvius:** Use the line, `skirmisher-line`. In it: Skirmisher (`skirmisher`, 7), Elite Skirmisher (`elite-skirmisher`, 6), Imperial Skirmisher (`imperial-skirmisher`, 1155). They come from: Archery Range.

```per
(defrule
    (can-train skirmisher-line)
    (unit-type-count-total skirmisher-line < 15)
=>
    (train skirmisher-line)
)
```

---

### 562

> **They ask:** How do I make sure the AI does not begin a wall it cannot finish?

**Vitruvius:** `can-afford-complete-wall` asks for the stone of the whole ring. It does not look whether the ground is explored.

```per
(defrule
    (true)
=>
    (enable-wall-placement 2)
    (disable-self)
)

(defrule
    (can-afford-complete-wall 2 stone-wall)
    (can-build-wall 2 stone-wall)
=>
    (build-wall 2 stone-wall)
)
```

---

### 563

> **They ask:** What is the exact form of `up-timer-status`?

**Vitruvius:** Three: `TimerId`, `compareOp` and `TimerState`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-timer-status t-wave == timer-disabled)
```

---

### 564

> **They ask:** How do I get a point to the side of my town, as seen from the enemy?

**Vitruvius:** `(up-cross-tiles gl-spot-x gl-foe-x c: 15)` moves the first point 15 tiles sideways, square to the line toward the second. A negative number goes to the other side.

```per
(defconst gl-spot-x 101)
(defconst gl-spot-y 102)
(defconst gl-foe-x 103)
(defconst gl-foe-y 104)

(defrule
    (true)
=>
    (up-get-point position-self gl-spot-x)
    (up-get-point position-center gl-foe-x)
    (up-cross-tiles gl-spot-x gl-foe-x c: 15)
    (up-bound-point gl-spot-x gl-spot-x)
    (disable-self)
)
```

---

### 565

> **They ask:** Write the AI rule that researches Marauders.

**Vitruvius:** The name is `ri-marauders` (technology 483, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-marauders)
=>
    (research ri-marauders)
)
```

---

### 566

> **They ask:** How many villagers help when a wolf attacks one?

**Vitruvius:** `sn-maximum-gaia-attack-response`, 3 at first.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-maximum-gaia-attack-response 4)
    (disable-self)
)
```

---

### 567

> **They ask:** Each pass my AI changes its strategy at random. How do I fix the choice?

**Vitruvius:** Roll once and store the result in a goal; the rules then look at the goal and never at the die.

```per
(defconst gl-way 101)

(defrule
    (game-time > 10)
=>
    (generate-random-number 2)
    (up-get-fact random-number 0 gl-way)
    (disable-self)
)

(defrule
    (goal gl-way 1)
    (can-train archer-line)
    (unit-type-count-total archer-line < 20)
=>
    (train archer-line)
)

(defrule
    (goal gl-way 2)
    (can-train scout-cavalry-line)
    (unit-type-count-total scout-cavalry-line < 15)
=>
    (train scout-cavalry-line)
)
```

---

### 568

> **They ask:** How do I save for the Castle Age without escrow?

**Vitruvius:** Keep a goal that says "I am saving", and let the rules for soldiers ask for its absence.

```per
(defconst gl-saving 101)

(defrule
    (true)
=>
    (set-goal gl-saving 0)
)

(defrule
    (current-age == feudal-age)
    (unit-type-count villager >= 28)
=>
    (set-goal gl-saving 1)
)

(defrule
    (can-research castle-age)
    (goal gl-saving 1)
=>
    (research castle-age)
)

(defrule
    (can-train archer-line)
    (goal gl-saving 0)
    (unit-type-count-total archer-line < 20)
=>
    (train archer-line)
)
```

---

### 569

> **They ask:** I keep mixing up the parameters of `strategic-number`. Which come in which place?

**Vitruvius:** Three: `SnId`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(strategic-number sn-maximum-town-size < 30)
```

---

### 570

> **They ask:** I keep mixing up the parameters of `up-get-object-data`. Which come in which place?

**Vitruvius:** Two: `ObjectData` and `OutputGoalId`. It may stand on either side of `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. For example:

```per
(up-get-object-data object-data-point-x gl-it-x)
```

---

### 571

> **They ask:** How does my AI find out at the start whether the map has fish?

**Vitruvius:** `(cc-players-unit-type-count 0 ocean-fish-class > 0)`. Player 0 is Gaia, and counting Gaia's things this way is accepted as fair.

```per
(defrule
    (cc-players-unit-type-count 0 ocean-fish-class > 0)
=>
    (set-goal 101 1)
    (disable-self)
)

(defrule
    (goal 101 1)
    (can-build dock)
    (building-type-count-total dock < 1)
=>
    (build dock)
)
```

---

### 572

> **They ask:** What is Mahayana called in a .per file?

**Vitruvius:** The name is `ri-mahayana` (technology 834, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-mahayana)
=>
    (research ri-mahayana)
)
```

---

### 573

> **They ask:** How many things does `wall-completed-percentage` take, and in which order?

**Vitruvius:** Three: `Perimeter`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(wall-completed-percentage 1 < 100)
```

---

### 574

> **They ask:** How does an AI script research Warwolf?

**Vitruvius:** The name is `ri-warwolf` (technology 461, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-warwolf)
=>
    (research ri-warwolf)
)
```

---

### 575

> **They ask:** What is Hand Cart called in a .per file?

**Vitruvius:** The name is `ri-hand-cart` (technology 249, Town Center, from the Castle Age on).

```per
(defrule
    (can-research ri-hand-cart)
=>
    (research ri-hand-cart)
)
```

---

### 576

> **They ask:** How do I make an AI rule run only once?

**Vitruvius:** End it with `(disable-self)`. The other actions of the rule still happen this once. It can never be woken again, so if you will need the rule later, guard it with a goal instead.

```per
(defrule
    (current-age >= feudal-age)
=>
    (chat-to-allies "I have reached the Feudal Age.")
    (disable-self)
)
```

---

### 577

> **They ask:** What is Thalassocracy called in a .per file?

**Vitruvius:** The name is `ri-thalassocracy` (technology 624, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-thalassocracy)
=>
    (research ri-thalassocracy)
)
```

---

### 578

> **They ask:** How does my AI buy food at the market?

**Vitruvius:** `(buy-commodity food)` buys 100 food for gold. Ask `can-buy-commodity` first, and put a limit on the price, or the rule will spend all your gold.

```per
(defrule
    (can-buy-commodity food)
    (food-amount < 200)
    (gold-amount > 800)
    (commodity-buying-price food < 150)
=>
    (buy-commodity food)
)
```

---

### 579

> **They ask:** What do `gl-part` and `gl-share` hold?
>
> ```per
> (defconst gl-part 101)
> (defconst gl-share 102)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-part 29)
>     (set-goal gl-share 29)
>     (up-modify-goal gl-part c:%* 10)
>     (up-modify-goal gl-share c:%/ 40)
>     (disable-self)
> )
> ```

**Vitruvius:** `gl-part` 2: 10 percent of 29, cut to a whole number. `gl-share` 72: so many percent of 40 are 29.

---

### 580

> **They ask:** How large is player 2?

**Vitruvius:** `(players-population 2 >= 100)`. It counts unseen units too, so some call it unfair against enemies.

```per
(defrule
    (players-population target-player < 20)
    (military-population > 20)
=>
    (set-strategic-number sn-percent-attack-soldiers 100)
)
```

---

### 581

> **They ask:** How do I let an ally order my AI around with taunts?

**Vitruvius:** `taunt-detected` takes a player and a taunt number, 1 to 255. It stays true until the taunt is acknowledged, so both belong in the same rule. `this-any-ally` means the very ally who was found by the condition.

```per
(defrule
    (taunt-detected any-ally 31)
=>
    (acknowledge-taunt this-any-ally 31)
    (attack-now)
    (chat-to-player this-any-ally "To arms!")
)
```

---

### 582

> **They ask:** Why is this refused?
>
> ```per
> (defrule
>     (can-train knight-line)
>     (unit-type-count-total < 20)
> =>
>     (train knight-line)
> )
> ```

**Vitruvius:** `unit-type-count-total` needs the unit it shall count.

```per
(defrule
    (can-train knight-line)
    (unit-type-count-total knight-line < 20)
=>
    (train knight-line)
)
```

---

### 583

> **They ask:** Write the AI rule that researches Elite Samurai.

**Vitruvius:** The name is `ri-elite-samurai` (technology 366, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-samurai)
=>
    (research ri-elite-samurai)
)
```

---

### 584

> **They ask:** The time is refused.
>
> ```per
> (defconst t-look 1)
> (defrule
>     (true)
> =>
>     (enable-timer t-look 10.5)
>     (disable-self)
> )
> (defrule
>     (timer-triggered t-look)
>     (military-population >= 10)
> =>
>     (attack-now)
>     (enable-timer t-look 10)
> )
> ```

**Vitruvius:** Timers count whole game seconds, without a point.

```per
(defconst t-look 1)

(defrule
    (true)
=>
    (enable-timer t-look 10)
    (disable-self)
)

(defrule
    (timer-triggered t-look)
    (military-population >= 10)
=>
    (attack-now)
    (enable-timer t-look 10)
)
```

---

### 585

> **They ask:** I set sn-auto-build-houses in my AI and nothing changes. Why?

**Vitruvius:** `sn-auto-build-houses` stands in the old lists of strategic numbers, but it has no effect in DE. A rule builds houses:

```per
(defrule
    (can-build house)
    (housing-headroom < 5)
    (population-headroom > 0)
=>
    (build house)
)
```

---

### 586

> **They ask:** Does an AI rule wait until its condition becomes true?

**Vitruvius:** From top to bottom, again and again. One walk through all rules is a pass, and in DE there are about three in a second. Nothing waits: a rule whose conditions do not hold in this pass is skipped, and looked at again in the next. So order matters inside a pass: a goal set above is already seen by the rules below.

---

### 587

> **They ask:** building-type-count watch-tower-line gives me too few towers. Why?

**Vitruvius:** That line has a fault: it does not count guard towers and keeps. Ask with `tower-class` instead, which holds all of your towers.

```per
(defrule
    (can-build watch-tower)
    (building-type-count-total tower-class < 4)
=>
    (build watch-tower)
)
```

---

### 588

> **They ask:** What is the exact form of `up-point-elevation`?

**Vitruvius:** Three: `Point`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-point-elevation gl-spot-x >= 2)
```

---

### 589

> **They ask:** I keep mixing up the parameters of `population-cap`. Which come in which place?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(population-cap >= 200)
```

---

### 590

> **They ask:** How far is the nearest enemy building from me?

**Vitruvius:** `(up-player-distance any-enemy < 40)`, in tiles to the nearest building of that player.

```per
(defrule
    (up-player-distance any-enemy < 40)
    (can-build watch-tower)
    (building-type-count-total watch-tower < 2)
=>
    (build watch-tower)
)
```

---

### 591

> **They ask:** Which word holds the whole line of the Konnik (Krepost) in an AI script?

**Vitruvius:** Use the line, `krepost-konnik-line`. In it: Konnik (Krepost) (`krepost-konnik`, 1254), Elite Konnik (Krepost) (`elite-krepost-konnik`, 1255). They come from: Krepost. Mind the name of the first: it is `krepost-konnik`, not `konnik`.

```per
(defrule
    (can-train krepost-konnik-line)
    (unit-type-count-total krepost-konnik-line < 15)
=>
    (train krepost-konnik-line)
)
```

---

### 592

> **They ask:** Which word holds the whole line of the Scout Cavalry in an AI script?

**Vitruvius:** Use the line, `scout-cavalry-line`. In it: Scout Cavalry (`scout-cavalry`, 448), Light Cavalry (`light-cavalry`, 546), Hussar (`hussar`, 441), Winged Hussar (`winged-hussar`, 1707). They come from: Stable.

```per
(defrule
    (can-train scout-cavalry-line)
    (unit-type-count-total scout-cavalry-line < 15)
=>
    (train scout-cavalry-line)
)
```

---

### 593

> **They ask:** What is the exact form of `up-add-research-cost`?

**Vitruvius:** Four: `typeOp`, `TechId`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-add-research-cost c: ri-chain-mail c: 1)
```

---

### 594

> **They ask:** What does up-filter-status change, and for which searches?

**Vitruvius:** Which state of things is found: status-pending for foundations, status-ready for living things, status-resource for mines and the fallen. It counts only for `up-find-status-local`, `up-find-status-remote` and `up-find-resource`.

```per
(defconst status-ready 2)
(defconst list-active 0)
(defrule
    (unit-type-count villager >= 10)
=>
    (up-full-reset-search)
    (up-filter-status c: status-ready c: list-active)
    (up-find-resource c: wood c: 5)
    (disable-self)
)
```

---

### 595

> **They ask:** What is the exact form of `up-delete-objects`?

**Vitruvius:** Four: `typeOp`, `UnitId`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-delete-objects c: castle c: 200)
```

---

### 596

> **They ask:** What is wrong here?
>
> ```per
> (defrule
>     (can-train archer-line
>     (unit-type-count-total archer-line < 25)
> =>
>     (train archer-line)
> )
> ```

**Vitruvius:** A bracket is missing at the end of the first condition.

```per
(defrule
    (can-train archer-line)
    (unit-type-count-total archer-line < 25)
=>
    (train archer-line)
)
```

---

### 597

> **They ask:** Which word holds the whole line of the Kamayuk in an AI script?

**Vitruvius:** Use the line, `kamayuk-line`. In it: Kamayuk (`kamayuk`, 879), Elite Kamayuk (`elite-kamayuk`, 881). They come from: Castle.

```per
(defrule
    (can-train kamayuk-line)
    (unit-type-count-total kamayuk-line < 15)
=>
    (train kamayuk-line)
)
```

---

### 598

> **They ask:** How do I make my AI go for an enemy wonder?

**Vitruvius:** `sn-special-attack-type3` 1 with `sn-special-attack-influence3` above 0. The game does not know the name of the first by itself: write `(defconst sn-special-attack-type3 108)`.

```per
(defconst sn-special-attack-type3 108)

(defrule
    (players-building-type-count any-enemy wonder > 0)
=>
    (set-strategic-number sn-special-attack-type3 1)
    (set-strategic-number sn-special-attack-influence3 200)
    (set-strategic-number sn-percent-attack-soldiers 100)
    (disable-self)
)
```

---

### 599

> **They ask:** What does (nand a b) mean?

**Vitruvius:** "Not both": it is true unless both facts are true. It is the opposite of `and`, and takes two facts.

```per
(defrule
    (can-train villager)
    (nand (town-under-attack) (food-amount < 200))
=>
    (train villager)
)
```

---

### 600

> **They ask:** Write the AI rule that researches Tower Shields.

**Vitruvius:** The name is `ri-tower-shields` (technology 692, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-tower-shields)
=>
    (research ri-tower-shields)
)
```

---

[Next page](ai_guide_v1_05.md)
