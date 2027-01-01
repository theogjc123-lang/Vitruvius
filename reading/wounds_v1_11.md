# Bug and cure: real maps, broken and mended, page 11 of 35

### 304

> **They ask:** Please check this before I share the map.
>
> ```rms
> <ELEVATION_GENERATION>
>
>   create_elevation 3
>   {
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
>       number_of_clumps 0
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

**Vitruvius:** Nothing is broken here: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `BASE_TERRAIN` is defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 305

> **They ask:** Do capitals matter in a map script?
>
> ```rms
> <PLAYER_SETUP>
> if HUGE_MAP
>     override_map_size 252
> endif
> if LARGE_MAP
>     override_map_size 220
> endif
> if MEDIUM_MAP
>     override_map_size 200
> endif
>
> <LAND_GENERATION>
>
> base_terrain DIRT2
>
> create_land
> {
> terrain_type DLC_ROADGRAVEL
> land_percent 100
> land_position 50 50
> land_id 1
> clumping_factor 35
> other_zone_avoidance_distance 1
> }
>
> create_player_lands
> {
> terrain_type DIRT2
> circle_radius 43 1
> if TINY_MAP
>   base_size 15
>   land_percent 32
> elseif SMALL_MAP
>   base_size 15
>   land_percent 35
>   circle_radius 43 0
> elseif MEDIUM_MAP
>   base_size 17
>   land_percent 35
>   circle_radius 44 1
> elseif LARGE_MAP
>   base_size 19
>   Land_percent 40
>   circle_radius 45 0
> elseif HUGE_MAP
>   base_size 21
>   land_percent 50
>   circle_radius 47 0
> else
>   base_size 21
>   land_percent 45
>   circle_radius 48 0
> endif
>
> base_elevation 1
> clumping_factor 20
> other_zone_avoidance_distance 26
> if FIXED_POSITIONS
>   set_zone_by_team
> else
> endif
> border_fuzziness 100
>
> }
> <TERRAIN_GENERATION>
>
> create_terrain DESERT
> {
> base_terrain DLC_ROADGRAVEL
> land_percent 99
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_ROADGRAVEL
> {
> base_terrain DESERT
> land_percent 100
> number_of_clumps 9999
> clumping_factor 5
> set_avoid_player_start_areas
> spacing_to_other_terrain_types 1
> }
>
> if DEATH_MATCH
> elseif INFINITE_RESOURCES
> else
>   create_terrain WOODIES
>   {
>   base_terrain DIRT2
>   number_of_tiles 170
>   number_of_clumps 20
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 1
>   }
>   create_terrain WOODIES_B
>   {
>   base_terrain DIRT2
>   if TINY_MAP
>     number_of_tiles 50
>   elseif MEDIUM_MAP
>     number_of_tiles 70
>   else
>     number_of_tiles 120
>   endif
>   number_of_clumps 10
>   clumping_factor 20
>   }
> endif
> ```

**Vitruvius:** `Land_percent` has capitals, and this language tells large letters from small ones. Commands are written small: `land_percent`.

Here it is as it should be:

```rms
create_player_lands
{
terrain_type DIRT2
circle_radius 43 1
if TINY_MAP
  base_size 15
  land_percent 32
elseif SMALL_MAP
  base_size 15
  land_percent 35
  circle_radius 43 0
elseif MEDIUM_MAP
  base_size 17
  land_percent 35
  circle_radius 44 1
elseif LARGE_MAP
  base_size 19
  land_percent 40
  circle_radius 45 0
elseif HUGE_MAP
  base_size 21
  land_percent 50
  circle_radius 47 0
else
  base_size 21
  land_percent 45
  circle_radius 48 0
endif

base_elevation 1
clumping_factor 20
other_zone_avoidance_distance 26
if FIXED_POSITIONS
  set_zone_by_team
else
endif
border_fuzziness 100

}
```

Everything else may stay as it is. Generate the map and see.

---

### 306

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
>   land_id 2
>   terrain_type        LAYER_A
>   land_percent                     100
>   base_size                        12
>   circle_radius   29 0
>   other_zone_avoidance_distance    0
>   top_border    17
>   bottom_border    17
>   left_border    17
>   right_border    17
>   zone 1
>   base_elevation 5
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position 96 rnd(9,24)
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position 96 rnd(36,44)
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position 96 rnd(56,64)
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position 96 rnd(76,91)
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position 4 rnd(9,24)
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position 4 rnd(36,44)
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position 4 rnd(56,64)
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position 4 rnd(76,91)
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position rnd(76,91) 96
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position rnd(56,64) 96
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position rnd(36,44) 96
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position rnd(9,24) 96
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position rnd(76,91) 4
>   zone 1
> }
>
> create_land
> {
>   terrain_type         LAYER_G
>   number_of_tiles       45
>   base_size                        2
>   land_position rnd(56,64) 4
>   zone 1
> }
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

Put this in its place:

```rms
create_player_lands
{
  terrain_type        LAYER_A
  land_percent                     100
  base_size                        12
  circle_radius   29 0
  other_zone_avoidance_distance    0
  top_border    17
  bottom_border    17
  left_border    17
  right_border    17
  zone 1
  base_elevation 5
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `LAYER_G` is defined in a part you did not send.

---

### 307

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> if EMPIRE_WARS
> else
> /* goats to find */
> create_object DLC_GOAT {
>   set_gaia_object_only
>   number_of_objects 2
>   number_of_groups 2
>   set_loose grouping
>   set_place_for_every_player
>   min_distance_to_players 14
>   find_closest
>   avoid_actor_area 6015
>   min_distance_group_placement 1
> }
>
> /* ibex to hunt */
> create_object DLC_IBEX {
>   set_gaia_object_only
>   number_of_objects 3
>   number_of_groups 3
>   set_loose_grouping
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 23
>   find_closest
>   avoid_actor_area 6023
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 18
> }
> endif
>
> /* scattered wood */
> create_object REED_TREE {
>   number_of_objects 2
>   group_placement_radius 1
>   number_of_groups 9320
>   set_scaling_to_map_size
>   terrain_to_place_on DLC_SAVANNAH
>   temp_min_distance_group_placement 25
>   resource_delta 99950
>   second_object BLOCKER
>   actor_area 999
>   actor_area_radius 0
>   min_distance_to_players 26
>   set_circular_placement
> }
>
> create_object CRATER {
>   number_of_objects 9320
>   set_scaling_to_map_size
>     set_gaia_object_only
>     actor_area_to_place_in 999
>     second_object LUMBER
>   actor_area 606
>   actor_area_radius 6
> }
>
> /* bandit camps */
> create_object RELIC {
>   number_of_objects 8
>   terrain_to_place_on DIRT
>   layer_to_place_on DLC_CRACKED
>   temp_min_distance_group_placement 60
>   actor_area 6666
>   actor_area_radius 5
>   avoid_actor_area 12
>   avoid_actor_area 13
>   avoid_actor_area 14
>   avoid_actor_area 61
>   avoid_actor_area 606
>   min_distance_group_placement 1
>   second_object DLC_GALLOW
> }
> create_object TENT_A {
>   number_of_objects 8
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 6666
>   temp_min_distance_group_placement 30
>   min_distance_group_placement 1
>   actor_area 6667
>   actor_area_radius 8
>   avoid_actor_area 606
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object DLC_GOAT {
  set_gaia_object_only
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_place_for_every_player
  min_distance_to_players 14
  find_closest
  avoid_actor_area 6015
  min_distance_group_placement 1
}
```

**2.** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

```rms
create_object DLC_IBEX {
  set_gaia_object_only
  number_of_objects 3
  number_of_groups 3
  set_loose_grouping
  set_place_for_every_player
  min_distance_to_players 23
  find_closest
  avoid_actor_area 6023
  min_distance_group_placement 5
  temp_min_distance_group_placement 18
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `REED_TREE`, `BLOCKER`, `LUMBER`, `TENT_A` are defined in a part you did not send.

---

### 308

> **They ask:** The name I defined is not known further down.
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
> const ACACIA_FOREST 50
>
> create_terrain ACACIA_FOREST
> {
>   base_terrain                   SAVANNAH
>   spacing_to_other_terrain_types 3
>   land_percent                   4
>   number_of_clumps               8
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
> create_terrain PALM_DESERT
> {
>   base_terrain                   DIRT3
>   spacing_to_other_terrain_types 3
>   land_percent       1
>   number_of_clumps               6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

Here it is as it should be:

```rms
#const ACACIA_FOREST 50
```

Everything else may stay as it is. Generate the map and see. I take for granted that `SAVANNAH` is defined in a part you did not send.

---

### 309

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
>   create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
> ```

**Vitruvius:** Wrong:

```rms
create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps }
```

Right:

```rms
create_terrain WATER_SHALLOW { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 }
```

`number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 512, so change it if you meant another.

---

### 310

> **They ask:** Why has my `number_of_clumps` no effect?
>
> ```rms
> <TERRAIN_GENERATION>
>   if COLLAPSE
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
> }
> number_of_clumps 512
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>
>     create_terrain MIDDLE_FOREST
>     {
>       base_terrain BASE_FOREST
>       land_percent 100
>       number_of_clumps 512
>     }
>   endif
> ```

**Vitruvius:** The block of `create_terrain MIDDLE_FOREST` is closed one line too early, and `number_of_clumps 512` is left outside. A setting counts only between the braces.

Mended:

```rms
create_terrain MIDDLE_FOREST
{
  base_terrain BASE_FOREST
  land_percent 100
  number_of_clumps 512
}
```

The rest is in order. I take for granted that `MIDDLE_FOREST`, `BASE_FOREST` are defined in a part you did not send.

---

### 311

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
> /* SECONDARY PATCH */
>
> create_terrain DIRT3
> {
>   base_terrain                   SNOW
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   4
>   set_scale_by_size
>   terrain_mask 1
> }
>
> /* SECONDARY FOREST */
>
> /*
>
> create_terrain PINE_FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
>
> /* TERTIARY PATCH */
>
>   create_terrain GRASS2
> {
>   base_terrain                   SNOW
>   number_of_clumps               30
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
>   terrain_mask 1
> }
>
> /* ICE FISHING */
>
>   create_terrain MED_WATER
> {
>   terrain_to_place_on GRASS
>   base_terrain                   ICE
>   number_of_clumps               5
>   number_of_tiles   40
>   set_scale_by_size
> if TINY_MAP
>   spacing_to_other_terrain_types 9
> else
>   spacing_to_other_terrain_types 12
> endif
> }
>
> color_correction CC_WINTER
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/*

create_terrain PINE_FOREST
{
  base_terrain                   GRASS
  spacing_to_other_terrain_types 3
  land_percent                   1
  number_of_clumps               3
  set_avoid_player_start_areas
  set_scale_by_groups
}

*/
```

**2.** In `create_terrain MED_WATER` stands `terrain_to_place_on GRASS`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain MED_WATER
{
  base_terrain                   ICE
  number_of_clumps               5
  number_of_tiles   40
  set_scale_by_size
if TINY_MAP
  spacing_to_other_terrain_types 9
else
  spacing_to_other_terrain_types 12
endif
}
```

The rest is in order.

---

### 312

> **They ask:** check this please
>
> ```rms
> <TERRAIN_GENERATION>
>    create_terrain LAYER_C
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   rnd(2,6)
>   set_scale_by_size
> terrain_mask 1
> }
>
> #include_drs F_ColorCorrection.inc
>
> #define WMASK_VODA
> #include_drs F_WaterMasking.inc
>
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_objects 2048
>   terrain_to_place_on LEAVES
> }
>
> create_object STONE
> {
>   number_of_objects 2048
>   terrain_to_place_on LEAVES
> }
>
> create_object STONE
> {
>   number_of_objects 2048
>   terrain_to_place_on LEAVES
> }
>
> create_object STONE
> {
>   number_of_objects 2048
>   terrain_to_place_on LEAVES
> }
>
> create_object STONE
> {
>   number_of_objects 2048
>   terrain_to_place_on LEAVES
> }
>
> create_object STONE
> {
>   number_of_objects 2048
>   terrain_to_place_on LEAVES
> }
>
> create_object STONE
> {
>   number_of_objects 2048
>   terrain_to_place_on LEAVES
> }
>
> create_object STONE
> {
>   number_of_objects 2048
>   terrain_to_place_on LEAVES
> }
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> #define GNR_REGICIDE_SPECIALTOWER /* only tower + king */
>
> #define GNR_RESCLOSE
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
>
> #define EMP_W_GIVEKERSUB
>
> #define GNR_GIVEHUNT
> #define GNR_HUNT4MODERN
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES_THREE
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTGOLD7M
>
> #define GNR_STARTGS_3WBLOCK
>
> #define GNR_GIVERELICS
> #define GNR_RELICMODERN_MEDIUM
>
> #define GNR_HOMESTRAGGLE
> #define GNR_ABIRDS_ONLY
>
> #include_drs GeneratingObjects.inc
>
> /* DISTANT GOLD */
>
> create_object GOLD
> {
>   number_of_groups 180
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 30
>   max_distance_to_other_zones 3
>   min_distance_to_players 20
> terrain_to_place_on DLC_JUNGLEGRASS
> }
>
> if PH_TROPICALSOUTH
>
> create_object DLC_ROCKJUNGLE
> {
>   number_of_objects 999
>      set_scaling_to_map_size
>      temp_min_distance_group_placement 80
>      set_gaia_object_only
> terrain_to_place_on LAYER_A
> }
>
> else
> endif
>
> <CONNECTION_GENERATION>
> create_connect_all_lands
> {
>   replace_terrain BEACH ICE
>   terrain_cost    BEACH 1
>   terrain_size    BEACH 0       500
> }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

The piece mended:

```rms
create_object GOLD
{
  number_of_groups 180
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 30
  max_distance_to_other_zones 3
  min_distance_to_players 20
terrain_to_place_on DLC_JUNGLEGRASS
}
```

The rest of the piece is sound. The game has the last word.

---

### 313

> **They ask:** Find the bug in this.
>
> ```rms
> <LAND_GENERATION>
>   enable_waves 0
>
>   create_land
>   {
>     terrain_type BASE_TERRAIN
>     land_percent 100
>     base_size 4
>     top_border 18
>     left_border 18
>     right_border 19
>     bottom_border 19
>     land_position 50 50
>     land_id 420
>   }
>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 0
>     base_size 0
>     clumping_factor 15
>     other_zone_avoidance_distance 2
>
>     if TINY_MAP
>       circle_radius 26 0
>     elseif SMALL_MAP
>       circle_radius 26 0
>     elseif MEDIUM_MAP
>       circle_radius 27 0
>     elseif LARGE_MAP
>       circle_radius 28 0
>     elseif HUGE_MAP
>       circle_radius 29 0
>     elseif GIGANTIC_MAP
>       circle_radius 29 0
>     elseif LUDIKRIS_MAP
>       circle_radius 32 0
>     endif
>   }
>
> <ELEVATION_GENERATION>
>
>   create_elevation 3
>   {
>     enable_balanced_elevation
>     base_terrain FIRST_TRANSITION
>
>     if TINY_MAP
>       number_of_tiles 139999
>       number_of_clumps 717
>     elseif SMALL_MAP
>       number_of_tiles 209998
>       number_of_clumps 1075
>     elseif MEDIUM_MAP
>       number_of_tiles 279997
>       number_of_clumps 1434
>     elseif LARGE_MAP
>       number_of_tiles 399996
>       number_of_clumps 2048
>     elseif HUGE_MAP
>       number_of_tiles 479995
>       number_of_clumps 2458
>     elseif GIGANTIC_MAP
>       number_of_tiles 579994
>       number_of_clumps 2970
>     elseif LUDIKRIS_MAP
>       number_of_tiles 2299977
>       number_of_clumps 11776
>     endif
>   }
>
> <CLIFF_GENERATION>
>   if ENABLE_CLIFFS
>
>     if TINY_MAP
>       min_number_of_cliffs 4
>       max_number_of_cliffs 7
>     elseif SMALL_MAP
>       min_number_of_cliffs 6
>       max_number_of_cliffs 11
>     elseif MEDIUM_MAP
>       min_number_of_cliffs 8
>       max_number_of_cliffs 14
>     elseif LARGE_MAP
>       min_number_of_cliffs 12
>       max_number_of_cliffs 20
>     elseif HUGE_MAP
>       min_number_of_cliffs 14
>       max_number_of_cliffs 24
>     elseif GIGANTIC_MAP
>       min_number_of_cliffs 17
>       max_number_of_cliffs 29
>     elseif LUDIKRIS_MAP
>       min_number_of_cliffs 69
>       max_number_of_cliffs 115
>     endif
>
>     min_length_of_cliff 4
>     max_length_of_cliff 6
>     cliff_curliness 10
>     min_distance_cliffs 2
>   else
>     min_number_of_cliffs 0
>     max_number_of_cliffs 0
>   endif
> ```

**Vitruvius:** I find no fault in it: every one of the 3 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `BASE_TERRAIN`, `SPAWN_TERRAIN`, `FIRST_TRANSITION` are defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 314

> **They ask:** The STONE near each town is missing.
>
> ```rms
> <OBJECTS_GENERATION>
> /* far gold */
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 28
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   avoid_actor_area 2001
>   avoid_actor_area 2002
>   actor_area 2003
>   actor_area_radius 10
> }
>
> /* near stone */
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 17
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   avoid_actor_area 2001
>   avoid_actor_area 2002
>   avoid_actor_area 2003
>   actor_area 2004
>   actor_area_radius 10
> }
> ```

**Vitruvius:** For things that belong to nobody, such as STONE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

Put this in its place:

```rms
create_object STONE {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 17
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
  avoid_actor_area 2001
  avoid_actor_area 2002
  avoid_actor_area 2003
  actor_area 2004
  actor_area_radius 10
}
```

The rest of the piece is sound. The game has the last word.

---

### 315

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
>   if THEME_AMERICAN
>     color_correction CC_JUNGLE
>   elseif THEME_COLD
>     color_correction CC_WINTER
>   elseif THEME_AFRICAN
>     color_correction CC_DESERT
>   elseif THEME_EASTERN
>     color_correction CC_DESERT
>   else if THEME_TROPICAL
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
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>   }
>
>   create_terrain TRANSITION_TERRAIN
>   {
>     base_terrain SLOPE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 1
>     set_flat_terrain_only
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain TRANSITION_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 6
>   }
>
>   create_terrain TRANSITION_PLACEHOLDER
>   {
>     base_terrain TRANSITION_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain TRANSITION_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     terrain_mask 1
>   }
>
>   create_terrain TRANSITION_TERRAIN
>   {
>     base_terrain TRANSITION_PLACEHOLDER
>     land_percent 100
>     number_of_clumps 512
>   }
>
>   create_terrain TRANSITION_TERRAIN
>   {
>     base_terrain TRANSITION_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Wrong:

```rms
else if THEME_TROPICAL
```

Right:

```rms
elseif THEME_TROPICAL
```

`else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

---

### 316

> **They ask:** More than one thing is wrong here. Mend them.
>
> > *[Map of 4,545 characters, whole in the lesson itself.]*

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object GOLD
{
  number_of_groups 500
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 21
  min_distance_to_players    21
  terrain_to_place_on SNOW
  actor_area 66
  actor_area_radius 3
  avoid_forest_zone 2
}
```

**2.** In `create_object STRAGGLER` the least distance, 9, is greater than the greatest, 7. The game finds no such place and lays nothing, without a word.

```rms
create_object STRAGGLER
{
  number_of_objects             3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       7
  max_distance_to_players       9
  min_distance_group_placement  2
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `DLC_BOGLAND` is defined in a part you did not send.

---

### 317

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_BLEND_C
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 4
>   number_of_tiles 400
>     number_of_clumps 24
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_BLEND_D
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 6
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_BLEND_C
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_BLEND_D
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 24
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_FOREST
>   {
>     base_terrain SPAWN_TERRAIN
>     number_of_tiles (256 * PLAYER_COUNT)
>     number_of_clumps (12 * PLAYER_COUNT)
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 6
>     terrain_mask 2
>   }
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain BASE_BLEND_C` has both. Keep one. I kept the percentage, for that grows with the size of the map.

Here it is as it should be:

```rms
create_terrain BASE_BLEND_C
{
  base_terrain BASE_TERRAIN
  land_percent 4
  number_of_clumps 24
  set_scale_by_groups
  terrain_mask 1
}
```

The rest is in order. I take for granted that `BASE_BLEND_C`, `BASE_TERRAIN`, `BASE_BLEND_D`, `SPAWN_FOREST`, `SPAWN_TERRAIN` are defined in a part you did not send.

---

### 318

> **They ask:** Tight or loose? I do not see what I get.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SALMON {
>   number_of_objects 9320
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>   temp_min_distance_group_placement 6
> }
>
> /* extra berries */
> create_object BERRY_TYPE {
>     number_of_groups 9320
>     group_placement_radius 2
>     set_tight_grouping
>   set_loose_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   number_of_objects 4
>   avoid_actor_area 1040
>   temp_min_distance_group_placement 82
>   avoid_forest_zone 3
> }
>
> /* extra gold */
> create_object GOLD {
>   if TINY_MAP
>     number_of_groups 4
>     number_of_objects 3
>     temp_min_distance_group_placement 36
>   elseif SMALL_MAP
>     number_of_groups 5
>     number_of_objects 3
>     temp_min_distance_group_placement 42
>   elseif MEDIUM_MAP
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 46
>   elseif LARGE_MAP
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 46
>   else
>     number_of_groups 9320
>     number_of_objects 4
>     temp_min_distance_group_placement 54
>   endif
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 4
>   avoid_actor_area 1040
>   avoid_forest_zone 3
> }
> ```

**Vitruvius:** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

So it should stand:

```rms
create_object BERRY_TYPE {
    number_of_groups 9320
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
  min_distance_group_placement 4
  number_of_objects 4
  avoid_actor_area 1040
  temp_min_distance_group_placement 82
  avoid_forest_zone 3
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `BERRY_TYPE` is defined in a part you did not send.

---

### 319

> **They ask:** There are several mistakes in here. Find them all.
>
> > *[Map of 3,349 characters, whole in the lesson itself.]*

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 512, so change it if you meant another.

```rms
create_terrain GLACIS_TERRAIN
{
  base_terrain PLACEHOLDER_TERRAIN_B
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
}
```

**2.** In `create_terrain BASE_TERRAIN` the word `number_o_clumps` is misspelt. It should be `number_of_clumps`. There is no error message for this, so the line simply does nothing.

```rms
create_terrain BASE_TERRAIN
{
  base_terrain SHALLOWS
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  spacing_to_specific_terrain GLACIS_TERRAIN 5
}
```

**3.** There is one `}` too many: the block of `create_terrain BASE_TERRAIN` is already closed when it comes.

```rms
create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_C land_percent 100 number_of_clumps 512 set_scale_by_groups beach_terrain BEACH_TERRAIN }
```

**4.** `terrain_to_place_on GRASS` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

```rms
create_terrain GLACIS_BLEND
{
  base_terrain GLACIS_TERRAIN
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  height_limits 1 1
  terrain_mask 1
}
```

I found nothing else wrong in what you sent. I take for granted that `GLACIS_TERRAIN`, `BASE_TERRAIN`, `PLACEHOLDER_TERRAIN_C`, `GLACIS_BLEND`, `BEACH_TERRAIN` are defined in a part you did not send.

---

### 320

> **They ask:** Please find the mistake.
>
> > *[Map of 3,076 characters, whole in the lesson itself.]*

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

Mended:

```rms
#const BLANK_OBJECT 647
```

The rest is in order.

---

### 321

> **They ask:** Please find the mistake.
>
> ```rms
> <OBJECTS_GENERATION>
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
>
> /* fish finished*/
>
> create_object MACAW
> {
>    number_of_objects         4
>    set_scaling_to_map_size
> }
>
> create_object HAWK
> {
>    number_of_objects         4
>    set_scaling_to_map_size
> }
>
> create_object BOAR
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   min_distance_to_players 15
>    set_circular_placement
>   set_gaia_object_only
>   temp_min_distance_group_placement 10
> }
>
> create_object JAVELINA
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on GRASS2
>   temp_min_distance_group_placement 6
> }
> create_object BOAR
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on SNOW
>   temp_min_distance_group_placement 6
> }
> if DLC  create_object DLC_ELEPHANT
> else   create_object JAVELINA
> endif
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DIRT3
>   temp_min_distance_group_placement 6
> }
>
> create_object DEER
> {
>   number_of_objects 7
>   number_of_groups 12
>   group_variance 4
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on GRASS
>   temp_min_distance_group_placement 14
>   set_loose_grouping
> }
> create_object IBEX
> {
>   number_of_objects 7
>   number_of_groups 12
>   group_variance 4
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DIRT_SNOW
>   temp_min_distance_group_placement 14
>   set_loose_grouping
> }
> create_object ZEBRA
> {
>   number_of_objects 7
>   number_of_groups 12
>   group_variance 4
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on DIRT2
>   temp_min_distance_group_placement 14
>   set_loose_grouping
> }
>
> create_object HORSE
> {
>   number_of_objects 1
>   set_scaling_to_player_number
>   set_gaia_object_only
>   min_distance_to_players 25
>    set_circular_placement
>   temp_min_distance_group_placement 18
> }
>
> create_object WILD_HORSE
> {
>   number_of_objects 6
>   number_of_groups 2
>   group_variance 2
>   set_scaling_to_map_size
>   set_gaia_object_only
>   terrain_to_place_on GRASS
>   temp_min_distance_group_placement 20
>   set_loose_grouping
> }
> ```

**Vitruvius:** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

Put this in its place:

```rms
/* fish finished */
```

The rest of the piece is sound. The game has the last word. I take for granted that `IBEX`, `ZEBRA` are defined in a part you did not send.

---

### 322

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <LAND_GENERATION>
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   84  11  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   83  10  }
> create_land {  terrain_type MED_WATER  base_size 3  Number_Of_Tiles 5  land_position   82  9  }
> create_land {  terrain_type MED_WATER  base_size  number_of_tiles 5  land_position   81  8  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   79  7  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   78  6  }
> create_land {  terrain_type MED_WATRE  base_size 3  number_of_tiles 5  land_position   76  5  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   75  4  }
> create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   74  4  }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** Commands are written in small letters only. `Number_Of_Tiles` is not the same word as `number_of_tiles`, so the game does not know it.

```rms
create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   82  9  }
```

**2.** `base_size` stands there without its number. It needs one. Which you had, I cannot see; I wrote 3, so change it if you meant another.

```rms
create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   81  8  }
```

**3.** `MED_WATRE` is a slip for `MED_WATER`. Names must be right to the last letter, and the game gives no warning.

```rms
create_land {  terrain_type MED_WATER  base_size 3  number_of_tiles 5  land_position   76  5  }
```

Everything else may stay as it is. Generate the map and see.

---

### 323

> **They ask:** I write comments the way I know from programming. Is that all right here?
>
> ```rms
> <TERRAIN_GENERATION>
> // 4
>
> create_terrain DIRT
> {
> base_terrain DESERT
> land_percent 100
> number_of_clumps 1
> }
>
> create_terrain DLC_RAINFOREST
> {
> base_terrain DIRT
>
> if PACIFICEXTRASPACE
> number_of_tiles 200
> number_of_clumps 18
> else
> number_of_tiles 80
> number_of_clumps 9
> endif
>
> spacing_to_other_terrain_types 4
> set_avoid_player_start_areas
> }
>
> create_terrain SPECIALJUNGLELEAVES
> {
> base_terrain DIRT
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain SPECIALJUNGLELEAVES
> {
> base_terrain DIRT
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain SPECIALJUNGLELEAVES
> {
> base_terrain DIRT
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain SPECIALJUNGLELEAVES
> {
> base_terrain DIRT
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain SPECIALJUNGLELEAVES
> {
> base_terrain DIRT
> land_percent 100
> number_of_clumps 1000
> }
>
> create_terrain SPECIALJUNGLELEAVES
> {
> base_terrain DIRT
> land_percent 100
> number_of_clumps 1000
> }
>
> /* 5 */
>
> create_terrain DIRT
> {
> base_terrain DESERT
> land_percent 100
> number_of_clumps 1
> }
>
> create_terrain DLC_RAINFOREST
> {
> base_terrain DIRT
>
> if PACIFICEXTRASPACE
> number_of_tiles 200
> number_of_clumps 18
> else
> number_of_tiles 80
> number_of_clumps 9
> endif
>
> spacing_to_other_terrain_types 4
> set_avoid_player_start_areas
> }
> ```

**Vitruvius:** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

Here it is as it should be:

```rms
/* 4 */
```

The rest is in order. I take for granted that `SPECIALJUNGLELEAVES` is defined in a part you did not send.

---

### 324

> **They ask:** Does this hold together?
>
> ```rms
> <OBJECTS_GENERATION>
> /* scattered gold */
> create_object GOLD {
>   if TINY_MAP number_of_groups 7
>   else number_of_groups 9320
>   endif
>   number_of_objects 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   set_circular_placement
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 21
>   terrain_to_place_on GRASS2
>   avoid_forest_zone 3
> }
>
> /* scattered stone */
> create_object STONE {
>   if TINY_MAP
>     number_of_groups 5
>     temp_min_distance_group_placement 23
>   else
>     number_of_groups 9320
>     temp_min_distance_group_placement 26
>   endif
>   number_of_objects 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 28
>   set_circular_placement
>   min_distance_group_placement 2
>
>   terrain_to_place_on GRASS2
>   avoid_forest_zone 3
> }
>
> /* birds */
> create_object HAWK {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 3 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 325

> **They ask:** My VILLAGER never appears, and the block looks right to me.
>
> ```rms
> /* =================================================================================================== */
> <OBJECTS_GENERATION>
>
> /* player starting objects */
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 5
>   set_circular_placement
>   min_distance_group_placement 1
> }
>
> create_object BLANKOBJECT {
>   number_of_objects 4
>   set_place_for_every_player
>   min_distance_to_players 23
>   max_distance_to_players 23
>   find_closest
>   actor_area 1
>   actor_area_radius 5
> }
>
> create_object BLANKOBJECT {
>   number_of_objects 4
>   set_place_for_every_player
>   min_distance_to_players 23
>   max_distance_to_players 23
>   find_closest
>   actor_area 2
>   actor_area_radius 2
> }
> ```

**Vitruvius:** `VILLAGER` must lie at least 7 tiles from the players and at most 5. No tile does both, so none is placed. The two numbers have changed places.

Mended:

```rms
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 1
}
```

Nothing else here troubles me. Try it in the game.

---

### 326

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <PLAYER_SETUP>
> if LR_SANDMAZE
>
> <LAND_GENERATION>
> base_terrain BEACH
>
>   create_player_lands
>   {
>     terrain_type GRASS
>     land_percent 100
>     base_size 14
>     border_fuzziness 15
>     clumping_factor 15
>     other_zone_avoidance_distance 15
> start_random
> percent_chance 95
> percent_chance 5
> set_zone_by_team
>   }
>
>   create_land
>   {
>     terrain_type WATER
>     land_percent 100
>     border_fuzziness 15
>     clumping_factor 15
> bottom_border 40
> top_border 40
> left_border 40
> right_border 40
>     other_zone_avoidance_distance 15
>   }
>
> <TERRAIN_GENERATION>
>
>   create_terrain PINE_FOREST
>   {
>     land_percent 12
>     number_of_clumps 25
>     clumping_factor 15
>     spacing_to_other_terrain_types 4
>     set_avoid_player_start_areas
>     set_scale_by_groups
>   }
>
>   create_terrain FOREST
>   {
>     base_terrain BEACH
>     land_percent 3
>     number_of_clumps 60
>     clumping_factor 25
>     spacing_to_other_terrain_types 2
>     set_avoid_player_start_areas
>     set_scale_by_groups
>   }
>
> endif
>
> <OBJECTS_GENERATION>
>
> /* ********************************************************************** */
>
> create_object TOWN_CENTER
> {
>   set_place_for_every_player
>   group_placement_radius     18
>   min_distance_to_players    0
>   max_distance_to_players    0
> }
> ```

**Vitruvius:** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

Put this in its place:

```rms
create_player_lands
  {
    terrain_type GRASS
    land_percent 100
    base_size 14
    border_fuzziness 15
    clumping_factor 15
    other_zone_avoidance_distance 15
start_random
percent_chance 95
percent_chance 5
set_zone_by_team
end_random
  }
```

Nothing else here troubles me. Try it in the game.

---

### 327

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
> if DEATH_MATCH
> elseif INFINITE_RESOURCES
> else
>
>   if SNOW_ON
> create_terrain DLC_FORESTDEAD
>   elseif SNOW_OFF
> create_terrain DLC_FORESTAUTUMN
>   endif
> {
>   if SNOW_ON
> base_terrain SNOW
>   elseif SNOW_OFF
> base_terrain DLC_DRYGRASS
>   endif
> land_percent 2
> number_of_clumps 32
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
>
> endif
>
> if SNOW_ON
> create_terrain GRASS
> elseif SNOW_OFF
> create_terrain GRASS
> endif
> {
> if SNOW_ON
> base_terrain SNOW
> elseif SNOW_OFF
> base_terrain DLC_DRYGRASS
> endif
> land_percent 3
> number_of_clumps 8
> spacing_to_other_terrain_types 0
> set_avoid_player_start_areas
> height_limits 0 0
> terrain_mask 1
> }
>
> /*
>
> if SNOW_ON
> create_terrain ICE
> {
> base_terrain GRASS_SNOW
> land_percent 100
> number_of_clumps 1000
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
> endif
>
> if SNOW_ON
> create_terrain ICE
> {
> base_terrain GRASS_SNOW
> land_percent 100
> number_of_clumps 1000
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
> endif
>
> if SNOW_ON
> create_terrain ICE
> {
> base_terrain GRASS_SNOW
> land_percent 100
> number_of_clumps 1000
> spacing_to_other_terrain_types 2
> set_avoid_player_start_areas
> }
> endif
>
> */
>
> if SNOW_ON
> create_terrain DLC_FORESTDEAD
> elseif SNOW_OFF
> create_terrain DLC_FORESTAUTUMN
> endif
> {
> if SNOW_ON
> base_terrain DIRT3
> elseif SNOW_OFF
> base_terrain LEAVES
> endif
> land_percent 3
> number_of_clumps 180
> spacing_to_other_terrain_types 3
> set_avoid_player_start_areas
>
> if SNOW_ON
> create_terrain GRASS
> elseif SNOW_OFF
> create_terrain DLC_DESERTGRAVEL
> endif
> {
> if SNOW_ON
> base_terrain SNOW
> else if SNOW_OFF
> base_terrain DLC_DRYGRASS
> endif
> land_percent 7
> number_of_clumps 40
> spacing_to_other_terrain_types 4
> set_avoid_player_start_areas
> terrain_mask 1
> }
>
> if SNOW_ON
> create_terrain SNOW
> {
> base_terrain DIRT3
> land_percent 100
> number_of_clumps 100
> terrain_mask 1
> }
>
> create_terrain SNOW
> {
> base_terrain DIRT3
> land_percent 100
> number_of_clumps 100
> }
> terrain_mask 1
>
> create_terrain SNOW
> {
> base_terrain DIRT3
> land_percent 100
> number_of_clumps 100
> terrain_mask 1
> }
>
> create_terrain SNOW
> {
> base_terrain DIRT3
> land_percent 100
> number_of_clumps 100
> terrain_mask 1
> }
> endif
>
> if SNOW_ON
> color_correction CC_WINTER
> elseif SNOW_OFF
> color_correction CC_AUTUMN
> endif
>
> if SNOW_ON
> create_terrain ICE
> {
> base_terrain DLC_BOGLAND
> land_percent 1000
> number_of_clumps 100
> }
>
> create_terrain ICE
> {
> base_terrain DLC_BOGLAND
> land_percent 100
> number_of_clumps 100
> }
> endif
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The block of `create_terrain DLC_FORESTAUTUMN endif` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_terrain DLC_FORESTAUTUMN
endif
{
if SNOW_ON
base_terrain DIRT3
elseif SNOW_OFF
base_terrain LEAVES
endif
land_percent 3
number_of_clumps 180
spacing_to_other_terrain_types 3
set_avoid_player_start_areas
}
```

**2.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_terrain DLC_DESERTGRAVEL
endif
{
if SNOW_ON
base_terrain SNOW
elseif SNOW_OFF
base_terrain DLC_DRYGRASS
endif
land_percent 7
number_of_clumps 40
spacing_to_other_terrain_types 4
set_avoid_player_start_areas
terrain_mask 1
}
```

**3.** The block of `create_terrain SNOW` is closed one line too early, and `terrain_mask 1` is left outside. A setting counts only between the braces.

```rms
create_terrain SNOW
{
base_terrain DIRT3
land_percent 100
number_of_clumps 100
terrain_mask 1
}
```

**4.** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

```rms
create_terrain ICE
{
base_terrain DLC_BOGLAND
land_percent 100
number_of_clumps 100
}
```

I have read it, not played it: generate it once and look. I take for granted that `DLC_BOGLAND` is defined in a part you did not send.

---

### 328

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <LAND_GENERATION>
> /* ======================== GIGANTIC */
> if GIGANTIC_MAP
> create_land
> {
>     terrain_type                     LAYER_E
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          21
>   left_border                      33
>   right_border                     33
>   top_border                       33
>   bottom_border                    33
> zone 58
> }
>
> create_land
> {
>     terrain_type                     LAYER_E
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          22
>   left_border                      33
>   right_border                     33
>   top_border                       33
>   bottom_border                    33
> zone 59
> }
>
> create_land
> {
>     terrain_type                     LAYER_E
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          24
>   left_border                      33
>   right_border                     33
>   top_border                       33
>   bottom_border                    33
> zone 60
> }
> endif
>
> /* ======================== LUDIKRIS */
> if LUDIKRIS_MAP
> create_land
> {
>     terrain_type                     LAYER_E
>   land_percent                     2
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          21
>   left_border                      33
>   right_border                     33
>   top_border                       33
>   bottom_border                    33
> zone 58
> }
>
> create_land
> {
>     terrain_type                     LAYER_E
>   land_percent                     2
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          22
>   left_border                      33
>   right_border                     33
>   top_border                       33
>   bottom_border                    33
> zone 59
> }
>
> create_land
> {
>     terrain_type                     LAYER_E
>   land_percent                     2
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          24
>   left_border                      33
>   right_border                     33
>   top_border                       33
>   bottom_border                    33
> zone 60
> }
> endif
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> #const 37 ICY_SHORE
> ```

**Vitruvius:** Name and number have changed places. First comes the name: `#const ICY_SHORE 37`.

Put this in its place:

```rms
#const ICY_SHORE 37
```

I found nothing else wrong in what you sent.

---

### 329

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <OBJECTS_GENERATION>
>
> /* PLAYER START OBJECTS */
>
> create_object TOWN_CENTER
> {
>   set_place_for_every_player
>   if NO_TC
>      number_of_objects          0
>   elseif ONE_TC
>      number_of_objects          1
>   endif
>   group_placement_radius     18
>   min_distance_to_players    0
>   max_distance_to_players    0
> }
>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       6
> }
>
> if ONE_SCOUT
> create_object SCOUT
> {
>   number_of_objects             rnd(1, 3)
>   set_place_for_every_player
>   min_distance_to_players       8
>   max_distance_to_players       12
> }
> endif
>
> if TWO_SCOUT
> create_object SCOUT
> {
>   number_of_objects             2
>   set_place_for_every_player
>   min_distance_to_players       8
>   max_distance_to_players       12
> }
> endif
>
> create_object RELIC
> {
>   if NO_RELIC
>      number_of_objects            0
>   elseif EXTRA_LOW_RELIC
>      number_of_objects            2
>   elseif LOW_RELIC
>      number_of_objects            5
>   elseif STANDARD_RELIC
>      number_of_objects            7
>   elseif HIGH_RELIC
>      number_of_objects            9
>   elseif EXTRA_HIGH_RELIC
>      number_of_objects            12
>      set_scaling_to_map_size
>   endif
>
>   min_distance_to_players     25
>   temp_min_distance_group_placement 20
> }
>
> /* SPECIAL STUFF FOR REGICIDE */
>
> if REGICIDE
> create_object VILLAGER
> {
>   number_of_objects             7
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       6
> }
>
> create_object KING
> {
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       6
> }
>
> create_object CASTLE
> {
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    10
> }
>
> endif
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

[Next page](wounds_v1_12.md)
