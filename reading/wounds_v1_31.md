# Bug and cure: real maps, broken and mended, page 31 of 34

### 888

> **They ask:** No error, and yet something is not as I wrote it.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 1
>     number_of_clumps 64
>     set_scale_by_groups
>     height_limits 1 2
>     terrain_mask 1
>   }
>
>   create_terrain MOUNTAIN_FOREST
>   {
>     base_terrain SNOW_STRONG
>     land_percent 8
>     number_of_clumps 16
>     set_scaale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain SPAWN_FOREST
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 2
>     number_of_clumps 32
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
>     clumping_factor -10
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_BLEND_A
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
>     clumping_factor -10
>     terrain_mask 1
>   }
> ```

**Vitruvius:** In `create_terrain MOUNTAIN_FOREST` the word `set_scaale_by_groups` is misspelt. It should be `set_scale_by_groups`. There is no error message for this, so the line simply does nothing.

The piece mended:

```rms
create_terrain MOUNTAIN_FOREST
{
  base_terrain SNOW_STRONG
  land_percent 8
  number_of_clumps 16
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `SPAWN_TERRAIN`, `BASE_TERRAIN`, `MOUNTAIN_FOREST`, `SPAWN_FOREST`, `SPAWN_BLEND_A` are defined in a part you did not send.

---

### 889

> **They ask:** Short answer: which line, and what should it be?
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

**Vitruvius:** Wrong:

```rms
const LAYER_D 41
```

Right:

```rms
#const LAYER_D 41
```

The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

---

### 890

> **They ask:** My conditions no longer match each other.
>
> ```rms
> <LAND_GENERATION>
>   if TINY_MAP
>   else if SMALL_MAP
>   elseif LUDIKRIS_MAP
>   else
>     #define NO_SECOND_FOREST
>   endif
>
>   if NO_SECOND_FOREST
>   else
>     create_player_lands
>     {
>       terrain_type MEADOW_TERRAIN
>
>       if LUDIKRIS_MAP
>         number_of_tiles 1024
>       else
>         number_of_tiles 300
>       endif
>
>       if LUDIKRIS_MAP
>         base_size 12
>       else
>         base_size 6
>       endif
>
>       clumping_factor 15
>       other_zone_avoidance_distance 16
>       base_elevation 4
>       land_id 501
>       zone 2
>     }
>   endif
>
>   create_land
>   {
>     terrain_type CORNER_TERRAIN
>     land_percent 100
>     base_size 0
>     top_border 92
>     left_border 92
>     right_border -10
>     bottom_border -10
>     base_elevation 0
>     land_position 99 99
>   }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

So it should stand:

```rms
if TINY_MAP
elseif SMALL_MAP
elseif LUDIKRIS_MAP
else
  #define NO_SECOND_FOREST
endif
```

The rest of the piece is sound. The game has the last word. I take for granted that `MEADOW_TERRAIN`, `CORNER_TERRAIN` are defined in a part you did not send.

---

### 891

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
> /* the outside*/
> create_terrain GRASS_CLIFFS {
>   base_terrain DESERT
>   land_percent 100
>   number_of_clumps 999
>   height_limits 7 7
> }
> create_terrain GRASS {
>   base_terrain GRASS_CLIFFS
>   land_percent 100
>   number_of_clumps 999
>   spacing_to_other_terrain_types 7
>   set_avoid_player_start_areas
> }
>
> /* forests */
> create_terrain DLC_FORESTAUTUMN {
>   base_terrain GRASS
>   land_percent 9
>   number_of_clumps 20
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
>
> /* the crater */
> create_terrain GRASS2 {
>   base_terrain DESERT
>   land_percent 100
>   number_of_clumps 999
>   height_limits 6 6
>   terrain_mask 1
> }
> create_terrain GRASS {
>   base_terrain DESERT
>   land_percent 100
>   number_of_clumps 999
>   height_limits 5 5
>   terrain_mask 1
> }
> create_terrain GRASS3 {
>   base_terrain DESERT
>   land_percent 100
>   number_of_clumps 999
>   height_limits 4 4
>   terrain_mask 1
> }
> create_terrain DLC_DRYGRASS {
>   base_terrain DESERT
>   land_percent 100
>   number_of_clumps 999
>   height_limits 3 3
>   terrain_mask 1
> }
> create_terrain DIRT3 {
>   base_terrain DESERT
>   land_percent 100
>   number_of_clumps 999
>   height_limits 2 2
>   terrain_mask 1
> }
> create_terrain DIRT2 {
>   base_terrain DESERT
>   land_percent 100
>   number_of_clumps 999
>   height_limits 1 1
>   terrain_mask 1
> }
> create_terrain DIRT {
>   base_terrain DESERT
>   land_percent 100
>   number_of_clumps 999
>   height_limits 0 0
>   terrain_mask 1
> }
> create_terrain DLC_DESERTGRAVEL {
>   base_terrain DIRT
>   land_percent 100
>   number_of_clumps 999
>   if TINY_MAP      spacing_to_other_terrain_types 5
>   elseif SMALL_MAP  spacing_to_other_terrain_types 6
>   elseif LUDIKRIS_MAP  spacing_to_other_terrain_types 14
>   else        spacing_to_other_terrain_types 7
>   endif
> }
> create_terrain DLC_BLACK {
>   base_terrain DLC_DESERTGRAVEL
>   land_percent 100
>   number_of_clumps 999
>   terrain_mask 2
>   if TINY_MAP      spacing_to_other_terrain_types 1
>   elseif SMALL_MAP  spacing_to_other_terrain_types 1
>   elseif MEDIUM_MAP  spacing_to_other_terrain_types 1
>   elseif LUDIKRIS_MAP  spacing_to_other_terrain_types 4
>   else        spacing_to_other_terrain_types 2
> }
> create_terrain GRAVEL_DRY {
>   base_terrain DLC_BLACK
>   land_percent 100
>   number_of_clumps 999
>   if TINY_MAP      spacing_to_other_terrain_types 1
>   elseif SMALL_MAP  spacing_to_other_terrain_types 1
>   elseif MEDIUM_MAP  spacing_to_other_terrain_types 1
>   elseif LUDIKRIS_MAP  spacing_to_other_terrain_types 4
>   else        spacing_to_other_terrain_types 2
>   endif
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

```rms
/* the outside */
```

**2.** The `endif` that belongs to `if TINY_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
create_terrain DLC_BLACK {
  base_terrain DLC_DESERTGRAVEL
  land_percent 100
  number_of_clumps 999
  terrain_mask 2
  if TINY_MAP      spacing_to_other_terrain_types 1
  elseif SMALL_MAP  spacing_to_other_terrain_types 1
  elseif MEDIUM_MAP  spacing_to_other_terrain_types 1
  elseif LUDIKRIS_MAP  spacing_to_other_terrain_types 4
  else        spacing_to_other_terrain_types 2
  endif
}
```

I found nothing else wrong in what you sent. I take for granted that `GRASS_CLIFFS`, `GRAVEL_DRY` are defined in a part you did not send.

---

### 892

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
> number_of_objects 5
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 14
> max_distance_to_players 19
> min_distance_group_placement 9
> max_distance_to_other_zones 7
> }
>
> create_object RELIC
> {
> number_of_objects 1
> number_of_groups 10
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> min_distance_group_placement 2
> temp_min_distance_group_placement 10
> terrain_to_place_on SNOW
> }
>
> create_object SHORE_FISH
> {
> number_of_objects 40
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 3
> min_distance_group_placement 3
> }
>
> create_object DORADO
> {
> number_of_objects 25
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 5
> min_distance_group_placement 3
> terrain_to_place_on MED_WATER
> }
>
> create_object GOLD
> {
> number_of_objects 7
> number_of_groups 3
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> min_distance_group_placement 5
> temp_min_distance_group_placement 7
> set_scaling_to_map_size
> terrain_to_place_on SNOW
> }
>
> create_object STONE
> {
> number_of_objects 4
> number_of_groups 2
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> min_distance_group_placement 5
> temp_min_distance_group_placement 8
> set_scaling_to_map_size
> terrain_to_place_on SNOW
> }
>
>
> create_elevation 7
> {
> base_terrain GRASS3
> number_of_tiles 9999
> number_of_clumps 9999
> }
>
> <CONNECTION_GENERATION>
>
> create_connect_all_lands
> {
> replace_terrain WATER SHALLOW
> replace_terrain MED_WATER SHALLOW
> replace_terrain DEEP_WATER SHALLOW
> terrain_cost WATER 4
> terrain_cost MED_WATER 4
> terrain_cost DEEP_WATER 4
> terrain_size WATER 1 0
> terrain_size MED_WATER 1 0
> terrain_size DEEP_WATER 1 0
> }
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 7`. Each command belongs to its section, and without the heading this one stands in the section above.

Here it is as it should be:

```rms
<ELEVATION_GENERATION>

create_elevation 7
{
base_terrain GRASS3
number_of_tiles 9999
number_of_clumps 9999
}
```

I have read it, not played it: generate it once and look.

---

### 893

> **They ask:** Please check this before I share the map.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR
> {
> number_of_objects 1
> number_of_groups 1
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 11
> max_distance_to_players 16
> }
>
> create_object DEER
> {
> terrain_to_place_on DIRT3
> number_of_objects 3
> number_of_groups 3
> set_loose_grouping
> set_gaia_object_only
> set_scaling_to_map_size
> temp_min_distance_group_placement 25
> min_distance_group_placement 6
> }
>
> create_object GOLD
> {
> terrain_to_place_on DIRT3
> number_of_objects 5
> number_of_groups 6
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> set_scaling_to_map_size
> temp_min_distance_group_placement 16
> min_distance_group_placement 7
> }
>
> create_object STONE
> {
> terrain_to_place_on DIRT3
> number_of_objects 3
> number_of_groups 5
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> set_scaling_to_map_size
> temp_min_distance_group_placement 18
> min_distance_group_placement 7
> }
> ```

**Vitruvius:** This piece is sound: every one of the 4 blocks is closed, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 894

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STRAGGLER_A {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 8
>   max_distance_to_players 19
>   min_distance_group_placement 1
> }
>
> create_object STRAGGLER_B {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 19
>   max_distance_to_players 8
>   min_distance_group_placement 1
> }
>
> /* scatter resources evenly across the map */
>
> /* extra berries */
> create_object FORAGE {
>   number_of_objects 5
>     number_of_groups 9320
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 112
>   min_distance_to_players 40
> }
> ```

**Vitruvius:** In `create_object STRAGGLER_B` the least distance, 19, is greater than the greatest, 8. The game finds no such place and lays nothing, without a word.

Mended:

```rms
create_object STRAGGLER_B {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 8
  max_distance_to_players 19
  min_distance_group_placement 1
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `STRAGGLER_A`, `STRAGGLER_B` are defined in a part you did not send.

---

### 895

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS
> {
> base_terrain DLC_BEACH2
> number_of_clumps               100
> land_percent 100
> spacing_to_other_terrain_types 2
> }
>
> create_terrain DLC_JUNGLEGRASS
> {
> base_terrain GRASS
> number_of_clumps               100
> land_percent 100
> spacing_to_other_terrain_types 1
> }
>
> create_terrain DLC_JUNGLEGRASS
> {
> base_terrain GRASS
> number_of_clumps               100
> land_percent 100
> spacing_to_other_terrain_types 1
> }
>
> create_terrain DLC_JUNGLEGRASS
> {
> base_terrain GRASS
> number_of_clumps               100
> land_percent 100
> spacing_to_other_terrain_types 1
> }
>
> create_terrain DLC_JUNGLEGRASS
> {
> base_terrain GRASS
> number_of_clumps               100
> land_percent 100
> spacing_to_other_terrain_types 1
> }
>
> create_terrain SPECIALLEAVES
> {
> base_terrain DLC_JUNGLEGRASS
> number_of_clumps               100
> land_percent 100
> spacing_to_other_terrain_types 4
> }
>
> create_terrain SPECIALLEAVES
> {
> base_terrain DLC_JUNGLEGRASS
> number_of_clumps               100
> land_percent 100
> spacing_to_other_terrain_types 4
> }
>
> create_terrain SPECIALLEAVES
> {
> base_terrain DLC_JUNGLEGRASS
> number_of_clumps               100
> land_percent 100
> spacing_to_other_terrain_types 4
> }
>
> create_terrain SPECIALLEAVES
> {
> base_terrain DLC_JUNGLEGRASS
> number_of_clumps
> land_percent 100
> spacing_to_other_terrain_types 4
> }
>
> create_terrain DLC_BEACH3
> {
> base_terrain GRASS
> number_of_clumps               100
> land_percent 100
> terrain_mask 1
> }
>
> create_terrain DLC_BEACH3
> {
> base_terrain GRASS
> number_of_clumps               100
> land_percent 100
> terrain_mask 1
> }
>
> create_terrain DLC_BEACH3
> {
> base_terrain GRASS
> number_of_clumps               100
> land_percent 100
> terrain_mask 1
> }
>
> create_terrain DLC_BEACH3
> {
> base_terrain GRASS
> number_of_clumps               100
> land_percent 100
> terrain_mask 1
> }
> ```

**Vitruvius:** Wrong:

```rms
number_of_clumps
```

Right:

```rms
number_of_clumps               100
```

The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 100 is my choice and not my knowledge.

---

### 896

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_FOREST_TRANSITION_B
>   {
>     base_terrain BASE_TERRAIN
>     Land_Percent 2
>     number_of_clumps 128
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 2
>   }
> }
>
>   create_terrain BASE_FOREST_TRANSITION_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 4
>     number_of_clumps 256
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_FOREST_TRANSITION_B
>   {
>     base_terrain BASE_FOREST_TRANSITION_A
>     land_percent 4
>     number_of_clumps 256
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_FOREST_TRANSITION_B
>   {
>     base_terrain BASE_FOREST
>     land_percent 4
>     number_of_clumps 64
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `Land_Percent` has capitals, and this language tells large letters from small ones. Commands are written small: `land_percent`.

```rms
create_terrain BASE_FOREST_TRANSITION_B
{
  base_terrain BASE_TERRAIN
  land_percent 2
  number_of_clumps 128
  set_scale_by_groups
  terrain_mask 1
}
```

**2.** Count the braces at `create_terrain PLACEHOLDER_TERRAIN_A`: one is opened and two are closed.

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain BASE_TERRAIN
  land_percent 100
  number_of_clumps 512
  spacing_to_other_terrain_types 2
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `BASE_FOREST_TRANSITION_B`, `BASE_TERRAIN`, `BASE_FOREST_TRANSITION_A`, `BASE_FOREST` are defined in a part you did not send.

---

### 897

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
>
> ```rms
> <OBJECTS_GENERATION>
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
>    min_distance_to_players 30
>    terrain_to_place_on DLC_DRYGRASS
> }
>
> /* ****************************************************** */
>
>
> create_elevation        7
> {
>   base_terrain      GRASS2
>   number_of_clumps     999999
>   number_of_tiles               999999
>   spacing 2
> }
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 7`. Each command belongs to its section, and without the heading this one stands in the section above.

Here it is as it should be:

```rms
<ELEVATION_GENERATION>

create_elevation        7
{
  base_terrain      GRASS2
  number_of_clumps     999999
  number_of_tiles               999999
  spacing 2
}
```

I have read it, not played it: generate it once and look.

---

### 898

> **They ask:** I want 1 to 3 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> #define GNR_RESSUPERCLOSE
>
> #define GNR_6KER
> #define GNR_HOMESTRAGGLE
>
> #define GNR_NORMALBIRDS
>
> #include_drs GeneratingObjects.inc
>
> if BATTLE_ROYALE
> elseif DEATH_MATCH
> elseif INFINITE_RESOURCES
> else
>   create_object PREDATOR_A
>   {
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 35
>   temp_min_distance_group_placement 20
>   }
> endif
>
> create_object OUTPOST
> {
> number_of_objects 100
> set_scaling_to_map_size
> min_distance_group_placement 3
> set_gaia_object_only
> set_building_capturable
> terrain_to_place_on DLC_DESERTGRAVEL
> actor_area 9999
> actor_area_radius 5
> }
>
> create_object T_WORKSHOP
> {
> number_of_objects 1
> set_gaia_object_only
> set_building_capturable
> place_on_specific_land_id 1
> find_closest
> actor_area 700
> actor_area_radius 10
> }
>
> create_object RANDOM_BURNED_BUILDING
> {
> number_of_objects 1
> number_of_groups 5
> set_scaling_to_map_size
> temp_min_distance_group_placement 30
> min_distance_to_players 25
> terrain_to_place_on DLC_ROADGRAVEL
> avoid_actor_area 5
> avoid_actor_area 9999
> avoid_actor_area 700
> avoid_forest_zone 3
> actor_area 5000
> actor_area_radius 10
> min_distance_to_map_edge 10
> second_object FLAME1
> }
>
> create_object RANDOM_BURNED_BUILDING
> {
> number_of_objects 1
> set_scaling_to_map_size
> number_of_groups 5
> temp_min_distance_group_placement 20
> min_distance_group_placement 3
> actor_area_to_place_in 5000
> avoid_actor_area 700
> avoid_actor_area 5
> avoid_forest_zone 3
> second_object FLAME1
> }
>
> create_object RANDOM_BURNED_BUILDING
> {
> number_of_objects rnd(1, 3)
> set_scaling_to_map_size
> number_of_groups 5
> temp_min_distance_group_placement 20
> min_distance_group_placement 3
> actor_area_to_place_in 5000
> avoid_actor_area 700
> avoid_actor_area 5
> avoid_forest_zone 3
> second_object FLAME1
> }
>
> create_object RANDOM_BURNED_BUILDING
> {
> number_of_objects 1
> set_scaling_to_map_size
> number_of_groups 5
> temp_min_distance_group_placement 20
> min_distance_group_placement 3
> actor_area_to_place_in 5000
> avoid_actor_area 700
> avoid_actor_area 5
> avoid_forest_zone 3
> second_object FLAME1
> }
>
> create_object RANDOM_BURNED_BUILDING
> {
> number_of_objects 1
> set_scaling_to_map_size
> number_of_groups 5
> temp_min_distance_group_placement 20
> min_distance_group_placement 3
> actor_area_to_place_in 5000
> avoid_actor_area 700
> avoid_actor_area 5
> avoid_forest_zone 3
> second_object FLAME1
> }
>
> create_object MARKET_STALL
> {
> number_of_objects 50
> set_scaling_to_map_size
> temp_min_distance_group_placement 5
> set_gaia_object_only
> set_gaia_unconvertible
> actor_area_to_place_in 5000
> actor_area 5002
> actor_area_radius 1
> avoid_actor_area 5
> terrain_to_place_on DLC_ROADGRAVEL
> }
>
> create_object GOODS
> {
> number_of_objects 50
> set_scaling_to_map_size
> temp_min_distance_group_placement 5
> set_gaia_object_only
> set_gaia_unconvertible
> actor_area_to_place_in 5002
> avoid_actor_area 5
> terrain_to_place_on DLC_ROADGRAVEL
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

Here it is as it should be:

```rms
create_object RANDOM_BURNED_BUILDING
{
number_of_objects rnd(1,3)
set_scaling_to_map_size
number_of_groups 5
temp_min_distance_group_placement 20
min_distance_group_placement 3
actor_area_to_place_in 5000
avoid_actor_area 700
avoid_actor_area 5
avoid_forest_zone 3
second_object FLAME1
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `T_WORKSHOP`, `RANDOM_BURNED_BUILDING`, `FLAME1`, `MARKET_STALL`, `GOODS` are defined in a part you did not send.

---

### 899

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object ROCK {
>   number_of_objects 2
>   group_variance 2
>   group_placement_radius 2
>   number_of_groups 20
>   terrain_to_place_on DCL_WETBEACH
>   min_distance_group_placement 1
> }
>
> // neutral docks
>
> create_actor_area 1 1 1 0  create_actor_area 1 1 11 10
> if TINY_MAP
>   create_actor_area 118 1 2 0  create_actor_area 118 1 12 10
>   create_actor_area 1 118 3 0  create_actor_area 1 118 13 10
>   create_actor_area 118 118 4 0  create_actor_area 118 118 14 10
> elseif SMALL_MAP
>   create_actor_area 142 1 2 0  create_actor_area 142 1 12 10
>   create_actor_area 1 142 3 0  create_actor_area 1 142 13 10
>   create_actor_area 142 142 4 0  create_actor_area 142 142 14 10
> elseif MEDIUM_MAP
>   create_actor_area 166 1 2 0  create_actor_area 166 1 12 10
>   create_actor_area 1 166 3 0  create_actor_area 1 166 13 10
>   create_actor_area 166 166 4 0  create_actor_area 166 166 14 10
> elseif LARGE_MAP
>   create_actor_area 198 1 2 0  create_actor_area 198 1 12 12
>   create_actor_area 1 198 3 0  create_actor_area 1 198 13 12
>   create_actor_area 198 198 4 0  create_actor_area 198 198 14 12
> elseif HUGE_MAP
>   create_actor_area 218 1 2 0  create_actor_area 218 1 12 15
>   create_actor_area 1 218 3 0  create_actor_area 1 218 13 15
>   create_actor_area 218 218 4 0  create_actor_area 218 218 14 15
> elseif GIGANTIC_MAP
>   create_actor_area 238 1 2 0  create_actor_area 238 1 12 20
>   create_actor_area 1 238 3 0  create_actor_area 1 238 3 20
>   create_actor_area 238 238 4 0  create_actor_area 238 238 14 20
> elseif LUDIKRIS_MAP
>   create_actor_area 478 1 2 0  create_actor_area 478 1 2 25
>   create_actor_area 1 478 3 0  create_actor_area 1 478 3 25
>   create_actor_area 478 478 4 0  create_actor_area 478 478 4 25
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** There is no `DCL_WETBEACH`. The name is `DLC_WETBEACH`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_object ROCK {
  number_of_objects 2
  group_variance 2
  group_placement_radius 2
  number_of_groups 20
  terrain_to_place_on DLC_WETBEACH
  min_distance_group_placement 1
}
```

**2.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* neutral docks */
```

**3.** The `endif` that belongs to `if TINY_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
if TINY_MAP
  create_actor_area 118 1 2 0  create_actor_area 118 1 12 10
  create_actor_area 1 118 3 0  create_actor_area 1 118 13 10
  create_actor_area 118 118 4 0  create_actor_area 118 118 14 10
elseif SMALL_MAP
  create_actor_area 142 1 2 0  create_actor_area 142 1 12 10
  create_actor_area 1 142 3 0  create_actor_area 1 142 13 10
  create_actor_area 142 142 4 0  create_actor_area 142 142 14 10
elseif MEDIUM_MAP
  create_actor_area 166 1 2 0  create_actor_area 166 1 12 10
  create_actor_area 1 166 3 0  create_actor_area 1 166 13 10
  create_actor_area 166 166 4 0  create_actor_area 166 166 14 10
elseif LARGE_MAP
  create_actor_area 198 1 2 0  create_actor_area 198 1 12 12
  create_actor_area 1 198 3 0  create_actor_area 1 198 13 12
  create_actor_area 198 198 4 0  create_actor_area 198 198 14 12
elseif HUGE_MAP
  create_actor_area 218 1 2 0  create_actor_area 218 1 12 15
  create_actor_area 1 218 3 0  create_actor_area 1 218 13 15
  create_actor_area 218 218 4 0  create_actor_area 218 218 14 15
elseif GIGANTIC_MAP
  create_actor_area 238 1 2 0  create_actor_area 238 1 12 20
  create_actor_area 1 238 3 0  create_actor_area 1 238 3 20
  create_actor_area 238 238 4 0  create_actor_area 238 238 14 20
elseif LUDIKRIS_MAP
  create_actor_area 478 1 2 0  create_actor_area 478 1 2 25
  create_actor_area 1 478 3 0  create_actor_area 1 478 3 25
  create_actor_area 478 478 4 0  create_actor_area 478 478 4 25
endif
```

The rest is in order.

---

### 900

> **They ask:** I ask for STONE for every player, and nobody gets any.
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

So it should stand:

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

Nothing else here troubles me. Try it in the game.

---

### 901

> **They ask:** The lots do not fall as I expect.
>
> ```rms
> <OBJECTS_GENERATION>
> /* far stone */
> create_object STONE
> {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 1
> }
>
> create_object SHEEP
> {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 9
>   set_circular_placement
>   avoid_forest_zone 1
> }
> create_object SHEEP
> {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 23
>   set_circular_placement
>   avoid_forest_zone 1
> }
>
> create_object DEER
> {
>   number_of_objects 4
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 1
>   min_distance_to_players 17
>   max_distance_to_players 21
>   set_circular_placement
> }
>
> create_object BOAR
> {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 1
>   min_distance_to_players 16
>   max_distance_to_players 19
>   set_circular_placement
> }
>
> create_object WOLF
> {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>   percent_chance 23
>     min_distance_to_players    30
>     max_distance_to_players    33
>   percent_chance 33
>     min_distance_to_players    34
>     max_distance_to_players    37
>   percent_chance 34
>     min_distance_to_players    37
>     max_distance_to_players    40
>   end_random
>   set_circular_placement
>   temp_min_distance_group_placement 15
>   avoid_forest_zone 1
> }
>
> /* scattered resources */
>
> create_object FORAGE {
>     number_of_groups 9320
>   number_of_objects 4
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_to_players 40
>   set_circular_placement
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 64
>   avoid_forest_zone 4
> }
>
> /* extra gold */
> create_object GOLD {
>     number_of_groups 9320
>   number_of_objects 3
>     group_placement_radius 1
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_to_players 30
>   set_circular_placement
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 40
>   avoid_forest_zone 1
> }
> ```

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

Put this in its place:

```rms
create_object WOLF
{
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  start_random
  percent_chance 33
    min_distance_to_players    30
    max_distance_to_players    33
  percent_chance 33
    min_distance_to_players    34
    max_distance_to_players    37
  percent_chance 34
    min_distance_to_players    37
    max_distance_to_players    40
  end_random
  set_circular_placement
  temp_min_distance_group_placement 15
  avoid_forest_zone 1
}
```

The rest is in order.

---

### 902

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD
> {
> number_of_objects 5
> set_tight_grouping
> group_placement_radius 3
> set_place_for_every_player
> set_gaia_object_only
> min_distance_to_players 17
> max_distance_to_players 22
> min_distance_group_placement 9
>
> create_object STONE
> {
> number_of_objects 4
> group_placement_radius 2
> set_tight_grouping
> set_place_for_every_player
> min_distance_to_players 19
> max_distance_to_players 24
> min_distance_group_placement 9
> }
>
> create_object GOLD
> {
> number_of_objects 4
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 26
> max_distance_to_players 22
> min_distance_group_placement 8
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The block of `create_object GOLD` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_object GOLD
{
number_of_objects 5
set_tight_grouping
group_placement_radius 3
set_place_for_every_player
set_gaia_object_only
min_distance_to_players 17
max_distance_to_players 22
min_distance_group_placement 9
}
```

**2.** `set_gaia_object_only` is missing. No player can own STONE, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object STONE
{
number_of_objects 4
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 19
max_distance_to_players 24
min_distance_group_placement 9
}
```

**3.** `GOLD` must lie at least 26 tiles from the players and at most 22. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object GOLD
{
number_of_objects 4
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 22
max_distance_to_players 26
min_distance_group_placement 8
}
```

I have read it, not played it: generate it once and look.

---

### 903

> **They ask:** No error, and yet something is not as I wrote it.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation        3
> {
>   base_terrain                DESERT
>   number_of_clumps     7
>   number_of_tiles     800
>   set_scale_by_groups
>   set_scale_by_ssize
> }
>
> create_elevation        3
> {
>   base_terrain                DIRT
>   number_of_clumps     7
>   number_of_tiles     800
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        1
> {
>   base_terrain                GRASS
>   number_of_clumps     7
>   number_of_tiles     800
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```

**Vitruvius:** In `create_elevation 3` the word `set_scale_by_ssize` is misspelt. It should be `set_scale_by_size`. There is no error message for this, so the line simply does nothing.

Here it is as it should be:

```rms
create_elevation        3
{
  base_terrain                DESERT
  number_of_clumps     7
  number_of_tiles     800
  set_scale_by_groups
  set_scale_by_size
}
```

Nothing else here troubles me. Try it in the game.

---

### 904

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <PLAYER_SETUP>
> random_placement #define GIGA_PACK10 #define LOCKEDTREASURES
>
> /* ****************************************************** */
>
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
> <TERRAIN_GENERATION>
>
> create_terrain WATER
> {
> base_terrain PALM_DESERT
> spacing_to_other_terrain_types 0
> land_percent 100
> }
>
> create_terrain WATER
> {
> base_terrain PALM_DESERT
> spacing_to_other_terrain_types 0
> land_percent 100
> }
>
> create_terrain WATER
> {
> base_terrain PALM_DESERT
> spacing_to_other_terrain_types 0
> land_percent 100
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 5 blocks is closed, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 905

> **They ask:** I removed a line that looked like a title. Was that wrong?
>
> ```rms
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain WATER
>
> create_land {
>   terrain_type GRASS3
>   land_percent 99
>   left_border 37
>   right_border 37
>   top_border 37
>   bottom_border 37
>   other_zone_avoidance_distance 5
>   land_id 1
> }
>
> create_player_lands {
>   terrain_type GRASS
>   land_percent 99
>   base_size 9
> if GIGANTIC_MAP
>     left_border 10
>     right_border 10
>     top_border 10
>     bottom_border 10
>     border_fuzziness 6
> elseif HUGE_MAP
>     left_border 10
>     right_border 10
>     top_border 10
>     bottom_border 10
>     border_fuzziness 6
> elseif LARGE_MAP
>     left_border 11
>     right_border 11
>     top_border 11
>     bottom_border 11
>     border_fuzziness 7
> elseif MEDIUM_MAP
>     left_border 13
>     right_border 13
>     top_border 13
>     bottom_border 13
>     border_fuzziness 7
> else
>     left_border 16
>     right_border 16
>     top_border 16
>     bottom_border 16
>     border_fuzziness 8
> endif
>
>   clumping_factor 10
>   zone 1
>   other_zone_avoidance_distance 5
> }
>
> <ELEVATION_GENERATION>
> create_elevation 7 {
>   base_terrain GRASS
>   number_of_tiles 666
>   number_of_clumps 25
>   set_scale_by_size
>   set_scale_by_groups
> }
>
> create_terrain ROAD {
>   base_terrain WATER
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 4
> }
> ```

**Vitruvius:** `create_terrain ROAD` has no business in the section before it. Its own heading, `<TERRAIN_GENERATION>`, has been lost.

Here it is as it should be:

```rms
<TERRAIN_GENERATION>
create_terrain ROAD {
  base_terrain WATER
  land_percent 99
  number_of_clumps 999
  spacing_to_other_terrain_types 4
}
```

Everything else may stay as it is. Generate the map and see.

---

### 906

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DLC_GOAT {
>   number_of_groups 9320
>   number_of_objects 2
>   set_gaia_object_only
>   temp_min_distance_group_placement 20
>   avoid_forest_zone 2
>   avoid_cliff_zone 2
> }
> create_object DLC_IBEX {
>   number_of_groups 9320
>   number_of_objects rnd(2, 5)
>   set_gaia_object_only
>   temp_min_distance_group_placement 21
>   avoid_forest_zone 2
>   avoid_cliff_zone 2
>   terrain_to_place_on GRAVEL
> }
> create_object BOAR {
>   number_of_groups 9320
>   number_of_objects 1
>   set_gaia_object_only
>   temp_min_distance_group_placement 24
>   avoid_forest_zone 2
>   avoid_cliff_zone 2
> }
>
> /* birds */
> create_object HAWK {
>   number_of_objects 3
>   set_scaling_to_map_size
> }
> create_object FALCON {
>   number_of_objects 3
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(2, 5)` falls in two. Write it in one piece: `rnd(2,5)`.

Here it is as it should be:

```rms
create_object DLC_IBEX {
  number_of_groups 9320
  number_of_objects rnd(2,5)
  set_gaia_object_only
  temp_min_distance_group_placement 21
  avoid_forest_zone 2
  avoid_cliff_zone 2
  terrain_to_place_on GRAVEL
}
```

I found nothing else wrong in what you sent. I take for granted that `GRAVEL`, `FALCON` are defined in a part you did not send.

---

### 907

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> if HIGH_FOOD
> create_object DEER
> {
>    number_of_objects 8
>    group_variance 1
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    19
> }
> elseif LOW_FOOD
> create_object DEER
> {
>    number_of_objects 2
>    group_variance 1
>    set_loose grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    19
> }
> elseif MED_FOOD
> create_object DEER
> {
>    number_of_objects 4
>    group_variance 1
>    set_loose_grouping
>    set_place_for_every_player
>    min_distance_to_players    19
> }
> endif
>
> create_object OAKTREE
> {
>   number_of_objects          15
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
>
> create_object PINETREE
> {
>   number_of_objects          15
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
>
> if HIGH_FOOD
> create_object TUNA
> {
>   number_of_objects                   10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> create_object SNAPPER
> {
>   number_of_objects                   10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> create_object SHORE_FISH
> {
>   number_of_objects                   25
>   set_scaling_to_map_size
>   min_distance_group_placement         3
>   set_gaia_object_only
> }
> elseif LOW_FOOD
> create_object TUNA
> {
>   number_of_objects                   2
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> create_object SNAPPER
> {
>   number_of_objects                   2
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> create_object SHORE_FISH
> {
>   number_of_objects                   4
>   set_scaling_to_map_size
>   min_distance_group_placement         3
>   set_gaia_object_only
> }
> elseif MED_FOOD
> create_object TUNA
> {
>   number_of_objects                   5
>   set_scaling_to_map_size
>   set_gaia_object_only
> }
> max_distance_to_other_zones         4
> create_object SNAPPER
> {
>   number_of_objects                   5
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> create_object SHORE_FISH
> {
>   number_of_objects                   12
>   set_scaling_to_map_size
>   min_distance_group_placement         3
>   set_gaia_object_only
> }
> endif
>
> /* ****************************************************** */
>
>
> create_elevation        7
> {
>   base_terrain                GRASS
>   number_of_clumps     14
>   number_of_tiles     3000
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
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object DEER
{
   number_of_objects 2
   group_variance 1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    19
}
```

**2.** `set_gaia_object_only` is missing. No player can own DEER, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object DEER
{
   number_of_objects 4
   group_variance 1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    19
}
```

**3.** The block of `create_object TUNA` is closed one line too early, and `max_distance_to_other_zones         4` is left outside. A setting counts only between the braces.

```rms
create_object TUNA
{
  number_of_objects                   5
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
}
```

**4.** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 7`. Each command belongs to its section, and without the heading this one stands in the section above.

```rms
<ELEVATION_GENERATION>

create_elevation        7
{
  base_terrain                GRASS
  number_of_clumps     14
  number_of_tiles     3000
  set_scale_by_groups
  set_scale_by_size
}
```

The rest of the piece is sound. The game has the last word.

---

### 908

> **They ask:** Do any of my settings contradict each other?
>
> ```rms
> <OBJECTS_GENERATION>
>   create_object FORAGE
>   {
>     number_of_objects            6
>     number_of_groups            7
>     group_placement_radius          3
>     set_tight_grouping
>   set_loose_grouping
>     set_gaia_object_only
>     min_distance_to_players          20
>     temp_min_distance_group_placement    16
>     min_distance_group_placement      6
>     max_distance_to_other_zones        3
>   }
>
>   create_object PINETREE
>   {
>     number_of_objects            30
>     set_gaia_object_only
>     set_scaling_to_map_size
>     min_distance_to_players          20
>   }
>
>   create_object TUNA
>   {
>     number_of_objects            1337
>     set_scaling_to_map_size
>     set_gaia_object_only
>     max_distance_to_other_zones        5
>     temp_min_distance_group_placement    6
>   }
>
>   create_object SHORE_FISH
>   {
>     number_of_objects            1
>     number_of_groups            1337
>     temp_min_distance_group_placement    5
>     set_gaia_object_only
>   }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Put this in its place:

```rms
create_object FORAGE
{
  number_of_objects            6
  number_of_groups            7
  group_placement_radius          3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players          20
  temp_min_distance_group_placement    16
  min_distance_group_placement      6
  max_distance_to_other_zones        3
}
```

I have read it, not played it: generate it once and look.

---

### 909

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <ELEVATION_GENERATION>
>
> create_elevation        4
> {
>   base_terrain                DIRT
>   number_of_clumps     20
>   number_of_tiles     2400
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        2
> {
>   base_terrain                DIRT
>   number_of_clumps     20
>   number_of_tiles     2400
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> create_terrain LEAVES
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 4
>   land_percent                   1000
>   number_of_clumps               100
> }
>
> create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   DIRT
>   land_percent                   100
>   number_of_clumps               100
>   terrain_mask 1
> }
>
> create_terrain DIRT
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               100
> }
> ```

**Vitruvius:** Wrong:

```rms
land_percent                   1000
```

Right:

```rms
land_percent                   100
```

A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

---

### 910

> **They ask:** Something in here is broken.
>
> ```rms
> <OBJECTS_GENERATION>
> /* Near Gold */
> create_object GOLD
> {
>   number_of_objects           rnd(3, 6)    /* How many GOLD tiles per group */
>   number_of_groups           2    /* How many groups of GOLD per player */
>   set_tight_grouping              /* Grouping type set to tight for this GOLD */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   set_place_for_every_player          /* Places GOLD for each player land */
>   min_distance_to_players       10    /* Minimum distance of GOLD generation from player origin */
>   max_distance_to_players       16    /* Maximum distance of GOLD generation from player origin */
>   min_distance_group_placement     4    /* Minimum distance between group members */
>   avoid_forest_zone 2              /* Avoid FOREST tile to prevent trapped Resource */
>   enable_tile_shuffling            /* Increases randomness of object positions */
> }
> /* Eyecandy for far resources */
> create_object ROCK_1
> {
>     number_of_objects          1    /* Number of BOULDER per group */
>     number_of_groups           4    /* Number of groups of BOULDER */
>   group_variance            2
>   min_distance_to_players       32    /* Minimum distance of BOULDER generation from player origin */
>   set_scaling_to_map_size
>   actor_area               69    /* Actor area ID 69 */
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(3, 6)` falls in two. Write it in one piece: `rnd(3,6)`.

Mended:

```rms
create_object GOLD
{
  number_of_objects rnd(3,6)    /* How many GOLD tiles per group */
  number_of_groups           2    /* How many groups of GOLD per player */
  set_tight_grouping              /* Grouping type set to tight for this GOLD */
  set_gaia_object_only            /* Required for gaia objects placed per-player */
  set_place_for_every_player          /* Places GOLD for each player land */
  min_distance_to_players       10    /* Minimum distance of GOLD generation from player origin */
  max_distance_to_players       16    /* Maximum distance of GOLD generation from player origin */
  min_distance_group_placement     4    /* Minimum distance between group members */
  avoid_forest_zone 2              /* Avoid FOREST tile to prevent trapped Resource */
  enable_tile_shuffling            /* Increases randomness of object positions */
}
```

The rest is in order.

---

### 911

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> if LUDIKRIS_MAP
> create_object RELIC {
>   number_of_objects 250
>   min_distance_to_players 40
>   temp_min_distance_group_placement 110
>   min_distance_group_placement 1
>   terrain_to_place_on CENTER_TERRAIN_TYPE
>   avoid_forest_zone 2
> }
> else
> create_object RELIC {
>   if TINY_MAP number_of_objects 5
>   elseif SMALL_MAP number_of_objects 5
>   else if MEDIUM_MAP number_of_objects 5
>   elseif LARGE_MAP number_of_objects 7
>   else number_of_objects 8
>   endif
>   min_distance_to_players 23
>   temp_min_distance_group_placement 25
>   min_distance_group_placement 1
>   terrain_to_place_on CENTER_TERRAIN_TYPE
>   avoid_forest_zone 2
> }
> endif
>
> /* near forage
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 9
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 3
>   actor_area 11
>   actor_area_radius 11
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_object RELIC {
  if TINY_MAP number_of_objects 5
  elseif SMALL_MAP number_of_objects 5
  elseif MEDIUM_MAP number_of_objects 5
  elseif LARGE_MAP number_of_objects 7
  else number_of_objects 8
  endif
  min_distance_to_players 23
  temp_min_distance_group_placement 25
  min_distance_group_placement 1
  terrain_to_place_on CENTER_TERRAIN_TYPE
  avoid_forest_zone 2
}
```

**2.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* near forage */
```

**3.** In `create_object FORAGE` the least distance, 13, is greater than the greatest, 9. The game finds no such place and lays nothing, without a word.

```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 3
  actor_area 11
  actor_area_radius 11
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `CENTER_TERRAIN_TYPE` is defined in a part you did not send.

---

### 912

> **They ask:** Can you mend this?
>
> > *[Map of 3,233 characters, whole in the lesson itself.]*

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

Here it is as it should be:

```rms
start_random
  percent_chance 50 #define T1_UP
  percent_chance 50 #define T1_DOWN
end_random
```

Everything else may stay as it is. Generate the map and see.

---

### 913

> **They ask:** Is anything wrong here?
>
> ```rms
> <OBJECTS_GENERATION>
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
>   max_distance_to_players    25
>   min_distance_group_placement  7
>   max_distance_to_other_zones  5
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
>   min_distance_to_players    18
>   max_distance_to_players    25
>   min_distance_group_placement  7
>   max_distance_to_other_zones  5
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 2 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 914

> **They ask:** check this please
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain MIDDLE_TERRAIN
>     number_of_tiles 24
>     number_of_clumps 24
>     set_scale_by_groups
>     terrain_mask 2
>   }
>
>   create_terrain SNOW_LIGHT
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 24
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SNOW_LIGHT
>   {
>   terrain_to_place_on GRASS
>     base_terrain BASE_FOREST
>     land_percent 1
>     number_of_clumps 64
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
> <CONNECTION_GENERATION>
>   create_connect_all_players_land
>   {
>     replace_terrain WATER_SHALLOW SHALLOWS
>     replace_terrain WATER_MEDIUM SHALLOWS
>     replace_terrain WATER_DEEP SHALLOWS
>
>     terrain_cost BASE_TERRAIN 1
>     terrain_cost WATER_SHALLOW 2
>     terrain_cost WATER_MEDIUM 3
>     terrain_cost WATER_DEEP 4
>
>     terrain_size WATER_SHALLOW 1 0
>     terrain_size WATER_MEDIUM 1 0
>     terrain_size WATER_DEEP 1 0
>   }
> ```

**Vitruvius:** In `create_terrain SNOW_LIGHT` stands `terrain_to_place_on GRASS`, a word for `create_object`. `create_terrain` does not know it.

Put this in its place:

```rms
create_terrain SNOW_LIGHT
{
  base_terrain BASE_FOREST
  land_percent 1
  number_of_clumps 64
  set_scale_by_groups
  terrain_mask 1
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BASE_TERRAIN`, `MIDDLE_TERRAIN`, `BASE_FOREST` are defined in a part you did not send.

---

### 915

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_DRYGRASS
> {
>   base_terrain                   DLC_DESERTGRAVEL
>   land_percent                   100
>   number_of_clumps               1000
> spacing_to_other_terrain_types 24
> }
>
> create_terrain GRASS
> {
>   base_terrain                   DIRT3
>   land_percent                   2
>   number_of_clumps               16
> spacing_to_other_terrain_types 0
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DLC_DESERTGRAVEL
>   land_percent                   100
>   number_of_clumps               1000
> spacing_to_other_terrain_types 0
> }
>
> create_terrain ROAD
> {
>   base_terrain                   DLC_DRYGRASS
>   land_percent                   100
>   number_of_clumps
> spacing_to_other_terrain_types 10
> }
> ```

**Vitruvius:** Wrong:

```rms
number_of_clumps
```

Right:

```rms
number_of_clumps               1000
```

The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 1000 is my choice and not my knowledge.

---

### 916

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object PALMTREE
> {
> number_of_objects 3
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 8
> max_distance_to_players 6
> min_distance_group_placement 2
> }
>
> create_object SHORE_FISH
> {
> number_of_objects 40
> set_gaia_object_only
> set_scaling_to_map_size
> temp_min_distance_group_placement 6
> }
> }
>
> create_object TUNA
> {
> number_of_objects 25
> set_gaia_object_only
> set_scling_to_map_size
> temp_min_distance_group_placement 7
> terrain_to_place_on MED_WATER
> }
>
> create_object MARLIN2
> {
> number_of_objects 12
> set_gaia_object_only
> set_scaling_to_map_size
> temp_min_distance_group_placement 8
> terrain_to_place_on MED_WATER
> }
>
> create_object FORAGE
> {
> number_of_objects 6
> number_of_groups 1
> set_tight_grouping
> group_placement_radius 3
> set_place_for_every_player
> min_distance_to_players 10
> max_distance_to_players 12
> min_distance_group_placement 6
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** In `create_object PALMTREE` the least distance, 8, is greater than the greatest, 6. The game finds no such place and lays nothing, without a word.

```rms
create_object PALMTREE
{
number_of_objects 3
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 6
max_distance_to_players 8
min_distance_group_placement 2
}
```

**2.** Count the braces at `create_object SHORE_FISH`: one is opened and two are closed.

```rms
create_object SHORE_FISH
{
number_of_objects 40
set_gaia_object_only
set_scaling_to_map_size
temp_min_distance_group_placement 6
}
```

**3.** In `create_object TUNA` the word `set_scling_to_map_size` is misspelt. It should be `set_scaling_to_map_size`. There is no error message for this, so the line simply does nothing.

```rms
create_object TUNA
{
number_of_objects 25
set_gaia_object_only
set_scaling_to_map_size
temp_min_distance_group_placement 7
terrain_to_place_on MED_WATER
}
```

**4.** For things that belong to nobody, such as FORAGE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

```rms
create_object FORAGE
{
number_of_objects 6
number_of_groups 1
set_tight_grouping
group_placement_radius 3
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 6
}
```

Everything else may stay as it is. Generate the map and see.

---

[Next page](wounds_v1_32.md)
