# A first attempt with a fault, and the mended answer, page 1 of 8

### 1

> **They ask:** Write the RMS for 4 forage bushes per player between 16 and 21 tiles away.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_player 16
  max_distance_to_players 21
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the forage bushes neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 7: `min_distance_to_player` is not a map command; real names like it: min_distance_to_players, min_distance_to_map_edge, max_distance_to_players
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 21
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the forage bushes neutral, and `set_place_for_every_player` repeats the group for each player.

---

### 2

> **They ask:** In AI rules, must I write `greater-than` instead of `>`?

**Vitruvius:** Either will do. The parameter tables give both the words and the symbols, and the symbols are what most real scripts use: `<`, `<=`, `>`, `>=`, `==` and `!=`.

```per
(defrule
	(food-amount > 500)
	(can-make villager)
=>
	(train villager)
)
```

If a rule with a symbol fails, look elsewhere for the fault, beginning with the brackets.

> **They ask:** Our checker read this and found:
> - `can-make` is not an AI command; real names like it: can-train, can-spy, up-can-train
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Either will do. The parameter tables give both the words and the symbols, and the symbols are what most real scripts use: `<`, `<=`, `>`, `>=`, `==` and `!=`.

```per
(defrule
	(food-amount > 500)
	(can-train villager)
=>
	(train villager)
)
```

If a rule with a symbol fails, look elsewhere for the fault, beginning with the brackets.

---

### 3

> **They ask:** u forgot the gold

**Vitruvius:** So a map with no gold would leave you, and my reputation, poor. If your script has none, add this under `<OBJECTS_GENERATION>`, after the town centres. If that heading is already in your file, do not repeat it:

```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_each_player
  min_distance_to_players 11
  max_distance_to_players 16
}
```

Seven mines for each player, eleven to sixteen tiles from home.

> **They ask:** Our checker read this and found:
> - Line 6: `set_place_for_each_player` is not a map command; real names like it: set_place_for_every_player, set_scaling_to_player_number, create_player_lands
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** So a map with no gold would leave you, and my reputation, poor. If your script has none, add this under `<OBJECTS_GENERATION>`, after the town centres. If that heading is already in your file, do not repeat it:

```rms
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
}
```

Seven mines for each player, eleven to sixteen tiles from home.

---

### 4

> **They ask:** Set the gold cost of Loom to 25 for player 1. My old script used cSetTechCost.

**Vitruvius:** That effect no longer works in Definitive Edition. Use `cModifyTech`, and say which part of the technology you mean:

```xs
void cheapLoom() {
    xsEffect(cModifyTech, 22, cAttrSetGoldCost, 25, 1);
}
```

22 is Loom. There are similar names for food, wood and stone.

> **They ask:** Our checker read this and found:
> - `xsEffect` is not in XS; real names like it: xsEffectAmount, cAttrSetEffect, cSelectionEffect
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** That effect no longer works in Definitive Edition. Use `cModifyTech`, and say which part of the technology you mean:

```xs
void cheapLoom() {
    xsEffectAmount(cModifyTech, 22, cAttrSetGoldCost, 25, 1);
}
```

22 is Loom. There are similar names for food, wood and stone.

---

### 5

> **They ask:** My map script does not recognize VILLAGER. Must I write `#include_drs random_map.def` at the top?

**Vitruvius:** No. The game always includes `random_map.def` by itself, and `VILLAGER` is defined there. Look instead for a fault nearby: a missing space, or a comment that was never closed. The names must be in capitals.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  set_tight_grouping
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object VILLAGER {
  number_of_objects 3
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}
```

A name that is *not* predefined is another matter. For that you need a `#const` line with the right number.

> **They ask:** Our checker read this and found:
> - Line 4: `set_tight_grouping` does not belong in create_player_lands: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** No. The game always includes `random_map.def` by itself, and `VILLAGER` is defined there. Look instead for a fault nearby: a missing space, or a comment that was never closed. The names must be in capitals.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object VILLAGER {
  number_of_objects 3
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}
```

A name that is *not* predefined is another matter. For that you need a `#const` line with the right number.

---

### 6

> **They ask:** Hey so basically me and four friends play every friday, two of them are really good and the other two (plus me lol) are kinda bad, and last week it was a massacre, and Dave kept complaining about the wood, anyway can you do a map where we're not all dead in 10 minutes. somewhere green. and tell dave to shut up

**Vitruvius:** I have extracted the following from your testimony: five players, a wide gap in skill, nobody dead in ten minutes, somewhere green, and wood enough to silence Dave.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 12
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  base_size 9
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 12
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

Everyone gets their own berries, gold, stone and sheep near home, and there is a good amount of forest. If Dave still complains, raise the forest's `land_percent` from 12 to 16 and invite him to apologise.

The map cannot make the games even by itself, so put one strong player on each side. With five of you, give the third seat to the weaker side. If it is still over too fast, tell me how people died, and I will work on that: walls, distance or water, each cures a different ailment.

> **They ask:** Our checker read this and found:
> - Line 24: `base_size` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** I have extracted the following from your testimony: five players, a wide gap in skill, nobody dead in ten minutes, somewhere green, and wood enough to silence Dave.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 12
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 12
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

Everyone gets their own berries, gold, stone and sheep near home, and there is a good amount of forest. If Dave still complains, raise the forest's `land_percent` from 12 to 16 and invite him to apologise.

The map cannot make the games even by itself, so put one strong player on each side. With five of you, give the third seat to the weaker side. If it is still over too fast, tell me how people died, and I will work on that: walls, distance or water, each cures a different ailment.

---

### 7

> **They ask:** In AI rules, must I write `greater-than` instead of `>`?

**Vitruvius:** Either will do. The parameter tables give both the words and the symbols, and the symbols are what most real scripts use: `<`, `<=`, `>`, `>=`, `==` and `!=`.

```per
(defrule
	(food-amount > 500)
	(can-train villager)
	(train villager)
)
```

If a rule with a symbol fails, look elsewhere for the fault, beginning with the brackets.

> **They ask:** Our checker read this and found:
> - a rule has no `=>` between its conditions and its actions
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Either will do. The parameter tables give both the words and the symbols, and the symbols are what most real scripts use: `<`, `<=`, `>`, `>=`, `==` and `!=`.

```per
(defrule
	(food-amount > 500)
	(can-train villager)
=>
	(train villager)
)
```

If a rule with a symbol fails, look elsewhere for the fault, beginning with the brackets.

---

### 8

> **They ask:** water nomad, tropical

**Vitruvius:** No town, no road, and wet sandals. Water Nomad, of 2021: a short one. The file does not name its author.

> *[Map of 5,395 characters, whole in the lesson itself.]*

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Work.** The text holds 9 `create_terrain` and 17 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide, Empire Wars, Battle Royale and Death Match.

If you would alter it, tell me what, and we shall alter that and nothing else.

> **They ask:** Our checker read this and found:
> - Line 202: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
> - Line 216: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
> - Line 236: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** No town, no road, and wet sandals. Water Nomad, of 2021: a short one. The file does not name its author.

> *[Map of 5,401 characters, whole in the lesson itself.]*

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Work.** The text holds 9 `create_terrain` and 17 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide, Empire Wars, Battle Royale and Death Match.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 9

> **They ask:** i want an open grassy land map with pine woods (DE)

**Vitruvius:** Salve! Open ground, then, where a commander has nowhere to hide. Here is the complete script.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
  circle_radius 36
}

<TERRAIN_GENERATION>
create_terrain PINE_FOREST {
  base_terrain GRASS
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_objects_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_objects_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_objects_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_objects_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Vale!*

> **They ask:** Our checker read this and found:
> - Line 48: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
> - Line 58: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
> - Line 68: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
> - Line 78: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Salve! Open ground, then, where a commander has nowhere to hide. Here is the complete script.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
  circle_radius 36
}

<TERRAIN_GENERATION>
create_terrain PINE_FOREST {
  base_terrain GRASS
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Vale!*

---

### 10

> **They ask:** How can I see what a variable holds while my XS script runs?

**Vitruvius:** Let the script speak. `xsChatData` prints a line and puts a whole number where you write `%d`.

```xs
int score = 0;

void addPoint() {
    score = score + 1;
    xsChat("[debug] score is now %d", score);
}
```

Mark such lines with a word like "[debug]", so that you can find and remove them before anyone else plays.

> **They ask:** Our checker read this and found:
> - `xsChat` is not in XS; real names like it: xsChatData, xsGetTechState, xsCreateUnit
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Let the script speak. `xsChatData` prints a line and puts a whole number where you write `%d`.

```xs
int score = 0;

void addPoint() {
    score = score + 1;
    xsChatData("[debug] score is now %d", score);
}
```

Mark such lines with a word like "[debug]", so that you can find and remove them before anyone else plays.

---

### 11

> **They ask:** Special map: a ring of water.

**Vitruvius:** A moat worthy of a giant. Ring of Water. The file does not name its author.

> *[Map of 4,755 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 16 `create_terrain` and 0 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Companions.** It reads 4 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

Save it as a text file ending in `.rms`, and change one thing at a time.

> **They ask:** Our checker read this and found:
> - Line 7: the `start_random` is never closed: write `end_random` on a line of its own, after the last thing that depends on it
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A moat worthy of a giant. Ring of Water. The file does not name its author.

> *[Map of 4,766 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 16 `create_terrain` and 0 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Companions.** It reads 4 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

Save it as a text file ending in `.rms`, and change one thing at a time.

---

### 12

> **They ask:** Write the RMS for 7 gold mines per player between 16 and 21 tiles away.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_player 16
  max_distance_to_players 21
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the gold mines neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 7: `min_distance_to_player` is not a map command; real names like it: min_distance_to_players, min_distance_to_map_edge, max_distance_to_players
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 21
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the gold mines neutral, and `set_place_for_every_player` repeats the group for each player.

---

### 13

> **They ask:** Show me how to change a strategic number in an AI, and how to test one later.

**Vitruvius:** `set-strategic-number` writes it and `strategic-number` asks about it. Use only numbers that exist; a name that merely sounds right will stop the file from loading.

```per
(defrule
	(current-age >= castle-age)
=>
	(set-strategic-number sn-minimum-attack-group-size 8)
	(disable-self)
)

(defrule
	(strategic-number sn-minimum-attack-group-size >= 8)
=>
	(chat-to-allies "We attack only in strength now.")
	(disable-self)

```

> **They ask:** Our checker read this and found:
> - 8 opening brackets but 7 closing ones
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** `set-strategic-number` writes it and `strategic-number` asks about it. Use only numbers that exist; a name that merely sounds right will stop the file from loading.

```per
(defrule
	(current-age >= castle-age)
=>
	(set-strategic-number sn-minimum-attack-group-size 8)
	(disable-self)
)

(defrule
	(strategic-number sn-minimum-attack-group-size >= 8)
=>
	(chat-to-allies "We attack only in strength now.")
	(disable-self)
)
```

---

### 14

> **They ask:** i want a desert islands map, one island per player, with palm woods with hills too (DE)

**Vitruvius:** Islands with hills, so that each shore has its watchtower. Here is the complete script. Each player land has its own zone by default, so `other_zone_avoidance_distance 9` keeps the islands apart.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DESERT
  land_percent 50
  base_size 9
  other_zone_avoidance_distance 9
}

<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain DESERT
  number_of_tiles 800
  number_of_clumps 10
  set_scale_by_groups
  enable_balanced_elevation
}

<TERRAIN_GENERATION>
create_terrain PALM_DESERT {
  set_place_for_every_player
  base_terrain DESERT
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it. Measure twice, build once.

> **They ask:** Our checker read this and found:
> - Line 24: `set_place_for_every_player` does not belong in create_terrain: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Islands with hills, so that each shore has its watchtower. Here is the complete script. Each player land has its own zone by default, so `other_zone_avoidance_distance 9` keeps the islands apart.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DESERT
  land_percent 50
  base_size 9
  other_zone_avoidance_distance 9
}

<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain DESERT
  number_of_tiles 800
  number_of_clumps 10
  set_scale_by_groups
  enable_balanced_elevation
}

<TERRAIN_GENERATION>
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it. Measure twice, build once.

---

### 15

> **They ask:** What does `set_circular_placement` measure: the distance from the middle of the map, or from the player?

**Vitruvius:** From the player, when the object belongs to one. It makes `min_distance_to_players` and `max_distance_to_players` a true circle. Without it they are a square, whose corners lie much farther away.

```rms
<LAND_GENERATION>
base_terrains GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object SHEEP {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  set_circular_placement
  min_distance_to_players 8
  max_distance_to_players 9
}
```

It does not arrange anything around the centre of the map, and it does not seat the players. If you surround a town with walls, leave it out: those are traditionally square.

> **They ask:** Our checker read this and found:
> - Line 2: `base_terrains` is not a map command; real names like it: base_terrain, base_layer, base_elevation
> - Line 2: `GRASS` is not a map command
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** From the player, when the object belongs to one. It makes `min_distance_to_players` and `max_distance_to_players` a true circle. Without it they are a square, whose corners lie much farther away.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object SHEEP {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  set_circular_placement
  min_distance_to_players 8
  max_distance_to_players 9
}
```

It does not arrange anything around the centre of the map, and it does not seat the players. If you surround a town with walls, leave it out: those are traditionally square.

---

### 16

> **They ask:** Create a random map where every player starts inside stone walls. Definitive Edition.

**Vitruvius:** Ad moenia, to the walls! Each player begins in a walled town with four towers. The richer gold lies outside, so sooner or later someone must open a gate.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percentage 30
  base_size 12
  circle_radius 30
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percentage 9
  number_of_clumps 14
  set_scale_by_groups
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas 23
}

<OBJECTS_GENERATION>
/* The town center comes first: the walls take their centre from it. */
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
/* Equal distances keep the ring free of gaps. The game adds the gates. */
create_object WALL {
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 18
}
create_object WATCH_TOWER {
  number_of_objects 4
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 15
  temp_min_distance_group_placement 14
}
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 11
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
}
/* The richer gold lies outside, so no one can sit at home for ever. */
create_object GOLD {
  number_of_objects 7
  number_of_groups 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 24
  max_distance_to_players 32
}
```

**Three things to know**
- The town center is placed before the wall. Otherwise the wall forms around the middle of the map.
- The two wall distances are equal, for a varying radius may leave gaps beside the gates.
- Forests keep 23 tiles away from the start, so they do not swallow the wall at 18.

This has passed a structure check only. Generate it several times in the editor and walk the whole ring, looking for gaps.

> **They ask:** Our checker read this and found:
> - Line 8: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
> - Line 16: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Ad moenia, to the walls! Each player begins in a walled town with four towers. The richer gold lies outside, so sooner or later someone must open a gate.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 30
  base_size 12
  circle_radius 30
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 9
  number_of_clumps 14
  set_scale_by_groups
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas 23
}

<OBJECTS_GENERATION>
/* The town center comes first: the walls take their centre from it. */
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
/* Equal distances keep the ring free of gaps. The game adds the gates. */
create_object WALL {
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 18
}
create_object WATCH_TOWER {
  number_of_objects 4
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 15
  temp_min_distance_group_placement 14
}
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 11
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
}
/* The richer gold lies outside, so no one can sit at home for ever. */
create_object GOLD {
  number_of_objects 7
  number_of_groups 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 24
  max_distance_to_players 32
}
```

**Three things to know**
- The town center is placed before the wall. Otherwise the wall forms around the middle of the map.
- The two wall distances are equal, for a varying radius may leave gaps beside the gates.
- Forests keep 23 tiles away from the start, so they do not swallow the wall at 18.

This has passed a structure check only. Generate it several times in the editor and walk the whole ring, looking for gaps.

---

### 17

> **They ask:** ok so dont laugh but i've never coded anything in my life. is it possible for someone like me to make a map??

**Vitruvius:** I am not laughing. *Nemo nascitur artifex*: nobody is born a craftsman. Yes, you can, and here is a whole map to prove it:

```rms
<PLAYER_SETUP>
random_placements

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
```

Read it as three orders:
1. **Player setup:** put the players where you like.
2. **Lands:** cover the ground with grass, and give each player a piece of it.
3. **Objects:** give everyone a town centre, villagers and a scout.

It is a bare field, with no gold and no trees, but it is a map. Save it as `first.rms`, then change the word `GRASS` to `DESERT` in both places and see what happens. That is all scripting is: change one thing, look, repeat.

> **They ask:** Our checker read this and found:
> - Line 2: `random_placements` is not a map command; real names like it: random_placement, force_placement, group_placement_radius
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** I am not laughing. *Nemo nascitur artifex*: nobody is born a craftsman. Yes, you can, and here is a whole map to prove it:

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
```

Read it as three orders:
1. **Player setup:** put the players where you like.
2. **Lands:** cover the ground with grass, and give each player a piece of it.
3. **Objects:** give everyone a town centre, villagers and a scout.

It is a bare field, with no gold and no trees, but it is a map. Save it as `first.rms`, then change the word `GRASS` to `DESERT` in both places and see what happens. That is all scripting is: change one thing, look, repeat.

---

### 18

> **They ask:** What is the difference between `terrain_mask 1` and `terrain_mask 2`? Is one lighter and the other heavier?

**Vitruvius:** They do look different, but the great difference is which soil rules.

- `terrain_mask 1` lays the new terrain **over** the old. It looks blended, yet still *behaves* like the old one.
- `terrain_mask 2` lays the new terrain **under** the old, and the ground now behaves like the new one.

So a forest painted over grass with mask 1 is only a leafy floor, without trees. With mask 2 it is a forest indeed.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percentage 40
}
<TERRAIN_GENERATION>
create_terrain DIRT {
  base_terrain GRASS
  land_percentage 12
  number_of_clumps 25
  terrain_mask 1
}
```

For mere decoration, 1 is the safe choice.

> **They ask:** Our checker read this and found:
> - Line 5: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
> - Line 10: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** They do look different, but the great difference is which soil rules.

- `terrain_mask 1` lays the new terrain **over** the old. It looks blended, yet still *behaves* like the old one.
- `terrain_mask 2` lays the new terrain **under** the old, and the ground now behaves like the new one.

So a forest painted over grass with mask 1 is only a leafy floor, without trees. With mask 2 it is a forest indeed.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain DIRT {
  base_terrain GRASS
  land_percent 12
  number_of_clumps 25
  terrain_mask 1
}
```

For mere decoration, 1 is the safe choice.

---

### 19

> **They ask:** Hello! Would you write an open dry land map with oak woods, with a few hills, for Definitive Edition? Thank you!

**Vitruvius:** Salve! Open ground, with hills for those wise enough to take them first. Here is the complete script.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain DIRT
create_player_lands {
  number_of_clumps 2
  terrain_type DIRT
  land_percent 40
  base_size 9
  circle_radius 36
}

<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain DIRT
  number_of_tiles 800
  number_of_clumps 10
  set_scale_by_groups
  enable_balanced_elevation
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain DIRT
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it. Measure twice, build once.

> **They ask:** Our checker read this and found:
> - Line 7: `number_of_clumps` does not belong in create_player_lands: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Salve! Open ground, with hills for those wise enough to take them first. Here is the complete script.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain DIRT
create_player_lands {
  terrain_type DIRT
  land_percent 40
  base_size 9
  circle_radius 36
}

<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain DIRT
  number_of_tiles 800
  number_of_clumps 10
  set_scale_by_groups
  enable_balanced_elevation
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain DIRT
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it. Measure twice, build once.

---

### 20

> **They ask:** My forests look right on a small map, but on the largest they become a few enormous blots. Why?

**Vitruvius:** `land_percent` already grows with the map, but `number_of_clumps` does not. The same twenty clumps must share far more forest, so each becomes a monster. Let the number of clumps grow too:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 10
  number_of_clump 12
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

The number you write is for a map of 100 by 100 tiles, so choose it a little lower than before.

> **They ask:** Our checker read this and found:
> - Line 11: `number_of_clump` is not a map command; real names like it: number_of_clumps, number_of_groups, number_of_tiles
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** `land_percent` already grows with the map, but `number_of_clumps` does not. The same twenty clumps must share far more forest, so each becomes a monster. Let the number of clumps grow too:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

The number you write is for a map of 100 by 100 tiles, so choose it a little lower than before.

---

### 21

> **They ask:** Write an XS rule that announces, once, when player 1 reaches the Castle Age.

**Vitruvius:** Let a sentry look every few seconds, then go off duty when the news is delivered.

```xs
rule castleAgeWatch
    active
    minInterval 5
    maxInterval 5
{
    if (xsPlayerAttribute(1, cAttributeCurrentAge) >= cCastleAge) {
        xsChat("Player %d has reached the Castle Age.", 1);
        xsDisableSelf();
    }
}
```

The function is `xsPlayerAttribute`. There is no `xsGetPlayerAttribute`, natural as the name sounds.

> **They ask:** Our checker read this and found:
> - `xsChat` is not in XS; real names like it: xsChatData, xsGetTechState, xsCreateUnit
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Let a sentry look every few seconds, then go off duty when the news is delivered.

```xs
rule castleAgeWatch
    active
    minInterval 5
    maxInterval 5
{
    if (xsPlayerAttribute(1, cAttributeCurrentAge) >= cCastleAge) {
        xsChatData("Player %d has reached the Castle Age.", 1);
        xsDisableSelf();
    }
}
```

The function is `xsPlayerAttribute`. There is no `xsGetPlayerAttribute`, natural as the name sounds.

---

### 22

> **They ask:** Make me a grassy map with a lake in the middle and pine woods. Definitive Edition.

**Vitruvius:** A lake at the heart of the map: every road must bend around it. Here is the complete script. The lake is a non-player land placed at 50 50, the centre of the map.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  number_of_clumps 2
  terrain_type GRASS
  land_percent 40
  base_size 9
  circle_radius 38
}
create_land {
  terrain_type WATER
  land_percent 10
  land_position 50 50
}

<TERRAIN_GENERATION>
create_terrain PINE_FOREST {
  base_terrain GRASS
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it.

> **They ask:** Our checker read this and found:
> - Line 7: `number_of_clumps` does not belong in create_player_lands: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A lake at the heart of the map: every road must bend around it. Here is the complete script. The lake is a non-player land placed at 50 50, the centre of the map.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
  circle_radius 38
}
create_land {
  terrain_type WATER
  land_percent 10
  land_position 50 50
}

<TERRAIN_GENERATION>
create_terrain PINE_FOREST {
  base_terrain GRASS
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it.

---

### 23

> **They ask:** Hello! Would you write an open grassy land map with pine woods, with a few hills, for Definitive Edition? Thank you!

**Vitruvius:** Salve! Open ground, with hills for those wise enough to take them first. Here is the complete script.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
  circle_radius 36
}

<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain GRASS
  number_of_tiles 800
  number_of_clumps 10
  set_scale_by_groups
  enable_balanced_elevation
}

<TERRAIN_GENERATION>
create_terrain PINE_FOREST {
  base_terrain GRASS
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  base_size 9
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it.

> **They ask:** Our checker read this and found:
> - Line 34: `base_size` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Salve! Open ground, with hills for those wise enough to take them first. Here is the complete script.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
  circle_radius 36
}

<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain GRASS
  number_of_tiles 800
  number_of_clumps 10
  set_scale_by_groups
  enable_balanced_elevation
}

<TERRAIN_GENERATION>
create_terrain PINE_FOREST {
  base_terrain GRASS
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
if REGICIDE
  create_object KING {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
  }
endif
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 3
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 3
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  temp_min_distance_group_placement 18
}
```
This has passed a structure check only. Generate it in the scenario editor before relying on it.

---

### 24

> **They ask:** Write an XS function that gives player 1's Knights 20 more hitpoints.

**Vitruvius:** Knights are object 38. An old list says 74, but that is the Militia, and you would have knighted the wrong man.

```xs
const int KNIGHT = 38;

void upgradeKnights() {
    xsEffect(cAddAttribute, KNIGHT, cHitpoints, 20, 1);
}
```

`cAddAttribute` adds to the present value; `cSetAttribute` would replace it. Cavaliers and Paladins are separate objects and need lines of their own. If you call this twice, the Knights gain 40.

> **They ask:** Our checker read this and found:
> - `xsEffect` is not in XS; real names like it: xsEffectAmount, cAttrSetEffect, cSelectionEffect
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Knights are object 38. An old list says 74, but that is the Militia, and you would have knighted the wrong man.

```xs
const int KNIGHT = 38;

void upgradeKnights() {
    xsEffectAmount(cAddAttribute, KNIGHT, cHitpoints, 20, 1);
}
```

`cAddAttribute` adds to the present value; `cSetAttribute` would replace it. Cavaliers and Paladins are separate objects and need lines of their own. If you call this twice, the Knights gain 40.

---

[Next page](mending_v1_02.md)
