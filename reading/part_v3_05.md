# More parts of real maps, page 5 of 15

### 61

> **They ask:** We build a map script together, part by part. The wish: I would like pine forest of 5 percent in 12 clumps on dirt 2 and 1 dorado.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: pine forest of 5 percent in 12 clumps on dirt 2, forest of 10 percent in 32 clumps on grass
> Ground: road 2 of 5 percent in 24 clumps on dirt 2
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep in each of 2 groups for each player, 6 berries for each player, 2 boars for each player, 4 deer for each player, 7 gold for each player, 5 stone for each player
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 100 marlin 1, more on larger maps
>
> Already on the map: the ground is SHALLOW, DIRT2, PINE_FOREST.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: road 2 of 5 percent in 24 clumps on dirt 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* road 2 of 5 percent in 24 clumps on dirt 2 */
create_terrain ROAD2 {
  base_terrain DIRT2
  land_percent 5
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

---

### 62

> **They ask:** We build a map script together, part by part. The wish: something with forest everywhere and 5 relics
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: forest everywhere; one grass land of 70 percent for every player
> Heights: a few gentle hills
> Forests: pine forest of 14 percent in 20 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all lands; on it forest becomes water
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 16 dorado, more on larger maps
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
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: forest everywhere; one grass land of 70 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* forest everywhere */
base_terrain FOREST

/* one grass land of 70 percent for every player */
create_player_lands {
  terrain_type GRASS
  land_percent 70
  base_size 12
  border_fuzziness 20
  clumping_factor 2
  set_zone_by_team
  other_zone_avoidance_distance 20
}
```

---

### 63

> **They ask:** We build a map script together, part by part. The wish: Make me a map with forest of 11 percent in 13 clumps on grass and 6 hills of up to 5 steps on grass, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 6 hills of up to 5 steps on grass, more on larger maps; 10 hills of up to 3 steps on grass, more on larger maps
> Forests: forest of 11 percent in 13 clumps on grass, palm desert of 1 percent in 3 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town
> Near resources: 1 boar for each player, 16 to 21 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 12 to 17 tiles from the town
> Far resources: 5 relics; 4 gold for each player; 2 groups of 3 gold, more on larger maps; 3 stone, more on larger maps
> Wild things: 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 1 barracks for each player, 15 to 17 tiles from the town; 3 wolves, each apart, more on larger maps, at least 40 tiles from the towns
>
> Already on the map: the ground is GRASS2, GRASS, FOREST, PALM_DESERT.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics; 4 gold for each player; 2 groups of 3 gold, more on larger maps; 3 stone, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 22
}

/* 4 gold for each player */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 32
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

/* 2 groups of 3 gold, more on larger maps */
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_scaling_to_map_size
  temp_min_distance_group_placement 20
  min_distance_group_placement 12
}

/* 3 stone, more on larger maps */
create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_scaling_to_map_size
  temp_min_distance_group_placement 20
  min_distance_group_placement 12
}
```

---

### 64

> **They ask:** We build a map script together, part by part. The wish: I would like pine forest of 13 percent in 12 clumps and 4 gold for each player.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: pine forest of 13 percent in 12 clumps
> Ground: med water of 30 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 25 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 pine trees for each player, 4 to 6 tiles from the town; 20 pine trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps
>
> Already on the map: the ground is WATER, GRASS.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: pine forest of 13 percent in 12 clumps
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* pine forest of 13 percent in 12 clumps */
create_terrain PINE_FOREST {
  land_percent 13
  number_of_clumps 12
  clumping_factor 25
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 65

> **They ask:** We build a map script together, part by part. The wish: I would like 5 relics and 3 hawks.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: forest of 12 percent in 10 clumps on grass, pine forest of 2 percent in 8 clumps on grass 2
> Ground: dirt of 20 percent in 16 clumps on grass, grass 3 of 2 percent in 24 clumps on grass
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics
> Wild things: 3 hawks; 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, GRASS2.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: forest of 12 percent in 10 clumps on grass, pine forest of 2 percent in 8 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* forest of 12 percent in 10 clumps on grass */
create_terrain FOREST {
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 12
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* pine forest of 2 percent in 8 clumps on grass 2 */
create_terrain PINE_FOREST {
  base_terrain GRASS2
  spacing_to_other_terrain_types 5
  land_percent 2
  number_of_clumps 8
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 66

> **They ask:** We build a map script together, part by part. The wish: I would like forest of 18 percent in 23 clumps on grass 2 and 2 wolves for each player.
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 15 hills of up to 5 steps, more on larger maps; 20 hills of up to 3 steps, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 15 hills of up to 5 steps, more on larger maps */
create_elevation 5 {
  base_terrain GRASS2
  number_of_clumps 15
  number_of_tiles 4000
  set_scale_by_groups
  set_scale_by_size
}

/* 20 hills of up to 3 steps, more on larger maps */
create_elevation 3 {
  base_terrain LEAVES
  number_of_clumps 20
  number_of_tiles 1700
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 67

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 5 relics and forest of 11 percent in 13 clumps on grass, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 6 hills of up to 5 steps on grass, more on larger maps; 10 hills of up to 3 steps on grass, more on larger maps
> Forests: forest of 11 percent in 13 clumps on grass, palm desert of 1 percent in 3 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town
> Near resources: 1 boar for each player, 16 to 21 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 12 to 17 tiles from the town
> Far resources: 5 relics; 4 gold for each player; 2 groups of 3 gold, more on larger maps; 3 stone, more on larger maps
> Wild things: 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 1 barracks for each player, 15 to 17 tiles from the town; 3 wolves, each apart, more on larger maps, at least 40 tiles from the towns
>
> Already on the map: the ground is GRASS2, GRASS, FOREST, PALM_DESERT.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 1 barracks for each player, 15 to 17 tiles from the town; 3 wolves, each apart, more on larger maps, at least 40 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 oak trees for each player, 4 to 5 tiles from the town */
create_object OAKTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

/* 3 oak trees for each player, 6 to 8 tiles from the town */
create_object OAKTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}

/* 1 barracks for each player, 15 to 17 tiles from the town */
create_object BARRACKS {
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 17
  min_distance_group_placement 3
}

/* 3 wolves, each apart, more on larger maps, at least 40 tiles from the towns */
create_object WOLF {
  number_of_groups 3
  number_of_objects 1
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 20
  min_distance_to_players 40
}
```

---

### 68

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 5 relics and 2 pine trees for each player, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass land of 10 percent for each player
> Heights: a few gentle hills
> Forests: pine forest of 2 percent in 6 clumps on grass, forest of 8 percent in 16 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 groups of 2 sheep for each player, 14 to 20 tiles from the town; 4 deer for each player, 16 to 18 tiles from the town; 1 boar for each player, 14 to 17 tiles from the town; 5 berries for each player, 10 to 12 tiles from the town; 7 gold in each of 2 groups for each player, 12 to 16 tiles from the town; 2 groups of 5 stone for each player, 14 to 18 tiles from the town
> Far resources: 5 relics; 3 gold in each of 2 groups, more on larger maps; 3 stone, more on larger maps
> Wild things: 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 30 shore fish, more on larger maps; 20 salmon on med water, more on larger maps
>
> Already on the map: the ground is GRASS, WATER, PINE_FOREST, FOREST, MED_WATER.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics; 3 gold in each of 2 groups, more on larger maps; 3 stone, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  min_distance_group_placement 5
  temp_min_distance_group_placement 20
}

/* 3 gold in each of 2 groups, more on larger maps */
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 36
  set_scaling_to_map_size
  temp_min_distance_group_placement 24
  min_distance_group_placement 12
}

/* 3 stone, more on larger maps */
create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 36
  set_scaling_to_map_size
  temp_min_distance_group_placement 28
  min_distance_group_placement 12
}
```

---

### 69

> **They ask:** We build a map script together, part by part. The wish: something with 3 hawks and 5 relics
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: forest of 8 percent in 16 clumps
> Ground: leaves of 10 percent in 42 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 3 hawks; 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps
>
> Already on the map: the ground is GRASS, FOREST.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: leaves of 10 percent in 42 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* leaves of 10 percent in 42 clumps on grass */
create_terrain LEAVES {
  base_terrain GRASS
  set_avoid_player_start_areas
  land_percent 10
  number_of_clumps 42
  set_scale_by_groups
  spacing_to_other_terrain_types 1
}
```

---

### 70

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 5 relics and 1 trade workshop for each player, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 30 percent for each player
> Heights: 15 hills of up to 3 steps, more on larger maps
> Forests: palm desert of 9 percent in 191 clumps on dirt
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, 4 gold for each player, 3 groups of 3 gold, 4 stone in each of 2 groups
> Wild things: 1 trade workshop for each player; 3 hawks; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps
>
> Already on the map: the ground is DIRT.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: palm desert of 9 percent in 191 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* palm desert of 9 percent in 191 clumps on dirt */
create_terrain PALM_DESERT {
  base_terrain DIRT
  spacing_to_other_terrain_types 3
  land_percent 9
  number_of_clumps 191
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 71

> **They ask:** We build a map script together, part by part. The wish: something with pine forest of 12 percent in 20 clumps on dirt and 15 hills of up to 7 steps on dirt
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 25 percent for each player
> Heights: 15 hills of up to 7 steps on dirt, more on larger maps
> Forests: pine forest of 12 percent in 20 clumps on dirt, snow forest of 3 percent in 30 clumps on pine forest
> Ground: dirt 3 of 14 percent in 50 clumps on dirt, dirt snow of 5 percent in 8 clumps on dirt, dirt snow of 3 percent in 12 clumps on dirt, grass 3 of 2 percent in 10 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 30 pine trees, more on larger maps, at least 8 tiles from the towns
>
> Already on the map: the ground is DIRT.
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
>
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: pine forest of 12 percent in 20 clumps on dirt, snow forest of 3 percent in 30 clumps on pine forest
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* pine forest of 12 percent in 20 clumps on dirt */
create_terrain PINE_FOREST {
  base_terrain DIRT
  spacing_to_other_terrain_types 5
  land_percent 12
  number_of_clumps 20
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* snow forest of 3 percent in 30 clumps on pine forest */
create_terrain SNOW_FOREST {
  base_terrain PINE_FOREST
  land_percent 3
  number_of_clumps 30
  set_scale_by_groups
}
```

---

### 72

> **They ask:** We build a map script together, part by part. The wish: something with 14 hills of up to 7 steps on grass and 4 gold for each player
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass land of 30 percent for each player; a water land of 10 percent; another water land of 10 percent
> Heights: 14 hills of up to 7 steps on grass, more on larger maps
> Forests: pine forest of 13 percent in 7 clumps
> Ground: med water of 30 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 4 gold for each player, 3 groups of 3 gold, 4 stone in each of 2 groups, 5 relics
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 pine trees for each player, 4 to 6 tiles from the town; 20 pine trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass everywhere; one grass land of 30 percent for each player; a water land of 10 percent; another water land of 10 percent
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
  right_border 60
  top_border 60
  base_size 5
  border_fuzziness 15
  clumping_factor 10
}

/* another water land of 10 percent */
create_land {
  terrain_type WATER
  land_percent 10
  left_border 60
  bottom_border 60
  base_size 5
  border_fuzziness 15
  clumping_factor 10
}
```

---

### 73

> **They ask:** We build a map script together, part by part. The wish: A map with 1 hill of up to 7 steps on ice and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 1 hill of up to 7 steps on ice
> Forests: pine forest of 12 percent in 24 clumps on grass 3
> Ground: grass of 10 percent in 24 clumps on grass 3
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, 4 gold for each player, 3 groups of 3 gold, 4 stone in each of 2 groups
> Wild things: 3 hawks; 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps
>
> Already on the map: the ground is SHALLOW, GRASS3, ICE.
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 1 hill of up to 7 steps on ice
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 1 hill of up to 7 steps on ice */
create_elevation 7 {
  base_terrain ICE
  number_of_tiles 9999
}
```

---

### 74

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 1 dorado and 5 relics, please.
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
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 16 dorado, more on larger maps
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
> From the map DEVASTATION:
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

### 75

> **They ask:** We build a map script together, part by part. The wish: something with pine forest of 17 percent in 15 clumps on grass 2 and 1 transport ship for each player on water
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

### 76

> **They ask:** We build a map script together, part by part. The wish: something with 6 hawks and dirt everywhere
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 25 percent for every player
> Heights: a few gentle hills
> Forests: pine forest of 12 percent in 20 clumps on dirt, snow forest of 3 percent in 30 clumps on pine forest
> Ground: dirt 3 of 14 percent in 50 clumps on dirt, dirt snow of 5 percent in 8 clumps on dirt, dirt snow of 3 percent in 12 clumps on dirt, grass 3 of 2 percent in 10 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: 6 hawks, 4 macaw
>
> Already on the map: the ground is DIRT, PINE_FOREST, SNOW_FOREST, DIRT3, DIRT_SNOW, GRASS3.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 6 hawks, 4 macaw
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 6 hawks */
create_object HAWK {
  number_of_objects 6
}

/* 4 macaw */
create_object MACAW {
  number_of_objects 4
}
```

---

### 77

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 1 hill of up to 7 steps on grass 2 and 1 dorado, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 1 hill of up to 7 steps on grass 2
> Forests: palm desert of 1 percent in 12 clumps on desert, palm desert of 10 percent in 32 clumps on grass
> Ground: deep water of 15 percent in 8 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: 5 relics
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 10 dorado, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, GRASS2, DESERT, JUNGLE, PALM_DESERT, MED_WATER.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: deep water of 15 percent in 8 clumps on med water
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* deep water of 15 percent in 8 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  land_percent 15
  number_of_clumps 8
  set_scale_by_groups
  spacing_to_other_terrain_types 7
}
```

---

[Next page](part_v3_06.md)
