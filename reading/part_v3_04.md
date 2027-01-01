# More parts of real maps, page 4 of 11

### 45

> **They ask:** We build a map script together, part by part. The wish: Make me a map with dirt 3 everywhere and 22 dorado, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: dirt 3 everywhere; one dirt land of 20 percent for every player
> Heights: 15 hills of up to 6 steps, more on larger maps
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 3 relics, each apart; 4 gold for each player
> Wild things: 22 dorado, more on larger maps; 22 tuna, more on larger maps; 22 snapper, more on larger maps; 8 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 28 groups of 28 tree g on dirt 3, more on larger maps, at least 15 tiles from the towns
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> From the map AP_Agricultural(MR):
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
> create_player_lands
> {
>  terrain_type DIRT
>  land_percent 30
>  base_size 13
>  border_fuzziness 10
> }
> /* ****************************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: dirt 3 everywhere; one dirt land of 20 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* dirt 3 everywhere */
base_terrain DIRT3

/* one dirt land of 20 percent for every player */
create_player_lands {
  terrain_type DIRT
  land_percent 20
  base_size 14
  border_fuzziness 20
  clumping_factor 20
}
```

---

### 46

> **They ask:** We build a map script together, part by part. The wish: I would like forest of 18 percent in 23 clumps on grass 2 and 15 hills of up to 5 steps.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 15 hills of up to 5 steps, more on larger maps; 20 hills of up to 3 steps, more on larger maps
> Forests: forest of 18 percent in 23 clumps on grass 2
> Ground: leaves of 35 percent in 12 clumps on grass 2
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
> Far resources: 8 relics on leaves, more on larger maps
> Wild things: 2 wolves for each player; 3 tree f for each player; 2 tree f for each player; 50 tree f on grass 2; 6 grave in each of 110 groups on leaves, more on larger maps; 6 skeleton in each of 90 groups on leaves, more on larger maps
>
> Already on the map: the ground is GRASS2, WATER, LEAVES, FOREST.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 8 relics on leaves, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 8 relics on leaves, more on larger maps */
create_object RELIC {
  number_of_objects 8
  set_gaia_object_only
  terrain_to_place_on LEAVES
  set_scaling_to_map_size
  min_distance_group_placement 10
}
```

---

### 47

> **They ask:** We build a map script together, part by part. The wish: something with 4 gold in each of 4 groups and grass 3 everywhere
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

### 48

> **They ask:** We build a map script together, part by part. The wish: something with pine forest of 3 percent in 5 clumps on grass and 22 dorado
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: pine forest of 3 percent in 5 clumps on grass, jungle of 5 percent in 9 clumps on dirt 3, forest of 4 percent in 7 clumps on grass 3
> Ground: grass 3 of 10 percent in 20 clumps on dirt 3, water of 25 percent in 50 clumps on dirt 3, shallow of 3 percent in 10 clumps on water
> Roads and fords: a way that joins all lands; on it water becomes beach, shallow becomes beach
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 7 relics, each apart on shallow, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
> Wild things: 22 dorado, more on larger maps; 22 tuna, more on larger maps; 22 snapper, more on larger maps; 8 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 2 pine trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is DIRT3, GRASS.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: grass 3 of 10 percent in 20 clumps on dirt 3, water of 25 percent in 50 clumps on dirt 3, shallow of 3 percent in 10 clumps on water
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* grass 3 of 10 percent in 20 clumps on dirt 3 */
create_terrain GRASS3 {
  base_terrain DIRT3
  number_of_clumps 20
  land_percent 10
  spacing_to_other_terrain_types 3
}

/* water of 25 percent in 50 clumps on dirt 3 */
create_terrain WATER {
  base_terrain DIRT3
  number_of_clumps 50
  land_percent 25
  spacing_to_other_terrain_types 3
}

/* shallow of 3 percent in 10 clumps on water */
create_terrain SHALLOW {
  base_terrain WATER
  spacing_to_other_terrain_types 2
  land_percent 3
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 49

> **They ask:** We build a map script together, part by part. The wish: A map with 1 yurt 5 for each player and grass 3 everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass 3 everywhere; one grass 2 land of 10 percent for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: grass 3 of 5 percent in 80 clumps on dirt 3
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 sheep in each of 2 groups for each player, 14 to 20 tiles from the town; 1 boar for each player, 14 to 20 tiles from the town; 2 groups of 5 gold for each player, 10 to 16 tiles from the town; 4 stone in each of 2 groups for each player, 10 to 16 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 4 groups of 4 gold, 4 stone in each of 4 groups, 1 relic for each player
> Wild things: 1 yurt 5 for each player; 1 yurt 3 for each player; 1 yurt for each player; 2 oak trees for each player; 3 pine trees for each player; 4 hawks, more on larger maps
>
> Already on the map: the ground is GRASS3, GRASS2, DIRT3, PINE_FOREST, FOREST.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: grass 3 of 5 percent in 80 clumps on dirt 3
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* grass 3 of 5 percent in 80 clumps on dirt 3 */
create_terrain GRASS3 {
  base_terrain DIRT3
  number_of_clumps 80
  spacing_to_other_terrain_types 0
  land_percent 5
  set_scale_by_size
}
```

---

### 50

> **They ask:** We build a map script together, part by part. The wish: I would like palm desert of 11 percent in 14 clumps on grass and 3 palm trees for each player.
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
> The words of `<ELEVATION_GENERATION>`:
> - `create_elevation` may hold: base_terrain TYPE; number_of_clumps N; set_scale_by_size; set_scale_by_groups; spacing N; enable_balanced_elevation
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map real_world_eastafrica:
> ```rms
> <ELEVATION_GENERATION>
>
> create_elevation        3
> {
>   base_terrain                DESERT
>   number_of_clumps 		7
>   number_of_tiles 		800
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        3
> {
>   base_terrain                DIRT
>   number_of_clumps 		7
>   number_of_tiles 		800
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        1
> {
>   base_terrain                GRASS
>   number_of_clumps 		7
>   number_of_tiles 		800
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
> From the map real_world_world:
> ```rms
> <ELEVATION_GENERATION>
>
> create_elevation        2
> {
>   base_terrain                     DESERT
>   number_of_clumps 		15
>   number_of_tiles 		800
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
>
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 100 hills of up to 2 steps on grass
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 100 hills of up to 2 steps on grass */
create_elevation 2 {
  base_terrain GRASS
  number_of_tiles 1000000
  number_of_clumps 100
}
```

---

### 51

> **They ask:** We build a map script together, part by part. The wish: A map with 1 shipwreck for each player on beach and 5 relics.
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
> Already on the map: the ground is GRASS3, WATER, DIRT, JUNGLE, SHALLOW, DIRT3.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 1 shipwreck for each player on beach; 6 skeleton for each player on dirt; 2 palm trees for each player; 3 palm trees for each player; 6 macaw, more on larger maps; 100 palm trees, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 shipwreck for each player on beach */
create_object SHIPWRECK {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 15
  terrain_to_place_on BEACH
}

/* 6 skeleton for each player on dirt */
create_object SKELETON {
  number_of_objects 6
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 16
  terrain_to_place_on DIRT
  set_gaia_object_only
}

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

/* 6 macaw, more on larger maps */
create_object MACAW {
  number_of_objects 6
  set_scaling_to_map_size
}

/* 100 palm trees, more on larger maps */
create_object PALMTREE {
  number_of_objects 100
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}
```

---

### 52

> **They ask:** We build a map script together, part by part. The wish: I would like 10 palm trees on desert and 7 gold on desert.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass land of 13 percent for each player; a desert land of 30 percent
> Heights: 14 hills of up to 7 steps, more on larger maps; another 14 hills of up to 7 steps, more on larger maps
> Forests: pine forest of 11 percent in 8 clumps on grass, palm desert of 1 percent in 3 clumps on desert
> Ground: dirt of 3 percent in 3 clumps on desert, grass 3 of 6 percent in 8 clumps, dirt 3 of 2 percent in 24 clumps, grass of 2 percent in 30 clumps
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 7 gold on desert, more on larger maps, at least 25 tiles from the towns; 5 stone on desert, more on larger maps, at least 25 tiles from the towns; 7 gold in each of 2 groups on desert, more on larger maps, at least 25 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 10 palm trees on desert, more on larger maps; 2 groups of 2 wolves on desert, more on larger maps; 2 wolves for each player; 3 pine trees for each player; 20 pine trees on grass, more on larger maps; 6 hawks, more on larger maps
>
> Already on the map: the ground is GRASS, DESERT.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: pine forest of 11 percent in 8 clumps on grass, palm desert of 1 percent in 3 clumps on desert
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* pine forest of 11 percent in 8 clumps on grass */
create_terrain PINE_FOREST {
  base_terrain GRASS
  land_percent 11
  number_of_clumps 8
  clumping_factor 25
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* palm desert of 1 percent in 3 clumps on desert */
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percent 1
  number_of_clumps 3
  clumping_factor 20
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 53

> **They ask:** We build a map script together, part by part. The wish: A map with 1 jaguar for each player and jungle of 9 percent in 17 clumps on grass 3.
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
> Already on the map: the ground is GRASS3, WATER.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: med water of 3 percent in 3 clumps on water, deep water of 2 percent in 6 clumps on med water, dirt of 6 percent in 10 clumps on grass 3, shallow of 2 percent in 1 clump on grass 3
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* med water of 3 percent in 3 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 3
  spacing_to_other_terrain_types 3
  land_percent 3
  set_scale_by_groups
}

/* deep water of 2 percent in 6 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 5
  land_percent 2
  set_scale_by_groups
}

/* dirt of 6 percent in 10 clumps on grass 3 */
create_terrain DIRT {
  base_terrain GRASS3
  spacing_to_other_terrain_types 5
  land_percent 6
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* shallow of 2 percent in 1 clump on grass 3 */
create_terrain SHALLOW {
  base_terrain GRASS3
  land_percent 2
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
  set_scale_by_size
  height_limits 0 0
  set_flat_terrain_only
}
```

---

### 54

> **They ask:** We build a map script together, part by part. The wish: A map with 22 dorado and leaves everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: leaves everywhere; one grass 2 land of 10 percent for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 2 to 4 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 10 relics, each apart; 4 gold for each player
> Wild things: 22 dorado, more on larger maps; 22 tuna, more on larger maps; 22 snapper, more on larger maps; 8 marlin 1, more on larger maps; 25 shore fish, more on larger maps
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
> From the map 2015 Map Pack:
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: leaves everywhere; one grass 2 land of 10 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* leaves everywhere */
base_terrain LEAVES

/* one grass 2 land of 10 percent for each player */
create_player_lands {
  terrain_type GRASS2
  land_percent 10
  base_size 14
  border_fuzziness 15
  clumping_factor 20
}
```

---

### 55

> **They ask:** We build a map script together, part by part. The wish: Make me a map with jungle everywhere and 10 hills of up to 4 steps on grass, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: jungle everywhere; one grass land of 50 percent for every player
> Heights: 10 hills of up to 4 steps on grass, more on larger maps; 7 hills of up to 7 steps on jungle, more on larger maps
> Forests: jungle of 20 percent in 24 clumps on grass
> Ground: grass of 7 percent in 9 clumps on jungle, leaves of 3 percent in 26 clumps on grass, leaves of 1 percent in 40 clumps on grass, grass 3 of 2 percent in 24 clumps on grass, water of 1 percent in 4 clumps on grass
> Roads and fords: a way that joins all players; on it water becomes shallow, deep water becomes shallow, jungle becomes grass, snow forest becomes snow, forest becomes grass
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: 100 jungle trees, at least 6 tiles from the towns; 3 shore fish, more on larger maps
>
> Already on the map: the ground is JUNGLE, GRASS.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: jungle of 20 percent in 24 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* jungle of 20 percent in 24 clumps on grass */
create_terrain JUNGLE {
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 20
  number_of_clumps 24
  set_avoid_player_start_areas
}
```

---

### 56

> **They ask:** We build a map script together, part by part. The wish: Make me a map with palm desert of 8 percent in 10 clumps on dirt and water everywhere, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one dirt land of 85 percent for each player
> Heights: a few gentle hills
> Forests: palm desert of 8 percent in 10 clumps on dirt
> Ground: dirt 3 of 2 percent in 24 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; 2 scout, 7 to 11 tiles from the town; 2 turkeys for each player, 8 to 10 tiles from the town
> Near resources: 2 berries, each apart for each player, 3 to 5 tiles from the town; 2 deer in each of 3 groups for each player, 7 to 10 tiles from the town; 6 gold for each player, 10 to 14 tiles from the town; 4 gold for each player, 15 to 20 tiles from the town; 4 stone for each player, 10 to 20 tiles from the town; 4 turkeys, each apart for each player, 14 to 18 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 stone for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 2 wolves for each player, 18 to 40 tiles from the town; 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 12 shore fish, more on larger maps; 6 hawks, more on larger maps; 3 wolves, each apart, more on larger maps, 40 to 120 tiles from the town
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map SLU_Map_Pack_v2:
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
>
> create_player_lands
> {
>   terrain_type                     DIRT
>   land_percent                     30
>   base_size                        14
>   border_fuzziness                 15
>   clumping_factor                  15
>   other_zone_avoidance_distance    10
> }
>
> /* POND */
> create_land
> {
>   terrain_type                   WATER
>   land_percent                   10
>   right_border                   40
>   left_border                    40
>   top_border                     40
>   bottom_border                  40
>   border_fuzziness               15
>   other_zone_avoidance_distance  9
>   clumping_factor                15
> }
>
> /* TREES AROUND POND */
> create_land
> {
>   terrain_type                   PALM_DESERT
>   land_percent                   30
>   right_border                   20
>   left_border                    20
>   top_border                     20
>   bottom_border                  20
>   border_fuzziness               15
>   other_zone_avoidance_distance  0
>   clumping_factor                15
> }
>
> /* ****************************************************** */
> ```
> From the map GigaRandom(Standard):
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
>      terrain_type GRASS
>      land_percent 100
>      border_fuzziness 100
>      clumping_factor 20
> base_size 12
>      other_zone_avoidance_distance 18
> set_zone_by_team
> }
>
> create_land
> {
>      terrain_type PALM_DESERT
>      land_percent 100
>      border_fuzziness 100
>      clumping_factor 20
> bottom_border 25
> top_border 25
> left_border 25
> right_border 25
> }
>
> /* **************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one dirt land of 85 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one dirt land of 85 percent for each player */
create_player_lands {
  terrain_type DIRT
  land_percent 85
  base_size 8
  border_fuzziness 15
  zone 1
  other_zone_avoidance_distance 7
  clumping_factor 15
}
```

---

### 57

> **They ask:** We build a map script together, part by part. The wish: A map with 4 hawks and 5 relics on grass.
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
> Near resources: 7 gold for each player, 5 stone for each player, 2 turkeys in each of 2 groups for each player, 6 berries for each player, 2 boars for each player, 4 deer for each player
> Far resources: 5 relics on grass
> Wild things: 4 hawks; 2 jaguars, more with more players, 30 to 40 tiles from the town; 2 palm forest trees for each player, 4 to 5 tiles from the town; 3 palm forest trees for each player, 6 to 8 tiles from the town; 100 snapper, more on larger maps; 100 shore fish, more on larger maps
>
> Already on the map: the ground is not yet laid.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 4 hawks; 2 jaguars, more with more players, 30 to 40 tiles from the town; 2 palm forest trees for each player, 4 to 5 tiles from the town; 3 palm forest trees for each player, 6 to 8 tiles from the town; 100 snapper, more on larger maps; 100 shore fish, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 4 hawks */
create_object HAWK {
  number_of_objects 4
}

/* 2 jaguars, more with more players, 30 to 40 tiles from the town */
create_object JAGUAR {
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
  temp_min_distance_group_placement 15
  set_scaling_to_map_size
}

/* 100 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 100
  set_gaia_object_only
  temp_min_distance_group_placement 3
  set_scaling_to_map_size
}
```

---

### 58

> **They ask:** We build a map script together, part by part. The wish: I would like water everywhere and palm desert of 9 percent in 10 clumps on dirt.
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
> From the map Rivers:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
>   replace_terrain WATER         SHALLOW
>   replace_terrain MED_WATER     SHALLOW
>   replace_terrain DEEP_WATER    SHALLOW
>   terrain_cost    WATER         7
>   terrain_cost    MED_WATER     9
>   terrain_cost    DEEP_WATER    15
>   terrain_cost    FOREST        7
>   terrain_cost    BAMBOO        7
>   terrain_cost    PALM_DESERT   7
>   terrain_cost    SHALLOW       3
>   terrain_cost    DESERT        1
>   terrain_cost    DIRT          1
>   terrain_cost    DIRT          2
>   terrain_cost    DIRT          3
>   terrain_cost    GRASS         2
>   terrain_cost    BEACH         7
>   terrain_size    WATER         3       1
>   terrain_size    MED_WATER     3       1
>   terrain_size    DEEP_WATER    3       1
>   terrain_size    GRASS         0       0
>   terrain_size    FOREST        0       0
>   terrain_size    BAMBOO        0       0
>   terrain_size    PALM_DESERT   0       0
>   terrain_size    DESERT        0       0
> }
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
  terrain_cost FOREST 7
  terrain_cost BAMBOO 7
  terrain_cost PALM_DESERT 7
  terrain_cost SHALLOW 3
  terrain_cost DESERT 1
  terrain_cost DIRT 1
  terrain_cost DIRT 2
  terrain_cost DIRT 3
  terrain_cost GRASS 2
  terrain_cost BEACH 7
  terrain_size WATER 3 1
  terrain_size MED_WATER 3 1
  terrain_size DEEP_WATER 3 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
  terrain_size BAMBOO 0 0
  terrain_size PALM_DESERT 0 0
  terrain_size DESERT 0 0
}
```

---

[Next page](part_v3_05.md)
