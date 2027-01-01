# Bug and cure: real maps, broken and mended, page 25 of 34

### 703

> **They ask:** Please find the mistake.
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>
> /* ****************************************************** */
>
> start_random
>   percent_chance 100 #define SY_ZERO
> end_random
>
> /* ****************************************************** */
>
>   if SY_ZERO
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
> if TINY_MAP
> base_terrain SHALLOW
> elseif SMALL_MAP
> base_terrain SHALLOW
> else
> base_terrain WATER
> endif
>
> create_player_lands
> {
>   terrain_type  GRASS
>   land_percent                     100
>   base_size                        15
>   border_fuzziness                 15
>   clumping_factor                  15
>   other_zone_avoidance_distance    7
>   zone 1
> }
>
> create_land
> {
>   terrain_type  GRASS
>   land_percent                     4
>   base_size                        3
>   left_border                      42
>   right_border                     42
>   top_border                       42
>   bottom_border                    42
>   border_fuzziness                 15
>   clumping_factor                  15
>   land_id                          100
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST
> {
>   land_percent                   16
>   number_of_clumps               11
>   clumping_factor                25
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> land_percent 100
> start_random
> percent_chance 50
> spacing_to_other_terrain_types 1
> percent_chance 50
> spacing_to_other_terrain_types 2
> }
>
> endif
> ```

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

Here it is as it should be:

```rms
create_terrain MED_WATER
{
base_terrain WATER
land_percent 100
start_random
percent_chance 50
spacing_to_other_terrain_types 1
percent_chance 50
spacing_to_other_terrain_types 2
end_random
}
```

I found nothing else wrong in what you sent.

---

### 704

> **They ask:** Find the bug in this.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain SNOW
> {
> base_terrain GRASS
> land_percent                     100
> number_of_clumps                 1000
> }
>
> create_terrain SNOW
> {
> base_terrain GRASS
> land_percent                     100
> number_of_clumps                 1000
> }
>
> create_terrain SNOW
> {
> base_terrain GRASS
> land_percent                     100
> number_of_clumps                 1000
> }
>
> create_terrain SNOW
> {
> base_terrain GRASS
> land_percent                     100
> number_of_clumps                 1000
> }
>
> /* PRIMARY FOREST */
>
> create_terrain SNOW_FOREST
> {
>   base_terrain                   SNOW
>   spacing_to_other_terrain_types 5
>   land_percent                   10 /* 12 originally */
>   number_of_clumps               24 /* 8 originally */
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain SNOW_FOREST
> {
>   base_terrain                   SNOW
>   spacing_to_other_terrain_types 5
>   land_percent                   5
>   number_of_clumps               20
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
>    create_terrain GRASS
> {
>   base_terrain                   SNOW
>   number_of_clumps               36
>   spacing_to_other_terrain_types 0
>   land_percent                   rnd(14,16)
>   set_scale_by_size
> }
>
>    create_terrain ROAD
> {
>   base_terrain                   GRASS
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
>   land_percent                   100
> }
>    create_terrain SNOW
> {
>   base_terrain                   GRASS
>   number_of_clumps               1000
>   land_percent                   100
> terrain_mask 2
> }
>    create_terrain SNOW
> {
>   base_terrain                   GRASS
>   number_of_clumps               1000
>   land_percent                   100
> terrain_mask 2
> }
> ```

**Vitruvius:** This piece is sound: every one of the 10 blocks is closed, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 705

> **They ask:** The groups do not lie as I want them.
>
> ```rms
> <OBJECTS_GENERATION>
> /* extra stone */
> create_object STONE {
>     number_of_groups           9320
>   if TINY_MAP      number_of_objects          3
>   elseif SMALL_MAP  number_of_objects          3
>   elseif MEDIUM_MAP  number_of_objects          3
>   elseif LARGE_MAP  number_of_objects          4
>   else        number_of_objects          4
>   endif
>     group_placement_radius 2
>     set_tight grouping
>     set_gaia_object_only
>     min_distance_to_players 30
>   set_circular_placement
>   min_distance_group_placement 4
>     temp_min_distance_group_placement 40
>   avoid_forest_zone 2
>   avoid_actor_area 105
>   avoid_actor_area 106
>   min_distance_to_map_edge 4
> }
>
> /* End of resources by map size */
>
> /* Lone trees to dot the landscape. Including straggler trees like this make the map look more realistic. */
> create_object PRIMARY_STRAGGLER_TREE_TYPE {
>   number_of_objects 10
>   set_gaia_object_only
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

Here it is as it should be:

```rms
create_object STONE {
    number_of_groups           9320
  if TINY_MAP      number_of_objects          3
  elseif SMALL_MAP  number_of_objects          3
  elseif MEDIUM_MAP  number_of_objects          3
  elseif LARGE_MAP  number_of_objects          4
  else        number_of_objects          4
  endif
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
    min_distance_to_players 30
  set_circular_placement
  min_distance_group_placement 4
    temp_min_distance_group_placement 40
  avoid_forest_zone 2
  avoid_actor_area 105
  avoid_actor_area 106
  min_distance_to_map_edge 4
}
```

I have read it, not played it: generate it once and look. I take for granted that `PRIMARY_STRAGGLER_TREE_TYPE` is defined in a part you did not send.

---

### 706

> **They ask:** My comments seem to do things. Can that be?
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain LAYER_B
> {
>   base_terrain                   DESERT
>   number_of_clumps               1000
>   land_percent                   100
> }
>
>    create_terrain LAYER_C
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               44
>   spacing_to_other_terrain_types 0
>   land_percent                   rnd(6,9)
>   set_scale_by_size
> terrain_mask 1
> }
>
> /*COLOR CORRECTION CHUNK */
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
> ```

**Vitruvius:** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

Put this in its place:

```rms
/* COLOR CORRECTION CHUNK */
```

I found nothing else wrong in what you sent.

---

### 707

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_groups 2
>   number_of_objects 4
>   group_variance 1
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 26
>   min_distance_group_placement 6
>   avoid_forest_zone 1
> }
>
> create_object GOLD
> {
>   number_of_groups 2
>   number_of_objects 5
>   group_variance 1
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 27
>   min_distance_group_placement 6
>   avoid_forest_zone 1
> }
>
> create_object STONE
> {
>   number_of_groups 2
>   number_of_objects 4
>   group_variance 1
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 27
>   min_distance_group_placement 6
>   avoid_forest_zone 1
> }
>
> /* =================================================================================================== */
> /* scatter resources evenly across the map - with reduced spacing compared to to default DE, because there are forests in the way */
>
> /* extra gold
> create_object GOLD
> {
>     number_of_groups 9320
>   if TINY_MAP      number_of_objects 3
>   elseif SMALL_MAP  number_of_objects 3
>   elseif MEDIUM_MAP  number_of_objects 4
>   elseif LARGE_MAP  number_of_objects 4
>   else        number_of_objects 4
>   endif
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>     min_distance_to_players 36
>   set_circular_placement
>   min_distance_group_placement 4
>     temp_min_distance_group_placement 46
>   avoid_forest_zone 1
> }
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object STONE
{
  number_of_groups 2
  number_of_objects 4
  group_variance 1
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 27
  min_distance_group_placement 6
  avoid_forest_zone 1
}
```

**2.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* extra gold */
```

**3.** Count the braces at `create_object GOLD`: one is opened and two are closed.

```rms
create_object GOLD
{
    number_of_groups 9320
  if TINY_MAP      number_of_objects 3
  elseif SMALL_MAP  number_of_objects 3
  elseif MEDIUM_MAP  number_of_objects 4
  elseif LARGE_MAP  number_of_objects 4
  else        number_of_objects 4
  endif
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
    min_distance_to_players 36
  set_circular_placement
  min_distance_group_placement 4
    temp_min_distance_group_placement 46
  avoid_forest_zone 1
}
```

Everything else may stay as it is. Generate the map and see.

---

### 708

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT3
>
> create_player_lands
> {
>   land_id 2
>   terrain_type GRASS
>   base_size 20
>   land_percent 100
>   set_zone_by_team
>   other_zone_avoidance_distance 10
> }
>
> <TERRAIN_GENERATION>
>
> create_terrain SHALLOW
> {
>   base_terrain DIRT3
> land_percent 100
> number_of_clumps 100
> spacing_to_other_terrain_types 2
> }
>
> create_terrain BEACH
> {
>   base_terrain DIRT3
> land_percent 10
> number_of_clumps 5
> spacing_to_other_terrain_types 0
> }
>
> create_terrain SHALLOW
> {
>   base_terrain BEACH
> if TINY_MAP
> number_of_tiles 120
> elseif MEDIUM_MAP
> number_of_tiles 160
> else
> number_of_tiles 200
> endif
>
> number_of_clumps 20
> }
>
> create_terrain WATER
> {
>   base_terrain SHALLOW
> if TINY_MAP
> number_of_tiles 120
> elseif MEDIUM_MAP
> number_of_tiles 140
> else
> number_of_tiles 160
> endif
>
> number_of_clumps 12
> }
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

The piece mended:

```rms
create_player_lands
{
  terrain_type GRASS
  base_size 20
  land_percent 100
  set_zone_by_team
  other_zone_avoidance_distance 10
}
```

I have read it, not played it: generate it once and look.

---

### 709

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <LAND_GENERATION>
>   create_land { terrain_type BASE_TERRAIN clumping_factor 20 assign_to_player 7 zone 17 other_zone_avoidance_distance AVOIDANCE_VALUE land_id 500 base_elevation BASE_ELEVATION }
>   create_land { terrain_type BASE_TERRAIN clumping_factor 20 assign_to_player 8 zone 18 other_zone_avoidance_distance AVOIDANCE_VALUE land_id 500 base_elevation BASE_ELEVATION }
>
> <ELEVATION_GENERATION>
>   create_elevation 10
>   {
>     enable_balanced_elevation
>     base_terrain CONNECTION_TERRAIN
>
>     number_of_tiles 100000
>     number_of_clumps 64
>   }
>
> <CLIFF_GENERATION>
>   #include_drs includes/cliffs.inc
>   cliff_type CLIFF_TYPE
>
> <TERRAIN_GENERATION>
>   #include_drs includes/colour.inc
>   color_correction COLOUR_MOOD
>
>   create_terrain CONNECTION_FOREST
>   {
>     base_terrain CONNECTION_TERRAIN
>     number_of_tiles (152 * PLAYER_COUNT)
>     number_of_clumps (10 * PLAYER_COUNT)
>     spacing_to_other_terrain_types 4
>     terrain_mask 2
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A { base_terrain CONNECTION_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 1 10 }
>   create_terrain PLACEHOLDER_TERRAIN_A { base_terrain CONNECTION_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 1 10 }
>   create_terrain PLACEHOLDER_TERRAIN_A { base_terrain CONNECTION_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 1 10 }
>   create_terrain PLACEHOLDER_TERRAIN_A { base_terrain CONNECTION_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 1 10 }
>   create_terrain PLACEHOLDER_TERRAIN_A { base_terrain CONNECTION_TERRAIN land_percent 1000 number_of_clumps 512 set_scale_by_groups height_limits 1 10 }
> ```

**Vitruvius:** Wrong:

```rms
create_terrain PLACEHOLDER_TERRAIN_A { base_terrain CONNECTION_TERRAIN land_percent 1000 number_of_clumps 512 set_scale_by_groups height_limits 1 10 }
```

Right:

```rms
create_terrain PLACEHOLDER_TERRAIN_A { base_terrain CONNECTION_TERRAIN land_percent 100 number_of_clumps 512 set_scale_by_groups height_limits 1 10 }
```

`land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

---

### 710

> **They ask:** There is no GOLD on my map at all.
>
> > *[Map of 3,329 characters, whole in the lesson itself.]*

**Vitruvius:** `GOLD` must lie at least 35 tiles from the players and at most 25. No tile does both, so none is placed. The two numbers have changed places.

Here it is as it should be:

```rms
create_object GOLD {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 35
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 6
  avoid_forest_zone 4
}
```

I have read it, not played it: generate it once and look.

---

### 711

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> /* ====================== GIGANTIC */
> if GIGANTIC_MAP
>
>   if INFINITE_RESOURCES
>   else
>
> create_object GOLD
> {
>   number_of_objects          7
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 20
> }
>
> create_object GOLD
> {
>   number_of_objects          7
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 21
> }
>
> create_object GOLD
> {
>   number_of_objects          7
>   group_variance             1
>   group_placement_radius     2
>   set_tight grouping
>   set_gaia_object_only
>   place_on_specific_land_id 22
> }
>
> create_object STONE
> {
>   number_of_objects          8
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 23
> }
>
> create_object STONE
> {
>   number_of_objects          8
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 24
> }
>
>   endif
> endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object GOLD
{
  number_of_objects          7
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 22
}
```

**2.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object STONE
{
  number_of_objects          8
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 23
}
```

I found nothing else wrong in what you sent.

---

### 712

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
> /* Map Straggler trees */
> if DEATH_MATCH
> else
> create_object SNOW_PINE_TREE
> {
>   if EMPIRE_WARS
>     number_of_objects rnd(14, 17)
>     min_distance_to_players 35
>   else
>     number_of_objects 30
>     min_distance_to_players 8
>   endif
>   set_circular_placement
>   set_gaia_object_only
>   set_scaling_to_map_size
>   avoid_actor_area 12
>   avoid_actor_area 14
>   avoid_actor_area 61
>   avoid_actor_area 62
>   avoid_actor_area 63
>   avoid_actor_area 65
>   avoid_actor_area 66
>   avoid_actor_area 67
>   avoid_forest_zone 2
> }
> endif
>
> /* Standard birds */
> create_object HAWK
> {
>   number_of_objects 4
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(14, 17)` falls in two. Write it in one piece: `rnd(14,17)`.

The piece mended:

```rms
create_object SNOW_PINE_TREE
{
  if EMPIRE_WARS
    number_of_objects rnd(14,17)
    min_distance_to_players 35
  else
    number_of_objects 30
    min_distance_to_players 8
  endif
  set_circular_placement
  set_gaia_object_only
  set_scaling_to_map_size
  avoid_actor_area 12
  avoid_actor_area 14
  avoid_actor_area 61
  avoid_actor_area 62
  avoid_actor_area 63
  avoid_actor_area 65
  avoid_actor_area 66
  avoid_actor_area 67
  avoid_forest_zone 2
}
```

Everything else may stay as it is. Generate the map and see.

---

### 713

> **They ask:** Does this hold together?
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
>   terrain_type  GRASS
>   land_percent                     100
>   base_size                        13
>   border_fuzziness                 15
>   clumping_factor                  15
>   left_border                      20
>   right_border                     20
>   top_border                       20
>   bottom_border                    0
>   zone 1
>   other_zone_avoidance_distance    7
> }
>
> create_land
> {
>   terrain_type  GRASS
>   land_percent                     1
>   base_size                        1
>   left_border                      0
>   right_border                     0
>   top_border                       0
>   bottom_border                    80
>   border_fuzziness                 15
>   clumping_factor                  15
>   other_zone_avoidance_distance    9
>   land_id                          330
> }
>
> create_land
> {
>   terrain_type  GRASS
>   land_percent                     1
>   base_size                        1
>   left_border                      0
>   right_border                     0
>   top_border                       0
>   bottom_border                    80
>   border_fuzziness                 15
>   clumping_factor                  15
>   other_zone_avoidance_distance    9
>   land_id                          330
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 3 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 714

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 68
>   max_distance_to_players 68
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 69
>   max_distance_to_players 69
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_scaling_to_map_size
>   min_distance_to_players 70
>   max_distance_to_players 70
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 71
>   max_distance_to_players 71
>   resource_delta -700
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own FORAGE, so `set_place_for_every_player` needs it beside it, or nothing is placed.

So it should stand:

```rms
create_object FORAGE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 70
  max_distance_to_players 70
  resource_delta -25
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 715

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <TERRAIN_GENERATION>
> /*
>    create_terrain LAYER_F
> {
>   base_terrain                   LAYER_C
>   number_of_clumps               10
>   land_percent                   4
>   set_scale_by_groups
> terrain_mask 1
> }
> */
>
>    create_terrain LAYER_E
> {
> if PH_FROZEN
>   base_terrain         LAYER_A
> else
>   base_terrain         LAYER_C
> endif
>   number_of_clumps               10
>   land_percent                   5
>   set_scale_by_groups
> terrain_mask 1
> }
>
>    create_terrain LAYER_B
> {
> if PH_FROZEN
>   base_terrain         LAYER_A
> else
>   base_terrain         LAYER_C
> endif
>   number_of_clumps               10
> if PH_FROZEN
>   Land_Percent                   4
> else
>   land_percent                   18
> endif
>   set_scale_by_groups
> terrain_mask 1
> }
> ```

**Vitruvius:** Wrong:

```rms
Land_Percent                   4
```

Right:

```rms
land_percent                   4
```

Commands are written in small letters only. `Land_Percent` is not the same word as `land_percent`, so the game does not know it.

---

### 716

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> /* Far Gold */
> create_object GOLD
> {
>   number_of_objects         rnd(3,5)  /* How many GOLD tiles per group */
>   number_of_groups           3    /* How many groups of GOLD per player */
>   set_scaling_to_map_size
>   actor_area_to_place_in         69    // Must be placed within actor area 69
>   set_tight_grouping              /* Grouping type set to tight for this GOLD */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   avoid_forest_zone           1    /* Avoid FOREST tile to prevent trapped Resource */
>   enable_tile_shuffling            /* Increases randomness of object positions */
> }
> /* Far Stone */
> create_object STONE
> {
>   number_of_objects         rnd(3,5)  /* How many STONE tiles per group */
>   number_of_groups           3    /* How many groups of STONE per player */
>   set_scaling_to_map_size
>   actor_area_to_place_in         69    /* Must be placed within actor area 69 */
>   set_tight_grouping              /* Grouping type set to tight for this STONE */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   avoid_forest_zone           1    /* Avoid FOREST tile to prevent trapped Resource */
>   enable_tile_shuffling            /* Increases randomness of object positions */
> }
> /* Relic Placement */
> create_object RELIC
> {
>   number_of_objects           2    /* Number of RELIC per-player */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   set_place_for_every_player          /* Places RELIC for each player land */
>   min_distance_to_players       32    /* Minimum distance of RELIC generation from land origin */
>   max_distance_to_players       16    /* Maximum distance of RELIC generation from land origin */
>   temp_min_distance_group_placement   20    /* Avoid placement of this create_object type within 20 tiles */
>   avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped RELIC */
>   enable_tile_shuffling            /* Increases randomness of object positions */
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* Must be placed within actor area 69 */
```

**2.** `RELIC` must lie at least 32 tiles from the players and at most 16. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object RELIC
{
  number_of_objects           2    /* Number of RELIC per-player */
  set_gaia_object_only            /* Required for gaia objects placed per-player */
  set_place_for_every_player          /* Places RELIC for each player land */
  min_distance_to_players       16    /* Minimum distance of RELIC generation from land origin */
  max_distance_to_players       32    /* Maximum distance of RELIC generation from land origin */
  temp_min_distance_group_placement   20    /* Avoid placement of this create_object type within 20 tiles */
  avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped RELIC */
  enable_tile_shuffling            /* Increases randomness of object positions */
}
```

The rest is in order.

---

### 717

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <TERRAIN_GENERATION>
> if WINTER_MAP
>  create_terrain ICE
> {
>   base_terrain                   WATER
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   4
>   clumping_factor         40
>   set_scale_by_groups
> }
> elseif SUMMER_MAP
>  create_terrain BEACH
> {
>   base_terrain                   WATER
>   number_of_clumps               10
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   clumping_factor         40
>   set_scale_by_size
> }
> endif
>
>
> create_elevation        7
> {
>   base_terrain                DIRT
>   number_of_clumps     15
>   number_of_tiles     2200
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> <CLIFF_GENERATION>
> min_number_of_cliffs 30
> max_number_of_cliffs 60
> min_length_of_cliff  5
> max_length_of_cliff  20 #define STANDARD_RESOURCES
> if TINY_MAP #define TEAM_RANDOM
> elseif SMALL_MAP #define TEAM_RANDOM
> endif
>  #define TEAM_RANDOM
> ```

**Vitruvius:** `create_elevation 7` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

Put this in its place:

```rms
<ELEVATION_GENERATION>

create_elevation        7
{
  base_terrain                DIRT
  number_of_clumps     15
  number_of_tiles     2200
  set_scale_by_groups
  set_scale_by_size
}
```

The rest of the piece is sound. The game has the last word.

---

### 718

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <OBJECTS_GENERATION>
> /* medium gold */
> create_object GOLD {
>   ignore_terrain_restrictions
>   terrain_to_place_on SNOW_LIGHT
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start random
>     percent_chance 50
>       min_distance_to_players 17
>       max_distance_to_players 22
>     percent_chance 50
>       min_distance_to_players 20
>       max_distance_to_players 25
>   end_random
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 2
>   avoid_actor_area 1
> }
>
> /* far gold */
> /* using a trick to enable spawning even though the town center is on a water terrain */
> create_object GOLD {
>   ignore_terrain_restrictions
>   terrain_to_place_on SNOW_LIGHT
>   number_of_objects 4
>   group_placement_radius 3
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
>   max_distance_to_other_zones 4
>   avoid_forest_zone 2
>   avoid_actor_area 1
> }
>
> /* near stone */
> /* using a trick to enable spawning even though the town center is on a water terrain */
> create_object STONE {
>   ignore_terrain_restrictions
>   terrain_to_place_on SNOW_LIGHT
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
>   avoid_forest_zone 2
>   avoid_actor_area 1
> }
> ```

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Put this in its place:

```rms
create_object GOLD {
  ignore_terrain_restrictions
  terrain_to_place_on SNOW_LIGHT
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  start_random
    percent_chance 50
      min_distance_to_players 17
      max_distance_to_players 22
    percent_chance 50
      min_distance_to_players 20
      max_distance_to_players 25
  end_random
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 4
  avoid_forest_zone 2
  avoid_actor_area 1
}
```

I have read it, not played it: generate it once and look.

---

### 719

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
>   land_id 1
>   terrain_type GRASS
>   land_percent 100
>   base_size 13
>   border_fuzziness 15
>   clumping_factor 15
>   left_border 16
>   right_border 16
>   top_border 16
>   bottom_border 0
>   zone 1
>   other_zone_avoidance_distance 5
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 0
>   right_border 0
>   top_border 0
>   bottom_border 84
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 330
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   number_of_tiles 900
>   base_size 1
>   left_border 0
>   right_border 0
>   top_border 0
>   bottom_border 84
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 330
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 0
>   right_border 0
>   top_border 0
>   bottom_border 84
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 331
> }
>
> create_land
> {
>   terrain_type GRASS2
>   land_percent 1
>   base_size 1
>   left_border 0
>   right_border 0
>   top_border 0
>   bottom_border 84
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 9
>   land_id 331
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 100
  base_size 13
  border_fuzziness 15
  clumping_factor 15
  left_border 16
  right_border 16
  top_border 16
  bottom_border 0
  zone 1
  other_zone_avoidance_distance 5
}
```

**2.** You give the size of `create_land` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_land
{
  terrain_type GRASS2
  land_percent 1
  base_size 1
  left_border 0
  right_border 0
  top_border 0
  bottom_border 84
  border_fuzziness 15
  clumping_factor 15
  other_zone_avoidance_distance 9
  land_id 330
}
```

The rest is in order.

---

### 720

> **They ask:** Something in here is broken.
>
> ```rms
> <LAND_GENERATION>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 64
>     base_size 4
>     clumping_factor 15
>     other_zone_avoidance_distance 2
>
>     if TINY_MAP
>       circle_radius 38 0
>     elseif SMALL_MAP
>       circle_radius 38 0
>     elseif MEDIUM_MAP
>       circle_radius 38 0
>     elseif LARGE_MAP
>       circle_radius 38 0
>     elseif HUGE_MAP
>       circle_radius 38 0
>     elseif GIGANTIC_MAP
>       circle_radius 39 0
>     elseif LUDIKRIS_MAP
>       circle_radius 40 0
>     endif
>   }
>
> <ELEVATION_GENERATION>
>
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     if TINY_MAP
>       number_of_tiles 358
>       number_of_clumps 67
>     elseif SMALL_MAP
>       number_of_tiles 538
>       number_of_clumps 101
>     elseif MEDIUM_MAP
>       number_of_tiles 717
>       number_of_clumps 134
>     elseif LARGE_MAP
>       number_of_tiles 1024
>       number_of_clumps 192
>     elseif HUGE_MAP
>       number_of_tiles 1229
>       number_of_clumps 230
>     elseif GIGANTIC_MAP
>       number_of_tiles 1485
>       number_of_clumps 278
>     elseif LUDIKRIS_MAP
>       number_of_tiles 5888
>       number_of_clumps 1104
>     endif
>   }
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
>   create_terrain SNOW
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     height_limits 12 16
>   }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

The piece mended:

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

Everything else may stay as it is. Generate the map and see. I take for granted that `SPAWN_TERRAIN`, `BASE_TERRAIN` are defined in a part you did not send.

---

### 721

> **They ask:** Something is incomplete here.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps set_scale_by_groups }
>   create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
> ```

**Vitruvius:** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 512, so change it if you meant another.

Mended:

```rms
create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

The rest of the piece is sound. The game has the last word. I take for granted that `NORTHERN_TERRAIN` is defined in a part you did not send.

---

### 722

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_ROCK {
>   base_terrain GRASS2
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 10
> }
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
> }
> terrain_mask 1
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

**1.** `terrain_mask 1` stands below the `}` of `create_terrain GRAVEL`, outside every block, and there it means nothing. It belongs inside.

```rms
create_terrain GRAVEL {
  base_terrain DLC_ROCK
  land_percent 100
  number_of_clumps 9320
  terrain_mask 1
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

I have read it, not played it: generate it once and look. I take for granted that `GRAVEL`, `BUSH_FOREST`, `MUD`, `DEAD_FARM` are defined in a part you did not send.

---

### 723

> **They ask:** I want 4 to 7 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> /* - reserved for castle areas
> create_object GUARD_AMAZONARCHER
> {
>   number_of_objects 999
>   set_gaia_object_only
>   temp_min_distance_group_placement 6
>   actor_area_to_place_in 8140
>   set_gaia_unconvertible
> }
> */
>
> create_object BARRACKS
> {
> if TINY_MAP
>   number_of_objects rnd(4, 7)
> elseif SMALL_MAP
>   number_of_objects 8
> elseif MEDIUM_MAP
>   number_of_objects 10
> elseif LARGE_MAP
>   number_of_objects 15
> elseif HUGE_MAP
>   number_of_objects 20
> elseif GIGANTIC_MAP
>   number_of_objects 24
> elseif LUDIKRIS_MAP
>   number_of_objects 80
> endif
>   set_gaia_object_only
>   temp_min_distance_group_placement 27
>   actor_area_to_place_in 8140
>   min_distance_group_placement 3
> }
>
> create_object STABLE
> {
> if TINY_MAP
>   number_of_objects 5
> elseif SMALL_MAP
>   number_of_objects 8
> elseif MEDIUM_MAP
>   number_of_objects 10
> elseif LARGE_MAP
>   number_of_objects 15
> elseif HUGE_MAP
>   number_of_objects 20
> elseif GIGANTIC_MAP
>   number_of_objects 24
> elseif LUDIKRIS_MAP
>   number_of_objects 80
> endif
>   set_gaia_object_only
>   temp_min_distance_group_placement 27
>   actor_area_to_place_in 8140
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(4, 7)` falls in two. Write it in one piece: `rnd(4,7)`.

Mended:

```rms
create_object BARRACKS
{
if TINY_MAP
  number_of_objects rnd(4,7)
elseif SMALL_MAP
  number_of_objects 8
elseif MEDIUM_MAP
  number_of_objects 10
elseif LARGE_MAP
  number_of_objects 15
elseif HUGE_MAP
  number_of_objects 20
elseif GIGANTIC_MAP
  number_of_objects 24
elseif LUDIKRIS_MAP
  number_of_objects 80
endif
  set_gaia_object_only
  temp_min_distance_group_placement 27
  actor_area_to_place_in 8140
  min_distance_group_placement 3
}
```

The rest of the piece is sound. The game has the last word.

---

### 724

> **They ask:** Please check this before I share the map.
>
> ```rms
> <OBJECTS_GENERATION>
> if TROPICAL_MAP
> create_object JAGUAR
> {
>   number_of_groups          3
>   set_loose_grouping
> start_random
> percent_chance 75
>   number_of_objects 1
> percent_chance 25
>   number_of_objects 2
> end_random
>
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players    40
>   max_distance_to_players    120
> }
> else
> create_object WOLF
> {
>   number_of_groups          3
>   set_loose_grouping
> start_random
> percent_chance 75
>   number_of_objects 1
> percent_chance 25
>   number_of_objects 2
> end_random
>
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players    40
>   max_distance_to_players    120
> }
> endif
> ```

**Vitruvius:** I find no fault in it: every one of the 2 blocks is closed, each `if` has its `endif` and the lots are closed and make a full hundred, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 725

> **They ask:** Is a comment able to break a map?
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
>   terrain_type GRASS2
>   land_percent 100
>   base_size 14
>   border_fuzziness 12
> set_zone_by_team
> other_zone_avoidance_distance 15
> }
>
> create_land
> {
>   terrain_type GRASS3
>   land_percent 100
>   border_fuzziness 12
> bottom_border 30
> top_border 30
> left_border 30
> right_border 30
> other_zone_avoidance_distance 8
> }
>
> /* *********************************** */
> <TERRAIN_GENERATION>
>
> create_terrain SNOW
> {
> base_terrain GRASS3
> land_percent 100
> spacing_to_other_terrain_types 6
> }
>
> create_terrain FOREST
> {
> base_terrain GRASS2
> land_percent 12
> number_of_clumps 100
> spacing_to_other_terrain_types 4
> set_avoid_player_start_areas
> }
>
> create_terrain WATER
> {
> base_terrain GRASS2
> land_percent 8
> number_of_clumps 15
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> /*MIXING WATER */
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps 6
> spacing_to_other_terrain_types 3
> land_percent 40
> }
>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> number_of_clumps 6
> spacing_to_other_terrain_types 5
> land_percent 5
> }
>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> number_of_clumps 20
> spacing_to_other_terrain_types 1
> land_percent 1
> }
>
> create_terrain MED_WATER
> {
> base_terrain DEEP_WATER
> number_of_clumps 30
> spacing_to_other_terrain_types 1
> land_percent 1
> }
> ```

**Vitruvius:** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

The piece mended:

```rms
/* MIXING WATER */
```

I found nothing else wrong in what you sent.

---

### 726

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain XIANGNING_PLACEHOLDER { base_terrain RICE_FARM_EMPTY land_percent 100 number_of_clumps 512 }
>   create_terrain MONGOLIA_PLACEHOLDER { base_terrain BLACK land_percent 100 number_of_clumps 512 }
>   create_terrain CHINA_PLACEHOLDER { base_terrain RICE_FARM land_percent 100 number_of_clumps 512 }
>   create_terrain XIANGNING_PLACEHOLDER { base_terrain RICE_FARM_EMPTY land_percent 100 number_of_clumps 512 }
>   create_terrain MONGOLIA_PLACEHOLDER { base_terrain BLACK land_percent 100 number_of_clumps 512 }
>   create_terrain CHINA_PLACEHOLDER { base_terrain RICE_FARM land_percent 100 number_of_clumps 512 }
>   create_terrain XIANGNING_PLACEHOLDER { base_terrain RICE_FARM_EMPTY land_percent 100 number_of_clumps 512 }
>   create_terrain MONGOLIA_PLACEHOLDER { base_terrain BLACK land_percent 100 number_of_clumps 512 }
>   create_terrain CHINA_PLACEHOLDER { base_terrain RICE_FARM land_percent 100 number_of_clumps 512 }
>   create_terrain XIANGNING_PLACEHOLDER { base_terrain RICE_FARM_EMPTY land_percent 100 number_of_clumps 512 }
>   create_terrain MONGOLIA_PLACEHOLDER { base_terrain BLACK land_percent 1000 number_of_clumps 512 }
>   create_terrain CHINA_PLACEHOLDER { base_terrain RICE_FARM land_percent 100 number_of_clumps 512 }
> ```

**Vitruvius:** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

So it should stand:

```rms
create_terrain MONGOLIA_PLACEHOLDER { base_terrain BLACK land_percent 100 number_of_clumps 512 }
```

The rest of the piece is sound. The game has the last word. I take for granted that `XIANGNING_PLACEHOLDER`, `RICE_FARM_EMPTY`, `MONGOLIA_PLACEHOLDER`, `CHINA_PLACEHOLDER` are defined in a part you did not send.

---

### 727

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   DIRT2
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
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
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The block of `create_terrain DLC_JUNGLEGRASS` is closed one line too early, and `number_of_clumps               100` is left outside. A setting counts only between the braces.

```rms
create_terrain DLC_JUNGLEGRASS
{
  base_terrain                   DIRT2
  spacing_to_other_terrain_types 0
  land_percent                   100
  number_of_clumps               100
}
```

**2.** A `}` has been lost at the end of `create_terrain DLC_JUNGLEGRASS`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_terrain DLC_JUNGLEGRASS
{
  base_terrain                   DIRT3
  spacing_to_other_terrain_types 0
  land_percent                   100
  number_of_clumps               100
}
```

Everything else may stay as it is. Generate the map and see.

---

### 728

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <ELEVATION_GENERATION>
>   create_elevation 2
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     number_of_tiles (2048 * MAPSCALE_AREA)
>     number_of_clumps (24 * MAPSCALE_AREA)
>
>     spacing 3
>   }
>
> <CLIFF_GENERATION>
>   #include_drs includes/cliffs.inc
>   cliff_type CLIFF_TYPE
>
> <TERRAIN_GENERATION>
>   #include_drs includes/colour.inc
>   color_correction COLOUR_MOOD
>
>   create_terrain MIDDLE_TERRAIN
>   {
>     base_terrain MIDDLE_FOREST
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>   terrain_to_place_on GRASS
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_specific_terrain SPAWN_TERRAIN 11
>   }
>
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
> ```

**Vitruvius:** `terrain_to_place_on GRASS` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

So it should stand:

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain BASE_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_specific_terrain SPAWN_TERRAIN 11
}
```

The rest is in order. I take for granted that `BASE_TERRAIN`, `MIDDLE_TERRAIN`, `MIDDLE_FOREST`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 729

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain WATER_MEDIUM
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_gropus
>     spacing_to_other_terrain_types 3
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_MEDIUM
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain WATER_MEDIUM
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain WATER_MEDIUM
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_MEDIUM
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain WATER_MEDIUM
>     land_percent 2
>     number_of_clumps 64
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain WATER_MEDIUM { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
> ```

**Vitruvius:** Wrong:

```rms
set_scale_by_gropus
```

Right:

```rms
set_scale_by_groups
```

`set_scale_by_gropus` is no command; the name is `set_scale_by_groups`. The game says nothing about it: it passes over the word, and the setting is lost.

---

### 730

> **They ask:** Something in here is broken.
>
> ```rms
> <PLAYER_SETUP>
> ai_info_map_type MEDITERRANEAN 0 0 0
> behavior_version 1
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain GRASS
>
> create_player_lands {
>   land_id 9
>   terrain_type GRASS_CLIFFS
>   land_percent 10
>   base_size 8
>   top_border 10
>   right_border 10
>   left_border 10
>   bottom_border 10
>   border_fuzziness 2
>   circle_radius 41 0
>   zone 1
> }
>
> /* center */
> create_land {
>   terrain_type GRAVEL_DESERT
>   land_percent 100
>   base_size 1
>   top_border 22
>   right_border 22
>   left_border 22
>   bottom_border 22
>   border_fuzziness 100
>   land_position 50 50
> }
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> color_correction CC_JUNGLE
>
> create_terrain GRASS {
>   base_terrain GRASS_CLIFFS
>   land_percent 100
>   number_of_clumps 999
>   set_avoid_player_start_areas
>   terrain_mask 2
> }
>
> create_terrain GRASS {
>   base_terrain GRAVEL_DESERT
>   land_percent 100
>   number_of_clumps 999
>   terrain_mask 1
> }
>
> create_terrain GRAVEL_DRY {
>   base_terrain GRAVEL_DESERT
>   land_percent 100
>   number_of_clumps 999
>   spacing_to_other_terrain_types 4
>   terrain_mask 2
> }
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

So it should stand:

```rms
create_player_lands {
  terrain_type GRASS_CLIFFS
  land_percent 10
  base_size 8
  top_border 10
  right_border 10
  left_border 10
  bottom_border 10
  border_fuzziness 2
  circle_radius 41 0
  zone 1
}
```

I have read it, not played it: generate it once and look. I take for granted that `GRASS_CLIFFS`, `GRAVEL_DRY` are defined in a part you did not send.

---

### 731

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
>   land_id 4
>   terrain_type  GRASS
>   land_percent                     30
>   right_border                     4
>   left_border                      4
>   top_border                       4
>   bottom_border                    4
>   base_size                        15
>   border_fuzziness                 15
>   clumping_factor                  15
> }
>
> create_land
> {
>   terrain_type  WATER
>   land_percent                     10
>   right_border                     35
>   left_border                      35
>   top_border                       35
>   bottom_border                    35
>   base_size                        10
>   border_fuzziness                 15
>   clumping_factor                  15
>   other_zone_avoidance_distance     4
> }
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
  terrain_type  GRASS
  land_percent                     30
  right_border                     4
  left_border                      4
  top_border                       4
  bottom_border                    4
  base_size                        15
  border_fuzziness                 15
  clumping_factor                  15
}
```

**2.** There is one `}` too many: the block of `create_land` is already closed when it comes.

```rms
create_land
{
  terrain_type  WATER
  land_percent                     10
  right_border                     35
  left_border                      35
  top_border                       35
  bottom_border                    35
  base_size                        10
  border_fuzziness                 15
  clumping_factor                  15
  other_zone_avoidance_distance     4
}
```

The rest of the piece is sound. The game has the last word.

---

### 732

> **They ask:** One thing on this map looks wrong, and I get no error.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object RANDOM_BURNED_BUILDING {
> set_scaling_to_map_size
> number_of_objects 1
> number_of_groups 25
> temp_min_distance_group_placement 5
> terrain_to_place_on DLC_ROADGRVAEL
> avoid_actor_area 5
> avoid_actor_area 9999
> avoid_actor_area 700
> avoid_actor_area 5000
> actor_area 660
> actor_area_radius 3
> second_object FLAME1
> }
>
> create_object HOUSE_RUBBLE3 {
> set_scaling_to_map_size
> number_of_objects 1
> number_of_groups 25
> temp_min_distance_group_placement 5
> set_gaia_object_only
> set_gaia_unconvertible
> make_indestructible
> terrain_to_place_on DLC_ROADGRAVEL
> avoid_actor_area 5
> avoid_actor_area 9999
> avoid_actor_area 700
> avoid_actor_area 5000
> actor_area 660
> actor_area_radius 3
> min_distance_to_map_edge 2
> }
> ```

**Vitruvius:** There is no `DLC_ROADGRVAEL`. The name is `DLC_ROADGRAVEL`. The game does not complain of a name it does not know, so you only see it on the map.

The piece mended:

```rms
create_object RANDOM_BURNED_BUILDING {
set_scaling_to_map_size
number_of_objects 1
number_of_groups 25
temp_min_distance_group_placement 5
terrain_to_place_on DLC_ROADGRAVEL
avoid_actor_area 5
avoid_actor_area 9999
avoid_actor_area 700
avoid_actor_area 5000
actor_area 660
actor_area_radius 3
second_object FLAME1
}
```

The rest is in order. I take for granted that `RANDOM_BURNED_BUILDING`, `FLAME1`, `HOUSE_RUBBLE3` are defined in a part you did not send.

---

### 733

> **They ask:** Does this hold together?
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type DESERT
>   land_percent 100
>   top_border 85
>   bottom_border 0
>   right_border 0
>   left_border 85
> }
> create_land
> {
>   terrain_type DESERT
>   land_percent 100
>   top_border 0
>   bottom_border 85
>   right_border 85
>   left_border 0
> }
> create_land
> {
>   terrain_type DESERT
>   land_percent 100
>   top_border 85
>   bottom_border 0
>   right_border 85
>   left_border 0
> }
> create_land
> {
>   terrain_type DESERT
>   land_percent 100
>   top_border 0
>   bottom_border 85
>   right_border 0
>   left_border 85
> }
>
> <ELEVATION_GENERATION>
>
> <ELEVATION_GENERATION>
> create_elevation 7
> {
>   base_terrain GRASS2
>   number_of_tiles 9999
>   spacing 2
> }
>
> <TERRAIN_GENERATION>
> create_terrain JUNGLE
> {
>   base_terrain GRASS2
>   land_percent 100
>   spacing_to_other_terrain_types 4
> }
> create_terrain ROCKS
> {
>   base_terrain JUNGLE
>   land_percent 100
>   spacing_to_other_terrain_types 10
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 7 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `ROCKS` is defined in a part you did not send. So I change nothing. I will not invent a fault to please you.

---

[Next page](wounds_v1_26.md)
