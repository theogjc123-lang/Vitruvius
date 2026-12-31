# The giant workshop: one layout's part of a real map pack, page 4 of 7

### 42

> **They ask:** We build a map script together, part by part. The wish: All the water you have, in one file.
> This layout is Tsunami: water everywhere; one grass land of 30 percent for every player
>
> The plan:
> Theme: Tsunami
> Players: in a circle
> Lands: water everywhere; one grass land of 30 percent for every player
> Heights: 15 hills of up to 7 steps on water, more on larger maps; another 15 hills of up to 7 steps on water, more on larger maps
> Forests: jungle of 4 percent in 20 clumps on grass, forest of 600 tiles in 24 clumps on leaves
> Ground: med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water
> Roads and fords: a way that joins the members of each team; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep in each of 2 groups for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 4 gold for each player; 6 relics, each apart
> Wild things: 2 palm forest trees for each player; 3 palm forest trees for each player; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 1, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, LEAVES, MED_WATER, DEEP_WATER, JUNGLE, FOREST.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> From the map WSVG_Homeland:
> ```rms
> <CONNECTION_GENERATION>
>
> start_random
>   percent_chance 50
>     create_connect_all_players_land
>     {
>       replace_terrain JUNGLE GRASS
>       terrain_cost JUNGLE 5
>       terrain_size JUNGLE 10 1
>     }
>   percent_chance 50
>     create_connect_all_players_land
>     {
>       replace_terrain JUNGLE GRASS
>       terrain_cost JUNGLE 2
>       terrain_size JUNGLE 5 1
>     }
> end_random
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins the members of each team; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins the members of each team; on it water becomes shallow, med water becomes shallow, deep water becomes shallow */
create_connect_teams_lands {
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
  terrain_size WATER 4 1
  terrain_size MED_WATER 4 1
  terrain_size DEEP_WATER 4 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

---

### 43

> **They ask:** We build a map script together, part by part. The wish: I want one map that can be anything: islands, forests, nomads, gold hills.
> This layout is El Dorado: grass 3 everywhere; a desert land of 2 percent; a dirt land of 97 percent; one beach land of 1 percent for every player
>
> The plan:
> Theme: El Dorado
> Players: in a circle
> Lands: grass 3 everywhere; a desert land of 2 percent; a dirt land of 97 percent; one beach land of 1 percent for every player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: dirt 2 of 10 percent in 20 clumps on dirt 3
> Roads and fords: a way that joins all players; on it water becomes beach
> Town: one Town Center; the usual villagers; 5 sheep for each player, 2 to 12 tiles from the town
> Near resources: 3 sheep for each player, 7 deer for each player, 1 boar for each player, 2 berries for each player, 3 gold for each player, 2 stone for each player
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 1 spearman for each player; 1 barracks for each player; 2 oak trees for each player; 3 oak trees for each player; 2 marlin 1, each apart for each player on beach; 25 shore fish on water, more on larger maps
>
> Already on the map: the ground is GRASS3, DESERT, DIRT, BEACH, DIRT3, DIRT2, BAMBOO, PALM_DESERT.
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
> create_object SHORE_FISH {
> 	number_of_objects 19
> 	temp_min_distance_group_placement 3
> 	set_gaia_object_only
> 	set_scaling_to_map_size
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 1 spearman for each player; 1 barracks for each player; 2 oak trees for each player; 3 oak trees for each player; 2 marlin 1, each apart for each player on beach; 25 shore fish on water, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 spearman for each player */
create_object SPEARMAN {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
  max_distance_to_other_zones 7
}

/* 1 barracks for each player */
create_object BARRACKS {
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 14
}

/* 2 oak trees for each player */
create_object OAKTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

/* 3 oak trees for each player */
create_object OAKTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}

/* 2 marlin 1, each apart for each player on beach */
create_object MARLIN1 {
  terrain_to_place_on BEACH
  number_of_objects 1
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 1
  max_distance_to_players 5
}

/* 25 shore fish on water, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 4
  terrain_to_place_on WATER
}
```

---

### 44

> **They ask:** We build a map script together, part by part. The wish: As many layouts as you can fit, and please keep every one playable.
> This layout is Zero: water everywhere; a grass land of 4 percent as land 100
>
> The plan:
> Theme: Zero
> Players: in a circle
> Lands: water everywhere; a grass land of 4 percent as land 100
> Heights: a few gentle hills
> Forests: pine forest of 16 percent in 11 clumps
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 6 relics, each apart; 4 gold for each player; 7 gold on land 100; 2 groups of 5 gold on land 100; 5 stone on land 100
> Wild things: 6 hawks; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, PINE_FOREST, MED_WATER. Lands with numbers: 100.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 6 relics, each apart; 4 gold for each player; 7 gold on land 100; 2 groups of 5 gold on land 100; 5 stone on land 100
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

/* 7 gold on land 100 */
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

/* 2 groups of 5 gold on land 100 */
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

/* 5 stone on land 100 */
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

---

### 45

> **They ask:** We build a map script together, part by part. The wish: A pack for a national cup: the classic lands, one drawn by lot.
> This layout is Duopoly: grass 2 everywhere; a grass 3 land of 1 percent, 4 steps high; another a grass 3 land of 1 percent, 4 steps high
>
> The plan:
> Theme: Duopoly
> Players: in a circle
> Lands: grass 2 everywhere; a grass 3 land of 1 percent, 4 steps high; another a grass 3 land of 1 percent, 4 steps high
> Heights: 20 hills of up to 7 steps on grass, more on larger maps
> Forests: forest of 12 percent in 27 clumps on grass
> Ground: grass 3 of 20 percent in 80 clumps on grass, grass of 12 percent in 50 clumps on grass 3
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep in each of 2 groups for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 2 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
> Wild things: 3 oak trees for each player; 20 oak trees on grass, more on larger maps; 2 wolves, each apart, more on larger maps; another 2 wolves, each apart, more on larger maps
>
> Already on the map: the ground is GRASS2, GRASS, GRASS3, DESERT, DIRT, FOREST.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: grass 3 of 20 percent in 80 clumps on grass, grass of 12 percent in 50 clumps on grass 3
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* grass 3 of 20 percent in 80 clumps on grass */
create_terrain GRASS3 {
  base_terrain GRASS
  number_of_clumps 80
  spacing_to_other_terrain_types 0
  land_percent 20
  set_scale_by_size
}

/* grass of 12 percent in 50 clumps on grass 3 */
create_terrain GRASS {
  base_terrain GRASS3
  number_of_clumps 50
  spacing_to_other_terrain_types 0
  land_percent 12
  set_scale_by_size
}
```

---

### 46

> **They ask:** We build a map script together, part by part. The wish: Maps for a hidden cup. Eleven or so, all fair, all different.
> This layout is Arabia: grass everywhere; one grass land of 20 percent for each player
>
> The plan:
> Theme: Arabia
> Players: in a circle
> Lands: grass everywhere; one grass land of 20 percent for each player
> Heights: 15 hills of up to 5 steps on grass, more on larger maps
> Forests: pine forest of 10 percent in 12 clumps on grass, pine forest of 2 percent in 3 clumps on grass
> Ground: deep water of 5 percent in 8 clumps on med water, water of 1 percent in 8 clumps on med water, leaves of 9 percent in 20 clumps on grass, dirt 3 of 2 percent in 24 clumps on grass, grass 2 of 2 percent in 10 clumps on leaves
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 1 sheep for each player, 9 to 10 tiles from the town
> Near resources: 2 sheep in each of 2 groups for each player, 14 to 23 tiles from the town; 8 deer for each player, 17 to 20 tiles from the town; 1 boar for each player, 15 to 19 tiles from the town; 1 boar for each player, 16 to 20 tiles from the town; 7 gold for each player, 12 to 15 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
> Far resources: 4 gold for each player, 24 to 28 tiles from the town; 3 gold in each of 2 groups, more on larger maps, at least 40 tiles from the towns; 3 stone, more on larger maps, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 pine trees for each player; 3 pine trees for each player; 30 pine trees, more on larger maps; 2 wolves for each player; 2 wolves, each apart, more on larger maps; 15 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS, WATER, MED_WATER, DEEP_WATER, PINE_FOREST, LEAVES, DIRT3, GRASS2.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player, 24 to 28 tiles from the town; 3 gold in each of 2 groups, more on larger maps, at least 40 tiles from the towns; 3 stone, more on larger maps, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 4 gold for each player, 24 to 28 tiles from the town */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 24
  max_distance_to_players 28
  min_distance_group_placement 9
  max_distance_to_other_zones 6
}

/* 3 gold in each of 2 groups, more on larger maps, at least 40 tiles from the towns */
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_scaling_to_map_size
  temp_min_distance_group_placement 20
  min_distance_group_placement 10
}

/* 3 stone, more on larger maps, at least 40 tiles from the towns */
create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_scaling_to_map_size
  temp_min_distance_group_placement 25
  min_distance_group_placement 10
}

/* 5 relics, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  min_distance_group_placement 5
  temp_min_distance_group_placement 20
}
```

---

### 47

> **They ask:** We build a map script together, part by part. The wish: Eleven good maps for a national championship, behind one name.
> This layout is Arabia: dirt everywhere; one dirt land of 25 percent for every player
>
> The plan:
> Theme: Arabia
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 25 percent for every player
> Heights: 20 hills of up to 7 steps on dirt, more on larger maps
> Forests: palm desert of 11 percent in 11 clumps on dirt, forest of 1 percent in 3 clumps on dirt
> Ground: desert of 10 percent in 16 clumps on dirt, dirt 3 of 2 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt, water of 16 tiles in 8 clumps on palm desert
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 groups of 2 sheep for each player, 14 to 26 tiles from the town; 4 deer for each player, 18 to 23 tiles from the town; 1 boar for each player, 16 to 21 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 13 tiles from the town; 7 gold for each player, 13 to 16 tiles from the town
> Far resources: 4 gold for each player; 4 stone for each player; 3 gold in each of 2 groups, more on larger maps; 3 stone, more on larger maps; 5 relics
> Wild things: 2 palm trees for each player; 3 palm trees for each player; 30 palm trees, more on larger maps; 2 wolves for each player; 2 wolves, each apart, more on larger maps; 15 shore fish, more on larger maps
>
> Already on the map: the ground is DIRT, PALM_DESERT, DESERT, FOREST, DIRT3, GRASS3, WATER.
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
> create_object SHORE_FISH {
> 	number_of_objects 19
> 	temp_min_distance_group_placement 3
> 	set_gaia_object_only
> 	set_scaling_to_map_size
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 palm trees for each player; 3 palm trees for each player; 30 palm trees, more on larger maps; 2 wolves for each player; 2 wolves, each apart, more on larger maps; 15 shore fish, more on larger maps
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

/* 30 palm trees, more on larger maps */
create_object PALMTREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 20
}

/* 2 wolves for each player */
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 32
  max_distance_to_players 45
  temp_min_distance_group_placement 12
}

/* 2 wolves, each apart, more on larger maps */
create_object WOLF {
  number_of_groups 2
  number_of_objects 1
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 20
  min_distance_to_players 40
}

/* 15 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 15
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 5
  min_distance_group_placement 3
}
```

---

### 48

> **They ask:** We build a map script together, part by part. The wish: The two Americas in one map: deserts, jungles, gold, cenotes.
> This layout is Mesas: one ice land of 18 percent for every player
>
> The plan:
> Theme: Mesas
> Players: in a circle
> Lands: one ice land of 18 percent for every player
> Heights: 18 hills of up to 4 steps on ice, more on larger maps
> Forests: palm desert of 2 percent in 4 clumps on desert
> Ground: leaves of 200 tiles in 2 clumps on desert, another leaves of 200 tiles in 2 clumps on desert, dirt of 20 percent in 25 clumps on desert
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 groups of 2 sheep for each player on dirt, 14 to 30 tiles from the town; 1 boar for each player on dirt, 16 to 22 tiles from the town; 1 boar for each player on desert, 16 to 22 tiles from the town
> Far resources: 5 relics on dirt, at least 25 tiles from the towns; 4 gold for each player on desert, 25 to 35 tiles from the town
> Wild things: 10 crater, more on larger maps; 50 skeleton, more on larger maps; 50 cactus, more on larger maps; 1 palm tree for each player, 4 to 6 tiles from the town; 2 palm trees for each player, 6 to 9 tiles from the town; 1 palm tree for each player, 6 to 9 tiles from the town
>
> Already on the map: the ground is ICE, DESERT, LEAVES, PALM_DESERT.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: palm desert of 2 percent in 4 clumps on desert
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* palm desert of 2 percent in 4 clumps on desert */
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percent 2
  number_of_clumps 4
  clumping_factor 99
  set_scale_by_groups
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
}
```

---

### 49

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

### 50

> **They ask:** We build a map script together, part by part. The wish: I want one map that can be anything: islands, forests, nomads, gold hills.
> This layout is Shorelands: water everywhere; one dirt land of 30 percent for each player
>
> The plan:
> Theme: Shorelands
> Players: in a circle
> Lands: water everywhere; one dirt land of 30 percent for each player
> Heights: 14 hills of up to 2 steps, more on larger maps
> Forests: palm desert of 8 percent in 8 clumps on dirt
> Ground: desert of 5 percent in 4 clumps on water, med water of 30 percent in 10 clumps on water
> Roads and fords: a way that joins all players; on it water becomes shallow
> Town: one Town Center, one scout, the usual villagers, 5 sheep for each player
> Near resources: 3 sheep for each player, 5 deer for each player, 1 boar for each player, 8 berries for each player, 6 gold for each player, 1 stone mine for each player
> Far resources: 5 relics, each apart
> Wild things: 3 outpost for each player, 13 to 15 tiles from the town; 1 barracks for each player, 8 to 14 tiles from the town; 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 6 dorado, more on larger maps; 6 tuna, more on larger maps
>
> Already on the map: the ground is WATER, DIRT, PALM_DESERT.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: desert of 5 percent in 4 clumps on water, med water of 30 percent in 10 clumps on water
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* desert of 5 percent in 4 clumps on water */
create_terrain DESERT {
  base_terrain WATER
  land_percent 5
  number_of_clumps 4
  spacing_to_other_terrain_types 4
}

/* med water of 30 percent in 10 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  land_percent 30
  number_of_clumps 10
  spacing_to_other_terrain_types 4
  set_scale_by_groups
}
```

---

### 51

> **They ask:** We build a map script together, part by part. The wish: All the water you have, in one file.
> This layout is Greatlake: water everywhere; a water land of 30 percent
>
> The plan:
> Theme: Greatlake
> Players: in a circle
> Lands: water everywhere; a water land of 30 percent
> Heights: 15 hills of up to 7 steps on water, more on larger maps
> Forests: pine forest of 10 percent in 9 clumps
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all lands; on it leaves becomes water, pine forest becomes water
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 3 relics, each apart, at least 25 tiles from the towns
> Wild things: 2 oak forest trees for each player, 4 to 5 tiles from the town; 3 oak forest trees for each player, 6 to 8 tiles from the town; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, PINE_FOREST.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map GigaRandom(Standard):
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
> From the map ES@Canals_v2:
> ```rms
> <CONNECTION_GENERATION>
>
> create_connect_all_players_land
> {
>   replace_terrain GRASS         WATER
>   replace_terrain GRASS3        WATER
>   replace_terrain LEAVES        WATER
>   replace_terrain WATER         WATER
>   replace_terrain BEACH         WATER
>   replace_terrain PALM_DESERT   WATER
>   terrain_cost    GRASS         4
>   terrain_cost    GRASS3        4
>   terrain_cost    LEAVES        4
>   terrain_cost    WATER         4
>   terrain_cost    BEACH         4
>   terrain_cost    PALM_DESERT   8
>   terrain_size    GRASS         1       0
>   terrain_size    GRASS3        1       0
>   terrain_size    LEAVES        1       0
>   terrain_size    WATER         2       1
>   terrain_size    BEACH         1       0
>   terrain_size    PALM_DESERT   1       0
> }
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all lands; on it leaves becomes water, pine forest becomes water
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all lands; on it leaves becomes water, pine forest becomes water */
create_connect_all_lands {
  replace_terrain LEAVES WATER
  replace_terrain PINE_FOREST WATER
  terrain_cost LEAVES 7
  terrain_cost PINE_FOREST 9
  terrain_cost DEEP_WATER 15
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost BEACH 7
  terrain_size LEAVES 5 1
  terrain_size PINE_FOREST 4 1
  terrain_size FOREST 0 0
}
```

---

### 52

> **They ask:** We build a map script together, part by part. The wish: The two Americas in one map: deserts, jungles, gold, cenotes.
> This layout is Atacama: desert everywhere; one desert land of 50 percent for each player; a grass 3 land of 25 percent as land 3
>
> The plan:
> Theme: Atacama
> Players: in a circle
> Lands: desert everywhere; one desert land of 50 percent for each player; a grass 3 land of 25 percent as land 3
> Heights: a few gentle hills
> Forests: palm desert of 5 percent in 100 clumps on desert, jungle of 3 percent in 20 clumps on grass 3
> Ground: water of 150 tiles in 10 clumps on grass 3
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 turkeys for each player, 2 to 12 tiles from the town
> Near resources: 6 berries for each player; 2 groups of 2 turkeys for each player; 4 deer for each player; 2 javelinas, each apart for each player; 7 gold for each player; 5 stone for each player
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 jaguars for each player; 2 jaguars, each apart, more on larger maps; 2 jungle trees for each player; 3 jungle trees for each player; 25 shore fish, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map GigaRandom(Standard):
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
> From the map GigaRandom(Standard):
> ```rms
> <LAND_GENERATION>
>
>   base_terrain JUNGLE
>
> create_player_lands
> {
>      terrain_type GRASS
>      land_percent 100
>      base_size 14
>      border_fuzziness 15
>      set_zone_by_team
>      other_zone_avoidance_distance 18
> }
>
> /* ************************************ */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: desert everywhere; one desert land of 50 percent for each player; a grass 3 land of 25 percent as land 3
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* desert everywhere */
base_terrain DESERT

/* one desert land of 50 percent for each player */
create_player_lands {
  terrain_type DESERT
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

/* a grass 3 land of 25 percent as land 3 */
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
```

---

### 53

> **They ask:** We build a map script together, part by part. The wish: One map file for our tournament, with two dozen different lands in it.
> This layout is Baltic: grass everywhere; one grass snow land of 85 percent for each player; a grass 3 land of 60 percent
>
> The plan:
> Theme: Baltic
> Players: in a circle
> Lands: grass everywhere; one grass snow land of 85 percent for each player; a grass 3 land of 60 percent
> Heights: a few gentle hills
> Forests: snow forest of 10 percent in 12 clumps on grass snow
> Ground: grass 2 of 12 percent in 10 clumps on grass snow, grass snow of 1 percent in 4 clumps on grass 3
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 3 gold for each player, 6 berries for each player, 2 sheep in each of 2 groups for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player
> Far resources: 5 relics, 2 groups of 4 stone
> Wild things: 4 macaw; 25 shore fish, more on larger maps; 2 wolves for each player; 2 wolves, each apart, more on larger maps; 2 oak trees for each player; 3 oak trees for each player
>
> Already on the map: the ground is GRASS, GRASS_SNOW, GRASS3.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: snow forest of 10 percent in 12 clumps on grass snow
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* snow forest of 10 percent in 12 clumps on grass snow */
create_terrain SNOW_FOREST {
  base_terrain GRASS_SNOW
  spacing_to_other_terrain_types 2
  land_percent 10
  number_of_clumps 12
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 54

> **They ask:** We build a map script together, part by part. The wish: We are a small league and want all our maps in one, so nobody knows what comes.
> This layout is Hills: dirt everywhere; one dirt land of 10 percent for each player
>
> The plan:
> Theme: Hills
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 10 percent for each player
> Heights: a few gentle hills
> Forests: pine forest of 12 percent in 18 clumps on dirt
> Ground: grass 2 of 60 percent in 80 clumps on dirt, dirt 3 of 4 percent in 4 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 2 to 12 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 12 to 30 tiles from the town; 5 deer for each player, 10 to 22 tiles from the town; 2 boars, each apart for each player, 12 to 22 tiles from the town; 6 gold in each of 2 groups for each player, 12 to 16 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town
> Far resources: 6 relics, each apart; 4 gold for each player; 3 gold in each of 3 groups; 4 stone in each of 2 groups
> Wild things: 5 dorado, more on larger maps; 5 tuna, more on larger maps; 5 snapper, more on larger maps; 3 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 6 macaw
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
> From the map CM_Hunger Games:
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
> terrain_type DIRT3
> land_percent 100
> top_border 40
> bottom_border 40
> left_border 40
> right_border 40
> clumping_factor 15
> base_size 2
> set_zone_randomly
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 15 50
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 85 50
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 50 15
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 50 85
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 1 1
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 1 99
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 99 1
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 99 99
> clumping_factor 15
> }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: dirt everywhere; one dirt land of 10 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* dirt everywhere */
base_terrain DIRT

/* one dirt land of 10 percent for each player */
create_player_lands {
  terrain_type DIRT
  land_percent 10
  right_border 0
  left_border 0
  top_border 0
  bottom_border 0
  base_size 14
  border_fuzziness 15
  clumping_factor 15
  base_elevation 6
}
```

---

### 55

> **They ask:** We build a map script together, part by part. The wish: Every kind of land in one map, and gold in different places each time.
> This layout is Mongolia: dirt everywhere; one dirt land of 25 percent for every player
>
> The plan:
> Theme: Mongolia
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 25 percent for every player
> Heights: 20 hills of up to 7 steps on dirt, more on larger maps
> Forests: pine forest of 12 percent in 13 clumps on dirt
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 14 to 27 tiles from the town; 4 deer for each player, 18 to 24 tiles from the town; 1 boar for each player, 16 to 21 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 11 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town
> Far resources: 4 gold for each player, 26 to 32 tiles from the town; 2 groups of 3 gold, more on larger maps, at least 40 tiles from the towns; 3 stone, more on larger maps, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 pine trees for each player; 3 pine trees for each player; 32 pine trees, more on larger maps; 2 wolves for each player; 3 wolves, each apart, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map CM_Acropolis:
> ```rms
> <LAND_GENERATION>
>
> /* The map is first covered with the base terrain before other lands are placed */
> base_terrain GRASS
>
>
> /* The lands that the players will start on */
> create_player_lands
> {
>      terrain_type GRASS
>
>      /* The percentage of lands taken by ALL the players.
>         Each player will get an equal portion of the percentage. */
>      land_percent 50
>
>      /* The base size will create a minimum land area for each player. */
>      base_size 15
>
>      /* The fuzziness, or raggedness of the edges. 20 is normal. */
>      border_fuzziness 20
>
>      /* The clumping factor determines how round or stringy the land will be. 20 is normal.
>         Low numbers will be stringy, high numbers will make more round-square shapes. */
>      clumping_factor 25
>
>      /* The players can be in their own zones or they can share zones. */
>      /* no zone given, each player in seperate zone */
>
>      /* The distance to separate player zones from each other. */
>      other_zone_avoidance_distance 5
> }
>
>
> /* **************************************** */
> ```
> From the map CM_Hunger Games:
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
> terrain_type DIRT3
> land_percent 100
> top_border 40
> bottom_border 40
> left_border 40
> right_border 40
> clumping_factor 15
> base_size 2
> set_zone_randomly
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 15 50
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 85 50
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 50 15
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 50 85
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 1 1
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 1 99
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 99 1
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 99 99
> clumping_factor 15
> }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: dirt everywhere; one dirt land of 25 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* dirt everywhere */
base_terrain DIRT

/* one dirt land of 25 percent for every player */
create_player_lands {
  terrain_type DIRT
  land_percent 25
  base_size 9
}
```

---

[Next page](part_v2_05.md)
