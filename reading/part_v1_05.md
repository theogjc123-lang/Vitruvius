# The workshop: from the plan to a part of the map, page 5 of 29

### 58

> **They ask:** We build a map script together, part by part. The wish: Big lake in the middle, small hills everywhere, hawks overhead.
>
> The plan:
> Theme: Fifty small hills about a great lake
> Players: in a circle
> Lands: water everywhere; a water land of 38 percent
> Heights: 50 hills of up to 4 steps on grass, more on larger maps
> Forests: pine forest of 10 percent in 9 clumps
> Ground: med water of 30 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 14 to 22 tiles from the town; 4 deer for each player, 14 to 20 tiles from the town; 2 boars for each player, 13 to 15 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 5 relics, at least 25 tiles from the towns; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 3 pine forest trees for each player, 4 to 6 tiles from the town; 20 pine forest trees on grass, more on larger maps, at least 10 tiles from the towns; 4 hawks, more on larger maps; 400 dorado, more on larger maps; 100 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, PINE_FOREST, MED_WATER, DEEP_WATER, GRASS3, DIRT3.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object BOAR {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 9
>   max_distance_to_players 12
> }
> ```
> ```rms
> create_object DEER {
>   number_of_objects 4
>   set_loose_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 14
>   max_distance_to_players 24
> }
> ```
> ```rms
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 10
>   max_distance_to_players 12
> }
> ```
> ```rms
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 13
>   max_distance_to_players 17
> }
> ```
> ```rms
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 11
>   max_distance_to_players 14
> }
> ```
>
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 2 sheep for each player, 14 to 22 tiles from the town; 4 deer for each player, 14 to 20 tiles from the town; 2 boars for each player, 13 to 15 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 sheep for each player, 14 to 22 tiles from the town */
create_object SHEEP {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 22
}

/* 4 deer for each player, 14 to 20 tiles from the town */
create_object DEER {
  number_of_objects 4
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 20
}

/* 2 boars for each player, 13 to 15 tiles from the town */
create_object BOAR {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 15
}

/* 7 gold for each player, 12 to 16 tiles from the town */
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  min_distance_group_placement 5
  max_distance_to_other_zones 7
}

/* 5 stone for each player, 14 to 18 tiles from the town */
create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
  min_distance_group_placement 5
  max_distance_to_other_zones 7
}

/* 6 berries for each player, 10 to 12 tiles from the town */
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 4
}
```

---

### 59

> **They ask:** We build a map script together, part by part. The wish: I would like pine forest of 5 percent in 40 clumps on leaves and 3 hawks.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: leaves everywhere; one leaves land of 25 percent for each player
> Heights: 10 hills of up to 3 steps on leaves, more on larger maps
> Forests: pine forest of 5 percent in 40 clumps on leaves
> Ground: water of 3 percent in 5 clumps on leaves, grass 3 of 8 percent in 35 clumps on leaves, dirt 2 of 3 percent in 35 clumps on leaves
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, 4 gold for each player
> Wild things: 3 hawks; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is LEAVES, WATER, GRASS3, DIRT2, PINE_FOREST.
>
> The words of `<ELEVATION_GENERATION>`:
> - `create_elevation` may hold: base_terrain TYPE; number_of_clumps N; set_scale_by_size; set_scale_by_groups; spacing N; enable_balanced_elevation
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map ES@Sherwood_Forest_v2:
> ```rms
> <ELEVATION_GENERATION>
> create_elevation        3
> {
>   base_terrain 			LEAVES
>   number_of_clumps 		10
>   number_of_tiles 		600
>   set_scale_by_groups
> }
> ```
> From the map SAVANNA:
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 2
> {
> 	base_terrain DIRT3
> 	number_of_tiles 625
> 	number_of_clumps 24
> 	set_scale_by_groups
> }
> create_elevation 1
> {
> 	base_terrain GRASS3
> 	number_of_tiles 625
> 	number_of_clumps 24
> 	set_scale_by_groups
> }
> ```
>
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 10 hills of up to 3 steps on leaves, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 10 hills of up to 3 steps on leaves, more on larger maps */
create_elevation 3 {
  base_terrain LEAVES
  number_of_clumps 10
  number_of_tiles 600
  set_scale_by_groups
}
```

---

### 60

> **They ask:** We build a map script together, part by part. The wish: I want everyone inside a ring of pine forest, closed in, with the relics on the grass between us.
>
> The plan:
> Theme: A meadow shut in by pines
> Players: in a circle
> Lands: pine forest everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for every player
> Heights: a few gentle hills
> Forests: bamboo of 1 percent in 3 clumps on grass 2
> Ground: grass 3 of 4 percent in 8 clumps on grass 2, dirt 3 of 2 percent in 24 clumps on grass 2, grass of 2 percent in 30 clumps on grass 2
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, forest becomes grass, pine forest becomes grass, bamboo becomes grass
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
> Far resources: 5 relics on grass 2, 4 gold for each player, 3 groups of 3 gold, 2 groups of 4 stone
> Wild things: 2 wolves for each player; 2 bamboo trees for each player; 3 pine trees for each player; 6 hawks, more on larger maps; 3 groups of 2 wolves, more on larger maps; 30 bamboo trees, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map SIDEWOOD:
> ```rms
> <LAND_GENERATION>
> base_terrain PINE_FOREST
>
> create_player_lands
> {
>  terrain_type GRASS
> land_percent 100
> base_size 12
> left_border 8
> right_border 8
> top_border 8
> bottom_border 8
> border_fuzziness 15
> }
>
> /* ****************************************************** */
> ```
> From the map ACER:
> ```rms
> <LAND_GENERATION>
> base_terrain PINE_FOREST
>
>   create_player_lands
>   {
>     terrain_type GRASS
>     land_percent 45
>     base_size 14
>     border_fuzziness 15
>     clumping_factor 15
>     left_border 6
>     right_border 6
>     top_border 6
>     bottom_border 6
>   }
>
> /* ****************************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: pine forest everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* pine forest everywhere */
base_terrain PINE_FOREST

/* a grass 2 land of 60 percent */
create_land {
  terrain_type GRASS2
  land_percent 60
  base_size 10
  left_border 18
  right_border 18
  top_border 18
  bottom_border 18
  zone 1
}

/* one grass land of 20 percent for every player */
create_player_lands {
  terrain_type GRASS
  land_percent 20
  base_size 12
  left_border 3
  right_border 3
  top_border 3
  bottom_border 3
  border_fuzziness 1
  other_zone_avoidance_distance 30
}
```

---

### 61

> **They ask:** We build a map script together, part by part. The wish: Make an icy sea map with a sea monster vibe, storms, and a glacier in the middle. King of the hill should work on it.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 300 hills of up to 7 steps on ice, more on larger maps
> Forests: woods in clumps, away from the towns
> Ground: deep water of 1200 tiles in 3 clumps on water
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 1 to 7 tiles from the town
> Near resources: berries, gold, stone, boars and deer
> Far resources: 1 relic on land 1, more with more players
> Wild things: 1 transport ship for each player on water; 2 snow pine trees for each player, 4 to 5 tiles from the town; 3 snow pine trees for each player, 6 to 8 tiles from the town; 50 penguin on land 1; 4 hawks, more on larger maps
>
> Already on the map: the ground is DEEP_WATER, ICE. Lands with numbers: 1.
>
> The words of `<ELEVATION_GENERATION>`:
> - `create_elevation` may hold: base_terrain TYPE; number_of_clumps N; set_scale_by_size; set_scale_by_groups; spacing N; enable_balanced_elevation
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map ZN@Eye:
> ```rms
> <ELEVATION_GENERATION>
> /* required for base elevation to work */
>
> /* =================================================================================================== */
> ```
> From the map ES@Sherwood_Forest_v2:
> ```rms
> <ELEVATION_GENERATION>
> create_elevation        3
> {
>   base_terrain 			LEAVES
>   number_of_clumps 		10
>   number_of_tiles 		600
>   set_scale_by_groups
> }
> ```
>
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 300 hills of up to 7 steps on ice, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 300 hills of up to 7 steps on ice, more on larger maps */
create_elevation 7 {
  base_terrain ICE
  number_of_tiles 30000
  number_of_clumps 300
  set_scale_by_size
}
```

---

### 62

> **They ask:** We build a map script together, part by part. The wish: A sad, dry map. Dead trees, fallen leaves, lots of relics to find.
>
> The plan:
> Theme: Dead trees and fallen leaves over many relics
> Players: in a circle
> Lands: grass 2 everywhere; one grass land of 1436 tiles for every player; a cracked land of 1 percent
> Heights: 15 hills of up to 5 steps on grass 2, more on larger maps
> Forests: forest of 7 percent in 25 clumps on grass 2
> Ground: leaves of 32 percent in 12 clumps on grass 2, dirt 2 of 10 percent in 14 clumps on grass 2, drygrass of 12 percent in 14 clumps on grass 2
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 5 to 6 tiles from the town; one scout, 5 to 6 tiles from the town; 3 sheep for each player, 7 to 8 tiles from the town
> Near resources: 1 sheep for each player; 2 boars, each apart for each player; 2 sheep for each player; another 2 sheep for each player; 6 berries for each player; 3 gold for each player
> Far resources: 8 relics on leaves, more on larger maps
> Wild things: 2 wolves for each player; 2 dead trees for each player, 4 to 6 tiles from the town; 3 dead trees for each player, 8 to 10 tiles from the town; 36 dead trees on grass 2, more on larger maps; 110 groups of 6 grave on leaves, more on larger maps; 90 groups of 6 skeleton on leaves, more on larger maps
>
> Already on the map: the ground is GRASS2, GRASS.
>
> The words of `<TERRAIN_GENERATION>`:
> - `create_terrain` may hold: base_terrain TYPE; beach_terrain TYPE; spacing_to_other_terrain_types N; spacing_to_specific_terrain TYPE N; set_flat_terrain_only; land_percent %; number_of_clumps N; clumping_factor N; set_scale_by_size; set_scale_by_groups; set_avoid_player_start_areas N; height_limits N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_terrain SHALLOW {
> 	base_terrain GRASS
> 	land_percent 2
> 	number_of_clumps 5
> 	terrain_mask 1
> 	spacing_to_other_terrain_types 2
> 	set_scale_by_groups
> }
> ```
> ```rms
> create_terrain DLC_DRYGRASS {
> 	base_terrain GRASS
> 	land_percent 15
> 	number_of_clumps 10
> 	set_scale_by_groups
> 	terrain_mask 1
> }
> ```
> ```rms
> create_terrain DIRT {
> 	base_terrain DESERT
> 	land_percent 30
> 	number_of_clumps 30
> 	set_scale_by_groups
> 	terrain_mask 1
> }
> ```
>
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: leaves of 32 percent in 12 clumps on grass 2, dirt 2 of 10 percent in 14 clumps on grass 2, drygrass of 12 percent in 14 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* leaves of 32 percent in 12 clumps on grass 2 */
create_terrain LEAVES {
  base_terrain GRASS2
  land_percent 32
  number_of_clumps 12
  clumping_factor 40
  set_scale_by_groups
  set_avoid_player_start_areas 20
  spacing_to_other_terrain_types 4
}

/* dirt 2 of 10 percent in 14 clumps on grass 2 */
create_terrain DIRT2 {
  base_terrain GRASS2
  land_percent 10
  number_of_clumps 14
  set_scale_by_groups
  terrain_mask 1
}

/* drygrass of 12 percent in 14 clumps on grass 2 */
create_terrain DLC_DRYGRASS {
  base_terrain GRASS2
  land_percent 12
  number_of_clumps 14
  set_scale_by_groups
  terrain_mask 1
}
```

---

### 63

> **They ask:** We build a map script together, part by part. The wish: I want everyone inside a ring of pine forest, closed in, with the relics on the grass between us.
>
> The plan:
> Theme: A meadow shut in by pines
> Players: in a circle
> Lands: pine forest everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for every player
> Heights: a few gentle hills
> Forests: bamboo of 1 percent in 3 clumps on grass 2
> Ground: grass 3 of 4 percent in 8 clumps on grass 2, dirt 3 of 2 percent in 24 clumps on grass 2, grass of 2 percent in 30 clumps on grass 2
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, forest becomes grass, pine forest becomes grass, bamboo becomes grass
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
> Far resources: 5 relics on grass 2, 4 gold for each player, 3 groups of 3 gold, 2 groups of 4 stone
> Wild things: 2 wolves for each player; 2 bamboo trees for each player; 3 pine trees for each player; 6 hawks, more on larger maps; 3 groups of 2 wolves, more on larger maps; 30 bamboo trees, more on larger maps
>
> Already on the map: the ground is PINE_FOREST, GRASS2, GRASS, BAMBOO, GRASS3, DIRT3.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object FISH {
> 	second_object SEA_ROCKS_2
> 	place_on_specific_land_id 1
> 	max_distance_to_players 0
> 	resource_delta 29800
> }
> ```
> ```rms
> create_object PLANT {
> 	number_of_objects 20
> 	set_scaling_to_map_size
> 	set_gaia_object_only
> 	temp_min_distance_group_placement 0
> 	terrain_to_place_on GRASS2
> }
> ```
> ```rms
> create_object HAWK {
>    number_of_objects 1
>    set_scaling_to_map_size
> }
> ```
> ```rms
> create_object OLIVE_TREE {
> 	number_of_objects 10
> 	set_gaia_object_only
> 	set_scaling_to_map_size
> 	min_distance_group_placement 1
> 	temp_min_distance_group_placement 12
> 	avoid_forest_zone 2
> 	layer_to_place_on GRASS
> }
> ```
> ```rms
> create_object CYPRESS_TREE {
> 	number_of_objects 10
> 	set_gaia_object_only
> 	set_scaling_to_map_size
> 	min_distance_group_placement 1
> 	temp_min_distance_group_placement 12
> 	avoid_forest_zone 2
> 	layer_to_place_on GRASS
> }
> ```
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 wolves for each player; 2 bamboo trees for each player; 3 pine trees for each player; 6 hawks, more on larger maps; 3 groups of 2 wolves, more on larger maps; 30 bamboo trees, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 wolves for each player */
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players 30
  max_distance_to_players 40
}

/* 2 bamboo trees for each player */
create_object BAMBOO_TREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

/* 3 pine trees for each player */
create_object PINETREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}

/* 6 hawks, more on larger maps */
create_object HAWK {
  number_of_objects 6
  set_scaling_to_map_size
}

/* 3 groups of 2 wolves, more on larger maps */
create_object WOLF {
  number_of_groups 3
  set_loose_grouping
  number_of_objects 2
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players 40
  max_distance_to_players 120
}

/* 30 bamboo trees, more on larger maps */
create_object BAMBOO_TREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}
```

---

### 64

> **They ask:** We build a map script together, part by part. The wish: A map with 6 relics and palm desert of 12 percent in 35 clumps on dirt.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: palm desert of 12 percent in 35 clumps on dirt
> Ground: dirt 3 of 3 percent in 8 clumps on dirt, desert of 1 percent in 12 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 2 to 12 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 12 to 22 tiles from the town; 5 deer for each player, 10 to 22 tiles from the town; 2 boars, each apart for each player, 12 to 22 tiles from the town; 6 gold in each of 2 groups for each player, 12 to 16 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town
> Far resources: 6 relics, each apart; 4 gold for each player; 3 groups of 3 gold; 4 stone in each of 2 groups
> Wild things: 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 4 hawks
>
> Already on the map: the ground is BEACH, DIRT, WATER, PALM_DESERT, DIRT3, DESERT.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object STONE {
> 	number_of_groups 1
> 	terrain_to_place_on DESERT
> 	number_of_objects 4
> 	group_variance 1
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	min_distance_to_players 35
> 	set_circular_placement
> 	min_distance_group_placement 7
> 	set_scaling_to_map_size
> }
> ```
> ```rms
> create_object GOLD {
> 	number_of_groups 1
> 	terrain_to_place_on DESERT
> 	number_of_objects 4
> 	group_variance 1
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	min_distance_to_players 35
> 	set_circular_placement
> 	min_distance_group_placement 7
> 	set_scaling_to_map_size
> }
> ```
> ```rms
> create_object RELIC {
> 	number_of_objects 2
> 	min_distance_group_placement 1
> 	temp_min_distance_group_placement 30
> 	terrain_to_place_on ICE
> }
> ```
>
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 6 relics, each apart; 4 gold for each player; 3 groups of 3 gold; 4 stone in each of 2 groups
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 6 relics, each apart */
create_object RELIC {
  number_of_objects 1
  number_of_groups 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}

/* 4 gold for each player */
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

/* 3 groups of 3 gold */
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

/* 4 stone in each of 2 groups */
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

---

### 65

> **They ask:** We build a map script together, part by part. The wish: something with 5 relics and 14 hills of up to 5 steps on grass
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 14 hills of up to 5 steps on grass, more on larger maps; 7 hills of up to 5 steps on dirt, more on larger maps
> Forests: pine forest of 11 percent in 8 clumps on grass, palm desert of 1 percent in 3 clumps on desert
> Ground: dirt of 3 percent in 3 clumps on desert, dirt of 2 percent in 27 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is DIRT, GRASS, DESERT, PINE_FOREST, PALM_DESERT.
>
> The words of `<ELEVATION_GENERATION>`:
> - `create_elevation` may hold: base_terrain TYPE; number_of_clumps N; set_scale_by_size; set_scale_by_groups; spacing N; enable_balanced_elevation
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map SAVANNA:
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 2
> {
> 	base_terrain DIRT3
> 	number_of_tiles 625
> 	number_of_clumps 24
> 	set_scale_by_groups
> }
> create_elevation 1
> {
> 	base_terrain GRASS3
> 	number_of_tiles 625
> 	number_of_clumps 24
> 	set_scale_by_groups
> }
> ```
> From the map SY_Hideout:
> ```rms
> <ELEVATION_GENERATION>
>
> create_elevation        4
> {
>   base_terrain                GRASS
>   number_of_clumps 		15
>   number_of_tiles 		800
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        4
> {
>   base_terrain                DIRT
>   number_of_clumps 		15
>   number_of_tiles 		800
>   set_scale_by_groups
>   set_scale_by_size
> }
>
>
> /* End of Engine. */
>
> /* End */
> ```
>
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 14 hills of up to 5 steps on grass, more on larger maps; 7 hills of up to 5 steps on dirt, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 14 hills of up to 5 steps on grass, more on larger maps */
create_elevation 5 {
  base_terrain GRASS
  number_of_clumps 14
  number_of_tiles 2000
  set_scale_by_groups
  set_scale_by_size
}

/* 7 hills of up to 5 steps on dirt, more on larger maps */
create_elevation 5 {
  base_terrain DIRT
  number_of_clumps 7
  number_of_tiles 600
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 66

> **They ask:** We build a map script together, part by part. The wish: like oasis but make it winter
>
> The plan:
> Theme: A frozen pool inside a ring of snowy wood
> Players: in a circle
> Lands: snow everywhere; a snow forest land of 60 percent; a ice land of 5 percent; one snow land of 30 percent for each player
> Heights: 14 hills of up to 7 steps on snow, more on larger maps
> Forests: snow forest of 3 percent in 12 clumps on snow
> Ground: deep water of 1 percent in 6 clumps on med water, dirt snow of 4 percent in 8 clumps on snow, grass snow of 5 percent in 24 clumps on snow
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 groups of 3 sheep for each player, at least 35 tiles from the towns; 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
> Far resources: 4 gold for each player, 3 groups of 3 gold, 4 stone in each of 2 groups, 5 relics
> Wild things: 40 snowpine trees, more on larger maps; 4 dorado, more on larger maps; 3 snapper, more on larger maps; 5 shore fish, more on larger maps; 2 wolves for each player; 2 wolves, each apart, more on larger maps
>
> Already on the map: the ground is SNOW, SNOW_FOREST, ICE, MED_WATER.
>
> The words of `<TERRAIN_GENERATION>`:
> - `create_terrain` may hold: base_terrain TYPE; beach_terrain TYPE; spacing_to_other_terrain_types N; spacing_to_specific_terrain TYPE N; set_flat_terrain_only; land_percent %; number_of_clumps N; clumping_factor N; set_scale_by_size; set_scale_by_groups; set_avoid_player_start_areas N; height_limits N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_terrain MED_WATER {
> 	base_terrain WATER
> 	number_of_clumps 10
> 	spacing_to_other_terrain_types 2
> 	land_percent 25
> 	terrain_mask 2
> }
> ```
> ```rms
> create_terrain SHALLOW {
> 	base_terrain GRASS
> 	land_percent 2
> 	number_of_clumps 5
> 	terrain_mask 1
> 	spacing_to_other_terrain_types 2
> 	set_scale_by_groups
> }
> ```
> ```rms
> create_terrain DIRT {
> 	base_terrain DESERT
> 	land_percent 30
> 	number_of_clumps 30
> 	set_scale_by_groups
> 	terrain_mask 1
> }
> ```
>
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: deep water of 1 percent in 6 clumps on med water, dirt snow of 4 percent in 8 clumps on snow, grass snow of 5 percent in 24 clumps on snow
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* deep water of 1 percent in 6 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 5
  land_percent 1
}

/* dirt snow of 4 percent in 8 clumps on snow */
create_terrain DIRT_SNOW {
  base_terrain SNOW
  number_of_clumps 8
  spacing_to_other_terrain_types 1
  land_percent 4
  set_scale_by_size
}

/* grass snow of 5 percent in 24 clumps on snow */
create_terrain GRASS_SNOW {
  base_terrain SNOW
  number_of_clumps 24
  spacing_to_other_terrain_types 1
  land_percent 5
  set_scale_by_size
}
```

---

### 67

> **They ask:** We build a map script together, part by part. The wish: my 8 year old wants a map where a meteor hit the middle. he drew me a picture, theres a big crater and black burnt bits all over
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: forestautumn of 9 percent in 20 clumps on grass
> Ground: black of 250 tiles in 12 clumps on desert
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 5 to 7 tiles from the town; one scout, 6 to 8 tiles from the town; 4 pigs for each player, 7 to 8 tiles from the town
> Near resources: 6 berries for each player, 9 to 13 tiles from the town; 4 gold for each player on grass, 12 to 16 tiles from the town; 5 stone for each player on grass, 13 to 18 tiles from the town; 2 goats in each of 2 groups for each player, 14 to 17 tiles from the town; 3 ibex for each player, 24 to 27 tiles from the town; 2 boars, each apart for each player, 16 to 19 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 stone for each player on grass, 22 to 27 tiles from the town
> Wild things: 50 sea rocks 1 on black, more on larger maps; 15 sea rocks 2 on black, more on larger maps; 2 dead trees for each player, 4 to 5 tiles from the town; 3 dead trees for each player, 6 to 8 tiles from the town; 2 wolves for each player, 30 to 33 tiles from the town; 20 dead trees on desert, more on larger maps, at least 8 tiles from the towns
>
> Already on the map: the ground is DESERT, DIRT. Lands with numbers: 2.
>
> The words of `<TERRAIN_GENERATION>`:
> - `create_terrain` may hold: base_terrain TYPE; beach_terrain TYPE; spacing_to_other_terrain_types N; spacing_to_specific_terrain TYPE N; set_flat_terrain_only; land_percent %; number_of_clumps N; clumping_factor N; set_scale_by_size; set_scale_by_groups; set_avoid_player_start_areas N; height_limits N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_terrain FOREST {
> 	base_terrain GRASS
> 	land_percent 7
> 	number_of_clumps 14
> 	set_scale_by_groups
> 	spacing_to_other_terrain_types 2
> }
> ```
> ```rms
> create_terrain PINE_FOREST {
>   base_terrain GRASS
>   land_percent 3
>   number_of_clumps 8
>   set_scale_by_groups
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas 12
> }
> ```
>
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: forestautumn of 9 percent in 20 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* forestautumn of 9 percent in 20 clumps on grass */
create_terrain DLC_FORESTAUTUMN {
  base_terrain GRASS
  land_percent 9
  number_of_clumps 20
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

---

### 68

> **They ask:** We build a map script together, part by part. The wish: something with palm desert of 12 percent in 25 clumps on dirt and 15 hills of up to 7 steps on beach
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 15 hills of up to 7 steps on beach, more on larger maps
> Forests: palm desert of 12 percent in 25 clumps on dirt
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, 4 gold for each player, 3 gold in each of 3 groups, 2 groups of 4 stone
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is BEACH, DIRT, WATER, PALM_DESERT.
>
> The words of `<ELEVATION_GENERATION>`:
> - `create_elevation` may hold: base_terrain TYPE; number_of_clumps N; set_scale_by_size; set_scale_by_groups; spacing N; enable_balanced_elevation
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map WiC_Merry_Go_Round:
> ```rms
> <ELEVATION_GENERATION>
>   create_elevation        2
>   {
>     base_terrain                DIRT
>     number_of_clumps 		7
>     number_of_tiles 		600
>     set_scale_by_groups
>     set_scale_by_size
>   }
>
>   create_elevation        3
>   {
>     base_terrain                DESERT
>     number_of_clumps 		7
>     number_of_tiles 		600
>     set_scale_by_groups
>     set_scale_by_size
>   }
> ```
> From the map real_world_eastafrica:
> ```rms
> <ELEVATION_GENERATION>
>
> create_elevation        3
> {
>   base_terrain                DESERT
>   number_of_clumps 		7
>   number_of_tiles 		800
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        3
> {
>   base_terrain                DIRT
>   number_of_clumps 		7
>   number_of_tiles 		800
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        1
> {
>   base_terrain                GRASS
>   number_of_clumps 		7
>   number_of_tiles 		800
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
>
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 15 hills of up to 7 steps on beach, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 15 hills of up to 7 steps on beach, more on larger maps */
create_elevation 7 {
  base_terrain BEACH
  number_of_clumps 15
  number_of_tiles 16000
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 69

> **They ask:** We build a map script together, part by part. The wish: yin yang map!!
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 20 hills of up to 4 steps on grass
> Forests: woods in clumps, away from the towns
> Ground: deep water of 20 percent in 12 clumps on med water, water 4 of 2 percent in 6 clumps on deep water
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: wolves and hawks
>
> Already on the map: the ground is not yet laid.
>
> The words of `<ELEVATION_GENERATION>`:
> - `create_elevation` may hold: base_terrain TYPE; number_of_clumps N; set_scale_by_size; set_scale_by_groups; spacing N; enable_balanced_elevation
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map SYNC_Migration:
> ```rms
> <ELEVATION_GENERATION>
>
> create_elevation 5
> {
> base_terrain GRASS
> number_of_clumps 3
> number_of_tiles 300
> set_scale_by_groups
> set_scale_by_size
> }
> ```
> From the map SAVANNA:
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 2
> {
> 	base_terrain DIRT3
> 	number_of_tiles 625
> 	number_of_clumps 24
> 	set_scale_by_groups
> }
> create_elevation 1
> {
> 	base_terrain GRASS3
> 	number_of_tiles 625
> 	number_of_clumps 24
> 	set_scale_by_groups
> }
> ```
>
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 20 hills of up to 4 steps on grass
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 20 hills of up to 4 steps on grass */
create_elevation 4 {
  base_terrain GRASS
  number_of_clumps 20
  number_of_tiles 3200
}
```

---

### 70

> **They ask:** We build a map script together, part by part. The wish: Two big land masses in the water with a ford between them, please, and not many relics.
>
> The plan:
> Theme: Two countries and the shallows between
> Players: in a circle
> Lands: water everywhere; one grass land of 90 percent for each player; a grass 3 land of 25 percent; another a grass 3 land of 25 percent; a water land of 3 percent
> Heights: a few gentle hills
> Forests: forest of 7 percent in 14 clumps, forest of 20 percent in 1 clump on grass 3
> Ground: med water of 8 percent in 7 clumps on water
> Roads and fords: a way that joins all players; on it water becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 2 relics, each apart, at least 25 tiles from the towns
> Wild things: 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 2 oak trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is WATER, GRASS, GRASS3, MED_WATER, FOREST.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object RELIC {
> 	place_on_specific_land_id 1
> 	find_closest
> }
> ```
> ```rms
> create_object STONE {
>   number_of_objects 5
>   number_of_groups 2
>   set_tight_grouping
>   place_on_specific_land_id 20
>   set_gaia_object_only
>   min_distance_to_players 5
>   max_distance_to_players 10
>   temp_min_distance_group_placement 6
> }
> ```
> ```rms
> create_object GOLD {
>   number_of_objects 6
>   number_of_groups 4
>   set_tight_grouping
>   place_on_specific_land_id 20
>   set_gaia_object_only
>   min_distance_to_players 5
>   max_distance_to_players 10
>   temp_min_distance_group_placement 6
> }
> ```
>
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player, 25 to 35 tiles from the town; 2 relics, each apart, at least 25 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 4 gold for each player, 25 to 35 tiles from the town */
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

/* 2 relics, each apart, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 1
  number_of_groups 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
```

---

### 71

> **They ask:** We build a map script together, part by part. The wish: like oasis but make it winter
>
> The plan:
> Theme: A frozen pool inside a ring of snowy wood
> Players: in a circle
> Lands: snow everywhere; a snow forest land of 60 percent; a ice land of 5 percent; one snow land of 30 percent for each player
> Heights: 14 hills of up to 7 steps on snow, more on larger maps
> Forests: snow forest of 3 percent in 12 clumps on snow
> Ground: deep water of 1 percent in 6 clumps on med water, dirt snow of 4 percent in 8 clumps on snow, grass snow of 5 percent in 24 clumps on snow
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 groups of 3 sheep for each player, at least 35 tiles from the towns; 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
> Far resources: 4 gold for each player, 3 groups of 3 gold, 4 stone in each of 2 groups, 5 relics
> Wild things: 40 snowpine trees, more on larger maps; 4 dorado, more on larger maps; 3 snapper, more on larger maps; 5 shore fish, more on larger maps; 2 wolves for each player; 2 wolves, each apart, more on larger maps
>
> Already on the map: the ground is SNOW, SNOW_FOREST, ICE, MED_WATER, DEEP_WATER.
>
> The words of `<TERRAIN_GENERATION>`:
> - `create_terrain` may hold: base_terrain TYPE; beach_terrain TYPE; spacing_to_other_terrain_types N; spacing_to_specific_terrain TYPE N; set_flat_terrain_only; land_percent %; number_of_clumps N; clumping_factor N; set_scale_by_size; set_scale_by_groups; set_avoid_player_start_areas N; height_limits N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_terrain SNOW_FOREST {
> 	base_terrain SNOW
> 	land_percent 10
> 	number_of_clumps 5
> 	terrain_mask 2
> 	set_scale_by_groups
> 	spacing_to_other_terrain_types 2
> }
> ```
> ```rms
> create_terrain DLC_FORESTDEAD {
> 	base_terrain SNOW
> 	land_percent 10
> 	number_of_clumps 20
> 	terrain_mask 2
> 	set_scale_by_groups
> 	spacing_to_other_terrain_types 0
> }
> ```
> ```rms
> create_terrain FOREST {
> 	base_terrain GRASS
> 	land_percent 7
> 	number_of_clumps 14
> 	set_scale_by_groups
> 	spacing_to_other_terrain_types 2
> }
> ```
>
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: snow forest of 3 percent in 12 clumps on snow
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* snow forest of 3 percent in 12 clumps on snow */
create_terrain SNOW_FOREST {
  base_terrain SNOW
  spacing_to_other_terrain_types 5
  land_percent 3
  number_of_clumps 12
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 72

> **They ask:** We build a map script together, part by part. The wish: Do Texas lol
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: forest of 1 percent in 4 clumps on grass
> Ground: dirt 3 of 1 percent in 8 clumps on grass, grass 3 of 1 percent in 16 clumps on grass
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: 1 jaguar for each player, 37 to 40 tiles from the town; 1 wolf for each player, 37 to 40 tiles from the town; 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 3 macaw, more on larger maps; 3 hawks, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<TERRAIN_GENERATION>`:
> - `create_terrain` may hold: base_terrain TYPE; beach_terrain TYPE; spacing_to_other_terrain_types N; spacing_to_specific_terrain TYPE N; set_flat_terrain_only; land_percent %; number_of_clumps N; clumping_factor N; set_scale_by_size; set_scale_by_groups; set_avoid_player_start_areas N; height_limits N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_terrain FOREST {
> 	base_terrain GRASS
> 	land_percent 7
> 	number_of_clumps 14
> 	set_scale_by_groups
> 	spacing_to_other_terrain_types 2
> }
> ```
> ```rms
> create_terrain PINE_FOREST {
>   base_terrain GRASS
>   land_percent 3
>   number_of_clumps 8
>   set_scale_by_groups
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas 12
> }
> ```
> ```rms
> create_terrain MEDITERRANEAN_FOREST {
> 	base_terrain GRASS2
> 	land_percent 1
> 	number_of_clumps 6
> 	set_scale_by_groups
> 	set_avoid_player_start_areas 15
> 	spacing_to_other_terrain_types 0
> 	terrain_mask 2
> }
> ```
>
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: forest of 1 percent in 4 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* forest of 1 percent in 4 clumps on grass */
create_terrain FOREST {
  base_terrain GRASS
  spacing_to_other_terrain_types 3
  land_percent 1
  number_of_clumps 4
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 73

> **They ask:** We build a map script together, part by part. The wish: Something calm: grass, pine woods, lakes you can wade through, wolves near the towns.
>
> The plan:
> Theme: Grass and pine between fordable waters
> Players: in a circle
> Lands: forest everywhere; one grass land of 50 percent for each player
> Heights: a few gentle hills
> Forests: forest of 8 percent in 9 clumps
> Ground: med water of 1 percent in 30 clumps on water, deep water of 25 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water, grass 3 of 6 percent in 8 clumps
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 8 gold for each player, 5 stone for each player, 6 berries for each player, 2 sheep in each of 2 groups for each player, 4 deer for each player, 2 boars for each player
> Far resources: 5 gold for each player, 3 gold in each of 3 groups, 2 groups of 4 stone, 5 relics
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 oak trees for each player, 4 to 6 tiles from the town; 20 oak trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps
>
> Already on the map: the ground is FOREST, GRASS, MED_WATER, DEEP_WATER, GRASS3, DIRT3.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object STONE {
> 	number_of_objects 5
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 13
> 	max_distance_to_players 18
> 	set_circular_placement
> 	min_distance_group_placement 4
> 	max_distance_to_other_zones 4
> 	avoid_forest_zone 3
> 	terrain_to_place_on GRASS
> }
> ```
> ```rms
> create_object GOLD {
> 	number_of_objects 4
> 	group_placement_radius 3
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 12
> 	max_distance_to_players 16
> 	set_circular_placement
> 	min_distance_group_placement 4
> 	max_distance_to_other_zones 4
> 	avoid_forest_zone 2
> 	terrain_to_place_on GRASS
> }
> ```
> ```rms
> create_object RELIC {
> 	number_of_objects 2
> 	min_distance_group_placement 1
> 	temp_min_distance_group_placement 30
> 	terrain_to_place_on ICE
> }
> ```
>
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 gold for each player, 3 gold in each of 3 groups, 2 groups of 4 stone, 5 relics
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 gold for each player */
create_object GOLD {
  number_of_objects 5
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 24
  max_distance_to_players 27
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

/* 3 gold in each of 3 groups */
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

/* 2 groups of 4 stone */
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

/* 5 relics */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 30
  temp_min_distance_group_placement 20
}
```

---

[Next page](part_v1_06.md)
