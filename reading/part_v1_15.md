# The workshop: from the plan to a part of the map, page 15 of 28

### 188

> **They ask:** We build a map script together, part by part. The wish: Everyone starts at an oasis and there is nothing but desert between us.
>
> The plan:
> Theme: An oasis for each town, and sand between them
> Players: in a circle
> Lands: desert everywhere; one dirt 2 land of 22 percent for every player; a dirt 3 land of 3 percent; a dirt 3 land of 2 percent; another a dirt 3 land of 2 percent
> Heights: 15 hills of up to 7 steps on desert, more on larger maps
> Forests: palm desert of 4 percent in 2 clumps on desert
> Ground: water of 2 percent in 12 clumps on palm desert, dirt of 12 percent in 4 clumps on desert, dirt of 5 percent in 16 clumps on desert, beach of 3 percent in 15 clumps on desert, quicksand of 3 percent in 15 clumps on desert
> Roads and fords: a way that joins all players; on it jungle becomes leaves
> Town: one Town Center; the usual villagers, 5 to 7 tiles from the town; one scout on dirt 2, 6 to 8 tiles from the town
> Near resources: 5 stone for each player; 4 sheep for each player; 2 groups of 2 goats for each player on dirt 2; 4 gazelles for each player on dirt 2; 2 boars, each apart for each player on dirt 2
> Far resources: 4 gold for each player; 5 relics; 4 gold on desert, more on larger maps; 4 stone on desert, more on larger maps
> Wild things: 2 groups of 6 orangebush for each player, at least 7 tiles from the towns; 2 wolves for each player, 30 to 40 tiles from the town; 2 palm trees for each player, 4 to 6 tiles from the town; 6 vulture, more on larger maps; 2 wolves in each of 6 groups, more on larger maps, at least 40 tiles from the towns; 7 fish, more on larger maps
>
> Already on the map: the ground is DESERT, DIRT2, DIRT3, GRASS2, JUNGLE, WATER, GRASS, PALM_DESERT, DIRT, BEACH, MED_WATER, DEEP_WATER.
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
>
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player; 5 relics; 4 gold on desert, more on larger maps; 4 stone on desert, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 4 gold for each player */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 35
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 6
  avoid_forest_zone 4
}

/* 5 relics */
create_object RELIC {
  max_distance_to_other_zones 2
  avoid_forest_zone 2
  min_distance_to_players 30
  set_circular_placement
  min_distance_group_placement 1
  number_of_objects 5
  temp_min_distance_group_placement 38
}

/* 4 gold on desert, more on larger maps */
create_object GOLD {
  number_of_groups 1
  terrain_to_place_on DESERT
  number_of_objects 4
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  set_circular_placement
  min_distance_group_placement 7
  set_scaling_to_map_size
}

/* 4 stone on desert, more on larger maps */
create_object STONE {
  number_of_groups 1
  terrain_to_place_on DESERT
  number_of_objects 4
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  set_circular_placement
  min_distance_group_placement 7
  set_scaling_to_map_size
}
```

---

### 189

> **They ask:** We build a map script together, part by part. The wish: Grass islands in the deep ocean, joined by roads, almost no fish.
>
> The plan:
> Theme: Lonely islands in an empty ocean
> Players: in a circle
> Lands: deep water everywhere; one grass land of 56 percent for each player
> Heights: a few gentle hills
> Forests: pine forest of 8 percent in 14 clumps on grass
> Ground: med water of 35 percent in 10 clumps on water, deep water of 8 percent in 6 clumps on med water, deep water of 1 percent in 20 clumps on med water
> Roads and fords: a way that joins all lands; on it water becomes road, med water becomes road, deep water becomes road, beach becomes road
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 2 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
> Wild things: 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 1 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 2 pine trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is DEEP_WATER, GRASS.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: pine forest of 8 percent in 14 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* pine forest of 8 percent in 14 clumps on grass */
create_terrain PINE_FOREST {
  base_terrain GRASS
  land_percent 8
  number_of_clumps 14
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 190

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
> create_object RELIC {
> 	place_on_specific_land_id 1
> 	find_closest
> }
> ```
> ```rms
> create_object STONE {
> 	number_of_groups	6
> 	number_of_objects 3
> 	set_loose_grouping
> 	set_gaia_object_only
> 	terrain_to_place_on LEAVES
> 	set_scaling_to_map_size
> 	min_distance_group_placement 4
> 	temp_min_distance_group_placement 10
> }
> ```
> ```rms
> create_object GOLD {
> 	number_of_groups 9
> 	number_of_objects 3
> 	set_loose_grouping
> 	set_gaia_object_only
> 	terrain_to_place_on LEAVES
> 	set_scaling_to_map_size
> 	min_distance_group_placement 4
> 	temp_min_distance_group_placement 8
> }
> ```
>
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 8 relics on leaves, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 8 relics on leaves, more on larger maps */
create_object RELIC {
  number_of_objects 8
  set_gaia_object_only
  terrain_to_place_on LEAVES
  set_scaling_to_map_size
  min_distance_group_placement 3
  temp_min_distance_group_placement 15
}
```

---

### 191

> **They ask:** We build a map script together, part by part. The wish: Early spring: grass with snow still lying on it, and a barracks for everybody at the start.
>
> The plan:
> Theme: Snow lingering on the grass, soldiers already housed
> Players: in a circle
> Lands: grass 2 everywhere; one grass land of 85 percent for every player
> Heights: 5 hills of up to 5 steps, more on larger maps; 10 hills of up to 3 steps, more on larger maps
> Forests: snow forest of 9 percent in 10 clumps on grass, pine forest of 1 percent in 3 clumps on grass
> Ground: snow of 12 percent in 20 clumps on grass, grass snow of 2 percent in 24 clumps on grass, dirt snow of 2 percent in 30 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 11 to 15 tiles from the town; 5 stone for each player, 11 to 15 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
> Wild things: 1 barracks for each player; 3 snowpine trees for each player; 30 snowpine trees, more on larger maps; 2 wolves for each player; 6 hawks, more on larger maps; 2 dorado, more on larger maps
>
> Already on the map: the ground is GRASS2, GRASS.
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
> create_terrain FOREST {
> 	base_terrain GRASS2
> 	land_percent 7
> 	number_of_clumps 25
> 	set_scale_by_groups
> 	set_avoid_player_start_areas 20
> }
> ```
>
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: snow forest of 9 percent in 10 clumps on grass, pine forest of 1 percent in 3 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* snow forest of 9 percent in 10 clumps on grass */
create_terrain SNOW_FOREST {
  base_terrain GRASS
  spacing_to_other_terrain_types 1
  land_percent 9
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* pine forest of 1 percent in 3 clumps on grass */
create_terrain PINE_FOREST {
  base_terrain GRASS
  spacing_to_other_terrain_types 1
  land_percent 1
  number_of_clumps 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 192

> **They ask:** We build a map script together, part by part. The wish: arabia but snow
>
> The plan:
> Theme: Open snowfields among forty hills
> Players: in a circle
> Lands: snow everywhere; one ice land of 1781 tiles for every player
> Heights: 39 hills of up to 7 steps, more on larger maps; 8 hills of up to 2 steps, more on larger maps
> Forests: snow forest of 7 percent in 9 clumps on snow
> Ground: underbrush snow of 15 percent in 12 clumps on snow, leaves of 10 percent in 12 clumps on snow, icyshore of 10 percent in 20 clumps on snow
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 7 to 9 tiles from the town
> Near resources: 6 berries for each player, at least 10 tiles from the towns; 4 sheep for each player, at least 7 tiles from the towns; 2 sheep in each of 2 groups for each player, at least 14 tiles from the towns; 4 deer for each player, at least 14 tiles from the towns; 2 boars, each apart for each player, at least 16 tiles from the towns
> Far resources: 5 relics, at least 25 tiles from the towns; 3 groups of 3 gold, at least 40 tiles from the towns; 3 stone in each of 3 groups, at least 40 tiles from the towns
> Wild things: 1 wolf for each player, 37 to 40 tiles from the town; 2 snow pine trees for each player, 4 to 5 tiles from the town; 3 snow pine trees for each player, 6 to 8 tiles from the town; 2 snowleopard, each apart, more on larger maps, at least 40 tiles from the towns; 30 snow pine trees, more on larger maps, at least 8 tiles from the towns; 4 hawks, more on larger maps
>
> Already on the map: the ground is SNOW, ICE, SNOW_FOREST.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: underbrush snow of 15 percent in 12 clumps on snow, leaves of 10 percent in 12 clumps on snow, icyshore of 10 percent in 20 clumps on snow
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* underbrush snow of 15 percent in 12 clumps on snow */
create_terrain UNDERBRUSH_SNOW {
  base_terrain SNOW
  land_percent 15
  number_of_clumps 12
  set_scale_by_groups
  terrain_mask 1
}

/* leaves of 10 percent in 12 clumps on snow */
create_terrain LEAVES {
  base_terrain SNOW
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  terrain_mask 1
}

/* icyshore of 10 percent in 20 clumps on snow */
create_terrain ICYSHORE {
  base_terrain SNOW
  land_percent 10
  number_of_clumps 20
  set_scale_by_groups
  terrain_mask 1
}
```

---

### 193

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
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map ZN@Frontier:
> ```rms
> <CONNECTION_GENERATION>
>
> create_connect_all_lands
> {
>   replace_terrain WATER SHALLOW
>   terrain_cost WATER 7
>   terrain_size WATER 3 1
>
>   replace_terrain MED_WATER SHALLOW
>   terrain_cost MED_WATER 11
>   terrain_size MED_WATER 2 0
>
>   replace_terrain DEEP_WATER SHALLOW
>   terrain_cost DEEP_WATER 15
>   terrain_size DEEP_WATER 1 0
> }
>
>
> /* =================================================================================================== */
> ```
> From the map SYNC_Golden_Hill:
> ```rms
> <CONNECTION_GENERATION>
>
> create_connect_all_lands
> {
> replace_terrain WATER SHALLOW
> replace_terrain MED_WATER SHALLOW
> replace_terrain DEEP_WATER SHALLOW
> terrain_cost WATER 4
> terrain_cost MED_WATER 4
> terrain_cost DEEP_WATER 4
> terrain_size WATER 1 0
> terrain_size MED_WATER 1 0
> terrain_size DEEP_WATER 1 0
> }
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow */
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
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
  terrain_size FOREST 0 0
  terrain_size BAMBOO 0 0
  terrain_size PINE_FOREST 0 0
  terrain_size PALM_DESERT 0 0
  terrain_size DESERT 0 0
  terrain_size DIRT2 0 0
  terrain_size DIRT3 0 0
}
```

---

### 194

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
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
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
>
> Now write part 7 of 10 and nothing else: what every player begins with: TOWN_CENTER, VILLAGER, SCOUT, then SHEEP near the town. The plan says: one Town Center; the usual villagers, 5 to 6 tiles from the town; one scout, 5 to 6 tiles from the town; 3 sheep for each player, 7 to 8 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the Town Center */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* one Town Center */
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
  actor_area 1040
  actor_area_radius 40
}

/* the usual villagers, 5 to 6 tiles from the town */
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 6
  set_circular_placement
}

/* one scout, 5 to 6 tiles from the town */
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 6
  set_circular_placement
}

/* 3 sheep for each player, 7 to 8 tiles from the town */
create_object SHEEP {
  number_of_objects 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 8
  set_circular_placement
  actor_area 6
  actor_area_radius 1
}
```

---

### 195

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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 40 snowpine trees, more on larger maps; 4 dorado, more on larger maps; 3 snapper, more on larger maps; 5 shore fish, more on larger maps; 2 wolves for each player; 2 wolves, each apart, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 40 snowpine trees, more on larger maps */
create_object SNOWPINETREE {
  number_of_objects 40
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
}

/* 4 dorado, more on larger maps */
create_object DORADO {
  number_of_objects 4
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
}

/* 3 snapper, more on larger maps */
create_object SNAPPER {
  number_of_objects 3
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
}

/* 5 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 5
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}

/* 2 wolves for each player */
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players 30
  max_distance_to_players 40
}

/* 2 wolves, each apart, more on larger maps */
create_object WOLF {
  number_of_groups 2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players 40
  max_distance_to_players 120
}
```

---

### 196

> **They ask:** We build a map script together, part by part. The wish: A great frozen lake, snow towns around it, wolves in the dark.
>
> The plan:
> Theme: The frozen lake and the towns around it
> Players: in a circle
> Lands: snow everywhere; a ice land of 80 percent; one snow land of 30 percent for each player
> Heights: 14 hills of up to 7 steps, more on larger maps
> Forests: snow forest of 10 percent in 12 clumps on snow
> Ground: grass snow of 11 percent in 12 clumps on snow, dirt snow of 4 percent in 24 clumps on snow, grass 2 of 2 percent in 30 clumps on grass snow, med water of 1 percent in 0 clumps on ice
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep in each of 2 groups for each player, 12 to 30 tiles from the town; 2 groups of 3 sheep for each player, at least 35 tiles from the towns; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
> Far resources: 4 gold for each player, 3 gold in each of 3 groups, 2 groups of 4 stone, 5 relics
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 2 snowpine trees for each player, 4 to 5 tiles from the town; 3 snowpine trees for each player, 6 to 8 tiles from the town; 30 snowpine trees, more on larger maps, at least 8 tiles from the towns; 5 shore fish, more on larger maps
>
> Already on the map: the ground is SNOW, ICE, SNOW_FOREST.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: grass snow of 11 percent in 12 clumps on snow, dirt snow of 4 percent in 24 clumps on snow, grass 2 of 2 percent in 30 clumps on grass snow, med water of 1 percent in 0 clumps on ice
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* grass snow of 11 percent in 12 clumps on snow */
create_terrain GRASS_SNOW {
  base_terrain SNOW
  number_of_clumps 12
  spacing_to_other_terrain_types 1
  land_percent 11
  set_scale_by_size
}

/* dirt snow of 4 percent in 24 clumps on snow */
create_terrain DIRT_SNOW {
  base_terrain SNOW
  number_of_clumps 24
  spacing_to_other_terrain_types 1
  land_percent 4
  set_scale_by_size
}

/* grass 2 of 2 percent in 30 clumps on grass snow */
create_terrain GRASS2 {
  base_terrain GRASS_SNOW
  number_of_clumps 30
  spacing_to_other_terrain_types 1
  land_percent 2
  set_scale_by_size
}

/* med water of 1 percent in 0 clumps on ice */
create_terrain MED_WATER {
  base_terrain ICE
  number_of_clumps 0
  land_percent 1
  set_scale_by_size
}
```

---

### 197

> **They ask:** We build a map script together, part by part. The wish: I would like 19 dorado and 15 hills of up to 6 steps.
>
> The plan:
> Theme: As the wish says
> Players: grouped by team
> Lands: desert everywhere; one dirt land of 25 percent for every player
> Heights: 15 hills of up to 6 steps, more on larger maps
> Forests: woods in clumps, away from the towns
> Ground: dirt of 5 percent in 16 clumps on desert, dirt 3 of 25 percent in 16 clumps on desert
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 7 relics, each apart on shallow; 4 gold for each player
> Wild things: 19 dorado, more on larger maps; 19 tuna, more on larger maps; 19 snapper, more on larger maps; 7 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 2 palm trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is DESERT, DIRT, DIRT3, FOREST, PALM_DESERT.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object RELIC {
> 	number_of_objects 1
> 	min_distance_group_placement 1
> 	temp_min_distance_group_placement 20
> 	terrain_to_place_on SHALLOW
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 7 relics, each apart on shallow; 4 gold for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 7 relics, each apart on shallow */
create_object RELIC {
  number_of_objects 1
  number_of_groups 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 20
  terrain_to_place_on SHALLOW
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

### 198

> **They ask:** We build a map script together, part by part. The wish: I would like 19 dorado and snow forest of 7 percent in 13 clumps on snow.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: snow forest of 7 percent in 13 clumps on snow, pine forest of 7 percent in 13 clumps on snow
> Ground: dirt snow of 5 percent in 34 clumps on snow
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 2 to 4 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: 10 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
> Wild things: 19 dorado, more on larger maps; 19 tuna, more on larger maps; 19 snapper, more on larger maps; 7 marlin 1, more on larger maps; 25 shore fish, more on larger maps; 2 pine trees for each player
>
> Already on the map: the ground is SNOW, DIRT_SNOW, SNOW_FOREST, PINE_FOREST, GRASS_SNOW.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 2 to 4 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 sheep for each player, 12 to 30 tiles from the town */
create_object SHEEP {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 30
}

/* 4 deer for each player, 14 to 30 tiles from the town */
create_object DEER {
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}

/* 1 boar for each player, 2 to 4 tiles from the town */
create_object BOAR {
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 2
  max_distance_to_players 4
}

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

/* 5 stone for each player, 14 to 18 tiles from the town */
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

/* 6 berries for each player, 10 to 12 tiles from the town */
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

### 199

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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 3 pine trees for each player, 4 to 6 tiles from the town; 20 pine trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps; 16 marlin 1, each apart on deep water, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 3 pine trees for each player, 4 to 6 tiles from the town */
create_object PINETREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  min_distance_group_placement 4
}

/* 20 pine trees on grass, more on larger maps, at least 10 tiles from the towns */
create_object PINETREE {
  terrain_to_place_on GRASS
  number_of_objects 20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 10
}

/* 6 hawks, more on larger maps */
create_object HAWK {
  number_of_objects 6
  set_scaling_to_map_size
}

/* 25 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}

/* 16 snapper, each apart on med water, more on larger maps */
create_object SNAPPER {
  terrain_to_place_on MED_WATER
  number_of_groups 16
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 4
  max_distance_to_other_zones 5
}

/* 16 marlin 1, each apart on deep water, more on larger maps */
create_object MARLIN1 {
  terrain_to_place_on DEEP_WATER
  number_of_groups 16
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 4
  max_distance_to_other_zones 4
}
```

---

### 200

> **They ask:** We build a map script together, part by part. The wish: Dry country with palms. I want to fight early, so give us barracks already built.
>
> The plan:
> Theme: Dry ground, and barracks standing from the first day
> Players: in a circle
> Lands: grass 2 everywhere; one dirt land of 85 percent for each player
> Heights: 5 hills of up to 5 steps, more on larger maps; 10 hills of up to 3 steps, more on larger maps
> Forests: palm desert of 9 percent in 10 clumps on dirt, forest of 1 percent in 3 clumps on grass
> Ground: desert of 8 percent in 14 clumps on dirt, dirt 3 of 2 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town
> Near resources: 6 berries for each player, 7 gold for each player, 5 stone for each player, 2 boars for each player
> Far resources: 5 relics, 4 gold for each player, 3 gold in each of 3 groups, 2 groups of 4 stone
> Wild things: 1 barracks for each player, 8 to 14 tiles from the town; 3 palm trees for each player, 8 to 10 tiles from the town; 30 palm trees, more on larger maps; 2 wolves for each player, 30 to 40 tiles from the town; 6 hawks, more on larger maps; 5 dorado, more on larger maps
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
> From the map GigaRandom(Standard):
> ```rms
> <LAND_GENERATION>
> base_terrain PALM_DESERT
>
> create_player_lands
> {
>   terrain_type GRASS2
>   land_percent 8
>   base_size 14
> }
>
> create_land
> {
>   terrain_type GRASS
>   land_percent 90
>   left_border 8
>   top_border 8
>   right_border 8
>   bottom_border 8
> }
>
> /* ****************************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass 2 everywhere; one dirt land of 85 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass 2 everywhere */
base_terrain GRASS2

/* one dirt land of 85 percent for each player */
create_player_lands {
  terrain_type DIRT
  land_percent 85
  base_size 9
  border_fuzziness 15
  zone 1
  other_zone_avoidance_distance 7
}
```

---

### 201

> **They ask:** We build a map script together, part by part. The wish: I main cavalry. Give me room to run. big open plains, hardly any trees, a few ponds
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
> Far resources: 2 relics for each player
> Wild things: 4 rock 1, each apart, more on larger maps; 12 straggler for each player; 6 kericek for each player; 6 melkaryba, more on larger maps; 3 fish a, more on larger maps; 3 fish b, more on larger maps
>
> Already on the map: the ground is not yet laid.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 2 relics for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 relics for each player */
create_object RELIC {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 32
  temp_min_distance_group_placement 20
  avoid_forest_zone 2
  enable_tile_shuffling
}
```

---

[Next page](part_v1_16.md)
