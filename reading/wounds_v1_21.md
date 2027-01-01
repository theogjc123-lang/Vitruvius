# Bug and cure: real maps, broken and mended, page 21 of 34

### 588

> **They ask:** There is no STONE on my map at all.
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
>   min_distance_to_players 49
>   max_distance_to_players 48
>   set_circular_placement
>   resource_delta -250
> }
> ```

**Vitruvius:** `STONE` must lie at least 49 tiles from the players and at most 48. No tile does both, so none is placed. The two numbers have changed places.

Here it is as it should be:

```rms
create_object STONE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 48
  max_distance_to_players 49
  set_circular_placement
  resource_delta -250
}
```

The rest is in order.

---

### 589

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>   ai_info_map_type ARABIA 0 0 0
>
> start random
> percent_chance 50
> #define SAVCA
> percent_chance 50
> #define POUST
> end_random
>
> <LAND_GENERATION>
> base_terrain LEAVES
>
> #const DIRT4 42
> #const SAVANNAH 41
>
> if HUGE_MAP
>
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size 28
>      land_position 99 99
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(24,26)
>      land_position 95 99
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(22,24)
>      land_position 90 99
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(21,23)
>      land_position 85 99
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(20,22)
>      land_position 80 99
>      zone 1
> }
>
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(24,26)
>      land_position 99 95
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(22,24)
>      land_position 99 90
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(21,23)
>      land_position 99 85
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(20,22)
>      land_position 99 80
>      zone 1
> }
>
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size 28
>      land_position 1 1
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(24,26)
>      land_position 5 1
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(22,24)
>      land_position 10 1
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(21,23)
>      land_position 15 1
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(20,22)
>      land_position 20 1
>      zone 1
> }
>
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(24,26)
>      land_position 1 5
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(22,24)
>      land_position 1 10
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(21,23)
>      land_position 1 15
>      zone 1
> }
> create_land
> {
>      terrain_type LEAVES
>      land_percent 0
>      base_size rnd(20,22)
>      land_position 1 20
>      zone 1
> }
> endif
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

### 590

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_A
> {
> base_terrain LAYER_C
> spacing_to_other_terrain_types 0
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_A
> {
> base_terrain LAYER_C
> spacing_to_other_terrain_types 0
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain LAYER_A
> {
> base_terrain LAYER_C
> spacing_to_other_terrain_types 0
> land_percent 100
> number_of_clummps 1000
> }
>
> create_terrain WOODIES_B
> {
> base_terrain LAYER_B
> spacing_to_other_terrain_types 5
> land_percent 1
> number_of_clumps 3
> set_avoid_player_start_areas
> set_scale_by_groups
> }
>
> create_terrain WOODIES
> {
> base_terrain LAYER_A
> land_percent 60
> number_of_clumps 9999
> set_avoid_player_start_areas 20
> set_scale_by_groups
> spacing_to_other_terrain_types 3
> }
>
> create_terrain LAYER_C
> {
> base_terrain LAYER_A
> number_of_clumps 12
> spacing_to_other_terrain_types 0
> land_percent 10
> set_scale_by_groups
> }
> ```

**Vitruvius:** `number_of_clummps` is no command; the name is `number_of_clumps`. The game says nothing about it: it passes over the word, and the setting is lost.

Put this in its place:

```rms
create_terrain LAYER_A
{
base_terrain LAYER_C
spacing_to_other_terrain_types 0
land_percent 100
number_of_clumps 1000
}
```

I have read it, not played it: generate it once and look.

---

### 591

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> if TINY_MAP
>
> <CONNECTION_GENERATION>
>
> create_connect_all_players_land
> {
>   replace_terrain WATER PINE_FOREST
>   replace_terrain MED_WATER PINE_FOREST
>   replace_terrain DEEP_WATER PINE_FOREST
>   replace_terrain BEACH PINE_FOREST
>   terrain_cost WATER 7
>   terrain_cost MED_WATER 9
>   terrain_cost DEEP_WATER 15
>   terrain_cost GRASS 3
>   terrain_cost FOREST 7
>   terrain_cost PINE_FOREST 7
>   terrain_cost BEACH 7
>   terrain_cost DESERT 1
>   terrain_size WATER 15 1
>   terrain_size MED_WATER 15 1
>   terrain_size DEEP_WATER 15 1
>   terrain_size BEACH 15 1
>   terrain_size GRASS 0 0
>   terrain_size FOREST 0 0
> }
> terrain_size PINE_FOREST 0 0
> else
>
> <CONNECTION_GENERATION>
>
> create_connect_all_players_land /*or create_connect_teams_lands or create_connect_all_lands */
> {
>      replace_terrain BEACH PINE_FOREST
>      replace_terrain PINE_FOREST PINE_FOREST
>      replace_terrain WATER PINE_FOREST
>      replace_terrain MED_WATER PINE_FOREST
>      terrain_cost PINE_FOREST 2
>      terrain_cost WATER 7
>      terrain_cost MED_WATER 9
>      terrain_size PINE_FOREST 21 0
> }
> endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The block of `create_connect_all_players_land` is closed one line too early, and `terrain_size PINE_FOREST 0 0` is left outside. A setting counts only between the braces.

```rms
create_connect_all_players_land
{
  replace_terrain WATER PINE_FOREST
  replace_terrain MED_WATER PINE_FOREST
  replace_terrain DEEP_WATER PINE_FOREST
  replace_terrain BEACH PINE_FOREST
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost GRASS 3
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost BEACH 7
  terrain_cost DESERT 1
  terrain_size WATER 15 1
  terrain_size MED_WATER 15 1
  terrain_size DEEP_WATER 15 1
  terrain_size BEACH 15 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

**2.** Between `/*` and the first word a space is missing. Without it this is no remark to the game.

```rms
/* or create_connect_teams_lands or create_connect_all_lands */
```

I found nothing else wrong in what you sent.

---

### 592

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

The piece mended:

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

The rest is in order. I take for granted that `ANTIQUITY_TRANSPORT_WRECK`, `ANTIQUITY_GALLEY_WRECK` are defined in a part you did not send.

---

### 593

> **They ask:** My map behaves oddly. Is it this part?
>
> ```rms
> <LAND_GENERATION>
> base_terrain BASE_FOREST
>
> /* Fill in center */
> create_land {
>   terrain_type CENTER_TERRAIN_TYPE
>   land_percent 100
>   left_border 18
>   right_border 18
>   top_border 18
>   bottom_border 18
>   border_fuzziness 100
>   land_position 50 50
>   zone 1
>   if TINY_MAP  circle_radius 34 0  base_size 30
>   elseif SMALL_MAP circle_radius 35 0  base_size 36
>   elseif MEDIUM_MAP circle_radius 37 0  base_size 42
>   elseif LARGE_MAP circle_radius 39 0  base_size 50
>   elseif HUGE_MAP circle_radius 40 0  base_size 55
>   elseif GIGANTIC_MAP circle_radius 40 0  base_size 60
>   elseif LUDIKRIS_MAP circle_radius 40 0  base_size 120
>   endif
>   other_zone_avoidance_distance 0
> }
>
> create_player_lands {
>   if LUDIKRIS_MAP base_size 25  number_of_tiles 5000
>   else base_size 16  number_of_tiles 2000
>   endif
>   terrain_type LAND_BASE_TILE
>   left_border 3 right_border 3 top_border 3 bottom_border 3
>   border_fuzziness 25
>   other_zone_avoidance_distance 15
> }
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> create_terrain FOREST_PATCH {
>   base_terrain CENTER_TERRAIN_TYPE
>   spacing_to_other_terrain_types 5
>   land_percent 1
>   number_of_clumps 3
>   set_scale_by_groups
>   set_avoid_player_start_areas 30
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 3 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `BASE_FOREST`, `CENTER_TERRAIN_TYPE`, `LAND_BASE_TILE`, `FOREST_PATCH` are defined in a part you did not send. So I change nothing. I will not invent a fault to please you.

---

### 594

> **They ask:** There is no DEER on my map at all.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER
> {
>   number_of_objects 5
>   number_of_groups 1
>   set_place_for_every_player
>   set_gaia_object_only
>   set_loose_grouping
>   terrain_to_place_on GRASS2
>   min_distance_group_placement 3
>   min_distance_to_players 20
>   max_distance_to_players 10
>   temp_min_distance_group_placement 15
> }
>
> create_object STONE
> {
>   number_of_objects 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   terrain_to_place_on GRASS2
>   min_distance_group_placement 3
>   min_distance_to_players 10
>   max_distance_to_players 25
>   temp_min_distance_group_placement 10
> }
>
> create_object GOLD /* primary */
> {
>   number_of_objects 7
>   set_tight_grouping
>   group_placement_radius 4
>   set_gaia_object_only
>   set_scaling_to_player_number
>   min_distance_group_placement 11
>   temp_min_distance_group_placement 15
>   min_distance_to_players 15
>   terrain_to_place_on DIRT
> }
> ```

**Vitruvius:** `DEER` must lie at least 20 tiles from the players and at most 10. No tile does both, so none is placed. The two numbers have changed places.

Mended:

```rms
create_object DEER
{
  number_of_objects 5
  number_of_groups 1
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  terrain_to_place_on GRASS2
  min_distance_group_placement 3
  min_distance_to_players 10
  max_distance_to_players 20
  temp_min_distance_group_placement 15
}
```

I have read it, not played it: generate it once and look.

---

### 595

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> /* =================================================================================================== */
> <PLAYER_SETUP>
> random_placement
> ai_info_map_type GOLD_RUSH 0 0 0
> behavior_version 1
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain DESERT
>
> create_player_lands {
>   terrain_type DESERT
>   number_of_tiles 0
>   base_size 14
>   base_elevation 7
>   circle_radius 38 0
>   zone 1
> }
>
> // center
> create_land {
>   terrain_type DIRT
>   land_percent 100
>   base_size 1
>   top_border 40
>   right_border 40
>   left_border 40
>   bottom_border 40
>   border_fuzziness 100
>   land_position 50 50
>   land_id 2
> }
>
> /* =================================================================================================== */
> <ELEVATION_GENERATION>
>
> create_elevation 7 {
>   base_terrain DESERT
>   set_scale_by_size
>   number_of_tiles 99999
>   number_of_clumps 999
>   if TINY_MAP      spacing 4
>   elseif SMALL_MAP  spacing 5
>   elseif MEDIUM_MAP  spacing 6
>   elseif LARGE_MAP  spacing 7
>   elseif HUGE_MAP    spacing 7
>   elseif GIGANTIC_MAP  spacing 7
>   elseif LUDIKRIS_MAP  spacing 13
>   endif
>   enable_balanced_elevation
> }
> ```

**Vitruvius:** Wrong:

```rms
// center
```

Right:

```rms
/* center */
```

`//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

---

### 596

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD
> {
>   number_of_objects        5
>   group_placement_radius      3
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players      10
>   max_distance_to_players      18
>   min_distance_group_placement  3
> max_distance_to_other_zones  7
> }
>
> /* BAA BAA
> create_object SHEEP
> {
>   number_of_objects        4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      11
>   max_distance_to_players      9
> }
>
> create_object SHEEP
> {
>   number_of_groups        1
>   number_of_objects        2
>   set_loose_grouping
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      13
>   max_distance_to_players      19
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `set_gaia_object_only` is missing. No player can own GOLD, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object GOLD
{
  number_of_objects        5
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      18
  min_distance_group_placement  3
max_distance_to_other_zones  7
}
```

**2.** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

```rms
/* BAA BAA */
```

**3.** In `create_object SHEEP` the least distance, 11, is greater than the greatest, 9. The game finds no such place and lays nothing, without a word.

```rms
create_object SHEEP
{
  number_of_objects        4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      9
  max_distance_to_players      11
}
```

**4.** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

```rms
create_object SHEEP
{
  number_of_groups        1
  number_of_objects        2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      13
  max_distance_to_players      19
}
```

The rest of the piece is sound. The game has the last word.

---

### 597

> **They ask:** Do capitals matter in a map script?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SHALLOWS
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 2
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
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain SHALLOWS
>     land_percent (160 * MAPSCALE_MODIFIER)
>     number_of_clumps (160 * MAPSCALE_MODIFIER)
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** `Terrain_Mask` has capitals, and this language tells large letters from small ones. Commands are written small: `terrain_mask`.

The piece mended:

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

The rest is in order.

---

### 598

> **They ask:** The players have no Town Center any more! I only gave their lands a number.
>
> ```rms
> <PLAYER_SETUP>
> random_placement
>
> /* ****************************************************** */
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
>   land_id 4
>   terrain_type  GRASS
>   land_percent                     18
>   base_size                        13
>   border_fuzziness                 15
>   clumping_factor                  15
>   other_zone_avoidance_distance    20
> }
>
> create_land
> {
>   terrain_type  GRASS2
>   land_percent                     100
>   other_zone_avoidance_distance    5
>   land_id                          230
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
> create_terrain FOREST
> {
>   base_terrain  GRASS
>   land_percent                   4
>   number_of_clumps               6
>   clumping_factor                25
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain FOREST
> {
>   base_terrain  GRASS2
>   land_percent                   11
>   number_of_clumps               8
>   clumping_factor                25
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

Mended:

```rms
create_player_lands
{
  terrain_type  GRASS
  land_percent                     18
  base_size                        13
  border_fuzziness                 15
  clumping_factor                  15
  other_zone_avoidance_distance    20
}
```

I found nothing else wrong in what you sent.

---

### 599

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 40
>   max_distance_to_players 30
>   set_circular_placement
>   min_distance_group_placement 1
> }
>
> create_object PALMTREE {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distace_to_players 4
>   max_distance_to_players 6
>   set_circular_placement
>   min_distance_group_placement 1
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** In `create_object WOLF` the least distance, 40, is greater than the greatest, 30. The game finds no such place and lays nothing, without a word.

```rms
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 30
  max_distance_to_players 40
  set_circular_placement
  min_distance_group_placement 1
}
```

**2.** In `create_object PALMTREE` the word `min_distace_to_players` is misspelt. It should be `min_distance_to_players`. There is no error message for this, so the line simply does nothing.

```rms
create_object PALMTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  set_circular_placement
  min_distance_group_placement 1
}
```

The rest is in order.

---

### 600

> **They ask:** I want 3 to 6 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> if HUGE_MAP
> create_object GOLD
> {
>   number_of_groups           4
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> if GIGANTIC_MAP
> create_object GOLD
> {
>   number_of_groups           5
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> /* EXTRA STONE */
>
> if TINY_MAP
> create_object STONE
> {
>   number_of_groups           1
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> if SMALL_MAP
> create_object STONE
> {
>   number_of_groups           1
>   number_of_objects          rnd(3, 6)
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> if MEDIUM_MAP
> create_object STONE
> {
>   number_of_groups           2
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> if LARGE_MAP
> create_object STONE
> {
>   number_of_groups           3
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> if HUGE_MAP
> create_object STONE
> {
>   number_of_groups           4
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> if GIGANTIC_MAP
> create_object STONE
> {
>   number_of_groups           5
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  4
> }
> endif
>
> create_object HAWK
> {
>    number_of_objects         7
>    set_scaling_to_map_size
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(3, 6)` falls in two. Write it in one piece: `rnd(3,6)`.

So it should stand:

```rms
create_object STONE
{
  number_of_groups           1
  number_of_objects rnd(3,6)
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  4
}
```

Nothing else here troubles me. Try it in the game.

---

### 601

> **They ask:** The name I defined is not known further down.
>
> ```rms
> <LAND_GENERATION>
>   base_terrain ELEVATION_TERRAIN
>
>   create_land
>   {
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
>     base_size 0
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
>     const BORDER_CONSTRAINT 24
>   elseif MAPSIZE_ENORMOUS
>     #const BORDER_CONSTRAINT 24
>   elseif MAPSIZE_COLOSSAL
>     #const BORDER_CONSTRAINT 23
>   elseif MAPSIZE_INCREDIBLE
>     #const BORDER_CONSTRAINT 23
>   elseif MAPSIZE_MONSTROUS
>     #const BORDER_CONSTRAINT 22
>   elseif MAPSIZE_LUDICROUS
>     #const BORDER_CONSTRAINT 22
>   endif
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

So it should stand:

```rms
#const BORDER_CONSTRAINT 24
```

The rest of the piece is sound. The game has the last word. I take for granted that `ELEVATION_TERRAIN`, `PIT_TERRAIN` are defined in a part you did not send.

---

### 602

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object OAKTREE
> {
>   number_of_objects      6
>   min_distance_to_players    3
>   max_distance_to_players    9
>   set_place_for_every_player
>   set_gaia_object_only
> }
>
> create_object DEER
> {
>   number_of_groups      2
>   number_of_objects      7
>   min_distance_group_placement    10
>   set_place_for_every_player
>   min_distance_to_players    18
>   max_distance_to_players    15
>   set_gaia_object_only
>   min_distance_group_placement    3
> }
>
> create_object SHEEP
> {
>   number_of_groups      1
>   number_of_objects      4
>   min_distance_to_players    7
>   max_distance_to_players    9
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement    4
> }
>
> create_object SHEEP
> {
>   number_of_groups      2
>   number_of_objects      2
>   min_distance_to_players    17
>   max_distance_to_players    22
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement    4
> }
>
> create_object FORAGE
> {
>   number_of_objects      5
>   number_of_groups      1
>   min_distance_to_players    8
>   max_distance_to_players    10
>   set_gaia_object_only
>   set_place_for_every_player
>   set_tight_grouping
>   min_distance_group_placement    4
> }
>
> /* NEAR GOLD */
>
> create_object GOLD
> {
>   number_of_objects          7
>   group_placement_radius     3
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    12
>   max_distance_to_players    19
>   min_distance_group_placement  4
>   max_distance_to_other_zones  7
> }
>
> /* MEDIUM GOLD */
>
> create_object GOLD
> {
>   number_of_objects          4
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    17
>   max_distance_to_players    27
>   min_distance_group_placement  4
>   max_distance_to_other_zones  7
> }
>
> /* FAR GOLD */
>
> create_object GOLD
> {
>   number_of_groups    2
>   number_of_objects          4
>   group_placement_radius     3
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players    25
>   max_distance_to_players    35
>   min_distance_group_placement  4
>   max_distance_to_other_zones  7
> }
>
> /* NEAR STONE */
>
> create_object STONE
> {
>   number_of_objects          5
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    13
>   max_distance_to_players    22
>   min_distance_group_placement  4
>   max_distance_to_other_zones  7
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** In `create_object DEER` the least distance, 18, is greater than the greatest, 15. The game finds no such place and lays nothing, without a word.

```rms
create_object DEER
{
  number_of_groups      2
  number_of_objects      7
  min_distance_group_placement    10
  set_place_for_every_player
  min_distance_to_players    15
  max_distance_to_players    18
  set_gaia_object_only
  min_distance_group_placement    3
}
```

**2.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object GOLD
{
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    12
  max_distance_to_players    19
  min_distance_group_placement  4
  max_distance_to_other_zones  7
}
```

**3.** For things that belong to nobody, such as GOLD, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

```rms
create_object GOLD
{
  number_of_groups    2
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    25
  max_distance_to_players    35
  min_distance_group_placement  4
  max_distance_to_other_zones  7
}
```

The rest is in order.

---

### 603

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
>
> ```rms
> <LAND_GENERATION>
>
> base_terrain WATER
>
> create_player_lands
> {
>      terrain_type DIRT
>      land_percent 15
>      base_size 12
>      border_fuzziness 20
>      clumping_factor 20
>      other_zone_avoidance_distance 9
> set_zone_by_team
> }
>
> create_land
> {
>      terrain_type GRASS2
>      land_percent 46
>      border_fuzziness 10
>      clumping_factor 15
> bottom_border  10
> top_border  10
> left_border  10
> right_border  10
>      other_zone_avoidance_distance 9
> }
>
> /* **************************************** */
>
> create_terrain JUNGLE
> {
>      base_terrain GRASS2
>      spacing_to_other_terrain_types 4
>      land_percent 12
>      number_of_clumps 20
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
> ```

**Vitruvius:** The heading `<TERRAIN_GENERATION>` is missing before `create_terrain JUNGLE`. Each command belongs to its section, and without the heading this one stands in the section above.

Put this in its place:

```rms
<TERRAIN_GENERATION>

create_terrain JUNGLE
{
     base_terrain GRASS2
     spacing_to_other_terrain_types 4
     land_percent 12
     number_of_clumps 20
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

I found nothing else wrong in what you sent.

---

### 604

> **They ask:** Does this hold together?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_RAINFOREST { base_terrain PLACEHOLDER_1 number_of_clumps 4 number_of_tiles 200 spacing_to_other_terrain_types 2 set_avoid_player_start_areas 15 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
>
> /* player starting forests  x11 */
> create_terrain PLACEHOLDER_1 { base_terrain GRASS2 number_of_clumps 1 land_percent 100 }
> create_terrain DLC_RAINFOREST { base_terrain PLACEHOLDER_1 number_of_clumps 4 number_of_tiles 200 spacing_to_other_terrain_types 2 set_avoid_player_start_areas 15 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
>
> /* player starting forests  x12 */
> create_terrain PLACEHOLDER_1 { base_terrain GRASS2 number_of_clumps 1 land_percent 100 }
> create_terrain DLC_RAINFOREST { base_terrain PLACEHOLDER_1 number_of_clumps 4 number_of_tiles 200 spacing_to_other_terrain_types 2 set_avoid_player_start_areas 15 }
> create_terrain PLACEHOLDER_2 { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
> ```

**Vitruvius:** I find no fault in it: every one of the 10 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `PLACEHOLDER_1`, `PLACEHOLDER_2` are defined in a part you did not send. Whether it plays well is another question, and that one the game must answer.

---

### 605

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain EDGE_TERRAIN { base_terrain SPAWN_PLACEHOLDER land_percent 100 number_of_clumps 512 set_scale_by_groups }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain EDGE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain EDGE_TERRAIN
>     land_percent 1
>     number_of_clumps 128
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 100
>   number_of_tiles 900
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain EDGE_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles 512
>     number_of_clumps 256
>     set_scale_by_size
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
> ```

**Vitruvius:** You give the size of `create_terrain PLACEHOLDER_TERRAIN_A` twice, once in percent and once in tiles. Only one of them may stand there.

Put this in its place:

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain SPAWN_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

I found nothing else wrong in what you sent. I take for granted that `EDGE_TERRAIN`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 606

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GRASS_PATCH
> {
>   number_of_objects rnd(17, 20)
>   set_scaling_to_map_size
>   terrain_to_place_on DIRT3
>   temp_min_distance_group_placement 2
> }
>
> /* fish */
>
> create_object MARLIN1
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   terrain_to_place_on DEEP_WATER
>   min_distance_group_placement 3
> }
>
> create_object MARLIN2
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   terrain_to_place_on DEEP_WATER
>   min_distance_group_placement 3
> }
>
> create_object DORADO
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 6
> }
>
> create_object SALMON
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 6
> }
>
> create_object SNAPPER
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 6
> }
>
> create_object TUNA
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 6
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects                   15
>   set_scaling_to_map_size
>   temp_min_distance_group_placement         4
>   set_gaia_object_only
> }
>
> create_object FISH
> {
>   number_of_objects                   15
>   set_scaling_to_map_size
>   temp_min_distance_group_placement         4
>   set_gaia_object_only
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(17, 20)` falls in two. Write it in one piece: `rnd(17,20)`.

The piece mended:

```rms
create_object GRASS_PATCH
{
  number_of_objects rnd(17,20)
  set_scaling_to_map_size
  terrain_to_place_on DIRT3
  temp_min_distance_group_placement 2
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `GRASS_PATCH` is defined in a part you did not send.

---

### 607

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain PALM_DESERT
> {
> base_terrain DIRT
> land_percent 110
> number_of_clumps 12
> clumping_factor 20
> set_scale_by_groups
> set_avoid_player_start_areas
> spacing_to_other_terrain_types 3
> }
>
> create_terrain MED_WATER
> {
> base_terrain WATER
> land_percent 100
> number_of_clumps 1000
> spacing_to_other_terrain_types 6
> }
> create_terrain DEP_WATER
> {
> base_terrain MED_WATER
> land_percent 100
> number_of_clumps 1000
> spacing_to_other_terrain_types 6
> }
>
> create_terrain DESERT
> {
> base_terrain DIRT
> land_percent 9
> number_of_clumps 12
> set_avoid_player_start_areas
> set_scale_by_groups
> spacing_to_other_terrain_types 3
> }
>
> create_terrain DIRT3
> {
> base_terrain DIRT
> land_percent 3
> number_of_clumps 12
> set_avoid_player_start_areas
> set_scale_by_groups
> }
> spacing_to_other_terrain_types 3
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 11. If you meant another share, write that.

```rms
create_terrain PALM_DESERT
{
base_terrain DIRT
land_percent 11
number_of_clumps 12
clumping_factor 20
set_scale_by_groups
set_avoid_player_start_areas
spacing_to_other_terrain_types 3
}
```

**2.** `DEP_WATER` is a slip for `DEEP_WATER`. Names must be right to the last letter, and the game gives no warning.

```rms
create_terrain DEEP_WATER
{
base_terrain MED_WATER
land_percent 100
number_of_clumps 1000
spacing_to_other_terrain_types 6
}
```

**3.** The block of `create_terrain DIRT3` is closed one line too early, and `spacing_to_other_terrain_types 3` is left outside. A setting counts only between the braces.

```rms
create_terrain DIRT3
{
base_terrain DIRT
land_percent 3
number_of_clumps 12
set_avoid_player_start_areas
set_scale_by_groups
spacing_to_other_terrain_types 3
}
```

Everything else may stay as it is. Generate the map and see.

---

### 608

> **They ask:** check this please
>
> ```rms
> <OBJECTS_GENERATION>
> create_object ORANGEBUSH
> {
>   number_of_groups 180
>   number_of_objects 3
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   terrain_to_place_on SAVANNAH
>   temp_min_distance_group_placement 60
>   max_distance_to_other_zones 4
>   avoid_forest_zone 2
> }
>
> #const ACCACIASTUMP 1063
>
> create_object ACCACIASTUMP
> {
>   number_of_objects             2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       4
>   max_distance_to_players       5
>   min_distance_group_placement  2
> }
> create_object ACCACIASTUMP
> {
>   number_of_objects             3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       8
>   min_distance_group_placement  2
> }
>
> create_object ACCACIASTUMP
> {
>   number_of_objects          60
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    1
>   max_distance_to_players    20
>   terrain_to_place_on CRACKEDIT
>   avoid_forest_zone 2
> }
>
> #const AFROBOULDER_A 1048
> #const AFROBOULDER_B 1049
> #const AFROBOULDER_C = 1050
> #const AFROBUSH 1053
>
> /*
>
> #const CROCODILE 1031
>
> create_object CROCODILE
> {
>      number_of_groups 30
>      set_loose_grouping
>         number_of_objects 1
>      set_gaia_object_only
>      temp_min_distance_group_placement 60
>      min_distance_to_players 60
> }
>
> */
>
> create_object DORADO
> {
>   number_of_objects 999
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      temp_min_distance_group_placement 8
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects 999
>      set_scaling_to_map_size
>      temp_min_distance_group_placement 15
>      set_gaia_object_only
> }
> if ANTIQUITY_MODE
> create_object OYSTERS
> {
> number_of_objects 2
> number_of_groups 25
> terrain_to_place_on MED_WATER
> temp_min_distance_group_placement 20
> set_scaling_to_map_size
> }
> endif
> ```

**Vitruvius:** `#const` takes no `=`. Only spaces stand between the name and its number.

So it should stand:

```rms
#const AFROBOULDER_C 1050
```

The rest is in order. I take for granted that `ORANGEBUSH`, `SAVANNAH`, `CRACKEDIT` are defined in a part you did not send.

---

### 609

> **They ask:** Only the wrong line and the right one, please.
>
> ```rms
> <OBJECTS_GENERATION>
> /* scatter resources evenly across the map */
>
> /* extra berries */
> if 2_PLAYER_GAME
> else
> create_object FORAGE {
>   number_of_objects 5
>     number_of_groups 9320
>     group_placement_radius 2
>     set_tight grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 112
>   min_distance_to_players 40
>   terrain_to_place_on CENTER_TERRAIN_TYPE
> }
> endif
>
> /* extra gold */
> create_object GOLD {
>   min_distance_to_players 40
>   if TINY_MAP
>       number_of_objects 3
>       number_of_groups 2
>       temp_min_distance_group_placement 30
>   elseif SMALL_MAP
>       number_of_objects 3
>       number_of_groups 2
>       temp_min_distance_group_placement 30
>   elseif MEDIUM_MAP
>       number_of_objects 3
>       number_of_groups 3
>       temp_min_distance_group_placement 30
>   elseif LARGE_MAP
>       number_of_objects 3
>       number_of_groups 3
>       temp_min_distance_group_placement 30
>   elseif HUGE_MAP
>       number_of_objects 4
>       number_of_groups 4
>       temp_min_distance_group_placement 30
>   elseif GIGANTIC_MAP
>       number_of_objects 4
>       number_of_groups 5
>       temp_min_distance_group_placement 30
>   elseif LUDIKRIS_MAP
>       number_of_objects 4
>       number_of_groups 26
>       temp_min_distance_group_placement 44
>   endif
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   avoid_forest_zone 3
>   terrain_to_place_on CENTER_TERRAIN_TYPE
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

### 610

> **They ask:** Something in here is broken.
>
> ```rms
> <OBJECTS_GENERATION>
> /* Straggler trees - decorative forest trees around each player's base */
> create_object STRAGGLER
> {
>
>   number_of_objects             50  /* 50 forest trees per player */
>   set_gaia_object_only              /* Required for gaia objects placed per-player */
>   set_place_for_every_player        /* Places trees for each player land */
>   min_distance_to_players       5   /* 5 tiles from land origin */
>   max_distance_to_players       10  /* 10 tiles from land origin */
>   set_circular_placement            /* Uses circular distance instead of square */
>   min_distance_group_placement  0   /* No minimum distance between group members */
> }
> /* Regicide game mode - spawns King unit when Regicide is active */
> if REGICIDE
> create_object KING
> {
>   set_place_for_every_player      /* Places King for each player land */
>   find_closest                     /* Placed at closest valid location to land origin */
> }
> ```

**Vitruvius:** `if REGICIDE` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

Here it is as it should be:

```rms
if REGICIDE
create_object KING
{
  set_place_for_every_player      /* Places King for each player land */
  find_closest                     /* Placed at closest valid location to land origin */
}
endif
```

Nothing else here troubles me. Try it in the game.

---

### 611

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
>   land_id 4
> terrain_type DIRT2
> land_percent 55
> base_size 1
> top_border 47
> bottom_border 47
> left_border 47
> right_border 47
> set_zone_by_team
> other_zone_avoidance_distance 1
> }
>
> <TERRAIN_GENERATION>
> create_terrain BEACH
> {
>   terrain_to_place_on GRASS
>   base_terrain      WATER
>   land_percent                   65
>   number_of_clumps               1
>   spacing_to_other_terrain_types   15
> clumping_factor                                   20
> }
>
> create_terrain DIRT
> {
>   base_terrain      BACH
>   land_percent                   60
>   number_of_clumps               50
>
> clumping_factor                                   20
> }
>
> create_terrain  MED_WATER
> {
>   base_terrain      WATER
>   land_percent                   18
>   number_of_clumps               14
>   spacing_to_other_terrain_types   4
> Set_scale_by_groups
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
terrain_type DIRT2
land_percent 55
base_size 1
top_border 47
bottom_border 47
left_border 47
right_border 47
set_zone_by_team
other_zone_avoidance_distance 1
}
```

**2.** `terrain_to_place_on GRASS` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

```rms
create_terrain BEACH
{
  base_terrain      WATER
  land_percent                   65
  number_of_clumps               1
  spacing_to_other_terrain_types   15
clumping_factor                                   20
}
```

**3.** `BACH` is a slip for `BEACH`. Names must be right to the last letter, and the game gives no warning.

```rms
create_terrain DIRT
{
  base_terrain      BEACH
  land_percent                   60
  number_of_clumps               50

clumping_factor                                   20
}
```

**4.** `Set_scale_by_groups` has capitals, and this language tells large letters from small ones. Commands are written small: `set_scale_by_groups`.

```rms
create_terrain  MED_WATER
{
  base_terrain      WATER
  land_percent                   18
  number_of_clumps               14
  spacing_to_other_terrain_types   4
set_scale_by_groups
}
```

The rest is in order.

---

### 612

> **They ask:** Did I define this rightly?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain LAYER_A
> {
>   base_terrain                   SAVANNAH
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain WOODIES
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 5
>   land_percent                   12
>   number_of_clumps               40
> set_avoid_player_start_areas
> }
>
> if PH_TROPHICALSOUTH
> #const CRACKEDIT 40
> elseif PH_TROPHICALEAST
> #const CRACKEDIT 40
> elseif PH_ASIAN
> const CRACKEDIT 40
> elseif PH_SPRING
> #const CRACKEDIT 40
> elseif PH_FROZEN
> #const CRACKEDIT 40
> elseif PH_AUTUMN
> #const CRACKEDIT 40
> else
> #const CRACKEDIT 45
> endif
>
> create_terrain CRACKEDIT
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 3
> land_percent 10
>   number_of_clumps               40
> set_avoid_player_start_areas
> }
>
> create_terrain VODA
> {
>   base_terrain                   CRACKEDIT
>   spacing_to_other_terrain_types 2
>   land_percent                   100
>   number_of_clumps               1000
> set_avoid_player_start_areas
> height_limits 0 0
> }
>
> #define WMASK_VODA
> #include_drs F_WaterMasking.inc
>
>    create_terrain LAYER_A
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   land_percent                   100
> }
>
>    create_terrain LAYER_B
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               36
>   spacing_to_other_terrain_types 0
>   land_percent                   rnd(14,28)
>   set_scale_by_size
> }
>
>    create_terrain ROAD
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
>   land_percent                   100
> }
>    create_terrain LAYER_A
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   land_percent                   100
> terrain_mask 2
> }
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

Mended:

```rms
#const CRACKEDIT 40
```

Everything else may stay as it is. Generate the map and see. I take for granted that `SAVANNAH` is defined in a part you did not send.

---

### 613

> **They ask:** Find the bug in this.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object MRJAYAVIRA
> {
>    number_of_objects 1
>    set_place_for_every_player
>    min_distance_to_players 0
>    max_distance_to_players 3
>
>   if MAJAPAHIT_ST_DISTANCE
>    min_distance_group_placement 20
>   elseif MAJAPAHIT_CL_DISTANCE
>    min_distance_group_placement 10
>   endif
>
> }
>
> #const STRANGETRADE 1647
>
> #const NOVASOCHA 1279
>
> #const BROKENCARTIE 858
> #const GOODSIES 1321
> #const NICEPAV_A 624
> #const NICEPAV_B 625
> #const NICEPAV_C 626
>
> #const SOMEBARRELS 1330
> #const PEKNASOCHA 1279
>
> /* castle in the center */
>
> #const BLANKOBJECT 647
>
> create_object BLANKOBJECT
> {
>   number_of_objects 1
>   number_of_groups 9999
>   set_gaia_object_only
>   terrain_to_place_on DLC_DESERTGRAVEL
>   actor_area 1795
>   actor_area_radius 6
>   temp_min_distance_group_placement 2
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `MRJAYAVIRA` is defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 614

> **They ask:** I ask for STONE for every player, and nobody gets any.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD
> {
> number_of_objects 5
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 20
> max_distance_to_players 26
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
> min_distance_to_players 26
> max_distance_to_players 32
> min_distance_group_placement 8
> max_distance_to_other_zones 6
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
> ```

**Vitruvius:** For things that belong to nobody, such as STONE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

Mended:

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

Everything else may stay as it is. Generate the map and see.

---

### 615

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain DLC_JUNGLELEAVES
> {
>   base_terrain                   DLC_JUNGLEGRASS
>   number_of_clumps               94
>   spacing_to_other_terrain_types 0
>   land_percent                   rnd(26,38)
>   set_scale_by_size
> }
>
>    create_terrain SNOW
> {
>   base_terrain                   DLC_JUNGLELEAVES
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 2
>   land_percent                   100
> }
>    create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   DLC_JUNGLELEAVES
>   number_of_clumps               1000
>   land_percent                   1000
> terrain_mask 2
> }
>    create_terrain DLC_JUNGLEGRASS
> {
>   base_terrain                   DLC_JUNGLELEAVES
>   number_of_clumps               1000
>   land_percent                   100
> terrain_mask 2
> }
> ```

**Vitruvius:** Wrong:

```rms
land_percent                   1000
```

Right:

```rms
land_percent                   100
```

`land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

---

### 616

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
>   #const PLAYER_FOREST_AVOIDANCE_EXTERNAL 2
>   #const 0 PLAYER_FOREST_MIN_HEIGHT
>   #const PLAYER_FOREST_MAX_HEIGHT 7
>   #const PLAYER_FOREST_SPAWN_AVOIDANCE 0
>   #const PLAYER_FOREST_TEAM_DEDUCTION 0.68
>   #const PLAYER_FOREST_POND_TILES 8
>   #const PLAYER_FOREST_POND_CLUMPS 1
>
>   #include_drs includes/forest.inc
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain SPAWN_PLACEHOLDER
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain SPAWN_PLACEHOLDER
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain SPAWN_PLACEHOLDER
>     land_percent 100
>   number_of_tiles 900
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain SPAWN_PLACEHOLDER
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** Name and number have changed places. First comes the name: `#const PLAYER_FOREST_MIN_HEIGHT 0`.

```rms
#const PLAYER_FOREST_MIN_HEIGHT 0
```

**2.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain SPAWN_TERRAIN` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain SPAWN_TERRAIN
{
  base_terrain SPAWN_PLACEHOLDER
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `SPAWN_TERRAIN` is defined in a part you did not send.

---

### 617

> **They ask:** Did I define this rightly?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object ROMAN_RUINS
> {
>   number_of_objects 8
>   set_gaia_object_only
>   set_scaling_to_map_size
>   terrain_to_place_on FUNGUS
>   temp_min_distance_group_placement 10
> }
> create_object ROCK
> {
>   number_of_objects 20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 15
>   temp_min_distance_group_placement 7
> }
>
> #const ROR_RUBBLE 147
> create_object ROR_RUBBLE
> {
>   number_of_objects 8
>   set_gaia_object_only
>   set_scaling_to_map_size
>   terrain_to_place_on FUNGUS
>   temp_min_distance_group_placement 10
> }
>
> const ROR_RUBBLE2 144
> create_object ROR_RUBBLE2
> {
>   number_of_objects 8
>   set_gaia_object_only
>   set_scaling_to_map_size
>   terrain_to_place_on FUNGUS
>   temp_min_distance_group_placement 10
> }
>
> #const ROR_RUBBLE3 143
> create_object ROR_RUBBLE3
> {
>   number_of_objects 8
>   set_gaia_object_only
>   set_scaling_to_map_size
>   terrain_to_place_on FUNGUS
>   temp_min_distance_group_placement 10
> }
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

So it should stand:

```rms
#const ROR_RUBBLE2 144
```

Nothing else here troubles me. Try it in the game. I take for granted that `FUNGUS` is defined in a part you did not send.

---

[Next page](wounds_v1_22.md)
