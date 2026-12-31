# The giant workshop: one layout's part of a real map pack, page 2 of 7

### 14

> **They ask:** We build a map script together, part by part. The wish: All the water you have, in one file.
> This layout is Seahaven: grass everywhere; one grass land of 25 percent for each player; a water land of 4 percent; another a water land of 4 percent; another a water land of 4 percent
>
> The plan:
> Theme: Seahaven
> Players: in a circle
> Lands: grass everywhere; one grass land of 25 percent for each player; a water land of 4 percent; another a water land of 4 percent; another a water land of 4 percent
> Heights: 15 hills of up to 7 steps on water, more on larger maps
> Forests: jungle of 10 percent in 30 clumps on grass
> Ground: dirt 2 of 3 percent in 27 clumps on grass, dirt 2 of 3 percent in 25 clumps on grass
> Roads and fords: a way that joins all lands; on it leaves becomes water, pine forest becomes water
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 relics, each apart, at least 25 tiles from the towns
> Wild things: 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town; 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 2, more on larger maps
>
> Already on the map: the ground is GRASS, WATER, JUNGLE. Lands with numbers: 3.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: dirt 2 of 3 percent in 27 clumps on grass, dirt 2 of 3 percent in 25 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* dirt 2 of 3 percent in 27 clumps on grass */
create_terrain DIRT2 {
  base_terrain GRASS
  spacing_to_other_terrain_types 0
  land_percent 3
  number_of_clumps 27
  set_avoid_player_start_areas
}

/* dirt 2 of 3 percent in 25 clumps on grass */
create_terrain DIRT2 {
  base_terrain GRASS
  spacing_to_other_terrain_types 0
  land_percent 3
  number_of_clumps 25
  set_avoid_player_start_areas
}
```

---

### 15

> **They ask:** We build a map script together, part by part. The wish: One map file for our tournament, with two dozen different lands in it.
> This layout is Team Islands: water everywhere; one grass 2 land of 45 percent for every player
>
> The plan:
> Theme: Team Islands
> Players: in a circle
> Lands: water everywhere; one grass 2 land of 45 percent for every player
> Heights: a few gentle hills
> Forests: pine forest of 8 percent in 8 clumps on grass 2
> Ground: med water of 35 percent in 10 clumps on water, med water of 40 percent in 10 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water
> Roads and fords: a way that joins all lands; on it med water becomes water, water becomes beach
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town
> Near resources: 7 gold for each player, 9 to 16 tiles from the town; 6 stone for each player, 9 to 16 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town; 4 deer for each player, 14 to 25 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 6 macaw; 2 palm trees for each player; 3 palm trees for each player; 12 dorado, more on larger maps; 12 tuna, more on larger maps; 12 snapper, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map SYNC_Team_Islands:
> ```rms
> <LAND_GENERATION>
>
> base_terrain WATER
>
> create_player_lands
> {
> terrain_type GRASS
> land_percent 42
> base_size 14
> left_border 6
> right_border 6
> top_border 6
> bottom_border 6
> set_zone_by_team
> other_zone_avoidance_distance 22
> }
> ```
> From the map GigaRandom(Standard):
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 100
>   base_size 9
>     set_zone_by_team
>    other_zone_avoidance_distance 10
>   border_fuzziness 15
> }
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 100
>   base_size 9
>     set_zone_by_team
>    other_zone_avoidance_distance 10
>   border_fuzziness 15
> }
>
> /* ************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one grass 2 land of 45 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one grass 2 land of 45 percent for every player */
create_player_lands {
  terrain_type GRASS2
  land_percent 45
  base_size 12
  border_fuzziness 15
  left_border 7
  right_border 9
  top_border 9
  bottom_border 7
  set_zone_by_team
  other_zone_avoidance_distance 22
}
```

---

### 16

> **They ask:** We build a map script together, part by part. The wish: One map file for our tournament, with two dozen different lands in it.
> This layout is Scandinavia: water everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for each player; one snow land of 80 percent for each player
>
> The plan:
> Theme: Scandinavia
> Players: in a circle
> Lands: water everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for each player; one snow land of 80 percent for each player
> Heights: a few gentle hills
> Forests: pine forest of 1 percent in 3 clumps on grass 2
> Ground: med water of 10 percent in 10 clumps on water, deep water of 5 percent in 8 clumps on med water, med water of 1 percent in 5 clumps on deep water, water of 10 percent in 5 clumps on med water, ice of 2 percent in 10 clumps on water
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 7 gold for each player
> Far resources: 5 relics, 4 gold for each player, 3 groups of 3 gold, 4 stone in each of 2 groups
> Wild things: 6 hawks; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town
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
> base_terrain GRASS_SNOW
> create_player_lands
> {
>       terrain_type SNOW
>       land_percent 100
> 	base_size 13
> 	border_fuzziness 10
>       clumping_factor 10
> bottom_border 7
> top_border 7
> left_border 7
> right_border 7
> other_zone_avoidance_distance 0
> }
> /* ****************************************************** */
> ```
> From the map GigaRandom(Standard):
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
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for each player; one snow land of 80 percent for each player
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

/* one grass land of 20 percent for each player */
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

/* one snow land of 80 percent for each player */
create_player_lands {
  terrain_type SNOW
  land_percent 80
  base_size 15
  border_fuzziness 5
  left_border 12
  right_border 12
}
```

---

### 17

> **They ask:** We build a map script together, part by part. The wish: As many layouts as you can fit, and please keep every one playable.
> This layout is Caribbean: water everywhere; one desert land of 35 percent for each player; a grass land of 400 tiles
>
> The plan:
> Theme: Caribbean
> Players: in a circle
> Lands: water everywhere; one desert land of 35 percent for each player; a grass land of 400 tiles
> Heights: a few gentle hills
> Forests: palm desert of 7 percent in 14 clumps on desert, jungle of 3 percent in 6 clumps on grass, palm desert of 1 percent in 1 clump on beach
> Ground: med water of 35 percent in 10 clumps on water, deep water of 8 percent in 6 clumps on med water, grass 2 of 1 percent in 3 clumps on beach
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, beach becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 6 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
> Wild things: 6 macaw; 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, DESERT, GRASS, BEACH, PALM_DESERT, MED_WATER, DEEP_WATER, JUNGLE, GRASS2.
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
> From the map WiC_Caribbean_v4:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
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
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, beach becomes shallow
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, beach becomes shallow */
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  replace_terrain BEACH SHALLOW
  terrain_cost WATER 4
  terrain_cost MED_WATER 7
  terrain_cost DEEP_WATER 12
  terrain_cost PALM_DESERT 7
  terrain_cost JUNGLE 7
  terrain_cost BEACH 4
  terrain_size WATER 4 1
  terrain_size MED_WATER 3 1
  terrain_size DEEP_WATER 3 1
  terrain_size BEACH 3 1
  terrain_size GRASS 0 0
  terrain_size DESERT 0 0
  terrain_size PALM_DESERT 0 0
  terrain_size JUNGLE 0 0
}
```

---

### 18

> **They ask:** We build a map script together, part by part. The wish: The two Americas in one map: deserts, jungles, gold, cenotes.
> This layout is Yucatan El Dorado: water everywhere; one grass land of 95 percent for each player
>
> The plan:
> Theme: Yucatan El Dorado
> Players: in a circle
> Lands: water everywhere; one grass land of 95 percent for each player
> Heights: 18 hills of up to 5 steps, more on larger maps
> Forests: jungle of 12 percent in 11 clumps on grass, jungle of 1 percent in 4 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all players; on it water becomes grass, med water becomes grass, beach becomes grass
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 turkeys for each player, 9 to 10 tiles from the town
> Near resources: 2 turkeys in each of 2 groups for each player, 14 to 27 tiles from the town; 2 groups of 2 turkeys for each player, 18 to 30 tiles from the town; 4 deer for each player, 18 to 24 tiles from the town; 1 javelina for each player, 16 to 21 tiles from the town; 6 berries for each player, 12 to 17 tiles from the town; 7 gold for each player, 13 to 16 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 26 to 32 tiles from the town; 4 stone for each player, 22 to 29 tiles from the town; 3 gold in each of 2 groups, more on larger maps, at least 40 tiles from the towns; 3 stone, more on larger maps, at least 40 tiles from the towns
> Wild things: 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town; 25 jungle trees, more on larger maps, at least 20 tiles from the towns; 2 jaguars for each player, 33 to 45 tiles from the town; 2 jaguars, each apart, more on larger maps, at least 40 tiles from the towns
>
> Already on the map: the ground is WATER, GRASS, JUNGLE, SHALLOW.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town; 25 jungle trees, more on larger maps, at least 20 tiles from the towns; 2 jaguars for each player, 33 to 45 tiles from the town; 2 jaguars, each apart, more on larger maps, at least 40 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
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

/* 25 jungle trees, more on larger maps, at least 20 tiles from the towns */
create_object JUNGLETREE {
  number_of_objects 25
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 20
}

/* 2 jaguars for each player, 33 to 45 tiles from the town */
create_object JAGUAR {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 33
  max_distance_to_players 45
  temp_min_distance_group_placement 15
}

/* 2 jaguars, each apart, more on larger maps, at least 40 tiles from the towns */
create_object JAGUAR {
  number_of_groups 2
  number_of_objects 1
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 20
  min_distance_to_players 40
}
```

---

### 19

> **They ask:** We build a map script together, part by part. The wish: Every kind of land in one map, and gold in different places each time.
> This layout is Mediterranean: dirt everywhere; a water land of 80 percent; one dirt land of 25 percent for every player
>
> The plan:
> Theme: Mediterranean
> Players: in a circle
> Lands: dirt everywhere; a water land of 80 percent; one dirt land of 25 percent for every player
> Heights: 14 hills of up to 7 steps on dirt, more on larger maps
> Forests: palm desert of 9 percent in 12 clumps on dirt, forest of 1 percent in 3 clumps on grass
> Ground: med water of 40 percent in 3 clumps on water, deep water of 5 percent in 6 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water, water of 1 percent in 30 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 2 groups of 3 sheep for each player, at least 35 tiles from the towns; 4 deer for each player, 19 to 22 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
> Far resources: 4 gold for each player, 3 gold in each of 3 groups, 4 stone in each of 2 groups, 5 relics
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 30 palm trees, more on larger maps, at least 8 tiles from the towns; 15 dorado, more on larger maps; 10 snapper, more on larger maps; 25 shore fish, more on larger maps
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: dirt everywhere; a water land of 80 percent; one dirt land of 25 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* dirt everywhere */
base_terrain DIRT

/* a water land of 80 percent */
create_land {
  terrain_type WATER
  land_percent 80
  left_border 20
  right_border 20
  top_border 20
  bottom_border 20
  border_fuzziness 10
  other_zone_avoidance_distance 2
  zone 16
}

/* one dirt land of 25 percent for every player */
create_player_lands {
  terrain_type DIRT
  land_percent 25
  base_size 7
  left_border 1
  right_border 1
  top_border 1
  bottom_border 1
  zone 1
  other_zone_avoidance_distance 5
  border_fuzziness 3
}
```

---

### 20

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
> Already on the map: the ground is DESERT, GRASS3, PALM_DESERT, JUNGLE. Lands with numbers: 3.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: water of 150 tiles in 10 clumps on grass 3
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* water of 150 tiles in 10 clumps on grass 3 */
create_terrain WATER {
  base_terrain GRASS3
  number_of_clumps 10
  spacing_to_other_terrain_types 0
  number_of_tiles 150
}
```

---

### 21

> **They ask:** We build a map script together, part by part. The wish: The two Americas in one map: deserts, jungles, gold, cenotes.
> This layout is Gold Rush: grass everywhere; a dirt land of 85 percent; a dirt land of 5 percent as land 22; one grass land of 50 percent for each player
>
> The plan:
> Theme: Gold Rush
> Players: in a circle
> Lands: grass everywhere; a dirt land of 85 percent; a dirt land of 5 percent as land 22; one grass land of 50 percent for each player
> Heights: 14 hills of up to 5 steps, more on larger maps; 14 hills of up to 7 steps, more on larger maps
> Forests: jungle of 12 percent in 10 clumps on grass, jungle of 5 percent in 20 clumps on grass
> Ground: desert of 8 percent in 24 clumps on dirt, grass 3 of 2 percent in 24 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 turkeys for each player, 10 to 12 tiles from the town
> Near resources: 6 berries for each player, 2 groups of 2 turkeys for each player, 4 deer for each player, 1 javelina for each player, another 1 javelina for each player, 4 gold for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 6 groups of 12 gold on land 22 on dirt
> Wild things: 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town; 2 jaguars for each player, 30 to 40 tiles from the town; 4 groups of 4 jaguars on dirt, at least 25 tiles from the towns; 30 jungle trees, more on larger maps, at least 8 tiles from the towns; 14 skeleton on dirt, more on larger maps
>
> Already on the map: the ground is GRASS, DIRT. Lands with numbers: 22.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: jungle of 12 percent in 10 clumps on grass, jungle of 5 percent in 20 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* jungle of 12 percent in 10 clumps on grass */
create_terrain JUNGLE {
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 12
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* jungle of 5 percent in 20 clumps on grass */
create_terrain JUNGLE {
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 5
  number_of_clumps 20
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 22

> **They ask:** We build a map script together, part by part. The wish: Maps for a hidden cup. Eleven or so, all fair, all different.
> This layout is Cross: grass 3 everywhere; a desert land of 2 percent; a dirt land of 97 percent
>
> The plan:
> Theme: Cross
> Players: in a circle
> Lands: grass 3 everywhere; a desert land of 2 percent; a dirt land of 97 percent
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: dirt 2 of 10 percent in 20 clumps on dirt 3
> Roads and fords: a way that joins all players; on it water becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 1 sheep for each player, 9 to 10 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 10 to 12 tiles from the town; 2 gold for each player, 12 to 16 tiles from the town; 2 stone for each player, 10 to 14 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 1 marlin 1 for each player on shallow; another 1 marlin 1 for each player on shallow
>
> Already on the map: the ground is GRASS3, DESERT, DIRT, SHALLOW, DIRT3, DIRT2, BAMBOO, PALM_DESERT.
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
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all players; on it water becomes shallow
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all players; on it water becomes shallow */
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  terrain_size SHALLOW 6 1
}
```

---

### 23

> **They ask:** We build a map script together, part by part. The wish: We are a small league and want all our maps in one, so nobody knows what comes.
> This layout is Atacama: snow everywhere; a ice land of 80 percent; one snow land of 30 percent for each player
>
> The plan:
> Theme: Atacama
> Players: in a circle
> Lands: snow everywhere; a ice land of 80 percent; one snow land of 30 percent for each player
> Heights: 14 hills of up to 7 steps, more on larger maps
> Forests: snow forest of 10 percent in 12 clumps on snow
> Ground: grass snow of 11 percent in 12 clumps on snow, dirt snow of 4 percent in 24 clumps on snow, grass 2 of 2 percent in 30 clumps on grass snow, med water of 1 percent in 3 clumps on ice
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 2 groups of 3 sheep for each player, at least 35 tiles from the towns; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
> Far resources: 4 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 4 macaw
>
> Already on the map: the ground is SNOW, ICE.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: snow forest of 10 percent in 12 clumps on snow
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* snow forest of 10 percent in 12 clumps on snow */
create_terrain SNOW_FOREST {
  base_terrain SNOW
  spacing_to_other_terrain_types 5
  land_percent 10
  number_of_clumps 12
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 24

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
> Already on the map: the ground is ICE, DESERT, LEAVES, PALM_DESERT, DIRT.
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
>
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics on dirt, at least 25 tiles from the towns; 4 gold for each player on desert, 25 to 35 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics on dirt, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
  terrain_to_place_on DIRT
}

/* 4 gold for each player on desert, 25 to 35 tiles from the town */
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
```

---

### 25

> **They ask:** We build a map script together, part by part. The wish: The two Americas in one map: deserts, jungles, gold, cenotes.
> This layout is Cenotes: grass 2 everywhere; one grass land of 1 percent for every player
>
> The plan:
> Theme: Cenotes
> Players: in a circle
> Lands: grass 2 everywhere; one grass land of 1 percent for every player
> Heights: 20 hills of up to 6 steps on grass 2, more on larger maps
> Forests: jungle of 8 percent in 15 clumps on grass 2, jungle of 3 percent in 18 clumps on grass
> Ground: water of 1600 tiles in 12 clumps on grass 2, shallow of 3 percent in 99 clumps on water, leaves of 9 percent in 26 clumps on grass 2
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout
> Near resources: 3 deer for each player, 25 to 30 tiles from the town; 2 javelinas, each apart for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 13 tiles from the town
> Far resources: 4 gold for each player, 24 to 34 tiles from the town; 4 gold in each of 3 groups, at least 30 tiles from the towns; 3 groups of 4 stone, at least 30 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town; 100 shore fish, more on larger maps; 3 jaguars, each apart, more on larger maps, at least 40 tiles from the towns; 30 jungle trees, more on larger maps, at least 8 tiles from the towns
>
> Already on the map: the ground is GRASS2, GRASS, WATER, SHALLOW, JUNGLE, LEAVES.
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
> create_object RELIC {
> 	place_on_specific_land_id 1
> 	find_closest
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
>
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player, 24 to 34 tiles from the town; 4 gold in each of 3 groups, at least 30 tiles from the towns; 3 groups of 4 stone, at least 30 tiles from the towns; 5 relics, at least 25 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 4 gold for each player, 24 to 34 tiles from the town */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 24
  max_distance_to_players 34
  min_distance_group_placement 6
  max_distance_to_other_zones 7
}

/* 4 gold in each of 3 groups, at least 30 tiles from the towns */
create_object GOLD {
  number_of_groups 3
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  min_distance_group_placement 10
}

/* 3 groups of 4 stone, at least 30 tiles from the towns */
create_object STONE {
  number_of_groups 3
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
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

### 26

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
> Already on the map: the ground is WATER, GRASS. Lands with numbers: 100.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: pine forest of 16 percent in 11 clumps
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* pine forest of 16 percent in 11 clumps */
create_terrain PINE_FOREST {
  land_percent 16
  number_of_clumps 11
  clumping_factor 25
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 27

> **They ask:** We build a map script together, part by part. The wish: Eleven good maps for a national championship, behind one name.
> This layout is Eldorado: grass 3 everywhere; a dirt snow land of 2 percent; a grass snow land of 97 percent; one beach land of 1 percent for every player
>
> The plan:
> Theme: Eldorado
> Players: in a circle
> Lands: grass 3 everywhere; a dirt snow land of 2 percent; a grass snow land of 97 percent; one beach land of 1 percent for every player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: leaves of 10 percent in 20 clumps on snow
> Roads and fords: a way that joins all players; on it water becomes beach
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 10 to 12 tiles from the town; 2 gold for each player, 12 to 16 tiles from the town; 2 stone for each player, 10 to 14 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 1 hawk; 1 macaw; 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 2 marlin 1, each apart for each player on beach, 1 to 5 tiles from the town
>
> Already on the map: the ground is GRASS3, DIRT_SNOW, GRASS_SNOW, BEACH, SNOW.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: leaves of 10 percent in 20 clumps on snow
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* leaves of 10 percent in 20 clumps on snow */
create_terrain LEAVES {
  base_terrain SNOW
  land_percent 10
  number_of_clumps 20
  clumping_factor 25
  spacing_to_other_terrain_types 2
  set_avoid_player_start_areas
  set_scale_by_groups
  set_scale_by_size
}
```

---

[Next page](part_v2_03.md)
