# Bug and cure: real maps, broken and mended, page 31 of 35

### 881

> **They ask:** Please find the mistake.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR
> {
>      number_of_objects          1
>      number_of_groups     1
>      set_loose_grouping
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players    14
>      max_distance_to_players    20
> }
>
> create_object GOLD
> {
>      number_of_objects 5
>      number_of_groups 2
>      group_placement_radius 3
>      set_tight_grouping
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players 10
>      max_distance_to_players 16
>      min_distance_group_placement 5
>      max_distance_to_other_zones 7
> }
>
> create_object GOLD
> {
>      number_of_objects 4
>      number_of_groups 1
>      group_placement_radius 3
>      set_tight_grouping
>      set_place_for_every_player
>      min_distance_to_players 19
>      max_distance_to_players 25
>      min_distance_group_placement 6
>      max_distance_to_other_zones 7
> }
>
> create_object STONE
> {
>      number_of_objects 4
>      number_of_groups 2
>      group_placement_radius 3
>      set_tight_grouping
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players 10
>      max_distance_to_players 16
>      min_distance_group_placement 5
>      max_distance_to_other_zones 7
> }
>
> create_object STONE
> {
>      number_of_objects 4
>      number_of_groups 1
>      group_placement_radius 3
>      set_tight_grouping
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players 19
>      max_distance_to_players 25
>      min_distance_group_placement 6
>      max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own GOLD, so `set_place_for_every_player` needs it beside it, or nothing is placed.

Mended:

```rms
create_object GOLD
{
     number_of_objects 4
     number_of_groups 1
     group_placement_radius 3
     set_tight_grouping
     set_gaia_object_only
     set_place_for_every_player
     min_distance_to_players 19
     max_distance_to_players 25
     min_distance_group_placement 6
     max_distance_to_other_zones 7
}
```

The rest of the piece is sound. The game has the last word.

---

### 882

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 2
> {
>   base_terrain DIRT
>   number_of_clumps 8
>   if TINY_MAP number_of_tiles 1400
>   else if SMALL_MAP number_of_tiles 2100
>   elseif MEDIUM_MAP number_of_tiles 2800
>   elseif LARGE_MAP number_of_tiles 4000
>   elseif HUGE_MAP number_of_tiles 4800
>   elseif GIGANTIC_MAP number_of_tiles 5800
>   elseif LUDIKRIS_MAP number_of_tiles 23000
>   endif
>   set_scale_by_groups
>   enable_balanced_elevation
> }
>
> /* ===================================================================================================
> <TERRAIN_GENERATION>
>
> create_terrain GRASS
> {
>   base_terrain DIRT
>   number_of_clumps 100
>   spacing_to_other_terrain_types 3
>   land_percent 100
>   terrain_mask 1
> }
>
> create_terrain GRASS
> {
>   base_terrain DIRT
>   base_layer GRASS
>   number_of_clumps 100
>   spacing_to_other_terrain_types 5
>   land_percent 1000
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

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

**2.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* =================================================================================================== */
```

**3.** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

```rms
create_terrain GRASS
{
  base_terrain DIRT
  base_layer GRASS
  number_of_clumps 100
  spacing_to_other_terrain_types 5
  land_percent 100
}
```

I found nothing else wrong in what you sent.

---

### 883

> **They ask:** It works on some settings and not on others.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_BLEND_D
>   {
>     base_terrain SPAWN_TERRAIN
>
>     if SEASON_WINTER
>       land_percent 3
>       number_of_clumps 12
>     else
>       land_percent 6
>       number_of_clumps 24
>
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   if SEASON_WINTER
>     create_terrain SNOW_LIGHT
>     {
>       base_terrain SPAWN_TERRAIN
>       land_percent 12
>       number_of_clumps 32
>       clumping_factor -10
>       set_scale_by_groups
>       terrain_mask 1
>     }
>
>     create_terrain SNOW_LIGHT
>     {
>       base_terrain SPAWN_TERRAIN
>       land_percent 4
>       number_of_clumps 32
>       set_scale_by_groups
>       terrain_mask 1
>     }
>
>     create_terrain SNOW_LIGHT
>     {
>       base_terrain SPAWN_TERRAIN
>       land_percent 2
>       number_of_clumps 24
>       set_scale_by_groups
>       terrain_mask 1
>     }
>   endif
> ```

**Vitruvius:** `if SEASON_WINTER` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

The piece mended:

```rms
create_terrain SPAWN_BLEND_D
{
  base_terrain SPAWN_TERRAIN

  if SEASON_WINTER
    land_percent 3
    number_of_clumps 12
  else
    land_percent 6
    number_of_clumps 24
  endif

  set_scale_by_groups
  terrain_mask 1
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `SPAWN_BLEND_D`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 884

> **They ask:** Is anything wrong here?
>
> ```rms
> <OBJECTS_GENERATION>
> /* far gold */
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_actor_area 1022
>   max_distance_to_players 28
>   min_distance_group_placement 4
>   max_distance_to_other_zones 6
>   avoid_forest_zone 2
> }
>
> /* near stone */
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_actor_area 1014
>   max_distance_to_players 18
>   min_distance_group_placement 4
>   max_distance_to_other_zones 6
>   avoid_forest_zone 2
> }
>
> /* far stone */
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_actor_area 1018
>   max_distance_to_players 24
>   min_distance_group_placement 4
>   max_distance_to_other_zones 6
>   avoid_forest_zone 2
> }
> ```

**Vitruvius:** This piece is sound: every one of the 3 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 885

> **They ask:** Something in here is broken.
>
> ```rms
> <PLAYER_SETUP>
>
> random_placement
> ai_info_map_type CUSTOM 0 0 0
> behavior_version 1
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain WET_GRAVEL
>
> /* the ridge */
> create_land {
>   terrain_type GRAVEL
>   start_random
>     percent_chance 55 land_position 40 60
>     percent_chance 25 land_position 40 40
>     percent_chance 25 land_position 60 40
>     percent_chance 25 land_position 60 60
>   end_random
>   left_border 30  right_border 30  top_border 30  bottom_border 30
>   base_elevation 16
>   base_size 0
> }
>
> /* the lake */
> create_land {
>   terrain_type DLC_GRAVELBEACH
>   land_position 45 45
>   left_border 40  right_border 40  top_border 40  bottom_border 40
>   base_elevation 8
> }
> create_land {
>   terrain_type DLC_GRAVELBEACH
>   land_position 55 55
>   left_border 40  right_border 40  top_border 40  bottom_border 40
>   base_elevation 8
> }
> create_land {
>   terrain_type DLC_GRAVELBEACH
>   land_position 55 45
>   left_border 40  right_border 40  top_border 40  bottom_border 40
>   base_elevation 8
> }
> create_land {
>   terrain_type DLC_GRAVELBEACH
>   land_position 45 55
>   left_border 40  right_border 40  top_border 40  bottom_border 40
>   base_elevation 8
> }
>
> /* the player pits */
> create_player_lands {
>   terrain_type DLC_DESERTGRAVEL
>   base_elevation 0
>   base_size 10
>   circle_radius 48 0
>   other_zone_avoidance_distance 8
>   number_of_tiles 1336
> }
>
> /* =================================================================================================== */
> <ELEVATION_GENERATION>
>
> create_elevation 5 {
>   base_terrain WET_GRAVEL
>   number_of_tiles 9320
>   set_scale_by_size
>   number_of_clumps 9320
>   enable_balanced_elevation
> }
> ```

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

Put this in its place:

```rms
create_land {
  terrain_type GRAVEL
  start_random
    percent_chance 25 land_position 40 60
    percent_chance 25 land_position 40 40
    percent_chance 25 land_position 60 40
    percent_chance 25 land_position 60 60
  end_random
  left_border 30  right_border 30  top_border 30  bottom_border 30
  base_elevation 16
  base_size 0
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `WET_GRAVEL`, `GRAVEL` are defined in a part you did not send.

---

### 886

> **They ask:** One setting is ignored.
>
> ```rms
> <OBJECTS_GENERATION>
> /* extra gold */
> create_object GOLD {
>   if TINY_MAP
>     number_of_groups 4
>     number_of_objects 3
>     temp_min_distance_group_placement 42
>   elseif SMALL_MAP
>     number_of_groups 5
>     number_of_objects 3
>     temp_min_distance_group_placement 48
>   elseif MEDIUM_MAP
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 52
>   elseif LARGE_MAP
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 52
>   else
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 60
>   endif
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   min_distance_to_players 40
>   set_circular_placement
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS
>   min_distance_to_map_edge 2
> }
>
> /* extra stone */
> create_object STONE {
>   if TINY_MAP
>     number_of_objects 2
>     number_of_groups 3
>     temp_min_distance_group_placement 48
>   elseif SMALL_MAP
>     number_of_objects 2
>     number_of_groups 4
>     temp_min_distance_group_placement 52
>   elseif MEDIUM_MAP
>     number_of_groups 9320
>     number_of_objects 3
>     temp_min_distance_group_placement 52
>   elseif LARGE_MAP
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 52
>   elseif HUGE_MAP
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 66
>   else
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 60
>   endif
>     group_placement_radius 2
>     set_tight grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   min_distance_to_players 40
>   set_circular_placement
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS
>   min_distance_to_map_edge 2
> }
> ```

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

The piece mended:

```rms
create_object STONE {
  if TINY_MAP
    number_of_objects 2
    number_of_groups 3
    temp_min_distance_group_placement 48
  elseif SMALL_MAP
    number_of_objects 2
    number_of_groups 4
    temp_min_distance_group_placement 52
  elseif MEDIUM_MAP
    number_of_groups 9320
    number_of_objects 3
    temp_min_distance_group_placement 52
  elseif LARGE_MAP
    number_of_groups 9320
    number_of_objects 4
    temp_min_distance_group_placement 52
  elseif HUGE_MAP
    number_of_groups 9320
    number_of_objects 4
    temp_min_distance_group_placement 66
  else
    number_of_groups 9320
    number_of_objects 4
    temp_min_distance_group_placement 60
  endif
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
  min_distance_to_players 40
  set_circular_placement
  avoid_forest_zone 2
  terrain_to_place_on GRASS
  min_distance_to_map_edge 2
}
```

The rest is in order.

---

### 887

> **They ask:** More than one thing is wrong here. Mend them.
>
> > *[Map of 3,160 characters, whole in the lesson itself.]*

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

```rms
/* PLAYER START OBJECTS */
```

**2.** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

```rms
create_object BOAR
endif
{
   number_of_objects 3
   group_variance    1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    35
   min_distance_group_placement  5
}
```

**3.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
if TROPICAL_MAP
   create_object JUNGLETREE
elseif FROZEN_MAP
   create_object SNOWPINETREE
else
   create_object OAKTREE
endif
```

**4.** Commands are written in small letters only. `Terrain_size` is not the same word as `terrain_size`, so the game does not know it.

```rms
create_connect_all_players_land
{
  replace_terrain GRASS         GRASS
  replace_terrain GRASS2        GRASS2
  replace_terrain GRASS3        GRASS3
  replace_terrain LEAVES    LEAVES
  replace_terrain SNOW          SNOW
  replace_terrain GRASS_SNOW    GRASS_SNOW
  replace_terrain WATER         SHALLOW
  replace_terrain DEEP_WATER    SHALLOW
  replace_terrain JUNGLE        GRASS
  replace_terrain SNOW_FOREST   SNOW
  replace_terrain FOREST        GRASS
  terrain_cost    WATER         5
  terrain_cost    MED_WATER     7
  terrain_cost    ICE      5
  terrain_cost    JUNGLE        2
  terrain_cost    FOREST        2
  terrain_cost    SNOW_FOREST   2
  terrain_cost    GRASS         1
  terrain_cost    GRASS2        1
  terrain_cost    GRASS3        1
  terrain_cost    LEAVES        2
  terrain_cost    SNOW          1
  terrain_cost    GRASS_SNOW    1
  terrain_cost    BEACH         4
  terrain_size    WATER         2       1
  terrain_size    ICE           2       1
  terrain_size    MED_WATER     2       1
  terrain_size    GRASS         0       0
  terrain_size    LEAVES        0       0
  terrain_size    GRASS2        0       0
  terrain_size    GRASS3        0       0
  terrain_size    SNOW      0       0
  terrain_size    GRASS_SNOW    0       0
  terrain_size    JUNGLE        3       1
  terrain_size    FOREST        3       1
  terrain_size    SNOW_FOREST   3       1
  terrain_size    DESERT        0       0
  terrain_size    ROAD2         0       0
}
```

Everything else may stay as it is. Generate the map and see.

---

### 888

> **They ask:** Did I define this rightly?
>
> > *[Map of 4,684 characters, whole in the lesson itself.]*

**Vitruvius:** Name and number have changed places. First comes the name: `#const LURABLE_A 1139`.

Here it is as it should be:

```rms
#const LURABLE_A 1139
```

The rest of the piece is sound. The game has the last word.

---

### 889

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 1  number_of_tiles 5  land_position   0  42  }
> create_land {  terrain_type MED_WATER  base_size 1  number_of_tiles 5  land_position   0  58  }
> create_land {  terrain_type MED_WATER  base_size 1  number_of_tiles 5  land_position   0  60  }
> create_land {  terrain_type MED_AWTER  base_size 2  number_of_tiles 5  land_position   1  61  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   1  63  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   1  65  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   1  66  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   1  68  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   2  69  }
> ```

**Vitruvius:** Wrong:

```rms
create_land {  terrain_type MED_AWTER  base_size 2  number_of_tiles 5  land_position   1  61  }
```

Right:

```rms
create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   1  61  }
```

`MED_AWTER` is a slip for `MED_WATER`. Names must be right to the last letter, and the game gives no warning.

---

### 890

> **They ask:** I write comments the way I know from programming. Is that all right here?
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain LAYER_B
> {
>   base_terrain                   ROAD
>   number_of_clumps               1000
>   land_percent                   100
> }
>
>    create_terrain LAYER_C
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   rnd(6,9)
>   set_scale_by_size
> terrain_mask 1
> }
>
> /* COLOR CORRECTION CHUNK */
>
> if PH_DESERT
>   color_correction  CC_DESERT
> elseif PH_AFRICAN
>   color_correction  CC_DESERT
> elseif PH_TROPHICALSOUTH
>   color_correction  CC_JUNGLE
> elseif PH_TROPHICALEAST
>   color_correction  CC_JUNGLE
> elseif PH_AUTUMN
>   color_correction  CC_AUTUMN
> elseif PH_FROZEN
>   color_correction  CC_WINTER
> else
> endif
>
> <OBJECTS_GENERATION>
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> #define GNR_REGICIDE_SPECIALTOWER // only tower + king
>
> #define GNR_RESCLOSE
> #define GNR_EMP_W_LIMITED
>
> #define GNR_6KER
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
>
> #define GNR_GIVEHUNT
> #define GNR_HUNT4MODERN
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES_THREE
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
> #define GNR_STARTGOLD4M
> #define GNR_STARTSTONE3M
>
> #define GNR_STARTGS_5WBLOCK
>
> #define GNR_FARGMODERN_GIVE
> ```

**Vitruvius:** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

Here it is as it should be:

```rms
/* only tower + king */
```

I found nothing else wrong in what you sent.

---

### 891

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
> number_of_objects 5
> group_placement_radius 3
> set_tight_grouping
> set_place_for_every_player
> min_distance_to_players 13
> max_distance_to_players 19
> min_distance_group_placement 8
> max_distance_to_other_zones 7
> }
>
> create_object STONE
> {
> number_of_objects 4
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 27
> max_distance_to_players 20
> min_distance_group_placement 9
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
> min_distance_to_players 45
> set_scaling_to_map_size
> temp_min_distance_group_placement 25
> min_distance_group_placement 12
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** For things that belong to nobody, such as STONE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

```rms
create_object STONE
{
number_of_objects 5
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 13
max_distance_to_players 19
min_distance_group_placement 8
max_distance_to_other_zones 7
}
```

**2.** In `create_object STONE` the least distance, 27, is greater than the greatest, 20. The game finds no such place and lays nothing, without a word.

```rms
create_object STONE
{
number_of_objects 4
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 20
max_distance_to_players 27
min_distance_group_placement 9
max_distance_to_other_zones 7
}
```

**3.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object GOLD
{
number_of_objects 3
number_of_groups 2
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
min_distance_to_players 45
set_scaling_to_map_size
temp_min_distance_group_placement 25
min_distance_group_placement 12
}
```

Nothing else here troubles me. Try it in the game.

---

### 892

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
> number_of_objects 2
> set_tight_grouping
> set_place_for_every_player
> min_distance_to_players 12
> max_distance_to_players 14
> temp_min_distance_group_placement 10
> min_distance_group_placement 3
> terrain_to_place_on GRASS2
> }
>
> create_object STONE
> {
> number_of_objects 2
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 15
> max_distance_to_players 18
> temp_min_distance_group_placement 10
> min_distance_group_placement 3
> terrain_to_place_on GRASS2
> }
>
> create_object RELIC
> {
> number_of_objects 5
> min_distance_to_players 20
> min_distance_group_placement 5
> temp_min_distance_group_placement 35
> terrain_to_place_on GRASS
> }
> ```

**Vitruvius:** For things that belong to nobody, such as STONE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

Here it is as it should be:

```rms
create_object STONE
{
number_of_objects 2
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 12
max_distance_to_players 14
temp_min_distance_group_placement 10
min_distance_group_placement 3
terrain_to_place_on GRASS2
}
```

The rest of the piece is sound. The game has the last word.

---

### 893

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <PLAYER_SETUP>
> ai_info_map_type CUSTOM 0 0 0
> behavior_version 1
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain DLC_BEACH3
>
> create_player_lands {
>   terrain_type WET_SAND
>   land_percent 68
>   base_size 6
>   if TINY_MAP left_border 12 right_border 12 top_border 12 bottom_border 12 land_percent 68
>   elseif SMALL_MAP left_border 11 right_border 11 top_border 11 bottom_border 11 land_percent 68
>   elseif MEDIUM_MAP left_border 10 right_border 10 top_border 10 bottom_border 10 land_percent 70
>   elseif LARGE_MAP left_border 9 right_border 9 top_border 9 bottom_border 9 land_percent 72
>   elseif HUGE_MAP left_border 8 right_border 8 top_border 8 bottom_border 8 land_percent 80
>   elseif GIGANTIC_MAP left_border 7 right_border 7 top_border 7 bottom_border 7 land_percent 83
>   elseif LUDIKRIS_MAP left_border 5 right_border 5 top_border 5 bottom_border 5 land_percent 68
>   endif
>   border_fuzziness 20
>   clumping_factor 15
>   zone 1
>   base_elevation 1
> }
>
> /* =================================================================================================== */
> <ELEVATION_GENERATION>
>
> create_elevation 5 {
>   enable_balanced_elevation
>   base_terrain WET_SAND
>   if TINY_MAP
>     number_of_clumps 10
>     number_of_tiles 2000
>   elseif SMALL_MAP
>     number_of_clumps 14
>     number_of_tiles 2880
>   elseif MEDIUM_MAP
>     number_of_clumps 20
>     number_of_tiles 4000
>   elseif LARGE_MAP
>     number_of_clumps 27
>     number_of_tiles 5500
>   elseif HUGE_MAP
>     number_of_clumps 33
>     number_of_tiles 6720
>   elseif GIGANTIC_MAP
>     number_of_clumps 40
>     number_of_tiles 8000
>   else
>     number_of_clumps 160
>     number_of_tiles 32000
>   endif
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `WET_SAND` is defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 894

> **They ask:** How large will this get? I am confused by my own script.
>
> ```rms
> <TERRAIN_GENERATION>
>   if COLLAPSE
>     create_terrain FIRST_TRANSITION
>     {
>       base_terrain WATER_A
>       land_percent 100
>       number_of_clumps 512
>       set_scale_by_groups
>     }
>
>     create_terrain FIRST_TRANSITION
>     {
>       base_terrain WATER_A
>       land_percent 100
>       number_of_clumps 512
>       set_scale_by_groups
>     }
>
>     create_terrain FIRST_TRANSITION
>     {
>       base_terrain WATER_A
>       land_percent 100
>   number_of_tiles 400
>       number_of_clumps 512
>       set_scale_by_groups
>     }
>
>     create_terrain FIRST_TRANSITION
>     {
>       base_terrain WATER_A
>       land_percent 100
>       number_of_clumps 512
>       set_scale_by_groups
>     }
>   endif
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain FIRST_TRANSITION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>   }
> ```

**Vitruvius:** You give the size of `create_terrain FIRST_TRANSITION` twice, once in percent and once in tiles. Only one of them may stand there.

Mended:

```rms
create_terrain FIRST_TRANSITION
{
  base_terrain WATER_A
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

The rest is in order. I take for granted that `FIRST_TRANSITION`, `WATER_A` are defined in a part you did not send.

---

### 895

> **They ask:** Just show me the faulty line and its cure.
>
> > *[Map of 4,051 characters, whole in the lesson itself.]*

**Vitruvius:** Wrong:

```rms
top_border             0    /* Top border for extent of this land in percent*/
```

Right:

```rms
top_border             0    /* Top border for extent of this land in percent */
```

`*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

---

### 896

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> /* Big gold */
> create_object GOLD {
>   number_of_objects 6
>   number_of_groups 1
>   group_variance 2
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 25
>   group_placement_radius 3
>   set_tight_grouping
>   avoid_forest_zone 2
>   actor_area 102
>   actor_area_radius 15
>   min_distance_to_map_edge 4
> }
>
> /* Medium gold */
> create_object GOLD {
>   number_of_objects 4
>   number_of_groups 1
>   group_variance 1
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 25
>   group_placement_radius
>   set_tight_grouping
>   avoid_forest_zone 2
>   actor_area 103
>   actor_area_radius 15
>   avoid_actor_area 102
>   min_distance_to_map_edge 4
> }
>
> /* Small gold */
> create_object GOLD {
>   number_of_objects 3
>   number_of_groups 1
>   group_variance 0
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 25
>   group_placement_radius 3
>   set_tight_grouping
>   set_loose_grouping
>   avoid_forest_zone 2
>   actor_area 104
>   actor_area_radius 15
>   avoid_actor_area 102
>   avoid_actor_area 103
>   min_distance_to_map_edge 4
> }
>
> /* Big stone */
> create_object STONE {
>   number_of_objects 5
>   number_of_groups 1
>   group_variance 1
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 25
>   group_placement_radius 3
>   set_tight grouping
>   avoid_forest_zone 2
>   actor_area 105
>   actor_area_radius 15
>   min_distance_to_map_edge 4
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `group_placement_radius` stands there without its number. It needs one. Which you had, I cannot see; I wrote 3, so change it if you meant another.

```rms
create_object GOLD {
  number_of_objects 4
  number_of_groups 1
  group_variance 1
  set_scaling_to_player_number
  set_gaia_object_only
  min_distance_group_placement 5
  temp_min_distance_group_placement 25
  group_placement_radius 3
  set_tight_grouping
  avoid_forest_zone 2
  actor_area 103
  actor_area_radius 15
  avoid_actor_area 102
  min_distance_to_map_edge 4
}
```

**2.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object GOLD {
  number_of_objects 3
  number_of_groups 1
  group_variance 0
  set_scaling_to_player_number
  set_gaia_object_only
  min_distance_group_placement 5
  temp_min_distance_group_placement 25
  group_placement_radius 3
  set_tight_grouping
  avoid_forest_zone 2
  actor_area 104
  actor_area_radius 15
  avoid_actor_area 102
  avoid_actor_area 103
  min_distance_to_map_edge 4
}
```

**3.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object STONE {
  number_of_objects 5
  number_of_groups 1
  group_variance 1
  set_scaling_to_player_number
  set_gaia_object_only
  min_distance_group_placement 5
  temp_min_distance_group_placement 25
  group_placement_radius 3
  set_tight_grouping
  avoid_forest_zone 2
  actor_area 105
  actor_area_radius 15
  min_distance_to_map_edge 4
}
```

The rest is in order.

---

### 897

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
>
> ```rms
> <LAND_GENERATION>
> base_terrain BASE_FOREST
>
> /* Fill in center */
> create_land {
>   terrain_type CENTER_TERRAIN_TYPE
>   land_percent 100
>   left_border 18
>   right_border 18
>   top_border 18
>   bottom_border 18
>   border_fuzziness 100
>   land_position 50 50
>   zone 1
>   if TINY_MAP  circle_radius 34 0  base_size 30
>   elseif SMALL_MAP circle_radius 35 0  base_size 36
>   elseif MEDIUM_MAP circle_radius 37 0  base_size 42
>   elseif LARGE_MAP circle_radius 39 0  base_size 50
>   elseif HUGE_MAP circle_radius 40 0  base_size 55
>   elseif GIGANTIC_MAP circle_radius 40 0  base_size 60
>   elseif LUDIKRIS_MAP circle_radius 40 0  base_size 120
>   endif
>   other_zone_avoidance_distance 0
> }
>
> create_player_lands {
>   if LUDIKRIS_MAP base_size 25  number_of_tiles 5000
>   else base_size 16  number_of_tiles 2000
>   endif
>   terrain_type LAND_BASE_TILE
>   left_border 3 right_border 3 top_border 3 bottom_border 3
>   border_fuzziness 25
>   other_zone_avoidance_distance 15
> }
>
> /* =================================================================================================== */
>
> create_terrain FOREST_PATCH {
>   base_terrain CENTER_TERRAIN_TYPE
>   spacing_to_other_terrain_types 5
>   land_percent 1
>   number_of_clumps 3
>   set_scale_by_groups
>   set_avoid_player_start_areas 30
> }
> ```

**Vitruvius:** `create_terrain FOREST_PATCH` has no business in the section before it. Its own heading, `<TERRAIN_GENERATION>`, has been lost.

Put this in its place:

```rms
<TERRAIN_GENERATION>

create_terrain FOREST_PATCH {
  base_terrain CENTER_TERRAIN_TYPE
  spacing_to_other_terrain_types 5
  land_percent 1
  number_of_clumps 3
  set_scale_by_groups
  set_avoid_player_start_areas 30
}
```

The rest is in order. I take for granted that `BASE_FOREST`, `CENTER_TERRAIN_TYPE`, `LAND_BASE_TILE`, `FOREST_PATCH` are defined in a part you did not send.

---

### 898

> **They ask:** Please find the mistake.
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
>   land_id 3
> terrain_type GRASS
> land_percent 34
> base_size 12
> left_border 6
> right_border 6
> top_border 6
> bottom_border 6
> clumping_factor 12
> other_zone_avoidance_distance 9
> }
>
> if TINY_MAP
>
> create_land
> {
> terrain_type GRASS
> land_percent 3
> left_border 15
> right_border 15
> bottom_border 15
> top_border 15
> other_zone_avoidance_distance 8
> land_id 20
> zone 20
> }
>
> else
>
> create_land
> {
> terrain_type GRASS
> land_percent 1
> left_border 15
> right_border 15
> bottom_border 15
> top_border 15
> other_zone_avoidance_distance 8
> clumping_factor 10
> land_id 20
> zone 20
> }
>
> create_land
> {
> terrain_type GRASS
> land_percent 1
> left_border 15
> right_border 15
> bottom_border 15
> top_border 15
> other_zone_avoidance_distance 8
> clumping_factor 10
> land_id 21
> zone 21
> }
>
> endif
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

Mended:

```rms
create_player_lands
{
terrain_type GRASS
land_percent 34
base_size 12
left_border 6
right_border 6
top_border 6
bottom_border 6
clumping_factor 12
other_zone_avoidance_distance 9
}
```

I found nothing else wrong in what you sent.

---

### 899

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_ROCK {
>   base_terrain GRASS2
>   land_percent 100
>   number_of_clumps 9320
> }
> spacing_to_other_terrain_types 10
> create_terrain DIRT3 {
>   base_terrain DLC_ROCK
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 1
> }
> create_terrain GRAVEL {
>   base_terrain DLC_ROCK
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
> }
>
> create_terrain BUSH_FOREST {
>   base_terrain DIRT3
>   land_percent 1
>   number_of_clumps 20
>   spacing_to_other_terrain_types 1
>   set_scale_by_groups
> }
>
> /* cosmetic terrain mixing */
> create_terrain GRASS3 {
>   base_terrain GRASS2
>   land_percent 5
>   number_of_clumps 10
>   set_scale_by_groups
>   terrain_mask 1
> }
> create_terrain DLC_DRYGRASS {
>   base_terrain GRASS2
>   land_percent 5
>   number_of_clumps 10
>   set_scale_by_groups
>   terrain_mask 1
> }
> create_terrain DLC_JUNGLEGRASS {
>   base_terrain GRASS2
>   land_percent 5
>   number_of_clumps 10
>   set_scale_by_groups
>   terrain_mask 1
> }
> create_terrain MUD {
>   base_terrain GRASS2
>   land_percent 5
>   number_of_clumps 10
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> /* =================================================================================================== */
> <CONNECTION_GENERATION>
>
> create_connect_to_nonplayer_land {
>
>   replace_terrain GRASS2 WATER
>   replace_terrain DIRT3 WATER
>   replace_terrain BEACH SHALLOW
>   replace_terrain DLC_ROCK WATER
>   terrain_size GRASS2 1 0
>   terrain_size DIRT3 1 0
>   terrain_size DLC_ROCK 1 0
>   terrain_size BUSH_FOREST 1 0
>   terrain_size WATER 0 0
>   terrain_size BEACH 0 0
>   terrain_size SHALLOW 0 0
> }
>
> /* =================================================================================================== */
>
> create_object DLC_BOULDER_A {
>   number_of_objects 9320
>   set_scaling_to_map_size
>   terrain_to_place_on DEAD_FARM
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The block of `create_terrain DLC_ROCK` is closed one line too early, and `spacing_to_other_terrain_types 10` is left outside. A setting counts only between the braces.

```rms
create_terrain DLC_ROCK {
  base_terrain GRASS2
  land_percent 100
  number_of_clumps 9320
  spacing_to_other_terrain_types 10
}
```

**2.** `create_object DLC_BOULDER_A` has no business in the section before it. Its own heading, `<OBJECTS_GENERATION>`, has been lost.

```rms
<OBJECTS_GENERATION>

create_object DLC_BOULDER_A {
  number_of_objects 9320
  set_scaling_to_map_size
  terrain_to_place_on DEAD_FARM
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `GRAVEL`, `BUSH_FOREST`, `MUD`, `DEAD_FARM` are defined in a part you did not send.

---

### 900

> **They ask:** I added one line and nothing changes.
>
> > *[Map of 3,400 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects 5` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

Mended:

```rms
create_terrain ROAD
{
  base_terrain                   DLC_JUNGLELEAVES
  number_of_clumps               1000
  spacing_to_other_terrain_types 2
  land_percent                   100
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `DLC_JUNGLEROAD` is defined in a part you did not send.

---

### 901

> **They ask:** My random part has swallowed what comes after it.
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>
> /* ****************************************************** */
>
> start_random
>   percent_chance 100 #define WIC_TWO_RIVERS
>
> /* ****************************************************** */
>
>   if WIC_TWO_RIVERS
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_player_lands
> {
>   terrain_type GRASS2
>   land_percent 10
>   base_size 8
>   border_fuzziness 10
>   set_zone_by_team
>   other_zone_avoidance_distance 1
> }
>
> create_land
> {
>     terrain_type WATER
>     land_percent 20
>     right_border 28
>     left_border 64
>     top_border 1
>     bottom_border 20
>   border_fuzziness 15
>     clumping_factor 10
> }
>
> create_land
> {
>     terrain_type WATER
>     land_percent 20
>     right_border 64
>     left_border 28
>     top_border 20
>   bottom_border 1
>     border_fuzziness 15
>     clumping_factor 10
> }
> endif
> ```

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

The piece mended:

```rms
start_random
  percent_chance 100 #define WIC_TWO_RIVERS
end_random
```

The rest of the piece is sound. The game has the last word.

---

### 902

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <LAND_GENERATION>
>   base_terrain SLOPE_TERRAIN
>   enable_waves 0
>
>   create_land
>   {
>     terrain_type ISLAND_TERRAIN
>
>     if TINY_MAP
>       number_of_tiles 256
>       base_size 4
>     elseif SMALL_MAP
>       number_of_tiles 256
>       base_size 5
>     elseif MEDIUM_MAP
>       number_of_tiles 280
>       base_size 6
>     elseif LARGE_MAP
>       number_of_tiles 312
>       base_size 7
>     elseif HUGE_MAP
>       number_of_tiles 412
>       base_size 8
>     elseif GIGANTIC_MAP
>       number_of_tiles 422
>       base_size 8
>     elseif LUDIKRIS_MAP
>       number_of_tiles 1620
>       base_size 16
>     endif
>
>     top_border 30
>     right_border 30
>     left_border 30
>     bottom_border 30
>     land_position 50 50
>     land_id 420
>     zone 10
>     other_zone_avoidance_distance 8
>   }
> }
>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 256
>
>     if LUDIKRIS_MAP
>       base_size 8
>     else
>       base_size 4
>     endif
>
>     clumping_factor 15
>     other_zone_avoidance_distance 14
>     base_elevation 1
>     land_id 500
>   }
>
>   create_player_lands
>   {
>     terrain_type PLACEHOLDER_TERRAIN
>     land_percent 54
>
>     if LUDIKRIS_MAP
>       base_size 20
>     else
>       base_size 14
>
>     clumping_factor 15
>     other_zone_avoidance_distance 14
>     base_elevation 1
>
>     if TINY_MAP
>       circle_radius 34 0
>     elseif SMALL_MAP
>       circle_radius 34 0
>     elseif MEDIUM_MAP
>       circle_radius 35 0
>     elseif LARGE_MAP
>       circle_radius 37 0
>     elseif HUGE_MAP
>       circle_radius 38 0
>     elseif GIGANTIC_MAP
>       circle_radius 39 0
>     elseif LUDIKRIS_MAP
>       circle_radius 40 0
>     endif
>   }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** After `create_land` stands a second `}` that closes nothing. Take it out.

```rms
create_land
{
  terrain_type ISLAND_TERRAIN

  if TINY_MAP
    number_of_tiles 256
    base_size 4
  elseif SMALL_MAP
    number_of_tiles 256
    base_size 5
  elseif MEDIUM_MAP
    number_of_tiles 280
    base_size 6
  elseif LARGE_MAP
    number_of_tiles 312
    base_size 7
  elseif HUGE_MAP
    number_of_tiles 412
    base_size 8
  elseif GIGANTIC_MAP
    number_of_tiles 422
    base_size 8
  elseif LUDIKRIS_MAP
    number_of_tiles 1620
    base_size 16
  endif

  top_border 30
  right_border 30
  left_border 30
  bottom_border 30
  land_position 50 50
  land_id 420
  zone 10
  other_zone_avoidance_distance 8
}
```

**2.** The `endif` that belongs to `if LUDIKRIS_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
create_player_lands
{
  terrain_type PLACEHOLDER_TERRAIN
  land_percent 54

  if LUDIKRIS_MAP
    base_size 20
  else
    base_size 14
  endif

  clumping_factor 15
  other_zone_avoidance_distance 14
  base_elevation 1

  if TINY_MAP
    circle_radius 34 0
  elseif SMALL_MAP
    circle_radius 34 0
  elseif MEDIUM_MAP
    circle_radius 35 0
  elseif LARGE_MAP
    circle_radius 37 0
  elseif HUGE_MAP
    circle_radius 38 0
  elseif GIGANTIC_MAP
    circle_radius 39 0
  elseif LUDIKRIS_MAP
    circle_radius 40 0
  endif
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `SLOPE_TERRAIN`, `ISLAND_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 903

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <LAND_GENERATION>
>   create_land
>   {
>     terrain_type CORNER_FOREST
>     land_percent 100
>     top_border 70
>     right_border -20
>     left_border 70
>     bottom_border -20
>     land_position 90 90
>     border_fuzziness 6
>   }
>
>   create_land
>   {
>     terrain_type CORNER_FOREST
>     land_percent 100
>     top_border 70
>     right_border 70
>     left_border -20
>     bottom_border -20
>     land_position 10 90
>     border_fuzziness 6
>   }
>
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     number_of_tiles (512 * MAPSCALE_AREA)
>     number_of_clumps (32 * MAPSCALE_AREA)
>   }
>
> <CLIFF_GENERATION>
>   #include_drs includes/cliffs.inc
>   cliff_type CLIFF_TYPE
>
> <TERRAIN_GENERATION>
>   #include_drs includes/colour.inc
>   color_correction COLOUR_MOOD
> ```

**Vitruvius:** `create_elevation 5` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

So it should stand:

```rms
<ELEVATION_GENERATION>
  create_elevation 5
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    number_of_tiles (512 * MAPSCALE_AREA)
    number_of_clumps (32 * MAPSCALE_AREA)
  }
```

Nothing else here troubles me. Try it in the game. I take for granted that `CORNER_FOREST`, `BASE_TERRAIN` are defined in a part you did not send.

---

### 904

> **They ask:** My map behaves oddly. Is it this part?
>
> > *[Map of 4,667 characters, whole in the lesson itself.]*

**Vitruvius:** This piece is sound: every one of the 17 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `SPECIALJUNGLELEAVES` is defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 905

> **They ask:** I only changed a comment!
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain LAYER_A
> {
>   base_terrain                   CESTA
>   number_of_clumps               14
>   spacing_to_other_terrain_types 0
>   land_percent                   16
>   set_scale_by_size
> terrain_mask 1
> }
>
>    create_terrain LAYER_A
> {
>   base_terrain                   CESTA
>   number_of_clumps               14
>   spacing_to_other_terrain_types 0
>   land_percent                   16
>   set_scale_by_size
> terrain_mask 1
> }
>
>    create_terrain LAYER_A
> {
>   base_terrain                   CESTA
>   number_of_clumps               14
>   spacing_to_other_terrain_types 0
>   land_percent                   16
>   set_scale_by_size
> terrain_mask 1
> }
>
>    create_terrain LAYER_A
> {
>   base_terrain                   CESTA
>   number_of_clumps               14
>   spacing_to_other_terrain_types 0
>   land_percent                   16
>   set_scale_by_size
> terrain_mask 1
> }
>
>    create_terrain LAYER_A
> {
>   base_terrain                   CESTA
>   number_of_clumps               14
>   spacing_to_other_terrain_types 0
>   land_percent                   16
>   set_scale_by_size
> terrain_mask 1
> }
>
>    create_terrain LAYER_A
> {
>   base_terrain                   CESTA
>   number_of_clumps               14
>   spacing_to_other_terrain_types 0
>   land_percent                   16
>   set_scale_by_size
> terrain_mask 1
> }
>
>    create_terrain LAYER_A
> {
>   base_terrain                   CESTA
>   number_of_clumps               14
>   spacing_to_other_terrain_types 0
>   land_percent                   16
>   set_scale_by_size
> terrain_mask 1
> }
>
> <OBJECTS_GENERATION>
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> #define GNR_REGICIDE_SPECIALTOWER /* only tower + king
>
> #define GNR_RESCLOSE
> #define GNR_EMP_W_LIMITED
> #define EMP_W_GIVEKERSUB
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
>
> #define GNR_GIVEHUNT
> #define GNR_HUNT6MODERN
> #define GNR_HUNTGROUPS_2
> #define GNR_HUNTDIST_CL
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES_ONE
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
> #define GNR_STARTGOLD7M
> #define GNR_STARTSTONE4M
>
> #define GNR_STARTGS_0WBLOCK
>
> #define GNR_FARGMODERN_GIVE
> #define GNR_FARSMODERN_GIVE
>
> #define GNR_FARG_GENEROUSPLUS
> #define GNR_FARS_GENEROUSPLUS
>
> #define GNR_FARG_AVOID20PL
> #define GNR_FARS_AVOID20PL
>
> #define GNR_HOMESTRAGGLE
>
> #define GNR_GIVERELICS
> #define GNR_RELICMODERN_MEDIUM
>
> #define GNR_STANDARDFISH
> #define GNR_ABIRDS_ONLY
>
> #define GNR_MAPSTRAGGLE
> #define GNR_MAP15STRAGGLE
> ```

**Vitruvius:** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

The piece mended:

```rms
/* only tower + king */
```

I have read it, not played it: generate it once and look.

---

### 906

> **They ask:** Something in here is broken.
>
> ```rms
> <LAND_GENERATION>
>   if GENERATE_LAND_G
>     create_land
>     {
>       terrain_type SPAWN_TERRAIN
>       land_percent SPAWN_TILES
>       base_size 0
>
>       if 7_PLAYER_GAME
>         if TWO_A
>           if LOCH_ORIENTATION_B
>             land_position 45 75
>           elseif LOCH_ORIENTATION_A
>             land_position 25 45
>           endif
>         elseif TWO_B
>           if LOCH_ORIENTATION_B
>             land_position 55 25
>           elseif LOCH_ORIENTATION_A
>             land_position 75 55
>           endif
>         endif
>       elseif 8_PLAYER_GAME
>         if LOCH_ORIENTATION_B
>           land_position 55 25
>         elseif LOCH_ORIENTATION_A
>           land_position 75 55
>         endif
>       endif
>
>       if UNEVEN_TEAMS
>         assign_to AT_TEAM -10 0 0
>       else
>         if SWITCH_A
>           assign_to AT_TEAM 1 0 0
>         elseif SWITCH_B
>           assign_to AT_TEAM 2 0 0
>         endif
>       endif
>     }
>   endif
>
>   if GENERATE_LAND_H
>     create_land
>     {
>       terrain_type SPAWN_TERRAIN
>       land_percent SPAWN_TILES
>       base_size 0
>
>       if 7_PLAYER_GAME
>         if TWO_A
>           if LOCH_ORIENTATION_B
>             land_position 85 75
>           elseif LOCH_ORIENTATION_A
>             land_position 25 85
>           endif
>         elseif TWO_B
>           if LOCH_ORIENTATION_B
>             land_position 85 70
>           elseif LOCH_ORIENTATION_A
>             land_position 30 85
>           endif
>         endif
>       elseif 8_PLAYER_GAME
>         if LOCH_ORIENTATION_B
>           land_position 45 75
>         else if LOCH_ORIENTATION_A
>           land_position 25 45
>         endif
>       endif
>
>       if UNEVEN_TEAMS
>         assign_to AT_TEAM -10 0 0
>       else
>         if SWITCH_A
>           assign_to AT_TEAM 2 0 0
>         elseif SWITCH_B
>           assign_to AT_TEAM 1 0 0
>         endif
>       endif
>     }
>   endif
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Here it is as it should be:

```rms
create_land
{
  terrain_type SPAWN_TERRAIN
  land_percent SPAWN_TILES
  base_size 0

  if 7_PLAYER_GAME
    if TWO_A
      if LOCH_ORIENTATION_B
        land_position 85 75
      elseif LOCH_ORIENTATION_A
        land_position 25 85
      endif
    elseif TWO_B
      if LOCH_ORIENTATION_B
        land_position 85 70
      elseif LOCH_ORIENTATION_A
        land_position 30 85
      endif
    endif
  elseif 8_PLAYER_GAME
    if LOCH_ORIENTATION_B
      land_position 45 75
    elseif LOCH_ORIENTATION_A
      land_position 25 45
    endif
  endif

  if UNEVEN_TEAMS
    assign_to AT_TEAM -10 0 0
  else
    if SWITCH_A
      assign_to AT_TEAM 2 0 0
    elseif SWITCH_B
      assign_to AT_TEAM 1 0 0
    endif
  endif
}
```

I found nothing else wrong in what you sent. I take for granted that `SPAWN_TERRAIN`, `SPAWN_TILES` are defined in a part you did not send.

---

### 907

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FLAG_D
> {
>   number_of_objects 1
>   set_gaia_object_only
>   actor_area_to_place_in 900
>   avoid_actor_area 11
>   actor_area 902
>   actor_area_radius 4
> }
>
> create_object ARCHERY_RANGE
> {
>   number_of_objects 1
>   set_gaia_object_only
>   actor_area_to_place_in 902
>   min_distance_group_placement 2
> }
> }
>
> create_object MONASTERY
> {
>   number_of_objects 1
>   set_gaia_object_only
>   actor_area_to_place_in 902
>   min_distance_group_placement 2
> }
>
> create_object FLOWERS_1
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 902
> }
>
> create_object FLOWERS_2
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 902
> }
>
> create_object FLOWERS_3
> {
>   Number_Of_Objects 1
>   number_of_groups 2
>   set_gaia_object_only
>   actor_area_to_place_in 902
> }
>
> create_object STRANGETRADE
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 903
> }
>
> create_object FIRE_TOWER
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   actor_area_to_place_in 903
>   temp_min_distance_group_placement 6
> }
>
> create_object MRLEGGO
> {
>   number_of_objects 6
>   number_of_groups 4
>   set_gaia_object_only
>   actor_area_to_place_in 903
>   temp_min_distance_group_placement 6
> }
> set_gaia_unconvertible
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** Count the braces at `create_object ARCHERY_RANGE`: one is opened and two are closed.

```rms
create_object ARCHERY_RANGE
{
  number_of_objects 1
  set_gaia_object_only
  actor_area_to_place_in 902
  min_distance_group_placement 2
}
```

**2.** `Number_Of_Objects` has capitals, and this language tells large letters from small ones. Commands are written small: `number_of_objects`.

```rms
create_object FLOWERS_3
{
  number_of_objects 1
  number_of_groups 2
  set_gaia_object_only
  actor_area_to_place_in 902
}
```

**3.** The block of `create_object MRLEGGO` is closed one line too early, and `set_gaia_unconvertible` is left outside. A setting counts only between the braces.

```rms
create_object MRLEGGO
{
  number_of_objects 6
  number_of_groups 4
  set_gaia_object_only
  actor_area_to_place_in 903
  temp_min_distance_group_placement 6
  set_gaia_unconvertible
}
```

The rest is in order. I take for granted that `STRANGETRADE`, `MRLEGGO` are defined in a part you did not send.

---

### 908

> **They ask:** Something is incomplete here.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps
>     set_scale_by_groups
>     height_limits 0 6
>   }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain HILL_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     height_limits 3 3
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain HILL_TERRAIN
>     number_of_tiles (128 * MAPSCALE_SIDE)
>     number_of_clumps (64 * MAPSCALE_SIDE)
>     height_limits 0 6
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain HILL_TERRAIN
>     number_of_tiles (128 * MAPSCALE_SIDE)
>     number_of_clumps (64 * MAPSCALE_SIDE)
>     height_limits 4 5
>     terrain_mask 1
>   }
>
>   create_terrain HILL_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (128 * MAPSCALE_SIDE)
>     number_of_clumps (64 * MAPSCALE_SIDE)
>     height_limits 2 2
>     terrain_mask 1
>   }
>
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 10
>     number_of_clumps 40
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain BASE_BLEND_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 512 is my choice and not my knowledge.

The piece mended:

```rms
create_terrain SPAWN_TERRAIN
{
  base_terrain BASE_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  height_limits 0 6
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `SPAWN_TERRAIN`, `BASE_TERRAIN`, `HILL_TERRAIN`, `BASE_FOREST`, `BASE_BLEND_A` are defined in a part you did not send.

---

### 909

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BLOCKER_BLEND { base_terrain BLOCKER_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BLOCKER_BLEND { base_terrain BLOCKER_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BLOCKER_BLEND { base_terrain BLOCKER_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BLOCKER_BLEND { base_terrain BLOCKER_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BLOCKER_BLEND { base_terrain BLOCKER_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BLOCKER_BLEND { base_trrain BLOCKER_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
> ```

**Vitruvius:** Wrong:

```rms
create_terrain BLOCKER_BLEND { base_trrain BLOCKER_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
```

Right:

```rms
create_terrain BLOCKER_BLEND { base_terrain BLOCKER_TERRAIN land_percent 100 number_of_clumps 512 terrain_mask 1 }
```

In `create_terrain BLOCKER_BLEND` the word `base_trrain` is misspelt. It should be `base_terrain`. There is no error message for this, so the line simply does nothing.

---

### 910

> **They ask:** Something in here is broken.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   LEAVES
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_JUNGLELEAVES
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_JUNGLELEAVES
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_WATER5
> {
> base_terrain WATER
> number_of_clumps 100
> spacing_to_other_terrain_types 0
> land_percent 100
>
> #define AZUREMASKING
> #include_drs F_WaterMasking.inc
>
> create_terrain DLC_JUNGLEROAD
> {
> base_terrain ROAD
> number_of_clumps 100
> land_percent 100
> }
>
> create_terrain DLC_JUNGLEROAD
> {
> base_terrain ROAD
> number_of_clumps 100
> land_percent 100
> }
>
> create_terrain DLC_JUNGLEROAD
> {
> base_terrain ROAD
> number_of_clumps 100
> land_percent 100
> }
>
> create_terrain DLC_JUNGLEROAD
> {
> base_terrain ROAD
> number_of_clumps 100
> land_percent 100
> }
>
> create_terrain DLC_JUNGLEROAD
> {
> base_terrain ROAD
> number_of_clumps 100
> land_percent 100
> }
> ```

**Vitruvius:** A `}` has been lost at the end of `create_terrain DLC_WATER5`. Every `{` needs its partner, and here the next command begins while the block is still open.

Here it is as it should be:

```rms
create_terrain DLC_WATER5
{
base_terrain WATER
number_of_clumps 100
spacing_to_other_terrain_types 0
land_percent 100
}
```

I found nothing else wrong in what you sent. I take for granted that `DLC_JUNGLEROAD` is defined in a part you did not send.

---

[Next page](wounds_v1_32.md)
