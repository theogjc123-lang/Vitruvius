# The giant workshop: one layout's part of a real map pack, page 1 of 3

### 1

> **They ask:** We build a map script together, part by part. The wish: Maps for a hidden cup. Eleven or so, all fair, all different.
> This layout is Arabia: grass everywhere; one grass land of 20 percent for each player
>
> The plan:
> Theme: Arabia
> Players: in a circle
> Lands: grass everywhere; one grass land of 20 percent for each player
> Heights: 15 hills of up to 5 steps on grass, more on larger maps
> Forests: pine forest of 10 percent in 12 clumps on grass, pine forest of 2 percent in 3 clumps on grass
> Ground: deep water of 5 percent in 8 clumps on med water, water of 1 percent in 8 clumps on med water, leaves of 9 percent in 20 clumps on grass, dirt 3 of 2 percent in 24 clumps on grass, grass 2 of 2 percent in 10 clumps on leaves
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 1 sheep for each player, 9 to 10 tiles from the town
> Near resources: 2 sheep in each of 2 groups for each player, 14 to 23 tiles from the town; 8 deer for each player, 17 to 20 tiles from the town; 1 boar for each player, 15 to 19 tiles from the town; 1 boar for each player, 16 to 20 tiles from the town; 7 gold for each player, 12 to 15 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
> Far resources: 4 gold for each player, 24 to 28 tiles from the town; 3 gold in each of 2 groups, more on larger maps, at least 40 tiles from the towns; 3 stone, more on larger maps, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 pine trees for each player; 3 pine trees for each player; 30 pine trees, more on larger maps; 2 wolves for each player; 2 wolves, each apart, more on larger maps; 15 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS, WATER, MED_WATER, DEEP_WATER, PINE_FOREST, LEAVES, DIRT3, GRASS2.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player, 24 to 28 tiles from the town; 3 gold in each of 2 groups, more on larger maps, at least 40 tiles from the towns; 3 stone, more on larger maps, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 4 gold for each player, 24 to 28 tiles from the town */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 24
  max_distance_to_players 28
  min_distance_group_placement 9
  max_distance_to_other_zones 6
}

/* 3 gold in each of 2 groups, more on larger maps, at least 40 tiles from the towns */
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_scaling_to_map_size
  temp_min_distance_group_placement 20
  min_distance_group_placement 10
}

/* 3 stone, more on larger maps, at least 40 tiles from the towns */
create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_scaling_to_map_size
  temp_min_distance_group_placement 25
  min_distance_group_placement 10
}

/* 5 relics, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  min_distance_group_placement 5
  temp_min_distance_group_placement 20
}
```

---

### 2

> **They ask:** We build a map script together, part by part. The wish: A pack for a national cup: the classic lands, one drawn by lot.
> This layout is Mongolia: dirt everywhere; one dirt land of 25 percent for each player
>
> The plan:
> Theme: Mongolia
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 25 percent for each player
> Heights: 15 hills of up to 7 steps on dirt, more on larger maps
> Forests: pine forest of 12 percent in 20 clumps on dirt, snow forest of 3 percent in 30 clumps on pine forest
> Ground: dirt 3 of 14 percent in 50 clumps on dirt, dirt snow of 5 percent in 8 clumps on dirt, dirt snow of 3 percent in 12 clumps on dirt, grass 3 of 2 percent in 10 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 3 deer for each player, at least 19 tiles from the towns; 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town
> Far resources: 3 relics, each apart, at least 25 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns
> Wild things: 2 oak forest trees for each player, 4 to 5 tiles from the town; 3 oak forest trees for each player, 6 to 8 tiles from the town; 30 pine trees, more on larger maps, at least 8 tiles from the towns; 2 wolves for each player, 30 to 40 tiles from the town
>
> Already on the map: the ground is DIRT, PINE_FOREST, SNOW_FOREST.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: dirt 3 of 14 percent in 50 clumps on dirt, dirt snow of 5 percent in 8 clumps on dirt, dirt snow of 3 percent in 12 clumps on dirt, grass 3 of 2 percent in 10 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* dirt 3 of 14 percent in 50 clumps on dirt */
create_terrain DIRT3 {
  base_terrain DIRT
  number_of_clumps 50
  spacing_to_other_terrain_types 1
  land_percent 14
  set_scale_by_size
}

/* dirt snow of 5 percent in 8 clumps on dirt */
create_terrain DIRT_SNOW {
  base_terrain DIRT
  number_of_clumps 8
  spacing_to_other_terrain_types 1
  land_percent 5
  set_scale_by_size
}

/* dirt snow of 3 percent in 12 clumps on dirt */
create_terrain DIRT_SNOW {
  base_terrain DIRT
  number_of_clumps 12
  spacing_to_other_terrain_types 1
  land_percent 3
  set_scale_by_size
}

/* grass 3 of 2 percent in 10 clumps on dirt */
create_terrain GRASS3 {
  base_terrain DIRT
  number_of_clumps 10
  spacing_to_other_terrain_types 1
  land_percent 2
  set_scale_by_size
}
```

---

### 3

> **They ask:** We build a map script together, part by part. The wish: All the water you have, in one file.
> This layout is Craterlake: grass everywhere; a water land of 85 percent; a grass 2 land of 15 percent; one grass land of 50 percent for each player
>
> The plan:
> Theme: Craterlake
> Players: in a circle
> Lands: grass everywhere; a water land of 85 percent; a grass 2 land of 15 percent; one grass land of 50 percent for each player
> Heights: 15 hills of up to 7 steps, more on larger maps; 14 hills of up to 7 steps, more on larger maps
> Forests: pine forest of 10 percent in 10 clumps on grass, forest of 4 percent in 20 clumps on grass
> Ground: med water of 40 percent in 3 clumps on water, deep water of 25 percent in 6 clumps on med water, med water of 1 percent in 5 clumps on deep water, grass 3 of 2 percent in 24 clumps on grass
> Roads and fords: a way that joins all lands; on it leaves becomes water, pine forest becomes water
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 4 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, each apart
> Wild things: 2 oak forest trees for each player; 3 oak forest trees for each player; 2 groups of 4 wolves on grass 2; 2 wolves for each player; 16 dorado, more on larger maps; 16 tuna, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map ES@Graveyards_v2:
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
> terrain_type		GRASS2
> land_percent		100
> base_size		15
> }
>
> create_land
> {
> terrain_type		WATER
> land_percent		1
> }
>
> create_land
> {
> terrain_type		WATER
> land_percent		1
> }
>
> create_land
> {
> terrain_type		WATER
> land_percent		1
> }
>
> create_land
> {
> terrain_type		WATER
> land_percent		1
> }
> ```
> From the map GigaRandom(Standard):
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 25
>   right_border 0
>   left_border 0
>   top_border 0
>   bottom_border 0
>   base_size 12
>   border_fuzziness 15
>   clumping_factor 15
> }
>
> /* WATER AT EDGE */
> start_random
>   percent_chance 50
>     create_land
>     {
>       terrain_type WATER
>       land_percent 10
>       right_border 55
>       top_border 55
>       base_size 5
>       border_fuzziness 15
>       clumping_factor 3
>     }
>
>     create_land
>     {
>       terrain_type WATER
>       land_percent 10
>       left_border 55
>       bottom_border 55
>       base_size 5
>       border_fuzziness 15
>       clumping_factor 3
>     }
>   percent_chance 50
>     create_land
>     {
>       terrain_type WATER
>       land_percent 10
>       left_border 55
>       top_border 55
>       base_size 5
>       border_fuzziness 15
>       clumping_factor 3
>     }
>
>     create_land
>     {
>       terrain_type WATER
>       land_percent 10
>       right_border 55
>       bottom_border 55
>       base_size 5
>       border_fuzziness 15
>       clumping_factor 3
>     }
> end_random
>
> /* WATER IN MIDDLE */
>     create_land
>     {
>       terrain_type WATER
>       land_percent 22
>       right_border 20
>       left_border 20
>       top_border 20
>       bottom_border 20
>       base_size 10
>       border_fuzziness 15
>       clumping_factor 5
>     }
>
> /* ****************************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass everywhere; a water land of 85 percent; a grass 2 land of 15 percent; one grass land of 50 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass everywhere */
base_terrain GRASS

/* a water land of 85 percent */
create_land {
  terrain_type WATER
  land_percent 85
  left_border 10
  right_border 10
  top_border 10
  bottom_border 10
  border_fuzziness 40
  base_size 7
  zone 16
}

/* a grass 2 land of 15 percent */
create_land {
  terrain_type GRASS2
  land_percent 15
  left_border 32
  right_border 32
  top_border 32
  bottom_border 32
  other_zone_avoidance_distance 10
  zone 15
}

/* one grass land of 50 percent for each player */
create_player_lands {
  terrain_type GRASS
  land_percent 50
  base_size 14
  other_zone_avoidance_distance 7
}
```

---

### 4

> **They ask:** We build a map script together, part by part. The wish: A pack for a national cup: the classic lands, one drawn by lot.
> This layout is Duopoly: grass 2 everywhere; a grass 3 land of 1 percent, 4 steps high; another a grass 3 land of 1 percent, 4 steps high
>
> The plan:
> Theme: Duopoly
> Players: in a circle
> Lands: grass 2 everywhere; a grass 3 land of 1 percent, 4 steps high; another a grass 3 land of 1 percent, 4 steps high
> Heights: 20 hills of up to 7 steps on grass, more on larger maps
> Forests: forest of 12 percent in 27 clumps on grass
> Ground: grass 3 of 20 percent in 80 clumps on grass, grass of 12 percent in 50 clumps on grass 3
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep in each of 2 groups for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 2 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
> Wild things: 3 oak trees for each player; 20 oak trees on grass, more on larger maps; 2 wolves, each apart, more on larger maps; another 2 wolves, each apart, more on larger maps
>
> Already on the map: the ground is GRASS2, GRASS, GRASS3, DESERT, DIRT, FOREST.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: grass 3 of 20 percent in 80 clumps on grass, grass of 12 percent in 50 clumps on grass 3
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* grass 3 of 20 percent in 80 clumps on grass */
create_terrain GRASS3 {
  base_terrain GRASS
  number_of_clumps 80
  spacing_to_other_terrain_types 0
  land_percent 20
  set_scale_by_size
}

/* grass of 12 percent in 50 clumps on grass 3 */
create_terrain GRASS {
  base_terrain GRASS3
  number_of_clumps 50
  spacing_to_other_terrain_types 0
  land_percent 12
  set_scale_by_size
}
```

---

### 5

> **They ask:** We build a map script together, part by part. The wish: I want one map that can be anything: islands, forests, nomads, gold hills.
> This layout is Reservoir: grass everywhere; one grass 2 land of 23 percent for every player
>
> The plan:
> Theme: Reservoir
> Players: in a circle
> Lands: grass everywhere; one grass 2 land of 23 percent for every player
> Heights: a few gentle hills
> Forests: forest of 10 percent in 14 clumps on grass
> Ground: med water of 70 percent in 10 clumps on water, deep water of 40 percent in 8 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 1 boar for each player, 8 berries for each player, 4 gold for each player, 1 stone mine for each player, 6 berries for each player, another 1 boar for each player
> Far resources: 3 relics, each apart
> Wild things: 4 hawks; 4 macaw; 2 wolves for each player; 2 wolves, each apart, more on larger maps; 2 oak trees for each player; 3 pine trees for each player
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass everywhere; one grass 2 land of 23 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass everywhere */
base_terrain GRASS

/* one grass 2 land of 23 percent for every player */
create_player_lands {
  terrain_type GRASS2
  land_percent 23
  base_size 10
  border_fuzziness 20
  clumping_factor 20
  other_zone_avoidance_distance 15
}
```

---

### 6

> **They ask:** We build a map script together, part by part. The wish: We are a small league and want all our maps in one, so nobody knows what comes.
> This layout is Pilgrims: med water everywhere; one water land of 30 percent for each player; a shallow land of 45 percent as land 21; a shallow land of 45 percent as land 22
>
> The plan:
> Theme: Pilgrims
> Players: in a circle
> Lands: med water everywhere; one water land of 30 percent for each player; a shallow land of 45 percent as land 21; a shallow land of 45 percent as land 22
> Heights: a few gentle hills
> Forests: pine forest of 17 percent in 15 clumps on grass 2
> Ground: dirt 3 of 3 percent in 6 clumps on grass 2, deep water of 5 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: 3 relics, each apart, at least 25 tiles from the towns
> Wild things: 1 transport ship for each player on water; 1 lumber camp for each player on grass 3; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 1, more on larger maps
>
> Already on the map: the ground is MED_WATER, WATER, SHALLOW, GRASS2, GRASS3, PINE_FOREST, DIRT3, DEEP_WATER. Lands with numbers: 21, 22.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 1 transport ship for each player on water; 1 lumber camp for each player on grass 3; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 1, more on larger maps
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

/* 13 dorado, more on larger maps */
create_object DORADO {
  number_of_objects 13
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}

/* 13 tuna, more on larger maps */
create_object TUNA {
  number_of_objects 13
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 4
}

/* 13 snapper, more on larger maps */
create_object SNAPPER {
  number_of_objects 13
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}

/* 5 marlin 1, more on larger maps */
create_object MARLIN1 {
  number_of_objects 5
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 10
  max_distance_to_other_zones 7
}
```

---

### 7

> **They ask:** We build a map script together, part by part. The wish: As many layouts as you can fit, and please keep every one playable.
> This layout is Land Nomad: grass everywhere; one grass land of 50 percent for every player
>
> The plan:
> Theme: Land Nomad
> Players: in a circle
> Lands: grass everywhere; one grass land of 50 percent for every player
> Heights: 30 hills of up to 7 steps, more on larger maps
> Forests: forest of 25 percent in 10 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 6 berries for each player, 10 to 55 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 3 sheep in each of 4 groups for each player, 10 to 50 tiles from the town; 8 deer for each player, 11 to 16 tiles from the town; 3 javelinas for each player, 13 to 30 tiles from the town; 1 boar for each player, 14 to 18 tiles from the town
> Far resources: 5 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 5 gold in each of 6 groups, at least 40 tiles from the towns; 6 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 6 hawks; 4 macaw; 5 dorado, more on larger maps; 5 tuna, more on larger maps; 5 snapper, more on larger maps; 3 marlin 2, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> From the map ZN@RingNomad:
> ```rms
> <LAND_GENERATION>
>
> base_terrain GRASS
>
> create_player_lands {
> 	land_percent 18
> 	terrain_type DLC_WATER5
> 	base_size 14
> 	circle_radius 30 0
> 	left_border 8
> 	right_border 8
> 	top_border 8
> 	bottom_border 8
> 	other_zone_avoidance_distance 5
> 	border_fuzziness 0
> }
>
> create_land {
> 	land_percent 100
> 	terrain_type GRASS2
> 	land_position 50 50
> 	left_border 22
> 	right_border 22
> 	top_border 22
> 	bottom_border 22
> }
>
>
> /* =================================================================================================== */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass everywhere; one grass land of 50 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass everywhere */
base_terrain GRASS

/* one grass land of 50 percent for every player */
create_player_lands {
  terrain_type GRASS
  land_percent 50
  base_size 15
  border_fuzziness 20
  clumping_factor 25
  other_zone_avoidance_distance 5
}
```

---

### 8

> **They ask:** We build a map script together, part by part. The wish: All the water you have, in one file.
> This layout is Seahaven: grass everywhere; one grass land of 25 percent for each player; a water land of 4 percent; another a water land of 4 percent; another a water land of 4 percent
>
> The plan:
> Theme: Seahaven
> Players: in a circle
> Lands: grass everywhere; one grass land of 25 percent for each player; a water land of 4 percent; another a water land of 4 percent; another a water land of 4 percent
> Heights: 15 hills of up to 7 steps on water, more on larger maps
> Forests: jungle of 10 percent in 30 clumps on grass
> Ground: dirt 2 of 3 percent in 27 clumps on grass, dirt 2 of 3 percent in 25 clumps on grass
> Roads and fords: a way that joins all lands; on it leaves becomes water, pine forest becomes water
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 relics, each apart, at least 25 tiles from the towns
> Wild things: 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town; 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 2, more on larger maps
>
> Already on the map: the ground is GRASS, WATER. Lands with numbers: 3.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: jungle of 10 percent in 30 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* jungle of 10 percent in 30 clumps on grass */
create_terrain JUNGLE {
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 10
  number_of_clumps 30
  clumping_factor 50
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 9

> **They ask:** We build a map script together, part by part. The wish: I want one map that can be anything: islands, forests, nomads, gold hills.
> This layout is Tribal Wars: grass everywhere; one grass land of 50 percent for each player
>
> The plan:
> Theme: Tribal Wars
> Players: in a circle
> Lands: grass everywhere; one grass land of 50 percent for each player
> Heights: 30 hills of up to 7 steps on grass, more on larger maps
> Forests: forest of 25 percent in 10 clumps on grass
> Ground: med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water, water of 1 percent in 30 clumps on med water
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 1 boar for each player, 8 berries for each player, 4 gold for each player, 1 stone mine for each player, 6 berries for each player, 5 stone for each player
> Far resources: 5 relics, each apart; 4 gold for each player; 6 groups of 5 gold; 4 stone in each of 6 groups
> Wild things: 6 hawks; 5 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town
>
> Already on the map: the ground is GRASS.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: forest of 25 percent in 10 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* forest of 25 percent in 10 clumps on grass */
create_terrain FOREST {
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 25
  number_of_clumps 10
  clumping_factor 20
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 10

> **They ask:** We build a map script together, part by part. The wish: We are a small league and want all our maps in one, so nobody knows what comes.
> This layout is Sand Maze: grass 2 everywhere; a water land of 85 percent; one grass 2 land of 50 percent for every player
>
> The plan:
> Theme: Sand Maze
> Players: in a circle
> Lands: grass 2 everywhere; a water land of 85 percent; one grass 2 land of 50 percent for every player
> Heights: a few gentle hills
> Forests: pine forest of 9 percent in 12 clumps on grass 2, forest of 1 percent in 3 clumps on grass
> Ground: med water of 40 percent in 3 clumps on water, deep water of 25 percent in 6 clumps on med water, med water of 1 percent in 6 clumps on deep water, grass 3 of 6 percent in 8 clumps on grass 2, dirt 3 of 2 percent in 24 clumps on grass 2
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 4 deer for each player, 2 groups of 2 sheep for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 6 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 5 dorado, more on larger maps; 5 tuna, more on larger maps; 5 snapper, more on larger maps; 3 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 4 hawks
>
> Already on the map: the ground is GRASS2, WATER.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: med water of 40 percent in 3 clumps on water, deep water of 25 percent in 6 clumps on med water, med water of 1 percent in 6 clumps on deep water, grass 3 of 6 percent in 8 clumps on grass 2, dirt 3 of 2 percent in 24 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* med water of 40 percent in 3 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 3
  spacing_to_other_terrain_types 1
  land_percent 40
}

/* deep water of 25 percent in 6 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 3
  land_percent 25
}

/* med water of 1 percent in 6 clumps on deep water */
create_terrain MED_WATER {
  base_terrain DEEP_WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 1
  land_percent 1
}

/* grass 3 of 6 percent in 8 clumps on grass 2 */
create_terrain GRASS3 {
  base_terrain GRASS2
  number_of_clumps 8
  spacing_to_other_terrain_types 0
  land_percent 6
  set_scale_by_size
}

/* dirt 3 of 2 percent in 24 clumps on grass 2 */
create_terrain DIRT3 {
  base_terrain GRASS2
  number_of_clumps 24
  spacing_to_other_terrain_types 0
  land_percent 2
  set_scale_by_size
}
```

---

### 11

> **They ask:** We build a map script together, part by part. The wish: Maps for a hidden cup. Eleven or so, all fair, all different.
> This layout is Mongolia: grass everywhere; one grass land of 25 percent for each player
>
> The plan:
> Theme: Mongolia
> Players: in a circle
> Lands: grass everywhere; one grass land of 25 percent for each player
> Heights: 12 hills of up to 4 steps on grass, more on larger maps
> Forests: forest of 11 percent in 11 clumps on grass, forest of 1 percent in 3 clumps on grass
> Ground: grass 3 of 10 percent in 16 clumps on grass, leaves of 2 percent in 24 clumps on grass, grass 2 of 2 percent in 30 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 1 sheep for each player
> Near resources: 2 sheep in each of 2 groups for each player, 14 to 26 tiles from the town; 4 deer for each player; 1 boar for each player, 16 to 21 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 13 tiles from the town; 7 gold for each player, 13 to 16 tiles from the town
> Far resources: 4 gold for each player; 4 stone for each player; 2 groups of 3 gold, more on larger maps; 3 stone, more on larger maps; 5 relics
> Wild things: 2 oak trees for each player; 3 oak trees for each player; 30 oak trees, more on larger maps; 1 barracks for each player; 2 wolves for each player; 2 wolves, each apart, more on larger maps
>
> Already on the map: the ground is GRASS, FOREST, GRASS3, LEAVES, GRASS2.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player; 4 stone for each player; 2 groups of 3 gold, more on larger maps; 3 stone, more on larger maps; 5 relics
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
  max_distance_to_players 30
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}

/* 4 stone for each player */
create_object STONE {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 22
  max_distance_to_players 29
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}

/* 2 groups of 3 gold, more on larger maps */
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 45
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
  min_distance_to_players 45
  set_scaling_to_map_size
  temp_min_distance_group_placement 30
  min_distance_group_placement 12
}

/* 5 relics */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  min_distance_group_placement 5
  temp_min_distance_group_placement 20
}
```

---

### 12

> **They ask:** We build a map script together, part by part. The wish: All the water you have, in one file.
> This layout is Islands: water everywhere; one dirt land of 35 percent for each player; a dirt land of 1 percent as land 20; a dirt land of 1 percent as land 23; a dirt land of 1 percent as land 21
>
> The plan:
> Theme: Islands
> Players: in a circle
> Lands: water everywhere; one dirt land of 35 percent for each player; a dirt land of 1 percent as land 20; a dirt land of 1 percent as land 23; a dirt land of 1 percent as land 21
> Heights: 15 hills of up to 7 steps, more on larger maps
> Forests: palm desert of 6 percent in 15 clumps on dirt
> Ground: med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water, desert of 2 percent in 10 clumps on dirt, dirt 3 of 1 percent in 24 clumps on dirt
> Roads and fords: a way that joins all lands; on it leaves becomes water, pine forest becomes water
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 3 gold in each of 2 groups on land 20, 2 stone on land 23, 5 gold on land 20, 5 gold on land 21, 6 stone on land 23
> Wild things: 2 palm trees for each player; 3 palm trees for each player; 15 palm trees, more on larger maps; 5 dorado, more on larger maps; 5 tuna, more on larger maps; 5 snapper, more on larger maps
>
> Already on the map: the ground is WATER, DIRT. Lands with numbers: 20, 21, 23.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water, desert of 2 percent in 10 clumps on dirt, dirt 3 of 1 percent in 24 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* med water of 40 percent in 10 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 10
  spacing_to_other_terrain_types 2
  land_percent 40
}

/* deep water of 20 percent in 6 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 3
  land_percent 20
}

/* desert of 2 percent in 10 clumps on dirt */
create_terrain DESERT {
  base_terrain DIRT
  number_of_clumps 10
  spacing_to_other_terrain_types 1
  land_percent 2
  set_scale_by_size
}

/* dirt 3 of 1 percent in 24 clumps on dirt */
create_terrain DIRT3 {
  base_terrain DIRT
  number_of_clumps 24
  spacing_to_other_terrain_types 1
  land_percent 1
  set_scale_by_size
}
```

---

### 13

> **They ask:** We build a map script together, part by part. The wish: All the water you have, in one file.
> This layout is Islands: water everywhere; one dirt land of 35 percent for each player; a dirt land of 1 percent as land 20; a dirt land of 1 percent as land 23; a dirt land of 1 percent as land 21
>
> The plan:
> Theme: Islands
> Players: in a circle
> Lands: water everywhere; one dirt land of 35 percent for each player; a dirt land of 1 percent as land 20; a dirt land of 1 percent as land 23; a dirt land of 1 percent as land 21
> Heights: 15 hills of up to 7 steps, more on larger maps
> Forests: palm desert of 6 percent in 15 clumps on dirt
> Ground: med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water, desert of 2 percent in 10 clumps on dirt, dirt 3 of 1 percent in 24 clumps on dirt
> Roads and fords: a way that joins all lands; on it leaves becomes water, pine forest becomes water
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 3 gold in each of 2 groups on land 20, 2 stone on land 23, 5 gold on land 20, 5 gold on land 21, 6 stone on land 23
> Wild things: 2 palm trees for each player; 3 palm trees for each player; 15 palm trees, more on larger maps; 5 dorado, more on larger maps; 5 tuna, more on larger maps; 5 snapper, more on larger maps
>
> Already on the map: the ground is WATER, DIRT, MED_WATER, DEEP_WATER, PALM_DESERT, DESERT, DIRT3. Lands with numbers: 20, 21, 23.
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
> create_object SEA_ROCKS_2 {
> 	number_of_objects 1
> 	place_on_specific_land_id 2
> 	find_closest
> }
> ```
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 palm trees for each player; 3 palm trees for each player; 15 palm trees, more on larger maps; 5 dorado, more on larger maps; 5 tuna, more on larger maps; 5 snapper, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 palm trees for each player */
create_object PALMTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

/* 3 palm trees for each player */
create_object PALMTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}

/* 15 palm trees, more on larger maps */
create_object PALMTREE {
  number_of_objects 15
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}

/* 5 dorado, more on larger maps */
create_object DORADO {
  number_of_objects 5
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}

/* 5 tuna, more on larger maps */
create_object TUNA {
  number_of_objects 5
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 4
}

/* 5 snapper, more on larger maps */
create_object SNAPPER {
  number_of_objects 5
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}
```

---

[Next page](part_v2_02.md)
