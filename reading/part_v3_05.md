# More parts of real maps, page 5 of 11

### 59

> **They ask:** We build a map script together, part by part. The wish: A map with 2 wolves and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 32 hills of up to 2 steps, more on larger maps
> Forests: palm desert of 10 percent in 24 clumps on dirt
> Ground: desert of 11 percent in 24 clumps on shallow, desert of 12 percent in 24 clumps on dirt, grass 3 of 8 percent in 18 clumps on dirt, water of 1 percent in 24 clumps on shallow
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 12 to 16 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town; 4 deer for each player, 18 to 24 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 2 wolves, more with more players, 30 to 40 tiles from the town; 2 palm forest trees for each player, 4 to 5 tiles from the town; 3 palm forest trees for each player, 6 to 8 tiles from the town; 100 snapper, more on larger maps; 100 shore fish, more on larger maps
>
> Already on the map: the ground is SHALLOW, DIRT, WATER, DESERT, PALM_DESERT, GRASS3, MED_WATER, DEEP_WATER.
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
> create_object WOLF {
> 	number_of_objects 1
> 	set_scaling_to_player_number
> 	set_gaia_object_only
> 	min_distance_group_placement 1
> 	temp_min_distance_group_placement 12
> 	avoid_forest_zone 2
> 	min_distance_to_players 30
> }
> ```
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 wolves, more with more players, 30 to 40 tiles from the town; 2 palm forest trees for each player, 4 to 5 tiles from the town; 3 palm forest trees for each player, 6 to 8 tiles from the town; 100 snapper, more on larger maps; 100 shore fish, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 wolves, more with more players, 30 to 40 tiles from the town */
create_object WOLF {
  number_of_objects 2
  set_scaling_to_player_number
  set_gaia_object_only
  min_distance_to_players 30
  max_distance_to_players 40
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

/* 3 palm forest trees for each player, 6 to 8 tiles from the town */
create_object PALM_FOREST_TREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}

/* 100 snapper, more on larger maps */
create_object SNAPPER {
  number_of_objects 100
  set_gaia_object_only
  temp_min_distance_group_placement 5
  set_scaling_to_map_size
  max_distance_to_other_zones 2
}

/* 100 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 100
  set_gaia_object_only
  temp_min_distance_group_placement 7
  set_scaling_to_map_size
}
```

---

### 60

> **They ask:** We build a map script together, part by part. The wish: I would like 3 palm trees for each player and 100 hills of up to 2 steps on grass.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 100 hills of up to 2 steps on grass
> Forests: palm desert of 11 percent in 14 clumps on grass
> Ground: water of 2 percent in 80 clumps on desert
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 groups of 7 gold for each player on grass, 13 to 16 tiles from the town; 2 groups of 5 stone for each player on grass, 14 to 18 tiles from the town; 2 sheep in each of 2 groups for each player on grass, 14 to 24 tiles from the town; 1 boar for each player, 15 to 19 tiles from the town; another 1 boar for each player, 15 to 19 tiles from the town
> Far resources: 3 gold in each of 2 groups on grass, more on larger maps, at least 45 tiles from the towns; 3 stone on grass, more on larger maps, at least 45 tiles from the towns; 8 relics on desert, at least 25 tiles from the towns
> Wild things: 3 palm trees for each player, 4 to 5 tiles from the town; 2 palm trees for each player, 6 to 8 tiles from the town
>
> Already on the map: the ground is DESERT, GRASS, WATER, PALM_DESERT.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 3 gold in each of 2 groups on grass, more on larger maps, at least 45 tiles from the towns; 3 stone on grass, more on larger maps, at least 45 tiles from the towns; 8 relics on desert, at least 25 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 3 gold in each of 2 groups on grass, more on larger maps, at least 45 tiles from the towns */
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 45
  set_scaling_to_map_size
  temp_min_distance_group_placement 25
  min_distance_group_placement 12
  terrain_to_place_on GRASS
}

/* 3 stone on grass, more on larger maps, at least 45 tiles from the towns */
create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 45
  set_scaling_to_map_size
  temp_min_distance_group_placement 30
  min_distance_group_placement 12
  terrain_to_place_on GRASS
}

/* 8 relics on desert, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 8
  min_distance_to_players 25
  min_distance_group_placement 5
  temp_min_distance_group_placement 30
  terrain_to_place_on DESERT
}
```

---

### 61

> **They ask:** We build a map script together, part by part. The wish: I would like grass 3 everywhere and 4 gold in each of 4 groups.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold in each of 4 groups, 4 stone in each of 4 groups, 1 relic for each player, 3 relics
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 4 gold in each of 4 groups */
create_object GOLD {
  number_of_groups 4
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 45
  min_distance_group_placement 10
}

/* 4 stone in each of 4 groups */
create_object STONE {
  number_of_groups 4
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 26
  min_distance_group_placement 10
}

/* 1 relic for each player */
create_object RELIC {
  number_of_objects 1
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 2
  max_distance_to_players 4
}

/* 3 relics */
create_object RELIC {
  number_of_objects 3
  min_distance_to_players 27
  temp_min_distance_group_placement 25
}
```

---

### 62

> **They ask:** We build a map script together, part by part. The wish: A map with 19 dorado and pine forest of 1 percent in 100 clumps on grass 3.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: pine forest of 1 percent in 100 clumps on grass 3, forest of 15 percent in 15 clumps on grass
> Ground: grass 3 of 250 tiles in 20 clumps on water
> Roads and fords: a way that joins the members of each team; on it grass becomes road 2, grass 2 becomes road 2, grass 3 becomes road 2, grass snow becomes road 2, dirt snow becomes road 2, snow becomes road 2
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: more gold and stone, and five relics
> Wild things: 19 dorado, more on larger maps; 19 tuna, more on larger maps; 19 snapper, more on larger maps; 7 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 2 pine trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is WATER, GRASS, GRASS3, PINE_FOREST, FOREST.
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
> From the map SYNC_Nomad:
> ```rms
> <CONNECTION_GENERATION>
>
> create_connect_all_players_land
> {
> replace_terrain WATER SHALLOW
> replace_terrain MED_WATER SHALLOW
> replace_terrain DEEP_WATER SHALLOW
> terrain_cost WATER 7
> terrain_cost MED_WATER 9
> terrain_cost DEEP_WATER 15
> terrain_cost FOREST 7
> terrain_cost PINE_FOREST 7
> terrain_cost PALM_DESERT 7
> terrain_cost SNOW_FOREST 7
> terrain_cost JUNGLE 7
> terrain_cost SHALLOW 3
> terrain_cost DESERT 2
> terrain_cost DIRT 2
> terrain_cost DIRT2 2
> terrain_cost DIRT3 2
> terrain_cost DIRT_SNOW 2
> terrain_cost GRASS 2
> terrain_cost GRASS2 2
> terrain_cost GRASS3 2
> terrain_cost GRASS_SNOW 2
> terrain_cost SNOW 2
> terrain_cost BEACH 7
> terrain_size WATER 2 1
> terrain_size MED_WATER 2 1
> terrain_size DEEP_WATER 2 1
> terrain_size GRASS 0 0
> terrain_size GRASS2 0 0
> terrain_size GRASS3 0 0
> terrain_size GRASS_SNOW 0 0
> terrain_size SNOW 0 0
> terrain_size DIRT 0 0
> terrain_size DIRT2 0 0
> terrain_size DIRT3 0 0
> terrain_size DIRT_SNOW 0 0
> terrain_size SNOW_FOREST 0 0
> terrain_size FOREST 0 0
> terrain_size PINE_FOREST 0 0
> terrain_size PALM_DESERT 0 0
> terrain_size JUNGLE 0 0
> terrain_size DESERT 0 0
> }
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins the members of each team; on it grass becomes road 2, grass 2 becomes road 2, grass 3 becomes road 2, grass snow becomes road 2, dirt snow becomes road 2, snow becomes road 2
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins the members of each team; on it grass becomes road 2, grass 2 becomes road 2, grass 3 becomes road 2, grass snow becomes road 2, dirt snow becomes road 2, snow becomes road 2 */
create_connect_teams_lands {
  replace_terrain GRASS ROAD2
  replace_terrain GRASS2 ROAD2
  replace_terrain GRASS3 ROAD2
  replace_terrain GRASS_SNOW ROAD2
  replace_terrain DIRT_SNOW ROAD2
  replace_terrain SNOW ROAD2
  replace_terrain WATER GRASS
  replace_terrain MED_WATER GRASS
  replace_terrain DEEP_WATER GRASS
  replace_terrain BEACH GRASS
  replace_terrain FOREST ROAD2
  replace_terrain PALM_DESERT ROAD2
  replace_terrain PINE_FOREST ROAD2
  replace_terrain SNOW_FOREST ROAD2
  replace_terrain DESERT ROAD2
  replace_terrain DIRT ROAD2
  replace_terrain DIRT2 ROAD2
  replace_terrain DIRT3 ROAD2
  terrain_size ROAD2 0 0
  terrain_cost ROAD2 1
  terrain_cost WATER 5
  terrain_cost MED_WATER 7
  terrain_cost DEEP_WATER 15
  terrain_cost FOREST 7
  terrain_cost PALM_DESERT 7
  terrain_cost PINE_FOREST 7
  terrain_cost SNOW_FOREST 7
  terrain_cost DESERT 5
  terrain_cost DIRT 5
  terrain_cost DIRT2 5
  terrain_cost DIRT3 5
  terrain_cost DIRT_SNOW 5
  terrain_cost GRASS 2
  terrain_cost SNOW 2
  terrain_cost GRASS2 2
  terrain_cost GRASS3 2
  terrain_cost GRASS_SNOW 2
  terrain_cost BEACH 4
  terrain_size WATER 6 1
  terrain_size DEEP_WATER 6 1
  terrain_size GRASS 1 0
  terrain_size GRASS2 1 0
  terrain_size GRASS3 1 0
  terrain_size SNOW 1 0
  terrain_size GRASS_SNOW 1 0
  terrain_size FOREST 3 1
  terrain_size PALM_DESERT 3 1
  terrain_size PINE_FOREST 3 1
  terrain_size SNOW_FOREST 3 1
  terrain_size DESERT 0 0
  terrain_size DIRT 0 0
  terrain_size DIRT2 0 0
  terrain_size DIRT3 0 0
  terrain_size DIRT_SNOW 0 0
}
```

---

### 63

> **They ask:** We build a map script together, part by part. The wish: something with pine forest of 6 percent in 15 clumps on grass 2 and 5 relics
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass 2 land of 55 percent for every player
> Heights: a few gentle hills
> Forests: pine forest of 6 percent in 15 clumps on grass 2
> Ground: med water of 10 percent in 8 clumps on water
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, 4 gold for each player, 3 groups of 3 gold, 2 groups of 4 stone
> Wild things: 4 macaw; 2 wolves for each player, 30 to 40 tiles from the town; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 5 dorado, more on larger maps; 5 tuna, more on larger maps
>
> Already on the map: the ground is GRASS, JUNGLE, WATER, GRASS2.
>
> The words of `<TERRAIN_GENERATION>`:
> - `create_terrain` may hold: base_terrain TYPE; beach_terrain TYPE; spacing_to_other_terrain_types N; spacing_to_specific_terrain TYPE N; set_flat_terrain_only; land_percent %; number_of_clumps N; clumping_factor N; set_scale_by_size; set_scale_by_groups; set_avoid_player_start_areas N; height_limits N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> create_terrain FOREST {
> 	base_terrain GRASS
> 	land_percent 7
> 	number_of_clumps 14
> 	set_scale_by_groups
> 	spacing_to_other_terrain_types 2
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: pine forest of 6 percent in 15 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* pine forest of 6 percent in 15 clumps on grass 2 */
create_terrain PINE_FOREST {
  base_terrain GRASS2
  land_percent 6
  number_of_clumps 15
  clumping_factor 15
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 64

> **They ask:** We build a map script together, part by part. The wish: I would like 22 dorado and pine forest of 10 percent in 12 clumps on grass.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: pine forest of 10 percent in 12 clumps on grass
> Ground: leaves of 5 percent in 34 clumps on grass, leaves of 4 percent in 30 clumps on grass, grass 3 of 6 percent in 14 clumps on grass
> Roads and fords: a way that joins the members of each team; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, beach becomes shallow
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 2 to 4 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: more gold and stone, and five relics
> Wild things: 22 dorado, more on larger maps; 22 tuna, more on larger maps; 22 snapper, more on larger maps; 8 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS, WATER, PINE_FOREST, FOREST, LEAVES, GRASS3, MED_WATER, DEEP_WATER.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map WiC_Team_Continental_v3:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_lands
> {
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

### 65

> **They ask:** We build a map script together, part by part. The wish: A map with 4 hawks and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 24 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; another 1 boar for each player, 16 to 22 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 4 hawks; 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 2 wolves for each player, 30 to 50 tiles from the town; 10 dorado, more on larger maps; 9 tuna, more on larger maps
>
> Already on the map: the ground is not yet laid.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 4 hawks; 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 2 wolves for each player, 30 to 50 tiles from the town; 10 dorado, more on larger maps; 9 tuna, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 4 hawks */
create_object HAWK {
  number_of_objects 4
}

/* 2 oak trees for each player, 4 to 5 tiles from the town */
create_object OAKTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

/* 3 oak trees for each player, 6 to 8 tiles from the town */
create_object OAKTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}

/* 2 wolves for each player, 30 to 50 tiles from the town */
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players 30
  max_distance_to_players 50
}

/* 10 dorado, more on larger maps */
create_object DORADO {
  number_of_objects 10
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
}

/* 9 tuna, more on larger maps */
create_object TUNA {
  number_of_objects 9
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
}
```

---

### 66

> **They ask:** We build a map script together, part by part. The wish: A map with 8 hills of up to 2 steps and 100 italian pine trees on grass.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 8 hills of up to 2 steps, more on larger maps
> Forests: jungle of 12 percent in 20 clumps on grass 2, forest of 5 percent in 8 clumps on grass 3, jungleleaves of 10 percent in 15 clumps on grass 2, junglegrass of 10 percent in 15 clumps on grass 2
> Ground: dirt 3 of 5 percent in 10 clumps on grass
> Roads and fords: a way that joins all lands; on it beach becomes beach 3
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: 5 relics
> Wild things: 100 italian pine trees on grass; 4 hawks, more on larger maps; 190 dorado, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is DIRT, GRASS, GRASS2, GRASS3.
>
> The words of `<TERRAIN_GENERATION>`:
> - `create_terrain` may hold: base_terrain TYPE; beach_terrain TYPE; spacing_to_other_terrain_types N; spacing_to_specific_terrain TYPE N; set_flat_terrain_only; land_percent %; number_of_clumps N; clumping_factor N; set_scale_by_size; set_scale_by_groups; set_avoid_player_start_areas N; height_limits N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> create_terrain FOREST {
> 	base_terrain GRASS
> 	land_percent 7
> 	number_of_clumps 14
> 	set_scale_by_groups
> 	spacing_to_other_terrain_types 2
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: jungle of 12 percent in 20 clumps on grass 2, forest of 5 percent in 8 clumps on grass 3, jungleleaves of 10 percent in 15 clumps on grass 2, junglegrass of 10 percent in 15 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* jungle of 12 percent in 20 clumps on grass 2 */
create_terrain JUNGLE {
  base_terrain GRASS2
  number_of_clumps 20
  spacing_to_other_terrain_types 3
  land_percent 12
  set_scale_by_groups
  clumping_factor 25
}

/* forest of 5 percent in 8 clumps on grass 3 */
create_terrain FOREST {
  base_terrain GRASS3
  number_of_clumps 8
  spacing_to_other_terrain_types 7
  land_percent 5
  set_scale_by_groups
}

/* jungleleaves of 10 percent in 15 clumps on grass 2 */
create_terrain DLC_JUNGLELEAVES {
  base_terrain GRASS2
  land_percent 10
  number_of_clumps 15
  set_scale_by_groups
  terrain_mask 1
}

/* junglegrass of 10 percent in 15 clumps on grass 2 */
create_terrain DLC_JUNGLEGRASS {
  base_terrain GRASS2
  land_percent 10
  number_of_clumps 15
  set_scale_by_groups
  terrain_mask 1
}
```

---

### 67

> **They ask:** We build a map script together, part by part. The wish: Make me a map with palm desert of 5 percent in 250 clumps on desert and 1 transport ship for each player on med water, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: palm desert of 5 percent in 250 clumps on desert
> Ground: grass 3 of 10 percent in 24 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 1 transport ship for each player on med water; 100 snapper, more on larger maps; 100 marlin 1 on beach, more on larger maps
>
> Already on the map: the ground is GRASS, SHALLOW, GRASS2, DESERT, DIRT, PALM_DESERT, GRASS3, WATER, MED_WATER.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 1 transport ship for each player on med water; 100 snapper, more on larger maps; 100 marlin 1 on beach, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 transport ship for each player on med water */
create_object TRANSPORT_SHIP {
  set_place_for_every_player
  terrain_to_place_on MED_WATER
}

/* 100 snapper, more on larger maps */
create_object SNAPPER {
  number_of_objects 100
  set_gaia_object_only
  temp_min_distance_group_placement 5
  set_scaling_to_map_size
  max_distance_to_other_zones 4
}

/* 100 marlin 1 on beach, more on larger maps */
create_object MARLIN1 {
  number_of_objects 100
  set_gaia_object_only
  temp_min_distance_group_placement 5
  set_scaling_to_map_size
  terrain_to_place_on BEACH
}
```

---

### 68

> **They ask:** We build a map script together, part by part. The wish: something with jungle of 6 percent in 12 clumps on grass and 5 relics on grass
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: jungle of 6 percent in 12 clumps on grass, jungle of 3 percent in 10 clumps on grass 3
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 turkeys for each player on grass 2
> Near resources: 3 deer for each player on grass 2, 11 to 13 tiles from the town; 3 deer for each player on grass 2, 15 to 18 tiles from the town; 6 berries for each player on grass 2, 9 to 11 tiles from the town; 2 stone for each player on grass 2, 12 to 14 tiles from the town; 2 stone for each player on grass 2, 15 to 18 tiles from the town
> Far resources: 5 relics on grass, at least 20 tiles from the towns
> Wild things: 2 jungle trees for each player, 3 jungle trees for each player
>
> Already on the map: the ground is GRASS3, GRASS2, JUNGLE, GRASS.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics on grass, at least 20 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics on grass, at least 20 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 20
  min_distance_group_placement 5
  temp_min_distance_group_placement 35
  terrain_to_place_on GRASS
}
```

---

### 69

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 1 transport ship for each player and water everywhere, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; a med water land of 5 tiles at 58 100; a med water land of 5 tiles at 60 100; a med water land of 5 tiles at 61 99; a med water land of 5 tiles at 63 99
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: water of 30 percent in 99 clumps on med water, med water of 10 percent in 99 clumps on water, another med water of 10 percent in 99 clumps on water, another med water of 10 percent in 99 clumps on water, water of 10 percent in 99 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: 1 transport ship for each player
>
> Already on the map: the ground is WATER, MED_WATER, DEEP_WATER.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: water of 30 percent in 99 clumps on med water, med water of 10 percent in 99 clumps on water, another med water of 10 percent in 99 clumps on water, another med water of 10 percent in 99 clumps on water, water of 10 percent in 99 clumps on med water
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* water of 30 percent in 99 clumps on med water */
create_terrain WATER {
  base_terrain MED_WATER
  land_percent 30
  number_of_clumps 99
}

/* med water of 10 percent in 99 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  land_percent 10
  number_of_clumps 99
  spacing_to_other_terrain_types 4
  clumping_factor 1
  terrain_mask 1
}

/* another med water of 10 percent in 99 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  land_percent 10
  number_of_clumps 99
  spacing_to_other_terrain_types 3
  clumping_factor 1
}

/* another med water of 10 percent in 99 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  land_percent 10
  number_of_clumps 99
  spacing_to_other_terrain_types 2
  clumping_factor 1
  terrain_mask 2
}

/* water of 10 percent in 99 clumps on med water */
create_terrain WATER {
  base_terrain MED_WATER
  land_percent 10
  number_of_clumps 99
  clumping_factor 1
  terrain_mask 2
}
```

---

### 70

> **They ask:** We build a map script together, part by part. The wish: A map with 1 transport ship for each player and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 3 gold for each player, 10 to 12 tiles from the town; 2 stone for each player, 10 to 12 tiles from the town; 1 boar for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 1 transport ship for each player; 100 shore fish, more on larger maps; 100 tuna, more on larger maps
>
> Already on the map: the ground is WATER, MED_WATER, DEEP_WATER.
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
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 1 transport ship for each player; 100 shore fish, more on larger maps; 100 tuna, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 transport ship for each player */
create_object TRANSPORT_SHIP {
  set_place_for_every_player
  max_distance_to_players 15
}

/* 100 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 100
  min_distance_group_placement 3
  temp_min_distance_group_placement 7
  set_gaia_object_only
  set_scaling_to_map_size
}

/* 100 tuna, more on larger maps */
create_object TUNA {
  number_of_objects 100
  set_gaia_object_only
  min_distance_group_placement 5
  set_scaling_to_map_size
  max_distance_to_other_zones 3
}
```

---

### 71

> **They ask:** We build a map script together, part by part. The wish: I would like 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 5 to 7 tiles from the town; one scout, 5 to 7 tiles from the town
> Near resources: berries, gold, stone, boars and deer
> Far resources: 5 relics, 4 gold for each player
> Wild things: wolves and hawks
>
> Already on the map: the ground is WATER, MED_WATER, DEEP_WATER.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, 4 gold for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics */
create_object RELIC {
  max_distance_to_other_zones 2
  avoid_forest_zone 1
  min_distance_to_players 25
  set_circular_placement
  min_distance_group_placement 1
  number_of_objects 5
  temp_min_distance_group_placement 38
}

/* 4 gold for each player */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 30
  max_distance_to_players 35
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
}
```

---

### 72

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 3 forest trees for each player and 4 gold for each player, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: snow forest of 17 percent in 40 clumps on snow
> Ground: water of 1 percent in 30 clumps on ice
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 sheep for each player, 18 to 24 tiles from the town; 4 berries for each player, 10 to 12 tiles from the town; 2 boars, each apart for each player, 15 to 19 tiles from the town; 2 boars, each apart for each player, 30 to 34 tiles from the town
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 3 forest trees for each player, 4 to 6 tiles from the town; 2 forest trees for each player, 8 to 10 tiles from the town; 2 wolves for each player, 30 to 40 tiles from the town
>
> Already on the map: the ground is ICE, SNOW, SNOW_FOREST, MED_WATER.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: water of 1 percent in 30 clumps on ice
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* water of 1 percent in 30 clumps on ice */
create_terrain WATER {
  base_terrain ICE
  land_percent 1
  number_of_clumps 30
  set_scale_by_groups
}
```

---

### 73

> **They ask:** We build a map script together, part by part. The wish: A map with 1 shipwreck for each player on beach and 14 hills of up to 7 steps on grass 3.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 14 hills of up to 7 steps on grass 3, more on larger maps
> Forests: jungle of 1 percent in 6 clumps on dirt, jungle of 12 percent in 15 clumps on grass 3
> Ground: shallow of 8 percent in 8 clumps on water, water of 1 percent in 5 clumps on grass 3, dirt 3 of 6 percent in 8 clumps on grass 3
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 6 to 8 tiles from the town; 4 sheep for each player, 6 to 10 tiles from the town
> Near resources: 6 berries for each player, 8 to 10 tiles from the town; 5 gold for each player, 8 to 11 tiles from the town; 2 turkeys in each of 2 groups for each player, at least 35 tiles from the towns; 4 deer for each player, at least 19 tiles from the towns
> Far resources: 5 relics, at least 25 tiles from the towns; 6 gold in each of 4 groups, at least 40 tiles from the towns; 4 groups of 6 gold, at least 40 tiles from the towns; 4 stone in each of 4 groups, at least 40 tiles from the towns; 4 groups of 5 stone, at least 40 tiles from the towns
> Wild things: 1 shipwreck for each player on beach; 6 skeleton for each player on dirt; 2 palm trees for each player; 3 palm trees for each player; 6 macaw, more on larger maps; 100 palm trees, more on larger maps
>
> Already on the map: the ground is GRASS3, WATER, DIRT, JUNGLE.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: shallow of 8 percent in 8 clumps on water, water of 1 percent in 5 clumps on grass 3, dirt 3 of 6 percent in 8 clumps on grass 3
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* shallow of 8 percent in 8 clumps on water */
create_terrain SHALLOW {
  base_terrain WATER
  number_of_clumps 8
  spacing_to_other_terrain_types 0
  land_percent 8
  set_scale_by_size
}

/* water of 1 percent in 5 clumps on grass 3 */
create_terrain WATER {
  base_terrain GRASS3
  spacing_to_other_terrain_types 5
  land_percent 1
  number_of_clumps 5
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* dirt 3 of 6 percent in 8 clumps on grass 3 */
create_terrain DIRT3 {
  base_terrain GRASS3
  number_of_clumps 8
  spacing_to_other_terrain_types 0
  land_percent 6
  set_scale_by_size
}
```

---

[Next page](part_v3_06.md)
