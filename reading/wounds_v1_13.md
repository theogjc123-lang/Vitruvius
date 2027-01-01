# Bug and cure: real maps, broken and mended, page 13 of 34

### 356

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> // far stone
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 22
>   max_distance_to_players 18
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 2
>   avoid_actor_area 87
>   avoid_actor_area 88
>   avoid_actor_area 89
> }
>
> create_object RELIC {
>   max_distance_to_other_zones 2
>   avoid_forest_zone 2
>   min_distance_to_players 25
>   set_circular_placement
>   min_distance_group_placement 1
>   if TINY_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 35
>   elseif SMALL_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 38
>   elseif MEDIUM_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 38
>   else if LARGE_MAP
>     number_of_objects 7
>     temp_min_distance_group_placement 48
>   elseif HUGE_MAP
>     number_of_objects 8
>     temp_min_distance_group_placement 52
>   else
>     number_of_objects 999
>     temp_min_distance_group_placement 52
>   endif
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* far stone */
```

**2.** In `create_object STONE` the least distance, 22, is greater than the greatest, 18. The game finds no such place and lays nothing, without a word.

```rms
create_object STONE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 22
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 4
  avoid_forest_zone 2
  avoid_actor_area 87
  avoid_actor_area 88
  avoid_actor_area 89
}
```

**3.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_object RELIC {
  max_distance_to_other_zones 2
  avoid_forest_zone 2
  min_distance_to_players 25
  set_circular_placement
  min_distance_group_placement 1
  if TINY_MAP
    number_of_objects 5
    temp_min_distance_group_placement 35
  elseif SMALL_MAP
    number_of_objects 5
    temp_min_distance_group_placement 38
  elseif MEDIUM_MAP
    number_of_objects 5
    temp_min_distance_group_placement 38
  elseif LARGE_MAP
    number_of_objects 7
    temp_min_distance_group_placement 48
  elseif HUGE_MAP
    number_of_objects 8
    temp_min_distance_group_placement 52
  else
    number_of_objects 999
    temp_min_distance_group_placement 52
  endif
}
```

The rest of the piece is sound. The game has the last word.

---

### 357

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <TERRAIN_GENERATION>
> if DESERT_MAP
>   create_terrain PALM_DESET
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 4
>   land_percent                   6
>   number_of_clumps               15
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> elseif ALPINE_MAP
> create_terrain PINE_FOREST
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 4
>   land_percent                   6
>   number_of_clumps               15
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> elseif TROPICAL_MAP
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 4
>   land_percent                   6
>   number_of_clumps               15
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> else
> create_terrain FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 4
>   land_percent                   6
>   number_of_clumps               15
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> endif
>
> if DESERT_MAP
>    create_terrain DESERT
> {
>   base_terrain                   DIRT
>   number_of_clumps               10
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> elseif ALPINE_MAP
> create_terrain GRASS3
> {
>   base_terrain                   GRASS2
>   number_of_clumps               16
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> elseif TROPICAL_MAP
> create_terrain LEAVES
> {
>   base_terrain                   GRASS
>   number_of_clumps               10
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> else
> create_terrain DIRT
> {
>   base_terrain                   GRASS
>   number_of_clumps               10
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> endif
> ```

**Vitruvius:** There is no `PALM_DESET`. The name is `PALM_DESERT`. The game does not complain of a name it does not know, so you only see it on the map.

Here it is as it should be:

```rms
create_terrain PALM_DESERT
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 4
  land_percent                   6
  number_of_clumps               15
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

The rest is in order.

---

### 358

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain MIDDLE_FOREST
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 1
>     number_of_clumps 6
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 2
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain MIDDLE_FOREST_VARIATION
>   {
>     base_terrain MIDDLE_FOREST
>     number_of_tiles 24
>     number_of_clumps 24
>     set_scale_by_size
>     set_scale_by_groups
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
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_MEDIUM
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     Base_terrain WATER_MEDIUM
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>     terrain_mask 1
>   }
> ```

**Vitruvius:** `Base_terrain` has capitals, and this language tells large letters from small ones. Commands are written small: `base_terrain`.

So it should stand:

```rms
create_terrain WATER_SHALLOW
{
  base_terrain WATER_MEDIUM
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  beach_terrain BEACH_TERRAIN
  terrain_mask 1
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `MIDDLE_FOREST`, `MIDDLE_TERRAIN`, `BEACH_TERRAIN`, `MIDDLE_FOREST_VARIATION` are defined in a part you did not send.

---

### 359

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <PLAYER_SETUP>
> random_placement #define GIGA_PACK7 #define RESERVOIR2
>
> /* ******************************************************
>
> <LAND_GENERATION>
>
> #define WHOLEFTTHEFRIDGEOPEN
> base_terrain SNOW
>
> create_land
> {
> terrain_type SNOW
>      land_percent 1000
>      border_fuzziness 10
>      clumping_factor 15
>      left_border 22
>      right_border 22
>      top_border 22
>      bottom_border 22
> base_elevation 7
> zone 16
> }
>
> create_land
> {
> terrain_type GRASS_SNOW
>      land_percent 100
>      border_fuzziness 10
>      clumping_factor 15
>      left_border 43
>      right_border 43
>      top_border 43
>      bottom_border 43
> base_elevation 0
>      other_zone_avoidance_distance 15
> zone 15
> }
>
> create_player_lands
> {
>   land_id 9
> terrain_type DIRT_SNOW
>      land_percent 23
>      base_size 10
>      border_fuzziness 20
>      clumping_factor 20
>      other_zone_avoidance_distance 15
> }
>
> <ELEVATION_GENERATION>
>
> /* **************************************** */
> create_terrain ICE
> {
> base_terrain SNOW
>      land_percent 100
> number_of_clumps 1
>      spacing_to_other_terrain_types 1
>      set_avoid_player_start_areas
>      set_scale_by_groups
> height_limits 7 7
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* ****************************************************** */
```

**2.** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

```rms
create_land
{
terrain_type SNOW
     land_percent 100
     border_fuzziness 10
     clumping_factor 15
     left_border 22
     right_border 22
     top_border 22
     bottom_border 22
base_elevation 7
zone 16
}
```

**3.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
terrain_type DIRT_SNOW
     land_percent 23
     base_size 10
     border_fuzziness 20
     clumping_factor 20
     other_zone_avoidance_distance 15
}
```

**4.** The heading `<TERRAIN_GENERATION>` is missing before `create_terrain ICE`. Each command belongs to its section, and without the heading this one stands in the section above.

```rms
<TERRAIN_GENERATION>
create_terrain ICE
{
base_terrain SNOW
     land_percent 100
number_of_clumps 1
     spacing_to_other_terrain_types 1
     set_avoid_player_start_areas
     set_scale_by_groups
height_limits 7 7
}
```

I found nothing else wrong in what you sent.

---

### 360

> **They ask:** Something in here is broken.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain MIDDLE_FOREST_BLEND { base_terrain MIDDLE_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain MIDDLE_FOREST_BLEND { base_terrain MIDDLE_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain MIDDLE_FOREST_BLEND { base_terrain MIDDLE_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain MIDDLE_FOREST_BLEND { base_terrain MIDDLE_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain MIDDLE_FOREST_BLEND { base_terrain MIDDLE_FOREST land_percent 1000 number_of_clumps 512 terrain_mask 1 }
>   create_terrain MIDDLE_FOREST_BLEND { base_terrain MIDDLE_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain MIDDLE_FOREST_BLEND { base_terrain MIDDLE_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
> ```

**Vitruvius:** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

So it should stand:

```rms
create_terrain MIDDLE_FOREST_BLEND { base_terrain MIDDLE_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
```

Nothing else here troubles me. Try it in the game. I take for granted that `MIDDLE_FOREST_BLEND`, `MIDDLE_FOREST` are defined in a part you did not send.

---

### 361

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
>
> base_terrain DIRT
>
> create_player_lands
> {
>      terrain_type DESERT
>      land_percent 5
>      base_size 15
>      border_fuzziness 20
>      clumping_factor 25
>      other_zone_avoidance_distance 5
> }
>
> /* **************************************** */
> <TERRAIN_GENERATION>
>
> /* FOREST*/
>
> create_terrain FOREST
> {
>      base_terrain DIRT
>      spacing_to_other_terrain_types 5
>      land_percent 20
>      number_of_clumps 10
>      clumping_factor 25
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
>
> create_terrain DIRT3
> {
>      base_terrain DIRT
>      spacing_to_other_terrain_types 3
>      land_percent 10
>      number_of_clumps 5
>      clumping_factor 25
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
>
> create_terrain PALM_DESERT
> {
>      base_terrain DESERT
>      spacing_to_other_terrain_types 3
>      land_percent 1
>      number_of_clumps 16
>      clumping_factor 25
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
> ```

**Vitruvius:** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

So it should stand:

```rms
/* FOREST */
```

The rest of the piece is sound. The game has the last word.

---

### 362

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type GRASS
>   land_percent 100
>   top_border 85
>   bottom_border 5
>   right_border 55
>   left_border 35
> }
> create_land
> {
>   terrain_type GRASS
>   land_percent 100
>   top_border 75
>   bottom_border 12
>   right_border 12
>   left_border 75
> }
> create_land
> {
>   terrain_type GRASS
>   land_percent 100
>   top_border 12
>   bottom_border 75
>   right_border 75
>   left_border 12
> }
> /* ******************************************************
> <TERRAIN_GENERATION>
> create_terrain JUNGLE
> {
>   base_terrain                 GRASS
>   land_percent                 100
>   spacing_to_other_terrain_types 1
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain JUNGLE
> {
>   base_terrain                 GRASS
>   land_percent                 100
>   spacing_to_other_terrain_types 1
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain JUNGLE
> {
>   base_terrain                 GRASS
>   land_percent                 100
>   spacing_to_other_terrain_types 1
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain JUNGLE
> {
>   base_terrain                 GRASS
>   land_percent                 100
>   spacing_to_other_terrain_types 1
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain JUNGLE
> {
>   base_terrain                 GRASS
>   land_percent                 100
>   spacing_to_other_terrain_types 1
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain JUNGLE
> {
>   base_terrain                 GRASS
>   land_percent                 100
>   spacing_to_other_terrain_types 1
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain JUNGLE
> {
>   base_terrain                 GRASS
>   land_percent                 100
>   spacing_to_other_terrain_types 1
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> }
> if TINY_MAP
> create_terrain JUNGLE
> {
>   base_terrain GRASS2
>   land_percent 9
>   number_of_clumps
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> else
> create_terrain JUNGLE
> {
>   base_terrain GRASS2
>   land_percent 12
>   number_of_clumps 30
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> endif
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* ****************************************************** */
```

**2.** Count the braces at `create_terrain JUNGLE`: one is opened and two are closed.

```rms
create_terrain JUNGLE
{
  base_terrain                 GRASS
  land_percent                 100
  spacing_to_other_terrain_types 1
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

**3.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 30, so change it if you meant another.

```rms
create_terrain JUNGLE
{
  base_terrain GRASS2
  land_percent 9
  number_of_clumps 30
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

The rest is in order.

---

### 363

> **They ask:** Something in here is broken.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS2
> {
>   base_terrain      FOREST
> if TINY_MAP
>   spacing_to_other_terrain_types  12
> elseif SMALL_MAP
>   spacing_to_other_terrain_types  16
> else if MEDIUM_MAP
>   spacing_to_other_terrain_types  18
> else
>   spacing_to_other_terrain_types  19
> endif
>
>   land_percent      100
>   number_of_clumps      99
>   clumping_factor      15
> }
>
> create_terrain GRASS2
> {
>   base_terrain      FOREST
> if TINY_MAP
>   spacing_to_other_terrain_types  12
> elseif SMALL_MAP
>   spacing_to_other_terrain_types  16
> elseif MEDIUM_MAP
>   spacing_to_other_terrain_types  18
> else
>   spacing_to_other_terrain_types  19
> endif
>
>   land_percent      100
>   number_of_clumps      99
>   clumping_factor      15
> }
>
> create_terrain GRASS2
> {
>   base_terrain      FOREST
>   spacing_to_other_terrain_types  14
>   land_percent      6
>   number_of_clumps      66
>   clumping_factor      15
> }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Put this in its place:

```rms
create_terrain GRASS2
{
  base_terrain      FOREST
if TINY_MAP
  spacing_to_other_terrain_types  12
elseif SMALL_MAP
  spacing_to_other_terrain_types  16
elseif MEDIUM_MAP
  spacing_to_other_terrain_types  18
else
  spacing_to_other_terrain_types  19
endif

  land_percent      100
  number_of_clumps      99
  clumping_factor      15
}
```

I have read it, not played it: generate it once and look.

---

### 364

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <OBJECTS_GENERATION>
> if INFINITE_RESOURCES #define DEATH_MATCH
> elseif DEFEND_WONDER #define DEATH_MATCH
> endif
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

**Vitruvius:** This piece is sound: every one of the 3 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 365

> **They ask:** One thing on this map looks wrong, and I get no error.
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   16  87  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   17  88  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   18  89  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   19  90  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   20  91  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   22  92  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   23  93  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   25  94  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   26  95  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   27  95  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   29  96  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   30  97  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   32  97  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   33  98  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   35  98  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   36  98  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   38  98  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   40  98  clumping_factor 40 }
> create_land {  terrain_type MED_WAER  base_size 4  number_of_tiles 1  land_position   41  99  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   43  99  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   45  99  clumping_factor 40 }
> ```

**Vitruvius:** There is no `MED_WAER`. The name is `MED_WATER`. The game does not complain of a name it does not know, so you only see it on the map.

So it should stand:

```rms
create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   41  99  clumping_factor 40 }
```

The rest of the piece is sound. The game has the last word.

---

### 366

> **They ask:** Can you mend this?
>
> ```rms
> <OBJECTS_GENERATION>
> if HIGH_FOOD
> create_object SHEEP
> {
>    number_of_objects 8
>    set_loose_grouping
>   set_tight_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    10
>    max_distance_to_players    12
> }
> create_object SHEEP
> {
>    number_of_objects 2
>    number_of_groups 4
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    14
>    max_distance_to_players    30
> }
> elseif LOW_FOOD
> create_object SHEEP
> {
>    number_of_objects 2
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    10
>    max_distance_to_players    12
> }
> create_object SHEEP
> {
>    number_of_objects 1
>    number_of_groups 2
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    14
>    max_distance_to_players    30
> }
> elseif MED_FOOD
> create_object SHEEP
> {
>    number_of_objects 4
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    10
>    max_distance_to_players    12
> }
> create_object SHEEP
> {
>    number_of_objects 2
>    number_of_groups 2
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    14
>    max_distance_to_players    30
> }
> endif
> ```

**Vitruvius:** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

Here it is as it should be:

```rms
create_object SHEEP
{
   number_of_objects 8
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    10
   max_distance_to_players    12
}
```

I found nothing else wrong in what you sent.

---

### 367

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <LAND_GENERATION>
> base_terrain VODA
>
> create_player_lands
> {
>   max_distance_to_players 20
>   terrain_type                     LAYER_C
>
> if LUDIKRIS_MAP
>   land_percent                     7
> else
>   land_percent                     15
> endif
>
>   base_size                        9
>   border_fuzziness                 7
>   circle_radius        56 0
>   other_zone_avoidance_distance    12
>   clumping_factor                  15
> }
>
> /* ***FREE BIG ISLAND***
>
> create_land
> {
>     terrain_type                     LAYER_A
>     land_percent                     100
>     border_fuzziness                 10
>   if TINY_MAP
>     other_zone_avoidance_distance    12
>   elseif SMALL_MAP
>     other_zone_avoidance_distance    14
>   elseif MEDIUM_MAP
>     other_zone_avoidance_distance    15
>   else
>     other_zone_avoidance_distance    16
>   endif
>     left_border                      12
>     right_border         12
>     top_border           12
>     bottom_border                    12
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** In `create_player_lands` stands `max_distance_to_players 20`, a word for `create_object`. `create_player_lands` does not know it.

```rms
create_player_lands
{
  terrain_type                     LAYER_C

if LUDIKRIS_MAP
  land_percent                     7
else
  land_percent                     15
endif

  base_size                        9
  border_fuzziness                 7
  circle_radius        56 0
  other_zone_avoidance_distance    12
  clumping_factor                  15
}
```

**2.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* ***FREE BIG ISLAND*** */
```

**3.** A `}` has been lost at the end of `create_land`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_land
{
    terrain_type                     LAYER_A
    land_percent                     100
    border_fuzziness                 10
  if TINY_MAP
    other_zone_avoidance_distance    12
  elseif SMALL_MAP
    other_zone_avoidance_distance    14
  elseif MEDIUM_MAP
    other_zone_avoidance_distance    15
  else
    other_zone_avoidance_distance    16
  endif
    left_border                      12
    right_border         12
    top_border           12
    bottom_border                    12
}
```

I have read it, not played it: generate it once and look.

---

### 368

> **They ask:** Please find the mistake.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object TREE_TD
> {
>    number_of_groups 10
> if LARGE_MAP
>    number_of_objects 20
> elseif HUGE_MAP
>    number_of_objects 26
> else
>    number_of_objects 15
> endif
>
>    group_variance 1
>    terrain_to_place_on DESERT
>    temp_min_distance_group_placement 4
> }
>
> create_object TREE_F
> {
>    number_of_groups 4
> if LARGE_MAP
>    number_of_objects 16
> elseif HUGE_MAP
>    number_of_objects 22
> else
>    number_of_objects 10
> endif
>
>    group_variance 1
>      set_tight_grouping
>    terrain_to_place_on SNOW
>    temp_min_distance_group_placement 4
> }
>
> create_object TREE_F
> {
>    number_of_groups 3
> if LARGE_MAP
>    number_of_objects 17
> elseif HUGE_MAP
>    number_of_objects 23
> else
>    number_of_objects 12
> endif
>
>    group_variance 1
>      set_tight grouping
>    terrain_to_place_on GRASS_SNOW
>    temp_min_distance_group_placement 4
> }
> ```

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

Mended:

```rms
create_object TREE_F
{
   number_of_groups 3
if LARGE_MAP
   number_of_objects 17
elseif HUGE_MAP
   number_of_objects 23
else
   number_of_objects 12
endif

   group_variance 1
     set_tight_grouping
   terrain_to_place_on GRASS_SNOW
   temp_min_distance_group_placement 4
}
```

The rest is in order.

---

### 369

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <PLAYER_SETUP>
> random_placement
> ai_info_map_type CUSTOM 0 1 0
> behavior_version 1
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain WATER
>
> create_player_lands
> {
>   terrain_type LEAF_TYPE
>   land_percent rnd(80,100)
>   base_size 8
>   right_border 9
>   left_border 9
>   top_border 9
>   bottom_border 9
>   border_fuzziness 10
>   zone 1
>   clumping_factor 15
>   circle_radius 35 0
> }
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> // color correction here
> if AUTMUMN_BIOME color_correction CC_AUTUMN
> elseif JUNGLE_BIOME color_correction CC_JUNGLE
> elseif SAVANNAH_BIOME color_correction CC_DESERT
> elseif SNOWY_BIOME color_correction CC_WINTER
> endif
>
> /* fill with forests */
> create_terrain FOREST_A {
>   base_terrain LEAF_TYPE
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas
> }
>
> /* make clearnings */
> create_terrain LAND_A {
>   base_terrain FOREST_A
>   land_percent 8
>   number_of_clumps 12
>   set_scale_by_groups
>   spacing_to_other_terrain_types 6
> }
> create_terrain LAND_B {
>   base_terrain FOREST_A
>   land_percent 8
>   number_of_clumps 12
>   set_scale_by_groups
>   spacing_to_other_terrain_types 4
> }
> ```

**Vitruvius:** Wrong:

```rms
// color correction here
```

Right:

```rms
/* color correction here */
```

That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

---

### 370

> **They ask:** No error, and yet something is not as I wrote it.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain CONNECTION_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (128 * PLAYER_COUNT)
>     number_of_clumps (6 * PLAYER_COUNT)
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
>     terrain_cst BASE_TERRAIN 1
>     terrain_cost WATER_SHALLOW 2
>     terrain_cost WATER_MEDIUM 3
>     terrain_cost WATER_DEEP 4
>
>     terrain_size WATER_SHALLOW 1 0
>     terrain_size WATER_MEDIUM 1 0
>     terrain_size WATER_DEEP 1 0
>   }
> ```

**Vitruvius:** `terrain_cst` is no command; the name is `terrain_cost`. The game says nothing about it: it passes over the word, and the setting is lost.

Here it is as it should be:

```rms
create_connect_all_players_land
{
  replace_terrain WATER_SHALLOW SHALLOWS
  replace_terrain WATER_MEDIUM SHALLOWS
  replace_terrain WATER_DEEP SHALLOWS

  terrain_cost BASE_TERRAIN 1
  terrain_cost WATER_SHALLOW 2
  terrain_cost WATER_MEDIUM 3
  terrain_cost WATER_DEEP 4

  terrain_size WATER_SHALLOW 1 0
  terrain_size WATER_MEDIUM 1 0
  terrain_size WATER_DEEP 1 0
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `CONNECTION_TERRAIN`, `SPAWN_TERRAIN`, `BASE_TERRAIN` are defined in a part you did not send.

---

### 371

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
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
> #define GNR_CLASSICPRED
>
> #define GNR_FARGORIG_GIVE
> #define GNR_FARSORIG_GIVE
>
> #define GNR_FARGORIG_TYPE1
> #define GNR_FARSORIG_TYPE1
>
> #define GNR_HOMESTRAGGLE
> #define GNR_NORMALBIRDS
>
> #define GNR_ADDITIONALPRED
>
> #define GNR_MAPSTRAGGLE
>
> #define GNR_STANDARDFISH
>
> #include_drs GeneratingObjects.inc
>
> create_object HUNTABLE
> {
>    number_of_objects 4
>    number_of_groups 2
>    set_loose_grouping
>   set_tight_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    25
>    max_distance_to_players    35
>    min_distance_group_placement  5
> }
>
> /* BONUS ISLAND RESOURCES */
>
> create_object GOLD
> {
>   number_of_groups           2
>   number_of_objects          4
>   group_placement_radius     2
>   set_tight grouping
>   set_gaia_object_only
>   place_on_specific_land_id 20
>   max_distance_to_other_zones         3
>   actor_area 42
>   actor_area_radius 10
> }
> if ANTIQUITY_MODE
> create_object OYSTERS
> {
>   number_of_objects          2
>   set_place_for_every_player
>   number_of_groups 2
>   temp_min_distance_group_placement 15
>   set_gaia_object_only
>   actor_area_to_place_in 42
> }
> create_object OYSTERS
> {
>   number_of_objects          2
>   set_place_for_every_player
>   set_gaia_object_only
>   set_tight_grouping
>   find_closest
>   terrain_to_place_on BEACH
>   ignore_terrain_restrictions
> }
>
> /* ****************************************************** */
>
> <ELEVATION_GENERATION>
>
> #define GNRELEV_HEIGHT05
> #define GNRELEV_INTENSITY_H
> #define GNRELEV_LAY_A
>
> #include_drs GeneratingElevation.inc
>
> /* ****************************************************** */
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
> if PH_FROZEN
>   start_random
>   percent_chance 50
>   replace_terrain VODA  ICE
>   replace_terrain MED_WATER     ICE
>   replace_terrain DEEP_WATER    ICE
>   replace_terrain DLC_WATER4    ICE
>   replace_terrain ICY_SHORE    ICE
>   percent_chance 50
>   replace_terrain VODA  MELCINA
>   replace_terrain MED_WATER     MELCINA
>   replace_terrain DEEP_WATER    MELCINA
>   replace_terrain DLC_WATER4    MELCINA
> else
>   replace_terrain VODA  MELCINA
>   replace_terrain MED_WATER     MELCINA
>   replace_terrain DEEP_WATER    MELCINA
>   replace_terrain DLC_WATER4    MELCINA
> endif
>   terrain_cost    VODA  7
>   terrain_cost    MED_WATER     9
>   terrain_cost    DEEP_WATER    15
>   terrain_cost    DLC_WATER4    15
>   terrain_cost    BEACH         7
>   terrain_cost    ICY_SHORE  2
>   terrain_size    VODA  3       1
>   terrain_size    MED_WATER     3       1
>   terrain_size    DEEP_WATER    3       1
>   terrain_size    DLC_WATER4   3       1
>   terrain_size    ICY_SHORE  3       1
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

```rms
create_object HUNTABLE
{
   number_of_objects 4
   number_of_groups 2
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    25
   max_distance_to_players    35
   min_distance_group_placement  5
}
```

**2.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object GOLD
{
  number_of_groups           2
  number_of_objects          4
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 20
  max_distance_to_other_zones         3
  actor_area 42
  actor_area_radius 10
}
```

**3.** `if ANTIQUITY_MODE` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
if ANTIQUITY_MODE
create_object OYSTERS
{
  number_of_objects          2
  set_place_for_every_player
  number_of_groups 2
  temp_min_distance_group_placement 15
  set_gaia_object_only
  actor_area_to_place_in 42
}
create_object OYSTERS
{
  number_of_objects          2
  set_place_for_every_player
  set_gaia_object_only
  set_tight_grouping
  find_closest
  terrain_to_place_on BEACH
  ignore_terrain_restrictions
}
endif
```

**4.** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

```rms
create_connect_all_players_land
{
if PH_FROZEN
  start_random
  percent_chance 50
  replace_terrain VODA  ICE
  replace_terrain MED_WATER     ICE
  replace_terrain DEEP_WATER    ICE
  replace_terrain DLC_WATER4    ICE
  replace_terrain ICY_SHORE    ICE
  percent_chance 50
  replace_terrain VODA  MELCINA
  replace_terrain MED_WATER     MELCINA
  replace_terrain DEEP_WATER    MELCINA
  replace_terrain DLC_WATER4    MELCINA
  end_random
else
  replace_terrain VODA  MELCINA
  replace_terrain MED_WATER     MELCINA
  replace_terrain DEEP_WATER    MELCINA
  replace_terrain DLC_WATER4    MELCINA
endif
  terrain_cost    VODA  7
  terrain_cost    MED_WATER     9
  terrain_cost    DEEP_WATER    15
  terrain_cost    DLC_WATER4    15
  terrain_cost    BEACH         7
  terrain_cost    ICY_SHORE  2
  terrain_size    VODA  3       1
  terrain_size    MED_WATER     3       1
  terrain_size    DEEP_WATER    3       1
  terrain_size    DLC_WATER4   3       1
  terrain_size    ICY_SHORE  3       1
}
```

I found nothing else wrong in what you sent. I take for granted that `ICY_SHORE` is defined in a part you did not send.

---

### 372

> **They ask:** My comments seem to do things. Can that be?
>
> ```rms
> <LAND_GENERATION>
> /*MED_WATER smoother */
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
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   46  0  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   54  0  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   0  46  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   0  54  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   100  46  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   100  54  }
>
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   48  100  }
> create_land {  terrain_type MED_WATER  base_size 2  number_of_tiles 4  land_position   52  100  }
> ```

**Vitruvius:** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

So it should stand:

```rms
/* MED_WATER smoother */
```

I have read it, not played it: generate it once and look.

---

### 373

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <TERRAIN_GENERATION>
> /* PRIMARY PATCH */
>
> if DESERT_MAP
>    create_terrain DESERT
> {
>   base_terrain                   DIRT
>   number_of_clumps               12
>   spacing_to_other_terrain_types 0
>   land_percent                   8
>   set_scale_by_size
> }
> elseif ALPINE_MAP
> create_terrain GRASS3
> {
>   base_terrain                   GRASS2
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   6
>   set_scale_by_size
> }
> elseif FROZEN_MAP
> create_terrain GRASS_SNOW
> {
>   base_terrain                   SNOW
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   6
>   set_scale_by_size
> }
> elseif ASIAN_MAP
> create_terrain GRASS3
> {
>   base_terrain                   GRASS2
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   6
>   set_scale_by_size
> }
> else
> create_terrain DIRT
> {
>   base_terrain                   GRASS
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   9
>   set_scale_by_size
> }
> endif
> ```

**Vitruvius:** This piece is sound: every one of the 5 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 374

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <TERRAIN_GENERATION>
>
>   color_correction  CC_DESERT
>
> create_terrain SNOW
> {
>   base_terrain                   LEAVES
>   if LUDIKRIS_MAP
>   spacing_to_other_terrain_types 27
>   else
>   spacing_to_other_terrain_types 9
>   endif
>   land_percent                   100
>   number_of_clumps               100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain DEEP_WATER
> {
>   base_terrain                   SNOW
>   spacing_to_other_terrain_types 2
>   land_percent                   100
>   number_of_clumps               100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> const DRAGONFOREST 48
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

Here it is as it should be:

```rms
#const DRAGONFOREST 48
```

Everything else may stay as it is. Generate the map and see.

---

### 375

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <PLAYER_SETUP>
>   #include_drs includes/water_preset.inc
>   water_definition WATER_PRESET
>
>   direct_placement
>   ai_info_map_type MOUNTAIN_PASS 1 0
>
>   effect_amount GAIA_UPGRADE_UNIT TREE_AUTUMN_SNOW BUSH_SNOW 0
>
>   if CONFINED_SETUP
>     #const CONFINED_INCREASE 1.2
>   else
>     #const CONFINED_INCREASE = 1
>   endif
>
> <LAND_GENERATION>
>   base_terrain BASE_TERRAIN
>
>   create_land
>   {
>     terrain_type BASE_TERRAIN
>     land_percent 0
>     base_size 0
>     land_position 50 50
>     land_id 420
>   }
>
>   if 1_PLAYER_GAME
>     #define GENERATE_LAND_1
>   elseif 2_PLAYER_GAME
>     #define GENERATE_LAND_1
>     #define GENERATE_LAND_2
>   elseif 3_PLAYER_GAME
>     #define GENERATE_LAND_1
>     #define GENERATE_LAND_2
>     #define GENERATE_LAND_3
>   elseif 4_PLAYER_GAME
>     #define GENERATE_LAND_1
>     #define GENERATE_LAND_2
>     #define GENERATE_LAND_3
>     #define GENERATE_LAND_4
>   elseif 5_PLAYER_GAME
>     #define GENERATE_LAND_1
>     #define GENERATE_LAND_2
>     #define GENERATE_LAND_3
>     #define GENERATE_LAND_4
>     #define GENERATE_LAND_5
>   elseif 6_PLAYER_GAME
>     #define GENERATE_LAND_1
>     #define GENERATE_LAND_2
>     #define GENERATE_LAND_3
>     #define GENERATE_LAND_4
>     #define GENERATE_LAND_5
>     #define GENERATE_LAND_6
>   elseif 7_PLAYER_GAME
>     #define GENERATE_LAND_1
>     #define GENERATE_LAND_2
>     #define GENERATE_LAND_3
>     #define GENERATE_LAND_4
>     #define GENERATE_LAND_5
>     #define GENERATE_LAND_6
>     #define GENERATE_LAND_7
>   elseif 8_PLAYER_GAME
>     #define GENERATE_LAND_1
>     #define GENERATE_LAND_2
>     #define GENERATE_LAND_3
>     #define GENERATE_LAND_4
>     #define GENERATE_LAND_5
>     #define GENERATE_LAND_6
>     #define GENERATE_LAND_7
>     #define GENERATE_LAND_8
>   endif
>
>   if GENERATE_LAND_1
>     create_land
>     {
>       terrain_type BASE_TERRAIN
>       number_of_tiles 0
>       base_size 0
>       land_position rnd(15,85) rnd(15,85)
>       assign_to AT_TEAM -10 0 0
>     }
>   endif
>
>   if GENERATE_LAND_2
>     create_land
>     {
>       terrain_type BASE_TERRAIN
>       number_of_tiles 0
>       base_size 0
>       land_position rnd(15,85) rnd(15,85)
>       assign_to AT_TEAM -10 0 0
>     }
>   endif
>
>   if GENERATE_LAND_3
>     create_land
>     {
>       terrain_type BASE_TERRAIN
>       number_of_tiles 0
>       base_size 0
>       land_position rnd(15,85) rnd(15,85)
>       assign_to AT_TEAM -10 0 0
>     }
>   endif
> ```

**Vitruvius:** Wrong:

```rms
#const CONFINED_INCREASE = 1
```

Right:

```rms
#const CONFINED_INCREASE 1
```

`#const` takes no `=`. Only spaces stand between the name and its number.

---

### 376

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> /*far fish */
> create_object PLANT {
>   number_of_objects 2
>   Set_Place_For_Every_Player
>   terrain_to_place_on MED_WATER
>   find_closest
>   set_gaia_object_only
>   second_object SALMON
>   temp_min_distance_group_placement 2
> }
>
> if REGICIDE
>   create_object VILLAGER {
>     number_of_objects 7
>     set_place_for_every_player
>     min_distance_to_players 7
>     max_distance_to_players 6
>     set_circular_placement
>   }
>   create_object CASTLE {
>     set_place_for_every_player
>     min_distance_to_players 10
>     max_distance_to_players 10
>     set_circular_placement
>     min_distance_group_placement 2
>     avoid_actor_area 1
>   }
> endif
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

```rms
/* far fish */
```

**2.** Commands are written in small letters only. `Set_Place_For_Every_Player` is not the same word as `set_place_for_every_player`, so the game does not know it.

```rms
create_object PLANT {
  number_of_objects 2
  set_place_for_every_player
  terrain_to_place_on MED_WATER
  find_closest
  set_gaia_object_only
  second_object SALMON
  temp_min_distance_group_placement 2
}
```

**3.** In `create_object VILLAGER` the least distance, 7, is greater than the greatest, 6. The game finds no such place and lays nothing, without a word.

```rms
create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
  set_circular_placement
}
```

Nothing else here troubles me. Try it in the game.

---

### 377

> **They ask:** I want 1 to 3 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> #define GNR_STARTGOLD744CL
> #define GNR_SPLITSTARTGOLDS
>
> #define GNR_STARTINGSTONE
> #define GNR_STARTSTONE54CL
> #define GNR_SPLITSTARTSTONES
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES_ONE /* one boar only with 2x4 ibexes */
>
> #define GNR_SPECIFICKER
>
> /* 6ker on grass */
>
> if INFINITE_RESOURCES
> elseif DEATH_MATCH
> else
>
> create_object KERICEK
> {
>   number_of_objects          6
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   max_distance_to_players    60
>   find_closest
>     if EMPIRE_WARS
>   actor_area 14
>   actor_area_radius 1
>     else
>   actor_area 14
>   actor_area_radius 4
>   min_distance_group_placement 2
>     endif
>   terrain_to_place_on DLC_DRYGRASS
> }
>
> endif
>
> #include_drs GeneratingObjects.inc
>
> if EMPIRE_WARS
>
> create_object BLANKOBJECT
> {
>   set_place_for_every_player
>   number_of_objects 1
>   second_object LUMBER_CAMP
>   place_on_forest_zone 0
>   find_closest
>   actor_area 8
>   actor_area_radius 4
>   avoid_actor_area 94
>   avoid_actor_area 40
>  }
>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   number_of_objects 4
>   actor_area_to_place_in 8
>   actor_area 71
>   actor_area_radius 3
>   avoid_forest_zone 0
>   force_placement
>  }
>
> create_object BLANKOBJECT
> {
>   set_place_for_every_player
>   number_of_objects 1
>   place_on_forest_zone 0
>   find_closest
>   actor_area 9
>   actor_area_radius 4
>   second_object LUMBER_CAMP
>   avoid_actor_area 8
>   avoid_actor_area 94
>   avoid_actor_area 40
>  }
>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   number_of_objects 4  /* increased from 3 */
>   actor_area_to_place_in 9
>   actor_area 72
>   actor_area_radius 3
>   avoid_forest_zone 0
>   force_placement
>  }
>
> create_object BLANKOBJECT
> {
>   set_place_for_every_player
>   number_of_objects rnd(1, 3)
>   place_on_forest_zone 0
>   avoid_actor_area 8
>   avoid_actor_area 9
>   avoid_actor_area 94
>   avoid_actor_area 40
>   find_closest
>   actor_area 99
>   actor_area_radius 4
>   second_object LUMBER_CAMP
>  }
>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   number_of_objects 4
>   actor_area_to_place_in 99
>   actor_area 73
>   actor_area_radius 3
>   avoid_forest_zone 0
>   force_placement
>  }
>
> endif
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

The piece mended:

```rms
create_object BLANKOBJECT
{
  set_place_for_every_player
  number_of_objects rnd(1,3)
  place_on_forest_zone 0
  avoid_actor_area 8
  avoid_actor_area 9
  avoid_actor_area 94
  avoid_actor_area 40
  find_closest
  actor_area 99
  actor_area_radius 4
  second_object LUMBER_CAMP
 }
```

I have read it, not played it: generate it once and look.

---

### 378

> **They ask:** What is wrong in this part of my map?
>
> > *[Map of 3,176 characters, whole in the lesson itself.]*

**Vitruvius:** `set_gaia_object_only` is missing. No player can own BOAR, so `set_place_for_every_player` needs it beside it, or nothing is placed.

Here it is as it should be:

```rms
create_object BOAR
{
  number_of_objects        1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      16
  max_distance_to_players      22
}
```

The rest is in order.

---

### 379

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <LAND_GENERATION>
> base_terrain VODA
>
> create_player_lands
> {
>   terrain_type                     LAYER_A
>   land_percent                     95
>   base_size                        11
> start_random
>   percent_chance 50
>     left_border                    8
>     right_border                   8
>     top_border                     8
>     bottom_border                  8
> #define RIVERAROUND
>   percent_chance 50
> border_fuzziness                   7
> other_zone_avoidance_distance      5
> clumping_factor                    15
> }
>
> if RIVERAROUND
> else
> enable_waves 0
>
> // BONUS ISLAND
>
> create_land
> {
>     terrain_type                     LAYER_A
>   land_percent                     1
>   number_of_tiles 400
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          20
>   left_border                      25
>   right_border                     25
>   top_border                       25
>   bottom_border                    25
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

```rms
create_player_lands
{
  terrain_type                     LAYER_A
  land_percent                     95
  base_size                        11
start_random
  percent_chance 50
    left_border                    8
    right_border                   8
    top_border                     8
    bottom_border                  8
#define RIVERAROUND
  percent_chance 50
end_random
border_fuzziness                   7
other_zone_avoidance_distance      5
clumping_factor                    15
}
```

**2.** `if RIVERAROUND` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
if RIVERAROUND
else
enable_waves 0
endif
```

**3.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* BONUS ISLAND */
```

**4.** `land_percent` and `number_of_tiles` exclude each other, and `create_land` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_land
{
    terrain_type                     LAYER_A
  land_percent                     1
  border_fuzziness                 10
  other_zone_avoidance_distance    7
  land_id                          20
  left_border                      25
  right_border                     25
  top_border                       25
  bottom_border                    25
}
```

Nothing else here troubles me. Try it in the game.

---

### 380

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain DIRT
>
> create_player_lands
> {
>   terrain_type  DIRT
>   land_percent                     30
>   base_size                        14
>   border_fuzziness                 15
>   clumping_factor                  15
>   other_zone_avoidance_distance    10
> }
>
> create_land
> {
>   terrain_type                   PALM_DESERT
>   land_percent                   3
>   right_border                   54
>   left_border                    24
>   top_border                     54
>   bottom_border                  24
>   border_fuzziness               15
>   other_zone_avoidance_distance  0
> }
> clumping_factor                15
> ```

**Vitruvius:** `clumping_factor                15` stands below the `}` of `create_land`, outside every block, and there it means nothing. It belongs inside.

Here it is as it should be:

```rms
create_land
{
  terrain_type                   PALM_DESERT
  land_percent                   3
  right_border                   54
  left_border                    24
  top_border                     54
  bottom_border                  24
  border_fuzziness               15
  other_zone_avoidance_distance  0
  clumping_factor                15
}
```

I found nothing else wrong in what you sent.

---

### 381

> **They ask:** One line here does nothing. Which?
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   1  49  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   1  51  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   1  53  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   1  55  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   1  57  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   1  59  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   2  60  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   2  62  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   2  64  clumpign_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   2  65  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   2  67  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   3  68  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   3  70  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   4  71  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   5  73  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   5  74  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   6  75  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   7  77  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   8  78  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   9  80  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   10  81  clumping_factor 40 }
> ```

**Vitruvius:** In `create_land` the word `clumpign_factor` is misspelt. It should be `clumping_factor`. There is no error message for this, so the line simply does nothing.

Here it is as it should be:

```rms
create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   2  64  clumping_factor 40 }
```

Nothing else here troubles me. Try it in the game.

---

### 382

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRAVEL_DEFAULT { base_terrain DLC_ROCK Land_Percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 1 height_limits 3 3 terrain_mask 0 }
>
> create_terrain GRASS { base_terrain DLC_ROCK land_percent 1000 spacing_to_other_terrain_types 1 height_limits 0 0 terrain_mask 2 }
> create_terrain GRASS { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 1 height_limits 0 0 terrain_mask 2 }
> create_terrain GRASS { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 1 height_limits 0 0 terrain_mask 2 }
> create_terrain GRASS { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 1 height_limits 0 0 terrain_mask 2 }
> create_terrain GRASS { base_terrain DLC_ORCK land_percent 100 spacing_to_other_terrain_types 1 height_limits 0 0 terrain_mask 2 }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** Commands are written in small letters only. `Land_Percent` is not the same word as `land_percent`, so the game does not know it.

```rms
create_terrain GRAVEL_DEFAULT { base_terrain DLC_ROCK land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 1 height_limits 3 3 terrain_mask 0 }
```

**2.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain GRASS { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 1 height_limits 0 0 terrain_mask 2 }
```

**3.** `DLC_ORCK` is a slip for `DLC_ROCK`. Names must be right to the last letter, and the game gives no warning.

```rms
create_terrain GRASS { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 1 height_limits 0 0 terrain_mask 2 }
```

The rest is in order.

---

[Next page](wounds_v1_14.md)
