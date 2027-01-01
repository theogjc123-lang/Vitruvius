# Bug and cure: real maps, broken and mended, page 18 of 35

### 499

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> /* default straggler trees */
> if DEATH_MATCH
> elseif DEFEND_WONDER
> elseif EMPIRE_WARS
> else
> create_object OAKTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   set_circular_placement
>   min_distance_group_placement 1
> }
> create_object OAKTREE {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
> endif
>
> /* near forage */
> create_object FORAGE
> {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 10
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 1
> }
>
> /* near gold */
> create_object GOLD
> {
>   number_of_objects 7
>   group_placement_radius 2
>   set_tight grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 10
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 1
> }
>
> /* medium gold */
> create_object GOLD
> {
>   number_of_objects 4
>   number_of_groups 2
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
> /* near stone */
> create_object STONE
> {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 10
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 1
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The block of `create_object OAKTREE` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_object OAKTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
  min_distance_group_placement 1
}
```

**2.** `set_gaia_object_only` is missing. No player can own FORAGE, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object FORAGE
{
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 10
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 1
}
```

**3.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object GOLD
{
  number_of_objects 7
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 10
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 1
}
```

The rest of the piece is sound. The game has the last word.

---

### 500

> **They ask:** Look at my numbers, please. Is one impossible?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SECOND_TRANSITION
>   {
>     base_terrain OUTSIDE_TERRAIN
>     land_percent 600
>     number_of_clumps 80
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
>     land_percent 2
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain SECOND_TRANSITION
>     land_percent 2
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain FORAGE_TERRAIN
>   {
>     base_terrain OUTSIDE_TERRAIN
>     land_percent 6
>     number_of_clumps 32
>     set_scale_by_groups
>   }
> ```

**Vitruvius:** `land_percent 600` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 6; look whether that is what you wanted.

The piece mended:

```rms
create_terrain SECOND_TRANSITION
{
  base_terrain OUTSIDE_TERRAIN
  land_percent 6
  number_of_clumps 80
  set_scale_by_groups
  terrain_mask 1
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `SECOND_TRANSITION`, `OUTSIDE_TERRAIN`, `BASE_TERRAIN`, `FIRST_TRANSITION`, `FORAGE_TERRAIN` are defined in a part you did not send.

---

### 501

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
> }
> beach_terrain BEACH_TERRAIN
>
>   create_terrain MIDDLE_EDGE
>   {
>     base_terrain MIDDLE_TERRAIN
>     number_of_tiles (32 * MAPSCALE_SIDE)
>     number_of_clumps (32 * MAPSCALE_SIDE)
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
> ```

**Vitruvius:** `beach_terrain BEACH_TERRAIN` stands below the `}` of `create_terrain PLACEHOLDER_TERRAIN_A`, outside every block, and there it means nothing. It belongs inside.

Put this in its place:

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain MIDDLE_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 1
  beach_terrain BEACH_TERRAIN
}
```

The rest is in order. I take for granted that `MIDDLE_TERRAIN`, `BEACH_TERRAIN`, `MIDDLE_EDGE` are defined in a part you did not send.

---

### 502

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> /* Straggler trees - decorative forest trees around each player's base */
> create_object STRAGGLER
> {
>
>   number_of_objects             50  /* 50 forest trees per player */
>   set_gaia_object_only              /* Required for gaia objects placed per-player */
>   set_place_for_every_player        /* Places trees for each player land */
>   min_distance_to_players       10   /* 5 tiles from land origin */
>   max_distance_to_players       5  /* 10 tiles from land origin */
>   set_circular_placement            /* Uses circular distance instead of square */
>   min_distance_group_placement  0   /* No minimum distance between group members */
> }
> /* Regicide game mode - spawns King unit when Regicide is active */
> if REGICIDE
> create_object KING
> {
>   set_place_for_every_player      /* Places King for each player land */
>   find_closest                     /* Placed at closest valid location to land origin */
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** In `create_object STRAGGLER` the least distance, 10, is greater than the greatest, 5. The game finds no such place and lays nothing, without a word.

```rms
create_object STRAGGLER
{

  number_of_objects             50  /* 50 forest trees per player */
  set_gaia_object_only              /* Required for gaia objects placed per-player */
  set_place_for_every_player        /* Places trees for each player land */
  min_distance_to_players       5   /* 5 tiles from land origin */
  max_distance_to_players       10  /* 10 tiles from land origin */
  set_circular_placement            /* Uses circular distance instead of square */
  min_distance_group_placement  0   /* No minimum distance between group members */
}
```

**2.** `if REGICIDE` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
if REGICIDE
create_object KING
{
  set_place_for_every_player      /* Places King for each player land */
  find_closest                     /* Placed at closest valid location to land origin */
}
endif
```

Nothing else here troubles me. Try it in the game.

---

### 503

> **They ask:** Do capitals matter in a map script?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain MOUNTAIN_TERRAIN { base_terrain MOUNTAIN_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain MOUNTAIN_TERRAIN { Base_Terrain MOUNTAIN_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>   create_terrain MOUNTAIN_TERRAIN { base_terrain MOUNTAIN_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
>
>   create_terrain MOUNTAIN_TERRAIN_BLEND_C
>   {
>     base_terrain MOUNTAIN_TERRAIN
>     land_percent 1
>     number_of_clumps 64
>     set_scale_by_groups
>     clumping_factor -10
>     spacing_to_other_terrain_types 1
>     terrain_mask 1
>   }
>
>   create_terrain MOUNTAIN_TERRAIN_BLEND_A
>   {
>     base_terrain MOUNTAIN_TERRAIN
>     land_percent 4
>     number_of_clumps 128
>     set_scale_by_groups
>     clumping_factor -10
>     spacing_to_other_terrain_types 1
>     terrain_mask 1
>   }
> ```

**Vitruvius:** `Base_Terrain` has capitals, and this language tells large letters from small ones. Commands are written small: `base_terrain`.

Put this in its place:

```rms
create_terrain MOUNTAIN_TERRAIN { base_terrain MOUNTAIN_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
```

The rest of the piece is sound. The game has the last word. I take for granted that `MOUNTAIN_TERRAIN`, `MOUNTAIN_FOREST`, `MOUNTAIN_TERRAIN_BLEND_C`, `MOUNTAIN_TERRAIN_BLEND_A` are defined in a part you did not send.

---

### 504

> **They ask:** Is anything wrong here?
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type                     LAYER_C
>   land_percent                     100
>   base_size                          12
> if TINY_MAP
>   top_border   26
>   bottom_border 26
>   left_border 26
>   right_border 26
> elseif SMALL_MAP
>   top_border   27
>   bottom_border 27
>   left_border 27
>   right_border 27
> elseif MEDIUM_MAP
>   top_border   28
>   bottom_border 28
>   left_border 28
>   right_border 28
> else
>   top_border   31
>   bottom_border 31
>   left_border 31
>   right_border 31
> endif
>   border_fuzziness                   15
>   zone                             1
>   other_zone_avoidance_distance    7
>   clumping_factor                 100
> }
>
> create_land
> {
>   terrain_type                     LAYER_C
>   land_percent                     100
>   base_size                          12
> if TINY_MAP
>   top_border   26
>   bottom_border 26
>   left_border 26
>   right_border 26
> elseif SMALL_MAP
>   top_border   27
>   bottom_border 27
>   left_border 27
>   right_border 27
> elseif MEDIUM_MAP
>   top_border   28
>   bottom_border 28
>   left_border 28
>   right_border 28
> else
>   top_border   31
>   bottom_border 31
>   left_border 31
>   right_border 31
> endif
>   border_fuzziness                   15
>   zone                             1
>   other_zone_avoidance_distance    7
>   clumping_factor                 100
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 505

> **They ask:** Can you mend this?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object TUNA
> {
> if CAPTAINFINDECENT
>   number_of_objects 13
> elseif CAPTAINFINBAD
>   number_of_objects 6
> elseif CAPTAINFINOUCH
>   number_of_objects 5
> endif
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>      min_distance_group_placement 4
> }
> create_object SNAPPER
> {
> if CAPTAINFINDECENT
>   number_of_objects 13
> else if CAPTAINFINBAD
>   number_of_objects 6
> elseif CAPTAINFINOUCH
>   number_of_objects 5
> endif
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      min_distance_group_placement 4
> }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

So it should stand:

```rms
create_object SNAPPER
{
if CAPTAINFINDECENT
  number_of_objects 13
elseif CAPTAINFINBAD
  number_of_objects 6
elseif CAPTAINFINOUCH
  number_of_objects 5
endif
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     min_distance_group_placement 4
}
```

Everything else may stay as it is. Generate the map and see.

---

### 506

> **They ask:** Did I define this rightly?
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
> #const CRATER_LAYER_C = 76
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

**Vitruvius:** `#const` takes no `=`. Only spaces stand between the name and its number.

Mended:

```rms
#const CRATER_LAYER_C 76
```

The rest is in order.

---

### 507

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> if EW_DARK
>
> create_object SCOUT
> {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_ot_players 7
>   set_circular_placement
>   min_distance_group_placement 1
> }
>
> else
>
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 5
>   max_distance_to_players 6
>   set_circular_placement
> }
>
> if REGICIDE  create_object KING
> else create_object SCOUT
> endif
> {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 5
>   set_circular_placement
> }
>
> if REGICIDE
>   create_object VILLAGER {
>     number_of_objects 7
>     set_place_for_every_player
>     min_distance_to_players 6
>     max_distance_to_players 8
>     set_circular_placement
>   }
> }
>   create_object CASTLE {
>     set_place_for_every_player
>     min_distance_to_players 9
>     max_distance_to_players 11
>     set_circular_placement
>     min_distance_group_placement 2
>   }
> endif
>
> endif
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `max_distance_ot_players` is no command; the name is `max_distance_to_players`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_object SCOUT
{
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 1
}
```

**2.** In `create_object SCOUT endif` the least distance, 6, is greater than the greatest, 5. The game finds no such place and lays nothing, without a word.

```rms
else create_object SCOUT
endif
{
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 6
  set_circular_placement
}
```

**3.** After `create_object VILLAGER` stands a second `}` that closes nothing. Take it out.

```rms
create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
}
```

I found nothing else wrong in what you sent.

---

### 508

> **They ask:** Something in here is broken.
>
> ```rms
> <CONNECTION_GENERATION>
> /* custom beach code */
> create_connect_all_lands {
> replace_terrain BEACH SANDBANK_TERRAIN
> terrain_size PLAYER_LAND_TERRAIN 960 0
> }
>
> /* ===================================================================================================
> <OBJECTS_GENERATION>
>
> create_object SWAMP_FILLER_TREE {
>   terrain_to_place_on SWAMP_FOREST
>   number_of_objects 9320
>   set_scaling_to_map_size
> }
>
> create_object REED_TREE {
>   terrain_to_place_on SANDBANK_TERRAIN
>   number_of_groups 9320
>   set_scaling_to_map_size
>   number_of_objects 60
>   temp_min_distance_group_placement 8
>   if DESERT_MAP  second_object PALMTREE
>   elseif SAVANNAH_MAP  second_object PALMTREE
>   elseif TROPICAL_MAP  second_object PALMTREE
>   endif
> }
> ```

**Vitruvius:** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

So it should stand:

```rms
/* =================================================================================================== */
```

Everything else may stay as it is. Generate the map and see. I take for granted that `SANDBANK_TERRAIN`, `PLAYER_LAND_TERRAIN`, `SWAMP_FILLER_TREE`, `SWAMP_FOREST`, `REED_TREE` are defined in a part you did not send.

---

### 509

> **They ask:** Only the wrong line and the right one, please.
>
> > *[Map of 3,314 characters, whole in the lesson itself.]*

**Vitruvius:** Wrong:

```rms
Bottom_border 32
```

Right:

```rms
bottom_border 32
```

Commands are written in small letters only. `Bottom_border` is not the same word as `bottom_border`, so the game does not know it.

---

### 510

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> > *[Map of 3,227 characters, whole in the lesson itself.]*

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain RESOURCE_TERRAIN` has both. Keep one. I kept the percentage, for that grows with the size of the map.

So it should stand:

```rms
create_terrain RESOURCE_TERRAIN
{
  base_terrain PLACEHOLDER_TERRAIN
  land_percent 100
  number_of_clumps 512
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `RESOURCE_TERRAIN`, `BASE_TERRAIN`, `RESOURCE_TERRAIN_BLEND` are defined in a part you did not send.

---

### 511

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> /* ****************************************************** */
> <PLAYER_SETUP>
>   random_placement
>   ai_info_map_type FORTRESS 0 0 0
>
> #include_drs thebr_setup.inc
>
> /* ****************************************************** */
> <LAND_GENERATION>
>
> base_terrain LAYER_A
>
> /*
> if PH_SPRING
> base_terrain DIRT2
> elseif PH_ALPINE
> base_terrain DIRT2
> elseif PH_TROPHICALEAST
> base_terrain DIRT2
> elseif PH_ASIAN
> base_terrain DIRT2
> elseif PH_FROZEN
> base_terrain DIRT_SNOW
> else
> base_terrain LAYER_C
> endif
> */
>
> create_land
> {
>   terrain_type LAYER_A
>   land_percent 85
>   border_fuzziness 10
> clumping_factor 15
> }
>
> create_player_lands
> {
>   land_id 1
>   terrain_type                     LAYER_B
>   land_percent                     0
>   base_size                        23
>   circle_radius        40 0
>   border_fuzziness                 10
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> #include_drs F_ColorCorrection.inc
>
> #define WMASK_VODA
> #include_drs F_WaterMasking.inc
>
>   create_terrain WOODIES
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 1
>   land_percent                   700
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
>    create_terrain WOODIES_B
> {
>   base_terrain                   LAYER_B
>   spacing_to_other_terrain_types 0
>   land_percent                   3
> if TINY_MAP
>   number_of_clumps               12
> elseif SMALL_MAP
>   number_of_clumps               18
> elseif MEDIUM_MAP
>   number_of_clumps               24
> elseif LARGE_MAP
>   number_of_clumps               36
> else
>   number_of_clumps               48
> endif
>   set_avoid_player_start_areas
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
  terrain_type                     LAYER_B
  land_percent                     0
  base_size                        23
  circle_radius        40 0
  border_fuzziness                 10
}
```

**2.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 7. If you meant another share, write that.

```rms
create_terrain WOODIES
{
  base_terrain                   LAYER_A
  spacing_to_other_terrain_types 1
  land_percent                   7
  number_of_clumps               10
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

I found nothing else wrong in what you sent.

---

### 512

> **They ask:** My conditions no longer match each other.
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
> terrain_type MAINLAND
> if GIGANTIC_MAP
> number_of_tiles rnd(5000,10000)
> other_zone_avoidance_distance rnd(4,11)
> elseif HUGE_MAP
> number_of_tiles rnd(4000,9000)
> other_zone_avoidance_distance rnd(4,10)
> elseif LARGE_MAP
> number_of_tiles rnd(3500,8500)
> other_zone_avoidance_distance rnd(4,9)
> elseif MEDIUM_MAP
> number_of_tiles rnd(3000,7500)
> other_zone_avoidance_distance rnd(3,8)
> elseif SMALL_MAP
> number_of_tiles rnd(2500,6000)
> other_zone_avoidance_distance rnd(3,7)
> elseif TINY_MAP
> number_of_tiles rnd(2000,5000)
> other_zone_avoidance_distance rnd(3,6)
> endif
> base_size 1
> top_border 2
> left_border 2
> right_border 2
> bottom_border 2
> zone 14
> border_fuzziness rnd(12,30)
> clumping_factor rnd(2,18)
> }
> create_land
> {
> terrain_type MAINLAND
> if GIGANTIC_MAP
> number_of_tiles rnd(2000,8000)
> other_zone_avoidance_distance rnd(4,11)
> elseif HUGE_MAP
> number_of_tiles rnd(1800,7000)
> other_zone_avoidance_distance rnd(4,10)
> elseif LARGE_MAP
> number_of_tiles rnd(1700,6000)
> other_zone_avoidance_distance rnd(4,9)
> elseif MEDIUM_MAP
> number_of_tiles rnd(1500,5000)
> other_zone_avoidance_distance rnd(3,8)
> elseif SMALL_MAP
> number_of_tiles rnd(1000,3500)
> other_zone_avoidance_distance rnd(3,7)
> else if TINY_MAP
> number_of_tiles rnd(800,2000)
> other_zone_avoidance_distance rnd(3,6)
> endif
> base_size 1
> top_border 2
> left_border 2
> right_border 2
> bottom_border 2
> zone 23
> border_fuzziness rnd(12,30)
> clumping_factor rnd(2,18)
> }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

The piece mended:

```rms
create_land
{
terrain_type MAINLAND
if GIGANTIC_MAP
number_of_tiles rnd(2000,8000)
other_zone_avoidance_distance rnd(4,11)
elseif HUGE_MAP
number_of_tiles rnd(1800,7000)
other_zone_avoidance_distance rnd(4,10)
elseif LARGE_MAP
number_of_tiles rnd(1700,6000)
other_zone_avoidance_distance rnd(4,9)
elseif MEDIUM_MAP
number_of_tiles rnd(1500,5000)
other_zone_avoidance_distance rnd(3,8)
elseif SMALL_MAP
number_of_tiles rnd(1000,3500)
other_zone_avoidance_distance rnd(3,7)
elseif TINY_MAP
number_of_tiles rnd(800,2000)
other_zone_avoidance_distance rnd(3,6)
endif
base_size 1
top_border 2
left_border 2
right_border 2
bottom_border 2
zone 23
border_fuzziness rnd(12,30)
clumping_factor rnd(2,18)
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `MAINLAND` is defined in a part you did not send.

---

### 513

> **They ask:** Find the bug in this.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain WATER_A
>   {
>     base_terrain WATER_C
>     number_of_tiles 48
>     number_of_clumps 6
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 2
>   }
>
>   create_terrain WATER_C
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>   }
>
>   create_terrain WATER_A
>   {
>     base_terrain WATER_C
>     number_of_tiles 48
>     number_of_clumps 6
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain WATER_B
>   {
>     base_terrain WATER_C
>     number_of_tiles 48
>     number_of_clumps 6
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain TERRAIN_SHALLOWS
>   {
>     base_terrain WATER_A
>     number_of_tiles 24
>     number_of_clumps 4
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Nothing is broken here: every one of the 5 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `WATER_A`, `WATER_C`, `WATER_B`, `TERRAIN_SHALLOWS` are defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 514

> **They ask:** Do any of my settings contradict each other?
>
> ```rms
> <OBJECTS_GENERATION>
>
> /* more forests on the extra islands - in clumps so you can build inbetween */
> create_object SNOW_PINE_TREE
> {
>   number_of_objects 16
>   number_of_groups 9320
>   group_placement_radius 2
>   set_scaling_to_map_size
>   terrain_to_place_on GRASS_SNOW
>   temp_min_distance_group_placement 8
>   resource_delta 400
> }
>
> /* player start buildings */
> create_object TOWN_CENTER
> {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> if KINGGAME
> create_object CASTLE
> {
>   set_place_for_every_player
>   min_distance_to_players 5
>   min_distance_group_placement 4
> }
> endif
>
> /* starting mineral resources */
> create_object GOLD
> {
>   number_of_objects 10
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   set_circular_placement
>   min_distance_group_placement 4
> }
>
> create_object STONE
> {
>   number_of_objects 10
>   group_placement_radius 3
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   set_circular_placement
>   min_distance_group_placement 4
> }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

The piece mended:

```rms
create_object STONE
{
  number_of_objects 10
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 4
}
```

I found nothing else wrong in what you sent.

---

### 515

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 4
>     number_of_clumps 80
>     set_scale_by_rgoups
>     terrain_mask 1
>   }
>
>   create_terrain MIDDLE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>   }
> ```

**Vitruvius:** Wrong:

```rms
set_scale_by_rgoups
```

Right:

```rms
set_scale_by_groups
```

`set_scale_by_rgoups` is no command; the name is `set_scale_by_groups`. The game says nothing about it: it passes over the word, and the setting is lost.

---

### 516

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> #include_drs F_ColorCorrection.inc
>
> create_terrain LAYER_A
> {
>   base_terrain                   SNOW
>   land_percent 100
>   number_of_clumps             1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   SNOW
>   land_percent 100
>   number_of_clumps             1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   SNOW
>   land_percent 100
>   number_of_clumps             1000
> }
> create_terrain LAYER_A
> {
>   base_terrain                   SNOW
>   land_percent 100
>   number_of_clumps             1000
> }
> create_terrain LAYER_A
> {
>   base_terrain                   SNOW
>   land_percent 100
>   number_of_clumps             1000
> }
> create_terrain LAYER_A
> {
>   base_terrain                   SNOW
>   land_percent 100
>   number_of_clumps
> }
>
> create_terrain DLC_DIRT4
> {
>   base_terrain                   LEAVES
>   land_percent 100
>   number_of_clumps             1
> }
>
> create_terrain DIRT2
> {
>   base_terrain                   LEAVES
>   land_percent 100
>   number_of_clumps             1
> }
>
> create_terrain DESERT
> {
>   base_terrain                   LEAVES
>   land_percent 100
> }
> number_of_clumps             1
>
> create_terrain DLC_CRACKED
> {
>   base_terrain                   LEAVES
>   land_percent 100
>   number_of_clumps             1
> }
>
> create_terrain ROAD
> {
>   number_of_objects 5
>   base_terrain                   LEAVES
>   land_percent 100
>   number_of_clumps             1
> }
>
> create_terrain GRASS3
> {
>   base_terrain                   LEAVES
>   land_percent 100
>   number_of_tiles 900
>   number_of_clumps             1
> }
>
> create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   LEAVES
>   land_percent 100
>   number_of_clumps             1
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 1000, so change it if you meant another.

```rms
create_terrain LAYER_A
{
  base_terrain                   SNOW
  land_percent 100
  number_of_clumps             1000
}
```

**2.** The block of `create_terrain DESERT` is closed one line too early, and `number_of_clumps             1` is left outside. A setting counts only between the braces.

```rms
create_terrain DESERT
{
  base_terrain                   LEAVES
  land_percent 100
  number_of_clumps             1
}
```

**3.** `number_of_objects 5` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

```rms
create_terrain ROAD
{
  base_terrain                   LEAVES
  land_percent 100
  number_of_clumps             1
}
```

**4.** You give the size of `create_terrain GRASS3` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain GRASS3
{
  base_terrain                   LEAVES
  land_percent 100
  number_of_clumps             1
}
```

The rest is in order.

---

### 517

> **They ask:** I think I mistyped a name somewhere.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STORKIE
> {
>      number_of_objects 4
>      set_scaling_to_map_size
> }
>
> /* ****************************************************** */
>
> <ELEVATION_GENERATION>
>
> create_elevation        5
> {
>   base_terrain                DIRT
>   number_of_clumps     580
>   number_of_tiles     16000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        3
> {
>   base_terrain                GRAS2
>   number_of_clumps     7
>   number_of_tiles     800
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        3
> {
>   base_terrain                DIRT3
>   number_of_clumps     7
>   number_of_tiles     800
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```

**Vitruvius:** There is no `GRAS2`. The name is `GRASS2`. The game does not complain of a name it does not know, so you only see it on the map.

So it should stand:

```rms
create_elevation        3
{
  base_terrain                GRASS2
  number_of_clumps     7
  number_of_tiles     800
  set_scale_by_groups
  set_scale_by_size
}
```

The rest is in order. I take for granted that `STORKIE` is defined in a part you did not send.

---

### 518

> **They ask:** I want 1 to 3 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> if EMPIRE_WARS
> create_object VILLAGER
> {
>   number_of_objects  14
>   set_place_for_every_player
>   min_distance_to_players       0
>   max_distance_to_players       4
>  }
> else
> create_object VILLAGER
> {
>   set_place_for_every_player
>   min_distance_to_players       1
>   max_distance_to_players       3
>   min_distance_group_placement 1
>  }
> endif
>
> if EMPIRE_WARS
>
> create_object TRANSPORT_SHIP
> {
>   set_place_for_every_player
>   number_of_objects    3
>   min_distance_to_players    5
>   max_distance_to_players    60
>   find_closest
>   temp_min_distance_group_placement 3
> }
>
> else
>
> create_object TRANSPORT_SHIP
> {
>   set_place_for_every_player
>   number_of_objects    rnd(1, 3)
>   min_distance_to_players    5
>   max_distance_to_players    60
>   find_closest
> }
>
> endif
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

Put this in its place:

```rms
create_object TRANSPORT_SHIP
{
  set_place_for_every_player
  number_of_objects rnd(1,3)
  min_distance_to_players    5
  max_distance_to_players    60
  find_closest
}
```

Everything else may stay as it is. Generate the map and see.

---

### 519

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_SAVNANAH
> {
>   base_terrain                   DLC_DIRT4
>   land_percent      100
>   number_of_clumps               1000
>   terrain_mask 1
> }
>
> create_terrain DLC_DIRT4
> {
>   base_terrain                   DLC_ROCK
>   land_percent      100
>   number_of_clumps               1000
> }
>
> create_terrain DLC_DIRT4
> {
>   base_terrain                   DLC_ROCK
>   land_percent      100
>   number_of_clumps               1000
>
> create_terrain DLC_DIRT4
> {
>   base_terrain                   DLC_ROCK
>   land_percent      100
>   number_of_clumps               1000
> }
>
> create_terrain DLC_DIRT4
> {
>   base_terrain                   DLC_ROCK
>   land_percent      100
>   number_of_clumps               1000
> }
>
> create_terrain ROAD2
> {
>   base_terrain                   DIRT
>   land_percent      100
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain DIRT
> {
>   base_terrain                   ROAD2
>   land_percent      100
>   number_of_clumps               1000
> if MAPSIZE_MINI
>   spacing_to_other_terrain_types 14
> elseif MAPSIZE_TINY
>   spacing_to_other_terrain_types 15
> elseif MAPSIZE_SMALL
>   spacing_to_other_terrain_types 15
> elseif MAPSIZE_MEDIUM
>   spacing_to_other_terrain_types 18
> elseif MAPSIZE_NORMAL
>   spacing_to_other_terrain_types 18
> elseif MAPSIZE_LARGE
>   spacing_to_other_terrain_types 18
> elseif MAPSIZE_HUGE
>   spacing_to_other_terrain_types 18
> elseif MAPSIZE_GIANT
>   spacing_to_other_terrain_types 20
> elseif MAPSIZE_MASSIVE
>   spacing_to_other_terrain_types 20
> else
>   spacing_to_other_terrain_types 24
> }
>
> create_terrain ROAD
> {
>   base_terrain                   DIRT
>   land_percent      100
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 1
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `DLC_SAVNANAH` is a slip for `DLC_SAVANNAH`. Names must be right to the last letter, and the game gives no warning.

```rms
create_terrain DLC_SAVANNAH
{
  base_terrain                   DLC_DIRT4
  land_percent      100
  number_of_clumps               1000
  terrain_mask 1
}
```

**2.** The block of `create_terrain DLC_DIRT4` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_terrain DLC_DIRT4
{
  base_terrain                   DLC_ROCK
  land_percent      100
  number_of_clumps               1000
}
```

**3.** `if MAPSIZE_MINI` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
create_terrain DIRT
{
  base_terrain                   ROAD2
  land_percent      100
  number_of_clumps               1000
if MAPSIZE_MINI
  spacing_to_other_terrain_types 14
elseif MAPSIZE_TINY
  spacing_to_other_terrain_types 15
elseif MAPSIZE_SMALL
  spacing_to_other_terrain_types 15
elseif MAPSIZE_MEDIUM
  spacing_to_other_terrain_types 18
elseif MAPSIZE_NORMAL
  spacing_to_other_terrain_types 18
elseif MAPSIZE_LARGE
  spacing_to_other_terrain_types 18
elseif MAPSIZE_HUGE
  spacing_to_other_terrain_types 18
elseif MAPSIZE_GIANT
  spacing_to_other_terrain_types 20
elseif MAPSIZE_MASSIVE
  spacing_to_other_terrain_types 20
else
  spacing_to_other_terrain_types 24
endif
}
```

I found nothing else wrong in what you sent.

---

### 520

> **They ask:** I removed a line that looked like a title. Was that wrong?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_B
> {
> base_terrain DIRT2
> land_percent 20
> number_of_clumps 100
> terrain_mask 2
> }
> create_terrain DLC_DESERTGRAVEL
> {
> base_terrain DLC_ROADGRAVEL
> land_percent 100
> number_of_clumps 9999
> height_limits 1 1
> }
> create_terrain LAYER_C
> {
> base_terrain DLC_ROADGRAVEL
> land_percent 5
> set_scale_by_groups
> number_of_clumps 50
> set_avoid_player_start_areas 30
> }
> create_terrain DIRT
> {
> base_terrain DLC_ROADGRAVEL
> land_percent 5
> set_scale_by_groups
> number_of_clumps 50
> }
> create_terrain DLC_MOORLAND
> {
> base_terrain DLC_ROADGRAVEL
> land_percent 5
> set_scale_by_groups
> number_of_clumps 50
> }
> create_terrain GRAVEL
> {
> base_terrain DLC_ROADGRAVEL
> land_percent 5
> set_scale_by_groups
> number_of_clumps 50
> }
>
> create_object FORTIFIED_WALL
> {
> number_of_objects 9999
> terrain_to_place_on DESERT
> set_gaia_object_only
> set_gaia_unconvertible
> actor_area 5
> actor_area_radius 5
> }
>
> #define GNR_NORMALTC
> ```

**Vitruvius:** `create_object FORTIFIED_WALL` has no business in the section before it. Its own heading, `<OBJECTS_GENERATION>`, has been lost.

Here it is as it should be:

```rms
<OBJECTS_GENERATION>

create_object FORTIFIED_WALL
{
number_of_objects 9999
terrain_to_place_on DESERT
set_gaia_object_only
set_gaia_unconvertible
actor_area 5
actor_area_radius 5
}
```

I have read it, not played it: generate it once and look. I take for granted that `DLC_MOORLAND`, `GRAVEL` are defined in a part you did not send.

---

### 521

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> > *[Map of 4,454 characters, whole in the lesson itself.]*

**Vitruvius:** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

So it should stand:

```rms
start_random
  percent_chance 50 #define SWITCH_A
  percent_chance 50 #define SWITCH_B
end_random
```

The rest is in order.

---

### 522

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> /* Lurables */
> create_object LURABLE_A
> {
>   number_of_objects           1    /* How many LURABLE_A per group */
>   number_of_groups           3    /* How many groups of LURABLE_A per player */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   set_place_for_every_player          /* Places LURABLE_A for each player land */
>   min_distance_to_players       24    /* Minimum distance of LURABLE_A generation from player origin */
>   max_distance_to_players       8    /* Maximum distance of LURABLE_A generation from player origin */
>   min_distance_group_placement     5     /* Minimum distance between group members */
>   require_path             2    /* Requires a path to the LURABLE_A */
> }
> create_object LURABLE_B
> {
>   number_of_objects           1    /* How many LURABLE_B per group */
>   number_of_groups           2    /* How many groups of LURABLE_B per player */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   set_place_for_every_player          /* Places LURABLE_B for each player land */
>   min_distance_to_players       8    /* Minimum distance of LURABLE_B generation from player origin */
>   max_distance_to_players       24    // Maximum distance of LURABLE_B generation from player origin
>   min_distance_group_placement     5     /* Minimum distance between group members*/
>   require_path             2    /* Requires a path to the LURABLE_B */
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** In `create_object LURABLE_A` the least distance, 24, is greater than the greatest, 8. The game finds no such place and lays nothing, without a word.

```rms
create_object LURABLE_A
{
  number_of_objects           1    /* How many LURABLE_A per group */
  number_of_groups           3    /* How many groups of LURABLE_A per player */
  set_gaia_object_only            /* Required for gaia objects placed per-player */
  set_place_for_every_player          /* Places LURABLE_A for each player land */
  min_distance_to_players       8    /* Minimum distance of LURABLE_A generation from player origin */
  max_distance_to_players       24    /* Maximum distance of LURABLE_A generation from player origin */
  min_distance_group_placement     5     /* Minimum distance between group members */
  require_path             2    /* Requires a path to the LURABLE_A */
}
```

**2.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* Maximum distance of LURABLE_B generation from player origin */
```

**3.** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

```rms
/* Minimum distance between group members */
```

The rest is in order.

---

### 523

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <CONNECTION_GENERATION>
> create_connect_land_zones 11 12
> {
>   /*Replace all terrain in path with corresponding dirt */
>   default_terrain_replacement CESTA
>   /* Terrain cost scale of 1-20 - lower values are more favorable - 0 = impassable  */
>   terrain_cost     LAYER_A     1
>   terrain_cost     LAYER_B     1
>   terrain_cost     LAYER_C     1
>   terrain_cost     WOODIES     8
>   terrain_cost     WOODIES_B     8
>   terrain_cost     WOODIES_C     8
>     terrain_cost        TEMP_TERRAIN    10
> }
> create_connect_land_zones 11 13
> {
>   /* Replace all terrain in path with corresponding dirt */
>   default_terrain_replacement CESTA
>   /* Terrain cost scale of 1-20 - lower values are more favorable - 0 = impassable  */
>   terrain_cost     LAYER_A     1
>   terrain_cost     LAYER_B     1
>   terrain_cost     LAYER_C     1
>   terrain_cost     WOODIES     8
>   terrain_cost     WOODIES_B     8
>   terrain_cost     WOODIES_C     8
>     terrain_cost        TEMP_TERRAIN    10
> }
> ```

**Vitruvius:** Between `/*` and the first word a space is missing. Without it this is no remark to the game.

Here it is as it should be:

```rms
/* Replace all terrain in path with corresponding dirt */
```

The rest is in order. I take for granted that `TEMP_TERRAIN` is defined in a part you did not send.

---

### 524

> **They ask:** Does this hold together?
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
>   terrain_type GRASS
>   land_percent 100
>   base_size 14
>   border_fuzziness 12
> zone 1
> other_zone_avoidance_distance 15
> }
>
> create_land
> {
>   terrain_type DIRT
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
> ```

**Vitruvius:** Nothing is broken here: every one of the 4 blocks is closed, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 525

> **They ask:** Can you mend this?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BAMBOO_TREE
> {
>   number_of_objects 20
>   temp_min_distance_group_placement 5
>   min_distance_to_players 20
>   set_scaling_to_map_size
> }
> create_object SHORE_FISH
> {
>   number_of_objects 100
>   set_gaia_object_only
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 3
> }
> create_object RELIC
> {
>   number_of_objects 5
>   min_distance_to_players 25
>   set_gaia_object_only
>   temp_min_distance_group_placement 25
> }
> if REGICIDE /* regicide objects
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
> create_object CASTLE
> {
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    10
> }
> endif
> ```

**Vitruvius:** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

Here it is as it should be:

```rms
/* regicide objects */
```

Nothing else here troubles me. Try it in the game.

---

### 526

> **They ask:** Something in here is broken.
>
> > *[Map of 4,607 characters, whole in the lesson itself.]*

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

Mended:

```rms
create_player_lands
{
  terrain_type DLC_JUNGLELEAVES
  land_percent 100
  base_size 12
  border_fuzziness                   15
  clumping_factor 15
  left_border 3
  right_border 3
  top_border 3
  bottom_border 3
  set_zone_by_team
  other_zone_avoidance_distance 24
}
```

The rest of the piece is sound. The game has the last word.

---

### 527

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DLC_DRYGRASS
> enable_waves 0
>
> create_land
> {
>   terrain_type        GRASS2
>   land_percent                     100
>   base_size                        2
> if TINY_MAP
>   top_border    rnd(26,28)
>   bottom_border    55
>   left_border    rnd(26,28)
>   right_border    55
> elseif SMALL_MAP
>   top_border    rnd(24,26)
>   bottom_border    rnd(55,57)
>   left_border    rnd(24,26)
>   right_border    rnd(55,57)
> else
>   top_border    rnd(21,23)
>   bottom_border    rnd(54,57)
>   left_border    rnd(21,23)
>   right_border    rnd(54,57)
> endif
>   zone 1
>   base_elevation 6
>
> create_land
> {
>   Terrain_type        GRASS2
>   land_percent                     100
>   base_size                        2
> if TINY_MAP
>   top_border    rnd(26,28)
>   bottom_border    55
>   left_border    55
>   right_border    rnd(26,28)
> elseif SMALL_MAP
>   top_border    rnd(24,26)
>   bottom_border    rnd(55,57)
>   left_border    rnd(55,57)
>   right_border    rnd(24,26)
> else
>   top_border    rnd(21,23)
>   bottom_border    rnd(54,57)
>   left_border    rnd(54,57)
>   right_border    rnd(21,23)
> endif
>   zone 1
>   base_elevation 6
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** A `}` has been lost at the end of `create_land`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_land
{
  terrain_type        GRASS2
  land_percent                     100
  base_size                        2
if TINY_MAP
  top_border    rnd(26,28)
  bottom_border    55
  left_border    rnd(26,28)
  right_border    55
elseif SMALL_MAP
  top_border    rnd(24,26)
  bottom_border    rnd(55,57)
  left_border    rnd(24,26)
  right_border    rnd(55,57)
else
  top_border    rnd(21,23)
  bottom_border    rnd(54,57)
  left_border    rnd(21,23)
  right_border    rnd(54,57)
endif
  zone 1
  base_elevation 6
}
```

**2.** `Terrain_type` has capitals, and this language tells large letters from small ones. Commands are written small: `terrain_type`.

```rms
create_land
{
  terrain_type        GRASS2
  land_percent                     100
  base_size                        2
if TINY_MAP
  top_border    rnd(26,28)
  bottom_border    55
  left_border    55
  right_border    rnd(26,28)
elseif SMALL_MAP
  top_border    rnd(24,26)
  bottom_border    rnd(55,57)
  left_border    rnd(55,57)
  right_border    rnd(24,26)
else
  top_border    rnd(21,23)
  bottom_border    rnd(54,57)
  left_border    rnd(54,57)
  right_border    rnd(21,23)
endif
  zone 1
  base_elevation 6
}
```

Everything else may stay as it is. Generate the map and see.

---

### 528

> **They ask:** I added one line and nothing changes.
>
> > *[Map of 3,217 characters, whole in the lesson itself.]*

**Vitruvius:** In `create_land` stands `number_of_objects 3`, a word for `create_object`. `create_land` does not know it.

Put this in its place:

```rms
create_land
{
  terrain_type MARKET_TERRAIN
  land_percent 100
  base_size 0
  top_border -6
  left_border -6

  if TINY_MAP
    right_border 88
    bottom_border 88
  elseif SMALL_MAP
    right_border 89
    bottom_border 89
  elseif MEDIUM_MAP
    right_border 90
    bottom_border 90
  elseif LARGE_MAP
    right_border 92
    bottom_border 92
  elseif HUGE_MAP
    right_border 93
    bottom_border 93
  elseif GIGANTIC_MAP
    right_border 94
    bottom_border 94
  elseif LUDIKRIS_MAP
    right_border 96
    bottom_border 96
  endif

  border_fuzziness 100
  land_position 1 1
  land_id 500
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `BASE_TERRAIN`, `MIDDLE_FOREST`, `MARKET_TERRAIN` are defined in a part you did not send.

---

### 529

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <OBJECTS_GENERATION>
> /* Livestock */
> create_object SHEEP_TYPE {
>   number_of_objects 4
>   number_of_groups 1
>   group_variance 1
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 20
>   set_loose_grouping
>   min_distance_to_players 10
>   set_circular_placement
> }
>
> create_object SHEEP_TYPE {
>   number_of_objects 2
>   number_of_groups 3
>   group_variance 1
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 12
>   set_loose_grouping
>   min_distance_to_players 10
>   set_circular_placement
> }
>
> /* Game to hunt */
> create_object DEER_TYPE {
>   number_of_objects 4
>   number_of_groups 2
>   group_variance 2
>   set_scaling_to_player_number
>   set_gaia_object_only
>   temp_min_distance_group_placement 12
>   group_placement_radius 3
>   set_loose grouping
>   min_distance_to_players 10
>   set_circular_placement
> }
>
> create_object BOAR_TYPE {
>   number_of_objects 1
>   number_of_groups 3
>   set_scaling_to_player_number
>   temp_min_distance_group_placement 12
>   set_gaia_object_only
>   min_distance_to_players 10
>   set_circular_placement
>   min_distance_to_map_edge 4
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

### 530

> **They ask:** Do any of my settings contradict each other?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SCOUT
> {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
>   if TOP  layer_to_place_on SNOW_STRONG  max_distance_to_players 8
>   elseif MIDDLE  terrain_to_place_on DIRT3  max_distance_to_players 8
>   elseif BOTTOM  terrain_to_place_on GRASS2  max_distance_to_players 8
>   endif
> }
>
> if EMPIRE_WARS
> /* please contact Zetnus to implement empire wars */
> endif
>
> /* low forage */
> create_object DLC_ORANGEBUSH {
>   number_of_objects 5
>   number_of_groups 2
>   set_scaling_to_player_number
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 2
>   avoid_forest_zone 2
>   max_distance_to_other_zones 3
>   temp_min_distance_group_placement 8
>   terrain_to_place_on GRASS2
>   place_on_specific_land_id 56
> }
>
> create_object DEER {
>   number_of_objects 3
>   number_of_groups 2
>   set_scaling_to_player_number
>   group_placement_radius 3
>   set_loose_grouping
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 1
>   avoid_forest_zone 1
>   max_distance_to_other_zones 2
>   temp_min_distance_group_placement 7
>   terrain_to_place_on GRASS2
>   place_on_specific_land_id 56
> }
> ```

**Vitruvius:** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

Put this in its place:

```rms
create_object DEER {
  number_of_objects 3
  number_of_groups 2
  set_scaling_to_player_number
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  min_distance_group_placement 1
  avoid_forest_zone 1
  max_distance_to_other_zones 2
  temp_min_distance_group_placement 7
  terrain_to_place_on GRASS2
  place_on_specific_land_id 56
}
```

I found nothing else wrong in what you sent.

---

### 531

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> /* far gold */
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 80
>       min_distance_to_players 23
>       max_distance_to_players 8
>     percent_chance 50
>       min_distance_to_players 27
>       max_distance_to_players 32
>   end_random
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 2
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
>   avoid_forest_zone 2
> }
>
> /* far stone */
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 50
>       min_distance_to_players 20
>       max_distance_to_players 24
>     percent_chance 50
>       min_distance_to_players 22
>       max_distance_to_players 27
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 2
> }
>
> /* sheep - one less because of the the fish */
> create_object DLC_PIG {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 8
>   set_circular_placement
>   avoid_forest_zone 2
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

```rms
create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  start_random
    percent_chance 50
      min_distance_to_players 23
      max_distance_to_players 8
    percent_chance 50
      min_distance_to_players 27
      max_distance_to_players 32
  end_random
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 4
  avoid_forest_zone 2
}
```

**2.** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

```rms
create_object STONE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  start_random
    percent_chance 50
      min_distance_to_players 20
      max_distance_to_players 24
    percent_chance 50
      min_distance_to_players 22
      max_distance_to_players 27
  end_random
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 4
  avoid_forest_zone 2
}
```

Everything else may stay as it is. Generate the map and see.

---

[Next page](wounds_v1_19.md)
