# More parts of real maps, page 7 of 11

### 88

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 2 wolves for each player and 4 gold for each player, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 60 percent for each player
> Heights: 14 hills of up to 7 steps on grass, more on larger maps
> Forests: forest of 11 percent in 10 clumps
> Ground: med water of 20 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins the members of each team; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 4 gold for each player, 3 gold in each of 3 groups, 2 groups of 4 stone, 5 relics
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one grass land of 60 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one grass land of 60 percent for each player */
create_player_lands {
  terrain_type GRASS
  land_percent 60
  base_size 15
  border_fuzziness 15
  clumping_factor 15
  zone 1
}
```

---

### 89

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 5 relics and 4 hawks, please.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 4 hawks; 200 shore fish, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 4 hawks */
create_object HAWK {
  number_of_objects 4
}

/* 200 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 200
  set_scaling_to_map_size
  set_gaia_object_only
  resource_delta 100
}
```

---

### 90

> **They ask:** We build a map script together, part by part. The wish: I would like 30 palm trees and palm desert of 12 percent in 10 clumps on dirt.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 25 percent for every player
> Heights: 20 hills of up to 7 steps on dirt, more on larger maps
> Forests: palm desert of 12 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on dirt
> Ground: desert of 20 percent in 16 clumps on dirt, dirt 3 of 2 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt, water of 1 percent in 8 clumps on palm desert
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: 30 palm trees, more on larger maps, at least 8 tiles from the towns; 4 shore fish, more on larger maps
>
> Already on the map: the ground is DIRT, PALM_DESERT, DESERT, FOREST, DIRT3, GRASS3, WATER.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 30 palm trees, more on larger maps, at least 8 tiles from the towns; 4 shore fish, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 30 palm trees, more on larger maps, at least 8 tiles from the towns */
create_object PALMTREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}

/* 4 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 4
  min_distance_group_placement 5
  set_gaia_object_only
  set_scaling_to_map_size
}
```

---

### 91

> **They ask:** We build a map script together, part by part. The wish: A map with 2 palm trees for each player and palm desert of 9 percent in 20 clumps on grass.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 68 percent for each player
> Heights: a few gentle hills
> Forests: palm desert of 9 percent in 20 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, the usual villagers, one scout, 4 turkeys for each player
> Near resources: 2 turkeys in each of 2 groups for each player, 1 javelina for each player, 4 deer for each player, 6 berries for each player
> Far resources: more gold and stone, and five relics
> Wild things: 2 palm trees for each player; 3 palm trees for each player; 40 shore fish, more on larger maps; 25 tuna on med water, more on larger maps; 12 marlin 2 on med water, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, DESERT, GRASS2, JUNGLE, MED_WATER, PALM_DESERT.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 palm trees for each player; 3 palm trees for each player; 40 shore fish, more on larger maps; 25 tuna on med water, more on larger maps; 12 marlin 2 on med water, more on larger maps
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

/* 40 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 40
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 6
}

/* 25 tuna on med water, more on larger maps */
create_object TUNA {
  number_of_objects 25
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 7
  terrain_to_place_on MED_WATER
}

/* 12 marlin 2 on med water, more on larger maps */
create_object MARLIN2 {
  number_of_objects 12
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 8
  terrain_to_place_on MED_WATER
}
```

---

### 92

> **They ask:** We build a map script together, part by part. The wish: something with 30 hills of up to 7 steps on dirt and 6 macaw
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
> Already on the map: the ground is SHALLOW, DIRT, DESERT.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: palm desert of 8 percent in 30 clumps on dirt, palm desert of 4 percent in 20 clumps on desert
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* palm desert of 8 percent in 30 clumps on dirt */
create_terrain PALM_DESERT {
  base_terrain DIRT
  spacing_to_other_terrain_types 4
  land_percent 8
  number_of_clumps 30
  clumping_factor 100
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* palm desert of 4 percent in 20 clumps on desert */
create_terrain PALM_DESERT {
  base_terrain DESERT
  spacing_to_other_terrain_types 5
  land_percent 4
  number_of_clumps 20
  clumping_factor 100
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 93

> **They ask:** We build a map script together, part by part. The wish: I would like forest of 10 percent in 16 clumps on grass and 2 pine trees for each player.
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
> 	place_on_specific_land_id 1
> 	find_closest
> }
> ```
>
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 10 relics, each apart on snow
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 10 relics, each apart on snow */
create_object RELIC {
  number_of_objects 1
  number_of_groups 10
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 2
  temp_min_distance_group_placement 10
  terrain_to_place_on SNOW
}
```

---

### 94

> **They ask:** We build a map script together, part by part. The wish: I would like 3 jungle trees for each player and 3 groups of 3 gold.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: med water of 1 percent in 30 clumps on water, deep water of 25 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water, grass 3 of 6 percent in 8 clumps
> Roads and fords: a way that joins all players; on it jungle becomes grass
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 8 gold for each player, 6 gold for each player, 5 stone for each player, 2 groups of 4 stone for each player, 6 berries for each player, 2 sheep in each of 2 groups for each player
> Far resources: 3 groups of 3 gold, 4 stone in each of 2 groups, 5 relics
> Wild things: 3 jungle trees for each player, 4 to 6 tiles from the town; 20 jungle trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps; 16 marlin 1, each apart on deep water, more on larger maps
>
> Already on the map: the ground is JUNGLE, GRASS.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all players; on it jungle becomes grass
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all players; on it jungle becomes grass */
create_connect_all_players_land {
  replace_terrain JUNGLE GRASS
  terrain_cost JUNGLE 2
  terrain_size JUNGLE 5 1
}
```

---

### 95

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 2 relics and 19 dorado, please.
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
> Already on the map: the ground is GRASS, GRASS3, DIRT3.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 2 relics, each apart; 4 gold for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 relics, each apart */
create_object RELIC {
  number_of_objects 1
  number_of_groups 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 20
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
```

---

### 96

> **They ask:** We build a map script together, part by part. The wish: I would like med water everywhere and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: med water everywhere; one water land of 30 percent for every player; a shallow land of 45 percent as land 21; a shallow land of 45 percent as land 22
> Heights: a few gentle hills
> Forests: pine forest of 17 percent in 15 clumps on grass 2
> Ground: dirt 3 of 3 percent in 6 clumps on grass 2, deep water of 5 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 1 transport ship for each player on water; 1 lumber camp for each player on grass 3; 4 groups of 2 wolves on grass 2, more on larger maps; 2 oak trees on grass 3, more on larger maps; 45 shore fish on water, more on larger maps; 15 tuna on med water, more on larger maps
>
> Already on the map: the ground is MED_WATER, WATER, SHALLOW, GRASS2, GRASS3, PINE_FOREST, DIRT3, DEEP_WATER. Lands with numbers: 21, 22.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 1 transport ship for each player on water; 1 lumber camp for each player on grass 3; 4 groups of 2 wolves on grass 2, more on larger maps; 2 oak trees on grass 3, more on larger maps; 45 shore fish on water, more on larger maps; 15 tuna on med water, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 transport ship for each player on water */
create_object TRANSPORT_SHIP {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 14
  terrain_to_place_on WATER
}

/* 1 lumber camp for each player on grass 3 */
create_object LUMBER_CAMP {
  set_place_for_every_player
  group_placement_radius 20
  min_distance_to_players 0
  max_distance_to_players 4
  terrain_to_place_on GRASS3
}

/* 4 groups of 2 wolves on grass 2, more on larger maps */
create_object WOLF {
  number_of_groups 4
  number_of_objects 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement 10
  terrain_to_place_on GRASS2
}

/* 2 oak trees on grass 3, more on larger maps */
create_object OAKTREE {
  number_of_objects 2
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 9
  terrain_to_place_on GRASS3
}

/* 45 shore fish on water, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 45
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement 3
  terrain_to_place_on WATER
}

/* 15 tuna on med water, more on larger maps */
create_object TUNA {
  terrain_to_place_on MED_WATER
  number_of_objects 15
  set_gaia_object_only
  max_distance_to_other_zones 2
  set_scaling_to_map_size
}
```

---

### 97

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 10 hills of up to 7 steps on grass 3 and 2 relics, please.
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
> Already on the map: the ground is GRASS3, WATER, MED_WATER, DEEP_WATER.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: jungle of 9 percent in 17 clumps on grass 3, jungle of 5 percent in 7 clumps on grass 3
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* jungle of 9 percent in 17 clumps on grass 3 */
create_terrain JUNGLE {
  base_terrain GRASS3
  spacing_to_other_terrain_types 4
  land_percent 9
  number_of_clumps 17
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* jungle of 5 percent in 7 clumps on grass 3 */
create_terrain JUNGLE {
  base_terrain GRASS3
  spacing_to_other_terrain_types 3
  land_percent 5
  number_of_clumps 7
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 98

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 10 relics and 22 dorado, please.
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
> Already on the map: the ground is LEAVES, GRASS2, WATER, PALM_DESERT.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 22 dorado, more on larger maps; 22 tuna, more on larger maps; 22 snapper, more on larger maps; 8 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 22 dorado, more on larger maps */
create_object DORADO {
  number_of_objects 22
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}

/* 22 tuna, more on larger maps */
create_object TUNA {
  number_of_objects 22
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 4
}

/* 22 snapper, more on larger maps */
create_object SNAPPER {
  number_of_objects 22
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}

/* 8 marlin 1, more on larger maps */
create_object MARLIN1 {
  number_of_objects 8
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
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

### 99

> **They ask:** We build a map script together, part by part. The wish: something with pine forest of 16 percent in 11 clumps and water everywhere
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; a grass land of 4 percent as land 100
> Heights: a few gentle hills
> Forests: pine forest of 16 percent in 11 clumps
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 4 gold for each player; 7 gold on land 100; 2 groups of 5 gold on land 100; 5 stone on land 100; 5 relics, each apart
> Wild things: wolves and hawks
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player; 7 gold on land 100; 2 groups of 5 gold on land 100; 5 stone on land 100; 5 relics, each apart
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

/* 5 relics, each apart */
create_object RELIC {
  number_of_objects 1
  number_of_groups 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
```

---

### 100

> **They ask:** We build a map script together, part by part. The wish: A map with grass 3 everywhere and 4 groups of 4 gold.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 1 yurt 5 for each player; 1 yurt 3 for each player; 1 yurt for each player; 2 oak trees for each player; 3 pine trees for each player; 4 hawks, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 yurt 5 for each player */
create_object YURT5 {
  number_of_objects 1
  set_loose_grouping
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 9
}

/* 1 yurt 3 for each player */
create_object YURT3 {
  number_of_objects 1
  set_loose_grouping
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 9
}

/* 1 yurt for each player */
create_object YURT {
  number_of_objects 1
  set_loose_grouping
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 9
}

/* 2 oak trees for each player */
create_object OAKTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 9
  min_distance_group_placement 2
}

/* 3 pine trees for each player */
create_object PINETREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 11
  min_distance_group_placement 2
}

/* 4 hawks, more on larger maps */
create_object HAWK {
  number_of_objects 4
  set_scaling_to_map_size
}
```

---

### 101

> **They ask:** We build a map script together, part by part. The wish: something with water everywhere and forest of 6 percent in 9 clumps on grass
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

### 102

> **They ask:** We build a map script together, part by part. The wish: something with 30 hills of up to 7 steps on grass 2 and palm desert of 10 percent in 24 clumps on dirt
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 30 hills of up to 7 steps on grass 2, more on larger maps
> Forests: palm desert of 10 percent in 24 clumps on dirt
> Ground: leaves of 4 percent in 16 clumps on grass 2
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 turkeys in each of 2 groups for each player on grass 2, 6 berries for each player, 5 berries for each player on grass 2, 5 deer for each player on grass 2
> Far resources: 3 relics, each apart, at least 25 tiles from the towns
> Wild things: 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 10 jungle trees on grass 2, more on larger maps
>
> Already on the map: the ground is GRASS2, GRASS, JUNGLE, DIRT.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: leaves of 4 percent in 16 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* leaves of 4 percent in 16 clumps on grass 2 */
create_terrain LEAVES {
  base_terrain GRASS2
  land_percent 4
  number_of_clumps 16
  set_scale_by_groups
  spacing_to_other_terrain_types 3
}
```

---

[Next page](part_v3_08.md)
