# Bug and cure: real maps, broken and mended, page 5 of 35

### 134

> **They ask:** One ground covers far too much.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT3 { base_terrain ICE land_percent 100 } create_terrain DIRT3 { base_terrain ICE land_percent 100 number_of_clumps 9320 }
> create_terrain ICE { base_terrain GRAVEL_DEFAULT land_percent 2 spacing_to_other_terrain_types 4 clumping_factor 40 set_avoid_player_start_areas 20 }
> create_terrain DIRT3 { base_terrain ICE land_percent 1000 } create_terrain DIRT3 { base_terrain ICE land_percent 100 number_of_clumps 9320 }
> create_terrain ICE { base_terrain GRAVEL_DEFAULT land_percent 2 spacing_to_other_terrain_types 4 clumping_factor 40 set_avoid_player_start_areas 20 }
> create_terrain DIRT3 { base_terrain ICE land_percent 100 } create_terrain DIRT3 { base_terrain ICE land_percent 100 number_of_clumps 9320 }
> create_terrain ICE { base_terrain GRAVEL_DEFAULT land_percent 2 spacing_to_other_terrain_types 4 clumping_factor 40 set_avoid_player_start_areas 20 }
> ```

**Vitruvius:** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

So it should stand:

```rms
create_terrain DIRT3 { base_terrain ICE land_percent 100 }
```

The rest is in order.

---

### 135

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <LAND_GENERATION>
> create_land { number_of_tiles 0 base_size 2 land_position 53 74 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 1 land_position 51 75 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 1 land_position 50 75 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 1 land_position 49 75 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 47 75 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 46 75 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 45 75 terrain_type DLC_ROKC base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 43 75 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 42 75 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 41 75 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 39 74 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> ```

**Vitruvius:** Wrong:

```rms
create_land { number_of_tiles 0 base_size 2 land_position 45 75 terrain_type DLC_ROKC base_elevation 2 land_id 1337 }
```

Right:

```rms
create_land { number_of_tiles 0 base_size 2 land_position 45 75 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
```

`DLC_ROKC` is a slip for `DLC_ROCK`. Names must be right to the last letter, and the game gives no warning.

---

### 136

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>
> <LAND_GENERATION>
> create_player_lands
> {
>   land_id 7
> terrain_type    GRASS2
> land_percent    100
> base_size    15
> }
>
> create_land
> {
> terrain_type    WATER
> land_percent    1
> }
>
> create_land
> {
> terrain_type    WATER
> land_percent    1
> }
>
> create_land
> {
> terrain_type    WATER
> land_percent    1
> }
>
> create_land
> {
> terrain_type    WATER
> land_percent    1
>   number_of_tiles 400
> }
>
> <TERRAIN_GENERATION>
>
> create_terrain LEAVES
> {
>   base_terrain        GRASS2
>   land_percent        35
>   number_of_clumps      12
>   clumping_factor      40
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types  4
> }
>
> create_terrain FOREST
> {
>   base_terrain        GRASS2
>   land_percent        18
>   number_of_clumps      23
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
terrain_type    GRASS2
land_percent    100
base_size    15
}
```

**2.** `land_percent` and `number_of_tiles` exclude each other, and `create_land` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_land
{
terrain_type    WATER
land_percent    1
}
```

I have read it, not played it: generate it once and look.

---

### 137

> **They ask:** The players have no Town Center any more! I only gave their lands a number.
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>   ai_info_map_type ARABIA 0 0 0
>   set_gaia_civilization 15
>
> #include_drs BR_conditions.inc
>
> <LAND_GENERATION>
>
>   base_terrain WATER
>
> create_player_lands
> {
>   land_id 9
>     terrain_type                     SHALLOW
>   land_percent                     1
>   base_size                        3
>   circle_radius        80 0 /* 46 */
>   other_zone_avoidance_distance    18
>   clumping_factor                  15
>   zone 41
> }
>
> create_land
> {
>   terrain_type                     GRASS2
>   number_of_tiles       6
>   land_id                          108
>   land_position                    50 50
>   zone                             40
> }
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

Here it is as it should be:

```rms
create_player_lands
{
    terrain_type                     SHALLOW
  land_percent                     1
  base_size                        3
  circle_radius        80 0 /* 46 */
  other_zone_avoidance_distance    18
  clumping_factor                  15
  zone 41
}
```

Nothing else here troubles me. Try it in the game.

---

### 138

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_C
> {
>   base_terrain LAYER_A
>   land_percent 100
>   number_of_clumps 1000
> }
>
> create_terrain LAYER_C
> {
>   base_terrain LAYER_A
>   land_percent 100
>   number_of_clumps 1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain LAYER_B
>   land_percent 100
>   number_of_clumps 1000
> }
> spacing_to_other_terrain_types 2
>
> create_terrain LAYER_A
> {
>   base_terrain LAYER_B
>   land_percent 100
>   number_of_clumps 1000
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain LAYER_C
> {
>   base_terrain LAYER_B
>   land_percent 100
>   number_of_clumps 1000
>   spacing_to_other_terrain_types 0
>   terrain_mask 1
> }
>
> create_terrain LAYER_C
> {
>   base_terrain LAYER_B
>   land_percent 100
>   number_of_clumps 1000
>   spacing_to_other_terrain_types 0
>   terrain_mask 1
> }
>
> create_terrain LAYER_B
> {
>   base_terrain LAYER_C
>   land_percent 100
>   number_of_clumps 1000
> }
> ```

**Vitruvius:** The block of `create_terrain LAYER_A` is closed one line too early, and `spacing_to_other_terrain_types 2` is left outside. A setting counts only between the braces.

Here it is as it should be:

```rms
create_terrain LAYER_A
{
  base_terrain LAYER_B
  land_percent 100
  number_of_clumps 1000
  spacing_to_other_terrain_types 2
}
```

Everything else may stay as it is. Generate the map and see.

---

### 139

> **They ask:** More than one thing is wrong here. Mend them.
>
> > *[Map of 4,125 characters, whole in the lesson itself.]*

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** You give the size of `create_land` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_land
{
terrain_type  MED_WATER
base_size    4
land_percent 100
land_position   1  99
}
```

**2.** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

```rms
create_land
{
terrain_type MAINLAND
if GIGANTIC_MAP
number_of_tiles rnd(5000,10000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(5,8)
percent_chance 30
other_zone_avoidance_distance rnd(3,4)
percent_chance 40
other_zone_avoidance_distance 3
end_random
elseif HUGE_MAP
number_of_tiles rnd(4000,9000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(5,8)
percent_chance 30
other_zone_avoidance_distance rnd(3,4)
percent_chance 40
other_zone_avoidance_distance 3
end_random
elseif LARGE_MAP
number_of_tiles rnd(3500,8500)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(5,8)
percent_chance 30
other_zone_avoidance_distance rnd(3,4)
percent_chance 40
other_zone_avoidance_distance 3
end_random
elseif MEDIUM_MAP
number_of_tiles rnd(3000,7500)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(5,8)
percent_chance 30
other_zone_avoidance_distance rnd(3,4)
percent_chance 40
other_zone_avoidance_distance 3
end_random
elseif SMALL_MAP
number_of_tiles rnd(2500,6000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(5,7)
percent_chance 30
other_zone_avoidance_distance rnd(3,4)
percent_chance 40
other_zone_avoidance_distance 3
end_random
elseif TINY_MAP
number_of_tiles rnd(2000,5000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(4,7)
percent_chance 30
other_zone_avoidance_distance rnd(3,4)
percent_chance 40
other_zone_avoidance_distance 3
end_random
endif
base_size 1
top_border 2
bottom_border 2
right_border 2
left_border 2
start_random
percent_chance 70
zone 11
percent_chance 30
zone 1
end_random
border_fuzziness rnd(12,30)
clumping_factor rnd(2,18)
}
```

**3.** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

```rms
create_land
{
terrain_type MAINLAND
if GIGANTIC_MAP
number_of_tiles rnd(3000,8000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(5,8)
percent_chance 30
other_zone_avoidance_distance rnd(3,4)
percent_chance 40
other_zone_avoidance_distance 3
end_random
elseif HUGE_MAP
number_of_tiles rnd(2800,7000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(5,8)
percent_chance 30
other_zone_avoidance_distance rnd(3,4)
percent_chance 40
other_zone_avoidance_distance 3
end_random
elseif LARGE_MAP
number_of_tiles rnd(2500,6000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(5,8)
percent_chance 30
other_zone_avoidance_distance rnd(3,4)
percent_chance 40
other_zone_avoidance_distance 3
end_random
elseif MEDIUM_MAP
number_of_tiles rnd(2200,5000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(5,8)
percent_chance 30
other_zone_avoidance_distance rnd(3,4)
percent_chance 40
other_zone_avoidance_distance 3
end_random
elseif SMALL_MAP
number_of_tiles rnd(1800,3500)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(5,7)
percent_chance 30
other_zone_avoidance_distance rnd(3,4)
percent_chance 40
other_zone_avoidance_distance 3
end_random
elseif TINY_MAP
number_of_tiles rnd(1200,2000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(4,7)
percent_chance 30
other_zone_avoidance_distance rnd(3,4)
percent_chance 40
other_zone_avoidance_distance 3
end_random
endif
base_size 1
top_border 2
left_border 2
right_border 2
bottom_border 2
start_random
percent_chance 70
zone 20
percent_chance 30
zone 1
end_random
border_fuzziness rnd(12,30)
clumping_factor rnd(2,18)
}
```

The rest is in order. I take for granted that `MAINLAND` is defined in a part you did not send.

---

### 140

> **They ask:** One setting is ignored.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP
> {
> if SPRING
>   number_of_groups  2
>   number_of_objects  2
> elseif SUMMER
>   number_of_groups  2
>   number_of_objects  2
> elseif AUTUMN
>   number_of_groups  0
>   number_of_objects  0
> elseif WINTER
>   number_of_groups  1
>   number_of_objects  2
> endif
> set_loose grouping
> set_place_for_every_player
> min_distance_to_players  18
> max_distance_to_players  24
> set_gaia_object_only
> }
>
> create_object TURKEY
> {
> if SPRING
>   number_of_groups  0
>   number_of_objects  0
> elseif SUMMER
>   number_of_groups  0
>   number_of_objects  0
> elseif AUTUMN
>   number_of_groups  2
>   number_of_objects  3
> elseif WINTER
>   number_of_groups  0
>   number_of_objects  0
> endif
> set_loose_grouping
> set_place_for_every_player
> min_distance_to_players  9
> max_distance_to_players  13
> set_gaia_object_only
> }
>
> create_object TURKEY
> {
> if SPRING
>   number_of_groups  0
>   number_of_objects  0
> elseif SUMMER
>   number_of_groups  0
>   number_of_objects  0
> elseif AUTUMN
>   number_of_groups  2
>   number_of_objects  2
> elseif WINTER
>   number_of_groups  0
>   number_of_objects  0
> endif
> set_loose_grouping
> set_place_for_every_player
> min_distance_to_players  18
> max_distance_to_players  24
> set_gaia_object_only
> }
>
> create_object TURKEY
> {
> if SPRING
>   number_of_groups  0
>   number_of_objects  0
> elseif SUMMER
>   number_of_groups  0
>   number_of_objects  0
> elseif AUTUMN
>   number_of_groups  3
>   number_of_objects  2
> elseif WINTER
>   number_of_groups  0
>   number_of_objects  0
> endif
> set_loose_grouping
> set_place_for_every_player
> min_distance_to_players  28
> max_distance_to_players  36
> set_gaia_object_only
> }
> ```

**Vitruvius:** `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

Here it is as it should be:

```rms
create_object SHEEP
{
if SPRING
  number_of_groups  2
  number_of_objects  2
elseif SUMMER
  number_of_groups  2
  number_of_objects  2
elseif AUTUMN
  number_of_groups  0
  number_of_objects  0
elseif WINTER
  number_of_groups  1
  number_of_objects  2
endif
set_loose_grouping
set_place_for_every_player
min_distance_to_players  18
max_distance_to_players  24
set_gaia_object_only
}
```

Everything else may stay as it is. Generate the map and see.

---

### 141

> **They ask:** Can you mend this?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object AFROBOULDER_A
> {
>   number_of_objects 999
>      set_scaling_to_map_size
>      temp_min_distance_group_placement 160
>      set_gaia_object_only
>      min_distance_to_players 25
>     terrain_to_place_on SAVANNAH
> }
>
> create_object AFROBOULDER_B
> {
>   number_of_objects 999
>      set_scaling_to_map_size
>      temp_min_distance_group_placement 160
>      set_gaia_object_only
>      min_distance_to_players 25
>     terrain_to_place_on SAVANNAH
> }
>
> create_object AFROBOULDER_C
> {
>   number_of_objects 999
>      set_scaling_to_map_size
>      temp_min_distance_group_placement 160
>      set_gaia_object_only
>      min_distance_to_players 25
>     terrain_to_place_on SAVANNAH
> }
>
> /* ****************************************************** */
>
> <ELEVATION_GENERATION>
>
> const LAYER_D 41
>
> #define GNRELEV_HEIGHT02
> #define GNRELEV_INTENSITY_H /* originally F */
> #define GNRELEV_LAY_D
>
> #include_drs GeneratingElevation.inc
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

Put this in its place:

```rms
#const LAYER_D 41
```

Everything else may stay as it is. Generate the map and see. I take for granted that `AFROBOULDER_A`, `SAVANNAH`, `AFROBOULDER_B`, `AFROBOULDER_C` are defined in a part you did not send.

---

### 142

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAND_BASE_TILE { base_terrain GRASS_OTHER land_percent 100 number_of_clumps 9320 set_scale_by_groups }
>
> create_terrain LEAVES {
>   base_terrain LAND_BASE_TILE
>   land_percent 8
>   number_of_clumps 4
>   set_scale_by_groups
>   terrain_mask 2
> }
> }
> create_terrain LEAVES {
>   base_terrain LEAVES
>   base_layer LAND_BASE_TILE
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
>
> create_terrain UNDERBRUSH {
>   terrain_to_place_on GRASS
>   base_terrain LAND_BASE_TILE
>   land_percent 8
>   number_of_clumps 4
>   set_scale_by_groups
>   terrain_mask 2
> }
> create_terrain UNDERBRUSH {
>   base_terrain UNDERBRUSH
>   base_layer LAND_BASE_TILE
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain PRIMARY_LAND_PATCH {
>   base_terrain LAND_BASE_TILE
>   number_of_clumps
>   land_percent 3
>   set_scale_by_groups
>   terrain_mask 1
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** There is one `}` too many: the block of `create_terrain LEAVES` is already closed when it comes.

```rms
create_terrain LEAVES {
  base_terrain LAND_BASE_TILE
  land_percent 8
  number_of_clumps 4
  set_scale_by_groups
  terrain_mask 2
}
```

**2.** `create_terrain LEAVES` has no closing `}`. That one sign keeps the commands apart.

```rms
create_terrain LEAVES {
  base_terrain LEAVES
  base_layer LAND_BASE_TILE
  land_percent 100
  number_of_clumps 9320
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

**3.** In `create_terrain UNDERBRUSH` stands `terrain_to_place_on GRASS`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain UNDERBRUSH {
  base_terrain LAND_BASE_TILE
  land_percent 8
  number_of_clumps 4
  set_scale_by_groups
  terrain_mask 2
}
```

**4.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 8, so change it if you meant another.

```rms
create_terrain PRIMARY_LAND_PATCH {
  base_terrain LAND_BASE_TILE
  number_of_clumps 8
  land_percent 3
  set_scale_by_groups
  terrain_mask 1
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `LAND_BASE_TILE`, `PRIMARY_LAND_PATCH` are defined in a part you did not send.

---

### 143

> **They ask:** Everything below a comment is ignored.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain MUD {
>   base_terrain LEAVES
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
> }
>
> create_terrain DIRT2 {
>   base_terrain GRASS2
>   land_percent 10
>   number_of_clumps 14
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> create_terrain DLC_DRYGRASS {
>   base_terrain GRASS2
>   land_percent 12
>   number_of_clumps 14
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> /* ===================================================================================================
> <OBJECTS_GENERATION>
>
> create_object PH_NEUTRAL_OFF
> {
>   set_place_for_every_player set_gaia_object_only max_distance_to_players 0
>   actor_area 6004  actor_area_radius 4
> }
> create_object PH_NEUTRAL_OFF
> {
>   set_place_for_every_player set_gaia_object_only max_distance_to_players 0
>   actor_area 6005  actor_area_radius 5
> }
> ```

**Vitruvius:** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

So it should stand:

```rms
/* =================================================================================================== */
```

The rest of the piece is sound. The game has the last word. I take for granted that `MUD`, `PH_NEUTRAL_OFF` are defined in a part you did not send.

---

### 144

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS { base_terrain DLC_ROCK land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 1 height_limits 0 0 terrain_mask 2 }
>
> /* more cosmetic terrain mixing */
> create_terrain DLC_DESERTGRAVEL { base_terrain GRAVEL_DEFAULT base_layer GRASS land_percent 12 number_of_clumps 10 set_scale_by_groups }
> create_terrain GRASS { base_terrain DLC_DESERTGRAVEL land_percent 100 number_of_clumps 9320 terrain_mask 1 }
> create_terrain DLC_DESERTGRAVEL { base_terrain DLC_DESERTGRAVEL base_layer GRASS land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 2 }
>
> create_terrain WET_GRAVEL { base_terrain GRAVEL_DEFAULT base_layer GRASS land_percent 5 number_of_clumps 12 set_scale_by_groups spacing_to_other_terrain_types 1 }
> create_terrain GRASS { base_terrain WET_GRAVEL land_percent 100 number_of_clumps 9320 terrain_mask 1 }
> ```

**Vitruvius:** This piece is sound: every one of the 6 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `WET_GRAVEL` is defined in a part you did not send. So I change nothing. I will not invent a fault to please you.

---

### 145

> **They ask:** Please find the mistake.
>
> ```rms
> <LAND_GENERATION>
>   if TINY_MAP
>   elseif SMALL_MAP
>   else if MEDIUM_MAP
>   else
>     create_land
>     {
>       terrain_type ISLAND_TERRAIN
>       number_of_tiles 256
>       base_size 4
>
>       if CONFINE_ISLANDS
>         top_border 30
>         right_border 30
>         left_border 30
>         bottom_border 30
>       elseif FARCICAL_ISLANDS
>         top_border 35
>         right_border 35
>         left_border 35
>         bottom_border 35
>       else
>         top_border 25
>         right_border 25
>         left_border 25
>         bottom_border 25
>       endif
>
>       land_id 500
>       zone 15
>       other_zone_avoidance_distance 8
>     }
>   endif
>
>   if TINY_MAP
>   elseif SMALL_MAP
>   elseif MEDIUM_MAP
>   elseif LARGE_MAP
>   else
>     create_land
>     {
>       terrain_type ISLAND_TERRAIN
>       number_of_tiles 256
>       base_size 4
>
>       if CONFINE_ISLANDS
>         top_border 30
>         right_border 30
>         left_border 30
>         bottom_border 30
>       elseif FARCICAL_ISLANDS
>         top_border 35
>         right_border 35
>         left_border 35
>         bottom_border 35
>       else
>         top_border 25
>         right_border 25
>         left_border 25
>         bottom_border 25
>       endif
>
>       land_id 500
>       zone 16
>       other_zone_avoidance_distance 8
>     }
>   endif
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

The piece mended:

```rms
if TINY_MAP
elseif SMALL_MAP
elseif MEDIUM_MAP
else
  create_land
  {
    terrain_type ISLAND_TERRAIN
    number_of_tiles 256
    base_size 4

    if CONFINE_ISLANDS
      top_border 30
      right_border 30
      left_border 30
      bottom_border 30
    elseif FARCICAL_ISLANDS
      top_border 35
      right_border 35
      left_border 35
      bottom_border 35
    else
      top_border 25
      right_border 25
      left_border 25
      bottom_border 25
    endif

    land_id 500
    zone 15
    other_zone_avoidance_distance 8
  }
endif
```

I found nothing else wrong in what you sent. I take for granted that `ISLAND_TERRAIN` is defined in a part you did not send.

---

### 146

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <OBJECTS_GENERATION>
> if HUGE_MAP
> create_object GOLD
> {
>   number_of_groups           4
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> if GIGANTIC_MAP
> create_object GOLD
> {
>   number_of_groups           5
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> /* EXTRA STONE */
>
> if TINY_MAP
> create_object STONE
> {
>   number_of_groups           1
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> if SMALL_MAP
> create_object STONE
> {
>   number_of_groups           1
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> if MEDIUM_MAP
> create_object STONE
> {
>   number_of_groups           2
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> if LARGE_MAP
> create_object STONE
> {
>   number_of_groups           3
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> if HUGE_MAP
> create_object STONE
> {
>   number_of_groups           4
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> if GIGANTIC_MAP
> create_object STONE
> {
>   number_of_groups           5
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> create_object HAWK
> {
>    number_of_objects         7
>    set_scaling_to_map_size
> }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Here it is as it should be:

```rms
create_object STONE
{
  number_of_groups           4
  number_of_objects          4
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  4
}
```

Everything else may stay as it is. Generate the map and see.

---

### 147

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN_A { base_terrain THAMES_BANK land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 1 1 }
>   create_terrain PLACEHOLDER_TERRAIN_A { base_terrain THAMES_BANK land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 1 1 }
>   create_terrain PLACEHOLDER_TERRAIN_A { base_terrain THAMES_BANK land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 1 1 }
>   create_terrain PLACEHOLDER_TERRAIN_A { base_terrain THAMES_BANK land_percent 100 number_of_clumps 512 set_scale_by_groups height__limits 1 1 }
>   create_terrain PLACEHOLDER_TERRAIN_A { base_terrain THAMES_BANK land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 1 1 }
>   create_terrain PLACEHOLDER_TERRAIN_A { base_terrain THAMES_BANK land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 1 1 }
>   create_terrain PLACEHOLDER_TERRAIN_A { base_terrain THAMES_BANK land_percent 100 number_of_clumps 512 set_scale_by_groups Height_limits 1 1 }
>   create_terrain PLACEHOLDER_TERRAIN_A { base_terrain THAMES_BANK land_percent 1000 number_of_clumps 512 set_scale_by_groups height_limits 1 1 }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain THAMES_BANK
>     land_percent 100
>     number_of_clumps
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain THAMES_BANK { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `height__limits` is no command; the name is `height_limits`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_terrain PLACEHOLDER_TERRAIN_A { base_terrain THAMES_BANK land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 1 1 }
```

**2.** Commands are written in small letters only. `Height_limits` is not the same word as `height_limits`, so the game does not know it.

```rms
create_terrain PLACEHOLDER_TERRAIN_A { base_terrain THAMES_BANK land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 1 1 }
```

**3.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain PLACEHOLDER_TERRAIN_A { base_terrain THAMES_BANK land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 1 1 }
```

**4.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 512, so change it if you meant another.

```rms
create_terrain WATER_SHALLOW
{
  base_terrain THAMES_BANK
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 1
}
```

I found nothing else wrong in what you sent. I take for granted that `THAMES_BANK` is defined in a part you did not send.

---

### 148

> **They ask:** Did I define this rightly?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WATER
> {
> base_terrain MED_WATER
> number_of_clumps               1000
> spacing_to_other_terrain_types 0
> land_percent 100
> terrain_mask 2
> }
>
> create_terrain MED_WATER
> {
> base_terrain DLC_WATER4
> number_of_clumps               1000
> spacing_to_other_terrain_types 0
> land_percent 100
> }
>
> create_terrain MED_WATER
> {
> base_terrain DLC_WATER4
> number_of_clumps               1000
> spacing_to_other_terrain_types 0
> land_percent 100
> }
>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> number_of_clumps               12
> spacing_to_other_terrain_types 3
> land_percent 20
> }
>
> create_terrain DLC_WATER4
> {
> base_terrain DEEP_WATER
> number_of_clumps               6
> spacing_to_other_terrain_types 9
> land_percent 2
> }
>
> create_terrain MED_WATER
> {
> base_terrain DEEP_WATER
> number_of_clumps               1000
> spacing_to_other_terrain_types 0
> land_percent 100
> terrain_mask 2
> }
>
> create_terrain MED_WATER
> {
> base_terrain DLC_WATER4
> number_of_clumps               1000
> spacing_to_other_terrain_types 0
> land_percent 100
> terrain_mask 2
> }
>
> /* PH WATER MASKING END */
>
>   color_correction  CC_AUTUMN
>
> <OBJECTS_GENERATION>
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> #define GNR_REGICIDE_SPECIALTOWER /* only tower + king */
>
> #define GNR_RESCLOSE
> #define GNR_EMP_W_LIMITED
> #define EMP_W_GIVEKERSUB
>
> #const HERDABLE_A 1243
> #const HERDABLE_B 1245
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
>
> #const 1239 HUNTABLE
>
> #define GNR_GIVEHUNT
> #define GNR_HUNT6MODERN
> #define GNR_HUNTGROUPS_2
> #define GNR_HUNTDIST_CL
>
> #const LURABLE_A 48
> #const LURABLE_B 48
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES_ONE
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
> #define GNR_STARTGOLD7M
> #define GNR_STARTSTONE4M
>
> #define GNR_STARTGS_5WBLOCK
>
> #define GNR_FARGMODERN_GIVE
> #define GNR_FARSMODERN_GIVE
>
> #define GNR_FARG_GENEROUSPLUS
> #define GNR_FARS_GENEROUSPLUS
>
> #define GNR_FARG_AVOID30PL
> #define GNR_FARS_AVOID30PL
>
> #const STRAGGLER 1248
> #const LAYER_D 3
>
> #define GNR_HOMESTRAGGLE
> #define GNR_GIVERELICS
> #define GNR_RELICMODERN_SEMIFILLED /* placement 4 */
> #define GNR_RELPLACE_LAYERD
> #define GNR_RELICDONTAVOID /* will not avoid players */
>
> #const FISH_A 457
> #const FISH_B 456
> #const MELKARYBA 69
> #const BIRDS_A 96
>
> #define GNR_STANDARDFISH
> #define GNR_ABIRDS_ONLY
>
> #include_drs GeneratingObjects.inc
>
> <ELEVATION_GENERATION>
>
> create_elevation        5
> {
>   base_terrain                DIRT2
>   number_of_clumps     999
>   number_of_tiles     9999
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        5
> {
>   base_terrain                DIRT2
>  number_of_clumps     999
>   number_of_tiles     9999
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        5
> {
>   base_terrain                DIRT2
>   number_of_clumps     999
>   number_of_tiles     9999
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```

**Vitruvius:** Name and number have changed places. First comes the name: `#const HUNTABLE 1239`.

Mended:

```rms
#const HUNTABLE 1239
```

The rest is in order.

---

### 149

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_objects 5
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   find_closest
>   avoid_actor_area 6011
>   min_distance_group_placement 3
>   max_distance_to_other_zones 7
>   avoid_forest_zone 1
>   avoid_cliff_zone 3
>   actor_area 63
>   actor_area_radius 12
>     avoid_actor_area 14 /* berries */
>     avoid_actor_area 1400
>     avoid_actor_area 12 /* Primary gold, only use if no ew */
>   avoid_actor_area 61  /*medium gold */
>   avoid_actor_area 62  /* far gold */
> }
>
> create_object STONE
> {
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   find_closest
>   avoid_actor_area 6015
>   min_distance_group_placement 3
>   max_distance_to_other_zones 7
>   avoid_forest_zone 1
>   avoid_cliff_zone 3
>   actor_area 65
>   actor_area_radius 5
>     avoid_actor_area 14 /* berries */
>     avoid_actor_area 1400
>     avoid_actor_area 12 /* Primary gold, only use if no ew */
>     avoid_actor_area 61 /* medium gold */
>     avoid_actor_area 62 /* far gold */
>     avoid_actor_area 63 /* near stone */
> }
> ```

**Vitruvius:** Wrong:

```rms
avoid_actor_area 61  /*medium gold */
```

Right:

```rms
avoid_actor_area 61  /* medium gold */
```

Between `/*` and the first word a space is missing. Without it this is no remark to the game.

---

### 150

> **They ask:** There must be one sign too many somewhere.
>
> > *[Map of 4,566 characters, whole in the lesson itself.]*

**Vitruvius:** Count the braces at `create_terrain PLACEHOLDER_TERRAIN_A`: one is opened and two are closed.

Mended:

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain SHALLOWS_SWAMP
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types (1 * MAPSCALE_SIDE)
  beach_terrain BEACH_TERRAIN
}
```

I found nothing else wrong in what you sent. I take for granted that `SHALLOWS_SWAMP`, `BEACH_TERRAIN` are defined in a part you did not send.

---

### 151

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> > *[Map of 3,311 characters, whole in the lesson itself.]*

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** For things that belong to nobody, such as GOLD, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

```rms
create_object GOLD
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 55
  max_distance_to_players 55
  resource_delta -700
}
```

**2.** `resource_delta -250` stands below the `}` of `create_object STONE`, outside every block, and there it means nothing. It belongs inside.

```rms
create_object STONE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 60
  max_distance_to_players 60
  resource_delta -250
}
```

I found nothing else wrong in what you sent. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 152

> **They ask:** Is a comment able to break a map?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_B
> {
> base_terrain GRASS2
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_CRACKED
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_CRACKED
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_CRACKED
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_CRACKED
> land_percent 100
> number_of_clumps 1000
> }
> create_terrain LAYER_B
> {
> base_terrain DLC_SAVANNAH
> land_percent 100
> number_of_clumps 1000
> }
> create_terrain LAYER_B
> {
> base_terrain DLC_SAVANNAH
> land_percent 100
> number_of_clumps 1000
> }
> create_terrain LAYER_B
> {
> base_terrain DLC_SAVANNAH
> land_percent 100
> number_of_clumps 1000
> }
> create_terrain LAYER_B
> {
> base_terrain DLC_SAVANNAH
> land_percent 100
> number_of_clumps 1000
> }
>
> /*individual forests - end */
>
> create_terrain LAYER_A
> {
> base_terrain LAYER_B
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain WOODIES
> {
> base_terrain DESERT
> land_percent 8
> number_of_clumps 16
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> set_scale_by_groups
> }
>
> create_terrain LAYER_A
> {
> base_terrain DESERT
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_A
> {
> base_terrain DESERT
> land_percent 100
> number_of_clumps 1000
> }
> ```

**Vitruvius:** Between `/*` and the first word a space is missing. Without it this is no remark to the game.

Here it is as it should be:

```rms
/* individual forests - end */
```

The rest of the piece is sound. The game has the last word.

---

### 153

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type                     BEACH
>   land_percent                     0
>   border_fuzziness                 20
>   land_position        99 1
>
> if TINY_MAP
>   base_size 12
> elseif SMALL_MAP
>   base_size 13
> elseif MEDIUM_MAP
>   base_size 14
> elseif LARGE_MAP
>   base_size 15
> elseif HUGE_MAP
>   base_size 18
> elseif GIGANTIC_MAP
>   base_size 21
> elseif LUDIKRIS_MAP
>   base_size 25
> endif
>
> }
>
> <TERRAIN_GENERATION>
>
> #include_drs F_ColorCorrection.inc
>
> create_terrain VODA
> {
>   base_terrain                   BEACH
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps               1000
>   height_limits 0 0
>   set_flat_terrain_only
> }
>
> create_terrain VODA
> {
>   base_terrain                   BEACH
>   spacing_to_other_terrain_types 1
>   land_percent                   100
>   number_of_clumps               1000
>   height_limits 0 0
>   set_flat_terrain_only
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 3 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 154

> **They ask:** check this please
>
> > *[Map of 3,299 characters, whole in the lesson itself.]*

**Vitruvius:** `VILLAGER` must lie at least 7 tiles from the players and at most 5. No tile does both, so none is placed. The two numbers have changed places.

Put this in its place:

```rms
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 1
}
```

I have read it, not played it: generate it once and look.

---

### 155

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain MIDDLE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_B
>   {
>     base_terrain MIDDLE_EDGE
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>   create_terrain PLACEHOLDER_TERRAIN_B
>   {
>     base_terrain MIDDLE_EDGE
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>   create_terrain PLACEHOLDER_TERRAIN_B
>   {
>     base_terrain MIDDLE_EDGE
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>   create_terrain PLACEHOLDER_TERRAIN_B
>   {
>     base_terrain MIDDLE_EDGE
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain BASE_EDGE
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_EDGE
>     land_percent 100
>     number_of_cluumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain BASE_EDGE
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 128
>     number_of_clumps 64
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain BASE_EDGE
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 128
>     number_of_clumps 64
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain BASE_EDGE
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 128
>     number_of_clumps 64
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Wrong:

```rms
number_of_cluumps 512
```

Right:

```rms
number_of_clumps 512
```

`number_of_cluumps` is no command; the name is `number_of_clumps`. The game says nothing about it: it passes over the word, and the setting is lost.

---

### 156

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     set_avoid_player_start_areas 24
>     spacing_to_other_terrain_types 1
>     beach_terrain BEACH_TERRAIN
>
>   create_terrain BEACH_TERRAIN
>   {
>   number_of_objects 5
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 32
>     set_scale_by_groups
>     set_avoid_player_start_areas 24
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain WATER_SHALLOW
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
>     base_terrain WATER_SHALLOW
>     land_percent 100
>   number_of_tiles 900
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>     beach_terrain BEACH_TERRAIN
>   }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** A `}` has been lost at the end of `create_terrain PLACEHOLDER_TERRAIN_A`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain WATER_SHALLOW
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  set_avoid_player_start_areas 24
  spacing_to_other_terrain_types 1
  beach_terrain BEACH_TERRAIN
}
```

**2.** In `create_terrain BEACH_TERRAIN` stands `number_of_objects 5`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain BEACH_TERRAIN
{
  base_terrain WATER_SHALLOW
  land_percent 100
  number_of_clumps 32
  set_scale_by_groups
  set_avoid_player_start_areas 24
  beach_terrain BEACH_TERRAIN
}
```

**3.** You give the size of `create_terrain PLACEHOLDER_TERRAIN_A` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain WATER_SHALLOW
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 1
  beach_terrain BEACH_TERRAIN
}
```

I have read it, not played it: generate it once and look. I take for granted that `BEACH_TERRAIN` is defined in a part you did not send.

---

### 157

> **They ask:** I think I mistyped a name somewhere.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain DLC_DRYGRASS
> {
>   base_terrain CRATER_LAYER_C
>   land_percent 6
>   number_of_clumps 20
>   terrain_mask 1
> }
>
>   create_terrain DLC_DYGRASS
> {
>   base_terrain LAYER_A
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 3
> }
>
>   create_terrain DLC_DRYGRASS
> {
>   base_terrain LAYER_A
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 3
> }
>
>   create_terrain DLC_DRYGRASS
> {
>   base_terrain LAYER_A
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 3
> }
>
>   create_terrain DLC_DRYGRASS
> {
>   base_terrain LAYER_A
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 3
> }
>
>   create_terrain DLC_ROCK
> {
>   base_terrain DLC_DRYGRASS
>   land_percent 100
>   number_of_clumps 100
>   height_limits 1 1
>   terrain_mask 1
> }
>
>   create_terrain DLC_ROCK
> {
>   base_terrain SNOW
>   land_percent 6
>   number_of_clumps 27
>   height_limits 6 6
>   terrain_mask 1
> }
>
>   create_terrain CRATER_LAYER_D
> {
>   base_terrain CRATER_LAYER_C
>   land_percent 10
>   number_of_clumps 100
>   terrain_mask 1
>   spacing_to_other_terrain_types 3
> }
>
>   create_terrain CRATER_LAYER_D
> {
>   base_terrain CRATER_LAYER_C
>   land_percent 1
>   number_of_clumps 20
>   terrain_mask 1
> }
>
>   create_terrain CRATER_LAYER_D
> {
>   base_terrain DIRT2
>   land_percent 1
>   number_of_clumps 20
>   terrain_mask 1
> }
> ```

**Vitruvius:** `DLC_DYGRASS` is a slip for `DLC_DRYGRASS`. Names must be right to the last letter, and the game gives no warning.

So it should stand:

```rms
create_terrain DLC_DRYGRASS
{
  base_terrain LAYER_A
  land_percent 100
  number_of_clumps 100
  height_limits 0 3
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `CRATER_LAYER_C`, `CRATER_LAYER_D` are defined in a part you did not send.

---

### 158

> **They ask:** The STONE near each town is missing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SCOUT
> {
>   number_of_objects             1
>   set_place_for_every_player
>   min_distance_to_players       7
>   max_distance_to_players       9
>  }
>
> create_object RELIC
> {
>    number_of_objects            5
>    min_distance_to_players     25
>    temp_min_distance_group_placement 20
> }
>
> /* SPECIAL STUFF FOR REGICIDE */
>
> if REGICIDE
> create_object VILLAGER
> {
>   number_of_objects             7
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       6
> }
>
> create_object KING
> {
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       6
> }
>
> create_object CASTLE
> {
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    10
> }
>
> endif
>
> /* NEAR FORAGE */
>
> create_object FORAGE
> {
>   number_of_objects          9
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    14
>   min_distance_group_placement  6
> }
>
> /* NEAR GOLD */
>
> create_object GOLD
> {
>   number_of_objects          7
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    12
>   max_distance_to_players    16
>   min_distance_group_placement  7
>  }
>
> /* MEDIUM GOLD */
>
> create_object GOLD
> {
>   number_of_objects          4
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    18
>   max_distance_to_players    26
> }
>
> /* FAR GOLD */
>
> create_object GOLD
> {
>   number_of_objects          4
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    25
>   max_distance_to_players    35
> }
>
> /* NEAR STONE */
>
> create_object STONE
> {
>   number_of_objects          5
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    12
>   max_distance_to_players    18
> }
>
> /* FAR STONE */
>
> create_object STONE
> {
>   number_of_objects          4
>   group_placement_radius     2
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players    16
>   max_distance_to_players    26
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own STONE, so `set_place_for_every_player` needs it beside it, or nothing is placed.

Here it is as it should be:

```rms
create_object STONE
{
  number_of_objects          4
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    16
  max_distance_to_players    26
}
```

I have read it, not played it: generate it once and look.

---

### 159

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> if INFINITE_RESOURCES  /* no stone or gold at all for infinite resources */
> else
> /* the exact distances and amounts may need to vary depending on the nature of your map */
> /* on island maps, these should be placed by player instead */
> create_object STONE
> {
>   if TINY_MAP
>     number_of_objects 2
>     number_of_groups 2
>     temp_min_distance_group_placement 30
>   elseif SMALL_MAP
>     number_of_objects 2
>     number_of_groups 2
>     temp_min_distance_group_placement 30
>   elseif MEDIUM_MAP
>     number_of_objects 3
>     number_of_groups 3
>     temp_min_distance_group_placement 30
>   elseif LARGE_MAP
>     number_of_objects 4
>     number_of_groups 3
>     temp_min_distance_group_placement 30
>   elseif HUGE_MAP
>     number_of_objects 4
>     number_of_groups 4
>     temp_min_distance_group_placement 30
>   elseif GIGANTIC_MAP
>     number_of_objects 4
>     number_of_groups 9320
>     temp_min_distance_group_placement 30
>   elseif LUDIKRIS_MAP
>     number_of_objects 4
>     number_of_groups 9320
>     temp_min_distance_group_placement 44
>   endif
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   set_circular_placement
>   avoid_forest_zone 3
>   avoid_cliff_zone 4
>   actor_area 67
>   actor_area_radius 5
> }
> endif
>
> /* extra sheep, deer or boar could go here, if your map needs them */
>
> /* Home Straggler trees */
> if EMPIRE_WARS
> elseif DEATH_MATCH
> else
> create_object SNOW_PINE_TREE
> {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   set_circular_placement
>   min_distance_group_placement 2
>   avoid_actor_area 14  /* berries */
> }
> create_object SNOW_PINE_TREE
> {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 6
>   set_circular_placement
>   min_distance_group_placement 2
>   avoid_actor_area 14  /* berries */
> }
> endif
>
> /* Additional Map Predators */
> if DEATH_MATCH
> else
> create_object DLC_SNOWLEOPARD
> {
>   number_of_groups 2
>   set_loose grouping
>   number_of_objects 1  /* always only a single predator */
>   set_scaling_to_map_size
>   set_gaia_object_only
>   temp_min_distance_group_placement 12
>   min_distance_to_players 40
>   set_circular_placement
> }
> endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `SNOW_PINE_TREE` must lie at least 8 tiles from the players and at most 6. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object SNOW_PINE_TREE
{
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
  min_distance_group_placement 2
  avoid_actor_area 14  /* berries */
}
```

**2.** `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object DLC_SNOWLEOPARD
{
  number_of_groups 2
  set_loose_grouping
  number_of_objects 1  /* always only a single predator */
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 12
  min_distance_to_players 40
  set_circular_placement
}
```

The rest is in order.

---

### 160

> **They ask:** I deleted something by accident, and I do not know what.
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain LAYER_B
> {
>    base_terrain DESERT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>    create_terrain LAYER_B
> {
>    base_terrain DESERT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>    create_terrain LAYER_B
> {
>    base_terrain DESERT
>   land_percent                   100
>   number_of_clumps               1000
> }
>    create_terrain LAYER_B
> {
>    base_terrain DESERT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>    create_terrain LAYER_B
> {
>    base_terrain DESERT
>   land_percent                   100
>   number_of_clumps               1000
>
>    create_terrain LAYER_B
> {
>    base_terrain DESERT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>    create_terrain LAYER_C
> {
>    base_terrain LAYER_B
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>    create_terrain LAYER_C
> {
>    base_terrain LAYER_B
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>    create_terrain LAYER_C
> {
>    base_terrain LAYER_B
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>    create_terrain LAYER_C
> {
>    base_terrain LAYER_B
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>    create_terrain LAYER_E
> {
>    base_terrain LAYER_C
>   land_percent                   100
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 9
> }
> ```

**Vitruvius:** The block of `create_terrain LAYER_B` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

The piece mended:

```rms
create_terrain LAYER_B
{
   base_terrain DESERT
  land_percent                   100
  number_of_clumps               1000
}
```

I found nothing else wrong in what you sent.

---

### 161

> **They ask:** I only changed a comment!
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
> if ASIAN_MAP
>   terrain_type                     GRASS
> elseif ALPINE_MAP
>   terrain_type                     GRASS
> else
>   terrain_type                     GRASS3
> endif
> land_percent                     20
> base_size                        12
> left_border                      3
> right_border                     3
> top_border                       3
> bottom_border                    3
> border_fuzziness                 1
> other_zone_avoidance_distance    30
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> /* PRIMARY FOREST
>
> if ASIAN_MAP
>   create_terrain BAMBOO
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 5
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> elseif ALPINE_MAP
> create_terrain PINE_FOREST
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 5
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> else
> create_terrain FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 5
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> endif
> ```

**Vitruvius:** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

Here it is as it should be:

```rms
/* PRIMARY FOREST */
```

The rest of the piece is sound. The game has the last word.

---

[Next page](wounds_v1_06.md)
