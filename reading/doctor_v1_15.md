# The map doctor: mended, explained, counted, and given a new look, page 15 of 15

### 360

> **They ask:** I think I mixed something up when I copied pieces together.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object RELIC {
>   land_percent 10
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

**Vitruvius:** Line 3, `land_percent 10`, stands inside `create_object`, where it has no meaning. That word belongs inside `create_land`, `create_player_lands` or `create_terrain`. I took it out.

So it should stand:

```rms
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
```

I have read it, not played it: generate it once and look.

---

### 361

> **They ask:** I want between 3 and 6 of these, by lot, and I get something odd.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   land_percent 11
>   number_of_clumps 10
>   clumping_factor 25
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 12
>   spacing_to_other_terrain_types 2
>   land_percent 20
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 10
>   spacing_to_other_terrain_types 2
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
>   replace_terrain WATER SHALLOW
>   replace_terrain MED_WATER SHALLOW
>   replace_terrain DEEP_WATER SHALLOW
>   terrain_cost WATER 7
>   terrain_cost MED_WATER 9
>   terrain_cost DEEP_WATER 15
>   terrain_cost GRASS 2
>   terrain_cost FOREST 7
>   terrain_cost PINE_FOREST 7
>   terrain_cost BEACH 7
>   terrain_size WATER 4 1
>   terrain_size MED_WATER 4 1
>   terrain_size DEEP_WATER 4 1
>   terrain_size GRASS 0 0
>   terrain_size FOREST 0 0
>   terrain_size PINE_FOREST 0 0
> }
>
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects rnd(3, 6)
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
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** In `create_object GOLD` there is a space inside `rnd(3, 6)`. The game splits words at every space, so it must be written in one piece: `rnd(3,6)`.

So it should stand:

```rms
create_object GOLD {
  number_of_objects rnd(3,6)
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

### 362

> **They ask:** Can you reskin this to savannah?
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS3
> create_land {
>   terrain_type WATER
>   land_percent 24
>   border_fuzziness 4
>   clumping_factor 9
> }
>
> create_land {
>   terrain_type WATER
>   land_percent 16
>   border_fuzziness 4
>   clumping_factor 9
> }
>
> create_land {
>   terrain_type WATER
>   land_percent 10
>   border_fuzziness 4
>   clumping_factor 9
> }
>
> create_land {
>   terrain_type WATER
>   land_percent 14
>   border_fuzziness 4
>   clumping_factor 9
> }
>
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain GRASS3
>   number_of_clumps 10
>   number_of_tiles 1000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain JUNGLE {
>   base_terrain GRASS3
>   spacing_to_other_terrain_types 4
>   land_percent 9
>   number_of_clumps 17
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain JUNGLE {
>   base_terrain GRASS3
>   spacing_to_other_terrain_types 3
>   land_percent 5
>   number_of_clumps 7
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 3
>   spacing_to_other_terrain_types 3
>   land_percent 3
>   set_scale_by_groups
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 6
>   spacing_to_other_terrain_types 5
>   land_percent 2
>   set_scale_by_groups
> }
> create_terrain DIRT {
>   base_terrain GRASS3
>   spacing_to_other_terrain_types 5
>   land_percent 6
>   number_of_clumps 10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain SHALLOW {
>   base_terrain GRASS3
>   land_percent 2
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
>   set_scale_by_size
>   height_limits 0 0
>   set_flat_terrain_only
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 2
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object GOLD {
>   number_of_groups 1
>   number_of_objects 3
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   min_distance_group_placement 14
> }
> ```

**Vitruvius:** Dry grass and acacias, and the same bones. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DLC_SAVANNAH
create_land {
  terrain_type WATER
  land_percent 24
  border_fuzziness 4
  clumping_factor 9
}

create_land {
  terrain_type WATER
  land_percent 16
  border_fuzziness 4
  clumping_factor 9
}

create_land {
  terrain_type WATER
  land_percent 10
  border_fuzziness 4
  clumping_factor 9
}

create_land {
  terrain_type WATER
  land_percent 14
  border_fuzziness 4
  clumping_factor 9
}

<ELEVATION_GENERATION>
create_elevation 7 {
  base_terrain DLC_SAVANNAH
  number_of_clumps 10
  number_of_tiles 1000
  set_scale_by_groups
  set_scale_by_size
}

<TERRAIN_GENERATION>
color_correction CC_SAVANNAH
create_terrain DLC_ACACIAFOREST {
  base_terrain DLC_SAVANNAH
  spacing_to_other_terrain_types 4
  land_percent 9
  number_of_clumps 17
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain DLC_ACACIAFOREST {
  base_terrain DLC_SAVANNAH
  spacing_to_other_terrain_types 3
  land_percent 5
  number_of_clumps 7
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 3
  spacing_to_other_terrain_types 3
  land_percent 3
  set_scale_by_groups
}
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 5
  land_percent 2
  set_scale_by_groups
}
create_terrain DLC_DRYGRASS {
  base_terrain DLC_SAVANNAH
  spacing_to_other_terrain_types 5
  land_percent 6
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain SHALLOW {
  base_terrain DLC_SAVANNAH
  land_percent 2
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
  set_scale_by_size
  height_limits 0 0
  set_flat_terrain_only
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 2
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
create_object GOLD {
  number_of_groups 1
  number_of_objects 3
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 14
}
```

What I changed:
- `GRASS3` to `DLC_SAVANNAH`
- `DIRT` to `DLC_DRYGRASS`
- `JUNGLE` to `DLC_ACACIAFOREST`
- the light, with `color_correction CC_SAVANNAH` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER`, `SHALLOW` and `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 363

> **They ask:** How many sheep are on this map with 6 players?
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
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> ```

**Vitruvius:** **24 sheep** with 6 players, if the game finds room for all of them.

- 2 in each of 2 groups, for each of 6 players: 2 × 2 × 6 = 24

---

### 364

> **They ask:** My wolves never appears. The script looks right to me.
>
> ```rms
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
>   number_of_groups 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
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
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players 40
>   max_distance_to_players 30
> }
> ```

**Vitruvius:** Look at `create_object WOLF`: `min_distance_to_players 40` is larger than `max_distance_to_players 30`. No tile lies both beyond 40 and within 30, so nothing is placed. The two numbers have changed places.

This piece mended, and the rest can stay as it is:

```rms
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players 30
  max_distance_to_players 40
}
```

Fiat lux. Generate it and see.

---

### 365

> **They ask:** Half of my map is missing since I edited this.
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
> create_object SNAPPER {
>   number_of_objects 140
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 9
>   terrain_to_place_on DEEP_WATER
> }
> ```

**Vitruvius:** The block `create_object SALMON`, which opens on line 91, is never closed: its `}` is missing. From there on the script no longer says what you meant.

The mended piece:

```rms
create_object SALMON {
  number_of_objects 140
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 9
  terrain_to_place_on MED_WATER
}
```

Try it in the game before you trust it; I can only read.

---

### 366

> **They ask:** what is on this map??
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   land_percent 1
>   top_border 5
>   bottom_border 5
>   right_border 5
>   left_border 5
>   terrain_type GRASS
>   base_size 9
> }
>
> <ELEVATION_GENERATION>
> create_elevation 2 {
>   base_terrain GRASS
>   number_of_tiles 1250
>   number_of_clumps 24
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain BAMBOO {
>   base_terrain GRASS
>   land_percent 10
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> create_terrain JUNGLE {
>   base_terrain GRASS2
>   land_percent 1
>   number_of_clumps 10
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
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
>   min_distance_to_players 9
>   max_distance_to_players 11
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
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   group_placement_radius 4
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   set_gaia_object_only
>   temp_min_distance_group_placement 25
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
> create_object BAMBOO_TREE {
>   number_of_objects 20
>   temp_min_distance_group_placement 5
>   min_distance_to_players 20
>   set_scaling_to_map_size
> }
> create_object SHORE_FISH {
>   number_of_objects 100
>   set_gaia_object_only
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 3
> }
> ```

**Vitruvius:** Here is what the script lays down.

- **The land:** grass everywhere; one grass land of 1 percent for each player
- **Hills:** 24 hills of up to 2 steps on grass, more on larger maps
- **Woods:** bamboo of 10 percent in 24 clumps on grass, jungle of 1 percent in 10 clumps on grass 2
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 12 to 16 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns
- **Beasts and the rest:** 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 20 bamboo trees, more on larger maps, at least 20 tiles from the towns; 100 shore fish, more on larger maps

This script lays no second gold in the field, so guard the home mine well. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 16 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 367

> **They ask:** What does this map give each player? No code please.
>
> > *[Map of 3,137 characters, whole in the lesson itself.]*

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **Hills:** 32 hills of up to 2 steps on dirt, more on larger maps
- **Woods:** palm desert of 10 percent in 24 clumps on dirt
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 12 to 16 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town; 4 deer for each player, 18 to 24 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns
- **Beasts and the rest:** 2 wolves, more with more players, 30 to 40 tiles from the town; 2 palm forest trees for each player, 4 to 5 tiles from the town; 3 palm forest trees for each player, 6 to 8 tiles from the town; 100 snapper, more on larger maps; 100 shore fish, more on larger maps

This script lays no second gold in the field, so guard the home mine well. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 16 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 368

> **They ask:** Put this map in the jungle. Nothing else may change.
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
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object HAWK {
>   number_of_objects 6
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

**Vitruvius:** The jungle has closed over it. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DLC_JUNGLEGRASS
create_player_lands {
  terrain_type DLC_JUNGLEGRASS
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
  terrain_type GRASS2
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
color_correction CC_JUNGLE
create_terrain JUNGLE {
  base_terrain DLC_JUNGLEGRASS
  spacing_to_other_terrain_types 5
  land_percent 5
  number_of_clumps 100
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain JUNGLE {
  base_terrain GRASS2
  spacing_to_other_terrain_types 0
  land_percent 3
  number_of_clumps 20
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
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
create_object HAWK {
  number_of_objects 6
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
create_object JUNGLETREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}
create_object JUNGLETREE {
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
- `DESERT` to `DLC_JUNGLEGRASS`
- `PALM_DESERT` to `JUNGLE`
- `PALMTREE` to `JUNGLETREE`
- the light, with `color_correction CC_JUNGLE` (Definitive Edition only)

I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 369

> **They ask:** How many boars are on this map with 6 players?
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
>   max_distance_to_players 26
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
>   max_distance_to_players 22
>   min_distance_group_placement 3
> }
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 13
>   min_distance_group_placement 5
> }
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 16
>   min_distance_group_placement 8
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** **12 boars** with 6 players, if the game finds room for all of them.

- 1, for each of 6 players: 1 × 6 = 6
- 1, for each of 6 players: 1 × 6 = 6

Together: 12.

---

### 370

> **They ask:** I want between 2 and 5 of these, by lot, and I get something odd.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain JUNGLE {
>   base_terrain GRASS
>   land_percent 6
>   number_of_clumps 12
>   set_scale_by_groups
>   spacing_to_other_terrain_types 7
> }
> create_terrain JUNGLE {
>   base_terrain GRASS3
>   land_percent 3
>   number_of_clumps 10
>   set_scale_by_groups
>   spacing_to_other_terrain_types 4
> }
>
> <OBJECTS_GENERATION>
> create_object DEER {
>   number_of_objects rnd(2, 5)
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
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 20
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 35
>   terrain_to_place_on GRASS
> }
> ```

**Vitruvius:** In `create_object DEER` there is a space inside `rnd(2, 5)`. The game splits words at every space, so it must be written in one piece: `rnd(2,5)`.

This piece mended, and the rest can stay as it is:

```rms
create_object DEER {
  number_of_objects rnd(2,5)
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 13
  temp_min_distance_group_placement 15
  terrain_to_place_on GRASS2
}
```

The checker is content with it now. Let the game have the last word.

---

### 371

> **They ask:** One line here does nothing at all. Which?
>
> ```rms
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
> create_object DORADO {
>   number_of_objects 19
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distnace_group_placement 4
> }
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
> ```

**Vitruvius:** On line 19 stands `min_distnace_group_placement`, which is no command. The name is `min_distance_group_placement`. The game gives no warning: it passes over words that it does not know, and the setting is lost.

The mended piece:

```rms
create_object DORADO {
  number_of_objects 19
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
```

Try it in the game before you trust it; I can only read.

---

### 372

> **They ask:** Half of my map is missing since I edited this.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DIRT
>   land_percent 12
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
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
>   min_distance_group_placement 25
> create_object HAWK {
>   number_of_objects 4
> }
> create_object MACAW {
>   number_of_objects 6
> }
> create_object DORADO {
>   number_of_objects 10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   number_of_objects 10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   number_of_objects 10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object MARLIN2 {
>   number_of_objects 4
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 10
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** The block `create_object RELIC`, which opens on line 11, is never closed: its `}` is missing. From there on the script no longer says what you meant.

This piece mended, and the rest can stay as it is:

```rms
create_object RELIC {
  number_of_objects 1
  number_of_groups 3
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 25
}
```

Fiat lux. Generate it and see.

---

### 373

> **They ask:** Make it a desert map. Same distances, same gold.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS3
>   land_percent 45
>   base_size 14
>   border_fuzziness 10
>   clumping_factor 10
>   set_zone_by_team
>   other_zone_avoidance_distance 25
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   land_percent 4
>   base_terrain GRASS3
>   number_of_clumps 14
>   clumping_factor 15
>   spacing_to_other_terrain_types 2
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain FOREST {
>   land_percent 2
>   number_of_clumps 10
>   clumping_factor 20
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain JUNGLE {
>   land_percent 2
>   number_of_clumps 10
>   clumping_factor 20
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain PINE_FOREST {
>   land_percent 2
>   number_of_clumps 10
>   clumping_factor 20
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 10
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
> create_object OAKTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** Sand and palms, and the same game beneath them. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DESERT
create_player_lands {
  terrain_type DIRT3
  land_percent 45
  base_size 14
  border_fuzziness 10
  clumping_factor 10
  set_zone_by_team
  other_zone_avoidance_distance 25
}

<TERRAIN_GENERATION>
color_correction CC_DESERT
create_terrain PALM_DESERT {
  land_percent 4
  base_terrain DIRT3
  number_of_clumps 14
  clumping_factor 15
  spacing_to_other_terrain_types 2
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain PALM_DESERT {
  land_percent 2
  number_of_clumps 10
  clumping_factor 20
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain PALM_DESERT {
  land_percent 2
  number_of_clumps 10
  clumping_factor 20
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain PALM_DESERT {
  land_percent 2
  number_of_clumps 10
  clumping_factor 20
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  number_of_groups 10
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
  number_of_objects 13
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
create_object TUNA {
  number_of_objects 13
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 4
}
create_object SNAPPER {
  number_of_objects 13
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
create_object MARLIN2 {
  number_of_objects 5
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
create_object PALMTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}
```

What I changed:
- `GRASS` to `DESERT`
- `GRASS3` to `DIRT3`
- `FOREST` to `PALM_DESERT`
- `JUNGLE` to `PALM_DESERT`
- `PINE_FOREST` to `PALM_DESERT`
- `OAKTREE` to `PALMTREE`
- the light, with `color_correction CC_DESERT` (Definitive Edition only)

Generate it once and see whether the new colours please you.

---

### 374

> **They ask:** How many gold mines are on this map with 2 players?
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
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 26
>   max_distance_to_players 32
>   min_distance_group_placement 8
>   max_distance_to_other_zones 6
> }
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 22
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 16
> }
> ```

**Vitruvius:** **24 gold mines** with 2 players, if the game finds room for all of them.

- 8, for each of 2 players: 8 × 2 = 16
- 4, for each of 2 players: 4 × 2 = 8

Together: 24.

---

### 375

> **They ask:** I want the gold on the road, but there is none.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_land {
>   terrain_type DIRT
>   land_percent 85
>   left_border 15
>   right_border 15
>   top_border 15
>   bottom_border 15
>   zone 16
>   min_placement_distance 100
> }
>
> create_land {
>   terrain_type DIRT
>   land_percent 5
>   left_border 40
>   right_border 40
>   top_border 40
>   bottom_border 40
>   zone 15
>   land_id 22
> }
>
> create_player_lands {
>   terrain_type GRASS
>   land_percent 50
>   base_size 9
>   other_zone_avoidance_distance 7
>   set_zone_by_team
> }
>
> <OBJECTS_GENERATION>
> create_object GOLD {
>   terrain_to_place_on ROAD
>   number_of_objects 12
>   number_of_groups 6
>   group_variance 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 5
>   place_on_specific_land_id 22
>   max_distance_to_players 14
> }
> create_object WOLF {
>   terrain_to_place_on DIRT
>   number_of_objects 4
>   number_of_groups 4
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
> }
> create_object OAKTREE {
>   number_of_objects 30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
> }
> create_object SHORE_FISH {
>   number_of_objects 5
>   set_scaling_to_map_size
>   min_distance_group_placement 3
>   set_gaia_object_only
> }
> create_object SKELETON {
>   number_of_objects 14
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DIRT
> }
> ```

**Vitruvius:** `create_object GOLD` asks for `terrain_to_place_on ROAD`, and resources cannot stand on a road. So the game finds no place and lays nothing. I put it on `DIRT`. If you want it beside a road, lay the road through that ground.

The mended piece:

```rms
create_object GOLD {
  terrain_to_place_on DIRT
  number_of_objects 12
  number_of_groups 6
  group_variance 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 5
  place_on_specific_land_id 22
  max_distance_to_players 14
}
```

I have read it, not played it: generate it once and look.

---

### 376

> **They ask:** Give this an autumn look, please.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   terrain_type DIRT
>   land_percent 85
>   base_size 8
>   border_fuzziness 15
>   zone 1
>   other_zone_avoidance_distance 7
>   clumping_factor 15
> }
>
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 5
>   land_percent 8
>   number_of_clumps 10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain DIRT3 {
>   base_terrain DIRT
>   number_of_clumps 24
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
> }
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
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
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players 18
>   max_distance_to_players 40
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
>   number_of_objects 12
>   min_distance_group_placement 5
>   set_gaia_object_only
>   set_scaling_to_map_size
> }
> create_object HAWK {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> create_object WOLF {
>   number_of_groups 3
>   set_loose_grouping
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players 40
>   max_distance_to_players 120
> }
> ```

**Vitruvius:** The leaves have turned. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type LEAVES
  land_percent 85
  base_size 8
  border_fuzziness 15
  zone 1
  other_zone_avoidance_distance 7
  clumping_factor 15
}

<TERRAIN_GENERATION>
color_correction CC_AUTUMN
create_terrain DLC_FORESTAUTUMN {
  base_terrain LEAVES
  spacing_to_other_terrain_types 5
  land_percent 8
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain GRASS3 {
  base_terrain LEAVES
  number_of_clumps 24
  spacing_to_other_terrain_types 0
  land_percent 2
  set_scale_by_size
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
create_object STONE {
  number_of_objects 4
  group_placement_radius 2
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
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players 18
  max_distance_to_players 40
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
create_object SHORE_FISH {
  number_of_objects 12
  min_distance_group_placement 5
  set_gaia_object_only
  set_scaling_to_map_size
}
create_object HAWK {
  number_of_objects 6
  set_scaling_to_map_size
}
create_object WOLF {
  number_of_groups 3
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players 40
  max_distance_to_players 120
}
```

What I changed:
- `DIRT` to `LEAVES`
- `DIRT3` to `GRASS3`
- `PALM_DESERT` to `DLC_FORESTAUTUMN`
- `PALMTREE` to `DLC_AUTUMNTREE`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I left `WATER` alone. Generate it once and see whether the new colours please you.

---

[Back to the list](README.md)
