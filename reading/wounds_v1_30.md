# Bug and cure: real maps, broken and mended, page 30 of 34

### 859

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_FORESTDEAD
> {
> base_terrain ROAD
> number_of_tiles 84
> number_of_clumps 2
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
>
> create_terrain LAYER_A
> {
> base_terrain ROAD2
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain LAYER_A
> {
> base_terrain ROAD2
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain LAYER_A
> {
> base_terrain ROAD2
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain LAYER_A
> {
> base_terrain ROAD2
> land_percent 100
> number_of_clumps 100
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
> /* Additional player forests and lakes
>
> create_terrain ICE
> {
> base_terrain SNOW
> lan_percent 1
> number_of_clumps 8
> spacing_to_other_terrain_types 4
> set_avoid_player_start_areas
> height_limits 7 7
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* Additional player forests and lakes */
```

**2.** In `create_terrain ICE` the word `lan_percent` is misspelt. It should be `land_percent`. There is no error message for this, so the line simply does nothing.

```rms
create_terrain ICE
{
base_terrain SNOW
land_percent 1
number_of_clumps 8
spacing_to_other_terrain_types 4
set_avoid_player_start_areas
height_limits 7 7
}
```

Everything else may stay as it is. Generate the map and see.

---

### 860

> **They ask:** There is no KERICEK on my map at all.
>
> ```rms
> <OBJECTS_GENERATION>
> /* Herdables Object Grouping */
> create_object_group HERDABLES
> {
>   add_object HERDABLE_A         50    /* Object HERDABLE_A chance 50% */
>   add_object HERDABLE_B         50    /* Object HERDABLE_B chance 50% */
> }
> create_object HERDABLES
> {
>   number_of_objects           2    /* How many HERDABLE_A per group */
>   number_of_groups           2    /* How many groups of HERDABLE_A per player */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   set_place_for_every_player          /* Places HERDABLE_A for each player land */
>   min_distance_to_players       3    /* Minimum distance of HERDABLE_A generation from land origin */
>   max_distance_to_players       9    /* Maximum distance of HERDABLE_A generation from land origin */
>   set_circular_placement            /* Uses circular distance instead of square */
>   require_path 1                /* Requires a path to the HERDABLE_A */
> }
> /* Forage bushes  */
> create_object KERICEK
> {
>     number_of_objects           6    /* How many FORAGE tiles per group */
>   number_of_groups           1    /* How many groups of FORAGE per player */
>     set_tight_grouping              /* Grouping type set to tight for this object */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   set_place_for_every_player          /* Places FORAGE for each player land */
>   min_distance_to_players       10    /* Minimum distance of FORAGE generation from land origin */
>   max_distance_to_players       6    /* Maximum distance of FORAGE generation from land origin */
>   avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped Resource */
>   require_path 1                /* Requires a path to the FORAGE */
> }
> /* Fish in water features */
> create_object MELKARYBA
> {
>   number_of_objects          6    /* Number of FISH in water */
>   min_distance_group_placement     2     /* Minimum distance between group members */
>   set_scaling_to_map_size            /* Scale number of FISH relative to mapsize */
> }
> create_object FISH_A
> {
>   number_of_objects          3    /* Number of FISH in water */
>   min_distance_group_placement     3     /* Minimum distance between group members */
>   set_scaling_to_map_size            /* Scale number of FISH relative to mapsize */
> }
> ```

**Vitruvius:** In `create_object KERICEK` the least distance, 10, is greater than the greatest, 6. The game finds no such place and lays nothing, without a word.

Mended:

```rms
create_object KERICEK
{
    number_of_objects           6    /* How many FORAGE tiles per group */
  number_of_groups           1    /* How many groups of FORAGE per player */
    set_tight_grouping              /* Grouping type set to tight for this object */
  set_gaia_object_only            /* Required for gaia objects placed per-player */
  set_place_for_every_player          /* Places FORAGE for each player land */
  min_distance_to_players       6    /* Minimum distance of FORAGE generation from land origin */
  max_distance_to_players       10    /* Maximum distance of FORAGE generation from land origin */
  avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped Resource */
  require_path 1                /* Requires a path to the FORAGE */
}
```

Nothing else here troubles me. Try it in the game.

---

### 861

> **They ask:** check this please
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_specific_terrain OUTSIDE_TERRAIN 5
>   }
>
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 256
>     number_of_clumps 128
>     set_scale_by_size
>     set_scale_by_groups
>     spacing_to_specific_terrain PLACEHOLDER_TERRAIN_A 4
>     terrain_mask 1
>   }
>
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 128
>     number_of_clumps 64
>     set_scale_by_size
>     set_scale_by_groups
>     spacing_to_specific_terrain PLACEHOLDER_TERRAIN_A 3
>     terrain_mask 1
>   }
>
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 64
>     number_of_clumps 32
>     set_scale_by_size
>     set_scale_by_groups
>     spacing_to_specific_terrain PLACEHOLDER_TERRAIN_A 2
>     terrain_mask 1
>   }
>
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 64
>     number_of_clumps 32
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
> }
> ```

**Vitruvius:** There is one `}` too many: the block of `create_terrain BASE_TERRAIN` is already closed when it comes.

Mended:

```rms
create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

The rest of the piece is sound. The game has the last word. I take for granted that `BASE_TERRAIN`, `OUTSIDE_TERRAIN` are defined in a part you did not send.

---

### 862

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <PLAYER_SETUP>
> random_placement #define GIGA_PACK3 #define LEAF_LAKES_AP
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain LEAVES
> create_player_lands
> {
>   land_id 5
>       terrain_type GRASS2
>       land_percent 10
>   base_size 14
>   border_fuzziness 15
>       clumping_factor 20
> }
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   top_border 30
>   bottom_border 30
>   right_border 30
>   left_border 30
> }
> if TINY_MAP
> else
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   top_border 35
>   bottom_border 55
>   right_border 5
>   left_border 85
> }
> endif
>
> if TINY_MAP
> else
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   top_border 55
>   bottom_border 35
>   right_border 85
>   left_border 5
> }
> endif
>
> if TINY_MAP
> else
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   number_of_tiles 900
>   top_border 5
>   bottom_border 85
>   right_border 35
>   left_border 55
> }
> endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
      terrain_type GRASS2
      land_percent 10
  base_size 14
  border_fuzziness 15
      clumping_factor 20
}
```

**2.** You give the size of `create_land` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_land
{
  terrain_type WATER
  land_percent 100
  top_border 5
  bottom_border 85
  right_border 35
  left_border 55
}
```

Everything else may stay as it is. Generate the map and see.

---

### 863

> **They ask:** One setting is ignored.
>
> ```rms
> <OBJECTS_GENERATION>
> if DE_AVAILABLE      create_object DLC_DEADTREE
> elseif CLASSIC_STYLE  create_object OAKTREE
> else          create_object PALMTREE
> endif
> {
>   number_of_objects 1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 9
>   set_circular_placement
>   min_distance_group_placement 2
> }
>
> /* Predators */
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   temp_min_distance_group_placement 12
>   min_distance_group_placement 4
>   min_distance_to_players 30
>   max_distance_to_players 40
>   set_circular_placement
>   avoid_forest_zone 4
>   avoid_cliff_zone 6
> }
>
> /* ---Begin additional resources by map size--- */
> /* HD 2013 defaults */
>
> create_object GOLD
> {
>   if TINY_MAP
>     number_of_groups 2
>     number_of_objects 3
>     min_distance_group_placement 9
>   elseif SMALL_MAP
>     number_of_groups 2
>     number_of_objects 3
>     min_distance_group_placement 9
>   elseif MEDIUM_MAP
>     number_of_groups 3
>     number_of_objects 3
>     group_variance 1
>     min_distance_group_placement 9
>   elseif LARGE_MAP
>     number_of_groups 3
>     number_of_objects 3
>     group_variance 1
>     min_distance_group_placement 9
>   elseif HUGE_MAP
>     number_of_groups 4
>     number_of_objects 4
>     group_variance 1
>     min_distance_group_placement 9
>   elseif GIGANTIC_MAP
>     number_of_groups 5
>     number_of_objects 4
>     group_variance 1
>     min_distance_group_placement 9
>   elseif LUDIKRIS_MAP
>     number_of_groups 250
>     number_of_objects 4
>     group_variance 1
>     temp_min_distance_group_placement  44
>   endif
>   group_placement_radius 2
>   set_tight grouping
>   set_gaia_object_only
>   min_distance_to_players 18
>   set_circular_placement
>   avoid_forest_zone 2
>   avoid_cliff_zone 6
> }
> ```

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

Put this in its place:

```rms
create_object GOLD
{
  if TINY_MAP
    number_of_groups 2
    number_of_objects 3
    min_distance_group_placement 9
  elseif SMALL_MAP
    number_of_groups 2
    number_of_objects 3
    min_distance_group_placement 9
  elseif MEDIUM_MAP
    number_of_groups 3
    number_of_objects 3
    group_variance 1
    min_distance_group_placement 9
  elseif LARGE_MAP
    number_of_groups 3
    number_of_objects 3
    group_variance 1
    min_distance_group_placement 9
  elseif HUGE_MAP
    number_of_groups 4
    number_of_objects 4
    group_variance 1
    min_distance_group_placement 9
  elseif GIGANTIC_MAP
    number_of_groups 5
    number_of_objects 4
    group_variance 1
    min_distance_group_placement 9
  elseif LUDIKRIS_MAP
    number_of_groups 250
    number_of_objects 4
    group_variance 1
    temp_min_distance_group_placement  44
  endif
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 18
  set_circular_placement
  avoid_forest_zone 2
  avoid_cliff_zone 6
}
```

I found nothing else wrong in what you sent.

---

### 864

> **They ask:** Check the braces and the spelling for me.
>
> > *[Map of 3,013 characters, whole in the lesson itself.]*

**Vitruvius:** This piece is sound: every one of the 14 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 865

> **They ask:** Is my comment style correct?
>
> ```rms
> <OBJECTS_GENERATION>
> // castle in the center
>
> create_object ELITE_TEUTONIC_KNIGHT
> {
>   number_of_objects 24
>   set_gaia_object_only
>   actor_area_to_place_in 11
>   temp_min_distance_group_placement 1
>   set_gaia_unconvertible
> }
>
> create_object PALADIN
> {
>   number_of_objects 12
>   set_gaia_object_only
>   actor_area_to_place_in 11
>   temp_min_distance_group_placement 1
>   set_gaia_unconvertible
> }
>
> create_object CRUSADER_KNIGHT
> {
>   number_of_objects 16
>   set_gaia_object_only
>   actor_area_to_place_in 11
>   temp_min_distance_group_placement 1
>   set_gaia_unconvertible
> }
>
> /* central camps */
>
> create_object DOCK
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   avoid_actor_area 11
>   actor_area 900
>   actor_area_radius 2
>   temp_min_distance_group_placement 4
> }
>
> create_object BOMBARD_TOWER
> {
>   number_of_objects 999
>   set_gaia_object_only
>   actor_area_to_place_in 900
>   temp_min_distance_group_placement 5
> }
> ```

**Vitruvius:** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

Put this in its place:

```rms
/* castle in the center */
```

Nothing else here troubles me. Try it in the game.

---

### 866

> **They ask:** Something in here is broken.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
> number_of_objects 3
> number_of_groups 1
> group_placement_radius 2
> set_tight_grouping
>   set_loose_grouping
> set_gaia_object_only
> min_distance_to_players 45
> set_scaling_to_map_size
> temp_min_distance_group_placement 30
> min_distance_group_placement 12
> }
>
> create_object WOLF
> {
> number_of_objects 2
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 33
> max_distance_to_players 55
> temp_min_distance_group_placement 12
> }
>
> create_object WOLF
> {
> number_of_groups 1
> number_of_objects 1
> set_loose_grouping
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 10
> min_distance_to_players 40
> }
>
> create_object RELIC
> {
> number_of_objects 5
> min_distance_to_players 25
> min_distance_group_placement 5
> temp_min_distance_group_placement 20
> }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Mended:

```rms
create_object STONE
{
number_of_objects 3
number_of_groups 1
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
min_distance_to_players 45
set_scaling_to_map_size
temp_min_distance_group_placement 30
min_distance_group_placement 12
}
```

The rest is in order.

---

### 867

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN_E
>   {
>     base_terrain WATER_SHALLOW
>     Land_percent 100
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
> }
> set_scale_by_groups
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** Commands are written in small letters only. `Land_percent` is not the same word as `land_percent`, so the game does not know it.

```rms
create_terrain PLACEHOLDER_TERRAIN_E
{
  base_terrain WATER_SHALLOW
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_specific_terrain SHALLOWS 3
}
```

**2.** A `}` has been lost at the end of `create_terrain PLACEHOLDER_TERRAIN_E`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_terrain PLACEHOLDER_TERRAIN_E
{
  base_terrain WATER_SHALLOW
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

**3.** The block of `create_terrain PLACEHOLDER_TERRAIN_E` is closed one line too early, and `set_scale_by_groups` is left outside. A setting counts only between the braces.

```rms
create_terrain PLACEHOLDER_TERRAIN_E
{
  base_terrain WATER_SHALLOW
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

I have read it, not played it: generate it once and look. I take for granted that `PLACEHOLDER_TERRAIN_E` is defined in a part you did not send.

---

### 868

> **They ask:** One ground covers far too much.
>
> > *[Map of 4,565 characters, whole in the lesson itself.]*

**Vitruvius:** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

The piece mended:

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain SHALLOWS_SWAMP
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types (2 * MAPSCALE_SIDE)
  beach_terrain BEACH_TERRAIN
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `SHALLOWS_SWAMP`, `BEACH_TERRAIN` are defined in a part you did not send.

---

### 869

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <TERRAIN_GENERATION>
>   if DEATH_MATCH
>   else
>     create_terrain STRAGGLER_FOREST
>     {
>       base_terrain BASE_TERRAIN
>       number_of_tiles 64
>       number_of_clumps 3
>       clumping_factor rnd(20,40)
>       set_scale_by_groups
>       set_avoid_player_start_areas
>       spacing_to_other_terrain_types 6
>     }
>
>     create_terrain STRAGGLER_FOREST_VARIATION
>     {
>       base_terrain STRAGGLER_FOREST
>       number_of_tiles 32
>       number_of_clumps
>       set_scale_by_groups
>     }
>   endif
>
>   #define INDEPENDENT_FOREST
> ```

**Vitruvius:** Wrong:

```rms
number_of_clumps
```

Right:

```rms
number_of_clumps 32
```

The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 32 is my choice and not my knowledge.

---

### 870

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
>
> ```rms
> <ELEVATION_GENERATION>
>
> <TERRAIN_GENERATION>
> create_terrain GRASS2
> {
>   base_terrain BEACH
>   land_percent 100
>   number_of_clumps 1000
> }
> create_terrain DESERT
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 1000
>   spacing_to_other_terrain_types 5
> }
> create_terrain DIRT
> {
>   base_terrain DESERT
>   land_percent 100
>   number_of_clumps 1000
>   set_scale_by_groups
> if TINY_MAP
>     spacing_to_other_terrain_types 15
> elseif SMALL_MAP
>     spacing_to_other_terrain_types 18
> elseif MEDIUM_MAP
>     spacing_to_other_terrain_types 21
> elseif LARGE_MAP
>     spacing_to_other_terrain_types 24
> elseif HUGE_MAP
>     spacing_to_other_terrain_types 27
> elseif GIGANTIC_MAP
>     spacing_to_other_terrain_types 30
> endif
>
> }
> create_terrain PALM_DESERT
> {
>   base_terrain DESERT
>   land_percent 5
>   number_of_clumps 250
>   set_scale_by_groups
> }
> create_terrain GRASS3
> {
>   base_terrain DIRT
>   land_percent 10
>   number_of_clumps 24
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
> }
> create_terrain PALM_DESERT
> {
>   base_terrain GRASS3
>   land_percent 100
>   number_of_clumps 1000
>   set_scale_by_groups
> }
> create_terrain WATER
> {
>   base_terrain SHALLOW
>   land_percent 100
>   spacing_to_other_terrain_types 1
> }
> create_terrain MED_WATER
> {
>   base_terrain WATER
>   land_percent 100
>   number_of_clumps 1000
>   set_scale_by_groups
> if TINY_MAP
>     spacing_to_other_terrain_types 1
> elseif SMALL_MAP
>     spacing_to_other_terrain_types 2
> elseif MEDIUM_MAP
>     spacing_to_other_terrain_types 3
> elseif LARGE_MAP
>     spacing_to_other_terrain_types 4
> elseif HUGE_MAP
>     spacing_to_other_terrain_types 5
> elseif GIGANTIC_MAP
>     spacing_to_other_terrain_types 6
> endif
>
> }
>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   terrain_to_place_on BEACH
> }
> ```

**Vitruvius:** The heading `<OBJECTS_GENERATION>` is missing before `create_object VILLAGER`. Each command belongs to its section, and without the heading this one stands in the section above.

Put this in its place:

```rms
<OBJECTS_GENERATION>
create_object VILLAGER
{
  set_place_for_every_player
  terrain_to_place_on BEACH
}
```

I have read it, not played it: generate it once and look.

---

### 871

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> // far gold
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_actor_area 1022
>   max_distance_to_players 28
>   min_distance_group_placement 4
>   max_distance_to_other_zones 6
>   avoid_forest_zone 2
> }
>
> /*near stone */
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_place_for_every_player
>   avoid_actor_area 1014
>   max_distance_to_players 18
>   min_distance_group_placement 4
>   max_distance_to_other_zones 6
>   avoid_forest_zone 2
> }
>
> /* far stone */
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_actor_area 1018
>   max_distance_to_players 24
>   min_distance_group_placement 4
>   max_distance_to_other_zones 6
>   avoid_forest_zone 2
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* far gold */
```

**2.** `/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

```rms
/* near stone */
```

**3.** `set_gaia_object_only` is missing. No player can own STONE, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  avoid_actor_area 1014
  max_distance_to_players 18
  min_distance_group_placement 4
  max_distance_to_other_zones 6
  avoid_forest_zone 2
}
```

**4.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object STONE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  avoid_actor_area 1018
  max_distance_to_players 24
  min_distance_group_placement 4
  max_distance_to_other_zones 6
  avoid_forest_zone 2
}
```

Nothing else here troubles me. Try it in the game.

---

### 872

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
>
> ```rms
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain DIRT3
> create_player_lands
> {
>   terrain_type GRASS3
>   land_percent 50
>   top_border 15
>   bottom_border 15
>   right_border 15
>   left_border 15
>   base_size 9
> }
> create_land
> {
>   terrain_type DIRT
>   land_percent 100
>   top_border 40
>   bottom_border 40
>   right_border 40
>   left_border 40
> }
>
> <ELEVATION_GENERATION>
> create_elevation 2
> {
>   base_terrain DIRT3
>   number_of_tiles 625
>   number_of_clumps 24
>   set_scale_by_groups
> }
> create_elevation 1
> {
>   base_terrain GRASS3
>   number_of_tiles 625
>   number_of_clumps 24
>   set_scale_by_groups
> }
>
> create_terrain FOREST
> {
>   base_terrain DIRT3
>   land_percent 12
>   number_of_clumps 8
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
> }
> ```

**Vitruvius:** The heading `<TERRAIN_GENERATION>` is missing before `create_terrain FOREST`. Each command belongs to its section, and without the heading this one stands in the section above.

Here it is as it should be:

```rms
<TERRAIN_GENERATION>
create_terrain FOREST
{
  base_terrain DIRT3
  land_percent 12
  number_of_clumps 8
  set_scale_by_groups
  spacing_to_other_terrain_types 3
}
```

The rest is in order.

---

### 873

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
>      terrain_type DIRT
>      land_percent 100
>      base_size 10
>      border_fuzziness 20
>      clumping_factor 20
>      other_zone_avoidance_distance 0
>   base_elevation 7
> }
>
> create_land
> {
>      terrain_type ROAD_OTHER
>      land_percent 100
>      border_fuzziness 10
>      clumping_factor 15
> bottom_border  10
> top_border  10
> left_border  10
> right_border  10
> base_elevation 0
> }
>
> create_land
> {
>      terrain_type ROAD_OTHER
>      land_percent 100
>      border_fuzziness 10
>      clumping_factor 15
> bottom_border  10
> top_border  10
> left_border  10
> right_border  10
> base_elevation 0
> }
>
> create_land
> {
>      terrain_type ROAD_OTHER
>      land_percent 100
>      border_fuzziness 10
>      clumping_factor 15
> bottom_border  10
> top_border  10
> left_border  10
> right_border  10
> base_elevation 0
> }
>
> create_land
> {
>      terrain_type ROAD_OTHER
>      land_percent 100
>      border_fuzziness 10
>      clumping_factor 15
> bottom_border  10
> top_border  10
> left_border  10
> right_border  10
> base_elevation 0
> }
>
> create_land
> {
>      terrain_type ROAD_OTHER
>      land_percent 100
>      border_fuzziness 10
>      clumping_factor 15
> bottom_border  10
> top_border  10
> left_border  10
> right_border  10
> base_elevation 0
> }
>
> create_land
> {
>      terrain_type ROAD_OTHER
>      land_percent 100
>      border_fuzziness 10
>      clumping_factor 15
> bottom_border  10
> top_border  10
> left_border  10
> right_border  10
> base_elevation 0
> }
>
> create_land
> {
>      terrain_type ROAD_OTHER
>      land_percent 100
>      border_fuzziness 10
>      clumping_factor 15
> bottom_border  10
> top_border  10
> left_border  10
> right_border  10
> base_elevation 0
> }
>
> create_land
> {
>      terrain_type ROAD_OTHER
>      land_percent 100
>      border_fuzziness 10
>      clumping_factor 15
> bottom_border  10
> top_border  10
> left_border  10
> right_border  10
> base_elevation 0
> }
> ```

**Vitruvius:** This piece is sound: every one of the 9 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `ROAD_OTHER` is defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 874

> **They ask:** My KING never appears, and the block looks right to me.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object RELIC
> {
>    number_of_objects            999
>    min_distance_to_players     25
>    set_circular_placement
>    temp_min_distance_group_placement 52
> }
>
> if REGICIDE
>   create_object KING
>   {
>     set_place_for_every_player
>     min_distance_to_players       3
>     max_distance_to_players       1
>     set_circular_placement
>   }
> endif
>
> create_object GOATEE
> {
>    number_of_objects 4
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    1
>    max_distance_to_players    3
>    set_circular_placement
> }
>
> create_object OSTRICH
> {
>   number_of_groups 180
>   number_of_objects 3
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 26
>   terrain_to_place_on SAVANNAH
> }
>
> create_object GOATEE
> {
>   number_of_groups 180
>   number_of_objects 2
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   terrain_to_place_on SAVANNAH
>   temp_min_distance_group_placement 26
> }
>
> create_object ELEPHANT
> {
>   number_of_groups 180
>   number_of_objects 1
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   terrain_to_place_on SAVANNAH
>   temp_min_distance_group_placement 26
> }
> ```

**Vitruvius:** `KING` must lie at least 3 tiles from the players and at most 1. No tile does both, so none is placed. The two numbers have changed places.

The piece mended:

```rms
create_object KING
{
  set_place_for_every_player
  min_distance_to_players       1
  max_distance_to_players       3
  set_circular_placement
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `GOATEE`, `OSTRICH`, `SAVANNAH`, `ELEPHANT` are defined in a part you did not send.

---

### 875

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain WOODIES
> {
>   base_terrain LAYER_E
>   land_percent 100
>   number_of_clumps 100
>   height_limits 7 7
>   spacing_to_other_terrain_types 4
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
>   Spacing_To_Other_Terrain_Types 1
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

**Vitruvius:** Wrong:

```rms
Spacing_To_Other_Terrain_Types 1
```

Right:

```rms
spacing_to_other_terrain_types 1
```

`Spacing_To_Other_Terrain_Types` has capitals, and this language tells large letters from small ones. Commands are written small: `spacing_to_other_terrain_types`.

---

### 876

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_DIRT4
> {
>   base_terrain                   LEAVES
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_DIRT4
> {
>   base_terrain                   LEAVES
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_WATER5
> {
>   base_terrain                   WATER
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_tiles 900
>   number_of_clumps               100
> }
>
> create_terrain DLC_WATER5
> {
>   base_terrain                   WATER
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLCWATER5
> {
>   base_terrain                   WATER
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DLC_WATER5
> {
>   base_terrain                   WATER
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain PALM_DESERT
> {
>   number_of_objects 5
>   base_terrain                   DIRT3
>   spacing_to_other_terrain_types 3
>   land_percent                   4
>   number_of_clumps               12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain DLC_WATER5` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain DLC_WATER5
{
  base_terrain                   WATER
  spacing_to_other_terrain_types 0
  land_percent                   100
  number_of_clumps               100
}
```

**2.** `DLCWATER5` is a slip for `DLC_WATER5`. Names must be right to the last letter, and the game gives no warning.

```rms
create_terrain DLC_WATER5
{
  base_terrain                   WATER
  land_percent                   100
  number_of_clumps               1000
}
```

**3.** In `create_terrain PALM_DESERT` stands `number_of_objects 5`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain PALM_DESERT
{
  base_terrain                   DIRT3
  spacing_to_other_terrain_types 3
  land_percent                   4
  number_of_clumps               12
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

The rest is in order.

---

### 877

> **They ask:** I get the wrong case on some settings.
>
> > *[Map of 3,592 characters, whole in the lesson itself.]*

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Here it is as it should be:

```rms
elseif 8_PLAYER_GAME
```

I found nothing else wrong in what you sent. I take for granted that `SPAWN_TERRAIN`, `SPAWN_TILES` are defined in a part you did not send.

---

### 878

> **They ask:** Part of my map is only there sometimes.
>
> ```rms
> <LAND_GENERATION>
>   base_terrain SLOPE_TERRAIN
>   enable_waves 0
>
>   create_land
>   {
>     terrain_type ISLAND_TERRAIN
>
>     if TINY_MAP
>       number_of_tiles 256
>       base_size 4
>     elseif SMALL_MAP
>       number_of_tiles 256
>       base_size 5
>     elseif MEDIUM_MAP
>       number_of_tiles 280
>       base_size 6
>     elseif LARGE_MAP
>       number_of_tiles 312
>       base_size 7
>     elseif HUGE_MAP
>       number_of_tiles 412
>       base_size 8
>     elseif GIGANTIC_MAP
>       number_of_tiles 422
>       base_size 8
>     elseif LUDIKRIS_MAP
>       number_of_tiles 1620
>       base_size 16
>     endif
>
>     top_border 30
>     right_border 30
>     left_border 30
>     bottom_border 30
>     land_position 50 50
>     land_id 420
>     zone 10
>     other_zone_avoidance_distance 8
>   }
>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 256
>
>     if LUDIKRIS_MAP
>       base_size 8
>     else
>       base_size 4
>     endif
>
>     clumping_factor 15
>     other_zone_avoidance_distance 14
>     base_elevation 1
>     land_id 500
>   }
>
>   create_player_lands
>   {
>     terrain_type PLACEHOLDER_TERRAIN
>     land_percent 54
>
>     if LUDIKRIS_MAP
>       base_size 20
>     else
>       base_size 14
>
>     clumping_factor 15
>     other_zone_avoidance_distance 14
>     base_elevation 1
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

**Vitruvius:** The `endif` that belongs to `if LUDIKRIS_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

Mended:

```rms
create_player_lands
{
  terrain_type PLACEHOLDER_TERRAIN
  land_percent 54

  if LUDIKRIS_MAP
    base_size 20
  else
    base_size 14
  endif

  clumping_factor 15
  other_zone_avoidance_distance 14
  base_elevation 1

  if TINY_MAP
    circle_radius 34 0
  elseif SMALL_MAP
    circle_radius 34 0
  elseif MEDIUM_MAP
    circle_radius 35 0
  elseif LARGE_MAP
    circle_radius 37 0
  elseif HUGE_MAP
    circle_radius 38 0
  elseif GIGANTIC_MAP
    circle_radius 39 0
  elseif LUDIKRIS_MAP
    circle_radius 40 0
  endif
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `SLOPE_TERRAIN`, `ISLAND_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 879

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SNAPPER
> {
>   number_of_objects 100
>   set_gaia_object_only
>   temp_min_distance_group_placement 5
>   set_scaling_to_map_size
>   max_distance_to_other_zones 4
> }
> create_object MARLIN1
> {
>   number_of_clumps 6
>   number_of_objects 100
>   set_gaia_object_only
>   temp_min_distance_group_placement 5
>   set_scaling_to_map_size
>   terrain_to_place_on BEACH
> }
> create_object RELIC
> {
>   number_of_objects 5
>   min_distance_to_players 25
>   set_gaia_object_only
>   temp_min_distance_group_placement 25
> }
> if DEATH_MATCH
> else
> create_object TURKEY
> {
>   number_of_objects 2
>   number_of_groups 100
>   set_gaia_object_only
>   set_loose grouping
>   temp_min_distance_group_placement 10
>   terrain_to_place_on GRASS
> }
> create_object BOAR /*outer */
> {
>   number_of_objects 3
>   number_of_groups 2
>   set_scaling_to_map_size
>   set_loose_grouping
>   set_gaia_object_only
>   min_distance_group_placement 15
>   temp_min_distance_group_placement 30
>   max_distance_to_other_zones 7
>   terrain_to_place_on DIRT
> }
> create_object DEER /* outer */
> {
>   number_of_objects 5
>   number_of_groups 4
>   set_scaling_to_map_size
>   set_loose_grouping
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 15
>   temp_min_distance_group_placement 30
>   max_distance_to_other_zones 7
>   terrain_to_place_on DIRT
> }
> endif
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `number_of_clumps 6` has no meaning inside `create_object`. It belongs in `create_terrain` or `create_elevation`. Here the game passes over it, so I took it out.

```rms
create_object MARLIN1
{
  number_of_objects 100
  set_gaia_object_only
  temp_min_distance_group_placement 5
  set_scaling_to_map_size
  terrain_to_place_on BEACH
}
```

**2.** `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object TURKEY
{
  number_of_objects 2
  number_of_groups 100
  set_gaia_object_only
  set_loose_grouping
  temp_min_distance_group_placement 10
  terrain_to_place_on GRASS
}
```

**3.** Between `/*` and the first word a space is missing. Without it this is no remark to the game.

```rms
/* outer */
```

**4.** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

```rms
create_object DEER /* outer */
{
  number_of_objects 5
  number_of_groups 4
  set_scaling_to_map_size
  set_loose_grouping
  set_gaia_object_only
  min_distance_group_placement 15
  temp_min_distance_group_placement 30
  max_distance_to_other_zones 7
  terrain_to_place_on DIRT
}
```

Nothing else here troubles me. Try it in the game.

---

### 880

> **They ask:** Since I changed the lots, other things come and go too.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object WOLF {
>   number_of_groups 8
>   set_loose_grouping
>   start_random
>     percent_chance 75  number_of_objects 1
>     percent_chance 25  number_of_objects 2
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 10
>   min_distance_to_players 40
>   set_circular_placement
> }
>
> create_object DLC_DEADTREE {
>   number_of_groups 40
>   number_of_objects 7
>   group_variance 2
>   set_loose_grouping
>   min_distance_group_placement 2
>   set_gaia_object_only
>   min_distance_to_players 12
>   set_circular_placement
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
> }
>
> create_object DLC_DEADTREE {
>   number_of_groups 40
>   number_of_objects 7
>   group_variance 2
>   set_loose_grouping
>   min_distance_group_placement 2
>   set_gaia_object_only
>   min_distance_to_players 12
>   set_circular_placement
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
> }
>
> create_object TREE_G {
>   number_of_groups 40
>   number_of_objects 7
>   group_variance 2
>   set_loose_grouping
>   min_distance_group_placement 2
>   set_gaia_object_only
>   min_distance_to_players 12
>   set_circular_placement
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

So it should stand:

```rms
create_object WOLF {
  number_of_groups 8
  set_loose_grouping
  start_random
    percent_chance 75  number_of_objects 1
    percent_chance 25  number_of_objects 2
  end_random
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 2
  temp_min_distance_group_placement 10
  min_distance_to_players 40
  set_circular_placement
}
```

Everything else may stay as it is. Generate the map and see.

---

### 881

> **They ask:** Did I define this rightly?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS2
> {
>   base_terrain                   ROAD
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain GRASS2
> {
>   base_terrain                   ROAD
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 1
>   land_percent                   3
>   number_of_clumps               7
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   GRASS2
>   land_percent                   6
>   number_of_clumps               19
>   terrain_mask 1
> }
>
> #const 50 ACCACIA_FOREST
> ```

**Vitruvius:** Name and number have changed places. First comes the name: `#const ACCACIA_FOREST 50`.

So it should stand:

```rms
#const ACCACIA_FOREST 50
```

The rest is in order.

---

### 882

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> if BATTLE_ROYALE
> elseif INFINITE_RESOURCES
> else
>
> /* DISTANT GOLD AND STONE
>
> create_object GOLD
> {
>   number_of_groups 500
>   number_of_objects 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 34
> min_distance_to_players    26
> if SNOW_ON
> terrain_to_place_on SNOW
> elseif SNOW_OFF
> terrain_to_place_on DLC_DRYGRASS
> endif
> avoid_forest_zone 3
>
> create_object STONE
> {
>   number_of_groups 500
>   number_of_objects 3
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 34
>   max_distance_to_other_zones 2
> min_distance_to_players    28
> if SNOW_ON
> terrain_to_place_on SNOW
> elseif SNOW_OFF
> terrain_to_place_on DLC_DRYGRASS
> endif
> avoid_forest_zone 3
> }
>
> endif
>
> create_object HAWK
> {
>    number_of_objects         4
>    set_scaling_to_map_size
> }
>
> create_object DLC_SNOWLEOPARD
> {
>      number_of_groups 999
>      set_loose_grouping
>         number_of_objects 1
>      set_gaia_object_only
>      temp_min_distance_group_placement 10
> if BATTLE_ROYALE
>      min_distance_to_players 38
> else
>      min_distance_to_players 28
> endif
> if SNOW_ON
> terrain_to_place_on DIRT3
> else if SNOW_OFF
> terrain_to_place_on LEAVES
> endif
> }
>
> create_object WOLF
> {
>      number_of_groups 999
>      set_loose grouping
>         number_of_objects 1
>      set_gaia_object_only
>      temp_min_distance_group_placement 10
> if BATTLE_ROYALE
>      min_distance_to_players 38
> else
>      min_distance_to_players 28
> endif
> if SNOW_ON
> terrain_to_place_on DIRT3
> elseif SNOW_OFF
> terrain_to_place_on LEAVES
> endif
> }
>
> /*
>
> create_object MOUNTAIN_2
> {
>   number_of_objects          1
>   number_of_groups 999
>   set_loose_grouping
>   set_gaia_object_only
> if SNOW_ON
> terrain_to_place_on DIRT3
> elseif SNOW_OFF
> terrain_to_place_on LEAVES
> endif
> temp_min_distance_group_placement 40
> }
>
> create_object MOUNTAIN_2
> {
>   number_of_objects          1
>   number_of_groups 999
>   set_loose_grouping
>   set_gaia_object_only
> if SNOW_ON
> terrain_to_place_on DIRT3
> elseif SNOW_OFF
> terrain_to_place_on LEAVES
> endif
> temp_min_distance_group_placement 24
> }
>
> create_object MOUNTAIN_2
> {
>   number_of_objects          1
>   number_of_groups 999
>   set_loose_grouping
>   set_gaia_object_only
> if SNOW_ON
> terrain_to_place_on DIRT3
> elseif SNOW_OFF
> terrain_to_place_on LEAVES
> endif
> min_distance_group_placement 12
> }
>
> */
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* DISTANT GOLD AND STONE */
```

**2.** A `}` has been lost at the end of `create_object GOLD`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_object GOLD
{
  number_of_groups 500
  number_of_objects 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 34
min_distance_to_players    26
if SNOW_ON
terrain_to_place_on SNOW
elseif SNOW_OFF
terrain_to_place_on DLC_DRYGRASS
endif
avoid_forest_zone 3
}
```

**3.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_object DLC_SNOWLEOPARD
{
     number_of_groups 999
     set_loose_grouping
        number_of_objects 1
     set_gaia_object_only
     temp_min_distance_group_placement 10
if BATTLE_ROYALE
     min_distance_to_players 38
else
     min_distance_to_players 28
endif
if SNOW_ON
terrain_to_place_on DIRT3
elseif SNOW_OFF
terrain_to_place_on LEAVES
endif
}
```

**4.** `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object WOLF
{
     number_of_groups 999
     set_loose_grouping
        number_of_objects 1
     set_gaia_object_only
     temp_min_distance_group_placement 10
if BATTLE_ROYALE
     min_distance_to_players 38
else
     min_distance_to_players 28
endif
if SNOW_ON
terrain_to_place_on DIRT3
elseif SNOW_OFF
terrain_to_place_on LEAVES
endif
}
```

The rest is in order.

---

### 883

> **They ask:** The random part of my map is not random.
>
> ```rms
> <ELEVATION_GENERATION>
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     number_of_tiles (2048 * MAPSCALE_AREA)
>     number_of_clumps (24 * MAPSCALE_AREA)
>   }
>
> <CLIFF_GENERATION>
>   #include_drs includes/cliffs.inc
>   cliff_type CLIFF_TYPE
>
> <TERRAIN_GENERATION>
>   start random
>     percent_chance 33 color_correction CC_BRUMOUS
>     percent_chance 34 color_correction CC_EVENING
>     percent_chance 33 color_correction CC_MISTY
>   end_random
>
>   create_terrain SHALLOWS_SWAMP
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 4
>     clumping_factor 20
>     set_scale_by_groups
>     set_avoid_player_start_areas 34
>     set_flat_terrain_only
>     height_limits 0 0
>     spacing_to_other_terrain_types 4
>   }
> ```

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

The piece mended:

```rms
start_random
  percent_chance 33 color_correction CC_BRUMOUS
  percent_chance 34 color_correction CC_EVENING
  percent_chance 33 color_correction CC_MISTY
end_random
```

The rest is in order. I take for granted that `BASE_TERRAIN`, `SHALLOWS_SWAMP` are defined in a part you did not send.

---

### 884

> **They ask:** Check the braces and the spelling for me.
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

**Vitruvius:** This piece is sound: every one of the 4 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `ONGRID_PLACEHOLDER` is defined in a part you did not send. Whether it plays well is another question, and that one the game must answer.

---

### 885

> **They ask:** One ground covers far too much.
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>  terrain_type GRASS3
>  land_percent 100
>  border_fuzziness 15
>  clumping_factor 15
>  bottom_border 39
>  top_border 39
>  left_border 39
>  right_border 39
> }
> /* ****************************************************** */
> <TERRAIN_GENERATION>
> create_terrain DIRT3
> {
>   base_terrain                 GRASS
>   land_percent                 100
>   spacing_to_other_terrain_types 0
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain PINE_FOREST
> {
>   base_terrain DIRT3
>   land_percent 1000
>   number_of_clumps 1000
>   clumping_factor 25
>   spacing_to_other_terrain_types 1
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain DIRT
> {
>   base_terrain                 GRASS3
>   land_percent                 100
>   spacing_to_other_terrain_types 8
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> create_terrain PINE_FOREST
> {
>   base_terrain                 DIRT
>   land_percent                 100
>   spacing_to_other_terrain_types 1
>   set_avoid_player_start_areas
>   set_scale_by_groups
> } #define STANDARD_RESOURCES #define TEAM_RANDOM
>
> /* ****************************************************** */
>
> <OBJECTS_GENERATION> #define TCMODE
> ```

**Vitruvius:** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

Here it is as it should be:

```rms
create_terrain PINE_FOREST
{
  base_terrain DIRT3
  land_percent 100
  number_of_clumps 1000
  clumping_factor 25
  spacing_to_other_terrain_types 1
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

The rest of the piece is sound. The game has the last word.

---

### 886

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DEEP_WATER {
>   base_terrain SHALLOW
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 5
> }
>
> create_terrain GRASS {
>   base_terrain SHALLOW
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 1
> }
>
> create_terrain SHALLOW {
>   base_terrain DEEP_WATER
>   land_percent 99
>   number_of_clumps 999
> }
>
> create_terrain WATER {
>   base_terrain SHALLOW
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 4
> }
>
> create_terrain BAMBOO {
>   base_terrain GRASS
>   land_percent 8
>   number_of_clumps 20
>   set_scale_by_groups
>   clumping_factor 100
>   height_limits 0 0
>   set_avoid_player_start_areas
> }
>
> create_terrain GRASS3 {
>   base_terrain GRASS
>   land_percent 99
>   number_of_clumps 999
>   height_limits 1 7
> }
>
> create_terrain BAMBOO {
>   base_terrain GRASS3
>   land_percent 1
>   number_of_clumps 3
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain GRASS2 {
>   base_terrain GRASS
>   land_percent 99
>   number_of_clumps 999
>   spacing_to_other_terrain_types 2
> }
>
> create_object SNAPPER {
>   number_of_objects 1
>   number_of_groups 999
>   group_placement_radius 1
>   temp_min_distance_group_placement 9
>   min_distance_group_placement 3
>   set_gaia_object_only
>   terrain_to_place_on WATER
> }
> ```

**Vitruvius:** `create_object SNAPPER` has no business in the section before it. Its own heading, `<OBJECTS_GENERATION>`, has been lost.

The piece mended:

```rms
<OBJECTS_GENERATION>
create_object SNAPPER {
  number_of_objects 1
  number_of_groups 999
  group_placement_radius 1
  temp_min_distance_group_placement 9
  min_distance_group_placement 3
  set_gaia_object_only
  terrain_to_place_on WATER
}
```

I found nothing else wrong in what you sent.

---

### 887

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS2
>
> create_land
> {
>   terrain_type       FORST
>   land_percent                      100
>   base_size      20
>
>   right_border      30
>   top_border      30
>   left_border      30
>   bottom_border      30
>
>   clumping_factor      15
>   border_fuzziness      20
>   other_zone_avoidance_distance   0
> zone 1
> }
>
>   create_land
> {
>   terrain_type       FOREST
>   land_percent                      100
>   base_size      1
>
>   right_border      30
>   top_border      30
>   left_border      30
>   bottom_border      30
>
>   clumping_factor      15
>   border_fuzziness      20
>   other_zone_avoidance_distance   0
> }
> zone 1
>
> /*  ~~~~~~~~~~~~~~~~~~~~~~~  */
> /*             ~ Player Lands ~    */
> /*  ~~~~~~~~~~~~~~~~~~~~~~~  */
>
> create_player_lands
> {
>   terrain_type      FOREST
> if TINY_MAP
>   land_percent                      5
>   base_size      41
>   right_border      2
>   top_border      2
>   left_border      2
>   bottom_border      2
>   other_zone_avoidance_distance   30
> elseif SMALL_MAP
>   land_percent                      5
>   base_size      40
>   right_border      2
>   top_border      2
>   left_border      2
>   bottom_border      2
>   other_zone_avoidance_distance   27
> elseif MEDIUM_MAP
>   land_percent                      5
>   base_size      42
>   right_border      3
>   top_border      3
>   left_border      3
>   bottom_border      3
>   other_zone_avoidance_distance   27
> elseif LARGE_MAP
>   land_percent                      5
>   base_size      42
>   right_border      3
>   top_border      3
>   left_border      3
>   bottom_border      3
>   other_zone_avoidance_distance   27
> elseif HUGE_MAP
>   land_percent                      5
>   base_size      42
>   right_border      3
>   top_border      3
>   left_border      3
>   bottom_border      3
>   other_zone_avoidance_distance   25
> else
>   land_percent                      5
>   base_size      42
>   right_border      3
>   top_border      3
>   left_border      3
>   bottom_border      3
>   other_zone_avoidance_distance   25
> endif
>
>   clumping_factor      15
>   border_fuzziness      20
> }
> }
>
> /*  ~~~~~~~~~~~~~~~~~~~~~~~  */
>      <TERRAIN_GENERATION>
> /*  ~~~~~~~~~~~~~~~~~~~~~~~
>
> create_terrain DIRT3
> {
>   base_terrain      FOREST
>   spacing_to_other_terrain_types  37
>   land_percent      100
>   number_of_clumps      1
>   clumping_factor      25
> }
>
> create_terrain DIRT3
> {
>   base_terrain      FOREST
>   spacing_to_other_terrain_types  37
>   land_percent      100
>   number_of_clumps      99
>   clumping_factor      15
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `FORST` is a slip for `FOREST`. Names must be right to the last letter, and the game gives no warning.

```rms
create_land
{
  terrain_type       FOREST
  land_percent                      100
  base_size      20

  right_border      30
  top_border      30
  left_border      30
  bottom_border      30

  clumping_factor      15
  border_fuzziness      20
  other_zone_avoidance_distance   0
zone 1
}
```

**2.** `zone 1` stands below the `}` of `create_land`, outside every block, and there it means nothing. It belongs inside.

```rms
create_land
{
  terrain_type       FOREST
  land_percent                      100
  base_size      1

  right_border      30
  top_border      30
  left_border      30
  bottom_border      30

  clumping_factor      15
  border_fuzziness      20
  other_zone_avoidance_distance   0
zone 1
}
```

**3.** After `create_player_lands` stands a second `}` that closes nothing. Take it out.

```rms
create_player_lands
{
  terrain_type      FOREST
if TINY_MAP
  land_percent                      5
  base_size      41
  right_border      2
  top_border      2
  left_border      2
  bottom_border      2
  other_zone_avoidance_distance   30
elseif SMALL_MAP
  land_percent                      5
  base_size      40
  right_border      2
  top_border      2
  left_border      2
  bottom_border      2
  other_zone_avoidance_distance   27
elseif MEDIUM_MAP
  land_percent                      5
  base_size      42
  right_border      3
  top_border      3
  left_border      3
  bottom_border      3
  other_zone_avoidance_distance   27
elseif LARGE_MAP
  land_percent                      5
  base_size      42
  right_border      3
  top_border      3
  left_border      3
  bottom_border      3
  other_zone_avoidance_distance   27
elseif HUGE_MAP
  land_percent                      5
  base_size      42
  right_border      3
  top_border      3
  left_border      3
  bottom_border      3
  other_zone_avoidance_distance   25
else
  land_percent                      5
  base_size      42
  right_border      3
  top_border      3
  left_border      3
  bottom_border      3
  other_zone_avoidance_distance   25
endif

  clumping_factor      15
  border_fuzziness      20
}
```

**4.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/*  ~~~~~~~~~~~~~~~~~~~~~~~  */
```

The rest is in order.

---

[Next page](wounds_v1_31.md)
