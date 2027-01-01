# AI scripts: every command, the laws, mendings, and whole AIs, page 2 of 10

### 153

> **They ask:** Can my AI change its name during the game?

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

### 154

> **They ask:** How does an AI script research Silk Armor?

**Vitruvius:** The name is `ri-silk-armor` (technology 687, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-silk-armor)
=>
    (research ri-silk-armor)
)
```

---

### 155

> **They ask:** My timer fires only once. How do I make it repeat?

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

### 156

> **They ask:** What is Elite War Wagon called in a .per file?

**Vitruvius:** The name is `ri-elite-war-wagon` (technology 450, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-war-wagon)
=>
    (research ri-elite-war-wagon)
)
```

---

### 157

> **They ask:** How do I write a comment in a .per file?

**Vitruvius:** With `;`. Everything behind it on that line is ignored. There are no comments over several lines.

```per
; this rule keeps the houses coming

(defrule
    (can-build house)
    (housing-headroom < 5)
    (population-headroom > 0)
=>
    (build house)
)
```

---

### 158

> **They ask:** Why is the building rule refused?
>
> ```per
> (defrule
>     (can-train barracks)
>     (unit-type-count-total barracks < 2)
> =>
>     (build barracks)
> )
> ```

**Vitruvius:** `build` is asked for, but the condition is that of a unit. Buildings have `can-build` and `building-type-count-total`.

```per
(defrule
    (can-build barracks)
    (building-type-count-total barracks < 2)
=>
    (build barracks)
)
```

---

### 159

> **They ask:** What is the exact form of `up-cc-add-resource`?

**Vitruvius:** Four: `typeOp`, `ResourceType`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-cc-add-resource c: amount-food g: gl-gift)
```

---

### 160

> **They ask:** How does my AI train the Spearman and count its upgrades too?

**Vitruvius:** Use the line, `spearman-line`. In it: Spearman (`spearman`, 93), Pikeman (`pikeman`, 358), Halberdier (`halberdier`, 359). They come from: Barracks.

```per
(defrule
    (can-train spearman-line)
    (unit-type-count-total spearman-line < 15)
=>
    (train spearman-line)
)
```

---

### 161

> **They ask:** What is the condition for "at least 650 stone"?

**Vitruvius:** `(stone-amount >= 650)`. It counts escrowed stone as well.

```per
(defrule
    (stone-amount >= 650)
    (can-build castle)
=>
    (build castle)
)
```

---

### 162

> **They ask:** How do I turn spare stone into gold with an AI rule?

**Vitruvius:** `(sell-commodity stone)` sells 100 of it. Keep a reserve and a lowest price in the conditions.

```per
(defrule
    (can-sell-commodity stone)
    (stone-amount > 1200)
    (commodity-selling-price stone > 40)
=>
    (sell-commodity stone)
)
```

---

### 163

> **They ask:** How does a rule call an XS function?

**Vitruvius:** `(xs-script-call "name")` calls a function without parameters from an included `.xs` file. A wrong name gives no error and does nothing. As a condition it counts as false when the function gives back 0, false or nothing, so let it return true. Numbers come back to the AI through `xsSetGoal`.

```per
(include "counting.xs")
(defconst t-count 1)

(defrule
    (true)
=>
    (enable-timer t-count 30)
    (disable-self)
)

(defrule
    (timer-triggered t-count)
=>
    (xs-script-call "countWolves")
    (enable-timer t-count 30)
)
```

---

### 164

> **They ask:** Write the AI rule that researches Arson.

**Vitruvius:** The name is `ri-arson` (technology 602, Barracks, from the Castle Age on).

```per
(defrule
    (can-research ri-arson)
=>
    (research ri-arson)
)
```

---

### 165

> **They ask:** I set up-set-offense-priority but nothing changes. What is missing?

**Vitruvius:** `(up-set-offense-priority c: town-center c: 11)`, where 11 is the highest there is. It works only after `sn-enable-offensive-priority` has been set to 1, and only for `attack-now` and attack groups. Name the base unit or a class, not a line.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-enable-offensive-priority 1)
    (up-set-offense-priority c: town-center c: 11)
    (up-set-offense-priority c: wall-class c: -1)
    (disable-self)
)
```

---

### 166

> **They ask:** These two goals change each other.
>
> ```per
> (defconst gl-plan 101)
> (defconst gl-other 101)
> (defrule
>     (true)
> =>
>     (set-goal gl-plan 2)
>     (set-goal gl-other 7)
>     (disable-self)
> )
> ```

**Vitruvius:** Both names carry the same number, so they are one goal. Give each its own.

```per
(defconst gl-plan 101)
(defconst gl-other 102)

(defrule
    (true)
=>
    (set-goal gl-plan 2)
    (set-goal gl-other 7)
    (disable-self)
)
```

---

### 167

> **They ask:** What is the exact form of `difficulty`?

**Vitruvius:** Two: `compareOp` and `Difficulty`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(difficulty <= hard)
```

---

### 168

> **They ask:** How many things does `up-cross-tiles` take, and in which order?

**Vitruvius:** Four: `Point`, `Point`, `typeOp` and `Value`. It is an action and stands after `=>`. It writes into `Point`, so that must be the number or name of a goal. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-cross-tiles gl-spot-x gl-foe-x c: 15)
```

---

### 169

> **They ask:** How do I wake a rule that ended with (disable-self)?

**Vitruvius:** You cannot. `enable-rule` was never finished and must not be used. Let the rule depend on a goal, and set that goal when it shall work again.

```per
(defconst gl-call 101)

(defrule
    (true)
=>
    (set-goal gl-call 1)
    (disable-self)
)

(defrule
    (goal gl-call 1)
    (town-under-attack)
=>
    (chat-to-allies "Help!")
    (set-goal gl-call 0)
)

(defrule
    (goal gl-call 0)
    (not (town-under-attack))
=>
    (set-goal gl-call 1)
)
```

---

### 170

> **They ask:** Can an AI say the name of the map?

**Vitruvius:** `(up-store-map-name 0)` stores it without the file ending, 1 with it. Then print it with `%s`.

```per
(defrule
    (game-time > 5)
=>
    (up-store-map-name 0)
    (up-chat-data-to-all "So this is %s. A fine place to conquer." c: 7031232)
    (disable-self)
)
```

---

### 171

> **They ask:** Can I use up-guard-unit to protect my king?

**Vitruvius:** It sets one unit to guard another: `(up-guard-unit king c: knight)`. But in DE it is known to crash the game, above all in rules that repeat or name a line. Better leave it out, or use it once with a plain unit.

```per
(defconst king 434)

(defrule
    (regicide-game)
    (unit-type-count knight >= 1)
=>
    (up-guard-unit king c: knight)
    (disable-self)
)
```

---

### 172

> **They ask:** My towers are always placed on hills and not where I need them.

**Vitruvius:** `sn-ignore-tower-elevation` 1 ends the search for high ground.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-ignore-tower-elevation 1)
    (disable-self)
)
```

---

### 173

> **They ask:** Suppose the script is read every 10 seconds, at 0, 10, 20 and so on up to 100. At which seconds does it speak?
>
> ```per
> (defconst t-bell 1)
>
> (defrule
>     (true)
> =>
>     (enable-timer t-bell 25)
>     (disable-self)
> )
>
> (defrule
>     (timer-triggered t-bell)
> =>
>     (chat-to-allies "Ding.")
>     (enable-timer t-bell 25)
> )
> ```

**Vitruvius:** At 30, 60, 90. The timer runs 25 seconds and is heard at the first pass after that; then it starts anew from that moment.

---

### 174

> **They ask:** How do I read a fact about the player I am attacking?

**Vitruvius:** `(up-get-target-fact military-population 0 gl-his)` asks for the player in `sn-target-player-number`.

```per
(defconst gl-his 101)

(defrule
    (strategic-number sn-target-player-number >= 1)
=>
    (up-get-target-fact military-population 0 gl-his)
)
```

---

### 175

> **They ask:** The position is never right.
>
> ```per
> (defconst gl-spot-x 7)
> (defconst gl-spot-y 8)
> (defrule
>     (current-age >= castle-age)
> =>
>     (up-get-point position-self gl-spot-x)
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
    (up-get-point position-self gl-spot-x)
    (up-send-flare gl-spot-x)
    (disable-self)
)
```

---

### 176

> **They ask:** Read every 10 seconds from 0 to 60: how often does this speak?
>
> ```per
> (defconst t-bell 1)
>
> (defrule
>     (true)
> =>
>     (enable-timer t-bell 20)
>     (disable-self)
> )
>
> (defrule
>     (timer-triggered t-bell)
> =>
>     (chat-to-allies "Ding.")
> )
> ```

**Vitruvius:** 5 times, at 20, 30, 40, 50, 60. Nobody starts the timer again or disables it, so it stays triggered and the rule fires in every pass from second 20 on. Add `(enable-timer t-bell 20)` or `(disable-timer t-bell)` to that rule.

---

### 177

> **They ask:** How do I answer rams in my town?

**Vitruvius:** `(up-unit-type-in-town c: battering-ram-line > 0)` counts one kind of enemy in your town. Answer with swordsmen, for arrows do rams no harm.

```per
(defrule
    (up-unit-type-in-town c: battering-ram-line > 0)
    (can-train militiaman-line)
    (unit-type-count-total militiaman-line < 12)
=>
    (train militiaman-line)
)
```

---

### 178

> **They ask:** Write the AI rule that researches Kshatriyas.

**Vitruvius:** The name is `ri-kshatriyas` (technology 835, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-kshatriyas)
=>
    (research ri-kshatriyas)
)
```

---

### 179

> **They ask:** Food is 50 and wood is 50. Does this rule speak?
>
> ```per
> (defrule
>     (and (food-amount > 200) (wood-amount > 200))
> =>
>     (chat-to-allies "Yes.")
> )
> ```

**Vitruvius:** No. The first fact is false, the second false, and `and` is true only if both are.

---

### 180

> **They ask:** This greeting is refused.
>
> ```per
> (defrule
>     (current-age castle-age)
> =>
>     (chat-to-allies "I have arrived.")
>     (disable-self)
> )
> ```

**Vitruvius:** The comparison is missing between `current-age` and the age.

```per
(defrule
    (current-age >= castle-age)
=>
    (chat-to-allies "I have arrived.")
    (disable-self)
)
```

---

### 181

> **They ask:** Nobody sets this goal before it is counted. What does it hold after 3 passes?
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

**Vitruvius:** 2. Every goal begins at -1, not at 0, so 3 steps lead to 2. Set it to 0 in a first rule with `(disable-self)`.

---

### 182

> **They ask:** Write the AI rule that researches Devotion.

**Vitruvius:** The name is `ri-devotion` (technology 46, Monastery, from the Castle Age on).

```per
(defrule
    (can-research ri-devotion)
=>
    (research ri-devotion)
)
```

---

### 183

> **They ask:** Why is town-under-attack true when my army fights far away?

**Vitruvius:** It reports an attack on anything of yours inside `sn-maximum-town-size`. If that number is large, because you attack by town size, the enemy's town lies inside it too. It also rings for a wolf that bites a villager, so ask for enemy soldiers as well.

```per
(defrule
    (town-under-attack)
    (up-enemy-units-in-town > 3)
=>
    (set-strategic-number sn-percent-enemy-sighted-response 100)
)
```

---

### 184

> **They ask:** How do I do something three minutes after reaching the Castle Age?

**Vitruvius:** `(current-age-time >= 180)` counts the seconds since this age began.

```per
(defrule
    (current-age == castle-age)
    (current-age-time >= 180)
    (can-build town-center)
    (building-type-count-total town-center < 3)
=>
    (build town-center)
)
```

---

### 185

> **They ask:** How do I move some villagers off gold?

**Vitruvius:** First change the gatherer percentages, then `(up-retask-gatherers gold c: 5)` takes five from gold to where they are wanted.

```per
(defrule
    (gold-amount > 3000)
    (strategic-number sn-gold-gatherer-percentage > 20)
=>
    (set-strategic-number sn-gold-gatherer-percentage 15)
    (set-strategic-number sn-food-gatherer-percentage 50)
    (set-strategic-number sn-wood-gatherer-percentage 35)
    (set-strategic-number sn-stone-gatherer-percentage 0)
    (up-retask-gatherers gold c: 5)
)
```

---

### 186

> **They ask:** How do I know what attacked my town last?

**Vitruvius:** `(up-attacker-class == archery-class)` compares the class of the last attacker that raised the alarm.

```per
(defrule
    (town-under-attack)
    (up-attacker-class == archery-class)
    (can-train skirmisher-line)
=>
    (train skirmisher-line)
)
```

---

### 187

> **They ask:** What is Imperial Skirmisher called in a .per file?

**Vitruvius:** The name is `ri-imperial-skirmisher` (technology 655, Archery Range, from the Imperial Age on).

```per
(defrule
    (can-research ri-imperial-skirmisher)
=>
    (research ri-imperial-skirmisher)
)
```

---

### 188

> **They ask:** attack-now leaves a quarter of my men at home. How do I send them all?

**Vitruvius:** `sn-percent-attack-soldiers` is 75 at first. Set 100 for everyone. It counts at the next `attack-now`.

```per
(defconst t-all-out 1)

(defrule
    (true)
=>
    (enable-timer t-all-out 60)
    (disable-self)
)

(defrule
    (timer-triggered t-all-out)
    (military-population >= 60)
=>
    (set-strategic-number sn-percent-attack-soldiers 100)
    (attack-now)
    (enable-timer t-all-out 300)
)
```

---

### 189

> **They ask:** How do I find out how much gold is still missing for my plan?

**Vitruvius:** `(up-get-cost-delta gl-left-food)` fills four goals with your store minus the plan, in the order food, wood, stone, gold. A negative number is what you lack.

```per
(defconst gl-cost-food 101)
(defconst gl-left-food 111)
(defconst gl-left-wood 112)
(defconst gl-left-stone 113)
(defconst gl-left-gold 114)

(defrule
    (true)
=>
    (up-setup-cost-data 1 gl-cost-food)
    (up-add-object-cost c: knight c: 5)
    (up-get-cost-delta gl-left-food)
)

(defrule
    (up-compare-goal gl-left-gold < 0)
=>
    (set-strategic-number sn-gold-gatherer-percentage 40)
    (set-strategic-number sn-food-gatherer-percentage 40)
    (set-strategic-number sn-wood-gatherer-percentage 20)
    (set-strategic-number sn-stone-gatherer-percentage 0)
)
```

---

### 190

> **They ask:** What counts toward the 32 elements of a rule?

**Vitruvius:** Each condition, each action, and each logical word. `(or (a) (b))` is three. `defrule` and `=>` are not counted.

---

### 191

> **They ask:** Write the research order of the blacksmith for an archer AI.

**Vitruvius:** Each waits for enough archers to be worth it. Since the rules stand in order, the first ones get the food and gold first.

```per
(defrule
    (can-build blacksmith)
    (current-age >= feudal-age)
    (building-type-count-total blacksmith < 1)
    (unit-type-count archer-line >= 4)
=>
    (build blacksmith)
)

(defrule
    (can-research ri-fletching)
    (unit-type-count archer-line >= 5)
=>
    (research ri-fletching)
)

(defrule
    (can-research ri-padded-archer-armor)
    (unit-type-count archer-line >= 8)
=>
    (research ri-padded-archer-armor)
)

(defrule
    (can-research ri-bodkin-arrow)
    (unit-type-count archer-line >= 10)
=>
    (research ri-bodkin-arrow)
)

(defrule
    (can-research ri-leather-archer-armor)
    (unit-type-count archer-line >= 14)
=>
    (research ri-leather-archer-armor)
)

(defrule
    (can-research ri-bracer)
    (unit-type-count archer-line >= 18)
=>
    (research ri-bracer)
)

(defrule
    (can-research ri-ring-archer-armor)
    (unit-type-count archer-line >= 20)
=>
    (research ri-ring-archer-armor)
)
```

---

### 192

> **They ask:** May I jump over rules that stand in a #load-if block?

**Vitruvius:** Better not. The jump counts only rules that were read, so the distance changes with the map and the civilization. Keep a jump and all it passes over inside the same block.

---

### 193

> **They ask:** How does an AI script research Legionary?

**Vitruvius:** The name is `ri-legionary` (technology 885, Barracks, from the Imperial Age on).

```per
(defrule
    (can-research ri-legionary)
=>
    (research ri-legionary)
)
```

---

### 194

> **They ask:** What is wrong here?
>
> ```per
> (defrule
>     (can-train camel-line
>     (unit-type-count-total camel-line < 12)
> =>
>     (train camel-line)
> )
> ```

**Vitruvius:** A bracket is missing at the end of the first condition.

```per
(defrule
    (can-train camel-line)
    (unit-type-count-total camel-line < 12)
=>
    (train camel-line)
)
```

---

### 195

> **They ask:** My limit does not work.
>
> ```per
> (defrule
>     (can-train archer-line)
>     (unit-type-count-total < archer-line 25)
> =>
>     (train archer-line)
> )
> ```

**Vitruvius:** The name must stand before the comparison: first which unit, then `<`, then how many.

```per
(defrule
    (can-train archer-line)
    (unit-type-count-total archer-line < 25)
=>
    (train archer-line)
)
```

---

### 196

> **They ask:** How does an AI script research Paladin?

**Vitruvius:** The name is `ri-paladin` (technology 265, Stable, from the Imperial Age on).

```per
(defrule
    (can-research ri-paladin)
=>
    (research ri-paladin)
)
```

---

### 197

> **They ask:** What states does a timer have?

**Vitruvius:** Three: disabled at first, running after `enable-timer`, and triggered when its time is over. Triggered lasts until you start it again or disable it. So the rule that answers must do one of the two.

```per
(defconst t-wave 1)

(defrule
    (true)
=>
    (enable-timer t-wave 90)
    (disable-self)
)

(defrule
    (timer-triggered t-wave)
=>
    (chat-to-allies "Ninety seconds more.")
    (enable-timer t-wave 90)
)
```

---

### 198

> **They ask:** What is the exact form of `up-modify-sn`?

**Vitruvius:** Three: `SnId`, `mathOp` and `Value`. It may stand on either side of `=>`. It writes into `SnId`, so that must be the number or name of a goal. A `mathOp` such as `c:+` needs its letter. For example:

```per
(up-modify-sn sn-maximum-town-size c:+ 2)
```

---

### 199

> **They ask:** Which word holds the whole line of the Longboat in an AI script?

**Vitruvius:** Use the line, `longboat-line`. In it: Longboat (`longboat`, 250), Elite Longboat (`elite-longboat`, 533). They come from: Dock.

```per
(defrule
    (can-train longboat-line)
    (unit-type-count-total longboat-line < 15)
=>
    (train longboat-line)
)
```

---

### 200

> **They ask:** How does an AI script research Bodkin Arrow?

**Vitruvius:** The name is `ri-bodkin-arrow` (technology 200, Blacksmith, from the Castle Age on).

```per
(defrule
    (can-research ri-bodkin-arrow)
=>
    (research ri-bodkin-arrow)
)
```

---

### 201

> **They ask:** How do I switch a rule off while I test, without deleting it?

**Vitruvius:** Put `(false)` among its conditions: then it can never fire. Putting a `;` before each of its lines does the same.

```per
(defrule
    (false)
    (can-build castle)
=>
    (build castle)
)
```

---

### 202

> **They ask:** My conditions and actions are mixed up, I think.
>
> ```per
> (defrule
>     (train knight-line)
>     (unit-type-count-total knight-line < 20)
> =>
>     (can-train knight-line)
> )
> ```

**Vitruvius:** `train` is an action and belongs after `=>`; `can-train` is the condition before it.

```per
(defrule
    (can-train knight-line)
    (unit-type-count-total knight-line < 20)
=>
    (train knight-line)
)
```

---

### 203

> **They ask:** Who owns the tower that is shooting at me?

**Vitruvius:** `(up-get-projectile-player projectile-watch-tower gl-who)` stores the player who last shot with that kind of missile.

```per
(defconst gl-who 101)

(defrule
    (up-projectile-detected projectile-watch-tower < 2000)
=>
    (up-get-projectile-player projectile-watch-tower gl-who)
)

(defrule
    (up-compare-goal gl-who >= 1)
    (not (player-in-game target-player))
=>
    (up-modify-sn sn-target-player-number g:= gl-who)
)
```

---

### 204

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
>     (set-goal gl-round 11)
>     (set-goal gl-cut 11)
>     (set-goal gl-rest 11)
>     (up-modify-goal gl-round c:/ 3)
>     (up-modify-goal gl-cut c:z/ 3)
>     (up-modify-goal gl-rest c:mod 3)
>     (disable-self)
> )
> ```

**Vitruvius:** `gl-round` 4, `gl-cut` 3, `gl-rest` 2. 11 by 3 is 3.67; `/` rounds it to the nearest, `z/` cuts it off, and `mod` gives what is left.

---

### 205

> **They ask:** My flags are all up at the start, though I raised none.

**Vitruvius:** The goal holds -1 until you set it, and -1 has every flag up. Set it to 0 in the first rule.

```per
(defconst gl-seen 101)

(defrule
    (true)
=>
    (set-goal gl-seen 0)
    (disable-self)
)
```

---

### 206

> **They ask:** How many things does `up-unit-type-in-town` take, and in which order?

**Vitruvius:** Four: `typeOp`, `UnitId`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-unit-type-in-town c: battering-ram-line > 0)
```

---

### 207

> **They ask:** Can new soldiers wait inside the castle instead of stepping out?

**Vitruvius:** `(up-gather-inside c: castle c: 1)` keeps trained and garrisoned units inside. -1 keeps only the garrisoned ones, and 0 lets all out as usual.

```per
(defrule
    (military-population <= 30)
    (building-type-count castle >= 1)
=>
    (up-gather-inside c: castle c: 1)
)

(defrule
    (military-population > 30)
=>
    (up-gather-inside c: castle c: 0)
)
```

---

### 208

> **They ask:** On Nomad my villagers should look for a place first. How many may explore, and how do I say it?

**Vitruvius:** `sn-cap-civilian-explorers` is the number of villagers who may explore. Let it be above 0 only where there is no town center yet, and put it back to 0 afterwards.

```per
(defrule
    (building-type-count-total town-center < 1)
=>
    (set-strategic-number sn-cap-civilian-explorers 3)
)

(defrule
    (building-type-count-total town-center >= 1)
=>
    (set-strategic-number sn-cap-civilian-explorers 0)
)
```

---

### 209

> **They ask:** Can an AI raise a scenario event by itself, for its own rules?

**Vitruvius:** `(up-set-event c: 7 c: 1)` sets event 7 as if the scenario had done it, and a 0 clears it.

```per
(defrule
    (game-time > 900)
=>
    (up-set-event c: 7 c: 1)
    (disable-self)
)

(defrule
    (event-detected trigger 7)
=>
    (acknowledge-event trigger 7)
    (chat-to-allies "I march.")
)
```

---

### 210

> **They ask:** I keep mixing up the parameters of `up-can-build`. Which come in which place?

**Vitruvius:** Three: `EscrowGoalId`, `typeOp` and `BuildingId`. It is a condition and stands before `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-can-build 0 c: market)
```

---

### 211

> **They ask:** Write the rules by which an AI saves in escrow for the next age and then goes up.

**Vitruvius:** When enough villagers work and the needed buildings stand, part of the income goes into escrow. The moment escrow and store together suffice, all is released, and the saving ends.

```per
(defconst gl-save 101)

(defrule
    (true)
=>
    (set-goal gl-save 0)
    (disable-self)
)

; to the Feudal Age without saving

(defrule
    (can-research feudal-age)
    (unit-type-count villager >= 21)
=>
    (research feudal-age)
)

; to the Castle Age

(defrule
    (current-age == feudal-age)
    (unit-type-count villager >= 26)
    (building-type-count-total blacksmith >= 1)
    (goal gl-save 0)
=>
    (set-escrow-percentage food 60)
    (set-escrow-percentage gold 60)
    (set-goal gl-save 1)
)

(defrule
    (can-research-with-escrow castle-age)
=>
    (release-escrow food)
    (release-escrow gold)
    (research castle-age)
)

(defrule
    (current-age == castle-age)
    (goal gl-save 1)
=>
    (set-escrow-percentage food 0)
    (set-escrow-percentage gold 0)
    (set-goal gl-save 2)
)

; to the Imperial Age

(defrule
    (current-age == castle-age)
    (current-age-time > 240)
    (unit-type-count villager >= 60)
    (goal gl-save 2)
=>
    (set-escrow-percentage food 50)
    (set-escrow-percentage gold 50)
    (set-goal gl-save 3)
)

(defrule
    (can-research-with-escrow imperial-age)
=>
    (release-escrow food)
    (release-escrow gold)
    (research imperial-age)
)

(defrule
    (current-age == imperial-age)
    (goal gl-save 3)
=>
    (set-escrow-percentage food 0)
    (set-escrow-percentage gold 0)
    (set-goal gl-save 4)
)
```

---

### 212

> **They ask:** How do I tell my attackers to go for town centers first?

**Vitruvius:** `(up-set-offense-priority c: town-center c: 11)`, where 11 is the highest there is. It works only after `sn-enable-offensive-priority` has been set to 1, and only for `attack-now` and attack groups. Name the base unit or a class, not a line.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-enable-offensive-priority 1)
    (up-set-offense-priority c: town-center c: 11)
    (up-set-offense-priority c: wall-class c: -1)
    (disable-self)
)
```

---

### 213

> **They ask:** How does an AI script research Gambesons?

**Vitruvius:** The name is `ri-gambesons` (technology 875, Barracks, from the Castle Age on).

```per
(defrule
    (can-research ri-gambesons)
=>
    (research ri-gambesons)
)
```

---

### 214

> **They ask:** How many things does `up-get-point-terrain` take, and in which order?

**Vitruvius:** Two: `Point` and `Terrain`. It is an action and stands after `=>`. It writes into `Terrain`, so that must be the number or name of a goal. For example:

```per
(up-get-point-terrain gl-spot-x gl-ground)
```

---

### 215

> **They ask:** How do I dissolve a group?

**Vitruvius:** `(up-reset-group c: 1)` empties it. If you gave its men a flag with `up-modify-group-flag`, take that off first.

```per
(defrule
    (town-under-attack)
    (up-group-size c: 1 >= 1)
=>
    (up-modify-group-flag 0 c: 1)
    (up-reset-group c: 1)
)
```

---

### 216

> **They ask:** Which word holds the whole line of the Demolition Raft in an AI script?

**Vitruvius:** Use the line, `demolition-ship-line`. In it: Demolition Raft (`demo-raft`, 1104), Demolition Ship (non-WK) (`demolition-ship`, 527), Heavy Demolition Ship (`heavy-demolition-ship`, 528). They come from: Dock. Mind the name of the first: it is `demo-raft`, not `demolition-raft`.

```per
(defrule
    (can-train demolition-ship-line)
    (unit-type-count-total demolition-ship-line < 15)
=>
    (train demolition-ship-line)
)
```

---

### 217

> **They ask:** How do I find out to what my spearmen have been upgraded?

**Vitruvius:** `(up-get-upgrade-id my-player-number 0 gl-type gl-now)` takes the base type from one goal and writes the present type into the other. It wants one certain player.

```per
(defconst gl-type 101)
(defconst gl-now 102)

(defrule
    (current-age >= imperial-age)
=>
    (set-goal gl-type spearman-line)
    (up-get-upgrade-id my-player-number 0 gl-type gl-now)
    (up-store-type-name g: gl-now)
    (up-chat-data-to-all "My line now holds the %s." c: 7031232)
    (disable-self)
)
```

---

### 218

> **They ask:** Can an AI type a cheat code?

**Vitruvius:** `(up-cc-send-cheat "rock on")`, if cheats are enabled in the game.

```per
(defrule
    (cheats-enabled)
    (stone-amount < 100)
=>
    (up-cc-send-cheat "rock on")
    (disable-self)
)
```

---

### 219

> **They ask:** My patrol chases enemies across the map. How do I hold it to its path?

**Vitruvius:** `sn-maximum-patrol-distance` is how far it may leave the path before it returns. -1 is no limit.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-maximum-patrol-distance 12)
    (disable-self)
)
```

---

### 220

> **They ask:** How many things does `up-drop-resources` take, and in which order?

**Vitruvius:** Three: `Resource`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-drop-resources food c: 5)
```

---

### 221

> **They ask:** How do I count my enemies that are still alive?

**Vitruvius:** `(up-players-in-game enemy == 1)`. For allies, know that you count yourself.

```per
(defrule
    (up-players-in-game enemy == 1)
=>
    (set-strategic-number sn-percent-attack-soldiers 100)
    (chat-to-all "One left.")
    (disable-self)
)
```

---

### 222

> **They ask:** How many things does `up-point-distance` take, and in which order?

**Vitruvius:** Four: `Point`, `Point`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-point-distance gl-a-x gl-b-x > 50)
```

---

### 223

> **They ask:** I want lumber camps near the town and mining camps far out. How?

**Vitruvius:** Give each its own limit: `sn-lumber-camp-max-distance` and `sn-mining-camp-max-distance`. At 0 both follow `sn-camp-max-distance`.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-lumber-camp-max-distance 24)
    (set-strategic-number sn-mining-camp-max-distance 40)
    (disable-self)
)
```

---

### 224

> **They ask:** How does my AI know how long the treaty lasts?

**Vitruvius:** In DE `(up-get-treaty-data gl-treaty)` stores the seconds that remain.

```per
(defconst gl-treaty 101)

(defrule
    (true)
=>
    (up-get-treaty-data gl-treaty)
)

(defrule
    (up-compare-goal gl-treaty <= 60)
    (military-population > 20)
=>
    (set-strategic-number sn-percent-attack-soldiers 90)
)
```

---

### 225

> **They ask:** Can my AI read its own score?

**Vitruvius:** `(current-score > 2000)`. For others there is `players-score`.

```per
(defrule
    (current-score > 2000)
=>
    (chat-to-allies "Our name grows.")
    (disable-self)
)
```

---

### 226

> **They ask:** How does my AI train the Cannon Galleon and count its upgrades too?

**Vitruvius:** Use the line, `cannon-galleon-line`. In it: Cannon Galleon (`cannon-galleon`, 420), Elite Cannon Galleon (`elite-cannon-galleon`, 691). They come from: Dock.

```per
(defrule
    (can-train cannon-galleon-line)
    (unit-type-count-total cannon-galleon-line < 15)
=>
    (train cannon-galleon-line)
)
```

---

### 227

> **They ask:** My reckoned position may lie outside of the map. How do I mend that?

**Vitruvius:** `(up-bound-point gl-spot-x gl-spot-x)` moves it back onto the map. Do it after every sum with positions, for a point outside can do harm.

```per
(defconst gl-spot-x 101)
(defconst gl-spot-y 102)

(defrule
    (true)
=>
    (up-get-point position-self gl-spot-x)
    (up-modify-goal gl-spot-x c:+ 60)
    (up-bound-point gl-spot-x gl-spot-x)
    (disable-self)
)
```

---

### 228

> **They ask:** How do I make my AI help an allied AI in need?

**Vitruvius:** `sn-coop-share-attacking` 1, which works only for attack groups, so `sn-number-attack-groups` must be above 0. `sn-coop-share-attacking-interval` is how many seconds pass between two calls for help.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-coop-share-attacking 1)
    (set-strategic-number sn-number-attack-groups 2)
    (set-strategic-number sn-coop-share-attacking-interval 60)
    (disable-self)
)
```

---

### 229

> **They ask:** How do I find a target in a game with several enemies?

**Vitruvius:** Ask for the nearest once, keep him in `sn-target-player-number`, and look for another only when he is out of the game.

```per
(defconst gl-foe 101)

(defrule
    (strategic-number sn-target-player-number < 1)
=>
    (up-find-player enemy find-closest gl-foe)
    (up-modify-sn sn-target-player-number g:= gl-foe)
)

(defrule
    (strategic-number sn-target-player-number >= 1)
    (not (player-in-game target-player))
=>
    (set-strategic-number sn-target-player-number 0)
)
```

---

### 230

> **They ask:** My game lags since I added (attack-now). Why?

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

### 231

> **They ask:** Does a unit search find men inside a castle?

**Vitruvius:** Not at first. In DE `(fe-filter-garrisoned c: 1)` lets both be found, and 2 only those inside. Resetting the filters brings back 0.

```per
(defrule
    (building-type-count castle >= 1)
=>
    (up-full-reset-search)
    (fe-filter-garrisoned c: 2)
    (up-find-local c: archer-line c: 20)
    (disable-self)
)
```

---

### 232

> **They ask:** What is the exact form of `up-set-signal`?

**Vitruvius:** Four: `typeOp`, `SignalId`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-set-signal c: 4 c: 1)
```

---

### 233

> **They ask:** How many things does `up-path-distance` take, and in which order?

**Vitruvius:** Four: `Point`, `Option`, `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(up-path-distance gl-spot-x 0 >= 65535)
```

---

### 234

> **They ask:** I keep mixing up the parameters of `up-add-object-cost`. Which come in which place?

**Vitruvius:** Four: `typeOp`, `ObjectId`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-add-object-cost c: castle c: 1)
```

---

### 235

> **They ask:** Can I name one kind of building as the army's favourite target?

**Vitruvius:** Yes: `sn-special-attack-type2` takes the type, such as `market`, and no line, and `sn-special-attack-influence2` the weight. It works for attack groups and `attack-now`.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-special-attack-type2 market)
    (set-strategic-number sn-special-attack-influence2 100)
    (disable-self)
)
```

---

### 236

> **They ask:** How many things does `players-current-age` take, and in which order?

**Vitruvius:** Three: `PlayerNumber`, `compareOp` and `Age`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(players-current-age any-enemy >= castle-age)
```

---

### 237

> **They ask:** How do I know whether the enemy sits on another island?

**Vitruvius:** Each connected piece of ground has a zone. Store your own and compare it with his: `(up-point-zone gl-foe-x g:!= gl-my-zone)`. Without villagers the zones may differ.

```per
(defconst gl-my-x 101)
(defconst gl-my-y 102)
(defconst gl-foe-x 103)
(defconst gl-foe-y 104)
(defconst gl-my-zone 105)

(defrule
    (strategic-number sn-target-player-number >= 1)
=>
    (up-get-point position-self gl-my-x)
    (up-get-point position-target gl-foe-x)
    (up-get-point-zone gl-my-x gl-my-zone)
    (disable-self)
)

(defrule
    (up-compare-goal gl-my-zone >= 0)
    (up-compare-goal gl-foe-x >= 0)
    (up-point-zone gl-foe-x g:!= gl-my-zone)
=>
    (chat-to-allies "He is over the water. I need ships.")
    (disable-self)
)
```

---

### 238

> **They ask:** How many things does `chat-to-player-using-id` take, and in which order?

**Vitruvius:** Two: `PlayerNumber` and `LanguageId`. It is an action and stands after `=>`. For example:

```per
(chat-to-player-using-id 1 22322)
```

---

### 239

> **They ask:** What is Elite Janissary called in a .per file?

**Vitruvius:** The name is `ri-elite-janissary` (technology 369, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-elite-janissary)
=>
    (research ri-elite-janissary)
)
```

---

### 240

> **They ask:** Is (current-age feudal-age) right?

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

### 241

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
>     (set-goal gl-round 10)
>     (set-goal gl-cut 10)
>     (set-goal gl-rest 10)
>     (up-modify-goal gl-round c:/ 4)
>     (up-modify-goal gl-cut c:z/ 4)
>     (up-modify-goal gl-rest c:mod 4)
>     (disable-self)
> )
> ```

**Vitruvius:** `gl-round` 3, `gl-cut` 2, `gl-rest` 2. 10 by 4 is 2.5; `/` rounds it to the nearest, `z/` cuts it off, and `mod` gives what is left.

---

### 242

> **They ask:** How does an AI script research Great Wall?

**Vitruvius:** The name is `ri-great-wall` (technology 462, Castle, from the Castle Age on).

```per
(defrule
    (can-research ri-great-wall)
=>
    (research ri-great-wall)
)
```

---

### 243

> **They ask:** How many things does `up-get-shared-goal` take, and in which order?

**Vitruvius:** Three: `typeOp`, `SharedGoalId` and `OutputGoalId`. It is an action and stands after `=>`. It writes into `OutputGoalId`, so that must be the number or name of a goal. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-get-shared-goal c: 1 gl-copy)
```

---

### 244

> **They ask:** Which command decides what a town-size attack goes for?

**Vitruvius:** `up-set-defense-priority`, and it takes buildings only. The numbers are larger than for offence: a castle stands at 10000 and a wonder at 20000 from the start. No strategic number needs to be switched on.

```per
(defrule
    (true)
=>
    (up-set-defense-priority c: monastery c: 15000)
    (disable-self)
)
```

---

### 245

> **They ask:** Should I use sn-auto-build-farms in a DE script?

**Vitruvius:** `sn-auto-build-farms` stands in the old lists of strategic numbers, but it has no effect in DE. A rule lays farms:

```per
(defrule
    (can-build farm)
    (idle-farm-count < 1)
    (building-type-count-total farm < 20)
=>
    (build farm)
)
```

---

### 246

> **They ask:** Write the AI rule that researches Masonry.

**Vitruvius:** The name is `ri-masonry` (technology 50, University, from the Castle Age on).

```per
(defrule
    (can-research ri-masonry)
=>
    (research ri-masonry)
)
```

---

### 247

> **They ask:** What does up-get-point-zone store?

**Vitruvius:** The number of the connected area in which the tile lies. Two points with the same zone can be reached from each other.

```per
(defconst gl-my-x 101)
(defconst gl-my-y 102)
(defconst gl-my-zone 105)

(defrule
    (true)
=>
    (up-get-point position-self gl-my-x)
    (up-get-point-zone gl-my-x gl-my-zone)
    (disable-self)
)
```

---

### 248

> **They ask:** How do I let my AI pick one of three strategy files at random when the game starts?

**Vitruvius:** `load-random` takes pairs of a chance in percent and a file name. A last name without a number is taken if none of the others was. The choice holds for the whole game.

```per
(load-random 30 "MyAI/rush" 30 "MyAI/boom" "MyAI/normal")
```

---

### 249

> **They ask:** I save stone in escrow for my wall. Which condition counts it?

**Vitruvius:** `can-build-wall-with-escrow`. Free the stone in the same rule, for `build-wall` spends only what is free.

```per
(defrule
    (true)
=>
    (enable-wall-placement 1)
    (disable-self)
)

(defrule
    (can-build-wall-with-escrow 1 stone-wall)
    (building-type-count castle >= 1)
=>
    (release-escrow stone)
    (build-wall 1 stone-wall)
)
```

---

### 250

> **They ask:** What is Hussite Reforms called in a .per file?

**Vitruvius:** The name is `ri-hussite-reforms` (technology 785, Castle, from the Imperial Age on).

```per
(defrule
    (can-research ri-hussite-reforms)
=>
    (research ri-hussite-reforms)
)
```

---

### 251

> **They ask:** Is (set-goal gl-wave + 1) right for counting up?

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

### 252

> **They ask:** What is chat-local-using-id?

**Vitruvius:** `chat-local` with the number of a sentence from the game's language files in place of your own text. `chat-to-all-using-id` is the better one, for it uses the AI's color.

```per
(defrule
    (current-age >= imperial-age)
=>
    (chat-local-using-id 22322)
    (disable-self)
)
```

---

### 253

> **They ask:** What do `gl-part` and `gl-share` hold?
>
> ```per
> (defconst gl-part 101)
> (defconst gl-share 102)
>
> (defrule
>     (true)
> =>
>     (set-goal gl-part 150)
>     (set-goal gl-share 150)
>     (up-modify-goal gl-part c:%* 75)
>     (up-modify-goal gl-share c:%/ 200)
>     (disable-self)
> )
> ```

**Vitruvius:** `gl-part` 112: 75 percent of 150, cut to a whole number. `gl-share` 75: so many percent of 200 are 150.

---

### 254

> **They ask:** Should I ask up-can-search before a search?

**Vitruvius:** No: it crashes DE. Simply search, and read the number of results with `up-get-search-state`.

```per
(defconst gl-local-total 101)
(defconst gl-local-last 102)
(defconst gl-remote-total 103)
(defconst gl-remote-last 104)

(defrule
    (game-time > 60)
=>
    (up-full-reset-search)
    (up-find-local c: villager-class c: 20)
    (up-get-search-state gl-local-total)
)

(defrule
    (up-compare-goal gl-local-total >= 10)
=>
    (chat-to-allies "I have ten hands at work.")
    (disable-self)
)
```

---

### 255

> **They ask:** How do I call off an attack that attack-now started?

**Vitruvius:** `(up-reset-attack-now)` ends the endless hunt for targets, and the men are defenders again. To bring them home as well, follow it with `up-retreat-now`.

```per
(defrule
    (town-under-attack)
    (attack-soldier-count > 0)
=>
    (up-reset-attack-now)
    (up-retreat-now)
)
```

---

### 256

> **They ask:** How does my AI train the Cavalry Archer and count its upgrades too?

**Vitruvius:** Use the line, `cavalry-archer-line`. In it: Cavalry Archer (`cavalry-archer`, 39), Heavy Cavalry Archer (`heavy-cavalry-archer`, 474). They come from: Archery Range.

```per
(defrule
    (can-train cavalry-archer-line)
    (unit-type-count-total cavalry-archer-line < 15)
=>
    (train cavalry-archer-line)
)
```

---

### 257

> **They ask:** How do I say "either this, this or this" in an AI rule?

**Vitruvius:** `or` takes exactly two facts. For three, put one `or` inside the other.

```per
(defrule
    (can-build house)
    (or (current-age == dark-age) (or (housing-headroom < 5) (wood-amount > 1000)))
=>
    (build house)
)
```

---

### 258

> **They ask:** What is 7 divided by 2 in an AI script?

**Vitruvius:** `c:/ 2` makes 4, for it rounds to the nearest. `c:z/ 2` cuts off and makes 3. For the rest there is `c:mod 2`, which is 1.

```per
(defconst gl-a 101)
(defconst gl-b 102)

(defrule
    (true)
=>
    (set-goal gl-a 7)
    (set-goal gl-b 7)
    (up-modify-goal gl-a c:/ 2)
    (up-modify-goal gl-b c:z/ 2)
    (disable-self)
)
```

---

### 259

> **They ask:** gl_wave or gl-wave?

**Vitruvius:** Hyphens are the custom of this language, `gl-wave`, and all of the game's own words have them: `food-amount`, `knight-line`. The one well-known exception is the map type `custom_map`. By custom goals begin with `gl-`, timers with `t-`, strategic numbers always with `sn-`.

```per
(defconst gl-wave 101)
(defconst t-wave 1)
```

---

### 260

> **They ask:** I keep mixing up the parameters of `warboat-count`. Which come in which place?

**Vitruvius:** Two: `compareOp` and `Value`. It is a condition and stands before `=>`. A `compareOp` is `<`, `<=`, `>`, `>=`, `==` or `!=`, with `g:` or `s:` before it if a goal or a strategic number follows. For example:

```per
(warboat-count < 8)
```

---

### 261

> **They ask:** How many things does `up-set-offense-priority` take, and in which order?

**Vitruvius:** Four: `typeOp`, `ObjectId`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-set-offense-priority c: town-center c: 11)
```

---

### 262

> **They ask:** Can I use or after the arrow?

**Vitruvius:** No. Logical words join conditions only. If an action has its own condition, give it its own rule.

---

### 263

> **They ask:** How many things does `up-chat-data-to-self` take, and in which order?

**Vitruvius:** Three: `String`, `typeOp` and `Value`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-chat-data-to-self "state %d" g: gl-state)
```

---

### 264

> **They ask:** How does an AI script research Town Watch?

**Vitruvius:** The name is `ri-town-watch` (technology 8, Town Center, from the Feudal Age on).

```per
(defrule
    (can-research ri-town-watch)
=>
    (research ri-town-watch)
)
```

---

### 265

> **They ask:** How does my AI train the Organ Gun and count its upgrades too?

**Vitruvius:** Use the line, `organ-gun-line`. In it: Organ Gun (`organ-gun`, 1001), Elite Organ Gun (`elite-organ-gun`, 1003). They come from: Castle.

```per
(defrule
    (can-train organ-gun-line)
    (unit-type-count-total organ-gun-line < 15)
=>
    (train organ-gun-line)
)
```

---

### 266

> **They ask:** Which word holds the whole line of the Camel Scout in an AI script?

**Vitruvius:** Use the line, `camel-line`. In it: Camel Scout (`camel-scout`, 1755), Camel [Rider] (`camel`, 329), Heavy Camel [Rider] (`heavy-camel`, 330), Imperial Camel [Rider] (`imperial-camel`, 207). They come from: Stable.

```per
(defrule
    (can-train camel-line)
    (unit-type-count-total camel-line < 15)
=>
    (train camel-line)
)
```

---

### 267

> **They ask:** My AI has 20 gatherers, `sn-gold-gatherer-percentage` is 12. How many go to gold?

**Vitruvius:** 2. The engine reckons (12 + 0) times 20 times 0.01, which is 2.4, adds a half and cuts off the rest.

---

### 268

> **They ask:** What is the exact form of `up-store-type-name`?

**Vitruvius:** Two: `typeOp` and `TypeId`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-store-type-name c: my-unique-unit)
```

---

### 269

> **They ask:** How do I make my AI weaker on easy levels?

**Vitruvius:** Ask for the difficulty and change the limits. Mind the order: a larger number is easier. easiest 4, easy 3, moderate 2, hard 1, hardest 0, extreme -1.

```per
(defconst gl-most-hands 101)

(defrule
    (true)
=>
    (set-goal gl-most-hands 110)
    (disable-self)
)

(defrule
    (difficulty >= easy)
=>
    (set-goal gl-most-hands 45)
    (disable-self)
)

(defrule
    (difficulty == moderate)
=>
    (set-goal gl-most-hands 75)
    (disable-self)
)

(defrule
    (can-train villager)
    (unit-type-count-total villager g:< gl-most-hands)
=>
    (train villager)
)
```

---

### 270

> **They ask:** I keep mixing up the parameters of `up-train`. Which come in which place?

**Vitruvius:** Three: `EscrowGoalId`, `typeOp` and `UnitId`. It is an action and stands after `=>`. A `typeOp` is `c:`, `g:` or `s:` and belongs to the value behind it. For example:

```per
(up-train 0 g: gl-unit)
```

---

### 271

> **They ask:** How large should the town be at the start?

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

### 272

> **They ask:** How do I know that my ally is another AI?

**Vitruvius:** `(player-computer any-ally)`. Only other AIs can read shared goals or your allied goals.

```per
(defrule
    (player-computer any-ally)
=>
    (set-strategic-number sn-coop-share-attacking 1)
    (disable-self)
)
```

---

### 273

> **They ask:** How do I wait until the first barracks is really finished?

**Vitruvius:** `(building-type-count barracks >= 1)` counts finished ones only. `building-type-count-total` would be true as soon as the foundation lies there.

```per
(defrule
    (building-type-count barracks >= 1)
    (can-train militiaman-line)
    (unit-type-count-total militiaman-line < 4)
=>
    (train militiaman-line)
)
```

---

### 274

> **They ask:** dropsite-min-distance gives me -1 and sometimes 255. What does that mean?

**Vitruvius:** `(dropsite-min-distance wood > 3)` compares how far the nearest tree is from the nearest drop-off place. -1 means that none was found yet and 255 that none can be reached, so set an upper limit too.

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

### 275

> **They ask:** I want the largest military population among them.
>
> ```per
> (defconst gl-most 101)
> (defrule
>     (true)
> =>
>     (up-get-player-fact any-enemy military-population 0 gl-most)
> )
> ```

**Vitruvius:** `up-get-player-fact` needs one certain player. For the largest of many there is `up-get-fact-max` with `any-enemy`.

```per
(defconst gl-most 101)

(defrule
    (true)
=>
    (up-get-fact-max any-enemy military-population 0 gl-most)
)
```

---

### 276

> **They ask:** What is the difference between c:%* and c:%/?

**Vitruvius:** `c:%* 30` takes 30 percent of the goal. `c:%/ 50` says how many percent of 50 the goal is: 20 becomes 40. Both cut off what stands behind the point.

```per
(defconst gl-part 101)
(defconst gl-share 102)

(defrule
    (true)
=>
    (set-goal gl-part 200)
    (up-modify-goal gl-part c:%* 30)
    (set-goal gl-share 20)
    (up-modify-goal gl-share c:%/ 50)
    (disable-self)
)
```

---

### 277

> **They ask:** Somebody told me to set sn-percent-soldier-explorers. Is that good advice?

**Vitruvius:** `sn-percent-soldier-explorers` stands in the old lists of strategic numbers, but it has no effect in DE. Say how many explore:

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

### 278

> **They ask:** How do I print the name of a unit type in the chat?

**Vitruvius:** `up-store-type-name` puts it into the game's text buffer, and a chat line with `%s` and the value 7031232 prints it. Do both in the same rule, for all AIs share the one buffer.

```per
(defrule
    (current-age >= castle-age)
=>
    (up-store-type-name c: my-unique-unit)
    (up-chat-data-to-all "I shall train the %s." c: 7031232)
    (disable-self)
)
```

---

### 279

> **They ask:** After finishing a house my builders run to the next foundation. Can I forbid it?

**Vitruvius:** `sn-disable-builder-assistance` 1 sends them back to their work instead.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-disable-builder-assistance 1)
    (disable-self)
)
```

---

### 280

> **They ask:** Which word holds the whole line of the Throwing Axeman in an AI script?

**Vitruvius:** Use the line, `throwing-axeman-line`. In it: Throwing Axeman (`throwing-axeman`, 281), Elite Throwing Axeman (`elite-throwing-axeman`, 531). They come from: Castle.

```per
(defrule
    (can-train throwing-axeman-line)
    (unit-type-count-total throwing-axeman-line < 15)
=>
    (train throwing-axeman-line)
)
```

---

### 281

> **They ask:** How do I read a flag in a goal?

**Vitruvius:** `(up-compare-flag gl-seen == 2)` is true if the flag 2 is up, whatever other flags are up too. `!=` asks whether it is down.

```per
(defconst gl-seen 101)
(defconst saw-castle 1)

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
    (up-compare-flag gl-seen == saw-castle)
    (can-train trebuchet)
    (unit-type-count-total trebuchet < 3)
=>
    (train trebuchet)
)
```

---

### 282

> **They ask:** How do I make my AI train knights, and not without end?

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

### 283

> **They ask:** My conditions and actions are mixed up, I think.
>
> ```per
> (defrule
>     (train archer-line)
>     (unit-type-count-total archer-line < 25)
> =>
>     (can-train archer-line)
> )
> ```

**Vitruvius:** `train` is an action and belongs after `=>`; `can-train` is the condition before it.

```per
(defrule
    (can-train archer-line)
    (unit-type-count-total archer-line < 25)
=>
    (train archer-line)
)
```

---

### 284

> **They ask:** What is Two-Handed Swordsman called in a .per file?

**Vitruvius:** The name is `ri-two-handed-swordsman` (technology 217, Barracks, from the Imperial Age on).

```per
(defrule
    (can-research ri-two-handed-swordsman)
=>
    (research ri-two-handed-swordsman)
)
```

---

### 285

> **They ask:** How do I ask how many of my soldiers are out attacking?

**Vitruvius:** `(attack-soldier-count > 0)`. It counts land soldiers in attack groups or sent by `attack-now`, monks with them, and not those of a town-size attack.

```per
(defrule
    (attack-soldier-count > 0)
    (attack-soldier-count < 4)
=>
    (up-reset-attack-now)
    (up-retreat-now)
)
```

---

### 286

> **They ask:** My AI places three mills when I want one. What is wrong with (building-type-count mill < 1)?

**Vitruvius:** It counts only finished mills, so it stays true while the first is being built. Ask `building-type-count-total`, which includes foundations.

```per
(defrule
    (can-build mill)
    (building-type-count-total mill < 1)
=>
    (build mill)
)
```

---

### 287

> **They ask:** Is this the way to count up?
>
> ```per
> (defconst gl-raids 101)
> (defrule
>     (current-age >= feudal-age)
> =>
>     (set-goal gl-raids gl-raids + 5)
>     (disable-self)
> )
> ```

**Vitruvius:** `set-goal` only stores one plain number. To reckon take `up-modify-goal`.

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

### 288

> **They ask:** Write the AI rule that researches Husbandry.

**Vitruvius:** The name is `ri-husbandry` (technology 39, Stable, from the Castle Age on).

```per
(defrule
    (can-research ri-husbandry)
=>
    (research ri-husbandry)
)
```

---

### 289

> **They ask:** Why is the building rule refused?
>
> ```per
> (defrule
>     (can-train archery-range)
>     (unit-type-count-total archery-range < 2)
> =>
>     (build archery-range)
> )
> ```

**Vitruvius:** `build` is asked for, but the condition is that of a unit. Buildings have `can-build` and `building-type-count-total`.

```per
(defrule
    (can-build archery-range)
    (building-type-count-total archery-range < 2)
=>
    (build archery-range)
)
```

---

### 290

> **They ask:** My AI should go up, but the word is refused.
>
> ```per
> (defrule
>     (can-research ri-castle-age)
> =>
>     (research ri-castle-age)
> )
> ```

**Vitruvius:** Ages carry no `ri-`; that is for technologies only.

```per
(defrule
    (can-research castle-age)
=>
    (research castle-age)
)
```

---

### 291

> **They ask:** After I lower sn-maximum-town-size my men keep attacking for a while. How do I stop them at once?

**Vitruvius:** The list of targets is cleaned only every 15 seconds. `(up-update-targets)` does it immediately, so set the smaller town size and call it in the same rule.

```per
(defrule
    (town-under-attack)
    (strategic-number sn-maximum-town-size > 100)
=>
    (set-strategic-number sn-maximum-town-size 24)
    (up-update-targets)
)
```

---

### 292

> **They ask:** How does my AI train the Camel Archer and count its upgrades too?

**Vitruvius:** Use the line, `camel-archer-line`. In it: Camel Archer (`camel-archer`, 1007), Elite Camel Archer (`elite-camel-archer`, 1009). They come from: Castle.

```per
(defrule
    (can-train camel-archer-line)
    (unit-type-count-total camel-archer-line < 15)
=>
    (train camel-archer-line)
)
```

---

### 293

> **They ask:** What does xnor test in a .per file?

**Vitruvius:** Whether both facts agree: both true or both false. It is the opposite of `xor`.

```per
(defrule
    (can-research ri-loom)
    (xnor (town-under-attack) (current-age == dark-age))
=>
    (research ri-loom)
)
```

---

### 294

> **They ask:** My AI builds nothing but houses. What is wrong with (can-build house) => (build house)?

**Vitruvius:** It has no limit: whenever there is wood, it builds. Add a need, such as little room, and that none is already under way.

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

### 295

> **They ask:** I keep mixing up the parameters of `up-get-point`. Which come in which place?

**Vitruvius:** Two: `PositionType` and `Point`. It is an action and stands after `=>`. It writes into `Point`, so that must be the number or name of a goal. For example:

```per
(up-get-point position-self gl-home-x)
```

---

### 296

> **They ask:** This number is unknown to the game.
>
> ```per
> (defrule
>     (true)
> =>
>     (set-strategic-number sn-food-gatherers 60)
>     (disable-self)
> )
> ```

**Vitruvius:** There is no `sn-food-gatherers`. The one you mean is `sn-food-gatherer-percentage`.

```per
(defrule
    (true)
=>
    (set-strategic-number sn-food-gatherer-percentage 60)
    (disable-self)
)
```

---

[Next page](ai_guide_v1_03.md)
