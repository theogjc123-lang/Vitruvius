# For the next class: small wishes about a real map, number by number, page 7 of 30

### 130

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little land of their own.
>
> The script has 18,736 characters in 911 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-23 <LAND_GENERATION>: 1 blocks, 0 `if`
>   10 base_terrain GRASS
>   12-21 create_player_lands
> 24-114 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
> 115-136 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 137-156 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 157-911 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 12 to 21:
> ```rms
> create_player_lands
> {
>   terrain_type          GRASS
>   land_percent          25
>   base_size            9
>   other_zone_avoidance_distance  7
>   border_fuzziness        15
>   clumping_factor          15
>   set_zone_by_team
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 25 and is now 35. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

Instead of lines 12 to 21:
```rms
create_player_lands
{
  terrain_type          GRASS
  land_percent          35
  base_size            9
  other_zone_avoidance_distance  7
  border_fuzziness        15
  clumping_factor          15
  set_zone_by_team
}
```

---

### 131

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `BASE_FOREST` 12 tiles away from the middle of the towns.
>
> The script has 82,141 characters in 2,201 lines. What stands where:
> 1-287 before the first section: 0 blocks, 2 `if`
> 288-304 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 305-521 <LAND_GENERATION>: 130 blocks, 2 `if`
> 522-558 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 559-562 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 563-1498 <TERRAIN_GENERATION>: 108 blocks, 0 `if`
>   ... more ...
>   1129 if COLLAPSE
>     1130-1136 create_terrain MIDDLE_EDGE
>     1138-1144 create_terrain MIDDLE_EDGE
>     1146-1152 create_terrain MIDDLE_EDGE
>     1154-1160 create_terrain MIDDLE_EDGE
>     1162-1168 create_terrain MIDDLE_EDGE
>     1170-1176 create_terrain MIDDLE_EDGE
>     1178-1184 create_terrain MIDDLE_EDGE
>     1186-1192 create_terrain MIDDLE_EDGE
>     1194-1200 create_terrain MIDDLE_EDGE
>     1202-1208 create_terrain MIDDLE_EDGE
>     1210-1216 create_terrain MIDDLE_EDGE
>     1218-1224 create_terrain MIDDLE_EDGE
>     1226-1232 create_terrain MIDDLE_EDGE
>     1234-1240 create_terrain MIDDLE_EDGE
>     1242-1248 create_terrain MIDDLE_EDGE
>     1250-1256 create_terrain MIDDLE_EDGE
>     1258-1264 create_terrain MIDDLE_EDGE
>     1266-1272 create_terrain MIDDLE_EDGE
>     1274-1280 create_terrain MIDDLE_EDGE
>     1282-1288 create_terrain MIDDLE_EDGE
>     1290-1296 create_terrain MIDDLE_EDGE
>     1298-1304 create_terrain MIDDLE_EDGE
>     1306-1312 create_terrain MIDDLE_EDGE
>     1314-1320 create_terrain MIDDLE_EDGE
>   1321 endif of COLLAPSE
>   1323-1331 create_terrain MIDDLE_FOREST
>   1333-1340 create_terrain MIDDLE_BLEND_A
>   1342-1349 create_terrain MIDDLE_BLEND_D
>   1351-1358 create_terrain MIDDLE_BLEND_E
>   1360-1367 create_terrain MIDDLE_BLEND_F
>   1369-1376 create_terrain MIDDLE_BLEND_G
>   1378-1385 create_terrain MIDDLE_BLEND_B
>   1387-1394 create_terrain MIDDLE_BLEND_C
>   1396-1403 create_terrain MIDDLE_EDGE
>   1405-1413 create_terrain BASE_FOREST
>   1415-1423 create_terrain BASE_BLEND_A
>   1425-1434 create_terrain BASE_BLEND_B
>   1436-1445 create_terrain BASE_BLEND_C
>   1447-1455 create_terrain BASE_BLEND_D
>   1457-1463 create_terrain SPAWN_FADE
>   1465-1471 create_terrain SPAWN_BLEND
>   1473-1479 create_terrain CIRCLE_TERRAIN_VARIATION
>   1481-1488 create_terrain BASE_TERRAIN
>   1490-1497 create_terrain CIRCLE_TERRAIN
> 1499-2201 <OBJECTS_GENERATION>: 16 blocks, 13 `if`
>
> Names that exist: AESTHETICS, LIMITED_LUMBER_CAMPS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, STRAGGLER_GROUPS = 16, LUREABLE_SPACING = 12, LUREABLE_DISTANCE = 12, HUNTABLE_SMALL_CAA_A = 7000, HUNTABLE_CAA_A = 7000, HUNTABLE_SMALL_DISTANCE = 12, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_DISTANCE = 12, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 4.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1045 (HUNTABLE_B), 1500 (RELIC), 8000 (PAGODA_B), 8001 (RUGS), 8002 (BARRELS), 8004 (PLANT_WEEDS), 8003 (ROCK), 0 (STUMP).
>
> Lines 1405 to 1413:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
>     spacing_to_other_terrain_types 6
>     terrain_mask 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 1405 to 1413:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 2
    number_of_clumps 16
    set_scale_by_groups
    spacing_to_other_terrain_types 6
    terrain_mask 2
    set_avoid_player_start_areas 12
  }
```

---

### 132

> **They ask:** Keep `FOREST` 10 tiles away from the middle of the towns.
>
> > *[Map of 10,448 characters, whole in the lesson itself.]*

**Vitruvius:** `set_avoid_player_start_areas 10` keeps this wood about 10 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

This goes out:

```rms
create_terrain FOREST
{
base_terrain LEAVES
land_percent 4
number_of_clumps 85
spacing_to_other_terrain_types 3
height_limits 0 0
}
```

and this comes in:

```rms
create_terrain FOREST
{
base_terrain LEAVES
land_percent 4
number_of_clumps 85
spacing_to_other_terrain_types 3
height_limits 0 0
set_avoid_player_start_areas 10
}
```

All else stays as it was. I have read it, not played it.

---

### 133

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep the relics 30 tiles apart.
>
> The script has 16,634 characters in 801 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-70 <LAND_GENERATION>: 2 blocks, 0 `if`
> 71-250 <TERRAIN_GENERATION>: 2 blocks, 5 `if`
> 251-775 <OBJECTS_GENERATION>: 28 blocks, 12 `if`
>   255-261 create_object TOWN_CENTER for every player
>   263-268 create_object VILLAGER for every player
>   270-276 create_object SCOUT for every player
>   278 if DESERT_MAP
>     279-287 create_object PALMTREE for every player
>     288-296 create_object PALMTREE for every player
>   297 elseif ALPINE_MAP
>     298-306 create_object PINETREE for every player
>     307-315 create_object PINETREE for every player
>   316 elseif ASIAN_MAP
>     317-325 create_object BAMBOO_TREE for every player
>     326-334 create_object PINETREE for every player
>   335 else
>     336-344 create_object OAKTREE for every player
>     345-353 create_object OAKTREE for every player
>   354 endif of DESERT_MAP
>   358-380 if REGICIDE: VILLAGER, KING, CASTLE
>   384-394 create_object FORAGE for every player
>   398-407 create_object GOLD for every player
>   411-420 create_object STONE for every player
>   424-432 create_object SHEEP for every player
>   434-442 create_object SHEEP for every player
>   444-454 create_object DEER for every player
>   456-460 create_object HAWK
>   462-486 if DESERT_MAP / ALPINE_MAP / else: PALMTREE, PINETREE, OAKTREE
>   488-540 if DESERT_MAP / ALPINE_MAP / else: DORADO, SNAPPER, SALMON, TUNA
>   542-548 create_object SHORE_FISH
>   550-558 create_object MARLIN1
>   560-568 create_object MARLIN2
>   573-579 create_object RELIC
>   581-589 create_object BOAR
>   591-598 create_object SHEEP
>   600-611 create_object GOLD
>   613-624 create_object STONE
>   626-637 create_object FORAGE
>   639-647 create_object WOLF
>   651-662 if LARGE_MAP: FORAGE
>   664-675 if HUGE_MAP: FORAGE
>   677-688 if GIGANTIC_MAP: FORAGE
>   690-702 if LARGE_MAP: GOLD
>   704-716 if HUGE_MAP: GOLD
>   718-730 if GIGANTIC_MAP: GOLD
>   732-744 if LARGE_MAP: STONE
>   746-758 if HUGE_MAP: STONE
>   760-772 if GIGANTIC_MAP: STONE
> 776-793 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 794-801 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: ALPINE_MAP, DESERT_MAP.
>
> Lines 573 to 579:
> ```rms
> create_object RELIC
> {
>    number_of_objects             5
>    min_distance_to_players       25
>    temp_min_distance_group_placement 20
> place_on_specific_land_id     21
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `temp_min_distance_group_placement` was 20 and is now 30. It keeps the relics apart from each other, and troubles nothing that is placed later.

Instead of lines 573 to 579:
```rms
create_object RELIC
{
   number_of_objects             5
   min_distance_to_players       25
   temp_min_distance_group_placement 30
place_on_specific_land_id     21
}
```

---

### 134

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `FOREST` 15 tiles away from the middle of the towns.
>
> The script has 21,201 characters in 1,015 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-135 <LAND_GENERATION>: 2 blocks, 6 `if`
> 136-162 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
>   138-144 create_terrain MED_WATER
>   146-152 create_terrain DEEP_WATER
>   154-161 create_terrain FOREST
> 163-236 <ELEVATION_GENERATION>: 0 blocks, 7 `if`
> 237-1015 <OBJECTS_GENERATION>: 18 blocks, 25 `if`
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Lines 154 to 161:
> ```rms
> create_terrain FOREST
> {
>   base_terrain                   GRASS
>   spacing_to_other_terrain_types 5
>   land_percent                   12
>   number_of_clumps               10
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 154 to 161:
```rms
create_terrain FOREST
{
  base_terrain                   GRASS
  spacing_to_other_terrain_types 5
  land_percent                   12
  number_of_clumps               10
  set_scale_by_groups
  set_avoid_player_start_areas 15
}
```

---

### 135

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 49 percent of the map, not 70.
>
> The script has 17,374 characters in 841 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-21 <LAND_GENERATION>: 1 blocks, 0 `if`
>   8 base_terrain FOREST
>   10-19 create_player_lands
> 22-38 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 39-823 <OBJECTS_GENERATION>: 24 blocks, 29 `if`
> 824-841 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FOREST__, PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 10 to 19:
> ```rms
> create_player_lands
> {
>      terrain_type GRASS
>      land_percent 70
>      base_size 12
>      border_fuzziness 20
>      clumping_factor 2
> set_zone_by_team
> other_zone_avoidance_distance 20
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 70 and is now 49. That is for all players together: with eight, each has an eighth of it.

Instead of lines 10 to 19:
```rms
create_player_lands
{
     terrain_type GRASS
     land_percent 49
     base_size 12
     border_fuzziness 20
     clumping_factor 2
set_zone_by_team
other_zone_avoidance_distance 20
}
```

---

### 136

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Sometimes `BASE_FOREST` grows right beside my Town Center. Stop that. Keep the relics 44 tiles apart.
>
> The script has 41,712 characters in 1,494 lines. What stands where:
> 1-78 before the first section: 0 blocks, 2 `if`
> 79-95 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 96-296 <LAND_GENERATION>: 7 blocks, 0 `if`
> 297-306 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 307-310 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 311-537 <TERRAIN_GENERATION>: 25 blocks, 0 `if`
>   312 #include_drs includes/colour.inc
>   313 color_correction COLOUR_MOOD
>   315-322 create_terrain WATER_SHALLOW
>   324-331 create_terrain HILL_TERRAIN
>   333-340 create_terrain HILL_TERRAIN
>   342-349 create_terrain BASE_BLEND_A
>   351-359 create_terrain BASE_TERRAIN
>   361-368 create_terrain BASE_TERRAIN
>   370-377 create_terrain BASE_BLEND_A
>   379-386 create_terrain BASE_BLEND_B
>   388-395 create_terrain BASE_BLEND_A
>   397-404 create_terrain BASE_BLEND_B
>   406-413 create_terrain SPAWN_TERRAIN
>   415-423 create_terrain SPAWN_TERRAIN
>   425-432 create_terrain SPAWN_TERRAIN
>   434-441 create_terrain SPAWN_TERRAIN
>   443-450 create_terrain HILL_TERRAIN
>   452-459 create_terrain BASE_FOREST
>   461-468 create_terrain BASE_BLEND_A
>   470-477 create_terrain BASE_BLEND_B
>   479-486 create_terrain BASE_BLEND_C
>   488-495 create_terrain BASE_BLEND_D
>   497-503 create_terrain SPAWN_BLEND_A
>   505-511 create_terrain SPAWN_BLEND_B
>   513-519 create_terrain SPAWN_BLEND_C
>   521-528 create_terrain WATER_MEDIUM
>   530-536 create_terrain WATER_SHALLOW
> 538-549 <CONNECTION_GENERATION>: 0 blocks, 1 `if`
> 550-1494 <OBJECTS_GENERATION>: 36 blocks, 5 `if`
>   551 if TERRAIN_DEBUGGING
>   552 else
>     553 #define PRELIMINARIES
>     554-601 if PRELIMINARIES: PLACEHOLDER_GENERIC
>     603 #include_drs includes/town_centres.inc
>     604 #include_drs includes/villagers.inc
>     605 #include_drs includes/scouts.inc
>     606 #include_drs includes/walls.inc
>     608 #include_drs includes/defend_wonder.inc
>     609 #include_drs includes/regicide.inc
>     610 #include_drs includes/capture_relic.inc
>     612-639 if NOMAD_START / else
>     641 if INFINITE_RESOURCES
>     642 else
>       643-709 create_object GOLD
>       711-719 create_object PLACEHOLDER_GENERIC
>       721-787 create_object STONE
>       789-797 create_object PLACEHOLDER_GENERIC
>       799-816 create_object HUNTABLE_B
>       818-835 create_object HUNTABLE_B
>     836 endif of INFINITE_RESOURCES
>     838-844 if DEATH_MATCH / else
>     846 #include_drs includes/neritic.inc
>     848-857 create_object OYSTERS
>     859-868 create_object OYSTERS
>     870-881 create_object OYSTERS
>     883-895 create_object OYSTERS
>     897-909 create_object OYSTERS
>     911-923 create_object OYSTERS
>     925-937 create_object OYSTERS
>     939 #const FRESHWATER_COUNT 1024
>     941 #include_drs includes/aquatic_freshwater.inc
>     943 #const SALTWATER_COUNT 0
>     945 #include_drs includes/aquatic_saltwater.inc
>     947-952 if DEATH_MATCH / else
>     954-969 create_object RELIC
>     971 #include_drs includes/remote_resources.inc
>     973 #define EXTRA_STUFF
>     974 if EXTRA_STUFF
>       975 if EMPIRE_WARS_MODE
>         976 #define EMPIRE_WARS_FORAGERS
>         978 #include_drs includes/empire_wars.inc
>         979 #include_drs includes/empire_food.inc
>         980 #include_drs includes/empire_gold.inc
>         983-991 if LIMITED_LUMBER_CAMPS / else
>   ... more ...
>
> Names that exist: AESTHETICS, LUMBER_CAMP_DISTANCE = 30, LUMBER_CAMP_ACTOR_AREA = 4, LUMBER_CAMP_SPACING = 4, LUMBERJACK_COUNT = 4, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 1024, PREDATOR_DISTANCE = 46, HERDABLE_STARTING_COUNT_FOUR, STONE_PRIMARY, STONE_PRIMARY_CAA_A = 7000, GOLD_PRIMARY, GOLD_PRIMARY_CAA_A = 7000, GOLD_PRIMARY_SIZE = 4.
>
> Actor areas that are taken: 1045 (HUNTABLE_B), 1210 (OYSTERS), 1211 (OYSTERS), 1500 (RELIC), 5030 (LUMBER_CAMP), 5031 (VILLAGER), 15030 (PLACEHOLDER_GENERIC), 5032 (LUMBER_CAMP), 5033 (VILLAGER), 15032 (PLACEHOLDER_GENERIC), 5034 (LUMBER_CAMP), 5035 (VILLAGER), 15034 (PLACEHOLDER_GENERIC), 8000 (SEA_ROCKS_A), 8001 (BARRELS), 8002 (PLANT_SHRUB).
>
> Lines 452 to 459:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 10
>     number_of_clumps 40
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
> ```
>
> Lines 954 to 969:
> ```rms
>     create_object RELIC
>     {
>       number_of_objects 1024
>       temp_min_distance_group_placement 32
>       terrain_to_place_on HILL_TERRAIN
>       actor_area_to_place_in 7002 /* Base Terrain, Major */
>
>       actor_area 1500
>       actor_area_radius 1
>
>       avoid_actor_area 7001 /* Base Terrain, Minor */
>
>       avoid_actor_area 10102 /* Minimum Primary Forage Bush Distance */
>       avoid_actor_area 10202 /* Minimum Primary Gold Distance */
>       avoid_actor_area 10302 /* Minimum Primary Stone Distance */
>     }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_terrain BASE_FOREST`:** `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition. The number is my choice; change it as you like.
- **`create_object RELIC`:** `temp_min_distance_group_placement` was 32 and is now 44. It keeps the relics apart from each other, and troubles nothing that is placed later.

Instead of lines 452 to 459:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 10
    number_of_clumps 40
    set_scale_by_groups
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas 12
  }
```

Instead of lines 954 to 969:
```rms
    create_object RELIC
    {
      number_of_objects 1024
      temp_min_distance_group_placement 44
      terrain_to_place_on HILL_TERRAIN
      actor_area_to_place_in 7002 /* Base Terrain, Major */

      actor_area 1500
      actor_area_radius 1

      avoid_actor_area 7001 /* Base Terrain, Minor */

      avoid_actor_area 10102 /* Minimum Primary Forage Bush Distance */
      avoid_actor_area 10202 /* Minimum Primary Gold Distance */
      avoid_actor_area 10302 /* Minimum Primary Stone Distance */
    }
```

---

### 137

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: No wolves within 30 tiles of a town. More cliffs, please.
>
> The script has 16,634 characters in 801 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-70 <LAND_GENERATION>: 2 blocks, 0 `if`
> 71-250 <TERRAIN_GENERATION>: 2 blocks, 5 `if`
> 251-775 <OBJECTS_GENERATION>: 28 blocks, 12 `if`
>   255-261 create_object TOWN_CENTER for every player
>   263-268 create_object VILLAGER for every player
>   270-276 create_object SCOUT for every player
>   278 if DESERT_MAP
>     279-287 create_object PALMTREE for every player
>     288-296 create_object PALMTREE for every player
>   297 elseif ALPINE_MAP
>     298-306 create_object PINETREE for every player
>     307-315 create_object PINETREE for every player
>   316 elseif ASIAN_MAP
>     317-325 create_object BAMBOO_TREE for every player
>     326-334 create_object PINETREE for every player
>   335 else
>     336-344 create_object OAKTREE for every player
>     345-353 create_object OAKTREE for every player
>   354 endif of DESERT_MAP
>   358-380 if REGICIDE: VILLAGER, KING, CASTLE
>   384-394 create_object FORAGE for every player
>   398-407 create_object GOLD for every player
>   411-420 create_object STONE for every player
>   424-432 create_object SHEEP for every player
>   434-442 create_object SHEEP for every player
>   444-454 create_object DEER for every player
>   456-460 create_object HAWK
>   462-486 if DESERT_MAP / ALPINE_MAP / else: PALMTREE, PINETREE, OAKTREE
>   488-540 if DESERT_MAP / ALPINE_MAP / else: DORADO, SNAPPER, SALMON, TUNA
>   542-548 create_object SHORE_FISH
>   550-558 create_object MARLIN1
>   560-568 create_object MARLIN2
>   573-579 create_object RELIC
>   581-589 create_object BOAR
>   591-598 create_object SHEEP
>   600-611 create_object GOLD
>   613-624 create_object STONE
>   626-637 create_object FORAGE
>   639-647 create_object WOLF
>   651-662 if LARGE_MAP: FORAGE
>   664-675 if HUGE_MAP: FORAGE
>   677-688 if GIGANTIC_MAP: FORAGE
>   690-702 if LARGE_MAP: GOLD
>   704-716 if HUGE_MAP: GOLD
>   718-730 if GIGANTIC_MAP: GOLD
>   732-744 if LARGE_MAP: STONE
>   746-758 if HUGE_MAP: STONE
>   760-772 if GIGANTIC_MAP: STONE
> 776-793 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 794-801 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>   796 min_number_of_cliffs 3
>   797 max_number_of_cliffs 5
>   798 min_length_of_cliff 4
>   799 max_length_of_cliff 5
>   800 cliff_curliness 10
>   801 min_distance_cliffs 3
>
> Names that exist: ALPINE_MAP, DESERT_MAP.
>
> Lines 639 to 647:
> ```rms
> create_object WOLF
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_scaling_to_player_number
>   min_distance_group_placement  6
>   min_distance_to_players    25
> place_on_specific_land_id     21
> }
> ```
>
> Lines 796 to 797:
> ```rms
> min_number_of_cliffs 3
> max_number_of_cliffs 5
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object WOLF`:** `min_distance_to_players` was 25 and is now 30. They begin that far away; they may still walk nearer.
- **The cliffs:** now there are 5 to 8. The second number is 9 on purpose: **the greatest number is never reached**, so one writes one more than one wants. Cliffs do not grow with the map. The number is my choice; change it as you like.

Instead of lines 639 to 647:
```rms
create_object WOLF
{
  number_of_objects          2
  set_gaia_object_only
  set_scaling_to_player_number
  min_distance_group_placement  6
  min_distance_to_players    30
place_on_specific_land_id     21
}
```

Instead of lines 796 to 797:
```rms
min_number_of_cliffs 5
max_number_of_cliffs 9
```

---

### 138

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills should rise at most 6 steps, not 2. Sometimes `BASE_FOREST` grows right beside my Town Center. Stop that.
>
> The script has 45,084 characters in 1,312 lines. What stands where:
> 1-81 before the first section: 0 blocks, 2 `if`
> 82-121 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 122-158 <LAND_GENERATION>: 17 blocks, 0 `if`
> 159-170 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   160-169 create_elevation 2
> 171-174 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 175-436 <TERRAIN_GENERATION>: 43 blocks, 0 `if`
>   176 #include_drs includes/colour.inc
>   177 color_correction COLOUR_MOOD
>   179-186 create_terrain MIDDLE_TERRAIN
>   188-195 create_terrain PLACEHOLDER_TERRAIN_A
>   197 create_terrain BASE_TERRAIN
>   198 create_terrain BASE_TERRAIN
>   199 create_terrain BASE_TERRAIN
>   200 create_terrain BASE_TERRAIN
>   201 create_terrain BASE_TERRAIN
>   202 create_terrain BASE_TERRAIN
>   203 create_terrain BASE_TERRAIN
>   204 create_terrain BASE_TERRAIN
>   205 create_terrain BASE_TERRAIN
>   206 create_terrain BASE_TERRAIN
>   207 create_terrain BASE_TERRAIN
>   208 create_terrain BASE_TERRAIN
>   209 create_terrain BASE_TERRAIN
>   210 create_terrain BASE_TERRAIN
>   211 create_terrain BASE_TERRAIN
>   212 create_terrain BASE_TERRAIN
>   214-222 create_terrain BASE_FOREST
>   224-231 create_terrain BASE_TERRAIN
>   233-240 create_terrain BASE_TERRAIN_VARIATION_A
>   242-249 create_terrain BASE_TERRAIN_VARIATION_B
>   251-258 create_terrain BASE_BLEND_A
>   260-268 create_terrain BASE_BLEND_B
>   270-277 create_terrain BASE_BLEND_C
>   279-286 create_terrain BASE_BLEND_D
>   288-295 create_terrain BASE_BLEND_A
>   297-305 create_terrain BASE_BLEND_B
>   307-314 create_terrain BASE_BLEND_C
>   316-323 create_terrain BASE_BLEND_D
>   325-333 create_terrain BASE_BLEND_B
>   335-342 create_terrain BASE_BLEND_C
>   344-351 create_terrain BASE_BLEND_D
>   353-360 create_terrain BASE_BLEND_E
>   362-369 create_terrain BASE_BLEND_F
>   371-378 create_terrain BASE_BLEND_E
>   380-387 create_terrain BASE_BLEND_F
>   389-395 create_terrain SPAWN_BLEND_A
>   397-403 create_terrain SPAWN_BLEND_B
>   405-411 create_terrain SPAWN_BLEND_C
>   413-419 create_terrain MIDDLE_BLEND_A
>   421-427 create_terrain MIDDLE_BLEND_B
>   429-435 create_terrain MIDDLE_BLEND_C
> 437-1312 <OBJECTS_GENERATION>: 17 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_BUILDINGS_IGNORE, EMPIRE_WARS_WOOD_IGNORE, EMPIRE_WARS_GOLD_IGNORE, EMPIRE_WARS_FOOD_IGNORE, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, STRAGGLER_GROUPS = 32, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, HUNTABLE_SMALL_PLACEMENT_ID = 10205, HUNTABLE_SMALL_TIGHT_GROUPING, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 6, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1060 (FURBEARER_B), 1061 (FURBEARER_B), 1062 (FURBEARER_B), 1500 (RELIC), 8001 (STUMP), 8002 (STUMP), 8003 (FELLED_TREE), 8004 (PLANT_BUSH).
>
> Lines 160 to 169:
> ```rms
>   create_elevation 2
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     number_of_tiles (2048 * MAPSCALE_AREA)
>     number_of_clumps (24 * MAPSCALE_AREA)
>
>     spacing 3
>   }
> ```
>
> Lines 214 to 222:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 12
>     number_of_clumps 64
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>     terrain_mask 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_elevation 2`:** the number behind `create_elevation` is the greatest height. It was 2 and is now 6. Hills on little ground cannot rise so high, so a few stay lower.
- **`create_terrain BASE_FOREST`:** `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition. The number is my choice; change it as you like.

Instead of lines 160 to 169:
```rms
  create_elevation 6
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    number_of_tiles (2048 * MAPSCALE_AREA)
    number_of_clumps (24 * MAPSCALE_AREA)

    spacing 3
  }
```

Instead of lines 214 to 222:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 12
    number_of_clumps 64
    set_scale_by_groups
    spacing_to_other_terrain_types 3
    terrain_mask 2
    set_avoid_player_start_areas 15
  }
```

---

### 139

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The water has too few shore fishs.
>
> The script has 16,999 characters in 851 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-57 <LAND_GENERATION>: 2 blocks, 0 `if`
> 58-184 <TERRAIN_GENERATION>: 18 blocks, 1 `if`
> 185-851 <OBJECTS_GENERATION>: 20 blocks, 29 `if`
>   185 #define TCMODE
>   186-192 create_object TOWN_CENTER for every player
>   192 #define INGENTING #define NORMALVILLS
>   193-198 create_object VILLAGER for every player
>   199-218 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   219 #define NIC
>   220-224 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   225 #define HOVINKO
>   226-231 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   233 #const STORMY_DOG 862
>   234-258 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   260-266 create_object DORADO
>   267-273 create_object TUNA
>   274-280 create_object SNAPPER
>   281-298 dice: 2 chances
>   300-306 create_object SHORE_FISH
>   307-312 create_object RELIC
>   313-316 dice: AMERICANSTYLE, EUROPEANSTYLE
>   318-326 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   328-330 if SPLITNOMAD / STANDARD_RESOURCES
>   332-347 if DEATH_MATCH / else
>   349-351 if SPLITNOMAD / STANDARD_RESOURCES
>   353-376 if DEATH_MATCH / else
>   378-380 if SPLITNOMAD / STANDARD_RESOURCES
>   382-396 if DEATH_MATCH / else
>   398-400 if SPLITNOMAD / STANDARD_RESOURCES
>   402-416 if DEATH_MATCH / else
>   418-420 if SPLITNOMAD / STANDARD_RESOURCES
>   422-434 if DEATH_MATCH / else
>   436-438 if SPLITNOMAD / STANDARD_RESOURCES
>   440-445 create_object SCOUT for every player
>   446-455 create_object SHEEP for every player
>   457-466 create_object SHEEP for every player
>   468-477 create_object SHEEP for every player
>   479-488 create_object DEER for every player
>   490-499 create_object BOAR for every player
>   501-510 create_object BOAR for every player
>   512-523 create_object GOLD for every player
>   526-537 create_object GOLD for every player
>   540-552 create_object GOLD for every player
>   555-566 create_object STONE for every player
>   569-581 create_object STONE for every player
>   583-593 create_object FORAGE for every player
>   594-605 if TINY_MAP: GOLD
>   607-618 if SMALL_MAP: GOLD
>   ... more ...
>
> Names that exist: SNOWPINE__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 300 to 306:
> ```rms
> create_object SHORE_FISH
> {
>   number_of_objects 25
>      set_scaling_to_map_size
>      min_distance_group_placement 5
>      set_gaia_object_only
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 25 and is now 37. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

Instead of lines 300 to 306:
```rms
create_object SHORE_FISH
{
  number_of_objects 37
     set_scaling_to_map_size
     min_distance_group_placement 5
     set_gaia_object_only
}
```

---

### 140

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `FOREST` should stand in 20 pieces, not 10.
>
> The script has 16,467 characters in 798 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-19 <LAND_GENERATION>: 1 blocks, 0 `if`
> 20-40 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
>   21-30 create_terrain FOREST
>   31-37 create_terrain BEACH
>   37 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 41-798 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 21 to 30:
> ```rms
> create_terrain FOREST
> {
>      base_terrain GRASS2
>      spacing_to_other_terrain_types 4
>      land_percent 16
>      number_of_clumps 10
>      clumping_factor 20
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 10 and is now 20. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 21 to 30:
```rms
create_terrain FOREST
{
     base_terrain GRASS2
     spacing_to_other_terrain_types 4
     land_percent 16
     number_of_clumps 20
     clumping_factor 20
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

---

### 141

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills should rise at most 4 steps, not 7. The deer should lie 17 to 33 tiles from the town.
>
> The script has 11,362 characters in 544 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-28 <LAND_GENERATION>: 2 blocks, 0 `if`
> 29-35 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   30-34 create_elevation 7
> 36-59 <TERRAIN_GENERATION>: 2 blocks, 1 `if`
> 60-544 <OBJECTS_GENERATION>: 23 blocks, 16 `if`
>   60 #define TCMODE
>   61-67 create_object TOWN_CENTER for every player
>   67 #define INGENTING #define NORMALVILLS
>   68-73 create_object VILLAGER for every player
>   74-93 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   94 #define NIC
>   95-99 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   100 #define HOVINKO
>   104-112 create_object GOLD
>   113-118 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   120 #const STORMY_DOG 862
>   121-145 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   147-153 create_object DORADO
>   154-160 create_object TUNA
>   161-167 create_object SNAPPER
>   168-185 dice: 2 chances
>   187-193 create_object SHORE_FISH
>   194-199 create_object RELIC
>   200-203 dice: AMERICANSTYLE, EUROPEANSTYLE
>   205-213 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   215-217 if SPLITNOMAD / STANDARD_RESOURCES
>   219-234 if DEATH_MATCH / else
>   236-238 if SPLITNOMAD / STANDARD_RESOURCES
>   240-263 if DEATH_MATCH / else
>   265-267 if SPLITNOMAD / STANDARD_RESOURCES
>   269-283 if DEATH_MATCH / else
>   285-287 if SPLITNOMAD / STANDARD_RESOURCES
>   289-303 if DEATH_MATCH / else
>   305-307 if SPLITNOMAD / STANDARD_RESOURCES
>   309-321 if DEATH_MATCH / else
>   323-325 if SPLITNOMAD / STANDARD_RESOURCES
>   327-332 create_object SCOUT for every player
>   333-342 create_object SHEEP for every player
>   344-353 create_object SHEEP for every player
>   355-364 create_object SHEEP for every player
>   366-375 create_object DEER for every player
>   377-386 create_object BOAR for every player
>   388-397 create_object BOAR for every player
>   399-410 create_object GOLD for every player
>   413-424 create_object GOLD for every player
>   427-439 create_object GOLD for every player
>   442-453 create_object STONE for every player
>   456-468 create_object STONE for every player
>   470-480 create_object FORAGE for every player
>   481-493 if LARGE_MAP: FORAGE
>   ... more ...
>
> Names that exist: BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 30 to 34:
> ```rms
> create_elevation 7 {
>   base_terrain DIRT
>   number_of_tiles 99999
>   number_of_clumps 99999
> }
> ```
>
> Lines 366 to 375:
> ```rms
> create_object DEER
> {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_elevation 7`:** the number behind `create_elevation` is the greatest height. It was 7 and is now 4.
- **`create_object DEER`:** the ring was 14 to 30 tiles and is now 17 to 33. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 30 to 34:
```rms
create_elevation 4 {
  base_terrain DIRT
  number_of_tiles 99999
  number_of_clumps 99999
}
```

Instead of lines 366 to 375:
```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 17
  max_distance_to_players 33
}
```

---

### 142

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A few more deer for every player.
>
> The script has 15,367 characters in 762 lines. What stands where:
> 1-11 before the first section: 0 blocks, 0 `if`
> 12-17 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 18-87 <LAND_GENERATION>: 3 blocks, 1 `if`
> 88-234 <TERRAIN_GENERATION>: 2 blocks, 4 `if`
> 235-251 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 252-762 <OBJECTS_GENERATION>: 22 blocks, 17 `if`
>   254 #include_drs land_and_water_resources.inc 54102
>   258-264 create_object TOWN_CENTER for every player
>   266-271 create_object VILLAGER for every player
>   273-279 create_object SCOUT for every player
>   283-305 if REGICIDE: VILLAGER, KING, CASTLE
>   307-317 create_object SHEEP for every player
>   319-343 if DESERT_MAP / FROZEN_MAP / else: PALMTREE, SNOWPINETREE, OAKTREE
>   345-351 create_object DORADO
>   353-359 create_object SNAPPER
>   361-367 create_object SHORE_FISH
>   369-378 create_object SHEEP for every player
>   380-389 create_object SHEEP for every player
>   391-401 create_object SHEEP for every player
>   403-413 create_object DEER for every player
>   415-424 create_object BOAR for every player
>   426-435 create_object BOAR for every player
>   438-449 create_object GOLD for every player
>   452-463 create_object GOLD for every player
>   466-477 create_object GOLD for every player
>   480-491 create_object STONE for every player
>   494-506 create_object STONE for every player
>   510-521 if TINY_MAP: GOLD
>   523-534 if SMALL_MAP: GOLD
>   536-548 if MEDIUM_MAP: GOLD
>   550-562 if LARGE_MAP: GOLD
>   564-576 if HUGE_MAP: GOLD
>   578-590 if GIGANTIC_MAP: GOLD
>   594-606 if TINY_MAP: STONE
>   608-620 if SMALL_MAP: STONE
>   622-634 if MEDIUM_MAP: STONE
>   636-648 if LARGE_MAP: STONE
>   650-662 if HUGE_MAP: STONE
>   664-676 if GIGANTIC_MAP: STONE
>   679-689 create_object FORAGE for every player
>   691-703 if LARGE_MAP: FORAGE
>   705-717 if HUGE_MAP: FORAGE
>   719-731 if GIGANTIC_MAP: FORAGE
>   733-738 create_object RELIC
>   740-748 create_object WOLF for every player
>   750-760 create_object WOLF
>
> Names that exist: FROZEN_MAP, DESERT_MAP.
>
> Lines 403 to 413:
> ```rms
> create_object DEER
> {
>   number_of_objects 4
>   number_of_groups 1
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 30
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 4 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 403 to 413:
```rms
create_object DEER
{
  number_of_objects 5
  number_of_groups 1
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

---

### 143

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: On full servers there is too little gold for everyone.
>
> The script has 13,215 characters in 644 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-73 <LAND_GENERATION>: 1 blocks, 1 `if`
> 74-144 <TERRAIN_GENERATION>: 7 blocks, 1 `if`
> 145-624 <OBJECTS_GENERATION>: 26 blocks, 13 `if`
>   ... more ...
>   179 #define NIC
>   180-184 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   185 #define HOVINKO
>   186-191 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   193 #const STORMY_DOG 862
>   194-218 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   220-226 create_object DORADO
>   227-233 create_object TUNA
>   234-240 create_object SNAPPER
>   241-258 dice: 2 chances
>   260-266 create_object SHORE_FISH
>   267-272 create_object RELIC
>   273-276 dice: AMERICANSTYLE, EUROPEANSTYLE
>   278-286 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   288-290 if SPLITNOMAD / STANDARD_RESOURCES
>   292-307 if DEATH_MATCH / else
>   309-311 if SPLITNOMAD / STANDARD_RESOURCES
>   313-336 if DEATH_MATCH / else
>   338-340 if SPLITNOMAD / STANDARD_RESOURCES
>   342-356 if DEATH_MATCH / else
>   358-360 if SPLITNOMAD / STANDARD_RESOURCES
>   362-376 if DEATH_MATCH / else
>   378-380 if SPLITNOMAD / STANDARD_RESOURCES
>   382-394 if DEATH_MATCH / else
>   396-398 if SPLITNOMAD / STANDARD_RESOURCES
>   400-405 create_object SCOUT for every player
>   409-416 create_object TUNA
>   418-424 create_object SHORE_FISH
>   426-437 create_object GOLD
>   439-450 create_object STONE
>   452-462 create_object FORAGE for every player
>   464-471 create_object BOAR for every player
>   473-481 create_object BOAR for every player
>   483-494 create_object STONE for every player
>   496-507 create_object GOLD for every player
>   509-520 create_object STONE for every player
>   523-531 create_object SHEEP for every player
>   533-542 create_object SHEEP for every player
>   544-554 create_object DEER for every player
>   556-565 create_object DEER for every player
>   567-590 create_object FORAGE
>   593 #define PINE__
>   595-601 create_object PINETREE
>   604-612 create_object PINE_FOREST_TREE for every player
>   613-621 create_object PINE_FOREST_TREE for every player
> 625-644 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 426 to 437:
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
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_scaling_to_player_number` multiplies `number_of_groups`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much. The number is my choice; change it as you like.

Instead of lines 426 to 437:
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
set_scaling_to_player_number
}
```

---

### 144

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The berry bushes should lie 14 to 16 tiles from the town.
>
> The script has 35,523 characters in 717 lines. What stands where:
> 1-14 before the first section: 0 blocks, 1 `if`
> 15-21 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 22-46 <LAND_GENERATION>: 1 blocks, 2 `if`
> 47-371 <TERRAIN_GENERATION>: 217 blocks, 2 `if`
> 372-717 <OBJECTS_GENERATION>: 24 blocks, 2 `if`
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
>   670-679 create_object DEER
>   680-687 create_object BOAR
>   689-698 create_object WOLF
>   700-704 create_object SHORE_FISH
>   706-711 create_object FISH
>   714-717 create_object HAWK
>
> Names that exist: SPECIAL_CENTER, OAK_BUSH_FOREST = 20, UNDERBRUSH = 71, CLEARINGS_AND_PONDS, YES_CLEARINGS, NO_CLEARINGS.
>
> Lines 474 to 486:
> ```rms
> create_object FORAGE
> {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 10
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 1
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 8 to 10 tiles and is now 14 to 16. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 474 to 486:
```rms
create_object FORAGE
{
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 1
}
```

---

### 145

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The relics must lie at least 31 tiles from every town.
>
> The script has 27,993 characters in 557 lines. What stands where:
> 1-97 before the first section: 0 blocks, 3 `if`
> 98-128 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 129-185 <LAND_GENERATION>: 1 blocks, 0 `if`
> 186-196 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 197-206 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 207-300 <TERRAIN_GENERATION>: 7 blocks, 1 `if`
> 301-324 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 325-557 <OBJECTS_GENERATION>: 23 blocks, 1 `if`
>   327-331 create_object TOWN_CENTER for every player
>   333-338 create_object VILLAGER for every player
>   340-345 create_object SCOUT for every player
>   347-358 create_object STONE for every player
>   360-372 create_object GOLD for every player
>   374-382 create_object ROCK_1
>   384-394 create_object GOLD
>   396-406 create_object STONE
>   408-418 create_object RELIC for every player
>   420-430 create_object STRAGGLER for every player
>   432-436 create_object_group HERDABLES
>   437-447 create_object HERDABLES for every player
>   449-460 create_object KERICEK for every player
>   462-467 create_object MELKARYBA
>   468-473 create_object FISH_A
>   474-479 create_object FISH_B
>   481-491 create_object HUNTABLE
>   493-502 create_object LURABLE_A for every player
>   503-512 create_object LURABLE_B for every player
>   514-521 create_object PREDATOR_A
>   522-529 create_object PREDATOR_B
>   531-535 create_object BIRDS_A
>   536-540 create_object BIRDS_B
>   543-557 if REGICIDE: KING, CASTLE
>
> Names that exist: HERDABLES, ROCK_1 = 623, LENGTH = 80, PH_EXTENDEDSEASONS, PH_ASIAN_B, PH_ASIAN, PH_AFRICAN_E, PH_AFRICAN_B, PH_TROPHICALEAST, PH_TROPHICALSOUTH, PH_FROZEN, PH_AUTUMN_B, PH_AUTUMN, PH_AFRICAN, PH_DESERT, PH_MEDISOUTH.
>
> Actor areas that are taken: 69 (ROCK_1).
>
> Lines 408 to 418:
> ```rms
> create_object RELIC
> {
>   number_of_objects           2    /* Number of RELIC per-player */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   set_place_for_every_player          /* Places RELIC for each player land */
>   min_distance_to_players       16    /* Minimum distance of RELIC generation from land origin */
>   max_distance_to_players       32    /* Maximum distance of RELIC generation from land origin */
>   temp_min_distance_group_placement   20    /* Avoid placement of this create_object type within 20 tiles */
>   avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped RELIC */
>   enable_tile_shuffling            /* Increases randomness of object positions */
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `min_distance_to_players` was 16 and is now 31. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play.

Instead of lines 408 to 418:
```rms
create_object RELIC
{
  number_of_objects           2    /* Number of RELIC per-player */
  set_gaia_object_only            /* Required for gaia objects placed per-player */
  set_place_for_every_player          /* Places RELIC for each player land */
  min_distance_to_players       31    /* Minimum distance of RELIC generation from land origin */
  max_distance_to_players       32    /* Maximum distance of RELIC generation from land origin */
  temp_min_distance_group_placement   20    /* Avoid placement of this create_object type within 20 tiles */
  avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped RELIC */
  enable_tile_shuffling            /* Increases randomness of object positions */
}
```

---

### 146

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The woods are too thick. Look at `BASE_FOREST`.
>
> The script has 46,001 characters in 1,521 lines. What stands where:
> 1-325 before the first section: 0 blocks, 3 `if`
> 326-350 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 351-518 <LAND_GENERATION>: 10 blocks, 0 `if`
> 519-528 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 529-532 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 533-1031 <TERRAIN_GENERATION>: 77 blocks, 2 `if`
>   ... more ...
>   717-723 create_terrain BASE_TERRAIN
>   725-732 create_terrain PLACEHOLDER_TERRAIN_A
>   734-740 create_terrain MIDDLE_FOREST
>   742-748 create_terrain BASE_TERRAIN
>   750-757 create_terrain PLACEHOLDER_TERRAIN_A
>   759-765 create_terrain MIDDLE_FOREST
>   767 create_terrain BASE_TERRAIN
>   768 create_terrain BASE_TERRAIN
>   769 create_terrain BASE_TERRAIN
>   770 create_terrain BASE_TERRAIN
>   771 create_terrain BASE_TERRAIN
>   772 create_terrain BASE_TERRAIN
>   773 create_terrain BASE_TERRAIN
>   774 create_terrain BASE_TERRAIN
>   775 create_terrain BASE_TERRAIN
>   776 create_terrain BASE_TERRAIN
>   777 create_terrain BASE_TERRAIN
>   778 create_terrain BASE_TERRAIN
>   779 create_terrain BASE_TERRAIN
>   780 create_terrain BASE_TERRAIN
>   781 create_terrain BASE_TERRAIN
>   782 create_terrain BASE_TERRAIN
>   784-792 create_terrain BASE_FOREST
>   794-801 create_terrain PLACEHOLDER_TERRAIN_A
>   803-811 create_terrain MIDDLE_EDGE
>   813-819 create_terrain BASE_TERRAIN
>   821-828 create_terrain PLACEHOLDER_TERRAIN_A
>   830-838 create_terrain MIDDLE_EDGE
>   840-846 create_terrain BASE_TERRAIN
>   848-855 create_terrain PLACEHOLDER_TERRAIN_A
>   857-865 create_terrain MIDDLE_EDGE
>   867 create_terrain BASE_TERRAIN
>   868 create_terrain BASE_TERRAIN
>   869 create_terrain BASE_TERRAIN
>   870 create_terrain BASE_TERRAIN
>   871 create_terrain BASE_TERRAIN
>   872 create_terrain BASE_TERRAIN
>   873 create_terrain BASE_TERRAIN
>   874 create_terrain BASE_TERRAIN
>   875 create_terrain BASE_TERRAIN
>   876 create_terrain BASE_TERRAIN
>   877 create_terrain BASE_TERRAIN
>   878 create_terrain BASE_TERRAIN
>   879 create_terrain BASE_TERRAIN
>   880 create_terrain BASE_TERRAIN
>   ... more ...
> 1032-1521 <OBJECTS_GENERATION>: 12 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_CAA_A = 7000, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, RIPARIAN_SPACING = 2, RIPARIAN_GROUPS = (1, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 4, GAME_CHICKEN, GAME_HUNTABLE, HERDABLE_STARTING_COUNT_FOUR.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1060 (FURBEARER_B), 8000 (PLACEHOLDER_HYBRID_TILE), 8001 (STUMP_OBJECT).
>
> Lines 784 to 792:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 3
>     number_of_clumps 12
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 3 and is now 1. It is a share of the whole map, divided among the clumps, and only ground of `BASE_TERRAIN` can become wood. The number is my choice; change it as you like.

Instead of lines 784 to 792:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 1
    number_of_clumps 12
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 2
  }
```

---

### 147

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills should rise at most 7 steps, not 5. `BASE_FOREST` should stand in 14 pieces, not 42.
>
> The script has 26,604 characters in 884 lines. What stands where:
> 1-68 before the first section: 0 blocks, 2 `if`
> 69-85 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 86-134 <LAND_GENERATION>: 2 blocks, 0 `if`
> 135-144 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   136-143 create_elevation 5
> 145-148 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 149-286 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
>   150 #include_drs includes/colour.inc
>   151 color_correction COLOUR_MOOD
>   153-162 create_terrain WATER_SHALLOW
>   164-172 create_terrain CLEARING_TERRAIN
>   174-182 create_terrain BASE_FOREST
>   184-191 create_terrain PLACEHOLDER_TERRAIN_A
>   193-200 create_terrain BASE_TERRAIN
>   202-208 create_terrain CLEARING_TERRAIN
>   210-216 create_terrain CLEARING_TERRAIN
>   218-224 create_terrain CLEARING_TERRAIN
>   226-232 create_terrain CLEARING_TERRAIN
>   234-242 create_terrain BASE_BLEND_A
>   244-252 create_terrain BASE_BLEND_B
>   254-265 create_terrain BASE_BLEND_D
>   267-275 create_terrain WATER_MEDIUM
>   277-285 create_terrain SHALLOWS
> 287-884 <OBJECTS_GENERATION>: 15 blocks, 4 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_FOREST_DISTANCE = 1, RELIC_TYPE_BALANCED, PREDATOR_GROUPS = 12, LUREABLE_GROUPS = 0, HUNTABLE_ADDITIONAL_COUNT = 4, HUNTABLE_ADDITIONAL_DISTANCE = 18, HUNTABLE_ADDITIONAL_GROUPS = 1, HUNTABLE_COUNT = 4, HUNTABLE_DISTANCE = 14, HUNTABLE_GROUPS = 1, HUNTABLE_SMALL_COUNT = 6, HUNTABLE_SMALL_DISTANCE = 12, HTUNABLE_SMALL_GROUPS = 1.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1050 (LUREABLE_B), 1060 (FURBEARER_B), 8000 (SEA_ROCKS_B).
>
> Lines 136 to 143:
> ```rms
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     number_of_tiles (1024 * MAPSCALE_AREA)
>     number_of_clumps (32 * MAPSCALE_AREA)
>   }
> ```
>
> Lines 174 to 182:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 6
>     number_of_clumps 42
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_elevation 5`:** the number behind `create_elevation` is the greatest height. It was 5 and is now 7. Hills on little ground cannot rise so high, so a few stay lower.
- **`create_terrain BASE_FOREST`:** `number_of_clumps` was 42 and is now 14. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 136 to 143:
```rms
  create_elevation 7
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    number_of_tiles (1024 * MAPSCALE_AREA)
    number_of_clumps (32 * MAPSCALE_AREA)
  }
```

Instead of lines 174 to 182:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 6
    number_of_clumps 14
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 2
  }
```

---

### 148

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `JUNGLE` should stand in 11 pieces, not 35.
>
> The script has 19,346 characters in 945 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-21 <LAND_GENERATION>: 1 blocks, 0 `if`
> 22-101 <TERRAIN_GENERATION>: 9 blocks, 0 `if`
>   24-29 create_terrain GRASS
>   31-36 create_terrain GRASS
>   40-48 create_terrain JUNGLE
>   52-58 create_terrain MED_WATER
>   60-66 create_terrain MED_WATER
>   68-74 create_terrain DEEP_WATER
>   76-82 create_terrain DEEP_WATER
>   84-90 create_terrain MED_WATER
>   92-98 create_terrain WATER
>   98 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 102-860 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
> 861-945 <CONNECTION_GENERATION>: 3 blocks, 1 `if`
>
> Names that exist: SANDISNOTHERE, SANDISHERE, JUNGLE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH.
>
> Lines 40 to 48:
> ```rms
> create_terrain JUNGLE
> {
>      base_terrain GRASS
>      spacing_to_other_terrain_types 6
>      land_percent 100
>      number_of_clumps 35
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 35 and is now 11. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 40 to 48:
```rms
create_terrain JUNGLE
{
     base_terrain GRASS
     spacing_to_other_terrain_types 6
     land_percent 100
     number_of_clumps 11
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

---

[Next page](tune_v1_08.md)
