# More parts of real maps, page 9 of 11

### 119

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 4 gold for each player and 2 wolves for each player, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: pine forest of 13 percent in 12 clumps
> Ground: med water of 30 percent in 15 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 4 gold for each player, 3 groups of 3 gold, 2 groups of 4 stone, 5 relics
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 3 pine trees for each player, 4 to 6 tiles from the town; 20 pine trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps; 16 snapper, each apart on med water, more on larger maps
>
> Already on the map: the ground is WATER, GRASS.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: pine forest of 13 percent in 12 clumps
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* pine forest of 13 percent in 12 clumps */
create_terrain PINE_FOREST {
  land_percent 13
  number_of_clumps 12
  clumping_factor 25
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 120

> **They ask:** We build a map script together, part by part. The wish: A map with 2 oak trees for each player and bamboo of 10 percent in 24 clumps on grass.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one grass land of 1 percent for every player
> Heights: 24 hills of up to 2 steps, more on larger maps
> Forests: bamboo of 10 percent in 24 clumps on grass, jungle of 1 percent in 10 clumps on grass 2
> Ground: water of 1 percent in 24 clumps on beach, dirt of 10 percent in 24 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 7 gold for each player, 5 stone for each player, 2 sheep in each of 2 groups for each player, 6 berries for each player
> Far resources: 5 relics, at least 25 tiles from the towns
> Wild things: 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town; 20 bamboo trees, more on larger maps, at least 20 tiles from the towns; 100 shore fish, more on larger maps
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
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass everywhere; one grass land of 1 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass everywhere */
base_terrain GRASS

/* one grass land of 1 percent for every player */
create_player_lands {
  land_percent 1
  top_border 5
  bottom_border 5
  right_border 5
  left_border 5
  terrain_type GRASS
  base_size 9
}
```

---

### 121

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 4 relics and 4 hawks, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: deep water of 1 percent in 10 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 1 boar for each player, 7 berries for each player, 4 gold for each player, 1 stone mine for each player, 6 berries for each player, 7 gold for each player
> Far resources: 4 relics, each apart, at least 25 tiles from the towns
> Wild things: 4 hawks; 6 macaw; 13 dorado, more on larger maps; 13 tuna, more on larger maps; 13 snapper, more on larger maps; 5 marlin 1, more on larger maps
>
> Already on the map: the ground is DESERT, DIRT, MED_WATER.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: deep water of 1 percent in 10 clumps on med water
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* deep water of 1 percent in 10 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  land_percent 1
  number_of_clumps 10
  clumping_factor 5
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 2
}
```

---

### 122

> **They ask:** We build a map script together, part by part. The wish: something with 2 oak trees for each player and 4 gold for each player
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
> Already on the map: the ground is WATER, MED_WATER, GRASS2, DIRT, FOREST.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 4 gold for each player, 26 to 32 tiles from the town; 5 relics, at least 22 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 4 gold for each player, 26 to 32 tiles from the town */
create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 26
  max_distance_to_players 32
  min_distance_group_placement 8
  max_distance_to_other_zones 6
}

/* 5 relics, at least 22 tiles from the towns */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 22
  min_distance_group_placement 5
  temp_min_distance_group_placement 16
}
```

---

### 123

> **They ask:** We build a map script together, part by part. The wish: A map with 2 palm trees for each player and water everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one dirt land of 35 percent for each player; a dirt land of 1 percent as land 20; a dirt land of 1 percent as land 23; a dirt land of 1 percent as land 21
> Heights: a few gentle hills
> Forests: palm desert of 6 percent in 15 clumps on dirt
> Ground: med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water, desert of 2 percent in 10 clumps on dirt, dirt 3 of 1 percent in 24 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 24 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; another 1 boar for each player, 16 to 22 tiles from the town
> Far resources: 5 relics, at least 25 tiles from the towns; 2 groups of 3 gold on land 20; 2 stone on land 23; 5 gold on land 20; 5 gold on land 21
> Wild things: 2 palm trees for each player, 4 to 5 tiles from the town; 3 palm trees for each player, 6 to 8 tiles from the town; 6 hawks, more on larger maps; 16 dorado, more on larger maps; 12 snapper, more on larger maps; 30 shore fish, more on larger maps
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: water everywhere; one dirt land of 35 percent for each player; a dirt land of 1 percent as land 20; a dirt land of 1 percent as land 23; a dirt land of 1 percent as land 21
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* water everywhere */
base_terrain WATER

/* one dirt land of 35 percent for each player */
create_player_lands {
  terrain_type DIRT
  land_percent 35
  base_size 9
  left_border 7
  right_border 7
  top_border 7
  bottom_border 7
  border_fuzziness 7
  other_zone_avoidance_distance 9
}

/* a dirt land of 1 percent as land 20 */
create_land {
  terrain_type DIRT
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 20
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
}

/* a dirt land of 1 percent as land 23 */
create_land {
  terrain_type DIRT
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 23
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
}

/* a dirt land of 1 percent as land 21 */
create_land {
  terrain_type DIRT
  land_percent 1
  border_fuzziness 10
  other_zone_avoidance_distance 7
  land_id 21
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
}
```

---

### 124

> **They ask:** We build a map script together, part by part. The wish: A map with 3 gold in each of 2 groups on grass and palm desert of 11 percent in 14 clumps on grass.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 100 hills of up to 2 steps on grass
> Forests: palm desert of 11 percent in 14 clumps on grass
> Ground: water of 2 percent in 80 clumps on desert
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 groups of 7 gold for each player on grass, 13 to 16 tiles from the town; 2 groups of 5 stone for each player on grass, 14 to 18 tiles from the town; 2 sheep in each of 2 groups for each player on grass, 14 to 24 tiles from the town; 1 boar for each player, 15 to 19 tiles from the town; another 1 boar for each player, 15 to 19 tiles from the town
> Far resources: 3 gold in each of 2 groups on grass, more on larger maps, at least 45 tiles from the towns; 3 stone on grass, more on larger maps, at least 45 tiles from the towns; 8 relics on desert, at least 25 tiles from the towns
> Wild things: 3 palm trees for each player, 4 to 5 tiles from the town; 2 palm trees for each player, 6 to 8 tiles from the town
>
> Already on the map: the ground is DESERT, GRASS.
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
> create_terrain DIRT3 {
> 	base_terrain GRASS
> 	number_of_clumps 8
> 	land_percent 3
> 	set_scale_by_groups
> 	terrain_mask 1
> }
> ```
>
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: water of 2 percent in 80 clumps on desert
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* water of 2 percent in 80 clumps on desert */
create_terrain WATER {
  base_terrain DESERT
  land_percent 2
  number_of_clumps 80
  spacing_to_other_terrain_types 2
}
```

---

### 125

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 3 groups of 5 oak trees for each player and water everywhere, please.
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
> Already on the map: the ground is WATER, GRASS2, DESERT, PALM_DESERT, MED_WATER, DEEP_WATER.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, at least 25 tiles from the towns; 80 groups of 5 gold, at least 30 tiles from the towns; 4 groups of 5 stone, at least 30 tiles from the towns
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

/* 80 groups of 5 gold, at least 30 tiles from the towns */
create_object GOLD {
  number_of_groups 80
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 36
  max_distance_to_other_zones 7
}

/* 4 groups of 5 stone, at least 30 tiles from the towns */
create_object STONE {
  number_of_groups 4
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
  temp_min_distance_group_placement 32
  max_distance_to_other_zones 7
}
```

---

### 126

> **They ask:** We build a map script together, part by part. The wish: I would like water everywhere and 18 salmon.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; one grass 2 land of 35 percent for every player; a grass 2 land of 1 percent as land 20; a grass 2 land of 1 percent as land 23; a grass 2 land of 1 percent as land 21
> Heights: a few gentle hills
> Forests: pine forest of 6 percent in 15 clumps on grass 2
> Ground: med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water, grass 3 of 2 percent in 16 clumps on grass 2, dirt 3 of 1 percent in 24 clumps on grass 2
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 2 sheep for each player, 12 to 30 tiles from the town; 4 deer for each player, 10 to 22 tiles from the town; 1 boar for each player, 12 to 22 tiles from the town; 2 berries for each player, 8 to 18 tiles from the town; 1 gold mine for each player, 12 to 16 tiles from the town; 4 stone for each player, 14 to 18 tiles from the town
> Far resources: 3 gold in each of 2 groups on land 20, 2 stone on land 23, 5 gold on land 20, 5 gold on land 21, 6 stone on land 23
> Wild things: 18 salmon, more on larger maps; 10 snapper, more on larger maps; 30 shore fish, more on larger maps; 5 marlin 1, each apart, more on larger maps; 5 marlin 2, each apart, more on larger maps; 15 pine trees, more on larger maps, at least 8 tiles from the towns
>
> Already on the map: the ground is WATER, GRASS2. Lands with numbers: 20, 21, 23.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: med water of 40 percent in 10 clumps on water, deep water of 20 percent in 6 clumps on med water, grass 3 of 2 percent in 16 clumps on grass 2, dirt 3 of 1 percent in 24 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* med water of 40 percent in 10 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 10
  spacing_to_other_terrain_types 2
  land_percent 40
}

/* deep water of 20 percent in 6 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 3
  land_percent 20
}

/* grass 3 of 2 percent in 16 clumps on grass 2 */
create_terrain GRASS3 {
  base_terrain GRASS2
  number_of_clumps 16
  spacing_to_other_terrain_types 1
  land_percent 2
  set_scale_by_size
}

/* dirt 3 of 1 percent in 24 clumps on grass 2 */
create_terrain DIRT3 {
  base_terrain GRASS2
  number_of_clumps 24
  spacing_to_other_terrain_types 1
  land_percent 1
  set_scale_by_size
}
```

---

### 127

> **They ask:** We build a map script together, part by part. The wish: Make me a map with forest of 9 percent in 12 clumps on grass and 1 transport ship for each player on beach, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: forest of 9 percent in 12 clumps on grass
> Ground: med water of 10 percent in 4 clumps on water, grass 3 of 9 percent in 20 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 4 deer for each player, 8 to 12 tiles from the town; 3 gold for each player; 2 stone for each player
> Far resources: 5 relics, at least 30 tiles from the towns
> Wild things: 1 transport ship for each player on beach; 4 groups of 8 forest trees for each player on grass 2; 30 pine trees, more on larger maps; 6 hawks, more on larger maps
>
> Already on the map: the ground is WATER, GRASS2, GRASS3.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: med water of 10 percent in 4 clumps on water, grass 3 of 9 percent in 20 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* med water of 10 percent in 4 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 4
  land_percent 10
  spacing_to_other_terrain_types 4
  set_scale_by_groups
}

/* grass 3 of 9 percent in 20 clumps on grass */
create_terrain GRASS3 {
  base_terrain GRASS
  land_percent 9
  number_of_clumps 20
  set_scale_by_groups
}
```

---

### 128

> **They ask:** We build a map script together, part by part. The wish: something with 4 gold for each player and pine forest of 4 percent in 8 clumps on grass
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere; one leaves land of 16 percent for every player; a forest land of 90 percent
> Heights: 10 hills of up to 4 steps on grass, more on larger maps
> Forests: pine forest of 4 percent in 8 clumps on grass
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers, 6 to 7 tiles from the town; one scout, 8 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
> Near resources: 2 groups of 2 sheep for each player, 4 deer for each player, 1 boar for each player, another 1 boar for each player, 6 berries for each player, 7 gold for each player
> Far resources: 4 gold for each player, 24 to 32 tiles from the town; 2 groups of 3 gold on grass, more on larger maps, at least 40 tiles from the towns; 3 stone on grass, more on larger maps, at least 40 tiles from the towns; 5 relics, at least 25 tiles from the towns
> Wild things: 2 pine trees for each player; 3 pine trees for each player; 30 pine trees, more on larger maps; 3 wolves, each apart, more on larger maps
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: pine forest of 4 percent in 8 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* pine forest of 4 percent in 8 clumps on grass */
create_terrain PINE_FOREST {
  base_terrain GRASS
  land_percent 4
  number_of_clumps 8
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 129

> **They ask:** We build a map script together, part by part. The wish: I would like 10 relics on dirt 3 and 6 macaw.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 3 stone for each player, 8 to 11 tiles from the town; 1 gold mine for each player on grass 3; 5 sheep, each apart for each player, 12 to 18 tiles from the town; 7 berries for each player, 7 to 9 tiles from the town; 4 deer for each player, 9 to 11 tiles from the town; 1 boar for each player, 7 to 13 tiles from the town
> Far resources: 10 relics on dirt 3, at least 10 tiles from the towns
> Wild things: 6 macaw; 27 grave on leaves, more on larger maps; 3 oak trees for each player
>
> Already on the map: the ground is not yet laid.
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 6 macaw; 27 grave on leaves, more on larger maps; 3 oak trees for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 6 macaw */
create_object MACAW {
  number_of_objects 6
}

/* 27 grave on leaves, more on larger maps */
create_object GRAVE {
  number_of_objects 27
  set_gaia_object_only
  set_scaling_to_map_size
  terrain_to_place_on LEAVES
  min_distance_group_placement 5
}

/* 3 oak trees for each player */
create_object OAKTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}
```

---

### 130

> **They ask:** We build a map script together, part by part. The wish: A map with 4 gold for each player and water everywhere.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; a grass 2 land of 30 percent as land 190
> Heights: a few gentle hills
> Forests: jungle of 10 percent in 9 clumps on grass, jungle of 2 percent in 3 clumps on grass 2
> Ground: med water of 30 percent in 12 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 10 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins the members of each team; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town
> Far resources: 4 gold for each player; 3 stone on land 190 on grass 2, more on larger maps; 3 gold in each of 2 groups on land 190 on grass 2, more on larger maps; 5 relics
> Wild things: 5 jungle trees, each apart on land 190 on grass 2, more on larger maps; 2 wolves for each player, 30 to 40 tiles from the town; 3 jungle trees for each player, 4 to 6 tiles from the town; 20 jungle trees on grass, more on larger maps, at least 10 tiles from the towns; 6 hawks, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is WATER, GRASS, GRASS2. Lands with numbers: 190.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: jungle of 10 percent in 9 clumps on grass, jungle of 2 percent in 3 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* jungle of 10 percent in 9 clumps on grass */
create_terrain JUNGLE {
  base_terrain GRASS
  land_percent 10
  number_of_clumps 9
  clumping_factor 25
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* jungle of 2 percent in 3 clumps on grass 2 */
create_terrain JUNGLE {
  base_terrain GRASS2
  land_percent 2
  number_of_clumps 3
  clumping_factor 25
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 131

> **They ask:** We build a map script together, part by part. The wish: I would like 4 hawks and 5 relics on grass.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 7 gold for each player, 5 stone for each player, 2 turkeys in each of 2 groups for each player, 6 berries for each player, 2 boars for each player, 4 deer for each player
> Far resources: 5 relics on grass
> Wild things: 4 hawks; 2 jaguars, more with more players, 30 to 40 tiles from the town; 2 palm forest trees for each player, 4 to 5 tiles from the town; 3 palm forest trees for each player, 6 to 8 tiles from the town; 100 snapper, more on larger maps; 100 shore fish, more on larger maps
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics on grass
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 5 relics on grass */
create_object RELIC {
  number_of_objects 5
  min_distance_to_players 25
  temp_min_distance_group_placement 20
  terrain_to_place_on GRASS
}
```

---

### 132

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 4 gold for each player and 2 palm trees for each player, please.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: med water of 2 percent in 3 clumps on water, deep water of 1 percent in 6 clumps on med water
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* med water of 2 percent in 3 clumps on water */
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 3
  spacing_to_other_terrain_types 2
  land_percent 2
}

/* deep water of 1 percent in 6 clumps on med water */
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  number_of_clumps 6
  spacing_to_other_terrain_types 3
  land_percent 1
}
```

---

### 133

> **They ask:** We build a map script together, part by part. The wish: I would like water everywhere and 1 transport ship for each player.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: water everywhere; a med water land of 5 tiles at 58 100; a med water land of 5 tiles at 60 100; a med water land of 5 tiles at 61 99; a med water land of 5 tiles at 63 99
> Heights: a few gentle hills
> Forests: woods in clumps, away from the towns
> Ground: water of 30 percent in 99 clumps on med water, med water of 10 percent in 99 clumps on water, another med water of 10 percent in 99 clumps on water, another med water of 10 percent in 99 clumps on water, water of 10 percent in 99 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: 1 transport ship for each player
>
> Already on the map: the ground is WATER, MED_WATER, DEEP_WATER, LEAVES, DESERT, SNOW, DIRT3.
>
> The words of `<OBJECTS_GENERATION>`:
> - `create_object` may hold: number_of_objects N; number_of_groups N; group_variance N; group_placement_radius N; set_tight_grouping; set_loose_grouping; set_scaling_to_map_size; set_scaling_to_player_number; set_place_for_every_player; place_on_specific_land_id N; set_gaia_object_only; min_distance_to_players N; max_distance_to_players N; terrain_to_place_on TYPE; max_distance_to_other_zones N; min_distance_group_placement N; temp_min_distance_group_placement N; find_closest
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> create_object SHORE_FISH {
> 	number_of_objects 19
> 	temp_min_distance_group_placement 3
> 	set_gaia_object_only
> 	set_scaling_to_map_size
> }
> ```
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 1 transport ship for each player
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 transport ship for each player */
create_object TRANSPORT_SHIP {
  set_place_for_every_player
  max_distance_to_players 15
  find_closest
  avoid_forest_zone 3
  min_distance_to_map_edge 1
}
```

---

### 134

> **They ask:** We build a map script together, part by part. The wish: I would like palm desert of 18 percent in 100 clumps on desert and water everywhere.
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
> Already on the map: the ground is WATER, GRASS2, DESERT, PALM_DESERT, MED_WATER, DEEP_WATER.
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
> 	number_of_groups 10
> 	set_scaling_to_map_size
> 	set_gaia_object_only
> 	temp_min_distance_group_placement 5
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
>
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 3 groups of 5 oak trees for each player; 1 dorado, more on larger maps; 1 tuna, more on larger maps; 1 snapper, more on larger maps; 25 shore fish, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 3 groups of 5 oak trees for each player */
create_object OAKTREE {
  number_of_objects 5
  number_of_groups 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 22
  min_distance_group_placement 2
}

/* 1 dorado, more on larger maps */
create_object DORADO {
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 4
}

/* 1 tuna, more on larger maps */
create_object TUNA {
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 4
}

/* 1 snapper, more on larger maps */
create_object SNAPPER {
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
  min_distance_group_placement 4
}

/* 25 shore fish, more on larger maps */
create_object SHORE_FISH {
  number_of_objects 25
  set_scaling_to_map_size
  min_distance_group_placement 5
  set_gaia_object_only
}
```

---

[Next page](part_v3_10.md)
