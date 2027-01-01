# For the next class: a finished map grows, piece by piece, page 9 of 34

### 166

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little forest. Add more. I think of this: forest, 3 percent in 30 clumps; forest, 3 percent in 30 clumps; forest, 3 percent in 30 clumps; forest, 3 percent in 30 clumps.
>
> The script has 23,259 characters in 1,134 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-86 <LAND_GENERATION>: 3 blocks, 0 `if`
> 87-121 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 122-395 <TERRAIN_GENERATION>: 14 blocks, 4 `if`
>   124-128 create_terrain WATER
>   129-162 if ASIAN_MAP / ALPINE_MAP / else: DIRT3, SNOW, LEAVES
>   164-200 if ASIAN_MAP / ALPINE_MAP / else: DIRT2, LEAVES, GRASS2
>   202 if ASIAN_MAP
>     203-214 create_terrain BAMBOO
>     216-227 create_terrain BAMBOO
>     229-240 create_terrain BAMBOO
>     242-252 create_terrain BAMBOO
>   253 elseif ALPINE_MAP
>     255-266 create_terrain PINE_FOREST
>     268-279 create_terrain PINE_FOREST
>     281-292 create_terrain PINE_FOREST
>     294-305 create_terrain SNOW_FOREST
>   306 else
>   308 endif of ASIAN_MAP
>   310-346 if ASIAN_MAP / ALPINE_MAP / else: DIRT2, LEAVES, GRASS2
>   350-356 create_terrain MED_WATER
>   358-364 create_terrain DEEP_WATER
>   366-372 create_terrain DEEP_WATER
>   374-380 create_terrain MED_WATER
>   382-388 create_terrain WATER
>   388 #define STANDARD_RESOURCES
>   389-391 if TINY_MAP / SMALL_MAP
>   392 #define TEAM_RANDOM
> 396-1134 <OBJECTS_GENERATION>: 46 blocks, 15 `if`
>
> Names that exist: FOREST__, BAMBOO__, PINE__, SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 307:
```rms
  create_terrain FOREST
  {
    base_terrain GRASS
    land_percent 3
    number_of_clumps 30
     border_fuzziness        50
  clumping_factor          50
    spacing_to_other_terrain_types 1
    set_avoid_player_start_areas
  set_scale_by_groups
  set_scale_by_size
  }

create_terrain FOREST
  {
    base_terrain LEAVES
    land_percent 3
    number_of_clumps 30
     border_fuzziness        1
  clumping_factor          10
    spacing_to_other_terrain_types 1
    set_avoid_player_start_areas
  set_scale_by_groups
  set_scale_by_size
  }

  create_terrain FOREST
  {
    base_terrain GRASS3
    land_percent 3
    number_of_clumps 30
     border_fuzziness        1
  clumping_factor          1
    spacing_to_other_terrain_types 1
    set_avoid_player_start_areas
  set_scale_by_groups
  set_scale_by_size
  }

  create_terrain FOREST
  {
    base_terrain LEAVES
    land_percent 3
    number_of_clumps 30
     border_fuzziness        1
  clumping_factor          10
    spacing_to_other_terrain_types 1
  set_scale_by_groups
  set_scale_by_size
  }
```

---

### 167

> **They ask:** Add patches of other ground. I think of this: dirt, 3 percent in 3 clumps; dirt, 2 percent in 27 clumps.
>
> > *[Map of 11,680 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_terrain PALM_DESERT`, put this in:

```rms
/* PRIMARY PATCH */
create_terrain DIRT
{
  base_terrain DESERT
  number_of_clumps               3
  spacing_to_other_terrain_types 0
  land_percent                   3
  set_scale_by_groups
}

create_terrain DIRT
{
  base_terrain GRASS
  number_of_clumps               27
  spacing_to_other_terrain_types 0
  land_percent                   2
  set_scale_by_groups
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. I have read it, not played it.

---

### 168

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_player_lands`. We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 15,114 characters in 751 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-30 <LAND_GENERATION>: 2 blocks, 0 `if`
>   8 base_terrain PALM_DESERT
>   10-17 create_player_lands
>   19-27 create_land
>   27 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 31-751 <OBJECTS_GENERATION>: 29 blocks, 17 `if`
>
> Names that exist: PALM__, ISLAND_BAD, ISLAND_DECENT, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH.
>
> Lines 10 to 17:
> ```rms
> create_player_lands
> {
>      terrain_type GRASS2
> land_percent 15
>      base_size 20
>
> set_zone_by_team
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 10 to 17:
```rms
create_player_lands
{
     terrain_type GRASS2
land_percent 15
if TINY_MAP
base_size 15
else
     base_size 20
endif

set_zone_by_team
}
```

---

### 169

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Put game into the open country.
>
> The script has 35,510 characters in 746 lines. What stands where:
> 40-502 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 503-512 <LAND_GENERATION>: 5 blocks, 0 `if`
> 513-531 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 532-566 <TERRAIN_GENERATION>: 12 blocks, 1 `if`
> 567-574 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 575-746 <OBJECTS_GENERATION>: 76 blocks, 8 `if`
>   ... more ...
>   667 create_object 家禽甲 for every player
>   668 create_object 家禽甲
>   669 create_object 家禽甲
>   670 create_object 家禽乙
>   671 create_object 家禽乙
>   672 create_object 家禽乙
>   673 create_object 家禽丙
>   674 create_object 家禽丙
>   675 create_object 牲畜甲 for every player
>   676 create_object 牲畜甲 for every player
>   677 create_object 牲畜甲
>   678 create_object 牲畜甲
>   679 create_object 牲畜乙 for every player
>   680 create_object 牲畜乙 for every player
>   681 create_object 牲畜乙
>   682 create_object 牲畜乙
>   683 create_object 牲畜丙
>   684 create_object 牲畜丙
>   685 create_object 牲畜丙
>   688 create_object 野兽甲
>   689 create_object 野兽乙
>   690 create_object 野兽丙
>   691 create_object 野兽丁
>   694 create_object 一号树木 for every player
>   695 create_object 一号树木 for every player
>   696 create_object 一号树木
>   697 create_object 一号树木
>   698 create_object 二号树木
>   699 create_object 二号树木
>   700 create_object 二号树木
>   701 create_object 三号树木
>   702 create_object 三号树木
>   703 create_object 四号树木
>   705 create_object 野人
>   706 create_object 野人
>   709-712 if 吃鸡: 唧唧
>   714-717 if 吃兔: 兔崽子
>   719-722 if 吃草泥马: 草泥马
>   724-727 if 吃牛牛: 牛子
>   729-732 if 群居野马: 亲马
>   735-741 if 大楚兴: RED_FOX
>   743 create_object 初始情趣小物品
>   744 create_object 林间情趣小物品
>   745 create_object 小块地情趣物品
>   746 create_object 大块地情趣物品
>
> Names that exist: 亲马, 牛子, 草泥马, 兔崽子, 唧唧, 吃牛牛, 林间森林装饰 = 110, 主题森林装饰 = 21, 层林尽染, 吃草泥马, 群居野马, 大楚兴, 吃兔, 吃鸡, 小块地情趣物品 = 710, 大块地情趣物品 = 859.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 733:
```rms
if 独居大象
create_object DLC_ELEPHANT { resource_delta rnd(-300,700) number_of_objects 1 set_gaia_object_only set_loose_grouping set_scaling_to_map_size }
create_object DLC_ELEPHANT { resource_delta rnd(-300,4700) number_of_objects 1 min_distance_to_players 24 set_gaia_object_only set_loose_grouping set_scaling_to_map_size }
create_object DLC_ELEPHANT { resource_delta rnd(-300,9700) number_of_objects 1 min_distance_to_players 24 set_gaia_object_only set_loose_grouping set_scaling_to_player_number }
endif

if 独居犀牛
create_object DLC_RHINO { resource_delta rnd(-300,700) number_of_objects 1 set_gaia_object_only set_loose_grouping set_scaling_to_map_size }
create_object DLC_RHINO { resource_delta rnd(-300,4700) number_of_objects 1 min_distance_to_players 24 set_gaia_object_only set_loose_grouping set_scaling_to_map_size }
create_object DLC_RHINO { resource_delta rnd(-300,9700) number_of_objects 1 min_distance_to_players 24 set_gaia_object_only set_loose_grouping set_scaling_to_player_number }
endif
```

---

### 170

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it.
>
> The script has 7,007 characters in 368 lines. What stands where:
> 4-21 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 22-46 <LAND_GENERATION>: 2 blocks, 0 `if`
> 47-59 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
>   49-56 create_terrain FOREST
> 60-358 <OBJECTS_GENERATION>: 17 blocks, 1 `if`
> 359-368 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: LAND = 6, STRIP = 14, CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, ISLAND = 14, SY_HOUSE_BOAT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 47:
```rms
create_terrain LAND /* Covers the create land command except a strip arouond each lake */
{
  base_terrain STRIP
  land_percent 100
  spacing_to_other_terrain_types 5
}
```

---

### 171

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Let this follow the number of players.
>
> The script has 209,618 characters in 7,353 lines. What stands where:
> 1-1919 before the first section: 0 blocks, 75 `if`
> 1920-2232 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2233-2668 <LAND_GENERATION>: 39 blocks, 2 `if`
>   2234 base_terrain BASE_TERRAIN
>   2235 enable_waves 0
>   2237-2245 create_land
>   2247-2271 create_player_lands
>   2273 #define MIDDLE_HILLS
>   2275-2280 if 6_PLAYER_GAME / 7_PLAYER_GAME / 8_PLAYER_GAME / else
>   2282-2291 if PLAYER_HILLS
>   2293 if MIDDLE_HILLS
>     2294 if 6_PLAYER_GAME
>       2295-2303 create_land
>       2305-2313 create_land
>       2315-2323 create_land
>       2325-2333 create_land
>       2335-2343 create_land
>       2345-2353 create_land
>     2354 elseif 7_PLAYER_GAME
>       2355-2363 create_land
>       2365-2373 create_land
>       2375-2383 create_land
>       2385-2393 create_land
>       2395-2403 create_land
>       2405-2413 create_land
>       2415-2423 create_land
>     2424 elseif 8_PLAYER_GAME
>       2425 if LUDIKRIS_MAP
>         2426-2434 create_land
>         2436-2444 create_land
>         2446-2454 create_land
>         2456-2464 create_land
>         2466-2474 create_land
>         2476-2484 create_land
>         2486-2494 create_land
>         2496-2504 create_land
>         2506-2514 create_land
>         2516-2524 create_land
>         2526-2534 create_land
>         2536-2544 create_land
>         2546-2554 create_land
>         2556-2564 create_land
>         2566-2574 create_land
>         2576-2584 create_land
>       2585 else
>         2586-2594 create_land
>         2596-2604 create_land
>         2606-2614 create_land
>   ... more ...
> 2669-2719 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2720-2754 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2755-3295 <TERRAIN_GENERATION>: 56 blocks, 1 `if`
> 3296-7353 <OBJECTS_GENERATION>: 126 blocks, 71 `if`
>
> Names that exist: MIDDLE_HILLS, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, MAJOR_UNGULATE.
>
> Actor areas that are taken: 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (BOULDER_A), 502 (WILDLIFE), 101 (RELIC).
>
> Lines 2273 to 2273:
> ```rms
> #define MIDDLE_HILLS
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes.

Instead of lines 2273 to 2273:
```rms
  if 2_PLAYER_GAME
  elseif 3_PLAYER_GAME
  elseif 4_PLAYER_GAME
  elseif 5_PLAYER_GAME
  else
    #define MIDDLE_HILLS
  endif
```

---

### 172

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground.
>
> The script has 40,585 characters in 1,440 lines. What stands where:
> 1-78 before the first section: 0 blocks, 2 `if`
> 79-95 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 96-296 <LAND_GENERATION>: 7 blocks, 0 `if`
> 297-306 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 307-310 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 311-483 <TERRAIN_GENERATION>: 19 blocks, 0 `if`
>   312 #include_drs includes/colour.inc
>   313 color_correction COLOUR_MOOD
>   315-322 create_terrain WATER_SHALLOW
>   324-331 create_terrain HILL_TERRAIN
>   333-340 create_terrain HILL_TERRAIN
>   342-349 create_terrain BASE_BLEND_A
>   351-359 create_terrain BASE_TERRAIN
>   361-368 create_terrain BASE_TERRAIN
>   371-378 create_terrain SPAWN_TERRAIN
>   380-387 create_terrain SPAWN_TERRAIN
>   389-396 create_terrain HILL_TERRAIN
>   398-405 create_terrain BASE_FOREST
>   407-414 create_terrain BASE_BLEND_A
>   416-423 create_terrain BASE_BLEND_B
>   425-432 create_terrain BASE_BLEND_C
>   434-441 create_terrain BASE_BLEND_D
>   443-449 create_terrain SPAWN_BLEND_A
>   451-457 create_terrain SPAWN_BLEND_B
>   459-465 create_terrain SPAWN_BLEND_C
>   467-474 create_terrain WATER_MEDIUM
>   476-482 create_terrain WATER_SHALLOW
> 484-495 <CONNECTION_GENERATION>: 0 blocks, 1 `if`
> 496-1440 <OBJECTS_GENERATION>: 36 blocks, 5 `if`
>
> Names that exist: HILL_TERRAIN = 76, BASE_BLEND_B = 122, BASE_BLEND_A = 0, BASE_TERRAIN = 100, SPAWN_TERRAIN = 0, AESTHETICS, LUMBER_CAMP_DISTANCE = 30, LUMBER_CAMP_ACTOR_AREA = 4, LUMBER_CAMP_SPACING = 4, LUMBERJACK_COUNT = 4, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 1024, PREDATOR_DISTANCE = 46, HERDABLE_STARTING_COUNT_FOUR.
>
> Actor areas that are taken: 1045 (HUNTABLE_B), 1210 (OYSTERS), 1211 (OYSTERS), 1500 (RELIC), 5030 (LUMBER_CAMP), 5031 (VILLAGER), 15030 (PLACEHOLDER_GENERIC), 5032 (LUMBER_CAMP), 5033 (VILLAGER), 15032 (PLACEHOLDER_GENERIC), 5034 (LUMBER_CAMP), 5035 (VILLAGER), 15034 (PLACEHOLDER_GENERIC), 8000 (SEA_ROCKS_A), 8001 (BARRELS), 8002 (PLANT_SHRUB).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 369:
```rms
  create_terrain BASE_BLEND_A
  {
    base_terrain HILL_TERRAIN
    number_of_tiles (256 * MAPSCALE_SIDE)
    number_of_clumps (128 * MAPSCALE_SIDE)
    height_limits 10 11
    terrain_mask 1
  }

  create_terrain BASE_BLEND_B
  {
    base_terrain HILL_TERRAIN
    number_of_tiles (256 * MAPSCALE_SIDE)
    number_of_clumps (128 * MAPSCALE_SIDE)
    height_limits 8 11
    terrain_mask 1
  }

  create_terrain BASE_BLEND_A
  {
    base_terrain HILL_TERRAIN
    number_of_tiles (256 * MAPSCALE_SIDE)
    number_of_clumps (128 * MAPSCALE_SIDE)
    height_limits 6 11
    terrain_mask 1
  }

  create_terrain BASE_BLEND_B
  {
    base_terrain HILL_TERRAIN
    number_of_tiles (256 * MAPSCALE_SIDE)
    number_of_clumps (128 * MAPSCALE_SIDE)
    height_limits 6 11
    terrain_mask 1
  }

  create_terrain SPAWN_TERRAIN
  {
    base_terrain BASE_TERRAIN
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups
    height_limits 0 6
  }

  create_terrain SPAWN_TERRAIN
  {
    base_terrain HILL_TERRAIN
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups
    height_limits 3 3
    terrain_mask 1
  }
```

---

### 173

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want hunting out in the field, for whoever gets there first.
>
> The script has 18,576 characters in 681 lines. What stands where:
> 1-13 before the first section: 0 blocks, 0 `if`
> 14-20 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 21-75 <LAND_GENERATION>: 6 blocks, 0 `if`
> 76-86 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 87-270 <TERRAIN_GENERATION>: 54 blocks, 0 `if`
> 271-681 <OBJECTS_GENERATION>: 23 blocks, 3 `if`
>   273-276 create_object TOWN_CENTER for every player
>   278-284 create_object VILLAGER for every player
>   286-292 create_object SCOUT for every player
>   294-316 if REGICIDE: KING, VILLAGER, CASTLE
>   318-320 if EMPIRE_WARS
>   323-337 create_object DLC_ORANGEBUSH for every player
>   340-355 create_object GOLD for every player
>   358-374 create_object GOLD for every player
>   377-392 create_object STONE for every player
>   394 if DEATH_MATCH
>   395 elseif DEFEND_WONDER
>   396 else
>     399-409 create_object DLC_GOAT for every player
>     410-416 create_object DLC_GOAT for every player
>     418-427 create_object BOAR for every player
>     430-450 create_object DLC_GOAT for every player
>     452-480 create_object DLC_OSTRICH for every player
>   482 endif of DEATH_MATCH
>   484-509 create_object RELIC
>   512-516 create_object SHORE_FISH
>   517-522 create_object FISH_PERCH
>   523-528 create_object FISH_PERCH
>   531-561 create_object GOLD
>   564-598 create_object STONE
>   600 if DEATH_MATCH
>   601 elseif DEFEND_WONDER
>   602 else
>     604-624 if TINY_MAP / else: DLC_GOAT, BOAR
>     627-641 create_object WOLF
>     644-652 create_object DLC_ACACIATREE for every player
>     653-661 create_object DLC_ACACIATREE for every player
>     664-673 create_object DLC_DRAGONTREE
>   674 endif of DEATH_MATCH
>   677-681 create_object FALCON
>
> Names that exist: PLACEHOLDER_2 = 69, PLACEHOLDER_1 = 68, FALCON = 1056, WET_GRAVEL = 81, MUD = 76, UNDERBRUSH_LEAVES = 71, GRAVEL = 70.
>
> Actor areas that are taken: 11 (DLC_ORANGEBUSH), 12 (GOLD), 6 (DLC_GOAT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 603:
```rms
/* extra animals  */
create_object DLC_OSTRICH {
  number_of_groups 9320
  number_of_objects 3
  set_gaia_object_only
  temp_min_distance_group_placement 60
  min_distance_to_players 50
  set_circular_placement
  avoid_forest_zone 2
}
```

---

### 174

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make this fit for every map size.
>
> The script has 187,364 characters in 6,542 lines. What stands where:
> 1-1893 before the first section: 0 blocks, 75 `if`
> 1894-2190 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2191-2277 <LAND_GENERATION>: 3 blocks, 0 `if`
>   2192 base_terrain BASE_TERRAIN
>   2193 enable_waves 0
>   2195-2240 create_land
>   2242-2265 create_player_lands
>   2267-2276 create_player_lands
> 2278-2308 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2309-2683 <TERRAIN_GENERATION>: 32 blocks, 1 `if`
> 2684-2704 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 2705-6542 <OBJECTS_GENERATION>: 133 blocks, 56 `if`
>
> Names that exist: BETWEEN_BORDER = 83, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D.
>
> Actor areas that are taken: 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_WATER_ON), 501 (PH_GENERIC_ON), 101 (RELIC).
>
> Lines 2267 to 2276:
> ```rms
> create_player_lands
>   {
>     terrain_type BETWEEN_BORDER
>     number_of_tiles 984
>     base_size 13
>     clumping_factor 15
>     land_id 500
>     zone 30
>       circle_radius 35 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2267 to 2276:
```rms
  create_player_lands
  {
    terrain_type BETWEEN_BORDER
    number_of_tiles 984
    base_size 13
    clumping_factor 15
    land_id 500
    zone 30

    if TINY_MAP
      circle_radius 34 1
    elseif SMALL_MAP
      circle_radius 34 1
    elseif MEDIUM_MAP
      circle_radius 35 2
    elseif LARGE_MAP
      circle_radius 37 3
    elseif HUGE_MAP
      circle_radius 38 4
    elseif GIGANTIC_MAP
      circle_radius 39 5
    elseif LUDIKRIS_MAP
      circle_radius 36 6
    endif
  }
```

---

### 175

> **They ask:** Every builder needs a little wood at hand. Add single trees. I think of this: oaktree: 2 for every player, at least 4 tiles from the players; oaktree: 3 for every player, at least 6 tiles from the players; oaktree: 2 for every player, at least 11 tiles from the players; oaktree: 2 for every player, at least 11 tiles from the players.
>
> > *[Map of 14,920 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object DEER`, put this in:

```rms
/* personal stragglers */
create_object OAKTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  set_circular_placement
  min_distance_group_placement 1
}
create_object OAKTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
  min_distance_group_placement 1
}

create_object OAKTREE {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 11
  max_distance_to_players 21
  set_circular_placement
  min_distance_group_placement 1
}

create_object OAKTREE {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 11
  max_distance_to_players 21
  set_circular_placement
  min_distance_group_placement 1
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 176

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Put game into the open country. I think of this: deer, as many as find room, at least 31 tiles from the players; boar, as many as find room, at least 40 tiles from the players.
>
> The script has 35,090 characters in 699 lines. What stands where:
> 1-14 before the first section: 0 blocks, 1 `if`
> 15-21 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 22-46 <LAND_GENERATION>: 1 blocks, 2 `if`
> 47-371 <TERRAIN_GENERATION>: 217 blocks, 2 `if`
> 372-699 <OBJECTS_GENERATION>: 22 blocks, 2 `if`
>   374-377 create_object TOWN_CENTER for every player
>   379-385 create_object VILLAGER for every player
>   387-393 create_object SCOUT for every player
>   395-417 if REGICIDE: KING, VILLAGER, CASTLE
>   420-446 create_object RELIC
>   449-471 if DEATH_MATCH / DEFEND_WONDER / EMPIRE_WARS / else: OAKTREE
>   474-486 create_object FORAGE for every player
>   489-501 create_object GOLD for every player
>   504-517 create_object GOLD for every player
>   520-532 create_object STONE for every player
>   535-547 create_object STONE for every player
>   549-559 create_object SHEEP for every player
>   560-571 create_object SHEEP for every player
>   573-584 create_object DEER for every player
>   586-595 create_object BOAR for every player
>   597-616 create_object WOLF for every player
>   620-631 create_object FORAGE
>   634-645 create_object GOLD
>   648-659 create_object STONE
>   662-669 create_object SHEEP
>   671-680 create_object WOLF
>   682-686 create_object SHORE_FISH
>   688-693 create_object FISH
>   696-699 create_object HAWK
>
> Names that exist: SPECIAL_CENTER, OAK_BUSH_FOREST = 20, UNDERBRUSH = 71, CLEARINGS_AND_PONDS, YES_CLEARINGS, NO_CLEARINGS.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 669:
```rms
create_object DEER {
  number_of_groups 9320
  number_of_objects 3
  group_variance 2
  set_gaia_object_only
  min_distance_group_placement 4
  temp_min_distance_group_placement 25
  min_distance_to_players 31
  set_circular_placement
}
create_object BOAR {
  number_of_groups 9320
  set_gaia_object_only
  min_distance_group_placement 4
  temp_min_distance_group_placement 49
  min_distance_to_players 40
  set_circular_placement
}
```

---

### 177

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground. I think of this: patch1, 100 percent in 100 clumps.
>
> The script has 15,640 characters in 776 lines. What stands where:
> 2-28 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 29-38 <LAND_GENERATION>: 1 blocks, 0 `if`
> 39-53 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 54-119 <TERRAIN_GENERATION>: 8 blocks, 0 `if`
>   55-61 create_terrain WOODS1
>   62-67 create_terrain GROUND
>   68-76 create_terrain WOODS1
>   77-85 create_terrain WOODS2
>   86-92 create_terrain PATCH1
>   93-99 create_terrain PATCH2
>   100-109 create_terrain BEACH
>   110-116 create_terrain WATER
>   116 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 120-776 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: PATCH1 = 6, ROCKS = 40, PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 54:
```rms
create_terrain PATCH1
{
  base_terrain ROCKS
  land_percent 100
  number_of_clumps 100
  height_limits 7 7
}
```

---

### 178

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the land some height.
>
> The script has 18,054 characters in 901 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-65 <LAND_GENERATION>: 3 blocks, 0 `if`
> 66-213 <TERRAIN_GENERATION>: 19 blocks, 1 `if`
> 214-892 <OBJECTS_GENERATION>: 21 blocks, 29 `if`
> 893-901 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PALM__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 64:
```rms
<ELEVATION_GENERATION>
create_elevation 5 {
  base_terrain GRASS3
  number_of_tiles 555
  number_of_clumps 15
  set_scale_by_size
  set_scale_by_groups
}
```

---

### 179

> **They ask:** The ground looks painted with one brush. Mix it.
>
> > *[Map of 11,695 characters, whole in the lesson itself.]*

**Vitruvius:** Right below the line `<TERRAIN_GENERATION>`, put this in:

```rms
create_terrain DIRT
{
  base_terrain DIRT2
  land_percent 100
  number_of_clumps 1000
  spacing_to_other_terrain_types 1
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. I have read it, not played it.

---

### 180

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There should be mines outside the towns, for the later game.
>
> The script has 34,888 characters in 746 lines. What stands where:
> 40-502 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 503-512 <LAND_GENERATION>: 5 blocks, 0 `if`
> 513-531 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 532-566 <TERRAIN_GENERATION>: 12 blocks, 1 `if`
> 567-574 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 575-746 <OBJECTS_GENERATION>: 70 blocks, 10 `if`
>   ... more ...
>   588 create_object SHORE_FISH
>   589 create_object SHORE_FISH
>   590 create_object SHORE_FISH
>   591 create_object SHORE_FISH
>   592 create_object DLC_BOXTURTLE
>   593 create_object SALMON
>   594 create_object DORADO
>   595 create_object MARLIN1
>   596 create_object GREAT_FISH_MARLIN
>   597 create_object SNAPPER
>   598 create_object FISH
>   602-603 create_object 有好果子吃 for every player
>   605-606 create_object GOLD for every player
>   608-609 create_object STONE for every player
>   611-612 create_object 有好果子吃 for every player
>   614-615 create_object GOLD for every player
>   617-618 create_object STONE for every player
>   620 create_object 有好果子吃
>   622 create_object GOLD
>   624 create_object STONE
>   626 create_object 有好果子吃
>   628 create_object 有好果子吃
>   632-644 if 解放生产力: RELIC
>   646 create_object RELIC
>   647 create_object RELIC
>   648 create_object RELIC
>   651 create_object 看看鸟
>   654 create_object 家禽甲 for every player
>   655 create_object 家禽甲 for every player
>   656 create_object 家禽甲 for every player
>   657 create_object 家禽甲
>   658 create_object 家禽甲
>   659 create_object 家禽乙
>   660 create_object 家禽乙
>   661 create_object 家禽乙
>   662 create_object 家禽丙
>   663 create_object 家禽丙
>   664 create_object 牲畜甲 for every player
>   665 create_object 牲畜甲 for every player
>   666 create_object 牲畜甲
>   667 create_object 牲畜甲
>   668 create_object 牲畜乙 for every player
>   669 create_object 牲畜乙 for every player
>   670 create_object 牲畜乙
>   671 create_object 牲畜乙
>   ... more ...
>
> Names that exist: 亲马, 牛子, 草泥马, 兔崽子, 唧唧, 吃牛牛, 林间森林装饰 = 110, 主题森林装饰 = 21, 层林尽染, 吃草泥马, 群居野马, 大楚兴, 吃兔, 吃鸡, 小块地情趣物品 = 710, 大块地情趣物品 = 859.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 629:
```rms
create_object GOLD { resource_delta rnd(-799,1700) number_of_objects 6 number_of_groups 1 set_gaia_object_only set_tight_grouping min_distance_group_placement 5 set_scaling_to_map_size temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }

create_object GOLD { resource_delta rnd(-799,4200) number_of_objects 5 number_of_groups 1 set_gaia_object_only set_tight_grouping min_distance_group_placement 5 set_scaling_to_map_size temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }

create_object GOLD { resource_delta rnd(-799,9200) number_of_objects 4 number_of_groups 1 set_gaia_object_only set_tight_grouping min_distance_group_placement 5 set_scaling_to_map_size temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }

create_object STONE { resource_delta rnd(-349,2150) number_of_objects 6 number_of_groups 1 set_gaia_object_only set_tight_grouping min_distance_group_placement 5 set_scaling_to_map_size temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }

create_object STONE { resource_delta rnd(-349,4650) number_of_objects 5 number_of_groups 1 set_gaia_object_only set_tight_grouping min_distance_group_placement 5 set_scaling_to_map_size temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }

create_object STONE { resource_delta rnd(-349,9650) number_of_objects 4 number_of_groups 1 set_gaia_object_only set_tight_grouping min_distance_group_placement 5 set_scaling_to_map_size temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
```

---

### 181

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground. I think of this: divider terrain, 100 percent in 512 clumps; divider terrain, 100 percent in 512 clumps; divider terrain, 100 percent in 512 clumps; divider terrain, 100 percent in 512 clumps; divider terrain, 100 percent in 512 clumps.
>
> The script has 43,329 characters in 1,321 lines. What stands where:
> 1-81 before the first section: 0 blocks, 2 `if`
> 82-101 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 102-211 <LAND_GENERATION>: 4 blocks, 1 `if`
> 212-249 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 250-253 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 254-460 <TERRAIN_GENERATION>: 23 blocks, 0 `if`
>   255 #include_drs includes/colour.inc
>   256 color_correction COLOUR_MOOD
>   258-265 create_terrain DIVIDER_TERRAIN
>   267-274 create_terrain BASE_TERRAIN
>   276-284 create_terrain SPAWN_TERRAIN
>   286-293 create_terrain ELEVATION_FOREST
>   295-302 create_terrain BASE_FOREST
>   304-311 create_terrain ELEVATION_TERRAIN_BLEND_A
>   313-320 create_terrain ELEVATION_TERRAIN_BLEND_B
>   322-330 create_terrain SPAWN_TERRAIN_BLEND_A
>   332-341 create_terrain SPAWN_TERRAIN_BLEND_B
>   343-350 create_terrain BASE_BLEND_A
>   352-359 create_terrain BASE_BLEND_B
>   361-368 create_terrain BASE_BLEND_C
>   370 if COLLAPSE
>     371-377 create_terrain DIVIDER_TERRAIN
>     379-385 create_terrain DIVIDER_TERRAIN
>     387-393 create_terrain DIVIDER_TERRAIN
>     395-401 create_terrain DIVIDER_TERRAIN
>     403-409 create_terrain DIVIDER_TERRAIN
>     411-417 create_terrain DIVIDER_TERRAIN
>     420-426 create_terrain DIVIDER_TERRAIN
>     428-434 create_terrain DIVIDER_TERRAIN
>     436-442 create_terrain DIVIDER_TERRAIN
>     444-450 create_terrain DIVIDER_TERRAIN
>   451 endif of COLLAPSE
>   453-459 create_terrain BASE_FOREST_VARIATION
> 461-1321 <OBJECTS_GENERATION>: 18 blocks, 5 `if`
>
> Names that exist: DIVIDER_TERRAIN = 104, BASE_FOREST = 10, AESTHETICS, EMPIRE_WARS_STONE_MINERS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_EDGE_DISTANCE = 2, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_DISTANCE = 10, LUREABLE_GROUPS = 1, HUNTABLE_DISTANCE = 10, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 3, HERDABLE_GROUPS = 0.
>
> Actor areas that are taken: 8000 (PAGODA_A), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1060 (FURBEARER_B), 1061 (FURBEARER_B), 8001 (SKELETON), 8002 (GRAVE), 8003 (RUGS), 8004 (PLANT_SHRUB).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 418:
```rms
    create_terrain DIVIDER_TERRAIN
    {
      base_terrain BASE_FOREST
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
    }

    create_terrain DIVIDER_TERRAIN
    {
      base_terrain BASE_FOREST
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
    }

    create_terrain DIVIDER_TERRAIN
    {
      base_terrain BASE_FOREST
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
    }

    create_terrain DIVIDER_TERRAIN
    {
      base_terrain BASE_FOREST
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
    }

    create_terrain DIVIDER_TERRAIN
    {
      base_terrain BASE_FOREST
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
    }

    create_terrain DIVIDER_TERRAIN
    {
      base_terrain BASE_FOREST
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
    }
```

---

### 182

> **They ask:** It is too safe out there. Add wild beasts. I think of this: jaguar: 2. Give me the whole map.
>
> > *[Map of 8,612 characters, whole in the lesson itself.]*

**Vitruvius:** > *[Map of 8,756 characters, whole in the lesson itself.]*

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map. The rest is as it was. I have read it, not played it.

---

### 183

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_object PH_GENERIC_OFF`. Make this fit for every map size.
>
> The script has 192,273 characters in 6,614 lines. What stands where:
> 1-1886 before the first section: 0 blocks, 75 `if`
> 1887-2207 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2208-2286 <LAND_GENERATION>: 4 blocks, 0 `if`
> 2287-2317 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2318-2621 <TERRAIN_GENERATION>: 32 blocks, 1 `if`
> 2622-2632 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2633-6614 <OBJECTS_GENERATION>: 129 blocks, 59 `if`
>   2634 if TERRAIN_DEBUGGING
>   2635 else
>     2636 if PRELIMINARIES
>       2637-2660 create_object PH_GENERIC_OFF
>       2662-2693 if ENABLE_EDGE: PH_GENERIC_OFF
>       2695-2724 if SAFE_LUREABLE: PH_GENERIC_OFF
>       2726-2734 create_object PH_GENERIC_OFF
>       2736-2744 create_object PH_GENERIC_OFF
>       2746 if COLLAPSE
>         2747-2756 create_object PH_GENERIC_OFF for every player
>         2758-2767 create_object PH_GENERIC_OFF for every player
>         2769-2778 create_object PH_GENERIC_OFF for every player
>         2780-2789 create_object PH_GENERIC_OFF for every player
>         2791-2800 create_object PH_GENERIC_OFF for every player
>         2802-2811 create_object PH_GENERIC_OFF for every player
>         2813-2822 create_object PH_GENERIC_OFF for every player
>         2824-2833 create_object PH_GENERIC_OFF for every player
>         2835-2844 create_object PH_GENERIC_OFF for every player
>         2846-2855 create_object PH_GENERIC_OFF for every player
>         2857-2866 create_object PH_GENERIC_OFF for every player
>         2868-2877 create_object PH_GENERIC_OFF for every player
>         2879-2888 create_object PH_GENERIC_OFF for every player
>         2890-2899 create_object PH_GENERIC_OFF for every player
>         2901-2910 create_object PH_GENERIC_OFF for every player
>         2912-2921 create_object PH_GENERIC_OFF for every player
>         2923-2932 create_object PH_GENERIC_OFF for every player
>         2934-2943 create_object PH_GENERIC_OFF for every player
>         2945-2954 create_object PH_GENERIC_OFF for every player
>         2956-2965 create_object PH_GENERIC_OFF for every player
>         2967-2976 create_object PH_GENERIC_OFF for every player
>         2978-2987 create_object PH_GENERIC_OFF for every player
>         2989-2998 create_object PH_GENERIC_OFF for every player
>         3000-3009 create_object PH_GENERIC_OFF for every player
>         3011-3020 create_object PH_GENERIC_OFF for every player
>         3022-3031 create_object PH_GENERIC_OFF for every player
>         3033-3042 create_object PH_GENERIC_OFF for every player
>         3044-3053 create_object PH_GENERIC_OFF for every player
>         3055-3064 create_object PH_GENERIC_OFF for every player
>         3066-3075 create_object PH_GENERIC_OFF for every player
>         3077-3086 create_object PH_GENERIC_OFF for every player
>         3088-3097 create_object PH_GENERIC_OFF for every player
>         3099-3108 create_object PH_GENERIC_OFF for every player
>         3110-3119 create_object PH_GENERIC_OFF for every player
>         3121-3130 create_object PH_GENERIC_OFF for every player
>         3132-3141 create_object PH_GENERIC_OFF for every player
>   ... more ...
>
> Names that exist: PH_GENERIC_OFF = 649, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D.
>
> Actor areas that are taken: 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (NUBIAN_PYRAMID), 501 (RUG), 502 (CACTUS), 503 (ANIMAL_SKELETON), 101 (RELIC).
>
> Lines 2736 to 2744:
> ```rms
> create_object PH_GENERIC_OFF /* Edge Avoidance - AAMF */
>       {
>         min_distance_to_players 0
>         max_distance_to_players 0
>         place_on_specific_land_id 420
>
>         actor_area 8000
>           actor_area_radius 81
>       }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2736 to 2744:
```rms
      create_object PH_GENERIC_OFF /* Edge Avoidance - AAMF */
      {
        min_distance_to_players 0
        max_distance_to_players 0
        place_on_specific_land_id 420

        actor_area 8000

        if TINY_MAP
          actor_area_radius 57
        elseif SMALL_MAP
          actor_area_radius 69
        elseif MEDIUM_MAP
          actor_area_radius 81
        elseif LARGE_MAP
          actor_area_radius 97
        elseif HUGE_MAP
          actor_area_radius 107
        elseif GIGANTIC_MAP
          actor_area_radius 117
        elseif LUDIKRIS_MAP
          actor_area_radius 237
        endif
      }
```

---

### 184

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_terrain WATER`. We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 15,342 characters in 757 lines. What stands where:
> 2-9 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 10-31 <LAND_GENERATION>: 2 blocks, 0 `if`
> 32-41 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 42-86 <TERRAIN_GENERATION>: 5 blocks, 1 `if`
>   43-49 create_terrain WATER
>   50-58 create_terrain JUNGLE
>   59-65 create_terrain LAVA
>   66-73 create_terrain JUNGLE
>   74-79 create_terrain MED_WATER
>   79 #define STANDARD_RESOURCES
>   80-82 if TINY_MAP / SMALL_MAP
>   83 #define TEAM_RANDOM
> 87-757 <OBJECTS_GENERATION>: 25 blocks, 28 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 43 to 49:
> ```rms
> create_terrain WATER
> {
>   base_terrain GRASS2
>   land_percent 100
>     spacing_to_other_terrain_types 36
>
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 43 to 49:
```rms
create_terrain WATER
{
  base_terrain GRASS2
  land_percent 100
if TINY_MAP
    spacing_to_other_terrain_types 22
elseif SMALL_MAP
    spacing_to_other_terrain_types 29
elseif MEDIUM_MAP
    spacing_to_other_terrain_types 36
elseif LARGE_MAP
    spacing_to_other_terrain_types 43
elseif HUGE_MAP
    spacing_to_other_terrain_types 56
elseif GIGANTIC_MAP
    spacing_to_other_terrain_types 64
endif

}
```

---

### 185

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add fish, please.
>
> The script has 18,685 characters in 685 lines. What stands where:
> 1-13 before the first section: 0 blocks, 0 `if`
> 14-20 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 21-75 <LAND_GENERATION>: 6 blocks, 0 `if`
> 76-86 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 87-270 <TERRAIN_GENERATION>: 54 blocks, 0 `if`
> 271-685 <OBJECTS_GENERATION>: 23 blocks, 3 `if`
>   273-276 create_object TOWN_CENTER for every player
>   278-284 create_object VILLAGER for every player
>   286-292 create_object SCOUT for every player
>   294-316 if REGICIDE: KING, VILLAGER, CASTLE
>   318-320 if EMPIRE_WARS
>   323-337 create_object DLC_ORANGEBUSH for every player
>   340-355 create_object GOLD for every player
>   358-374 create_object GOLD for every player
>   377-392 create_object STONE for every player
>   394 if DEATH_MATCH
>   395 elseif DEFEND_WONDER
>   396 else
>     399-409 create_object DLC_GOAT for every player
>     410-416 create_object DLC_GOAT for every player
>     418-427 create_object BOAR for every player
>     430-450 create_object DLC_GOAT for every player
>     452-480 create_object DLC_OSTRICH for every player
>   482 endif of DEATH_MATCH
>   484-509 create_object RELIC
>   511-516 create_object FISH_PERCH
>   517-522 create_object FISH_PERCH
>   525-555 create_object GOLD
>   558-592 create_object STONE
>   594 if DEATH_MATCH
>   595 elseif DEFEND_WONDER
>   596 else
>     599-607 create_object DLC_OSTRICH
>     608-628 if TINY_MAP / else: DLC_GOAT, BOAR
>     631-645 create_object WOLF
>     648-656 create_object DLC_ACACIATREE for every player
>     657-665 create_object DLC_ACACIATREE for every player
>     668-677 create_object DLC_DRAGONTREE
>   678 endif of DEATH_MATCH
>   681-685 create_object FALCON
>
> Names that exist: PLACEHOLDER_2 = 69, PLACEHOLDER_1 = 68, FALCON = 1056, WET_GRAVEL = 81, MUD = 76, UNDERBRUSH_LEAVES = 71, GRAVEL = 70.
>
> Actor areas that are taken: 11 (DLC_ORANGEBUSH), 12 (GOLD), 6 (DLC_GOAT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 510:
```rms
/* fish */
create_object SHORE_FISH {
  number_of_objects 9320
  set_gaia_object_only
  temp_min_distance_group_placement 6
}
```

---

### 186

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Connect the players.
>
> The script has 187,745 characters in 11,979 lines. What stands where:
> 1-43 before the first section: 0 blocks, 0 `if`
> 44-87 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 88-11119 <LAND_GENERATION>: 1574 blocks, 0 `if`
> 11120-11128 <ELEVATION_GENERATION>: 5 blocks, 0 `if`
> 11129-11285 <TERRAIN_GENERATION>: 138 blocks, 0 `if`
> 11286-11979 <OBJECTS_GENERATION>: 39 blocks, 12 `if`
>
> Names that exist: WET_GRAVEL = 81, GRAVEL_DEFAULT = 70, FRONT_GOLD, FRONT_FORAGE, EQUALITY_C, EQUALITY_B, EQUALITY_A, GRASS_PATCH_GREEN = 301, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123.
>
> Actor areas that are taken: 6013 (PH_NEUTRAL_OFF), 6022 (PH_NEUTRAL_OFF), 6040 (PH_NEUTRAL_OFF), 5100 (PH_NEUTRAL_OFF), 5101 (PH_NEUTRAL_OFF), 5103 (PH_NEUTRAL_OFF), 5104 (PH_NEUTRAL_OFF), 20 (PH_NEUTRAL_OFF), 1113 (HERDABLE_A), 21 (HERDABLE_B), 30 (BOAR), 2 (PH_PLAYER_OFF), 11 (S_STRAGGLER), 1300 (HOUSE), 87 (GOLD), 88 (GOLD).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 11283:
```rms
<CONNECTION_GENERATION>

create_connect_all_players_land {
replace_terrain BEACH DLC_WETBEACH

terrain_size GRAVEL_DEFAULT 960 0
terrain_size DLC_DESERTGRAVEL 960 0
terrain_size WET_GRAVEL 960 0
}
```

---

### 187

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add relics, please. I think of this: relic for every player.
>
> The script has 15,650 characters in 690 lines. What stands where:
> 1-13 before the first section: 0 blocks, 0 `if`
> 14-19 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 20-50 <LAND_GENERATION>: 2 blocks, 0 `if`
> 51-211 <TERRAIN_GENERATION>: 23 blocks, 0 `if`
> 212-269 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 270-690 <OBJECTS_GENERATION>: 28 blocks, 1 `if`
>   274-277 create_object TOWN_CENTER for every player
>   279-285 create_object VILLAGER for every player
>   287-293 create_object SCOUT for every player
>   295-317 if REGICIDE: KING, VILLAGER, CASTLE
>   320-326 create_object PLANT for every player
>   328-334 create_object DORADO
>   335-341 create_object SNAPPER
>   342-348 create_object SALMON
>   349-355 create_object DORADO
>   356-362 create_object MARLIN1
>   363-369 create_object DORADO
>   373-384 create_object DLC_ORANGEBUSH for every player
>   387-395 create_object DLC_RAINTREE for every player
>   396-404 create_object DLC_RAINTREE for every player
>   407-419 create_object GOLD for every player
>   422-440 create_object GOLD for every player
>   443-461 create_object GOLD for every player
>   464-476 create_object STONE for every player
>   479-497 create_object STONE for every player
>   500-508 create_object TURKEY for every player
>   509-533 create_object DLC_GOOSE for every player
>   535-563 create_object DEER for every player
>   565-573 create_object DLC_RHINO for every player
>   576-605 create_object GOLD
>   608-635 create_object STONE
>   637-655 create_object DLC_TIGER for every player
>   658-671 create_object DLC_TIGER
>   674-684 create_object DLC_RAINTREE
>   687-690 create_object MACAW
>
> Names that exist: BEACH_WET = 80, UNDERBRUSH_LEAVES = 71, UNDERBRUSH_JUNGLE = 77, GRASS_JUNGLE = 83, GRAVEL_DESERT = 102, GRAVEL_DRY = 70, GRAVEL_WET = 81, BEACH_DRY = 79, GRASS_CLIFFS = 16.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 370:
```rms
create_object RELIC {
  max_distance_to_other_zones 2
  avoid_forest_zone 2
  min_distance_group_placement 1
  set_place_for_every_player
  set_gaia_object_only
  terrain_to_place_on BEACH_WET
  find_closest
}
```

---

### 188

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want steep rock that armies must walk around.
>
> The script has 16,626 characters in 825 lines. What stands where:
> 5-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-48 <LAND_GENERATION>: 2 blocks, 1 `if`
> 49-179 <TERRAIN_GENERATION>: 0 blocks, 6 `if`
> 180-809 <OBJECTS_GENERATION>: 25 blocks, 22 `if`
> 810-825 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: DESERT_MAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 825:
```rms
<CLIFF_GENERATION>
min_number_of_cliffs 10
max_number_of_cliffs 15
min_length_of_cliff  3
max_length_of_cliff  10
```

---

### 189

> **They ask:** Add loose trees. I think of this: palmtree: 3 for every player, at least 6 tiles from the players.
>
> > *[Map of 9,985 characters, whole in the lesson itself.]*

**Vitruvius:** After the second block `create_object DEER`, put this in:

```rms
create_object PALMTREE
{
    number_of_objects             3
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players       6
   max_distance_to_players       8
    min_distance_group_placement  2
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 190

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little gold or stone at home. Help them, all alike. I think of this: stone: 3 groups of 3 for every player, at least 16 tiles from the players.
>
> The script has 27,408 characters in 1,015 lines. What stands where:
> 1-32 before the first section: 0 blocks, 0 `if`
> 33-51 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 52-77 <LAND_GENERATION>: 2 blocks, 0 `if`
> 78-104 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 105-181 <TERRAIN_GENERATION>: 51 blocks, 0 `if`
> 182-1015 <OBJECTS_GENERATION>: 69 blocks, 3 `if`
>   ... more ...
>   582 endif of EMPIRE_WARS
>   585 if EMPIRE_WARS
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
>   711-739 if EMPIRE_WARS / else: DLC_GOAT, DLC_IBEX
>   742-755 create_object REED_TREE
>   757-765 create_object CRATER
>   768-782 create_object RELIC
>   783-793 create_object TENT_A
>   794-802 create_object TENT_B
>   803-811 create_object TENT_C
>   812-820 create_object TENT_D
>   821-829 create_object TENT_E
>   831-839 create_object LIGHT_CAVALRY
>   840-848 create_object LIGHT_CAVALRY
>   849-857 create_object CAVALRY_ARCHER
>   858-866 create_object EASTERN_SWORDSMAN
>   867-875 create_object ARCHER
>   876-884 create_object EASTERN_SWORDSMAN
>   885-892 create_object ARCHER
>   893-901 create_object EASTERN_SWORDSMAN
>   902-910 create_object ARCHER
>   913-955 create_object GOLD
>   957-999 create_object STONE
>   1001-1010 create_object DLC_WILD_CAMEL
>   1012-1015 create_object DLC_VULTURE
>
> Names that exist: MULE_CART = 1808, DRY_BUSH = 1365, REED_TREE = 1350, LUMBER = 1320, OX_WAGON = 1273, TENT_E = 1101, TENT_D = 1100, TENT_C = 1099, TENT_B = 1098, TENT_A = 1097, CAMEL_SCOUT = 897, EASTERN_SWORDSMAN = 894, SEAGULLS = 303, BLOCKER = 1776, ONGRID_PLACEHOLDER_2 = 1613, ON_GRID = 1291.
>
> Actor areas that are taken: 61 (GOLD), 12 (GOLD), 10 (MINING_CAMP), 171 (VILLAGER), 80 (BLACKSMITH), 51 (BARRACKS), 1 (VILLAGER), 2 (MULE_CART), 3 (CAMEL_SCOUT), 4 (DLC_GOAT), 5 (DLC_GOAT), 606 (CRATER), 6666 (RELIC), 6667 (TENT_A), 66 (GOLD), 67 (STONE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 709:
```rms
/* 3+3+3 player stone */
create_object STONE
{
  number_of_objects 3
  number_of_groups 3
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  find_closest
  avoid_actor_area 6015
  max_distance_to_other_zones 4
  actor_area 62
  actor_area_radius 12
  avoid_actor_area 12
  avoid_actor_area 13
  avoid_actor_area 14
  avoid_actor_area 61
  temp_min_distance_group_placement 14
  min_distance_group_placement 6
}
```

---

[Next page](grow_v1_10.md)
