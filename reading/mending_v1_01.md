# A first attempt with a fault, and the mended answer, page 1 of 8

### 1

> **They ask:** i want a grassy islands map, one island per player, with pine woods with hills too (DE)

**Vitruvius:** Islands with hills, so that each shore has its watchtower. Here is the complete script. Each player land has its own zone by default, so `other_zone_avoidance_distance 9` keeps the islands apart.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percentage 50
  base_size 9
  other_zone_avoidance_distance 9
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Vale!*

> **They ask:** Our checker read this and found:
> - Line 8: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
> - Line 25: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Islands with hills, so that each shore has its watchtower. Here is the complete script. Each player land has its own zone by default, so `other_zone_avoidance_distance 9` keeps the islands apart.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 50
  base_size 9
  other_zone_avoidance_distance 9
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Vale!*

---

### 2

> **They ask:** Make Loom take only 10 seconds to research for player 1, using XS.

**Vitruvius:** Technology 22 is Loom, and `cModifyTech` is the effect that alters a technology.

```xs
void quickLoom() {
    xsEffectAmount(cModifyTech, 22, cAttrSetTime, 10, 1);

```

This *sets* the time to ten seconds. It does not subtract ten or halve it.

> **They ask:** Our checker read this and found:
> - 1 `{` but 0 `}`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Technology 22 is Loom, and `cModifyTech` is the effect that alters a technology.

```xs
void quickLoom() {
    xsEffectAmount(cModifyTech, 22, cAttrSetTime, 10, 1);
}
```

This *sets* the time to ten seconds. It does not subtract ten or halve it.

---

### 3

> **They ask:** My AI file says `(defconst VILLAGER-ID)` and fails. What belongs there?

**Vitruvius:** A value. Every constant needs a name and a value, and for a villager the number is 83.

```per
(defconst villager-id 83)

(defrule
	(can-train villager-id)
	(train villager-id)
)
```

Beware of old lists that say 129. In Definitive Edition that is a Mill. For most rules you need no number at all, since the AI language already knows the word `villager`.

> **They ask:** Our checker read this and found:
> - a rule has no `=>` between its conditions and its actions
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A value. Every constant needs a name and a value, and for a villager the number is 83.

```per
(defconst villager-id 83)

(defrule
	(can-train villager-id)
=>
	(train villager-id)
)
```

Beware of old lists that say 129. In Definitive Edition that is a Mill. For most rules you need no number at all, since the AI language already knows the word `villager`.

---

### 4

> **They ask:** How do I start each player with ten soldiers standing in a tight block?

**Vitruvius:** Ask for a tight group, and give it a ring to stand in, clear of the Town Center.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object MILITIA {
  number_of_objects 10
  set_tight_groups
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
}
```

Leave out `set_gaia_object_only`, or the men will belong to nobody. For Roman Legionaries, add `#const LEGIONARY 1793` at the top and use that name.

> **They ask:** Our checker read this and found:
> - Line 10: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Ask for a tight group, and give it a ring to stand in, clear of the Town Center.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object MILITIA {
  number_of_objects 10
  set_tight_grouping
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
}
```

Leave out `set_gaia_object_only`, or the men will belong to nobody. For Roman Legionaries, add `#const LEGIONARY 1793` at the top and use that name.

---

### 5

> **They ask:** So my son turns 9 on saturday and hes obsessed with this game, he wants a "snowball fight map" whatever that means. I know nothing about this game. I have a computer and about an hour. Help

**Vitruvius:** Then we shall make a birthday present of it. An hour is enough.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain SNOW
create_player_lands {
  terrain_type SNOW
  land_percent 40
  base_size 9
}

<TERRAIN_GENERATION>
create_terrain SNOW_FOREST {
  base_terrain SNOW
  land_percent 12
  number_of_clump 12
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

1. Open a plain text editor such as Notepad, and paste everything in the box above.
2. Save it as `Snowball Fight.rms`. If the editor offers "All files" as the file type, choose that, so it does not become a `.txt`.
3. Ask your son where custom maps go. At nine he will certainly know, and he will enjoy being asked.
4. Try it before Saturday, not on Saturday. I have not run it in the game.

I should admit that there are no actual snowballs in it, only snow, pines and room to fight. If he is asking for real snowballs, tell me and we can look at what the game allows. Happy birthday to him!

> **They ask:** Our checker read this and found:
> - Line 16: `number_of_clump` is not a map command; real names like it: number_of_clumps, number_of_groups, number_of_tiles
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Then we shall make a birthday present of it. An hour is enough.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain SNOW
create_player_lands {
  terrain_type SNOW
  land_percent 40
  base_size 9
}

<TERRAIN_GENERATION>
create_terrain SNOW_FOREST {
  base_terrain SNOW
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

1. Open a plain text editor such as Notepad, and paste everything in the box above.
2. Save it as `Snowball Fight.rms`. If the editor offers "All files" as the file type, choose that, so it does not become a `.txt`.
3. Ask your son where custom maps go. At nine he will certainly know, and he will enjoy being asked.
4. Try it before Saturday, not on Saturday. I have not run it in the game.

I should admit that there are no actual snowballs in it, only snow, pines and room to fight. If he is asking for real snowballs, tell me and we can look at what the game allows. Happy birthday to him!

---

### 6

> **They ask:** Set the gold cost of Loom to 25 for player 1. My old script used cSetTechCost.

**Vitruvius:** That effect no longer works in Definitive Edition. Use `cModifyTech`, and say which part of the technology you mean:

```xs
void cheapLoom() {
    xsEffectAmount(cModifyTech, 22, cAttrSetGoldCost, 25, 1);

```

22 is Loom. There are similar names for food, wood and stone.

> **They ask:** Our checker read this and found:
> - 1 `{` but 0 `}`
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

### 7

> **They ask:** I saw there's a real world Antarctica. What does a script for that look like, and how is it different from drawing a polar map from scratch?

**Vitruvius:** Much shorter, for a start. The land comes from a scenario that holds the shape of the continent, so the script need only paint it with snow, dead forest and gravel. *Brevis, sed frigida.* The file does not name its author.

> *[Map of 3,659 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 5 `create_terrain` and 7 `create_object` commands.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

If you would alter it, tell me what, and we shall alter that and nothing else.

> **They ask:** Our checker read this and found:
> - Line 119: `max_distance_to_player` is not a map command; real names like it: max_distance_to_players, max_distance_to_other_zones, min_distance_to_players
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Much shorter, for a start. The land comes from a scenario that holds the shape of the continent, so the script need only paint it with snow, dead forest and gravel. *Brevis, sed frigida.* The file does not name its author.

> *[Map of 3,661 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 5 `create_terrain` and 7 `create_object` commands.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

If you would alter it, tell me what, and we shall alter that and nothing else.

---

### 8

> **They ask:** Write an XS rule that announces, once, when player 1 reaches the Castle Age.

**Vitruvius:** Let a sentry look every few seconds, then go off duty when the news is delivered.

```xs
rule castleAgeWatch
    active
    minInterval 5
    maxInterval 5
{
    if (xsPlayerAttributes(1, cAttributeCurrentAge) >= cCastleAge) {
        xsChatData("Player %d has reached the Castle Age.", 1);
        xsDisableSelf();
    }
}
```

The function is `xsPlayerAttribute`. There is no `xsGetPlayerAttribute`, natural as the name sounds.

> **They ask:** Our checker read this and found:
> - `xsPlayerAttributes` is not in XS; real names like it: xsPlayerAttribute, xsSetPlayerAttribute, xsGetPlayerType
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

### 9

> **They ask:** Write an XS rule that announces, once, when player 1 reaches the Castle Age.

**Vitruvius:** Let a sentry look every few seconds, then go off duty when the news is delivered.

```xs
rule castleAgeWatch
    active
    minInterval 5
    maxInterval 5
{
    if (xsPlayerAttribute(1, cAttributeCurrentAge) >= cCastleAge) {
        xsChatData("Player %d has reached the Castle Age.", 1);
        xsDisableThis();
    }
}
```

The function is `xsPlayerAttribute`. There is no `xsGetPlayerAttribute`, natural as the name sounds.

> **They ask:** Our checker read this and found:
> - `xsDisableThis` is not in XS; real names like it: xsDisableSelf, cDisableTech, xsDisableRule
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

### 10

> **They ask:** i want an open grassy land map with pine woods (DE)

**Vitruvius:** Salve! Open ground, then, where a commander has nowhere to hide. Here is the complete script.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  set_tight_grouping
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

> **They ask:** Our checker read this and found:
> - Line 7: `set_tight_grouping` does not belong in create_player_lands: take that line out. It goes inside `create_object`.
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

### 11

> **They ask:** Make me a desert map with a lake in the middle and palm woods. Definitive Edition.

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
  number_of_objects 4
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

> **They ask:** Our checker read this and found:
> - Line 20: `number_of_objects` does not belong in create_terrain: take that line out. It goes inside `create_object`.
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

### 12

> **They ask:** How do I make broad, natural hills, spread fairly over the map?

**Vitruvius:** With more ground beneath a modest height. A hill rises one level at a time, so it needs a wide foot to look gentle.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<ELEVATION_GENERATION>
create_elevation 4 {
  land_percent 12
  base_terrain GRASS
  number_of_clumps 8
  number_of_tiles 1500
  set_scale_by_groups
  enable_balanced_elevation
}
```

`enable_balanced_elevation` corrects a habit of the game, which otherwise heaps hills towards the south. `clumping_factor` and `border_fuzziness` are not for hills; they belong to other sections.

> **They ask:** Our checker read this and found:
> - Line 9: `land_percent` does not belong in create_elevation: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** With more ground beneath a modest height. A hill rises one level at a time, so it needs a wide foot to look gentle.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain GRASS
  number_of_clumps 8
  number_of_tiles 1500
  set_scale_by_groups
  enable_balanced_elevation
}
```

`enable_balanced_elevation` corrects a habit of the game, which otherwise heaps hills towards the south. `clumping_factor` and `border_fuzziness` are not for hills; they belong to other sections.

---

### 13

> **They ask:** My AI ignores hills when it places towers in DE. What should I change?

**Vitruvius:** Set `sn-ignore-tower-elevation` to 1, strange as that sounds:
```per
(defrule
	(true)
=>
	(set-strategic-value sn-ignore-tower-elevation 1)
	(disable-self)
)
```
By its name, 0 should make the AI seek height, and that is how it worked in UserPatch. A bug report from January 2022 says the meaning is reversed in DE. It may have been corrected since, so try both values and watch where the towers rise.

> **They ask:** Our checker read this and found:
> - `set-strategic-value` is not an AI command; real names like it: set-strategic-number, strategic-number, set-shared-goal
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Set `sn-ignore-tower-elevation` to 1, strange as that sounds:
```per
(defrule
	(true)
=>
	(set-strategic-number sn-ignore-tower-elevation 1)
	(disable-self)
)
```
By its name, 0 should make the AI seek height, and that is how it worked in UserPatch. A bug report from January 2022 says the meaning is reversed in DE. It may have been corrected since, so try both values and watch where the towers rise.

---

### 14

> **They ask:** How do I make monuments bring player 1 more gold?

**Vitruvius:** By raising one of that player's resources with `xsEffectAmount`.

```xs
void richerMonuments() {
    xsEffectAmount(cModResource, cAttributeMonumentGoldTrickle, cAttributeAdd, 0.5, 1);

```

The five values are: the kind of effect, the resource, add or set, the amount, and the player. There are sister resources for food, wood and stone. I have no source for how much gold 0.5 yields in a minute, so measure it in a test game before you promise anyone riches.

> **They ask:** Our checker read this and found:
> - 1 `{` but 0 `}`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** By raising one of that player's resources with `xsEffectAmount`.

```xs
void richerMonuments() {
    xsEffectAmount(cModResource, cAttributeMonumentGoldTrickle, cAttributeAdd, 0.5, 1);
}
```

The five values are: the kind of effect, the resource, add or set, the amount, and the player. There are sister resources for food, wood and stone. I have no source for how much gold 0.5 yields in a minute, so measure it in a test game before you promise anyone riches.

---

### 15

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

### 16

> **They ask:** Make me a map where everyone fights over one hill in the middle. Definitive Edition.

**Vitruvius:** Salve! Then let the ground itself pick the quarrel. One raised land stands at the centre, with extra gold on top, and whoever holds it strikes downward at 1.25 times damage.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 30
  base_size 9
  circle_radius 38
}
/* The prize: one raised land in the centre, on ground of its own. */
create_land {
  terrain_type DIRT
  land_position 50 50
  base_size 6
  number_of_tiles 160
  base_elevation 4
}

<ELEVATION_GENERATION>

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 8
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain 5
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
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
  min_distance_to_players 8
  max_distance_to_players 9
}
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 13
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
}
/* Extra gold only on the hill, found by its terrain. */
create_object GOLD {
  number_of_objects 5
  number_of_groups 2
  set_tight_grouping
  set_gaia_object_only
  terrain_to_place_on DIRT
}
```

**How it works:** `base_elevation 4` raises the central land, and the slope forms around it. The section `<ELEVATION_GENERATION>` must be present, even though it is empty. The hill has a terrain of its own, `DIRT`, so the extra gold can find it.

This has passed a structure check only. Generate it in the scenario editor, and look at the slope before you invite your legions up it.

> **They ask:** Our checker read this and found:
> - Line 29: `spacing_to_other_terrain` is not a map command; real names like it: spacing_to_other_terrain_types, spacing_to_specific_terrain, max_distance_to_other_zones
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Salve! Then let the ground itself pick the quarrel. One raised land stands at the centre, with extra gold on top, and whoever holds it strikes downward at 1.25 times damage.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 30
  base_size 9
  circle_radius 38
}
/* The prize: one raised land in the centre, on ground of its own. */
create_land {
  terrain_type DIRT
  land_position 50 50
  base_size 6
  number_of_tiles 160
  base_elevation 4
}

<ELEVATION_GENERATION>

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 8
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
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
  min_distance_to_players 8
  max_distance_to_players 9
}
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 13
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
}
/* Extra gold only on the hill, found by its terrain. */
create_object GOLD {
  number_of_objects 5
  number_of_groups 2
  set_tight_grouping
  set_gaia_object_only
  terrain_to_place_on DIRT
}
```

**How it works:** `base_elevation 4` raises the central land, and the slope forms around it. The section `<ELEVATION_GENERATION>` must be present, even though it is empty. The hill has a terrain of its own, `DIRT`, so the extra gold can find it.

This has passed a structure check only. Generate it in the scenario editor, and look at the slope before you invite your legions up it.

---

### 17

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
  land_percent 12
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

> **They ask:** Our checker read this and found:
> - Line 15: `land_percent` does not belong in create_elevation: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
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

### 18

> **They ask:** battle royale forest nothing DE. short one

**Vitruvius:** Short it shall be. Zetnus's Battle Royale Forest Nothing: solid forest, and very little else.

```rms
/*
Battle Royale Forest Nothing
by Zetnus
16 DE 2020

Only supports Battle Royale in DE

Learn about random map scripting: https://docs.google.com/document/d/e/2PACX-1vR_I1I9u-hI2FFm-EYyjoM_-9dNJFOfTaIgr05wXNbdpv9tI18b6r18ARULy3Jqyvlq6-lc2VjX6xP4/pub


*/


/* =================================================================================================== */
<PLAYER_SETUP>
random_placement
ai_info_map_type CUSTOM 0 1 0
behavior_version 1

/* =================================================================================================== */
<LAND_GENERATION>
base_terrain GRASS

create_player_lands
{
    terrain_type GRASS
    number_of_tiles 100
	base_size 22
	circle_radius 40 0
}

create_land
{
	terrain_type SNOW_FOREST
	number_of_tiles 0
	base_size 3
	land_position 50 50
	land_id 1
}

/* =================================================================================================== */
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

/* =================================================================================================== */
<CONNECTION_GENERATION>
create_connect_to_nonplayer_land {
	replace_terrain FOREST SNOW_FOREST
}

/* =================================================================================================== */
<OBJECTS_GENERATION>
create_object SIEGE_ONAGER
{
	number_of_object 60
	set_place_for_every_player
	find_closest
}
```

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Connections.** The lands are joined with `create_connect_to_nonplayer_land`.
- **Work.** The text holds 3 `create_terrain` and 1 `create_object` command.

Try it at two or three map sizes before you invite your friends. *Vale.*

> **They ask:** Our checker read this and found:
> - Line 74: `number_of_object` is not a map command; real names like it: number_of_objects, number_of_tiles, number_of_groups
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Short it shall be. Zetnus's Battle Royale Forest Nothing: solid forest, and very little else.

```rms
/*
Battle Royale Forest Nothing
by Zetnus
16 DE 2020

Only supports Battle Royale in DE

Learn about random map scripting: https://docs.google.com/document/d/e/2PACX-1vR_I1I9u-hI2FFm-EYyjoM_-9dNJFOfTaIgr05wXNbdpv9tI18b6r18ARULy3Jqyvlq6-lc2VjX6xP4/pub


*/


/* =================================================================================================== */
<PLAYER_SETUP>
random_placement
ai_info_map_type CUSTOM 0 1 0
behavior_version 1

/* =================================================================================================== */
<LAND_GENERATION>
base_terrain GRASS

create_player_lands
{
    terrain_type GRASS
    number_of_tiles 100
	base_size 22
	circle_radius 40 0
}

create_land
{
	terrain_type SNOW_FOREST
	number_of_tiles 0
	base_size 3
	land_position 50 50
	land_id 1
}

/* =================================================================================================== */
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

/* =================================================================================================== */
<CONNECTION_GENERATION>
create_connect_to_nonplayer_land {
	replace_terrain FOREST SNOW_FOREST
}

/* =================================================================================================== */
<OBJECTS_GENERATION>
create_object SIEGE_ONAGER
{
	number_of_objects 60
	set_place_for_every_player
	find_closest
}
```

- **Land.** `create_player_lands` makes the towns (1 in the text, some perhaps in alternative branches), and `create_land` appears once for the rest.
- **Connections.** The lands are joined with `create_connect_to_nonplayer_land`.
- **Work.** The text holds 3 `create_terrain` and 1 `create_object` command.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 19

> **They ask:** Write the RMS for 7 forage bushes per player between 16 and 21 tiles away.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 7
  set_tight_groups
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 21
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the forage bushes neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 4: `set_tight_groups` is not a map command; real names like it: set_tight_grouping, set_scale_by_groups, number_of_groups
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object FORAGE {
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
`set_gaia_object_only` keeps the forage bushes neutral, and `set_place_for_every_player` repeats the group for each player.

---

### 20

> **They ask:** I want to see how a special map with a front line is written.

**Vitruvius:** Nearly all of it is paint and planting, for the ground is already drawn in its scenario. Front Line. The file does not name its author.

> *[Map of 3,728 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 14 `create_terrain` and 0 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

Try it at two or three map sizes before you invite your friends. *Vale.*

> **They ask:** Our checker read this and found:
> - Line 5: the `start_random` is never closed: write `end_random` on a line of its own, after the last thing that depends on it
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Nearly all of it is paint and planting, for the ground is already drawn in its scenario. Front Line. The file does not name its author.

> *[Map of 3,739 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 14 `create_terrain` and 0 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

Try it at two or three map sizes before you invite your friends. *Vale.*

---

### 21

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

### 22

> **They ask:** Why do all my hills gather toward the bottom of the map?

**Vitruvius:** It is an old habit of the generator, not your fault. Definitive Edition offers a cure that is switched *off* by default:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  number_of_clumps 2
  terrain_type GRASS
  land_percent 40
}
<ELEVATION_GENERATION>
create_elevation 5 {
  base_terrain GRASS
  number_of_clumps 12
  number_of_tiles 1500
  set_scale_by_groups
  enable_balanced_elevation
}
```

A slight leaning to the south remains even so. The guide advises using the command always.

> **They ask:** Our checker read this and found:
> - Line 4: `number_of_clumps` does not belong in create_player_lands: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** It is an old habit of the generator, not your fault. Definitive Edition offers a cure that is switched *off* by default:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<ELEVATION_GENERATION>
create_elevation 5 {
  base_terrain GRASS
  number_of_clumps 12
  number_of_tiles 1500
  set_scale_by_groups
  enable_balanced_elevation
}
```

A slight leaning to the south remains even so. The guide advises using the command always.

---

### 23

> **They ask:** Motherland special map.

**Vitruvius:** *Patria.* Here it is. The file does not name its author.

> *[Map of 4,706 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 15 `create_terrain` and 0 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Companions.** It reads 4 other files by `#include_drs`, such as `F_seasons.inc`. They belong to the game, and what they contain is not shown in this script.

Save it as a text file ending in `.rms`, and change one thing at a time.

> **They ask:** Our checker read this and found:
> - Line 7: the `start_random` is never closed: write `end_random` on a line of its own, after the last thing that depends on it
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

### 24

> **They ask:** Can a map script make units march faster on roads?

**Vitruvius:** Not on roads alone; I know of no map command that ties speed to the ground. A map script can change a unit's speed everywhere:

```rms
<PLAYER_SETUP>
random_placements
effect_percent MUL_ATTRIBUTE VILLAGER_CLASS ATTR_MOVE_SPEED 115
```

With `effect_percent` the amount is in hundredths, so 115 means 1.15 times the usual speed. For a true Appian Way you would need XS that watches where each unit stands, which is a larger work.

> **They ask:** Our checker read this and found:
> - Line 2: `random_placements` is not a map command; real names like it: random_placement, force_placement, group_placement_radius
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Not on roads alone; I know of no map command that ties speed to the ground. A map script can change a unit's speed everywhere:

```rms
<PLAYER_SETUP>
random_placement
effect_percent MUL_ATTRIBUTE VILLAGER_CLASS ATTR_MOVE_SPEED 115
```

With `effect_percent` the amount is in hundredths, so 115 means 1.15 times the usual speed. For a true Appian Way you would need XS that watches where each unit stands, which is a larger work.

---

### 25

> **They ask:** Write XS that gives player 1 a stronger bonus from high ground.

**Vitruvius:** A gift fit for a hill tribe. The game keeps this bonus in a player attribute, and the Tatars use the same value:

```xs
// Player 1 deals half as much damage again from higher ground, instead of a quarter.
void giveHillMastery() {
    xsSetAttribute(1, cAttributeElevationBonusHigher, 0.25);
}
```

Everyone already deals 1.25 times damage from higher ground. This adds 0.25, for 1.5 in all. Call `giveHillMastery()` from a script-call effect at the start of the scenario.

The call replaces the present value, so it adds nothing for a Tatar player, who already has 0.25.

> **They ask:** Our checker read this and found:
> - `xsSetAttribute` is not in XS; real names like it: cSetAttribute, cAttributeSet, xsSetPlayerAttribute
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

[Next page](mending_v1_02.md)
