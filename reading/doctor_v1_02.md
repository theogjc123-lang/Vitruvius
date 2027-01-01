# The map doctor: mended, explained, counted, and given a new look, page 2 of 19

### 23

> **They ask:** I want between 24 and 27 of these, by lot, and I get something odd.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WATER {
>   base_terrain SHALLOW
>   spacing_to_other_terrain_types 1
>   land_percent 3
>   number_of_clumps 8
>   set_scale_by_groups
> }
> create_terrain SHALLOW {
>   base_terrain WATER
>   spacing_to_other_terrain_types 0
>   land_percent 1
>   number_of_clumps 3
>   set_scale_by_groups
> }
> create_terrain LEAVES {
>   base_terrain JUNGLE
>   number_of_tiles 72
>   number_of_clumps 48
>   spacing_to_other_terrain_types 1
> }
> create_terrain GRASS2 {
>   base_terrain SHALLOW
>   spacing_to_other_terrain_types 3
>   land_percent 1
>   number_of_clumps 9
>   set_scale_by_groups
> }
> create_terrain GRASS3 {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 0
>   land_percent 2
>   number_of_clumps 20
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   group_placement_radius 18
>   min_distance_to_players 0
>   max_distance_to_players 0
> }
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 6
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object SHEEP {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 11
> }
> create_object MACAW {
>   number_of_objects 3
> }
> create_object DORADO {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN2 {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 10
>   max_distance_to_other_zones 7
> }
> create_object SHORE_FISH {
>   number_of_objects rnd(24, 27)
>   set_scaling_to_map_size
>   min_distance_group_placement 5
>   set_gaia_object_only
> }
> ```

**Vitruvius:** In `create_object SHORE_FISH` there is a space inside `rnd(24, 27)`. The game splits words at every space, so it must be written in one piece: `rnd(24,27)`.

The mended piece:

```rms
create_object SHORE_FISH {
  number_of_objects rnd(24,27)
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}
```

The checker is content with it now. Let the game have the last word.

---

### 24

> **They ask:** My gold never appears. The script looks right to me.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS
>   land_percent 16
>   other_zone_avoidance_distance 29
>   left_border 0
>   right_border 0
>   top_border 0
>   bottom_border 0
>   base_size 14
>   border_fuzziness 99
> }
>
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain DIRT3
>   number_of_clumps 80
>   number_of_tiles 64000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <OBJECTS_GENERATION>
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 30
> }
> create_object DEER {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> create_object BOAR {
>   number_of_objects 1
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 12
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 6
> }
> ```

**Vitruvius:** Look at `create_object GOLD`: `min_distance_to_players 16` is larger than `max_distance_to_players 12`. No tile lies both beyond 16 and within 12, so nothing is placed. The two numbers have changed places.

Put this in its place:

```rms
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 25

> **They ask:** It works on one map size and is broken on the others.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain GRASS2
>   spacing_to_other_terrain_types 5
>   land_percent 8
>   number_of_clumps 8
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 6
> }
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> create_object DEER {
>   number_of_objects 3
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 22
> }
> create_object BOAR {
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_groups 3
>   number_of_objects 3
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object STONE {
>   number_of_groups 2
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> if TINY_MAP
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 5
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> ```

**Vitruvius:** Line 101 opens `if TINY_MAP`, and no `endif` closes it. On every other size the game skips all that follows.

This piece mended, and the rest can stay as it is:

```rms
if TINY_MAP
create_object RELIC {
  number_of_objects 1
  number_of_groups 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
endif
```

Only the game can confirm it, so generate the map two or three times.

---

### 26

> **They ask:** Where is my wolves?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FOREST_TREE {
>   number_of_objects 3
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 6
>   set_gaia_object_only
> }
> create_object FOREST_TREE {
>   number_of_objects 2
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 10
>   set_gaia_object_only
> }
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 40
>   max_distance_to_players 30
> }
> ```

**Vitruvius:** Look at `create_object WOLF`: `min_distance_to_players 40` is larger than `max_distance_to_players 30`. No tile lies both beyond 40 and within 30, so nothing is placed. The two numbers have changed places.

Put this in its place:

```rms
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 30
  max_distance_to_players 40
}
```

The checker is content with it now. Let the game have the last word.

---

### 27

> **They ask:** 6 players. How many gold mines in all?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 30
> }
> create_object DEER {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> create_object BOAR {
>   number_of_objects 1
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 6
>   max_distance_to_other_zones 7
> }
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 5
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> create_object GOLD {
>   number_of_objects 4
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** **66 gold mines** with 6 players, if the game finds room for all of them.

- 7, for each of 6 players: 7 × 6 = 42
- 4, for each of 6 players: 4 × 6 = 24

Together: 66.

---

### 28

> **They ask:** same map but snow everywhere pls
>
> ```rms
> <LAND_GENERATION>
> base_terrain LEAVES
> create_player_lands {
>   terrain_type LEAVES
>   land_percent 25
>   zone 1
>   base_size 8
> }
>
> <ELEVATION_GENERATION>
> create_elevation 3 {
>   base_terrain LEAVES
>   number_of_clumps 10
>   number_of_tiles 600
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain LEAVES
>   number_of_clumps 40
>   land_percent 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain WATER {
>   base_terrain LEAVES
>   number_of_clumps 5
>   land_percent 3
>   height_limits 0 0
>   set_flat_terrain_only
>   set_avoid_player_start_areas
>   set_scale_by_groups
>   spacing_to_other_terrain_types 1
> }
> create_terrain GRASS3 {
>   base_terrain LEAVES
>   number_of_clumps 35
>   land_percent 8
>   clumping_factor 6
> }
> create_terrain DIRT2 {
>   base_terrain LEAVES
>   number_of_clumps 35
>   land_percent 3
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object GOLD {
>   number_of_groups 2
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 4
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_groups 3
>   number_of_objects 3
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 4
> }
> create_object STONE {
>   number_of_groups 2
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 4
> }
> create_object HUNTING_WOLF {
>   number_of_objects 1
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object OAKTREE {
>   number_of_objects 6
>   min_distance_to_players 3
>   max_distance_to_players 9
>   set_place_for_every_player
>   set_gaia_object_only
> }
> create_object HAWK {
>   number_of_objects 7
>   set_scaling_to_map_size
> }
> create_object OAKTREE {
>   number_of_groups 70
>   number_of_objects 7
>   set_loose_grouping
>   min_distance_group_placement 2
>   set_gaia_object_only
>   min_distance_to_players 12
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
> }
> create_object SHORE_FISH {
>   number_of_objects 21
>   set_gaia_object_only
>   min_distance_group_placement 2
>   set_scaling_to_map_size
> }
> create_object SALMON {
>   number_of_objects 12
>   set_gaia_object_only
>   min_distance_group_placement 1
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** Hiems venit: winter has come. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain SNOW
create_player_lands {
  terrain_type SNOW
  land_percent 25
  zone 1
  base_size 8
}

<ELEVATION_GENERATION>
create_elevation 3 {
  base_terrain SNOW
  number_of_clumps 10
  number_of_tiles 600
  set_scale_by_groups
}

<TERRAIN_GENERATION>
color_correction CC_WINTER
create_terrain SNOW_FOREST {
  base_terrain SNOW
  number_of_clumps 40
  land_percent 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain WATER {
  base_terrain SNOW
  number_of_clumps 5
  land_percent 3
  height_limits 0 0
  set_flat_terrain_only
  set_avoid_player_start_areas
  set_scale_by_groups
  spacing_to_other_terrain_types 1
}
create_terrain GRASS_SNOW {
  base_terrain SNOW
  number_of_clumps 35
  land_percent 8
  clumping_factor 6
}
create_terrain DIRT_SNOW {
  base_terrain SNOW
  number_of_clumps 35
  land_percent 3
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
create_object GOLD {
  number_of_groups 2
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 35
  min_distance_group_placement 4
  max_distance_to_other_zones 7
}
create_object GOLD {
  number_of_groups 3
  number_of_objects 3
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 4
}
create_object STONE {
  number_of_groups 2
  number_of_objects 4
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 4
}
create_object HUNTING_WOLF {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object SNOWPINETREE {
  number_of_objects 6
  min_distance_to_players 3
  max_distance_to_players 9
  set_place_for_every_player
  set_gaia_object_only
}
create_object HAWK {
  number_of_objects 7
  set_scaling_to_map_size
}
create_object SNOWPINETREE {
  number_of_groups 70
  number_of_objects 7
  set_loose_grouping
  min_distance_group_placement 2
  set_gaia_object_only
  min_distance_to_players 12
  terrain_to_place_on SNOW
  set_scaling_to_map_size
}
create_object SHORE_FISH {
  number_of_objects 21
  set_gaia_object_only
  min_distance_group_placement 2
  set_scaling_to_map_size
}
create_object SALMON {
  number_of_objects 12
  set_gaia_object_only
  min_distance_group_placement 1
  set_scaling_to_map_size
}
```

What I changed:
- `LEAVES` to `SNOW`
- `GRASS3` to `GRASS_SNOW`
- `DIRT2` to `DIRT_SNOW`
- `PINE_FOREST` to `SNOW_FOREST`
- `OAKTREE` to `SNOWPINETREE`
- the light, with `color_correction CC_WINTER` (Definitive Edition only)

I left `WATER` alone. Generate it once and see whether the new colours please you.

---

### 29

> **They ask:** Berries for each player does not work.
>
> > *[Map of 3,050 characters, whole in the lesson itself.]*

**Vitruvius:** In `create_object FORAGE` the line `set_gaia_object_only` is missing. No player can own berries, so `set_place_for_every_player` alone is not enough: the two lines go together.

Put this in its place:

```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 6
}
```

Fiat lux. Generate it and see.

---

### 30

> **They ask:** I want sand and palms, and the same game.
>
> ```rms
> <LAND_GENERATION>
> base_terrain SNOW
> create_player_lands {
>   terrain_type SNOW
>   land_percent 1
>   top_border 2
>   bottom_border 2
>   right_border 2
>   left_border 2
>   base_size 6
>   other_zone_avoidance_distance 10
> }
>
> <ELEVATION_GENERATION>
> create_elevation 2 {
>   base_terrain SNOW
>   number_of_tiles 1250
>   number_of_clumps 24
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain SNOW_FOREST {
>   base_terrain SNOW
>   land_percent 12
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** Sand and palms, and the same game beneath them. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DESERT
create_player_lands {
  terrain_type DESERT
  land_percent 1
  top_border 2
  bottom_border 2
  right_border 2
  left_border 2
  base_size 6
  other_zone_avoidance_distance 10
}

<ELEVATION_GENERATION>
create_elevation 2 {
  base_terrain DESERT
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}

<TERRAIN_GENERATION>
color_correction CC_DESERT
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percent 12
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
```

What I changed:
- `SNOW` to `DESERT`
- `SNOW_FOREST` to `PALM_DESERT`
- the light, with `color_correction CC_DESERT` (Definitive Edition only)

I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 31

> **They ask:** It loads, but it looks nothing like what I wrote.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 4 {
>   base_terrain DIRT
>   number_of_clumps 15
>   number_of_tiles 3000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain JUNGLE {
>   base_terrain GRASS2
>   number_of_clumps 20
>   spacing_to_other_terrain_types 3
>   land_percent 12
>   set_scale_by_groups
>   clumping_factor 25
> }
> create_terrain FOREST {
>   base_terrain GRASS3
>   number_of_clumps 8
>   spacing_to_other_terrain_types 7
>   land_percent 5
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object PALMTREE {
>   number_of_objects 100
>   set_gaia_object_only
>   temp_min_distance_group_placement 7
>   terrain_to_place_on GRASS
> }
> create_object HAWK {
>   number_of_objects 4
>   set_scaling_to_map_size
> create_object DORADO {
>   number_of_objects 190
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   temp_min_distance_group_placement 10
> }
> create_object SHORE_FISH {
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 5
>   set_gaia_object_only
> }
> ```

**Vitruvius:** The block `create_object HAWK`, which opens on line 34, is never closed: its `}` is missing. From there on the script no longer says what you meant.

So it should stand:

```rms
create_object HAWK {
  number_of_objects 4
  set_scaling_to_map_size
}
```

I have read it, not played it: generate it once and look.

---

### 32

> **They ask:** My scout never appears. The script looks right to me.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   group_placement_radius 18
>   min_distance_to_players 0
>   max_distance_to_players 0
> }
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 6
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 7
> }
> create_object SHEEP {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 11
> }
> ```

**Vitruvius:** Look at `create_object SCOUT`: `min_distance_to_players 9` is larger than `max_distance_to_players 7`. No tile lies both beyond 9 and within 7, so nothing is placed. The two numbers have changed places.

So it should stand:

```rms
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

I have read it, not played it: generate it once and look.

---

### 33

> **They ask:** Half of my map is missing since I edited this.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain SNOW
>   land_percent 6
>   number_of_clumps 14
>   clumping_factor 25
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> create_terrain PINE_FOREST {
>   land_percent 4
>   base_terrain ICE
>   number_of_clumps 12
>   clumping_factor 25
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain DIRT_SNOW {
>   base_terrain ICE
>   land_percent 8
>   number_of_clumps 50
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** The block `create_terrain PINE_FOREST`, which opens on line 2, is never closed: its `}` is missing. From there on the script no longer says what you meant.

Put this in its place:

```rms
create_terrain PINE_FOREST {
  base_terrain SNOW
  land_percent 6
  number_of_clumps 14
  clumping_factor 25
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

The checker is content with it now. Let the game have the last word.

---

### 34

> **They ask:** Write a short briefing for the players from this script.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DESERT
> create_player_lands {
>   terrain_type GRASS
>   land_percent 8
>   base_size 8
>   border_fuzziness 4
>   set_zone_by_team
>   other_zone_avoidance_distance 14
>   bottom_border 3
>   top_border 3
>   left_border 3
>   right_border 3
> }
>
> create_land {
>   terrain_type DIRT3
>   land_percent 70
>   base_size 8
>   border_fuzziness 4
>   base_elevation 3
>   other_zone_avoidance_distance 14
>   bottom_border 10
>   top_border 10
>   left_border 10
>   right_border 10
> }
>
> <ELEVATION_GENERATION>
> create_elevation 5 {
>   base_terrain DIRT3
>   number_of_clumps 20
>   number_of_tiles 8000
>   set_scale_by_groups
>   set_scale_by_size
> }
> create_elevation 7 {
>   base_terrain DIRT3
>   number_of_clumps 6
>   number_of_tiles 3000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain DIRT3
>   land_percent 12
>   number_of_clumps 20
>   clumping_factor 25
>   spacing_to_other_terrain_types 4
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain PINE_FOREST {
>   base_terrain GRASS
>   land_percent 1
>   number_of_clumps 10
>   clumping_factor 20
>   spacing_to_other_terrain_types 2
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 30
> }
> create_object DEER {
>   number_of_objects 3
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
> }
> create_object BOAR {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 16
> }
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> ```

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **The land:** desert everywhere; one grass land of 8 percent for each player; a dirt 3 land of 70 percent, 3 steps high
- **Hills:** 20 hills of up to 5 steps on dirt 3, more on larger maps; 6 hills of up to 7 steps on dirt 3, more on larger maps
- **Woods:** forest of 12 percent in 20 clumps on dirt 3, pine forest of 1 percent in 10 clumps on grass
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 3 deer for each player, 12 to 16 tiles from the town; 2 boars for each player, 9 to 16 tiles from the town
- **Out in the field:** 4 relics, each apart, at least 25 tiles from the towns

The relics lie outside the towns: a monastery in good time may pay.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 35

> **They ask:** We play this on Saturday. Can you tell the players in plain words what to expect?
>
> > *[Map of 4,488 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **The land:** snow everywhere; one snow land of 30 percent for each player; a ice land of 60 percent
- **Hills:** 12 hills of up to 7 steps on snow, more on larger maps
- **Woods:** snow forest of 9 percent in 12 clumps on snow
- **In the town:** one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
- **Near home:** 2 groups of 2 sheep for each player, 14 to 27 tiles from the town; 4 deer for each player, 18 to 24 tiles from the town; 1 boar for each player, 16 to 21 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 11 to 12 tiles from the town; 7 gold for each player, 13 to 16 tiles from the town
- **Out in the field:** 4 gold for each player, 27 to 33 tiles from the town; 2 groups of 3 gold, more on larger maps, at least 45 tiles from the towns; 3 stone, more on larger maps, at least 45 tiles from the towns; 5 relics on ice, at least 22 tiles from the towns
- **Beasts and the rest:** 2 snowpine trees for each player, 4 to 5 tiles from the town; 3 snowpine trees for each player, 6 to 8 tiles from the town; 30 snowpine trees, more on larger maps, at least 8 tiles from the towns; 2 wolves for each player, 32 to 45 tiles from the town; 2 wolves, each apart, more on larger maps, at least 40 tiles from the towns

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 16 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 36

> **They ask:** My palm tree never appears. The script looks right to me.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
> create_player_lands {
>   terrain_type DIRT
>   land_percent 25
>   base_size 9
>   border_fuzziness 15
> }
>
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain DIRT
>   number_of_clumps 20
>   number_of_tiles 6000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 5
>   land_percent 12
>   number_of_clumps 10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain FOREST {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 3
>   land_percent 1
>   number_of_clumps 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> create_object DEER {
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> create_object BOAR {
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> create_object BOAR {
>   number_of_objects 1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 6
> }
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object DORADO {
>   number_of_objects 13
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   number_of_objects 13
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   number_of_objects 13
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN2 {
>   number_of_objects 5
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 10
>   max_distance_to_other_zones 7
> }
> create_object SHORE_FISH {
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 5
>   set_gaia_object_only
> }
> create_object PALMTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 5
>   max_distance_to_players 4
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** Look at `create_object PALMTREE`: `min_distance_to_players 5` is larger than `max_distance_to_players 4`. No tile lies both beyond 5 and within 4, so nothing is placed. The two numbers have changed places.

So it should stand:

```rms
create_object PALMTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}
```

The checker is content with it now. Let the game have the last word.

---

### 37

> **They ask:** Explain this script to me like I have never seen one.
>
> > *[Map of 3,657 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **Woods:** pine forest of 12 percent in 25 clumps on grass
- **Ways between the lands:** a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
- **Beasts and the rest:** 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 38

> **They ask:** 2 players. How many deer in all?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 6
> }
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 30
> }
> create_object DEER {
>   number_of_objects 5
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 22
> }
> create_object BOAR {
>   number_of_objects 1
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 22
> }
> create_object GOLD {
>   number_of_objects 6
>   number_of_groups 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 18
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** **10 deer** with 2 players, if the game finds room for all of them.

- 5, for each of 2 players: 5 × 2 = 10

---

### 39

> **They ask:** Some terrain is missing. I checked three times.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain GRASS2
>   number_of_clumps 14
>   number_of_tiles 1200
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 10
>   spacing_to_other_terrain_types 2
>   land_percent 40
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 8
>   spacing_to_other_terrain_types 3
>   land_percent 20
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
> create_terrain MED_WATER {
>   base_terrain DEEP_WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
>
> <CONNECTION_GENERATION>
> create_connect_teams_lands {
>   replace_terrain GRASS ROAD2
>   replace_terrain GRASS2 ROAD2
>   replace_terrain GRASS3 ROAD2
>   replace_terrain GRASS_SNOW ROAD2
>   replace_terrain DIRT_SNOW ROAD2
>   replace_terrain SNOW ROAD2
>   replace_terrain WATER GRASS
>   replace_terrain MED_WATER GRASS
>   replace_terrain DEEP_WATER GRASS
>   replace_terrain BEACH GRASS
>   replace_terrain FOREST ROAD2
>   replace_terrain PALM_DESERT ROAD2
>   replace_terrain PINE_FOREST ROAD2
>   replace_terrain SNOW_FOREST ROAD2
>   replace_terrain DESRT ROAD2
>   replace_terrain DIRT ROAD2
>   replace_terrain DIRT2 ROAD2
>   replace_terrain DIRT3 ROAD2
>   terrain_cost WATER 5
>   terrain_cost MED_WATER 7
>   terrain_cost DEEP_WATER 15
>   terrain_cost FOREST 7
>   terrain_cost PALM_DESERT 7
>   terrain_cost PINE_FOREST 7
>   terrain_cost SNOW_FOREST 7
>   terrain_cost DESERT 5
>   terrain_cost DIRT 5
>   terrain_cost DIRT2 5
>   terrain_cost DIRT3 5
>   terrain_cost DIRT_SNOW 5
>   terrain_cost GRASS 2
>   terrain_cost SNOW 2
>   terrain_cost GRASS2 2
>   terrain_cost GRASS3 2
>   terrain_cost GRASS_SNOW 2
>   terrain_cost BEACH 4
>   terrain_cost ROAD2 1
>   terrain_size WATER 6 1
>   terrain_size DEEP_WATER 6 1
>   terrain_size GRASS 1 0
>   terrain_size GRASS2 1 0
>   terrain_size GRASS3 1 0
>   terrain_size SNOW 1 0
>   terrain_size GRASS_SNOW 1 0
>   terrain_size FOREST 3 1
>   terrain_size PALM_DESERT 3 1
>   terrain_size PINE_FOREST 3 1
>   terrain_size SNOW_FOREST 3 1
>   terrain_size DESERT 0 0
>   terrain_size DIRT 0 0
>   terrain_size DIRT2 0 0
>   terrain_size DIRT3 0 0
>   terrain_size DIRT_SNOW 0 0
>   terrain_size ROAD2 0 0
> }
> ```

**Vitruvius:** On line 58 the ground is called `DESRT`. There is no such terrain; the name is `DESERT`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

This piece mended, and the rest can stay as it is:

```rms
create_connect_teams_lands {
  replace_terrain GRASS ROAD2
  replace_terrain GRASS2 ROAD2
  replace_terrain GRASS3 ROAD2
  replace_terrain GRASS_SNOW ROAD2
  replace_terrain DIRT_SNOW ROAD2
  replace_terrain SNOW ROAD2
  replace_terrain WATER GRASS
  replace_terrain MED_WATER GRASS
  replace_terrain DEEP_WATER GRASS
  replace_terrain BEACH GRASS
  replace_terrain FOREST ROAD2
  replace_terrain PALM_DESERT ROAD2
  replace_terrain PINE_FOREST ROAD2
  replace_terrain SNOW_FOREST ROAD2
  replace_terrain DESERT ROAD2
  replace_terrain DIRT ROAD2
  replace_terrain DIRT2 ROAD2
  replace_terrain DIRT3 ROAD2
  terrain_cost WATER 5
  terrain_cost MED_WATER 7
  terrain_cost DEEP_WATER 15
  terrain_cost FOREST 7
  terrain_cost PALM_DESERT 7
  terrain_cost PINE_FOREST 7
  terrain_cost SNOW_FOREST 7
  terrain_cost DESERT 5
  terrain_cost DIRT 5
  terrain_cost DIRT2 5
  terrain_cost DIRT3 5
  terrain_cost DIRT_SNOW 5
  terrain_cost GRASS 2
  terrain_cost SNOW 2
  terrain_cost GRASS2 2
  terrain_cost GRASS3 2
  terrain_cost GRASS_SNOW 2
  terrain_cost BEACH 4
  terrain_cost ROAD2 1
  terrain_size WATER 6 1
  terrain_size DEEP_WATER 6 1
  terrain_size GRASS 1 0
  terrain_size GRASS2 1 0
  terrain_size GRASS3 1 0
  terrain_size SNOW 1 0
  terrain_size GRASS_SNOW 1 0
  terrain_size FOREST 3 1
  terrain_size PALM_DESERT 3 1
  terrain_size PINE_FOREST 3 1
  terrain_size SNOW_FOREST 3 1
  terrain_size DESERT 0 0
  terrain_size DIRT 0 0
  terrain_size DIRT2 0 0
  terrain_size DIRT3 0 0
  terrain_size DIRT_SNOW 0 0
  terrain_size ROAD2 0 0
}
```

I have read it, not played it: generate it once and look.

---

### 40

> **They ask:** My friend sent me this. What kind of map is it?
>
> > *[Map of 4,086 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **The land:** grass 3 everywhere; one grass 3 land of 15 percent for each player
- **Hills:** 24 hills of up to 5 steps on grass 3, more on larger maps
- **Woods:** pine forest of 17 percent in 95 clumps on grass 3
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps; 25 shore fish, more on larger maps; 30 salmon, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 41

> **They ask:** I am casting a game on this map. Give me the facts.
>
> > *[Map of 3,660 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **The land:** grass everywhere; a water land of 80 percent; one grass land of 15 percent for each player
- **Woods:** pine forest of 9 percent in 12 clumps on grass
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
- **Beasts and the rest:** 3 hawks; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 42

> **They ask:** An African savannah look for this one, with the same numbers.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_land {
>   terrain_type SNOW
>   land_percent 1
>   border_fuzziness 10
>   other_zone_avoidance_distance 7
>   land_id 20
>   left_border 30
>   right_border 30
>   top_border 30
>   bottom_border 30
> }
>
> create_land {
>   terrain_type SNOW
>   land_percent 1
>   border_fuzziness 10
>   other_zone_avoidance_distance 7
>   land_id 23
>   left_border 30
>   right_border 30
>   top_border 30
>   bottom_border 30
> }
>
> create_land {
>   terrain_type SNOW
>   land_percent 1
>   border_fuzziness 10
>   other_zone_avoidance_distance 7
>   land_id 24
>   left_border 30
>   right_border 30
>   top_border 30
>   bottom_border 30
> }
>
> <TERRAIN_GENERATION>
> create_terrain SNOW_FOREST {
>   base_terrain SNOW
>   spacing_to_other_terrain_types 5
>   land_percent 8
>   number_of_clumps 8
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 10
>   spacing_to_other_terrain_types 2
>   land_percent 40
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 8
>   spacing_to_other_terrain_types 3
>   land_percent 20
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
> create_terrain MED_WATER {
>   base_terrain DEEP_WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object GOLD {
>   number_of_objects 4
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_groups 3
>   number_of_objects 3
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object STONE {
>   number_of_groups 2
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> ```

**Vitruvius:** Dry grass and acacias, and the same bones. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain WATER
create_land {
  terrain_type DLC_SAVANNAH
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 20
  left_border 30
  right_border 30
  top_border 30
  bottom_border 30
}

create_land {
  terrain_type DLC_SAVANNAH
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 23
  left_border 30
  right_border 30
  top_border 30
  bottom_border 30
}

create_land {
  terrain_type DLC_SAVANNAH
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 24
  left_border 30
  right_border 30
  top_border 30
  bottom_border 30
}

<TERRAIN_GENERATION>
color_correction CC_SAVANNAH
create_terrain DLC_ACACIAFOREST {
  base_terrain DLC_SAVANNAH
  spacing_to_other_terrain_types 5
  land_percent 8
  number_of_clumps 8
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 10
  spacing_to_other_terrain_types 2
  land_percent 40
}
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 30
  spacing_to_other_terrain_types 1
  land_percent 1
}
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 8
  spacing_to_other_terrain_types 3
  land_percent 20
}
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 30
  spacing_to_other_terrain_types 1
  land_percent 1
}
create_terrain MED_WATER {
  base_terrain DEEP_WATER
  number_of_clumps 30
  spacing_to_other_terrain_types 1
  land_percent 1
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
create_object GOLD {
  number_of_objects 4
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 35
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}
create_object GOLD {
  number_of_groups 3
  number_of_objects 3
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
}
create_object STONE {
  number_of_groups 2
  number_of_objects 4
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
}
```

What I changed:
- `SNOW` to `DLC_SAVANNAH`
- `SNOW_FOREST` to `DLC_ACACIAFOREST`
- the light, with `color_correction CC_SAVANNAH` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER` and `WATER` alone. Generate it once and see whether the new colours please you.

---

### 43

> **They ask:** same thing but tropical
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type DESERT
>   land_percent 3
>   base_size 12
>   other_zone_avoidance_distance 3
> }
>
> <TERRAIN_GENERATION>
> create_terrain JUNGLE {
>   base_terrain GRASS
>   land_percent 15
>   number_of_clumps 32
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> create_terrain JUNGLE {
>   base_terrain DESERT
>   land_percent 1
>   number_of_clumps 8
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
> }
> create_terrain GRASS2 {
>   base_terrain DESERT
>   land_percent 1
>   number_of_clumps 8
>   set_scale_by_groups
> }
> create_terrain GRASS2 {
>   base_terrain GRASS
>   land_percent 10
>   number_of_clumps 24
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object GOLD {
>   number_of_objects 4
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** The jungle has closed over it. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DLC_JUNGLEGRASS
create_player_lands {
  terrain_type GRASS2
  land_percent 3
  base_size 12
  other_zone_avoidance_distance 3
}

<TERRAIN_GENERATION>
color_correction CC_JUNGLE
create_terrain JUNGLE {
  base_terrain DLC_JUNGLEGRASS
  land_percent 15
  number_of_clumps 32
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
create_terrain JUNGLE {
  base_terrain GRASS2
  land_percent 1
  number_of_clumps 8
  set_scale_by_groups
  spacing_to_other_terrain_types 3
}
create_terrain DLC_JUNGLELEAVES {
  base_terrain GRASS2
  land_percent 1
  number_of_clumps 8
  set_scale_by_groups
}
create_terrain DLC_JUNGLELEAVES {
  base_terrain DLC_JUNGLEGRASS
  land_percent 10
  number_of_clumps 24
  set_scale_by_groups
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
create_object GOLD {
  number_of_objects 4
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 35
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}
```

What I changed:
- `GRASS` to `DLC_JUNGLEGRASS`
- `DESERT` to `GRASS2`
- `GRASS2` to `DLC_JUNGLELEAVES`
- the light, with `color_correction CC_JUNGLE` (Definitive Edition only)

Generate it once and see whether the new colours please you.

---

### 44

> **They ask:** why does this not work
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain GRASS
>   number_of_clumps 25
>   spacing_to_other_terrain_types 3
>   land_percent 10
>   set_avoid_player_start_areas
>   set_scale_by_size
> }
>
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   group_placement_radius 18
>   min_distance_to_players 0
>   max_distance_to_players 0
> }
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 6
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object SHEEP {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 11
> }
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 30
> }
> create_object DEER {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> create_object BOAR {
>   number_of_objects 1
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 6
> }
> create_object HAWK {
>   number_of_objects 3
> }
> create_object MACAW {
>   number_of_objects 3
> }
> create_object DORADO {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_disttance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN1 {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 10
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** On line 111 stands `max_disttance_to_other_zones`, which is no command. The name is `max_distance_to_other_zones`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

So it should stand:

```rms
create_object TUNA {
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 4
}
```

The checker is content with it now. Let the game have the last word.

---

### 45

> **They ask:** 2 players. How many relics in all?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object GOLD {
>   number_of_objects 4
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_groups 3
>   number_of_objects 3
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object STONE {
>   number_of_groups 2
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> ```

**Vitruvius:** **5 relics** with 2 players, if the game finds room for all of them.

- 5, once for the whole map

---

[Next page](doctor_v1_03.md)
