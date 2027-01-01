# The map doctor: mended, explained, counted, and given a new look, page 15 of 19

### 330

> **They ask:** Turn this into a winter map, but do not touch the resources.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
> create_player_lands {
>   terrain_type DIRT
>   land_percent 30
>   base_size 13
>   border_fuzziness 10
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 0
>   land_percent 4
>   number_of_clumps 14
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain PALM_DESERT {
>   base_terrain DESERT
>   spacing_to_other_terrain_types 1
>   land_percent 5
>   number_of_clumps 14
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain PALM_DESERT {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 2
>   land_percent 10
>   number_of_clumps 25
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain DESERT {
>   base_terrain DIRT
>   land_percent 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
>   spacing_to_other_terrain_types 0
>   number_of_clumps 16
> }
> create_terrain GRASS {
>   base_terrain DIRT
>   land_percent 25
>   set_avoid_player_start_areas
>   set_scale_by_groups
>   spacing_to_other_terrain_types 0
>   number_of_clumps 16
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

**Vitruvius:** Hiems venit: winter has come. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain SNOW
create_player_lands {
  terrain_type SNOW
  land_percent 30
  base_size 13
  border_fuzziness 10
}

<TERRAIN_GENERATION>
color_correction CC_WINTER
create_terrain SNOW_FOREST {
  base_terrain GRASS_SNOW
  spacing_to_other_terrain_types 0
  land_percent 4
  number_of_clumps 14
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain SNOW_FOREST {
  base_terrain DIRT_SNOW
  spacing_to_other_terrain_types 1
  land_percent 5
  number_of_clumps 14
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain SNOW_FOREST {
  base_terrain SNOW
  spacing_to_other_terrain_types 2
  land_percent 10
  number_of_clumps 25
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain DIRT_SNOW {
  base_terrain SNOW
  land_percent 5
  set_avoid_player_start_areas
  set_scale_by_groups
  spacing_to_other_terrain_types 0
  number_of_clumps 16
}
create_terrain GRASS_SNOW {
  base_terrain SNOW
  land_percent 25
  set_avoid_player_start_areas
  set_scale_by_groups
  spacing_to_other_terrain_types 0
  number_of_clumps 16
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
- `DIRT` to `SNOW`
- `GRASS` to `GRASS_SNOW`
- `DESERT` to `DIRT_SNOW`
- `FOREST` to `SNOW_FOREST`
- `PALM_DESERT` to `SNOW_FOREST`
- the light, with `color_correction CC_WINTER` (Definitive Edition only)

Generate it once and see whether the new colours please you.

---

### 331

> **They ask:** The players get no berries near home. Why not?
>
> ```rms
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
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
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
> ```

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

### 332

> **They ask:** This only works when I pick one size. Why?
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain GRASS3
>   number_of_clumps 14
>   number_of_tiles 2000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain JUNGLE {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 5
>   land_percent 1
>   number_of_clumps 6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain JUNGLE {
>   base_terrain GRASS3
>   spacing_to_other_terrain_types 5
>   land_percent 12
>   number_of_clumps 15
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
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 10
>   min_distance_group_placement 6
> }
> create_object GOLD {
>   number_of_objects 5
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 11
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object TURKEY {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 35
>   min_distance_group_placement 5
> }
> if GIGANTIC_MAP
> create_object DEER {
>   number_of_objects 4
>   group_variance 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 19
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object GOLD {
>   number_of_groups 4
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object GOLD {
>   number_of_groups 4
>   number_of_objects 6
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object STONE {
>   number_of_groups 4
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> create_object STONE {
>   number_of_groups 4
>   number_of_objects 5
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
> }
> ```

**Vitruvius:** Line 69 opens `if GIGANTIC_MAP`, and no `endif` closes it. On every other size the game skips all that follows.

Put this in its place:

```rms
if GIGANTIC_MAP
create_object DEER {
  number_of_objects 4
  group_variance 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 19
}
endif
```

Try it in the game before you trust it; I can only read.

---

### 333

> **They ask:** same map but snow everywhere pls
>
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
> create_player_lands {
>   terrain_type DESERT
>   land_percent 5
>   base_size 15
>   border_fuzziness 20
>   clumping_factor 25
>   other_zone_avoidance_distance 5
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 5
>   land_percent 20
>   number_of_clumps 10
>   clumping_factor 25
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain PALM_DESERT {
>   base_terrain DESERT
>   spacing_to_other_terrain_types 3
>   land_percent 1
>   number_of_clumps 16
>   clumping_factor 25
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain DIRT3 {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 3
>   land_percent 10
>   number_of_clumps 5
>   clumping_factor 25
>   set_avoid_player_start_areas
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
> create_object MACAW {
>   number_of_objects 4
> }
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players 30
>   max_distance_to_players 40
> }
> create_object WOLF {
>   number_of_groups 2
>   set_loose_grouping
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players 40
>   max_distance_to_players 120
> }
> create_object PALMTREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 6
>   min_distance_group_placement 4
> }
> create_object PALMTREE {
>   terrain_to_place_on DIRT
>   number_of_objects 20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 10
> }
> ```

**Vitruvius:** Hiems venit: winter has come. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain SNOW
create_player_lands {
  terrain_type GRASS_SNOW
  land_percent 5
  base_size 15
  border_fuzziness 20
  clumping_factor 25
  other_zone_avoidance_distance 5
}

<TERRAIN_GENERATION>
color_correction CC_WINTER
create_terrain SNOW_FOREST {
  base_terrain SNOW
  spacing_to_other_terrain_types 5
  land_percent 20
  number_of_clumps 10
  clumping_factor 25
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain SNOW_FOREST {
  base_terrain GRASS_SNOW
  spacing_to_other_terrain_types 3
  land_percent 1
  number_of_clumps 16
  clumping_factor 25
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain DIRT_SNOW {
  base_terrain SNOW
  spacing_to_other_terrain_types 3
  land_percent 10
  number_of_clumps 5
  clumping_factor 25
  set_avoid_player_start_areas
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
create_object MACAW {
  number_of_objects 4
}
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players 30
  max_distance_to_players 40
}
create_object WOLF {
  number_of_groups 2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players 40
  max_distance_to_players 120
}
create_object SNOWPINETREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  min_distance_group_placement 4
}
create_object SNOWPINETREE {
  terrain_to_place_on SNOW
  number_of_objects 20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 10
}
```

What I changed:
- `DIRT` to `SNOW`
- `DESERT` to `GRASS_SNOW`
- `DIRT3` to `DIRT_SNOW`
- `FOREST` to `SNOW_FOREST`
- `PALM_DESERT` to `SNOW_FOREST`
- `PALMTREE` to `SNOWPINETREE`
- the light, with `color_correction CC_WINTER` (Definitive Edition only)

Generate it once and see whether the new colours please you.

---

### 334

> **They ask:** same thing but tropical
>
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
> create_player_lands {
>   terrain_type DIRT
>   land_percent 30
>   base_size 13
>   border_fuzziness 10
> }
>
> <ELEVATION_GENERATION>
> create_elevation 3 {
>   base_terrain DIRT
>   number_of_clumps 15
>   number_of_tiles 3000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 3
>   land_percent 9
>   number_of_clumps 191
>   set_avoid_player_start_areas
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

**Vitruvius:** The jungle has closed over it. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DLC_JUNGLEGRASS
create_player_lands {
  terrain_type DLC_JUNGLEGRASS
  land_percent 30
  base_size 13
  border_fuzziness 10
}

<ELEVATION_GENERATION>
create_elevation 3 {
  base_terrain DLC_JUNGLEGRASS
  number_of_clumps 15
  number_of_tiles 3000
  set_scale_by_groups
  set_scale_by_size
}

<TERRAIN_GENERATION>
color_correction CC_JUNGLE
create_terrain JUNGLE {
  base_terrain DLC_JUNGLEGRASS
  spacing_to_other_terrain_types 3
  land_percent 9
  number_of_clumps 191
  set_avoid_player_start_areas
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
- `DIRT` to `DLC_JUNGLEGRASS`
- `PALM_DESERT` to `JUNGLE`
- the light, with `color_correction CC_JUNGLE` (Definitive Edition only)

I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 335

> **They ask:** It works on one map size and is broken on the others.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   land_percent 9
>   number_of_clumps 12
>   set_scale_by_groups
>   clumping_factor 75
>   spacing_to_other_terrain_types 3
> }
> if HUGE_MAP
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 4
>   land_percent 10
>   spacing_to_other_terrain_types 4
>   set_scale_by_groups
> }
> create_terrain GRASS3 {
>   base_terrain GRASS
>   land_percent 9
>   number_of_clumps 20
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Line 10 opens `if HUGE_MAP`, and no `endif` closes it. On every other size the game skips all that follows.

So it should stand:

```rms
if HUGE_MAP
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 4
  land_percent 10
  spacing_to_other_terrain_types 4
  set_scale_by_groups
}
endif
```

Fiat lux. Generate it and see.

---

### 336

> **They ask:** Can you reskin this to savannah?
>
> ```rms
> <LAND_GENERATION>
> base_terrain SHALLOW
> create_land {
>   terrain_type DEEP_WATER
>   land_percent 1
>   left_border 48
>   right_border 48
>   top_border 48
>   bottom_border 48
>   clumping_factor 100
>   border_fuzziness 100
>   other_zone_avoidance_distance 15
> }
>
> create_player_lands {
>   terrain_type GRASS
>   land_percent 55
>   base_size 9
>   left_border 14
>   right_border 14
>   top_border 14
>   bottom_border 14
>   border_fuzziness 8
>   clumping_factor 10
>   other_zone_avoidance_distance 15
> }
>
> <ELEVATION_GENERATION>
> create_elevation 5 {
>   base_terrain GRASS
>   number_of_tiles 500
>   number_of_clumps 15
>   set_scale_by_size
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain BAMBOO {
>   base_terrain GRASS
>   land_percent 8
>   number_of_clumps 20
>   set_scale_by_groups
>   clumping_factor 100
>   height_limits 0 0
>   set_avoid_player_start_areas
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

**Vitruvius:** Dry grass and acacias, and the same bones. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain SHALLOW
create_land {
  terrain_type DEEP_WATER
  land_percent 1
  left_border 48
  right_border 48
  top_border 48
  bottom_border 48
  clumping_factor 100
  border_fuzziness 100
  other_zone_avoidance_distance 15
}

create_player_lands {
  terrain_type DLC_SAVANNAH
  land_percent 55
  base_size 9
  left_border 14
  right_border 14
  top_border 14
  bottom_border 14
  border_fuzziness 8
  clumping_factor 10
  other_zone_avoidance_distance 15
}

<ELEVATION_GENERATION>
create_elevation 5 {
  base_terrain DLC_SAVANNAH
  number_of_tiles 500
  number_of_clumps 15
  set_scale_by_size
  set_scale_by_groups
}

<TERRAIN_GENERATION>
color_correction CC_SAVANNAH
create_terrain DLC_ACACIAFOREST {
  base_terrain DLC_SAVANNAH
  land_percent 8
  number_of_clumps 20
  set_scale_by_groups
  clumping_factor 100
  height_limits 0 0
  set_avoid_player_start_areas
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
- `GRASS` to `DLC_SAVANNAH`
- `BAMBOO` to `DLC_ACACIAFOREST`
- the light, with `color_correction CC_SAVANNAH` (Definitive Edition only)

I left `DEEP_WATER` and `SHALLOW` alone. Generate it once and see whether the new colours please you.

---

### 337

> **They ask:** no towns, no villagers, no gold at home. help
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   terrain_type GRASS
>   land_percent 30
>   base_size 13
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   left_border 0
>   right_border 0
>   top_border 0
>   bottom_border 0
>   land_id 1
> }
>
> create_land {
>   terrain_type GRASS
>   land_percent 1
>   base_size 3
>   left_border 25
>   right_border 25
>   top_border 25
>   bottom_border 25
>   border_fuzziness 15
>   clumping_factor 11
>   other_zone_avoidance_distance 7
>   land_id 20
> }
>
> create_land {
>   terrain_type GRASS
>   land_percent 1
>   base_size 3
>   left_border 25
>   right_border 25
>   top_border 25
>   bottom_border 25
>   border_fuzziness 15
>   clumping_factor 11
>   other_zone_avoidance_distance 7
>   land_id 21
> }
>
> create_land {
>   terrain_type GRASS
>   land_percent 2
>   base_size 3
>   top_border 80
>   right_border 50
>   border_fuzziness 15
>   clumping_factor 11
>   other_zone_avoidance_distance 7
>   land_id 22
> }
>
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain WATER
>   number_of_clumps 15
>   number_of_tiles 4000
>   set_scale_by_groups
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
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
> }
> ```

**Vitruvius:** The line `land_id 1` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player for `set_place_for_every_player`, and every object placed in that way is lost. Use `land_id` only in `create_land`.

So it should stand:

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 30
  base_size 13
  border_fuzziness 15
  clumping_factor 15
  other_zone_avoidance_distance 9
  left_border 0
  right_border 0
  top_border 0
  bottom_border 0
}
```

Try it in the game before you trust it; I can only read.

---

### 338

> **They ask:** I am casting a game on this map. Give me the facts.
>
> > *[Map of 3,635 characters, whole in the lesson itself.]*

**Vitruvius:** So stands the land, as the script orders it.

- **The land:** desert everywhere; one desert land of 50 percent for each player; a grass 2 land of 25 percent as land 3
- **Woods:** palm desert of 5 percent in 100 clumps on desert, jungle of 3 percent in 20 clumps on grass 2
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 5 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 12 to 22 tiles from the town; 2 groups of 6 gold for each player, 12 to 18 tiles from the town; 2 groups of 4 stone for each player, 12 to 18 tiles from the town; 6 berries for each player, 8 to 18 tiles from the town
- **Out in the field:** 5 groups of 5 gold, at least 30 tiles from the towns; 4 groups of 5 stone, at least 30 tiles from the towns; 5 relics, each apart, at least 25 tiles from the towns
- **Beasts and the rest:** 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 19 dorado, more on larger maps; 1 tuna; 1 snapper; 6 marlin, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 339

> **They ask:** I think I mixed something up when I copied pieces together.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   land_percent 18
>   number_of_clumps 35
>   clumping_factor 25
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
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
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object GOLD {
>   land_percent 10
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
> create_object MARLIN1 {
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
> create_object DORADO {
>   number_of_objects 19
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> ```

**Vitruvius:** Line 43, `land_percent 10`, stands inside `create_object`, where it has no meaning. That word belongs inside `create_land`, `create_player_lands` or `create_terrain`. I took it out.

Put this in its place:

```rms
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

I have read it, not played it: generate it once and look.

---

### 340

> **They ask:** How many berry bushes are on this map with 8 players?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object TURKEY {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 20
>   terrain_to_place_on GRASS2
> }
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 11
>   min_distance_group_placement 6
> }
> create_object FORAGE {
>   number_of_objects 5
>   number_of_groups 1
>   set_tight_grouping
>   group_placement_radius 4
>   set_gaia_object_only
>   set_place_for_every_player
>   terrain_to_place_on GRASS2
>   min_distance_to_players 10
>   max_distance_to_players 20
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 10
> }
> create_object DEER {
>   number_of_objects 5
>   number_of_groups 1
>   set_place_for_every_player
>   set_gaia_object_only
>   set_loose_grouping
>   terrain_to_place_on GRASS2
>   min_distance_group_placement 3
>   min_distance_to_players 10
>   max_distance_to_players 20
>   temp_min_distance_group_placement 15
> }
> ```

**Vitruvius:** **88 berry bushes** with 8 players, if the game finds room for all of them.

- 6, for each of 8 players: 6 × 8 = 48
- 5, for each of 8 players: 5 × 8 = 40

Together: 88.

---

### 341

> **They ask:** Can you reskin this to savannah?
>
> ```rms
> <LAND_GENERATION>
> base_terrain BEACH
> create_player_lands {
>   terrain_type DIRT
>   land_percent 15
>   top_border 5
>   bottom_border 5
>   right_border 5
>   left_border 5
> }
>
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain BEACH
>   number_of_tiles 3600
>   number_of_clumps 32
> }
>
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DIRT
>   land_percent 15
>   number_of_clumps 32
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 2
> }
> create_terrain DIRT {
>   base_terrain BEACH
>   land_percent 35
>   number_of_clumps 32
>   set_scale_by_groups
>   height_limits 0 0
> }
> create_terrain WATER {
>   base_terrain BEACH
>   land_percent 2
>   number_of_clumps 12
>   set_scale_by_groups
>   height_limits 0 0
>   set_flat_terrain_only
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

**Vitruvius:** Dry grass and acacias, and the same bones. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain BEACH
create_player_lands {
  terrain_type DLC_SAVANNAH
  land_percent 15
  top_border 5
  bottom_border 5
  right_border 5
  left_border 5
}

<ELEVATION_GENERATION>
create_elevation 7 {
  base_terrain BEACH
  number_of_tiles 3600
  number_of_clumps 32
}

<TERRAIN_GENERATION>
color_correction CC_SAVANNAH
create_terrain DLC_ACACIAFOREST {
  base_terrain DLC_SAVANNAH
  land_percent 15
  number_of_clumps 32
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 2
}
create_terrain DLC_SAVANNAH {
  base_terrain BEACH
  land_percent 35
  number_of_clumps 32
  set_scale_by_groups
  height_limits 0 0
}
create_terrain WATER {
  base_terrain BEACH
  land_percent 2
  number_of_clumps 12
  set_scale_by_groups
  height_limits 0 0
  set_flat_terrain_only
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
- `DIRT` to `DLC_SAVANNAH`
- `PALM_DESERT` to `DLC_ACACIAFOREST`
- the light, with `color_correction CC_SAVANNAH` (Definitive Edition only)

I left `BEACH` and `WATER` alone. Generate it once and see whether the new colours please you.

---

### 342

> **They ask:** My random number is not random.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   terrain_type GRASS2
>   land_percent 10
>   border_fuzziness 100
>   base_size 7
>   bottom_border 5
>   top_border 5
>   left_border 5
>   right_border 5
>   set_zone_by_team
>   other_zone_avoidance_distance 8
> }
>
> <OBJECTS_GENERATION>
> create_object DEER {
>   number_of_objects 8
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 16
> }
> create_object GOLD {
>   number_of_groups 1
>   number_of_objects rnd(1, 4)
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 1
>   max_distance_to_other_zones 1
> }
> create_object STONE {
>   number_of_groups 1
>   number_of_objects 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 1
>   max_distance_to_other_zones 1
> }
> ```

**Vitruvius:** In `create_object GOLD` there is a space inside `rnd(1, 4)`. The game splits words at every space, so it must be written in one piece: `rnd(1,4)`.

The mended piece:

```rms
create_object GOLD {
  number_of_groups 1
  number_of_objects rnd(1,4)
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 1
  max_distance_to_other_zones 1
}
```

Fiat lux. Generate it and see.

---

### 343

> **They ask:** Explain this script to me like I have never seen one.
>
> > *[Map of 3,701 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **Woods:** forest of 10 percent in 100 clumps on grass
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 344

> **They ask:** Nobody has a Town Center any more! I only gave the lands a number.
>
> > *[Map of 3,121 characters, whole in the lesson itself.]*

**Vitruvius:** The line `land_id 1` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player for `set_place_for_every_player`, and every object placed in that way is lost. Use `land_id` only in `create_land`.

This piece mended, and the rest can stay as it is:

```rms
create_player_lands {
  terrain_type DIRT
  land_percent 30
  base_size 14
  border_fuzziness 15
  clumping_factor 15
  other_zone_avoidance_distance 10
}
```

I have read it, not played it: generate it once and look.

---

### 345

> **They ask:** 6 players. How many stone mines in all?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER {
>   number_of_objects 3
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 11
>   max_distance_to_players 13
>   temp_min_distance_group_placement 15
>   terrain_to_place_on GRASS2
> }
> create_object DEER {
>   number_of_objects 3
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 18
>   temp_min_distance_group_placement 15
>   terrain_to_place_on GRASS2
> }
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 11
>   min_distance_group_placement 4
>   terrain_to_place_on GRASS2
> }
> create_object STONE {
>   number_of_objects 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 14
>   temp_min_distance_group_placement 10
>   min_distance_group_placement 3
>   terrain_to_place_on GRASS2
> }
> create_object STONE {
>   number_of_objects 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 18
>   temp_min_distance_group_placement 10
>   min_distance_group_placement 3
>   terrain_to_place_on GRASS2
> }
> ```

**Vitruvius:** **24 stone mines** with 6 players, if the game finds room for all of them.

- 2, for each of 6 players: 2 × 6 = 12
- 2, for each of 6 players: 2 × 6 = 12

Together: 24.

---

### 346

> **They ask:** I see no boars on my map, and nobody tells me why.
>
> > *[Map of 3,058 characters, whole in the lesson itself.]*

**Vitruvius:** Look at `create_object BOAR`: `min_distance_to_players 17` is larger than `max_distance_to_players 14`. No tile lies both beyond 17 and within 14, so nothing is placed. The two numbers have changed places.

Put this in its place:

```rms
create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 17
}
```

I have read it, not played it: generate it once and look.

---

### 347

> **They ask:** I think I mixed something up when I copied pieces together.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LEAVES {
>   base_terrain GRASS2
>   number_of_clumps 10
>   spacing_to_other_terrain_types 2
>   land_percent 40
> }
> create_terrain WATER {
>   base_terrain SHALLOW
>   number_of_clumps 25
>   spacing_to_other_terrain_types 2
>   land_percent 5
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object GOLD {
>   land_percent 10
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
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 5
>   set_gaia_object_only
> }
> ```

**Vitruvius:** Line 22, `land_percent 10`, stands inside `create_object`, where it has no meaning. That word belongs inside `create_land`, `create_player_lands` or `create_terrain`. I took it out.

Put this in its place:

```rms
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

The checker is content with it now. Let the game have the last word.

---

### 348

> **They ask:** Nobody has a Town Center any more! I only gave the lands a number.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   terrain_type ISLAND
>   number_of_tiles 1
>   base_size 4
>   border_fuzziness 100
>   clumping_factor 15
>   other_zone_avoidance_distance 8
>   left_border 12
>   right_border 12
>   top_border 12
>   bottom_border 12
>   land_id 1
> }
>
> <OBJECTS_GENERATION>
> create_object TRANSPORT_SHIP {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 9
> }
> create_object OAKTREE {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 3
>   max_distance_to_players 5
> }
> create_object HAWK {
>   number_of_objects 4
> }
> create_object SHORE_FISH {
>   number_of_objects 50
>   set_scaling_to_player_number
>   temp_min_distance_group_placement 5
> }
> create_object SNAPPER {
>   number_of_objects 100
>   max_distance_to_other_zones 2
>   temp_min_distance_group_placement 6
> }
> ```

**Vitruvius:** The line `land_id 1` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player for `set_place_for_every_player`, and every object placed in that way is lost. Use `land_id` only in `create_land`.

So it should stand:

```rms
create_player_lands {
  terrain_type ISLAND
  number_of_tiles 1
  base_size 4
  border_fuzziness 100
  clumping_factor 15
  other_zone_avoidance_distance 8
  left_border 12
  right_border 12
  top_border 12
  bottom_border 12
}
```

I have read it, not played it: generate it once and look.

---

### 349

> **They ask:** No gold at all since I changed the ground it lies on.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain GRASS
>   number_of_clumps 20
>   number_of_tiles 1600
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 12
>   number_of_clumps 10
>   set_scale_by_groups
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 10
>   spacing_to_other_terrain_types 2
>   land_percent 25
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 6
>   spacing_to_other_terrain_types 3
>   land_percent 9
> }
>
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_groups 12
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 25
>   terrain_to_place_on ROAD
> }
> create_object STONE {
>   number_of_groups 9
>   number_of_objects 3
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 15
>   terrain_to_place_on GRASS
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** `create_object GOLD` asks for `terrain_to_place_on ROAD`, and resources cannot stand on a road. So the game finds no place and lays nothing. I put it on `GRASS`. If you want it beside a road, lay the road through that ground.

This piece mended, and the rest can stay as it is:

```rms
create_object GOLD {
  number_of_groups 12
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 25
  terrain_to_place_on GRASS
}
```

I have read it, not played it: generate it once and look.

---

### 350

> **They ask:** I want the stone on the road, but there is none.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 4 {
>   base_terrain GRASS
>   number_of_clumps 10
>   number_of_tiles 1000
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
>   min_distance_to_players 14
>   max_distance_to_players 21
>   min_distance_group_placement 3
> }
> create_object DEER {
>   number_of_objects 4
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 20
> }
> create_object BOAR {
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 20
>   min_distance_group_placement 3
> }
> create_object BOAR {
>   number_of_objects 1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 20
>   min_distance_group_placement 3
> }
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 5
> }
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 15
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 24
>   max_distance_to_players 32
>   min_distance_group_placement 9
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_objects 3
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 20
>   min_distance_group_placement 12
>   terrain_to_place_on GRASS
> }
> create_object STONE {
>   number_of_objects 3
>   number_of_groups 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 20
>   min_distance_group_placement 12
>   terrain_to_place_on ROAD
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** `create_object STONE` asks for `terrain_to_place_on ROAD`, and resources cannot stand on a road. So the game finds no place and lays nothing. I put it on `GRASS`. If you want it beside a road, lay the road through that ground.

This piece mended, and the rest can stay as it is:

```rms
create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_scaling_to_map_size
  temp_min_distance_group_placement 20
  min_distance_group_placement 12
  terrain_to_place_on GRASS
}
```

The checker is content with it now. Let the game have the last word.

---

### 351

> **They ask:** Count the gold mines for me, we are 6.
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
> }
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

**Vitruvius:** **66 gold mines** with 6 players, if the game finds room for all of them.

- 7, for each of 6 players: 7 × 6 = 42
- 4, for each of 6 players: 4 × 6 = 24

Together: 66.

---

### 352

> **They ask:** I only added a comment, and now the rest is gone!
>
> > *[Map of 3,064 characters, whole in the lesson itself.]*

**Vitruvius:** The remark that begins on line 29 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

This piece mended, and the rest can stay as it is:

```rms
/* do not touch */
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

### 353

> **They ask:** I ask for berries for every player, and I get nothing.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   number_of_clumps 40
>   spacing_to_other_terrain_types 5
>   land_percent 2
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
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 6
> }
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

I have read it, not played it: generate it once and look.

---

### 354

> **They ask:** The game gives no error, but something is not obeyed.
>
> > *[Map of 3,435 characters, whole in the lesson itself.]*

**Vitruvius:** On line 43 stands `max_distnce_to_players`, which is no command. The name is `max_distance_to_players`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

So it should stand:

```rms
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

Try it in the game before you trust it; I can only read.

---

[Next page](doctor_v1_16.md)
