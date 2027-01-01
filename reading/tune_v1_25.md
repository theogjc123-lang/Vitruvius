# For the next class: small wishes about a real map, number by number, page 25 of 30

### 529

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little land of their own.
>
> The script has 15,899 characters in 783 lines. What stands where:
> 2-9 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 10-27 <LAND_GENERATION>: 2 blocks, 0 `if`
>   11 base_terrain GRASS3
>   12-17 create_player_lands
>   18-26 create_land
> 28-36 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 37-91 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
> 92-775 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
> 776-783 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 12 to 17:
> ```rms
> create_player_lands
> {
>   terrain_type GRASS3
>   land_percent 15
>   base_size 9
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 15 and is now 20. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

Instead of lines 12 to 17:
```rms
create_player_lands
{
  terrain_type GRASS3
  land_percent 20
  base_size 9
}
```

---

### 530

> **They ask:** The hills should rise at most 7 steps, not 3. The woods are too thick. Look at `PALM_DESERT`.
>
> > *[Map of 11,288 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_elevation 3`:** the number behind `create_elevation` is the greatest height. It was 3 and is now 7. Hills on little ground cannot rise so high, so a few stay lower.
- **`create_terrain PALM_DESERT`:** `land_percent` was 22 and is now 20. It is a share of the whole map, divided among the clumps, and only ground of `DESERT` can become wood. The number is my choice; change it as you like.

**1.** This goes out:

```rms
create_elevation 3
{
  base_terrain DESERT
  number_of_tiles 10000
  number_of_clumps 1000
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 7
{
  base_terrain DESERT
  number_of_tiles 10000
  number_of_clumps 1000
  set_scale_by_groups
}
```

**2.** This goes out:

```rms
create_terrain PALM_DESERT
{
  base_terrain DESERT
  land_percent 22
  number_of_clumps 32
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

and this comes in:

```rms
create_terrain PALM_DESERT
{
  base_terrain DESERT
  land_percent 20
  number_of_clumps 32
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

All else stays as it was. I have read it, not played it.

---

### 531

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change the tunas from 10 to 15.
>
> The script has 31,435 characters in 1,444 lines. What stands where:
> 5-17 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 18-64 <LAND_GENERATION>: 1 blocks, 0 `if`
> 65-324 <TERRAIN_GENERATION>: 6 blocks, 5 `if`
> 325-1357 <OBJECTS_GENERATION>: 38 blocks, 11 `if`
>   ... more ...
>     364-372 create_object PINETREE for every player
>     373-381 create_object PINETREE for every player
>   383 elseif FROZEN_MAP
>     384-390 create_object SNOWPINETREE
>     392-400 create_object SNOWPINETREE for every player
>     401-409 create_object SNOWPINETREE for every player
>   411 else
>     412-418 create_object OAKTREE
>     420-428 create_object OAKTREE for every player
>     429-437 create_object OAKTREE for every player
>   439 endif of DESERT_MAP
>   441 if DESERT_MAP
>     442-448 create_object DORADO
>     449-455 create_object SNAPPER
>   456 elseif FROZEN_MAP
>     457-463 create_object SALMON
>     464-470 create_object SNAPPER
>   471 elseif ALPINE_MAP
>     472-478 create_object SALMON
>     479-485 create_object SNAPPER
>   486 else
>     487-493 create_object DORADO
>     494-500 create_object TUNA
>     501-507 create_object SNAPPER
>   508 endif of DESERT_MAP
>   510-516 create_object SHORE_FISH
>   518-526 create_object MARLIN1
>   528-536 create_object MARLIN2
>   538-545 if GOLDENHILL / else
>   547-574 create_object RELIC
>   578-583 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, WHAT_IS_THAT
>   585-630 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   638 if MEGARANDOM_MODE
>     646-652 create_object TOWN_CENTER for every player
>     654-657 dice: SCOUTS, SPEARMAN_
>     659-681 if SCOUTS / SPEARMAN_: SCOUT, SPEARMAN
>     688-692 dice: VEZICKA, MALAVEZICKA, NOTHING
>     693-697 dice: JUSTONE, JUSTTWO, JUSTTHREE
>     699-742 if VEZICKA / NOTHING / MALAVEZICKA: WATCH_TOWER, OUTPOST
>     750-753 dice: MOREVILLS, NORMALVILLS
>     754 if MOREVILLS
>       755-776 create_object VILLAGER for every player
>       778-800 create_object VILLAGER for every player
>     801 elseif NORMALVILLS
>       802-823 create_object VILLAGER for every player
>   ... more ...
> 1358-1376 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1377-1386 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 1387-1444 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDALOT.
>
> Lines 494 to 500:
> ```rms
> create_object TUNA
> {
>   number_of_objects                   10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 10 and is now 15. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 494 to 500:
```rms
create_object TUNA
{
  number_of_objects                   15
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
}
```

---

### 532

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 7 berry bushes here, not 4.
>
> The script has 30,456 characters in 1,340 lines. What stands where:
> 1-41 before the first section: 0 blocks, 1 `if`
> 42-50 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 51-407 <LAND_GENERATION>: 10 blocks, 1 `if`
> 408-412 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 413-676 <TERRAIN_GENERATION>: 43 blocks, 0 `if`
> 677-791 <CONNECTION_GENERATION>: 9 blocks, 0 `if`
> 792-1340 <OBJECTS_GENERATION>: 41 blocks, 5 `if`
>   794-797 create_object SEA_ROCKS_1
>   798-801 create_object SEA_ROCKS_2
>   802-808 create_object SEA_ROCKS_1
>   809-813 create_object SEA_ROCKS_2
>   815-821 create_object PINETREE
>   822-829 create_object REEDTREE
>   833-842 create_object TOWN_CENTER for every player
>   844-854 create_object VILLAGER for every player
>   855-867 if REGICIDE: KING
>   868-879 create_object SCOUT for every player
>   881-883 if EMPIRE_WARS
>   886-899 create_object DLC_ORANGEBUSH
>   901-914 create_object DEER
>   916-931 create_object DLC_ORANGEBUSH for every player
>   932-947 create_object DEER for every player
>   950-963 create_object FORAGE for every player
>   968-981 create_object GOLD
>   983-998 create_object GOLD for every player
>   1002-1020 create_object GOLD for every player
>   1023-1037 create_object STONE for every player
>   1039-1054 create_object STONE for every player
>   1058-1082 if MIDDLE / BOTTOM / else: DLC_LLAMA
>   1084-1108 if TOP / BOTTOM / else: SHEEP
>   1110-1134 if TOP / MIDDLE / else: DLC_COW
>   1136-1151 create_object BOAR for every player
>   1155-1170 create_object GOLD
>   1172-1186 create_object SHEEP
>   1188-1200 create_object BLANKOBJECT
>   1202-1209 create_object DLC_IBEX
>   1211-1224 create_object WOLF
>   1226-1231 create_object RELIC
>   1232-1237 create_object RELIC
>   1238-1243 create_object RELIC
>   1246-1251 create_object SHORE_FISH
>   1253-1258 create_object SALMON
>   1259-1264 create_object SALMON
>   1266-1271 create_object FISH
>   1274-1283 create_object SNOW_PINE_TREE for every player
>   1284-1294 create_object SNOW_PINE_TREE
>   1296-1305 create_object PINETREE for every player
>   1306-1316 create_object PINETREE
>   1318-1327 create_object PALMTREE for every player
>   1329-1331 create_object HAWK
>   1332-1334 create_object DLC_VULTURE
>   1335-1337 create_object DLC_STORK
>   ... more ...
>
> Names that exist: ASSIGN_LAND_8, ASSIGN_LAND_7, ASSIGN_LAND_4, ASSIGN_LAND_6, ASSIGN_LAND_2, ASSIGN_LAND_5, ASSIGN_LAND_3, BOTTOM, MIDDLE, TOP, ASSIGN_LAND_1, T1_RIGHT, T1_LEFT, REEDTREE = 1350, FALCON = 1056, BLANKOBJECT = 647.
>
> Actor areas that are taken: 1337 (SEA_ROCKS_1), 1030 (TOWN_CENTER), 6 (DLC_LLAMA), 7 (SHEEP), 8 (DLC_COW).
>
> Lines 950 to 963:
> ```rms
> create_object FORAGE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 13
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   max_distance_to_other_zones 3
>   terrain_to_place_on DIRT3
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 4 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 950 to 963:
```rms
create_object FORAGE {
  number_of_objects 7
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 13
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
  max_distance_to_other_zones 3
  terrain_to_place_on DIRT3
}
```

---

### 533

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want fewer but larger woods. Look at `MONGOLIA_FOREST_EDGE`. Sometimes `FOREST_MANGROVE` grows right beside my Town Center. Stop that.
>
> The script has 239,320 characters in 5,468 lines. What stands where:
> 1-139 before the first section: 0 blocks, 1 `if`
> 140-187 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 188-233 <ELEVATION_GENERATION>: 5 blocks, 0 `if`
> 234-237 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 238-2235 <TERRAIN_GENERATION>: 825 blocks, 14 `if`
>   ... more ...
>   1631 create_terrain MOUNTAIN_TERRAIN
>   1632 create_terrain MOUNTAIN_TERRAIN
>   1633 create_terrain MOUNTAIN_TERRAIN
>   1635-1642 create_terrain CHINA_TERRAIN
>   1644 create_terrain MOUNTAIN_TERRAIN
>   1645 create_terrain MOUNTAIN_TERRAIN
>   1646 create_terrain MOUNTAIN_TERRAIN
>   1647 create_terrain MOUNTAIN_TERRAIN
>   1648 create_terrain MOUNTAIN_TERRAIN
>   1649 create_terrain MOUNTAIN_TERRAIN
>   1650 create_terrain MOUNTAIN_TERRAIN
>   1651 create_terrain MOUNTAIN_TERRAIN
>   1653-1662 create_terrain MOUNTAIN_TERRAIN_BLEND_C
>   1664-1673 create_terrain MOUNTAIN_TERRAIN_BLEND_A
>   1675-1683 create_terrain MOUNTAIN_TERRAIN_BLEND_A
>   1685-1693 create_terrain MOUNTAIN_TERRAIN_BLEND_B
>   1695 create_terrain CHINA_FOREST
>   1696 create_terrain CHINA_FOREST
>   1697 create_terrain CHINA_FOREST
>   1698 create_terrain CHINA_FOREST
>   1700-1705 create_terrain CHINA_FOREST_VARIATION
>   1707-1712 create_terrain CHINA_FOREST
>   1714-1721 create_terrain MONGOLIA_FOREST_EDGE
>   1723 create_terrain MONGOLIA_FOREST
>   1724 create_terrain MONGOLIA_FOREST
>   1725 create_terrain MONGOLIA_FOREST
>   1726 create_terrain MONGOLIA_FOREST
>   1728-1733 create_terrain MONGOLIA_FOREST_VARIATION
>   1735-1740 create_terrain MONGOLIA_FOREST
>   1742-1749 create_terrain KOREA_FOREST_EDGE
>   1751 create_terrain KOREA_FOREST
>   1752 create_terrain KOREA_FOREST
>   1753 create_terrain KOREA_FOREST
>   1754 create_terrain KOREA_FOREST
>   1756-1761 create_terrain KOREA_FOREST_VARIATION
>   1763-1768 create_terrain KOREA_FOREST
>   1770-1777 create_terrain SOUTHERN_FOREST_EDGE
>   1779 create_terrain SOUTHERN_FOREST
>   1780 create_terrain SOUTHERN_FOREST
>   1781 create_terrain SOUTHERN_FOREST
>   1782 create_terrain SOUTHERN_FOREST
>   1784-1789 create_terrain SOUTHERN_FOREST_VARIATION
>   1791-1796 create_terrain SOUTHERN_FOREST
>   1798-1804 create_terrain SOUTHERN_BLEND_A
>   1806-1812 create_terrain SOUTHERN_BLEND_B
>   ... more ...
> 2236-5468 <OBJECTS_GENERATION>: 96 blocks, 3 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, SALTWATER_CAA_A = 2500, SALTWATER_COUNT = 1024, FRESHWATER_CAA_A = 2502, FRESHWATER_ZONE_DISTANCE = 2, FRESHWATER_COUNT = 1024, LUREABLE_DISTANCE = 12, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HERDABLE_DISTANCE = 16, HERDABLE_STARTING_COUNT_FOUR, STONE_PRIMARY, STONE_PRIMARY_DISTANCE = 10.
>
> Actor areas that are taken: 1001 (FORAGE_BUSH), 11001 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1021 (STONE), 11021 (PLACEHOLDER_GENERIC), 1030 (WILD_CHICKEN_BLACK), 1035 (HERDABLE_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B), 180 (TIGER), 190 (TREE_PINE), 1190 (PLACEHOLDER_GENERIC), 8000 (SEA_ROCKS_A).
>
> Lines 1714 to 1721:
> ```rms
>   create_terrain MONGOLIA_FOREST_EDGE
>   {
>     base_terrain MONGOLIA_TERRAIN
>     land_percent 1
>     number_of_clumps 42
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 1
>   }
> ```
>
> Lines 2182 to 2187:
> ```rms
>   create_terrain FOREST_MANGROVE
>   {
>     base_terrain SHALLOWS_MANGROVE
>     number_of_tiles 32
>     number_of_clumps 4
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_terrain MONGOLIA_FOREST_EDGE`:** `number_of_clumps` was 42 and is now 14. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. The number is my choice; change it as you like.
- **`create_terrain FOREST_MANGROVE`:** `set_avoid_player_start_areas 10` keeps this wood about 10 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition. The number is my choice; change it as you like.

Instead of lines 1714 to 1721:
```rms
  create_terrain MONGOLIA_FOREST_EDGE
  {
    base_terrain MONGOLIA_TERRAIN
    land_percent 1
    number_of_clumps 14
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 1
  }
```

Instead of lines 2182 to 2187:
```rms
  create_terrain FOREST_MANGROVE
  {
    base_terrain SHALLOWS_MANGROVE
    number_of_tiles 32
    number_of_clumps 4
    set_avoid_player_start_areas 10
  }
```

---

### 534

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 8 berry bushes here, not 6.
>
> The script has 16,690 characters in 845 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-33 <LAND_GENERATION>: 2 blocks, 0 `if`
> 34-138 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 139-825 <OBJECTS_GENERATION>: 30 blocks, 16 `if`
>   ... more ...
>   288-306 create_object TUNA
>   307-325 create_object SNAPPER
>   326-367 dice: 2 chances
>   369-375 create_object SHORE_FISH
>   376-381 create_object RELIC
>   382-385 dice: AMERICANSTYLE, EUROPEANSTYLE
>   387-395 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   397-399 if SPLITNOMAD / STANDARD_RESOURCES
>   401-416 if DEATH_MATCH / else
>   418-420 if SPLITNOMAD / STANDARD_RESOURCES
>   422-445 if DEATH_MATCH / else
>   447-449 if SPLITNOMAD / STANDARD_RESOURCES
>   451-465 if DEATH_MATCH / else
>   467-469 if SPLITNOMAD / STANDARD_RESOURCES
>   471-485 if DEATH_MATCH / else
>   487-489 if SPLITNOMAD / STANDARD_RESOURCES
>   491-503 if DEATH_MATCH / else
>   505-507 if SPLITNOMAD / STANDARD_RESOURCES
>   509-514 create_object SCOUT for every player
>   516-525 create_object SHEEP for every player
>   527-536 create_object SHEEP for every player
>   538-547 create_object SHEEP for every player
>   549-558 create_object DEER for every player
>   560-569 create_object BOAR for every player
>   571-580 create_object BOAR for every player
>   583-594 create_object GOLD for every player
>   597-608 create_object GOLD for every player
>   610-622 create_object GOLD for every player
>   625-636 create_object STONE for every player
>   639-651 create_object STONE for every player
>   654-664 create_object FORAGE for every player
>   665-677 if LARGE_MAP: FORAGE
>   679-691 if HUGE_MAP: FORAGE
>   693-705 if GIGANTIC_MAP: FORAGE
>   707-710 dice: ISLAND_DECENT, ISLAND_BAD
>   712 if ISLAND_DECENT
>     714-733 create_object GOLD
>     735-754 create_object STONE
>   755 elseif ISLAND_BAD
>     757-776 create_object GOLD
>     778-797 create_object STONE
>   798 endif of ISLAND_DECENT
>   801 #define FOREST__
>   804-813 create_object OAK_FOREST_TREE for every player
>   814-822 create_object OAK_FOREST_TREE for every player
> 826-845 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FOREST__, ISLAND_BAD, ISLAND_DECENT, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH.
>
> Lines 654 to 664:
> ```rms
> create_object FORAGE
> {
>   number_of_objects          6
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    12
>   min_distance_group_placement  6
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 6 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 654 to 664:
```rms
create_object FORAGE
{
  number_of_objects          8
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

---

### 535

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little wood. Look at `FOREST`.
>
> The script has 18,736 characters in 911 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-23 <LAND_GENERATION>: 1 blocks, 0 `if`
> 24-114 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
>   27-36 create_terrain FOREST
>   39-48 create_terrain PINE_FOREST
>   51-60 create_terrain GRASS3
>   63-70 create_terrain GRASS2
>   73-80 create_terrain DIRT3
>   83-97 create_terrain DIRT
>   100-113 create_terrain DIRT3
> 115-136 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 137-156 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 157-911 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 27 to 36:
> ```rms
> create_terrain FOREST
> {
>   base_terrain          GRASS
>   spacing_to_other_terrain_types  5
>   land_percent          14
>   number_of_clumps        13
>   clumping_factor          100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 14 and is now 16. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood. The number is my choice; change it as you like.

Instead of lines 27 to 36:
```rms
create_terrain FOREST
{
  base_terrain          GRASS
  spacing_to_other_terrain_types  5
  land_percent          16
  number_of_clumps        13
  clumping_factor          100
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 536

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: On large maps there is too little gold for everyone. On full servers there is too little stone for everyone.
>
> The script has 16,826 characters in 863 lines. What stands where:
> 38-44 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 45-49 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 50-114 <LAND_GENERATION>: 1 blocks, 1 `if`
> 115-179 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
> 180-841 <OBJECTS_GENERATION>: 33 blocks, 5 `if`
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
>   685-693 create_object PINETREE for every player
>   694-702 create_object PINETREE for every player
>   704-710 create_object PINETREE
>   712-735 create_object FORAGE
>   736-739 dice: CAPTAINFINBAD, CAPTAINFINOUCH
>   741-753 create_object DORADO
>   754-766 create_object TUNA
>   767-779 create_object SNAPPER
>   780-809 dice: 2 chances
>   811-817 create_object SHORE_FISH
>   819-827 create_object WOLF for every player
>   829-839 create_object WOLF
> 842-843 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 844-863 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT.
>
> Lines 659 to 670:
> ```rms
> create_object GOLD
> {
>     number_of_groups 10
>     number_of_objects 8
>   group_placement_radius      2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 10
>   min_distance_group_placement 10
>   max_distance_to_other_zones  5
> terrain_to_place_on DESERT
> }
> ```
>
> Lines 672 to 683:
> ```rms
> create_object STONE
> {
>     number_of_groups 8
>     number_of_objects 6
>   group_placement_radius      2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 10
>   min_distance_group_placement 10
>   max_distance_to_other_zones  5
> terrain_to_place_on DESERT
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object GOLD`:** `set_scaling_to_map_size` multiplies `number_of_groups`, and the number you have now counts for a map of 100 by 100 tiles. So every larger map gets more. The number is my choice; change it as you like.
- **`create_object STONE`:** `set_scaling_to_player_number` multiplies `number_of_groups`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much. The number is my choice; change it as you like.

Instead of lines 659 to 670:
```rms
create_object GOLD
{
    number_of_groups 10
    number_of_objects 8
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 10
  min_distance_group_placement 10
  max_distance_to_other_zones  5
terrain_to_place_on DESERT
set_scaling_to_map_size
}
```

Instead of lines 672 to 683:
```rms
create_object STONE
{
    number_of_groups 8
    number_of_objects 6
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 10
  min_distance_group_placement 10
  max_distance_to_other_zones  5
terrain_to_place_on DESERT
set_scaling_to_player_number
}
```

---

### 537

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want fewer but larger woods. Look at `GRASS_JUNGLE`.
>
> The script has 15,860 characters in 699 lines. What stands where:
> 1-13 before the first section: 0 blocks, 0 `if`
> 14-19 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 20-50 <LAND_GENERATION>: 2 blocks, 0 `if`
> 51-211 <TERRAIN_GENERATION>: 23 blocks, 0 `if`
>   53 color_correction CC_JUNGLE
>   55-61 create_terrain GRASS
>   63-68 create_terrain GRASS
>   70-76 create_terrain GRAVEL_DRY
>   77-83 create_terrain GRAVEL_WET
>   85-91 create_terrain BEACH_WET
>   93-99 create_terrain BEACH_DRY
>   103-107 create_terrain DLC_NEWSHALLOW
>   108-113 create_terrain DLC_WATER5
>   114-118 create_terrain DLC_WATER5
>   119-124 create_terrain WATER
>   125-129 create_terrain WATER
>   130-135 create_terrain MED_WATER
>   136-140 create_terrain MED_WATER
>   141-146 create_terrain DEEP_WATER
>   147-151 create_terrain DEEP_WATER
>   152-157 create_terrain DLC_WATER4
>   158-162 create_terrain DLC_WATER4
>   165-172 create_terrain DLC_RAINFOREST
>   175-181 create_terrain DLC_JUNGLEGRASS
>   182-188 create_terrain GRASS_JUNGLE
>   189-195 create_terrain UNDERBRUSH_JUNGLE
>   196-202 create_terrain UNDERBRUSH_LEAVES
>   203-209 create_terrain LEAVES
> 212-269 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 270-699 <OBJECTS_GENERATION>: 29 blocks, 1 `if`
>
> Names that exist: UNDERBRUSH_LEAVES = 71, UNDERBRUSH_JUNGLE = 77, GRASS_JUNGLE = 83, GRAVEL_DESERT = 102, GRAVEL_DRY = 70, GRAVEL_WET = 81, BEACH_WET = 80, BEACH_DRY = 79, GRASS_CLIFFS = 16.
>
> Lines 182 to 188:
> ```rms
> create_terrain GRASS_JUNGLE {
>   base_terrain GRASS
>   land_percent 8
>   number_of_clumps 8
>   set_scale_by_groups
>   terrain_mask 1
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 8 and is now 2. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 182 to 188:
```rms
create_terrain GRASS_JUNGLE {
  base_terrain GRASS
  land_percent 8
  number_of_clumps 2
  set_scale_by_groups
  terrain_mask 1
}
```

---

### 538

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Large maps need more relics.
>
> The script has 25,046 characters in 969 lines. What stands where:
> 1-5 before the first section: 0 blocks, 0 `if`
> 6-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-487 <LAND_GENERATION>: 19 blocks, 2 `if`
> 488-512 <ELEVATION_GENERATION>: 6 blocks, 0 `if`
> 513-615 <TERRAIN_GENERATION>: 45 blocks, 0 `if`
> 616-671 <CONNECTION_GENERATION>: 3 blocks, 1 `if`
> 672-969 <OBJECTS_GENERATION>: 26 blocks, 1 `if`
>   675-679 create_object DLC_DRAGONTREE
>   682-685 create_object TOWN_CENTER for every player
>   687-693 create_object VILLAGER for every player
>   695-701 create_object SCOUT for every player
>   703-711 if REGICIDE: KING
>   714-727 create_object DLC_ORANGEBUSH for every player
>   730-747 create_object GOLD for every player
>   750-767 create_object GOLD for every player
>   770-783 create_object STONE for every player
>   785-795 create_object BOAR for every player
>   797-807 create_object SHEEP for every player
>   808-820 create_object SHEEP for every player
>   822-836 create_object DLC_IBEX for every player
>   838-846 create_object DLC_DEADTREE for every player
>   850-861 create_object STONE
>   863-871 create_object STONE
>   873-883 create_object GOLD
>   885-891 create_object RELIC
>   893-903 create_object GOLD
>   905-910 create_object DLC_BEAR
>   912-918 create_object DEER
>   921-929 create_object OLIVE_TREE
>   930-938 create_object CYPRESS_TREE
>   939-947 create_object ITALIAN_PINETREE
>   949-952 create_object DLC_STORK
>   957-962 create_object DLC_BOXTURTLE
>   963-969 create_object FISH_PERCH
>
> Names that exist: ASSIGN_LAND_9, ASSIGN_LAND_1, ASSIGN_LAND_6, ASSIGN_LAND_4, ASSIGN_LAND_8, ASSIGN_LAND_2, ASSIGN_LAND_7, ASSIGN_LAND_3, ASSIGN_LAND_5, BALANCED_TEAMS, T1_DOWN, T1_UP, BEACH_BUILDABLE = 80, GRAVEL = 70.
>
> Actor areas that are taken: 14 (DLC_ORANGEBUSH), 15 (GOLD).
>
> Lines 885 to 891:
> ```rms
> create_object RELIC {
>   number_of_objects 5
>   max_distance_to_other_zones 1
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 10
>   layer_to_place_on BEACH_BUILDABLE
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_scaling_to_map_size` multiplies `number_of_objects`, and the number you have now counts for a map of 100 by 100 tiles. So every larger map gets more. The number is my choice; change it as you like.

Instead of lines 885 to 891:
```rms
create_object RELIC {
  number_of_objects 5
  max_distance_to_other_zones 1
  min_distance_group_placement 1
  temp_min_distance_group_placement 10
  layer_to_place_on BEACH_BUILDABLE
  set_scaling_to_map_size
}
```

---

### 539

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 5 gold piles here, not 7. Every player should have 6 stone piles here, not 5.
>
> The script has 25,071 characters in 1,134 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-89 <LAND_GENERATION>: 2 blocks, 0 `if`
> 90-132 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 133-143 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 144-1110 <OBJECTS_GENERATION>: 57 blocks, 16 `if`
>   ... more ...
>   423-425 if SPLITNOMAD / STANDARD_RESOURCES
>   427 set_loose_grouping
>   428 set_gaia_object_only
>   429 set_place_for_every_player
>   430 min_distance_to_players 10
>   431 max_distance_to_players 22
>   432 }
>   433-456 if DEATH_MATCH / else
>   458-460 if SPLITNOMAD / STANDARD_RESOURCES
>   462-476 if DEATH_MATCH / else
>   478-480 if SPLITNOMAD / STANDARD_RESOURCES
>   482-496 if DEATH_MATCH / else
>   498-500 if SPLITNOMAD / STANDARD_RESOURCES
>   502-514 if DEATH_MATCH / else
>   516-518 if SPLITNOMAD / STANDARD_RESOURCES
>   520-525 create_object SCOUT for every player
>   526 max_distance_to_other_zones 7
>   527 }
>   529-539 create_object FORAGE for every player
>   540-552 if LARGE_MAP: FORAGE
>   554-566 if HUGE_MAP: FORAGE
>   568-580 if GIGANTIC_MAP: FORAGE
>   583-594 create_object GOLD for every player
>   597-608 create_object STONE for every player
>   611-621 create_object FORAGE for every player
>   624-632 create_object SHEEP for every player
>   635-644 create_object SHEEP for every player
>   647-657 create_object DEER for every player
>   660-667 create_object BOAR for every player
>   668 if TINY_MAP
>     669-679 create_object GOLD
>     681-691 create_object GOLD
>     693-703 create_object GOLD
>     705-715 create_object STONE
>     717-727 create_object STONE
>   728 elseif SMALL_MAP
>     729-739 create_object GOLD
>     741-751 create_object GOLD
>     753-763 create_object GOLD
>     765-775 create_object GOLD
>     777-787 create_object STONE
>     789-799 create_object STONE
>   800 elseif MEDIUM_MAP
>     801-811 create_object GOLD
>     813-823 create_object GOLD
>   ... more ...
> 1111-1134 <CONNECTION_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 583 to 594:
> ```rms
> create_object GOLD
> {
>   number_of_objects          7
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    8
>   max_distance_to_players    12
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
> ```
>
> Lines 597 to 608:
> ```rms
> create_object STONE
> {
>   number_of_objects          5
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    14
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object GOLD`:** `number_of_objects` was 7 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object STONE`:** `number_of_objects` was 5 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 583 to 594:
```rms
create_object GOLD
{
  number_of_objects          5
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    8
  max_distance_to_players    12
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

Instead of lines 597 to 608:
```rms
create_object STONE
{
  number_of_objects          6
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    14
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

---

### 540

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `PINE_FOREST` from 14 to 8 percent.
>
> The script has 14,656 characters in 738 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-73 <LAND_GENERATION>: 1 blocks, 1 `if`
> 74-148 <TERRAIN_GENERATION>: 8 blocks, 0 `if`
>   76-82 create_terrain MED_WATER
>   84-90 create_terrain DEEP_WATER
>   92-98 create_terrain MED_WATER
>   100-108 create_terrain PINE_FOREST
>   110-117 create_terrain GRASS3
>   119-127 create_terrain FOREST
>   129-136 create_terrain DIRT3
>   138-145 create_terrain GRASS
>   145 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 149-738 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 100 to 108:
> ```rms
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS2
>   spacing_to_other_terrain_types 5
>   land_percent 14
>   number_of_clumps 12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 14 and is now 8. It is a share of the whole map, divided among the clumps, and only ground of `GRASS2` can become wood.

Instead of lines 100 to 108:
```rms
create_terrain PINE_FOREST
{
  base_terrain GRASS2
  spacing_to_other_terrain_types 5
  land_percent 8
  number_of_clumps 12
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 541

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `INNER_FOREST` 10 tiles away from the middle of the towns.
>
> The script has 47,876 characters in 1,752 lines. What stands where:
> 1-86 before the first section: 0 blocks, 2 `if`
> 87-104 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 105-210 <LAND_GENERATION>: 6 blocks, 0 `if`
> 211-230 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 231-234 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 235-867 <TERRAIN_GENERATION>: 69 blocks, 2 `if`
>   ... more ...
>   475-481 create_terrain BASE_FOREST_BLEND
>   483-489 create_terrain BASE_FOREST_BLEND
>   491-497 create_terrain STRAGGLER_FOREST_BLEND
>   499-505 create_terrain STRAGGLER_FOREST_BLEND
>   507-513 create_terrain STRAGGLER_FOREST_BLEND
>   515-521 create_terrain STRAGGLER_FOREST_BLEND
>   523-528 create_terrain BASE_TERRAIN
>   530-535 create_terrain BASE_TERRAIN
>   537-542 create_terrain BASE_TERRAIN
>   544-549 create_terrain BASE_TERRAIN
>   551-558 create_terrain BASE_BLEND_A
>   560-567 create_terrain BASE_BLEND_B
>   569-576 create_terrain BASE_BLEND_C
>   578-610 if COLLAPSE: BASE_FOREST_VARIATION
>   612-618 create_terrain BASE_FOREST_VARIATION
>   620-626 create_terrain BASE_FOREST
>   628 if COLLAPSE
>     629-636 create_terrain BASE_FOREST_BLEND
>     638-645 create_terrain BASE_FOREST_BLEND
>     647-654 create_terrain BASE_FOREST_BLEND
>     656-663 create_terrain BASE_FOREST_BLEND
>     665-672 create_terrain BASE_FOREST_BLEND
>     674-681 create_terrain BASE_FOREST_BLEND
>     683-690 create_terrain BASE_FOREST_BLEND
>     692-699 create_terrain BASE_FOREST_BLEND
>   700 endif of COLLAPSE
>   702-712 if DEATH_MATCH / else: WATER_A
>   714-721 create_terrain MIDDLE_TERRAIN_BLEND_A
>   723-730 create_terrain MIDDLE_TERRAIN_BLEND_B
>   732-739 create_terrain MIDDLE_TERRAIN_BLEND_C
>   741-749 create_terrain SPAWN_TERRAIN
>   751-756 create_terrain INNER_FOREST
>   758-765 create_terrain INNER_TERRAIN_BLEND_A
>   767-774 create_terrain INNER_TERRAIN_BLEND_B
>   776-783 create_terrain INNER_TERRAIN_BLEND_C
>   785-791 create_terrain INNER_FOREST_BLEND
>   793-799 create_terrain INNER_FOREST_BLEND
>   801-807 create_terrain INNER_FOREST_BLEND
>   809-815 create_terrain INNER_FOREST_BLEND
>   817-824 create_terrain CORNER_FOREST
>   826-833 create_terrain CORNER_FOREST
>   835-842 create_terrain CORNER_FOREST
>   844-850 create_terrain CORNER_VARIATION_A
>   852-858 create_terrain CORNER_VARIATION_B
>   860-866 create_terrain CORNER_VARIATION_B
> 868-884 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 885-1752 <OBJECTS_GENERATION>: 26 blocks, 4 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_DISTANCE = 0, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, PREDATOR_GROUPS = 0, RESOURCE_RESTRICTION = 2, RESOURCE_SPACING_FAR = 18, RESOURCE_SPACING_DEFAULT = 10, PRELIMINARIES, CONFINED_INCREASE = 1, WATER_DEFAULT, INNER_FOREST_BLEND = 76, INNER_FOREST = 92.
>
> Actor areas that are taken: 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1045 (HUNTABLE_B), 1060 (FURBEARER_B), 8000 (ROCK_A), 8001 (GRASS_SINGLE_GREEN), 8002 (GRASS_SINGLE_GREEN), 8003 (GRASS_SINGLE_GREEN), 8004 (GRASS_SINGLE_GREEN), 8005 (GRASS_SINGLE_GREEN), 8006 (GRASS_SINGLE_GREEN), 8007 (SEA_ROCKS_A), 8008 (TREE_REEDS).
>
> Lines 751 to 756:
> ```rms
>   create_terrain INNER_FOREST
>   {
>     base_terrain INNER_TERRAIN
>     number_of_tiles (240 * MAPSCALE_SIDE)
>     number_of_clumps (14 * MAPSCALE_SIDE)
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 10` keeps this wood about 10 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 751 to 756:
```rms
  create_terrain INNER_FOREST
  {
    base_terrain INNER_TERRAIN
    number_of_tiles (240 * MAPSCALE_SIDE)
    number_of_clumps (14 * MAPSCALE_SIDE)
    set_avoid_player_start_areas 10
  }
```

---

### 542

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Sometimes `BASE_FOREST` grows right beside my Town Center. Stop that.
>
> The script has 179,038 characters in 6,184 lines. What stands where:
> 1-1899 before the first section: 0 blocks, 75 `if`
> 1900-2218 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2219-2317 <LAND_GENERATION>: 2 blocks, 1 `if`
> 2318-2377 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2378-2634 <TERRAIN_GENERATION>: 21 blocks, 2 `if`
>   2379-2395 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2397 if ENABLE_PROTOTYPE
>     2398-2406 create_terrain CORNER_FOREST
>     2408-2416 create_terrain CORNER_FOREST
>     2418-2426 create_terrain CORNER_FOREST
>     2428-2436 create_terrain CORNER_FOREST
>     2438-2443 create_terrain CORNER_TERRAIN
>     2445-2450 create_terrain CORNER_TERRAIN
>     2452-2457 create_terrain CORNER_TERRAIN
>     2459-2464 create_terrain CORNER_TERRAIN
>   2465 endif of ENABLE_PROTOTYPE
>   2467-2473 create_terrain CANAL_INNER
>   2475-2481 create_terrain SPAWN_TERRAIN
>   2483-2505 create_terrain SPAWN_FOREST
>   2507-2513 create_terrain CANAL_TERRAIN_BLEND
>   2515-2523 create_terrain BASE_FOREST
>   2525-2532 create_terrain SPAWN_BLEND_A
>   2534-2541 create_terrain SPAWN_BLEND_B
>   2543-2550 create_terrain SPAWN_BLEND_A
>   2552-2559 create_terrain SPAWN_BLEND_B
>   2561-2568 create_terrain BASE_BLEND_A
>   2570-2577 create_terrain BASE_BLEND_B
>   2579-2586 create_terrain BASE_BLEND_C
>   2588-2624 if ENABLE_PROTOTYPE: WATER_A, CORNER_BLEND_A, CORNER_BLEND_B, CORNER_BLEND_C
>   2626-2633 create_terrain SPAWN_TERRAIN
> 2635-2645 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2646-6184 <OBJECTS_GENERATION>: 116 blocks, 56 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D, SYMBIOSIS_C.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 2515 to 2523:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 3
>     number_of_clumps 18
>     clumping_factor 60
>     set_scale_by_groups
>     spacing_to_other_terrain_types 4
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 10` keeps this wood about 10 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition. The number is my choice; change it as you like.

Instead of lines 2515 to 2523:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 3
    number_of_clumps 18
    clumping_factor 60
    set_scale_by_groups
    spacing_to_other_terrain_types 4
    set_avoid_player_start_areas 10
  }
```

---

### 543

> **They ask:** Bring the berry bushes farther from the towns.
>
> > *[Map of 7,912 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 10 to 13 tiles and is now 16 to 19. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

This goes out:

```rms
create_object FORAGE
{
number_of_objects 6
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 13
min_distance_group_placement 5
}
```

and this comes in:

```rms
create_object FORAGE
{
number_of_objects 6
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 16
max_distance_to_players 19
min_distance_group_placement 5
}
```

All else stays as it was. I have read it, not played it.

---

### 544

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want fewer but larger woods. Look at `PINE_FOREST`.
>
> The script has 13,214 characters in 643 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-22 <LAND_GENERATION>: 1 blocks, 0 `if`
> 23-53 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
>   25-34 create_terrain PINE_FOREST
>   36-42 create_terrain LEAVES
>   44-50 create_terrain WATER
>   50 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 54-643 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 25 to 34:
> ```rms
>   create_terrain PINE_FOREST
>   {
>   base_terrain GRASS2
>     land_percent 14
>     number_of_clumps 25
>     clumping_factor 15
>     spacing_to_other_terrain_types 4
>     set_avoid_player_start_areas
>     set_scale_by_groups
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 25 and is now 8. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 25 to 34:
```rms
  create_terrain PINE_FOREST
  {
  base_terrain GRASS2
    land_percent 14
    number_of_clumps 8
    clumping_factor 15
    spacing_to_other_terrain_types 4
    set_avoid_player_start_areas
    set_scale_by_groups
  }
```

---

### 545

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little land of their own. Every player should have 5 berry bushes here, not 6.
>
> The script has 16,874 characters in 833 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-46 <LAND_GENERATION>: 3 blocks, 0 `if`
>   8 base_terrain DESERT
>   10-17 create_player_lands
>   19-31 create_land
>   33-45 create_land
> 47-76 <TERRAIN_GENERATION>: 2 blocks, 1 `if`
> 77-833 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>   77 #define TCMODE
>   78-84 create_object TOWN_CENTER for every player
>   84 #define INGENTING #define NORMALVILLS
>   85-90 create_object VILLAGER for every player
>   91-110 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   111 #define NIC
>   112-116 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   117 #define HOVINKO
>   118-123 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   125 #const STORMY_DOG 862
>   126-150 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   152-158 create_object DORADO
>   159-165 create_object TUNA
>   166-172 create_object SNAPPER
>   173-190 dice: 2 chances
>   192-198 create_object SHORE_FISH
>   199-205 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   207-225 create_object DORADO
>   226-244 create_object TUNA
>   245-263 create_object SNAPPER
>   264-305 dice: 2 chances
>   307-313 create_object SHORE_FISH
>   314-319 create_object RELIC
>   320-323 dice: AMERICANSTYLE, EUROPEANSTYLE
>   325-333 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   335-337 if SPLITNOMAD / STANDARD_RESOURCES
>   339-354 if DEATH_MATCH / else
>   356-358 if SPLITNOMAD / STANDARD_RESOURCES
>   360-383 if DEATH_MATCH / else
>   385-387 if SPLITNOMAD / STANDARD_RESOURCES
>   389-403 if DEATH_MATCH / else
>   405-407 if SPLITNOMAD / STANDARD_RESOURCES
>   409-423 if DEATH_MATCH / else
>   425-427 if SPLITNOMAD / STANDARD_RESOURCES
>   429-441 if DEATH_MATCH / else
>   443-445 if SPLITNOMAD / STANDARD_RESOURCES
>   447-452 create_object SCOUT for every player
>   454-463 create_object SHEEP for every player
>   465-474 create_object SHEEP for every player
>   476-485 create_object SHEEP for every player
>   487-496 create_object DEER for every player
>   498-507 create_object BOAR for every player
>   509-518 create_object BOAR for every player
>   521-532 create_object GOLD for every player
>   535-546 create_object GOLD for every player
>   ... more ...
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 10 to 17:
> ```rms
> create_player_lands
> {
>   terrain_type DIRT
>   land_percent 30
> base_size 14
>   border_fuzziness 15
>   clumping_factor 20
> }
> ```
>
> Lines 593 to 603:
> ```rms
> create_object FORAGE
> {
>   number_of_objects          6
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    12
>   min_distance_group_placement  6
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_player_lands`:** `land_percent` was 30 and is now 39. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.
- **`create_object FORAGE`:** `number_of_objects` was 6 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 10 to 17:
```rms
create_player_lands
{
  terrain_type DIRT
  land_percent 39
base_size 14
  border_fuzziness 15
  clumping_factor 20
}
```

Instead of lines 593 to 603:
```rms
create_object FORAGE
{
  number_of_objects          5
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

---

### 546

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills are too high.
>
> The script has 22,803 characters in 1,130 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-69 <LAND_GENERATION>: 1 blocks, 0 `if`
> 70-179 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
> 180-1111 <OBJECTS_GENERATION>: 41 blocks, 24 `if`
> 1112-1122 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   1114-1121 create_elevation 7
> 1123-1130 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: LOW_FOOD, MED_FOOD, MED_STONE, MED_GOLD, LOW_STONE, LOW_GOLD, HIGH_STONE, HIGH_GOLD, HIGH_FOOD.
>
> Lines 1114 to 1121:
> ```rms
> create_elevation        7
> {
>   base_terrain                GRASS
>   number_of_clumps     14
>   number_of_tiles     3000
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 7 and is now 4. The number is my choice; change it as you like.

Instead of lines 1114 to 1121:
```rms
create_elevation        4
{
  base_terrain                GRASS
  number_of_clumps     14
  number_of_tiles     3000
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 547

> **They ask:** Every player should have 5 boars here, not 2.
>
> > *[Map of 7,168 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 2 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object BOAR {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 20
}
```

and this comes in:

```rms
create_object BOAR {
  number_of_objects 5
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 20
}
```

All else stays as it was. I have read it, not played it.

---

### 548

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 16 to 28 tiles from the town.
>
> The script has 16,824 characters in 817 lines. What stands where:
> 1-3 before the first section: 0 blocks, 0 `if`
> 4-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-18 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 19-90 <LAND_GENERATION>: 3 blocks, 1 `if`
> 91-226 <TERRAIN_GENERATION>: 2 blocks, 4 `if`
> 227-800 <OBJECTS_GENERATION>: 20 blocks, 18 `if`
>   235-241 create_object TOWN_CENTER for every player
>   243-248 create_object VILLAGER for every player
>   250-256 create_object SCOUT for every player
>   257-279 if REGICIDE: VILLAGER, KING, CASTLE
>   281-285 dice: RELICCOOL, RELICFEW, RELICBAD
>   287-317 create_object RELIC
>   321 #include_drs land_and_water_resources.inc 54102
>   323-333 create_object SHEEP for every player
>   334-358 if DESERT_MAP / FROZEN_MAP / else: PALMTREE, SNOWPINETREE, OAKTREE
>   360-366 create_object DORADO
>   368-374 create_object SNAPPER
>   376-382 create_object SHORE_FISH
>   385-395 create_object FORAGE for every player
>   397-406 create_object SHEEP for every player
>   408-417 create_object SHEEP for every player
>   419-428 create_object DEER for every player
>   430-439 create_object BOAR for every player
>   442-454 create_object GOLD for every player
>   456-467 create_object GOLD for every player
>   470-481 create_object GOLD for every player
>   484-495 create_object STONE for every player
>   498-509 create_object STONE for every player
>   510-522 if TINY_MAP: GOLD
>   524-535 if SMALL_MAP: GOLD
>   537-549 if MEDIUM_MAP: GOLD
>   551-563 if LARGE_MAP: GOLD
>   565-577 if HUGE_MAP: GOLD
>   579-591 if GIGANTIC_MAP: GOLD
>   593-605 if TINY_MAP: STONE
>   607-619 if SMALL_MAP: STONE
>   621-633 if MEDIUM_MAP: STONE
>   635-647 if LARGE_MAP: STONE
>   649-661 if HUGE_MAP: STONE
>   663-675 if GIGANTIC_MAP: STONE
>   677-689 if LARGE_MAP: FORAGE
>   691-703 if HUGE_MAP: FORAGE
>   705-717 if GIGANTIC_MAP: FORAGE
>   719-727 create_object WOLF for every player
>   729-739 create_object WOLF
>   740-797 if DESERT_MAP / FROZEN_MAP / else: PALMTREE, SNOWPINETREE, OAK_FOREST_TREE
> 801-817 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: RELICBAD, RELICFEW, RELICCOOL, FROZEN_MAP, DESERT_MAP, TURK_OASIS.
>
> Lines 419 to 428:
> ```rms
> create_object DEER
> {
> number_of_objects 4
> number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 22
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 10 to 22 tiles and is now 16 to 28. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 419 to 428:
```rms
create_object DEER
{
number_of_objects 4
number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 28
}
```

---

### 549

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Sometimes `FOREST_MIDDLE` grows right beside my Town Center. Stop that.
>
> The script has 178,252 characters in 6,134 lines. What stands where:
> 1-1890 before the first section: 0 blocks, 75 `if`
> 1891-2177 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2178-2224 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2225-2273 <ELEVATION_GENERATION>: 6 blocks, 0 `if`
> 2274-2455 <TERRAIN_GENERATION>: 18 blocks, 1 `if`
>   2275-2291 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2293-2299 create_terrain MIDDLE_SLOPE
>   2301-2308 create_terrain BASE_TOP
>   2310-2316 create_terrain BASE_TOP
>   2318-2326 create_terrain FOREST_BASE
>   2328-2334 create_terrain MIDDLE_TERRAIN
>   2336-2344 create_terrain FOREST_MIDDLE
>   2346-2353 create_terrain BASE_BLEND_A
>   2355-2362 create_terrain BASE_BLEND_B
>   2364-2371 create_terrain BASE_BLEND_C
>   2373-2380 create_terrain MIDDLE_BLEND_A
>   2382-2389 create_terrain MIDDLE_BLEND_B
>   2391-2398 create_terrain MIDDLE_BLEND_C
>   2400-2408 create_terrain SLOPE_BLEND
>   2410-2418 create_terrain MIDDLE_TERRAIN
>   2420-2427 create_terrain SLOPE_BLEND
>   2429-2436 create_terrain MIDDLE_TERRAIN
>   2438-2445 create_terrain SNOW_LIGHT
>   2447-2454 create_terrain SNOW_LIGHT
> 2456-2466 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2467-6134 <OBJECTS_GENERATION>: 114 blocks, 54 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D, SYMBIOSIS_C.
>
> Actor areas that are taken: 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 2336 to 2344:
> ```rms
>   create_terrain FOREST_MIDDLE
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 3
>     number_of_clumps 10
>     clumping_factor 80
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition. The number is my choice; change it as you like.

Instead of lines 2336 to 2344:
```rms
  create_terrain FOREST_MIDDLE
  {
    base_terrain MIDDLE_TERRAIN
    land_percent 3
    number_of_clumps 10
    clumping_factor 80
    set_scale_by_groups
    spacing_to_other_terrain_types 1
    set_avoid_player_start_areas 12
  }
```

---

[Next page](tune_v1_26.md)
