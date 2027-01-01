# The workshop: from the plan to a part of the map, page 18 of 29

### 237

> **They ask:** We build a map script together, part by part. The wish: A map with water everywhere and 1 dorado.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one dirt land of 5 percent for every player
> Heights: 1 hill of up to 7 steps on grass
> Forests: palm desert of 5 percent in 24 clumps on dirt
> Ground: beach of 1 percent in 4 clumps on dirt, desert of 8 percent in 12 clumps on dirt, grass 3 of 5 percent in 12 clumps on dirt, med water of 50 percent in 12 clumps on water, grass 2 of 2 percent in 2 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 30 dorado, more on larger maps
>
> Already on the map: the ground is WATER, DIRT, GRASS.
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 1 hill of up to 7 steps on grass
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 1 hill of up to 7 steps on grass */
create_elevation 7 {
  base_terrain GRASS
  number_of_tiles 100000
  spacing 3
}
```

---

### 238

> **They ask:** We build a map script together, part by part. The wish: The river dried up. Sand everywhere, only puddles left, and jaguars.
>
> The plan:
> Theme: A riverbed after the water has gone
> Players: in a circle
> Lands: beach everywhere; one dirt land of 22 percent for each player
> Heights: 32 hills of up to 7 steps on beach
> Forests: jungle of 12 percent in 24 clumps on dirt
> Ground: dirt of 50 percent in 32 clumps on beach, water of 2 percent in 12 clumps on beach
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 turkeys for each player, 9 to 11 tiles from the town
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 12 to 16 tiles from the town; 2 turkeys for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 1 boar for each player, 13 to 15 tiles from the town; 3 deer for each player, 22 to 25 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 2 jaguars, more with more players, 40 to 50 tiles from the town; 2 palm forest trees for each player, 4 to 5 tiles from the town; 2 palm forest trees for each player; 10 shore fish, more on larger maps
>
> Already on the map: the ground is BEACH, DIRT, JUNGLE, WATER.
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 12 to 16 tiles from the town; 2 turkeys for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 1 boar for each player, 13 to 15 tiles from the town; 3 deer for each player, 22 to 25 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 7 gold for each player, 12 to 16 tiles from the town */
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  min_distance_group_placement 7
}

/* 5 stone for each player, 12 to 16 tiles from the town */
create_object STONE {
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  min_distance_group_placement 7
}

/* 2 turkeys for each player, 16 to 22 tiles from the town */
create_object TURKEY {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
}

/* 6 berries for each player, 10 to 12 tiles from the town */
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
}

/* 1 boar for each player, 13 to 15 tiles from the town */
create_object BOAR {
  number_of_objects 1
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 13
  max_distance_to_players 15
}

/* 3 deer for each player, 22 to 25 tiles from the town */
create_object DEER {
  number_of_objects 3
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 22
  max_distance_to_players 25
}
```

---

### 239

> **They ask:** We build a map script together, part by part. The wish: I would like 15 hills of up to 7 steps on grass and forest of 14 percent in 13 clumps on grass.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass land of 25 percent for each player
> Heights: 15 hills of up to 7 steps on grass, more on larger maps
> Forests: forest of 14 percent in 13 clumps on grass, pine forest of 20 percent in 5 clumps on forest
> Ground: grass 3 of 3 percent in 40 clumps on grass, grass 2 of 7 percent in 40 clumps on grass, dirt 3 of 1 percent in 15 clumps on grass, dirt of 1 percent in 20 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town
> Far resources: 5 relics, 4 gold for each player, 3 groups of 3 gold, 4 stone in each of 2 groups
> Wild things: wolves and hawks
>
> Already on the map: the ground is GRASS, FOREST, PINE_FOREST, GRASS3, GRASS2, DIRT3, DIRT.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object DEER {
> 	number_of_objects 3
> 	number_of_groups 3
> 	group_placement_radius 3
> 	set_loose_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 10
> 	max_distance_to_players 13
> 	set_circular_placement
> 	min_distance_group_placement 1
> 	avoid_forest_zone 1
> 	max_distance_to_other_zones 2
> 	temp_min_distance_group_placement 6
> 	terrain_to_place_on GRASS2
> }
> ```
> ```rms
> create_object BOAR {
> 	number_of_groups 2
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	avoid_forest_zone 1
> 	min_distance_to_players 12
> 	max_distance_to_players 16
> 	set_circular_placement
> }
> ```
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
> create_object FORAGE {
> 	number_of_objects 6
> 	group_placement_radius 3
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 9
> 	max_distance_to_players 13
> 	set_circular_placement
> 	min_distance_group_placement 4
> 	avoid_forest_zone 3
> }
> ```
>
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 6 berries for each player, 10 to 12 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 6 berries for each player, 10 to 12 tiles from the town */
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

/* 5 stone for each player, 14 to 18 tiles from the town */
create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
  min_distance_group_placement 7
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
  min_distance_group_placement 7
}
```

---

### 240

> **They ask:** We build a map script together, part by part. The wish: Mild climate, colourful ground, big patches of different soil, palms and fish. Everybody can reach everybody.
>
> The plan:
> Theme: A patchwork of soils under the palms
> Players: in a circle
> Lands: grass everywhere; one underbrush land of 1200 tiles for every player
> Heights: a few gentle hills
> Forests: jungle of 7 percent in 14 clumps on grass, junglegrass of 8 percent in 30 clumps on grass
> Ground: dirt 2 of 8 percent in 30 clumps on grass, leaves of 8 percent in 30 clumps on grass, underbrush of 8 percent in 30 clumps on grass, dirt mud of 8 percent in 30 clumps on grass
> Roads and fords: a way that joins all players; on it drygrass becomes leaves
> Town: one Town Center; the usual villagers, 5 to 7 tiles from the town; one scout, 6 to 8 tiles from the town
> Near resources: 6 berries for each player, 9 to 13 tiles from the town; 6 gold in each of 2 groups for each player, 10 to 16 tiles from the town; 5 stone for each player, 10 to 16 tiles from the town; 4 turkeys for each player, at least 6 tiles from the towns; 2 javelinas, each apart for each player on mangroveshallow, at least 14 tiles from the towns; 2 groups of 2 turkeys for each player on grass, at least 25 tiles from the towns
> Far resources: 4 gold for each player on grass, 4 stone for each player on grass, 5 relics on grass
> Wild things: 2 palm trees for each player; 3 palm trees for each player; 2 groups of 4 dorado for each player on water; 15 palm trees on grass, more on larger maps; 15 rain trees on grass, more on larger maps; 10 mangrove trees on mangroveshallow, more on larger maps
>
> Already on the map: the ground is GRASS, UNDERBRUSH, JUNGLE, DIRT2, LEAVES, DIRT_MUD.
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
> create_object DLC_MANGROVE_TREE {
> 	number_of_objects 2
> 	terrain_to_place_on DLC_MANGROVESHALLOW
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 4
> 	max_distance_to_players 5
> 	set_circular_placement
> 	min_distance_group_placement 1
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
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 palm trees for each player; 3 palm trees for each player; 2 groups of 4 dorado for each player on water; 15 palm trees on grass, more on larger maps; 15 rain trees on grass, more on larger maps; 10 mangrove trees on mangroveshallow, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 palm trees for each player */
create_object PALMTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  set_circular_placement
  min_distance_group_placement 1
}

/* 3 palm trees for each player */
create_object PALMTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
  min_distance_group_placement 1
}

/* 2 groups of 4 dorado for each player on water */
create_object DORADO {
  number_of_groups 2
  number_of_objects 4
  set_tight_grouping
  group_placement_radius 2
  temp_min_distance_group_placement 20
  set_gaia_object_only
  set_place_for_every_player
  max_distance_to_other_zones 4
  terrain_to_place_on WATER
  find_closest
  ignore_terrain_restrictions
  avoid_actor_area 998
  avoid_actor_area 999
}

/* 15 palm trees on grass, more on larger maps */
create_object PALMTREE {
  number_of_objects 15
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 9
  set_circular_placement
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 1
  terrain_to_place_on GRASS
}

/* 15 rain trees on grass, more on larger maps */
create_object DLC_RAINTREE {
  number_of_objects 15
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 9
  set_circular_placement
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 1
  terrain_to_place_on GRASS
}

/* 10 mangrove trees on mangroveshallow, more on larger maps */
create_object DLC_MANGROVE_TREE {
  number_of_objects 10
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 9
  set_circular_placement
  min_distance_group_placement 1
  temp_min_distance_group_placement 6
  avoid_forest_zone 1
  terrain_to_place_on DLC_MANGROVESHALLOW
}
```

---

### 241

> **They ask:** We build a map script together, part by part. The wish: The river dried up. Sand everywhere, only puddles left, and jaguars.
>
> The plan:
> Theme: A riverbed after the water has gone
> Players: in a circle
> Lands: beach everywhere; one dirt land of 22 percent for each player
> Heights: 32 hills of up to 7 steps on beach
> Forests: jungle of 12 percent in 24 clumps on dirt
> Ground: dirt of 50 percent in 32 clumps on beach, water of 2 percent in 12 clumps on beach
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 turkeys for each player, 9 to 11 tiles from the town
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 12 to 16 tiles from the town; 2 turkeys for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 1 boar for each player, 13 to 15 tiles from the town; 3 deer for each player, 22 to 25 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 2 jaguars, more with more players, 40 to 50 tiles from the town; 2 palm forest trees for each player, 4 to 5 tiles from the town; 2 palm forest trees for each player; 10 shore fish, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map SAND_RIVER_AP:
> ```rms
> <LAND_GENERATION>
> base_terrain SHALLOW
> create_player_lands
> {
>   terrain_type GRASS2
>   land_percent 100
>   base_size 14
>   border_fuzziness 15
>   clumping_factor 11
>   other_zone_avoidance_distance 20
>   set_zone_by_team
> }
> /* ****************************************************** */
> ```
> From the map WSVG_Sand_Maze:
> ```rms
> <LAND_GENERATION>
> base_terrain BEACH
>
>   create_player_lands
>   {
>     terrain_type GRASS
>     land_percent 100
>     base_size 14
>     border_fuzziness 15
>     clumping_factor 15
>     other_zone_avoidance_distance 15
> start_random
> percent_chance 95
> percent_chance 5
> set_zone_by_team
> end_random
>   }
>
>   create_land
>   {
>     terrain_type WATER
>     land_percent 100
>     border_fuzziness 15
>     clumping_factor 15
> bottom_border 40
> top_border 40
> left_border 40
> right_border 40
>     other_zone_avoidance_distance 15
>   }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: beach everywhere; one dirt land of 22 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* beach everywhere */
base_terrain BEACH

/* one dirt land of 22 percent for each player */
create_player_lands {
  terrain_type DIRT
  land_percent 22
  top_border 7
  bottom_border 7
  right_border 7
  left_border 7
}
```

---

### 242

> **They ask:** We build a map script together, part by part. The wish: something with 3 jaguars and jungle of 5 percent in 8 clumps on grass
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass land of 3 percent for every player
> Heights: 24 hills of up to 2 steps, more on larger maps
> Forests: jungle of 5 percent in 8 clumps on grass, jungle of 8 percent in 150 clumps on grass 2
> Ground: shallow of 5 percent in 8 clumps on grass, grass 3 of 5 percent in 12 clumps on grass, dirt of 5 percent in 12 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 turkeys for each player on grass, 9 to 11 tiles from the town
> Near resources: 7 gold for each player on grass, 12 to 16 tiles from the town; 5 stone for each player on grass, 12 to 16 tiles from the town; 2 turkeys in each of 2 groups for each player on grass, 14 to 30 tiles from the town; 6 berries for each player on grass, 10 to 12 tiles from the town; 2 boars for each player on grass, 16 to 22 tiles from the town; 4 deer for each player on grass, 18 to 24 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 3 jaguars, more with more players; 2 jungle trees for each player; 3 jungle trees for each player; 10 snapper, more on larger maps
>
> Already on the map: the ground is GRASS, SHALLOW, WATER, GRASS2, MED_WATER, JUNGLE, GRASS3, DIRT.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object DEER {
> 	number_of_objects 3
> 	number_of_groups 3
> 	group_placement_radius 3
> 	set_loose_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 10
> 	max_distance_to_players 13
> 	set_circular_placement
> 	min_distance_group_placement 1
> 	avoid_forest_zone 1
> 	max_distance_to_other_zones 2
> 	temp_min_distance_group_placement 6
> 	terrain_to_place_on GRASS2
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
> create_object BOAR {
>   number_of_groups 2
>   number_of_objects 1
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 14
>   max_distance_to_players 20
> }
> ```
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
>
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 7 gold for each player on grass, 12 to 16 tiles from the town; 5 stone for each player on grass, 12 to 16 tiles from the town; 2 turkeys in each of 2 groups for each player on grass, 14 to 30 tiles from the town; 6 berries for each player on grass, 10 to 12 tiles from the town; 2 boars for each player on grass, 16 to 22 tiles from the town; 4 deer for each player on grass, 18 to 24 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 7 gold for each player on grass, 12 to 16 tiles from the town */
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  min_distance_group_placement 7
  terrain_to_place_on GRASS
}

/* 5 stone for each player on grass, 12 to 16 tiles from the town */
create_object STONE {
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  min_distance_group_placement 7
  terrain_to_place_on GRASS
}

/* 2 turkeys in each of 2 groups for each player on grass, 14 to 30 tiles from the town */
create_object TURKEY {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
  terrain_to_place_on GRASS
}

/* 6 berries for each player on grass, 10 to 12 tiles from the town */
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  terrain_to_place_on GRASS
}

/* 2 boars for each player on grass, 16 to 22 tiles from the town */
create_object BOAR {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 22
  terrain_to_place_on GRASS
}

/* 4 deer for each player on grass, 18 to 24 tiles from the town */
create_object DEER {
  number_of_objects 4
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 18
  max_distance_to_players 24
  terrain_to_place_on GRASS
}
```

---

### 243

> **They ask:** We build a map script together, part by part. The wish: Make me a map with pine forest of 10 percent in 100 clumps on dirt 3 and 6 hawks, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: pine forest of 10 percent in 100 clumps on dirt 3, forest of 6 percent in 350 clumps on grass 3
> Ground: shallow of 5 percent in 100 clumps on water
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 5 sheep for each player, 6 to 8 tiles from the town
> Near resources: 3 stone for each player, 8 to 11 tiles from the town; 1 gold mine for each player on grass 3; 5 sheep, each apart for each player, 12 to 18 tiles from the town; 7 berries for each player, 7 to 9 tiles from the town; 4 deer for each player, 9 to 11 tiles from the town; 1 boar for each player, 7 to 13 tiles from the town
> Far resources: 10 relics on dirt 3, at least 10 tiles from the towns
> Wild things: 6 hawks; 4 macaw; 27 grave on leaves, more on larger maps; 3 oak trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is WATER, DIRT3, GRASS3, SHALLOW, LEAVES, PINE_FOREST, FOREST.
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
> create_object SCOUT {
> 	set_place_for_every_player
> 	min_distance_to_players 6
> 	max_distance_to_players 8
> 	set_circular_placement
> 	min_distance_group_placement 1
> 	terrain_to_place_on DIRT2
> }
> ```
> ```rms
> create_object SCYTHIAN_SCOUT {
> 	set_place_for_every_player
> 	max_distance_to_players 1
> }
> ```
> ```rms
> create_object SHEEP {
> 	number_of_objects 4
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 7
> 	max_distance_to_players 8
> 	set_circular_placement
> 	avoid_forest_zone 2
> }
> ```
> ```rms
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 7
> }
> ```
>
> Now write part 7 of 10 and nothing else: what every player begins with: TOWN_CENTER, VILLAGER, SCOUT, then SHEEP near the town. The plan says: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 5 sheep for each player, 6 to 8 tiles from the town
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
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}

/* 5 sheep for each player, 6 to 8 tiles from the town */
create_object SHEEP {
  number_of_objects 5
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
```

---

### 244

> **They ask:** We build a map script together, part by part. The wish: Everyone starts at an oasis and there is nothing but desert between us.
>
> The plan:
> Theme: An oasis for each town, and sand between them
> Players: in a circle
> Lands: desert everywhere; one dirt 2 land of 22 percent for every player; a dirt 3 land of 3 percent; a dirt 3 land of 2 percent; another a dirt 3 land of 2 percent
> Heights: 15 hills of up to 7 steps on desert, more on larger maps
> Forests: palm desert of 4 percent in 2 clumps on desert
> Ground: water of 2 percent in 12 clumps on palm desert, dirt of 12 percent in 4 clumps on desert, dirt of 5 percent in 16 clumps on desert, beach of 3 percent in 15 clumps on desert, quicksand of 3 percent in 15 clumps on desert
> Roads and fords: a way that joins all players; on it jungle becomes leaves
> Town: one Town Center; the usual villagers, 5 to 7 tiles from the town; one scout on dirt 2, 6 to 8 tiles from the town
> Near resources: 5 stone for each player; 4 sheep for each player; 2 groups of 2 goats for each player on dirt 2; 4 gazelles for each player on dirt 2; 2 boars, each apart for each player on dirt 2
> Far resources: 4 gold for each player; 5 relics; 4 gold on desert, more on larger maps; 4 stone on desert, more on larger maps
> Wild things: 2 groups of 6 orangebush for each player, at least 7 tiles from the towns; 2 wolves for each player, 30 to 40 tiles from the town; 2 palm trees for each player, 4 to 6 tiles from the town; 6 vulture, more on larger maps; 2 wolves in each of 6 groups, more on larger maps, at least 40 tiles from the towns; 7 fish, more on larger maps
>
> Already on the map: the ground is DESERT, DIRT2, DIRT3, GRASS2, JUNGLE, WATER, GRASS, PALM_DESERT.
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
> create_terrain DIRT {
> 	base_terrain DESERT
> 	land_percent 30
> 	number_of_clumps 30
> 	set_scale_by_groups
> 	terrain_mask 1
> }
> ```
> ```rms
> create_terrain GRASS3 {
> 	base_terrain GRASS
> 	land_percent 2
> 	number_of_clumps 2
> 	set_scale_by_groups
> 	terrain_mask 2
> 	set_avoid_player_start_areas 30
> }
> ```
>
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: water of 2 percent in 12 clumps on palm desert, dirt of 12 percent in 4 clumps on desert, dirt of 5 percent in 16 clumps on desert, beach of 3 percent in 15 clumps on desert, quicksand of 3 percent in 15 clumps on desert
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* water of 2 percent in 12 clumps on palm desert */
create_terrain WATER {
  base_terrain PALM_DESERT
  number_of_clumps 12
  spacing_to_other_terrain_types 2
  land_percent 2
  set_scale_by_groups
  clumping_factor 13
}

/* dirt of 12 percent in 4 clumps on desert */
create_terrain DIRT {
  base_terrain DESERT
  number_of_clumps 4
  spacing_to_other_terrain_types 1
  land_percent 12
  set_scale_by_groups
  terrain_mask 2
}

/* dirt of 5 percent in 16 clumps on desert */
create_terrain DIRT {
  base_terrain DESERT
  number_of_clumps 16
  spacing_to_other_terrain_types 1
  land_percent 5
  set_scale_by_size
}

/* beach of 3 percent in 15 clumps on desert */
create_terrain BEACH {
  base_terrain DESERT
  number_of_clumps 15
  spacing_to_other_terrain_types 1
  land_percent 3
  set_scale_by_size
  terrain_mask 1
}

/* quicksand of 3 percent in 15 clumps on desert */
create_terrain DLC_QUICKSAND {
  base_terrain DESERT
  number_of_clumps 15
  spacing_to_other_terrain_types 1
  land_percent 3
  set_scale_by_size
  terrain_mask 1
}
```

---

### 245

> **They ask:** We build a map script together, part by part. The wish: A map with 1 dorado and palm desert of 8 percent in 30 clumps on dirt.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 30 hills of up to 7 steps on dirt, more on larger maps
> Forests: palm desert of 8 percent in 30 clumps on dirt, palm desert of 4 percent in 20 clumps on desert
> Ground: shallow of 6 percent in 8 clumps on desert
> Roads and fords: a way that joins all players; on it water becomes grass 2, beach becomes grass 2
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, 4 gold for each player, 3 groups of 3 gold, 2 groups of 4 stone
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 2 palm forest trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is SHALLOW, DIRT, DESERT, PALM_DESERT.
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
> create_object OLIVE_TREE {
> 	number_of_objects 20
> 	terrain_to_place_on DIRT
> 	set_scaling_to_map_size
> 	avoid_forest_zone 1
> 	temp_min_distance_group_placement 5
> 	min_distance_to_players 12
> 	set_circular_placement
> }
> ```
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 2 palm forest trees for each player, 4 to 5 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 dorado, more on larger maps */
create_object DORADO {
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}

/* 1 tuna, more on larger maps */
create_object TUNA {
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 4
}

/* 1 snapper, more on larger maps */
create_object SNAPPER {
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}

/* 1 marlin 2, more on larger maps */
create_object MARLIN2 {
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}

/* 25 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}

/* 2 palm forest trees for each player, 4 to 5 tiles from the town */
create_object PALM_FOREST_TREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}
```

---

### 246

> **They ask:** We build a map script together, part by part. The wish: something with water everywhere and jungle of 9 percent in 15 clumps on grass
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
> Already on the map: the ground is WATER, GRASS, SHALLOW, MED_WATER, DEEP_WATER, JUNGLE, DIRT, GRASS3. Lands with numbers: 20, 25.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object DEER {
> 	number_of_objects 3
> 	number_of_groups 3
> 	group_placement_radius 3
> 	set_loose_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 10
> 	max_distance_to_players 13
> 	set_circular_placement
> 	min_distance_group_placement 1
> 	avoid_forest_zone 1
> 	max_distance_to_other_zones 2
> 	temp_min_distance_group_placement 6
> 	terrain_to_place_on GRASS2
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
> create_object BOAR {
>   number_of_groups 2
>   number_of_objects 1
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 14
>   max_distance_to_players 20
> }
> ```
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
>
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 9 berries for each player, 7 gold for each player, 5 stone for each player, 2 turkeys in each of 2 groups for each player, 4 deer for each player, 1 javelina for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 9 berries for each player */
create_object FORAGE {
  number_of_objects 9
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  min_distance_group_placement 6
}

/* 7 gold for each player */
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  min_distance_group_placement 7
}

/* 5 stone for each player */
create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 18
}

/* 2 turkeys in each of 2 groups for each player */
create_object TURKEY {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}

/* 4 deer for each player */
create_object DEER {
  number_of_objects 4
  group_variance 1
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}

/* 1 javelina for each player */
create_object JAVELINA {
  number_of_objects 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
}
```

---

### 247

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 80 hills of up to 7 steps on dirt 3 and 6 hawks, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass land of 16 percent for each player
> Heights: 80 hills of up to 7 steps on dirt 3, more on larger maps
> Forests: forest of 7 percent in 14 clumps on grass, forest of 4 percent in 10 clumps on grass, pine forest of 2 percent in 16 clumps on dirt 3, pine forest of 2 percent in 12 clumps on dirt
> Ground: grass 2 of 2 percent in 24 clumps on grass, dirt 2 of 2 percent in 24 clumps on dirt 3
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep in each of 2 groups for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 2 relics, each apart; 4 gold for each player; 3 groups of 3 gold; 4 stone in each of 2 groups
> Wild things: 6 hawks; 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS, DIRT3, DIRT, FOREST, PINE_FOREST, GRASS2, DIRT2.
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
>
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 80 hills of up to 7 steps on dirt 3, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 80 hills of up to 7 steps on dirt 3, more on larger maps */
create_elevation 7 {
  base_terrain DIRT3
  number_of_clumps 80
  number_of_tiles 64000
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 248

> **They ask:** We build a map script together, part by part. The wish: something with 3 relics
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town
> Near resources: berries, gold, stone, boars and deer
> Far resources: 3 relics, more on larger maps; 2 relics, more with more players
> Wild things: wolves and hawks
>
> Already on the map: the ground is not yet laid.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 3 relics, more on larger maps; 2 relics, more with more players
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 3 relics, more on larger maps */
create_object RELIC {
  number_of_objects 3
  set_gaia_object_only
  set_scaling_to_map_size
}

/* 2 relics, more with more players */
create_object RELIC {
  number_of_objects 2
  set_gaia_object_only
  set_scaling_to_player_number
}
```

---

### 249

> **They ask:** We build a map script together, part by part. The wish: Early spring: grass with snow still lying on it, and a barracks for everybody at the start.
>
> The plan:
> Theme: Snow lingering on the grass, soldiers already housed
> Players: in a circle
> Lands: grass 2 everywhere; one grass land of 85 percent for every player
> Heights: 5 hills of up to 5 steps, more on larger maps; 10 hills of up to 3 steps, more on larger maps
> Forests: snow forest of 9 percent in 10 clumps on grass, pine forest of 1 percent in 3 clumps on grass
> Ground: snow of 12 percent in 20 clumps on grass, grass snow of 2 percent in 24 clumps on grass, dirt snow of 2 percent in 30 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 11 to 15 tiles from the town; 5 stone for each player, 11 to 15 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 1 barracks for each player; 3 snowpine trees for each player; 30 snowpine trees, more on larger maps; 2 wolves for each player; 6 hawks, more on larger maps; 2 dorado, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map GLACIER_AP:
> ```rms
> <LAND_GENERATION>
> base_terrain ICE
> create_player_lands
> {
> terrain_type SNOW
> land_percent 40
> base_size 14
> bottom_border 2
> top_border 2
> left_border 2
> right_border 2
> border_fuzziness 10
> clumping_factor 10
> start_random
> percent_chance 50
> 	other_zone_avoidance_distance 10
> percent_chance 50
> 	other_zone_avoidance_distance 5
> end_random
>
> }
> /* ****************************************************** */
> ```
> From the map BASIN:
> ```rms
> <LAND_GENERATION>
> base_terrain SNOW
>
>   create_player_lands
>   {
>     terrain_type GRASS
>     land_percent 100
>     base_size 10
>     border_fuzziness 15
>     clumping_factor 15
>     left_border 12
>     right_border 12
>     top_border 12
>     bottom_border 12
>   }
> start_random
> percent_chance 50
>   create_land
>   {
>     terrain_type WATER
>     land_percent 100
>     border_fuzziness 15
>     clumping_factor 15
>     left_border 40
>     right_border 40
>     top_border 40
>     bottom_border 40
>   }
> end_random
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass 2 everywhere; one grass land of 85 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass 2 everywhere */
base_terrain GRASS2

/* one grass land of 85 percent for every player */
create_player_lands {
  terrain_type GRASS
  land_percent 85
  base_size 9
  border_fuzziness 15
  zone 1
  other_zone_avoidance_distance 7
}
```

---

[Next page](part_v1_19.md)
