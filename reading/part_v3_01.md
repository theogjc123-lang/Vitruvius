# More parts of real maps, page 1 of 11

### 1

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 15 hills of up to 7 steps on dirt and dirt everywhere, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 20 percent for every player
> Heights: 15 hills of up to 7 steps on dirt, more on larger maps
> Forests: palm desert of 5 percent in 13 clumps on dirt
> Ground: med water of 2 percent in 3 clumps on water, deep water of 1 percent in 6 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 7 gold for each player
> Far resources: 4 gold for each player, 25 to 32 tiles from the town; 4 stone for each player, 22 to 28 tiles from the town; 3 gold, more on larger maps, at least 40 tiles from the towns; 3 stone, more on larger maps, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 30 palm trees, more on larger maps, at least 20 tiles from the towns; 2 wolves for each player, 32 to 45 tiles from the town; 6 shore fish, more on larger maps; 6 dorado, more on larger maps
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
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: dirt everywhere; one dirt land of 20 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* dirt everywhere */
base_terrain DIRT

/* one dirt land of 20 percent for every player */
create_player_lands {
  terrain_type DIRT
  land_percent 20
  base_size 12
  other_zone_avoidance_distance 20
  top_border 3
  bottom_border 3
  left_border 3
  right_border 3
}
```

---

### 2

> **They ask:** We build a map script together, part by part. The wish: Make me a map with grass 2 everywhere and 2 oak trees for each player, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass 2 everywhere; one grass land of 5 percent for every player
> Heights: a few gentle hills
> Forests: pine forest of 9 percent in 10 clumps on grass 2, forest of 1 percent in 5 clumps on grass
> Ground: water of 5 percent in 6 clumps on grass 2, another water of 5 percent in 6 clumps on grass 2, another water of 5 percent in 6 clumps on grass 2, another water of 5 percent in 6 clumps on grass 2, another water of 5 percent in 6 clumps on grass 2
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 12 to 22 tiles from the town; 6 gold in each of 2 groups for each player, 12 to 18 tiles from the town; 4 stone in each of 2 groups for each player, 12 to 18 tiles from the town; 6 berries for each player, 8 to 18 tiles from the town
> Far resources: 5 gold in each of 5 groups, at least 30 tiles from the towns; 5 stone in each of 4 groups, at least 30 tiles from the towns; 5 relics, each apart, at least 25 tiles from the towns
> Wild things: 2 oak trees for each player; 3 oak trees for each player; 19 dorado, more on larger maps; 1 tuna; 1 snapper; 6 marlin 2, more on larger maps
>
> Already on the map: the ground is GRASS2, GRASS.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: water of 5 percent in 6 clumps on grass 2, another water of 5 percent in 6 clumps on grass 2, another water of 5 percent in 6 clumps on grass 2, another water of 5 percent in 6 clumps on grass 2, another water of 5 percent in 6 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* water of 5 percent in 6 clumps on grass 2 */
create_terrain WATER {
  base_terrain GRASS2
  spacing_to_other_terrain_types 5
  land_percent 5
  number_of_clumps 6
  clumping_factor 18
  set_scale_by_groups
  set_avoid_player_start_areas
  set_flat_terrain_only
}

/* another water of 5 percent in 6 clumps on grass 2 */
create_terrain WATER {
  base_terrain GRASS2
  spacing_to_other_terrain_types 5
  land_percent 5
  number_of_clumps 6
  clumping_factor 15
  set_scale_by_groups
  set_avoid_player_start_areas
  set_flat_terrain_only
}

/* another water of 5 percent in 6 clumps on grass 2 */
create_terrain WATER {
  base_terrain GRASS2
  spacing_to_other_terrain_types 5
  land_percent 5
  number_of_clumps 6
  clumping_factor 12
  set_scale_by_groups
  set_avoid_player_start_areas
  set_flat_terrain_only
}

/* another water of 5 percent in 6 clumps on grass 2 */
create_terrain WATER {
  base_terrain GRASS2
  spacing_to_other_terrain_types 5
  land_percent 5
  number_of_clumps 6
  clumping_factor 9
  set_scale_by_groups
  set_avoid_player_start_areas
  set_flat_terrain_only
}

/* another water of 5 percent in 6 clumps on grass 2 */
create_terrain WATER {
  base_terrain GRASS2
  spacing_to_other_terrain_types 5
  land_percent 5
  number_of_clumps 6
  clumping_factor 6
  set_scale_by_groups
  set_avoid_player_start_areas
  set_flat_terrain_only
}
```

---

### 3

> **They ask:** We build a map script together, part by part. The wish: I would like 2 wolves for each player and water everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 60 percent for each player
> Heights: 14 hills of up to 7 steps on grass, more on larger maps
> Forests: forest of 11 percent in 10 clumps
> Ground: med water of 20 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins the members of each team; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 4 gold for each player, 3 gold in each of 3 groups, 2 groups of 4 stone, 5 relics
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 oak trees for each player, 4 to 6 tiles from the town; 20 oak trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps
>
> Already on the map: the ground is WATER, GRASS.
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
> create_terrain PINE_FOREST {
>   base_terrain GRASS
>   land_percent 3
>   number_of_clumps 8
>   set_scale_by_groups
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas 12
> }
> ```
>
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: forest of 11 percent in 10 clumps
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* forest of 11 percent in 10 clumps */
create_terrain FOREST {
  land_percent 11
  number_of_clumps 10
  clumping_factor 25
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 4

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 15 hills of up to 4 steps and 5 relics, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 15 hills of up to 4 steps, more on larger maps
> Forests: jungle of 12 percent in 20 clumps on grass 2, forest of 5 percent in 8 clumps on grass 3
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: 5 relics
> Wild things: 100 palm trees on grass; 4 hawks, more on larger maps; 190 dorado, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is DIRT, WATER, GRASS, GRASS2, GRASS3, JUNGLE, FOREST.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics */
create_object RELIC {
  number_of_objects 5
  temp_min_distance_group_placement 35
}
```

---

### 5

> **They ask:** We build a map script together, part by part. The wish: something with forest of 9 percent in 11 clumps on grass 2 and 15 hills of up to 3 steps
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 15 hills of up to 3 steps, more on larger maps
> Forests: forest of 9 percent in 11 clumps on grass 2, forest of 1 percent in 2 clumps on dirt
> Ground: patches of dirt in the grass
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 8 gold for each player
> Far resources: 4 gold for each player, 26 to 32 tiles from the town; 5 relics, at least 22 tiles from the towns
> Wild things: 2 oak trees for each player; 3 oak trees for each player; 25 oak trees, more on larger maps; 3 wolves, each apart, more on larger maps; 10 dorado, more on larger maps; 10 tuna, more on larger maps
>
> Already on the map: the ground is WATER, MED_WATER, GRASS2, DIRT.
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
> 	base_terrain DIRT3
> 	land_percent 4
> 	number_of_clumps 8
> 	set_scale_by_groups
> 	set_avoid_player_start_areas 15
> 	spacing_to_other_terrain_types 5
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: forest of 9 percent in 11 clumps on grass 2, forest of 1 percent in 2 clumps on dirt
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* forest of 9 percent in 11 clumps on grass 2 */
create_terrain FOREST {
  base_terrain GRASS2
  number_of_clumps 11
  spacing_to_other_terrain_types 2
  land_percent 9
  set_scale_by_groups
  set_avoid_player_start_areas
}

/* forest of 1 percent in 2 clumps on dirt */
create_terrain FOREST {
  base_terrain DIRT
  number_of_clumps 2
  spacing_to_other_terrain_types 2
  land_percent 1
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

---

### 6

> **They ask:** We build a map script together, part by part. The wish: A map with 5 relics and 3 groups of 5 oak trees for each player.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass 2 land of 10 percent for every player
> Heights: a few gentle hills
> Forests: palm desert of 18 percent in 100 clumps on desert
> Ground: med water of 40 percent in 6 clumps on water, deep water of 5 percent in 6 clumps on med water, deep water of 1 percent in 20 clumps on med water, med water of 1 percent in 30 clumps on deep water, water of 1 percent in 30 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 8 deer for each player, 6 to 16 tiles from the town; 2 gold for each player, 6 to 8 tiles from the town; 2 stone for each player, 6 to 8 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 80 groups of 5 gold, at least 30 tiles from the towns; 4 groups of 5 stone, at least 30 tiles from the towns
> Wild things: 3 groups of 5 oak trees for each player; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 25 shore fish, more on larger maps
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
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one grass 2 land of 10 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one grass 2 land of 10 percent for every player */
create_player_lands {
  terrain_type GRASS2
  land_percent 10
  border_fuzziness 100
  base_size 7
  bottom_border 5
  top_border 5
  left_border 5
  right_border 5
  set_zone_by_team
  other_zone_avoidance_distance 8
}
```

---

### 7

> **They ask:** We build a map script together, part by part. The wish: I would like 4 gold for each player and bamboo of 11 percent in 10 clumps.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass land of 65 percent for each player; a grass land of 1 percent as land 310; another grass land of 1 percent as land 310; another grass land of 1 percent as land 310
> Heights: a few gentle hills
> Forests: bamboo of 11 percent in 10 clumps
> Ground: shallow of 5 percent in 5 clumps on grass, med water of 30 percent in 15 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 25 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water
> Roads and fords: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 5 stone for each player, 6 berries for each player, 2 groups of 2 sheep for each player, 4 deer for each player, 2 boars for each player
> Far resources: 4 gold for each player, 4 stone for each player, 3 gold on land 310, 3 stone on land 310, 5 relics
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 bamboo trees for each player, 4 to 6 tiles from the town; 20 bamboo trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps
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
> From the map GigaRandom(Standard):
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
>
> /* WATER AT EDGE */
> start_random
>   percent_chance 50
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
>   percent_chance 50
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one grass land of 65 percent for each player; a grass land of 1 percent as land 310; another grass land of 1 percent as land 310; another grass land of 1 percent as land 310
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one grass land of 65 percent for each player */
create_player_lands {
  terrain_type GRASS
  land_percent 65
  base_size 13
  border_fuzziness 15
  clumping_factor 15
  other_zone_avoidance_distance 5
  left_border 0
  right_border 0
  top_border 6
  bottom_border 6
  set_zone_randomly
}

/* a grass land of 1 percent as land 310 */
create_land {
  terrain_type GRASS
  land_percent 1
  base_size 3
  left_border 20
  right_border 20
  top_border 20
  bottom_border 20
  border_fuzziness 15
  clumping_factor 11
  other_zone_avoidance_distance 7
  land_id 310
}

/* another grass land of 1 percent as land 310 */
create_land {
  terrain_type GRASS
  land_percent 1
  base_size 3
  left_border 20
  right_border 20
  top_border 90
  bottom_border 0
  border_fuzziness 15
  clumping_factor 11
  other_zone_avoidance_distance 3
  land_id 310
}

/* another grass land of 1 percent as land 310 */
create_land {
  terrain_type GRASS
  land_percent 1
  base_size 3
  left_border 20
  right_border 20
  top_border 0
  bottom_border 90
  border_fuzziness 15
  clumping_factor 11
  other_zone_avoidance_distance 3
  land_id 310
}
```

---

### 8

> **They ask:** We build a map script together, part by part. The wish: I would like 19 dorado and pine forest of 1 percent in 100 clumps on grass 3.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: pine forest of 1 percent in 100 clumps on grass 3, forest of 15 percent in 15 clumps on grass
> Ground: grass 3 of 250 tiles in 20 clumps on water
> Roads and fords: a way that joins the members of each team; on it grass becomes road 2, grass 2 becomes road 2, grass 3 becomes road 2, grass snow becomes road 2, dirt snow becomes road 2, snow becomes road 2
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: more gold and stone, and five relics
> Wild things: 19 dorado, more on larger maps; 19 tuna, more on larger maps; 19 snapper, more on larger maps; 7 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 2 pine trees for each player, 4 to 5 tiles from the town
>
> Already on the map: the ground is WATER, GRASS.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: grass 3 of 250 tiles in 20 clumps on water
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* grass 3 of 250 tiles in 20 clumps on water */
create_terrain GRASS3 {
  base_terrain WATER
  number_of_clumps 20
  number_of_tiles 250
  spacing_to_other_terrain_types 5
  set_scale_by_size
}
```

---

### 9

> **They ask:** We build a map script together, part by part. The wish: something with jungle of 12 percent in 30 clumps on grass 2 and 16 dorado
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: jungle of 12 percent in 30 clumps on grass 2
> Ground: water of 1 percent in 4 clumps on jungle, med water of 1 percent in 4 clumps on water
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 10 relics, each apart on shallow; 4 gold for each player
> Wild things: 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS2, GRASS, JUNGLE, DIRT3, WATER, MED_WATER.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 10 relics, each apart on shallow; 4 gold for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 10 relics, each apart on shallow */
create_object RELIC {
  number_of_objects 1
  number_of_groups 10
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

### 10

> **They ask:** We build a map script together, part by part. The wish: something with dirt everywhere and 2 palm trees for each player
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 25 percent for every player
> Heights: 20 hills of up to 7 steps on dirt, more on larger maps
> Forests: palm desert of 11 percent in 11 clumps on dirt, forest of 1 percent in 3 clumps on dirt
> Ground: desert of 10 percent in 16 clumps on dirt, dirt 3 of 2 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt, water of 16 tiles in 8 clumps on palm desert
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 7 gold for each player
> Far resources: 4 gold for each player, 25 to 30 tiles from the town; 4 stone for each player, 22 to 29 tiles from the town; 3 gold in each of 2 groups, more on larger maps, at least 45 tiles from the towns; 3 stone, more on larger maps, at least 45 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 30 palm trees, more on larger maps, at least 20 tiles from the towns; 2 wolves for each player, 32 to 45 tiles from the town; 2 wolves, each apart, more on larger maps, at least 40 tiles from the towns; 15 shore fish, more on larger maps
>
> Already on the map: the ground is DIRT, PALM_DESERT, DESERT, FOREST, DIRT3, GRASS3, WATER.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> create_object PLANT {
> 	set_place_for_every_player
> 	terrain_to_place_on DLC_WATER5
> 	find_closest
> 	set_gaia_object_only
> 	second_object DORADO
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 30 palm trees, more on larger maps, at least 20 tiles from the towns; 2 wolves for each player, 32 to 45 tiles from the town; 2 wolves, each apart, more on larger maps, at least 40 tiles from the towns; 15 shore fish, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 2 palm trees for each player, 4 to 5 tiles from the town */
create_object PALMTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

/* 3 palm trees for each player, 6 to 8 tiles from the town */
create_object PALMTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}

/* 30 palm trees, more on larger maps, at least 20 tiles from the towns */
create_object PALMTREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 20
}

/* 2 wolves for each player, 32 to 45 tiles from the town */
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 32
  max_distance_to_players 45
  temp_min_distance_group_placement 12
}

/* 2 wolves, each apart, more on larger maps, at least 40 tiles from the towns */
create_object WOLF {
  number_of_groups 2
  number_of_objects 1
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 20
  min_distance_to_players 40
}

/* 15 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 15
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 5
  min_distance_group_placement 3
}
```

---

### 11

> **They ask:** We build a map script together, part by part. The wish: A map with 4 gold for each player and 20 hills of up to 7 steps on dirt.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: dirt everywhere; one dirt land of 25 percent for every player
> Heights: 20 hills of up to 7 steps on dirt, more on larger maps
> Forests: palm desert of 11 percent in 11 clumps on dirt, forest of 1 percent in 3 clumps on dirt
> Ground: desert of 10 percent in 16 clumps on dirt, dirt 3 of 2 percent in 24 clumps on dirt, grass 3 of 2 percent in 30 clumps on dirt, water of 16 tiles in 8 clumps on palm desert
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 7 gold for each player
> Far resources: 4 gold for each player, 25 to 30 tiles from the town; 4 stone for each player, 22 to 29 tiles from the town; 3 gold in each of 2 groups, more on larger maps, at least 45 tiles from the towns; 3 stone, more on larger maps, at least 45 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 30 palm trees, more on larger maps, at least 20 tiles from the towns; 2 wolves for each player, 32 to 45 tiles from the town; 2 wolves, each apart, more on larger maps, at least 40 tiles from the towns; 15 shore fish, more on larger maps
>
> Already on the map: the ground is DIRT, PALM_DESERT, DESERT, FOREST, DIRT3, GRASS3, WATER.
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 20 hills of up to 7 steps on dirt, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 20 hills of up to 7 steps on dirt, more on larger maps */
create_elevation 7 {
  base_terrain DIRT
  number_of_clumps 20
  number_of_tiles 5500
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 12

> **They ask:** We build a map script together, part by part. The wish: I would like jungle of 12 percent in 30 clumps on grass 2 and 10 relics.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: jungle of 12 percent in 30 clumps on grass 2
> Ground: water of 1 percent in 4 clumps on jungle, med water of 1 percent in 4 clumps on water
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 4 deer for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 10 relics, each apart on shallow; 4 gold for each player
> Wild things: 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 2, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is GRASS2, GRASS, JUNGLE.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: jungle of 12 percent in 30 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* jungle of 12 percent in 30 clumps on grass 2 */
create_terrain JUNGLE {
  base_terrain GRASS2
  land_percent 12
  number_of_clumps 30
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 13

> **They ask:** We build a map script together, part by part. The wish: Make me a map with grass everywhere and 14 hills of up to 7 steps, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass land of 13 percent for each player; a desert land of 30 percent
> Heights: 14 hills of up to 7 steps, more on larger maps; another 14 hills of up to 7 steps, more on larger maps
> Forests: pine forest of 11 percent in 8 clumps on grass, palm desert of 1 percent in 3 clumps on desert
> Ground: dirt of 3 percent in 3 clumps on desert, grass 3 of 6 percent in 8 clumps, dirt 3 of 2 percent in 24 clumps, grass of 2 percent in 30 clumps
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 7 gold on desert, more on larger maps, at least 25 tiles from the towns; 5 stone on desert, more on larger maps, at least 25 tiles from the towns; 7 gold in each of 2 groups on desert, more on larger maps, at least 25 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 10 palm trees on desert, more on larger maps; 2 groups of 2 wolves on desert, more on larger maps; 2 wolves for each player; 3 pine trees for each player; 20 pine trees on grass, more on larger maps; 6 hawks, more on larger maps
>
> Already on the map: the ground is GRASS, DESERT, PINE_FOREST, PALM_DESERT, DIRT, MED_WATER, DEEP_WATER, GRASS3, DIRT3.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> ```rms
> create_object STONE {
> 	number_of_groups 1
> 	terrain_to_place_on DESERT
> 	number_of_objects 4
> 	group_variance 1
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	min_distance_to_players 35
> 	set_circular_placement
> 	min_distance_group_placement 7
> 	set_scaling_to_map_size
> }
> ```
> ```rms
> create_object GOLD {
> 	number_of_groups 1
> 	terrain_to_place_on DESERT
> 	number_of_objects 4
> 	group_variance 1
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	min_distance_to_players 35
> 	set_circular_placement
> 	min_distance_group_placement 7
> 	set_scaling_to_map_size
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 7 gold on desert, more on larger maps, at least 25 tiles from the towns; 5 stone on desert, more on larger maps, at least 25 tiles from the towns; 7 gold in each of 2 groups on desert, more on larger maps, at least 25 tiles from the towns; 5 relics, at least 25 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 7 gold on desert, more on larger maps, at least 25 tiles from the towns */
create_object GOLD {
  terrain_to_place_on DESERT
  number_of_objects 7
  number_of_groups 1
  group_placement_radius 3
  set_scaling_to_map_size
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 10
  max_distance_to_other_zones 3
}

/* 5 stone on desert, more on larger maps, at least 25 tiles from the towns */
create_object STONE {
  terrain_to_place_on DESERT
  number_of_objects 5
  number_of_groups 1
  group_placement_radius 3
  set_scaling_to_map_size
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 10
  max_distance_to_other_zones 3
}

/* 7 gold in each of 2 groups on desert, more on larger maps, at least 25 tiles from the towns */
create_object GOLD {
  terrain_to_place_on DESERT
  number_of_objects 7
  number_of_groups 2
  group_placement_radius 3
  set_scaling_to_map_size
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  min_distance_group_placement 10
  max_distance_to_other_zones 3
}

/* 5 relics, at least 25 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
```

---

### 14

> **They ask:** We build a map script together, part by part. The wish: I would like water everywhere and 16 dorado.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one snow land of 30 percent for each player
> Heights: a few gentle hills
> Forests: snow forest of 7 percent in 12 clumps on snow
> Ground: med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water, ice of 3 percent in 80 clumps on deep water
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town
> Far resources: more gold and stone, and five relics
> Wild things: 16 dorado, more on larger maps; 16 tuna, more on larger maps; 16 snapper, more on larger maps; 6 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 2 snowpine trees for each player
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
> base_terrain SNOW
>
> create_player_lands
> {
> 	terrain_type					SNOW
> 	land_percent					25
> 	base_size						9
> 	other_zone_avoidance_distance	7
> 	border_fuzziness				15
> 	clumping_factor					15
> 	set_zone_by_team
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
>  {
>    terrain_type SNOW
>    land_percent 96
>    set_zone_randomly
>    base_size 20
>    other_zone_avoidance_distance 6
> }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one snow land of 30 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one snow land of 30 percent for each player */
create_player_lands {
  terrain_type SNOW
  land_percent 30
  base_size 15
  border_fuzziness 10
  clumping_factor 10
  other_zone_avoidance_distance 10
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
}
```

---

[Next page](part_v3_02.md)
