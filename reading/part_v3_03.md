# More parts of real maps, page 3 of 11

### 30

> **They ask:** We build a map script together, part by part. The wish: I would like 2 relics and grass 3 everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass 3 everywhere; a water land of 24 percent; a water land of 16 percent; a water land of 10 percent; a water land of 14 percent
> Heights: 10 hills of up to 7 steps on grass 3, more on larger maps
> Forests: jungle of 9 percent in 17 clumps on grass 3, jungle of 5 percent in 7 clumps on grass 3
> Ground: med water of 3 percent in 3 clumps on water, deep water of 2 percent in 6 clumps on med water, dirt of 6 percent in 10 clumps on grass 3, shallow of 2 percent in 1 clump on grass 3
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 turkeys for each player, 7 berries for each player, 4 gold for each player, 3 gold for each player, 4 stone for each player, 7 deer for each player
> Far resources: 2 relics, 3 gold
> Wild things: 1 jaguar for each player, 24 to 40 tiles from the town; 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town; 15 snapper, more on larger maps; 30 shore fish, more on larger maps; 6 macaw, more on larger maps
>
> Already on the map: the ground is GRASS3, WATER, MED_WATER, DEEP_WATER, JUNGLE, DIRT, SHALLOW.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 2 relics, 3 gold
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 relics */
create_object RELIC {
  number_of_objects 2
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}

/* 3 gold */
create_object GOLD {
  number_of_groups 1
  number_of_objects 3
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 14
}
```

---

### 31

> **They ask:** We build a map script together, part by part. The wish: something with 4 gold for each player and forest of 14 percent in 25 clumps on grass 2
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: forest of 14 percent in 25 clumps on grass 2
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 2 to 4 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 4 gold for each player
> Wild things: 10 dorado, more on larger maps; 10 tuna, more on larger maps; 10 snapper, more on larger maps; 4 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS2, FOREST, MED_WATER.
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
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all players; on it water becomes shallow, med water becomes shallow
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all players; on it water becomes shallow, med water becomes shallow */
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  terrain_cost WATER 1
  terrain_cost MED_WATER 1
  terrain_size WATER 3 1
  terrain_size MED_WATER 3 1
  terrain_cost GRASS 2
  terrain_cost FOREST 7
  terrain_cost BEACH 4
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
}
```

---

### 32

> **They ask:** We build a map script together, part by part. The wish: A map with 10 relics and forest of 10 percent in 16 clumps on grass.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: forest of 10 percent in 16 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 groups of 2 sheep for each player, 14 to 24 tiles from the town; 4 deer for each player, 18 to 21 tiles from the town; 1 boar for each player, 16 to 21 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 11 to 12 tiles from the town; 4 gold for each player, 13 to 16 tiles from the town
> Far resources: 10 relics, each apart on snow
> Wild things: 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 40 shore fish, more on larger maps; 25 dorado on med water, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, GRASS3, SNOW, MED_WATER, FOREST.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 40 shore fish, more on larger maps; 25 dorado on med water, more on larger maps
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

/* 40 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 40
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 3
  min_distance_group_placement 3
}

/* 25 dorado on med water, more on larger maps */
create_object DORADO {
  number_of_objects 25
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 5
  min_distance_group_placement 3
  terrain_to_place_on MED_WATER
}
```

---

### 33

> **They ask:** We build a map script together, part by part. The wish: A map with 1 transport ship for each player on beach and forest of 9 percent in 12 clumps on grass.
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
> Near resources: 4 deer for each player, 8 to 12 tiles from the town; 3 gold for each player; 2 stone for each player
> Far resources: 5 relics, at least 30 tiles from the towns
> Wild things: 1 transport ship for each player on beach; 4 groups of 8 forest trees for each player on grass 2; 30 pine trees, more on larger maps; 6 hawks, more on larger maps
>
> Already on the map: the ground is WATER, GRASS2, GRASS3, MED_WATER, GRASS, FOREST.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 1 transport ship for each player on beach; 4 groups of 8 forest trees for each player on grass 2; 30 pine trees, more on larger maps; 6 hawks, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 transport ship for each player on beach */
create_object TRANSPORT_SHIP {
  number_of_objects 1
  set_place_for_every_player
  terrain_to_place_on BEACH
  max_distance_to_players 10
}

/* 4 groups of 8 forest trees for each player on grass 2 */
create_object FOREST_TREE {
  number_of_objects 8
  number_of_groups 4
  group_placement_radius 3
  terrain_to_place_on GRASS2
  set_tight_grouping
  min_distance_group_placement 3
  set_gaia_object_only
  max_distance_to_players 12
  set_place_for_every_player
  max_distance_to_other_zones 2
}

/* 30 pine trees, more on larger maps */
create_object PINETREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 20
}

/* 6 hawks, more on larger maps */
create_object HAWK {
  number_of_objects 6
  set_scaling_to_map_size
}
```

---

### 34

> **They ask:** We build a map script together, part by part. The wish: Make me a map with palm desert of 5 percent in 250 clumps on desert and 5 relics, please.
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
> Already on the map: the ground is GRASS, SHALLOW, GRASS2, DESERT, DIRT.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: palm desert of 5 percent in 250 clumps on desert
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* palm desert of 5 percent in 250 clumps on desert */
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percent 5
  number_of_clumps 250
  set_scale_by_groups
}
```

---

### 35

> **They ask:** We build a map script together, part by part. The wish: Make me a map with jungle of 12 percent in 30 clumps on grass 2 and 16 dorado, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: jungle of 12 percent in 30 clumps on grass 2
> Ground: water of 1 percent in 4 clumps on jungle, med water of 1 percent in 4 clumps on water
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 10 relics, each apart on shallow; 4 gold for each player
> Wild things: 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS2, GRASS, JUNGLE, DIRT3.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: water of 1 percent in 4 clumps on jungle, med water of 1 percent in 4 clumps on water
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* water of 1 percent in 4 clumps on jungle */
create_terrain WATER {
  base_terrain JUNGLE
  spacing_to_other_terrain_types 1
  land_percent 1
  number_of_clumps 4
  set_avoid_player_start_areas
  set_flat_terrain_only
}

/* med water of 1 percent in 4 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  spacing_to_other_terrain_types 2
  land_percent 1
  number_of_clumps 4
  set_avoid_player_start_areas
  set_flat_terrain_only
}
```

---

### 36

> **They ask:** We build a map script together, part by part. The wish: Make me a map with pine forest of 10 percent in 12 clumps on grass and 22 dorado, please.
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
> Already on the map: the ground is GRASS, WATER, PINE_FOREST, FOREST.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: leaves of 5 percent in 34 clumps on grass, leaves of 4 percent in 30 clumps on grass, grass 3 of 6 percent in 14 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* leaves of 5 percent in 34 clumps on grass */
create_terrain LEAVES {
  base_terrain GRASS
  set_avoid_player_start_areas
  land_percent 5
  number_of_clumps 34
  set_scale_by_groups
}

/* leaves of 4 percent in 30 clumps on grass */
create_terrain LEAVES {
  base_terrain GRASS
  number_of_clumps 30
  spacing_to_other_terrain_types 0
  land_percent 4
  set_scale_by_size
}

/* grass 3 of 6 percent in 14 clumps on grass */
create_terrain GRASS3 {
  base_terrain GRASS
  number_of_clumps 14
  spacing_to_other_terrain_types 0
  land_percent 6
  set_scale_by_size
}
```

---

### 37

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
> Already on the map: the ground is ICE, SNOW, SNOW_FOREST, MED_WATER, WATER.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 3 forest trees for each player, 4 to 6 tiles from the town; 2 forest trees for each player, 8 to 10 tiles from the town; 2 wolves for each player, 30 to 40 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 3 forest trees for each player, 4 to 6 tiles from the town */
create_object FOREST_TREE {
  number_of_objects 3
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  set_gaia_object_only
}

/* 2 forest trees for each player, 8 to 10 tiles from the town */
create_object FOREST_TREE {
  number_of_objects 2
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 10
  set_gaia_object_only
}

/* 2 wolves for each player, 30 to 40 tiles from the town */
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 30
  max_distance_to_players 40
}
```

---

### 38

> **They ask:** We build a map script together, part by part. The wish: I would like 35 shore fish and forest of 7 percent in 15 clumps on grass.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 34 percent for each player; a grass land of 1 percent as land 20; a grass land of 1 percent as land 21
> Heights: a few gentle hills
> Forests: forest of 7 percent in 15 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
> Near resources: 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold on land 20; 4 stone on land 20; 4 gold on land 21; 4 stone on land 21
> Wild things: 35 shore fish, more on larger maps; 36 tuna on med water, more on larger maps; 16 marlin 1 on med water, more on larger maps; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town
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
> base_terrain FOREST /*The entire map is covered in forest*/
>
>
> create_player_lands  /*Each call to this creates a new base for each player (so do it only once) The bases are completely grass2*/
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 9
>   clumping_factor 15
>   other_zone_avoidance_distance 20
> }
>
> create_land /*The entire land is now made into grass2 but will be 2 tiles from bases, creating a layer of 2-tile thick forest*/
> {
>   terrain_type GRASS2
>   land_percent 100
>   other_zone_avoidance_distance 2
>   land_id 230
> }
>
> create_land /*Creates a forest in the middle of the map*/
> {
>   terrain_type FOREST
>   land_percent 100
>   right_border 45
>   left_border 45
>   top_border 45
>   bottom_border 45
>   border_fuzziness 5
>   other_zone_avoidance_distance 0
>   clumping_factor 20
> }
>
> create_land /*Creates water in the middle of the map*/
> {
>   terrain_type WATER
>   land_percent 100
>   right_border 48
>   left_border 48
>   top_border 48
>   bottom_border 48
>   border_fuzziness 10
>   other_zone_avoidance_distance 0
>   clumping_factor 20
>   land_id 120
> }
>
> /* ****************************************************** */
> ```
> From the map GigaRandom(Standard):
> ```rms
> <LAND_GENERATION>
>
> base_terrain LEAVES
>
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 40
>   border_fuzziness 15
> clumping_factor 12
> base_size 12
> bottom_border 15
> top_border 15
> left_border 15
> right_border 15
> }
>
> create_land
> {
>   terrain_type FOREST
>   land_percent 100
>   border_fuzziness 100
> bottom_border 20
> top_border 20
> left_border 20
> right_border 20
> }
>
> create_land
> {
>   terrain_type FOREST
>   land_percent 100
>   border_fuzziness 100
> bottom_border 20
> top_border 20
> left_border 20
> right_border 20
> }
>
> create_land
> {
>   terrain_type FOREST
>   land_percent 100
>   border_fuzziness 100
> bottom_border 20
> top_border 20
> left_border 20
> right_border 20
> }
>
> create_land
> {
>   terrain_type FOREST
>   land_percent 100
>   border_fuzziness 100
> bottom_border 20
> top_border 20
> left_border 20
> right_border 20
> }
>
> /* *********************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one grass land of 34 percent for each player; a grass land of 1 percent as land 20; a grass land of 1 percent as land 21
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one grass land of 34 percent for each player */
create_player_lands {
  terrain_type GRASS
  land_percent 34
  base_size 12
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  clumping_factor 12
  other_zone_avoidance_distance 9
}

/* a grass land of 1 percent as land 20 */
create_land {
  terrain_type GRASS
  land_percent 1
  left_border 15
  right_border 15
  bottom_border 15
  top_border 15
  other_zone_avoidance_distance 8
  clumping_factor 10
  land_id 20
  zone 20
}

/* a grass land of 1 percent as land 21 */
create_land {
  terrain_type GRASS
  land_percent 1
  left_border 15
  right_border 15
  bottom_border 15
  top_border 15
  other_zone_avoidance_distance 8
  clumping_factor 10
  land_id 21
  zone 21
}
```

---

### 39

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 3 pine trees for each player and pine forest of 8 percent in 10 clumps, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 20 percent for each player; a grass land of 40 percent as land 10; a grass land of 3 percent as land 11
> Heights: a few gentle hills
> Forests: pine forest of 8 percent in 10 clumps
> Ground: med water of 20 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 25 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 5 stone for each player, 6 berries for each player, 2 groups of 2 sheep for each player, 4 deer for each player, 2 boars for each player
> Far resources: 5 gold on land 10, more on larger maps; 2 groups of 3 gold on land 10, more on larger maps; 4 stone on land 10, more on larger maps; 3 gold on land 11; 5 relics
> Wild things: 3 pine trees for each player, 4 to 6 tiles from the town; 20 pine trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps; 16 marlin 1, each apart on deep water, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, PINE_FOREST. Lands with numbers: 10, 11.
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
> From the map SYNC_Microphone:
> ```rms
> <CONNECTION_GENERATION>
>
> create_connect_all_lands
> {
> replace_terrain WATER SHALLOW
> replace_terrain MED_WATER SHALLOW
> replace_terrain DEEP_WATER SHALLOW
> terrain_cost WATER 7
> terrain_cost MED_WATER 9
> terrain_cost DEEP_WATER 15
> terrain_cost FOREST 7
> terrain_cost PINE_FOREST 7
> terrain_cost BEACH 7
> terrain_size WATER 5 0
> terrain_size MED_WATER 5 0
> terrain_size DEEP_WATER 5 0
> terrain_size FOREST 0 0
> terrain_size PINE_FOREST 0 0
> }
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow */
create_connect_all_lands {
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

### 40

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 10 hills of up to 3 steps on leaves and 1 hunting wolf for each player, please.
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
> Already on the map: the ground is LEAVES.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: water of 3 percent in 5 clumps on leaves, grass 3 of 8 percent in 35 clumps on leaves, dirt 2 of 3 percent in 35 clumps on leaves
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* water of 3 percent in 5 clumps on leaves */
create_terrain WATER {
  base_terrain LEAVES
  number_of_clumps 5
  land_percent 3
  height_limits 0 0
  set_flat_terrain_only
  set_avoid_player_start_areas
  set_scale_by_groups
  spacing_to_other_terrain_types 1
}

/* grass 3 of 8 percent in 35 clumps on leaves */
create_terrain GRASS3 {
  base_terrain LEAVES
  number_of_clumps 35
  land_percent 8
  clumping_factor 6
}

/* dirt 2 of 3 percent in 35 clumps on leaves */
create_terrain DIRT2 {
  base_terrain LEAVES
  number_of_clumps 35
  land_percent 3
}
```

---

### 41

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 16 dorado and 3 relics, please.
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
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 3 relics, each apart, at least 25 tiles from the towns
> Wild things: 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 2 hawks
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 3 relics, each apart, at least 25 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 3 relics, each apart, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 1
  number_of_groups 3
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
```

---

### 42

> **They ask:** We build a map script together, part by part. The wish: I would like 2 groups of 4 gold on land 20 and 14 hills of up to 7 steps.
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
> Already on the map: the ground is WATER, DIRT, DESERT, GRASS, MED_WATER, DEEP_WATER, PALM_DESERT, FOREST, DIRT3, GRASS3. Lands with numbers: 20, 25.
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
> create_object WOLF {
> 	number_of_objects 3
> 	number_of_groups 1
> 	set_loose_grouping
> 	set_gaia_object_only
> 	place_on_specific_land_id 11
> 	max_distance_to_players 4
> 	set_circular_placement
> 	terrain_to_place_on DLC_CRACKED
> }
> ```
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 30 palm trees, more on larger maps; 25 salmon, more on larger maps; 30 shore fish, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 30 palm trees, more on larger maps */
create_object PALMTREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}

/* 25 salmon, more on larger maps */
create_object SALMON {
  number_of_objects 25
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 2
}

/* 30 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 30
  set_scaling_to_map_size
  set_gaia_object_only
}
```

---

### 43

> **They ask:** We build a map script together, part by part. The wish: I would like pine forest of 18 percent in 13 clumps on dirt and 4 gold for each player.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: pine forest of 18 percent in 13 clumps on dirt
> Ground: dirt 3 of 6 percent in 24 clumps on dirt, grass 3 of 6 percent in 8 clumps, dirt 3 of 2 percent in 24 clumps, grass of 2 percent in 30 clumps
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 20 pine trees on dirt, more on larger maps; 2 wolves for each player; 3 pine trees for each player; 20 pine trees on grass, more on larger maps; 6 hawks, more on larger maps; 25 shore fish, more on larger maps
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: pine forest of 18 percent in 13 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* pine forest of 18 percent in 13 clumps on dirt */
create_terrain PINE_FOREST {
  base_terrain DIRT
  land_percent 18
  number_of_clumps 13
  clumping_factor 25
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 44

> **They ask:** We build a map script together, part by part. The wish: Make me a map with water everywhere and 14 hills of up to 7 steps, please.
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
> From the map ZN@Meteor:
> ```rms
> <LAND_GENERATION>
>
> base_terrain DESERT
>
> create_player_lands {
> 	terrain_type DESERT
> 	number_of_tiles 0
> 	base_size 14
> 	base_elevation 7
> 	circle_radius 38 0
> 	zone 1
> }
>
> /* center */
> create_land {
> 	terrain_type DIRT
> 	land_percent 100
> 	base_size 1
> 	top_border 40
> 	right_border 40
> 	left_border 40
> 	bottom_border 40
> 	border_fuzziness 100
> 	land_position 50 50
> 	land_id 2
> }
>
> /* =================================================================================================== */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one dirt land of 65 percent for each player; a dirt land of 1 percent as land 20; a desert land of 1 percent as land 25; a grass land of 1 percent as land 25
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one dirt land of 65 percent for each player */
create_player_lands {
  terrain_type DIRT
  land_percent 65
  base_size 11
  right_border 8
  top_border 8
  border_fuzziness 7
  other_zone_avoidance_distance 5
  clumping_factor 15
}

/* a dirt land of 1 percent as land 20 */
create_land {
  terrain_type DIRT
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 20
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
}

/* a desert land of 1 percent as land 25 */
create_land {
  terrain_type DESERT
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 25
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
}

/* a grass land of 1 percent as land 25 */
create_land {
  terrain_type GRASS
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 25
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
}
```

---

[Next page](part_v3_04.md)
