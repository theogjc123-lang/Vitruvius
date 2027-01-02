# Exploding kings, and attack numbers old and new, page 1 of 1

### 1

> **They ask:** Is a goat with -100 hit points a mistake? `effect_amount ADD_ATTRIBUTE DLC_GOAT ATTR_HITPOINTS -100`

**Vitruvius:** In that map it is intended. The goat is only a link in a chain: it shall appear and die at once, so that its corpse, a saboteur, comes next. A goat has 7 hit points; less 100 none remain.

In an ordinary map it would be a bad joke, for every goat would fall over at the start. Here there are no others, as the map places only Town Centers, villagers and kings.

---

### 2

> **They ask:** Write a script that brings old attack and armour numbers in my rms up to date.

**Vitruvius:** ```python
import re, sys

text = open(sys.argv[1], encoding='utf-8').read()

def new(m):
    old = int(m[2])
    if old >= 65536:          # written in the new way already
        return m[0]
    kind, amount = divmod(old, 256)
    return f'{m[1]}{kind * 65536 + amount}'

text = re.sub(r'(effect_amount\s+(?:GAIA_)?(?:SET|ADD)_ATTRIBUTE\s+\S+\s+ATTR_(?:ATTACK|ARMOR)\s+)(\d+)\b', new, text)
open(sys.argv[2], 'w', encoding='utf-8').write(text)
```

`python3 convert.py old.rms new.rms`

Until January 2022 the class was multiplied by 256, since then by 65536. The script takes each number of `ATTR_ATTACK` and `ATTR_ARMOR` apart and puts it together anew. Numbers of 65536 or more are left alone, so it does no harm to run it twice.

I tried it on a map by hszemi with 87 such lines; afterwards every class has the same total as before.

It does not touch:
- numbers hidden behind a name, `#const BLOW 1274`
- negative numbers
- `MUL_ATTRIBUTE` lines
- numbers in `.xs` files

Look for those by hand.

---

### 3

> **They ask:** I downloaded a map with this line at the top. Do I need anything else?
>
> ```
> #includeXS x256tech.xs
> ```

**Vitruvius:** No, if you have the Definitive Edition. `x256tech.xs` comes with the game: the guide by Zetnus tells of its updates, and pierg123, who makes AoE2 Mod Maker, has read it among the files of the game.

The line says: run this script as well. The 256 fold technologies are made there, not in the `.rms`, so you will find nothing about them in the map itself. There is a smaller one too, `x9tech.xs`.

With any **other** name after `#includeXS` the answer may be yes. Then it is probably a script of the author, and you need it beside the map, in the folder `xs` of the game or of your player profile. Write the name without quotation marks. In a multiplayer game it is passed on to the others by itself; it is not kept with a recorded game.

---

### 4

> **They ask:** Make the king explode when he dies, but not the whole map please. Just enough to hurt whoever killed him.

**Vitruvius:** ```
effect_amount SET_ATTRIBUTE KING ATTR_DEAD_ID 706
effect_amount SET_ATTRIBUTE SABOTEUR ATTR_HITPOINTS 0
effect_amount SET_ATTRIBUTE SABOTEUR ATTR_BLAST_RADIUS 6
effect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK 262344   /* melee +200 */
effect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK 721146   /* all buildings +250 */
```

Put this into `<PLAYER_SETUP>`. When the king falls, a saboteur appears in his place. It has no hit points, so it falls as well, and it is a unit that bursts.

- `ATTR_BLAST_RADIUS 6`: six tiles around. The map that gave me the idea, by hszemi, takes 33.
- melee +200: enough for nearly every soldier
- buildings +250: cracks a house, not a castle

Your own men near him may suffer too. Kings appear only if the map places them, so you need `create_object KING` with `set_place_for_every_player`, for instance inside `if REGICIDE`.

I have put this together from that map and from the guide, and have not played it. Kill one king in a test game first. *Caveat regicida!*

---

### 5

> **They ask:** This used to make a huge explosion. Now it does next to nothing. What happened?
>
> ```
> effect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK 506
> effect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK 1018
> effect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK 1274
> effect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK 3066
> ```

**Vitruvius:** The numbers are written in the old way. An attack number holds two things, the class and the amount:

- before January 2022: class · **256** + amount
- since then: class · **65536** + amount

That is in the list of changes in the guide by Zetnus. Yours mean:

| old | class | amount | new |
|---|---|---|---|
| 506 | 1, infantry | 250 | 65786 |
| 1018 | 3, pierce | 250 | 196858 |
| 1274 | 4, melee | 250 | 262394 |
| 3066 | 11, all buildings | 250 | 721146 |

```
effect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK 65786
effect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK 196858
effect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK 262394
effect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK 721146
```

Read in the new way, 506 is no longer "infantry +250" but class 0 with 506. So the four classes that you meant get nothing.

The same is true of `ATTR_ARMOR`. I have reckoned this from the guide, not tried it in the game.

---

### 6

> **They ask:** What does ATTR_ATTACK 1274 mean in an older map?

**Vitruvius:** 1274 = 4 · 256 + 250. Class 4 is melee, so: 250 melee attack.

That was the way until January 2022. Today the same is written 4 · 65536 + 250 = **262394**.

---

### 7

> **They ask:** Why does this map write the same line ten times?
>
> ```
> effect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK 3066
> effect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK 3066
> effect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK 3066
> effect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK 3066
> ```

**Vitruvius:** Because more did not fit. In the old way of writing, the class was multiplied by 256, so only 0 to 255 was left for the amount. 3066 is 11 · 256 + 250: 250 against buildings. For 1000 one had to write it four times.

The class is multiplied by 65536 now, which leaves far more room. By that reckoning a single line would do:

```
effect_amount ADD_ATTRIBUTE SABOTEUR ATTR_ATTACK 721896   /* 11 * 65536 + 1000 */
```

The guide does not say whether there is another limit below. If the blow looks too weak in the game, go back to several lines with 250 each: 721146.

---

### 8

> **They ask:** I found a map where the kings explode when they die. How on earth does that work?
>
> ```
> effect_amount SET_ATTRIBUTE KING ATTR_DEAD_ID 1195
> effect_amount SET_ATTRIBUTE DLC_GOAT ATTR_DEAD_ID 706
> effect_amount SET_ATTRIBUTE SABOTEUR ATTR_DEAD_ID 528
> effect_amount SET_ATTRIBUTE FARMDROP ATTR_DEAD_ID 1060
> effect_amount SET_ATTRIBUTE FARMSTACK ATTR_DEAD_ID 274
> ```

**Vitruvius:** Through the corpses. `ATTR_DEAD_ID` says which object appears when a unit dies. hszemi has made a chain of them:

1. The **king** dies and leaves a farm effect, 1195.
2. That has 0 hit points, so it dies at once and leaves a **goat**, 1060.
3. The goat loses 100 hit points, more than it has. It leaves a **saboteur**, 706.
4. The saboteur has 0 hit points as well. It is a unit that explodes when it falls, here with a radius of 33 tiles. It leaves a **heavy demolition ship**, 528.
5. The ship, on dry land, explodes too, with a radius of 24.

So the king bursts twice. *Mors regis, mors omnium.*

`FARMSTACK` is prepared in the same way, but nobody in the chain leaves it behind. That line seems to be a leftover.

---

### 9

> **They ask:** I want to give a unit 12 attack against cavalry in my rms. Which number?

**Vitruvius:** Cavalry is class 8, so 8 · 65536 + 12 = **524300**:

```
effect_amount SET_ATTRIBUTE KNIGHT ATTR_ATTACK 524300
```

That is for a knight; put your unit there. Lines of `effect_amount` belong into `<PLAYER_SETUP>`. In older scripts you will see 8 · 256 + 12 = 2060. That was right until January 2022.

---

### 10

> **They ask:** ATTR_ATTACK 262147, what is that?

**Vitruvius:** 262147 = 4 · 65536 + 3. Class 4 is melee, so it is 3 melee attack.

Divide by 65536: the whole part is the class, the rest is the amount.

---

### 11

> **They ask:** The XS guide says damage class * 256 + value, but you say 65536. Who is right?

**Vitruvius:** The sources differ, and I would rather tell you than hide it.

- **For random maps** (`effect_amount`): class · 65536 + amount. The guide by Zetnus names the change, January 2022, and newer maps write such numbers, for instance 262145 for class 4 with 1.
- **For XS** (`xsEffectAmount`): the community guide still shows class · 256 + amount. Whether that page was never updated, or whether XS really differs, I do not know.

So in XS, try it: give one unit a large, easily seen attack, look at it in the game, and then you know. In a random map use 65536.

---

[Back to the list](README.md)
