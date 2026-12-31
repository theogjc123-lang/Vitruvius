# The workshop: from the plan to a part of the map, page 20 of 28

### 255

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
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map ES@Moats_v2:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
> replace_terrain MED_WATER     GRASS
> replace_terrain BEACH     	GRASS
> terrain_cost    MED_WATER     2
> terrain_cost    BEACH		2
> terrain_size    MED_WATER     3       0
> terrain_size    BEACH		3       0
> }
> ```
> From the map SYNC_Rooster:
> ```rms
> <CONNECTION_GENERATION>
>
> create_connect_all_players_land
> {
> replace_terrain WATER GRASS2
> replace_terrain MED_WATER GRASS2
> replace_terrain DEEP_WATER GRASS2
> replace_terrain BEACH GRASS2
> terrain_cost WATER 7
> terrain_cost MED_WATER 9
> terrain_cost DEEP_WATER 15
> terrain_cost GRASS 2
> terrain_cost FOREST 7
> terrain_cost PINE_FOREST 7
> terrain_cost BEACH 7
> terrain_size WATER 5 0
> terrain_size MED_WATER 8 0
> terrain_size DEEP_WATER 8 0
> terrain_size GRASS 0 0
> terrain_size FOREST 0 0
> terrain_size PINE_FOREST 0 0
> }
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all players; on it med water becomes grass, beach becomes grass
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all players; on it med water becomes grass, beach becomes grass */
create_connect_all_players_land {
  replace_terrain MED_WATER GRASS
  replace_terrain BEACH GRASS
  terrain_cost MED_WATER 2
  terrain_cost BEACH 2
  terrain_size MED_WATER 3 0
  terrain_size BEACH 3 0
}
```

---

### 256

> **They ask:** We build a map script together, part by part. The wish: A map with 5 relics and 4 groups of 7 forest trees for each player on grass 2.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: a few gentle hills
> Forests: forest of 8 percent in 11 clumps on grass
> Ground: grass 3 of 9 percent in 20 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: 4 deer for each player, 3 gold for each player, 2 stone for each player
> Far resources: 5 relics, at least 20 tiles from the towns
> Wild things: 4 groups of 7 forest trees for each player on grass 2; 1 transport ship for each player on beach; 35 shore fish, more on larger maps; 30 tuna on med water, more on larger maps
>
> Already on the map: the ground is WATER, GRASS2, GRASS3, MED_WATER, GRASS, FOREST.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: grass 3 of 9 percent in 20 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* grass 3 of 9 percent in 20 clumps on grass */
create_terrain GRASS3 {
  base_terrain GRASS
  land_percent 9
  number_of_clumps 20
  set_scale_by_groups
}
```

---

### 257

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
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map Rivers:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
>   replace_terrain WATER         SHALLOW
>   replace_terrain MED_WATER     SHALLOW
>   replace_terrain DEEP_WATER    SHALLOW
>   terrain_cost    WATER         7
>   terrain_cost    MED_WATER     9
>   terrain_cost    DEEP_WATER    15
>   terrain_cost    FOREST        7
>   terrain_cost    BAMBOO        7
>   terrain_cost    PALM_DESERT   7
>   terrain_cost    SHALLOW       3
>   terrain_cost    DESERT        1
>   terrain_cost    DIRT          1
>   terrain_cost    DIRT          2
>   terrain_cost    DIRT          3
>   terrain_cost    GRASS         2
>   terrain_cost    BEACH         7
>   terrain_size    WATER         3       1
>   terrain_size    MED_WATER     3       1
>   terrain_size    DEEP_WATER    3       1
>   terrain_size    GRASS         0       0
>   terrain_size    FOREST        0       0
>   terrain_size    BAMBOO        0       0
>   terrain_size    PALM_DESERT   0       0
>   terrain_size    DESERT        0       0
> }
> ```
> From the map SY_Caribbean_v2:
> ```rms
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
> start_random
> percent_chance 35
>   replace_terrain WATER SHALLOW
>   replace_terrain MED_WATER SHALLOW
>   replace_terrain DEEP_WATER SHALLOW
>   replace_terrain BEACH SHALLOW
> percent_chance 65
> end_random
>   terrain_cost WATER 4
>   terrain_cost MED_WATER 7
>   terrain_cost DEEP_WATER 12
>   terrain_cost PALM_DESERT 7
>   terrain_cost JUNGLE 7
>   terrain_cost BEACH 4
>   terrain_size WATER 4 1
>   terrain_size MED_WATER 3 1
>   terrain_size DEEP_WATER 3 1
>   terrain_size BEACH 3 1
>   terrain_size GRASS 0 0
>   terrain_size DESERT 0 0
>   terrain_size PALM_DESERT 0 0
>   terrain_size JUNGLE 0 0
> }
>
> /* End of Engine. */
>
> /* End */
> ```
>
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all lands; on it water becomes shallow, med water becomes shallow, deep water becomes shallow */
create_connect_all_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost GRASS 2
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost BEACH 7
  terrain_size WATER 4 1
  terrain_size MED_WATER 4 1
  terrain_size DEEP_WATER 4 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

---

### 258

> **They ask:** We build a map script together, part by part. The wish: Make me a map with snow forest of 25 tiles in 2 clumps on dirt snow and 24 hills of up to 3 steps on grass snow, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 24 hills of up to 3 steps on grass snow, more on larger maps
> Forests: snow forest of 25 tiles in 2 clumps on dirt snow, snow forest of 15 percent in 16 clumps on grass snow
> Ground: snow of 50 percent in 32 clumps on grass snow
> Roads and fords: all players can reach each other
> Town: one Town Center; one scout, 7 to 9 tiles from the town; the usual villagers; 4 sheep for each player, 10 to 12 tiles from the town
> Near resources: 7 gold for each player, 12 to 16 tiles from the town; 2 groups of 2 sheep for each player, 14 to 30 tiles from the town; 2 boars for each player, 16 to 22 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 4 deer for each player, 14 to 30 tiles from the town
> Far resources: 4 gold for each player; 10 relics on dirt snow, more on larger maps
> Wild things: 4 wolves for each player, 2 snow pine trees for each player, 3 snow pine trees for each player, 100 shore fish
>
> Already on the map: the ground is SNOW, GRASS_SNOW, ICE.
>
> The words of `<ELEVATION_GENERATION>`:
> - `create_elevation` may hold: base_terrain TYPE; number_of_clumps N; set_scale_by_size; set_scale_by_groups; spacing N; enable_balanced_elevation
>
> Examples from real maps. Learn the form; the choice must fit the plan:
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
> Now write part 3 of 10 and nothing else: the hills, with `create_elevation`. The plan says: 24 hills of up to 3 steps on grass snow, more on larger maps
>
> Give one ```rms block that begins with `<ELEVATION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* hills behind the towns */`. No words outside the block.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
/* 24 hills of up to 3 steps on grass snow, more on larger maps */
create_elevation 3 {
  number_of_tiles 2500
  number_of_clumps 24
  base_terrain GRASS_SNOW
  set_scale_by_groups
}
```

---

### 259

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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: jungle of 30 percent in 30 clumps on grass 3, jungle of 1 percent in 20 clumps on grass 3
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* jungle of 30 percent in 30 clumps on grass 3 */
create_terrain JUNGLE {
  base_terrain GRASS3
  spacing_to_other_terrain_types 5
  land_percent 30
  number_of_clumps 30
  set_avoid_player_start_areas
}

/* jungle of 1 percent in 20 clumps on grass 3 */
create_terrain JUNGLE {
  base_terrain GRASS3
  spacing_to_other_terrain_types 5
  land_percent 1
  number_of_clumps 20
  set_avoid_player_start_areas
}
```

---

### 260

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
> Already on the map: the ground is GRASS, LEAVES, FOREST, PINE_FOREST.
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
> Now write part 5 of 10 and nothing else: the ground that gives the map its look: three to five `create_terrain` that lay patches of other soil, and ponds if the plan has them. No forests. The plan says: grass 3 of 6 percent in 8 clumps on grass, dirt 3 of 5 percent in 24 clumps on leaves, grass of 2 percent in 30 clumps on leaves
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* bare earth */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* grass 3 of 6 percent in 8 clumps on grass */
create_terrain GRASS3 {
  base_terrain GRASS
  number_of_clumps 8
  spacing_to_other_terrain_types 0
  land_percent 6
  set_scale_by_size
}

/* dirt 3 of 5 percent in 24 clumps on leaves */
create_terrain DIRT3 {
  base_terrain LEAVES
  number_of_clumps 24
  spacing_to_other_terrain_types 0
  land_percent 5
  set_scale_by_size
}

/* grass of 2 percent in 30 clumps on leaves */
create_terrain GRASS {
  base_terrain LEAVES
  number_of_clumps 30
  spacing_to_other_terrain_types 0
  land_percent 2
  set_scale_by_size
}
```

---

### 261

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
> The words of `<CONNECTION_GENERATION>`:
> - `create_connect_all_players_land` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_teams_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
> - `create_connect_all_lands` may hold: default_terrain_replacement TYPE; replace_terrain TYPE TYPE; terrain_cost TYPE F; terrain_size TYPE N N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map WiC_Land_Nomad:
> ```rms
> <CONNECTION_GENERATION>
>
> create_connect_all_players_land /* or create_connect_teams_lands or create_connect_all_lands */
> {
>      replace_terrain WATER SHALLOW
>      replace_terrain MED_WATER SHALLOW
>      replace_terrain DEEP_WATER SHALLOW
>
>      terrain_cost    WATER     7
>      terrain_cost    MED_WATER     9
>      terrain_cost    DEEP_WATER    15
>
>      terrain_size    SHALLOW         3       1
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
> Now write part 6 of 10 and nothing else: one connection command that lets the players reach each other, with `replace_terrain` for the water or the forest in its way. The plan says: a way that joins all players; on it water becomes shallow
>
> Give one ```rms block that begins with `<CONNECTION_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the way between the towns */`. No words outside the block.

**Vitruvius:** ```rms
<CONNECTION_GENERATION>
/* a way that joins all players; on it water becomes shallow */
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  terrain_cost WATER 4
  terrain_cost MED_WATER 2
  terrain_size WATER 3 1
  terrain_size MED_WATER 1 1
  terrain_cost GRASS 2
  terrain_cost FOREST 7
  terrain_cost BEACH 4
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
}
```

---

### 262

> **They ask:** We build a map script together, part by part. The wish: Make me a map with 100 hills of up to 7 steps and forest of 9 percent in 11 clumps on dirt, please.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: grass everywhere, one land for each player
> Heights: 100 hills of up to 7 steps, more on larger maps
> Forests: forest of 9 percent in 11 clumps on dirt, jungle of 2 percent in 6 clumps on dirt
> Ground: dirt 2 of 7 percent in 18 clumps on dirt, dirt 3 of 5 percent in 25 clumps on dirt
> Roads and fords: all players can reach each other
> Town: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
> Near resources: 2 groups of 3 stone for each player, 14 to 19 tiles from the town; 4 gold for each player, 12 to 16 tiles from the town; 2 sheep in each of 2 groups for each player, 14 to 23 tiles from the town; 6 berries for each player, 10 to 12 tiles from the town; 2 boars, each apart for each player, 16 to 20 tiles from the town; 4 deer for each player, 18 to 24 tiles from the town
> Far resources: more gold and stone, and five relics
> Wild things: 2 jungle trees for each player, 5 to 7 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town
>
> Already on the map: the ground is DIRT, LEAVES, DESERT, FOREST, JUNGLE, DIRT2, DIRT3.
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
> Now write part 7 of 10 and nothing else: what every player begins with: TOWN_CENTER, VILLAGER, SCOUT, then SHEEP near the town. The plan says: one Town Center; the usual villagers; one scout, 7 to 9 tiles from the town; 4 sheep for each player, 9 to 10 tiles from the town
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the Town Center */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* one Town Center */
create_object TOWN_CENTER {
  set_place_for_every_player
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
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}

/* 4 sheep for each player, 9 to 10 tiles from the town */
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

### 263

> **They ask:** We build a map script together, part by part. The wish: All the gold in one spot in the middle and wolves guarding it. Greedy map.
>
> The plan:
> Theme: One hoard of gold, guarded by wolves
> Players: in a circle
> Lands: grass everywhere; a dirt land of 85 percent; a dirt land of 5 percent as land 22; one grass land of 50 percent for each player
> Heights: 14 hills of up to 5 steps, more on larger maps; 14 hills of up to 7 steps, more on larger maps
> Forests: forest of 12 percent in 10 clumps on grass, forest of 5 percent in 20 clumps on grass
> Ground: water of 1 percent in 4 clumps on grass, med water of 1 percent in 4 clumps on water, desert of 8 percent in 24 clumps on dirt, grass 3 of 2 percent in 24 clumps on grass
> Roads and fords: all players can reach each other
> Town: one Town Center, the usual villagers, one scout, 4 sheep for each player
> Near resources: 4 deer for each player on grass, 14 to 19 tiles from the town; 6 deer for each player, at least 19 tiles from the towns; 2 groups of 2 sheep for each player, 12 to 30 tiles from the town; 1 boar for each player, 16 to 22 tiles from the town; 4 gold for each player on grass, 12 to 16 tiles from the town; 5 stone for each player on grass, 14 to 18 tiles from the town
> Far resources: 12 gold in each of 6 groups on land 22 on dirt, 5 relics
> Wild things: 4 wolves in each of 4 groups on dirt, at least 25 tiles from the towns; 2 wolves for each player, 30 to 40 tiles from the town; 30 oak trees, more on larger maps, at least 8 tiles from the towns; 14 skeleton on dirt, more on larger maps; 2 oak trees for each player, 4 to 5 tiles from the town; 3 oak trees for each player, 6 to 8 tiles from the town
>
> Already on the map: the ground is GRASS, DIRT. Lands with numbers: 22.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: forest of 12 percent in 10 clumps on grass, forest of 5 percent in 20 clumps on grass
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* forest of 12 percent in 10 clumps on grass */
create_terrain FOREST {
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 12
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}

/* forest of 5 percent in 20 clumps on grass */
create_terrain FOREST {
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 5
  number_of_clumps 20
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 264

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
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map SYNC_Ghost_Lake:
> ```rms
> <LAND_GENERATION>
>
> base_terrain SNOW
>
> create_player_lands
> {
> terrain_type SNOW
> land_percent 30
> base_size 12
> other_zone_avoidance_distance 10
> zone 1
> }
>
> create_land
> {
> terrain_type ICE
> land_percent 60
> left_border 18
> right_border 18
> top_border 18
> bottom_border 18
> other_zone_avoidance_distance 5
> zone 16
> }
> ```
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
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: snow everywhere; a ice land of 80 percent; one snow land of 30 percent for each player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* snow everywhere */
base_terrain SNOW

/* a ice land of 80 percent */
create_land {
  terrain_type ICE
  land_percent 80
  left_border 15
  right_border 20
  top_border 15
  bottom_border 20
  border_fuzziness 40
  other_zone_avoidance_distance 2
  zone 16
}

/* one snow land of 30 percent for each player */
create_player_lands {
  terrain_type SNOW
  land_percent 30
  base_size 7
  zone 1
  other_zone_avoidance_distance 5
  border_fuzziness 10
}
```

---

### 265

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
> ```rms
> create_object CYPRESS_TREE {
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
> Now write part 10 of 10 and nothing else: beasts, fish if there is water, and what is only for the eye: WOLF, birds, plants, rocks. The plan says: 1 barracks for each player; 3 snowpine trees for each player; 30 snowpine trees, more on larger maps; 2 wolves for each player; 6 hawks, more on larger maps; 2 dorado, more on larger maps
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* wolves */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 1 barracks for each player */
create_object BARRACKS {
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 14
}

/* 3 snowpine trees for each player */
create_object SNOWPINETREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 10
  min_distance_group_placement 2
}

/* 30 snowpine trees, more on larger maps */
create_object SNOWPINETREE {
  number_of_objects 30
  set_gaia_object_only
  set_scaling_to_map_size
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

/* 6 hawks, more on larger maps */
create_object HAWK {
  number_of_objects 6
  set_scaling_to_map_size
}

/* 2 dorado, more on larger maps */
create_object DORADO {
  number_of_objects 2
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
}
```

---

### 266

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
> create_object STONE {
> 	number_of_objects 4
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 23
> 	max_distance_to_players 27
> 	set_circular_placement
> 	min_distance_group_placement 4
> 	avoid_forest_zone 2
> 	terrain_to_place_on GRASS
> 	ignore_terrain_restrictions
> 	find_closest_to_map_edge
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
> 	place_on_specific_land_id 1
> 	find_closest
> }
> ```
>
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 5 relics, each apart, at least 25 tiles from the towns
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
  min_distance_group_placement 20
}
```

---

### 267

> **They ask:** We build a map script together, part by part. The wish: Can you make a forest map where every tree is dead? Somewhere between Black Forest and Sherwood.
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: leaves everywhere; one dirt 2 land of 29 percent for every player
> Heights: 16 hills of up to 3 steps, more on larger maps; 10 hills of up to 5 steps, more on larger maps; 8 hills of up to 7 steps, more on larger maps
> Forests: woods in clumps, away from the towns
> Ground: dirt 3 of 7 percent in 14 clumps on dirt 2, leaves of 7 percent in 14 clumps on dirt 2, dirt 3 of 4 percent in 30 clumps on leaves, dirt 2 of 8 percent in 30 clumps on leaves, dirt 2 of 6 percent in 30 clumps on leaves
> Roads and fords: a way that joins all players; on it leaves becomes dirt 2
> Town: one Town Center; the usual villagers, 5 to 7 tiles from the town; one scout, 6 to 8 tiles from the town; 4 goats for each player, 7 to 9 tiles from the town
> Near resources: 5 berries for each player, 8 to 10 tiles from the town; 7 gold for each player, 12 to 16 tiles from the town; 5 stone for each player, 14 to 18 tiles from the town; 2 groups of 2 goats for each player, 17 to 22 tiles from the town; 2 boars, each apart for each player, 16 to 22 tiles from the town
> Far resources: 3 groups of 4 gold for each player, 25 to 35 tiles from the town; 5 relics, at least 27 tiles from the towns
> Wild things: 10 dead trees in each of 50 groups on leaves, more on larger maps, at least 9 tiles from the towns; 10 tree g in each of 50 groups on leaves, more on larger maps, at least 9 tiles from the towns; 3 tree f for each player, 3 to 9 tiles from the town; 3 tree i for each player, 3 to 9 tiles from the town; 4 wolves for each player, 30 to 40 tiles from the town; 8 wolves, each apart, more on larger maps, at least 40 tiles from the towns
>
> Already on the map: the ground is LEAVES, DIRT2, DIRT3.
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
> Now write part 9 of 10 and nothing else: what lies far from the towns and must be fought for: more GOLD and STONE with `number_of_groups` and `min_distance_to_players`, and RELIC. The plan says: 3 groups of 4 gold for each player, 25 to 35 tiles from the town; 5 relics, at least 27 tiles from the towns
>
> Give one ```rms block that begins with `<OBJECTS_GENERATION>`, with a short remark above each command that says what it is for, such as `/* gold worth fighting for */`. No words outside the block.

**Vitruvius:** ```rms
<OBJECTS_GENERATION>
/* 3 groups of 4 gold for each player, 25 to 35 tiles from the town */
create_object GOLD {
  number_of_groups 3
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 35
  set_circular_placement
  min_distance_group_placement 4
  temp_min_distance_group_placement 14
}

/* 5 relics, at least 27 tiles from the towns */
create_object RELIC {
  max_distance_to_other_zones 2
  min_distance_to_players 27
  set_circular_placement
  min_distance_group_placement 1
  number_of_objects 5
  temp_min_distance_group_placement 38
}
```

---

### 268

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
> Already on the map: the ground is GRASS2, GRASS, LEAVES.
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
> Now write part 4 of 10 and nothing else: the forests, with two or three `create_terrain` of forest: great woods first, then small groves. The plan says: forest of 7 percent in 25 clumps on grass 2
>
> Give one ```rms block that begins with `<TERRAIN_GENERATION>`, with a short remark above each command that says what it is for, such as `/* the great wood */`. No words outside the block.

**Vitruvius:** ```rms
<TERRAIN_GENERATION>
/* forest of 7 percent in 25 clumps on grass 2 */
create_terrain FOREST {
  base_terrain GRASS2
  land_percent 7
  number_of_clumps 25
  set_scale_by_groups
  set_avoid_player_start_areas 20
}
```

---

### 269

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

[Next page](part_v1_21.md)
