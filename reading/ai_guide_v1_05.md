# AI scripts: every command, the laws, mendings, and whole AIs, page 5 of 10

### 601

> **They ask:** How does an AI script research Elite Woad Raider?

**Vitruvius:** The name is `ri-elite-woad-raider` (technology 370, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-woad-raider)
=>
    (research ri-elite-woad-raider)
)
```

---

### 602

> **They ask:** How do I say "from the Feudal Age on"?

**Vitruvius:** The comparison is missing: `(current-age >= feudal-age)`. The ages are dark-age, feudal-age, castle-age and imperial-age. `==` means this age only.

```per
(defrule
    (current-age >= feudal-age)
    (can-build archery-range)
    (building-type-count-total archery-range < 1)
=>
    (build archery-range)
)
```

---

### 603

> **They ask:** How many things does `up-object-target-data` take, and in which order?

**Vitruvius:** Three: `ObjectData`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-object-target-data object-data-class == villager-class)
```

---

### 604

> **They ask:** How do I empty the cost goals again?

**Vitruvius:** `(up-reset-cost-data gl-cost-food)` sets that goal and the next three to 0.

```per
(defconst gl-cost-food 101)

(defrule
    (true)
=>
    (up-setup-cost-data 1 gl-cost-food)
    (up-add-object-cost c: castle c: 1)
    (disable-self)
)

(defrule
    (building-type-count castle >= 1)
=>
    (up-reset-cost-data gl-cost-food)
    (disable-self)
)
```

---

### 605

> **They ask:** How do I let villagers join a town-size attack?

**Vitruvius:** `sn-allow-civilian-offense` 1, and `sn-number-civilian-militia` for how many at most. 2 lets them go out even if soldiers are at hand.

```per
(defrule
    (town-under-attack)
    (military-population < 3)
    (up-enemy-units-in-town < 5)
=>
    (set-strategic-number sn-allow-civilian-offense 1)
    (set-strategic-number sn-number-civilian-militia 8)
)

(defrule
    (not (town-under-attack))
=>
    (set-strategic-number sn-allow-civilian-offense 0)
)
```

---

### 606

> **They ask:** What is the exact form of `tribute-to-player`?

**Vitruvius:** Three: `PlayerNumber`, `Resource` and `Value`. It is an action and stands after `=>`. For example:

```per
(tribute-to-player this-any-ally gold 200)
```

---

### 607

> **They ask:** What is the exact form of `up-find-resource`?

**Vitruvius:** Four: `typeOp`, `Resource`, `typeOp` and `Value`. It may stand on either side of `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-find-resource c: gold c: 5)
```

---

### 608

> **They ask:** How does an AI script research Heavy Scorpion?

**Vitruvius:** The name is `ri-heavy-scorpion` (technology 239, Siege Workshop, from the Imperial Age on).

```per
(defrule
    (can-research ri-heavy-scorpion)
=>
    (research ri-heavy-scorpion)
)
```

---

### 609

> **They ask:** Write the AI rule that researches Elite Hussite Wagon.

**Vitruvius:** The name is `ri-elite-hussite-wagon` (technology 781, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-hussite-wagon)
=>
    (research ri-elite-hussite-wagon)
)
```

---

### 610

> **They ask:** Food is 500 and wood is 500. Does this rule speak?
>
> ```per
> (defrule
>     (nor (food-amount > 200) (wood-amount > 200))
> =>
>     (chat-to-allies "Yes.")
> )
> ```

**Vitruvius:** No. The first fact is true, the second true, and `nor` is true only if neither is.

---

### 611

> **They ask:** Write the AI rule that researches Stirrups.

**Vitruvius:** The name is `ri-stirrups` (technology 685, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-stirrups)
=>
    (research ri-stirrups)
)
```

---

### 612

> **They ask:** What is the exact form of `up-get-object-type-data`?

**Vitruvius:** Four: `typeOp`, `TypeId`, `ObjectData` and `OutputGoalId`. It is an action and stands after `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-get-object-type-data c: crossbowman object-data-range gl-reach)
```

---

### 613

> **They ask:** Should I use sn-auto-build-dropsites in a DE script?

**Vitruvius:** `sn-auto-build-dropsites` stands in the old lists of strategic numbers, but it has no effect in DE. Each camp wants its rule:

```per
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

### 614

> **They ask:** How do I show the value of a goal in the chat?

**Vitruvius:** `(up-chat-data-to-all "My army counts %d" g: gl-army)`: `%d` is the place for the number, then comes the prefix and the goal.

```per
(defconst gl-army 101)

(defrule
    (military-population >= 30)
=>
    (up-get-fact military-population 0 gl-army)
    (up-chat-data-to-all "My army counts %d" g: gl-army)
    (disable-self)
)
```

---

### 615

> **They ask:** I keep mixing up the parameters of `up-find-local`. Which come in which place?

**Vitruvius:** Four: `typeOp`, `UnitId`, `typeOp` and `Value`. It may stand on either side of `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-find-local c: archer-line c: 20)
```

---

### 616

> **They ask:** Write the AI rule that researches Grand Trunk Road.

**Vitruvius:** The name is `ri-grand-trunk-road` (technology 506, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-grand-trunk-road)
=>
    (research ri-grand-trunk-road)
)
```

---

### 617

> **They ask:** How do I send a unit to a precise point with up-target-point?

**Vitruvius:** `sn-target-point-adjustment` 6 reads the goals as precise coordinates, times 100. 5 is the middle of the tile. Put it back to 0 afterwards, since it holds for all such orders.

```per
(defconst gl-spot-x 101)
(defconst gl-spot-y 102)

(defrule
    (unit-type-count scout-cavalry-line >= 1)
    (game-time > 60)
=>
    (up-get-point position-center gl-spot-x)
    (up-modify-goal gl-spot-x c:* 100)
    (up-modify-goal gl-spot-y c:* 100)
    (up-modify-goal gl-spot-x c:+ 50)
    (set-strategic-number sn-target-point-adjustment 6)
    (up-full-reset-search)
    (up-find-local c: scout-cavalry-line c: 1)
    (up-target-point gl-spot-x action-move -1 -1)
    (set-strategic-number sn-target-point-adjustment 0)
    (disable-self)
)
```

---

### 618

> **They ask:** Is this the way to count up?
>
> ```per
> (defconst gl-plan 101)
> (defrule
>     (current-age >= feudal-age)
> =>
>     (set-goal gl-plan gl-plan + 2)
>     (disable-self)
> )
> ```

**Vitruvius:** `set-goal` only stores one plain number. To reckon take `up-modify-goal`.

```per
(defconst gl-plan 101)

(defrule
    (current-age >= feudal-age)
=>
    (up-modify-goal gl-plan c:+ 2)
    (disable-self)
)
```

---

### 619

> **They ask:** How do I empty only the list of enemies and keep my own units selected?

**Vitruvius:** `(up-reset-search 0 0 1 1)`. The four places are: memory of the local search, local list, memory of the remote search, remote list; 1 clears and 0 keeps.

```per
(defconst gl-foe 101)

(defrule
    (military-population > 10)
    (players-building-type-count target-player castle > 0)
=>
    (up-full-reset-search)
    (up-modify-sn sn-focus-player-number s:= sn-target-player-number)
    (up-filter-include cmdid-military -1 -1 -1)
    (up-find-local c: all-units-class c: 40)
    (up-reset-filters)
    (up-reset-search 0 0 1 1)
    (up-find-remote c: castle c: 1)
    (up-target-objects 0 action-default -1 -1)
    (disable-self)
)
```

---

### 620

> **They ask:** What is Elite Tarkan called in a .per file?

**Vitruvius:** The name is `ri-elite-tarkan` (technology 2, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-tarkan)
=>
    (research ri-elite-tarkan)
)
```

---

### 621

> **They ask:** players-stance or stance-toward, which one is how he sees me?

**Vitruvius:** `(players-stance 2 ally)` is how player 2 stands toward you. `(stance-toward 2 ally)` is how you stand toward him.

```per
(defrule
    (players-stance 2 enemy)
    (stance-toward 2 ally)
=>
    (set-stance 2 enemy)
)
```

---

### 622

> **They ask:** What is the exact form of `up-modify-flag`?

**Vitruvius:** Three: `GoalId`, `mathOp` and `Flag`. It is an action and stands after `=>`. It writes into `GoalId`, so that must be the number or name of a goal. A `mathOp` such as `c:+` needs its letter. For example:

```per
(up-modify-flag gl-seen c:+ saw-castle)
```

---

### 623

> **They ask:** Write the AI rule that researches Elite Longbowman.

**Vitruvius:** The name is `ri-elite-longbowman` (technology 360, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-longbowman)
=>
    (research ri-elite-longbowman)
)
```

---

### 624

> **They ask:** How do I store my own number of villagers in a goal?

**Vitruvius:** `(up-get-fact unit-type-count villager gl-hands)`: which fact, its parameter, or 0 if it has none, and the goal.

```per
(defconst gl-hands 101)

(defrule
    (true)
=>
    (up-get-fact unit-type-count villager gl-hands)
)

(defrule
    (up-compare-goal gl-hands >= 30)
=>
    (set-strategic-number sn-maximum-town-size 28)
    (disable-self)
)
```

---

### 625

> **They ask:** How do I check my own stance to another player?

**Vitruvius:** `(stance-toward 3 neutral)`. The stances are ally, neutral and enemy.

```per
(defrule
    (stance-toward 3 neutral)
    (players-stance 3 ally)
=>
    (set-stance 3 ally)
)
```

---

### 626

> **They ask:** What is the doctrine in AI scripts?

**Vitruvius:** One more box for a number, outside of the goals. `set-doctrine` fills it and `doctrine` asks for an exact value. Goals do the same and more.

```per
(defrule
    (current-age >= castle-age)
=>
    (set-doctrine 2)
    (disable-self)
)
```

---

### 627

> **They ask:** What is Elite Centurion called in a .per file?

**Vitruvius:** The name is `ri-elite-centurion` (technology 882, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-centurion)
=>
    (research ri-elite-centurion)
)
```

---

### 628

> **They ask:** Food is 50 and wood is 50. Does this rule speak?
>
> ```per
> (defrule
>     (nand (food-amount > 200) (wood-amount > 200))
> =>
>     (chat-to-allies "Yes.")
> )
> ```

**Vitruvius:** Yes. The first fact is false, the second false, and `nand` is true unless both are.

---

### 629

> **They ask:** What does (up-jump-rule -1) do?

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

### 630

> **They ask:** What does can-spy tell me?

**Vitruvius:** Whether Treason can be researched without escrow, in a Regicide game. It has nothing to do with the technology Spies.

```per
(defrule
    (can-spy)
    (military-population > 40)
=>
    (spy)
    (disable-self)
)
```

---

### 631

> **They ask:** What is the exact form of `up-get-indirect-goal`?

**Vitruvius:** Three: `typeOp`, `GoalId` and `OutputGoalId`. It is an action and stands after `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-get-indirect-goal g: gl-index gl-value)
```

---

### 632

> **They ask:** Can I store the class of the attacker?

**Vitruvius:** `(up-get-attacker-class gl-foe)` writes the class number into a goal.

```per
(defconst gl-foe 101)

(defrule
    (town-under-attack)
=>
    (up-get-attacker-class gl-foe)
)

(defrule
    (up-compare-goal gl-foe == cavalry-class)
    (can-train spearman-line)
    (unit-type-count-total spearman-line < 20)
=>
    (train spearman-line)
)
```

---

### 633

> **They ask:** What is the smallest AI that does something sensible?

**Vitruvius:** Four things: gatherers, villagers, houses, and something to do with them. This one grows in the Dark Age and then goes up.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-food-gatherer-percentage 65)
    (set-strategic-number sn-wood-gatherer-percentage 35)
    (set-strategic-number sn-cap-civilian-explorers 0)
    (set-strategic-number sn-cap-civilian-builders 200)
    (set-strategic-number sn-initial-exploration-required 0)
    (set-strategic-number sn-maximum-town-size 18)
    (disable-self)
)

(defrule
    (can-train villager)
    (unit-type-count-total villager < 40)
=>
    (train villager)
)

(defrule
    (can-build house)
    (housing-headroom < 5)
    (population-headroom > 0)
=>
    (build house)
)

(defrule
    (can-build lumber-camp)
    (building-type-count-total lumber-camp < 1)
    (resource-found wood)
=>
    (build lumber-camp)
)

(defrule
    (can-build mill)
    (building-type-count-total mill < 1)
    (resource-found food)
=>
    (build mill)
)

(defrule
    (can-research feudal-age)
    (unit-type-count villager >= 22)
=>
    (research feudal-age)
)
```

---

### 634

> **They ask:** Somebody told me to set sn-relic-defend-priority. Is that good advice?

**Vitruvius:** `sn-relic-defend-priority` stands in the old lists of strategic numbers, but it has no effect in DE. The command for this is another:

```per
(defrule
    (true)
=>
    (up-set-defense-priority c: monastery c: 15000)
    (disable-self)
)
```

---

### 635

> **They ask:** Where does my AI put its mule carts, and can I say so?

**Vitruvius:** Set `sn-mule-cart-dropsite-placement` to `lumber-camp` for wood or `mining-camp` for gold and stone.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-mule-cart-dropsite-placement lumber-camp)
    (disable-self)
)
```

---

### 636

> **They ask:** I keep mixing up the parameters of `starting-age`. Which come in which place?

**Vitruvius:** Two: `compareOp` and `Age`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(starting-age >= castle-age)
```

---

### 637

> **They ask:** How does an AI script research Bagains?

**Vitruvius:** The name is `ri-bagains` (technology 686, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-bagains)
=>
    (research ri-bagains)
)
```

---

### 638

> **They ask:** I have a unit's id in a goal. How do I give it an order?

**Vitruvius:** Put it on the list with `(up-add-object-by-id search-local g: gl-who)` and order as usual.

```per
(defconst object-data-id 0)
(defconst gl-who 101)
(defconst gl-mid-x 102)
(defconst gl-mid-y 103)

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
    (game-time > 300)
    (up-compare-goal gl-who >= 0)
=>
    (up-get-point position-center gl-mid-x)
    (up-full-reset-search)
    (up-add-object-by-id search-local g: gl-who)
    (up-target-point gl-mid-x action-move -1 -1)
    (disable-self)
)
```

---

### 639

> **They ask:** What counts as a soldier for soldier-count?

**Vitruvius:** Every land unit of war, and that includes monks and siege weapons. Ships are counted by `warboat-count`.

```per
(defrule
    (soldier-count >= 30)
    (current-age >= castle-age)
=>
    (set-strategic-number sn-percent-attack-soldiers 90)
)
```

---

### 640

> **They ask:** My limit does not work.
>
> ```per
> (defrule
>     (can-train knight-line)
>     (unit-type-count-total < knight-line 20)
> =>
>     (train knight-line)
> )
> ```

**Vitruvius:** The name must stand before the comparison: first which unit, then `<`, then how many.

```per
(defrule
    (can-train knight-line)
    (unit-type-count-total knight-line < 20)
=>
    (train knight-line)
)
```

---

### 641

> **They ask:** How do I send the scout to the middle of the map?

**Vitruvius:** `(up-send-scout group-type-land-explore scout-center)`. Other goals are opposite, corner, enemy, border and flank; `group-type-water-explore` sends a ship.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-number-explore-groups 1)
    (set-strategic-number sn-total-number-explorers 1)
    (disable-self)
)

(defrule
    (game-time > 180)
=>
    (up-send-scout group-type-land-explore scout-center)
    (disable-self)
)
```

---

### 642

> **They ask:** Is it = or == in an AI script?

**Vitruvius:** `==` asks whether two things are equal. `c:=` and `g:=` store a value, in `up-modify-goal` and `up-modify-sn`. A plain `=` is never right.

```per
(defconst gl-x 101)

(defrule
    (true)
=>
    (up-modify-goal gl-x c:= 4)
    (disable-self)
)

(defrule
    (up-compare-goal gl-x == 4)
=>
    (chat-to-allies "Four it is.")
    (disable-self)
)
```

---

### 643

> **They ask:** What is the exact form of `commodity-buying-price`?

**Vitruvius:** Three: `Commodity`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(commodity-buying-price food < 120)
```

---

### 644

> **They ask:** I want a rule that always runs. What do I put in the condition?

**Vitruvius:** Every rule needs at least one condition. `(true)` holds its place. Such a rule runs in each pass, about three times a second, unless `(disable-self)` ends it after the first.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-maximum-town-size 24)
    (disable-self)
)
```

---

### 645

> **They ask:** How do I mark the men of a group, so that another search leaves them alone?

**Vitruvius:** `(up-modify-group-flag 1 c: 2)` writes the group's number into their `object-data-group-flag`, and 0 takes it off. Then a search can drop them with `up-remove-objects`. See that no converted unit is in the group: to mark another player's men is counted as cheating.

```per
(defconst object-data-group-flag 73)
(defrule
    (unit-type-count knight-line >= 5)
    (up-group-size c: 2 < 1)
=>
    (up-full-reset-search)
    (up-find-local c: knight-line c: 5)
    (up-create-group 0 0 c: 2)
    (up-modify-group-flag 1 c: 2)
)

(defrule
    (military-population > 20)
=>
    (up-full-reset-search)
    (up-find-local c: knight-line c: 40)
    (up-remove-objects search-local object-data-group-flag == 2)
    (disable-self)
)
```

---

### 646

> **They ask:** I set sn-max-towers in my AI and nothing changes. Why?

**Vitruvius:** `sn-max-towers` stands in the old lists of strategic numbers, but it has no effect in DE. The limit stands in the rule:

```per
(defrule
    (can-build watch-tower)
    (building-type-count-total tower-class < 6)
=>
    (build watch-tower)
)
```

---

### 647

> **They ask:** How does my AI train the Karambit Warrior and count its upgrades too?

**Vitruvius:** Use the line, `karambit-warrior-line`. In it: Karambit Warrior (`karambit-warrior`, 1123), Elite Karambit Warrior (`elite-karambit-warrior`, 1125). They come from: Castle.

```per
(defrule
    (can-train karambit-warrior-line)
    (unit-type-count-total karambit-warrior-line < 15)
=>
    (train karambit-warrior-line)
)
```

---

### 648

> **They ask:** Enemy villagers come near my base, perhaps for a tower rush. How do I notice?

**Vitruvius:** `(up-enemy-villagers-in-town > 0)`. Early in the game that is a sure sign.

```per
(defrule
    (up-enemy-villagers-in-town > 1)
    (current-age <= feudal-age)
    (can-train militiaman-line)
    (unit-type-count-total militiaman-line < 5)
=>
    (train militiaman-line)
)
```

---

### 649

> **They ask:** How does an AI script research Crossbowman?

**Vitruvius:** The name is `ri-crossbow`, and DE also knows `ri-crossbowman` (technology 100, Archery Range, from the Castle Age on).

```per
(defrule
    (can-research ri-crossbow)
=>
    (research ri-crossbow)
)
```

---

### 650

> **They ask:** What should I set the drop distances to?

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

### 651

> **They ask:** Which goods can I sell at the market with an AI? Gold too?

**Vitruvius:** Food, wood and stone, 100 at a time. Gold is what you are paid with. `can-sell-commodity` asks for a market and 100 free pieces.

```per
(defrule
    (can-sell-commodity wood)
    (wood-amount > 2000)
    (gold-amount < 300)
=>
    (sell-commodity wood)
)
```

---

### 652

> **They ask:** How does my AI train the Shotel Warrior and count its upgrades too?

**Vitruvius:** Use the line, `shotel-warrior-line`. In it: Shotel Warrior (`shotel`, 1016), Elite Shotel Warrior (`elite-shotel`, 1018). They come from: Castle.

```per
(defrule
    (can-train shotel-warrior-line)
    (unit-type-count-total shotel-warrior-line < 15)
=>
    (train shotel-warrior-line)
)
```

---

### 653

> **They ask:** How do I get docks on the side away from the enemy?

**Vitruvius:** `sn-dock-placement-mode`: -1 puts them toward the back, 1 toward the middle of the map, 0 as usual.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-dock-placement-mode -1)
    (disable-self)
)
```

---

### 654

> **They ask:** How do a scenario and an AI talk to each other?

**Vitruvius:** From the scenario to the AI: the effect AI Script Goal with a number, and the AI asks `(event-detected trigger 3)` and acknowledges it. From the AI to the scenario: `(set-signal 4)`, and the trigger waits with the condition AI Signal, 4. In multiplayer use `fe-set-signal` with Multiplayer AI Signal.

```per
(defrule
    (event-detected trigger 3)
=>
    (acknowledge-event trigger 3)
    (set-signal 4)
)
```

---

### 655

> **They ask:** I gave villagers a high offense priority and nobody goes for them.

**Vitruvius:** `up-set-offense-priority` counts only when `sn-enable-offensive-priority` is 1. It is 0 at first.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-enable-offensive-priority 1)
    (up-set-offense-priority c: villager-class c: 10)
    (disable-self)
)
```

---

### 656

> **They ask:** Is there an allied form of up-resource-percent?

**Vitruvius:** `up-allied-resource-percent`. It reads an ally's inner number times 100 and works for no one else.

```per
(defrule
    (up-allied-resource-percent any-computer-ally amount-gold < 10000)
    (gold-amount > 2000)
    (building-type-count market >= 1)
=>
    (tribute-to-player this-any-computer-ally gold 200)
)
```

---

### 657

> **They ask:** How do I keep a point at least 5 tiles from the edge of the map?

**Vitruvius:** `(up-bound-precise-point gl-spot-x 0 c: 5)`. With 1 in the middle the point is a precise one, times 100, and the border then is 500.

```per
(defconst gl-spot-x 101)
(defconst gl-spot-y 102)

(defrule
    (true)
=>
    (up-get-point position-enemy gl-spot-x)
    (up-bound-precise-point gl-spot-x 0 c: 5)
    (disable-self)
)
```

---

### 658

> **They ask:** Is can-afford-building enough before I build a monastery?

**Vitruvius:** No. It looks only at the resources, not at age or civilization. `can-build` checks all of it.

```per
(defrule
    (can-afford-building monastery)
    (can-build monastery)
    (building-type-count-total monastery < 1)
=>
    (build monastery)
)
```

---

### 659

> **They ask:** My AI has 30 gatherers, `sn-gold-gatherer-percentage` is 25. How many go to gold?

**Vitruvius:** 8. The engine reckons (25 + 0) times 30 times 0.01, which is 7.5, adds a half and cuts off the rest.

---

### 660

> **They ask:** Does it need more than this?
>
> ```per
> (defrule
>     (food-amount > 400)
> =>
>     (build barracks)
> )
> ```

**Vitruvius:** Yes: without `can-build` the order may block the queue of this building, and without a count it is given for ever.

```per
(defrule
    (can-build barracks)
    (building-type-count-total barracks < 2)
=>
    (build barracks)
)
```

---

### 661

> **They ask:** What is Svan Towers called in a .per file?

**Vitruvius:** The name is `ri-svan-towers` (technology 923, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-svan-towers)
=>
    (research ri-svan-towers)
)
```

---

### 662

> **They ask:** Write the AI rule that researches Elite Keshik.

**Vitruvius:** The name is `ri-elite-keshik` (technology 680, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-keshik)
=>
    (research ri-elite-keshik)
)
```

---

### 663

> **They ask:** How do I add one list of costs to another?

**Vitruvius:** Every list is four goals. `(up-add-cost-data gl-army-food c: 2)` adds the list that begins at `gl-army-food` twice to the one laid out last.

```per
(defconst gl-cost-food 101)
(defconst gl-army-food 111)

(defrule
    (true)
=>
    (up-setup-cost-data 1 gl-army-food)
    (up-add-object-cost c: archer c: 10)
    (up-setup-cost-data 1 gl-cost-food)
    (up-add-cost-data gl-army-food c: 2)
    (disable-self)
)
```

---

### 664

> **They ask:** Which things does (can-build castle) check, and which not?

**Vitruvius:** That the civilization has it, that the age and the buildings before it are there, and that the resources suffice without escrow. It does not look for a villager or for room. In DE it forgets the stone for a town center. Walls and gates have facts of their own.

```per
(defrule
    (can-build castle)
    (building-type-count-total castle < 1)
=>
    (build castle)
)
```

---

### 665

> **They ask:** On which difficulties is `(difficulty >= easy)` true?

**Vitruvius:** On easiest and easy. The numbers run backwards: easiest 4, easy 3, moderate 2, hard 1, hardest 0, extreme -1.

---

### 666

> **They ask:** What is a goal in AI scripting? It sounds like something to achieve.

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

### 667

> **They ask:** Can a load-if block have an else branch?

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

### 668

> **They ask:** Can a rule that has disabled itself be woken again?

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

### 669

> **They ask:** How does an AI script research Arquebus?

**Vitruvius:** The name is `ri-arquebus` (technology 573, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-arquebus)
=>
    (research ri-arquebus)
)
```

---

### 670

> **They ask:** What must be true for can-buy-commodity wood?

**Vitruvius:** There must be a market, and enough free gold to pay the present price for 100 wood. Gold in escrow does not count.

```per
(defrule
    (can-buy-commodity wood)
    (wood-amount < 100)
    (gold-amount > 600)
=>
    (buy-commodity wood)
)
```

---

### 671

> **They ask:** How does my AI train the Serjeant (Donjon) and count its upgrades too?

**Vitruvius:** Use the line, `donjon-serjeant-line`. In it: Serjeant (Donjon) (`donjon-serjeant`, 1660), Elite Serjeant (Donjon) (`elite-donjon-serjeant`, 1661). They come from: Donjon. Mind the name of the first: it is `donjon-serjeant`, not `serjeant`.

```per
(defrule
    (can-train donjon-serjeant-line)
    (unit-type-count-total donjon-serjeant-line < 15)
=>
    (train donjon-serjeant-line)
)
```

---

### 672

> **They ask:** I keep mixing up the parameters of `unit-count-total`. Which come in which place?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(unit-count-total >= 150)
```

---

### 673

> **They ask:** How many things does `population-headroom` take, and in which order?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(population-headroom > 0)
```

---

### 674

> **They ask:** My AI has 41 gatherers, `sn-gold-gatherer-percentage` is 30 and `sn-gold-modifier-percentage` is 5. How many go to gold?

**Vitruvius:** 14. The engine reckons (30 + 5) times 41 times 0.01, which is 14.35, adds a half and cuts off the rest.

---

### 675

> **They ask:** I want the largest population among them.
>
> ```per
> (defconst gl-most 101)
> (defrule
>     (true)
> =>
>     (up-get-player-fact any-ally population 0 gl-most)
> )
> ```

**Vitruvius:** `up-get-player-fact` needs one certain player. For the largest of many there is `up-get-fact-max` with `any-ally`.

```per
(defconst gl-most 101)

(defrule
    (true)
=>
    (up-get-fact-max any-ally population 0 gl-most)
)
```

---

### 676

> **They ask:** My rule has more than 32 elements. How do I split it?

**Vitruvius:** Let the first rule do a part and raise a goal, and let a second rule go on when that goal is up. Set the goal back at the top of each pass.

```per
(defconst gl-go 101)

(defrule
    (true)
=>
    (set-goal gl-go 0)
)

(defrule
    (current-age >= castle-age)
    (military-population >= 20)
    (not (town-under-attack))
=>
    (set-goal gl-go 1)
)

(defrule
    (goal gl-go 1)
    (building-type-count siege-workshop >= 1)
    (can-train battering-ram-line)
    (unit-type-count-total battering-ram-line < 4)
=>
    (train battering-ram-line)
)
```

---

### 677

> **They ask:** My houses are scattered all over. What makes the place random?

**Vitruvius:** `sn-random-placement-factor`, 50 at first. A lower one keeps closer to the place the engine has reckoned as best.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-random-placement-factor 10)
    (disable-self)
)
```

---

### 678

> **They ask:** How do I test whether a goal is larger than another goal?

**Vitruvius:** `(up-compare-goal gl-mine g:> gl-his)`. With a plain number the prefix may be left out: `(up-compare-goal gl-mine > 20)`.

```per
(defconst gl-mine 101)
(defconst gl-his 102)

(defrule
    (true)
=>
    (up-get-fact military-population 0 gl-mine)
    (up-get-target-fact military-population 0 gl-his)
)

(defrule
    (up-compare-goal gl-mine g:> gl-his)
    (up-compare-goal gl-mine > 20)
=>
    (set-strategic-number sn-percent-attack-soldiers 90)
)
```

---

### 679

> **They ask:** How many things does `up-reset-placement` take, and in which order?

**Vitruvius:** Two: `typeOp` and `BuildingId`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-reset-placement c: market)
```

---

### 680

> **They ask:** Write the AI rule that researches Elite Cannon Galleon.

**Vitruvius:** The name is `ri-deck-guns`, and DE also knows `ri-elite-cannon-galleon` (technology 376, Dock, from the Imperial Age on).

```per
(defrule
    (can-research ri-deck-guns)
=>
    (research ri-deck-guns)
)
```

---

### 681

> **They ask:** How many things does `up-set-event` take, and in which order?

**Vitruvius:** Four: `typeOp`, `EventId`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-set-event c: 7 c: 1)
```

---

### 682

> **They ask:** How do I wait for a finished technology in an AI rule?

**Vitruvius:** `(research-completed ri-wheel-barrow)`.

```per
(defrule
    (research-completed ri-wheel-barrow)
    (can-research ri-hand-cart)
=>
    (research ri-hand-cart)
)
```

---

### 683

> **They ask:** How many enemy soldiers are in my town?

**Vitruvius:** `(up-enemy-units-in-town > 5)`, inside the circle of `sn-maximum-town-size`.

```per
(defrule
    (up-enemy-units-in-town > 5)
    (can-train spearman-line)
=>
    (train spearman-line)
)
```

---

### 684

> **They ask:** Write the AI rule that researches Manipur Cavalry.

**Vitruvius:** The name is `ri-manipur-cavalry` (technology 627, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-manipur-cavalry)
=>
    (research ri-manipur-cavalry)
)
```

---

### 685

> **They ask:** Write direct unit control for six knights who hunt the enemy's villagers and ride home when hurt.

**Vitruvius:** Two orders on one timer, every three seconds. The hurt are sent home first; then the healthy are set on the villagers in sight, and if there are none, they ride for the enemy's town.

```per
(defconst object-data-hitpoints 10)
(defconst t-raid 1)
(defconst gl-local 101)
(defconst gl-local-last 102)
(defconst gl-remote 103)
(defconst gl-remote-last 104)
(defconst gl-home-x 105)
(defconst gl-home-y 106)
(defconst gl-foe-x 107)
(defconst gl-foe-y 108)
(defconst gl-raid 109)

(defrule
    (true)
=>
    (enable-timer t-raid 3)
    (set-goal gl-raid 0)
    (set-strategic-number sn-task-ungrouped-soldiers 0)
    (disable-self)
)

(defrule
    (true)
=>
    (set-goal gl-raid 0)
)

(defrule
    (timer-triggered t-raid)
    (unit-type-count knight-line >= 6)
    (strategic-number sn-target-player-number >= 1)
=>
    (set-goal gl-raid 1)
    (enable-timer t-raid 3)
)

; the hurt ride home

(defrule
    (goal gl-raid 1)
=>
    (up-get-point position-self gl-home-x)
    (up-full-reset-search)
    (up-find-local c: knight-line c: 40)
    (up-remove-objects search-local object-data-hitpoints >= 40)
    (up-target-point gl-home-x action-move -1 -1)
)

; the healthy look for villagers

(defrule
    (goal gl-raid 1)
=>
    (up-full-reset-search)
    (up-modify-sn sn-focus-player-number s:= sn-target-player-number)
    (up-find-local c: knight-line c: 40)
    (up-remove-objects search-local object-data-hitpoints < 40)
    (up-find-remote c: villager-class c: 10)
    (up-get-search-state gl-local)
)

(defrule
    (goal gl-raid 1)
    (up-compare-goal gl-local >= 1)
    (up-compare-goal gl-remote >= 1)
=>
    (up-target-objects 0 action-default -1 -1)
)

(defrule
    (goal gl-raid 1)
    (up-compare-goal gl-local >= 1)
    (up-compare-goal gl-remote < 1)
=>
    (up-get-point position-target gl-foe-x)
    (up-target-point gl-foe-x action-patrol -1 -1)
)
```

---

### 686

> **They ask:** How many things does `can-afford-complete-wall` take, and in which order?

**Vitruvius:** Two: `Perimeter` and `WallId`. It is a condition and stands before `=>`. For example:

```per
(can-afford-complete-wall 2 stone-wall)
```

---

### 687

> **They ask:** Why does the game not know my goal?
>
> ```per
> (defrule
>     (true)
> =>
>     (set-goal gl-stage 1)
>     (disable-self)
> )
> ```

**Vitruvius:** The name must be defined, above the rule that uses it.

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

### 688

> **They ask:** It is the Dark Age. Which messages appear in this pass?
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

**Vitruvius:** "three". The jump is taken, and it passes over the two rules after it.

---

### 689

> **They ask:** Is player 2 in an AI script the red one?

**Vitruvius:** Not always. The number is the slot in the lobby, and the color can be chosen freely.

---

### 690

> **They ask:** I compare my goal and get an error.
>
> ```per
> (defconst gl-plan 101)
> (defrule
>     (up-compare-goal gl-plan = 2)
> =>
>     (attack-now)
>     (set-goal gl-plan 0)
> )
> ```

**Vitruvius:** A single `=` compares nothing. Write `==`.

```per
(defconst gl-plan 101)

(defrule
    (up-compare-goal gl-plan == 2)
=>
    (attack-now)
    (set-goal gl-plan 0)
)
```

---

### 691

> **They ask:** What is Stronghold called in a .per file?

**Vitruvius:** The name is `ri-stronghold` (technology 482, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-stronghold)
=>
    (research ri-stronghold)
)
```

---

### 692

> **They ask:** Can my AI see whom its AI ally is attacking?

**Vitruvius:** `(up-allied-sn any-computer-ally sn-target-player-number == 2)` compares one of his strategic numbers.

```per
(defrule
    (up-allied-sn any-computer-ally sn-target-player-number == 2)
    (player-in-game 2)
=>
    (set-strategic-number sn-target-player-number 2)
)
```

---

### 693

> **They ask:** I set sn-town-defend-priority in my AI and nothing changes. Why?

**Vitruvius:** `sn-town-defend-priority` stands in the old lists of strategic numbers, but it has no effect in DE. The command for this is another:

```per
(defrule
    (true)
=>
    (up-set-defense-priority c: town-center c: 15000)
    (disable-self)
)
```

---

### 694

> **They ask:** This attack never comes.
>
> ```per
> (defconst t-look 1)
> (defrule
>     (timer-triggered t-look)
>     (military-population >= 10)
> =>
>     (attack-now)
>     (enable-timer 2 10)
> )
> ```

**Vitruvius:** Nothing starts the timer. A rule at the beginning must call `enable-timer`, once.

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

### 695

> **They ask:** How do I see that a rule has fired, quickly?

**Vitruvius:** `(chat-trace 17)` writes "Trace 17" to everyone. Give each rule its own number while you test.

```per
(defrule
    (current-age >= feudal-age)
=>
    (chat-trace 17)
    (disable-self)
)
```

---

### 696

> **They ask:** Nobody sets this goal before it is counted. What does it hold after 6 passes?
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

**Vitruvius:** 5. Every goal begins at -1, not at 0, so 6 steps lead to 5. Set it to 0 in a first rule with `(disable-self)`.

---

### 697

> **They ask:** The time is refused.
>
> ```per
> (defconst t-wave 1)
> (defrule
>     (true)
> =>
>     (enable-timer t-wave 120.5)
>     (disable-self)
> )
> (defrule
>     (timer-triggered t-wave)
>     (military-population >= 10)
> =>
>     (attack-now)
>     (enable-timer t-wave 120)
> )
> ```

**Vitruvius:** Timers count whole game seconds, without a point.

```per
(defconst t-wave 1)

(defrule
    (true)
=>
    (enable-timer t-wave 120)
    (disable-self)
)

(defrule
    (timer-triggered t-wave)
    (military-population >= 10)
=>
    (attack-now)
    (enable-timer t-wave 120)
)
```

---

### 698

> **They ask:** Can my AI see how much food its ally has?

**Vitruvius:** Yes, for allies only: `(up-allied-resource-amount any-ally amount-food < 100)`.

```per
(defrule
    (up-allied-resource-amount any-computer-ally amount-food < 100)
    (food-amount > 1500)
    (building-type-count market >= 1)
=>
    (tribute-to-player this-any-computer-ally food 300)
)
```

---

### 699

> **They ask:** Can I write (defconst gl-wave gl-start + 1)?

**Vitruvius:** `(defconst name value)`, outside of rules and above the place where the name is used. The value is one whole number from -32768 to 32767, or a text in quotes, and never a sum. It cannot change during the game: for that there are goals.

```per
(defconst most-farms 12)

(defrule
    (can-build farm)
    (building-type-count-total farm < most-farms)
=>
    (build farm)
)
```

---

### 700

> **They ask:** Which word holds the whole line of the War Wagon in an AI script?

**Vitruvius:** Use the line, `war-wagon-line`. In it: War Wagon (`war-wagon`, 827), Elite War Wagon (`elite-war-wagon`, 829). They come from: Castle.

```per
(defrule
    (can-train war-wagon-line)
    (unit-type-count-total war-wagon-line < 15)
=>
    (train war-wagon-line)
)
```

---

### 701

> **They ask:** What is Detinets called in a .per file?

**Vitruvius:** The name is `ri-detinets` (technology 455, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-detinets)
=>
    (research ri-detinets)
)
```

---

### 702

> **They ask:** The part after this is never read.
>
> ```per
> #load-if-defined REGICIDE
> (defrule
>     (can-build castle)
>     (building-type-count-total castle < 2)
> =>
>     (build castle)
> )
> #endif
> ```

**Vitruvius:** It is closed with `#end-if`, with a hyphen.

```per
#load-if-defined REGICIDE

(defrule
    (can-build castle)
    (building-type-count-total castle < 2)
=>
    (build castle)
)

#end-if
```

---

### 703

> **They ask:** These two goals change each other.
>
> ```per
> (defconst gl-stage 101)
> (defconst gl-other 101)
> (defrule
>     (true)
> =>
>     (set-goal gl-stage 1)
>     (set-goal gl-other 7)
>     (disable-self)
> )
> ```

**Vitruvius:** Both names carry the same number, so they are one goal. Give each its own.

```per
(defconst gl-stage 101)
(defconst gl-other 102)

(defrule
    (true)
=>
    (set-goal gl-stage 1)
    (set-goal gl-other 7)
    (disable-self)
)
```

---

### 704

> **They ask:** How do I know whether my civilization can ever get a technology?

**Vitruvius:** Not at the start of the game: `research-available` is true only once the age and the earlier technologies are there. From then on it tells you, whether you can pay or not.

```per
(defrule
    (research-available ri-bloodlines)
    (building-type-count-total stable < 1)
    (can-build stable)
=>
    (build stable)
)
```

---

### 705

> **They ask:** Write market rules that use surplus to fill what is lacking, without ruining the prices.

**Vitruvius:** Buying asks for plenty of gold and a fair price; selling asks for a real surplus. A timer lets only one trade through every five seconds.

```per
(defconst t-trade 1)

(defrule
    (true)
=>
    (enable-timer t-trade 5)
    (disable-self)
)

(defrule
    (can-build market)
    (current-age >= feudal-age)
    (building-type-count-total market < 1)
    (unit-type-count villager >= 25)
=>
    (build market)
)

(defrule
    (timer-triggered t-trade)
    (can-sell-commodity wood)
    (wood-amount > 1500)
    (commodity-selling-price wood >= 35)
=>
    (sell-commodity wood)
    (enable-timer t-trade 5)
)

(defrule
    (timer-triggered t-trade)
    (can-sell-commodity stone)
    (stone-amount > 1300)
    (commodity-selling-price stone >= 40)
=>
    (sell-commodity stone)
    (enable-timer t-trade 5)
)

(defrule
    (timer-triggered t-trade)
    (can-buy-commodity food)
    (food-amount < 200)
    (gold-amount > 900)
    (commodity-buying-price food <= 140)
=>
    (buy-commodity food)
    (enable-timer t-trade 5)
)
```

---

### 706

> **They ask:** How do I make my AI attack with what it has?

**Vitruvius:** `attack-now` sends a share of the soldiers, set by `sn-percent-attack-soldiers`, and they fight on from target to target until they die. Each call makes the whole army choose targets anew, which is heavy. Put it on a timer and never let it run in every pass.

```per
(defconst t-attack 1)

(defrule
    (true)
=>
    (set-strategic-number sn-percent-attack-soldiers 80)
    (enable-timer t-attack 900)
    (disable-self)
)

(defrule
    (timer-triggered t-attack)
    (military-population >= 20)
=>
    (attack-now)
    (enable-timer t-attack 300)
)
```

---

### 707

> **They ask:** What is the exact form of `up-get-victory-data`?

**Vitruvius:** Three: `VictoryPlayer`, `VictoryType` and `VictoryTime`. It is an action and stands after `=>`. It writes into `VictoryPlayer` and `VictoryType` and `VictoryTime`, so that must be the number or name of a goal. For example:

```per
(up-get-victory-data gl-winner gl-win-kind gl-win-time)
```

---

### 708

> **They ask:** How does nor work in .per files?

**Vitruvius:** `nor` is true when both of its facts are false. For more than two, nest an `or` inside it.

```per
(defrule
    (can-train pikeman)
    (nor (players-civ target-player aztec) (players-civ target-player mayan))
=>
    (train pikeman)
)
```

---

### 709

> **They ask:** How does my AI train the Mameluke and count its upgrades too?

**Vitruvius:** Use the line, `mameluke-line`. In it: Mameluke (`mameluke`, 282), Elite Mameluke (`elite-mameluke`, 556). They come from: Castle.

```per
(defrule
    (can-train mameluke-line)
    (unit-type-count-total mameluke-line < 15)
=>
    (train mameluke-line)
)
```

---

### 710

> **They ask:** What are the steps of direct unit control?

**Vitruvius:** Reset, find your own, set the focus player, find the enemy's, look how many were found, give the order. Every two seconds is often enough; a new order in each pass makes units stutter.

```per
(defconst gl-local 101)
(defconst gl-local-last 102)
(defconst gl-remote 103)
(defconst gl-remote-last 104)
(defconst t-order 1)

(defrule
    (true)
=>
    (enable-timer t-order 2)
    (disable-self)
)

(defrule
    (timer-triggered t-order)
    (unit-type-count archer-line >= 8)
    (strategic-number sn-target-player-number >= 1)
=>
    (up-full-reset-search)
    (up-modify-sn sn-focus-player-number s:= sn-target-player-number)
    (up-find-local c: archer-line c: 20)
    (up-find-remote c: villager-class c: 10)
    (up-get-search-state gl-local)
    (enable-timer t-order 2)
)

(defrule
    (up-compare-goal gl-local >= 8)
    (up-compare-goal gl-remote >= 1)
=>
    (up-target-objects 0 action-default -1 -1)
    (set-goal gl-local 0)
)
```

---

### 711

> **They ask:** May my AI build where it has not explored?

**Vitruvius:** Only with `sn-unexplored-construction` 1. Keep it for games in which the map is revealed from the start; otherwise it is seeing through the fog.

```per
#load-if-not-defined REVEAL-NORMAL

(defrule
    (true)
=>
    (set-strategic-number sn-unexplored-construction 1)
    (disable-self)
)

#end-if
```

---

### 712

> **They ask:** My limit does not work.
>
> ```per
> (defrule
>     (can-train spearman-line)
>     (unit-type-count-total < spearman-line 15)
> =>
>     (train spearman-line)
> )
> ```

**Vitruvius:** The name must stand before the comparison: first which unit, then `<`, then how many.

```per
(defrule
    (can-train spearman-line)
    (unit-type-count-total spearman-line < 15)
=>
    (train spearman-line)
)
```

---

### 713

> **They ask:** I wrote this the way I know from other languages. Mend it.
>
> ```per
> if (can-train(archer-line) && unit-type-count-total(archer-line) < 25) {
>     train(archer-line);
> }
> ```

**Vitruvius:** This language has no `if`, no braces and no `&&`. The conditions stand before `=>`, each in its own brackets, and they are joined by themselves.

```per
(defrule
    (can-train archer-line)
    (unit-type-count-total archer-line < 25)
=>
    (train archer-line)
)
```

---

### 714

> **They ask:** How do I log a number from a goal?

**Vitruvius:** `(up-log-data 0 "hands: %d" g: gl-hands)`. In DE the game must be started with LOGSYSTEMS=AIScript and VERBOSELOGGING.

```per
(defconst gl-hands 101)
(defconst t-log 1)

(defrule
    (true)
=>
    (enable-timer t-log 60)
    (disable-self)
)

(defrule
    (timer-triggered t-log)
=>
    (up-get-fact unit-type-count villager gl-hands)
    (up-log-data 0 "hands: %d" g: gl-hands)
    (enable-timer t-log 60)
)
```

---

### 715

> **They ask:** How do I call a stored group back for an order?

**Vitruvius:** `(up-set-group search-local c: 1)` puts its members on the local list. Empty the lists before it.

```per
(defconst gl-mid-x 101)
(defconst gl-mid-y 102)

(defrule
    (unit-type-count knight-line >= 10)
    (up-group-size c: 1 < 1)
=>
    (up-full-reset-search)
    (up-find-local c: knight-line c: 10)
    (up-create-group 0 0 c: 1)
)

(defrule
    (up-group-size c: 1 >= 8)
=>
    (up-get-point position-center gl-mid-x)
    (up-full-reset-search)
    (up-set-group search-local c: 1)
    (up-target-point gl-mid-x action-patrol -1 -1)
    (disable-self)
)
```

---

### 716

> **They ask:** How do I sort my search results, the weakest first?

**Vitruvius:** `(up-clean-search search-remote object-data-hitpoints search-order-asc)` sorts by any object data. With -1 in the middle it removes doubles instead; do that first, and never together with `search-order-none`. Long lists take time.

```per
(defconst object-data-hitpoints 10)
(defconst search-order-asc 1)
(defrule
    (military-population > 5)
    (strategic-number sn-target-player-number >= 1)
=>
    (up-full-reset-search)
    (up-modify-sn sn-focus-player-number s:= sn-target-player-number)
    (up-find-local c: archer-line c: 20)
    (up-find-remote c: infantry-class c: 20)
    (up-clean-search search-remote object-data-hitpoints search-order-asc)
    (up-set-target-object search-remote c: 0)
    (up-target-objects 1 action-default -1 -1)
)
```

---

### 717

> **They ask:** Should I use sn-number-wall-gates in a DE script?

**Vitruvius:** `sn-number-wall-gates` stands in the old lists of strategic numbers, but it has no effect in DE. The limit stands in the rule:

```per
(defrule
    (can-build-gate 1)
    (gate-count 1 < 3)
=>
    (build-gate 1)
)
```

---

### 718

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
>     (up-modify-flag gl-seen c:+ 2)
>     (up-modify-flag gl-seen c:+ 8)
>     (up-modify-flag gl-seen c:- 1)
> )
> ```

**Vitruvius:** 10. The flags 1, 2, 8 are raised and 1 is taken down again. Flag 2 is up.

---

### 719

> **They ask:** I set my variable at the top and it is refused.
>
> ```per
> (defrule
>     (true)
> =>
>     (defconst gl-wave 101)
>     (set-goal gl-wave 3)
>     (disable-self)
> )
> ```

**Vitruvius:** `defconst` stands outside of rules, and a goal is set by `set-goal`.

```per
(defconst gl-wave 101)

(defrule
    (true)
=>
    (set-goal gl-wave 3)
    (disable-self)
)
```

---

### 720

> **They ask:** How do I keep my AI from attacking in the first ten minutes?

**Vitruvius:** `sn-initial-attack-delay` 600 in seconds, with `sn-initial-attack-delay-type` 2, which says that only the clock counts. This is for attack groups; your own `attack-now` you hold back by `game-time`.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-initial-attack-delay 600)
    (set-strategic-number sn-initial-attack-delay-type 2)
    (disable-self)
)
```

---

### 721

> **They ask:** How do I clear event-detected after I have used it?

**Vitruvius:** With `acknowledge-event`. An AI Script Goal effect raises a flag that stays up, so `event-detected` is true in every pass until this action takes the flag down.

```per
(defrule
    (event-detected trigger 5)
=>
    (acknowledge-event trigger 5)
    (chat-to-all "The signal fire is lit.")
)
```

---

### 722

> **They ask:** The position is never right.
>
> ```per
> (defconst gl-spot-x 7)
> (defconst gl-spot-y 8)
> (defrule
>     (current-age >= castle-age)
> =>
>     (up-get-point position-center gl-spot-x)
>     (up-send-flare gl-spot-x)
>     (disable-self)
> )
> ```

**Vitruvius:** A position needs two extended goals in a row, and those begin at 41.

```per
(defconst gl-spot-x 101)
(defconst gl-spot-y 102)

(defrule
    (current-age >= castle-age)
=>
    (up-get-point position-center gl-spot-x)
    (up-send-flare gl-spot-x)
    (disable-self)
)
```

---

### 723

> **They ask:** What is the exact form of `up-attacker-class`?

**Vitruvius:** Two: `compareOp` and `ClassId`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-attacker-class == archery-class)
```

---

### 724

> **They ask:** My timer never goes off. The rule is (true) => (enable-timer 1 60).

**Vitruvius:** That rule starts it anew in every pass, so it never comes to its end. Add `(disable-self)`, or ask that the timer is not running.

```per
(defconst t-wave 1)

(defrule
    (true)
=>
    (enable-timer t-wave 60)
    (disable-self)
)

(defrule
    (timer-triggered t-wave)
=>
    (attack-now)
    (enable-timer t-wave 240)
)
```

---

### 725

> **They ask:** What does can-research check?

**Vitruvius:** The condition `(can-research ri-loom)`. It asks for the civilization, the age, the free resources and a building with nothing in its queue. Technologies begin with `ri-`, but the ages do not.

```per
(defrule
    (can-research ri-loom)
    (unit-type-count villager >= 15)
=>
    (research ri-loom)
)
```

---

### 726

> **They ask:** I keep mixing up the parameters of `set-strategic-number`. Which come in which place?

**Vitruvius:** Two: `SnId` and `Value`. It is an action and stands after `=>`. For example:

```per
(set-strategic-number sn-maximum-town-size 24)
```

---

### 727

> **They ask:** How do I make my army hold the middle in King of the Hill?

**Vitruvius:** `sn-gather-idle-soldiers-at-center` 1: all idle and retreating soldiers go to the middle of the map.

```per
(defrule
    (military-population >= 10)
=>
    (set-strategic-number sn-gather-idle-soldiers-at-center 1)
    (disable-self)
)
```

---

### 728

> **They ask:** How do I attack once I have 40 soldiers?

**Vitruvius:** `(military-population >= 40)`, with the attack on a timer, so that it is not ordered anew in every pass. It also counts ships of war and transports, but no king.

```per
(defconst t-march 1)

(defrule
    (true)
=>
    (enable-timer t-march 60)
    (disable-self)
)

(defrule
    (timer-triggered t-march)
    (military-population >= 40)
=>
    (attack-now)
    (enable-timer t-march 240)
)
```

---

### 729

> **They ask:** Which fact asks for an enemy's civilization?

**Vitruvius:** `(players-civ any-enemy gothic)`, with the same names as `civ-selected`.

```per
(defrule
    (players-civ any-enemy gothic)
    (can-train archer-line)
    (unit-type-count-total archer-line < 40)
=>
    (train archer-line)
)
```

---

### 730

> **They ask:** What is Crop Rotation called in a .per file?

**Vitruvius:** The name is `ri-crop-rotation` (technology 12, Mill, from the Imperial Age on).

```per
(defrule
    (can-research ri-crop-rotation)
=>
    (research ri-crop-rotation)
)
```

---

### 731

> **They ask:** How do I send one player a random sentence from the language files?

**Vitruvius:** `(chat-to-player-using-range 1 22322 1)`: the player, the first sentence, and how many.

```per
(defrule
    (player-in-game 1)
    (current-age >= imperial-age)
=>
    (chat-to-player-using-range 1 22322 1)
    (disable-self)
)
```

---

### 732

> **They ask:** Why is the building rule refused?
>
> ```per
> (defrule
>     (can-train stable)
>     (unit-type-count-total stable < 2)
> =>
>     (build stable)
> )
> ```

**Vitruvius:** `build` is asked for, but the condition is that of a unit. Buildings have `can-build` and `building-type-count-total`.

```per
(defrule
    (can-build stable)
    (building-type-count-total stable < 2)
=>
    (build stable)
)
```

---

### 733

> **They ask:** What is the exact form of `chat-to-all-using-range`?

**Vitruvius:** Two: `LanguageId` and `Value`. It is an action and stands after `=>`. For example:

```per
(chat-to-all-using-range 22322 1)
```

---

### 734

> **They ask:** What is Elite Throwing Axeman called in a .per file?

**Vitruvius:** The name is `ri-elite-throwing-axeman` (technology 363, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-throwing-axeman)
=>
    (research ri-elite-throwing-axeman)
)
```

---

### 735

> **They ask:** What is the exact form of `current-age-time`?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(current-age-time >= 180)
```

---

### 736

> **They ask:** What is Double-Bit Axe called in a .per file?

**Vitruvius:** The name is `ri-double-bit-axe` (technology 202, Lumber Camp, from the Feudal Age on).

```per
(defrule
    (can-research ri-double-bit-axe)
=>
    (research ri-double-bit-axe)
)
```

---

### 737

> **They ask:** How do I give a name to a number in my AI?

**Vitruvius:** `(defconst name value)`, outside of rules and above the place where the name is used. The value is one whole number from -32768 to 32767, or a text in quotes, and never a sum. It cannot change during the game: for that there are goals.

```per
(defconst most-farms 12)

(defrule
    (can-build farm)
    (building-type-count-total farm < most-farms)
=>
    (build farm)
)
```

---

### 738

> **They ask:** Which word holds the whole line of the Tiger Cavalry in an AI script?

**Vitruvius:** Use the line, `tiger-cavalry-line`. In it: Tiger Cavalry (`tiger-cavalry`, 1949), Elite Tiger Cavalry (`elite-tiger-cavalry`, 1951). They come from: Castle.

```per
(defrule
    (can-train tiger-cavalry-line)
    (unit-type-count-total tiger-cavalry-line < 15)
=>
    (train tiger-cavalry-line)
)
```

---

### 739

> **They ask:** Is there still food from berries in sight of my AI?

**Vitruvius:** `(up-gaia-type-count c: food > 0)` counts what it has seen and what is still there. It is rather slow. It does not find relics.

```per
(defrule
    (up-gaia-type-count c: gold < 1)
    (game-time > 1800)
    (can-build market)
    (building-type-count-total market < 1)
=>
    (build market)
)
```

---

### 740

> **They ask:** How many things does `military-population` take, and in which order?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(military-population >= 40)
```

---

[Next page](ai_guide_v1_06.md)
