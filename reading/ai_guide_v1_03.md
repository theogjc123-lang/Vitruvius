# AI scripts: every command, the laws, mendings, and whole AIs, page 3 of 10

### 297

> **They ask:** What do the two numbers in chat-local-using-range mean?

**Vitruvius:** The first sentence of a row in the language files, and how many there are: one is chosen by chance. It speaks to everyone, in white.

```per
(defrule
    (military-population > 60)
=>
    (chat-local-using-range 22322 1)
    (disable-self)
)
```

---

### 298

> **They ask:** The game does not know a word here.
>
> ```per
> (defrule
>     (can_train spearman_line)
>     (unit_type_count_total spearman_line < 15)
> =>
>     (train spearman_line)
> )
> ```

**Vitruvius:** The words of this language are written with hyphens, not with underscores.

```per
(defrule
    (can-train spearman-line)
    (unit-type-count-total spearman-line < 15)
=>
    (train spearman-line)
)
```

---

### 299

> **They ask:** I keep mixing up the parameters of `up-get-group-size`. Which come in which place?

**Vitruvius:** Three: `typeOp`, `GroupId` and `OutputGoalId`. It is an action and stands after `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-get-group-size c: 1 gl-riders)
```

---

### 300

> **They ask:** How do I give my AI a historical name of its civilization?

**Vitruvius:** `(up-change-name "Brennus")` gives it a name of at most 24 characters. `(up-change-name -1)` takes one of the historical names of its civilization.

```per
(defrule
    (true)
=>
    (up-change-name "Brennus")
    (disable-self)
)
```

---

### 301

> **They ask:** When wood runs low, how do I shift some gatherers by rule?

**Vitruvius:** Change the percentages in two rules, one for want and one for plenty, with a gap between the limits so that they do not swing back and forth.

```per
(defrule
    (wood-amount < 100)
=>
    (set-strategic-number sn-wood-gatherer-percentage 45)
    (set-strategic-number sn-food-gatherer-percentage 40)
)

(defrule
    (wood-amount > 600)
=>
    (set-strategic-number sn-wood-gatherer-percentage 25)
    (set-strategic-number sn-food-gatherer-percentage 60)
)
```

---

### 302

> **They ask:** How does an AI script research Gillnets?

**Vitruvius:** The name is `ri-gillnets` (technology 65, Dock, from the Castle Age on).

```per
(defrule
    (can-research ri-gillnets)
=>
    (research ri-gillnets)
)
```

---

### 303

> **They ask:** Why does the game not know my goal?
>
> ```per
> (defrule
>     (true)
> =>
>     (set-goal gl-raids 5)
>     (disable-self)
> )
> ```

**Vitruvius:** The name must be defined, above the rule that uses it.

```per
(defconst gl-raids 101)

(defrule
    (true)
=>
    (set-goal gl-raids 5)
    (disable-self)
)
```

---

### 304

> **They ask:** How does an AI script research Frontier Guards?

**Vitruvius:** The name is `ri-frontier-guards` (technology 836, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-frontier-guards)
=>
    (research ri-frontier-guards)
)
```

---

### 305

> **They ask:** Which word is wrong?
>
> ```per
> #load-if-defined islands-map
> (defrule
>     (can-build dock)
>     (building-type-count-total dock < 2)
> =>
>     (build dock)
> )
> #end-if
> ```

**Vitruvius:** The symbol is `ISLANDS-MAP`, in capitals.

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

### 306

> **They ask:** forage-class is unknown to the game. What do I do?

**Vitruvius:** Some classes must be defined by you: `(defconst forage-class 907)`. The same goes for `king-class`, 959, and others.

---

### 307

> **They ask:** How do I find out that an enemy has hardly any villagers left?

**Vitruvius:** `(players-civilian-population target-player < 10)`. Villagers, trade and fishing ships are counted, seen or unseen.

```per
(defrule
    (players-civilian-population target-player < 10)
    (game-time > 1200)
=>
    (chat-to-allies "He bleeds. Press on.")
    (disable-self)
)
```

---

### 308

> **They ask:** Is there a debugger for AI scripts?

**Vitruvius:** In DE, if the game was started with the option AIDEBUGGING. `(fe-break-point 1 == 1 -1)` opens it when the rule fires. Be warned: after "Continue" that script does not go on.

```per
(defrule
    (town-under-attack)
    (game-time < 300)
=>
    (fe-break-point 1 == 1 -1)
    (disable-self)
)
```

---

### 309

> **They ask:** How does my AI train the Hei Guang Cavalry and count its upgrades too?

**Vitruvius:** Use the line, `hei-guang-cavalry-line`. In it: Hei Guang Cavalry (`hei-guang-cavalry`, 1944), Heavy Hei Guang Cavalry (`heavy-hei-guang-cavalry`, 1946). They come from: Stable.

```per
(defrule
    (can-train hei-guang-cavalry-line)
    (unit-type-count-total hei-guang-cavalry-line < 15)
=>
    (train hei-guang-cavalry-line)
)
```

---

### 310

> **They ask:** These two goals change each other.
>
> ```per
> (defconst gl-wave 101)
> (defconst gl-other 101)
> (defrule
>     (true)
> =>
>     (set-goal gl-wave 3)
>     (set-goal gl-other 7)
>     (disable-self)
> )
> ```

**Vitruvius:** Both names carry the same number, so they are one goal. Give each its own.

```per
(defconst gl-wave 101)
(defconst gl-other 102)

(defrule
    (true)
=>
    (set-goal gl-wave 3)
    (set-goal gl-other 7)
    (disable-self)
)
```

---

### 311

> **They ask:** When do I use defconst and when a goal?

**Vitruvius:** `defconst` for what never changes: names of goals and timers, limits, switches for a test. A goal for what changes during the game. `(set-goal gl-wave 3)` changes the goal; the number behind the name `gl-wave` stays as it is.

```per
(defconst gl-wave 101)
(defconst first-wave 12)

(defrule
    (military-population >= first-wave)
=>
    (set-goal gl-wave 1)
    (disable-self)
)
```

---

### 312

> **They ask:** What does a goal hold before I set it?

**Vitruvius:** -1, and not 0. So set your counters to 0 in a first rule with `(disable-self)`, or your count will be one short.

```per
(defconst gl-raids 101)

(defrule
    (true)
=>
    (set-goal gl-raids 0)
    (disable-self)
)
```

---

### 313

> **They ask:** Food is 900, wood is 100. Which plan stands at the end of the pass?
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

**Vitruvius:** 2. The rules are read from top to bottom, and the last one whose condition holds has the last word: only the one for food applies.

---

### 314

> **They ask:** My AI waits a long time before it builds the first house. What is it waiting for?

**Vitruvius:** For `sn-initial-exploration-required`: until 2 percent of the map are explored, it builds nothing. On a large map that takes long. Set it to 0 at the start.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-initial-exploration-required 0)
    (disable-self)
)
```

---

### 315

> **They ask:** What does (up-add-object-cost c: castle c: 1) do?

**Vitruvius:** It adds the price of one castle to the four cost goals that `up-setup-cost-data` has laid out. Name the base unit and no line. For a town center take `town-center-foundation`.

```per
(defconst gl-cost-food 101)
(defconst gl-cost-wood 102)
(defconst gl-cost-stone 103)
(defconst gl-cost-gold 104)

(defrule
    (true)
=>
    (up-setup-cost-data 1 gl-cost-food)
    (up-add-object-cost c: castle c: 1)
)

(defrule
    (stone-amount g:>= gl-cost-stone)
    (can-build castle)
=>
    (build castle)
)
```

---

### 316

> **They ask:** How many things does `up-assign-builders` take, and in which order?

**Vitruvius:** Four: `typeOp`, `BuildingId`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-assign-builders c: castle c: 5)
```

---

### 317

> **They ask:** I want a full archer AI in one .per file, every part of it.

**Vitruvius:** Here is the whole of it, in the order in which it is read: names, settings, economy, ages, army, war. Save it as `Sagittarius.per` and lay an empty `Sagittarius.ai` beside it. It has passed my checker, but no game yet: watch its first match, and tell me where it stumbles.

> *[File of 11,391 characters, whole in the lesson itself.]*

---

### 318

> **They ask:** What is Elite Arambai called in a .per file?

**Vitruvius:** The name is `ri-elite-arambai` (technology 619, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-arambai)
=>
    (research ri-elite-arambai)
)
```

---

### 319

> **They ask:** Write the AI rule that researches Leather Archer Armor.

**Vitruvius:** The name is `ri-leather-archer-armor` (technology 212, Blacksmith, from the Castle Age on).

```per
(defrule
    (can-research ri-leather-archer-armor)
=>
    (research ri-leather-archer-armor)
)
```

---

### 320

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
>     (up-modify-flag gl-seen c:+ 2)
>     (up-modify-flag gl-seen c:+ 8)
>     (up-modify-flag gl-seen c:- 2)
> )
> ```

**Vitruvius:** 8. The flags 2, 8 are raised and 2 is taken down again. Flag 2 is down.

---

### 321

> **They ask:** How does an AI script research Elite Karambit Warrior?

**Vitruvius:** The name is `ri-elite-karambit-warrior` (technology 617, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-karambit-warrior)
=>
    (research ri-elite-karambit-warrior)
)
```

---

### 322

> **They ask:** What is the exact form of `chat-to-enemies-using-range`?

**Vitruvius:** Two: `LanguageId` and `Value`. It is an action and stands after `=>`. For example:

```per
(chat-to-enemies-using-range 22322 1)
```

---

### 323

> **They ask:** How do I take the healthy units out of my selection, so that only the wounded go home?

**Vitruvius:** `(up-remove-objects search-local object-data-hitpoints > 20)` removes all to whom the comparison applies. With -1 for the data it removes by place in the list.

```per
(defconst object-data-hitpoints 10)
(defconst gl-home-x 101)
(defconst gl-home-y 102)

(defrule
    (unit-type-count archer-line >= 5)
=>
    (up-get-point position-self gl-home-x)
    (up-full-reset-search)
    (up-find-local c: archer-line c: 40)
    (up-remove-objects search-local object-data-hitpoints > 20)
    (up-target-point gl-home-x action-move -1 -1)
)
```

---

### 324

> **They ask:** What is the exact form of `food-amount`?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(food-amount > 1200)
```

---

### 325

> **They ask:** What is the exact form of `chat-local-using-range`?

**Vitruvius:** Two: `LanguageId` and `Value`. It is an action and stands after `=>`. For example:

```per
(chat-local-using-range 22322 1)
```

---

### 326

> **They ask:** How do I ask for the hit points of the chosen unit?

**Vitruvius:** `(up-object-data object-data-hitpoints < 20)`, about the target object. In DE the `object-data-` names want a `defconst` of yours.

```per
(defconst object-data-under-attack 35)
(defrule
    (game-time > 60)
=>
    (up-full-reset-search)
    (up-find-local c: scout-cavalry-line c: 1)
    (up-set-target-object search-local c: 0)
)

(defrule
    (game-time > 60)
    (up-object-data object-data-under-attack == 1)
=>
    (chat-to-allies "My scout is being hunted.")
    (disable-self)
)
```

---

### 327

> **They ask:** Which word holds the whole line of the Armored Elephant in an AI script?

**Vitruvius:** Use the line, `armored-elephant-line`. In it: Armored Elephant (`armored-elephant`, 1744), Siege Elephant (`siege-elephant`, 1746). They come from: Siege Workshop.

```per
(defrule
    (can-train armored-elephant-line)
    (unit-type-count-total armored-elephant-line < 15)
=>
    (train armored-elephant-line)
)
```

---

### 328

> **They ask:** How does my AI find out that the map is tiny?

**Vitruvius:** `(map-size tiny)`. There is no comparison in it, so "tiny or small" needs an `or`.

```per
(defrule
    (or (map-size tiny) (map-size small))
=>
    (set-strategic-number sn-total-number-explorers 1)
    (disable-self)
)
```

---

### 329

> **They ask:** What is the exact form of `gate-count`?

**Vitruvius:** Three: `Perimeter`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(gate-count 1 < 2)
```

---

### 330

> **They ask:** The game does not know a word here.
>
> ```per
> (defrule
>     (can_train knight_line)
>     (unit_type_count_total knight_line < 20)
> =>
>     (train knight_line)
> )
> ```

**Vitruvius:** The words of this language are written with hyphens, not with underscores.

```per
(defrule
    (can-train knight-line)
    (unit-type-count-total knight-line < 20)
=>
    (train knight-line)
)
```

---

### 331

> **They ask:** I want my AI to help again for each new 200 gold. players-tribute stays true for good.

**Vitruvius:** Use the memory: `(players-tribute-memory 1 gold >= 200)` counts only since it was last cleared, and `clear-tribute-memory` starts it anew.

```per
(defrule
    (players-tribute-memory 1 gold >= 200)
=>
    (clear-tribute-memory 1 gold)
    (set-strategic-number sn-percent-attack-soldiers 80)
    (attack-now)
    (chat-to-player 1 "Paid, and marching.")
)
```

---

### 332

> **They ask:** On which difficulties is `(difficulty < moderate)` true?

**Vitruvius:** On hard, hardest and extreme. The numbers run backwards: easiest 4, easy 3, moderate 2, hard 1, hardest 0, extreme -1.

---

### 333

> **They ask:** I set my variable at the top and it is refused.
>
> ```per
> (defrule
>     (true)
> =>
>     (defconst gl-raids 101)
>     (set-goal gl-raids 5)
>     (disable-self)
> )
> ```

**Vitruvius:** `defconst` stands outside of rules, and a goal is set by `set-goal`.

```per
(defconst gl-raids 101)

(defrule
    (true)
=>
    (set-goal gl-raids 5)
    (disable-self)
)
```

---

### 334

> **They ask:** Can one rule switch off another with disable-rule?

**Vitruvius:** No. `disable-rule` stands in the lists, but it was never finished: do not use it. Put a goal among the conditions of the other rule instead.

```per
(defconst gl-rams-allowed 101)

(defrule
    (true)
=>
    (set-goal gl-rams-allowed 1)
    (disable-self)
)

(defrule
    (players-unit-type-count any-enemy militiaman-line > 10)
=>
    (set-goal gl-rams-allowed 0)
)

(defrule
    (goal gl-rams-allowed 1)
    (can-train battering-ram-line)
    (unit-type-count-total battering-ram-line < 4)
=>
    (train battering-ram-line)
)
```

---

### 335

> **They ask:** How do I find out that a technology is being researched at this moment?

**Vitruvius:** `(up-research-status c: castle-age == research-pending)`. The other states are research-unavailable, -available, -complete, -queued and -disabled.

```per
(defrule
    (up-research-status c: castle-age == research-pending)
    (can-build stable)
    (building-type-count-total stable < 1)
=>
    (build stable)
)
```

---

### 336

> **They ask:** How many things does `up-target-point` take, and in which order?

**Vitruvius:** Four: `Point`, `DUCAction`, `Formation` and `AttackStance`. It is an action and stands after `=>`. For example:

```per
(up-target-point gl-spot-x action-patrol -1 -1)
```

---

### 337

> **They ask:** Can I ask for the flare of one certain player?

**Vitruvius:** `(up-find-player-flare 1 gl-flare-x)`. With `any-ally` it does the same as `up-find-flare`.

```per
(defconst gl-flare-x 101)
(defconst gl-flare-y 102)

(defrule
    (player-in-game 1)
=>
    (up-find-player-flare 1 gl-flare-x)
)

(defrule
    (up-compare-goal gl-flare-x >= 0)
=>
    (chat-to-player 1 "I saw your flare.")
    (disable-self)
)
```

---

### 338

> **They ask:** How do I look at one of the units my search has found?

**Vitruvius:** `(up-set-target-object search-local c: 0)` makes the first on the list the target object. Then `up-object-data` asks about it. If the list is empty, the old target object stays, so check the count.

```per
(defconst object-data-hitpoints 10)
(defrule
    (game-time > 30)
=>
    (up-full-reset-search)
    (up-find-local c: villager-class c: 1)
    (up-set-target-object search-local c: 0)
)

(defrule
    (up-object-data object-data-hitpoints < 20)
    (game-time > 31)
=>
    (chat-to-allies "My first villager bleeds.")
    (disable-self)
)
```

---

### 339

> **They ask:** I keep mixing up the parameters of `up-object-type-count-total`. Which come in which place?

**Vitruvius:** Four: `typeOp`, `ObjectId`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-object-type-count-total c: stable < 2)
```

---

### 340

> **They ask:** How does my AI train the Fire Galley and count its upgrades too?

**Vitruvius:** Use the line, `fire-ship-line`. In it: Fire Galley (`fire-galley`, 1103), Fire Ship (non-WK) (`fire-ship`, 529), Fast Fire Ship (`fast-fire-ship`, 532). They come from: Dock.

```per
(defrule
    (can-train fire-ship-line)
    (unit-type-count-total fire-ship-line < 15)
=>
    (train fire-ship-line)
)
```

---

### 341

> **They ask:** Can goals be used like an array?

**Vitruvius:** Yes: keep a row of goals and a counter that holds the number of one of them. `(up-get-indirect-goal g: gl-index gl-value)` reads the goal whose number stands in `gl-index`.

```per
(defconst gl-index 101)
(defconst gl-value 102)
(defconst row-start 201)

(defrule
    (true)
=>
    (set-goal gl-index row-start)
    (up-get-indirect-goal g: gl-index gl-value)
    (up-modify-goal gl-index c:+ 1)
    (disable-self)
)
```

---

### 342

> **They ask:** I keep mixing up the parameters of `up-resource-amount`. Which come in which place?

**Vitruvius:** Three: `ResourceType`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-resource-amount amount-kills > 50)
```

---

### 343

> **They ask:** How do I leave siege engines out of a unit search?

**Vitruvius:** `(up-filter-exclude -1 -1 -1 siege-weapon-class)`: the fourth place is a class. The first three leave out a kind, an action or an order.

```per
(defconst gl-mid-x 101)
(defconst gl-mid-y 102)

(defrule
    (military-population >= 20)
=>
    (up-get-point position-center gl-mid-x)
    (up-full-reset-search)
    (up-filter-include cmdid-military -1 -1 -1)
    (up-filter-exclude -1 -1 -1 siege-weapon-class)
    (up-find-local c: all-units-class c: 40)
    (up-target-point gl-mid-x action-patrol -1 -1)
    (disable-self)
)
```

---

### 344

> **They ask:** Write the AI rule that researches Parthian Tactics.

**Vitruvius:** The name is `ri-parthian-tactics` (technology 436, Archery Range, from the Imperial Age on).

```per
(defrule
    (can-research ri-parthian-tactics)
=>
    (research ri-parthian-tactics)
)
```

---

### 345

> **They ask:** Why does (up-get-player-fact any-enemy ...) not work?

**Vitruvius:** It wants one certain player. So do `up-get-player-color`, `up-get-upgrade-id`, `up-set-placement-data`, `up-store-player-name` and `up-store-player-chat`; only a `this-any-` is as good as a number there. For all enemies together there are `up-get-fact-max`, `-min` and `-sum`, which take `any-`.

```per
(defconst gl-most 101)

(defrule
    (true)
=>
    (up-get-fact-max any-enemy military-population 0 gl-most)
)
```

---

### 346

> **They ask:** I come from Python. How do I write if, elif and else in a .per file?

**Vitruvius:** There is none of them. Each case is a rule of its own, and a goal remembers which case was met. Put the general case first and let the special ones overwrite it, or ask for the opposite with `not`.

```per
(defconst gl-plan 101)

(defrule
    (true)
=>
    (set-goal gl-plan 1)
)

(defrule
    (food-amount > 800)
=>
    (set-goal gl-plan 2)
)

(defrule
    (town-under-attack)
=>
    (set-goal gl-plan 3)
)
```

---

### 347

> **They ask:** What is the shortest way to say "neither Aztecs nor Mayans" in an AI rule?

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

### 348

> **They ask:** Which word holds the whole line of the Coustillier in an AI script?

**Vitruvius:** Use the line, `coustillier-line`. In it: Coustillier (`coustillier`, 1655), Elite Coustillier (`elite-coustillier`, 1657). They come from: Castle.

```per
(defrule
    (can-train coustillier-line)
    (unit-type-count-total coustillier-line < 15)
=>
    (train coustillier-line)
)
```

---

### 349

> **They ask:** How does my AI train the Battering Ram (Feudal) and count its upgrades too?

**Vitruvius:** Use the line, `battering-ram-line`. In it: Battering Ram (Feudal) (`feudal-battering-ram`, 1258), Battering Ram (`battering-ram`, 35), Capped Ram (`capped-ram`, 422), Siege Ram (`siege-ram`, 548). They come from: Siege Workshop. Mind the name of the first: it is `feudal-battering-ram`, not `battering-ram`.

```per
(defrule
    (can-train battering-ram-line)
    (unit-type-count-total battering-ram-line < 15)
=>
    (train battering-ram-line)
)
```

---

### 350

> **They ask:** How do I test for King of the Hill with game-type?

**Vitruvius:** `(game-type == king-of-the-hill)`, but the game does not know these words: define the number yourself first. King of the Hill is 5.

```per
(defconst king-of-the-hill 5)

(defrule
    (game-type == king-of-the-hill)
=>
    (set-strategic-number sn-gather-idle-soldiers-at-center 1)
    (disable-self)
)
```

---

### 351

> **They ask:** up-gaia-type-count or the -total form?

**Vitruvius:** The `-total` form counts all that was ever sighted, and is fast for food, wood, stone and gold. The plain one leaves out what is used up.

```per
(defrule
    (up-gaia-type-count-total c: stone > 0)
    (can-build mining-camp)
    (dropsite-min-distance stone > 4)
    (dropsite-min-distance stone < 255)
    (up-pending-objects c: mining-camp < 1)
=>
    (build mining-camp)
)
```

---

### 352

> **They ask:** I set sn-auto-build-warships in my AI and nothing changes. Why?

**Vitruvius:** `sn-auto-build-warships` stands in the old lists of strategic numbers, but it has no effect in DE. A rule trains them:

```per
(defrule
    (can-train galley-line)
    (unit-type-count-total galley-line < 10)
=>
    (train galley-line)
)
```

---

### 353

> **They ask:** How do I read the score or time limit of the game?

**Vitruvius:** `(up-get-victory-limit gl-limit)` writes it into a goal.

```per
(defconst gl-limit 101)

(defrule
    (victory-condition score)
=>
    (up-get-victory-limit gl-limit)
    (disable-self)
)

(defrule
    (current-score g:> gl-limit)
    (victory-condition score)
=>
    (chat-to-all "The count is done.")
    (disable-self)
)
```

---

### 354

> **They ask:** How do I read a shared goal?

**Vitruvius:** `(shared-goal 1 5)` asks whether shared goal 1 holds exactly 5.

```per
(defrule
    (shared-goal 1 1)
    (current-age >= castle-age)
=>
    (set-strategic-number sn-percent-attack-soldiers 80)
    (disable-self)
)
```

---

### 355

> **They ask:** How many things does `up-building-type-in-town` take, and in which order?

**Vitruvius:** Four: `typeOp`, `BuildingId`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-building-type-in-town c: watch-tower > 0)
```

---

### 356

> **They ask:** How do I select my own archers with direct unit control?

**Vitruvius:** `(up-find-local c: archer-line c: 20)` puts up to 20 of them on the local list, and the next order goes to them. The list holds 240 at most. It finds only finished, living units.

```per
(defconst gl-home-x 101)
(defconst gl-home-y 102)

(defrule
    (town-under-attack)
    (unit-type-count archer-line >= 5)
=>
    (up-get-point position-self gl-home-x)
    (up-full-reset-search)
    (up-find-local c: archer-line c: 20)
    (up-target-point gl-home-x action-patrol -1 -1)
    (disable-self)
)
```

---

### 357

> **They ask:** How long does one pass of my AI last, and how slow may my script be?

**Vitruvius:** Passes come about three times in a second. Under 20 milliseconds for a pass nobody feels it; above, the game begins to lag for everyone. Heavy are chat messages, long path distances, sorting long lists, and `attack-now` in every pass.

---

### 358

> **They ask:** Can my AI give orders with the shift key held?

**Vitruvius:** Yes: `sn-keystates` 1 is shift, 2 is control, 3 both. It counts at the moment of `up-target-point` or `up-target-objects`, so set it before and back to 0 after.

```per
(defconst gl-a-x 101)
(defconst gl-a-y 102)
(defconst gl-b-x 103)
(defconst gl-b-y 104)

(defrule
    (unit-type-count scout-cavalry-line >= 1)
    (game-time > 60)
=>
    (up-get-point position-center gl-a-x)
    (up-get-point position-self gl-b-x)
    (up-full-reset-search)
    (up-find-local c: scout-cavalry-line c: 1)
    (up-target-point gl-a-x action-move -1 -1)
    (set-strategic-number sn-keystates 1)
    (up-target-point gl-b-x action-move -1 -1)
    (set-strategic-number sn-keystates 0)
    (disable-self)
)
```

---

### 359

> **They ask:** How do I tell my AI to build its castle 15 tiles in front of its town center?

**Vitruvius:** `(up-set-placement-data my-player-number town-center c: 15)` names the player, the building to measure from and the distance; a negative one lies behind it. Then `up-build place-control`. The data is stored with each order, so you may change it at once. In DE it does not take `target-player` or `focus-player`.

```per
(defrule
    (up-can-build 0 c: watch-tower)
    (building-type-count-total watch-tower < 2)
=>
    (up-set-placement-data my-player-number mining-camp c: 3)
    (up-build place-control 0 c: watch-tower)
)
```

---

### 360

> **They ask:** How does an AI script research Cuman Mercenaries?

**Vitruvius:** The name is `ri-cuman-mercenaries` (technology 690, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-cuman-mercenaries)
=>
    (research ri-cuman-mercenaries)
)
```

---

### 361

> **They ask:** How many things does `cc-players-building-count` take, and in which order?

**Vitruvius:** Three: `PlayerNumber`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(cc-players-building-count 1 < 5)
```

---

### 362

> **They ask:** Does it need more than this?
>
> ```per
> (defrule
>     (gold-amount > 400)
> =>
>     (build stable)
> )
> ```

**Vitruvius:** Yes: without `can-build` the order may block the queue of this building, and without a count it is given for ever.

```per
(defrule
    (can-build stable)
    (building-type-count-total stable < 2)
=>
    (build stable)
)
```

---

### 363

> **They ask:** Write the AI rule that researches Elite Elephant Archer.

**Vitruvius:** The name is `ri-elite-elephant-archer` (technology 481, Archery Range, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-elephant-archer)
=>
    (research ri-elite-elephant-archer)
)
```

---

### 364

> **They ask:** How does an AI script research Heavy Plow?

**Vitruvius:** The name is `ri-heavy-plow` (technology 13, Mill, from the Castle Age on).

```per
(defrule
    (can-research ri-heavy-plow)
=>
    (research ri-heavy-plow)
)
```

---

### 365

> **They ask:** What is Chemistry called in a .per file?

**Vitruvius:** The name is `ri-chemistry` (technology 47, University, from the Imperial Age on).

```per
(defrule
    (can-research ri-chemistry)
=>
    (research ri-chemistry)
)
```

---

### 366

> **They ask:** What is the exact form of `fe-set-signal`?

**Vitruvius:** Four: `typeOp`, `SignalId`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(fe-set-signal c: 4 c: 1)
```

---

### 367

> **They ask:** How many conditions and actions fit in one AI rule?

**Vitruvius:** In DE: 10,000 rules, 32 elements in a rule, counted together, 16,000 goals, 100 timers, 256 shared goals, 511 strategic numbers, 20 search groups. Older versions have less: UserPatch 16 elements, 512 goals and 50 timers, the first Conquerors only 40 goals.

---

### 368

> **They ask:** When a human ally types 31 I want my AI to attack. What is the rule?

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

### 369

> **They ask:** How many things does `up-projectile-target` take, and in which order?

**Vitruvius:** Three: `ProjectileType`, `compareOp` and `ClassId`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-projectile-target projectile-siege == archery-class)
```

---

### 370

> **They ask:** Can I sell an amount that is stored in a goal?

**Vitruvius:** Yes, with `up-sell-commodity`: both the good and the amount have a prefix, so a goal is written `g: gl-spare`.

```per
(defconst gl-spare 101)

(defrule
    (building-type-count market >= 1)
    (wood-amount > 3000)
=>
    (up-get-fact wood-amount 0 gl-spare)
    (up-modify-goal gl-spare c:- 1500)
    (up-sell-commodity c: wood g: gl-spare)
)
```

---

### 371

> **They ask:** Should I write (train knight) or (train knight-line)?

**Vitruvius:** `(train knight-line)` with `can-train` and a limit by `unit-type-count-total`. The line also holds the cavalier and the paladin, so your count stays right after an upgrade.

```per
(defrule
    (can-train knight-line)
    (unit-type-count-total knight-line < 20)
=>
    (train knight-line)
)
```

---

### 372

> **They ask:** How do I ask for at least six finished knights?

**Vitruvius:** `(unit-type-count knight-line >= 6)`. Those in training are not counted; for these there is `unit-type-count-total`.

```per
(defrule
    (unit-type-count knight-line >= 6)
=>
    (set-goal 101 1)
)
```

---

### 373

> **They ask:** On which difficulties is `(difficulty <= hardest)` true?

**Vitruvius:** On hardest and extreme. The numbers run backwards: easiest 4, easy 3, moderate 2, hard 1, hardest 0, extreme -1.

---

### 374

> **They ask:** Can a goal hold 100000? defconst refuses it.

**Vitruvius:** A goal can, it has 32 bits; a `defconst` or a plain number in the script only from -32768 to 32767. So reckon it: set 1000 and multiply by 100.

```per
(defconst gl-large 101)

(defrule
    (true)
=>
    (set-goal gl-large 1000)
    (up-modify-goal gl-large c:* 100)
    (disable-self)
)
```

---

### 375

> **They ask:** What is the exact form of `fe-cc-effect-amount`?

**Vitruvius:** Four: `EffectId`, `ItemId`, `AttrId` and `Value`. It is an action and stands after `=>`. For example:

```per
(fe-cc-effect-amount effect-add-attribute knight 0 50)
```

---

### 376

> **They ask:** Is there a random message for allies only?

**Vitruvius:** `chat-to-allies-using-range` takes the first sentence's number and how many lie in the row, and picks one of them.

```per
(defrule
    (town-under-attack)
=>
    (chat-to-allies-using-range 22322 1)
    (disable-self)
)
```

---

### 377

> **They ask:** What is the difference between population-headroom and housing-headroom?

**Vitruvius:** `population-headroom` is the population limit minus the room your houses offer: how much more housing makes sense. `housing-headroom` is the room still free in them. In DE the first can fall below 0 when you have too many houses.

```per
(defrule
    (can-build house)
    (housing-headroom < 6)
    (population-headroom > 0)
=>
    (build house)
)
```

---

### 378

> **They ask:** I keep mixing up the parameters of `building-type-count`. Which come in which place?

**Vitruvius:** Three: `BuildingId`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(building-type-count barracks >= 1)
```

---

### 379

> **They ask:** Write villager training with a limit that grows by age and looks at the population limit of the game.

**Vitruvius:** The limit lives in a goal, and the last rule asks nothing else. On small population limits it is brought down.

```per
(defconst gl-most-hands 101)

(defrule
    (true)
=>
    (set-goal gl-most-hands 30)
    (disable-self)
)

(defrule
    (current-age >= feudal-age)
=>
    (set-goal gl-most-hands 45)
    (disable-self)
)

(defrule
    (current-age >= castle-age)
=>
    (set-goal gl-most-hands 90)
    (disable-self)
)

(defrule
    (current-age >= imperial-age)
=>
    (set-goal gl-most-hands 110)
    (disable-self)
)

(defrule
    (population-cap <= 100)
=>
    (up-modify-goal gl-most-hands c:min 50)
)

(defrule
    (can-train villager)
    (unit-type-count-total villager g:< gl-most-hands)
=>
    (train villager)
)

(defrule
    (can-research ri-loom)
    (unit-type-count villager >= 20)
=>
    (research ri-loom)
)

(defrule
    (can-research ri-wheel-barrow)
    (unit-type-count villager >= 30)
=>
    (research ri-wheel-barrow)
)

(defrule
    (can-research ri-hand-cart)
    (unit-type-count villager >= 50)
=>
    (research ri-hand-cart)
)
```

---

### 380

> **They ask:** How does an AI script research Yasama?

**Vitruvius:** The name is `ri-yasama` (technology 484, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-yasama)
=>
    (research ri-yasama)
)
```

---

### 381

> **They ask:** How does my AI react to an ally's flare?

**Vitruvius:** `(up-find-flare gl-flare-x)` writes the place into two goals, and -1 into both if there is none.

```per
(defconst gl-flare-x 101)
(defconst gl-flare-y 102)

(defrule
    (true)
=>
    (up-find-flare gl-flare-x)
)

(defrule
    (up-compare-goal gl-flare-x >= 0)
    (military-population > 5)
=>
    (up-full-reset-search)
    (up-filter-include cmdid-military -1 -1 -1)
    (up-find-local c: all-units-class c: 40)
    (up-target-point gl-flare-x action-patrol -1 -1)
)
```

---

### 382

> **They ask:** How does my AI train the Ballista Elephant and count its upgrades too?

**Vitruvius:** Use the line, `ballista-elephant-line`. In it: Ballista Elephant (`ballista-elephant`, 1120), Elite Ballista Elephant (`elite-ballista-elephant`, 1122). They come from: Castle.

```per
(defrule
    (can-train ballista-elephant-line)
    (unit-type-count-total ballista-elephant-line < 15)
=>
    (train ballista-elephant-line)
)
```

---

### 383

> **They ask:** What is Elite Konnik called in a .per file?

**Vitruvius:** The name is `ri-elite-konnik` (technology 678, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-konnik)
=>
    (research ri-elite-konnik)
)
```

---

### 384

> **They ask:** How does an AI script research Murder Holes?

**Vitruvius:** The name is `ri-murder-holes` (technology 322, University, from the Castle Age on).

```per
(defrule
    (can-research ri-murder-holes)
=>
    (research ri-murder-holes)
)
```

---

### 385

> **They ask:** How do I take all search filters off, without losing the lists?

**Vitruvius:** `(up-reset-filters)`. Filters stay on until you do this, and they work on both sides, so take them off between the search for your men and the search for the enemy's.

```per
(defrule
    (military-population > 5)
=>
    (up-full-reset-search)
    (up-filter-include cmdid-military -1 -1 -1)
    (up-find-local c: all-units-class c: 20)
    (up-reset-filters)
    (disable-self)
)
```

---

### 386

> **They ask:** Write the AI rule that researches Pikeman.

**Vitruvius:** The name is `ri-pikeman` (technology 197, Barracks, from the Castle Age on).

```per
(defrule
    (can-research ri-pikeman)
=>
    (research ri-pikeman)
)
```

---

### 387

> **They ask:** Is there an "exactly one of the two" in AI scripting?

**Vitruvius:** Yes, `xor`: true when one of the two facts is true and the other false. When both are true, it is false.

```per
(defrule
    (xor (players-unit-type-count target-player knight-line > 5) (players-unit-type-count target-player archer-line > 5))
=>
    (set-goal 101 1)
)
```

---

### 388

> **They ask:** How does my AI train the Caravel and count its upgrades too?

**Vitruvius:** Use the line, `caravel-line`. In it: Caravel (`caravel`, 1004), Elite Caravel (`elite-caravel`, 1006). They come from: Dock.

```per
(defrule
    (can-train caravel-line)
    (unit-type-count-total caravel-line < 15)
=>
    (train caravel-line)
)
```

---

### 389

> **They ask:** I keep mixing up the parameters of `up-get-path-distance`. Which come in which place?

**Vitruvius:** Three: `Point`, `Option` and `OutputGoalId`. It is an action and stands after `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. For example:

```per
(up-get-path-distance gl-spot-x 0 gl-way)
```

---

### 390

> **They ask:** How do I recognize a death match in DE?

**Vitruvius:** `(death-match-game)`. In DE it is also true for random map games with ultra-high or infinite resources.

```per
(defrule
    (death-match-game)
    (can-build barracks)
    (building-type-count-total barracks < 6)
=>
    (build barracks)
)
```

---

### 391

> **They ask:** How do I insult my enemies with a random line of the game?

**Vitruvius:** `chat-to-enemies-using-range`, with the number of the first line and the count of lines.

```per
(defrule
    (military-population > 40)
=>
    (chat-to-enemies-using-range 22322 1)
    (disable-self)
)
```

---

### 392

> **They ask:** up-find-remote finds the wrong player's units.

**Vitruvius:** It looks at the player in `sn-focus-player-number`, which is 0, Gaia, at first. Set it before each search.

```per
(defrule
    (strategic-number sn-target-player-number >= 1)
    (unit-type-count knight-line >= 3)
=>
    (up-modify-sn sn-focus-player-number s:= sn-target-player-number)
    (up-full-reset-search)
    (up-find-remote c: villager-class c: 5)
)
```

---

### 393

> **They ask:** When should my AI fetch the second boar?

**Vitruvius:** When `(up-remaining-boar-amount < 120)`: it tells the food left on the present boar. 65535 means that there is no further boar to fetch.

```per
(defrule
    (up-remaining-boar-amount < 120)
    (unit-type-count villager >= 10)
=>
    (set-strategic-number sn-minimum-boar-lure-group-size 1)
)
```

---

### 394

> **They ask:** Suppose the script is read every 10 seconds, at 0, 10, 20 and so on up to 100. At which seconds does it speak?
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
>     (enable-timer t-bell 30)
> )
> ```

**Vitruvius:** At 30, 60, 90. The timer runs 30 seconds and is heard at the first pass after that; then it starts anew from that moment.

---

### 395

> **They ask:** On which difficulties is `(difficulty > hard)` true?

**Vitruvius:** On easiest, easy and moderate. The numbers run backwards: easiest 4, easy 3, moderate 2, hard 1, hardest 0, extreme -1.

---

### 396

> **They ask:** Which word holds the whole line of the Galley in an AI script?

**Vitruvius:** Use the line, `galley-line`. In it: Galley (`galley`, 539), War Galley (`war-galley`, 21), Galleon (`galleon`, 442). They come from: Dock.

```per
(defrule
    (can-train galley-line)
    (unit-type-count-total galley-line < 15)
=>
    (train galley-line)
)
```

---

### 397

> **They ask:** What is Elite Urumi Swordsman called in a .per file?

**Vitruvius:** The name is `ri-elite-urumi-swordsman` (technology 826, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-urumi-swordsman)
=>
    (research ri-elite-urumi-swordsman)
)
```

---

### 398

> **They ask:** How does an AI script research Elite War Elephant?

**Vitruvius:** The name is `ri-elite-war-elephant` (technology 367, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-war-elephant)
=>
    (research ri-elite-war-elephant)
)
```

---

### 399

> **They ask:** How do I roll a die in an AI script?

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

### 400

> **They ask:** I keep mixing up the parameters of `defend-soldier-count`. Which come in which place?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(defend-soldier-count < 5)
```

---

### 401

> **They ask:** Is there one fact that counts units and buildings alike?

**Vitruvius:** `up-object-type-count`. It is handy when the type comes from a goal, `g:`, and may be either.

```per
(defconst gl-wanted 101)

(defrule
    (true)
=>
    (set-goal gl-wanted knight)
    (disable-self)
)

(defrule
    (up-object-type-count g: gl-wanted < 10)
    (up-can-train 0 g: gl-wanted)
=>
    (up-train 0 g: gl-wanted)
)
```

---

### 402

> **They ask:** knight, knight-line, cavalry-class: which do I write where?

**Vitruvius:** `knight-line` for training and counting, since it holds all upgrades. `knight` counts knights only, no cavaliers. Classes such as `cavalry-class` serve for searches and your own counts, and never for `train`.

```per
(defrule
    (can-train knight-line)
    (unit-type-count-total knight-line < 15)
=>
    (train knight-line)
)
```

---

### 403

> **They ask:** I want men from 80 tiles away to help in a fight. 50 seems to be the most.

**Vitruvius:** It is, until `sn-disable-sighted-response-cap` is 1. Set that one first.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-disable-sighted-response-cap 1)
    (set-strategic-number sn-enemy-sighted-response-distance 80)
    (disable-self)
)
```

---

### 404

> **They ask:** How do I put my name into the AI I wrote?

**Vitruvius:** `(set-author-name "...")` takes one text. It goes into the recorded game's data and changes nothing in play.

```per
(defrule
    (true)
=>
    (set-author-name "A friend of Vitruvius")
    (disable-self)
)
```

---

### 405

> **They ask:** How do I let my AI queue a technology while a unit is being trained?

**Vitruvius:** `sn-enable-research-queue` 1, and `sn-enable-training-queue` above 0, for it works only together with that.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-enable-training-queue 2)
    (set-strategic-number sn-enable-research-queue 1)
    (disable-self)
)
```

---

### 406

> **They ask:** What does chat-to-player-using-id need?

**Vitruvius:** The player, and then the sentence's number: `(chat-to-player-using-id 1 22322)`.

```per
(defrule
    (player-in-game 1)
    (current-age >= imperial-age)
=>
    (chat-to-player-using-id 1 22322)
    (disable-self)
)
```

---

### 407

> **They ask:** How does my AI flare its own town when it is attacked?

**Vitruvius:** Get the place into two goals, then `(up-send-flare gl-home-x)`. Allies see it. Put it on a timer or let it happen once.

```per
(defconst gl-home-x 101)
(defconst gl-home-y 102)

(defrule
    (town-under-attack)
    (up-enemy-units-in-town > 5)
=>
    (up-get-point position-self gl-home-x)
    (up-send-flare gl-home-x)
    (disable-self)
)
```

---

### 408

> **They ask:** When should an AI build the next house?

**Vitruvius:** When `(housing-headroom < 5)` or so: that is the free room under your roofs. Ask also whether another house is useful at all, with `population-headroom`.

```per
(defrule
    (can-build house)
    (housing-headroom < 5)
    (population-headroom > 0)
    (up-pending-objects c: house < 2)
=>
    (build house)
)
```

---

### 409

> **They ask:** Write the AI rule that researches Iron Casting.

**Vitruvius:** The name is `ri-iron-casting` (technology 68, Blacksmith, from the Castle Age on).

```per
(defrule
    (can-research ri-iron-casting)
=>
    (research ri-iron-casting)
)
```

---

### 410

> **They ask:** How do I divide my villagers among food, wood, gold and stone?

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

### 411

> **They ask:** I have an AI Script Goal effect with number 3 in my scenario. What is the condition on the AI side?

**Vitruvius:** `(event-detected trigger 3)`. The first word is always `trigger`, and the number is the one you chose in the effect, 0 to 255. It stays true until you acknowledge it.

```per
(defrule
    (event-detected trigger 3)
=>
    (acknowledge-event trigger 3)
    (set-strategic-number sn-percent-attack-soldiers 100)
    (attack-now)
)
```

---

### 412

> **They ask:** How do I let garrisoned men out again?

**Vitruvius:** `(up-ungarrison c: town-center)` empties all town centers. Ask first that the danger is over.

```per
(defrule
    (not (town-under-attack))
    (up-enemy-units-in-town < 1)
=>
    (up-ungarrison c: town-center)
)
```

---

### 413

> **They ask:** Write the AI rule that researches Druzhina.

**Vitruvius:** The name is `ri-druzhina` (technology 513, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-druzhina)
=>
    (research ri-druzhina)
)
```

---

### 414

> **They ask:** I keep mixing up the parameters of `players-stance`. Which come in which place?

**Vitruvius:** Two: `PlayerNumber` and `PlayerStance`. It is a condition and stands before `=>`. For example:

```per
(players-stance 2 enemy)
```

---

### 415

> **They ask:** How do I find out which player number my AI has?

**Vitruvius:** `(player-number 3)` is true for the AI in slot 3. It is the slot and not the color. Inside other commands write `my-player-number`.

```per
(defrule
    (player-number 2)
=>
    (set-strategic-number sn-target-player-number 1)
    (disable-self)
)
```

---

### 416

> **They ask:** I keep mixing up the parameters of `up-point-contains`. Which come in which place?

**Vitruvius:** Three: `Point`, `typeOp` and `ObjectId`. It is a condition and stands before `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-point-contains gl-spot-x c: gold-mine)
```

---

### 417

> **They ask:** Which word holds the whole line of the Magyar Huszar in an AI script?

**Vitruvius:** Use the line, `magyar-huszar-line`. In it: Magyar Huszar (`magyar-huszar`, 869), Elite Magyar Huszar (`elite-magyar-huszar`, 871). They come from: Castle.

```per
(defrule
    (can-train magyar-huszar-line)
    (unit-type-count-total magyar-huszar-line < 15)
=>
    (train magyar-huszar-line)
)
```

---

### 418

> **They ask:** This number is unknown to the game.
>
> ```per
> (defrule
>     (true)
> =>
>     (set-strategic-number sn-attack-soldiers-percent 80)
>     (disable-self)
> )
> ```

**Vitruvius:** There is no `sn-attack-soldiers-percent`. The one you mean is `sn-percent-attack-soldiers`.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-percent-attack-soldiers 80)
    (disable-self)
)
```

---

### 419

> **They ask:** What is the exact form of `up-copy-point`?

**Vitruvius:** Two: `Point` and `Point`. It is an action and stands after `=>`. It writes into `Point`, so that must be the number or name of a goal. For example:

```per
(up-copy-point gl-spot-x gl-home-x)
```

---

### 420

> **They ask:** What is Timurid Siegecraft called in a .per file?

**Vitruvius:** The name is `ri-timurid-siegecraft` (technology 688, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-timurid-siegecraft)
=>
    (research ri-timurid-siegecraft)
)
```

---

### 421

> **They ask:** How does an AI script research Heavy Cavalry Archer?

**Vitruvius:** The name is `ri-heavy-cavalry-archer` (technology 218, Archery Range, from the Imperial Age on).

```per
(defrule
    (can-research ri-heavy-cavalry-archer)
=>
    (research ri-heavy-cavalry-archer)
)
```

---

### 422

> **They ask:** Does my AI know how many knights the enemy has, or only what it has seen?

**Vitruvius:** `players-unit-type-count`, `players-building-type-count` and the like count only what was seen, and things long unseen are forgotten or kept too long. `players-population`, `players-military-population`, `players-civilian-population` and `players-score` are exact. The `cc-` commands see everything and are cheats.

---

### 423

> **They ask:** How does an AI script research Hussar?

**Vitruvius:** The name is `ri-hussar` (technology 428, Stable, from the Imperial Age on).

```per
(defrule
    (can-research ri-hussar)
=>
    (research ri-hussar)
)
```

---

### 424

> **They ask:** How many things does `unit-type-count` take, and in which order?

**Vitruvius:** Three: `UnitId`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(unit-type-count knight-line >= 6)
```

---

### 425

> **They ask:** Can an AI carry a version number?

**Vitruvius:** `(set-author-version "1.2")`, as a text. It is stored in the recorded game and has no effect on play.

```per
(defrule
    (true)
=>
    (set-author-version "1.2")
    (disable-self)
)
```

---

### 426

> **They ask:** Which word holds the whole line of the Centurion in an AI script?

**Vitruvius:** Use the line, `centurion-line`. In it: Centurion (`centurion`, 1790), Elite Centurion (`elite-centurion`, 1792). They come from: Castle.

```per
(defrule
    (can-train centurion-line)
    (unit-type-count-total centurion-line < 15)
=>
    (train centurion-line)
)
```

---

### 427

> **They ask:** Three alternatives, and the game refuses them.
>
> ```per
> (defrule
>     (can-train archer-line)
>     (or (wood-amount > 800) (town-under-attack) (military-population < 10))
> =>
>     (train archer-line)
> )
> ```

**Vitruvius:** `or` takes exactly two facts. Put the second and third into an `or` of their own.

```per
(defrule
    (can-train archer-line)
    (or (wood-amount > 800) (or (town-under-attack) (military-population < 10)))
=>
    (train archer-line)
)
```

---

### 428

> **They ask:** How does my AI train the Battle Elephant and count its upgrades too?

**Vitruvius:** Use the line, `battle-elephant-line`. In it: Battle Elephant (`battle-elephant`, 1132), Elite Battle Elephant (`elite-battle-elephant`, 1134). They come from: Stable.

```per
(defrule
    (can-train battle-elephant-line)
    (unit-type-count-total battle-elephant-line < 15)
=>
    (train battle-elephant-line)
)
```

---

### 429

> **They ask:** What is the difference between building-available and can-build?

**Vitruvius:** `building-available` asks only whether civilization, age and earlier buildings allow it, and not whether you can pay. So it can tell you when to begin saving.

```per
(defrule
    (building-available castle)
    (building-type-count-total castle < 1)
=>
    (set-escrow-percentage stone 100)
)
```

---

### 430

> **They ask:** Farms far from any mill stay around. How do I remove them?

**Vitruvius:** `(up-delete-distant-farms c: 6)` deletes each farm farther than 6 tiles from its drop-off place.

```per
(defrule
    (idle-farm-count > 3)
    (current-age >= castle-age)
=>
    (up-delete-distant-farms c: 8)
    (disable-self)
)
```

---

### 431

> **They ask:** I set 80 percent attackers, and on Easy I read 40. Who changed my number?

**Vitruvius:** The engine: on lower difficulties it shrinks the numbers for attack groups and attack percentages as you set them. `sn-do-not-scale-for-difficulty-level` 1 stops that, but it must be set before the others.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-do-not-scale-for-difficulty-level 1)
    (set-strategic-number sn-percent-attack-soldiers 80)
    (disable-self)
)
```

---

### 432

> **They ask:** How do I test for Black Forest in a rule?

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

### 433

> **They ask:** What is wrong here?
>
> ```per
> (defrule
>     (can-train spearman-line
>     (unit-type-count-total spearman-line < 15)
> =>
>     (train spearman-line)
> )
> ```

**Vitruvius:** A bracket is missing at the end of the first condition.

```per
(defrule
    (can-train spearman-line)
    (unit-type-count-total spearman-line < 15)
=>
    (train spearman-line)
)
```

---

### 434

> **They ask:** Write the AI rule that researches Elite Turtle Ship.

**Vitruvius:** The name is `ri-elite-turtle-ship` (technology 448, Dock, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-turtle-ship)
=>
    (research ri-elite-turtle-ship)
)
```

---

### 435

> **They ask:** I keep mixing up the parameters of `up-point-explored`. Which come in which place?

**Vitruvius:** Three: `Point`, `compareOp` and `ExploredState`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-point-explored gl-spot-x == explored-no)
```

---

### 436

> **They ask:** What do I need besides (build stable)?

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

### 437

> **They ask:** How do I know that a building is still waiting for a place?

**Vitruvius:** `(up-pending-placement c: castle)` is true while the order waits for a spot. If that lasts long, the town may be too small.

```per
(defconst t-stuck 3)

(defrule
    (up-pending-placement c: castle)
    (strategic-number sn-maximum-town-size < 40)
=>
    (up-modify-sn sn-maximum-town-size c:+ 1)
)
```

---

### 438

> **They ask:** What is Corvinian Army/Mercenaries called in a .per file?

**Vitruvius:** The name is `ri-corvinian-army` (technology 514, Castle, from the Castle Age on). Not `ri-corvinian-army-mercenaries`: the game keeps its own old word here.

```per
(defrule
    (can-research ri-corvinian-army)
=>
    (research ri-corvinian-army)
)
```

---

### 439

> **They ask:** I keep mixing up the parameters of `up-allied-sn`. Which come in which place?

**Vitruvius:** Four: `PlayerNumber`, `SnId`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-allied-sn any-computer-ally sn-target-player-number == 2)
```

---

### 440

> **They ask:** How many things does `players-unit-type-count` take, and in which order?

**Vitruvius:** Four: `PlayerNumber`, `UnitId`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(players-unit-type-count any-enemy knight-line > 5)
```

---

### 441

> **They ask:** May my AI take over units that belong to Gaia?

**Vitruvius:** `sn-allow-capturing-gaia-units` above 0 allows it in DE.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-allow-capturing-gaia-units 1)
    (disable-self)
)
```

---

### 442

> **They ask:** I compare my goal and get an error.
>
> ```per
> (defconst gl-stage 101)
> (defrule
>     (up-compare-goal gl-stage = 1)
> =>
>     (attack-now)
>     (set-goal gl-stage 0)
> )
> ```

**Vitruvius:** A single `=` compares nothing. Write `==`.

```per
(defconst gl-stage 101)

(defrule
    (up-compare-goal gl-stage == 1)
=>
    (attack-now)
    (set-goal gl-stage 0)
)
```

---

### 443

> **They ask:** What does `gl-sum` hold after 6 passes?
>
> ```per
> (defconst gl-sum 101)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-sum 10)
>     (disable-self)
> )
>
> (defrule
>     (true)
> =>
>     (up-modify-goal gl-sum c:+ 2)
> )
> ```

**Vitruvius:** 22. The first rule works once and sets 10. The second works in every pass, also in the first: 6 times 2 is 12, and 10 makes 22.

---

### 444

> **They ask:** The unit alone is not enough, it seems.
>
> ```per
> (defrule
>     (up-can-train cavalry-archer-line)
>     (unit-type-count-total cavalry-archer-line < 5)
> =>
>     (up-train cavalry-archer-line)
> )
> ```

**Vitruvius:** The `up-` form wants the escrow goal, or 0, and then `c:` before the unit.

```per
(defrule
    (up-can-train 0 c: cavalry-archer-line)
    (unit-type-count-total cavalry-archer-line < 5)
=>
    (up-train 0 c: cavalry-archer-line)
)
```

---

### 445

> **They ask:** In my scenario the AI must know when player 1 places a wonder, seen or not.

**Vitruvius:** `cc-players-building-type-count` counts through the fog. It is a cheat and fair only in scenarios.

```per
(defrule
    (cc-players-building-type-count 1 wonder > 0)
=>
    (set-strategic-number sn-percent-attack-soldiers 100)
    (attack-now)
    (disable-self)
)
```

---

### 446

> **They ask:** How do I undo fe-exclude-from-attack-group?

**Vitruvius:** `(fe-reset-attack-group-exclusion-list)` empties the whole list, and then all types may attack again.

```per
(defrule
    (current-age >= imperial-age)
=>
    (fe-reset-attack-group-exclusion-list)
    (disable-self)
)
```

---

[Next page](ai_guide_v1_04.md)
