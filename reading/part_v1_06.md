# The workshop: from the plan to a part of the map, page 6 of 29

### 74

> **They ask:** We build a map script together, part by part. The wish: One watering place, desert all round, and lots of tiny palm groves instead of big woods.
>
> The plan:
> Theme: One pool, and a hundred small groves
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 5 percent for every player; a water land of 10 percent
> Heights: 1 hill of up to 7 steps
> Forests: palm desert of 9 percent in 150 clumps on grass 3
> Ground: desert of 6 percent in 9 clumps on dirt, desert of 7 percent in 12 clumps on dirt, dirt 3 of 1 percent in 12 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player on dirt
> Near resources: 2 sheep for each player on dirt, 12 to 30 tiles from the town; 4 deer for each player on dirt, 14 to 30 tiles from the town; 1 boar for each player on dirt, 16 to 22 tiles from the town; 7 gold for each player on dirt, 12 to 16 tiles from the town; 5 stone for each player on dirt, 14 to 18 tiles from the town; 6 berries for each player on dirt, 10 to 12 tiles from the town
> Far resources: 4 gold for each player on dirt, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns; 2 relics, each apart, at least 25 tiles from the towns
> Wild things: 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 2 wolves for each player on dirt
>
> Already on the map: the ground is DIRT, WATER, GRASS3, PALM_DESERT, DESERT, DIRT3.
>
> The words of `<ELEVATION_GENERATION>`:
> - `create_elevation` may hold: base_terrain TYPE; number_of_clumps N; set_scale_by_size; set_scale_by_groups; spacing N; enable_balanced_elevation
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map WiC_Merry_Go_Round:
> ```rms
> <ELEVATION_GENERATION>
>   create_elevation        2
>   {
>     base_terrain                DIRT
>     number_of_clumps 		7
>     number_of_tiles 		600
>     set_scale_by_groups
>     set_scale_by_size
>   }
>
>   create_elevation        3
>   {
>     base_terrain                DESERT
>     number_of_clumps 		7
>     number_of_tiles 		600
>     set_scale_by_groups
>     set_scale_by_size
>   }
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 1 hill of up to 7 steps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 1 hill of up to 7 steps */
create_elevation 7 {
  base_terrain DIRT
}
```

---

### 75

> **They ask:** We build a map script together, part by part. The wish: Make me a map with water everywhere and palm desert of 6 percent in 15 clumps on dirt, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one dirt land of 35 percent for each player; a dirt land of 1 percent as land 20; a dirt land of 1 percent as land 23; a dirt land of 1 percent as land 21
> Heights: a few gentle hills
> Forests: palm desert of 6 percent in 15 clumps on dirt
> Ground: med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water, desert of 2 percent in 10 clumps on dirt, dirt 3 of 1 percent in 24 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep in each of 2 groups for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 3 gold in each of 2 groups on land 20, 2 stone on land 23, 5 gold on land 20, 5 gold on land 21, 6 stone on land 23
> Wild things: 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 15 palm trees, more on larger maps, at least 8 tiles from the towns; 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one dirt land of 35 percent for each player; a dirt land of 1 percent as land 20; a dirt land of 1 percent as land 23; a dirt land of 1 percent as land 21
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one dirt land of 35 percent for each player */
create_player_lands {
  terrain_type DIRT
  land_percent 35
  base_size 9
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  border_fuzziness 7
  other_zone_avoidance_distance 9
}

/* a dirt land of 1 percent as land 20 */
create_land {
  terrain_type DIRT
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 20
  left_border 20
  right_border 20
  top_border 20
  bottom_border 20
}

/* a dirt land of 1 percent as land 23 */
create_land {
  terrain_type DIRT
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 23
  left_border 20
  right_border 20
  top_border 20
  bottom_border 20
}

/* a dirt land of 1 percent as land 21 */
create_land {
  terrain_type DIRT
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 21
  left_border 20
  right_border 20
  top_border 20
  bottom_border 20
}
```

---

### 76

> **They ask:** We build a map script together, part by part. The wish: nomad on a donut
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one water 5 land of 18 percent for every player
> Heights: a few gentle hills
> Forests: forest of 7 percent in 14 clumps on grass, forest of 3 percent in 5 clumps on grass 2, junglegrass of 8 percent in 30 clumps on grass 2
> Ground: dirt 2 of 8 percent in 30 clumps on grass, leaves of 8 percent in 30 clumps on grass, underbrush of 8 percent in 30 clumps on grass, dirt 4 of 8 percent in 30 clumps on grass, underbrush of 8 percent in 30 clumps on grass 2
> Roads and fords: a way that joins all players; on it grass becomes shallow, beach becomes shallow, forest becomes shallow
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: 5 relics
> Wild things: 1 transport ship for each player; 6 hawks, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map CIVIL_NOMAD:
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands
> {
> 	terrain_type DIRT2
> 	land_percent 100
> 	top_border 20
> 	bottom_border 20
> 	right_border 20
> 	left_border 20
> 	set_zone_by_team
> 	base_size 9
> }
> ```
> From the map ZN@UpliftNomad:
> ```rms
> <LAND_GENERATION>
>
> base_terrain GRASS
>
> create_player_lands {
> 	terrain_type GRASS
> 	land_percent 0
> 	base_size 0
> 	left_border 90
> 	top_border 40
> 	bottom_border 40
> }
>
> /* =================================================================================================== */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass everywhere; one water 5 land of 18 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass everywhere */
base_terrain GRASS

/* one water 5 land of 18 percent for every player */
create_player_lands {
  land_percent 18
  terrain_type DLC_WATER5
  base_size 14
  circle_radius 30 0
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  other_zone_avoidance_distance 5
  border_fuzziness 0
}
```

---

### 77

> **They ask:** We build a map script together, part by part. The wish: I would like palm desert of 14 percent in 11 clumps on dirt and 4 gold for each player.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 60 percent for every player
> Heights: 25 hills of up to 7 steps on dirt, more on larger maps
> Forests: palm desert of 14 percent in 11 clumps on dirt
> Ground: desert of 20 percent in 16 clumps on dirt, dirt 3 of 2 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt, water of 2 percent in 16 clumps on palm desert, med water of 20 percent in 15 clumps on water
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 wolves for each player; 3 palm trees for each player; 20 palm trees on dirt, more on larger maps; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps
>
> Already on the map: the ground is DIRT, PALM_DESERT, DESERT, DIRT3, GRASS3, WATER, MED_WATER, DEEP_WATER, GRASS.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 wolves for each player; 3 palm trees for each player; 20 palm trees on dirt, more on larger maps; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps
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

/* 16 snapper, each apart on med water, more on larger maps */
create_object SNAPPER {
  terrain_to_place_on MED_WATER
  number_of_groups 16
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 4
  max_distance_to_other_zones 5
}
```

---

### 78

> **They ask:** We build a map script together, part by part. The wish: something with jungle of 10 percent in 10 clumps on grass and 5 relics
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 50 percent for each player; a grass land of 40 percent as land 42
> Heights: a few gentle hills
> Forests: jungle of 10 percent in 10 clumps on grass, jungle of 6 percent in 10 clumps on grass
> Ground: shallow of 1 percent in 3 clumps on grass, shallow of 3 percent in 3 clumps on grass, grass 3 of 10 percent in 24 clumps on grass, grass 2 of 3 percent in 5 clumps on grass
> Roads and fords: a way that joins all lands; on it jungle becomes grass, water becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 15 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 9 berries for each player, 12 to 14 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, JUNGLE, SHALLOW, GRASS2, GRASS3. Lands with numbers: 42.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object DEER {
> 	number_of_objects 3
> 	number_of_groups 3
> 	group_placement_radius 3
> 	set_loose_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 10
> 	max_distance_to_players 13
> 	set_circular_placement
> 	min_distance_group_placement 1
> 	avoid_forest_zone 1
> 	max_distance_to_other_zones 2
> 	temp_min_distance_group_placement 6
> 	terrain_to_place_on GRASS2
> }
> ```
> ```rms
> create_object BOAR {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 9
>   max_distance_to_players 12
> }
> ```
> ```rms
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 10
>   max_distance_to_players 12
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 15 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 9 berries for each player, 12 to 14 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 sheep for each player, 12 to 30 tiles from the town */
create_object SHEEP {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 30
}

/* 4 deer for each player, 14 to 30 tiles from the town */
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}

/* 1 boar for each player, 16 to 22 tiles from the town */
create_object BOAR {
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
}

/* 7 gold for each player, 12 to 15 tiles from the town */
create_object GOLD {
  number_of_objects 7
  group_placement_radius 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 15
  min_distance_group_placement 8
  max_distance_to_other_zones 3
}

/* 5 stone for each player, 14 to 18 tiles from the town */
create_object STONE {
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
  min_distance_group_placement 8
  max_distance_to_other_zones 3
}

/* 9 berries for each player, 12 to 14 tiles from the town */
create_object FORAGE {
  number_of_objects 9
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 14
  min_distance_group_placement 4
  max_distance_to_other_zones 3
}
```

---

### 79

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 5 relics and 3 hawks, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
> Wild things: 3 hawks; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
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

/* 4 gold for each player, 25 to 35 tiles from the town */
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

### 80

> **They ask:** We build a map script together, part by part. The wish: I would like 5 relics and water everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass 2 land of 18 percent for each player
> Heights: a few gentle hills
> Forests: forest of 4 percent in 6 clumps on grass 2, pine forest of 11 percent in 8 clumps on leaves
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all lands; on it leaves becomes water, pine forest becomes water
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, 5 groups of 5 gold on leaves, 4 groups of 5 stone on leaves
> Wild things: 3 hawks; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS2, LEAVES, FOREST, PINE_FOREST.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map WiC_Golden_Hill:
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
> From the map DEADLYCRACK:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_lands
> {
>   replace_terrain DEEP_WATER GRASS2
>   replace_terrain LEAVES GRASS2
>   replace_terrain BEACH GRASS2
>   terrain_cost DEEP_WATER 99
>   terrain_cost LEAVES 99
>   terrain_cost FOREST 1
>   terrain_cost PINE_FOREST 1
>   terrain_cost SHALLOW 1
>   terrain_cost GRASS 3
>   terrain_cost GRASS2 1
>   terrain_cost GRASS3 3
>   terrain_cost BEACH 99
>   terrain_size DEEP_WATER 6 1
>   terrain_size LEAVES 6 1
>   terrain_size BEACH 7 0
>   terrain_size GRASS 0 0
>   terrain_size GRASS2 0 0
>   terrain_size GRASS3 0 0
>   terrain_size FOREST 0 0
>   terrain_size PINE_FOREST 0 0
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

### 81

> **They ask:** We build a map script together, part by part. The wish: A sad, dry map. Dead trees, fallen leaves, lots of relics to find.
>
> The plan:
> Theme: Dead trees and fallen leaves over many relics
> Players: in a circle
> Lands: grass 2 everywhere; one grass land of 1436 tiles for every player; a cracked land of 1 percent
> Heights: 15 hills of up to 5 steps on grass 2, more on larger maps
> Forests: forest of 7 percent in 25 clumps on grass 2
> Ground: leaves of 32 percent in 12 clumps on grass 2, dirt 2 of 10 percent in 14 clumps on grass 2, drygrass of 12 percent in 14 clumps on grass 2
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 5 to 6 tiles from the town; one scout, 5 to 6 tiles from the town; 3 sheep for each player, 7 to 8 tiles from the town
> Near resources: 1 sheep for each player; 2 boars, each apart for each player; 2 sheep for each player; another 2 sheep for each player; 6 berries for each player; 3 gold for each player
> Far resources: 8 relics on leaves, more on larger maps
> Wild things: 2 wolves for each player; 2 dead trees for each player, 4 to 6 tiles from the town; 3 dead trees for each player, 8 to 10 tiles from the town; 36 dead trees on grass 2, more on larger maps; 110 groups of 6 grave on leaves, more on larger maps; 90 groups of 6 skeleton on leaves, more on larger maps
>
> Already on the map: the ground is GRASS2, GRASS, LEAVES, FOREST, WATER_GREEN, DIRT2.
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
> create_object TREE_G {
> 	number_of_groups 50
> 	number_of_objects 10
> 	group_variance 4
> 	set_tight_grouping
> 	min_distance_group_placement 0
> 	set_gaia_object_only
> 	min_distance_to_players 9
> 	set_circular_placement
> 	terrain_to_place_on LEAVES
> 	set_scaling_to_map_size
> }
> ```
> ```rms
> create_object SEA_ROCKS_2 {
> 	number_of_objects 1
> 	place_on_specific_land_id 2
> 	find_closest
> }
> ```
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 wolves for each player; 2 dead trees for each player, 4 to 6 tiles from the town; 3 dead trees for each player, 8 to 10 tiles from the town; 36 dead trees on grass 2, more on larger maps; 110 groups of 6 grave on leaves, more on larger maps; 90 groups of 6 skeleton on leaves, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 wolves for each player */
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_actor_area 1030
  max_distance_to_players 35
  temp_min_distance_group_placement 15
  avoid_forest_zone 2
  min_distance_group_placement 1
}

/* 2 dead trees for each player, 4 to 6 tiles from the town */
create_object DLC_DEADTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  set_circular_placement
}

/* 3 dead trees for each player, 8 to 10 tiles from the town */
create_object DLC_DEADTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 10
  set_circular_placement
}

/* 36 dead trees on grass 2, more on larger maps */
create_object DLC_DEADTREE {
  number_of_objects 36
  set_gaia_object_only
  terrain_to_place_on GRASS2
  set_scaling_to_map_size
}

/* 110 groups of 6 grave on leaves, more on larger maps */
create_object GRAVE {
  number_of_groups 110
  number_of_objects 6
  set_loose_grouping
  set_gaia_object_only
  terrain_to_place_on LEAVES
  set_scaling_to_map_size
}

/* 90 groups of 6 skeleton on leaves, more on larger maps */
create_object SKELETON {
  number_of_groups 90
  number_of_objects 6
  set_loose_grouping
  set_gaia_object_only
  terrain_to_place_on LEAVES
  set_scaling_to_map_size
}
```

---

### 82

> **They ask:** We build a map script together, part by part. The wish: A frozen sea you can march across, with gold on a small island and outposts around each town.
>
> The plan:
> Theme: Snowfields joined by the frozen sea
> Players: in a circle
> Lands: water everywhere; one snow land of 70 percent for each player; a snow land of 1 percent as land 20; a snow land of 1 percent as land 23; a snow land of 1 percent as land 24
> Heights: 14 hills of up to 7 steps, more on larger maps
> Forests: snow forest of 10 percent in 14 clumps on snow
> Ground: med water of 40 percent in 10 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins all players; on it water becomes ice, med water becomes ice, deep water becomes ice
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 10 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
> Far resources: 5 relics, 4 gold for each player, 3 gold in each of 3 groups, 2 groups of 4 stone, 8 gold on land 20
> Wild things: 4 outpost for each player, 12 to 14 tiles from the town; 2 wolves for each player, 30 to 40 tiles from the town; 2 snowpine trees for each player, 4 to 5 tiles from the town; 3 snowpine trees for each player, 6 to 8 tiles from the town; 6 hawks, more on larger maps; 2 wolves in each of 3 groups, more on larger maps, 40 to 120 tiles from the town
>
> Already on the map: the ground is WATER, SNOW, MED_WATER, DEEP_WATER, ICE, SNOW_FOREST, GRASS_SNOW, GRASS. Lands with numbers: 20, 23, 24.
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
> create_object SEA_ROCKS_1 {
> 	number_of_objects 12
> 	terrain_to_place_on DLC_NEWSHALLOW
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
> create_object HAWK {
>    number_of_objects 1
>    set_scaling_to_map_size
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
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 4 outpost for each player, 12 to 14 tiles from the town; 2 wolves for each player, 30 to 40 tiles from the town; 2 snowpine trees for each player, 4 to 5 tiles from the town; 3 snowpine trees for each player, 6 to 8 tiles from the town; 6 hawks, more on larger maps; 2 wolves in each of 3 groups, more on larger maps, 40 to 120 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 4 outpost for each player, 12 to 14 tiles from the town */
create_object OUTPOST {
  number_of_objects 4
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 14
  temp_min_distance_group_placement 8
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

/* 2 snowpine trees for each player, 4 to 5 tiles from the town */
create_object SNOWPINETREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

/* 3 snowpine trees for each player, 6 to 8 tiles from the town */
create_object SNOWPINETREE {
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

/* 2 wolves in each of 3 groups, more on larger maps, 40 to 120 tiles from the town */
create_object WOLF {
  number_of_groups 3
  set_loose_grouping
  number_of_objects 2
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players 40
  max_distance_to_players 120
}
```

---

### 83

> **They ask:** We build a map script together, part by part. The wish: Grass and bamboo, water in the way but shallow enough to cross, small rich islands.
>
> The plan:
> Theme: Bamboo country cut by shallow seas
> Players: in a circle
> Lands: grass everywhere; one grass land of 25 percent for each player; a water land of 10 percent; another a water land of 10 percent; a water land of 22 percent
> Heights: 14 hills of up to 7 steps on grass, more on larger maps
> Forests: pine forest of 7 percent in 7 clumps
> Ground: med water of 30 percent in 15 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 25 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins the members of each team; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 4 gold for each player, 5 relics
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 pine trees for each player, 4 to 6 tiles from the town; 20 pine trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps
>
> Already on the map: the ground is GRASS, WATER, PINE_FOREST, MED_WATER, DEEP_WATER, GRASS3, DIRT3.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object RELIC {
> 	number_of_objects 1
> 	min_distance_group_placement 1
> 	temp_min_distance_group_placement 20
> 	terrain_to_place_on SHALLOW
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player, 5 relics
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
  min_distance_to_players 35
  max_distance_to_players 50
  min_distance_group_placement 20
  max_distance_to_other_zones 7
}

/* 5 relics */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
```

---

### 84

> **They ask:** We build a map script together, part by part. The wish: The river dried up. Sand everywhere, only puddles left, and jaguars.
>
> The plan:
> Theme: A riverbed after the water has gone
> Players: in a circle
> Lands: beach everywhere; one dirt land of 22 percent for each player
> Heights: 32 hills of up to 7 steps on beach
> Forests: jungle of 12 percent in 24 clumps on dirt
> Ground: dirt of 50 percent in 32 clumps on beach, water of 2 percent in 12 clumps on beach
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 turkeys for each player, 9 to 11 tiles from the town
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 12 to 16 tiles from the town; 2 turkeys for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 1 boar for each player, 13 to 15 tiles from the town; 3 deer for each player, 22 to 25 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 2 jaguars, more with more players, 40 to 50 tiles from the town; 2 palm forest trees for each player, 4 to 5 tiles from the town; 2 palm forest trees for each player; 10 shore fish, more on larger maps
>
> Already on the map: the ground is BEACH, DIRT, JUNGLE, WATER.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, at least 25 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 25
}
```

---

### 85

> **They ask:** We build a map script together, part by part. The wish: Pine islands for 2v2, partners joined by land, salmon in the sea
>
> The plan:
> Theme: Cold green islands, a causeway for each alliance
> Players: in a circle
> Lands: water everywhere; one grass 2 land of 45 percent for every player
> Heights: 14 hills of up to 7 steps on grass 2, more on larger maps
> Forests: pine forest of 8 percent in 8 clumps on grass 2
> Ground: med water of 40 percent in 10 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins the members of each team; on it grass becomes road 2, grass 2 becomes road 2, grass 3 becomes road 2, grass snow becomes road 2, dirt snow becomes road 2, snow becomes road 2
> Town: one Town Center, one scout, the usual villagers, 5 sheep for each player
> Near resources: 3 sheep for each player, 12 to 30 tiles from the town; 7 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 12 to 22 tiles from the town; 7 berries for each player, 8 to 18 tiles from the town; 3 gold for each player, 12 to 16 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town
> Far resources: 4 relics, each apart, at least 25 tiles from the towns
> Wild things: 20 pine trees, more on larger maps; 2 pine trees for each player; 3 pine trees for each player; 15 salmon, more on larger maps; 10 snapper, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS2, MED_WATER, DEEP_WATER, PINE_FOREST, GRASS3, FOREST, DIRT3, GRASS.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object BOAR {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 9
>   max_distance_to_players 12
> }
> ```
> ```rms
> create_object DEER {
>   number_of_objects 4
>   set_loose_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 14
>   max_distance_to_players 24
> }
> ```
> ```rms
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 10
>   max_distance_to_players 12
> }
> ```
> ```rms
> create_object STONE {
> 	number_of_objects 2
> 	number_of_groups 2
> 	set_scaling_to_map_size
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_group_placement 4
> 	max_distance_to_other_zones 2
> 	place_on_specific_land_id 1
> 	temp_min_distance_group_placement 8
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 3 sheep for each player, 12 to 30 tiles from the town; 7 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 12 to 22 tiles from the town; 7 berries for each player, 8 to 18 tiles from the town; 3 gold for each player, 12 to 16 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 3 sheep for each player, 12 to 30 tiles from the town */
create_object SHEEP {
  number_of_objects 3
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 30
}

/* 7 deer for each player, 10 to 22 tiles from the town */
create_object DEER {
  number_of_objects 7
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 22
}

/* 1 boar for each player, 12 to 22 tiles from the town */
create_object BOAR {
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 22
}

/* 7 berries for each player, 8 to 18 tiles from the town */
create_object FORAGE {
  number_of_objects 7
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 18
  min_distance_group_placement 6
  max_distance_to_other_zones 7
}

/* 3 gold for each player, 12 to 16 tiles from the town */
create_object GOLD {
  number_of_objects 3
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

/* 4 stone for each player, 14 to 18 tiles from the town */
create_object STONE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}
```

---

### 86

> **They ask:** We build a map script together, part by part. The wish: A map with water everywhere and 1 dorado.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; a water land of 80 percent
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: med water of 40 percent in 10 clumps on water, deep water of 20 percent in 10 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 10 dorado, more on larger maps
>
> Already on the map: the ground is WATER, DIRT, MED_WATER, DEEP_WATER, DESERT, GRASS, PALM_DESERT.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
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

/* 4 gold for each player, 25 to 35 tiles from the town */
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

/* 3 groups of 3 gold, at least 40 tiles from the towns */
create_object GOLD {
  number_of_groups 3
  number_of_objects 3
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
}

/* 4 stone in each of 2 groups, at least 40 tiles from the towns */
create_object STONE {
  number_of_groups 2
  number_of_objects 4
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
}
```

---

[Next page](part_v1_07.md)
