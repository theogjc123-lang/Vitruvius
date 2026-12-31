# A first attempt with a fault, and the mended answer, page 5 of 8

### 100

> **They ask:** I set `terrain_cost WATER 25` and no bridge appears. Is 25 above some limit?

**Vitruvius:** No, 25 is allowed; the guide gives a limit above four billion. A high cost makes a path take the long way round, but does not forbid it. Only **0**, or less, forbids it altogether.

The usual culprit is that the path exists but changes nothing, because the sea beneath it was never named. Name every kind of water on your map:

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  set_tight_grouping
  terrain_type GRASS
  land_percent 40
  base_size 9
  other_zone_avoidance_distance 10
}
<CONNECTION_GENERATION>
create_connect_all_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 5
  terrain_size WATER 2 0
}
```

To see where the paths run, use `default_terrain_replacement ROAD` for one test. It paints them all, and you will know at once whether the fault lies in the road or in the paving.

> **They ask:** Our checker read this and found:
> - Line 4: `set_tight_grouping` does not belong in create_player_lands: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** No, 25 is allowed; the guide gives a limit above four billion. A high cost makes a path take the long way round, but does not forbid it. Only **0**, or less, forbids it altogether.

The usual culprit is that the path exists but changes nothing, because the sea beneath it was never named. Name every kind of water on your map:

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
  other_zone_avoidance_distance 10
}
<CONNECTION_GENERATION>
create_connect_all_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 5
  terrain_size WATER 2 0
}
```

To see where the paths run, use `default_terrain_replacement ROAD` for one test. It paints them all, and you will know at once whether the fault lies in the road or in the paving.

---

### 101

> **They ask:** japan real map pls

**Vitruvius:** Bamboo, pine, and sea on every side. The Real World map of Japan. The file does not name its author.

> *[Map of 4,435 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 5 `create_terrain` and 7 `create_object` commands.
- **Game modes.** It has branches of its own for Battle Royale.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

> **They ask:** Our checker read this and found:
> - Line 139: the `if` is never closed: write `endif` on a line of its own, after the last thing that depends on it
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Bamboo, pine, and sea on every side. The Real World map of Japan. The file does not name its author.

> *[Map of 4,441 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 5 `create_terrain` and 7 `create_object` commands.
- **Game modes.** It has branches of its own for Battle Royale.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 102

> **They ask:** Me and some friends want to play a desert coastal map with one shared continent, sea around it and palm woods, with hills. We're on DE. Could you write it?

**Vitruvius:** One continent, ringed by sea and roughened by hills. Here is the complete script. All lands share zone 1, so they may join, and the borders leave sea at the edges.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  number_of_clumps 2
  terrain_type DESERT
  land_percent 65
  base_size 9
  zone 1
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Festina lente*: make haste slowly.

> **They ask:** Our checker read this and found:
> - Line 7: `number_of_clumps` does not belong in create_player_lands: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** One continent, ringed by sea and roughened by hills. Here is the complete script. All lands share zone 1, so they may join, and the borders leave sea at the edges.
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Festina lente*: make haste slowly.

---

### 103

> **They ask:** How do I make monuments bring player 1 more gold?

**Vitruvius:** By raising one of that player's resources with `xsEffectAmount`.

```xs
void richerMonuments() {
    xsEffect(cModResource, cAttributeMonumentGoldTrickle, cAttributeAdd, 0.5, 1);
}
```

The five values are: the kind of effect, the resource, add or set, the amount, and the player. There are sister resources for food, wood and stone. I have no source for how much gold 0.5 yields in a minute, so measure it in a test game before you promise anyone riches.

> **They ask:** Our checker read this and found:
> - `xsEffect` is not in XS; real names like it: xsEffectAmount, cAttrSetEffect, cSelectionEffect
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

### 104

> **They ask:** Write the RMS for 4 forage bushes per player between 16 and 21 tiles away.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_object 4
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

> **They ask:** Our checker read this and found:
> - Line 3: `number_of_object` is not a map command; real names like it: number_of_objects, number_of_tiles, number_of_groups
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

### 105

> **They ask:** be honest. is this good
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   land_percent 60
>   number_of_clumps 3
> }
> ```

**Vitruvius:** Honestly? It is sound in grammar and harsh to live in. Three things:

1. **Sixty percent forest in three patches** buries most of the map. That can be a style, but then it should be chosen, not stumbled into.
2. **Nothing keeps the trees off the towns.** You want `set_avoid_player_start_areas`.
3. **I see no gold or stone.** Perhaps they are in a part you did not paste.

A gentler version, with the mines:

```rms
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 15
  number_of_clumps 14
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object GOLD {
  number_of_object 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
}
create_object STONE {
  number_of_object 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
}
```

What you did well: the block is complete, and the forest is correctly told which ground to grow on. That is more than most first attempts manage.

> **They ask:** Our checker read this and found:
> - Line 13: `number_of_object` is not a map command; real names like it: number_of_objects, number_of_tiles, number_of_groups
> - Line 21: `number_of_object` is not a map command; real names like it: number_of_objects, number_of_tiles, number_of_groups
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Honestly? It is sound in grammar and harsh to live in. Three things:

1. **Sixty percent forest in three patches** buries most of the map. That can be a style, but then it should be chosen, not stumbled into.
2. **Nothing keeps the trees off the towns.** You want `set_avoid_player_start_areas`.
3. **I see no gold or stone.** Perhaps they are in a part you did not paste.

A gentler version, with the mines:

```rms
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 15
  number_of_clumps 14
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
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
```

What you did well: the block is complete, and the forest is correctly told which ground to grow on. That is more than most first attempts manage.

---

### 106

> **They ask:** Make me a grassy team islands map with pine woods, plus hills. Definitive Edition.

**Vitruvius:** Allies on common soil, with hills behind them and the sea before. Here is the complete script. `set_zone_by_team` lets allied lands join, while other teams stay 10 tiles away.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 60
  base_size 9
  set_zone_by_team
  other_zone_avoidance_distance 10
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
  spacing_to_other_terrain 4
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
> - Line 29: `spacing_to_other_terrain` is not a map command; real names like it: spacing_to_other_terrain_types, spacing_to_specific_terrain, max_distance_to_other_zones
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Allies on common soil, with hills behind them and the sea before. Here is the complete script. `set_zone_by_team` lets allied lands join, while other teams stay 10 tiles away.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 60
  base_size 9
  set_zone_by_team
  other_zone_avoidance_distance 10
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

### 107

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

### 108

> **They ask:** How do I put gold on one particular island and nowhere else?

**Vitruvius:** Give the island a number, and send the gold to that number.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 30
}
create_land {
  terrain_type GRASS
  land_position 50 50
  base_size 5
  number_of_tiles 150
  land_id 25
}
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_clumps 4
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 25
}
```

If two lands bear the same number, each receives its own gold.

> **They ask:** Our checker read this and found:
> - Line 16: `number_of_clumps` does not belong in create_object: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Give the island a number, and send the gold to that number.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 30
}
create_land {
  terrain_type GRASS
  land_position 50 50
  base_size 5
  number_of_tiles 150
  land_id 25
}
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 25
}
```

If two lands bear the same number, each receives its own gold.

---

### 109

> **They ask:** make me something cool

**Vitruvius:** The noblest and least helpful of commissions! Then I shall choose, and you shall object.

My proposal: a snowy map, close-fought, with dark woods between the towns.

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
  number_of_object 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 12
}
create_object GOLD {
  number_of_object 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
}
create_object STONE {
  number_of_object 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
}
create_object SHEEP {
  number_of_object 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

If that is not your kind of cool, answer one question: when you picture the best moment of a game on this map, what is happening? A fleet landing, a gate breaking, a race for one hill? Tell me that and I will build the ground for it.

> **They ask:** Our checker read this and found:
> - Line 38: `number_of_object` is not a map command; real names like it: number_of_objects, number_of_tiles, number_of_groups
> - Line 46: `number_of_object` is not a map command; real names like it: number_of_objects, number_of_tiles, number_of_groups
> - Line 54: `number_of_object` is not a map command; real names like it: number_of_objects, number_of_tiles, number_of_groups
> - Line 62: `number_of_object` is not a map command; real names like it: number_of_objects, number_of_tiles, number_of_groups
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** The noblest and least helpful of commissions! Then I shall choose, and you shall object.

My proposal: a snowy map, close-fought, with dark woods between the towns.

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

If that is not your kind of cool, answer one question: when you picture the best moment of a game on this map, what is happening? A fleet landing, a gate breaking, a race for one hill? Tell me that and I will build the ground for it.

---

### 110

> **They ask:** Hello! Would you write a desert team islands map with palm woods, for Definitive Edition? Thank you!

**Vitruvius:** Allies on common soil, with the sea as their wall. Here is the complete script. `set_zone_by_team` lets allied lands join, while other teams stay 10 tiles away.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DESERT
  land_percent 60
  base_size 9
  set_zone_by_team
  other_zone_avoidance_distance 10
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
> - Line 26: `base_size` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Allies on common soil, with the sea as their wall. Here is the complete script. `set_zone_by_team` lets allied lands join, while other teams stay 10 tiles away.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DESERT
  land_percent 60
  base_size 9
  set_zone_by_team
  other_zone_avoidance_distance 10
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

### 111

> **They ask:** Show me how to change a strategic number in an AI, and how to test one later.

**Vitruvius:** `set-strategic-number` writes it and `strategic-number` asks about it. Use only numbers that exist; a name that merely sounds right will stop the file from loading.

```per
(defrule
	(current-age >= castle-age)
=>
	(set-strategic-value sn-minimum-attack-group-size 8)
	(disable-self)
)

(defrule
	(strategic-number sn-minimum-attack-group-size >= 8)
=>
	(chat-to-allies "We attack only in strength now.")
	(disable-self)
)
```

> **They ask:** Our checker read this and found:
> - `set-strategic-value` is not an AI command; real names like it: set-strategic-number, strategic-number, set-shared-goal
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

### 112

> **They ask:** hello sir i am from brazil, my english is not good, i want map with snow for play with my brothers

**Vitruvius:** Hello, and welcome! Your English is clear. Here is a snow map for you and your brothers:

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
  set_gaia_objects_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 12
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_objects_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_objects_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_objects_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

1. Copy the text.
2. Save it in a file. The name must end in `.rms`, for example `snow.rms`.
3. Generate the map in the scenario editor before you play.

I have not tested it in the game. If something is wrong, tell me what you see. You may write to me in Portuguese if that is easier.

> **They ask:** Our checker read this and found:
> - Line 40: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
> - Line 48: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
> - Line 56: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
> - Line 64: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Hello, and welcome! Your English is clear. Here is a snow map for you and your brothers:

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

1. Copy the text.
2. Save it in a file. The name must end in `.rms`, for example `snow.rms`.
3. Generate the map in the scenario editor before you play.

I have not tested it in the game. If something is wrong, tell me what you see. You may write to me in Portuguese if that is easier.

---

### 113

> **They ask:** Write the RMS for 5 stone mines per player between 16 and 21 tiles away.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_player 16
  max_distance_to_players 21
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the stone mines neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 7: `min_distance_to_player` is not a map command; real names like it: min_distance_to_players, min_distance_to_map_edge, max_distance_to_players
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

### 114

> **They ask:** how do i maek the forrest thiker

**Vitruvius:** Give the forest more ground and fewer patches, so that each wood grows deep:

```rms
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrains GRASS
  land_percent 20
  number_of_clumps 5
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas 12
}
```

- `land_percent` is how much forest there is in all. Raise it for more.
- `number_of_clumps` is how many woods share it. Lower it for thicker ones.

> **They ask:** Our checker read this and found:
> - Line 3: `base_terrains` is not a map command; real names like it: base_terrain, base_layer, base_elevation
> - Line 3: `GRASS` is not a map command
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Give the forest more ground and fewer patches, so that each wood grows deep:

```rms
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 20
  number_of_clumps 5
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas 12
}
```

- `land_percent` is how much forest there is in all. Raise it for more.
- `number_of_clumps` is how many woods share it. Lower it for thicker ones.

---

### 115

> **They ask:** Why does this AI rule fail?
> (defrule
> (can-build house)
> (build house))

**Vitruvius:** Nothing separates the question from the command. The arrow `=>` does that work, like the threshold between forecourt and house.

```per
(defrule
	(can-build house)
	(build house)
)
```

> **They ask:** Our checker read this and found:
> - a rule has no `=>` between its conditions and its actions
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Nothing separates the question from the command. The arrow `=>` does that work, like the threshold between forecourt and house.

```per
(defrule
	(can-build house)
=>
	(build house)
)
```

---

### 116

> **They ask:** My XS uses `while (gold is below 100) { }` to wait for player 1 to become rich, and the game freezes. How should I wait?

**Vitruvius:** A `while` loop does not wait; it stands in the doorway and nobody can pass. The game must finish your loop before time moves on, and the gold cannot change until it does.

Use a rule, which looks, leaves, and returns:

```xs
rule treasuryWatch
    active
    minInterval 2
    maxInterval 2
{
    if (xsPlayerAttribute(1, cAttributeGold) >= 100) {
        xsChat("The treasury of player %d is ready.", 1);
        xsDisableSelf();
    }
}
```

> **They ask:** Our checker read this and found:
> - `xsChat` is not in XS; real names like it: xsChatData, xsGetTechState, xsCreateUnit
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A `while` loop does not wait; it stands in the doorway and nobody can pass. The game must finish your loop before time moves on, and the gold cannot change until it does.

Use a rule, which looks, leaves, and returns:

```xs
rule treasuryWatch
    active
    minInterval 2
    maxInterval 2
{
    if (xsPlayerAttribute(1, cAttributeGold) >= 100) {
        xsChatData("The treasury of player %d is ready.", 1);
        xsDisableSelf();
    }
}
```

---

### 117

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
  number_of_clumps 4
  number_of_objects 20
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 10
}
```

To scale by the number of players instead, use `set_scaling_to_player_number`. Choose one; they do not work together.

> **They ask:** Our checker read this and found:
> - Line 9: `number_of_clumps` does not belong in create_object: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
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

### 118

> **They ask:** What is the difference between `terrain_mask 1` and `terrain_mask 2`? Is one lighter and the other heavier?

**Vitruvius:** They do look different, but the great difference is which soil rules.

- `terrain_mask 1` lays the new terrain **over** the old. It looks blended, yet still *behaves* like the old one.
- `terrain_mask 2` lays the new terrain **under** the old, and the ground now behaves like the new one.

So a forest painted over grass with mask 1 is only a leafy floor, without trees. With mask 2 it is a forest indeed.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_players_lands {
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

> **They ask:** Our checker read this and found:
> - Line 3: `create_players_lands` is not a map command; real names like it: create_player_lands, create_connect_all_players_land, create_connect_teams_lands
> - Line 4: `terrain_type` does not belong in base_terrain: take that line out. It goes inside `create_player_lands` or `create_land`.
> - Line 5: `land_percent` does not belong in base_terrain: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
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

### 119

> **They ask:** Me and some friends want to play a dry islands map, one island per player, with oak woods. We're on DE. Could you write it?

**Vitruvius:** To each player an island, and to the bold a fleet. Here is the complete script. Each player land has its own zone by default, so `other_zone_avoidance_distance 9` keeps the islands apart.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  set_tight_grouping
  terrain_type DIRT
  land_percent 50
  base_size 9
  other_zone_avoidance_distance 9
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
This has passed a structure check only. Generate it in the scenario editor before relying on it.

> **They ask:** Our checker read this and found:
> - Line 7: `set_tight_grouping` does not belong in create_player_lands: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** To each player an island, and to the bold a fleet. Here is the complete script. Each player land has its own zone by default, so `other_zone_avoidance_distance 9` keeps the islands apart.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type DIRT
  land_percent 50
  base_size 9
  other_zone_avoidance_distance 9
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
This has passed a structure check only. Generate it in the scenario editor before relying on it.

---

### 120

> **They ask:** How do I give a player 500 gold and 500 wood in XS?

**Vitruvius:** Read what they have, add the gift, and write it back.

```xs
void giveResources(int player = 1) {
    xsSetAttribute(player, cAttributeGold, xsPlayerAttribute(player, cAttributeGold) + 500);
    xsSetAttribute(player, cAttributeWood, xsPlayerAttribute(player, cAttributeWood) + 500);
}
```

Setting 500 without first reading would be a poor gift to anyone who already had 800.

> **They ask:** Our checker read this and found:
> - `xsSetAttribute` is not in XS; real names like it: cSetAttribute, cAttributeSet, xsSetPlayerAttribute
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Read what they have, add the gift, and write it back.

```xs
void giveResources(int player = 1) {
    xsSetPlayerAttribute(player, cAttributeGold, xsPlayerAttribute(player, cAttributeGold) + 500);
    xsSetPlayerAttribute(player, cAttributeWood, xsPlayerAttribute(player, cAttributeWood) + 500);
}
```

Setting 500 without first reading would be a poor gift to anyone who already had 800.

---

### 121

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
    xsChatData("Minutes since the start: %d", minutesPassed);

```

There is no need for a rule that wakes every second and counts to sixty.

> **They ask:** Our checker read this and found:
> - 1 `{` but 0 `}`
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

### 122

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
	(game-time greater-or-equal 120)
=>
	(set-strategic-number sn-minimum-town-size 10)
	(set-strategic-number sn-maximum-town-size 10)
	(disable-self)
)

(defrule
	(game-time greater-or-equal 300)
	(unit-type-count-total spearman-line < 16)
	(can-make spearman-line)
=>
	(train spearman-line)
)

(defrule
	(game-time greater-or-equal 300)
	(unit-type-count-total archer-line < 8)
	(can-make archer-line)
=>
	(train archer-line)
)

(defrule
	(game-time greater-or-equal 300)
	(unit-type-count-total knight-line < 6)
	(can-make knight-line)
=>
	(train knight-line)
)
```

- **Size.** 6 rules.
- **What it trains.** `archer-line`, `knight-line` and `spearman-line`.

It gathers nothing, so the city needs resources in store or a tribute from your triggers. When the coffers are empty the replacements stop, which may be just the drama you want.

> **They ask:** Our checker read this and found:
> - `can-make` is not an AI command; real names like it: can-train, can-spy, up-can-train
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

[Next page](mending_v1_06.md)
