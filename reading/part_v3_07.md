# More parts of real maps, page 7 of 15

### 94

> **They ask:** We build a map script together, part by part. The wish: I would like 3 macaw and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: leaves everywhere; one grass land of 40 percent for every player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: dirt of 1 percent in 6 clumps on grass, med water of 40 percent in 6 clumps on water, deep water of 5 percent in 6 clumps on med water, deep water of 1 percent in 20 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map SYNC_Golden_Crater:
> ```rms
> <LAND_GENERATION>
>
> base_terrain DIRT
>
> create_player_lands
> {
> terrain_type DIRT
> land_percent 100
> base_size 15
> base_elevation 6
> clumping_factor 15
> border_fuzziness 5
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
> ```
> From the map DEVASTATION:
> ```rms
> <LAND_GENERATION>
>
> base_terrain LEAVES
>
> create_player_lands
> {
>  terrain_type LEAVES
>  land_percent 100
>  base_size 14
>  clumping_factor 10
>  border_fuzziness 15
> }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: leaves everywhere; one grass land of 40 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* leaves everywhere */
base_terrain LEAVES

/* one grass land of 40 percent for every player */
create_player_lands {
  terrain_type GRASS
  land_percent 40
  border_fuzziness 15
  clumping_factor 12
  base_size 14
  bottom_border 15
  top_border 15
  left_border 15
  right_border 15
}
```

---

### 95

> **They ask:** We build a map script together, part by part. The wish: something with 1 dorado and dirt everywhere
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 10 percent for every player
> Heights: 24 hills of up to 3 steps, more on larger maps
> Forests: pine forest of 15 percent in 24 clumps on dirt
> Ground: dirt snow of 10 percent in 24 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 20 dorado, more on larger maps
>
> Already on the map: the ground is DIRT, WATER, PINE_FOREST.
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
> create_terrain DIRT2 {
> 	base_terrain GRASS
> 	land_percent 8
> 	number_of_clumps 30
> 	terrain_mask 1
> }
> ```
>
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: dirt snow of 10 percent in 24 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* dirt snow of 10 percent in 24 clumps on dirt */
create_terrain DIRT_SNOW {
  base_terrain DIRT
  land_percent 10
  number_of_clumps 24
  set_scale_by_groups
}
```

---

### 96

> **They ask:** We build a map script together, part by part. The wish: Make me a map with bamboo of 360 tiles in 1 clump on water and water everywhere, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one shallow land of 3 percent for each player; a grass land of 360 tiles; another grass land of 360 tiles; another grass land of 360 tiles
> Heights: a few gentle hills
> Forests: bamboo of 360 tiles in 1 clump on water, forest of 360 tiles in 1 clump on water, jungle of 360 tiles in 1 clump on water, palm desert of 360 tiles in 1 clump on water
> Ground: grass 2 of 360 tiles in 1 clump on water, grass 3 of 360 tiles in 1 clump on water, leaves of 360 tiles in 1 clump on water, desert of 360 tiles in 1 clump on water, dirt of 360 tiles in 1 clump on water
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: 3 relics, each apart on grass; 5 relics, at least 25 tiles from the towns
> Wild things: 1 transport ship for each player, 6 to 15 tiles from the town; 1 fishing ship for each player, 6 to 15 tiles from the town; 12 groups of 25 tree f on grass; 6 groups of 15 pine trees on grass; 20 tree e in each of 24 groups on grass 2; 15 tree d in each of 4 groups on grass 3
>
> Already on the map: the ground is WATER, SHALLOW, GRASS, GRASS2, GRASS3, LEAVES, DESERT, DIRT, DIRT2, DIRT3, ROAD, SNOW, GRASS_SNOW, DIRT_SNOW, ROAD2, BAMBOO, FOREST, JUNGLE, PALM_DESERT, PINE_FOREST, SNOW_FOREST, ICE, MED_WATER, DEEP_WATER.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 1 transport ship for each player, 6 to 15 tiles from the town; 1 fishing ship for each player, 6 to 15 tiles from the town; 12 groups of 25 tree f on grass; 6 groups of 15 pine trees on grass; 20 tree e in each of 24 groups on grass 2; 15 tree d in each of 4 groups on grass 3
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 transport ship for each player, 6 to 15 tiles from the town */
create_object TRANSPORT_SHIP {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 15
}

/* 1 fishing ship for each player, 6 to 15 tiles from the town */
create_object FISHING_SHIP {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 15
}

/* 12 groups of 25 tree f on grass */
create_object TREE_F {
  number_of_groups 12
  number_of_objects 25
  group_variance 1
  set_tight_grouping
  terrain_to_place_on GRASS
  temp_min_distance_group_placement 12
}

/* 6 groups of 15 pine trees on grass */
create_object PINETREE {
  number_of_groups 6
  number_of_objects 15
  group_variance 1
  set_tight_grouping
  terrain_to_place_on GRASS
  temp_min_distance_group_placement 10
}

/* 20 tree e in each of 24 groups on grass 2 */
create_object TREE_E {
  number_of_groups 24
  number_of_objects 20
  group_variance 1
  set_tight_grouping
  terrain_to_place_on GRASS2
  temp_min_distance_group_placement 8
}

/* 15 tree d in each of 4 groups on grass 3 */
create_object TREE_D {
  number_of_groups 4
  number_of_objects 15
  group_variance 1
  set_tight_grouping
  terrain_to_place_on GRASS3
  temp_min_distance_group_placement 6
}
```

---

### 97

> **They ask:** We build a map script together, part by part. The wish: I would like 3 hawks and dirt everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: dirt everywhere; a leaves land of 2 percent; one grass 3 land of 99 percent for every player
> Heights: a few gentle hills
> Forests: bamboo of 14 percent in 15 clumps on grass 3
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, 4 gold for each player
> Wild things: 3 hawks; 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map SYNC_Golden_Crater:
> ```rms
> <LAND_GENERATION>
>
> base_terrain DIRT
>
> create_player_lands
> {
> terrain_type DIRT
> land_percent 100
> base_size 15
> base_elevation 6
> clumping_factor 15
> border_fuzziness 5
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
> ```
> From the map ZN@Deadwood:
> ```rms
> <LAND_GENERATION>
>
> base_terrain LEAVES
>
> create_player_lands {
> 	terrain_type DIRT2
> 	land_percent 29
> 	other_zone_avoidance_distance 10
> 	base_size 12
> }
>
>
> /* =================================================================================================== */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: dirt everywhere; a leaves land of 2 percent; one grass 3 land of 99 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* dirt everywhere */
base_terrain DIRT

/* a leaves land of 2 percent */
create_land {
  terrain_type LEAVES
  land_percent 2
  top_border 44
  bottom_border 44
  right_border 44
  left_border 44
  border_fuzziness 1
}

/* one grass 3 land of 99 percent for every player */
create_player_lands {
  terrain_type GRASS3
  base_size 8
  land_percent 99
  other_zone_avoidance_distance 20
  set_zone_by_team
  border_fuzziness 1
}
```

---

### 98

> **They ask:** We build a map script together, part by part. The wish: A map with 4 gold in each of 4 groups and 1 yurt for each player.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass 3 everywhere; one grass 2 land of 10 percent for every player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: grass 3 of 5 percent in 80 clumps on dirt 3
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 groups of 2 sheep for each player, 1 boar for each player, 5 gold in each of 2 groups for each player, 4 stone in each of 2 groups for each player, 6 berries for each player
> Far resources: 4 gold in each of 4 groups, 4 stone in each of 4 groups, 1 relic for each player, 3 relics
> Wild things: 1 yurt for each player, 10 to 12 tiles from the town; 1 yurt 3 for each player, 10 to 12 tiles from the town; 1 yurt 8 for each player, 10 to 12 tiles from the town; 2 outpost, each apart for each player; 4 hawks, more on larger maps
>
> Already on the map: the ground is GRASS3, GRASS2, DIRT3, PINE_FOREST, FOREST.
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
> create_object HAWK {
>    number_of_objects 1
>    set_scaling_to_map_size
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
> create_object SHORE_FISH {
> 	number_of_groups 10
> 	set_scaling_to_map_size
> 	set_gaia_object_only
> 	temp_min_distance_group_placement 5
> }
> ```
> ```rms
> create_object WOLF {
> 	number_of_objects 2
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 30
> 	max_distance_to_players 40
> 	set_circular_placement
> 	min_distance_group_placement 1
> }
> ```
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 1 yurt for each player, 10 to 12 tiles from the town; 1 yurt 3 for each player, 10 to 12 tiles from the town; 1 yurt 8 for each player, 10 to 12 tiles from the town; 2 outpost, each apart for each player; 4 hawks, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 yurt for each player, 10 to 12 tiles from the town */
create_object YURT {
  number_of_objects 1
  set_loose_grouping
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
}

/* 1 yurt 3 for each player, 10 to 12 tiles from the town */
create_object YURT3 {
  number_of_objects 1
  set_loose_grouping
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
}

/* 1 yurt 8 for each player, 10 to 12 tiles from the town */
create_object YURT8 {
  number_of_objects 1
  set_loose_grouping
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
}

/* 2 outpost, each apart for each player */
create_object OUTPOST {
  number_of_objects 1
  number_of_groups 2
  set_place_for_every_player
  min_distance_group_placement 15
  min_distance_to_players 15
  max_distance_to_players 15
}

/* 4 hawks, more on larger maps */
create_object HAWK {
  number_of_objects 4
  set_scaling_to_map_size
}
```

---

### 99

> **They ask:** We build a map script together, part by part. The wish: A map with pine forest of 10 percent in 9 clumps and 4 gold for each player.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; a water land of 30 percent
> Heights: 14 hills of up to 7 steps, more on larger maps
> Forests: pine forest of 10 percent in 9 clumps
> Ground: med water of 30 percent in 15 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 25 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 4 gold for each player, 5 relics
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 pine trees for each player, 4 to 6 tiles from the town; 20 pine trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, PINE_FOREST.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map ATLANTIC:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
> start_random
> percent_chance 50
>   replace_terrain WATER BEACH
>   replace_terrain MED_WATER BEACH
>   replace_terrain DEEP_WATER BEACH
> percent_chance 50
>   replace_terrain WATER SHALLOW
>   replace_terrain MED_WATER SHALLOW
>   replace_terrain DEEP_WATER SHALLOW
> end_random
>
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
> ```
> From the map EMIGRATION:
> ```rms
> <CONNECTION_GENERATION>
> start_random
> percent_chance 50
>       create_connect_all_lands
>       {
>         replace_terrain WATER         SHALLOW
>         replace_terrain MED_WATER     SHALLOW
>         replace_terrain DEEP_WATER    SHALLOW
>
>         terrain_cost    WATER         7
>         terrain_cost    MED_WATER     9
>         terrain_cost    DEEP_WATER    15
>         terrain_cost    GRASS         2
>         terrain_cost    FOREST        7
>         terrain_cost    PINE_FOREST   7
>         terrain_cost    BEACH         7
>         terrain_size    WATER         2       1
>         terrain_size    MED_WATER     2       1
>         terrain_size    DEEP_WATER    2       1
>         terrain_size    GRASS         0       0
>         terrain_size    FOREST        0       0
>         terrain_size    PINE_FOREST   0       0
>       }
> end_random
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow */
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost GRASS 2
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost BEACH 7
  terrain_size WATER 2 1
  terrain_size MED_WATER 2 1
  terrain_size DEEP_WATER 2 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

---

### 100

> **They ask:** We build a map script together, part by part. The wish: something with 24 hills of up to 3 steps and pine forest of 15 percent in 24 clumps on dirt
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 10 percent for every player
> Heights: 24 hills of up to 3 steps, more on larger maps
> Forests: pine forest of 15 percent in 24 clumps on dirt
> Ground: dirt snow of 10 percent in 24 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 20 dorado, more on larger maps
>
> Already on the map: the ground is DIRT, WATER.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: pine forest of 15 percent in 24 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* pine forest of 15 percent in 24 clumps on dirt */
create_terrain PINE_FOREST {
  base_terrain DIRT
  land_percent 15
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

---

### 101

> **They ask:** We build a map script together, part by part. The wish: A map with 2 oak trees for each player and 5 gold in each of 5 groups.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass 2 everywhere; one grass land of 5 percent for every player
> Heights: a few gentle hills
> Forests: pine forest of 9 percent in 10 clumps on grass 2, forest of 1 percent in 5 clumps on grass
> Ground: water of 5 percent in 6 clumps on grass 2, another water of 5 percent in 6 clumps on grass 2, another water of 5 percent in 6 clumps on grass 2, another water of 5 percent in 6 clumps on grass 2, another water of 5 percent in 6 clumps on grass 2
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 12 to 22 tiles from the town; 6 gold in each of 2 groups for each player, 12 to 18 tiles from the town; 4 stone in each of 2 groups for each player, 12 to 18 tiles from the town; 6 berries for each player, 8 to 18 tiles from the town
> Far resources: 5 gold in each of 5 groups, at least 30 tiles from the towns; 5 stone in each of 4 groups, at least 30 tiles from the towns; 5 relics, each apart, at least 25 tiles from the towns
> Wild things: 2 oak trees for each player; 3 oak trees for each player; 19 dorado, more on larger maps; 1 tuna; 1 snapper; 6 marlin 2, more on larger maps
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
> create_terrain DIRT {
> 	base_terrain DESERT
> 	land_percent 30
> 	number_of_clumps 30
> 	set_scale_by_groups
> 	terrain_mask 1
> }
> ```
> ```rms
> create_terrain DIRT3 {
> 	base_terrain GRASS
> 	number_of_clumps 8
> 	land_percent 3
> 	set_scale_by_groups
> 	terrain_mask 1
> }
> ```
>
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: water of 5 percent in 6 clumps on grass 2, another water of 5 percent in 6 clumps on grass 2, another water of 5 percent in 6 clumps on grass 2, another water of 5 percent in 6 clumps on grass 2, another water of 5 percent in 6 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* water of 5 percent in 6 clumps on grass 2 */
create_terrain WATER {
  base_terrain GRASS2
  spacing_to_other_terrain_types 5
  land_percent 5
  number_of_clumps 6
  clumping_factor 18
  set_scale_by_groups
  set_avoid_player_start_areas
  set_flat_terrain_only
}

/* another water of 5 percent in 6 clumps on grass 2 */
create_terrain WATER {
  base_terrain GRASS2
  spacing_to_other_terrain_types 5
  land_percent 5
  number_of_clumps 6
  clumping_factor 15
  set_scale_by_groups
  set_avoid_player_start_areas
  set_flat_terrain_only
}

/* another water of 5 percent in 6 clumps on grass 2 */
create_terrain WATER {
  base_terrain GRASS2
  spacing_to_other_terrain_types 5
  land_percent 5
  number_of_clumps 6
  clumping_factor 12
  set_scale_by_groups
  set_avoid_player_start_areas
  set_flat_terrain_only
}

/* another water of 5 percent in 6 clumps on grass 2 */
create_terrain WATER {
  base_terrain GRASS2
  spacing_to_other_terrain_types 5
  land_percent 5
  number_of_clumps 6
  clumping_factor 9
  set_scale_by_groups
  set_avoid_player_start_areas
  set_flat_terrain_only
}

/* another water of 5 percent in 6 clumps on grass 2 */
create_terrain WATER {
  base_terrain GRASS2
  spacing_to_other_terrain_types 5
  land_percent 5
  number_of_clumps 6
  clumping_factor 6
  set_scale_by_groups
  set_avoid_player_start_areas
  set_flat_terrain_only
}
```

---

### 102

> **They ask:** We build a map script together, part by part. The wish: something with forest of 16 percent in 10 clumps on grass 2 and 1 dorado
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: med water everywhere; one grass land of 15 percent for every player
> Heights: a few gentle hills
> Forests: forest of 16 percent in 10 clumps on grass 2, forest of 1 percent in 3 clumps on grass 2
> Ground: grass 3 of 4 percent in 16 clumps on grass, dirt of 2 percent in 24 clumps on grass 2, grass of 1 percent in 12 clumps on grass 2, dirt of 1 percent in 12 clumps on grass, dirt 3 of 2 percent in 30 clumps on grass 2
> Roads and fords: a way that joins all players; on it med water becomes grass, beach becomes grass
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 20 oak trees, more on larger maps, at least 8 tiles from the towns
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map ES@Moats_v2:
> ```rms
> <LAND_GENERATION>
> base_terrain MED_WATER
>
> create_player_lands
> {
> terrain_type                     GRASS
> land_percent                     15
> base_size                        12
> other_zone_avoidance_distance    16
> }
>
> /* ****************************************************** */
> ```
> From the map GOLDEN_ATOLL:
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_land
> {
> 	terrain_type MED_WATER
> 	land_percent 100
> 	top_border 30
> 	bottom_border 30
> 	right_border 30
> 	left_border 30
> 	other_zone_avoidance_distance 15
> }
> create_player_lands
> {
> 	terrain_type DIRT
> 	land_percent 50
> 	top_border 5
> 	bottom_border 5
> 	right_border 5
> 	left_border 5
> 	base_size 9
> 	other_zone_avoidance_distance 10
> }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: med water everywhere; one grass land of 15 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* med water everywhere */
base_terrain MED_WATER

/* one grass land of 15 percent for every player */
create_player_lands {
  terrain_type GRASS
  land_percent 15
  base_size 14
  other_zone_avoidance_distance 16
}
```

---

### 103

> **They ask:** We build a map script together, part by part. The wish: I would like 5 relics and 3 macaw.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: forest of 20 percent in 30 clumps on grass 2
> Ground: water of 2 percent in 30 clumps on shallow
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS2, FOREST, SHALLOW.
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
> create_terrain DIRT2 {
> 	base_terrain GRASS
> 	land_percent 8
> 	number_of_clumps 30
> 	terrain_mask 1
> }
> ```
>
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: water of 2 percent in 30 clumps on shallow
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* water of 2 percent in 30 clumps on shallow */
create_terrain WATER {
  base_terrain SHALLOW
  land_percent 2
  number_of_clumps 30
  set_scale_by_groups
}
```

---

### 104

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 6 hawks and 3 relics, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass 2 land of 10 percent for each player; a water land of 20 percent; another water land of 20 percent
> Heights: a few gentle hills
> Forests: pine forest of 2 percent in 5 clumps on grass 2, forest of 10 percent in 27 clumps on grass
> Ground: med water of 2 percent in 10 clumps on water
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, beach becomes shallow
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 1 boar for each player, 12 to 22 tiles from the town; 8 berries for each player, 8 to 18 tiles from the town; 3 gold for each player, 12 to 16 tiles from the town; 3 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 12 to 30 tiles from the town
> Far resources: 3 relics, each apart; 4 gold for each player; 3 groups of 3 gold; 2 groups of 4 stone
> Wild things: 6 hawks; 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 25 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS, GRASS2, WATER, PINE_FOREST, FOREST, MED_WATER.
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
> From the map ANCIENT_LAKE_AP:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_teams_lands
> {
>   replace_terrain WATER SHALLOW
>   replace_terrain MED_WATER SHALLOW
>   replace_terrain DEEP_WATER SHALLOW
>   replace_terrain BEACH SHALLOW
>   terrain_cost WATER 4
>   terrain_cost MED_WATER 7
>   terrain_cost DEEP_WATER 12
>   terrain_cost FOREST 7
>   terrain_cost BEACH 4
>   terrain_size WATER 6 1
>   terrain_size MED_WATER 6 1
>   terrain_size DEEP_WATER 6 1
>   terrain_size BEACH 3 1
>   terrain_size GRASS 0 0
>   terrain_size FOREST 0 0
> }
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, beach becomes shallow
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, beach becomes shallow */
create_connect_all_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  replace_terrain BEACH SHALLOW
  terrain_cost WATER 4
  terrain_cost MED_WATER 7
  terrain_cost DEEP_WATER 12
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost BEACH 4
  terrain_size WATER 3 1
  terrain_size MED_WATER 3 1
  terrain_size DEEP_WATER 3 1
  terrain_size BEACH 3 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

---

### 105

> **They ask:** We build a map script together, part by part. The wish: something with 4 gold for each player and 2 snowpine trees for each player
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: snow everywhere; one snow land of 30 percent for every player; a ice land of 60 percent
> Heights: 12 hills of up to 7 steps on snow, more on larger maps
> Forests: snow forest of 9 percent in 12 clumps on snow
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 7 gold for each player
> Far resources: 4 gold for each player, 27 to 33 tiles from the town; 2 groups of 3 gold, more on larger maps, at least 45 tiles from the towns; 3 stone, more on larger maps, at least 45 tiles from the towns; 5 relics on ice, at least 22 tiles from the towns
> Wild things: 2 snowpine trees for each player; 3 snowpine trees for each player; 30 snowpine trees, more on larger maps; 2 wolves for each player; 2 wolves, each apart, more on larger maps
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
> From the map SYNC_Ghost_Lake:
> ```rms
> <LAND_GENERATION>
>
> base_terrain SNOW
>
> create_player_lands
> {
> terrain_type SNOW
> land_percent 30
> base_size 12
> other_zone_avoidance_distance 10
> zone 1
> }
>
> create_land
> {
> terrain_type ICE
> land_percent 60
> left_border 18
> right_border 18
> top_border 18
> bottom_border 18
> other_zone_avoidance_distance 5
> zone 16
> }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: snow everywhere; one snow land of 30 percent for every player; a ice land of 60 percent
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* snow everywhere */
base_terrain SNOW

/* one snow land of 30 percent for every player */
create_player_lands {
  terrain_type SNOW
  land_percent 30
  base_size 12
  other_zone_avoidance_distance 10
  zone 1
}

/* a ice land of 60 percent */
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
```

---

### 106

> **They ask:** We build a map script together, part by part. The wish: something with 3 macaw and 5 relics
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 65 percent for each player; a grass land of 1 percent as land 20; a grass land of 1 percent as land 25
> Heights: a few gentle hills
> Forests: jungle of 9 percent in 15 clumps on grass, jungle of 3 percent in 1 clump on grass, jungle of 1 percent in 3 clumps on grass
> Ground: shallow of 7 percent in 9 clumps on water, shallow of 1 percent in 15 clumps on water, shallow of 4 percent in 12 clumps on grass, shallow of 1 percent in 20 clumps on grass, med water of 15 percent in 20 clumps on water
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS. Lands with numbers: 20, 25.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: shallow of 7 percent in 9 clumps on water, shallow of 1 percent in 15 clumps on water, shallow of 4 percent in 12 clumps on grass, shallow of 1 percent in 20 clumps on grass, med water of 15 percent in 20 clumps on water
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* shallow of 7 percent in 9 clumps on water */
create_terrain SHALLOW {
  base_terrain WATER
  number_of_clumps 9
  land_percent 7
  set_scale_by_size
}

/* shallow of 1 percent in 15 clumps on water */
create_terrain SHALLOW {
  base_terrain WATER
  number_of_clumps 15
  land_percent 1
  set_scale_by_size
}

/* shallow of 4 percent in 12 clumps on grass */
create_terrain SHALLOW {
  base_terrain GRASS
  number_of_clumps 12
  land_percent 4
  set_avoid_player_start_areas
  set_scale_by_size
}

/* shallow of 1 percent in 20 clumps on grass */
create_terrain SHALLOW {
  base_terrain GRASS
  number_of_clumps 20
  land_percent 1
  set_avoid_player_start_areas
  set_scale_by_size
}

/* med water of 15 percent in 20 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 20
  spacing_to_other_terrain_types 2
  land_percent 15
}
```

---

### 107

> **They ask:** We build a map script together, part by part. The wish: A map with water everywhere and palm desert of 9 percent in 20 clumps on grass.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 68 percent for each player
> Heights: a few gentle hills
> Forests: palm desert of 9 percent in 20 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, the usual villagers, one scout, 4 turkeys for each player
> Near resources: 2 turkeys in each of 2 groups for each player, 1 javelina for each player, 4 deer for each player, 6 berries for each player
> Far resources: more gold and stone, and five relics
> Wild things: 2 palm trees for each player; 3 palm trees for each player; 40 shore fish, more on larger maps; 25 tuna on med water, more on larger maps; 12 marlin 2 on med water, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, DESERT, GRASS2, JUNGLE, MED_WATER, PALM_DESERT.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object PLANT {
> 	number_of_objects 2
> 	set_place_for_every_player
> 	terrain_to_place_on MED_WATER
> 	find_closest
> 	set_gaia_object_only
> 	second_object SALMON
> 	temp_min_distance_group_placement 2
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
> create_object TREE_F {
> 	terrain_to_place_on DESERT
> 	number_of_objects 20
> 	set_gaia_object_only
> 	set_scaling_to_map_size
> 	min_distance_group_placement 2
> 	temp_min_distance_group_placement 5
> 	min_distance_to_players 16
> 	set_circular_placement
> 	resource_delta 2375
> }
> ```
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 palm trees for each player; 3 palm trees for each player; 40 shore fish, more on larger maps; 25 tuna on med water, more on larger maps; 12 marlin 2 on med water, more on larger maps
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
  min_distance_group_placement 2
}

/* 3 palm trees for each player */
create_object PALMTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}

/* 40 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 40
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 6
}

/* 25 tuna on med water, more on larger maps */
create_object TUNA {
  number_of_objects 25
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 7
  terrain_to_place_on MED_WATER
}

/* 12 marlin 2 on med water, more on larger maps */
create_object MARLIN2 {
  number_of_objects 12
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 8
  terrain_to_place_on MED_WATER
}
```

---

[Next page](part_v3_08.md)
