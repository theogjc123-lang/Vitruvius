# The map doctor: mended, explained, counted, and given a new look, page 6 of 19

### 111

> **They ask:** same map but snow everywhere pls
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

**Vitruvius:** Hiems venit: winter has come. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain SNOW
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
  base_terrain SNOW
  number_of_clumps 10
  number_of_tiles 1000
  set_scale_by_groups
  set_scale_by_size
}

<TERRAIN_GENERATION>
color_correction CC_WINTER
create_terrain SNOW_FOREST {
  base_terrain SNOW
  spacing_to_other_terrain_types 4
  land_percent 9
  number_of_clumps 17
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain SNOW_FOREST {
  base_terrain SNOW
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
create_terrain GRASS_SNOW {
  base_terrain SNOW
  spacing_to_other_terrain_types 5
  land_percent 6
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain SHALLOW {
  base_terrain SNOW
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
- `GRASS3` to `SNOW`
- `DIRT` to `GRASS_SNOW`
- `JUNGLE` to `SNOW_FOREST`
- the light, with `color_correction CC_WINTER` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER`, `SHALLOW` and `WATER` alone. Generate it once and see whether the new colours please you.

---

### 112

> **They ask:** I want between 2 and 5 of these, by lot, and I get something odd.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 2 {
>   base_terrain DIRT
>   number_of_clumps 7
>   number_of_tiles 600
>   set_scale_by_groups
>   set_scale_by_size
> }
> create_elevation 3 {
>   base_terrain DESERT
>   number_of_clumps 7
>   number_of_tiles 600
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <OBJECTS_GENERATION>
> create_object MACAW {
>   number_of_objects rnd(2, 5)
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

**Vitruvius:** In `create_object MACAW` there is a space inside `rnd(2, 5)`. The game splits words at every space, so it must be written in one piece: `rnd(2,5)`.

Put this in its place:

```rms
create_object MACAW {
  number_of_objects rnd(2,5)
}
```

I have read it, not played it: generate it once and look.

---

### 113

> **They ask:** same thing but tropical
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
> create_object RELIC {
>   number_of_objects 1
>   number_of_groups 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 25
> }
> create_object MACAW {
>   number_of_objects 6
> }
> create_object PINETREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> create_object PINETREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
> create_object DORADO {
>   number_of_objects 5
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> create_object TUNA {
>   number_of_objects 5
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
> }
> create_object SNAPPER {
>   number_of_objects 5
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> ```

**Vitruvius:** The jungle has closed over it. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain DLC_JUNGLEGRASS
create_player_lands {
  terrain_type GRASS2
  land_percent 8
  base_size 8
  border_fuzziness 4
  set_zone_by_team
  other_zone_avoidance_distance 14
  bottom_border 3
  top_border 3
  left_border 3
  right_border 3
}

create_land {
  terrain_type DLC_JUNGLELEAVES
  land_percent 70
  base_size 8
  border_fuzziness 4
  base_elevation 3
  other_zone_avoidance_distance 14
  bottom_border 10
  top_border 10
  left_border 10
  right_border 10
}

<ELEVATION_GENERATION>
create_elevation 5 {
  base_terrain DLC_JUNGLELEAVES
  number_of_clumps 20
  number_of_tiles 8000
  set_scale_by_groups
  set_scale_by_size
}
create_elevation 7 {
  base_terrain DLC_JUNGLELEAVES
  number_of_clumps 6
  number_of_tiles 3000
  set_scale_by_groups
  set_scale_by_size
}

<TERRAIN_GENERATION>
color_correction CC_JUNGLE
create_terrain JUNGLE {
  base_terrain DLC_JUNGLELEAVES
  land_percent 12
  number_of_clumps 20
  clumping_factor 25
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain JUNGLE {
  base_terrain GRASS2
  land_percent 1
  number_of_clumps 10
  clumping_factor 20
  spacing_to_other_terrain_types 2
  set_avoid_player_start_areas
  set_scale_by_groups
}

<OBJECTS_GENERATION>
create_object RELIC {
  number_of_objects 1
  number_of_groups 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 25
}
create_object MACAW {
  number_of_objects 6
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
create_object DORADO {
  number_of_objects 5
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
create_object TUNA {
  number_of_objects 5
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 4
}
create_object SNAPPER {
  number_of_objects 5
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
```

What I changed:
- `DESERT` to `DLC_JUNGLEGRASS`
- `GRASS` to `GRASS2`
- `DIRT3` to `DLC_JUNGLELEAVES`
- `FOREST` to `JUNGLE`
- `PINE_FOREST` to `JUNGLE`
- `PINETREE` to `JUNGLETREE`
- the light, with `color_correction CC_JUNGLE` (Definitive Edition only)

Generate it once and see whether the new colours please you.

---

### 114

> **They ask:** Nobody has a Town Center any more! I only gave the lands a number.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS
>   land_percent 30
>   base_size 15
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 1
> }
>
> <TERRAIN_GENERATION>
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 8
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
> create_terrain GRASS3 {
>   number_of_clumps 8
>   spacing_to_other_terrain_types 0
>   land_percent 6
>   set_scale_by_size
> }
>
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

**Vitruvius:** The line `land_id 1` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player for `set_place_for_every_player`, and every object placed in that way is lost. Use `land_id` only in `create_land`.

This piece mended, and the rest can stay as it is:

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 30
  base_size 15
  border_fuzziness 15
  clumping_factor 15
  other_zone_avoidance_distance 9
}
```

Fiat lux. Generate it and see.

---

### 115

> **They ask:** I love how this plays. Can it be the far north?
>
> > *[Map of 3,413 characters, whole in the lesson itself.]*

**Vitruvius:** Hiems venit: winter has come. Only names have changed; every number stands as it stood.

> *[Map of 3,445 characters, whole in the lesson itself.]*

What I changed:
- `GRASS` to `SNOW`
- `PINE_FOREST` to `SNOW_FOREST`
- `PINETREE` to `SNOWPINETREE`
- the light, with `color_correction CC_WINTER` (Definitive Edition only)

I left `DEEP_WATER`, `MED_WATER` and `WATER` alone. Generate it once and see whether the new colours please you.

---

### 116

> **They ask:** I want sand and palms, and the same game.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_land {
>   terrain_type GRASS
>   land_percent 4
>   base_size 3
>   left_border 42
>   right_border 42
>   top_border 42
>   bottom_border 42
>   border_fuzziness 15
>   clumping_factor 15
>   land_id 100
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   land_percent 16
>   number_of_clumps 11
>   clumping_factor 25
>   spacing_to_other_terrain_types 5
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
>   number_of_objects 7
>   number_of_groups 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 7
>   max_distance_to_other_zones 3
>   place_on_specific_land_id 100
> }
> create_object GOLD {
>   number_of_objects 5
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 7
>   max_distance_to_other_zones 3
>   place_on_specific_land_id 100
> }
> create_object STONE {
>   number_of_objects 5
>   number_of_groups 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 7
>   max_distance_to_other_zones 3
>   place_on_specific_land_id 100
> }
> ```

**Vitruvius:** Sand and palms, and the same game beneath them. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain WATER
create_land {
  terrain_type DESERT
  land_percent 4
  base_size 3
  left_border 42
  right_border 42
  top_border 42
  bottom_border 42
  border_fuzziness 15
  clumping_factor 15
  land_id 100
}

<TERRAIN_GENERATION>
color_correction CC_DESERT
create_terrain PALM_DESERT {
  land_percent 16
  number_of_clumps 11
  clumping_factor 25
  spacing_to_other_terrain_types 5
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
  number_of_objects 7
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 7
  max_distance_to_other_zones 3
  place_on_specific_land_id 100
}
create_object GOLD {
  number_of_objects 5
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 7
  max_distance_to_other_zones 3
  place_on_specific_land_id 100
}
create_object STONE {
  number_of_objects 5
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 7
  max_distance_to_other_zones 3
  place_on_specific_land_id 100
}
```

What I changed:
- `GRASS` to `DESERT`
- `PINE_FOREST` to `PALM_DESERT`
- the light, with `color_correction CC_DESERT` (Definitive Edition only)

I left `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 117

> **They ask:** What does this map give each player? No code please.
>
> > *[Map of 3,671 characters, whole in the lesson itself.]*

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **Hills:** 30 hills of up to 7 steps on dirt, more on larger maps
- **Woods:** palm desert of 8 percent in 30 clumps on dirt, palm desert of 4 percent in 20 clumps on desert
- **Ways between the lands:** a way that joins all players; on it water becomes grass 2, beach becomes grass 2
- **Near home:** 6 berries for each player, 10 to 12 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; another 1 boar for each player, 16 to 22 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town; 5 gold for each player, 12 to 16 tiles from the town; 2 groups of 2 sheep for each player, 14 to 24 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 100 groups of 4 gold, at least 30 tiles from the towns; 100 groups of 3 stone, at least 30 tiles from the towns
- **Beasts and the rest:** 6 hawks; 6 macaw; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 18 pine trees, more on larger maps, at least 8 tiles from the towns; 2 wolves for each player, 30 to 40 tiles from the town

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 118

> **They ask:** Nobody has a Town Center any more! I only gave the lands a number.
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
>   land_id 1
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
> create_object MARLIN1 {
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
> create_object PINETREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** The line `land_id 1` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player for `set_place_for_every_player`, and every object placed in that way is lost. Use `land_id` only in `create_land`.

So it should stand:

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 20
  base_size 12
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  border_fuzziness 1
  other_zone_avoidance_distance 30
}
```

Try it in the game before you trust it; I can only read.

---

### 119

> **They ask:** Everything after one point is ignored. Where is the mistake?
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
> create_object JUNGLETREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
> create_object JUNGLETREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** The block `create_object DEER`, which opens on line 13, is never closed: its `}` is missing. From there on the script no longer says what you meant.

This piece mended, and the rest can stay as it is:

```rms
create_object DEER {
  number_of_objects 3
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 18
  temp_min_distance_group_placement 15
  terrain_to_place_on GRASS2
}
```

I have read it, not played it: generate it once and look.

---

### 120

> **They ask:** My random number is not random.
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
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain DIRT
>   number_of_clumps 14
>   number_of_tiles 2000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 3
>   spacing_to_other_terrain_types 1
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
> create_terrain WATER {
>   base_terrain MED_WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 1
> }
>
> <OBJECTS_GENERATION>
> create_object HAWK {
>   number_of_objects rnd(2, 5)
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
> create_object MARLIN1 {
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 10
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** In `create_object HAWK` there is a space inside `rnd(2, 5)`. The game splits words at every space, so it must be written in one piece: `rnd(2,5)`.

This piece mended, and the rest can stay as it is:

```rms
create_object HAWK {
  number_of_objects rnd(2,5)
}
```

Fiat lux. Generate it and see.

---

### 121

> **They ask:** 6 players. How many relics in all?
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
>   number_of_groups 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> ```

**Vitruvius:** **4 relics** with 6 players, if the game finds room for all of them.

- 1 in each of 4 groups, once for the whole map: 1 × 4 = 4

---

### 122

> **They ask:** Is every line here in its right place?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain JUNGLE {
>   number_of_objects 5
>   base_terrain DIRT
>   spacing_to_other_terrain_types 4
>   land_percent 20
>   number_of_clumps 35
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

**Vitruvius:** Line 3, `number_of_objects 5`, stands inside `create_terrain`, where it has no meaning. That word belongs inside `create_object`. I took it out.

Put this in its place:

```rms
create_terrain JUNGLE {
  base_terrain DIRT
  spacing_to_other_terrain_types 4
  land_percent 20
  number_of_clumps 35
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Try it in the game before you trust it; I can only read.

---

### 123

> **They ask:** Count the berry bushes for me, we are 4.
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

**Vitruvius:** **24 berry bushes** with 4 players, if the game finds room for all of them.

- 6, for each of 4 players: 6 × 4 = 24

---

### 124

> **They ask:** I want the gold on the road, but there is none.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain DIRT3
>   land_percent 10
>   number_of_clumps 100
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> create_terrain FOREST {
>   base_terrain GRASS3
>   land_percent 6
>   number_of_clumps 350
>   set_scale_by_groups
>   spacing_to_other_terrain_types 1
>   set_avoid_player_start_areas
> }
> create_terrain SHALLOW {
>   base_terrain WATER
>   land_percent 5
>   number_of_clumps 100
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
>   number_of_objects 5
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
> }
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
> create_object RELIC {
>   number_of_objects 10
>   min_distance_to_players 10
>   set_gaia_object_only
>   temp_min_distance_group_placement 20
>   terrain_to_place_on DIRT3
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
> create_object HAWK {
>   number_of_objects 12
>   set_scaling_to_map_size
> }
> create_object MACAW {
>   number_of_objects 12
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** `create_object GOLD` asks for `terrain_to_place_on ROAD`, and resources cannot stand on a road. So the game finds no place and lays nothing. I put it on `GRASS3`. If you want it beside a road, lay the road through that ground.

The mended piece:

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

The checker is content with it now. Let the game have the last word.

---

### 125

> **They ask:** An African savannah look for this one, with the same numbers.
>
> ```rms
> <LAND_GENERATION>
> base_terrain SHALLOW
> create_player_lands {
>   terrain_type GRASS2
>   land_percent 87
>   base_size 14
>   border_fuzziness 2
>   clumping_factor 4
>   right_border 11
>   bottom_border 11
>   left_border 11
>   top_border 11
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain GRASS2
>   land_percent 14
>   number_of_clumps 25
>   clumping_factor 15
>   spacing_to_other_terrain_types 4
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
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
create_player_lands {
  terrain_type DLC_SAVANNAH
  land_percent 87
  base_size 14
  border_fuzziness 2
  clumping_factor 4
  right_border 11
  bottom_border 11
  left_border 11
  top_border 11
}

<TERRAIN_GENERATION>
color_correction CC_SAVANNAH
create_terrain DLC_ACACIAFOREST {
  base_terrain DLC_SAVANNAH
  land_percent 14
  number_of_clumps 25
  clumping_factor 15
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain DLC_DRYGRASS {
  base_terrain DLC_SAVANNAH
  number_of_clumps 10
  spacing_to_other_terrain_types 2
  land_percent 40
}
create_terrain WATER {
  base_terrain SHALLOW
  number_of_clumps 25
  spacing_to_other_terrain_types 2
  land_percent 5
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
- `GRASS2` to `DLC_SAVANNAH`
- `LEAVES` to `DLC_DRYGRASS`
- `PINE_FOREST` to `DLC_ACACIAFOREST`
- the light, with `color_correction CC_SAVANNAH` (Definitive Edition only)

I left `SHALLOW` and `WATER` alone. Generate it once and see whether the new colours please you.

---

### 126

> **They ask:** How many sheep are on this map with 2 players?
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
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 11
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
>   min_distance_to_players 18
>   max_distance_to_players 24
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
> ```

**Vitruvius:** **16 sheep** with 2 players, if the game finds room for all of them.

- 2 in each of 2 groups, for each of 2 players: 2 × 2 × 2 = 8
- 4, for each of 2 players: 4 × 2 = 8

Together: 16.

---

### 127

> **They ask:** Explain this script to me like I have never seen one.
>
> > *[Map of 4,624 characters, whole in the lesson itself.]*

**Vitruvius:** A short briefing, taken from the script alone.

- **The land:** grass 3 everywhere; a bamboo land of 99 percent; a desert land of 99 percent; one grass land of 99 percent for each player
- **Hills:** 15 hills of up to 5 steps on grass 3, more on larger maps
- **Woods:** palm desert of 3 percent in 6 clumps on grass 3
- **Ways between the lands:** a way that joins the members of each team; on it bamboo becomes grass 3
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps; 25 shore fish, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 128

> **They ask:** We play this on Saturday. Can you tell the players in plain words what to expect?
>
> > *[Map of 3,241 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **The land:** water everywhere; one grass land of 65 percent for each player
- **Woods:** pine forest of 2 percent in 20 clumps on grass
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns
- **Beasts and the rest:** 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps; 25 shore fish, more on larger maps

This script lays no second gold in the field, so guard the home mine well. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 129

> **They ask:** I added one line and it changes nothing.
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
>   number_of_objects 5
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
> ```

**Vitruvius:** Line 12, `number_of_objects 5`, stands inside `create_terrain`, where it has no meaning. That word belongs inside `create_object`. I took it out.

So it should stand:

```rms
create_terrain JUNGLE {
  base_terrain GRASS2
  number_of_clumps 20
  spacing_to_other_terrain_types 3
  land_percent 12
  set_scale_by_groups
  clumping_factor 25
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 130

> **They ask:** Give this an autumn look, please.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   terrain_type GRASS
>   land_percent 65
>   border_fuzziness 15
>   clumping_factor 20
>   other_zone_avoidance_distance 6
>   base_size 14
>   bottom_border 16
>   top_border 16
>   left_border 16
>   right_border 16
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 3
>   land_percent 2
>   number_of_clumps 20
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

**Vitruvius:** The leaves have turned. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type LEAVES
  land_percent 65
  border_fuzziness 15
  clumping_factor 20
  other_zone_avoidance_distance 6
  base_size 14
  bottom_border 16
  top_border 16
  left_border 16
  right_border 16
}

<TERRAIN_GENERATION>
color_correction CC_AUTUMN
create_terrain DLC_FORESTAUTUMN {
  base_terrain LEAVES
  spacing_to_other_terrain_types 3
  land_percent 2
  number_of_clumps 20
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
- `GRASS` to `LEAVES`
- `PINE_FOREST` to `DLC_FORESTAUTUMN`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I left `WATER` alone. I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 131

> **They ask:** Give this an autumn look, please.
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

**Vitruvius:** The leaves have turned. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain LEAVES
create_player_lands {
  terrain_type LEAVES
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
  terrain_type GRASS3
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
color_correction CC_AUTUMN
create_terrain DLC_FORESTAUTUMN {
  base_terrain LEAVES
  spacing_to_other_terrain_types 5
  land_percent 5
  number_of_clumps 100
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain DLC_FORESTAUTUMN {
  base_terrain GRASS3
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
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}
```

What I changed:
- `DESERT` to `LEAVES`
- `GRASS2` to `GRASS3`
- `PALM_DESERT` to `DLC_FORESTAUTUMN`
- `JUNGLE` to `DLC_FORESTAUTUMN`
- `PALMTREE` to `DLC_AUTUMNTREE`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 132

> **They ask:** Nobody has a Town Center any more! I only gave the lands a number.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_land {
>   terrain_type LEAVES
>   left_border 15
>   right_border 15
>   bottom_border 15
>   top_border 15
>   land_percent 50
>   clumping_factor 100
>   border_fuzziness 8
>   other_zone_avoidance_distance 8
> }
>
> create_player_lands {
>   terrain_type GRASS
>   land_percent 20
>   base_size 13
>   other_zone_avoidance_distance 25
>   clumping_factor 100
>   border_fuzziness 100
>   land_id 1
> }
>
> <TERRAIN_GENERATION>
> create_terrain BAMBOO {
>   base_terrain GRASS
>   land_percent 3
>   number_of_clumps 6
>   set_scale_by_groups
>   clumping_factor 100
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> create_terrain BAMBOO {
>   base_terrain LEAVES
>   land_percent 5
>   number_of_clumps 15
>   set_scale_by_groups
>   clumping_factor 100
>   spacing_to_other_terrain_types 2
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
>   number_of_objects 1
>   number_of_groups 4
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 2
>   max_distance_to_players 4
> }
> ```

**Vitruvius:** The line `land_id 1` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player for `set_place_for_every_player`, and every object placed in that way is lost. Use `land_id` only in `create_land`.

Put this in its place:

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 20
  base_size 13
  other_zone_avoidance_distance 25
  clumping_factor 100
  border_fuzziness 100
}
```

I have read it, not played it: generate it once and look.

---

[Next page](doctor_v1_07.md)
