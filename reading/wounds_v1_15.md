# Bug and cure: real maps, broken and mended, page 15 of 34

### 413

> **They ask:** Please check this before I share the map.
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
> /* =================================================================================================== */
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

**Vitruvius:** This piece is sound: every one of the 5 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `MUD`, `PH_NEUTRAL_OFF` are defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 414

> **They ask:** One setting is ignored.
>
> > *[Map of 3,139 characters, whole in the lesson itself.]*

**Vitruvius:** `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

Mended:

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

Everything else may stay as it is. Generate the map and see.

---

### 415

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <OBJECTS_GENERATION>
> /* FAR STONE */
>
> create_object STONE
> {
>   number_of_objects          4
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    25
>   max_distance_to_players    35
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
>
> /* We place stone last since it is more important to start with berries and gold.  If the map runs out of room it might not place stone.  This is not ideal, but it is better than losing gold. */
>
> /* Near TURKEY */
>
> create_object TURKEY
> {
>   number_of_objects          2
>   group_variance             1
>   group_placement_radius     3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    8
>   max_distance_to_players    10
> }
>
> /* Medium TURKEY */
> create_object TURKEY
> {
>   number_of_objects          rnd(1, 3)
>   number_of_groups           4
>   group_variance             1
>   group_placement_radius     3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    14
>   max_distance_to_players    18
> }
>
> create_object BOAR
> {
>   number_of_objects          1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    16
>   max_distance_to_players    22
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

### 416

> **They ask:** There are several mistakes in here. Find them all.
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
> }
> land_id 500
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
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** A `}` has been lost at the end of `create_land`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_land
{
  terrain_type BASE_TERRAIN
  land_percent 0
  base_size 0
  land_position 5 5
  land_id 500
}
```

**2.** The block of `create_land` is closed one line too early, and `land_id 500` is left outside. A setting counts only between the braces.

```rms
create_land
{
  terrain_type BASE_TERRAIN
  land_percent 0
  base_size 0
  land_position 95 5
  land_id 500
}
```

**3.** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 5`. Each command belongs to its section, and without the heading this one stands in the section above.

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

I have read it, not played it: generate it once and look. I take for granted that `BASE_TERRAIN`, `MIDDLE_EDGE` are defined in a part you did not send.

---

### 417

> **They ask:** Can you mend this?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS2
> {
>   base_terrain SHALLOW
>   land_percent 100
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain GRASS2
> {
>   base_terrain SHALLOW
>   land_percent 100
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain GRASS2
> {
>   base_terrain SHALLOW
>   land_percent 100
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain GRASS2
> {
>   base_terrain SHALLOW
>   land_percent 100
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain GRASS2
> {
>   base_terrain SHALLOW
>   land_percent 100
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain GRASS2
> {
>   base_terrain SHALLOW
>   land_percent 100
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain GRASS3
> {
>   base_terrain WATER
>   land_percent 100
>   spacing_to_other_terrain_types 3
>   clumping_factor 10
> }
>
> create_terrain GRASS3
> {
>   base_terrain WATER
>   land_percent 100
>   spacing_to_other_terrain_types 3
>   clumping_factor 10
> }
>
> create_terrain GRASS3
> {
>   base_terrain WATER
>   land_percent 100
>   spacing_to_other_terrain_types 3
>   clumping_factor 10
> }
>
> create_terrain GRASS3
> {
>   base_terrain WATER
>   land_percent 100
>   spacing_to_other_terrain_types 3
>   clumping_factor 10
> }
>
> create_terrain GRASS3
> {
>   base_terrain WTER
>   land_percent 100
>   spacing_to_other_terrain_types 3
>   clumping_factor 10
> }
>
> create_terrain GRASS3
> {
>   base_terrain WATER
>   land_percent 100
>   spacing_to_other_terrain_types 3
>   clumping_factor 10
> }
>
> create_terrain GRASS3
> {
>   base_terrain WATER
>   land_percent 100
>   spacing_to_other_terrain_types 3
>   clumping_factor 10
> }
>
> create_terrain GRASS3
> {
>   base_terrain WATER
>   land_percent 100
>   spacing_to_other_terrain_types 3
>   clumping_factor 10
> }
>
> create_terrain GRASS3
> {
>   base_terrain WATER
>   land_percent 100
>   spacing_to_other_terrain_types 3
>   clumping_factor 10
> }
>
> create_terrain GRASS3
> {
>   base_terrain WATER
>   land_percent 100
>   spacing_to_other_terrain_types 3
>   clumping_factor 10
> }
>
> create_terrain GRASS3
> {
>   base_terrain WATER
>   land_percent 100
>   spacing_to_other_terrain_types 3
>   clumping_factor 10
> }
>
> create_terrain GRASS3
> {
>   base_terrain WATER
>   land_percent 100
>   spacing_to_other_terrain_types 3
>   clumping_factor 10
> }
>
> create_terrain PINE_FOREST
> {
> base_terrain GRASS2
> number_of_clumps 14
> land_percent 11
> spacing_to_other_terrain_types 2
> set_scale_by_groups
> }
>
> create_terrain FOREST
> {
> base_terrain GRASS2
> number_of_clumps 10
> land_percent 7
> spacing_to_other_terrain_types 2
> set_scale_by_groups
> }
> ```

**Vitruvius:** `WTER` is a slip for `WATER`. Names must be right to the last letter, and the game gives no warning.

Mended:

```rms
create_terrain GRASS3
{
  base_terrain WATER
  land_percent 100
  spacing_to_other_terrain_types 3
  clumping_factor 10
}
```

Nothing else here troubles me. Try it in the game.

---

### 418

> **They ask:** Can you mend this?
>
> ```rms
> <TERRAIN_GENERATION>
> if ASIAN_MAP
>   create_terrain DIRT2
>   {
>     base_terrain DIRT3
>     land_percent 10
>     number_of_clumps 20
>     clumping_factor 25
>     spacing_to_other_terrain_types 2
>     set_avoid_player_start_areas
>   set_scale_by_groups
>   set_scale_by_size
>   }
> elseif ALPINE_MAP
>   create_terrain LEAVES
>   {
>     base_terrain SNOW
>     land_percent 10
>     number_of_clumps 20
>     clumping_factor 25
>     spacing_to_other_terrain_types 2
>     set_avoid_player_start_areas
>   set_scale_by_groups
>   set_scale_by_size
>   }
> else
>   create_terrain GRASS2
>   {
>     base_terrain LEAVES
>     land_percent 10
>     number_of_clumps 20
>     clumping_factor 25
>     spacing_to_other_terrain_types 2
>     set_avoid_player_start_areas
>   set_scale_by_groups
>   set_scale_by_size
>   }
> ```

**Vitruvius:** `if ASIAN_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

The piece mended:

```rms
if ASIAN_MAP
  create_terrain DIRT2
  {
    base_terrain DIRT3
    land_percent 10
    number_of_clumps 20
    clumping_factor 25
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas
  set_scale_by_groups
  set_scale_by_size
  }
elseif ALPINE_MAP
  create_terrain LEAVES
  {
    base_terrain SNOW
    land_percent 10
    number_of_clumps 20
    clumping_factor 25
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas
  set_scale_by_groups
  set_scale_by_size
  }
else
  create_terrain GRASS2
  {
    base_terrain LEAVES
    land_percent 10
    number_of_clumps 20
    clumping_factor 25
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas
  set_scale_by_groups
  set_scale_by_size
  }
endif
```

Everything else may stay as it is. Generate the map and see.

---

### 419

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <PLAYER_SETUP>
>   random_placement #define PACK1 #define SY_SEIZE_THE_HUMP
>
> /* ****************************************************** */
>
> /* ************************************ */
> <PLAYER_SETUP>
>   random_placement
>   grouped_by_team
>
> /* ******************************************************
>
> <LAND_GENERATION>
>
> base_terrain DESERT
> if TINY_MAP
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 8
>   base_size 12
>   border_fuzziness 4
> set_zone_by_team
> other_zone_avoidance_distance 8
> bottom_border 2
> top_border 2
> left_border 2
> right_border 2
> }
> else
> create_player_lands
> {
>   land_id 5
>   terrain_type GRASS
>   land_percent 8
>   base_size 8
>   border_fuzziness 4
> set_zone_by_team
> other_zone_avoidance_distance 14
> bottom_border 3
> top_border 3
> left_border 3
> right_border 3
> }
> endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* ****************************************************** */
```

**2.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 8
  base_size 8
  border_fuzziness 4
set_zone_by_team
other_zone_avoidance_distance 14
bottom_border 3
top_border 3
left_border 3
right_border 3
}
```

I found nothing else wrong in what you sent.

---

### 420

> **They ask:** My WOLF never appears, and the block looks right to me.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP
> {
> number_of_objects 3
> number_of_groups 2
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players    35
> min_distance_group_placement  10
> }
>
> create_object GOLD
> {
> number_of_objects 3
> number_of_groups 2
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> min_distance_to_players 45
> set_scaling_to_map_size
> temp_min_distance_group_placement 18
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
> min_distance_to_players 45
> set_scaling_to_map_size
> temp_min_distance_group_placement 20
> min_distance_group_placement 12
> }
>
> create_object WOLF
> {
> number_of_objects 2
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 45
> max_distance_to_players 32
> temp_min_distance_group_placement 10
> }
> ```

**Vitruvius:** In `create_object WOLF` the least distance, 45, is greater than the greatest, 32. The game finds no such place and lays nothing, without a word.

Mended:

```rms
create_object WOLF
{
number_of_objects 2
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 32
max_distance_to_players 45
temp_min_distance_group_placement 10
}
```

I have read it, not played it: generate it once and look.

---

### 421

> **They ask:** The random part of my map is not random.
>
> > *[Map of 3,375 characters, whole in the lesson itself.]*

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Mended:

```rms
start_random
percent_chance 25
#define NORTH
percent_chance 25
#define SOUTH
percent_chance 25
#define EAST
percent_chance 25
#define WEST
end_random
```

The rest is in order.

---

### 422

> **They ask:** More than one thing is wrong here. Mend them.
>
> > *[Map of 4,515 characters, whole in the lesson itself.]*

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `OAKTREE` must lie at least 5 tiles from the players and at most 4. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object OAKTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  set_circular_placement
  min_distance_group_placement 1
}
```

**2.** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

```rms
/* extra berries */
```

**3.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object FORAGE {
  number_of_objects 5
    number_of_groups 9320
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
  temp_min_distance_group_placement 112
  min_distance_to_players 40
  set_circular_placement
}
```

**4.** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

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

I found nothing else wrong in what you sent. I take for granted that `FALCON` is defined in a part you did not send.

---

### 423

> **They ask:** Sometimes this part is missing altogether.
>
> ```rms
> <LAND_GENERATION>
> if WOOD_MODE
> base_terrain FOREST
> elseif WATER_MODE
> base_terrain WATER
> endif
>
> create_player_lands
> {
> terrain_type GRASS
> land_percent 100
> base_size 12
> top_border 11
> bottom_border 11
> left_border 11
> right_border 11
> border_fuzziness 20
> clumping_factor 10
> set_zone_randomly
> if WATER_MODE
> set_zone_by_team
> start_random
> percent_chance 40
> other_zone_avoidance_distance 10
> percent_chance 50
> other_zone_avoidance_distance 5
> end_random
>
> endif
>
> }
> /* ****************************************************** */
> <TERRAIN_GENERATION>
> if WATER_MODE
> create_terrain FOREST /* Main Forest on the big island */
> {
>     land_percent 6
>     number_of_clumps 14
>     clumping_factor 25
>     spacing_to_other_terrain_types 3
>     set_avoid_player_start_areas
>     set_scale_by_groups
> }
> endif
> ```

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

Here it is as it should be:

```rms
create_player_lands
{
terrain_type GRASS
land_percent 100
base_size 12
top_border 11
bottom_border 11
left_border 11
right_border 11
border_fuzziness 20
clumping_factor 10
set_zone_randomly
if WATER_MODE
set_zone_by_team
start_random
percent_chance 50
other_zone_avoidance_distance 10
percent_chance 50
other_zone_avoidance_distance 5
end_random

endif

}
```

Everything else may stay as it is. Generate the map and see.

---

### 424

> **They ask:** Is anything wrong here?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS2
> {
>   base_terrain DESERT
>   land_percent 100
> if TINY_MAP
>     spacing_to_other_terrain_types 10
> elseif SMALL_MAP
>     spacing_to_other_terrain_types 12
> elseif MEDIUM_MAP
>     spacing_to_other_terrain_types 14
> elseif LARGE_MAP
>     spacing_to_other_terrain_types 16
> elseif HUGE_MAP
>     spacing_to_other_terrain_types 18
> elseif GIGANTIC_MAP
>     spacing_to_other_terrain_types 20
> endif
>
> }
> create_terrain PALM_DESERT
> {
>   base_terrain DESERT
>   land_percent 2
>   number_of_clumps 12
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> create_terrain JUNGLE
> {
>   base_terrain GRASS2
>   land_percent 5
>   number_of_clumps 32
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
>   set_avoid_player_start_areas
> }
> create_terrain MED_WATER
> {
>   base_terrain WATER
>   land_percent 100
>   spacing_to_other_terrain_types 20
> }
> create_terrain DIRT
> {
>   base_terrain DESERT
>   land_percent 2
>   number_of_clumps 32
>   set_scale_by_groups
> }
> create_terrain DIRT
> {
>   base_terrain GRASS2
>   land_percent 3
>   number_of_clumps 32
>   set_scale_by_groups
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

**Vitruvius:** Nothing is broken here: every one of the 6 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 425

> **They ask:** Tight or loose? I do not see what I get.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_groups           1
>   number_of_objects          6
>   group_placement_radius     2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   set_scaling_to_player_number
>  min_distance_to_players    25
>   min_distance_group_placement  10
> place_on_specific_land_id     21
> }
>
> create_object FORAGE
> {
>   number_of_groups           1
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_scaling_to_player_number
>   min_distance_group_placement  7
>   min_distance_to_players    25
> place_on_specific_land_id     21
> }
>
> create_object WOLF
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_scaling_to_player_number
>   min_distance_group_placement  6
>   min_distance_to_players    25
> place_on_specific_land_id     21
> }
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
>   min_distance_group_placement  7
>   place_on_specific_land_id     21
> }
> endif
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

The piece mended:

```rms
create_object STONE
{
  number_of_groups           1
  number_of_objects          6
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_scaling_to_player_number
 min_distance_to_players    25
  min_distance_group_placement  10
place_on_specific_land_id     21
}
```

The rest is in order.

---

### 426

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object VILLAGER {
>   ignore_terrain_restrictions
>   number_of_objects 3
>   set_place_for_every_player
>   min_distance_to_players 1
>   find_closest
>   force_placement
> }
>
> if REGICIDE
>   create_object KING {
>     ignore_terrain_restrictions
>     set_place_for_every_player
>     min_distance_to_players 1
>     find_closest
>     force_placement
>   }
> endif
>
> /* DE relic balance */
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
>   elseif LARGE_MAP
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
>
> /* scatter resources evenly across the map */
>
> /* inner resources */
> create_object FORAGE {
>     number_of_groups 9999
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   number_of_objects rnd(5, 8)
>   temp_min_distance_group_placement 26
>   avoid_forest_zone 3
>   terrain_to_place_on GRASS2
> }
> create_object GOLD {
>   number_of_groups 9999
>   number_of_objects 6
>   temp_min_distance_group_placement 24
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   avoid_forest_zone 3
>   terrain_to_place_on GRASS2
> }
> create_object STONE {
>   number_of_groups 9999
>   number_of_objects 4
>   temp_min_distance_group_placement 24
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   avoid_forest_zone 3
>   terrain_to_place_on GRASS2
> }
> create_object SHEEP {
>   number_of_groups 9999
>   number_of_objects 2
>   set_gaia_object_only
>   temp_min_distance_group_placement 20
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS2
> }
> create_object DEER {
>   number_of_groups 9999
>   number_of_objects 3
>   set_gaia_object_only
>   temp_min_distance_group_placement 21
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS2
> }
> create_object BOAR {
>   number_of_groups 9999
>   number_of_objects 1
>   set_gaia_object_only
>   temp_min_distance_group_placement 24
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS2
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(5, 8)` falls in two. Write it in one piece: `rnd(5,8)`.

So it should stand:

```rms
create_object FORAGE {
    number_of_groups 9999
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
  number_of_objects rnd(5,8)
  temp_min_distance_group_placement 26
  avoid_forest_zone 3
  terrain_to_place_on GRASS2
}
```

The rest of the piece is sound. The game has the last word.

---

### 427

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> create_terrain GRSS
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
>
> create_terrain GRASS2
> {
>   Base_Terrain GRASS
>   number_of_clumps 100
>   spacing_to_other_terrain_types 11
>   land_percent 100
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `GRSS` is a slip for `GRASS`. Names must be right to the last letter, and the game gives no warning.

```rms
create_terrain GRASS
{
  base_terrain DIRT
  number_of_clumps 100
  spacing_to_other_terrain_types 3
  land_percent 100
  terrain_mask 1
}
```

**2.** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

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

**3.** `Base_Terrain` has capitals, and this language tells large letters from small ones. Commands are written small: `base_terrain`.

```rms
create_terrain GRASS2
{
  base_terrain GRASS
  number_of_clumps 100
  spacing_to_other_terrain_types 11
  land_percent 100
}
```

I found nothing else wrong in what you sent.

---

### 428

> **They ask:** It works on some settings and not on others.
>
> ```rms
> <PLAYER_SETUP>
>   grouped_by_team
>
> <LAND_GENERATION>
> base_terrain VODA
> enable_waves 0
>
> create_player_lands
> {
> terrain_type                     LAYER_A
> land_percent                     5
> base_size                        13
> other_zone_avoidance_distance    9
> set_zone_by_team
> border_fuzziness 20
> if TINY_MAP
> circle_radius 34 0
> elseif SMALL_MAP
> circle_radius 30 0
> else
> circle_radius 24 0
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> create_terrain LAYER_C
> {
>   base_terrain                   VODA
>   spacing_to_other_terrain_types 4
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain LAYER_C
> {
>   base_terrain                   VODA
>   spacing_to_other_terrain_types 4
>   land_percent                   100
>   number_of_clumps               1000
> }
> ```

**Vitruvius:** The `endif` that belongs to `if TINY_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

Put this in its place:

```rms
create_player_lands
{
terrain_type                     LAYER_A
land_percent                     5
base_size                        13
other_zone_avoidance_distance    9
set_zone_by_team
border_fuzziness 20
if TINY_MAP
circle_radius 34 0
elseif SMALL_MAP
circle_radius 30 0
else
circle_radius 24 0
endif
}
```

Nothing else here troubles me. Try it in the game.

---

### 429

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <LAND_GENERATION>
>   base_terrain WATER_SHALLOW
>
>   start random
>     percent_chance 25 #define EAST_GENERATION
>     percent_chance 25 #define SOUTH_GENERATION
>     percent_chance 25 #define WEST_GENERATION
>     percent_chance 25 #define NORTH_GENERATION
>   end_random
>
>   if 1_PLAYER_GAME
>     #define ONE_GENERATION
>   elseif 2_PLAYER_GAME
>     #define ONE_GENERATION
>     #define TWO_GENERATION
>   elseif 3_PLAYER_GAME
>     #define ONE_GENERATION
>     #define TWO_GENERATION
>     #define THREE_GENERATION
>   elseif 4_PLAYER_GAME
>     #define ONE_GENERATION
>     #define TWO_GENERATION
>     #define THREE_GENERATION
>     #define FOUR_GENERATION
>   elseif 5_PLAYER_GAME
>     #define ONE_GENERATION
>     #define TWO_GENERATION
>     #define THREE_GENERATION
>     #define FOUR_GENERATION
>     #define FIVE_GENERATION
>   elseif 6_PLAYER_GAME
>     #define ONE_GENERATION
>     #define TWO_GENERATION
>     #define THREE_GENERATION
>     #define FOUR_GENERATION
>     #define FIVE_GENERATION
>     #define SIX_GENERATION
>   elseif 7_PLAYER_GAME
>     #define ONE_GENERATION
>     #define TWO_GENERATION
>     #define THREE_GENERATION
>     #define FOUR_GENERATION
>     #define FIVE_GENERATION
>     #define SIX_GENERATION
>     #define SEVEN_GENERATION
>   elseif 8_PLAYER_GAME
>     #define ONE_GENERATION
>     #define TWO_GENERATION
>     #define THREE_GENERATION
>     #define FOUR_GENERATION
>     #define FIVE_GENERATION
>     #define SIX_GENERATION
>     #define SEVEN_GENERATION
>     #define EIGHT_GENERATION
>   endif
>
>   #const SPAWN_TILES 260
>   #const SPAWN_BASE 5
>   #const SPAWN_AVOIDANCE 2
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
>   create_land
>   {
>     terrain_type BASE_TERRAIN
>
>     if EAST_GENERATION
>       bottom_border 15
>       right_border 55
>       left_border -15
>       top_border 35
>       land_position 30 70
>     elseif SOUTH_GENERATION
>       top_border -15
>       left_border 15
>       right_border 35
>       bottom_border 55
>       land_position 30 30
>     elseif WEST_GENERATION
>       bottom_border -15
>       right_border 35
>       left_border 15
>       top_border 55
>       land_position 30 70
>     elseif NORTH_GENERATION
>       bottom_border 35
>       right_border 55
>       left_border -15
>       top_border 15
>       land_position 30 30
>     endif
>
>     border_fuzziness 10
>   }
>
>   create_land
>   {
>     terrain_type BASE_TERRAIN
>
>     if EAST_GENERATION
>       bottom_border 55
>       right_border 15
>       left_border 35
>       top_border -15
>       land_position 70 30
>     elseif SOUTH_GENERATION
>       top_border 35
>       left_border 55
>       right_border -15
>       bottom_border 15
>       land_position 70 70
>     elseif WEST_GENERATION
>       bottom_border 35
>       right_border -15
>       left_border 55
>       top_border 15
>       land_position 70 30
>     elseif NORTH_GENERATION
>       bottom_border -15
>       right_border 15
>       left_border 35
>       top_border 55
>       land_position 70 70
>     endif
>
>     border_fuzziness 10
>   }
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

### 430

> **They ask:** The word is spelled right, I checked it, and still it does nothing.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain THAMES_BLEND_B
>   {
>     base_terrain THAMES_BANK
>     number_of_tiles (256 * MAPSCALE_SIDE)
>     number_of_clumps (48 * MAPSCALE_SIDE)
>     terrain_mask 1
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_C
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain BEACH_GRAVEL
>   {
>     base_terrain WATER_SHALLOW
>     number_of_tiles (128 * MAPSCALE_SIDE)
>     number_of_clumps (24 * MAPSCALE_SIDE)
>     terrain_mask 1
>   }
>
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 Set_Scale_By_Groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
> ```

**Vitruvius:** `Set_Scale_By_Groups` has capitals, and this language tells large letters from small ones. Commands are written small: `set_scale_by_groups`.

Put this in its place:

```rms
create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

Everything else may stay as it is. Generate the map and see. I take for granted that `THAMES_BLEND_B`, `THAMES_BANK`, `PLACEHOLDER_TERRAIN_C`, `BEACH_GRAVEL` are defined in a part you did not send.

---

### 431

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> > *[Map of 3,364 characters, whole in the lesson itself.]*

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* more terrain mixing */
```

**2.** `replaace_terrain` is no command; the name is `replace_terrain`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_connect_all_lands
{
  replace_terrain WATER SHALLOW
  terrain_cost WATER 7
  terrain_size WATER 3 1

  replace_terrain MED_WATER SHALLOW
  terrain_cost MED_WATER 11
  terrain_size MED_WATER 2 0

  replace_terrain DEEP_WATER SHALLOW
  terrain_cost DEEP_WATER 15
  terrain_size DEEP_WATER 1 0
}
```

**3.** In `create_object SCOUT` the least distance, 4, is greater than the greatest, 2. The game finds no such place and lays nothing, without a word.

```rms
create_object SCOUT
{
  number_of_objects 1
  set_place_for_every_player
  terrain_to_place_on GRASS3
  min_distance_to_players 2
  max_distance_to_players 4
   set_circular_placement
}
```

The rest is in order. I take for granted that `SNOW_LEAVES` is defined in a part you did not send.

---

### 432

> **They ask:** The players have no Town Center any more! I only gave their lands a number.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
>
> create_player_lands
> {
>   land_id 8
> terrain_type DIRT
> land_percent 100
> base_size 15
> base_elevation 6
> clumping_factor 15
> border_fuzziness 5
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

Put this in its place:

```rms
create_player_lands
{
terrain_type DIRT
land_percent 100
base_size 15
base_elevation 6
clumping_factor 15
border_fuzziness 5
}
```

The rest of the piece is sound. The game has the last word.

---

### 433

> **They ask:** Check the braces and the spelling for me.
>
> > *[Map of 4,370 characters, whole in the lesson itself.]*

**Vitruvius:** I find no fault in it: every one of the 6 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `MARKET_STALL`, `GOODS` are defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 434

> **They ask:** Read this and tell me what the game will stumble over.
>
> > *[Map of 4,029 characters, whole in the lesson itself.]*

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Mended:

```rms
create_land
{
  terrain_type ISLAND_TERRAIN

  if SMALL_ISLAND
      number_of_tiles 124
      base_size 4
  elseif MEDIUM_ISLAND
      number_of_tiles 248
      base_size 6
  elseif LARGE_ISLAND
      number_of_tiles 480
      base_size 8
  elseif HUGE_ISLAND
      number_of_tiles 760
      base_size 10
  endif

  clumping_factor 15
  top_border BORDER_CONSTRAINT
  left_border BORDER_CONSTRAINT
  right_border BORDER_CONSTRAINT
  bottom_border BORDER_CONSTRAINT
  other_zone_avoidance_distance RIVER_WIDTH
  zone 54
  land_id 500
}
```

The rest is in order. I take for granted that `ISLAND_TERRAIN`, `BORDER_CONSTRAINT`, `RIVER_WIDTH` are defined in a part you did not send.

---

### 435

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain LAYER_B
> {
>   base_terrain                   DLC_ROCK
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   set_scale_by_size
> }
>
>    create_terrain LAYER_B
> {
>   base_terrain                   DLC_ROCK
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   set_scale_by_size
> }
>
> /*OASES */
>
> /*
>
> if PH_DESERT
>    create_terrain VODA
> {
>   base_terrain                   WOODIES
>   spacing_to_other_terrain_types 1
>   land_percent                 1
>   number_of_clumps             8
>   set_avoid_player_start_areas
>   set_flat_terrain_only
>   set_scale_by_groups
> }
> endif
>
> */
>
> /* SECONDARY PATCH */
>
>    create_terrain LAYER_C
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
>   terrain_mask 1
> }
>
> /* LAYER E+F Patch */
>
>    create_terrain LAYER_E
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               20
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> terrain_mask 1
> }
> ```

**Vitruvius:** Wrong:

```rms
/*OASES */
```

Right:

```rms
/* OASES */
```

`/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

---

### 436

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> /* ****************************************************** */
>
> /*         STONE                   */
>
> /* ****************************************************** */
>
> if DEATH_MATCH
> start_random
>   percent_chance 100 #define STONELIKESHIT
> else
> start random
>   percent_chance 0 #define STONELIKESHIT
>   percent_chance 0 #define STONELIKECRAP
>   percent_chance 0 #define STONEALOT
>   percent_chance 5 #define STONEENOUGH
>   percent_chance 25 #define STONEGOOD
>   percent_chance 25 #define STONENOTSOGOOD
>   percent_chance 25 #define STONETOOLITTLE
>   percent_chance 15 #define STONEALMOSTGONE
>   percent_chance 5 #define RANOUTOFSTONEDAMMIT
> end_random
> endif
>
> if EL_DORADO
> else
>
> /* NEAR STONE
>
> create_object STONE
> {
>      if STONEENOUGH
>      number_of_objects 7
>      elseif STONEGOOD
>      number_of_objects 6
>      elseif STONENOTSOGOOD
>      number_of_objects 5
>      elseif STONETOOLITTLE
>      number_of_objects 4
>      elseif STONEALMOSTGONE
>      number_of_objects 4
>      elseif RANOUTOFSTONEDAMMIT
>      number_of_objects 3
>      endif
>      group_placement_radius     2
>   set_tight grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    14
>   max_distance_to_players    18
>   min_distance_group_placement  7
> }
>
> /* FAR STONE */
>
> create_object STONE
> {
>      if STONEENOUGH
>      number_of_objects 7
>      elseif STONEGOOD
>      number_of_objects 6
>      elseif STONENOTSOGOOD
>      number_of_objects 5
>      elseif STONETOOLITTLE
>      number_of_objects 4
>      elseif STONEALMOSTGONE
>      number_of_objects 4
>      elseif RANOUTOFSTONEDAMMIT
>      number_of_objects 3
>      endif
>      group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       20
>   max_distance_to_players       26
>   min_distance_group_placement  7
> }
> endif
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

```rms
start_random
  percent_chance 100 #define STONELIKESHIT
end_random
```

**2.** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

```rms
start_random
  percent_chance 0 #define STONELIKESHIT
  percent_chance 0 #define STONELIKECRAP
  percent_chance 0 #define STONEALOT
  percent_chance 5 #define STONEENOUGH
  percent_chance 25 #define STONEGOOD
  percent_chance 25 #define STONENOTSOGOOD
  percent_chance 25 #define STONETOOLITTLE
  percent_chance 15 #define STONEALMOSTGONE
  percent_chance 5 #define RANOUTOFSTONEDAMMIT
end_random
```

**3.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* NEAR STONE */
```

**4.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object STONE
{
     if STONEENOUGH
     number_of_objects 7
     elseif STONEGOOD
     number_of_objects 6
     elseif STONENOTSOGOOD
     number_of_objects 5
     elseif STONETOOLITTLE
     number_of_objects 4
     elseif STONEALMOSTGONE
     number_of_objects 4
     elseif RANOUTOFSTONEDAMMIT
     number_of_objects 3
     endif
     group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    14
  max_distance_to_players    18
  min_distance_group_placement  7
}
```

The rest is in order.

---

### 437

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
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
>   number_of_objects 5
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

**Vitruvius:** `number_of_objects 5` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

Put this in its place:

```rms
create_terrain HILL_TERRAIN
{
  base_terrain SPAWN_TERRAIN
  number_of_tiles (128 * MAPSCALE_SIDE)
  number_of_clumps (64 * MAPSCALE_SIDE)
  height_limits 2 2
  terrain_mask 1
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `SPAWN_TERRAIN`, `BASE_TERRAIN`, `HILL_TERRAIN`, `BASE_FOREST`, `BASE_BLEND_A` are defined in a part you did not send.

---

### 438

> **They ask:** Something is incomplete here.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST land_percent 100 number_of_clumps set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
> ```

**Vitruvius:** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 512 is my choice and not my knowledge.

Here it is as it should be:

```rms
create_terrain BASE_FOREST_BLEND { base_terrain BASE_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
```

Nothing else here troubles me. Try it in the game. I take for granted that `BASE_FOREST_BLEND`, `BASE_FOREST` are defined in a part you did not send.

---

### 439

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> /* FAR STONE */
> create_object STONE
> {
>   number_of_objects          4
>   number_of_groups           1
>   group_placement_radius     2
>   set_tight grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       20
>   max_distance_to_players       26
>   min_distance_group_placement  5
>   max_distance_to_other_zones  7
> }
>
> /* NEAR FORAGE */
> create_object FORAGE
> {
>   number_of_objects          6
>   group_placement_radius     3
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    12
>   min_distance_group_placement  4
> }
>
> /* STRAGGLER TREES */
> create_object PINE_FOREST_TREE
> {
>   number_of_objects             3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       4
>   max_distance_to_players       6
>   min_distance_group_placement  4
> }
>
> create_object RELIC
> {
>    number_of_objects            5
>    min_distance_to_players     25
>    temp_min_distance_group_placement 20
> }
>
> create_object PINE_FOREST_TREE
> {
>   terrain_to_place_on        GRASS
>   number_of_objects          20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    10
> }
>
> create_object HAWK
> {
>    number_of_objects         4
>    set_scaling_to_map_size
> }
>
> /* STRAGGLER TREES */
> if GREENFOREST
>   create_object OAKTREE
>   {
>     number_of_objects             3
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players       6
>     max_distance_to_players       4
>     min_distance_group_placement  4
>   }
> endif
>
> if DARKFOREST
>   create_object PINETREE
>   {
>     number_of_objects             3
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players       4
>     max_distance_to_players       6
>     min_distance_group_placement  4
>   }
> endif
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object STONE
{
  number_of_objects          4
  number_of_groups           1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       20
  max_distance_to_players       26
  min_distance_group_placement  5
  max_distance_to_other_zones  7
}
```

**2.** `set_gaia_object_only` is missing. No player can own FORAGE, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  4
}
```

**3.** In `create_object OAKTREE` the least distance, 6, is greater than the greatest, 4. The game finds no such place and lays nothing, without a word.

```rms
create_object OAKTREE
{
  number_of_objects             3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       4
  max_distance_to_players       6
  min_distance_group_placement  4
}
```

Nothing else here troubles me. Try it in the game.

---

### 440

> **They ask:** The STONE near each town is missing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD
> {
> number_of_objects 7
> number_of_groups 1
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 10
> max_distance_to_players 14
> min_distance_group_placement 4
> }
>
> create_object GOLD
> {
> number_of_objects 4
> number_of_groups 1
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 10
> max_distance_to_players 15
> min_distance_group_placement 4
> }
>
> create_object STONE
> {
> number_of_objects 5
> number_of_groups 1
> group_placement_radius 3
> set_tight_grouping
> set_place_for_every_player
> min_distance_to_players 10
> max_distance_to_players 14
> min_distance_group_placement 4
> }
>
> create_object RELIC
> {
> number_of_objects 5
> temp_min_distance_group_placement 25
> min_distance_to_players 20
> min_distance_group_placement 8
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own STONE, so `set_place_for_every_player` needs it beside it, or nothing is placed.

Here it is as it should be:

```rms
create_object STONE
{
number_of_objects 5
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 14
min_distance_group_placement 4
}
```

I have read it, not played it: generate it once and look.

---

### 441

> **They ask:** Can you mend this?
>
> ```rms
> <OBJECTS_GENERATION>
> if EW_DARK
> else
>
> /* starting sheep - start with 1 under your control */
> create_object SHEEP {
>   number_of_objects 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 8
>   set_circular_placement
>   actor_area 6
>   actor_area_radius 1
> }
> create_object SHEEP {
>   number_of_objects 1
>   set_place_for_every_player
>   actor_area_to_place_in 6
> }
>
> create_object BOAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   avoid_actor_area 1014
>   avoid_actor_area 1234
>   max_distance_to_players 18
>   set_circular_placement
>   min_distance_group_placement 2
> }
>
> /* far sheep */
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 55
>       avoid_actor_area 1014
>       max_distance_to_players 18
>     percent_chance 25
>       avoid_actor_area 1018
>       max_distance_to_players 22
>     percent_chance 25
>       avoid_actor_area 1022
>       max_distance_to_players 26
>     percent_chance 25
>       avoid_actor_area 1026
>       max_distance_to_players 30
>   end_random
>   avoid_forest_zone 2
>   min_distance_group_placement 2
> }
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 25
>       avoid_actor_area 1014
>       max_distance_to_players 18
>     percent_chance 25
>       avoid_actor_area 1018
>       max_distance_to_players 22
>     percent_chance 25
>       avoid_actor_area 1022
>       max_distance_to_players 26
>     percent_chance 25
>       avoid_actor_area 1026
>       max_distance_to_players 30
>   end_random
>   avoid_forest_zone 2
>   min_distance_group_placement 2
> }
>
> endif
>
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
> ```

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

Put this in its place:

```rms
create_object SHEEP {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  start_random
    percent_chance 25
      avoid_actor_area 1014
      max_distance_to_players 18
    percent_chance 25
      avoid_actor_area 1018
      max_distance_to_players 22
    percent_chance 25
      avoid_actor_area 1022
      max_distance_to_players 26
    percent_chance 25
      avoid_actor_area 1026
      max_distance_to_players 30
  end_random
  avoid_forest_zone 2
  min_distance_group_placement 2
}
```

Nothing else here troubles me. Try it in the game.

---

### 442

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain HILL_FOREST
>   {
>     base_terrain HILL_TERRAIN
>
>     if TINY_MAP
>       number_of_tiles 128
>       number_of_clumps 32
>     elseif SMALL_MAP
>       number_of_tiles 125
>       number_of_clumps 31
>     elseif MEDIUM_MAP
>       number_of_tiles 122
>       number_of_clumps 31
>     elseif LARGE_MAP
>       number_of_tiles 120
>       number_of_clumps 30
>     elseif HUGE_MAP
>       number_of_tiles 118
>       number_of_clumps 29
>     elseif GIGANTIC_MAP
>       number_of_tiles 115
>       number_of_clumps 29
>     else if LUDIKRIS_MAP
>       number_of_tiles 32
>       number_of_clumps 8
>     endif
>
>     set_scale_by_groups
>     height_limits 1 8
>   }
>
>   create_terrain BASE_FOREST
>   {
>     base_terrain HILL_FOREST
>     number_of_tiles 256
>     number_of_clumps 64
>     set_scale_by_groups
>   }
>
>   create_terrain HILL_FOREST
>   {
>     base_terrain BASE_FOREST
>     land_percent 1
>     number_of_clumps 64
>     set_scale_by_groups
>   }
> }
>
>   create_terrain SNOW
>   {
>     base_terrain SNOW
>     land_percent 100
>   number_of_tiles 900
>     number_of_clumps 512
>     height_limits 16 16
>     terrain_mask 1
>   }
>
>   create_terrain HILL_BLEND
>   {
>   terrain_to_place_on GRASS
>     base_terrain HILL_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     height_limits 5 16
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_terrain HILL_FOREST
{
  base_terrain HILL_TERRAIN

  if TINY_MAP
    number_of_tiles 128
    number_of_clumps 32
  elseif SMALL_MAP
    number_of_tiles 125
    number_of_clumps 31
  elseif MEDIUM_MAP
    number_of_tiles 122
    number_of_clumps 31
  elseif LARGE_MAP
    number_of_tiles 120
    number_of_clumps 30
  elseif HUGE_MAP
    number_of_tiles 118
    number_of_clumps 29
  elseif GIGANTIC_MAP
    number_of_tiles 115
    number_of_clumps 29
  elseif LUDIKRIS_MAP
    number_of_tiles 32
    number_of_clumps 8
  endif

  set_scale_by_groups
  height_limits 1 8
}
```

**2.** Count the braces at `create_terrain HILL_FOREST`: one is opened and two are closed.

```rms
create_terrain HILL_FOREST
{
  base_terrain BASE_FOREST
  land_percent 1
  number_of_clumps 64
  set_scale_by_groups
}
```

**3.** You give the size of `create_terrain SNOW` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain SNOW
{
  base_terrain SNOW
  land_percent 100
  number_of_clumps 512
  height_limits 16 16
  terrain_mask 1
}
```

**4.** In `create_terrain HILL_BLEND` stands `terrain_to_place_on GRASS`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain HILL_BLEND
{
  base_terrain HILL_TERRAIN
  land_percent 100
  number_of_clumps 512
  height_limits 5 16
  terrain_mask 1
}
```

I have read it, not played it: generate it once and look. I take for granted that `HILL_FOREST`, `HILL_TERRAIN`, `BASE_FOREST`, `HILL_BLEND` are defined in a part you did not send.

---

[Next page](wounds_v1_16.md)
