# Bug and cure: real maps, broken and mended, page 27 of 34

### 767

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <PLAYER_SETUP>
>   #include_drs includes/preliminaries.inc
>   #include_drs includes/gaia_civilisation.inc
>
>   #define WATER_POND
>   #include_drs includes/water_preset.inc
>   water_definition WATER_PRESET
>
>   random_placement
>   ai_info_map_type ARABIA 0 0
>
>   if CONFINED_SETUP
>     #const CONFINED_INCREASE 1.2
>   else
>     const CONFINED_INCREASE 1
>   endif
>
> <LAND_GENERATION>
>   base_terrain RESTRICTIVE_TERRAIN
>
>   create_land
>   {
>     terrain_type MIDDLE_TERRAIN
>     land_percent 100
>     base_size 10
>
>     if LUDIKRIS_MAP
>       left_border 17
>       right_border 17
>       top_border 17
>       bottom_border 17
>     else
>       left_border 20
>       right_border 20
>       top_border 20
>       bottom_border 20
>     endif
>
>     land_position 50 50
>     other_zone_avoidance_distance 1
>     zone 100
>     base_elevation 4
>     land_id 420
>   }
>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 512
>     base_size 9
>     clumping_factor 15
>     top_border 8
>     left_border 8
>     right_border 8
>     bottom_border 8
>     base_elevation 2
>     other_zone_avoidance_distance 1
>
>     if MAPSIZE_MINI
>       circle_radius 27 0
>     elseif MAPSIZE_TINY
>       circle_radius 28 0
>     elseif MAPSIZE_SMALL
>       circle_radius 28 0
>     elseif MAPSIZE_MEDIUM
>       circle_radius 29 0
>     elseif MAPSIZE_NORMAL
>       circle_radius 30 0
>     elseif MAPSIZE_LARGE
>       circle_radius 31 0
>     elseif MAPSIZE_HUGE
>       circle_radius 32 0
>     elseif MAPSIZE_GIANT
>       circle_radius 32 0
>     elseif MAPSIZE_MASSIVE
>       circle_radius 32 0
>     elseif MAPSIZE_ENORMOUS
>       circle_radius 32 0
>     elseif MAPSIZE_COLOSSAL
>       circle_radius 32 0
>     elseif MAPSIZE_INCREDIBLE
>       circle_radius 32 0
>     elseif MAPSIZE_MONSTROUS
>       circle_radius 32 0
>     elseif MAPSIZE_LUDICROUS
>       circle_radius 35 0
>   }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

```rms
#const CONFINED_INCREASE 1
```

**2.** The `endif` that belongs to `if MAPSIZE_MINI` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
create_player_lands
{
  terrain_type SPAWN_TERRAIN
  number_of_tiles 512
  base_size 9
  clumping_factor 15
  top_border 8
  left_border 8
  right_border 8
  bottom_border 8
  base_elevation 2
  other_zone_avoidance_distance 1

  if MAPSIZE_MINI
    circle_radius 27 0
  elseif MAPSIZE_TINY
    circle_radius 28 0
  elseif MAPSIZE_SMALL
    circle_radius 28 0
  elseif MAPSIZE_MEDIUM
    circle_radius 29 0
  elseif MAPSIZE_NORMAL
    circle_radius 30 0
  elseif MAPSIZE_LARGE
    circle_radius 31 0
  elseif MAPSIZE_HUGE
    circle_radius 32 0
  elseif MAPSIZE_GIANT
    circle_radius 32 0
  elseif MAPSIZE_MASSIVE
    circle_radius 32 0
  elseif MAPSIZE_ENORMOUS
    circle_radius 32 0
  elseif MAPSIZE_COLOSSAL
    circle_radius 32 0
  elseif MAPSIZE_INCREDIBLE
    circle_radius 32 0
  elseif MAPSIZE_MONSTROUS
    circle_radius 32 0
  elseif MAPSIZE_LUDICROUS
    circle_radius 35 0
  endif
}
```

I found nothing else wrong in what you sent. I take for granted that `RESTRICTIVE_TERRAIN`, `MIDDLE_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 768

> **They ask:** I think I mistyped a name somewhere.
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
> }
>
>    create_terrain LAYER_B
> {
>    base_terrain DSERT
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

**Vitruvius:** `DSERT` is a slip for `DESERT`. Names must be right to the last letter, and the game gives no warning.

Here it is as it should be:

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

### 769

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects 3
>     number_of_groups 9320
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   min_distance_to_players 35
>   set_circular_placement
>   temp_min_distance_group_placement 31
>   avoid_forest_zone 1
>   terrain_to_place_on DIRT3
>   layer_to_place_on DIRT_MUD
> }
>
> create_object STONE {
>   number_of_objects 2
>     number_of_groups 9320
>     group_placement_radius 2
>     set_tight grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   min_distance_to_players 35
>   set_circular_placement
>   temp_min_distance_group_placement 34
>   avoid_forest_zone 1
>   terrain_to_place_on DIRT3
>   layer_to_place_on DIRT_MUD
> }
>
> if TINY_MAP
> else
>   /* extra animals  */
>   create_object SHEEP {
>     number_of_groups 9320
>     set_gaia_object_only
>     number_of_objects 2
>     temp_min_distance_group_placement 70
>     min_distance_to_players 40
>     set_circular_placement
>     avoid_forest_zone 1
>   }
>   create_object DEER {
>     number_of_groups 9320
>     number_of_objects 3
>     set_gaia_object_only
>     temp_min_distance_group_placement 60
>     min_distance_to_players 40
>     set_circular_placement
>     avoid_forest_zone 1
>   }
>   create_object BOAR {
>     number_of_groups 9320
>     set_gaia_object_only
>     number_of_objects 2
>     temp_min_distance_group_placement 80
>     min_distance_to_players 40
>     set_circular_placement
>     avoid_forest_zone 1
>   }
> endif
>
> /* scattered bears */
> create_object DLC_BEAR {
>   number_of_groups 9320
>   set_loose_grouping
>   number_of_objects 1
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 60
>   avoid_forest_zone 1
>   min_distance_to_players 40
>   set_circular_placement
> }
>
> /* birds */
> create_object FALCON {
>   number_of_objects 4
>   set_scaling_to_map_size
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

### 770

> **They ask:** The word is spelled right, I checked it, and still it does nothing.
>
> > *[Map of 3,218 characters, whole in the lesson itself.]*

**Vitruvius:** `Land_Position` has capitals, and this language tells large letters from small ones. Commands are written small: `land_position`.

Mended:

```rms
create_land {
  terrain_type DESERT
  if TINY_MAP land_percent 5
  elseif SMALL_MAP land_percent 5
  else land_percent 4
  endif
  base_size 12
  land_position 30 70
  right_border 50
  top_border 50
  left_border 10
  bottom_border 10
  border_fuzziness 5
  clumping_factor 5
  zone 1
  other_zone_avoidance_distance 6
  if ASSIGN_LAND_7
    if BALANCED_TEAMS
      if T1_UP
        if TEAM_POSITIONS assign_to AT_COLOR 4 0 0
        else assign_to AT_TEAM 2 0 0
        endif
      elseif T1_DOWN
        if TEAM_POSITIONS assign_to AT_COLOR 3 0 0
        else assign_to AT_TEAM 1 0 0
        endif
      endif
    else assign_to AT_TEAM -10 0 0
    endif
  endif
}
```

The rest is in order.

---

### 771

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> // NEAR GOLD
>
> create_object GOLD
> {
>   number_of_objects          7
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    16
>   max_distance_to_players    12
>   min_distance_group_placement  3
>   max_distance_to_other_zones  7
> }
>
> /* MEDIUM GOLD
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

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* NEAR GOLD */
```

**2.** `GOLD` must lie at least 16 tiles from the players and at most 12. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object GOLD
{
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    12
  max_distance_to_players    16
  min_distance_group_placement  3
  max_distance_to_other_zones  7
}
```

**3.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* MEDIUM GOLD */
```

**4.** For things that belong to nobody, such as GOLD, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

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

Everything else may stay as it is. Generate the map and see.

---

### 772

> **They ask:** I get the wrong case on some settings.
>
> ```rms
> <TERRAIN_GENERATION>
> if DESERT_MAP
>    create_terrain FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> else if FROZEN_MAP
>    create_terrain PINE_FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> else
>    create_terrain PALM_DESERT
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 1
>   land_percent                 1
>   number_of_clumps             3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> endif
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Here it is as it should be:

```rms
if DESERT_MAP
   create_terrain FOREST
{
  base_terrain                   GRASS
  spacing_to_other_terrain_types 1
  land_percent                   1
  number_of_clumps               3
  set_avoid_player_start_areas
  set_scale_by_groups
}
elseif FROZEN_MAP
   create_terrain PINE_FOREST
{
  base_terrain                   GRASS
  spacing_to_other_terrain_types 1
  land_percent                   1
  number_of_clumps               3
  set_avoid_player_start_areas
  set_scale_by_groups
}
else
   create_terrain PALM_DESERT
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 1
  land_percent                 1
  number_of_clumps             3
  set_avoid_player_start_areas
  set_scale_by_groups
}
endif
```

The rest is in order.

---

### 773

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain MED_WATER
>
> create_player_lands
> {
> terrain_type GRASS
> land_percent 15
> base_size 14
> other_zone_avoidance_distance 16
> }
>
> <TERRAIN_GENERATION>
>
> create_terrain GRASS2
> {
> base_terrain MED_WATER
> number_of_clumps 8
> spacing_to_other_terrain_types 1
> land_percent 100
> }
>
> /* PRIMARY FOREST */
>
> create_terrain FOREST
> {
>   base_terrain GRASS2
>   spacing_to_other_terrain_types 5
>   land_percent 16
>   number_of_clumps 10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PRIMARY PATCH */
>
> create_terrain GRASS3
> {
>   base_terrain GRASS
>   number_of_clumps 16
>   spacing_to_other_terrain_types 1
>   land_percent 4
>   set_scale_by_size
> }
>
> /* SECONDARY FOREST */
>
> create_terrain FOREST
> {
>   base_terrain GRASS2
>   spacing_to_other_terrain_types 3
>   land_percent 1
>   number_of_clumps 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* SECONDARY PATCH */
>
> create_terrain DIRT
> {
>   base_terrain GRASS2
>   number_of_clumps 24
>   spacing_to_other_terrain_types 1
>   land_percent 2
>   set_scale_by_size
> }
>
> create_terrain GRASS
> {
>   base_terrain GRASS2
>   number_of_clumps 12
>   spacing_to_other_terrain_types 1
>   land_percent 1
>   set_scale_by_size
> }
>
> create_terrain DIRT
> {
>   base_terrain GRASS
>   number_of_clumps 12
>   spacing_to_other_terrain_types 1
>   land_percent 1
>   set_scale_by_size
> }
>
> /* TERTIARY PATCH */
>
> create_terrain DIRT3
> {
>   base_terrain GRASS2
>   number_of_clumps 30
>   spacing_to_other_terrain_types 1
>   land_percent 2
>   set_scale_by_size
> } #define STANDARD_RESOURCES
> if TINY_MAP #define TEAM_RANDOM
> elseif SMALL_MAP #define TEAM_RANDOM
> endif
>  #define TEAM_RANDOM
>
> /* ****************************************************** */
>
> <OBJECTS_GENERATION> #define TCMODE
> ```

**Vitruvius:** This piece is sound: every one of the 9 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 774

> **They ask:** I tidied up my conditions, and now half the map is missing.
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
> endif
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

**Vitruvius:** The `endif` that belongs to `if AUTUMN` is gone. Each `if` needs one, however many `elseif` stand between.

Mended:

```rms
if AUTUMN
create_terrain    LEAVES
{
  base_terrain    GRASS2
  land_percent    10
  number_of_clumps  90
  set_scale_by_groups
}
endif
```

The rest is in order.

---

### 775

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object ELITE_SKIRMISHER {
>   number_of_objects 12
>   place_on_specific_land_id 2
>   find_closest
>   max_distance_to_players 8
>   set_circular_placement
>   set_gaia_object_only
>   set_gaia_unconvertible
>   temp_min_distance_group_placement 2
>   avoid_forest_zone 2
> }
>
> /*scattered stuff */
>
> create_object DOCK {
>   number_of_objects 9320
>   min_distance_to_players 12
>   set_gaia_object_only
>   temp_min_distance_group_placement 10
>   min_distance_group_placement 2
> }
>
> create_object NEW_TRADE_WORKSHOP {
>   number_of_objects 9320
>   min_distance_to_players 20
>   avoid_actor_area 1020
>   avoid_forest_zone 1
>   max_distance_to_other_zones 3
>   set_gaia_object_only
>   temp_min_distance_group_placement 34
>   min_distance_group_placement 4
> }
> ```

**Vitruvius:** Wrong:

```rms
/*scattered stuff */
```

Right:

```rms
/* scattered stuff */
```

Between `/*` and the first word a space is missing. Without it this is no remark to the game.

---

### 776

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <PLAYER_SETUP>
> random_placement
>
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands
> {
>   land_id 8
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
>   top_border 32
>   bottom_border 32
>   right_border 32
> }
> left_border 32
>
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
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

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

**2.** The block of `create_land` is closed one line too early, and `left_border 32` is left outside. A setting counts only between the braces.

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

**3.** `create_elevation 2` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

```rms
<ELEVATION_GENERATION>
create_elevation 2
{
  base_terrain GRASS
  number_of_tiles 1250
  number_of_clumps 24
  set_scale_by_groups
}
```

I found nothing else wrong in what you sent.

---

### 777

> **They ask:** Read this and tell me what the game will stumble over.
>
> > *[Map of 3,328 characters, whole in the lesson itself.]*

**Vitruvius:** `land_percent 200` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 2; look whether that is what you wanted.

Put this in its place:

```rms
create_terrain DIRT3
{
  base_terrain      FOREST
  spacing_to_other_terrain_types  26
  land_percent      2
  number_of_clumps      20
  clumping_factor      25
}
```

Nothing else here troubles me. Try it in the game.

---

### 778

> **They ask:** The STONE near each town is missing.
>
> > *[Map of 3,323 characters, whole in the lesson itself.]*

**Vitruvius:** `set_gaia_object_only` is missing. No player can own STONE, so `set_place_for_every_player` needs it beside it, or nothing is placed.

Put this in its place:

```rms
create_object STONE
{
   number_of_objects 3  /* starting stone reduced to 43 from 54 to compensate */
   number_of_groups 1
   set_tight_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    14
   max_distance_to_other_zones 5
   min_distance_group_placement 12
   avoid_forest_zone 2
   avoid_actor_area 66
}
```

I have read it, not played it: generate it once and look.

---

### 779

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> /* scattered stragglers */
> create_object DLC_DRAGONTREE {
>   terrain_to_place_on DLC_DRYGRASS
>   Number_Of_Objects 20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
> }
>
> /* fish */
> create_object MARLIN1 {
>   number_of_objects 9999
>   place_on_specific_land_id 2
>   if LUDIKRIS_MAP max_distance_to_players 40
>   else      max_distance_to_players 10
>   endif
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 5
> }
>
> create_object SALMON {
>   number_of_objects 9999
>   place_on_specific_land_id 2
>   if LUDIKRIS_MAP max_distance_to_players 43
>   else      max_distance_to_players 13
>   endif
>   set_gaia_object_only
>   temp_min_distance_group_placement 3
> }
>
> /* birds*/
> create_object DLC_STORK {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> ´
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** Commands are written in small letters only. `Number_Of_Objects` is not the same word as `number_of_objects`, so the game does not know it.

```rms
create_object DLC_DRAGONTREE {
  terrain_to_place_on DLC_DRYGRASS
  number_of_objects 20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 1
}
```

**2.** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

```rms
/* birds */
```

Nothing else here troubles me. Try it in the game.

---

### 780

> **They ask:** Did I define this rightly?
>
> ```rms
> <PLAYER_SETUP>
>   #include_drs includes/preliminaries.inc
>   #include_drs includes/gaia_civilisation.inc
>
>   #define WATER_POND
>   #include_drs includes/water_preset.inc
>   water_definition WATER_PRESET
>
>   random_placement
>   ai_info_map_type ARABIA 0 0
>
>   effect_amount GAIA_SET_ATTRIBUTE ROCK_A ATTR_OCCLUSION_MODE 2
>   effect_amount GAIA_SET_ATTRIBUTE ROCK_B ATTR_OCCLUSION_MODE 2
>
>   if CONFINED_SETUP
>     #const CONFINED_INCREASE 1.2
>   else
>     const CONFINED_INCREASE 1
>   endif
>
> <LAND_GENERATION>
>   base_terrain BARRIER_TERRAIN
>
>   create_land
>   {
>     terrain_type BARRIER_TERRAIN
>     number_of_tiles 1024
>     base_size 12
>     set_circular_base
>     land_conformity 50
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
>     if MAPSIZE_MINI
>       circle_radius 33 0
>     elseif MAPSIZE_TINY
>       circle_radius 30 0
>     elseif MAPSIZE_SMALL
>       circle_radius 34 1
>     elseif MAPSIZE_MEDIUM
>       circle_radius 35 2
>     elseif MAPSIZE_NORMAL
>       circle_radius 36 3
>     elseif MAPSIZE_LARGE
>       circle_radius 37 4
>     elseif MAPSIZE_HUGE
>       circle_radius 38 5
>     elseif MAPSIZE_GIANT
>       circle_radius 39 6
>     elseif MAPSIZE_MASSIVE
>       circle_radius 39 6
>     elseif MAPSIZE_ENORMOUS
>       circle_radius 39 6
>     elseif MAPSIZE_COLOSSAL
>       circle_radius 39 6
>     elseif MAPSIZE_INCREDIBLE
>       circle_radius 39 6
>     elseif MAPSIZE_MONSTROUS
>       circle_radius 39 6
>     elseif MAPSIZE_LUDICROUS
>       circle_radius 39 6
>     endif
>   }
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

So it should stand:

```rms
#const CONFINED_INCREASE 1
```

I found nothing else wrong in what you sent. I take for granted that `ROCK_B`, `BARRIER_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 781

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> > *[Map of 3,534 characters, whole in the lesson itself.]*

**Vitruvius:** You give the size of `create_land` twice, once in percent and once in tiles. Only one of them may stand there.

Here it is as it should be:

```rms
create_land
{
    terrain_type                     LAYER_C
  land_percent                     1
  border_fuzziness                 10
  other_zone_avoidance_distance    7
  land_id                          22
  left_border                      25
  right_border                     25
  top_border                       25
  bottom_border                    25
}
```

Nothing else here troubles me. Try it in the game.

---

### 782

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain MARKET_PLACEHOLDER
>   {
>     base_terrain MARKET_TERRAIN
>     land_percnet 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain MARKET_TERRAIN
>     number_of_tiles 128
>     number_of_clumps 128
>     set_scale_by_groups
>
>   create_terrain MARKET_TERRAIN
>   {
>     base_terrain MARKET_PLACEHOLDER
>     land_percent 100
>     number_of_clumps 512
>   }
>
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 32
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 4
>   }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** In `create_terrain MARKET_PLACEHOLDER` the word `land_percnet` is misspelt. It should be `land_percent`. There is no error message for this, so the line simply does nothing.

```rms
create_terrain MARKET_PLACEHOLDER
{
  base_terrain MARKET_TERRAIN
  land_percent 100
  number_of_clumps 512
  spacing_to_other_terrain_types 2
}
```

**2.** A `}` has been lost at the end of `create_terrain BASE_TERRAIN`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_terrain BASE_TERRAIN
{
  base_terrain MARKET_TERRAIN
  number_of_tiles 128
  number_of_clumps 128
  set_scale_by_groups
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `MARKET_PLACEHOLDER`, `MARKET_TERRAIN`, `BASE_TERRAIN`, `BASE_FOREST` are defined in a part you did not send.

---

### 783

> **They ask:** check this please
>
> ```rms
> <PLAYER_SETUP>
>   effect_amount SET_ATTRIBUTE MEADOW_REVEALER ATTR_LINE_OF_SIGHT 12
>   effect_amount SET_ATTRIBUTE MEADOW_REVEALER ATTR_HITPOINTS 0
>
> <LAND_GENERATION>
>   base_terrain BASE_TERRAIN
>   enable_waves 0
>
>   create_land
>   {
>     terrain_type MIDDLE_TERRAIN
>     land_percent 100
>     base_size 2
>     top_border 44
>     left_border 44
>     right_border 44
>     bottom_border 44
>     land_position 50 50
>     land_id 420
>   }
>
>   create_player_lands
>   {
>     terrain_type MEADOW_TERRAIN
>
>     if LARGE_MAP
>       number_of_tiles 292
>     elseif HUGE_MAP
>       number_of_tiles 284
>     elseif LUDIKRIS_MAP
>       number_of_tiles 1024
>     else
>       number_of_tiles 300
>     endif
>
>     if LUDIKRIS_MAP
>       base_size 12
>     else
>       base_size 6
>     endif
>
>     clumping_factor 15
>
>     if LARGE_MAP
>       other_zone_avoidance_distance 15
>     elseif HUGE_MAP
>       other_zone_avoidance_distance 14
>     else
>       other_zone_avoidance_distance 16
>     endif
>
>     base_elevation 4
>     land_id 500
>     zone 1
>   }
>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>
>     if LARGE_MAP
>       number_of_tiles 224
>     elseif HUGE_MAP
>       number_of_tiles 216
>     else
>       number_of_tiles 232
>     endif
>
>     base_size 5
>     clumping_factor 15
>
>     if LARGE_MAP
>       other_zone_avoidance_distance 15
>     elseif HUGE_MAP
>       other_zone_avoidance_distance 14
>     else
>       other_zone_avoidance_distance 16
>     endif
>
>     base_elevation 6
>     zone 3
>
>     if TINY_MAP
>       circle_radius 32 0
>     elseif SMALL_MAP
>       circle_radius 32 0
>     elseif MEDIUM_MAP
>       circle_radius 33 0
>     elseif LARGE_MAP
>       circle_radius 35 0
>     elseif HUGE_MAP
>       circle_radius 36 0
>     else if GIGANTIC_MAP
>       circle_radius 37 0
>     elseif LUDIKRIS_MAP
>       circle_radius 38 0
>     endif
>   }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

So it should stand:

```rms
create_player_lands
{
  terrain_type SPAWN_TERRAIN

  if LARGE_MAP
    number_of_tiles 224
  elseif HUGE_MAP
    number_of_tiles 216
  else
    number_of_tiles 232
  endif

  base_size 5
  clumping_factor 15

  if LARGE_MAP
    other_zone_avoidance_distance 15
  elseif HUGE_MAP
    other_zone_avoidance_distance 14
  else
    other_zone_avoidance_distance 16
  endif

  base_elevation 6
  zone 3

  if TINY_MAP
    circle_radius 32 0
  elseif SMALL_MAP
    circle_radius 32 0
  elseif MEDIUM_MAP
    circle_radius 33 0
  elseif LARGE_MAP
    circle_radius 35 0
  elseif HUGE_MAP
    circle_radius 36 0
  elseif GIGANTIC_MAP
    circle_radius 37 0
  elseif LUDIKRIS_MAP
    circle_radius 38 0
  endif
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `MEADOW_REVEALER`, `BASE_TERRAIN`, `MIDDLE_TERRAIN`, `MEADOW_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 784

> **They ask:** Please check this before I share the map.
>
> ```rms
> <OBJECTS_GENERATION>
> /* penguin party time! */
> create_object DLC_PENGUIN {
>   number_of_objects 9320
>   set_scaling_to_map_size
>   set_gaia_object_only
>   set_gaia_unconvertible
>   min_distance_to_players 12
>   temp_min_distance_group_placement 2
> }
>
> /* fish */
> create_object SHORE_FISH
> {
>   number_of_objects  9320
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on WATER
>   min_distance_group_placement 3
>   temp_min_distance_group_placement  4
> }
> create_object SALMON
> {
>   number_of_objects  9320
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on MED_WATER
>   min_distance_group_placement 4
>   temp_min_distance_group_placement  6
> }
> create_object TUNA
> {
>   number_of_objects  9320
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DEEP_WATER
>   min_distance_group_placement 6
>   temp_min_distance_group_placement  8
> }
> create_object MARLIN1
> {
>   number_of_objects  9320
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DLC_WATER4
>   min_distance_group_placement 8
>   temp_min_distance_group_placement  12
> }
> create_object MARLIN2
> {
>   number_of_objects  9320
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DLC_WATER4
>   min_distance_group_placement 8
>   temp_min_distance_group_placement  12
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 6 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 785

> **They ask:** I deleted a number by mistake, I think. Where?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain SHALLOW
> {
> base_terrain DESERT
> land_percent 100
> number_of_clumps  100
> height_limits 0 0
> spacing_to_other_terrain_types 1
> }
>
> create_terrain SHALLOW
> {
> base_terrain DESERT
> land_percent 100
> number_of_clumps  100
> height_limits 0 0
> spacing_to_other_terrain_types 1
> }
> if TINY_MAP
> create_terrain FOREST
> {
>   base_terrain DIRT3
>   land_percent                   7
>   number_of_clumps               20
>   clumping_factor                25
>   spacing_to_other_terrain_types 4
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> else
> create_terrain FOREST
> {
>   base_terrain DIRT3
>   land_percent                   12
>   number_of_clumps               20
>   clumping_factor                25
>   spacing_to_other_terrain_types 4
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> endif
>
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS
>   land_percent                   1
>   number_of_clumps
>   clumping_factor                20
>   spacing_to_other_terrain_types 2
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain GRASS3
> {
>   base_terrain DIRT
>   number_of_clumps               27
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_groups
> }
> ```

**Vitruvius:** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 10 is my choice and not my knowledge.

Put this in its place:

```rms
create_terrain PINE_FOREST
{
  base_terrain GRASS
  land_percent                   1
  number_of_clumps               10
  clumping_factor                20
  spacing_to_other_terrain_types 2
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

The rest is in order.

---

### 786

> **They ask:** Tight or loose? I do not see what I get.
>
> > *[Map of 3,016 characters, whole in the lesson itself.]*

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Mended:

```rms
create_object RELIC
{
  number_of_objects 1
  number_of_groups 150
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 79
}
```

Nothing else here troubles me. Try it in the game.

---

### 787

> **They ask:** Give me a full list of what is broken, and the cure for each.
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
> elseif HUGE_MAP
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
>   set_tight grouping
>   set_gaia_object_only
>   place_on_specific_land_id 558
>   temp_min_distance_group_placement 16
>   min_distance_group_placement 3
>   max_distance_to_other_zones 6
>   avoid_forest_zone 3
> }
>
> #const STORK 1028
>
> create_object STORK
> {
>   number_of_clumps 6
>    number_of_objects         4
>    set_scaling_to_map_size
> }
>
> #const 1059 ORANGEBUSH
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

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

**2.** `number_of_clumps 6` has no meaning inside `create_object`. It belongs in `create_terrain` or `create_elevation`. Here the game passes over it, so I took it out.

```rms
create_object STORK
{
   number_of_objects         4
   set_scaling_to_map_size
}
```

**3.** Name and number have changed places. First comes the name: `#const ORANGEBUSH 1059`.

```rms
#const ORANGEBUSH 1059
```

I found nothing else wrong in what you sent.

---

### 788

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> > *[Map of 4,686 characters, whole in the lesson itself.]*

**Vitruvius:** There is one `}` too many: the block of `create_terrain DLC_RAINFOREST` is already closed when it comes.

The piece mended:

```rms
create_terrain DLC_RAINFOREST
{
  base_terrain                   DLC_JUNGLELEAVES
  spacing_to_other_terrain_types 3
  land_percent                   10
  number_of_clumps               26
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

I found nothing else wrong in what you sent.

---

### 789

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <OBJECTS_GENERATION>
> /* Far gold */
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 35
>   set_circular_placement
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
>   avoid_forest_zone 2
>   avoid_cliff_zone 6
> }
>
> /* Near stone */
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   set_circular_placement
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
>   avoid_forest_zone 2
>   avoid_cliff_zone 6
> }
>
> /* Far stone */
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 20
>   max_distance_to_players 26
>   set_circular_placement
>   min_distance_group_placement 7
>   max_distance_to_other_zones 7
>   avoid_forest_zone 2
>   avoid_cliff_zone 6
> }
>
> /* Livestock */
> create_object SHEEP_TYPE {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   set_circular_placement
>   avoid_forest_zone 2
>   avoid_cliff_zone 6
> }
>
> create_object SHEEP_TYPE {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
>   set_circular_placement
>   terrain_to_place_on DIRT
>   avoid_forest_zone 2
>   avoid_cliff_zone 6
> }
>
> /* more sheep because you get no deer */
> create_object SHEEP_TYPE {
>   number_of_objects 2
>   number_of_groups 3
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players 35
>   set_circular_placement
>   set_scaling_to_map_size
>   avoid_forest_zone 2
>   avoid_cliff_zone 6
> }
>
> /* Pigs */
> create_object BOAR {
>   number_of_objects rnd(1, 3)
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
>   set_circular_placement
>   avoid_forest_zone 2
>   avoid_cliff_zone 6
> }
>
> create_object BOAR {
>   number_of_objects 1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 22
>   set_circular_placement
>   avoid_forest_zone 2
>   avoid_cliff_zone 6
> }
> ```

**Vitruvius:** Wrong:

```rms
number_of_objects rnd(1, 3)
```

Right:

```rms
number_of_objects rnd(1,3)
```

The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

---

### 790

> **They ask:** One of my settings is ignored, though it is spelled right.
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
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
> }
> spacing_to_other_terrain_types 2
>
>   create_terrain MIDDLE_EDGE
>   {
>     base_terrain MIDDLE_TERRAIN
>     number_of_tiles 64
>     number_of_clumps 32
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain MIDDLE_TERRAIN_BLEND_C
>   {
>     base_terrain MIDDLE_TERRAIN
>     number_of_tiles 64
>     number_of_clumps 32
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain MIDDLE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
> ```

**Vitruvius:** The block of `create_terrain PLACEHOLDER_TERRAIN_A` is closed one line too early, and `spacing_to_other_terrain_types 2` is left outside. A setting counts only between the braces.

The piece mended:

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain MIDDLE_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

The rest is in order. I take for granted that `MIDDLE_TERRAIN`, `MIDDLE_EDGE`, `MIDDLE_TERRAIN_BLEND_C` are defined in a part you did not send.

---

### 791

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SOUTHERN_TERRAIN { base_terrain SOUTHERN_PLACEHOLDER land_percent 100 number_of_clumps 512 }
>   create_terrain SOUTHERN_TERRAIN { base_terrain SOUTHERN_PLACEHOLDER land_percent 100 number_of_clumps 512 }
>   create_terrain SOUTHERN_TERRAIN { base_terrain SOUTHERN_PLACEHOLDER land_percent 100 number_of_clumps 512 }
>   create_terrain SOUTHERN_TERRAIN { base_terrain SOUTHERN_PLACEHOLDER land_percent 1000 number_of_clumps 512 }
>   create_terrain SOUTHERN_TERRAIN { base_terrain SOUTHERN_PLACEHOLDER land_percent 100 number_of_clumps }
>   create_terrain SOUTHERN_TERRAIN { base_terrain SOUTHERN_PLACEHOLDER land_percent 100 number_of_clumps 512 }
>   create_terrain SOUTHERN_TERRAIN { base_terrain SOUTHERN_PLACEHOLDER land_percent 100 number_of_clumps 512 }
>
>   create_terrain WATER_DEEP { base_terrain WATER_SHALLOW land_percent 100 number_of_clumps 512 spacing_to_other_terrain_types 2 }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

```rms
create_terrain SOUTHERN_TERRAIN { base_terrain SOUTHERN_PLACEHOLDER land_percent 100 number_of_clumps 512 }
```

**2.** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 512 is my choice and not my knowledge.

```rms
create_terrain SOUTHERN_TERRAIN { base_terrain SOUTHERN_PLACEHOLDER land_percent 100 number_of_clumps 512 }
```

I found nothing else wrong in what you sent. I take for granted that `SOUTHERN_TERRAIN`, `SOUTHERN_PLACEHOLDER` are defined in a part you did not send.

---

### 792

> **They ask:** check this please
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_BLEND_B
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (106 * PLAYER_COUNT)
>     number_of_clumps (6 * PLAYER_COUNT)
>     terrain_mask 2
>   }
>
>   create_terrain SPAWN_BLEND_C
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (88 * PLAYER_COUNT)
>     number_of_clumps (10 * PLAYER_COUNT)
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_BLEND_D
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (84 * PLAYER_COUNT)
>     number_of_clumps (12 * PLAYER_COUNT)
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_BLEND_A
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (128 * PLAYER_COUNT)
>     number_of_clumps (18 * PLAYER_COUNT)
>     clumping_factor -10
>     terrain_mask 2
>   }
>
>   create_terrain SPAWN_BLEND_B
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (106 * PLAYER_COUNT)
>     number_of_clumps (12 * PLAYER_COUNT)
>     clumping_factor -10
>     Terrain_mask 2
>   }
> ```

**Vitruvius:** Commands are written in small letters only. `Terrain_mask` is not the same word as `terrain_mask`, so the game does not know it.

Put this in its place:

```rms
create_terrain SPAWN_BLEND_B
{
  base_terrain SPAWN_TERRAIN
  number_of_tiles (106 * PLAYER_COUNT)
  number_of_clumps (12 * PLAYER_COUNT)
  clumping_factor -10
  terrain_mask 2
}
```

I found nothing else wrong in what you sent. I take for granted that `SPAWN_BLEND_B`, `SPAWN_TERRAIN`, `SPAWN_BLEND_C`, `SPAWN_BLEND_D`, `SPAWN_BLEND_A` are defined in a part you did not send.

---

### 793

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <OBJECTS_GENERATION>
> if MICHI_SPMARKETS
>
>   if INFINITE_RESOURCES
>   else
>
> #const SPECIAL_MARKET 1646 /* no longer used, placing standard market instead */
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

**Vitruvius:** I find no fault in it: every one of the 4 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 794

> **They ask:** I tidied up my conditions, and now half the map is missing.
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
>   land_percent                   100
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
> }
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
>
> create_terrain LAYER_B
> {
>   base_terrain                   LAYER_C
>   spacing_to_other_terrain_types 0
>   land_percent 20
>   number_of_clumps               10
>   set_scale_by_groups
>   terrain_mask 1
> }
> ```

**Vitruvius:** `if TINY_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

Here it is as it should be:

```rms
if TINY_MAP

  if 2_PLAYER_GAME

create_terrain LAYER_E
{
  base_terrain                   LAYER_A
  land_percent                   100
  number_of_clumps               1
}

create_terrain WOODIES
{
  base_terrain                   LAYER_A
  spacing_to_other_terrain_types 1
  number_of_tiles  30
  number_of_clumps               3
  set_avoid_player_start_areas
}

create_terrain WOODIES
{
  base_terrain                   LAYER_E
  spacing_to_other_terrain_types 1
  number_of_tiles  30
  number_of_clumps               3
  set_avoid_player_start_areas
}

create_terrain LAYER_A
{
  base_terrain                   LAYER_E
  land_percent                   100
  number_of_clumps               1000
}

  else

create_terrain WOODIES
{
  base_terrain                   LAYER_A
  spacing_to_other_terrain_types 1
  number_of_tiles  55
  number_of_clumps               6
  set_avoid_player_start_areas
  set_scale_by_groups
}

  endif
else

create_terrain WOODIES
{
  base_terrain                   LAYER_A
  spacing_to_other_terrain_types 1
  number_of_tiles  55
  number_of_clumps               6
  set_avoid_player_start_areas
  set_scale_by_groups
}

endif
```

I found nothing else wrong in what you sent.

---

### 795

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP
> {
>    number_of_objects 2
> number_of_groups 1
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players 12
>    max_distance_to_players 30
> }
>
> create_object SHEEP
> {
>    number_of_objects 2
> number_of_groups 1
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players 12
>    max_distance_to_players 30
> }
>
> create_object DEER
> {
>   number_of_objects 3
>   number_of_groups 1
>   set_loose grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
> }
>
> create_object BOAR
> {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 16
> }
>
> create_object GOLD
> {
>   number_of_objects 5
>   number_of_groups 100
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 18
>   max_distance_to_other_zones  4
>   terrain_to_place_on DIRT3
> }
>
> create_object STONE
> {
>   number_of_objects 3
>   number_of_groups 100
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 20
>   max_distance_to_other_zones  4
>   terrain_to_place_on DIRT3
> }
> ```

**Vitruvius:** Wrong:

```rms
set_loose grouping
```

Right:

```rms
set_loose_grouping
```

`set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

---

### 796

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_player_lands
> {
>   land_id 3
>   terrain_type GRASS
>   land_percent 16
>   base_size 14
>   other_zone_avoidance_distance 16
>   left_border 17
>   top_border 17
>   right_border 17
>   bottom_border 17
>   clumping_factor 15
> }
>
> create_land
> {
>   terrain_type WATER
>   land_percent 90
>   bottom_border 20
>   right_border 20
>   left_border 20
>   top_border 20
>   clumping_factor 15
>   border_fuzziness 45
>   zone 16
>       other_zone_avoidance_distance 0
> }
>
> /* *************************************** */
> <TERRAIN_GENERATION>
>
> /* FOREST
>
> create_terrain FOREST
> {
>      base_terrain GRASS
>      spacing_to_other_terrain_types 5
>      land_percent 15
>      number_of_clumps 18
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
>
> /* PATCHES */
>
> create_terrain DIRT2
> {
>      base_terrain GRASS
>      spacing_to_other_terrain_types 0
>      land_percent 4
>      number_of_clumps 13
>      set_scale_by_groups
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 16
  base_size 14
  other_zone_avoidance_distance 16
  left_border 17
  top_border 17
  right_border 17
  bottom_border 17
  clumping_factor 15
}
```

**2.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* FOREST */
```

Nothing else here troubles me. Try it in the game.

---

### 797

> **They ask:** Can you mend this?
>
> > *[Map of 4,365 characters, whole in the lesson itself.]*

**Vitruvius:** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

Put this in its place:

```rms
/* NEAR STONE */
```

I found nothing else wrong in what you sent.

---

### 798

> **They ask:** The game acts as if the script ended in the middle.
>
> > *[Map of 4,295 characters, whole in the lesson itself.]*

**Vitruvius:** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

So it should stand:

```rms
/* ****************************************************** */
```

The rest is in order.

---

### 799

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain OUTSIDE_TERRAIN_BLEND
>   {
>     base_terrain OUTSIDE_TERRAIN
>     land_percent 4
>   number_of_tiles 200
>     number_of_clumps 24
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain MIDDLE_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain FIRST_TRANSITION
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
> }
> terrain_mask 1
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** You give the size of `create_terrain OUTSIDE_TERRAIN_BLEND` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain OUTSIDE_TERRAIN_BLEND
{
  base_terrain OUTSIDE_TERRAIN
  land_percent 4
  number_of_clumps 24
  set_scale_by_groups
  terrain_mask 1
}
```

**2.** `terrain_mask 1` stands below the `}` of `create_terrain FIRST_TRANSITION`, outside every block, and there it means nothing. It belongs inside.

```rms
create_terrain FIRST_TRANSITION
{
  base_terrain BASE_TERRAIN
  land_percent 2
  number_of_clumps 16
  set_scale_by_groups
  terrain_mask 1
}
```

The rest is in order. I take for granted that `OUTSIDE_TERRAIN_BLEND`, `OUTSIDE_TERRAIN`, `MIDDLE_TERRAIN`, `BASE_TERRAIN`, `FIRST_TRANSITION` are defined in a part you did not send.

---

### 800

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DLC_MANGROVE_TREE
> {
>   number_of_objects          26
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    12
>  terrain_to_place_on DLC_WATRE5
>   avoid_forest_zone 2
> }
>
> create_object TRANSPORT_SHIP
> {
>   set_place_for_every_player
>   number_of_objects    1
>
> if PACIFICEXTRASPACE
>   max_distance_to_players    50
> else
>   max_distance_to_players    40
> endif
>
>   min_distance_to_map_edge   15
>   avoid_forest_zone      3
> }
> ```

**Vitruvius:** There is no `DLC_WATRE5`. The name is `DLC_WATER5`. The game does not complain of a name it does not know, so you only see it on the map.

Mended:

```rms
create_object DLC_MANGROVE_TREE
{
  number_of_objects          26
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    12
 terrain_to_place_on DLC_WATER5
  avoid_forest_zone 2
}
```

Everything else may stay as it is. Generate the map and see.

---

[Next page](wounds_v1_28.md)
