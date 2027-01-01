# The workshop: from the plan to a part of the map, page 20 of 29

### 263

> **They ask:** We build a map script together, part by part. The wish: A map with 5 relics and shallow everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: shallow everywhere; a grass 3 land of 5 percent; another a grass 3 land of 5 percent; a shallow land of 25 percent as land 10
> Heights: 60 hills of up to 7 steps, more on larger maps
> Forests: palm desert of 12 percent in 40 clumps on desert, jungle of 1 percent in 6 clumps on shallow, jungle of 1 percent in 4 clumps on shallow, jungle of 1 percent in 6 clumps on grass 3
> Ground: water of 2 percent in 16 clumps on shallow, water of 2 percent in 12 clumps on shallow, dirt 3 of 2 percent in 6 clumps on shallow, dirt 3 of 1 percent in 4 clumps on shallow, dirt 2 of 3 percent in 27 clumps on desert
> Roads and fords: a way that joins all lands; on it beach becomes shallow, water becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, 4 gold for each player
> Wild things: 3 hawks; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is SHALLOW, GRASS3, DESERT, WATER, PALM_DESERT. Lands with numbers: 10.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: water of 2 percent in 16 clumps on shallow, water of 2 percent in 12 clumps on shallow, dirt 3 of 2 percent in 6 clumps on shallow, dirt 3 of 1 percent in 4 clumps on shallow, dirt 2 of 3 percent in 27 clumps on desert
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* water of 2 percent in 16 clumps on shallow */
create_terrain WATER {
  base_terrain SHALLOW
  number_of_clumps 16
  spacing_to_other_terrain_types 1
  land_percent 2
}

/* water of 2 percent in 12 clumps on shallow */
create_terrain WATER {
  base_terrain SHALLOW
  number_of_clumps 12
  spacing_to_other_terrain_types 2
  land_percent 2
}

/* dirt 3 of 2 percent in 6 clumps on shallow */
create_terrain DIRT3 {
  base_terrain SHALLOW
  number_of_clumps 6
  spacing_to_other_terrain_types 1
  land_percent 2
  set_scale_by_groups
}

/* dirt 3 of 1 percent in 4 clumps on shallow */
create_terrain DIRT3 {
  base_terrain SHALLOW
  number_of_clumps 4
  spacing_to_other_terrain_types 1
  land_percent 1
  set_scale_by_groups
}

/* dirt 2 of 3 percent in 27 clumps on desert */
create_terrain DIRT2 {
  base_terrain DESERT
  spacing_to_other_terrain_types 0
  land_percent 3
  number_of_clumps 27
  set_avoid_player_start_areas
}
```

---

### 264

> **They ask:** We build a map script together, part by part. The wish: We start on poor little islands and have to sail to the rich mainland.
>
> The plan:
> Theme: Poor islands, and a rich land across the sea
> Players: in a circle
> Lands: water everywhere; one dirt land of 15 percent for every player; a dirt land of 40 percent as land 21
> Heights: 14 hills of up to 7 steps on dirt, more on larger maps
> Forests: palm desert of 6 percent in 14 clumps on dirt, forest of 1 percent in 3 clumps on grass
> Ground: med water of 60 percent in 10 clumps on water, deep water of 10 percent in 6 clumps on med water, desert of 8 percent in 8 clumps on dirt, dirt 3 of 2 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout
> Near resources: 7 berries for each player, 2 sheep for each player, 4 sheep for each player, 4 deer for each player
> Far resources: 5 relics on land 21, at least 25 tiles from the towns; 6 gold on land 21, more with more players, at least 25 tiles from the towns; 6 stone on land 21, more with more players, at least 25 tiles from the towns
> Wild things: 2 palm trees for each player; 3 palm trees for each player; 6 hawks, more on larger maps; 30 palm trees, more on larger maps; 15 dorado, more on larger maps; 15 snapper, more on larger maps
>
> Already on the map: the ground is WATER, DIRT, MED_WATER, DEEP_WATER, PALM_DESERT, DESERT, FOREST, DIRT3, GRASS3. Lands with numbers: 21.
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 14 hills of up to 7 steps on dirt, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 14 hills of up to 7 steps on dirt, more on larger maps */
create_elevation 7 {
  base_terrain DIRT
  number_of_clumps 14
  number_of_tiles 2000
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 265

> **They ask:** We build a map script together, part by part. The wish: something with jungle of 12 percent in 24 clumps on grass and 5 relics
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: jungle of 12 percent in 24 clumps on grass
> Ground: beach of 10 percent in 100 clumps on water, water of 2 percent in 32 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 turkeys for each player, 9 to 11 tiles from the town
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 12 to 16 tiles from the town; 2 groups of 2 turkeys for each player, 14 to 30 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town; 4 deer for each player, 18 to 24 tiles from the town
> Far resources: 5 relics, each apart, at least 25 tiles from the towns
> Wild things: 6 hawks; 4 macaw; 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 1, more on larger maps
>
> Already on the map: the ground is WATER, BEACH, JUNGLE.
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
> create_object BOAR {
>   number_of_groups 2
>   number_of_objects 1
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 14
>   max_distance_to_players 20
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 12 to 16 tiles from the town; 2 groups of 2 turkeys for each player, 14 to 30 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town; 4 deer for each player, 18 to 24 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 7 gold for each player, 12 to 16 tiles from the town */
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

/* 5 stone for each player, 12 to 16 tiles from the town */
create_object STONE {
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

/* 2 groups of 2 turkeys for each player, 14 to 30 tiles from the town */
create_object TURKEY {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}

/* 6 berries for each player, 10 to 12 tiles from the town */
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
}

/* 2 boars for each player, 16 to 22 tiles from the town */
create_object BOAR {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 22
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
```

---

### 266

> **They ask:** We build a map script together, part by part. The wish: whats the most insane map script you know of that still works. like the longest most ridiculous one. bonus points if theres sheep
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: one rock land of 90 percent for every player
> Heights: a few gentle hills
> Forests: forest of 4 percent in 9 clumps on grass, junglegrass of 2 percent in 3 clumps on grass, another junglegrass of 2 percent in 3 clumps on grass
> Ground: water of 3 tiles in 3 clumps on grass 2, leaves of 5 percent in 3 clumps on grass, another leaves of 5 percent in 3 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; one scout; the usual villagers, 5 to 6 tiles from the town
> Near resources: 3 sheep for each player on grass 2, 2 boars for each player, 4 pigs for each player, 6 berries for each player, 7 gold for each player, 4 gold for each player
> Far resources: 5 relics
> Wild things: 1 granary for each player on grass 2; 3 shore fish; 20 plant on grass 2, more on larger maps; 2 dead trees for each player, 4 to 6 tiles from the town; 3 dead trees for each player, 8 to 10 tiles from the town; 3 wolves, more with more players
>
> Already on the map: the ground is GRASS, GRASS2, WATER, GRAVEL_DEFAULT, ICE, DIRT3.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: forest of 4 percent in 9 clumps on grass, junglegrass of 2 percent in 3 clumps on grass, another junglegrass of 2 percent in 3 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* forest of 4 percent in 9 clumps on grass */
create_terrain FOREST {
  base_terrain GRASS
  number_of_clumps 9
  land_percent 4
  set_scale_by_groups
}

/* junglegrass of 2 percent in 3 clumps on grass */
create_terrain DLC_JUNGLEGRASS {
  base_terrain GRASS
  land_percent 2
  number_of_clumps 3
  set_scale_by_groups
  terrain_mask 1
}

/* another junglegrass of 2 percent in 3 clumps on grass */
create_terrain DLC_JUNGLEGRASS {
  base_terrain GRASS
  base_layer DLC_JUNGLEGRASS
  land_percent 2
  number_of_clumps 3
  set_scale_by_groups
  terrain_mask 0
  spacing_to_other_terrain_types 3
}
```

---

### 267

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

### 268

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 5 relics and 3 hawks, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass 3 land of 5 percent for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all players; on it pine forest becomes grass
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, 4 gold for each player, 3 gold in each of 3 groups, 4 stone in each of 2 groups
> Wild things: 3 hawks; 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps
>
> Already on the map: the ground is GRASS, GRASS3, DIRT3, PINE_FOREST, DIRT.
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
> From the map GREENCIRCLE:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_lands
> {
>   replace_terrain FOREST GRASS
>   terrain_cost WATER 7
>   terrain_cost MED_WATER 9
>   terrain_cost DEEP_WATER 15
>   terrain_cost GRASS 2
>   terrain_cost FOREST 7
>   terrain_cost PINE_FOREST 7
>   terrain_cost BEACH 7
>   terrain_size FOREST 10 1
>   terrain_size GRASS 0 0
>   terrain_size PINE_FOREST 0 0
> }
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all players; on it pine forest becomes grass
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all players; on it pine forest becomes grass */
create_connect_all_players_land {
  replace_terrain PINE_FOREST GRASS
  terrain_cost PINE_FOREST 2
  terrain_size PINE_FOREST 7 1
}
```

---

### 269

> **They ask:** We build a map script together, part by part. The wish: I would like pine forest of 8 percent in 10 clumps and water everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 55 percent for every player
> Heights: a few gentle hills
> Forests: pine forest of 8 percent in 10 clumps
> Ground: med water of 40 percent in 6 clumps on water, deep water of 5 percent in 6 clumps on med water, deep water of 1 percent in 20 clumps on med water, med water of 1 percent in 30 clumps on deep water, water of 1 percent in 30 clumps on med water
> Roads and fords: a way that joins all players; on it water becomes road, med water becomes road, deep water becomes road, beach becomes road
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 12 to 30 tiles from the town; 4 deer for each player, 10 to 22 tiles from the town; 2 boars, each apart for each player, 12 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns; 2 relics, each apart, at least 25 tiles from the towns
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 13 dorado, more on larger maps; 13 tuna, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, GRASS2, PINE_FOREST, MED_WATER, DEEP_WATER.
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
> 	number_of_objects 5
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 14
> 	max_distance_to_players 18
> 	set_circular_placement
> 	min_distance_group_placement 4
> 	max_distance_to_other_zones 6
> 	avoid_forest_zone 2
> }
> ```
> ```rms
> create_object GOLD {
> 	number_of_objects 7
> 	group_placement_radius 3
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 12
> 	max_distance_to_players 16
> 	set_circular_placement
> 	min_distance_group_placement 4
> 	avoid_forest_zone 3
> }
> ```
>
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns; 2 relics, each apart, at least 25 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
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

/* 3 gold in each of 3 groups, at least 40 tiles from the towns */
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

### 270

> **They ask:** We build a map script together, part by part. The wish: Make me a map with pine forest of 5 percent in 40 clumps on leaves and 3 hawks, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: leaves everywhere; one leaves land of 25 percent for each player
> Heights: 10 hills of up to 3 steps on leaves, more on larger maps
> Forests: pine forest of 5 percent in 40 clumps on leaves
> Ground: water of 3 percent in 5 clumps on leaves, grass 3 of 8 percent in 35 clumps on leaves, dirt 2 of 3 percent in 35 clumps on leaves
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, 4 gold for each player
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: leaves everywhere; one leaves land of 25 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* leaves everywhere */
base_terrain LEAVES

/* one leaves land of 25 percent for each player */
create_player_lands {
  terrain_type LEAVES
  land_percent 25
  zone 1
  base_size 8
}
```

---

### 271

> **They ask:** We build a map script together, part by part. The wish: Make me a map with bamboo of 8 percent in 20 clumps on grass and 5 relics, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: shallow everywhere; a deep water land of 1 percent; one grass land of 55 percent for each player
> Heights: 15 hills of up to 5 steps on grass, more on larger maps
> Forests: bamboo of 8 percent in 20 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 2 bamboo trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is SHALLOW, DEEP_WATER, GRASS, WATER.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: bamboo of 8 percent in 20 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* bamboo of 8 percent in 20 clumps on grass */
create_terrain BAMBOO {
  base_terrain GRASS
  land_percent 8
  number_of_clumps 20
  set_scale_by_groups
  clumping_factor 100
  height_limits 0 0
  set_avoid_player_start_areas
}
```

---

### 272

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
> Already on the map: the ground is SNOW, SNOW_FOREST, ICE, MED_WATER, DEEP_WATER, DIRT_SNOW, GRASS_SNOW, DIRT.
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 14 hills of up to 7 steps on snow, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 14 hills of up to 7 steps on snow, more on larger maps */
create_elevation 7 {
  base_terrain SNOW
  number_of_clumps 14
  number_of_tiles 2000
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 273

> **They ask:** We build a map script together, part by part. The wish: something with 13 dorado and forest of 12 percent in 20 clumps on dirt 3
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: desert everywhere; one grass land of 8 percent for every player; a dirt 3 land of 70 percent, 3 steps high
> Heights: 20 hills of up to 5 steps, more on larger maps; 6 hills of up to 7 steps, more on larger maps
> Forests: forest of 12 percent in 20 clumps on dirt 3, pine forest of 1 percent in 10 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 3 deer for each player, 2 boars for each player
> Far resources: 3 relics, each apart
> Wild things: 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 2 pine trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map DesertArabia_v4:
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
>
> create_player_lands
> {
>   terrain_type  DIRT
>   land_percent                     60
>   base_size                        15
>   border_fuzziness                 15
>   clumping_factor                  15
> }
>
> /* ****************************************************** */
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: desert everywhere; one grass land of 8 percent for every player; a dirt 3 land of 70 percent, 3 steps high
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* desert everywhere */
base_terrain DESERT

/* one grass land of 8 percent for every player */
create_player_lands {
  terrain_type GRASS
  land_percent 8
  base_size 8
  border_fuzziness 4
  set_zone_by_team
  other_zone_avoidance_distance 14
  bottom_border 3
  top_border 3
  left_border 3
  right_border 3
}

/* a dirt 3 land of 70 percent, 3 steps high */
create_land {
  terrain_type DIRT3
  land_percent 70
  base_size 8
  border_fuzziness 4
  base_elevation 3
  other_zone_avoidance_distance 14
  bottom_border 10
  top_border 10
  left_border 10
  right_border 10
}
```

---

### 274

> **They ask:** We build a map script together, part by part. The wish: A map with dirt 3 everywhere and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: dirt 3 everywhere; one dirt land of 20 percent for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, 4 gold for each player, 3 gold in each of 3 groups, 2 groups of 4 stone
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
> From the map Mongolia:
> ```rms
> <LAND_GENERATION>
>
> base_terrain                     DIRT
>
> create_player_lands
> {
>   terrain_type                     DIRT
>   land_percent                       25
>   base_size                           9
>   border_fuzziness                   15
> }
>
> /* ****************************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: dirt 3 everywhere; one dirt land of 20 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* dirt 3 everywhere */
base_terrain DIRT3

/* one dirt land of 20 percent for each player */
create_player_lands {
  terrain_type DIRT
  land_percent 20
  base_size 14
  border_fuzziness 20
  clumping_factor 20
}
```

---

### 275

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
> Already on the map: the ground is WATER, GRASS. Lands with numbers: 23, 24, 26, 27.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: jungle of 7 percent in 10 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* jungle of 7 percent in 10 clumps on grass */
create_terrain JUNGLE {
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 7
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 276

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 2 oak trees for each player and pine forest of 8 percent in 10 clumps, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 55 percent for each player
> Heights: a few gentle hills
> Forests: pine forest of 8 percent in 10 clumps
> Ground: med water of 40 percent in 6 clumps on water, deep water of 5 percent in 6 clumps on med water, deep water of 1 percent in 20 clumps on med water, med water of 1 percent in 30 clumps on deep water, water of 1 percent in 30 clumps on med water
> Roads and fords: a way that joins all players; on it water becomes road, med water becomes road, deep water becomes road, beach becomes road
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 5 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 12 to 22 tiles from the town; 6 gold in each of 2 groups for each player, 12 to 18 tiles from the town; 4 stone in each of 2 groups for each player, 12 to 18 tiles from the town; 6 berries for each player, 8 to 18 tiles from the town
> Far resources: 5 stone in each of 4 groups, at least 30 tiles from the towns; 5 relics, each apart, at least 25 tiles from the towns
> Wild things: 2 oak trees for each player; 3 oak trees for each player; 19 dorado, more on larger maps; 1 tuna; 1 snapper; 6 marlin 2, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, GRASS2, PINE_FOREST, MED_WATER, DEEP_WATER.
>
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map SEALED_ISLANDS:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
>   replace_terrain WATER ROAD
>   replace_terrain MED_WATER ROAD
>   replace_terrain DEEP_WATER ROAD
>   replace_terrain BEACH ROAD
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
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all players; on it water becomes road, med water becomes road, deep water becomes road, beach becomes road
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all players; on it water becomes road, med water becomes road, deep water becomes road, beach becomes road */
create_connect_all_players_land {
  replace_terrain WATER ROAD
  replace_terrain MED_WATER ROAD
  replace_terrain DEEP_WATER ROAD
  replace_terrain BEACH ROAD
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost BEACH 7
  terrain_size WATER 2 1
  terrain_size MED_WATER 2 1
  terrain_size DEEP_WATER 2 1
  terrain_size BEACH 2 1
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

---

[Next page](part_v1_21.md)
