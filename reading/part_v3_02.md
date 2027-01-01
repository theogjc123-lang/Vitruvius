# More parts of real maps, page 2 of 11

### 15

> **They ask:** We build a map script together, part by part. The wish: I would like 10 hills of up to 4 steps on grass and grass everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one leaves land of 16 percent for every player; a forest land of 90 percent
> Heights: 10 hills of up to 4 steps on grass, more on larger maps
> Forests: pine forest of 4 percent in 8 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 7 gold for each player
> Far resources: 4 gold for each player, 24 to 32 tiles from the town; 2 groups of 3 gold on grass, more on larger maps, at least 40 tiles from the towns; 3 stone on grass, more on larger maps, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 pine trees for each player; 3 pine trees for each player; 30 pine trees, more on larger maps; 3 wolves, each apart, more on larger maps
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
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass everywhere; one leaves land of 16 percent for every player; a forest land of 90 percent
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass everywhere */
base_terrain GRASS

/* one leaves land of 16 percent for every player */
create_player_lands {
  terrain_type LEAVES
  land_percent 16
  base_size 12
  top_border 18
  bottom_border 18
  left_border 18
  right_border 18
  clumping_factor 15
  other_zone_avoidance_distance 16
}

/* a forest land of 90 percent */
create_land {
  terrain_type FOREST
  land_percent 90
  top_border 20
  bottom_border 20
  right_border 20
  left_border 20
  clumping_factor 15
  other_zone_avoidance_distance 0
  zone 52
}
```

---

### 16

> **They ask:** We build a map script together, part by part. The wish: Make me a map with jungle of 12 percent in 20 clumps on grass 2 and 5 relics, please.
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
> Already on the map: the ground is DIRT, WATER, GRASS, GRASS2, GRASS3.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: jungle of 12 percent in 20 clumps on grass 2, forest of 5 percent in 8 clumps on grass 3
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* jungle of 12 percent in 20 clumps on grass 2 */
create_terrain JUNGLE {
  base_terrain GRASS2
  number_of_clumps 20
  spacing_to_other_terrain_types 3
  land_percent 12
  set_scale_by_groups
  clumping_factor 25
}

/* forest of 5 percent in 8 clumps on grass 3 */
create_terrain FOREST {
  base_terrain GRASS3
  number_of_clumps 8
  spacing_to_other_terrain_types 7
  land_percent 5
  set_scale_by_groups
}
```

---

### 17

> **They ask:** We build a map script together, part by part. The wish: something with palm desert of 12 percent in 24 clumps on dirt and 32 hills of up to 2 steps on dirt
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 32 hills of up to 2 steps on dirt, more on larger maps
> Forests: palm desert of 12 percent in 24 clumps on dirt
> Ground: desert of 12 percent in 24 clumps on dirt, grass 3 of 8 percent in 18 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 3 relics, each apart, at least 25 tiles from the towns
> Wild things: 4 hawks; 6 macaw; 10 dorado, more on larger maps; 10 tuna, more on larger maps; 10 snapper, more on larger maps; 4 marlin 2, more on larger maps
>
> Already on the map: the ground is DIRT, WATER, PALM_DESERT.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: desert of 12 percent in 24 clumps on dirt, grass 3 of 8 percent in 18 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* desert of 12 percent in 24 clumps on dirt */
create_terrain DESERT {
  base_terrain DIRT
  land_percent 12
  number_of_clumps 24
  set_scale_by_groups
}

/* grass 3 of 8 percent in 18 clumps on dirt */
create_terrain GRASS3 {
  base_terrain DIRT
  land_percent 8
  number_of_clumps 18 set_Scale_by_groups
}
```

---

### 18

> **They ask:** We build a map script together, part by part. The wish: something with 35 shore fish and water everywhere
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
> Already on the map: the ground is WATER, GRASS, MED_WATER, FOREST. Lands with numbers: 20, 21.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 35 shore fish, more on larger maps; 36 tuna on med water, more on larger maps; 16 marlin 1 on med water, more on larger maps; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 35 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 35
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 4
  min_distance_group_placement 2
}

/* 36 tuna on med water, more on larger maps */
create_object TUNA {
  number_of_objects 36
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 5
  min_distance_group_placement 2
  terrain_to_place_on MED_WATER
}

/* 16 marlin 1 on med water, more on larger maps */
create_object MARLIN1 {
  number_of_objects 16
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 6
  min_distance_group_placement 2
  terrain_to_place_on MED_WATER
}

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
```

---

### 19

> **They ask:** We build a map script together, part by part. The wish: A map with palm desert of 5 percent in 100 clumps on desert and desert everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: desert everywhere; one desert land of 50 percent for every player; a grass 2 land of 25 percent as land 3
> Heights: a few gentle hills
> Forests: palm desert of 5 percent in 100 clumps on desert, jungle of 3 percent in 20 clumps on grass 2
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 5 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 12 to 22 tiles from the town; 10 berries for each player, 8 to 18 tiles from the town; 4 gold for each player, 12 to 16 tiles from the town; 1 stone mine for each player, 14 to 18 tiles from the town
> Far resources: 5 relics, each apart
> Wild things: 1 outpost for each player; 1 archery range for each player; 6 hawks; 6 macaw; 2 jaguars for each player; 2 jaguars, each apart, more on larger maps
>
> Already on the map: the ground is DESERT, GRASS2, PALM_DESERT, JUNGLE, WATER. Lands with numbers: 3.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 1 outpost for each player; 1 archery range for each player; 6 hawks; 6 macaw; 2 jaguars for each player; 2 jaguars, each apart, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 outpost for each player */
create_object OUTPOST {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 15
  min_distance_group_placement 3
}

/* 1 archery range for each player */
create_object ARCHERY_RANGE {
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 14
}

/* 6 hawks */
create_object HAWK {
  number_of_objects 6
}

/* 6 macaw */
create_object MACAW {
  number_of_objects 6
}

/* 2 jaguars for each player */
create_object JAGUAR {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players 30
  max_distance_to_players 40
}

/* 2 jaguars, each apart, more on larger maps */
create_object JAGUAR {
  number_of_groups 2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players 40
  max_distance_to_players 120
}
```

---

### 20

> **They ask:** We build a map script together, part by part. The wish: I would like 5 relics and 2 wolves for each player.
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
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 12 to 16 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town; 4 deer for each player, 18 to 24 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 100 tuna, more on larger maps; 20 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, MED_WATER, DEEP_WATER.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 wolves for each player, 30 to 40 tiles from the town; 100 tuna, more on larger maps; 20 shore fish, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 wolves for each player, 30 to 40 tiles from the town */
create_object WOLF {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 30
  max_distance_to_players 40
}

/* 100 tuna, more on larger maps */
create_object TUNA {
  number_of_objects 100
  set_gaia_object_only
  temp_min_distance_group_placement 5
  set_scaling_to_map_size
}

/* 20 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 20
  set_gaia_object_only
  temp_min_distance_group_placement 7
  set_scaling_to_map_size
}
```

---

### 21

> **They ask:** We build a map script together, part by part. The wish: A map with pine forest of 3 percent in 5 clumps on grass and 7 relics.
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
> Already on the map: the ground is DIRT3, GRASS, GRASS3.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: pine forest of 3 percent in 5 clumps on grass, jungle of 5 percent in 9 clumps on dirt 3, forest of 4 percent in 7 clumps on grass 3
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* pine forest of 3 percent in 5 clumps on grass */
create_terrain PINE_FOREST {
  base_terrain GRASS
  spacing_to_other_terrain_types 1
  land_percent 3
  number_of_clumps 5
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* jungle of 5 percent in 9 clumps on dirt 3 */
create_terrain JUNGLE {
  base_terrain DIRT3
  land_percent 5
  number_of_clumps 9
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* forest of 4 percent in 7 clumps on grass 3 */
create_terrain FOREST {
  base_terrain GRASS3
  land_percent 4
  number_of_clumps 7
  spacing_to_other_terrain_types 2
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 22

> **They ask:** We build a map script together, part by part. The wish: I would like 1 hunting wolf for each player and pine forest of 5 percent in 40 clumps on leaves.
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
> create_object HUNTING_WOLF {
> 	number_of_objects 4
> 	place_on_specific_land_id 2
> 	find_closest
> 	max_distance_to_players 8
> 	set_circular_placement
> 	set_gaia_object_only
> 	set_gaia_unconvertible
> 	temp_min_distance_group_placement 2
> 	min_distance_group_placement 1
> 	avoid_forest_zone 2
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 1 hunting wolf for each player, 7 to 9 tiles from the town; 6 oak trees for each player, 3 to 9 tiles from the town; 7 hawks, more on larger maps; 7 oak trees in each of 70 groups on leaves, more on larger maps, at least 12 tiles from the towns; 21 shore fish, more on larger maps; 12 salmon, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 hunting wolf for each player, 7 to 9 tiles from the town */
create_object HUNTING_WOLF {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}

/* 6 oak trees for each player, 3 to 9 tiles from the town */
create_object OAKTREE {
  number_of_objects 6
  min_distance_to_players 3
  max_distance_to_players 9
  set_place_for_every_player
  set_gaia_object_only
}

/* 7 hawks, more on larger maps */
create_object HAWK {
  number_of_objects 7
  set_scaling_to_map_size
}

/* 7 oak trees in each of 70 groups on leaves, more on larger maps, at least 12 tiles from the towns */
create_object OAKTREE {
  number_of_groups 70
  number_of_objects 7
  set_loose_grouping
  min_distance_group_placement 2
  set_gaia_object_only
  min_distance_to_players 12
  terrain_to_place_on LEAVES
  set_scaling_to_map_size
}

/* 21 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 21
  set_gaia_object_only
  min_distance_group_placement 2
  set_scaling_to_map_size
}

/* 12 salmon, more on larger maps */
create_object SALMON {
  number_of_objects 12
  set_gaia_object_only
  min_distance_group_placement 1
  set_scaling_to_map_size
}
```

---

### 23

> **They ask:** We build a map script together, part by part. The wish: something with grass everywhere and 2 relics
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
> Already on the map: the ground is GRASS, GRASS3.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: dirt 3 of 8 percent in 34 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* dirt 3 of 8 percent in 34 clumps on grass */
create_terrain DIRT3 {
  base_terrain GRASS
  set_avoid_player_start_areas
  land_percent 8
  number_of_clumps 34
  set_scale_by_groups
}
```

---

### 24

> **They ask:** We build a map script together, part by part. The wish: I would like grass 2 everywhere and pine forest of 9 percent in 10 clumps on grass 2.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass 2 everywhere; one grass land of 5 percent for every player
> Heights: a few gentle hills
> Forests: pine forest of 9 percent in 10 clumps on grass 2, forest of 1 percent in 5 clumps on grass
> Ground: water of 5 percent in 6 clumps on grass 2, another water of 5 percent in 6 clumps on grass 2, another water of 5 percent in 6 clumps on grass 2, another water of 5 percent in 6 clumps on grass 2, another water of 5 percent in 6 clumps on grass 2
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 12 to 22 tiles from the town; 6 gold in each of 2 groups for each player, 12 to 18 tiles from the town; 4 stone in each of 2 groups for each player, 12 to 18 tiles from the town; 6 berries for each player, 8 to 18 tiles from the town
> Far resources: 5 gold in each of 5 groups, at least 30 tiles from the towns; 5 stone in each of 4 groups, at least 30 tiles from the towns; 5 relics, each apart, at least 25 tiles from the towns
> Wild things: 2 oak trees for each player; 3 oak trees for each player; 19 dorado, more on larger maps; 1 tuna; 1 snapper; 6 marlin 2, more on larger maps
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
> From the map GigaRandom(Standard):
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass 2 everywhere; one grass land of 5 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass 2 everywhere */
base_terrain GRASS2

/* one grass land of 5 percent for every player */
create_player_lands {
  terrain_type GRASS
  land_percent 5
  base_size 14
  other_zone_avoidance_distance 7
  clumping_factor 15
  border_fuzziness 10
  set_zone_by_team
}
```

---

### 25

> **They ask:** We build a map script together, part by part. The wish: I would like 4 gold for each player and forest of 6 percent in 9 clumps on grass.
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

### 26

> **They ask:** We build a map script together, part by part. The wish: Make me a map with palm desert of 7 percent in 9 clumps on desert and 4 gold for each player, please.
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
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 5 relics, at least 25 tiles from the towns; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 20 palm trees on dirt, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps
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

### 27

> **They ask:** We build a map script together, part by part. The wish: A map with 15 hills of up to 3 steps on grass and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 15 hills of up to 3 steps on grass, more on larger maps
> Forests: forest of 7 percent in 14 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 groups of 2 sheep for each player, 14 to 21 tiles from the town; 4 deer for each player, 16 to 19 tiles from the town; 1 boar for each player, 14 to 17 tiles from the town; 5 berries for each player, 10 to 12 tiles from the town; 7 gold in each of 2 groups for each player, 12 to 16 tiles from the town; 5 stone in each of 2 groups for each player, 14 to 18 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 2 groups of 3 gold, more on larger maps, at least 36 tiles from the towns; 3 stone, more on larger maps, at least 36 tiles from the towns
> Wild things: 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 25 shore fish, more on larger maps; 20 salmon on med water, more on larger maps
>
> Already on the map: the ground is LEAVES, WATER, GRASS, FOREST, MED_WATER.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, at least 25 tiles from the towns; 2 groups of 3 gold, more on larger maps, at least 36 tiles from the towns; 3 stone, more on larger maps, at least 36 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  min_distance_group_placement 5
  temp_min_distance_group_placement 20
}

/* 2 groups of 3 gold, more on larger maps, at least 36 tiles from the towns */
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 36
  set_scaling_to_map_size
  temp_min_distance_group_placement 22
  min_distance_group_placement 10
}

/* 3 stone, more on larger maps, at least 36 tiles from the towns */
create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 36
  set_scaling_to_map_size
  temp_min_distance_group_placement 26
  min_distance_group_placement 10
}
```

---

### 28

> **They ask:** We build a map script together, part by part. The wish: something with 4 groups of 4 gold and grass 3 everywhere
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass 3 everywhere; one grass 2 land of 10 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass 3 everywhere */
base_terrain GRASS3

/* one grass 2 land of 10 percent for each player */
create_player_lands {
  terrain_type GRASS2
  land_percent 10
  top_border 8
  bottom_border 8
  left_border 8
  right_border 8
  base_size 12
}
```

---

### 29

> **They ask:** We build a map script together, part by part. The wish: A map with forest of 7 percent in 15 clumps on grass and 35 shore fish.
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
> Already on the map: the ground is WATER, GRASS, MED_WATER, FOREST. Lands with numbers: 20, 21.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, at least 25 tiles from the towns; 4 gold on land 20; 4 stone on land 20; 4 gold on land 21; 4 stone on land 21
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  min_distance_group_placement 5
  temp_min_distance_group_placement 20
}

/* 4 gold on land 20 */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 20
  min_distance_group_placement 4
}

/* 4 stone on land 20 */
create_object STONE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 20
  min_distance_group_placement 4
}

/* 4 gold on land 21 */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 21
  min_distance_group_placement 4
}

/* 4 stone on land 21 */
create_object STONE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 21
  min_distance_group_placement 4
}
```

---

[Next page](part_v3_03.md)
