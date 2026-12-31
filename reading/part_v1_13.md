# The workshop: from the plan to a part of the map, page 13 of 28

### 162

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
> Already on the map: the ground is MED_WATER, GRASS, GRASS2, FOREST.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: grass 3 of 4 percent in 16 clumps on grass, dirt of 2 percent in 24 clumps on grass 2, grass of 1 percent in 12 clumps on grass 2, dirt of 1 percent in 12 clumps on grass, dirt 3 of 2 percent in 30 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* grass 3 of 4 percent in 16 clumps on grass */
create_terrain GRASS3 {
  base_terrain GRASS
  number_of_clumps 16
  spacing_to_other_terrain_types 1
  land_percent 4
  set_scale_by_size
}

/* dirt of 2 percent in 24 clumps on grass 2 */
create_terrain DIRT {
  base_terrain GRASS2
  number_of_clumps 24
  spacing_to_other_terrain_types 1
  land_percent 2
  set_scale_by_size
}

/* grass of 1 percent in 12 clumps on grass 2 */
create_terrain GRASS {
  base_terrain GRASS2
  number_of_clumps 12
  spacing_to_other_terrain_types 1
  land_percent 1
  set_scale_by_size
}

/* dirt of 1 percent in 12 clumps on grass */
create_terrain DIRT {
  base_terrain GRASS
  number_of_clumps 12
  spacing_to_other_terrain_types 1
  land_percent 1
  set_scale_by_size
}

/* dirt 3 of 2 percent in 30 clumps on grass 2 */
create_terrain DIRT3 {
  base_terrain GRASS2
  number_of_clumps 30
  spacing_to_other_terrain_types 1
  land_percent 2
  set_scale_by_size
}
```

---

### 163

> **They ask:** We build a map script together, part by part. The wish: A sea map with desert islands, palms, and one small green place worth fighting over.
>
> The plan:
> Theme: Desert islands around a scrap of green
> Players: in a circle
> Lands: water everywhere; one desert land of 35 percent for every player; a grass land of 400 tiles
> Heights: 15 hills of up to 7 steps, more on larger maps; 14 hills of up to 7 steps, more on larger maps
> Forests: palm desert of 7 percent in 14 clumps on desert, jungle of 3 percent in 6 clumps on grass, palm desert of 1 percent in 1 clump on beach
> Ground: med water of 35 percent in 10 clumps on water, deep water of 8 percent in 6 clumps on med water, grass 2 of 1 percent in 3 clumps on beach
> Roads and fords: a way that joins all players; on it water becomes shallow, med water becomes shallow, deep water becomes shallow, beach becomes shallow
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep in each of 2 groups for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 2 relics, each apart, at least 25 tiles from the towns
> Wild things: 2 palm forest trees for each player, 4 to 5 tiles from the town; 3 palm forest trees for each player, 6 to 8 tiles from the town; 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 2, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> From the map GigaRandom(Standard):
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one desert land of 35 percent for every player; a grass land of 400 tiles
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one desert land of 35 percent for every player */
create_player_lands {
  terrain_type DESERT
  land_percent 35
  base_size 14
  bottom_border 3
  top_border 3
  left_border 3
  right_border 3
  border_fuzziness 10
  other_zone_avoidance_distance 15
}

/* a grass land of 400 tiles */
create_land {
  terrain_type GRASS
  number_of_tiles 400
  border_fuzziness 7
  right_border 30
  top_border 30
  bottom_border 30
  left_border 30
  other_zone_avoidance_distance 9
}
```

---

### 164

> **They ask:** We build a map script together, part by part. The wish: A map with 4 macaw and 5 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
> Wild things: 4 macaw; 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 2 pine trees for each player, 4 to 5 tiles from the town; 3 pine trees for each player, 6 to 8 tiles from the town; 1 dorado, more on larger maps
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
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

### 165

> **They ask:** We build a map script together, part by part. The wish: I would like snow forest of 9 percent in 12 clumps on snow and 2 snowpine trees for each player.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: snow everywhere; one snow land of 30 percent for each player; a ice land of 60 percent
> Heights: 12 hills of up to 7 steps, more on larger maps
> Forests: snow forest of 9 percent in 12 clumps on snow
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 sheep in each of 2 groups for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 7 gold for each player
> Far resources: 4 gold for each player, 27 to 33 tiles from the town; 3 gold in each of 2 groups, more on larger maps, at least 45 tiles from the towns; 3 stone, more on larger maps, at least 45 tiles from the towns; 5 relics on ice, at least 22 tiles from the towns
> Wild things: 2 snowpine trees for each player, 4 to 5 tiles from the town; 3 snowpine trees for each player, 6 to 8 tiles from the town; 30 snowpine trees, more on larger maps, at least 8 tiles from the towns; 2 wolves for each player, 32 to 45 tiles from the town; 2 wolves, each apart, more on larger maps, at least 40 tiles from the towns
>
> Already on the map: the ground is SNOW, ICE, SNOW_FOREST.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player, 27 to 33 tiles from the town; 3 gold in each of 2 groups, more on larger maps, at least 45 tiles from the towns; 3 stone, more on larger maps, at least 45 tiles from the towns; 5 relics on ice, at least 22 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 4 gold for each player, 27 to 33 tiles from the town */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 27
  max_distance_to_players 33
  min_distance_group_placement 9
  max_distance_to_other_zones 7
}

/* 3 gold in each of 2 groups, more on larger maps, at least 45 tiles from the towns */
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 45
  set_scaling_to_map_size
  temp_min_distance_group_placement 18
  min_distance_group_placement 12
}

/* 3 stone, more on larger maps, at least 45 tiles from the towns */
create_object STONE {
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 45
  set_scaling_to_map_size
  temp_min_distance_group_placement 20
  min_distance_group_placement 12
}

/* 5 relics on ice, at least 22 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  min_distance_group_placement 5
  temp_min_distance_group_placement 15
  terrain_to_place_on ICE
}
```

---

### 166

> **They ask:** We build a map script together, part by part. The wish: wolf hill
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: drygrass everywhere; a leaves land of 80 percent, 3 steps high; one drygrass land of 6 percent for every player
> Heights: a few gentle hills
> Forests: forestautumn of 3 percent in 180 clumps on leaves
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: 4 hawks, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map Alpine Lakes:
> ```rms
> <LAND_GENERATION>
>
> base_terrain DLC_DRYGRASS
>
> create_player_lands
> {
> terrain_type SNOW
>   land_percent 24
>   base_size 12
>   border_fuzziness 20
> clumping_factor 6
> left_border 12
> right_border 12
> top_border 12
> bottom_border 12
> other_zone_avoidance_distance 14
> base_elevation 7
> set_zone_by_team
> }
>
>
> /* *********************************** */
> ```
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
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: drygrass everywhere; a leaves land of 80 percent, 3 steps high; one drygrass land of 6 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* drygrass everywhere */
base_terrain DLC_DRYGRASS

/* a leaves land of 80 percent, 3 steps high */
create_land {
  terrain_type LEAVES
  land_percent 80
  left_border 24
  right_border 24
  top_border 24
  bottom_border 24
  border_fuzziness 14
  base_elevation 3
}

/* one drygrass land of 6 percent for every player */
create_player_lands {
  terrain_type DLC_DRYGRASS
  land_percent 6
  base_size 12
  border_fuzziness 1
  clumping_factor 15
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  other_zone_avoidance_distance 0
  base_elevation 0
  set_zone_by_team
  circle_radius 31
}
```

---

### 167

> **They ask:** We build a map script together, part by part. The wish: something with pine forest of 10 percent in 100 clumps on dirt 3 and 27 grave on leaves
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: pine forest of 10 percent in 100 clumps on dirt 3, forest of 6 percent in 350 clumps on grass 3
> Ground: shallow of 5 percent in 100 clumps on water
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 5 sheep for each player
> Near resources: 3 stone for each player, 8 to 11 tiles from the town; 1 gold mine for each player on grass 3; 5 sheep, each apart for each player, 12 to 18 tiles from the town; 7 berries for each player, 7 to 9 tiles from the town; 4 deer for each player, 9 to 11 tiles from the town; 1 boar for each player, 7 to 13 tiles from the town
> Far resources: 10 relics on dirt 3
> Wild things: 27 grave on leaves, more on larger maps; 3 oak trees for each player; 12 hawks, more on larger maps; 12 macaw, more on larger maps
>
> Already on the map: the ground is WATER, DIRT3, GRASS3, SHALLOW, LEAVES.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: pine forest of 10 percent in 100 clumps on dirt 3, forest of 6 percent in 350 clumps on grass 3
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* pine forest of 10 percent in 100 clumps on dirt 3 */
create_terrain PINE_FOREST {
  base_terrain DIRT3
  land_percent 10
  number_of_clumps 100
  set_scale_by_groups
  set_avoid_player_start_areas
}

/* forest of 6 percent in 350 clumps on grass 3 */
create_terrain FOREST {
  base_terrain GRASS3
  land_percent 6
  number_of_clumps 350
  set_scale_by_groups
  spacing_to_other_terrain_types 1
  set_avoid_player_start_areas
}
```

---

### 168

> **They ask:** We build a map script together, part by part. The wish: islands, but me and my ally should be able to walk to each other
>
> The plan:
> Theme: Dry islands, where only allies share a road
> Players: in a circle
> Lands: water everywhere; one dirt land of 45 percent for every player
> Heights: 14 hills of up to 7 steps, more on larger maps
> Forests: palm desert of 6 percent in 8 clumps on dirt, forest of 1 percent in 3 clumps on dirt
> Ground: med water of 40 percent in 10 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins the members of each team; on it grass becomes road 2, grass 2 becomes road 2, grass 3 becomes road 2, grass snow becomes road 2, dirt snow becomes road 2, snow becomes road 2
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 6 deer in each of 2 groups for each player, 2 boars for each player, 2 groups of 2 sheep for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 15 dorado, more on larger maps; 10 snapper, more on larger maps; 25 shore fish, more on larger maps; 5 marlin 1, each apart, more on larger maps; 5 marlin 2, each apart, more on larger maps; 20 palm trees, more on larger maps, at least 8 tiles from the towns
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: palm desert of 6 percent in 8 clumps on dirt, forest of 1 percent in 3 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* palm desert of 6 percent in 8 clumps on dirt */
create_terrain PALM_DESERT {
  base_terrain DIRT
  spacing_to_other_terrain_types 5
  land_percent 6
  number_of_clumps 8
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

### 169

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
> Already on the map: the ground is DIRT, WATER, GRASS3, PALM_DESERT, DESERT, DIRT3.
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
>
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 1 hill of up to 7 steps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 1 hill of up to 7 steps */
create_elevation 7 {
  base_terrain DIRT
}
```

---

### 170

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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 3 sheep for each player, 12 to 30 tiles from the town; 7 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 12 to 22 tiles from the town; 7 berries for each player, 8 to 18 tiles from the town; 3 gold for each player, 12 to 16 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 3 sheep for each player, 12 to 30 tiles from the town */
create_object SHEEP {
  number_of_objects 3
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 30
}

/* 7 deer for each player, 10 to 22 tiles from the town */
create_object DEER {
  number_of_objects 7
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 22
}

/* 1 boar for each player, 12 to 22 tiles from the town */
create_object BOAR {
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 22
}

/* 7 berries for each player, 8 to 18 tiles from the town */
create_object FORAGE {
  number_of_objects 7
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

/* 3 gold for each player, 12 to 16 tiles from the town */
create_object GOLD {
  number_of_objects 3
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}

/* 4 stone for each player, 14 to 18 tiles from the town */
create_object STONE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
  min_distance_group_placement 7
  max_distance_to_other_zones 7
}
```

---

### 171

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
> Already on the map: the ground is GRASS, UNDERBRUSH, JUNGLE, DIRT2, LEAVES, DIRT_MUD.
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
> create_object DLC_MANGROVE_TREE {
> 	number_of_objects 2
> 	terrain_to_place_on DLC_MANGROVESHALLOW
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 4
> 	max_distance_to_players 5
> 	set_circular_placement
> 	min_distance_group_placement 1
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 palm trees for each player; 3 palm trees for each player; 2 groups of 4 dorado for each player on water; 15 palm trees on grass, more on larger maps; 15 rain trees on grass, more on larger maps; 10 mangrove trees on mangroveshallow, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 palm trees for each player */
create_object PALMTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  set_circular_placement
  min_distance_group_placement 1
}

/* 3 palm trees for each player */
create_object PALMTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
  min_distance_group_placement 1
}

/* 2 groups of 4 dorado for each player on water */
create_object DORADO {
  number_of_groups 2
  number_of_objects 4
  set_tight_grouping
  group_placement_radius 2
  temp_min_distance_group_placement 20
  set_gaia_object_only
  set_place_for_every_player
  max_distance_to_other_zones 4
  terrain_to_place_on WATER
  find_closest
  ignore_terrain_restrictions
  avoid_actor_area 998
  avoid_actor_area 999
}

/* 15 palm trees on grass, more on larger maps */
create_object PALMTREE {
  number_of_objects 15
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 9
  set_circular_placement
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 1
  terrain_to_place_on GRASS
}

/* 15 rain trees on grass, more on larger maps */
create_object DLC_RAINTREE {
  number_of_objects 15
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 9
  set_circular_placement
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 1
  terrain_to_place_on GRASS
}

/* 10 mangrove trees on mangroveshallow, more on larger maps */
create_object DLC_MANGROVE_TREE {
  number_of_objects 10
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 9
  set_circular_placement
  min_distance_group_placement 1
  temp_min_distance_group_placement 6
  avoid_forest_zone 1
  terrain_to_place_on DLC_MANGROVESHALLOW
}
```

---

### 172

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
> Already on the map: the ground is GRASS2, GRASS, SNOW_FOREST, SNOW, PINE_FOREST, GRASS_SNOW, DIRT_SNOW.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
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
}

/* 3 gold in each of 3 groups, at least 40 tiles from the towns */
create_object GOLD {
  number_of_groups 3
  number_of_objects 3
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

### 173

> **They ask:** We build a map script together, part by part. The wish: boats boats boats. tiny islands and everything else is water
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass 3 everywhere; a dirt land of 331 tiles as land 9 in the middle
> Heights: 100 hills of up to 7 steps, more on larger maps
> Forests: woods in clumps, away from the towns
> Ground: med water of 60 percent in 10 clumps on water, med water of 5 percent in 30 clumps on water, deep water of 40 percent in 8 clumps on med water, deep water of 5 percent in 30 clumps on med water, med water of 5 percent in 30 clumps on deep water
> Roads and fords: a way that joins all lands; on it beach becomes wetbeach
> Town: 1 cow for each player, the usual villagers
> Near resources: 1 berry bush for each player; 1 gold mine for each player; 1 stone mine for each player; 4 sheep for each player, 8 to 16 tiles from the town; 2 boars for each player, 6 to 12 tiles from the town
> Far resources: 1 relic for each player, 13 to 15 tiles from the town; 9 gold on land 9 on dirt, more on larger maps
> Wild things: 1 oak tree for each player; 16 outlaw on land 9, more on larger maps; 6 macaw, more on larger maps; 3 groups of 6 sea rocks 1 on med water, more on larger maps, at least 25 tiles from the towns; 4 sea rocks 2 in each of 3 groups on water, more on larger maps, at least 25 tiles from the towns; 2 sea rocks 2, more on larger maps, at least 30 tiles from the towns
>
> Already on the map: the ground is GRASS3, DIRT2, DIRT, WATER, FOREST, MED_WATER, DEEP_WATER. Lands with numbers: 9.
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
> Now write part 8 of 10 and nothing else: what lies close to every town: FORAGE, GOLD, STONE, BOAR and DEER, each with `set_place_for_every_player` and `set_gaia_object_only`. The plan says: 1 berry bush for each player; 1 gold mine for each player; 1 stone mine for each player; 4 sheep for each player, 8 to 16 tiles from the town; 2 boars for each player, 6 to 12 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* berries by the town */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 berry bush for each player */
create_object FORAGE {
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 3
  max_distance_to_players 3
  min_distance_group_placement 1
  resource_delta 30000
  find_closest
}

/* 1 gold mine for each player */
create_object GOLD {
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 3
  max_distance_to_players 3
  min_distance_group_placement 1
  resource_delta 30000
  find_closest
}

/* 1 stone mine for each player */
create_object STONE {
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 3
  max_distance_to_players 3
  min_distance_group_placement 1
  resource_delta 30000
  find_closest
}

/* 4 sheep for each player, 8 to 16 tiles from the town */
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 16
  set_circular_placement
}

/* 2 boars for each player, 6 to 12 tiles from the town */
create_object BOAR {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 12
  set_circular_placement
}
```

---

### 174

> **They ask:** We build a map script together, part by part. The wish: Ancient Sardis: burned city, market stalls, fortified walls.
>
> The plan:
> Theme: As the wish says
> Players: grouped by team
> Lands: dirt 2 everywhere; one dirt 2 land of 35 percent for every player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: woodies of 170 tiles in 20 clumps on dirt 2, woodies b of 70 tiles in 10 clumps on dirt 2
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: 1 predator a for each player, more on larger maps, at least 35 tiles from the towns; 100 outpost on desertgravel, more on larger maps; 5 groups of 2 wild chicken a on roadgravel, more on larger maps; 2 wild chicken b in each of 5 groups on roadgravel, more on larger maps; 2 wild chicken c in each of 5 groups on roadgravel, more on larger maps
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
> From the map AP_Agricultural(MR):
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
> create_player_lands
> {
>  terrain_type DIRT
>  land_percent 30
>  base_size 13
>  border_fuzziness 10
> }
> /* ****************************************************** */
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: dirt 2 everywhere; one dirt 2 land of 35 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* dirt 2 everywhere */
base_terrain DIRT2

/* one dirt 2 land of 35 percent for every player */
create_player_lands {
  terrain_type DIRT2
  circle_radius 43 1
  base_size 17
  land_percent 35
  circle_radius 44 1
  base_elevation 1
  clumping_factor 20
  other_zone_avoidance_distance 26
  border_fuzziness 100
}
```

---

[Next page](part_v1_14.md)
