# The workshop: from the plan to a part of the map, page 3 of 29

### 28

> **They ask:** We build a map script together, part by part. The wish: I would like 8 relics and 2 transport ships for each player on shallow.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; a shallow land of 181 tiles; a grass 3 land of 600 tiles; another a grass 3 land of 600 tiles; another a grass 3 land of 600 tiles
> Heights: 12 hills of up to 5 steps on leaves, more on larger maps; 4 hills of up to 5 steps on desert, more on larger maps
> Forests: woods in clumps, away from the towns
> Ground: dirt of 5 percent in 3 clumps on leaves, dirt of 1 percent in 1 clump on desert, grass of 40 percent in 80 clumps on leaves, dirt 2 of 5 percent in 10 clumps on desert, grass 2 of 6 percent in 9 clumps on grass
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: 8 relics, at least 30 tiles from the towns
> Wild things: 2 transport ships for each player on shallow; 1 lumber camp for each player on grass 3; 12 oak forest trees in each of 5 groups for each player on grass 3; 1 mill for each player on grass 3; 1 yurt 3 for each player on grass 3; 250 groups of 6 wolves on dirt, more on larger maps
>
> Already on the map: the ground is WATER, SHALLOW, GRASS3, LEAVES, DESERT. Lands with numbers: 1, 2, 3, 5, 11, 21, 31, 41, 51.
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
> From the map real_world_world:
> ```rms
> <ELEVATION_GENERATION>
>
> create_elevation        2
> {
>   base_terrain                     DESERT
>   number_of_clumps 		15
>   number_of_tiles 		800
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
>
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 12 hills of up to 5 steps on leaves, more on larger maps; 4 hills of up to 5 steps on desert, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 12 hills of up to 5 steps on leaves, more on larger maps */
create_elevation 5 {
  base_terrain LEAVES
  number_of_tiles 1500
  number_of_clumps 12
  set_scale_by_size
  enable_balanced_elevation
}

/* 4 hills of up to 5 steps on desert, more on larger maps */
create_elevation 5 {
  base_terrain DESERT
  number_of_tiles 600
  number_of_clumps 4
  set_scale_by_size
  enable_balanced_elevation
}
```

---

### 29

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
> Already on the map: the ground is SNOW, SNOW_FOREST, ICE, MED_WATER, DEEP_WATER, DIRT_SNOW, GRASS_SNOW, DIRT.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object PLANT {
> 	set_place_for_every_player
> 	terrain_to_place_on DLC_WATER5
> 	find_closest
> 	set_gaia_object_only
> 	second_object DORADO
> }
> ```
> ```rms
> create_object SHORE_FISH {
> 	number_of_objects 19
> 	temp_min_distance_group_placement 3
> 	set_gaia_object_only
> 	set_scaling_to_map_size
> }
> ```
> ```rms
> create_object FISH {
> 	second_object SEA_ROCKS_2
> 	place_on_specific_land_id 1
> 	max_distance_to_players 0
> 	resource_delta 29800
> }
> ```
> ```rms
> create_object HAWK {
>    number_of_objects 1
>    set_scaling_to_map_size
> }
> ```
> ```rms
> create_object FISHING_SHIP {
> 	terrain_to_place_on SHALLOW
> 	set_place_for_every_player
> 	min_distance_to_players 6
> 	max_distance_to_players 6
> 	set_circular_placement
> 	force_placement
> }
> ```
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 40 snowpine trees, more on larger maps; 4 dorado, more on larger maps; 3 snapper, more on larger maps; 5 shore fish, more on larger maps; 2 wolves for each player; 2 wolves, each apart, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 40 snowpine trees, more on larger maps */
create_object SNOWPINETREE {
  number_of_objects 40
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}

/* 4 dorado, more on larger maps */
create_object DORADO {
  number_of_objects 4
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
}

/* 3 snapper, more on larger maps */
create_object SNAPPER {
  number_of_objects 3
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
}

/* 5 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 5
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}

/* 2 wolves for each player */
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players 30
  max_distance_to_players 40
}

/* 2 wolves, each apart, more on larger maps */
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
```

---

### 30

> **They ask:** We build a map script together, part by part. The wish: I need a map of the island of Pag in Croatia, with balanced team positions.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water 5 everywhere; a desert land of 4 percent at 90 10; a desert land of 4 percent at 80 20; a desert land of 4 percent at 70 30; a desert land of 4 percent at 60 40
> Heights: 45 hills of up to 2 steps, more on larger maps; 1 hill of up to 7 steps
> Forests: acaciaforest of 5 percent in 40 clumps on desert
> Ground: leaves of 1 percent in 1 clump on grass, drygrass of 5 percent in 12 clumps on desert
> Roads and fords: a way that joins all lands; on it water 5 becomes newshallow, water becomes newshallow, med water becomes water, deep water becomes water, water 4 becomes water
> Town: one Town Center; the usual villagers, 5 to 7 tiles from the town; one scout, 6 to 8 tiles from the town
> Near resources: 1 boar for each player, at least 10 tiles from the towns; 4 sheep for each player, at least 6 tiles from the towns; 2 groups of 2 sheep for each player, at least 8 tiles from the towns; 2 groups of 2 ibex for each player on desert, at least 15 tiles from the towns
> Far resources: more gold and stone, and five relics
> Wild things: 6 orangebush for each player, 10 to 12 tiles from the town; 3 dead trees for each player, at least 4 tiles from the towns; 2 bears on grass, more with more players; 10 olive trees, more on larger maps; 10 cypress trees, more on larger maps; 10 italian pine trees, more on larger maps
>
> Already on the map: the ground is DESERT, GRASS, SHALLOW.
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 45 hills of up to 2 steps, more on larger maps; 1 hill of up to 7 steps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 45 hills of up to 2 steps, more on larger maps */
create_elevation 2 {
  base_terrain DESERT
  number_of_clumps 45
  number_of_tiles 4000
  set_scale_by_groups
  enable_balanced_elevation
}

/* 1 hill of up to 7 steps */
create_elevation 7 {
  base_terrain GRASS
  number_of_clumps 1
  number_of_tiles 230400
}
```

---

### 31

> **They ask:** We build a map script together, part by part. The wish: I would like 4 hawks and grass 3 everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass 3 everywhere; a dirt snow land of 2 percent; a grass snow land of 97 percent; one beach land of 1 percent for every player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: leaves of 10 percent in 20 clumps on snow
> Roads and fords: a way that joins all players; on it water becomes beach
> Town: one Town Center; the usual villagers; 4 sheep for each player, 2 to 12 tiles from the town
> Near resources: 2 sheep for each player, 12 to 20 tiles from the town; 2 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 9 to 12 tiles from the town; 2 berries for each player, 8 to 18 tiles from the town; 3 gold for each player, 10 to 14 tiles from the town; 2 stone for each player, 10 to 14 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 4 hawks; 1 spearman for each player, 7 to 9 tiles from the town; 1 stable for each player, 8 to 14 tiles from the town; 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 2 marlin 1, each apart for each player on beach, 1 to 5 tiles from the town
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map NC_XMAS_TREE:
> ```rms
> <LAND_GENERATION>
> 	base_terrain								SNOW
>
> 	create_land
> 	{
> 		terrain_type							DIRT
> 		land_percent							100
> 		top_border								15
> 		left_border								15
> 		bottom_border							15
> 		right_border							15
> 		land_id									42
> 	}
>
> 	create_player_lands
> 	{
> 		terrain_type							GRASS_SNOW
> 		land_percent							10
> 		base_size								6
> 	}
> ```
> From the map BOP_Drought:
> ```rms
> <LAND_GENERATION>
> base_terrain BEACH
> create_player_lands
> {
> 	terrain_type DIRT
> 	land_percent 22
> 	top_border 7
> 	bottom_border 7
> 	right_border 7
> 	left_border 7
> }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass 3 everywhere; a dirt snow land of 2 percent; a grass snow land of 97 percent; one beach land of 1 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass 3 everywhere */
base_terrain GRASS3

/* a dirt snow land of 2 percent */
create_land {
  terrain_type DIRT_SNOW
  land_percent 2
  left_border 41
  right_border 41
  top_border 41
  bottom_border 41
  clumping_factor 10
  border_fuzziness 10
}

/* a grass snow land of 97 percent */
create_land {
  terrain_type GRASS_SNOW
  land_percent 97
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  border_fuzziness 100
  clumping_factor 15
  other_zone_avoidance_distance 0
}

/* one beach land of 1 percent for every player */
create_player_lands {
  terrain_type BEACH
  land_percent 1
  base_size 6
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  border_fuzziness 100
  clumping_factor 15
  set_zone_by_team
}
```

---

### 32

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
> Already on the map: the ground is GRASS2, GRASS, LEAVES, FOREST, WATER_GREEN, DIRT2.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> ```
> ```rms
> create_object VILLAGER {
> 	set_place_for_every_player
> 	temp_min_distance_group_placement 1
> 	find_closest
> }
> ```
> ```rms
> create_object SCYTHIAN_SCOUT {
> 	set_place_for_every_player
> 	max_distance_to_players 1
> }
> ```
> ```rms
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 9
> }
> ```
> ```rms
> create_object SHEEP {
> 	number_of_objects 3
> 	set_place_for_every_player
> 	temp_min_distance_group_placement 5
> 	find_closest
> 	terrain_to_place_on GRASS2
> }
> ```
>
> Now write part 7 of 10 and nothing else: what every player begins with: TOWN_CENTER, VILLAGER, SCOUT, then SHEEP near the town. The plan says: one Town Center; the usual villagers, 5 to 6 tiles from the town; one scout, 5 to 6 tiles from the town; 3 sheep for each player, 7 to 8 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the Town Center */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* one Town Center */
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
  actor_area 1040
  actor_area_radius 40
}

/* the usual villagers, 5 to 6 tiles from the town */
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 6
  set_circular_placement
}

/* one scout, 5 to 6 tiles from the town */
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 6
  set_circular_placement
}

/* 3 sheep for each player, 7 to 8 tiles from the town */
create_object SHEEP {
  number_of_objects 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 8
  set_circular_placement
  actor_area 6
  actor_area_radius 1
}
```

---

### 33

> **They ask:** We build a map script together, part by part. The wish: A map with 5 relics and 15 hills of up to 7 steps.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; a grass 2 land of 8 percent as land 350; one grass land of 85 percent for every player
> Heights: 15 hills of up to 7 steps, more on larger maps
> Forests: forest of 8 percent in 9 clumps, forest of 1 percent in 2 clumps on grass 2
> Ground: med water of 10 percent in 5 clumps on water, dirt of 6 percent in 6 clumps on grass, dirt 3 of 6 percent in 6 clumps on grass, grass 3 of 6 percent in 6 clumps on grass, grass of 3 percent in 3 clumps on grass 2
> Roads and fords: a way that joins all lands; on it water becomes grass 2, med water becomes grass 2, deep water becomes grass 2, beach becomes grass 2
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, 4 gold for each player, 3 gold in each of 3 groups, 4 stone in each of 2 groups
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 10 dorado, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map SYNC_Golden_Hill:
> ```rms
> <LAND_GENERATION>
>
> base_terrain WATER
>
> create_player_lands
> {
> terrain_type GRASS
> land_percent 100
> base_size 13
> set_zone_by_team
> other_zone_avoidance_distance 18
> }
>
> create_land
> {
> terrain_type GRASS3
> land_percent 100
> bottom_border 29
> top_border 29
> left_border 29
> right_border 29
> land_position 50 50
> base_size 11
> other_zone_avoidance_distance 10
> }
> ```
> From the map WiC_Golden_Hill:
> ```rms
> <LAND_GENERATION>
>
> base_terrain WATER
>
> create_player_lands
> {
>   terrain_type GRASS2
>   land_percent 100
>   base_size 14
>   border_fuzziness 12
> set_zone_by_team
> other_zone_avoidance_distance 15
> }
>
> create_land
> {
>   terrain_type GRASS3
>   land_percent 100
>   border_fuzziness 12
> bottom_border 30
> top_border 30
> left_border 30
> right_border 30
> other_zone_avoidance_distance 8
> }
>
> /* *********************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; a grass 2 land of 8 percent as land 350; one grass land of 85 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* a grass 2 land of 8 percent as land 350 */
create_land {
  terrain_type GRASS2
  land_percent 8
  top_border 37
  bottom_border 37
  left_border 37
  right_border 37
  border_fuzziness 15
  land_id 350
}

/* one grass land of 85 percent for every player */
create_player_lands {
  terrain_type GRASS
  land_percent 85
  base_size 14
  border_fuzziness 15
  clumping_factor 8
  set_zone_by_team
  other_zone_avoidance_distance 18
}
```

---

### 34

> **They ask:** We build a map script together, part by part. The wish: A map with palm desert of 7 percent in 14 clumps on desert and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one desert land of 35 percent for each player; a grass land of 400 tiles
> Heights: a few gentle hills
> Forests: palm desert of 7 percent in 14 clumps on desert, jungle of 3 percent in 6 clumps on grass, palm desert of 1 percent in 1 clump on beach
> Ground: med water of 35 percent in 10 clumps on water, deep water of 8 percent in 6 clumps on med water, grass 2 of 1 percent in 3 clumps on beach
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 1 boar for each player, 12 to 22 tiles from the town; 8 berries for each player, 8 to 18 tiles from the town; 5 gold for each player, 12 to 16 tiles from the town; 7 stone for each player, 14 to 18 tiles from the town; 2 sheep for each player, 12 to 25 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town
> Far resources: 5 relics, each apart
> Wild things: 4 macaw; 8 dorado, more on larger maps; 8 tuna, more on larger maps; 8 snapper, more on larger maps; 3 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, DESERT, GRASS, PALM_DESERT, MED_WATER, DEEP_WATER, JUNGLE, GRASS2.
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 1 boar for each player, 12 to 22 tiles from the town; 8 berries for each player, 8 to 18 tiles from the town; 5 gold for each player, 12 to 16 tiles from the town; 7 stone for each player, 14 to 18 tiles from the town; 2 sheep for each player, 12 to 25 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 boar for each player, 12 to 22 tiles from the town */
create_object BOAR {
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 22
}

/* 8 berries for each player, 8 to 18 tiles from the town */
create_object FORAGE {
  number_of_objects 8
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 18
  min_distance_group_placement 6
  max_distance_to_other_zones 7
}

/* 5 gold for each player, 12 to 16 tiles from the town */
create_object GOLD {
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

/* 7 stone for each player, 14 to 18 tiles from the town */
create_object STONE {
  number_of_objects 7
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

/* 2 sheep for each player, 12 to 25 tiles from the town */
create_object SHEEP {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 25
}

/* 4 deer for each player, 14 to 30 tiles from the town */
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

---

### 35

> **They ask:** We build a map script together, part by part. The wish: something with 2 pine trees for each player and 7 hills of up to 2 steps on dirt
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 7 hills of up to 2 steps on dirt, more on larger maps; 7 hills of up to 3 steps on desert, more on larger maps
> Forests: palm desert of 10 percent in 30 clumps on desert, palm desert of 4 percent in 10 clumps on dirt
> Ground: desert of 30 percent in 30 clumps on water, grass 3 of 2 percent in 27 clumps on dirt, med water of 40 percent in 6 clumps on water, deep water of 5 percent in 6 clumps on med water, deep water of 1 percent in 20 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 gold for each player, 5 stone for each player
> Far resources: 1 relic for each player, 20 to 30 tiles from the town; 5 relics, at least 25 tiles from the towns
> Wild things: 2 pine trees for each player; 3 pine trees for each player; 190 dorado, more on larger maps; 25 shore fish, more on larger maps; 4 hawks
>
> Already on the map: the ground is WATER, DIRT, DESERT, PALM_DESERT, GRASS3, MED_WATER, DEEP_WATER.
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 7 hills of up to 2 steps on dirt, more on larger maps; 7 hills of up to 3 steps on desert, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 7 hills of up to 2 steps on dirt, more on larger maps */
create_elevation 2 {
  base_terrain DIRT
  number_of_clumps 7
  number_of_tiles 600
  set_scale_by_groups
  set_scale_by_size
}

/* 7 hills of up to 3 steps on desert, more on larger maps */
create_elevation 3 {
  base_terrain DESERT
  number_of_clumps 7
  number_of_tiles 600
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 36

> **They ask:** We build a map script together, part by part. The wish: Desert oasis in a palm wood, only two relics, and give everyone a stable so it's all about horses
>
> The plan:
> Theme: Horsemen around a wooded oasis
> Players: in a circle
> Lands: dirt everywhere; a palm desert land of 60 percent; a water land of 5 percent; one dirt land of 30 percent for each player
> Heights: 14 hills of up to 7 steps, more on larger maps
> Forests: palm desert of 3 percent in 12 clumps on dirt
> Ground: med water of 2 percent in 3 clumps on water, deep water of 1 percent in 6 clumps on med water, grass of 4 percent in 8 clumps on dirt, desert of 5 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; one scout, 7 to 9 tiles from the town; the usual villagers; 7 sheep for each player, 2 to 12 tiles from the town
> Near resources: 2 sheep for each player, 5 deer for each player, 1 boar for each player, 2 berries for each player, 5 gold for each player, 3 stone for each player
> Far resources: 2 relics, each apart
> Wild things: 6 hawks; 6 macaw; 1 stable for each player; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps
>
> Already on the map: the ground is DIRT, PALM_DESERT, WATER, MED_WATER, DEEP_WATER.
>
> The words of `<TERRAIN_GENERATION>`:
> - `create_terrain` may hold: base_terrain TYPE; beach_terrain TYPE; spacing_to_other_terrain_types N; spacing_to_specific_terrain TYPE N; set_flat_terrain_only; land_percent %; number_of_clumps N; clumping_factor N; set_scale_by_size; set_scale_by_groups; set_avoid_player_start_areas N; height_limits N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_terrain PINE_FOREST {
> 	base_terrain DIRT3
> 	land_percent 4
> 	number_of_clumps 8
> 	set_scale_by_groups
> 	set_avoid_player_start_areas 15
> 	spacing_to_other_terrain_types 5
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
>
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: palm desert of 3 percent in 12 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* palm desert of 3 percent in 12 clumps on dirt */
create_terrain PALM_DESERT {
  base_terrain DIRT
  spacing_to_other_terrain_types 5
  land_percent 3
  number_of_clumps 12
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 37

> **They ask:** We build a map script together, part by part. The wish: battle royale forest nothing DE. short one
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass land of 100 tiles for every player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins players and the other lands; on it forest becomes snow forest
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: 60 siege onager for each player
>
> Already on the map: the ground is GRASS, SNOW_FOREST, FOREST, LEAVES. Lands with numbers: 1.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map SYNC_Team_Islands:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_teams_lands
> {
> replace_terrain GRASS ROAD2
> replace_terrain GRASS2 ROAD2
> replace_terrain GRASS3 ROAD2
> replace_terrain GRASS_SNOW ROAD2
> replace_terrain DIRT_SNOW ROAD2
> replace_terrain SNOW ROAD2
> replace_terrain WATER GRASS
> replace_terrain MED_WATER GRASS
> replace_terrain DEEP_WATER GRASS
> replace_terrain BEACH GRASS
> replace_terrain FOREST ROAD2
> replace_terrain PALM_DESERT ROAD2
> replace_terrain PINE_FOREST ROAD2
> replace_terrain SNOW_FOREST ROAD2
> replace_terrain DESERT ROAD2
> replace_terrain DIRT ROAD2
> replace_terrain DIRT2 ROAD2
> replace_terrain DIRT3 ROAD2
> terrain_cost WATER 5
> terrain_cost MED_WATER 7
> terrain_cost DEEP_WATER 15
> terrain_cost FOREST 7
> terrain_cost PALM_DESERT 7
> terrain_cost PINE_FOREST 7
> terrain_cost SNOW_FOREST 7
> terrain_cost DESERT 5
> terrain_cost DIRT 5
> terrain_cost DIRT2 5
> terrain_cost DIRT3 5
> terrain_cost DIRT_SNOW 5
> terrain_cost GRASS 2
> terrain_cost SNOW 2
> terrain_cost GRASS2 2
> terrain_cost GRASS3 2
> terrain_cost GRASS_SNOW 2
> terrain_cost BEACH 4
> terrain_cost ROAD2 1
> terrain_size WATER 6 1
> terrain_size DEEP_WATER 6 1
> terrain_size GRASS 1 0
> terrain_size GRASS2 1 0
> terrain_size GRASS3 1 0
> terrain_size SNOW 1 0
> terrain_size GRASS_SNOW 1 0
> terrain_size FOREST 3 1
> terrain_size PALM_DESERT 3 1
> terrain_size PINE_FOREST 3 1
> terrain_size SNOW_FOREST 3 1
> terrain_size DESERT 0 0
> terrain_size DIRT 0 0
> terrain_size DIRT2 0 0
> terrain_size DIRT3 0 0
> terrain_size DIRT_SNOW 0 0
> terrain_size ROAD2 0 0
> }
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins players and the other lands; on it forest becomes snow forest
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins players and the other lands; on it forest becomes snow forest */
create_connect_to_nonplayer_land {
  replace_terrain FOREST SNOW_FOREST
}
```

---

### 38

> **They ask:** We build a map script together, part by part. The wish: something with 6 hawks and 5 relics
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: med water of 35 percent in 10 clumps on water
> Roads and fords: a way that joins all lands; on it med water becomes water, water becomes beach
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town
> Near resources: 7 gold for each player, 9 to 16 tiles from the town; 6 stone for each player, 9 to 16 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town; 4 deer for each player, 14 to 25 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 6 hawks; 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 5 dorado, more on larger maps; 5 tuna, more on larger maps; 5 snapper, more on larger maps
>
> Already on the map: the ground is WATER, MED_WATER.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map RELIC_PONDS_AP:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_lands
> {
>   replace_terrain WATER BEACH
>   replace_terrain SHALLOW BEACH
>   terrain_cost WATER 4
>   terrain_cost FOREST 7
>   terrain_cost JUNGLE 7
>   terrain_cost BEACH 4
>   terrain_size WATER 4 1
>   terrain_size BEACH 3 1
>   terrain_size GRASS 0 0
>   terrain_size FOREST 3 1
>   terrain_size PINE_FOREST 3 1
> }
> ```
> From the map ES@Moats_v2:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
> replace_terrain MED_WATER     GRASS
> replace_terrain BEACH     	GRASS
> terrain_cost    MED_WATER     2
> terrain_cost    BEACH		2
> terrain_size    MED_WATER     3       0
> terrain_size    BEACH		3       0
> }
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all lands; on it med water becomes water, water becomes beach
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all lands; on it med water becomes water, water becomes beach */
create_connect_all_lands {
  replace_terrain MED_WATER WATER
  replace_terrain WATER BEACH
  terrain_cost MED_WATER 7
  terrain_cost WATER 7
  terrain_size MED_WATER 5 1
  terrain_size WATER 4 1
}
```

---

### 39

> **They ask:** We build a map script together, part by part. The wish: something with 3 hawks and 5 relics
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass 3 everywhere; a desert land of 2 percent; a dirt land of 97 percent; one beach land of 1 percent for every player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: dirt 2 of 10 percent in 20 clumps on dirt 3
> Roads and fords: a way that joins all players; on it water becomes beach
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player
> Near resources: 6 berries for each player, 2 sheep in each of 2 groups for each player, 4 deer for each player, 1 boar for each player, 2 gold for each player, 2 stone for each player
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 3 hawks; 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps
>
> Already on the map: the ground is GRASS3, DESERT, DIRT, BEACH, DIRT3, DIRT2, BAMBOO, PALM_DESERT.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> ```
> ```rms
> create_object SCYTHIAN_SCOUT {
> 	set_place_for_every_player
> 	max_distance_to_players 1
> }
> ```
> ```rms
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 9
> }
> ```
> ```rms
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 7
> }
> ```
> ```rms
> create_object VILLAGER_HUNTER_F  {
> 	set_place_for_every_player
> 	terrain_to_place_on SNOW
> 	max_distance_to_players 0
> 	second_object OUTPOST
> }
> ```
>
> Now write part 7 of 10 and nothing else: what every player begins with: TOWN_CENTER, VILLAGER, SCOUT, then SHEEP near the town. The plan says: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the Town Center */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* one Town Center */
create_object TOWN_CENTER {
  set_place_for_every_player
  group_placement_radius 18
  min_distance_to_players 0
  max_distance_to_players 0
}

/* the usual villagers */
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

/* one scout, 7 to 9 tiles from the town */
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}

/* 4 sheep for each player */
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 8
}
```

---

### 40

> **They ask:** We build a map script together, part by part. The wish: I would like 3 hawks and 24 hills of up to 1 steps on grass 3.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass 3 land of 75 percent for every player
> Heights: 24 hills of up to 1 steps on grass 3, more on larger maps
> Forests: pine forest of 8 percent in 24 clumps on grass 3, pine forest of 7 percent in 24 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all lands; on it water becomes shallow
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, 4 gold for each player
> Wild things: 3 hawks; 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps
>
> Already on the map: the ground is WATER, GRASS3, GRASS, PINE_FOREST.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map SYNC_Golden_Hill:
> ```rms
> <CONNECTION_GENERATION>
>
> create_connect_all_lands
> {
> replace_terrain WATER SHALLOW
> replace_terrain MED_WATER SHALLOW
> replace_terrain DEEP_WATER SHALLOW
> terrain_cost WATER 4
> terrain_cost MED_WATER 4
> terrain_cost DEEP_WATER 4
> terrain_size WATER 1 0
> terrain_size MED_WATER 1 0
> terrain_size DEEP_WATER 1 0
> }
> ```
> From the map WiC_Golden_Hill:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_lands
> {
>   replace_terrain LEAVES WATER
>   replace_terrain PINE_FOREST WATER
>   terrain_cost LEAVES 7
>   terrain_cost PINE_FOREST 9
>   terrain_cost DEEP_WATER 15
>   terrain_cost FOREST 7
>   terrain_cost PINE_FOREST 7
>   terrain_cost BEACH 7
>   terrain_size LEAVES 5 1
>   terrain_size PINE_FOREST 4 1
>   terrain_size FOREST 0 0
> }
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all lands; on it water becomes shallow
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all lands; on it water becomes shallow */
create_connect_all_lands {
  replace_terrain WATER SHALLOW
  terrain_size WATER 2 0
  terrain_cost WATER 3
}
```

---

### 41

> **They ask:** We build a map script together, part by part. The wish: I would like jungle of 9 percent in 15 clumps on grass and 2 jaguars for each player.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 65 percent for each player; a grass land of 1 percent as land 20; a grass land of 1 percent as land 25
> Heights: a few gentle hills
> Forests: jungle of 9 percent in 15 clumps on grass, jungle of 3 percent in 1 clump on grass, jungle of 1 percent in 3 clumps on grass
> Ground: shallow of 7 percent in 9 clumps on water, shallow of 1 percent in 15 clumps on water, shallow of 4 percent in 12 clumps on grass, shallow of 1 percent in 20 clumps on grass, med water of 15 percent in 20 clumps on water
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 turkeys for each player
> Near resources: 9 berries for each player, 7 gold for each player, 5 stone for each player, 2 turkeys in each of 2 groups for each player, 4 deer for each player, 1 javelina for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 2 jaguars for each player, 30 to 40 tiles from the town; 2 palm trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 6 macaw, more on larger maps; 2 jaguars in each of 3 groups, more on larger maps, 40 to 120 tiles from the town; 30 palm trees, more on larger maps, at least 8 tiles from the towns
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map SY_JDGrossrox:
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_land
> {
>   terrain_type JUNGLE
>   land_percent 100
>   border_fuzziness 15
>   clumping_factor 20
> top_border 90
> bottom_border 0
> }
>
> create_land
> {
>   terrain_type JUNGLE
>   land_percent 100
>   border_fuzziness 15
>   clumping_factor 20
> top_border 0
> bottom_border 90
> }
>
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   border_fuzziness 15
>   clumping_factor 20
> left_border 90
> right_border 0
> }
>
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   border_fuzziness 15
>   clumping_factor 20
> left_border 0
> right_border 90
> }
>
> create_player_lands
> {
>   terrain_type GRASS2
>   land_percent 55
> base_size 14
>   border_fuzziness 15
>   clumping_factor 20
> top_border 10
> bottom_border 10
> left_border 10
> right_border 10
> }
> ```
> From the map DESERTSTRIPES:
> ```rms
> <LAND_GENERATION>
> base_terrain DESERT
>
> create_player_lands
> {
>   terrain_type DIRT
>   land_percent 30
> base_size 14
>   border_fuzziness 15
>   clumping_factor 20
> }
>
> create_land
> {
>   terrain_type JUNGLE
>   land_percent 100
>   border_fuzziness 15
>   clumping_factor 20
> top_border 40
> bottom_border 10
> left_border 10
> right_border 40
> other_zone_avoidance_distance 5
> zone 1
> }
>
> create_land
> {
>   terrain_type JUNGLE
>   land_percent 100
>   border_fuzziness 15
>   clumping_factor 20
> top_border 10
> bottom_border 40
> left_border 40
> right_border 10
> other_zone_avoidance_distance 5
> zone 1
> }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one grass land of 65 percent for each player; a grass land of 1 percent as land 20; a grass land of 1 percent as land 25
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one grass land of 65 percent for each player */
create_player_lands {
  terrain_type GRASS
  land_percent 65
  base_size 12
  left_border 10
  set_zone_randomly
  border_fuzziness 7
  other_zone_avoidance_distance 4
  clumping_factor 15
}

/* a grass land of 1 percent as land 20 */
create_land {
  terrain_type GRASS
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 20
}

/* a grass land of 1 percent as land 25 */
create_land {
  terrain_type GRASS
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 25
}
```

---

### 42

> **They ask:** We build a map script together, part by part. The wish: el dorado battle royale lets gooo
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one shallow land of 1 percent for each player; a grass 2 land of 6 tiles as land 108 in the middle
> Heights: 1 hill of up to 4 steps
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all players; on it water becomes shallow
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: 10 barracks, 10 stable, 10 archery range
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map ZN@BR_ForestNothing:
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_player_lands
> {
>     terrain_type GRASS
>     number_of_tiles 100
> 	base_size 22
> 	circle_radius 40 0
> }
>
> create_land
> {
> 	terrain_type SNOW_FOREST
> 	number_of_tiles 0
> 	base_size 3
> 	land_position 50 50
> 	land_id 1
> }
>
> /* =================================================================================================== */
> ```
> From the map ZN@RingNothing2:
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands
> {
>     terrain_type GRASS
>     number_of_tiles 0
>     left_border 5
>     right_border 5
>     top_border 5
>     bottom_border 5
> 	base_size 10
> 	circle_radius 40 0
> }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one shallow land of 1 percent for each player; a grass 2 land of 6 tiles as land 108 in the middle
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one shallow land of 1 percent for each player */
create_player_lands {
  terrain_type SHALLOW
  land_percent 1
  base_size 3
  circle_radius 80 0
  other_zone_avoidance_distance 18
  clumping_factor 15
  zone 41
}

/* a grass 2 land of 6 tiles as land 108 in the middle */
create_land {
  terrain_type GRASS2
  number_of_tiles 6
  land_id 108
  land_position 50 50
  zone 40
}
```

---

[Next page](part_v1_04.md)
