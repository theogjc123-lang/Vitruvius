# Bug and cure: real maps, broken and mended, page 30 of 35

### 853

> **They ask:** Is anything wrong here?
>
> ```rms
> <OBJECTS_GENERATION>
> /* near forage */
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 13
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 3
>   actor_area 11
>   actor_area_radius 11
> }
>
> /* near gold */
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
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
>   min_distance_to_players 18
>   max_distance_to_players 22
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   avoid_actor_area 2001
>   actor_area 2002
>   actor_area_radius 10
> }
>
> /* far gold */
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 50
>       min_distance_to_players 23
>       max_distance_to_players 28
>     percent_chance 50
>       min_distance_to_players 27
>       max_distance_to_players 32
>   end_random
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   ignore_terrain_restrictions
>   avoid_actor_area 2001
>   avoid_actor_area 2002
>   actor_area 2003
>   actor_area_radius 10
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 4 blocks is closed and the lots are closed and make a full hundred, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 854

> **They ask:** Can you mend this?
>
> ```rms
> <TERRAIN_GENERATION>
> if WINTER
> create_terrain    SNOW_FOREST
> {
>   base_terrain    SNOW
>   land_percent    17
>   number_of_clumps  40
>   clumping_factor  40
>   set_avoid_player_start_areas
>   set_scale_by_groups
>   spacing_to_other_terrain_types  1
> }
>
> if SPRING
> create_terrain    GRASS_SNOW
> {
>   base_terrain    GRASS2
>   land_percent    3
>   number_of_clumps  120
>   set_scale_by_groups
> }
> endif
>
> if AUTUMN
> create_terrain    LEAVES
> {
>   base_terrain    GRASS2
>   land_percent    10
>   number_of_clumps  90
>   set_scale_by_groups
> }
> endif
>
> if SPRING
> create_terrain    WATER
> {
>   base_terrain    ICE
>   land_percent    25
>   spacing_to_other_terrain_types  3
> }
> elseif SUMMER
> create_terrain    SHALLOW
> {
>   base_terrain    WATER
>   land_percent    100
>   number_of_clumps  10
> }
> else
> create_terrain    MED_WATER
> {
>   base_terrain    WATER
>   land_percent    25
>   spacing_to_other_terrain_types  3
> }
> endif
> ```

**Vitruvius:** `if WINTER` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

So it should stand:

```rms
if WINTER
create_terrain    SNOW_FOREST
{
  base_terrain    SNOW
  land_percent    17
  number_of_clumps  40
  clumping_factor  40
  set_avoid_player_start_areas
  set_scale_by_groups
  spacing_to_other_terrain_types  1
}
endif
```

I have read it, not played it: generate it once and look.

---

### 855

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WET_GRAVEL { base_terrain PLACEHOLDER_2 land_percent 100 number_of_clumps 9320 }
>
> /* player lands */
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
>   number_of_clumps 9320
>   terrain_mask 1
>   height_limits 7 16
> }
> ```

**Vitruvius:** Wrong:

```rms
// plains
```

Right:

```rms
/* plains */
```

`//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

---

### 856

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST_EDGE land_percent 100 number_f_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST_VARIATION land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST land_percent 1000 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST_EDGE land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST_VARIATION land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps set_scale_by_groups terrain_mask 1 }
>   create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST_EDGE land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST_VARIATION land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `number_f_clumps` is no command; the name is `number_of_clumps`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST_EDGE land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
```

**2.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
```

**3.** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 512 is my choice and not my knowledge.

```rms
create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
```

I have read it, not played it: generate it once and look. I take for granted that `SPAWN_TERRAIN`, `SPAWN_FOREST_EDGE`, `SPAWN_FOREST_VARIATION`, `SPAWN_FOREST` are defined in a part you did not send.

---

### 857

> **They ask:** How large will this get? I am confused by my own script.
>
> ```rms
> <LAND_GENERATION>
>   base_terrain BASE_EDGE
>   enable_waves 0
>
>   create_land
>   {
>     terrain_type MIDDLE_TERRAIN
>     land_percent 100
>   number_of_tiles 200
>     base_size 1
>     top_border 38
>     bottom_border 38
>     left_border 38
>     right_border 38
>     land_position 50 50
>     land_id 420
>   }
>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 128
>     base_size 4
>     clumping_factor 15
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

**Vitruvius:** You give the size of `create_land` twice, once in percent and once in tiles. Only one of them may stand there.

So it should stand:

```rms
create_land
{
  terrain_type MIDDLE_TERRAIN
  land_percent 100
  base_size 1
  top_border 38
  bottom_border 38
  left_border 38
  right_border 38
  land_position 50 50
  land_id 420
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `BASE_EDGE`, `MIDDLE_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 858

> **They ask:** My comments seem to do things. Can that be?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS3
> {
>   base_terrain                   SNOW
>   land_percent                   2
>   number_of_clumps               10
> terrain_mask 2
> }
>
> create_terrain SNOW
> {
>   base_terrain                   DESERT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain SNOW
> {
>   base_terrain                   GRASS3
>   land_percent                   4
>   number_of_clumps               40
> terrain_mask 1
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain                   GRASS3
>   land_percent                   1
>   number_of_clumps               40
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_FORESTSNOWAUTUMN
> {
>   base_terrain                   GRASS
>   land_percent                   1
>   number_of_clumps               14
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
>
> #define WMASK_NOSEASONS
> #include_drs F_WaterMasking.inc
>
> /*no cc */
>
> create_terrain LEAVES
> {
>   base_terrain                   GRASS
>   land_percent                   1
>   number_of_clumps               16
> terrain_mask 1
> }
>
> create_terrain SNOW
> {
>   base_terrain                   DIRT2
>   land_percent                   100
>   number_of_clumps               1000
> }
> ```

**Vitruvius:** Between `/*` and the first word a space is missing. Without it this is no remark to the game.

So it should stand:

```rms
/* no cc */
```

I found nothing else wrong in what you sent. I take for granted that `DLC_FORESTSNOWAUTUMN` is defined in a part you did not send.

---

### 859

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   DIRT2
>   spacing_to_other_terrain_types 0
>   land_percent                   100
> }
> number_of_clumps               100
>
> create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   DIRT2
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_JUNGLEGARSS
> {
>   base_terrain                   DIRT3
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   DIRT3
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `number_of_clumps               100` stands below the `}` of `create_terrain DLC_JUNGLEGRASS`, outside every block, and there it means nothing. It belongs inside.

```rms
create_terrain DLC_JUNGLEGRASS
{
  base_terrain                   DIRT2
  spacing_to_other_terrain_types 0
  land_percent                   100
  number_of_clumps               100
}
```

**2.** `DLC_JUNGLEGARSS` is a slip for `DLC_JUNGLEGRASS`. Names must be right to the last letter, and the game gives no warning.

```rms
create_terrain DLC_JUNGLEGRASS
{
  base_terrain                   DIRT3
  spacing_to_other_terrain_types 0
  land_percent                   100
  number_of_clumps               100
}
```

**3.** After `create_terrain DLC_JUNGLEGRASS` stands a second `}` that closes nothing. Take it out.

```rms
create_terrain DLC_JUNGLEGRASS
{
  base_terrain                   DIRT3
  spacing_to_other_terrain_types 0
  land_percent                   100
  number_of_clumps               100
}
```

The rest of the piece is sound. The game has the last word.

---

### 860

> **They ask:** Can you mend this?
>
> ```rms
> <OBJECTS_GENERATION>
> if TROPICAL_MAP
> create_object JAGUAR
> {
>   number_of_groups          4
>   set_loose_grouping
>   start_random
>   percent_chance 65
>   number_of_objects 1
>   percent_chance 25
>   number_of_objects 2
>   end_random
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players    40
>   max_distance_to_players    120
> }
> else
> create_object WOLF
> {
>   number_of_groups          4
>   set_loose_grouping
>   start_random
>   percent_chance 75
>   number_of_objects 1
>   percent_chance 25
>   number_of_objects 2
>   end_random
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players    40
>   max_distance_to_players    120
> }
> endif
>
> if TROPICAL_MAP
> create_object TURKEY
> {
>    number_of_objects 4
>    number_of_groups   4
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    19
>    }
> else
> create_object SHEEP
> {
>    number_of_objects 4
>    number_of_groups   4
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    19
>    }
> endif
>
> if ASIAN_MAP
> create_object BAMBOO_TREE
> {
>   number_of_objects          30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> elseif ALPINE_MAP
> create_object PINETREE
> {
>   number_of_objects          30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> else
> create_object OAKTREE
> {
>   number_of_objects          30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> endif
>
> create_object SKELETON
> {
>   number_of_objects               20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players          8
>   place_on_specific_land_id        4
> }
>
> create_object FISH
> {
>   number_of_objects                   25
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> ```

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

Put this in its place:

```rms
create_object JAGUAR
{
  number_of_groups          4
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

Nothing else here troubles me. Try it in the game.

---

### 861

> **They ask:** The first part works and the rest does not. Where is the break?
>
> ```rms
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
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_EDGE
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 3
>   }
>
>   create_terrain BASE_PLACEHOLDER
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain BASE_EDGE
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_PLACEHOLDER
>     land_percent 100
>     number_of_clumps 512
>   }
>
>   create_terrain BASE_PLACEHOLDER
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 3
>   }
>
>   create_terrain SNOW
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 64
>     number_of_clumps 14
>     set_scale_by_groups
>   }
>
>   create_terrain SNOW_STRONG
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 64
>     number_of_clumps 64
>     set_scale_by_groups
>     terrain_mask 1
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain BASE_PLACEHOLDER
>     land_percent 100
>     number_of_clumps 512
>   }
>
>   create_terrain BASE_PLACEHOLDER
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 4
>   }
> ```

**Vitruvius:** A `}` has been lost at the end of `create_terrain SNOW_STRONG`. Every `{` needs its partner, and here the next command begins while the block is still open.

Here it is as it should be:

```rms
create_terrain SNOW_STRONG
{
  base_terrain BASE_TERRAIN
  number_of_tiles 64
  number_of_clumps 64
  set_scale_by_groups
  terrain_mask 1
}
```

I found nothing else wrong in what you sent. I take for granted that `BASE_TERRAIN`, `BASE_EDGE`, `BASE_PLACEHOLDER` are defined in a part you did not send.

---

### 862

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>   terrain_to_place_on GRASS
>     base_terrain CORNER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain CORNER_EDGE
>   {
>     base_terrain CORNER_TERRAIN
>     number_of_tiles (MAPSCALE_SIDE * 256)
>     number_of_clumps (MAPSCALE_SIDE * 128)
>     terrain_mask 2
>   }
>
>   create_terrain CORNER_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     Land_Percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain CORNER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>
>   create_terrain CORNER_EDGE
>   {
>     base_terrain CORNER_TERRAIN
>     number_of_tiles (MAPSCALE_SIDE * 64)
>     number_of_clumps (MAPSCALE_SIDE * 32)
>     terrain_mask 2
>   }
>
>   create_terrain CORNER_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain CORNER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain CORNER_EDGE
>   {
>     base_terrain CORNER_TERRAIN
>     number_of_tiles (MAPSCALE_SIDE * 32)
>     number_of_clumps (MAPSCALE_SIDE * 16)
> }
> terrain_mask 2
>
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** In `create_terrain PLACEHOLDER_TERRAIN_A` stands `terrain_to_place_on GRASS`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain CORNER_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

**2.** `Land_Percent` has capitals, and this language tells large letters from small ones. Commands are written small: `land_percent`.

```rms
create_terrain CORNER_TERRAIN
{
  base_terrain PLACEHOLDER_TERRAIN_A
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

**3.** The block of `create_terrain PLACEHOLDER_TERRAIN_A` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain CORNER_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 1
}
```

**4.** The block of `create_terrain CORNER_EDGE` is closed one line too early, and `terrain_mask 2` is left outside. A setting counts only between the braces.

```rms
create_terrain CORNER_EDGE
{
  base_terrain CORNER_TERRAIN
  number_of_tiles (MAPSCALE_SIDE * 32)
  number_of_clumps (MAPSCALE_SIDE * 16)
  terrain_mask 2
}
```

I found nothing else wrong in what you sent. I take for granted that `CORNER_TERRAIN`, `CORNER_EDGE` are defined in a part you did not send.

---

### 863

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <OBJECTS_GENERATION>
> /* boar */
> create_object JAVELINA {
>   number_of_groups 1
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 1
>   min_distance_to_players 10
>   set_circular_placement
>   find_closest
> }
>
> /* far gold */
> create_object GOLD {
>   if TINY_MAP
>     number_of_groups 2
>     set_place_for_every_player
>     avoid_actor_area 1028
>     temp_min_distance_group_placement 22
>   else
>     number_of_groups 9320
>     min_distance_to_players 25
>     temp_min_distance_group_placement 18
>   endif
>   set_circular_placement
>   number_of_objects 3
>   group_placement_radius 2
>   set_tight grouping
>   set_gaia_object_only
>   avoid_actor_area 1028
>   min_distance_group_placement 4
>   max_distance_to_other_zones 2
>   avoid_forest_zone 2
> }
> ```

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

Put this in its place:

```rms
create_object GOLD {
  if TINY_MAP
    number_of_groups 2
    set_place_for_every_player
    avoid_actor_area 1028
    temp_min_distance_group_placement 22
  else
    number_of_groups 9320
    min_distance_to_players 25
    temp_min_distance_group_placement 18
  endif
  set_circular_placement
  number_of_objects 3
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  avoid_actor_area 1028
  min_distance_group_placement 4
  max_distance_to_other_zones 2
  avoid_forest_zone 2
}
```

The rest is in order.

---

### 864

> **They ask:** Is anything wrong here?
>
> ```rms
> <TERRAIN_GENERATION>
>   color_correction COLOUR_MOOD
>
>   create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 100 number_of_clumps 512 }
>   create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 100 number_of_clumps 512 }
>   create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 100 number_of_clumps 512 }
>   create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 100 number_of_clumps 512 }
>   create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 100 number_of_clumps 512 }
>   create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 100 number_of_clumps 512 }
>   create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 100 number_of_clumps 512 }
> ```

**Vitruvius:** This piece is sound: every one of the 7 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `RESTRICTIVE_TERRAIN`, `PLACEHOLDER_GROUND` are defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 865

> **They ask:** check this please
>
> ```rms
> <OBJECTS_GENERATION>
> /* Stuff to hunt. */
>
> create_object WOLF
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players    18
>   max_distance_to_players    40
> }
>
> /* Bad guys.  Leave them off if you want a rushing map. */
>
> /* RESOURCES BY MAP */
>
> if LARGE_MAP
> create_object DEER
> {
>   number_of_groups           1
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       120
>   max_distance_to_players       40
>   min_distance_group_placement  7
> }
> endif
> ```

**Vitruvius:** `DEER` must lie at least 120 tiles from the players and at most 40. No tile does both, so none is placed. The two numbers have changed places.

Mended:

```rms
create_object DEER
{
  number_of_groups           1
  number_of_objects          5
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  max_distance_to_players       120
  min_distance_group_placement  7
}
```

Everything else may stay as it is. Generate the map and see.

---

### 866

> **They ask:** The game acts as if the script ended in the middle.
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   31  98  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   32  99  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   34  99  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   35  99  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   37  99  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 5  land_position   39  99  }
> create_land {  terrain_type MED_WATER  base_size 1  number_of_tiles 5  land_position   40  100  }
> create_land {  terrain_type MED_WATER  base_size 1  number_of_tiles 5  land_position   42  100  }
>
> /* MED_WATER smoother
>
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   44  100  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   56  100  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   44  0  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   56  0  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   0  44  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   0  56  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   100  44  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   100  56  }
>
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   46  100  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   54  100  }
> ```

**Vitruvius:** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

Here it is as it should be:

```rms
/* MED_WATER smoother */
```

The rest of the piece is sound. The game has the last word.

---

### 867

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR
> {
> number_of_objects 1
> set_place_for_every_player
> min_distance_to_players 14
> max_distance_to_players 17
> }
>
> create_object RELIC
> {
> number_of_objects 5
> min_distance_to_players 25
> min_distance_group_placement 5
> temp_min_distance_group_placement 20
> }
>
> create_object SHORE_FISH
> {
> number_of_objects
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 4
> min_distance_group_placement 3
> }
>
> create_object SALMON
> {
> number_of_objects 20
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 5
> min_distance_group_placement 3
> terrain_to_place_on MED_WATER
> }
>
> create_object FORAGE
> {
> number_of_objects 5
> number_of_groups 1
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 12
> max_distance_to_players 10
> min_distance_group_placement 6
> max_distance_to_other_zones 4
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** For things that belong to nobody, such as BOAR, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

```rms
create_object BOAR
{
number_of_objects 1
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 17
}
```

**2.** `number_of_objects` stands there without its number. It needs one. Which you had, I cannot see; I wrote 30, so change it if you meant another.

```rms
create_object SHORE_FISH
{
number_of_objects 30
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 4
min_distance_group_placement 3
}
```

**3.** `FORAGE` must lie at least 12 tiles from the players and at most 10. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object FORAGE
{
number_of_objects 5
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 6
max_distance_to_other_zones 4
}
```

The rest is in order.

---

### 868

> **They ask:** There is no MRGAJAH on my map at all.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_MANGROVEFOREST
> {
> base_terrain DLC_MANGROVESHALLOW
> number_of_clumps               5
> spacing_to_other_terrain_types 2
> land_percent 5
> set_scale_by_groups
> }
>
> create_terrain DLC_WATER5
> {
> base_terrain DLC_MANGROVESHALLOW
> number_of_clumps               5
> spacing_to_other_terrain_types 2
> land_percent 5
> set_scale_by_groups
> }
>
> create_terrain DLC_DESERTGRAVEL
> {
> base_terrain DLC_DRYGRASS
> number_of_clumps               1000
> land_percent 100
> terrain_mask 1
> }
>
> create_terrain DLC_DESERTGRAVEL
> {
> base_terrain DLC_DRYGRASS
> number_of_clumps               1000
> land_percent 100
> terrain_mask 1
> }
>
> create_terrain DLC_DESERTGRAVEL
> {
> base_terrain DLC_DRYGRASS
> number_of_clumps               1000
> land_percent 100
> terrain_mask 1
> }
>
> create_terrain DLC_DESERTGRAVEL
> {
> base_terrain DLC_DRYGRASS
> number_of_clumps               1000
> land_percent 100
> terrain_mask 1
> }
>
> <OBJECTS_GENERATION>
>
> /* starting heroes */
>
> /*
>
> defining heroes
>
> */
>
> #const MRNEVSKI 197
> #const MRBOYAR 878
> #const MRFRANCISCO 425
> #const MRGONZALO 427
> #const MSYODIT 1066
> #const MRYEKUNO 1064
> #const MRGAJAH 1157
> #const MRJAYAVIRA 1164
>
> #const GUARD_AMAZONWARRIOR 825
> #const GUARD_AMAZONARCHER 850
>
> create_object MRGAJAH
> {
>    number_of_objects 1
>    set_place_for_every_player
>    min_distance_to_players 3
>    max_distance_to_players 0
> }
>
> if REGICIDE
>
> create_object KING
> {
>    number_of_objects 1
>    set_place_for_every_player
>    min_distance_to_players 0
>    max_distance_to_players 3
> }
>
> endif
>
> if TINY_MAP
>   if 1_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   elseif 2_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   elseif 3_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   elseif 4_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   else
>     #define MAJAPAHIT_CL_DISTANCE
>   endif
> elseif SMALL_MAP
>   if 1_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   elseif 2_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   elseif 3_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   elseif 4_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   else
>     #define MAJAPAHIT_CL_DISTANCE
>   endif
> elseif MEDIUM_MAP
>   if 1_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   elseif 2_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   elseif 3_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   elseif 4_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   else
>     #define MAJAPAHIT_CL_DISTANCE
>   endif
> else
>   #define MAJAPAHIT_ST_DISTANCE
> endif
> ```

**Vitruvius:** `MRGAJAH` must lie at least 3 tiles from the players and at most 0. No tile does both, so none is placed. The two numbers have changed places.

Put this in its place:

```rms
create_object MRGAJAH
{
   number_of_objects 1
   set_place_for_every_player
   min_distance_to_players 0
   max_distance_to_players 3
}
```

Nothing else here troubles me. Try it in the game.

---

### 869

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <LAND_GENERATION>
> start random
> percent_chance 50
> #define TOPBOTTOM
> percent_chance 50
> #define LEFTRIGHT
> end_random
>
> if TOPBOTTOM
>
> create_land
> {
> terrain_type WATER
> land_percent 100
> top_border 85
> left_border 40
> right_border 40
> border_fuzziness 15
> clumping_factor 20
> }
>
> create_land
> {
> terrain_type WATER
> land_percent 100
> bottom_border 85
> left_border 40
> right_border 40
> border_fuzziness 15
> clumping_factor 20
> }
>
> elseif LEFTRIGHT
>
> create_land
> {
> terrain_type WATER
> land_percent 100
> left_border 85
> top_border 40
> bottom_border 40
> border_fuzziness 15
> clumping_factor 20
> }
>
> create_land
> {
> terrain_type WATER
> land_percent 100
> right_border 85
> top_border 40
> bottom_border 40
> border_fuzziness 15
> clumping_factor 20
> }
>
> endif
>
> create_player_lands
> {
> terrain_type GRASS
> land_percent 100
> base_size 9
> top_border 11
> bottom_border 11
> left_border 11
> right_border 11
> clumping_factor 15
> set_zone_by_team
> }
>
> <TERRAIN_GENERATION>
>
> create_terrain FOREST
> {
> base_terrain LEAVES
> land_percent 100
> spacing_to_other_terrain_types 2
> }
>
> create_terrain FOREST
> {
> base_terrain LEAVES
> land_percent 100
> spacing_to_other_terrain_types 2
> }
>
> create_terrain FOREST
> {
> base_terrain LEAVES
> land_percent 100
> spacing_to_other_terrain_types 2
> }
>
> create_terrain FOREST
> {
> base_terrain LEAVES
> land_percent 100
> spacing_to_other_terrain_types 2
> }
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

### 870

> **They ask:** Is a comment able to break a map?
>
> ```rms
> <TERRAIN_GENERATION>
>   color_correction  CC_DESERT
>
> create_terrain SAVANNAH
> {
> base_terrain WATER
> land_percent 45
> number_of_clumps 20
> spacing_to_other_terrain_types 4
> set_avoid_player_start_areas
> }
>
> create_terrain SAVANNAH
> {
> base_terrain WATER
> land_percent 45
> number_of_clumps 20
> spacing_to_other_terrain_types 4
> set_avoid_player_start_areas
> }
>
> create_terrain SAVANNAH
> {
> base_terrain MED_WATER
> land_percent 4
> number_of_clumps 10
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
>
> create_terrain WATER
> {
> base_terrain MED_WATER
> land_percent 100
> number_of_clumps 100
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> create_terrain WATER
> {
> base_terrain DEEP_WATER
> land_percent 100
> number_of_clumps 100
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> create_terrain ACACIA_FOREST
> {
> base_terrain SAVANNAH
> land_percent 9
> number_of_clumps 10 /* from 20 */
> spacing_to_other_terrain_types 3
> set_avoid_player_start_areas
> set_scale_by_groups /*for better forest generation on larger maps */
> }
>
> /* PH Masking Patch */
>
>    create_terrain SAVANNAH
> {
>   base_terrain                   DIRT4
>   number_of_clumps               1000
>   land_percent                   100
> }
>
>    create_terrain DIRT4
> {
>   base_terrain                   SAVANNAH
>   number_of_clumps               36
>   spacing_to_other_terrain_types 0
>   land_percent                   rnd(3,7)
>   set_scale_by_size
> }
>
>    create_terrain ROAD
> {
>   base_terrain                   DIRT4
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
>   land_percent                   100
> }
>    create_terrain SAVANNAH
> {
>   base_terrain                   DIRT4
>   number_of_clumps               1000
>   land_percent                   100
> terrain_mask 2
> }
>    create_terrain SAVANNAH
> {
>   base_terrain                   DIRT4
>   number_of_clumps               1000
>   land_percent                   100
> terrain_mask 2
> }
>    create_terrain DIRT4
> {
>   base_terrain                   ROAD
>   number_of_clumps               1000
>   land_percent                   100
> }
>    create_terrain DIRT4
> {
>   base_terrain                   ROAD
>   number_of_clumps               1000
>   land_percent                   100
> }
>
>    create_terrain GRASSDRY
> {
>   base_terrain                   SAVANNAH
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   rnd(2,6)
>   set_scale_by_size
> terrain_mask 1
> }
>
> #define WMASK_NOSEASONS
> #include_drs F_WaterMasking.inc
> ```

**Vitruvius:** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

So it should stand:

```rms
/* for better forest generation on larger maps */
```

I found nothing else wrong in what you sent. I take for granted that `SAVANNAH`, `ACACIA_FOREST`, `DIRT4`, `GRASSDRY` are defined in a part you did not send.

---

### 871

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP_TYPE
> {
>   terrain_to_place_on LEAF_TYPE
>   number_of_objects 4
>   set_loose_grouping
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 5
>   set_circular_placement
>   find_closest
>   avoid_forest_zone 2
> }
> create_object BOAR_TYPE
> {
>   terrain_to_place_on LEAF_TYPE
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   set_circular_placement
>   find_closest
>   avoid_forest_zone 1
> }
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

```rms
create_object SHEEP_TYPE
{
  terrain_to_place_on LEAF_TYPE
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 5
  set_circular_placement
  find_closest
  avoid_forest_zone 2
}
```

**2.** After `create_object BOAR_TYPE` stands a second `}` that closes nothing. Take it out.

```rms
create_object BOAR_TYPE
{
  terrain_to_place_on LEAF_TYPE
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  set_circular_placement
  find_closest
  avoid_forest_zone 1
}
```

I found nothing else wrong in what you sent. I take for granted that `SHEEP_TYPE`, `LEAF_TYPE`, `BOAR_TYPE` are defined in a part you did not send.

---

### 872

> **They ask:** Is my comment style correct?
>
> ```rms
> <TERRAIN_GENERATION>
> /* SECONDARY PATCH */
>
> if DESERT_MAP
>    create_terrain DIRT3
> {
>   base_terrain                   DIRT
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> else
> create_terrain DIRT3
> {
>   base_terrain                   GRASS3
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> endif
>
> // TERTIARY PATCH
>
> if DESERT_MAP
>    create_terrain GRASS3
> {
>   base_terrain                   DIRT
>   number_of_clumps               30
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> else
> create_terrain DESERT
> {
>   base_terrain                   GRASS
>   number_of_clumps               30
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> endif
> ```

**Vitruvius:** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

The piece mended:

```rms
/* TERTIARY PATCH */
```

Nothing else here troubles me. Try it in the game.

---

### 873

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <OBJECTS_GENERATION>
> if EW_DARK
> create_object PH_NEUTRAL_OFF /* Near Positioner */
> {
>   set_place_for_every_player
>   set_gaia_object_only
>   number_of_objects 5
>   min_distance_to_players 1
>   max_distance_to_players 1
>   find_closest
>   actor_area 5100
>   actor_area_radius 0
> }
> create_object PH_NEUTRAL_OFF /* Villager Avoider */
> {
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 1
>   max_distance_to_players 1
>   find_closest
>   actor_area 5101
>   actor_area_radius 0
>   avoid_actor_area 5100 /* Near Positioner */
> }
> create_object PH_NEUTRAL_OFF /* Far Positioner */
> {
>   set_place_for_every_player
>   set_gaia_object_only
>   number_of_objects 5
>   min_distance_to_players 2
>   max_distance_to_players 2
>   temp_min_distance_group_placement 1
>   find_closest
>   actor_area 5103
>   actor_area_radius 1
> }
> create_object PH_NEUTRAL_OFF /* Blocking Seventh Villager */
> {
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 2
>   max_distance_to_players 2
>   find_closest
>   actor_area 5104
>   actor_area_radius 0
>   avoid_actor_area 5103 /* Far Positioner */
> }
> endif
> ```

**Vitruvius:** This piece is sound: every one of the 4 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `PH_NEUTRAL_OFF` is defined in a part you did not send. Whether it plays well is another question, and that one the game must answer.

---

### 874

> **They ask:** I want 2 to 5 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> #define GNR_CLASSICSCOUT
>
> #define GNR_REGICIDECLASSIC
> #define GNR_6KER
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
>
> #define GNR_STARTGOLD54M
> #define GNR_STARTSTONE43M
>
> #define GNR_SPLITSTARTGOLDS
> #define GNR_STARTGS_1WBLOCK
>
> #define GNR_RESCLOSE
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES
>
> #define GNR_CLASSICPRED
>
> #define GNR_HOMESTRAGGLE
> #define GNR_NORMALBIRDS
>
> #define GNR_STANDARDFISH
>
> #include_drs GeneratingObjects.inc
>
> create_object RELIC
> {
>     if TINY_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 20
>     elseif SMALL_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 23
>     elseif MEDIUM_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 26
>     elseif LARGE_MAP
>    number_of_objects            7
>    temp_min_distance_group_placement 29
>     elseif HUGE_MAP
>    number_of_objects            8
>    temp_min_distance_group_placement 33
>     else
>    number_of_objects            999
>    temp_min_distance_group_placement 38
>     endif
>
>    min_distance_to_players     30
>    set_gaia_object_only
>    avoid_forest_zone 1
> if PH_FROZEN
>    terrain_to_place_on LAYER_A
> else
>    terrain_to_place_on LAYER_C
> endif
> }
>
> if INFINITE_RESOURCES
> else
>
> create_object GOLD
> {
>    number_of_objects          3
>    number_of_groups           9999
>    temp_min_distance_group_placement  25 /* down from 28 */
>    group_placement_radius     2
>    set_tight_grouping
>    set_gaia_object_only
>    min_distance_to_players     30
>    avoid_forest_zone 3
>    max_distance_to_other_zones 5
>    actor_area 66
>    actor_area_radius 5
>   if PH_FROZEN
>    terrain_to_place_on LAYER_A
>   else
>    terrain_to_place_on LAYER_C
>   endif
>    min_distance_group_placement  3
> }
>
> create_object STONE
> {
>    number_of_objects          rnd(2, 5)
>    number_of_groups           9999
>    temp_min_distance_group_placement  36 /* down from 40 */
>    group_placement_radius     2
>    set_tight_grouping
>    set_gaia_object_only
>    min_distance_to_players     30
>    avoid_forest_zone 3
>    max_distance_to_other_zones 5
>    actor_area 67
>    actor_area_radius 5
>    avoid_actor_area 66
>   if PH_FROZEN
>    terrain_to_place_on LAYER_A
>   else
>    terrain_to_place_on LAYER_C
>   endif
>    min_distance_group_placement  3
> }
>
> endif
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(2, 5)` falls in two. Write it in one piece: `rnd(2,5)`.

Put this in its place:

```rms
create_object STONE
{
   number_of_objects rnd(2,5)
   number_of_groups           9999
   temp_min_distance_group_placement  36 /* down from 40 */
   group_placement_radius     2
   set_tight_grouping
   set_gaia_object_only
   min_distance_to_players     30
   avoid_forest_zone 3
   max_distance_to_other_zones 5
   actor_area 67
   actor_area_radius 5
   avoid_actor_area 66
  if PH_FROZEN
   terrain_to_place_on LAYER_A
  else
   terrain_to_place_on LAYER_C
  endif
   min_distance_group_placement  3
}
```

The rest of the piece is sound. The game has the last word.

---

### 875

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <LAND_GENERATION>
>   create_land
>   {
>     terrain_type BASE_TERRAIN
>     land_percent 0
>     base_size 0
>     land_position 5 5
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type BASE_TERRAIN
>     land_percent 0
>     base_size 0
>     land_position 95 95
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type BASE_TERRAIN
>     land_percent 0
>     base_size 0
>     land_position 95 5
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type BASE_TERRAIN
>     land_percent 0
>     base_size 0
>     land_position 5 95
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type MIDDLE_EDGE
>     land_percent 0
>     base_size 0
>     land_position 50 50
>     base_elevation 3
>   }
>
> <ELEVATION_GENERATION>
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     Number_of_tiles (512 * MAPSCALE_AREA)
>     number_of_clumps (32 * MAPSCALE_AREA)
>   }
>
> <CLIFF_GENERATION>
>   #include_drs includes/cliffs.inc
> ```

**Vitruvius:** Wrong:

```rms
Number_of_tiles (512 * MAPSCALE_AREA)
```

Right:

```rms
number_of_tiles (512 * MAPSCALE_AREA)
```

Commands are written in small letters only. `Number_of_tiles` is not the same word as `number_of_tiles`, so the game does not know it.

---

### 876

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain WOODIES
> {
>   base_terrain LAYER_E
>   land_percent 100
>   number_of_tiles 400
>   number_of_clumps 100
>   height_limits 7 7
>   spacing_to_other_terrain_types 4
> }
>
>   create_terrain MELCINA
> {
>   number_of_objects 5
>   base_terrain LAYER_C
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 0
>   spacing_to_other_terrain_types 1
>   set_flat_terrain_only
> }
>
>   create_terrain MELCINA
> {
>   base_terrain LAYER_C
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 0
>   spacing_to_other_teerrain_types 1
>   set_flat_terrain_only
> }
>
>   create_terrain MELCINA
> {
>   base_terrain LAYER_C
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 0
>   spacing_to_other_terrain_types 1
>   set_flat_terrain_only
> }
>
>   create_terrain MELCINA
> {
>   base_terrain LAYER_C
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 0
>   spacing_to_other_terrain_types 1
>   set_flat_terrain_only
> }
>
>   create_terrain VODA
> {
>   base_terrain MELCINA
>   land_percent 12
>   number_of_clumps 100
>   height_limits 0 0
>   spacing_to_other_terrain_types 2
>   set_flat_terrain_only
> }
>
> #include_drs F_ColorCorrection.inc
>
> #define WMASK_VODA
> #include_drs F_WaterMasking.inc
>
>   create_terrain DLC_ROCK
> {
>   base_terrain LAYER_C
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 4
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** You give the size of `create_terrain WOODIES` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain WOODIES
{
  base_terrain LAYER_E
  land_percent 100
  number_of_clumps 100
  height_limits 7 7
  spacing_to_other_terrain_types 4
}
```

**2.** In `create_terrain MELCINA` stands `number_of_objects 5`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain MELCINA
{
  base_terrain LAYER_C
  land_percent 100
  number_of_clumps 100
  height_limits 0 0
  spacing_to_other_terrain_types 1
  set_flat_terrain_only
}
```

**3.** In `create_terrain MELCINA` the word `spacing_to_other_teerrain_types` is misspelt. It should be `spacing_to_other_terrain_types`. There is no error message for this, so the line simply does nothing.

```rms
create_terrain MELCINA
{
  base_terrain LAYER_C
  land_percent 100
  number_of_clumps 100
  height_limits 0 0
  spacing_to_other_terrain_types 1
  set_flat_terrain_only
}
```

I have read it, not played it: generate it once and look.

---

### 877

> **They ask:** I removed a line that looked like a title. Was that wrong?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DORADO
> {
>   number_of_objects                   4
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
>
> create_object SNAPPER
> {
>   number_of_objects                   3
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects                   5
>   set_scaling_to_map_size
>   min_distance_group_placement         5
>   set_gaia_object_only
> }
>
> /* ****************************************************** */
>
>
> create_elevation        7
> {
> if DESERT_MAP
>   base_terrain                DIRT
> elseif FROZEN_MAP
>   base_terrain                SNOW
> else
>   base_terrain                GRASS
> endif
>   number_of_clumps     14
>   number_of_tiles     2000
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 7`. Each command belongs to its section, and without the heading this one stands in the section above.

So it should stand:

```rms
<ELEVATION_GENERATION>

create_elevation        7
{
if DESERT_MAP
  base_terrain                DIRT
elseif FROZEN_MAP
  base_terrain                SNOW
else
  base_terrain                GRASS
endif
  number_of_clumps     14
  number_of_tiles     2000
  set_scale_by_groups
  set_scale_by_size
}
```

Nothing else here troubles me. Try it in the game.

---

### 878

> **They ask:** My random part has swallowed what comes after it.
>
> > *[Map of 4,095 characters, whole in the lesson itself.]*

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

So it should stand:

```rms
create_land
{
terrain_type MAINLAND
if GIGANTIC_MAP
number_of_tiles rnd(3000,8000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(6,12)
percent_chance 40
other_zone_avoidance_distance rnd(3,6)
percent_chance 30
other_zone_avoidance_distance 3
end_random
elseif HUGE_MAP
number_of_tiles rnd(2800,7000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(6,12)
percent_chance 40
other_zone_avoidance_distance rnd(3,6)
percent_chance 30
other_zone_avoidance_distance 3
end_random
elseif LARGE_MAP
number_of_tiles rnd(2500,6000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(6,11)
percent_chance 40
other_zone_avoidance_distance rnd(3,6)
percent_chance 30
other_zone_avoidance_distance 3
end_random
elseif MEDIUM_MAP
number_of_tiles rnd(2200,5000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(6,10)
percent_chance 40
other_zone_avoidance_distance rnd(3,6)
percent_chance 30
other_zone_avoidance_distance 3
end_random
elseif SMALL_MAP
number_of_tiles rnd(1800,3500)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(5,9)
percent_chance 40
other_zone_avoidance_distance rnd(3,5)
percent_chance 30
other_zone_avoidance_distance 3
end_random
elseif TINY_MAP
number_of_tiles rnd(1200,2000)
start_random
percent_chance 30
other_zone_avoidance_distance rnd(4,8)
percent_chance 40
other_zone_avoidance_distance rnd(3,4)
percent_chance 30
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
zone 21
percent_chance 30
zone 1
end_random
border_fuzziness rnd(12,30)
clumping_factor rnd(2,18)
}
```

I have read it, not played it: generate it once and look. I take for granted that `MAINLAND` is defined in a part you did not send.

---

### 879

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_C
> {
>   base_terrain                   VODA
>   spacing_to_other_terrain_types 4
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain WOODIES
> {
>   base_terrain                   LAYER_C
>   spacing_to_other_terrain_types 4
>   land_percent                   14
>   number_of_clumps               28
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> if TINY_MAP
>
>   if 2_PLAYER_GAME
>
> create_terrain LAYER_E
> {
>   base_terrain                   LAYER_A
>   land_percent                   1000
>   number_of_clumps               1
> }
>
> create_terrain WOODIES
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 1
>   number_of_tiles  30
>   number_of_clumps               3
>   set_avoid_player_start_areas
> }
>
> create_terrain WOODIES
> {
>   base_terrain                   LAYER_E
>   spacing_to_other_terrain_types 1
>   number_of_tiles  30
>   number_of_clumps               3
>   set_avoid_player_start_areas
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   LAYER_E
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>   else
>
> create_terrain WOODIES
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 1
>   number_of_tiles  55
>   number_of_clumps               6
>   set_avoid_player_start_areas
>   set_scale_by_groups
>
>   endif
> else
>
> create_terrain WOODIES
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 1
>   number_of_tiles  55
>   number_of_clumps               6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> endif
>
> create_terrain LAYER_B
> {
>   base_terrain                   LAYER_C
>   spacing_to_other_terrain_types 0
>   land_pecrent 20
>   number_of_clumps               10
>   set_scale_by_groups
>   terrain_mask 1
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain LAYER_E
{
  base_terrain                   LAYER_A
  land_percent                   100
  number_of_clumps               1
}
```

**2.** `create_terrain WOODIES` has no closing `}`. That one sign keeps the commands apart.

```rms
create_terrain WOODIES
{
  base_terrain                   LAYER_A
  spacing_to_other_terrain_types 1
  number_of_tiles  55
  number_of_clumps               6
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

**3.** `land_pecrent` is no command; the name is `land_percent`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_terrain LAYER_B
{
  base_terrain                   LAYER_C
  spacing_to_other_terrain_types 0
  land_percent 20
  number_of_clumps               10
  set_scale_by_groups
  terrain_mask 1
}
```

Everything else may stay as it is. Generate the map and see.

---

### 880

> **They ask:** The name I defined is not known further down.
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   DLC_JUNGLELEAVES
>   number_of_clumps               100
>   land_percent                   100
> terrain_mask 2
> }
>
>    create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   DLC_JUNGLELEAVES
>   number_of_clumps               100
>   land_percent                   100
> terrain_mask 2
> }
>
> /* ****************************************************** */
> <OBJECTS_GENERATION>
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> #define GNR_GIVERELICS
> #define GNR_RELICMODERN_MEDIUM
>
> #define GNR_REGICIDECLASSIC
>
> #const KERICEK 59
> #define GNR_6KER
>
> #define GNR_RESCLOSE
> #define GNR_EMP_W_CRAMPED
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
> #define GNR_EMP_CLUMPLUMBER
> #define GNR_EMP_LIMITTO5FARMS
>
> #define GNR_STARTGOLD54M
> #define GNR_STARTSTONE43M
>
> #define GNR_STARTGS_3WBLOCK
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #const HERDABLE_A 594
> #const HERDABLE_B 594
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
>
> #const HUNTABLE 65
>
> #define GNR_GIVEHUNT
> #define GNR_HUNT3OR4CLASSIC
>
> const LURABLE_A 48
> #const LURABLE_B 48
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES
>
> #const PREDATOR_A 126
> #const PREDATOR_B 126
>
> #define GNR_CLASSICPRED
>
> #define GNR_FARGMODERN_GIVE
> #define GNR_FARSMODERN_GIVE
>
> #define GNR_FARG_CLASSIC
> #define GNR_FARS_CLASSIC
>
> #const BIRDS_A 96
>
> #define GNR_ABIRDS_ONLY
>
> #define GNR_ADDITIONALPRED
>
> #include_drs GeneratingObjects.inc
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

So it should stand:

```rms
#const LURABLE_A 48
```

I found nothing else wrong in what you sent.

---

[Next page](wounds_v1_31.md)
