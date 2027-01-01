# Bug and cure: real maps, broken and mended, page 22 of 34

### 618

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object WILD_CAMEL
> {
>   number_of_objects 6
>   number_of_groups 2
>   group_variance 2
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DIRT2
>   temp_min_distance_group_placement 20
>   set_loose_grouping
> }
>
> create_object OUTLAW
> {
>   number_of_objects 6
>   number_of_groups 2
>   group_variance 2
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_to_players 35
>    set_circular_placement
>   temp_min_distance_group_placement 35
>   set_loose_grouping
>   set_tight_grouping
> }
>
> create_object BROKEN_CART
> {
>   number_of_objects 4
>   set_scaling_to_map_size
>   terrain_to_place_on GRASS
>   temp_min_distance_group_placement 18
> }
>
> create_object ROCK
> {
>   number_of_objects 3
>   number_of_groups 4
>   group_variance 2
>   set_scaling_to_map_size
>   terrain_to_place_on GRASS
>   min_distance_group_placement 10
>   set_tight_grouping
> }
>
> create_object PLANT
> {
>   number_of_objects 5
>   number_of_groups 350
>   group_variance 4
>   set_scaling_to_map_size
>   terrain_to_place_on GRASS
>   temp_min_distance_group_placement 4
>   set_loose_grouping
> }
>
> create_object PLANT
> {
>   number_of_objects 5
>   number_of_groups 250
>   group_variance 4
>   set_scaling_to_map_size
>   terrain_to_place_on LEAVES
>   temp_min_distance_group_placement 4
>   set_loose_grouping
> }
>
> create_object PLANT
> {
>   number_of_objects 5
>   number_of_groups 150
>   group_variance 4
>   set_scaling_to_map_size
>   terrain_to_place_on SHALLOW
>   temp_min_distance_group_placement 4
>   set_loose_grouping
> }
>
> create_object PLANT
> {
>   number_of_objects 5
>   number_of_groups 50
>   group_variance 4
>   set_scaling_to_map_size
>   terrain_to_place_on GRASS2
>   temp_min_distance_group_placement 4
>   set_loose_grouping
> }
> ```

**Vitruvius:** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

Put this in its place:

```rms
create_object OUTLAW
{
  number_of_objects 6
  number_of_groups 2
  group_variance 2
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 35
   set_circular_placement
  temp_min_distance_group_placement 35
  set_loose_grouping
}
```

I found nothing else wrong in what you sent. I take for granted that `WILD_CAMEL` is defined in a part you did not send.

---

### 619

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 7
>   max_distance_to_players 8
>   set_circular_placement
>   resource_delta -700
> }
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_scaling_to_map_size
>   min_distance_to_players 8
>   max_distance_to_players 9
>   set_circular_placement
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 10
>   max_distance_to_players 9
>   set_circular_placement
>   resource_delta 50
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** For things that belong to nobody, such as STONE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

```rms
create_object STONE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
  max_distance_to_players 9
  set_circular_placement
  resource_delta -250
}
```

**2.** In `create_object REED_TREE` the least distance, 10, is greater than the greatest, 9. The game finds no such place and lays nothing, without a word.

```rms
create_object REED_TREE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 9
  max_distance_to_players 10
  set_circular_placement
  resource_delta 50
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 620

> **They ask:** My comments seem to do things. Can that be?
>
> ```rms
> <OBJECTS_GENERATION>
> /*outside */
> create_object DLC_BOULDER_A {
>   number_of_objects 25
>   terrain_to_place_on DLC_CRACKED
>   set_scaling_to_map_size
>   actor_area 3333
>   actor_area_radius 2
> }
> create_object DLC_BOULDER_B {
>   number_of_objects 15
>   terrain_to_place_on DLC_CRACKED
>   set_scaling_to_map_size
>   actor_area 3333
>   actor_area_radius 2
> }
> create_object DLC_BOULDER_C {
>   number_of_objects 10
>   terrain_to_place_on BEACH
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 3
>   actor_area 3333
>   actor_area_radius 2
> }
> create_object DLC_BOULDER_B {
>   number_of_objects 5
>   terrain_to_place_on BEACH
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 2
>   actor_area 3333
>   actor_area_radius 2
> }
> create_object ROCK_2 {
>   number_of_objects 30
>   terrain_to_place_on BEACH
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 1
>   actor_area 3333
>   actor_area_radius 2
> }
> create_object DLC_BOULDER_A {
>   number_of_objects 9320
>   terrain_to_place_on BEACH
>   set_scaling_to_map_size
>   actor_area 3333
>   actor_area_radius 2
> }
>
> create_object RELIC
> {
>   if TINY_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 35
>   elseif SMALL_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 38
>   elseif MEDIUM_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 38
>   elseif LARGE_MAP
>     number_of_objects 7
>     temp_min_distance_group_placement 48
>   elseif HUGE_MAP
>     number_of_objects 8
>     temp_min_distance_group_placement 52
>   else
>     number_of_objects 999
>     temp_min_distance_group_placement 52
>   endif
>   min_distance_to_players 25
>   set_circular_placement
>   avoid_forest_zone 2
>   min_distance_group_placement 1
>   avoid_actor_area 3333
>   terrain_to_place_on DLC_CRACKED
> }
>
> create_object WOLF {
>   number_of_groups 2
>   set_gaia_object_only
>   set_scaling_to_player_number
>   min_distance_to_players 25
>   set_circular_placement
>   temp_min_distance_group_placement 18
>   terrain_to_place_on DLC_CRACKED
>   min_distance_group_placement 1
>   actor_area 67
>   actor_area_radius 18
> }
>
> create_object JAGUAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_scaling_to_player_number
>   min_distance_to_players 25
>   set_circular_placement
>   temp_min_distance_group_placement 18
>   terrain_to_place_on DLC_CRACKED
>   min_distance_group_placement 1
>   avoid_actor_area 67
> }
>
> create_object DLC_IBEX {
>   number_of_groups 3
>   set_gaia_object_only
>   set_scaling_to_player_number
>   min_distance_to_players 25
>   set_circular_placement
>   temp_min_distance_group_placement 15
>   terrain_to_place_on DLC_CRACKED
>   min_distance_group_placement 2
> }
>
> create_object DLC_VULTURE {
>   number_of_objects 4
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

Mended:

```rms
/* outside */
```

I found nothing else wrong in what you sent. I take for granted that `ROCK_2` is defined in a part you did not send.

---

### 621

> **They ask:** I get the wrong case on some settings.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_SAVANNAH
> {
>   base_terrain                   DLC_DIRT4
>   land_percent      100
>   number_of_clumps               1000
>   terrain_mask 1
> }
>
> create_terrain DLC_DIRT4
> {
>   base_terrain                   DLC_ROCK
>   land_percent      100
>   number_of_clumps               1000
> }
>
> create_terrain DLC_DIRT4
> {
>   base_terrain                   DLC_ROCK
>   land_percent      100
>   number_of_clumps               1000
> }
>
> create_terrain DLC_DIRT4
> {
>   base_terrain                   DLC_ROCK
>   land_percent      100
>   number_of_clumps               1000
> }
>
> create_terrain DLC_DIRT4
> {
>   base_terrain                   DLC_ROCK
>   land_percent      100
>   number_of_clumps               1000
> }
>
> create_terrain ROAD2
> {
>   base_terrain                   DIRT
>   land_percent      100
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain DIRT
> {
>   base_terrain                   ROAD2
>   land_percent      100
>   number_of_clumps               1000
> if MAPSIZE_MINI
>   spacing_to_other_terrain_types 14
> elseif MAPSIZE_TINY
>   spacing_to_other_terrain_types 15
> elseif MAPSIZE_SMALL
>   spacing_to_other_terrain_types 15
> else if MAPSIZE_MEDIUM
>   spacing_to_other_terrain_types 18
> elseif MAPSIZE_NORMAL
>   spacing_to_other_terrain_types 18
> elseif MAPSIZE_LARGE
>   spacing_to_other_terrain_types 18
> elseif MAPSIZE_HUGE
>   spacing_to_other_terrain_types 18
> elseif MAPSIZE_GIANT
>   spacing_to_other_terrain_types 20
> elseif MAPSIZE_MASSIVE
>   spacing_to_other_terrain_types 20
> else
>   spacing_to_other_terrain_types 24
> endif
> }
>
> create_terrain ROAD
> {
>   base_terrain                   DIRT
>   land_percent      100
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 1
> }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

So it should stand:

```rms
create_terrain DIRT
{
  base_terrain                   ROAD2
  land_percent      100
  number_of_clumps               1000
if MAPSIZE_MINI
  spacing_to_other_terrain_types 14
elseif MAPSIZE_TINY
  spacing_to_other_terrain_types 15
elseif MAPSIZE_SMALL
  spacing_to_other_terrain_types 15
elseif MAPSIZE_MEDIUM
  spacing_to_other_terrain_types 18
elseif MAPSIZE_NORMAL
  spacing_to_other_terrain_types 18
elseif MAPSIZE_LARGE
  spacing_to_other_terrain_types 18
elseif MAPSIZE_HUGE
  spacing_to_other_terrain_types 18
elseif MAPSIZE_GIANT
  spacing_to_other_terrain_types 20
elseif MAPSIZE_MASSIVE
  spacing_to_other_terrain_types 20
else
  spacing_to_other_terrain_types 24
endif
}
```

I have read it, not played it: generate it once and look.

---

### 622

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <LAND_GENERATION>
> base_terrain SNOW
>
> create_player_lands
> {
>   land_id 4
>   terrain_type          SNOW
>   land_percent          25
>   base_size            9
>   other_zone_avoidance_distance  7
>   border_fuzziness        15
>   clumping_factor          15
>   set_zone_by_team
> }
>
> /* ******************************************************
> <TERRAIN_GENERATION>
>
> /* PRIMARY FOREST */
> create_terrain SNOW_FOREST
> {
>   base_terrain          SNOW
>   spacing_to_other_terrain_types  5
>   land_percent          14
>   number_of_clumps        13
>   clumping_factor          100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PATCH #1 */
> create_terrain GRASS_SNOW
> {
>   base_terrain          SNOW
>   spacing_to_other_terrain_types  0
>   land_percent          10
>   number_of_clumps        40
>   clumping_factor          1
>   set_avoid_player_start_areas
>   set_scale_by_size
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
  terrain_type          SNOW
  land_percent          25
  base_size            9
  other_zone_avoidance_distance  7
  border_fuzziness        15
  clumping_factor          15
  set_zone_by_team
}
```

**2.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* ****************************************************** */
```

The rest is in order.

---

### 623

> **They ask:** I want 3 to 6 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> /* gold and stone across the map */
> create_object GOLD
> {
>   number_of_objects 4
>   number_of_groups 9320
>   group_variance 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 12
>   set_circular_placement
>   min_distance_group_placement 3
>   temp_min_distance_group_placement  20
>   terrain_to_place_on SNOW
>   max_distance_to_other_zones 1
> }
>
> create_object STONE
> {
>   number_of_objects rnd(3, 6)
>   number_of_groups 9320
>   group_variance 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 12
>   set_circular_placement
>   min_distance_group_placement 3
>   temp_min_distance_group_placement  25
>   terrain_to_place_on SNOW
>   max_distance_to_other_zones 1
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(3, 6)` falls in two. Write it in one piece: `rnd(3,6)`.

Mended:

```rms
create_object STONE
{
  number_of_objects rnd(3,6)
  number_of_groups 9320
  group_variance 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 12
  set_circular_placement
  min_distance_group_placement 3
  temp_min_distance_group_placement  25
  terrain_to_place_on SNOW
  max_distance_to_other_zones 1
}
```

I have read it, not played it: generate it once and look.

---

### 624

> **They ask:** Does this hold together?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SKELETON {
>   number_of_groups 90
>   number_of_objects 6
>   set_loose_grouping
>   set_gaia_object_only
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
> }
>
> create_object RUINS {
>   number_of_objects 4
>   set_gaia_object_only
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 14
> }
>
> create_object RUINED_TEMPLE {
>   number_of_objects 4
>   set_gaia_object_only
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 14
> }
>
> create_object DLC_DEADTREE {
>   number_of_objects 140
>   set_gaia_object_only
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
> }
>
> create_object RELIC {
>   number_of_objects 8
>   set_gaia_object_only
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 15
> }
>
> create_object GOLD {
>   number_of_groups 9
>   number_of_objects 3
>   set_loose_grouping
>   set_gaia_object_only
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 8
> }
> ```

**Vitruvius:** This piece is sound: every one of the 6 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `RUINED_TEMPLE` is defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 625

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_B
> {
>   base_terrain LAYER_C
>   land_percent 100
>   number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
>   base_terrain LAYER_C
>   land_percent 100
>   number_of_clumps 1000
> }
>
> create_terrain LAYER_C
> {
>   base_terrain LAYER_A
>   land_percent 18
>   number_of_clumps 34
>   spacing_to_other_terrain_types 0
>   terrain_mask 1
> }
>
>
> create_elevation 7
> {
>   base_terrain LAYER_C
>   number_of_clumps 999
>   number_of_tiles 99999
>   set_scale_by_groups
>   set_scale_by_size
>   spacing 3
> }
>
> <OBJECTS_GENERATION>
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> if TINY_MAP
> #define GNR_RELIC_EXTRAONE
> #const LAYER_D 102
> #define GNR_RELIC_EXTRA_LAYERD
> else
> #define GNR_GIVERELICS
> #define GNR_RELICMODERN_MEDIUM
> endif
>
> #define GNR_REGICIDETOWER
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD33_B
> #define GNR_HERD_B_TIGHTGROUPING
> ```

**Vitruvius:** `create_elevation 7` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

So it should stand:

```rms
<ELEVATION_GENERATION>

create_elevation 7
{
  base_terrain LAYER_C
  number_of_clumps 999
  number_of_tiles 99999
  set_scale_by_groups
  set_scale_by_size
  spacing 3
}
```

I found nothing else wrong in what you sent.

---

### 626

> **They ask:** I removed a line that looked like a title. Was that wrong?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object PLANTS
> {
>   number_of_objects          200
>   set_gaia_object_only
> }
>
> create_object JUNGLETREE
> {
>   number_of_objects          100
>   set_gaia_object_only
>   min_distance_to_players       6
>   min_distance_group_placement  2
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects          12
>   set_gaia_object_only
>   set_scaling_to_map_size
> }
>
> /* ****************************************************** */
>
>
> create_elevation        4
> {
>   base_terrain       GRASS3
>   number_of_clumps     10
>   number_of_tiles     2000
>   set_scale_by_groups
> }
>
> <ELEVATION_GENERATION>
> create_elevation        7
> {
>   base_terrain       JUNGLE
>   number_of_clumps     7
>   number_of_tiles               4300
>   set_scale_by_groups
> }
>
> /* ****************************************************** */
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
>   replace_terrain GRASS         GRASS
>   replace_terrain GRASS2        GRASS2
>   replace_terrain GRASS3        GRASS3
>   replace_terrain FOREST        GRASS3
>   replace_terrain JUNGLE        GRASS3
>
>   terrain_cost    FOREST        2
>   terrain_cost    JUNGLE        2
>   terrain_cost    GRASS         1
>   terrain_cost    GRASS2        1
>   terrain_cost    GRASS3        1
>   terrain_size    FOREST        2       1
>   terrain_size    JUNGLE        2       1
>   terrain_size    GRASS         1       0
>   terrain_size    GRASS2        1       0
>   terrain_size    GRASS3        1       0
> }
>
> create_connect_teams_lands
> {
>   replace_terrain GRASS         GRASS
>   replace_terrain GRASS2        GRASS2
>   replace_terrain GRASS3        GRASS3
>   replace_terrain WATER         SHALLOW
>   replace_terrain MED_WATER     SHALLOW
>   replace_terrain DEEP_WATER    SHALLOW
>   replace_terrain FOREST        GRASS
>   replace_terrain JUNGLE        GRASS3
>   terrain_cost    WATER         7
>   terrain_cost    MED_WATER     7
>   terrain_cost    DEEP_WATER    7
>   terrain_cost    FOREST        4
>   terrain_cost    JUNGLE        4
>   terrain_cost    GRASS         2
>   terrain_cost    BEACH         4
>   terrain_size    WATER         2       1
>   terrain_size    MED_WATER     2       1
>   terrain_size    DEEP_WATER    2       1
>   terrain_size    GRASS         1       0
>   terrain_size    GRASS2        1       0
>   terrain_size    GRASS3        1       0
>   terrain_size    FOREST        2       1
>   terrain_size    JUNGLE        2       1
> }
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 4`. Each command belongs to its section, and without the heading this one stands in the section above.

So it should stand:

```rms
<ELEVATION_GENERATION>

create_elevation        4
{
  base_terrain       GRASS3
  number_of_clumps     10
  number_of_tiles     2000
  set_scale_by_groups
}
```

The rest is in order.

---

### 627

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> #include_drs F_ColorCorrection.inc
>
>    create_terrain WOODIES
> {
>    base_terrain DESERT
>   land_percent                   100
>   number_of_clumps               100
>   if AMAZTUN_TINYPFOR2
>   spacing_to_other_terrain_types 8 /* originally 8 */
>   set_avoid_player_start_areas 30
>   else
>   spacing_to_other_terrain_types 11 /* originally 8 */
>   set_avoid_player_start_areas 36
>   endif
> }
>
>    create_terrain WOODIES
> {
>    base_terrain DESERT
>   land_percent                   100
>   number_of_clumps               100
>   if AMAZTUN_TINYPFOR2
>   spacing_to_other_terrain_types 8 /* originally 8 */
>   set_avoid_player_start_areas 30
>   else
>   spacing_to_other_terrain_types 11 // originally 8
>   set_avoid_player_start_areas 36
>   endif
> }
>
>    create_terrain WOODIES
> {
>    base_terrain DESERT
>   land_percent                   100
>   number_of_clumps               100
>   if AMAZTUN_TINYPFOR2
>   spacing_to_other_terrain_types 8 /* originally 8
>   set_avoid_player_start_areas 30
>   else
>   spacing_to_other_terrain_types 11 /* originally 8 */
>   set_avoid_player_start_areas 36
>   endif
> }
>
>    create_terrain WOODIES
> {
>    base_terrain DESERT
>   land_percent                   100
>   number_of_clumps               100
>   if AMAZTUN_TINYPFOR2
>   spacing_to_other_terrain_types 8 /* originally 8 */
>   set_avoid_player_start_areas 30
>   else
>   spacing_to_other_terrain_types 11 /* originally 8 */
>   set_avoid_player_start_areas 36
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* originally 8 */
```

**2.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* originally 8 */
```

**3.** The `endif` that belongs to `if AMAZTUN_TINYPFOR2` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
create_terrain WOODIES
{
   base_terrain DESERT
  land_percent                   100
  number_of_clumps               100
  if AMAZTUN_TINYPFOR2
  spacing_to_other_terrain_types 8 /* originally 8 */
  set_avoid_player_start_areas 30
  else
  spacing_to_other_terrain_types 11 /* originally 8 */
  set_avoid_player_start_areas 36
  endif
}
```

I found nothing else wrong in what you sent.

---

### 628

> **They ask:** One setting is ignored.
>
> > *[Map of 3,406 characters, whole in the lesson itself.]*

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

The piece mended:

```rms
create_object GOLD {
  if TINY_MAP
    number_of_objects 3
    number_of_groups 4
    temp_min_distance_group_placement 30
  elseif SMALL_MAP
    number_of_objects 3
    number_of_groups 4
    temp_min_distance_group_placement 30
  elseif MEDIUM_MAP
    number_of_objects 3
    number_of_groups 6
    temp_min_distance_group_placement 30
  elseif LARGE_MAP
    number_of_objects 3
    number_of_groups 6
    temp_min_distance_group_placement 30
  elseif HUGE_MAP
    number_of_objects 4
    number_of_groups 8
    temp_min_distance_group_placement 30
  elseif GIGANTIC_MAP
    number_of_objects 4
    number_of_groups 10
    temp_min_distance_group_placement 30
  elseif LUDIKRIS_MAP
     number_of_objects 4
     number_of_groups 30
     temp_min_distance_group_placement 44
  endif
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 40
  set_circular_placement
  avoid_actor_area 6666
  avoid_actor_area 6667
  avoid_actor_area 606
  actor_area 66
  actor_area_radius 5
  min_distance_group_placement 6
  terrain_to_place_on DIRT
}
```

I have read it, not played it: generate it once and look. I take for granted that `EASTERN_SWORDSMAN` is defined in a part you did not send.

---

### 629

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
>   terrain_type GRASS
>     land_percent 90
>   base_size 11
> if TINY_MAP
>   base_size 10
> elseif HUGE_MAP
>   base_size 10
> endif
>
>     left_border 20
>     right_border 20
> start_random
> percent_chance 50
>   other_zone_avoidance_distance 4
> percent_chance 50
>       other_zone_avoidance_distance 5
> end_random
>
>   set_zone_by_team
>   border_fuzziness 9
> if TINY_MAP
> start_random
> percent_chance 70 /* Removes the river on the main island */
>     zone 1
> percent_chance 30
> end_random
>
> elseif SMALL_MAP
> start random
> percent_chance 40
>     zone 1
> percent_chance 60
> end_random
>
> elseif MEDIUM_MAP
> start_random
> percent_chance 40
>     zone 1
> percent_chance 60
> end_random
>
> elseif LARGE_MAP
> start_random
> percent_chance 40
>     zone 1
> percent_chance 60
> end_random
>
> elseif HUGE_MAP
> start_random
> percent_chance 70
>     zone 1
> percent_chance 30
> end_random
>
> endif
>
> if GIGANTIC_MAP
>   zone 0
> endif
>
> }
> create_land
> {
>     terrain_type GRASS3
>     land_percent 25
>     right_border 90
>     left_border 0
>     top_border 0
>     bottom_border 0
>     border_fuzziness 15
>     clumping_factor 5
> }
> create_land
> {
>     terrain_type GRASS3
>     land_percent 25
>     right_border 0
>     left_border 90
>     top_border 0
>     bottom_border 0
>     border_fuzziness 15
>     clumping_factor 5
> }
> create_land
> {
>     terrain_type WATER
>     land_percent 3
>     right_border 0
>     left_border 0
>     top_border 97
> }
> /* ****************************************************** */
> <TERRAIN_GENERATION>
> /* WATER */
> create_terrain MED_WATER
> {
>     base_terrain WATER
>     land_percent 8
>     number_of_clumps 7
>     spacing_to_other_terrain_types 3
>     set_scale_by_groups
> }
> create_terrain FOREST /* Main Forest on the big island */
> {
>     land_percent 7
>     number_of_clumps 14
>     clumping_factor 25
>     spacing_to_other_terrain_types 3
>     set_avoid_player_start_areas
>     set_scale_by_groups
> }
> create_terrain FOREST /* Forest on the right and left islands */
> {
>     land_percent 20
>     base_terrain GRASS3
>     clumping_factor 10
>     spacing_to_other_terrain_types 8
> if TINY_MAP
>       spacing_to_other_terrain_types 7
> endif
>
>   set_scale_by_groups
> }
> create_terrain FOREST
> {
>     land_percent 20
>     base_terrain GRASS3
>     clumping_factor 10
>     spacing_to_other_terrain_types 8
> if TINY_MAP
>       spacing_to_other_terrain_types 7
> endif
>
>     set_scale_by_groups
> } #define STANDARD_RESOURCES #define TEAM_RANDOM
>
> /* ****************************************************** */
>
> <OBJECTS_GENERATION> #define TCMODE
> ```

**Vitruvius:** Wrong:

```rms
start random
```

Right:

```rms
start_random
```

`start random` must be one word: `start_random`. Cut in two, no lot begins here.

---

### 630

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <OBJECTS_GENERATION>
> if DEATH_MATCH
> elseif DEFEND_WONDER
> else
>
> /* starting sheep - start with 1 under your control */
> create_object DLC_GOAT {
>   number_of_objects 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   set_circular_placement
>   find_closest
>   actor_area 6
>   actor_area_radius 1
> }
> create_object DLC_GOAT {
>   number_of_objects 1
>   set_place_for_every_player
>   min_distance_to_players 7
>   set_circular_placement
>   actor_area_to_place_in 6
> }
>
> create_object BOAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   min_distance_to_players 15
>   max_distance_to_players 19
>   set_circular_placement
>   min_distance_group_placement 2
> }
>
> /* far sheep */
> create_object DLC_GOAT {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 33
>       min_distance_to_players 14
>       max_distance_to_players 18
>     percent_chance 34
>       min_distance_to_players 18
>       max_distance_to_players 22
>     percent_chance 33
>       min_distance_to_players 22
>       max_distance_to_players 26
>   end_random
>   set_circular_placement
>   avoid_forest_zone 2
>   min_distance_group_placement 2
> }
>
> create_object DLC_OSTRICH {
>   start_random
>     percent_chance 50  number_of_objects 4
>     percent_chance 50  number_of_objects 3
>   number_of_groups 1
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   start_random
>     percent_chance 25
>       min_distance_to_players 14
>       max_distance_to_players 18
>     percent_chance 25
>       min_distance_to_players 18
>       max_distance_to_players 22
>     percent_chance 25
>       min_distance_to_players 22
>       max_distance_to_players 26
>     percent_chance 25
>       min_distance_to_players 26
>       max_distance_to_players 30
>   end_random
>   set_circular_placement
>   min_distance_group_placement 2
>   avoid_actor_area 11 /* forage */
> }
>
> endif
> ```

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

Here it is as it should be:

```rms
create_object DLC_OSTRICH {
  start_random
    percent_chance 50  number_of_objects 4
    percent_chance 50  number_of_objects 3
  end_random
  number_of_groups 1
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  start_random
    percent_chance 25
      min_distance_to_players 14
      max_distance_to_players 18
    percent_chance 25
      min_distance_to_players 18
      max_distance_to_players 22
    percent_chance 25
      min_distance_to_players 22
      max_distance_to_players 26
    percent_chance 25
      min_distance_to_players 26
      max_distance_to_players 30
  end_random
  set_circular_placement
  min_distance_group_placement 2
  avoid_actor_area 11 /* forage */
}
```

The rest of the piece is sound. The game has the last word.

---

### 631

> **They ask:** I made a mess of this. What must I change?
>
> > *[Map of 3,281 characters, whole in the lesson itself.]*

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** After `create_object FORAGE` stands a second `}` that closes nothing. Take it out.

```rms
create_object FORAGE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 78
  max_distance_to_players 78
  resource_delta -25
}
```

**2.** `set_gaia_object_only` is missing. No player can own FORAGE, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object FORAGE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 82
  max_distance_to_players 82
  resource_delta -25
}
```

**3.** `number_of_objects` stands there without its number. It needs one. Which you had, I cannot see; I wrote 9320, so change it if you meant another.

```rms
create_object REED_TREE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 93
  resource_delta 50
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 632

> **They ask:** The first part works and the rest does not. Where is the break?
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>      terrain_type WATER
>      land_percent 8
>      border_fuzziness 10
>      clumping_factor 1
>      land_id 3
>      left_border 40
>      right_border 25
>      top_border 40
>      bottom_border 25
>      other_zone_avoidance_distance 0
> }
> create_land
> {
>      terrain_type WATER
>      land_percent 6
>      border_fuzziness 10
>      clumping_factor 1
>      land_id 3
>      left_border 35
>      right_border 35
>      top_border 35
>      bottom_border 35
>      other_zone_avoidance_distance 0
> }
> create_land
> {
>      terrain_type WATER
>      land_percent 4
>      border_fuzziness 10
>      clumping_factor 1
>      land_id 3
>      left_border 25
>      right_border 40
>      top_border 25
>      bottom_border 40
>      other_zone_avoidance_distance 0
> }
> create_land
> {
>      terrain_type WATER
>      land_percent 9
>      border_fuzziness 10
>      clumping_factor 1
>      land_id 3
>      left_border 25
>      right_border 66
>      top_border 25
>      bottom_border 66
>      other_zone_avoidance_distance 0
> }
> create_land
> {
>      terrain_type WATER
>      land_percent 11
>      border_fuzziness 10
>      clumping_factor 1
>      land_id 3
>      left_border 20
>      right_border 71
>      top_border 20
>      bottom_border 71
>      other_zone_avoidance_distance 0
> }
> create_land
> {
>      terrain_type WATER
>      land_percent 6
>      border_fuzziness 10
>      clumping_factor 1
>      land_id 3
>      left_border 10
>      right_border 71
>      top_border 10
>      bottom_border 71
>      other_zone_avoidance_distance 0
> }
> create_land
> {
>      terrain_type WATER
>      land_percent 1
>      clumping_factor 15
>      right_border 0
>      top_border 83
>      bottom_border 0
>      left_border 83
>      border_fuzziness 20
> }
> create_land
> {
>      terrain_type WATER
>      land_percent 4
>      clumping_factor 15
>      right_border 83
>      top_border 83
>      bottom_border 0
>      left_border 0
>      border_fuzziness 20
> }
> create_land
> {
>      terrain_type WATER
>      land_percent 5
>      border_fuzziness 10
>      clumping_factor 1
>      land_id 3
>      left_border 71
>      right_border 10
>      top_border 9
>      bottom_border 71
>      other_zone_avoidance_distance 0
> create_land
> {
>      terrain_type WATER
>      land_percent 8
>      border_fuzziness 10
>      clumping_factor 1
>      land_id 3
>      left_border 71
>      right_border 20
>      top_border 15
>      bottom_border 71
>      other_zone_avoidance_distance 0
> }
> ```

**Vitruvius:** A `}` has been lost at the end of `create_land`. Every `{` needs its partner, and here the next command begins while the block is still open.

Mended:

```rms
create_land
{
     terrain_type WATER
     land_percent 5
     border_fuzziness 10
     clumping_factor 1
     land_id 3
     left_border 71
     right_border 10
     top_border 9
     bottom_border 71
     other_zone_avoidance_distance 0
}
```

The rest of the piece is sound. The game has the last word.

---

### 633

> **They ask:** Does this hold together?
>
> ```rms
> <LAND_GENERATION>
>   if GENERATE_LAND_8
>     create_land
>     {
>       terrain_type CORNER_FOREST
>       number_of_tiles 0
>       base_size 0
>
>       if ANGLE_A
>         land_position 85 15
>       elseif ANGLE_B
>         land_position 85 85
>       elseif ANGLE_C
>         land_position 15 15
>       elseif ANGLE_D
>         land_position 15 85
>       endif
>
>       if FIXED_POSITIONS
>         if 0_TEAM_GAME
>           assign_to AT_TEAM -10 0 0
>         else
>           if L8_T1
>             assign_to AT_TEAM 1 0 0
>           elseif L8_T2
>             assign_to AT_TEAM 2 0 0
>           elseif L8_T3
>             assign_to AT_TEAM 3 0 0
>           elseif L8_T4
>             assign_to AT_TEAM 4 0 0
>           elseif L8_HERMIT
>             assign_to AT_TEAM 0 0 0
>           endif
>         endif
>       else
>         assign_to AT_TEAM -10 0 0
>       endif
>     }
>   endif
>
>   create_land
>   {
>     terrain_type CORNER_FOREST
>     land_percent 100
>     top_border -20
>     right_border -20
>     left_border 70
>     bottom_border 70
>     land_position 90 10
>     border_fuzziness 6
>   }
>
>   create_land
>   {
>     terrain_type CORNER_FOREST
>     land_percent 100
>     top_border -20
>     right_border 70
>     left_border -20
>     bottom_border 70
>     land_position 10 10
>     border_fuzziness 6
>   }
> ```

**Vitruvius:** Nothing is broken here: every one of the 3 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `CORNER_FOREST` is defined in a part you did not send. So I change nothing. I will not invent a fault to please you.

---

### 634

> **They ask:** The lots do not fall as I expect.
>
> ```rms
> <OBJECTS_GENERATION>
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> #define GNR_GIVERELICS
>
> #define GNR_RELICMODERN_MEDIUM
>
> #define GNR_REGICIDECLASSIC
> #define GNR_6KER
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
>
> #define GNR_STARTGOLD744CL
> #define GNR_STARTSTONE54CL
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
>
> #define GNR_GIVEHUNT
>
> #define GNR_HUNT3OR4CLASSIC
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES
>
> #define GNR_CLASSICPRED
> #define GNR_RESBYMAP_KER
>
> if INFINITE_RESOURCES
> else
> if ANTIQUITY_MODE
> create_object OYSTERS
> {
>   number_of_objects          2
>   set_place_for_every_player
>   number_of_groups 10
>   temp_min_distance_group_placement 20
>   set_gaia_object_only
>   find_closest_to_map_center
>   if PH_FROZEN
>   terrain_to_place_on ICY_SHORE
>   else
>   terrain_to_place_on BEACH
>   endif
> }
> create_object OYSTERS
> {
>   number_of_objects          2
>   set_place_for_every_player
>   set_gaia_object_only
>   set_tight_grouping
>   find_closest
>   find_closest_to_map_edge
> }
> else
> #define GNR_FARGORIG_GIVE
> #define GNR_FARGORIG_TYPE1
> endif
> endif
>
> #define GNR_FARSORIG_GIVE
> #define GNR_FARSORIG_TYPE1
>
> #define GNR_HOMESTRAGGLE
> #define GNR_NORMALBIRDS
>
> #define GNR_STANDARDFISH
>
> #define GNR_ADDITIONALPRED
>
> #define GNR_MAPSTRAGGLE
>
> #include_drs GeneratingObjects.inc
>
> /* ****************************************************** */
>
> <ELEVATION_GENERATION>
>
> #define GNRELEV_HEIGHT05
> #define GNRELEV_INTENSITY_G
> #define GNRELEV_LAY_A
>
> #include_drs GeneratingElevation.inc
>
> <CLIFF_GENERATION>
>
> min_number_of_cliffs 5
> max_number_of_cliffs 8
> min_length_of_cliff  4
> max_length_of_cliff  10
> cliff_curliness      10
> min_distance_cliffs  3
> cliff_type           CLIFF
>
> /* ****************************************************** */
>
> #const ICY_SHORE 37
>
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
> if PH_FROZEN
>   start_random
>   percent_chance 40
>   replace_terrain VODA  ICE
>   replace_terrain MED_WATER     ICE
>   replace_terrain DEEP_WATER    ICE
>   replace_terrain DLC_WATER4   ICE
>   replace_terrain ICY_SHORE  ICE
>   percent_chance 50
>   replace_terrain WATER         MELCINA
>   replace_terrain MED_WATER     MELCINA
>   replace_terrain DEEP_WATER    MELCINA
>   replace_terrain DLC_WATER4   MELCINA
>   end_random
> else
>   replace_terrain VODA  MELCINA
>   replace_terrain MED_WATER     MELCINA
>   replace_terrain DEEP_WATER    MELCINA
>   replace_terrain DLC_WATER4   MELCINA
> endif
>   terrain_cost    VODA  7
>   terrain_cost    MED_WATER     9
>   terrain_cost    DEEP_WATER    15
>   terrain_cost    DLC_WATER4     15
>   terrain_cost    WOODIES  7
>   terrain_cost    WOODIES_B  7
>   terrain_cost    MELCINA  3
>   terrain_cost    LAYER_A  2
>   terrain_cost    LAYER_B  2
>   terrain_cost    LAYER_C  2
>   terrain_cost    BEACH         7
>   terrain_cost    ICY_SHORE  2
>   terrain_size    VODA  2       1
>   terrain_size    MED_WATER     2       1
>   terrain_size    DEEP_WATER    2       1
>   terrain_size    DLC_WATER4  2       1
>   terrain_size    ICY_SHORE  2       1
> }
> ```

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

The piece mended:

```rms
create_connect_all_players_land
{
if PH_FROZEN
  start_random
  percent_chance 50
  replace_terrain VODA  ICE
  replace_terrain MED_WATER     ICE
  replace_terrain DEEP_WATER    ICE
  replace_terrain DLC_WATER4   ICE
  replace_terrain ICY_SHORE  ICE
  percent_chance 50
  replace_terrain WATER         MELCINA
  replace_terrain MED_WATER     MELCINA
  replace_terrain DEEP_WATER    MELCINA
  replace_terrain DLC_WATER4   MELCINA
  end_random
else
  replace_terrain VODA  MELCINA
  replace_terrain MED_WATER     MELCINA
  replace_terrain DEEP_WATER    MELCINA
  replace_terrain DLC_WATER4   MELCINA
endif
  terrain_cost    VODA  7
  terrain_cost    MED_WATER     9
  terrain_cost    DEEP_WATER    15
  terrain_cost    DLC_WATER4     15
  terrain_cost    WOODIES  7
  terrain_cost    WOODIES_B  7
  terrain_cost    MELCINA  3
  terrain_cost    LAYER_A  2
  terrain_cost    LAYER_B  2
  terrain_cost    LAYER_C  2
  terrain_cost    BEACH         7
  terrain_cost    ICY_SHORE  2
  terrain_size    VODA  2       1
  terrain_size    MED_WATER     2       1
  terrain_size    DEEP_WATER    2       1
  terrain_size    DLC_WATER4  2       1
  terrain_size    ICY_SHORE  2       1
}
```

The rest of the piece is sound. The game has the last word.

---

### 635

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <PLAYER_SETUP>
> random_placement
> ai_info_map_type CUSTOM 0 0 0
> behavior_version 1
>
> // masking unit line of sight: set to 0 to avoid boar lure interference.
> if UP_EXTENSION
>   effect_amount SET_ATTRIBUTE MASKING_UNIT ATTR_LINE_OF_SIGHT 0
> endif
>
> if DE_AVAILABLE
>   effect_amount GAIA_SET_ATTRIBUTE DLC_BOULDER_A ATTR_OCCLUSION_MODE 2
>   effect_amount GAIA_SET_ATTRIBUTE DLC_BOULDER_B ATTR_OCCLUSION_MODE 2
>   effect_amount GAIA_SET_ATTRIBUTE DLC_BOULDER_C ATTR_OCCLUSION_MODE 2
> endif
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain DIRT_FOUNDATION
>
> if ECL_STYLE
>   create_land {
>     terrain_type ICE
>     land_percent 100
>     zone 1
>     land_position 50 50
>     left_border 18
>     top_border 18
>     right_border 18
>     bottom_border 18
>     clumping_factor 1
>   }
>   create_player_lands {
>     terrain_type  ICE
>     base_size  16
>     land_percent  34
>     zone   1
>     left_border  5
>     top_border  5
>     right_border  5
>     bottom_border  5
>     clumping_factor  1
>   }
> else
>   create_player_lands {
>   terrain_type  ICE
>   base_size  16
>   land_percent  56
>   zone  1
>   left_border  5
>   top_border  5
>   right_border  5
>   bottom_border  5
>   clumping_factor  1
>   }
> endif
> ```

**Vitruvius:** Wrong:

```rms
// masking unit line of sight: set to 0 to avoid boar lure interference.
```

Right:

```rms
/* masking unit line of sight: set to 0 to avoid boar lure interference. */
```

That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

---

### 636

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
>
> #const SAVANNAH 41
>
> create_terrain LAYER_C
> {
>   base_terrain                   SAVANNAH
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain WOODIES
> {
>   base_terrain                   LAYER_C
>   spacing_to_other_terrain_types 5
>   land_percent                   800
>   number_of_clumps               40
> set_avoid_player_start_areas
> }
>
> if PH_AFRICAN
> #const LAYER_C 45
> #const CRACKEDIT 45
> else
> #const 45 CRACKEDIT
> endif
>
> create_terrain LAYER_A
> {
>   base_terrain                   CRACKEDIT
>   land_percent                   100
>   number_of_clumps               1000
>
> create_terrain VODA
> {
>   base_terrain                   WATER
>   land_percent                   100
>   number_of_clumps               1000
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 8. If you meant another share, write that.

```rms
create_terrain WOODIES
{
  base_terrain                   LAYER_C
  spacing_to_other_terrain_types 5
  land_percent                   8
  number_of_clumps               40
set_avoid_player_start_areas
}
```

**2.** Name and number have changed places. First comes the name: `#const CRACKEDIT 45`.

```rms
#const CRACKEDIT 45
```

**3.** `create_terrain LAYER_A` has no closing `}`. That one sign keeps the commands apart.

```rms
create_terrain LAYER_A
{
  base_terrain                   CRACKEDIT
  land_percent                   100
  number_of_clumps               1000
}
```

Everything else may stay as it is. Generate the map and see.

---

### 637

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <OBJECTS_GENERATION>
> /* near gold */
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 6
>   avoid_forest_zone 3
>   actor_area 2001
>   actor_area_radius 10
> }
>
> /* medium gold */
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 17
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   avoid_actor_area 2001
>   actor_area 2002
>   actor_area_radius 10
> }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Put this in its place:

```rms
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
```

I have read it, not played it: generate it once and look.

---

### 638

> **They ask:** Can you mend this?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   land_percent 100
>   number_of_clumps 999
>   spacing_to_other_terrain_types 2
> }
> create_terrain DLC_WATER4 {
>   base_terrain DEEP_WATER
>   land_percent 100
>   number_of_clumps 999
>   spacing_to_other_terrain_types 1
>   terrain_mask 1
> }
> create_terrain DLC_WATER4 {
>   base_terrain DEEP_WATER
>   land_percent 100
>   number_of_clumps 999
>   spacing_to_other_terrain_types 2
> }
>
> /* =================================================================================================== */
> <CONNECTION_GENERATION>
>
> create_connect_all_players_land {
>   replace_terrain GRASS SHALLOW
>   replace_terrain BEACH SHALLOW
>   replace_terrain FOREST SHALLOW
>
>   terrain_cost GRASS 2
>   terrain_cost FOREST 2
>   terrain_cost DLC_WATER5 2
>   terrain_cost WATER 2
>   terrain_cost MED_WATER 2
>   terrain_cost DEEP_WATER 2
>   terrain_cost DLC_WATER4 2
>   terrain_cost SHALLOW 1
>   terrain_cost BEACH 15
>   terrain_cost GRASS2 15
>
>   terrain_size GRASS 2 0
>   terrain_size FOREST 2 0
>   terrain_size SHALLOW 2 0
> }
>
> /* =================================================================================================== */
> <OBJECTS_GENERATION>
>
> #const 278 DEAD_FISHTRAP
>
> create_object TRANSPORT_SHIP {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> ```

**Vitruvius:** Name and number have changed places. First comes the name: `#const DEAD_FISHTRAP 278`.

So it should stand:

```rms
#const DEAD_FISHTRAP 278
```

The rest of the piece is sound. The game has the last word.

---

### 639

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
>
> /* TOP OF THE PLATEAU */
>
> create_terrain DIRT
> {
>   base_terrain DIRT3
>   number_of_clumps 10
>   height_limits 7 7
>   spacing_to_other_terrain_types 0
>   land_percent 100
>   set_scale_by_size
> }
>
> /* FOREST*/
>
> create_terrain FOREST
> {
>   base_terrain GRAS
>   land_percent 7
>   number_of_clumps 15
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> if LARGE_MAP
> elseif HUGE_MAP
> elseif GIGANTIC_MAP
> else
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 4
>   number_of_clumps 10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain DIRT3
>   land_percent 2
>   number_of_clumps 16
>   height_limits 3 7
>   spacing_to_other_terrain_types 1
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 2
> if LARGE_MAP
>   land_percent 3
> elseif HUGE_MAP
>   land_percent 4
> else if GIGANTIC_MAP
>   land_percent 4
> else
>   land_percent 2
> endif
>
>   number_of_clumps 12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PATCHES */
>
> create_terrain GRASS2
> {
>   base_terrain GRASS
>   number_of_clumps 24
>   spacing_to_other_terrain_types 1
>   land_percent 2
>   set_scale_by_size
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

```rms
/* FOREST */
```

**2.** There is no `GRAS`. The name is `GRASS`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_terrain FOREST
{
  base_terrain GRASS
  land_percent 7
  number_of_clumps 15
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

**3.** The `endif` that belongs to `if LARGE_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
if LARGE_MAP
elseif HUGE_MAP
elseif GIGANTIC_MAP
else
create_terrain FOREST
{
  base_terrain GRASS
  land_percent 4
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}
endif
```

**4.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_terrain PINE_FOREST
{
  base_terrain DIRT
  spacing_to_other_terrain_types 2
if LARGE_MAP
  land_percent 3
elseif HUGE_MAP
  land_percent 4
elseif GIGANTIC_MAP
  land_percent 4
else
  land_percent 2
endif

  number_of_clumps 12
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Everything else may stay as it is. Generate the map and see.

---

### 640

> **They ask:** I mixed up something when I copied lines from another block.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain NEUTRAL_TRANSITION
>   {
>     base_terrain NEUTRAL_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain NEUTRAL_TRANSITION
>   {
>     base_terrain NEUTRAL_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain NEUTRAL_TRANSITION
>   {
>     base_terrain NEUTRAL_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain NEUTRAL_TRANSITION
>   {
>     base_terrain NEUTRAL_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain NEUTRAL_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain SPAWN_TRANSITION
>   {
>   number_of_objects 5
>     base_terrain SPAWN_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** `number_of_objects 5` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

Mended:

```rms
create_terrain SPAWN_TRANSITION
{
  base_terrain SPAWN_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  terrain_mask 1
}
```

I found nothing else wrong in what you sent. I take for granted that `NEUTRAL_TRANSITION`, `NEUTRAL_TERRAIN`, `SPAWN_TERRAIN`, `SPAWN_TRANSITION` are defined in a part you did not send.

---

### 641

> **They ask:** I removed a line that looked like a title. Was that wrong?
>
> ```rms
> <OBJECTS_GENERATION>
> if INFINITE_RESOURCES
> else
> if ANTIQUITY_MODE
> create_object OYSTERS
> {
>   number_of_objects          2
>   number_of_groups 10
>   temp_min_distance_group_placement 20
>   set_scaling_to_map_size
>   set_gaia_object_only
>   ignore_terrain_restrictions
>  terrain_to_place_on SHALLOW
> }
> endif
> endif
>
> create_object RELIC
> {
>     if TINY_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 30
>     elseif SMALL_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 30
>     elseif MEDIUM_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 40
>     elseif LARGE_MAP
>    number_of_objects            7
>    temp_min_distance_group_placement 40
>     elseif HUGE_MAP
>    number_of_objects            8
>    temp_min_distance_group_placement 40
>     elseif GIGANTIC_MAP
>    number_of_objects            999
>    temp_min_distance_group_placement 45
>     elseif LUDIKRIS_MAP
>    number_of_objects            999
>    temp_min_distance_group_placement 60
>     endif
>    set_gaia_object_only
>    avoid_forest_zone 1
>    terrain_to_place_on LAYER_G
> }
>
> if INFINITE_RESOURCES
> else
>
> create_object FISH_SALMON
> {
>    number_of_objects            9999
>    temp_min_distance_group_placement 8
>    set_gaia_object_only
> }
>
> endif
>
> /* ****************************************************** */
>
>
> create_elevation        7
> {
>   base_terrain      LAYER_E
>   number_of_clumps     999999
>   number_of_tiles               999999
>   spacing 2
> }
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 7`. Each command belongs to its section, and without the heading this one stands in the section above.

Put this in its place:

```rms
<ELEVATION_GENERATION>

create_elevation        7
{
  base_terrain      LAYER_E
  number_of_clumps     999999
  number_of_tiles               999999
  spacing 2
}
```

The rest is in order. I take for granted that `LAYER_G`, `FISH_SALMON` are defined in a part you did not send.

---

### 642

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object TUNA
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 6
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects                   15
>   set_scaling_to_map_size
>   temp_min_distance_group_placement         4
>   set_gaia_object_only
> }
>
> create_object FISH
> {
>   number_of_objects                   15
>   set_scaling_to_map_size
>   temp_min_distance_group_placement         4
>   set_gaia_object_only
> }
>
> /* fish finished */
>
> create_object MACAW
> {
>    number_of_objects         4
>    set_scaling_to_map_size
> }
>
> create_object HAWK
> {
>    number_of_objects         4
>    set_scaling_to_map_size
> }
>
> create_object BOAR
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   min_distance_to_players 15
>    set_circular_placement
>   set_gaia_object_only
>   temp_min_distance_group_placement 10
> }
>
> create_object JAVELINA
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on GRASS2
>   temp_min_distance_group_placement 6
> }
> create_object BOAR
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on SNOW
>   temp_min_distance_group_placement 6
> }
> if DLC  create_object DLC_ELEPHANT
> else   create_object JAVELINA
> endif
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DIRT3
>   temp_min_distance_group_placement 6
> }
>
> create_object DEER
> {
>   number_of_objects 7
>   number_of_groups 12
>   group_variance 4
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on GRASS
>   temp_min_distance_group_placement 14
>   set_loose_grouping
>   set_tight_grouping
> }
> create_object IBEX
> {
>   number_of_objects 7
>   number_of_groups 12
>   group_variance 4
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DIRT_SNOW
>   temp_min_distance_group_placement 14
>   set_loose_grouping
> }
> create_object ZEBRA
> {
>   number_of_objects 7
>   number_of_groups 12
>   group_variance 4
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DIRT2
>   temp_min_distance_group_placement 14
>   set_loose grouping
> }
>
> create_object HORSE
> {
>   number_of_objects 1
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_to_players 25
>    set_circular_placement
>   temp_min_distance_group_placement 18
> }
>
> create_object WILD_HORSE
> {
>   number_of_objects 6
>   number_of_groups 2
>   group_variance 2
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on GRASS
>   temp_min_distance_group_placement 20
>   set_loose_grouping
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

```rms
create_object DEER
{
  number_of_objects 7
  number_of_groups 12
  group_variance 4
  set_scaling_to_map_size
  set_gaia_object_only
  terrain_to_place_on GRASS
  temp_min_distance_group_placement 14
  set_loose_grouping
}
```

**2.** `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object ZEBRA
{
  number_of_objects 7
  number_of_groups 12
  group_variance 4
  set_scaling_to_map_size
  set_gaia_object_only
  terrain_to_place_on DIRT2
  temp_min_distance_group_placement 14
  set_loose_grouping
}
```

I found nothing else wrong in what you sent. I take for granted that `IBEX`, `ZEBRA` are defined in a part you did not send.

---

[Next page](wounds_v1_23.md)
