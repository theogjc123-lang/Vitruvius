# For the next class: a finished map grows, piece by piece, page 6 of 34

### 101

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little gold or stone at home. Help them, all alike. I think of this: gold: 5 for every player, at least 12 tiles from the players; gold: 2 groups of 3 for every player, at least 17 tiles from the players; stone: 2 groups of 4 for every player, at least 13 tiles from the players.
>
> The script has 17,541 characters in 637 lines. What stands where:
> 1-13 before the first section: 0 blocks, 0 `if`
> 14-20 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 21-75 <LAND_GENERATION>: 6 blocks, 0 `if`
> 76-86 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 87-270 <TERRAIN_GENERATION>: 54 blocks, 0 `if`
> 271-637 <OBJECTS_GENERATION>: 21 blocks, 3 `if`
>   273-276 create_object TOWN_CENTER for every player
>   278-284 create_object VILLAGER for every player
>   286-292 create_object SCOUT for every player
>   294-316 if REGICIDE: KING, VILLAGER, CASTLE
>   318-320 if EMPIRE_WARS
>   323-337 create_object DLC_ORANGEBUSH for every player
>   340 if DEATH_MATCH
>   341 elseif DEFEND_WONDER
>   342 else
>     345-355 create_object DLC_GOAT for every player
>     356-362 create_object DLC_GOAT for every player
>     364-373 create_object BOAR for every player
>     376-396 create_object DLC_GOAT for every player
>     398-426 create_object DLC_OSTRICH for every player
>   428 endif of DEATH_MATCH
>   430-455 create_object RELIC
>   458-462 create_object SHORE_FISH
>   463-468 create_object FISH_PERCH
>   469-474 create_object FISH_PERCH
>   477-507 create_object GOLD
>   510-544 create_object STONE
>   546 if DEATH_MATCH
>   547 elseif DEFEND_WONDER
>   548 else
>     551-559 create_object DLC_OSTRICH
>     560-580 if TINY_MAP / else: DLC_GOAT, BOAR
>     583-597 create_object WOLF
>     600-608 create_object DLC_ACACIATREE for every player
>     609-617 create_object DLC_ACACIATREE for every player
>     620-629 create_object DLC_DRAGONTREE
>   630 endif of DEATH_MATCH
>   633-637 create_object FALCON
>
> Names that exist: PLACEHOLDER_2 = 69, PLACEHOLDER_1 = 68, FALCON = 1056, WET_GRAVEL = 81, MUD = 76, UNDERBRUSH_LEAVES = 71, GRAVEL = 70.
>
> Actor areas that are taken: 11 (DLC_ORANGEBUSH), 6 (DLC_GOAT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 338:
```rms
/* near gold */
create_object GOLD {
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 6
  avoid_forest_zone 3
  terrain_to_place_on GRASS3
  actor_area 12
  actor_area_radius 12
}

/* medium gold */
create_object GOLD {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 17
  max_distance_to_players 28
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 6
  avoid_forest_zone 2
  terrain_to_place_on GRASS3
  temp_min_distance_group_placement 15
  avoid_actor_area 12
}

/* near stone x2 */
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

---

### 102

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the land some height.
>
> The script has 77,487 characters in 3,001 lines. What stands where:
> 1-141 before the first section: 0 blocks, 3 `if`
> 142-147 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 148-1050 <LAND_GENERATION>: 211 blocks, 1 `if`
> 1051-2578 <TERRAIN_GENERATION>: 80 blocks, 3 `if`
> 2579-3001 <OBJECTS_GENERATION>: 27 blocks, 0 `if`
>
> Names that exist: MAINLAND = 76, GIGANTIC_MAP, LARGE_HUNT = 48, SMALL_HUNT = 1239, BIG_FISH2 = 455, BIG_FISH = 455, BIRD = 1028, HERDABLE = 1060, TERRAIN_BLOCKER = 1613, SAVANNAHLAND, DRYLAND.
>
> Actor areas that are taken: 50000 (TERRAIN_BLOCKER), 50001 (TERRAIN_BLOCKER), 50002 (TERRAIN_BLOCKER), 50003 (TERRAIN_BLOCKER), 50004 (TERRAIN_BLOCKER), 10005 (GOLD), 10006 (STONE), 100051 (GOLD), 100061 (STONE), 10007 (FORAGE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 1049:
```rms
<ELEVATION_GENERATION>

create_elevation rnd(1,3)
{
base_terrain MAINLAND
enable_balanced_elevation
if GIGANTIC_MAP
number_of_clumps rnd(20,60)
number_of_tiles rnd(3500,7000)
elseif HUGE_MAP
number_of_clumps rnd(15,45)
number_of_tiles rnd(2500,5000)
elseif LARGE_MAP
number_of_clumps rnd(11,33)
number_of_tiles rnd(2000,4000)
elseif MEDIUM_MAP
number_of_clumps rnd(9,27)
number_of_tiles rnd(1600,3200)
elseif SMALL_MAP
number_of_clumps rnd(7,21)
number_of_tiles rnd(1200,2400)
elseif TINY_MAP
number_of_clumps rnd(5,15)
number_of_tiles rnd(800,1600)
endif
}

create_elevation 7
{
base_terrain MAINLAND
enable_balanced_elevation
if GIGANTIC_MAP
number_of_clumps rnd(15,30)
number_of_tiles rnd(1800,3000)
elseif HUGE_MAP
number_of_clumps rnd(14,28)
number_of_tiles rnd(1500,2500)
elseif LARGE_MAP
number_of_clumps rnd(12,24)
number_of_tiles rnd(1000,2000)
elseif MEDIUM_MAP
number_of_clumps rnd(10,20)
number_of_tiles rnd(800,1600)
elseif SMALL_MAP
number_of_clumps rnd(8,15)
number_of_tiles rnd(500,1000)
elseif TINY_MAP
number_of_clumps rnd(5,10)
number_of_tiles rnd(300,600)
endif
}
```

---

### 103

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it.
>
> The script has 245,365 characters in 9,165 lines. What stands where:
> 1-1914 before the first section: 0 blocks, 75 `if`
> 1915-2230 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2231-2267 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2268-2327 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2328-2362 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2363-5260 <TERRAIN_GENERATION>: 267 blocks, 20 `if`
>   ... more ...
>     2823-2829 create_terrain ORIGIN_PLACEHOLDER
>     2831-2837 create_terrain ORIGIN_PLACEHOLDER
>     2839-2845 create_terrain ORIGIN_PLACEHOLDER
>     2847-2853 create_terrain ORIGIN_PLACEHOLDER
>     2855-2861 create_terrain ORIGIN_PLACEHOLDER
>     2863-2869 create_terrain ORIGIN_PLACEHOLDER
>     2871-2877 create_terrain ORIGIN_PLACEHOLDER
>     2879-2885 create_terrain ORIGIN_PLACEHOLDER
>     2887-2893 create_terrain ORIGIN_PLACEHOLDER
>     2895 if INVALID_FOREST
>       2896-2902 create_terrain PLACEHOLDER_TERRAIN
>       2904-2910 create_terrain PLACEHOLDER_TERRAIN
>       2912-2918 create_terrain PLACEHOLDER_TERRAIN
>       2920-2926 create_terrain PLACEHOLDER_TERRAIN
>       2928-2934 create_terrain PLACEHOLDER_TERRAIN
>       2936-2942 create_terrain PLACEHOLDER_TERRAIN
>       2944-2950 create_terrain PLACEHOLDER_TERRAIN
>       2952-2958 create_terrain PLACEHOLDER_TERRAIN
>       2960-2966 create_terrain PLACEHOLDER_TERRAIN
>       2968-2974 create_terrain PLACEHOLDER_TERRAIN
>       2976-2982 create_terrain PLACEHOLDER_TERRAIN
>       2984-2990 create_terrain PLACEHOLDER_TERRAIN
>       2993-2999 create_terrain PLACEHOLDER_TERRAIN
>       3001-3007 create_terrain PLACEHOLDER_TERRAIN
>       3009-3015 create_terrain PLACEHOLDER_TERRAIN
>       3017-3023 create_terrain PLACEHOLDER_TERRAIN
>       3025-3031 create_terrain PLACEHOLDER_TERRAIN
>       3033-3039 create_terrain PLACEHOLDER_TERRAIN
>       3041-3047 create_terrain PLACEHOLDER_TERRAIN
>       3049-3055 create_terrain PLACEHOLDER_TERRAIN
>       3057-3063 create_terrain PLACEHOLDER_TERRAIN
>       3065-3071 create_terrain PLACEHOLDER_TERRAIN
>       3073-3079 create_terrain PLACEHOLDER_TERRAIN
>       3081-3087 create_terrain PLACEHOLDER_TERRAIN
>       3089-3095 create_terrain PLACEHOLDER_TERRAIN
>       3097-3103 create_terrain PLACEHOLDER_TERRAIN
>     3104 endif of INVALID_FOREST
>     3106 if VALID_FOREST
>       3107-3150 create_terrain SPAWN_FOREST
>       3152-3171 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>       3173-3216 create_terrain SPAWN_FOREST
>       3218-3237 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>       3239-3282 create_terrain SPAWN_FOREST
>       3284-3303 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>       3305-3348 create_terrain SPAWN_FOREST
>   ... more ...
> 5261-9165 <OBJECTS_GENERATION>: 139 blocks, 59 `if`
>
> Names that exist: REPLACE_E = 33, REPLACE_D = 87, PLACEHOLDER_TERRAIN = 64, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 2991:
```rms
      create_terrain PLACEHOLDER_TERRAIN
      {
        base_terrain REPLACE_D
        land_percent 100
        number_of_clumps 512
        set_scale_by_groups
      }

      create_terrain PLACEHOLDER_TERRAIN
      {
        base_terrain REPLACE_D
        land_percent 100
        number_of_clumps 512
        set_scale_by_groups
      }

      create_terrain PLACEHOLDER_TERRAIN
      {
        base_terrain REPLACE_D
        land_percent 100
        number_of_clumps 512
        set_scale_by_groups
      }

      create_terrain PLACEHOLDER_TERRAIN
      {
        base_terrain REPLACE_D
        land_percent 100
        number_of_clumps 512
        set_scale_by_groups
      }

      create_terrain PLACEHOLDER_TERRAIN
      {
        base_terrain REPLACE_E
        land_percent 100
        number_of_clumps 512
        set_scale_by_groups
      }

      create_terrain PLACEHOLDER_TERRAIN
      {
        base_terrain REPLACE_E
        land_percent 100
        number_of_clumps 512
        set_scale_by_groups
      }
```

---

### 104

> **They ask:** Every builder needs a little wood at hand. Add single trees. I think of this: palmtree: 3 for every player, at least 4 tiles from the players; palmtree: 20, at least 10 tiles from the players.
>
> > *[Map of 8,055 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object WOLF`, put this in:

```rms
create_object PALMTREE
  {
    number_of_objects             3
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players       4
    max_distance_to_players       6
    min_distance_group_placement  4
  }

create_object PALMTREE
{
  terrain_to_place_on        DIRT
  number_of_objects          20
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    10
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** That works. There should be mines outside the towns, for the later game.

**Vitruvius:** After the `endif` of `if GIGANTIC_MAP`, put this in:

```rms
if TINY_MAP
create_object STONE
{
  number_of_groups           1
  number_of_objects          4
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  9
}
endif

if SMALL_MAP
create_object STONE
{
  number_of_groups           1
  number_of_objects          4
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  9
}
endif

if MEDIUM_MAP
create_object STONE
{
  number_of_groups           2
  number_of_objects          4
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  9
}
endif

if LARGE_MAP
create_object STONE
{
  number_of_groups           3
  number_of_objects          4
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  9
}
endif

if HUGE_MAP
create_object STONE
{
  number_of_groups           4
  number_of_objects          4
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  9
}
endif

if GIGANTIC_MAP
create_object STONE
{
  number_of_groups           5
  number_of_objects          4
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  9
}
endif
```

Objects are placed in the order of the script, so what stands above has already taken its ground.

> **They ask:** Thank you. Next: The ground looks painted with one brush. Mix it.

**Vitruvius:** After the block `create_terrain FOREST`, put this in:

```rms
create_terrain DIRT3
{
     base_terrain DIRT
     spacing_to_other_terrain_types 3
     land_percent 10
     number_of_clumps 5
     clumping_factor 25
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

> **They ask:** Now this: The early food is thin. Add game near every town.

**Vitruvius:** After the third block `create_object SHEEP`, put this in:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}

create_object BOAR
{
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
}

create_object BOAR
{
  number_of_objects 1
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 22
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** That is all. Give me the whole map now, please.

**Vitruvius:** Here it is, with loose trees, mines in the field, patches of other ground and game near every town in their places:

> *[Map of 10,955 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 105

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add hunting for each player. I think of this: boar: 2 for every player, at least 14 tiles from the players.
>
> The script has 21,664 characters in 673 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-18 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 19-30 <LAND_GENERATION>: 1 blocks, 0 `if`
> 31-45 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 46-195 <TERRAIN_GENERATION>: 73 blocks, 0 `if`
> 196-211 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 212-673 <OBJECTS_GENERATION>: 29 blocks, 1 `if`
>   214-221 create_object BLANKOBJECT
>   222-229 create_object BLANKOBJECT
>   230-238 create_object BLANKOBJECT
>   239-247 create_object BLANKOBJECT
>   249-255 create_object DLC_FERN_PATCH
>   257-261 create_object GRASS_GREEN
>   266-269 create_object TOWN_CENTER for every player
>   271-277 create_object VILLAGER for every player
>   279-285 create_object SCOUT for every player
>   287-309 if REGICIDE: KING, VILLAGER, CASTLE
>   312-325 create_object FORAGE for every player
>   328-342 create_object GOLD for every player
>   345-359 create_object GOLD for every player
>   362-384 create_object GOLD for every player
>   387-403 create_object STONE for every player
>   406-430 create_object STONE for every player
>   433-441 create_object DLC_WATERBUFFALO for every player
>   444-464 create_object DLC_WATERBUFFALO for every player
>   465-484 create_object DLC_WATERBUFFALO for every player
>   487-497 create_object DLC_TIGER for every player
>   500-508 create_object PALMTREE for every player
>   509-517 create_object PALMTREE for every player
>   522-546 create_object RELIC
>   549-579 create_object ONGRID_PLACEHOLDER
>   582-617 create_object ONGRID_PLACEHOLDER
>   620-633 create_object DLC_TIGER
>   635-645 create_object ONGRID_PLACEHOLDER
>   646-656 create_object ONGRID_PLACEHOLDER
>   657-667 create_object ONGRID_PLACEHOLDER
>   670-673 create_object MACAW
>
> Names that exist: GRASS_GREEN = 1358, BLANKOBJECT = 647, ONGRID_PLACEHOLDER = 278, UNDERBRUSH_DLC_RAINFOREST = 77, UNDERBRUSH_LEAVES = 71, PLACEHOLDER_1 = 69, PLACEHOLDER_2 = 68, RICE_FARM_66% = 67.
>
> Actor areas that are taken: 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 485:
```rms
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  min_distance_to_players 14
  max_distance_to_players 18
  set_circular_placement
  min_distance_group_placement 2
  temp_min_distance_group_placement 6
}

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
    percent_chance 33
      min_distance_to_players 18
      max_distance_to_players 22
    percent_chance 33
      min_distance_to_players 22
      max_distance_to_players 26
    percent_chance 34
      min_distance_to_players 26
      max_distance_to_players 30
  end_random
  set_circular_placement
  min_distance_group_placement 2
  avoid_actor_area 11 /* forage */
  ignore_terrain_restrictions
}
```

---

### 106

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 7,412 characters in 366 lines. What stands where:
> 1-9 before the first section: 0 blocks, 0 `if`
> 10-12 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 13-73 <LAND_GENERATION>: 3 blocks, 0 `if`
>   14 base_terrain SNOW
>   15-36 create_player_lands
>   37-60 create_land
>   61-72 create_land
> 74-102 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 103-168 <TERRAIN_GENERATION>: 6 blocks, 0 `if`
> 169-346 <OBJECTS_GENERATION>: 17 blocks, 1 `if`
> 347-366 <CLIFF_GENERATION>: 0 blocks, 1 `if`
>
> Names that exist: ICY_BEACH = 37, MOUNTAINSIDE.
>
> Lines 61 to 72:
> ```rms
> create_land /* middle */
> {
>   terrain_type ICE
>   land_percent 100
>   top_border 37
>   bottom_border 37
>   left_border 37
>   right_border 37
>   clumping_factor 15
>     other_zone_avoidance_distance 12
>
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 61 to 72:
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

---

### 107

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want more trees to cut, and walls of forest.
>
> The script has 15,224 characters in 681 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-29 <LAND_GENERATION>: 2 blocks, 0 `if`
> 30-104 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
>   31-37 create_terrain DIRT2
>   39-44 create_terrain SNOW
>   45-50 create_terrain SNOW
>   51-56 create_terrain SNOW
>   59-65 create_terrain GRASS
>   67-72 create_terrain GRASS_SNOW
>   73-78 create_terrain GRASS_SNOW
>   79-84 create_terrain GRASS_SNOW
>   86-91 create_terrain SNOW
>   92-97 create_terrain SNOW
>   98-103 create_terrain SNOW
> 105-148 <ELEVATION_GENERATION>: 0 blocks, 2 `if`
> 149-681 <OBJECTS_GENERATION>: 25 blocks, 13 `if`
>
> Names that exist: SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 57:
```rms
  create_terrain                SNOW_FOREST
  {
    base_terrain              DIRT2
    land_percent              5
    number_of_clumps            35
    clumping_factor              100
    set_scale_by_groups
  }

  create_terrain                SNOW_FOREST
  {
    base_terrain              SNOW
    land_percent              14
    number_of_clumps            18
    clumping_factor              100
    set_scale_by_groups
    set_avoid_player_start_areas
  }
```

---

### 108

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little forest. Add more.
>
> The script has 16,776 characters in 839 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-57 <LAND_GENERATION>: 2 blocks, 0 `if`
> 58-172 <TERRAIN_GENERATION>: 16 blocks, 1 `if`
>   59-64 create_terrain GRASS_SNOW
>   66-71 create_terrain LEAVES
>   73-78 create_terrain ICE
>   80-84 create_terrain BAMBOO
>   86-91 create_terrain LEAVES
>   93-98 create_terrain ICE
>   100-104 create_terrain BAMBOO
>   106-111 create_terrain LEAVES
>   113-118 create_terrain ICE
>   120-124 create_terrain BAMBOO
>   126-131 create_terrain LEAVES
>   133-137 create_terrain GRASS
>   140-145 create_terrain LEAVES
>   147-152 create_terrain GRASS
>   154-158 create_terrain ICE
>   160-165 create_terrain GRASS2
>   165 #define STANDARD_RESOURCES
>   166-168 if TINY_MAP / SMALL_MAP
>   169 #define TEAM_RANDOM
> 173-839 <OBJECTS_GENERATION>: 20 blocks, 29 `if`
>
> Names that exist: SNOWPINE__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 138:
```rms
create_terrain BAMBOO {
  base_terrain LEAVES
  land_percent 99
  number_of_clumps 999
}

create_terrain SNOW_FOREST {
  base_terrain GRASS_SNOW
  land_percent 99
  number_of_clumps 999
  spacing_to_other_terrain_types 3
}
```

---

### 109

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make sure that the players can reach each other.
>
> The script has 24,507 characters in 1,161 lines. What stands where:
> 3-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-17 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 18-83 <LAND_GENERATION>: 1 blocks, 0 `if`
> 84-392 <TERRAIN_GENERATION>: 6 blocks, 5 `if`
> 393-1129 <OBJECTS_GENERATION>: 43 blocks, 17 `if`
> 1130-1151 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1152-1161 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: FROZEN_MAP, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, TROPICAL_MAP, ASIAN_MAP, ALPINE_MAP, DESERT_MAP, CM_COASTAL, PACK2.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 1161:
```rms
<CONNECTION_GENERATION>
create_connect_all_players_land
{
if FROZEN_MAP
  replace_terrain WATER         ICE
  replace_terrain MED_WATER     ICE
  replace_terrain DEEP_WATER    ICE
else
  replace_terrain WATER         SHALLOW
  replace_terrain MED_WATER     SHALLOW
  replace_terrain DEEP_WATER    SHALLOW
endif

  terrain_cost    WATER         7
  terrain_cost    MED_WATER     9
  terrain_cost    DEEP_WATER    15
  terrain_cost    FOREST        7
  terrain_cost    PINE_FOREST   7
  terrain_cost    PALM_DESERT   7
  terrain_cost    SNOW_FOREST   7
  terrain_cost    JUNGLE        7
  terrain_cost    SHALLOW       3
  terrain_cost    DESERT        2
  terrain_cost    DIRT          2
  terrain_cost    DIRT2         2
  terrain_cost    DIRT3         2
  terrain_cost    DIRT_SNOW     2
  terrain_cost    GRASS         2
  terrain_cost    GRASS2        2
  terrain_cost    GRASS3        2
  terrain_cost    GRASS_SNOW    2
  terrain_cost    SNOW          2
  terrain_cost    BEACH         7
  terrain_size    WATER         2       1
  terrain_size    MED_WATER     2       1
  terrain_size    DEEP_WATER    2       1
  terrain_size    GRASS         0       0
  terrain_size    GRASS2        0       0
  terrain_size    GRASS3        0       0
  terrain_size    GRASS_SNOW    0       0
  terrain_size    SNOW          0       0
  terrain_size    DIRT          0       0
  terrain_size    DIRT2         0       0
  terrain_size    DIRT3         0       0
  terrain_size    DIRT_SNOW     0       0
  terrain_size    SNOW_FOREST   0       0
  terrain_size    FOREST        0       0
  terrain_size    PINE_FOREST   0       0
  terrain_size    PALM_DESERT   0       0
  terrain_size    JUNGLE        0       0
  terrain_size    DESERT        0       0
}
```

---

### 110

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add loose trees.
>
> The script has 16,270 characters in 837 lines. What stands where:
> 38-44 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 45-49 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 50-114 <LAND_GENERATION>: 1 blocks, 1 `if`
> 115-179 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
> 180-815 <OBJECTS_GENERATION>: 30 blocks, 5 `if`
>   181-187 create_object TOWN_CENTER for every player
>   189-194 create_object VILLAGER for every player
>   196-202 create_object SCOUT for every player
>   203-225 if REGICIDE: VILLAGER, KING, CASTLE
>   227-231 dice: RELICCOOL, RELICFEW, RELICBAD
>   233-263 create_object RELIC
>   264-269 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, WHAT_IS_THAT
>   271-320 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   322-329 create_object BOAR for every player
>   330-342 if DEATH_MATCH / else
>   346-379 create_object FORAGE for every player
>   380-391 if DEATH_MATCH / else
>   395-419 create_object GOLD for every player
>   423-447 create_object GOLD for every player
>   449-473 create_object GOLD for every player
>   474-485 if DEATH_MATCH / else
>   489-513 create_object STONE for every player
>   517-540 create_object STONE for every player
>   544-554 create_object FORAGE for every player
>   556-563 create_object BOAR for every player
>   565-573 create_object BOAR for every player
>   575-586 create_object STONE for every player
>   588-599 create_object GOLD for every player
>   601-612 create_object STONE for every player
>   615-623 create_object SHEEP for every player
>   625-634 create_object SHEEP for every player
>   636-646 create_object DEER for every player
>   648-657 create_object DEER for every player
>   659-670 create_object GOLD
>   672-683 create_object STONE
>   686-709 create_object FORAGE
>   710-713 dice: CAPTAINFINBAD, CAPTAINFINOUCH
>   715-727 create_object DORADO
>   728-740 create_object TUNA
>   741-753 create_object SNAPPER
>   754-783 dice: 2 chances
>   785-791 create_object SHORE_FISH
>   793-801 create_object WOLF for every player
>   803-813 create_object WOLF
> 816-817 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 818-837 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 684:
```rms
create_object PINETREE
{
  number_of_objects        2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      4
  max_distance_to_players      5
  min_distance_group_placement  2
}
create_object PINETREE
{
  number_of_objects        3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      6
  max_distance_to_players      8
  min_distance_group_placement  2
}

create_object PINETREE
{
  number_of_objects        18
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players      8
}
```

---

### 111

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want relics on this map, out in the open.
>
> The script has 40,558 characters in 814 lines. What stands where:
> 1-59 before the first section: 0 blocks, 2 `if`
> 60-88 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 89-190 <LAND_GENERATION>: 10 blocks, 0 `if`
> 191-210 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 211-324 <TERRAIN_GENERATION>: 11 blocks, 1 `if`
> 325-433 <CONNECTION_GENERATION>: 8 blocks, 0 `if`
> 434-814 <OBJECTS_GENERATION>: 29 blocks, 1 `if`
>   436-444 create_object WALL
>   446-453 if REGICIDE: KING
>   455-460 create_object VILLAGER for every player
>   462-468 create_object BIRDS_A
>   469-475 create_object BIRDS_B
>   477-489 create_object CASTLE_RUINS
>   490-500 create_object RUBBLE_1_X_1
>   502-512 create_object T_WORKSHOP
>   514-529 create_object SIEGE_WORKSHOP
>   530-542 create_object BARRACKS_F
>   543-555 create_object BLACKSMITH
>   556-568 create_object STABLE
>   569-581 create_object ARCHERY_RANGE
>   583-594 create_object MARKET_STALL
>   596-606 create_object GOODS
>   608-622 create_object HOUSE_F
>   624-636 create_object RUBBLE_1_X_1
>   637-648 create_object RUBBLE_2_X_2
>   649-661 create_object CRATER
>   663-674 create_object HERDABLE_A
>   675-686 create_object HERDABLE_B
>   688-699 create_object HUNTABLE
>   701-712 create_object LURABLE_A
>   713-724 create_object LURABLE_B
>   726-732 create_object PREDATOR_A
>   733-739 create_object PREDATOR_B
>   741 if INFINITE_RESOURCES
>   742 else
>     743-759 create_object TEMPOBJECT
>     760-777 create_object STONE
>     778-795 create_object GOLD
>     796-813 create_object KERICEK
>   814 endif of INFINITE_RESOURCES
>
> Names that exist: LENGTH = 80, CASTLE_RUINS = 1837, MARKET_STALL = 2284, GOODS = 1321, T_WORKSHOP = 1647, TEMP_TERRAIN = 128, TEMPOBJECT = 278, PH_EXTENDEDSEASONS, PH_AUTUMN_B, PH_ASIAN_B, PH_ASIAN, PH_TROPHICALEAST, PH_TROPHICALSOUTH_B, PH_TROPHICALSOUTH, PH_FROZEN, PH_AUTUMN.
>
> Actor areas that are taken: 99 (WALL), 9999 (CASTLE_RUINS), 700 (T_WORKSHOP), 5000 (SIEGE_WORKSHOP), 5002 (MARKET_STALL), 660 (HOUSE_F), 666 (RUBBLE_1_X_1), 777 (RUBBLE_2_X_2), 888 (CRATER), 6000 (TEMPOBJECT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 661:
```rms
/* Relic Placement */
create_object RELIC
{
  number_of_objects           2      /* Number of RELIC per-player */
  set_scaling_to_player_number          /* Scales number of RELIC by player count */
  min_distance_to_players       8      /* Minimum distance of RELIC generation from land origin */
  min_distance_to_map_edge   (LENGTH / 4)    /* Limiting distance to map edge - Scaled for mapsize */
  temp_min_distance_group_placement   8      /* Avoid placement of this create_object type within 8 tiles */
  enable_tile_shuffling              /* Increases randomness of object positions */
  avoid_forest_zone           2      /* Avoid FOREST tile to prevent trapped RELIC */
}
```

---

### 112

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: In Empire Wars, leave out the part with goat, ibex.
>
> The script has 27,873 characters in 1,034 lines. What stands where:
> 1-32 before the first section: 0 blocks, 0 `if`
> 33-51 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 52-77 <LAND_GENERATION>: 2 blocks, 0 `if`
> 78-104 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 105-181 <TERRAIN_GENERATION>: 51 blocks, 0 `if`
> 182-1034 <OBJECTS_GENERATION>: 72 blocks, 2 `if`
>   ... more ...
>   586 else
>     587-592 create_object DRY_BUSH for every player
>     593-599 create_object VILLAGER for every player
>     600-607 create_object MULE_CART for every player
>     608-610 if REGICIDE / else: KING, CAMEL_SCOUT
>     611 {
>     612 set_place_for_every_player
>     613 min_distance_to_players 3
>     614 min_distance_group_placement 1
>     615 actor_area_to_place_in 2
>     616 avoid_actor_area 1
>     617 actor_area 3
>     618 actor_area_radius 2
>     619 }
>     620-630 create_object DLC_GOAT for every player
>     631-642 create_object DLC_GOAT for every player
>     645-659 create_object REED_TREE for every player
>     661-670 create_object CRATER for every player
>     673-687 create_object DLC_ORANGEBUSH for every player
>     690-707 create_object GOLD for every player
>   708 endif of EMPIRE_WARS
>   711-731 create_object STONE for every player
>   734-744 create_object DLC_GOAT for every player
>   747-758 create_object DLC_IBEX for every player
>   761-774 create_object REED_TREE
>   776-784 create_object CRATER
>   787-801 create_object RELIC
>   802-812 create_object TENT_A
>   813-821 create_object TENT_B
>   822-830 create_object TENT_C
>   831-839 create_object TENT_D
>   840-848 create_object TENT_E
>   850-858 create_object LIGHT_CAVALRY
>   859-867 create_object LIGHT_CAVALRY
>   868-876 create_object CAVALRY_ARCHER
>   877-885 create_object EASTERN_SWORDSMAN
>   886-894 create_object ARCHER
>   895-903 create_object EASTERN_SWORDSMAN
>   904-911 create_object ARCHER
>   912-920 create_object EASTERN_SWORDSMAN
>   921-929 create_object ARCHER
>   932-974 create_object GOLD
>   976-1018 create_object STONE
>   1020-1029 create_object DLC_WILD_CAMEL
>   1031-1034 create_object DLC_VULTURE
>
> Names that exist: MULE_CART = 1808, DRY_BUSH = 1365, REED_TREE = 1350, LUMBER = 1320, OX_WAGON = 1273, TENT_E = 1101, TENT_D = 1100, TENT_C = 1099, TENT_B = 1098, TENT_A = 1097, CAMEL_SCOUT = 897, EASTERN_SWORDSMAN = 894, SEAGULLS = 303, BLOCKER = 1776, ONGRID_PLACEHOLDER_2 = 1613, ON_GRID = 1291.
>
> Actor areas that are taken: 12 (GOLD), 10 (MINING_CAMP), 171 (VILLAGER), 80 (BLACKSMITH), 51 (BARRACKS), 1 (VILLAGER), 2 (MULE_CART), 3 (CAMEL_SCOUT), 4 (DLC_GOAT), 5 (DLC_GOAT), 62 (STONE), 606 (CRATER), 6666 (RELIC), 6667 (TENT_A), 66 (GOLD), 67 (STONE).
>
> Lines 733 to 758:
> ```rms
> /* goats to find */
> create_object DLC_GOAT {
>   set_gaia_object_only
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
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
>   set_place_for_every_player
>   min_distance_to_players 23
>   find_closest
>   avoid_actor_area 6023
>   min_distance_group_placement 5
>   temp_min_distance_group_placement 18
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** There is no word for "not", so the first half after `if EMPIRE_WARS` stays empty, and `else` serves every other game. They stay as they were. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 733 to 758:
```rms
if EMPIRE_WARS
else
/* goats to find */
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

/* ibex to hunt */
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
endif
```

---

### 113

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add mines near every town. I think of this: gold, as many as find room for every player, at least 91 tiles from the players; stone, as many as find room for every player, at least 92 tiles from the players.
>
> The script has 20,908 characters in 1,005 lines. What stands where:
> 1-5 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 6-19 <LAND_GENERATION>: 1 blocks, 0 `if`
> 20-1005 <OBJECTS_GENERATION>: 89 blocks, 1 `if`
>   ... more ...
>   512-522 create_object GOLD for every player
>   523-533 create_object STONE for every player
>   534-544 create_object REED_TREE for every player
>   545-555 create_object FORAGE for every player
>   556-566 create_object GOLD for every player
>   567-577 create_object STONE for every player
>   578-588 create_object REED_TREE for every player
>   589-599 create_object FORAGE for every player
>   600-610 create_object GOLD for every player
>   611-621 create_object STONE for every player
>   622-632 create_object REED_TREE for every player
>   633-643 create_object FORAGE for every player
>   644-654 create_object GOLD for every player
>   655-665 create_object STONE for every player
>   666-676 create_object REED_TREE for every player
>   677-687 create_object FORAGE for every player
>   688-698 create_object GOLD for every player
>   699-709 create_object STONE for every player
>   710-720 create_object REED_TREE for every player
>   721-731 create_object FORAGE for every player
>   732-742 create_object GOLD for every player
>   743-753 create_object STONE for every player
>   754-764 create_object REED_TREE for every player
>   765-775 create_object FORAGE for every player
>   776-786 create_object GOLD for every player
>   787-797 create_object STONE for every player
>   798-808 create_object REED_TREE for every player
>   809-819 create_object FORAGE for every player
>   820-830 create_object GOLD for every player
>   831-841 create_object STONE for every player
>   842-852 create_object REED_TREE for every player
>   853-863 create_object FORAGE for every player
>   864-874 create_object GOLD for every player
>   875-885 create_object STONE for every player
>   886-896 create_object REED_TREE for every player
>   897-907 create_object FORAGE for every player
>   908-918 create_object GOLD for every player
>   919-929 create_object STONE for every player
>   930-940 create_object REED_TREE for every player
>   941-951 create_object FORAGE for every player
>   952-962 create_object GOLD for every player
>   963-973 create_object STONE for every player
>   974-984 create_object REED_TREE for every player
>   985-995 create_object FORAGE for every player
>   996-1005 create_object REED_TREE for every player
>
> Names that exist: REED_TREE = 1350.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 995:
```rms
create_object GOLD
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 91
  max_distance_to_players 92
  set_circular_placement
  resource_delta -700
}
create_object STONE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 92
  max_distance_to_players 93
  set_circular_placement
  resource_delta -250
}
```

---

### 114

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give this map other looks beside this one, chosen by dice.
>
> The script has 15,594 characters in 786 lines. What stands where:
> 2-54 <PLAYER_SETUP>: 0 blocks, 9 `if`
>   3 random_placement #define GIGA_PACK6 #define PRECUT_MICHI
>   5-21 if GIGANTIC_MAP / HUGE_MAP / LARGE_MAP / MEDIUM_MAP / SMALL_MAP / ...
>   23-25 if B8
>   27-29 if B6
>   31-33 if B4
>   35-37 if B3
>   39-41 if S3
>   43-45 if S4
>   47-49 if S6
>   51-53 if S8
> 55-67 <LAND_GENERATION>: 1 blocks, 0 `if`
> 68-98 <TERRAIN_GENERATION>: 3 blocks, 1 `if`
> 99-769 <OBJECTS_GENERATION>: 20 blocks, 29 `if`
> 770-786 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>   771-786 create_connect_all_players_land
>
> Names that exist: FOREST__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 771 to 786:
> ```rms
> create_connect_all_players_land {
>   replace_terrain FOREST ICE
>     terrain_cost FOREST 2
> if B6
>     terrain_size ICE 1 0
> elseif LARGE_MAP
>     terrain_size ICE 2 0
> elseif MEDIUM_MAP
>     terrain_size ICE 3 0
> elseif SMALL_MAP
>     terrain_size ICE 4 0
> else
>     terrain_size ICE 6 0
> endif
>
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The dice are thrown once, at the top. Every place below asks for the same name, so the ground and the woods always belong together.

After line 3:
```rms
start_random
percent_chance 25
  #define MANY_CUTS
percent_chance 50
  #define SOME_CUTS
percent_chance 25
  #define FEW_CUTS
end_random
```

Instead of lines 771 to 786:
```rms
create_connect_all_players_land {
  replace_terrain FOREST ICE
if MANY_CUTS
    terrain_cost FOREST 2
elseif SOME_CUTS
    terrain_cost FOREST 4
else
    terrain_cost FOREST 10
endif

if B6
    terrain_size ICE 1 0
elseif LARGE_MAP
    terrain_size ICE 2 0
elseif MEDIUM_MAP
    terrain_size ICE 3 0
elseif SMALL_MAP
    terrain_size ICE 4 0
else
    terrain_size ICE 6 0
endif

}
```

---

### 115

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The water is empty. Put fish into it. I think of this: shore fish, as many as find room; salmon, as many as find room.
>
> The script has 21,693 characters in 797 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-21 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 22-108 <LAND_GENERATION>: 6 blocks, 0 `if`
> 109-128 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 129-220 <TERRAIN_GENERATION>: 40 blocks, 1 `if`
> 221-239 <CONNECTION_GENERATION>: 0 blocks, 1 `if`
> 240-797 <OBJECTS_GENERATION>: 35 blocks, 4 `if`
>   243-247 create_object REED_TREE
>   248-254 create_object DLC_ELEPHANT
>   257-260 create_object TOWN_CENTER for every player
>   262-271 create_object BLANKOBJECT for every player
>   272-281 create_object BLANKOBJECT for every player
>   282-291 create_object BLANKOBJECT for every player
>   292-301 create_object BLANKOBJECT for every player
>   302-311 create_object BLANKOBJECT for every player
>   312-321 create_object BLANKOBJECT for every player
>   323-331 create_object BLANKOBJECT for every player
>   333-339 create_object VILLAGER for every player
>   341-347 create_object SCOUT for every player
>   349-371 if REGICIDE: KING, VILLAGER, CASTLE
>   373-375 if EMPIRE_WARS
>   377-379 if INFINITE_RESOURCES / DEFEND_WONDER
>   382-395 create_object DLC_ORANGEBUSH for every player
>   398-417 create_object GOLD for every player
>   418-426 create_object BLANKOBJECT for every player
>   428-448 create_object GOLD for every player
>   450-472 create_object GOLD for every player
>   474-495 create_object STONE for every player
>   497-519 create_object STONE for every player
>   521 if DEATH_MATCH
>   522 else
>     525-535 create_object DLC_GOAT for every player
>     536-542 create_object DLC_GOAT for every player
>     545-556 create_object DLC_GOAT for every player
>     558-574 create_object DLC_OSTRICH for every player
>     576-592 create_object DLC_LION for every player
>   594 endif of DEATH_MATCH
>   599-625 create_object RELIC
>   629-658 create_object GOLD
>   661-694 create_object STONE
>   696 if DEATH_MATCH
>   697 else
>     699-722 if TINY_MAP / else: DLC_GOAT, DLC_OSTRICH
>     725-738 create_object DLC_LION
>     741-749 create_object PALMTREE for every player
>     750-758 create_object PALMTREE for every player
>   759 endif of DEATH_MATCH
>   762-772 create_object TREE_F
>   773-783 create_object TREE_I
>   786-789 create_object DLC_VULTURE
>   790-793 create_object HAWK
>   794-797 create_object FALCON
>
> Names that exist: DEATH_MATCH, BLANKOBJECT = 647, ONGRID_PLACEHOLDER_2 = 1613, FALCON = 1056, DRY_BUSH = 1365, REED_TREE = 1350, SAND = 79, PLACEHOLDER_1 = 16.
>
> Actor areas that are taken: 6009 (BLANKOBJECT), 6011 (BLANKOBJECT), 6013 (BLANKOBJECT), 6015 (BLANKOBJECT), 6017 (BLANKOBJECT), 6020 (BLANKOBJECT), 6023 (BLANKOBJECT), 14 (DLC_ORANGEBUSH), 12 (GOLD), 1212 (BLANKOBJECT), 61 (GOLD), 62 (GOLD), 63 (STONE), 65 (STONE), 6 (DLC_GOAT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 626:
```rms
/* for the oasis */
create_object SHORE_FISH {
  number_of_objects 9320
  set_gaia_object_only
  temp_min_distance_group_placement 1
}
create_object SALMON {
  number_of_objects 9320
  set_gaia_object_only
  max_distance_to_other_zones 4
  temp_min_distance_group_placement 12
}
```

---

### 116

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every builder needs a little wood at hand. Add single trees.
>
> The script has 15,528 characters in 655 lines. What stands where:
> 1-10 before the first section: 0 blocks, 0 `if`
> 11-17 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 18-70 <LAND_GENERATION>: 1 blocks, 1 `if`
> 71-176 <TERRAIN_GENERATION>: 21 blocks, 0 `if`
> 177-655 <OBJECTS_GENERATION>: 33 blocks, 2 `if`
>   180-183 create_object TOWN_CENTER for every player
>   184-190 create_object VILLAGER for every player
>   192-200 create_object BLANKOBJECT for every player
>   202-210 create_object BLANKOBJECT for every player
>   212-221 create_object ONGRID_PLACEHOLDER for every player
>   223-232 create_object TERRAIN_BLOCKER for every player
>   234-241 create_object WALL for every player
>   243-251 create_object STUMP_TEMP for every player
>   252-260 create_object STUMP_TEMP for every player
>   262-268 create_object SCOUT for every player
>   270-292 if REGICIDE: KING, VILLAGER, CASTLE
>   294-315 if LUDIKRIS_MAP / else: RELIC
>   318-330 create_object FORAGE for every player
>   333-346 create_object GOLD for every player
>   349-363 create_object GOLD for every player
>   366-381 create_object GOLD for every player
>   384-400 create_object STONE for every player
>   403-420 create_object STONE for every player
>   423-431 create_object SHEEP for every player
>   434-445 create_object SHEEP for every player
>   447-457 create_object BOAR for every player
>   459-475 create_object DEER for every player
>   478-486 create_object OAKTREE for every player
>   487-495 create_object OAKTREE for every player
>   497-505 create_object OAKTREE for every player
>   507-515 create_object OAKTREE for every player
>   520-530 create_object FORAGE
>   533-570 create_object GOLD
>   573-610 create_object STONE
>   612-621 create_object WOLF
>   623-637 create_object WOLF
>   640-643 create_object HAWK
>   644-647 create_object DLC_STORK
>   648-651 create_object DLC_VULTURE
>   652-655 create_object FALCON
>
> Names that exist: TOO_MANY_PLAYERS, FALCON = 1056, STUMP_TEMP = 415, BLANKOBJECT = 647, TERRAIN_BLOCKER = 1613, ONGRID_PLACEHOLDER = 278, UNDERBRUSH = 71.
>
> Actor areas that are taken: 1 (BLANKOBJECT), 2 (BLANKOBJECT), 3 (TERRAIN_BLOCKER), 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 638:
```rms
create_object OAKTREE {
  number_of_objects 15
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 27
  set_circular_placement
}

create_object OAKTREE {
  number_of_objects 15
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 27
}
```

---

### 117

> **They ask:** Make the ground prettier with small things. I think of this: orangebush: 4 for every player, at least 8 tiles from the players.
>
> > *[Map of 11,277 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object SHORE_FISH`, put this in:

```rms
/* near forage */
create_object DLC_ORANGEBUSH {
  number_of_objects 4
  group_placement_radius 1
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 11
  set_circular_placement
  min_distance_group_placement 3
  avoid_forest_zone 2
  avoid_actor_area 2009
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 118

> **They ask:** My script is half a million characters long. Do you have to read all of it to add one thing?

**Vitruvius:** No. I need the list of what stands where, with its line numbers; the names that exist; the actor areas that are taken; and the few lines that will change. Then I write only the new piece and say where it goes. The map itself is not written again, so nothing in it can be lost.

For this there is a program in our library, `colab/grow.py`. It puts the piece in and reads the whole map again before the change counts.

---

### 119

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want steep rock that armies must walk around.
>
> The script has 5,432 characters in 318 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-19 <LAND_GENERATION>: 1 blocks, 0 `if`
> 20-42 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
> 43-307 <OBJECTS_GENERATION>: 22 blocks, 1 `if`
> 308-318 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 318:
```rms
<CLIFF_GENERATION>
min_number_of_cliffs 30
max_number_of_cliffs 45
min_length_of_cliff 4
max_length_of_cliff 9
min_distance_cliffs 6
```

---

### 120

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_terrain BETWEEN_FOREST`. It is made for one number of players only. Make it fit for the others.
>
> The script has 187,103 characters in 6,533 lines. What stands where:
> 1-1893 before the first section: 0 blocks, 75 `if`
> 1894-2190 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2191-2292 <LAND_GENERATION>: 3 blocks, 0 `if`
> 2293-2323 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2324-2674 <TERRAIN_GENERATION>: 32 blocks, 1 `if`
>   2325-2341 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2343-2350 create_terrain WATER_A
>   2352-2359 create_terrain BETWEEN_TERRAIN
>   2361-2368 create_terrain BASE_TERRAIN
>   2370 if COLLAPSE
>     2371-2377 create_terrain TERRAIN_SHALLOWS
>     2379-2385 create_terrain TERRAIN_SHALLOWS
>     2387-2393 create_terrain TERRAIN_SHALLOWS
>     2395-2401 create_terrain TERRAIN_SHALLOWS
>     2403-2409 create_terrain TERRAIN_SHALLOWS
>     2411-2417 create_terrain TERRAIN_SHALLOWS
>     2419-2425 create_terrain TERRAIN_SHALLOWS
>     2427-2433 create_terrain TERRAIN_SHALLOWS
>   2434 endif of COLLAPSE
>   2436-2444 create_terrain BASE_FOREST
>   2446-2454 create_terrain BASE_FOREST
>   2456-2464 create_terrain BASE_FOREST
>   2466-2473 create_terrain BASE_FOREST_VARIATION_A
>   2475-2481 create_terrain BASE_FOREST_VARIATION_B
>   2483-2490 create_terrain BASE_BLEND_A
>   2492-2499 create_terrain BASE_BLEND_B
>   2501-2508 create_terrain BASE_BLEND_C
>   2510-2517 create_terrain BASE_BLEND_D
>   2519-2527 create_terrain WATER_B
>   2529-2536 create_terrain TERRAIN_SHALLOWS
>   2538-2545 create_terrain TERRAIN_SHALLOWS
>   2547-2577 create_terrain WATER_B
>   2579-2584 create_terrain BETWEEN_FOREST
>   2586-2593 create_terrain WATER_BLEND_A
>   2595-2602 create_terrain WATER_A
>   2604-2611 create_terrain WATER_A
>   2613-2621 create_terrain WATER_FOREST
>   2623-2630 create_terrain BASE_TERRAIN
>   2632-2664 create_terrain BETWEEN_BORDER_BLEND
>   2666-2673 create_terrain BETWEEN_TERRAIN
> 2675-2695 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 2696-6533 <OBJECTS_GENERATION>: 133 blocks, 56 `if`
>
> Names that exist: BETWEEN_FOREST = 19, BETWEEN_TERRAIN = 76, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_WATER_ON), 501 (PH_GENERIC_ON), 101 (RELIC).
>
> Lines 2579 to 2584:
> ```rms
> create_terrain BETWEEN_FOREST
>   {
>     base_terrain BETWEEN_TERRAIN
>       number_of_tiles 228
>       number_of_clumps 44
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes.

Instead of lines 2579 to 2584:
```rms
  create_terrain BETWEEN_FOREST
  {
    base_terrain BETWEEN_TERRAIN

    if 1_PLAYER_GAME
      number_of_tiles 57
      number_of_clumps 11
    elseif 2_PLAYER_GAME
      number_of_tiles 114
      number_of_clumps 22
    elseif 3_PLAYER_GAME
      number_of_tiles 171
      number_of_clumps 33
    elseif 4_PLAYER_GAME
      number_of_tiles 228
      number_of_clumps 44
    elseif 5_PLAYER_GAME
      number_of_tiles 285
      number_of_clumps 55
    elseif 6_PLAYER_GAME
      number_of_tiles 342
      number_of_clumps 66
    elseif 7_PLAYER_GAME
      number_of_tiles 399
      number_of_clumps 77
    elseif 8_PLAYER_GAME
      number_of_tiles 456
      number_of_clumps 88
    endif
  }
```

---

### 121

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground. I think of this: grass2, 1 percent in 3 clumps.
>
> The script has 13,739 characters in 737 lines. What stands where:
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-96 <LAND_GENERATION>: 3 blocks, 0 `if`
> 97-145 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
>   99-108 create_terrain PALM_DESERT
>   110-116 create_terrain MED_WATER
>   118-124 create_terrain DEEP_WATER
>   126-134 create_terrain JUNGLE
>   136-141 create_terrain PALM_DESERT
> 146-710 <OBJECTS_GENERATION>: 26 blocks, 6 `if`
> 711-737 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: TEN_OBJ, EIGHT_OBJ, FOUR_OBJ, BOTH, SHIP2, SHIP1, NO_DETAILS, DETAIL_SHIPS, ISLAND_BAD, ISLAND_DECENT, CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 142:
```rms
create_terrain GRASS2
{
    base_terrain BEACH
    land_percent 1
    number_of_clumps 3
    set_scale_by_groups
}
```

---

[Next page](grow_v1_07.md)
