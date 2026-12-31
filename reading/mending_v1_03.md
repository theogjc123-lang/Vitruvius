# A first attempt with a fault, and the mended answer, page 3 of 8

### 55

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

### 56

> **They ask:** Make me a dry map with a lake in the middle and oak woods. Definitive Edition.

**Vitruvius:** A lake at the heart of the map: every road must bend around it. Here is the complete script. The lake is a non-player land placed at 50 50, the centre of the map.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain DIRT
create_player_lands {
  terrain_type DIRT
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
create_terrain FOREST {
  base_terrain DIRT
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
> - Line 24: `spacing_to_other_terrain` is not a map command; real names like it: spacing_to_other_terrain_types, spacing_to_specific_terrain, max_distance_to_other_zones
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A lake at the heart of the map: every road must bend around it. Here is the complete script. The lake is a non-player land placed at 50 50, the centre of the map.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain DIRT
create_player_lands {
  terrain_type DIRT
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

### 57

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
  base_size 9
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
}
```

> **They ask:** Our checker read this and found:
> - Line 10: `base_size` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land`.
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

### 58

> **They ask:** madagascar?

**Vitruvius:** An island that keeps its own counsel, and its own animals. Madagascar, complete. The file does not name its author.

> *[Map of 5,043 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 12 `create_terrain` and 6 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Empire Wars.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

I have shortened nothing. *Vale.*

> **They ask:** Our checker read this and found:
> - Line 185: `min_distance_to_player` is not a map command; real names like it: min_distance_to_players, min_distance_to_map_edge, max_distance_to_players
> - Line 199: `min_distance_to_player` is not a map command; real names like it: min_distance_to_players, min_distance_to_map_edge, max_distance_to_players
> - Line 210: `min_distance_to_player` is not a map command; real names like it: min_distance_to_players, min_distance_to_map_edge, max_distance_to_players
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** An island that keeps its own counsel, and its own animals. Madagascar, complete. The file does not name its author.

> *[Map of 5,046 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 12 `create_terrain` and 6 `create_object` commands.
- **Chance.** `start_random` is used once, so some choices differ from one game to the next.
- **Game modes.** It has branches of its own for Empire Wars.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

I have shortened nothing. *Vale.*

---

### 59

> **They ask:** I want a one-against-one map where neither player can blame the gold. How close can a random map come?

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
  base_size 9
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
> - Line 9: `base_size` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land`.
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

### 60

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

### 61

> **They ask:** I want a one-against-one map where neither player can blame the gold. How close can a random map come?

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
  set_gaia_objects_only
  set_place_for_every_player
  set_circular_placement
  min_distance_to_players 12
  max_distance_to_players 12
}
```

`set_circular_placement` measures a true circle; without it the distance is a square, and gold in a corner lies farther away. The direction is still left to chance: one player may find gold behind the town, the other in front. If you want every stone mirrored, place each piece at a fixed `land_position`.

> **They ask:** Our checker read this and found:
> - Line 15: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
> - GOLD is placed for every player without `set_gaia_object_only`: add that line, as real maps do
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

### 62

> **They ask:** Mountains between the Black Sea and the Caspian. Can you do that one?

**Vitruvius:** Where Prometheus was chained, and one sees why he complained of the view. The Caucasus. The file does not name its author.

> *[Map of 4,345 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 12 `create_terrain` and 6 `create_object` commands.
- **Game modes.** It has branches of its own for Battle Royale.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

> **They ask:** Our checker read this and found:
> - Line 199: the `if` is never closed: write `endif` on a line of its own, after the last thing that depends on it
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Where Prometheus was chained, and one sees why he complained of the view. The Caucasus. The file does not name its author.

> *[Map of 4,351 characters, whole in the lesson itself.]*

- **It needs a partner.** There are no land commands here. A script of this kind takes its land from a scenario (`.scx`) kept beside it. The script alone will not give you the shape.
- **Work.** The text holds 12 `create_terrain` and 6 `create_object` commands.
- **Game modes.** It has branches of its own for Battle Royale.
- **Companions.** It reads 2 other files by `#include_drs`, such as `F_WaterMasking.inc`. They belong to the game, and what they contain is not shown in this script.

I have not run it myself, so generate it a few times on the size you mean to play. *Vale.*

---

### 63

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
  number_of_clump 10
  set_scale_by_groups
  enable_balanced_elevation
}

<TERRAIN_GENERATION>
create_terrain PINE_FOREST {
  base_terrain GRASS
  land_percent 10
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
> - Line 18: `number_of_clump` is not a map command; real names like it: number_of_clumps, number_of_groups, number_of_tiles
> - Line 27: `number_of_clump` is not a map command; real names like it: number_of_clumps, number_of_groups, number_of_tiles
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

### 64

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

```

- **Size.** 6 rules.
- **What it trains.** `archer-line`, `knight-line` and `spearman-line`.

It gathers nothing, so the city needs resources in store or a tribute from your triggers. When the coffers are empty the replacements stop, which may be just the drama you want.

> **They ask:** Our checker read this and found:
> - 50 opening brackets but 49 closing ones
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

### 65

> **They ask:** is there a way for the AI to notice when a player types a taunt number in chat and then trigger something in my scenario?? like a secret password

**Vitruvius:** There is, and it makes a splendid password. This little AI, made with AIBuilder and used in the fifth Jadwiga scenario, keeps its player standing still. After event 42 it forgets any earlier shout of taunt 14 from player 1 and begins to listen. When player 1 next types 14, it sends signal 42, and your trigger picks that up with the AI Signal condition.

```per
;Generate with AIBuilder
;Ai that's always immobile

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
	(set-goal 1 0)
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
	(disable-self)
)

(defrule
	(true)
	(difficulty == easy)
	=>
	(set-signal 1)
	(disable-self)
)

(defrule
	(true)
	(difficulty == moderate)
	=>
	(set-signal 2)
	(disable-self)
)

(defrule
	(true)
	(difficulty == hard)
	=>
	(set-signal 3)
	(disable-self)
)

(defrule
	(event-detected trigger 42)
=>
	(acknowledge-taunt 1 14)
	(set-goal 1 1)
	(disable-self)
)

(defrule
	(goal-is 1 1)
	(taunt-detected 1 14)
=>
	(set-signal 42)
)
```

- **Size.** 7 rules.
- **What your scenario must send.** It listens for event 42, sent by an **AI Script Goal** effect carrying that number.
- **What it tells your scenario.** It sends signals 1, 2, 3 and 42, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.
- **Players named by number.** 1. Change this to fit the seats in your own scenario.

Change both 14s to choose another password. The clearing step matters: without `acknowledge-taunt`, a 14 typed ten minutes earlier would open the door at once.

> **They ask:** Our checker read this and found:
> - `goal-is` is not an AI command; real names like it: goal, set-goal, shared-goal
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** There is, and it makes a splendid password. This little AI, made with AIBuilder and used in the fifth Jadwiga scenario, keeps its player standing still. After event 42 it forgets any earlier shout of taunt 14 from player 1 and begins to listen. When player 1 next types 14, it sends signal 42, and your trigger picks that up with the AI Signal condition.

```per
;Generate with AIBuilder
;Ai that's always immobile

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
	(set-goal 1 0)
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
	(disable-self)
)

(defrule
	(true)
	(difficulty == easy)
	=>
	(set-signal 1)
	(disable-self)
)

(defrule
	(true)
	(difficulty == moderate)
	=>
	(set-signal 2)
	(disable-self)
)

(defrule
	(true)
	(difficulty == hard)
	=>
	(set-signal 3)
	(disable-self)
)

(defrule
	(event-detected trigger 42)
=>
	(acknowledge-taunt 1 14)
	(set-goal 1 1)
	(disable-self)
)

(defrule
	(goal 1 1)
	(taunt-detected 1 14)
=>
	(set-signal 42)
)
```

- **Size.** 7 rules.
- **What your scenario must send.** It listens for event 42, sent by an **AI Script Goal** effect carrying that number.
- **What it tells your scenario.** It sends signals 1, 2, 3 and 42, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.
- **Players named by number.** 1. Change this to fit the seats in your own scenario.

Change both 14s to choose another password. The clearing step matters: without `acknowledge-taunt`, a 14 typed ten minutes earlier would open the door at once.

---

### 66

> **They ask:** Should I use `group_variance` to make the players' starting gold look more natural?

**Vitruvius:** Not for starting gold. Each group is varied separately, so one player might receive eight pieces and another six. Nature may be unjust; a fair map may not.

Use it for the neutral treasures in the wild:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object DEER {
  base_size 9
  number_of_objects 4
  group_variance 2
  number_of_groups 8
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 25
}
```

At least one object is always placed, however low the dice fall.

> **They ask:** Our checker read this and found:
> - Line 9: `base_size` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Not for starting gold. Each group is varied separately, so one player might receive eight pieces and another six. Nature may be unjust; a fair map may not.

Use it for the neutral treasures in the wild:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object DEER {
  number_of_objects 4
  group_variance 2
  number_of_groups 8
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 25
}
```

At least one object is always placed, however low the dice fall.

---

### 67

> **They ask:** Give every player a group of 7 forage bushes, 10 to 15 tiles from the town center.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_object 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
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
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```
`set_gaia_object_only` keeps the forage bushes neutral, and `set_place_for_every_player` repeats the group for each player.

---

### 68

> **They ask:** On an island map, how do I join only the lands of allies with shallows?

**Vitruvius:** Use `create_connect_teams_lands`. It joins members of one team and nobody else.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percentage 40
  base_size 9
  other_zone_avoidance_distance 10
}
<CONNECTION_GENERATION>
create_connect_teams_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_size WATER 2 1
}
```

A causeway may still wander through enemy land if that is the cheaper way. In the scenario editor every player is on a team of their own, so you will see no causeway there until you set alliances in the diplomacy tab.

> **They ask:** Our checker read this and found:
> - Line 5: `land_percentage` is not a map command; real names like it: land_percent, land_position, land_conformity
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Use `create_connect_teams_lands`. It joins members of one team and nobody else.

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
create_connect_teams_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_size WATER 2 1
}
```

A causeway may still wander through enemy land if that is the cheaper way. In the scenario editor every player is on a team of their own, so you will see no causeway there until you set alliances in the diplomacy tab.

---

### 69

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
  set_scale_by_group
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

> **They ask:** Our checker read this and found:
> - Line 17: `set_scale_by_group` is not a map command; real names like it: set_scale_by_groups, set_scale_by_size, create_object_group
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

### 70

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

### 71

> **They ask:** My AI rule has `(can-train villager)` as its test and `(villager)` as its action. Nothing is trained. Why?

**Vitruvius:** You have named the man but given him no order. After the arrow, every line must be a command.

```per
(defrule
	(can-train villager)
	(train villager)
)
```

`can-train` already checks the cost, so a separate test for food is not needed.

> **They ask:** Our checker read this and found:
> - a rule has no `=>` between its conditions and its actions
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

### 72

> **They ask:** In AI rules, must I write `greater-than` instead of `>`?

**Vitruvius:** Either will do. The parameter tables give both the words and the symbols, and the symbols are what most real scripts use: `<`, `<=`, `>`, `>=`, `==` and `!=`.

```per
(defrule
	(food-amount > 500)
	(can-train villager)
=>
	(do-train villager)
)
```

If a rule with a symbol fails, look elsewhere for the fault, beginning with the brackets.

> **They ask:** Our checker read this and found:
> - `do-train` is not an AI command; real names like it: train, up-train, can-train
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

### 73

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

### 74

> **They ask:** can u make a grassy coastal map with one shared continent, sea around it and pine woods? for DE

**Vitruvius:** One continent with the sea all around, much as we Romans liked to picture the world. Here is the complete script. All lands share zone 1, so they may join, and the borders leave sea at the edges.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  set_tight_grouping
  terrain_type GRASS
  land_percent 65
  base_size 9
  zone 1
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Festina lente*: make haste slowly.

> **They ask:** Our checker read this and found:
> - Line 7: `set_tight_grouping` does not belong in create_player_lands: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** One continent with the sea all around, much as we Romans liked to picture the world. Here is the complete script. All lands share zone 1, so they may join, and the borders leave sea at the edges.
```
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 65
  base_size 9
  zone 1
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Festina lente*: make haste slowly.

---

### 75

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

### 76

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
  land_percent 10
  number_of_objects 20
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 10
}
```

To scale by the number of players instead, use `set_scaling_to_player_number`. Choose one; they do not work together.

> **They ask:** Our checker read this and found:
> - Line 9: `land_percent` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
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

[Next page](mending_v1_04.md)
