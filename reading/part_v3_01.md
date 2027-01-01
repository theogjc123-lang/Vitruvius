# More parts of real maps, page 1 of 15

### 1

> **They ask:** We build a map script together, part by part. The wish: I would like forest of 35 percent in 35 clumps and 2 wolves for each player.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass land of 30 percent for every player
> Heights: a few gentle hills
> Forests: forest of 35 percent in 35 clumps
> Ground: med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water, grass 3 of 6 percent in 8 clumps
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 oak trees for each player, 4 to 6 tiles from the town; 20 oak trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> From the map Soul (LR):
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass everywhere; one grass land of 30 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass everywhere */
base_terrain GRASS

/* one grass land of 30 percent for every player */
create_player_lands {
  terrain_type GRASS
  land_percent 30
  base_size 15
  border_fuzziness 15
  clumping_factor 15
  other_zone_avoidance_distance 9
}
```

---

### 2

> **They ask:** We build a map script together, part by part. The wish: I would like forest of 6 percent in 9 clumps on grass and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 30 percent for each player
> Heights: a few gentle hills
> Forests: forest of 6 percent in 9 clumps on grass, forest of 2 percent in 3 clumps on grass 2
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, GRASS2. Lands with numbers: 30.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: forest of 6 percent in 9 clumps on grass, forest of 2 percent in 3 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* forest of 6 percent in 9 clumps on grass */
create_terrain FOREST {
  base_terrain GRASS
  land_percent 6
  number_of_clumps 9
  clumping_factor 25
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* forest of 2 percent in 3 clumps on grass 2 */
create_terrain FOREST {
  base_terrain GRASS2
  land_percent 2
  number_of_clumps 3
  clumping_factor 25
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 3

> **They ask:** We build a map script together, part by part. The wish: A map with water everywhere and pine forest of 8 percent in 12 clumps.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 30 percent for every player; a grass land of 1 percent as land 20; a grass land of 1 percent as land 21; a grass land of 2 percent as land 22
> Heights: 15 hills of up to 7 steps on water, more on larger maps
> Forests: pine forest of 8 percent in 12 clumps
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 8 to 12 tiles from the town; 5 gold for each player, 10 to 16 tiles from the town; 5 stone for each player, 12 to 20 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 3 gold on land 20; 3 stone on land 20; 3 gold in each of 2 groups on land 21; 3 gold on land 22
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, PINE_FOREST. Lands with numbers: 20, 21, 22.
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
> create_object GOLD {
> 	number_of_objects 3
> 	number_of_groups 1
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_scaling_to_player_number
> 	min_distance_group_placement 3
> 	max_distance_to_other_zones 2
> 	avoid_forest_zone 2
> 	temp_min_distance_group_placement 14
> 	place_on_specific_land_id 1
> }
> ```
> ```rms
> create_object STONE {
>   number_of_objects 5
>   number_of_groups 2
>   set_tight_grouping
>   place_on_specific_land_id 20
>   set_gaia_object_only
>   min_distance_to_players 5
>   max_distance_to_players 10
>   temp_min_distance_group_placement 6
> }
> ```
>
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, at least 25 tiles from the towns; 3 gold on land 20; 3 stone on land 20; 3 gold in each of 2 groups on land 21; 3 gold on land 22
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}

/* 3 gold on land 20 */
create_object GOLD {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 7
  max_distance_to_other_zones 0
  place_on_specific_land_id 20
}

/* 3 stone on land 20 */
create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 7
  max_distance_to_other_zones 0
  place_on_specific_land_id 20
}

/* 3 gold in each of 2 groups on land 21 */
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 7
  max_distance_to_other_zones 0
  place_on_specific_land_id 21
}

/* 3 gold on land 22 */
create_object GOLD {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 7
  max_distance_to_other_zones 0
  place_on_specific_land_id 22
}
```

---

### 4

> **They ask:** We build a map script together, part by part. The wish: something with grass everywhere and 6 hawks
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
> Already on the map: the ground is GRASS, GRASS2, WATER, PINE_FOREST, MED_WATER, DEEP_WATER.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 6 hawks, more on larger maps; 30 pine trees, more on larger maps; 140 salmon on water, more on larger maps; 140 snapper on water, more on larger maps; 140 salmon on med water, more on larger maps; 140 snapper on deep water, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 6 hawks, more on larger maps */
create_object HAWK {
  number_of_objects 6
  set_scaling_to_map_size
}

/* 30 pine trees, more on larger maps */
create_object PINETREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 15
}

/* 140 salmon on water, more on larger maps */
create_object SALMON {
  number_of_objects 140
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 7
  terrain_to_place_on WATER
}

/* 140 snapper on water, more on larger maps */
create_object SNAPPER {
  number_of_objects 140
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 7
  terrain_to_place_on WATER
}

/* 140 salmon on med water, more on larger maps */
create_object SALMON {
  number_of_objects 140
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 9
  terrain_to_place_on MED_WATER
}

/* 140 snapper on deep water, more on larger maps */
create_object SNAPPER {
  number_of_objects 140
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 9
  terrain_to_place_on DEEP_WATER
}
```

---

### 5

> **They ask:** We build a map script together, part by part. The wish: something with grass 3 everywhere and 5 relics
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass 3 everywhere; a desert land of 2 percent; a dirt land of 97 percent; one beach land of 1 percent for every player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: dirt 2 of 10 percent in 20 clumps on dirt 3
> Roads and fords: a way that joins all players; on it water becomes beach
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 10 to 12 tiles from the town; 2 gold for each player, 12 to 16 tiles from the town; 2 stone for each player, 10 to 14 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 2 marlin 1, each apart for each player on beach, 1 to 5 tiles from the town
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map FLOODED_BEACHES:
> ```rms
> <LAND_GENERATION>
> base_terrain BEACH
> create_player_lands
> {
> 	terrain_type DESERT
> 	land_percent 45
> 	top_border 5
> 	bottom_border 5
> 	right_border 5
> 	left_border 5
> 	base_size 9
> 	set_zone_by_team
> 	other_zone_avoidance_distance 23
> }
> ```
> From the map PACIFIC_BEACH:
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands
> {
> 	terrain_type DESERT
> 	land_percent 100
> 	top_border 17
> 	bottom_border 17
> 	right_border 17
> 	left_border 17
> 	base_size 9
> }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass 3 everywhere; a desert land of 2 percent; a dirt land of 97 percent; one beach land of 1 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass 3 everywhere */
base_terrain GRASS3

/* a desert land of 2 percent */
create_land {
  terrain_type DESERT
  land_percent 2
  left_border 41
  right_border 41
  top_border 41
  bottom_border 41
  clumping_factor 10
  border_fuzziness 10
}

/* a dirt land of 97 percent */
create_land {
  terrain_type DIRT
  land_percent 97
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  border_fuzziness 100
  clumping_factor 15
  other_zone_avoidance_distance 0
}

/* one beach land of 1 percent for every player */
create_player_lands {
  terrain_type BEACH
  land_percent 1
  base_size 6
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  border_fuzziness 100
  clumping_factor 15
  set_zone_by_team
}
```

---

### 6

> **They ask:** We build a map script together, part by part. The wish: something with forest of 5 percent in 9 clumps on grass 2 and 3 hawks
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass 2 land of 35 percent for every player
> Heights: a few gentle hills
> Forests: forest of 5 percent in 9 clumps on grass 2, forest of 10 percent in 25 clumps on grass
> Ground: grass 3 of 10 percent in 40 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, 4 gold for each player, 3 gold in each of 3 groups, 4 stone in each of 2 groups
> Wild things: 3 hawks; 3 macaw; 10 dorado, more on larger maps; 10 tuna, more on larger maps; 10 snapper, more on larger maps; 4 marlin 1, more on larger maps
>
> Already on the map: the ground is GRASS, GRASS2.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: grass 3 of 10 percent in 40 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* grass 3 of 10 percent in 40 clumps on grass */
create_terrain GRASS3 {
  base_terrain GRASS
  land_percent 10
  number_of_clumps 40
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

---

### 7

> **They ask:** We build a map script together, part by part. The wish: I would like palm desert of 2 percent in 16 clumps on dirt and beach everywhere.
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
> Already on the map: the ground is BEACH, DIRT, DESERT, PALM_DESERT.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: med water of 1 percent in 8 clumps on dirt, beach of 15 percent in 32 clumps on desert
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* med water of 1 percent in 8 clumps on dirt */
create_terrain MED_WATER {
  base_terrain DIRT
  land_percent 1
  number_of_clumps 8
  set_scale_by_groups
  set_avoid_player_start_areas
}

/* beach of 15 percent in 32 clumps on desert */
create_terrain BEACH {
  base_terrain DESERT
  land_percent 15
  number_of_clumps 32
  set_scale_by_groups
}
```

---

### 8

> **They ask:** We build a map script together, part by part. The wish: A map with 5 relics and jungle of 1 percent in 6 clumps on dirt.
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

### 9

> **They ask:** We build a map script together, part by part. The wish: I would like 4 gold for each player and 5 jungle trees.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; a grass 2 land of 30 percent as land 190
> Heights: a few gentle hills
> Forests: jungle of 10 percent in 9 clumps on grass, jungle of 2 percent in 3 clumps on grass 2
> Ground: med water of 20 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 25 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 5 jungle trees, each apart on land 190 on grass 2, more on larger maps; 2 wolves for each player, 30 to 40 tiles from the town; 3 jungle trees for each player, 4 to 6 tiles from the town; 20 jungle trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 jungle trees, each apart on land 190 on grass 2, more on larger maps */
create_object JUNGLE_TREE {
  terrain_to_place_on GRASS2
  number_of_objects 1
  number_of_groups 5
  set_gaia_object_only
  set_scaling_to_map_size
  place_on_specific_land_id 190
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

/* 3 jungle trees for each player, 4 to 6 tiles from the town */
create_object JUNGLE_TREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  min_distance_group_placement 4
}

/* 20 jungle trees on grass, more on larger maps, at least 10 tiles from the towns */
create_object JUNGLE_TREE {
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

### 10

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 4 hawks and pine forest of 9 percent in 10 clumps on grass 2, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass 2 land of 65 percent for each player; a grass 2 land of 1 percent as land 20; a grass 2 land of 1 percent as land 25; a grass 3 land of 1 percent as land 25
> Heights: a few gentle hills
> Forests: pine forest of 9 percent in 10 clumps on grass 2, bamboo of 1 percent in 3 clumps on grass 2
> Ground: med water of 15 percent in 20 clumps on water, deep water of 5 percent in 10 clumps on med water, grass 3 of 6 percent in 8 clumps on grass 2, dirt 3 of 2 percent in 24 clumps on grass 2, grass of 2 percent in 30 clumps on grass 2
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: 4 hawks
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map ACER:
> ```rms
> <LAND_GENERATION>
> base_terrain PINE_FOREST
>
>   create_player_lands
>   {
>     terrain_type GRASS
>     land_percent 45
>     base_size 14
>     border_fuzziness 15
>     clumping_factor 15
>     left_border 6
>     right_border 6
>     top_border 6
>     bottom_border 6
>   }
>
> /* ****************************************************** */
> ```
> From the map SIDEWOOD:
> ```rms
> <LAND_GENERATION>
> base_terrain PINE_FOREST
>
> create_player_lands
> {
>  terrain_type GRASS
> land_percent 100
> base_size 12
> left_border 8
> right_border 8
> top_border 8
> bottom_border 8
> border_fuzziness 15
> }
>
> /* ****************************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one grass 2 land of 65 percent for each player; a grass 2 land of 1 percent as land 20; a grass 2 land of 1 percent as land 25; a grass 3 land of 1 percent as land 25
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one grass 2 land of 65 percent for each player */
create_player_lands {
  terrain_type GRASS2
  land_percent 65
  base_size 11
  left_border 8
  bottom_border 8
  border_fuzziness 7
  other_zone_avoidance_distance 5
  clumping_factor 15
}

/* a grass 2 land of 1 percent as land 20 */
create_land {
  terrain_type GRASS2
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 20
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
}

/* a grass 2 land of 1 percent as land 25 */
create_land {
  terrain_type GRASS2
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 25
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
}

/* a grass 3 land of 1 percent as land 25 */
create_land {
  terrain_type GRASS3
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

### 11

> **They ask:** We build a map script together, part by part. The wish: something with 2 oak trees for each player and forest of 9 percent in 11 clumps on grass 2
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 15 hills of up to 3 steps, more on larger maps
> Forests: forest of 9 percent in 11 clumps on grass 2, forest of 1 percent in 2 clumps on dirt
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 8 gold for each player
> Far resources: 4 gold for each player, 26 to 32 tiles from the town; 5 relics, at least 22 tiles from the towns
> Wild things: 2 oak trees for each player; 3 oak trees for each player; 25 oak trees, more on larger maps; 3 wolves, each apart, more on larger maps; 10 dorado, more on larger maps; 10 tuna, more on larger maps
>
> Already on the map: the ground is WATER, MED_WATER, GRASS2, DIRT, FOREST.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 oak trees for each player; 3 oak trees for each player; 25 oak trees, more on larger maps; 3 wolves, each apart, more on larger maps; 10 dorado, more on larger maps; 10 tuna, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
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

/* 25 oak trees, more on larger maps */
create_object OAKTREE {
  number_of_objects 25
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 20
}

/* 3 wolves, each apart, more on larger maps */
create_object WOLF {
  number_of_groups 3
  number_of_objects 1
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 18
  min_distance_to_players 36
}

/* 10 dorado, more on larger maps */
create_object DORADO {
  number_of_objects 10
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 3
  min_distance_group_placement 4
}

/* 10 tuna, more on larger maps */
create_object TUNA {
  number_of_objects 10
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 3
  min_distance_group_placement 4
}
```

---

### 12

> **They ask:** We build a map script together, part by part. The wish: A map with forest of 6 percent in 9 clumps on grass and 4 gold for each player.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 30 percent for each player
> Heights: a few gentle hills
> Forests: forest of 6 percent in 9 clumps on grass, forest of 2 percent in 3 clumps on grass 2
> Ground: med water of 20 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 25 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 5 gold for each player, 5 stone for each player, 6 berries for each player, 2 sheep in each of 2 groups for each player, 4 deer for each player
> Far resources: 4 gold for each player; 3 gold on land 30 on grass 2, more on larger maps; 3 stone on land 30 on grass 2, more on larger maps; 5 relics
> Wild things: 5 oak trees, each apart on land 30 on grass 2, more on larger maps; 2 wolves for each player, 30 to 40 tiles from the town; 3 oak trees for each player, 4 to 6 tiles from the town; 20 oak trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, GRASS2, FOREST, MED_WATER, DEEP_WATER, GRASS3, DIRT3. Lands with numbers: 30.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player; 3 gold on land 30 on grass 2, more on larger maps; 3 stone on land 30 on grass 2, more on larger maps; 5 relics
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
  min_distance_to_players 24
  max_distance_to_players 30
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

/* 3 gold on land 30 on grass 2, more on larger maps */
create_object GOLD {
  terrain_to_place_on GRASS2
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement 13
  max_distance_to_other_zones 7
  place_on_specific_land_id 30
}

/* 3 stone on land 30 on grass 2, more on larger maps */
create_object STONE {
  terrain_to_place_on GRASS2
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement 13
  max_distance_to_other_zones 7
  place_on_specific_land_id 30
}

/* 5 relics */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
```

---

### 13

> **They ask:** We build a map script together, part by part. The wish: A map with 10 dorado and ice everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: ice everywhere; one snow land of 40 percent for each player
> Heights: a few gentle hills
> Forests: pine forest of 6 percent in 14 clumps on snow, pine forest of 4 percent in 12 clumps on ice
> Ground: dirt snow of 8 percent in 50 clumps on ice
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, 4 gold for each player, 3 groups of 3 gold, 2 groups of 4 stone
> Wild things: 10 dorado, more on larger maps; 10 tuna, more on larger maps; 10 snapper, more on larger maps; 4 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 2 pine forest trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is ICE, SNOW.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: pine forest of 6 percent in 14 clumps on snow, pine forest of 4 percent in 12 clumps on ice
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* pine forest of 6 percent in 14 clumps on snow */
create_terrain PINE_FOREST {
  base_terrain SNOW
  land_percent 6
  number_of_clumps 14
  clumping_factor 25
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* pine forest of 4 percent in 12 clumps on ice */
create_terrain PINE_FOREST {
  land_percent 4
  base_terrain ICE
  number_of_clumps 12
  clumping_factor 25
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 14

> **They ask:** We build a map script together, part by part. The wish: A map with pine forest of 14 percent in 10 clumps and 4 gold for each player.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass land of 30 percent for each player; a water land of 10 percent
> Heights: 14 hills of up to 7 steps on grass, more on larger maps
> Forests: pine forest of 14 percent in 10 clumps
> Ground: med water of 20 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 25 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 wolves for each player; 3 pine trees for each player; 20 pine trees on grass, more on larger maps; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map ACER:
> ```rms
> <LAND_GENERATION>
> base_terrain PINE_FOREST
>
>   create_player_lands
>   {
>     terrain_type GRASS
>     land_percent 45
>     base_size 14
>     border_fuzziness 15
>     clumping_factor 15
>     left_border 6
>     right_border 6
>     top_border 6
>     bottom_border 6
>   }
>
> /* ****************************************************** */
> ```
> From the map SIDEWOOD:
> ```rms
> <LAND_GENERATION>
> base_terrain PINE_FOREST
>
> create_player_lands
> {
>  terrain_type GRASS
> land_percent 100
> base_size 12
> left_border 8
> right_border 8
> top_border 8
> bottom_border 8
> border_fuzziness 15
> }
>
> /* ****************************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass everywhere; one grass land of 30 percent for each player; a water land of 10 percent
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass everywhere */
base_terrain GRASS

/* one grass land of 30 percent for each player */
create_player_lands {
  terrain_type GRASS
  land_percent 30
  right_border 4
  left_border 4
  top_border 4
  bottom_border 4
  base_size 15
  border_fuzziness 15
  clumping_factor 15
}

/* a water land of 10 percent */
create_land {
  terrain_type WATER
  land_percent 10
  right_border 35
  left_border 35
  top_border 35
  bottom_border 35
  base_size 10
  border_fuzziness 15
  clumping_factor 15
  other_zone_avoidance_distance 4
}
```

---

[Next page](part_v3_02.md)
