# Bug and cure: real maps, broken and mended, page 18 of 34

### 499

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP
> {
>    number_of_objects 4
> number_of_groups 1
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players 12
>    max_distance_to_players 2
> }
>
> create_object SHEEP
> {
>    number_of_objects 2
> number_of_groups 1
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players 4
>    max_distance_to_players 8
> }
>
> create_object DEER
> {
> number_of_objects 8
> number_of_groups 1
>   set_loose_grouping
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 16
> }
>
> /* NEAR GOLD */
>
> create_object GOLD
> {
>   number_of_groups 1
>   number_of_objects 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 1
> max_distance_to_other_zones 1
> }
>
> /* FAR GOLD */
>
> create_object GOLD
> {
>   number_of_groups 80
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 36
> max_distance_to_other_zones 7
> }
>
> /* NEAR STONE */
>
> create_object STONE
> {
>   number_of_groups 1
>   number_of_objects 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 1
> max_distance_to_other_zones 1
> }
>
> /* FAR STONE */
>
> create_object STONE
> {
> if TINY_MAP
>   number_of_groups 2
>   number_of_objects 4
> elseif SMALL_MAP
>   number_of_groups 3
>   number_of_objects 4
> elseif MEDIUM_MAP
>   number_of_groups 4
>   number_of_objects 5
> elseif LARGE_MAP
>   number_of_groups 5
>   number_of_objects 5
> elseif HUGE_MAP
>   number_of_groups 7
>   number_of_objects 5
> else
>   number_of_groups 8
>   number_of_objects 5
> endif
>
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 30
>   temp_min_distance_group_placement 32
> max_distance_to_other_zones 7
> }
>
> create_object OAKTREE
> {
>   number_of_objects 5
> number_of_groups 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 22
>   min_distance_group_placement 2
> }
>
> <CONNECTION_GENERATION>
> create_connect_teams_lands
> {
>   replace_terrain DESERT WATER
>   replace_terrain PALM_DESERT MED_WATER
>   terrain_cost DESERT 1
>   terrain_cost PALM_DESERT 1
>   terrain_size WATER 5 0
>   terrain_size MED_WATER 5 0
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** In `create_object SHEEP` the least distance, 12, is greater than the greatest, 2. The game finds no such place and lays nothing, without a word.

```rms
create_object SHEEP
{
   number_of_objects 4
number_of_groups 1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players 2
   max_distance_to_players 12
}
```

**2.** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

```rms
create_object DEER
{
number_of_objects 8
number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 16
}
```

**3.** `set_gaia_object_only` is missing. No player can own STONE, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object STONE
{
  number_of_groups 1
  number_of_objects 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 1
max_distance_to_other_zones 1
}
```

Nothing else here troubles me. Try it in the game.

---

### 500

> **They ask:** There is no VILLAGER on my map at all.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STUMP_TEMP {
>   number_of_objects 40
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 8
>   max_distance_to_players 25
>   temp_min_distance_group_placement 1
>   terrain_to_place_on LEAVES
> }
> create_object STUMP_TEMP {
>   number_of_objects 10
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 8
>   max_distance_to_players 25
>   temp_min_distance_group_placement 1
>   layer_to_place_on LEAVES
> }
>
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
> }
>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>     min_distance_to_players 6
>     set_circular_placement
>     find_closest
>     min_distance_group_placement 1
>   }
>   create_object VILLAGER {
>     number_of_objects 7
>     set_place_for_every_player
>     min_distance_to_players 8
>     max_distance_to_players 6
>     set_circular_placement
>   }
>   create_object CASTLE {
>     set_place_for_every_player
>     max_distance_to_players 11
>     set_circular_placement
>     min_distance_group_placement 2
>     find_closest_to_map_center
>   }
> endif
> ```

**Vitruvius:** In `create_object VILLAGER` the least distance, 8, is greater than the greatest, 6. The game finds no such place and lays nothing, without a word.

So it should stand:

```rms
create_object VILLAGER {
  number_of_objects 7
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
}
```

The rest is in order. I take for granted that `STUMP_TEMP` is defined in a part you did not send.

---

### 501

> **They ask:** check this please
>
> ```rms
> <LAND_GENERATION>
> create_land { number_of_tiles 0 base_size 2 land_position 31 36 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 32 35 terrain_type DLC_RCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 33 35 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 34 34 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 35 33 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 35 32 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 36 31 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> ```

**Vitruvius:** There is no `DLC_RCK`. The name is `DLC_ROCK`. The game does not complain of a name it does not know, so you only see it on the map.

So it should stand:

```rms
create_land { number_of_tiles 0 base_size 2 land_position 32 35 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
```

I have read it, not played it: generate it once and look.

---

### 502

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> > *[Map of 3,181 characters, whole in the lesson itself.]*

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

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

**2.** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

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

The rest of the piece is sound. The game has the last word. I take for granted that `ONGRID_PLACEHOLDER` is defined in a part you did not send.

---

### 503

> **They ask:** I ask for STONE for every player, and nobody gets any.
>
> ```rms
> <OBJECTS_GENERATION>
> /* medium gold */
> create_object GOLD {
>   number_of_objects 3
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 17
>   max_distance_to_players 28
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 6
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS3
>   temp_min_distance_group_placement 15
>   avoid_actor_area 12
> }
>
> /* near stone x2 */
> create_object STONE {
>   number_of_objects 4
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 24
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 6
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS3
>   temp_min_distance_group_placement 15
> }
> ```

**Vitruvius:** For things that belong to nobody, such as STONE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

The piece mended:

```rms
create_object STONE {
  number_of_objects 4
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 24
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 6
  avoid_forest_zone 2
  terrain_to_place_on GRASS3
  temp_min_distance_group_placement 15
}
```

The rest is in order.

---

### 504

> **They ask:** Please check this before I share the map.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHORE_FISH
> {
>   number_of_objects 100
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 7
>   set_gaia_object_only
>   set_scaling_to_map_size
> }
> create_object TUNA
> {
>   number_of_objects 100
>   set_gaia_object_only
>   min_distance_group_placement 5
>   set_scaling_to_map_size
>   max_distance_to_other_zones 3
> }
> if REGICIDE /* regicide objects */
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
> endif
> ```

**Vitruvius:** Nothing is broken here: every one of the 4 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 505

> **They ask:** Something in here is broken.
>
> ```rms
> <LAND_GENERATION>
>   base_terrain BASE_EDGE
>   enable_waves 0
>
>   create_land
>   {
>     terrain_type MIDDLE_TERRAIN
>     land_percent 100
>     base_size 1
>     top_border 38
>     bottom_border 38
>     left_border 38
>     right_border 38
>     land_position 50 50
>     land_id 420
>   }
>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 128
>     base_size 4
>     clumping_factor 15
>
>     if TINY_MAP
>       circle_radius 34 0
>     elseif SMALL_MAP
>       circle_radius 34 0
>     elseif MEDIUM_MAP
>       circle_radius 35 0
>     else if LARGE_MAP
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

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Here it is as it should be:

```rms
create_player_lands
{
  terrain_type SPAWN_TERRAIN
  number_of_tiles 128
  base_size 4
  clumping_factor 15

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

I have read it, not played it: generate it once and look. I take for granted that `BASE_EDGE`, `MIDDLE_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 506

> **They ask:** What is wrong in this part of my map?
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
>   spacinng_to_other_terrain_types 0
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
> create_terrain DLC_RAINFOREST
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
> ```

**Vitruvius:** In `create_terrain DLC_RAINFOREST` the word `spacinng_to_other_terrain_types` is misspelt. It should be `spacing_to_other_terrain_types`. There is no error message for this, so the line simply does nothing.

So it should stand:

```rms
create_terrain DLC_RAINFOREST
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 0
  land_percent                   100
  number_of_clumps               100
}
```

I found nothing else wrong in what you sent.

---

### 507

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain HILL_FOREST
>   {
>     base_terrain HILL_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     height_limits 4 5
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
>     Number_Of_Clumps 512
>     set_scale_by_groups
>     height_limits 3 5
>     terrain_mask 1
>   }
>
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 4
>     number_of_clumps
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
>   min_distance_to_players 12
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

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** A `}` has been lost at the end of `create_terrain HILL_FOREST`. Every `{` needs its partner, and here the next command begins while the block is still open.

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

**2.** Commands are written in small letters only. `Number_Of_Clumps` is not the same word as `number_of_clumps`, so the game does not know it.

```rms
create_terrain HILL_FOREST
{
  base_terrain HILL_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  height_limits 3 5
  terrain_mask 1
}
```

**3.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 36, so change it if you meant another.

```rms
create_terrain BASE_FOREST
{
  base_terrain BASE_TERRAIN
  land_percent 4
  number_of_clumps 36
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 2
  set_flat_terrain_only
  height_limits 0 0
  terrain_mask 2
}
```

**4.** In `create_terrain BLOCK_TERRAIN` stands `min_distance_to_players 12`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain BLOCK_TERRAIN
{
  base_terrain BASE_TERRAIN
  number_of_tiles 32
  number_of_clumps 6
  set_scale_by_size
  set_scale_by_groups
  set_avoid_player_start_areas 26
  spacing_to_other_terrain_types 2
  set_flat_terrain_only
  height_limits 0 0
  terrain_mask 2
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `HILL_FOREST`, `HILL_TERRAIN`, `BASE_TERRAIN`, `BASE_FOREST`, `BLOCK_TERRAIN` are defined in a part you did not send.

---

### 508

> **They ask:** Can you mend this?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_MANGROVEFOREST
> {
> base_terrain DLC_MANGROVESHALLOW
> number_of_clumps               5
> spacing_to_other_terrain_types 2
> land_percent 5
> set_scale_by_groups
> }
>
> create_terrain DLC_WATER5
> {
> base_terrain DLC_MANGROVESHALLOW
> number_of_clumps               5
> spacing_to_other_terrain_types 2
> land_percent 5
> set_scale_by_groups
> }
>
> create_terrain DLC_DESERTGRAVEL
> {
> base_terrain DLC_DRYGRASS
> number_of_clumps               1000
> land_percent 100
> terrain_mask 1
> }
>
> create_terrain DLC_DESERTGRAVEL
> {
> base_terrain DLC_DRYGRASS
> number_of_clumps               1000
> land_percent 100
> terrain_mask 1
> }
>
> create_terrain DLC_DESERTGRAVEL
> {
> base_terrain DLC_DRYGRASS
> number_of_clumps               1000
> land_percent 100
> terrain_mask 1
> }
>
> create_terrain DLC_DESERTGRAVEL
> {
> base_terrain DLC_DRYGRASS
> number_of_clumps               1000
> land_percent 100
> terrain_mask 1
> }
>
> <OBJECTS_GENERATION>
>
> /* starting heroes */
>
> /*
>
> defining heroes
>
> */
>
> #const MRNEVSKI 197
> #const MRBOYAR 878
> #const MRFRANCISCO 425
> #const MRGONZALO 427
> #const MSYODIT 1066
> const MRYEKUNO 1064
> #const MRGAJAH 1157
> #const MRJAYAVIRA 1164
>
> #const GUARD_AMAZONWARRIOR 825
> #const GUARD_AMAZONARCHER 850
>
> create_object MRGAJAH
> {
>    number_of_objects 1
>    set_place_for_every_player
>    min_distance_to_players 0
>    max_distance_to_players 3
> }
>
> if REGICIDE
>
> create_object KING
> {
>    number_of_objects 1
>    set_place_for_every_player
>    min_distance_to_players 0
>    max_distance_to_players 3
> }
>
> endif
>
> if TINY_MAP
>   if 1_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   elseif 2_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   elseif 3_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   elseif 4_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   else
>     #define MAJAPAHIT_CL_DISTANCE
>   endif
> elseif SMALL_MAP
>   if 1_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   elseif 2_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   elseif 3_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   elseif 4_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   else
>     #define MAJAPAHIT_CL_DISTANCE
>   endif
> elseif MEDIUM_MAP
>   if 1_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   elseif 2_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   elseif 3_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   elseif 4_PLAYER_GAME
>     #define MAJAPAHIT_ST_DISTANCE
>   else
>     #define MAJAPAHIT_CL_DISTANCE
>   endif
> else
>   #define MAJAPAHIT_ST_DISTANCE
> endif
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

So it should stand:

```rms
#const MRYEKUNO 1064
```

I found nothing else wrong in what you sent.

---

### 509

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
>
> /* Random Terrain Types*/
>
> base_terrain DESERT
>
> create_player_lands
> {
>      terrain_type DESERT
>      land_percent 50
>      base_size 20
>      border_fuzziness 20
>      clumping_factor 20
>      left_border 5
>      right_border 5
>      top_border 5
>      bottom_border 5
>      /* no zone given, each player in seperate zone */
>      other_zone_avoidance_distance 0
> }
>
> create_land
> {
>      terrain_type GRASS2
>      land_percent 25
>      border_fuzziness 10
>      clumping_factor 15
>      land_id 3
>      left_border 26
>      right_border 26
>      top_border 26
>      bottom_border 26
> }
> ```

**Vitruvius:** Wrong:

```rms
/* Random Terrain Types*/
```

Right:

```rms
/* Random Terrain Types */
```

`*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

---

### 510

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <OBJECTS_GENERATION>
> if SINGLE_PLAYER_VERSION
> /* for player 1 */
> create_object TRANSPORT_SHIP {
>   terrain_to_place_on DEEP_WATER
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 6
>   set_circular_placement
>   force_placement
> }
> /* for the rest */
> create_object FISHING_SHIP {
>   terrain_to_place_on SHALLOW
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 6
>   set_circular_placement
>   force_placement
> }
> else
> create_object TRANSPORT_SHIP {
>   set_place_for_every_player
>   max_distance_to_players 3
>   set_circular_placement
>   force_placement
> }
> endif
>
> /* DE relic balance */
>   create_object RELIC {
>     avoid_forest_zone 2
>     min_distance_group_placement 1
>     min_distance_to_players 10
>     set_circular_placement
>     if TINY_MAP
>        number_of_objects            5
>        temp_min_distance_group_placement 35
>     elseif SMALL_MAP
>        number_of_objects            5
>        temp_min_distance_group_placement 38
>     elseif MEDIUM_MAP
>        number_of_objects            5
>        temp_min_distance_group_placement 38
>     elseif LARGE_MAP
>        number_of_objects            7
>        temp_min_distance_group_placement 48
>     elseif HUGE_MAP
>        number_of_objects            8
>        temp_min_distance_group_placement 52
>     else
>        number_of_objects            999
>        temp_min_distance_group_placement 52
>     endif
>   }
>
> /* starting resources must be scattered around the map for nomad */
>
> create_object BERRY_TYPE {
>   number_of_objects rnd(6, 9)
>   number_of_groups 1
>   group_variance 2
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 25
>   group_placement_radius 3
>   set_tight_grouping
>   avoid_forest_zone 2
>   actor_area 101
>   actor_area_radius 15
>   min_distance_to_map_edge 4
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(6, 9)` falls in two. Write it in one piece: `rnd(6,9)`.

So it should stand:

```rms
create_object BERRY_TYPE {
  number_of_objects rnd(6,9)
  number_of_groups 1
  group_variance 2
  set_scaling_to_player_number
  set_gaia_object_only
  min_distance_group_placement 5
  temp_min_distance_group_placement 25
  group_placement_radius 3
  set_tight_grouping
  avoid_forest_zone 2
  actor_area 101
  actor_area_radius 15
  min_distance_to_map_edge 4
}
```

The rest is in order. I take for granted that `BERRY_TYPE` is defined in a part you did not send.

---

### 511

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
> if DESERT_MAP
>   terrain_type                     DIRT
> elseif FROZEN_MAP
>   terrain_type                     SNOW
> else
>   terrain_type                     GRASS
>
>   land_percent                     30
>   base_size                         7
>   zone 1
>   other_zone_avoidance_distance    5
>   border_fuzziness                 10
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> number_of_clumps               3
> spacing_to_other_terrain_types 1
> land_percent 2
>   number_of_tiles 900
> }
>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> number_of_clumps               6
> spacing_to_other_terrain_types 5
> }
> land_percent 1
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `if DESERT_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
create_player_lands
{
if DESERT_MAP
  terrain_type                     DIRT
elseif FROZEN_MAP
  terrain_type                     SNOW
else
  terrain_type                     GRASS
endif

  land_percent                     30
  base_size                         7
  zone 1
  other_zone_avoidance_distance    5
  border_fuzziness                 10
}
```

**2.** You give the size of `create_terrain MED_WATER` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain MED_WATER
{
base_terrain WATER
number_of_clumps               3
spacing_to_other_terrain_types 1
land_percent 2
}
```

**3.** `land_percent 1` stands below the `}` of `create_terrain DEEP_WATER`, outside every block, and there it means nothing. It belongs inside.

```rms
create_terrain DEEP_WATER
{
base_terrain MED_WATER
number_of_clumps               6
spacing_to_other_terrain_types 5
land_percent 1
}
```

I found nothing else wrong in what you sent.

---

### 512

> **They ask:** Are my chances right?
>
> ```rms
> <OBJECTS_GENERATION>
>  /* extra scattered animals */
> if DEATH_MATCH
> elseif DEFEND_WONDER
> else
> create_object PREDATOR_TYPE
> {
>   number_of_groups 3
>   set_loose_grouping
>   start_random
>     percent_chance 105  number_of_objects 1
>     percent_chance 25  number_of_objects 2
>   end_random
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 15
>   avoid_forest_zone 1
>   min_distance_to_players 40
>   set_circular_placement
> }
>
> create_object DEER_TYPE
> {
>   number_of_objects 4
>   group_variance 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 19
>   set_circular_placement
>   avoid_forest_zone 1
> }
>
> create_object DEER_TYPE
> {
>   number_of_groups 3
>   number_of_objects 4
>   group_variance 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 40
>   set_circular_placement
>   temp_min_distance_group_placement 15
>   avoid_forest_zone 1
> }
>
> create_object SHEEP_TYPE
> {
>   if DE_AVAILABLE else terrain_to_place_on LAND_A  endif
>   number_of_groups 3
>   number_of_objects 2
>   group_variance 0
>   set_loose_grouping
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 40
>   set_circular_placement
>   temp_min_distance_group_placement 15
>   avoid_forest_zone 1
> }
> endif
> ```

**Vitruvius:** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

Mended:

```rms
create_object PREDATOR_TYPE
{
  number_of_groups 3
  set_loose_grouping
  start_random
    percent_chance 75  number_of_objects 1
    percent_chance 25  number_of_objects 2
  end_random
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 1
  temp_min_distance_group_placement 15
  avoid_forest_zone 1
  min_distance_to_players 40
  set_circular_placement
}
```

I found nothing else wrong in what you sent. I take for granted that `PREDATOR_TYPE`, `DEER_TYPE`, `SHEEP_TYPE`, `LAND_A` are defined in a part you did not send.

---

### 513

> **They ask:** Is anything wrong here?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> { resource_delta rnd(-349,650) set_circular_placement number_of_objects 6 number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 15 max_distance_to_players 18 set_tight_grouping min_distance_group_placement 6 }
>
> create_object 有好果子吃
> { resource_delta rnd(-124,125) set_circular_placement number_of_objects 6 number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 19 max_distance_to_players 22 set_tight_grouping min_distance_group_placement 6 avoid_forest_zone 1 }
>
> create_object GOLD
> { resource_delta rnd(-799,1200) set_circular_placement number_of_objects 8 group_placement_radius 2 number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 24 max_distance_to_players 28 set_tight_grouping min_distance_group_placement 6 avoid_forest_zone 1 }
>
> create_object STONE
> { resource_delta rnd(-349,650) set_circular_placement number_of_objects 6 number_of_groups 1 set_place_for_every_player set_gaia_object_only min_distance_to_players 24 max_distance_to_players 28 set_tight_grouping min_distance_group_placement 6 avoid_forest_zone 1 }
> ```

**Vitruvius:** This piece is sound: every one of the 4 blocks is closed, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 514

> **They ask:** My editor marks a bracket in red, but I do not see why.
>
> ```rms
> <TERRAIN_GENERATION>
> #define WMASK_NOSEASONS
> #include_drs F_WaterMasking.inc
>
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 4
>   land_percent                   3
>   number_of_clumps               7
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 3
>   land_percent                   3
>   number_of_clumps               6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> }
>
> create_terrain FOREST
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 3
>   land_percent                   4
>   number_of_clumps               8
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain FOREST
> {
>   base_terrain                   DIRT3
>   spacing_to_other_terrain_types 3
>   land_percent                   4
>   number_of_clumps               6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain                   DIRT2
>   spacing_to_other_terrain_types 3
>   land_percent       2
>   number_of_clumps               6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** There is one `}` too many: the block of `create_terrain JUNGLE` is already closed when it comes.

Here it is as it should be:

```rms
create_terrain JUNGLE
{
  base_terrain                   GRASS
  spacing_to_other_terrain_types 3
  land_percent                   3
  number_of_clumps               6
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

The rest is in order.

---

### 515

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <LAND_GENERATION>
>
> base_terrain DIRT3
>
> create_player_lands
> {
>   terrain_type          DIRT3
>   land_percent          2
>   base_size            3
>   other_zone_avoidance_distance  2
>   border_fuzziness        15
>   clumping_factor          15
>   set_zone_by_team
> left_border     16
> right_border   16
> top_border    16
> bottom_border 16
> }
>
> create_land
> {
>   terrain_type          GRASS
>   land_percent          94
>   other_zone_avoidance_distance  7
>   border_fuzziness        15
>   clumping_factor          15
>
> base_elevation 4
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> /* PRIMARY FOREST */
> create_terrain FOREST
> {
>   base_terrain          GRASS
>   spacing_to_other_terrain_types  2
>   land_percent          14
>   number_of_clumps        13
>   clumping_factor          100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> // SECONDARY FOREST
> create_terrain PINE_FOREST
> {
>   base_terrain          FOREST
>   spacing_to_other_terrain_types  0
>   land_percent          20
>   number_of_clumps        5
>   clumping_factor          100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Wrong:

```rms
// SECONDARY FOREST
```

Right:

```rms
/* SECONDARY FOREST */
```

That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

---

### 516

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain GRAVEL_WET {
>   base_terrain GRAVEL_DRY
>   land_percent 100
>   number_of_clumps 999
>   if TINY_MAP      spacing_to_other_terrain_types 1
>   elseif SMALL_MAP  spacing_to_other_terrain_types 1
>   elseif MEDIUM_MAP  spacing_to_other_terrain_types 1
>   elseif LARGE_MAP  spacing_to_other_terrain_types 1
>   elseif LUDIKRIS_MAP  spacing_to_other_terrain_types 4
>   else        spacing_to_other_terrain_types 2
>   endif
> }
> create_terrain DLC_BLACK {
>   base_terrain GRAVEL_WET
>   land_percent 100
>   number_of_clumps 999
>   if TINY_MAP      spacing_to_other_terrain_types 1
>   elseif SMALL_MAP  spacing_to_other_terrain_types 1
>   elseif MEDIUM_MAP  spacing_to_other_terrain_types 1
>   else if LUDIKRIS_MAP  spacing_to_other_terrain_types 4
>   else        spacing_to_other_terrain_types 2
>   endif
> }
> create_terrain DLC_BLACK {
>   base_terrain GRAVEL_DRY
>   land_percent 100
>   number_of_clumps 999
>   terrain_mask 2
> }
> create_terrain DLC_BLACK {
>   base_terrain GRAVEL_WET
>   land_percent 100
>   number_of_clumps 999
>   terrain_mask 2
> }
> create_terrain ROCK_WET {
>   base_terrain DLC_BLACK
>   land_percent 1000
>   number_of_clumps 999
>   terrain_mask 1
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_terrain DLC_BLACK {
  base_terrain GRAVEL_WET
  land_percent 100
  number_of_clumps 999
  if TINY_MAP      spacing_to_other_terrain_types 1
  elseif SMALL_MAP  spacing_to_other_terrain_types 1
  elseif MEDIUM_MAP  spacing_to_other_terrain_types 1
  elseif LUDIKRIS_MAP  spacing_to_other_terrain_types 4
  else        spacing_to_other_terrain_types 2
  endif
}
```

**2.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain ROCK_WET {
  base_terrain DLC_BLACK
  land_percent 100
  number_of_clumps 999
  terrain_mask 1
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `GRAVEL_WET`, `GRAVEL_DRY`, `ROCK_WET` are defined in a part you did not send.

---

### 517

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
>   terrain_type DIRT3
>   land_percent 100
>   top_border 9
>   bottom_border 9
>   right_border 9
>   left_border 9
>   border_fuzziness 8
>   base_size 10
> }
>
> <ELEVATION_GENERATION>
>
> create_terrain GRASS3
> {
>   base_terrain DIRT3
>   land_percent 100
> if TINY_MAP
>     spacing_to_other_terrain_types 12
> elseif SMALL_MAP
>     spacing_to_other_terrain_types 14
> elseif MEDIUM_MAP
>     spacing_to_other_terrain_types 16
> elseif LARGE_MAP
>     spacing_to_other_terrain_types 18
> elseif HUGE_MAP
>     spacing_to_other_terrain_types 20
> elseif GIGANTIC_MAP
>     spacing_to_other_terrain_types 22
> endif
>
> }
> ```

**Vitruvius:** `create_terrain GRASS3` has no business in the section before it. Its own heading, `<TERRAIN_GENERATION>`, has been lost.

Mended:

```rms
<TERRAIN_GENERATION>
create_terrain GRASS3
{
  base_terrain DIRT3
  land_percent 100
if TINY_MAP
    spacing_to_other_terrain_types 12
elseif SMALL_MAP
    spacing_to_other_terrain_types 14
elseif MEDIUM_MAP
    spacing_to_other_terrain_types 16
elseif LARGE_MAP
    spacing_to_other_terrain_types 18
elseif HUGE_MAP
    spacing_to_other_terrain_types 20
elseif GIGANTIC_MAP
    spacing_to_other_terrain_types 22
endif

}
```

Nothing else here troubles me. Try it in the game.

---

### 518

> **They ask:** Is my comment style correct?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_B
> {
> base_terrain GRASS2
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_CRACKED
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_CRACKED
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_CRACKED
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_B
> {
> base_terrain DLC_CRACKED
> land_percent 100
> number_of_clumps 1000
> }
> create_terrain LAYER_B
> {
> base_terrain DLC_SAVANNAH
> land_percent 100
> number_of_clumps 1000
> }
> create_terrain LAYER_B
> {
> base_terrain DLC_SAVANNAH
> land_percent 100
> number_of_clumps 1000
> }
> create_terrain LAYER_B
> {
> base_terrain DLC_SAVANNAH
> land_percent 100
> number_of_clumps 1000
> }
> create_terrain LAYER_B
> {
> base_terrain DLC_SAVANNAH
> land_percent 100
> number_of_clumps 1000
> }
>
> // individual forests - end
>
> create_terrain LAYER_A
> {
> base_terrain LAYER_B
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain WOODIES
> {
> base_terrain DESERT
> land_percent 8
> number_of_clumps 16
> spacing_to_other_terrain_types 1
> set_avoid_player_start_areas
> set_scale_by_groups
> }
>
> create_terrain LAYER_A
> {
> base_terrain DESERT
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_A
> {
> base_terrain DESERT
> land_percent 100
> number_of_clumps 1000
> }
> ```

**Vitruvius:** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

The piece mended:

```rms
/* individual forests - end */
```

Nothing else here troubles me. Try it in the game.

---

### 519

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
> create_player_lands
> {
>   land_id 2
>   terrain_type DIRT3
>   land_percent 100
>   top_border 9
>   bottom_border 9
>   right_border 9
>   left_border 9
>   border_fuzziness 8
>   base_size 10
> }
>
> <ELEVATION_GENERATION>
>
> <TERRAIN_GENERATION>
> create_terrain GRASS3
> {
>   base_terrain DIRT3
>   land_percent 100
>   if TINY_MAP
>     spacing_to_other_terrain_types 12
>   elseif SMALL_MAP
>     spacing_to_other_terrain_types 14
>   elseif MEDIUM_MAP
>     spacing_to_other_terrain_types 16
>   elseif LARGE_MAP
>     spacing_to_other_terrain_types 18
>   elseif HUGE_MAP
>     spacing_to_other_terrain_types 20
>   elseif GIGANTIC_MAP
>     spacing_to_other_terrain_types 22
>   endif
> }
> create_terrain SHALLOW
> {
>   base_terrain GRASS3
>   land_percent 100
>   if TINY_MAP
>     spacing_to_other_terrain_types 17
>   elseif SMALL_MAP
>     spacing_to_other_terrain_types 19
>   elseif MEDIUM_MAP
>     spacing_to_other_terrain_types 21
>   elseif LARGE_MAP
>     spacing_to_other_terrain_types 23
>   elseif HUGE_MAP
>     spacing_to_other_terrain_types 26
>   elseif GIGANTIC_MAP
>     spacing_to_other_terrain_types 29
>   endif
> }
> create_terrain LEAVES
> {
>   base_terrain SHALLOW
>   land_percent 100
>   if TINY_MAP
>     spacing_to_other_terrain_types 12
>   elseif SMALL_MAP
>     spacing_to_other_terrain_types 15
>   elseif MEDIUM_MAP
>     spacing_to_other_terrain_types 19
>   elseif LARGE_MAP
>     spacing_to_otheer_terrain_types 23
>   elseif HUGE_MAP
>     spacing_to_other_terrain_types 27
>   elseif GIGANTIC_MAP
>     spacing_to_other_terrain_types 30
>   endif
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain DIRT3
>   land_percent 10
>   number_of_clumps 100
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> create_terrain FOREST
> {
>   base_terrain GRASS3
>   land_percent 6
>   number_of_clumps 350
>   set_scale_by_groups
>   spacing_to_other_terrain_types 1
>   set_avoid_player_start_areas
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
  terrain_type DIRT3
  land_percent 100
  top_border 9
  bottom_border 9
  right_border 9
  left_border 9
  border_fuzziness 8
  base_size 10
}
```

**2.** `spacing_to_otheer_terrain_types` is no command; the name is `spacing_to_other_terrain_types`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_terrain LEAVES
{
  base_terrain SHALLOW
  land_percent 100
  if TINY_MAP
    spacing_to_other_terrain_types 12
  elseif SMALL_MAP
    spacing_to_other_terrain_types 15
  elseif MEDIUM_MAP
    spacing_to_other_terrain_types 19
  elseif LARGE_MAP
    spacing_to_other_terrain_types 23
  elseif HUGE_MAP
    spacing_to_other_terrain_types 27
  elseif GIGANTIC_MAP
    spacing_to_other_terrain_types 30
  endif
}
```

Everything else may stay as it is. Generate the map and see.

---

### 520

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
> if EW_DARK
> create_object PH_NEUTRAL_OFF /* Near Positioner */
> {
>   set_place_for_every_player
>   set_gaia_object_only
>   number_of_objects rnd(4, 7)
>   min_distance_to_players 1
>   max_distance_to_players 1
>   find_closest
>   actor_area 5100
>   actor_area_radius 0
> }
> create_object PH_NEUTRAL_OFF /* Villager Avoider */
> {
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 1
>   max_distance_to_players 1
>   find_closest
>   actor_area 5101
>   actor_area_radius 0
>   avoid_actor_area 5100 /* Near Positioner */
> }
> create_object PH_NEUTRAL_OFF /* Far Positioner */
> {
>   set_place_for_every_player
>   set_gaia_object_only
>   number_of_objects 5
>   min_distance_to_players 2
>   max_distance_to_players 2
>   temp_min_distance_group_placement 1
>   find_closest
>   actor_area 5103
>   actor_area_radius 1
> }
> create_object PH_NEUTRAL_OFF /* Blocking Seventh Villager */
> {
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 2
>   max_distance_to_players 2
>   find_closest
>   actor_area 5104
>   actor_area_radius 0
>   avoid_actor_area 5103 /* Far Positioner */
> }
> endif
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(4, 7)` falls in two. Write it in one piece: `rnd(4,7)`.

Put this in its place:

```rms
create_object PH_NEUTRAL_OFF /* Near Positioner */
{
  set_place_for_every_player
  set_gaia_object_only
  number_of_objects rnd(4,7)
  min_distance_to_players 1
  max_distance_to_players 1
  find_closest
  actor_area 5100
  actor_area_radius 0
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `PH_NEUTRAL_OFF` is defined in a part you did not send.

---

### 521

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <OBJECTS_GENERATION>
> /* tree circles */
> create_object BLANKOBJECT {
>   number_of_objects rnd(290,440)
>   set_gaia_object_only
>   set_place_for_every_player
>   find_closest
>   min_distance_to_players 13
>   actor_area 6013
>   actor_area_radius 0
> }
> create_object BIRCH_TREE {
>   set_place_for_every_player
>   set_gaia_object_only
>   number_of_objects 27
>   temp_min_distance_group_placement 2
>   min_distance_to_players 13
>   avoid_actor_area 6013
>   find_closest
>   resource_delta 100
>
> create_object BLANKOBJECT {
>   number_of_objects rnd(20,40)
>   set_gaia_object_only
>   set_place_for_every_player
>   find_closest
>   min_distance_to_players 3
>   actor_area 6003
>   actor_area_radius 0
> }
> create_object BIRCH_TREE {
>   set_place_for_every_player
>   set_gaia_object_only
>   number_of_objects 5
>   temp_min_distance_group_placement 3
>   min_distance_to_players 3
>   avoid_actor_area 6003
>   find_closest
>   resource_delta 100
> }
>
> create_object BLANKOBJECT {
>   number_of_objects rnd(240,320)
>   place_on_specific_land_id 11
>   set_gaia_object_only
>   find_closest
>   min_distance_to_players 11
>   actor_area 6011
>   actor_area_radius 0
> }
> ```

**Vitruvius:** `create_object BIRCH_TREE` has no closing `}`. That one sign keeps the commands apart.

So it should stand:

```rms
create_object BIRCH_TREE {
  set_place_for_every_player
  set_gaia_object_only
  number_of_objects 27
  temp_min_distance_group_placement 2
  min_distance_to_players 13
  avoid_actor_area 6013
  find_closest
  resource_delta 100
}
```

I found nothing else wrong in what you sent.

---

### 522

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <ELEVATION_GENERATION>
>
>   create_elevation 3
>   {
>   clumping_factor 15
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     if TINY_MAP
>       number_of_tiles 717
>       number_of_clumps 90
>     elseif SMALL_MAP
>       number_of_tiles 1075
>       number_of_clumps 134
>     elseif MEDIUM_MAP
>       number_of_tiles 1434
>       number_of_clumps 179
>     elseif LARGE_MAP
>       number_of_tiles 2048
>       number_of_clumps 256
>     elseif HUGE_MAP
>       number_of_tiles 2458
>       number_of_clumps 307
>     elseif GIGANTIC_MAP
>       number_of_tiles 2970
>       number_of_clumps 371
>     elseif LUDIKRIS_MAP
>       number_of_tiles 11776
>       number_of_clumps 1472
>     endif
>   }
>
>   create_elevation 0
>   {
>     enable_balanced_elevation
>     base_terrain PLACEHOLDER_TERRAIN
>
>     if 2_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 3_PLAYER_GAME
>       number_of_tiles 0
>       numberof_clumps 0
>     elseif 4_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 5_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 6_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 7_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 8_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     endif
>   }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** In `create_elevation 3` stands `clumping_factor 15`, a word for `create_land` or `create_terrain`. `create_elevation` does not know it.

```rms
create_elevation 3
{
  enable_balanced_elevation
  base_terrain BASE_TERRAIN

  if TINY_MAP
    number_of_tiles 717
    number_of_clumps 90
  elseif SMALL_MAP
    number_of_tiles 1075
    number_of_clumps 134
  elseif MEDIUM_MAP
    number_of_tiles 1434
    number_of_clumps 179
  elseif LARGE_MAP
    number_of_tiles 2048
    number_of_clumps 256
  elseif HUGE_MAP
    number_of_tiles 2458
    number_of_clumps 307
  elseif GIGANTIC_MAP
    number_of_tiles 2970
    number_of_clumps 371
  elseif LUDIKRIS_MAP
    number_of_tiles 11776
    number_of_clumps 1472
  endif
}
```

**2.** `numberof_clumps` is no command; the name is `number_of_clumps`. The game says nothing about it: it passes over the word, and the setting is lost.

```rms
create_elevation 0
{
  enable_balanced_elevation
  base_terrain PLACEHOLDER_TERRAIN

  if 2_PLAYER_GAME
    number_of_tiles 0
    number_of_clumps 0
  elseif 3_PLAYER_GAME
    number_of_tiles 0
    number_of_clumps 0
  elseif 4_PLAYER_GAME
    number_of_tiles 0
    number_of_clumps 0
  elseif 5_PLAYER_GAME
    number_of_tiles 0
    number_of_clumps 0
  elseif 6_PLAYER_GAME
    number_of_tiles 0
    number_of_clumps 0
  elseif 7_PLAYER_GAME
    number_of_tiles 0
    number_of_clumps 0
  elseif 8_PLAYER_GAME
    number_of_tiles 0
    number_of_clumps 0
  endif
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `BASE_TERRAIN` is defined in a part you did not send.

---

### 523

> **They ask:** Why has my `number_of_clumps` no effect?
>
> > *[Map of 3,195 characters, whole in the lesson itself.]*

**Vitruvius:** The block of `create_terrain RESOURCE_TERRAIN` is closed one line too early, and `number_of_clumps 512` is left outside. A setting counts only between the braces.

Mended:

```rms
create_terrain RESOURCE_TERRAIN
{
  base_terrain PLACEHOLDER_TERRAIN
  land_percent 100
  number_of_clumps 512
}
```

I have read it, not played it: generate it once and look. I take for granted that `RESOURCE_TERRAIN`, `BASE_TERRAIN`, `RESOURCE_TERRAIN_BLEND` are defined in a part you did not send.

---

### 524

> **They ask:** Please check this before I share the map.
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
> elseif CAPTAINFINBAD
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

**Vitruvius:** This piece is sound: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 525

> **They ask:** Is a comment able to break a map?
>
> > *[Map of 4,616 characters, whole in the lesson itself.]*

**Vitruvius:** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

The piece mended:

```rms
/* PH WATER MASKING */
```

The rest is in order.

---

### 526

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
>     create_object NERITIC_A
>     {
>       number_of_objects rnd(4095, 4098)
>       temp_min_distance_group_placement 26
>
>       actor_area 400
>       actor_area_radius 6
>
>       avoid_actor_area 70 /* Primary Shrubbery */
>       avoid_actor_area 700 /* Default Shrub Spacer */
>     }
>
>     create_object NERITIC_A
>     {
>       number_of_objects 4096
>       temp_min_distance_group_placement 12
>
>       actor_area 401
>       actor_area_radius 2
>
>       avoid_actor_area 70 /* Primary Shrubbery */
>       avoid_actor_area 400 /* Neritic */
>       avoid_actor_area 700 /* Default Shrub Spacer */
>     }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(4095, 4098)` falls in two. Write it in one piece: `rnd(4095,4098)`.

Mended:

```rms
create_object NERITIC_A
{
  number_of_objects rnd(4095,4098)
  temp_min_distance_group_placement 26

  actor_area 400
  actor_area_radius 6

  avoid_actor_area 70 /* Primary Shrubbery */
  avoid_actor_area 700 /* Default Shrub Spacer */
}
```

The rest of the piece is sound. The game has the last word.

---

### 527

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 24
>   max_distance_to_players 24
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 25
>   max_distance_to_players
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 26
>   max_distance_to_players 26
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_scaling_to_map_size
>   min_distance_to_players 27
>   max_distance_to_players 27
>   resource_delta -700
> }
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 28
>   max_distance_to_players 28
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 29
>   max_distance_to_players 29
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 30
>   max_distance_to_players 30
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 31
>   max_distance_to_players 31
>   resource_delta -700
> }
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 32
>   max_distance_to_players 32
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 33
>   max_distance_to_players 33
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 34
>   max_distance_to_players 34
>   resource_delta -25
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `max_distance_to_players` stands there without its number. It needs one. Which you had, I cannot see; I wrote 25, so change it if you meant another.

```rms
create_object REED_TREE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 25
  max_distance_to_players 25
  resource_delta 50
}
```

**2.** `set_gaia_object_only` is missing. No player can own GOLD, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object GOLD
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 27
  max_distance_to_players 27
  resource_delta -700
}
```

The rest is in order. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 528

> **They ask:** I think I mistyped a name somewhere.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LEAVES { base_terrain GRASS land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain MEDITERRANEAN_FOREST { base_terrain LEAVES land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain LEAVES { base_terrain GRASS land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain MEDITERRANEAN_FOREST { base_terrain LEAVES land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain LEAVES { base_terrain GRASS land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain MEDITERRANEAN_FOREST { base_terrain LEAVES land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain LEAVES { base_terrain GRASS land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain MEDITERRANENA_FOREST { base_terrain LEAVES land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
>
> /* player island terrains */
> create_terrain DIRT { base_terrain DESERT land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 5 terrain_mask 1 }
> create_terrain DLC_DRYGRASS { base_terrain DESERT land_percent 5 number_of_clumps 12 set_scale_by_size terrain_mask 1 }
> ```

**Vitruvius:** `MEDITERRANENA_FOREST` is a slip for `MEDITERRANEAN_FOREST`. Names must be right to the last letter, and the game gives no warning.

So it should stand:

```rms
create_terrain MEDITERRANEAN_FOREST { base_terrain LEAVES land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
```

The rest of the piece is sound. The game has the last word.

---

### 529

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SEA_ROCKS_2 {
>   number_of_objects 11
>   place_on_specific_land_id 2
>   find_closest
> }
> create_object SEA_ROCKS_2 {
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
>   Number_Of_Groups 40
>   number_of_objects 1
>   terrain_to_place_on DLC_DESERTGRAVEL
>   temp_min_distance_group_placement 3
> }
> ```

**Vitruvius:** Wrong:

```rms
Number_Of_Groups 40
```

Right:

```rms
number_of_groups 40
```

Commands are written in small letters only. `Number_Of_Groups` is not the same word as `number_of_groups`, so the game does not know it.

---

[Next page](wounds_v1_19.md)
