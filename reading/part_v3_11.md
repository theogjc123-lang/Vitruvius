# More parts of real maps, page 11 of 15

### 152

> **They ask:** We build a map script together, part by part. The wish: A map with 5 relics and grass everywhere.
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
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map SYNC_Valley:
> ```rms
> <LAND_GENERATION>
>
> base_terrain DESERT
>
> create_player_lands
> {
> terrain_type GRASS
> base_size 14
> land_percent 100
> set_zone_by_team
> other_zone_avoidance_distance 18
> base_elevation 2
> }
>
> create_land
> {
> terrain_type DESERT
> base_size 4
> land_percent 100
> top_border  33
> bottom_border 33
> left_border 33
> right_border 33
> }
> ```
> From the map WSVG_Atacama:
> ```rms
> <LAND_GENERATION>
>
> /* Random Terrain Types */
>
> base_terrain DESERT
>
> create_player_lands
> {
>      terrain_type DESERT
>      land_percent 50
>      base_size 20
>      border_fuzziness 20
>      clumping_factor 20
>      left_border 5
>      right_border 5
>      top_border 5
>      bottom_border 5
>      /* no zone given, each player in seperate zone */
>      other_zone_avoidance_distance 0
> }
>
> create_land
> {
>      terrain_type GRASS2
>      land_percent 25
>      border_fuzziness 10
>      clumping_factor 15
>      land_id 3
>      left_border 26
>      right_border 26
>      top_border 26
>      bottom_border 26
> }
>
> /* **************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass everywhere; one desert land of 3 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass everywhere */
base_terrain GRASS

/* one desert land of 3 percent for each player */
create_player_lands {
  terrain_type DESERT
  land_percent 3
  base_size 12
  other_zone_avoidance_distance 3
}
```

---

### 153

> **They ask:** We build a map script together, part by part. The wish: something with deep water everywhere and pine forest of 8 percent in 14 clumps on grass
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: deep water everywhere; one grass land of 56 percent for every player
> Heights: a few gentle hills
> Forests: pine forest of 8 percent in 14 clumps on grass
> Ground: med water of 35 percent in 10 clumps on water, deep water of 8 percent in 6 clumps on med water, deep water of 1 percent in 20 clumps on med water
> Roads and fords: a way that joins all lands; on it water becomes beach, med water becomes beach, deep water becomes beach
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 3 hawks; 2 pine forest trees for each player, 4 to 5 tiles from the town; 3 pine forest trees for each player, 6 to 8 tiles from the town
>
> Already on the map: the ground is DEEP_WATER, GRASS.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: pine forest of 8 percent in 14 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* pine forest of 8 percent in 14 clumps on grass */
create_terrain PINE_FOREST {
  base_terrain GRASS
  land_percent 8
  number_of_clumps 14
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 154

> **They ask:** We build a map script together, part by part. The wish: something with shallow everywhere and forest of 4 percent in 15 clumps on grass
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: shallow everywhere; one grass land of 14 percent for every player; a grass 2 land of 1 percent as land 20; a grass 3 land of 1 percent as land 23; a grass land of 1 percent as land 24
> Heights: a few gentle hills
> Forests: forest of 4 percent in 15 clumps on grass, pine forest of 6 percent in 120 clumps on grass 3
> Ground: grass of 30 percent in 80 clumps on shallow, water of 20 percent in 100 clumps on shallow, grass 3 of 8 percent in 16 clumps on grass, grass 2 of 4 percent in 24 clumps on grass, dirt 3 of 10 percent in 20 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: shallow everywhere; one grass land of 14 percent for every player; a grass 2 land of 1 percent as land 20; a grass 3 land of 1 percent as land 23; a grass land of 1 percent as land 24
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* shallow everywhere */
base_terrain SHALLOW

/* one grass land of 14 percent for every player */
create_player_lands {
  terrain_type GRASS
  land_percent 14
  base_size 14
  border_fuzziness 15
  set_zone_by_team
  other_zone_avoidance_distance 6
}

/* a grass 2 land of 1 percent as land 20 */
create_land {
  terrain_type GRASS2
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 20
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
}

/* a grass 3 land of 1 percent as land 23 */
create_land {
  terrain_type GRASS3
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 23
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
}

/* a grass land of 1 percent as land 24 */
create_land {
  terrain_type GRASS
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

### 155

> **They ask:** We build a map script together, part by part. The wish: A map with 1 dorado and palm desert everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: palm desert everywhere; one grass 2 land of 15 percent for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all lands; on it palm desert becomes grass 2
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 19 dorado, more on larger maps
>
> Already on the map: the ground is PALM_DESERT, GRASS2, DIRT.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map ES@Canals_v2:
> ```rms
> <CONNECTION_GENERATION>
>
> create_connect_all_players_land
> {
>   replace_terrain GRASS         WATER
>   replace_terrain GRASS3        WATER
>   replace_terrain LEAVES        WATER
>   replace_terrain WATER         WATER
>   replace_terrain BEACH         WATER
>   replace_terrain PALM_DESERT   WATER
>   terrain_cost    GRASS         4
>   terrain_cost    GRASS3        4
>   terrain_cost    LEAVES        4
>   terrain_cost    WATER         4
>   terrain_cost    BEACH         4
>   terrain_cost    PALM_DESERT   8
>   terrain_size    GRASS         1       0
>   terrain_size    GRASS3        1       0
>   terrain_size    LEAVES        1       0
>   terrain_size    WATER         2       1
>   terrain_size    BEACH         1       0
>   terrain_size    PALM_DESERT   1       0
> }
> ```
> From the map MEATBALLS:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_teams_lands
> {
>   replace_terrain DESERT WATER
>   replace_terrain PALM_DESERT MED_WATER
>   terrain_cost DESERT 1
>   terrain_cost PALM_DESERT 1
>   terrain_size WATER 5 0
>   terrain_size MED_WATER 5 0
> }
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all lands; on it palm desert becomes grass 2
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all lands; on it palm desert becomes grass 2 */
create_connect_all_lands {
  replace_terrain PALM_DESERT GRASS2
  terrain_cost PALM_DESERT 3
  terrain_size PALM_DESERT 6 1
}
```

---

### 156

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 4 gold for each player and snow everywhere, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: snow everywhere; one snow land of 30 percent for every player; a ice land of 60 percent
> Heights: 12 hills of up to 7 steps on snow, more on larger maps
> Forests: snow forest of 9 percent in 12 clumps on snow
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 7 gold for each player
> Far resources: 4 gold for each player, 27 to 33 tiles from the town; 2 groups of 3 gold, more on larger maps, at least 45 tiles from the towns; 3 stone, more on larger maps, at least 45 tiles from the towns; 5 relics on ice, at least 22 tiles from the towns
> Wild things: 2 snowpine trees for each player; 3 snowpine trees for each player; 30 snowpine trees, more on larger maps; 2 wolves for each player; 2 wolves, each apart, more on larger maps
>
> Already on the map: the ground is SNOW, ICE, SNOW_FOREST.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player, 27 to 33 tiles from the town; 2 groups of 3 gold, more on larger maps, at least 45 tiles from the towns; 3 stone, more on larger maps, at least 45 tiles from the towns; 5 relics on ice, at least 22 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 4 gold for each player, 27 to 33 tiles from the town */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 27
  max_distance_to_players 33
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}

/* 2 groups of 3 gold, more on larger maps, at least 45 tiles from the towns */
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 45
  set_scaling_to_map_size
  temp_min_distance_group_placement 18
  min_distance_group_placement 12
}

/* 3 stone, more on larger maps, at least 45 tiles from the towns */
create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 45
  set_scaling_to_map_size
  temp_min_distance_group_placement 20
  min_distance_group_placement 12
}

/* 5 relics on ice, at least 22 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  min_distance_group_placement 5
  temp_min_distance_group_placement 15
  terrain_to_place_on ICE
}
```

---

### 157

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 14 hills of up to 7 steps on snow and 3 hawks, please.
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
> Already on the map: the ground is ICE, SNOW, SNOW_FOREST. Lands with numbers: 20, 25.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: dirt snow of 9 percent in 8 clumps on snow, grass snow of 2 percent in 24 clumps on snow, water of 0 percent in 8 clumps on ice
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* dirt snow of 9 percent in 8 clumps on snow */
create_terrain DIRT_SNOW {
  base_terrain SNOW
  number_of_clumps 8
  spacing_to_other_terrain_types 0
  land_percent 9
  set_scale_by_size
}

/* grass snow of 2 percent in 24 clumps on snow */
create_terrain GRASS_SNOW {
  base_terrain SNOW
  number_of_clumps 24
  spacing_to_other_terrain_types 0
  land_percent 2
  set_scale_by_size
}

/* water of 0 percent in 8 clumps on ice */
create_terrain WATER {
  base_terrain ICE
  number_of_clumps 8
  spacing_to_other_terrain_types 2
  land_percent 0
  set_scale_by_size
}
```

---

### 158

> **They ask:** We build a map script together, part by part. The wish: I would like deep water everywhere and pine forest of 8 percent in 14 clumps on grass.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: deep water everywhere; one grass land of 56 percent for every player
> Heights: a few gentle hills
> Forests: pine forest of 8 percent in 14 clumps on grass
> Ground: med water of 35 percent in 10 clumps on water, deep water of 8 percent in 6 clumps on med water, deep water of 1 percent in 20 clumps on med water
> Roads and fords: a way that joins all lands; on it water becomes beach, med water becomes beach, deep water becomes beach
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 3 hawks; 2 pine forest trees for each player, 4 to 5 tiles from the town; 3 pine forest trees for each player, 6 to 8 tiles from the town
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: deep water everywhere; one grass land of 56 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* deep water everywhere */
base_terrain DEEP_WATER

/* one grass land of 56 percent for every player */
create_player_lands {
  terrain_type GRASS
  land_percent 56
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  base_size 14
  border_fuzziness 15
  clumping_factor 11
  other_zone_avoidance_distance 22
  set_zone_by_team
}
```

---

### 159

> **They ask:** We build a map script together, part by part. The wish: A map with 3 hawks and jungle of 21 percent in 30 clumps on grass.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 47 percent for every player; one grass land of 48 percent for every player
> Heights: a few gentle hills
> Forests: jungle of 21 percent in 30 clumps on grass
> Ground: grass 2 of 8 percent in 16 clumps on grass, grass of 3 percent in 10 clumps on water, grass of 3 percent in 6 clumps on water, med water of 15 percent in 20 clumps on water, water of 1 percent in 4 clumps on grass
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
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
> From the map SY_JDGrossrox:
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_land
> {
>   terrain_type JUNGLE
>   land_percent 100
>   border_fuzziness 15
>   clumping_factor 20
> top_border 90
> bottom_border 0
> }
>
> create_land
> {
>   terrain_type JUNGLE
>   land_percent 100
>   border_fuzziness 15
>   clumping_factor 20
> top_border 0
> bottom_border 90
> }
>
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   border_fuzziness 15
>   clumping_factor 20
> left_border 90
> right_border 0
> }
>
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   border_fuzziness 15
>   clumping_factor 20
> left_border 0
> right_border 90
> }
>
> create_player_lands
> {
>   terrain_type GRASS2
>   land_percent 55
> base_size 14
>   border_fuzziness 15
>   clumping_factor 20
> top_border 10
> bottom_border 10
> left_border 10
> right_border 10
> }
> ```
> From the map DESERTSTRIPES:
> ```rms
> <LAND_GENERATION>
> base_terrain DESERT
>
> create_player_lands
> {
>   terrain_type DIRT
>   land_percent 30
> base_size 14
>   border_fuzziness 15
>   clumping_factor 20
> }
>
> create_land
> {
>   terrain_type JUNGLE
>   land_percent 100
>   border_fuzziness 15
>   clumping_factor 20
> top_border 40
> bottom_border 10
> left_border 10
> right_border 40
> other_zone_avoidance_distance 5
> zone 1
> }
>
> create_land
> {
>   terrain_type JUNGLE
>   land_percent 100
>   border_fuzziness 15
>   clumping_factor 20
> top_border 10
> bottom_border 40
> left_border 40
> right_border 10
> other_zone_avoidance_distance 5
> zone 1
> }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one grass land of 47 percent for every player; one grass land of 48 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one grass land of 47 percent for every player */
create_player_lands {
  terrain_type GRASS
  land_percent 47
  set_zone_randomly
  base_size 13
  other_zone_avoidance_distance 6
}

/* one grass land of 48 percent for every player */
create_player_lands {
  terrain_type GRASS
  land_percent 48
  set_zone_randomly
  base_size 13
  other_zone_avoidance_distance 6
}
```

---

### 160

> **They ask:** We build a map script together, part by part. The wish: I would like 1 hill of up to 7 steps on grass 2 and palm desert of 1 percent in 12 clumps on desert.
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
> Already on the map: the ground is WATER, GRASS, GRASS2, DESERT.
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 1 hill of up to 7 steps on grass 2
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 1 hill of up to 7 steps on grass 2 */
create_elevation 7 {
  base_terrain GRASS2
  number_of_tiles 9999
  spacing 2
}
```

---

### 161

> **They ask:** We build a map script together, part by part. The wish: I would like 30 hills of up to 7 steps on dirt and 16 dorado.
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
> The words of `<ELEVATION_GENERATION>`:
> - `create_elevation` may hold: base_terrain TYPE; number_of_clumps N; set_scale_by_size; set_scale_by_groups; spacing N; enable_balanced_elevation
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 30 hills of up to 7 steps on dirt, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 30 hills of up to 7 steps on dirt, more on larger maps */
create_elevation 7 {
  base_terrain DIRT
  number_of_clumps 30
  number_of_tiles 9500
  set_scale_by_groups
  set_scale_by_size
  spacing 4
}
```

---

### 162

> **They ask:** We build a map script together, part by part. The wish: Make me a map with palm desert of 12 percent in 10 clumps on dirt and 20 hills of up to 7 steps on dirt, please.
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

### 163

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 5 relics and 32 hills of up to 4 steps on grass, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 32 hills of up to 4 steps on grass, more on larger maps
> Forests: jungle of 15 percent in 24 clumps on grass
> Ground: grass 2 of 10 percent in 24 clumps on grass
> Roads and fords: a way that joins all lands; on it dirt becomes beach
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
> Wild things: 3 hawks; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is BEACH, DIRT, GRASS, JUNGLE, GRASS2, WATER, MED_WATER, DEEP_WATER.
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
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all lands; on it dirt becomes beach
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all lands; on it dirt becomes beach */
create_connect_all_lands {
  replace_terrain DIRT BEACH
  terrain_size DIRT 1 0
  terrain_cost DIRT 3
}
```

---

### 164

> **They ask:** We build a map script together, part by part. The wish: I would like grass everywhere and 5 relics.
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
> Already on the map: the ground is GRASS, GRASS2, WATER, PINE_FOREST, FOREST, MED_WATER.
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
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 3 hawks; 22 dorado, more on larger maps; 22 tuna, more on larger maps; 22 snapper, more on larger maps; 8 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 3 hawks */
create_object HAWK {
  number_of_objects 3
}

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

/* 8 marlin 2, more on larger maps */
create_object MARLIN2 {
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

### 165

> **They ask:** We build a map script together, part by part. The wish: A map with 5 relics and 3 macaw.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: forest of 20 percent in 30 clumps on grass 2
> Ground: water of 2 percent in 30 clumps on shallow
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS2.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: forest of 20 percent in 30 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* forest of 20 percent in 30 clumps on grass 2 */
create_terrain FOREST {
  base_terrain GRASS2
  land_percent 20
  number_of_clumps 30
  clumping_factor 50
  set_avoid_player_start_areas
  set_scale_by_groups
  spacing_to_other_terrain_types 3
}
```

---

### 166

> **They ask:** We build a map script together, part by part. The wish: I would like 1 dorado and pine forest of 14 percent in 20 clumps on grass.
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
> Already on the map: the ground is FOREST, GRASS, PINE_FOREST.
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
> From the map EMIGRATION:
> ```rms
> <CONNECTION_GENERATION>
> start_random
> percent_chance 50
>       create_connect_all_lands
>       {
>         replace_terrain WATER         SHALLOW
>         replace_terrain MED_WATER     SHALLOW
>         replace_terrain DEEP_WATER    SHALLOW
>
>         terrain_cost    WATER         7
>         terrain_cost    MED_WATER     9
>         terrain_cost    DEEP_WATER    15
>         terrain_cost    GRASS         2
>         terrain_cost    FOREST        7
>         terrain_cost    PINE_FOREST   7
>         terrain_cost    BEACH         7
>         terrain_size    WATER         2       1
>         terrain_size    MED_WATER     2       1
>         terrain_size    DEEP_WATER    2       1
>         terrain_size    GRASS         0       0
>         terrain_size    FOREST        0       0
>         terrain_size    PINE_FOREST   0       0
>       }
> end_random
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all lands; on it forest becomes water
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all lands; on it forest becomes water */
create_connect_all_lands {
  replace_terrain FOREST WATER
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost GRASS 2
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost BEACH 7
  terrain_size WATER 4 1
  terrain_size MED_WATER 4 1
  terrain_size DEEP_WATER 4 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

---

[Next page](part_v3_12.md)
