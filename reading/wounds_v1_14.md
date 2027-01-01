# Bug and cure: real maps, broken and mended, page 14 of 34

### 383

> **They ask:** Everything below a comment is ignored.
>
> ```rms
> /* *********************************** */
> <TERRAIN_GENERATION>
>
> create_terrain DESERT
> {
> base_terrain DIRT
> land_percent 100
> spacing_to_other_terrain_types 6
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS
>   land_percent                   11
>   number_of_clumps               8
>   clumping_factor                25
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain PALM_DESERT
> {
>   base_terrain DESERT
>   land_percent                   1
>   number_of_clumps               3
>   clumping_factor                20
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PRIMARY PATCH
> create_terrain DIRT
> {
>   base_terrain DESERT
>   number_of_clumps               3
>   spacing_to_other_terrain_types 0
>   land_percent                   3
>   set_scale_by_groups
> }
> ```

**Vitruvius:** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

Mended:

```rms
/* PRIMARY PATCH */
```

The rest is in order.

---

### 384

> **They ask:** Find the bug in this.
>
> ```rms
> <OBJECTS_GENERATION>
> /* medium gold */
> create_object GOLD {
>   number_of_objects 3
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 17
>   max_distance_to_players 22
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS
> }
>
> /* near stone */
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 18
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 3
>   terrain_to_place_on GRASS
> }
> ```

**Vitruvius:** This piece is sound: every one of the 2 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 385

> **They ask:** Something in here is broken.
>
> ```rms
> <OBJECTS_GENERATION>
> /* EXTRA GOLD */
>
> if TINY_MAP
> if NO_RANDOM_GOLD
> else
> create_object GOLD
> {
>   if EXTRA_LOW_RANDOM_GOLD
>      number_of_groups           1
>      number_of_objects          3
>      group_placement_radius     2
>   elseif LOW_RANDOM_GOLD
>      number_of_groups           2
>      number_of_objects          2
>      group_placement_radius     1
>   elseif STANDARD_RANDOM_GOLD
>      number_of_groups           2
>      number_of_objects          3
>      group_placement_radius     2
>   elseif HIGH_RANDOM_GOLD
>      number_of_groups           2
>      number_of_objects          4
>      group_placement_radius     2
>   elseif EXTRA_HIGH_RANDOM_GOLD
>      number_of_groups           3
>      number_of_objects          3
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
> if SMALL_MAP
> if NO_RANDOM_GOLD
> else
> create_object GOLD
> {
>   if EXTRA_LOW_RANDOM_GOLD
>      number_of_groups           1
>      number_of_objects          rnd(2, 5)
>      group_placement_radius     2
>   elseif LOW_RANDOM_GOLD
>      number_of_groups           2
>      number_of_objects          2
>      group_placement_radius     1
>   elseif STANDARD_RANDOM_GOLD
>      number_of_groups           2
>      number_of_objects          3
>      group_placement_radius     2
>   elseif HIGH_RANDOM_GOLD
>      number_of_groups           2
>      number_of_objects          4
>      group_placement_radius     2
>   elseif EXTRA_HIGH_RANDOM_GOLD
>      number_of_groups           3
>      number_of_objects          3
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

**Vitruvius:** The game splits the script at every space, so `rnd(2, 5)` falls in two. Write it in one piece: `rnd(2,5)`.

The piece mended:

```rms
create_object GOLD
{
  if EXTRA_LOW_RANDOM_GOLD
     number_of_groups           1
     number_of_objects rnd(2,5)
     group_placement_radius     2
  elseif LOW_RANDOM_GOLD
     number_of_groups           2
     number_of_objects          2
     group_placement_radius     1
  elseif STANDARD_RANDOM_GOLD
     number_of_groups           2
     number_of_objects          3
     group_placement_radius     2
  elseif HIGH_RANDOM_GOLD
     number_of_groups           2
     number_of_objects          4
     group_placement_radius     2
  elseif EXTRA_HIGH_RANDOM_GOLD
     number_of_groups           3
     number_of_objects          3
     group_placement_radius     2
  endif

  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  14
}
```

I found nothing else wrong in what you sent.

---

### 386

> **They ask:** I deleted something by accident, and I do not know what.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_BLEND_C
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 6
>     number_of_clumps 32
>     clumping_factor -20
>     set_scale_by_groups
>     terrain_mask 1
>   if THEME_MEDI
>   else
>   create_terrain SNOW_LIGHT
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 12
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SNOW_LIGHT
>   {
>     base_terrain MIDDLE_FOREST
>     land_percent 1
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
>   endif
> <CONNECTION_GENERATION>
>   create_connect_all_lands
>   {
>     terrain_size BASE_TERRAIN 1000 0
>     terrain_size SPAWN_TERRAIN 1000 0
>
>     replace_terrain BEACH BEACH_TERRAIN
>     terrain_cost BEACH 1
>     terrain_size BEACH 1000 0
>   }
> ```

**Vitruvius:** A `}` has been lost at the end of `create_terrain BASE_BLEND_C`. Every `{` needs its partner, and here the next command begins while the block is still open.

Mended:

```rms
create_terrain BASE_BLEND_C
{
  base_terrain BASE_TERRAIN
  land_percent 6
  number_of_clumps 32
  clumping_factor -20
  set_scale_by_groups
  terrain_mask 1
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BASE_BLEND_C`, `BASE_TERRAIN`, `MIDDLE_FOREST`, `SPAWN_TERRAIN`, `BEACH_TERRAIN` are defined in a part you did not send.

---

### 387

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> /* SECONDARY FOREST */
>
> create_terrain SNOW_FOREST
> {
>   base_terrain                   GRASS_SNOW
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain WATER
> {
>   base_terrain                   ICE
>   number_of_clumps               8
>   spacing_to_other_terrain_types 2
>   land_percent                   0
> }
> set_scale_by_size
>
>
> create_elevation        7
> {
>   base_terrain          SNOW
>   number_of_clumps     14
>   number_of_tiles     1000
>   set_scale_by_groups
>   set_scale_by_size
> } #define STANDARD_RESOURCES
> if TINY_MAP #define TEAM_RANDOM
> else if SMALL_MAP #define TEAM_RANDOM
> endif
>  #define TEAM_RANDOM
>
> /* ****************************************************** */
>
> <OBJECTS_GENERATION> #define TCMODE
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 3 is my choice and not my knowledge.

```rms
create_terrain SNOW_FOREST
{
  base_terrain                   GRASS_SNOW
  spacing_to_other_terrain_types 3
  land_percent                   1
  number_of_clumps               3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

**2.** The block of `create_terrain WATER` is closed one line too early, and `set_scale_by_size` is left outside. A setting counts only between the braces.

```rms
create_terrain WATER
{
  base_terrain                   ICE
  number_of_clumps               8
  spacing_to_other_terrain_types 2
  land_percent                   0
  set_scale_by_size
}
```

**3.** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 7`. Each command belongs to its section, and without the heading this one stands in the section above.

```rms
<ELEVATION_GENERATION>

create_elevation        7
{
  base_terrain          SNOW
  number_of_clumps     14
  number_of_tiles     1000
  set_scale_by_groups
  set_scale_by_size
}
```

**4.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
if TINY_MAP #define TEAM_RANDOM
elseif SMALL_MAP #define TEAM_RANDOM
endif
```

The rest of the piece is sound. The game has the last word.

---

### 388

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>   /* grouped_by_team */
>   ai_info_map_type OASIS 0 0 0
>
> <LAND_GENERATION>
> base_terrain LAYER_A
> enable_waves 0
>
> #const CRATER_LAYER_C 76
> #const CRATER_LAYER_D 102
>
> create_player_lands
> {
>   terrain_type        CRATER_LAYER_C
>   land_percent                     100
>   base_size                        12
> if TINY_MAP
>   circle_radius        26 0
> elseif SMALL_MAP
>   circle_radius        26 0
> else
>   circle_radius        30 0
> endif
>   other_zone_avoidance_distance    0
>   border_fuzziness  10
> if TINY_MAP
>   bottom_border 20
>   top_border 20
>   left_border 20
>   right_border 20
> elseif SMALL_MAP
>   bottom_border 18
>   top_border 18
>   left_border 18
>   right_border 18
> else
>   bottom_border 16
>   top_border 16
>   left_border 16
>   right_border 16
> endif
>   zone 1
> }
>
> create_land
> {
>   terrain_type         DIRT2
>   land_percent                     100
>   base_size                        1
>   other_zone_avoidance_distance    0
> if TINY_MAP
>   bottom_border 46
>   top_border 46
>   left_border 46
>   right_border 46
> elseif SMALL_MAP
>   bottom_border 44
>   top_border 44
>   left_border 44
>   right_border 44
> else
>   bottom_border 42
>   top_border 42
>   left_border 42
>   right_border 42
> endif
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
>   create_terrain WOODIES
> {
>   base_terrain LAYER_A
>   land_percent 100
>   number_of_tiles 200
>   number_of_clumps 100
>   height_limits 6 7
>   spacing_to_other_terrain_types 10
> }
>
>   create_terrain DLC_ROCK
> {
>   base_terrain LAYER_A
>   land_percent 100
>   number_of_clumps 100
>   height_limits 2 5
> }
>
>   create_terrain DLC_ROCK
> {
>   base_terrain CRATER_LAYER_C
>   land_percent 100
>   number_of_clumps 100
>   height_limits 2 5
> }
>
>   create_terrain DLC_ROCK
> {
>   base_terrain LAYER_A
>   land_percent 100
>   number_of_clumps 100
>   height_limits 2 5
> }
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain WOODIES` has both. Keep one. I kept the percentage, for that grows with the size of the map.

The piece mended:

```rms
create_terrain WOODIES
{
  base_terrain LAYER_A
  land_percent 100
  number_of_clumps 100
  height_limits 6 7
  spacing_to_other_terrain_types 10
}
```

Nothing else here troubles me. Try it in the game.

---

### 389

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <ELEVATION_GENERATION>
>
> create_elevation        7
> {
> if ALPINE_MAP
>   base_terrain                GRASS2
> elseif ASIAN_MAP
>   base_terrain                GRASS2
> else
>   base_terrain                GRASS
> endif
>
>   number_of_clumps     14
>   number_of_tiles     2000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <CLIFF_GENERATION>
>
> min_number_of_cliffs 5
> max_number_of_cliffs 8
> min_length_of_cliff  4
> max_length_of_cliff  10
> cliff_curliness      10
> min_distance_cliffs  3
>
> /* ****************************************************** */
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
>   replace_terrain WATER         SHALLOW
>   replace_terrain MED_WATER         SHALLOW
>   replace_terrain DEEP_WATER         SHALLOW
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
>   terrain_size    FOREST        0       0
>   terrain_size    BAMBOO        0       0
>   terrain_size    PINE_FOREST   0       0
>   terrain_size    PALM_DESERT   0       0
>   terrain_size    DESERT        0       0
>   terrainn_size    DIRT2         0       0
>   terrain_size    DIRT3         0       0
> }
> ```

**Vitruvius:** Wrong:

```rms
terrainn_size    DIRT2         0       0
```

Right:

```rms
terrain_size    DIRT2         0       0
```

`terrainn_size` is no command; the name is `terrain_size`. The game says nothing about it: it passes over the word, and the setting is lost.

---

### 390

> **They ask:** Is every line here in its right place?
>
> ```rms
> <PLAYER_SETUP>
> random_placement #define GIGA_PACK8 #define LANDBRIDGE
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain WATER
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 8
>   top_border 37
>   bottom_border 37
>   left_border 37
>   right_border 37
>   border_fuzziness 15
>   land_id 350
> }
>
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 85
>   base_size 14
>   border_fuzziness 15
>   clumping_factor 8
>   set_zone_by_team
> if MEDIUM_MAP
>     other_zone_avoidance_distance 18
> elseif LARGE_MAP
>     other_zone_avoidance_distance 22
> elseif HUGE_MAP
>     other_zone_avoidance_distance 24
> elseif GIGANTIC_MAP
>     other_zone_avoidance_distance 26
> else
>     other_zone_avoidance_distance 12
> endif
>
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
> create_terrain FOREST
> {
>   land_percent 8
>   number_of_clumps 9
>   clumping_factor 25
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain FOREST
> {
>   number_of_objects 5
>   base_terrain GRASS2
>   land_percent 1
>   number_of_clumps 2
>   clumping_factor 25
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** `number_of_objects 5` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

Mended:

```rms
create_terrain FOREST
{
  base_terrain GRASS2
  land_percent 1
  number_of_clumps 2
  clumping_factor 25
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

The rest is in order.

---

### 391

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BERRY_TYPE
> {
>   if TINY_MAP
>     number_of_groups 0
>   elseif SMALL_MAP
>     number_of_groups 0
>   elseif MEDIUM_MAP
>     number_of_groups 0
>   elseif LARGE_MAP
>     number_of_groups 1
>   elseif HUGE_MAP
>     number_of_groups 2
>   elseif GIGANTIC_MAP
>     number_of_groups 3
>   elseif LUDIKRIS_MAP
>     number_of_groups 12
>   endif
>   number_of_objects 5
>   group_placement_radius 3
>   set_tight grouping
>   set_gaia_object_only
>   min_distance_to_players 18
> set_circular_placement
>   if LUDIKRIS_MAP
>   else
>     max_distance_to_players 120
>   endif
>   min_distance_group_placement 7
>   temp_min_distance_group_placement 15
>   avoid_forest_zone 2
>   avoid_cliff_zone 6
> }
> /* ---End of additional resources by map size--- */
>
> // Birds: may be MACAW instead
> create_object BIRD_TYPE
> {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object BERRY_TYPE
{
  if TINY_MAP
    number_of_groups 0
  elseif SMALL_MAP
    number_of_groups 0
  elseif MEDIUM_MAP
    number_of_groups 0
  elseif LARGE_MAP
    number_of_groups 1
  elseif HUGE_MAP
    number_of_groups 2
  elseif GIGANTIC_MAP
    number_of_groups 3
  elseif LUDIKRIS_MAP
    number_of_groups 12
  endif
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 18
set_circular_placement
  if LUDIKRIS_MAP
  else
    max_distance_to_players 120
  endif
  min_distance_group_placement 7
  temp_min_distance_group_placement 15
  avoid_forest_zone 2
  avoid_cliff_zone 6
}
```

**2.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* Birds: may be MACAW instead */
```

I have read it, not played it: generate it once and look. I take for granted that `BERRY_TYPE`, `BIRD_TYPE` are defined in a part you did not send.

---

### 392

> **They ask:** My editor marks a bracket in red, but I do not see why.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain XIANGNING_TERRAIN { base_terrain XIANGNING_PLACEHOLDER land_percent 100 number_of_clumps 512 }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain XIANGNING_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain XIANGNING_COAST
>   {
>     base_terrain XIANGNING_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     terrain_mask 1
>   }
>
>   create_terrain XIANGNING_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain XIANGNING_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 3
>   }
> }
>
>   create_terrain XIANGNING_COAST
>   {
>     base_terrain XIANGNING_TERRAIN
>     number_of_tiles 128
>     number_of_clumps 80
>     terrain_mask 1
>   }
>
>   create_terrain XIANGNING_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>   }
>
>   create_terrain XIANGNING_BLEND_A
>   {
>     base_terrain XIANGNING_TERRAIN
>     number_of_tiles 512
>     number_of_clumps 20
>     terrain_mask 1
>   }
>
>   create_terrain XIANGNING_BLEND_B
>   {
>     base_terrain XIANGNING_TERRAIN
>     number_of_tiles 512
>     number_of_clumps 24
>     terrain_mask 2
>   }
> ```

**Vitruvius:** There is one `}` too many: the block of `create_terrain PLACEHOLDER_TERRAIN_A` is already closed when it comes.

Mended:

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain XIANGNING_TERRAIN
  land_percent 100
  number_of_clumps 512
  spacing_to_other_terrain_types 3
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `XIANGNING_TERRAIN`, `XIANGNING_PLACEHOLDER`, `XIANGNING_COAST`, `XIANGNING_BLEND_A`, `XIANGNING_BLEND_B` are defined in a part you did not send.

---

### 393

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> <LAND_GENERATION>
>   create_land
>   {
>     terrain_type PYRAMID_TERRAIN
>     number_of_tiles 128
>     base_size 4
>     land_position 50 50
>     land_id 420
>   }
>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 0
>     base_size 0
>
>     if TINY_MAP
>       circle_radius 20 0
>     elseif SMALL_MAP
>       circle_radius 21 0
>     elseif MEDIUM_MAP
>       circle_radius 22 0
>     elseif LARGE_MAP
>       circle_radius 23 0
>     elseif HUGE_MAP
>       circle_radius 24 0
>     elseif GIGANTIC_MAP
>       circle_radius 25 0
>     elseif LUDIKRIS_MAP
>       circle_radius 26 0
>     endif
>   }
> ```

**Vitruvius:** Nothing is broken here: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `PYRAMID_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 394

> **They ask:** How large will this get? I am confused by my own script.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 2
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain COASTAL_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 128
>     beach_terrain BEACH_TERRAIN
>     terrain_mask 2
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
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain COASTAL_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 1
>     number_of_clumps 64
>     beach_terrain BEACH_TERRAIN
>     terrain_mask 2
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
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>   number_of_tiles 400
>     number_of_clumps 512
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>   }
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain BASE_TERRAIN` has both. Keep one. I kept the percentage, for that grows with the size of the map.

Put this in its place:

```rms
create_terrain BASE_TERRAIN
{
  base_terrain PLACEHOLDER_TERRAIN_A
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  beach_terrain BEACH_TERRAIN
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `BASE_TERRAIN`, `BEACH_TERRAIN`, `COASTAL_TERRAIN` are defined in a part you did not send.

---

### 395

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <LAND_GENERATION>
> create_land { number_of_tiles 0 base_size 2 land_position 28 65 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 27 63 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 26 62 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 26 61 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 25 59 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 25 58 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 Base_Size 2 land_position 25 57 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> ```

**Vitruvius:** Wrong:

```rms
create_land { number_of_tiles 0 Base_Size 2 land_position 25 57 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
```

Right:

```rms
create_land { number_of_tiles 0 base_size 2 land_position 25 57 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
```

Commands are written in small letters only. `Base_Size` is not the same word as `base_size`, so the game does not know it.

---

### 396

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
> }
>   create_terrain BASE_TERRAIN { base__terrain BASE_FOREST_VARIATION_A land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION_B land_percent 1000 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** After `create_terrain BASE_TERRAIN` stands a second `}` that closes nothing. Take it out.

```rms
create_terrain BASE_TERRAIN { base_terrain BASE_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
```

**2.** `base__terrain` is no command; the name is `base_terrain`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION_A land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
```

**3.** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

```rms
create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION_B land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BASE_TERRAIN`, `BASE_FOREST`, `BASE_FOREST_VARIATION_A`, `BASE_FOREST_VARIATION_B` are defined in a part you did not send.

---

### 397

> **They ask:** Is my random number written correctly?
>
> > *[Map of 3,370 characters, whole in the lesson itself.]*

**Vitruvius:** The game splits the script at every space, so `rnd(8999, 9002)` falls in two. Write it in one piece: `rnd(8999,9002)`.

So it should stand:

```rms
create_object WALL
{
  number_of_objects rnd(8999,9002)    /* Maximum number of wall segments */
  terrain_to_place_on TEMP_TERRAIN  /* Places walls on TEMP_TERRAIN */
  set_gaia_object_only          /* Walls belong to Gaia (neutral) */
  set_gaia_unconvertible          /* Walls cannot be converted */
  actor_area              99       /* Actor area ID 99 */
  actor_area_radius       4      /* 4-tile radius for actor area */
}
```

The rest is in order. I take for granted that `TEMP_TERRAIN` is defined in a part you did not send.

---

### 398

> **They ask:** Something in here is broken.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR
> {
>   number_of_objects        1
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players      16
>   max_distance_to_players      22
> }
>
> create_object STONE
> {
>   number_of_objects        4
>   group_placement_radius      2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      14
>   max_distance_to_players      18
>   min_distance_group_placement  7
> }
>
> create_object GOLD
> {
>   number_of_objects        5
>   group_placement_radius      3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      12
>   max_distance_to_players      16
>   min_distance_group_placement  7
> }
>
> create_object STONE
> {
>   number_of_objects        3
>   group_placement_radius      2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      20
>   max_distance_to_players      26
>   min_distance_group_placement  14
> }
>
> create_object GOLD
> {
>   number_of_objects        3
>   group_placement_radius      3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      18
>   max_distance_to_players      26
>   min_distance_group_placement  7
> }
>
> /* BAA BAA */
> create_object SHEEP
> {
>   number_of_objects        4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      9
>   max_distance_to_players      11
> }
>
> create_object SHEEP
> {
>   number_of_groups        2
>   number_of_objects        2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      14
>   max_distance_to_players      24
> }
> ```

**Vitruvius:** For things that belong to nobody, such as BOAR, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

The piece mended:

```rms
create_object BOAR
{
  number_of_objects        1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      16
  max_distance_to_players      22
}
```

The rest is in order.

---

### 399

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain MIDDLE_EDGE
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
> }
> beach_terrain BEACH_TERRAIN
>
>   create_terrain MIDDLE_TERRAIN
>   {
>   min_distance_to_players 12
>     base_terrain MIDDLE_EDGE
>     number_of_tiles (128 * MAPSCALE_SIDE)
>     number_of_clumps (128 * MAPSCALE_SIDE)
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain MIDDLE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>     beach_terrain BEACH_TERRAIN
>   }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The block of `create_terrain PLACEHOLDER_TERRAIN_A` is closed one line too early, and `beach_terrain BEACH_TERRAIN` is left outside. A setting counts only between the braces.

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain MIDDLE_EDGE
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 1
  beach_terrain BEACH_TERRAIN
}
```

**2.** In `create_terrain MIDDLE_TERRAIN` stands `min_distance_to_players 12`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain MIDDLE_TERRAIN
{
  base_terrain MIDDLE_EDGE
  number_of_tiles (128 * MAPSCALE_SIDE)
  number_of_clumps (128 * MAPSCALE_SIDE)
  beach_terrain BEACH_TERRAIN
}
```

**3.** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 512 is my choice and not my knowledge.

```rms
create_terrain MIDDLE_TERRAIN
{
  base_terrain PLACEHOLDER_TERRAIN_A
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  beach_terrain BEACH_TERRAIN
}
```

I found nothing else wrong in what you sent. I take for granted that `MIDDLE_EDGE`, `BEACH_TERRAIN`, `MIDDLE_TERRAIN` are defined in a part you did not send.

---

### 400

> **They ask:** Are my chances right?
>
> > *[Map of 3,022 characters, whole in the lesson itself.]*

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

Here it is as it should be:

```rms
create_object WOLF
{
  number_of_groups          3
  set_loose_grouping
  start_random
  percent_chance 75
  number_of_objects 1
  percent_chance 25
  number_of_objects 2
  end_random
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

I have read it, not played it: generate it once and look.

---

### 401

> **They ask:** The first part works and the rest does not. Where is the break?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain CONNECTION_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain CONNECTION_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain CONNECTION_TERRAIN
>     number_of_tiles (256 * PLAYER_COUNT)
>     number_of_clumps (128 * PLAYER_COUNT)
>     height_limits 1 1
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain CONNECTION_TERRAIN
>     number_of_tiles (128 * PLAYER_COUNT)
>     number_of_clumps (64 * PLAYER_COUNT)
>     height_limits 2 2
>     terrain_mask 1
>
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 40
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 4
>     number_of_clumps 40
>     set_scale_by_groups
>     spacing_to_other_terrain_types 16
>   }
>
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_specific_terrain CONNECTION_TERRAIN 20
>   }
> ```

**Vitruvius:** `create_terrain BASE_TERRAIN` has no closing `}`. That one sign keeps the commands apart.

So it should stand:

```rms
create_terrain BASE_TERRAIN
{
  base_terrain CONNECTION_TERRAIN
  number_of_tiles (128 * PLAYER_COUNT)
  number_of_clumps (64 * PLAYER_COUNT)
  height_limits 2 2
  terrain_mask 1
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `CONNECTION_TERRAIN`, `BASE_TERRAIN`, `BASE_FOREST`, `OUTSIDE_TERRAIN` are defined in a part you did not send.

---

### 402

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WET_GRAVEL { base_terrain PLACEHOLDER_2 land_percent 100 number_of_clumps 9320 }
>
> /*player lands */
> create_terrain GRASS3 {
>   base_terrain WET_GRAVEL
>   land_percent 100
>   number_of_clumps 9320
>   height_limits 0 0
> }
> create_terrain GRASS3 {
>   base_terrain WET_GRAVEL
>   land_percent 100
>   number_of_clumps 9320
>   height_limits 0 0
> }
> create_terrain GRASS3 {
>   base_terrain WET_GRAVEL
>   land_percent 100
>   number_of_clumps 9320
>   height_limits 0 0
> }
> create_terrain GRASS3 {
>   base_terrain WET_GRAVEL
>   land_percent 100
>   number_of_clumps 9320
>   height_limits 1 3
>   terrain_mask 1
> }
>
> // plains
> create_terrain DLC_DRYGRASS {
>   base_terrain WET_GRAVEL
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 1
>   set_flat_terrain_only
> }
>
> create_terrain DIRT3 {
>   base_terrain WET_GRAVEL
>   land_percent 100
>   number_of_tiles 900
>   number_of_clumps 9320
>   terrain_mask 1
>   height_limits 7 16
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

```rms
/* player lands */
```

**2.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* plains */
```

**3.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain DIRT3` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain DIRT3 {
  base_terrain WET_GRAVEL
  land_percent 100
  number_of_clumps 9320
  terrain_mask 1
  height_limits 7 16
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `WET_GRAVEL`, `PLACEHOLDER_2` are defined in a part you did not send.

---

### 403

> **They ask:** Tight or loose? I do not see what I get.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER
> {
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    14
>   max_distance_to_players    30
> }
>
> if TROPICAL_MAP
> create_object JAVELINA
> else
> create_object BOAR
> endif
> {
>   number_of_objects          1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    16
>   max_distance_to_players    22
> }
>
> if TROPICAL_MAP
> create_object JAVELINA
> else
> create_object BOAR
> endif
> {
>   number_of_objects          1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    16
>   max_distance_to_players    22
> }
>
> if TROPICAL_MAP
> create_object JAGUAR
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players    30
>   max_distance_to_players    40
> }
> else
> create_object WOLF
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players    30
>   max_distance_to_players    40
> }
> endif
>
> /* RESOURCES BY MAP */
>
> if LARGE_MAP
> create_object FORAGE
> {
>   number_of_groups           1
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   max_distance_to_players       120
>   min_distance_group_placement  7
> }
> endif
>
> if HUGE_MAP
> create_object FORAGE
> {
>   number_of_groups           2
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   max_distance_to_players       120
>   min_distance_group_placement  7
> }
> endif
>
> if GIGANTIC_MAP
> create_object FORAGE
> {
>   number_of_groups           3
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   max_distance_to_players       120
>   min_distance_group_placement  7
> }
> endif
>
> /* EXTRA GOLD */
>
> if TINY_MAP
> create_object GOLD
> {
>   set_place_for_every_player
>   number_of_groups           1
>   number_of_objects          3
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
> endif
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Put this in its place:

```rms
create_object FORAGE
{
  number_of_groups           2
  number_of_objects          5
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  max_distance_to_players       120
  min_distance_group_placement  7
}
```

The rest is in order.

---

### 404

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object TENT_D {
>   number_of_objects 8
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6666
>   temp_min_distance_group_placement 30
>   min_distance_group_placement 1
>   avoid_actor_area 606
> }
> create_object TENT_E {
>   number_of_objects 8
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6666
>   temp_min_distance_group_placement 30
>   min_distance_group_placement 1
>   avoid_actor_area 606
> }
>
> create_object LIGHT_CAVALRY {
>   number_of_groups 8
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6667
>   temp_min_distance_group_placement 25
>   min_distance_group_placement 1
>   avoid_actor_area 606
> }
> create_object LIGHT_CAVALRY {
>   number_of_groups 8
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6667
>   temp_min_distance_group_placement 25
>   min_distance_group_placement 1
>   avoid_actor_area 606
> }
> create_object CAVALRY_ARCHER {
>   number_of_groups 8
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6666
>   temp_min_distance_group_placement 25
>   min_distance_group_placement 1
>   avoid_actor_area 606
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 5 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `TENT_D`, `TENT_E` are defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 405

> **They ask:** My conditions no longer match each other.
>
> ```rms
> <LAND_GENERATION>
>   base_terrain BASE_TERRAIN
>
>   create_land
>   {
>     terrain_type MIDDLE_TERRAIN
>     land_percent 100
>     left_border 42
>     right_border 42
>     top_border 42
>     bottom_border 42
>     base_elevation 4
>     land_position 50 50
>     land_id 420
>   }
>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 462
>     base_size 8
>     clumping_factor 15
>     top_border 4
>     left_border 4
>     right_border 4
>     bottom_border 4
>     base_elevation 3
>
>     if MAPSIZE_MINI
>       circle_radius 33 0
>     elseif MAPSIZE_TINY
>       circle_radius 34 0
>     elseif MAPSIZE_SMALL
>       circle_radius 34 0
>     elseif MAPSIZE_MEDIUM
>       circle_radius 35 0
>     elseif MAPSIZE_NORMAL
>       circle_radius 36 0
>     elseif MAPSIZE_LARGE
>       circle_radius 37 0
>     elseif MAPSIZE_HUGE
>       circle_radius 38 0
>     elseif MAPSIZE_GIANT
>       circle_radius 39 0
>     elseif MAPSIZE_MASSIVE
>       circle_radius 39 0
>     elseif MAPSIZE_ENORMOUS
>       circle_radius 39 0
>     else if MAPSIZE_COLOSSAL
>       circle_radius 39 0
>     elseif MAPSIZE_INCREDIBLE
>       circle_radius 39 0
>     elseif MAPSIZE_MONSTROUS
>       circle_radius 39 0
>     elseif MAPSIZE_LUDICROUS
>       circle_radius 39 0
>     endif
>   }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

So it should stand:

```rms
create_player_lands
{
  terrain_type SPAWN_TERRAIN
  number_of_tiles 462
  base_size 8
  clumping_factor 15
  top_border 4
  left_border 4
  right_border 4
  bottom_border 4
  base_elevation 3

  if MAPSIZE_MINI
    circle_radius 33 0
  elseif MAPSIZE_TINY
    circle_radius 34 0
  elseif MAPSIZE_SMALL
    circle_radius 34 0
  elseif MAPSIZE_MEDIUM
    circle_radius 35 0
  elseif MAPSIZE_NORMAL
    circle_radius 36 0
  elseif MAPSIZE_LARGE
    circle_radius 37 0
  elseif MAPSIZE_HUGE
    circle_radius 38 0
  elseif MAPSIZE_GIANT
    circle_radius 39 0
  elseif MAPSIZE_MASSIVE
    circle_radius 39 0
  elseif MAPSIZE_ENORMOUS
    circle_radius 39 0
  elseif MAPSIZE_COLOSSAL
    circle_radius 39 0
  elseif MAPSIZE_INCREDIBLE
    circle_radius 39 0
  elseif MAPSIZE_MONSTROUS
    circle_radius 39 0
  elseif MAPSIZE_LUDICROUS
    circle_radius 39 0
  endif
}
```

I have read it, not played it: generate it once and look. I take for granted that `BASE_TERRAIN`, `MIDDLE_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 406

> **They ask:** Since I changed the lots, other things come and go too.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   min_distance_to_players 14
>   max_distance_to_players 18
>   set_circular_placement
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 6
> }
>
> create_object DEER {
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
>     percent_chance 33
>       min_distance_to_players 18
>       max_distance_to_players 22
>     percent_chance 33
>       min_distance_to_players 22
>       max_distance_to_players 26
>     percent_chance 34
>       min_distance_to_players 26
>       max_distance_to_players 30
>   end_random
>   set_circular_placement
>   min_distance_group_placement 2
>   avoid_actor_area 11 /* forage */
>   ignore_terrain_restrictions
> }
>
> create_object DLC_TIGER {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 35
>   max_distance_to_players 40
>   set_circular_placement
>   temp_min_distance_group_placement 15
>   avoid_forest_zone 2
>   min_distance_group_placement 1
> }
> ```

**Vitruvius:** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

Mended:

```rms
create_object DEER {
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
    percent_chance 33
      min_distance_to_players 18
      max_distance_to_players 22
    percent_chance 33
      min_distance_to_players 22
      max_distance_to_players 26
    percent_chance 34
      min_distance_to_players 26
      max_distance_to_players 30
  end_random
  set_circular_placement
  min_distance_group_placement 2
  avoid_actor_area 11 /* forage */
  ignore_terrain_restrictions
}
```

I have read it, not played it: generate it once and look.

---

### 407

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <PLAYER_SETUP>
> random_placement #define GIGA_PACK11 #define MFO_OVERTHERIVER
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
>
>   base_terrain JUNGLE
>
> create_player_lands
> {
>   land_id 5
>      terrain_type GRASS
>      land_percent 100
>      base_size 14
>      border_fuzziness 15
>      set_zone_by_team
>      other_zone_avoidance_distance 18
> }
>
> /* ************************************ */
> <TERRAIN_GENERATION>
>
> /* CREATE THE RIVER
>
> create_terrain SHALLOW
> {
>   base_terrain JUNGLE
>   land_percent 1000
>   spacing_to_other_terrain_types 3
> }
>
> create_terrain SHALLOW
> {
>   base_terrain JUNGLE
>   land_percent 100
>   spacing_to_other_terrain_types 3
> }
>
> create_terrain SHALLOW
> {
>   base_terrain JUNGLE
>   land_percent 100
>   spacing_to_other_terrain_types 3
> }
>
> create_terrain SHALLOW
> {
>   terrain_to_place_on GRASS
>   base_terrain JUNGLE
>   land_percent 100
>   spacing_to_other_terrain_types 3
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
     terrain_type GRASS
     land_percent 100
     base_size 14
     border_fuzziness 15
     set_zone_by_team
     other_zone_avoidance_distance 18
}
```

**2.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* CREATE THE RIVER */
```

**3.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain SHALLOW
{
  base_terrain JUNGLE
  land_percent 100
  spacing_to_other_terrain_types 3
}
```

**4.** `terrain_to_place_on GRASS` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

```rms
create_terrain SHALLOW
{
  base_terrain JUNGLE
  land_percent 100
  spacing_to_other_terrain_types 3
}
```

Everything else may stay as it is. Generate the map and see.

---

### 408

> **They ask:** Are my chances right?
>
> ```rms
> <PLAYER_SETUP>
>
> if 2_PLAYER_GAME
>
>   #define MICHI_DIRECTFOREST
>   #define MICHI_SPMARKETS
>
> endif
>
> effect_amount GAIA_SET_ATTRIBUTE MARKET ATTR_FOG_FLAG 1 /* Ensures neutral markets are visible through the fog of war. */
>
> if 2_TEAM_GAME
>   #define MICHI_DIRECTFOREST
> elseif 1_TEAM_GAME
>   if TEAM1_SIZE7
>   #define MICHI_DIRECTFOREST
>   elseif TEAM1_SIZE6
>     if 7_PLAYER_GAME
>   #define MICHI_DIRECTFOREST
>     endif
>   elseif TEAM1_SIZE5
>     if 6_PLAYER_GAME
>   #define MICHI_DIRECTFOREST
>     endif
>   elseif TEAM1_SIZE4
>     if 5_PLAYER_GAME
>   #define MICHI_DIRECTFOREST
>     endif
>   elseif TEAM1_SIZE3
>     if 4_PLAYER_GAME
>   #define MICHI_DIRECTFOREST
>     endif
>   elseif TEAM1_SIZE2
>     if 3_PLAYER_GAME
>   #define MICHI_DIRECTFOREST
>     endif
>   else
>   endif
> else
> endif
>
> if MICHI_DIRECTFOREST
>   direct_placement
> else
>   random_placement
> endif
>
>   ai_info_map_type BLACK_FOREST 0 1 0
>
> <LAND_GENERATION>
> base_terrain LAYER_C
> enable_waves 0
>
> if MICHI_SPMARKETS
>
> create_land
> {
>   terrain_type        LAYER_F
>   land_percent                     0
>   base_size                        8
>   border_fuzziness       100
>   land_position 0 0
> }
>
> create_land
> {
>   terrain_type        LAYER_F
>   land_percent                     0
>   base_size                        8
>   border_fuzziness       100
>   land_position 100 100
> }
>
> endif
>
> if MICHI_DIRECTFOREST
>
>   if LUDIKRIS_MAP
>
> start_random
> percent_chance 80 #define MICHI_AB
> percent_chance 50 #define MICHI_BA
> end_random
>
>   else
>
> start_random
> percent_chance 25 #define MICHI_AB
> percent_chance 25 #define MICHI_BA
> percent_chance 25 #define MICHI_AA
> percent_chance 25 #define MICHI_BB
> end_random
>
>   endif
>
> endif
> ```

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

So it should stand:

```rms
start_random
percent_chance 50 #define MICHI_AB
percent_chance 50 #define MICHI_BA
end_random
```

The rest is in order.

---

### 409

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_BAOBABFOREST
> {
> base_terrain ROD2
> number_of_tiles 80
> number_of_clumps 1
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_ACACIAFOREST
> {
> base_terrain DLC_DESERTGRAVEL
> number_of_tiles 180
> number_of_clumps 3
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_BAOBABFOREST
> {
> base_terrain DLC_DESERTGRAVEL
> number_of_tiles 80
> number_of_clumps 1
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_ACACIAFOREST
> {
> base_terrain GRASS
> number_of_tiles 180
> number_of_clumps 3
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_BAOBABFOREST
> {
> base_terrain GRASS
> number_of_tiles 80
> number_of_clumps 1
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_ACACIAFOREST
> {
> base_terrain GRASS2
> number_of_tiles 180
> number_of_clumps 3
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_BAOBABFOREST
> {
> base_terrain GRASS2
> number_of_tiles 80
> number_of_clumps 1
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_ACACIAFOREST
> {
> base_terrain GRASS3
> number_of_tiles 180
> number_of_clumps 3
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
> ```

**Vitruvius:** Wrong:

```rms
base_terrain ROD2
```

Right:

```rms
base_terrain ROAD2
```

`ROD2` is a slip for `ROAD2`. Names must be right to the last letter, and the game gives no warning.

---

### 410

> **They ask:** check this please
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain OUTSIDE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 5
>   }
>
>   create_terrain SECOND_TRANSITION
>   {
>     base_terrain OUTSIDE_TERRAIN
>     land_percent 3
>     number_of_clumps 40
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain FIRST_TRANSITION
>     land_percent 1
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain SECOND_TRANSITION
>     land_percent 1
>     number_of_clumps
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain OUTSIDE_FOREST
>   {
>     base_terrain OUTSIDE_TERRAIN
>     land_percent 12
>     number_of_clumps 64
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
> ```

**Vitruvius:** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 16, so change it if you meant another.

Here it is as it should be:

```rms
create_terrain OUTSIDE_TERRAIN
{
  base_terrain SECOND_TRANSITION
  land_percent 1
  number_of_clumps 16
  set_scale_by_groups
  terrain_mask 1
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `OUTSIDE_TERRAIN`, `SECOND_TRANSITION`, `BASE_TERRAIN`, `FIRST_TRANSITION`, `OUTSIDE_FOREST` are defined in a part you did not send.

---

### 411

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 12
>   spacing_to_other_terrain_types 2
>   land_percent 12
> }
>
> create_terrain MED_WATER {
>   base_terrain WATER
>   number_of_clumps 20
>   spacing_to_other_terrain_types 1
>   land_percent 3
>   terrain_mask 2
> }
> }
>
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   number_of_clumps 15
>   spacing_to_other_terrain_types 2
>   land_percent 1
>   terrain_mask 2
> }
>
> create_terrain MED_WATER {
>   base_terrain DEEP_WATER
>   number_of_clumps 15
>   spacing_to_other_terrain_types 1
>   land_percent 1
>   terrain_mask 2
>   if SINGLE_PLAYER_VERSION set_avoid_player_start_areas endif
> }
>
> create_terrain WATER {
>   base_terrain MED_WATER
>   number_of_clumps 15
>   spacing_to_other_terrain_types 1
>   land_percent 1
>   terrain_mask 2
> }
> /* ---End of water mixing--- */
>
> /* =================================================================================================== */
> <CONNECTION_GENERATION>
>
> #const BEACH_ICY = 37
>
> accumulate_connections
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** There is one `}` too many: the block of `create_terrain MED_WATER` is already closed when it comes.

```rms
create_terrain MED_WATER {
  base_terrain WATER
  number_of_clumps 20
  spacing_to_other_terrain_types 1
  land_percent 3
  terrain_mask 2
}
```

**2.** `#const` takes no `=`. Only spaces stand between the name and its number.

```rms
#const BEACH_ICY 37
```

Everything else may stay as it is. Generate the map and see.

---

### 412

> **They ask:** Tight or loose? I do not see what I get.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SALMON {
>   number_of_objects 9320
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   temp_min_distance_group_placement 12
> }
>
> /* extra berries */
> create_object BERRY_TYPE {
>     number_of_groups 9320
>     group_placement_radius 2
>     set_tight_grouping
>   set_loose_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   number_of_objects 4
>   avoid_actor_area 1040
>   temp_min_distance_group_placement 112
>   avoid_forest_zone 3
> }
>
> /* extra gold */
> create_object GOLD {
>   if TINY_MAP
>     number_of_groups 4
>     number_of_objects 3
>     temp_min_distance_group_placement 46
>   elseif SMALL_MAP
>     number_of_groups 5
>     number_of_objects 3
>     temp_min_distance_group_placement 52
>   elseif MEDIUM_MAP
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 56
>   elseif LARGE_MAP
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 56
>   else
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 64
>   endif
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   avoid_actor_area 1040
>   avoid_forest_zone 3
> }
>
> /* extra stone */
> create_object STONE {
>   if TINY_MAP
>     number_of_objects 2
>     number_of_groups 3
>     temp_min_distance_group_placement 52
>   elseif SMALL_MAP
>     number_of_objects 2
>     number_of_groups 4
>     temp_min_distance_group_placement 56
>   elseif MEDIUM_MAP
>     number_of_groups 9320
>     number_of_objects 3
>     temp_min_distance_group_placement 56
>   elseif LARGE_MAP
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 56
>   elseif HUGE_MAP
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 60
>   else
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 64
>   endif
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   avoid_actor_area 1040
>   avoid_forest_zone 3
> }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Put this in its place:

```rms
create_object BERRY_TYPE {
    number_of_groups 9320
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
  number_of_objects 4
  avoid_actor_area 1040
  temp_min_distance_group_placement 112
  avoid_forest_zone 3
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BERRY_TYPE` is defined in a part you did not send.

---

[Next page](wounds_v1_15.md)
