# Bug and cure: real maps, broken and mended, page 2 of 35

### 46

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <TERRAIN_GENERATION>
>
> create_terrain LAYER_A
> {
>   base_terrain                   GRASS
>   land_percent                   100
>   number_of_clumps               1000
> set_avoid_player_start_areas
> }
>
> create_terrain LAYER_B
> {
>   min_distance_to_players 12
>   base_terrain                   LAYER_A
>   land_percent                   16
>   number_of_clumps               20
> spacing_to_other_terrain_types 2
> }
>
> create_terrain LAYER_C
> {
>   base_terrain                   LAYER_A
>   land_percent                   16
>   number_of_clumps               20
> spacing_to_other_terrain_types 2
> }
>
> create_terrain ROAD
> {
>   base_terrain                   GRASS2
>   land_percent                   16
>   number_of_clumps               20
> spacing_to_other_terrain_types 2
> }
>
> create_terrain ROAD2
> {
>   base_terrain                   GRASS2
>   land_percent                   16
>   number_of_clumps               20
> spacing_to_other_terrain_types 2
> }
> ```

**Vitruvius:** `min_distance_to_players 12` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

The piece mended:

```rms
create_terrain LAYER_B
{
  base_terrain                   LAYER_A
  land_percent                   16
  number_of_clumps               20
spacing_to_other_terrain_types 2
}
```

The rest of the piece is sound. The game has the last word.

---

### 47

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
> // TERTIARY PATCH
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
> elseif ALPINE_MAP
> create_terrain GRASS
> {
>   base_terrain                   GRASS2
>   number_of_clumps               30
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> elseif FROZEN_MAP
> create_terrain GRASS2
> {
>   base_terrain                   GRASS_SNOW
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

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* TERTIARY PATCH */
```

**2.** `if DESERT_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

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
elseif ALPINE_MAP
create_terrain GRASS
{
  base_terrain                   GRASS2
  number_of_clumps               30
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
elseif FROZEN_MAP
create_terrain GRASS2
{
  base_terrain                   GRASS_SNOW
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

I found nothing else wrong in what you sent.

---

### 48

> **They ask:** My random part has swallowed what comes after it.
>
> ```rms
> <PLAYER_SETUP>
>
> if 2_PLAYER_GAME
>
>   #define MICHI_DIRECTFOREST
>   #define MICHI_SPMARKETS
>
> endif
>
> effect_amount GAIA_SET_ATTRIBUTE MARKET ATTR_FOG_FLAG 1 /* Ensures neutral markets are visible through the fog of war. */
>
> if 2_TEAM_GAME
>   #define MICHI_DIRECTFOREST
> elseif 1_TEAM_GAME
>   if TEAM1_SIZE7
>   #define MICHI_DIRECTFOREST
>   elseif TEAM1_SIZE6
>     if 7_PLAYER_GAME
>   #define MICHI_DIRECTFOREST
>     endif
>   elseif TEAM1_SIZE5
>     if 6_PLAYER_GAME
>   #define MICHI_DIRECTFOREST
>     endif
>   elseif TEAM1_SIZE4
>     if 5_PLAYER_GAME
>   #define MICHI_DIRECTFOREST
>     endif
>   elseif TEAM1_SIZE3
>     if 4_PLAYER_GAME
>   #define MICHI_DIRECTFOREST
>     endif
>   elseif TEAM1_SIZE2
>     if 3_PLAYER_GAME
>   #define MICHI_DIRECTFOREST
>     endif
>   else
>   endif
> else
> endif
>
> if MICHI_DIRECTFOREST
>   direct_placement
> else
>   random_placement
> endif
>
>   ai_info_map_type BLACK_FOREST 0 1 0
>
> <LAND_GENERATION>
> base_terrain LAYER_C
> enable_waves 0
>
> if MICHI_SPMARKETS
>
> create_land
> {
>   terrain_type        LAYER_F
>   land_percent                     0
>   base_size                        8
>   border_fuzziness       100
>   land_position 0 0
> }
>
> create_land
> {
>   terrain_type        LAYER_F
>   land_percent                     0
>   base_size                        8
>   border_fuzziness       100
>   land_position 100 100
> }
>
> endif
>
> if MICHI_DIRECTFOREST
>
>   if LUDIKRIS_MAP
>
> start_random
> percent_chance 50 #define MICHI_AB
> percent_chance 50 #define MICHI_BA
>
>   else
>
> start_random
> percent_chance 25 #define MICHI_AB
> percent_chance 25 #define MICHI_BA
> percent_chance 25 #define MICHI_AA
> percent_chance 25 #define MICHI_BB
> end_random
>
>   endif
>
> endif
> ```

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

The piece mended:

```rms
start_random
percent_chance 50 #define MICHI_AB
percent_chance 50 #define MICHI_BA
end_random
```

The rest is in order.

---

### 49

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <LAND_GENERATION>
>   base_terrain EDGE_TERRAIN
>   enable_waves 0
>
>   if GIGANTIC_MAP
>     create_land
>     {
>       terrain_type RELIC_TERRAIN
>       number_of_tiles 0
>       base_size 0
>       land_position 50 50
>       land_id 420
>     }
>   endif
>
>   create_player_lands
>   {
>     terrain_type SLOPE_TERRAIN
>     land_percent 100
>
>     if LUDIKRIS_MAP
>       base_size 32
>     else
>       base_size 12
>     endif
>
>     if TINY_MAP
>       top_border 12
>       left_border 12
>       right_border 13
>       bottom_border 13
>     elseif SMALL_MAP
>       top_border 12
>       left_border 12
>       right_border 13
>       bottom_border 13
>     elseif MEDIUM_MAP
>       top_border 11
>       left_border 11
>       right_border 12
>       bottom_border 12
>     elseif LUDIKRIS_MAP
>       top_border 8
>       left_border 8
>       right_border 9
>       bottom_border 9
>     else
>       top_border 10
>       left_border 10
>       right_border 11
>       bottom_border 11
>     endif
>
>     other_zone_avoidance_distance 12
>
>     if TINY_MAP
>       circle_radius 30
>     elseif SMALL_MAP
>       circle_radius 30
>     elseif MEDIUM_MAP
>       circle_radius 31
>     elseif LARGE_MAP
>       circle_radius 33
>     elseif HUGE_MAP
>       circle_radius 34
>     else if GIGANTIC_MAP
>       circle_radius 35
>     elseif LUDIKRIS_MAP
>       circle_radius 36
>     endif
>   }
>
> <ELEVATION_GENERATION>
>   create_elevation 3
>   {
>     base_terrain EDGE_TERRAIN
>     number_of_tiles 1000000
>     number_of_clumps 512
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
>
>   create_terrain SLOPE_TERRAIN
>   {
>     base_terrain EDGE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     height_limits 0 2
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain SLOPE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 3
>   }
>
>   /* #define INDIVIDUAL_FORESTS */
>   #define DYNAMIC_SIZE
>   #define ENABLE_AVOIDANCE
>   #define AVOID_SPAWN
> ```

**Vitruvius:** Wrong:

```rms
else if GIGANTIC_MAP
```

Right:

```rms
elseif GIGANTIC_MAP
```

`else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

---

### 50

> **They ask:** I want 2 to 5 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP
> {
> number_of_objects 3
> number_of_groups 2
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players    35
> min_distance_group_placement  10
> }
>
> create_object GOLD
> {
> number_of_objects 3
> number_of_groups 2
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> min_distance_to_players 45
> set_scaling_to_map_size
> temp_min_distance_group_placement 18
> min_distance_group_placement 12
> }
>
> create_object STONE
> {
> number_of_objects rnd(2, 5)
> number_of_groups 1
> group_placement_radius 2
> set_tight_grouping
> set_gaia_object_only
> min_distance_to_players 45
> set_scaling_to_map_size
> temp_min_distance_group_placement 20
> min_distance_group_placement 12
> }
>
> create_object WOLF
> {
> number_of_objects 2
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 32
> max_distance_to_players 45
> temp_min_distance_group_placement 10
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(2, 5)` falls in two. Write it in one piece: `rnd(2,5)`.

Here it is as it should be:

```rms
create_object STONE
{
number_of_objects rnd(2,5)
number_of_groups 1
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
min_distance_to_players 45
set_scaling_to_map_size
temp_min_distance_group_placement 20
min_distance_group_placement 12
}
```

The rest of the piece is sound. The game has the last word.

---

### 51

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
>
> /* player starting forests  x5 */
> create_terrain PLACEHOLDER_1 { base_terrain GASS2 number_of_clumps 1 land_percent 100 }
> create_terrain DLC_RAINFOREST { base_terrain PLACEHOLDER_1 number_of_clumps 4 number_of_tiles 200 spacing_to_other_terrain_types 2 set_avoid_player_start_areas 15 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
>
> /* player starting forests  x6 */
> create_terrain PLACEHOLDER_1 { base_terrain GRASS2 number_of_clumps 1 land_percent 100 }
> create_terrain DLC_RAINFOREST { base_terrain PLACEHOLDER_1 number_of_clumps 4 number_of_tiles 200 spacing_to_other_terrain_types 2 set_avoid_player_start_areas 15 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 1000 number_of_clumps 9320 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
>
> /*player starting forests  x7 */
> create_terrain PLACEHOLDER_1 { base_terrain GRASS2 number_of_clumps 1 land_percent 100 }
> create_terrain DLC_RAINFOREST { base_terrain PLACEHOLDER_1 number_of_clumps 4 number_of_tiles 200 spacing_to_other_terrain_types 2 set_avoid_player_start_areas 15 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 Number_of_clumps 9320 }
>
> /* player starting forests  x8 */
> create_terrain PLACEHOLDER_1 { base_terrain GRASS2 number_of_clumps 1 land_percent 100 }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** There is no `GASS2`. The name is `GRASS2`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_terrain PLACEHOLDER_1 { base_terrain GRASS2 number_of_clumps 1 land_percent 100 }
```

**2.** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

```rms
create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
```

**3.** Between `/*` and the first word a space is missing. Without it this is no remark to the game.

```rms
/* player starting forests  x7 */
```

**4.** Commands are written in small letters only. `Number_of_clumps` is not the same word as `number_of_clumps`, so the game does not know it.

```rms
create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
```

I found nothing else wrong in what you sent. I take for granted that `PLACEHOLDER_2`, `PLACEHOLDER_1` are defined in a part you did not send.

---

### 52

> **They ask:** I ask for STONE for every player, and nobody gets any.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 39
>   max_distance_to_players 40
>   set_circular_placement
>   resource_delta -700
> }
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 40
>   max_distance_to_players 41
>   set_circular_placement
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 41
>   max_distance_to_players 42
>   set_circular_placement
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 42
>   max_distance_to_players 43
>   set_circular_placement
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 43
>   max_distance_to_players 44
>   set_circular_placement
>   resource_delta -700
> }
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_scaling_to_map_size
>   min_distance_to_players 44
>   max_distance_to_players 45
>   set_circular_placement
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 45
>   max_distance_to_players 46
>   set_circular_placement
>   resource_delta 50
> }
> ```

**Vitruvius:** For things that belong to nobody, such as STONE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

The piece mended:

```rms
create_object STONE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 44
  max_distance_to_players 45
  set_circular_placement
  resource_delta -250
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 53

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> <TERRAIN_GENERATION>
> /* each base with a separate terrain now */
>
> create_terrain DLC_ROCK
> {
>   base_terrain                   LEAVES
>   spacing_to_other_terrain_types 1
>   number_of_tiles      9999
>   number_of_clumps               999
> }
>
> create_terrain DLC_ROCK
> {
>   base_terrain                   DLC_JUNGLEGRASS
>   spacing_to_other_terrain_types 1
>   number_of_tiles      9999
>   number_of_clumps               999
> }
>
> create_terrain DLC_ROCK
> {
>   base_terrain                   DLC_CRACKED
>   spacing_to_other_terrain_types 1
>   number_of_tiles      9999
>   number_of_clumps               999
> }
>
> create_terrain DLC_ROCK
> {
>   base_terrain                   ROAD
>   spacing_to_other_terrain_types 1
>   number_of_tiles      9999
>   number_of_clumps               999
> }
>
> create_terrain DLC_ROCK
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 1
>   number_of_tiles      9999
>   number_of_clumps               999
> }
> ```

**Vitruvius:** This piece is sound: every one of the 5 blocks is closed, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 54

> **They ask:** Something in here is broken.
>
> ```rms
> <LAND_GENERATION>
> create_land { number_of_tiles 0 base_size 2 land_position 72 58 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 71 60 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 71 61 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 70 62 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 69 63 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 69 64 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 68 65 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 67 65 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 66 66 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 65 67 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 65 68 terrain_type DC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 64 69 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 63 69 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 62 70 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 61 71 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 60 71 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 58 72 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 57 73 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 56 73 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 55 74 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> ```

**Vitruvius:** `DC_ROCK` is a slip for `DLC_ROCK`. Names must be right to the last letter, and the game gives no warning.

The piece mended:

```rms
create_land { number_of_tiles 0 base_size 2 land_position 65 68 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
```

Everything else may stay as it is. Generate the map and see.

---

### 55

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_ACACIAFOREST
> {
>   base_terrain                   DLC_SAVANNAH
>   land_percent      2
>   number_of_clumps               23
>   spacing_to_other_terrain_types 6
>   set_scale_by_groups
> }
>
> /* cracked used as a visual mask */
>
> create_terrain DLC_QUICKSAND
> {
>   base_terrain                   DLC_CRACKED
>   land_percent      100
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain DLC_QUICKSAND
> {
>   base_terrain                   DLC_CRACKED
>   land_percent      100
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain DLC_QUICKSAND
> {
>   base_terrain                   DLC_CRACKED
>   land_percent      100
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain DLC_CRACKED
> {
>   base_terrain                   DLC_QUICKSAND
>   landd_percent      100
>   number_of_clumps               1000
>   terrain_mask 1
> }
>
> create_terrain DLC_CRACKED
> {
>   base_terrain                   DLC_QUICKSAND
>   land_percent      100
>   number_of_clumps               1000
>   terrain_mask 1
> }
>
> create_terrain DLC_CRACKED
> {
>   base_terrain                   DLC_QUICKSAND
>   land_percent      100
>   number_of_clumps               1000
>   terrain_mask 1
> }
> ```

**Vitruvius:** Wrong:

```rms
landd_percent      100
```

Right:

```rms
land_percent      100
```

In `create_terrain DLC_CRACKED` the word `landd_percent` is misspelt. It should be `land_percent`. There is no error message for this, so the line simply does nothing.

---

### 56

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> /* All the fish died because the oases no longer contain any water :(
> if DESERT_MAP
> create_object SHORE_FISH
> {
>   number_of_objects                    4
>   min_distance_group_placement         5
>   set_gaia_object_only
>   set_scaling_to_map_size
> }
> endif
>
> /* ****************************************************** */
>
> <ELEVATION_GENERATION>
>
> create_elevation        7
> {
>   if DESERT_MAP
>   base_terrain                     DIRT
> else
>   base_terrain                     GRASS3
>   number_of_clumps     20
>   number_of_tiles     3000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> /* ****************************************************** */
> <CLIFF_GENERATION>
> min_number_of_cliffs 5
> max_number_of_cliffs 8
> min_length_of_cliff  3
> max_length_of_cliff  10
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* All the fish died because the oases no longer contain any water :(
if DESERT_MAP
create_object SHORE_FISH
{
  number_of_objects                    4
  min_distance_group_placement         5
  set_gaia_object_only
  set_scaling_to_map_size
}
endif
*/
```

**2.** The `endif` that belongs to `if DESERT_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
create_elevation        7
{
  if DESERT_MAP
  base_terrain                     DIRT
else
  base_terrain                     GRASS3
endif
  number_of_clumps     20
  number_of_tiles     3000
  set_scale_by_groups
  set_scale_by_size
}
```

Nothing else here troubles me. Try it in the game.

---

### 57

> **They ask:** I mixed up something when I copied lines from another block.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SEA_ROCKS_2 {
>   number_of_objects 11
>   place_on_specific_land_id 2
>   find_closest
> }
> create_object SEA_ROCKS_2 {
>   land_percent 10
>   number_of_objects 1
>   place_on_specific_land_id 3
>   find_closest
> }
> create_object SEA_ROCKS_2 {
>   number_of_objects 1
>   place_on_specific_land_id 3
>   find_closest
> }
>
> /* create_object ROCK_2 {
>   number_of_objects 2
>   place_on_specific_land_id 2
>   find_closest
> }
> create_object ROCK_2 {
>   number_of_objects 2
>   place_on_specific_land_id 2
>   find_closest
> }
> create_object ROCK_2 {
>   number_of_objects 2
>   place_on_specific_land_id 3
>   find_closest
> }
> create_object ROCK_2 {
>   number_of_objects 2
>   place_on_specific_land_id 3
>   find_closest
> }
> */
>
> create_object CRACKS {
>   number_of_groups 40
>   number_of_objects 1
>   terrain_to_place_on DLC_DESERTGRAVEL
>   temp_min_distance_group_placement 3
> }
> ```

**Vitruvius:** `land_percent 10` has no meaning inside `create_object`. It belongs in `create_land` or `create_terrain`. Here the game passes over it, so I took it out.

Mended:

```rms
create_object SEA_ROCKS_2 {
  number_of_objects 1
  place_on_specific_land_id 3
  find_closest
}
```

Everything else may stay as it is. Generate the map and see.

---

### 58

> **They ask:** check this please
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
> }
>   create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
> ```

**Vitruvius:** After `create_terrain NORTHERN_TERRAIN` stands a second `}` that closes nothing. Take it out.

Mended:

```rms
create_terrain NORTHERN_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

Nothing else here troubles me. Try it in the game. I take for granted that `NORTHERN_TERRAIN` is defined in a part you did not send.

---

### 59

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> /* scattered plantable trees */
> create_object TURKEY {
>   number_of_objects 10
>   number_of_groups 2
>   set_scaling_to_player_number
>   set_loose_grouping
>   set_tight_grouping
>   group_placement_radius 4
>   set_gaia_object_only
>   min_distance_to_players 25
>   temp_min_distance_group_placement 30
>   min_distance_group_placement 2
>   avoid_forest_zone 1
>   layer_to_place_on DIRT
> }
>
> // gold and stone pits
> create_object FLAME_D {
>   number_of_objects 22
>   place_on_specific_land_id 2
>   find_closest
>   second_object SEA_ROCKS_1
> }
> create_object FLAME_D {
>   number_of_objects 22
>   place_on_specific_land_id 2
>   find_closest
>   second_object SEA_ROCKS_1
> }
> create_object FLAME_D {
>   number_of_objects 22
>   place_on_specific_land_id 3
>   find_closest
> }
> second_object SEA_ROCKS_1
> create_object FLAME_D {
>   number_of_objects 22
>   place_on_specific_land_id 3
>   find_closest
>   second_object SEA_ROCKS_1
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

```rms
create_object TURKEY {
  number_of_objects 10
  number_of_groups 2
  set_scaling_to_player_number
  set_loose_grouping
  group_placement_radius 4
  set_gaia_object_only
  min_distance_to_players 25
  temp_min_distance_group_placement 30
  min_distance_group_placement 2
  avoid_forest_zone 1
  layer_to_place_on DIRT
}
```

**2.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* gold and stone pits */
```

**3.** `second_object SEA_ROCKS_1` stands below the `}` of `create_object FLAME_D`, outside every block, and there it means nothing. It belongs inside.

```rms
create_object FLAME_D {
  number_of_objects 22
  place_on_specific_land_id 3
  find_closest
  second_object SEA_ROCKS_1
}
```

**4.** A `}` has been lost at the end of `create_object FLAME_D`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_object FLAME_D {
  number_of_objects 22
  place_on_specific_land_id 3
  find_closest
  second_object SEA_ROCKS_1
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `FLAME_D` is defined in a part you did not send.

---

### 60

> **They ask:** I want 9998 to 10001 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> /* castle in the center */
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
>   number_of_objects rnd(9998, 10001)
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

**Vitruvius:** The game splits the script at every space, so `rnd(9998, 10001)` falls in two. Write it in one piece: `rnd(9998,10001)`.

Put this in its place:

```rms
create_object DOCK
{
  number_of_objects rnd(9998,10001)
  set_gaia_object_only
  avoid_actor_area 11
  actor_area 900
  actor_area_radius 2
  temp_min_distance_group_placement 4
}
```

I have read it, not played it: generate it once and look.

---

### 61

> **They ask:** Can you mend this?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_BLEND_B
>   {
>   number_of_objects 5
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (32 * PLAYER_COUNT)
>     number_of_clumps (12 * PLAYER_COUNT)
>     spacing_to_other_terrain_types 2
>     height_limits 2 3
>     terrain_mask 2
>   }
>
>   create_terrain SPAWN_BLEND_C
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (224 * PLAYER_COUNT)
>     number_of_clumps (16 * PLAYER_COUNT)
>     height_limits 2 3
>     terrain_mask 1
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_B
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     set_avoid_player_start_areas 26
>   }
>
>   create_terrain SPAWN_FOREST
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     number_of_tiles (300 * PLAYER_COUNT)
>     number_of_clumps (24 * PLAYER_COUNT)
>   }
>
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
> ```

**Vitruvius:** `number_of_objects 5` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

Put this in its place:

```rms
create_terrain SPAWN_BLEND_B
{
  base_terrain SPAWN_TERRAIN
  number_of_tiles (32 * PLAYER_COUNT)
  number_of_clumps (12 * PLAYER_COUNT)
  spacing_to_other_terrain_types 2
  height_limits 2 3
  terrain_mask 2
}
```

I have read it, not played it: generate it once and look. I take for granted that `SPAWN_BLEND_B`, `SPAWN_TERRAIN`, `SPAWN_BLEND_C`, `BASE_TERRAIN`, `SPAWN_FOREST` are defined in a part you did not send.

---

### 62

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 1
> }
> terrain_mask 1
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 2
> }
> create_terrain DLC_WATER4 {
>   base_terrain DEEP_WATER
>   land_percent 100
>   number_of_clumps
>   spacing_to_other_terrain_types 1
>   terrain_mask 1
> }
> create_terrain DLC_WATER4 {
>   base_terrain DEEP_WATER
>   Land_Percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 2
> }
>
> /* swamp trees */
> create_terrain SWAMP_FOREST {
>   base_terrain SWAMP_TERRAIN
>   land_percent rnd(1,2)
>   number_of_clumps rnd(4,12)
>   set_scale_by_groups
>   spacing_to_other_terrain_types 1
> }
> create_terrain SWAMP_FOREST {
>   base_terrain SWAMP_TERRAIN
>   land_percent 1
>   number_of_tiles 900
>   number_of_clumps rnd(3,10)
>   set_scale_by_groups
>   spacing_to_other_terrain_types 1
> }
> create_terrain SWAMP_LAYER_3 {
>   base_terrain SWAMP_FOREST
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   terrain_mask 1
> }
> create_terrain SWAMP_LAYER_3 {
>   base_terrain SWAMP_FOREST
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   terrain_mask 1
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The block of `create_terrain DEEP_WATER` is closed one line too early, and `terrain_mask 1` is left outside. A setting counts only between the braces.

```rms
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  land_percent 100
  number_of_clumps 9320
  spacing_to_other_terrain_types 1
  terrain_mask 1
}
```

**2.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 9320, so change it if you meant another.

```rms
create_terrain DLC_WATER4 {
  base_terrain DEEP_WATER
  land_percent 100
  number_of_clumps 9320
  spacing_to_other_terrain_types 1
  terrain_mask 1
}
```

**3.** `Land_Percent` has capitals, and this language tells large letters from small ones. Commands are written small: `land_percent`.

```rms
create_terrain DLC_WATER4 {
  base_terrain DEEP_WATER
  land_percent 100
  number_of_clumps 9320
  spacing_to_other_terrain_types 2
}
```

**4.** You give the size of `create_terrain SWAMP_FOREST` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain SWAMP_FOREST {
  base_terrain SWAMP_TERRAIN
  land_percent 1
  number_of_clumps rnd(3,10)
  set_scale_by_groups
  spacing_to_other_terrain_types 1
}
```

I found nothing else wrong in what you sent. I take for granted that `SWAMP_FOREST`, `SWAMP_TERRAIN`, `SWAMP_LAYER_3` are defined in a part you did not send.

---

### 63

> **They ask:** check this please
>
> > *[Map of 4,677 characters, whole in the lesson itself.]*

**Vitruvius:** There is no `SHALOW`. The name is `SHALLOW`. The game does not complain of a name it does not know, so you only see it on the map.

Mended:

```rms
create_terrain WATER_GREEN { base_layer SHALLOW land_percent 100 terrain_mask 1 spacing_to_other_terrain_types 2 }
```

The rest of the piece is sound. The game has the last word.

---

### 64

> **They ask:** My map behaves oddly. Is it this part?
>
> > *[Map of 4,617 characters, whole in the lesson itself.]*

**Vitruvius:** I find no fault in it: every one of the 30 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 65

> **They ask:** How large will this get? I am confused by my own script.
>
> ```rms
> <ELEVATION_GENERATION>
>
> create_elevation        4
> {
>   base_terrain                DIRT
>   number_of_clumps     20
>   number_of_tiles     2400
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        2
> {
>   base_terrain                DIRT
>   number_of_clumps     20
>   number_of_tiles     2400
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> create_terrain LEAVES
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 4
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   DIRT
>   land_percent                   100
>   number_of_clumps               100
>   terrain_mask 1
> }
>
> create_terrain DIRT
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_tiles 200
>   number_of_clumps               100
> }
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain DIRT` has both. Keep one. I kept the percentage, for that grows with the size of the map.

So it should stand:

```rms
create_terrain DIRT
{
  base_terrain                   LEAVES
  land_percent                   100
  number_of_clumps               100
}
```

Nothing else here troubles me. Try it in the game.

---

### 66

> **They ask:** My conditions no longer match each other.
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 2
> {
> enable_balanced_elevation
> base_terrain DLC_SAVANNAH
> if TINY_MAP
> number_of_clumps 15
> number_of_tiles 1000
> elseif SMALL_MAP
> number_of_clumps 21
> number_of_tiles 1440
> elseif MEDIUM_MAP
> number_of_clumps 30
> number_of_tiles 2000
> elseif LARGE_MAP
> number_of_clumps 42
> number_of_tiles 2770
> elseif HUGE_MAP
> number_of_clumps 50
> number_of_tiles 3360
> else if GIGANTIC_MAP
> number_of_clumps 60
> number_of_tiles 4000
> else
> number_of_clumps 240
> number_of_tiles 16000
> endif
> }
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> color_correction  CC_DESERT
>
> create_terrain SAVANNAH
> {
> base_terrain WATER
> land_percent 55
> number_of_clumps 20
> spacing_to_other_terrain_types 4
> set_avoid_player_start_areas
> }
> ```

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Put this in its place:

```rms
create_elevation 2
{
enable_balanced_elevation
base_terrain DLC_SAVANNAH
if TINY_MAP
number_of_clumps 15
number_of_tiles 1000
elseif SMALL_MAP
number_of_clumps 21
number_of_tiles 1440
elseif MEDIUM_MAP
number_of_clumps 30
number_of_tiles 2000
elseif LARGE_MAP
number_of_clumps 42
number_of_tiles 2770
elseif HUGE_MAP
number_of_clumps 50
number_of_tiles 3360
elseif GIGANTIC_MAP
number_of_clumps 60
number_of_tiles 4000
else
number_of_clumps 240
number_of_tiles 16000
endif
}
```

I found nothing else wrong in what you sent. I take for granted that `SAVANNAH` is defined in a part you did not send.

---

### 67

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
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
>   min_distance_to_players 9
>   max_distance_to_players 6
>   set_circular_placement
>   actor_area_to_place_in 8
>   terrain_to_place_on GRASS2
> }
> endif
>
> create_object BOAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 1
>   min_distance_to_players 12
>   set_circular_placement
>   find_closest
>   temp_min_distance_group_placement 6
>   min_distance_group_placement 1
>   avoid_actor_area 1337
>   if TOP  layer_to_place_on SNOW_STRONG  max_distance_to_players 14
>   elseif MIDDLE  terrain_to_place_on DIRT3  max_distance_to_players 14
>   elseif BOTTOM  terrain_to_place_on GRASS2  max_distance_to_players 14
>   endif
> }
>
> /* more resources */
>
> create_object GOLD {
>   number_of_groups 1
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   max_distance_to_players 40
>   set_circular_placement
>   avoid_actor_area 1030
>   min_distance_group_placement 4
>   max_distance_to_other_zones 2
>   avoid_forest_zone 2
>   temp_min_distance_group_placement 16
>   terrain_to_place_on DIRT3
>   place_on_specific_land_id 3478
> }
>
> create_object SHEEP {
>   number_of_groups 1
>   number_of_objects 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   max_distance_to_players 40
>   set_circular_placement
>   avoid_actor_area 1030
>   min_distance_group_placement 1
>   max_distance_to_other_zones 1
>   avoid_forest_zone 1
>   temp_min_distance_group_placement 16
>   place_on_specific_land_id 3478
> }
>
> create_object BLANKOBJECT {
>   second_object DLC_IBEX
>   number_of_objects 3
>   number_of_groups 3
>   group_placement_radius 3
>   set_loose grouping
>   set_gaia_object_only
>   set_scaling_to_player_number
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 10
>   terrain_to_place_on ICE
>   layer_to_place_on DLC_NEWSHALLOW
> }
>
> create_object DLC_IBEX {
>   number_of_groups 9320
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 8
>   terrain_to_place_on DLC_ROCK
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** In `create_object DLC_COW` the least distance, 9, is greater than the greatest, 6. The game finds no such place and lays nothing, without a word.

```rms
create_object DLC_COW {
  number_of_objects 1
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 9
  set_circular_placement
  actor_area_to_place_in 8
  terrain_to_place_on GRASS2
}
```

**2.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object SHEEP {
  number_of_groups 1
  number_of_objects 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  max_distance_to_players 40
  set_circular_placement
  avoid_actor_area 1030
  min_distance_group_placement 1
  max_distance_to_other_zones 1
  avoid_forest_zone 1
  temp_min_distance_group_placement 16
  place_on_specific_land_id 3478
}
```

**3.** `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object BLANKOBJECT {
  second_object DLC_IBEX
  number_of_objects 3
  number_of_groups 3
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_scaling_to_player_number
  min_distance_group_placement 1
  temp_min_distance_group_placement 10
  terrain_to_place_on ICE
  layer_to_place_on DLC_NEWSHALLOW
}
```

The rest of the piece is sound. The game has the last word.

---

### 68

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST land_percent 100 number_of_clumps 512 terrain_mask 1 }
>
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 1000 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 100 number_of_clumps 512 terrain_mask 1 }
>   create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 100 number_of_clumps 512 terrain_mask 1 }
> ```

**Vitruvius:** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

Put this in its place:

```rms
create_terrain BASE_TERRAIN { base_terrain BASE_FOREST_VARIATION land_percent 100 number_of_clumps 512 terrain_mask 1 }
```

Everything else may stay as it is. Generate the map and see. I take for granted that `BASE_TERRAIN`, `BASE_FOREST`, `BASE_FOREST_VARIATION` are defined in a part you did not send.

---

### 69

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain MONGOLIA_FOREST
>   {
>     base_terrain MONGOLIA_FOREST_EDGE
>     number_of_tiles 768
>     number_of_clumps 768
>   }
>
>   create_terrain KOREA_FOREST_EDGE
>   {
>     base_terrain KOREA_TERRAIN
>     number_of_tiles 280
>     number_of_clumps 16
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 0
>   }
>
>   create_terrain KOREA_FOREST { base_terrain KOREA_FOREST_EDGE land_percent 100 number_of_clumps 512 spacing_to_other_terrain_types 1 }
>   create_terrain KOREA_FOREST { base_terrain KOREA_FOREST_EDGE land_percent 100 number_of_clumps 512 Spacing_to_other_terrain_types 1 }
>   create_terrain KOREA_FOREST { base_terrain KOREA_FOREST_EDGE land_percent 100 number_of_clumps 512 spacing_to_other_terrain_types 1 }
>   create_terrain KOREA_FOREST { base_terrain KOREA_FOREST_EDGE land_percent 100 number_of_clumps 512 spacing_to_other_terrain_types 1 }
> ```

**Vitruvius:** Wrong:

```rms
create_terrain KOREA_FOREST { base_terrain KOREA_FOREST_EDGE land_percent 100 number_of_clumps 512 Spacing_to_other_terrain_types 1 }
```

Right:

```rms
create_terrain KOREA_FOREST { base_terrain KOREA_FOREST_EDGE land_percent 100 number_of_clumps 512 spacing_to_other_terrain_types 1 }
```

`Spacing_to_other_terrain_types` has capitals, and this language tells large letters from small ones. Commands are written small: `spacing_to_other_terrain_types`.

---

### 70

> **They ask:** One line here does nothing. Which?
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   97  30  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   96  29  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  lannd_position   95  27  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   95  26  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   94  25  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   93  23  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   92  22  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   91  20  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   90  19  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   89  18  clumping_factor 40 }
> create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   88  17  clumping_factor 40 }
> ```

**Vitruvius:** In `create_land` the word `lannd_position` is misspelt. It should be `land_position`. There is no error message for this, so the line simply does nothing.

Here it is as it should be:

```rms
create_land {  terrain_type MED_WATER  base_size 5  number_of_tiles 1  land_position   95  27  clumping_factor 40 }
```

Everything else may stay as it is. Generate the map and see.

---

### 71

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> if EL_DORADO
> else
>
> // NEAR STONE
>
> create_object STONE
> {
>      if STONEENOUGH
>      number_of_objects 7
>      elseif STONEGOOD
>      number_of_objects 6
>      elseif STONENOTSOGOOD
>      number_of_objects 5
>      elseif STONETOOLITTLE
>      number_of_objects 4
>      elseif STONEALMOSTGONE
>      number_of_objects 4
>      elseif RANOUTOFSTONEDAMMIT
>      number_of_objects 3
>      endif
>      group_placement_radius     2
>   set_tight grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    14
>   max_distance_to_players    18
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
>
> /* FAR STONE*/
>
> create_object STONE
> {
>      if STONEENOUGH
>      number_of_objects 7
>      elseif STONEGOOD
>      number_of_objects 6
>      elseif STONENOTSOGOOD
>      number_of_objects 5
>      elseif STONETOOLITTLE
>      number_of_objects 4
>      elseif STONEALMOSTGONE
>      number_of_objects 4
>      elseif RANOUTOFSTONEDAMMIT
>      number_of_objects 3
>      endif
>      group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       20
>   max_distance_to_players       26
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> endif
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* NEAR STONE */
```

**2.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object STONE
{
     if STONEENOUGH
     number_of_objects 7
     elseif STONEGOOD
     number_of_objects 6
     elseif STONENOTSOGOOD
     number_of_objects 5
     elseif STONETOOLITTLE
     number_of_objects 4
     elseif STONEALMOSTGONE
     number_of_objects 4
     elseif RANOUTOFSTONEDAMMIT
     number_of_objects 3
     endif
     group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    14
  max_distance_to_players    18
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

**3.** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

```rms
/* FAR STONE */
```

**4.** The block of `create_object STONE` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_object STONE
{
     if STONEENOUGH
     number_of_objects 7
     elseif STONEGOOD
     number_of_objects 6
     elseif STONENOTSOGOOD
     number_of_objects 5
     elseif STONETOOLITTLE
     number_of_objects 4
     elseif STONEALMOSTGONE
     number_of_objects 4
     elseif RANOUTOFSTONEDAMMIT
     number_of_objects 3
     endif
     group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       20
  max_distance_to_players       26
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

Everything else may stay as it is. Generate the map and see.

---

### 72

> **They ask:** Something in here is broken.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_A
> {
>   base_terrain                   DIRT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   DIRT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain WOODIES
> {
>   base_terrain                   LAYER_A
>   land_percent                   6
>   number_of_clumps               34
> spacing_to_other_terrain_types 4
> set_avoid_player_start_areas
> }
>
> create_terrain LAYER_A
> {
>   base_terrain                   GRASS
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain WOODIES
> {
>   base_terrain                   GRASS3
>   land_percent                   100
>   number_of_tiles 900
>   number_of_clumps               1000
> }
>
> create_terrain WOODIES
> {
>   base_terrain                   GRASS3
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain MELCINA
> {
>   base_terrain                   SHALLOW
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain MELCINA
> {
>   base_terrain                   SHALLOW
>   land_percent                   100
>   number_of_clumps               1000
> }
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain WOODIES` has both. Keep one. I kept the percentage, for that grows with the size of the map.

Here it is as it should be:

```rms
create_terrain WOODIES
{
  base_terrain                   GRASS3
  land_percent                   100
  number_of_clumps               1000
}
```

Everything else may stay as it is. Generate the map and see.

---

### 73

> **They ask:** Please check this before I share the map.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 46
>   max_distance_to_players 47
>   set_circular_placement
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 47
>   max_distance_to_players 48
>   set_circular_placement
>   resource_delta -700
> }
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 48
>   max_distance_to_players 49
>   set_circular_placement
>   resource_delta -250
> }
> ```

**Vitruvius:** This piece is sound: every one of the 3 blocks is closed, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 74

> **They ask:** Did I define this rightly?
>
> ```rms
> <PLAYER_SETUP>
>   #include_drs includes/preliminaries.inc
>   #include_drs includes/gaia_civilisation.inc
>
>   #define WATER_POND
>   #include_drs includes/water_preset.inc
>   water_definition WATER_PRESET
>
>   random_placement
>   ai_info_map_type ARABIA 0 0
>
>   if CONFINED_SETUP
>     #const CONFINED_INCREASE 1.2
>   else
>     const CONFINED_INCREASE 1
>   endif
>
> <LAND_GENERATION>
>   base_terrain RESTRICTIVE_TERRAIN
>
>   create_land
>   {
>     terrain_type MIDDLE_TERRAIN
>     land_percent 100
>     base_size 10
>
>     if LUDIKRIS_MAP
>       left_border 17
>       right_border 17
>       top_border 17
>       bottom_border 17
>     else
>       left_border 20
>       right_border 20
>       top_border 20
>       bottom_border 20
>     endif
>
>     land_position 50 50
>     other_zone_avoidance_distance 1
>     zone 100
>     base_elevation 4
>     land_id 420
>   }
>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 512
>     base_size 9
>     clumping_factor 15
>     top_border 8
>     left_border 8
>     right_border 8
>     bottom_border 8
>     base_elevation 2
>     other_zone_avoidance_distance 1
>
>     if MAPSIZE_MINI
>       circle_radius 27 0
>     elseif MAPSIZE_TINY
>       circle_radius 28 0
>     elseif MAPSIZE_SMALL
>       circle_radius 28 0
>     elseif MAPSIZE_MEDIUM
>       circle_radius 29 0
>     elseif MAPSIZE_NORMAL
>       circle_radius 30 0
>     elseif MAPSIZE_LARGE
>       circle_radius 31 0
>     elseif MAPSIZE_HUGE
>       circle_radius 32 0
>     elseif MAPSIZE_GIANT
>       circle_radius 32 0
>     elseif MAPSIZE_MASSIVE
>       circle_radius 32 0
>     elseif MAPSIZE_ENORMOUS
>       circle_radius 32 0
>     elseif MAPSIZE_COLOSSAL
>       circle_radius 32 0
>     elseif MAPSIZE_INCREDIBLE
>       circle_radius 32 0
>     elseif MAPSIZE_MONSTROUS
>       circle_radius 32 0
>     elseif MAPSIZE_LUDICROUS
>       circle_radius 35 0
>     endif
>   }
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

Here it is as it should be:

```rms
#const CONFINED_INCREASE 1
```

Everything else may stay as it is. Generate the map and see. I take for granted that `RESTRICTIVE_TERRAIN`, `MIDDLE_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 75

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SIEGE_WORKSHOP
> {
>   number_of_objects 999
>   set_gaia_object_only
>   temp_min_distance_group_placement 27
>   actor_area_to_place_in 8140
>   min_distance_group_placement 3
> }
>
> create_object MONASTERY
> {
>   number_of_objects 999
>   set_gaia_object_only
>   temp_min_distance_group_placement 27
>   actor_area_to_place_in 8140
>   min_distance_group_placement 3
> }
>
> create_object GUARD_TOWER
> {
>   number_of_objects 999
>   set_gaia_object_only
>   temp_min_distance_group_placement 27
>   actor_area_to_place_in 8140
> }
>
> create_object DOCK
> {
>   number_of_objects rnd(998, 1001)
>   set_gaia_object_only
>   temp_min_distance_group_placement 18
> }
>
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
>   replace_terrain WATER SHALLOW
>   terrain_cost    WATER 7
>   terrain_size    WATER 3       1
> }
> ```

**Vitruvius:** Wrong:

```rms
number_of_objects rnd(998, 1001)
```

Right:

```rms
number_of_objects rnd(998,1001)
```

The game splits the script at every space, so `rnd(998, 1001)` falls in two. Write it in one piece: `rnd(998,1001)`.

---

[Next page](wounds_v1_03.md)
