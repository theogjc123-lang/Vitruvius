# The giant workshop: one layout's part of a real map pack, page 6 of 7

### 70

> **They ask:** We build a map script together, part by part. The wish: Every kind of land in one map, and gold in different places each time.
> This layout is Team Islands: water everywhere; one dirt land of 42 percent for every player
>
> The plan:
> Theme: Team Islands
> Players: in a circle
> Lands: water everywhere; one dirt land of 42 percent for every player
> Heights: 12 hills of up to 7 steps, more on larger maps
> Forests: palm desert of 6 percent in 8 clumps on dirt, forest of 1 percent in 3 clumps on dirt
> Ground: desert of 4 percent in 10 clumps on dirt, dirt 3 of 2 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt
> Roads and fords: a way that joins the members of each team; on it grass becomes road 2, grass 3 becomes road 2, water becomes grass, med water becomes grass, deep water becomes grass, beach becomes grass
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
> Near resources: 4 deer for each player, 19 to 22 tiles from the town; 2 boars, each apart for each player, 16 to 22 tiles from the town; 2 boars for each player, 33 to 38 tiles from the town; 7 gold for each player, 13 to 16 tiles from the town; 5 stone for each player, 14 to 19 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 4 gold for each player, 26 to 31 tiles from the town; 5 relics, at least 25 tiles from the towns
> Wild things: 35 shore fish, more on larger maps; 30 dorado on med water, more on larger maps; 15 marlin 1 on med water, more on larger maps; 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 25 palm trees, more on larger maps, at least 20 tiles from the towns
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
> From the map CM_Acropolis:
> ```rms
> <LAND_GENERATION>
>
> /* The map is first covered with the base terrain before other lands are placed */
> base_terrain GRASS
>
>
> /* The lands that the players will start on */
> create_player_lands
> {
>      terrain_type GRASS
>
>      /* The percentage of lands taken by ALL the players.
>         Each player will get an equal portion of the percentage. */
>      land_percent 50
>
>      /* The base size will create a minimum land area for each player. */
>      base_size 15
>
>      /* The fuzziness, or raggedness of the edges. 20 is normal. */
>      border_fuzziness 20
>
>      /* The clumping factor determines how round or stringy the land will be. 20 is normal.
>         Low numbers will be stringy, high numbers will make more round-square shapes. */
>      clumping_factor 25
>
>      /* The players can be in their own zones or they can share zones. */
>      /* no zone given, each player in seperate zone */
>
>      /* The distance to separate player zones from each other. */
>      other_zone_avoidance_distance 5
> }
>
>
> /* **************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one dirt land of 42 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one dirt land of 42 percent for every player */
create_player_lands {
  terrain_type DIRT
  land_percent 42
  base_size 14
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
  set_zone_by_team
  other_zone_avoidance_distance 22
}
```

---

### 71

> **They ask:** We build a map script together, part by part. The wish: A pack for a national cup: the classic lands, one drawn by lot.
> This layout is Desertfox: dirt everywhere; one desert land of 5 percent for each player
>
> The plan:
> Theme: Desertfox
> Players: in a circle
> Lands: dirt everywhere; one desert land of 5 percent for each player
> Heights: a few gentle hills
> Forests: forest of 20 percent in 10 clumps on dirt, palm desert of 1 percent in 16 clumps on desert
> Ground: dirt 3 of 10 percent in 5 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 2 wolves for each player; 2 wolves, each apart, more on larger maps; 3 palm trees for each player; 20 palm trees on dirt, more on larger maps
>
> Already on the map: the ground is DIRT, DESERT.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: forest of 20 percent in 10 clumps on dirt, palm desert of 1 percent in 16 clumps on desert
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* forest of 20 percent in 10 clumps on dirt */
create_terrain FOREST {
  base_terrain DIRT
  spacing_to_other_terrain_types 5
  land_percent 20
  number_of_clumps 10
  clumping_factor 25
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* palm desert of 1 percent in 16 clumps on desert */
create_terrain PALM_DESERT {
  base_terrain DESERT
  spacing_to_other_terrain_types 3
  land_percent 1
  number_of_clumps 16
  clumping_factor 25
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 72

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
> From the map CM_Hunger Games:
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
> terrain_type DIRT3
> land_percent 100
> top_border 40
> bottom_border 40
> left_border 40
> right_border 40
> clumping_factor 15
> base_size 2
> set_zone_randomly
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 15 50
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 85 50
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 50 15
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 50 85
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 1 1
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 1 99
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 99 1
> clumping_factor 15
> }
>
> create_land
> {
> terrain_type DIRT
> land_percent 1
> land_position 99 99
> clumping_factor 15
> }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one dirt land of 35 percent for each player; a dirt land of 1 percent as land 20; a dirt land of 1 percent as land 23; a dirt land of 1 percent as land 21
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one dirt land of 35 percent for each player */
create_player_lands {
  terrain_type DIRT
  land_percent 35
  base_size 9
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  border_fuzziness 7
  other_zone_avoidance_distance 9
}

/* a dirt land of 1 percent as land 20 */
create_land {
  terrain_type DIRT
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 20
  left_border 20
  right_border 20
  top_border 20
  bottom_border 20
}

/* a dirt land of 1 percent as land 23 */
create_land {
  terrain_type DIRT
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 23
  left_border 20
  right_border 20
  top_border 20
  bottom_border 20
}

/* a dirt land of 1 percent as land 21 */
create_land {
  terrain_type DIRT
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 21
  left_border 20
  right_border 20
  top_border 20
  bottom_border 20
}
```

---

### 73

> **They ask:** We build a map script together, part by part. The wish: One map file for our tournament, with two dozen different lands in it.
> This layout is Sahara: water everywhere; one island land of 1 tiles for each player
>
> The plan:
> Theme: Sahara
> Players: in a circle
> Lands: water everywhere; one island land of 1 tiles for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 3 to 5 tiles from the town; one scout, 3 to 5 tiles from the town; 2 sheep for each player, 3 to 5 tiles from the town
> Near resources: berries, gold, stone, boars and deer
> Far resources: 5 relics
> Wild things: 1 transport ship for each player; 2 oak trees for each player; 4 hawks; 50 shore fish, more with more players; 100 snapper
>
> Already on the map: the ground is WATER.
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
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 1 transport ship for each player; 2 oak trees for each player; 4 hawks; 50 shore fish, more with more players; 100 snapper
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 transport ship for each player */
create_object TRANSPORT_SHIP {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 9
}

/* 2 oak trees for each player */
create_object OAKTREE {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 3
  max_distance_to_players 5
}

/* 4 hawks */
create_object HAWK {
  number_of_objects 4
}

/* 50 shore fish, more with more players */
create_object SHORE_FISH {
  number_of_objects 50
  set_scaling_to_player_number
  temp_min_distance_group_placement 5
}

/* 100 snapper */
create_object SNAPPER {
  number_of_objects 100
  max_distance_to_other_zones 2
  temp_min_distance_group_placement 6
}
```

---

### 74

> **They ask:** We build a map script together, part by part. The wish: Every kind of land in one map, and gold in different places each time.
> This layout is Nomad: water everywhere; one dirt land of 60 percent for each player
>
> The plan:
> Theme: Nomad
> Players: in a circle
> Lands: water everywhere; one dirt land of 60 percent for each player
> Heights: 14 hills of up to 7 steps, more on larger maps
> Forests: palm desert of 9 percent in 10 clumps on dirt
> Ground: med water of 40 percent in 10 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 6 berries for each player; 4 sheep for each player; 2 sheep for each player; 6 deer for each player; 2 boars for each player, 16 to 22 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 2 groups of 6 gold, 40 to 120 tiles from the town
> Wild things: 6 hawks, more on larger maps; 15 dorado, more on larger maps; 10 snapper, more on larger maps; 25 shore fish, more on larger maps; 5 marlin 1, each apart, more on larger maps; 5 marlin 2, each apart, more on larger maps
>
> Already on the map: the ground is WATER, DIRT, MED_WATER, DEEP_WATER.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: palm desert of 9 percent in 10 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* palm desert of 9 percent in 10 clumps on dirt */
create_terrain PALM_DESERT {
  base_terrain DIRT
  spacing_to_other_terrain_types 5
  land_percent 9
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 75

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

### 76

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

### 77

> **They ask:** We build a map script together, part by part. The wish: Eleven good maps for a national championship, behind one name.
> This layout is Eldorado: grass 3 everywhere; a dirt snow land of 2 percent; a grass snow land of 97 percent; one beach land of 1 percent for every player
>
> The plan:
> Theme: Eldorado
> Players: in a circle
> Lands: grass 3 everywhere; a dirt snow land of 2 percent; a grass snow land of 97 percent; one beach land of 1 percent for every player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: leaves of 10 percent in 20 clumps on snow
> Roads and fords: a way that joins all players; on it water becomes beach
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 10 to 12 tiles from the town; 2 gold for each player, 12 to 16 tiles from the town; 2 stone for each player, 10 to 14 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 1 hawk; 1 macaw; 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 2 marlin 1, each apart for each player on beach, 1 to 5 tiles from the town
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
> base_terrain GRASS
>
> /*  CREATE BADLANDS IN THE MIDDLE */
>
> /* EMPTY LAND */
> create_land
> {
>   terrain_type                     DIRT
>   land_percent                     85
>   left_border                      15
>   right_border                     15
>   top_border                       15
>   bottom_border                    15
>   zone 16
>   min_placement_distance           100
> }
>
> /* GOOD STUFF */
>
> create_land
> {
>   terrain_type                     DIRT
>   land_percent                     5
>   left_border                      40
>   right_border                     40
>   top_border                       40
>   bottom_border                    40
>   zone 15
>   land_id                          22
>  }
>
> create_player_lands
> {
>   terrain_type                     GRASS
>   land_percent                     50
>   base_size                        9
>   other_zone_avoidance_distance    7
>   set_zone_by_team
> }
>
> /* ****************************************************** */
> ```
> From the map GigaRandom(Standard):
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass 3 everywhere; a dirt snow land of 2 percent; a grass snow land of 97 percent; one beach land of 1 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass 3 everywhere */
base_terrain GRASS3

/* a dirt snow land of 2 percent */
create_land {
  terrain_type DIRT_SNOW
  land_percent 2
  left_border 41
  right_border 41
  top_border 41
  bottom_border 41
  clumping_factor 10
  border_fuzziness 10
}

/* a grass snow land of 97 percent */
create_land {
  terrain_type GRASS_SNOW
  land_percent 97
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  border_fuzziness 100
  clumping_factor 15
  other_zone_avoidance_distance 0
}

/* one beach land of 1 percent for every player */
create_player_lands {
  terrain_type BEACH
  land_percent 1
  base_size 6
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  border_fuzziness 100
  clumping_factor 15
  set_zone_by_team
}
```

---

### 78

> **They ask:** We build a map script together, part by part. The wish: The two Americas in one map: deserts, jungles, gold, cenotes.
> This layout is Cenotes: grass 2 everywhere; one grass land of 1 percent for every player
>
> The plan:
> Theme: Cenotes
> Players: in a circle
> Lands: grass 2 everywhere; one grass land of 1 percent for every player
> Heights: 20 hills of up to 6 steps on grass 2, more on larger maps
> Forests: jungle of 8 percent in 15 clumps on grass 2, jungle of 3 percent in 18 clumps on grass
> Ground: water of 1600 tiles in 12 clumps on grass 2, shallow of 3 percent in 99 clumps on water, leaves of 9 percent in 26 clumps on grass 2
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout
> Near resources: 3 deer for each player, 25 to 30 tiles from the town; 2 javelinas, each apart for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 13 tiles from the town
> Far resources: 4 gold for each player, 24 to 34 tiles from the town; 4 gold in each of 3 groups, at least 30 tiles from the towns; 3 groups of 4 stone, at least 30 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town; 100 shore fish, more on larger maps; 3 jaguars, each apart, more on larger maps, at least 40 tiles from the towns; 30 jungle trees, more on larger maps, at least 8 tiles from the towns
>
> Already on the map: the ground is GRASS2, GRASS, WATER, SHALLOW, JUNGLE, LEAVES.
>
> The words of `<ELEVATION_GENERATION>`:
> - `create_elevation` may hold: base_terrain TYPE; number_of_clumps N; set_scale_by_size; set_scale_by_groups; spacing N; enable_balanced_elevation
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map ZN@Docklands:
> ```rms
> <ELEVATION_GENERATION>
> /* required for land base elevation to work */
>
>
> /* =================================================================================================== */
> ```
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
>
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 20 hills of up to 6 steps on grass 2, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 20 hills of up to 6 steps on grass 2, more on larger maps */
create_elevation 6 {
  base_terrain GRASS2
  number_of_clumps 20
  number_of_tiles 5500
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 79

> **They ask:** We build a map script together, part by part. The wish: As many layouts as you can fit, and please keep every one playable.
> This layout is Desertfox: dirt everywhere; one desert land of 5 percent for each player
>
> The plan:
> Theme: Desertfox
> Players: in a circle
> Lands: dirt everywhere; one desert land of 5 percent for each player
> Heights: a few gentle hills
> Forests: forest of 20 percent in 10 clumps on dirt, palm desert of 1 percent in 16 clumps on desert
> Ground: dirt 3 of 10 percent in 5 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 6 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 4 hawks; 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 2, more on larger maps; 25 shore fish, more on larger maps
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
>   terrain_type  DIRT
>   land_percent                     0
>   base_size                        20
>   border_fuzziness                 15
>   clumping_factor                  15
> }
>
> /* ****************************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: dirt everywhere; one desert land of 5 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* dirt everywhere */
base_terrain DIRT

/* one desert land of 5 percent for each player */
create_player_lands {
  terrain_type DESERT
  land_percent 5
  base_size 15
  border_fuzziness 20
  clumping_factor 25
  other_zone_avoidance_distance 5
}
```

---

### 80

> **They ask:** We build a map script together, part by part. The wish: One map file for our tournament, with two dozen different lands in it.
> This layout is Scandinavia: water everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for each player; one snow land of 80 percent for each player
>
> The plan:
> Theme: Scandinavia
> Players: in a circle
> Lands: water everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for each player; one snow land of 80 percent for each player
> Heights: a few gentle hills
> Forests: pine forest of 1 percent in 3 clumps on grass 2
> Ground: med water of 10 percent in 10 clumps on water, deep water of 5 percent in 8 clumps on med water, med water of 1 percent in 5 clumps on deep water, water of 10 percent in 5 clumps on med water, ice of 2 percent in 10 clumps on water
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 7 gold for each player
> Far resources: 5 relics, 4 gold for each player, 3 groups of 3 gold, 4 stone in each of 2 groups
> Wild things: 6 hawks; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town
>
> Already on the map: the ground is WATER, GRASS2, GRASS, PINE_FOREST, SNOW.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: med water of 10 percent in 10 clumps on water, deep water of 5 percent in 8 clumps on med water, med water of 1 percent in 5 clumps on deep water, water of 10 percent in 5 clumps on med water, ice of 2 percent in 10 clumps on water
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* med water of 10 percent in 10 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 10
  spacing_to_other_terrain_types 1
  land_percent 10
}

/* deep water of 5 percent in 8 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 8
  spacing_to_other_terrain_types 3
  land_percent 5
}

/* med water of 1 percent in 5 clumps on deep water */
create_terrain MED_WATER {
  base_terrain DEEP_WATER
  number_of_clumps 5
  spacing_to_other_terrain_types 1
  land_percent 1
}

/* water of 10 percent in 5 clumps on med water */
create_terrain WATER {
  base_terrain MED_WATER
  number_of_clumps 5
  spacing_to_other_terrain_types 1
  land_percent 10
}

/* ice of 2 percent in 10 clumps on water */
create_terrain ICE {
  base_terrain WATER
  land_percent 2
  number_of_clumps 10
  spacing_to_other_terrain_types 1
  set_flat_terrain_only
}
```

---

### 81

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

### 82

> **They ask:** We build a map script together, part by part. The wish: I want one map that can be anything: islands, forests, nomads, gold hills.
> This layout is El Dorado: grass 3 everywhere; a desert land of 2 percent; a dirt land of 97 percent; one beach land of 1 percent for every player
>
> The plan:
> Theme: El Dorado
> Players: in a circle
> Lands: grass 3 everywhere; a desert land of 2 percent; a dirt land of 97 percent; one beach land of 1 percent for every player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: dirt 2 of 10 percent in 20 clumps on dirt 3
> Roads and fords: a way that joins all players; on it water becomes beach
> Town: one Town Center; the usual villagers; 5 sheep for each player, 2 to 12 tiles from the town
> Near resources: 3 sheep for each player, 7 deer for each player, 1 boar for each player, 2 berries for each player, 3 gold for each player, 2 stone for each player
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 1 spearman for each player; 1 barracks for each player; 2 oak trees for each player; 3 oak trees for each player; 2 marlin 1, each apart for each player on beach; 25 shore fish on water, more on larger maps
>
> Already on the map: the ground is GRASS3, DESERT, DIRT, BEACH, DIRT3, DIRT2, BAMBOO, PALM_DESERT.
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
> 	number_of_groups 2
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	avoid_forest_zone 1
> 	min_distance_to_players 12
> 	max_distance_to_players 16
> 	set_circular_placement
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 3 sheep for each player, 7 deer for each player, 1 boar for each player, 2 berries for each player, 3 gold for each player, 2 stone for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 3 sheep for each player */
create_object SHEEP {
  number_of_objects 3
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 20
  max_distance_to_other_zones 7
}

/* 7 deer for each player */
create_object DEER {
  number_of_objects 7
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 22
}

/* 1 boar for each player */
create_object BOAR {
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 12
}

/* 2 berries for each player */
create_object FORAGE {
  number_of_objects 2
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 18
  min_distance_group_placement 6
  max_distance_to_other_zones 7
}

/* 3 gold for each player */
create_object GOLD {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  min_distance_group_placement 5
  max_distance_to_other_zones 7
}

/* 2 stone for each player */
create_object STONE {
  number_of_objects 2
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  min_distance_group_placement 5
  max_distance_to_other_zones 7
}
```

---

### 83

> **They ask:** We build a map script together, part by part. The wish: Maps for a hidden cup. Eleven or so, all fair, all different.
> This layout is Bay: grass 3 everywhere; a desert land of 2 percent; a dirt land of 97 percent
>
> The plan:
> Theme: Bay
> Players: in a circle
> Lands: grass 3 everywhere; a desert land of 2 percent; a dirt land of 97 percent
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: dirt 2 of 10 percent in 20 clumps on dirt 3
> Roads and fords: a way that joins all players; on it water becomes shallow
> Town: one Town Center, the usual villagers, one scout, 1 sheep for each player
> Near resources: 6 berries for each player, 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, 2 gold for each player, 2 stone for each player
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 2 oak trees for each player, 3 oak trees for each player, 1 marlin 1 for each player on shallow, another 1 marlin 1 for each player on shallow
>
> Already on the map: the ground is GRASS3, DESERT, DIRT, SHALLOW, DIRT3.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: dirt 2 of 10 percent in 20 clumps on dirt 3
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* dirt 2 of 10 percent in 20 clumps on dirt 3 */
create_terrain DIRT2 {
  base_terrain DIRT3
  land_percent 10
  number_of_clumps 20
  clumping_factor 25
  spacing_to_other_terrain_types 2
  set_avoid_player_start_areas
  set_scale_by_groups
  set_scale_by_size
}
```

---

[Next page](part_v2_07.md)
