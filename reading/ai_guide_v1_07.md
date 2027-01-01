# AI scripts: every command, the laws, mendings, and whole AIs, page 7 of 10

### 889

> **They ask:** How do I check whether a place has been explored?

**Vitruvius:** `(up-point-explored gl-spot-x != explored-no)`. The states are explored-no, explored-yes and explored-active, for what is in sight now. In DE give them a `defconst` first.

```per
(defconst explored-no 0)
(defconst gl-spot-x 101)
(defconst gl-spot-y 102)

(defrule
    (true)
=>
    (up-get-point position-center gl-spot-x)
    (disable-self)
)

(defrule
    (game-time > 300)
    (up-point-explored gl-spot-x == explored-no)
=>
    (set-strategic-number sn-number-explore-groups 1)
    (up-send-scout group-type-land-explore scout-center)
    (disable-self)
)
```

---

### 890

> **They ask:** Write the AI rule that researches Counterweights.

**Vitruvius:** The name is `ri-counterweights` (technology 454, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-counterweights)
=>
    (research ri-counterweights)
)
```

---

### 891

> **They ask:** Write the AI rule that researches Illumination.

**Vitruvius:** The name is `ri-illumination` (technology 233, Monastery, from the Imperial Age on).

```per
(defrule
    (can-research ri-illumination)
=>
    (research ri-illumination)
)
```

---

### 892

> **They ask:** What is the exact form of `housing-headroom`?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(housing-headroom < 5)
```

---

### 893

> **They ask:** My saved escrow stone is ignored by can-build. What do I use for the castle?

**Vitruvius:** `can-build-with-escrow` counts the escrowed resources too. But `build` itself spends only free ones, so release them in the same rule first.

```per
(defrule
    (can-build-with-escrow castle)
    (building-type-count-total castle < 1)
=>
    (release-escrow stone)
    (build castle)
)
```

---

### 894

> **They ask:** Write the AI rule that researches Bow Saw.

**Vitruvius:** The name is `ri-bow-saw` (technology 203, Lumber Camp, from the Castle Age on).

```per
(defrule
    (can-research ri-bow-saw)
=>
    (research ri-bow-saw)
)
```

---

### 895

> **They ask:** How do I check whether a unit can walk to a place?

**Vitruvius:** Make it the target object; `(up-path-distance gl-spot-x 0 < 65535)` is true if there is a way. 65535 means that it cannot be reached. Long ways cost much time to reckon, so ask seldom.

```per
(defconst gl-spot-x 101)
(defconst gl-spot-y 102)

(defrule
    (game-time > 30)
=>
    (up-get-point position-center gl-spot-x)
    (up-full-reset-search)
    (up-find-local c: villager-class c: 1)
    (up-set-target-object search-local c: 0)
    (disable-self)
)

(defrule
    (game-time > 31)
    (up-path-distance gl-spot-x 0 >= 65535)
=>
    (chat-to-allies "I cannot walk to the middle.")
    (disable-self)
)
```

---

### 896

> **They ask:** How does an AI script research Elite Gbeto?

**Vitruvius:** The name is `ri-elite-gbeto` (technology 567, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-gbeto)
=>
    (research ri-elite-gbeto)
)
```

---

### 897

> **They ask:** Which of my things is the enemy's siege shooting at?

**Vitruvius:** `(up-projectile-target projectile-siege == archery-class)` compares the class of the thing aimed at.

```per
(defrule
    (up-projectile-detected projectile-siege < 1000)
    (up-projectile-target projectile-siege == archery-class)
    (can-train knight-line)
=>
    (train knight-line)
)
```

---

### 898

> **They ask:** How does my AI train the Arambai and count its upgrades too?

**Vitruvius:** Use the line, `arambai-line`. In it: Arambai (`arambai`, 1126), Elite Arambai (`elite-arambai`, 1128). They come from: Castle.

```per
(defrule
    (can-train arambai-line)
    (unit-type-count-total arambai-line < 15)
=>
    (train arambai-line)
)
```

---

### 899

> **They ask:** What does (cheats-enabled) ask?

**Vitruvius:** Whether players may type cheat codes in this game. The `cc-` commands of an AI work in any case.

```per
(defrule
    (cheats-enabled)
=>
    (chat-to-all "I see that the laws are asleep today.")
    (disable-self)
)
```

---

### 900

> **They ask:** I keep mixing up the parameters of `cc-players-unit-count`. Which come in which place?

**Vitruvius:** Three: `PlayerNumber`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(cc-players-unit-count 1 < 5)
```

---

### 901

> **They ask:** Two rules want the same wood. Which one gets it?

**Vitruvius:** The one that stands higher, if both can pay. So put the more important first: villagers, then houses, then the rest. To save for something large, use escrow or a goal that holds the others back.

```per
(defrule
    (can-train villager)
    (unit-type-count-total villager < 60)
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
    (can-train militiaman-line)
    (unit-type-count-total militiaman-line < 6)
=>
    (train militiaman-line)
)
```

---

### 902

> **They ask:** How does an AI script research Guard Tower?

**Vitruvius:** The name is `ri-guard-tower` (technology 140, University, from the Castle Age on).

```per
(defrule
    (can-research ri-guard-tower)
=>
    (research ri-guard-tower)
)
```

---

### 903

> **They ask:** Which word holds the whole line of the Samurai in an AI script?

**Vitruvius:** Use the line, `samurai-line`. In it: Samurai (`samurai`, 291), Elite Samurai (`elite-samurai`, 560). They come from: Castle.

```per
(defrule
    (can-train samurai-line)
    (unit-type-count-total samurai-line < 15)
=>
    (train samurai-line)
)
```

---

### 904

> **They ask:** Write the AI rule that researches Siege Engineers.

**Vitruvius:** The name is `ri-siege-engineers` (technology 377, University, from the Imperial Age on).

```per
(defrule
    (can-research ri-siege-engineers)
=>
    (research ri-siege-engineers)
)
```

---

### 905

> **They ask:** The game says there is an error in this rule.
>
> ```per
> (defrule
>     (can-train camel-line)
>     (unit-type-count-total camel-line < 12)
>     (train camel-line)
> )
> ```

**Vitruvius:** The arrow `=>` between conditions and actions is missing.

```per
(defrule
    (can-train camel-line)
    (unit-type-count-total camel-line < 12)
=>
    (train camel-line)
)
```

---

### 906

> **They ask:** Write the AI rule that researches Elite Ratha.

**Vitruvius:** The name is `ri-elite-ratha` (technology 828, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-ratha)
=>
    (research ri-elite-ratha)
)
```

---

### 907

> **They ask:** How do I ask for the doctrine?

**Vitruvius:** `(doctrine 2)` is true if it is exactly 2. It is -1 at the start.

```per
(defrule
    (doctrine 2)
    (can-train knight-line)
    (unit-type-count-total knight-line < 10)
=>
    (train knight-line)
)
```

---

### 908

> **They ask:** Write the AI rule that researches Fereters.

**Vitruvius:** The name is `ri-fereters` (technology 921, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-fereters)
=>
    (research ri-fereters)
)
```

---

### 909

> **They ask:** What is the exact form of `up-filter-include`?

**Vitruvius:** Four: `CmdId`, `ActionId`, `OrderId` and `OnMainland`. It is an action and stands after `=>`. For example:

```per
(up-filter-include cmdid-military -1 -1 -1)
```

---

### 910

> **They ask:** Write the AI rule that researches Ballistas.

**Vitruvius:** The name is `ri-ballistas` (technology 883, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-ballistas)
=>
    (research ri-ballistas)
)
```

---

### 911

> **They ask:** What is the exact form of `up-get-signal`?

**Vitruvius:** Three: `typeOp`, `SignalId` and `Value`. It is an action and stands after `=>`. It writes into `Value`, so that must be the number or name of a goal. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-get-signal c: 4 gl-lit)
```

---

### 912

> **They ask:** How does an AI script research Chain Barding Armor?

**Vitruvius:** The name is `ri-chain-barding` (technology 82, Blacksmith, from the Castle Age on). Not `ri-chain-barding-armor`: the game keeps its own old word here.

```per
(defrule
    (can-research ri-chain-barding)
=>
    (research ri-chain-barding)
)
```

---

### 913

> **They ask:** How does an AI script research Imperial Camel [Rider]?

**Vitruvius:** The name is `ri-imperial-camel-rider` (technology 521, Stable, from the Imperial Age on).

```per
(defrule
    (can-research ri-imperial-camel-rider)
=>
    (research ri-imperial-camel-rider)
)
```

---

### 914

> **They ask:** Food is 500 and wood is 500. Does this rule speak?
>
> ```per
> (defrule
>     (or (food-amount > 200) (wood-amount > 200))
> =>
>     (chat-to-allies "Yes.")
> )
> ```

**Vitruvius:** Yes. The first fact is true, the second true, and `or` is true if at least one is.

---

### 915

> **They ask:** How does my AI train the Ratha (Ranged) and count its upgrades too?

**Vitruvius:** Use the line, `ratha-ranged-line`. In it: Ratha (Ranged) (`ratha-ranged`, 1759), Elite Ratha (Ranged) (`elite-ratha-ranged`, 1761). They come from: Castle. Mind the name of the first: it is `ratha-ranged`, not `ratha`.

```per
(defrule
    (can-train ratha-ranged-line)
    (unit-type-count-total ratha-ranged-line < 15)
=>
    (train ratha-ranged-line)
)
```

---

### 916

> **They ask:** Why does the game not know my goal?
>
> ```per
> (defrule
>     (true)
> =>
>     (set-goal gl-wave 3)
>     (disable-self)
> )
> ```

**Vitruvius:** The name must be defined, above the rule that uses it.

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

### 917

> **They ask:** enemy-buildings-in-town only says yes or no. How do I get the number?

**Vitruvius:** `(up-enemy-buildings-in-town > 2)` compares the number of enemy buildings in town that can be attacked.

```per
(defrule
    (up-enemy-buildings-in-town > 2)
    (strategic-number sn-maximum-town-size < 40)
=>
    (chat-to-allies "They are building in my town!")
    (disable-self)
)
```

---

### 918

> **They ask:** Write me the house rules for an AI that never gets housed, from the first minute to the late game.

**Vitruvius:** Three rules, each for its time: the larger the army, the earlier the next house is laid, and the more may be under way at once.

```per
(defrule
    (can-build house)
    (current-age == dark-age)
    (housing-headroom < 4)
    (population-headroom > 0)
    (up-pending-objects c: house < 1)
=>
    (build house)
)

(defrule
    (can-build house)
    (current-age == feudal-age)
    (housing-headroom < 7)
    (population-headroom > 0)
    (up-pending-objects c: house < 2)
=>
    (build house)
)

(defrule
    (can-build house)
    (current-age >= castle-age)
    (housing-headroom < 14)
    (population-headroom > 0)
    (up-pending-objects c: house < 3)
=>
    (build house)
)
```

---

### 919

> **They ask:** How many things does `up-get-object-target-data` take, and in which order?

**Vitruvius:** Two: `ObjectData` and `OutputGoalId`. It may stand on either side of `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. For example:

```per
(up-get-object-target-data object-data-id gl-prey)
```

---

### 920

> **They ask:** How do I get new town centers near wood or gold?

**Vitruvius:** `sn-town-center-placement` lets the town center be placed as another building would be, such as `lumber-camp` or `mining-camp`. 0 is the usual way.

```per
(defrule
    (current-age >= castle-age)
=>
    (set-strategic-number sn-town-center-placement mining-camp)
    (disable-self)
)
```

---

### 921

> **They ask:** How does an AI script research Man-at-Arms?

**Vitruvius:** The name is `ri-man-at-arms` (technology 222, Barracks, from the Feudal Age on).

```per
(defrule
    (can-research ri-man-at-arms)
=>
    (research ri-man-at-arms)
)
```

---

### 922

> **They ask:** I keep mixing up the parameters of `players-unit-count`. Which come in which place?

**Vitruvius:** Three: `PlayerNumber`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(players-unit-count any-enemy >= 50)
```

---

### 923

> **They ask:** How much stone does can-build-wall ask for?

**Vitruvius:** Enough for at least five pieces, without escrow. `can-afford-complete-wall` asks for the whole ring.

```per
(defrule
    (true)
=>
    (enable-wall-placement 2)
    (disable-self)
)

(defrule
    (can-build-wall 2 palisade-wall)
    (game-time > 300)
=>
    (build-wall 2 palisade-wall)
)
```

---

### 924

> **They ask:** I keep mixing up the parameters of `up-set-indirect-goal`. Which come in which place?

**Vitruvius:** Four: `typeOp`, `GoalId`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-set-indirect-goal g: gl-index c: 7)
```

---

### 925

> **They ask:** How does my AI train the Hussite Wagon and count its upgrades too?

**Vitruvius:** Use the line, `hussite-wagon-line`. In it: Hussite Wagon (`hussite-wagon`, 1704), Elite Hussite Wagon (`elite-hussite-wagon`, 1706). They come from: Castle.

```per
(defrule
    (can-train hussite-wagon-line)
    (unit-type-count-total hussite-wagon-line < 15)
=>
    (train hussite-wagon-line)
)
```

---

### 926

> **They ask:** Read every 10 seconds from 0 to 60: how often does this speak?
>
> ```per
> (defconst t-bell 1)
>
> (defrule
>     (true)
> =>
>     (enable-timer t-bell 30)
>     (disable-self)
> )
>
> (defrule
>     (timer-triggered t-bell)
> =>
>     (chat-to-allies "Ding.")
> )
> ```

**Vitruvius:** 4 times, at 30, 40, 50, 60. Nobody starts the timer again or disables it, so it stays triggered and the rule fires in every pass from second 30 on. Add `(enable-timer t-bell 30)` or `(disable-timer t-bell)` to that rule.

---

### 927

> **They ask:** How does an AI script research Elite Serjeant?

**Vitruvius:** The name is `ri-elite-serjeant` (technology 753, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-serjeant)
=>
    (research ri-elite-serjeant)
)
```

---

### 928

> **They ask:** I raised sn-minimum-town-size, and the houses still stand close to the town center. Why?

**Vitruvius:** `sn-minimum-town-size` counts for towers alone: it is the least distance at which `build` puts them from the first town center, 12 at the start. Houses and barracks are placed anywhere inside `sn-maximum-town-size`, except for the four tiles round a town center, which are kept for farms.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-minimum-town-size 16)
    (set-strategic-number sn-maximum-town-size 24)
    (disable-self)
)
```

---

### 929

> **They ask:** What do `gl-part` and `gl-share` hold?
>
> ```per
> (defconst gl-part 101)
> (defconst gl-share 102)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-part 45)
>     (set-goal gl-share 45)
>     (up-modify-goal gl-part c:%* 50)
>     (up-modify-goal gl-share c:%/ 60)
>     (disable-self)
> )
> ```

**Vitruvius:** `gl-part` 22: 50 percent of 45, cut to a whole number. `gl-share` 75: so many percent of 60 are 45.

---

### 930

> **They ask:** What are strategic numbers, and how do I change one?

**Vitruvius:** They are the levers of the AI's built-in habits: how many gather food, how large the town may be, how many attack. `(set-strategic-number sn-maximum-town-size 24)` sets one. It stays until you change it, so a rule with `(disable-self)` is enough.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-maximum-town-size 24)
    (set-strategic-number sn-cap-civilian-builders 200)
    (disable-self)
)
```

---

### 931

> **They ask:** Write the AI rule that researches Nomads.

**Vitruvius:** The name is `ri-nomads` (technology 487, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-nomads)
=>
    (research ri-nomads)
)
```

---

### 932

> **They ask:** What is the exact form of `population`?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(population >= 100)
```

---

### 933

> **They ask:** Food is 500 and wood is 50. Does this rule speak?
>
> ```per
> (defrule
>     (or (food-amount > 200) (wood-amount > 200))
> =>
>     (chat-to-allies "Yes.")
> )
> ```

**Vitruvius:** Yes. The first fact is true, the second false, and `or` is true if at least one is.

---

### 934

> **They ask:** How does my AI train the Woad Raider and count its upgrades too?

**Vitruvius:** Use the line, `woad-raider-line`. In it: Woad Raider (`woad-raider`, 232), Elite Woad Raider (`elite-woad-raider`, 534). They come from: Castle.

```per
(defrule
    (can-train woad-raider-line)
    (unit-type-count-total woad-raider-line < 15)
=>
    (train woad-raider-line)
)
```

---

### 935

> **They ask:** I set sn-percent-civilian-gatherers in my AI and nothing changes. Why?

**Vitruvius:** `sn-percent-civilian-gatherers` stands in the old lists of strategic numbers, but it has no effect in DE. All villagers without other work gather anyway; what they gather is set so:

```per
(defrule
    (true)
=>
    (set-strategic-number sn-food-gatherer-percentage 50)
    (set-strategic-number sn-wood-gatherer-percentage 30)
    (set-strategic-number sn-gold-gatherer-percentage 20)
    (disable-self)
)
```

---

### 936

> **They ask:** What is the exact form of `up-add-object-by-id`?

**Vitruvius:** Three: `SearchSource`, `typeOp` and `Id`. It may stand on either side of `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-add-object-by-id search-local g: gl-who)
```

---

### 937

> **They ask:** What is the exact form of `up-players-in-game`?

**Vitruvius:** Three: `PlayerStance`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-players-in-game enemy == 1)
```

---

### 938

> **They ask:** Which directive loads code when a symbol is absent?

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

### 939

> **They ask:** I want this to count up, but what does `gl-sum` hold after 5 passes?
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
>     (up-modify-goal gl-sum c:+ 2)
> )
> ```

**Vitruvius:** 2, and it will never be more: the first rule has no `(disable-self)`, so it sets 0 anew in every pass. End it with `(disable-self)`, and after 5 passes you have 10.

---

### 940

> **They ask:** How do I count all my finished buildings?

**Vitruvius:** `building-count`. Foundations are left out, and so are walls, gates and what stood there at the start, such as the first town center. Farms are counted.

```per
(defrule
    (building-count > 60)
=>
    (set-strategic-number sn-maximum-town-size 36)
    (disable-self)
)
```

---

### 941

> **They ask:** It is the Feudal Age. Which messages appear in this pass?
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

### 942

> **They ask:** Can an AI play a taunt sound?

**Vitruvius:** `(taunt 30)`. Only allies get it, and another AI can hear it with `taunt-detected`. Let it happen once or on a timer.

```per
(defrule
    (current-age >= castle-age)
=>
    (taunt 30)
    (disable-self)
)
```

---

### 943

> **They ask:** I wrote (up-modify-goal gl-sum + 5) and get an error.

**Vitruvius:** They say what the next word is: `c:` a plain number or a name for one, `g:` a goal whose value is meant, `s:` a strategic number. Arithmetic always needs one: `c:+ 5`. In a comparison `c:` may be left out.

```per
(defconst gl-sum 101)
(defconst gl-more 102)

(defrule
    (true)
=>
    (set-goal gl-sum 10)
    (set-goal gl-more 7)
    (up-modify-goal gl-sum c:+ 5)
    (up-modify-goal gl-sum g:+ gl-more)
    (disable-self)
)
```

---

### 944

> **They ask:** How do I send a message to player 1 alone?

**Vitruvius:** `(chat-to-player 1 "...")`. It also takes `any-ally`, `this-any-enemy` and the like.

```per
(defrule
    (player-human 1)
    (game-time > 20)
=>
    (chat-to-player 1 "This is between you and me.")
    (disable-self)
)
```

---

### 945

> **They ask:** Where does (build house) put the house? Can I choose the spot?

**Vitruvius:** Somewhere by chance within `sn-maximum-town-size` of the main town center. Mills go to food, lumber camps to trees, mining camps to gold or stone, farms round town centers and mills, docks to water, towers to hills. For a place of your own there are `up-build` with `place-control` and `up-build-line`.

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

### 946

> **They ask:** I keep mixing up the parameters of `up-reset-building`. Which come in which place?

**Vitruvius:** Three: `Option`, `typeOp` and `BuildingId`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-reset-building 1 c: barracks)
```

---

### 947

> **They ask:** My rule with (timer-triggered 5) never fires.

**Vitruvius:** Probably nothing starts the timer. All timers sleep at first, and some other rule must call `enable-timer` with the same number.

```per
(defconst t-first 5)

(defrule
    (true)
=>
    (enable-timer t-first 600)
    (disable-self)
)

(defrule
    (timer-triggered t-first)
=>
    (disable-timer t-first)
    (set-strategic-number sn-number-attack-groups 2)
)
```

---

### 948

> **They ask:** What is Thumb Ring called in a .per file?

**Vitruvius:** The name is `ri-thumb-ring` (technology 437, Archery Range, from the Castle Age on).

```per
(defrule
    (can-research ri-thumb-ring)
=>
    (research ri-thumb-ring)
)
```

---

### 949

> **They ask:** How does an AI script research Elite Caravel?

**Vitruvius:** The name is `ri-elite-caravel` (technology 597, Dock, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-caravel)
=>
    (research ri-elite-caravel)
)
```

---

### 950

> **They ask:** How do I copy one goal into another?

**Vitruvius:** `(up-modify-goal gl-sum c:+ 5)` adds, and `(up-modify-goal gl-sum g:= gl-other)` copies. The letter before the sign tells what follows: `c:` a number, `g:` a goal, `s:` a strategic number.

```per
(defconst gl-sum 101)
(defconst gl-other 102)

(defrule
    (true)
=>
    (set-goal gl-other 20)
    (up-modify-goal gl-sum g:= gl-other)
    (up-modify-goal gl-sum c:+ 5)
    (disable-self)
)
```

---

### 951

> **They ask:** The unit alone is not enough, it seems.
>
> ```per
> (defrule
>     (up-can-train trebuchet)
>     (unit-type-count-total trebuchet < 5)
> =>
>     (up-train trebuchet)
> )
> ```

**Vitruvius:** The `up-` form wants the escrow goal, or 0, and then `c:` before the unit.

```per
(defrule
    (up-can-train 0 c: trebuchet)
    (unit-type-count-total trebuchet < 5)
=>
    (up-train 0 c: trebuchet)
)
```

---

### 952

> **They ask:** My AI trains galleys in a lake where there is no enemy.

**Vitruvius:** `sn-dock-training-filter` 1 or 2 keeps docks from training ships that are useless in their water. 2 is the stricter one.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-dock-training-filter 2)
    (disable-self)
)
```

---

### 953

> **They ask:** Does food-amount include what I put into escrow?

**Vitruvius:** Yes, it is the whole store, free and escrowed together. That is why `(food-amount >= 800)` may be true while `can-research` still says no.

```per
(defrule
    (food-amount > 1200)
    (can-train villager)
    (unit-type-count-total villager < 100)
=>
    (train villager)
)
```

---

### 954

> **They ask:** build-wall does nothing. What did I forget?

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

### 955

> **They ask:** What is Inquisition called in a .per file?

**Vitruvius:** The name is `ri-inquisition` (technology 492, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-inquisition)
=>
    (research ri-inquisition)
)
```

---

### 956

> **They ask:** How do I ask whether I have found any enemy building yet?

**Vitruvius:** `(players-building-count any-enemy > 0)`. It counts only what the AI or its allies have seen, and includes foundations.

```per
(defrule
    (players-building-count any-enemy > 0)
=>
    (chat-to-allies "I have found them.")
    (disable-self)
)
```

---

### 957

> **They ask:** How many things does `up-get-point-contains` take, and in which order?

**Vitruvius:** Four: `Point`, `OutputGoalId`, `typeOp` and `ObjectId`. It may stand on either side of `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-get-point-contains gl-spot-x gl-thing c: gold-mine)
```

---

### 958

> **They ask:** How do I send a random taunt between 12 and 16?

**Vitruvius:** `(taunt-using-range 12 5)`: the first number is where the range begins, the second how many taunts it holds. 12 with 5 covers 12 to 16. Only allies get it.

```per
(defrule
    (town-under-attack)
=>
    (taunt-using-range 12 5)
    (disable-self)
)
```

---

### 959

> **They ask:** How do I send an amount that I have reckoned?

**Vitruvius:** `(up-tribute-to-player this-any-ally amount-food g: gl-gift)`. Here the good is an inner resource such as `amount-food`, and the amount may be a goal.

```per
(defconst gl-gift 101)

(defrule
    (building-type-count market >= 1)
    (food-amount > 1000)
    (taunt-detected any-ally 3)
=>
    (up-get-fact food-amount 0 gl-gift)
    (up-modify-goal gl-gift c:/ 4)
    (acknowledge-taunt this-any-ally 3)
    (up-tribute-to-player this-any-ally amount-food g: gl-gift)
)
```

---

### 960

> **They ask:** What is the exact form of `up-retask-gatherers`?

**Vitruvius:** Three: `Resource`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-retask-gatherers gold c: 5)
```

---

### 961

> **They ask:** I keep mixing up the parameters of `up-set-defense-priority`. Which come in which place?

**Vitruvius:** Four: `typeOp`, `BuildingId`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-set-defense-priority c: monastery c: 15000)
```

---

### 962

> **They ask:** How many things does `up-store-text` take, and in which order?

**Vitruvius:** Two: `typeOp` and `LanguageId`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-store-text c: 22322)
```

---

### 963

> **They ask:** What goes into set-author-email?

**Vitruvius:** One text in quotes, the address you want to give. It is kept in recorded games, where others can read it, so leave it out if you would rather not be found.

```per
(defrule
    (true)
=>
    (set-author-email "ai@example.com")
    (disable-self)
)
```

---

### 964

> **They ask:** My hunters follow deer to the other end of the map.

**Vitruvius:** Limit `sn-maximum-hunt-drop-distance`, to 30 for instance. -2 ends all hunting.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-maximum-hunt-drop-distance 30)
    (disable-self)
)
```

---

### 965

> **They ask:** How many things does `up-find-next-player` take, and in which order?

**Vitruvius:** Three: `PlayerStance`, `FindPlayerMethod` and `OutputGoalId`. It is an action and stands after `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. For example:

```per
(up-find-next-player enemy find-closest gl-enemy)
```

---

### 966

> **They ask:** Why does my second goal change when I read a position into the first?

**Vitruvius:** Because a position fills two goals in a row: x in the one you name, y in the next. Costs and search results fill four. Keep the following numbers free and give them names.

```per
(defconst gl-spot-x 110)
(defconst gl-spot-y 111)
(defconst gl-plan 112)

(defrule
    (true)
=>
    (up-get-point position-center gl-spot-x)
    (disable-self)
)
```

---

### 967

> **They ask:** Should I use sn-minimum-food in a DE script?

**Vitruvius:** `sn-minimum-food` stands in the old lists of strategic numbers, but it has no effect in DE. To keep a reserve, ask for more than the price:

```per
(defrule
    (can-train knight-line)
    (food-amount > 400)
    (unit-type-count-total knight-line < 10)
=>
    (train knight-line)
)
```

---

### 968

> **They ask:** How does an AI script research Eagle Warrior?

**Vitruvius:** The name is `ri-eagle-warrior` (technology 384, Barracks, from the Castle Age on).

```per
(defrule
    (can-research ri-eagle-warrior)
=>
    (research ri-eagle-warrior)
)
```

---

### 969

> **They ask:** How do I make my AI save up for the Castle Age?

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

### 970

> **They ask:** My AI builds one thing after the other. Can it build several at once?

**Vitruvius:** Yes, with `sn-enable-new-building-system` 1. Set it once, at the very top, while nothing is being built yet.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-enable-new-building-system 1)
    (disable-self)
)
```

---

### 971

> **They ask:** How does an AI script research Elite Magyar Huszar?

**Vitruvius:** The name is `ri-elite-magyar-huszar` (technology 472, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-magyar-huszar)
=>
    (research ri-elite-magyar-huszar)
)
```

---

### 972

> **They ask:** What is Cilician Fleet called in a .per file?

**Vitruvius:** The name is `ri-cilician-fleet` (technology 922, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-cilician-fleet)
=>
    (research ri-cilician-fleet)
)
```

---

### 973

> **They ask:** How do I choose where my AI puts a building?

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

### 974

> **They ask:** How many things does `attack-warboat-count` take, and in which order?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(attack-warboat-count < 1)
```

---

### 975

> **They ask:** I keep mixing up the parameters of `up-compare-sn`. Which come in which place?

**Vitruvius:** Three: `GoalId`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-compare-sn sn-target-player-number g:!= gl-enemy)
```

---

### 976

> **They ask:** I keep mixing up the parameters of `up-ungarrison`. Which come in which place?

**Vitruvius:** Two: `typeOp` and `ObjectId`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-ungarrison c: town-center)
```

---

### 977

> **They ask:** I want one of three openings at random. How?

**Vitruvius:** `(generate-random-number 3)` rolls 1, 2 or 3, and `random-number` reads the last roll. Roll once, and give the other rules a goal to tell them when. Never pass a number below 1: that crashes the game. In the first seconds of the game the rolls are poor.

```per
(defconst gl-opening 101)

(defrule
    (game-time > 10)
=>
    (generate-random-number 3)
    (up-get-fact random-number 0 gl-opening)
    (disable-self)
)
```

---

### 978

> **They ask:** How do I keep my monks at home when attack-now sends the army?

**Vitruvius:** In DE `(fe-exclude-from-attack-group c: monk)` leaves that type out of `attack-now` and attack groups, until the list is reset.

```per
(defrule
    (true)
=>
    (fe-exclude-from-attack-group c: monk)
    (disable-self)
)
```

---

### 979

> **They ask:** Why must or have exactly two facts?

**Vitruvius:** The language knows no longer form. `and`, `or`, `nand`, `nor`, `xor`, `xnor` take two and `not` takes one. More are nested: `(or (a) (or (b) (c)))`.

```per
(defrule
    (can-train villager)
    (or (current-age == dark-age) (or (food-amount > 600) (unit-type-count-total villager < 40)))
=>
    (train villager)
)
```

---

### 980

> **They ask:** Write the rules for lumber camps, mining camps and mills, so that my villagers never walk far.

**Vitruvius:** Each camp is ordered when the nearest resource lies too far from a drop-off place, and only if none of its kind is already on the way. 255 means "out of reach".

```per
(defrule
    (true)
=>
    (set-strategic-number sn-camp-max-distance 30)
    (set-strategic-number sn-mill-max-distance 25)
    (set-strategic-number sn-dropsite-separation-distance 3)
    (disable-self)
)

(defrule
    (can-build lumber-camp)
    (resource-found wood)
    (dropsite-min-distance wood > 3)
    (dropsite-min-distance wood < 255)
    (up-pending-objects c: lumber-camp < 1)
    (building-type-count-total lumber-camp < 8)
=>
    (build lumber-camp)
)

(defrule
    (can-build mining-camp)
    (resource-found gold)
    (current-age >= feudal-age)
    (dropsite-min-distance gold > 4)
    (dropsite-min-distance gold < 255)
    (up-pending-objects c: mining-camp < 1)
    (building-type-count-total mining-camp < 6)
=>
    (build mining-camp)
)

(defrule
    (can-build mining-camp)
    (resource-found stone)
    (strategic-number sn-stone-gatherer-percentage > 0)
    (dropsite-min-distance stone > 4)
    (dropsite-min-distance stone < 255)
    (up-pending-objects c: mining-camp < 1)
    (building-type-count-total mining-camp < 6)
=>
    (build mining-camp)
)

(defrule
    (can-build mill)
    (resource-found food)
    (building-type-count-total mill < 1)
=>
    (build mill)
)
```

---

### 981

> **They ask:** How can an AI build a row of palisades between two points?

**Vitruvius:** `(up-build-line gl-from-x gl-to-x c: palisade-wall)` builds from one point to the other. For one tile give the same point twice. Gates and town centers need their foundation names, such as `town-center-foundation`.

```per
(defconst gl-from-x 101)
(defconst gl-from-y 102)
(defconst gl-to-x 103)
(defconst gl-to-y 104)

(defrule
    (wood-amount > 200)
    (game-time > 120)
=>
    (up-get-point position-self gl-from-x)
    (up-copy-point gl-to-x gl-from-x)
    (up-modify-goal gl-from-x c:+ 12)
    (up-modify-goal gl-to-x c:+ 12)
    (up-modify-goal gl-to-y c:+ 8)
    (up-bound-point gl-from-x gl-from-x)
    (up-bound-point gl-to-x gl-to-x)
    (up-build-line gl-from-x gl-to-x c: palisade-wall)
    (disable-self)
)
```

---

### 982

> **They ask:** Does it need more than this?
>
> ```per
> (defrule
>     (wood-amount > 400)
> =>
>     (build siege-workshop)
> )
> ```

**Vitruvius:** Yes: without `can-build` the order may block the queue of this building, and without a count it is given for ever.

```per
(defrule
    (can-build siege-workshop)
    (building-type-count-total siege-workshop < 2)
=>
    (build siege-workshop)
)
```

---

### 983

> **They ask:** How does an AI script research Arrowslits?

**Vitruvius:** The name is `ri-arrowslits` (technology 608, University, from the Imperial Age on).

```per
(defrule
    (can-research ri-arrowslits)
=>
    (research ri-arrowslits)
)
```

---

### 984

> **They ask:** Is there one command that frees everything in escrow?

**Vitruvius:** `(up-release-escrow)` sets all four to 0 at once.

```per
(defrule
    (town-under-attack)
    (military-population < 5)
=>
    (up-release-escrow)
)
```

---

### 985

> **They ask:** Suppose the script is read every 20 seconds, at 0, 20, 40 and so on up to 200. At which seconds does it speak?
>
> ```per
> (defconst t-bell 1)
>
> (defrule
>     (true)
> =>
>     (enable-timer t-bell 60)
>     (disable-self)
> )
>
> (defrule
>     (timer-triggered t-bell)
> =>
>     (chat-to-allies "Ding.")
>     (enable-timer t-bell 60)
> )
> ```

**Vitruvius:** At 60, 120, 180. The timer runs 60 seconds and is heard at the first pass after that; then it starts anew from that moment.

---

### 986

> **They ask:** What is the exact form of `up-enemy-buildings-in-town`?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-enemy-buildings-in-town > 2)
```

---

### 987

> **They ask:** How do I let the AI say one of several lines at random?

**Vitruvius:** `(chat-to-all-using-range 22322 1)`: first number, then how many sentences from there. They must lie in a row in the language files. For lines of your own, roll with `generate-random-number` and give each its rule.

```per
(defrule
    (current-age >= castle-age)
=>
    (chat-to-all-using-range 22322 1)
    (disable-self)
)
```

---

### 988

> **They ask:** How do I place a building on one exact tile?

**Vitruvius:** `(up-build-line gl-from-x gl-to-x c: palisade-wall)` builds from one point to the other. For one tile give the same point twice. Gates and town centers need their foundation names, such as `town-center-foundation`.

```per
(defconst gl-from-x 101)
(defconst gl-from-y 102)
(defconst gl-to-x 103)
(defconst gl-to-y 104)

(defrule
    (wood-amount > 200)
    (game-time > 120)
=>
    (up-get-point position-self gl-from-x)
    (up-copy-point gl-to-x gl-from-x)
    (up-modify-goal gl-from-x c:+ 12)
    (up-modify-goal gl-to-x c:+ 12)
    (up-modify-goal gl-to-y c:+ 8)
    (up-bound-point gl-from-x gl-from-x)
    (up-bound-point gl-to-x gl-to-x)
    (up-build-line gl-from-x gl-to-x c: palisade-wall)
    (disable-self)
)
```

---

### 989

> **They ask:** How does an AI script research Two-Man Saw?

**Vitruvius:** The name is `ri-two-man-saw` (technology 221, Lumber Camp, from the Imperial Age on).

```per
(defrule
    (can-research ri-two-man-saw)
=>
    (research ri-two-man-saw)
)
```

---

### 990

> **They ask:** How many things does `up-enemy-villagers-in-town` take, and in which order?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-enemy-villagers-in-town > 1)
```

---

### 991

> **They ask:** Does upper and lower case matter in a .per file?

**Vitruvius:** Write everything in small letters, as the game's words are; only the symbols after `#load-if-defined` are in capitals, such as `DEATH-MATCH`.

---

### 992

> **They ask:** My AI answers the scenario's trigger over and over. How do I stop it?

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

### 993

> **They ask:** Can I tell apart enemy builders from lumberjacks in my town?

**Vitruvius:** `(up-villager-type-in-town c: villager-builder > 0)` counts one profession. `villager-builder` is one of the villager sets.

```per
(defrule
    (up-villager-type-in-town c: villager-builder > 0)
    (current-age <= feudal-age)
=>
    (set-strategic-number sn-number-civilian-militia 6)
    (set-strategic-number sn-allow-civilian-offense 1)
)
```

---

### 994

> **They ask:** What is wrong here?
>
> ```per
> (defrule
>     (can-train knight-line
>     (unit-type-count-total knight-line < 20)
> =>
>     (train knight-line)
> )
> ```

**Vitruvius:** A bracket is missing at the end of the first condition.

```per
(defrule
    (can-train knight-line)
    (unit-type-count-total knight-line < 20)
=>
    (train knight-line)
)
```

---

### 995

> **They ask:** My attackers march past enemy soldiers and are cut down. What helps?

**Vitruvius:** `sn-enable-patrol-attack` 1: men who march to a far target turn on enemies they see on the way.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-enable-patrol-attack 1)
    (disable-self)
)
```

---

### 996

> **They ask:** What is Lechitic Legacy called in a .per file?

**Vitruvius:** The name is `ri-lechitic-legacy` (technology 783, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-lechitic-legacy)
=>
    (research ri-lechitic-legacy)
)
```

---

### 997

> **They ask:** How many things does `up-bound-precise-point` take, and in which order?

**Vitruvius:** Four: `Point`, `Option`, `typeOp` and `Value`. It is an action and stands after `=>`. It writes into `Point`, so that must be the number or name of a goal. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-bound-precise-point gl-spot-x 0 c: 5)
```

---

### 998

> **They ask:** I want my AI to taunt its enemies, and only them.

**Vitruvius:** `(chat-to-enemies "...")`.

```per
(defrule
    (military-population > 50)
=>
    (chat-to-enemies "Fifty blades, and each has your name on it.")
    (disable-self)
)
```

---

### 999

> **They ask:** How far from the town center may lumber camps and mining camps stand?

**Vitruvius:** As far as `sn-camp-max-distance`, 25 at first. `sn-lumber-camp-max-distance` and `sn-mining-camp-max-distance` go before it, if they are not 0.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-camp-max-distance 30)
    (disable-self)
)
```

---

### 1000

> **They ask:** My town center trains one villager at a time and idles between two. How do I queue more?

**Vitruvius:** `sn-enable-training-queue` is how many units may wait behind the one in training, up to 15. It binds resources, so 1 or 2 is enough.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-enable-training-queue 1)
    (disable-self)
)
```

---

### 1001

> **They ask:** How do I find the point halfway between me and the enemy?

**Vitruvius:** `(up-lerp-percent gl-spot-x gl-foe-x c: 50)` moves the first point half of the way to the second.

```per
(defconst gl-spot-x 101)
(defconst gl-spot-y 102)
(defconst gl-foe-x 103)
(defconst gl-foe-y 104)

(defrule
    (strategic-number sn-target-player-number >= 1)
=>
    (up-get-point position-self gl-spot-x)
    (up-get-point position-target gl-foe-x)
    (up-lerp-percent gl-spot-x gl-foe-x c: 50)
    (disable-self)
)
```

---

### 1002

> **They ask:** How do I find the point 12 tiles from my town toward the middle of the map?

**Vitruvius:** Put your town into the first point and the middle into the second: `(up-lerp-tiles gl-spot-x gl-mid-x c: 12)` moves the first 12 tiles toward the second. A negative number moves it away.

```per
(defconst gl-spot-x 101)
(defconst gl-spot-y 102)
(defconst gl-mid-x 103)
(defconst gl-mid-y 104)

(defrule
    (true)
=>
    (up-get-point position-self gl-spot-x)
    (up-get-point position-center gl-mid-x)
    (up-lerp-tiles gl-spot-x gl-mid-x c: 12)
    (up-bound-point gl-spot-x gl-spot-x)
    (disable-self)
)
```

---

### 1003

> **They ask:** Should I write (load "MyAI/army.per")?

**Vitruvius:** `(load "MyAI/army")`: folder and name, seen from the game's ai folder, without the ending `.per`. It stands between rules and never inside one, and it happens once, when the game starts. Files may load files up to 10 deep.

```per
(load "MyAI/names")
(load "MyAI/economy")
```

---

### 1004

> **They ask:** How many things does `shared-goal` take, and in which order?

**Vitruvius:** Two: `SharedGoalId` and `Value`. It is a condition and stands before `=>`. For example:

```per
(shared-goal 1 1)
```

---

### 1005

> **They ask:** I keep mixing up the parameters of `up-idle-unit-count`. Which come in which place?

**Vitruvius:** Three: `IdleType`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-idle-unit-count idle-type-villager > 5)
```

---

### 1006

> **They ask:** How many things does `up-train-site-ready` take, and in which order?

**Vitruvius:** Two: `typeOp` and `UnitId`. It is a condition and stands before `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-train-site-ready c: archer)
```

---

### 1007

> **They ask:** How do I know how many villagers stand idle?

**Vitruvius:** `(up-idle-unit-count idle-type-villager > 3)`. It works for trade carts, trade cogs and fishing ships too.

```per
(defrule
    (up-idle-unit-count idle-type-villager > 5)
    (can-build farm)
    (building-type-count-total farm < 30)
=>
    (build farm)
)
```

---

### 1008

> **They ask:** How many things does `cc-players-unit-type-count` take, and in which order?

**Vitruvius:** Four: `PlayerNumber`, `UnitId`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(cc-players-unit-type-count 0 ocean-fish-class > 0)
```

---

### 1009

> **They ask:** How do I send half of my fleet with attack-now?

**Vitruvius:** `sn-percent-attack-boats` 50. Soldiers and ships both go at the same `attack-now`.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-percent-attack-boats 50)
    (disable-self)
)
```

---

### 1010

> **They ask:** Which word holds the whole line of the Obuch in an AI script?

**Vitruvius:** Use the line, `obuch-line`. In it: Obuch (`obuch`, 1701), Elite Obuch (`elite-obuch`, 1703). They come from: Castle.

```per
(defrule
    (can-train obuch-line)
    (unit-type-count-total obuch-line < 15)
=>
    (train obuch-line)
)
```

---

### 1011

> **They ask:** Can enemies get a message from the language files?

**Vitruvius:** Yes: `(chat-to-enemies-using-id 22322)`. Enemies with another language read it in theirs.

```per
(defrule
    (military-population < 3)
    (current-age >= castle-age)
=>
    (chat-to-enemies-using-id 22322)
    (disable-self)
)
```

---

### 1012

> **They ask:** Somebody told me to set sn-auto-build-towers. Is that good advice?

**Vitruvius:** `sn-auto-build-towers` stands in the old lists of strategic numbers, but it has no effect in DE. A rule builds towers:

```per
(defrule
    (can-build watch-tower)
    (building-type-count-total tower-class < 4)
=>
    (build watch-tower)
)
```

---

### 1013

> **They ask:** How does my AI notice that a castle is shooting at it?

**Vitruvius:** `(up-projectile-detected projectile-castle < 2000)`: the milliseconds since such a missile was fired at you. Other kinds are town-center, watch-tower, bombard-tower, ship, siege, fortification and any.

```per
(defrule
    (up-projectile-detected projectile-castle < 2000)
    (unit-type-count battering-ram-line < 1)
=>
    (up-reset-attack-now)
    (up-retreat-now)
)
```

---

### 1014

> **They ask:** This number is unknown to the game.
>
> ```per
> (defrule
>     (true)
> =>
>     (set-strategic-number sn-max-town-size 24)
>     (disable-self)
> )
> ```

**Vitruvius:** There is no `sn-max-town-size`. The one you mean is `sn-maximum-town-size`.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-maximum-town-size 24)
    (disable-self)
)
```

---

### 1015

> **They ask:** Should I use sn-desired-number-docks in a DE script?

**Vitruvius:** `sn-desired-number-docks` stands in the old lists of strategic numbers, but it has no effect in DE. The number stands in the rule:

```per
(defrule
    (can-build dock)
    (building-type-count-total dock < 3)
=>
    (build dock)
)
```

---

### 1016

> **They ask:** Why is the building rule refused?
>
> ```per
> (defrule
>     (can-train siege-workshop)
>     (unit-type-count-total siege-workshop < 2)
> =>
>     (build siege-workshop)
> )
> ```

**Vitruvius:** `build` is asked for, but the condition is that of a unit. Buildings have `can-build` and `building-type-count-total`.

```per
(defrule
    (can-build siege-workshop)
    (building-type-count-total siege-workshop < 2)
=>
    (build siege-workshop)
)
```

---

### 1017

> **They ask:** How many things does `starting-resources` take, and in which order?

**Vitruvius:** Two: `compareOp` and `StartingResources`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(starting-resources >= high-resources)
```

---

### 1018

> **They ask:** It is the Castle Age. Which messages appear in this pass?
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

### 1019

> **They ask:** How do I make an AI lay farms in good time without wasting wood?

**Vitruvius:** It waits until sheep and berries are far, wants no idle farm, and raises the limit with each age.

```per
(defconst gl-most-farms 101)

(defrule
    (true)
=>
    (set-goal gl-most-farms 8)
    (disable-self)
)

(defrule
    (current-age >= feudal-age)
=>
    (set-goal gl-most-farms 16)
    (disable-self)
)

(defrule
    (current-age >= castle-age)
=>
    (set-goal gl-most-farms 32)
    (disable-self)
)

(defrule
    (can-build farm)
    (sheep-and-forage-too-far)
    (idle-farm-count < 1)
    (building-type-count-total farm g:< gl-most-farms)
    (up-pending-objects c: farm < 3)
=>
    (build farm)
)

(defrule
    (can-research ri-horse-collar)
    (building-type-count-total farm >= 4)
=>
    (research ri-horse-collar)
)

(defrule
    (can-research ri-heavy-plow)
    (building-type-count-total farm >= 8)
=>
    (research ri-heavy-plow)
)
```

---

### 1020

> **They ask:** Somebody told me to set sn-minimum-gold. Is that good advice?

**Vitruvius:** `sn-minimum-gold` stands in the old lists of strategic numbers, but it has no effect in DE. To keep a reserve, ask for more than the price:

```per
(defrule
    (can-train knight-line)
    (gold-amount > 400)
    (unit-type-count-total knight-line < 10)
=>
    (train knight-line)
)
```

---

### 1021

> **They ask:** Can an AI read what a player writes?

**Vitruvius:** Only the last word of his message: `up-store-player-chat` stores it, and `up-compare-text` looks for a text in it.

```per
(defconst word-peace "peace")

(defrule
    (game-time > 30)
=>
    (up-store-player-chat 1)
)

(defrule
    (up-compare-text c: word-peace >= 0)
=>
    (chat-to-player 1 "Peace? Ask your grandchildren.")
    (disable-self)
)
```

---

### 1022

> **They ask:** My rule orders (train knight-line) and asks for the count in the same pass. Is the new one counted?

**Vitruvius:** `unit-type-count-total` counts it once the order has been taken into the queue; do not build a plan on a change inside the same pass. Write rules that are right whenever they are read: "fewer than 10, so train one".

```per
(defrule
    (can-train knight-line)
    (unit-type-count-total knight-line < 10)
=>
    (train knight-line)
)
```

---

### 1023

> **They ask:** The goal should be at least that much.
>
> ```per
> (defconst gl-raids 101)
> (defrule
>     (goal gl-raids >= 5)
> =>
>     (attack-now)
>     (set-goal gl-raids 0)
> )
> ```

**Vitruvius:** `goal` asks only for an exact value and takes no sign. For "at least" there is `up-compare-goal`.

```per
(defconst gl-raids 101)

(defrule
    (up-compare-goal gl-raids >= 5)
=>
    (attack-now)
    (set-goal gl-raids 0)
)
```

---

### 1024

> **They ask:** How do I copy the state of a trigger event into a goal?

**Vitruvius:** `(up-get-event c: 7 gl-called)`. So you can compare it like any other goal instead of asking `event-detected`.

```per
(defconst gl-called 102)

(defrule
    (true)
=>
    (up-get-event c: 7 gl-called)
)

(defrule
    (up-compare-goal gl-called >= 1)
    (can-train spearman-line)
=>
    (train spearman-line)
)
```

---

### 1025

> **They ask:** How do I send all archers back to the castle?

**Vitruvius:** `(up-retreat-to castle c: archer-line)`: first the place, then who goes. If there are several castles, the game picks one of them.

```per
(defrule
    (building-type-count castle >= 1)
    (town-under-attack)
    (unit-type-count archer-line >= 5)
=>
    (up-retreat-to castle c: archer-line)
    (disable-self)
)
```

---

### 1026

> **They ask:** Should I use sn-number-defend-groups in a DE script?

**Vitruvius:** `sn-number-defend-groups` stands in the old lists of strategic numbers, but it has no effect in DE. Men without an attack group defend by themselves; how many answer an alarm is set so:

```per
(defrule
    (true)
=>
    (set-strategic-number sn-percent-enemy-sighted-response 100)
    (set-strategic-number sn-enemy-sighted-response-distance 40)
    (disable-self)
)
```

---

### 1027

> **They ask:** I set sn-desired-number-warships in my AI and nothing changes. Why?

**Vitruvius:** `sn-desired-number-warships` stands in the old lists of strategic numbers, but it has no effect in DE. The number stands in the rule:

```per
(defrule
    (can-train galley-line)
    (unit-type-count-total galley-line < 15)
=>
    (train galley-line)
)
```

---

### 1028

> **They ask:** Write rules that let my AI answer a human ally: taunt 3 asks for food, 4 for wood, 5 for gold, 31 for an attack.

**Vitruvius:** Each taunt is acknowledged in the rule that hears it, whether or not there is something to give. A market must stand for gifts.

```per
(defrule
    (building-type-count market >= 1)
    (food-amount >= 600)
    (taunt-detected any-human-ally 3)
=>
    (acknowledge-taunt this-any-human-ally 3)
    (tribute-to-player this-any-human-ally food 200)
)

(defrule
    (building-type-count market >= 1)
    (wood-amount >= 600)
    (taunt-detected any-human-ally 4)
=>
    (acknowledge-taunt this-any-human-ally 4)
    (tribute-to-player this-any-human-ally wood 200)
)

(defrule
    (building-type-count market >= 1)
    (gold-amount >= 600)
    (taunt-detected any-human-ally 5)
=>
    (acknowledge-taunt this-any-human-ally 5)
    (tribute-to-player this-any-human-ally gold 200)
)

(defrule
    (taunt-detected any-human-ally 3)
=>
    (acknowledge-taunt this-any-human-ally 3)
    (chat-to-player this-any-human-ally "My granaries are empty.")
)

(defrule
    (taunt-detected any-human-ally 4)
=>
    (acknowledge-taunt this-any-human-ally 4)
    (chat-to-player this-any-human-ally "I have no wood to spare.")
)

(defrule
    (taunt-detected any-human-ally 5)
=>
    (acknowledge-taunt this-any-human-ally 5)
    (chat-to-player this-any-human-ally "My purse is light.")
)

(defrule
    (taunt-detected any-human-ally 31)
=>
    (acknowledge-taunt this-any-human-ally 31)
    (attack-now)
    (chat-to-player this-any-human-ally "Ad arma! I march.")
)
```

---

### 1029

> **They ask:** My trade carts turn round at every enemy and lose their gold.

**Vitruvius:** `sn-disable-trade-evasion` 1 makes them keep to their road.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-disable-trade-evasion 1)
    (disable-self)
)
```

---

### 1030

> **They ask:** can-build town-center is true but nothing is built. What is missing?

**Vitruvius:** Stone, most likely: in DE that fact does not look at it. Ask for the stone yourself.

```per
(defrule
    (can-build town-center)
    (stone-amount >= 100)
    (building-type-count-total town-center < 3)
    (current-age >= castle-age)
=>
    (build town-center)
)
```

---

### 1031

> **They ask:** How many things does `up-can-build-line` take, and in which order?

**Vitruvius:** Four: `EscrowGoalId`, `Point`, `typeOp` and `BuildingId`. It is a condition and stands before `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-can-build-line 0 gl-spot-x c: watch-tower)
```

---

### 1032

> **They ask:** I wrote this the way I know from other languages. Mend it.
>
> ```per
> if (can-train(spearman-line) && unit-type-count-total(spearman-line) < 15) {
>     train(spearman-line);
> }
> ```

**Vitruvius:** This language has no `if`, no braces and no `&&`. The conditions stand before `=>`, each in its own brackets, and they are joined by themselves.

```per
(defrule
    (can-train spearman-line)
    (unit-type-count-total spearman-line < 15)
=>
    (train spearman-line)
)
```

---

### 1033

> **They ask:** How does my AI train the Monaspa and count its upgrades too?

**Vitruvius:** Use the line, `monaspa-line`. In it: Monaspa (`monaspa`, 1803), Elite Monaspa (`elite-monaspa`, 1805). They come from: Castle.

```per
(defrule
    (can-train monaspa-line)
    (unit-type-count-total monaspa-line < 15)
=>
    (train monaspa-line)
)
```

---

[Next page](ai_guide_v1_08.md)
