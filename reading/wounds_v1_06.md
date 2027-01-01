# Bug and cure: real maps, broken and mended, page 6 of 34

### 158

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> ```rms
> <CLIFF_GENERATION>
> min_distance_cliffs 0
> min_terrain_distance 0
> cliff_type CT_DESERT
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> /* Covers the ice lands with desert terrain. */
> create_terrain DESERT {
>   base_terrain ICE
>   land_percent 100
>   number_of_tiles 200
>   number_of_clumps 99999
> }
>
> if ECL_STYLE
> /* Extra Forests */
> create_terrain LEAVES {
>   base_terrain DESERT
>   number_of_tiles 200
>   number_of_clumps 2
>   spacing_to_other_terrain_types 10
>   clumping_factor 25
>   set_avoid_player_start_areas 15
> }
>
> create_terrain PALM_DESERT {
>   base_terrain LEAVES
>   land_percent 100
>   number_of_clumps 99999
>   spacing_to_other_terrain_types 0
> }
>
> create_terrain LEAVES {
>   base_terrain DESERT
>   number_of_tiles 200
>   number_of_clumps 2
>   set_scale_by_groups
>   spacing_to_other_terrain_types 10
>   clumping_factor 25
>   set_avoid_player_start_areas 15
> }
>
> create_terrain PALM_DESERT {
>   base_terrain LEAVES
>   land_percent 100
>   number_of_clumps 99999
>   spacing_to_other_terrain_types 0
> }
>
> create_terrain LEAVES {
>   base_terrain DESERT
>   number_of_tiles 200
>   number_of_clumps 2
>   set_scale_by_groups
>   spacing_to_other_terrain_types 10
>   clumping_factor 25
>   set_avoid_player_start_areas 15
> }
>
> create_terrain PALM_DESERT {
>   base_terrain LEAVES
>   land_percent 100
>   number_of_clumps 99999
>   spacing_to_other_terrain_types 0
> }
>
> create_terrain PALM_DESERT {
>   base_terrain LEAVES
>   land_percent 100
>   number_of_clumps 99999
>   spacing_to_other_terrain_types 0
> }
>
> /* Adds wood on player lands. */
> create_terrain PALM_DESERT {
>   base_terrain DESERT
>   land_percent 2
>   number_of_clumps 4
>   clumping_factor 25
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas 15
> }
>
> /* end extra forests */
> endif
> ```

**Vitruvius:** You give the size of `create_terrain DESERT` twice, once in percent and once in tiles. Only one of them may stand there.

So it should stand:

```rms
create_terrain DESERT {
  base_terrain ICE
  land_percent 100
  number_of_clumps 99999
}
```

Nothing else here troubles me. Try it in the game.

---

### 159

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain DLC_DRYGRASS
> {
>   base_terrain CRATER_LAYER_C
>   land_percent 6
>   number_of_clumps
>   terrain_mask 1
> }
>
>   create_terrain DLC_DRYGRASS
> {
>   base_terrain LAYER_A
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 3
> }
>
>   create_terrain DLC_DRYGRASS
> {
>   base_terrain LAYER_A
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 3
> }
>
>   create_terrain DLC_DRYGRASS
> {
>   base_terrain LAYER_A
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 3
> }
>
>   create_terrain DLC_DRYGRASS
> {
>   base_terrain LAYER_A
>   land_percent 100
>   number_of_clumps 100
>   height_limits 0 3
> }
>
>   create_terrain DLC_ROCK
> {
>   base_terrain DLC_DRYGRASS
>   land_percent 100
>   number_of_clumps 100
>   height_limits 1 1
> }
> terrain_mask 1
>
>   create_terrain DLC_ROCK
> {
>   base_terrain SNOW
>   land_percent 600
>   number_of_clumps 27
>   height_limits 6 6
>   terrain_mask 1
> }
>
>   create_terrain CRATER_LAYER_D
> {
>   base_terrain CRATER_LAYER_C
>   land_percent 10
>   number_of_clumps 100
>   terrain_mask 1
>   spacing_to_other_terrain_types 3
> }
>
>   create_terrain CRATER_LAYER_D
> {
>   base_terrain CRATER_LAYER_C
>   land_percent 1
>   number_of_clumps 20
>   terrain_mask 1
> }
>
>   create_terrain CRATER_LAYER_D
> {
>   base_terrain DIRT2
>   land_percent 1
>   Number_of_clumps 20
>   terrain_mask 1
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 20 is my choice and not my knowledge.

```rms
create_terrain DLC_DRYGRASS
{
  base_terrain CRATER_LAYER_C
  land_percent 6
  number_of_clumps 20
  terrain_mask 1
}
```

**2.** The block of `create_terrain DLC_ROCK` is closed one line too early, and `terrain_mask 1` is left outside. A setting counts only between the braces.

```rms
create_terrain DLC_ROCK
{
  base_terrain DLC_DRYGRASS
  land_percent 100
  number_of_clumps 100
  height_limits 1 1
  terrain_mask 1
}
```

**3.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 6. If you meant another share, write that.

```rms
create_terrain DLC_ROCK
{
  base_terrain SNOW
  land_percent 6
  number_of_clumps 27
  height_limits 6 6
  terrain_mask 1
}
```

**4.** Commands are written in small letters only. `Number_of_clumps` is not the same word as `number_of_clumps`, so the game does not know it.

```rms
create_terrain CRATER_LAYER_D
{
  base_terrain DIRT2
  land_percent 1
  number_of_clumps 20
  terrain_mask 1
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `CRATER_LAYER_C`, `CRATER_LAYER_D` are defined in a part you did not send.

---

### 160

> **They ask:** My random part has swallowed what comes after it.
>
> ```rms
> <OBJECTS_GENERATION>
> /* NEAR FORAGE */
>
> create_object FORAGE
> {
> if APPLESHUGE
>   number_of_objects 10
>   number_of_groups 1
> elseif APPLESBIG
>   number_of_objects 6
>   number_of_groups 1
> elseif APPLESCOOL
>   number_of_objects 8
>   number_of_groups 1
> elseif APPLESNORMAL
>   number_of_objects 7
>   number_of_groups 1
> elseif APPLESBAD
>   number_of_objects 4
>   number_of_groups 1
> elseif APPLESTERRIBLE
>   number_of_objects 2
>   number_of_groups 1
> elseif APPLESROTTEN
>   number_of_objects 0
>   number_of_groups 0
> endif
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 18
>   min_distance_group_placement 6
>   max_distance_to_other_zones  7
> }
>
> /* ****************************************************** */
>
> /*         GOLD                   */
>
> /* ****************************************************** */
>
> if DEATH_MATCH
> start_random
>   percent_chance 100 #define GOLDLIKESHIT
> end_random
> else
> start_random
>   percent_chance 0 #define GOLDLIKESHIT
>   percent_chance 0 #define GOLDLIKECRAP
>   percent_chance 0 #define GOLDALOT
>   percent_chance 5 #define GOLDENOUGH
>   percent_chance 25 #define GOLDGOOD
>   percent_chance 25 #define GOLDNOTSOGOOD
>   percent_chance 25 #define GOLDTOOLITTLE
>   percent_chance 15 #define GOLDALMOSTGONE
>   percent_chance 5 #define RANOUTOFGOLDDAMMIT
> endif
>
> /* NEAR GOLD */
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
>   min_distance_to_players    12
>   max_distance_to_players    16
>   min_distance_group_placement  7
>   if LARGE_MAP
>   elseif HUGE_MAP
>   max_distance_to_other_zones  4
>   else
>   max_distance_to_other_zones  7
>   endif
> }
> ```

**Vitruvius:** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

The piece mended:

```rms
start_random
  percent_chance 0 #define GOLDLIKESHIT
  percent_chance 0 #define GOLDLIKECRAP
  percent_chance 0 #define GOLDALOT
  percent_chance 5 #define GOLDENOUGH
  percent_chance 25 #define GOLDGOOD
  percent_chance 25 #define GOLDNOTSOGOOD
  percent_chance 25 #define GOLDTOOLITTLE
  percent_chance 15 #define GOLDALMOSTGONE
  percent_chance 5 #define RANOUTOFGOLDDAMMIT
end_random
```

The rest of the piece is sound. The game has the last word.

---

### 161

> **They ask:** Debug this piece of a random map script.
>
> > *[Map of 3,302 characters, whole in the lesson itself.]*

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

The piece mended:

```rms
start_random
percent_chance 50 #define ROTATE_LEFT
percent_chance 50 #define ROTATE_RIGHT
end_random
```

Nothing else here troubles me. Try it in the game. I take for granted that `DLC_BOGLAND` is defined in a part you did not send.

---

### 162

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> > *[Map of 4,634 characters, whole in the lesson itself.]*

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

```rms
start_random
  percent_chance 25 #define WATER_GENERATION_A
  percent_chance 25 #define WATER_GENERATION_B
  percent_chance 25 #define WATER_GENERATION_C
  percent_chance 25 #define WATER_GENERATION_D
end_random
```

**2.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain COASTAL_TERRAIN` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain COASTAL_TERRAIN
{
  base_terrain BASE_TERRAIN
  land_percent 100
  number_of_clumps 512
  beach_terrain BEACH_TERRAIN
}
```

**3.** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

```rms
#const PLAYER_FOREST_CLUMPS 6
```

The rest is in order. I take for granted that `BASE_TERRAIN`, `COASTAL_TERRAIN`, `BEACH_TERRAIN` are defined in a part you did not send.

---

### 163

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <OBJECTS_GENERATION>
> /* STARTING SHEEP */
>
> create_object SHEEP
> {
>    number_of_objects 4
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    6
>    max_distance_to_players    10
> }
> create_object SHEEP
> {
>    number_of_objects 2
>    number_of_groups  2
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    12
>    max_distance_to_players    14
> }
>
> /* *****RESOURCES BY MAP***** */
>
> create_object FORAGE
> {
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       120
>   max_distance_to_players       40
>   min_distance_group_placement  9
> }
>
> create_object FORAGE
> {
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   max_distance_to_players       120
>   min_distance_group_placement  9
> }
>
> if LARGE_MAP
> create_object FORAGE
> {
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   max_distance_to_players       120
>   min_distance_group_placement  9
> }
> endif
>
> if LARGE_MAP
> create_object FORAGE
> {
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   max_distance_to_players       120
>   min_distance_group_placement  9
> }
> endif
>
> if HUGE_MAP
> create_object FORAGE
> {
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   max_distance_to_players       120
>   min_distance_group_placement  9
> }
> endif
>
> if HUGE_MAP
> create_object FORAGE
> {
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   max_distance_to_players       120
>   min_distance_group_placement  9
> }
> endif
>
> if GIGANTIC_MAP
> create_object FORAGE
> {
>   number_of_groups           2
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   max_distance_to_players       120
>   min_distance_group_placement  9
> }
> endif
> ```

**Vitruvius:** In `create_object FORAGE` the least distance, 120, is greater than the greatest, 40. The game finds no such place and lays nothing, without a word.

So it should stand:

```rms
create_object FORAGE
{
  number_of_objects          5
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  max_distance_to_players       120
  min_distance_group_placement  9
}
```

The rest of the piece is sound. The game has the last word.

---

### 164

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> <PLAYER_SETUP>
> random_placement #define GIGA_PACK10 #define SILENT
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
>   base_terrain GRASS2
> start_random
> percent_chance 50 #define THISWAY
> percent_chance 50 #define THATWAY
> end_random
>
> if THISWAY
> create_land
> {
>   terrain_type WATER
>   land_percent 85
>   left_border 10
>   right_border 10
>   top_border 55
>   bottom_border 10
>   border_fuzziness 40
>   zone 16
> }
>
> create_land
> {
>   terrain_type WATER
>   land_percent 85
>   left_border 10
>   right_border 10
>   top_border 10
>   bottom_border 55
>   border_fuzziness 40
>   zone 16
> }
> elseif THATWAY
> create_land
> {
>   terrain_type WATER
>   land_percent 85
>   left_border 10
>   right_border 55
>   top_border 10
>   bottom_border 10
>   border_fuzziness 40
>   zone 16
> }
>
> create_land
> {
>   terrain_type WATER
>   land_percent 85
>   left_border 55
>   right_border 10
>   top_border 10
>   bottom_border 10
>   border_fuzziness 40
>   zone 16
> }
> endif
>
> create_player_lands
> {
>   terrain_type GRASS2
>   land_percent 50
>   base_size 14
>   other_zone_avoidance_distance 7
>   set_zone_by_team
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps 3
> spacing_to_other_terrain_types 1
> land_percent 40
> }
>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> number_of_clumps 6
> spacing_to_other_terrain_types 3
> land_percent 25
> }
>
> create_terrain MED_WATER
> {
> base_terrain DEEP_WATER
> number_of_clumps 6
> spacing_to_other_terrain_types 1
> land_percent 1
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS2
>   spacing_to_other_terrain_types 5
>   land_percent 14
>   number_of_clumps 12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain GRASS3
> {
>   base_terrain GRASS2
>   number_of_clumps 8
>   spacing_to_other_terrain_types 0
>   land_percent 6
>   set_scale_by_size
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 10 blocks is closed, each `if` has its `endif` and the lots are closed and make a full hundred, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 165

> **They ask:** I deleted something by accident, and I do not know what.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 6
>     number_of_clumps 12
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 4
>     number_of_clumps 16
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 24
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain BASE_FOREST_VARIATION_A
>   {
>     base_terrain BASE_FOREST
>     land_percent 2
>     number_of_clumps 128
>     set_scale_by_groups
>     terrain_mask 1
> ```

**Vitruvius:** A `}` has been lost at the end of `create_terrain BASE_FOREST_VARIATION_A`. Every `{` needs its partner, and here the next command begins while the block is still open.

Mended:

```rms
create_terrain BASE_FOREST_VARIATION_A
{
  base_terrain BASE_FOREST
  land_percent 2
  number_of_clumps 128
  set_scale_by_groups
  terrain_mask 1
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `BASE_FOREST`, `BASE_TERRAIN`, `BASE_FOREST_VARIATION_A` are defined in a part you did not send.

---

### 166

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <LAND_GENERATION>
>   create_land
>   {
>     terrain_type BASE_TERRAIN
>     land_percent 100
>     base_size 0
>     top_border 19
>     left_border 19
>     right_border 19
>     bottom_border 19
>
>     if TINY_MAP
>       land_position 25 75
>     elseif SMALL_MAP
>       land_position 25 75
>     elseif MEDIUM_MAP
>       land_position 24 76
>     elseif LARGE_MAP
>       land_position 24 76
>     elseif HUGE_MAP
>       land_position 23 77
>     elseif GIGANTIC_MAP
>       land_position 23 77
>     elseif LUDIKRIS_MAP
>       land_position 18 82
>     endif
>
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type BASE_TERRAIN
>     land_percent 100
>     base_size 0
>     top_border 19
>     left_border 19
>     right_border 19
>     bottom_border 19
>
>     if TINY_MAP
>       land_position 75 25
>     elseif SMALL_MAP
>       land_position 75 25
>     elseif MEDIUM_MAP
>       land_position 76 24
>     elseif LARGE_MAP
>       land_position 77 23
>     elseif HUGE_MAP
>       land_position 78 22
>     elseif GIGANTIC_MAP
>       land_position 79 21
>     elseif LUDIKRIS_MAP
>       land_position 82 18
>     endif
>
>     land_id 500
>   }
>
>   create_land
>   {
>   number_of_objects 3
>     terrain_type BASE_TERRAIN
>     land_percent 100
>     base_size 0
>     top_border 19
>     left_border 19
>     right_border 19
>     bottom_border 19
>
>     if TINY_MAP
>       land_position 75 75
>     elseif SMALL_MAP
>       land_position 75 75
>     elseif MEDIUM_MAP
>       land_position 73 73
>     elseif LARGE_MAP
>       land_position 72 72
>     elseif HUGE_MAP
>       land_position 71 71
>     elseif GIGANTIC_MAP
>       land_position 70 70
>     elseif LUDIKRIS_MAP
>       land_position 66 66
>     endif
>
>     land_id 500
>   }
> ```

**Vitruvius:** `number_of_objects 3` has no meaning inside `create_land`. It belongs in `create_object`. Here the game passes over it, so I took it out.

Mended:

```rms
create_land
{
  terrain_type BASE_TERRAIN
  land_percent 100
  base_size 0
  top_border 19
  left_border 19
  right_border 19
  bottom_border 19

  if TINY_MAP
    land_position 75 75
  elseif SMALL_MAP
    land_position 75 75
  elseif MEDIUM_MAP
    land_position 73 73
  elseif LARGE_MAP
    land_position 72 72
  elseif HUGE_MAP
    land_position 71 71
  elseif GIGANTIC_MAP
    land_position 70 70
  elseif LUDIKRIS_MAP
    land_position 66 66
  endif

  land_id 500
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `BASE_TERRAIN` is defined in a part you did not send.

---

### 167

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> /* Destruction Decoration */
> create_object RUBBLE_1_X_1
> {
>   number_of_objects           3      /* 1-5 RUBBLE_1_X_1 per group */
>   number_fo_groups           64      /* 64 groups total */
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
>   number_of_objects           1      /* 1 RUBBLE_2_X_2 per group */
>   number_of_groups           32      /* 32 groups total */
>   set_scaling_to_map_size                  /* Scales with map size */
>   temp_min_distance_group_placement   4        /* Avoids other RUBBLE_2_X_2 within 4 tiles */
>   set_gaia_object_only                  /* Belongs to Gaia */
>   set_gaia_unconvertible                  /* Cannot be converted */
>     make_indestructible                /* Makes object indestructible */
>   min_distance_to_map_edge     (LENGTH / 3)  /* Limiting distance to map edge - Scaled for mapsize */
>   actor_area               777      /* Actor area ID 777 */
> }
> }
> create_object CRATER
> {
>   number_of_objects           2      /* 1-4 CRATER per group */
>   number_of_groups           32      /*32 groups total */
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

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** In `create_object RUBBLE_1_X_1` the word `number_fo_groups` is misspelt. It should be `number_of_groups`. There is no error message for this, so the line simply does nothing.

```rms
create_object RUBBLE_1_X_1
{
  number_of_objects           3      /* 1-5 RUBBLE_1_X_1 per group */
  number_of_groups           64      /* 64 groups total */
  group_variance             2      /* RUBBLE_1_X_1 randomly varied by up to the amount specified */
  set_scaling_to_map_size                  /* Scales with map size */
  temp_min_distance_group_placement   4        /* Avoids other RUBBLE_1_X_1 within 4 tiles */
  set_gaia_object_only                  /* Belongs to Gaia */
  set_gaia_unconvertible                  /* Cannot be converted */
    make_indestructible                /* Makes object indestructible */
  min_distance_to_map_edge     (LENGTH / 3.5)  /* Limiting distance to map edge - Scaled for mapsize */
  actor_area               666      /* Actor area ID 666 */
}
```

**2.** There is one `}` too many: the block of `create_object RUBBLE_2_X_2` is already closed when it comes.

```rms
create_object RUBBLE_2_X_2
{
  number_of_objects           1      /* 1 RUBBLE_2_X_2 per group */
  number_of_groups           32      /* 32 groups total */
  set_scaling_to_map_size                  /* Scales with map size */
  temp_min_distance_group_placement   4        /* Avoids other RUBBLE_2_X_2 within 4 tiles */
  set_gaia_object_only                  /* Belongs to Gaia */
  set_gaia_unconvertible                  /* Cannot be converted */
    make_indestructible                /* Makes object indestructible */
  min_distance_to_map_edge     (LENGTH / 3)  /* Limiting distance to map edge - Scaled for mapsize */
  actor_area               777      /* Actor area ID 777 */
}
```

**3.** Between `/*` and the first word a space is missing. Without it this is no remark to the game.

```rms
/* 32 groups total */
```

The rest of the piece is sound. The game has the last word. I take for granted that `RUBBLE_1_X_1`, `RUBBLE_2_X_2` are defined in a part you did not send.

---

### 168

> **They ask:** Since I changed the lots, other things come and go too.
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>
> /* ****************************************************** */
>
> start_random
>   percent_chance 100 #define SY_HIDEOUT
>
> /* ****************************************************** */
>
>   if SY_HIDEOUT
>
> /* ****************************************************** */
>
> /* Forgotten Empires - Hideout (ver. Jan 23rd 2013) */
>
> #include_drs random_map.def 54000
>
> <PLAYER_SETUP>
>   random_placement
>   ai_info_map_type ARABIA 0 0 0
>
> <LAND_GENERATION>
>
> base_terrain GRASS
>
> create_player_lands
> {
>   terrain_type LEAVES
>   land_percent 16
>   base_size 12
>   top_border 18
>   bottom_border 18
>   right_border 18
>   left_border 18
>   clumping_factor 15
>   other_zone_avoidance_distance 16
> }
>
> create_land
> {
>   terrain_type FOREST
>   land_percent 90
>   top_border 20
>   bottom_border 20
>   right_border 20
>   left_border 20
>   clumping_factor 15
>   border_fuzziness 45
>   zone 52
>   other_zone_avoidance_distance 0
> }
>
> <TERRAIN_GENERATION>
>
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 0
>   land_percent 4
>   number_of_clumps 6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain GRASS3
> {
>   base_terrain GRASS
>   number_of_clumps 8
>   spacing_to_other_terrain_types 0
>   land_percent 6
>   set_scale_by_size
> }
>
> create_terrain DIRT3
> {
>   base_terrain LEAVES
>   number_of_clumps 24
>   spacing_to_other_terrain_types 0
>   land_percent 5
>   set_scale_by_size
> }
>
> create_terrain GRASS
> {
>   base_terrain LEAVES
>   number_of_clumps 30
>   spacing_to_other_terrain_types 0
>   land_percent 2
>   set_scale_by_size
> }
>
> create_terrain FOREST
> {
>   base_terrain LEAVES
>   number_of_clumps 10
>   spacing_to_other_terrain_types 2
> number_of_tiles 20
>   set_avoid_player_start_areas
>   set_scale_by_size
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain FOREST
> land_percent 8
>   number_of_clumps 100
> }
> endif
> ```

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

Here it is as it should be:

```rms
start_random
  percent_chance 100 #define SY_HIDEOUT
end_random
```

The rest of the piece is sound. The game has the last word.

---

### 169

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <OBJECTS_GENERATION>
> /* Big gold */
> create_object GOLD {
>   number_of_objects 6
>   number_of_groups 1
>   group_variance 2
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 25
>   group_placement_radius 3
>   set_tight_grouping
>   avoid_forest_zone 2
>   actor_area 102
>   actor_area_radius 15
>   min_distance_to_map_edge 4
> }
>
> /* Medium gold */
> create_object GOLD {
>   number_of_objects 4
>   number_of_groups 1
>   group_variance 1
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 25
>   group_placement_radius 3
>   set_tight_grouping
>   avoid_forest_zone 2
>   actor_area 103
>   actor_area_radius 15
>   avoid_actor_area 102
>   min_distance_to_map_edge 4
> }
>
> /* Small gold */
> create_object GOLD {
>   number_of_objects 3
>   number_of_groups 1
>   group_variance 0
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 25
>   group_placement_radius 3
>   set_tight_grouping
>   avoid_forest_zone 2
>   actor_area 104
>   actor_area_radius 15
>   avoid_actor_area 102
>   avoid_actor_area 103
>   min_distance_to_map_edge 4
> }
>
> /* Big stone */
> create_object STONE {
>   number_of_objects 5
>   number_of_groups 1
>   group_variance 1
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 25
>   group_placement_radius 3
>   set_tight grouping
>   avoid_forest_zone 2
>   actor_area 105
>   actor_area_radius 15
>   min_distance_to_map_edge 4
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

### 170

> **They ask:** How large will this get? I am confused by my own script.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain SEABED_TERRAIN
>   {
>     base_terrain WATER_SHALLOW
>     number_of_tiles (168 * MAPSCALE_AREA)
>     number_of_clumps (24 * MAPSCALE_AREA)
>     terrain_mask 1
>   }
>
>   create_terrain SEABED_TERRAIN
>   {
>     base_terrain WATER_SHALLOW
>     number_of_tiles (32 * MAPSCALE_AREA)
>     number_of_clumps (16 * MAPSCALE_AREA)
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
>   number_of_tiles 900
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain SHALLOWS
>   {
>     base_terrain WATER_SHALLOW
>     number_of_tiles (168 * MAPSCALE_AREA)
>     number_of_clumps (24 * MAPSCALE_AREA)
>     terrain_mask 1
>   }
>
>   create_terrain SHALLOWS
>   {
>     base_terrain WATER_SHALLOW
>     number_of_tiles (32 * MAPSCALE_AREA)
>     number_of_clumps (16 * MAPSCALE_AREA)
>     terrain_mask 1
>   }
> ```

**Vitruvius:** You give the size of `create_terrain PLACEHOLDER_TERRAIN_A` twice, once in percent and once in tiles. Only one of them may stand there.

Mended:

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain WATER_SHALLOW
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `SEABED_TERRAIN` is defined in a part you did not send.

---

### 171

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
> number_of_objects 3
> number_of_groups 1
> group_placement_radius 2
> set_tight grouping
> set_gaia_object_only
> min_distance_to_players 40
> set_scaling_to_map_size
> temp_min_distance_group_placement 20
> min_distance_group_placement 12
> terrain_to_place_on GRASS
> }
>
> create_object WOLF
> {
> number_of_groups 3
> number_of_objects 1
> set_loose_grouping
>   set_tight_grouping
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
>
>
> create_elevation 4
> {
> base_terrain GRASS
> number_of_clumps 10
> number_of_tiles 1000
> set_scale_by_groups
> set_scale_by_size
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object STONE
{
number_of_objects 3
number_of_groups 1
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
min_distance_to_players 40
set_scaling_to_map_size
temp_min_distance_group_placement 20
min_distance_group_placement 12
terrain_to_place_on GRASS
}
```

**2.** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

```rms
create_object WOLF
{
number_of_groups 3
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
min_distance_to_players 40
}
```

**3.** `create_elevation 4` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

```rms
<ELEVATION_GENERATION>

create_elevation 4
{
base_terrain GRASS
number_of_clumps 10
number_of_tiles 1000
set_scale_by_groups
set_scale_by_size
}
```

Everything else may stay as it is. Generate the map and see.

---

### 172

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT
> {
>   base_terrain                   DESERT
>   land_percent                   100
>   number_of_clumps               100
>   terrain_mask 1
> }
>
> create_terrain DIRT
> {
>   base_terrain                   DESET
>   land_percent                   100
>   number_of_clumps               100
>   terrain_mask 1
> }
>
> create_terrain DESERT
> {
>   base_terrain                   ROAD
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DESERT
> {
>   base_terrain                   ROAD
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain ROAD
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 3
>   land_percent                   100
>   number_of_clumps               100
> }
> ```

**Vitruvius:** There is no `DESET`. The name is `DESERT`. The game does not complain of a name it does not know, so you only see it on the map.

Mended:

```rms
create_terrain DIRT
{
  base_terrain                   DESERT
  land_percent                   100
  number_of_clumps               100
  terrain_mask 1
}
```

The rest of the piece is sound. The game has the last word.

---

### 173

> **They ask:** Find the bug in this.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> /* player starting forests  x5 */
> create_terrain PLACEHOLDER_1 { base_terrain DLC_DESERTGRAVEL number_of_clumps 1 land_percent 100 }
> create_terrain MEDITERRANEAN_FOREST { base_terrain PLACEHOLDER_1 number_of_clumps 4 number_of_tiles 200 spacing_to_other_terrain_types 0 set_avoid_player_start_areas height_limits 0 0 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> /* player starting forests  x6 */
> create_terrain PLACEHOLDER_1 { base_terrain DLC_DESERTGRAVEL number_of_clumps 1 land_percent 100 }
> create_terrain MEDITERRANEAN_FOREST { base_terrain PLACEHOLDER_1 number_of_clumps 4 number_of_tiles 200 spacing_to_other_terrain_types 0 set_avoid_player_start_areas height_limits 0 0 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> /* player starting forests  x7 */
> create_terrain PLACEHOLDER_1 { base_terrain DLC_DESERTGRAVEL number_of_clumps 1 land_percent 100 }
> create_terrain MEDITERRANEAN_FOREST { base_terrain PLACEHOLDER_1 number_of_clumps 4 number_of_tiles 200 spacing_to_other_terrain_types 0 set_avoid_player_start_areas height_limits 0 0 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> ```

**Vitruvius:** I find no fault in it: every one of the 14 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `PLACEHOLDER_2`, `PLACEHOLDER_1` are defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 174

> **They ask:** I write comments the way I know from programming. Is that all right here?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WATER { base_terrain GRASS2 number_of_tiles 3 number_of_clumps 3 spacing_to_other_terrain_types 1 }
>
> // ensure forest spacing to center
> create_terrain GRAVEL_DEFAULT { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 2 }
> create_terrain GRAVEL_DEFAULT { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 2 }
> create_terrain GRAVEL_DEFAULT { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 2 }
> create_terrain GRAVEL_DEFAULT { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 2 }
> create_terrain GRAVEL_DEFAULT { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 2 }
> create_terrain GRAVEL_DEFAULT { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 2 }
> create_terrain GRAVEL_DEFAULT { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 2 }
> ```

**Vitruvius:** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

Mended:

```rms
/* ensure forest spacing to center */
```

The rest is in order.

---

### 175

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 100
>   base_size 12
>   border_fuzziness 15
> }
> create_land
> {
>  terrain_type WATER
>  land_percent 100
>  border_fuzziness 15
>  clumping_factor 15
>  left_border 1
>  right_border 51
>  top_border 51
>  bottom_border 1
> }
> create_land
> {
>  terrain_type WATER
>  land_percent 100
>  border_fuzziness 15
>  clumping_factor 15
>  left_border 51
>  right_border 1
>  top_border 1
>  bottom_border 51
> }
> create_land
> {
>  terrain_type WATER
>  land_percent 100
>  border_fuzziness 15
>  clumping_factor 15
>  left_border 35
>  right_border 35
>  top_border 35
>  bottom_border 35
> }
> /* ****************************************************** */
> <TERRAIN_GENERATION>
> create_terrain PNIE_FOREST
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 3
>   land_percent 10
>      number_of_clumps 12
>      clumping_factor 25
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
> create_terrain FOREST
> {
>   base_terrain PINE_FOREST
>   spacing_to_other_terrain_types 0
>   land_percent 4
>   number_of_clumps 80
> }
> create_terrain LEAVES
> {
>   base_terrain GRASS
>   set_avoid_player_start_areas
>   land_percent 5
>   number_of_clumps 34
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Wrong:

```rms
create_terrain PNIE_FOREST
```

Right:

```rms
create_terrain PINE_FOREST
```

There is no `PNIE_FOREST`. The name is `PINE_FOREST`. The game does not complain of a name it does not know, so you only see it on the map.

---

### 176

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
> }
> avoid_forest_zone 1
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

**2.** `avoid_forest_zone 1` stands below the `}` of `create_object BOAR_TYPE`, outside every block, and there it means nothing. It belongs inside.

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

Nothing else here troubles me. Try it in the game. I take for granted that `SHEEP_TYPE`, `LEAF_TYPE`, `BOAR_TYPE` are defined in a part you did not send.

---

### 177

> **They ask:** The random part of my map is not random.
>
> ```rms
> <LAND_GENERATION>
> start random
> percent_chance 50
>     create_land
>     {
>       terrain_type WATER
>       land_percent 10
>       right_border 55
>       top_border 55
>       base_size 5
>       border_fuzziness 15
>       clumping_factor 3
>     }
>
>     create_land
>     {
>       terrain_type WATER
>       land_percent 10
>       left_border 55
>       bottom_border 55
>       base_size 5
>       border_fuzziness 15
>       clumping_factor 3
>     }
> percent_chance 50
>     create_land
>     {
>       terrain_type WATER
>       land_percent 10
>       left_border 55
>       top_border 55
>       base_size 5
>       border_fuzziness 15
>       clumping_factor 3
>     }
>
>     create_land
>     {
>       terrain_type WATER
>       land_percent 10
>       right_border 55
>       bottom_border 55
>       base_size 5
>       border_fuzziness 15
>       clumping_factor 3
>     }
> end_random
> ```

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Here it is as it should be:

```rms
start_random
percent_chance 50
    create_land
    {
      terrain_type WATER
      land_percent 10
      right_border 55
      top_border 55
      base_size 5
      border_fuzziness 15
      clumping_factor 3
    }

    create_land
    {
      terrain_type WATER
      land_percent 10
      left_border 55
      bottom_border 55
      base_size 5
      border_fuzziness 15
      clumping_factor 3
    }
percent_chance 50
    create_land
    {
      terrain_type WATER
      land_percent 10
      left_border 55
      top_border 55
      base_size 5
      border_fuzziness 15
      clumping_factor 3
    }

    create_land
    {
      terrain_type WATER
      land_percent 10
      right_border 55
      bottom_border 55
      base_size 5
      border_fuzziness 15
      clumping_factor 3
    }
end_random
```

I found nothing else wrong in what you sent.

---

### 178

> **They ask:** Something in here is broken.
>
> ```rms
> <TERRAIN_GENERATION>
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

**Vitruvius:** `if DESERT_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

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
else
create_terrain DIRT3
{
  base_terrain                   GRASS3
  number_of_clumps               24
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
endif
```

Nothing else here troubles me. Try it in the game.

---

### 179

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BIRDS_B
> {
>   number_of_objects           4      /* Number of BIRD_B per group
>   number_of_groups                2        /* Number of BIRD_B groups */
>   group_variance            2           /* BIRDS_B randomly varied by up to the amount specified */
>   set_scaling_to_map_size              /* Scales object amount to map size */
> }
> /* Castle Ruins Decoration */
> create_object CASTLE_RUINS
> {
>   number_of_objects        /* Number of CASTLE_RUINS per group */
>   number_of_groups                2        /* Number of CASTLE_RUINS groups */
>   set_scaling_to_map_size              /* Scales with map size */
>   min_distance_group_placement     3          /* Minimum 3 tiles between castle ruins */
>   set_gaia_object_only                  /* Castle ruins belong to Gaia */
>   terrain_to_place_on       DLC_ROADGRAVEL  /* Places on DLC_ROADGRAVEL terrain */
>   actor_area                      9999      /* Actor area ID 9999 */
>   actor_area_radius               8        /* 8-tile radius for actor area */
>   temp_min_distance_group_placement   16      /* Avoids other castle ruins within 16 tiles */
>   place_on_specific_land_id       11        /* Places on central city land (ID 11) */
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* Number of BIRD_B per group */
```

**2.** The value after `number_of_objects` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 1 is my choice and not my knowledge.

```rms
create_object CASTLE_RUINS
{
  number_of_objects               1        /* Number of CASTLE_RUINS per group */
  number_of_groups                2        /* Number of CASTLE_RUINS groups */
  set_scaling_to_map_size              /* Scales with map size */
  min_distance_group_placement     3          /* Minimum 3 tiles between castle ruins */
  set_gaia_object_only                  /* Castle ruins belong to Gaia */
  terrain_to_place_on       DLC_ROADGRAVEL  /* Places on DLC_ROADGRAVEL terrain */
  actor_area                      9999      /* Actor area ID 9999 */
  actor_area_radius               8        /* 8-tile radius for actor area */
  temp_min_distance_group_placement   16      /* Avoids other castle ruins within 16 tiles */
  place_on_specific_land_id       11        /* Places on central city land (ID 11) */
}
```

I have read it, not played it: generate it once and look. I take for granted that `CASTLE_RUINS` is defined in a part you did not send.

---

### 180

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation rnd(1,3)
> {
> base_terrain MAINLAND
> enable_balanced_elevation
> if GIGANTIC_MAP
> number_of_clumps rnd(20,60)
> number_of_tiles rnd(3500,7000)
> elseif HUGE_MAP
> number_of_clumps rnd(15,45)
> number_of_tiles rnd(2500,5000)
> else if LARGE_MAP
> number_of_clumps rnd(11,33)
> number_of_tiles rnd(2000,4000)
> elseif MEDIUM_MAP
> number_of_clumps rnd(9,27)
> number_of_tiles rnd(1600,3200)
> elseif SMALL_MAP
> number_of_clumps rnd(7,21)
> number_of_tiles rnd(1200,2400)
> elseif TINY_MAP
> number_of_clumps rnd(5,15)
> number_of_tiles rnd(800,1600)
> endif
> }
>
> create_elevation 7
> {
> base_terrain MAINLAND
> enable_balanced_elevation
> if GIGANTIC_MAP
> number_of_clumps rnd(15,30)
> number_of_tiles rnd(1800,3000)
> elseif HUGE_MAP
> number_of_clumps rnd(14,28)
> number_of_tiles rnd(1500,2500)
> elseif LARGE_MAP
> number_of_clumps rnd(12,24)
> number_of_tiles rnd(1000,2000)
> elseif MEDIUM_MAP
> number_of_clumps rnd(10,20)
> number_of_tiles rnd(800,1600)
> elseif SMALL_MAP
> number_of_clumps rnd(8,15)
> number_of_tiles rnd(500,1000)
> elseif TINY_MAP
> number_of_clumps rnd(5,10)
> number_of_tiles rnd(300,600)
> endif
> }
>
> <TERRAIN_GENERATION>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> land_percent 100
> number_of_clumps 9999
> if GIGANTIC_MAP
> spacing_to_other_terrain_types 3
> elseif HUGE_MAP
> spacing_to_other_terrain_types 3
> elseif LARGE_MAP
> spacing_to_other_terrain_types 3
> elseif MEDIUM_MAP
> spacing_to_other_terrain_types 2
> elseif SMALL_MAP
> spacing_to_other_terrain_types 2
> elseif TINY_MAP
> spacing_to_other_terrain_types 2
> endif
> }
>
> create_terrain DLC_BLACK
> {
> base_terrain DEEP_WATER
> land_percent 100
> number_of_clumps 999
> if GIGANTIC_MAP
> spacing_to_other_terrain_types 3
> elseif HUGE_MAP
> spacing_to_other_terrain_types 3
> elseif LARGE_MAP
> spacing_to_other_terrain_types 3
> elseif MEDIUM_MAP
> spacing_to_other_terrain_types 2
> elseif SMALL_MAP
> spacing_to_other_terrain_types 2
> elseif TINY_MAP
> spacing_to_other_terrain_types 2
> endif
> }
>
> /* islands */
> create_terrain MAINLAND
> {
> base_terrain WATER
> land_percent rnd(1,5)
> if GIGANTIC_MAP
> number_of_clumps rnd(1,10)
> spacing_to_other_terrain_types rnd(5,9)
> elseif HUGE_MAP
> number_of_clumps rnd(1,10)
> spacing_to_other_terrain_types rnd(5,9)
> elseif LARGE_MAP
> number_of_clumps rnd(1,8)
> spacing_to_other_terrain_types rnd(4,8)
> elseif MEDIUM_MAP
> number_of_clumps rnd(1,5)
> spacing_to_other_terrain_types rnd(4,7)
> elseif SMALL_MAP
> number_of_clumps rnd(1,4)
> spacing_to_other_terrain_types rnd(4,7)
> elseif TINY_MAP
> number_of_clumps rnd(1,3)
> spacing_to_other_terrain_types rnd(4,7)
> endif
> }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Put this in its place:

```rms
create_elevation rnd(1,3)
{
base_terrain MAINLAND
enable_balanced_elevation
if GIGANTIC_MAP
number_of_clumps rnd(20,60)
number_of_tiles rnd(3500,7000)
elseif HUGE_MAP
number_of_clumps rnd(15,45)
number_of_tiles rnd(2500,5000)
elseif LARGE_MAP
number_of_clumps rnd(11,33)
number_of_tiles rnd(2000,4000)
elseif MEDIUM_MAP
number_of_clumps rnd(9,27)
number_of_tiles rnd(1600,3200)
elseif SMALL_MAP
number_of_clumps rnd(7,21)
number_of_tiles rnd(1200,2400)
elseif TINY_MAP
number_of_clumps rnd(5,15)
number_of_tiles rnd(800,1600)
endif
}
```

The rest is in order. I take for granted that `MAINLAND` is defined in a part you did not send.

---

### 181

> **They ask:** Please find the mistake.
>
> ```rms
> <LAND_GENERATION>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>
>     if LUDIKRIS_MAP
>       number_of_tiles 256
>     else
>       number_of_tiles 192
>     endif
>
>     base_size 4
>     clumping_factor 15
>     other_zone_avoidance_distance 2
>
>     if TINY_MAP
>       circle_radius 32 0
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
>
>
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     if TINY_MAP
>       number_of_tiles 1434
>       number_of_clumps 67
>     elseif SMALL_MAP
>       number_of_tiles 2150
>       number_of_clumps 101
>     elseif MEDIUM_MAP
>       number_of_tiles 2867
>       number_of_clumps 134
>     elseif LARGE_MAP
>       number_of_tiles 4096
>       number_of_clumps 192
>     elseif HUGE_MAP
>       number_of_tiles 4915
>       number_of_clumps 230
>     elseif GIGANTIC_MAP
>       number_of_tiles 5939
>       number_of_clumps 278
>     elseif LUDIKRIS_MAP
>       number_of_tiles 23552
>       number_of_clumps 1104
>     endif
>   }
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 5`. Each command belongs to its section, and without the heading this one stands in the section above.

Mended:

```rms
<ELEVATION_GENERATION>

  create_elevation 5
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    if TINY_MAP
      number_of_tiles 1434
      number_of_clumps 67
    elseif SMALL_MAP
      number_of_tiles 2150
      number_of_clumps 101
    elseif MEDIUM_MAP
      number_of_tiles 2867
      number_of_clumps 134
    elseif LARGE_MAP
      number_of_tiles 4096
      number_of_clumps 192
    elseif HUGE_MAP
      number_of_tiles 4915
      number_of_clumps 230
    elseif GIGANTIC_MAP
      number_of_tiles 5939
      number_of_clumps 278
    elseif LUDIKRIS_MAP
      number_of_tiles 23552
      number_of_clumps 1104
    endif
  }
```

I have read it, not played it: generate it once and look. I take for granted that `SPAWN_TERRAIN`, `BASE_TERRAIN` are defined in a part you did not send.

---

### 182

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WATER {
>   base_terrain DLC_WATER5
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 2
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   land_percent 1000
>   number_of_clumps 9320
>   terrain_mask 1
>   spacing_to_other_terrain_types 2
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 4
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 2
>   terrain_mask 1
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 4
> }
> create_terrain DLC_WATER4 {
>   terrain_to_place_on GRASS
>   base_terrain DEEP_WATER
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 2
>   terrain_mask 1
> }
> create_terrain DLC_WATER4 {
>   base_terrain DEEP_WATER
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 4
> }
>
> /* =================================================================================================== */
> <CONNECTION_GENERATION>
>
> accumulate_connections
>
> /* custom beaches */
> create_connect_all_lands {
> replace_terrain BEACH DLC_BEACH4
> terrain_size BEACH 999 0
> }
>
> /* the rivulet */
> create_connect_all_lands {
> replace_terrain GRASS SHALLOW
> replace_terrain DLC_ROCK DLC_NEWSHALLOW
>
> terrain_cost GRAVEL 0
> terrain_cost WET_GRAVEL 0
> terrain_cost DIRT3 0
> terrain_cost GRASS2 0
> }
>
> /* the icy part */
> create_connect_all_lands {
> replace_terrain GRASS ICE
>
> terrain_cost GRAVEL 0
> terrain_cost WET_GRAVEL 0
> terrain_cost DIRT3 0
> terrain_cost GRASS2 0
>
> terrain_size ICE 26 0
> }
>
> /* path at the bottom*/
> create_connect_all_lands {
> replace_terrain DLC_WATER5 SHALLOW
> replace_terrain GRASS2 DLC_DRYGRASS
> replace_terrain MEDITERRANEAN_FOREST GRASS2
>
> terrain_cost GRAVEL 0
> terrain_cost WET_GRAVEL 0
> terrain_cost DIRT3 0
> terrain_cost WATER 0
> terrain_cost SHALLOW 0
>
> terrain_size DLC_WATER5 3 0
> terrain_size GRASS2 1 1
> }
>
> /* clear some trees at the bottom */
> create_connect_all_lands {
> replace_terrain MEDITERRANEAN_FOREST GRASS2
>
> terrain_cost GRAVEL 0
> terrain_cost WET_GRAVEL 0
> terrain_cost DIRT3 0
> terrain_cost WATER 0
> terrain_cost SHALLOW 0
>
> terrain_size GRASS2 7 0
> terrain_size DLC_DRYGRASS 7 0
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain MED_WATER {
  base_terrain WATER
  land_percent 100
  number_of_clumps 9320
  terrain_mask 1
  spacing_to_other_terrain_types 2
}
```

**2.** In `create_terrain DLC_WATER4` stands `terrain_to_place_on GRASS`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain DLC_WATER4 {
  base_terrain DEEP_WATER
  land_percent 100
  number_of_clumps 9320
  spacing_to_other_terrain_types 2
  terrain_mask 1
}
```

**3.** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

```rms
/* path at the bottom */
```

**4.** `create_connect_all_lands` has no closing `}`. That one sign keeps the commands apart.

```rms
create_connect_all_lands {
replace_terrain MEDITERRANEAN_FOREST GRASS2

terrain_cost GRAVEL 0
terrain_cost WET_GRAVEL 0
terrain_cost DIRT3 0
terrain_cost WATER 0
terrain_cost SHALLOW 0

terrain_size GRASS2 7 0
terrain_size DLC_DRYGRASS 7 0
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `GRAVEL`, `WET_GRAVEL` are defined in a part you did not send.

---

### 183

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR
> {
>   number_of_objects 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 16
>   max_distance_to_players 22
> }
> create_object DEER
> {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 25
> }
> create_object PALMTREE /* straggler trees */
> {
>     number_of_objects             2
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players       4
>     max_distance_to_players       5
>     min_distance_group_placement  2
> }
> create_object PALMTREE
> {
>     number_of_objects             3
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players       6
>    max_distance_to_players       8
>     min_distance_group_placement  2
> }
>
> /* ****************************************************** */
>
> <CONNECTION_GENERATION>
> create_connect_all_lands
> {
>   replace_terrain MED_WATER WATER
>   replace_terrain WATER BEACH
>   terrain_cost MED_WATER 7
>   terrain_cost WATER 7
>   terrain_size MED_WATER 5 1
>   terrain_size WATER 4 1
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own DEER, so `set_place_for_every_player` needs it beside it, or nothing is placed.

Mended:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 25
}
```

The rest of the piece is sound. The game has the last word.

---

[Next page](wounds_v1_07.md)
