# Bug and cure: real maps, broken and mended, page 12 of 35

### 330

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <PLAYER_SETUP>
> random_placement
> ai_info_map_type BLACK_FOREST 0 0 0
> behavior_version 1
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain LEAVES
>
> create_player_lands  {
>   land_id 8
>   terrain_type GRASS2
>   number_of_tiles 641
>   base_size 10
>   other_zone_avoidance_distance 6
> }
>
> if KING_OT_HILL #define SPECIAL_CENTER
> elseif BATTLE_ROYALE #define SPECIAL_CENTER
> endif
>
> if SPECIAL_CENTER
> create_land  {
>   terrain_type GRASS2
>   number_of_tiles 641
>   base_size 10
>   land_position 50 50
> }
> endif
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

Here it is as it should be:

```rms
create_player_lands  {
  terrain_type GRASS2
  number_of_tiles 641
  base_size 10
  other_zone_avoidance_distance 6
}
```

The rest is in order.

---

### 331

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> /* =================================================================================================== */
> /*inconsistent lowlands */
>
> create_object LOWLAND_FORAGE {
>   number_of_groups 2
>   set_scaling_to_map_size
>   number_of_objects 3
>   group_variance 2
>   group_placement_radius 2
>   set_tight grouping
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 15
>   terrain_to_place_on LOW_MAP_BASE_TERRAIN
> }
> create_object GOLD {
>   number_of_groups 2
>   set_scaling_to_map_size
>   number_of_objects 3
>   group_variance 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 15
>   terrain_to_place_on LOW_MAP_BASE_TERRAIN
> }
>
> create_object LOWLAND_SHEEP {
>   number_of_groups 2
>   set_scaling_to_map_size
>   number_of_objects 1
>   group_variance 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 15
>   terrain_to_place_on LOW_MAP_BASE_TERRAIN
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

```rms
/* inconsistent lowlands */
```

**2.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object LOWLAND_FORAGE {
  number_of_groups 2
  set_scaling_to_map_size
  number_of_objects 3
  group_variance 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 1
  temp_min_distance_group_placement 15
  terrain_to_place_on LOW_MAP_BASE_TERRAIN
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `LOWLAND_FORAGE`, `LOW_MAP_BASE_TERRAIN`, `LOWLAND_SHEEP` are defined in a part you did not send.

---

### 332

> **They ask:** What is wrong in this part of my map?
>
> > *[Map of 4,662 characters, whole in the lesson itself.]*

**Vitruvius:** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

The piece mended:

```rms
/* Transition Start */
```

Everything else may stay as it is. Generate the map and see. I take for granted that `MONGOLIA_TRANSITION`, `MONGOLIA_TERRAIN`, `KOREA_TERRAIN`, `KOREA_TRANSITION` are defined in a part you did not send.

---

### 333

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_RAINFOREST
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_RAINFOREST
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_RAINFOREST
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
>   color_correction  CC_JUNGLE
>
> <OBJECTS_GENERATION>
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> #define GNR_REGICIDETOWER /* only tower + king */
>
> #define GNR_GIVETRANSPORT
>
> #define GNR_EMP_W_NOSPACE
> #define GNR_EMP_CLUMPLUMBER
> #define GNR_RESSUPERCLOSE
>
> #const HERDABLE_A 1142
> #const HERDABLE_B 1142
>
> #define GNR_GIVEHERD_A
> ```

**Vitruvius:** This piece is sound: every one of the 3 blocks is closed, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 334

> **They ask:** Look at my numbers, please. Is one impossible?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain HILL_FOREST
>   {
>     base_terrain HILL_TERRAIN
>     land_percent 1000
>     number_of_clumps 512
>     set_scale_by_groups
>     height_limits 4 5
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain HILL_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     height_limits 0 0
>   }
>
>   create_terrain HILL_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     height_limits 1 1
>     terrain_mask 1
>   }
>
>   create_terrain HILL_FOREST
>   {
>     base_terrain HILL_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     height_limits 3 5
>     terrain_mask 1
>   }
>
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 4
>     number_of_clumps 36
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 2
>     set_flat_terrain_only
>     height_limits 0 0
>     terrain_mask 2
>   }
>
>   create_terrain BLOCK_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 32
>     number_of_clumps 6
>     set_scale_by_size
>     set_scale_by_groups
>     set_avoid_player_start_areas 26
>     spacing_to_other_terrain_types 2
>     set_flat_terrain_only
>     height_limits 0 0
>     terrain_mask 2
>   }
> ```

**Vitruvius:** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

Here it is as it should be:

```rms
create_terrain HILL_FOREST
{
  base_terrain HILL_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  height_limits 4 5
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `HILL_FOREST`, `HILL_TERRAIN`, `BASE_TERRAIN`, `BASE_FOREST`, `BLOCK_TERRAIN` are defined in a part you did not send.

---

### 335

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <OBJECTS_GENERATION>
> /* Far Gold */
> create_object GOLD
> {
>   number_of_objects         rnd(3,5)  /* How many GOLD tiles per group */
>   number_of_groups           3    /* How many groups of GOLD per player */
>   set_scaling_to_map_size
>   actor_area_to_place_in         69    /* Must be placed within actor area 69 */
>   set_tight grouping              /* Grouping type set to tight for this GOLD */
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
>   min_distance_to_players       16    /* Minimum distance of RELIC generation from land origin */
>   max_distance_to_players       32    /* Maximum distance of RELIC generation from land origin */
>   temp_min_distance_group_placement   20    /* Avoid placement of this create_object type within 20 tiles */
>   avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped RELIC */
>   enable_tile_shuffling            /* Increases randomness of object positions */
> }
> ```

**Vitruvius:** Wrong:

```rms
set_tight grouping              /* Grouping type set to tight for this GOLD */
```

Right:

```rms
set_tight_grouping              /* Grouping type set to tight for this GOLD */
```

`set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

---

### 336

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT
> {
>   base_terrain                   ROAD
>   number_of_clumps               100
>   land_percent                   100
> }
>
> create_terrain GRASS3
> {
>   base_terrain                   GRASS
>   number_of_clumps               16
>   spacing_to_other_terrain_types 0
>   land_percent                   1
>   set_scale_by_size
>   terrain_mask 1
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps               7
>   set_avoid_player_start_areas
>   set_scale_by_groups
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
> #define GNR_STARTGS_5WBLOCK
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #const HERDABLE_A 833
> #const HERDABLE_B 833
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
>
> const HUNTABLE 65
>
> #define GNR_GIVEHUNT
> #define GNR_HUNT3OR4CLASSIC
>
> #const LURABLE_A 822
> #const LURABLE_B 822
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES_THREE
>
> #define GNR_FARGMODERN_GIVE
> #define GNR_FARSMODERN_GIVE
>
> #define GNR_FARG_CLASSIC
> #define GNR_FARS_CLASSIC
>
> #include_drs GeneratingObjects.inc
>
> if BATTLE_ROYALE
> else
>
> create_object JAGUAR
> {
>   number_of_objects          1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players    40
>   max_distance_to_players    37
> }
>
> create_object WOLF
> {
>   number_of_objects          1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players    37
>   max_distance_to_players    40
> }
>
> endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

```rms
#const HUNTABLE 65
```

**2.** In `create_object JAGUAR` the least distance, 40, is greater than the greatest, 37. The game finds no such place and lays nothing, without a word.

```rms
create_object JAGUAR
{
  number_of_objects          1
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players    37
  max_distance_to_players    40
}
```

The rest is in order.

---

### 337

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <LAND_GENERATION>
>   base_terrain BASE_PLACEHOLDER
>   enable_waves 1
>
>   create_land
>   {
>     terrain_type ISLAND_TERRAIN
>     land_percent 100
>     base_size 2
>     top_border 44
>     left_border 44
>     right_border 44
>     bottom_border 44
>     base_elevation 1
>     land_position 50 50
>     land_id 420
>   }
>
>   create_player_lands
>   {
>     terrain_type EDGE_TERRAIN
>     land_percent 100
>     base_size 8
>     clumping_factor 15
>
>     if TINY_MAP
>       top_border 12
>       left_border 12
>       right_border 12
>       bottom_border 12
>     elseif SMALL_MAP
>       top_border 11
>       left_border 11
>       right_border 11
>       bottom_border 11
>     elseif MEDIUM_MAP
>       top_border 10
>       left_border 10
>       right_border 10
>       bottom_border 10
>     elseif LARGE_MAP
>       top_border 9
>       left_border 9
>       right_border 9
>       bottom_border 9
>     elseif HUGE_MAP
>       top_border 8
>       left_border 8
>       right_border 8
>       bottom_border 8
>     elseif GIGANTIC_MAP
>       top_border 7
>       left_border 7
>       right_border 7
>       bottom_border 7
>     elseif LUDIKRIS_MAP
>       top_border 4
>       left_border 4
>       right_border 4
>       bottom_border 4
>     endif
>
>     other_zone_avoidance_distance 12
>     base_elevation 1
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
>     elseif GIGANTIC_MAP
>       circle_radius 37 0
>     elseif LUDIKRIS_MAP
>       circle_radius 38 0
>     endif
>   }
>
>   create_elevation 1
>   {
>     enable_balanced_elevation
>     base_terrain EDGE_TERRAIN
>     number_of_tiles 100000
>     number_of_clumps 100000
>   }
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
> ```

**Vitruvius:** `create_elevation 1` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

Put this in its place:

```rms
<ELEVATION_GENERATION>
  create_elevation 1
  {
    enable_balanced_elevation
    base_terrain EDGE_TERRAIN
    number_of_tiles 100000
    number_of_clumps 100000
  }
```

I have read it, not played it: generate it once and look. I take for granted that `BASE_PLACEHOLDER`, `ISLAND_TERRAIN`, `EDGE_TERRAIN` are defined in a part you did not send.

---

### 338

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> /* *************************************** */
> <TERRAIN_GENERATION>
>
> /* PRIMARY FOREST */
>
> create_terrain JUNGLE
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 7
>   number_of_clumps 10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PRIMARY PATCH */
>
> create_terrain DIRT
> {
>   base_terrain GRASS
>   number_of_clumps 8
>   spacing_to_other_terrain_types 0
>   land_percent 9
>   set_scale_by_size
> }
>
> /* SECONDARY FOREST */
>
> create_terrain PALM_DESERT
> {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 3
>   land_percent 1
>   number_of_clumps 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* SECONDARY PATCH
>
> create_terrain GRASS3
> {
>   base_terrain GRASS
>   number_of_clumps 24
>   spacing_to_other_terrain_types 0
>   land_percent 2
>   set_scale_by_size
> }
>
> /* MIXING WATER */
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps 8
> spacing_to_other_terrain_types 3
> land_percent 10
> }
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps 20
> spacing_to_other_terrain_types 3
> land_percent 2
> }
>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> number_of_clumps 8
> spacing_to_other_terrain_types 3
> land_percent 2
> }
>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> number_of_clumps 20
> spacing_to_other_terrain_types 1
> land_percent 1
> }
> ```

**Vitruvius:** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

The piece mended:

```rms
/* SECONDARY PATCH */
```

The rest of the piece is sound. The game has the last word.

---

### 339

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain LAYER_A
> {
>   base_terrain                   LAYER_C
> if TINY_MAP
>   spacing_to_other_terrain_types 4
> elseif SMALL_MAP
>   spacing_to_other_terrain_types 4
> else
>   spacing_to_other_terrain_types 6
> endif
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>   create_terrain LAYER_A
> {
>   base_tterrain                   LAYER_C
> if TINY_MAP
>   spacing_to_other_terrain_types 3
> elseif SMALL_MAP
>   spacing_to_other_terrain_types 3
> else
>   spacing_to_other_terrain_types 6 /* originally 6 */
> endif
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> if PH_TROPHICALSOUTH
>   create_terrain WATER
> elseif PH_TROPHICALEAST
>   create_terrain WATER
> else
>   create_terrain VODA
> {
>   base_terrain                   LAYER_C
>   land_percent                   2
>   number_of_clumps               8
>   height_limits 0 0
>   spacing_to_other_terrain_types 1
> }
>
> if PH_TROPHICALSOUTH
>   create_terrain WATER
> elseif PH_TROPHICALEAST
>   create_terrain WATER
> else
>   create_terrain VODA
> endif
> {
>   base_terrain                   LAYER_C
>   land_percent                   2  /* orinally 2 */
>   number_of_clumps               8
>   height_limits 0 0
>   spacing_to_other_terrain_types 1
> }
>
>   create_terrain LAYER_A
> {
>   base_terrain                   LAYER_C
>   land_percent                   100
>   number_of_clumps     1000
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** In `create_terrain LAYER_A` the word `base_tterrain` is misspelt. It should be `base_terrain`. There is no error message for this, so the line simply does nothing.

```rms
create_terrain LAYER_A
{
  base_terrain                   LAYER_C
if TINY_MAP
  spacing_to_other_terrain_types 3
elseif SMALL_MAP
  spacing_to_other_terrain_types 3
else
  spacing_to_other_terrain_types 6 /* originally 6 */
endif
  land_percent                   100
  number_of_clumps               1000
}
```

**2.** The `endif` that belongs to `if PH_TROPHICALSOUTH` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
if PH_TROPHICALSOUTH
  create_terrain WATER
elseif PH_TROPHICALEAST
  create_terrain WATER
else
  create_terrain VODA
endif
```

Nothing else here troubles me. Try it in the game.

---

### 340

> **They ask:** I removed a line that looked like a title. Was that wrong?
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type    DLC_ROADGRAVEL      /* Set the Terrain type for this land to road gravel */
>   land_percent            100        /* 100% of map area for the central city */
>   land_position           50 50      /* Land located in exact center of map */
>   left_border             28          /* Left edge of land generation in percent */
>     right_border            28          /* Right edge of land generation in percent */
>     top_border              28          /* Top edge of land generation in percent */
>     bottom_border           28          /* Bottom edge of land generation in percent */
>     border_fuzziness        100        /* 100% border adherence */
>     clumping_factor         40        /* The extent to which land growth prefers to clump together near existing tiles */
>   land_id                 11        /* Central city land id set to 11 */
> }
>
> /* ELEVATION_GENERATION: Create hills */
> create_elevation 4                 /* Sets max height allowed in create_elevation (0-16) */
> {
>   base_terrain         WOODIES      /* Terrain type to apply elevation */
>   set_scale_by_size              /* Scales tile count by map size */
>   number_of_tiles       1024      /* Amount of elevated tiles */
>   number_of_clumps       (LENGTH / 4)  /* Amount of hills - LENGTH divided by 4 */
>   enable_balanced_elevation          /* To keep elevation balanced across entirety of map */
> }
> ```

**Vitruvius:** `create_elevation 4` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

So it should stand:

```rms
<ELEVATION_GENERATION>
create_elevation 4                 /* Sets max height allowed in create_elevation (0-16) */
{
  base_terrain         WOODIES      /* Terrain type to apply elevation */
  set_scale_by_size              /* Scales tile count by map size */
  number_of_tiles       1024      /* Amount of elevated tiles */
  number_of_clumps       (LENGTH / 4)  /* Amount of hills - LENGTH divided by 4 */
  enable_balanced_elevation          /* To keep elevation balanced across entirety of map */
}
```

I have read it, not played it: generate it once and look.

---

### 341

> **They ask:** check this please
>
> ```rms
> <TERRAIN_GENERATION>
> /* PRIMARY FOREST */
> create_terrain PALM_DESERT
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   number_of_clumps               8
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain DIRT
> {
>   base_terrain                   DESERT
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 0
>   land_percent                   100
> }
> set_scale_by_size
>
> create_terrain DIRT3
> {
>   base_terrain                   DIRT
>   number_of_clumps               16
>   spacing_to_other_terrain_types 0
>   land_percent                   5
>   set_scale_by_size
> }
>
> create_terrain DIRT2
> {
>   base_terrain                   DIRT
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> ```

**Vitruvius:** `set_scale_by_size` stands below the `}` of `create_terrain DIRT`, outside every block, and there it means nothing. It belongs inside.

The piece mended:

```rms
create_terrain DIRT
{
  base_terrain                   DESERT
  number_of_clumps               1000
  spacing_to_other_terrain_types 0
  land_percent                   100
  set_scale_by_size
}
```

I found nothing else wrong in what you sent.

---

### 342

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_BLEND_B
>   {
>   terrain_to_place_on GRASS
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 24
>     clumping_factor -10
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_BLEND_C
>   {
>     base_terrain BASE_TERRAIN
>     Land_percent 8
>     number_of_clumps 24
>     set_scale_by_groups
>     clumping_factor -10
>     terrain_mask 1
>   }
>
>   create_terrain BASE_BLEND_D
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 24
>     set_scale_by_groups
>     clumping_factor -10
>     terrain_mask 1
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain BEACH_TERRAIN
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 1
>     number_of_clumps 32
>     set_scale_by_groups
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
> }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain BEACH_TERRAIN
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 1
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `terrain_to_place_on GRASS` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

```rms
create_terrain BASE_BLEND_B
{
  base_terrain BASE_TERRAIN
  land_percent 2
  number_of_clumps 24
  clumping_factor -10
  set_scale_by_groups
  terrain_mask 1
}
```

**2.** `Land_percent` has capitals, and this language tells large letters from small ones. Commands are written small: `land_percent`.

```rms
create_terrain BASE_BLEND_C
{
  base_terrain BASE_TERRAIN
  land_percent 8
  number_of_clumps 24
  set_scale_by_groups
  clumping_factor -10
  terrain_mask 1
}
```

**3.** After `create_terrain WATER_SHALLOW` stands a second `}` that closes nothing. Take it out.

```rms
create_terrain WATER_SHALLOW
{
  base_terrain PLACEHOLDER_TERRAIN_A
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BASE_BLEND_B`, `BASE_TERRAIN`, `BASE_BLEND_C`, `BASE_BLEND_D`, `BEACH_TERRAIN` are defined in a part you did not send.

---

### 343

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <TERRAIN_GENERATION>
> #define WMASK_NOSEASONS
> #include_drs F_WaterMasking.inc
>
> /* ***************************************************** */
>
> #const MEDIFOREST = 88
>
> /* PRIMARY FOREST */
> create_terrain MEDIFOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 3
>   land_percent                   3
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain MEDIFOREST
> {
>   base_terrain                   DIRT3
>   spacing_to_other_terrain_types 3
>   land_percent                   4
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain PALM_DESERT
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 2
>   land_percent                   1
>   number_of_clumps               4
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DLC_DIRT4
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DLC_DIRT4
>   land_percent                   100
>   number_of_clumps               100
> }
> ```

**Vitruvius:** `#const` takes no `=`. Only spaces stand between the name and its number.

Here it is as it should be:

```rms
#const MEDIFOREST 88
```

The rest of the piece is sound. The game has the last word.

---

### 344

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <LAND_GENERATION>
>   create_land
>   {
>     terrain_type MOUNTAIN_TERRAIN
>     land_percent 100
>     base_size 0
>     top_border 18
>     left_border 18
>     right_border 18
>     bottom_border 18
>     land_position 50 20
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type MOUNTAIN_TERRAIN
>     land_percent 100
>     base_size 0
>     top_border 18
>     left_border 18
>     right_border 18
>     bottom_border 18
>     land_position 20 50
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type MOUNTAIN_TERRAIN
>     land_percent 100
>     base_size 0
>     top_border 18
>     left_border 18
>     right_border 18
>     bottom_border 18
>     land_position 80 50
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type MOUNTAIN_TERRAIN
>     land_percent 100
>     base_size 0
>     top_border 18
>     left_border 18
>     right_border 18
>     bottom_border 18
>     land_position 50 80
>     land_id 500
>   }
>
>   create_player_lands
>   {
>     terrain_type SPAWN_PLACEHOLDER
>     number_of_tiles 1024
>     base_size 12
>     clumping_factor 15
>     other_zone_avoidance_distance 2
>     circle_radius 42 0
>   }
> ```

**Vitruvius:** I find no fault in it: every one of the 5 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `MOUNTAIN_TERRAIN` is defined in a part you did not send. So I change nothing. I will not invent a fault to please you.

---

### 345

> **They ask:** Since my last edit the map is a mess after one point.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN_E
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_specific_terrain SHALLOWS 3
>   }
>
>   create_terrain SHALLOWS
>   {
>     base_terrain WATER_SHALLOW
>     number_of_tiles (80 * MAPSCALE_SIDE)
>     number_of_clumps (6 * MAPSCALE_SIDE)
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_E
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>
>   create_terrain PLACEHOLDER_TERRAIN_E
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_E
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
> ```

**Vitruvius:** The block of `create_terrain PLACEHOLDER_TERRAIN_E` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

So it should stand:

```rms
create_terrain PLACEHOLDER_TERRAIN_E
{
  base_terrain WATER_SHALLOW
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `PLACEHOLDER_TERRAIN_E` is defined in a part you did not send.

---

### 346

> **They ask:** The GOLD near each town is missing.
>
> > *[Map of 3,306 characters, whole in the lesson itself.]*

**Vitruvius:** For things that belong to nobody, such as GOLD, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

The piece mended:

```rms
create_object GOLD {
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  set_circular_placement
  find_closest
  min_distance_group_placement 4
  max_distance_to_other_zones 6
  avoid_forest_zone 4
}
```

I have read it, not played it: generate it once and look.

---

### 347

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT {
>   base_terrain DIRT_FOUNDATION
>   if ECL_STYLE  land_percent 23
>   else       land_percent 30
>   endif
>   number_of_clumps 40
>   set_scale_by_groups
>   spacing_to_other_terrain_types 0
>   set_avoid_player_start_areas
> }
>
> if DE_AVAILABLE
>   create_terrain DLC_DESERTGRAVEL {
>     base_terrain DIRT_FOUNDATION
>     land_percent 100
>     number_of_clumps 9320
>     terrain_mask 2
>   }
>   create_terrain DLC_DESERTGRAVEL {
>     base_terrain BEACH
>     land_percent 100
>     number_of_clumps 9320
>   }
> endif
>
> /* =================================================================================================== */
> <CONNECTION_GENERATION>
>
> create_connect_all_players_land {
>   replace_terrain PALM_DESERT DESERT
>   terrain_cost DIRT 1
>   terrain_cost DESERT 1
>   terrain_cost DIRT_FOUNDATION 1
>   terrain_cost PALM_DESERT 5
>   terrain_size PALM_DESERT 3 0
> }
>
> /* =================================================================================================== */
> <OBJECTS_GENERATION>
> if DLC
>   create_object DLC_BOULDER_A {
>     number_of_objects 9320
>     terrain_to_place_on ICE
>   }
> else
>   create_object ROCK {
>     number_of_objects 9320
>     terrain_to_place_on ICE
>   }
>
> if DLC
>   create_object DLC_BOULDER_B {
>     number_of_objects 3
>     set_scaling_to_map_size
>     min_distance_to_players 14
>     set_circular_placement
>     min_distance_group_placement 2
>     temp_min_distance_group_placement 15
>     avoid_forest_zone 3
>     avoid_cliff_zone 3
>   }
>   create_object DLC_BOULDER_C {
>     number_of_objects 1
>     set_scaling_to_map_size
>     min_distance_to_players 18
>     set_circular_placement
>     min_distance_group_placement 3
>     temp_min_distance_group_placement 25
>     avoid_forest_zone 3
>     avoid_cliff_zone 3
>   }
> endif
>
> /*prevent resources stuck in forests */
> if DE_AVAILABLE  /* we can avoid forests with the new avoidance attribute in DE */
> else
>   create_object MASKING_UNIT {
>     number_of_objects 9320
>     set_gaia_object_only
>     temp_min_distance_group_placement 1
>     min_distance_group_placement 2
>     terrain_to_place_on PALM_DESERT
>   }
> endif
> create_object MASKING_UNIT {
>   number_of_objects 9320
>   set_gaia_object_only
>   temp_min_distance_group_placement 1
>   min_distance_group_placement 3
>   terrain_to_place_on BEACH
> }
> create_object MASKING_UNIT {
>   number_of_objects 9320
>   set_gaia_object_only
>   temp_min_distance_group_placement 1
>   min_distance_group_placement 2
>   terrain_to_place_on DIRT_FOUNDATION
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `if DLC` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
if DLC
  create_object DLC_BOULDER_A {
    number_of_objects 9320
    terrain_to_place_on ICE
  }
else
  create_object ROCK {
    number_of_objects 9320
    terrain_to_place_on ICE
  }
endif
```

**2.** Between `/*` and the first word a space is missing. Without it this is no remark to the game.

```rms
/* prevent resources stuck in forests */
```

The rest is in order. I take for granted that `DIRT_FOUNDATION`, `MASKING_UNIT` are defined in a part you did not send.

---

### 348

> **They ask:** Sometimes this part is missing altogether.
>
> ```rms
> <OBJECTS_GENERATION>
> start_random
>   percent_chance 23 #define AVIAN_SQUAD_ONE
>   percent_chance 33 #define AVIAN_SQUAD_TWO
>   percent_chance 33 #define AVIAN_SQUAD_THREE
>   percent_chance 1 #define AVIAN_SQUAD_FOUR
> end_random
> #const STORMY_DOG 862
> if AVIAN_SQUAD_ONE
> create_object HAWK
> {
>    number_of_objects 1
> }
>
> create_object MACAW
> {
>    number_of_objects 1
> }
> elseif AVIAN_SQUAD_TWO
> create_object HAWK
> {
>    number_of_objects 1
> }
> elseif AVIAN_SQUAD_THREE
> create_object MACAW
> {
>    number_of_objects 1
> }
> elseif AVIAN_SQUAD_FOUR
>   if TINY_MAP
> create_object HAWK
> {
>    number_of_objects 1
> }
>   else
> create_object STORMY_DOG
> {
>    number_of_objects 1
> }
>   endif
> endif
> ```

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

Here it is as it should be:

```rms
start_random
  percent_chance 33 #define AVIAN_SQUAD_ONE
  percent_chance 33 #define AVIAN_SQUAD_TWO
  percent_chance 33 #define AVIAN_SQUAD_THREE
  percent_chance 1 #define AVIAN_SQUAD_FOUR
end_random
```

The rest of the piece is sound. The game has the last word.

---

### 349

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <LAND_GENERATION>
>   create_player_lands
>   {
>     terrain_type PLACEHOLDER_GROUND
>     land_percent 100
>     base_size 12
>     set_circular_base
>     clumping_factor 15
>     top_border 3
>     left_border 3
>     right_border 4
>     bottom_border 4
>     border_fuzziness 1
>     base_elevation 2
>     other_zone_avoidance_distance RIVER_WIDTH
>     set_zone_by_team
>
>     if MAPSIZE_MINI
>       circle_radius 33 0
>     elseif MAPSIZE_TINY
>       circle_radius 34 1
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
>     else if MAPSIZE_MONSTROUS
>       circle_radius 39 6
>     elseif MAPSIZE_LUDICROUS
>       circle_radius 39 6
>     endif
>   }
>
> <ELEVATION_GENERATION>
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain PLACEHOLDER_GROUND
>
>     number_of_tiles (128 * MAPSCALE_AREA)
>     number_of_clumps (24 * MAPSCALE_AREA)
>   }
> ```

**Vitruvius:** Wrong:

```rms
else if MAPSIZE_MONSTROUS
```

Right:

```rms
elseif MAPSIZE_MONSTROUS
```

`else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

---

### 350

> **They ask:** My conditions no longer match each other.
>
> ```rms
> <ELEVATION_GENERATION>
>   create_elevation 2
>   {
>     enable_balanced_elevation
>     base_terrain FIRST_TRANSITION
>
>     if TINY_MAP
>       number_of_tiles 717
>       number_of_clumps 67
>     elseif SMALL_MAP
>       number_of_tiles 1075
>       number_of_clumps 101
>     elseif MEDIUM_MAP
>       number_of_tiles 1434
>       number_of_clumps 134
>     elseif LARGE_MAP
>       number_of_tiles 2048
>       number_of_clumps 192
>     elseif HUGE_MAP
>       number_of_tiles 2458
>       number_of_clumps 230
>     elseif GIGANTIC_MAP
>       number_of_tiles 2970
>       number_of_clumps 278
>     elseif LUDIKRIS_MAP
>       number_of_tiles 11776
>       number_of_clumps 1104
>     endif
>   }
>
>   create_elevation 1
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     if TINY_MAP
>       number_of_tiles 358
>       number_of_clumps 34
>     else if SMALL_MAP
>       number_of_tiles 538
>       number_of_clumps 50
>     elseif MEDIUM_MAP
>       number_of_tiles 717
>       number_of_clumps 67
>     elseif LARGE_MAP
>       number_of_tiles 1024
>       number_of_clumps 96
>     elseif HUGE_MAP
>       number_of_tiles 1229
>       number_of_clumps 115
>     elseif GIGANTIC_MAP
>       number_of_tiles 1485
>       number_of_clumps 139
>     elseif LUDIKRIS_MAP
>       number_of_tiles 5888
>       number_of_clumps 552
>     endif
>   }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

So it should stand:

```rms
create_elevation 1
{
  enable_balanced_elevation
  base_terrain BASE_TERRAIN

  if TINY_MAP
    number_of_tiles 358
    number_of_clumps 34
  elseif SMALL_MAP
    number_of_tiles 538
    number_of_clumps 50
  elseif MEDIUM_MAP
    number_of_tiles 717
    number_of_clumps 67
  elseif LARGE_MAP
    number_of_tiles 1024
    number_of_clumps 96
  elseif HUGE_MAP
    number_of_tiles 1229
    number_of_clumps 115
  elseif GIGANTIC_MAP
    number_of_tiles 1485
    number_of_clumps 139
  elseif LUDIKRIS_MAP
    number_of_tiles 5888
    number_of_clumps 552
  endif
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `FIRST_TRANSITION`, `BASE_TERRAIN` are defined in a part you did not send.

---

### 351

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> /* Relics per map - could be placed later as well */
> // On island style maps, place relics per player instead, to ensure fair distribution
> create_object RELIC
> {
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
>   min_distance_to_players 25
>   set_circular_placement
>   avoid_forest_zone 2
>   avoid_cliff_zone 3
>   min_distance_group_placement 1
> }
>
> /* Berries */
> if DEATH_MATCH
> elseif EMPIRE_WARS /* in this case we already placed them */
> else
> create_object FORAGE
> {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 10
>   find_closest
>   avoid_actor_area 6009
>   actor_area 14
>   actor_area_radius 4
>   min_distance_group_placement 2
>   avoid_forest_zone 4
>   avoid_cliff_zone 3
> }
> endif
>
> /* Primary Gold Mine
> if INFINITE_RESOURCES
> elseif EMPIRE_WARS /* in this case we already placed it */
> else
> create_object GOLD
> {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   find_closest
>   avoid_actor_area 6009
>   max_distance_to_other_zones 7
>   avoid_cliff_zone 3
>   actor_area 12
>   avoid_forest_zone 2
>   actor_area 12
>   actor_area_radius 5
>   avoid_actor_area 14
>   min_distance_group_placement 2
> }
> endif
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* On island style maps, place relics per player instead, to ensure fair distribution */
```

**2.** `set_gaia_object_only` is missing. No player can own FORAGE, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object FORAGE
{
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  find_closest
  avoid_actor_area 6009
  actor_area 14
  actor_area_radius 4
  min_distance_group_placement 2
  avoid_forest_zone 4
  avoid_cliff_zone 3
}
```

**3.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* Primary Gold Mine */
```

**4.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object GOLD
{
  number_of_objects 7
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  find_closest
  avoid_actor_area 6009
  max_distance_to_other_zones 7
  avoid_cliff_zone 3
  actor_area 12
  avoid_forest_zone 2
  actor_area 12
  actor_area_radius 5
  avoid_actor_area 14
  min_distance_group_placement 2
}
```

The rest of the piece is sound. The game has the last word.

---

### 352

> **They ask:** Something in here is broken.
>
> ```rms
> <TERRAIN_GENERATION>
> /* cosmetic water mixing */
> create_terrain MED_WATER {
>   base_terrain WATER
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
>   spacing_to_other_terrain_types 2
> }
> create_terrain DEEP_WATER {
>   base_terrain WATER
>   base_layer MED_WATER
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 2
>   terrain_mask 1
> }
> create_terrain DLC_WATER4 {
>   base_terrain WATER
>   base_layer DEEP_WATER
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 2
>   terrain_mask 1
> }
>
> /* cosmetic land mixing */
> create_terrain DLC_JUNGLELEAVES {
>   base_terrain GASS2
>   land_percent 10
>   number_of_clumps 15
>   set_scale_by_groups
>   terrain_mask 1
> }
> create_terrain DLC_JUNGLEGRASS {
>   base_terrain GRASS2
>   land_percent 10
>   number_of_clumps 15
>   set_scale_by_groups
>   terrain_mask 1
> }
> ```

**Vitruvius:** There is no `GASS2`. The name is `GRASS2`. The game does not complain of a name it does not know, so you only see it on the map.

Mended:

```rms
create_terrain DLC_JUNGLELEAVES {
  base_terrain GRASS2
  land_percent 10
  number_of_clumps 15
  set_scale_by_groups
  terrain_mask 1
}
```

The rest of the piece is sound. The game has the last word.

---

### 353

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> <OBJECTS_GENERATION>
> /* fish */
> create_object ONGRID_PLACEHOLDER {
>   second_object SHORE_FISH
>   number_of_objects 9320
>   set_gaia_object_only
>   temp_min_distance_group_placement 14
>   min_distance_group_placement 0
>   terrain_to_place_on DLC_NEWSHALLOW
> }
> create_object MARLIN2 {
>   number_of_objects 1
>   number_of_groups 9320
>   set_gaia_object_only
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 90
>   terrain_to_place_on DLC_WATER4
> }
> create_object DORADO {
>   number_of_objects 2
>   number_of_groups 9320
>   set_gaia_object_only
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 90
>   terrain_to_place_on DEEP_WATER
> }
>
> /* birds */
> create_object HAWK {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** This piece is sound: every one of the 4 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `ONGRID_PLACEHOLDER` is defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 354

> **They ask:** How large will this get? I am confused by my own script.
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
>   number_of_tiles 200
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

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain SNOW_FOREST` has both. Keep one. I kept the percentage, for that grows with the size of the map.

So it should stand:

```rms
create_terrain SNOW_FOREST
{
  base_terrain                   SNOW
  spacing_to_other_terrain_types 5
  land_percent                   5
  number_of_clumps               20
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

The rest of the piece is sound. The game has the last word.

---

### 355

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <OBJECTS_GENERATION>
> /* Destruction Decoration */
> create_object RUBBLE_1_X_1
> {
>   number_of_objects           3      /* 1-5 RUBBLE_1_X_1 per group */
>   number_of_groups           64      /* 64 groups total */
>   group_variance             2      /* RUBBLE_1_X_1 randomly varied by up to the amount specified */
>   set_scaling_to_map_size                  /* Scales with map size */
>   temp_min_distance_group_placement   4        /* Avoids other RUBBLE_1_X_1 within 4 tiles */
>   set_gaia_object_only                  /* Belongs to Gaia */
>   set_gaia_unconvertible                  /* Cannot be converted */
>     make_indestructible                /* Makes object indestructible */
>   min_distance_to_map_edge     (LENGTH / 3.5)  /* Limiting distance to map edge - Scaled for mapsize */
>   actor_area               666      /* Actor area ID 666 */
> }
> create_object RUBBLE_2_X_2
> {
>   number_of_objects           rnd(1, 3)      /* 1 RUBBLE_2_X_2 per group */
>   number_of_groups           32      /* 32 groups total */
>   set_scaling_to_map_size                  /* Scales with map size */
>   temp_min_distance_group_placement   4        /* Avoids other RUBBLE_2_X_2 within 4 tiles */
>   set_gaia_object_only                  /* Belongs to Gaia */
>   set_gaia_unconvertible                  /* Cannot be converted */
>     make_indestructible                /* Makes object indestructible */
>   min_distance_to_map_edge     (LENGTH / 3)  /* Limiting distance to map edge - Scaled for mapsize */
>   actor_area               777      /* Actor area ID 777 */
> }
> create_object CRATER
> {
>   number_of_objects           2      /* 1-4 CRATER per group */
>   number_of_groups           32      /* 32 groups total */
>   group_variance             2      /* CRATER randomly varied by up to the amount specified */
>   set_scaling_to_map_size                  /* Scales with map size */
>   temp_min_distance_group_placement   4        /* Avoids other CRATER within 4 tiles */
>   set_gaia_object_only                  /* Belongs to Gaia */
>   set_gaia_unconvertible                  /* Cannot be converted */
>     make_indestructible                /* Makes object indestructible */
>   min_distance_to_map_edge     (LENGTH / 4)  /* Limiting distance to map edge - Scaled for mapsize */
>   actor_area               888      /* Actor area ID 888 */
> }
> /* Relic Placement */
> create_object RELIC
> {
>   number_of_objects           2      /* Number of RELIC per-player */
>   set_scaling_to_player_number          /* Scales number of RELIC by player count */
>   min_distance_to_players       8      /* Minimum distance of RELIC generation from land origin */
>   min_distance_to_map_edge   (LENGTH / 4)    /* Limiting distance to map edge - Scaled for mapsize */
>   temp_min_distance_group_placement   8      /* Avoid placement of this create_object type within 8 tiles */
>   enable_tile_shuffling              /* Increases randomness of object positions */
>   avoid_forest_zone           2      /* Avoid FOREST tile to prevent trapped RELIC */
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

### 356

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> > *[Map of 3,569 characters, whole in the lesson itself.]*

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

```rms
create_player_lands
{
  terrain_type SPAWN_TERRAIN
  land_percent 100
  base_size 8
  clumping_factor 15
  other_zone_avoidance_distance 7
  base_elevation 1
  zone 1
}
```

**2.** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 3`. Each command belongs to its section, and without the heading this one stands in the section above.

```rms
<ELEVATION_GENERATION>

  create_elevation 3
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    if TINY_MAP
      number_of_tiles 358
      number_of_clumps 67
    elseif SMALL_MAP
      number_of_tiles 538
      number_of_clumps 101
    elseif MEDIUM_MAP
      number_of_tiles 717
      number_of_clumps 134
    elseif LARGE_MAP
      number_of_tiles 1024
      number_of_clumps 192
    elseif HUGE_MAP
      number_of_tiles 1229
      number_of_clumps 230
    elseif GIGANTIC_MAP
      number_of_tiles 1485
      number_of_clumps 278
    elseif LUDIKRIS_MAP
      number_of_tiles 5888
      number_of_clumps 1104
    endif
  }
```

I found nothing else wrong in what you sent. I take for granted that `SPAWN_TERRAIN`, `BEACH_TERRAIN`, `BASE_TERRAIN`, `RESTRICTION_TERRAIN` are defined in a part you did not send.

---

### 357

> **They ask:** One line here does nothing. Which?
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   20  9  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   19  10  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   18  11  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   17  12  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   16  12  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_ttiles 1  land_position   15  13  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   14  14  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   13  15  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   12  16  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   12  17  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   11  18  clumping_factor 40 }
> ```

**Vitruvius:** `number_of_ttiles` is no command; the name is `number_of_tiles`. The game says nothing about it: it passes over the word, and the setting is lost.

Here it is as it should be:

```rms
create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   15  13  clumping_factor 40 }
```

The rest of the piece is sound. The game has the last word.

---

### 358

> **They ask:** Can you mend this?
>
> ```rms
> <PLAYER_SETUP>
> random_placement
>   ai_info_map_type ARABIA 0 0 0
>
> #include_drs thebr_setup.inc
>
> <LAND_GENERATION>
>
> base_terrain LAYER_A
> enable_waves 0
>
> create_player_lands
> {
>   land_id 4
> terrain_type SNOW
>   land_percent 20
>   base_size 14
>   border_fuzziness 20
> clumping_factor 6
> left_border 12
> right_border 12
> top_border 12
> bottom_border 12
> other_zone_avoidance_distance 14
> base_elevation 7
> /* set_zone_by_team */
> circle_radius 32
> }
>
> /* *********************************** */
> <TERRAIN_GENERATION>
>
> create_terrain SNOW
> {
> base_terrain LAYER_A
> land_percent 100
> number_of_clumps 100
> height_limits 6 7
> }
>
> create_terrain SNOW
> {
> base_terrain LAYER_A
> land_percent 100
> number_of_clumps 100
> height_limits 6 7
> }
>
> create_terrain SNOW
> {
> base_terrain LAYER_A
> land_percent 100
> number_of_clumps 100
> height_limits 6 7
> }
>
> create_terrain SNOW
> {
> base_terrain LAYER_A
> land_percent 100
> number_of_clumps 100
> height_limits 6 7
> }
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

Here it is as it should be:

```rms
create_player_lands
{
terrain_type SNOW
  land_percent 20
  base_size 14
  border_fuzziness 20
clumping_factor 6
left_border 12
right_border 12
top_border 12
bottom_border 12
other_zone_avoidance_distance 14
base_elevation 7
/* set_zone_by_team */
circle_radius 32
}
```

I found nothing else wrong in what you sent.

---

[Next page](wounds_v1_13.md)
