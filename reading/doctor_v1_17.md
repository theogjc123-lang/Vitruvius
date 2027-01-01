# The map doctor: mended, explained, counted, and given a new look, page 17 of 19

### 378

> **They ask:** Red leaves and brown ground, but play it exactly as before.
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
>   number_of_groups 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   min_distance_group_placement 20
> }
> ```

**Vitruvius:** The leaves have turned. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain LEAVES
create_player_lands {
  terrain_type GRASS3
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
  terrain_type DIRT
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
  base_terrain DIRT
  number_of_clumps 20
  number_of_tiles 8000
  set_scale_by_groups
  set_scale_by_size
}
create_elevation 7 {
  base_terrain DIRT
  number_of_clumps 6
  number_of_tiles 3000
  set_scale_by_groups
  set_scale_by_size
}

<TERRAIN_GENERATION>
color_correction CC_AUTUMN
create_terrain DLC_FORESTAUTUMN {
  base_terrain DIRT
  land_percent 12
  number_of_clumps 20
  clumping_factor 25
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain DLC_FORESTAUTUMN {
  base_terrain GRASS3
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
  number_of_groups 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
```

What I changed:
- `DESERT` to `LEAVES`
- `GRASS` to `GRASS3`
- `DIRT3` to `DIRT`
- `FOREST` to `DLC_FORESTAUTUMN`
- `PINE_FOREST` to `DLC_FORESTAUTUMN`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I also left the animals, for another beast may carry another amount of food. Generate it once and see whether the new colours please you.

---

### 379

> **They ask:** How many sheep are on this map with 6 players?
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
> }
> create_object GOLD {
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
>   number_of_groups 2
>   number_of_objects 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 24
> }
> ```

**Vitruvius:** **48 sheep** with 6 players, if the game finds room for all of them.

- 2 in each of 2 groups, for each of 6 players: 2 × 2 × 6 = 24
- 4, for each of 6 players: 4 × 6 = 24

Together: 48.

---

### 380

> **They ask:** I am casting a game on this map. Give me the facts.
>
> > *[Map of 4,579 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **The land:** water everywhere; one grass 2 land of 45 percent for each player
- **Hills:** 14 hills of up to 7 steps on grass 2, more on larger maps
- **Woods:** pine forest of 8 percent in 8 clumps on grass 2
- **Ways between the lands:** a way that joins the members of each team; on it grass becomes road 2, grass 2 becomes road 2, grass 3 becomes road 2, grass snow becomes road 2, dirt snow becomes road 2, snow becomes road 2
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 12 to 22 tiles from the town; 8 berries for each player, 8 to 18 tiles from the town; 4 gold for each player, 12 to 16 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town
- **Out in the field:** 4 relics, each apart, at least 25 tiles from the towns
- **Beasts and the rest:** 1 spearman for each player, 7 to 9 tiles from the town; 1 stable for each player, 8 to 14 tiles from the town; 20 pine trees, more on larger maps, at least 8 tiles from the towns; 15 salmon, more on larger maps; 10 snapper, more on larger maps; 25 shore fish, more on larger maps

This script lays no second gold in the field, so guard the home mine well. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 381

> **They ask:** I want the stone on the road, but there is none.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   terrain_type GRASS3
>   base_size 16
>   land_percent 12
>   border_fuzziness 25
>   clumping_factor 6
>   other_zone_avoidance_distance 20
>   left_border 3
>   right_border 3
>   top_border 3
>   bottom_border 3
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 25
>   temp_min_distance_group_placement 20
> }
> create_object GOLD {
>   number_of_groups 5
>   number_of_objects 5
>   group_placement_radius 2
>   group_variance 1
>   set_tight_grouping
>   set_gaia_object_only
>   terrain_to_place_on GRASS2
>   min_distance_to_players 30
>   min_distance_group_placement 20
>   max_distance_to_other_zones 7
> }
> create_object STONE {
>   number_of_groups 4
>   number_of_objects 5
>   group_placement_radius 2
>   group_variance 1
>   set_tight_grouping
>   set_gaia_object_only
>   terrain_to_place_on ROAD
>   min_distance_to_players 30
>   min_distance_group_placement 20
>   max_distance_to_other_zones 7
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

**Vitruvius:** `create_object STONE` asks for `terrain_to_place_on ROAD`, and resources cannot stand on a road. So the game finds no place and lays nothing. I put it on `GRASS2`. If you want it beside a road, lay the road through that ground.

Put this in its place:

```rms
create_object STONE {
  number_of_groups 4
  number_of_objects 5
  group_placement_radius 2
  group_variance 1
  set_tight_grouping
  set_gaia_object_only
  terrain_to_place_on GRASS2
  min_distance_to_players 30
  min_distance_group_placement 20
  max_distance_to_other_zones 7
}
```

The checker is content with it now. Let the game have the last word.

---

### 382

> **They ask:** How many stone mines are on this map with 4 players?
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
>   min_distance_to_players 18
>   max_distance_to_players 24
> }
> ```

**Vitruvius:** **20 stone mines** with 4 players, if the game finds room for all of them.

- 5, for each of 4 players: 5 × 4 = 20

---

### 383

> **They ask:** I added one line and it changes nothing.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 4 {
>   base_terrain GRASS
>   number_of_clumps 15
>   number_of_tiles 800
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   number_of_objects 5
>   base_terrain GRASS
>   spacing_to_other_terrain_types 0
>   land_percent 4
>   number_of_clumps 6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain FOREST {
>   base_terrain LEAVES
>   number_of_clumps 10
>   spacing_to_other_terrain_types 2
>   number_of_tiles 20
>   set_avoid_player_start_areas
>   set_scale_by_size
> }
> create_terrain PINE_FOREST {
>   base_terrain FOREST
>   land_percent 8
>   number_of_clumps 100
> }
> create_terrain GRASS3 {
>   base_terrain GRASS
>   number_of_clumps 8
>   spacing_to_other_terrain_types 0
>   land_percent 6
>   set_scale_by_size
> }
> create_terrain DIRT3 {
>   base_terrain LEAVES
>   number_of_clumps 24
>   spacing_to_other_terrain_types 0
>   land_percent 5
>   set_scale_by_size
> }
> create_terrain GRASS {
>   base_terrain LEAVES
>   number_of_clumps 30
>   spacing_to_other_terrain_types 0
>   land_percent 2
>   set_scale_by_size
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
>   max_distance_to_players 24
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
>   max_distance_to_players 26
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
> create_object GOLD {
>   number_of_groups 3
>   number_of_objects 3
>   group_variance 1
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 45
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
>   min_distance_to_players 30
>   temp_min_distance_group_placement 25
> }
> ```

**Vitruvius:** Line 12, `number_of_objects 5`, stands inside `create_terrain`, where it has no meaning. That word belongs inside `create_object`. I took it out.

So it should stand:

```rms
create_terrain PINE_FOREST {
  base_terrain GRASS
  spacing_to_other_terrain_types 0
  land_percent 4
  number_of_clumps 6
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

I have read it, not played it: generate it once and look.

---

### 384

> **They ask:** How many gold mines are on this map with 4 players?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FORAGE {
>   number_of_objects 6
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 18
>   min_distance_group_placement 4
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
>   min_distance_to_players 20
>   max_distance_to_players 24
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
> create_object GOLD {
>   number_of_objects 5
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** **48 gold mines** with 4 players, if the game finds room for all of them.

- 7, for each of 4 players: 7 × 4 = 28
- 5, for each of 4 players: 5 × 4 = 20

Together: 48.

---

### 385

> **They ask:** Turn this into a winter map, but do not touch the resources.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
> create_land {
>   terrain_type LEAVES
>   land_percent 2
>   top_border 44
>   bottom_border 44
>   right_border 44
>   left_border 44
>   border_fuzziness 1
> }
>
> create_player_lands {
>   terrain_type GRASS3
>   base_size 8
>   land_percent 99
>   other_zone_avoidance_distance 20
>   set_zone_by_team
>   border_fuzziness 1
> }
>
> <TERRAIN_GENERATION>
> create_terrain BAMBOO {
>   base_terrain GRASS3
>   land_percent 14
>   number_of_clumps 15
>   clumping_factor 100
>   set_scale_by_groups
>   spacing_to_other_terrain_types 1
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

**Vitruvius:** Hiems venit: winter has come. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain SNOW
create_land {
  terrain_type GRASS_SNOW
  land_percent 2
  top_border 44
  bottom_border 44
  right_border 44
  left_border 44
  border_fuzziness 1
}

create_player_lands {
  terrain_type DIRT_SNOW
  base_size 8
  land_percent 99
  other_zone_avoidance_distance 20
  set_zone_by_team
  border_fuzziness 1
}

<TERRAIN_GENERATION>
color_correction CC_WINTER
create_terrain SNOW_FOREST {
  base_terrain DIRT_SNOW
  land_percent 14
  number_of_clumps 15
  clumping_factor 100
  set_scale_by_groups
  spacing_to_other_terrain_types 1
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
- `DIRT` to `SNOW`
- `LEAVES` to `GRASS_SNOW`
- `GRASS3` to `DIRT_SNOW`
- `BAMBOO` to `SNOW_FOREST`
- the light, with `color_correction CC_WINTER` (Definitive Edition only)

Generate it once and see whether the new colours please you.

---

### 386

> **They ask:** How many boars are on this map with 6 players?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER {
>   number_of_objects 4
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 17
>   max_distance_to_players 20
> }
> create_object BOAR {
>   number_of_objects 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 20
> }
> create_object BOAR {
>   number_of_objects 1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 20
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
> ```

**Vitruvius:** **12 boars** with 6 players, if the game finds room for all of them.

- 1, for each of 6 players: 1 × 6 = 6
- 1, for each of 6 players: 1 × 6 = 6

Together: 12.

---

### 387

> **They ask:** My map is suddenly empty after one point.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   land_percent 8
>   number_of_clumps 11
>   set_scale_by_groups
>   clumping_factor 75
>   spacing_to_other_terrain_types 3
> }
> /* changed this on Sunday
> create_terrain GRASS3 {
>   base_terrain GRASS
>   land_percent 9
>   number_of_clumps 20
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 5
>   min_distance_to_players 20
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 30
> }
> create_object FOREST_TREE {
>   number_of_objects 7
>   number_of_groups 4
>   set_gaia_object_only
>   set_place_for_every_player
>   terrain_to_place_on GRASS2
>   set_tight_grouping
>   max_distance_to_players 12
>   min_distance_group_placement 2
>   max_distance_to_other_zones 2
> }
> create_object TRANSPORT_SHIP {
>   number_of_objects 1
>   set_place_for_every_player
>   terrain_to_place_on BEACH
>   max_distance_to_players 11
> }
> create_object SHORE_FISH {
>   number_of_objects 35
>   set_scaling_to_map_size
>   set_gaia_object_only
>   temp_min_distance_group_placement 4
>   min_distance_group_placement 3
> }
> create_object TUNA {
>   number_of_objects 30
>   set_scaling_to_map_size
>   set_gaia_object_only
>   temp_min_distance_group_placement 4
>   min_distance_group_placement 3
>   terrain_to_place_on MED_WATER
> }
> ```

**Vitruvius:** The remark that begins on line 10 is never closed. Everything after `/*` is remark for the game until it meets `*/`, so the rest of your script is not read.

Put this in its place:

```rms
/* changed this on Sunday */
create_terrain GRASS3 {
  base_terrain GRASS
  land_percent 9
  number_of_clumps 20
  set_scale_by_groups
}
```

Try it in the game before you trust it; I can only read.

---

### 388

> **They ask:** Put this map in the jungle. Nothing else may change.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands {
>   terrain_type GRASS
>   land_percent 27
>   base_size 14
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   left_border 8
>   right_border 8
>   top_border 8
>   bottom_border 8
> }
>
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST {
>   land_percent 6
>   number_of_clumps 12
>   clumping_factor 25
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain SHALLOW {
>   base_terrain WATER
>   number_of_clumps 30
>   spacing_to_other_terrain_types 0
>   land_percent 70
> }
> create_terrain BEACH {
>   base_terrain SHALLOW
>   number_of_clumps 35
>   spacing_to_other_terrain_types 3
>   land_percent 20
> }
> create_terrain BEACH {
>   base_terrain WATER
>   number_of_clumps 45
>   spacing_to_other_terrain_types 0
>   land_percent 20
> }
> create_terrain DESERT {
>   base_terrain SHALLOW
>   number_of_clumps 20
>   spacing_to_other_terrain_types 2
>   land_percent 20
> }
> create_terrain WATER {
>   base_terrain BEACH
>   number_of_clumps 15
>   spacing_to_other_terrain_types 0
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
base_terrain WATER
create_player_lands {
  terrain_type DLC_JUNGLEGRASS
  land_percent 27
  base_size 14
  border_fuzziness 15
  clumping_factor 15
  other_zone_avoidance_distance 9
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
}

<TERRAIN_GENERATION>
color_correction CC_JUNGLE
create_terrain JUNGLE {
  land_percent 6
  number_of_clumps 12
  clumping_factor 25
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
create_terrain SHALLOW {
  base_terrain WATER
  number_of_clumps 30
  spacing_to_other_terrain_types 0
  land_percent 70
}
create_terrain BEACH {
  base_terrain SHALLOW
  number_of_clumps 35
  spacing_to_other_terrain_types 3
  land_percent 20
}
create_terrain BEACH {
  base_terrain WATER
  number_of_clumps 45
  spacing_to_other_terrain_types 0
  land_percent 20
}
create_terrain GRASS2 {
  base_terrain SHALLOW
  number_of_clumps 20
  spacing_to_other_terrain_types 2
  land_percent 20
}
create_terrain WATER {
  base_terrain BEACH
  number_of_clumps 15
  spacing_to_other_terrain_types 0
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
- `GRASS` to `DLC_JUNGLEGRASS`
- `DESERT` to `GRASS2`
- `PINE_FOREST` to `JUNGLE`
- the light, with `color_correction CC_JUNGLE` (Definitive Edition only)

I left `BEACH`, `SHALLOW` and `WATER` alone. Generate it once and see whether the new colours please you.

---

### 389

> **They ask:** My random number is not random.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 18
>   number_of_clumps 30
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <CONNECTION_GENERATION>
> create_connect_all_lands {
>   replace_terrain DEEP_WATER GRASS2
>   replace_terrain LEAVES GRASS2
>   replace_terrain BEACH GRASS2
>   terrain_cost DEEP_WATER 99
>   terrain_cost LEAVES 99
>   terrain_cost FOREST 1
>   terrain_cost PINE_FOREST 1
>   terrain_cost SHALLOW 1
>   terrain_cost GRASS 3
>   terrain_cost GRASS2 1
>   terrain_cost GRASS3 3
>   terrain_cost BEACH 99
>   terrain_size DEEP_WATER 6 1
>   terrain_size LEAVES 6 1
>   terrain_size BEACH 7 0
>   terrain_size GRASS 0 0
>   terrain_size GRASS2 0 0
>   terrain_size GRASS3 0 0
>   terrain_size FOREST 0 0
>   terrain_size PINE_FOREST 0 0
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

Fiat lux. Generate it and see.

---

### 390

> **They ask:** Give this an autumn look, please.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DLC_DRYGRASS
> create_player_lands {
>   terrain_type SNOW
>   land_percent 24
>   base_size 12
>   border_fuzziness 20
>   clumping_factor 6
>   left_border 12
>   right_border 12
>   top_border 12
>   bottom_border 12
>   other_zone_avoidance_distance 14
>   base_elevation 7
>   set_zone_by_team
> }
>
> <TERRAIN_GENERATION>
> create_terrain DLC_FORESTDEAD {
>   base_terrain SNOW
>   land_percent 1
>   number_of_clumps 48
>   spacing_to_other_terrain_types 1
>   set_avoid_player_start_areas
> }
> create_terrain WATER {
>   base_terrain SNOW
>   land_percent 6
>   number_of_clumps 24
>   spacing_to_other_terrain_types 4
>   set_avoid_player_start_areas
> }
> create_terrain GRASS_SNOW {
>   base_terrain SNOW
>   land_percent 1
>   number_of_clumps 48
>   spacing_to_other_terrain_types 0
>   set_avoid_player_start_areas
> }
> ```

**Vitruvius:** The leaves have turned. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain LEAVES
create_player_lands {
  terrain_type GRASS3
  land_percent 24
  base_size 12
  border_fuzziness 20
  clumping_factor 6
  left_border 12
  right_border 12
  top_border 12
  bottom_border 12
  other_zone_avoidance_distance 14
  base_elevation 7
  set_zone_by_team
}

<TERRAIN_GENERATION>
color_correction CC_AUTUMN
create_terrain DLC_FORESTAUTUMN {
  base_terrain GRASS3
  land_percent 1
  number_of_clumps 48
  spacing_to_other_terrain_types 1
  set_avoid_player_start_areas
}
create_terrain WATER {
  base_terrain GRASS3
  land_percent 6
  number_of_clumps 24
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas
}
create_terrain DIRT {
  base_terrain GRASS3
  land_percent 1
  number_of_clumps 48
  spacing_to_other_terrain_types 0
  set_avoid_player_start_areas
}
```

What I changed:
- `DLC_DRYGRASS` to `LEAVES`
- `SNOW` to `GRASS3`
- `GRASS_SNOW` to `DIRT`
- `DLC_FORESTDEAD` to `DLC_FORESTAUTUMN`
- the light, with `color_correction CC_AUTUMN` (Definitive Edition only)

I left `WATER` alone. Generate it once and see whether the new colours please you.

---

### 391

> **They ask:** Count the berry bushes for me, we are 6.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR {
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 22
> }
> create_object FORAGE {
>   number_of_objects 8
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 18
>   min_distance_group_placement 6
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_objects 3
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
>   number_of_objects 3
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
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 30
> }
> ```

**Vitruvius:** **84 berry bushes** with 6 players, if the game finds room for all of them.

- 8, for each of 6 players: 8 × 6 = 48
- 6, for each of 6 players: 6 × 6 = 36

Together: 84.

---

### 392

> **They ask:** I added one line and it changes nothing.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
> create_player_lands {
>   number_of_clumps 4
>   terrain_type DIRT
>   land_percent 25
>   base_size 9
>   border_fuzziness 15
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
> ```

**Vitruvius:** Line 4, `number_of_clumps 4`, stands inside `create_player_lands`, where it has no meaning. That word belongs inside `create_terrain` or `create_elevation`. I took it out.

This piece mended, and the rest can stay as it is:

```rms
create_player_lands {
  terrain_type DIRT
  land_percent 25
  base_size 9
  border_fuzziness 15
}
```

Try it in the game before you trust it; I can only read.

---

### 393

> **They ask:** On some sizes half of it is gone.
>
> ```rms
> <TERRAIN_GENERATION>
> if GIGANTIC_MAP
> create_terrain PALM_DESERT {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 5
>   land_percent 3
>   number_of_clumps 12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object HAWK {
>   number_of_objects 6
> }
> create_object MACAW {
>   number_of_objects 4
> }
> ```

**Vitruvius:** Line 2 opens `if GIGANTIC_MAP`, and no `endif` closes it. On every other size the game skips all that follows.

So it should stand:

```rms
if GIGANTIC_MAP
create_terrain PALM_DESERT {
  base_terrain DIRT
  spacing_to_other_terrain_types 5
  land_percent 3
  number_of_clumps 12
  set_avoid_player_start_areas
  set_scale_by_groups
}
endif
```

The checker is content with it now. Let the game have the last word.

---

### 394

> **They ask:** I am casting a game on this map. Give me the facts.
>
> > *[Map of 3,817 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **The land:** dirt everywhere; one dirt land of 25 percent for each player
- **Hills:** 20 hills of up to 7 steps on dirt, more on larger maps
- **Woods:** palm desert of 12 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on dirt
- **Near home:** 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; another 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town
- **Out in the field:** 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 4 relics, each apart, at least 25 tiles from the towns
- **Beasts and the rest:** 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin, more on larger maps; 25 shore fish, more on larger maps; 2 palm trees for each player, 4 to 5 tiles from the town

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 16 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

How it plays, I cannot read here. Generate it a few times and walk round it.

---

### 395

> **They ask:** I love how this plays. Can it be the far north?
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
> create_object DORADO {
>   number_of_objects 2
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   min_distance_group_placement 4
> }
> ```

**Vitruvius:** Hiems venit: winter has come. Only names have changed; every number stands as it stood.

```rms
<LAND_GENERATION>
base_terrain SNOW
create_player_lands {
  terrain_type SNOW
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
color_correction CC_WINTER
create_terrain SNOW_FOREST {
  base_terrain SNOW
  spacing_to_other_terrain_types 5
  land_percent 15
  number_of_clumps 100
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
  number_of_objects 6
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
create_object DORADO {
  number_of_objects 2
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
```

What I changed:
- `DESERT` to `SNOW`
- `PINE_FOREST` to `SNOW_FOREST`
- `PINETREE` to `SNOWPINETREE`
- the light, with `color_correction CC_WINTER` (Definitive Edition only)

I left `WATER` alone. Generate it once and see whether the new colours please you.

---

### 396

> **They ask:** Count the sheep for me, we are 4.
>
> ```rms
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
> create_object BOAR {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> create_object DEER {
>   number_of_objects 4
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 23
> }
> ```

**Vitruvius:** **32 sheep** with 4 players, if the game finds room for all of them.

- 2 in each of 2 groups, for each of 4 players: 2 × 2 × 4 = 16
- 4, for each of 4 players: 4 × 4 = 16

Together: 32.

---

### 397

> **They ask:** I am casting a game on this map. Give me the facts.
>
> > *[Map of 3,620 characters, whole in the lesson itself.]*

**Vitruvius:** Here is what the script lays down.

- **The land:** grass 3 everywhere; one grass 2 land of 10 percent for each player
- **In the town:** one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
- **Near home:** 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
- **Out in the field:** 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
- **Beasts and the rest:** 3 hawks; 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin, more on larger maps

There is gold beyond the home mines, so whoever holds the open ground may outlast the other. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

The shapes of woods and lands are left to chance, so for chokepoints and walls you must look at the map itself.

---

### 398

> **They ask:** what is on this map??
>
> > *[Map of 3,480 characters, whole in the lesson itself.]*

**Vitruvius:** I have read it from top to bottom. This is what your players will meet.

- **Woods:** forest of 12 percent in 10 clumps on grass, pine forest of 2 percent in 8 clumps on grass 2
- **Ways between the lands:** a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
- **Near home:** 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 5 deer for each player, 10 to 22 tiles from the town; 2 boars, each apart for each player, 12 to 22 tiles from the town; 2 groups of 6 gold for each player, 12 to 16 tiles from the town; 4 stone in each of 2 groups for each player, 14 to 18 tiles from the town
- **Out in the field:** 3 relics, each apart, at least 25 tiles from the towns
- **Beasts and the rest:** 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin, more on larger maps; 25 shore fish, more on larger maps; 2 oak trees for each player, 4 to 5 tiles from the town

This script lays no second gold in the field, so guard the home mine well. The relics lie outside the towns: a monastery in good time may pay. The home mines lie within 18 tiles of the Town Center, counted as a square, so a mine at a corner is farther than it sounds.

What the script cannot tell: whether you can wall easily, or how far the first trees really stand. The game grows those anew each time.

---

### 399

> **They ask:** 8 players. How many boars in all?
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
> ```

**Vitruvius:** **8 boars** with 8 players, if the game finds room for all of them.

- 1, for each of 8 players: 1 × 8 = 8

---

### 400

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
>   min_distance_to_players 10
>   max_distance_to_players 14
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
> }
> create_object GOLD {
>   number_of_objects 5
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 20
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
>   max_distance_to_players 20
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
> ```

**Vitruvius:** **24 sheep** with 6 players, if the game finds room for all of them.

- 2 in each of 2 groups, for each of 6 players: 2 × 2 × 6 = 24

---

### 401

> **They ask:** The ground is not what I asked for.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain JUNGLE {
>   base_terrain GRASS3
>   spacing_to_other_terrain_types 5
>   land_percent 30
>   number_of_clumps 30
>   set_avoid_player_start_areas
> }
> create_terrain JUGLE {
>   base_terrain GRASS3
>   spacing_to_other_terrain_types 5
>   land_percent 1
>   number_of_clumps 20
>   set_avoid_player_start_areas
> }
> create_terrain GRASS3 {
>   base_terrain JUNGLE
>   spacing_to_other_terrain_types 1
>   land_percent 7
>   number_of_clumps 19
>   set_avoid_player_start_areas
> }
> create_terrain GRASS3 {
>   base_terrain WATER
>   spacing_to_other_terrain_types 1
>   land_percent 3
>   number_of_clumps 10
>   set_avoid_player_start_areas
> }
> create_terrain LEAVES {
>   base_terrain GRASS3
>   spacing_to_other_terrain_types 1
>   land_percent 3
>   number_of_clumps 26
> }
> create_terrain LEAVES {
>   base_terrain GRASS3
>   spacing_to_other_terrain_types 1
>   land_percent 1
>   number_of_clumps 40
> }
> create_terrain GRASS {
>   base_terrain GRASS3
>   number_of_clumps 24
>   spacing_to_other_terrain_types 1
>   land_percent 2
>   set_scale_by_size
> }
>
> <OBJECTS_GENERATION>
> create_object HAWK {
>   number_of_objects 4
> }
> create_object MACAW {
>   number_of_objects 4
> }
> ```

**Vitruvius:** On line 9 the ground is called `JUGLE`. There is no such terrain; the name is `JUNGLE`. The game does not complain about a name it does not know. It passes over it, or uses the last name that it did know, so the map looks wrong without an error.

Put this in its place:

```rms
create_terrain JUNGLE {
  base_terrain GRASS3
  spacing_to_other_terrain_types 5
  land_percent 1
  number_of_clumps 20
  set_avoid_player_start_areas
}
```

Only the game can confirm it, so generate the map two or three times.

---

### 402

> **They ask:** Count the boars for me, we are 2.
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
> }
> create_object GOLD {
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
>   number_of_groups 2
>   number_of_objects 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 24
> }
> ```

**Vitruvius:** **4 boars** with 2 players, if the game finds room for all of them.

- 1, for each of 2 players: 1 × 2 = 2
- 1, for each of 2 players: 1 × 2 = 2

Together: 4.

---

### 403

> **They ask:** 8 players. How many boars in all?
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
> ```

**Vitruvius:** **16 boars** with 8 players, if the game finds room for all of them.

- 1, for each of 8 players: 1 × 8 = 8
- 1, for each of 8 players: 1 × 8 = 8

Together: 16.

---

[Next page](doctor_v1_18.md)
