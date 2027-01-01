# More parts of real maps, page 6 of 15

### 78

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

### 79

> **They ask:** We build a map script together, part by part. The wish: something with 5 relics and 2 pine trees for each player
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

### 80

> **They ask:** We build a map script together, part by part. The wish: I would like 1 transport ship for each player and 3 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one shallow land of 3 percent for each player; a grass land of 360 tiles; another grass land of 360 tiles; another grass land of 360 tiles
> Heights: a few gentle hills
> Forests: bamboo of 360 tiles in 1 clump on water, forest of 360 tiles in 1 clump on water, jungle of 360 tiles in 1 clump on water, palm desert of 360 tiles in 1 clump on water
> Ground: grass 2 of 360 tiles in 1 clump on water, grass 3 of 360 tiles in 1 clump on water, leaves of 360 tiles in 1 clump on water, desert of 360 tiles in 1 clump on water, dirt of 360 tiles in 1 clump on water
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: 3 relics, each apart on grass; 5 relics, at least 25 tiles from the towns
> Wild things: 1 transport ship for each player, 6 to 15 tiles from the town; 1 fishing ship for each player, 6 to 15 tiles from the town; 12 groups of 25 tree f on grass; 6 groups of 15 pine trees on grass; 20 tree e in each of 24 groups on grass 2; 15 tree d in each of 4 groups on grass 3
>
> Already on the map: the ground is WATER, SHALLOW, GRASS, GRASS2, GRASS3, LEAVES, DESERT, DIRT, DIRT2, DIRT3, ROAD, SNOW, GRASS_SNOW, DIRT_SNOW, ROAD2, BAMBOO, FOREST, JUNGLE, PALM_DESERT, PINE_FOREST, SNOW_FOREST, ICE, MED_WATER, DEEP_WATER.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 3 relics, each apart on grass; 5 relics, at least 25 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 3 relics, each apart on grass */
create_object RELIC {
  number_of_groups 3
  number_of_objects 1
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 25
  terrain_to_place_on GRASS
}

/* 5 relics, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
```

---

### 81

> **They ask:** We build a map script together, part by part. The wish: I would like 4 gold for each player and 24 hills of up to 3 steps.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 24 hills of up to 3 steps, more on larger maps
> Forests: snow forest of 25 tiles in 2 clumps on dirt snow, snow forest of 15 percent in 16 clumps on grass snow
> Ground: snow of 50 percent in 32 clumps on grass snow
> Roads and fords: all players can reach each other
> Town: one Town Center; one scout, 7 to 9 tiles from the town; the usual villagers; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town
> Far resources: 4 gold for each player; 10 relics on dirt snow, more on larger maps
> Wild things: 4 wolves for each player, 2 snow pine trees for each player, 3 snow pine trees for each player, 100 shore fish
>
> Already on the map: the ground is SNOW, GRASS_SNOW, ICE, DIRT_SNOW, SNOW_FOREST.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: snow of 50 percent in 32 clumps on grass snow
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* snow of 50 percent in 32 clumps on grass snow */
create_terrain SNOW {
  base_terrain GRASS_SNOW
  land_percent 50
  number_of_clumps 32
  set_scale_by_groups
}
```

---

### 82

> **They ask:** We build a map script together, part by part. The wish: I would like grass everywhere and pine forest of 12 percent in 34 clumps on grass 2.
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
> The words of `<ELEVATION_GENERATION>`:
> - `create_elevation` may hold: base_terrain TYPE; number_of_clumps N; set_scale_by_size; set_scale_by_groups; spacing N; enable_balanced_elevation
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> From the map SYNC_Migration:
> ```rms
> <ELEVATION_GENERATION>
>
> create_elevation 5
> {
> base_terrain GRASS
> number_of_clumps 3
> number_of_tiles 300
> set_scale_by_groups
> set_scale_by_size
> }
> ```
>
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 14 hills of up to 4 steps, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 14 hills of up to 4 steps, more on larger maps */
create_elevation 4 {
  base_terrain GRASS2
  number_of_clumps 14
  number_of_tiles 2000
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 83

> **They ask:** We build a map script together, part by part. The wish: I would like 5 relics on dirt 3 and desert everywhere.
>
> The plan:
> Theme: As the wish says
> Players: grouped by team
> Lands: desert everywhere; a dirt 3 land of 70 percent, 3 steps high
> Heights: 15 hills of up to 5 steps on dirt 3, more on larger maps; 5 hills of up to 7 steps on dirt 3, more on larger maps
> Forests: forest of 5 percent in 12 clumps on dirt 3, pine forest of 1 percent in 14 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 sheep for each player, 14 to 25 tiles from the town; 4 deer for each player, 11 to 14 tiles from the town; 1 boar for each player, 11 to 16 tiles from the town
> Far resources: 5 relics on dirt 3
> Wild things: 2 wolves, each apart on dirt 3, more on larger maps; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town
>
> Already on the map: the ground is DESERT, GRASS, DIRT3, SHALLOW, FOREST, PINE_FOREST.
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
> ```rms
> create_object RELIC {
> 	place_on_specific_land_id 1
> 	find_closest
> }
> ```
>
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics on dirt 3
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics on dirt 3 */
create_object RELIC {
  terrain_to_place_on DIRT3
  number_of_objects 5
  temp_min_distance_group_placement 20
}
```

---

### 84

> **They ask:** We build a map script together, part by part. The wish: I would like 5 relics and 3 hawks.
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
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 3 hawks; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps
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

### 85

> **They ask:** We build a map script together, part by part. The wish: something with 24 hills of up to 1 steps on dirt and 1 dorado
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 24 hills of up to 1 steps on dirt, more on larger maps
> Forests: jungle of 15 percent in 32 clumps on dirt, jungle of 5 percent in 50 clumps on water
> Ground: grass of 10 percent in 24 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 2 jungle trees for each player
>
> Already on the map: the ground is SHALLOW, DIRT, WATER, JUNGLE.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: grass of 10 percent in 24 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* grass of 10 percent in 24 clumps on dirt */
create_terrain GRASS {
  base_terrain DIRT
  land_percent 10
  number_of_clumps 24 set_Scale_by_groups
}
```

---

### 86

> **They ask:** We build a map script together, part by part. The wish: Make me a map with grass everywhere and 3 hawks, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one desert land of 3 percent for each player
> Heights: a few gentle hills
> Forests: jungle of 15 percent in 32 clumps on grass, jungle of 1 percent in 8 clumps on desert
> Ground: grass 2 of 1 percent in 8 clumps on desert, grass 2 of 10 percent in 24 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, 4 gold for each player
> Wild things: 3 hawks; 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps
>
> Already on the map: the ground is GRASS, DESERT, WATER, JUNGLE.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: grass 2 of 1 percent in 8 clumps on desert, grass 2 of 10 percent in 24 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* grass 2 of 1 percent in 8 clumps on desert */
create_terrain GRASS2 {
  base_terrain DESERT
  land_percent 1
  number_of_clumps 8
  set_scale_by_groups
}

/* grass 2 of 10 percent in 24 clumps on grass */
create_terrain GRASS2 {
  base_terrain GRASS
  land_percent 10
  number_of_clumps 24
  set_scale_by_groups
}
```

---

### 87

> **They ask:** We build a map script together, part by part. The wish: A map with 2 jungle trees for each player and water everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 95 percent for every player
> Heights: 18 hills of up to 5 steps on grass, more on larger maps
> Forests: jungle of 12 percent in 11 clumps on grass, jungle of 1 percent in 4 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all players; on it water becomes grass, med water becomes grass, beach becomes grass
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 turkeys for each player, 9 to 10 tiles from the town
> Near resources: 2 turkeys in each of 2 groups for each player, 2 groups of 2 turkeys for each player, 4 deer for each player, 1 javelina for each player, 6 berries for each player, 7 gold for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 26 to 32 tiles from the town; 4 stone for each player, 22 to 29 tiles from the town; 2 groups of 3 gold, more on larger maps, at least 40 tiles from the towns; 3 stone, more on larger maps, at least 40 tiles from the towns
> Wild things: 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town; 25 jungle trees, more on larger maps, at least 20 tiles from the towns; 2 jaguars for each player, 33 to 45 tiles from the town; 2 jaguars, each apart, more on larger maps, at least 40 tiles from the towns
>
> Already on the map: the ground is WATER, GRASS, JUNGLE, SHALLOW.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> From the map NC_FAIR_SALTMARSH:
> ```rms
> <CONNECTION_GENERATION>
> 	create_connect_all_lands
> 	{
> 		replace_terrain		JUNGLE				GRASS
> 		replace_terrain		WATER				SHALLOW
>
> 		terrain_cost		GRASS				1
> 		terrain_cost		GRASS2				1
> 		terrain_cost		GRASS3				1
> 		terrain_cost		JUNGLE				4
> 		terrain_cost		BEACH				3
> 		terrain_cost		SHALLOW				3
> 		terrain_cost		WATER				4
>
> 		terrain_size		JUNGLE		8		4
> 		terrain_size		WATER		8		4
> 	}
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all players; on it water becomes grass, med water becomes grass, beach becomes grass
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all players; on it water becomes grass, med water becomes grass, beach becomes grass */
create_connect_all_players_land {
  replace_terrain WATER GRASS
  replace_terrain MED_WATER GRASS
  replace_terrain BEACH GRASS
  terrain_cost WATER 1
  terrain_cost MED_WATER 1
  terrain_cost BEACH 1
  terrain_size WATER 7 1
  terrain_size MED_WATER 7 1
  terrain_size BEACH 7 1
}
```

---

### 88

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 2 jaguars and jungle of 13 percent in 24 clumps on grass, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass land of 10 percent for each player
> Heights: 24 hills of up to 2 steps on grass, more on larger maps
> Forests: jungle of 13 percent in 24 clumps on grass, jungle of 2 percent in 12 clumps on shallow, jungle of 2 percent in 12 clumps on water
> Ground: water of 6 percent in 14 clumps on shallow, med water of 4 percent in 12 clumps on shallow, grass 3 of 10 percent in 24 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 turkeys for each player, 9 to 11 tiles from the town
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 12 to 16 tiles from the town; 2 turkeys in each of 2 groups for each player, 14 to 30 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town; 4 deer for each player, 18 to 24 tiles from the town
> Far resources: 5 relics
> Wild things: 2 jaguars, more with more players; 2 jungle trees for each player; 3 jungle trees for each player; 40 snapper, more on larger maps; 20 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS, SHALLOW.
>
> The words of `<ELEVATION_GENERATION>`:
> - `create_elevation` may hold: base_terrain TYPE; number_of_clumps N; set_scale_by_size; set_scale_by_groups; spacing N; enable_balanced_elevation
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map SYNC_Migration:
> ```rms
> <ELEVATION_GENERATION>
>
> create_elevation 5
> {
> base_terrain GRASS
> number_of_clumps 3
> number_of_tiles 300
> set_scale_by_groups
> set_scale_by_size
> }
> ```
> From the map SAVANNA:
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 2
> {
> 	base_terrain DIRT3
> 	number_of_tiles 625
> 	number_of_clumps 24
> 	set_scale_by_groups
> }
> create_elevation 1
> {
> 	base_terrain GRASS3
> 	number_of_tiles 625
> 	number_of_clumps 24
> 	set_scale_by_groups
> }
> ```
>
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 24 hills of up to 2 steps on grass, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 24 hills of up to 2 steps on grass, more on larger maps */
create_elevation 2 {
  base_terrain GRASS
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}
```

---

### 89

> **They ask:** We build a map script together, part by part. The wish: A map with 10 relics on dirt 3 and pine forest of 10 percent in 100 clumps on dirt 3.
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
> Near resources: 3 stone for each player; 1 gold mine for each player on grass 3; 5 sheep, each apart for each player; 7 berries for each player; 4 deer for each player; 1 boar for each player
> Far resources: 10 relics on dirt 3, at least 10 tiles from the towns
> Wild things: 27 grave on leaves, more on larger maps; 3 oak trees for each player; 12 hawks, more on larger maps; 12 macaw, more on larger maps
>
> Already on the map: the ground is WATER, DIRT3, GRASS3, SHALLOW, LEAVES, PINE_FOREST, FOREST.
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
> create_object PLANT {
> 	set_place_for_every_player
> 	terrain_to_place_on DLC_WATER5
> 	find_closest
> 	set_gaia_object_only
> 	second_object DORADO
> }
> ```
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 27 grave on leaves, more on larger maps; 3 oak trees for each player; 12 hawks, more on larger maps; 12 macaw, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 27 grave on leaves, more on larger maps */
create_object GRAVE {
  number_of_objects 27
  set_gaia_object_only
  set_scaling_to_map_size
  terrain_to_place_on LEAVES
  min_distance_group_placement 5
}

/* 3 oak trees for each player */
create_object OAKTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

/* 12 hawks, more on larger maps */
create_object HAWK {
  number_of_objects 12
  set_scaling_to_map_size
}

/* 12 macaw, more on larger maps */
create_object MACAW {
  number_of_objects 12
  set_scaling_to_map_size
}
```

---

### 90

> **They ask:** We build a map script together, part by part. The wish: something with forest of 9 percent in 11 clumps on grass 2 and 2 oak trees for each player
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player, 26 to 32 tiles from the town; 5 relics, at least 22 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 4 gold for each player, 26 to 32 tiles from the town */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 26
  max_distance_to_players 32
  min_distance_group_placement 8
  max_distance_to_other_zones 6
}

/* 5 relics, at least 22 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  min_distance_group_placement 5
  temp_min_distance_group_placement 16
}
```

---

### 91

> **They ask:** We build a map script together, part by part. The wish: Make me a map with snow forest of 9 percent in 10 clumps on snow and 3 hawks, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: ice everywhere; one snow land of 65 percent for each player; a snow land of 1 percent as land 20; a snow land of 1 percent as land 25
> Heights: 14 hills of up to 7 steps on snow, more on larger maps
> Forests: snow forest of 9 percent in 10 clumps on snow
> Ground: dirt snow of 9 percent in 8 clumps on snow, grass snow of 2 percent in 24 clumps on snow, water of 0 percent in 8 clumps on ice
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 3 hawks; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map PRECUT_MICHI:
> ```rms
> <LAND_GENERATION>
> base_terrain FOREST
>
> create_player_lands {
> 	terrain_type ICE
> 	land_percent 100
> 	base_size 15
> 	other_zone_avoidance_distance 15
> 	set_zone_by_team
> 	clumping_factor 100
> 	border_fuzziness 100
> }
> ```
> From the map MOUNTAINSIDE:
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS_SNOW
> create_player_lands
> {
> 	terrain_type GRASS_SNOW
> 	top_border 2
> 	bottom_border 2
> 	left_border 2
> 	right_border 2
> 	land_percent 25
> 	base_size 10
> 	border_fuzziness 15
> 	other_zone_avoidance_distance 25
> }
> create_land /* middle */
> {
> 	terrain_type ICE
> 	land_percent 100
> 	top_border 30
> 	bottom_border 30
> 	left_border 30
> 	right_border 30
> 	clumping_factor 15
> }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: ice everywhere; one snow land of 65 percent for each player; a snow land of 1 percent as land 20; a snow land of 1 percent as land 25
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* ice everywhere */
base_terrain ICE

/* one snow land of 65 percent for each player */
create_player_lands {
  terrain_type SNOW
  land_percent 65
  base_size 11
  left_border 8
  bottom_border 8
  border_fuzziness 7
  other_zone_avoidance_distance 5
  clumping_factor 15
}

/* a snow land of 1 percent as land 20 */
create_land {
  terrain_type SNOW
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 20
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
}

/* a snow land of 1 percent as land 25 */
create_land {
  terrain_type SNOW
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

### 92

> **They ask:** We build a map script together, part by part. The wish: Make me a map with snow forest of 17 percent in 40 clumps on snow and 4 gold for each player, please.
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

### 93

> **They ask:** We build a map script together, part by part. The wish: something with grass 2 everywhere and pine forest of 9 percent in 10 clumps on grass 2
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

[Next page](part_v3_07.md)
