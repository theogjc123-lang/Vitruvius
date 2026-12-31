# The giant workshop: one layout's part of a real map pack, page 7 of 7

### 83

> **They ask:** We build a map script together, part by part. The wish: Every kind of land in one map, and gold in different places each time.
> This layout is Mediterranean: dirt everywhere; a water land of 80 percent; one dirt land of 25 percent for every player
>
> The plan:
> Theme: Mediterranean
> Players: in a circle
> Lands: dirt everywhere; a water land of 80 percent; one dirt land of 25 percent for every player
> Heights: 14 hills of up to 7 steps on dirt, more on larger maps
> Forests: palm desert of 9 percent in 12 clumps on dirt, forest of 1 percent in 3 clumps on grass
> Ground: med water of 40 percent in 3 clumps on water, deep water of 5 percent in 6 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water, water of 1 percent in 30 clumps on med water
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 2 groups of 3 sheep for each player, at least 35 tiles from the towns; 4 deer for each player, 19 to 22 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town
> Far resources: 4 gold for each player, 3 gold in each of 3 groups, 4 stone in each of 2 groups, 5 relics
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 2 wolves, each apart, more on larger maps, 40 to 120 tiles from the town; 30 palm trees, more on larger maps, at least 8 tiles from the towns; 15 dorado, more on larger maps; 10 snapper, more on larger maps; 25 shore fish, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map CM_Acropolis:
> ```rms
> <LAND_GENERATION>
>
> /* The map is first covered with the base terrain before other lands are placed */
> base_terrain GRASS
>
>
> /* The lands that the players will start on */
> create_player_lands
> {
>      terrain_type GRASS
>
>      /* The percentage of lands taken by ALL the players.
>         Each player will get an equal portion of the percentage. */
>      land_percent 50
>
>      /* The base size will create a minimum land area for each player. */
>      base_size 15
>
>      /* The fuzziness, or raggedness of the edges. 20 is normal. */
>      border_fuzziness 20
>
>      /* The clumping factor determines how round or stringy the land will be. 20 is normal.
>         Low numbers will be stringy, high numbers will make more round-square shapes. */
>      clumping_factor 25
>
>      /* The players can be in their own zones or they can share zones. */
>      /* no zone given, each player in seperate zone */
>
>      /* The distance to separate player zones from each other. */
>      other_zone_avoidance_distance 5
> }
>
>
> /* **************************************** */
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: dirt everywhere; a water land of 80 percent; one dirt land of 25 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* dirt everywhere */
base_terrain DIRT

/* a water land of 80 percent */
create_land {
  terrain_type WATER
  land_percent 80
  left_border 20
  right_border 20
  top_border 20
  bottom_border 20
  border_fuzziness 10
  other_zone_avoidance_distance 2
  zone 16
}

/* one dirt land of 25 percent for every player */
create_player_lands {
  terrain_type DIRT
  land_percent 25
  base_size 7
  left_border 1
  right_border 1
  top_border 1
  bottom_border 1
  zone 1
  other_zone_avoidance_distance 5
  border_fuzziness 3
}
```

---

### 84

> **They ask:** We build a map script together, part by part. The wish: All the water you have, in one file.
> This layout is Teamislands: water everywhere; one snow land of 45 percent for every player
>
> The plan:
> Theme: Teamislands
> Players: in a circle
> Lands: water everywhere; one snow land of 45 percent for every player
> Heights: 14 hills of up to 7 steps on snow, more on larger maps; 15 hills of up to 7 steps on water, more on larger maps; 14 hills of up to 7 steps on grass 2, more on larger maps
> Forests: snow forest of 8 percent in 8 clumps on snow
> Ground: med water of 40 percent in 10 clumps on water, med water of 1 percent in 30 clumps on water, deep water of 20 percent in 8 clumps on med water, deep water of 1 percent in 30 clumps on med water, med water of 1 percent in 30 clumps on deep water
> Roads and fords: a way that joins all lands; on it leaves becomes water, pine forest becomes water
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 6 berries for each player, 10 to 12 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 30 tiles from the town; 3 deer for each player, 23 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town
> Far resources: 4 gold for each player, 25 to 35 tiles from the town; 3 gold in each of 3 groups, at least 40 tiles from the towns; 4 stone in each of 2 groups, at least 40 tiles from the towns; 4 relics, each apart, at least 25 tiles from the towns
> Wild things: 2 wolves for each player, 30 to 40 tiles from the town; 2 snowpine trees for each player, 4 to 5 tiles from the town; 3 snowpine trees for each player, 6 to 8 tiles from the town; 3 groups of 2 wolves, more on larger maps, 40 to 120 tiles from the town; 20 snowpine trees, more on larger maps, at least 8 tiles from the towns; 13 dorado, more on larger maps
>
> Already on the map: the ground is WATER, SNOW, MED_WATER, DEEP_WATER.
>
> The words of `<TERRAIN_GENERATION>`:
> - `create_terrain` may hold: base_terrain TYPE; beach_terrain TYPE; spacing_to_other_terrain_types N; spacing_to_specific_terrain TYPE N; set_flat_terrain_only; land_percent %; number_of_clumps N; clumping_factor N; set_scale_by_size; set_scale_by_groups; set_avoid_player_start_areas N; height_limits N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> create_terrain DLC_FORESTDEAD {
> 	base_terrain SNOW
> 	land_percent 10
> 	number_of_clumps 20
> 	terrain_mask 2
> 	set_scale_by_groups
> 	spacing_to_other_terrain_types 0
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
>
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: snow forest of 8 percent in 8 clumps on snow
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* snow forest of 8 percent in 8 clumps on snow */
create_terrain SNOW_FOREST {
  base_terrain SNOW
  spacing_to_other_terrain_types 5
  land_percent 8
  number_of_clumps 8
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 85

> **They ask:** We build a map script together, part by part. The wish: We are a small league and want all our maps in one, so nobody knows what comes.
> This layout is Sand Maze: grass 2 everywhere; a water land of 85 percent; one grass 2 land of 50 percent for every player
>
> The plan:
> Theme: Sand Maze
> Players: in a circle
> Lands: grass 2 everywhere; a water land of 85 percent; one grass 2 land of 50 percent for every player
> Heights: a few gentle hills
> Forests: pine forest of 9 percent in 12 clumps on grass 2, forest of 1 percent in 3 clumps on grass
> Ground: med water of 40 percent in 3 clumps on water, deep water of 25 percent in 6 clumps on med water, med water of 1 percent in 6 clumps on deep water, grass 3 of 6 percent in 8 clumps on grass 2, dirt 3 of 2 percent in 24 clumps on grass 2
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 11 tiles from the town
> Near resources: 4 deer for each player, 2 groups of 2 sheep for each player, 1 boar for each player, 7 gold for each player, 5 stone for each player, 6 berries for each player
> Far resources: 6 relics, each apart, at least 25 tiles from the towns; 4 gold for each player, 25 to 35 tiles from the town; 3 groups of 3 gold, at least 40 tiles from the towns; 2 groups of 4 stone, at least 40 tiles from the towns
> Wild things: 5 dorado, more on larger maps; 5 tuna, more on larger maps; 5 snapper, more on larger maps; 3 marlin 2, more on larger maps; 25 shore fish, more on larger maps; 4 hawks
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
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: grass 2 everywhere; a water land of 85 percent; one grass 2 land of 50 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* grass 2 everywhere */
base_terrain GRASS2

/* a water land of 85 percent */
create_land {
  terrain_type WATER
  land_percent 85
  left_border 10
  right_border 10
  top_border 10
  bottom_border 10
  border_fuzziness 40
  zone 16
}

/* one grass 2 land of 50 percent for every player */
create_player_lands {
  terrain_type GRASS2
  land_percent 50
  base_size 9
  other_zone_avoidance_distance 7
  set_zone_by_team
}
```

---

[Back to the list](README.md)
