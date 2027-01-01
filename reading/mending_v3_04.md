# The workshop: a part that breaks the plan, and the mended part, page 4 of 5

### 34

> **They ask:** We build a map script together, part by part. The wish: I would like forest of 10 percent in 14 clumps on grass and 2 oak trees for each player.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass 2 land of 23 percent for every player
> Heights: a few gentle hills
> Forests: forest of 10 percent in 14 clumps on grass
> Ground: med water of 70 percent in 10 clumps on water, deep water of 40 percent in 8 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 6 berries for each player, 1 boar for each player, another 1 boar for each player, 4 stone for each player, 7 gold for each player, 2 groups of 2 sheep for each player
> Far resources: 5 relics
> Wild things: 2 oak trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 12 oak trees on grass 2, more on larger maps, at least 8 tiles from the towns; 18 pine trees, more on larger maps, at least 8 tiles from the towns
>
> Already on the map: the ground is GRASS, DESERT, GRASS2, WATER, FOREST, MED_WATER, DEEP_WATER.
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

/* 4 sheep for each player, 10 to 12 tiles from the town */
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  max_distance_to_other_zones 7
}
```

---

### 35

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 100 hills of up to 2 steps and 3 palm trees for each player, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 100 hills of up to 2 steps
> Forests: palm desert of 11 percent in 14 clumps on grass
> Ground: water of 2 percent in 80 clumps on desert
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
> Near resources: 7 gold in each of 2 groups for each player on grass, 13 to 16 tiles from the town; 2 groups of 5 stone for each player on grass, 14 to 18 tiles from the town; 2 groups of 2 sheep for each player on grass, 14 to 24 tiles from the town; 1 boar for each player, 15 to 19 tiles from the town; another 1 boar for each player, 15 to 19 tiles from the town
> Far resources: 3 gold in each of 2 groups on grass, more on larger maps, at least 45 tiles from the towns; 3 stone on grass, more on larger maps, at least 45 tiles from the towns; 8 relics on desert, at least 25 tiles from the towns
> Wild things: 3 palm trees for each player, 4 to 5 tiles from the town; 2 palm trees for each player, 6 to 8 tiles from the town
>
> Already on the map: the ground is DESERT, GRASS, WATER, PALM_DESERT.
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
> Now write part 7 of 10 and nothing else: what every player begins with: TOWN_CENTER, VILLAGER, SCOUT, then SHEEP near the town. The plan says: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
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

### 36

> **They ask:** We build a map script together, part by part. The wish: A map with 10 relics on dirt 3 and 4 hawks.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: pine forest of 10 percent in 100 clumps on dirt 3, forest of 6 percent in 350 clumps on grass 3
> Ground: shallow of 5 percent in 100 clumps on water
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 5 sheep for each player, 6 to 8 tiles from the town
> Near resources: 3 stone for each player; 1 gold mine for each player on grass 3; 5 sheep, each apart for each player; 7 berries for each player; 4 deer for each player; 1 boar for each player
> Far resources: 10 relics on dirt 3, at least 10 tiles from the towns
> Wild things: 4 hawks; 27 grave on leaves, more on larger maps; 3 oak trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is WATER, DIRT3, GRASS3, SHALLOW, LEAVES, PINE_FOREST, FOREST.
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 3 stone for each player; 1 gold mine for each player on grass 3; 5 sheep, each apart for each player; 7 berries for each player; 4 deer for each player; 1 boar for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 3 stone for each player */
create_object STONE {
  number_of_objects 1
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

/* 5 sheep, each apart for each player */
create_object SHEEP {
  number_of_objects 1
  number_of_groups 5
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 18
}

/* 7 berries for each player */
create_object FORAGE {
  number_of_objects 7
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}

/* 4 deer for each player */
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 9
  max_distance_to_players 11
}

/* 1 boar for each player */
create_object BOAR {
  number_of_objects 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 13
}
```

> **They ask:** Our checker read this and found:
> - the plan gives every player 3 stone, but STONE here gives 1: write `number_of_objects 3`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 3 stone for each player */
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

/* 5 sheep, each apart for each player */
create_object SHEEP {
  number_of_objects 1
  number_of_groups 5
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 18
}

/* 7 berries for each player */
create_object FORAGE {
  number_of_objects 7
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}

/* 4 deer for each player */
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 9
  max_distance_to_players 11
}

/* 1 boar for each player */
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

### 37

> **They ask:** We build a map script together, part by part. The wish: I want the wild to be dangerous. Lots of wolves, but otherwise a normal map with some water.
>
> The plan:
> Theme: A green land overrun by wolves
> Players: in a circle
> Lands: water everywhere; a grass 2 land of 10 percent as land 4; one grass 2 land of 50 percent for each player
> Heights: 14 hills of up to 7 steps on grass 2, more on larger maps
> Forests: pine forest of 7 percent in 10 clumps on grass 2
> Ground: med water of 40 percent in 3 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 5 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, the usual villagers, 4 sheep for each player
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 sheep in each of 5 groups for each player, 14 to 30 tiles from the town; 4 groups of 4 sheep for each player, at least 19 tiles from the towns
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 3 wolves for each player; 2 pine trees for each player; 3 pine trees for each player; 6 hawks, more on larger maps; 4 groups of 2 wolves, more on larger maps; 30 pine trees, more on larger maps
>
> Already on the map: the ground is WATER, GRASS2, MED_WATER, DEEP_WATER, PINE_FOREST, GRASS3, FOREST, DIRT3, GRASS. Lands with numbers: 4.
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 14 hills of up to 7 steps on grass 2, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 14 hills of up to 7 steps on grass 2, more on larger maps */
create_elevation 7 {
  base_terrain GRASS2
  number_of_clumps 4
  number_of_tiles 2000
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
/* 14 hills of up to 7 steps on grass 2, more on larger maps */
create_elevation 7 {
  base_terrain GRASS2
  number_of_clumps 14
  number_of_tiles 2000
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 38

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

### 39

> **They ask:** We build a map script together, part by part. The wish: Jungle so thick you have to chop your way out. Everyone gets a clearing.
>
> The plan:
> Theme: Clearings in an unbroken jungle
> Players: in a circle
> Lands: jungle everywhere; one grass land of 50 percent for every player
> Heights: 10 hills of up to 4 steps, more on larger maps; 7 hills of up to 7 steps, more on larger maps
> Forests: jungle of 20 percent in 24 clumps on grass
> Ground: grass of 7 percent in 9 clumps on jungle, leaves of 3 percent in 26 clumps on grass, leaves of 1 percent in 40 clumps on grass, grass 3 of 2 percent in 24 clumps on grass, water of 1 percent in 4 clumps on grass
> Roads and fords: a way that joins all players; on it water becomes shallow, deep water becomes shallow, jungle becomes grass, snow forest becomes snow, forest becomes grass
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 3 javelinas for each player, 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 100 jungle trees, at least 6 tiles from the towns; 3 shore fish, more on larger maps; 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town
>
> Already on the map: the ground is JUNGLE, GRASS, LEAVES, GRASS3, WATER, MED_WATER.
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 10 hills of up to 4 steps, more on larger maps; 7 hills of up to 7 steps, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 10 hills of up to 4 steps, more on larger maps */
create_elevation 4 {
  base_terrain GRASS
  number_of_clumps 3
  number_of_tiles 700
  set_scale_by_groups
}

/* 7 hills of up to 7 steps, more on larger maps */
create_elevation 7 {
  base_terrain JUNGLE
  number_of_clumps 7
  number_of_tiles 4300
  set_scale_by_groups
}
```

> **They ask:** Our checker read this and found:
> - the plan has 10 and 7 hills, but `number_of_clumps` here gives 3 and 7: write the numbers of the plan
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 10 hills of up to 4 steps, more on larger maps */
create_elevation 4 {
  base_terrain GRASS
  number_of_clumps 10
  number_of_tiles 700
  set_scale_by_groups
}

/* 7 hills of up to 7 steps, more on larger maps */
create_elevation 7 {
  base_terrain JUNGLE
  number_of_clumps 7
  number_of_tiles 4300
  set_scale_by_groups
}
```

---

### 40

> **They ask:** We build a map script together, part by part. The wish: Can you do deep jungle with jaguars, and trees and plants everywhere?
>
> The plan:
> Theme: A crowded jungle where jaguars hunt
> Players: in a circle
> Lands: water everywhere; one grass 3 land of 95 percent for every player
> Heights: 10 hills of up to 4 steps, more on larger maps; 7 hills of up to 7 steps, more on larger maps
> Forests: jungle of 30 percent in 30 clumps on grass 3, jungle of 1 percent in 20 clumps on grass 3
> Ground: grass 3 of 7 percent in 19 clumps on jungle, grass 3 of 3 percent in 10 clumps on water, leaves of 3 percent in 26 clumps on grass 3, leaves of 1 percent in 40 clumps on grass 3, grass of 2 percent in 24 clumps on grass 3
> Roads and fords: a way that joins all players; on it forest becomes grass 3, jungle becomes grass 3
> Town: one Town Center; one scout, 7 to 9 tiles from the town; the usual villagers; 5 sheep for each player, 2 to 12 tiles from the town
> Near resources: 3 sheep for each player, 12 to 30 tiles from the town; 5 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 12 to 22 tiles from the town; 4 berries for each player, 8 to 18 tiles from the town; 3 gold for each player, 12 to 16 tiles from the town; 1 stone mine for each player, 14 to 18 tiles from the town
> Far resources: 5 relics, each apart, at least 25 tiles from the towns
> Wild things: 3 groups of 2 jaguars, more on larger maps; 2 palm trees for each player; 3 palm trees for each player; 100 palm trees; 200 plants; 12 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS3, JUNGLE, LEAVES, GRASS, MED_WATER.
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 10 hills of up to 4 steps, more on larger maps; 7 hills of up to 7 steps, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 10 hills of up to 4 steps, more on larger maps */
create_elevation 4 {
  base_terrain GRASS3
  number_of_clumps 3
  number_of_tiles 2000
  set_scale_by_groups
}

/* 7 hills of up to 7 steps, more on larger maps */
create_elevation 7 {
  base_terrain JUNGLE
  number_of_clumps 7
  number_of_tiles 4300
  set_scale_by_groups
}
```

> **They ask:** Our checker read this and found:
> - the plan has 10 and 7 hills, but `number_of_clumps` here gives 3 and 7: write the numbers of the plan
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 10 hills of up to 4 steps, more on larger maps */
create_elevation 4 {
  base_terrain GRASS3
  number_of_clumps 10
  number_of_tiles 2000
  set_scale_by_groups
}

/* 7 hills of up to 7 steps, more on larger maps */
create_elevation 7 {
  base_terrain JUNGLE
  number_of_clumps 7
  number_of_tiles 4300
  set_scale_by_groups
}
```

---

### 41

> **They ask:** We build a map script together, part by part. The wish: something with jungle of 15 percent in 32 clumps on grass 2 and 3 hawks
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 24 hills of up to 3 steps on grass 2, more on larger maps
> Forests: jungle of 15 percent in 32 clumps on grass 2
> Ground: grass 3 of 10 percent in 24 clumps on grass 2
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 3 hawks; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS2, JUNGLE, GRASS3.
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
> Now write part 7 of 10 and nothing else: what every player begins with: TOWN_CENTER, VILLAGER, SCOUT, then SHEEP near the town. The plan says: one Town Center, the usual villagers, one scout, 4 sheep for each player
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

/* one scout */
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}

/* 4 sheep for each player */
create_object SHEEP {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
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

/* one scout */
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}

/* 4 sheep for each player */
create_object SHEEP {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
}
```

---

### 42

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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 50 hills of up to 4 steps on grass, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 50 hills of up to 4 steps on grass, more on larger maps */
create_elevation 4 {
  base_terrain GRASS
  number_of_clumps 16
  number_of_tiles 750
  set_scale_by_groups
}
```

> **They ask:** Our checker read this and found:
> - the plan has 50 hills, but `number_of_clumps` here gives 16: write the numbers of the plan
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 50 hills of up to 4 steps on grass, more on larger maps */
create_elevation 4 {
  base_terrain GRASS
  number_of_clumps 50
  number_of_tiles 750
  set_scale_by_groups
}
```

---

### 43

> **They ask:** We build a map script together, part by part. The wish: I would like 24 hills of up to 2 steps on grass and jungle of 13 percent in 24 clumps on grass.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass land of 10 percent for each player
> Heights: 24 hills of up to 2 steps on grass, more on larger maps
> Forests: jungle of 13 percent in 24 clumps on grass, jungle of 2 percent in 12 clumps on shallow, jungle of 2 percent in 12 clumps on water
> Ground: water of 6 percent in 14 clumps on shallow, med water of 4 percent in 12 clumps on shallow, grass 3 of 10 percent in 24 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 turkeys for each player
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 12 to 16 tiles from the town; 2 groups of 2 turkeys for each player, 14 to 30 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town; 4 deer for each player, 18 to 24 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 2 jaguars, more with more players; 2 jungle trees for each player; 3 jungle trees for each player; 40 snapper, more on larger maps; 20 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS, SHALLOW, JUNGLE, WATER, MED_WATER, GRASS3.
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
  number_of_objects 2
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
  max_distance_to_other_zones 3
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
  max_distance_to_other_zones 3
}

/* 4 deer for each player, 18 to 24 tiles from the town */
create_object DEER {
  number_of_objects 4
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 18
  max_distance_to_players 24
  max_distance_to_other_zones 3
}
```

> **They ask:** Our checker read this and found:
> - the plan gives every player 7 gold, but GOLD here gives 2: write `number_of_objects 7`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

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
  max_distance_to_other_zones 3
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
  max_distance_to_other_zones 3
}

/* 4 deer for each player, 18 to 24 tiles from the town */
create_object DEER {
  number_of_objects 4
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 18
  max_distance_to_players 24
  max_distance_to_other_zones 3
}
```

---

### 44

> **They ask:** We build a map script together, part by part. The wish: Allies start together on small dry islands and there's a big green jungle land to settle.
>
> The plan:
> Theme: Allies on dry islets, a green land before them
> Players: grouped by team
> Lands: water everywhere; one dirt land of 15 percent for each player; a grass 2 land of 46 percent
> Heights: a few gentle hills
> Forests: jungle of 12 percent in 20 clumps on grass 2, palm desert of 3 percent in 12 clumps on dirt
> Ground: med water of 40 percent in 6 clumps on water, deep water of 5 percent in 6 clumps on med water, deep water of 1 percent in 20 clumps on med water, med water of 1 percent in 30 clumps on deep water, water of 1 percent in 30 clumps on med water
> Roads and fords: a way that joins the members of each team; on it water becomes dirt, med water becomes dirt, deep water becomes dirt, beach becomes dirt
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 4 stone for each player, 10 to 18 tiles from the town; 5 gold for each player, 10 to 18 tiles from the town; 2 sheep for each player, 13 to 19 tiles from the town; 3 deer in each of 2 groups for each player, 12 to 20 tiles from the town; 4 deer for each player, at least 40 tiles from the towns
> Far resources: 5 relics
> Wild things: 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 12 jungle trees on grass 2, more on larger maps, at least 8 tiles from the towns; 18 palm trees, more on larger maps, at least 8 tiles from the towns; 4 hawks, more on larger maps; 190 snapper, more on larger maps
>
> Already on the map: the ground is WATER, DIRT, GRASS2, JUNGLE, PALM_DESERT, MED_WATER, DEEP_WATER.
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

[Next page](mending_v3_05.md)
