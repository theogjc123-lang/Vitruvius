# More parts of real maps, page 8 of 15

### 108

> **They ask:** We build a map script together, part by part. The wish: something with 30 palm trees and 2 groups of 4 gold on land 20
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
> From the map Oasis_v4:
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
> From the map VALLEY_OF_GOLD:
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
>
> create_land {
> 	terrain_type LEAVES
> 	land_percent 2
> 	top_border 44
> 	bottom_border 44
> 	right_border 44
> 	left_border 44
> 	border_fuzziness 1
> }
>
> create_player_lands {
> 	terrain_type GRASS3
> 	base_size 8
> 	land_percent 99
> 	other_zone_avoidance_distance 20
> 	set_zone_by_team
> 	border_fuzziness 1
> }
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

### 109

> **They ask:** We build a map script together, part by part. The wish: I would like 7 forest trees in each of 4 groups for each player on grass 2 and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: forest of 8 percent in 11 clumps on grass
> Ground: grass 3 of 9 percent in 20 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 4 deer for each player, 8 to 12 tiles from the town; 3 gold for each player; 2 stone for each player
> Far resources: 5 relics, at least 20 tiles from the towns
> Wild things: 7 forest trees in each of 4 groups for each player on grass 2; 1 transport ship for each player on beach; 35 shore fish, more on larger maps; 30 tuna on med water, more on larger maps
>
> Already on the map: the ground is WATER, GRASS2, GRASS3, MED_WATER, GRASS, FOREST.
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
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 7 forest trees in each of 4 groups for each player on grass 2; 1 transport ship for each player on beach; 35 shore fish, more on larger maps; 30 tuna on med water, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 7 forest trees in each of 4 groups for each player on grass 2 */
create_object FOREST_TREE {
  number_of_objects 7
  number_of_groups 4
  set_gaia_object_only
  set_place_for_every_player
  terrain_to_place_on GRASS2
  set_tight_grouping
  max_distance_to_players 12
  min_distance_group_placement 2
  max_distance_to_other_zones 2
}

/* 1 transport ship for each player on beach */
create_object TRANSPORT_SHIP {
  number_of_objects 1
  set_place_for_every_player
  terrain_to_place_on BEACH
  max_distance_to_players 11
}

/* 35 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 35
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 4
  min_distance_group_placement 3
}

/* 30 tuna on med water, more on larger maps */
create_object TUNA {
  number_of_objects 30
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 4
  min_distance_group_placement 3
  terrain_to_place_on MED_WATER
}
```

---

### 110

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
> create_object SHORE_FISH {
> 	number_of_objects 19
> 	temp_min_distance_group_placement 3
> 	set_gaia_object_only
> 	set_scaling_to_map_size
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

### 111

> **They ask:** We build a map script together, part by part. The wish: I would like 2 wolves for each player and grass everywhere.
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
> Already on the map: the ground is GRASS.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: forest of 35 percent in 35 clumps
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* forest of 35 percent in 35 clumps */
create_terrain FOREST {
  land_percent 35
  number_of_clumps 35
  clumping_factor 25
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 112

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 5 relics and 7 forest trees in each of 4 groups for each player on grass 2, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: forest of 8 percent in 11 clumps on grass
> Ground: grass 3 of 9 percent in 20 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 4 deer for each player, 8 to 12 tiles from the town; 3 gold for each player; 2 stone for each player
> Far resources: 5 relics, at least 20 tiles from the towns
> Wild things: 7 forest trees in each of 4 groups for each player on grass 2; 1 transport ship for each player on beach; 35 shore fish, more on larger maps; 30 tuna on med water, more on larger maps
>
> Already on the map: the ground is WATER, GRASS2, GRASS3, MED_WATER, GRASS, FOREST.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, at least 20 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics, at least 20 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 20
  min_distance_group_placement 5
  temp_min_distance_group_placement 30
}
```

---

### 113

> **They ask:** We build a map script together, part by part. The wish: something with 5 relics and 1 transport ship for each player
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

### 114

> **They ask:** We build a map script together, part by part. The wish: Make me a map with dirt everywhere and 1 dorado, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 30 percent for each player; a water land of 10 percent; a palm desert land of 7 percent; another palm desert land of 7 percent
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: desert of 6 percent in 9 clumps on dirt, desert of 7 percent in 12 clumps on dirt, dirt 3 of 1 percent in 12 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 4 dorado, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map Oasis_v4:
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
> From the map LOCKEDTREASURES:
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: dirt everywhere; one dirt land of 30 percent for each player; a water land of 10 percent; a palm desert land of 7 percent; another palm desert land of 7 percent
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* dirt everywhere */
base_terrain DIRT

/* one dirt land of 30 percent for each player */
create_player_lands {
  terrain_type DIRT
  land_percent 30
  base_size 14
  border_fuzziness 15
  clumping_factor 15
  other_zone_avoidance_distance 10
}

/* a water land of 10 percent */
create_land {
  terrain_type WATER
  land_percent 10
  right_border 40
  left_border 40
  top_border 40
  bottom_border 40
  border_fuzziness 15
  other_zone_avoidance_distance 9
  clumping_factor 15
}

/* a palm desert land of 7 percent */
create_land {
  terrain_type PALM_DESERT
  land_percent 7
  right_border 52
  left_border 25
  top_border 25
  bottom_border 25
  border_fuzziness 15
  other_zone_avoidance_distance 1
  clumping_factor 15
}

/* another palm desert land of 7 percent */
create_land {
  terrain_type PALM_DESERT
  land_percent 7
  right_border 25
  left_border 52
  top_border 25
  bottom_border 25
  border_fuzziness 15
  other_zone_avoidance_distance 1
  clumping_factor 15
}
```

---

### 115

> **They ask:** We build a map script together, part by part. The wish: A map with 5 relics and water everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one dirt land of 35 percent for each player; a dirt land of 1 percent as land 20; a dirt land of 1 percent as land 23; a dirt land of 1 percent as land 21
> Heights: a few gentle hills
> Forests: palm desert of 6 percent in 15 clumps on dirt
> Ground: med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water, desert of 2 percent in 10 clumps on dirt, dirt 3 of 1 percent in 24 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 24 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; another 1 boar for each player, 16 to 22 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 2 groups of 3 gold on land 20; 2 stone on land 23; 5 gold on land 20; 5 gold on land 21
> Wild things: 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 6 hawks, more on larger maps; 16 dorado, more on larger maps; 12 snapper, more on larger maps; 30 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, DIRT, MED_WATER, DEEP_WATER, PALM_DESERT, DESERT, DIRT3. Lands with numbers: 20, 21, 23.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 6 hawks, more on larger maps; 16 dorado, more on larger maps; 12 snapper, more on larger maps; 30 shore fish, more on larger maps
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

/* 6 hawks, more on larger maps */
create_object HAWK {
  number_of_objects 6
  set_scaling_to_map_size
}

/* 16 dorado, more on larger maps */
create_object DORADO {
  number_of_objects 16
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
}

/* 12 snapper, more on larger maps */
create_object SNAPPER {
  number_of_objects 12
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
```

---

### 116

> **They ask:** We build a map script together, part by part. The wish: I would like 12 sea rocks 1 on newshallow and pine forest of 4 percent in 8 clumps on dirt 3.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: pine forest of 4 percent in 8 clumps on dirt 3, pine forest of 4 percent in 8 clumps on dirt, mediterranean forest of 1 percent in 6 clumps on grass 2, junglegrass of 6 percent in 12 clumps on grass 2
> Ground: newshallow of 2 percent in 6 clumps on ice, grass of 10 percent in 16 clumps on dirt 3, grass 3 of 10 percent in 16 clumps on dirt 3
> Roads and fords: a way that joins all lands; on it beach becomes beach 4
> Town: one Town Center; the usual villagers, 5 to 7 tiles from the town; one scout, 6 to 8 tiles from the town; 2 llamas for each player, 6 to 8 tiles from the town; 3 sheep for each player on dirt 3, 6 to 8 tiles from the town
> Near resources: 3 deer in each of 3 groups for each player on grass 2, 10 to 13 tiles from the town; 4 berries for each player on dirt 3, 10 to 13 tiles from the town; 6 gold in each of 4 groups for each player, 11 to 20 tiles from the town; 2 groups of 4 gold for each player on dirt 3, 11 to 20 tiles from the town; 4 groups of 6 stone for each player, 11 to 20 tiles from the town; 2 boars, each apart for each player, at least 12 tiles from the towns
> Far resources: 4 gold on land 3478 on dirt 3, 2 relics on ice, 1 relic on shallow, 2 relics on newshallow
> Wild things: 12 sea rocks 1 on newshallow; 12 sea rocks 2 on newshallow; 100 sea rocks 1 on rock, more on larger maps; 100 sea rocks 2 on rock, more on larger maps; 5 orangebush in each of 4 groups for each player on grass 2; 2 groups of 2 wolves on land 3478 on dirt 3
>
> Already on the map: the ground is GRASS, SNOW_LIGHT, DIRT3, DIRT, GRASS2, ICE, SNOW_STRONG, PINE_FOREST, GRASS3, MEDITERRANEAN_FOREST, WATER, MED_WATER, DEEP_WATER. Lands with numbers: 7, 8, 3478.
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
> create_object SEA_ROCKS_2 {
> 	number_of_objects 1
> 	place_on_specific_land_id 2
> 	find_closest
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
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 12 sea rocks 1 on newshallow; 12 sea rocks 2 on newshallow; 100 sea rocks 1 on rock, more on larger maps; 100 sea rocks 2 on rock, more on larger maps; 5 orangebush in each of 4 groups for each player on grass 2; 2 groups of 2 wolves on land 3478 on dirt 3
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 12 sea rocks 1 on newshallow */
create_object SEA_ROCKS_1 {
  number_of_objects 12
  terrain_to_place_on DLC_NEWSHALLOW
}

/* 12 sea rocks 2 on newshallow */
create_object SEA_ROCKS_2 {
  number_of_objects 12
  terrain_to_place_on DLC_NEWSHALLOW
}

/* 100 sea rocks 1 on rock, more on larger maps */
create_object SEA_ROCKS_1 {
  number_of_objects 100
  terrain_to_place_on DLC_ROCK
  set_scaling_to_map_size
  actor_area 1337
  actor_area_radius 3
}

/* 100 sea rocks 2 on rock, more on larger maps */
create_object SEA_ROCKS_2 {
  number_of_objects 100
  terrain_to_place_on DLC_ROCK
  set_scaling_to_map_size
}

/* 5 orangebush in each of 4 groups for each player on grass 2 */
create_object DLC_ORANGEBUSH {
  number_of_objects 5
  number_of_groups 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 12
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
  max_distance_to_other_zones 3
  temp_min_distance_group_placement 7
  terrain_to_place_on GRASS2
}

/* 2 groups of 2 wolves on land 3478 on dirt 3 */
create_object WOLF {
  number_of_groups 2
  number_of_objects 2
  set_loose_grouping
  set_gaia_object_only
  max_distance_to_players 35
  set_circular_placement
  avoid_actor_area 1030
  min_distance_group_placement 1
  avoid_forest_zone 1
  temp_min_distance_group_placement 19
  terrain_to_place_on DIRT3
  place_on_specific_land_id 3478
}
```

---

### 117

> **They ask:** We build a map script together, part by part. The wish: A map with forest of 11 percent in 10 clumps and 3 macaw.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 60 percent for each player
> Heights: a few gentle hills
> Forests: forest of 11 percent in 10 clumps
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins the members of each team; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, FOREST.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map CASPIAN:
> ```rms
> <CONNECTION_GENERATION>
> start_random
> percent_chance 50
> create_connect_all_lands
> percent_chance 50
> create_connect_teams_lands
> end_random
>
> {
>   replace_terrain WATER SHALLOW
>   replace_terrain MED_WATER SHALLOW
>   replace_terrain DEEP_WATER SHALLOW
>   terrain_cost WATER 7
>   terrain_cost MED_WATER 9
>   terrain_cost DEEP_WATER 15
>   terrain_cost BEACH 7
>   terrain_size WATER 4 1
>   terrain_size MED_WATER 4 1
>   terrain_size DEEP_WATER 4 1
> }
> ```
> From the map ATLANTIC:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
> start_random
> percent_chance 50
>   replace_terrain WATER BEACH
>   replace_terrain MED_WATER BEACH
>   replace_terrain DEEP_WATER BEACH
> percent_chance 50
>   replace_terrain WATER SHALLOW
>   replace_terrain MED_WATER SHALLOW
>   replace_terrain DEEP_WATER SHALLOW
> end_random
>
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

### 118

> **They ask:** We build a map script together, part by part. The wish: A map with palm desert of 7 percent in 9 clumps on desert and 3 palm trees for each player.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: palm desert of 7 percent in 9 clumps on desert, palm desert of 1 percent in 8 clumps on dirt
> Ground: dirt 3 of 5 percent in 16 clumps on dirt, dirt 2 of 2 percent in 24 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, each apart; 4 gold for each player; 3 gold in each of 3 groups; 2 groups of 4 stone
> Wild things: 3 palm trees for each player, 6 to 8 tiles from the town
>
> Already on the map: the ground is DESERT, DIRT, PALM_DESERT.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: dirt 3 of 5 percent in 16 clumps on dirt, dirt 2 of 2 percent in 24 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* dirt 3 of 5 percent in 16 clumps on dirt */
create_terrain DIRT3 {
  base_terrain DIRT
  number_of_clumps 16
  spacing_to_other_terrain_types 0
  land_percent 5
  set_scale_by_size
}

/* dirt 2 of 2 percent in 24 clumps on dirt */
create_terrain DIRT2 {
  base_terrain DIRT
  number_of_clumps 24
  spacing_to_other_terrain_types 1
  land_percent 2
  set_scale_by_size
}
```

---

### 119

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 5 relics and 2 palm trees for each player, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one dirt land of 35 percent for each player; a dirt land of 1 percent as land 20; a dirt land of 1 percent as land 23; a dirt land of 1 percent as land 21
> Heights: a few gentle hills
> Forests: palm desert of 6 percent in 15 clumps on dirt
> Ground: med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water, desert of 2 percent in 10 clumps on dirt, dirt 3 of 1 percent in 24 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 24 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; another 1 boar for each player, 16 to 22 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 2 groups of 3 gold on land 20; 2 stone on land 23; 5 gold on land 20; 5 gold on land 21
> Wild things: 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 6 hawks, more on larger maps; 16 dorado, more on larger maps; 12 snapper, more on larger maps; 30 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, DIRT, MED_WATER, DEEP_WATER, PALM_DESERT, DESERT, DIRT3. Lands with numbers: 20, 21, 23.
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
>   number_of_groups 2
>   set_tight_grouping
>   place_on_specific_land_id 20
>   set_gaia_object_only
>   min_distance_to_players 5
>   max_distance_to_players 10
>   temp_min_distance_group_placement 6
> }
> ```
> ```rms
> create_object GOLD {
>   number_of_objects 6
>   number_of_groups 4
>   set_tight_grouping
>   place_on_specific_land_id 20
>   set_gaia_object_only
>   min_distance_to_players 5
>   max_distance_to_players 10
>   temp_min_distance_group_placement 6
> }
> ```
>
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, at least 25 tiles from the towns; 2 groups of 3 gold on land 20; 2 stone on land 23; 5 gold on land 20; 5 gold on land 21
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

/* 2 groups of 3 gold on land 20 */
create_object GOLD {
  number_of_groups 2
  number_of_objects 3
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 20
}

/* 2 stone on land 23 */
create_object STONE {
  number_of_objects 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 23
}

/* 5 gold on land 20 */
create_object GOLD {
  number_of_objects 5
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 20
}

/* 5 gold on land 21 */
create_object GOLD {
  number_of_objects 5
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 21
}
```

---

### 120

> **They ask:** We build a map script together, part by part. The wish: Make me a map with palm desert of 5 percent in 15 clumps on grass and palm desert everywhere, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: palm desert everywhere; one grass 2 land of 8 percent for each player; a grass land of 90 percent
> Heights: a few gentle hills
> Forests: palm desert of 5 percent in 15 clumps on grass
> Ground: grass 3 of 7 percent in 9 clumps on grass, leaves of 3 percent in 26 clumps on grass, leaves of 1 percent in 40 clumps on grass
> Roads and fords: a way that joins all players; on it grass becomes water, grass 3 becomes water, leaves becomes water, beach becomes water, palm desert becomes water
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 6 berries for each player, 7 gold for each player, 5 stone for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player
> Far resources: 5 relics, 4 gold for each player, 3 groups of 3 gold, 4 stone in each of 2 groups
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 6 macaw, more on larger maps; 2 wolves in each of 3 groups, more on larger maps, 40 to 120 tiles from the town; 100 palm trees, at least 6 tiles from the towns
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map Hamburger (LR):
> ```rms
> <LAND_GENERATION>
>
> base_terrain PALM_DESERT
>
> create_player_lands
> {
>      terrain_type GRASS
>      land_percent 100
>      base_size 9
>      border_fuzziness 100
>      clumping_factor 20
>      set_zone_by_team
> right_border 20
> bottom_border 20
> left_border 20
> top_border 20
>      other_zone_avoidance_distance 4
> }
>
> /* **************************************** */
> ```
> From the map LOCKEDTREASURES:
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: palm desert everywhere; one grass 2 land of 8 percent for each player; a grass land of 90 percent
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* palm desert everywhere */
base_terrain PALM_DESERT

/* one grass 2 land of 8 percent for each player */
create_player_lands {
  terrain_type GRASS2
  land_percent 8
  base_size 9
}

/* a grass land of 90 percent */
create_land {
  terrain_type GRASS
  land_percent 90
  left_border 8
  top_border 8
  right_border 8
  bottom_border 8
}
```

---

### 121

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 3 macaw and grass 3 everywhere, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass 3 everywhere; a bamboo land of 99 percent; a desert land of 99 percent; one grass land of 99 percent for each player
> Heights: 15 hills of up to 5 steps, more on larger maps
> Forests: palm desert of 3 percent in 6 clumps on grass 3
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins the members of each team; on it bamboo becomes grass 3
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS3, BAMBOO, DESERT, GRASS, LEAVES, GRASS2, ICE, PALM_DESERT, SNOW.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map WSVG_Arena:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
>   replace_terrain WATER         	SHALLOW
>   replace_terrain MED_WATER         SHALLOW
>   replace_terrain DEEP_WATER        SHALLOW
>   replace_terrain FOREST            GRASS
>   replace_terrain PINE_FOREST       GRASS
>   replace_terrain BAMBOO            GRASS
>   terrain_cost    WATER         7
>   terrain_cost    MED_WATER     9
>   terrain_cost    DEEP_WATER    15
>   terrain_cost    FOREST        7
>   terrain_cost    BAMBOO        7
>   terrain_cost    PALM_DESERT   7
>   terrain_cost    PINE_FOREST   7
>   terrain_cost    SHALLOW       3
>   terrain_cost    DESERT        1
>   terrain_cost    DIRT2         2
>   terrain_cost    DIRT3         3
>   terrain_cost    GRASS         2
>   terrain_cost    GRASS2        2
>   terrain_cost    GRASS3        2
>   terrain_cost    BEACH         7
>   terrain_size    WATER         3       1
>   terrain_size    MED_WATER     3       1
>   terrain_size    DEEP_WATER    3       1
>   terrain_size    GRASS2        0       0
>   terrain_size    GRASS3        0       0
>   terrain_size    GRASS         0       0
>   terrain_size    FOREST        6       1
>   terrain_size    BAMBOO        6       1
>   terrain_size    PINE_FOREST   6       1
>   terrain_size    PALM_DESERT   0       0
>   terrain_size    DESERT        0       0
>   terrain_size    DIRT2         0       0
>   terrain_size    DIRT3         0       0
> }
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins the members of each team; on it bamboo becomes grass 3
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins the members of each team; on it bamboo becomes grass 3 */
create_connect_teams_lands {
  replace_terrain BAMBOO GRASS3
  replace_terrain GRASS3 GRASS3
  terrain_cost BAMBOO 100
  terrain_cost GRASS3 1
  terrain_size GRASS3 3 0
}
```

---

[Next page](part_v3_09.md)
