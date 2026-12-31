# The workshop: from the plan to a part of the map, page 27 of 28

### 349

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 2 oak trees for each player and 5 relics, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: bamboo of 8 percent in 100 clumps on grass 2
> Ground: grass 2 of 60 percent in 10 clumps on water, med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water
> Roads and fords: a way that joins all players; on it beach becomes pine forest, water becomes pine forest, med water becomes pine forest
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 2 to 12 tiles from the town
> Near resources: 5 deer for each player, 3 to 10 tiles from the town; 1 boar for each player, 3 to 12 tiles from the town; 6 gold in each of 2 groups for each player, 8 to 12 tiles from the town; 4 stone in each of 2 groups for each player, 8 to 12 tiles from the town; 2 berries for each player, 6 to 16 tiles from the town
> Far resources: 5 relics, each apart, at least 25 tiles from the towns
> Wild things: 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 19 dorado, more on larger maps; 1 tuna; 1 snapper; 6 marlin 2, more on larger maps
>
> Already on the map: the ground is PALM_DESERT, GRASS, WATER, GRASS2, BAMBOO, MED_WATER, DEEP_WATER.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map CM_AP_Two_Rivers:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_lands
> {
>   replace_terrain WATER SHALLOW
>   replace_terrain MED_WATER SHALLOW
>   replace_terrain DEEP_WATER SHALLOW
>   replace_terrain BEACH SHALLOW
>   terrain_cost WATER 4
>   terrain_cost MED_WATER 7
>   terrain_cost DEEP_WATER 12
>   terrain_cost FOREST 7
>   terrain_cost PINE_FOREST 7
>   terrain_cost BEACH 4
>   terrain_size WATER 3 1
>   terrain_size MED_WATER 3 1
>   terrain_size DEEP_WATER 3 1
>   terrain_size BEACH 3 1
>   terrain_size GRASS 0 0
>   terrain_size FOREST 0 0
>   terrain_size PINE_FOREST 0 0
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
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all players; on it beach becomes pine forest, water becomes pine forest, med water becomes pine forest
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all players; on it beach becomes pine forest, water becomes pine forest, med water becomes pine forest */
create_connect_all_players_land {
  replace_terrain BEACH PINE_FOREST
  replace_terrain PINE_FOREST PINE_FOREST
  replace_terrain WATER PINE_FOREST
  replace_terrain MED_WATER PINE_FOREST
  terrain_cost PINE_FOREST 2
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_size PINE_FOREST 21 0
}
```

---

### 350

> **They ask:** We build a map script together, part by part. The wish: A special map that goes from snow in the north to warm lands in the south.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 24 hills of up to 3 steps on leaves
> Forests: forestautumn of 2 percent in 14 clumps on dirt 3, forestdead of 1 percent in 60 clumps on snow
> Ground: grass of 2 percent in 16 clumps on dirt 3, grass 3 of 2 percent in 10 clumps on snow, snow of 4 percent in 40 clumps on grass 3, leaves of 1 percent in 16 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: 60 dead trees, each apart on snow
>
> Already on the map: the ground is SNOW, DIRT3, GRASS, ROAD, ROAD2, GRASS2, DIRT, GRASS3, DESERT, PINE_FOREST, LEAVES.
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 24 hills of up to 3 steps on leaves
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 24 hills of up to 3 steps on leaves */
create_elevation 3 {
  base_terrain LEAVES
  number_of_clumps 24
  number_of_tiles 2000
  enable_balanced_elevation
}
```

---

### 351

> **They ask:** We build a map script together, part by part. The wish: something with dirt everywhere and palm desert of 9 percent in 191 clumps on dirt
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 30 percent for each player
> Heights: 15 hills of up to 6 steps, more on larger maps; 15 hills of up to 3 steps on dirt, more on larger maps
> Forests: palm desert of 9 percent in 191 clumps on dirt
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 2 to 4 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 10 relics, each apart; 4 gold for each player
> Wild things: 22 dorado, more on larger maps; 22 tuna, more on larger maps; 22 snapper, more on larger maps; 8 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 1 trade workshop for each player
>
> Already on the map: the ground is DIRT, PALM_DESERT.
>
> The words of `<ELEVATION_GENERATION>`:
> - `create_elevation` may hold: base_terrain TYPE; number_of_clumps N; set_scale_by_size; set_scale_by_groups; spacing N; enable_balanced_elevation
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 15 hills of up to 6 steps, more on larger maps; 15 hills of up to 3 steps on dirt, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 15 hills of up to 6 steps, more on larger maps */
create_elevation 6 {
  number_of_clumps 15
  number_of_tiles 5000
  set_scale_by_groups
  set_scale_by_size
}

/* 15 hills of up to 3 steps on dirt, more on larger maps */
create_elevation 3 {
  base_terrain DIRT
  number_of_clumps 15
  number_of_tiles 3000
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 352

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
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> ```
> ```rms
> create_object SCYTHIAN_SCOUT {
> 	set_place_for_every_player
> 	max_distance_to_players 1
> }
> ```
> ```rms
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 9
> }
> ```
> ```rms
> create_object SHEEP {
> 	number_of_objects 3
> 	set_place_for_every_player
> 	temp_min_distance_group_placement 5
> 	find_closest
> 	terrain_to_place_on GRASS2
> }
> ```
> ```rms
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 7
> }
> ```
>
> Now write part 7 of 10 and nothing else: what every player begins with: TOWN_CENTER, VILLAGER, SCOUT, then SHEEP near the town. The plan says: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the Town Center */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* one Town Center */
create_object TOWN_CENTER {
  set_place_for_every_player
  group_placement_radius 18
  min_distance_to_players 0
  max_distance_to_players 0
}

/* the usual villagers */
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

/* one scout, 7 to 9 tiles from the town */
create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}

/* 4 sheep for each player, 10 to 12 tiles from the town */
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
}
```

---

### 353

> **They ask:** We build a map script together, part by part. The wish: could every town have a moat round it, with a way over?
>
> The plan:
> Theme: Every town behind its own water
> Players: in a circle
> Lands: med water everywhere; one grass land of 15 percent for every player
> Heights: 14 hills of up to 7 steps, more on larger maps
> Forests: forest of 16 percent in 10 clumps on grass 2, forest of 1 percent in 3 clumps on grass 2
> Ground: grass 3 of 4 percent in 16 clumps on grass, dirt of 2 percent in 24 clumps on grass 2, grass of 1 percent in 12 clumps on grass 2, dirt of 1 percent in 12 clumps on grass, dirt 3 of 2 percent in 30 clumps on grass 2
> Roads and fords: a way that joins all players; on it med water becomes grass, beach becomes grass
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 6 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 6 hawks, more on larger maps; 3 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 20 oak trees, more on larger maps, at least 8 tiles from the towns
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map ES@Moats_v2:
> ```rms
> <LAND_GENERATION>
> base_terrain MED_WATER
>
> create_player_lands
> {
> terrain_type                     GRASS
> land_percent                     15
> base_size                        12
> other_zone_avoidance_distance    16
> }
>
> /* ****************************************************** */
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: med water everywhere; one grass land of 15 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* med water everywhere */
base_terrain MED_WATER

/* one grass land of 15 percent for every player */
create_player_lands {
  terrain_type GRASS
  land_percent 15
  base_size 12
  other_zone_avoidance_distance 16
}
```

---

### 354

> **They ask:** We build a map script together, part by part. The wish: something with 5 relics and jungle of 12 percent in 11 clumps on grass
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
> Near resources: 2 groups of 2 turkeys for each player, 14 to 27 tiles from the town; 2 turkeys in each of 2 groups for each player, 18 to 30 tiles from the town; 4 deer for each player, 18 to 24 tiles from the town; 1 javelina for each player, 16 to 21 tiles from the town; 6 berries for each player, 12 to 17 tiles from the town; 7 gold for each player, 13 to 16 tiles from the town
> Far resources: 5 relics; 4 gold for each player; 4 stone for each player; 2 groups of 3 gold, more on larger maps; 3 stone, more on larger maps
> Wild things: 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town; 25 jungle trees, more on larger maps, at least 20 tiles from the towns; 2 jaguars for each player, 33 to 45 tiles from the town; 2 jaguars, each apart, more on larger maps, at least 40 tiles from the towns
>
> Already on the map: the ground is WATER, GRASS, JUNGLE, SHALLOW.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics; 4 gold for each player; 4 stone for each player; 2 groups of 3 gold, more on larger maps; 3 stone, more on larger maps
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

/* 4 gold for each player */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 26
  max_distance_to_players 32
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
  min_distance_to_players 40
  set_scaling_to_map_size
  temp_min_distance_group_placement 25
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
  temp_min_distance_group_placement 25
  min_distance_group_placement 12
}
```

---

### 355

> **They ask:** We build a map script together, part by part. The wish: I would like 14 hills of up to 5 steps on grass and 2 pine trees for each player.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 14 hills of up to 5 steps on grass, more on larger maps; 7 hills of up to 5 steps on dirt, more on larger maps
> Forests: pine forest of 11 percent in 8 clumps on grass, palm desert of 1 percent in 3 clumps on desert
> Ground: dirt of 3 percent in 3 clumps on desert, dirt of 2 percent in 27 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 12 to 24 tiles from the town; 4 deer for each player, 14 to 24 tiles from the town; 1 boar for each player, 14 to 18 tiles from the town; 1 boar for each player, 16 to 20 tiles from the town; 7 gold for each player, 12 to 14 tiles from the town; 5 stone for each player, 14 to 16 tiles from the town
> Far resources: 5 relics
> Wild things: 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 19 dorado, more on larger maps; 1 tuna; 1 snapper; 6 marlin 2, more on larger maps
>
> Already on the map: the ground is DIRT, GRASS, DESERT, PINE_FOREST, PALM_DESERT.
>
> The words of `<ELEVATION_GENERATION>`:
> - `create_elevation` may hold: base_terrain TYPE; number_of_clumps N; set_scale_by_size; set_scale_by_groups; spacing N; enable_balanced_elevation
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 14 hills of up to 5 steps on grass, more on larger maps; 7 hills of up to 5 steps on dirt, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 14 hills of up to 5 steps on grass, more on larger maps */
create_elevation 5 {
  base_terrain GRASS
  number_of_clumps 14
  number_of_tiles 2000
  set_scale_by_groups
  set_scale_by_size
}

/* 7 hills of up to 5 steps on dirt, more on larger maps */
create_elevation 5 {
  base_terrain DIRT
  number_of_clumps 7
  number_of_tiles 600
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 356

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
> Already on the map: the ground is PINE_FOREST, GRASS2, GRASS.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: bamboo of 1 percent in 3 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* bamboo of 1 percent in 3 clumps on grass 2 */
create_terrain BAMBOO {
  base_terrain GRASS2
  spacing_to_other_terrain_types 5
  land_percent 1
  number_of_clumps 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 357

> **They ask:** We build a map script together, part by part. The wish: Can you make a forest map where every tree is dead? Somewhere between Black Forest and Sherwood.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: leaves everywhere; one dirt 2 land of 29 percent for every player
> Heights: 16 hills of up to 3 steps, more on larger maps; 10 hills of up to 5 steps, more on larger maps; 8 hills of up to 7 steps, more on larger maps
> Forests: woods in clumps, away from the towns
> Ground: dirt 3 of 7 percent in 14 clumps on dirt 2, leaves of 7 percent in 14 clumps on dirt 2, dirt 3 of 4 percent in 30 clumps on leaves, dirt 2 of 8 percent in 30 clumps on leaves, dirt 2 of 6 percent in 30 clumps on leaves
> Roads and fords: a way that joins all players; on it leaves becomes dirt 2
> Town: one Town Center; the usual villagers, 5 to 7 tiles from the town; one scout, 6 to 8 tiles from the town; 4 goats for each player, 7 to 9 tiles from the town
> Near resources: 5 berries for each player, 8 to 10 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 groups of 2 goats for each player, 17 to 22 tiles from the town; 2 boars, each apart for each player, 16 to 22 tiles from the town
> Far resources: 3 groups of 4 gold for each player, 25 to 35 tiles from the town; 5 relics, at least 27 tiles from the towns
> Wild things: 10 dead trees in each of 50 groups on leaves, more on larger maps, at least 9 tiles from the towns; 10 tree g in each of 50 groups on leaves, more on larger maps, at least 9 tiles from the towns; 3 tree f for each player, 3 to 9 tiles from the town; 3 tree i for each player, 3 to 9 tiles from the town; 4 wolves for each player, 30 to 40 tiles from the town; 8 wolves, each apart, more on larger maps, at least 40 tiles from the towns
>
> Already on the map: the ground is LEAVES, DIRT2.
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 16 hills of up to 3 steps, more on larger maps; 10 hills of up to 5 steps, more on larger maps; 8 hills of up to 7 steps, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 16 hills of up to 3 steps, more on larger maps */
create_elevation 3 {
  base_terrain LEAVES
  number_of_clumps 16
  number_of_tiles 2000
  set_scale_by_size
  enable_balanced_elevation
}

/* 10 hills of up to 5 steps, more on larger maps */
create_elevation 5 {
  base_terrain LEAVES
  number_of_clumps 10
  number_of_tiles 2000
  set_scale_by_size
  enable_balanced_elevation
}

/* 8 hills of up to 7 steps, more on larger maps */
create_elevation 7 {
  base_terrain LEAVES
  number_of_clumps 8
  number_of_tiles 2000
  set_scale_by_size
  enable_balanced_elevation
}
```

---

### 358

> **They ask:** We build a map script together, part by part. The wish: One continent, green at the edges, a small desert in the heart of it.
>
> The plan:
> Theme: A green continent with a desert heart
> Players: in a circle
> Lands: water everywhere; one grass land of 35 percent for each player; a desert land of 12 percent as land 360
> Heights: a few gentle hills
> Forests: pine forest of 5 percent in 6 clumps, palm desert of 1 percent in 2 clumps on desert
> Ground: dirt of 2 percent in 6 clumps on desert, grass 3 of 4 percent in 6 clumps on grass, dirt of 3 percent in 6 clumps on grass, med water of 70 percent in 10 clumps on water, deep water of 40 percent in 8 clumps on med water
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; another 1 boar for each player, 16 to 22 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town; 4 gold for each player, 12 to 16 tiles from the town; 2 groups of 2 sheep for each player, 14 to 24 tiles from the town
> Far resources: 5 relics, each apart, at least 25 tiles from the towns
> Wild things: 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 18 pine trees, more on larger maps, at least 8 tiles from the towns; 4 hawks, more on larger maps; 10 dorado, more on larger maps; 10 tuna, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, DESERT, PINE_FOREST, DIRT, PALM_DESERT, GRASS3, MED_WATER, DEEP_WATER. Lands with numbers: 360.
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
> ```rms
> create_object TREE_I {
> 	terrain_to_place_on DESERT
> 	number_of_objects 30
> 	set_gaia_object_only
> 	set_scaling_to_map_size
> 	min_distance_to_players 16
> 	set_circular_placement
> 	min_distance_group_placement 2
> 	temp_min_distance_group_placement 13
>   	resource_delta 2375
> }
> ```
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 18 pine trees, more on larger maps, at least 8 tiles from the towns; 4 hawks, more on larger maps; 10 dorado, more on larger maps; 10 tuna, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 pine trees for each player, 4 to 5 tiles from the town */
create_object PINETREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

/* 3 pine trees for each player, 6 to 8 tiles from the town */
create_object PINETREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}

/* 18 pine trees, more on larger maps, at least 8 tiles from the towns */
create_object PINETREE {
  number_of_objects 18
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}

/* 4 hawks, more on larger maps */
create_object HAWK {
  number_of_objects 4
  set_scaling_to_map_size
}

/* 10 dorado, more on larger maps */
create_object DORADO {
  number_of_objects 10
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
  min_distance_group_placement 4
}

/* 10 tuna, more on larger maps */
create_object TUNA {
  number_of_objects 10
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 4
}
```

---

### 359

> **They ask:** We build a map script together, part by part. The wish: something with 5 relics and 20 hills of up to 5 steps on dirt 3
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: desert everywhere; one grass land of 8 percent for every player; a dirt 3 land of 70 percent, 3 steps high
> Heights: 20 hills of up to 5 steps on dirt 3, more on larger maps; 6 hills of up to 7 steps on dirt 3, more on larger maps
> Forests: forest of 12 percent in 20 clumps on dirt 3, pine forest of 1 percent in 10 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 3 deer for each player, 12 to 16 tiles from the town; 2 boars for each player, 9 to 16 tiles from the town
> Far resources: 5 relics, each apart, at least 25 tiles from the towns
> Wild things: 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 2 pine trees for each player
>
> Already on the map: the ground is DESERT, GRASS, DIRT3, SHALLOW, FOREST, PINE_FOREST, GRASS3.
>
> The words of `<ELEVATION_GENERATION>`:
> - `create_elevation` may hold: base_terrain TYPE; number_of_clumps N; set_scale_by_size; set_scale_by_groups; spacing N; enable_balanced_elevation
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 20 hills of up to 5 steps on dirt 3, more on larger maps; 6 hills of up to 7 steps on dirt 3, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 20 hills of up to 5 steps on dirt 3, more on larger maps */
create_elevation 5 {
  base_terrain DIRT3
  number_of_clumps 20
  number_of_tiles 8000
  set_scale_by_groups
  set_scale_by_size
}

/* 6 hills of up to 7 steps on dirt 3, more on larger maps */
create_elevation 7 {
  base_terrain DIRT3
  number_of_clumps 6
  number_of_tiles 3000
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 360

> **They ask:** We build a map script together, part by part. The wish: like oasis but make it winter
>
> The plan:
> Theme: A frozen pool inside a ring of snowy wood
> Players: in a circle
> Lands: snow everywhere; a snow forest land of 60 percent; a ice land of 5 percent; one snow land of 30 percent for each player
> Heights: 14 hills of up to 7 steps on snow, more on larger maps
> Forests: snow forest of 3 percent in 12 clumps on snow
> Ground: deep water of 1 percent in 6 clumps on med water, dirt snow of 4 percent in 8 clumps on snow, grass snow of 5 percent in 24 clumps on snow
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 groups of 3 sheep for each player, at least 35 tiles from the towns; 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
> Far resources: 4 gold for each player, 3 groups of 3 gold, 4 stone in each of 2 groups, 5 relics
> Wild things: 40 snowpine trees, more on larger maps; 4 dorado, more on larger maps; 3 snapper, more on larger maps; 5 shore fish, more on larger maps; 2 wolves for each player; 2 wolves, each apart, more on larger maps
>
> Already on the map: the ground is SNOW, SNOW_FOREST, ICE, MED_WATER, DEEP_WATER.
>
> The words of `<TERRAIN_GENERATION>`:
> - `create_terrain` may hold: base_terrain TYPE; beach_terrain TYPE; spacing_to_other_terrain_types N; spacing_to_specific_terrain TYPE N; set_flat_terrain_only; land_percent %; number_of_clumps N; clumping_factor N; set_scale_by_size; set_scale_by_groups; set_avoid_player_start_areas N; height_limits N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> ```rms
> create_terrain FOREST {
> 	base_terrain GRASS
> 	land_percent 7
> 	number_of_clumps 14
> 	set_scale_by_groups
> 	spacing_to_other_terrain_types 2
> }
> ```
>
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: snow forest of 3 percent in 12 clumps on snow
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* snow forest of 3 percent in 12 clumps on snow */
create_terrain SNOW_FOREST {
  base_terrain SNOW
  spacing_to_other_terrain_types 5
  land_percent 3
  number_of_clumps 12
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 361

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
> Already on the map: the ground is GRASS2, GRASS, LEAVES, FOREST, WATER_GREEN, DIRT2.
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
> create_object SEA_ROCKS_2 {
> 	number_of_objects 1
> 	place_on_specific_land_id 2
> 	find_closest
> }
> ```
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 wolves for each player; 2 dead trees for each player, 4 to 6 tiles from the town; 3 dead trees for each player, 8 to 10 tiles from the town; 36 dead trees on grass 2, more on larger maps; 110 groups of 6 grave on leaves, more on larger maps; 90 groups of 6 skeleton on leaves, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 wolves for each player */
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_actor_area 1030
  max_distance_to_players 35
  temp_min_distance_group_placement 15
  avoid_forest_zone 2
  min_distance_group_placement 1
}

/* 2 dead trees for each player, 4 to 6 tiles from the town */
create_object DLC_DEADTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  set_circular_placement
}

/* 3 dead trees for each player, 8 to 10 tiles from the town */
create_object DLC_DEADTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 10
  set_circular_placement
}

/* 36 dead trees on grass 2, more on larger maps */
create_object DLC_DEADTREE {
  number_of_objects 36
  set_gaia_object_only
  terrain_to_place_on GRASS2
  set_scaling_to_map_size
}

/* 110 groups of 6 grave on leaves, more on larger maps */
create_object GRAVE {
  number_of_groups 110
  number_of_objects 6
  set_loose_grouping
  set_gaia_object_only
  terrain_to_place_on LEAVES
  set_scaling_to_map_size
}

/* 90 groups of 6 skeleton on leaves, more on larger maps */
create_object SKELETON {
  number_of_groups 90
  number_of_objects 6
  set_loose_grouping
  set_gaia_object_only
  terrain_to_place_on LEAVES
  set_scaling_to_map_size
}
```

---

### 362

> **They ask:** We build a map script together, part by part. The wish: Could you make several pieces of land with bridges of grass between them, and seas at the sides?
>
> The plan:
> Theme: Lands between the seas, tied by strips of grass
> Players: in a circle
> Lands: water everywhere; a grass land of 18 percent; a grass land of 7 percent as land 23; a grass land of 7 percent as land 24; a grass land of 7 percent as land 26
> Heights: a few gentle hills
> Forests: jungle of 7 percent in 10 clumps on grass
> Ground: dirt of 9 percent in 8 clumps on grass, grass 3 of 2 percent in 24 clumps on grass, med water of 10 percent in 8 clumps on water, med water of 2 percent in 20 clumps on water, deep water of 2 percent in 8 clumps on med water
> Roads and fords: a way that joins all lands; on it water becomes grass, med water becomes grass, deep water becomes grass, beach becomes grass
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 12 to 30 tiles from the town; 4 deer for each player, 10 to 22 tiles from the town; 2 boars, each apart for each player, 12 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
> Far resources: 3 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 6 hawks; 6 macaw; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, JUNGLE, DIRT, PALM_DESERT, GRASS3, MED_WATER, DEEP_WATER. Lands with numbers: 23, 24, 26, 27.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 3 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 3 relics, each apart, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 1
  number_of_groups 3
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 20
}

/* 4 gold for each player, 25 to 35 tiles from the town */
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

/* 2 groups of 4 stone, at least 40 tiles from the towns */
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

[Next page](part_v1_28.md)
