# Bug and cure: real maps, broken and mended, page 27 of 35

### 768

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <LAND_GENERATION>
>   base_terrain BASE_TERRAIN
>   enable_waves 1
>
>   create_land
>   {
>     terrain_type MIDDLE_TERRAIN
>     land_percent 100
>     base_size 2
>     top_border 40
>     left_border 40
>     right_border 40
>     bottom_border 40
>     land_position 50 50
>     land_id 420
>   }
>
>   create_land
>   {
>     terrain_type MIDDLE_TERRAIN
>     land_percent 100
>     base_size 2
>     top_border 40
>     left_border 40
>     right_border 40
>     bottom_border 40
>     land_position 48 52
>   }
>
>   create_land
>   {
>     terrain_type MIDDLE_TERRAIN
>     land_percent 100
>     base_size 2
>     top_border 40
>     left_border 40
>     right_border 40
>     bottom_border 40
>     land_position 52 48
>   }
>
>   create_land
>   {
>     terrain_type MIDDLE_TERRAIN
>     land_percent 100
>     base_size 2
>     top_border 40
>     left_border 40
>     right_border 40
>     bottom_border 40
>     land_position 48 48
>   }
> }
> ```

**Vitruvius:** There is one `}` too many: the block of `create_land` is already closed when it comes.

Put this in its place:

```rms
create_land
{
  terrain_type MIDDLE_TERRAIN
  land_percent 100
  base_size 2
  top_border 40
  left_border 40
  right_border 40
  bottom_border 40
  land_position 48 48
}
```

I have read it, not played it: generate it once and look. I take for granted that `BASE_TERRAIN`, `MIDDLE_TERRAIN` are defined in a part you did not send.

---

### 769

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain        GRASS3
> {
>   base_terrain        WATER
>   land_percent        100
>   spacing_to_other_terrain_types  3
> }
>
> create_terrain        GRAS3
> {
>   base_terrain        WATER
>   land_percent        100
>   spacing_to_other_terrain_types  3
> }
>
> create_terrain        GRASS3
> {
>   base_terrain        WATER
>   land_percent        100
>   spacing_to_other_terrain_types  3
> }
>
> create_terrain        GRASS3
> {
>   base_terrain        WATER
>   land_percent        100
>   spacing_to_other_terrain_types  3
> }
>
> create_terrain        GRASS3
> {
>   base_terrain        WATER
>   land_percent        100
>   spacing_to_other_terrain_types  3
> }
>
> create_terrain        GRASS3
> {
>   base_terrain        WATER
>   land_percent        100
>   spacing_to_other_terrain_types  3
> }
>
> create_terrain        GRASS3
> {
>   base_terrain        WATER
>   land_percent        100
>   spacing_to_other_terrain_types  3
> }
>
> create_terrain        GRASS3
> {
>   base_terrain        WATER
>   land_percent        100
>   spacing_to_other_terrain_types  3
> }
>
> create_terrain PINE_FOREST
> {
> base_terrain GRASS2
> number_of_clumps               15
> land_percent 17
> spacing_to_other_terrain_types 1
> set_scale_by_groups
> }
>
> create_terrain DIRT3
> {
> base_terrain GRASS2
> number_of_clumps               6
> land_percent 3
> spacing_to_other_terrain_types 0
> set_scale_by_groups
> }
> ```

**Vitruvius:** Wrong:

```rms
create_terrain        GRAS3
```

Right:

```rms
create_terrain        GRASS3
```

`GRAS3` is a slip for `GRASS3`. Names must be right to the last letter, and the game gives no warning.

---

### 770

> **They ask:** Part of my map is only there sometimes.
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
>     elseif GIGANTIC_MAP
>       circle_radius 37 0
>     elseif LUDIKRIS_MAP
>       circle_radius 38 0
>     endif
>   }
> ```

**Vitruvius:** The `endif` that belongs to `if LARGE_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

Mended:

```rms
create_player_lands
{
  terrain_type MEADOW_TERRAIN

  if LARGE_MAP
    number_of_tiles 292
  elseif HUGE_MAP
    number_of_tiles 284
  elseif LUDIKRIS_MAP
    number_of_tiles 1024
  else
    number_of_tiles 300
  endif

  if LUDIKRIS_MAP
    base_size 12
  else
    base_size 6
  endif

  clumping_factor 15

  if LARGE_MAP
    other_zone_avoidance_distance 15
  elseif HUGE_MAP
    other_zone_avoidance_distance 14
  else
    other_zone_avoidance_distance 16
  endif

  base_elevation 4
  land_id 500
  zone 1
}
```

I found nothing else wrong in what you sent. I take for granted that `MEADOW_REVEALER`, `BASE_TERRAIN`, `MIDDLE_TERRAIN`, `MEADOW_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 771

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain DLC_JUNGLELEAVES
> {
>   terrain_to_place_on GRASS
>   base_terrain                   SNOW
>   number_of_clumps               1000
>   land_percent                   100
> }
>    create_terrain DLC_JUNGLELEAVES
> {
>   base_terrain                   SNOW
>   number_of_clumps               1000
>   land_percent                   1000
> }
>
>    create_terrain GRASS2
> {
>   base_terrain                   DLC_JUNGLEGRASS
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   rnd(2,6)
>   set_scale_by_size
> terrain_mask 1
> }
>
> create_terrain GRASS2
> {
>   base_terrain                   GRASS
>   land_percent                   100
>   number_of_clumps               100
> }
>
> /* rainforesting the bases
>
> create_terrain DLC_RAINFOREST
> {
>   base_trerain                   DIRT
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** In `create_terrain DLC_JUNGLELEAVES` stands `terrain_to_place_on GRASS`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain DLC_JUNGLELEAVES
{
  base_terrain                   SNOW
  number_of_clumps               1000
  land_percent                   100
}
```

**2.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain DLC_JUNGLELEAVES
{
  base_terrain                   SNOW
  number_of_clumps               1000
  land_percent                   100
}
```

**3.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* rainforesting the bases */
```

**4.** `base_trerain` is no command; the name is `base_terrain`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_terrain DLC_RAINFOREST
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 0
  land_percent                   100
  number_of_clumps               100
}
```

Nothing else here troubles me. Try it in the game.

---

### 772

> **They ask:** The name I defined is not known further down.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_A
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain WATER
> {
> base_terrain LAYER_A
> number_of_clumps 25
> spacing_to_other_terrain_types 2
> land_percent 2
> }
>
> create_terrain WOODIES
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 5
>   land_percent                   18
>   number_of_clumps               70
> set_avoid_player_start_areas
> }
>
> if PH_TROPHICALSOUTH
> #const CRACKEDIT 40
> elseif PH_TROPHICALEAST
> #const CRACKEDIT 40
> elseif PH_ASIAN
> #const CRACKEDIT 40
> elseif PH_FROZEN
> #const 40 CRACKEDIT
> elseif PH_SPRING
> #const CRACKEDIT 40
> elseif PH_AUTUMN
> #const CRACKEDIT 40
> else
> #const CRACKEDIT 45
> endif
>
> create_terrain CRACKEDIT
> {
>   base_terrain                   DIRT2
>   spacing_to_other_terrain_types 0
> land_percent 100
> number_of_clumps               1000
> /*
> height_limits 1 6
> */
> }
>
> create_terrain CRACKEDIT
> {
>   base_terrain                   DIRT2
>   spacing_to_other_terrain_types 0
> land_percent 100
> number_of_clumps               1000
> /*
> height_limits 1 6
> */
> }
>
> #define WMASK_VODA
> #include_drs F_WaterMasking.inc
> ```

**Vitruvius:** Name and number have changed places. First comes the name: `#const CRACKEDIT 40`.

So it should stand:

```rms
#const CRACKEDIT 40
```

The rest is in order.

---

### 773

> **They ask:** Please check this before I share the map.
>
> ```rms
> <OBJECTS_GENERATION>
> /* gold and stone mine objects */
>
> create_object GOLD
> {
>   number_of_objects 16
>   number_of_groups 250
>   group_variance 4
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DIRT
>   temp_min_distance_group_placement 25
>   set_tight_grouping
> }
>
> create_object STONE
> {
>   number_of_objects 6
>   number_of_groups 250
>   group_variance 3
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DIRT
>   temp_min_distance_group_placement 15
>   set_tight_grouping
> }
>
> create_object WOLF
> {
>   number_of_objects 6
>   number_of_groups 250
>   group_variance 2
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DIRT
>   temp_min_distance_group_placement 25
>   group_placement_radius 4
>   set_loose_grouping
>   if RND_AVAILABLE
>     resource_delta 100
>   endif
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 3 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 774

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_DESERTGRAVEL
> {
> base_terrain DLC_MOORLAND
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_DESERTGRAVEL
> {
> base_terrain DIRT2
> land_percent 100
> spacing_to_other_terrain_types 6
> number_of_clumps 100
> }
>
> create_terrain DLC_DESERTGRAVEL
> {
> base_terrain DIRT2
> land_percent 100
> spacing_to_other_terrain_types 6
> number_of_clumps 100
> }
>
> create_terrain VODA
> {
> base_terrain DIRT2
> number_of_tiles 42
> number_of_clumps 1
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_FORESTDEAD
> {
> base_terrain DIRT2
> number_of_tiles 84
> number_of_clumps 2
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_ROADGRAVEL
> {
> base_terrain DLC_DESERTGRAVEL
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_ROADGRAVEL
> {
> base_terrain DLC_DESERTGRAVEL
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_ROADGRAVEL
> {
> base_terrain DIRT3
> land_percent 100
>   number_of_tiles 900
> spacing_to_other_terrain_types 6
> number_of_clumps 100
> }
>
> create_terrain DLC_ROADGRAVEL
> {
> base_terrain DIRT3
> land_percent 100
> spacing_to_other_terrain_types 6
> number_of_clumps 100
> }
>
> create_terrain VODA
> {
> base_terrain DIRT3
> number_of_tiles 42
> number_of_clumps 1
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_FORESTDEAD
> {
> base_terrain DIRT3
> number_of_tiles 84
> number_of_clumps 2
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_JUNGLEGRASS
> {
> base_terrain DLC_ROADGRAVEL
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_JUNGLEGRASS
> {
> base_terrain DLC_ROADGRAVEL
> land_percent 100
> number_of_clumps 100
> }
>
> create_terrain DLC_JUNGLEGRASS
> {
> base_terrain LEAVES
> land_percent 100
> spacing_to_other_terrain_types 6
> number_of_clumps 100
> }
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain DLC_ROADGRAVEL` has both. Keep one. I kept the percentage, for that grows with the size of the map.

Put this in its place:

```rms
create_terrain DLC_ROADGRAVEL
{
base_terrain DIRT3
land_percent 100
spacing_to_other_terrain_types 6
number_of_clumps 100
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `DLC_MOORLAND` is defined in a part you did not send.

---

### 775

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <OBJECTS_GENERATION>
> /* neutral stone */
> create_object STONE {
>   if TINY_MAP    number_of_objects 2
>   elseif SMALL_MAP  number_of_objects 2
>   elseif MEDIUM_MAP
>     number_of_groups 9999
>     number_of_objects 3
>     temp_min_distance_group_placement 56
>   elseif LARGE_MAP
>     number_of_groups 9999
>     number_of_objects 4
>     temp_min_distance_group_placement 56
>   elseif HUGE_MAP
>     number_of_groups 9999
>     number_of_objects 4
>     temp_min_distance_group_placement 60
>   else
>     number_of_groups 9999
>     number_of_objects 4
>     temp_min_distance_group_placement 64
>   endif
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   min_distance_to_players 36
>   set_circular_placement
>   avoid_forest_zone 2
> }
>
> create_object DLC_TIGER {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   start random
>     percent_chance 33
>       min_distance_to_players 30
>       max_distance_to_players 33
>     percent_chance 33
>       min_distance_to_players 34
>       max_distance_to_players 37
>     percent_chance 34
>       min_distance_to_players 37
>       max_distance_to_players 40
>   end_random
>   set_circular_placement
>   temp_min_distance_group_placement 15
>   avoid_forest_zone 2
> }
>
> /* scattered wolves */
> create_object DLC_TIGER {
>   number_of_groups 9999
>   set_loose_grouping
>   start_random
>     percent_chance 75  number_of_objects 1
>     percent_chance 25  number_of_objects 2
>   end_random
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 60
>   avoid_forest_zone 2
>   min_distance_to_players 40
>   set_circular_placement
> }
>
> /* scattered stragglers */
> create_object DLC_RAINTREE {
>   terrain_to_place_on GRASS
>   number_of_objects 20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
> }
>
> /* birds */
> create_object MACAW {
>   number_of_objects 6
>   set_scaling_to_map_size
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

### 776

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <LAND_GENERATION>
>   base_terrain ELEVATION_TERRAIN
>
>   create_land
>   {
>   spacing_to_other_terrain_types 3
>     terrain_type PIT_TERRAIN
>     number_of_tiles 56
>     base_size 2
>     clumping_factor 15
>     base_elevation 0
>     land_position 50 50
>     land_id 420
>   }
>
>   create_land
>   {
>     terrain_type ELEVATION_TERRAIN
>     land_percent 100
>     bases_ize 0
>     base_elevation 1
>     land_position 5 5
>   }
>
>   if MAPSIZE_MINI
>     #const BORDER_CONSTRAINT 31
>   elseif MAPSIZE_TINY
>     #const BORDER_CONSTRAINT 30
>   elseif MAPSIZE_SMALL
>     #const BORDER_CONSTRAINT 29
>   elseif MAPSIZE_MEDIUM
>     #const BORDER_CONSTRAINT 28
>   elseif MAPSIZE_NORMAL
>     #const BORDER_CONSTRAINT 27
>   elseif MAPSIZE_LARGE
>     #const BORDER_CONSTRAINT 26
>   elseif MAPSIZE_HUGE
>     #const BORDER_CONSTRAINT 25
>   elseif MAPSIZE_GIANT
>     #const BORDER_CONSTRAINT 24
>   elseif MAPSIZE_MASSIVE
>     #const BORDER_CONSTRAINT 24
>   elseif MAPSIZE_ENORMOUS
>     #const BORDER_CONSTRAINT 24
>   elseif MAPSIZE_COLOSSAL
>     #const BORDER_CONSTRAINT 23
>   elseif MAPSIZE_INCREDIBLE
>     #const BORDER_CONSTRAINT 23
>   elseif MAPSIZE_MONSTROUS
>     #const BORDER_CONSTRAINT 22
>   else if MAPSIZE_LUDICROUS
>     #const BORDER_CONSTRAINT 22
>   endif
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** In `create_land` stands `spacing_to_other_terrain_types 3`, a word for `create_terrain`. `create_land` does not know it.

```rms
create_land
{
  terrain_type PIT_TERRAIN
  number_of_tiles 56
  base_size 2
  clumping_factor 15
  base_elevation 0
  land_position 50 50
  land_id 420
}
```

**2.** In `create_land` the word `bases_ize` is misspelt. It should be `base_size`. There is no error message for this, so the line simply does nothing.

```rms
create_land
{
  terrain_type ELEVATION_TERRAIN
  land_percent 100
  base_size 0
  base_elevation 1
  land_position 5 5
}
```

**3.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
if MAPSIZE_MINI
  #const BORDER_CONSTRAINT 31
elseif MAPSIZE_TINY
  #const BORDER_CONSTRAINT 30
elseif MAPSIZE_SMALL
  #const BORDER_CONSTRAINT 29
elseif MAPSIZE_MEDIUM
  #const BORDER_CONSTRAINT 28
elseif MAPSIZE_NORMAL
  #const BORDER_CONSTRAINT 27
elseif MAPSIZE_LARGE
  #const BORDER_CONSTRAINT 26
elseif MAPSIZE_HUGE
  #const BORDER_CONSTRAINT 25
elseif MAPSIZE_GIANT
  #const BORDER_CONSTRAINT 24
elseif MAPSIZE_MASSIVE
  #const BORDER_CONSTRAINT 24
elseif MAPSIZE_ENORMOUS
  #const BORDER_CONSTRAINT 24
elseif MAPSIZE_COLOSSAL
  #const BORDER_CONSTRAINT 23
elseif MAPSIZE_INCREDIBLE
  #const BORDER_CONSTRAINT 23
elseif MAPSIZE_MONSTROUS
  #const BORDER_CONSTRAINT 22
elseif MAPSIZE_LUDICROUS
  #const BORDER_CONSTRAINT 22
endif
```

I have read it, not played it: generate it once and look. I take for granted that `ELEVATION_TERRAIN`, `PIT_TERRAIN` are defined in a part you did not send.

---

### 777

> **They ask:** Something in here is broken.
>
> ```rms
> <OBJECTS_GENERATION>
> /* Captain Fin */
>
> create_object DORADO
> {
>   number_of_objects 190
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      temp_min_distance_group_placement 10
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects rnd(24, 27)
>      set_scaling_to_map_size
>      min_distance_group_placement 5
>      set_gaia_object_only
> }
>
> /* Captain Fin end */
>
> create_object HAWK
> {
>    number_of_objects 4
> }
>
> <ELEVATION_GENERATION>
>   create_elevation        2
>   {
>     base_terrain                DIRT
>     number_of_clumps     7
>     number_of_tiles     600
>     set_scale_by_groups
>     set_scale_by_size
>   }
>
>   create_elevation        3
>   {
>     base_terrain                DESERT
>     number_of_clumps     7
>     number_of_tiles     600
>     set_scale_by_groups
>     set_scale_by_size
>   }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(24, 27)` falls in two. Write it in one piece: `rnd(24,27)`.

So it should stand:

```rms
create_object SHORE_FISH
{
  number_of_objects rnd(24,27)
     set_scaling_to_map_size
     min_distance_group_placement 5
     set_gaia_object_only
}
```

The rest of the piece is sound. The game has the last word.

---

### 778

> **They ask:** Are my chances right?
>
> ```rms
> <LAND_GENERATION>
>   base_terrain WATER_SHALLOW
>
>   start_random
>     percent_chance 55 #define EAST_GENERATION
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

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

Here it is as it should be:

```rms
start_random
  percent_chance 25 #define EAST_GENERATION
  percent_chance 25 #define SOUTH_GENERATION
  percent_chance 25 #define WEST_GENERATION
  percent_chance 25 #define NORTH_GENERATION
end_random
```

I have read it, not played it: generate it once and look. I take for granted that `BASE_TERRAIN` is defined in a part you did not send.

---

### 779

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain TRANSITION_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
> }
> set_scale_by_groups
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
> }
>
>   create_terrain TRANSITION_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 160
>     number_of_clumps 64
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 1000
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>   }
>
>   create_terrain TRANSITION_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 80
>     number_of_clumps 64
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain TRANSITION_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     number_of_tiles 40
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain TRANSITION_TERRAIN
>     number_of_tiles 128
>     number_of_clumps 24
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>     height_limits 1 1
>     set_flat_terrain_only
>     terrain_mask 2
>   }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** The block of `create_terrain BASE_TERRAIN` is closed one line too early, and `set_scale_by_groups` is left outside. A setting counts only between the braces.

```rms
create_terrain BASE_TERRAIN
{
  base_terrain PLACEHOLDER_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

**2.** There is one `}` too many: the block of `create_terrain PLACEHOLDER_TERRAIN` is already closed when it comes.

```rms
create_terrain PLACEHOLDER_TERRAIN
{
  base_terrain BASE_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

**3.** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

```rms
create_terrain PLACEHOLDER_TERRAIN
{
  base_terrain BASE_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 3
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BASE_TERRAIN`, `TRANSITION_TERRAIN` are defined in a part you did not send.

---

### 780

> **They ask:** I want 1 to 3 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SEA_ROCKS_2
> {
> number_of_objects 1
> number_of_groups 9999
> set_gaia_object_only
> temp_min_distance_group_placement 20
> min_distance_group_placement 2
> max_distance_to_other_zones 1
> avoid_actor_area 5010
> terrain_to_place_on WATER
> actor_area_to_place_in 1210
> }
> create_object ANTIQUITY_TRANSPORT_WRECK
> {
> number_of_objects 1
> number_of_groups 1
> min_distance_group_placement 3
> temp_min_distance_group_placement 40
> terrain_to_place_on BEACH
> set_scaling_to_player_number
> min_distance_to_players 20
> set_gaia_object_only
> set_facet rnd(0,8)
> }
>
> create_object ANTIQUITY_GALLEY_WRECK
> {
> number_of_objects rnd(1, 3)
> number_of_groups 1
> min_distance_group_placement 3
> temp_min_distance_group_placement 40
> terrain_to_place_on BEACH
> set_scaling_to_player_number
> min_distance_to_players 20
> set_gaia_object_only
> set_facet rnd(0,8)
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

Mended:

```rms
create_object ANTIQUITY_GALLEY_WRECK
{
number_of_objects rnd(1,3)
number_of_groups 1
min_distance_group_placement 3
temp_min_distance_group_placement 40
terrain_to_place_on BEACH
set_scaling_to_player_number
min_distance_to_players 20
set_gaia_object_only
set_facet rnd(0,8)
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `ANTIQUITY_TRANSPORT_WRECK`, `ANTIQUITY_GALLEY_WRECK` are defined in a part you did not send.

---

### 781

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <PLAYER_SETUP>
>   random_placement  /* note this is only currently valid entry */
>
> /* ****************************************************** */
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
>   land_id 7
>   terrain_type                     GRASS3
>   land_percent                     95
>   set_zone_randomly
>   base_size                        13
>   other_zone_avoidance_distance    6
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 5
>   land_percent                   30
>   number_of_clumps               30
>   set_avoid_player_start_areas
> }
>
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 5
>   land_percent                   1
>   number_of_clumps               20
>   set_avoid_player_start_areas
> }
>
> create_terrain GRASS3
> {
>   base_terrain                   JUNGLE
>   spacing_to_other_terrain_types 1
>   land_percent                   7
>   number_of_clumps               19
>   set_avoid_player_start_areas
> }
>
> create_terrain GRASS3
> {
>   base_terrain                   WATER
>   spacing_to_other_terrain_types 1
>   land_percent                   3
>   number_of_clumps               10
>   set_avoid_player_start_areas
> }
>
> create_terrain LEAVES
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 1
>   land_percent                   3
>   number_of_clumps               26
> }
>
> create_terrain LEAVES
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   number_of_clumps               40
> }
>
> create_terrain GRASS
> {
>   base_terrain                   GRASS3
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps               20
> spacing_to_other_terrain_types 1
> land_percent 15
> }
>
> /* PONDS FOR DA FISHIES */
>
> create_terrain WATER
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   number_of_clumps               4
>   set_avoid_player_start_areas
>   set_flat_terrain_only
> }
>
> create_terrain MED_WATER
> {
>   base_terrain                   WATER
>   spacing_to_other_terrain_types 1
>   land_percent                   1
>   number_of_clumps               4
>   set_avoid_player_start_areas
>   set_flat_terrain_only
> }
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

Here it is as it should be:

```rms
create_player_lands
{
  terrain_type                     GRASS3
  land_percent                     95
  set_zone_randomly
  base_size                        13
  other_zone_avoidance_distance    6
}
```

I have read it, not played it: generate it once and look.

---

### 782

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHORE_FISH {
>   number_of_objects 2
>   group_variance 1
>   set_loose_grouping
>   set_tight_grouping
>   number_of_groups 999
>   temp_min_distance_group_placement 12
>   set_gaia_object_only
>   terrain_to_place_on WATER
> }
>
> create_object GOLD {
>   number_of_objects 5
>   number_of_groups 2
>   set_scaling_to_player_number
>   set_tight grouping
>   set_gaia_object_only
>   terrain_to_place_on GRASS3
>   if TINY_MAP
>     max_distance_to_other_zones 8
>   elseif SMALL_MAP
>     max_distance_to_other_zones 10
>   elseif MEDIUM_MAP
>     max_distance_to_other_zones 12
>   elseif LARGE_MAP
>     max_distance_to_other_zones 15
>   else
>     max_distance_to_other_zones 20
>   endif
>
>   min_distance_group_placement 7
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

```rms
create_object SHORE_FISH {
  number_of_objects 2
  group_variance 1
  set_loose_grouping
  number_of_groups 999
  temp_min_distance_group_placement 12
  set_gaia_object_only
  terrain_to_place_on WATER
}
```

**2.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object GOLD {
  number_of_objects 5
  number_of_groups 2
  set_scaling_to_player_number
  set_tight_grouping
  set_gaia_object_only
  terrain_to_place_on GRASS3
  if TINY_MAP
    max_distance_to_other_zones 8
  elseif SMALL_MAP
    max_distance_to_other_zones 10
  elseif MEDIUM_MAP
    max_distance_to_other_zones 12
  elseif LARGE_MAP
    max_distance_to_other_zones 15
  else
    max_distance_to_other_zones 20
  endif

  min_distance_group_placement 7
}
```

The rest of the piece is sound. The game has the last word.

---

### 783

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS2
> {
>   base_terrain                   DLC_DRYGRASS
>   land_percent                   6
>   number_of_clumps               1000
> spacing_to_other_terrain_types 3
> terrain_mask 1
> }
>
> create_terrain DIRT
> {
>   base_terrain                   DLC_DRYGRASS
>   land_percent                   6
>   number_of_clumps               1000
> spacing_to_other_terrain_types 2
> terrain_mask 1
> }
>
> create_terrain SNOW
> {
>   base_terrain                   DIRT2
>   land_percent                   2
>   number_of_clumps               20
> }
>
> create_terrain GRASS3
> {
>   base_terrain                   DIRT2
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DLC_DRYGRASS
> {
>   base_terrain                   ROAD
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain GRASS3
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DLC_FORESTDEAD
> {
>   base_terrain                   SNOW
>   land_percent                   1
>   number_of_clumps               60
> Spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> }
> ```

**Vitruvius:** Commands are written in small letters only. `Spacing_to_other_terrain_types` is not the same word as `spacing_to_other_terrain_types`, so the game does not know it.

Mended:

```rms
create_terrain DLC_FORESTDEAD
{
  base_terrain                   SNOW
  land_percent                   1
  number_of_clumps               60
spacing_to_other_terrain_types 1
set_avoid_player_start_areas
}
```

The rest is in order.

---

### 784

> **They ask:** Does this hold together?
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
> endif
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

**Vitruvius:** This piece is sound: every one of the 3 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 785

> **They ask:** The players have no Town Center any more! I only gave their lands a number.
>
> ```rms
> <PLAYER_SETUP>
> random_placement
> ai_info_map_type CUSTOM 0 1 0
> behavior_version 1
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain WATER
>
> create_player_lands
> {
>   land_id 7
>   terrain_type LEAF_TYPE
>   land_percent rnd(80,100)
>   base_size 8
>   right_border 9
>   left_border 9
>   top_border 9
>   bottom_border 9
>   border_fuzziness 10
>   zone 1
>   clumping_factor 15
>   circle_radius 35 0
> }
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> /* color correction here */
> if AUTMUMN_BIOME color_correction CC_AUTUMN
> elseif JUNGLE_BIOME color_correction CC_JUNGLE
> elseif SAVANNAH_BIOME color_correction CC_DESERT
> elseif SNOWY_BIOME color_correction CC_WINTER
> endif
>
> /* fill with forests */
> create_terrain FOREST_A {
>   base_terrain LEAF_TYPE
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas
> }
>
> /* make clearnings */
> create_terrain LAND_A {
>   base_terrain FOREST_A
>   land_percent 8
>   number_of_clumps 12
>   set_scale_by_groups
>   spacing_to_other_terrain_types 6
> }
> create_terrain LAND_B {
>   base_terrain FOREST_A
>   land_percent 8
>   number_of_clumps 12
>   set_scale_by_groups
>   spacing_to_other_terrain_types 4
> }
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

So it should stand:

```rms
create_player_lands
{
  terrain_type LEAF_TYPE
  land_percent rnd(80,100)
  base_size 8
  right_border 9
  left_border 9
  top_border 9
  bottom_border 9
  border_fuzziness 10
  zone 1
  clumping_factor 15
  circle_radius 35 0
}
```

The rest is in order. I take for granted that `LEAF_TYPE`, `FOREST_A`, `LAND_A`, `LAND_B` are defined in a part you did not send.

---

### 786

> **They ask:** I deleted something by accident, and I do not know what.
>
> ```rms
> <LAND_GENERATION>
> create_land
> {
>   terrain_type MED_WATER
> land_percent 100
>   base_size 1
>   border_fuzziness 20
> clumping_factor 20
> other_zone_avoidance_distance 6
> top_border 36
> right_border 45
> bottom_border 55
> left_border 35
>   zone 431
> }
>
> create_land
> {
>   terrain_type MED_WATER
> land_percent 100
>   base_size 1
>   border_fuzziness 20
> clumping_factor 20
> other_zone_avoidance_distance 6
> top_border 45
> right_border 36
> bottom_border 35
> left_border 55
> zone 430
> }
>
> create_land
> {
>   terrain_type SAVANNAH
>   land_percent 100
>   base_size 12
>   border_fuzziness 20
>   clumping_factor 20
>   right_border 90
>   bottom_border 61
>   zone 449
>   other_zone_avoidance_distance 6
>   land_id 557
> }
>
> create_land
> {
>   terrain_type SAVANNAH
>   land_percent 100
>   base_size 12
>   border_fuzziness 20
>   clumping_factor 20
>   left_border 61
>   top_border 42
>   zone 450
>   other_zone_avoidance_distance 6
>   land_id 558
> ```

**Vitruvius:** A `}` has been lost at the end of `create_land`. Every `{` needs its partner, and here the next command begins while the block is still open.

Mended:

```rms
create_land
{
  terrain_type SAVANNAH
  land_percent 100
  base_size 12
  border_fuzziness 20
  clumping_factor 20
  left_border 61
  top_border 42
  zone 450
  other_zone_avoidance_distance 6
  land_id 558
}
```

I have read it, not played it: generate it once and look. I take for granted that `SAVANNAH` is defined in a part you did not send.

---

### 787

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
>   land_id 3
>   terrain_type                     DLC_BEACH2
>   land_percent                     100
>   base_size                        15
>   border_fuzziness                 20
>   other_zone_avoidance_distance    14
>   circle_radius 60 0
> }
>
> create_land
> {
>   terrain_type                    DLC_DESERTGRAVEL /* DLC_BEACH4 */
>   /* land_percent 100*/
>   number_of_tiles 12
>   land_position 50 50
>   base_size                        0
>   zone 98
>   other_zone_avoidance_distance 0
> }
>
> create_land
> {
>   terrain_type                    DLC_DRYGRASS // DLC_BEACH4
>   land_percent 100
>   base_size                        1
>   bottom_border  39
>   top_border     39
>   left_border    39
>   right_border   39
>   zone 98
>   other_zone_avoidance_distance 0
> }
>
> create_land
> {
>   terrain_type                     SUPERMUD
>   number_of_tiles       120
>   base_size                        3
>   land_position        rnd(35,37) rnd(63,65)
>   other_zone_avoidance_distance    3
>   zone            4
> }
>
> create_land
> {
>   terrain_type                     SUPERMUD
>   number_of_tiles       120
>   base_size
>   land_position        rnd(35,37) rnd(35,37)
>   other_zone_avoidance_distance    3
>   zone            5
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
  terrain_type                     DLC_BEACH2
  land_percent                     100
  base_size                        15
  border_fuzziness                 20
  other_zone_avoidance_distance    14
  circle_radius 60 0
}
```

**2.** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

```rms
/* land_percent 100 */
```

**3.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* DLC_BEACH4 */
```

**4.** The value after `base_size` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 3 is my choice and not my knowledge.

```rms
create_land
{
  terrain_type                     SUPERMUD
  number_of_tiles       120
  base_size                        3
  land_position        rnd(35,37) rnd(35,37)
  other_zone_avoidance_distance    3
  zone            5
}
```

The rest is in order. I take for granted that `SUPERMUD` is defined in a part you did not send.

---

### 788

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_BAOBABFOREST
> {
> base_terrain ROAD2
> number_of_tiles 80
> number_of_clumps 1
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_ACACIAFOREST
> {
> base_terrain DLC_DESERTGRAVEL
> number_of_tiles 180
> number_of_clumps 3
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_BAOBABFOREST
> {
> base_terrain DLC_DESERTGRAVEL
> number_of_tiles 80
> number_of_clumps 1
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_ACACIAFOREST
> {
> base_terrain GRASS
> number_of_tiles 180
> number_of_clumps 3
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_BAOBABFOREST
> {
> base_terrain GRASS
> number_of_tiles 80
> number_of_clumps 1
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_ACACIAFOREST
> {
> base_terrain GRASS2
> number_of_tiles 180
> number_of_clumps 3
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_BAOBABFOREST
> {
> base_terrain GRASS2
> number_of_tiles 80
> number_of_clumps 1
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_CACIAFOREST
> {
> base_terrain GRASS3
> number_of_tiles 180
> number_of_clumps 3
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
> ```

**Vitruvius:** `DLC_CACIAFOREST` is a slip for `DLC_ACACIAFOREST`. Names must be right to the last letter, and the game gives no warning.

Here it is as it should be:

```rms
create_terrain DLC_ACACIAFOREST
{
base_terrain GRASS3
number_of_tiles 180
number_of_clumps 3
spacing_to_other_terrain_types 2
set_avoid_player_start_areas
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `DLC_BAOBABFOREST` is defined in a part you did not send.

---

### 789

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DLC_GOAT {
>   number_of_groups 9320
>   number_of_objects 2
>   set_gaia_object_only
>   temp_min_distance_group_placement 20
>   avoid_forest_zone 2
>   avoid_cliff_zone 2
> }
> create_object DLC_IBEX {
>   number_of_groups 9320
>   number_of_objects 3
>   set_gaia_object_only
>   temp_min_distance_group_placement 21
>   avoid_forest_zone 2
>   avoid_cliff_zone 2
>   terrain_to_place_on GRAVEL
> }
> create_object BOAR {
>   number_of_groups 9320
>   number_of_objects 1
>   set_gaia_object_only
>   temp_min_distance_group_placement 24
>   avoid_forest_zone 2
>   avoid_cliff_zone 2
> }
>
> /*birds */
> create_object HAWK {
>   number_of_objects 3
>   set_scaling_to_map_size
> }
> create_object FALCON {
>   number_of_objects 3
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** Wrong:

```rms
/*birds */
```

Right:

```rms
/* birds */
```

`/*` sticks to the word behind it. The game splits the script at spaces, so it does not see the mark, and reads your remark as commands.

---

### 790

> **They ask:** Everything below a comment is ignored.
>
> ```rms
> <OBJECTS_GENERATION>
> /*
> create_object FORTIFIED_PALISADE_WALL {
>   place_on_specific_land_id 2
>   number_of_objects 1000
>   set_gaia_object_only
>   set_gaia_unconvertible
>   min_distance_to_players 8
>   max_distance_to_players 8
> }
>
> create_object NEW_TRADE_WORKSHOP {
>   place_on_specific_land_id 2
>   find_closest
>   max_distance_to_players 8
>   set_gaia_object_only
> }
> create_object SIEGE_WORKSHOP {
>   place_on_specific_land_id 2
>   find_closest
>   max_distance_to_players 8
>   set_gaia_object_only
> }
> create_object HEAVY_SCORPION {
>   place_on_specific_land_id 2
>   find_closest
>   max_distance_to_players 8
>   set_gaia_object_only
>   set_gaia_unconvertible
>   avoid_forest_zone 2
> }
> create_object HALBERDIER {
>   number_of_objects 12
>   place_on_specific_land_id 2
>   find_closest
>   max_distance_to_players 8
>   set_circular_placement
>   set_gaia_object_only
>   set_gaia_unconvertible
>   temp_min_distance_group_placement 1
>   min_distance_group_placement 1
>   avoid_forest_zone 2
> }
> create_object HUNTING_WOLF {
>   number_of_objects 4
>   place_on_specific_land_id 2
>   find_closest
>   max_distance_to_players 8
>   set_circular_placement
>   set_gaia_object_only
>   set_gaia_unconvertible
>   temp_min_distance_group_placement 2
>   min_distance_group_placement 1
>   avoid_forest_zone 2
> }
> ```

**Vitruvius:** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

So it should stand:

```rms
/*
create_object FORTIFIED_PALISADE_WALL {
  place_on_specific_land_id 2
  number_of_objects 1000
  set_gaia_object_only
  set_gaia_unconvertible
  min_distance_to_players 8
  max_distance_to_players 8
}
*/
```

The rest of the piece is sound. The game has the last word. I take for granted that `NEW_TRADE_WORKSHOP` is defined in a part you did not send.

---

### 791

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SHALLOWS
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 2
>   number_of_tiles 400
>     number_of_clumps 64
>     set_scale_by_groups
>     clumping_factor -10
>     terrain_mask 1
>   }
>
>   create_terrain SHALLOWS
>   {
>     base_terrain WATER_MEDIUM
>     land_percent 2
>     number_of_clumps 64
>     set_scale_by_groups
>     clumping_factor -10
>     Terrain_Mask 1
>   }
>
>   create_terrain SHALLOWS
>   {
>     base_terrain WATER_DEEP
>     land_percent 4
>     number_of_clumps 64
>     set_scale_by_groups
>     clumping_factor -10
>     terrain_mask 1
>   }
> }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain SHALLOWS
>     land_peercent (160 * MAPSCALE_MODIFIER)
>     number_of_clumps (160 * MAPSCALE_MODIFIER)
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain SHALLOWS` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain SHALLOWS
{
  base_terrain WATER_SHALLOW
  land_percent 2
  number_of_clumps 64
  set_scale_by_groups
  clumping_factor -10
  terrain_mask 1
}
```

**2.** `Terrain_Mask` has capitals, and this language tells large letters from small ones. Commands are written small: `terrain_mask`.

```rms
create_terrain SHALLOWS
{
  base_terrain WATER_MEDIUM
  land_percent 2
  number_of_clumps 64
  set_scale_by_groups
  clumping_factor -10
  terrain_mask 1
}
```

**3.** After `create_terrain SHALLOWS` stands a second `}` that closes nothing. Take it out.

```rms
create_terrain SHALLOWS
{
  base_terrain WATER_DEEP
  land_percent 4
  number_of_clumps 64
  set_scale_by_groups
  clumping_factor -10
  terrain_mask 1
}
```

**4.** `land_peercent` is no command; the name is `land_percent`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_terrain WATER_SHALLOW
{
  base_terrain SHALLOWS
  land_percent (160 * MAPSCALE_MODIFIER)
  number_of_clumps (160 * MAPSCALE_MODIFIER)
  set_scale_by_groups
  terrain_mask 1
}
```

The rest of the piece is sound. The game has the last word.

---

### 792

> **They ask:** The lots do not fall as I expect.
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
>   start_random
>     percent_chance 63 color_correction CC_BRUMOUS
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

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

So it should stand:

```rms
start_random
  percent_chance 33 color_correction CC_BRUMOUS
  percent_chance 34 color_correction CC_EVENING
  percent_chance 33 color_correction CC_MISTY
end_random
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BASE_TERRAIN`, `SHALLOWS_SWAMP` are defined in a part you did not send.

---

### 793

> **They ask:** Does this hold together?
>
> ```rms
> <OBJECTS_GENERATION>
> if BATTLE_ROYALE
> elseif DEATH_MATCH
> elseif INFINITE_RESOURCES
> else
> create_object DLC_BEAR
> {
>   number_of_groups          999
>   set_loose_grouping
>   number_of_objects   1
>   set_gaia_object_only
>   temp_min_distance_group_placement 50
>   min_distance_to_players    40
>   avoid_actor_area 1428
> }
> endif
>
> if BATTLE_ROYALE
> elseif DEATH_MATCH
> elseif INFINITE_RESOURCES
> elseif EMPIRE_WARS
> else
> create_object DEER
> {
>    number_of_objects 3
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    19
>    max_distance_to_players    25
> }
> endif
>
> if BATTLE_ROYALE
> elseif DEATH_MATCH
> elseif INFINITE_RESOURCES
> else
>
> create_object SNOWPINETREE
> {
>   number_of_objects          30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
>   avoid_actor_area 12
>   avoid_actor_area 14
>   avoid_actor_area 149
>   avoid_actor_area 61
>   avoid_actor_area 62
>   avoid_actor_area 63
>   avoid_actor_area 65
>   avoid_actor_area 66
>   avoid_actor_area 67
>
>   avoid_forest_zone 2
>
> }
>
> endif
>
> /* CAPTAIN FIN BOSS */
>
> if INFINITE_RESOURCES
> else
>
> create_object DORADO
> {
>   number_of_objects                   6
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
>   min_distance_group_placement  4
> }
> create_object TUNA
> {
>   number_of_objects                   150
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
>   min_distance_group_placement  8
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects                   25
>   set_scaling_to_map_size
>   set_gaia_object_only
>  min_distance_group_placement  3
> }
>
> endif
>
> /* CAPTAIN FIN BOSS END */
>
> /* ****************************************************** */
>
> <ELEVATION_GENERATION>
>
> #const LAYER_D 32
>
> #define GNRELEV_HEIGHT05
> #define GNRELEV_INTENSITY_G
> #define GNRELEV_LAY_D
>
> #include_drs GeneratingElevation.inc
>
> /* ****************************************************** */
> <CLIFF_GENERATION>
> min_number_of_cliffs 5
> max_number_of_cliffs 10
> min_length_of_cliff  3
> max_length_of_cliff  7
> cliff_type           CT_SNOW
> ```

**Vitruvius:** I find no fault in it: every one of the 6 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 794

> **They ask:** Something is incomplete here.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain COASTAL_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 128
>     terrain_mask 2
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain BASE_TERRAIN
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
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps
>     spacing_to_other_terrain_types 2
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain COASTAL_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 1
>     number_of_clumps 64
>     terrain_mask 2
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
> ```

**Vitruvius:** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 512, so change it if you meant another.

The piece mended:

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain BASE_TERRAIN
  land_percent 100
  number_of_clumps 512
  spacing_to_other_terrain_types 2
  beach_terrain BEACH_TERRAIN
}
```

The rest is in order. I take for granted that `COASTAL_TERRAIN`, `BASE_TERRAIN`, `BEACH_TERRAIN` are defined in a part you did not send.

---

[Next page](wounds_v1_28.md)
