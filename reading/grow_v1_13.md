# For the next class: a finished map grows, piece by piece, page 13 of 34

### 258

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground more varied. I think of this: base terrain, 100 percent in 512 clumps; base terrain, 100 percent in 512 clumps; base terrain, 100 percent in 512 clumps; base terrain, 100 percent in 512 clumps; base terrain, 100 percent in 512 clumps.
>
> The script has 79,840 characters in 2,819 lines. What stands where:
> 1-309 before the first section: 0 blocks, 3 `if`
> 310-332 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 333-1001 <LAND_GENERATION>: 8 blocks, 5 `if`
> 1002-1011 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1012-1015 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 1016-1797 <TERRAIN_GENERATION>: 73 blocks, 2 `if`
>   ... more ...
>   1289-1297 create_terrain WATER_SHALLOW
>   1299-1307 create_terrain WATER_SHALLOW
>   1309-1315 create_terrain WATER_DEEP
>   1317-1325 create_terrain WATER_SHALLOW
>   1327-1335 create_terrain WATER_MEDIUM
>   1337-1346 create_terrain SHALLOWS
>   1348-1357 create_terrain SHALLOWS
>   1359-1368 create_terrain SHALLOWS
>   1370-1378 create_terrain BASE_FOREST_EDGE
>   1380-1387 create_terrain BASE_FOREST
>   1389-1395 create_terrain BASE_FOREST_VARIATION_A
>   1397-1403 create_terrain BASE_FOREST_VARIATION_B
>   1405-1411 create_terrain BASE_FOREST
>   1413-1417 if NEARCTIC_TEMPERATE / PALAEARCTIC_EUROPE_TAIGA
>   1419-1459 if COLD_THEME: SNOW_LIGHT, SNOW, ICE
>   1461 if COLLAPSE
>     1462-1469 create_terrain BASE_TERRAIN
>     1471-1478 create_terrain BASE_TERRAIN
>     1480-1487 create_terrain BASE_TERRAIN
>     1489-1496 create_terrain BASE_TERRAIN
>     1498-1505 create_terrain BASE_TERRAIN
>     1507-1514 create_terrain BASE_TERRAIN
>     1517-1524 create_terrain BASE_TERRAIN
>     1526-1533 create_terrain BASE_TERRAIN
>     1535-1542 create_terrain BASE_TERRAIN
>     1544-1551 create_terrain BASE_TERRAIN
>     1553-1560 create_terrain BASE_TERRAIN
>     1562-1569 create_terrain BASE_TERRAIN
>     1571-1578 create_terrain BASE_TERRAIN
>     1580-1587 create_terrain BASE_TERRAIN
>     1589-1596 create_terrain BASE_TERRAIN
>     1598-1605 create_terrain BASE_TERRAIN
>     1607-1614 create_terrain BASE_TERRAIN
>     1616-1623 create_terrain BASE_TERRAIN
>     1625-1632 create_terrain BASE_TERRAIN
>     1634-1641 create_terrain BASE_TERRAIN
>     1643-1650 create_terrain BASE_TERRAIN
>     1652-1659 create_terrain BASE_TERRAIN
>     1661-1668 create_terrain BASE_TERRAIN
>     1670-1677 create_terrain BASE_TERRAIN
>     1679-1686 create_terrain BASE_TERRAIN
>     1688-1695 create_terrain BASE_TERRAIN
>   1696 endif of COLLAPSE
>   1698-1714 create_terrain BASE_BLEND_A
>   1716-1733 create_terrain BASE_BLEND_B
>   ... more ...
> 1798-2819 <OBJECTS_GENERATION>: 25 blocks, 3 `if`
>
> Names that exist: BASE_TERRAIN = 12, BASE_FOREST_VARIATION_A = 21, BASE_FOREST_EDGE = 89, AESTHETICS, EXTRA_STUFF, RELIC_SPACING = 32, RELIC_TYPE_SCATTER, SALTWATER_SPACING = 8, CAPTURE_RANDOM, CAPTURE_ACTOR_AREA_RADIUS = 16, CAPTURE_ZONE_DISTANCE = 8, CAPTURE_DISTANCE = 18, REGICIDE_SAFE, VILLAGER_DISTANCE = 0, RESOURCE_RESTRICTION = 2, RESOURCE_SPACING_FAR = 20.
>
> Actor areas that are taken: 21 (VILLAGER), 40 (HUT_A), 60 (STRAGGLER_SPAWN), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B), 1060 (FURBEARER_B), 1100 (PREDATOR_A).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 1515:
```rms
    create_terrain BASE_TERRAIN
    {
      base_terrain BASE_FOREST_EDGE
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      terrain_mask 1
    }

    create_terrain BASE_TERRAIN
    {
      base_terrain BASE_FOREST_EDGE
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      terrain_mask 1
    }

    create_terrain BASE_TERRAIN
    {
      base_terrain BASE_FOREST_VARIATION_A
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      terrain_mask 1
    }

    create_terrain BASE_TERRAIN
    {
      base_terrain BASE_FOREST_VARIATION_A
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      terrain_mask 1
    }

    create_terrain BASE_TERRAIN
    {
      base_terrain BASE_FOREST_VARIATION_A
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      terrain_mask 1
    }

    create_terrain BASE_TERRAIN
    {
      base_terrain BASE_FOREST_VARIATION_A
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      terrain_mask 1
    }
```

---

### 259

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground prettier with small things. I think of this: orangebush: 2 groups of 6 for every player, at least 7 tiles from the players.
>
> The script has 18,030 characters in 801 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-115 <LAND_GENERATION>: 2 blocks, 7 `if`
> 116-134 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 135-246 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 247-258 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 259-801 <OBJECTS_GENERATION>: 37 blocks, 2 `if`
>   261 #const REED_TREE 1350
>   262-268 create_object REED_TREE
>   271-275 create_object TOWN_CENTER for every player
>   277-283 create_object VILLAGER for every player
>   285-292 create_object SCOUT for every player
>   294-302 if REGICIDE: KING
>   304-306 if EMPIRE_WARS
>   310-322 create_object GOLD for every player
>   325-337 create_object GOLD for every player
>   340-352 create_object GOLD for every player
>   355-367 create_object STONE for every player
>   370-382 create_object STONE for every player
>   386-395 create_object SHEEP for every player
>   396-408 create_object DLC_GOAT for every player
>   410-421 create_object GAZELLE for every player
>   423-435 create_object BOAR for every player
>   437-445 create_object WOLF for every player
>   447-455 create_object PALMTREE for every player
>   457-482 create_object RELIC
>   484-487 create_object DLC_VULTURE
>   489-503 create_object WOLF
>   505-509 create_object FISH
>   510-515 create_object SHORE_FISH
>   518-550 create_object GOLD
>   553-589 create_object STONE
>   591-603 create_object GOLD
>   605-617 create_object STONE
>   620-629 create_object DLC_ACACIATREE
>   630-639 create_object DLC_DEADTREE
>   643-660 create_object DLC_ORANGEBUSH
>   662-677 create_object DLC_GOAT
>   679-696 create_object GAZELLE
>   698-713 create_object BOAR
>   715-730 create_object WOLF
>   734-745 create_object PYRAMID
>   747-756 create_object MOUNTAIN_3
>   758-767 create_object MOUNTAIN_4
>   769-781 create_object DLC_BOULDER_A
>   783-791 create_object SKELETON
>   793-801 create_object CACTUS
>
> Names that exist: REED_TREE = 1350, OASIS_8, OASIS_7, OASIS_6, OASIS_5, OASIS_4, OASIS_3.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 307:
```rms
/* near forage */
create_object DLC_ORANGEBUSH
{
  number_of_objects 6
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  set_circular_placement
  find_closest
  min_distance_group_placement 3
  temp_min_distance_group_placement 6
  place_on_forest_zone
}
```

---

### 260

> **They ask:** It is too safe out there. Add wild beasts. I think of this: jaguar: 2 for every player, at least 30 tiles from the players; jaguar: 1, at least 40 tiles from the players.
>
> > *[Map of 10,524 characters, whole in the lesson itself.]*

**Vitruvius:** After the `endif` of `if GIGANTIC_MAP`, put this in:

```rms
create_object JAGUAR
{
  number_of_objects          2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 12
  min_distance_to_players    30
  max_distance_to_players    40
}

create_object JAGUAR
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

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 261

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_object GOLD`. On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 41,765 characters in 1,420 lines. What stands where:
> 1-668 before the first section: 0 blocks, 44 `if`
> 669-704 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 705-838 <LAND_GENERATION>: 14 blocks, 0 `if`
> 839-843 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 844-998 <TERRAIN_GENERATION>: 16 blocks, 1 `if`
> 999-1070 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 1071-1420 <OBJECTS_GENERATION>: 24 blocks, 2 `if`
>   1075-1084 if REGICIDE: KING
>   1086-1093 create_object VILLAGER for every player
>   1095-1121 if SINGLE_PLAYER_VERSION / else: TRANSPORT_SHIP, FISHING_SHIP
>   1124-1148 create_object RELIC
>   1152-1166 create_object BERRY_TYPE
>   1169-1183 create_object GOLD
>   1186-1201 create_object GOLD
>   1204-1220 create_object GOLD
>   1223-1237 create_object STONE
>   1240-1255 create_object STONE
>   1258-1269 create_object SHEEP_TYPE
>   1271-1282 create_object SHEEP_TYPE
>   1285-1296 create_object DEER_TYPE
>   1298-1307 create_object BOAR_TYPE
>   1311-1322 create_object BERRY_TYPE
>   1324-1338 create_object GOLD
>   1340-1359 create_object STONE
>   1364-1368 create_object PRIMARY_STRAGGLER_TREE_TYPE
>   1369-1373 create_object SECONDARY_STRAGGLER_TREE_TYPE
>   1374-1378 create_object TERTIARY_STRAGGLER_TREE_TYPE
>   1380-1384 create_object PRIMARY_STRAGGLER_TREE_TYPE
>   1387-1392 create_object SHORE_FISH_TYPE
>   1393-1400 create_object DEEP_FISH_TYPE
>   1401-1407 create_object FISH_TYPE
>   1408-1414 create_object SECONDARY_FISH_TYPE
>   1417-1420 create_object BIRD_TYPE
>
> Names that exist: BEACH_ICY = 37, DEEP_FISH_TYPE = 451, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_IS_COW, SHEEP_TYPE = 594, BERRY_TYPE = 59, SAVANNAH_ANIMALS, TROPICAL_ANIMALS, ASIAN_JUNGLE, TEMPERATE_JUNGLE, JUNGLE_ANIMALS.
>
> Actor areas that are taken: 101 (BERRY_TYPE), 102 (GOLD), 103 (GOLD), 104 (GOLD), 105 (STONE), 106 (STONE).
>
> Lines 1324 to 1338:
> ```rms
> create_object GOLD {
>     number_of_groups           9320 number_of_objects          5
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>     min_distance_to_players 30
>   set_circular_placement
>   min_distance_group_placement 4
>     temp_min_distance_group_placement 35
>   avoid_forest_zone 2
>   avoid_actor_area 102
>   avoid_actor_area 103
>   avoid_actor_area 104
>   min_distance_to_map_edge 4
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. `temp_min_distance_group_placement` keeps the groups of one block apart.

Instead of lines 1324 to 1338:
```rms
create_object GOLD {
    number_of_groups           9320
  if TINY_MAP      number_of_objects          4
  elseif SMALL_MAP  number_of_objects          4
  elseif MEDIUM_MAP  number_of_objects          5
  elseif LARGE_MAP  number_of_objects          5
  else        number_of_objects          5
  endif
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
    min_distance_to_players 30
  set_circular_placement
  min_distance_group_placement 4
    temp_min_distance_group_placement 35
  avoid_forest_zone 2
  avoid_actor_area 102
  avoid_actor_area 103
  avoid_actor_area 104
  min_distance_to_map_edge 4
}
```

---

### 262

> **They ask:** Add hunting for each player. I think of this: javelina: 1 for every player, at least 15 tiles from the players; javelina: 1 for every player, at least 15 tiles from the players; deer: 4 for every player, at least 16 tiles from the players.
>
> > *[Map of 4,751 characters, whole in the lesson itself.]*

**Vitruvius:** After the second block `create_object TURKEY`, put this in:

```rms
create_object JAVELINA
{
number_of_objects 1
set_place_for_every_player
set_gaia_object_only
min_distance_to_players 15
max_distance_to_players 19
}

create_object JAVELINA
{
number_of_objects 1
set_place_for_every_player
set_gaia_object_only
min_distance_to_players 15
max_distance_to_players 19
}

create_object DEER
{
number_of_objects 4
set_place_for_every_player
set_gaia_object_only
set_loose_grouping
min_distance_to_players 16
max_distance_to_players 20
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 263

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_player_lands`. On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 111,685 characters in 1,265 lines. What stands where:
> 1-74 before the first section: 0 blocks, 2 `if`
> 75-91 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 92-439 <LAND_GENERATION>: 262 blocks, 1 `if`
>   ... more ...
>   386 create_land
>   387 create_land
>   388 create_land
>   389 create_land
>   390 create_land
>   391 create_land
>   392 create_land
>   393 create_land
>   394 create_land
>   395 create_land
>   396 create_land
>   397 create_land
>   398 create_land
>   399 create_land
>   400 create_land
>   401 create_land
>   402 create_land
>   403 create_land
>   404 create_land
>   405 create_land
>   406 create_land
>   407 create_land
>   408 create_land
>   409 create_land
>   410 create_land
>   411 create_land
>   412 create_land
>   413 create_land
>   414 create_land
>   415 create_land
>   416 create_land
>   417 create_land
>   418 create_land
>   419 create_land
>   420 create_land
>   421 create_land
>   422 create_land
>   423 create_land
>   424 create_land
>   425 create_land
>   426 create_land
>   427 create_land
>   428 create_land
>   429 create_land
>   431-438 create_player_lands
> 440-443 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 444-835 <TERRAIN_GENERATION>: 73 blocks, 13 `if`
> 836-972 <CONNECTION_GENERATION>: 8 blocks, 0 `if`
> 973-1265 <OBJECTS_GENERATION>: 8 blocks, 5 `if`
>
> Names that exist: SPAWN_TERRAIN = 76, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, PREDATOR_GROUPS = 0, LUREABLE_ADDITIONAL_FOREST_DISTANCE = 2, LUREABLE_ADDITIONAL_DISTANCE = 38, LUREABLE_ADDITIONAL_GROUPS = 2, LUREABLE_ADDITIONAL_COUNT = 1, HUNTABLE_DISTANCE = 24, HUNTABLE_SMALL_DISTANCE = 18, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8.
>
> Actor areas that are taken: 1200 (PLACEHOLDER_GENERIC_TILE), 1210 (OYSTERS), 8000 (STUMP), 8001 (PLACEHOLDER_HYBRID_TILE).
>
> Lines 431 to 438:
> ```rms
> create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 0
>     base_size 10
>     set_circular_base
>       circle_radius 35 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 431 to 438:
```rms
  create_player_lands
  {
    terrain_type SPAWN_TERRAIN
    number_of_tiles 0
    base_size 10
    set_circular_base

    if MAPSIZE_MINI
      circle_radius 33 0
    elseif MAPSIZE_TINY
      circle_radius 34 1
    elseif MAPSIZE_SMALL
      circle_radius 34 1
    elseif MAPSIZE_MEDIUM
      circle_radius 35 2
    elseif MAPSIZE_NORMAL
      circle_radius 36 2
    elseif MAPSIZE_LARGE
      circle_radius 37 2
    elseif MAPSIZE_HUGE
      circle_radius 38 2
    elseif MAPSIZE_GIANT
      circle_radius 39 2
    elseif MAPSIZE_MASSIVE
      circle_radius 39 3
    elseif MAPSIZE_ENORMOUS
      circle_radius 39 3
    elseif MAPSIZE_COLOSSAL
      circle_radius 39 3
    elseif MAPSIZE_INCREDIBLE
      circle_radius 39 4
    elseif MAPSIZE_MONSTROUS
      circle_radius 39 4
    elseif MAPSIZE_LUDICROUS
      circle_radius 39 4
    endif
  }
```

---

### 264

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it. I think of this: water, 5 percent in 6 clumps; water, 5 percent in 6 clumps; water, 5 percent in 6 clumps; water, 5 percent in 6 clumps; water, 5 percent in 6 clumps.
>
> The script has 23,161 characters in 1,180 lines. What stands where:
> 4-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-30 <LAND_GENERATION>: 1 blocks, 0 `if`
> 31-132 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
>     36-42 create_terrain MED_WATER
>     44-50 create_terrain MED_WATER
>     52-58 create_terrain DEEP_WATER
>     60-66 create_terrain DEEP_WATER
>     68-74 create_terrain MED_WATER
>     76-82 create_terrain WATER
>     84-92 create_terrain PINE_FOREST
>     94-101 create_terrain GRASS3
>     103-111 create_terrain FOREST
>     113-120 create_terrain DIRT3
>     122-129 create_terrain GRASS
>   131 endif of LR_LANDOFLAKES
> 133-834 <OBJECTS_GENERATION>: 24 blocks, 5 `if`
> 835-845 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 846-860 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 861-890 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 891-948 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 949-969 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 970-982 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 983-1007 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1008-1030 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1031-1046 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1047-1069 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1070-1092 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1093-1136 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1137-1159 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1160-1180 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: STORMY_DOG = 862, AVIAN_SQUAD_FOUR, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, LR_LANDOFLAKES.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 32:
```rms
create_terrain WATER
{
        base_terrain GRASS2
    spacing_to_other_terrain_types 5
    land_percent 5
    number_of_clumps 6
    clumping_factor 18
    set_scale_by_groups
    set_avoid_player_start_areas
    set_flat_terrain_only
}

create_terrain WATER
{
        base_terrain GRASS2
    spacing_to_other_terrain_types 5
    land_percent 5
    number_of_clumps 6
    clumping_factor 15
    set_scale_by_groups
    set_avoid_player_start_areas
    set_flat_terrain_only
}

create_terrain WATER
{
        base_terrain GRASS2
    spacing_to_other_terrain_types 5
    land_percent 5
    number_of_clumps 6
    clumping_factor 12
    set_scale_by_groups
    set_avoid_player_start_areas
    set_flat_terrain_only
}

create_terrain WATER
{
        base_terrain GRASS2
    spacing_to_other_terrain_types 5
    land_percent 5
    number_of_clumps 6
    clumping_factor 12
    set_scale_by_groups
    set_avoid_player_start_areas
    set_flat_terrain_only
}

create_terrain WATER
{
        base_terrain GRASS2
    spacing_to_other_terrain_types 5
    land_percent 5
    number_of_clumps 6
    clumping_factor 9
    set_scale_by_groups
    set_avoid_player_start_areas
    set_flat_terrain_only
}

create_terrain WATER
{
        base_terrain GRASS2
    spacing_to_other_terrain_types 5
    land_percent 5
    number_of_clumps 6
    clumping_factor 6
    set_scale_by_groups
    set_avoid_player_start_areas
    set_flat_terrain_only
}
```

---

### 265

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add hunting for each player.
>
> The script has 16,419 characters in 681 lines. What stands where:
> 4-71 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 72-244 <LAND_GENERATION>: 1 blocks, 8 `if`
> 245-247 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 248-375 <TERRAIN_GENERATION>: 18 blocks, 0 `if`
> 376-385 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 386-681 <OBJECTS_GENERATION>: 28 blocks, 1 `if`
>   390-395 create_object ONGRID_PLACEHOLDER
>   396-401 create_object ONGRID_PLACEHOLDER
>   402-407 create_object ONGRID_PLACEHOLDER
>   409-414 create_object ONGRID_PLACEHOLDER
>   415-420 create_object ONGRID_PLACEHOLDER
>   422-430 create_object DOCK
>   432-444 create_object SEA_TOWER
>   446-454 create_object SEA_WALL
>   456-463 create_object CITY_WALL
>   465-472 create_object SEA_WALL
>   474-480 create_object FORTRESS_CASTLE
>   481-487 create_object HOUSE_I
>   488-494 create_object DLC_FENCE
>   498-501 create_object TOWN_CENTER for every player
>   503-509 create_object VILLAGER for every player
>   511-517 create_object SCOUT for every player
>   519-541 if REGICIDE: KING, VILLAGER, CASTLE
>   543-552 create_object OAKTREE for every player
>   554-566 create_object RELIC for every player
>   568-579 create_object DLC_ORANGEBUSH for every player
>   581-595 create_object GOLD for every player
>   597-611 create_object STONE for every player
>   613-622 create_object DLC_PIG for every player
>   624-637 create_object DLC_GOOSE for every player
>   640-647 create_object PALMTREE for every player
>   648-655 create_object PALMTREE for every player
>   657-666 create_object MARLIN1
>   668-675 create_object DORADO
>   678-681 create_object MACAW
>
> Names that exist: ISLAND4, ISLAND3, ISLAND2, ISLAND1, 4ISLANDS, 2OR4ISLANDS, OFFSET90, OFFSET80, OFFSET70, OFFSET60, OFFSET50, OFFSET40, OFFSET30, OFFSET20, OFFSET10, OFFSET00.
>
> Actor areas that are taken: 4 (ONGRID_PLACEHOLDER), 5 (ONGRID_PLACEHOLDER), 6 (ONGRID_PLACEHOLDER), 12 (ONGRID_PLACEHOLDER), 11 (ONGRID_PLACEHOLDER), 3 (SEA_TOWER).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 638:
```rms
create_object JAVELINA {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  max_distance_to_other_zones 2
  min_distance_group_placement 1
  min_distance_to_players 16
  max_distance_to_players 19
  set_circular_placement
}
```

---

### 266

> **They ask:** It works, but it looks empty. Add ornaments.
>
> > *[Map of 14,564 characters, whole in the lesson itself.]*

**Vitruvius:** After the `endif` of `if DE_AVAILABLE`, put this in:

```rms
create_object SKELETON
{
  number_of_objects 50
  set_gaia_object_only
  min_distance_group_placement 3
  place_on_specific_land_id 1
  terrain_to_place_on ICE_OTHER
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. I have read it, not played it.

---

### 267

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It is made for one number of players only. Make it fit for the others.
>
> The script has 24,106 characters in 928 lines. What stands where:
> 1-5 before the first section: 0 blocks, 0 `if`
> 6-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-446 <LAND_GENERATION>: 19 blocks, 1 `if`
>   14 base_terrain DLC_WATER5
>   16-40 if 2_TEAM_GAME
>   42 #define ASSIGN_LAND_2
>   43 #define ASSIGN_LAND_4
>   44 #define ASSIGN_LAND_6
>   45 #define ASSIGN_LAND_8
>   48-76 create_land
>   77-111 create_land
>   112-142 create_land
>   143-173 create_land
>   175-192 create_land
>   193-223 create_land
>   224-254 create_land
>   255-289 create_land
>   290-318 create_land
>   321-332 create_land
>   333-344 create_land
>   345-356 create_land
>   359-370 create_land
>   371-382 create_land
>   385-396 create_land
>   397-408 create_land
>   409-420 create_land
>   421-432 create_land
>   433-444 create_land
> 447-471 <ELEVATION_GENERATION>: 6 blocks, 0 `if`
> 472-574 <TERRAIN_GENERATION>: 45 blocks, 0 `if`
> 575-630 <CONNECTION_GENERATION>: 3 blocks, 1 `if`
> 631-928 <OBJECTS_GENERATION>: 26 blocks, 1 `if`
>
> Names that exist: ASSIGN_LAND_8, ASSIGN_LAND_6, ASSIGN_LAND_4, ASSIGN_LAND_2, BALANCED_TEAMS, T1_DOWN, T1_UP, BEACH_BUILDABLE = 80, GRAVEL = 70.
>
> Actor areas that are taken: 14 (DLC_ORANGEBUSH), 15 (GOLD).
>
> Lines 42 to 45:
> ```rms
> #define ASSIGN_LAND_2
>   #define ASSIGN_LAND_4
>   #define ASSIGN_LAND_6
>   #define ASSIGN_LAND_8
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes.

Instead of lines 42 to 45:
```rms
if 1_PLAYER_GAME
  #define ASSIGN_LAND_5
elseif 2_PLAYER_GAME
  #define ASSIGN_LAND_3
  #define ASSIGN_LAND_7
elseif 3_PLAYER_GAME
  #define ASSIGN_LAND_2
  #define ASSIGN_LAND_5
  #define ASSIGN_LAND_8
elseif 4_PLAYER_GAME
  #define ASSIGN_LAND_2
  #define ASSIGN_LAND_4
  #define ASSIGN_LAND_6
  #define ASSIGN_LAND_8
elseif 5_PLAYER_GAME
  #define ASSIGN_LAND_1
  #define ASSIGN_LAND_3
  #define ASSIGN_LAND_5
  #define ASSIGN_LAND_7
  #define ASSIGN_LAND_9
elseif 6_PLAYER_GAME
  #define ASSIGN_LAND_2
  #define ASSIGN_LAND_3
  #define ASSIGN_LAND_4
  #define ASSIGN_LAND_6
  #define ASSIGN_LAND_7
  #define ASSIGN_LAND_8
elseif 7_PLAYER_GAME
  #define ASSIGN_LAND_2
  #define ASSIGN_LAND_3
  #define ASSIGN_LAND_4
  #define ASSIGN_LAND_5
  #define ASSIGN_LAND_6
  #define ASSIGN_LAND_7
  #define ASSIGN_LAND_8
elseif 8_PLAYER_GAME
  #define ASSIGN_LAND_1
  #define ASSIGN_LAND_2
  #define ASSIGN_LAND_3
  #define ASSIGN_LAND_4
  #define ASSIGN_LAND_6
  #define ASSIGN_LAND_7
  #define ASSIGN_LAND_8
  #define ASSIGN_LAND_9
endif
```

---

### 268

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground. I think of this: snow, 90 percent in 10 clumps; snow, 90 percent in 10 clumps; snow, 90 percent in 10 clumps; snow, 90 percent in 10 clumps.
>
> The script has 18,175 characters in 913 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-60 <LAND_GENERATION>: 4 blocks, 0 `if`
> 61-160 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
>   63-69 create_terrain MED_WATER
>   71-77 create_terrain MED_WATER
>   79-85 create_terrain DEEP_WATER
>   87-93 create_terrain DEEP_WATER
>   95-101 create_terrain MED_WATER
>   103-109 create_terrain WATER
>   112-120 create_terrain SNOW_FOREST
>   122-129 create_terrain GRASS_SNOW
>   131-139 create_terrain SNOW_FOREST
>   141-148 create_terrain GRASS
>   150-157 create_terrain SNOW_DIRT
>   157 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 161-913 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 110:
```rms
create_terrain SNOW
{
base_terrain ICE
number_of_clumps 10
land_percent 90
spacing_to_other_terrain_types 9
}

create_terrain SNOW
{
base_terrain ICE
number_of_clumps 10
land_percent 90
spacing_to_other_terrain_types 9
}

create_terrain SNOW
{
base_terrain ICE
number_of_clumps 10
land_percent 90
spacing_to_other_terrain_types 9
}

create_terrain SNOW
{
base_terrain ICE
number_of_clumps 10
land_percent 90
spacing_to_other_terrain_types 9
}
```

---

### 269

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `if MAPSIZE_MINI / MAPSIZE_TINY / MAPSIZE_SMALL / MAPSIZE_MEDIUM / MAPSIZE_NORMAL / ...`. We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 26,638 characters in 1,074 lines. What stands where:
> 1-86 before the first section: 0 blocks, 2 `if`
> 87-105 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 106-486 <LAND_GENERATION>: 3 blocks, 8 `if`
>   107 base_terrain WATER_SHALLOW
>   109 #define MEDIUM_ISLAND
>   111 #const BORDER_CONSTRAINT 31
>   112 #const RIVER_WIDTH 10
>   114-142 create_land
>   144-170 create_land
>   172-200 if MAPSIZE_ABOVE_MINI
>   202-230 if MAPSIZE_ABOVE_SMALL
>   232-260 if MAPSIZE_ABOVE_MEDIUM
>   262-290 if MAPSIZE_ABOVE_NORMAL
>   292-320 if MAPSIZE_ABOVE_HUGE
>   322-350 if MAPSIZE_ABOVE_MASSIVE
>   352-380 if MAPSIZE_ABOVE_INCREDIBLE
>   382-438 if MAPSIZE_ABOVE_MONSTROUS
>   440-485 create_player_lands
> 487-505 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 506-511 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 512-767 <TERRAIN_GENERATION>: 54 blocks, 0 `if`
> 768-1074 <OBJECTS_GENERATION>: 6 blocks, 5 `if`
>
> Names that exist: MEDIUM_ISLAND, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_PLAYER, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, HUNTABLE_GROUPS = 1, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_DISTANCE = 16, STONE_PRIMARY, STONE_PRIMARY_DISTANCE = 12, GOLD_TERTIARY, GOLD_TERTIARY_DISTANCE = 18, GOLD_SECONDARY.
>
> Actor areas that are taken: 1010 (GOLD), 1020 (STONE), 1100 (PREDATOR_A), 1200 (PLACEHOLDER_WATER_TILE), 1201 (PLACEHOLDER_WATER_TILE).
>
> Lines 109 to 109:
> ```rms
> #define MEDIUM_ISLAND
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 109 to 109:
```rms
  if MAPSIZE_MINI
    #define SMALL_ISLAND
  elseif MAPSIZE_TINY
    #define SMALL_ISLAND
  elseif MAPSIZE_SMALL
    #define MEDIUM_ISLAND
  elseif MAPSIZE_MEDIUM
    #define MEDIUM_ISLAND
  elseif MAPSIZE_NORMAL
    #define MEDIUM_ISLAND
  elseif MAPSIZE_LARGE
    #define MEDIUM_ISLAND
  elseif MAPSIZE_HUGE
    #define MEDIUM_ISLAND
  elseif MAPSIZE_GIANT
    #define MEDIUM_ISLAND
  elseif MAPSIZE_MASSIVE
    #define LARGE_ISLAND
  elseif MAPSIZE_ENORMOUS
    #define LARGE_ISLAND
  elseif MAPSIZE_COLOSSAL
    #define LARGE_ISLAND
  elseif MAPSIZE_INCREDIBLE
    #define HUGE_ISLAND
  elseif MAPSIZE_MONSTROUS
    #define HUGE_ISLAND
  elseif MAPSIZE_LUDICROUS
    #define HUGE_ISLAND
  endif
```

---

### 270

> **They ask:** The open ground is too bare. Scatter single trees. I think of this: oaktree: 6 for every player, at least 3 tiles from the players.
>
> > *[Map of 10,791 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object TOWN_CENTER`, put this in:

```rms
create_object OAKTREE
{
  number_of_objects      6
  min_distance_to_players    3
  max_distance_to_players    9
  set_place_for_every_player
  set_gaia_object_only
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 271

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add woods.
>
> The script has 191,532 characters in 6,576 lines. What stands where:
> 1-1886 before the first section: 0 blocks, 75 `if`
> 1887-2207 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2208-2286 <LAND_GENERATION>: 4 blocks, 0 `if`
> 2287-2317 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2318-2568 <TERRAIN_GENERATION>: 26 blocks, 1 `if`
>   2319-2335 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2337-2343 create_terrain OUTSIDE_TERRAIN
>   2345-2351 create_terrain OUTSIDE_FOREST
>   2353-2360 create_terrain OUTSIDE_FOREST_VARIATION
>   2362 if COLLAPSE
>     2363-2370 create_terrain OUTSIDE_FOREST
>     2372-2379 create_terrain OUTSIDE_FOREST
>     2381-2388 create_terrain OUTSIDE_FOREST
>     2390-2397 create_terrain OUTSIDE_FOREST
>     2399-2406 create_terrain OUTSIDE_FOREST
>     2408-2415 create_terrain OUTSIDE_FOREST
>     2417-2424 create_terrain OUTSIDE_FOREST
>     2426-2433 create_terrain OUTSIDE_FOREST
>     2435-2442 create_terrain OUTSIDE_FOREST
>     2444-2451 create_terrain OUTSIDE_FOREST
>     2453-2460 create_terrain OUTSIDE_FOREST
>     2462-2469 create_terrain OUTSIDE_FOREST
>     2472-2479 create_terrain OUTSIDE_FOREST
>     2481-2488 create_terrain OUTSIDE_FOREST
>     2490-2497 create_terrain OUTSIDE_FOREST
>     2499-2506 create_terrain OUTSIDE_FOREST
>     2508-2515 create_terrain OUTSIDE_FOREST
>     2517-2524 create_terrain OUTSIDE_FOREST
>   2525 endif of COLLAPSE
>   2527-2533 create_terrain OUTSIDE_RING_BLEND
>   2535-2541 create_terrain OUTSIDE_TERRAIN
>   2543-2551 create_terrain BASE_BLEND_A
>   2553-2559 create_terrain BASE_TERRAIN
>   2561-2567 create_terrain BASE_TERRAIN
> 2569-2579 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2580-6576 <OBJECTS_GENERATION>: 129 blocks, 59 `if`
>
> Names that exist: OUTSIDE_FOREST_VARIATION = 17, OUTSIDE_FOREST = 48, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (NUBIAN_PYRAMID), 501 (RUG), 502 (CACTUS), 503 (ANIMAL_SKELETON), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 2470:
```rms
    create_terrain OUTSIDE_FOREST
    {
      base_terrain OUTSIDE_FOREST_VARIATION
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      terrain_mask 1
    }

    create_terrain OUTSIDE_FOREST
    {
      base_terrain OUTSIDE_FOREST_VARIATION
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      terrain_mask 1
    }

    create_terrain OUTSIDE_FOREST
    {
      base_terrain OUTSIDE_FOREST_VARIATION
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      terrain_mask 1
    }

    create_terrain OUTSIDE_FOREST
    {
      base_terrain OUTSIDE_FOREST_VARIATION
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      terrain_mask 1
    }

    create_terrain OUTSIDE_FOREST
    {
      base_terrain OUTSIDE_FOREST_VARIATION
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      terrain_mask 1
    }

    create_terrain OUTSIDE_FOREST
    {
      base_terrain OUTSIDE_FOREST_VARIATION
      land_percent 100
      number_of_clumps 512
      set_scale_by_groups
      terrain_mask 1
    }
```

---

### 272

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It is flat as a table. Add hills.
>
> The script has 47,511 characters in 1,733 lines. What stands where:
> 1-86 before the first section: 0 blocks, 2 `if`
> 87-104 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 105-211 <LAND_GENERATION>: 6 blocks, 0 `if`
> 212-215 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 216-848 <TERRAIN_GENERATION>: 69 blocks, 2 `if`
> 849-865 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 866-1733 <OBJECTS_GENERATION>: 26 blocks, 4 `if`
>
> Names that exist: CORNER_EDGE = 89, BASE_FOREST_TRANSITION_A = 5, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_DISTANCE = 0, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, PREDATOR_GROUPS = 0, RESOURCE_RESTRICTION = 2, RESOURCE_SPACING_FAR = 18, RESOURCE_SPACING_DEFAULT = 10, PRELIMINARIES, CONFINED_INCREASE = 1, WATER_DEFAULT.
>
> Actor areas that are taken: 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1045 (HUNTABLE_B), 1060 (FURBEARER_B), 8000 (ROCK_A), 8001 (GRASS_SINGLE_GREEN), 8002 (GRASS_SINGLE_GREEN), 8003 (GRASS_SINGLE_GREEN), 8004 (GRASS_SINGLE_GREEN), 8005 (GRASS_SINGLE_GREEN), 8006 (GRASS_SINGLE_GREEN), 8007 (SEA_ROCKS_A), 8008 (TREE_REEDS).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 210:
```rms
<ELEVATION_GENERATION>
  create_elevation 1
  {
    enable_balanced_elevation
    base_terrain BASE_FOREST_TRANSITION_A

    number_of_tiles (512 * MAPSCALE_AREA)
    number_of_clumps (32 * MAPSCALE_AREA)
  }

  create_elevation 16
  {
    enable_balanced_elevation
    base_terrain CORNER_EDGE
    spacing 7

    number_of_tiles 131072
    number_of_clumps 64
  }
```

---

### 273

> **They ask:** Give this map other looks beside this one, chosen by dice.
>
> > *[Map of 5,152 characters, whole in the lesson itself.]*

**Vitruvius:** **1.** After the line `base_terrain LEAVES`, put this in:

```rms
start_random
percent_chance 50
#define TOPBOTTOM
percent_chance 50
#define LEFTRIGHT
end_random
```

**2.** Take this out:

```rms
create_land
{
terrain_type WATER
land_percent 100
top_border 85
left_border 40
right_border 40
border_fuzziness 15
clumping_factor 20
}

create_land
{
terrain_type WATER
land_percent 100
bottom_border 85
left_border 40
right_border 40
border_fuzziness 15
clumping_factor 20
}
```

and put this in its place:

```rms
if TOPBOTTOM

create_land
{
terrain_type WATER
land_percent 100
top_border 85
left_border 40
right_border 40
border_fuzziness 15
clumping_factor 20
}

create_land
{
terrain_type WATER
land_percent 100
bottom_border 85
left_border 40
right_border 40
border_fuzziness 15
clumping_factor 20
}

elseif LEFTRIGHT

create_land
{
terrain_type WATER
land_percent 100
left_border 85
top_border 40
bottom_border 40
border_fuzziness 15
clumping_factor 20
}

create_land
{
terrain_type WATER
land_percent 100
right_border 85
top_border 40
bottom_border 40
border_fuzziness 15
clumping_factor 20
}

endif
```

The dice are thrown once, at the top. Every place below asks for the same name, so the ground and the woods always belong together. I have read it, not played it.

---

### 274

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the sky alive. I think of this: hawk: 6.
>
> The script has 15,447 characters in 768 lines. What stands where:
> 1-7 before the first section: 0 blocks, 0 `if`
> 8-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-66 <LAND_GENERATION>: 4 blocks, 0 `if`
> 67-204 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 205-735 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>   209-215 create_object TOWN_CENTER for every player
>   217-222 create_object VILLAGER for every player
>   224-230 create_object SCOUT for every player
>   232-239 create_object OUTPOST for every player
>   241-246 create_object RELIC
>   250-273 if REGICIDE: VILLAGER, KING, CASTLE
>   277-287 create_object FORAGE for every player
>   291-302 create_object GOLD for every player
>   306-317 create_object GOLD for every player
>   321-332 create_object GOLD for every player
>   336-347 create_object STONE for every player
>   351-362 create_object STONE for every player
>   366-374 create_object SHEEP for every player
>   375-384 create_object SHEEP for every player
>   386-396 create_object DEER for every player
>   398-406 create_object BOAR for every player
>   408-415 create_object BOAR for every player
>   417-425 create_object WOLF for every player
>   429-441 if LARGE_MAP: FORAGE
>   443-455 if HUGE_MAP: FORAGE
>   457-469 if GIGANTIC_MAP: FORAGE
>   473-484 if TINY_MAP: GOLD
>   486-497 if SMALL_MAP: GOLD
>   499-511 if MEDIUM_MAP: GOLD
>   513-525 if LARGE_MAP: GOLD
>   527-539 if HUGE_MAP: GOLD
>   541-553 if GIGANTIC_MAP: GOLD
>   557-569 if TINY_MAP: STONE
>   571-583 if SMALL_MAP: STONE
>   585-597 if MEDIUM_MAP: STONE
>   599-611 if LARGE_MAP: STONE
>   613-625 if HUGE_MAP: STONE
>   627-639 if GIGANTIC_MAP: STONE
>   641-648 create_object GOLD
>   650-657 create_object GOLD
>   659-666 create_object STONE
>   668-676 create_object SNOWPINETREE for every player
>   677-685 create_object SNOWPINETREE for every player
>   688-703 create_object WOLF
>   705-714 create_object DEER for every player
>   716-724 create_object BOAR for every player
>   726-732 create_object SNOWPINETREE
> 736-745 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 746-755 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 756-768 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FROZEN_MAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 686:
```rms
create_object HAWK
{
   number_of_objects         6
   set_scaling_to_map_size
}
```

---

### 275

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: When the mines at home are empty, nothing is left. Change that.
>
> The script has 8,532 characters in 440 lines. What stands where:
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-22 <LAND_GENERATION>: 1 blocks, 0 `if`
> 23-24 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 25-109 <TERRAIN_GENERATION>: 6 blocks, 0 `if`
> 110-440 <OBJECTS_GENERATION>: 21 blocks, 1 `if`
>   111-117 create_object TOWN_CENTER for every player
>   119-124 create_object VILLAGER for every player
>   126-132 create_object SCOUT for every player
>   134-141 create_object RELIC
>   142-146 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE
>   148-191 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE: HAWK, MACAW
>   193-197 dice: CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   199-213 create_object DORADO
>   214-228 create_object TUNA
>   229-243 create_object SNAPPER
>   244-277 dice: 2 chances
>   279-285 create_object SHORE_FISH
>   289-299 create_object STONE for every player
>   301-313 create_object GOLD for every player
>   315-327 create_object GOLD for every player
>   329-351 create_object GOLD
>   353-360 create_object GRAVE
>   362-370 create_object SHEEP for every player
>   372-381 create_object SHEEP for every player
>   383-392 create_object FORAGE for every player
>   393-403 create_object DEER for every player
>   404-412 create_object OAKTREE for every player
>   414-421 create_object RELIC
>   423-431 create_object BOAR for every player
>   433-440 create_object BOAR for every player
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, SY_RIPPLES.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground.

After line 299:
```rms
create_object STONE /* middle */
{
    number_of_objects          4
if TINY_MAP
  number_of_groups      2
elseif SMALL_MAP
  number_of_groups     2
elseif MEDIUM_MAP
     number_of_groups     3
elseif LARGE_MAP
  number_of_groups     3
elseif HUGE_MAP
  number_of_groups     4
elseif GIGANTIC_MAP
  number_of_groups     4
endif

    group_placement_radius     3
    set_tight_grouping
    set_gaia_object_only
    min_distance_group_placement  2
  terrain_to_place_on LEAVES
}
```

---

### 276

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There should be mines outside the towns, for the later game.
>
> The script has 15,453 characters in 667 lines. What stands where:
> 1-8 before the first section: 0 blocks, 0 `if`
> 9-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-42 <LAND_GENERATION>: 2 blocks, 0 `if`
> 43-61 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 62-225 <TERRAIN_GENERATION>: 19 blocks, 0 `if`
> 226-667 <OBJECTS_GENERATION>: 29 blocks, 2 `if`
>   229 #const SMOKE 1308
>   230 #const METEOR 1323
>   231 #const FLAME1 1333
>   232 #const FLAME2 1334
>   233 #const FLAME3 1335
>   234 #const FLAME4 1336
>   236-240 create_object METEOR
>   242-246 create_object SEA_ROCKS_1
>   247-251 create_object SEA_ROCKS_1
>   252-256 create_object SEA_ROCKS_2
>   258-274 create_object SMOKE
>   276-281 create_object FLAME4
>   282-287 create_object FLAME3
>   288-293 create_object FLAME2
>   294-299 create_object FLAME1
>   303-306 create_object TOWN_CENTER for every player
>   317-323 create_object VILLAGER for every player
>   325-331 create_object SCOUT for every player
>   333-356 if REGICIDE: KING, VILLAGER, CASTLE
>   358-383 create_object RELIC
>   386-397 create_object FORAGE for every player
>   400-408 create_object DLC_DEADTREE for every player
>   409-417 create_object DLC_DEADTREE for every player
>   421-434 create_object GOLD for every player
>   437-450 create_object GOLD for every player
>   453-466 create_object STONE for every player
>   469-488 create_object STONE for every player
>   491-499 create_object DLC_PIG for every player
>   500-524 create_object DLC_GOAT for every player
>   526-554 create_object DLC_IBEX for every player
>   556-564 create_object BOAR for every player
>   567-581 if LUDIKRIS_MAP: GOLD
>   584-612 create_object STONE
>   614-632 create_object WOLF for every player
>   635-648 create_object WOLF
>   651-661 create_object DLC_DEADTREE
>   664-667 create_object DLC_VULTURE
>
> Names that exist: FLAME4 = 1336, FLAME3 = 1335, FLAME2 = 1334, FLAME1 = 1333, METEOR = 1323, SMOKE = 1308, ROCK_WET = 82, GRAVEL_DRY = 70, GRAVEL_WET = 81, GRASS_CLIFFS = 16.
>
> Actor areas that are taken: 666 (SMOKE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 418:
```rms
/* middle gold */
create_object GOLD {
  terrain_to_place_on DIRT
  number_of_objects 12
  if TINY_MAP      number_of_groups 6
  elseif SMALL_MAP  number_of_groups 7
  elseif MEDIUM_MAP  number_of_groups 8
  elseif LARGE_MAP  number_of_groups 10
  elseif HUGE_MAP    number_of_groups 12
  elseif GIGANTIC_MAP  number_of_groups 16
  elseif LUDIKRIS_MAP  number_of_groups 30
  endif
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  temp_min_distance_group_placement 6
  min_distance_group_placement 3
}
```

---

### 277

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: When the mines at home are empty, nothing is left. Change that. I think of this: gold: 8; gold: 6; stone: 6.
>
> The script has 15,045 characters in 747 lines. What stands where:
> 1-7 before the first section: 0 blocks, 0 `if`
> 8-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-66 <LAND_GENERATION>: 4 blocks, 0 `if`
> 67-204 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 205-714 <OBJECTS_GENERATION>: 24 blocks, 16 `if`
>   209-215 create_object TOWN_CENTER for every player
>   217-222 create_object VILLAGER for every player
>   224-230 create_object SCOUT for every player
>   232-239 create_object OUTPOST for every player
>   241-246 create_object RELIC
>   250-273 if REGICIDE: VILLAGER, KING, CASTLE
>   277-287 create_object FORAGE for every player
>   291-302 create_object GOLD for every player
>   306-317 create_object GOLD for every player
>   321-332 create_object GOLD for every player
>   336-347 create_object STONE for every player
>   351-362 create_object STONE for every player
>   366-374 create_object SHEEP for every player
>   375-384 create_object SHEEP for every player
>   386-396 create_object DEER for every player
>   398-406 create_object BOAR for every player
>   408-415 create_object BOAR for every player
>   417-425 create_object WOLF for every player
>   429-441 if LARGE_MAP: FORAGE
>   443-455 if HUGE_MAP: FORAGE
>   457-469 if GIGANTIC_MAP: FORAGE
>   473-484 if TINY_MAP: GOLD
>   486-497 if SMALL_MAP: GOLD
>   499-511 if MEDIUM_MAP: GOLD
>   513-525 if LARGE_MAP: GOLD
>   527-539 if HUGE_MAP: GOLD
>   541-553 if GIGANTIC_MAP: GOLD
>   557-569 if TINY_MAP: STONE
>   571-583 if SMALL_MAP: STONE
>   585-597 if MEDIUM_MAP: STONE
>   599-611 if LARGE_MAP: STONE
>   613-625 if HUGE_MAP: STONE
>   627-639 if GIGANTIC_MAP: STONE
>   642-650 create_object SNOWPINETREE for every player
>   651-659 create_object SNOWPINETREE for every player
>   661-665 create_object HAWK
>   667-682 create_object WOLF
>   684-693 create_object DEER for every player
>   695-703 create_object BOAR for every player
>   705-711 create_object SNOWPINETREE
> 715-724 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 725-734 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 735-747 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FROZEN_MAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground.

After line 640:
```rms
create_object GOLD
{
  number_of_objects          8
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 20
}

create_object GOLD
{
  number_of_objects          6
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 23
}

create_object STONE
{
  number_of_objects          6
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 24
}
```

---

### 278

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I am tired of always the same ground. Let it change from game to game.
>
> The script has 16,180 characters in 786 lines. What stands where:
> 2-4 <PLAYER_SETUP>: 0 blocks, 0 `if`
>   3 random_placement #define GIGA_PACK9 #define SMICHI
> 5-20 <LAND_GENERATION>: 1 blocks, 0 `if`
>   6 base_terrain FOREST
>   8-18 create_player_lands
> 21-33 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 34-786 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 8 to 18:
> ```rms
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 100
>   base_size 14
>   border_fuzziness 15
>   clumping_factor 15
> set_zone_by_team
>
> other_zone_avoidance_distance 1
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The dice are thrown once, at the top. Every place below asks for the same name, so the ground and the woods always belong together.

After line 3:
```rms
start_random
percent_chance 50 #define RATS
percent_chance 50 #define MICE
end_random
```

Instead of lines 8 to 18:
```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 100
  base_size 14
  border_fuzziness 15
  clumping_factor 15
if RATS
set_zone_by_team
elseif MICE
endif

other_zone_avoidance_distance 1
}
```

---

### 279

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Connect the players.
>
> The script has 18,208 characters in 807 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-115 <LAND_GENERATION>: 2 blocks, 7 `if`
> 116-134 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 135-248 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 249-807 <OBJECTS_GENERATION>: 38 blocks, 2 `if`
>
> Names that exist: REED_TREE = 1350, OASIS_8, OASIS_7, OASIS_6, OASIS_5, OASIS_4, OASIS_3.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 246:
```rms
<CONNECTION_GENERATION>

create_connect_all_players_land {
  replace_terrain JUNGLE LEAVES

  terrain_cost JUNGLE 4294967296
  terrain_cost GRASS2 0

  terrain_size JUNGLE 3 0
}
```

---

### 280

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the map cliffs.
>
> The script has 42,615 characters in 1,475 lines. What stands where:
> 1-236 before the first section: 0 blocks, 1 `if`
> 237-259 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 260-316 <LAND_GENERATION>: 2 blocks, 0 `if`
> 317-342 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 343-732 <TERRAIN_GENERATION>: 41 blocks, 1 `if`
> 733-756 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 757-1475 <OBJECTS_GENERATION>: 18 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, STRAGGLER_SPACING = 12, STRAGGLER_DISTANCE = 28, STRAGGLER_RADIUS = 7, STRAGGLER_GROUPS = 1024, STRAGGLER_COUNT = 3, LUREABLE_DISTANCE = 12, HUNTABLE_DISTANCE = 12, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 2, HERDABLE_DISTANCE = 12, HERDABLE_STARTING_COUNT_FOUR, STONE_PRIMARY.
>
> Actor areas that are taken: 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1011 (GOLD), 11011 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 8000 (BOULDER_A), 8001 (ROCK_A).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 341:
```rms
<CLIFF_GENERATION>
  #include_drs includes/cliffs.inc
  cliff_type CLIFF_TYPE
```

---

### 281

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want steep rock that armies must walk around.
>
> The script has 27,469 characters in 549 lines. What stands where:
> 1-97 before the first section: 0 blocks, 3 `if`
> 98-128 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 129-185 <LAND_GENERATION>: 1 blocks, 0 `if`
> 186-198 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 199-292 <TERRAIN_GENERATION>: 7 blocks, 1 `if`
> 293-316 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 317-549 <OBJECTS_GENERATION>: 23 blocks, 1 `if`
>
> Names that exist: LENGTH = 80, HERDABLES, ROCK_1 = 623, PH_EXTENDEDSEASONS, PH_ASIAN_B, PH_ASIAN, PH_AFRICAN_E, PH_AFRICAN_B, PH_TROPHICALEAST, PH_TROPHICALSOUTH, PH_FROZEN, PH_AUTUMN_B, PH_AUTUMN, PH_AFRICAN, PH_DESERT, PH_MEDISOUTH.
>
> Actor areas that are taken: 69 (ROCK_1).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 196:
```rms
<CLIFF_GENERATION>
min_number_of_cliffs    (LENGTH / 16)  /* Minimum number of cliffs in map */
max_number_of_cliffs     (LENGTH / 10)  /* Maximum number of cliffs in map */
min_length_of_cliff       4      /* Minimum length of a cliff */
max_length_of_cliff       12      /* Maximum length of a cliff */
cliff_curliness         30      /* Curliness of cliffs (0-100) */
min_distance_cliffs       3      /* Minimum distance between cliffs */
min_terrain_distance       1      /* Minimum distance between cliffs and water */
```

---

[Next page](grow_v1_14.md)
