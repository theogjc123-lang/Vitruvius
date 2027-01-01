# The workshop: from the plan to a part of the map, page 2 of 29

### 13

> **They ask:** We build a map script together, part by part. The wish: Mild climate, colourful ground, big patches of different soil, palms and fish. Everybody can reach everybody.
>
> The plan:
> Theme: A patchwork of soils under the palms
> Players: in a circle
> Lands: grass everywhere; one underbrush land of 1200 tiles for every player
> Heights: a few gentle hills
> Forests: jungle of 7 percent in 14 clumps on grass, junglegrass of 8 percent in 30 clumps on grass
> Ground: dirt 2 of 8 percent in 30 clumps on grass, leaves of 8 percent in 30 clumps on grass, underbrush of 8 percent in 30 clumps on grass, dirt mud of 8 percent in 30 clumps on grass
> Roads and fords: a way that joins all players; on it drygrass becomes leaves
> Town: one Town Center; the usual villagers, 5 to 7 tiles from the town; one scout, 6 to 8 tiles from the town
> Near resources: 6 berries for each player, 9 to 13 tiles from the town; 6 gold in each of 2 groups for each player, 10 to 16 tiles from the town; 5 stone for each player, 10 to 16 tiles from the town; 4 turkeys for each player, at least 6 tiles from the towns; 2 javelinas, each apart for each player on mangroveshallow, at least 14 tiles from the towns; 2 groups of 2 turkeys for each player on grass, at least 25 tiles from the towns
> Far resources: 4 gold for each player on grass, 4 stone for each player on grass, 5 relics on grass
> Wild things: 2 palm trees for each player; 3 palm trees for each player; 2 groups of 4 dorado for each player on water; 15 palm trees on grass, more on larger maps; 15 rain trees on grass, more on larger maps; 10 mangrove trees on mangroveshallow, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map ZN@BR_ForestNothing:
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_player_lands
> {
>     terrain_type GRASS
>     number_of_tiles 100
> 	base_size 22
> 	circle_radius 40 0
> }
>
> create_land
> {
> 	terrain_type SNOW_FOREST
> 	number_of_tiles 0
> 	base_size 3
> 	land_position 50 50
> 	land_id 1
> }
>
> /* =================================================================================================== */
> ```
> From the map ZN@RingNothing2:
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands
> {
>     terrain_type GRASS
>     number_of_tiles 0
>     left_border 5
>     right_border 5
>     top_border 5
>     bottom_border 5
> 	base_size 10
> 	circle_radius 40 0
> }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass everywhere; one underbrush land of 1200 tiles for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass everywhere */
base_terrain GRASS

/* one underbrush land of 1200 tiles for every player */
create_player_lands {
  number_of_tiles 1200
  terrain_type UNDERBRUSH
  base_size 14
  circle_radius 30 0
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  other_zone_avoidance_distance 5
  border_fuzziness 0
  clumping_factor 20
}
```

---

### 14

> **They ask:** We build a map script together, part by part. The wish: Could you make several pieces of land with bridges of grass between them, and seas at the sides?
>
> The plan:
> Theme: Lands between the seas, tied by strips of grass
> Players: in a circle
> Lands: water everywhere; a grass land of 18 percent; a grass land of 7 percent as land 23; a grass land of 7 percent as land 24; a grass land of 7 percent as land 26
> Heights: a few gentle hills
> Forests: jungle of 7 percent in 10 clumps on grass
> Ground: dirt of 9 percent in 8 clumps on grass, grass 3 of 2 percent in 24 clumps on grass, med water of 10 percent in 8 clumps on water, med water of 2 percent in 20 clumps on water, deep water of 2 percent in 8 clumps on med water
> Roads and fords: a way that joins all lands; on it water becomes grass, med water becomes grass, deep water becomes grass, beach becomes grass
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 12 to 30 tiles from the town; 4 deer for each player, 10 to 22 tiles from the town; 2 boars, each apart for each player, 12 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
> Far resources: 3 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 6 hawks; 6 macaw; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, JUNGLE. Lands with numbers: 23, 24, 26, 27.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: dirt of 9 percent in 8 clumps on grass, grass 3 of 2 percent in 24 clumps on grass, med water of 10 percent in 8 clumps on water, med water of 2 percent in 20 clumps on water, deep water of 2 percent in 8 clumps on med water
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* dirt of 9 percent in 8 clumps on grass */
create_terrain DIRT {
  base_terrain GRASS
  number_of_clumps 8
  spacing_to_other_terrain_types 0
  land_percent 9
  set_scale_by_size
}

/* grass 3 of 2 percent in 24 clumps on grass */
create_terrain GRASS3 {
  base_terrain GRASS
  number_of_clumps 24
  spacing_to_other_terrain_types 0
  land_percent 2
  set_scale_by_size
}

/* med water of 10 percent in 8 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 8
  spacing_to_other_terrain_types 3
  land_percent 10
}

/* med water of 2 percent in 20 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 20
  spacing_to_other_terrain_types 3
  land_percent 2
}

/* deep water of 2 percent in 8 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 8
  spacing_to_other_terrain_types 3
  land_percent 2
}
```

---

### 15

> **They ask:** We build a map script together, part by part. The wish: something with 2 palm trees for each player and 5 relics
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; a leaves land of 50 percent; one grass land of 20 percent for every player
> Heights: 50 hills of up to 3 steps, more on larger maps
> Forests: bamboo of 3 percent in 6 clumps on grass, bamboo of 5 percent in 15 clumps on leaves
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins the members of each team; on it water becomes shallow, med water becomes shallow
> Town: one Town Center; the usual villagers; one scout; 4 sheep, each apart for each player, 2 to 4 tiles from the town
> Near resources: 6 berries for each player on grass 2, 8 to 12 tiles from the town; 2 boars for each player, 15 to 20 tiles from the town; 2 sheep in each of 2 groups for each player on grass 2, 10 to 20 tiles from the town; 5 gold for each player on grass 2, 9 to 15 tiles from the town; 5 stone for each player on grass 2, 9 to 18 tiles from the town; 4 deer for each player, 18 to 25 tiles from the town
> Far resources: 5 relics
> Wild things: 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town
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
> From the map NC_XMAS_TREE:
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; a leaves land of 50 percent; one grass land of 20 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* a leaves land of 50 percent */
create_land {
  terrain_type LEAVES
  left_border 15
  right_border 15
  bottom_border 15
  top_border 15
  land_percent 50
  clumping_factor 100
  border_fuzziness 8
  other_zone_avoidance_distance 8
}

/* one grass land of 20 percent for every player */
create_player_lands {
  terrain_type GRASS
  land_percent 20
  base_size 13
  other_zone_avoidance_distance 25
  clumping_factor 100
  border_fuzziness 100
}
```

---

### 16

> **They ask:** We build a map script together, part by part. The wish: A map with 3 macaw and pine forest of 10 percent in 100 clumps on dirt 3.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: pine forest of 10 percent in 100 clumps on dirt 3, forest of 6 percent in 350 clumps on grass 3
> Ground: shallow of 5 percent in 100 clumps on water
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 5 sheep for each player, 6 to 8 tiles from the town
> Near resources: 1 gold mine for each player on grass 3; 3 stone for each player; 5 sheep, each apart for each player; 7 berries for each player; 4 deer for each player; 1 boar for each player
> Far resources: 5 relics
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, DIRT3, GRASS3, SHALLOW, LEAVES, PINE_FOREST, FOREST.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object FORAGE {
> 	number_of_objects 4
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 10
> 	max_distance_to_players 13
> 	set_circular_placement
> 	min_distance_group_placement 4
> 	avoid_forest_zone 2
> 	max_distance_to_other_zones 3
> 	terrain_to_place_on DIRT3
> }
> ```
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
> 	terrain_to_place_on DIRT2
> 	number_of_objects 1
> 	number_of_groups 2
> 	set_loose_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 16
> 	set_circular_placement
> 	find_closest
> 	temp_min_distance_group_placement 10
> 	min_distance_group_placement 2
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 1 gold mine for each player on grass 3; 3 stone for each player; 5 sheep, each apart for each player; 7 berries for each player; 4 deer for each player; 1 boar for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 gold mine for each player on grass 3 */
create_object GOLD {
  number_of_objects 1
  number_of_groups 1
  group_placement_radius 1
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 8
  min_distance_group_placement 5
  terrain_to_place_on GRASS3
}

/* 3 stone for each player */
create_object STONE {
  number_of_objects 3
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 11
  min_distance_group_placement 7
}

/* 5 sheep, each apart for each player */
create_object SHEEP {
  number_of_objects 1
  number_of_groups 5
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 18
}

/* 7 berries for each player */
create_object FORAGE {
  number_of_objects 7
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}

/* 4 deer for each player */
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 9
  max_distance_to_players 11
}

/* 1 boar for each player */
create_object BOAR {
  number_of_objects 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 13
}
```

---

### 17

> **They ask:** We build a map script together, part by part. The wish: something with 5 relics and pine forest everywhere
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: pine forest everywhere; a ice land of 60 percent; one grass land of 20 percent for each player
> Heights: a few gentle hills
> Forests: pine forest of 5 percent in 90 clumps on ice
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, pine forest becomes shallow
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, 4 gold for each player, 3 gold in each of 3 groups, 2 groups of 4 stone
> Wild things: 3 hawks; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: pine forest everywhere; a ice land of 60 percent; one grass land of 20 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* pine forest everywhere */
base_terrain PINE_FOREST

/* a ice land of 60 percent */
create_land {
  terrain_type ICE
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
  base_size 19
  left_border 3
  right_border 3
  top_border 3
  bottom_border 3
  border_fuzziness 1
  other_zone_avoidance_distance 30
}
```

---

### 18

> **They ask:** We build a map script together, part by part. The wish: A map with 13 dorado and 1 relic.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: med water of 35 percent in 10 clumps on water
> Roads and fords: a way that joins all lands; on it med water becomes water, water becomes beach
> Town: one Town Center, the usual villagers, one scout
> Near resources: 7 gold for each player, 6 stone for each player, 6 berries for each player, 2 boars for each player, 4 deer for each player
> Far resources: 1 relic, at least 25 tiles from the towns
> Wild things: 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 2 palm trees for each player
>
> Already on the map: the ground is WATER, MED_WATER.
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 7 gold for each player, 6 stone for each player, 6 berries for each player, 2 boars for each player, 4 deer for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 7 gold for each player */
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 16
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

/* 6 stone for each player */
create_object STONE {
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 16
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

/* 6 berries for each player */
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  max_distance_to_other_zones 7
}

/* 2 boars for each player */
create_object BOAR {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 22
  max_distance_to_other_zones 7
}

/* 4 deer for each player */
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 25
  max_distance_to_other_zones 7
}
```

---

### 19

> **They ask:** We build a map script together, part by part. The wish: I would like 1 macaw and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: bamboo of 8 percent in 100 clumps on grass 2
> Ground: grass 2 of 60 percent in 10 clumps on water, med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water
> Roads and fords: a way that joins all players; on it beach becomes pine forest, water becomes pine forest, med water becomes pine forest
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 berries for each player, 10 to 12 tiles from the town; 5 deer for each player, 3 to 10 tiles from the town; 2 boars, each apart for each player, 3 to 12 tiles from the town; 6 gold in each of 2 groups for each player, 8 to 12 tiles from the town; 4 stone in each of 2 groups for each player, 8 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 1 macaw; 19 dorado, more on larger maps; 1 tuna; 1 snapper; 6 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is PALM_DESERT, GRASS, WATER, GRASS2, BAMBOO, MED_WATER, DEEP_WATER.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 1 macaw; 19 dorado, more on larger maps; 1 tuna; 1 snapper; 6 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 macaw */
create_object MACAW {
  number_of_objects 1
}

/* 19 dorado, more on larger maps */
create_object DORADO {
  number_of_objects 19
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}

/* 1 tuna */
create_object TUNA {
}

/* 1 snapper */
create_object SNAPPER {
}

/* 6 marlin 2, more on larger maps */
create_object MARLIN2 {
  number_of_objects 6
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

### 20

> **They ask:** We build a map script together, part by part. The wish: 2 halves, water round them, five relics, plain and quick to understand
>
> The plan:
> Theme: Two halves in the water
> Players: in a circle
> Lands: water everywhere; a grass 3 land of 25 percent; another a grass 3 land of 25 percent; a water land of 3 percent
> Heights: a few gentle hills
> Forests: forest of 7 percent in 14 clumps, forest of 20 percent in 1 clump on grass 3
> Ground: med water of 8 percent in 7 clumps on water
> Roads and fords: a way that joins all players; on it water becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 5 relics, each apart, at least 25 tiles from the towns
> Wild things: 6 dorado, more on larger maps; 6 tuna, more on larger maps; 6 snapper, more on larger maps; 4 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 2 oak trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is WATER, GRASS, GRASS3, MED_WATER.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: forest of 7 percent in 14 clumps, forest of 20 percent in 1 clump on grass 3
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* forest of 7 percent in 14 clumps */
create_terrain FOREST {
  land_percent 7
  number_of_clumps 14
  clumping_factor 25
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* forest of 20 percent in 1 clump on grass 3 */
create_terrain FOREST {
  land_percent 20
  base_terrain GRASS3
  clumping_factor 10
  spacing_to_other_terrain_types 8
  set_scale_by_groups
}
```

---

### 21

> **They ask:** We build a map script together, part by part. The wish: could every town have a moat round it, with a way over?
>
> The plan:
> Theme: Every town behind its own water
> Players: in a circle
> Lands: med water everywhere; one grass land of 15 percent for every player
> Heights: 14 hills of up to 7 steps, more on larger maps
> Forests: forest of 16 percent in 10 clumps on grass 2, forest of 1 percent in 3 clumps on grass 2
> Ground: grass 3 of 4 percent in 16 clumps on grass, dirt of 2 percent in 24 clumps on grass 2, grass of 1 percent in 12 clumps on grass 2, dirt of 1 percent in 12 clumps on grass, dirt 3 of 2 percent in 30 clumps on grass 2
> Roads and fords: a way that joins all players; on it med water becomes grass, beach becomes grass
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 6 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 6 hawks, more on larger maps; 3 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 20 oak trees, more on larger maps, at least 8 tiles from the towns
>
> Already on the map: the ground is MED_WATER, GRASS, GRASS2, FOREST, GRASS3, DIRT, DIRT3.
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
> From the map ZN@Eye:
> ```rms
> <ELEVATION_GENERATION>
> /* required for base elevation to work */
>
> /* =================================================================================================== */
> ```
>
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 14 hills of up to 7 steps, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 14 hills of up to 7 steps, more on larger maps */
create_elevation 7 {
  base_terrain MED_WATER
  number_of_clumps 14
  number_of_tiles 1200
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 22

> **They ask:** We build a map script together, part by part. The wish: Could you make several pieces of land with bridges of grass between them, and seas at the sides?
>
> The plan:
> Theme: Lands between the seas, tied by strips of grass
> Players: in a circle
> Lands: water everywhere; a grass land of 18 percent; a grass land of 7 percent as land 23; a grass land of 7 percent as land 24; a grass land of 7 percent as land 26
> Heights: a few gentle hills
> Forests: jungle of 7 percent in 10 clumps on grass
> Ground: dirt of 9 percent in 8 clumps on grass, grass 3 of 2 percent in 24 clumps on grass, med water of 10 percent in 8 clumps on water, med water of 2 percent in 20 clumps on water, deep water of 2 percent in 8 clumps on med water
> Roads and fords: a way that joins all lands; on it water becomes grass, med water becomes grass, deep water becomes grass, beach becomes grass
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 12 to 30 tiles from the town; 4 deer for each player, 10 to 22 tiles from the town; 2 boars, each apart for each player, 12 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
> Far resources: 3 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 6 hawks; 6 macaw; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, JUNGLE, DIRT, PALM_DESERT, GRASS3, MED_WATER, DEEP_WATER. Lands with numbers: 23, 24, 26, 27.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 3 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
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

### 23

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
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass 3 everywhere; one grass 3 land of 15 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass 3 everywhere */
base_terrain GRASS3

/* one grass 3 land of 15 percent for each player */
create_player_lands {
  terrain_type GRASS3
  land_percent 15
  base_size 9
  base_elevation 3
}
```

---

### 24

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
  left_border 9
  right_border 7
  top_border 7
  bottom_border 9
  set_zone_by_team
  other_zone_avoidance_distance 22
}
```

---

### 25

> **They ask:** We build a map script together, part by part. The wish: King of the hill on an actual mountain.
>
> The plan:
> Theme: As the wish says
> Players: grouped by team
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: wolves and hawks
>
> Already on the map: the ground is not yet laid.
>
> The words of `<PLAYER_SETUP>`:
> - `random_placement`
> - `grouped_by_team`
>
> Now write part 1 of 10 and nothing else: how the players are placed: `random_placement` for a circle, or `grouped_by_team`. One or two lines, no more. The plan says: grouped by team
>
> Give one ```rms block that begins with `<PLAYER_SETUP>`, with a short remark above each command that says what it is for, such as `/* the teams stand together */`. No words outside the block.

**Vitruvius:** ```rms
<PLAYER_SETUP>
/* grouped by team */
grouped_by_team
```

---

### 26

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 1 dorado and 5 relics, please.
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
> Already on the map: the ground is WATER, DIRT.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: med water of 40 percent in 10 clumps on water, deep water of 20 percent in 10 clumps on med water
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* med water of 40 percent in 10 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 10
  spacing_to_other_terrain_types 5
  land_percent 40
}

/* deep water of 20 percent in 10 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 10
  spacing_to_other_terrain_types 8
  land_percent 20
}
```

---

### 27

> **They ask:** We build a map script together, part by part. The wish: Early spring: grass with snow still lying on it, and a barracks for everybody at the start.
>
> The plan:
> Theme: Snow lingering on the grass, soldiers already housed
> Players: in a circle
> Lands: grass 2 everywhere; one grass land of 85 percent for every player
> Heights: 5 hills of up to 5 steps, more on larger maps; 10 hills of up to 3 steps, more on larger maps
> Forests: snow forest of 9 percent in 10 clumps on grass, pine forest of 1 percent in 3 clumps on grass
> Ground: snow of 12 percent in 20 clumps on grass, grass snow of 2 percent in 24 clumps on grass, dirt snow of 2 percent in 30 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 11 to 15 tiles from the town; 5 stone for each player, 11 to 15 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 1 barracks for each player; 3 snowpine trees for each player; 30 snowpine trees, more on larger maps; 2 wolves for each player; 6 hawks, more on larger maps; 2 dorado, more on larger maps
>
> Already on the map: the ground is GRASS2, GRASS, SNOW_FOREST.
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
> create_terrain GRASS3 {
> 	base_terrain GRASS
> 	land_percent 2
> 	number_of_clumps 2
> 	set_scale_by_groups
> 	terrain_mask 2
> 	set_avoid_player_start_areas 30
> }
> ```
>
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: snow of 12 percent in 20 clumps on grass, grass snow of 2 percent in 24 clumps on grass, dirt snow of 2 percent in 30 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* snow of 12 percent in 20 clumps on grass */
create_terrain SNOW {
  base_terrain GRASS
  number_of_clumps 20
  spacing_to_other_terrain_types 0
  land_percent 12
  set_scale_by_size
}

/* grass snow of 2 percent in 24 clumps on grass */
create_terrain GRASS_SNOW {
  base_terrain GRASS
  number_of_clumps 24
  spacing_to_other_terrain_types 0
  land_percent 2
  set_scale_by_size
}

/* dirt snow of 2 percent in 30 clumps on grass */
create_terrain DIRT_SNOW {
  base_terrain GRASS
  number_of_clumps 30
  spacing_to_other_terrain_types 0
  land_percent 2
  set_scale_by_size
}
```

---

[Next page](part_v1_03.md)
