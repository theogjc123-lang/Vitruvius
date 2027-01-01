# Bug and cure: real maps, broken and mended, page 24 of 34

### 672

> **They ask:** I get the wrong case on some settings.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain                JUNGLE
>   {
>     base_terrain              GRASS
> if FULL_WATER
>     land_percent              10
> else if TOP_BOTTOM_WATER
>     land_percent              11
> elseif LEFT_RIGHT_WATER
>     land_percent              11
> else
>     land_percent              13
> endif
>
>     clumping_factor              66
>     number_of_clumps            10
>     set_scale_by_groups
>     spacing_to_other_terrain_types      3
>     set_avoid_player_start_areas
>   }
>
>   create_terrain                JUNGLE
>   {
>     base_terrain              GRASS
> if FULL_WATER
>     land_percent              6
> elseif TOP_BOTTOM_WATER
>     land_percent              7
> elseif LEFT_RIGHT_WATER
>     land_percent              7
> else
>     land_percent              8
> endif
>
>     clumping_factor              50
>     number_of_clumps            10
>     set_scale_by_groups
>     spacing_to_other_terrain_types      2
>     set_avoid_player_start_areas
>   }
>
>   create_terrain                SHALLOW
>   {
>     base_terrain              GRASS
>     land_percent              1
>     number_of_clumps            3
>     set_scale_by_groups
>     set_avoid_player_start_areas
>   }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Mended:

```rms
create_terrain                JUNGLE
  {
    base_terrain              GRASS
if FULL_WATER
    land_percent              10
elseif TOP_BOTTOM_WATER
    land_percent              11
elseif LEFT_RIGHT_WATER
    land_percent              11
else
    land_percent              13
endif

    clumping_factor              66
    number_of_clumps            10
    set_scale_by_groups
    spacing_to_other_terrain_types      3
    set_avoid_player_start_areas
  }
```

I found nothing else wrong in what you sent.

---

### 673

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD
> {
> number_of_objects 4
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 26
> max_distance_to_players 33
> min_distance_group_placement 9
> max_distance_to_other_zones 7
> }
>
> create_object STONE
> {
> number_of_objects 5
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 14
> max_distance_to_players 19
> min_distance_group_placement 8
> max_distance_to_other_zones 7
> }
>
> create_object STONE
> {
> number_of_objects 4
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 22
> max_distance_to_players 29
> min_distance_group_placement 9
> max_distance_to_other_zones 7
> }
>
> create_object WOLF
> {
> number_of_groups 3
> number_of_objects 1
> set_loose_grouping
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 15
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
> create_object GOLD
> {
> number_of_objects 3
> number_of_groups 2
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> min_distance_to_players 50
> set_scaling_to_map_size
> temp_min_distance_group_placement 30
> min_distance_group_placement 15
> }
>
> create_object STONE
> {
> number_of_objects 3
> number_of_groups 1
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> min_distance_to_players 50
> set_scaling_to_map_size
> temp_min_distance_group_placement 30
> min_distance_group_placement 15
> }
>
> <ELEVATION_GENERATION>
>
> create_elevation 5
> {
> base_terrain GRASS
> number_of_clumps 10
> number_of_tiles 1500
> set_scale_by_groups
> set_scale_by_size
> }
>
> <CLIFF_GENERATION>
> min_number_of_cliffs 3
> max_number_of_cliffs 9
> min_length_of_cliff 3
> ```

**Vitruvius:** Nothing is broken here: every one of the 8 blocks is closed, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 674

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT3
> {
>   base_terrain                   GRASS2
>   land_percent                   100
>   number_of_clumps               100
> terrain_mask 1
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   GRASS2
>   land_percent                   100
>   number_of_clumps               100
> terrain_mask 1
> }
>
> /* ****************************************************** */
> <OBJECTS_GENERATION>
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> #define GNR_REGICIDE_SPECIALTOWER
>
> #const HERDABLE_A 594
> #const HERDABLE_B 594
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
> #define GNR_HERDBDIST_CL
>
> #const 65 HUNTABLE
>
> #define GNR_GIVEHUNT
> #define GNR_HUNT6MODERN
>
> #const LURABLE_A 48
> #const LURABLE_B 48
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
> #define GNR_EMP_CLUMPLUMBER
> ```

**Vitruvius:** Name and number have changed places. First comes the name: `#const HUNTABLE 65`.

Put this in its place:

```rms
#const HUNTABLE 65
```

I found nothing else wrong in what you sent.

---

### 675

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <LAND_GENERATION>
> base_terrain VODA
>
> create_player_lands
> {
>   terrain_type                     LAYER_A
>   land_percent                     100
>   base_size                        9
>   circle_radius        38 0
>   border_fuzziness                 15
>   set_zone_by_team
>   other_zone_avoidance_distance    7
> }
>
> /* ****************************************************** */
>
> <TERRAIN_GENERATION>
>
> #include_drs F_ColorCorrection.inc
>
> #define WMASK_VODA
> #include_drs F_WaterMasking.inc
>
> /* PRIMARY FOREST LARGE CLUMP */
>
> create_terrain WOODIES
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 5
>   land_percent                   9
>   number_of_clumps               4
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PRIMARY FOREST SMALL CLUMP */
>
> create_terrain WOODIES_B
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 5
>   land_percent                   8
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PRIMARY PATCH */
>
>    create_terrain LAYER_B
> {
>   base_terrain                   LAYER_A
>   number_of_clumps
>   spacing_to_other_terrain_types 0
>   land_percent                   20
>   set_scale_by_size
> }
> ```

**Vitruvius:** Wrong:

```rms
number_of_clumps
```

Right:

```rms
number_of_clumps               16
```

`number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 16, so change it if you meant another.

---

### 676

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS2
>   spacing_to_other_terrain_types 3
>   land_percent 1
>   number_of_clumps 8
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* PATCHES */
> create_terrain DIRT3
> {
>   base_terrain GRASS
>   number_of_clumps 4
>   spacing_to_other_terrain_types 0
>   land_percent 4
> }
> set_scale_by_groups
>
> create_terrain GRASS3
> {
>   min_distance_to_players 12
>   base_terrain GRASS
>   number_of_clumps 6
>   spacing_to_other_terrain_types 0
>   land_percent 6
>   set_scale_by_groups
> }
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps 10
> spacing_to_other_terrain_types 3
> land_percent 35
> }
> }
>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> number_of_clumps 6
> spacing_to_other_terrain_types 5
> Land_Percent 8
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The block of `create_terrain DIRT3` is closed one line too early, and `set_scale_by_groups` is left outside. A setting counts only between the braces.

```rms
create_terrain DIRT3
{
  base_terrain GRASS
  number_of_clumps 4
  spacing_to_other_terrain_types 0
  land_percent 4
  set_scale_by_groups
}
```

**2.** In `create_terrain GRASS3` stands `min_distance_to_players 12`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain GRASS3
{
  base_terrain GRASS
  number_of_clumps 6
  spacing_to_other_terrain_types 0
  land_percent 6
  set_scale_by_groups
}
```

**3.** There is one `}` too many: the block of `create_terrain MED_WATER` is already closed when it comes.

```rms
create_terrain MED_WATER
{
base_terrain WATER
number_of_clumps 10
spacing_to_other_terrain_types 3
land_percent 35
}
```

**4.** Commands are written in small letters only. `Land_Percent` is not the same word as `land_percent`, so the game does not know it.

```rms
create_terrain DEEP_WATER
{
base_terrain MED_WATER
number_of_clumps 6
spacing_to_other_terrain_types 5
land_percent 8
}
```

I have read it, not played it: generate it once and look.

---

### 677

> **They ask:** Something in here is broken.
>
> ```rms
> <TERRAIN_GENERATION>
> if DE_AVAILABLE  color_correction CC_WINTER  endif
>
> /* special terrain for the top of the center so we can place stuff on it */
> create_terrain ICE_OTHER
> {
>   base_terrain ICE
>   land_percent 100
>   number_of_clumps 9320
>   height_limits 7 7
> }
>
> /* get rid of the placeholder land */
> create_terrain MED_WATER {  base_terrain PLACEHOLDER  land_percent 100  number_of_clumps 9320  }
>
> /* a bunch more times to get rid of those nastily persistant grass patches */
> create_terrain MED_WATER {  base_terrain PLACEHOLDER  land_percent 100  number_of_clumps 9320  }
> create_terrain MED_WATER {  base_terrain PLACEHOLDER  land_percent 100  number_of_clumps 9320  }
> create_terrain MED_WATER {  base_terrain PLACEHOLDER  land_percent 100  number_of_clumps 9320  }
> create_terrain MED_WATER {  base_terrain PLACEHOLDER  land_percent 100  number_of_clumps 9320  }
> create_terrain MED_WATER {  base_terrain PLACEHOLDER  land_percent 100  number_of_clumps 9320  }
> create_terrain MED_WATER {  base_terrain PLACEHOLDER  land_percent 100  number_of_clumps 9320  }
> create_terrain MED_WATER {  base_terrain PLACEHOLDER  land_percent 100  number_of_clumps 9320  }
> create_terrain MED_WATER {  base_terrain PLACEHOLDER  land_percent 100  number_of_clumps 9320  }
> create_terrain MED_WATER {  base_terrain PLACEHOLDER  lannd_percent 100  number_of_clumps 9320  }
> /* good enough - doesn't need to be 100 perfect */
>
> /* the actual islands come now */
> /* starting islands */
> create_terrain WATER
> {
>   base_terrain DEEP_WATER
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas 13
> }
> create_terrain DIRT_SNOW
> {
>   base_terrain DEEP_WATER
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 0
> }
> ```

**Vitruvius:** In `create_terrain MED_WATER` the word `lannd_percent` is misspelt. It should be `land_percent`. There is no error message for this, so the line simply does nothing.

Mended:

```rms
create_terrain MED_WATER {  base_terrain PLACEHOLDER  land_percent 100  number_of_clumps 9320  }
```

The rest of the piece is sound. The game has the last word. I take for granted that `ICE_OTHER`, `PLACEHOLDER` are defined in a part you did not send.

---

### 678

> **They ask:** The GOLD near each town is missing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 12
>   max_distance_to_players 12
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 13
>   max_distance_to_players 13
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 14
>   max_distance_to_players 14
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 15
>   max_distance_to_players 15
>   resource_delta -700
> }
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 16
>   max_distance_to_players 16
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 17
>   max_distance_to_players 17
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 18
>   max_distance_to_players 18
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_scaling_to_map_size
>   min_distance_to_players 19
>   max_distance_to_players 19
>   resource_delta -700
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own GOLD, so `set_place_for_every_player` needs it beside it, or nothing is placed.

The piece mended:

```rms
create_object GOLD
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 19
  max_distance_to_players 19
  resource_delta -700
}
```

The rest is in order. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 679

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_land
> {
> terrain_type GRASS
>      land_percent 100
>      border_fuzziness 10
>      clumping_factor 15
> if TINY_MAP
>      left_border 30
>      right_border 30
>      top_border 30
>      bottom_border 30
> else
>      left_border 28
>      right_border 28
>      top_border 28
>      bottom_border 28
>
> base_elevation 7
> zone 16
> }
>
> create_land
> {
> terrain_type DESERT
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
>
> create_player_lands
> {
> terrain_type GRASS2
>      land_percent 23
> if TINY_MAP
>      base_size 14
> else
>      base_size 10
> endif
>
>      border_fuzziness 20
>      clumping_factor 20
>      other_zone_avoidance_distance 15
> }
>
> /* **************************************** */
> <TERRAIN_GENERATION>
> create_terrain WATER
> {
> base_terrain GRASS
>      land_percent 100
>   number_of_tiles 400
> number_of_clumps 1
>      spacing_to_other_terrain_types 1
>      set_avoid_player_start_areas
>      set_scale_by_groups
> height_limits 7 7
> }
> create_terrain WATER
> {
> base_terrain GASS
>      land_percent 100
> number_of_clumps 1
>      spacing_to_other_terrain_types 1
>      set_avoid_player_start_areas
>      set_scale_by_groups
> height_limits 7 7
> }
> create_terrain WATER
> {
> base_terrain GRASS
>      land_percent 100
> number_of_clumps 1
>      spacing_to_other_terrain_types 1
>      set_avoid_player_start_areas
>      set_scale_by_groups
> height_limits 7 7
> }
> create_terrain GRASS
> {
> base_terrain GRASS2
>      land_percent 100
>      number_of_clumps 10
> }
> create_terrain GRASS
> {
> base_terrain GRASS2
>      land_percent 100
>      number_of_clumps 10
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The `endif` that belongs to `if TINY_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
create_land
{
terrain_type GRASS
     land_percent 100
     border_fuzziness 10
     clumping_factor 15
if TINY_MAP
     left_border 30
     right_border 30
     top_border 30
     bottom_border 30
else
     left_border 28
     right_border 28
     top_border 28
     bottom_border 28
endif

base_elevation 7
zone 16
}
```

**2.** `create_land` has no closing `}`. That one sign keeps the commands apart.

```rms
create_land
{
terrain_type DESERT
     land_percent 100
     border_fuzziness 10
     clumping_factor 15
     left_border 43
     right_border 43
     top_border 43
     bottom_border 43
base_elevation 0
     other_zone_avoidance_distance 15
zone 15
}
```

**3.** You give the size of `create_terrain WATER` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain WATER
{
base_terrain GRASS
     land_percent 100
number_of_clumps 1
     spacing_to_other_terrain_types 1
     set_avoid_player_start_areas
     set_scale_by_groups
height_limits 7 7
}
```

**4.** There is no `GASS`. The name is `GRASS`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_terrain WATER
{
base_terrain GRASS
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

### 680

> **They ask:** My conditions no longer match each other.
>
> > *[Map of 3,132 characters, whole in the lesson itself.]*

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

The piece mended:

```rms
if PH_ALPINE        set_gaia_civilization 3
elseif PH_SPRING      set_gaia_civilization 1
elseif PH_SPRING_C      set_gaia_civilization 3
elseif PH_MEDISOUTH      set_gaia_civilization 7
elseif PH_TROPHICALSOUTH  set_gaia_civilization 15
elseif PH_TROPHICALSOUTH_B  set_gaia_civilization 15
elseif PH_TROPHICALEAST    set_gaia_civilization 5
elseif PH_DESERT      set_gaia_civilization 8
elseif PH_AFRICAN      set_gaia_civilization 25
elseif PH_ASIAN       set_gaia_civilization 6
elseif PH_ASIAN_B      set_gaia_civilization 20
elseif PH_AUTUMN      set_gaia_civilization 22
elseif PH_AUTUMN_B      set_gaia_civilization 3
elseif PH_FROZEN      set_gaia_civilization 3
else
endif
```

Nothing else here troubles me. Try it in the game.

---

### 681

> **They ask:** My SHEEP never appears, and the block looks right to me.
>
> ```rms
> <OBJECTS_GENERATION>
>  #define HOVINKO
> if TINY_MAP
> create_object BOAR
> {
>      number_of_objects 4
>      set_gaia_object_only
> terrain_to_place_on DIRT3
> }
> endif
>
> if SMALL_MAP
> create_object BOAR
> {
>      number_of_objects 6
>      set_gaia_object_only
> terrain_to_place_on DIRT3
> }
> endif
>
> if MEDIUM_MAP
> create_object BOAR
> {
>      number_of_objects 8
>      set_gaia_object_only
> terrain_to_place_on DIRT3
> }
> endif
>
> if LARGE_MAP
> create_object BOAR
> {
>      number_of_objects 12
>      set_gaia_object_only
> terrain_to_place_on DIRT3
> }
> endif
>
> if HUGE_MAP
> create_object BOAR
> {
>      number_of_objects 16
>      set_gaia_object_only
> terrain_to_place_on DIRT3
> }
> endif
>
> if GIGANTIC_MAP
> create_object BOAR
> {
>      number_of_objects 16
>      set_gaia_object_only
> terrain_to_place_on DIRT3
> }
> endif
>
> create_object SHEEP
> {
>    number_of_objects 6
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    5
>    max_distance_to_players    4
> }
>
> create_object GOLD
> {
>   number_of_objects          1
>   group_placement_radius     1
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    5
>   max_distance_to_players    5
>   min_distance_group_placement  2
> }
>
> create_object STONE
> {
>   number_of_objects          1
>   group_placement_radius     1
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    5
>   max_distance_to_players    5
>   min_distance_group_placement  2
> }
> ```

**Vitruvius:** In `create_object SHEEP` the least distance, 5, is greater than the greatest, 4. The game finds no such place and lays nothing, without a word.

So it should stand:

```rms
create_object SHEEP
{
   number_of_objects 6
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    4
   max_distance_to_players    5
}
```

Nothing else here troubles me. Try it in the game.

---

### 682

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> /* =================================================================================================== */
>
> // candy for the eyes
>
> /* place shipwrecks on the tiny bits of beach that are still left over */
> create_object SHIPWRECK
> {
>   number_of_objects 9320
>   temp_min_distance_group_placement 30
>   min_distance_group_placement  1
>   terrain_to_place_on BEACH
> }
> }
> create_object SHIPWRECK2
> {
>   number_of_objects 9320
>   temp_min_distance_group_placement 30
>   min_distance_group_placement  1
>   terrain_to_place_on BEACH
> }
>
> /* and a bit of ice
> const ICE_PATCH 728
> create_object ICE_PATCH
> {
>   number_of_objects 9320
>   temp_min_distance_group_placement 6
>   terrain_to_place_on GRASS_SNOW
> }
>
> /* fish */
> create_object MARLIN1
> {
>   number_of_objects 500
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DEEP_WATER
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 15
> }
> create_object MARLIN2
> {
>   number_of_objects 500
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DEEP_WATER
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 15
> }
> create_object SALMON
> {
>   number_of_objects 9320
>   terrain_to_place_on WATER
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 10
> }
> create_object SHORE_FISH
> {
>   number_of_objects 9320
>   set_scaling_to_map_size
>   set_gaia_object_only
>   temp_min_distance_group_placement 8
> }
>
> /* birds */
> create_object HAWK
> {
>   number_of_objects 4
>   set_scaling_to_map_size
> }
>
> ´
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* candy for the eyes */
```

**2.** Count the braces at `create_object SHIPWRECK`: one is opened and two are closed.

```rms
create_object SHIPWRECK
{
  number_of_objects 9320
  temp_min_distance_group_placement 30
  min_distance_group_placement  1
  terrain_to_place_on BEACH
}
```

**3.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* and a bit of ice */
```

**4.** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

```rms
#const ICE_PATCH 728
```

I found nothing else wrong in what you sent.

---

### 683

> **They ask:** The name I defined is not known further down.
>
> ```rms
> <PLAYER_SETUP>
>   ai_info_map_type ARABIA 0 0
>
>   if CONFINED_SETUP
>     #const CONFINED_INCREASE 1.2
>   else
>     #const CONFINED_INCREASE 1
>   endif
>
> <LAND_GENERATION>
>   base_terrain CONNECTION_TERRAIN
>
>   #const SPAWN_TILES 256
>   const SPAWN_BASE 6
>
>   #const AVOIDANCE_VALUE 14
>   #const BASE_ELEVATION 0
>
>   create_land
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles SPAWN_TILES
>     base_size SPAWN_BASE
>     clumping_factor 20
>     assign_to_player 1
>     zone 1
>     other_zone_avoidance_distance AVOIDANCE_VALUE
>
>     if MAPSIZE_MINI
>       circle_radius 25 0
>     elseif MAPSIZE_TINY
>       circle_radius 26 0
>     elseif MAPSIZE_SMALL
>       circle_radius 30 0
>     elseif MAPSIZE_MEDIUM
>       circle_radius 32 0
>     elseif MAPSIZE_NORMAL
>       circle_radius 34 0
>     elseif MAPSIZE_LARGE
>       circle_radius 36 1
>     elseif MAPSIZE_HUGE
>       circle_radius 34 1
>     elseif MAPSIZE_GIANT
>       circle_radius 34 2
>     elseif MAPSIZE_MASSIVE
>       circle_radius 35 2
>     elseif MAPSIZE_ENORMOUS
>       circle_radius 35 2
>     elseif MAPSIZE_COLOSSAL
>       circle_radius 35 2
>     elseif MAPSIZE_INCREDIBLE
>       circle_radius 35 2
>     elseif MAPSIZE_MONSTROUS
>       circle_radius 35 2
>     elseif MAPSIZE_LUDICROUS
>       circle_radius 35 2
>     endif
>   }
>
>   create_land { terrain_type SPAWN_TERRAIN number_of_tiles SPAWN_TILES base_size SPAWN_BASE clumping_factor 20 assign_to_player 2 zone 2 other_zone_avoidance_distance AVOIDANCE_VALUE }
>   create_land { terrain_type SPAWN_TERRAIN number_of_tiles SPAWN_TILES base_size SPAWN_BASE clumping_factor 20 assign_to_player 3 zone 3 other_zone_avoidance_distance AVOIDANCE_VALUE }
>   create_land { terrain_type SPAWN_TERRAIN number_of_tiles SPAWN_TILES base_size SPAWN_BASE clumping_factor 20 assign_to_player 4 zone 4 other_zone_avoidance_distance AVOIDANCE_VALUE }
>   create_land { terrain_type SPAWN_TERRAIN number_of_tiles SPAWN_TILES base_size SPAWN_BASE clumping_factor 20 assign_to_player 5 zone 5 other_zone_avoidance_distance AVOIDANCE_VALUE }
>   create_land { terrain_type SPAWN_TERRAIN number_of_tiles SPAWN_TILES base_size SPAWN_BASE clumping_factor 20 assign_to_player 6 zone 6 other_zone_avoidance_distance AVOIDANCE_VALUE }
>   create_land { terrain_type SPAWN_TERRAIN number_of_tiles SPAWN_TILES base_size SPAWN_BASE clumping_factor 20 assign_to_player 7 zone 7 other_zone_avoidance_distance AVOIDANCE_VALUE }
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

Put this in its place:

```rms
#const SPAWN_BASE 6
```

Nothing else here troubles me. Try it in the game. I take for granted that `CONNECTION_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 684

> **They ask:** My map behaves oddly. Is it this part?
>
> > *[Map of 4,598 characters, whole in the lesson itself.]*

**Vitruvius:** I find no fault in it: every one of the 28 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `BASE_TERRAIN`, `BASE_EDGE`, `MIDDLE_EDGE` are defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 685

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <OBJECTS_GENERATION>
> if B1 create_object BARRACKS
> elseif A1 create_object ARCHERY_RANGE
> elseif S1 create_object STABLE
> elseif M1 create_object MONASTERY
> endif
> {
>   set_gaia_object_only
>   place_on_specific_land_id 1
>   min_distance_to_players 5
>   find_closest
>   actor_area 20
>   actor_area_radius 3
> }
>
> if B2 create_object BARRACKS
> elseif A2 create_object ARCHERY_RANGE
> elseif S2 create_object STABLE
> elseif M2 create_object MONASTERY
> endif
> {
>   set_gaia_object_only
>   place_on_specific_land_id 1
>   min_distance_to_players 5
>   find_closest
>   actor_area 21
>   actor_area_radius 3
> }
>
> if B3 create_object BARRACKS
> elseif A3 create_object ARCHERY_RANGE
> elseif S3 create_object STABLE
> elseif M3 create_object MONASTERY
> endif
> {
>   set_gaia_object_only
>   place_on_specific_land_id 1
>   min_distance_to_players 5
>   find_closest
>   actor_area 22
>   actor_area_radius 3
> }
>
> if B4 create_object BARRACKS
> elseif A4 create_object ARCHERY_RANGE
> elseif S4 create_object STABLE
> elseif M4 create_object MONASTERY
> endif
> {
>   set_gaia_object_only
>   place_on_specific_land_id 1
>   min_distance_to_players 5
>   find_closest
>   actor_area 23
>   actor_area_radius 3
> }
> /*
> create_object NEW_TRADE_WORKSHOP {
>   set_gaia_object_only
>   place_on_specific_land_id 1
>   min_distance_to_players 5
>   find_closest
>   number_of_objects 4
>   temp_min_distance_group_placement 4
>   avoid_actor_area 20
>   avoid_actor_area 21
>   avoid_actor_area 22
>   avoid_actor_area 23
> }
> */
>
> /*
> create_object NEW_TRADE_WORKSHOP {
>   set_gaia_object_only
>   place_on_specific_land_id 1
>   max_distance_to_players 0
> }
> */
>
> create_object SKIRMISHER {
>   set_gaia_object_only
>   set_gaia_unconvertible
>   place_on_specific_land_id 1
>   min_distance_to_players 3
>   find_closest
>   number_of_objects rnd(7, 10)
>   temp_min_distance_group_placement 1
> }
>
> /* center done */
>
> create_object VILLAGER_HUNTER_M {
>   set_place_for_every_player
>   terrain_to_place_on WET_SAND
>   max_distance_to_players 0
>   second_object OUTPOST
> }
> create_object VILLAGER_HUNTER_F  {
>   set_place_for_every_player
>   terrain_to_place_on SNOW
>   max_distance_to_players 0
>   second_object OUTPOST
> }
> /* maybe only include this for AI players */
> create_object SCYTHIAN_SCOUT {
>   set_place_for_every_player
>   max_distance_to_players 1
> }
>
> /* outside towns */
> create_object CASTLE {
>   place_on_specific_land_id 2
>   find_closest
>   max_distance_to_players 8
>   set_gaia_object_only
>   actor_area 1020
>   actor_area_radius 20
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(7, 10)` falls in two. Write it in one piece: `rnd(7,10)`.

Put this in its place:

```rms
create_object SKIRMISHER {
  set_gaia_object_only
  set_gaia_unconvertible
  place_on_specific_land_id 1
  min_distance_to_players 3
  find_closest
  number_of_objects rnd(7,10)
  temp_min_distance_group_placement 1
}
```

I have read it, not played it: generate it once and look. I take for granted that `WET_SAND` is defined in a part you did not send.

---

### 686

> **They ask:** The groups do not lie as I want them.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD {
>   terrain_to_place_on DESERT
>   number_of_objects 6
>   number_of_groups 999
>   set_tight_grouping
>   temp_min_distance_group_placement 24
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   }
>
> create_object STONE {
>   terrain_to_place_on GRASS
>   number_of_objects 2
>   number_of_groups 999
>   set_tight grouping
>   temp_min_distance_group_placement 26
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   }
>
> create_object STONE {
>   terrain_to_place_on DESERT
>   number_of_objects 5
>   number_of_groups 999
>   set_tight_grouping
>   temp_min_distance_group_placement 26
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   }
>
> create_object BOAR {
>   terrain_to_place_on GRASS
>   number_of_groups 999
>   temp_min_distance_group_placement 19
>   min_distance_group_placement 1
>   }
> ```

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

The piece mended:

```rms
create_object STONE {
  terrain_to_place_on GRASS
  number_of_objects 2
  number_of_groups 999
  set_tight_grouping
  temp_min_distance_group_placement 26
  min_distance_group_placement 3
  avoid_forest_zone 2
  }
```

I found nothing else wrong in what you sent.

---

### 687

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <LAND_GENERATION>
> create_land {
>   terrain_type GRASS
>   land_percent 30
>   base_size
>   land_position 60 95
>   left_border 50
>   top_border 80
>   border_fuzziness 10
>   clumping_factor 10
>   zone 2
>   other_zone_avoidance_distance 6
> }
> create_land {
>   terrain_type GRASS
>   land_percent 300
>   base_size 4
>   land_position 95 60
>   left_border 80
>   top_border 50
>   border_fuzziness 10
>   clumping_factor 10
>   zone 2
>   other_zone_avoidance_distance 6
> }
>
> /* the connection*/
> create_land {
>   terrain_type SHALLOW
>   land_percent 100
>   base_size 1
>   land_position 95 35
>   left_border 95
>   bottom_border 33
>   border_fuzziness 10
>   clumping_factor 10
>   zone 2
>   other_zone_avoidance_distance 0
> }
> create_land {
>   terrain_type SHALLOW
>   land_percent 100
>   base_size 1
>   land_position 55 95
>   top_border 95
>   right_border 33
>   border_fuzziness 10
>   clumping_factor 10
>   zone 2
> }
> other_zone_avoidance_distance 0
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The value after `base_size` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 4 is my choice and not my knowledge.

```rms
create_land {
  terrain_type GRASS
  land_percent 30
  base_size 4
  land_position 60 95
  left_border 50
  top_border 80
  border_fuzziness 10
  clumping_factor 10
  zone 2
  other_zone_avoidance_distance 6
}
```

**2.** `land_percent 300` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 30; look whether that is what you wanted.

```rms
create_land {
  terrain_type GRASS
  land_percent 30
  base_size 4
  land_position 95 60
  left_border 80
  top_border 50
  border_fuzziness 10
  clumping_factor 10
  zone 2
  other_zone_avoidance_distance 6
}
```

**3.** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

```rms
/* the connection */
```

**4.** `other_zone_avoidance_distance 0` stands below the `}` of `create_land`, outside every block, and there it means nothing. It belongs inside.

```rms
create_land {
  terrain_type SHALLOW
  land_percent 100
  base_size 1
  land_position 55 95
  top_border 95
  right_border 33
  border_fuzziness 10
  clumping_factor 10
  zone 2
  other_zone_avoidance_distance 0
}
```

I have read it, not played it: generate it once and look.

---

### 688

> **They ask:** Please find the mistake.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SIEGE_WORKSHOP
> {
>   number_of_objects 1
>   set_gaia_object_only
>   actor_area_to_place_in 952
>   min_distance_group_placement 2
> }
>
> create_object FLOWERS_1
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 952
> }
>
> create_object FLOWERS_2
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 952
> }
>
> create_object FLOWERS_3
> {
>   number_of_objects 1
>   number_of_groups 2
>   set_gaia_object_only
>   actor_area_to_place_in 952
> }
>
> create_object FIRE_TOWER
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   actor_area_to_place_in 953
>   temp_min_distance_group_placement 6
> }
>
> create_object STRANGETRADE
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 953
> }
>
> create_object MRLEGGO
> {
>   number_of_objects 6
>   number_of_groups 4
>   set_gaia_object_only
>   actor_area_to_place_in 953
>   temp_min_distance_group_placement 6
>   set_gaia_unconvertible
> }
>
> create_object MRCENTUR
> {
>   number_of_objects 2
>   number_f_groups 3
>   set_gaia_object_only
>   actor_area_to_place_in 953
>   temp_min_distance_group_placement 6
>   set_gaia_unconvertible
> }
> ```

**Vitruvius:** In `create_object MRCENTUR` the word `number_f_groups` is misspelt. It should be `number_of_groups`. There is no error message for this, so the line simply does nothing.

So it should stand:

```rms
create_object MRCENTUR
{
  number_of_objects 2
  number_of_groups 3
  set_gaia_object_only
  actor_area_to_place_in 953
  temp_min_distance_group_placement 6
  set_gaia_unconvertible
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `STRANGETRADE`, `MRLEGGO`, `MRCENTUR` are defined in a part you did not send.

---

### 689

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type        LAYER_E
>   land_percent                     100
>   base_size                        2
>   top_border    32
>   bottom_border    32
>   left_border    32
>   right_border    32
>   zone 1
>   base_elevation 6
> }
>
> create_land
> {
>   terrain_type        LAYER_E
>   land_percent                     100
>   base_size                        2
>   top_border    32
>   bottom_border    32
>   left_border    32
>   right_border    32
>   zone 1
>   base_elevation 6
> }
>
> create_land
> {
>   terrain_type        LAYER_E
>   land_percent                     100
>   base_size                        2
>   top_border    32
>   bottom_border    32
>   left_border    32
>   right_border    32
>   zone 1
>   Base_Elevation 6
> }
> ```

**Vitruvius:** Wrong:

```rms
Base_Elevation 6
```

Right:

```rms
base_elevation 6
```

`Base_Elevation` has capitals, and this language tells large letters from small ones. Commands are written small: `base_elevation`.

---

### 690

> **They ask:** I deleted something by accident, and I do not know what.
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
>
>    create_terrain GRASS
> {
>   base_terrain                   ROAD
>   number_of_clumps               100
>   land_percent                   100
> }
> ```

**Vitruvius:** A `}` has been lost at the end of `create_terrain GRASS`. Every `{` needs its partner, and here the next command begins while the block is still open.

The piece mended:

```rms
create_terrain GRASS
{
  base_terrain                   ROAD
  number_of_clumps               100
  land_percent                   100
}
```

The rest of the piece is sound. The game has the last word.

---

### 691

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
> if DESERT_MAP
>    create_terrain DESERT
> {
>   number_of_objects 5
>   base_terrain                   DIRT
>   number_of_clumps               16
>   spacing_to_other_terrain_types 0
>   land_percent                   10
>   set_scale_by_size
> }
> else
> create_terrain DIRT
> {
>   base_terrain                   GRASS3
>   number_of_clumps               26
>   spacing_to_other_terrain_types 1
>   land_percent                   9
>   number_of_tiles 200
>   set_scale_by_size
> }
> endif
>
> if DESERT_MAP
> create_terrain FOREST
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> else
> create_terrain PALM_DESERT
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** In `create_terrain DESERT` stands `number_of_objects 5`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain DESERT
{
  base_terrain                   DIRT
  number_of_clumps               16
  spacing_to_other_terrain_types 0
  land_percent                   10
  set_scale_by_size
}
```

**2.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain DIRT` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain DIRT
{
  base_terrain                   GRASS3
  number_of_clumps               26
  spacing_to_other_terrain_types 1
  land_percent                   9
  set_scale_by_size
}
```

**3.** The `endif` that belongs to `if DESERT_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
if DESERT_MAP
create_terrain FOREST
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 3
  land_percent                   1
  number_of_clumps               3
  set_avoid_player_start_areas
  set_scale_by_groups
}
else
create_terrain PALM_DESERT
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 3
  land_percent                   1
  number_of_clumps               3
  set_avoid_player_start_areas
  set_scale_by_groups
}
endif
```

The rest is in order.

---

### 692

> **They ask:** Please find the mistake.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SALT_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain SALT_TERRAIN
>     land_percent 1000
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain TERRAIN_SHALLOWS
>   {
>     base_terrain SALT_TERRAIN
>     number_of_tiles 180
>     number_of_clumps 180
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain TERRAIN_SHALLOWS
>   {
>     base_terrain SALT_TERRAIN
>     number_of_tiles 180
>     number_of_clumps 180
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain FIRST_TRANSITION
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>     beach_terrain BEACH_TERRAIN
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
>   create_terrain FIRST_TRANSITION
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>   }
> ```

**Vitruvius:** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

So it should stand:

```rms
create_terrain BASE_TERRAIN
{
  base_terrain SALT_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `SALT_TERRAIN`, `BASE_TERRAIN`, `TERRAIN_SHALLOWS`, `BEACH_TERRAIN`, `FIRST_TRANSITION` are defined in a part you did not send.

---

### 693

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <OBJECTS_GENERATION>
> if SY_PILGRIMS
>
> /* PLAYER START OBJECTS */
>
> create_object TRANSPORT_SHIP
> {
>   number_of_objects             1
>   set_place_for_every_player
>   min_distance_to_players  12
>   max_distance_to_players  14
>   terrain_to_place_on    WATER
> }
>
> create_object LUMBER_CAMP
> {
>   set_place_for_every_player
>   group_placement_radius     20
>   min_distance_to_players    0
>   max_distance_to_players    4
>   terrain_to_place_on    GRASS3
> }
>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   min_distance_to_players       2
>   max_distance_to_players       6
>   terrain_to_place_on    GRASS3
> }
>
> create_object VILLAGER
> {
>   number_of_objects    7
>   set_place_for_every_player
>   min_distance_to_players       2
>   max_distance_to_players       6
>   terrain_to_place_on    GRASS3
>  }
>
> /* SPECIAL STUFF FOR REGICIDE */
>
> if REGICIDE
> create_object KING
> {
>   set_place_for_every_player
>   min_distance_to_players       2
>   max_distance_to_players       6
> }
> endif
> endif
> ```

**Vitruvius:** This piece is sound: every one of the 5 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 694

> **They ask:** Is my comment style correct?
>
> ```rms
> <TERRAIN_GENERATION>
> // PRIMARY PATCH
>
>    create_terrain LAYER_B
> {
> if PH_FROZEN
>   base_terrain         LAYER_C
> else
>   base_terrain         LAYER_A
> endif
>   number_of_clumps               16
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
>
>    create_terrain DLC_ROCK
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
>   land_percent                   100
>   set_scale_by_size
> }
>
> if PH_FROZEN
>   create_terrain   LAYER_C
> else
>   create_terrain   LAYER_A
> endif
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   set_scale_by_size
> terrain_mask 1
> }
> ```

**Vitruvius:** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

The piece mended:

```rms
/* PRIMARY PATCH */
```

Everything else may stay as it is. Generate the map and see.

---

### 695

> **They ask:** Just show me the faulty line and its cure.
>
> > *[Map of 3,797 characters, whole in the lesson itself.]*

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

### 696

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> if ISLAND_DECENT
>
> create_object GOLD
> {
>   number_of_objects        5
> if LARGE_MAP
>   number_of_groups         3
> elseif HUGE_MAP
>   number_of_groups         4
> elseif GIGANTIC_MAP
>   number_of_groups         4
> else
>   number_of_groups         2
> endif
>
>   group_placement_radius      3
>   set_tight grouping
>   set_gaia_object_only
>   min_distance_group_placement  20
>   terrain_to_place_on GRASS
> }
> elseif ISLAND_BAD
>
> create_object GOLD
> {
>   number_of_objects        3
> if LARGE_MAP
>   number_of_groups         3
> else if HUGE_MAP
>   number_of_groups         4
> elseif GIGANTIC_MAP
>   number_of_groups         4
> else
>   number_of_groups         2
> endif
>
>   group_placement_radius      3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement  20
>   terrain_to_place_on GRASS
> }
> endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object GOLD
{
  number_of_objects        5
if LARGE_MAP
  number_of_groups         3
elseif HUGE_MAP
  number_of_groups         4
elseif GIGANTIC_MAP
  number_of_groups         4
else
  number_of_groups         2
endif

  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement  20
  terrain_to_place_on GRASS
}
```

**2.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_object GOLD
{
  number_of_objects        3
if LARGE_MAP
  number_of_groups         3
elseif HUGE_MAP
  number_of_groups         4
elseif GIGANTIC_MAP
  number_of_groups         4
else
  number_of_groups         2
endif

  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement  20
  terrain_to_place_on GRASS
}
```

I found nothing else wrong in what you sent.

---

### 697

> **They ask:** I only changed a comment!
>
> ```rms
> <TERRAIN_GENERATION>
> color_correction CC_DESERT
>
> /* farm masking */
> create_terrain FARM_33% {
>   base_terrain DIRT
>   land_percent 8
>   number_of_clumps 8
>   terrain_mask 2
>   set_scale_by_groups
> }
> create_terrain FARM_67% {
>   base_terrain DIRT
>   land_percent 8
>   number_of_clumps 8
>   terrain_mask 2
>   set_scale_by_groups
> }
> create_terrain FARM_FULL {
>   base_terrain DIRT
>   land_percent 8
>   number_of_clumps 8
>   terrain_mask 2
>   set_scale_by_groups
> }
>
> create_terrain FARM_DEAD {
>   base_terrain DIRT
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 2
>   spacing_to_other_terrain_types 1
> }
>
> /* center */
> create_terrain MUD {
>   base_terrain DLC_DRYGRASS
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 2
> }
> create_terrain GRASS {
>   base_terrain MUD
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 2
>   spacing_to_other_terrain_types 1
> }
>
> /* pits
> create_terrain LAVA {
>   base_terrain DLC_DESERTGRAVEL
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
> }
>
> /* outside */
> create_terrain FARM_DEAD {
>   base_terrain DLC_CRACKED
>   land_percent 100
>   number_of_clumps 9320
>   terrain_mask 1
>   height_limits 2 3
> }
> ```

**Vitruvius:** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

Mended:

```rms
/* pits */
```

Everything else may stay as it is. Generate the map and see. I take for granted that `FARM_FULL`, `MUD`, `LAVA` are defined in a part you did not send.

---

### 698

> **They ask:** One thing on this map looks wrong, and I get no error.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAND_BASE_TILE { base_terrain GRASS_OTHER land_percent 100 number_of_clumps 9320 set_scale_by_groups }
>
> create_terrain LEAVES {
>   base_terrain LAND_BASE_TILE
>   land_percent 8
>   number_of_clumps 4
>   set_scale_by_groups
>   terrain_mask 2
> }
> create_terrain LEAES {
>   base_terrain LEAVES
>   base_layer LAND_BASE_TILE
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain UNDERBRUSH {
>   base_terrain LAND_BASE_TILE
>   land_percent 8
>   number_of_clumps 4
>   set_scale_by_groups
>   terrain_mask 2
> }
> create_terrain UNDERBRUSH {
>   base_terrain UNDERBRUSH
>   base_layer LAND_BASE_TILE
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain PRIMARY_LAND_PATCH {
>   base_terrain LAND_BASE_TILE
>   number_of_clumps 8
>   land_percent 3
>   set_scale_by_groups
>   terrain_mask 1
> }
> ```

**Vitruvius:** `LEAES` is a slip for `LEAVES`. Names must be right to the last letter, and the game gives no warning.

Put this in its place:

```rms
create_terrain LEAVES {
  base_terrain LEAVES
  base_layer LAND_BASE_TILE
  land_percent 100
  number_of_clumps 9320
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `LAND_BASE_TILE`, `PRIMARY_LAND_PATCH` are defined in a part you did not send.

---

### 699

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain SAVANNAH
> {
>   base_terrain                   GRASS3
>   land_percent       100
>   number_of_clumps               100
> }
>
> #const ACACIA_FOREST 50
>
> create_terrain ACACIA_FOREST
> {
>   base_terrain                   SAVANNAH
>   spacing_to_other_terrain_types 3
>   land_percent                   4
>   number_of_clumps
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain PALM_DESERT
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 3
>   land_percent       2
>   number_of_clumps               6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain PLM_DESERT
> {
>   base_terrain                   DIRT3
>   spacing_to_other_terrain_types 3
>   land_percent       1
>   number_of_clumps               6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 8, so change it if you meant another.

```rms
create_terrain ACACIA_FOREST
{
  base_terrain                   SAVANNAH
  spacing_to_other_terrain_types 3
  land_percent                   4
  number_of_clumps               8
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

**2.** There is no `PLM_DESERT`. The name is `PALM_DESERT`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_terrain PALM_DESERT
{
  base_terrain                   DIRT3
  spacing_to_other_terrain_types 3
  land_percent       1
  number_of_clumps               6
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `SAVANNAH` is defined in a part you did not send.

---

### 700

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <LAND_GENERATION>
> create_land { number_of_tiles 0 base_size 2 land_position 53 74 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 1 land_position 51 75 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 1 land_position 50 75 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 1 land_position 49 75 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 47 75 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 46 75 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 45 75 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 43 75 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 bas_size 2 land_position 42 75 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 41 75 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 39 74 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> ```

**Vitruvius:** In `create_land` the word `bas_size` is misspelt. It should be `base_size`. There is no error message for this, so the line simply does nothing.

Mended:

```rms
create_land { number_of_tiles 0 base_size 2 land_position 42 75 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
```

I have read it, not played it: generate it once and look.

---

### 701

> **They ask:** The players have no Town Center any more! I only gave their lands a number.
>
> > *[Map of 3,225 characters, whole in the lesson itself.]*

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

Put this in its place:

```rms
create_player_lands {
  terrain_type DIRT2
  land_percent 29
  other_zone_avoidance_distance 10
  base_size 12
}
```

The rest is in order. I take for granted that `UNDERBRRUSH_LEAVES`, `CLIFF_TERRAIN` are defined in a part you did not send.

---

### 702

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DORADO
> {
> if CAPTAINFINDECENT
>   number_of_objects 10
> elseif CAPTAINFINBAD
>   number_of_objects 4
> elseif CAPTAINFINOUCH
>   number_of_objects 2
> endif
>
>   set_scaling_to_map_size
>   Set_Gaia_Object_Only
>   max_distance_to_other_zones 5
>      min_distance_group_placement 4
> }
> create_object TUNA
> {
> if CAPTAINFINDECENT
>   number_of_objects 10
> elseif CAPTAINFINBAD
>   number_of_objects 4
> elseif CAPTAINFINOUCH
>   number_of_objects 2
> endif
>
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>      min_distance_group_placement 4
> create_object SNAPPER
> {
>   number_of_clumps 6
> if CAPTAINFINDECENT
>   number_of_objects 10
> elseif CAPTAINFINBAD
>   number_of_objects 4
> elseif CAPTAINFINOUCH
>   number_of_objects 2
> endif
>
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      min_distance_group_placement 4
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** Commands are written in small letters only. `Set_Gaia_Object_Only` is not the same word as `set_gaia_object_only`, so the game does not know it.

```rms
create_object DORADO
{
if CAPTAINFINDECENT
  number_of_objects 10
elseif CAPTAINFINBAD
  number_of_objects 4
elseif CAPTAINFINOUCH
  number_of_objects 2
endif

  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     min_distance_group_placement 4
}
```

**2.** The block of `create_object TUNA` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_object TUNA
{
if CAPTAINFINDECENT
  number_of_objects 10
elseif CAPTAINFINBAD
  number_of_objects 4
elseif CAPTAINFINOUCH
  number_of_objects 2
endif

  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
     min_distance_group_placement 4
}
```

**3.** `number_of_clumps 6` has no meaning inside `create_object`. It belongs in `create_terrain` or `create_elevation`. Here the game passes over it, so I took it out.

```rms
create_object SNAPPER
{
if CAPTAINFINDECENT
  number_of_objects 10
elseif CAPTAINFINBAD
  number_of_objects 4
elseif CAPTAINFINOUCH
  number_of_objects 2
endif

  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     min_distance_group_placement 4
}
```

The rest is in order.

---

[Next page](wounds_v1_25.md)
