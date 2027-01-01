# AI scripts: every command, the laws, mendings, and whole AIs, page 8 of 10

### 1034

> **They ask:** The game says that object-data-hitpoints is not defined. It stands in every list!

**Vitruvius:** In DE several groups of words were left out of the game's own list: object data, object status, search order, explored states and the game types. Define those you use at the top of your file, with their numbers.

```per
(defconst object-data-hitpoints 10)

(defrule
    (unit-type-count knight-line >= 1)
    (game-time > 60)
=>
    (up-full-reset-search)
    (up-find-local c: knight-line c: 1)
    (up-set-target-object search-local c: 0)
)

(defrule
    (unit-type-count knight-line >= 1)
    (game-time > 61)
    (up-object-data object-data-hitpoints < 30)
=>
    (chat-to-allies "One of my knights is nearly done.")
    (disable-self)
)
```

---

### 1035

> **They ask:** The enemy took every relic. How does the AI find out?

**Vitruvius:** `(enemy-captured-relics)` is true when his team holds all of them. To go for the monasteries set `sn-special-attack-type1` to 1 and its influence above 0.

```per
(defrule
    (enemy-captured-relics)
=>
    (set-strategic-number sn-special-attack-type1 1)
    (set-strategic-number sn-special-attack-influence1 100)
    (set-strategic-number sn-percent-attack-soldiers 100)
    (disable-self)
)
```

---

### 1036

> **They ask:** How do I count the warships that are not in an attack?

**Vitruvius:** `defend-warboat-count`. It is `warboat-count` without the attackers.

```per
(defrule
    (defend-warboat-count < 3)
    (can-train galley-line)
=>
    (train galley-line)
)
```

---

### 1037

> **They ask:** How do I find out who attacked me and what was hit?

**Vitruvius:** `up-get-threat-data` fills four goals: milliseconds since the attack, the player, the class of the attacker and the class of the victim.

```per
(defconst gl-threat-time 101)
(defconst gl-threat-player 102)
(defconst gl-threat-source 103)
(defconst gl-threat-target 104)

(defrule
    (true)
=>
    (up-get-threat-data gl-threat-time gl-threat-player gl-threat-source gl-threat-target)
)

(defrule
    (up-compare-goal gl-threat-time < 5000)
    (up-compare-goal gl-threat-player >= 1)
    (up-compare-goal gl-threat-target == villager-class)
=>
    (up-modify-sn sn-target-player-number g:= gl-threat-player)
)
```

---

### 1038

> **They ask:** My villagers hide at every wolf. How do I stop it?

**Vitruvius:** `sn-disable-villager-garrison` 1: they ignore animals and hide only from enemies. 2 is the same, but only if there is room in a town center, and 3 never hides at all.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-disable-villager-garrison 1)
    (disable-self)
)
```

---

### 1039

> **They ask:** How do I write into the goal whose number stands in another goal?

**Vitruvius:** `(up-set-indirect-goal g: gl-index c: 7)` puts 7 into it.

```per
(defconst gl-index 101)
(defconst row-start 201)

(defrule
    (true)
=>
    (set-goal gl-index row-start)
    (up-set-indirect-goal g: gl-index c: 7)
    (up-modify-goal gl-index c:+ 1)
    (up-set-indirect-goal g: gl-index c: 9)
    (disable-self)
)
```

---

### 1040

> **They ask:** How do I find rams that have men inside?

**Vitruvius:** `(up-filter-garrison c: 1 c: -1)` finds only what holds at least one unit.

```per
(defrule
    (unit-type-count battering-ram-line >= 1)
=>
    (up-full-reset-search)
    (up-filter-garrison c: 1 c: -1)
    (up-find-local c: battering-ram-line c: 5)
    (disable-self)
)
```

---

### 1041

> **They ask:** Can I ask with player-resigned whether somebody lost?

**Vitruvius:** Only whether he resigned. Who lost in another way does not count, so use `(not (player-in-game 2))` for that.

```per
(defrule
    (player-resigned 2)
=>
    (chat-to-all "A wise man, player 2.")
    (disable-self)
)
```

---

### 1042

> **They ask:** Read every 20 seconds from 0 to 100: how often does this speak?
>
> ```per
> (defconst t-bell 1)
>
> (defrule
>     (true)
> =>
>     (enable-timer t-bell 40)
>     (disable-self)
> )
>
> (defrule
>     (timer-triggered t-bell)
> =>
>     (chat-to-allies "Ding.")
> )
> ```

**Vitruvius:** 4 times, at 40, 60, 80, 100. Nobody starts the timer again or disables it, so it stays triggered and the rule fires in every pass from second 40 on. Add `(enable-timer t-bell 40)` or `(disable-timer t-bell)` to that rule.

---

### 1043

> **They ask:** Can villagers gather deep sea fish with sn-allow-gathering-sea-fish-with-villagers?

**Vitruvius:** The number exists for that, but scripters report that it does not work in DE. Train fishing ships instead.

```per
(defrule
    (building-type-count dock >= 1)
    (can-train fishing-ship)
    (unit-type-count-total fishing-ship < 6)
=>
    (train fishing-ship)
)
```

---

### 1044

> **They ask:** Can the AI read a signal back?

**Vitruvius:** `(up-get-signal c: 4 gl-lit)` writes the value of signal 4 into a goal: 1 if it is raised.

```per
(defconst gl-lit 101)

(defrule
    (true)
=>
    (up-get-signal c: 4 gl-lit)
)

(defrule
    (goal gl-lit 1)
=>
    (set-strategic-number sn-percent-attack-soldiers 100)
)
```

---

### 1045

> **They ask:** How many things does `players-tribute` take, and in which order?

**Vitruvius:** Four: `PlayerNumber`, `Resource`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(players-tribute 1 gold >= 500)
```

---

### 1046

> **They ask:** I set sn-percent-soldier-attackers in my AI and nothing changes. Why?

**Vitruvius:** `sn-percent-soldier-attackers` stands in the old lists of strategic numbers, but it has no effect in DE. The working name is another:

```per
(defrule
    (true)
=>
    (set-strategic-number sn-percent-attack-soldiers 80)
    (disable-self)
)
```

---

### 1047

> **They ask:** How many units has player 1, through the fog?

**Vitruvius:** `(cc-players-unit-count 1 > 50)`. It cheats; in a normal game take `players-unit-count`.

```per
(defrule
    (cc-players-unit-count 1 < 5)
=>
    (chat-to-player 1 "Your host is broken. Yield.")
    (disable-self)
)
```

---

### 1048

> **They ask:** How many things does `current-age` take, and in which order?

**Vitruvius:** Two: `compareOp` and `Age`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(current-age >= feudal-age)
```

---

### 1049

> **They ask:** How does an AI script research Block Printing?

**Vitruvius:** The name is `ri-block-printing` (technology 230, Monastery, from the Imperial Age on).

```per
(defrule
    (can-research ri-block-printing)
=>
    (research ri-block-printing)
)
```

---

### 1050

> **They ask:** How do I put my trebuchets on stand ground?

**Vitruvius:** `(up-set-attack-stance trebuchet c: stance-stand-ground)`. The others are stance-aggressive, stance-defensive and stance-no-attack.

```per
(defrule
    (unit-type-count trebuchet >= 1)
=>
    (up-set-attack-stance trebuchet c: stance-stand-ground)
    (disable-self)
)
```

---

### 1051

> **They ask:** I keep mixing up the parameters of `can-build-wall-with-escrow`. Which come in which place?

**Vitruvius:** Two: `Perimeter` and `WallId`. It is a condition and stands before `=>`. For example:

```per
(can-build-wall-with-escrow 1 stone-wall)
```

---

### 1052

> **They ask:** How do I write "unless the town is under attack" in an AI rule?

**Vitruvius:** `(not (fact))`, with exactly one fact inside. There is no exclamation mark for this.

```per
(defrule
    (can-build mill)
    (building-type-count-total mill < 1)
    (not (town-under-attack))
=>
    (build mill)
)
```

---

### 1053

> **They ask:** I keep mixing up the parameters of `up-get-target-fact`. Which come in which place?

**Vitruvius:** Three: `FactId`, `FactParameter` and `OutputGoalId`. It may stand on either side of `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. For example:

```per
(up-get-target-fact military-population 0 gl-his)
```

---

### 1054

> **They ask:** How can my AI speak the player's own language?

**Vitruvius:** Use a sentence of the game by its number: `(chat-to-all-using-id 22322)`. Every player reads it in the language of their own game. 22322 is the famous "No wonder thou wert victorious!".

```per
(defrule
    (game-time > 1200)
    (military-population < 3)
    (civilian-population < 5)
=>
    (chat-to-all-using-id 22322)
    (resign)
)
```

---

### 1055

> **They ask:** Halfway through the game my AI suddenly scouts with fewer units. Why?

**Vitruvius:** Once `sn-percent-half-exploration` percent of the map are explored, 30 at first, the explorers are halved. 100 puts an end to that.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-percent-half-exploration 100)
    (disable-self)
)
```

---

### 1056

> **They ask:** How does an AI script research Elite Conquistador?

**Vitruvius:** The name is `ri-elite-conquistador` (technology 60, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-conquistador)
=>
    (research ri-elite-conquistador)
)
```

---

### 1057

> **They ask:** Write the AI rule that researches Elite Eagle Warrior.

**Vitruvius:** The name is `ri-elite-eagle-warrior` (technology 434, Barracks, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-eagle-warrior)
=>
    (research ri-elite-eagle-warrior)
)
```

---

### 1058

> **They ask:** The goal should be at least that much.
>
> ```per
> (defconst gl-plan 101)
> (defrule
>     (goal gl-plan >= 2)
> =>
>     (attack-now)
>     (set-goal gl-plan 0)
> )
> ```

**Vitruvius:** `goal` asks only for an exact value and takes no sign. For "at least" there is `up-compare-goal`.

```per
(defconst gl-plan 101)

(defrule
    (up-compare-goal gl-plan >= 2)
=>
    (attack-now)
    (set-goal gl-plan 0)
)
```

---

### 1059

> **They ask:** How does an AI script research Plate Mail Armor?

**Vitruvius:** The name is `ri-plate-mail` (technology 77, Blacksmith, from the Imperial Age on). Not `ri-plate-mail-armor`: the game keeps its own old word here.

```per
(defrule
    (can-research ri-plate-mail)
=>
    (research ri-plate-mail)
)
```

---

### 1060

> **They ask:** What is the exact form of `escrow-amount`?

**Vitruvius:** Three: `Resource`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(escrow-amount stone >= 650)
```

---

### 1061

> **They ask:** How does an AI script research Szlachta Privileges?

**Vitruvius:** The name is `ri-szlachta-privileges` (technology 782, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-szlachta-privileges)
=>
    (research ri-szlachta-privileges)
)
```

---

### 1062

> **They ask:** Can I write it like this?
>
> ```per
> (defrule
>     (true)
> =>
>     (set-strategic-number sn-maximum-town-size = 24)
>     (disable-self)
> )
> ```

**Vitruvius:** `set-strategic-number` takes the name and the value, with no sign between them.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-maximum-town-size 24)
    (disable-self)
)
```

---

### 1063

> **They ask:** My villagers stay at their trees too long after I change the percentages.

**Vitruvius:** A villager must first have gathered `sn-retask-gather-amount`, 20 at first, before he may be moved. Set it to 0 for quick changes. `sn-max-retask-gather-amount` is the ceiling over it.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-retask-gather-amount 0)
    (set-strategic-number sn-max-retask-gather-amount 0)
    (disable-self)
)
```

---

### 1064

> **They ask:** What is Heavy Demolition Ship called in a .per file?

**Vitruvius:** The name is `ri-heavy-demolition-ship` (technology 244, Dock, from the Imperial Age on).

```per
(defrule
    (can-research ri-heavy-demolition-ship)
=>
    (research ri-heavy-demolition-ship)
)
```

---

### 1065

> **They ask:** How many things does `up-remove-objects` take, and in which order?

**Vitruvius:** Four: `SearchSource`, `ObjectData`, `compareOp` and `Value`. It is an action and stands after `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-remove-objects search-local object-data-hitpoints > 20)
```

---

### 1066

> **They ask:** I keep mixing up the parameters of `up-object-data`. Which come in which place?

**Vitruvius:** Three: `ObjectData`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-object-data object-data-under-attack == 1)
```

---

### 1067

> **They ask:** How long has the enemy been in his age?

**Vitruvius:** `(players-current-age-time target-player > 120)` in seconds.

```per
(defrule
    (players-current-age target-player == imperial-age)
    (players-current-age-time target-player > 300)
    (can-build castle)
=>
    (build castle)
)
```

---

### 1068

> **They ask:** Treason with escrowed gold?

**Vitruvius:** `(can-spy-with-escrow)` counts it. Release the gold before `(spy)`.

```per
(defrule
    (can-spy-with-escrow)
    (military-population > 40)
=>
    (release-escrow gold)
    (spy)
    (disable-self)
)
```

---

### 1069

> **They ask:** Which word holds the whole line of the Huskarl in an AI script?

**Vitruvius:** Use the line, `huskarl-line`. In it: Huskarl (`huskarl`, 41), Elite Huskarl (`elite-huskarl`, 555). They come from: Castle.

```per
(defrule
    (can-train huskarl-line)
    (unit-type-count-total huskarl-line < 15)
=>
    (train huskarl-line)
)
```

---

### 1070

> **They ask:** How many things does `defend-warboat-count` take, and in which order?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(defend-warboat-count < 3)
```

---

### 1071

> **They ask:** How do I find out who is about to win, and how soon?

**Vitruvius:** `up-get-victory-data` fills three goals: the player, the kind of victory and the time left.

```per
(defconst gl-winner 101)
(defconst gl-win-kind 102)
(defconst gl-win-time 103)

(defrule
    (true)
=>
    (up-get-victory-data gl-winner gl-win-kind gl-win-time)
)

(defrule
    (up-compare-goal gl-winner >= 1)
    (up-compare-goal gl-winner <= 8)
    (players-stance target-player enemy)
=>
    (up-modify-sn sn-target-player-number g:= gl-winner)
)
```

---

### 1072

> **They ask:** What is the exact form of `set-difficulty-parameter`?

**Vitruvius:** Two: `DiffParameterId` and `Value`. It is an action and stands after `=>`. For example:

```per
(set-difficulty-parameter ability-to-dodge-missiles 0)
```

---

### 1073

> **They ask:** How does an AI script research Wootz Steel?

**Vitruvius:** The name is `ri-wootz-steel` (technology 832, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-wootz-steel)
=>
    (research ri-wootz-steel)
)
```

---

### 1074

> **They ask:** How do I select all my soldiers at once, whatever they are?

**Vitruvius:** `(up-filter-include cmdid-military -1 -1 -1)` and then a search for `all-units-class`. The four places are the kind, the action, the order and the mainland; -1 leaves one open.

```per
(defconst gl-mid-x 101)
(defconst gl-mid-y 102)

(defrule
    (military-population >= 20)
=>
    (up-get-point position-center gl-mid-x)
    (up-full-reset-search)
    (up-filter-include cmdid-military -1 -1 -1)
    (up-find-local c: all-units-class c: 40)
    (up-target-point gl-mid-x action-patrol -1 -1)
    (disable-self)
)
```

---

### 1075

> **They ask:** I set sn-auto-build-docks in my AI and nothing changes. Why?

**Vitruvius:** `sn-auto-build-docks` stands in the old lists of strategic numbers, but it has no effect in DE. A rule builds docks:

```per
(defrule
    (can-build dock)
    (building-type-count-total dock < 2)
=>
    (build dock)
)
```

---

### 1076

> **They ask:** gold-amount 500, is that right?

**Vitruvius:** The comparison is missing: `(gold-amount >= 500)`. The fact counts all your gold, escrow included.

```per
(defrule
    (gold-amount >= 500)
    (can-train knight-line)
    (unit-type-count-total knight-line < 15)
=>
    (train knight-line)
)
```

---

### 1077

> **They ask:** Write the AI rule that researches Elite Organ Gun.

**Vitruvius:** The name is `ri-elite-organ-gun` (technology 563, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-organ-gun)
=>
    (research ri-elite-organ-gun)
)
```

---

### 1078

> **They ask:** With a large town size my army attacks every enemy's buildings. How do I limit it to one?

**Vitruvius:** Set `sn-safe-town-size` small. Inside it, any enemy building is attacked; between it and `sn-maximum-town-size`, only those of the player in `sn-target-player-number`.

```per
(defrule
    (military-population >= 30)
    (strategic-number sn-target-player-number >= 1)
=>
    (set-strategic-number sn-safe-town-size 30)
    (set-strategic-number sn-maximum-town-size 255)
    (disable-self)
)
```

---

### 1079

> **They ask:** How do I find my own unfinished buildings?

**Vitruvius:** `up-find-local` sees only finished things. Set `(up-filter-status c: status-pending c: list-active)` and search with `up-find-status-local`.

```per
(defconst status-pending 0)
(defconst list-active 0)
(defrule
    (can-afford-building castle)
    (building-type-count-total castle > 0)
=>
    (up-full-reset-search)
    (up-filter-status c: status-pending c: list-active)
    (up-find-status-local c: castle c: 1)
    (up-set-target-object search-local c: 0)
    (disable-self)
)
```

---

### 1080

> **They ask:** How does an AI script research Shatagni?

**Vitruvius:** The name is `ri-shatagni` (technology 507, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-shatagni)
=>
    (research ri-shatagni)
)
```

---

### 1081

> **They ask:** How do I store the size of a group in a goal?

**Vitruvius:** `(up-get-group-size c: 1 gl-riders)`.

```per
(defconst gl-riders 101)

(defrule
    (true)
=>
    (up-get-group-size c: 1 gl-riders)
)

(defrule
    (up-compare-goal gl-riders >= 5)
=>
    (set-strategic-number sn-percent-attack-soldiers 75)
    (disable-self)
)
```

---

### 1082

> **They ask:** How do I read the terrain of a tile into a goal?

**Vitruvius:** `(up-get-point-terrain gl-spot-x gl-ground)` stores the terrain's number.

```per
(defconst gl-spot-x 101)
(defconst gl-spot-y 102)
(defconst gl-ground 103)

(defrule
    (true)
=>
    (up-get-point position-center gl-spot-x)
    (up-get-point-terrain gl-spot-x gl-ground)
    (disable-self)
)
```

---

### 1083

> **They ask:** How many things does `fe-exclude-from-attack-group` take, and in which order?

**Vitruvius:** Two: `typeOp` and `UnitId`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(fe-exclude-from-attack-group c: monk)
```

---

### 1084

> **They ask:** Write the AI rule that researches Heavy Camel [Rider].

**Vitruvius:** The name is `ri-heavy-camel`, and DE also knows `ri-heavy-camel-rider` (technology 236, Stable, from the Imperial Age on).

```per
(defrule
    (can-research ri-heavy-camel)
=>
    (research ri-heavy-camel)
)
```

---

### 1085

> **They ask:** How do I let the town grow by 2 tiles every few minutes?

**Vitruvius:** `(up-modify-sn sn-maximum-town-size c:+ 2)` reckons with a strategic number as `up-modify-goal` does with a goal. Put a limit with `c:min`.

```per
(defconst t-grow 1)

(defrule
    (true)
=>
    (set-strategic-number sn-maximum-town-size 16)
    (enable-timer t-grow 180)
    (disable-self)
)

(defrule
    (timer-triggered t-grow)
=>
    (up-modify-sn sn-maximum-town-size c:+ 2)
    (up-modify-sn sn-maximum-town-size c:min 40)
    (enable-timer t-grow 180)
)
```

---

### 1086

> **They ask:** What does `gl-sum` hold after 7 passes?
>
> ```per
> (defconst gl-sum 101)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-sum 100)
>     (disable-self)
> )
>
> (defrule
>     (true)
> =>
>     (up-modify-goal gl-sum c:+ 5)
> )
> ```

**Vitruvius:** 135. The first rule works once and sets 100. The second works in every pass, also in the first: 7 times 5 is 35, and 100 makes 135.

---

### 1087

> **They ask:** A defconst that I use only inside an #load-if block gives an error on other maps. Why?

**Vitruvius:** Every name must be defined for every game, even if the part that uses it is not read this time. Put the `defconst` outside of the `#load-if`, at the top of the file.

```per
(defconst most-eagles 20)
#load-if-defined AZTEC-CIV

(defrule
    (can-train eagle-warrior-line)
    (unit-type-count-total eagle-warrior-line < most-eagles)
=>
    (train eagle-warrior-line)
)

#end-if
```

---

### 1088

> **They ask:** My trade carts use the nearest market and earn nothing.

**Vitruvius:** `sn-preferred-trade-distance` is the distance you like between the two markets, 100 at first.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-preferred-trade-distance 150)
    (disable-self)
)
```

---

### 1089

> **They ask:** What is Heated Shot called in a .per file?

**Vitruvius:** The name is `ri-heated-shot` (technology 380, University, from the Castle Age on).

```per
(defrule
    (can-research ri-heated-shot)
=>
    (research ri-heated-shot)
)
```

---

### 1090

> **They ask:** What is Fervor called in a .per file?

**Vitruvius:** The name is `ri-fervor` (technology 252, Monastery, from the Castle Age on).

```per
(defrule
    (can-research ri-fervor)
=>
    (research ri-fervor)
)
```

---

### 1091

> **They ask:** I keep mixing up the parameters of `players-building-count`. Which come in which place?

**Vitruvius:** Three: `PlayerNumber`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(players-building-count any-enemy > 0)
```

---

### 1092

> **They ask:** Write the AI rule that researches Elite Chu Ko Nu.

**Vitruvius:** The name is `ri-elite-chu-ko-nu` (technology 362, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-chu-ko-nu)
=>
    (research ri-elite-chu-ko-nu)
)
```

---

### 1093

> **They ask:** How do I cancel everything that my barracks are training?

**Vitruvius:** `(up-reset-building 0 c: barracks)`. With 1 as the first value, buildings that research something are left alone.

```per
(defrule
    (building-type-count barracks > 0)
    (players-unit-type-count any-enemy knight-line > 10)
=>
    (up-reset-building 1 c: barracks)
    (disable-self)
)
```

---

### 1094

> **They ask:** How many of my warships are attacking? What is the fact?

**Vitruvius:** `attack-warboat-count`. It counts only ships that `attack-now` has sent, not those of `sn-number-boat-attack-groups`.

```per
(defrule
    (attack-warboat-count < 1)
    (warboat-count >= 10)
=>
    (set-strategic-number sn-percent-attack-boats 100)
)
```

---

### 1095

> **They ask:** I set sn-percent-health-retreat in my AI and nothing changes. Why?

**Vitruvius:** `sn-percent-health-retreat` stands in the old lists of strategic numbers, but it has no effect in DE. Call them back by a rule:

```per
(defconst t-check 1)

(defrule
    (true)
=>
    (enable-timer t-check 20)
    (disable-self)
)

(defrule
    (timer-triggered t-check)
    (attack-soldier-count > 0)
    (attack-soldier-count < 5)
=>
    (up-reset-attack-now)
    (up-retreat-now)
    (enable-timer t-check 20)
)
```

---

### 1096

> **They ask:** My AI has 17 gatherers, `sn-gold-gatherer-percentage` is 50. How many go to gold?

**Vitruvius:** 9. The engine reckons (50 + 0) times 17 times 0.01, which is 8.5, adds a half and cuts off the rest.

---

### 1097

> **They ask:** How do I store the position of an enemy unit?

**Vitruvius:** Make it the target object, then read `object-data-point-x` and `object-data-point-y` with `up-get-object-data`, each into its goal.

```per
(defconst object-data-point-x 8)
(defconst object-data-point-y 9)
(defconst gl-it-x 101)
(defconst gl-it-y 102)

(defrule
    (strategic-number sn-target-player-number >= 1)
    (players-building-type-count target-player town-center > 0)
=>
    (up-full-reset-search)
    (up-modify-sn sn-focus-player-number s:= sn-target-player-number)
    (up-find-remote c: town-center c: 1)
    (up-set-target-object search-remote c: 0)
    (up-get-object-data object-data-point-x gl-it-x)
    (up-get-object-data object-data-point-y gl-it-y)
    (disable-self)
)
```

---

### 1098

> **They ask:** Write the AI rule that researches Heresy.

**Vitruvius:** The name is `ri-heresy` (technology 439, Monastery, from the Castle Age on).

```per
(defrule
    (can-research ri-heresy)
=>
    (research ri-heresy)
)
```

---

### 1099

> **They ask:** Write an AI that attacks in waves, each larger than the last.

**Vitruvius:** A goal holds the size of the next wave. When the army has reached it, the men march, the size grows by eight up to a ceiling, and no wave leaves within three minutes of another.

```per
(defconst gl-wave-size 101)
(defconst gl-waves 102)
(defconst t-rest 1)

(defrule
    (true)
=>
    (set-goal gl-wave-size 10)
    (set-goal gl-waves 0)
    (set-strategic-number sn-percent-attack-soldiers 90)
    (enable-timer t-rest 480)
    (disable-self)
)

(defrule
    (timer-triggered t-rest)
    (military-population g:>= gl-wave-size)
    (not (town-under-attack))
=>
    (attack-now)
    (up-modify-goal gl-waves c:+ 1)
    (up-modify-goal gl-wave-size c:+ 8)
    (up-modify-goal gl-wave-size c:min 70)
    (up-chat-data-to-all "Wave number %d marches." g: gl-waves)
    (enable-timer t-rest 180)
)
```

---

### 1100

> **They ask:** My villagers carry food that I need now. Can I make them bring it in?

**Vitruvius:** `(up-drop-resources food c: 5)` sends home every gatherer who carries at least 5. Good just before you click the next age; do not spam it.

```per
(defrule
    (current-age == dark-age)
    (unit-type-count villager >= 21)
    (food-amount >= 440)
    (food-amount < 500)
=>
    (up-drop-resources food c: 5)
    (disable-self)
)
```

---

### 1101

> **They ask:** Is there a limit to the length of a line in an AI script?

**Vitruvius:** 255 characters. Break longer ones; the game does not mind where a rule is broken.

---

### 1102

> **They ask:** Write the AI rule that researches Farimba.

**Vitruvius:** The name is `ri-farimba` (technology 577, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-farimba)
=>
    (research ri-farimba)
)
```

---

### 1103

> **They ask:** How many things does `up-get-fact` take, and in which order?

**Vitruvius:** Three: `FactId`, `FactParameter` and `OutputGoalId`. It may stand on either side of `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. For example:

```per
(up-get-fact unit-type-count villager gl-hands)
```

---

### 1104

> **They ask:** Write the AI rule that researches Eupseong/Panokseon.

**Vitruvius:** The name is `ri-eupseong` (technology 486, Castle, from the Castle Age on). Not `ri-eupseong-panokseon`: the game keeps its own old word here.

```per
(defrule
    (can-research ri-eupseong)
=>
    (research ri-eupseong)
)
```

---

### 1105

> **They ask:** Two scouts should ride out, but only one does. Which numbers must I set?

**Vitruvius:** Both: `sn-number-explore-groups` is how many soldiers explore, one in each group, and `sn-total-number-explorers` is the limit for soldiers and villagers together. And when `sn-percent-half-exploration` percent of the map are known, the number is halved, so set that to 100.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-number-explore-groups 2)
    (set-strategic-number sn-total-number-explorers 10)
    (set-strategic-number sn-percent-half-exploration 100)
    (disable-self)
)
```

---

### 1106

> **They ask:** My scout stands still for 15 seconds after I gave him an errand. Why?

**Vitruvius:** The engine waits `sn-consecutive-idle-unit-limit` seconds before it counts an idle group as free, and that is 15 at first. Set it to 1.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-consecutive-idle-unit-limit 1)
    (disable-self)
)
```

---

### 1107

> **They ask:** My AI builds a dock in a pond. How do I forbid it?

**Vitruvius:** `sn-minimum-water-body-size-for-dock` is the least number of water tiles, 300 at first. A higher number leaves ponds alone.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-minimum-water-body-size-for-dock 800)
    (disable-self)
)
```

---

### 1108

> **They ask:** up-retreat-now calls back the whole army. I want only those who are under fire.

**Vitruvius:** `sn-filter-under-attack` 1 does that. 2 takes in those within 6 tiles of them too, and costs more time. Rams stay in any case.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-filter-under-attack 1)
    (disable-self)
)
```

---

### 1109

> **They ask:** Who is counted by civilian-population?

**Vitruvius:** Villagers, trade units and fishing ships. All others fall under `military-population`.

```per
(defrule
    (civilian-population >= 30)
    (can-build archery-range)
    (building-type-count-total archery-range < 2)
=>
    (build archery-range)
)
```

---

### 1110

> **They ask:** How does my AI train the Konnik (Dismounted) and count its upgrades too?

**Vitruvius:** Use the line, `foot-konnik-line`. In it: Konnik (Dismounted) (`foot-konnik`, 1252), Elite Konnik (Dismounted) (`elite-foot-konnik`, 1253). They come from: Castle. Mind the name of the first: it is `foot-konnik`, not `konnik`.

```per
(defrule
    (can-train foot-konnik-line)
    (unit-type-count-total foot-konnik-line < 15)
=>
    (train foot-konnik-line)
)
```

---

### 1111

> **They ask:** How do I use one of the game's own sentences in my chat line?

**Vitruvius:** `(up-store-text c: 22322)` stores that sentence of the language files, and `%s` prints it in the player's language.

```per
(defrule
    (game-time > 3000)
    (military-population < 3)
=>
    (up-store-text c: 22322)
    (up-chat-data-to-all "As they say: %s" c: 7031232)
    (disable-self)
)
```

---

### 1112

> **They ask:** How many things does `up-add-point` take, and in which order?

**Vitruvius:** Four: `Point`, `Point`, `typeOp` and `Value`. It is an action and stands after `=>`. It writes into `Point`, so that must be the number or name of a goal. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-add-point gl-a-x gl-b-x c: -1)
```

---

### 1113

> **They ask:** How many things does `up-set-target-object` take, and in which order?

**Vitruvius:** Three: `SearchSource`, `typeOp` and `Index`. It may stand on either side of `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-set-target-object search-local c: 0)
```

---

### 1114

> **They ask:** What is First Crusade called in a .per file?

**Vitruvius:** The name is `ri-first-crusade` (technology 756, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-first-crusade)
=>
    (research ri-first-crusade)
)
```

---

### 1115

> **They ask:** Write a town-size attack that can break off when it goes badly.

**Vitruvius:** Three states in one goal: gathering, attacking, coming home. The attack ends when the men are too few or when time is up, and the town becomes small again at once.

```per
(defconst gl-war 101)
(defconst gathering 1)
(defconst attacking 2)
(defconst home-town 28)
(defconst t-war 1)

(defrule
    (true)
=>
    (set-goal gl-war gathering)
    (set-strategic-number sn-safe-town-size 30)
    (disable-self)
)

(defrule
    (goal gl-war gathering)
    (military-population >= 35)
    (strategic-number sn-target-player-number >= 1)
    (not (town-under-attack))
=>
    (set-goal gl-war attacking)
    (set-strategic-number sn-maximum-town-size 255)
    (enable-timer t-war 300)
    (chat-to-allies "Alea iacta est. I attack.")
)

(defrule
    (goal gl-war attacking)
    (or (military-population < 12) (timer-triggered t-war))
=>
    (set-goal gl-war gathering)
    (up-modify-sn sn-maximum-town-size c:= home-town)
    (up-update-targets)
    (up-retreat-now)
    (disable-timer t-war)
    (chat-to-allies "I fall back and gather again.")
)
```

---

### 1116

> **They ask:** In what order are the rules of an AI script read?

**Vitruvius:** From top to bottom, again and again. One walk through all rules is a pass, and in DE there are about three in a second. Nothing waits: a rule whose conditions do not hold in this pass is skipped, and looked at again in the next. So order matters inside a pass: a goal set above is already seen by the rules below.

---

### 1117

> **They ask:** A timer has gone off and my rule fires in every pass since. What now?

**Vitruvius:** Switch it off in the same rule with `(disable-timer t-once)`, or start it again with `enable-timer`. A triggered timer stays triggered until one of them happens.

```per
(defconst t-once 1)

(defrule
    (true)
=>
    (enable-timer t-once 300)
    (disable-self)
)

(defrule
    (timer-triggered t-once)
=>
    (disable-timer t-once)
    (attack-now)
)
```

---

### 1118

> **They ask:** How do I start a timer of two minutes?

**Vitruvius:** `(enable-timer t-wave 120)`, in game seconds. When it has run out, `timer-triggered` stays true. Start it again in the rule that answers, and it repeats.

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
=>
    (chat-to-allies "Two more minutes have passed.")
    (enable-timer t-wave 120)
)
```

---

### 1119

> **They ask:** I keep mixing up the parameters of `up-modify-goal`. Which come in which place?

**Vitruvius:** Three: `GoalId`, `mathOp` and `Value`. It may stand on either side of `=>`. It writes into `GoalId`, so that must be the number or name of a goal. A `mathOp` such as `c:+` needs its letter. For example:

```per
(up-modify-goal gl-sum g:= gl-other)
```

---

### 1120

> **They ask:** How does my AI train the Mangonel and count its upgrades too?

**Vitruvius:** Use the line, `mangonel-line`. In it: Mangonel (`mangonel`, 280), Onager (non-WK) (`onager`, 550), Siege Onager (`siege-onager`, 588). They come from: Siege Workshop.

```per
(defrule
    (can-train mangonel-line)
    (unit-type-count-total mangonel-line < 15)
=>
    (train mangonel-line)
)
```

---

### 1121

> **They ask:** What is Atlatl called in a .per file?

**Vitruvius:** The name is `ri-atlatl` (technology 460, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-atlatl)
=>
    (research ri-atlatl)
)
```

---

### 1122

> **They ask:** Are timers in real seconds or game seconds?

**Vitruvius:** Game seconds, like `game-time`. At speed 1.7 one hundred of them last about 59 seconds on your clock.

---

### 1123

> **They ask:** What does release-escrow gold do with the gold?

**Vitruvius:** It moves all escrowed gold back into the free store. The percentage stays as it is, so saving goes on with the next load unless you set that to 0.

```per
(defrule
    (can-research-with-escrow imperial-age)
=>
    (release-escrow food)
    (release-escrow gold)
    (set-escrow-percentage food 0)
    (set-escrow-percentage gold 0)
    (research imperial-age)
)
```

---

### 1124

> **They ask:** On Nomad can-build says no to everything at the start. Is that normal?

**Vitruvius:** Yes, in DE before the first town center stands: only `(can-build town-center)` is true then. Let your first rules place the town center, and hold the others until `(building-type-count town-center >= 1)`.

```per
(defrule
    (can-build town-center)
    (building-type-count-total town-center < 1)
=>
    (build town-center)
)

(defrule
    (building-type-count town-center >= 1)
    (can-build house)
    (housing-headroom < 5)
    (population-headroom > 0)
=>
    (build house)
)
```

---

### 1125

> **They ask:** How do I build more farms only when I have wood to spare?

**Vitruvius:** Put `(wood-amount > 300)` among the conditions. Escrowed wood is included in the number.

```per
(defrule
    (wood-amount > 300)
    (can-build farm)
    (idle-farm-count < 1)
=>
    (build farm)
)
```

---

### 1126

> **They ask:** How do I remember where a loop begins?

**Vitruvius:** `(up-get-rule-id gl-top)` stores the number of the rule it stands in, and `(up-jump-direct g: gl-top)` goes there.

```per
(defconst gl-top 101)
(defconst gl-turn 102)

(defrule
    (true)
=>
    (set-goal gl-turn 0)
)

(defrule
    (true)
=>
    (up-get-rule-id gl-top)
    (up-modify-goal gl-turn c:+ 1)
)

(defrule
    (up-compare-goal gl-turn < 5)
=>
    (up-jump-direct g: gl-top)
)
```

---

### 1127

> **They ask:** How is the leader of an attack group chosen?

**Vitruvius:** By `sn-group-commander-selection-method`: 0 the one with most hit points, 1 with the fewest, 2 with the longest range. He is chosen when the group forms, and again when he dies.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-group-commander-selection-method 0)
    (disable-self)
)
```

---

### 1128

> **They ask:** Write the AI rule that researches Elite Obuch.

**Vitruvius:** The name is `ri-elite-obuch` (technology 779, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-obuch)
=>
    (research ri-elite-obuch)
)
```

---

### 1129

> **They ask:** How many things does `up-allied-resource-amount` take, and in which order?

**Vitruvius:** Four: `PlayerNumber`, `ResourceType`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-allied-resource-amount any-computer-ally amount-food < 100)
```

---

### 1130

> **They ask:** Does (spy) research Spies?

**Vitruvius:** No. It works in Regicide only and researches Treason, which shows the enemy kings for a moment.

```per
(defrule
    (regicide-game)
    (can-spy)
    (gold-amount > 2000)
=>
    (spy)
    (disable-self)
)
```

---

### 1131

> **They ask:** How does my AI train the Genitour and count its upgrades too?

**Vitruvius:** Use the line, `genitour-line`. In it: Genitour (`genitour`, 1010), Elite Genitour (`elite-genitour`, 1012). They come from: Archery Range.

```per
(defrule
    (can-train genitour-line)
    (unit-type-count-total genitour-line < 15)
=>
    (train genitour-line)
)
```

---

### 1132

> **They ask:** How do I check my kill count or other hidden numbers of a player?

**Vitruvius:** `(up-resource-amount amount-kills > 50)` compares any of the game's inner resources by its name.

```per
(defrule
    (up-resource-amount amount-kills > 50)
=>
    (chat-to-all "Fifty have fallen to my sword.")
    (disable-self)
)
```

---

### 1133

> **They ask:** What is the exact form of `players-civ`?

**Vitruvius:** Two: `PlayerNumber` and `Civ`. It is a condition and stands before `=>`. For example:

```per
(players-civ any-enemy gothic)
```

---

### 1134

> **They ask:** Why is this refused?
>
> ```per
> (defrule
>     (can-train camel-line)
>     (unit-type-count-total < 12)
> =>
>     (train camel-line)
> )
> ```

**Vitruvius:** `unit-type-count-total` needs the unit it shall count.

```per
(defrule
    (can-train camel-line)
    (unit-type-count-total camel-line < 12)
=>
    (train camel-line)
)
```

---

### 1135

> **They ask:** Why does (difficulty >= hard) also fire on Easy?

**Vitruvius:** The numbers run backwards: easiest is 4, easy 3, moderate 2, hard 1, hardest 0 and extreme -1. So hard and above is `(difficulty <= hard)`. The screen calls easy "Standard".

```per
(defrule
    (difficulty <= hard)
=>
    (set-strategic-number sn-percent-attack-soldiers 100)
    (disable-self)
)
```

---

### 1136

> **They ask:** My AI sends food again and again after one taunt 3. What did I leave out?

**Vitruvius:** `acknowledge-taunt`, with the same player and the same number. Without it the taunt counts as still heard in each pass, and the answer repeats.

```per
(defrule
    (taunt-detected any-ally 3)
    (food-amount >= 300)
=>
    (acknowledge-taunt this-any-ally 3)
    (tribute-to-player this-any-ally food 200)
)
```

---

### 1137

> **They ask:** These two goals change each other.
>
> ```per
> (defconst gl-raids 101)
> (defconst gl-other 101)
> (defrule
>     (true)
> =>
>     (set-goal gl-raids 5)
>     (set-goal gl-other 7)
>     (disable-self)
> )
> ```

**Vitruvius:** Both names carry the same number, so they are one goal. Give each its own.

```per
(defconst gl-raids 101)
(defconst gl-other 102)

(defrule
    (true)
=>
    (set-goal gl-raids 5)
    (set-goal gl-other 7)
    (disable-self)
)
```

---

### 1138

> **They ask:** How do I test whether a tile is free before I build on it?

**Vitruvius:** `(up-point-contains gl-spot-x c: building-class)` is true if such a thing stands there; with `all-units-class` even birds count. It sees unexplored tiles too, so ask `up-point-explored` first, or you cheat.

```per
(defconst explored-no 0)
(defconst gold-mine 66)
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
    (up-point-explored gl-spot-x != explored-no)
    (up-point-contains gl-spot-x c: gold-mine)
=>
    (chat-to-allies "There is gold in the middle.")
    (disable-self)
)
```

---

### 1139

> **They ask:** I keep mixing up the parameters of `set-shared-goal`. Which come in which place?

**Vitruvius:** Two: `SharedGoalId` and `Value`. It is an action and stands after `=>`. For example:

```per
(set-shared-goal 1 1)
```

---

### 1140

> **They ask:** Food is 50 and wood is 50. Does this rule speak?
>
> ```per
> (defrule
>     (xnor (food-amount > 200) (wood-amount > 200))
> =>
>     (chat-to-allies "Yes.")
> )
> ```

**Vitruvius:** Yes. The first fact is false, the second false, and `xnor` is true if both are alike.

---

### 1141

> **They ask:** What is the exact form of `players-score`?

**Vitruvius:** Three: `PlayerNumber`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(players-score any-enemy > 5000)
```

---

### 1142

> **They ask:** What happens if the maximum group size is smaller than the minimum?

**Vitruvius:** Do not let that happen: `sn-maximum-attack-group-size` must be at least `sn-minimum-attack-group-size`. Set both in the same rule.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-minimum-attack-group-size 8)
    (set-strategic-number sn-maximum-attack-group-size 15)
    (disable-self)
)
```

---

### 1143

> **They ask:** I used (disable-self) in my training rule and now only one knight comes.

**Vitruvius:** It ends the rule for the whole game after one firing. Keep it for things that happen once: settings, greetings, the first attack. Rules that work on need a limit instead.

```per
(defrule
    (can-train knight-line)
    (unit-type-count-total knight-line < 20)
=>
    (train knight-line)
)
```

---

### 1144

> **They ask:** What is the difference between player-valid and player-in-game?

**Vitruvius:** `player-valid` asks whether the slot was used in this game at all. It stays true after that player has lost.

```per
(defrule
    (player-valid 4)
=>
    (set-strategic-number sn-total-number-explorers 2)
    (disable-self)
)
```

---

### 1145

> **They ask:** Can I write it like this?
>
> ```per
> (defrule
>     (true)
> =>
>     (set-strategic-number sn-food-gatherer-percentage = 60)
>     (disable-self)
> )
> ```

**Vitruvius:** `set-strategic-number` takes the name and the value, with no sign between them.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-food-gatherer-percentage 60)
    (disable-self)
)
```

---

### 1146

> **They ask:** How does my AI train the Tarkan and count its upgrades too?

**Vitruvius:** Use the line, `tarkan-line`. In it: Tarkan (`tarkan`, 755), Elite Tarkan (`elite-tarkan`, 757). They come from: Castle.

```per
(defrule
    (can-train tarkan-line)
    (unit-type-count-total tarkan-line < 15)
=>
    (train tarkan-line)
)
```

---

### 1147

> **They ask:** The part after this is never read.
>
> ```per
> #load-if-defined ISLANDS-MAP
> (defrule
>     (can-build dock)
>     (building-type-count-total dock < 2)
> =>
>     (build dock)
> )
> #endif
> ```

**Vitruvius:** It is closed with `#end-if`, with a hyphen.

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

### 1148

> **They ask:** I keep mixing up the parameters of `up-set-target-by-id`. Which come in which place?

**Vitruvius:** Two: `typeOp` and `Id`. It may stand on either side of `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-set-target-by-id g: gl-who)
```

---

### 1149

> **They ask:** How many things does `up-get-player-color` take, and in which order?

**Vitruvius:** Two: `PlayerNumber` and `ColorId`. It is an action and stands after `=>`. It writes into `ColorId`, so that must be the number or name of a goal. For example:

```per
(up-get-player-color 2 gl-color)
```

---

### 1150

> **They ask:** How does an AI script research Careening?

**Vitruvius:** The name is `ri-careening` (technology 374, University, from the Castle Age on).

```per
(defrule
    (can-research ri-careening)
=>
    (research ri-careening)
)
```

---

### 1151

> **They ask:** How do I build controlled buildings toward the middle of the map, and not toward the enemy?

**Vitruvius:** `sn-placement-to-center` 1 makes the middle the second point of reference for `place-control`.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-placement-to-center 1)
    (disable-self)
)
```

---

### 1152

> **They ask:** What is wrong with the text?
>
> ```per
> (defrule
>     (current-age >= imperial-age)
> =>
>     (chat-to-allies 'I have arrived.')
>     (disable-self)
> )
> ```

**Vitruvius:** A text stands in double quotes, not in single ones.

```per
(defrule
    (current-age >= imperial-age)
=>
    (chat-to-allies "I have arrived.")
    (disable-self)
)
```

---

### 1153

> **They ask:** How do I send a number to one player?

**Vitruvius:** `(up-chat-data-to-player 1 "You owe me %d gold" g: gl-debt)`.

```per
(defconst gl-debt 101)

(defrule
    (game-time > 300)
=>
    (set-goal gl-debt 200)
    (up-chat-data-to-player 1 "You owe me %d gold" g: gl-debt)
    (disable-self)
)
```

---

### 1154

> **They ask:** build-gate 1 makes stone gates, but my wall is of wood.

**Vitruvius:** In DE `sn-gate-type-for-wall` chooses: 0 stone, 1 palisade. Set it before `can-build-gate` and `build-gate`.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-gate-type-for-wall 1)
    (disable-self)
)
```

---

### 1155

> **They ask:** My AI has selected an object with a search. Can it say what it is?

**Vitruvius:** `(up-store-object-name)` stores the name of the target object, and `%s` with `c: 7031232` prints it.

```per
(defrule
    (game-time > 60)
=>
    (up-full-reset-search)
    (up-find-local c: town-center c: 1)
    (up-set-target-object search-local c: 0)
    (up-store-object-name)
    (up-chat-data-to-self "I am looking at my %s" c: 7031232)
    (disable-self)
)
```

---

### 1156

> **They ask:** What is Faith called in a .per file?

**Vitruvius:** The name is `ri-faith` (technology 45, Monastery, from the Imperial Age on).

```per
(defrule
    (can-research ri-faith)
=>
    (research ri-faith)
)
```

---

### 1157

> **They ask:** What are target-player and focus-player?

**Vitruvius:** Words for the players whose numbers stand in `sn-target-player-number` and `sn-focus-player-number`. You may write them wherever a player stands. By custom the target is attacked and the focus is looked at.

```per
(defrule
    (player-in-game 2)
    (players-stance 2 enemy)
=>
    (set-strategic-number sn-target-player-number 2)
    (disable-self)
)

(defrule
    (players-military-population target-player < 10)
    (military-population > 25)
=>
    (set-strategic-number sn-percent-attack-soldiers 90)
)
```

---

### 1158

> **They ask:** I keep mixing up the parameters of `players-civilian-population`. Which come in which place?

**Vitruvius:** Three: `PlayerNumber`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(players-civilian-population target-player < 10)
```

---

### 1159

> **They ask:** Write a small complete AI that rushes with men-at-arms in the Feudal Age, for a 1v1 in DE.

**Vitruvius:** A short one with a single thought: three militia in the Dark Age, men-at-arms at the Feudal Age, pressure while the villagers go on, and archers behind them. Save it as `Gladius.per` with an empty `Gladius.ai` beside it. Checked against the language, not yet played.

> *[File of 4,682 characters, whole in the lesson itself.]*

---

### 1160

> **They ask:** How many things does `up-filter-status` take, and in which order?

**Vitruvius:** Four: `typeOp`, `ObjectStatus`, `typeOp` and `ObjectList`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-filter-status c: status-ready c: list-active)
```

---

### 1161

> **They ask:** How do I send a message that only allies can read?

**Vitruvius:** `(chat-to-allies "...")`.

```per
(defrule
    (town-under-attack)
    (up-enemy-units-in-town > 10)
=>
    (chat-to-allies "I am overrun. Send help!")
    (disable-self)
)
```

---

### 1162

> **They ask:** How do I look for a word in stored text?

**Vitruvius:** `(up-compare-text c: word-help >= 0)`. The word must be a text made with `defconst`. The result is where it was found, and -1 means not at all.

```per
(defconst word-help "help")

(defrule
    (game-time > 30)
=>
    (up-store-player-chat 1)
)

(defrule
    (up-compare-text c: word-help >= 0)
=>
    (set-strategic-number sn-coop-share-attacking 1)
    (chat-to-player 1 "I come.")
    (disable-self)
)
```

---

### 1163

> **They ask:** How many things does `up-modify-escrow` take, and in which order?

**Vitruvius:** Three: `Resource`, `mathOp` and `Value`. It is an action and stands after `=>`. A `mathOp` such as `c:+` needs its letter. For example:

```per
(up-modify-escrow gold c:= 200)
```

---

### 1164

> **They ask:** How do I add 5 to a goal?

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

### 1165

> **They ask:** I want this to count up, but what does `gl-sum` hold after 8 passes?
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
>     (up-modify-goal gl-sum c:+ 10)
> )
> ```

**Vitruvius:** 10, and it will never be more: the first rule has no `(disable-self)`, so it sets 0 anew in every pass. End it with `(disable-self)`, and after 8 passes you have 80.

---

### 1166

> **They ask:** Write the AI rule that researches Elite Teutonic Knight.

**Vitruvius:** The name is `ri-elite-teutonic-knight` (technology 364, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-teutonic-knight)
=>
    (research ri-elite-teutonic-knight)
)
```

---

### 1167

> **They ask:** I keep mixing up the parameters of `up-create-group`. Which come in which place?

**Vitruvius:** Four: `GoalId`, `GoalId`, `typeOp` and `GroupId`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-create-group 0 0 c: 1)
```

---

### 1168

> **They ask:** Which word holds the whole line of the Cataphract in an AI script?

**Vitruvius:** Use the line, `cataphract-line`. In it: Cataphract (`cataphract`, 40), Elite Cataphract (`elite-cataphract`, 553). They come from: Castle.

```per
(defrule
    (can-train cataphract-line)
    (unit-type-count-total cataphract-line < 15)
=>
    (train cataphract-line)
)
```

---

### 1169

> **They ask:** Which word holds the whole line of the Konnik in an AI script?

**Vitruvius:** Use the line, `konnik-line`. In it: Konnik (`konnik`, 1225), Elite Konnik (`elite-konnik`, 1227). They come from: Castle.

```per
(defrule
    (can-train konnik-line)
    (unit-type-count-total konnik-line < 15)
=>
    (train konnik-line)
)
```

---

### 1170

> **They ask:** Is can-afford-research the same as can-research?

**Vitruvius:** No. It does not look whether the building stands. It is good for planning, and `can-research` belongs in the rule that acts.

```per
(defrule
    (can-afford-research ri-fletching)
    (can-build blacksmith)
    (building-type-count-total blacksmith < 1)
=>
    (build blacksmith)
)
```

---

### 1171

> **They ask:** How do I write one script for both DE and the old UserPatch?

**Vitruvius:** With `#load-if-defined DE-AVAILABLE` around what only DE knows, and `#else` for the rest. Whatever stands in the part not chosen is never read.

```per
#load-if-defined DE-AVAILABLE

(defrule
    (true)
=>
    (set-strategic-number sn-enable-research-queue 1)
    (set-strategic-number sn-enable-training-queue 2)
    (disable-self)
)

#else

(defrule
    (true)
=>
    (set-strategic-number sn-enable-training-queue 1)
    (disable-self)
)

#end-if
```

---

### 1172

> **They ask:** How do I ask whether a timer is running right now?

**Vitruvius:** `(up-timer-status t-wave == timer-running)`. The other two states are timer-disabled and timer-triggered. So you can start a timer only if it sleeps.

```per
(defconst t-wave 1)

(defrule
    (military-population >= 20)
    (up-timer-status t-wave == timer-disabled)
=>
    (enable-timer t-wave 60)
)

(defrule
    (timer-triggered t-wave)
=>
    (attack-now)
    (disable-timer t-wave)
)
```

---

### 1173

> **They ask:** How many things does `up-research-status` take, and in which order?

**Vitruvius:** Four: `typeOp`, `TechId`, `compareOp` and `ResearchState`. It is a condition and stands before `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-research-status c: castle-age == research-pending)
```

---

### 1174

> **They ask:** What is the exact form of `stance-toward`?

**Vitruvius:** Two: `PlayerNumber` and `PlayerStance`. It is a condition and stands before `=>`. For example:

```per
(stance-toward 3 neutral)
```

---

### 1175

> **They ask:** I want to add to my goal.
>
> ```per
> (defconst gl-plan 101)
> (defrule
>     (current-age >= feudal-age)
> =>
>     (up-modify-goal gl-plan + 2)
>     (disable-self)
> )
> ```

**Vitruvius:** Arithmetic needs the letter of the kind: `c:+` for a plain number.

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

### 1176

> **They ask:** How does my AI notice that player 3 is beaten?

**Vitruvius:** `(not (player-in-game 3))`. That covers defeat and resignation; `player-resigned` covers only the second.

```per
(defrule
    (not (player-in-game 3))
    (player-valid 3)
=>
    (chat-to-all "One fewer.")
    (disable-self)
)
```

---

### 1177

> **They ask:** Which word is wrong?
>
> ```per
> #load-if-defined regicide
> (defrule
>     (can-build castle)
>     (building-type-count-total castle < 2)
> =>
>     (build castle)
> )
> #end-if
> ```

**Vitruvius:** The symbol is `REGICIDE`, in capitals.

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

### 1178

> **They ask:** I keep mixing up the parameters of `current-score`. Which come in which place?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(current-score > 2000)
```

---

### 1179

> **They ask:** How many units did my search find?

**Vitruvius:** `(up-get-search-state gl-local-total)` fills four goals: all on the local list, the last local search, all on the remote list, the last remote search. Name all four and begin at 41 or higher.

```per
(defconst gl-local-total 101)
(defconst gl-local-last 102)
(defconst gl-remote-total 103)
(defconst gl-remote-last 104)

(defrule
    (true)
=>
    (up-full-reset-search)
    (up-find-local c: knight-line c: 40)
    (up-get-search-state gl-local-total)
)

(defrule
    (up-compare-goal gl-local-total >= 10)
=>
    (chat-to-allies "Ten knights stand ready.")
    (disable-self)
)
```

---

### 1180

> **They ask:** Write rules for an AI that guards its gold and its wood with towers.

**Vitruvius:** `up-build` with `place-control` sets each tower three tiles from a camp. The first goes up in the Feudal Age, more in the Castle Age.

```per
(defconst gl-most-towers 101)

(defrule
    (true)
=>
    (set-goal gl-most-towers 1)
    (set-strategic-number sn-ignore-tower-elevation 1)
    (disable-self)
)

(defrule
    (current-age >= castle-age)
=>
    (set-goal gl-most-towers 4)
    (disable-self)
)

(defrule
    (up-can-build 0 c: watch-tower)
    (building-type-count mining-camp >= 1)
    (building-type-count-total tower-class g:< gl-most-towers)
    (up-pending-objects c: watch-tower < 1)
=>
    (up-set-placement-data my-player-number mining-camp c: 3)
    (up-build place-control 0 c: watch-tower)
)

(defrule
    (can-research ri-guard-tower)
    (building-type-count tower-class >= 3)
=>
    (research ri-guard-tower)
)
```

---

### 1181

> **They ask:** Write the AI rule that researches Fortified Wall.

**Vitruvius:** The name is `ri-fortified-wall` (technology 194, University, from the Castle Age on).

```per
(defrule
    (can-research ri-fortified-wall)
=>
    (research ri-fortified-wall)
)
```

---

### 1182

> **They ask:** How do I see how much stone is already in escrow?

**Vitruvius:** `(escrow-amount stone >= 650)`.

```per
(defrule
    (escrow-amount stone >= 650)
    (can-build-with-escrow castle)
=>
    (release-escrow stone)
    (build castle)
)
```

---

### 1183

> **They ask:** How do I make my spearmen prefer horsemen in a fight?

**Vitruvius:** `sn-local-targeting-mode` 1: men prefer the enemies against whom they have a bonus. 2 goes for those who shrug off arrows, such as rams.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-local-targeting-mode 1)
    (disable-self)
)
```

---

[Next page](ai_guide_v1_09.md)
