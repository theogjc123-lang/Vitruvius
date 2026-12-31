# The workshop: a part that breaks the plan, and the mended part, page 1 of 4

### 1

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
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 7
> }
> ```
> ```rms
> create_object VILLAGER_HUNTER_F  {
> 	set_place_for_every_player
> 	terrain_to_place_on SNOW
> 	max_distance_to_players 0
> 	second_object OUTPOST
> }
> ```
>
> Now write part 7 of 10 and nothing else: what every player begins with: TOWN_CENTER, VILLAGER, SCOUT, then SHEEP near the town. The plan says: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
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


```

> **They ask:** Our checker read this and found:
> - this part must have `create_object SHEEP`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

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

/* 4 sheep for each player, 9 to 11 tiles from the town */
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
}
```

---

### 2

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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 15 hills of up to 7 steps on grass 2, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 15 hills of up to 7 steps on grass 2, more on larger maps */
create_elevation 7 {
  base_terrain GRASS2
  number_of_clumps 5
  number_of_tiles 8000
  set_scale_by_groups
  set_scale_by_size
}
```

> **They ask:** Our checker read this and found:
> - the plan has 15 hills, but `number_of_clumps` here gives 5: write the numbers of the plan
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 15 hills of up to 7 steps on grass 2, more on larger maps */
create_elevation 7 {
  base_terrain GRASS2
  number_of_clumps 15
  number_of_tiles 8000
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 3

> **They ask:** We build a map script together, part by part. The wish: something with 5 relics and palm desert of 9 percent in 12 clumps on dirt
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: palm desert of 9 percent in 12 clumps on dirt, forest of 1 percent in 3 clumps on grass
> Ground: med water of 35 percent in 10 clumps on water, med water of 40 percent in 3 clumps on water, deep water of 5 percent in 6 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins all lands; on it med water becomes water, water becomes beach
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town
> Near resources: 7 gold for each player, 9 to 16 tiles from the town; 6 stone for each player, 9 to 16 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town; 4 deer for each player, 14 to 25 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 6 macaw; 2 palm trees for each player; 3 palm trees for each player; 5 dorado, more on larger maps; 5 tuna, more on larger maps; 5 snapper, more on larger maps
>
> Already on the map: the ground is WATER, MED_WATER, DIRT, DEEP_WATER, PALM_DESERT, GRASS, FOREST, DESERT, GRASS3.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
>   number_of_objects 4
>   set_loose_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 14
>   max_distance_to_players 24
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 7 gold for each player, 9 to 16 tiles from the town; 6 stone for each player, 9 to 16 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town; 4 deer for each player, 14 to 25 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 7 gold for each player, 9 to 16 tiles from the town */
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 16
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

/* 6 stone for each player, 9 to 16 tiles from the town */
create_object STONE {
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 16
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}



/* 2 boars for each player, 16 to 22 tiles from the town */
create_object BOAR {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 22
}

/* 4 deer for each player, 14 to 25 tiles from the town */
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 25
  max_distance_to_other_zones 7
}
```

> **They ask:** Our checker read this and found:
> - this part must have `create_object FORAGE`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 7 gold for each player, 9 to 16 tiles from the town */
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 16
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

/* 6 stone for each player, 9 to 16 tiles from the town */
create_object STONE {
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 16
  min_distance_group_placement 7
  max_distance_to_other_zones 7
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
  max_distance_to_other_zones 7
}

/* 2 boars for each player, 16 to 22 tiles from the town */
create_object BOAR {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 22
}

/* 4 deer for each player, 14 to 25 tiles from the town */
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 25
  max_distance_to_other_zones 7
}
```

---

### 4

> **They ask:** We build a map script together, part by part. The wish: An island in the middle of a big lake, wolves living on it, and everyone else round the shore
>
> The plan:
> Theme: An island of wolves in a wide lake
> Players: in a circle
> Lands: grass everywhere; a water land of 85 percent; a grass 2 land of 5 percent; one grass land of 50 percent for each player
> Heights: 14 hills of up to 5 steps on grass, more on larger maps; 14 hills of up to 7 steps on grass 2, more on larger maps
> Forests: pine forest of 10 percent in 10 clumps on grass, forest of 4 percent in 20 clumps on grass
> Ground: med water of 40 percent in 3 clumps on water, deep water of 25 percent in 6 clumps on med water, med water of 1 percent in 5 clumps on deep water, grass 3 of 2 percent in 24 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 6 berries for each player, 2 sheep in each of 2 groups for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 1 macaw; 4 wolves in each of 2 groups on grass 2; 19 dorado, more on larger maps; 19 tuna, more on larger maps; 19 snapper, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS, WATER, GRASS2, MED_WATER, DEEP_WATER, PINE_FOREST, FOREST, GRASS3.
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
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 7
> }
> ```
> ```rms
> create_object VILLAGER_HUNTER_F  {
> 	set_place_for_every_player
> 	terrain_to_place_on SNOW
> 	max_distance_to_players 0
> 	second_object OUTPOST
> }
> ```
>
> Now write part 7 of 10 and nothing else: what every player begins with: TOWN_CENTER, VILLAGER, SCOUT, then SHEEP near the town. The plan says: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the Town Center */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>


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
  min_distance_group_placement 5
}
```

> **They ask:** Our checker read this and found:
> - this part must have `create_object TOWN_CENTER`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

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
  min_distance_group_placement 5
}
```

---

### 5

> **They ask:** We build a map script together, part by part. The wish: Two big land masses in the water with a ford between them, please, and not many relics.
>
> The plan:
> Theme: Two countries and the shallows between
> Players: in a circle
> Lands: water everywhere; one grass land of 90 percent for each player; a grass 3 land of 25 percent; another a grass 3 land of 25 percent; a water land of 3 percent
> Heights: a few gentle hills
> Forests: forest of 7 percent in 14 clumps, forest of 20 percent in 1 clump on grass 3
> Ground: med water of 8 percent in 7 clumps on water
> Roads and fords: a way that joins all players; on it water becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 2 relics, each apart, at least 25 tiles from the towns
> Wild things: 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 2 oak trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is WATER, GRASS, GRASS3, MED_WATER, FOREST.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> create_object DEER {
>   number_of_objects 4
>   set_loose_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 14
>   max_distance_to_players 24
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
> 	number_of_objects 2
> 	number_of_groups 2
> 	set_scaling_to_map_size
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_group_placement 4
> 	max_distance_to_other_zones 2
> 	place_on_specific_land_id 1
> 	temp_min_distance_group_placement 8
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 sheep for each player */
create_object SHEEP {
  number_of_objects 1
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
  min_distance_to_players 16
  max_distance_to_players 22
}

/* 7 gold for each player */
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

> **They ask:** Our checker read this and found:
> - the plan gives every player 2 sheep, but SHEEP here gives 1: write `number_of_objects 2`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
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
  min_distance_to_players 16
  max_distance_to_players 22
}

/* 7 gold for each player */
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

### 6

> **They ask:** We build a map script together, part by part. The wish: The good stuff should be on one large land in the middle, with everybody around it on their own.
>
> The plan:
> Theme: A rich heartland ringed by small countries
> Players: in a circle
> Lands: water everywhere; one grass land of 20 percent for every player; a grass land of 40 percent as land 10
> Heights: a few gentle hills
> Forests: pine forest of 8 percent in 10 clumps
> Ground: med water of 20 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 25 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 7 gold for each player, 5 stone for each player, 6 berries for each player, 2 groups of 2 sheep for each player, 4 deer for each player, 2 boars for each player
> Far resources: 5 gold on land 10, more on larger maps; 3 gold in each of 2 groups on land 10, more on larger maps; 4 stone on land 10, more on larger maps; 3 gold on land 11; 5 relics
> Wild things: 3 pine trees for each player, 4 to 6 tiles from the town; 20 pine trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps; 16 marlin 1, each apart on deep water, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, PINE_FOREST, MED_WATER, DEEP_WATER, GRASS3, DIRT3. Lands with numbers: 10, 11.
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
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 7
> }
> ```
> ```rms
> create_object VILLAGER_HUNTER_F  {
> 	set_place_for_every_player
> 	terrain_to_place_on SNOW
> 	max_distance_to_players 0
> 	second_object OUTPOST
> }
> ```
>
> Now write part 7 of 10 and nothing else: what every player begins with: TOWN_CENTER, VILLAGER, SCOUT, then SHEEP near the town. The plan says: one Town Center, the usual villagers, one scout, 4 sheep for each player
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

/* one scout */
create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}


```

> **They ask:** Our checker read this and found:
> - this part must have `create_object SHEEP`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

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

/* one scout */
create_object SCOUT {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}

/* 4 sheep for each player */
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

### 7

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
> Already on the map: the ground is MED_WATER, GRASS, GRASS2, FOREST, GRASS3, DIRT, DIRT3.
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
> From the map ZN@Docklands:
> ```rms
> <ELEVATION_GENERATION>
> /* required for land base elevation to work */
>
>
> /* =================================================================================================== */
> ```
>
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 14 hills of up to 7 steps, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 14 hills of up to 7 steps, more on larger maps */
create_elevation 7 {
  base_terrain MED_WATER
  number_of_clumps 4
  number_of_tiles 1200
  set_scale_by_groups
  set_scale_by_size
}
```

> **They ask:** Our checker read this and found:
> - the plan has 14 hills, but `number_of_clumps` here gives 4: write the numbers of the plan
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 14 hills of up to 7 steps, more on larger maps */
create_elevation 7 {
  base_terrain MED_WATER
  number_of_clumps 14
  number_of_tiles 1200
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 8

> **They ask:** We build a map script together, part by part. The wish: A map with 5 relics on grass and 2 oak trees for each player.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: forest everywhere; a grass land of 60 percent
> Heights: a few gentle hills
> Forests: forest of 2 percent in 7 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, forest becomes grass, pine forest becomes grass, bamboo becomes grass
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
> Near resources: 2 sheep in each of 2 groups for each player, 14 to 25 tiles from the town; 4 deer for each player, 18 to 23 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 8 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
> Far resources: 5 relics on grass, at least 25 tiles from the towns; 5 gold for each player, 23 to 32 tiles from the town
> Wild things: 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town
>
> Already on the map: the ground is FOREST, GRASS, GRASS3.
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
> Now write part 7 of 10 and nothing else: what every player begins with: TOWN_CENTER, VILLAGER, SCOUT, then SHEEP near the town. The plan says: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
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



/* 4 sheep for each player, 9 to 10 tiles from the town */
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 10
}
```

> **They ask:** Our checker read this and found:
> - this part must have `create_object SCOUT`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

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

/* 4 sheep for each player, 9 to 10 tiles from the town */
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 10
}
```

---

### 9

> **They ask:** We build a map script together, part by part. The wish: A map with pine forest of 5 percent in 8 clumps on grass 2 and 13 dorado.
>
> The plan:
> Theme: As the wish says
> Players: grouped by team
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: pine forest of 5 percent in 8 clumps on grass 2, forest of 4 percent in 10 clumps on grass
> Ground: leaves of 8 percent in 25 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 4 relics, each apart; 4 gold for each player
> Wild things: 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 2 oak trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is GRASS, GRASS2, PINE_FOREST, FOREST, LEAVES.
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
> ```rms
> create_object FORAGE {
> 	number_of_objects 6
> 	group_placement_radius 3
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 9
> 	max_distance_to_players 13
> 	set_circular_placement
> 	min_distance_group_placement 4
> 	avoid_forest_zone 3
> }
> ```
>
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 sheep for each player */
create_object SHEEP {
  number_of_objects 1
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

/* 7 gold for each player */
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

> **They ask:** Our checker read this and found:
> - the plan gives every player 2 sheep, but SHEEP here gives 1: write `number_of_objects 2`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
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

/* 7 gold for each player */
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

### 10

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
> Already on the map: the ground is GRASS, DIRT3, DIRT, FOREST, PINE_FOREST, GRASS2, DIRT2.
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 80 hills of up to 7 steps, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 80 hills of up to 7 steps, more on larger maps */
create_elevation 7 {
  base_terrain DIRT3
  number_of_clumps 26
  number_of_tiles 64000
  set_scale_by_groups
  set_scale_by_size
}
```

> **They ask:** Our checker read this and found:
> - the plan has 80 hills, but `number_of_clumps` here gives 26: write the numbers of the plan
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 80 hills of up to 7 steps, more on larger maps */
create_elevation 7 {
  base_terrain DIRT3
  number_of_clumps 80
  number_of_tiles 64000
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 11

> **They ask:** We build a map script together, part by part. The wish: I'd like a really polished forest map, DE only. Doesn't matter how long the script is.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: leaves everywhere; one grass 2 land of 641 tiles for every player
> Heights: a few gentle hills
> Forests: junglegrass of 10 percent in 30 clumps on leaves
> Ground: underbrush of 1 percent in 1 clump on leaves, leaves of 10 percent in 30 clumps on grass, underbrush of 10 percent in 30 clumps on leaves
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 5 to 7 tiles from the town; one scout, 6 to 8 tiles from the town; 4 sheep for each player, 8 to 9 tiles from the town
> Near resources: 6 berries for each player, 7 gold for each player, 4 gold in each of 2 groups for each player, 5 stone for each player, 4 stone for each player, 2 groups of 2 sheep for each player
> Far resources: 5 relics
> Wild things: 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 2 wolves for each player, 30 to 33 tiles from the town; 6 hawks, more on larger maps
>
> Already on the map: the ground is LEAVES, GRASS2, UNDERBRUSH, FOREST, GRASS, PINE_FOREST, MED_WATER.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics */
create_object RELIC {
  max_distance_to_other_zones 2
  avoid_forest_zone 1
  min_distance_to_players 25
  set_circular_placement
  min_distance_group_placement 1
  number_of_objects 1
  temp_min_distance_group_placement 38
}
```

> **They ask:** Our checker read this and found:
> - the plan has 5 relics, but here are 1
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics */
create_object RELIC {
  max_distance_to_other_zones 2
  avoid_forest_zone 1
  min_distance_to_players 25
  set_circular_placement
  min_distance_group_placement 1
  number_of_objects 5
  temp_min_distance_group_placement 38
}
```

---

### 12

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
> Already on the map: the ground is WATER, SNOW, MED_WATER, DEEP_WATER, ICE, SNOW_FOREST, GRASS_SNOW, GRASS. Lands with numbers: 20, 23, 24.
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 14 hills of up to 7 steps, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 14 hills of up to 7 steps, more on larger maps */
create_elevation 7 {
  number_of_clumps 4
  number_of_tiles 1200
  set_scale_by_groups
  set_scale_by_size
}
```

> **They ask:** Our checker read this and found:
> - the plan has 14 hills, but `number_of_clumps` here gives 4: write the numbers of the plan
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 14 hills of up to 7 steps, more on larger maps */
create_elevation 7 {
  number_of_clumps 14
  number_of_tiles 1200
  set_scale_by_groups
  set_scale_by_size
}
```

---

[Next page](mending_v3_02.md)
