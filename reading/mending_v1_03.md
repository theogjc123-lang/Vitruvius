# A first attempt with a fault, and the mended answer, page 3 of 8

### 51

> **They ask:** My AI attacks walls with swordsmen. How do I make it build rams?

**Vitruvius:** Give it the right tool:
```per
(defrule
	(unit-type-count-total battering-ram-line < 4)
	(can-train battering-ram-line)
=>
	(train battering-ram-line)

```
This keeps up to four rams, counting those in training. `can-train` already checks the age, the building and the cost, but the AI must have built a Siege Workshop.

A rule elsewhere must send them into the attack.

> **They ask:** Our checker read this and found:
> - 4 opening brackets but 3 closing ones
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Give it the right tool:
```per
(defrule
	(unit-type-count-total battering-ram-line < 4)
	(can-train battering-ram-line)
=>
	(train battering-ram-line)
)
```
This keeps up to four rams, counting those in training. `can-train` already checks the age, the building and the cost, but the AI must have built a Siege Workshop.

A rule elsewhere must send them into the attack.

---

### 52

> **They ask:** whats the script for that Far Out special map, the one with random seasons

**Vitruvius:** A long march from anywhere, this one. Far Out. The file does not name its author.

> *[Map of 4,193 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 13 `create_terrain` and 0 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Companions.** It reads 5 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

If you would alter it, tell me what, and we shall alter that and nothing else.

> **They ask:** Our checker read this and found:
> - Line 47: the `if` is never closed: write `endif` on a line of its own, after the last thing that depends on it
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A long march from anywhere, this one. Far Out. The file does not name its author.

> *[Map of 4,199 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 13 `create_terrain` and 0 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Companions.** It reads 5 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 53

> **They ask:** Make me a desert map with a lake in the middle and palm woods. Definitive Edition.

**Vitruvius:** A lake at the heart of the map: every road must bend around it. Here is the complete script. The lake is a non-player land placed at 50 50, the centre of the map.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain DESERT
create_player_lands {
  terrain_type DESERT
  land_percentage 40
  base_size 9
  circle_radius 38
}
create_land {
  terrain_type WATER
  land_percentage 10
  land_position 50 50
}

<TERRAIN_GENERATION>
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percentage 10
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
> - Line 8: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
> - Line 14: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
> - Line 21: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A lake at the heart of the map: every road must bend around it. Here is the complete script. The lake is a non-player land placed at 50 50, the centre of the map.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain DESERT
create_player_lands {
  terrain_type DESERT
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
This has passed a structure check only. Generate it in the scenario editor before relying on it.

---

### 54

> **They ask:** i want an open dry land map with oak woods (DE)

**Vitruvius:** Salve! Open ground, then, where a commander has nowhere to hide. Here is the complete script.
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Festina lente*: make haste slowly.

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
base_terrain DIRT
create_player_lands {
  terrain_type DIRT
  land_percent 40
  base_size 9
  circle_radius 36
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Festina lente*: make haste slowly.

---

### 55

> **They ask:** forest nothing but the trees grow back lol

**Vitruvius:** A cruel jest upon the woodcutter! It is called Deforest Nothing, by Zetnus, and it is quite short.

```rms
/*
Deforest Nothing

created 27 July 2021
by Zetnus
zetnus@outlook.com
Zetnus#6414 on Discord

Forest Nothing with regrowing trees!

Learn about random map scripting: https://docs.google.com/document/d/e/2PACX-1vR_I1I9u-hI2FFm-EYyjoM_-9dNJFOfTaIgr05wXNbdpv9tI18b6r18ARULy3Jqyvlq6-lc2VjX6xP4/pub

*/


/* =================================================================================================== */
<PLAYER_SETUP>
grouped_by_team
ai_info_map_type CUSTOM 0 1 0
behavior_version 1

#const TREE_STUMP 415
effect_amount SET_ATTRIBUTE TREE_STUMP ATTR_DEAD_ID 413 /* snow pine tree */


<LAND_GENERATION>
base_terrain GRASS
create_player_lands
{
    terrain_type GRASS
    number_of_tiles 100
	base_size 22
	circle_radius 40 0
}


<TERRAIN_GENERATION>
create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
	set_avoid_player_start_areas
}

create_terrain LEAVES
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
	spacing_to_other_terrain 4
}

create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
}

<OBJECTS_GENERATION>

create_object TOWN_CENTER
{
	set_place_for_every_player
	max_distance_to_players 0
}

create_object VILLAGER
{	
	set_place_for_every_player
	find_closest
}

if REGICIDE
create_object KING
{	
	set_place_for_every_player
	find_closest
}
endif
```

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Work.** The text holds 3 `create_terrain` and 3 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide.

I have shortened nothing. *Vale.*

> **They ask:** Our checker read this and found:
> - Line 51: `spacing_to_other_terrain` is not a map command; real names like it: spacing_to_other_terrain_types, spacing_to_specific_terrain, max_distance_to_other_zones
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A cruel jest upon the woodcutter! It is called Deforest Nothing, by Zetnus, and it is quite short.

```rms
/*
Deforest Nothing

created 27 July 2021
by Zetnus
zetnus@outlook.com
Zetnus#6414 on Discord

Forest Nothing with regrowing trees!

Learn about random map scripting: https://docs.google.com/document/d/e/2PACX-1vR_I1I9u-hI2FFm-EYyjoM_-9dNJFOfTaIgr05wXNbdpv9tI18b6r18ARULy3Jqyvlq6-lc2VjX6xP4/pub

*/


/* =================================================================================================== */
<PLAYER_SETUP>
grouped_by_team
ai_info_map_type CUSTOM 0 1 0
behavior_version 1

#const TREE_STUMP 415
effect_amount SET_ATTRIBUTE TREE_STUMP ATTR_DEAD_ID 413 /* snow pine tree */


<LAND_GENERATION>
base_terrain GRASS
create_player_lands
{
    terrain_type GRASS
    number_of_tiles 100
	base_size 22
	circle_radius 40 0
}


<TERRAIN_GENERATION>
create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
	set_avoid_player_start_areas
}

create_terrain LEAVES
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
	spacing_to_other_terrain_types 4
}

create_terrain FOREST
{
	base_terrain GRASS
	land_percent 100
	number_of_clumps 9320
}

<OBJECTS_GENERATION>

create_object TOWN_CENTER
{
	set_place_for_every_player
	max_distance_to_players 0
}

create_object VILLAGER
{	
	set_place_for_every_player
	find_closest
}

if REGICIDE
create_object KING
{	
	set_place_for_every_player
	find_closest
}
endif
```

- **Land.** Everything grows from `create_player_lands`; there is no separate `create_land`.
- **Work.** The text holds 3 `create_terrain` and 3 `create_object` commands.
- **Game modes.** It has branches of its own for Regicide.

I have shortened nothing. *Vale.*

---

### 56

> **They ask:** Motherland special map.

**Vitruvius:** *Patria.* Here it is. The file does not name its author.

> *[Map of 4,711 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 15 `create_terrain` and 0 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Companions.** It reads 4 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

Save it as a text file ending in `.rms`, and change one thing at a time.

> **They ask:** Our checker read this and found:
> - Line 40: the `if` is never closed: write `endif` on a line of its own, after the last thing that depends on it
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** *Patria.* Here it is. The file does not name its author.

> *[Map of 4,717 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 15 `create_terrain` and 0 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Companions.** It reads 4 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

Save it as a text file ending in `.rms`, and change one thing at a time.

---

### 57

> **They ask:** This does nothing: `xsEffectAmount(cSetAttribute, cHitpoints, cAttributeSet, 120, cInfantryClass);` I want player 1's infantry to have 120 hitpoints.

**Vitruvius:** The words are right but stand in the wrong places. The order is: effect, **who**, **what**, how much, which player.

```xs
void toughInfantry() {
    xsEffect(cSetAttribute, cInfantryClass, cHitpoints, 120, 1);
}
```

`cAttributeSet` does not belong here. It is for player resources, with `cModResource`. The same order serves for speed (`cMovementSpeed`), sight (`cLineOfSight`) and the rest. To make every man 10% faster, use `cMulAttribute` with 1.1.

> **They ask:** Our checker read this and found:
> - `xsEffect` is not in XS; real names like it: xsEffectAmount, cAttrSetEffect, cSelectionEffect
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** The words are right but stand in the wrong places. The order is: effect, **who**, **what**, how much, which player.

```xs
void toughInfantry() {
    xsEffectAmount(cSetAttribute, cInfantryClass, cHitpoints, 120, 1);
}
```

`cAttributeSet` does not belong here. It is for player resources, with `cModResource`. The same order serves for speed (`cMovementSpeed`), sight (`cLineOfSight`) and the rest. To make every man 10% faster, use `cMulAttribute` with 1.1.

---

### 58

> **They ask:** I want a one-against-one map where neither player can blame the gold. How close can a random map come?

**Vitruvius:** Very close in distance, though not a perfect mirror. Give both players the same objects on the same ring:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  set_tight_grouping
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  set_circular_placement
  min_distance_to_players 12
  max_distance_to_players 12
}
```

`set_circular_placement` measures a true circle; without it the distance is a square, and gold in a corner lies farther away. The direction is still left to chance: one player may find gold behind the town, the other in front. If you want every stone mirrored, place each piece at a fixed `land_position`.

> **They ask:** Our checker read this and found:
> - Line 4: `set_tight_grouping` does not belong in create_player_lands: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Very close in distance, though not a perfect mirror. Give both players the same objects on the same ring:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  set_circular_placement
  min_distance_to_players 12
  max_distance_to_players 12
}
```

`set_circular_placement` measures a true circle; without it the distance is a square, and gold in a corner lies farther away. The direction is still left to chance: one player may find gold behind the town, the other in front. If you want every stone mirrored, place each piece at a fixed `land_position`.

---

### 59

> **They ask:** ai for a city thats under siege pls, it shouldnt attack anyone just keep making a few defenders

**Vitruvius:** Short and sensible: this is Lord Basse's city of Vilnius, from the fourth Jadwiga scenario. The people do not gather and the soldiers do not march. From the fifth minute it keeps up to 16 spearmen, 8 archers and 6 knights, replacing whoever falls, and that is all.

```per
; Jadwiga - Part IV: The Siege of Vilnius
; Player 3: Vilnius (Ally)
; AI by Lord Basse

; Mostly immobile, but trains some defending soldiers to help the player * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * 

(defrule ;villagers
	(true)
=>
	(set-strategic-number sn-maximum-food-drop-distance 0)
	(set-strategic-number sn-maximum-wood-drop-distance 0)
	(set-strategic-number sn-maximum-gold-drop-distance 0)
	(set-strategic-number sn-maximum-hunt-drop-distance 0)
	(set-strategic-number sn-maximum-stone-drop-distance 0)
	(set-strategic-number sn-food-gatherer-percentage 0)
	(set-strategic-number sn-wood-gatherer-percentage 0)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(set-strategic-number sn-cap-civilian-explorers 0)
	(set-strategic-number sn-percent-civilian-explorers 0) 
	(disable-self)
)
(defrule ;military
	(true)
=>
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-hits-before-alliance-change 25)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-enemy-sighted-response-distance 10)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-relic-return-distance 0)
	(set-strategic-number sn-minimum-town-size 0)
	(set-strategic-number sn-maximum-town-size 0)
	(set-difficulty-parameter ability-to-maintain-distance 60)
	(set-difficulty-parameter ability-to-dodge-missiles 60)
	(disable-self)
)

(defrule
	(game-clock greater-or-equal 120)
=>
	(set-strategic-number sn-minimum-town-size 10)
	(set-strategic-number sn-maximum-town-size 10)
	(disable-self)
)

(defrule
	(game-clock greater-or-equal 300)
	(unit-type-count-total spearman-line < 16)
	(can-train spearman-line)
=>
	(train spearman-line)
)

(defrule
	(game-clock greater-or-equal 300)
	(unit-type-count-total archer-line < 8)
	(can-train archer-line)
=>
	(train archer-line)
)

(defrule
	(game-clock greater-or-equal 300)
	(unit-type-count-total knight-line < 6)
	(can-train knight-line)
=>
	(train knight-line)
)
```

- **Size.** 6 rules.
- **What it trains.** `archer-line`, `knight-line` and `spearman-line`.

It gathers nothing, so the city needs resources in store or a tribute from your triggers. When the coffers are empty the replacements stop, which may be just the drama you want.

> **They ask:** Our checker read this and found:
> - `game-clock` is not an AI command; real names like it: game-type, game-time, regicide-game
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Short and sensible: this is Lord Basse's city of Vilnius, from the fourth Jadwiga scenario. The people do not gather and the soldiers do not march. From the fifth minute it keeps up to 16 spearmen, 8 archers and 6 knights, replacing whoever falls, and that is all.

```per
; Jadwiga - Part IV: The Siege of Vilnius
; Player 3: Vilnius (Ally)
; AI by Lord Basse

; Mostly immobile, but trains some defending soldiers to help the player * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * 

(defrule ;villagers
	(true)
=>
	(set-strategic-number sn-maximum-food-drop-distance 0)
	(set-strategic-number sn-maximum-wood-drop-distance 0)
	(set-strategic-number sn-maximum-gold-drop-distance 0)
	(set-strategic-number sn-maximum-hunt-drop-distance 0)
	(set-strategic-number sn-maximum-stone-drop-distance 0)
	(set-strategic-number sn-food-gatherer-percentage 0)
	(set-strategic-number sn-wood-gatherer-percentage 0)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(set-strategic-number sn-cap-civilian-explorers 0)
	(set-strategic-number sn-percent-civilian-explorers 0) 
	(disable-self)
)
(defrule ;military
	(true)
=>
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-hits-before-alliance-change 25)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-enemy-sighted-response-distance 10)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-relic-return-distance 0)
	(set-strategic-number sn-minimum-town-size 0)
	(set-strategic-number sn-maximum-town-size 0)
	(set-difficulty-parameter ability-to-maintain-distance 60)
	(set-difficulty-parameter ability-to-dodge-missiles 60)
	(disable-self)
)

(defrule
	(game-time greater-or-equal 120)
=>
	(set-strategic-number sn-minimum-town-size 10)
	(set-strategic-number sn-maximum-town-size 10)
	(disable-self)
)

(defrule
	(game-time greater-or-equal 300)
	(unit-type-count-total spearman-line < 16)
	(can-train spearman-line)
=>
	(train spearman-line)
)

(defrule
	(game-time greater-or-equal 300)
	(unit-type-count-total archer-line < 8)
	(can-train archer-line)
=>
	(train archer-line)
)

(defrule
	(game-time greater-or-equal 300)
	(unit-type-count-total knight-line < 6)
	(can-train knight-line)
=>
	(train knight-line)
)
```

- **Size.** 6 rules.
- **What it trains.** `archer-line`, `knight-line` and `spearman-line`.

It gathers nothing, so the city needs resources in store or a tribute from your triggers. When the coffers are empty the replacements stop, which may be just the drama you want.

---

### 60

> **They ask:** My map script does not recognize VILLAGER. Must I write `#include_drs random_map.def` at the top?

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
  land_percent 10
  number_of_objects 3
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}
```

A name that is *not* predefined is another matter. For that you need a `#const` line with the right number.

> **They ask:** Our checker read this and found:
> - Line 9: `land_percent` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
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

### 61

> **They ask:** Can I make a forest that looks dense but lets soldiers walk through, by setting its spacing to 0?

**Vitruvius:** No. `spacing_to_other_terrain_types` only decides how near a forest may come to other terrains, and 0 is already the default. The trees themselves block the way.

What you can do is paint a forest floor with `terrain_mask 1`, which takes its looks from the new terrain but its behaviour from the grass below, and then scatter single trees upon it:

```rms
<LAND_GENERATION>
base_terrains GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrains GRASS
  land_percent 15
  number_of_clumps 10
  terrain_mask 1
}
<OBJECTS_GENERATION>
create_object OAKTREE {
  number_of_objects 150
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 12
}
```

Soldiers pass between the trees, not through them. It is an open wood rather than a ghostly one. I have not seen it in the game, so look before you publish.

> **They ask:** Our checker read this and found:
> - Line 2: `base_terrains` is not a map command; real names like it: base_terrain, base_layer, base_elevation
> - Line 2: `GRASS` is not a map command
> - Line 9: `base_terrains` is not a map command; real names like it: base_terrain, base_layer, base_elevation
> - Line 9: `GRASS` is not a map command
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** No. `spacing_to_other_terrain_types` only decides how near a forest may come to other terrains, and 0 is already the default. The trees themselves block the way.

What you can do is paint a forest floor with `terrain_mask 1`, which takes its looks from the new terrain but its behaviour from the grass below, and then scatter single trees upon it:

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
  land_percent 15
  number_of_clumps 10
  terrain_mask 1
}
<OBJECTS_GENERATION>
create_object OAKTREE {
  number_of_objects 150
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 12
}
```

Soldiers pass between the trees, not through them. It is an open wood rather than a ghostly one. I have not seen it in the game, so look before you publish.

---

### 62

> **They ask:** Write the RMS for 5 stone mines per player between 16 and 21 tiles away.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object STONE {
  land_percent 10
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 21
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the stone mines neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 3: `land_percent` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 21
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the stone mines neutral, and `set_place_for_every_player` repeats the group for each player.

---

### 63

> **They ask:** Write an XS rule that rings a bell in chat every minute and counts the minutes.

**Vitruvius:** A rule with an interval of 60 is the simplest water clock.

```xs
int minutesPassed = 0;

rule minuteBell
    active
    minInterval 60
    maxInterval 60
{
    minutesPassed = minutesPassed + 1;
    xsChat("Minutes since the start: %d", minutesPassed);
}
```

There is no need for a rule that wakes every second and counts to sixty.

> **They ask:** Our checker read this and found:
> - `xsChat` is not in XS; real names like it: xsChatData, xsGetTechState, xsCreateUnit
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A rule with an interval of 60 is the simplest water clock.

```xs
int minutesPassed = 0;

rule minuteBell
    active
    minInterval 60
    maxInterval 60
{
    minutesPassed = minutesPassed + 1;
    xsChatData("Minutes since the start: %d", minutesPassed);
}
```

There is no need for a rule that wakes every second and counts to sixty.

---

### 64

> **They ask:** Hello! Would you write a dry team islands map with oak woods, for Definitive Edition? Thank you!

**Vitruvius:** Allies on common soil, with the sea as their wall. Here is the complete script. `set_zone_by_team` lets allied lands join, while other teams stay 10 tiles away.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  set_tight_grouping
  terrain_type DIRT
  land_percent 60
  base_size 9
  set_zone_by_team
  other_zone_avoidance_distance 10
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Vale!*

> **They ask:** Our checker read this and found:
> - Line 7: `set_tight_grouping` does not belong in create_player_lands: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Allies on common soil, with the sea as their wall. Here is the complete script. `set_zone_by_team` lets allied lands join, while other teams stay 10 tiles away.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DIRT
  land_percent 60
  base_size 9
  set_zone_by_team
  other_zone_avoidance_distance 10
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Vale!*

---

### 65

> **They ask:** What does `set_circular_placement` measure: the distance from the middle of the map, or from the player?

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
  set_tight_groups
  set_gaia_object_only
  set_place_for_every_player
  set_circular_placement
  min_distance_to_players 8
  max_distance_to_players 9
}
```

It does not arrange anything around the centre of the map, and it does not seat the players. If you surround a town with walls, leave it out: those are traditionally square.

> **They ask:** Our checker read this and found:
> - Line 10: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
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

### 66

> **They ask:** can u make a desert coastal map with one shared continent, sea around it and palm woods? for DE

**Vitruvius:** One continent with the sea all around, much as we Romans liked to picture the world. Here is the complete script. All lands share zone 1, so they may join, and the borders leave sea at the edges.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DESERT
  land_percent 65
  base_size 9
  zone 1
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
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
> - Line 29: `base_size` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** One continent with the sea all around, much as we Romans liked to picture the world. Here is the complete script. All lands share zone 1, so they may join, and the borders leave sea at the edges.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DESERT
  land_percent 65
  base_size 9
  zone 1
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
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
This has passed a structure check only. Generate it in the scenario editor before relying on it.

---

### 67

> **They ask:** I put a desert at `land_position 50 90`, expecting it at the bottom of the screen. It appeared to the lower right. Why?

**Vitruvius:** Because the map is a diamond, and its corners are not where the numbers suggest.

| Corner on screen | land_position |
|---|---|
| West, left | 0 0 |
| North, top | 99 0 |
| East, right | 99 99 |
| South, bottom | 0 99 |

So 50 90 lies towards the edge between south and east. For the true south, take a small first number and a large second one:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_land {
  number_of_clumps 3
  terrain_type DESERT
  land_percent 12
  land_position 12 88
  clumping_factor 15
}
```

For the frozen north, reverse them: 88 12.

> **They ask:** Our checker read this and found:
> - Line 4: `number_of_clumps` does not belong in create_land: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Because the map is a diamond, and its corners are not where the numbers suggest.

| Corner on screen | land_position |
|---|---|
| West, left | 0 0 |
| North, top | 99 0 |
| East, right | 99 99 |
| South, bottom | 0 99 |

So 50 90 lies towards the edge between south and east. For the true south, take a small first number and a large second one:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_land {
  terrain_type DESERT
  land_percent 12
  land_position 12 88
  clumping_factor 15
}
```

For the frozen north, reverse them: 88 12.

---

### 68

> **They ask:** This does nothing: `xsEffectAmount(cSetAttribute, cHitpoints, cAttributeSet, 120, cInfantryClass);` I want player 1's infantry to have 120 hitpoints.

**Vitruvius:** The words are right but stand in the wrong places. The order is: effect, **who**, **what**, how much, which player.

```xs
void toughInfantry() {
    xsEffectAmount(cSetAttribute, cInfantryClass, cHitpoints, 120, 1);

```

`cAttributeSet` does not belong here. It is for player resources, with `cModResource`. The same order serves for speed (`cMovementSpeed`), sight (`cLineOfSight`) and the rest. To make every man 10% faster, use `cMulAttribute` with 1.1.

> **They ask:** Our checker read this and found:
> - 1 `{` but 0 `}`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** The words are right but stand in the wrong places. The order is: effect, **who**, **what**, how much, which player.

```xs
void toughInfantry() {
    xsEffectAmount(cSetAttribute, cInfantryClass, cHitpoints, 120, 1);
}
```

`cAttributeSet` does not belong here. It is for player resources, with `cModResource`. The same order serves for speed (`cMovementSpeed`), sight (`cLineOfSight`) and the rest. To make every man 10% faster, use `cMulAttribute` with 1.1.

---

### 69

> **They ask:** I want more loose trees on larger maps. I tried `set_scale_by_groups` inside `create_object`. Why is it ignored?

**Vitruvius:** It belongs to terrains and hills. Objects have a scaling command of their own, `set_scaling_to_map_size`:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object OAKTREE {
  number_of_objects 20
  set_scaling_to_map_size
  set_gaia_objects_only
  min_distance_to_players 10
}
```

To scale by the number of players instead, use `set_scaling_to_player_number`. Choose one; they do not work together.

> **They ask:** Our checker read this and found:
> - Line 11: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** It belongs to terrains and hills. Objects have a scaling command of their own, `set_scaling_to_map_size`:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object OAKTREE {
  number_of_objects 20
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 10
}
```

To scale by the number of players instead, use `set_scaling_to_player_number`. Choose one; they do not work together.

---

### 70

> **They ask:** My AI rule has `(can-train villager)` as its test and `(villager)` as its action. Nothing is trained. Why?

**Vitruvius:** You have named the man but given him no order. After the arrow, every line must be a command.

```per
(defrule
	(can-make villager)
=>
	(train villager)
)
```

`can-train` already checks the cost, so a separate test for food is not needed.

> **They ask:** Our checker read this and found:
> - `can-make` is not an AI command; real names like it: can-train, can-spy, up-can-train
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** You have named the man but given him no order. After the arrow, every line must be a command.

```per
(defrule
	(can-train villager)
=>
	(train villager)
)
```

`can-train` already checks the cost, so a separate test for food is not needed.

---

### 71

> **They ask:** I wrote `// boundary stones` in my map script and now it misbehaves. Are comments not allowed?

**Vitruvius:** They are, but with other marks. A map script knows only `/* like this */`, with a space inside each mark. The `//` belongs to XS; here the game tries to read your note as commands.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
/* boundary stones */
create_object STONE {
  number_of_objects 4
  set_tight_groups
  set_gaia_object_only
  min_distance_to_players 30
}
```

> **They ask:** Our checker read this and found:
> - Line 11: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** They are, but with other marks. A map script knows only `/* like this */`, with a space inside each mark. The `//` belongs to XS; here the game tries to read your note as commands.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
/* boundary stones */
create_object STONE {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
}
```

---

### 72

> **They ask:** How do I roll a six-sided die in XS?

**Vitruvius:** With `xsGetRandomNumberLH`. The low number is included and the high one is not, so ask for 1 and 7.

```xs
int rollDie() {
    return (xsGetRandomNumberLH(1, 7));

```

The function must be declared `int`, because it returns a number; a `void` returns nothing. Its cousin `xsGetRandomNumberMax(6)` gives 0 to 5.

> **They ask:** Our checker read this and found:
> - 1 `{` but 0 `}`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** With `xsGetRandomNumberLH`. The low number is included and the high one is not, so ask for 1 and 7.

```xs
int rollDie() {
    return (xsGetRandomNumberLH(1, 7));
}
```

The function must be declared `int`, because it returns a number; a `void` returns nothing. Its cousin `xsGetRandomNumberMax(6)` gives 0 to 5.

---

### 73

> **They ask:** Inner Circle special map script.

**Vitruvius:** The author's note gives it a second name, "Baobab Dive". Inner Circle. The file does not name its author.

> *[Map of 4,751 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 15 `create_terrain` and 1 `create_object` command.
- **Chance.** `start_random` is used twice, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Empire Wars.
- **Companions.** It reads 5 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

Save it as a text file ending in `.rms`, and change one thing at a time.

> **They ask:** Our checker read this and found:
> - Line 236: `set_place_for_each_player` is not a map command; real names like it: set_place_for_every_player, set_scaling_to_player_number, create_player_lands
> - Line 241: `set_place_for_each_player` is not a map command; real names like it: set_place_for_every_player, set_scaling_to_player_number, create_player_lands
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** The author's note gives it a second name, "Baobab Dive". Inner Circle. The file does not name its author.

> *[Map of 4,753 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 15 `create_terrain` and 1 `create_object` command.
- **Chance.** `start_random` is used twice, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Empire Wars.
- **Companions.** It reads 5 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

Save it as a text file ending in `.rms`, and change one thing at a time.

---

### 74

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
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain DIRT {
  base_terrain GRASS
  land_percent 12
  number_of_clump 25
  terrain_mask 1
}
```

For mere decoration, 1 is the safe choice.

> **They ask:** Our checker read this and found:
> - Line 11: `number_of_clump` is not a map command; real names like it: number_of_clumps, number_of_groups, number_of_tiles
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

### 75

> **They ask:** Write XS that gives player 1 a stronger bonus from high ground.

**Vitruvius:** A gift fit for a hill tribe. The game keeps this bonus in a player attribute, and the Tatars use the same value:

```xs
// Player 1 deals half as much damage again from higher ground, instead of a quarter.
void giveHillMastery() {
    xsSetPlayerAttribute(1, cAttributeElevationBonusHigher, 0.25);

```

Everyone already deals 1.25 times damage from higher ground. This adds 0.25, for 1.5 in all. Call `giveHillMastery()` from a script-call effect at the start of the scenario.

The call replaces the present value, so it adds nothing for a Tatar player, who already has 0.25.

> **They ask:** Our checker read this and found:
> - 1 `{` but 0 `}`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A gift fit for a hill tribe. The game keeps this bonus in a player attribute, and the Tatars use the same value:

```xs
// Player 1 deals half as much damage again from higher ground, instead of a quarter.
void giveHillMastery() {
    xsSetPlayerAttribute(1, cAttributeElevationBonusHigher, 0.25);
}
```

Everyone already deals 1.25 times damage from higher ground. This adds 0.25, for 1.5 in all. Call `giveHillMastery()` from a script-call effect at the start of the scenario.

The call replaces the present value, so it adds nothing for a Tatar player, who already has 0.25.

---

[Next page](mending_v1_04.md)
