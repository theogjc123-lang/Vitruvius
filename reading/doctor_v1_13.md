# The map doctor: mended, explained, counted, and given a new look, page 13 of 15

### 312

> **They ask:** 8 players. How many sheep in all?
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
>   max_distance_to_players 21
> }
> create_object DEER {
>   number_of_objects 4
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 19
> }
> create_object BOAR {
>   number_of_objects 1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 17
> }
> create_object FORAGE {
>   number_of_objects 5
>   number_of_groups 1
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
>   number_of_groups 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   min_distance_group_placement 8
> }
> create_object STONE {
>   number_of_objects 5
>   number_of_groups 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   min_distance_group_placement 8
> }
> ```

**Vitruvius:** **32 sheep** with 8 players, if the game finds room for all of them.

- 2 in each of 2 groups, for each of 8 players: 2 × 2 × 8 = 32

---

### 313

> **They ask:** I love how this plays. Can it be the far north?
>
> ```rms
> <LAND_GENERATION>
> base_terrain DESERT
> create_player_lands {
>   terrain_type DESERT
>   land_percent 50
>   base_size 20
>   border_fuzziness 20
>   clumping_factor 20
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
>   other_zone_avoidance_distance 0
> }
>
> create_land {
>   terrain_type GRASS2
>   land_percent 25
>   border_fuzziness 10
>   clumping_factor 15
>   land_id 3
>   left_border 26
>   right_border 26
>   top_border 26
>   bottom_border 26
> }
>
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DESERT
>   spacing_to_other_terrain_types 5
>   land_percent 5
>   number_of_clumps 100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain JUNGLE {
>   base_terrain GRASS2
>   spacing_to_other_terrain_types 0
>   land_percent 3
>   number_of_clumps 20
> }
>
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_groups 5
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   min_distance_group_placement 20
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_groups 4
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   min_distance_group_placement 20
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
> create_object OAKTREE {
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
> create_object DORADO {
>   number_of_objects 19
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
> }
> create_object SNAPPER {
> }
> create_object MARLIN2 {
>   number_of_objects 6
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 10
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** Hiems venit: winter has come. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain SNOW
create_player_lands {
  terrain_type SNOW
  land_percent 50
  base_size 20
  border_fuzziness 20
  clumping_factor 20
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  other_zone_avoidance_distance 0
}

create_land {
  terrain_type GRASS_SNOW
  land_percent 25
  border_fuzziness 10
  clumping_factor 15
  land_id 3
  left_border 26
  right_border 26
  top_border 26
  bottom_border 26
}

<TERRAIN_GENERATION>
color_correction CC_WINTER
create_terrain SNOW_FOREST {
  base_terrain SNOW
  spacing_to_other_terrain_types 5
  land_percent 5
  number_of_clumps 100
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain SNOW_FOREST {
  base_terrain GRASS_SNOW
  spacing_to_other_terrain_types 0
  land_percent 3
  number_of_clumps 20
}

<OBJECTS_GENERATION>
create_object GOLD {
  number_of_groups 5
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  min_distance_group_placement 20
  max_distance_to_other_zones 7
}
create_object STONE {
  number_of_groups 4
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  min_distance_group_placement 20
  max_distance_to_other_zones 7
}
create_object RELIC {
  number_of_objects 1
  number_of_groups 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
create_object SNOWPINETREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}
create_object SNOWPINETREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}
create_object DORADO {
  number_of_objects 19
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
create_object TUNA {
}
create_object SNAPPER {
}
create_object MARLIN2 {
  number_of_objects 6
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}
```

What I changed:
- `DESERT` to `SNOW`
- `GRASS2` to `GRASS_SNOW`
- `PALM_DESERT` to `SNOW_FOREST`
- `JUNGLE` to `SNOW_FOREST`
- `OAKTREE` to `SNOWPINETREE`
- the light, with `color_correction CC_WINTER` (Definitive Edition only)

I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 314

> **They ask:** No stone at all since I changed the ground it lies on.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WATER {
>   base_terrain PALM_DESERT
>   land_percent 1
>   number_of_clumps 18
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
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
>   terrain_to_place_on DESERT
> }
> create_object GOLD {
>   number_of_groups 6
>   number_of_objects 5
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
>   terrain_to_place_on DESERT
> }
> create_object STONE {
>   number_of_groups 6
>   number_of_objects 4
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 9
>   terrain_to_place_on ROAD
> }
> create_object HAWK {
>   number_of_objects 4
> }
> create_object SHORE_FISH {
>   number_of_objects 200
>   set_scaling_to_map_size
>   set_gaia_object_only
>   resource_delta 100
> }
> ```

**Vitruvius:** `create_object STONE` asks for `terrain_to_place_on ROAD`, and resources cannot stand on a road. So the game finds no place and lays nothing. I put it on `DESERT`. If you want it beside a road, lay the road through that ground.

Put this in its place:

```rms
create_object STONE {
  number_of_groups 6
  number_of_objects 4
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
  terrain_to_place_on DESERT
}
```

Fiat lux. Generate it and see.

---

### 315

> **They ask:** Where is my deer?
>
> ```rms
> <OBJECTS_GENERATION>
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
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object TURKEY {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   group_placement_radius 4
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
> }
> create_object BOAR {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> create_object DEER {
>   number_of_objects 4
>   set_place_for_every_player
>   set_gaia_object_only
>   set_loose_grouping
>   min_distance_to_players 24
>   max_distance_to_players 18
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
>   terrain_to_place_on GRASS
> }
> create_object HAWK {
>   number_of_objects 4
> }
> create_object JAGUAR {
>   number_of_objects 2
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_to_players 30
>   max_distance_to_players 40
> }
> create_object PALM_FOREST_TREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> create_object PALM_FOREST_TREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
> create_object SNAPPER {
>   number_of_objects 100
>   set_gaia_object_only
>   temp_min_distance_group_placement 15
>   set_scaling_to_map_size
> }
> create_object SHORE_FISH {
>   number_of_objects 100
>   set_gaia_object_only
>   temp_min_distance_group_placement 3
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** Look at `create_object DEER`: `min_distance_to_players 24` is larger than `max_distance_to_players 18`. No tile lies both beyond 24 and within 18, so nothing is placed. The two numbers have changed places.

The mended piece:

```rms
create_object DEER {
  number_of_objects 4
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 18
  max_distance_to_players 24
}
```

Fiat lux. Generate it and see.

---

### 316

> **They ask:** no towns, no villagers, no gold at home. help
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS2
>   land_percent 23
>   base_size 10
>   border_fuzziness 20
>   clumping_factor 20
>   other_zone_avoidance_distance 15
>   land_id 1
> }
>
> <TERRAIN_GENERATION>
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 10
>   spacing_to_other_terrain_types 2
>   land_percent 70
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 8
>   spacing_to_other_terrain_types 3
>   land_percent 40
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
>   max_distance_to_other_zones 10
> }
> create_object BOAR {
>   number_of_objects 1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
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
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   min_distance_group_placement 7
>   max_distance_to_other_zones 10
>   max_distance_to_other_zones 10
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
>   max_distance_to_other_zones 10
> }
> create_object SHEEP {
>   number_of_groups 2
>   number_of_objects 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 25
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** The line `land_id 1` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player for `set_place_for_every_player`, and every object placed in that way is lost. Use `land_id` only in `create_land`.

This piece mended, and the rest can stay as it is:

```rms
create_player_lands {
  terrain_type GRASS2
  land_percent 23
  base_size 10
  border_fuzziness 20
  clumping_factor 20
  other_zone_avoidance_distance 15
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 317

> **They ask:** same map but snow everywhere pls
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS2
>   land_percent 35
>   base_size 14
>   border_fuzziness 20
>   clumping_factor 20
>   set_zone_randomly
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS2
>   spacing_to_other_terrain_types 1
>   land_percent 5
>   number_of_clumps 9
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 1
>   land_percent 10
>   number_of_clumps 25
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain GRASS3 {
>   base_terrain GRASS
>   land_percent 10
>   number_of_clumps 40
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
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
> create_object DORADO {
>   number_of_objects 16
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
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
> create_object MARLIN1 {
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
> create_object OAKTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** Hiems venit: winter has come. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain SNOW
create_player_lands {
  terrain_type GRASS_SNOW
  land_percent 35
  base_size 14
  border_fuzziness 20
  clumping_factor 20
  set_zone_randomly
}

<TERRAIN_GENERATION>
color_correction CC_WINTER
create_terrain SNOW_FOREST {
  base_terrain GRASS_SNOW
  spacing_to_other_terrain_types 1
  land_percent 5
  number_of_clumps 9
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain SNOW_FOREST {
  base_terrain SNOW
  spacing_to_other_terrain_types 1
  land_percent 10
  number_of_clumps 25
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain DIRT_SNOW {
  base_terrain SNOW
  land_percent 10
  number_of_clumps 40
  set_scale_by_groups
  set_avoid_player_start_areas
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  number_of_groups 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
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
create_object DORADO {
  number_of_objects 16
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
create_object TUNA {
  number_of_objects 16
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 4
}
create_object SNAPPER {
  number_of_objects 16
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
create_object MARLIN1 {
  number_of_objects 6
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}
create_object SNOWPINETREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}
```

What I changed:
- `GRASS` to `SNOW`
- `GRASS2` to `GRASS_SNOW`
- `GRASS3` to `DIRT_SNOW`
- `FOREST` to `SNOW_FOREST`
- `OAKTREE` to `SNOWPINETREE`
- the light, with `color_correction CC_WINTER` (Definitive Edition only)

Generate it once and see whether the new colours please you.

---

### 318

> **They ask:** 4 players. How many sheep in all?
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
> ```

**Vitruvius:** **24 sheep** with 4 players, if the game finds room for all of them.

- 2, for each of 4 players: 2 × 4 = 8
- 4, for each of 4 players: 4 × 4 = 16

Together: 24.

---

### 319

> **They ask:** 8 players. How many stone mines in all?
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
>   max_distance_to_players 24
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
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 22
> }
> create_object GOLD {
>   number_of_groups 2
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 18
>   min_distance_group_placement 4
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_groups 2
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 18
>   min_distance_group_placement 4
>   max_distance_to_other_zones 7
> }
> create_object FORAGE {
>   number_of_objects 6
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 10
>   min_distance_group_placement 6
> }
> create_object GOLD {
>   number_of_groups 5
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   min_distance_group_placement 20
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_groups 4
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   min_distance_group_placement 20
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
> ```

**Vitruvius:** **84 stone mines** with 8 players, if the game finds room for all of them.

- 4 in each of 2 groups, for each of 8 players: 4 × 2 × 8 = 64
- 5 in each of 4 groups, once for the whole map: 5 × 4 = 20

Together: 84.

---

### 320

> **They ask:** I want the gold on the road, but there is none.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE {
>   number_of_objects 3
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 11
>   min_distance_group_placement 7
> }
> create_object GOLD {
>   number_of_objects 1
>   number_of_groups 1
>   group_placement_radius 1
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 8
>   min_distance_group_placement 5
>   terrain_to_place_on ROAD
> }
> create_object SHEEP {
>   number_of_objects 1
>   number_of_groups 5
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 18
> }
> create_object FORAGE {
>   number_of_objects 7
>   set_tight_grouping
>   group_placement_radius 4
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> create_object DEER {
>   number_of_objects 4
>   number_of_groups 1
>   set_place_for_every_player
>   set_gaia_object_only
>   set_loose_grouping
>   min_distance_to_players 9
>   max_distance_to_players 11
> }
> create_object BOAR {
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 13
> }
> create_object MACAW {
>   number_of_objects 6
> }
> create_object GRAVE {
>   number_of_objects 27
>   set_gaia_object_only
>   set_scaling_to_map_size
>   terrain_to_place_on LEAVES
>   min_distance_group_placement 5
> }
> create_object OAKTREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** `create_object GOLD` asks for `terrain_to_place_on ROAD`, and resources cannot stand on a road. So the game finds no place and lays nothing. I put it on `GRASS3`. If you want it beside a road, lay the road through that ground.

So it should stand:

```rms
create_object GOLD {
  number_of_objects 1
  number_of_groups 1
  group_placement_radius 1
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 8
  min_distance_group_placement 5
  terrain_to_place_on GRASS3
}
```

Fiat lux. Generate it and see.

---

### 321

> **They ask:** Make it a desert map. Same distances, same gold.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DESERT
> create_player_lands {
>   terrain_type DESERT
>   land_percent 50
>   base_size 20
>   border_fuzziness 20
>   clumping_factor 20
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
>   other_zone_avoidance_distance 0
> }
>
> create_land {
>   terrain_type GRASS2
>   land_percent 25
>   border_fuzziness 10
>   clumping_factor 15
>   land_id 3
>   left_border 26
>   right_border 26
>   top_border 26
>   bottom_border 26
> }
>
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DESERT
>   spacing_to_other_terrain_types 5
>   land_percent 5
>   number_of_clumps 100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain JUNGLE {
>   base_terrain GRASS2
>   spacing_to_other_terrain_types 0
>   land_percent 3
>   number_of_clumps 20
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 3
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
> create_object JAGUAR {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players 30
>   max_distance_to_players 40
> }
> create_object JAGUAR {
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
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> create_object PALMTREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
> create_object SHORE_FISH {
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 5
>   set_gaia_object_only
> }
> ```

**Vitruvius:** Sand and palms, and the same game beneath them. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DESERT
create_player_lands {
  terrain_type DESERT
  land_percent 50
  base_size 20
  border_fuzziness 20
  clumping_factor 20
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  other_zone_avoidance_distance 0
}

create_land {
  terrain_type DIRT3
  land_percent 25
  border_fuzziness 10
  clumping_factor 15
  land_id 3
  left_border 26
  right_border 26
  top_border 26
  bottom_border 26
}

<TERRAIN_GENERATION>
color_correction CC_DESERT
create_terrain PALM_DESERT {
  base_terrain DESERT
  spacing_to_other_terrain_types 5
  land_percent 5
  number_of_clumps 100
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain PALM_DESERT {
  base_terrain DIRT3
  spacing_to_other_terrain_types 0
  land_percent 3
  number_of_clumps 20
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  number_of_groups 3
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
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
create_object JAGUAR {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players 30
  max_distance_to_players 40
}
create_object JAGUAR {
  number_of_groups 2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players 40
  max_distance_to_players 120
}
create_object PALMTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}
create_object PALMTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}
```

What I changed:
- `GRASS2` to `DIRT3`
- `JUNGLE` to `PALM_DESERT`
- the light, with `color_correction CC_DESERT` (Definitive Edition only)

Generate it once and see whether the new colours please you.

---

### 322

> **They ask:** I get the wrong terrain in one place.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRAS3
>   land_percent 5
>   base_size 12
>   border_fuzziness 20
>   clumping_factor 10
> }
>
> <OBJECTS_GENERATION>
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
> ```

**Vitruvius:** On line 4 the ground is called `GRAS3`. There is no such terrain; the name is `GRASS3`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

This piece mended, and the rest can stay as it is:

```rms
create_player_lands {
  terrain_type GRASS3
  land_percent 5
  base_size 12
  border_fuzziness 20
  clumping_factor 10
}
```

The checker is content with it now. Let the game have the last word.

---

### 323

> **They ask:** How many boars are on this map with 6 players?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects 7
>   number_of_groups 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 16
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
>   terrain_to_place_on GRASS
> }
> create_object STONE {
>   number_of_objects 5
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
>   terrain_to_place_on GRASS
> }
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 24
>   terrain_to_place_on GRASS
> }
> create_object BOAR {
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 19
> }
> create_object BOAR {
>   number_of_objects 1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 19
> }
> ```

**Vitruvius:** **12 boars** with 6 players, if the game finds room for all of them.

- 1, for each of 6 players: 1 × 6 = 6
- 1, for each of 6 players: 1 × 6 = 6

Together: 12.

---

### 324

> **They ask:** I only added a comment, and now the rest is gone!
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 3 {
>   number_of_clumps 15
>   number_of_tiles 3000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   land_percent 11
>   base_terrain SNOW
>   number_of_clumps 15
>   clumping_factor 25
>   spacing_to_other_terrain_types 2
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
> create_object DORADO {
>   number_of_objects 19
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> /* looks better so
> create_object TUNA {
>   number_of_objects 19
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   number_of_objects 19
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN1 {
>   number_of_objects 7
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
> create_object PINETREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** The remark that begins on line 53 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

The mended piece:

```rms
/* looks better so */
create_object TUNA {
  number_of_objects 19
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 4
}
```

I have read it, not played it: generate it once and look.

---

### 325

> **They ask:** My friend sent me this. What kind of map is it?
>
> > *[Map of 4,752 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **The land:** pine forest everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for each player
- **Woods:** pine forest of 1 percent in 3 clumps on grass 2
- **Ways between the lands:** a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, forest becomes grass, pine forest becomes grass, bamboo becomes grass
- **Near home:** 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
- **Out in the field:** 5 relics on grass 2; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 2 wolves for each player, 30 to 40 tiles from the town; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 6 hawks, more on larger maps; 3 groups of 2 wolves, more on larger maps, 40 to 120 tiles from the town; 30 pine trees, more on larger maps, at least 8 tiles from the towns

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 326

> **They ask:** My friend sent me this. What kind of map is it?
>
> > *[Map of 3,834 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **The land:** dirt everywhere; one dirt land of 25 percent for each player
- **Hills:** 20 hills of up to 7 steps on dirt, more on larger maps
- **Woods:** palm desert of 12 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on dirt
- **Near home:** 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 2 wolves for each player, 30 to 40 tiles from the town; 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 6 hawks, more on larger maps; 3 groups of 2 wolves, more on larger maps, 40 to 120 tiles from the town; 30 palm trees, more on larger maps, at least 8 tiles from the towns

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 327

> **They ask:** My map is suddenly empty after one point.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> /* do not touch
> create_land {
>   terrain_type WATER
>   land_percent 85
>   left_border 10
>   right_border 10
>   top_border 10
>   bottom_border 10
>   border_fuzziness 40
>   base_size 7
>   zone 16
> }
>
> create_land {
>   terrain_type GRASS2
>   land_percent 5
>   left_border 25
>   right_border 25
>   top_border 25
>   bottom_border 25
>   other_zone_avoidance_distance 10
>   zone 15
> }
>
> create_player_lands {
>   terrain_type GRASS
>   land_percent 50
>   base_size 9
>   other_zone_avoidance_distance 7
> }
>
> <OBJECTS_GENERATION>
> create_object WOLF {
>   terrain_to_place_on GRASS2
>   number_of_objects 4
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
> }
> create_object SALMON {
>   number_of_objects 25
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
> }
> create_object SHORE_FISH {
>   number_of_objects 25
>   set_scaling_to_map_size
>   min_distance_group_placement 3
>   set_gaia_object_only
> }
> create_object PINETREE {
>   number_of_objects 30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
> }
> ```

**Vitruvius:** The remark that begins on line 3 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

This piece mended, and the rest can stay as it is:

```rms
/* do not touch */
create_land {
  terrain_type WATER
  land_percent 85
  left_border 10
  right_border 10
  top_border 10
  bottom_border 10
  border_fuzziness 40
  base_size 7
  zone 16
}
```

Try it in the game before you trust it; I can only read.

---

### 328

> **They ask:** What does this map give each player? No code please.
>
> > *[Map of 3,601 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **The land:** water everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for each player
- **Woods:** pine forest of 1 percent in 3 clumps on grass 2
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; another 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town
- **Out in the field:** 6 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 4 macaw; 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin, more on larger maps; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 16 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 329

> **They ask:** 2 players. How many gold mines in all?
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
>   number_of_objects 1
>   number_of_groups 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
>   terrain_to_place_on SHALLOW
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

**Vitruvius:** **22 gold mines** with 2 players, if the game finds room for all of them.

- 7, for each of 2 players: 7 × 2 = 14
- 4, for each of 2 players: 4 × 2 = 8

Together: 22.

---

### 330

> **They ask:** It loads, but it looks nothing like what I wrote.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS2
> create_player_lands {
>   terrain_type GRASS
>   land_percent 5
>   base_size 14
>   other_zone_avoidance_distance 7
>   clumping_factor 15
>   border_fuzziness 10
>   set_zone_by_team
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain GRASS2
>   spacing_to_other_terrain_types 3
>   land_percent 9
>   number_of_clumps 10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> create_terrain FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 3
>   land_percent 1
>   number_of_clumps 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** The block `create_terrain PINE_FOREST`, which opens on line 14, is never closed: its `}` is missing. From there on the script no longer says what you meant.

Put this in its place:

```rms
create_terrain PINE_FOREST {
  base_terrain GRASS2
  spacing_to_other_terrain_types 3
  land_percent 9
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 331

> **They ask:** Put this map in the jungle. Nothing else may change.
>
> > *[Map of 3,864 characters, whole in the lesson itself.]*

**Vitruvius:** The jungle has closed over it. Only names have changed; every number stands as it stood.

> *[Map of 3,925 characters, whole in the lesson itself.]*

What I changed:
- `GRASS` to `DLC_JUNGLEGRASS`
- `PINE_FOREST` to `JUNGLE`
- `PINETREE` to `JUNGLETREE`
- the light, with `color_correction CC_JUNGLE` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER` and `WATER` alone. Generate it once and see whether the new colours please you.

---

### 332

> **They ask:** same map but snow everywhere pls
>
> ```rms
> <LAND_GENERATION>
> base_terrain BEACH
> create_player_lands {
>   terrain_type DIRT
>   land_percent 22
>   top_border 7
>   bottom_border 7
>   right_border 7
>   left_border 7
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
>   land_percent 12
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 2
> }
> create_terrain DIRT {
>   base_terrain BEACH
>   land_percent 50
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
>   set_gaia_object_only
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** Hiems venit: winter has come. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain BEACH
create_player_lands {
  terrain_type SNOW
  land_percent 22
  top_border 7
  bottom_border 7
  right_border 7
  left_border 7
}

<ELEVATION_GENERATION>
create_elevation 7 {
  base_terrain BEACH
  number_of_tiles 3600
  number_of_clumps 32
}

<TERRAIN_GENERATION>
color_correction CC_WINTER
create_terrain SNOW_FOREST {
  base_terrain SNOW
  land_percent 12
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 2
}
create_terrain SNOW {
  base_terrain BEACH
  land_percent 50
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
  set_gaia_object_only
  temp_min_distance_group_placement 25
}
```

What I changed:
- `DIRT` to `SNOW`
- `PALM_DESERT` to `SNOW_FOREST`
- the light, with `color_correction CC_WINTER` (Definitive Edition only)

I left `BEACH` and `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 333

> **They ask:** An African savannah look for this one, with the same numbers.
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
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain DESERT
>   spacing_to_other_terrain_types 5
>   land_percent 15
>   number_of_clumps 100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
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
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 3
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> create_object DORADO {
>   number_of_objects 16
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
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
> create_object MARLIN1 {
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
> create_object PINETREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** Dry grass and acacias, and the same bones. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DLC_SAVANNAH
create_player_lands {
  terrain_type DLC_SAVANNAH
  land_percent 50
  base_size 15
  border_fuzziness 20
  clumping_factor 20
  set_zone_randomly
  other_zone_avoidance_distance 5
}

create_land {
  terrain_type WATER
  land_percent 5
  border_fuzziness 10
  clumping_factor 20
  land_id 3
  left_border 35
  right_border 35
  top_border 35
  bottom_border 35
}

<TERRAIN_GENERATION>
color_correction CC_SAVANNAH
create_terrain DLC_ACACIAFOREST {
  base_terrain DLC_SAVANNAH
  spacing_to_other_terrain_types 5
  land_percent 15
  number_of_clumps 100
  set_avoid_player_start_areas
  set_scale_by_groups
}

<OBJECTS_GENERATION>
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
create_object RELIC {
  number_of_objects 1
  number_of_groups 3
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
create_object DORADO {
  number_of_objects 16
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
create_object TUNA {
  number_of_objects 16
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 4
}
create_object SNAPPER {
  number_of_objects 16
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
create_object MARLIN1 {
  number_of_objects 6
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}
create_object DLC_ACACIATREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}
```

What I changed:
- `DESERT` to `DLC_SAVANNAH`
- `PINE_FOREST` to `DLC_ACACIAFOREST`
- `PINETREE` to `DLC_ACACIATREE`
- the light, with `color_correction CC_SAVANNAH` (Definitive Edition only)

I left `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

[Next page](doctor_v1_14.md)
