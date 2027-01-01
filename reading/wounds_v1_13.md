# Bug and cure: real maps, broken and mended, page 13 of 35

### 359

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WOODIES
> {
>   base_terrain                   WOODIES_B
>   land_percent                   6
>   number_of_clumps               140
>   terrain_mask 2
> }
>
> /* small player forests
>
>   create_terrain WOODIES_B
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 1
>   land_percent                   200
>   number_of_clumps               18
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* gold spots */
>
>   create_terrain LAYER_E
> {
>   base_terrain                   LAYER_F
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* in case water is added later */
>
> #define WMASK_VODA
> #include_drs F_WaterMasking.inc
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* small player forests */
```

**2.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 2. If you meant another share, write that.

```rms
create_terrain WOODIES_B
{
  base_terrain                   LAYER_A
  spacing_to_other_terrain_types 1
  land_percent                   2
  number_of_clumps               18
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Nothing else here troubles me. Try it in the game.

---

### 360

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT2 {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   height_limits 1 7
> }
> create_terrain DLC_ROCK {
>   base_terrain DIRT2
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   height_limits 3 7
> }
> create_terrain DESERT {
>   base_terrain DLC_ROCK
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   height_limits 6 7
> }
>
> /* forests */
> create_terrain FOREST {
>   base_terrain GRASS
>   land_percent 10
>   number_of_clumps 30
>   set_scale_by_groups
> }
>
> create_terrain PALM_DESERT {
>   base_terrain DESERT
>   land_percent 4
>   number_of_clumps 16
>   set_scale_by_groups
> }
>
> // terrain mixing
> create_terrain GRASS2 {
>   base_terrain GRASS
>   land_percent 15
>   number_of_clumps 15
>   set_scale_by_groups
>   terrain_mask 1
> }
> ```

**Vitruvius:** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

Mended:

```rms
/* terrain mixing */
```

I found nothing else wrong in what you sent.

---

### 361

> **They ask:** There is no BOAR on my map at all.
>
> ```rms
> <OBJECTS_GENERATION>
> /* far stone */
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 28
>   max_distance_to_players 29
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   avoid_actor_area 2001
>   avoid_actor_area 2002
>   avoid_actor_area 2003
>   avoid_actor_area 2004
>   actor_area 2005
>   actor_area_radius 10
> }
>
> /* starting sheep */
> create_object SHEEP {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 6
>   set_circular_placement
> }
>
> /* other sheep */
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 20
>   set_circular_placement
>   avoid_forest_zone 2
>   min_distance_group_placement 1
> }
>
> create_object BOAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   min_distance_to_players 20
>   max_distance_to_players 16
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 6
> }
> ```

**Vitruvius:** In `create_object BOAR` the least distance, 20, is greater than the greatest, 16. The game finds no such place and lays nothing, without a word.

Mended:

```rms
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  min_distance_to_players 16
  max_distance_to_players 20
  set_circular_placement
  min_distance_group_placement 1
  temp_min_distance_group_placement 6
}
```

I found nothing else wrong in what you sent.

---

### 362

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> /* add temporary grass everywhere except the pens */
> create_terrain DLC_RCOK { base_terrain WET_ROCK land_percent 100 set_avoid_player_start_areas 25 }
> create_terrain DLC_ROCK { base_terrain WET_ROCK land_percent 100 set_avoid_player_start_areas 25 }
> create_terrain DLC_ROCK { base_terrain WET_ROCK land_percent 100 set_avoid_player_start_areas 25 }
> create_terrain DLC_ROCK { base_terrain WET_ROCK land_percent 100 set_avoid_player_start_areas 25 }
> create_terrain DLC_ROCK { base_terrain WET_ROCK land_percent 100 set_avoid_player_start_areas 25 }
> create_terrain DLC_ROCK { base_terrain WET_ROCK land_percent 100 set_avoid_player_start_areas 25 }
> create_terrain DLC_ROCK { base_terrain WET_ROCK land_percent 100 set_avoid_player_start_areas 25 }
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** There is no `DLC_RCOK`. The name is `DLC_ROCK`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_terrain DLC_ROCK { base_terrain WET_ROCK land_percent 100 set_avoid_player_start_areas 25 }
```

**2.** Count the braces at `create_terrain DLC_ROCK`: one is opened and two are closed.

```rms
create_terrain DLC_ROCK { base_terrain WET_ROCK land_percent 100 set_avoid_player_start_areas 25 }
```

The rest is in order. I take for granted that `WET_ROCK` is defined in a part you did not send.

---

### 363

> **They ask:** Tight or loose? I do not see what I get.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BIRCH_TREE {
>   place_on_specific_land_id 11
>   set_gaia_object_only
>   number_of_objects 5
>   temp_min_distance_group_placement 2
>   min_distance_to_players 2
>   avoid_actor_area 6002
>   find_closest
>   resource_delta 100
> }
>
> create_object RELIC {
>   place_on_specific_land_id 11
>   set_gaia_object_only
>   min_distance_group_placement 3
>   find_closest
> }
>
> create_object BIRCH_TREE {
>   set_gaia_object_only
>   number_of_objects 9320
>   temp_min_distance_group_placement 3
>   terrain_to_place_on DIRT3
>   layer_to_place_on LEAVES
>   resource_delta 100
> }
>
> /* player_start objects */
>
> create_object PAGAN_SHRINE {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   min_distance_to_players 8
>   find_closest
>   actor_area 901
>   actor_area_radius 7
>   avoid_forest_zone 2
> }
>
> create_object DLC_ORANGEBUSH {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_loose_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 8
>   find_closest
>   min_distance_group_placement 2
>   avoid_forest_zone 3
>   actor_area 902
>   actor_area_radius 7
>   avoid_actor_area 901
> }
>
> create_object STONE {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 8
>   find_closest
>   min_distance_group_placement 2
>   avoid_forest_zone 3
>   actor_area 903
>   actor_area_radius 7
>   avoid_actor_area 901
>   avoid_actor_area 902
> }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Put this in its place:

```rms
create_object DLC_ORANGEBUSH {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 8
  find_closest
  min_distance_group_placement 2
  avoid_forest_zone 3
  actor_area 902
  actor_area_radius 7
  avoid_actor_area 901
}
```

I found nothing else wrong in what you sent. I take for granted that `PAGAN_SHRINE` is defined in a part you did not send.

---

### 364

> **They ask:** Does this hold together?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object RANDOM_BURNED_BUILDING {
> set_scaling_to_map_size
> number_of_objects 1
> number_of_groups 25
> temp_min_distance_group_placement 5
> terrain_to_place_on DLC_ROADGRAVEL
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

**Vitruvius:** This piece is sound: every one of the 2 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `RANDOM_BURNED_BUILDING`, `FLAME1`, `HOUSE_RUBBLE3` are defined in a part you did not send. So I change nothing. I will not invent a fault to please you.

---

### 365

> **They ask:** My TREE_F never appears, and the block looks right to me.
>
> ```rms
> <OBJECTS_GENERATION>
> if TROPICAL_MAP
> create_object JAGUAR
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    30
>   max_distance_to_players    40
> }
> else
> create_object WOLF
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    30
>   max_distance_to_players    40
> }
> endif
>
> create_object TREE_F
> {
>   number_of_objects          3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    6
>   max_distance_to_players    4
> }
>
> create_object TREE_F
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    8
>   max_distance_to_players    10
> }
>
> create_object TREE_F
> {
>   number_of_objects          50
>   set_gaia_object_only
>   terrain_to_place_on  GRASS2
> }
>
> create_object GRAVE
> {
>    number_of_groups  110
>    number_of_objects 6
>    set_loose_grouping
>    set_gaia_object_only
>    terrain_to_place_on      LEAVES
>    set_scaling_to_map_size
> }
>
> create_object SKELETON
> {
>    number_of_groups  90
>    number_of_objects 6
>    set_loose_grouping
>    set_gaia_object_only
>    terrain_to_place_on      LEAVES
>    set_scaling_to_map_size
> }
>
> create_object RUINS
> {
>    number_of_objects 8
>    set_gaia_object_only
>    terrain_to_place_on      LEAVES
>    set_scaling_to_map_size
> }
>
> create_object TREE_I
> {
>    number_of_objects  140
>    set_gaia_object_only
>    terrain_to_place_on      LEAVES
>    set_scaling_to_map_size
> }
>
> create_object RELIC
> {
>    number_of_objects  8
>    set_gaia_object_only
>    terrain_to_place_on      LEAVES
>    set_scaling_to_map_size
>    min_distance_group_placement    10
> }
>
> create_object GOLD
> {
>    number_of_groups  9
>    number_of_objects  3
>    set_loose_grouping
>    set_gaia_object_only
>    terrain_to_place_on      LEAVES
>    set_scaling_to_map_size
>    min_distance_group_placement    8
> }
>
> create_object STONE
> {
>    number_of_groups  6
>    number_of_objects  3
>    set_loose_grouping
>    set_gaia_object_only
>    terrain_to_place_on      LEAVES
>    set_scaling_to_map_size
>    min_distance_group_placement    10
> }
>
> create_object SHORE_FISH
> {
>    number_of_objects  16
>    set_gaia_object_only
>    terrain_to_place_on      WATER
>    set_scaling_to_map_size
>    min_distance_group_placement    2
> }
>
> create_object SALMON
> {
>    number_of_objects  8
>    set_gaia_object_only
>    terrain_to_place_on      WATER
>    set_scaling_to_map_size
>    min_distance_group_placement    2
> }
>
> <ELEVATION_GENERATION>
>
> create_elevation                5
> {
>   base_terrain                  GRASS2
>   number_of_clumps     15
>   number_of_tiles     4000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation                3
> {
>   base_terrain                  LEAVES
>   number_of_clumps     20
>   number_of_tiles     1700
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```

**Vitruvius:** `TREE_F` must lie at least 6 tiles from the players and at most 4. No tile does both, so none is placed. The two numbers have changed places.

Here it is as it should be:

```rms
create_object TREE_F
{
  number_of_objects          3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    4
  max_distance_to_players    6
}
```

I found nothing else wrong in what you sent.

---

### 366

> **They ask:** Since my last change everyone starts with nothing.
>
> ```rms
> <LAND_GENERATION>
> base_terrain  LEAVES
>
> create_player_lands
> {
>   land_id 2
>   terrain_type        LEAVES
>   land_percent        25
>   zone          1
>   base_size        8
> }
>
> <TERRAIN_GENERATION>
>
> create_terrain WATER
> {
>   base_terrain LEAVES
>   number_of_clumps 5
>   land_percent 3
>   height_limits 0 0
>   set_flat_terrain_only
>   set_avoid_player_start_areas
>   set_scale_by_groups
>   spacing_to_other_terrain_types 1
>
> }
>
> create_terrain        GRASS3
> {
>   base_terrain        LEAVES
>   number_of_clumps      35
>   land_percent        8
>   clumping_factor      6
> }
>
> create_terrain        DIRT2
> {
>   base_terrain        LEAVES
>   number_of_clumps      35
>   land_percent        3
> }
>
> create_terrain        PINE_FOREST
> {
>   base_terrain        LEAVES
>   number_of_clumps      40
>   land_percent        5
>   set_avoid_player_start_areas
>   set_scale_by_groups
>
> }
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

Here it is as it should be:

```rms
create_player_lands
{
  terrain_type        LEAVES
  land_percent        25
  zone          1
  base_size        8
}
```

Nothing else here troubles me. Try it in the game.

---

### 367

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FORAGE
> {
>   number_of_objects 6
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 9
> }
>
> create_object OAKTREE
> {
>      number_of_objects             0
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players       3
>      max_distance_to_players       5
>      min_distance_group_placement  7
> }
>
> create_object PINETREE
> {
>      number_of_objects             0
>      set_gaia_object_only
>      set_place_for_every_player
>      min_distance_to_players       5
>      max_distance_to_players       3
>      min_distance_group_placement  7
> }
>
> create_object HAWK
> {
>      number_of_objects 4
>      set_scaling_to_map_size
>
> create_object DEER
> {
>   set_gaia_object_only
>   number_of_groups 10
>   number_of_objects 4
>   min_distance_group_placement 12
>   min_distance_to_players 14
>   terrain_to_place_on DIRT3
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `set_gaia_object_only` is missing. No player can own FORAGE, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object FORAGE
{
  number_of_objects 6
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 9
}
```

**2.** `PINETREE` must lie at least 5 tiles from the players and at most 3. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object PINETREE
{
     number_of_objects             0
     set_gaia_object_only
     set_place_for_every_player
     min_distance_to_players       3
     max_distance_to_players       5
     min_distance_group_placement  7
}
```

**3.** A `}` has been lost at the end of `create_object HAWK`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_object HAWK
{
     number_of_objects 4
     set_scaling_to_map_size
}
```

I have read it, not played it: generate it once and look.

---

### 368

> **They ask:** Please find the mistake.
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   99  51  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   99  49  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   99  47  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   99  45  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size  number_of_tiles 1  land_position   99  43  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   99  41  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   98  40  clumping_factor 40 }
> ```

**Vitruvius:** The value after `base_size` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 4 is my choice and not my knowledge.

Here it is as it should be:

```rms
create_land {  terrain_type MED_WATER  base_size 4  number_of_tiles 1  land_position   99  43  clumping_factor 40 }
```

I found nothing else wrong in what you sent.

---

### 369

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <OBJECTS_GENERATION>
>   create_object DEER
>   {
>     number_of_objects            4
>     number_of_groups            4
>     set_scaling_to_map_size
>     set_gaia_object_only
>     group_placement_radius          2
>     set_loose_grouping
>     min_distance_to_players          20
>     temp_min_distance_group_placement    34
>     min_distance_group_placement      6
>   }
>
>   create_object SHEEP
>   {
>     number_of_objects            3
>     number_of_groups            7
>     group_variance              1
>     min_distance_group_placement      6
>     set_gaia_object_only
>     set_scaling_to_map_size
>     group_placement_radius          2
>     set_loose_grouping
>     min_distance_to_players          20
>     temp_min_distance_group_placement    16
>     min_distance_group_placement      6
>   }
>
>   create_object FORAGE
>   {
>     number_of_objects            6
>     number_of_groups            7
>     group_placement_radius          3
>     set_tight_grouping
>     set_gaia_object_only
>     min_distance_to_players          20
>     temp_min_distance_group_placement    16
>     min_distance_group_placement      6
>     max_distance_to_other_zones        3
>   }
>
>   create_object RELIC
>   {
>     number_of_objects            5
>     min_distance_to_players          30
>     temp_min_distance_group_placement    25
>   }
>
>   create_object PINETREE
>   {
>     number_of_objects            30
>     set_gaia_object_only
>     set_scaling_to_map_size
>     min_distance_to_players          20
>   }
>
>   create_object TUNA
>   {
>     number_of_objects            1337
>     set_scaling_to_map_size
>     set_gaia_object_only
>     max_distance_to_other_zones        5
>     temp_min_distance_group_placement    6
>   }
>
>   create_object SHORE_FISH
>   {
>     number_of_objects            rnd(1, 3)
>     number_of_groups            1337
>     temp_min_distance_group_placement    5
>     set_gaia_object_only
>   }
>
>   create_object HAWK
>   {
>     number_of_objects            6
>     set_scaling_to_map_size
>   }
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

### 370

> **They ask:** The word is spelled right, I checked it, and still it does nothing.
>
> ```rms
> <PLAYER_SETUP>
> random_placement
>
> <LAND_GENERATION>
> base_terrain SNOW
> create_player_lands
> {
>   terrain_type GRASS_SNOW
>   zone 1
>   land_percent 100
>   base_size 10
>   border_fuzziness 15
>   if TINY_MAP
>     other_zone_avoidance_distance 10
>   elseif SMALL_MAP
>     other_zone_avoidance_distance 11
>   elseif MEDIUM_MAP
>     other_zone_avoidance_distance 12
>   elseif LARGE_MAP
>     other_zone_avoidance_distance 13
>   elseif HUGE_MAP
>     other_zone_avoidance_distance 14
>   elseif GIGANTIC_MAP
>     other_zone_avoidance_distance 15
>   endif
> }
> create_land /* middle */
> {
>   terrain_type ICE
>   land_percent 100
>   top_border 37
>   bottom_border 37
>   left_border 37
>   right_border 37
>   clumping_factor 15
>   if TINY_MAP
>     other_zone_avoidance_distance 10
>   elseif SMALL_MAP
>     other_zone_avoidance_distance 11
>   elseif MEDIUM_MAP
>     other_zone_avoidance_distance 12
>   elseif LARGE_MAP
>     other_zone_avoidance_distance 13
>   elseif HUGE_MAP
>     other_zone_avoidance_distance 14
>   elseif GIGANTIC_MAP
>     Other_Zone_Avoidance_Distance 15
>   endif
> }
> create_land /* middle */
> {
>   terrain_type ICE
>   land_percent 100
>   top_border 37
>   bottom_border 37
>   left_border 37
>   right_border 37
>   clumping_factor 15
>   if TINY_MAP
>     other_zone_avoidance_distance 10
>   elseif SMALL_MAP
>     other_zone_avoidance_distance 11
>   elseif MEDIUM_MAP
>     other_zone_avoidance_distance 12
>   elseif LARGE_MAP
>     other_zone_avoidance_distance 13
>   elseif HUGE_MAP
>     other_zone_avoidance_distance 14
>   elseif GIGANTIC_MAP
>     other_zone_avoidance_distance 15
>   endif
> }
> ```

**Vitruvius:** Commands are written in small letters only. `Other_Zone_Avoidance_Distance` is not the same word as `other_zone_avoidance_distance`, so the game does not know it.

Put this in its place:

```rms
create_land /* middle */
{
  terrain_type ICE
  land_percent 100
  top_border 37
  bottom_border 37
  left_border 37
  right_border 37
  clumping_factor 15
  if TINY_MAP
    other_zone_avoidance_distance 10
  elseif SMALL_MAP
    other_zone_avoidance_distance 11
  elseif MEDIUM_MAP
    other_zone_avoidance_distance 12
  elseif LARGE_MAP
    other_zone_avoidance_distance 13
  elseif HUGE_MAP
    other_zone_avoidance_distance 14
  elseif GIGANTIC_MAP
    other_zone_avoidance_distance 15
  endif
}
```

I found nothing else wrong in what you sent.

---

### 371

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> if TOP
> elseif BOTTOM
> else
> create_object SHEEP {
>   number_of_objects 3
>   set_loose_grouping
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   set_circular_placement
>   actor_area 7
>   actor_area_radius 2
>   terrain_to_place_on DIRT3
> }
> create_object SHEEP {
>   number_of_objects 1
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 9
>   set_circular_placement
>   actor_area_to_place_in 7
> }
> terrain_to_place_on DIRT3
> endif
>
> if TOP
> elseif MIDDLE
> else
> create_object DLC_COW {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   set_circular_placement
>   actor_area 8
>   actor_area_radius 2
>   terrain_to_place_on GRASS2
> }
> create_object DLC_COW {
>   number_of_objects 1
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 9
>   set_circular_placement
>   actor_area_to_place_in 8
>   terrain_to_place_on GRASS2
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

```rms
create_object SHEEP {
  number_of_objects 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
  actor_area 7
  actor_area_radius 2
  terrain_to_place_on DIRT3
}
```

**2.** The block of `create_object SHEEP` is closed one line too early, and `terrain_to_place_on DIRT3` is left outside. A setting counts only between the braces.

```rms
create_object SHEEP {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 9
  set_circular_placement
  actor_area_to_place_in 7
  terrain_to_place_on DIRT3
}
```

**3.** `if TOP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
if TOP
elseif MIDDLE
else
create_object DLC_COW {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
  actor_area 8
  actor_area_radius 2
  terrain_to_place_on GRASS2
}
create_object DLC_COW {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 9
  set_circular_placement
  actor_area_to_place_in 8
  terrain_to_place_on GRASS2
}
endif
```

Nothing else here troubles me. Try it in the game.

---

### 372

> **They ask:** One setting is ignored.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD
> {
>   number_of_groups 180
>   number_of_objects 3
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 26
>   max_distance_to_other_zones 3
>   min_distance_to_players 10
> terrain_to_place_on DIRT3
> }
>
> create_object GOLD
> {
>   number_of_groups 180
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 24
>   max_distance_to_other_zones 3
>   min_distance_to_players 10
> terrain_to_place_on DLC_DRYGRASS
> }
>
> create_object GOLD
> {
>   number_of_groups 180
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 24
>   max_distance_to_other_zones 3
>   min_distance_to_players 10
> terrain_to_place_on GRASS2
> }
> ```

**Vitruvius:** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

So it should stand:

```rms
create_object GOLD
{
  number_of_groups 180
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 24
  max_distance_to_other_zones 3
  min_distance_to_players 10
terrain_to_place_on DLC_DRYGRASS
}
```

The rest is in order.

---

### 373

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR
> {
>   number_of_objects          1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    16
>   max_distance_to_players    22
> }
>
> create_object WOLF
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    30
>   max_distance_to_players    40
> }
>
> /* create_object RABID_WOLF
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    40
>   max_distance_to_players    50
> } */
>
> /* *****RESOURCES BY MAP***** */
>
> if LARGE_MAP
> create_object FORAGE
> {
>   number_of_groups           1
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

**Vitruvius:** This piece is sound: every one of the 3 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 374

> **They ask:** check this please
>
> > *[Map of 3,333 characters, whole in the lesson itself.]*

**Vitruvius:** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

The piece mended:

```rms
/* Avoids actor area 5000 */
```

The rest is in order. I take for granted that `TEMPOBJECT` is defined in a part you did not send.

---

### 375

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FORAGE
> {
>   number_of_objects 4
>   group_variance 3
>   number_of_groups 250
>   set_scaling_to_map_size
>   terrain_to_place_on LEAVES
>   temp_min_distance_group_placement 14
> }
> create_object FORAGE
> {
>   number_of_objects 4
>   group_variance 3
>   number_of_groups 250
>   set_scaling_to_map_size
>   terrain_to_place_on SNOW_LEAVES
>   temp_min_distance_group_placement 14
> }
> create_object ORANGE_BUSH
> {
>   number_of_objects 4
>   group_variance 3
>   number_of_groups 250
>   set_scaling_to_map_size
>   terrain_to_place_on DESERT
>   temp_min_distance_group_placement 14
> }
>
> create_object GOLD
> {
>   number_of_objects 1
>   number_of_groups 250
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 15
> }
>
> create_object STONE
> {
>   number_of_objects rnd(1, 3)
>   number_of_groups 250
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 19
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

### 376

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WATER
> {
>   base_terrain SHALLOW
>   land_percent 100
>   number_of_tiles 900
>   spacing_to_other_terrain_types 1
> }
> create_terrain MED_WATER
> {
>   base_terrain WATER
>   land_percent 100
>   number_of_clumps 1000
>   set_scale_by_groups
>   if TINY_MAP
>     spacing_to_other_terrain_types 1
>   elseif SMALL_MAP
>     spacing_to_other_terrain_types 2
>   elseif MEDIUM_MAP
>     spacing_to_other_terrain_types 3
>   elseif LARGE_MAP
>     spacing_to_other_terrain_types 4
>   elseif HUGE_MAP
>     spacing_to_other_terrain_types 5
>   elseif GIGANTIC_MAP
>     spacing_to_other_terrain_types 6
>   endif
> }
>
> <OBJECTS_GENERATION>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   terrain_to_place_on BEACH
> }
> create_object TRANSPORT_SHIP
> {
>   set_place_for_every_player
>   terrain_to_place_on MED_WATER
> }
> create_object MAP_REVEALER
> {
>   set_place_for_every_player
>   number_of_objects 1000
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 3
>   terrain_to_place_on MED_WATER
> }
> create_object GOLD
> {
>   number_of_objects 2
>   number_of_groups 100
>   set_tight_grouping
>   set_loose_grouping
>   set_scaling_to_map_size
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 15
>   terrain_to_place_on GRASS
> }
> create_object STONE
> {
>   clumping_factor 20
>   number_of_objects 2
>   number_of_groups 100
>   set_tight_grouping
>   set_scaling_to_map_size
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 15
>   terrain_to_place_on GRASS
> }
> create_object GOLD /* outer */
> {
>   number_of_objects 5
>   number_of_groups 8
>   set_tight_grouping
>   group_placement_radius 2
>   set_scaling_to_map_size
>   min_distance_group_placement 7
>   temp_min_distance_group_placement 20
>   max_distance_to_other_zones 7
>   terrain_to_place_on DIRT
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain WATER` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain WATER
{
  base_terrain SHALLOW
  land_percent 100
  spacing_to_other_terrain_types 1
}
```

**2.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object GOLD
{
  number_of_objects 2
  number_of_groups 100
  set_tight_grouping
  set_scaling_to_map_size
  min_distance_group_placement 3
  temp_min_distance_group_placement 15
  terrain_to_place_on GRASS
}
```

**3.** In `create_object STONE` stands `clumping_factor 20`, a word for `create_land` or `create_terrain`. `create_object` does not know it.

```rms
create_object STONE
{
  number_of_objects 2
  number_of_groups 100
  set_tight_grouping
  set_scaling_to_map_size
  min_distance_group_placement 3
  temp_min_distance_group_placement 15
  terrain_to_place_on GRASS
}
```

The rest is in order.

---

### 377

> **They ask:** What is wrong with my lots?
>
> ```rms
> <LAND_GENERATION>
>
> start random
>   percent_chance  25
>   #define    WINTER
>   percent_chance  25
>   #define    SPRING
>   percent_chance  25
>   #define    SUMMER
>   percent_chance  25
>   #define    AUTUMN
> end_random
>
> if WINTER
> base_terrain    ICE
> elseif SPRING
> base_terrain    ICE
> elseif SUMMER
> base_terrain    WATER
> else
> base_terrain    WATER
> endif
>
> if WINTER
> create_player_lands
> {
> terrain_type    SNOW
> land_percent    100
> base_size    15
> set_zone_by_team
> other_zone_avoidance_distance  20
> }
> else
> create_player_lands
> {
> terrain_type    GRASS2
> land_percent    100
> base_size    15
> set_zone_by_team
> other_zone_avoidance_distance  20
> }
> endif
>
> <TERRAIN_GENERATION>
>
> if SPRING
> create_terrain    GRASS_SNOW
> {
>   base_terrain    GRASS2
>   land_percent    25
>   number_of_clumps  40
>   clumping_factor  40
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types  1
> }
> endif
> ```

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Mended:

```rms
start_random
  percent_chance  25
  #define    WINTER
  percent_chance  25
  #define    SPRING
  percent_chance  25
  #define    SUMMER
  percent_chance  25
  #define    AUTUMN
end_random
```

The rest of the piece is sound. The game has the last word.

---

### 378

> **They ask:** I ask for RELIC for every player, and nobody gets any.
>
> ```rms
> <OBJECTS_GENERATION>
> #define GNR_FARS_GENEROUS
> #define GNR_CLASSICPRED
>
> #define GNR_NORMALBIRDS
>
> #include_drs GeneratingObjects.inc
>
> if EMPIRE_WARS
> elseif DEATH_MATCH
> else
> create_object DLC_RAINTREE
> {
>   number_of_objects             2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       4
>   max_distance_to_players       5
>   min_distance_group_placement  2
>   avoid_actor_area 14
> }
> create_object DLC_RAINTREE
> {
>   number_of_objects             3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       8
>   min_distance_group_placement  2
>   avoid_actor_area 14
> }
> endif
>
> create_object GOLD
> {
> number_of_objects 4
> number_of_groups 999
> set_tight_grouping
> group_placement_radius 3
> set_gaia_object_only
> temp_min_distance_group_placement 7
> terrain_to_place_on DLC_DESERTGRAVEL
> }
>
> create_object GOLD
> {
> number_of_objects 5
> number_of_groups 999
> set_tight_grouping
> group_placement_radius 3
> set_gaia_object_only
> temp_min_distance_group_placement 7
> terrain_to_place_on DESERT
> }
>
>   create_object FISH_B
>   {
>     number_of_objects 1
>   number_of_groups 999
>     set_gaia_object_only
>     temp_min_distance_group_placement 9 /* changed from 3 */
>   }
>
> if TINY_MAP
>
> create_object RELIC
> {
>
>    number_of_objects            1
>    number_of_groups     2
>    temp_min_distance_group_placement 21
>    min_distance_group_placement 1
>    set_place_for_every_player
>    min_distance_to_players     28
>    max_distance_to_players     36
>    terrain_to_place_on LAYER_B
> }
>
> endif
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own RELIC, so `set_place_for_every_player` needs it beside it, or nothing is placed.

Put this in its place:

```rms
create_object RELIC
{

   number_of_objects            1
   number_of_groups     2
   temp_min_distance_group_placement 21
   min_distance_group_placement 1
   set_place_for_every_player
   set_gaia_object_only
   min_distance_to_players     28
   max_distance_to_players     36
   terrain_to_place_on LAYER_B
}
```

The rest is in order.

---

### 379

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>     Min_distance_to_players 6
>     set_circular_placement
>     find_closest
>     min_distance_group_placement 1
>   }
>   create_object VILLAGER {
>     number_of_objects 7
>     set_place_for_every_player
>     min_distance_to_players 6
>     max_distance_to_players 8
>     set_circular_placement
>   }
>   create_object CASTLE {
>     set_place_for_every_player
>     min_distance_to_players 9
>     max_distance_to_players 11
>     set_circular_placement
>     min_distance_group_placement 2
>     find_closest_to_map_center
>   }
> endif
>
> if LUDIKRIS_MAP
> create_object RELIC {
>   number_of_objects 250
>   min_distance_to_players 40
>   temp_min_distance_group_placement 110
>   min_distance_group_placement 1
> }
> else
> create_object RELIC {
>   if TINY_MAP number_of_objects 5
>   elseif SMALL_MAP number_of_objects 5
>   elseif MEDIUM_MAP number_of_objects 5
>   elseif LARGE_MAP number_of_objects 7
>   else number_of_objects 8
>   endif
>   min_distance_to_players 23
>   temp_min_distance_group_placement 20
>   min_distance_group_placement 1
> }
> endif
>
> /* near forage */
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 13
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 3
>   actor_area 11
>   actor_area_radius 11
> }
>
> /* near gold */
> create_object GOLD {
>   number_of_objects 7
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 3
>   actor_area 2001
>   actor_area_radius 10
> }
>
> /* medium gold */
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 17
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   avoid_actor_area 2001
>   actor_area 2002
>   actor_area_radius 10
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `Min_distance_to_players` has capitals, and this language tells large letters from small ones. Commands are written small: `min_distance_to_players`.

```rms
create_object KING {
  set_place_for_every_player
  min_distance_to_players 6
  set_circular_placement
  find_closest
  min_distance_group_placement 1
}
```

**2.** `set_gaia_object_only` is missing. No player can own FORAGE, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 3
  actor_area 11
  actor_area_radius 11
}
```

The rest is in order.

---

### 380

> **They ask:** check this please
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD
> {
> number_of_objects 7
> number_of_groups 2
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 12
> max_distance_to_players 16
> min_distance_group_placement 8
> }
>
> create_object STONE
> {
> number_of_objects 5
> number_of_groups 2
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 14
> max_distance_to_players 18
> min_distance_group_placement 8
> }
>
> create_object GOLD
> {
> number_of_objects 3
> number_of_groups 2
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> min_distance_to_players
> set_scaling_to_map_size
> temp_min_distance_group_placement 22
> min_distance_group_placement 10
> }
> ```

**Vitruvius:** `min_distance_to_players` stands there without its number. It needs one. Which you had, I cannot see; I wrote 36, so change it if you meant another.

The piece mended:

```rms
create_object GOLD
{
number_of_objects 3
number_of_groups 2
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
min_distance_to_players 36
set_scaling_to_map_size
temp_min_distance_group_placement 22
min_distance_group_placement 10
}
```

The rest is in order.

---

### 381

> **They ask:** Something in here is broken.
>
> ```rms
> <TERRAIN_GENERATION>
> /* Color correction selection - Based upon Biome selected prior */
> if PH_ALPINE              color_correction  CC_WINTER
> elseif PH_ALPINE_B        color_correction  CC_WINTER
> elseif PH_SPRING          color_correction  CC_SPRING
> elseif PH_SPRING_B        color_correction  CC_SPRING
> elseif PH_SPRING_C        color_correction  CC_SPRING
> elseif PH_MEDISOUTH        color_correction  CC_SUMMER
> elseif PH_TROPHICALSOUTH  color_correction  CC_RAINFOREST
> elseif PH_TROPHICALEAST    color_correction  CC_JUNGLE
> elseif PH_ASIAN           color_correction  CC_SUMMER
> elseif PH_ASIAN_B          color_correction  CC_STEPPES
> elseif PH_AUTUMN          color_correction  CC_AUTUMN
> elseif PH_AUTUMN_B        color_correction  CC_AUTUMN
> elseif PH_FROZEN          color_correction  CC_ARCTIC
> else
> endif
> /* Placing WOODIES_B */
> create_terrain WOODIES_B
> {
>   base_terrain           WOODIES      /* Terrain type to create new terrain from */
>   land_percent             40        /* How much WOODIES_B is present on terrain in percent */
>   number_of_clumps         128        /* Number of clumps to be created */
>   set_scale_by_groups                /* Scales clumps by map size */
>   set_avoid_player_start_areas      /* Sets terrain generation to avoid player base area */
>   clumping_factor         10        /* How much WOODIES_B prefer to be together next to other tiles of the same clump. */
> }
> /* Placing WOODIES_C */
> create_terrain WOODIES_C
> {
>   base_terrain           WOODIES      /* Terrain type to create new terrain from */
>   land_percent             20        /* How much WOODIES_C is present on terrain in percent */
>   number_of_clumps         64        /* Number of clumps to be created */
>   set_scale_by_groups                /* Scales clumps by map size */
>   set_avoid_player_start_areas      /* Sets terrain generation to avoid player base area */
>   clumping_factor         10        /* How much WOODIES_C prefer to be together next to other tiles of the same clump. */
> }
>
> /* OBJECTS_GENERATION: Places units, buildings, and resources on the map */
> /* Town Center placement - placed at land origin for every player */
> create_object TOWN_CENTER
> {
>   set_place_for_every_player        /* Places TC for each player land */
>   group_placement_radius       1     /* Groups placed within 3-tile radius (default+1) */
>   min_distance_to_players     0      /* Placed at land origin */
>   max_distance_to_players     0     /* Placed at land origin */
> }
> ```

**Vitruvius:** `create_object TOWN_CENTER` has no business in the section before it. Its own heading, `<OBJECTS_GENERATION>`, has been lost.

So it should stand:

```rms
<OBJECTS_GENERATION>
/* Town Center placement - placed at land origin for every player */
create_object TOWN_CENTER
{
  set_place_for_every_player        /* Places TC for each player land */
  group_placement_radius       1     /* Groups placed within 3-tile radius (default+1) */
  min_distance_to_players     0      /* Placed at land origin */
  max_distance_to_players     0     /* Placed at land origin */
}
```

The rest is in order.

---

### 382

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
>   terrain_type                     SNOW
>   land_percent                     12
>   base_size                        10
> if TINY_MAP
>   circle_radius        38 0
> else
>   circle_radius        37 0
> endif
>   border_fuzziness                 10
>   zone 17
>
> create_land
> {
>   terrain_type                     ROAD2
>   land_percent                     100
>   left_border                      22
>   right_border                     22
>   top_border                       22
>   bottom_border                    22
>   border_fuzziness                 40
>   other_zone_avoidance_distance    2
>   zone 17
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
>    create_terrain ICE
> {
>   base_terrain                   ROAD2
>   number_of_clumps               1000
>   land_percent                   100
>   spacing_to_other_terrain_types 4
> }
>
>    create_terrain ICE
> {
>   base_terrain                   ROAD2
>   number_of_clumps               1000
>   land_percent                   100
>   number_of_tiles 200
>   spacing_to_other_terrain_types 4
> }
>
>    create_terrain ICE
> {
>   base_terrain                   ROAD2
>   number_of_clumps               1000
>   land_percent                   100
>   spacing_to_other_terrain_types 4
> }
>
>    create_terrain DLC_DRYGRASS
> {
>   base_terrain                   ROAD2
>   number_of_clumps               1000
>   land_percent                   100
> }
>
>    create_terrain DLC_DRYGRASS
> {
>   base_terrain                   ROAD2
>   number_of_clumps               1000
> }
> land_percent                   100
>    create_terrain DLC_DRYGRASS
> {
>   base_terrain                   ROAD2
>   number_of_clumps               1000
>   lan_dpercent                   100
> }
>
>    create_terrain DLC_DRYGRASS
> {
>   base_terrain                   ROAD2
>   number_of_clumps               1000
>   land_percent                   100
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The block of `create_player_lands` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_player_lands
{
  terrain_type                     SNOW
  land_percent                     12
  base_size                        10
if TINY_MAP
  circle_radius        38 0
else
  circle_radius        37 0
endif
  border_fuzziness                 10
  zone 17
}
```

**2.** You give the size of `create_terrain ICE` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain ICE
{
  base_terrain                   ROAD2
  number_of_clumps               1000
  land_percent                   100
  spacing_to_other_terrain_types 4
}
```

**3.** The block of `create_terrain DLC_DRYGRASS` is closed one line too early, and `land_percent                   100` is left outside. A setting counts only between the braces.

```rms
create_terrain DLC_DRYGRASS
{
  base_terrain                   ROAD2
  number_of_clumps               1000
  land_percent                   100
}
```

**4.** `lan_dpercent` is no command; the name is `land_percent`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_terrain DLC_DRYGRASS
{
  base_terrain                   ROAD2
  number_of_clumps               1000
  land_percent                   100
}
```

The rest is in order.

---

### 383

> **They ask:** Read this and tell me what the game will stumble over.
>
> > *[Map of 3,083 characters, whole in the lesson itself.]*

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Mended:

```rms
create_object GOLD {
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
}
```

I have read it, not played it: generate it once and look.

---

### 384

> **They ask:** Find the bug in this.
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   80  91  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   81  90  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   82  89  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   83  88  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   85  87  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   86  86  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   87  85  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   88  83  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   89  82  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   90  81  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   91  80  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   92  78  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   93  77  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   94  75  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   95  74  clumping_factor 40 }
> ```

**Vitruvius:** Nothing is broken here: every one of the 15 blocks is closed, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 385

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRASS2
> {
> base_terrain GRASS
> number_of_clumps               100
> land_percent 100
> }
>
> create_terrain GRASS2
> {
> base_terrain GRASS
> number_of_clumps               100
> land_percent 100
> }
>
> create_terrain GRASS
> {
> base_terrain GRASS3
> number_of_clumps               100
> land_percent 100
> }
>
> create_terrain GRASS
> {
> base_terrain GRASS3
> number_of_clumps               100
> land_percent 100
> }
>
> create_terrain GRASS3
> {
> base_terrain DIRT3
> number_of_clumps               100
> land_percent 100
> }
>
> create_terrain GRASS3
> {
> base_terrain DIRT3
> number_of_clumps               100
> land_percent 100
> }
>
> create_terrain DIRT3
> {
> base_terrain DIRT2
> number_of_clumps               100
> land_percent 100
> }
>
> create_terrain DIRT3
> {
> base_terrain DIRT2
> number_of_clumps               100
> land_percent 100
> }
>
> #define WMASK_NOSEASONS
> #include_drs F_WaterMasking.inc
>
> const SAVANNAH 41
>
> create_terrain SAVANNAH
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain SAVANNAH
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain SAVANNAH
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain SAVANNAH
> {
>   base_terrain                   DIRT3
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain ROAD
> {
>   base_terrain                   DESERT
>   spacing_to_other_terrain_types 2
>   land_percent                   100
>   number_of_clumps               1000
> }
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

Here it is as it should be:

```rms
#const SAVANNAH 41
```

The rest is in order.

---

### 386

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FORAGE
> {
> number_of_objects 6
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 10
> max_distance_to_players 12
> min_distance_group_placement 3
> }
>
> create_object GOLD
> {
> number_of_objects 7
> group_placement_radius 3
> set_tight_grouping
> set_place_for_every_player
> min_distance_to_players 12
> max_distance_to_players 16
> min_distance_group_placement 6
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
> min_distance_to_players 17
> max_distance_to_players 24
> min_distance_group_placement 7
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
> min_distance_to_players 25
> max_distance_to_players 32
> min_distance_group_placement 7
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
> min_distance_to_players 12
> max_distance_to_players 17
> min_distance_group_placement 6
> max_distance_to_other_zones 7
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own GOLD, so `set_place_for_every_player` needs it beside it, or nothing is placed.

So it should stand:

```rms
create_object GOLD
{
number_of_objects 7
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 12
max_distance_to_players 16
min_distance_group_placement 6
max_distance_to_other_zones 7
}
```

I have read it, not played it: generate it once and look.

---

### 387

> **They ask:** I made a mess of this. What must I change?
>
> > *[Map of 3,195 characters, whole in the lesson itself.]*

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_object ONGRID_PLACEHOLDER {
  second_object STONE
  if TINY_MAP
    number_of_objects 2
    number_of_groups 3
    temp_min_distance_group_placement 52
  elseif SMALL_MAP
    number_of_objects 2
    number_of_groups 4
    temp_min_distance_group_placement 56
  elseif MEDIUM_MAP
    number_of_groups 9320
    number_of_objects 3
    temp_min_distance_group_placement 56
  elseif LARGE_MAP
    number_of_groups 9320
    number_of_objects 4
    temp_min_distance_group_placement 56
  elseif HUGE_MAP
    number_of_groups 9320
    number_of_objects 4
    temp_min_distance_group_placement 60
  else
    number_of_groups 9320
    number_of_objects 4
    temp_min_distance_group_placement 64
  endif
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
  min_distance_to_players 40
  set_circular_placement
  avoid_forest_zone 2
  ignore_terrain_restrictions
}
```

**2.** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

```rms
/* scattered wolves */
```

**3.** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

```rms
create_object DLC_TIGER {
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

Nothing else here troubles me. Try it in the game. I take for granted that `ONGRID_PLACEHOLDER` is defined in a part you did not send.

---

[Next page](wounds_v1_14.md)
