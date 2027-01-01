# Bug and cure: real maps, broken and mended, page 29 of 34

### 828

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <OBJECTS_GENERATION>
> if REGICIDE
>
> create_object VILLAGER
> {
> number_of_objects 7
> set_place_for_every_player
> min_distance_to_players 6
> max_distance_to_players 7
> }
>
> create_object KING
> {
> set_place_for_every_player
> min_distance_to_players 6
> max_distance_to_players 7
> }
>
> create_object CASTLE
> {
> set_place_for_every_player
> min_distance_to_players 10
> max_distance_to_players 11
> }
>
> endif
>
> create_object TURKEY
> {
> number_of_objects 4
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players    11
> max_distance_to_players    9
> }
>
> create_object TURKEY
> {
> number_of_objects 2
> number_of_groups 2
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> temp_min_distance_group_placement 8
> min_distance_to_players    14
> max_distance_to_players    23
> }
>
> create_object JAVELINA
> {
> number_of_objects 1
> set_place_for_every_player
> set_gaia_object_only
> min_distance_to_players 16
> max_distance_to_players 20
> }
> ```

**Vitruvius:** `TURKEY` must lie at least 11 tiles from the players and at most 9. No tile does both, so none is placed. The two numbers have changed places.

Mended:

```rms
create_object TURKEY
{
number_of_objects 4
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players    9
max_distance_to_players    11
}
```

The rest is in order.

---

### 829

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
> // each base with a separate terrain now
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

**Vitruvius:** Wrong:

```rms
// each base with a separate terrain now
```

Right:

```rms
/* each base with a separate terrain now */
```

`//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

---

### 830

> **They ask:** Is my random number written correctly?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT
> {
>   base_terrain                   ROAD
>   number_of_clumps               100
>   land_percent                   100
> }
>
> create_terrain GRASS3
> {
>   base_terrain                   GRASS
>   number_of_clumps               16
>   spacing_to_other_terrain_types 0
>   land_percent                   1
>   set_scale_by_size
>   terrain_mask 1
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps               7
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /* ****************************************************** */
> <OBJECTS_GENERATION>
>
> #define GNR_NORMALTC
> #define GNR_STARTVILLS
> #define GNR_CLASSICSCOUT
>
> #define GNR_GIVERELICS
> #define GNR_RELICMODERN_MEDIUM
>
> #define GNR_REGICIDECLASSIC
>
> #const KERICEK 59
> #define GNR_6KER
>
> #define GNR_RESCLOSE
> #define GNR_EMP_W_CRAMPED
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
> #define GNR_EMP_CLUMPLUMBER
> #define GNR_EMP_LIMITTO5FARMS
>
> #define GNR_STARTGOLD54M
> #define GNR_STARTSTONE43M
>
> #define GNR_STARTGS_5WBLOCK
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
>
> #const HERDABLE_A 833
> #const HERDABLE_B 833
>
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD22CLASSIC_B
>
> #const HUNTABLE 65
>
> #define GNR_GIVEHUNT
> #define GNR_HUNT3OR4CLASSIC
>
> #const LURABLE_A 822
> #const LURABLE_B 822
>
> #define GNR_GIVELURES
> #define GNR_CLASSICLURES_THREE
>
> #define GNR_FARGMODERN_GIVE
> #define GNR_FARSMODERN_GIVE
>
> #define GNR_FARG_CLASSIC
> #define GNR_FARS_CLASSIC
>
> #include_drs GeneratingObjects.inc
>
> if BATTLE_ROYALE
> else
>
> create_object JAGUAR
> {
>   number_of_objects          rnd(1, 3)
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players    37
>   max_distance_to_players    40
> }
>
> create_object WOLF
> {
>   number_of_objects          1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_group_placement 12
>   min_distance_to_players    37
>   max_distance_to_players    40
> }
>
> endif
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

So it should stand:

```rms
create_object JAGUAR
{
  number_of_objects rnd(1,3)
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players    37
  max_distance_to_players    40
}
```

Everything else may stay as it is. Generate the map and see.

---

### 831

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_JUNGLEGRASS {
>   base_terrain GRASS2
>   land_percent 10
>   number_of_clumps 15
>   set_scale_by_groups
>   terrain_mask 1
> }
> create_terrain DIRT3 {
>   base_terrain GRASS
>   land_percent 5
>   number_of_clumps 10
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> /* =================================================================================================== */
> <CONNECTION_GENERATION>
>
> /* first create custom beaches */
> create_connect_all_lands {
> replace_terrain BEACH DLC_BEACH3
> terrain_size WATER 999 0
> terrain_size MED_WATER 999 0
> }
>
> /* =================================================================================================== */
> <OBJECTS_GENERATION>
>
> create_object PACKED_TC
> {
>   set_place_for_every_player
>   terrain_to_place_on GRASS
>   find_closest
>   actor_area 1
>   actor_area_radius 6
>   min_distance_group_placement 1
>   avoid_actor_area 1
> }
> }
> create_object VILLAGER
> {
>   set_place_for_every_player
>   terrain_to_place_on GRASS
>   actor_area_to_place_in 1
>   temp_min_distance_group_placement 8
>   min_distance_group_placement 1
> }
>
> if REGICIDE
> create_object KING
> {
>   set_place_for_every_player
>   terrain_to_place_on GRASS
>   actor_area_to_place_in 1
>   temp_min_distance_group_placement 8
>   min_distance_group_placement 1
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** After `create_object PACKED_TC` stands a second `}` that closes nothing. Take it out.

```rms
create_object PACKED_TC
{
  set_place_for_every_player
  terrain_to_place_on GRASS
  find_closest
  actor_area 1
  actor_area_radius 6
  min_distance_group_placement 1
  avoid_actor_area 1
}
```

**2.** The `endif` that belongs to `if REGICIDE` is gone. Each `if` needs one, however many `elseif` stand between.

```rms
if REGICIDE
create_object KING
{
  set_place_for_every_player
  terrain_to_place_on GRASS
  actor_area_to_place_in 1
  temp_min_distance_group_placement 8
  min_distance_group_placement 1
}
endif
```

The rest of the piece is sound. The game has the last word. I take for granted that `PACKED_TC` is defined in a part you did not send.

---

### 832

> **They ask:** Do capitals matter in a map script?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 Set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 20
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>     terrain_mask 2
>   }
>
>   create_terrain BASE_BLEND_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 38
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_BLEND_B
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 4
>     number_of_clumps 14
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Commands are written in small letters only. `Set_scale_by_groups` is not the same word as `set_scale_by_groups`, so the game does not know it.

So it should stand:

```rms
create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

The rest is in order. I take for granted that `BASE_TERRAIN`, `BASE_FOREST`, `BASE_BLEND_A`, `BASE_BLEND_B` are defined in a part you did not send.

---

### 833

> **They ask:** I think there is a mistake in this part. Where?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOATEE
> {
>    number_of_objects 4
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    1
>    max_distance_to_players    3
> }
>
> /*
> start_random
> percent_chance 50
> create_object STONE
> percent_chance 50
> create_object GOLD
> end_random
> {
>   number_of_groups 1
>   number_of_objects 3
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 559
> }
> */
>
> #const ZEBRA 1019
> #const OSTRICH 1026
>
> create_object OSTRICH
> {
>   number_of_groups 180
>   number_of_objects 4
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 18
>   min_distance_group_placement 3
>   terrain_to_place_on SAVANNAH
>   avoid_forest_zone 2
> }
>
> create_object GOATEE
> {
>   number_of_groups 9999
>   number_of_objects 2
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   terrain_to_place_on SAVANNAH
>   temp_min_distance_group_placement 20 /* raised from 14 */
>   avoid_forest_zone 2
>   min_distance_group_placement 2
>   max_distance_to_other_zones 9
> }
>
> #const ELEPHANT 1301
> ```

**Vitruvius:** I find no fault in it: every one of the 3 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `GOATEE`, `SAVANNAH` are defined in a part you did not send. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 834

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SIEGE_WORKSHOP
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   actor_area_to_place_in 3524
>   avoid_actor_area 3523
>   temp_min_distance_group_placement 40
> }
>
> /* island camps */
>
> create_object CASTLE
> {
>   number_of_objects 999
>   set_gaia_object_only
>   terrain_to_place_on SUPERMUD
>   temp_min_distance_group_placement 12
>   actor_area 5001
>   actor_area_radius 6
> }
>
> create_object STRANGETRADE
> {
>   number_of_objects 999
>   set_gaia_object_only
>   terrain_to_place_on SUPERMUD
>   temp_min_distance_group_placement 12
>   actor_area_to_place_in 5001
> }
>
> create_object HARBOUR
> {
>   number_of_objects 1
>   number_of_groups 9999
>   set_gaia_object_only
>   temp_min_distance_group_placement 4
>   actor_area_to_place_in 5001
>   avoid_actor_area 3500
> }
>
> create_object CASTLE
> {
>   number_of_objects 999
>   set_gaia_object_only
>   terrain_to_place_on DLC_DESERTGRAVEL
>   temp_min_distance_group_placement 12
>   actor_area 5001
>   actor_area_radius 6
> }
>
> create_object DLC_ELITEBATTLEELEPHANT
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   actor_area_to_place_in 5001
>   temp_min_distance_group_placement 3
>   avoid_forest_zone 2
>   set_gaia_unconvertible
> }
>
> create_object STRANGETRADE
> {
>   number_of_objects 999
>   set_gaia_object_only
>   terrain_to_place_on DLC_DRYGRASS
>   temp_min_distance_group_placement 12
> }
>
> create_object STABLE
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   temp_min_distance_group_placement 12
>   min_distance_group_placement 2
>   actor_area 4180
>   actor_area_radius 4
>   terrain_to_place_on DLC_DRYGRASS
> }
>
> create_object ARCHERY_RANGE
> {
>   number_of_objects rnd(9998, 10001)
>   set_gaia_object_only
>   temp_min_distance_group_placement 12
>   min_distance_group_placement 2
>   actor_area 4181
>   actor_area_radius 4
>   avoid_actor_area 4180
>   terrain_to_place_on DLC_DRYGRASS
> }
>
> create_object BARRACKS
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   temp_min_distance_group_placement 12
>   min_distance_group_placement 2
>   actor_area 4182
>   actor_area_radius 4
>   avoid_actor_area 4181
>   avoid_actor_area 4180
>   terrain_to_place_on DLC_DRYGRASS
> }
>
> create_object SIEGE_WORKSHOP
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   temp_min_distance_group_placement 12
>   min_distance_group_placement 2
>   actor_area 4183
>   actor_area_radius 4
>   avoid_actor_area 4182
>   avoid_actor_area 4181
>   avoid_actor_area 4180
>   terrain_to_place_on DLC_DRYGRASS
> }
>
> create_object DLC_ELITEKARAMBIT
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   temp_min_distance_group_placement 4
>   set_gaia_unconvertible
>   terrain_to_place_on DLC_DRYGRASS
> }
>
> create_object DLC_ELITEBATTLEELEPHANT
> {
>   number_of_objects 9999
>   set_gaia_object_only
>   temp_min_distance_group_placement 7
>   set_gaia_unconvertible
>   terrain_to_place_on DLC_DRYGRASS
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(9998, 10001)` falls in two. Write it in one piece: `rnd(9998,10001)`.

The piece mended:

```rms
create_object ARCHERY_RANGE
{
  number_of_objects rnd(9998,10001)
  set_gaia_object_only
  temp_min_distance_group_placement 12
  min_distance_group_placement 2
  actor_area 4181
  actor_area_radius 4
  avoid_actor_area 4180
  terrain_to_place_on DLC_DRYGRASS
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `SUPERMUD`, `STRANGETRADE`, `HARBOUR` are defined in a part you did not send.

---

### 835

> **They ask:** Just show me the faulty line and its cure.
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

### 836

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> /* scattered gold */
> create_object GOLD {
>   if TINY_MAP number_of_groups 7
>   else number_of_groups 9320
>   endif
>   number_of_objects 3
>   set_tight grouping
>   set_gaia_object_only
>   min_distance_to_players 25
>   set_circular_placement
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 21
>   terrain_to_place_on GRASS2
>   avoid_forest_zone 3
> }
>
> // scattered stone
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
>   terrain_to_plaec_on GRASS2
>   avoid_forest_zone 3
> }
>
> /*birds */
> create_object HAWK {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object GOLD {
  if TINY_MAP number_of_groups 7
  else number_of_groups 9320
  endif
  number_of_objects 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  set_circular_placement
  min_distance_group_placement 3
  temp_min_distance_group_placement 21
  terrain_to_place_on GRASS2
  avoid_forest_zone 3
}
```

**2.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* scattered stone */
```

**3.** In `create_object STONE` the word `terrain_to_plaec_on` is misspelt. It should be `terrain_to_place_on`. There is no error message for this, so the line simply does nothing.

```rms
create_object STONE {
  if TINY_MAP
    number_of_groups 5
    temp_min_distance_group_placement 23
  else
    number_of_groups 9320
    temp_min_distance_group_placement 26
  endif
  number_of_objects 2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 28
  set_circular_placement
  min_distance_group_placement 2

  terrain_to_place_on GRASS2
  avoid_forest_zone 3
}
```

**4.** Between `/*` and the first word a space is missing. Without it this is no remark to the game.

```rms
/* birds */
```

The rest is in order.

---

### 837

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

Mended:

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

### 838

> **They ask:** Can you mend this?
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_BLEND_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 12
>     number_of_clumps
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_BLEND_B
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_BLEND_A
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 6
>     number_of_clumps 32
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 48 is my choice and not my knowledge.

Here it is as it should be:

```rms
create_terrain BASE_BLEND_A
{
  base_terrain BASE_TERRAIN
  land_percent 12
  number_of_clumps 48
  set_scale_by_groups
  terrain_mask 1
}
```

The rest is in order. I take for granted that `BASE_BLEND_A`, `BASE_TERRAIN`, `BASE_BLEND_B` are defined in a part you did not send.

---

### 839

> **They ask:** I made a mess of this. What must I change?
>
> > *[Map of 3,256 characters, whole in the lesson itself.]*

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands {
  terrain_type GRASS
  number_of_tiles 1752
  base_size 14
  other_zone_avoidance_distance 10
  circle_radius rnd(38,40) 0
}
```

**2.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* required for land base elevation to work */
```

**3.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

```rms
create_terrain DESERT { base_terrain PLACEHOLDER_1 land_percent 100 number_of_clumps 9320 }
```

I found nothing else wrong in what you sent. I take for granted that `PLACEHOLDER_1` is defined in a part you did not send.

---

### 840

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

Here it is as it should be:

```rms
#const CRACKEDIT 40
```

The rest of the piece is sound. The game has the last word.

---

### 841

> **They ask:** I deleted something by accident, and I do not know what.
>
> ```rms
> <ELEVATION_GENERATION>
> #define GNRELEV_HEIGHT04
> #define GNRELEV_INTENSITY_D
> #define GNRELEV_LAY_D
>
> #include_drs GeneratingElevation.inc
>
> /* ****************************************************** */
>
> <CONNECTION_GENERATION>
>
> if AMAZTUN_FFA
>
> create_connect_to_nonplayer_land
> {
>   replace_terrain WOODIES  LAYER_A
>   terrain_cost    WOODIES   9 /* rasied from 4 */
>   terrain_cost    LAYER_C   1
>   terrain_size    WOODIES    6       0
>
> else
>
> create_connect_all_players_land
> {
>   replace_terrain WOODIES  LAYER_A
>   terrain_cost    WOODIES   9
>   terrain_cost    LAYER_C   1
>   if TINY_MAP
>   terrain_size    WOODIES    7       0
>   else
>   terrain_size    WOODIES    6       0
>   endif
> }
>
> endif
>
> create_connect_teams_lands
> {
>   replace_terrain LAYER_A  CESTA
>   replace_terrain LAYER_B  CESTA
>   replace_terrain LAYER_C  CESTA
>   replace_terrain WOODIES   CESTA
>   replace_terrain WOODIES_B  CESTA
>   replace_terrain VODA  MELCINA
>   replace_terrain MED_WATER     MELCINA
>   terrain_cost    VODA  7
>   terrain_cost    MED_WATER     7
>   terrain_cost    ICE           7
>   terrain_cost    WOODIES  7
>   terrain_cost    WOODIES_B    7
>   terrain_cost    LAYER_A  2
>   terrain_cost    LAYER_B  2
>   terrain_cost    LAYER_C  2
>   terrain_cost    BEACH         4
>   terrain_cost    CESTA   1
> if LUDIKRIS_MAP
>   terrain_size    VODA    3  1
>   terrain_size    MED_WATER     3       1
>   terrain_size    ICE           3       1
>   terrain_size    LAYER_A  3       0
>   terrain_size    LAYER_B  3       0
>   terrain_size    LAYER_C  3       0
>   terrain_size    WOODIES   3       0
>   terrain_size    WOODIES_B  3       0
> else
>   terrain_size    VODA  2       1
>   terrain_size    MED_WATER     2       1
>   terrain_size    ICE           2       1
>   terrain_size    LAYER_A  1       0
>   terrain_size    LAYER_B  1       0
>   terrain_size    LAYER_C  1       0
>   terrain_size    WOODIES   1       0
>   terrain_size    WOODIES_B  1       0
> endif
> }
> ```

**Vitruvius:** `create_connect_to_nonplayer_land` has no closing `}`. That one sign keeps the commands apart.

Mended:

```rms
create_connect_to_nonplayer_land
{
  replace_terrain WOODIES  LAYER_A
  terrain_cost    WOODIES   9 /* rasied from 4 */
  terrain_cost    LAYER_C   1
  terrain_size    WOODIES    6       0
}
```

I found nothing else wrong in what you sent.

---

### 842

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_land
> {
>   terrain_type DIRT3
>   land_percent 100
> if GIGANTIC_MAP
>   left_border 3
>   right_border 3
>   top_border 3
>   bottom_border 3
> elseif HUGE_MAP
>   left_border 4
>   right_border 4
>   top_border 4
>   bottom_border 4
> else if LARGE_MAP
>   left_border 5
>   right_border 5
>   top_border 5
>   bottom_border 5
> elseif MEDIUM_MAP
>   left_border 6
>   right_border 6
>   top_border 6
>   bottom_border 6
> else
>   left_border 6
>   right_border 6
>   top_border 6
>   bottom_border 6
> endif
>
>   border_fuzziness 20
>   zone 16
> }
>
> create_player_lands
> {
>   terrain_type GASS
> if GIGANTIC_MAP
>   land_percent 10
>   other_zone_avoidance_distance 40
> elseif HUGE_MAP
>   land_percent 12
>   other_zone_avoidance_distance 34
> elseif LARGE_MAP
>   land_percent 17
>   other_zone_avoidance_distance 29
> elseif MEDIUM_MAP
>   land_percent 16
>   other_zone_avoidance_distance 29
> elseif SMALL_MAP
>   land_percent 18
>   other_zone_avoidance_distance 24
> else
>   land_percent 20
>   other_zone_avoidance_distance 24
> endif
>
>   left_border 0
>   right_border 0
>   top_border 0
>   bottom_border 0
>   base_size 14
>   border_fuzziness 99
> }
>
>
> /* TOP OF THE PLATEAU */
>
> create_terrain DIRT
> {
>   base_terrain DIRT3
>   number_of_clumps 10
>   height_limits 7 7
>   spacing_to_other_terrain_types 0
>   land_percent 100
>   set_scale_by_size
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_land
{
  terrain_type DIRT3
  land_percent 100
if GIGANTIC_MAP
  left_border 3
  right_border 3
  top_border 3
  bottom_border 3
elseif HUGE_MAP
  left_border 4
  right_border 4
  top_border 4
  bottom_border 4
elseif LARGE_MAP
  left_border 5
  right_border 5
  top_border 5
  bottom_border 5
elseif MEDIUM_MAP
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
else
  left_border 6
  right_border 6
  top_border 6
  bottom_border 6
endif

  border_fuzziness 20
  zone 16
}
```

**2.** There is no `GASS`. The name is `GRASS`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_player_lands
{
  terrain_type GRASS
if GIGANTIC_MAP
  land_percent 10
  other_zone_avoidance_distance 40
elseif HUGE_MAP
  land_percent 12
  other_zone_avoidance_distance 34
elseif LARGE_MAP
  land_percent 17
  other_zone_avoidance_distance 29
elseif MEDIUM_MAP
  land_percent 16
  other_zone_avoidance_distance 29
elseif SMALL_MAP
  land_percent 18
  other_zone_avoidance_distance 24
else
  land_percent 20
  other_zone_avoidance_distance 24
endif

  left_border 0
  right_border 0
  top_border 0
  bottom_border 0
  base_size 14
  border_fuzziness 99
}
```

**3.** The heading `<TERRAIN_GENERATION>` is missing before `create_terrain DIRT`. Each command belongs to its section, and without the heading this one stands in the section above.

```rms
<TERRAIN_GENERATION>

/* TOP OF THE PLATEAU */

create_terrain DIRT
{
  base_terrain DIRT3
  number_of_clumps 10
  height_limits 7 7
  spacing_to_other_terrain_types 0
  land_percent 100
  set_scale_by_size
}
```

The rest of the piece is sound. The game has the last word.

---

### 843

> **They ask:** Is every line here in its right place?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_WATER5 {
>   base_terrain DLC_NEWSHALLOW
>   land_percent 100
>   terrain_mask 1
>   spacing_to_other_terrain_types 1
> }
> create_terrain DLC_WATER5 {
>   base_terrain DLC_NEWSHALLOW
>   land_percent 100
>   spacing_to_other_terrain_types 2
> }
> create_terrain WATER {
>   base_terrain DLC_WATER5
>   land_percent 100
>   terrain_mask 1
>   spacing_to_other_terrain_types 1
> }
> create_terrain WATER {
>   base_terrain DLC_WATER5
>   land_percent 100
>   spacing_to_other_terrain_types 2
> }
> create_terrain MED_WATER {
>   base_terrain WATER
>   land_percent 100
>   terrain_mask 1
>   spacing_to_other_terrain_types 1
> }
> create_terrain MED_WATER {
>   number_of_objects 5
>   base_terrain WATER
>   land_percent 100
>   spacing_to_other_terrain_types 2
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   land_percent 100
>   spacing_to_other_terrain_types 1
>   terrain_mask 1
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   land_percent 100
>   spacing_to_other_terrain_types 2
> }
> create_terrain DLC_WATER4 {
>   base_terrain DEEP_WATER
>   land_percent 100
>   spacing_to_other_terrain_types 1
>   terrain_mask 1
> }
> create_terrain DLC_WATER4 {
>   base_terrain DEEP_WATER
>   land_percent 100
>   spacing_to_other_terrain_types 2
> }
> ```

**Vitruvius:** In `create_terrain MED_WATER` stands `number_of_objects 5`, a word for `create_object`. `create_terrain` does not know it.

Here it is as it should be:

```rms
create_terrain MED_WATER {
  base_terrain WATER
  land_percent 100
  spacing_to_other_terrain_types 2
}
```

The rest is in order.

---

### 844

> **They ask:** I think there is a mistake in this part. Where?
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
>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> number_of_clumps               8
> spacing_to_other_terrain_types 3
> land_percent 5
> }
>
> create_terrain DEEP_WATER
> {
> base_terrain MED_WATER
> number_of_clumps               30
> spacing_to_other_terrain_types 1
> land_percent 1
> }
>
> create_terrain WATER
> {
> base_terrain SHALLOW
> land_percent 100
> }
>
> <OBJECTS_GENERATION>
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
> ```

**Vitruvius:** I find no fault in it: every one of the 13 blocks is closed, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 845

> **They ask:** Tight or loose? I do not see what I get.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DLC_OSTRICH {
>     number_of_groups 9320
>   number_of_objects 2
>   set_loose_grouping
>   set_tight_grouping
>     set_gaia_object_only
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 24
>   avoid_forest_zone 1
>   max_distance_to_other_zones 1
>   min_distance_to_players 18
>   set_circular_placement
>
> }
>
> create_object TREE_I {
>   second_object DLC_STELAE_C
>   resource_delta 99875
>   number_of_objects 20
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 5
>   set_circular_placement
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 12
>   max_distance_to_other_zones 1
> }
>
> create_object STORMY_DOG {
>   number_of_objects 1
> }
>
> create_object ROCK_PILE {
>   number_of_objects 3
>   group_variance 3
>   group_placement_radius 2
>   number_of_groups 30
>   min_distance_group_placement 1
>   min_distance_to_players 5
>   set_circular_placement
> }
> ```

**Vitruvius:** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

Here it is as it should be:

```rms
create_object DLC_OSTRICH {
    number_of_groups 9320
  number_of_objects 2
  set_loose_grouping
    set_gaia_object_only
  min_distance_group_placement 2
  temp_min_distance_group_placement 24
  avoid_forest_zone 1
  max_distance_to_other_zones 1
  min_distance_to_players 18
  set_circular_placement

}
```

The rest is in order. I take for granted that `STORMY_DOG`, `ROCK_PILE` are defined in a part you did not send.

---

### 846

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <ELEVATION_GENERATION>
>
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     if TINY_MAP
>       number_of_tiles 358
>       number_of_clumps 25
>     elseif SMALL_MAP
>       number_of_tiles 538
>       number_of_clumps 38
>     elseif MEDIUM_MAP
>       number_of_tiles 717
>       number_of_clumps 50
>     elseif LARGE_MAP
>       number_of_tiles 1024
>       number_of_clumps 72
>     elseif HUGE_MAP
>       number_of_tiles 1229
>       number_of_clumps 86
>     elseif GIGANTIC_MAP
>       number_of_tiles 1485
>       number_of_clumps 104
>     elseif LUDIKRIS_MAP
>       number_of_tiles 5888
>       number_of_clumps 414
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
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 12
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain BOG_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 4
>     number_of_clumps 12
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 1
>     height_limits 0 0
> }
> set_flat_terrain_only
>
>   #define INDEPENDENT_FOREST
> ```

**Vitruvius:** The block of `create_terrain BOG_TERRAIN` is closed one line too early, and `set_flat_terrain_only` is left outside. A setting counts only between the braces.

Here it is as it should be:

```rms
create_terrain BOG_TERRAIN
{
  base_terrain BASE_TERRAIN
  land_percent 4
  number_of_clumps 12
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 1
  height_limits 0 0
  set_flat_terrain_only
}
```

I found nothing else wrong in what you sent. I take for granted that `BASE_TERRAIN`, `BASE_FOREST`, `BOG_TERRAIN` are defined in a part you did not send.

---

### 847

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <LAND_GENERATION>
> create_land { number_of_tiles 0 base_size 1 land_positiion 25 49 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 26 47 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 26 46 Terrain_Type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 26 45 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 27 44 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size land_position 27 43 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> create_land { number_of_tiles 0 base_size 2 land_position 28 42 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** In `create_land` the word `land_positiion` is misspelt. It should be `land_position`. There is no error message for this, so the line simply does nothing.

```rms
create_land { number_of_tiles 0 base_size 1 land_position 25 49 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
```

**2.** Commands are written in small letters only. `Terrain_Type` is not the same word as `terrain_type`, so the game does not know it.

```rms
create_land { number_of_tiles 0 base_size 2 land_position 26 46 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
```

**3.** `base_size` stands there without its number. It needs one. Which you had, I cannot see; I wrote 2, so change it if you meant another.

```rms
create_land { number_of_tiles 0 base_size 2 land_position 27 43 terrain_type DLC_ROCK base_elevation 2 land_id 1337 }
```

The rest of the piece is sound. The game has the last word.

---

### 848

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <OBJECTS_GENERATION>
> /* =================================================================================================== */
> /* scattered map resources */
>
> create_object RELIC {
>   max_distance_to_other_zones 2
>   avoid_forest_zone 2
>   avoid_actor_area 1026
>   min_distance_group_placement 1
>   if TINY_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 35
>   elseif SMALL_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 38
>   elseif MEDIUM_MAP
>     number_of_objects 5
>     temp_min_distance_group_placement 38
>   elseif LARGE_MAP
>     number_of_objects 7
>     temp_min_distance_group_placement 48
>   elseif HUGE_MAP
>     number_of_objects 8
>     temp_min_distance_group_placement 52
>   else
>     number_of_objects 999
>     temp_min_distance_group_placement 52
> }
>
> create_object SHOREFISH_TYPE {
>   number_of_objects 9320
>   set_gaia_object_only
>   temp_min_distance_group_placement 6
> }
> ```

**Vitruvius:** The `endif` that belongs to `if TINY_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

Put this in its place:

```rms
create_object RELIC {
  max_distance_to_other_zones 2
  avoid_forest_zone 2
  avoid_actor_area 1026
  min_distance_group_placement 1
  if TINY_MAP
    number_of_objects 5
    temp_min_distance_group_placement 35
  elseif SMALL_MAP
    number_of_objects 5
    temp_min_distance_group_placement 38
  elseif MEDIUM_MAP
    number_of_objects 5
    temp_min_distance_group_placement 38
  elseif LARGE_MAP
    number_of_objects 7
    temp_min_distance_group_placement 48
  elseif HUGE_MAP
    number_of_objects 8
    temp_min_distance_group_placement 52
  else
    number_of_objects 999
    temp_min_distance_group_placement 52
  endif
}
```

The rest is in order. I take for granted that `SHOREFISH_TYPE` is defined in a part you did not send.

---

### 849

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <TERRAIN_GENERATION>
>   color_correction COLOUR_MOOD
>
>   create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 100 number_of_clumps 512 }
>   create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 100 number_of_clumps 512 }
>   create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 1000 number_of_clumps 512 }
>   create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 100 number_of_clumps 512 }
>   create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 100 number_of_clumps 512 }
>   create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 100 number_of_clumps 512 }
>   create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 100 number_of_clumps 512 }
> ```

**Vitruvius:** Wrong:

```rms
create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 1000 number_of_clumps 512 }
```

Right:

```rms
create_terrain RESTRICTIVE_TERRAIN { base_terrain PLACEHOLDER_GROUND land_percent 100 number_of_clumps 512 }
```

A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

---

### 850

> **They ask:** check this please
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain WATER
> {
>   base_terrain SHALLOW
> if TINY_MAP
> number_of_tiles 80
> elseif MEDIUM_MAP
> number_of_tiles 100
> else
> number_of_tiles 125
> endif
>
> number_of_clumps 15
> }
>
> create_terrain BEACH
> {
>   base_terrain SHALLOW
> if TINY_MAP
> number_of_tiles 140
> elseif MEDIUM_MAP
> number_of_tiles 180
> else
> number_of_tiles 200
> endif
>
> number_of_clumps 30
> }
>
> create_terrain DIRT2
> {
>   base_terrain BEACH
> if TINY_MAP
> number_of_tiles 50
> elseif MEDIUM_MAP
> number_of_tiles 60
> else
> number_of_tiles 70
> endif
>
> number_of_clumps 30
> }
>
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 17
>   number_of_clumps 13
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain FOREST
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 5
>   number_of_tiles 900
>   number_of_clumps 6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** You give the size of `create_terrain FOREST` twice, once in percent and once in tiles. Only one of them may stand there.

So it should stand:

```rms
create_terrain FOREST
{
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 5
  number_of_clumps 6
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Nothing else here troubles me. Try it in the game.

---

### 851

> **They ask:** More than one thing is wrong here. Mend them.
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
>   elseif THEME_TROPICAL
>     color_correction CC_JUNGLE
>   elseif THEME_MANGROVE
>     color_correction CC_JUNGLE
>   elseif THEME_AUTUMN
>     color_correction CC_AUTUMN
>   elseif THEME_AUTUMN_COLD
>     color_correction CC_WINTER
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
> }
> set_flat_terrain_only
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
>   number_of_tiles 900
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

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `if THEME_AMERICAN` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
if THEME_AMERICAN
  color_correction CC_JUNGLE
elseif THEME_COLD
  color_correction CC_WINTER
elseif THEME_AFRICAN
  color_correction CC_DESERT
elseif THEME_EASTERN
  color_correction CC_DESERT
elseif THEME_TROPICAL
  color_correction CC_JUNGLE
elseif THEME_MANGROVE
  color_correction CC_JUNGLE
elseif THEME_AUTUMN
  color_correction CC_AUTUMN
elseif THEME_AUTUMN_COLD
  color_correction CC_WINTER
endif
```

**2.** The block of `create_terrain TRANSITION_TERRAIN` is closed one line too early, and `set_flat_terrain_only` is left outside. A setting counts only between the braces.

```rms
create_terrain TRANSITION_TERRAIN
{
  base_terrain SLOPE_TERRAIN
  land_percent 100
  number_of_clumps 512
  spacing_to_other_terrain_types 1
  set_flat_terrain_only
}
```

**3.** You give the size of `create_terrain TRANSITION_TERRAIN` twice, once in percent and once in tiles. Only one of them may stand there.

```rms
create_terrain TRANSITION_TERRAIN
{
  base_terrain TRANSITION_PLACEHOLDER
  land_percent 100
  number_of_clumps 512
}
```

The rest is in order. I take for granted that `SLOPE_TERRAIN`, `TRANSITION_TERRAIN`, `TRANSITION_PLACEHOLDER`, `BASE_TERRAIN` are defined in a part you did not send.

---

### 852

> **They ask:** Everything after a certain point is missing on the map, though each block looks right.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DEER
> {
>   number_of_objects          4
>   group_placement_radius     3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    14
>   max_distance_to_players    30
> }
>
> /* ****************************************************** */
>
>
> create_elevation        7
> {
>   base_terrain                DIRT
>   number_of_clumps     15
>   number_of_tiles     2000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> /* ****************************************************** */
> <CLIFF_GENERATION>
> min_number_of_cliffs 30
> max_number_of_cliffs 60
> min_length_of_cliff  5
> max_length_of_cliff  20
> ```

**Vitruvius:** `create_elevation 7` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

The piece mended:

```rms
<ELEVATION_GENERATION>

create_elevation        7
{
  base_terrain                DIRT
  number_of_clumps     15
  number_of_tiles     2000
  set_scale_by_groups
  set_scale_by_size
}
```

Everything else may stay as it is. Generate the map and see.

---

### 853

> **They ask:** Find the bug in this.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain LAYER_A
> {
>   base_terrain                   LAYER_C
> if TINY_MAP
>   spacing_to_other_terrain_types 4
> elseif SMALL_MAP
>   spacing_to_other_terrain_types 4
> else
>   spacing_to_other_terrain_types 6
> endif
>   land_percent                   100
>   number_of_clumps               1000
> }
>
>   create_terrain LAYER_A
> {
>   base_terrain                   LAYER_C
> if TINY_MAP
>   spacing_to_other_terrain_types 3
> elseif SMALL_MAP
>   spacing_to_other_terrain_types 3
> else
>   spacing_to_other_terrain_types 6 /* originally 6 */
> endif
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> if PH_TROPHICALSOUTH
>   create_terrain WATER
> elseif PH_TROPHICALEAST
>   create_terrain WATER
> else
>   create_terrain VODA
> endif
> {
>   base_terrain                   LAYER_C
>   land_percent                   2
>   number_of_clumps               8
>   height_limits 0 0
>   spacing_to_other_terrain_types 1
> }
>
> if PH_TROPHICALSOUTH
>   create_terrain WATER
> elseif PH_TROPHICALEAST
>   create_terrain WATER
> else
>   create_terrain VODA
> endif
> {
>   base_terrain                   LAYER_C
>   land_percent                   2  /* orinally 2 */
>   number_of_clumps               8
>   height_limits 0 0
>   spacing_to_other_terrain_types 1
> }
>
>   create_terrain LAYER_A
> {
>   base_terrain                   LAYER_C
>   land_percent                   100
>   number_of_clumps     1000
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 5 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 854

> **They ask:** Something in here is broken.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_RAINFOREST {
>   base_terrain GRASS
>   land_percent 8
>   number_of_clumps 15
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
>
> create_terrain DLC_JUNGLEGRASS {
>   base_terrain GRASS
>   land_percent 15
>   number_of_clumps 10
>   set_scale_by_groups
>   terrain_mask 1
> }
> create_terrain LEAVES {
>   base_terrain GRASS
>   land_percent 15
>   number_of_clumps 10
>   set_scale_by_groups
>   terrain_mask 1
> create_terrain DLC_DRYGRASS {
>   base_terrain GRASS
>   land_percent 15
>   number_of_clumps 10
>   set_scale_by_groups
>   terrain_mask 1
> }
>
> <CONNECTION_GENERATION>
>
> create_connect_all_lands {
>   replace_terrain WATER SHALLOW
>
>   terrain_cost ICE 0
>   terrain_cost SNOW 0
>   terrain_cost WET_SAND 0
>   terrain_size WATER 1 0
> }
>
> create_connect_all_players_land {
>   replace_terrain WATER DLC_MANGROVESHALLOW
>
>   terrain_cost WET_GRAVEL 0
>   terrain_cost WATER 99999
>
>   terrain_size WATER 1 0
> }
> ```

**Vitruvius:** A `}` has been lost at the end of `create_terrain LEAVES`. Every `{` needs its partner, and here the next command begins while the block is still open.

Here it is as it should be:

```rms
create_terrain LEAVES {
  base_terrain GRASS
  land_percent 15
  number_of_clumps 10
  set_scale_by_groups
  terrain_mask 1
}
```

I found nothing else wrong in what you sent. I take for granted that `WET_SAND`, `WET_GRAVEL` are defined in a part you did not send.

---

### 855

> **They ask:** Short answer: which line, and what should it be?
>
> > *[Map of 3,221 characters, whole in the lesson itself.]*

**Vitruvius:** Wrong:

```rms
number_of_clumps
```

Right:

```rms
number_of_clumps 30
```

`number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 30, so change it if you meant another.

---

### 856

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
> if DESERT_MAP
>    create_terrain GRA.S3
> {
>   base_terrain                   DIRT
>   number_of_clumps               30
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> elseif ALPINE_MAP
> create_terrain GRASS
> {
>   min_distance_to_players 12
>   base_terrain                   GRASS2
>   number_of_clumps               30
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> elseif FROZEN_MAP
> create_terrain GRASS2
> {
>   base_terrain                   GRASS_SNOW
>   number_of_clumps               30
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> }
> elseif ASIAN_MAP
> create_terrain GRASS
> {
>   base_terrain                   GRAS2
>   number_of_clumps               30
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> else
> create_terrain DIRT3
> {
>   base_terrain                   GRASS
>   number_of_clumps               30
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> endif
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `min_distance_to_players 12` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

```rms
create_terrain GRASS
{
  base_terrain                   GRASS2
  number_of_clumps               30
  spacing_to_other_terrain_types 0
  land_percent                   2
  set_scale_by_size
}
```

**2.** Count the braces at `create_terrain GRASS2`: one is opened and two are closed.

```rms
create_terrain GRASS2
{
  base_terrain                   GRASS_SNOW
  number_of_clumps               30
  spacing_to_other_terrain_types 0
  land_percent                   2
  set_scale_by_size
}
```

**3.** There is no `GRAS2`. The name is `GRASS2`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_terrain GRASS
{
  base_terrain                   GRASS2
  number_of_clumps               30
  spacing_to_other_terrain_types 0
  land_percent                   2
  set_scale_by_size
}
```

The rest is in order.

---

### 857

> **They ask:** Is my random number written correctly?
>
> > *[Map of 3,396 characters, whole in the lesson itself.]*

**Vitruvius:** The game splits the script at every space, so `rnd(9998, 10001)` falls in two. Write it in one piece: `rnd(9998,10001)`.

So it should stand:

```rms
create_object ROCK
{
   number_of_objects rnd(9998,10001)
   set_gaia_object_only
   terrain_to_place_on     LEAVES
   actor_area 9410
   actor_area_radius 4
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `DIRT4`, `SAVANNAH`, `DRAGONFOREST` are defined in a part you did not send.

---

### 858

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object WOLF
> {
>   number_of_groups          2
>   set_loose_grouping
>   set_tight_grouping
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players    40
>   max_distance_to_players    120
> }
>
> /* ****************************************************** */
>
> <ELEVATION_GENERATION>
>
> create_elevation        4
> {
>   base_terrain                GRASS
>   number_of_clumps     15
>   number_of_tiles     800
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> create_elevation        4
> {
>   base_terrain                DIRT
>   number_of_clumps     15
>   number_of_tiles     800
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```

**Vitruvius:** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

The piece mended:

```rms
create_object WOLF
{
  number_of_groups          2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

The rest is in order.

---

[Next page](wounds_v1_30.md)
