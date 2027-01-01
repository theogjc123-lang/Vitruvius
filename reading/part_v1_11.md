# The workshop: from the plan to a part of the map, page 11 of 29

### 139

> **They ask:** We build a map script together, part by part. The wish: Pine islands for 2v2, partners joined by land, salmon in the sea
>
> The plan:
> Theme: Cold green islands, a causeway for each alliance
> Players: in a circle
> Lands: water everywhere; one grass 2 land of 45 percent for every player
> Heights: 14 hills of up to 7 steps on grass 2, more on larger maps
> Forests: pine forest of 8 percent in 8 clumps on grass 2
> Ground: med water of 40 percent in 10 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins the members of each team; on it grass becomes road 2, grass 2 becomes road 2, grass 3 becomes road 2, grass snow becomes road 2, dirt snow becomes road 2, snow becomes road 2
> Town: one Town Center, one scout, the usual villagers, 5 sheep for each player
> Near resources: 3 sheep for each player, 12 to 30 tiles from the town; 7 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 12 to 22 tiles from the town; 7 berries for each player, 8 to 18 tiles from the town; 3 gold for each player, 12 to 16 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town
> Far resources: 4 relics, each apart, at least 25 tiles from the towns
> Wild things: 20 pine trees, more on larger maps; 2 pine trees for each player; 3 pine trees for each player; 15 salmon, more on larger maps; 10 snapper, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS2, MED_WATER, DEEP_WATER, PINE_FOREST, GRASS3, FOREST, DIRT3, GRASS.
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
> Now write part 7 of 10 and nothing else: what every player begins with: TOWN_CENTER, VILLAGER, SCOUT, then SHEEP near the town. The plan says: one Town Center, one scout, the usual villagers, 5 sheep for each player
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

/* the usual villagers */
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}

/* 5 sheep for each player */
create_object SHEEP {
  number_of_objects 5
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 2
  max_distance_to_players 12
}
```

---

### 140

> **They ask:** We build a map script together, part by part. The wish: I would like water everywhere and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for each player
> Heights: a few gentle hills
> Forests: pine forest of 1 percent in 3 clumps on grass 2
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 2 pine forest trees for each player, 4 to 5 tiles from the town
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
> From the map ATLANTIC:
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
> start_random
> percent_chance 50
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
> percent_chance 50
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; a grass 2 land of 60 percent; one grass land of 20 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* a grass 2 land of 60 percent */
create_land {
  terrain_type GRASS2
  land_percent 60
  base_size 10
  left_border 18
  right_border 18
  top_border 18
  bottom_border 18
  zone 1
}

/* one grass land of 20 percent for each player */
create_player_lands {
  terrain_type GRASS
  land_percent 20
  base_size 12
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
  border_fuzziness 1
  other_zone_avoidance_distance 30
}
```

---

### 141

> **They ask:** We build a map script together, part by part. The wish: I would like 1 relic and 1 dorado.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: forest of 12 percent in 100 clumps on grass 2
> Ground: water of 8 percent in 15 clumps on grass 2, med water of 40 percent in 6 clumps on water, deep water of 5 percent in 6 clumps on med water, deep water of 1 percent in 20 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 2 to 12 tiles from the town
> Near resources: 3 gold for each player, 12 to 18 tiles from the town; 4 stone for each player, 12 to 20 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 12 to 30 tiles from the town; 5 deer for each player, 10 to 22 tiles from the town; 2 boars, each apart for each player, 12 to 22 tiles from the town
> Far resources: 1 relic; 16 relics, each apart on snow
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 19 dorado, more on larger maps
>
> Already on the map: the ground is WATER, GRASS2, GRASS3, SNOW, FOREST.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: water of 8 percent in 15 clumps on grass 2, med water of 40 percent in 6 clumps on water, deep water of 5 percent in 6 clumps on med water, deep water of 1 percent in 20 clumps on med water, med water of 1 percent in 30 clumps on deep water
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* water of 8 percent in 15 clumps on grass 2 */
create_terrain WATER {
  base_terrain GRASS2
  land_percent 8
  number_of_clumps 15
  spacing_to_other_terrain_types 0
  set_avoid_player_start_areas
}

/* med water of 40 percent in 6 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 3
  land_percent 40
}

/* deep water of 5 percent in 6 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 5
  land_percent 5
}

/* deep water of 1 percent in 20 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 20
  spacing_to_other_terrain_types 1
  land_percent 1
}

/* med water of 1 percent in 30 clumps on deep water */
create_terrain MED_WATER {
  base_terrain DEEP_WATER
  number_of_clumps 30
  spacing_to_other_terrain_types 1
  land_percent 1
}
```

---

### 142

> **They ask:** We build a map script together, part by part. The wish: A map with grass 2 everywhere and 24 hills of up to 7 steps on grass 2.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass 2 everywhere; one grass 2 land of 10 percent for each player
> Heights: 24 hills of up to 7 steps on grass 2, more on larger maps; 24 hills of up to 2 steps on dirt, more on larger maps
> Forests: jungle of 12 percent in 24 clumps on grass 2, palm desert of 1 percent in 16 clumps on dirt
> Ground: grass 3 of 8 percent in 24 clumps on grass 2, desert of 8 percent in 24 clumps on dirt, shallow of 1 percent in 16 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 20 rock, more on larger maps; 3 hawks; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps
>
> Already on the map: the ground is GRASS2, DIRT.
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
> From the map SY_Hideout:
> ```rms
> <ELEVATION_GENERATION>
>
> create_elevation        4
> {
>   base_terrain                GRASS
>   number_of_clumps 		15
>   number_of_tiles 		800
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        4
> {
>   base_terrain                DIRT
>   number_of_clumps 		15
>   number_of_tiles 		800
>   set_scale_by_groups
>   set_scale_by_size
> }
>
>
> /* End of Engine. */
>
> /* End */
> ```
>
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 24 hills of up to 7 steps on grass 2, more on larger maps; 24 hills of up to 2 steps on dirt, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 24 hills of up to 7 steps on grass 2, more on larger maps */
create_elevation 7 {
  base_terrain GRASS2
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}

/* 24 hills of up to 2 steps on dirt, more on larger maps */
create_elevation 2 {
  base_terrain DIRT
  number_of_tiles 625
  number_of_clumps 24
  set_scale_by_groups
}
```

---

### 143

> **They ask:** We build a map script together, part by part. The wish: Can you make terraced rice paddies on hillsides, southeast Asian look?
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass 2 land of 1436 tiles for every player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: underbrush leaves of 3 percent in 4 clumps on grass 2, leaves of 3 percent in 4 clumps on grass 2
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 5 to 7 tiles from the town; one scout, 6 to 8 tiles from the town
> Near resources: 6 berries for each player; 7 gold for each player; 5 stone for each player; 2 boars, each apart for each player; 3 deer for each player
> Far resources: 4 gold for each player, 5 relics
> Wild things: 93 fern patch on rainforest, more on larger maps; 3 waterbuffalo for each player; 2 waterbuffalo for each player; 1 waterbuffalo for each player; 2 tigers for each player; 2 palm trees for each player
>
> Already on the map: the ground is GRASS, GRASS2, UNDERBRUSH_LEAVES, LEAVES.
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 6 berries for each player; 7 gold for each player; 5 stone for each player; 2 boars, each apart for each player; 3 deer for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 6 berries for each player */
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 3
  actor_area 11
  actor_area_radius 11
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
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 6
  avoid_forest_zone 3
  actor_area 2001
  actor_area_radius 10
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
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
  avoid_actor_area 2001
  avoid_actor_area 2002
  avoid_actor_area 2003
  actor_area 2004
  actor_area_radius 10
}

/* 2 boars, each apart for each player */
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  min_distance_to_players 14
  max_distance_to_players 18
  set_circular_placement
  min_distance_group_placement 2
  temp_min_distance_group_placement 6
}

/* 3 deer for each player */
create_object DEER {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  min_distance_to_players 26
  max_distance_to_players 30
  set_circular_placement
  min_distance_group_placement 2
  avoid_actor_area 11
  ignore_terrain_restrictions
}
```

---

### 144

> **They ask:** We build a map script together, part by part. The wish: I would like 2 wolves for each player and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 2 to 6 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
> Wild things: 2 wolves for each player; 2 wolves, each apart, more on larger maps; 2 tree i for each player; 3 tree i for each player; 28 tree i in each of 28 groups on grass, more on larger maps; 18 tree i in each of 18 groups on grass, more on larger maps
>
> Already on the map: the ground is GRASS, FOREST.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics, each apart, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 1
  number_of_groups 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 25
}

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
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}
```

---

### 145

> **They ask:** We build a map script together, part by part. The wish: The good stuff should be on one large land in the middle, with everybody around it on their own.
>
> The plan:
> Theme: A rich heartland ringed by small countries
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 14 hills of up to 7 steps on grass, more on larger maps
> Forests: pine forest of 14 percent in 11 clumps
> Ground: med water of 30 percent in 15 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 7 gold for each player, 5 stone for each player, 6 berries for each player, 2 sheep in each of 2 groups for each player, 4 deer for each player, 2 boars for each player
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 pine trees for each player, 4 to 6 tiles from the town; 20 pine trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, PINE_FOREST, MED_WATER, DEEP_WATER, GRASS3, DIRT3.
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
>   number_of_objects 5
>   number_of_groups 2
>   set_tight_grouping
>   place_on_specific_land_id 20
>   set_gaia_object_only
>   min_distance_to_players 5
>   max_distance_to_players 10
>   temp_min_distance_group_placement 6
> }
> ```
> ```rms
> create_object GOLD {
>   number_of_objects 6
>   number_of_groups 4
>   set_tight_grouping
>   place_on_specific_land_id 20
>   set_gaia_object_only
>   min_distance_to_players 5
>   max_distance_to_players 10
>   temp_min_distance_group_placement 6
> }
> ```
>
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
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

/* 5 relics, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
```

---

### 146

> **They ask:** We build a map script together, part by part. The wish: Moats, but teams share.
>
> The plan:
> Theme: As the wish says
> Players: grouped by team
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: wolves and hawks
>
> Already on the map: the ground is not yet laid.
>
> The words of `<PLAYER_SETUP>`:
> - `random_placement`
> - `grouped_by_team`
>
> Now write part 1 of 10 and nothing else: how the players are placed: `random_placement` for a circle, or `grouped_by_team`. One or two lines, no more. The plan says: grouped by team
>
> Give one ```rms block that begins with `<PLAYER_SETUP>`, with a short remark above each command that says what it is for, such as `/* the teams stand together */`. No words outside the block.

**Vitruvius:** ```rms
<PLAYER_SETUP>
/* grouped by team */
grouped_by_team
```

---

### 147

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
>   number_of_objects 5
>   number_of_groups 2
>   set_tight_grouping
>   place_on_specific_land_id 20
>   set_gaia_object_only
>   min_distance_to_players 5
>   max_distance_to_players 10
>   temp_min_distance_group_placement 6
> }
> ```
> ```rms
> create_object GOLD {
>   number_of_objects 6
>   number_of_groups 4
>   set_tight_grouping
>   place_on_specific_land_id 20
>   set_gaia_object_only
>   min_distance_to_players 5
>   max_distance_to_players 10
>   temp_min_distance_group_placement 6
> }
> ```
>
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics on land 21, at least 25 tiles from the towns; 6 gold on land 21, more with more players, at least 25 tiles from the towns; 6 stone on land 21, more with more players, at least 25 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics on land 21, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
  place_on_specific_land_id 21
}

/* 6 gold on land 21, more with more players, at least 25 tiles from the towns */
create_object GOLD {
  number_of_groups 1
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_player_number
  min_distance_group_placement 10
  min_distance_to_players 25
  place_on_specific_land_id 21
}

/* 6 stone on land 21, more with more players, at least 25 tiles from the towns */
create_object STONE {
  number_of_groups 1
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_player_number
  min_distance_to_players 25
  min_distance_group_placement 10
  place_on_specific_land_id 21
}
```

---

### 148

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
> Already on the map: the ground is GRASS, LEAVES, FOREST.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: pine forest of 4 percent in 6 clumps on grass, forest of 20 tiles in 10 clumps on leaves, pine forest of 8 percent in 100 clumps on forest
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* pine forest of 4 percent in 6 clumps on grass */
create_terrain PINE_FOREST {
  base_terrain GRASS
  spacing_to_other_terrain_types 0
  land_percent 4
  number_of_clumps 6
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* forest of 20 tiles in 10 clumps on leaves */
create_terrain FOREST {
  base_terrain LEAVES
  number_of_clumps 10
  spacing_to_other_terrain_types 2
  number_of_tiles 20
  set_avoid_player_start_areas
  set_scale_by_size
}

/* pine forest of 8 percent in 100 clumps on forest */
create_terrain PINE_FOREST {
  base_terrain FOREST
  land_percent 8
  number_of_clumps 100
}
```

---

### 149

> **They ask:** We build a map script together, part by part. The wish: India please, with jungle and predators.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 7 hills of up to 3 steps on dirt, more on larger maps; 7 hills of up to 1 steps on grass, more on larger maps
> Forests: jungle of 3 percent in 6 clumps on grass
> Ground: dirt 3 of 6 percent in 18 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: 150 relics, each apart
> Wild things: 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town; 25 shore fish, more on larger maps; 4 hawks, more on larger maps
>
> Already on the map: the ground is JUNGLE, FOREST, PINE_FOREST, DIRT3, ROAD, DIRT2, DIRT.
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
> From the map SY_Hideout:
> ```rms
> <ELEVATION_GENERATION>
>
> create_elevation        4
> {
>   base_terrain                GRASS
>   number_of_clumps 		15
>   number_of_tiles 		800
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        4
> {
>   base_terrain                DIRT
>   number_of_clumps 		15
>   number_of_tiles 		800
>   set_scale_by_groups
>   set_scale_by_size
> }
>
>
> /* End of Engine. */
>
> /* End */
> ```
>
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 7 hills of up to 3 steps on dirt, more on larger maps; 7 hills of up to 1 steps on grass, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 7 hills of up to 3 steps on dirt, more on larger maps */
create_elevation 3 {
  base_terrain DIRT
  number_of_clumps 7
  number_of_tiles 800
  set_scale_by_groups
  set_scale_by_size
}

/* 7 hills of up to 1 steps on grass, more on larger maps */
create_elevation 1 {
  base_terrain GRASS
  number_of_clumps 7
  number_of_tiles 800
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 150

> **They ask:** We build a map script together, part by part. The wish: 2 halves, water round them, five relics, plain and quick to understand
>
> The plan:
> Theme: Two halves in the water
> Players: in a circle
> Lands: water everywhere; a grass 3 land of 25 percent; another a grass 3 land of 25 percent; a water land of 3 percent
> Heights: a few gentle hills
> Forests: forest of 7 percent in 14 clumps, forest of 20 percent in 1 clump on grass 3
> Ground: med water of 8 percent in 7 clumps on water
> Roads and fords: a way that joins all players; on it water becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 5 relics, each apart, at least 25 tiles from the towns
> Wild things: 6 dorado, more on larger maps; 6 tuna, more on larger maps; 6 snapper, more on larger maps; 4 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 2 oak trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is WATER, GRASS, GRASS3, MED_WATER, FOREST.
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

/* 4 sheep for each player, 9 to 11 tiles from the town */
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

### 151

> **They ask:** We build a map script together, part by part. The wish: Desert oasis in a palm wood, only two relics, and give everyone a stable so it's all about horses
>
> The plan:
> Theme: Horsemen around a wooded oasis
> Players: in a circle
> Lands: dirt everywhere; a palm desert land of 60 percent; a water land of 5 percent; one dirt land of 30 percent for each player
> Heights: 14 hills of up to 7 steps, more on larger maps
> Forests: palm desert of 3 percent in 12 clumps on dirt
> Ground: med water of 2 percent in 3 clumps on water, deep water of 1 percent in 6 clumps on med water, grass of 4 percent in 8 clumps on dirt, desert of 5 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; one scout, 7 to 9 tiles from the town; the usual villagers; 7 sheep for each player, 2 to 12 tiles from the town
> Near resources: 2 sheep for each player, 5 deer for each player, 1 boar for each player, 2 berries for each player, 5 gold for each player, 3 stone for each player
> Far resources: 2 relics, each apart
> Wild things: 6 hawks; 6 macaw; 1 stable for each player; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps
>
> Already on the map: the ground is DIRT, PALM_DESERT, WATER.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: med water of 2 percent in 3 clumps on water, deep water of 1 percent in 6 clumps on med water, grass of 4 percent in 8 clumps on dirt, desert of 5 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* med water of 2 percent in 3 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 3
  spacing_to_other_terrain_types 1
  land_percent 2
}

/* deep water of 1 percent in 6 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 5
  land_percent 1
}

/* grass of 4 percent in 8 clumps on dirt */
create_terrain GRASS {
  base_terrain DIRT
  number_of_clumps 8
  spacing_to_other_terrain_types 1
  land_percent 4
  set_scale_by_size
}

/* desert of 5 percent in 24 clumps on dirt */
create_terrain DESERT {
  base_terrain DIRT
  number_of_clumps 24
  spacing_to_other_terrain_types 1
  land_percent 5
  set_scale_by_size
}

/* grass 3 of 2 percent in 30 clumps on dirt */
create_terrain GRASS3 {
  base_terrain DIRT
  number_of_clumps 30
  spacing_to_other_terrain_types 1
  land_percent 2
  set_scale_by_size
}
```

---

### 152

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 5 groups of 5 gold and palm desert of 12 percent in 35 clumps on dirt, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: palm desert of 12 percent in 35 clumps on dirt
> Ground: dirt 3 of 3 percent in 8 clumps on dirt, desert of 1 percent in 12 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 8 to 10 tiles from the town
> Near resources: 2 sheep for each player, 5 deer for each player, 1 boar for each player, 2 groups of 6 gold for each player, 2 groups of 4 stone for each player, 6 berries for each player
> Far resources: 5 groups of 5 gold; 4 groups of 5 stone; 5 relics, each apart
> Wild things: 2 oak trees for each player; 3 oak trees for each player; 19 dorado, more on larger maps; 1 tuna; 1 snapper; 6 marlin 2, more on larger maps
>
> Already on the map: the ground is BEACH, DIRT, WATER, PALM_DESERT, DIRT3, DESERT.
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
> create_object VILLAGER {
> 	set_place_for_every_player
> 	temp_min_distance_group_placement 1
> 	find_closest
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
> Now write part 7 of 10 and nothing else: what every player begins with: TOWN_CENTER, VILLAGER, SCOUT, then SHEEP near the town. The plan says: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 8 to 10 tiles from the town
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

/* 4 sheep for each player, 8 to 10 tiles from the town */
create_object SHEEP {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 10
}
```

---

### 153

> **They ask:** We build a map script together, part by part. The wish: A map with jungle of 15 percent in 15 clumps on grass 3 and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass 3 land of 85 percent for each player
> Heights: a few gentle hills
> Forests: jungle of 15 percent in 15 clumps on grass 3
> Ground: grass of 5 percent in 8 clumps on water
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 22 dorado, more on larger maps
>
> Already on the map: the ground is WATER, GRASS3.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: jungle of 15 percent in 15 clumps on grass 3
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* jungle of 15 percent in 15 clumps on grass 3 */
create_terrain JUNGLE {
  base_terrain GRASS3
  number_of_clumps 15
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  land_percent 15
}
```

---

[Next page](part_v1_12.md)
