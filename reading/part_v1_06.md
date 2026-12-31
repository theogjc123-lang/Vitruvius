# The workshop: from the plan to a part of the map, page 6 of 28

### 69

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
> From the map GigaRandom(Standard):
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
>
> /* CREATE THE INLAND SEA */
>
> create_land
> {
>   terrain_type                     WATER
>   land_percent                     85
>   left_border                      10
>   right_border                     10
>   top_border                       10
>   bottom_border                    10
>   border_fuzziness                 40
>   base_size                        7
>   zone 16
> }
>
> /* CREATE THE SPIRE */
>
> create_land
> {
>   terrain_type                     GRASS2
>   land_percent                     5
>   left_border                      25
>   right_border                     25
>   top_border                       25
>   bottom_border                    25
>   other_zone_avoidance_distance    10
>   zone 15
>  }
>
> create_player_lands
> {
>   terrain_type                     GRASS
>   land_percent                     50
> /* 60 */
>   base_size                        9
>   other_zone_avoidance_distance    7
>  /* set_zone_by_team */
> }
>
> /* ****************************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one snow land of 70 percent for each player; a snow land of 1 percent as land 20; a snow land of 1 percent as land 23; a snow land of 1 percent as land 24
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one snow land of 70 percent for each player */
create_player_lands {
  terrain_type SNOW
  land_percent 70
  base_size 9
  border_fuzziness 15
  set_zone_by_team
  other_zone_avoidance_distance 6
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

/* a snow land of 1 percent as land 23 */
create_land {
  terrain_type SNOW
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 23
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
}

/* a snow land of 1 percent as land 24 */
create_land {
  terrain_type SNOW
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 24
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
}
```

---

### 70

> **They ask:** We build a map script together, part by part. The wish: A map with pine forest of 10 percent in 100 clumps on dirt 3 and 27 grave on leaves.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: pine forest of 10 percent in 100 clumps on dirt 3, forest of 6 percent in 350 clumps on grass 3
> Ground: shallow of 5 percent in 100 clumps on water
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 5 sheep for each player
> Near resources: 3 stone for each player, 8 to 11 tiles from the town; 1 gold mine for each player on grass 3; 5 sheep, each apart for each player, 12 to 18 tiles from the town; 7 berries for each player, 7 to 9 tiles from the town; 4 deer for each player, 9 to 11 tiles from the town; 1 boar for each player, 7 to 13 tiles from the town
> Far resources: 10 relics on dirt 3
> Wild things: 27 grave on leaves, more on larger maps; 3 oak trees for each player; 12 hawks, more on larger maps; 12 macaw, more on larger maps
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 3 stone for each player, 8 to 11 tiles from the town; 1 gold mine for each player on grass 3; 5 sheep, each apart for each player, 12 to 18 tiles from the town; 7 berries for each player, 7 to 9 tiles from the town; 4 deer for each player, 9 to 11 tiles from the town; 1 boar for each player, 7 to 13 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 3 stone for each player, 8 to 11 tiles from the town */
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

/* 5 sheep, each apart for each player, 12 to 18 tiles from the town */
create_object SHEEP {
  number_of_objects 1
  number_of_groups 5
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 18
}

/* 7 berries for each player, 7 to 9 tiles from the town */
create_object FORAGE {
  number_of_objects 7
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}

/* 4 deer for each player, 9 to 11 tiles from the town */
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 9
  max_distance_to_players 11
}

/* 1 boar for each player, 7 to 13 tiles from the town */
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

### 71

> **They ask:** We build a map script together, part by part. The wish: I would like 16 dorado and grass everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass land of 85 percent for every player; a grass 3 land of 60 percent
> Heights: a few gentle hills
> Forests: forest of 10 percent in 12 clumps on grass, forest of 1 percent in 2 clumps on grass 3
> Ground: dirt of 12 percent in 10 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 3 gold for each player, 2 sheep for each player, 4 deer for each player, 1 boar for each player, 5 stone for each player, 6 berries for each player
> Far resources: more gold and stone, and five relics
> Wild things: 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 2 oak trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is GRASS, GRASS3, FOREST, DIRT, PALM_DESERT, DIRT3.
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 3 gold for each player, 2 sheep for each player, 4 deer for each player, 1 boar for each player, 5 stone for each player, 6 berries for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 3 gold for each player */
create_object GOLD {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  min_distance_group_placement 5
  max_distance_to_other_zones 7
}

/* 2 sheep for each player */
create_object SHEEP {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 30
}

/* 4 deer for each player */
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}

/* 1 boar for each player */
create_object BOAR {
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 2
  max_distance_to_players 4
}

/* 5 stone for each player */
create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

/* 6 berries for each player */
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 6
}
```

---

### 72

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
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map ZN@RingNothing1:
> ```rms
> <LAND_GENERATION>
> base_terrain LEAVES
> create_player_lands
> {
>     terrain_type LEAVES
>     number_of_tiles 0
>     left_border 5
>     right_border 5
>     top_border 5
>     bottom_border 5
> 	base_size 10
> 	circle_radius 40 0
> }
> ```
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
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass 2 everywhere; one grass land of 1436 tiles for every player; a cracked land of 1 percent
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass 2 everywhere */
base_terrain GRASS2

/* one grass land of 1436 tiles for every player */
create_player_lands {
  terrain_type GRASS
  number_of_tiles 1436
  base_size 16
}

/* a cracked land of 1 percent */
create_land {
  terrain_type DLC_CRACKED
  land_percent 1
  min_placement_distance 20
}
```

---

### 73

> **They ask:** We build a map script together, part by part. The wish: A map with two big lakes and ten relics, so monks matter.
>
> The plan:
> Theme: Two lakes and ten relics
> Players: in a circle
> Lands: grass everywhere; one grass 2 land of 10 percent for every player; a water land of 20 percent; another a water land of 20 percent
> Heights: a few gentle hills
> Forests: pine forest of 2 percent in 6 clumps on grass 2, forest of 10 percent in 27 clumps on grass
> Ground: med water of 2 percent in 10 clumps on water
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, beach becomes shallow
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 10 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
> Wild things: 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 2 oak trees for each player
>
> Already on the map: the ground is GRASS, GRASS2, WATER.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: pine forest of 2 percent in 6 clumps on grass 2, forest of 10 percent in 27 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* pine forest of 2 percent in 6 clumps on grass 2 */
create_terrain PINE_FOREST {
  base_terrain GRASS2
  land_percent 2
  number_of_clumps 6
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* forest of 10 percent in 27 clumps on grass */
create_terrain FOREST {
  base_terrain GRASS
  spacing_to_other_terrain_types 4
  land_percent 10
  number_of_clumps 27
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 74

> **They ask:** We build a map script together, part by part. The wish: Big lake in the middle, small hills everywhere, hawks overhead.
>
> The plan:
> Theme: Fifty small hills about a great lake
> Players: in a circle
> Lands: water everywhere; a water land of 38 percent
> Heights: 50 hills of up to 4 steps on grass, more on larger maps
> Forests: pine forest of 10 percent in 9 clumps
> Ground: med water of 30 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 14 to 22 tiles from the town; 4 deer for each player, 14 to 20 tiles from the town; 2 boars for each player, 13 to 15 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 5 relics, at least 25 tiles from the towns; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 3 pine forest trees for each player, 4 to 6 tiles from the town; 20 pine forest trees on grass, more on larger maps, at least 10 tiles from the towns; 4 hawks, more on larger maps; 400 dorado, more on larger maps; 100 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, PINE_FOREST, MED_WATER, DEEP_WATER, GRASS3, DIRT3.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player, 25 to 35 tiles from the town; 5 relics, at least 25 tiles from the towns; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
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
  min_distance_group_placement 5
  max_distance_to_other_zones 7
}

/* 5 relics, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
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

### 75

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
> Already on the map: the ground is LEAVES, DIRT, SNOW, DIRT3, ROAD.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: grass 3 of 1 percent in 16 clumps on dirt, leaves of 2 percent in 12 clumps on dirt, dirt 2 of 1 percent in 16 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* grass 3 of 1 percent in 16 clumps on dirt */
create_terrain GRASS3 {
  base_terrain DIRT
  spacing_to_other_terrain_types 0
  land_percent 1
  number_of_clumps 16
  terrain_mask 1
}

/* leaves of 2 percent in 12 clumps on dirt */
create_terrain LEAVES {
  base_terrain DIRT
  land_percent 2
  number_of_clumps 12
  set_avoid_player_start_areas
  set_scale_by_groups
  terrain_mask 1
}

/* dirt 2 of 1 percent in 16 clumps on dirt */
create_terrain DIRT2 {
  base_terrain DIRT
  spacing_to_other_terrain_types 0
  land_percent 1
  number_of_clumps 16
  terrain_mask 1
}
```

---

### 76

> **They ask:** We build a map script together, part by part. The wish: East Africa, real world style, savannah and heat.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 7 hills of up to 3 steps, more on larger maps; another 7 hills of up to 3 steps, more on larger maps; 7 hills of up to 1 steps, more on larger maps
> Forests: jungle of 3 percent in 7 clumps on grass 2, junglegrass of 6 percent in 19 clumps on grass 2, jungle of 3 percent in 6 clumps on grass, forest of 2 percent in 8 clumps on grass 3
> Ground: dirt 3 of 2 percent in 6 clumps on grass, desert of 4 percent in 12 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: 25 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS2, GRASS, GRASS3, DIRT3, ROAD, DIRT, DESERT, JUNGLE, FOREST, PALM_DESERT.
>
> The words of `<ELEVATION_GENERATION>`:
> - `create_elevation` may hold: base_terrain TYPE; number_of_clumps N; set_scale_by_size; set_scale_by_groups; spacing N; enable_balanced_elevation
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> From the map real_world_madagascar:
> ```rms
> <ELEVATION_GENERATION>
>
> create_elevation        5
> {
>   base_terrain                DIRT3
>   number_of_clumps 		7
>   number_of_tiles 		800
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        1
> {
>   base_terrain                GRASS2
>   number_of_clumps 		7
>   number_of_tiles 		800
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
>
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 7 hills of up to 3 steps, more on larger maps; another 7 hills of up to 3 steps, more on larger maps; 7 hills of up to 1 steps, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 7 hills of up to 3 steps, more on larger maps */
create_elevation 3 {
  base_terrain DESERT
  number_of_clumps 7
  number_of_tiles 800
  set_scale_by_groups
  set_scale_by_size
}

/* another 7 hills of up to 3 steps, more on larger maps */
create_elevation 3 {
  base_terrain DIRT
  number_of_clumps 7
  number_of_tiles 800
  set_scale_by_groups
  set_scale_by_size
}

/* 7 hills of up to 1 steps, more on larger maps */
create_elevation 1 {
  base_terrain GRASS
  number_of_clumps 7
  number_of_tiles 800
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 77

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
> Already on the map: the ground is GRASS3, WATER, MED_WATER, DEEP_WATER, PINE_FOREST.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: dirt 3 of 20 percent in 32 clumps on grass 3
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* dirt 3 of 20 percent in 32 clumps on grass 3 */
create_terrain DIRT3 {
  base_terrain GRASS3
  land_percent 20
  number_of_clumps 32
  set_scale_by_groups
}
```

---

### 78

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 2 oak trees for each player and palm desert of 25 tiles in 5 clumps on desert, please.
>
> The plan:
> Theme: As the wish says
> Players: grouped by team
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: palm desert of 25 tiles in 5 clumps on desert, forest of 10 percent in 13 clumps on grass 3, forest of 2 percent in 20 clumps on grass
> Ground: med water of 1 percent in 10 clumps on water
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 7 to 9 tiles from the town
> Near resources: 2 sheep for each player, 12 to 18 tiles from the town; 4 deer for each player, 10 to 13 tiles from the town; 1 boar for each player, 8 to 10 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 10 to 14 tiles from the town; 4 gold for each player, 10 to 15 tiles from the town
> Far resources: 5 relics; 3 groups of 3 gold, more on larger maps; 2 groups of 3 stone, more on larger maps
> Wild things: 2 oak trees for each player; 3 oak trees for each player; 25 shore fish, more on larger maps; 15 dorado on med water, more on larger maps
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

### 79

> **They ask:** We build a map script together, part by part. The wish: A map with 4 gold in each of 100 groups and palm desert of 8 percent in 30 clumps on dirt.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 30 hills of up to 7 steps on dirt, more on larger maps
> Forests: palm desert of 8 percent in 30 clumps on dirt, palm desert of 4 percent in 20 clumps on desert
> Ground: shallow of 6 percent in 8 clumps on desert
> Roads and fords: a way that joins all players; on it water becomes grass 2, beach becomes grass 2
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; another 1 boar for each player, 16 to 22 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town; 5 gold for each player, 12 to 16 tiles from the town; 2 groups of 2 sheep for each player, 14 to 24 tiles from the town
> Far resources: 4 gold in each of 100 groups; 3 stone in each of 100 groups; 3 relics, each apart
> Wild things: 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 2 pine trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is SHALLOW, DIRT, DESERT, PALM_DESERT.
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
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all players; on it water becomes grass 2, beach becomes grass 2
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all players; on it water becomes grass 2, beach becomes grass 2 */
create_connect_all_players_land {
  replace_terrain WATER GRASS2
  replace_terrain BEACH GRASS2
  terrain_cost WATER 40
  terrain_cost FOREST 1
  terrain_cost PINE_FOREST 1
  terrain_cost SHALLOW 1
  terrain_cost GRASS 3
  terrain_cost GRASS2 1
  terrain_cost GRASS3 3
  terrain_cost BEACH 40
  terrain_size WATER 15 0
  terrain_size BEACH 7 0
  terrain_size GRASS 0 0
  terrain_size GRASS2 0 0
  terrain_size GRASS3 0 0
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

---

### 80

> **They ask:** We build a map script together, part by part. The wish: A map with 2 oak trees for each player and desert everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: desert everywhere; one desert land of 50 percent for every player; a grass 2 land of 25 percent as land 3
> Heights: a few gentle hills
> Forests: palm desert of 5 percent in 100 clumps on desert, jungle of 3 percent in 20 clumps on grass 2
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 5 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 12 to 22 tiles from the town; 2 groups of 6 gold for each player, 12 to 18 tiles from the town; 2 groups of 4 stone for each player, 12 to 18 tiles from the town; 6 berries for each player, 8 to 18 tiles from the town
> Far resources: 5 groups of 5 gold, at least 30 tiles from the towns; 4 groups of 5 stone, at least 30 tiles from the towns; 5 relics, each apart, at least 25 tiles from the towns
> Wild things: 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 19 dorado, more on larger maps; 1 tuna; 1 snapper; 6 marlin 2, more on larger maps
>
> Already on the map: the ground is DESERT, GRASS2. Lands with numbers: 3.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: palm desert of 5 percent in 100 clumps on desert, jungle of 3 percent in 20 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* palm desert of 5 percent in 100 clumps on desert */
create_terrain PALM_DESERT {
  base_terrain DESERT
  spacing_to_other_terrain_types 5
  land_percent 5
  number_of_clumps 100
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* jungle of 3 percent in 20 clumps on grass 2 */
create_terrain JUNGLE {
  base_terrain GRASS2
  spacing_to_other_terrain_types 0
  land_percent 3
  number_of_clumps 20
}
```

---

### 81

> **They ask:** We build a map script together, part by part. The wish: an open map with loads of hills, i like fighting uphill for some reason
>
> The plan:
> Theme: Open grass, broken by eighty hills
> Players: in a circle
> Lands: grass everywhere; one grass land of 16 percent for each player
> Heights: 80 hills of up to 7 steps, more on larger maps
> Forests: forest of 7 percent in 14 clumps on grass, forest of 4 percent in 10 clumps on grass, pine forest of 2 percent in 16 clumps on dirt 3, pine forest of 2 percent in 12 clumps on dirt
> Ground: grass 2 of 2 percent in 24 clumps on grass, dirt 2 of 2 percent in 24 clumps on dirt 3
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep in each of 2 groups for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 4 hawks; 2 oak trees for each player; 3 oak trees for each player; 2 wolves for each player; 2 wolves, each apart, more on larger maps
>
> Already on the map: the ground is GRASS, DIRT3, DIRT.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: forest of 7 percent in 14 clumps on grass, forest of 4 percent in 10 clumps on grass, pine forest of 2 percent in 16 clumps on dirt 3, pine forest of 2 percent in 12 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* forest of 7 percent in 14 clumps on grass */
create_terrain FOREST {
  base_terrain GRASS
  land_percent 7
  number_of_clumps 14
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* forest of 4 percent in 10 clumps on grass */
create_terrain FOREST {
  base_terrain GRASS
  land_percent 4
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* pine forest of 2 percent in 16 clumps on dirt 3 */
create_terrain PINE_FOREST {
  base_terrain DIRT3
  land_percent 2
  number_of_clumps 16
  height_limits 3 7
  spacing_to_other_terrain_types 1
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* pine forest of 2 percent in 12 clumps on dirt */
create_terrain PINE_FOREST {
  base_terrain DIRT
  spacing_to_other_terrain_types 2
  land_percent 2
  number_of_clumps 12
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 82

> **They ask:** We build a map script together, part by part. The wish: something with jungle of 16 percent in 8 clumps and 2 wolves for each player
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: jungle of 16 percent in 8 clumps
> Ground: grass 2 of 10 percent in 6 clumps on grass
> Roads and fords: a way that joins all players; on it jungle becomes grass
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 2 to 12 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 12 to 30 tiles from the town; 4 deer for each player, 10 to 22 tiles from the town; 2 boars, each apart for each player, 12 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
> Far resources: 4 gold for each player; 3 gold in each of 3 groups; 2 groups of 4 stone; 5 relics, each apart
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town; 25 shore fish, more on larger maps; 2 dorado, more on larger maps
>
> Already on the map: the ground is JUNGLE, GRASS, GRASS2.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player; 3 gold in each of 3 groups; 2 groups of 4 stone; 5 relics, each apart
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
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

/* 3 gold in each of 3 groups */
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

[Next page](part_v1_07.md)
