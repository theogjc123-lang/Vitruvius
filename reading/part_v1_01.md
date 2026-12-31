# The workshop: from the plan to a part of the map, page 1 of 28

### 1

> **They ask:** We build a map script together, part by part. The wish: something with 4 gold for each player and pine forest of 8 percent in 10 clumps
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 55 percent for every player
> Heights: a few gentle hills
> Forests: pine forest of 8 percent in 10 clumps
> Ground: med water of 40 percent in 6 clumps on water, deep water of 5 percent in 6 clumps on med water, deep water of 1 percent in 20 clumps on med water, med water of 1 percent in 30 clumps on deep water, water of 1 percent in 30 clumps on med water
> Roads and fords: a way that joins all players; on it water becomes road, med water becomes road, deep water becomes road, beach becomes road
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 12 to 30 tiles from the town; 4 deer for each player, 10 to 22 tiles from the town; 2 boars, each apart for each player, 12 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns; 2 relics, each apart, at least 25 tiles from the towns
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 13 dorado, more on larger maps; 13 tuna, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, GRASS2, PINE_FOREST, MED_WATER, DEEP_WATER.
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
> From the map SY_Caribbean_v2:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
> start_random
> percent_chance 35
>   replace_terrain WATER SHALLOW
>   replace_terrain MED_WATER SHALLOW
>   replace_terrain DEEP_WATER SHALLOW
>   replace_terrain BEACH SHALLOW
> percent_chance 65
> end_random
>   terrain_cost WATER 4
>   terrain_cost MED_WATER 7
>   terrain_cost DEEP_WATER 12
>   terrain_cost PALM_DESERT 7
>   terrain_cost JUNGLE 7
>   terrain_cost BEACH 4
>   terrain_size WATER 4 1
>   terrain_size MED_WATER 3 1
>   terrain_size DEEP_WATER 3 1
>   terrain_size BEACH 3 1
>   terrain_size GRASS 0 0
>   terrain_size DESERT 0 0
>   terrain_size PALM_DESERT 0 0
>   terrain_size JUNGLE 0 0
> }
>
> /* End of Engine. */
>
> /* End */
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all players; on it water becomes road, med water becomes road, deep water becomes road, beach becomes road
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all players; on it water becomes road, med water becomes road, deep water becomes road, beach becomes road */
create_connect_all_players_land {
  replace_terrain WATER ROAD
  replace_terrain MED_WATER ROAD
  replace_terrain DEEP_WATER ROAD
  replace_terrain BEACH ROAD
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost BEACH 7
  terrain_size WATER 2 1
  terrain_size MED_WATER 2 1
  terrain_size DEEP_WATER 2 1
  terrain_size BEACH 2 1
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

---

### 2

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
> Already on the map: the ground is DESERT, DIRT2, DIRT3, GRASS2, JUNGLE, WATER, GRASS.
>
> The words of `<TERRAIN_GENERATION>`:
> - `create_terrain` may hold: base_terrain TYPE; beach_terrain TYPE; spacing_to_other_terrain_types N; spacing_to_specific_terrain TYPE N; set_flat_terrain_only; land_percent %; number_of_clumps N; clumping_factor N; set_scale_by_size; set_scale_by_groups; set_avoid_player_start_areas N; height_limits N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_terrain FOREST {
> 	base_terrain GRASS2
> 	land_percent 7
> 	number_of_clumps 25
> 	set_scale_by_groups
> 	set_avoid_player_start_areas 20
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: palm desert of 4 percent in 2 clumps on desert
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* palm desert of 4 percent in 2 clumps on desert */
create_terrain PALM_DESERT {
  base_terrain DESERT
  spacing_to_other_terrain_types 6
  land_percent 4
  number_of_clumps 2
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 3

> **They ask:** We build a map script together, part by part. The wish: Something calm: grass, pine woods, lakes you can wade through, wolves near the towns.
>
> The plan:
> Theme: Grass and pine between fordable waters
> Players: in a circle
> Lands: water everywhere; one grass land of 45 percent for each player
> Heights: 14 hills of up to 7 steps on grass, more on larger maps
> Forests: pine forest of 8 percent in 10 clumps
> Ground: med water of 20 percent in 15 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 25 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 5 relics, at least 30 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 wolves for each player; 3 pine trees for each player; 20 pine trees on grass, more on larger maps; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, PINE_FOREST, MED_WATER, DEEP_WATER, GRASS3, DIRT3.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player, 25 to 35 tiles from the town; 5 relics, at least 30 tiles from the towns; 5 relics, at least 25 tiles from the towns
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

/* 5 relics, at least 30 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 30
  temp_min_distance_group_placement 20
}

/* 5 relics, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
```

---

### 4

> **They ask:** We build a map script together, part by part. The wish: Allies start together on small dry islands and there's a big green jungle land to settle.
>
> The plan:
> Theme: Allies on dry islets, a green land before them
> Players: grouped by team
> Lands: water everywhere; one dirt land of 15 percent for each player; a grass 2 land of 46 percent
> Heights: a few gentle hills
> Forests: jungle of 12 percent in 20 clumps on grass 2, palm desert of 3 percent in 12 clumps on dirt
> Ground: med water of 40 percent in 6 clumps on water, deep water of 5 percent in 6 clumps on med water, deep water of 1 percent in 20 clumps on med water, med water of 1 percent in 30 clumps on deep water, water of 1 percent in 30 clumps on med water
> Roads and fords: a way that joins the members of each team; on it water becomes dirt, med water becomes dirt, deep water becomes dirt, beach becomes dirt
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 4 stone for each player, 10 to 18 tiles from the town; 5 gold for each player, 10 to 18 tiles from the town; 2 sheep for each player, 13 to 19 tiles from the town; 3 deer in each of 2 groups for each player, 12 to 20 tiles from the town; 4 deer for each player, at least 40 tiles from the towns
> Far resources: 5 relics
> Wild things: 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 12 jungle trees on grass 2, more on larger maps, at least 8 tiles from the towns; 18 palm trees, more on larger maps, at least 8 tiles from the towns; 4 hawks, more on larger maps; 190 snapper, more on larger maps
>
> Already on the map: the ground is WATER, DIRT, GRASS2, JUNGLE, PALM_DESERT, MED_WATER, DEEP_WATER.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 12 jungle trees on grass 2, more on larger maps, at least 8 tiles from the towns; 18 palm trees, more on larger maps, at least 8 tiles from the towns; 4 hawks, more on larger maps; 190 snapper, more on larger maps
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

/* 12 jungle trees on grass 2, more on larger maps, at least 8 tiles from the towns */
create_object JUNGLETREE {
  number_of_objects 12
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
  min_distance_group_placement 2
  terrain_to_place_on GRASS2
}

/* 18 palm trees, more on larger maps, at least 8 tiles from the towns */
create_object PALMTREE {
  number_of_objects 18
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}

/* 4 hawks, more on larger maps */
create_object HAWK {
  number_of_objects 4
  set_scaling_to_map_size
}

/* 190 snapper, more on larger maps */
create_object SNAPPER {
  number_of_objects 190
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  temp_min_distance_group_placement 9
}
```

---

### 5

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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass everywhere; one underbrush land of 1200 tiles for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass everywhere */
base_terrain GRASS

/* one underbrush land of 1200 tiles for every player */
create_player_lands {
  number_of_tiles 1200
  terrain_type UNDERBRUSH
  base_size 14
  circle_radius 30 0
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  other_zone_avoidance_distance 5
  border_fuzziness 0
  clumping_factor 20
}
```

---

### 6

> **They ask:** We build a map script together, part by part. The wish: Jungle so thick you have to chop your way out. Everyone gets a clearing.
>
> The plan:
> Theme: Clearings in an unbroken jungle
> Players: in a circle
> Lands: jungle everywhere; one grass land of 50 percent for every player
> Heights: 10 hills of up to 4 steps, more on larger maps; 7 hills of up to 7 steps, more on larger maps
> Forests: jungle of 20 percent in 24 clumps on grass
> Ground: grass of 7 percent in 9 clumps on jungle, leaves of 3 percent in 26 clumps on grass, leaves of 1 percent in 40 clumps on grass, grass 3 of 2 percent in 24 clumps on grass, water of 1 percent in 4 clumps on grass
> Roads and fords: a way that joins all players; on it water becomes shallow, deep water becomes shallow, jungle becomes grass, snow forest becomes snow, forest becomes grass
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 3 javelinas for each player, 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 100 jungle trees, at least 6 tiles from the towns; 3 shore fish, more on larger maps; 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town
>
> Already on the map: the ground is JUNGLE, GRASS, LEAVES, GRASS3, WATER, MED_WATER.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> create_object PLANT {
> 	set_place_for_every_player
> 	terrain_to_place_on DLC_WATER5
> 	find_closest
> 	set_gaia_object_only
> 	second_object DORADO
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 100 jungle trees, at least 6 tiles from the towns; 3 shore fish, more on larger maps; 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 100 jungle trees, at least 6 tiles from the towns */
create_object JUNGLETREE {
  number_of_objects 100
  set_gaia_object_only
  min_distance_to_players 6
  min_distance_group_placement 2
}

/* 3 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 3
  set_gaia_object_only
  set_scaling_to_map_size
}

/* 2 wolves for each player, 30 to 40 tiles from the town */
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players 30
  max_distance_to_players 40
}

/* 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town */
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

/* 2 jungle trees for each player, 4 to 5 tiles from the town */
create_object JUNGLETREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

/* 3 jungle trees for each player, 6 to 8 tiles from the town */
create_object JUNGLETREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}
```

---

### 7

> **They ask:** We build a map script together, part by part. The wish: I would like forest of 11 percent in 10 clumps on grass and 2 oak trees for each player.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 90 percent for every player
> Heights: 14 hills of up to 7 steps on grass, more on larger maps
> Forests: forest of 11 percent in 10 clumps on grass
> Ground: med water of 7 percent in 10 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 5 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 2 sheep for each player
> Near resources: 3 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 10 stone for each player, 14 to 18 tiles from the town; 2 sheep, each apart for each player, 14 to 30 tiles from the town; 2 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 groups of 10 stone, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 2 oak trees for each player; 3 pine trees for each player; 6 hawks, more on larger maps; 3 groups of 2 wolves, more on larger maps; 15 oak trees, more on larger maps; 15 pine trees, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, MED_WATER, DEEP_WATER, FOREST, GRASS3, PINE_FOREST, DIRT3, DIRT.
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 3 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 10 stone for each player, 14 to 18 tiles from the town; 2 sheep, each apart for each player, 14 to 30 tiles from the town; 2 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 3 berries for each player, 10 to 12 tiles from the town */
create_object FORAGE {
  number_of_objects 3
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 6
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
  max_distance_to_other_zones 7
}

/* 10 stone for each player, 14 to 18 tiles from the town */
create_object STONE {
  number_of_objects 10
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

/* 2 sheep, each apart for each player, 14 to 30 tiles from the town */
create_object SHEEP {
  number_of_objects 1
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}

/* 2 deer for each player, 14 to 30 tiles from the town */
create_object DEER {
  number_of_objects 2
  group_variance 1
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}

/* 1 boar for each player, 16 to 22 tiles from the town */
create_object BOAR {
  number_of_objects 1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
}
```

---

### 8

> **They ask:** We build a map script together, part by part. The wish: I'd like a green map with water at the edges, parrots, bamboo, and ways across the shallows. Nothing too strange, my friends are casual.
>
> The plan:
> Theme: Broad green country among warm shallows
> Players: in a circle
> Lands: water everywhere; a grass 2 land of 10 percent; one grass 2 land of 50 percent for each player
> Heights: 14 hills of up to 7 steps, more on larger maps
> Forests: pine forest of 7 percent in 10 clumps on grass 2
> Ground: med water of 40 percent in 3 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 5 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep in each of 2 groups for each player, 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 4 macaw; 30 bamboo trees, more on larger maps; 25 fish, more on larger maps; 15 tuna, more on larger maps; 10 snapper, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS2, MED_WATER, DEEP_WATER, PINE_FOREST, GRASS3, BAMBOO, DIRT3, GRASS.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object SHORE_FISH {
> 	number_of_objects 19
> 	temp_min_distance_group_placement 3
> 	set_gaia_object_only
> 	set_scaling_to_map_size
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
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 4 macaw; 30 bamboo trees, more on larger maps; 25 fish, more on larger maps; 15 tuna, more on larger maps; 10 snapper, more on larger maps; 25 shore fish, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 4 macaw */
create_object MACAW {
  number_of_objects 4
}

/* 30 bamboo trees, more on larger maps */
create_object BAMBOO_TREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}

/* 25 fish, more on larger maps */
create_object FISH {
  number_of_objects 25
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
}

/* 15 tuna, more on larger maps */
create_object TUNA {
  number_of_objects 15
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
}

/* 10 snapper, more on larger maps */
create_object SNAPPER {
  number_of_objects 10
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
}

/* 25 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 3
  set_gaia_object_only
}
```

---

### 9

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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 3 pine forest trees for each player, 4 to 6 tiles from the town; 20 pine forest trees on grass, more on larger maps, at least 10 tiles from the towns; 4 hawks, more on larger maps; 400 dorado, more on larger maps; 100 shore fish, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 3 pine forest trees for each player, 4 to 6 tiles from the town */
create_object PINE_FOREST_TREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  min_distance_group_placement 4
}

/* 20 pine forest trees on grass, more on larger maps, at least 10 tiles from the towns */
create_object PINE_FOREST_TREE {
  terrain_to_place_on GRASS
  number_of_objects 20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 10
}

/* 4 hawks, more on larger maps */
create_object HAWK {
  number_of_objects 4
  set_scaling_to_map_size
}

/* 400 dorado, more on larger maps */
create_object DORADO {
  number_of_objects 400
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 9
}

/* 100 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 100
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 7
}
```

---

### 10

> **They ask:** We build a map script together, part by part. The wish: Dry country with palms. I want to fight early, so give us barracks already built.
>
> The plan:
> Theme: Dry ground, and barracks standing from the first day
> Players: in a circle
> Lands: grass 2 everywhere; one dirt land of 85 percent for each player
> Heights: 5 hills of up to 5 steps, more on larger maps; 10 hills of up to 3 steps, more on larger maps
> Forests: palm desert of 9 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on grass
> Ground: desert of 8 percent in 14 clumps on dirt, dirt 3 of 2 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town
> Near resources: 6 berries for each player, 7 gold for each player, 5 stone for each player, 2 boars for each player
> Far resources: 5 relics, 4 gold for each player, 3 gold in each of 3 groups, 2 groups of 4 stone
> Wild things: 1 barracks for each player, 8 to 14 tiles from the town; 3 palm trees for each player, 8 to 10 tiles from the town; 30 palm trees, more on larger maps; 2 wolves for each player, 30 to 40 tiles from the town; 6 hawks, more on larger maps; 5 dorado, more on larger maps
>
> Already on the map: the ground is GRASS2, DIRT, PALM_DESERT, DESERT, FOREST, DIRT3, GRASS3.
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
> ```rms
> create_object SHORE_FISH {
> 	number_of_objects 19
> 	temp_min_distance_group_placement 3
> 	set_gaia_object_only
> 	set_scaling_to_map_size
> }
> ```
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 1 barracks for each player, 8 to 14 tiles from the town; 3 palm trees for each player, 8 to 10 tiles from the town; 30 palm trees, more on larger maps; 2 wolves for each player, 30 to 40 tiles from the town; 6 hawks, more on larger maps; 5 dorado, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 barracks for each player, 8 to 14 tiles from the town */
create_object BARRACKS {
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 14
}

/* 3 palm trees for each player, 8 to 10 tiles from the town */
create_object PALMTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 10
  min_distance_group_placement 2
}

/* 30 palm trees, more on larger maps */
create_object PALMTREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
}

/* 2 wolves for each player, 30 to 40 tiles from the town */
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players 30
  max_distance_to_players 40
}

/* 6 hawks, more on larger maps */
create_object HAWK {
  number_of_objects 6
  set_scaling_to_map_size
}

/* 5 dorado, more on larger maps */
create_object DORADO {
  number_of_objects 5
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
}
```

---

### 11

> **They ask:** We build a map script together, part by part. The wish: I want the wild to be dangerous. Lots of wolves, but otherwise a normal map with some water.
>
> The plan:
> Theme: A green land overrun by wolves
> Players: in a circle
> Lands: water everywhere; a grass 2 land of 10 percent as land 4; one grass 2 land of 50 percent for each player
> Heights: 14 hills of up to 7 steps on grass 2, more on larger maps
> Forests: pine forest of 7 percent in 10 clumps on grass 2
> Ground: med water of 40 percent in 3 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 5 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, the usual villagers, 4 sheep for each player
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 sheep in each of 5 groups for each player, 14 to 30 tiles from the town; 4 groups of 4 sheep for each player, at least 19 tiles from the towns
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 3 wolves for each player; 2 pine trees for each player; 3 pine trees for each player; 6 hawks, more on larger maps; 4 groups of 2 wolves, more on larger maps; 30 pine trees, more on larger maps
>
> Already on the map: the ground is WATER, GRASS2, MED_WATER, DEEP_WATER, PINE_FOREST, GRASS3, FOREST, DIRT3, GRASS. Lands with numbers: 4.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 3 wolves for each player; 2 pine trees for each player; 3 pine trees for each player; 6 hawks, more on larger maps; 4 groups of 2 wolves, more on larger maps; 30 pine trees, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 3 wolves for each player */
create_object WOLF {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 30
  max_distance_to_players 40
}

/* 2 pine trees for each player */
create_object PINETREE {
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

/* 4 groups of 2 wolves, more on larger maps */
create_object WOLF {
  number_of_groups 4
  set_loose_grouping
  number_of_objects 2
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players 40
  max_distance_to_players 120
}

/* 30 pine trees, more on larger maps */
create_object PINETREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}
```

---

### 12

> **They ask:** We build a map script together, part by part. The wish: An island in the middle of a big lake, wolves living on it, and everyone else round the shore
>
> The plan:
> Theme: An island of wolves in a wide lake
> Players: in a circle
> Lands: grass everywhere; a water land of 85 percent; a grass 2 land of 5 percent; one grass land of 50 percent for each player
> Heights: 14 hills of up to 5 steps on grass, more on larger maps; 14 hills of up to 7 steps on grass 2, more on larger maps
> Forests: pine forest of 10 percent in 10 clumps on grass, forest of 4 percent in 20 clumps on grass
> Ground: med water of 40 percent in 3 clumps on water, deep water of 25 percent in 6 clumps on med water, med water of 1 percent in 5 clumps on deep water, grass 3 of 2 percent in 24 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 6 berries for each player, 2 sheep in each of 2 groups for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 1 macaw; 4 wolves in each of 2 groups on grass 2; 19 dorado, more on larger maps; 19 tuna, more on larger maps; 19 snapper, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS, WATER, GRASS2, MED_WATER, DEEP_WATER, PINE_FOREST, FOREST, GRASS3.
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
> 	number_of_groups 10
> 	set_scaling_to_map_size
> 	set_gaia_object_only
> 	temp_min_distance_group_placement 5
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 1 macaw; 4 wolves in each of 2 groups on grass 2; 19 dorado, more on larger maps; 19 tuna, more on larger maps; 19 snapper, more on larger maps; 25 shore fish, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 macaw */
create_object MACAW {
  number_of_objects 1
}

/* 4 wolves in each of 2 groups on grass 2 */
create_object WOLF {
  terrain_to_place_on GRASS2
  number_of_objects 4
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
}

/* 19 dorado, more on larger maps */
create_object DORADO {
  number_of_objects 19
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 1
  min_distance_group_placement 4
}

/* 19 tuna, more on larger maps */
create_object TUNA {
  number_of_objects 19
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 1
  min_distance_group_placement 4
}

/* 19 snapper, more on larger maps */
create_object SNAPPER {
  number_of_objects 19
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 1
  min_distance_group_placement 4
}

/* 25 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}
```

---

[Next page](part_v1_02.md)
