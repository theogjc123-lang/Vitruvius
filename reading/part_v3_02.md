# More parts of real maps, page 2 of 15

### 15

> **They ask:** We build a map script together, part by part. The wish: Make me a map with water everywhere and pine forest of 6 percent in 15 clumps on grass 2, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass 2 land of 35 percent for every player; a grass 2 land of 1 percent as land 20; a grass 2 land of 1 percent as land 23; a grass 2 land of 1 percent as land 21
> Heights: a few gentle hills
> Forests: pine forest of 6 percent in 15 clumps on grass 2
> Ground: med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water, grass 3 of 2 percent in 16 clumps on grass 2, dirt 3 of 1 percent in 24 clumps on grass 2, grass 3 of 1 percent in 24 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS2. Lands with numbers: 20, 21, 23.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water, grass 3 of 2 percent in 16 clumps on grass 2, dirt 3 of 1 percent in 24 clumps on grass 2, grass 3 of 1 percent in 24 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* med water of 40 percent in 10 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 10
  spacing_to_other_terrain_types 2
  land_percent 40
}

/* deep water of 20 percent in 6 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 3
  land_percent 20
}

/* grass 3 of 2 percent in 16 clumps on grass 2 */
create_terrain GRASS3 {
  base_terrain GRASS2
  number_of_clumps 16
  spacing_to_other_terrain_types 1
  land_percent 2
  set_scale_by_size
}

/* dirt 3 of 1 percent in 24 clumps on grass 2 */
create_terrain DIRT3 {
  base_terrain GRASS2
  number_of_clumps 24
  spacing_to_other_terrain_types 1
  land_percent 1
  set_scale_by_size
}

/* grass 3 of 1 percent in 24 clumps on grass */
create_terrain GRASS3 {
  base_terrain GRASS
  number_of_clumps 24
  spacing_to_other_terrain_types 1
  land_percent 1
  set_scale_by_size
}
```

---

### 16

> **They ask:** We build a map script together, part by part. The wish: Make me a map with bamboo of 8 percent in 100 clumps on grass 2 and 3 relics, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: bamboo of 8 percent in 100 clumps on grass 2
> Ground: grass 2 of 60 percent in 10 clumps on water, med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water
> Roads and fords: a way that joins all players; on it beach becomes pine forest, water becomes pine forest, med water becomes pine forest
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 berries for each player, 10 to 12 tiles from the town; 5 deer for each player, 3 to 10 tiles from the town; 2 boars, each apart for each player, 3 to 12 tiles from the town; 6 gold in each of 2 groups for each player, 8 to 12 tiles from the town; 2 groups of 4 stone for each player, 8 to 12 tiles from the town
> Far resources: 3 relics, each apart, at least 25 tiles from the towns
> Wild things: wolves and hawks
>
> Already on the map: the ground is PALM_DESERT, GRASS, WATER, GRASS2, BAMBOO, MED_WATER, DEEP_WATER.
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
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all players; on it beach becomes pine forest, water becomes pine forest, med water becomes pine forest
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all players; on it beach becomes pine forest, water becomes pine forest, med water becomes pine forest */
create_connect_all_players_land {
  replace_terrain BEACH PINE_FOREST
  replace_terrain PINE_FOREST PINE_FOREST
  replace_terrain WATER PINE_FOREST
  replace_terrain MED_WATER PINE_FOREST
  terrain_cost PINE_FOREST 2
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_size PINE_FOREST 21 0
}
```

---

### 17

> **They ask:** We build a map script together, part by part. The wish: A map with 10 relics on dirt 3 and 27 grave on leaves.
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
> Near resources: 3 stone for each player; 1 gold mine for each player on grass 3; 5 sheep, each apart for each player; 7 berries for each player; 4 deer for each player; 1 boar for each player
> Far resources: 10 relics on dirt 3, at least 10 tiles from the towns
> Wild things: 27 grave on leaves, more on larger maps; 3 oak trees for each player; 12 hawks, more on larger maps; 12 macaw, more on larger maps
>
> Already on the map: the ground is WATER, DIRT3, GRASS3, SHALLOW, LEAVES, PINE_FOREST, FOREST.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object RELIC {
> 	number_of_objects 8
> 	set_gaia_object_only
> 	terrain_to_place_on LEAVES
> 	set_scaling_to_map_size
> 	min_distance_group_placement 3
> 	temp_min_distance_group_placement 15
> }
> ```
> ```rms
> create_object STONE {
> 	number_of_groups	6
> 	number_of_objects 3
> 	set_loose_grouping
> 	set_gaia_object_only
> 	terrain_to_place_on LEAVES
> 	set_scaling_to_map_size
> 	min_distance_group_placement 4
> 	temp_min_distance_group_placement 10
> }
> ```
> ```rms
> create_object GOLD {
> 	number_of_groups 9
> 	number_of_objects 3
> 	set_loose_grouping
> 	set_gaia_object_only
> 	terrain_to_place_on LEAVES
> 	set_scaling_to_map_size
> 	min_distance_group_placement 4
> 	temp_min_distance_group_placement 8
> }
> ```
>
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 10 relics on dirt 3, at least 10 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 10 relics on dirt 3, at least 10 tiles from the towns */
create_object RELIC {
  number_of_objects 10
  min_distance_to_players 10
  set_gaia_object_only
  temp_min_distance_group_placement 20
  terrain_to_place_on DIRT3
}
```

---

### 18

> **They ask:** We build a map script together, part by part. The wish: A map with 5 relics and 3 macaw.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: beach everywhere; one dirt land of 15 percent for every player
> Heights: a few gentle hills
> Forests: palm desert of 2 percent in 16 clumps on dirt, palm desert of 10 percent in 24 clumps on desert
> Ground: med water of 1 percent in 8 clumps on dirt, beach of 15 percent in 32 clumps on desert
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics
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
> From the map DUNES_:
> ```rms
> <LAND_GENERATION>
> base_terrain BEACH
> create_player_lands
> {
> 	terrain_type DIRT
> 	land_percent 15
> 	top_border 5
> 	bottom_border 5
> 	right_border 5
> 	left_border 5
> 	base_size 9
> 	other_zone_avoidance_distance 15
> }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: beach everywhere; one dirt land of 15 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* beach everywhere */
base_terrain BEACH

/* one dirt land of 15 percent for every player */
create_player_lands {
  terrain_type DIRT
  land_percent 15
  top_border 5
  bottom_border 5
  right_border 5
  left_border 5
  base_size 9
  other_zone_avoidance_distance 15
}
```

---

### 19

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 2 pine trees for each player and pine forest of 7 percent in 10 clumps on grass 2, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass 2 everywhere; one grass 2 land of 20 percent for every player
> Heights: a few gentle hills
> Forests: pine forest of 7 percent in 10 clumps on grass 2, pine forest of 1 percent in 3 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 sheep in each of 2 groups for each player, 4 deer for each player, 1 boar for each player, 5 berries for each player, 6 gold in each of 2 groups for each player, 4 stone in each of 2 groups for each player
> Far resources: 3 gold in each of 2 groups, more on larger maps; 3 stone, more on larger maps; 5 relics
> Wild things: 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 15 shore fish, more on larger maps; 15 salmon on med water, more on larger maps
>
> Already on the map: the ground is GRASS2, WATER, JUNGLE, PINE_FOREST, MED_WATER.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 15 shore fish, more on larger maps; 15 salmon on med water, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 pine trees for each player, 4 to 5 tiles from the town */
create_object PINETREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

/* 3 pine trees for each player, 6 to 8 tiles from the town */
create_object PINETREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}

/* 15 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 15
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 5
  min_distance_group_placement 3
}

/* 15 salmon on med water, more on larger maps */
create_object SALMON {
  number_of_objects 15
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 7
  min_distance_group_placement 3
  terrain_to_place_on MED_WATER
}
```

---

### 20

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 6 hawks and 5 relics, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass 2 land of 52 percent for each player
> Heights: 14 hills of up to 4 steps, more on larger maps
> Forests: pine forest of 12 percent in 34 clumps on grass 2
> Ground: med water of 40 percent in 6 clumps on water, deep water of 5 percent in 6 clumps on med water, deep water of 1 percent in 20 clumps on med water, med water of 1 percent in 30 clumps on deep water, water of 1 percent in 30 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: 5 relics
> Wild things: 6 hawks, more on larger maps; 30 pine trees, more on larger maps; 140 salmon on water, more on larger maps; 140 snapper on water, more on larger maps; 140 salmon on med water, more on larger maps; 140 snapper on deep water, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map RAINFOREST_AP:
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS2
> create_player_lands
> {
>       terrain_type GRASS2
>       land_percent 100
> 	base_size 14
> 	border_fuzziness 15
>       clumping_factor 20
> 	base_elevation 7
> }
> create_land
> {
> 	terrain_type GRASS
> 	land_percent 100
> 	top_border 40
> 	bottom_border 40
> 	right_border 40
> 	left_border 40
> }
> create_land
> {
> 	terrain_type GRASS
> 	land_percent 100
> 	top_border 35
> 	bottom_border 55
> 	right_border 5
> 	left_border 85
> }
> create_land
> {
> 	terrain_type GRASS
> 	land_percent 100
> 	top_border 55
> 	bottom_border 35
> 	right_border 85
> 	left_border 5
> }
> create_land
> {
> 	terrain_type GRASS
> 	land_percent 100
> 	top_border 5
> 	bottom_border 85
> 	right_border 35
> 	left_border 55
> }
> create_land
> {
> 	terrain_type GRASS
> 	land_percent 100
> 	top_border 85
> 	bottom_border 5
> 	right_border 55
> 	left_border 35
> }
> create_land
> {
> 	terrain_type GRASS
> 	land_percent 100
> 	top_border 75
> 	bottom_border 12
> 	right_border 12
> 	left_border 75
> }
> create_land
> {
> 	terrain_type GRASS
> 	land_percent 100
> 	top_border 12
> 	bottom_border 75
> 	right_border 75
> 	left_border 12
> }
> /* ****************************************************** */
> ```
> From the map MFO_DOUBLEARABIA:
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 15
>   base_size 9
>   border_fuzziness 15
> }
>
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 15
>   base_size 9
>   border_fuzziness 15
> }
>
> /* *************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass everywhere; one grass 2 land of 52 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass everywhere */
base_terrain GRASS

/* one grass 2 land of 52 percent for each player */
create_player_lands {
  terrain_type GRASS2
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
```

---

### 21

> **They ask:** We build a map script together, part by part. The wish: Make me a map with deep water everywhere and 3 hawks, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: deep water everywhere; one grass land of 56 percent for every player
> Heights: a few gentle hills
> Forests: pine forest of 8 percent in 14 clumps on grass
> Ground: med water of 35 percent in 10 clumps on water, deep water of 8 percent in 6 clumps on med water, deep water of 1 percent in 20 clumps on med water
> Roads and fords: a way that joins all lands; on it water becomes beach, med water becomes beach, deep water becomes beach
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 3 hawks; 2 pine forest trees for each player, 4 to 5 tiles from the town; 3 pine forest trees for each player, 6 to 8 tiles from the town
>
> Already on the map: the ground is DEEP_WATER, GRASS, PINE_FOREST, MED_WATER.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map WiC_Team Migration_v2:
> ```rms
> <CONNECTION_GENERATION>
>
> create_connect_teams_lands
> {
>   replace_terrain WATER DIRT
>   replace_terrain MED_WATER DIRT
>   replace_terrain DEEP_WATER DIRT
>   replace_terrain BEACH DIRT
>   terrain_cost WATER 7
>   terrain_cost MED_WATER 9
>   terrain_cost DEEP_WATER 15
>   terrain_cost BEACH 2
>   terrain_size WATER 9 1
>   terrain_size MED_WATER 9 1
>   terrain_size DEEP_WATER 9 1
>   terrain_size BEACH 9 1
> }
> ```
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
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all lands; on it water becomes beach, med water becomes beach, deep water becomes beach
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all lands; on it water becomes beach, med water becomes beach, deep water becomes beach */
create_connect_all_lands {
  replace_terrain WATER BEACH
  replace_terrain MED_WATER BEACH
  replace_terrain DEEP_WATER BEACH
  terrain_cost WATER 4
  terrain_cost MED_WATER 7
  terrain_cost DEEP_WATER 15
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost BEACH 4
  terrain_size WATER 4 1
  terrain_size MED_WATER 4 1
  terrain_size DEEP_WATER 4 1
  terrain_size BEACH 3 1
  terrain_size GRASS 0 0
  terrain_size FOREST 3 1
  terrain_size PINE_FOREST 3 1
}
```

---

### 22

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 5 relics and grass everywhere, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass land of 3 percent for every player
> Heights: 24 hills of up to 2 steps, more on larger maps
> Forests: jungle of 5 percent in 8 clumps on grass, jungle of 8 percent in 150 clumps on grass 2
> Ground: shallow of 5 percent in 8 clumps on grass, grass 3 of 5 percent in 12 clumps on grass, dirt of 5 percent in 12 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 10 snapper, more on larger maps
>
> Already on the map: the ground is GRASS, SHALLOW, WATER, GRASS2, MED_WATER, JUNGLE.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: shallow of 5 percent in 8 clumps on grass, grass 3 of 5 percent in 12 clumps on grass, dirt of 5 percent in 12 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* shallow of 5 percent in 8 clumps on grass */
create_terrain SHALLOW {
  base_terrain GRASS
  land_percent 5
  number_of_clumps 8
  set_scale_by_groups
  set_avoid_player_start_areas
  set_flat_terrain_only
  height_limits 0 0
  spacing_to_other_terrain_types 3
}

/* grass 3 of 5 percent in 12 clumps on grass */
create_terrain GRASS3 {
  base_terrain GRASS
  land_percent 5
  number_of_clumps 12
  set_scale_by_groups
}

/* dirt of 5 percent in 12 clumps on grass */
create_terrain DIRT {
  base_terrain GRASS
  land_percent 5
  number_of_clumps 12
  set_scale_by_groups
}
```

---

### 23

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 3 hawks and pine forest of 10 percent in 12 clumps on grass, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: pine forest of 10 percent in 12 clumps on grass
> Ground: leaves of 5 percent in 34 clumps on grass, leaves of 4 percent in 30 clumps on grass, grass 3 of 6 percent in 14 clumps on grass
> Roads and fords: a way that joins the members of each team; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, beach becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 3 hawks; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS, WATER, PINE_FOREST, FOREST, LEAVES, GRASS3, MED_WATER, DEEP_WATER.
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
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins the members of each team; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, beach becomes shallow
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins the members of each team; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, beach becomes shallow */
create_connect_teams_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  replace_terrain BEACH SHALLOW
  terrain_cost WATER 4
  terrain_cost MED_WATER 7
  terrain_cost DEEP_WATER 12
  terrain_cost FOREST 7
  terrain_cost BEACH 4
  terrain_size WATER 6 1
  terrain_size MED_WATER 6 1
  terrain_size DEEP_WATER 6 1
  terrain_size BEACH 3 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
}
```

---

### 24

> **They ask:** We build a map script together, part by part. The wish: Make me a map with bamboo of 8 percent in 100 clumps on grass 2 and 3 relics, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: bamboo of 8 percent in 100 clumps on grass 2
> Ground: grass 2 of 60 percent in 10 clumps on water, med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water
> Roads and fords: a way that joins all players; on it beach becomes pine forest, water becomes pine forest, med water becomes pine forest
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 berries for each player, 10 to 12 tiles from the town; 5 deer for each player, 3 to 10 tiles from the town; 2 boars, each apart for each player, 3 to 12 tiles from the town; 6 gold in each of 2 groups for each player, 8 to 12 tiles from the town; 2 groups of 4 stone for each player, 8 to 12 tiles from the town
> Far resources: 3 relics, each apart, at least 25 tiles from the towns
> Wild things: wolves and hawks
>
> Already on the map: the ground is PALM_DESERT, GRASS, WATER, GRASS2.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: bamboo of 8 percent in 100 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* bamboo of 8 percent in 100 clumps on grass 2 */
create_terrain BAMBOO {
  base_terrain GRASS2
  number_of_clumps 100
  spacing_to_other_terrain_types 6
  land_percent 8
}
```

---

### 25

> **They ask:** We build a map script together, part by part. The wish: A map with 6 hawks and forest of 9 percent in 12 clumps on grass.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: forest of 9 percent in 12 clumps on grass
> Ground: med water of 10 percent in 4 clumps on water, grass 3 of 9 percent in 20 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 1 boar for each player, 12 to 22 tiles from the town; 4 berries for each player, 8 to 18 tiles from the town; 6 gold for each player, 12 to 16 tiles from the town; 6 stone for each player, 14 to 18 tiles from the town; 4 deer for each player, 8 to 12 tiles from the town; 3 gold for each player
> Far resources: 3 relics, each apart
> Wild things: 6 hawks; 1 transport ship for each player on beach; 4 groups of 8 forest trees for each player on grass 2; 30 pine trees, more on larger maps, at least 20 tiles from the towns
>
> Already on the map: the ground is WATER, GRASS2, GRASS3.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: med water of 10 percent in 4 clumps on water, grass 3 of 9 percent in 20 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* med water of 10 percent in 4 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 4
  land_percent 10
  spacing_to_other_terrain_types 4
  set_scale_by_groups
}

/* grass 3 of 9 percent in 20 clumps on grass */
create_terrain GRASS3 {
  base_terrain GRASS
  land_percent 9
  number_of_clumps 20
  set_scale_by_groups
}
```

---

### 26

> **They ask:** We build a map script together, part by part. The wish: Make me a map with forest everywhere and 3 macaw, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: forest everywhere; one grass 2 land of 5 percent for every player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all lands; on it forest becomes grass
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, 4 gold for each player
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps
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
> From the map GHOST_FOREST:
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_player_lands
> {
>  terrain_type GRASS
>  land_percent 100
>  base_size 14
>  clumping_factor 10
>  border_fuzziness 15
> }
>
> create_land
> {
> terrain_type FOREST
> land_percent 100
> top_border 30
> left_border 30
> right_border 30
> bottom_border 30
> border_fuzziness 15
> clumping_factor 20
> other_zone_avoidance_distance 0
> }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: forest everywhere; one grass 2 land of 5 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* forest everywhere */
base_terrain FOREST

/* one grass 2 land of 5 percent for every player */
create_player_lands {
  terrain_type GRASS2
  border_fuzziness 25
  land_percent 5
  base_size 20
  clumping_factor 12
}
```

---

### 27

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 15 hills of up to 7 steps on dirt and 2 palm trees for each player, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 20 percent for every player
> Heights: 15 hills of up to 7 steps on dirt, more on larger maps
> Forests: palm desert of 5 percent in 13 clumps on dirt
> Ground: med water of 2 percent in 3 clumps on water, deep water of 1 percent in 6 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 7 gold for each player
> Far resources: 4 gold for each player, 25 to 32 tiles from the town; 4 stone for each player, 22 to 28 tiles from the town; 3 gold, more on larger maps, at least 40 tiles from the towns; 3 stone, more on larger maps, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 30 palm trees, more on larger maps, at least 20 tiles from the towns; 2 wolves for each player, 32 to 45 tiles from the town; 6 shore fish, more on larger maps; 6 dorado, more on larger maps
>
> Already on the map: the ground is DIRT, PALM_DESERT, WATER, MED_WATER, DEEP_WATER.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 30 palm trees, more on larger maps, at least 20 tiles from the towns; 2 wolves for each player, 32 to 45 tiles from the town; 6 shore fish, more on larger maps; 6 dorado, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 palm trees for each player, 4 to 5 tiles from the town */
create_object PALMTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

/* 3 palm trees for each player, 6 to 8 tiles from the town */
create_object PALMTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}

/* 30 palm trees, more on larger maps, at least 20 tiles from the towns */
create_object PALMTREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 20
}

/* 2 wolves for each player, 32 to 45 tiles from the town */
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 32
  max_distance_to_players 45
  temp_min_distance_group_placement 10
}

/* 6 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 6
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 5
}

/* 6 dorado, more on larger maps */
create_object DORADO {
  number_of_objects 6
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 4
  max_distance_to_other_zones 4
}
```

---

### 28

> **They ask:** We build a map script together, part by part. The wish: A map with 24 hills of up to 2 steps and jungle of 5 percent in 8 clumps on grass.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass land of 3 percent for every player
> Heights: 24 hills of up to 2 steps, more on larger maps
> Forests: jungle of 5 percent in 8 clumps on grass, jungle of 8 percent in 150 clumps on grass 2
> Ground: shallow of 5 percent in 8 clumps on grass, grass 3 of 5 percent in 12 clumps on grass, dirt of 5 percent in 12 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 10 snapper, more on larger maps
>
> Already on the map: the ground is GRASS, SHALLOW, WATER, GRASS2, MED_WATER.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: jungle of 5 percent in 8 clumps on grass, jungle of 8 percent in 150 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* jungle of 5 percent in 8 clumps on grass */
create_terrain JUNGLE {
  base_terrain GRASS
  land_percent 5
  number_of_clumps 8
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 5
}

/* jungle of 8 percent in 150 clumps on grass 2 */
create_terrain JUNGLE {
  base_terrain GRASS2
  land_percent 8
  number_of_clumps 150
  set_scale_by_groups
}
```

---

### 29

> **They ask:** We build a map script together, part by part. The wish: I would like 3 macaw and palm desert of 2 percent in 12 clumps on desert.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: palm desert of 2 percent in 12 clumps on desert, jungle of 5 percent in 32 clumps on grass 2
> Ground: dirt of 2 percent in 32 clumps on desert, dirt of 3 percent in 32 clumps on grass 2
> Roads and fords: a way that joins all lands; on it jungle becomes grass 2
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, 4 gold for each player
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, DESERT, GRASS2.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: palm desert of 2 percent in 12 clumps on desert, jungle of 5 percent in 32 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* palm desert of 2 percent in 12 clumps on desert */
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percent 2
  number_of_clumps 12
  set_scale_by_groups
  set_avoid_player_start_areas
}

/* jungle of 5 percent in 32 clumps on grass 2 */
create_terrain JUNGLE {
  base_terrain GRASS2
  land_percent 5
  number_of_clumps 32
  set_scale_by_groups
  spacing_to_other_terrain_types 2
  set_avoid_player_start_areas
}
```

---

[Next page](part_v3_03.md)
