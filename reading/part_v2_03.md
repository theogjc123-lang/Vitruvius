# The giant workshop: one layout's part of a real map pack, page 3 of 3

### 27

> **They ask:** We build a map script together, part by part. The wish: A pack for a national cup: the classic lands, one drawn by lot.
> This layout is Yucatan: water everywhere; one grass 3 land of 95 percent for each player
>
> The plan:
> Theme: Yucatan
> Players: in a circle
> Lands: water everywhere; one grass 3 land of 95 percent for each player
> Heights: 10 hills of up to 4 steps, more on larger maps; 7 hills of up to 7 steps, more on larger maps
> Forests: jungle of 30 percent in 30 clumps on grass 3, jungle of 1 percent in 20 clumps on grass 3
> Ground: grass 3 of 7 percent in 19 clumps on jungle, grass 3 of 3 percent in 10 clumps on water, leaves of 3 percent in 26 clumps on grass 3, leaves of 1 percent in 40 clumps on grass 3, grass of 2 percent in 24 clumps on grass 3
> Roads and fords: a way that joins all players; on it forest becomes grass 3, jungle becomes grass 3
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 turkeys in each of 2 groups for each player, 10 to 12 tiles from the town
> Near resources: 2 groups of 6 berries for each player, 7 gold for each player, 5 stone for each player, 2 groups of 2 turkeys for each player, 8 deer for each player, 2 javelinas for each player
> Far resources: 5 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 2 jaguars for each player, 30 to 40 tiles from the town; 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 12 macaw, more on larger maps; 3 jaguars, each apart, more on larger maps, 40 to 120 tiles from the town; 100 palm trees, at least 6 tiles from the towns
>
> Already on the map: the ground is WATER, GRASS3, JUNGLE, LEAVES, GRASS, MED_WATER.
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
> 	set_place_for_every_player
> 	terrain_to_place_on DLC_WATER5
> 	find_closest
> 	set_gaia_object_only
> 	second_object DORADO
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 jaguars for each player, 30 to 40 tiles from the town; 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 12 macaw, more on larger maps; 3 jaguars, each apart, more on larger maps, 40 to 120 tiles from the town; 100 palm trees, at least 6 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 jaguars for each player, 30 to 40 tiles from the town */
create_object JAGUAR {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 30
  max_distance_to_players 40
}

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

/* 12 macaw, more on larger maps */
create_object MACAW {
  number_of_objects 12
  set_scaling_to_map_size
}

/* 3 jaguars, each apart, more on larger maps, 40 to 120 tiles from the town */
create_object JAGUAR {
  number_of_groups 3
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players 40
  max_distance_to_players 120
}

/* 100 palm trees, at least 6 tiles from the towns */
create_object PALMTREE {
  number_of_objects 100
  set_gaia_object_only
  min_distance_to_players 6
  min_distance_group_placement 2
}
```

---

### 28

> **They ask:** We build a map script together, part by part. The wish: I want one map that can be anything: islands, forests, nomads, gold hills.
> This layout is Two Rivers: grass everywhere; one grass 2 land of 10 percent for every player; a water land of 20 percent; another a water land of 20 percent
>
> The plan:
> Theme: Two Rivers
> Players: in a circle
> Lands: grass everywhere; one grass 2 land of 10 percent for every player; a water land of 20 percent; another a water land of 20 percent
> Heights: a few gentle hills
> Forests: pine forest of 2 percent in 5 clumps on grass 2, forest of 10 percent in 27 clumps on grass
> Ground: med water of 2 percent in 10 clumps on water
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, beach becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 2 to 12 tiles from the town
> Near resources: 1 boar for each player, 12 to 22 tiles from the town; 1 gold mine for each player, 12 to 16 tiles from the town; 6 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 12 to 30 tiles from the town; 5 deer for each player, 10 to 22 tiles from the town
> Far resources: 5 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 6 hawks; 4 macaw; 2 wolves for each player; 2 wolves, each apart, more on larger maps; 2 oak trees for each player; 3 oak trees for each player
>
> Already on the map: the ground is GRASS, GRASS2, WATER.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: pine forest of 2 percent in 5 clumps on grass 2, forest of 10 percent in 27 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* pine forest of 2 percent in 5 clumps on grass 2 */
create_terrain PINE_FOREST {
  base_terrain GRASS2
  land_percent 2
  number_of_clumps 5
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* forest of 10 percent in 27 clumps on grass */
create_terrain FOREST {
  base_terrain GRASS
  spacing_to_other_terrain_types 4
  land_percent 10
  number_of_clumps 27
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 29

> **They ask:** We build a map script together, part by part. The wish: I want one map that can be anything: islands, forests, nomads, gold hills.
> This layout is Team Islands: water everywhere; one snow land of 45 percent for every player
>
> The plan:
> Theme: Team Islands
> Players: in a circle
> Lands: water everywhere; one snow land of 45 percent for every player
> Heights: 14 hills of up to 7 steps on snow, more on larger maps
> Forests: snow forest of 8 percent in 8 clumps on snow
> Ground: med water of 40 percent in 10 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins the members of each team; on it grass becomes road 2, grass 2 becomes road 2, grass 3 becomes road 2, grass snow becomes road 2, dirt snow becomes road 2, snow becomes road 2
> Town: one Town Center; one scout, 7 to 9 tiles from the town; the usual villagers; 5 sheep for each player, 2 to 12 tiles from the town
> Near resources: 3 sheep for each player, 12 to 30 tiles from the town; 8 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 12 to 22 tiles from the town; 2 berries for each player, 8 to 18 tiles from the town; 1 gold mine for each player, 12 to 16 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town
> Far resources: 3 relics, each apart, at least 25 tiles from the towns
> Wild things: 4 macaw; 1 outpost for each player; 1 stable for each player; 20 snowpine trees, more on larger maps; 15 salmon, more on larger maps; 10 snapper, more on larger maps
>
> Already on the map: the ground is WATER, SNOW, MED_WATER, DEEP_WATER, SNOW_FOREST, GRASS_SNOW, PINE_FOREST, DIRT_SNOW, GRASS2.
>
> The words of `<ELEVATION_GENERATION>`:
> - `create_elevation` may hold: base_terrain TYPE; number_of_clumps N; set_scale_by_size; set_scale_by_groups; spacing N; enable_balanced_elevation
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map ZN@Docklands:
> ```rms
> <ELEVATION_GENERATION>
> /* required for land base elevation to work */
>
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 14 hills of up to 7 steps on snow, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 14 hills of up to 7 steps on snow, more on larger maps */
create_elevation 7 {
  base_terrain SNOW
  number_of_clumps 14
  number_of_tiles 1200
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 30

> **They ask:** We build a map script together, part by part. The wish: I want one map that can be anything: islands, forests, nomads, gold hills.
> This layout is Duopoly: grass 2 everywhere; a grass 3 land of 1 percent, 4 steps high; another a grass 3 land of 1 percent, 4 steps high
>
> The plan:
> Theme: Duopoly
> Players: in a circle
> Lands: grass 2 everywhere; a grass 3 land of 1 percent, 4 steps high; another a grass 3 land of 1 percent, 4 steps high
> Heights: 20 hills of up to 7 steps on grass, more on larger maps
> Forests: forest of 12 percent in 27 clumps on grass
> Ground: grass 3 of 20 percent in 80 clumps on grass, grass of 8 percent in 50 clumps on grass 3
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 1 boar for each player, 12 to 22 tiles from the town; 6 gold for each player, 12 to 16 tiles from the town; 3 stone for each player, 14 to 18 tiles from the town; 2 sheep in each of 2 groups for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
> Far resources: 4 relics, each apart; 4 gold for each player
> Wild things: 6 hawks; 4 macaw; 3 oak trees for each player, 4 to 5 tiles from the town; 15 oak trees on grass, more on larger maps, at least 8 tiles from the towns; 2 wolves, each apart, more on larger maps, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town
>
> Already on the map: the ground is GRASS2, GRASS, GRASS3, DESERT, DIRT, FOREST.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 relics, each apart; 4 gold for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 4 relics, each apart */
create_object RELIC {
  number_of_objects 1
  number_of_groups 4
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
```

---

### 31

> **They ask:** We build a map script together, part by part. The wish: A pack for a national cup: the classic lands, one drawn by lot.
> This layout is Desertfox: dirt everywhere; one desert land of 5 percent for each player
>
> The plan:
> Theme: Desertfox
> Players: in a circle
> Lands: dirt everywhere; one desert land of 5 percent for each player
> Heights: a few gentle hills
> Forests: forest of 20 percent in 10 clumps on dirt, palm desert of 1 percent in 16 clumps on desert
> Ground: dirt 3 of 10 percent in 5 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 2 wolves for each player; 2 wolves, each apart, more on larger maps; 3 palm trees for each player; 20 palm trees on dirt, more on larger maps
>
> Already on the map: the ground is DIRT, DESERT, FOREST, DIRT3, PALM_DESERT.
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
> 	set_place_for_every_player
> 	terrain_to_place_on DLC_WATER5
> 	find_closest
> 	set_gaia_object_only
> 	second_object DORADO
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
> ```rms
> create_object TREE_I {
> 	terrain_to_place_on DESERT
> 	number_of_objects 30
> 	set_gaia_object_only
> 	set_scaling_to_map_size
> 	min_distance_to_players 16
> 	set_circular_placement
> 	min_distance_group_placement 2
> 	temp_min_distance_group_placement 13
>   	resource_delta 2375
> }
> ```
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 wolves for each player; 2 wolves, each apart, more on larger maps; 3 palm trees for each player; 20 palm trees on dirt, more on larger maps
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

/* 3 palm trees for each player */
create_object PALMTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  min_distance_group_placement 4
}

/* 20 palm trees on dirt, more on larger maps */
create_object PALMTREE {
  terrain_to_place_on DIRT
  number_of_objects 20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 10
}
```

---

[Back to the list](README.md)
