# More parts of real maps, page 8 of 11

### 103

> **They ask:** We build a map script together, part by part. The wish: A map with 5 relics and 1 transport ship for each player on med water.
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
> Already on the map: the ground is GRASS, SHALLOW, GRASS2, DESERT, DIRT, PALM_DESERT.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: grass 3 of 10 percent in 24 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* grass 3 of 10 percent in 24 clumps on dirt */
create_terrain GRASS3 {
  base_terrain DIRT
  land_percent 10
  number_of_clumps 24
  set_scale_by_groups
  spacing_to_other_terrain_types 3
}
```

---

### 104

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 4 gold for each player and 5 oak trees, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 30 percent for every player
> Heights: a few gentle hills
> Forests: forest of 6 percent in 9 clumps on grass, forest of 2 percent in 3 clumps on grass 2
> Ground: med water of 20 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 5 gold for each player, 5 stone for each player, 6 berries for each player, 2 sheep in each of 2 groups for each player, 4 deer for each player
> Far resources: 4 gold for each player; 3 gold on land 30 on grass 2, more on larger maps; 3 stone on land 30 on grass 2, more on larger maps; 5 relics
> Wild things: 5 oak trees, each apart on land 30 on grass 2, more on larger maps; 2 wolves for each player; 3 oak trees for each player; 20 oak trees on grass, more on larger maps; 6 hawks, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, GRASS2, FOREST, MED_WATER, DEEP_WATER, GRASS3, DIRT3. Lands with numbers: 30.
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
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 5 oak trees, each apart on land 30 on grass 2, more on larger maps; 2 wolves for each player; 3 oak trees for each player; 20 oak trees on grass, more on larger maps; 6 hawks, more on larger maps; 25 shore fish, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 oak trees, each apart on land 30 on grass 2, more on larger maps */
create_object OAKTREE {
  terrain_to_place_on GRASS2
  number_of_objects 1
  number_of_groups 5
  set_gaia_object_only
  set_scaling_to_map_size
  place_on_specific_land_id 30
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

/* 3 oak trees for each player */
create_object OAKTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  min_distance_group_placement 4
}

/* 20 oak trees on grass, more on larger maps */
create_object OAKTREE {
  terrain_to_place_on GRASS
  number_of_objects 20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 10
}

/* 6 hawks, more on larger maps */
create_object HAWK {
  number_of_objects 6
  set_scaling_to_map_size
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

### 105

> **They ask:** We build a map script together, part by part. The wish: Make me a map with palm desert of 11 percent in 14 clumps on grass and 3 palm trees for each player, please.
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
> Already on the map: the ground is DESERT, GRASS, WATER.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: palm desert of 11 percent in 14 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* palm desert of 11 percent in 14 clumps on grass */
create_terrain PALM_DESERT {
  base_terrain GRASS
  land_percent 11
  number_of_clumps 14
  set_avoid_player_start_areas
  set_scale_by_groups
  spacing_to_other_terrain_types 3
}
```

---

### 106

> **They ask:** We build a map script together, part by part. The wish: I would like forest of 6 percent in 14 clumps and 22 dorado.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: forest of 6 percent in 14 clumps
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all players; on it water becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 7 relics, each apart; 4 gold for each player
> Wild things: 22 dorado, more on larger maps; 22 tuna, more on larger maps; 22 snapper, more on larger maps; 8 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, FOREST, GRASS3.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map BR_ElDorado:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
>   replace_terrain WATER SHALLOW
>   terrain_cost    WATER 7
>   terrain_size    WATER 3       1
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
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all players; on it water becomes shallow
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all players; on it water becomes shallow */
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  terrain_cost WATER 4
  terrain_cost MED_WATER 2
  terrain_size WATER 3 1
  terrain_size MED_WATER 1 1
  terrain_cost GRASS 2
  terrain_cost FOREST 7
  terrain_cost BEACH 3
  terrain_size GRASS3 0 0
  terrain_size FOREST 0 0
}
```

---

### 107

> **They ask:** We build a map script together, part by part. The wish: something with 5 relics and 4 hawks
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: water of 1 percent in 18 clumps on palm desert
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 6 berries for each player on desert, 10 to 55 tiles from the town; 5 stone for each player on desert, 14 to 18 tiles from the town; 4 groups of 3 sheep for each player on desert, 10 to 50 tiles from the town; 8 deer for each player on desert, 11 to 16 tiles from the town; 3 javelinas for each player on desert, 13 to 30 tiles from the town; 1 boar for each player on desert, 14 to 18 tiles from the town
> Far resources: 5 relics, 4 gold for each player on desert, 5 gold in each of 6 groups on desert, 6 groups of 4 stone on desert
> Wild things: 4 hawks; 200 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS, DIRT, DESERT, FOREST, PALM_DESERT.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: water of 1 percent in 18 clumps on palm desert
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* water of 1 percent in 18 clumps on palm desert */
create_terrain WATER {
  base_terrain PALM_DESERT
  land_percent 1
  number_of_clumps 18
  set_scale_by_groups
}
```

---

### 108

> **They ask:** We build a map script together, part by part. The wish: something with 30 pine trees and pine forest of 12 percent in 20 clumps on dirt
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 25 percent for each player
> Heights: 15 hills of up to 7 steps on dirt, more on larger maps
> Forests: pine forest of 12 percent in 20 clumps on dirt, snow forest of 3 percent in 30 clumps on pine forest
> Ground: dirt 3 of 14 percent in 50 clumps on dirt, dirt snow of 5 percent in 8 clumps on dirt, dirt snow of 3 percent in 12 clumps on dirt, grass 3 of 2 percent in 10 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 30 pine trees, more on larger maps, at least 8 tiles from the towns
>
> Already on the map: the ground is DIRT.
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
>
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: pine forest of 12 percent in 20 clumps on dirt, snow forest of 3 percent in 30 clumps on pine forest
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* pine forest of 12 percent in 20 clumps on dirt */
create_terrain PINE_FOREST {
  base_terrain DIRT
  spacing_to_other_terrain_types 5
  land_percent 12
  number_of_clumps 20
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* snow forest of 3 percent in 30 clumps on pine forest */
create_terrain SNOW_FOREST {
  base_terrain PINE_FOREST
  land_percent 3
  number_of_clumps 30
  set_scale_by_groups
}
```

---

### 109

> **They ask:** We build a map script together, part by part. The wish: something with 5 relics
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
> Near resources: berries, gold, stone, boars and deer
> Far resources: 5 relics, more on larger maps; 2 relics, more with more players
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, more on larger maps; 2 relics, more with more players
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics, more on larger maps */
create_object RELIC {
  number_of_objects 5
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

### 110

> **They ask:** We build a map script together, part by part. The wish: A map with 2 relics and grass everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass 3 land of 3 percent for every player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: dirt 3 of 8 percent in 34 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 2 relics, each apart; 4 gold for each player
> Wild things: 19 dorado, more on larger maps; 19 tuna, more on larger maps; 19 snapper, more on larger maps; 7 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map AP_Agricultural(MR):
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
> From the map GigaRandom(Standard):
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass everywhere; one grass 3 land of 3 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass everywhere */
base_terrain GRASS

/* one grass 3 land of 3 percent for every player */
create_player_lands {
  terrain_type GRASS3
  land_percent 3
  base_size 12
  border_fuzziness 20
  clumping_factor 10
}
```

---

### 111

> **They ask:** We build a map script together, part by part. The wish: I would like 4 hawks and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: water of 1 percent in 18 clumps on palm desert
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 6 berries for each player on desert, 10 to 55 tiles from the town; 5 stone for each player on desert, 14 to 18 tiles from the town; 4 groups of 3 sheep for each player on desert, 10 to 50 tiles from the town; 8 deer for each player on desert, 11 to 16 tiles from the town; 3 javelinas for each player on desert, 13 to 30 tiles from the town; 1 boar for each player on desert, 14 to 18 tiles from the town
> Far resources: 5 relics, 4 gold for each player on desert, 5 gold in each of 6 groups on desert, 6 groups of 4 stone on desert
> Wild things: 4 hawks; 200 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS, DIRT, DESERT, FOREST, PALM_DESERT, WATER.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, 4 gold for each player on desert, 5 gold in each of 6 groups on desert, 6 groups of 4 stone on desert
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}

/* 4 gold for each player on desert */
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
  terrain_to_place_on DESERT
}

/* 5 gold in each of 6 groups on desert */
create_object GOLD {
  number_of_groups 6
  number_of_objects 5
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
  terrain_to_place_on DESERT
}

/* 6 groups of 4 stone on desert */
create_object STONE {
  number_of_groups 6
  number_of_objects 4
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
  terrain_to_place_on DESERT
}
```

---

### 112

> **They ask:** We build a map script together, part by part. The wish: A map with 18 salmon and water everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass 2 land of 35 percent for every player; a grass 2 land of 1 percent as land 20; a grass 2 land of 1 percent as land 23; a grass 2 land of 1 percent as land 21
> Heights: a few gentle hills
> Forests: pine forest of 6 percent in 15 clumps on grass 2
> Ground: med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water, grass 3 of 2 percent in 16 clumps on grass 2, dirt 3 of 1 percent in 24 clumps on grass 2
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 12 to 22 tiles from the town; 2 berries for each player, 8 to 18 tiles from the town; 1 gold mine for each player, 12 to 16 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town
> Far resources: 3 gold in each of 2 groups on land 20, 2 stone on land 23, 5 gold on land 20, 5 gold on land 21, 6 stone on land 23
> Wild things: 18 salmon, more on larger maps; 10 snapper, more on larger maps; 30 shore fish, more on larger maps; 5 marlin 1, each apart, more on larger maps; 5 marlin 2, each apart, more on larger maps; 15 pine trees, more on larger maps, at least 8 tiles from the towns
>
> Already on the map: the ground is WATER, GRASS2, MED_WATER, DEEP_WATER, PINE_FOREST, GRASS3, DIRT3. Lands with numbers: 20, 21, 23.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 18 salmon, more on larger maps; 10 snapper, more on larger maps; 30 shore fish, more on larger maps; 5 marlin 1, each apart, more on larger maps; 5 marlin 2, each apart, more on larger maps; 15 pine trees, more on larger maps, at least 8 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 18 salmon, more on larger maps */
create_object SALMON {
  number_of_objects 18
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

/* 30 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 30
  set_scaling_to_map_size
  min_distance_group_placement 3
  set_gaia_object_only
}

/* 5 marlin 1, each apart, more on larger maps */
create_object MARLIN1 {
  number_of_groups 5
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}

/* 5 marlin 2, each apart, more on larger maps */
create_object MARLIN2 {
  number_of_groups 5
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}

/* 15 pine trees, more on larger maps, at least 8 tiles from the towns */
create_object PINETREE {
  number_of_objects 15
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}
```

---

### 113

> **They ask:** We build a map script together, part by part. The wish: Make me a map with grass everywhere and 2 oak trees for each player, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass 2 land of 23 percent for each player
> Heights: a few gentle hills
> Forests: forest of 10 percent in 14 clumps on grass
> Ground: med water of 70 percent in 10 clumps on water, deep water of 40 percent in 8 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; another 1 boar for each player, 16 to 22 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 25 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 2 oak trees for each player; 3 pine trees for each player; 2 wolves for each player; 2 wolves, each apart, more on larger maps; 12 oak trees on grass 2, more on larger maps; 18 pine trees, more on larger maps
>
> Already on the map: the ground is GRASS, DESERT, GRASS2, WATER.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: forest of 10 percent in 14 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* forest of 10 percent in 14 clumps on grass */
create_terrain FOREST {
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 10
  number_of_clumps 14
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 114

> **They ask:** We build a map script together, part by part. The wish: Make me a map with leaves everywhere and 10 hills of up to 3 steps on leaves, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: leaves everywhere; one leaves land of 25 percent for every player
> Heights: 10 hills of up to 3 steps on leaves, more on larger maps
> Forests: pine forest of 5 percent in 40 clumps on leaves
> Ground: water of 3 percent in 5 clumps on leaves, grass 3 of 8 percent in 35 clumps on leaves, dirt 2 of 3 percent in 35 clumps on leaves
> Roads and fords: all players can reach each other
> Town: the usual villagers; one Town Center; 4 sheep for each player, 7 to 9 tiles from the town
> Near resources: 7 deer in each of 2 groups for each player, 2 sheep in each of 2 groups for each player, 5 berries for each player, 7 gold for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 2 groups of 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 1 hunting wolf for each player, 7 to 9 tiles from the town; 6 oak trees for each player, 3 to 9 tiles from the town; 7 hawks, more on larger maps; 7 oak trees in each of 70 groups on leaves, more on larger maps, at least 12 tiles from the towns; 21 shore fish, more on larger maps; 12 salmon, more on larger maps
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
> From the map ZN@Docklands:
> ```rms
> <ELEVATION_GENERATION>
> /* required for land base elevation to work */
>
>
> /* =================================================================================================== */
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

### 115

> **They ask:** We build a map script together, part by part. The wish: I would like 6 relics and 4 macaw.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for every player
> Heights: a few gentle hills
> Forests: pine forest of 1 percent in 3 clumps on grass 2
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; another 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town
> Far resources: 6 relics, each apart; 4 gold for each player; 3 gold in each of 3 groups; 2 groups of 4 stone
> Wild things: 4 macaw; 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map ES@Graveyards_v2:
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
> terrain_type		GRASS2
> land_percent		100
> base_size		15
> }
>
> create_land
> {
> terrain_type		WATER
> land_percent		1
> }
>
> create_land
> {
> terrain_type		WATER
> land_percent		1
> }
>
> create_land
> {
> terrain_type		WATER
> land_percent		1
> }
>
> create_land
> {
> terrain_type		WATER
> land_percent		1
> }
> ```
> From the map GigaRandom(Standard):
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 25
>   right_border 0
>   left_border 0
>   top_border 0
>   bottom_border 0
>   base_size 12
>   border_fuzziness 15
>   clumping_factor 15
> }
>
> /* WATER AT EDGE */
> start_random
>   percent_chance 50
>     create_land
>     {
>       terrain_type WATER
>       land_percent 10
>       right_border 55
>       top_border 55
>       base_size 5
>       border_fuzziness 15
>       clumping_factor 3
>     }
>
>     create_land
>     {
>       terrain_type WATER
>       land_percent 10
>       left_border 55
>       bottom_border 55
>       base_size 5
>       border_fuzziness 15
>       clumping_factor 3
>     }
>   percent_chance 50
>     create_land
>     {
>       terrain_type WATER
>       land_percent 10
>       left_border 55
>       top_border 55
>       base_size 5
>       border_fuzziness 15
>       clumping_factor 3
>     }
>
>     create_land
>     {
>       terrain_type WATER
>       land_percent 10
>       right_border 55
>       bottom_border 55
>       base_size 5
>       border_fuzziness 15
>       clumping_factor 3
>     }
> end_random
>
> /* WATER IN MIDDLE */
>     create_land
>     {
>       terrain_type WATER
>       land_percent 22
>       right_border 20
>       left_border 20
>       top_border 20
>       bottom_border 20
>       base_size 10
>       border_fuzziness 15
>       clumping_factor 5
>     }
>
> /* ****************************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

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
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  border_fuzziness 1
  other_zone_avoidance_distance 30
}
```

---

### 116

> **They ask:** We build a map script together, part by part. The wish: I would like water everywhere and 4 gold for each player.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; a grass 2 land of 30 percent as land 190
> Heights: a few gentle hills
> Forests: jungle of 10 percent in 9 clumps on grass, jungle of 2 percent in 3 clumps on grass 2
> Ground: med water of 30 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins the members of each team; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 4 gold for each player; 3 stone on land 190 on grass 2, more on larger maps; 3 gold in each of 2 groups on land 190 on grass 2, more on larger maps; 5 relics
> Wild things: 5 jungle trees, each apart on land 190 on grass 2, more on larger maps; 2 wolves for each player, 30 to 40 tiles from the town; 3 jungle trees for each player, 4 to 6 tiles from the town; 20 jungle trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, GRASS2, JUNGLE, MED_WATER, DEEP_WATER, GRASS3, DIRT3. Lands with numbers: 190.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player; 3 stone on land 190 on grass 2, more on larger maps; 3 gold in each of 2 groups on land 190 on grass 2, more on larger maps; 5 relics
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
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

/* 3 stone on land 190 on grass 2, more on larger maps */
create_object STONE {
  terrain_to_place_on GRASS2
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement 18
  max_distance_to_other_zones 7
  place_on_specific_land_id 190
}

/* 3 gold in each of 2 groups on land 190 on grass 2, more on larger maps */
create_object GOLD {
  terrain_to_place_on GRASS2
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement 18
  max_distance_to_other_zones 7
  place_on_specific_land_id 190
}

/* 5 relics */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
```

---

### 117

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 6 macaw and 5 relics, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 30 hills of up to 7 steps on dirt, more on larger maps
> Forests: palm desert of 8 percent in 30 clumps on dirt, palm desert of 4 percent in 20 clumps on desert
> Ground: shallow of 6 percent in 8 clumps on desert, med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water, grass 3 of 1 percent in 24 clumps on grass
> Roads and fords: a way that joins all players; on it water becomes grass 2, beach becomes grass 2
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 6 berries for each player, 1 boar for each player, another 1 boar for each player, 4 stone for each player, 5 gold for each player, 2 groups of 2 sheep for each player
> Far resources: 5 relics, 100 groups of 4 gold, 100 groups of 3 stone
> Wild things: 6 macaw; 2 pine trees for each player; 3 pine trees for each player; 18 pine trees, more on larger maps; 2 wolves for each player; 2 wolves, each apart, more on larger maps
>
> Already on the map: the ground is SHALLOW, DIRT, DESERT, PALM_DESERT, WATER, GRASS2, MED_WATER, DEEP_WATER, PINE_FOREST, GRASS3, DIRT3. Lands with numbers: 20, 21, 23.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object RELIC {
> 	number_of_objects 2
> 	min_distance_group_placement 1
> 	temp_min_distance_group_placement 30
> 	terrain_to_place_on ICE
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, 100 groups of 4 gold, 100 groups of 3 stone
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}

/* 100 groups of 4 gold */
create_object GOLD {
  number_of_groups 100
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 40
}

/* 100 groups of 3 stone */
create_object STONE {
  number_of_groups 100
  number_of_objects 3
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 40
}
```

---

### 118

> **They ask:** We build a map script together, part by part. The wish: something with 100 palm trees on grass and jungle of 12 percent in 20 clumps on grass 2
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 15 hills of up to 4 steps, more on larger maps
> Forests: jungle of 12 percent in 20 clumps on grass 2, forest of 5 percent in 8 clumps on grass 3
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: 5 relics
> Wild things: 100 palm trees on grass; 4 hawks, more on larger maps; 190 dorado, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is DIRT, WATER, GRASS, GRASS2, GRASS3, JUNGLE, FOREST.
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
> From the map GigaRandom(Standard):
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 15 hills of up to 4 steps, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 15 hills of up to 4 steps, more on larger maps */
create_elevation 4 {
  base_terrain DIRT
  number_of_clumps 15
  number_of_tiles 3000
  set_scale_by_groups
  set_scale_by_size
}
```

---

[Next page](part_v3_09.md)
