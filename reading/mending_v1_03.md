# A first attempt with a fault, and the mended answer, page 3 of 8

### 48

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

### 49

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
  number_of_objects 4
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

> **They ask:** Our checker read this and found:
> - Line 15: `number_of_objects` does not belong in create_terrain: take that line out. It goes inside `create_object`.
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

### 50

> **They ask:** no talking. just the code. small grass map

**Vitruvius:** ```rms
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

> **They ask:** Our checker read this and found:
> - Line 38: `number_of_object` is not a map command; real names like it: number_of_objects, number_of_tiles, number_of_groups
> - Line 46: `number_of_object` is not a map command; real names like it: number_of_objects, number_of_tiles, number_of_groups
> - Line 54: `number_of_object` is not a map command; real names like it: number_of_objects, number_of_tiles, number_of_groups
> - Line 62: `number_of_object` is not a map command; real names like it: number_of_objects, number_of_tiles, number_of_groups
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```rms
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

---

### 51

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

### 52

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

### 53

> **They ask:** need 5 forage bushes for each player, like 10-15 tiles from their tc

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_clumps 4
  number_of_objects 5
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
> - Line 3: `number_of_clumps` does not belong in create_object: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 5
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

### 54

> **They ask:** Can I make a forest that looks dense but lets soldiers walk through, by setting its spacing to 0?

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
  set_gaia_objects_only
  min_distance_to_players 12
}
```

Soldiers pass between the trees, not through them. It is an open wood rather than a ghostly one. I have not seen it in the game, so look before you publish.

> **They ask:** Our checker read this and found:
> - Line 18: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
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

### 55

> **They ask:** My forests look right on a small map, but on the largest they become a few enormous blots. Why?

**Vitruvius:** `land_percent` already grows with the map, but `number_of_clumps` does not. The same twenty clumps must share far more forest, so each becomes a monster. Let the number of clumps grow too:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  number_of_clumps 2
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

> **They ask:** Our checker read this and found:
> - Line 4: `number_of_clumps` does not belong in create_player_lands: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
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

### 56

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
This has passed a structure check only. Generate it in the scenario editor before relying on it.

> **They ask:** Our checker read this and found:
> - Line 52: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
> - Line 62: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
> - Line 72: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
> - Line 82: `set_gaia_objects_only` is not a map command; real names like it: set_gaia_object_only, set_gaia_civilization, set_gaia_unconvertible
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

### 57

> **They ask:** i want a dry islands map, one island per player, with oak woods with hills too (DE)

**Vitruvius:** Islands with hills, so that each shore has its watchtower. Here is the complete script. Each player land has its own zone by default, so `other_zone_avoidance_distance 9` keeps the islands apart.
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
  set_place_for_every_player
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
  terrain_type DIRT
  land_percent 50
  base_size 9
  other_zone_avoidance_distance 9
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
This has passed a structure check only. Generate it in the scenario editor before relying on it. *Festina lente*: make haste slowly.

---

### 58

> **They ask:** How do I make the sea grow deeper gradually, away from the coast?

**Vitruvius:** Lay the shades one inside another. Each new terrain keeps two tiles from every other kind, so it cannot reach the edge of the one around it.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 30
}
<TERRAIN_GENERATION>
create_terrain MED_WATER {
  base_terrain WATER
  land_percent 100
  number_of_clump 1
  spacing_to_other_terrain_types 2
}
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  land_percent 100
  number_of_clump 1
  spacing_to_other_terrain_types 2
}
```

The order matters. A terrain keeps its distance only from what already exists when it is made.

> **They ask:** Our checker read this and found:
> - Line 11: `number_of_clump` is not a map command; real names like it: number_of_clumps, number_of_groups, number_of_tiles
> - Line 17: `number_of_clump` is not a map command; real names like it: number_of_clumps, number_of_groups, number_of_tiles
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Lay the shades one inside another. Each new terrain keeps two tiles from every other kind, so it cannot reach the edge of the one around it.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 30
}
<TERRAIN_GENERATION>
create_terrain MED_WATER {
  base_terrain WATER
  land_percent 100
  number_of_clumps 1
  spacing_to_other_terrain_types 2
}
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  land_percent 100
  number_of_clumps 1
  spacing_to_other_terrain_types 2
}
```

The order matters. A terrain keeps its distance only from what already exists when it is made.

---

### 59

> **They ask:** If I forget `number_of_objects`, does the game place nothing?

**Vitruvius:** It places one. The default is 1, so a forgotten line gives each player a single lonely lump of gold. For a proper mine, say how many and keep them together:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_object 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
}
```

If truly nothing appears, suspect the distances: when the minimum is greater than the maximum, no object is placed.

> **They ask:** Our checker read this and found:
> - Line 9: `number_of_object` is not a map command; real names like it: number_of_objects, number_of_tiles, number_of_groups
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** It places one. The default is 1, so a forgotten line gives each player a single lonely lump of gold. For a proper mine, say how many and keep them together:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
}
```

If truly nothing appears, suspect the distances: when the minimum is greater than the maximum, no object is placed.

---

### 60

> **They ask:** In my map script I gave walls more hitpoints with GAIA_SET_ATTRIBUTE, yet the players' walls are unchanged.

**Vitruvius:** You strengthened only the walls that belong to nobody. `GAIA_SET_ATTRIBUTE` is for Gaia; `SET_ATTRIBUTE` is for the players.

```rms
<PLAYER_SETUP>
random_placements
effect_amount SET_ATTRIBUTE WALL ATTR_HITPOINTS 3240
```

Our game data gives a new Stone Wall 1,080, so this makes every wall as strong as three. Stay well below 32,767 even after upgrades: beyond that an object is destroyed the moment it appears. The Fortified Wall is another object and needs a line of its own.

> **They ask:** Our checker read this and found:
> - Line 2: `random_placements` is not a map command; real names like it: random_placement, force_placement, group_placement_radius
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** You strengthened only the walls that belong to nobody. `GAIA_SET_ATTRIBUTE` is for Gaia; `SET_ATTRIBUTE` is for the players.

```rms
<PLAYER_SETUP>
random_placement
effect_amount SET_ATTRIBUTE WALL ATTR_HITPOINTS 3240
```

Our game data gives a new Stone Wall 1,080, so this makes every wall as strong as three. Stay well below 32,767 even after upgrades: beyond that an object is destroyed the moment it appears. The Fortified Wall is another object and needs a line of its own.

---

### 61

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

### 62

> **They ask:** Write the RMS for 4 gold mines per player between 16 and 21 tiles away.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object GOLD {
  base_size 9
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
`set_gaia_object_only` keeps the gold mines neutral, and `set_place_for_every_player` repeats the group for each player.

> **They ask:** Our checker read this and found:
> - Line 3: `base_size` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object GOLD {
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
`set_gaia_object_only` keeps the gold mines neutral, and `set_place_for_every_player` repeats the group for each player.

---

### 63

> **They ask:** Write the RMS for 7 gold mines per player between 16 and 21 tiles away.

**Vitruvius:** ```
<OBJECTS_GENERATION>
create_object GOLD {
  land_percent 10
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

> **They ask:** Our checker read this and found:
> - Line 3: `land_percent` does not belong in create_object: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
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

### 64

> **They ask:** I want players separated by thick forest, with one narrow pass that a few men can hold.

**Vitruvius:** A Thermopylae among the trees. Fill the land between players with forest, then cut the pass with a connection of small `terrain_size`.

```rms
<LAND_GENERATION>
base_terrain FOREST
create_player_lands {
  set_tight_grouping
  terrain_type GRASS
  land_percent 40
  other_zone_avoidance_distance 14
}
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain FOREST DIRT
  terrain_size FOREST 1 0
}
```

The size is a radius, so 1 gives a pass about three tiles wide. The width comes from the size alone: a high `terrain_cost` would only send the path elsewhere. Bear in mind that players can fell trees, so in a long game no pass stays narrow.

> **They ask:** Our checker read this and found:
> - Line 4: `set_tight_grouping` does not belong in create_player_lands: take that line out. It goes inside `create_object`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A Thermopylae among the trees. Fill the land between players with forest, then cut the pass with a connection of small `terrain_size`.

```rms
<LAND_GENERATION>
base_terrain FOREST
create_player_lands {
  terrain_type GRASS
  land_percent 40
  other_zone_avoidance_distance 14
}
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain FOREST DIRT
  terrain_size FOREST 1 0
}
```

The size is a radius, so 1 gives a pass about three tiles wide. The width comes from the size alone: a high `terrain_cost` would only send the path elsewhere. Bear in mind that players can fell trees, so in a long game no pass stays narrow.

---

### 65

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

### 66

> **They ask:** How do I make my AI's villagers fight back while the town is attacked, and go back to work afterwards?

**Vitruvius:** Raise `sn-allow-civilian-defense` to 3 while there is danger, and return it to its usual 1 when there is none. At 3, villagers defend against all weak units except warships.

```per
(defrule
	(town-under-attack)
=>
	(set-strategic-number sn-allow-civilian-defense 3)
)

(defrule
	(not (town-under-attack))
=>
	(set-strategic-number sn-allow-civilian-defense 1)

```

The second rule is the one people forget. Without it, a single raid turns farmers into soldiers for the rest of the game.

> **They ask:** Our checker read this and found:
> - 7 opening brackets but 6 closing ones
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Raise `sn-allow-civilian-defense` to 3 while there is danger, and return it to its usual 1 when there is none. At 3, villagers defend against all weak units except warships.

```per
(defrule
	(town-under-attack)
=>
	(set-strategic-number sn-allow-civilian-defense 3)
)

(defrule
	(not (town-under-attack))
=>
	(set-strategic-number sn-allow-civilian-defense 1)
)
```

The second rule is the one people forget. Without it, a single raid turns farmers into soldiers for the rest of the game.

---

### 67

> **They ask:** Make me the land for a map of many small islands, with one for each player.

**Vitruvius:** Each `create_land` makes one piece, so for several islands write several. A distance between zones keeps them from growing together.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  number_of_clumps 2
  terrain_type GRASS
  land_percent 25
  base_size 8
  other_zone_avoidance_distance 6
}
create_land {
  terrain_type GRASS
  land_percent 3
  land_position 50 50
  base_size 3
  zone 20
  other_zone_avoidance_distance 6
}
create_land {
  terrain_type GRASS
  land_percent 2
  base_size 3
  zone 21
  other_zone_avoidance_distance 6
}
```

Repeat the last piece with a new `zone` for each further island. `number_of_clumps` will not help here; it belongs to terrains.

> **They ask:** Our checker read this and found:
> - Line 4: `number_of_clumps` does not belong in create_player_lands: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Each `create_land` makes one piece, so for several islands write several. A distance between zones keeps them from growing together.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 25
  base_size 8
  other_zone_avoidance_distance 6
}
create_land {
  terrain_type GRASS
  land_percent 3
  land_position 50 50
  base_size 3
  zone 20
  other_zone_avoidance_distance 6
}
create_land {
  terrain_type GRASS
  land_percent 2
  base_size 3
  zone 21
  other_zone_avoidance_distance 6
}
```

Repeat the last piece with a new `zone` for each further island. `number_of_clumps` will not help here; it belongs to terrains.

---

### 68

> **They ask:** My map script does not recognize VILLAGER. Must I write `#include_drs random_map.def` at the top?

**Vitruvius:** No. The game always includes `random_map.def` by itself, and `VILLAGER` is defined there. Look instead for a fault nearby: a missing space, or a comment that was never closed. The names must be in capitals.

```rms
<LAND_GENERATION>
base_terrains GRASS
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

> **They ask:** Our checker read this and found:
> - Line 2: `base_terrains` is not a map command; real names like it: base_terrain, base_layer, base_elevation
> - Line 2: `GRASS` is not a map command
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

### 69

> **They ask:** I want players separated by thick forest, with one narrow pass that a few men can hold.

**Vitruvius:** A Thermopylae among the trees. Fill the land between players with forest, then cut the pass with a connection of small `terrain_size`.

```rms
<LAND_GENERATION>
base_terrain FOREST
create_players_lands {
  terrain_type GRASS
  land_percent 40
  other_zone_avoidance_distance 14
}
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain FOREST DIRT
  terrain_size FOREST 1 0
}
```

The size is a radius, so 1 gives a pass about three tiles wide. The width comes from the size alone: a high `terrain_cost` would only send the path elsewhere. Bear in mind that players can fell trees, so in a long game no pass stays narrow.

> **They ask:** Our checker read this and found:
> - Line 3: `create_players_lands` is not a map command; real names like it: create_player_lands, create_connect_all_players_land, create_connect_teams_lands
> - Line 4: `terrain_type` does not belong in base_terrain: take that line out. It goes inside `create_player_lands` or `create_land`.
> - Line 5: `land_percent` does not belong in base_terrain: take that line out. It goes inside `create_player_lands` or `create_land` or inside `create_terrain`.
> - Line 6: `other_zone_avoidance_distance` does not belong in base_terrain: take that line out. It goes inside `create_player_lands` or `create_land`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** A Thermopylae among the trees. Fill the land between players with forest, then cut the pass with a connection of small `terrain_size`.

```rms
<LAND_GENERATION>
base_terrain FOREST
create_player_lands {
  terrain_type GRASS
  land_percent 40
  other_zone_avoidance_distance 14
}
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain FOREST DIRT
  terrain_size FOREST 1 0
}
```

The size is a radius, so 1 gives a pass about three tiles wide. The width comes from the size alone: a high `terrain_cost` would only send the path elsewhere. Bear in mind that players can fell trees, so in a long game no pass stays narrow.

---

### 70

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

### 71

> **They ask:** Make me the land for a map of many small islands, with one for each player.

**Vitruvius:** Each `create_land` makes one piece, so for several islands write several. A distance between zones keeps them from growing together.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 25
  base_size 8
  other_zone_avoidance_distance 6
}
create_land {
  number_of_clumps 3
  terrain_type GRASS
  land_percent 3
  land_position 50 50
  base_size 3
  zone 20
  other_zone_avoidance_distance 6
}
create_land {
  terrain_type GRASS
  land_percent 2
  base_size 3
  zone 21
  other_zone_avoidance_distance 6
}
```

Repeat the last piece with a new `zone` for each further island. `number_of_clumps` will not help here; it belongs to terrains.

> **They ask:** Our checker read this and found:
> - Line 10: `number_of_clumps` does not belong in create_land: take that line out. It goes inside `create_elevation` or inside `create_terrain`.
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** Each `create_land` makes one piece, so for several islands write several. A distance between zones keeps them from growing together.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 25
  base_size 8
  other_zone_avoidance_distance 6
}
create_land {
  terrain_type GRASS
  land_percent 3
  land_position 50 50
  base_size 3
  zone 20
  other_zone_avoidance_distance 6
}
create_land {
  terrain_type GRASS
  land_percent 2
  base_size 3
  zone 21
  other_zone_avoidance_distance 6
}
```

Repeat the last piece with a new `zone` for each further island. `number_of_clumps` will not help here; it belongs to terrains.

---

### 72

> **They ask:** ok so dont laugh but i've never coded anything in my life. is it possible for someone like me to make a map??

**Vitruvius:** I am not laughing. *Nemo nascitur artifex*: nobody is born a craftsman. Yes, you can, and here is a whole map to prove it:

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrains GRASS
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
> - Line 5: `base_terrains` is not a map command; real names like it: base_terrain, base_layer, base_elevation
> - Line 5: `GRASS` is not a map command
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

### 73

> **They ask:** How can I see what a variable holds while my XS script runs?

**Vitruvius:** Let the script speak. `xsChatData` prints a line and puts a whole number where you write `%d`.

```xs
int score = 0;

void addPoint() {
    score = score + 1;
    xsChatData("[debug] score is now %d", score);

```

Mark such lines with a word like "[debug]", so that you can find and remove them before anyone else plays.

> **They ask:** Our checker read this and found:
> - 1 `{` but 0 `}`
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

[Next page](mending_v1_04.md)
