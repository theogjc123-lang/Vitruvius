# More parts of real maps, page 13 of 15

### 182

> **They ask:** We build a map script together, part by part. The wish: I would like palm desert of 3 percent in 6 clumps on grass 3 and 15 hills of up to 5 steps.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass 3 everywhere; a bamboo land of 99 percent; a desert land of 99 percent; one grass land of 99 percent for each player
> Heights: 15 hills of up to 5 steps, more on larger maps
> Forests: palm desert of 3 percent in 6 clumps on grass 3
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins the members of each team; on it bamboo becomes grass 3
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map Hamburger (LR):
> ```rms
> <LAND_GENERATION>
>
> base_terrain PALM_DESERT
>
> create_player_lands
> {
>      terrain_type GRASS
>      land_percent 100
>      base_size 9
>      border_fuzziness 100
>      clumping_factor 20
>      set_zone_by_team
> right_border 20
> bottom_border 20
> left_border 20
> top_border 20
>      other_zone_avoidance_distance 4
> }
>
> /* **************************************** */
> ```
> From the map LOCKEDTREASURES:
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
>      terrain_type GRASS
>      land_percent 100
>      border_fuzziness 100
>      clumping_factor 20
> base_size 12
>      other_zone_avoidance_distance 18
> set_zone_by_team
> }
>
> create_land
> {
>      terrain_type PALM_DESERT
>      land_percent 100
>      border_fuzziness 100
>      clumping_factor 20
> bottom_border 25
> top_border 25
> left_border 25
> right_border 25
> }
>
> /* **************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass 3 everywhere; a bamboo land of 99 percent; a desert land of 99 percent; one grass land of 99 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass 3 everywhere */
base_terrain GRASS3

/* a bamboo land of 99 percent */
create_land {
  terrain_type BAMBOO
  land_percent 99
  left_border 15
  bottom_border 15
  top_border 15
  right_border 15
}

/* a desert land of 99 percent */
create_land {
  terrain_type DESERT
  land_percent 99
  left_border 30
  right_border 30
  bottom_border 30
  top_border 30
  other_zone_avoidance_distance 13
}

/* one grass land of 99 percent for each player */
create_player_lands {
  terrain_type GRASS
  base_size 13
  land_percent 99
  left_border 13
  bottom_border 13
  top_border 13
  right_border 13
  other_zone_avoidance_distance 13
  clumping_factor 100
  border_fuzziness 100
}
```

---

### 183

> **They ask:** We build a map script together, part by part. The wish: I would like 14 hills of up to 7 steps and water everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one dirt land of 65 percent for each player; a dirt land of 1 percent as land 20; a desert land of 1 percent as land 25; a grass land of 1 percent as land 25
> Heights: 14 hills of up to 7 steps, more on larger maps
> Forests: palm desert of 9 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on grass
> Ground: med water of 15 percent in 20 clumps on water, deep water of 5 percent in 10 clumps on med water, desert of 8 percent in 8 clumps on dirt, dirt 3 of 2 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: 2 groups of 4 gold on land 20
> Wild things: 30 palm trees, more on larger maps; 25 salmon, more on larger maps; 30 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, DIRT, DESERT, GRASS, MED_WATER, DEEP_WATER, PALM_DESERT, FOREST, DIRT3, GRASS3. Lands with numbers: 20, 25.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 30 palm trees, more on larger maps; 25 salmon, more on larger maps; 30 shore fish, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 30 palm trees, more on larger maps */
create_object PALMTREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}

/* 25 salmon, more on larger maps */
create_object SALMON {
  number_of_objects 25
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 2
}

/* 30 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 30
  set_scaling_to_map_size
  set_gaia_object_only
}
```

---

### 184

> **They ask:** We build a map script together, part by part. The wish: something with 12 sea rocks 1 on newshallow and pine forest of 4 percent in 8 clumps on dirt 3
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: pine forest of 4 percent in 8 clumps on dirt 3, pine forest of 4 percent in 8 clumps on dirt, mediterranean forest of 1 percent in 6 clumps on grass 2, junglegrass of 6 percent in 12 clumps on grass 2
> Ground: newshallow of 2 percent in 6 clumps on ice, grass of 10 percent in 16 clumps on dirt 3, grass 3 of 10 percent in 16 clumps on dirt 3
> Roads and fords: a way that joins all lands; on it beach becomes beach 4
> Town: one Town Center; the usual villagers, 5 to 7 tiles from the town; one scout, 6 to 8 tiles from the town; 2 llamas for each player, 6 to 8 tiles from the town; 3 sheep for each player on dirt 3, 6 to 8 tiles from the town
> Near resources: 3 deer in each of 3 groups for each player on grass 2, 10 to 13 tiles from the town; 4 berries for each player on dirt 3, 10 to 13 tiles from the town; 6 gold in each of 4 groups for each player, 11 to 20 tiles from the town; 2 groups of 4 gold for each player on dirt 3, 11 to 20 tiles from the town; 4 groups of 6 stone for each player, 11 to 20 tiles from the town; 2 boars, each apart for each player, at least 12 tiles from the towns
> Far resources: 4 gold on land 3478 on dirt 3, 2 relics on ice, 1 relic on shallow, 2 relics on newshallow
> Wild things: 12 sea rocks 1 on newshallow; 12 sea rocks 2 on newshallow; 100 sea rocks 1 on rock, more on larger maps; 100 sea rocks 2 on rock, more on larger maps; 5 orangebush in each of 4 groups for each player on grass 2; 2 groups of 2 wolves on land 3478 on dirt 3
>
> Already on the map: the ground is GRASS, SNOW_LIGHT, DIRT3, DIRT, GRASS2, ICE, SNOW_STRONG, PINE_FOREST, GRASS3, MEDITERRANEAN_FOREST, WATER, MED_WATER, DEEP_WATER. Lands with numbers: 7, 8, 3478.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map ZN@HiddenLake:
> ```rms
> <CONNECTION_GENERATION>
>
> /* used to create the springs and streams */
> create_connect_to_nonplayer_land {
> 	replace_terrain GRASS3 WATER
> 	terrain_cost GRASS3 5
> 	terrain_size GRASS3 3 0
>
> 	replace_terrain DLC_DRYGRASS SHALLOW
> 	terrain_cost DLC_DRYGRASS 5
> 	terrain_size DLC_DRYGRASS 1 0
>
> 	replace_terrain MEDITERRANEAN_FOREST SHALLOW
> 	terrain_cost MEDITERRANEAN_FOREST 5
> 	terrain_size MEDITERRANEAN_FOREST 1 0
>
> 	replace_terrain PALM_DESERT DLC_NEWSHALLOW
> 	terrain_cost PALM_DESERT 5
> 	terrain_size PALM_DESERT 1 0
>
> 	replace_terrain BEACH DLC_NEWSHALLOW
> 	terrain_cost BEACH 5
> 	terrain_size BEACH 1 0
>
> 	replace_terrain DLC_DESERTGRAVEL MED_WATER
> 	terrain_cost DLC_DESERTGRAVEL 5
> 	terrain_size DLC_DESERTGRAVEL 1 0
>
> 	replace_terrain DLC_ROCK MED_WATER
> 	terrain_cost DLC_ROCK 5
> 	terrain_size DLC_ROCK 1 0
> }
>
> /* =================================================================================================== */
> ```
> From the map STRANDED:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
>   replace_terrain WATER DIRT2
>   replace_terrain MED_WATER DIRT2
>   replace_terrain DEEP_WATER DIRT2
>   replace_terrain BEACH DIRT2
>   terrain_cost WATER 7
>   terrain_cost MED_WATER 9
>   terrain_cost DEEP_WATER 15
>   terrain_cost FOREST 7
>   terrain_cost PINE_FOREST 7
>   terrain_cost BEACH 7
>   terrain_size WATER 2 1
>   terrain_size MED_WATER 2 1
>   terrain_size DEEP_WATER 2 1
>   terrain_size BEACH 2 1
>   terrain_size FOREST 0 0
>   terrain_size PINE_FOREST 0 0
> }
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all lands; on it beach becomes beach 4
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all lands; on it beach becomes beach 4 */
create_connect_all_lands {
  replace_terrain BEACH DLC_BEACH4
  terrain_size BEACH 999 0
}
```

---

### 185

> **They ask:** We build a map script together, part by part. The wish: I would like 2 wolves for each player and dirt everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 30 percent for each player; a palm desert land of 3 percent; another palm desert land of 3 percent; another palm desert land of 3 percent
> Heights: 14 hills of up to 7 steps, more on larger maps; another 14 hills of up to 7 steps, more on larger maps
> Forests: palm desert of 13 percent in 9 clumps on dirt
> Ground: dirt 3 of 3 percent in 8 clumps on dirt, desert of 1 percent in 12 clumps on dirt, grass 3 of 6 percent in 8 clumps, dirt 3 of 2 percent in 24 clumps, grass of 2 percent in 30 clumps
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 5 gold in each of 2 groups on land 270 on dirt 3; 4 stone on land 270 on dirt 3; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 palm trees for each player, 4 to 6 tiles from the town; 20 palm trees on dirt, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps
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
> From the map ES@Canals_v2:
> ```rms
> <LAND_GENERATION>
> base_terrain PALM_DESERT
>
> create_player_lands
> {
>   terrain_type                     GRASS2
>   land_percent                     8
>   base_size                        9
> }
>
> create_land
> {
>   terrain_type                     GRASS
>   land_percent                   90
>   left_border                    8
>   top_border                     8
>   right_border                   8
>   bottom_border                  8
> }
>
>
> /* ****************************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: dirt everywhere; one dirt land of 30 percent for each player; a palm desert land of 3 percent; another palm desert land of 3 percent; another palm desert land of 3 percent
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* dirt everywhere */
base_terrain DIRT

/* one dirt land of 30 percent for each player */
create_player_lands {
  terrain_type DIRT
  land_percent 30
  base_size 14
  border_fuzziness 15
  clumping_factor 15
  other_zone_avoidance_distance 10
}

/* a palm desert land of 3 percent */
create_land {
  terrain_type PALM_DESERT
  land_percent 3
  right_border 54
  left_border 24
  top_border 54
  bottom_border 24
  border_fuzziness 15
  other_zone_avoidance_distance 0
  clumping_factor 15
}

/* another palm desert land of 3 percent */
create_land {
  terrain_type PALM_DESERT
  land_percent 3
  right_border 54
  left_border 24
  top_border 24
  bottom_border 54
  border_fuzziness 15
  other_zone_avoidance_distance 0
  clumping_factor 15
}

/* another palm desert land of 3 percent */
create_land {
  terrain_type PALM_DESERT
  land_percent 3
  right_border 24
  left_border 54
  top_border 54
  bottom_border 24
  border_fuzziness 15
  other_zone_avoidance_distance 0
  clumping_factor 15
}
```

---

### 186

> **They ask:** We build a map script together, part by part. The wish: A map with 14 hills of up to 7 steps and water everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass 2 land of 45 percent for every player
> Heights: 14 hills of up to 7 steps, more on larger maps
> Forests: pine forest of 8 percent in 8 clumps on grass 2
> Ground: med water of 40 percent in 10 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins the members of each team; on it grass becomes road 2, grass 2 becomes road 2, grass 3 becomes road 2, grass snow becomes road 2, dirt snow becomes road 2, snow becomes road 2
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: 20 pine trees, more on larger maps; 15 salmon, more on larger maps; 10 snapper, more on larger maps; 25 shore fish, more on larger maps; 5 marlin 1, each apart, more on larger maps; 5 marlin 2, each apart, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> From the map WiC_Golden_Hill:
> ```rms
> <LAND_GENERATION>
>
> base_terrain WATER
>
> create_player_lands
> {
>   terrain_type GRASS2
>   land_percent 100
>   base_size 14
>   border_fuzziness 12
> set_zone_by_team
> other_zone_avoidance_distance 15
> }
>
> create_land
> {
>   terrain_type GRASS3
>   land_percent 100
>   border_fuzziness 12
> bottom_border 30
> top_border 30
> left_border 30
> right_border 30
> other_zone_avoidance_distance 8
> }
>
> /* *********************************** */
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
  left_border 7
  right_border 9
  top_border 7
  bottom_border 9
  set_zone_by_team
  other_zone_avoidance_distance 22
}
```

---

### 187

> **They ask:** We build a map script together, part by part. The wish: I would like 3 macaw and 5 relics.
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
> Already on the map: the ground is WATER, DESERT, GRASS2, PALM_DESERT, JUNGLE, MED_WATER.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: dirt of 2 percent in 32 clumps on desert, dirt of 3 percent in 32 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* dirt of 2 percent in 32 clumps on desert */
create_terrain DIRT {
  base_terrain DESERT
  land_percent 2
  number_of_clumps 32
  set_scale_by_groups
}

/* dirt of 3 percent in 32 clumps on grass 2 */
create_terrain DIRT {
  base_terrain GRASS2
  land_percent 3
  number_of_clumps 32
  set_scale_by_groups
}
```

---

### 188

> **They ask:** We build a map script together, part by part. The wish: something with 15 hills of up to 7 steps on snow and snow forest of 14 percent in 13 clumps on snow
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
> Already on the map: the ground is SNOW, SNOW_FOREST.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: grass snow of 10 percent in 40 clumps on snow, dirt snow of 1 percent in 15 clumps on grass snow
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* grass snow of 10 percent in 40 clumps on snow */
create_terrain GRASS_SNOW {
  base_terrain SNOW
  spacing_to_other_terrain_types 0
  land_percent 10
  number_of_clumps 40
  clumping_factor 1
  set_avoid_player_start_areas
  set_scale_by_size
}

/* dirt snow of 1 percent in 15 clumps on grass snow */
create_terrain DIRT_SNOW {
  base_terrain GRASS_SNOW
  spacing_to_other_terrain_types 0
  land_percent 1
  number_of_clumps 15
  set_scale_by_size
}
```

---

### 189

> **They ask:** We build a map script together, part by part. The wish: Make me a map with forest of 18 percent in 30 clumps on grass and 5 relics, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: forest of 18 percent in 30 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all lands; on it deep water becomes grass 2, leaves becomes grass 2, beach becomes grass 2
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is LEAVES, GRASS, DEEP_WATER, FOREST.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map DEADLYCRACK:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_lands
> {
>   replace_terrain DEEP_WATER GRASS2
>   replace_terrain LEAVES GRASS2
>   replace_terrain BEACH GRASS2
>   terrain_cost DEEP_WATER 99
>   terrain_cost LEAVES 99
>   terrain_cost FOREST 1
>   terrain_cost PINE_FOREST 1
>   terrain_cost SHALLOW 1
>   terrain_cost GRASS 3
>   terrain_cost GRASS2 1
>   terrain_cost GRASS3 3
>   terrain_cost BEACH 99
>   terrain_size DEEP_WATER 6 1
>   terrain_size LEAVES 6 1
>   terrain_size BEACH 7 0
>   terrain_size GRASS 0 0
>   terrain_size GRASS2 0 0
>   terrain_size GRASS3 0 0
>   terrain_size FOREST 0 0
>   terrain_size PINE_FOREST 0 0
> }
> ```
> From the map WiC_Golden_Hill:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_lands
> {
>   replace_terrain LEAVES WATER
>   replace_terrain PINE_FOREST WATER
>   terrain_cost LEAVES 7
>   terrain_cost PINE_FOREST 9
>   terrain_cost DEEP_WATER 15
>   terrain_cost FOREST 7
>   terrain_cost PINE_FOREST 7
>   terrain_cost BEACH 7
>   terrain_size LEAVES 5 1
>   terrain_size PINE_FOREST 4 1
>   terrain_size FOREST 0 0
> }
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all lands; on it deep water becomes grass 2, leaves becomes grass 2, beach becomes grass 2
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all lands; on it deep water becomes grass 2, leaves becomes grass 2, beach becomes grass 2 */
create_connect_all_lands {
  replace_terrain DEEP_WATER GRASS2
  replace_terrain LEAVES GRASS2
  replace_terrain BEACH GRASS2
  terrain_cost DEEP_WATER 99
  terrain_cost LEAVES 99
  terrain_cost FOREST 1
  terrain_cost PINE_FOREST 1
  terrain_cost SHALLOW 1
  terrain_cost GRASS 3
  terrain_cost GRASS2 1
  terrain_cost GRASS3 3
  terrain_cost BEACH 99
  terrain_size DEEP_WATER 6 1
  terrain_size LEAVES 6 1
  terrain_size BEACH 7 0
  terrain_size GRASS 0 0
  terrain_size GRASS2 0 0
  terrain_size GRASS3 0 0
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

---

### 190

> **They ask:** We build a map script together, part by part. The wish: something with 5 relics on dirt 3 and 15 hills of up to 5 steps on dirt 3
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: forest of 5 percent in 12 clumps on dirt 3, pine forest of 1 percent in 14 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* forest of 5 percent in 12 clumps on dirt 3 */
create_terrain FOREST {
  base_terrain DIRT3
  land_percent 5
  number_of_clumps 12
  clumping_factor 25
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* pine forest of 1 percent in 14 clumps on grass */
create_terrain PINE_FOREST {
  base_terrain GRASS
  land_percent 1
  number_of_clumps 14
  clumping_factor 20
  spacing_to_other_terrain_types 2
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 191

> **They ask:** We build a map script together, part by part. The wish: Make me a map with water everywhere and 6 hawks, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one dirt land of 35 percent for every player; a dirt land of 1 percent as land 20; a dirt land of 1 percent as land 23; a dirt land of 1 percent as land 21
> Heights: a few gentle hills
> Forests: palm desert of 6 percent in 15 clumps on dirt
> Ground: med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water, desert of 2 percent in 10 clumps on dirt, dirt 3 of 1 percent in 24 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: 6 hawks, 4 macaw
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> From the map ROCKY_POUND:
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
> create_player_lands
> {
> 	terrain_type DIRT
> 	land_percent 10
> 	base_size 9
> }
> create_land
> {
> 	terrain_type WATER
> 	land_percent 100
> 	top_border 35
> 	bottom_border 35
> 	right_border 35
> 	left_border 35
> 	other_zone_avoidance_distance 5
> }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one dirt land of 35 percent for every player; a dirt land of 1 percent as land 20; a dirt land of 1 percent as land 23; a dirt land of 1 percent as land 21
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one dirt land of 35 percent for every player */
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
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
}

/* a dirt land of 1 percent as land 23 */
create_land {
  terrain_type DIRT
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 23
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
}

/* a dirt land of 1 percent as land 21 */
create_land {
  terrain_type DIRT
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 21
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
}
```

---

### 192

> **They ask:** We build a map script together, part by part. The wish: I would like forest of 11 percent in 13 clumps on grass and 2 oak trees for each player.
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 6 hills of up to 5 steps on grass, more on larger maps; 10 hills of up to 3 steps on grass, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 6 hills of up to 5 steps on grass, more on larger maps */
create_elevation 5 {
  base_terrain GRASS
  number_of_clumps 6
  number_of_tiles 600
  set_scale_by_groups
}

/* 10 hills of up to 3 steps on grass, more on larger maps */
create_elevation 3 {
  base_terrain GRASS
  number_of_clumps 10
  number_of_tiles 600
  set_scale_by_groups
}
```

---

### 193

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 5 relics and 10 dorado, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: ice everywhere; one snow land of 40 percent for each player
> Heights: a few gentle hills
> Forests: pine forest of 6 percent in 14 clumps on snow, pine forest of 4 percent in 12 clumps on ice
> Ground: dirt snow of 8 percent in 50 clumps on ice
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, 4 gold for each player, 3 groups of 3 gold, 2 groups of 4 stone
> Wild things: 10 dorado, more on larger maps; 10 tuna, more on larger maps; 10 snapper, more on larger maps; 4 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 2 pine forest trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is ICE, SNOW, PINE_FOREST.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: dirt snow of 8 percent in 50 clumps on ice
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* dirt snow of 8 percent in 50 clumps on ice */
create_terrain DIRT_SNOW {
  base_terrain ICE
  land_percent 8
  number_of_clumps 50
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 194

> **They ask:** We build a map script together, part by part. The wish: something with palm desert of 9 percent in 191 clumps on dirt and 5 relics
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
> From the map Hamburger (LR):
> ```rms
> <LAND_GENERATION>
>
> base_terrain PALM_DESERT
>
> create_player_lands
> {
>      terrain_type GRASS
>      land_percent 100
>      base_size 9
>      border_fuzziness 100
>      clumping_factor 20
>      set_zone_by_team
> right_border 20
> bottom_border 20
> left_border 20
> top_border 20
>      other_zone_avoidance_distance 4
> }
>
> /* **************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: dirt everywhere; one dirt land of 30 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* dirt everywhere */
base_terrain DIRT

/* one dirt land of 30 percent for each player */
create_player_lands {
  terrain_type DIRT
  land_percent 30
  base_size 13
  border_fuzziness 10
}
```

---

### 195

> **They ask:** We build a map script together, part by part. The wish: Make me a map with pine forest of 3 percent in 3 clumps and 50 hills of up to 7 steps on grass, please.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: grass of 3 percent in 3 clumps on grass 3
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* grass of 3 percent in 3 clumps on grass 3 */
create_terrain GRASS {
  base_terrain GRASS3
  number_of_clumps 3
  spacing_to_other_terrain_types 0
  land_percent 3
  set_scale_by_groups
}
```

---

### 196

> **They ask:** We build a map script together, part by part. The wish: A map with 5 relics and 3 hawks.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: forest of 2 percent in 40 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 3 hawks; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is PINE_FOREST, GRASS.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: forest of 2 percent in 40 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* forest of 2 percent in 40 clumps on grass */
create_terrain FOREST {
  base_terrain GRASS
  number_of_clumps 40
  spacing_to_other_terrain_types 5
  land_percent 2
  set_avoid_player_start_areas
  set_scale_by_size
}
```

---

[Next page](part_v3_14.md)
