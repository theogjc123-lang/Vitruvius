# Bug and cure: real maps, broken and mended, page 28 of 35

### 795

> **They ask:** Short answer: which line, and what should it be?
>
> > *[Map of 3,087 characters, whole in the lesson itself.]*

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

### 796

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain LAYER_B
> {
>   base_terrain                   DESERT
>   number_of_clumps               1000
>   land_percent                   100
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
> /* COLOR CORRECTION CHUNK */
>
> if PH_DESERT
>   color_correction  CC_DESERT
> elseif PH_AFRICAN
>   color_correction  CC_DESERT
> elseif PH_TROPHICALSOUTH
>   color_correction  CC_JUNGLE
> else if PH_TROPHICALEAST
>   color_correction  CC_JUNGLE
> elseif PH_AUTUMN
>   color_correction  CC_AUTUMN
> elseif PH_FROZEN
>   color_correction  CC_WINTER
> else
> endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The block of `create_terrain LAYER_B` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_terrain LAYER_B
{
  base_terrain                   DESERT
  number_of_clumps               1000
  land_percent                   100
}
```

**2.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
if PH_DESERT
  color_correction  CC_DESERT
elseif PH_AFRICAN
  color_correction  CC_DESERT
elseif PH_TROPHICALSOUTH
  color_correction  CC_JUNGLE
elseif PH_TROPHICALEAST
  color_correction  CC_JUNGLE
elseif PH_AUTUMN
  color_correction  CC_AUTUMN
elseif PH_FROZEN
  color_correction  CC_WINTER
else
endif
```

I found nothing else wrong in what you sent.

---

### 797

> **They ask:** I tidied up my conditions, and now half the map is missing.
>
> ```rms
> <OBJECTS_GENERATION>
> if DESERT_MAP
> create_object PALMTREE
> {
>   number_of_objects          40
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> elseif FROZEN_MAP
> create_object SNOWPINETREE
> {
>   number_of_objects          40
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> else
> create_object OAKTREE
> {
>   number_of_objects          40
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
>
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
> ```

**Vitruvius:** `if DESERT_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

Put this in its place:

```rms
if DESERT_MAP
create_object PALMTREE
{
  number_of_objects          40
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}
elseif FROZEN_MAP
create_object SNOWPINETREE
{
  number_of_objects          40
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}
else
create_object OAKTREE
{
  number_of_objects          40
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}
endif
```

I have read it, not played it: generate it once and look.

---

### 798

> **They ask:** Did I define this rightly?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain BAMBOO
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 3
>   land_percent                   2
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain GRASS3
> {
>   base_terrain                   GRASS2
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   4
>   set_scale_by_size
>   terrain_mask 1
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   GRASS2
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   4
>   set_scale_by_size
>   terrain_mask 2
> }
>
> create_terrain LEAVES
> {
>   base_terrain                   GRASS2
>   number_of_clumps               28
>   spacing_to_other_terrain_types 0
>   land_percent                   3
>   set_scale_by_size
>   terrain_mask 2
> }
>
> #define WMASK_NOSEASONS
> #include_drs F_WaterMasking.inc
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
> const KERICEK 59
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
> #const LURABLE_A 48
> #const LURABLE_B 48
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES
>
> #const PREDATOR_A 126
> #const PREDATOR_B 126
>
> #define GNR_CLASSICPRED
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

Put this in its place:

```rms
#const KERICEK 59
```

I have read it, not played it: generate it once and look.

---

### 799

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> if REGICIDE
>
> create_object KING
> {
>      set_place_for_every_player
>      min_distance_to_players 3
>      max_distance_to_players 5
> }
>
> endif
>
> start_random
> percent_chance 12
> create_object YURT
> percent_chance 12
> create_object YURT2
> percent_chance 12
> create_object YURT3
> percent_chance 12
> create_object YURT4
> percent_chance 13
> create_object YURT5
> percent_chance 13
> create_object YURT6
> percent_chance 13
> create_object YURT7
> percent_chance 13
> create_object YURT8
> {
>   number_of_objects 1
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 9
> }
>
> start random
> percent_chance 12
> create_object YURT
> percent_chance 12
> create_object YURT2
> percent_chance 12
> create_object YURT3
> percent_chance 12
> create_object YURT4
> percent_chance 13
> create_object YURT5
> percent_chance 13
> create_object YURT6
> percent_chance 13
> create_object YURT7
> percent_chance 13
> create_object YURT8
> end_random
> {
>   number_of_objects 1
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 9
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

```rms
start_random
percent_chance 12
create_object YURT
percent_chance 12
create_object YURT2
percent_chance 12
create_object YURT3
percent_chance 12
create_object YURT4
percent_chance 13
create_object YURT5
percent_chance 13
create_object YURT6
percent_chance 13
create_object YURT7
percent_chance 13
create_object YURT8
end_random
```

**2.** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

```rms
start_random
percent_chance 12
create_object YURT
percent_chance 12
create_object YURT2
percent_chance 12
create_object YURT3
percent_chance 12
create_object YURT4
percent_chance 13
create_object YURT5
percent_chance 13
create_object YURT6
percent_chance 13
create_object YURT7
percent_chance 13
create_object YURT8
end_random
```

The rest is in order.

---

### 800

> **They ask:** Since my last change everyone starts with nothing.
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

Mended:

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

The rest of the piece is sound. The game has the last word. I take for granted that `GRASS_CLIFFS`, `GRAVEL_DRY` are defined in a part you did not send.

---

### 801

> **They ask:** Is every line here in its right place?
>
> ```rms
> <ELEVATION_GENERATION>
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     number_of_tiles (1536 * MAPSCALE_AREA)
>     number_of_clumps (24 * MAPSCALE_AREA)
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
>   create_terrain SHALLOWS
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain SHALLOWS
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain SHALLOWS
>   {
>     base_terrain WATER_SHALLOW
>     number_of_tiles 48
>     number_of_clumps 1
>     clumping_factor -80
>     set_scale_by_size
>     set_scale_by_groups
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain SHALLOWS
>     number_of_tiles 24
>     number_of_clumps 16
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>   terrain_to_place_on GRASS
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain MIDDLE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles (128 * MAPSCALE_SIDE)
>     number_of_clumps (8 * MAPSCALE_SIDE)
>     set_avoid_player_start_areas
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
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain MIDDLE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles (128 * MAPSCALE_SIDE)
>     number_of_clumps (8 * MAPSCALE_SIDE)
>     set_avoid_player_start_areas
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
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain MIDDLE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles (128 * MAPSCALE_SIDE)
>     number_of_clumps (8 * MAPSCALE_SIDE)
>     set_avoid_player_start_areas
>   }
> ```

**Vitruvius:** In `create_terrain PLACEHOLDER_TERRAIN_A` stands `terrain_to_place_on GRASS`, a word for `create_object`. `create_terrain` does not know it.

So it should stand:

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain BASE_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 1
}
```

I have read it, not played it: generate it once and look. I take for granted that `BASE_TERRAIN`, `MIDDLE_TERRAIN`, `MIDDLE_FOREST` are defined in a part you did not send.

---

### 802

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_A
> {
>   base_terrain                   ROAD
>   land_percent     100
>   number_of_clumps      10000
> }
>
> // PRIMARY PATCH
>
>    create_terrain LAYER_B
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   20
>   set_scale_by_size
> }
>
>    create_terrain DLC_ORCK
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
>   land_percent                   100
>   set_scale_by_size
> }
>
>    create_terrain LAYER_A
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 0
>   land_percent                   1000
>   set_scale_by_size
> terrain_mask 1
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* PRIMARY PATCH */
```

**2.** `DLC_ORCK` is a slip for `DLC_ROCK`. Names must be right to the last letter, and the game gives no warning.

```rms
create_terrain DLC_ROCK
{
  base_terrain                   LAYER_B
  number_of_clumps               1000
  spacing_to_other_terrain_types 2
  land_percent                   100
  set_scale_by_size
}
```

**3.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain LAYER_A
{
  base_terrain                   LAYER_B
  number_of_clumps               1000
  spacing_to_other_terrain_types 0
  land_percent                   100
  set_scale_by_size
terrain_mask 1
}
```

I have read it, not played it: generate it once and look.

---

### 803

> **They ask:** One setting is ignored.
>
> ```rms
> <OBJECTS_GENERATION>
> /* Island Gold */
> create_object GOLD
> {
>   number_of_objects         rnd(3,6)   /* How many GOLD tiles per group */
>   number_of_groups           2    /* How many groups of GOLD in bay */
>   set_scaling_to_player_number        /* Scales groups to player count */
>   set_tight grouping              /* Grouping type set to tight for this GOLD */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   min_distance_group_placement     8    /* Minimum distance between group members */
>   temp_min_distance_group_placement   4    /* Avoid placement of this create_object type within 12 tiles */
>   place_on_specific_land_id      11    /* Place this GOLD in the bay area */
>   enable_tile_shuffling            /* Increases randomness of object positions */
> }
> /* Island Stone */
> create_object STONE
> {
>   number_of_objects         rnd(3,6)   /* How many STONE tiles per group */
>   number_of_groups           2    /* How many groups of STONE in bay */
>   set_scaling_to_player_number        /* Scales groups to player count */
>   set_tight_grouping              /* Grouping type set to tight for this STONE */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   min_distance_group_placement     8    /* Minimum distance between group members */
>   temp_min_distance_group_placement   4    /* Avoid placement of this create_object type within 12 tiles */
>   place_on_specific_land_id      11    /* Place this STONE in the bay area */
>   enable_tile_shuffling            /* Increases randomness of object positions */
> }
> ```

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

Here it is as it should be:

```rms
create_object GOLD
{
  number_of_objects         rnd(3,6)   /* How many GOLD tiles per group */
  number_of_groups           2    /* How many groups of GOLD in bay */
  set_scaling_to_player_number        /* Scales groups to player count */
  set_tight_grouping              /* Grouping type set to tight for this GOLD */
  set_gaia_object_only            /* Required for gaia objects placed per-player */
  min_distance_group_placement     8    /* Minimum distance between group members */
  temp_min_distance_group_placement   4    /* Avoid placement of this create_object type within 12 tiles */
  place_on_specific_land_id      11    /* Place this GOLD in the bay area */
  enable_tile_shuffling            /* Increases randomness of object positions */
}
```

The rest is in order.

---

### 804

> **They ask:** Find the bug in this.
>
> > *[Map of 3,384 characters, whole in the lesson itself.]*

**Vitruvius:** I find no fault in it: every one of the 8 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 805

> **They ask:** My KING never appears, and the block looks right to me.
>
> > *[Map of 4,626 characters, whole in the lesson itself.]*

**Vitruvius:** `KING` must lie at least 6 tiles from the players and at most 2. No tile does both, so none is placed. The two numbers have changed places.

Put this in its place:

```rms
create_object KING
{
  set_place_for_every_player
  min_distance_to_players       2
  max_distance_to_players       6
}
```

The rest is in order. I take for granted that `DLC_MOORLAND` is defined in a part you did not send.

---

### 806

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain LOCH_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (256 * PLAYER_COUNT)
>     number_of_clumps (128 * PLAYER_COUNT)
>     spacing_to_specific_terrain PLACEHOLDER_TERRAIN_A 4
>     terrain_mask 1
>   }
>
>   create_terrain LOCH_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (128 * PLAYER_COUNT)
>     number_of_clumps (64 * PLAYER_COUNT)
>     spacing_to_specific_terrain PLACEHOLDER_TERRAIN_A 2
>     terrain_mask 1
>   }
>
>   create_terrain LOCH_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (128 * PLAYER_COUNT)
>     number_of_clumps (64 * PLAYER_COUNT)
>     terrain_mask 1
>   }
>
>   create_terrain LOCH_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (64 * PLAYER_COUNT)
>     number_of_clumps (32 * PLAYER_COUNT)
> }
> terrain_mask 1
>
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain SPAWN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
> ```

**Vitruvius:** `terrain_mask 1` stands below the `}` of `create_terrain LOCH_TERRAIN`, outside every block, and there it means nothing. It belongs inside.

The piece mended:

```rms
create_terrain LOCH_TERRAIN
{
  base_terrain SPAWN_TERRAIN
  number_of_tiles (64 * PLAYER_COUNT)
  number_of_clumps (32 * PLAYER_COUNT)
  terrain_mask 1
}
```

I found nothing else wrong in what you sent. I take for granted that `LOCH_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 807

> **They ask:** I made a mess of this. What must I change?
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
> /* Lone trees to dot the landscape. Including straggler trees like this make the map look more realistic.
> create_object PRIMARY_STRAGGLER_TREE_TYPE {
>   number_of_objects 10
>   set_gaia_object_only
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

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

**2.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* Lone trees to dot the landscape. Including straggler trees like this make the map look more realistic. */
```

Everything else may stay as it is. Generate the map and see. I take for granted that `PRIMARY_STRAGGLER_TREE_TYPE` is defined in a part you did not send.

---

### 808

> **They ask:** I removed a line that looked like a title. Was that wrong?
>
> ```rms
> <LAND_GENERATION>
>   base_terrain BASE_TERRAIN
>
>   create_land
>   {
>     terrain_type WATER_SHALLOW
>     land_percent 100
>     base_size 2
>     top_border 28
>     left_border 28
>     right_border 28
>     bottom_border 28
>     border_fuzziness 8
>     land_position 50 50
>     land_id 420
>   }
>
>   create_player_lands
>   {
>     terrain_type BASE_TERRAIN
>     number_of_tiles 1600
>     base_size 18
>     clumping_factor 15
>     other_zone_avoidance_distance 2
>     set_zone_by_team
>
>     if MAPSIZE_MINI
>       circle_radius 36 0
>     elseif MAPSIZE_TINY
>       circle_radius 37 1
>     elseif MAPSIZE_SMALL
>       circle_radius 37 1
>     elseif MAPSIZE_MEDIUM
>       circle_radius 38 2
>     elseif MAPSIZE_NORMAL
>       circle_radius 39 3
>     elseif MAPSIZE_LARGE
>       circle_radius 40 4
>     elseif MAPSIZE_HUGE
>       circle_radius 41 5
>     elseif MAPSIZE_GIANT
>       circle_radius 42 6
>     elseif MAPSIZE_MASSIVE
>       circle_radius 42 6
>     elseif MAPSIZE_ENORMOUS
>       circle_radius 42 6
>     elseif MAPSIZE_COLOSSAL
>       circle_radius 42 6
>     elseif MAPSIZE_INCREDIBLE
>       circle_radius 42 6
>     elseif MAPSIZE_MONSTROUS
>       circle_radius 42 6
>     elseif MAPSIZE_LUDICROUS
>       circle_radius 42 6
>     endif
>   }
>
>   create_player_lands
>   {
>     terrain_type BASE_TERRAIN
>     number_of_tiles 1600
>     base_size 18
>     clumping_factor 15
>     other_zone_avoidance_distance 2
>     set_zone_by_team
>   }
>
>   create_player_lands
>   {
>     terrain_type BASE_TERRAIN
>     number_of_tiles 1600
>     base_size 18
>     clumping_factor 15
>     other_zone_avoidance_distance 2
>     set_zone_by_team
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
>   #define CLIFF_ENABLE
>
>   #include_drs includes/cliffs.inc
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 5`. Each command belongs to its section, and without the heading this one stands in the section above.

Here it is as it should be:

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

Everything else may stay as it is. Generate the map and see. I take for granted that `BASE_TERRAIN` is defined in a part you did not send.

---

### 809

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOATEE
> {
>    number_of_objects 4
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    1
>    max_distance_to_players    3
> }
>
> /*
> start_random
> percent_chance 50
> create_object STONE
> percent_chance 50
> create_object GOLD
> end_random
> {
>   number_of_groups 1
>   number_of_objects 3
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 559
> }
> */
>
> #const ZEBRA 1019
> #const OSTRICH 1026
>
> create_object OSTRICH
> {
>   number_of_groups 180
>   number_of_objects 4
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 18
>   min_distance_group_placement 3
>   terrain_to_place_on SAVANNAH
>   avoid_forest_zone 2
> }
>
> create_object GOATEE
> {
>   number_of_groups 9999
>   number_of_objects 2
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   terrain_to_place_on SAVANNAH
>   temp_min_distance_group_placement 20 /* raised from 14 */
>   avoid_forest_zone 2
>   min_distance_group_placement 2
>   max_distance_to_other_zones 9
> }
>
> #const ELEPHANT = 1301
> ```

**Vitruvius:** Wrong:

```rms
#const ELEPHANT = 1301
```

Right:

```rms
#const ELEPHANT 1301
```

`#const` takes no `=`. Only spaces stand between the name and its number.

---

### 810

> **They ask:** No error, and yet something is not as I wrote it.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_BLEND_A
>   {
>     base_terrain BASE_TERRAIN
>     lannd_percent 12
>     number_of_clumps 48
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_BLEND_B
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_BLEND_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 6
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** `lannd_percent` is no command; the name is `land_percent`. The game says nothing about it: it passes over the word, and the setting is lost.

So it should stand:

```rms
create_terrain BASE_BLEND_A
{
  base_terrain BASE_TERRAIN
  land_percent 12
  number_of_clumps 48
  set_scale_by_groups
  terrain_mask 1
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `BASE_BLEND_A`, `BASE_TERRAIN`, `BASE_BLEND_B` are defined in a part you did not send.

---

### 811

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> /* gold and stone across the map*/
> create_object GOLD
> {
>   number_of_objects 4
>   number_of_groups 9320
>   group_variance 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 12
>   set_circular_placement
>   min_distance_group_placement 3
>   temp_min_distance_group_placement  20
>   terrain_to_place_on SNOW
>   max_distance_to_other_zones 1
> }
>
> create_object STONE
> {
>   number_of_objects 4
>   number_of_groups 9320
>   group_variance 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_to_players 12
>   set_circular_placement
>   min_distance_group_placement 3
>   temp_min_distance_group_placement  25
>   terrain_to_place_on SNOW
>   max_distance_to_other_zones 1
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

```rms
/* gold and stone across the map */
```

**2.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object STONE
{
  number_of_objects 4
  number_of_groups 9320
  group_variance 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 12
  set_circular_placement
  min_distance_group_placement 3
  temp_min_distance_group_placement  25
  terrain_to_place_on SNOW
  max_distance_to_other_zones 1
}
```

The rest of the piece is sound. The game has the last word.

---

### 812

> **They ask:** check this please
>
> ```rms
> /* ****************************************************** */
>
> <LAND_GENERATION>
>
> base_terrain WATER
>
> create_player_lands
> {
>   land_id 6
>   terrain_type DIRT
>   land_percent 100
>   base_size 14
>   border_fuzziness 12
> zone 1
> other_zone_avoidance_distance 10
> bottom_border 25
> top_border 25
> left_border 25
> right_border 25
> }
>
> /* *********************************** */
> <TERRAIN_GENERATION>
>
> create_terrain DESERT
> {
> base_terrain WATER
> land_percent 30
> number_of_clumps  30
>   spacing_to_other_terrain_types 10
> }
>
> create_terrain PALM_DESERT
> {
>   base_terrain DESERT
>   land_percent                   10
>   number_of_clumps               30
>   clumping_factor                25
>   spacing_to_other_terrain_types 4
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

Here it is as it should be:

```rms
create_player_lands
{
  terrain_type DIRT
  land_percent 100
  base_size 14
  border_fuzziness 12
zone 1
other_zone_avoidance_distance 10
bottom_border 25
top_border 25
left_border 25
right_border 25
}
```

The rest is in order.

---

### 813

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> <PLAYER_SETUP>
> effect_amount GAIA_SET_ATTRIBUTE ROCK ATTR_OCCLUSION_MODE 2
> effect_amount GAIA_SET_ATTRIBUTE ROCK2 ATTR_OCCLUSION_MODE 2
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain WATER
>
> create_player_lands {
>   terrain_type BUSH_FOREST
>   land_percent 25
>   base_size 1
>   zone 1
>   clumping_factor -100
>   base_elevation 5
> }
>
> /* =================================================================================================== */
> <ELEVATION_GENERATION>
> /* required for land base elevation to work */
>
> /* =================================================================================================== */
> <CLIFF_GENERATION>
>
> /* curliness - the percent chance of turning rather than going straight at any given tile */
> cliff_curliness 5
>
> /* spacing to other cliffs */
> min_distance_cliffs 3 /* 9 tiles */
>
> /* distance from water */
> min_terrain_distance 0
>
> min_number_of_cliffs 9320
> max_number_of_cliffs 9320
> min_length_of_cliff 4
> max_length_of_cliff 8
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> color_correction CC_DESERT
>
> create_terrain DLC_ROADGRAVEL { base_terrain CLIFF_TERRAIN land_percent 100 number_of_clumps 9320 }
> ```

**Vitruvius:** This piece is sound: every one of the 2 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `ROCK2`, `BUSH_FOREST`, `CLIFF_TERRAIN` are defined in a part you did not send. Whether it plays well is another question, and that one the game must answer.

---

### 814

> **They ask:** I removed a line that looked like a title. Was that wrong?
>
> ```rms
> <PLAYER_SETUP>
>   ai_info_map_type ARABIA 0 0 0
>
> <LAND_GENERATION>
>   base_terrain DESERT
>
>   create_land
>   {
>     terrain_type MED_WATER
>     other_zone_avoidance_distance 5
>   }
>   create_player_lands
>   {
>     terrain_type PLAYER_TERRAIN
>     base_size 13
>     base_elevation 7
>     number_of_tiles  960
>     clumping_factor 20
>     left_border 9
>     right_border 9
>     top_border 9
>     bottom_border 9
>   }
>
> <TERRAIN_GENERATION>
>   create_terrain DEEP_WATER
>   {
>     base_terrain MED_WATER
>     land_percent 50
>     number_of_clumps 100
>     clumping_factor 5
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain GRASS
>   {
>     base_terrain PLAYER_TERRAIN
>     land_percent 100
>     number_of_clumps 1000
>     clumping_factor 100
>     set_avoid_player_start_areas
>   }
>   create_terrain FOREST
>   {
>     base_terrain GRASS
>     number_of_tiles  100
>     number_of_clumps 16
>     clumping_factor 20
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 1
>   }
>
>   create_elevation 6
>   {
>     base_terrain MED_WATER
>     number_of_clumps 200
>     number_of_tiles  4000
>     set_scale_by_size
>   }
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 6`. Each command belongs to its section, and without the heading this one stands in the section above.

The piece mended:

```rms
<ELEVATION_GENERATION>
  create_elevation 6
  {
    base_terrain MED_WATER
    number_of_clumps 200
    number_of_tiles  4000
    set_scale_by_size
  }
```

Everything else may stay as it is. Generate the map and see. I take for granted that `PLAYER_TERRAIN` is defined in a part you did not send.

---

### 815

> **They ask:** Just show me the faulty line and its cure.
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
>   start random
>   percent_chance 33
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

### 816

> **They ask:** Give me a full list of what is broken, and the cure for each.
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
>
>   min_distance_to_map_edge   15
>   avoid_forest_zone      3
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** There is no `DLC_WATRE5`. The name is `DLC_WATER5`. The game does not complain of a name it does not know, so you only see it on the map.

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

**2.** `if PACIFICEXTRASPACE` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
create_object TRANSPORT_SHIP
{
  set_place_for_every_player
  number_of_objects    1

if PACIFICEXTRASPACE
  max_distance_to_players    50
else
  max_distance_to_players    40
endif

  min_distance_to_map_edge   15
  avoid_forest_zone      3
}
```

Everything else may stay as it is. Generate the map and see.

---

### 817

> **They ask:** I get the wrong case on some settings.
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
>   else if THEME_AUTUMN_COLD
>     color_correction CC_WINTER
>   endif
>
>   create_terrain PLACEHOLDER_FOREST
>   {
>     base_terrain TRANSITION_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain TRANSITION_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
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

I have read it, not played it: generate it once and look. I take for granted that `PLACEHOLDER_FOREST`, `TRANSITION_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 818

> **They ask:** Is every line here in its right place?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain WATER_MEDIUM
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>   terrain_to_place_on GRASS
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
>   create_terrain WATER_MEDIUM
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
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
>   create_terrain WATER_MEDIUM
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
> ```

**Vitruvius:** `terrain_to_place_on GRASS` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

Here it is as it should be:

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain WATER_MEDIUM
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 1
}
```

I found nothing else wrong in what you sent.

---

### 819

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> > *[Map of 4,615 characters, whole in the lesson itself.]*

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

```rms
start_random
percent_chance 50
#const HUNTABLE 1019
percent_chance 50
#const HUNTABLE 1026
end_random
```

**2.** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

```rms
create_object DLC_OSTRICH
{
  number_of_objects          3
  number_of_groups        1
  group_placement_radius     3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
start_random
percent_chance 50
   min_distance_to_players    14
   max_distance_to_players    17
percent_chance 50
   min_distance_to_players    17
   max_distance_to_players    21
end_random

  avoid_forest_zone 1

      if EMPIRE_WARS
avoid_actor_area 12
avoid_actor_area 14
      else
     endif
}
```

**3.** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

```rms
create_object DLC_ZEBRA
{
  number_of_objects          5
  number_of_groups        1
  group_placement_radius     3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
start_random
percent_chance 50
   min_distance_to_players    14
   max_distance_to_players    17
percent_chance 50
   min_distance_to_players    17
   max_distance_to_players    21
end_random

  avoid_forest_zone 1

      if EMPIRE_WARS
avoid_actor_area 12
avoid_actor_area 14
      else
     endif
}
```

I found nothing else wrong in what you sent.

---

### 820

> **They ask:** Please find the mistake.
>
> ```rms
> <OBJECTS_GENERATION>
> if DEATH_MATCH
> elseif DEFEND_WONDER
> else
>
> /* starting sheep - start with 1 under your control */
> create_object DLC_GOAT {
>   number_of_objects 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   set_circular_placement
>   find_closest
>   actor_area 6
>   actor_area_radius 1
> }
> create_object DLC_GOAT {
>   number_of_objects 1
>   set_place_for_every_player
>   min_distance_to_players 7
>   set_circular_placement
>   actor_area_to_place_in 6
> }
>
> create_object BOAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   min_distance_to_players 15
>   max_distance_to_players 19
>   set_circular_placement
>   min_distance_group_placement 2
> }
>
> /* far sheep */
> create_object DLC_GOAT {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 33
>       min_distance_to_players 14
>       max_distance_to_players 18
>     percent_chance 34
>       min_distance_to_players 18
>       max_distance_to_players 22
>     percent_chance 33
>       min_distance_to_players 22
>       max_distance_to_players 26
>   end_random
>   set_circular_placement
>   avoid_forest_zone 2
>   min_distance_group_placement 2
> }
>
> create_object DLC_OSTRICH {
>   start_random
>     percent_chance 40  number_of_objects 4
>     percent_chance 50  number_of_objects 3
>   end_random
>   number_of_groups 1
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   start_random
>     percent_chance 25
>       min_distance_to_players 14
>       max_distance_to_players 18
>     percent_chance 25
>       min_distance_to_players 18
>       max_distance_to_players 22
>     percent_chance 25
>       min_distance_to_players 22
>       max_distance_to_players 26
>     percent_chance 25
>       min_distance_to_players 26
>       max_distance_to_players 30
>   end_random
>   set_circular_placement
>   min_distance_group_placement 2
>   avoid_actor_area 11 /* forage */
> }
>
> endif
> ```

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

Here it is as it should be:

```rms
create_object DLC_OSTRICH {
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
    percent_chance 25
      min_distance_to_players 14
      max_distance_to_players 18
    percent_chance 25
      min_distance_to_players 18
      max_distance_to_players 22
    percent_chance 25
      min_distance_to_players 22
      max_distance_to_players 26
    percent_chance 25
      min_distance_to_players 26
      max_distance_to_players 30
  end_random
  set_circular_placement
  min_distance_group_placement 2
  avoid_actor_area 11 /* forage */
}
```

I found nothing else wrong in what you sent.

---

### 821

> **They ask:** The BOAR near each town is missing.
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
>   number_of_objects          1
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
>   set_place_for_every_player
>   min_distance_to_players    16
>   max_distance_to_players    22
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own BOAR, so `set_place_for_every_player` needs it beside it, or nothing is placed.

So it should stand:

```rms
create_object BOAR
{
  number_of_objects          1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    16
  max_distance_to_players    22
}
```

The rest of the piece is sound. The game has the last word.

---

### 822

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
> /* the outside */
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
> }
> set_avoid_player_start_areas
>
> /* the crater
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
>   land_percent 1000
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
>   endif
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

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `set_avoid_player_start_areas` stands below the `}` of `create_terrain DLC_FORESTAUTUMN`, outside every block, and there it means nothing. It belongs inside.

```rms
create_terrain DLC_FORESTAUTUMN {
  base_terrain GRASS
  land_percent 9
  number_of_clumps 20
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

**2.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* the crater */
```

**3.** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

```rms
create_terrain DIRT3 {
  base_terrain DESERT
  land_percent 100
  number_of_clumps 999
  height_limits 2 2
  terrain_mask 1
}
```

I have read it, not played it: generate it once and look. I take for granted that `GRASS_CLIFFS`, `GRAVEL_DRY` are defined in a part you did not send.

---

### 823

> **They ask:** Something is incomplete here.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT_SNOW
> {
>   base_terrain ICE
>   land_percent 100
>   if TINY_MAP
>     height_limits 5 5
>   elseif SMALL_MAP
>     height_limits 5 5
>   elseif MEDIUM_MAP
>     height_limits 6 6
>   elseif LARGE_MAP
>     height_limits 6 6
>   elseif HUGE_MAP
>     height_limits 7 7
>   elseif GIGANTIC_MAP
>     height_limits 7 7
>   endif
> }
> create_terrain SNOW_FOREST
> {
>   base_terrain DIRT_SNOW
>   number_of_tiles 25
>   number_of_clumps
>   set_scale_by_groups
> }
> create_terrain ICY_BEACH
> {
>   base_terrain GRASS_SNOW
>   land_percent 1
>   number_of_clumps 3
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   set_flat_terrain_only
>   height_limits 0 0
>   spacing_to_other_terrain_types 3
> }
> create_terrain WATER
> {
>   base_terrain ICY_BEACH
>   land_percent 100
>   number_of_clumps 1000
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   set_flat_terrain_only
>   height_limits 0 0
>   spacing_to_other_terrain_types 1
> }
> ```

**Vitruvius:** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 2, so change it if you meant another.

Here it is as it should be:

```rms
create_terrain SNOW_FOREST
{
  base_terrain DIRT_SNOW
  number_of_tiles 25
  number_of_clumps 2
  set_scale_by_groups
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `ICY_BEACH` is defined in a part you did not send.

---

### 824

> **They ask:** Find the bug in this.
>
> ```rms
> <PLAYER_SETUP>
>   #include_drs includes/preliminaries.inc
>   #include_drs includes/gaia_civilisation.inc
>
>   #define WATER_NONE
>   #include_drs includes/water_preset.inc
>   water_definition WATER_PRESET
>
>   random_placement
>   ai_info_map_type SERENGETI 0 0
>
>   if CONFINED_SETUP
>     #const CONFINED_INCREASE 1.2
>   else
>     #const CONFINED_INCREASE 1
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
>   create_player_lands
>   {
>     if CONFINED_SETUP
>       terrain_type BASE_TERRAIN
>     else
>       terrain_type SPAWN_PLACEHOLDER
>     endif
>
>     if CONFINED_SETUP
>       number_of_tiles 0
>       base_size 0
>     else
>       number_of_tiles 1700
>       base_size 16
>     endif
>
>     clumping_factor 15
>     other_zone_avoidance_distance 2
>
>     if MAPSIZE_MINI
>       circle_radius 33 0
>     elseif MAPSIZE_TINY
>       if 2_PLAYER_GAME
>         circle_radius rnd(32,34) 6
>       else
>         circle_radius 34 1
>       endif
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

**Vitruvius:** This piece is sound: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `BASE_TERRAIN` is defined in a part you did not send. Whether it plays well is another question, and that one the game must answer.

---

[Next page](wounds_v1_29.md)
