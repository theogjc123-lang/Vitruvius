# Bug and cure: real maps, broken and mended, page 4 of 35

### 103

> **They ask:** Since my last change everyone starts with nothing.
>
> ```rms
> <LAND_GENERATION>
> base_terrain VODA
>
> create_player_lands
> {
>   land_id 9
>   terrain_type                     LAYER_A
>   land_percent                     100
>   base_size                        9
>   circle_radius        38 0
>   border_fuzziness                 15
>   set_zone_by_team
>   other_zone_avoidance_distance    7
> }
>
> /* ****************************************************** */
>
> <TERRAIN_GENERATION>
>
> #include_drs F_ColorCorrection.inc
>
> #define WMASK_VODA
> #include_drs F_WaterMasking.inc
>
> /* PRIMARY FOREST LARGE CLUMP */
>
> create_terrain WOODIES
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 5
>   land_percent                   9
>   number_of_clumps               4
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PRIMARY FOREST SMALL CLUMP */
>
> create_terrain WOODIES_B
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 5
>   land_percent                   8
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PRIMARY PATCH */
>
>    create_terrain LAYER_B
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               16
>   spacing_to_other_terrain_types 0
>   land_percent                   20
>   set_scale_by_size
> }
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

The piece mended:

```rms
create_player_lands
{
  terrain_type                     LAYER_A
  land_percent                     100
  base_size                        9
  circle_radius        38 0
  border_fuzziness                 15
  set_zone_by_team
  other_zone_avoidance_distance    7
}
```

I have read it, not played it: generate it once and look.

---

### 104

> **They ask:** My map behaves oddly. Is it this part?
>
> > *[Map of 4,158 characters, whole in the lesson itself.]*

**Vitruvius:** This piece is sound: every one of the 4 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 105

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_ytpe MED_WATER  base_size 5  number_of_tiles 1  land_position   12  17  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   11  18  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   10  19  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   9  20  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   8  22  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   7  23  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   6  25  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   5  26  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   5  27  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   4  29  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   3  30  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   3  32  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   2  33  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   2  35  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   2  36  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   2  38  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   2  40  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   1  41  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   1  43  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   1  45  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   1  47  clumping_factor 40 }
> ```

**Vitruvius:** `terrain_ytpe` is no command; the name is `terrain_type`. The game says nothing about it: it passes over the word, and the setting is lost.

Put this in its place:

```rms
create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   12  17  clumping_factor 40 }
```

The rest of the piece is sound. The game has the last word.

---

### 106

> **They ask:** Is every line here in its right place?
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain DLC_JUNGLELEAVES
> {
>   base_terrain                   DLC_JUNGLEGRASS
>   number_of_clumps               94
>   spacing_to_other_terrain_types 0
>   land_percent                   rnd(26,38)
>   set_scale_by_size
> }
>
>    create_terrain SNOW
> {
>   base_terrain                   DLC_JUNGLELEAVES
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
>   land_percent                   100
> }
>    create_terrain DLC_JUNGLEGRASS
> {
>   min_distance_to_players 12
>   base_terrain                   DLC_JUNGLELEAVES
>   number_of_clumps               1000
>   land_percent                   100
> terrain_mask 2
> }
>    create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   DLC_JUNGLELEAVES
>   number_of_clumps               1000
>   land_percent                   100
> terrain_mask 2
> }
> ```

**Vitruvius:** In `create_terrain DLC_JUNGLEGRASS` stands `min_distance_to_players 12`, a word for `create_object`. `create_terrain` does not know it.

The piece mended:

```rms
create_terrain DLC_JUNGLEGRASS
{
  base_terrain                   DLC_JUNGLELEAVES
  number_of_clumps               1000
  land_percent                   100
terrain_mask 2
}
```

The rest of the piece is sound. The game has the last word.

---

### 107

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
> terrain_type MAINLAND
> if GIGANTIC_MAP
> number_of_tiles rnd(500,1000)
> elseif HUGE_MAP
> number_of_tiles rnd(400,900)
> elseif LARGE_MAP
> number_of_tiles rnd(350,850)
> elseif MEDIUM_MAP
> number_of_tiles rnd(300,750)
> elseif SMALL_MAP
> number_of_tiles rnd(250,600)
> elseif TINY_MAP
> number_of_tiles rnd(200,500)
> endif
> base_size 1
> top_border 2
> left_border 2
> right_border 2
> bottom_border 2
> other_zone_avoidance_distance rnd(3,5)
> zone 31
> border_fuzziness rnd(12,30)
> clumping_factor rnd(2,18)
> }
> create_land
> {
> terrain_type MAINLAND
> if GIGANTIC_MAP
> number_of_tiles rnd(500,1000)
> elseif HUGE_MAP
> number_of_tiles rnd(400,900)
> elseif LARGE_MAP
> number_of_tiles rnd(350,850)
> elseif MEDIUM_MAP
> number_of_tiles rnd(300,750)
> elseif SMALL_MAP
> number_of_tiles rnd(250,600)
> elseif TINY_MAP
> number_of_tiles rnd(200,500)
> base_size 1
> top_border 2
> left_border 2
> right_border 2
> bottom_border 2
> other_zone_avoidance_distance rnd(3,5)
> zone 31
> border_fuzziness rnd(12,30)
> clumping_factor rnd(2,18)
> }
> create_land
> {
> terrain_type WATER
> if GIGANTIC_MAP
> number_of_tiles rnd(0,1000)
> elseif HUGE_MAP
> number_of_tiles rnd(0,900)
> elseif LARGE_MAP
> number_of_tiles rnd(0,850)
> elseif MEDIUM_MAP
> number_of_tiles rnd(0,750)
> elseif SMALL_MAP
> number_of_tiles rnd(0,600)
> elseif TINY_MAP
> number_of_tiles rnd(0,500)
> endif
> base_size
> other_zone_avoidance_distance 2
> zone 31
> border_fuzziness rnd(12,30)
> clumping_factor rnd(2,18)
> }
> create_land
> {
> terrain_type WATER
> if GIGANTIC_MAP
> number_of_tiles rnd(0,1000)
> elseif HUGE_MAP
> number_of_tiles rnd(0,900)
> elseif LARGE_MAP
> number_of_tiles rnd(0,850)
> elseif MEDIUM_MAP
> number_of_tiles rnd(0,750)
> elseif SMALL_MAP
> number_of_tiles rnd(0,600)
> else if TINY_MAP
> number_of_tiles rnd(0,500)
> endif
> base_size 1
> other_zone_avoidance_distance 2
> zone 31
> border_fuzziness rnd(12,30)
> clumping_factor rnd(2,18)
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `if GIGANTIC_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
create_land
{
terrain_type MAINLAND
if GIGANTIC_MAP
number_of_tiles rnd(500,1000)
elseif HUGE_MAP
number_of_tiles rnd(400,900)
elseif LARGE_MAP
number_of_tiles rnd(350,850)
elseif MEDIUM_MAP
number_of_tiles rnd(300,750)
elseif SMALL_MAP
number_of_tiles rnd(250,600)
elseif TINY_MAP
number_of_tiles rnd(200,500)
endif
base_size 1
top_border 2
left_border 2
right_border 2
bottom_border 2
other_zone_avoidance_distance rnd(3,5)
zone 31
border_fuzziness rnd(12,30)
clumping_factor rnd(2,18)
}
```

**2.** `base_size` stands there without its number. It needs one. Which you had, I cannot see; I wrote 1, so change it if you meant another.

```rms
create_land
{
terrain_type WATER
if GIGANTIC_MAP
number_of_tiles rnd(0,1000)
elseif HUGE_MAP
number_of_tiles rnd(0,900)
elseif LARGE_MAP
number_of_tiles rnd(0,850)
elseif MEDIUM_MAP
number_of_tiles rnd(0,750)
elseif SMALL_MAP
number_of_tiles rnd(0,600)
elseif TINY_MAP
number_of_tiles rnd(0,500)
endif
base_size 1
other_zone_avoidance_distance 2
zone 31
border_fuzziness rnd(12,30)
clumping_factor rnd(2,18)
}
```

**3.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_land
{
terrain_type WATER
if GIGANTIC_MAP
number_of_tiles rnd(0,1000)
elseif HUGE_MAP
number_of_tiles rnd(0,900)
elseif LARGE_MAP
number_of_tiles rnd(0,850)
elseif MEDIUM_MAP
number_of_tiles rnd(0,750)
elseif SMALL_MAP
number_of_tiles rnd(0,600)
elseif TINY_MAP
number_of_tiles rnd(0,500)
endif
base_size 1
other_zone_avoidance_distance 2
zone 31
border_fuzziness rnd(12,30)
clumping_factor rnd(2,18)
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `MAINLAND` is defined in a part you did not send.

---

### 108

> **They ask:** I deleted something by accident, and I do not know what.
>
> ```rms
> <LAND_GENERATION>
>   if GENERATE_LAND_6
>     create_land
>     {
>       terrain_type CORNER_FOREST
>       number_of_tiles 0
>       base_size 0
>
>       if ANGLE_A
>         land_position 85 85
>       elseif ANGLE_B
>         land_position 85 15
>       elseif ANGLE_C
>         land_position 15 85
>       elseif ANGLE_D
>         land_position 15 15
>       endif
>
>       if FIXED_POSITIONS
>         if 0_TEAM_GAME
>           assign_to AT_TEAM -10 0 0
>         else
>           if L6_T1
>             assign_to AT_TEAM 1 0 0
>           elseif L6_T2
>             assign_to AT_TEAM 2 0 0
>           elseif L6_T3
>             assign_to AT_TEAM 3 0 0
>           elseif L6_T4
>             assign_to AT_TEAM 4 0 0
>           elseif L6_HERMIT
>             assign_to AT_TEAM 0 0 0
>           endif
>         endif
>       else
>         assign_to AT_TEAM -10 0 0
>       endif
>     }
>   endif
>
>   if GENERATE_LAND_7
>     create_land
>     {
>       terrain_type CORNER_FOREST
>       number_of_tiles 0
>       base_size 0
>
>       if ANGLE_A
>         land_position 15 85
>       elseif ANGLE_B
>         land_position 15 15
>       elseif ANGLE_C
>         land_position 85 85
>       elseif ANGLE_D
>         land_position 85 15
>       endif
>
>       if FIXED_POSITIONS
>         if 0_TEAM_GAME
>           assign_to AT_TEAM -10 0 0
>         else
>           if L7_T1
>             assign_to AT_TEAM 1 0 0
>           elseif L7_T2
>             assign_to AT_TEAM 2 0 0
>           elseif L7_T3
>             assign_to AT_TEAM 3 0 0
>           elseif L7_T4
>             assign_to AT_TEAM 4 0 0
>           elseif L7_HERMIT
>             assign_to AT_TEAM 0 0 0
>           endif
>         endif
>       else
>         assign_to AT_TEAM -10 0 0
>       endif
>   endif
> ```

**Vitruvius:** The block of `create_land` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

Put this in its place:

```rms
create_land
{
  terrain_type CORNER_FOREST
  number_of_tiles 0
  base_size 0

  if ANGLE_A
    land_position 15 85
  elseif ANGLE_B
    land_position 15 15
  elseif ANGLE_C
    land_position 85 85
  elseif ANGLE_D
    land_position 85 15
  endif

  if FIXED_POSITIONS
    if 0_TEAM_GAME
      assign_to AT_TEAM -10 0 0
    else
      if L7_T1
        assign_to AT_TEAM 1 0 0
      elseif L7_T2
        assign_to AT_TEAM 2 0 0
      elseif L7_T3
        assign_to AT_TEAM 3 0 0
      elseif L7_T4
        assign_to AT_TEAM 4 0 0
      elseif L7_HERMIT
        assign_to AT_TEAM 0 0 0
      endif
    endif
  else
    assign_to AT_TEAM -10 0 0
  endif
}
```

I found nothing else wrong in what you sent. I take for granted that `CORNER_FOREST` is defined in a part you did not send.

---

### 109

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <TERRAIN_GENERATION>
> // SECONDARY PATCH
>
> if DESERT_MAP
>    create_terrain DIRT3
> {
>   base_terrain                   DIRT
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   set_scale_by_size
> }
> elseif ALPINE_MAP
> create_terrain DIRT3
> {
>   base_terrain                   GRASS2
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   set_scale_by_size
> }
> else
> create_terrain GRASS3
> {
>   base_terrain                   GRASS
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   set_scale_by_size
> }
> endif
> ```

**Vitruvius:** Wrong:

```rms
// SECONDARY PATCH
```

Right:

```rms
/* SECONDARY PATCH */
```

`//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

---

### 110

> **They ask:** I ask for DEER for every player, and nobody gets any.
>
> > *[Map of 3,235 characters, whole in the lesson itself.]*

**Vitruvius:** `set_gaia_object_only` is missing. No player can own DEER, so `set_place_for_every_player` needs it beside it, or nothing is placed.

The piece mended:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 17
max_distance_to_players 20
}
```

Everything else may stay as it is. Generate the map and see.

---

### 111

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> /* Resources by map size
>
> create_object BERRY_TYPE {
>     number_of_groups 9320
>     number_of_objects 5
>     group_placement_radius 2
>     set_tight_grouping
>   set_loose_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>     temp_min_distance_group_placement 30
>   avoid_forest_zone 2
>   avoid_actor_area 101
>   min_distance_to_map_edge 4
> }
> // extra gold
> create_object GOLD {
>     number_of_groups           9320
>   if TINY_MAP      number_of_objects          4
>   elseif SMALL_MAP  number_of_objects          4
>   elseif MEDIUM_MAP  number_of_objects          5
>   elseif LARGE_MAP  number_of_objects          5
>   else        number_of_objects          5
>   endif
>     group_placement_radius 2
>     set_tight grouping
>     set_gaia_object_only
>     min_distance_to_players 30
>   set_circular_placement
>   min_distance_group_placement 4
>     temp_min_distance_group_placement 35
>   avoid_forest_zone 2
>   avoid_actor_area 102
>   avoid_actor_area 103
>   avoid_actor_area 104
>   min_distance_to_map_edge 4
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* Resources by map size */
```

**2.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object BERRY_TYPE {
    number_of_groups 9320
    number_of_objects 5
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
    temp_min_distance_group_placement 30
  avoid_forest_zone 2
  avoid_actor_area 101
  min_distance_to_map_edge 4
}
```

**3.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* extra gold */
```

**4.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object GOLD {
    number_of_groups           9320
  if TINY_MAP      number_of_objects          4
  elseif SMALL_MAP  number_of_objects          4
  elseif MEDIUM_MAP  number_of_objects          5
  elseif LARGE_MAP  number_of_objects          5
  else        number_of_objects          5
  endif
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
    min_distance_to_players 30
  set_circular_placement
  min_distance_group_placement 4
    temp_min_distance_group_placement 35
  avoid_forest_zone 2
  avoid_actor_area 102
  avoid_actor_area 103
  avoid_actor_area 104
  min_distance_to_map_edge 4
}
```

I found nothing else wrong in what you sent. I take for granted that `BERRY_TYPE` is defined in a part you did not send.

---

### 112

> **They ask:** Are my chances right?
>
> > *[Map of 4,529 characters, whole in the lesson itself.]*

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

Mended:

```rms
create_object WOLF {
  number_of_groups 1
  start_random
    percent_chance 75  number_of_objects 1
    percent_chance 25  number_of_objects 2
  end_random
  set_loose_grouping
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 2
  min_distance_to_players 40
  set_circular_placement
}
```

I have read it, not played it: generate it once and look. I take for granted that `FALCON` is defined in a part you did not send.

---

### 113

> **They ask:** Does this hold together?
>
> ```rms
> <OBJECTS_GENERATION>
> /* WATER SETUP */
>
> if INFINITE_RESOURCES
> else
>
> create_object FISH_A
> {
>   number_of_objects                   9999
>   set_gaia_object_only
>   max_distance_to_other_zones         3
>   temp_min_distance_group_placement  16
> }
>
> endif
>
> create_object DLC_ROCKBEACH
> {
>   number_of_objects 999
>      set_scaling_to_map_size
>      temp_min_distance_group_placement 50
>      set_gaia_object_only
>      min_distance_to_players 25
> terrain_to_place_on DLC_WATER5
> }
>
> /* ****************************************************** */
>
> <ELEVATION_GENERATION>
>
> /*
> if TINY_MAP
> elseif SMALL_MAP
> else
> */
>
> #const LAYER_L 60
>
> create_elevation 1
> {
> enable_balanced_elevation
> base_terrain LAYER_L
>
>   if TINY_MAP
>   number_of_clumps 5
>   number_of_tiles 500
>   elseif SMALL_MAP
>   number_of_clumps 7
>   number_of_tiles 720
>   elseif MEDIUM_MAP
>   number_of_clumps 10
>   number_of_tiles 1000
>   elseif LARGE_MAP
>   number_of_clumps 14
>   number_of_tiles 1400
>   elseif HUGE_MAP
>   number_of_clumps 16
>   number_of_tiles 1600
>   elseif GIGANTIC_MAP
>   number_of_clumps 20
>   number_of_tiles 2000
>   else
>   number_of_clumps 80
>   number_of_tiles 8000
>   endif
>
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 3 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 114

> **They ask:** Look at my numbers, please. Is one impossible?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain SHALLOWS
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain SHALLOWS
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain PLACEHOLDER_TERRAIN_E
>     land_percent 1000
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_E
>   {
>     base_terrain SHALLOWS
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_specific_terrain WATER_SHALLOW 1
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain SHALLOWS
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 2
>   }
> ```

**Vitruvius:** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

Put this in its place:

```rms
create_terrain WATER_SHALLOW
{
  base_terrain PLACEHOLDER_TERRAIN_E
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `PLACEHOLDER_TERRAIN_E` is defined in a part you did not send.

---

### 115

> **They ask:** Just show me the faulty line and its cure.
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
>   set_tight_grouping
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
> /* Birds: may be MACAW instead */
> create_object BIRD_TYPE
> {
>   number_of_objects rnd(5, 8)
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** Wrong:

```rms
number_of_objects rnd(5, 8)
```

Right:

```rms
number_of_objects rnd(5,8)
```

The game splits the script at every space, so `rnd(5, 8)` falls in two. Write it in one piece: `rnd(5,8)`.

---

### 116

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 30
>   max_distance_to_players 40
>   set_circular_placement
> }
> min_distance_group_placement 1
>
> create_object PALMTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 4
>   set_circular_placement
>   min_distance_group_placement 1
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `min_distance_group_placement 1` stands below the `}` of `create_object WOLF`, outside every block, and there it means nothing. It belongs inside.

```rms
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 30
  max_distance_to_players 40
  set_circular_placement
  min_distance_group_placement 1
}
```

**2.** In `create_object PALMTREE` the least distance, 6, is greater than the greatest, 4. The game finds no such place and lays nothing, without a word.

```rms
create_object PALMTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  set_circular_placement
  min_distance_group_placement 1
}
```

I found nothing else wrong in what you sent.

---

### 117

> **They ask:** What is wrong in this part of my map?
>
> > *[Map of 4,369 characters, whole in the lesson itself.]*

**Vitruvius:** Between `/*` and the first word a space is missing. Without it this is no remark to the game.

The piece mended:

```rms
/* 4 groups total */
```

Nothing else here troubles me. Try it in the game. I take for granted that `MARKET_STALL`, `GOODS` are defined in a part you did not send.

---

### 118

> **They ask:** Please find the mistake.
>
> ```rms
> <CLIFF_GENERATION>
>   if ENABLE_CLIFFS
>
>     if TINY_MAP
>       min_number_of_cliffs 4
>       max_number_of_cliffs 7
>     elseif SMALL_MAP
>       min_number_of_cliffs 6
>       max_number_of_cliffs 11
>     elseif MEDIUM_MAP
>       min_number_of_cliffs 8
>       max_number_of_cliffs 14
>     elseif LARGE_MAP
>       min_number_of_cliffs 12
>       max_number_of_cliffs 20
>     elseif HUGE_MAP
>       min_number_of_cliffs 14
>       max_number_of_cliffs 24
>     elseif GIGANTIC_MAP
>       min_number_of_cliffs 17
>       max_number_of_cliffs 29
>     elseif LUDIKRIS_MAP
>       min_number_of_cliffs 69
>       max_number_of_cliffs 115
>     endif
>
>     min_length_of_cliff 4
>     max_length_of_cliff 6
>     cliff_curliness 10
>     min_distance_cliffs 2
>   else
>     min_number_of_cliffs 0
>     max_number_of_cliffs 0
>   endif
>
> <TERRAIN_GENERATION>
>   if THEME_AMERICAN
>     color_correction CC_JUNGLE
>   elseif THEME_COLD
>     color_correction CC_WINTER
>   else if THEME_AFRICAN
>     color_correction CC_DESERT
>   elseif THEME_EASTERN
>     color_correction CC_DESERT
>   elseif THEME_TROPICAL
>     color_correction CC_JUNGLE
>   elseif THEME_MANGROVE
>     color_correction CC_JUNGLE
>   elseif THEME_AUTUMN
>     color_correction CC_AUTUMN
>   elseif THEME_AUTUMN_COLD
>     color_correction CC_WINTER
>   endif
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain SLOPE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 1
>     set_flat_terrain_only
>     height_limits 0 0
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain SLOPE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 1
>     set_flat_terrain_only
>     height_limits 0 2
>   }
>
>   create_terrain SLOPE_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     height_limits 1 14
>   }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Here it is as it should be:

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

I have read it, not played it: generate it once and look. I take for granted that `BASE_TERRAIN`, `SLOPE_TERRAIN` are defined in a part you did not send.

---

### 119

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR
> {
> if PIGCOOL
>    number_of_objects 3
> number_of_groups 1
>   elseif PIGNORMAL
>    number_of_objects 2
> number_of_groups 1
>   elseif PIGBAD
>    number_of_objects 1
> number_of_groups 1
> endif
> set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   if EL_DORADO
>   min_distance_to_players 4
>   max_distance_to_players 4
>   else
>   min_distance_to_players 12
>   max_distance_to_players 22
> endif
> }
>
> /* ****************************************************** */
>
> /*         BERRIES             */
>
> /* ****************************************************** */
>
> if DEATH_MATCH
> start random
>   percent_chance 100 #define APPLESROTTEN
> end_random
> else
> start_random
>   percent_chance 2 #define APPLESHUGE
>   percent_chance 4 #define APPLESBIG
>   percent_chance 10 #define APPLESCOOL
>   percent_chance 34 #define APPLESNORMAL
>   percent_chance 25 #define APPLESBAD
>   percent_chance 15 #define APPLESTERRIBLE
>   percent_chance 10 #define APPLESROTTEN
> endif
>
> /* NEAR FORAGE */
>
> create_object FORAGE
> {
> if APPLESHUGE
>   number_of_objects 10
>   number_of_groups 1
> elseif APPLESBIG
>   number_of_objects 6
>   number_of_groups 1
> elseif APPLESCOOL
>   number_of_objects 8
>   number_of_groups 1
> elseif APPLESNORMAL
>   number_of_objects 7
>   number_of_groups 1
> elseif APPLESBAD
>   number_of_objects 4
>   number_of_groups 1
> elseif APPLESTERRIBLE
>   number_of_objects 2
>   number_of_groups 1
> elseif APPLESROTTEN
>   number_of_objects 0
>   number_of_groups 0
> endif
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 18
>   min_distance_group_placement 6
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

```rms
start_random
  percent_chance 100 #define APPLESROTTEN
end_random
```

**2.** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

```rms
start_random
  percent_chance 2 #define APPLESHUGE
  percent_chance 4 #define APPLESBIG
  percent_chance 10 #define APPLESCOOL
  percent_chance 34 #define APPLESNORMAL
  percent_chance 25 #define APPLESBAD
  percent_chance 15 #define APPLESTERRIBLE
  percent_chance 10 #define APPLESROTTEN
end_random
```

The rest is in order.

---

### 120

> **They ask:** Is my random number written correctly?
>
> > *[Map of 4,485 characters, whole in the lesson itself.]*

**Vitruvius:** The game splits the script at every space, so `rnd(3, 6)` falls in two. Write it in one piece: `rnd(3,6)`.

Put this in its place:

```rms
create_object STONE {
  number_of_groups 1
  terrain_to_place_on DESERT
  number_of_objects rnd(3,6)
  group_variance 1
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 35
  set_circular_placement
  min_distance_group_placement 7
  set_scaling_to_map_size
}
```

The rest of the piece is sound. The game has the last word.

---

### 121

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 1000 number_of_clumps 512 set_scale_by_groups }
>
>   create_terrain SPAWN_PLACEHOLDER { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups spacing_to_other_terrain_types 4 }
>   create_terrain SPAWN_PLACEHOLDER { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups spacing_to_other_terrain_types 4 }
>   create_terrain SPAWN_PLACEHOLDER { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups spacing_to_other_terrain_types 4 }
>   create_terrain SPAWN_PLACEHOLDER { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups spacing_to_other_terrain_types 4 }
>   create_terrain SPAWN_PLACEHOLDER { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups spacing_to_other_terrain_types 4 }
>   create_terrain SPAWN_PLACEHOLDER { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups spacing_to_other_terrain_types 4 }
>   create_terrain SPAWN_PLACEHOLDER { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups spacing_to_other_terrain_types 4 }
>   create_terrain SPAWN_PLACEHOLDER { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups spacing_to_other_terrain_types 4 }
>   create_terrain SPAWN_PLACEHOLDER { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups spacing_to_other_terrain_types 4 }
>   create_terrain SPAWN_PLACEHOLDER { base_terrain SPAWN_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups spacing_to_other_terrain_types 4 }
> ```

**Vitruvius:** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

Here it is as it should be:

```rms
create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

Everything else may stay as it is. Generate the map and see. I take for granted that `SPAWN_TERRAIN` is defined in a part you did not send.

---

### 122

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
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
>   Base_Terrain       JUNGLE
>   number_of_clumps     7
>   number_of_tiles               4300
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 4`. Each command belongs to its section, and without the heading this one stands in the section above.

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

**2.** `Base_Terrain` has capitals, and this language tells large letters from small ones. Commands are written small: `base_terrain`.

```rms
create_elevation        7
{
  base_terrain       JUNGLE
  number_of_clumps     7
  number_of_tiles               4300
  set_scale_by_groups
}
```

The rest of the piece is sound. The game has the last word.

---

### 123

> **They ask:** Something in here is broken.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 4
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain BEACH_TERRAIN
>   {
>     base_terrain WATER_SHALLOW
>
>     if ANTARCTIC_TUNDRA
>       land_percent 1
>     else
>       land_percent 2
>     endif
>
>     number_of_clumps 32
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>     terrain_mask 1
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
>   create_terrain WATER_MEDIUM
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 4
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain WATER_DEEP
>   {
>     base_terrain WATER_MEDIUM
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 4
> }
> beach_terrain BEACH_TERRAIN
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain WATER_MEDIUM
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>     terrain_mask 1
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain WATER_MEDIUM
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>     terrain_mask 2
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_DEEP
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 4
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain WATER_DEEP
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>     terrain_mask 1
>   }
> ```

**Vitruvius:** `beach_terrain BEACH_TERRAIN` stands below the `}` of `create_terrain WATER_DEEP`, outside every block, and there it means nothing. It belongs inside.

Put this in its place:

```rms
create_terrain WATER_DEEP
{
  base_terrain WATER_MEDIUM
  land_percent 100
  number_of_clumps 512
  spacing_to_other_terrain_types 4
  beach_terrain BEACH_TERRAIN
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `BEACH_TERRAIN` is defined in a part you did not send.

---

### 124

> **They ask:** Find the bug in this.
>
> ```rms
> <OBJECTS_GENERATION>
> /* =================================================================================================== */
> /* fish */
>
> create_object SHORE_FISH_TYPE
> {
>   number_of_objects 9320
>   set_gaia_object_only
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 7
> }
>
> create_object FISH_TYPE
> {
>   number_of_objects 9320
>   set_gaia_object_only
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 12
> }
> create_object SECONDARY_FISH_TYPE
> {
>   number_of_objects 9320
>   set_gaia_object_only
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 8
> }
>
> /* birds */
> create_object BIRD_TYPE
> {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** This piece is sound: every one of the 4 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `SHORE_FISH_TYPE`, `FISH_TYPE`, `SECONDARY_FISH_TYPE`, `BIRD_TYPE` are defined in a part you did not send. Whether it plays well is another question, and that one the game must answer.

---

### 125

> **They ask:** check this please
>
> ```rms
>   /* Ooga Booga Booga */
>
> <TERRAIN_GENERATION>
>   if THEME_AMERICAN
>     color_correction CC_JUNGLE
>   elseif THEME_COLD
>     color_correction CC_WINTER
>   elseif THEME_AFRICAN
>     color_correction CC_DESERT
>   elseif THEME_EASTERN
>     color_correction CC_DESERT
>   elseif THEME_TROPICAL
>     color_correction CC_JUNGLE
>   elseif THEME_MANGROVE
>     color_correction CC_JUNGLE
>   elseif THEME_AUTUMN
>     color_correction CC_AUTUMN
>   elseif THEME_AUTUMN_COLD
>     color_correction CC_WINTER
>   endif
>
>   create_terrain FISH_CENTER
>   {
>   number_of_objects 5
>     base_terrain FISH_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 5
>   }
>
>   create_terrain FISH_CENTER
>   {
>     base_terrain FISH_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 5
>   }
> ```

**Vitruvius:** `number_of_objects 5` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

The piece mended:

```rms
create_terrain FISH_CENTER
{
  base_terrain FISH_TERRAIN
  land_percent 100
  number_of_clumps 512
  spacing_to_other_terrain_types 5
}
```

The rest is in order. I take for granted that `FISH_CENTER`, `FISH_TERRAIN` are defined in a part you did not send.

---

### 126

> **They ask:** Please find the mistake.
>
> ```rms
> <LAND_GENERATION>
> if OTHERSMALL_4
> create_land
> {
>    if WATER_MAP
>       if GRASS_TILE
>          terrain_type GRASS
>       elseif TROPICAL_TILE
>          terrain_type GRASS3
>       elseif SNOW_TILE
>          terrain_type GRASS_SNOW
>       elseif DESERT_TILE
>          terrain_type DIRT
>       endif
>    elseif FOREST_MAP
>       if GRASS_TILE
>          terrain_type GRASS
>       elseif TROPICAL_TILE
>          terrain_type GRASS3
>       elseif SNOW_TILE
>          terrain_type GRASS_SNOW
>       elseif DESERT_TILE
>          terrain_type DIRT
>       endif
>    elseif LAND_MAP
>       if SNOW_TILE
>          if FROZEN_LAKES
>             terrain_type ICE
>          else
>             terrain_type WATER
>          endif
>       else
>       terrain_type WATER
>       endif
>    endif
>
>    if SMALL_OTHER_LAND_SIZE
>       land_percent  7
>    elseif MEDIUM_OTHER_LAND_SIZE
>       land_percent  8
>    elseif LARGE_OTHER_LAND_SIZE
>       land_percent  5
>    elseif XLARGE_OTHER_LAND_SIZE
>       land_percent  6
>    endif
>
>    if BORDER1
>       border_fuzziness                 4
>    elseif BORDER2
>       border_fuzziness                 7
>    elseif BORDER3
>       border_fuzziness                 10
>    elseif BORDER4
>       border_fuzziness                 13
>    endif
>
>    if CLUMPING1
>       clumping_factor                  3
>    elseif CLUMPING2
>       clumping_factor                  6
>    elseif CLUMPING3
>       clumping_factor                  9
>    elseif CLUMPING4
>       clumping_factor                  12
>    endif
> }
> endif
>
> if OTHERSMALL_5
> create_land
> {
>    if WATER_MAP
>       if GRASS_TILE
>          terrain_type GRASS
>       elseif TROPICAL_TILE
>          terrain_type GRASS3
>       elseif SNOW_TILE
>          terrain_type GRASS_SNOW
>       elseif DESERT_TILE
>          terrain_ytpe DIRT
>       endif
>    elseif FOREST_MAP
>       if GRASS_TILE
>          terrain_type GRASS
>       elseif TROPICAL_TILE
>          terrain_type GRASS3
>       elseif SNOW_TILE
>          terrain_type GRASS_SNOW
>       elseif DESERT_TILE
>          terrain_type DIRT
>       endif
>    elseif LAND_MAP
>       if SNOW_TILE
>          if FROZEN_LAKES
>             terrain_type ICE
>          else
>             terrain_type WATER
>          endif
>       else
>       terrain_type WATER
>       endif
>    endif
>
>    if SMALL_OTHER_LAND_SIZE
>       land_percent  8
>    elseif MEDIUM_OTHER_LAND_SIZE
>       land_percent  7
>    elseif LARGE_OTHER_LAND_SIZE
>       land_percent  6
>    elseif XLARGE_OTHER_LAND_SIZE
>       land_percent  5
>    endif
>
>    if BORDER1
>       border_fuzziness                 4
>    elseif BORDER2
>       border_fuzziness                 7
>    elseif BORDER3
>       border_fuzziness                 10
>    elseif BORDER4
>       border_fuzziness                 13
>    endif
>
>    if CLUMPING1
>       clumping_factor                  3
>    elseif CLUMPING2
>       clumping_factor                  6
>    elseif CLUMPING3
>       clumping_factor                  9
>    elseif CLUMPING4
>       clumping_factor                  12
>    endif
> }
> endif
> ```

**Vitruvius:** In `create_land` the word `terrain_ytpe` is misspelt. It should be `terrain_type`. There is no error message for this, so the line simply does nothing.

Here it is as it should be:

```rms
create_land
{
   if WATER_MAP
      if GRASS_TILE
         terrain_type GRASS
      elseif TROPICAL_TILE
         terrain_type GRASS3
      elseif SNOW_TILE
         terrain_type GRASS_SNOW
      elseif DESERT_TILE
         terrain_type DIRT
      endif
   elseif FOREST_MAP
      if GRASS_TILE
         terrain_type GRASS
      elseif TROPICAL_TILE
         terrain_type GRASS3
      elseif SNOW_TILE
         terrain_type GRASS_SNOW
      elseif DESERT_TILE
         terrain_type DIRT
      endif
   elseif LAND_MAP
      if SNOW_TILE
         if FROZEN_LAKES
            terrain_type ICE
         else
            terrain_type WATER
         endif
      else
      terrain_type WATER
      endif
   endif

   if SMALL_OTHER_LAND_SIZE
      land_percent  8
   elseif MEDIUM_OTHER_LAND_SIZE
      land_percent  7
   elseif LARGE_OTHER_LAND_SIZE
      land_percent  6
   elseif XLARGE_OTHER_LAND_SIZE
      land_percent  5
   endif

   if BORDER1
      border_fuzziness                 4
   elseif BORDER2
      border_fuzziness                 7
   elseif BORDER3
      border_fuzziness                 10
   elseif BORDER4
      border_fuzziness                 13
   endif

   if CLUMPING1
      clumping_factor                  3
   elseif CLUMPING2
      clumping_factor                  6
   elseif CLUMPING3
      clumping_factor                  9
   elseif CLUMPING4
      clumping_factor                  12
   endif
}
```

The rest is in order.

---

### 127

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   0  36  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   0  37  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   0  38  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   0  39  clumping_factor 40 }
>
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   0  61  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   0  62  clumping_factor 40 }
> }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   0  63  clumping_factor 40 }
> create_land {  Terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   0  64  clumping_factor 40 }
>
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  lan_position   100  36  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   100  37  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   100  38  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   100  39  clumping_factor 40 }
>
> create_land {  terrain_type MED_WATR  base_size 3  number_of_tiles 1  land_position   100  61  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   100  62  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   100  63  clumping_factor 40 }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** After `create_land` stands a second `}` that closes nothing. Take it out.

```rms
create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   0  62  clumping_factor 40 }
```

**2.** `Terrain_type` has capitals, and this language tells large letters from small ones. Commands are written small: `terrain_type`.

```rms
create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   0  64  clumping_factor 40 }
```

**3.** `lan_position` is no command; the name is `land_position`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   100  36  clumping_factor 40 }
```

**4.** There is no `MED_WATR`. The name is `MED_WATER`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 1  land_position   100  61  clumping_factor 40 }
```

I found nothing else wrong in what you sent.

---

### 128

> **They ask:** Can you mend this?
>
> > *[Map of 4,637 characters, whole in the lesson itself.]*

**Vitruvius:** The `endif` that belongs to `if WHOLEFTTHEFRIDGEOPEN` is gone. Each `if` needs one, however many `elseif` stand between.

The piece mended:

```rms
if WHOLEFTTHEFRIDGEOPEN
create_terrain SNOW
else
create_terrain GRASS
endif
```

The rest is in order.

---

### 129

> **They ask:** Just show me the faulty line and its cure.
>
> > *[Map of 3,356 characters, whole in the lesson itself.]*

**Vitruvius:** Wrong:

```rms
// Terrain cost scale of 1-20 - lower values are more favorable - 0 = impassable
```

Right:

```rms
/* Terrain cost scale of 1-20 - lower values are more favorable - 0 = impassable  */
```

That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

---

### 130

> **They ask:** I deleted something by accident, and I do not know what.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_BLEND_C
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 12
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain CONNECTION_TERRAIN
>   {
>     base_terrain WATER_A
>     land_percent 4
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SNOW_LIGHT
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 64
>     number_of_clumps 6
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SNOW_LIGHT
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 256
>     number_of_clumps 6
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SNOW_LIGHT
>   {
>     base_terrain BASE_FOREST
>     number_of_tiles 64
>     number_of_clumps 12
>     set_scale_by_groups
>     terrain_mask 1
> ```

**Vitruvius:** The block of `create_terrain SNOW_LIGHT` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

The piece mended:

```rms
create_terrain SNOW_LIGHT
{
  base_terrain BASE_FOREST
  number_of_tiles 64
  number_of_clumps 12
  set_scale_by_groups
  terrain_mask 1
}
```

The rest is in order. I take for granted that `BASE_BLEND_C`, `BASE_TERRAIN`, `CONNECTION_TERRAIN`, `WATER_A`, `BASE_FOREST` are defined in a part you did not send.

---

### 131

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR {
>   number_of_groups 2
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
>     percent_chance 80  number_of_objects 4
>     percent_chance 50  number_of_objects 3
>   end_random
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
>   min_distance_to_players 40
>   max_distance_to_players 35
>   set_circular_placement
>   temp_min_distance_group_placement 15
>   avoid_forest_zone 2
>   min_distance_group_placement 1
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `set_gaia_object_only` is missing. No player can own BOAR, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  min_distance_to_players 14
  max_distance_to_players 18
  set_circular_placement
  min_distance_group_placement 2
  temp_min_distance_group_placement 6
}
```

**2.** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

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

**3.** `DLC_TIGER` must lie at least 40 tiles from the players and at most 35. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object DLC_TIGER {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 35
  max_distance_to_players 40
  set_circular_placement
  temp_min_distance_group_placement 15
  avoid_forest_zone 2
  min_distance_group_placement 1
}
```

I found nothing else wrong in what you sent.

---

### 132

> **They ask:** Can you mend this?
>
> ```rms
> <PLAYER_SETUP>
> /* ****************************************************** */
>
> start_random
>   percent_chance 100 #define SY_SAHARA
>
> /* ****************************************************** */
>
>   if SY_SAHARA
>
> /* ****************************************************** */
>
> #const GROUND 6 /* dirt1 */
> #const WOODS 13 /* palm */
> #const MIDTERR 14 /* desert */
> #const PATCH 9 /* more grass less dirt */
>
> ai_info_map_type ARABIA 0 0 0
>
> <LAND_GENERATION>
> base_terrain GROUND
> create_player_lands
> {
>   terrain_type GROUND
>   left_border 1
>   right_border 1
>   top_border 1
>   bottom_border 1
>   land_percent 25
>   base_size 9
>   other_zone_avoidance_distance 35
> }
> create_land /* middle */
> {
>   terrain_type MIDTERR
>   land_percent 50
>   left_border 20
>   right_border 20
>   top_border 20
>   bottom_border 20
>   zone 1
> }
> <ELEVATION_GENERATION>
> create_elevation 1
> {
>   base_terrain MIDTERR
>   number_of_tiles 625
>   number_of_clumps 24
>   set_scale_by_groups
> }
> create_elevation 3
> {
>   base_terrain MIDTERR
>   number_of_tiles 625
>   number_of_clumps 24
>   set_scale_by_groups
> }
> create_elevation 5
> {
>   base_terrain MIDTERR
>   number_of_tiles 625
>   number_of_clumps 24
>   set_scale_by_groups
> }
>
> <TERRAIN_GENERATION>
> create_terrain WOODS
> {
>   set_flat_terrain_only
>   base_terrain MIDTERR
>   land_percent 1
>   number_of_clumps 6
>   set_scale_by_groups
> }
> create_terrain WOODS
> {
>   base_terrain GROUND
>   land_percent 12
>   number_of_clumps 12
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> create_terrain PATCH
> {
>   base_terrain GROUND
>   land_percent 8
>   number_of_clumps 16
>   set_scale_by_size
> }
> create_terrain GROUND
> {
>   base_terrain MIDTERR
>   land_percent 8
>   number_of_clumps 24
>   set_scale_by_groups
> }
>
> endif
> ```

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

Put this in its place:

```rms
start_random
  percent_chance 100 #define SY_SAHARA
end_random
```

Everything else may stay as it is. Generate the map and see.

---

### 133

> **They ask:** Please check this before I share the map.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS3 { base_terrain GRASS land_percent 2 clumping_factor 100 set_avoid_player_start_areas 25 spacing_to_other_terrain_types 8 }
> create_terrain DIRT3 { base_terrain GRASS3 land_percent 100 number_of_clumps 9320 }
>
> create_terrain GRASS3 { base_terrain GRASS land_percent 2 clumping_factor 100 set_avoid_player_start_areas 25 spacing_to_other_terrain_types 8 }
> create_terrain DIRT3 { base_terrain GRASS3 land_percent 100 number_of_clumps 9320 }
>
> create_terrain GRASS3 { base_terrain GRASS land_percent 2 clumping_factor 100 set_avoid_player_start_areas 25 spacing_to_other_terrain_types 8 }
> create_terrain DIRT3 { base_terrain GRASS3 land_percent 100 number_of_clumps 9320 }
>
> create_terrain GRASS3 { base_terrain GRASS land_percent 2 clumping_factor 100 set_avoid_player_start_areas 25 spacing_to_other_terrain_types 8 }
> create_terrain DIRT3 { base_terrain GRASS3 land_percent 100 number_of_clumps 9320 }
>
> create_terrain GRASS3 { base_terrain GRASS land_percent 2 clumping_factor 100 set_avoid_player_start_areas 25 spacing_to_other_terrain_types 8 }
> create_terrain DIRT3 { base_terrain GRASS3 land_percent 100 number_of_clumps 9320 }
>
> create_terrain GRASS3 { base_terrain GRASS land_percent 2 clumping_factor 100 set_avoid_player_start_areas 25 spacing_to_other_terrain_types 8 }
> create_terrain DIRT3 { base_terrain GRASS3 land_percent 100 number_of_clumps 9320 }
>
> create_terrain GRASS3 { base_terrain GRASS land_percent 2 clumping_factor 100 set_avoid_player_start_areas 25 spacing_to_other_terrain_types 8 }
> create_terrain DIRT3 { base_terrain GRASS3 land_percent 100 number_of_clumps 9320 }
>
> create_terrain LEAVES {
>   base_terrain DIRT3
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
>   spacing_to_other_terrain_types 1
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 15 blocks is closed, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

[Next page](wounds_v1_05.md)
