# Bug and cure: real maps, broken and mended, page 10 of 35

### 277

> **They ask:** Do capitals matter in a map script?
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   11  82  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  Base_size 5  number_of_tiles 1  land_position   12  83  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   13  84  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   13  85  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   14  86  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   15  87  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   16  87  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   17  88  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   18  89  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   19  90  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   20  91  clumping_factor 40 }
> ```

**Vitruvius:** Commands are written in small letters only. `Base_size` is not the same word as `base_size`, so the game does not know it.

Mended:

```rms
create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   12  83  clumping_factor 40 }
```

I have read it, not played it: generate it once and look.

---

### 278

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain SNOW_FOREST
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 3
>   land_percent                   2
>   number_of_tiles 200
>   number_of_clumps               8
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 1
>   land_percent                   3
>   number_of_clumps               6
>   set_scale_by_groups
> terrain_mask 2
> }
>
> create_terrain GRASS
> {
>   base_terrain                   DIRT3
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   3
>   set_scale_by_size
> terrain_mask 1
> }
>
> create_terrain LEAVES
> {
>   base_terrain                   DIRT
>   number_of_tiles    50
>   number_of_clumps               12
> terrain_mask 1
> }
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain SNOW_FOREST` has both. Keep one. I kept the percentage, for that grows with the size of the map.

Put this in its place:

```rms
create_terrain SNOW_FOREST
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 3
  land_percent                   2
  number_of_clumps               8
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Nothing else here troubles me. Try it in the game.

---

### 279

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   1  43  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   1  45  clumping_factor 40 }
> }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   1  47  clumping_factor 40 }
> create_land {  terrain_type MED_ATER  base_size 4  number_of_tiles 1  land_position   1  49  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  Number_of_tiles 1  land_position   1  51  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   1  53  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   1  55  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  lannd_position   1  57  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   1  59  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   2  60  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   2  62  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   2  64  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   2  65  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   2  67  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   3  68  clumping_factor 40 }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** After `create_land` stands a second `}` that closes nothing. Take it out.

```rms
create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   1  45  clumping_factor 40 }
```

**2.** There is no `MED_ATER`. The name is `MED_WATER`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   1  49  clumping_factor 40 }
```

**3.** `Number_of_tiles` has capitals, and this language tells large letters from small ones. Commands are written small: `number_of_tiles`.

```rms
create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   1  51  clumping_factor 40 }
```

**4.** In `create_land` the word `lannd_position` is misspelt. It should be `land_position`. There is no error message for this, so the line simply does nothing.

```rms
create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   1  57  clumping_factor 40 }
```

I have read it, not played it: generate it once and look.

---

### 280

> **They ask:** The first part works and the rest does not. Where is the break?
>
> ```rms
> <LAND_GENERATION>
> create_land {
>   terrain_type GRASS2
>   land_percent 100
>   base_size 14
>   land_position 41 85
>   top_border 50
>   right_border 50
>   bottom_border -10
>   border_fuzziness 10
>   clumping_factor 5
>   zone 2
>   other_zone_avoidance_distance 2
>   base_elevation 0
>   if 2_PLAYER_GAME
>     if T1_LEFT assign_to_player 2
>     elseif T1_RIGHT assign_to_player 1
>     endif
>   elseif 2V2_VERTICAL
>     if T1_LEFT assign_to AT_TEAM 2 0 0
>     elseif T1_RIGHT assign_to AT_TEAM 1 0 0
>     endif
>   elseif 3V3
>     if T1_LEFT assign_to AT_TEAM 2 0 0
>     elseif T1_RIGHT assign_to AT_TEAM 1 0 0
>     endif
>   elseif 4V4
>     if T1_LEFT assign_to AT_TEAM 2 0 0
>     elseif T1_RIGHT assign_to AT_TEAM 1 0 0
>     endif
>   elseif ASSIGN_LAND_6 assign_to AT_TEAM -10 0 0
>   else land_id 56
>   endif
>
> /* bottom lake */
> create_land {
>   terrain_type DLC_WATER5
>   land_percent 100
>   base_size 3
>   land_position 1 99
>   top_border 60
>   right_border 60
>   bottom_border -10
>   left_border -10
>   border_fuzziness 90
>   base_elevation 0
> }
>
> /* fill out the corners a bit more */
> create_land {
>   terrain_type DIRT3
>   land_percent 100
>   base_size 8
>   land_position 15 15
>   bottom_border 50
>   right_border 50
>   left_border -10
>   border_fuzziness 10
>   clumping_factor 5
>   zone 1
>   other_zone_avoidance_distance 2
>   base_elevation 6
>   land_id 7
>   if 4V4
>     if T1_LEFT assign_to AT_TEAM 1 0 0
>     elseif T1_RIGHT assign_to AT_TEAM 2 0 0
>     endif
>   elseif 2V2_HORIZONTAL
>     if T1_LEFT if PICK_POSITIONS_2V2 assign_to AT_COLOR 3 -1 0 else assign_to AT_TEAM 1 0 0 endif
>     elseif T1_RIGHT if PICK_POSITIONS_2V2 assign_to AT_COLOR 4 -1 0 else assign_to AT_TEAM 2 0 0 endif
>     endif
>   elseif ASSIGN_LAND_7 assign_to AT_TEAM -10 0 0
>   else land_id 3478
>   endif
> }
> create_land {
>   terrain_type DIRT
>   land_percent 100
>   base_size 8
>   land_position 85 85
>   left_border 50
>   top_border 50
>   bottom_border -10
>   border_fuzziness 10
>   clumping_factor 5
>   zone 2
>   other_zone_avoidance_distance 2
>   base_elevation 6
>   land_id 8
>   if 4V4
>     if T1_LEFT assign_to AT_TEAM 2 0 0
>     elseif T1_RIGHT assign_to AT_TEAM 1 0 0
>     endif
>   elseif 2V2_HORIZONTAL
>     if T1_LEFT if PICK_POSITIONS_2V2 assign_to AT_COLOR 4 -1 0 else assign_to AT_TEAM 2 0 0 endif
>     elseif T1_RIGHT if PICK_POSITIONS_2V2 assign_to AT_COLOR 3 -1 0 else assign_to AT_TEAM 1 0 0 endif
>     endif
>   elseif ASSIGN_LAND_8 assign_to AT_TEAM -10 0 0
>   else land_id 3478
>   endif
> }
> ```

**Vitruvius:** A `}` has been lost at the end of `create_land`. Every `{` needs its partner, and here the next command begins while the block is still open.

Put this in its place:

```rms
create_land {
  terrain_type GRASS2
  land_percent 100
  base_size 14
  land_position 41 85
  top_border 50
  right_border 50
  bottom_border -10
  border_fuzziness 10
  clumping_factor 5
  zone 2
  other_zone_avoidance_distance 2
  base_elevation 0
  if 2_PLAYER_GAME
    if T1_LEFT assign_to_player 2
    elseif T1_RIGHT assign_to_player 1
    endif
  elseif 2V2_VERTICAL
    if T1_LEFT assign_to AT_TEAM 2 0 0
    elseif T1_RIGHT assign_to AT_TEAM 1 0 0
    endif
  elseif 3V3
    if T1_LEFT assign_to AT_TEAM 2 0 0
    elseif T1_RIGHT assign_to AT_TEAM 1 0 0
    endif
  elseif 4V4
    if T1_LEFT assign_to AT_TEAM 2 0 0
    elseif T1_RIGHT assign_to AT_TEAM 1 0 0
    endif
  elseif ASSIGN_LAND_6 assign_to AT_TEAM -10 0 0
  else land_id 56
  endif
}
```

Everything else may stay as it is. Generate the map and see.

---

### 281

> **They ask:** Please find the mistake.
>
> ```rms
> <PLAYER_SETUP>
> /* ****************************************************** */
>
>   if SY_CHAOS_PIT
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain GRASS2
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 100
>   top_border 30
>   bottom_border 30
>   right_border 30
>   left_border 30
>   base_size 3
>   base_elevation 0
> }
>
> create_elevation 7
> {
>      base_terrain GRASS2
>      number_of_clumps 30
>      number_of_tiles 100000
>      set_scale_by_groups
>      set_scale_by_size
>      spacing 3
> }
>
> <TERRAIN_GENERATION>
> create_terrain JUNGLE
> {
>   base_terrain GRASS2
>   land_percent 100
>   height_limits 6 6
> }
> create_terrain DIRT
> {
>   base_terrain GRASS2
>   land_percent 100
>   height_limits 7 7
> }
> create_terrain LEAVES
> {
>   base_terrain GRASS2
>   land_percent 4
>   number_of_clumps 16
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
> }
> create_terrain JUNGLE
> {
>   base_terrain LEAVES
>   land_percent 100
>   number_of_clumps 1000
>   set_scale_by_groups
> }
> create_terrain PALM_DESERT
> {
>   base_terrain DIRT
>   land_percent 10
>   number_of_clumps 24
>   set_scale_by_groups
>   spacing_to_other_terrain_types 5
> }
>
> endif
> ```

**Vitruvius:** `create_elevation 7` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

The piece mended:

```rms
<ELEVATION_GENERATION>
create_elevation 7
{
     base_terrain GRASS2
     number_of_clumps 30
     number_of_tiles 100000
     set_scale_by_groups
     set_scale_by_size
     spacing 3
}
```

The rest of the piece is sound. The game has the last word.

---

### 282

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_WATER5
> {
>   base_terrain                   WATER
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> #define AZUREMASKING
> #include_drs F_WaterMasking.inc
>
> create_terrain DLC_JUNGLELEAVES
> {
>   base_terrain                   DLC_JUNGLEGRASS
>   spacing_to_other_terrain_types 0
>   land_percent                   6
>   number_of_clumps               100
> }
> terrain_mask 2
>
> create_terrain GRASS2
> {
>   base_terrain                   DLC_JUNGLEGRASS
>   spacing_to_other_terrain_types 0
>   land_percent                   200
>   number_of_clumps               60
>   terrain_mask 2
> }
>
> color_correction  CC_JUNGLE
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
> #const HERDABLE_A 1142
> #const HERDABLE_B 1142
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
> #define GNR_HERDBDIST_CL
>
> #const LURABLE_A 1139
> const LURABLE_B 1139
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES
>
> /* HOME GOLD */
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
> #define GNR_EMP_CLUMPLUMBER
> #define GNR_EMP_LIMITTO5FARMS
>
> #define GNR_STARTGOLD74M
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The block of `create_terrain DLC_JUNGLELEAVES` is closed one line too early, and `terrain_mask 2` is left outside. A setting counts only between the braces.

```rms
create_terrain DLC_JUNGLELEAVES
{
  base_terrain                   DLC_JUNGLEGRASS
  spacing_to_other_terrain_types 0
  land_percent                   6
  number_of_clumps               100
  terrain_mask 2
}
```

**2.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 2. If you meant another share, write that.

```rms
create_terrain GRASS2
{
  base_terrain                   DLC_JUNGLEGRASS
  spacing_to_other_terrain_types 0
  land_percent                   2
  number_of_clumps               60
  terrain_mask 2
}
```

**3.** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

```rms
#const LURABLE_B 1139
```

Nothing else here troubles me. Try it in the game.

---

### 283

> **They ask:** Look at my numbers, please. Is one impossible?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRAVEL_DEFAULT { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 1 height_limits 3 3 terrain_mask 0 }
> create_terrain GRAVEL_DEFAULT { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 1 height_limits 3 3 terrain_mask 0 }
> create_terrain GRAVEL_DEFAULT { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 1 height_limits 3 3 terrain_mask 0 }
> create_terrain GRAVEL_DEFAULT { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 1 height_limits 3 3 terrain_mask 0 }
> create_terrain GRAVEL_DEFAULT { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 1 height_limits 3 3 terrain_mask 0 }
> create_terrain GRAVEL_DEFAULT { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 1 height_limits 3 3 terrain_mask 0 }
> create_terrain GRAVEL_DEFAULT { base_terrain DLC_ROCK land_percent 1000 spacing_to_other_terrain_types 1 height_limits 3 3 terrain_mask 0 }
> create_terrain GRAVEL_DEFAULT { base_terrain DLC_ROCK land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 1 height_limits 3 3 terrain_mask 0 }
> create_terrain GRAVEL_DEFAULT { base_terrain DLC_ROCK land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 1 height_limits 3 3 terrain_mask 0 }
> ```

**Vitruvius:** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

Put this in its place:

```rms
create_terrain GRAVEL_DEFAULT { base_terrain DLC_ROCK land_percent 100 spacing_to_other_terrain_types 1 height_limits 3 3 terrain_mask 0 }
```

I found nothing else wrong in what you sent.

---

### 284

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain OUTSIDE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 5
>   }
>
>   create_terrain SECOND_TRANSITION
>   {
>     base_terrain OUTSIDE_TERRAIN
>     land_percent 3
>     number_of_clumps 40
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
>     land_percent 1
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain OUTSIDE_TERRAIN
>   {
>     base_terrain SECOND_TRANSITION
>     land_percent 1
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain OUTSIDE_FOREST
>   {
>     base_terrain OUTSIDE_TERRAIN
>     land_percent 12
>     number_of_clumps 64
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
> ```

**Vitruvius:** Nothing is broken here: every one of the 7 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `OUTSIDE_TERRAIN`, `SECOND_TRANSITION`, `BASE_TERRAIN`, `FIRST_TRANSITION`, `OUTSIDE_FOREST` are defined in a part you did not send. Whether it plays well is another question, and that one the game must answer.

---

### 285

> **They ask:** What is wrong in this part of my map?
>
> > *[Map of 3,112 characters, whole in the lesson itself.]*

**Vitruvius:** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

Put this in its place:

```rms
create_object DLC_LION {
  number_of_groups 9320
  set_loose_grouping
  start_random
    percent_chance 75  number_of_objects 1
    percent_chance 25  number_of_objects 2
  end_random
  set_gaia_object_only
  min_distance_group_placement 1
  temp_min_distance_group_placement 60
  avoid_forest_zone 2
  min_distance_to_players 40
  set_circular_placement
}
```

I have read it, not played it: generate it once and look. I take for granted that `FALCON` is defined in a part you did not send.

---

### 286

> **They ask:** Did I define this rightly?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS3
> {
> base_terrain LEAVES
> number_of_clumps 1000
> land_percent 100
> terrain_mask 2
> }
>
> create_terrain GRASS3
> {
> base_terrain LEAVES
> number_of_clumps 1000
> land_percent 100
> terrain_mask 1
> }
>
> create_terrain GRASS3
> {
> base_terrain LEAVES
> number_of_clumps 1000
> land_percent 100
> terrain_mask 2
> }
>
> create_terrain GRASS3
> {
> base_terrain LEAVES
> number_of_clumps 1000
> land_percent 100
> terrain_mask 2
> }
>
> create_terrain GRASS3
> {
> base_terrain LEAVES
> number_of_clumps 1000
> land_percent 100
> terrain_mask 2
> }
>
> create_terrain GRASS3
> {
> base_terrain LEAVES
> number_of_clumps 1000
> land_percent 100
> terrain_mask 2
> }
>
> create_terrain DLC_DRYGRASS
> {
> base_terrain GRASS2
> number_of_clumps 94
> land_percent 8
> terrain_mask 1
> }
>
> create_terrain DLC_MOORLAND
> {
> base_terrain GRASS
> number_of_clumps 94
> land_percent 4
> terrain_mask 1
> }
>
> create_terrain DLC_MOORLAND
> {
> base_terrain GRASS2
> number_of_clumps 94
> land_percent 4
> terrain_mask 1
> }
>
> create_terrain GRASS
> {
> base_terrain GRASS2
> number_of_clumps 94
> land_percent 4
> terrain_mask 1
> }
>
> create_terrain DIRT3
> {
> base_terrain DIRT2
> number_of_clumps 1000
> land_percent 100
> spacing_to_other_terrain_types 2
> }
>
> create_terrain GRASS3
> {
> base_terrain DIRT2
> number_of_clumps 100
> land_percent 100
> terrain_mask 1
> }
>
> create_terrain GRASS3
> {
> base_terrain DIRT2
> number_of_clumps 100
> land_percent 100
> terrain_mask 1
> }
>
> create_terrain DIRT3
> {
> base_terrain DIRT2
> number_of_clumps 100
> land_percent 100
> terrain_mask 2
> }
>
> create_terrain GRASS3
> {
> base_terrain ROAD2
> number_of_clumps 100
> land_percent 100
> terrain_mask 1
> }
>
> create_terrain GRASS3
> {
> base_terrain ROAD2
> number_of_clumps 100
> land_percent 100
> terrain_mask 1
> }
>
> #define WMASK_NOSEASONS
> #include_drs F_WaterMasking.inc
>
> <OBJECTS_GENERATION>
>
> #const STORK = 1028
>
> create_object STORK
> {
>   number_of_groups 999
>   number_of_objects 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
> min_distance_group_placement 35
>   max_distance_to_other_zones 20
> terrain_to_place_on BLACK
> }
> ```

**Vitruvius:** `#const` takes no `=`. Only spaces stand between the name and its number.

The piece mended:

```rms
#const STORK 1028
```

The rest is in order. I take for granted that `DLC_MOORLAND` is defined in a part you did not send.

---

### 287

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain MIDDLE_TERRAIN
>   {
>   terrain_to_place_on GRASS
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     beach_terrain BEACH_TERRAIN
>   }
>
>   if COLLAPSE
>     create_terrain COASTAL_TERRAIN
>     {
>       base_terrain MIDDLE_TERRAIN
>       land_percent 100
>       number_of_clumps 512
>       set_scale_by_groups
>       beach_terrain BEACH_TERRAIN
>     }
>
>     create_terrain COASTAL_TERRAIN
>     {
>       base_terrain MIDDLE_TERRAIN
>       land_percent 100
>       number_of_clumps 512
>       set_scale_by_groups
>       beach_terrain BEACH_TERRAIN
>     }
>
>     create_terrain COASTAL_TERRAIN
>     {
>       base_terrain MIDDLE_TERRAIN
>       land_percent 100
>       number_of_clumps 512
>       set_scale_by_groups
>       beach_terrain BEACH_TERRAIN
>     }
>
>     create_terrain COASTAL_TERRAIN
>     {
>       base_terrain MIDDLE_TERRAIN
>       land_percent 100
>       number_of_clumps 512
>       set_scale_by_groups
>       beach_terrain BEACH_TERRAIN
>     }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain COASTAL_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 2
> }
> beach_terrain BEACH_TERRAIN
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** In `create_terrain MIDDLE_TERRAIN` stands `terrain_to_place_on GRASS`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain MIDDLE_TERRAIN
{
  base_terrain PLACEHOLDER_TERRAIN_A
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  beach_terrain BEACH_TERRAIN
}
```

**2.** `if COLLAPSE` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
if COLLAPSE
  create_terrain COASTAL_TERRAIN
  {
    base_terrain MIDDLE_TERRAIN
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups
    beach_terrain BEACH_TERRAIN
  }

  create_terrain COASTAL_TERRAIN
  {
    base_terrain MIDDLE_TERRAIN
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups
    beach_terrain BEACH_TERRAIN
  }

  create_terrain COASTAL_TERRAIN
  {
    base_terrain MIDDLE_TERRAIN
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups
    beach_terrain BEACH_TERRAIN
  }

  create_terrain COASTAL_TERRAIN
  {
    base_terrain MIDDLE_TERRAIN
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups
    beach_terrain BEACH_TERRAIN
  }
endif
```

**3.** The block of `create_terrain PLACEHOLDER_TERRAIN_A` is closed one line too early, and `beach_terrain BEACH_TERRAIN` is left outside. A setting counts only between the braces.

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain COASTAL_TERRAIN
  land_percent 100
  number_of_clumps 512
  spacing_to_other_terrain_types 2
  beach_terrain BEACH_TERRAIN
}
```

The rest is in order. I take for granted that `MIDDLE_TERRAIN`, `BEACH_TERRAIN`, `COASTAL_TERRAIN` are defined in a part you did not send.

---

### 288

> **They ask:** I removed a line that looked like a title. Was that wrong?
>
> ```rms
> <LAND_GENERATION>
> create_land {
>   terrain_type WATER
>   land_percent 1
>   zone 3
>   other_zone_avoidance_distance 10
>   land_id 3
> }
> create_land {
>   terrain_type WATER
>   land_percent 1
>   zone 4
>   other_zone_avoidance_distance 10
>   land_id 4
> }
> create_land {
>   terrain_type WATER
>   land_percent 1
>   zone 5
>   other_zone_avoidance_distance 10
>   land_id 5
> }
> if TINY_MAP
> elseif SMALL_MAP
> else
>   create_land {
>     terrain_type WATER
>     land_percent 1
>     zone 6
>     other_zone_avoidance_distance 10
>     land_id 6
>   }
> endif
> if TINY_MAP
> elseif SMALL_MAP
> elseif MEDIUM_MAP
> elseif LARGE_MAP
> else
>   create_land {
>     terrain_type WATER
>     land_percent 1
>     zone 7
>     other_zone_avoidance_distance 10
>     land_id 7
>   }
> endif
> if LUDIKRIS_MAP
>   create_land {
>     terrain_type WATER
>     land_percent 1
>     zone 8
>     other_zone_avoidance_distance 10
>     land_id 8
>   }
>     create_land {
>     terrain_type WATER
>     land_percent 1
>     zone 9
>     other_zone_avoidance_distance 10
>     land_id 9
>   }
> endif
>
> /* =================================================================================================== */
>
> create_elevation 3 {
>   base_terrain LAND_A1
>   base_layer HILL_A
>   if TINY_MAP number_of_tiles 2000
>   elseif SMALL_MAP number_of_tiles 3000
>   elseif MEDIUM_MAP number_of_tiles 4000
>   elseif LARGE_MAP number_of_tiles 5712
>   elseif HUGE_MAP number_of_tiles 6854
>   elseif GIGANTIC_MAP number_of_tiles 8282
>   elseif LUDIKRIS_MAP number_of_tiles 32844
>   endif
>   number_of_clumps 12
>   set_scale_by_groups
>   enable_balanced_elevation
> }
> ```

**Vitruvius:** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 3`. Each command belongs to its section, and without the heading this one stands in the section above.

Here it is as it should be:

```rms
<ELEVATION_GENERATION>

create_elevation 3 {
  base_terrain LAND_A1
  base_layer HILL_A
  if TINY_MAP number_of_tiles 2000
  elseif SMALL_MAP number_of_tiles 3000
  elseif MEDIUM_MAP number_of_tiles 4000
  elseif LARGE_MAP number_of_tiles 5712
  elseif HUGE_MAP number_of_tiles 6854
  elseif GIGANTIC_MAP number_of_tiles 8282
  elseif LUDIKRIS_MAP number_of_tiles 32844
  endif
  number_of_clumps 12
  set_scale_by_groups
  enable_balanced_elevation
}
```

I have read it, not played it: generate it once and look. I take for granted that `LAND_A1`, `HILL_A` are defined in a part you did not send.

---

### 289

> **They ask:** Short answer: which line, and what should it be?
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
>   number_of_objects  rnd(9319, 9322)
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

**Vitruvius:** Wrong:

```rms
number_of_objects rnd(9319, 9322)
```

Right:

```rms
number_of_objects rnd(9319,9322)
```

The game splits the script at every space, so `rnd(9319, 9322)` falls in two. Write it in one piece: `rnd(9319,9322)`.

---

### 290

> **They ask:** The STONE near each town is missing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER
> {
> number_of_objects 4
> group_placement_radius 3
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 19
> max_distance_to_players 22
> }
>
> create_object BOAR
> {
> number_of_objects 1
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 15
> max_distance_to_players 20
> }
>
> create_object BOAR
> {
> number_of_objects 1
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 15
> max_distance_to_players 20
> }
>
> create_object BOAR
> {
> number_of_groups 1
> number_of_objects 2
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 33
> max_distance_to_players 38
> }
>
> create_object GOLD
> {
> number_of_objects 7
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 13
> max_distance_to_players 16
> min_distance_group_placement 8
> max_distance_to_other_zones 7
> }
>
> create_object GOLD
> {
> number_of_objects 4
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 19
> max_distance_to_players 25
> min_distance_group_placement 9
> max_distance_to_other_zones 7
> }
>
> create_object GOLD
> {
> number_of_objects 4
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 26
> max_distance_to_players 31
> min_distance_group_placement 9
> max_distance_to_other_zones 7
> }
>
> create_object STONE
> {
> number_of_objects 5
> group_placement_radius 3
> set_tight_grouping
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
> min_distance_to_players 21
> max_distance_to_players 29
> min_distance_group_placement 9
> max_distance_to_other_zones 7
> }
>
> create_object FORAGE
> {
> number_of_objects 6
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 10
> max_distance_to_players 12
> min_distance_group_placement 5
> max_distance_to_other_zones 3
> }
>
> create_object SHORE_FISH
> {
> number_of_objects 35
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 4
> min_distance_group_placement 3
> }
> ```

**Vitruvius:** For things that belong to nobody, such as STONE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

Here it is as it should be:

```rms
create_object STONE
{
number_of_objects 5
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 19
min_distance_group_placement 8
max_distance_to_other_zones 7
}
```

I found nothing else wrong in what you sent.

---

### 291

> **They ask:** More than one thing is wrong here. Mend them.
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
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    35
>    max_distance_to_players    25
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
> endif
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
>   percent_chance 80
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
>   end_random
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

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `HUNTABLE` must lie at least 35 tiles from the players and at most 25. No tile does both, so none is placed. The two numbers have changed places.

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

**3.** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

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

The rest is in order. I take for granted that `ICY_SHORE` is defined in a part you did not send.

---

### 292

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FISH_A {
>   number_of_objects 9320
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 12
> }
> create_object FISH_B {
>   number_of_objects 9320
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 8
> }
>
> /* birds
> create_object BIRD_TYPE {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

Put this in its place:

```rms
/* birds */
```

Nothing else here troubles me. Try it in the game. I take for granted that `BIRD_TYPE` is defined in a part you did not send.

---

### 293

> **They ask:** My map behaves oddly. Is it this part?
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
> /* OASES */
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

**Vitruvius:** This piece is sound: every one of the 4 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 294

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_B
> {
>   base_terrain                   LAYER_C
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain LAYER_B
> {
>   base_terrain                   LAYER_C
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain LAYER_C
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain LAYER_C
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain LAYER_C
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain LAYER_C
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> if PH_AFRICAN
>
> create_terrain DLC_CRACKED
> {
>   base_terrain                   LAYER_A
>   land_percent                   4
>   number_of_clumps               20
> spacing_to_other_terrain_types 0
> }
>
> elseif PH_AUTUMN
>
> create_terrain DLC_BOGLAND
> {
>   base_terrain                   LAYER_A
>   land_percent                   4
>   number_of_clumps               20
> spacing_to_other_terrain_types 0
> }
>
> else
>
> create_terrain MELCINA
> {
>   base_terrain                   LAYER_A
>   land_percent                   4
>   number_of_clumps               20
> spacing_to_other_terrain_types 0
> }
>
> endif
>
> create_terrain WOODIES
> {
>   base_terrain                   LAYER_C
>   land_percent                   2
>   number_of_tiles 900
>   number_of_clumps               40
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   LAYER_B
>   land_percent                   100
>   number_of_clumps               1000
> }
> ```

**Vitruvius:** You give the size of `create_terrain WOODIES` twice, once in percent and once in tiles. Only one of them may stand there.

Mended:

```rms
create_terrain WOODIES
{
  base_terrain                   LAYER_C
  land_percent                   2
  number_of_clumps               40
spacing_to_other_terrain_types 2
set_avoid_player_start_areas
}
```

I have read it, not played it: generate it once and look. I take for granted that `DLC_BOGLAND` is defined in a part you did not send.

---

### 295

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <PLAYER_SETUP>
> random_placement
>
> <LAND_GENERATION>
> base_terrain SHALLOW
>
> create_land {
>   terrain_type DEEP_WATER
>   land_percent 1
>   left_border 48
>   right_border 48
>   top_border 48
>   bottom_border 48
>   clumping_factor 100
>   border_fuzziness 100
>   other_zone_avoidance_distance 15
> }
>
> create_player_lands {
>   terrain_type GRASS
>   land_percent 55
>   base_size 9
>   if TINY_MAP
>     left_border 18
>     right_border 18
>     top_border 18
>     bottom_border 18
>   elseif SMALL_MAP
>     left_border 16
>     right_border 16
>     top_border 16
>     bottom_border 16
>   elseif MEDIUM_MAP
>     left_border 14
>     right_border 14
>     top_border 14
>     bottom_border 14
>   else if LARGE_MAP
>     left_border 11
>     right_border 11
>     top_border 11
>     bottom_border 11
>   else
>     left_border 10
>     right_border 10
>     top_border 10
>     bottom_border 10
>   endif
>   border_fuzziness 8
>   clumping_factor 10
>   other_zone_avoidance_distance 15
> }
> ```

**Vitruvius:** Wrong:

```rms
else if LARGE_MAP
```

Right:

```rms
elseif LARGE_MAP
```

`else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

---

### 296

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object ON_GRID
> {
> number_of_objects 9999
> set_place_for_every_player
> avoid_actor_area 17
> max_distance_to_players 19
> second_object SEA_WALL
> actor_area 5
> actor_area_radius 10
> terrain_to_place_on WATER
> }
>
> create_object ON_GRID
> {
> number_of_objects 9999
> set_place_for_every_player
> avoid_actor_area 17
> max_distance_to_players
> second_object SEA_WALL
> actor_area 5
> actor_area_radius 10
> terrain_to_place_on MED_WATER
> }
>
> create_object ON_GRID
> {
> number_of_objects 9999
> set_place_for_every_player
> avoid_actor_area 17
> max_distance_to_players 19
> second_object SEA_WALL
> actor_area 5
> actor_area_radius 10
> terrain_to_place_on DEP_WATER
> }
>
> create_object ON_GRID
> {
> number_of_objects 9999
> set_place_for_every_player
> avoid_actor_area 17
> max_distance_to_players 19
> second_object SEA_WALL
> actor_area 5
> actor_area_radius 10
> terrain_to_place_on BEACH
> }
>
> create_object INVISIBLE_UNIT
> {
> number_of_objects 9999
> set_place_for_every_player
> avoid_actor_area 17
> max_distance_to_players 19
> second_object DLC_FORTIFIED_PALISADE_WALL
> actor_area 5
> actor_area_radius 10
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `max_distance_to_players` stands there without its number. It needs one. Which you had, I cannot see; I wrote 19, so change it if you meant another.

```rms
create_object ON_GRID
{
number_of_objects 9999
set_place_for_every_player
avoid_actor_area 17
max_distance_to_players 19
second_object SEA_WALL
actor_area 5
actor_area_radius 10
terrain_to_place_on MED_WATER
}
```

**2.** `DEP_WATER` is a slip for `DEEP_WATER`. Names must be right to the last letter, and the game gives no warning.

```rms
create_object ON_GRID
{
number_of_objects 9999
set_place_for_every_player
avoid_actor_area 17
max_distance_to_players 19
second_object SEA_WALL
actor_area 5
actor_area_radius 10
terrain_to_place_on DEEP_WATER
}
```

**3.** The block of `create_object INVISIBLE_UNIT` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_object INVISIBLE_UNIT
{
number_of_objects 9999
set_place_for_every_player
avoid_actor_area 17
max_distance_to_players 19
second_object DLC_FORTIFIED_PALISADE_WALL
actor_area 5
actor_area_radius 10
}
```

I found nothing else wrong in what you sent. I take for granted that `ON_GRID`, `SEA_WALL`, `INVISIBLE_UNIT` are defined in a part you did not send.

---

### 297

> **They ask:** The name I defined is not known further down.
>
> ```rms
> <TERRAIN_GENERATION>
>
> #include_drs F_ColorCorrection.inc
>
> #const SAVANNAH = 41
>
> create_terrain VODA
> {
>   base_terrain                   WATER
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   SAVANNAH
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   SAVANNAH
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain WOODIES
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 3
>   land_percent                   8
>   number_of_clumps               20
> set_avoid_player_start_areas
> }
>
>    create_terrain LAYER_A
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   land_percent                   100
> }
> ```

**Vitruvius:** `#const` takes no `=`. Only spaces stand between the name and its number.

Mended:

```rms
#const SAVANNAH 41
```

The rest of the piece is sound. The game has the last word.

---

### 298

> **They ask:** It works on some settings and not on others.
>
> ```rms
> <TERRAIN_GENERATION>
> /* SECONDARY PATCH */
>
> if DESERT_MAP
> create_terrain DESERT
> {
>   base_terrain                   DIRT
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   5
>   set_scale_by_size
> }
> elseif FROZEN_MAP
> create_terrain GRASS_SNOW
> {
>   base_terrain                   SNOW
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   5
>   set_scale_by_size
> }
> else
> create_terrain GRASS3
> {
>   base_terrain                   GRASS
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> endif
>
> /* TERTIARY PATCH */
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
> elseif FROZEN_MAP
>    create_terrain DIRT
> {
>   base_terrain                   DIRT_SNOW
>   number_of_clumps               30
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> else
> create_terrain DIRT3
> {
>   base_terrain                   GRASS
>   number_of_clumps               30
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> ```

**Vitruvius:** `if DESERT_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

So it should stand:

```rms
if DESERT_MAP
   create_terrain GRASS3
{
  base_terrain                   DIRT
  number_of_clumps               30
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
elseif FROZEN_MAP
   create_terrain DIRT
{
  base_terrain                   DIRT_SNOW
  number_of_clumps               30
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
else
create_terrain DIRT3
{
  base_terrain                   GRASS
  number_of_clumps               30
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
endif
```

I have read it, not played it: generate it once and look.

---

### 299

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
> // SECONDARY FOREST
>
> if GRASS_TILE
>    create_terrain FOREST
> elseif TROPICAL_TILE
>    create_terrain JUNGLE
> elseif SNOW_TILE
>    create_terrain SNOW_FOREST
> elseif DESERT_TILE
>    create_terrain PALM_DESERT
> endif
> {
>   if GRASS_TILE
>      base_terrain                GRASS
>   elseif TROPICAL_TILE
>      base_terrain                GRASS3
>   elseif SNOW_TILE
>      base_terrain                SNOW
>   elseif DESERT_TILE
>      base_terrain                DIRT
>   endif
>
>   spacing_to_other_terrain_types 3
>
> if STANDARD_FOREST
>    land_percent                   4
> elseif HIGH_FOREST
>    land_percent                   5
> elseif EXTRA_HIGH_FOREST
>    land_percent                   6
> elseif LOW_FOREST
>    land_percent                   3
> elseif EXTRA_LOW_FOREST
>    land_percent                   2
> endif
>
> if LOW_FOREST_CLUMPS
>    number_of_clumps               3
> elseif NORMAL_FOREST_CLUMPS
>    number_of_clumps               5
> elseif HIGH_FOREST_CLUMPS
>    number_of_clumps               7
> endif
>
>   set_avoid_player_start_areas
>   set_scale_by_groups
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* SECONDARY FOREST */
```

**2.** A `}` has been lost at the end of `create_terrain PALM_DESERT endif`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_terrain PALM_DESERT
endif
{
  if GRASS_TILE
     base_terrain                GRASS
  elseif TROPICAL_TILE
     base_terrain                GRASS3
  elseif SNOW_TILE
     base_terrain                SNOW
  elseif DESERT_TILE
     base_terrain                DIRT
  endif

  spacing_to_other_terrain_types 3

if STANDARD_FOREST
   land_percent                   4
elseif HIGH_FOREST
   land_percent                   5
elseif EXTRA_HIGH_FOREST
   land_percent                   6
elseif LOW_FOREST
   land_percent                   3
elseif EXTRA_LOW_FOREST
   land_percent                   2
endif

if LOW_FOREST_CLUMPS
   number_of_clumps               3
elseif NORMAL_FOREST_CLUMPS
   number_of_clumps               5
elseif HIGH_FOREST_CLUMPS
   number_of_clumps               7
endif

  set_avoid_player_start_areas
  set_scale_by_groups
}
```

I have read it, not played it: generate it once and look.

---

### 300

> **They ask:** The script looks fine in my editor, but the game ignores most of it.
>
> > *[Map of 4,626 characters, whole in the lesson itself.]*

**Vitruvius:** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

Put this in its place:

```rms
/* DIRT 4 adjustment */
```

I have read it, not played it: generate it once and look.

---

### 301

> **They ask:** I pasted something and now the script is not read properly.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LEAVES
> {
> if FROZEN_MAP
>    base_terrain       SNOW
> else
>   base_terrain                   GRASS
> endif
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   number_of_clumps               40
> }
>
> if FROZEN_MAP
>    create_terrain GRASS_SNOW
> else
>    create_terrain GRASS3
> endif
> {
>   if FROZEN_MAP
>    base_terrain       SNOW
> else
>   base_terrain                   GRASS
> endif
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> }
>
> /* PONDS FOR DA FISHIES */
>
> if FROZEN_MAP
>    create_terrain ICE
> else
>    create_terrain WATER
> endif
> {
> if FROZEN_MAP
>    base_terrain       SNOW
> else
>   base_terrain                   GRASS
> endif
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   number_of_clumps               4
>   set_avoid_player_start_areas
>   set_flat_terrain_only
> }
> ```

**Vitruvius:** There is one `}` too many: the block of `create_terrain GRASS3 endif` is already closed when it comes.

The piece mended:

```rms
create_terrain GRASS3
endif
{
  if FROZEN_MAP
   base_terrain       SNOW
else
  base_terrain                   GRASS
endif
  number_of_clumps               24
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
```

I found nothing else wrong in what you sent.

---

### 302

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <LAND_GENERATION>
>   if GENERATE_LAND_5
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
>   if GENERATE_LAND_6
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
>   if GENERATE_LAND_7
>     create_land
>     {
>       terrain_type BASE_TERRAIN
>       number_of_tiles 0
>       base_size 0
>       land_position rnd(15,85) rnd(15,85)
>       assign_to AT_TEAM -10 0 0
>     }
>
>   if GENERATE_LAND_8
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
> <ELEVATION_GENERATION>
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     number_of_tiles (6144 * MAPSCALE_AREA)
>     number_of_clumps (32 * MAPSCALE_AREA)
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
>   create_terrain SNOW_STRONG
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>   number_of_tiles 400
>     number_of_clumps 512
>     set_scale_by_groups
>     height_limits 5 5
>   }
>
>   create_terrain SNOW_STRONG
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 1000
>     number_of_clumps 512
>     set_scale_by_groups
>     height_limits 4 5
>     terrain_mask 1
>   }
>
>   create_terrain SNOW
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 128
>     set_scale_by_groups
>     heightlimits 3 3
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The `endif` that belongs to `if GENERATE_LAND_7` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
if GENERATE_LAND_7
  create_land
  {
    terrain_type BASE_TERRAIN
    number_of_tiles 0
    base_size 0
    land_position rnd(15,85) rnd(15,85)
    assign_to AT_TEAM -10 0 0
  }
endif
```

**2.** You give the size of `create_terrain SNOW_STRONG` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain SNOW_STRONG
{
  base_terrain BASE_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  height_limits 5 5
}
```

**3.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain SNOW_STRONG
{
  base_terrain BASE_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  height_limits 4 5
  terrain_mask 1
}
```

**4.** In `create_terrain SNOW` the word `heightlimits` is misspelt. It should be `height_limits`. There is no error message for this, so the line simply does nothing.

```rms
create_terrain SNOW
{
  base_terrain BASE_TERRAIN
  land_percent 2
  number_of_clumps 128
  set_scale_by_groups
  height_limits 3 3
  terrain_mask 1
}
```

The rest is in order. I take for granted that `BASE_TERRAIN` is defined in a part you did not send.

---

### 303

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object 一号树木 { resource_delta rnd(-99,9900) number_of_objects 2 set_gaia_object_only min_distance_to_players 24 set_scaling_to_player_number min_distance_group_placement 0 avoid_forest_zone 1 }
> create_object 二号树木 { resource_delta rnd(-99,2400) number_of_objects 4 set_gaia_object_only min_distance_to_players 6 set_scaling_to_map_size min_distance_group_placement 0 avoid_forest_zone 1 }
> create_object 二号树木 { resource_delta rnd(-99,7400) number_of_objects 3 set_gaia_object_only min_distance_to_players 18 set_scaling_to_map_size min_distance_group_placement 0 avoid_forest_zone 1 }
> create_object 二号树木 { resource_delta rnd(-99,9900) number_of_objects 2 set_gaia_object_only min_distance_to_players 24 set_scaling_to_map_size min_distance_group_placement 0 avoid_forest_zone 1 }
> create_object 三号树木 { resource_delta rnd(-99,9900) number_of_objects 5 set_gaia_object_only min_distance_to_players 24 set_scaling_to_map_size min_distance_group_placement 0 avoid_forest_zone 1 }
> create_object 三号树木 { resource_delta rnd(-99,65536) number_of_objects rnd(1, 3) set_gaia_object_only min_distance_to_players 36 set_scaling_to_player_number min_distance_group_placement 0 avoid_forest_zone 1 }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

So it should stand:

```rms
create_object 三号树木 { resource_delta rnd(-99,65536) number_of_objects rnd(1,3) set_gaia_object_only min_distance_to_players 36 set_scaling_to_player_number min_distance_group_placement 0 avoid_forest_zone 1 }
```

Everything else may stay as it is. Generate the map and see.

---

[Next page](wounds_v1_11.md)
