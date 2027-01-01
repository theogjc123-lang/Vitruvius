# The map doctor: mended, explained, counted, and given a new look, page 19 of 19

### 426

> **They ask:** Red leaves and brown ground, but play it exactly as before.
>
> ```rms
> <LAND_GENERATION>
> base_terrain SNOW
> create_player_lands {
>   terrain_type SNOW
>   land_percent 30
>   base_size 12
>   other_zone_avoidance_distance 10
>   zone 1
> }
>
> create_land {
>   terrain_type ICE
>   land_percent 60
>   left_border 18
>   right_border 18
>   top_border 18
>   bottom_border 18
>   other_zone_avoidance_distance 5
>   zone 16
> }
>
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain SNOW
>   number_of_clumps 12
>   number_of_tiles 1200
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain SNOW_FOREST {
>   base_terrain SNOW
>   spacing_to_other_terrain_types 4
>   land_percent 9
>   number_of_clumps 12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 27
>   max_distance_to_players 33
>   min_distance_group_placement 9
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_objects 3
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 45
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 18
>   min_distance_group_placement 12
> }
> create_object STONE {
>   number_of_objects 3
>   number_of_groups 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 45
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 20
>   min_distance_group_placement 12
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 22
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 15
>   terrain_to_place_on ICE
> }
> create_object SNOWPINETREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> create_object SNOWPINETREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
> create_object SNOWPINETREE {
>   number_of_objects 30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
> }
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 32
>   max_distance_to_players 45
>   temp_min_distance_group_placement 10
> }
> create_object WOLF {
>   number_of_groups 2
>   number_of_objects 1
>   set_loose_grouping
>   set_scaling_to_map_size
>   set_gaia_object_only
>   temp_min_distance_group_placement 10
>   min_distance_to_players 40
> }
> ```

**Vitruvius:** The leaves have turned. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain LEAVES
create_player_lands {
  terrain_type LEAVES
  land_percent 30
  base_size 12
  other_zone_avoidance_distance 10
  zone 1
}

create_land {
  terrain_type ICE
  land_percent 60
  left_border 18
  right_border 18
  top_border 18
  bottom_border 18
  other_zone_avoidance_distance 5
  zone 16
}

<ELEVATION_GENERATION>
create_elevation 7 {
  base_terrain LEAVES
  number_of_clumps 12
  number_of_tiles 1200
  set_scale_by_groups
  set_scale_by_size
}

<TERRAIN_GENERATION>
color_correction CC_AUTUMN
create_terrain DLC_FORESTAUTUMN {
  base_terrain LEAVES
  spacing_to_other_terrain_types 4
  land_percent 9
  number_of_clumps 12
  set_avoid_player_start_areas
  set_scale_by_groups
}

<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 27
  max_distance_to_players 33
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 45
  set_scaling_to_map_size
  temp_min_distance_group_placement 18
  min_distance_group_placement 12
}
create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 45
  set_scaling_to_map_size
  temp_min_distance_group_placement 20
  min_distance_group_placement 12
}
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  min_distance_group_placement 5
  temp_min_distance_group_placement 15
  terrain_to_place_on ICE
}
create_object DLC_AUTUMNTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}
create_object DLC_AUTUMNTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}
create_object DLC_AUTUMNTREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 32
  max_distance_to_players 45
  temp_min_distance_group_placement 10
}
create_object WOLF {
  number_of_groups 2
  number_of_objects 1
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 10
  min_distance_to_players 40
}
```

What I changed:
- `SNOW` to `LEAVES`
- `SNOW_FOREST` to `DLC_FORESTAUTUMN`
- `SNOWPINETREE` to `DLC_AUTUMNTREE`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I left `ICE` alone. Generate it once and see whether the new colours please you.

---

### 427

> **They ask:** I get the wrong terrain in one place.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   terrain_type DIRT
>   land_percent 15
>   base_size 9
>   border_fuzziness 7
>   other_zone_avoidance_distance 7
>   clumping_factor 15
> }
>
> create_land {
>   terrain_type DIRT
>   land_percent 40
>   border_fuzziness 10
>   other_zone_avoidance_distance 10
>   land_id 21
>   left_border 13
>   right_border 10
>   top_border 13
>   bottom_border 10
> }
>
> <TERRAIN_GENERATION>
> create_terrain MED_WATR {
>   base_terrain WATER
>   number_of_clumps 10
>   spacing_to_other_terrain_types 2
>   land_percent 60
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 6
>   spacing_to_other_terrain_types 5
>   land_percent 10
> }
> create_terrain DESERT {
>   base_terrain DIRT
>   number_of_clumps 8
>   spacing_to_other_terrain_types 0
>   land_percent 8
>   set_scale_by_size
> }
> create_terrain DIRT3 {
>   base_terrain DIRT
>   number_of_clumps 24
>   spacing_to_other_terrain_types 0
>   land_percent 2
>   set_scale_by_size
> }
> create_terrain GRASS3 {
>   base_terrain DIRT
>   number_of_clumps 30
>   spacing_to_other_terrain_types 0
>   land_percent 2
>   set_scale_by_size
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
>   place_on_specific_land_id 21
> }
> ```

**Vitruvius:** On line 25 the ground is called `MED_WATR`. There is no such terrain; the name is `MED_WATER`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

This piece mended, and the rest can stay as it is:

```rms
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 10
  spacing_to_other_terrain_types 2
  land_percent 60
}
```

I have read it, not played it: generate it once and look.

---

### 428

> **They ask:** An African savannah look for this one, with the same numbers.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_land {
>   terrain_type GRASS2
>   land_percent 60
>   base_size 10
>   left_border 18
>   right_border 18
>   top_border 18
>   bottom_border 18
>   zone 1
> }
>
> create_player_lands {
>   terrain_type GRASS
>   land_percent 20
>   base_size 12
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
>   border_fuzziness 1
>   other_zone_avoidance_distance 30
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain GRASS2
>   spacing_to_other_terrain_types 5
>   land_percent 1
>   number_of_clumps 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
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
  land_percent 60
  base_size 10
  left_border 18
  right_border 18
  top_border 18
  bottom_border 18
  zone 1
}

create_player_lands {
  terrain_type DLC_DRYGRASS
  land_percent 20
  base_size 12
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  border_fuzziness 1
  other_zone_avoidance_distance 30
}

<TERRAIN_GENERATION>
color_correction CC_SAVANNAH
create_terrain DLC_ACACIAFOREST {
  base_terrain DLC_SAVANNAH
  spacing_to_other_terrain_types 5
  land_percent 1
  number_of_clumps 3
  set_avoid_player_start_areas
  set_scale_by_groups
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  number_of_groups 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
create_object GOLD {
  number_of_objects 4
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
- `GRASS2` to `DLC_SAVANNAH`
- `GRASS` to `DLC_DRYGRASS`
- `PINE_FOREST` to `DLC_ACACIAFOREST`
- the light, with `color_correction CC_SAVANNAH` (Definitive Edition only)

I left `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 429

> **They ask:** My map is suddenly empty after one point.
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
> create_object DORADO {
>   number_of_objects 16
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> /* tournament version
> create_object TUNA {
>   number_of_objects 16
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   number_of_objects 16
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN2 {
>   number_of_objects 6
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
> create_object OAK_FOREST_TREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** The remark that begins on line 68 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

Put this in its place:

```rms
/* tournament version */
create_object TUNA {
  number_of_objects 16
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 4
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 430

> **They ask:** On some sizes half of it is gone.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DESERT
>   spacing_to_other_terrain_types 8
>   land_percent 7
>   number_of_clumps 9
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> if TINY_MAP
> create_terrain PALM_DESERT {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 1
>   land_percent 1
>   number_of_clumps 8
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players 30
>   max_distance_to_players 40
> }
> create_object PALMTREE {
>   terrain_to_place_on DIRT
>   number_of_objects 20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 10
> }
> create_object HAWK {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** Line 10 opens `if TINY_MAP`, and no `endif` closes it. On every other size the game skips all that follows.

This piece mended, and the rest can stay as it is:

```rms
if TINY_MAP
create_terrain PALM_DESERT {
  base_terrain DIRT
  spacing_to_other_terrain_types 1
  land_percent 1
  number_of_clumps 8
  set_avoid_player_start_areas
  set_scale_by_groups
}
endif
```

Only the game can confirm it, so generate the map two or three times.

---

### 431

> **They ask:** My random number is not random.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_land {
>   terrain_type WATER
>   land_percent 30
>   left_border 25
>   right_border 25
>   top_border 25
>   bottom_border 25
>   border_fuzziness 15
>   clumping_factor 11
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   land_percent 10
>   number_of_clumps 9
>   clumping_factor 25
>   spacing_to_other_terrain_types 3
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
>   number_of_objects rnd(2, 5)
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
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 3
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> ```

**Vitruvius:** In `create_object GOLD` there is a space inside `rnd(2, 5)`. The game splits words at every space, so it must be written in one piece: `rnd(2,5)`.

Put this in its place:

```rms
create_object GOLD {
  number_of_groups 3
  number_of_objects rnd(2,5)
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 432

> **They ask:** what is on this map??
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 5 {
>   base_terrain GRASS2
>   number_of_clumps 15
>   number_of_tiles 4000
>   set_scale_by_groups
>   set_scale_by_size
> }
> create_elevation 3 {
>   base_terrain LEAVES
>   number_of_clumps 20
>   number_of_tiles 1700
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS2
>   land_percent 18
>   number_of_clumps 23
>   set_scale_by_groups
>   set_avoid_player_start_areas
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
> create_object RELIC {
>   number_of_objects 8
>   set_gaia_object_only
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
>   min_distance_group_placement 10
> }
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 30
>   max_distance_to_players 40
> }
> create_object TREE_F {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 6
> }
> create_object TREE_F {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 10
> }
> create_object TREE_F {
>   number_of_objects 50
>   set_gaia_object_only
>   terrain_to_place_on GRASS2
> }
> create_object GRAVE {
>   number_of_groups 110
>   number_of_objects 6
>   set_loose_grouping
>   set_gaia_object_only
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
> }
> create_object SKELETON {
>   number_of_groups 90
>   number_of_objects 6
>   set_loose_grouping
>   set_gaia_object_only
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** Here is what the script lays down.

- **Hills:** 15 hills of up to 5 steps on grass 2, more on larger maps; 20 hills of up to 3 steps on leaves, more on larger maps
- **Woods:** forest of 18 percent in 23 clumps on grass 2
- **Near home:** 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
- **Out in the field:** 8 relics on leaves, more on larger maps
- **Beasts and the rest:** 2 wolves for each player, 30 to 40 tiles from the town; 3 tree f for each player, 4 to 6 tiles from the town; 2 tree f for each player, 8 to 10 tiles from the town; 50 tree f on grass 2; 110 groups of 6 grave on leaves, more on larger maps; 90 groups of 6 skeleton on leaves, more on larger maps

This script lays no second gold in the field, so guard the home mine well. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 433

> **They ask:** why does this not work
>
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
> create_land {
>   terrain_type WATER
>   land_percent 80
>   left_border 15
>   right_border 20
>   top_border 15
>   bottom_border 20
>   border_fuzziness 40
>   other_zone_avoidance_distance 2
>   zone 16
> }
>
> create_player_lands {
>   terrain_type DIRT
>   land_percent 30
>   base_size 7
>   zone 1
>   other_zone_avoidance_distance 5
>   border_fuzziness 10
> }
>
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 5
>   land_percent 9
>   number_of_clumps 12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 3
>   land_percent 1
>   number_of_clumps 3
>   set_avoid_player_start_areas
>   set_scale_by_grups
> }
>
> <OBJECTS_GENERATION>
> create_object MACAW {
>   number_of_objects 6
> }
> ```

**Vitruvius:** On line 39 stands `set_scale_by_grups`, which is no command. The name is `set_scale_by_groups`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

This piece mended, and the rest can stay as it is:

```rms
create_terrain FOREST {
  base_terrain GRASS
  spacing_to_other_terrain_types 3
  land_percent 1
  number_of_clumps 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

I have read it, not played it: generate it once and look.

---

### 434

> **They ask:** The players get no boars near home. Why not?
>
> ```rms
> <LAND_GENERATION>
> base_terrain DESERT
> create_player_lands {
>   terrain_type DESERT
>   land_percent 50
>   base_size 15
>   border_fuzziness 20
>   clumping_factor 20
>   set_zone_randomly
>   other_zone_avoidance_distance 5
> }
>
> create_land {
>   terrain_type WATER
>   land_percent 5
>   border_fuzziness 10
>   clumping_factor 20
>   land_id 3
>   left_border 35
>   right_border 35
>   top_border 35
>   bottom_border 35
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
> ```

**Vitruvius:** In `create_object BOAR` the line `set_gaia_object_only` is missing. No player can own boars, so `set_place_for_every_player` alone is not enough: the two lines go together.

So it should stand:

```rms
create_object BOAR {
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 435

> **They ask:** Is every line here in its right place?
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
>   max_distance_to_players 7
> }
> create_object SCOUT {
>   number_of_objects 1
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 9
> }
> create_object SHEEP {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 10
> }
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 25
>   min_distance_group_placement 3
> }
> create_object DEER {
>   number_of_objects 4
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 18
>   max_distance_to_players 23
> }
> create_object BOAR {
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 21
>   min_distance_group_placement 3
> }
> create_object BOAR {
>   number_of_objects 1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 21
>   min_distance_group_placement 3
> }
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 11
>   max_distance_to_players 12
>   min_distance_group_placement 5
> }
> create_object GOLD {
>   number_of_objects 8
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 16
>   min_distance_group_placement 8
>   max_distance_to_other_zones 7
> }
> create_object OAKTREE {
>   land_percent 10
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> create_object OAKTREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
> create_object OAKTREE {
>   number_of_objects 25
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 20
> }
> create_object WOLF {
>   number_of_groups 3
>   number_of_objects 1
>   set_loose_grouping
>   set_scaling_to_map_size
>   set_gaia_object_only
>   temp_min_distance_group_placement 18
>   min_distance_to_players 36
> }
> create_object DORADO {
>   number_of_objects 10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 3
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   number_of_objects 10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 3
>   min_distance_group_placement 4
> }
> ```

**Vitruvius:** Line 85, `land_percent 10`, stands inside `create_object`, where it has no meaning. That word belongs inside `create_land`, `create_player_lands` or `create_terrain`. I took it out.

The mended piece:

```rms
create_object OAKTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}
```

Fiat lux. Generate it and see.

---

### 436

> **They ask:** Count the boars for me, we are 2.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 27
>   min_distance_group_placement 3
> }
> create_object DEER {
>   number_of_objects 4
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 18
>   max_distance_to_players 24
> }
> create_object BOAR {
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 21
>   min_distance_group_placement 3
> }
> create_object BOAR {
>   number_of_objects 1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
>   min_distance_group_placement 3
> }
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 11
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
>   max_distance_to_players 16
>   min_distance_group_placement 8
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** **4 boars** with 2 players, if the game finds room for all of them.

- 1, for each of 2 players: 1 × 2 = 2
- 1, for each of 2 players: 1 × 2 = 2

Together: 4.

---

### 437

> **They ask:** I am casting a game on this map. Give me the facts.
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

**Vitruvius:** Here is what the script lays down.

- **The land:** dirt everywhere; one dirt land of 25 percent for each player
- **Hills:** 20 hills of up to 7 steps on dirt, more on larger maps
- **Woods:** palm desert of 12 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on dirt
- **Near home:** 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; another 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town
- **Out in the field:** 5 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 16 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 438

> **They ask:** Can you reskin this to savannah?
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS2
>   land_percent 52
>   base_size 8
>   left_border 8
>   top_border 8
>   right_border 8
>   border_fuzziness 15
>   zone 1
>   other_zone_avoidance_distance 7
>   clumping_factor 15
> }
>
> <ELEVATION_GENERATION>
> create_elevation 4 {
>   base_terrain GRASS2
>   number_of_clumps 14
>   number_of_tiles 2000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain GRASS2
>   land_percent 12
>   number_of_clumps 34
>   spacing_to_other_terrain_types 4
>   clumping_factor 25
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 6
>   spacing_to_other_terrain_types 3
>   land_percent 40
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 6
>   spacing_to_other_terrain_types 5
>   land_percent 5
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 20
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
> create_terrain MED_WATER {
>   base_terrain DEEP_WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
> create_terrain WATER {
>   base_terrain MED_WATER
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
> create_object HAWK {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> create_object PINETREE {
>   number_of_objects 30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 15
> }
> create_object SALMON {
>   number_of_objects 140
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 7
>   terrain_to_place_on WATER
> }
> create_object SNAPPER {
>   number_of_objects 140
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 7
>   terrain_to_place_on WATER
> }
> create_object SALMON {
>   number_of_objects 140
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 9
>   terrain_to_place_on MED_WATER
> }
> create_object SNAPPER {
>   number_of_objects 140
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 9
>   terrain_to_place_on DEEP_WATER
> }
> ```

**Vitruvius:** Dry grass and acacias, and the same bones. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DLC_SAVANNAH
create_player_lands {
  terrain_type DLC_DRYGRASS
  land_percent 52
  base_size 8
  left_border 8
  top_border 8
  right_border 8
  border_fuzziness 15
  zone 1
  other_zone_avoidance_distance 7
  clumping_factor 15
}

<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain DLC_DRYGRASS
  number_of_clumps 14
  number_of_tiles 2000
  set_scale_by_groups
  set_scale_by_size
}

<TERRAIN_GENERATION>
color_correction CC_SAVANNAH
create_terrain DLC_ACACIAFOREST {
  base_terrain DLC_DRYGRASS
  land_percent 12
  number_of_clumps 34
  spacing_to_other_terrain_types 4
  clumping_factor 25
}
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 3
  land_percent 40
}
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 5
  land_percent 5
}
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 20
  spacing_to_other_terrain_types 1
  land_percent 1
}
create_terrain MED_WATER {
  base_terrain DEEP_WATER
  number_of_clumps 30
  spacing_to_other_terrain_types 1
  land_percent 1
}
create_terrain WATER {
  base_terrain MED_WATER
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
create_object HAWK {
  number_of_objects 6
  set_scaling_to_map_size
}
create_object DLC_ACACIATREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 15
}
create_object SALMON {
  number_of_objects 140
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 7
  terrain_to_place_on WATER
}
create_object SNAPPER {
  number_of_objects 140
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 7
  terrain_to_place_on WATER
}
create_object SALMON {
  number_of_objects 140
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 9
  terrain_to_place_on MED_WATER
}
create_object SNAPPER {
  number_of_objects 140
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 9
  terrain_to_place_on DEEP_WATER
}
```

What I changed:
- `GRASS` to `DLC_SAVANNAH`
- `GRASS2` to `DLC_DRYGRASS`
- `PINE_FOREST` to `DLC_ACACIAFOREST`
- `PINETREE` to `DLC_ACACIATREE`
- the light, with `color_correction CC_SAVANNAH` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER` and `WATER` alone. Generate it once and see whether the new colours please you.

---

### 439

> **They ask:** I am casting a game on this map. Give me the facts.
>
> > *[Map of 4,638 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **The land:** water everywhere; a grass land of 3 percent as land 70
- **Hills:** 14 hills of up to 7 steps on grass, more on larger maps
- **Woods:** forest of 14 percent in 12 clumps
- **Ways between the lands:** a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
- **Near home:** 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
- **Out in the field:** 3 gold on land 70; 3 stone on land 70; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 2 wolves for each player, 30 to 40 tiles from the town; 3 oak trees for each player, 4 to 6 tiles from the town; 20 oak trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 440

> **They ask:** The players get no boars near home. Why not?
>
> > *[Map of 3,899 characters, whole in the lesson itself.]*

**Vitruvius:** In `create_object BOAR` the line `set_gaia_object_only` is missing. No player can own boars, so `set_place_for_every_player` alone is not enough: the two lines go together.

So it should stand:

```rms
create_object BOAR {
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
}
```

Only the game can confirm it, so generate the map two or three times.

---

[Back to the list](README.md)
