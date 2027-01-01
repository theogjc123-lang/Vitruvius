# Bug and cure: real maps, broken and mended, page 22 of 35

### 621

> **They ask:** I tidied up my conditions, and now half the map is missing.
>
> ```rms
> <LAND_GENERATION>
>   base_terrain BASE_TERRAIN
>   enable_waves 0
>
>   create_land
>   {
>     terrain_type BASE_TERRAIN
>     land_percent 100
>     base_size 2
>     top_border 32
>     left_border 32
>     right_border 32
>     bottom_border 32
>     land_position 40 40
>     base_elevation 16
>   }
>
>   create_land
>   {
>     terrain_type LAVA_TERRAIN
>
>     if TINY_MAP
>       base_size 5
>       number_of_tiles 160
>     elseif SMALL_MAP
>       base_size 6
>       number_of_tiles 240
>     elseif MEDIUM_MAP
>       base_size 11
>       number_of_tiles 650
>     elseif LARGE_MAP
>       base_size 14
>       number_of_tiles 1100
>     elseif HUGE_MAP
>       base_size 16
>       number_of_tiles 1400
>     elseif GIGANTIC_MAP
>       base_size 18
>       number_of_tiles 1750
>     elseif LUDIKRIS_MAP
>       base_size 46
>       number_of_tiles 10000
>
>     clumping_factor 15
>     land_position 50 50
>     base_elevation 12
>     land_id 420
>   }
> ```

**Vitruvius:** The `endif` that belongs to `if TINY_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

Mended:

```rms
create_land
{
  terrain_type LAVA_TERRAIN

  if TINY_MAP
    base_size 5
    number_of_tiles 160
  elseif SMALL_MAP
    base_size 6
    number_of_tiles 240
  elseif MEDIUM_MAP
    base_size 11
    number_of_tiles 650
  elseif LARGE_MAP
    base_size 14
    number_of_tiles 1100
  elseif HUGE_MAP
    base_size 16
    number_of_tiles 1400
  elseif GIGANTIC_MAP
    base_size 18
    number_of_tiles 1750
  elseif LUDIKRIS_MAP
    base_size 46
    number_of_tiles 10000
  endif

  clumping_factor 15
  land_position 50 50
  base_elevation 12
  land_id 420
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BASE_TERRAIN`, `LAVA_TERRAIN` are defined in a part you did not send.

---

### 622

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain WATER_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain BEACH_TERRAIN
>   {
>     base_terrain WATER_A
>     land_percent 1
>   number_of_tiles 200
>     number_of_clumps 32
>     set_scale_by_groups
>   }
>
>   create_terrain WATER_A
>   {
>   terrain_to_place_on GRASS
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain WATER_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain BEACH_TERRAIN
>   {
>     base_terrain WATER_A
>     land_percent 1
>     number_of_clumps 32
>     set_scale_by_groups
>   }
>
>   create_terrain WATER_A
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** You give the size of `create_terrain BEACH_TERRAIN` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain BEACH_TERRAIN
{
  base_terrain WATER_A
  land_percent 1
  number_of_clumps 32
  set_scale_by_groups
}
```

**2.** In `create_terrain WATER_A` stands `terrain_to_place_on GRASS`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain WATER_A
{
  base_terrain PLACEHOLDER_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

**3.** A `}` has been lost at the end of `create_terrain WATER_A`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_terrain WATER_A
{
  base_terrain PLACEHOLDER_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `WATER_A`, `BEACH_TERRAIN` are defined in a part you did not send.

---

### 623

> **They ask:** Do capitals matter in a map script?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 Number_Of_Clumps 512 }
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
> ```

**Vitruvius:** `Number_Of_Clumps` has capitals, and this language tells large letters from small ones. Commands are written small: `number_of_clumps`.

So it should stand:

```rms
create_terrain CORNER_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
```

Nothing else here troubles me. Try it in the game. I take for granted that `CORNER_TERRAIN` is defined in a part you did not send.

---

### 624

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER
> {
> number_of_objects 4
> group_placement_radius 3
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 18
> max_distance_to_players 24
> }
>
> create_object JAVELINA
> {
> number_of_objects 1
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 16
> max_distance_to_players 21
> min_distance_group_placement 3
> }
>
> create_object JAVELINA
> {
> number_of_objects 1
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 16
> max_distance_to_players 21
> min_distance_group_placement 3
> }
>
> create_object JAVELINA
> {
> number_of_objects 1
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 16
> max_distance_to_players 21
> min_distance_group_placement 3
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 4 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 625

> **They ask:** There must be one sign too many somewhere.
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
>     beach_terrain BEACH_TERRAIN
>   }
> }
>
>   create_terrain MIDDLE_TERRAIN
>   {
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
>     number_of_clumps 512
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

**Vitruvius:** Count the braces at `create_terrain PLACEHOLDER_TERRAIN_A`: one is opened and two are closed.

Here it is as it should be:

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

Nothing else here troubles me. Try it in the game. I take for granted that `MIDDLE_EDGE`, `BEACH_TERRAIN`, `MIDDLE_TERRAIN` are defined in a part you did not send.

---

### 626

> **They ask:** My conditions no longer match each other.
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
> elseif ALPINE_MAP
> create_terrain DIRT3
> {
>   base_terrain                   GRASS2
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> else if FROZEN_MAP
> create_terrain DIRT_SNOW
> {
>   base_terrain                   SNOW
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> else
> create_terrain GRASS3
> {
>   base_terrain                   GRASS
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> endif
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Put this in its place:

```rms
if DESERT_MAP
   create_terrain DIRT3
{
  base_terrain                   DIRT
  number_of_clumps               24
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
elseif ALPINE_MAP
create_terrain DIRT3
{
  base_terrain                   GRASS2
  number_of_clumps               24
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
elseif FROZEN_MAP
create_terrain DIRT_SNOW
{
  base_terrain                   SNOW
  number_of_clumps               24
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
else
create_terrain GRASS3
{
  base_terrain                   GRASS
  number_of_clumps               24
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
endif
```

The rest of the piece is sound. The game has the last word.

---

### 627

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain ROAD
> {
>   base_terrain                   GRASS3
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
>   land_percent                   100
> }
>
> create_terrain DIRT
> {
>   base_terrain                   GRAS3
>   number_of_clumps               1000
>   land_percent                   100
>   terrain_mask 2
> }
>
> create_terrain GRASS3
> {
>   base_terrain                   ROAD
>   number_of_clumps               1000
>   land_percent                   100
> }
>
> create_terrain GRASS3
> {
>   base_terrain                   ROAD
>   number_of_clumps               1000
>   land_percent                   100
> }
>
> color_correction  CC_DESERT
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
> #const KERICEK = 1059
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `GRAS3` is a slip for `GRASS3`. Names must be right to the last letter, and the game gives no warning.

```rms
create_terrain DIRT
{
  base_terrain                   GRASS3
  number_of_clumps               1000
  land_percent                   100
  terrain_mask 2
}
```

**2.** `#const` takes no `=`. Only spaces stand between the name and its number.

```rms
#const KERICEK 1059
```

The rest is in order.

---

### 628

> **They ask:** There is no STONE on my map at all.
>
> ```rms
> <OBJECTS_GENERATION>
> /* back gold */
> create_object GOLD {
>   number_of_objects 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_actor_area 1012
>   find_closest
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   actor_area 21
>   actor_area_radius 9
>   terrain_to_place_on DIRT3
> }
> /* front gold */
> create_object GOLD {
>   number_of_objects 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_actor_area 1012
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   actor_area 22
>   actor_area_radius 7
>   avoid_actor_area 20
>   terrain_to_place_on DLC_DESERTGRAVEL
>   find_closest
> }
> /* back stone */
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_actor_area 1015
>   min_distance_to_players 14
>   max_distance_to_players 6
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   actor_area 23
>   actor_area_radius 8
>   terrain_to_place_on DIRT3
>   avoid_actor_area 21
> }
> /* this stone can be anywhere */
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_actor_area 1012
>   min_distance_to_players 6
>   max_distance_to_players 19
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   actor_area 25
>   actor_area_radius 7
>   avoid_actor_area 20
>   avoid_actor_area 21
>   avoid_actor_area 22
>   avoid_actor_area 23
> }
>
> /* far gold in the center */
> create_object GOLD {
>   set_gaia_object_only
>   set_place_for_every_player
>   number_of_objects 3
>   number_of_groups 2
>   set_tight_grouping
>   avoid_actor_area 1030
>   temp_min_distance_group_placement 8
>   terrain_to_place_on DLC_CRACKED
>   find_closest
>   ignore_terrain_restrictions
> }
>
> /* far stone */
> create_object ONGRID_PLACEHOLDER_2 {
>   set_gaia_object_only
>   set_place_for_every_player
>   number_of_objects 2
>   avoid_actor_area 1036
>   temp_min_distance_group_placement 10
>   terrain_to_place_on DLC_DESERTGRAVEL
>   find_closest
>   actor_area 10
>   avoid_forest_zone 2
> }
> create_object STONE {
>   set_gaia_object_only
>   set_place_for_every_player
>   number_of_objects 3
>   set_tight_grouping
>   actor_area_to_place_in 10
> }
> ```

**Vitruvius:** `STONE` must lie at least 14 tiles from the players and at most 6. No tile does both, so none is placed. The two numbers have changed places.

Put this in its place:

```rms
create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  avoid_actor_area 1015
  min_distance_to_players 6
  max_distance_to_players 14
  min_distance_group_placement 3
  avoid_forest_zone 2
  actor_area 23
  actor_area_radius 8
  terrain_to_place_on DIRT3
  avoid_actor_area 21
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `ONGRID_PLACEHOLDER_2` is defined in a part you did not send.

---

### 629

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <LAND_GENERATION>
> create_land {
> terrain_type LAKE_TERRAIN
> land_percent rnd(1,2)
> base_size 0
> clumping_factor 30
> other_zone_avoidance_distance 8
> min_placement_distance 15
> start random
>   percent_chance 25 top_border 50 left_border 50
>   percent_chance 25 bottom_border 50 left_border 50
>   percent_chance 25 bottom_border 50 right_border 50
>   percent_chance 25 top_border 50 right_border 50
> end_random
> }
>
> /* ocean */
> create_land {
> terrain_type LAKE_TERRAIN
> land_percent rnd(4,10)
> base_size 0
> clumping_factor 30
> other_zone_avoidance_distance 8
> min_placement_distance 15
> }
>
> /* =================================================================================================== */
> <ELEVATION_GENERATION>
>
> create_elevation 7 {
> base_terrain MAP_BASE_TERRAIN
> number_of_tiles rnd(750,1250)
> number_of_clumps rnd(16,24)
> set_scale_by_size
> enable_balanced_elevation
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

### 630

> **They ask:** I ask for FORAGE for every player, and nobody gets any.
>
> ```rms
> <OBJECTS_GENERATION>
> /* Far gold & stone */
>
> create_object GOLD
> {
> if TINY_MAP
>      number_of_groups           2
>      number_of_objects          4
> elseif SMALL_MAP
>      number_of_groups           3
>      number_of_objects          4
> elseif MEDIUM_MAP
>      number_of_groups           4
>      number_of_objects          4
> elseif LARGE_MAP
>      number_of_groups           5
>      number_of_objects          5
> elseif HUGE_MAP
>      number_of_groups           6
>      number_of_objects          5
> else
>      number_of_groups           7
>      number_of_objects          6
> endif
>      group_placement_radius     2
>      set_tight_grouping
>      set_gaia_object_only
>      min_distance_to_players       26
>      min_distance_group_placement  10
> }
>
> create_object STONE
> {
> if TINY_MAP
>      number_of_groups           2
>      number_of_objects          3
> elseif SMALL_MAP
>      number_of_groups           3
>      number_of_objects          3
> elseif MEDIUM_MAP
>      number_of_groups           4
>      number_of_objects          4
> elseif LARGE_MAP
>      number_of_groups           5
>      number_of_objects          4
> elseif HUGE_MAP
>      number_of_groups           6
>      number_of_objects          4
> else
>      number_of_groups           7
>      number_of_objects          4
> endif
>      group_placement_radius     2
>      set_tight_grouping
>      set_gaia_object_only
>      min_distance_to_players       26
>      min_distance_group_placement  10
> }
>
> create_object RELIC
> {
> number_of_objects 1
> set_place_for_every_player
> set_gaia_object_only
> min_distance_to_players 2
> max_distance_to_players 4
> }
>
> create_object FORAGE
> {
>   number_of_objects 6
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 6
> }
>
> create_object OAKTREE
> {
>      number_of_objects             2
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players       4
>      max_distance_to_players       9
>      min_distance_group_placement  2
> }
>
> create_object PINETREE
> {
>      number_of_objects             3
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players       5
>      max_distance_to_players       11
>      min_distance_group_placement  2
> }
>
> create_object HAWK
> {
>      number_of_objects 4
>      set_scaling_to_map_size
> }
> ```

**Vitruvius:** For things that belong to nobody, such as FORAGE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

Mended:

```rms
create_object FORAGE
{
  number_of_objects 6
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 6
}
```

Everything else may stay as it is. Generate the map and see.

---

### 631

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain FISH_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     height_limits 1 3
>     terrain_mask 1
>   }
>
>   create_terrain FISH_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>   number_of_tiles 900
>     number_of_clumps 512
>     height_limits 1 3
>     terrain_mask 1
>   }
>
>   create_terrain FISH_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     height_limits 1 3
>     terrain_mask 1
>   }
>
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 6
>     number_of_clumps 16
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 6
>   }
>
>   create_terrain BASE_BLEND_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 800
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** You give the size of `create_terrain FISH_TERRAIN` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain FISH_TERRAIN
{
  base_terrain BASE_TERRAIN
  land_percent 100
  number_of_clumps 512
  height_limits 1 3
  terrain_mask 1
}
```

**2.** `land_percent 800` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 8; look whether that is what you wanted.

```rms
create_terrain BASE_BLEND_A
{
  base_terrain BASE_TERRAIN
  land_percent 8
  number_of_clumps 16
  set_scale_by_groups
  terrain_mask 1
}
```

The rest is in order. I take for granted that `FISH_TERRAIN`, `BASE_TERRAIN`, `BASE_FOREST`, `BASE_BLEND_A` are defined in a part you did not send.

---

### 632

> **They ask:** Something is incomplete here.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN_A { base_terrain CONNECTION_TERRAIN land_percent 100 number_of_clumps set_scale_by_groups height_limits 1 10 }
>
>   create_terrain BASE_TERRAIN { base_terrain CONNECTION_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain CONNECTION_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain CONNECTION_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain CONNECTION_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>
>   create_terrain CONNECTION_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
> ```

**Vitruvius:** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 512 is my choice and not my knowledge.

The piece mended:

```rms
create_terrain PLACEHOLDER_TERRAIN_A { base_terrain CONNECTION_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 1 10 }
```

The rest of the piece is sound. The game has the last word. I take for granted that `CONNECTION_TERRAIN`, `BASE_TERRAIN` are defined in a part you did not send.

---

### 633

> **They ask:** Find the bug in this.
>
> ```rms
> <OBJECTS_GENERATION>
> if DEATH_MATCH
> else
>
> create_object SHEEP
> {
>    number_of_objects 2
>    number_of_groups 3
>    set_loose_grouping
>    set_scaling_to_player_number
>    min_distance_to_players    30
>    temp_min_distance_group_placement  12
>    terrain_to_place_on ICE
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects                   5
>   set_scaling_to_map_size
>   min_distance_group_placement         3
>   set_gaia_object_only
> }
>
> endif
>
> /* ****************************************************** */
>
> <ELEVATION_GENERATION>
>
> #const LAYER_D 32
>
> #define GNRELEV_HEIGHT05
> #define GNRELEV_INTENSITY_G
> #define GNRELEV_LAY_D
>
> #include_drs GeneratingElevation.inc
>
> /*
> <CLIFF_GENERATION>
>
> min_number_of_cliffs 2
> max_number_of_cliffs 4
> min_length_of_cliff  2
> max_length_of_cliff  5
> cliff_curliness      10
> min_distance_cliffs  12
> */
> ```

**Vitruvius:** Nothing is broken here: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 634

> **They ask:** Part of my map is only there sometimes.
>
> > *[Map of 3,145 characters, whole in the lesson itself.]*

**Vitruvius:** The `endif` that belongs to `if PH_ALPINE` is gone. Each `if` needs one, however many `elseif` stand between.

Put this in its place:

```rms
if PH_ALPINE        color_correction  CC_WINTER
elseif PH_SPRING      color_correction  CC_SPRING
elseif PH_SPRING_C      color_correction  CC_SPRING
elseif PH_MEDISOUTH      color_correction  CC_SUMMER
elseif PH_TROPHICALSOUTH  color_correction  CC_RAINFOREST
elseif PH_TROPHICALSOUTH_B  color_correction  CC_RAINFOREST
elseif PH_TROPHICALEAST    color_correction  CC_JUNGLE
elseif PH_DESERT      color_correction  CC_DESERT
elseif PH_AFRICAN      color_correction  CC_SAVANNAH
elseif PH_ASIAN       color_correction  CC_SUMMER
elseif PH_ASIAN_B      color_correction  CC_STEPPES
elseif PH_AUTUMN      color_correction  CC_AUTUMN
elseif PH_AUTUMN_B      color_correction  CC_AUTUMN
elseif PH_FROZEN      color_correction  CC_ARCTIC
else
endif
```

I have read it, not played it: generate it once and look. I take for granted that `TEMP_TERRAIN` is defined in a part you did not send.

---

### 635

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHORE_FISH
> {
>   number_of_objects 100
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 7
>   set_gaia_object_only
>   set_scaling_to_map_size
> }
> create_object TUNA
> {
>   number_of_objects 100
>   set_gaia_object_only
>   min_distance_group_placement 5
>   set_scaling_to_map_size
>   max_distance_to_other_zones 3
> }
> if REGICIDE /*regicide objects */
> create_object VILLAGER
> {
>   number_of_objects             7
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       6
> }
> create_object KING
> {
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       6
> }
> endif
> ```

**Vitruvius:** Wrong:

```rms
if REGICIDE /*regicide objects */
```

Right:

```rms
if REGICIDE /* regicide objects */
```

Between `/*` and the first word a space is missing. Without it this is no remark to the game.

---

### 636

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain MIDDLE_FOREST_BLEND { base_terrain MIDDLE_FOREST land_percent 100 number_of_clumps 512 terrainm_ask 1 }
>   create_terrain MIDDLE_FOREST_BLEND { base_terrain MIDDLE_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain MIDDLE_FOREST_BLEND { base_terrain MIDDLE_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain MIDDLE_FOREST_BLEND { base_terrain MIDDLE_FOREST land_percent 1000 number_of_clumps 512 terrain_mask 1 }
>   create_terrain MIDDLE_FOREST_BLEND { base_terrain MIDDLE_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
> }
>   create_terrain MIDDLE_FOREST_BLEND { base_terrain MIDDLE_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain MIDDLE_FOREST_BLEND { base_terrain MIDDLE_FOREST land_percent 100 number_of_clumps terrain_mask 1 }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `terrainm_ask` is no command; the name is `terrain_mask`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_terrain MIDDLE_FOREST_BLEND { base_terrain MIDDLE_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
```

**2.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain MIDDLE_FOREST_BLEND { base_terrain MIDDLE_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
```

**3.** After `create_terrain MIDDLE_FOREST_BLEND` stands a second `}` that closes nothing. Take it out.

```rms
create_terrain MIDDLE_FOREST_BLEND { base_terrain MIDDLE_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
```

**4.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 512, so change it if you meant another.

```rms
create_terrain MIDDLE_FOREST_BLEND { base_terrain MIDDLE_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
```

The rest of the piece is sound. The game has the last word. I take for granted that `MIDDLE_FOREST_BLEND`, `MIDDLE_FOREST` are defined in a part you did not send.

---

### 637

> **They ask:** Is my comment style correct?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DLC_DRAGONTREE {
>   number_of_objects 13
>   terrain_to_place_on GRASS
>   set_scaling_to_map_size
> }
>
> // plantable relic carts
> create_object TURKEY {
>   number_of_objects 30
>   terrain_to_place_on GRASS
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 1
> }
>
> /* harmless monkeys */
> create_object WILD_HORSE {
>   number_of_objects 5
>   group_variance 2
>   group_placement_radius 3
>   terrain_to_place_on GRASS
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 6
> }
>
> /* usless plants as decoration */
>
> create_object PLANT_DEAD {
>   number_of_objects 9320
>   terrain_to_place_on FARM_33%
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 3
> }
> create_object PLANT_DEAD {
>   number_of_objects 9320
>   terrain_to_place_on FARM_67%
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 3
> }
> ```

**Vitruvius:** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

Here it is as it should be:

```rms
/* plantable relic carts */
```

Everything else may stay as it is. Generate the map and see.

---

### 638

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <OBJECTS_GENERATION>
> /* circle walls */
> /*
> create_object BLANKOBJECT {
> number_of_objects 4
> set_place_for_every_player
> min_distance_to_players 18
> max_distance_to_players 18
> find_closest
> actor_area 1
> actor_area_radius 5
> }
>
> create_object BLANKOBJECT {
> number_of_objects 4
> set_place_for_every_player
> min_distance_to_players 18
> max_distance_to_players 18
> find_closest
> actor_area 2
> actor_area_radius 2
> }
>
> create_object ONGRID_PLACEHOLDER {
>   number_of_objects 250
>   second_object PALISADE_WALL
>   set_place_for_every_player
>   min_distance_to_players 18
>   max_distance_to_players 19
>   set_circular_placement
>   avoid_actor_area 2
>   terrain_to_place_on GRASS2
>   actor_area 6730
>   actor_area_radius 4
>
> }
> create_object ONGRID_PLACEHOLDER {
>   number_of_objects 10
>   second_object PALISADE_WALL
>   set_place_for_every_player
>   min_distance_to_players 18
>   max_distance_to_players 19
>   set_circular_placement
>   avoid_actor_area 2
>   terrain_to_place_on BEACH
>   actor_area 6730
>   actor_area_radius 4
> }
>
> create_object TERRAIN_BLOCKER {
>   number_of_objects 9320
>   set_scaling_to_map_size
>   set_place_for_every_player
>   avoid_actor_area 6017
>   max_distance_to_players 19
>   set_gaia_object_only
>   avoid_actor_area 2
>   actor_area 3
>   actor_area_radius 1
>   second_object FLAG_A
> }
>
> create_object PALISADE_WALL {
>   set_place_for_every_player
>   min_distance_to_players 18
>   max_distance_to_players 19
>   actor_area_to_place_in 2
>   terrain_to_place_on GRASS2
>   avoid_actor_area 3
> }
>
> */
>
> /* legacy square walls */
>
> create_object PALISADE_WALL {
>   set_place_for_every_player
>   min_distance_to_players 17
>   max_distance_to_players 17
>   actor_area 6730
>   actor_area_radius 4
> }
>
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 5
>   set_circular_placement
>   min_distance_group_placement 1
> }
>
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
> }
> ```

**Vitruvius:** In `create_object VILLAGER` the least distance, 7, is greater than the greatest, 5. The game finds no such place and lays nothing, without a word.

Mended:

```rms
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 1
}
```

Everything else may stay as it is. Generate the map and see.

---

### 639

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
> if TINY_MAP
>   number_of_groups 3
>   number_of_objects 3
> elseif SMALL_MAP
>   number_of_groups 4
>   number_of_objects 3
> elseif MEDIUM_MAP
>   number_of_groups 6
>   number_of_objects 3
> elseif LARGE_MAP
>   number_of_groups 9
>   number_of_objects 3
> else if HUGE_MAP
>   number_of_groups 12
>   number_of_objects 3
> elseif GIGANTIC_MAP
>   number_of_groups 14
>   number_of_objects 4
> else
>   number_of_groups 50
>   number_of_objects 4
> endif
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 558
>   temp_min_distance_group_placement 16
>   min_distance_group_placement 3
>   max_distance_to_other_zones 6
>   avoid_forest_zone 3
> }
>
> #const STORK = 1028
>
> create_object STORK
> {
>    number_of_objects         4
> }
> set_scaling_to_map_size
>
> #const ORANGEBUSH 1059
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_object STONE
{
if TINY_MAP
  number_of_groups 3
  number_of_objects 3
elseif SMALL_MAP
  number_of_groups 4
  number_of_objects 3
elseif MEDIUM_MAP
  number_of_groups 6
  number_of_objects 3
elseif LARGE_MAP
  number_of_groups 9
  number_of_objects 3
elseif HUGE_MAP
  number_of_groups 12
  number_of_objects 3
elseif GIGANTIC_MAP
  number_of_groups 14
  number_of_objects 4
else
  number_of_groups 50
  number_of_objects 4
endif
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 558
  temp_min_distance_group_placement 16
  min_distance_group_placement 3
  max_distance_to_other_zones 6
  avoid_forest_zone 3
}
```

**2.** `#const` takes no `=`. Only spaces stand between the name and its number.

```rms
#const STORK 1028
```

**3.** The block of `create_object STORK` is closed one line too early, and `set_scaling_to_map_size` is left outside. A setting counts only between the braces.

```rms
create_object STORK
{
   number_of_objects         4
   set_scaling_to_map_size
}
```

I have read it, not played it: generate it once and look.

---

### 640

> **They ask:** The GOLD near each town is missing.
>
> ```rms
> <OBJECTS_GENERATION>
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
>   min_distance_group_placement  3
>   max_distance_to_other_zones  7
> }
>
> /* MEDIUM GOLD */
>
> create_object GOLD
> {
>   number_of_objects          4
>   group_placement_radius     3
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players    18
>   max_distance_to_players    26
>   min_distance_group_placement  3
>   max_distance_to_other_zones  7
> }
> ```

**Vitruvius:** For things that belong to nobody, such as GOLD, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

Put this in its place:

```rms
create_object GOLD
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    18
  max_distance_to_players    26
  min_distance_group_placement  3
  max_distance_to_other_zones  7
}
```

The rest is in order.

---

### 641

> **They ask:** Something in here is broken.
>
> ```rms
> <OBJECTS_GENERATION>
> if INFINITE_RESOURCES #define DEATH_MATCH
> elseif DEFEND_WONDER #define DEATH_MATCH
>
> /* near forage */
> create_object DLC_ORANGEBUSH {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   find_closest
>   avoid_actor_area 6009
>   avoid_actor_area 1400
>   actor_area 14
>   actor_area_radius 4
>   avoid_forest_zone 3
> }
>
> /* Primary Gold Mine */
> create_object GOLD
> {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_actor_area 6009
>   min_distance_to_players 10
>   find_closest
>   max_distance_to_other_zones 7
>   avoid_cliff_zone 3
>   actor_area 12
>   avoid_forest_zone 2
>   actor_area 12
>   actor_area_radius 5
>   avoid_actor_area 14
>   avoid_actor_area 1400
>   min_distance_group_placement 2
> }
> create_object BLANKOBJECT
> {
>   number_of_objects 9
>   set_gaia_object_only
>   set_place_for_every_player
>   actor_area_to_place_in 12  /* primary gold */
>   actor_area 1212
>   actor_area_radius 12
> }
> ```

**Vitruvius:** The `endif` that belongs to `if INFINITE_RESOURCES` is gone. Each `if` needs one, however many `elseif` stand between.

The piece mended:

```rms
if INFINITE_RESOURCES #define DEATH_MATCH
elseif DEFEND_WONDER #define DEATH_MATCH
endif
```

Nothing else here troubles me. Try it in the game.

---

### 642

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> /* removed to increase buildable space */
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> if SNOWY_BIOME color_correction CC_WINTER
> else if SAVANNAH_BIOME color_correction CC_DESERT
> elseif JUNGLE_BIOME color_correction CC_JUNGLE
> elseif AUTUMN_BIOME color_correction CC_AUTUMN
> endif
>
> /* Tiny Islands */
> create_terrain ISLAND_LAND_TYPE {
>   base_terrain WAER
>   number_of_tiles 250
>   number_of_clumps 1
>   spacing_to_other_terrain_types 2
>   set_avoid_player_start_areas
> }
> create_terrain ISLAND_LAND_TYPE {
>   base_terrain WATER
>   number_of_tiles 250
>   number_of_clumps 1
>   spacing_to_other_terrain_types 2
>   set_avoid_player_start_areas
> }
>
> /* primary forest */
> create_terrain PRIMARY_FOREST_TYPE {
>   base_terrain                   PRIMARY_LAND_TYPE
>   spacing_to_other_terrain_types 6
>   land_percent                   6
>   number_of_clumps               12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* terrain patch
> create_terrain SECONDARY_LAND_TYPE {
>   base_terrain                   PRIMARY_LAND_TYPE
>   number_of_clumps               26
>   spacing_to_other_terrain_types 1
>   land_percent                   9
>   set_scale_by_size
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
if SNOWY_BIOME color_correction CC_WINTER
elseif SAVANNAH_BIOME color_correction CC_DESERT
elseif JUNGLE_BIOME color_correction CC_JUNGLE
elseif AUTUMN_BIOME color_correction CC_AUTUMN
endif
```

**2.** `WAER` is a slip for `WATER`. Names must be right to the last letter, and the game gives no warning.

```rms
create_terrain ISLAND_LAND_TYPE {
  base_terrain WATER
  number_of_tiles 250
  number_of_clumps 1
  spacing_to_other_terrain_types 2
  set_avoid_player_start_areas
}
```

**3.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* terrain patch */
```

I found nothing else wrong in what you sent. I take for granted that `ISLAND_LAND_TYPE`, `PRIMARY_FOREST_TYPE`, `PRIMARY_LAND_TYPE`, `SECONDARY_LAND_TYPE` are defined in a part you did not send.

---

### 643

> **They ask:** The name I defined is not known further down.
>
> ```rms
> <OBJECTS_GENERATION>
> if MICHI_SPMARKETS
>
>   if INFINITE_RESOURCES
>   else
>
> #const SPECIAL_MARKET = 1646 /* no longer used, placing standard market instead */
>
> create_object MARKET
> {
>   terrain_to_place_on  LAYER_E
>   number_of_objects       1
>   group_placement_radius     2
>   set_gaia_object_only
>   set_gaia_unconvertible
>   make_indestructible
> }
>
> create_object MARKET
> {
>   terrain_to_place_on  LAYER_E
>   number_of_objects       1
>   group_placement_radius     2
>   set_gaia_object_only
>   set_gaia_unconvertible
>   make_indestructible
> }
>
> /*
>
> create_object MARKET
> {
>   number_of_objects       1
>   group_placement_radius     2
>   set_gaia_object_only
>   actor_area 1413
>   actor_area_radius 10
>   avoid_actor_area 1411
>   avoid_actor_area 1412
>   terrain_to_place_on  LAYER_F
>   set_gaia_unconvertible
>   make_indestructible
> }
>
> create_object MARKET
> {
>   number_of_objects       1
>   group_placement_radius     2
>   set_gaia_object_only
>   avoid_actor_area 1411
>   avoid_actor_area 1412
>   avoid_actor_area 1413
>   terrain_to_place_on  LAYER_F
>   set_gaia_unconvertible
>   make_indestructible
> }
>
> */
>
>   endif
> endif
>
> /* fourth player gold */
>
> if INFINITE_RESOURCES
> else
>
> create_object GOLD
> {
>   number_of_objects       4
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    24
>   max_distance_to_players    42
>   find_closest
>   avoid_actor_area 6163
>   min_distance_group_placement  3
>   max_distance_to_other_zones  3
>   avoid_forest_zone 1
>
>     if EMPIRE_WARS
>   avoid_actor_area 171
>   avoid_actor_area 40
>   avoid_actor_area 94
>   avoid_actor_area 8
>   avoid_actor_area 9
>   avoid_actor_area 99
>   avoid_actor_area 80 /* blacksmith */
>   avoid_actor_area 51 /* barracks */
>     else
>   avoid_actor_area 14 /* kericek */
>   avoid_actor_area 12 /* Primary gold, only use if no ew */
>     endif
> }
>
> endif
>
> /* third player stone */
>
> if INFINITE_RESOURCES
> else
>
> create_object STONE
> {
>   number_of_objects       3
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    24
>   max_distance_to_players    42
>   find_closest
>   avoid_actor_area 6163
>   min_distance_group_placement  3
>   max_distance_to_other_zones  3
>   avoid_forest_zone 1
>
>     if EMPIRE_WARS
>   avoid_actor_area 171
>   avoid_actor_area 40
>   avoid_actor_area 94
>   avoid_actor_area 8
>   avoid_actor_area 9
>   avoid_actor_area 99
>   avoid_actor_area 80 /* blacksmith */
>   avoid_actor_area 51 /* barracks */
>     else
>   avoid_actor_area 14 /* kericek */
>   avoid_actor_area 12 /* Primary gold, only use if no ew */
>     endif
> }
>
> endif
> ```

**Vitruvius:** `#const` takes no `=`. Only spaces stand between the name and its number.

Put this in its place:

```rms
#const SPECIAL_MARKET 1646 /* no longer used, placing standard market instead */
```

I have read it, not played it: generate it once and look.

---

### 644

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type        LAYER_A     /* Set the Terrain type for this land */
>   number_of_tiles         1      /* The number of tiles for this land */
>   land_position           99 0      /* Land location X Y */
>   land_id                 12        /* land id set to 12 */
>   zone 12
> }
> create_land
> {
>   terrain_type        LAYER_A     /* Set the Terrain type for this land */
>   number_of_tiles         1      /* The number of tiles for this land */
>   land_position           99 99      /* Land location X Y */
>   land_id                 13        /* land id set to 13 */
>   zone 13
> }
> create_land
> {
>   terrain_type        LAYER_A     /* Set the Terrain type for this land */
>   number_of_tiles         1      /* The number of tiles for this land */
>   land_position           0 99      /* Land location X Y */
>   land_id                 14        /* land id set to 14 */
>   zone 14
> }
> create_land
> {
>   terrain_type        LAYER_A     /* Set the Terrain type for this land */
>   number_of_tiles         1      /* The number of tiles for this land */
>   land_position           0 0        /* Land location X Y */
>   land_id                 15        /* land id set to 15 */
>   zone 15
> }
> create_land
> {
>   terrain_type        LAYER_A     /* Set the Terrain type for this land */
>   number_of_tiles         1      /* The number of tiles for this land */
>   land_position           50 0      /* Land location X Y */
>   land_id                 16        /* land id set to 16 */
>   zone 16
> }
> create_land
> {
>   terrain_type        LAYER_A     /* Set the Terrain type for this land */
>   number_of_tiles         1      /* The number of tiles for this land */
>   land_position           0 50      /* Land location X Y */
>   land_id                 17        /* land id set to 17 */
>   zone 17
> }
> ```

**Vitruvius:** This piece is sound: every one of the 6 blocks is closed, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 645

> **They ask:** Please find the mistake.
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
> base_terrain WET_SAND
>
> create_player_lands {
>   terrain_type DLC_ROCK
>   land_percent 100
>   base_size 12
>   start_random
>     percent_chance 80  left_border 14  right_border 14
>     percent_chance 50  top_border 14  bottom_border 14
>   end_random
>   circle_radius 30 3
>   other_zone_avoidance_distance 3
>
> }
>
> create_land {
>   terrain_type DLC_ROCK
>   land_percent 100
>   base_size 5
>   land_position 50 50
>   left_border 30  right_border 30  top_border 30  bottom_border 30
>   other_zone_avoidance_distance 3
>   land_id 1
> }
> ```

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

The piece mended:

```rms
create_player_lands {
  terrain_type DLC_ROCK
  land_percent 100
  base_size 12
  start_random
    percent_chance 50  left_border 14  right_border 14
    percent_chance 50  top_border 14  bottom_border 14
  end_random
  circle_radius 30 3
  other_zone_avoidance_distance 3

}
```

I have read it, not played it: generate it once and look. I take for granted that `WET_SAND` is defined in a part you did not send.

---

### 646

> **They ask:** Do any of my settings contradict each other?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object HAWK
> {
>   number_of_groups 999
>   number_of_objects 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
> min_distance_group_placement 35
>   max_distance_to_other_zones 20
> terrain_to_place_on BLACK
> }
>
> create_object GOLD
> {
>   number_of_groups 999
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
> temp_min_distance_group_placement 25
>   max_distance_to_other_zones 3
>   actor_area 66
>   actor_area_radius 3
> }
>
> create_object STONE
> {
>   number_of_groups 999
>   number_of_objects 3
>   group_placement_radius 3
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
> temp_min_distance_group_placement 25
>   max_distance_to_other_zones 3
>   actor_area 67
>   actor_area_radius 3
> }
>
> create_object RELIC
> {
>   number_of_objects 1
>   number_of_groups 150
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 79
> }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Mended:

```rms
create_object STONE
{
  number_of_groups 999
  number_of_objects 3
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
temp_min_distance_group_placement 25
  max_distance_to_other_zones 3
  actor_area 67
  actor_area_radius 3
}
```

The rest is in order.

---

### 647

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>
> /* ******************************************************
>
> <LAND_GENERATION>
>
> // Random Terrain Types
>
> base_terrain DESERT
>
> create_player_lands
> {
>   land_id 9
>      terrain_type DESERT
>      land_percent 50
>      base_size 20
>      border_fuzziness 20
>      clumping_factor 20
>      left_border 5
>      right_border 5
>      top_border 5
>      bottom_border 5
>      /* no zone given, each player in seperate zone */
>      other_zone_avoidance_distance 0
> }
>
> create_land
> {
>      terrain_type GRASS2
>      land_percent 25
>      border_fuzziness 10
>      clumping_factor 15
>      land_id 3
>      left_border 26
>      right_border 26
>      top_border 26
> }
> bottom_border 26
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* ****************************************************** */
```

**2.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* Random Terrain Types */
```

**3.** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

```rms
create_player_lands
{
     terrain_type DESERT
     land_percent 50
     base_size 20
     border_fuzziness 20
     clumping_factor 20
     left_border 5
     right_border 5
     top_border 5
     bottom_border 5
     /* no zone given, each player in seperate zone */
     other_zone_avoidance_distance 0
}
```

**4.** The block of `create_land` is closed one line too early, and `bottom_border 26` is left outside. A setting counts only between the braces.

```rms
create_land
{
     terrain_type GRASS2
     land_percent 25
     border_fuzziness 10
     clumping_factor 15
     land_id 3
     left_border 26
     right_border 26
     top_border 26
     bottom_border 26
}
```

I found nothing else wrong in what you sent.

---

### 648

> **They ask:** Part of my map is only there sometimes.
>
> > *[Map of 3,794 characters, whole in the lesson itself.]*

**Vitruvius:** `if MICHI_SPMARKETS` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

So it should stand:

```rms
create_terrain WOODIES
{
  base_terrain LAYER_A
  land_percent 8
  number_of_clumps 12
  if MICHI_SPMARKETS
  spacing_to_other_terrain_types 7
  else
  spacing_to_other_terrain_types 3
  endif
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

The rest of the piece is sound. The game has the last word.

---

### 649

> **They ask:** Just show me the faulty line and its cure.
>
> > *[Map of 3,256 characters, whole in the lesson itself.]*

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

### 650

> **They ask:** Something in here is broken.
>
> ```rms
> <OBJECTS_GENERATION>
> /* =================================================================================================== */
> /* scattered resources */
>
> create_object BERRY_TYPE {
>   number_of_objects rnd(4,8)
>     number_of_groups 9320
>     group_placement_radius 2
>     set_tight grouping
>     set_gaia_object_only
>   min_distance_to_players 15
>   set_circular_placement
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 15
>   terrain_to_place_on LAND_A
> }
> create_object GOLD {
>   number_of_objects rnd(4,8)
>     number_of_groups 9320
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_to_players 15
>   set_circular_placement
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 15
>   terrain_to_place_on LAND_B
>
> }
> ```

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

Put this in its place:

```rms
create_object BERRY_TYPE {
  number_of_objects rnd(4,8)
    number_of_groups 9320
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 2
  temp_min_distance_group_placement 15
  terrain_to_place_on LAND_A
}
```

I found nothing else wrong in what you sent. I take for granted that `BERRY_TYPE`, `LAND_A`, `LAND_B` are defined in a part you did not send.

---

### 651

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   76  5  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   73  5  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  Base_size 5  number_of_tiles 1  land_position   71  4  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   70  3  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   68  3  clumping_factor 40 }
> create_land {  terrain_type ME_WATER  base_size 5  number_of_tiles 1  land_position   67  2  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   65  2  clumping_factor 40 }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `Base_size` has capitals, and this language tells large letters from small ones. Commands are written small: `base_size`.

```rms
create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   71  4  clumping_factor 40 }
```

**2.** There is no `ME_WATER`. The name is `MED_WATER`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   67  2  clumping_factor 40 }
```

I have read it, not played it: generate it once and look.

---

### 652

> **They ask:** I want 6 to 9 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> /* FAR GOLD */
>
> create_object GOLD
> {
>      if GOLDENOUGH
>      number_of_objects rnd(6, 9)
>      elseif GOLDGOOD
>      number_of_objects 6
>      elseif GOLDNOTSOGOOD
>      number_of_objects 5
>      elseif GOLDTOOLITTLE
>      number_of_objects 4
>      elseif GOLDALMOSTGONE
>      number_of_objects 4
>      elseif RANOUTOFGOLDDAMMIT
>      number_of_objects 3
>      endif
>      group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    18
>   max_distance_to_players    26
>   min_distance_group_placement  7
>   if LARGE_MAP
>   elseif HUGE_MAP
>   max_distance_to_other_zones  4
>   else
>   max_distance_to_other_zones  7
>   endif
> }
>
> create_object GOLD
> {
>      if GOLDENOUGH
>      number_of_objects 7
>      elseif GOLDGOOD
>      number_of_objects 6
>      elseif GOLDNOTSOGOOD
>      number_of_objects 5
>      elseif GOLDTOOLITTLE
>      number_of_objects 4
>      elseif GOLDALMOSTGONE
>      number_of_objects 4
>      elseif RANOUTOFGOLDDAMMIT
>      number_of_objects 3
>      endif
>      group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    18
>   max_distance_to_players    26
>   min_distance_group_placement  7
>   if LARGE_MAP
>   elseif HUGE_MAP
>   max_distance_to_other_zones  4
>   else
>   max_distance_to_other_zones  7
>   endif
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(6, 9)` falls in two. Write it in one piece: `rnd(6,9)`.

Put this in its place:

```rms
create_object GOLD
{
     if GOLDENOUGH
     number_of_objects rnd(6,9)
     elseif GOLDGOOD
     number_of_objects 6
     elseif GOLDNOTSOGOOD
     number_of_objects 5
     elseif GOLDTOOLITTLE
     number_of_objects 4
     elseif GOLDALMOSTGONE
     number_of_objects 4
     elseif RANOUTOFGOLDDAMMIT
     number_of_objects 3
     endif
     group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    18
  max_distance_to_players    26
  min_distance_group_placement  7
  if LARGE_MAP
  elseif HUGE_MAP
  max_distance_to_other_zones  4
  else
  max_distance_to_other_zones  7
  endif
}
```

The rest is in order.

---

### 653

> **They ask:** Find the bug in this.
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain SNOW
> {
>   base_terrain                   GRASS
>   number_of_clumps               100
>   land_percent                   100
>   terrain_mask 2
> }
>
>    create_terrain SNOW
> {
>   base_terrain                   GRASS
>   number_of_clumps               100
>   land_percent                   100
>   terrain_mask 2
> }
>
>    create_terrain SNOW
> {
>   base_terrain                   GRASS
>   number_of_clumps               100
>   land_percent                   100
>   terrain_mask 2
> }
>
>    create_terrain GRASS
> {
>   base_terrain                   ROAD
>   number_of_clumps               100
>   land_percent                   100
> }
>
>    create_terrain GRASS
> {
>   base_terrain                   ROAD
>   number_of_clumps               100
>   land_percent                   100
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 5 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

[Next page](wounds_v1_23.md)
