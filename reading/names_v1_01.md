# Names and flags: #const, #define, and meat on wolves, page 1 of 1

### 1

> **They ask:** When do I use #define and when #const? One rule please.

**Vitruvius:** Ask what stands before the name when you use it. If it is `if`, write `#define`. If it is a command, such as `create_object` or `base_terrain`, write `#const`.

---

### 2

> **They ask:** What does `resource_delta` do?

**Vitruvius:** It adds to what an object holds: food, wood, gold or stone. `resource_delta 100` adds a hundred, `resource_delta -100` takes a hundred away. It stands inside `create_object`, and only UserPatch and Definitive Edition know it. On farms it does not work.

---

### 3

> **They ask:** It never snows on my map. Help?
> ```rms
> #const WINTER
>
> <LAND_GENERATION>
> if WINTER
>   base_terrain SNOW
> else
>   base_terrain GRASS
> endif
> ```

**Vitruvius:** `#const` wants a number, and `WINTER` has none: it is a flag, and only `if` asks for it. The word for that is `#define`.

```rms
#define WINTER

<LAND_GENERATION>
if WINTER
  base_terrain SNOW
else
  base_terrain GRASS
endif
```

---

### 4

> **They ask:** What is the number of the mossy road, and has it a name?

**Vitruvius:** Terrain 39. Mapmakers give it one themselves:

```rms
#const ROAD_FUNGUS 39
```

Then `create_terrain ROAD_FUNGUS` lays it.

---

### 5

> **They ask:** There is not one Outlaws on my map. Why?
> ```rms
> #const 158 BANDIT
>
> <OBJECTS_GENERATION>
> create_object BANDIT {
>   number_of_groups 4
>   number_of_objects 3
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
> }
> ```

**Vitruvius:** The two had changed places. The name comes first and the number after it.

```rms
#const BANDIT 158

<OBJECTS_GENERATION>
create_object BANDIT {
  number_of_groups 4
  number_of_objects 3
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 30
}
```

---

### 6

> **They ask:** What does `#define` do in a random map script?

**Vitruvius:** It raises a flag. After `#define WINTER`, `if WINTER` is true, and that is all. It carries no number, so it cannot name a unit or a terrain. For that there is `#const`.

---

### 7

> **They ask:** can wolves have food on them in aoe2

**Vitruvius:** In Definitive Edition and with UserPatch, yes. Put `resource_delta 100` inside `create_object WOLF`, and each carries 100 food. The old game without UserPatch does not know that command.

---

### 8

> **They ask:** The drought never comes, always grass
> ```rms
> #const DROUGHT
>
> <LAND_GENERATION>
> if DROUGHT
>   base_terrain DESERT
> else
>   base_terrain GRASS
> endif
> ```

**Vitruvius:** `#const` wants a number, and `DROUGHT` has none: it is a flag, and only `if` asks for it. The word for that is `#define`.

```rms
#define DROUGHT

<LAND_GENERATION>
if DROUGHT
  base_terrain DESERT
else
  base_terrain GRASS
endif
```

---

### 9

> **They ask:** no snowy road on the map, whats broken
> ```rms
> #define ROAD_SNOW 38
>
> <TERRAIN_GENERATION>
> create_terrain ROAD_SNOW {
>   base_terrain SNOW
>   land_percent 3
>   number_of_clumps 10
> }
> ```

**Vitruvius:** `#define` raises a flag and keeps no number. `#const` is the word that says "ROAD_SNOW is terrain 38".

```rms
#const ROAD_SNOW 38

<TERRAIN_GENERATION>
create_terrain ROAD_SNOW {
  base_terrain SNOW
  land_percent 3
  number_of_clumps 10
}
```

---

### 10

> **They ask:** why dont the reeds show up
> ```rms
> const REEDS 1350
>
> <OBJECTS_GENERATION>
> create_object REEDS {
>   number_of_objects 40
>   set_gaia_object_only
>   terrain_to_place_on SHALLOW
> }
> ```

**Vitruvius:** The `#` is missing, and without it the word means nothing to the game.

```rms
#const REEDS 1350

<OBJECTS_GENERATION>
create_object REEDS {
  number_of_objects 40
  set_gaia_object_only
  terrain_to_place_on SHALLOW
}
```

---

### 11

> **They ask:** This should place horses. It does not.
> ```rms
> #const 1356 LOOSE_HORSE
>
> <OBJECTS_GENERATION>
> create_object LOOSE_HORSE {
>   number_of_groups 4
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players 20
> }
> ```

**Vitruvius:** The two had changed places. The name comes first and the number after it.

```rms
#const LOOSE_HORSE 1356

<OBJECTS_GENERATION>
create_object LOOSE_HORSE {
  number_of_groups 4
  number_of_objects 1
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 20
}
```

---

### 12

> **They ask:** I get 0 wolves with this
> ```rms
> #define PACKS 6
>
> <OBJECTS_GENERATION>
> create_object WOLF {
>   number_of_groups PACKS
>   number_of_objects 2
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
> }
> ```

**Vitruvius:** `#define` keeps no number, so `PACKS` stands for nothing. In Definitive Edition `#const` can hold an amount:

```rms
#const PACKS 6

<OBJECTS_GENERATION>
create_object WOLF {
  number_of_groups PACKS
  number_of_objects 2
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 30
}
```

---

### 13

> **They ask:** How much food can I give one animal with resource_delta?

**Vitruvius:** Far more than you need. Definitive Edition counts to about two thousand million. UserPatch runs over at 32,767. Between 50 and 300 the game still feels like the game.

---

### 14

> **They ask:** I was promised the Monkey Boy and see none. What have I done wrong?
> ```rms
> #define MONKEY_BOY 860
>
> <OBJECTS_GENERATION>
> create_object MONKEY_BOY {
>   number_of_groups 1
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
> }
> ```

**Vitruvius:** `#define` only raises a flag for `if`, and the number behind it is lost. To give 860 a name the word is `#const`.

```rms
#const MONKEY_BOY 860

<OBJECTS_GENERATION>
create_object MONKEY_BOY {
  number_of_groups 1
  number_of_objects 1
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 30
}
```

---

### 15

> **They ask:** why dont the reeds show up
> ```rms
> #const 1350 REEDS
>
> <OBJECTS_GENERATION>
> create_object REEDS {
>   number_of_objects 40
>   set_gaia_object_only
>   terrain_to_place_on SHALLOW
> }
> ```

**Vitruvius:** The two had changed places. The name comes first and the number after it.

```rms
#const REEDS 1350

<OBJECTS_GENERATION>
create_object REEDS {
  number_of_objects 40
  set_gaia_object_only
  terrain_to_place_on SHALLOW
}
```

---

### 16

> **They ask:** My effect_amount on Loom does nothing. I wrote RI_LOOM.

**Vitruvius:** The name is good, but the game does not know it: no technology has a ready name in map scripts. Loom is number 22, so say it first:

```rms
#const RI_LOOM 22

<PLAYER_SETUP>
effect_amount SET_TECH_COST RI_LOOM AMOUNT_GOLD 10
```

Now Loom costs 10 gold.

---

### 17

> **They ask:** place dolphins in the sea for decoration

**Vitruvius:** The Dolphin is object 61, and I know no ready name for it, so the script makes one:

```rms
#const SEA_FRIEND 61

<OBJECTS_GENERATION>
create_object SEA_FRIEND {
  number_of_groups 8
  number_of_objects 1
  set_gaia_object_only
  terrain_to_place_on WATER
}
```

---

### 18

> **They ask:** I want one name for the predator, tigers in the jungle and wolves in the snow.

**Vitruvius:** This is where both words work together. `#define` remembers the weather, and `#const` gives one name to a different beast in each:

```rms
start_random
  percent_chance 50 #define WINTER
end_random

if WINTER
  #const MY_LAND 32
  #const MY_BEAST 126
else
  #const MY_LAND 0
  #const MY_BEAST 1137
endif

<LAND_GENERATION>
base_terrain MY_LAND

<OBJECTS_GENERATION>
create_object MY_BEAST {
  number_of_groups 6
  number_of_objects 2
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 30
}
```

Terrain 32 is snow and 0 is grass. The blocks below need not know which it was.

---

### 19

> **They ask:** Where in the script do #const and #define belong?

**Vitruvius:** Above the first line that uses them. Most mapmakers put them at the very top, before `<PLAYER_SETUP>`, where the next reader will look for them.

---

### 20

> **They ask:** can i use a #const for a number of things, like how many wolves

**Vitruvius:** In Definitive Edition, yes:

```rms
#const WOLF_PACKS 6

<OBJECTS_GENERATION>
create_object WOLF {
  number_of_groups WOLF_PACKS
  number_of_objects 2
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 30
}
```

The old game does not read it so: there a constant names things only, never an amount.

---

### 21

> **They ask:** There is not one Outlaws on my map. Why?
> ```rms
> #const BANDIT = 158
>
> <OBJECTS_GENERATION>
> create_object BANDIT {
>   number_of_groups 4
>   number_of_objects 3
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
> }
> ```

**Vitruvius:** There is no `=` in a `#const`. Only a space stands between the name and the number.

```rms
#const BANDIT 158

<OBJECTS_GENERATION>
create_object BANDIT {
  number_of_groups 4
  number_of_objects 3
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 30
}
```

---

### 22

> **They ask:** Where are my Rabid Wolves? They never appear.
> ```rms
> #define SICK_WOLF 202
>
> <OBJECTS_GENERATION>
> create_object SICK_WOLF {
>   number_of_groups 5
>   number_of_objects 2
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
> }
> ```

**Vitruvius:** `#define` only raises a flag for `if`, and the number behind it is lost. To give 202 a name the word is `#const`.

```rms
#const SICK_WOLF 202

<OBJECTS_GENERATION>
create_object SICK_WOLF {
  number_of_groups 5
  number_of_objects 2
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 30
}
```

---

### 23

> **They ask:** I want a survival map where players hunt wolves for food. Is that a good idea?

**Vitruvius:** A fine idea for a cold land, with one thorn in it: villagers who meet a wolf with meat on it stop their work to gather. So keep the packs well away from the towns, and let the hunt be a journey.

```rms
<OBJECTS_GENERATION>
create_object WOLF {
  number_of_groups 10
  number_of_objects 3
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 45
  resource_delta 100
}
```

---

### 24

> **They ask:** How do I find out whether the game already has a name for something?

**Vitruvius:** Open `random_map.def` in the game's own folder of random maps. Whatever stands there can be used at once; everything else needs `#const` and its number. Or ask me, and I will look in my tables and say so if I am not sure.

---

### 25

> **They ask:** whats the difference between #const and #define

**Vitruvius:** A name and a flag. `#const ROAD_FUNGUS 39` gives the number 39 a name that you can use. `#define WINTER` raises a flag, with no number, and only `if WINTER` ever looks at it.

---

### 26

> **They ask:** How do I place Dire Wolves?

**Vitruvius:** The Dire Wolf is object 89. Give it a name of your own, which can clash with nothing:

```rms
#const GREAT_WOLF 89

<OBJECTS_GENERATION>
create_object GREAT_WOLF {
  number_of_groups 3
  number_of_objects 1
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 40
}
```

---

### 27

> **They ask:** make the gold mines poorer

**Vitruvius:** A minus sign does it. Each pile here holds 100 less than usual:

```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 17
  resource_delta -100
}
```

---

### 28

> **They ask:** The mossy road is missing from my map. What is wrong?
> ```rms
> #define ROAD_FUNGUS 39
>
> <TERRAIN_GENERATION>
> create_terrain ROAD_FUNGUS {
>   base_terrain GRASS
>   land_percent 3
>   number_of_clumps 10
> }
> ```

**Vitruvius:** `#define` raises a flag and keeps no number. `#const` is the word that says "ROAD_FUNGUS is terrain 39".

```rms
#const ROAD_FUNGUS 39

<TERRAIN_GENERATION>
create_terrain ROAD_FUNGUS {
  base_terrain GRASS
  land_percent 3
  number_of_clumps 10
}
```

---

### 29

> **They ask:** This should place horses. It does not.
> ```rms
> #const LOOSE_HORSE = 1356
>
> <OBJECTS_GENERATION>
> create_object LOOSE_HORSE {
>   number_of_groups 4
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players 20
> }
> ```

**Vitruvius:** There is no `=` in a `#const`. Only a space stands between the name and the number.

```rms
#const LOOSE_HORSE 1356

<OBJECTS_GENERATION>
create_object LOOSE_HORSE {
  number_of_groups 4
  number_of_objects 1
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 20
}
```

---

### 30

> **They ask:** Do tigers and lions give meat too if I use resource_delta?

**Vitruvius:** I expect so, but I have it in writing only for wolves. The tiger, the lion and the jaguar are of the same class of animal, so the same line is worth a try:

```rms
<OBJECTS_GENERATION>
create_object DLC_TIGER {
  number_of_groups 5
  number_of_objects 1
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 35
  resource_delta 100
}
```

Play one game, kill one tiger, and you will know more than my books do.

---

### 31

> **They ask:** my script says #const DLC_TIGER 1137. do i need that

**Vitruvius:** Not in Definitive Edition, which knows `DLC_TIGER` already. The line does no harm there, for the number is the right one. You may strike it out.

---

### 32

> **They ask:** My boars should have more food than usual.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object BOAR {
  number_of_objects 1
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
  resource_delta 150
}
```

The number is added to what the boar already holds.

---

### 33

> **They ask:** What does `#const` do in an .rms file?

**Vitruvius:** It gives a number a name: first the name, then the number, with a space between and no `=`.

```rms
#const ROAD_FUNGUS 39
```

From there on `ROAD_FUNGUS` means terrain 39. You need it only for things the game has no name for.

---

### 34

> **They ask:** I defined `#define WOLF_MEAT 100` but the wolves still give nothing.

**Vitruvius:** Nothing in the script uses `WOLF_MEAT`, and `#define` would not keep the 100 anyway; it only raises a flag. The food belongs inside the wolves' own block:

```rms
<OBJECTS_GENERATION>
create_object WOLF {
  number_of_groups 6
  number_of_objects 2
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 30
  resource_delta 100
}
```

---

### 35

> **They ask:** This should place horses. It does not.
> ```rms
> const LOOSE_HORSE 1356
>
> <OBJECTS_GENERATION>
> create_object LOOSE_HORSE {
>   number_of_groups 4
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players 20
> }
> ```

**Vitruvius:** The `#` is missing, and without it the word means nothing to the game.

```rms
#const LOOSE_HORSE 1356

<OBJECTS_GENERATION>
create_object LOOSE_HORSE {
  number_of_groups 4
  number_of_objects 1
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 20
}
```

---

### 36

> **They ask:** Do I need a #const to place wolves?

**Vitruvius:** No. `WOLF` is a name that the game already knows. Write `create_object WOLF` and be done.

---

### 37

> **They ask:** I want wolves to give meat when they are killed. How?

**Vitruvius:** One line inside the block does it: `resource_delta`. They need no `#const`, for the game knows `WOLF`.

```rms
<OBJECTS_GENERATION>
create_object WOLF {
  number_of_groups 6
  number_of_objects 2
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 30
  resource_delta 100
}
```

Each wolf now holds 100 food. A warning from Zetnus's guide: a villager who runs into a wolf and kills it drops the work you gave him and gathers the meat.

---

### 38

> **They ask:** Do constants know whether they are a terrain or an object?

**Vitruvius:** No. A `#const` holds a bare number, and the command before it decides what it means. 39 after `base_terrain` is a mossy road; after `create_object` it is a Cavalry Archer. So name them clearly: `ROAD_FUNGUS`, not `THING`.

---

### 39

> **They ask:** Some games the animals should be rich and some games poor. How?

**Vitruvius:** Throw the dice once, raise a flag, and ask for it where the animals stand:

```rms
start_random
  percent_chance 50 #define RICH_HUNT
end_random

<OBJECTS_GENERATION>
create_object DEER {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 22
  if RICH_HUNT
    resource_delta 60
  else
    resource_delta -40
  endif
}
```

Here `#define` is the right word: `RICH_HUNT` is a question, not a number.

---

### 40

> **They ask:** I wrote `#const WOLF 158` so that my wolves become outlaws. They are still wolves!

**Vitruvius:** The game knew the name `WOLF` first, and a name that it knows cannot be given to another number. Use a name of your own:

```rms
#const BANDIT 158

<OBJECTS_GENERATION>
create_object BANDIT {
  number_of_groups 4
  number_of_objects 3
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 30
}
```

---

### 41

> **They ask:** I see `#define AUTUMN` inside a start_random. What is it for?

**Vitruvius:** It is how a map remembers a throw of the dice. The dice fall once, near the top, and raise one flag; later parts of the script ask for it, so that they all agree.

```rms
start_random
  percent_chance 50 #define WINTER
  percent_chance 50 #define AUTUMN
end_random

<LAND_GENERATION>
if WINTER
  base_terrain SNOW
else
  base_terrain LEAVES
endif
```

Without the flag each part would throw for itself, and snow could fall on an autumn wood.

---

### 42

> **They ask:** Could the dire wolves drop more food than the small ones?

**Vitruvius:** Yes, for each block has its own `resource_delta`. The grey wolf has a ready name; the Dire Wolf is object 89 and gets one from you.

```rms
#const GREAT_WOLF 89

<OBJECTS_GENERATION>
create_object WOLF {
  number_of_groups 6
  number_of_objects 2
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 30
  resource_delta 50
}

create_object GREAT_WOLF {
  number_of_groups 3
  number_of_objects 1
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 40
  resource_delta 200
}
```

The guide promises this for wolves; whether the Dire Wolf obeys as well, one hunt will show.

---

### 43

> **They ask:** This should place horses. It does not.
> ```rms
> #define LOOSE_HORSE 1356
>
> <OBJECTS_GENERATION>
> create_object LOOSE_HORSE {
>   number_of_groups 4
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players 20
> }
> ```

**Vitruvius:** `#define` only raises a flag for `if`, and the number behind it is lost. To give 1356 a name the word is `#const`.

```rms
#const LOOSE_HORSE 1356

<OBJECTS_GENERATION>
create_object LOOSE_HORSE {
  number_of_groups 4
  number_of_objects 1
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 20
}
```

---

### 44

> **They ask:** Can one script give the same object two names with #const?

**Vitruvius:** Yes. Several names may share one number. The reverse fails: a name that the game already knows cannot be given to another number.

---

### 45

> **They ask:** why dont the reeds show up
> ```rms
> #const REEDS = 1350
>
> <OBJECTS_GENERATION>
> create_object REEDS {
>   number_of_objects 40
>   set_gaia_object_only
>   terrain_to_place_on SHALLOW
> }
> ```

**Vitruvius:** There is no `=` in a `#const`. Only a space stands between the name and the number.

```rms
#const REEDS 1350

<OBJECTS_GENERATION>
create_object REEDS {
  number_of_objects 40
  set_gaia_object_only
  terrain_to_place_on SHALLOW
}
```

---

### 46

> **They ask:** Is it `#const WINTER` or `#define WINTER` if I only want to write `if WINTER`?

**Vitruvius:** `#define WINTER`. It is a flag, so it needs no number.

---

### 47

> **They ask:** Which animals can I place without defining them first?

**Vitruvius:** In Definitive Edition these among others: `SHEEP`, `TURKEY`, `DLC_COW`, `DLC_GOAT`, `DLC_PIG`, `DLC_GOOSE`, `DEER`, `GAZELLE`, `BOAR`, `JAVELINA`, `DLC_RHINO`, `DLC_ELEPHANT`, `WOLF`, `JAGUAR`, `DLC_LION`, `DLC_TIGER`. The full list stands in the game's own `random_map.def`. What is not there needs a `#const`.

---

### 48

> **They ask:** There is not one Outlaws on my map. Why?
> ```rms
> const BANDIT 158
>
> <OBJECTS_GENERATION>
> create_object BANDIT {
>   number_of_groups 4
>   number_of_objects 3
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
> }
> ```

**Vitruvius:** The `#` is missing, and without it the word means nothing to the game.

```rms
#const BANDIT 158

<OBJECTS_GENERATION>
create_object BANDIT {
  number_of_groups 4
  number_of_objects 3
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 30
}
```

---

### 49

> **They ask:** Fish near the shore with more food please

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
create_object SHORE_FISH {
  number_of_groups 10
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  resource_delta 100
}
```

Each holds 100 food more than usual.

---

### 50

> **They ask:** Do AI files have #const too?

**Vitruvius:** They have their own word, in brackets:

```per
(defconst attack-size 12)
```

The thought is the same, a name for a number. `#const` belongs to map scripts only.

---

### 51

> **They ask:** pls fix, no flags anywhere
> ```rms
> #define BANNER 600
>
> <OBJECTS_GENERATION>
> create_object BANNER {
>   number_of_groups 6
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
> }
> ```

**Vitruvius:** `#define` only raises a flag for `if`, and the number behind it is lost. To give 600 a name the word is `#const`.

```rms
#const BANNER 600

<OBJECTS_GENERATION>
create_object BANNER {
  number_of_groups 6
  number_of_objects 1
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 30
}
```

---

### 52

> **They ask:** I want outlaws on my map, but OUTLAW does nothing.

**Vitruvius:** The game has no name for them, so give it one. The Outlaw is object 158:

```rms
#const OUTLAW 158

<OBJECTS_GENERATION>
create_object OUTLAW {
  number_of_groups 4
  number_of_objects 3
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 30
}
```

---

### 53

> **They ask:** I added resource_delta but in the scenario editor the gold looks the same as before.

**Vitruvius:** That is the editor, not your script. The change does not show when a map is tested from there. Start a real game and click on the gold.

---

### 54

> **They ask:** why dont the reeds show up
> ```rms
> #define REEDS 1350
>
> <OBJECTS_GENERATION>
> create_object REEDS {
>   number_of_objects 40
>   set_gaia_object_only
>   terrain_to_place_on SHALLOW
> }
> ```

**Vitruvius:** `#define` only raises a flag for `if`, and the number behind it is lost. To give 1350 a name the word is `#const`.

```rms
#const REEDS 1350

<OBJECTS_GENERATION>
create_object REEDS {
  number_of_objects 40
  set_gaia_object_only
  terrain_to_place_on SHALLOW
}
```

---

### 55

> **They ask:** whats wrong here, there should be outlaws
> ```rms
> #define OUTLAW
>
> <OBJECTS_GENERATION>
> create_object OUTLAW {
>   number_of_groups 4
>   number_of_objects 3
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
> }
> ```

**Vitruvius:** You raised a flag called `OUTLAW`, but the game still does not know which object is meant. It needs the number, and the Outlaw is 158.

```rms
#const OUTLAW 158

<OBJECTS_GENERATION>
create_object OUTLAW {
  number_of_groups 4
  number_of_objects 3
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 30
}
```

---

### 56

> **They ask:** I know a bit of C. Is `#define` in map scripts the same as in C?

**Vitruvius:** No, and the likeness is a trap. In C `#define SIZE 10` gives SIZE the value 10. Here `#define` only raises a flag for `if`, and a number behind it is lost. What you want is `#const SIZE 10`.

---

### 57

> **They ask:** There is not one Outlaws on my map. Why?
> ```rms
> #define BANDIT 158
>
> <OBJECTS_GENERATION>
> create_object BANDIT {
>   number_of_groups 4
>   number_of_objects 3
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
> }
> ```

**Vitruvius:** `#define` only raises a flag for `if`, and the number behind it is lost. To give 158 a name the word is `#const`.

```rms
#const BANDIT 158

<OBJECTS_GENERATION>
create_object BANDIT {
  number_of_groups 4
  number_of_objects 3
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 30
}
```

---

[Back to the list](README.md)
