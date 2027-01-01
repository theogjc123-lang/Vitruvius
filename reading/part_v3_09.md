# More parts of real maps, page 9 of 15

### 122

> **They ask:** We build a map script together, part by part. The wish: something with 5 jungle trees and jungle of 10 percent in 9 clumps on grass
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; a grass 2 land of 30 percent as land 190
> Heights: a few gentle hills
> Forests: jungle of 10 percent in 9 clumps on grass, jungle of 2 percent in 3 clumps on grass 2
> Ground: med water of 20 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 25 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins the members of each team; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 4 gold for each player; 3 stone on land 190 on grass 2, more on larger maps; 3 gold in each of 2 groups on land 190 on grass 2, more on larger maps; 5 relics
> Wild things: 5 jungle trees, each apart on land 190 on grass 2, more on larger maps; 2 wolves for each player, 30 to 40 tiles from the town; 3 jungle trees for each player, 4 to 6 tiles from the town; 20 jungle trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, GRASS2, JUNGLE, MED_WATER, DEEP_WATER, GRASS3, DIRT3. Lands with numbers: 190.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player; 3 stone on land 190 on grass 2, more on larger maps; 3 gold in each of 2 groups on land 190 on grass 2, more on larger maps; 5 relics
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

/* 3 stone on land 190 on grass 2, more on larger maps */
create_object STONE {
  terrain_to_place_on GRASS2
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement 18
  max_distance_to_other_zones 7
  place_on_specific_land_id 190
}

/* 3 gold in each of 2 groups on land 190 on grass 2, more on larger maps */
create_object GOLD {
  terrain_to_place_on GRASS2
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement 18
  max_distance_to_other_zones 7
  place_on_specific_land_id 190
}

/* 5 relics */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
```

---

### 123

> **They ask:** We build a map script together, part by part. The wish: A map with 5 relics and 3 macaw.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: palm desert of 2 percent in 12 clumps on desert, jungle of 5 percent in 32 clumps on grass 2
> Ground: dirt of 2 percent in 32 clumps on desert, dirt of 3 percent in 32 clumps on grass 2
> Roads and fords: a way that joins all lands; on it jungle becomes grass 2
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, 4 gold for each player
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, DESERT, GRASS2, PALM_DESERT, JUNGLE, MED_WATER, DIRT.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map RELIC_PONDS_AP:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_lands
> {
>   replace_terrain WATER BEACH
>   replace_terrain SHALLOW BEACH
>   terrain_cost WATER 4
>   terrain_cost FOREST 7
>   terrain_cost JUNGLE 7
>   terrain_cost BEACH 4
>   terrain_size WATER 4 1
>   terrain_size BEACH 3 1
>   terrain_size GRASS 0 0
>   terrain_size FOREST 3 1
>   terrain_size PINE_FOREST 3 1
> }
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
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all lands; on it jungle becomes grass 2
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all lands; on it jungle becomes grass 2 */
create_connect_all_lands {
  replace_terrain JUNGLE GRASS2
  terrain_size JUNGLE 2 0
  terrain_cost JUNGLE 3
}
```

---

### 124

> **They ask:** We build a map script together, part by part. The wish: A map with 1 dorado and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass 3 land of 15 percent for every player; a grass land of 40 percent as land 10; a grass 2 land of 3 percent as land 11; another grass 2 land of 3 percent as land 11
> Heights: 50 hills of up to 7 steps on grass, more on larger maps
> Forests: pine forest of 3 percent in 3 clumps, pine forest of 3 percent in 5 clumps on grass 3, pine forest of 1 percent in 1 clump on grass 2
> Ground: grass of 3 percent in 3 clumps on grass 3
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 8 to 12 tiles from the town; 5 stone for each player, 10 to 14 tiles from the town; 5 berries for each player, 10 to 12 tiles from the town; 2 sheep for each player, 14 to 18 tiles from the town; 4 deer for each player, 16 to 20 tiles from the town
> Far resources: 5 relics, 7 gold on land 10, 2 groups of 5 gold on land 10, 4 gold on land 10, 3 gold on land 10
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 19 dorado, more on larger maps
>
> Already on the map: the ground is WATER, GRASS3, GRASS, GRASS2, PINE_FOREST. Lands with numbers: 10, 11.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, 7 gold on land 10, 2 groups of 5 gold on land 10, 4 gold on land 10, 3 gold on land 10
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

/* 7 gold on land 10 */
create_object GOLD {
  number_of_groups 1
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 7
  max_distance_to_other_zones 7
  place_on_specific_land_id 10
}

/* 2 groups of 5 gold on land 10 */
create_object GOLD {
  number_of_groups 2
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 7
  max_distance_to_other_zones 7
  place_on_specific_land_id 10
}

/* 4 gold on land 10 */
create_object GOLD {
  number_of_groups 1
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 7
  max_distance_to_other_zones 7
  place_on_specific_land_id 10
}

/* 3 gold on land 10 */
create_object GOLD {
  number_of_groups 1
  number_of_objects 3
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 7
  max_distance_to_other_zones 7
  place_on_specific_land_id 10
}
```

---

### 125

> **They ask:** We build a map script together, part by part. The wish: something with 5 relics and jungle of 12 percent in 30 clumps on grass 2
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: jungle of 12 percent in 30 clumps on grass 2
> Ground: water of 1 percent in 4 clumps on jungle, med water of 1 percent in 4 clumps on water
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 13 dorado, more on larger maps
>
> Already on the map: the ground is GRASS2, GRASS, JUNGLE.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: jungle of 12 percent in 30 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* jungle of 12 percent in 30 clumps on grass 2 */
create_terrain JUNGLE {
  base_terrain GRASS2
  land_percent 12
  number_of_clumps 30
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 126

> **They ask:** We build a map script together, part by part. The wish: something with grass everywhere and pine forest of 2 percent in 6 clumps on grass 2
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass 2 land of 10 percent for every player; a water land of 20 percent; another water land of 20 percent
> Heights: a few gentle hills
> Forests: pine forest of 2 percent in 6 clumps on grass 2, forest of 10 percent in 27 clumps on grass
> Ground: med water of 2 percent in 10 clumps on water
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, beach becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, 4 gold for each player, 3 gold in each of 3 groups, 4 stone in each of 2 groups
> Wild things: 3 hawks; 22 dorado, more on larger maps; 22 tuna, more on larger maps; 22 snapper, more on larger maps; 8 marlin 2, more on larger maps; 25 shore fish, more on larger maps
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass everywhere; one grass 2 land of 10 percent for every player; a water land of 20 percent; another water land of 20 percent
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass everywhere */
base_terrain GRASS

/* one grass 2 land of 10 percent for every player */
create_player_lands {
  terrain_type GRASS2
  land_percent 10
  base_size 8
  border_fuzziness 10
  set_zone_by_team
  other_zone_avoidance_distance 1
}

/* a water land of 20 percent */
create_land {
  terrain_type WATER
  land_percent 20
  right_border 33
  left_border 64
  top_border 1
  bottom_border 20
  border_fuzziness 15
  clumping_factor 5
}

/* another water land of 20 percent */
create_land {
  terrain_type WATER
  land_percent 20
  right_border 64
  left_border 33
  top_border 20
  bottom_border 1
  border_fuzziness 15
  clumping_factor 5
}
```

---

### 127

> **They ask:** We build a map script together, part by part. The wish: something with snow forest of 9 percent in 10 clumps on snow and 3 hawks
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
> Already on the map: the ground is ICE, SNOW, SNOW_FOREST, DIRT_SNOW, GRASS_SNOW, WATER. Lands with numbers: 20, 25.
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 14 hills of up to 7 steps on snow, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 14 hills of up to 7 steps on snow, more on larger maps */
create_elevation 7 {
  base_terrain SNOW
  number_of_clumps 14
  number_of_tiles 1000
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 128

> **They ask:** We build a map script together, part by part. The wish: I would like 3 hawks and pine forest of 10 percent in 12 clumps on grass.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: pine forest of 10 percent in 12 clumps on grass
> Ground: leaves of 5 percent in 34 clumps on grass, leaves of 4 percent in 30 clumps on grass, grass 3 of 6 percent in 14 clumps on grass
> Roads and fords: a way that joins the members of each team; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, beach becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 3 hawks; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS, WATER, PINE_FOREST, FOREST.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: leaves of 5 percent in 34 clumps on grass, leaves of 4 percent in 30 clumps on grass, grass 3 of 6 percent in 14 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* leaves of 5 percent in 34 clumps on grass */
create_terrain LEAVES {
  base_terrain GRASS
  set_avoid_player_start_areas
  land_percent 5
  number_of_clumps 34
  set_scale_by_groups
}

/* leaves of 4 percent in 30 clumps on grass */
create_terrain LEAVES {
  base_terrain GRASS
  number_of_clumps 30
  spacing_to_other_terrain_types 0
  land_percent 4
  set_scale_by_size
}

/* grass 3 of 6 percent in 14 clumps on grass */
create_terrain GRASS3 {
  base_terrain GRASS
  number_of_clumps 14
  spacing_to_other_terrain_types 0
  land_percent 6
  set_scale_by_size
}
```

---

### 129

> **They ask:** We build a map script together, part by part. The wish: I would like 5 relics and pine forest of 14 percent in 25 clumps on grass 2.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: shallow everywhere; one grass 2 land of 87 percent for each player
> Heights: a few gentle hills
> Forests: pine forest of 14 percent in 25 clumps on grass 2
> Ground: leaves of 40 percent in 10 clumps on grass 2, water of 5 percent in 25 clumps on shallow
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is SHALLOW, GRASS2, PINE_FOREST.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: leaves of 40 percent in 10 clumps on grass 2, water of 5 percent in 25 clumps on shallow
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* leaves of 40 percent in 10 clumps on grass 2 */
create_terrain LEAVES {
  base_terrain GRASS2
  number_of_clumps 10
  spacing_to_other_terrain_types 2
  land_percent 40
}

/* water of 5 percent in 25 clumps on shallow */
create_terrain WATER {
  base_terrain SHALLOW
  number_of_clumps 25
  spacing_to_other_terrain_types 2
  land_percent 5
}
```

---

### 130

> **They ask:** We build a map script together, part by part. The wish: A map with palm desert of 10 percent in 24 clumps on dirt and 13 dorado.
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
> Near resources: 2 groups of 2 turkeys for each player on grass 2, 6 berries for each player, 5 berries for each player on grass 2, 5 deer for each player on grass 2
> Far resources: 5 relics, each apart
> Wild things: 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 10 jungle trees on grass 2, more on larger maps
>
> Already on the map: the ground is GRASS2, GRASS.
>
> The words of `<ELEVATION_GENERATION>`:
> - `create_elevation` may hold: base_terrain TYPE; number_of_clumps N; set_scale_by_size; set_scale_by_groups; spacing N; enable_balanced_elevation
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map real_world_eastafrica:
> ```rms
> <ELEVATION_GENERATION>
>
> create_elevation        3
> {
>   base_terrain                DESERT
>   number_of_clumps 		7
>   number_of_tiles 		800
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        3
> {
>   base_terrain                DIRT
>   number_of_clumps 		7
>   number_of_tiles 		800
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        1
> {
>   base_terrain                GRASS
>   number_of_clumps 		7
>   number_of_tiles 		800
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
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
>
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 30 hills of up to 7 steps on grass 2, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 30 hills of up to 7 steps on grass 2, more on larger maps */
create_elevation 7 {
  base_terrain GRASS2
  number_of_clumps 30
  number_of_tiles 100000
  set_scale_by_groups
  set_scale_by_size
  spacing 3
}
```

---

### 131

> **They ask:** We build a map script together, part by part. The wish: A map with snow forest of 14 percent in 13 clumps on snow and snow everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: snow everywhere; one snow land of 25 percent for each player
> Heights: 15 hills of up to 7 steps on snow, more on larger maps
> Forests: snow forest of 14 percent in 13 clumps on snow
> Ground: grass snow of 10 percent in 40 clumps on snow, dirt snow of 1 percent in 15 clumps on grass snow
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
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
> From the map NC_WHITE_ARABIA:
> ```rms
> <LAND_GENERATION>
> base_terrain SNOW
>
> create_player_lands
> {
> 	terrain_type					SNOW
> 	land_percent					25
> 	base_size						9
> 	other_zone_avoidance_distance	7
> 	border_fuzziness				15
> 	clumping_factor					15
> 	set_zone_by_team
> }
>
> /* ****************************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: snow everywhere; one snow land of 25 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* snow everywhere */
base_terrain SNOW

/* one snow land of 25 percent for each player */
create_player_lands {
  terrain_type SNOW
  land_percent 25
  base_size 9
  other_zone_avoidance_distance 7
  border_fuzziness 15
  clumping_factor 15
  set_zone_by_team
}
```

---

### 132

> **They ask:** We build a map script together, part by part. The wish: I would like forest of 6 percent in 9 clumps on grass and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 30 percent for each player
> Heights: a few gentle hills
> Forests: forest of 6 percent in 9 clumps on grass, forest of 2 percent in 3 clumps on grass 2
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, GRASS2, FOREST. Lands with numbers: 30.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> From the map RELIC_PONDS_AP:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_lands
> {
>   replace_terrain WATER BEACH
>   replace_terrain SHALLOW BEACH
>   terrain_cost WATER 4
>   terrain_cost FOREST 7
>   terrain_cost JUNGLE 7
>   terrain_cost BEACH 4
>   terrain_size WATER 4 1
>   terrain_size BEACH 3 1
>   terrain_size GRASS 0 0
>   terrain_size FOREST 3 1
>   terrain_size PINE_FOREST 3 1
> }
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow */
create_connect_all_lands {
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
  terrain_size WATER 2 1
  terrain_size MED_WATER 2 1
  terrain_size DEEP_WATER 2 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

---

### 133

> **They ask:** We build a map script together, part by part. The wish: something with 24 hills of up to 3 steps and 4 gold for each player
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player; 10 relics on dirt snow, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 4 gold for each player */
create_object GOLD {
  number_of_objects 4
  set_tight_grouping
  group_placement_radius 3
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 25
  max_distance_to_players 35
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

/* 10 relics on dirt snow, more on larger maps */
create_object RELIC {
  number_of_objects 10
  set_gaia_object_only
  terrain_to_place_on DIRT_SNOW
  temp_min_distance_group_placement 3
  set_scaling_to_map_size
}
```

---

### 134

> **They ask:** We build a map script together, part by part. The wish: A map with 4 gold for each player and 15 hills of up to 7 steps on dirt.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 20 percent for every player
> Heights: 15 hills of up to 7 steps on dirt, more on larger maps
> Forests: palm desert of 5 percent in 13 clumps on dirt
> Ground: med water of 2 percent in 3 clumps on water, deep water of 1 percent in 6 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 7 gold for each player
> Far resources: 4 gold for each player, 25 to 32 tiles from the town; 4 stone for each player, 22 to 28 tiles from the town; 3 gold, more on larger maps, at least 40 tiles from the towns; 3 stone, more on larger maps, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 30 palm trees, more on larger maps, at least 20 tiles from the towns; 2 wolves for each player, 32 to 45 tiles from the town; 6 shore fish, more on larger maps; 6 dorado, more on larger maps
>
> Already on the map: the ground is DIRT, PALM_DESERT, WATER.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: med water of 2 percent in 3 clumps on water, deep water of 1 percent in 6 clumps on med water
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* med water of 2 percent in 3 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 3
  spacing_to_other_terrain_types 2
  land_percent 2
}

/* deep water of 1 percent in 6 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 3
  land_percent 1
}
```

---

### 135

> **They ask:** We build a map script together, part by part. The wish: A map with 5 relics and pine forest of 12 percent in 22 clumps.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: pine forest everywhere; one grass land of 45 percent for each player
> Heights: a few gentle hills
> Forests: pine forest of 12 percent in 22 clumps
> Ground: water of 10 percent in 7 clumps on pine forest, med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water
> Roads and fords: a way that joins all lands; on it pine forest becomes grass
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
> Wild things: 3 hawks; 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: pine forest everywhere; one grass land of 45 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* pine forest everywhere */
base_terrain PINE_FOREST

/* one grass land of 45 percent for each player */
create_player_lands {
  terrain_type GRASS
  land_percent 45
  base_size 14
  border_fuzziness 15
  clumping_factor 15
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
}
```

---

### 136

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 4 gold in each of 100 groups and palm desert of 8 percent in 30 clumps on dirt, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 30 hills of up to 7 steps on dirt, more on larger maps
> Forests: palm desert of 8 percent in 30 clumps on dirt, palm desert of 4 percent in 20 clumps on desert
> Ground: shallow of 6 percent in 8 clumps on desert
> Roads and fords: a way that joins all players; on it water becomes grass 2, beach becomes grass 2
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 6 berries for each player, 1 boar for each player, another 1 boar for each player, 4 stone for each player, 5 gold for each player, 2 groups of 2 sheep for each player
> Far resources: 4 gold in each of 100 groups, at least 30 tiles from the towns; 3 stone in each of 100 groups, at least 30 tiles from the towns; 2 relics, each apart, at least 25 tiles from the towns
> Wild things: 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 2 pine trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is SHALLOW, DIRT, DESERT, PALM_DESERT.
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
> 	number_of_objects 2
> 	min_distance_group_placement 1
> 	temp_min_distance_group_placement 30
> 	terrain_to_place_on ICE
> }
> ```
>
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold in each of 100 groups, at least 30 tiles from the towns; 3 stone in each of 100 groups, at least 30 tiles from the towns; 2 relics, each apart, at least 25 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 4 gold in each of 100 groups, at least 30 tiles from the towns */
create_object GOLD {
  number_of_groups 100
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 40
}

/* 3 stone in each of 100 groups, at least 30 tiles from the towns */
create_object STONE {
  number_of_groups 100
  number_of_objects 3
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 40
}

/* 2 relics, each apart, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 1
  number_of_groups 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}
```

---

[Next page](part_v3_10.md)
