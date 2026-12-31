# The giant workshop: one layout's part of a real map pack, page 1 of 7

### 1

> **They ask:** We build a map script together, part by part. The wish: I want one map that can be anything: islands, forests, nomads, gold hills.
> This layout is Carribbean: water everywhere; one desert land of 35 percent for every player; a grass land of 400 tiles
>
> The plan:
> Theme: Carribbean
> Players: in a circle
> Lands: water everywhere; one desert land of 35 percent for every player; a grass land of 400 tiles
> Heights: a few gentle hills
> Forests: palm desert of 7 percent in 14 clumps on desert, jungle of 3 percent in 6 clumps on grass, palm desert of 1 percent in 1 clump on beach
> Ground: med water of 35 percent in 10 clumps on water, deep water of 8 percent in 6 clumps on med water, grass 2 of 1 percent in 3 clumps on beach
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 1 boar for each player, 12 to 22 tiles from the town; 6 berries for each player, 8 to 18 tiles from the town; 4 gold for each player, 12 to 16 tiles from the town; 1 stone mine for each player, 14 to 18 tiles from the town; 2 sheep for each player, 12 to 25 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town
> Far resources: 5 relics, each apart, at least 25 tiles from the towns
> Wild things: 6 macaw; 9 dorado, more on larger maps; 9 tuna, more on larger maps; 9 snapper, more on larger maps; 5 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, DESERT, GRASS, PALM_DESERT, MED_WATER, DEEP_WATER, JUNGLE, GRASS2.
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
> create_object SHORE_FISH {
> 	number_of_objects 19
> 	temp_min_distance_group_placement 3
> 	set_gaia_object_only
> 	set_scaling_to_map_size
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 6 macaw; 9 dorado, more on larger maps; 9 tuna, more on larger maps; 9 snapper, more on larger maps; 5 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 6 macaw */
create_object MACAW {
  number_of_objects 6
}

/* 9 dorado, more on larger maps */
create_object DORADO {
  number_of_objects 9
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}

/* 9 tuna, more on larger maps */
create_object TUNA {
  number_of_objects 9
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 4
}

/* 9 snapper, more on larger maps */
create_object SNAPPER {
  number_of_objects 9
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

/* 25 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}
```

---

### 2

> **They ask:** We build a map script together, part by part. The wish: The two Americas in one map: deserts, jungles, gold, cenotes.
> This layout is Caribbean: water everywhere; one dirt 3 land of 35 percent for each player; a grass land of 400 tiles
>
> The plan:
> Theme: Caribbean
> Players: in a circle
> Lands: water everywhere; one dirt 3 land of 35 percent for each player; a grass land of 400 tiles
> Heights: a few gentle hills
> Forests: jungle of 7 percent in 14 clumps on dirt 3, jungle of 3 percent in 6 clumps on grass, jungle of 1 percent in 1 clump on beach
> Ground: med water of 35 percent in 10 clumps on water, deep water of 8 percent in 6 clumps on med water, grass 2 of 1 percent in 3 clumps on beach
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 turkeys for each player, 9 to 11 tiles from the town
> Near resources: 2 turkeys for each player, 12 to 25 tiles from the town; 4 deer for each player, 19 to 22 tiles from the town; 2 javelinas, each apart for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics
> Wild things: 8 dorado, more on larger maps; 8 tuna, more on larger maps; 8 snapper, more on larger maps; 3 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 2 jungle trees for each player
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map ZN@Meteor:
> ```rms
> <LAND_GENERATION>
>
> base_terrain DESERT
>
> create_player_lands {
> 	terrain_type DESERT
> 	number_of_tiles 0
> 	base_size 14
> 	base_elevation 7
> 	circle_radius 38 0
> 	zone 1
> }
>
> /* center */
> create_land {
> 	terrain_type DIRT
> 	land_percent 100
> 	base_size 1
> 	top_border 40
> 	right_border 40
> 	left_border 40
> 	bottom_border 40
> 	border_fuzziness 100
> 	land_position 50 50
> 	land_id 2
> }
>
> /* =================================================================================================== */
> ```
> From the map GigaRandom(Standard):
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one dirt 3 land of 35 percent for each player; a grass land of 400 tiles
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one dirt 3 land of 35 percent for each player */
create_player_lands {
  terrain_type DIRT3
  base_size 14
  land_percent 35
  bottom_border 3
  top_border 3
  left_border 3
  right_border 3
  border_fuzziness 10
  other_zone_avoidance_distance 15
}

/* a grass land of 400 tiles */
create_land {
  terrain_type GRASS
  number_of_tiles 400
  border_fuzziness 7
  right_border 30
  top_border 30
  bottom_border 30
  left_border 30
  other_zone_avoidance_distance 9
}
```

---

### 3

> **They ask:** We build a map script together, part by part. The wish: All the water you have, in one file.
> This layout is Stardom: water everywhere; one grass 2 land of 18 percent for each player
>
> The plan:
> Theme: Stardom
> Players: in a circle
> Lands: water everywhere; one grass 2 land of 18 percent for each player
> Heights: 15 hills of up to 7 steps on water, more on larger maps; 14 hills of up to 7 steps on grass 2, more on larger maps
> Forests: forest of 4 percent in 6 clumps on grass 2, pine forest of 11 percent in 8 clumps on leaves
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep in each of 2 groups for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 4 stone in each of 2 groups for each player, 6 berries for each player
> Far resources: 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns; 2 relics, each apart, at least 25 tiles from the towns
> Wild things: 2 oak forest trees for each player, 4 to 5 tiles from the town; 3 oak forest trees for each player, 6 to 8 tiles from the town; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 1, more on larger maps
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one grass 2 land of 18 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one grass 2 land of 18 percent for each player */
create_player_lands {
  terrain_type GRASS2
  land_percent 18
  base_size 16
  border_fuzziness 15
  clumping_factor 15
  other_zone_avoidance_distance 20
}
```

---

### 4

> **They ask:** We build a map script together, part by part. The wish: Maps for a hidden cup. Eleven or so, all fair, all different.
> This layout is Hideout: grass everywhere; one grass 2 land of 16 percent for each player; a forest land of 90 percent
>
> The plan:
> Theme: Hideout
> Players: in a circle
> Lands: grass everywhere; one grass 2 land of 16 percent for each player; a forest land of 90 percent
> Heights: 10 hills of up to 4 steps on grass, more on larger maps
> Forests: forest of 4 percent in 8 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 1 sheep for each player, 9 to 10 tiles from the town
> Near resources: 2 sheep in each of 2 groups for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 7 gold for each player
> Far resources: 4 gold for each player; 3 gold in each of 2 groups on grass, more on larger maps; 3 stone on grass, more on larger maps; 5 relics
> Wild things: 2 oak trees for each player; 3 oak trees for each player; 30 oak trees, more on larger maps; 3 wolves, each apart, more on larger maps; 4 hawks, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map SYNC_Hideout:
> ```rms
> <LAND_GENERATION>
>
> base_terrain GRASS
>
> create_player_lands
> {
> terrain_type LEAVES
> land_percent 16
> base_size 12
> top_border 18
> bottom_border 18
> left_border 18
> right_border 18
> clumping_factor 15
> other_zone_avoidance_distance 16
> }
>
> create_land
> {
> terrain_type FOREST
> land_percent 90
> top_border 20
> bottom_border 20
> right_border 20
> left_border 20
> clumping_factor 15
> other_zone_avoidance_distance 0
> zone 52
> }
> ```
> From the map ZN@HiddenLake:
> ```rms
> <LAND_GENERATION>
>
> base_terrain GRASS
>
> /* center */
> create_land {
> 	terrain_type PALM_DESERT
> 	land_percent 100
> 	base_size 1
> 	top_border 38
> 	right_border 38
> 	left_border 38
> 	bottom_border 38
> 	border_fuzziness 100
> 	land_position 50 50
> 	zone 2
> 	land_id 2
> 	other_zone_avoidance_distance 2
> }
>
> create_player_lands {
> 	terrain_type GRASS
> 	land_percent 100
> 	top_border 5
> 	right_border 5
> 	left_border 5
> 	bottom_border 5
> 	border_fuzziness 100
> 	circle_radius 38 0
> 	base_elevation 3
> 	zone 1
> 	other_zone_avoidance_distance 2
> }
>
>
> /* =================================================================================================== */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass everywhere; one grass 2 land of 16 percent for each player; a forest land of 90 percent
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass everywhere */
base_terrain GRASS

/* one grass 2 land of 16 percent for each player */
create_player_lands {
  terrain_type GRASS2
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

### 5

> **They ask:** We build a map script together, part by part. The wish: Maps for a hidden cup. Eleven or so, all fair, all different.
> This layout is Scandinavia: dirt everywhere; one dirt land of 25 percent for every player
>
> The plan:
> Theme: Scandinavia
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 25 percent for every player
> Heights: 20 hills of up to 7 steps, more on larger maps
> Forests: pine forest of 12 percent in 13 clumps on dirt
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 1 sheep for each player
> Near resources: 2 groups of 2 sheep for each player, 14 to 27 tiles from the town; 4 deer for each player, 18 to 24 tiles from the town; 1 boar for each player, 16 to 21 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 11 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town
> Far resources: 4 gold for each player, 26 to 32 tiles from the town; 3 gold in each of 2 groups, more on larger maps, at least 40 tiles from the towns; 3 stone, more on larger maps, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 pine trees for each player; 3 pine trees for each player; 32 pine trees, more on larger maps; 2 wolves for each player; 3 wolves, each apart, more on larger maps; 4 hawks, more on larger maps
>
> Already on the map: the ground is DIRT, PINE_FOREST, DIRT_SNOW.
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
> create_object SEA_ROCKS_2 {
> 	number_of_objects 1
> 	place_on_specific_land_id 2
> 	find_closest
> }
> ```
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 pine trees for each player; 3 pine trees for each player; 32 pine trees, more on larger maps; 2 wolves for each player; 3 wolves, each apart, more on larger maps; 4 hawks, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 pine trees for each player */
create_object PINETREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

/* 3 pine trees for each player */
create_object PINETREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}

/* 32 pine trees, more on larger maps */
create_object PINETREE {
  number_of_objects 32
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}

/* 2 wolves for each player */
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 32
  max_distance_to_players 48
  temp_min_distance_group_placement 12
}

/* 3 wolves, each apart, more on larger maps */
create_object WOLF {
  number_of_groups 3
  number_of_objects 1
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 15
  min_distance_to_players 40
}

/* 4 hawks, more on larger maps */
create_object HAWK {
  number_of_objects 4
  set_scaling_to_map_size
  set_gaia_object_only
}
```

---

### 6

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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass 2 everywhere; a water land of 85 percent; one grass 2 land of 50 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass 2 everywhere */
base_terrain GRASS2

/* a water land of 85 percent */
create_land {
  terrain_type WATER
  land_percent 85
  left_border 10
  right_border 10
  top_border 10
  bottom_border 10
  border_fuzziness 40
  zone 16
}

/* one grass 2 land of 50 percent for every player */
create_player_lands {
  terrain_type GRASS2
  land_percent 50
  base_size 9
  other_zone_avoidance_distance 7
  set_zone_by_team
}
```

---

### 7

> **They ask:** We build a map script together, part by part. The wish: As many layouts as you can fit, and please keep every one playable.
> This layout is Hideout: grass everywhere; one leaves land of 16 percent for every player; a forest land of 90 percent
>
> The plan:
> Theme: Hideout
> Players: in a circle
> Lands: grass everywhere; one leaves land of 16 percent for every player; a forest land of 90 percent
> Heights: 15 hills of up to 4 steps, more on larger maps
> Forests: pine forest of 4 percent in 6 clumps on grass, forest of 20 tiles in 10 clumps on leaves, pine forest of 8 percent in 100 clumps on forest
> Ground: grass 3 of 6 percent in 8 clumps on grass, dirt 3 of 5 percent in 24 clumps on leaves, grass of 2 percent in 30 clumps on leaves
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, another 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player
> Far resources: 5 relics, each apart, at least 25 tiles from the towns; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 4 hawks; 6 macaw; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps
>
> Already on the map: the ground is GRASS, LEAVES, FOREST, PINE_FOREST, GRASS3, DIRT3.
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
> From the map ZN@Docklands:
> ```rms
> <ELEVATION_GENERATION>
> /* required for land base elevation to work */
>
>
> /* =================================================================================================== */
> ```
>
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 15 hills of up to 4 steps, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 15 hills of up to 4 steps, more on larger maps */
create_elevation 4 {
  base_terrain GRASS
  number_of_clumps 15
  number_of_tiles 800
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 8

> **They ask:** We build a map script together, part by part. The wish: Every kind of land in one map, and gold in different places each time.
> This layout is Caribbean: water everywhere; one dirt 3 land of 35 percent for every player; a grass land of 400 tiles
>
> The plan:
> Theme: Caribbean
> Players: in a circle
> Lands: water everywhere; one dirt 3 land of 35 percent for every player; a grass land of 400 tiles
> Heights: a few gentle hills
> Forests: jungle of 7 percent in 14 clumps on dirt 3, jungle of 3 percent in 6 clumps on grass, jungle of 1 percent in 1 clump on beach
> Ground: med water of 35 percent in 10 clumps on water, deep water of 8 percent in 6 clumps on med water, grass 2 of 1 percent in 3 clumps on beach
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 turkeys for each player
> Near resources: 2 turkeys for each player; 4 deer for each player; 2 javelinas, each apart for each player; 7 gold for each player; 5 stone for each player; 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 8 dorado, more on larger maps; 8 tuna, more on larger maps; 8 snapper, more on larger maps; 3 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 2 jungle trees for each player
>
> Already on the map: the ground is WATER, DIRT3, GRASS, BEACH.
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
> 	base_terrain DIRT3
> 	land_percent 4
> 	number_of_clumps 8
> 	set_scale_by_groups
> 	set_avoid_player_start_areas 15
> 	spacing_to_other_terrain_types 5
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: jungle of 7 percent in 14 clumps on dirt 3, jungle of 3 percent in 6 clumps on grass, jungle of 1 percent in 1 clump on beach
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* jungle of 7 percent in 14 clumps on dirt 3 */
create_terrain JUNGLE {
  base_terrain DIRT3
  land_percent 7
  number_of_clumps 14
  clumping_factor 25
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* jungle of 3 percent in 6 clumps on grass */
create_terrain JUNGLE {
  base_terrain GRASS
  land_percent 3
  number_of_clumps 6
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* jungle of 1 percent in 1 clump on beach */
create_terrain JUNGLE {
  base_terrain BEACH
  land_percent 1
  set_scale_by_groups
}
```

---

### 9

> **They ask:** We build a map script together, part by part. The wish: As many layouts as you can fit, and please keep every one playable.
> This layout is Dry Arabia: dirt everywhere; one dirt land of 25 percent for each player
>
> The plan:
> Theme: Dry Arabia
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 25 percent for each player
> Heights: 20 hills of up to 7 steps on dirt, more on larger maps
> Forests: palm desert of 12 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on dirt
> Ground: desert of 10 percent in 16 clumps on dirt, dirt 3 of 2 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 7 gold for each player
> Far resources: 4 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 4 macaw; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps; 25 shore fish, more on larger maps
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: palm desert of 12 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* palm desert of 12 percent in 10 clumps on dirt */
create_terrain PALM_DESERT {
  base_terrain DIRT
  spacing_to_other_terrain_types 5
  land_percent 12
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* forest of 1 percent in 3 clumps on dirt */
create_terrain FOREST {
  base_terrain DIRT
  spacing_to_other_terrain_types 3
  land_percent 1
  number_of_clumps 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 10

> **They ask:** We build a map script together, part by part. The wish: A pack for a national cup: the classic lands, one drawn by lot.
> This layout is Yucatan: water everywhere; one grass 3 land of 95 percent for each player
>
> The plan:
> Theme: Yucatan
> Players: in a circle
> Lands: water everywhere; one grass 3 land of 95 percent for each player
> Heights: 10 hills of up to 4 steps, more on larger maps; 7 hills of up to 7 steps, more on larger maps
> Forests: jungle of 30 percent in 30 clumps on grass 3, jungle of 1 percent in 20 clumps on grass 3
> Ground: grass 3 of 7 percent in 19 clumps on jungle, grass 3 of 3 percent in 10 clumps on water, leaves of 3 percent in 26 clumps on grass 3, leaves of 1 percent in 40 clumps on grass 3, grass of 2 percent in 24 clumps on grass 3
> Roads and fords: a way that joins all players; on it forest becomes grass 3, jungle becomes grass 3
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 turkeys in each of 2 groups for each player, 10 to 12 tiles from the town
> Near resources: 2 groups of 6 berries for each player, 7 gold for each player, 5 stone for each player, 2 groups of 2 turkeys for each player, 8 deer for each player, 2 javelinas for each player
> Far resources: 5 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 2 jaguars for each player, 30 to 40 tiles from the town; 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 12 macaw, more on larger maps; 3 jaguars, each apart, more on larger maps, 40 to 120 tiles from the town; 100 palm trees, at least 6 tiles from the towns
>
> Already on the map: the ground is WATER, GRASS3, JUNGLE, LEAVES, GRASS, MED_WATER.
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
> 	set_place_for_every_player
> 	terrain_to_place_on DLC_WATER5
> 	find_closest
> 	set_gaia_object_only
> 	second_object DORADO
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 jaguars for each player, 30 to 40 tiles from the town; 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 12 macaw, more on larger maps; 3 jaguars, each apart, more on larger maps, 40 to 120 tiles from the town; 100 palm trees, at least 6 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 jaguars for each player, 30 to 40 tiles from the town */
create_object JAGUAR {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 30
  max_distance_to_players 40
}

/* 2 palm trees for each player, 4 to 5 tiles from the town */
create_object PALMTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

/* 3 palm trees for each player, 6 to 8 tiles from the town */
create_object PALMTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}

/* 12 macaw, more on larger maps */
create_object MACAW {
  number_of_objects 12
  set_scaling_to_map_size
}

/* 3 jaguars, each apart, more on larger maps, 40 to 120 tiles from the town */
create_object JAGUAR {
  number_of_groups 3
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players 40
  max_distance_to_players 120
}

/* 100 palm trees, at least 6 tiles from the towns */
create_object PALMTREE {
  number_of_objects 100
  set_gaia_object_only
  min_distance_to_players 6
  min_distance_group_placement 2
}
```

---

### 11

> **They ask:** We build a map script together, part by part. The wish: As many layouts as you can fit, and please keep every one playable.
> This layout is Seize The Hump: desert everywhere; one grass land of 8 percent for every player; a dirt 3 land of 70 percent, 3 steps high
>
> The plan:
> Theme: Seize The Hump
> Players: in a circle
> Lands: desert everywhere; one grass land of 8 percent for every player; a dirt 3 land of 70 percent, 3 steps high
> Heights: 20 hills of up to 5 steps on dirt 3, more on larger maps; 6 hills of up to 7 steps on dirt 3, more on larger maps
> Forests: forest of 12 percent in 20 clumps on dirt 3, pine forest of 1 percent in 10 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 3 deer for each player, 12 to 16 tiles from the town; 2 boars for each player, 9 to 16 tiles from the town
> Far resources: 6 relics, each apart
> Wild things: 6 macaw; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is DESERT, GRASS, DIRT3, SHALLOW.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: forest of 12 percent in 20 clumps on dirt 3, pine forest of 1 percent in 10 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* forest of 12 percent in 20 clumps on dirt 3 */
create_terrain FOREST {
  base_terrain DIRT3
  land_percent 12
  number_of_clumps 20
  clumping_factor 25
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* pine forest of 1 percent in 10 clumps on grass */
create_terrain PINE_FOREST {
  base_terrain GRASS
  land_percent 1
  number_of_clumps 10
  clumping_factor 20
  spacing_to_other_terrain_types 2
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 12

> **They ask:** We build a map script together, part by part. The wish: I want one map that can be anything: islands, forests, nomads, gold hills.
> This layout is Treasureislands: water everywhere; a grass 2 land of 1 percent as land 330; a grass 2 land of 1 percent as land 331; another a grass 2 land of 1 percent as land 330; another a grass 2 land of 1 percent as land 331
>
> The plan:
> Theme: Treasureislands
> Players: in a circle
> Lands: water everywhere; a grass 2 land of 1 percent as land 330; a grass 2 land of 1 percent as land 331; another a grass 2 land of 1 percent as land 330; another a grass 2 land of 1 percent as land 331
> Heights: a few gentle hills
> Forests: forest of 7 percent in 9 clumps on grass, pine forest of 1 percent in 8 clumps on grass 2
> Ground: dirt 3 of 4 percent in 4 clumps on grass, grass 3 of 6 percent in 6 clumps on grass, med water of 35 percent in 10 clumps on water, deep water of 8 percent in 6 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 1 boar for each player, 12 to 22 tiles from the town; 6 berries for each player, 8 to 18 tiles from the town; 1 gold mine for each player, 12 to 16 tiles from the town; 1 stone mine for each player, 14 to 18 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
> Far resources: 5 relics, each apart, at least 25 tiles from the towns; 3 gold on land 330; 3 gold on land 331
> Wild things: 6 macaw; 190 snapper, more on larger maps; 25 shore fish, more on larger maps; 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 2 oak trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is WATER, GRASS, GRASS2, FOREST, PINE_FOREST. Lands with numbers: 330, 331.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: dirt 3 of 4 percent in 4 clumps on grass, grass 3 of 6 percent in 6 clumps on grass, med water of 35 percent in 10 clumps on water, deep water of 8 percent in 6 clumps on med water
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* dirt 3 of 4 percent in 4 clumps on grass */
create_terrain DIRT3 {
  base_terrain GRASS
  number_of_clumps 4
  spacing_to_other_terrain_types 0
  land_percent 4
  set_scale_by_groups
}

/* grass 3 of 6 percent in 6 clumps on grass */
create_terrain GRASS3 {
  base_terrain GRASS
  number_of_clumps 6
  spacing_to_other_terrain_types 0
  land_percent 6
  set_scale_by_groups
}

/* med water of 35 percent in 10 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 10
  spacing_to_other_terrain_types 3
  land_percent 35
}

/* deep water of 8 percent in 6 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 5
  land_percent 8
}
```

---

### 13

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
> Already on the map: the ground is GRASS, FOREST, MED_WATER, DEEP_WATER, WATER.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, each apart; 4 gold for each player; 6 groups of 5 gold; 4 stone in each of 6 groups
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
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

/* 6 groups of 5 gold */
create_object GOLD {
  number_of_groups 6
  number_of_objects 5
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  min_distance_group_placement 9
}

/* 4 stone in each of 6 groups */
create_object STONE {
  number_of_groups 6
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

[Next page](part_v2_02.md)
