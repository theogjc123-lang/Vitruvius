# The workshop: from the plan to a part of the map, page 17 of 29

### 223

> **They ask:** We build a map script together, part by part. The wish: Plain grass and pines, good for a serious 1v1, no gimmicks.
>
> The plan:
> Theme: Honest grassland for a duel
> Players: in a circle
> Lands: grass everywhere; one grass 2 land of 55 percent for every player
> Heights: 15 hills of up to 7 steps on grass 2, more on larger maps
> Forests: pine forest of 6 percent in 15 clumps on grass 2
> Ground: med water of 10 percent in 8 clumps on water
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 4 gold for each player; 3 groups of 3 gold; 2 groups of 4 stone; 3 relics, each apart
> Wild things: 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 2 wolves for each player, 30 to 40 tiles from the town
>
> Already on the map: the ground is GRASS, JUNGLE, WATER, GRASS2.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: pine forest of 6 percent in 15 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* pine forest of 6 percent in 15 clumps on grass 2 */
create_terrain PINE_FOREST {
  base_terrain GRASS2
  land_percent 6
  number_of_clumps 15
  clumping_factor 15
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 224

> **They ask:** We build a map script together, part by part. The wish: A map with grass 2 everywhere and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass 2 everywhere; one grass 2 land of 5 percent for each player
> Heights: a few gentle hills
> Forests: jungle of 13 percent in 32 clumps on grass 2
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, 4 gold for each player, 3 groups of 3 gold, 4 stone in each of 2 groups
> Wild things: 3 hawks; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS2, WATER, JUNGLE, MED_WATER.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, 4 gold for each player, 3 groups of 3 gold, 4 stone in each of 2 groups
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

/* 3 groups of 3 gold */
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

/* 4 stone in each of 2 groups */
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

### 225

> **They ask:** We build a map script together, part by part. The wish: A map with jungle of 12 percent in 24 clumps on grass and 5 relics on grass.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: jungle of 12 percent in 24 clumps on grass
> Ground: beach of 10 percent in 100 clumps on water, water of 2 percent in 32 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 turkeys for each player, 9 to 11 tiles from the town
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 12 to 16 tiles from the town; 2 turkeys in each of 2 groups for each player, 14 to 30 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town; 4 deer for each player, 18 to 24 tiles from the town
> Far resources: 5 relics on grass, at least 25 tiles from the towns
> Wild things: 6 hawks; 6 macaw; 2 jaguars, more with more players, 30 to 40 tiles from the town; 2 palm forest trees for each player, 4 to 5 tiles from the town; 3 palm forest trees for each player, 6 to 8 tiles from the town; 100 snapper, more on larger maps
>
> Already on the map: the ground is WATER, BEACH, JUNGLE.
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
> create_object BOAR {
>   number_of_groups 2
>   number_of_objects 1
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 14
>   max_distance_to_players 20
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 12 to 16 tiles from the town; 2 turkeys in each of 2 groups for each player, 14 to 30 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town; 4 deer for each player, 18 to 24 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 7 gold for each player, 12 to 16 tiles from the town */
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

/* 5 stone for each player, 12 to 16 tiles from the town */
create_object STONE {
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

/* 2 turkeys in each of 2 groups for each player, 14 to 30 tiles from the town */
create_object TURKEY {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}

/* 6 berries for each player, 10 to 12 tiles from the town */
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
}

/* 2 boars for each player, 16 to 22 tiles from the town */
create_object BOAR {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 22
}

/* 4 deer for each player, 18 to 24 tiles from the town */
create_object DEER {
  number_of_objects 4
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 18
  max_distance_to_players 24
}
```

---

### 226

> **They ask:** We build a map script together, part by part. The wish: Dry country with palms. I want to fight early, so give us barracks already built.
>
> The plan:
> Theme: Dry ground, and barracks standing from the first day
> Players: in a circle
> Lands: grass 2 everywhere; one dirt land of 85 percent for each player
> Heights: 5 hills of up to 5 steps, more on larger maps; 10 hills of up to 3 steps, more on larger maps
> Forests: palm desert of 9 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on grass
> Ground: desert of 8 percent in 14 clumps on dirt, dirt 3 of 2 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town
> Near resources: 6 berries for each player, 7 gold for each player, 5 stone for each player, 2 boars for each player
> Far resources: 5 relics, 4 gold for each player, 3 gold in each of 3 groups, 2 groups of 4 stone
> Wild things: 1 barracks for each player, 8 to 14 tiles from the town; 3 palm trees for each player, 8 to 10 tiles from the town; 30 palm trees, more on larger maps; 2 wolves for each player, 30 to 40 tiles from the town; 6 hawks, more on larger maps; 5 dorado, more on larger maps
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
> From the map ES@Canals_v2:
> ```rms
> <LAND_GENERATION>
> base_terrain PALM_DESERT
>
> create_player_lands
> {
>   terrain_type                     GRASS2
>   land_percent                     8
>   base_size                        9
> }
>
> create_land
> {
>   terrain_type                     GRASS
>   land_percent                   90
>   left_border                    8
>   top_border                     8
>   right_border                   8
>   bottom_border                  8
> }
>
>
> /* ****************************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass 2 everywhere; one dirt land of 85 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass 2 everywhere */
base_terrain GRASS2

/* one dirt land of 85 percent for each player */
create_player_lands {
  terrain_type DIRT
  land_percent 85
  base_size 9
  border_fuzziness 15
  zone 1
  other_zone_avoidance_distance 7
}
```

---

### 227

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
> Already on the map: the ground is BEACH, DIRT.
>
> The words of `<ELEVATION_GENERATION>`:
> - `create_elevation` may hold: base_terrain TYPE; number_of_clumps N; set_scale_by_size; set_scale_by_groups; spacing N; enable_balanced_elevation
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map ZN@Eye:
> ```rms
> <ELEVATION_GENERATION>
> /* required for base elevation to work */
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 32 hills of up to 7 steps on beach
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 32 hills of up to 7 steps on beach */
create_elevation 7 {
  base_terrain BEACH
  number_of_tiles 3600
  number_of_clumps 32
}
```

---

### 228

> **They ask:** We build a map script together, part by part. The wish: Desert oasis in a palm wood, only two relics, and give everyone a stable so it's all about horses
>
> The plan:
> Theme: Horsemen around a wooded oasis
> Players: in a circle
> Lands: dirt everywhere; a palm desert land of 60 percent; a water land of 5 percent; one dirt land of 30 percent for each player
> Heights: 14 hills of up to 7 steps, more on larger maps
> Forests: palm desert of 3 percent in 12 clumps on dirt
> Ground: med water of 2 percent in 3 clumps on water, deep water of 1 percent in 6 clumps on med water, grass of 4 percent in 8 clumps on dirt, desert of 5 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; one scout, 7 to 9 tiles from the town; the usual villagers; 7 sheep for each player, 2 to 12 tiles from the town
> Near resources: 2 sheep for each player, 5 deer for each player, 1 boar for each player, 2 berries for each player, 5 gold for each player, 3 stone for each player
> Far resources: 2 relics, each apart
> Wild things: 6 hawks; 6 macaw; 1 stable for each player; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps
>
> Already on the map: the ground is DIRT, PALM_DESERT, WATER, MED_WATER, DEEP_WATER, GRASS, DESERT, GRASS3.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> ```
> ```rms
> create_object SCYTHIAN_SCOUT {
> 	set_place_for_every_player
> 	max_distance_to_players 1
> }
> ```
> ```rms
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 9
> }
> ```
> ```rms
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 7
> }
> ```
> ```rms
> create_object VILLAGER_HUNTER_F  {
> 	set_place_for_every_player
> 	terrain_to_place_on SNOW
> 	max_distance_to_players 0
> 	second_object OUTPOST
> }
> ```
>
> Now write part 7 of 10 and nothing else: what every player begins with: TOWN_CENTER, VILLAGER, SCOUT, then SHEEP near the town. The plan says: one Town Center; one scout, 7 to 9 tiles from the town; the usual villagers; 7 sheep for each player, 2 to 12 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the Town Center */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* one Town Center */
create_object TOWN_CENTER {
  set_place_for_every_player
  group_placement_radius 18
  min_distance_to_players 0
  max_distance_to_players 0
}

/* one scout, 7 to 9 tiles from the town */
create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}

/* the usual villagers */
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

/* 7 sheep for each player, 2 to 12 tiles from the town */
create_object SHEEP {
  number_of_objects 7
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 2
  max_distance_to_players 12
}
```

---

### 229

> **They ask:** We build a map script together, part by part. The wish: A map with grass 2 everywhere and 5 gold in each of 2 groups for each player on grass 3.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass 2 everywhere; one forest land of 5 percent for every player
> Heights: a few gentle hills
> Forests: palm desert of 11 tiles in 11 clumps on desert, palm desert of 5 tiles in 8 clumps on desert, forest of 1 percent in 33 clumps on grass 2, forest of 4 percent in 19 clumps on grass 3
> Ground: dirt 3 of 2 percent in 33 clumps on forest, dirt 3 of 2 percent in 20 clumps on forest, another dirt 3 of 2 percent in 20 clumps on forest, dirt 3 of 3 percent in 20 clumps on forest, dirt of 1 percent in 5 clumps on dirt 3
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout on grass, 2 sheep in each of 2 groups for each player on dirt 3
> Near resources: 5 berries for each player on dirt, 5 gold for each player on dirt, 4 stone for each player
> Far resources: 5 gold in each of 2 groups for each player on grass 3, 29 to 45 tiles from the town; 2 groups of 4 stone for each player on grass 3, 29 to 45 tiles from the town; 4 gold for each player on grass 3, 51 to 57 tiles from the town; 3 stone for each player on grass 3, 53 to 59 tiles from the town; 5 relics, at least 25 tiles from the towns
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS2, FOREST, DIRT3.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: dirt 3 of 2 percent in 33 clumps on forest, dirt 3 of 2 percent in 20 clumps on forest, another dirt 3 of 2 percent in 20 clumps on forest, dirt 3 of 3 percent in 20 clumps on forest, dirt of 1 percent in 5 clumps on dirt 3
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* dirt 3 of 2 percent in 33 clumps on forest */
create_terrain DIRT3 {
  base_terrain FOREST
  spacing_to_other_terrain_types 35
  land_percent 2
  number_of_clumps 33
  clumping_factor 15
}

/* dirt 3 of 2 percent in 20 clumps on forest */
create_terrain DIRT3 {
  base_terrain FOREST
  spacing_to_other_terrain_types 26
  land_percent 2
  number_of_clumps 20
  clumping_factor 25
}

/* another dirt 3 of 2 percent in 20 clumps on forest */
create_terrain DIRT3 {
  base_terrain FOREST
  spacing_to_other_terrain_types 23
  land_percent 2
  number_of_clumps 20
  clumping_factor 25
}

/* dirt 3 of 3 percent in 20 clumps on forest */
create_terrain DIRT3 {
  base_terrain FOREST
  spacing_to_other_terrain_types 22
  land_percent 3
  number_of_clumps 20
  clumping_factor 25
}

/* dirt of 1 percent in 5 clumps on dirt 3 */
create_terrain DIRT {
  base_terrain DIRT3
  spacing_to_other_terrain_types 5
  land_percent 1
  number_of_clumps 5
  clumping_factor 25
}
```

---

### 230

> **They ask:** We build a map script together, part by part. The wish: something with pine forest of 7 percent in 10 clumps on grass 2 and 30 pine trees
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; a grass 2 land of 10 percent; one grass 2 land of 50 percent for each player
> Heights: 14 hills of up to 7 steps on grass 2, more on larger maps
> Forests: pine forest of 7 percent in 10 clumps on grass 2
> Ground: med water of 40 percent in 3 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 5 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: 30 pine trees, more on larger maps; 25 fish, more on larger maps; 15 salmon, more on larger maps; 10 snapper, more on larger maps; 25 shore fish, more on larger maps; 5 marlin 1, each apart, more on larger maps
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; a grass 2 land of 10 percent; one grass 2 land of 50 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* a grass 2 land of 10 percent */
create_land {
  terrain_type GRASS2
  land_percent 10
  base_size 7
  left_border 25
  right_border 25
  top_border 25
  bottom_border 25
}

/* one grass 2 land of 50 percent for each player */
create_player_lands {
  terrain_type GRASS2
  land_percent 50
  base_size 9
  left_border 8
  right_border 6
  top_border 8
  bottom_border 6
  border_fuzziness 10
  set_zone_randomly
  other_zone_avoidance_distance 5
}
```

---

### 231

> **They ask:** We build a map script together, part by part. The wish: Something calm: grass, pine woods, lakes you can wade through, wolves near the towns.
>
> The plan:
> Theme: Grass and pine between fordable waters
> Players: in a circle
> Lands: forest everywhere; one grass land of 50 percent for each player
> Heights: a few gentle hills
> Forests: forest of 8 percent in 9 clumps
> Ground: med water of 1 percent in 30 clumps on water, deep water of 25 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water, grass 3 of 6 percent in 8 clumps
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 8 gold for each player, 5 stone for each player, 6 berries for each player, 2 sheep in each of 2 groups for each player, 4 deer for each player, 2 boars for each player
> Far resources: 5 gold for each player, 3 gold in each of 3 groups, 2 groups of 4 stone, 5 relics
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 oak trees for each player, 4 to 6 tiles from the town; 20 oak trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps
>
> Already on the map: the ground is FOREST, GRASS, MED_WATER, DEEP_WATER, GRASS3, DIRT3.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> ```
> ```rms
> create_object SCYTHIAN_SCOUT {
> 	set_place_for_every_player
> 	max_distance_to_players 1
> }
> ```
> ```rms
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 9
> }
> ```
> ```rms
> create_object SHEEP {
> 	number_of_objects 3
> 	set_place_for_every_player
> 	temp_min_distance_group_placement 5
> 	find_closest
> 	terrain_to_place_on GRASS2
> }
> ```
> ```rms
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 7
> }
> ```
>
> Now write part 7 of 10 and nothing else: what every player begins with: TOWN_CENTER, VILLAGER, SCOUT, then SHEEP near the town. The plan says: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the Town Center */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* one Town Center */
create_object TOWN_CENTER {
  set_place_for_every_player
  group_placement_radius 18
  min_distance_to_players 0
  max_distance_to_players 0
}

/* the usual villagers */
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

/* one scout, 7 to 9 tiles from the town */
create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}

/* 4 sheep for each player, 10 to 12 tiles from the town */
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
}
```

---

### 232

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 6 relics and 6 hawks, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 25 percent for every player
> Heights: 20 hills of up to 7 steps on dirt, more on larger maps
> Forests: palm desert of 12 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on dirt
> Ground: desert of 10 percent in 16 clumps on dirt, dirt 3 of 2 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 7 gold for each player
> Far resources: 6 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 6 hawks; 5 dorado, more on larger maps; 5 tuna, more on larger maps; 5 snapper, more on larger maps; 3 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is DIRT, PALM_DESERT, DESERT, FOREST, DIRT3, GRASS3.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 6 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 6 relics, each apart, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 1
  number_of_groups 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}

/* 4 gold for each player, 25 to 35 tiles from the town */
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
}

/* 3 gold in each of 3 groups, at least 40 tiles from the towns */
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

/* 2 groups of 4 stone, at least 40 tiles from the towns */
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

### 233

> **They ask:** We build a map script together, part by part. The wish: I would like water everywhere and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; a grass land of 65 percent; one grass 2 land of 15 percent for every player
> Heights: a few gentle hills
> Forests: pine forest of 3 percent in 5 clumps on grass 2, pine forest of 4 percent in 20 clumps on grass
> Ground: med water of 10 percent in 8 clumps on water, med water of 2 percent in 20 clumps on water, deep water of 2 percent in 8 clumps on med water, deep water of 1 percent in 20 clumps on med water, water of 1 percent in 20 clumps on med water
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 5 deer for each player, 10 to 22 tiles from the town; 2 gold for each player, 12 to 18 tiles from the town; 2 stone for each player, 12 to 18 tiles from the town; 6 berries for each player, 8 to 18 tiles from the town
> Far resources: 5 relics, each apart
> Wild things: 2 oak trees for each player; 3 oak trees for each player; 19 dorado, more on larger maps; 1 tuna; 1 snapper; 6 marlin 2, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, GRASS2, PINE_FOREST, MED_WATER, DEEP_WATER.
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 2 sheep for each player, 12 to 30 tiles from the town; 5 deer for each player, 10 to 22 tiles from the town; 2 gold for each player, 12 to 18 tiles from the town; 2 stone for each player, 12 to 18 tiles from the town; 6 berries for each player, 8 to 18 tiles from the town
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

/* 5 deer for each player, 10 to 22 tiles from the town */
create_object DEER {
  number_of_objects 5
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 22
}

/* 2 gold for each player, 12 to 18 tiles from the town */
create_object GOLD {
  number_of_groups 1
  number_of_objects 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 18
  min_distance_group_placement 4
  max_distance_to_other_zones 2
}

/* 2 stone for each player, 12 to 18 tiles from the town */
create_object STONE {
  number_of_groups 1
  number_of_objects 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 18
  min_distance_group_placement 4
  max_distance_to_other_zones 2
}

/* 6 berries for each player, 8 to 18 tiles from the town */
create_object FORAGE {
  number_of_objects 6
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 18
  min_distance_group_placement 6
}
```

---

### 234

> **They ask:** We build a map script together, part by part. The wish: Everyone starts at an oasis and there is nothing but desert between us.
>
> The plan:
> Theme: An oasis for each town, and sand between them
> Players: in a circle
> Lands: desert everywhere; one dirt 2 land of 22 percent for every player; a dirt 3 land of 3 percent; a dirt 3 land of 2 percent; another a dirt 3 land of 2 percent
> Heights: 15 hills of up to 7 steps on desert, more on larger maps
> Forests: palm desert of 4 percent in 2 clumps on desert
> Ground: water of 2 percent in 12 clumps on palm desert, dirt of 12 percent in 4 clumps on desert, dirt of 5 percent in 16 clumps on desert, beach of 3 percent in 15 clumps on desert, quicksand of 3 percent in 15 clumps on desert
> Roads and fords: a way that joins all players; on it jungle becomes leaves
> Town: one Town Center; the usual villagers, 5 to 7 tiles from the town; one scout on dirt 2, 6 to 8 tiles from the town
> Near resources: 5 stone for each player; 4 sheep for each player; 2 groups of 2 goats for each player on dirt 2; 4 gazelles for each player on dirt 2; 2 boars, each apart for each player on dirt 2
> Far resources: 4 gold for each player; 5 relics; 4 gold on desert, more on larger maps; 4 stone on desert, more on larger maps
> Wild things: 2 groups of 6 orangebush for each player, at least 7 tiles from the towns; 2 wolves for each player, 30 to 40 tiles from the town; 2 palm trees for each player, 4 to 6 tiles from the town; 6 vulture, more on larger maps; 2 wolves in each of 6 groups, more on larger maps, at least 40 tiles from the towns; 7 fish, more on larger maps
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
> From the map OASIS_ISLAND:
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands
> {
> 	terrain_type DIRT
> 	land_percent 5
> 	base_size 9
> 	other_zone_avoidance_distance 10
> }
> create_land
> {
> 	terrain_type GRASS
> 	land_percent 100
> 	top_border 32
> 	bottom_border 32
> 	right_border 32
> 	left_border 32
> 	other_zone_avoidance_distance 10
> }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: desert everywhere; one dirt 2 land of 22 percent for every player; a dirt 3 land of 3 percent; a dirt 3 land of 2 percent; another a dirt 3 land of 2 percent
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* desert everywhere */
base_terrain DESERT

/* one dirt 2 land of 22 percent for every player */
create_player_lands {
  terrain_type DIRT2
  land_percent 22
  base_size 9
  border_fuzziness 75
  other_zone_avoidance_distance 14
  clumping_factor 15
  left_border 2
  right_border 2
  top_border 2
  bottom_border 2
}

/* a dirt 3 land of 3 percent */
create_land {
  terrain_type DIRT3
  land_percent 3
  base_size 9
  border_fuzziness 20
  other_zone_avoidance_distance 10
  clumping_factor 12
  zone 2
}

/* a dirt 3 land of 2 percent */
create_land {
  terrain_type DIRT3
  land_percent 2
  base_size 9
  border_fuzziness 20
  other_zone_avoidance_distance 10
  clumping_factor 12
  zone 3
}

/* another a dirt 3 land of 2 percent */
create_land {
  terrain_type DIRT3
  land_percent 2
  base_size 9
  border_fuzziness 20
  other_zone_avoidance_distance 10
  clumping_factor 12
  zone 4
}
```

---

### 235

> **They ask:** We build a map script together, part by part. The wish: scotland! hills, pines, salmon. no monsters needed
>
> The plan:
> Theme: Highland pines and salmon water
> Players: in a circle
> Lands: grass 3 everywhere; one grass 3 land of 15 percent for each player
> Heights: 24 hills of up to 5 steps on grass 3, more on larger maps
> Forests: pine forest of 17 percent in 95 clumps on grass 3
> Ground: dirt 3 of 20 percent in 32 clumps on grass 3
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 7 gold for each player, 5 stone for each player, 2 groups of 2 sheep for each player, 6 berries for each player, 2 boars for each player, 4 deer for each player
> Far resources: 5 relics
> Wild things: 2 wolves for each player; 2 pine forest trees for each player; 3 pine forest trees for each player; 30 salmon, more on larger maps; 20 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS3, WATER, MED_WATER, DEEP_WATER, PINE_FOREST, DIRT3.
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
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 wolves for each player; 2 pine forest trees for each player; 3 pine forest trees for each player; 30 salmon, more on larger maps; 20 shore fish, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 wolves for each player */
create_object WOLF {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 30
  max_distance_to_players 40
}

/* 2 pine forest trees for each player */
create_object PINE_FOREST_TREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

/* 3 pine forest trees for each player */
create_object PINE_FOREST_TREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}

/* 30 salmon, more on larger maps */
create_object SALMON {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 5
  max_distance_to_other_zones 2
}

/* 20 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 20
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 5
}
```

---

### 236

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
> Already on the map: the ground is BEACH, DIRT.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: jungle of 12 percent in 24 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* jungle of 12 percent in 24 clumps on dirt */
create_terrain JUNGLE {
  base_terrain DIRT
  land_percent 12
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 2
}
```

---

[Next page](part_v1_18.md)
