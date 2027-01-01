# More parts of real maps, page 11 of 11

### 152

> **They ask:** We build a map script together, part by part. The wish: something with 4 gold for each player and 13 dorado
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass 3 land of 5 percent for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all players; on it pine forest becomes grass
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 4 gold for each player, 25 to 35 tiles from the town
> Wild things: 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS, GRASS3, DIRT3, PINE_FOREST, DIRT.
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
> From the map SY_Hippo's_Belly:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
>   replace_terrain WATER GRASS2
>   replace_terrain BEACH GRASS2
>   terrain_cost WATER 40
>   terrain_cost FOREST 1
>   terrain_cost PINE_FOREST 1
>   terrain_cost SHALLOW 1
>   terrain_cost GRASS 3
>   terrain_cost GRASS2 1
>   terrain_cost GRASS3 3
>   terrain_cost BEACH 40
>   terrain_size WATER 15 0
>   terrain_size BEACH 7 0
>   terrain_size GRASS 0 0
>   terrain_size GRASS2 0 0
>   terrain_size GRASS3 0 0
>   terrain_size FOREST 0 0
>   terrain_size PINE_FOREST 0 0
> }
>
> /* End of Engine. */
>
> /* End */
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all players; on it pine forest becomes grass
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all players; on it pine forest becomes grass */
create_connect_all_players_land {
  replace_terrain PINE_FOREST GRASS
  terrain_cost PINE_FOREST 2
  terrain_size PINE_FOREST 7 1
}
```

---

### 153

> **They ask:** We build a map script together, part by part. The wish: something with water everywhere and 2 groups of 4 gold on land 20
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one dirt land of 65 percent for each player; a dirt land of 1 percent as land 20; a desert land of 1 percent as land 25; a grass land of 1 percent as land 25
> Heights: 14 hills of up to 7 steps, more on larger maps
> Forests: palm desert of 9 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on grass
> Ground: med water of 15 percent in 20 clumps on water, deep water of 5 percent in 10 clumps on med water, desert of 8 percent in 8 clumps on dirt, dirt 3 of 2 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: 2 groups of 4 gold on land 20
> Wild things: 30 palm trees, more on larger maps; 25 salmon, more on larger maps; 30 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, DIRT, DESERT, GRASS, MED_WATER, DEEP_WATER. Lands with numbers: 20, 25.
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
> 	base_terrain DIRT3
> 	land_percent 4
> 	number_of_clumps 8
> 	set_scale_by_groups
> 	set_avoid_player_start_areas 15
> 	spacing_to_other_terrain_types 5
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: palm desert of 9 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* palm desert of 9 percent in 10 clumps on dirt */
create_terrain PALM_DESERT {
  base_terrain DIRT
  spacing_to_other_terrain_types 5
  land_percent 9
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* forest of 1 percent in 3 clumps on grass */
create_terrain FOREST {
  base_terrain GRASS
  spacing_to_other_terrain_types 3
  land_percent 1
  number_of_clumps 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 154

> **They ask:** We build a map script together, part by part. The wish: Make me a map with palm desert of 12 percent in 35 clumps on dirt and 5 gold in each of 5 groups, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: palm desert of 12 percent in 35 clumps on dirt
> Ground: dirt 3 of 3 percent in 8 clumps on dirt, desert of 1 percent in 12 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 5 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 12 to 22 tiles from the town; 6 gold in each of 2 groups for each player, 12 to 18 tiles from the town; 2 groups of 4 stone for each player, 12 to 18 tiles from the town; 6 berries for each player, 8 to 18 tiles from the town
> Far resources: 5 gold in each of 5 groups; 4 groups of 5 stone; 5 relics, each apart
> Wild things: 2 oak trees for each player; 3 oak trees for each player; 19 dorado, more on larger maps; 1 tuna; 1 snapper; 6 marlin 2, more on larger maps
>
> Already on the map: the ground is BEACH, DIRT, WATER, PALM_DESERT.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: dirt 3 of 3 percent in 8 clumps on dirt, desert of 1 percent in 12 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* dirt 3 of 3 percent in 8 clumps on dirt */
create_terrain DIRT3 {
  base_terrain DIRT
  number_of_clumps 8
  spacing_to_other_terrain_types 0
  land_percent 3
  set_scale_by_size
}

/* desert of 1 percent in 12 clumps on dirt */
create_terrain DESERT {
  base_terrain DIRT
  number_of_clumps 12
  spacing_to_other_terrain_types 1
  land_percent 1
  set_scale_by_size
}
```

---

### 155

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 4 gold for each player and 5 jungle trees, please.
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
> Already on the map: the ground is WATER, GRASS, GRASS2, JUNGLE. Lands with numbers: 190.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map WiC_Yucatan_v2(MR):
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
>   replace_terrain GRASS         GRASS
>   replace_terrain GRASS2        GRASS2
>   replace_terrain GRASS3        GRASS3
>   replace_terrain FOREST        GRASS3
>   replace_terrain JUNGLE        GRASS3
>
>   terrain_cost    FOREST        2
>   terrain_cost    JUNGLE        2
>   terrain_cost    GRASS         1
>   terrain_cost    GRASS2        1
>   terrain_cost    GRASS3        1
>   terrain_size    FOREST        2       1
>   terrain_size    JUNGLE        2       1
>   terrain_size    GRASS         1       0
>   terrain_size    GRASS2        1       0
>   terrain_size    GRASS3        1       0
> }
>
> create_connect_teams_lands
> {
>   replace_terrain GRASS         GRASS
>   replace_terrain GRASS2        GRASS2
>   replace_terrain GRASS3        GRASS3
>   replace_terrain WATER         SHALLOW
>   replace_terrain MED_WATER     SHALLOW
>   replace_terrain DEEP_WATER    SHALLOW
>   replace_terrain FOREST        GRASS
>   replace_terrain JUNGLE        GRASS3
>   terrain_cost    WATER         7
>   terrain_cost    MED_WATER     7
>   terrain_cost    DEEP_WATER    7
>   terrain_cost    FOREST        4
>   terrain_cost    JUNGLE        4
>   terrain_cost    GRASS         2
>   terrain_cost    BEACH         4
>   terrain_size    WATER         2       1
>   terrain_size    MED_WATER     2       1
>   terrain_size    DEEP_WATER    2       1
>   terrain_size    GRASS         1       0
>   terrain_size    GRASS2        1       0
>   terrain_size    GRASS3        1       0
>   terrain_size    FOREST        2       1
>   terrain_size    JUNGLE        2       1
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
  terrain_size WATER 6 1
  terrain_size MED_WATER 6 1
  terrain_size DEEP_WATER 6 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

---

### 156

> **They ask:** We build a map script together, part by part. The wish: Make me a map with bamboo of 10 percent in 24 clumps on grass and grass everywhere, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass land of 1 percent for every player
> Heights: 24 hills of up to 2 steps, more on larger maps
> Forests: bamboo of 10 percent in 24 clumps on grass, jungle of 1 percent in 10 clumps on grass 2
> Ground: water of 1 percent in 24 clumps on beach, dirt of 10 percent in 24 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 7 gold for each player, 5 stone for each player, 2 sheep in each of 2 groups for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 20 bamboo trees, more on larger maps, at least 20 tiles from the towns; 100 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS, WATER, BEACH, GRASS2, BAMBOO, JUNGLE, DIRT.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 20 bamboo trees, more on larger maps, at least 20 tiles from the towns; 100 shore fish, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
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

/* 20 bamboo trees, more on larger maps, at least 20 tiles from the towns */
create_object BAMBOO_TREE {
  number_of_objects 20
  temp_min_distance_group_placement 5
  min_distance_to_players 20
  set_scaling_to_map_size
}

/* 100 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 100
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 3
}
```

---

[Back to the list](README.md)
