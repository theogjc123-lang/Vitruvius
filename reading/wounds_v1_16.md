# Bug and cure: real maps, broken and mended, page 16 of 35

### 444

> **They ask:** Check the braces and the spelling for me.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SPAWN_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 1
>     number_of_clumps 64
>     set_scale_by_groups
>     height_limits 1 2
>     terrain_mask 1
>   }
>
>   create_terrain MOUNTAIN_FOREST
>   {
>     base_terrain SNOW_STRONG
>     land_percent 8
>     number_of_clumps 16
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain SPAWN_FOREST
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 2
>     number_of_clumps 32
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
>     clumping_factor -10
>     terrain_mask 1
>   }
>
>   create_terrain SPAWN_BLEND_A
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
>     clumping_factor -10
>     terrain_mask 1
>   }
> ```

**Vitruvius:** This piece is sound: every one of the 5 blocks is closed, and every command is spelled rightly and stands where it belongs. I take for granted that `SPAWN_TERRAIN`, `BASE_TERRAIN`, `MOUNTAIN_FOREST`, `SPAWN_FOREST`, `SPAWN_BLEND_A` are defined in a part you did not send. So I change nothing. I will not invent a fault to please you.

---

### 445

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <PLAYER_SETUP>
>   #include_drs includes/water_preset.inc
>   water_definition WATER_PRESET
>
>   direct_placement
>   ai_info_map_type MOUNTAIN_PASS 1 0
>
>   effect_amount GAIA_UPGRADE_UNIT TREE_AUTUMN_SNOW BUSH_SNOW 0
>
>   if CONFINED_SETUP
>     #const CONFINED_INCREASE 1.2
>   else
>     #const CONFINED_INCREASE = 1
>   endif
>
> <LAND_GENERATION>
>   base_terrain BASE_TERRAIN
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
>   if 1_PLAYER_GAME
>     #define GENERATE_LAND_1
>   elseif 2_PLAYER_GAME
>     #define GENERATE_LAND_1
>     #define GENERATE_LAND_2
>   elseif 3_PLAYER_GAME
>     #define GENERATE_LAND_1
>     #define GENERATE_LAND_2
>     #define GENERATE_LAND_3
>   elseif 4_PLAYER_GAME
>     #define GENERATE_LAND_1
>     #define GENERATE_LAND_2
>     #define GENERATE_LAND_3
>     #define GENERATE_LAND_4
>   elseif 5_PLAYER_GAME
>     #define GENERATE_LAND_1
>     #define GENERATE_LAND_2
>     #define GENERATE_LAND_3
>     #define GENERATE_LAND_4
>     #define GENERATE_LAND_5
>   elseif 6_PLAYER_GAME
>     #define GENERATE_LAND_1
>     #define GENERATE_LAND_2
>     #define GENERATE_LAND_3
>     #define GENERATE_LAND_4
>     #define GENERATE_LAND_5
>     #define GENERATE_LAND_6
>   elseif 7_PLAYER_GAME
>     #define GENERATE_LAND_1
>     #define GENERATE_LAND_2
>     #define GENERATE_LAND_3
>     #define GENERATE_LAND_4
>     #define GENERATE_LAND_5
>     #define GENERATE_LAND_6
>     #define GENERATE_LAND_7
>   elseif 8_PLAYER_GAME
>     #define GENERATE_LAND_1
>     #define GENERATE_LAND_2
>     #define GENERATE_LAND_3
>     #define GENERATE_LAND_4
>     #define GENERATE_LAND_5
>     #define GENERATE_LAND_6
>     #define GENERATE_LAND_7
>     #define GENERATE_LAND_8
>   endif
>
>   if GENERATE_LAND_1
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
>   if GENERATE_LAND_2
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
>   if GENERATE_LAND_3
>     create_land
>     {
>       terrain_type BASE_TERRAIN
>       number_of_tiles 0
>       base_size 0
>       land_position rnd(15,85) rnd(15,85)
>       assign_to AT_TEAM -10 0 0
>     }
>   endif
> ```

**Vitruvius:** `#const` takes no `=`. Only spaces stand between the name and its number.

So it should stand:

```rms
#const CONFINED_INCREASE 1
```

I found nothing else wrong in what you sent. I take for granted that `BUSH_SNOW`, `BASE_TERRAIN` are defined in a part you did not send.

---

### 446

> **They ask:** The random part of my map is not random.
>
> ```rms
> <OBJECTS_GENERATION>
> /* near stone */
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   avoid_actor_area 2001
>   avoid_actor_area 2002
>   avoid_actor_area 2003
>   actor_area 2004
>   actor_area_radius 10
> }
>
> /* far stone */
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 50
>       min_distance_to_players 18
>       max_distance_to_players 24
>     percent_chance 50
>       min_distance_to_players 23
>       max_distance_to_players 27
>   end_random
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   ignore_terrain_restrictions
>   avoid_actor_area 2001
>   avoid_actor_area 2002
>   avoid_actor_area 2003
>   avoid_actor_area 2004
>   actor_area 2005
>   actor_area_radius 10
> }
>
> /* starting sheep */
> create_object DLC_WATERBUFFALO {
>   number_of_objects 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   find_closest
>   set_circular_placement
> }
>
> /* far sheep */
> create_object DLC_WATERBUFFALO {
>   number_of_objects 2
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start random
>     percent_chance 33
>       min_distance_to_players 14
>       max_distance_to_players 18
>     percent_chance 34
>       min_distance_to_players 18
>       max_distance_to_players 22
>     percent_chance 33
>       min_distance_to_players 22
>       max_distance_to_players 26
>   end_random
>   set_circular_placement
>   avoid_forest_zone 2
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Mended:

```rms
create_object DLC_WATERBUFFALO {
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  start_random
    percent_chance 33
      min_distance_to_players 14
      max_distance_to_players 18
    percent_chance 34
      min_distance_to_players 18
      max_distance_to_players 22
    percent_chance 33
      min_distance_to_players 22
      max_distance_to_players 26
  end_random
  set_circular_placement
  avoid_forest_zone 2
  min_distance_group_placement 2
}
```

The rest of the piece is sound. The game has the last word.

---

### 447

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   actor_area_to_place_in 1234
>   min_distance_to_players 14
>   set_circular_placement
>   find_closest
>   min_distance_group_placement 3
>   max_distance_to_other_zones 6
>   avoid_forest_zone 2
>   avoid_actor_area 10012
> }
>
> /* near stone */
> create_object STONE {
>   number_of_objects 2
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_actor_area 1014
>   max_distance_to_players 18
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 8
>   max_distance_to_other_zones 6
>   avoid_forest_zone 2
> }
>
> create_object DEER {
>   start_random
>     percent_chance 50  number_of_objects 4
>     percent_chance 50  number_of_objects 3
>   number_of_groups 1
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   start_random
>     percent_chance 25
>       avoid_actor_area 1014
>       max_distance_to_players 18
>     percent_chance 25
>       avoid_actor_area 1018
>       max_distance_to_players 22
>     percent_chance 25
>       avoid_actor_area 1022
>       max_distance_to_players 26
>     percent_chance 25
>       avoid_actor_area 1026
>       max_distance_to_players 30
>   end_random
>   min_distance_group_placement 2
>   avoid_actor_area 11 /* forage */
> }
>
> create_object WOLF {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   start random
>     percent_chance 50
>       avoid_actor_area 1030
>       max_distance_to_players 35
>     percent_chance 50
>       avoid_actor_area 1035
>       max_distance_to_players 40
>   end_random
>   temp_min_distance_group_placement 15
>   avoid_forest_zone 2
>   min_distance_group_placement 1
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object GOLD {
  number_of_objects 4
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  actor_area_to_place_in 1234
  min_distance_to_players 14
  set_circular_placement
  find_closest
  min_distance_group_placement 3
  max_distance_to_other_zones 6
  avoid_forest_zone 2
  avoid_actor_area 10012
}
```

**2.** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

```rms
create_object DEER {
  start_random
    percent_chance 50  number_of_objects 4
    percent_chance 50  number_of_objects 3
  end_random
  number_of_groups 1
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  start_random
    percent_chance 25
      avoid_actor_area 1014
      max_distance_to_players 18
    percent_chance 25
      avoid_actor_area 1018
      max_distance_to_players 22
    percent_chance 25
      avoid_actor_area 1022
      max_distance_to_players 26
    percent_chance 25
      avoid_actor_area 1026
      max_distance_to_players 30
  end_random
  min_distance_group_placement 2
  avoid_actor_area 11 /* forage */
}
```

**3.** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

```rms
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  start_random
    percent_chance 50
      avoid_actor_area 1030
      max_distance_to_players 35
    percent_chance 50
      avoid_actor_area 1035
      max_distance_to_players 40
  end_random
  temp_min_distance_group_placement 15
  avoid_forest_zone 2
  min_distance_group_placement 1
}
```

The rest is in order.

---

### 448

> **They ask:** Is my random number written correctly?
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
>   set_tight_grouping
>   temp_min_distance_group_placement 26
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   }
>
> create_object STONE {
>   terrain_to_place_on DESERT
>   number_of_objects rnd(4, 7)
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

**Vitruvius:** The game splits the script at every space, so `rnd(4, 7)` falls in two. Write it in one piece: `rnd(4,7)`.

Mended:

```rms
create_object STONE {
  terrain_to_place_on DESERT
  number_of_objects rnd(4,7)
  number_of_groups 999
  set_tight_grouping
  temp_min_distance_group_placement 26
  min_distance_group_placement 3
  avoid_forest_zone 2
  }
```

I have read it, not played it: generate it once and look.

---

### 449

> **They ask:** Only the wrong line and the right one, please.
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
>   ai_info_map_type MEGARANDOM 0 0
>
>   if ANTARCTIC_TUNDRA
>     effect_amount GAIA_UPGRADE_UNIT TREE_AUTUMN_SNOW BUSH_SNOW 0
>   endif
>
>   if CONFINED_SETUP
>     #const CONFINED_INCREASE 1.2
>   else
>     #const 1 CONFINED_INCREASE
>   endif
>
> <LAND_GENERATION>
>   base_terrain BASE_TERRAIN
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
>   create_player_lands
>   {
>     terrain_type MOAT_TERRAIN
>     number_of_tiles 1424
>     base_size 16
>     clumping_factor 15
>     other_zone_avoidance_distance 2
>
>     if MAPSIZE_MINI
>       circle_radius 31 0
>     elseif MAPSIZE_TINY
>       circle_radius 32 0
>     elseif MAPSIZE_SMALL
>       circle_radius 32 0
>     elseif MAPSIZE_MEDIUM
>       circle_radius 33 1
>     elseif MAPSIZE_NORMAL
>       circle_radius 34 1
>     elseif MAPSIZE_LARGE
>       circle_radius 35 2
>     elseif MAPSIZE_HUGE
>       circle_radius 36 2
>     elseif MAPSIZE_GIANT
>       circle_radius 37 3
>     elseif MAPSIZE_MASSIVE
>       circle_radius 37 3
>     elseif MAPSIZE_ENORMOUS
>       circle_radius 37 3
>     elseif MAPSIZE_COLOSSAL
>       circle_radius 37 3
>     elseif MAPSIZE_INCREDIBLE
>       circle_radius 37 3
>     elseif MAPSIZE_MONSTROUS
>       circle_radius 37 3
>     elseif MAPSIZE_LUDICROUS
>       circle_radius 37 3
>     endif
>   }
>
> <ELEVATION_GENERATION>
>   create_elevation 3
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     number_of_tiles (1024 * MAPSCALE_AREA)
>     number_of_clumps (24 * MAPSCALE_AREA)
>   }
>
> <CLIFF_GENERATION>
>   #define CLIFF_ENABLE
>
>   #include_drs includes/cliffs.inc
>   cliff_type CLIFF_TYPE
> ```

**Vitruvius:** Wrong:

```rms
#const 1 CONFINED_INCREASE
```

Right:

```rms
#const CONFINED_INCREASE 1
```

Name and number have changed places. First comes the name: `#const CONFINED_INCREASE 1`.

---

### 450

> **They ask:** What is wrong in this part of my map?
>
> ```rms
> <OBJECTS_GENERATION>
> #define GNR_RESSUPERCLOSE
>
> #define GNR_6KER
> #define GNR_HOMESTRAGGLE
>
> #define GNR_NORMALBIRDS
>
> #include_drs GeneratingObjects.inc
>
> if BATTLE_ROYALE
> elseif DEATH_MATCH
> elseif INFINITE_RESOURCES
> else
>   create_object PREDATOR_A
>   {
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 35
>   temp_min_distance_group_placement 20
>   }
> endif
>
> create_object OUTPOST
> {
> number_of_objects 100
> set_scaling_to_map_size
> min_distance_group_placement 3
> set_gaia_object_only
> set_building_capturable
> terrain_to_place_on DLC_DESERTGRAVEL
> actor_area 9999
> actor_area_radius 5
> }
>
> create_object T_WORKSHOP
> {
> number_of_objects 1
> set_gaia_object_only
> set_building_capturable
> place_on_specific_land_id 1
> find_closest
> actor_area 700
> actor_area_radius 10
> }
>
> create_object RANDOM_BURNED_BUILDING
> {
> number_of_objects 1
> number_of_groups 5
> set_scaling_to_map_size
> temp_min_distance_group_placement 30
> min_distance_to_players 25
> terrain_to_place_on DLC_ROADGRAVEL
> avoid_actor_area 5
> avoid_actor_area 9999
> avoid_actor_area 700
> avoid_forest_zone 3
> actor_area 5000
> actor_area_radius 10
> min_distance_to_map_edge 10
> second_object FLAME1
> }
>
> create_object RANDOM_BURNED_BUILDING
> {
> number_of_objects 1
> set_scaling_to_map_size
> number_of_groups 5
> temp_min_distance_group_placement 20
> min_distance_group_placement 3
> actor_area_to_place_in 5000
> avoid_actor_area 700
> avoid_actor_area 5
> avoid_forest_zone 3
> second_object FLAME1
> }
>
> create_object RANDOM_BURNED_BUILDING
> {
> number_of_objects rnd(1, 3)
> set_scaling_to_map_size
> number_of_groups 5
> temp_min_distance_group_placement 20
> min_distance_group_placement 3
> actor_area_to_place_in 5000
> avoid_actor_area 700
> avoid_actor_area 5
> avoid_forest_zone 3
> second_object FLAME1
> }
>
> create_object RANDOM_BURNED_BUILDING
> {
> number_of_objects 1
> set_scaling_to_map_size
> number_of_groups 5
> temp_min_distance_group_placement 20
> min_distance_group_placement 3
> actor_area_to_place_in 5000
> avoid_actor_area 700
> avoid_actor_area 5
> avoid_forest_zone 3
> second_object FLAME1
> }
>
> create_object RANDOM_BURNED_BUILDING
> {
> number_of_objects 1
> set_scaling_to_map_size
> number_of_groups 5
> temp_min_distance_group_placement 20
> min_distance_group_placement 3
> actor_area_to_place_in 5000
> avoid_actor_area 700
> avoid_actor_area 5
> avoid_forest_zone 3
> second_object FLAME1
> }
>
> create_object MARKET_STALL
> {
> number_of_objects 50
> set_scaling_to_map_size
> temp_min_distance_group_placement 5
> set_gaia_object_only
> set_gaia_unconvertible
> actor_area_to_place_in 5000
> actor_area 5002
> actor_area_radius 1
> avoid_actor_area 5
> terrain_to_place_on DLC_ROADGRAVEL
> }
>
> create_object GOODS
> {
> number_of_objects 50
> set_scaling_to_map_size
> temp_min_distance_group_placement 5
> set_gaia_object_only
> set_gaia_unconvertible
> actor_area_to_place_in 5002
> avoid_actor_area 5
> terrain_to_place_on DLC_ROADGRAVEL
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

The piece mended:

```rms
create_object RANDOM_BURNED_BUILDING
{
number_of_objects rnd(1,3)
set_scaling_to_map_size
number_of_groups 5
temp_min_distance_group_placement 20
min_distance_group_placement 3
actor_area_to_place_in 5000
avoid_actor_area 700
avoid_actor_area 5
avoid_forest_zone 3
second_object FLAME1
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `T_WORKSHOP`, `RANDOM_BURNED_BUILDING`, `FLAME1`, `MARKET_STALL`, `GOODS` are defined in a part you did not send.

---

### 451

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <LAND_GENERATION>
> /* lakes */
> create_land {
> terrain_type LAKE_TERRAIN
> land_percent rnd(1,2)
> base_size 0
> clumping_factor 30
> other_zone_avoidance_distance 8
> min_placement_distance 15
> start_random
>   percent_chance 25 top_border 50 left_border 50
>   percent_chance 25 bottom_border 50 left_border 50
>   percent_chance 25 bottom_border 50 right_border 50
>   percent_chance 25 top_border 50 right_border 50
> end_random
> }
> create_land {
> terrain_type LAKE_TERRAIN
> land_percent rnd(1,2)
> base_size 0
> clumping_factor 30
> other_zone_avoidance_distance 8
> min_placement_distance 15
> start_random
>   percent_chance 25 top_border 50 left_border 50
>   percent_chance 25 bottom_border 50 left_border 50
>   percent_chance 25 bottom_border 50 right_border 50
>   percent_chance 25 top_border 50 right_border 50
> }
> create_land {
> terrain_type LAKE_TERRAIN
> land_percent rnd(1,2)
> base_size 0
> clumping_factor 30
> other_zone_avoidance_distance 8
> min_placement_distance 15
> start random
>   percent_chance 25 top_border 50 left_border 50
>   percent_chance 25 bottom_border 50 left_border 50
>   percent_chance 25 bottom_border 50 right_border 50
>   percent_chance 25 top_border 50 right_border 50
> end_random
> }
> create_land {
>   number_of_objects 3
> terrain_type LAKE_TERRAIN
> land_percent rnd(1,2)
> base_size 0
> clumping_factor 30
> other_zone_avoidance_distance 8
> min_placement_distance 15
> start_random
>   percent_chance 25 top_border 50 left_border 50
>   percent_chance 25 bottom_border 50 left_border 50
>   percent_chance 25 bottom_border 50 right_border 50
>   percent_chance 25 top_border 50 right_border 50
> end_random
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

```rms
create_land {
terrain_type LAKE_TERRAIN
land_percent rnd(1,2)
base_size 0
clumping_factor 30
other_zone_avoidance_distance 8
min_placement_distance 15
start_random
  percent_chance 25 top_border 50 left_border 50
  percent_chance 25 bottom_border 50 left_border 50
  percent_chance 25 bottom_border 50 right_border 50
  percent_chance 25 top_border 50 right_border 50
end_random
}
```

**2.** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

```rms
create_land {
terrain_type LAKE_TERRAIN
land_percent rnd(1,2)
base_size 0
clumping_factor 30
other_zone_avoidance_distance 8
min_placement_distance 15
start_random
  percent_chance 25 top_border 50 left_border 50
  percent_chance 25 bottom_border 50 left_border 50
  percent_chance 25 bottom_border 50 right_border 50
  percent_chance 25 top_border 50 right_border 50
end_random
}
```

**3.** In `create_land` stands `number_of_objects 3`, a word for `create_object`. `create_land` does not know it.

```rms
create_land {
terrain_type LAKE_TERRAIN
land_percent rnd(1,2)
base_size 0
clumping_factor 30
other_zone_avoidance_distance 8
min_placement_distance 15
start_random
  percent_chance 25 top_border 50 left_border 50
  percent_chance 25 bottom_border 50 left_border 50
  percent_chance 25 bottom_border 50 right_border 50
  percent_chance 25 top_border 50 right_border 50
end_random
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `LAKE_TERRAIN` is defined in a part you did not send.

---

### 452

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain SNOW { base_terrain DESERT_MOUNTAIN_TERRAIN land_percent 100 number_of_clumps 512 height_limits 7 10 }
>   create_terrain SNOW { base_terrain DESERT_MOUNTAIN_TERRAIN land_percent 100 number_of_clumps 512 height_limits 7 10 }
>   create_terrain SNOW { base_terrain DESERT_MOUNTAIN_TERRAIN land_percent 100 number_of_clumps 512 height_limits 7 10 }
>
>   create_terrain SNOW_STRONG { base_terrain DESERT_MOUNTAIN_TERRAIN land_percent 100 number_of_clumps 512 height_limits 6 8 terrain_mask 1 }
>   create_terrain SNOW_STRONG { base_terrain DESERT_MOUNTAIN_TERRAIN land_percent 100 number_of_clumps 512 height_limits 6 8 terrain_mask 1 }
>   create_terrain SNOW_STRONG { base_terrain DESERT_MOUNTAIN_TERRAIN land_percent 1000 number_of_clumps 512 height_limits 6 8 terrain_mask 1 }
>   create_terrain SNOW_STRONG { base_terrain DESERT_MOUNTAIN_TERRAIN land_percent 100 number_of_clumps 512 height_limits 6 8 terrain_mask 1 }
>   create_terrain SNOW_STRONG { base_terrain DESERT_MOUNTAIN_TERRAIN land_percent 100 number_of_clumps 512 height_limits 6 8 terrain_mask 1 }
>   create_terrain SNOW_STRONG { base_terrain DESERT_MOUNTAIN_TERRAIN land_percent 100 number_of_clumps 512 height_limits 6 8 terrain_mask 1 }
>   create_terrain SNOW_STRONG { base_terrain DESERT_MOUNTAIN_TERRAIN land_percent 100 number_of_clumps 512 height_limits 6 8 terrain_mask 1 }
>   create_terrain SNOW_STRONG { base_terrain DESERT_MOUNTAIN_TERRAIN land_percent 100 number_of_clumps 512 height_limits 6 8 terrain_mask 1 }
>   create_terrain SNOW_STRONG { base_terrain DESERT_MOUNTAIN_TERRAIN land_percent 100 number_of_clumps 512 height_limits 6 8 terrain_mask 1 }
>   create_terrain SNOW_STRONG { base_terrain DESERT_MOUNTAIN_TERRAIN land_percent 100 number_of_clumps 512 height_limits 6 8 terrain_mask 1 }
>   create_terrain SNOW_STRONG { base_terrain DESERT_MOUNTAIN_TERRAIN land_percent 100 number_of_clumps 512 height_limits 6 8 terrain_mask 1 }
>   create_terrain SNOW_STRONG { base_terrain DESERT_MOUNTAIN_TERRAIN land_percent 100 number_of_clumps 512 height_limits 6 8 terrain_mask 1 }
>   create_terrain SNOW_STRONG { base_terrain DESERT_MOUNTAIN_TERRAIN land_percent 100 number_of_clumps 512 height_limits 6 8 terrain_mask 1 }
>   create_terrain SNOW_STRONG { base_terrain DESERT_MOUNTAIN_TERRAIN land_percent 100 number_of_clumps 512 height_limits 6 8 terrain_mask 1 }
> ```

**Vitruvius:** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

So it should stand:

```rms
create_terrain SNOW_STRONG { base_terrain DESERT_MOUNTAIN_TERRAIN land_percent 100 number_of_clumps 512 height_limits 6 8 terrain_mask 1 }
```

The rest of the piece is sound. The game has the last word. I take for granted that `DESERT_MOUNTAIN_TERRAIN` is defined in a part you did not send.

---

### 453

> **They ask:** Does this hold together?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_DIRT4
> {
>   base_terrain                   LEAVES
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_DIRT4
> {
>   base_terrain                   LEAVES
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_WATER5
> {
>   base_terrain                   WATER
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_WATER5
> {
>   base_terrain                   WATER
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   number_of_clumps               100
> }
>
> create_terrain DLC_WATER5
> {
>   base_terrain                   WATER
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DLC_WATER5
> {
>   base_terrain                   WATER
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain PALM_DESERT
> {
>   base_terrain                   DIRT3
>   spacing_to_other_terrain_types 3
>   land_percent                   4
>   number_of_clumps               12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** This piece is sound: every one of the 7 blocks is closed, and every command is spelled rightly and stands where it belongs. So I change nothing. I will not invent a fault to please you.

---

### 454

> **They ask:** My VILLAGER never appears, and the block looks right to me.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DIRT
> {
>   base_terrain DESERT
>   number_of_clumps 16
>   spacing_to_other_terrain_types 1
>   land_percent 5
>   set_scale_by_size
> }
> create_terrain BEACH {
>   base_terrain DESERT
>   number_of_clumps 15
>   spacing_to_other_terrain_types 1
>   land_percent 3
>   set_scale_by_size
>   terrain_mask 1
> }
> create_terrain DLC_QUICKSAND {
>   base_terrain DESERT
>   number_of_clumps 15
>   spacing_to_other_terrain_types 1
>   land_percent 3
>   set_scale_by_size
>   terrain_mask 1
> }
> create_terrain DLC_CRACKED {
>   base_terrain DESERT
>   number_of_clumps 15
>   spacing_to_other_terrain_types 1
>   land_percent 3
>   set_scale_by_size
>   terrain_mask 1
> }
>
> create_terrain MED_WATER {
>   base_terrain WATER
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 1
> }
> create_terrain DEEP_WATER {
>   base_terrain MED_WATER
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 1
> }
>
> /* =================================================================================================== */
> <CONNECTION_GENERATION>
>
> create_connect_all_players_land {
>   replace_terrain JUNGLE LEAVES
>
>   terrain_cost JUNGLE 4294967296
>   terrain_cost GRASS2 0
>
>   terrain_size JUNGLE 3 0
> }
>
> /* =================================================================================================== */
> <OBJECTS_GENERATION>
>
> #const REED_TREE 1350
> create_object REED_TREE {
>   number_of_objects 9320
>   set_scaling_to_map_size
>   terrain_to_place_on BEACH
>   place_on_forest_zone
>   set_gaia_object_only
> }
>
> /* player starting objects */
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
>   if REGICIDE  second_object KEEP endif
> }
>
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 5
>   set_circular_placement
>   min_distance_group_placement 1
> }
> ```

**Vitruvius:** `VILLAGER` must lie at least 7 tiles from the players and at most 5. No tile does both, so none is placed. The two numbers have changed places.

The piece mended:

```rms
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 1
}
```

The rest is in order.

---

### 455

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object 野人 { number_of_objects 2 number_of_groups 1 set_gaia_object_only set_loose_grouping set_scaling_to_map_size set_gaia_unconvertible }
> create_object 野人 { number_of_objects 1 set_gaia_object_only set_loose_grouping set_scaling_to_map_size set_gaia_unconvertible }
>
> /* 全新唧唧生成器 */
> if 吃鸡
> create_object_group 唧唧 { add_object CHICKEN_A 33 add_object CHICKEN_B 33 add_object CHICKEN_C 33 }
> create_object 唧唧 { number_of_objects rnd(5,7) number_of_groups 1 set_gaia_object_only set_loose_grouping set_scaling_to_map_size min_distance_to_players 15 }
> endif
>
> if 吃兔
> create_object_group 兔崽子 { add_object HARE_A 50 add_object HARE_B 50 }
> create_object 兔崽子 { number_of_objects rnd(4,6) number_of_groups 1 set_gaia_object_only set_loose_grouping set_scaling_to_map_size min_distance_to_players 15 }
> endif
>
> if 吃草泥马
> create_object_group 草泥马 { add_object LLAMA_B 50 add_object DLC_LLAMA 50 }
> create_object 草泥马 { number_of_objects rnd(3,4) number_of_groups 1 set_gaia_object_only set_loose grouping set_scaling_to_map_size min_distance_to_players 15 }
> endif
>
> if 吃牛牛
> create_object_group 牛子 { add_object DLC_COW 25 add_object DLC_COW_B 25 add_object DLC_COW_C 25 add_object DLC_COW_D 25 }
> create_object 牛子 { number_of_objects rnd(4,6) number_of_groups 1 set_gaia_object_only set_loose_grouping set_scaling_to_map_size min_distance_to_players 15 }
> endif
>
> if 群居野马
> create_object_group 亲马 { add_object WILD_HORSE 50 add_object WILD_HORSE_B 20 add_object WILD_HORSE_C 10 add_object WILD_HORSE_D 10 add_object WILD_HORSE_E 10 }
> create_object 亲马 { number_of_objects rnd(3,5) number_of_groups 2 set_gaia_object_only set_loose_grouping set_scaling_to_map_size min_distance_to_players 15 }
> endif
> ```

**Vitruvius:** Wrong:

```rms
create_object 草泥马 { number_of_objects rnd(3,4) number_of_groups 1 set_gaia_object_only set_loose grouping set_scaling_to_map_size min_distance_to_players 15 }
```

Right:

```rms
create_object 草泥马 { number_of_objects rnd(3,4) number_of_groups 1 set_gaia_object_only set_loose_grouping set_scaling_to_map_size min_distance_to_players 15 }
```

`set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

---

### 456

> **They ask:** More than one thing is wrong here. Mend them.
>
> > *[Map of 4,648 characters, whole in the lesson itself.]*

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The block of `create_object PINETREE` is closed one line too early, and `min_distance_group_placement  2` is left outside. A setting counts only between the braces.

```rms
create_object PINETREE
{
  number_of_objects             3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       8
  max_distance_to_players       10
  min_distance_group_placement  2
}
```

**2.** For things that belong to nobody, such as GOLD, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

```rms
create_object GOLD
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    25
  max_distance_to_players    35
  min_distance_group_placement  7
}
```

**3.** `STONE` must lie at least 15 tiles from the players and at most 11. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object STONE
{
  number_of_objects          5
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    11
  max_distance_to_players    15
  min_distance_group_placement  7
}
```

**4.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object GOLD
{
  number_of_groups           3
  number_of_objects          3
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  9
}
```

The rest is in order.

---

### 457

> **They ask:** There is no PALMTREE on my map at all.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object WOLF {
>   number_of_groups 2
>   number_of_objects 2
>   set_loose_grouping
>   set_gaia_object_only
>   max_distance_to_players 35
>   set_circular_placement
>   avoid_actor_area 1030
>   min_distance_group_placement 1
>   avoid_forest_zone 1
>   temp_min_distance_group_placement 19
>   terrain_to_place_on DIRT3
>   place_on_specific_land_id 3478
> }
>
> create_object RELIC {
>   number_of_objects 2
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 30
>   terrain_to_place_on ICE
> }
> create_object RELIC {
>   number_of_objects 1
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 20
>   terrain_to_place_on SHALLOW
> }
> create_object RELIC {
>   number_of_objects 2
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 20
>   terrain_to_place_on DLC_NEWSHALLOW
> }
>
> /* fish */
> create_object SHORE_FISH {
>   number_of_objects 9320
>   set_gaia_object_only
>   temp_min_distance_group_placement 4
>   place_on_forest_zone
> }
>
> create_object SALMON {
>   number_of_objects 2
>   set_gaia_object_only
>   temp_min_distance_group_placement 20
>   terrain_to_place_on DLC_NEWSHALLOW
> }
> create_object SALMON {
>   number_of_objects 2
>   set_gaia_object_only
>   temp_min_distance_group_placement 20
>   terrain_to_place_on DLC_NEWSHALLOW
> }
>
> create_object FISH {
>   number_of_objects 9320
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>   temp_min_distance_group_placement 5
> }
>
> /* stragglers */
> create_object SNOW_PINE_TREE {
>   number_of_objects 5
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 6
>   set_circular_placement
>   min_distance_group_placement 1
>   layer_to_place_on SNOW_STRONG
> }
> create_object SNOW_PINE_TREE {
>   number_of_objects 12
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 9
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
>   layer_to_place_on SNOW_LIGHT
> }
>
> create_object PINETREE {
>   number_of_objects 5
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 6
>   set_circular_placement
>   min_distance_group_placement 1
>   terrain_to_place_on DIRT3
> }
> create_object PINETREE {
>   number_of_objects 15
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 9
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 10
>   avoid_forest_zone 1
>   terrain_to_place_on DIRT3
> }
>
> create_object PALMTREE {
>   number_of_objects 5
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 4
>   set_circular_placement
>   min_distance_group_placement 1
>   terrain_to_place_on GRASS2
> }
>
> create_object HAWK {
>   set_scaling_to_map_size
> }
> create_object DLC_VULTURE {
>   set_scaling_to_map_size
> }
> create_object DLC_STORK {
>   set_scaling_to_map_size
> }
> create_object FALCON {
>   set_scaling_to_map_size
> }
> ```

**Vitruvius:** In `create_object PALMTREE` the least distance, 6, is greater than the greatest, 4. The game finds no such place and lays nothing, without a word.

The piece mended:

```rms
create_object PALMTREE {
  number_of_objects 5
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  set_circular_placement
  min_distance_group_placement 1
  terrain_to_place_on GRASS2
}
```

The rest is in order. I take for granted that `FALCON` is defined in a part you did not send.

---

### 458

> **They ask:** Read this and tell me what the game will stumble over.
>
> ```rms
> <OBJECTS_GENERATION>
> /* Predators */
> create_object PREDATOR_A
> {
>   number_of_objects           32      /* Number of PREDATOR_A per group */
>   set_scaling_to_map_size              /* Scales object amount to map size */
>   min_distance_to_players       24      /* Minimum distance PREDATOR_A to be spawned in relation to players */
>   temp_min_distance_group_placement   16      /* Avoid placement of this create_object type within 32 tiles */
> create_object PREDATOR_B
> {
>   number_of_objects           24      /* Number of PREDATOR_B per group */
>   set_scaling_to_map_size              /* Scales object amount to map size */
>   min_distance_to_players       24      /* Minimum distance PREDATOR_B to be spawned in relation to players */
>   temp_min_distance_group_placement   16      /* Avoid placement of this create_object type within 32 tiles */
> }
> ```

**Vitruvius:** `create_object PREDATOR_A` has no closing `}`. That one sign keeps the commands apart.

Here it is as it should be:

```rms
create_object PREDATOR_A
{
  number_of_objects           32      /* Number of PREDATOR_A per group */
  set_scaling_to_map_size              /* Scales object amount to map size */
  min_distance_to_players       24      /* Minimum distance PREDATOR_A to be spawned in relation to players */
  temp_min_distance_group_placement   16      /* Avoid placement of this create_object type within 32 tiles */
}
```

I found nothing else wrong in what you sent.

---

### 459

> **They ask:** More than one thing is wrong here. Mend them.
>
> > *[Map of 3,305 characters, whole in the lesson itself.]*

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** Commands are written in small letters only. `Set_scaling_to_map_size` is not the same word as `set_scaling_to_map_size`, so the game does not know it.

```rms
create_object FORAGE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 78
  max_distance_to_players 78
  resource_delta -25
}
```

**2.** `clumping_factor 20` has no meaning inside `create_object`. It belongs in `create_land` or `create_terrain`. Here the game passes over it, so I took it out.

```rms
create_object FORAGE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 82
  max_distance_to_players 82
  resource_delta -25
}
```

**3.** `set_gaia_object_only` is missing. No player can own FORAGE, so `set_place_for_every_player` needs it beside it, or nothing is placed.

```rms
create_object FORAGE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 86
  max_distance_to_players 86
  resource_delta -25
}
```

The rest of the piece is sound. The game has the last word. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 460

> **They ask:** Something in here is broken.
>
> ```rms
> <PLAYER_SETUP>
> effect_amount SET_ATTRIBUTE PHOTONMAN ATTR_SEARCH_RADIUS 6
> effect_amount SET_ATTRIBUTE PHOTONMAN ATTR_SHOWN_MELEE_ARMOR 0
> effect_amount SET_ATTRIBUTE PHOTONMAN ATTR_ARMOR 1024
> effect_amount SET_ATTRIBUTE PHOTONMAN ATTR_TRAITS 16
>
> effect_amount SET_ATTRIBUTE ROCK ATTR_TERRAIN_ID 7
> effect_amount SET_ATTRIBUTE ROCK_PILE ATTR_TERRAIN_ID 7
>
> effect_amount GAIA_SET_ATTRIBUTE DOCK ATTR_NAME_ID 5319  /* port */
> effect_amount GAIA_SET_ATTRIBUTE DOCK ATTR_SHOWN_MELEE_ARMOR 1000
> effect_amount GAIA_SET_ATTRIBUTE DOCK ATTR_SHOWN_PIERCE_ARMOR 1000
>
> effect_amount GAIA_SET_ATTRIBUTE DOCK_F ATTR_NAME_ID 5319  /* port */
> effect_amount GAIA_SET_ATTRIBUTE DOCK_F ATTR_SHOWN_MELEE_ARMOR 1000
> effect_amount GAIA_SET_ATTRIBUTE DOCK_F ATTR_SHOWN_PIERCE_ARMOR 1000
>
> effect_amount GAIA_SET_ATTRIBUTE DOCK_C ATTR_NAME_ID 5319  /* port */
> effect_amount GAIA_SET_ATTRIBUTE DOCK_C ATTR_SHOWN_MELEE_ARMOR 1000
> effect_amount GAIA_SET_ATTRIBUTE DOCK_C ATTR_SHOWN_PIERCE_ARMOR 1000
>
> effect_amount GAIA_SET_ATTRIBUTE DOCK_I ATTR_NAME_ID 5319  /* port */
> effect_amount GAIA_SET_ATTRIBUTE DOCK_I ATTR_SHOWN_MELEE_ARMOR 1000
> effect_amount GAIA_SET_ATTRIBUTE DOCK_I ATTR_SHOWN_PIERCE_ARMOR 1000
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain WATER
> base_layer DLC_BLACK
>
> create_player_lands {
>   terrain_type GRAVEL_DEFAULT
>   land_percent 62
>   base_size 12
>   clumping_factor 30
>   zone 1
>   left_border 8
>   right_border 8
>   top_border 8
>   bottom_border 8
> }
>
> /* =================================================================================================== */
> <ELEVATION_GENERATION>
>
> create_elevation 4 {
>   base_terrain GRAVEL_DEFAULT
>   if TINY_MAP number_of_tiles 2000
>   elseif SMALL_MAP number_of_tiles 3000
>   elseif MEDIUM_MAP number_of_tiles 4000
>   elseif LARGE_MAP number_of_tiles 5712
>   elseif HUGE_MAP number_of_tiles 6854
>   elseif GIGANTIC_MAP number_of_tiles 8282
>   elseif LUDIKRIS_MAP number_of_tiles 32844
>   endif
>   number_of_clumps 24
>   set_scale_by_groups
>   enable_balanced_elevation
> }
>
> /* =================================================================================================== */
>
> /*
> color_correction CC_NIGHT
> */
>
> /* outside */
> create_terrain EVIL_FOG { base_terrain WATER base_layer DLC_BLACK land_percent 100 number_of_clumps 1 terrain_mask 1 spacing_to_other_terrain_types 1 }
> ```

**Vitruvius:** `create_terrain EVIL_FOG` has no business in the section before it. Its own heading, `<TERRAIN_GENERATION>`, has been lost.

Mended:

```rms
<TERRAIN_GENERATION>

/*
color_correction CC_NIGHT
*/

/* outside */
create_terrain EVIL_FOG { base_terrain WATER base_layer DLC_BLACK land_percent 100 number_of_clumps 1 terrain_mask 1 spacing_to_other_terrain_types 1 }
```

The rest of the piece is sound. The game has the last word. I take for granted that `PHOTONMAN`, `ROCK_PILE`, `EVIL_FOG` are defined in a part you did not send.

---

### 461

> **They ask:** The GOLD near each town is missing.
>
> ```rms
> <OBJECTS_GENERATION>
> /* MEDIUM GOLD */
> create_object GOLD
> {
>   number_of_objects          4
>   group_placement_radius     3
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players    18
>   max_distance_to_players    26
>   min_distance_group_placement  5
>   max_distance_to_other_zones  7
> }
>
> /* FAR GOLD */
> create_object GOLD
> {
>   number_of_objects          4
>   number_of_groups           1
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       25
>   max_distance_to_players       35
>   min_distance_group_placement  5
>   max_distance_to_other_zones  7
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. No player can own GOLD, so `set_place_for_every_player` needs it beside it, or nothing is placed.

Put this in its place:

```rms
create_object GOLD
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    18
  max_distance_to_players    26
  min_distance_group_placement  5
  max_distance_to_other_zones  7
}
```

The rest of the piece is sound. The game has the last word.

---

### 462

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <OBJECTS_GENERATION>
> #const LURABLE_A 1139
> #const LURABLE_B 1139
>
> #define GNR_GIVELURES
> #define GNR_GROUPEDLURES_TWO
>
> #const LAYER_D 12
>
> #define GNR_LURETERRAIN_LAYERD
> #define GNR_LUREDIST_OPENDIST
>
> #const BIRDS_A 96
> #define GNR_ABIRDS_ONLY
>
> #const MELKARYBA 1141
> #define GNR_SMALLFISHONLY
>
> #define GNR_FARLURABLES_20PLACED
> #define GNR_FARLURE_LAYERC
> #const LAYER_C = 60
> #define GNR_FARLUREOVER_90PLACED
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTGOLD4M
> #define GNR_STARTG_PLACELAYERD
> #define GNR_STARTG_OPENDISTANCE
>
> #define GNR_GIVERELICS
> #define GNR_RELICMODERN_MEDIUM
>
> #const STRAGGLER 1146
> #define GNR_HOMESTRAGGLE
>
> #include_drs GeneratingObjects.inc
>
> // DISTANT GOLD
>
> create_object GOLD
> {
>   number_of_groups 180
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 34
>   min_distance_to_players 28
>   max_distance_to_other_zones 1
> terrain_to_place_on DLC_JUNGLEGRASS
> }
>
> create_object GOLD
> {
>   number_of_groups 180
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight grouping
>   set_gaia_object_only
>   temp_min_distance_group_placement 29
>   max_distance_to_other_zones 1
>   min_distance_to_players 28
> terrain_to_place_on DLC_JUNGLELEAVES
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `#const` takes no `=`. Only spaces stand between the name and its number.

```rms
#const LAYER_C 60
```

**2.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* DISTANT GOLD */
```

**3.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object GOLD
{
  number_of_groups 180
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 34
  min_distance_to_players 28
  max_distance_to_other_zones 1
terrain_to_place_on DLC_JUNGLEGRASS
}
```

**4.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object GOLD
{
  number_of_groups 180
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 29
  max_distance_to_other_zones 1
  min_distance_to_players 28
terrain_to_place_on DLC_JUNGLELEAVES
}
```

I found nothing else wrong in what you sent.

---

### 463

> **They ask:** Please find the mistake.
>
> ```rms
> <LAND_GENERATION>
> create_land {
>   terrain_type GRASS
>   land_percent 30
>   base_size 4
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
>   land_percent 30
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
>   other_zone_avoidance_distance 0
> }
> ```

**Vitruvius:** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

So it should stand:

```rms
/* the connection */
```

I found nothing else wrong in what you sent.

---

### 464

> **They ask:** I think there is a mistake in this part. Where?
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
> }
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

**Vitruvius:** I find no fault in it: every one of the 5 blocks is closed, and every command is spelled rightly and stands where it belongs. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 465

> **They ask:** I want 9319 to 9322 of these by lot, and it does not work.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_objects rnd(9319, 9322)
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 72
>   max_distance_to_players 72
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 73
>   max_distance_to_players 73
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 74
>   max_distance_to_players 74
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 75
>   max_distance_to_players 75
>   resource_delta -700
> }
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 76
>   max_distance_to_players 76
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 77
>   max_distance_to_players 77
>   resource_delta 50
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(9319, 9322)` falls in two. Write it in one piece: `rnd(9319,9322)`.

The piece mended:

```rms
create_object STONE
{
  number_of_objects rnd(9319,9322)
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 72
  max_distance_to_players 72
  resource_delta -250
}
```

The rest is in order. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 466

> **They ask:** My conditions no longer match each other.
>
> > *[Map of 3,293 characters, whole in the lesson itself.]*

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Here it is as it should be:

```rms
create_elevation        1
{
  base_terrain      CRATER_LAYER_C

  if TINY_MAP
  number_of_clumps 30
  number_of_tiles 500
  elseif SMALL_MAP
  number_of_clumps 42
  number_of_tiles 720
  elseif MEDIUM_MAP
  number_of_clumps 60
  number_of_tiles 1000
  elseif LARGE_MAP
  number_of_clumps 84
  number_of_tiles 1385
  elseif HUGE_MAP
  number_of_clumps 100
  number_of_tiles 1680
  elseif GIGANTIC_MAP
  number_of_clumps 120
  number_of_tiles 2000
  else
  number_of_clumps 480
  number_of_tiles 8000
  endif

  spacing 1
  enable_balanced_elevation
}
```

Nothing else here troubles me. Try it in the game. I take for granted that `CRATER_LAYER_C` is defined in a part you did not send.

---

### 467

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain WATER_DEEP
>   {
>     base_terrain WATER_MEDIUM
>     land_percent 100
>   number_of_tiles 900
>     number_of_clumps 512
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain WATER_MEDIUM
>     land_percent 2
>     number_of_clumps
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain WATER_MEDIUM
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 2
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_DEEP
>     land_percent 100
>     number_of_clumps 512
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain WATER_DEEP
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
>     terrain_mask 1
>   }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain WATER_DEEP` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain WATER_DEEP
{
  base_terrain WATER_MEDIUM
  land_percent 100
  number_of_clumps 512
  spacing_to_other_terrain_types 4
}
```

**2.** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 16 is my choice and not my knowledge.

```rms
create_terrain WATER_SHALLOW
{
  base_terrain WATER_MEDIUM
  land_percent 2
  number_of_clumps 16
  set_scale_by_groups
  terrain_mask 1
}
```

The rest of the piece is sound. The game has the last word.

---

### 468

> **They ask:** I tidied up my conditions, and now half the map is missing.
>
> ```rms
> <OBJECTS_GENERATION>
> if DESERT_MAP
> create_object DORADO
> {
>   number_of_objects                   16
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> create_object SNAPPER
> {
>   number_of_objects                   12
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> elseif ALPINE_MAP
> create_object SALMON
> {
>   number_of_objects                   18
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> create_object SNAPPER
> {
>   number_of_objects                   10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> else
> create_object DORADO
> {
>   number_of_objects                   10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> create_object TUNA
> {
>   number_of_objects                   9
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> create_object SNAPPER
> {
>   number_of_objects                   9
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects                   30
>   set_scaling_to_map_size
>   min_distance_group_placement  3
>   set_gaia_object_only
> }
> ```

**Vitruvius:** The `endif` that belongs to `if DESERT_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

Put this in its place:

```rms
if DESERT_MAP
create_object DORADO
{
  number_of_objects                   16
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
}
create_object SNAPPER
{
  number_of_objects                   12
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
}
elseif ALPINE_MAP
create_object SALMON
{
  number_of_objects                   18
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
}
create_object SNAPPER
{
  number_of_objects                   10
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
}
else
create_object DORADO
{
  number_of_objects                   10
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
}
create_object TUNA
{
  number_of_objects                   9
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
}
create_object SNAPPER
{
  number_of_objects                   9
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
}
endif
```

Nothing else here troubles me. Try it in the game.

---

[Next page](wounds_v1_17.md)
