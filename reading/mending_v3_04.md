# The workshop: a part that breaks the plan, and the mended part, page 4 of 4

### 37

> **They ask:** We build a map script together, part by part. The wish: A map with 5 hills of up to 5 steps on dirt and 1 barracks for each player.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one dirt land of 85 percent for each player
> Heights: 5 hills of up to 5 steps on dirt, more on larger maps; 10 hills of up to 3 steps on dirt, more on larger maps
> Forests: palm desert of 9 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on grass
> Ground: med water of 40 percent in 10 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout
> Near resources: 6 berries for each player, 7 gold for each player, 5 stone for each player, 2 boars for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 1 barracks for each player; 3 palm trees for each player; 30 palm trees, more on larger maps; 2 wolves for each player; 6 hawks, more on larger maps; 5 dorado, more on larger maps
>
> Already on the map: the ground is WATER, DIRT, MED_WATER, DEEP_WATER, PALM_DESERT, DESERT, FOREST, DIRT3, GRASS3.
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 6 berries for each player, 7 gold for each player, 5 stone for each player, 2 boars for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 6 berries for each player */
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 3
}

/* 7 gold for each player */
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 15
  min_distance_group_placement 7
}



/* 2 boars for each player */
create_object BOAR {
  number_of_objects 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 30
  max_distance_to_players 35
  min_distance_group_placement 3
}
```

> **They ask:** Our checker read this and found:
> - this part must have `create_object STONE`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 6 berries for each player */
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 3
}

/* 7 gold for each player */
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 15
  min_distance_group_placement 7
}

/* 5 stone for each player */
create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 15
  min_distance_group_placement 7
}

/* 2 boars for each player */
create_object BOAR {
  number_of_objects 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 30
  max_distance_to_players 35
  min_distance_group_placement 3
}
```

---

### 38

> **They ask:** We build a map script together, part by part. The wish: something with pine forest of 2 percent in 6 clumps on grass 2 and 7 dorado
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass 2 land of 10 percent for each player; a water land of 20 percent; another a water land of 20 percent
> Heights: a few gentle hills
> Forests: pine forest of 2 percent in 6 clumps on grass 2, forest of 10 percent in 27 clumps on grass
> Ground: med water of 2 percent in 10 clumps on water
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, beach becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns; 5 relics, each apart, at least 25 tiles from the towns
> Wild things: 7 dorado, more on larger maps; 7 tuna, more on larger maps; 7 snapper, more on larger maps; 4 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 2 pine trees for each player
>
> Already on the map: the ground is GRASS, GRASS2, WATER, PINE_FOREST, FOREST, MED_WATER.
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
  max_distance_to_other_zones 7
}
```

> **They ask:** Our checker read this and found:
> - this part must have `create_object STONE`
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
  max_distance_to_other_zones 7
}
```

---

### 39

> **They ask:** We build a map script together, part by part. The wish: I would like water everywhere and snow forest of 9 percent in 10 clumps on snow.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one snow land of 65 percent for every player
> Heights: a few gentle hills
> Forests: snow forest of 9 percent in 10 clumps on snow
> Ground: med water of 40 percent in 10 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 6 berries for each player, 7 gold for each player, 5 stone for each player, 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 5 relics, each apart, at least 25 tiles from the towns
> Wild things: 2 wolves for each player; 2 wolves, each apart, more on larger maps; 4 hawks; 30 snowpine trees, more on larger maps; 15 salmon, more on larger maps; 10 snapper, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map WiC Contest Map Pack v1.0:
> ```rms
> <LAND_GENERATION>
>
> base_terrain SNOW_FOREST
>
> create_player_lands
> {
>      terrain_type SNOW
>      land_percent 75
>      base_size 10
>      border_fuzziness 100
>      clumping_factor 15
>      set_zone_by_team
> right_border 10
> bottom_border 10
> left_border 10
> top_border 10
>      other_zone_avoidance_distance 32
> }
>
> /* **************************************** */
> ```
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
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one snow land of 65 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain GRASS

/* one snow land of 65 percent for every player */
create_player_lands {
  terrain_type SNOW
  land_percent 65
  base_size 8
  left_border 6
  top_border 8
  bottom_border 6
  border_fuzziness 15
  zone 1
  other_zone_avoidance_distance 7
  clumping_factor 15
}
```

> **They ask:** Our checker read this and found:
> - the plan speaks of islands, so the ground under everything must be the sea: `base_terrain WATER`
>
> Write the whole answer again with these faults mended. Do not mention the checker or the first attempt.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one snow land of 65 percent for every player */
create_player_lands {
  terrain_type SNOW
  land_percent 65
  base_size 8
  left_border 6
  top_border 8
  bottom_border 6
  border_fuzziness 15
  zone 1
  other_zone_avoidance_distance 7
  clumping_factor 15
}
```

---

### 40

> **They ask:** We build a map script together, part by part. The wish: Can we each hide in the middle of a wood, with leaves on the ground?
>
> The plan:
> Theme: Hidden towns inside one great wood
> Players: in a circle
> Lands: grass everywhere; one leaves land of 16 percent for every player; a forest land of 90 percent
> Heights: 15 hills of up to 4 steps on grass, more on larger maps
> Forests: pine forest of 4 percent in 6 clumps on grass, forest of 20 tiles in 10 clumps on leaves, pine forest of 8 percent in 100 clumps on forest
> Ground: grass 3 of 6 percent in 8 clumps on grass, dirt 3 of 5 percent in 24 clumps on leaves, grass of 2 percent in 30 clumps on leaves
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, another 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player
> Far resources: 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 6 relics, each apart, at least 25 tiles from the towns
> Wild things: 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 2 oak trees for each player
>
> Already on the map: the ground is GRASS, LEAVES, FOREST, PINE_FOREST, GRASS3, DIRT3.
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
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
}
```

> **They ask:** Our checker read this and found:
> - this part must have `create_object VILLAGER`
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
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
}
```

---

### 41

> **They ask:** We build a map script together, part by part. The wish: Hot, flat-ish desert. Palms. Gold far from home.
>
> The plan:
> Theme: A burning plain with its gold far away
> Players: in a circle
> Lands: desert everywhere; one desert land of 10 percent for each player
> Heights: 15 hills of up to 4 steps on desert, more on larger maps
> Forests: palm desert of 10 percent in 10 clumps on desert, forest of 1 percent in 3 clumps on dirt
> Ground: dirt of 10 percent in 16 clumps on desert
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 27 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 palm forest trees for each player, 4 to 5 tiles from the town; 3 palm forest trees for each player, 6 to 8 tiles from the town; 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 50 palm trees, more on larger maps, at least 8 tiles from the towns; 8 shore fish, more on larger maps
>
> Already on the map: the ground is DESERT, WATER, DEEP_WATER, DIRT, PALM_DESERT, FOREST.
>
> The words of `<ELEVATION_GENERATION>`:
> - `create_elevation` may hold: base_terrain TYPE; number_of_clumps N; set_scale_by_size; set_scale_by_groups; spacing N; enable_balanced_elevation
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 15 hills of up to 4 steps on desert, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 15 hills of up to 4 steps on desert, more on larger maps */
create_elevation 4 {
  base_terrain DESERT
  number_of_clumps 5
  number_of_tiles 800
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
/* 15 hills of up to 4 steps on desert, more on larger maps */
create_elevation 4 {
  base_terrain DESERT
  number_of_clumps 15
  number_of_tiles 800
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 42

> **They ask:** We build a map script together, part by part. The wish: Make me a map with forest of 5 percent in 12 clumps on dirt 3 and 2 wolves, please.
>
> The plan:
> Theme: As the wish says
> Players: grouped by team
> Lands: desert everywhere; a dirt 3 land of 70 percent, 3 steps high
> Heights: 15 hills of up to 5 steps on dirt 3, more on larger maps; 5 hills of up to 7 steps on dirt 3, more on larger maps
> Forests: forest of 5 percent in 12 clumps on dirt 3, pine forest of 1 percent in 14 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 14 to 25 tiles from the town; 4 deer for each player, 11 to 14 tiles from the town; 1 boar for each player, 11 to 16 tiles from the town
> Far resources: 5 relics on dirt 3
> Wild things: 2 wolves, each apart on dirt 3, more on larger maps; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town
>
> Already on the map: the ground is DESERT, GRASS, DIRT3, SHALLOW, FOREST, PINE_FOREST.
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
> create_object SCOUT {
> 	set_place_for_every_player
> 	min_distance_to_players 6
> 	max_distance_to_players 8
> 	set_circular_placement
> 	min_distance_group_placement 1
> 	terrain_to_place_on DIRT2
> }
> ```
> ```rms
> create_object SCYTHIAN_SCOUT {
> 	set_place_for_every_player
> 	max_distance_to_players 1
> }
> ```
> ```rms
> create_object SHEEP {
> 	number_of_objects 4
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 7
> 	max_distance_to_players 8
> 	set_circular_placement
> 	avoid_forest_zone 2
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
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 10
}
```

---

[Back to the list](README.md)
