# The workshop: from the plan to a part of the map, page 28 of 29

### 372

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
> Already on the map: the ground is DIRT, PALM_DESERT, WATER, MED_WATER, DEEP_WATER, GRASS, DESERT, GRASS3.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 6 hawks; 6 macaw; 1 stable for each player; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 6 hawks */
create_object HAWK {
  number_of_objects 6
}

/* 6 macaw */
create_object MACAW {
  number_of_objects 6
}

/* 1 stable for each player */
create_object STABLE {
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 14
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
```

---

### 373

> **They ask:** We build a map script together, part by part. The wish: something with 5 relics and water everywhere
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one desert land of 35 percent for each player; a grass land of 400 tiles
> Heights: a few gentle hills
> Forests: palm desert of 7 percent in 14 clumps on desert, jungle of 3 percent in 6 clumps on grass, palm desert of 1 percent in 1 clump on beach
> Ground: med water of 35 percent in 10 clumps on water, deep water of 8 percent in 6 clumps on med water, grass 2 of 1 percent in 3 clumps on beach
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 1 boar for each player, 12 to 22 tiles from the town; 8 berries for each player, 8 to 18 tiles from the town; 5 gold for each player, 12 to 16 tiles from the town; 7 stone for each player, 14 to 18 tiles from the town; 2 sheep for each player, 12 to 25 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town
> Far resources: 5 relics, each apart
> Wild things: 4 macaw; 8 dorado, more on larger maps; 8 tuna, more on larger maps; 8 snapper, more on larger maps; 3 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, DESERT, GRASS.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: palm desert of 7 percent in 14 clumps on desert, jungle of 3 percent in 6 clumps on grass, palm desert of 1 percent in 1 clump on beach
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* palm desert of 7 percent in 14 clumps on desert */
create_terrain PALM_DESERT {
  base_terrain DESERT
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

/* palm desert of 1 percent in 1 clump on beach */
create_terrain PALM_DESERT {
  base_terrain BEACH
  land_percent 1
  set_scale_by_groups
}
```

---

### 374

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

### 375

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
> Already on the map: the ground is WATER, GRASS, DESERT, PINE_FOREST. Lands with numbers: 360.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: dirt of 2 percent in 6 clumps on desert, grass 3 of 4 percent in 6 clumps on grass, dirt of 3 percent in 6 clumps on grass, med water of 70 percent in 10 clumps on water, deep water of 40 percent in 8 clumps on med water
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* dirt of 2 percent in 6 clumps on desert */
create_terrain DIRT {
  base_terrain DESERT
  number_of_clumps 6
  spacing_to_other_terrain_types 0
  land_percent 2
  set_scale_by_size
}

/* grass 3 of 4 percent in 6 clumps on grass */
create_terrain GRASS3 {
  base_terrain GRASS
  number_of_clumps 6
  spacing_to_other_terrain_types 0
  land_percent 4
  set_scale_by_groups
}

/* dirt of 3 percent in 6 clumps on grass */
create_terrain DIRT {
  base_terrain GRASS
  number_of_clumps 6
  spacing_to_other_terrain_types 0
  land_percent 3
  set_scale_by_groups
}

/* med water of 70 percent in 10 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 10
  spacing_to_other_terrain_types 2
  land_percent 70
}

/* deep water of 40 percent in 8 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 8
  spacing_to_other_terrain_types 3
  land_percent 40
}
```

---

### 376

> **They ask:** We build a map script together, part by part. The wish: One watering place, desert all round, and lots of tiny palm groves instead of big woods.
>
> The plan:
> Theme: One pool, and a hundred small groves
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 5 percent for every player; a water land of 10 percent
> Heights: 1 hill of up to 7 steps
> Forests: palm desert of 9 percent in 150 clumps on grass 3
> Ground: desert of 6 percent in 9 clumps on dirt, desert of 7 percent in 12 clumps on dirt, dirt 3 of 1 percent in 12 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player on dirt
> Near resources: 2 sheep for each player on dirt, 12 to 30 tiles from the town; 4 deer for each player on dirt, 14 to 30 tiles from the town; 1 boar for each player on dirt, 16 to 22 tiles from the town; 7 gold for each player on dirt, 12 to 16 tiles from the town; 5 stone for each player on dirt, 14 to 18 tiles from the town; 6 berries for each player on dirt, 10 to 12 tiles from the town
> Far resources: 4 gold for each player on dirt, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns; 2 relics, each apart, at least 25 tiles from the towns
> Wild things: 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 2 wolves for each player on dirt
>
> Already on the map: the ground is DIRT, WATER, GRASS3.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: palm desert of 9 percent in 150 clumps on grass 3
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* palm desert of 9 percent in 150 clumps on grass 3 */
create_terrain PALM_DESERT {
  base_terrain GRASS3
  land_percent 9
  number_of_clumps 150
  set_scale_by_groups
}
```

---

### 377

> **They ask:** We build a map script together, part by part. The wish: something with forest everywhere and 3 macaw
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: forest everywhere; one grass land of 34 percent for every player
> Heights: a few gentle hills
> Forests: forest of 14 percent in 21 clumps on grass
> Ground: grass of 7 percent in 9 clumps on forest, dirt of 8 percent in 12 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 5 relics, 4 gold for each player
> Wild things: 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is FOREST, GRASS, DIRT.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, 4 gold for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}

/* 4 gold for each player */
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

### 378

> **They ask:** We build a map script together, part by part. The wish: I want Black Forest but with thin rivers snaking all over the map, and it should have several different biomes chosen at random. Full script please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout
> Near resources: berries, gold, stone, boars and deer
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 22 to 26 tiles from the town; 4 gold for each player, 30 to 35 tiles from the town; 4 stone for each player, 23 to 26 tiles from the town
> Wild things: wolves and hawks
>
> Already on the map: the ground is WATER, MED_WATER, DEEP_WATER.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 22 to 26 tiles from the town; 4 gold for each player, 30 to 35 tiles from the town; 4 stone for each player, 23 to 26 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics, at least 25 tiles from the towns */
create_object RELIC {
  max_distance_to_other_zones 2
  avoid_forest_zone 1
  min_distance_to_players 25
  set_circular_placement
  min_distance_group_placement 1
  number_of_objects 5
  temp_min_distance_group_placement 38
}

/* 4 gold for each player, 22 to 26 tiles from the town */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 22
  max_distance_to_players 26
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
}

/* 4 gold for each player, 30 to 35 tiles from the town */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 30
  max_distance_to_players 35
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
}

/* 4 stone for each player, 23 to 26 tiles from the town */
create_object STONE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 23
  max_distance_to_players 26
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
}
```

---

### 379

> **They ask:** We build a map script together, part by part. The wish: Something calm: grass, pine woods, lakes you can wade through, wolves near the towns.
>
> The plan:
> Theme: Grass and pine between fordable waters
> Players: in a circle
> Lands: forest everywhere; one grass land of 50 percent for each player
> Heights: a few gentle hills
> Forests: forest of 8 percent in 9 clumps
> Ground: med water of 1 percent in 30 clumps on water, deep water of 25 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water, grass 3 of 6 percent in 8 clumps
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 8 gold for each player, 5 stone for each player, 6 berries for each player, 2 sheep in each of 2 groups for each player, 4 deer for each player, 2 boars for each player
> Far resources: 5 gold for each player, 3 gold in each of 3 groups, 2 groups of 4 stone, 5 relics
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 oak trees for each player, 4 to 6 tiles from the town; 20 oak trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps
>
> Already on the map: the ground is FOREST, GRASS.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: forest of 8 percent in 9 clumps
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* forest of 8 percent in 9 clumps */
create_terrain FOREST {
  spacing_to_other_terrain_types 4
  land_percent 8
  number_of_clumps 9
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 380

> **They ask:** We build a map script together, part by part. The wish: A map with med water everywhere and 8 hills of up to 7 steps.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: med water everywhere; one water land of 30 percent for every player
> Heights: 8 hills of up to 7 steps, more on larger maps
> Forests: pine forest of 11 percent in 14 clumps on grass 2, forest of 7 percent in 10 clumps on grass 2
> Ground: dirt 3 of 3 percent in 6 clumps on grass 2, grass of 3 percent in 6 clumps on grass 2, deep water of 5 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center on grass 3, the usual villagers on grass 3
> Near resources: berries, gold, stone, boars and deer
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 1 transport ship for each player on water; 2 wolves in each of 4 groups on grass 2, more on larger maps; 3 hawks; 3 macaw; 1 dorado, more on larger maps; 1 tuna, more on larger maps
>
> Already on the map: the ground is MED_WATER, WATER, SHALLOW, GRASS2, GRASS3, PINE_FOREST, FOREST.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: dirt 3 of 3 percent in 6 clumps on grass 2, grass of 3 percent in 6 clumps on grass 2, deep water of 5 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* dirt 3 of 3 percent in 6 clumps on grass 2 */
create_terrain DIRT3 {
  base_terrain GRASS2
  number_of_clumps 6
  land_percent 3
  spacing_to_other_terrain_types 0
  set_scale_by_groups
}

/* grass of 3 percent in 6 clumps on grass 2 */
create_terrain GRASS {
  base_terrain GRASS2
  number_of_clumps 6
  land_percent 3
  spacing_to_other_terrain_types 0
  set_scale_by_groups
}

/* deep water of 5 percent in 8 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 8
  spacing_to_other_terrain_types 3
  land_percent 5
}

/* deep water of 1 percent in 30 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 30
  spacing_to_other_terrain_types 1
  land_percent 1
}
```

---

### 381

> **They ask:** We build a map script together, part by part. The wish: Mild climate, colourful ground, big patches of different soil, palms and fish. Everybody can reach everybody.
>
> The plan:
> Theme: A patchwork of soils under the palms
> Players: in a circle
> Lands: grass everywhere; one underbrush land of 1200 tiles for every player
> Heights: a few gentle hills
> Forests: jungle of 7 percent in 14 clumps on grass, junglegrass of 8 percent in 30 clumps on grass
> Ground: dirt 2 of 8 percent in 30 clumps on grass, leaves of 8 percent in 30 clumps on grass, underbrush of 8 percent in 30 clumps on grass, dirt mud of 8 percent in 30 clumps on grass
> Roads and fords: a way that joins all players; on it drygrass becomes leaves
> Town: one Town Center; the usual villagers, 5 to 7 tiles from the town; one scout, 6 to 8 tiles from the town
> Near resources: 6 berries for each player, 9 to 13 tiles from the town; 6 gold in each of 2 groups for each player, 10 to 16 tiles from the town; 5 stone for each player, 10 to 16 tiles from the town; 4 turkeys for each player, at least 6 tiles from the towns; 2 javelinas, each apart for each player on mangroveshallow, at least 14 tiles from the towns; 2 groups of 2 turkeys for each player on grass, at least 25 tiles from the towns
> Far resources: 4 gold for each player on grass, 4 stone for each player on grass, 5 relics on grass
> Wild things: 2 palm trees for each player; 3 palm trees for each player; 2 groups of 4 dorado for each player on water; 15 palm trees on grass, more on larger maps; 15 rain trees on grass, more on larger maps; 10 mangrove trees on mangroveshallow, more on larger maps
>
> Already on the map: the ground is GRASS, UNDERBRUSH.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: jungle of 7 percent in 14 clumps on grass, junglegrass of 8 percent in 30 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* jungle of 7 percent in 14 clumps on grass */
create_terrain JUNGLE {
  base_terrain GRASS
  land_percent 7
  number_of_clumps 14
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}

/* junglegrass of 8 percent in 30 clumps on grass */
create_terrain DLC_JUNGLEGRASS {
  base_terrain GRASS
  land_percent 8
  number_of_clumps 30
  terrain_mask 1
}
```

---

### 382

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
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map WSVG_Arena:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
>   replace_terrain WATER         	SHALLOW
>   replace_terrain MED_WATER         SHALLOW
>   replace_terrain DEEP_WATER        SHALLOW
>   replace_terrain FOREST            GRASS
>   replace_terrain PINE_FOREST       GRASS
>   replace_terrain BAMBOO            GRASS
>   terrain_cost    WATER         7
>   terrain_cost    MED_WATER     9
>   terrain_cost    DEEP_WATER    15
>   terrain_cost    FOREST        7
>   terrain_cost    BAMBOO        7
>   terrain_cost    PALM_DESERT   7
>   terrain_cost    PINE_FOREST   7
>   terrain_cost    SHALLOW       3
>   terrain_cost    DESERT        1
>   terrain_cost    DIRT2         2
>   terrain_cost    DIRT3         3
>   terrain_cost    GRASS         2
>   terrain_cost    GRASS2        2
>   terrain_cost    GRASS3        2
>   terrain_cost    BEACH         7
>   terrain_size    WATER         3       1
>   terrain_size    MED_WATER     3       1
>   terrain_size    DEEP_WATER    3       1
>   terrain_size    GRASS2        0       0
>   terrain_size    GRASS3        0       0
>   terrain_size    GRASS         0       0
>   terrain_size    FOREST        6       1
>   terrain_size    BAMBOO        6       1
>   terrain_size    PINE_FOREST   6       1
>   terrain_size    PALM_DESERT   0       0
>   terrain_size    DESERT        0       0
>   terrain_size    DIRT2         0       0
>   terrain_size    DIRT3         0       0
> }
> ```
> From the map ZN@RingNomad:
> ```rms
> <CONNECTION_GENERATION>
>
> create_connect_all_players_land {
> 	replace_terrain GRASS SHALLOW
> 	replace_terrain BEACH SHALLOW
> 	replace_terrain FOREST SHALLOW
>
> 	terrain_cost GRASS 2
> 	terrain_cost FOREST 2
> 	terrain_cost DLC_WATER5 2
> 	terrain_cost WATER 2
> 	terrain_cost MED_WATER 2
> 	terrain_cost DEEP_WATER 2
> 	terrain_cost DLC_WATER4 2
> 	terrain_cost SHALLOW 1
> 	terrain_cost BEACH 15
> 	terrain_cost GRASS2 15
>
> 	terrain_size GRASS 2 0
> 	terrain_size FOREST 2 0
> 	terrain_size SHALLOW 2 0
> }
>
> /* =================================================================================================== */
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, forest becomes grass, pine forest becomes grass, bamboo becomes grass
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, forest becomes grass, pine forest becomes grass, bamboo becomes grass */
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  replace_terrain FOREST GRASS
  replace_terrain PINE_FOREST GRASS
  replace_terrain BAMBOO GRASS
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost FOREST 7
  terrain_cost BAMBOO 7
  terrain_cost PALM_DESERT 7
  terrain_cost PINE_FOREST 7
  terrain_cost SHALLOW 3
  terrain_cost DESERT 1
  terrain_cost DIRT2 2
  terrain_cost DIRT3 3
  terrain_cost GRASS 2
  terrain_cost GRASS2 2
  terrain_cost GRASS3 2
  terrain_cost BEACH 7
  terrain_size WATER 3 1
  terrain_size MED_WATER 3 1
  terrain_size DEEP_WATER 3 1
  terrain_size GRASS2 0 0
  terrain_size GRASS3 0 0
  terrain_size GRASS 0 0
  terrain_size FOREST 6 1
  terrain_size BAMBOO 6 1
  terrain_size PINE_FOREST 6 1
  terrain_size PALM_DESERT 0 0
  terrain_size DESERT 0 0
  terrain_size DIRT2 0 0
  terrain_size DIRT3 0 0
}
```

---

### 383

> **They ask:** We build a map script together, part by part. The wish: battle royale forest nothing DE. short one
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass land of 100 tiles for every player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins players and the other lands; on it forest becomes snow forest
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: 60 siege onager for each player
>
> Already on the map: the ground is GRASS, SNOW_FOREST, FOREST, LEAVES. Lands with numbers: 1.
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
> create_object WOLF {
> 	number_of_objects 1
> 	set_scaling_to_player_number
> 	set_gaia_object_only
> 	min_distance_group_placement 1
> 	temp_min_distance_group_placement 12
> 	avoid_forest_zone 2
> 	min_distance_to_players 30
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
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 60 siege onager for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 60 siege onager for each player */
create_object SIEGE_ONAGER {
  number_of_objects 60
  set_place_for_every_player
  find_closest
}
```

---

### 384

> **They ask:** We build a map script together, part by part. The wish: Grass and bamboo, water in the way but shallow enough to cross, small rich islands.
>
> The plan:
> Theme: Bamboo country cut by shallow seas
> Players: in a circle
> Lands: grass everywhere; one grass land of 25 percent for each player; a water land of 10 percent; another a water land of 10 percent; a water land of 22 percent
> Heights: 14 hills of up to 7 steps on grass, more on larger maps
> Forests: pine forest of 7 percent in 7 clumps
> Ground: med water of 30 percent in 15 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 25 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins the members of each team; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 4 gold for each player, 5 relics
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 pine trees for each player, 4 to 6 tiles from the town; 20 pine trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map CROP_CIRCLES:
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS3
> create_player_lands
> {
> 	terrain_type GRASS3
> 	land_percent 15
> 	base_size 9
> }
> create_land
> {
> 	terrain_type BAMBOO
> 	land_percent 100
> 	top_border 25
> 	bottom_border 25
> 	right_border 25
> 	left_border 25
> }
> ```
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
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass everywhere; one grass land of 25 percent for each player; a water land of 10 percent; another a water land of 10 percent; a water land of 22 percent
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass everywhere */
base_terrain GRASS

/* one grass land of 25 percent for each player */
create_player_lands {
  terrain_type GRASS
  land_percent 25
  right_border 0
  left_border 0
  top_border 0
  bottom_border 0
  base_size 12
  border_fuzziness 15
  clumping_factor 15
}

/* a water land of 10 percent */
create_land {
  terrain_type WATER
  land_percent 10
  right_border 55
  top_border 55
  base_size 5
  border_fuzziness 15
  clumping_factor 3
}

/* another a water land of 10 percent */
create_land {
  terrain_type WATER
  land_percent 10
  left_border 55
  bottom_border 55
  base_size 5
  border_fuzziness 15
  clumping_factor 3
}

/* a water land of 22 percent */
create_land {
  terrain_type WATER
  land_percent 22
  right_border 20
  left_border 20
  top_border 20
  bottom_border 20
  base_size 10
  border_fuzziness 15
  clumping_factor 5
}
```

---

### 385

> **They ask:** We build a map script together, part by part. The wish: Make me a map with palm desert of 10 percent in 24 clumps on dirt and 30 hills of up to 7 steps, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 30 hills of up to 7 steps, more on larger maps
> Forests: palm desert of 10 percent in 24 clumps on dirt
> Ground: leaves of 4 percent in 16 clumps on grass 2
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 turkeys for each player
> Near resources: 2 groups of 2 turkeys for each player on grass 2, 14 to 20 tiles from the town; 6 berries for each player, 9 to 11 tiles from the town; 5 berries for each player on grass 2, 10 to 20 tiles from the town; 4 deer for each player on grass 2, 10 to 20 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 10 jungle trees on grass 2, more on larger maps; 10 jungle trees on grass, more on larger maps; 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town
>
> Already on the map: the ground is GRASS2, GRASS, JUNGLE, DIRT, LEAVES, PALM_DESERT.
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
> 	number_of_objects 20
> 	set_scaling_to_map_size
> 	set_gaia_object_only
> 	temp_min_distance_group_placement 0
> 	terrain_to_place_on GRASS2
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 10 jungle trees on grass 2, more on larger maps; 10 jungle trees on grass, more on larger maps; 2 jungle trees for each player, 4 to 5 tiles from the town; 3 jungle trees for each player, 6 to 8 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 10 jungle trees on grass 2, more on larger maps */
create_object JUNGLETREE {
  number_of_objects 10
  set_scaling_to_map_size
  min_distance_group_placement 3
  terrain_to_place_on GRASS2
}

/* 10 jungle trees on grass, more on larger maps */
create_object JUNGLETREE {
  number_of_objects 10
  set_scaling_to_map_size
  min_distance_group_placement 3
  terrain_to_place_on GRASS
}

/* 2 jungle trees for each player, 4 to 5 tiles from the town */
create_object JUNGLETREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

/* 3 jungle trees for each player, 6 to 8 tiles from the town */
create_object JUNGLETREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}
```

---

### 386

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
> Already on the map: the ground is DESERT, WATER, DEEP_WATER, DIRT.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: palm desert of 10 percent in 10 clumps on desert, forest of 1 percent in 3 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* palm desert of 10 percent in 10 clumps on desert */
create_terrain PALM_DESERT {
  base_terrain DESERT
  spacing_to_other_terrain_types 5
  land_percent 10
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

[Next page](part_v1_29.md)
