# Bug and cure: real maps, broken and mended, page 9 of 35

### 247

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
>
> /* MED_WATER circle
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   51  99  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   53  99  clumping_factor 40 }
> }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   55  99  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   57  99  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   59  99  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   60  98  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size  number_of_tiles 1  land_position   62  98  clumping_factor 40 }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* MED_WATER circle */
```

**2.** Count the braces at `create_land`: one is opened and two are closed.

```rms
create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   53  99  clumping_factor 40 }
```

**3.** The value after `base_size` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 4 is my choice and not my knowledge.

```rms
create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   62  98  clumping_factor 40 }
```

Nothing else here troubles me. Try it in the game.

---

### 248

> **They ask:** Please find the mistake.
>
> > *[Map of 3,976 characters, whole in the lesson itself.]*

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Here it is as it should be:

```rms
create_object GOLD
{
  number_of_groups 100
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 45
  min_distance_group_placement 1
  terrain_to_place_on GRASS2
  avoid_forest_zone 1
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `PACKED_TC`, `REEDTREE` are defined in a part you did not send.

---

### 249

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <OBJECTS_GENERATION>
> if SINGLE_PLAYER_VERSION
> /* for player 1 */
> create_object TRANSPORT_SHIP {
>   terrain_to_place_on DEEP_WATER
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 6
>   set_circular_placement
>   force_placement
> }
> /* for the rest */
> create_object FISHING_SHIP {
>   terrain_to_place_on SHALLOW
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 6
>   set_circular_placement
>   force_placement
> }
> else
> create_object TRANSPORT_SHIP {
>   set_place_for_every_player
>   max_distance_to_players 3
>   set_circular_placement
>   force_placement
> }
> endif
>
> /* DE relic balance */
>   create_object RELIC {
>     avoid_forest_zone 2
>     min_distance_group_placement 1
>     min_distance_to_players 10
>     set_circular_placement
>     if TINY_MAP
>        number_of_objects            5
>        temp_min_distance_group_placement 35
>     elseif SMALL_MAP
>        number_of_objects            5
>        temp_min_distance_group_placement 38
>     elseif MEDIUM_MAP
>        number_of_objects            5
>        temp_min_distance_group_placement 38
>     elseif LARGE_MAP
>        number_of_objects            7
>        temp_min_distance_group_placement 48
>     elseif HUGE_MAP
>        number_of_objects            8
>        temp_min_distance_group_placement 52
>     else
>        number_of_objects            999
>        temp_min_distance_group_placement 52
>     endif
>   }
>
> /* starting resources must be scattered around the map for nomad */
>
> create_object BERRY_TYPE {
>   number_of_objects rnd(6, 9)
>   number_of_groups 1
>   group_variance 2
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 25
>   group_placement_radius 3
>   set_tight_grouping
>   avoid_forest_zone 2
>   actor_area 101
>   actor_area_radius 15
>   min_distance_to_map_edge 4
> }
> ```

**Vitruvius:** Wrong:

```rms
number_of_objects rnd(6, 9)
```

Right:

```rms
number_of_objects rnd(6,9)
```

The game splits the script at every space, so `rnd(6, 9)` falls in two. Write it in one piece: `rnd(6,9)`.

---

### 250

> **They ask:** One setting is ignored.
>
> ```rms
> <OBJECTS_GENERATION>
> /* scatter resources evenly across the map */
>
> /* extra berries */
> if 2_PLAYER_GAME
> else
> create_object FORAGE {
>   number_of_objects 5
>     number_of_groups 9320
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 112
>   min_distance_to_players 40
>   terrain_to_place_on CENTER_TERRAIN_TYPE
> }
> endif
>
> /* extra gold */
> create_object GOLD {
>   min_distance_to_players 40
>   if TINY_MAP
>       number_of_objects 3
>       number_of_groups 2
>       temp_min_distance_group_placement 30
>   elseif SMALL_MAP
>       number_of_objects 3
>       number_of_groups 2
>       temp_min_distance_group_placement 30
>   elseif MEDIUM_MAP
>       number_of_objects 3
>       number_of_groups 3
>       temp_min_distance_group_placement 30
>   elseif LARGE_MAP
>       number_of_objects 3
>       number_of_groups 3
>       temp_min_distance_group_placement 30
>   elseif HUGE_MAP
>       number_of_objects 4
>       number_of_groups 4
>       temp_min_distance_group_placement 30
>   elseif GIGANTIC_MAP
>       number_of_objects 4
>       number_of_groups 5
>       temp_min_distance_group_placement 30
>   elseif LUDIKRIS_MAP
>       number_of_objects 4
>       number_of_groups 26
>       temp_min_distance_group_placement 44
>   endif
>     group_placement_radius 2
>     set_tight grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   avoid_forest_zone 3
>   terrain_to_place_on CENTER_TERRAIN_TYPE
> }
> ```

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

Mended:

```rms
create_object GOLD {
  min_distance_to_players 40
  if TINY_MAP
      number_of_objects 3
      number_of_groups 2
      temp_min_distance_group_placement 30
  elseif SMALL_MAP
      number_of_objects 3
      number_of_groups 2
      temp_min_distance_group_placement 30
  elseif MEDIUM_MAP
      number_of_objects 3
      number_of_groups 3
      temp_min_distance_group_placement 30
  elseif LARGE_MAP
      number_of_objects 3
      number_of_groups 3
      temp_min_distance_group_placement 30
  elseif HUGE_MAP
      number_of_objects 4
      number_of_groups 4
      temp_min_distance_group_placement 30
  elseif GIGANTIC_MAP
      number_of_objects 4
      number_of_groups 5
      temp_min_distance_group_placement 30
  elseif LUDIKRIS_MAP
      number_of_objects 4
      number_of_groups 26
      temp_min_distance_group_placement 44
  endif
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
  avoid_forest_zone 3
  terrain_to_place_on CENTER_TERRAIN_TYPE
}
```

The rest is in order. I take for granted that `CENTER_TERRAIN_TYPE` is defined in a part you did not send.

---

### 251

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
> number_of_objects 4
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 27
> max_distance_to_players 19
> min_distance_group_placement 7
> max_distance_to_other_zones 7
> }
>
> create_object GOLD
> {
> number_of_objects 3
> number_of_groups 2
> group_placement_radius 2
> set_tight_grouping
>   set_loose_grouping
> set_gaia_object_only
> min_distance_to_players 40
> set_scaling_to_map_size
> temp_min_distance_group_placement 20
> min_distance_group_placement 12
> }
>
> create_object STONE
> {
> number_of_objects 3
> number_of_groups 1
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> min_distance_to_players 40
> set_scaling_to_map_size
> temp_min_distance_group_placement 20
> min_distance_group_placement 12
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `STONE` must lie at least 27 tiles from the players and at most 19. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object STONE
{
number_of_objects 4
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 19
max_distance_to_players 27
min_distance_group_placement 7
max_distance_to_other_zones 7
}
```

**2.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object GOLD
{
number_of_objects 3
number_of_groups 2
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
min_distance_to_players 40
set_scaling_to_map_size
temp_min_distance_group_placement 20
min_distance_group_placement 12
}
```

**3.** `create_object STONE` has no closing `}`. That one sign keeps the commands apart.

```rms
create_object STONE
{
number_of_objects 3
number_of_groups 1
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
min_distance_to_players 40
set_scaling_to_map_size
temp_min_distance_group_placement 20
min_distance_group_placement 12
}
```

I have read it, not played it: generate it once and look.

---

### 252

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <OBJECTS_GENERATION>
> if HUGE_MAP
> if NO_RANDOM_STONE
> else
> create_object STONE
> {
>   if EXTRA_LOW_RANDOM_STONE
>      number_of_groups           4
>      number_of_objects          rnd(1, 4)
>      group_variance             1
>      group_placement_radius     2
>   elseif LOW_RANDOM_STONE
>      number_of_groups           4
>      number_of_objects          3
>      group_variance             1
>      group_placement_radius     2
>   elseif STANDARD_RANDOM_STONE
>      number_of_groups           4
>      number_of_objects          4
>      group_variance             1
>      group_placement_radius     2
>   elseif HIGH_RANDOM_STONE
>      number_of_groups           4
>      number_of_objects          5
>      group_variance             1
>      group_placement_radius     2
>   elseif EXTRA_HIGH_RANDOM_STONE
>      number_of_groups           4
>      number_of_objects          6
>      group_variance             1
>      group_placement_radius     2
>   endif
>
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  14
> }
> endif
> endif
>
> if GIGANTIC_MAP
> if NO_RANDOM_STONE
> else
> create_object STONE
> {
>   if EXTRA_LOW_RANDOM_STONE
>      number_of_groups           5
>      number_of_objects          2
>      group_variance             1
>      group_placement_radius     2
>   elseif LOW_RANDOM_STONE
>      number_of_groups           5
>      number_of_objects          3
>      group_variance             1
>      group_placement_radius     2
>   elseif STANDARD_RANDOM_STONE
>      number_of_groups           5
>      number_of_objects          4
>      group_variance             1
>      group_placement_radius     2
>   elseif HIGH_RANDOM_STONE
>      number_of_groups           5
>      number_of_objects          5
>      group_variance             1
>      group_placement_radius     2
>   elseif EXTRA_HIGH_RANDOM_STONE
>      number_of_groups           5
>      number_of_objects          6
>      group_variance             1
>      group_placement_radius     2
>   endif
>
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  14
> }
> endif
> endif
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 4)` falls in two. Write it in one piece: `rnd(1,4)`.

Put this in its place:

```rms
create_object STONE
{
  if EXTRA_LOW_RANDOM_STONE
     number_of_groups           4
     number_of_objects rnd(1,4)
     group_variance             1
     group_placement_radius     2
  elseif LOW_RANDOM_STONE
     number_of_groups           4
     number_of_objects          3
     group_variance             1
     group_placement_radius     2
  elseif STANDARD_RANDOM_STONE
     number_of_groups           4
     number_of_objects          4
     group_variance             1
     group_placement_radius     2
  elseif HIGH_RANDOM_STONE
     number_of_groups           4
     number_of_objects          5
     group_variance             1
     group_placement_radius     2
  elseif EXTRA_HIGH_RANDOM_STONE
     number_of_groups           4
     number_of_objects          6
     group_variance             1
     group_placement_radius     2
  endif

  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  14
}
```

Everything else may stay as it is. Generate the map and see.

---

### 253

> **They ask:** Is anything wrong here?
>
> ```rms
> <OBJECTS_GENERATION>
> /* Villager placement - automatic count based on civilization */
> create_object VILLAGER
> {
>   set_place_for_every_player            /* Places VILLAGER for each player land */
>   min_distance_to_players       3    /* Minimum distance of VILLAGER generation from player origin */
>   max_distance_to_players       5    /* Maximum distance of VILLAGER generation from player origin */
> }
> /* Birds */
> create_object BIRDS_A
> {
>   number_of_objects           4      /* Number of BIRDS_A per group */
>   number_of_groups                3        /* Number of BIRDS_A groups */
>   group_variance            2           /* BIRDS_A randomly varied by up to the amount specified */
>   set_scaling_to_map_size              /* Scales object amount to map size */
> }
> ```

**Vitruvius:** This piece is sound: every one of the 2 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 254

> **They ask:** I get the wrong case on some settings.
>
> ```rms
> <OBJECTS_GENERATION>
> if DESERT_MAP
> create_object PALMTREE
> {
>   number_of_objects          20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> elseif ALPINE_MAP
> create_object PINETREE
> {
>   number_of_objects          20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> else if FROZEN_MAP
> create_object SNOWPINETREE
> {
>   number_of_objects          20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> else
> create_object OAKTREE
> {
>   number_of_objects          20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> endif
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Mended:

```rms
if DESERT_MAP
create_object PALMTREE
{
  number_of_objects          20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}
elseif ALPINE_MAP
create_object PINETREE
{
  number_of_objects          20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}
elseif FROZEN_MAP
create_object SNOWPINETREE
{
  number_of_objects          20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}
else
create_object OAKTREE
{
  number_of_objects          20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}
endif
```

I found nothing else wrong in what you sent.

---

### 255

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
>   #const PLAYER_FOREST_MAX_HEIGHT 7
>   #const PLAYER_FOREST_SPAWN_AVOIDANCE 0
>   #const PLAYER_FOREST_TEAM_DEDUCTION 0.72
>   #const PLAYER_FOREST_POND_TILES 8
>   #const PLAYER_FOREST_POND_CLUMPS 1
>
>   #include_drs includes/forest.inc
>
>   create_terrain COASTAL_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain COASTAL_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain COASTAL_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain COASTAL_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     beach_terrain BEACH_TERRAIN
>   }
>
>   #const PLAYER_FOREST_TILES 105
>   #const PLAYER_FOREST_CLUMPS 6
>
>   #const PLAYER_FOREST_AVOIDANCE 4
>   #const PLAYER_FOREST_AVOIDANCE_EXTERNAL 0
>   #const PLAYER_FOREST_MIN_HEIGHT 0
>   #const PLAYER_FOREST_MAX_HEIGHT 7
>   #const PLAYER_FOREST_SPAWN_AVOIDANCE = 0
>   #const PLAYER_FOREST_TEAM_DEDUCTION 0.72
>
>   #include_drs includes/forest.inc
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain COASTAL_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 2
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain COASTAL_TERRAIN
>     land_percent 4
>     number_of_clumps 128
>     beach_terrain BEACH_TERRAIN
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>   }
> ```

**Vitruvius:** Wrong:

```rms
#const PLAYER_FOREST_SPAWN_AVOIDANCE = 0
```

Right:

```rms
#const PLAYER_FOREST_SPAWN_AVOIDANCE 0
```

`#const` takes no `=`. Only spaces stand between the name and its number.

---

### 256

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SEA_ROCKS_2
> {
>   number_of_objects 4
>   number_of_groups 3
>   group_variance 3
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on WATER
>   min_distance_to_players 25
>   temp_min_distance_group_placement 13
>   group_placement_radius 4
>   set_loose_grouping
> }
>
> if DE_AVAILABLE
> create_object SEA_ROCKS_2
> {
>   number_of_objects 2
>   set_scaling_to_map_size
>   min_distance_to_players 30
>   temp_min_distance_group_placement 30
>   second_object SHIPWRECK
> }
> create_object SEA_ROCKS_1
> {
>   number_of_objects 2
>   set_scaling_to_map_size
>   Min_distance_to_players 30
>   temp_min_distance_group_placement 30
>   second_object SHIPWRECK2
> }
> else
> start_random
> percent_chance 80
> create_object SHIPWRECK
> {
>   number_of_objects 2
>   set_scaling_to_map_size
>   min_distance_to_players 30
>   temp_min_distance_group_placement 30
> }
> percent_chance 50
> create_object SHIPWRECK2
> {
>   number_of_objects 2
>   set_scaling_to_map_size
>   min_distance_to_players 30
>   temp_min_distance_group_placement 30
> }
> end_random
> endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** Commands are written in small letters only. `Min_distance_to_players` is not the same word as `min_distance_to_players`, so the game does not know it.

```rms
create_object SEA_ROCKS_1
{
  number_of_objects 2
  set_scaling_to_map_size
  min_distance_to_players 30
  temp_min_distance_group_placement 30
  second_object SHIPWRECK2
}
```

**2.** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

```rms
start_random
percent_chance 50
create_object SHIPWRECK
{
  number_of_objects 2
  set_scaling_to_map_size
  min_distance_to_players 30
  temp_min_distance_group_placement 30
}
percent_chance 50
create_object SHIPWRECK2
{
  number_of_objects 2
  set_scaling_to_map_size
  min_distance_to_players 30
  temp_min_distance_group_placement 30
}
end_random
```

The rest is in order.

---

### 257

> **They ask:** What is wrong in this part of my map?
>
> > *[Map of 3,317 characters, whole in the lesson itself.]*

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Mended:

```rms
create_object DEER
{
  start_random
    percent_chance 50  number_of_objects 4
    percent_chance 50  number_of_objects 3
  end_random
  number_of_groups 1
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  if EMPIRE_WARS
    min_distance_to_players 24
    avoid_actor_area 6023
    avoid_actor_area 12  /* gold */
    avoid_actor_area 14  /* berries */
    avoid_actor_area 1409  /* berries with extra distance */
  else
  start_random
    percent_chance 20
      min_distance_to_players 14
      avoid_actor_area 6013
    percent_chance 20
      min_distance_to_players 16
      avoid_actor_area 6015
    percent_chance 20
      min_distance_to_players 18
      avoid_actor_area 6017
    percent_chance 20
      min_distance_to_players 21
      avoid_actor_area 6020
    percent_chance 20
      min_distance_to_players 24
      avoid_actor_area 6023
  end_random
  endif
  find_closest
  avoid_forest_zone 2
  avoid_cliff_zone 3
  max_distance_to_other_zones 2
  min_distance_group_placement 2
}
```

Nothing else here troubles me. Try it in the game.

---

### 258

> **They ask:** Please find the mistake.
>
> ```rms
> /* triple */
> /*
> create_player_lands
> {
>   terrain_type WATER
>   land_percent 100
>   border_fuzziness 20
>   clumping_factor 20
>   if TINY_MAP
>     bottom_border 37
>     top_border 37
>     left_border  37
>     right_border 37
>   else
>     bottom_border rnd(31,37)
>     top_border rnd(31,37)
>     left_border rnd(31,37)
>     right_border rnd(31,37)
>   endif
>   zone 1
> }
> */
>
> /* =================================================================================================== */
> <ELEVATION_GENERATION>
>
> create_elevation 2
> {
>   base_terrain DIRT
>   number_of_clumps 8
>   if TINY_MAP number_of_tiles 1400
>   elseif SMALL_MAP number_of_tiles 2100
>   elseif MEDIUM_MAP number_of_tiles 2800
>   elseif LARGE_MAP number_of_tiles 4000
>   elseif HUGE_MAP number_of_tiles 4800
>   elseif GIGANTIC_MAP number_of_tiles 5800
>   elseif LUDIKRIS_MAP number_of_tiles 23000
>   set_scale_by_groups
>   enable_balanced_elevation
> }
> ```

**Vitruvius:** The `endif` that belongs to `if TINY_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

The piece mended:

```rms
create_elevation 2
{
  base_terrain DIRT
  number_of_clumps 8
  if TINY_MAP number_of_tiles 1400
  elseif SMALL_MAP number_of_tiles 2100
  elseif MEDIUM_MAP number_of_tiles 2800
  elseif LARGE_MAP number_of_tiles 4000
  elseif HUGE_MAP number_of_tiles 4800
  elseif GIGANTIC_MAP number_of_tiles 5800
  elseif LUDIKRIS_MAP number_of_tiles 23000
  endif
  set_scale_by_groups
  enable_balanced_elevation
}
```

The rest is in order.

---

### 259

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object ONGRID_PLACEHOLDER_2 {
>   set_place_for_every_player
>   actor_area_to_place_in 1
>   actor_arrea 1012
>   actor_area_radius 12
>   set_gaia_object_only
> }
> create_object ONGRID_PLACEHOLDER_2 {
>   set_place_for_every_player
>   actor_area_to_place_in 1
>   actor_area 1015
>   actor_area_radius 15
>   set_gaia_object_only
> }
> create_object ONGRID_PLACEHOLDER_2 {
>   set_place_for_every_player
>   actor_area_to_place_in 1
>   actor_area 1020
>   actor_area_radius 20
>   set_gaia_object_only
> }
> create_object ONGRID_PLACEHOLDER_2 {
>   set_place_for_every_player
>   actor_area_to_place_in 1
>   actor_area 1026
>   actor_area_radius rnd(24,28)
>   set_gaia_object_only
> }
> create_object ONGRID_PLACEHOLDER_2 {
>   set_place_for_every_player
>   actor_area_to_place_in 1
>   actor_area 1030
>   actor_area_radius rnd(28,32)
>   set_gaia_object_only
> }
> create_object ONGRID_PLACEHOLDER_2 {
>   set_place_for_every_player
>   actor_area_to_place_in 1
>   actor_area 1036
>   actor_area_radius rnd(34,38)
>   set_gaia_object_only
> }
>
> create_object VILLAGER {
>   set_place_for_every_player
>   actor_area_to_place_in 1006
>   temp_min_distance_group_placement 3
>   actor_area 777
>   max_distance_to_players 20
>   set_circular_placement
> }
> if REGICIDE  create_object KING
> else create_object SCOUT
> endif
> {
>   set_place_for_every_player
>   actor_area_to_place_in 1006
>   avoid_actor_area 777
>   max_distance_to_players
>   set_circular_placement
> }
> if REGICIDE
>   create_object VILLAGER {
>     number_of_objects 7
>     set_place_for_every_player
>     actor_area_to_place_in 1010
>     avoid_actor_area 1006
>     max_distance_to_players 20
> }
> set_circular_placement
>   create_object CASTLE {
>     set_place_for_every_player
>     terrain_to_place_on DLC_DESERTGAVEL
>     avoid_actor_area 1010
>     find_closest
>     min_distance_group_placement 4
>     max_distance_to_players 20
>     set_circular_placement
>   }
> endif
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** In `create_object ONGRID_PLACEHOLDER_2` the word `actor_arrea` is misspelt. It should be `actor_area`. There is no error message for this, so the line simply does nothing.

```rms
create_object ONGRID_PLACEHOLDER_2 {
  set_place_for_every_player
  actor_area_to_place_in 1
  actor_area 1012
  actor_area_radius 12
  set_gaia_object_only
}
```

**2.** `max_distance_to_players` stands there without its number. It needs one. Which you had, I cannot see; I wrote 20, so change it if you meant another.

```rms
else create_object SCOUT
endif
{
  set_place_for_every_player
  actor_area_to_place_in 1006
  avoid_actor_area 777
  max_distance_to_players 20
  set_circular_placement
}
```

**3.** The block of `create_object VILLAGER` is closed one line too early, and `set_circular_placement` is left outside. A setting counts only between the braces.

```rms
create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  actor_area_to_place_in 1010
  avoid_actor_area 1006
  max_distance_to_players 20
  set_circular_placement
}
```

**4.** There is no `DLC_DESERTGAVEL`. The name is `DLC_DESERTGRAVEL`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_object CASTLE {
  set_place_for_every_player
  terrain_to_place_on DLC_DESERTGRAVEL
  avoid_actor_area 1010
  find_closest
  min_distance_group_placement 4
  max_distance_to_players 20
  set_circular_placement
}
```

I have read it, not played it: generate it once and look. I take for granted that `ONGRID_PLACEHOLDER_2` is defined in a part you did not send.

---

### 260

> **They ask:** There is no SNOW_PINE_TREE on my map at all.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object RELIC {
>   number_of_objects 2
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 30
>   terrain_to_place_on ICE
> }
> create_object RELIC {
>   number_of_objects 1
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 20
>   terrain_to_place_on SHALLOW
> }
> create_object RELIC {
>   number_of_objects 2
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 20
>   terrain_to_place_on DLC_NEWSHALLOW
> }
>
> /* fish */
> create_object SHORE_FISH {
>   number_of_objects 9320
>   set_gaia_object_only
>   temp_min_distance_group_placement 4
>   place_on_forest_zone
> }
>
> create_object SALMON {
>   number_of_objects 2
>   set_gaia_object_only
>   temp_min_distance_group_placement 20
>   terrain_to_place_on DLC_NEWSHALLOW
> }
> create_object SALMON {
>   number_of_objects 2
>   set_gaia_object_only
>   temp_min_distance_group_placement 20
>   terrain_to_place_on DLC_NEWSHALLOW
> }
>
> create_object FISH {
>   number_of_objects 9320
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   temp_min_distance_group_placement 5
> }
>
> /* stragglers */
> create_object SNOW_PINE_TREE {
>   number_of_objects 5
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 4
>   set_circular_placement
>   min_distance_group_placement 1
>   layer_to_place_on SNOW_STRONG
> }
> create_object SNOW_PINE_TREE {
>   number_of_objects 12
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 9
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
>   layer_to_place_on SNOW_LIGHT
> }
> ```

**Vitruvius:** In `create_object SNOW_PINE_TREE` the least distance, 6, is greater than the greatest, 4. The game finds no such place and lays nothing, without a word.

Here it is as it should be:

```rms
create_object SNOW_PINE_TREE {
  number_of_objects 5
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  set_circular_placement
  min_distance_group_placement 1
  layer_to_place_on SNOW_STRONG
}
```

The rest of the piece is sound. The game has the last word.

---

### 261

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <TERRAIN_GENERATION>
> if AMAZTUN_FFA
>
> #define AMAZTUN_RANDFOREST
>
> endif
>
> if AMAZTUN_RANDFOREST
>
>    create_terrain LAYER_F
> {
>    base_terrain LAYER_E
>   land_percent                   1000
>   number_of_clumps               1000
> }
>
>    create_terrain LAYER_F
> {
>    base_terrain LAYER_E
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>    create_terrain LAYER_F
> {
>    base_terrain LAYER_E
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>    create_terrain LAYER_F
> {
>    base_terrain LAYER_E
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>    create_terrain WOODIES_B
> {
>    base_terrain LAYER_F
>   land_percent     3
>   number_of_clumps               6
>   set_avoid_player_start_areas  12
>   set_scale_by_groups
> }
>
> endif
>
>    create_terrain LAYER_C
> {
>    base_terrain LAYER_F
>   land_percent                   100
>   number_of_clumps               1000
> }
> ```

**Vitruvius:** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

So it should stand:

```rms
create_terrain LAYER_F
{
   base_terrain LAYER_E
  land_percent                   100
  number_of_clumps               1000
}
```

The rest of the piece is sound. The game has the last word.

---

### 262

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands
> {
>   land_id 4
>   land_percent 1
>   top_border 5
>   bottom_border 5
>   right_border 5
>   left_border 5
>   terrain_type GRASS
>   base_size 9
> }
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   number_of_tiles 900
>   top_border 32
>   bottom_border 32
>   right_border 32
>   left_border 32
> }
>
> <ELEVATION_GENERATION>
> create_elevation 2
> {
>   base_terrain GRASS
>   number_of_tiles 1250
>   number_of_clumps 24
>   set_scale_by_groups
> }
>
> <CLIFF_GENERATION>
> min_length_of_cliff 5
> max_length_of_cliff 8
> min_distance_cliffs 10
> if TINY_MAP
>   min_number_of_cliffs 15
>   max_number_of_cliffs 17
> elseif SMALL_MAP
>   min_number_of_cliffs 19
>   max_number_of_cliffs 21
> elseif MEDIUM_MAP
>   min_number_of_cliffs 23
>   max_number_of_cliffs 25
> elseif LARGE_MAP
>   min_number_of_cliffs 27
>   max_number_of_cliffs 29
> elseif HUGE_MAP
>   min_number_of_cliffs 31
>   max_number_of_cliffs 33
> elseif GIGANTIC_MAP
>   min_number_of_cliffs 35
>   max_number_of_cliffs 37
> endif
>
> <TERRAIN_GENERATION>
> create_terrain BEACH
> {
>   base_terrain WATER
>   land_percent 100
> }
> create_terrain GRASS2
> {
>   base_terrain BEACH
>   land_percent 100
>   spacing_to_other_terrain_types 10
> }
> create_terrain WATER
> {
>   base_terrain BEACH
>   land_percent 1
>   number_of_clumps 24
>   set_scale_by_groups
> }
> create_terrain BAMBOO
> {
>   base_terrain GRASS
>   land_percent 10
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> create_terrain JUNGLE
> {
>   base_terrain GRASS2
>   land_percent 1
>   number_of_clumps 10
>   set_scale_by_groups
> }
> create_terrain DIRT
> {
>   base_terrain GRASS
>   land_percent 10
>   number_of_clumps 24
>   set_scale_by_groups
> }
>
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER
> {
>   set_place_for_every_player
>   min_distance_to_players 0
>   max_distance_to_players 0
> }
> create_object VILLAGER
> {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 6
> }
> create_object SCOUT
> {
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 7
> }
> create_object GOLD /* primary */
> {
>     number_of_objects          7
>     group_placement_radius     3
>     set_tight_grouping
>     set_place_for_every_player
>     min_distance_to_players    12
>     max_distance_to_players    16
>     min_distance_group_placement  7
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

```rms
create_player_lands
{
  land_percent 1
  top_border 5
  bottom_border 5
  right_border 5
  left_border 5
  terrain_type GRASS
  base_size 9
}
```

**2.** You give the size of `create_land` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_land
{
  terrain_type WATER
  land_percent 100
  top_border 32
  bottom_border 32
  right_border 32
  left_border 32
}
```

**3.** In `create_object SCOUT` the least distance, 9, is greater than the greatest, 7. The game finds no such place and lays nothing, without a word.

```rms
create_object SCOUT
{
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

**4.** For things that belong to nobody, such as GOLD, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

```rms
create_object GOLD /* primary */
{
    number_of_objects          7
    group_placement_radius     3
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players    12
    max_distance_to_players    16
    min_distance_group_placement  7
}
```

The rest of the piece is sound. The game has the last word.

---

### 263

> **They ask:** My ACCACIASTUMP never appears, and the block looks right to me.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object ACCACIASTUMP
> {
>   number_of_objects             2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       4
>   max_distance_to_players       5
>   set_circular_placement
>   min_distance_group_placement  2
> }
> create_object ACCACIASTUMP
> {
>   number_of_objects             3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       8
>   set_circular_placement
>   min_distance_group_placement  2
> }
>
> create_object ACCACIASTUMP
> {
>   number_of_objects          60
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    20
>   max_distance_to_players    1
>   set_circular_placement
>   terrain_to_place_on CRACKEDIRT
> }
>
> create_object ACCACIASTUMP
> {
>   number_of_objects          20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
>   set_circular_placement
> }
> ```

**Vitruvius:** In `create_object ACCACIASTUMP` the least distance, 20, is greater than the greatest, 1. The game finds no such place and lays nothing, without a word.

Put this in its place:

```rms
create_object ACCACIASTUMP
{
  number_of_objects          60
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    1
  max_distance_to_players    20
  set_circular_placement
  terrain_to_place_on CRACKEDIRT
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `ACCACIASTUMP`, `CRACKEDIRT` are defined in a part you did not send.

---

### 264

> **They ask:** Find the bug in this.
>
> ```rms
> <OBJECTS_GENERATION>
> /* 2nd gold */
>
> if INFINITE_RESOURCES
> else
>
> create_object GOLD
> {
>   number_of_objects          4
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    13
>   max_distance_to_players    60
>   find_closest
>   avoid_actor_area 6159
>   max_distance_to_other_zones  5
>   avoid_forest_zone 2
>
>   actor_area 61
>   actor_area_radius 10
>
>     if EMPIRE_WARS
>
>   avoid_actor_area 171
>   avoid_actor_area 40
>   avoid_actor_area 94
>   avoid_actor_area 8
>   avoid_actor_area 9
>   avoid_actor_area 99
>   avoid_actor_area 80 /* blacksmith */
>   avoid_actor_area 51 /* barracks */
>
>     else
>
>   avoid_actor_area 14 /* kericek */
>   avoid_actor_area 12 /* Primary gold, only use if no ew */
>
>     endif
>
>     if GNR_SPLITSTARTGOLDS
>   avoid_actor_area 2670
>     endif
>
>   min_distance_group_placement 3
> }
>
> endif
>
> /* 3rd gold */
>
> if INFINITE_RESOURCES
> else
>
> create_object GOLD
> {
>   number_of_objects          3
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    19
>   max_distance_to_players    60
>   /* find_closest */
>   avoid_actor_area 6159
>   max_distance_to_other_zones  2
>   avoid_forest_zone 1
>
>   actor_area 62
>   actor_area_radius 5
>   avoid_actor_area 61
>
>     if EMPIRE_WARS
>
>   avoid_actor_area 171
>   avoid_actor_area 40
>   avoid_actor_area 94
>   avoid_actor_area 8
>   avoid_actor_area 9
>   avoid_actor_area 99
>   avoid_actor_area 80 /* blacksmith */
>   avoid_actor_area 51 /* barracks */
>
>     else
>
>   avoid_actor_area 14 /* kericek */
>   avoid_actor_area 12 /* Primary gold, only use if no ew */
>
>     endif
>
>     if GNR_SPLITSTARTGOLDS
>   avoid_actor_area 2670
>     endif
>
>   min_distance_group_placement 3
> }
>
> endif
> ```

**Vitruvius:** Nothing is broken here: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 265

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> { resource_delta rnd(-349,650) set_circular_placement number_of_objects 6 number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 15 max_distance_to_players 18 set_tight_grouping min_distance_group_placement 6 }
>
> create_object 有好果子吃
> { resource_delta rnd(-124,125) set_circular_placement number_of_objects rnd(5, 8) number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 19 max_distance_to_players 22 set_tight_grouping min_distance_group_placement 6 avoid_forest_zone 1 }
>
> create_object GOLD
> { resource_delta rnd(-799,1200) set_circular_placement number_of_objects 8 group_placement_radius 2 number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 24 max_distance_to_players 28 set_tight_grouping min_distance_group_placement 6 avoid_forest_zone 1 }
>
> create_object STONE
> { resource_delta rnd(-349,650) set_circular_placement number_of_objects 6 number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 24 max_distance_to_players 28 set_tight_grouping min_distance_group_placement 6 avoid_forest_zone 1 }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(5, 8)` falls in two. Write it in one piece: `rnd(5,8)`.

Mended:

```rms
create_object 有好果子吃
{ resource_delta rnd(-124,125) set_circular_placement number_of_objects rnd(5,8) number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 19 max_distance_to_players 22 set_tight_grouping min_distance_group_placement 6 avoid_forest_zone 1 }
```

Everything else may stay as it is. Generate the map and see.

---

### 266

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <OBJECTS_GENERATION>
> /* SPECIAL STUFF FOR REGICIDE */
> if REGICIDE
> create_object KING
> {
>   set_place_for_every_player
>   min_distance_to_players      6
>   max_distance_to_players      6
> }
> endif
>
> /* RESOURCES BY PLAYER */
>
> /* BOARS */
> create_object BOAR
> {
>   number_of_objects        1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      4
>   max_distance_to_players      4
> }
>
> /* BOARS */
> create_object BOAR
> {
>   number_of_objects        1
>   set_place_for_every_player
>   min_distance_to_players      5
>   max_distance_to_players      5
> }
>
> /* BAA BAA */
> create_object SHEEP
> {
>   number_of_objects        4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      8
>   max_distance_to_players      10
> }
>
> create_object SHEEP
> {
>   number_of_groups        2
>   number_of_objects        2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      12
>   max_distance_to_players      20
> }
>
> create_object MARLIN1
> {
>   terrain_to_place_on SHALLOW
>   number_of_objects        1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      2
>   max_distance_to_players      2
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own BOAR, so `set_place_for_every_player` needs it beside it, or nothing is placed.

Put this in its place:

```rms
create_object BOAR
{
  number_of_objects        1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      5
  max_distance_to_players      5
}
```

I found nothing else wrong in what you sent.

---

### 267

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_A
> {
>   base_terrain DLC_ROADGRAVEL        /* Terrain type to create new terrain from */
>   land_percent                8    /* Percentage of map covered in LAYER_A */
>   number_of_clumps            128    // Number of clumps
>   set_scale_by_groups            /* Scales clumps by map size */
> }
>
> create_terrain LAYER_B
> {
>   base_terrain LAYER_A          /* Terrain type to create new terrain from */
>   land_percent                8    /* Percentage of map covered in LAYER_B */
>   number_of_clumps            256    /* Number of LAYER_B clumps */
>   set_scale_by_groups            /* Scales clumps by map size */
>   terrain_mask                2    /* 2 - new terrain is masked over the base terrain */
>   clumping_factor        4    /* The extent to which terrain prefers to clump together near existing tiles */
> }
>
> create_terrain LAYER_C
> {
>   base_terrain LAYER_A          /* Terrain type to create new terrain from */
>   land_percent                8    /* Percentage of map covered in LAYER_C */
>   number_of_clumps            256    /* Number of LAYER_C clumps */
>   set_scale_by_groups            /*Scales clumps by map size */
>   clumping_factor        4    /* The extent to which terrain prefers to clump together near existing tiles */
> }
>
> create_terrain LAYER_E
> {
>   terrain_to_place_on GRASS
>   base_terrain LAYER_A          /* Terrain type to create new terrain from */
>   land_percent                8    /* Percentage of map covered in LAYER_E */
>   number_of_clumps            256    /* Number of LAYER_E clumps */
>   set_scale_by_groups            /* Scales clumps by map size */
>   clumping_factor        4    /* The extent to which terrain prefers to clump together near existing tiles */
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* Number of clumps */
```

**2.** Between `/*` and the first word a space is missing. Without it this is no remark to the game.

```rms
/* Scales clumps by map size */
```

**3.** In `create_terrain LAYER_E` stands `terrain_to_place_on GRASS`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain LAYER_E
{
  base_terrain LAYER_A          /* Terrain type to create new terrain from */
  land_percent                8    /* Percentage of map covered in LAYER_E */
  number_of_clumps            256    /* Number of LAYER_E clumps */
  set_scale_by_groups            /* Scales clumps by map size */
  clumping_factor        4    /* The extent to which terrain prefers to clump together near existing tiles */
}
```

Nothing else here troubles me. Try it in the game.

---

### 268

> **They ask:** Since my last change everyone starts with nothing.
>
> > *[Map of 3,225 characters, whole in the lesson itself.]*

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

Mended:

```rms
create_player_lands {
  terrain_type DIRT2
  land_percent 29
  other_zone_avoidance_distance 10
  base_size 12
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `UNDERBRRUSH_LEAVES`, `CLIFF_TERRAIN` are defined in a part you did not send.

---

### 269

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <OBJECTS_GENERATION>
> /* straggler trees */
> create_object DLC_DEADTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   set_circular_placement
>   min_distance_group_placement 1
> }
> create_object DLC_DEADTREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
> }
>
> /* middle gold */
> create_object GOLD {
>   terrain_to_place_on DIRT
>   number_of_objects 12
>   if TINY_MAP      number_of_groups 6
>   elseif SMALL_MAP  number_of_groups 7
>   elseif MEDIUM_MAP  number_of_groups 8
>   elseif LARGE_MAP  number_of_groups 10
>   elseif HUGE_MAP    number_of_groups 12
>   elseif GIGANTIC_MAP  number_of_groups 16
>   elseif LUDIKRIS_MAP  number_of_groups 30
>   endif
>   group_placement_radius 2
>   set_tight grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 6
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** Wrong:

```rms
set_tight grouping
```

Right:

```rms
set_tight_grouping
```

`set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

---

### 270

> **They ask:** The game acts as if the script ended in the middle.
>
> ```rms
> <OBJECTS_GENERATION>
> /* farmland trees
> create_object DLC_ACACIATREE {
>   number_of_objects 20
>   terrain_to_place_on DIRT
>   set_scaling_to_map_size
>   avoid_forest_zone 1
>   temp_min_distance_group_placement 5
>   min_distance_to_players 12
>   set_circular_placement
> }
> create_object OLIVE_TREE {
>   number_of_objects 20
>   terrain_to_place_on DIRT
>   set_scaling_to_map_size
>   avoid_forest_zone 1
>   temp_min_distance_group_placement 5
>   min_distance_to_players 12
>   set_circular_placement
> }
> create_object DLC_DRAGONTREE {
>   number_of_objects 20
>   terrain_to_place_on DIRT
>   set_scaling_to_map_size
>   avoid_forest_zone 1
>   temp_min_distance_group_placement 5
>   min_distance_to_players 12
>   set_circular_placement
> }
> ```

**Vitruvius:** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

Mended:

```rms
/* farmland trees */
```

The rest is in order.

---

### 271

> **They ask:** More than one thing is wrong here. Mend them.
>
> > *[Map of 3,001 characters, whole in the lesson itself.]*

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
if THEME_AMERICAN
  color_correction CC_JUNGLE
elseif THEME_COLD
  color_correction CC_WINTER
elseif THEME_AFRICAN
  color_correction CC_DESERT
elseif THEME_EASTERN
  color_correction CC_DESERT
elseif THEME_TROPICAL
  color_correction CC_JUNGLE
elseif THEME_MANGROVE
  color_correction CC_JUNGLE
elseif THEME_AUTUMN
  color_correction CC_AUTUMN
elseif THEME_AUTUMN_COLD
  color_correction CC_WINTER
endif
```

**2.** After `create_terrain BOG_TERRAIN` stands a second `}` that closes nothing. Take it out.

```rms
create_terrain BOG_TERRAIN
{
  base_terrain BASE_TERRAIN
  land_percent 4
  number_of_clumps 12
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 1
  height_limits 0 0
  set_flat_terrain_only
}
```

I have read it, not played it: generate it once and look. I take for granted that `BASE_TERRAIN`, `BASE_FOREST`, `BOG_TERRAIN` are defined in a part you did not send.

---

### 272

> **They ask:** The FORAGE near each town is missing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 68
>   max_distance_to_players 68
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 69
>   max_distance_to_players 69
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_scaling_to_map_size
>   min_distance_to_players 70
>   max_distance_to_players 70
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 71
>   max_distance_to_players 71
>   resource_delta -700
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own FORAGE, so `set_place_for_every_player` needs it beside it, or nothing is placed.

So it should stand:

```rms
create_object FORAGE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 70
  max_distance_to_players 70
  resource_delta -25
}
```

I have read it, not played it: generate it once and look. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 273

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <TERRAIN_GENERATION>
> #include_drs F_WaterMasking.inc
>
> /* PRIMARY FOREST */
>
> create_terrain LEAVES
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 1
>   land_percent                   4
>   number_of_clumps               18
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   spacing_to_other_terrain_types 2
>   number_of_clumps               1000
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   spacing_to_other_terrain_types 2
>   number_of_clumps               1000
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   spacing_to_other_terrain_types 2
>   number_of_clumps               1000
> }
>
> create_terrain GRASS
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               1000
> terrain_mask 2
> }
>
> create_terrain GRASS
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               1000
> terrain_mask 2
> }
>
> create_terrain GRASS
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               1000
> terrain_mask 2
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 7 blocks is closed, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 274

> **They ask:** Since my last change everyone starts with nothing.
>
> ```rms
> <PLAYER_SETUP>
> grouped_by_team
> ai_info_map_type CUSTOM 0 1 0
> behavior_version 1
>
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands
> {
>   land_id 1
>     terrain_type GRASS
>     number_of_tiles 100
>   base_size 22
>   circle_radius 40 0
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas
> }
>
> create_terrain LEAVES
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 4
> }
>
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
> }
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
> }
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
> }
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
> }
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

So it should stand:

```rms
create_player_lands
{
    terrain_type GRASS
    number_of_tiles 100
  base_size 22
  circle_radius 40 0
}
```

The rest of the piece is sound. The game has the last word.

---

### 275

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS2
>   spacing_to_other_terrain_types 3
>   land_percent 1
>   number_of_clumps 8
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> // PATCHES
> create_terrain DIRT3
> {
>   base_terrain GRASS
>   number_of_clumps 4
>   spacing_to_other_terrain_types 0
>   land_percent 4
>   set_scale_by_groups
> }
>
> create_terrain GRASS3
> {
>   base_terrain GRASS
>   number_of_clumps 6
>   spacing_to_other_terrain_types 0
>   land_percent 6
>   set_scale_by_groups
> }
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps 10
> spacing_to_other_terrain_types 3
> land_percent 35
> }
>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> number_of_clumps 6
> spacing_to_other_terrain_types 5
> land_percent 8
> }
> ```

**Vitruvius:** Wrong:

```rms
// PATCHES
```

Right:

```rms
/* PATCHES */
```

That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

---

### 276

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> /* small huts*/
> create_object DLC_AFRICANHUT_A {
>   number_of_objects 1
>   place_on_specific_land_id 1
>   set_gaia_object_only
>   set_gaia_unconvertible
>   terrain_to_place_on DLC_DRYGRASS
>   make_indestructible
> }
> create_object DLC_AFRICANHUT_B {
>   number_of_objects 1
>   place_on_specific_land_id 1
>   set_gaia_object_only
>   set_gaia_unconvertible
>   terrain_to_place_on DLC_DRYGRASS
>   make_indestructible
> }
> create_object DLC_AFRICANHUT_D {
>   number_of_objects 1
>   place_on_specific_land_id 1
>   set_gaia_object_only
>   set_gaia_unconvertible
>   terrain_to_place_on DLC_DRYGRASS
>   make_indestructible
> }
> create_object DLC_AFRICANHUT_E {
>   number_of_objects 1
>   place_on_specific_land_id 1
>   set_gaia_object_only
>   set_gaia_unconvertible
>   terrain_to_place_on DLC_DRYGRASS
>   make_indestructible
> }
> create_object DLC_AFRICANHUT_F {
>   number_of_objects 1
>   place_on_specific_land_id 1
>   set_gaia_object_only
>   set_gaia_unconvertible
>   terrain_to_place_on DLC_DRYGRASS
>   make_indestructible
> }
> create_object DLC_AFRICANHUT_G {
>   number_of_objcts 1
>   place_on_specific_land_id 1
>   set_gaia_object_only
>   set_gaia_unconvertible
>   terrain_to_place_on DLC_DRYGRASS
>   make_indestructible
> }
>
> create_object DLC_FENCE {
>   number_of_objects 9320
>   terrain_to_place_on MUD
>   set_gaia_object_only
>   set_gaia_unconvertible
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

```rms
/* small huts */
```

**2.** In `create_object DLC_AFRICANHUT_G` the word `number_of_objcts` is misspelt. It should be `number_of_objects`. There is no error message for this, so the line simply does nothing.

```rms
create_object DLC_AFRICANHUT_G {
  number_of_objects 1
  place_on_specific_land_id 1
  set_gaia_object_only
  set_gaia_unconvertible
  terrain_to_place_on DLC_DRYGRASS
  make_indestructible
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `MUD` is defined in a part you did not send.

---

[Next page](wounds_v1_10.md)
