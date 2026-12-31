# The workshop: from the plan to a part of the map, page 5 of 28

### 56

> **They ask:** We build a map script together, part by part. The wish: something with 2 relics on grass 2 and 1 hill of up to 8 steps
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; a grass 3 land of 2 percent as land 8
> Heights: 1 hill of up to 8 steps, more on larger maps; 12 hills of up to 4 steps, more on larger maps
> Forests: palm desert of 2 percent in 9 clumps on desert, palm desert of 3.5 percent in 9 clumps on grass 2, jungle of 6 percent in 9 clumps on grass 2
> Ground: med water of 12 percent in 20 clumps on water, deep water of 4 percent in 10 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town
> Near resources: 2 berries, each apart for each player, 3 to 4 tiles from the town; 6 berries for each player, 9 to 11 tiles from the town; 5 berries in each of 2 groups for each player, 14 to 18 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 boars for each player, 14 to 18 tiles from the town
> Far resources: 2 relics on grass 2, 4 gold for each player, 3 relics on grass 3
> Wild things: 2 jaguars for each player on grass 2; 2 palm trees for each player; 35 shore fish, more on larger maps; 15 tuna on water, more on larger maps; 15 salmon on water, more on larger maps; 10 marlin 1 on med water, more on larger maps
>
> Already on the map: the ground is WATER, DESERT, GRASS3, GRASS2, PALM_DESERT, JUNGLE, MED_WATER, DEEP_WATER. Lands with numbers: 8.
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
> From the map GigaRandom(Standard):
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 1 hill of up to 8 steps, more on larger maps; 12 hills of up to 4 steps, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 1 hill of up to 8 steps, more on larger maps */
create_elevation 8 {
  base_terrain GRASS3
  number_of_clumps 1
  number_of_tiles 45
  set_scale_by_size
}

/* 12 hills of up to 4 steps, more on larger maps */
create_elevation 4 {
  base_terrain DESERT
  number_of_clumps 12
  number_of_tiles 1500
  set_scale_by_size
}
```

---

### 57

> **They ask:** We build a map script together, part by part. The wish: Jungle so thick you have to chop your way out. Everyone gets a clearing.
>
> The plan:
> Theme: Clearings in an unbroken jungle
> Players: in a circle
> Lands: jungle everywhere; one grass land of 50 percent for every player
> Heights: 10 hills of up to 4 steps, more on larger maps; 7 hills of up to 7 steps, more on larger maps
> Forests: jungle of 20 percent in 24 clumps on grass
> Ground: grass of 7 percent in 9 clumps on jungle, leaves of 3 percent in 26 clumps on grass, leaves of 1 percent in 40 clumps on grass, grass 3 of 2 percent in 24 clumps on grass, water of 1 percent in 4 clumps on grass
> Roads and fords: a way that joins all players; on it water becomes shallow, deep water becomes shallow, jungle becomes grass, snow forest becomes snow, forest becomes grass
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 3 javelinas for each player, 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 100 jungle trees, at least 6 tiles from the towns; 3 shore fish, more on larger maps; 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town
>
> Already on the map: the ground is JUNGLE, GRASS, LEAVES, GRASS3, WATER, MED_WATER.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map SYNC_Nomad:
> ```rms
> <CONNECTION_GENERATION>
>
> create_connect_all_players_land
> {
> replace_terrain WATER SHALLOW
> replace_terrain MED_WATER SHALLOW
> replace_terrain DEEP_WATER SHALLOW
> terrain_cost WATER 7
> terrain_cost MED_WATER 9
> terrain_cost DEEP_WATER 15
> terrain_cost FOREST 7
> terrain_cost PINE_FOREST 7
> terrain_cost PALM_DESERT 7
> terrain_cost SNOW_FOREST 7
> terrain_cost JUNGLE 7
> terrain_cost SHALLOW 3
> terrain_cost DESERT 2
> terrain_cost DIRT 2
> terrain_cost DIRT2 2
> terrain_cost DIRT3 2
> terrain_cost DIRT_SNOW 2
> terrain_cost GRASS 2
> terrain_cost GRASS2 2
> terrain_cost GRASS3 2
> terrain_cost GRASS_SNOW 2
> terrain_cost SNOW 2
> terrain_cost BEACH 7
> terrain_size WATER 2 1
> terrain_size MED_WATER 2 1
> terrain_size DEEP_WATER 2 1
> terrain_size GRASS 0 0
> terrain_size GRASS2 0 0
> terrain_size GRASS3 0 0
> terrain_size GRASS_SNOW 0 0
> terrain_size SNOW 0 0
> terrain_size DIRT 0 0
> terrain_size DIRT2 0 0
> terrain_size DIRT3 0 0
> terrain_size DIRT_SNOW 0 0
> terrain_size SNOW_FOREST 0 0
> terrain_size FOREST 0 0
> terrain_size PINE_FOREST 0 0
> terrain_size PALM_DESERT 0 0
> terrain_size JUNGLE 0 0
> terrain_size DESERT 0 0
> }
> ```
> From the map SYNC_Team_Islands:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_teams_lands
> {
> replace_terrain GRASS ROAD2
> replace_terrain GRASS2 ROAD2
> replace_terrain GRASS3 ROAD2
> replace_terrain GRASS_SNOW ROAD2
> replace_terrain DIRT_SNOW ROAD2
> replace_terrain SNOW ROAD2
> replace_terrain WATER GRASS
> replace_terrain MED_WATER GRASS
> replace_terrain DEEP_WATER GRASS
> replace_terrain BEACH GRASS
> replace_terrain FOREST ROAD2
> replace_terrain PALM_DESERT ROAD2
> replace_terrain PINE_FOREST ROAD2
> replace_terrain SNOW_FOREST ROAD2
> replace_terrain DESERT ROAD2
> replace_terrain DIRT ROAD2
> replace_terrain DIRT2 ROAD2
> replace_terrain DIRT3 ROAD2
> terrain_cost WATER 5
> terrain_cost MED_WATER 7
> terrain_cost DEEP_WATER 15
> terrain_cost FOREST 7
> terrain_cost PALM_DESERT 7
> terrain_cost PINE_FOREST 7
> terrain_cost SNOW_FOREST 7
> terrain_cost DESERT 5
> terrain_cost DIRT 5
> terrain_cost DIRT2 5
> terrain_cost DIRT3 5
> terrain_cost DIRT_SNOW 5
> terrain_cost GRASS 2
> terrain_cost SNOW 2
> terrain_cost GRASS2 2
> terrain_cost GRASS3 2
> terrain_cost GRASS_SNOW 2
> terrain_cost BEACH 4
> terrain_cost ROAD2 1
> terrain_size WATER 6 1
> terrain_size DEEP_WATER 6 1
> terrain_size GRASS 1 0
> terrain_size GRASS2 1 0
> terrain_size GRASS3 1 0
> terrain_size SNOW 1 0
> terrain_size GRASS_SNOW 1 0
> terrain_size FOREST 3 1
> terrain_size PALM_DESERT 3 1
> terrain_size PINE_FOREST 3 1
> terrain_size SNOW_FOREST 3 1
> terrain_size DESERT 0 0
> terrain_size DIRT 0 0
> terrain_size DIRT2 0 0
> terrain_size DIRT3 0 0
> terrain_size DIRT_SNOW 0 0
> terrain_size ROAD2 0 0
> }
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all players; on it water becomes shallow, deep water becomes shallow, jungle becomes grass, snow forest becomes snow, forest becomes grass
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all players; on it water becomes shallow, deep water becomes shallow, jungle becomes grass, snow forest becomes snow, forest becomes grass */
create_connect_all_players_land {
  replace_terrain GRASS GRASS
  replace_terrain GRASS2 GRASS2
  replace_terrain GRASS3 GRASS3
  replace_terrain LEAVES LEAVES
  replace_terrain SNOW SNOW
  replace_terrain GRASS_SNOW GRASS_SNOW
  replace_terrain WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  replace_terrain JUNGLE GRASS
  replace_terrain SNOW_FOREST SNOW
  replace_terrain FOREST GRASS
  terrain_cost WATER 5
  terrain_cost MED_WATER 7
  terrain_cost ICE 5
  terrain_cost JUNGLE 2
  terrain_cost FOREST 2
  terrain_cost SNOW_FOREST 2
  terrain_cost GRASS 1
  terrain_cost GRASS2 1
  terrain_cost GRASS3 1
  terrain_cost LEAVES 2
  terrain_cost SNOW 1
  terrain_cost GRASS_SNOW 1
  terrain_cost BEACH 4
  terrain_size WATER 2 1
  terrain_size ICE 2 1
  terrain_size MED_WATER 2 1
  terrain_size GRASS 0 0
  terrain_size LEAVES 0 0
  terrain_size GRASS2 0 0
  terrain_size GRASS3 0 0
  terrain_size SNOW 0 0
  terrain_size GRASS_SNOW 0 0
  terrain_size JUNGLE 3 1
  terrain_size FOREST 3 1
  terrain_size SNOW_FOREST 3 1
  terrain_size DESERT 0 0
  terrain_size ROAD2 0 0
}
```

---

### 58

> **They ask:** We build a map script together, part by part. The wish: Grass and bamboo, water in the way but shallow enough to cross, small rich islands.
>
> The plan:
> Theme: Bamboo country cut by shallow seas
> Players: in a circle
> Lands: water everywhere; one grass land of 65 percent for every player; a grass land of 1 percent as land 310; another a grass land of 1 percent as land 310; another a grass land of 1 percent as land 310
> Heights: a few gentle hills
> Forests: bamboo of 11 percent in 10 clumps
> Ground: shallow of 5 percent in 5 clumps on grass, med water of 20 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 4 gold for each player, 35 to 50 tiles from the town; 4 stone for each player, 25 to 35 tiles from the town; 3 gold on land 310; 3 stone on land 310; 5 relics, at least 25 tiles from the towns
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 bamboo trees for each player, 4 to 6 tiles from the town; 20 bamboo trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps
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
> From the map MRC_Flooded Cross v1.0:
> ```rms
> <LAND_GENERATION>
> base_terrain SHALLOW
> create_player_lands
> {
> 	terrain_type DIRT
> 	land_percent 100
> 	top_border 10
> 	bottom_border 10
> 	right_border 10
> 	left_border 10
> 	base_size 9
> 	other_zone_avoidance_distance 2
> }
> create_land
> {
> 	terrain_type WATER
> 	land_percent 100
> 	top_border 75
> 	bottom_border 0
> 	right_border 75
> 	left_border 0
> }
> create_land
> {
> 	terrain_type WATER
> 	land_percent 100
> 	top_border 75
> 	bottom_border 0
> 	right_border 0
> 	left_border 75
> }
> create_land
> {
> 	terrain_type WATER
> 	land_percent 100
> 	top_border 0
> 	bottom_border 75
> 	right_border 75
> 	left_border 0
> }
> create_land
> {
> 	terrain_type WATER
> 	land_percent 100
> 	top_border 0
> 	bottom_border 75
> 	right_border 0
> 	left_border 75
> }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one grass land of 65 percent for every player; a grass land of 1 percent as land 310; another a grass land of 1 percent as land 310; another a grass land of 1 percent as land 310
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one grass land of 65 percent for every player */
create_player_lands {
  terrain_type GRASS
  land_percent 65
  base_size 13
  border_fuzziness 15
  clumping_factor 15
  other_zone_avoidance_distance 5
  left_border 6
  right_border 6
  top_border 0
  bottom_border 0
  set_zone_randomly
}

/* a grass land of 1 percent as land 310 */
create_land {
  terrain_type GRASS
  land_percent 1
  base_size 3
  left_border 20
  right_border 20
  top_border 20
  bottom_border 20
  border_fuzziness 15
  clumping_factor 11
  other_zone_avoidance_distance 7
  land_id 310
}

/* another a grass land of 1 percent as land 310 */
create_land {
  terrain_type GRASS
  land_percent 1
  base_size 3
  left_border 90
  right_border 0
  top_border 20
  bottom_border 20
  border_fuzziness 15
  clumping_factor 11
  other_zone_avoidance_distance 3
  land_id 310
}

/* another a grass land of 1 percent as land 310 */
create_land {
  terrain_type GRASS
  land_percent 1
  base_size 3
  left_border 0
  right_border 90
  top_border 20
  bottom_border 20
  border_fuzziness 15
  clumping_factor 11
  other_zone_avoidance_distance 3
  land_id 310
}
```

---

### 59

> **They ask:** We build a map script together, part by part. The wish: I would like grass everywhere and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass land of 10 percent for each player; a water land of 25 percent
> Heights: 1 hill of up to 7 steps on water; 24 hills of up to 1 steps, more on larger maps
> Forests: forest of 15 percent in 24 clumps
> Ground: dirt 3 of 12 percent in 24 clumps, dirt 3 of 4 percent in 18 clumps on grass 3
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout
> Near resources: 7 gold for each player, 10 to 12 tiles from the town; 5 stone for each player, 10 to 12 tiles from the town; 6 berries for each player, 8 to 10 tiles from the town; 4 deer for each player, 18 to 24 tiles from the town; 2 boars for each player, 13 to 18 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 4 outpost for each player; 1 spearman for each player, 7 to 9 tiles from the town; 1 barracks for each player; 4 wolves, more with more players, 30 to 40 tiles from the town; 25 oak forest trees, more on larger maps, at least 10 tiles from the towns
>
> Already on the map: the ground is GRASS, WATER, GRASS3, FOREST, DIRT3.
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 7 gold for each player, 10 to 12 tiles from the town; 5 stone for each player, 10 to 12 tiles from the town; 6 berries for each player, 8 to 10 tiles from the town; 4 deer for each player, 18 to 24 tiles from the town; 2 boars for each player, 13 to 18 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 7 gold for each player, 10 to 12 tiles from the town */
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 7
}

/* 5 stone for each player, 10 to 12 tiles from the town */
create_object STONE {
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 7
}

/* 6 berries for each player, 8 to 10 tiles from the town */
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 10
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

/* 2 boars for each player, 13 to 18 tiles from the town */
create_object BOAR {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 13
  max_distance_to_players 18
}
```

---

### 60

> **They ask:** We build a map script together, part by part. The wish: something with 2 oak trees for each player and 5 gold in each of 5 groups
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass 2 land of 85 percent for every player
> Heights: a few gentle hills
> Forests: forest of 2 percent in 1 clump on grass, forest of 12 percent in 40 clumps on grass 2
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 2 to 12 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 5 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 12 to 22 tiles from the town; 2 groups of 6 gold for each player, 12 to 18 tiles from the town; 2 groups of 4 stone for each player, 12 to 18 tiles from the town; 6 berries for each player, 8 to 18 tiles from the town
> Far resources: 5 gold in each of 5 groups, at least 30 tiles from the towns; 5 stone in each of 4 groups, at least 30 tiles from the towns; 5 relics, each apart, at least 25 tiles from the towns
> Wild things: 2 oak trees for each player; 3 oak trees for each player; 19 dorado, more on larger maps; 1 tuna; 1 snapper; 6 marlin 2, more on larger maps
>
> Already on the map: the ground is WATER, MED_WATER, GRASS2, GRASS, FOREST.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 gold in each of 5 groups, at least 30 tiles from the towns; 5 stone in each of 4 groups, at least 30 tiles from the towns; 5 relics, each apart, at least 25 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 gold in each of 5 groups, at least 30 tiles from the towns */
create_object GOLD {
  number_of_groups 5
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  min_distance_group_placement 20
  max_distance_to_other_zones 7
}

/* 5 stone in each of 4 groups, at least 30 tiles from the towns */
create_object STONE {
  number_of_groups 4
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  min_distance_group_placement 20
  max_distance_to_other_zones 7
}

/* 5 relics, each apart, at least 25 tiles from the towns */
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

### 61

> **They ask:** We build a map script together, part by part. The wish: something with grass everywhere and 10 palm trees on desert
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass land of 13 percent for every player; a desert land of 30 percent
> Heights: 14 hills of up to 7 steps on grass, more on larger maps; 14 hills of up to 7 steps on dirt, more on larger maps
> Forests: pine forest of 11 percent in 8 clumps on grass, palm desert of 1 percent in 3 clumps on desert
> Ground: dirt of 3 percent in 3 clumps on desert, grass 3 of 6 percent in 8 clumps, dirt 3 of 2 percent in 24 clumps, grass of 2 percent in 30 clumps
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 7 gold on desert, more on larger maps, at least 25 tiles from the towns; 5 stone on desert, more on larger maps, at least 25 tiles from the towns; 7 gold in each of 2 groups on desert, more on larger maps, at least 25 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 10 palm trees on desert, more on larger maps; 2 wolves in each of 2 groups on desert, more on larger maps; 2 wolves for each player; 3 pine trees for each player; 20 pine trees on grass, more on larger maps; 6 hawks, more on larger maps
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
> base_terrain PALM_DESERT
>
> create_player_lands
> {
>   terrain_type GRASS2
>   land_percent 8
>   base_size 14
> }
>
> create_land
> {
>   terrain_type GRASS
>   land_percent 90
>   left_border 8
>   top_border 8
>   right_border 8
>   bottom_border 8
> }
>
> /* ****************************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass everywhere; one grass land of 13 percent for every player; a desert land of 30 percent
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass everywhere */
base_terrain GRASS

/* one grass land of 13 percent for every player */
create_player_lands {
  terrain_type GRASS
  land_percent 13
  base_size 8
  border_fuzziness 15
  clumping_factor 10
}

/* a desert land of 30 percent */
create_land {
  terrain_type DESERT
  land_percent 30
  left_border 20
  right_border 20
  top_border 20
  bottom_border 20
  base_size 10
  border_fuzziness 15
  clumping_factor 15
  other_zone_avoidance_distance 6
}
```

---

### 62

> **They ask:** We build a map script together, part by part. The wish: theres a special map with a winding forest... snake something? snake forest?
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: deep water of 20 percent in 12 clumps on med water, water 4 of 2 percent in 6 clumps on deep water
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: wolves and hawks
>
> Already on the map: the ground is MED_WATER.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: deep water of 20 percent in 12 clumps on med water, water 4 of 2 percent in 6 clumps on deep water
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* deep water of 20 percent in 12 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 12
  spacing_to_other_terrain_types 3
  land_percent 20
}

/* water 4 of 2 percent in 6 clumps on deep water */
create_terrain DLC_WATER4 {
  base_terrain DEEP_WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 9
  land_percent 2
}
```

---

### 63

> **They ask:** We build a map script together, part by part. The wish: Can we each hide in the middle of a wood, with leaves on the ground?
>
> The plan:
> Theme: Hidden towns inside one great wood
> Players: in a circle
> Lands: grass everywhere; one leaves land of 16 percent for every player; a forest land of 90 percent
> Heights: 15 hills of up to 4 steps on grass, more on larger maps
> Forests: pine forest of 4 percent in 6 clumps on grass, forest of 20 tiles in 10 clumps on leaves, pine forest of 8 percent in 100 clumps on forest
> Ground: grass 3 of 6 percent in 8 clumps on grass, dirt 3 of 5 percent in 24 clumps on leaves, grass of 2 percent in 30 clumps on leaves
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, another 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player
> Far resources: 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 6 relics, each apart, at least 25 tiles from the towns
> Wild things: 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 2 oak trees for each player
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
> base_terrain FOREST /*The entire map is covered in forest*/
>
>
> create_player_lands  /*Each call to this creates a new base for each player (so do it only once) The bases are completely grass2*/
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 9
>   clumping_factor 15
>   other_zone_avoidance_distance 20
> }
>
> create_land /*The entire land is now made into grass2 but will be 2 tiles from bases, creating a layer of 2-tile thick forest*/
> {
>   terrain_type GRASS2
>   land_percent 100
>   other_zone_avoidance_distance 2
>   land_id 230
> }
>
> create_land /*Creates a forest in the middle of the map*/
> {
>   terrain_type FOREST
>   land_percent 100
>   right_border 45
>   left_border 45
>   top_border 45
>   bottom_border 45
>   border_fuzziness 5
>   other_zone_avoidance_distance 0
>   clumping_factor 20
> }
>
> create_land /*Creates water in the middle of the map*/
> {
>   terrain_type WATER
>   land_percent 100
>   right_border 48
>   left_border 48
>   top_border 48
>   bottom_border 48
>   border_fuzziness 10
>   other_zone_avoidance_distance 0
>   clumping_factor 20
>   land_id 120
> }
>
> /* ****************************************************** */
> ```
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
  right_border 18
  left_border 18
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
  border_fuzziness 45
  zone 52
  other_zone_avoidance_distance 0
}
```

---

### 64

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
> Already on the map: the ground is not yet laid.
>
> The words of `<PLAYER_SETUP>`:
> - `random_placement`
> - `grouped_by_team`
>
> Now write part 1 of 10 and nothing else: how the players are placed: `random_placement` for a circle, or `grouped_by_team`. One or two lines, no more. The plan says: in a circle
>
> Give one ```rms block that begins with `<PLAYER_SETUP>`, with a short remark above each command that says what it is for, such as `/* the teams stand together */`. No words outside the block.

**Vitruvius:** ```rms
<PLAYER_SETUP>
/* in a circle */
random_placement
```

---

### 65

> **They ask:** We build a map script together, part by part. The wish: I want everyone inside a ring of pine forest, closed in, with the relics on the grass between us.
>
> The plan:
> Theme: A meadow shut in by pines
> Players: in a circle
> Lands: pine forest everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for every player
> Heights: a few gentle hills
> Forests: bamboo of 1 percent in 3 clumps on grass 2
> Ground: grass 3 of 4 percent in 8 clumps on grass 2, dirt 3 of 2 percent in 24 clumps on grass 2, grass of 2 percent in 30 clumps on grass 2
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, forest becomes grass, pine forest becomes grass, bamboo becomes grass
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
> Far resources: 5 relics on grass 2, 4 gold for each player, 3 groups of 3 gold, 2 groups of 4 stone
> Wild things: 2 wolves for each player; 2 bamboo trees for each player; 3 pine trees for each player; 6 hawks, more on larger maps; 3 groups of 2 wolves, more on larger maps; 30 bamboo trees, more on larger maps
>
> Already on the map: the ground is PINE_FOREST, GRASS2, GRASS, BAMBOO, GRASS3, DIRT3.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics on grass 2, 4 gold for each player, 3 groups of 3 gold, 2 groups of 4 stone
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics on grass 2 */
create_object RELIC {
  number_of_objects 5
  terrain_to_place_on GRASS2
}

/* 4 gold for each player */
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

/* 2 groups of 4 stone */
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

### 66

> **They ask:** We build a map script together, part by part. The wish: Indochina real world map with thick jungle.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: bamboo of 3 percent in 18 clumps on dirt
> Ground: grass 3 of 1 percent in 16 clumps on dirt, leaves of 2 percent in 12 clumps on dirt, dirt 2 of 1 percent in 16 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: 150 relics, each apart, at least 25 tiles from the towns
> Wild things: 2 rain trees for each player, 4 to 5 tiles from the town; 3 mangrove trees for each player, 6 to 8 tiles from the town; 25 boxturtles, more on larger maps; 3 macaw, more on larger maps; 100 mangrove trees, at least 25 tiles from the towns; 5 rockbeach on beach 2, at least 25 tiles from the towns
>
> Already on the map: the ground is LEAVES, DIRT, SNOW, DIRT3, ROAD, GRASS3.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: bamboo of 3 percent in 18 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* bamboo of 3 percent in 18 clumps on dirt */
create_terrain BAMBOO {
  base_terrain DIRT
  land_percent 3
  number_of_clumps 18
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 67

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
> Already on the map: the ground is GRASS, JUNGLE, WATER, GRASS2, PINE_FOREST, MED_WATER.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player; 3 groups of 3 gold; 2 groups of 4 stone; 3 relics, each apart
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

/* 2 groups of 4 stone */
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

/* 3 relics, each apart */
create_object RELIC {
  number_of_objects 1
  number_of_groups 3
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
```

---

### 68

> **They ask:** We build a map script together, part by part. The wish: A map with 2 oak trees for each player and pine forest of 12 percent in 30 clumps on grass.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: pine forest of 12 percent in 30 clumps on grass
> Ground: med water of 70 percent in 10 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 40 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins all players; on it water becomes grass 2, med water becomes grass 2, deep water becomes grass 2, beach becomes grass 2
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 6 gold in each of 2 groups for each player, 5 stone for each player, 6 berries for each player
> Far resources: 4 gold for each player; 5 relics, each apart
> Wild things: 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 22 dorado, more on larger maps; 1 tuna; 1 snapper; 6 marlin 2, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, PINE_FOREST, MED_WATER, DEEP_WATER.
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
> From the map SYNC_Rooster:
> ```rms
> <CONNECTION_GENERATION>
>
> create_connect_all_players_land
> {
> replace_terrain WATER GRASS2
> replace_terrain MED_WATER GRASS2
> replace_terrain DEEP_WATER GRASS2
> replace_terrain BEACH GRASS2
> terrain_cost WATER 7
> terrain_cost MED_WATER 9
> terrain_cost DEEP_WATER 15
> terrain_cost GRASS 2
> terrain_cost FOREST 7
> terrain_cost PINE_FOREST 7
> terrain_cost BEACH 7
> terrain_size WATER 5 0
> terrain_size MED_WATER 8 0
> terrain_size DEEP_WATER 8 0
> terrain_size GRASS 0 0
> terrain_size FOREST 0 0
> terrain_size PINE_FOREST 0 0
> }
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all players; on it water becomes grass 2, med water becomes grass 2, deep water becomes grass 2, beach becomes grass 2
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all players; on it water becomes grass 2, med water becomes grass 2, deep water becomes grass 2, beach becomes grass 2 */
create_connect_all_players_land {
  replace_terrain WATER GRASS2
  replace_terrain MED_WATER GRASS2
  replace_terrain DEEP_WATER GRASS2
  replace_terrain BEACH GRASS2
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost GRASS 2
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost BEACH 7
  terrain_size WATER 8 1
  terrain_size MED_WATER 8 1
  terrain_size DEEP_WATER 8 1
  terrain_size BEACH 8 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

---

[Next page](part_v1_06.md)
