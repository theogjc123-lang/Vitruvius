# For the next class: small wishes about a real map, number by number, page 14 of 30

### 281

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the stone farther from the towns.
>
> The script has 5,215 characters in 323 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-76 <LAND_GENERATION>: 6 blocks, 0 `if`
> 77-104 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 105-298 <OBJECTS_GENERATION>: 17 blocks, 1 `if`
>   107-112 create_object TOWN_CENTER for every player
>   114-119 create_object VILLAGER for every player
>   121-126 create_object SCOUT for every player
>   128-152 if REGICIDE: VILLAGER, KING, CASTLE
>   154-162 create_object TURKEY for every player
>   164-173 create_object TURKEY for every player
>   175-182 create_object JAVELINA for every player
>   184-191 create_object JAVELINA for every player
>   193-201 create_object DEER for every player
>   203-211 create_object PALMTREE for every player
>   213-221 create_object PALMTREE for every player
>   223-229 create_object SHORE_FISH
>   231-238 create_object TUNA
>   240-247 create_object MARLIN2
>   249-260 create_object FORAGE for every player
>   262-274 create_object GOLD for every player
>   276-288 create_object STONE for every player
>   290-297 create_object GOLD
> 299-323 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Lines 276 to 288:
> ```rms
> create_object STONE
> {
> number_of_objects 5
> number_of_groups 2
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 15
> max_distance_to_players 25
> min_distance_group_placement 8
> max_distance_to_other_zones 7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 15 to 25 tiles and is now 18 to 28. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 276 to 288:
```rms
create_object STONE
{
number_of_objects 5
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 28
min_distance_group_placement 8
max_distance_to_other_zones 7
}
```

---

### 282

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 5 deer here, not 4.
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
> Lines 573 to 584:
> ```rms
> create_object DEER
> {
>   number_of_objects 4
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 1
>   min_distance_to_players 17
>   max_distance_to_players 21
>   set_circular_placement
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 4 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 573 to 584:
```rms
create_object DEER
{
  number_of_objects 5
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 1
  min_distance_to_players 17
  max_distance_to_players 21
  set_circular_placement
}
```

---

### 283

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Set the circle of the players to 41 percent. Bring the boars farther from the towns.
>
> The script has 14,850 characters in 635 lines. What stands where:
> 4-9 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 10-44 <LAND_GENERATION>: 2 blocks, 0 `if`
>   12 base_terrain GRASS
>   15-28 create_land
>   30-42 create_player_lands
> 45-48 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 49-145 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 146-179 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 180-635 <OBJECTS_GENERATION>: 27 blocks, 2 `if`
>   183 #const REED_TREE 1350
>   184-190 create_object REED_TREE
>   193-196 create_object TOWN_CENTER for every player
>   198-204 create_object VILLAGER for every player
>   206-212 create_object SCOUT for every player
>   214-222 if REGICIDE: KING
>   225-233 create_object PLANT for every player
>   235-243 create_object PLANT for every player
>   245-261 if REGICIDE: VILLAGER, CASTLE
>   264-289 create_object RELIC
>   292-304 create_object DLC_ORANGEBUSH for every player
>   307-315 create_object DLC_DRAGONTREE for every player
>   316-324 create_object DLC_DRAGONTREE for every player
>   327-339 create_object GOLD for every player
>   342-360 create_object GOLD for every player
>   363-381 create_object GOLD for every player
>   384-396 create_object STONE for every player
>   399-417 create_object STONE for every player
>   420-428 create_object DLC_PIG for every player
>   429-453 create_object SHEEP for every player
>   455-483 create_object GAZELLE for every player
>   485-493 create_object BOAR for every player
>   496-526 create_object GOLD
>   529-557 create_object STONE
>   559-577 create_object WOLF for every player
>   580-593 create_object WOLF
>   596-605 create_object DLC_DRAGONTREE
>   608-618 create_object MARLIN1
>   620-628 create_object SALMON
>   631-634 create_object DLC_STORK
>   635 ´
>
> Names that exist: REED_TREE = 1350.
>
> Actor areas that are taken: 1 (PLANT).
>
> Lines 30 to 42:
> ```rms
> create_player_lands {
>   terrain_type GRASS
>   land_percent 100
>   top_border 5
>   right_border 5
>   left_border 5
>   bottom_border 5
>   border_fuzziness 100
>   circle_radius 38 0
>   base_elevation 3
>   zone 1
>   other_zone_avoidance_distance 2
> }
> ```
>
> Lines 485 to 493:
> ```rms
> create_object BOAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   min_distance_to_players 16  /* further distances removed to make boar stealing harder and reduce unlucky map generations */
>   max_distance_to_players 19
>   set_circular_placement
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_player_lands`:** `circle_radius` was 38 and is now 41: percent of the map's width, from the middle to each player. So they stand nearer to the edge, and the middle grows.
- **`create_object BOAR`:** the ring was 16 to 19 tiles and is now 19 to 22. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 30 to 42:
```rms
create_player_lands {
  terrain_type GRASS
  land_percent 100
  top_border 5
  right_border 5
  left_border 5
  bottom_border 5
  border_fuzziness 100
  circle_radius 41 0
  base_elevation 3
  zone 1
  other_zone_avoidance_distance 2
}
```

Instead of lines 485 to 493:
```rms
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  min_distance_to_players 19  /* further distances removed to make boar stealing harder and reduce unlucky map generations */
  max_distance_to_players 22
  set_circular_placement
}
```

---

### 284

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A little less gold for every player. Every player should have 6 stone piles here, not 5.
>
> The script has 13,199 characters in 635 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-30 <LAND_GENERATION>: 2 blocks, 0 `if`
> 31-39 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 40-105 <TERRAIN_GENERATION>: 7 blocks, 1 `if`
> 106-602 <OBJECTS_GENERATION>: 23 blocks, 14 `if`
>   ... more ...
>   114-119 create_object VILLAGER for every player
>   120-139 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   140 #define NIC
>   141-145 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   146 #define HOVINKO
>   147-152 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   154 #const STORMY_DOG 862
>   155-179 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   181-187 create_object DORADO
>   188-194 create_object TUNA
>   195-201 create_object SNAPPER
>   202-219 dice: 2 chances
>   221-227 create_object SHORE_FISH
>   228-233 create_object RELIC
>   234-237 dice: AMERICANSTYLE, EUROPEANSTYLE
>   239-247 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   249-251 if SPLITNOMAD / STANDARD_RESOURCES
>   253-268 if DEATH_MATCH / else
>   270-272 if SPLITNOMAD / STANDARD_RESOURCES
>   274-297 if DEATH_MATCH / else
>   299-301 if SPLITNOMAD / STANDARD_RESOURCES
>   303-317 if DEATH_MATCH / else
>   319-321 if SPLITNOMAD / STANDARD_RESOURCES
>   323-337 if DEATH_MATCH / else
>   339-341 if SPLITNOMAD / STANDARD_RESOURCES
>   343-355 if DEATH_MATCH / else
>   357-359 if SPLITNOMAD / STANDARD_RESOURCES
>   361-366 create_object SCOUT for every player
>   370-378 create_object SNAPPER
>   380-388 create_object FISH_DORADO
>   390-398 create_object TUNA
>   400-408 create_object MARLIN1
>   410-418 create_object MARLIN2
>   420-428 create_object SHORE_FISH
>   432-452 create_object GOLD
>   454-464 create_object STONE
>   466-478 create_object FORAGE for every player
>   480-489 create_object SHEEP for every player
>   491-498 create_object BOAR for every player
>   500-510 create_object SHEEP for every player
>   512-524 create_object GOLD for every player
>   526-538 create_object STONE for every player
>   540-549 create_object DEER for every player
>   550-555 dice: BAMBOO__, PALM__
>   557-599 if PALM__ / BAMBOO__: PALM_FOREST_TREE, BAMBOO_TREE
> 603-635 <CONNECTION_GENERATION>: 0 blocks, 1 `if`
>
> Names that exist: PALM__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 512 to 524:
> ```rms
> create_object GOLD
> {
>   number_of_objects 5
>   number_of_groups 1
>   set_gaia_object_only
>   set_place_for_every_player
>   set_tight_grouping
>   terrain_to_place_on GRASS2
>   min_distance_to_players 9
>   max_distance_to_players 15
>   max_distance_to_other_zones 8
>   min_distance_group_placement 7
> }
> ```
>
> Lines 526 to 538:
> ```rms
> create_object STONE
> {
>   number_of_objects 5
>   number_of_groups 1
>   set_gaia_object_only
>   set_place_for_every_player
>   set_tight_grouping
>   terrain_to_place_on GRASS2
>   min_distance_to_players 9
>   max_distance_to_players 18
>   max_distance_to_other_zones 6
>   min_distance_group_placement 7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object GOLD`:** `number_of_objects` was 5 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.
- **`create_object STONE`:** `number_of_objects` was 5 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 512 to 524:
```rms
create_object GOLD
{
  number_of_objects 3
  number_of_groups 1
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  terrain_to_place_on GRASS2
  min_distance_to_players 9
  max_distance_to_players 15
  max_distance_to_other_zones 8
  min_distance_group_placement 7
}
```

Instead of lines 526 to 538:
```rms
create_object STONE
{
  number_of_objects 6
  number_of_groups 1
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  terrain_to_place_on GRASS2
  min_distance_to_players 9
  max_distance_to_players 18
  max_distance_to_other_zones 6
  min_distance_group_placement 7
}
```

---

### 285

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The water has too few shore fishs.
>
> The script has 6,666 characters in 372 lines. What stands where:
> 1-2 before the first section: 0 blocks, 0 `if`
> 3-5 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 6-37 <LAND_GENERATION>: 5 blocks, 0 `if`
> 38-59 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
> 60-353 <OBJECTS_GENERATION>: 21 blocks, 4 `if`
>   67-73 create_object TOWN_CENTER for every player
>   75-80 create_object VILLAGER for every player
>   82-88 create_object SCOUT for every player
>   93-116 if REGICIDE: VILLAGER, KING, CASTLE
>   120-130 create_object FORAGE for every player
>   134-145 create_object GOLD for every player
>   149-160 create_object STONE for every player
>   164-172 create_object SHEEP for every player
>   174-183 create_object SHEEP for every player
>   185-195 create_object DEER for every player
>   197-201 if TROPICAL_MAP / else: JAVELINA, BOAR
>   202 {
>   203 number_of_objects 1
>   204 set_loose_grouping
>   205 set_gaia_object_only
>   206 set_place_for_every_player
>   207 min_distance_to_players 16
>   208 max_distance_to_players 22
>   209 }
>   211-215 if TROPICAL_MAP / else: JAVELINA, BOAR
>   216 {
>   217 number_of_objects 1
>   218 set_gaia_object_only
>   219 set_place_for_every_player
>   220 min_distance_to_players 16
>   221 max_distance_to_players 22
>   222 }
>   224-242 if TROPICAL_MAP / else: JAGUAR, WOLF
>   244-251 create_object TREE_F for every player
>   253-260 create_object TREE_F for every player
>   262-267 create_object TREE_F
>   269-277 create_object GRAVE
>   279-287 create_object SKELETON
>   289-295 create_object RUINS
>   297-303 create_object TREE_I
>   305-312 create_object RELIC
>   314-323 create_object GOLD
>   325-334 create_object STONE
>   336-343 create_object SHORE_FISH
>   345-352 create_object SALMON
> 354-372 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
>
> Lines 336 to 343:
> ```rms
> create_object SHORE_FISH
> {
>    number_of_objects  16
>    set_gaia_object_only
>    terrain_to_place_on      WATER
>    set_scaling_to_map_size
>    min_distance_group_placement    2
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 16 and is now 32. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

Instead of lines 336 to 343:
```rms
create_object SHORE_FISH
{
   number_of_objects  32
   set_gaia_object_only
   terrain_to_place_on      WATER
   set_scaling_to_map_size
   min_distance_group_placement    2
}
```

---

### 286

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little wood. Look at `FOREST`.
>
> The script has 14,442 characters in 724 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-62 <LAND_GENERATION>: 3 blocks, 0 `if`
> 63-179 <TERRAIN_GENERATION>: 16 blocks, 0 `if`
>   64-73 create_terrain WATER
>   74-83 create_terrain WATER
>   84-93 create_terrain WATER
>   94-99 create_terrain GRASS
>   100-105 create_terrain GRASS
>   106-111 create_terrain GRASS
>   112-117 create_terrain GRASS
>   118-123 create_terrain GRASS
>   124-129 create_terrain GRASS
>   130-135 create_terrain GRASS
>   136-141 create_terrain GRASS
>   142-147 create_terrain GRASS
>   148-153 create_terrain GRASS
>   154-162 create_terrain FOREST
>   164-170 create_terrain MED_WATER
>   172-178 create_terrain DEEP_WATER
> 180-187 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 188-724 <OBJECTS_GENERATION>: 28 blocks, 16 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 154 to 162:
> ```rms
> create_terrain FOREST
> {
> base_terrain GRASS
>      spacing_to_other_terrain_types 5
>      land_percent 10
>      number_of_clumps 14
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 10 and is now 12. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood. The number is my choice; change it as you like.

Instead of lines 154 to 162:
```rms
create_terrain FOREST
{
base_terrain GRASS
     spacing_to_other_terrain_types 5
     land_percent 12
     number_of_clumps 14
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

---

### 287

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The water has too few salmons. Change the shore fishs from 15 to 7.
>
> The script has 26,760 characters in 1,414 lines. What stands where:
> 1-56 before the first section: 0 blocks, 4 `if`
> 57-65 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 66-414 <LAND_GENERATION>: 12 blocks, 0 `if`
> 415-480 <ELEVATION_GENERATION>: 0 blocks, 6 `if`
> 481-513 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 514-691 <TERRAIN_GENERATION>: 18 blocks, 0 `if`
> 692-709 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 710-1414 <OBJECTS_GENERATION>: 69 blocks, 2 `if`
>   ... more ...
>   986-994 create_object FORAGE
>   995-1003 create_object FORAGE
>   1004-1012 create_object ORANGE_BUSH
>   1014-1020 create_object GOLD
>   1022-1028 create_object STONE
>   1030-1040 create_object SHEEP
>   1042-1052 create_object TURKEY
>   1053-1063 create_object COW
>   1064-1074 create_object GOAT
>   1076-1082 create_object SEA_ROCKS_1
>   1084-1090 create_object SEA_ROCKS_2
>   1092-1100 create_object SHIPWRECK
>   1102-1110 create_object SHIPWRECK2
>   1112-1118 create_object FLOWERS_2
>   1120-1126 create_object FLOWERS_4
>   1128-1134 create_object FLOWERS_3
>   1136-1142 create_object FLOWERS_1
>   1144-1150 create_object FLOWER_BED
>   1152-1158 create_object GRASS_PATCH
>   1162-1168 create_object MARLIN1
>   1170-1176 create_object MARLIN2
>   1178-1183 create_object DORADO
>   1185-1190 create_object SALMON
>   1192-1197 create_object SNAPPER
>   1199-1204 create_object TUNA
>   1206-1212 create_object SHORE_FISH
>   1214-1220 create_object FISH
>   1224-1228 create_object MACAW
>   1230-1234 create_object HAWK
>   1236-1244 create_object BOAR
>   1246-1253 create_object JAVELINA
>   1254-1261 create_object BOAR
>   1262-1264 if DLC / else: DLC_ELEPHANT, JAVELINA
>   1265 {
>   1266 number_of_objects 5
>   1267 set_scaling_to_map_size
>   1268 set_gaia_object_only
>   1269 terrain_to_place_on DIRT3
>   1270 temp_min_distance_group_placement 6
>   1271 }
>   1273-1283 create_object DEER
>   1284-1294 create_object IBEX
>   1295-1305 create_object ZEBRA
>   1307-1315 create_object HORSE
>   1317-1327 create_object WILD_HORSE
>   ... more ...
>
> Names that exist: GRASS_PATCH = 709, WILD_CAMEL = 835, ZEBRA = 65, GOAT = 594, ORANGE_BUSH = 59, DESERT_TREE_B = 351, DESERT_TREE_A = 351, IBEX = 65, COW = 594, SNOW_TREE_A = 413, SNOW_LEAVES = 34, JUNK_SHIP = 15, OUTLAW = 158, PERCH = 53, M_LUMBERJACK = 123, F_LUMBERJACK = 218.
>
> Lines 1185 to 1190:
> ```rms
> create_object SALMON
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 6
> }
> ```
>
> Lines 1206 to 1212:
> ```rms
> create_object SHORE_FISH
> {
>   number_of_objects                   15
>   set_scaling_to_map_size
>   temp_min_distance_group_placement         4
>   set_gaia_object_only
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object SALMON`:** `number_of_objects` was 5 and is now 10. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.
- **`create_object SHORE_FISH`:** `number_of_objects` was 15 and is now 7. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 1185 to 1190:
```rms
create_object SALMON
{
  number_of_objects 10
  set_scaling_to_map_size
  temp_min_distance_group_placement 6
}
```

Instead of lines 1206 to 1212:
```rms
create_object SHORE_FISH
{
  number_of_objects                   7
  set_scaling_to_map_size
  temp_min_distance_group_placement         4
  set_gaia_object_only
}
```

---

### 288

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The water has too few salmons.
>
> The script has 16,127 characters in 798 lines. What stands where:
> 2-20 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 21-43 <LAND_GENERATION>: 2 blocks, 0 `if`
> 44-45 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 46-102 <TERRAIN_GENERATION>: 5 blocks, 1 `if`
> 103-798 <OBJECTS_GENERATION>: 23 blocks, 30 `if`
>   ... more ...
>   246-254 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   256-258 if SPLITNOMAD / STANDARD_RESOURCES
>   260-275 if DEATH_MATCH / else
>   277-279 if SPLITNOMAD / STANDARD_RESOURCES
>   281-304 if DEATH_MATCH / else
>   306-308 if SPLITNOMAD / STANDARD_RESOURCES
>   310-324 if DEATH_MATCH / else
>   326-328 if SPLITNOMAD / STANDARD_RESOURCES
>   330-344 if DEATH_MATCH / else
>   346-348 if SPLITNOMAD / STANDARD_RESOURCES
>   350-362 if DEATH_MATCH / else
>   364-366 if SPLITNOMAD / STANDARD_RESOURCES
>   368-373 create_object SCOUT for every player
>   375-384 create_object SHEEP for every player
>   386-395 create_object SHEEP for every player
>   397-406 create_object SHEEP for every player
>   408-417 create_object DEER for every player
>   419-428 create_object BOAR for every player
>   430-439 create_object BOAR for every player
>   442-453 create_object GOLD for every player
>   456-467 create_object GOLD for every player
>   470-482 create_object GOLD for every player
>   485-496 create_object STONE for every player
>   499-511 create_object STONE for every player
>   514-524 create_object FORAGE for every player
>   525-536 if TINY_MAP: GOLD
>   538-549 if SMALL_MAP: GOLD
>   551-563 if MEDIUM_MAP: GOLD
>   565-577 if LARGE_MAP: GOLD
>   579-591 if HUGE_MAP: GOLD
>   593-605 if GIGANTIC_MAP: GOLD
>   607-619 if TINY_MAP: STONE
>   621-633 if SMALL_MAP: STONE
>   635-647 if MEDIUM_MAP: STONE
>   649-661 if LARGE_MAP: STONE
>   663-675 if HUGE_MAP: STONE
>   677-689 if GIGANTIC_MAP: STONE
>   691-703 if LARGE_MAP: FORAGE
>   705-717 if HUGE_MAP: FORAGE
>   719-731 if GIGANTIC_MAP: FORAGE
>   735-740 create_object SALMON
>   741-746 create_object SHORE_FISH
>   747-751 if OAK / PINE
>   753-796 if FOREST__ / PINE__: OAK_FOREST_TREE, PINE_FOREST_TREE
>   798 endii
>
> Names that exist: PINE__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 735 to 740:
> ```rms
> create_object SALMON
> {
>   number_of_objects 20
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 20 and is now 30. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

Instead of lines 735 to 740:
```rms
create_object SALMON
{
  number_of_objects 30
  set_scaling_to_map_size
  temp_min_distance_group_placement 7
}
```

---

### 289

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills are too low. Keep `WOODS` 15 tiles away from the middle of the towns.
>
> The script has 15,800 characters in 782 lines. What stands where:
> 2-48 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 49-67 <LAND_GENERATION>: 2 blocks, 0 `if`
> 68-76 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   69-75 create_elevation 1
> 77-126 <TERRAIN_GENERATION>: 4 blocks, 1 `if`
>   78-97 create_terrain GROUND
>   98-106 create_terrain PATCH2
>   107-112 create_terrain WOODS
>   113-119 create_terrain PATCH1
>   119 #define STANDARD_RESOURCES
>   120-122 if TINY_MAP / SMALL_MAP
>   123 #define TEAM_RANDOM
> 127-782 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Lines 69 to 75:
> ```rms
> create_elevation 1
> {
>   base_terrain GROUND
>   number_of_tiles 2500
>   number_of_clumps 24
>   set_scale_by_groups
> }
> ```
>
> Lines 107 to 112:
> ```rms
> create_terrain WOODS
> {
>   base_terrain PATCH2
>   land_percent 100
>   number_of_clumps 1000
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_elevation 1`:** the number behind `create_elevation` is the greatest height. It was 1 and is now 2. Hills on little ground cannot rise so high, so a few stay lower. The number is my choice; change it as you like.
- **`create_terrain WOODS`:** `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 69 to 75:
```rms
create_elevation 2
{
  base_terrain GROUND
  number_of_tiles 2500
  number_of_clumps 24
  set_scale_by_groups
}
```

Instead of lines 107 to 112:
```rms
create_terrain WOODS
{
  base_terrain PATCH2
  land_percent 100
  number_of_clumps 1000
  set_avoid_player_start_areas 15
}
```

---

### 290

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `MIDDLE_FOREST` should stand in 5 pieces, not 16.
>
> The script has 52,443 characters in 1,543 lines. What stands where:
> 1-81 before the first section: 0 blocks, 2 `if`
> 82-98 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 99-170 <LAND_GENERATION>: 2 blocks, 0 `if`
> 171-180 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 181-184 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 185-451 <TERRAIN_GENERATION>: 57 blocks, 0 `if`
>   ... more ...
>   274 create_terrain OUTSIDE_TERRAIN
>   275 create_terrain OUTSIDE_TERRAIN
>   276 create_terrain OUTSIDE_TERRAIN
>   277 create_terrain OUTSIDE_TERRAIN
>   278 create_terrain OUTSIDE_TERRAIN
>   279 create_terrain OUTSIDE_TERRAIN
>   280 create_terrain OUTSIDE_TERRAIN
>   281 create_terrain OUTSIDE_TERRAIN
>   282 create_terrain OUTSIDE_TERRAIN
>   283 create_terrain OUTSIDE_TERRAIN
>   284 create_terrain OUTSIDE_TERRAIN
>   285 create_terrain OUTSIDE_TERRAIN
>   286 create_terrain OUTSIDE_TERRAIN
>   288-294 create_terrain OUTSIDE_FOREST
>   296-302 create_terrain OUTSIDE_FOREST
>   304-313 create_terrain RESOURCE_TRANSITION_A
>   315-324 create_terrain RESOURCE_TRANSITION_B
>   326-335 create_terrain RESOURCE_TRANSITION_C
>   337 create_terrain SPAWN_TERRAIN
>   338 create_terrain SPAWN_TERRAIN
>   339 create_terrain SPAWN_TERRAIN
>   340 create_terrain SPAWN_TERRAIN
>   341 create_terrain SPAWN_TERRAIN
>   342 create_terrain SPAWN_TERRAIN
>   343 create_terrain SPAWN_TERRAIN
>   344 create_terrain SPAWN_TERRAIN
>   345 create_terrain SPAWN_TERRAIN
>   346 create_terrain SPAWN_TERRAIN
>   347 create_terrain SPAWN_TERRAIN
>   348 create_terrain SPAWN_TERRAIN
>   349 create_terrain SPAWN_TERRAIN
>   350 create_terrain SPAWN_TERRAIN
>   351 create_terrain SPAWN_TERRAIN
>   352 create_terrain SPAWN_TERRAIN
>   354-362 create_terrain MIDDLE_FOREST
>   364-371 create_terrain MIDDLE_BLEND_A
>   373-380 create_terrain MIDDLE_BLEND_B
>   382-390 create_terrain MIDDLE_BLEND_C
>   392-399 create_terrain MIDDLE_BLEND_D
>   401-408 create_terrain OUTSIDE_BLEND_A
>   410-417 create_terrain OUTSIDE_BLEND_B
>   419-426 create_terrain RESOURCE_TRANSITION_C
>   428-434 create_terrain SPAWN_BLEND_A
>   436-442 create_terrain SPAWN_BLEND_B
>   444-450 create_terrain SPAWN_BLEND_C
> 452-453 <CONNECTION_GENERATION>: 0 blocks, 0 `if`
> 454-1543 <OBJECTS_GENERATION>: 24 blocks, 6 `if`
>
> Names that exist: AESTHETICS, BUILDING_DISTANCE = 6, LUMBER_CAMP_CAA_A = 7001, EMPIRE_WARS_WOOD_IGNORE, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_DISTANCE = 12, HERDABLE_DISTANCE = 14, HERDABLE_STARTING_COUNT_FOUR, FORAGE_BUSH_PRIMARY_EDGE_DISTANCE = 4, FORAGE_BUSH_PRIMARY_CLIFF_DISTANCE = 2, FORAGE_BUSH_PRIMARY_FOREST_DISTANCE = 2, FORAGE_BUSH_PRIMARY_ZONE_DISTANCE = 4, FORAGE_BUSH_PRIMARY_DISTANCE = 6.
>
> Actor areas that are taken: 10201 (PLACEHOLDER_GENERIC), 100 (FORAGE_BUSH), 10102 (PLACEHOLDER_GENERIC), 10100 (PLACEHOLDER_GENERIC), 10101 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1011 (GOLD), 11011 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1050 (LUREABLE_B), 1500 (RELIC).
>
> Lines 354 to 362:
> ```rms
>   create_terrain MIDDLE_FOREST
>   {
>     base_terrain MIDDLE_TERRAIN
>     land_percent 1
>     number_of_clumps 16
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 16 and is now 5. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 354 to 362:
```rms
  create_terrain MIDDLE_FOREST
  {
    base_terrain MIDDLE_TERRAIN
    land_percent 1
    number_of_clumps 5
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 2
  }
```

---

### 291

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 5 gold piles here, not 4.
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
> Lines 496 to 507:
> ```rms
> create_object GOLD
> {
>   number_of_objects        4
>   group_placement_radius      3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      12
>   max_distance_to_players      16
>   min_distance_group_placement  4
>   max_distance_to_other_zones  5
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 4 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 496 to 507:
```rms
create_object GOLD
{
  number_of_objects        5
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      12
  max_distance_to_players      16
  min_distance_group_placement  4
  max_distance_to_other_zones  5
}
```

---

### 292

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: 70 hills instead of 35.
>
> The script has 14,624 characters in 753 lines. What stands where:
> 38-46 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 47-52 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 53-81 <LAND_GENERATION>: 2 blocks, 0 `if`
> 82-150 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
> 151-725 <OBJECTS_GENERATION>: 30 blocks, 5 `if`
> 726-736 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   728-735 create_elevation 5
> 737-753 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD.
>
> Lines 728 to 735:
> ```rms
> create_elevation 5
> {
>  base_terrain GRASS2
>   number_of_clumps 35
>   number_of_tiles 14000
> clumping_factor 1
> spacing 8
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 35 and is now 70. `number_of_tiles` stays and is divided among them, so each hill is smaller now.

Instead of lines 728 to 735:
```rms
create_elevation 5
{
 base_terrain GRASS2
  number_of_clumps 70
  number_of_tiles 14000
clumping_factor 1
spacing 8
}
```

---

### 293

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want fewer but larger woods. Look at `BASE_FOREST_EDGE`.
>
> The script has 80,935 characters in 2,872 lines. What stands where:
> 1-309 before the first section: 0 blocks, 3 `if`
> 310-332 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 333-1001 <LAND_GENERATION>: 8 blocks, 5 `if`
> 1002-1011 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1012-1015 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 1016-1850 <TERRAIN_GENERATION>: 79 blocks, 2 `if`
>   ... more ...
>   1149-1157 create_terrain PLACEHOLDER_TERRAIN_A
>   1159-1167 create_terrain BEACH_TERRAIN
>   1169-1176 create_terrain WATER_SHALLOW
>   1178-1186 create_terrain PLACEHOLDER_TERRAIN_A
>   1188-1196 create_terrain BEACH_TERRAIN
>   1198-1205 create_terrain WATER_SHALLOW
>   1207-1215 create_terrain PLACEHOLDER_TERRAIN
>   1217-1231 create_terrain BEACH_TERRAIN
>   1233-1240 create_terrain WATER_SHALLOW
>   1242-1249 create_terrain WATER_MEDIUM
>   1251-1258 create_terrain WATER_DEEP
>   1260-1268 create_terrain WATER_SHALLOW
>   1270-1278 create_terrain WATER_SHALLOW
>   1280-1287 create_terrain PLACEHOLDER_TERRAIN_A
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
>     1516-1523 create_terrain BASE_TERRAIN
>     1525-1532 create_terrain BASE_TERRAIN
>     1534-1541 create_terrain BASE_TERRAIN
>     1543-1550 create_terrain BASE_TERRAIN
>     1552-1559 create_terrain BASE_TERRAIN
>     1561-1568 create_terrain BASE_TERRAIN
>     1570-1577 create_terrain BASE_TERRAIN
>     1579-1586 create_terrain BASE_TERRAIN
>     1588-1595 create_terrain BASE_TERRAIN
>   ... more ...
> 1851-2872 <OBJECTS_GENERATION>: 25 blocks, 3 `if`
>
> Names that exist: AESTHETICS, EXTRA_STUFF, RELIC_SPACING = 32, RELIC_TYPE_SCATTER, SALTWATER_SPACING = 8, CAPTURE_RANDOM, CAPTURE_ACTOR_AREA_RADIUS = 16, CAPTURE_ZONE_DISTANCE = 8, CAPTURE_DISTANCE = 18, REGICIDE_SAFE, VILLAGER_DISTANCE = 0, RESOURCE_RESTRICTION = 2, RESOURCE_SPACING_FAR = 20, RESOURCE_SPACING_DEFAULT = 12, PRELIMINARIES, COLD_THEME.
>
> Actor areas that are taken: 21 (VILLAGER), 40 (HUT_A), 60 (STRAGGLER_SPAWN), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B), 1060 (FURBEARER_B), 1100 (PREDATOR_A).
>
> Lines 1370 to 1378:
> ```rms
>   create_terrain BASE_FOREST_EDGE
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 14
>     number_of_clumps 24
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 4
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 24 and is now 12. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 1370 to 1378:
```rms
  create_terrain BASE_FOREST_EDGE
  {
    base_terrain BASE_TERRAIN
    land_percent 14
    number_of_clumps 12
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 4
  }
```

---

### 294

> **They ask:** The deer should lie 14 to 20 tiles from the town.
>
> > *[Map of 10,301 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 18 to 24 tiles and is now 14 to 20. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 18
  max_distance_to_players 24
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 4
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 14
  max_distance_to_players 20
}
```

All else stays as it was. I have read it, not played it.

---

### 295

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The stone should lie 16 to 20 tiles from the town.
>
> The script has 25,071 characters in 1,134 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-89 <LAND_GENERATION>: 2 blocks, 0 `if`
> 90-132 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 133-143 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 144-1110 <OBJECTS_GENERATION>: 57 blocks, 16 `if`
>   ... more ...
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
>     825-835 create_object GOLD
>   ... more ...
> 1111-1134 <CONNECTION_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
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

**Vitruvius:** The ring was 10 to 14 tiles and is now 16 to 20. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 597 to 608:
```rms
create_object STONE
{
  number_of_objects          5
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    16
  max_distance_to_players    20
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

---

### 296

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 40 percent of the map, not 30.
>
> The script has 17,910 characters in 847 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-43 <LAND_GENERATION>: 2 blocks, 0 `if`
>   8 base_terrain WATER
>   10-22 create_player_lands
>   24-41 create_land
> 44-68 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
> 69-826 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
> 827-847 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 10 to 22:
> ```rms
> create_player_lands
> {
>   terrain_type  GRASS
>   land_percent                     30
>   right_border                     8
>   left_border                      8
>   top_border                       8
>   bottom_border                    8
>   base_size                        13
>   border_fuzziness                 15
>   clumping_factor                  15
>   other_zone_avoidance_distance    7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 30 and is now 40. That is for all players together: with eight, each has an eighth of it.

Instead of lines 10 to 22:
```rms
create_player_lands
{
  terrain_type  GRASS
  land_percent                     40
  right_border                     8
  left_border                      8
  top_border                       8
  bottom_border                    8
  base_size                        13
  border_fuzziness                 15
  clumping_factor                  15
  other_zone_avoidance_distance    7
}
```

---

### 297

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 20 to 24 tiles from the town. The wolves eat my villagers in the first minute. Keep them away from the towns.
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
> Lines 573 to 584:
> ```rms
> create_object DEER
> {
>   number_of_objects 4
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 1
>   min_distance_to_players 17
>   max_distance_to_players 21
>   set_circular_placement
> }
> ```
>
> Lines 689 to 698:
> ```rms
> create_object WOLF {
>   number_of_groups 9320
>   set_loose_grouping
>   number_of_objects 1
>   set_gaia_object_only
>   min_distance_group_placement 4
>   temp_min_distance_group_placement 32
>   min_distance_to_players 40
>   set_circular_placement
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object DEER`:** the ring was 17 to 21 tiles and is now 20 to 24. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object WOLF`:** `min_distance_to_players` was 40 and is now 45. They begin that far away; they may still walk nearer. The number is my choice; change it as you like.

Instead of lines 573 to 584:
```rms
create_object DEER
{
  number_of_objects 4
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 1
  min_distance_to_players 20
  max_distance_to_players 24
  set_circular_placement
}
```

Instead of lines 689 to 698:
```rms
create_object WOLF {
  number_of_groups 9320
  set_loose_grouping
  number_of_objects 1
  set_gaia_object_only
  min_distance_group_placement 4
  temp_min_distance_group_placement 32
  min_distance_to_players 45
  set_circular_placement
}
```

---

### 298

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change the salmons from 9 to 18.
>
> The script has 37,138 characters in 929 lines. What stands where:
> 1-26 before the first section: 0 blocks, 0 `if`
> 27-53 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 54-254 <LAND_GENERATION>: 159 blocks, 1 `if`
> 255-258 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 259-409 <TERRAIN_GENERATION>: 16 blocks, 1 `if`
> 410-448 <CONNECTION_GENERATION>: 3 blocks, 0 `if`
> 449-929 <OBJECTS_GENERATION>: 41 blocks, 4 `if`
>   ... more ...
>   507-513 create_object ONGRID_PLACEHOLDER_2 for every player
>   514-520 create_object ONGRID_PLACEHOLDER_2 for every player
>   521-527 create_object ONGRID_PLACEHOLDER_2 for every player
>   528-534 create_object ONGRID_PLACEHOLDER_2 for every player
>   535-541 create_object ONGRID_PLACEHOLDER_2 for every player
>   542-548 create_object ONGRID_PLACEHOLDER_2 for every player
>   549-555 create_object ONGRID_PLACEHOLDER_2 for every player
>   556-562 create_object ONGRID_PLACEHOLDER_2 for every player
>   564-571 create_object VILLAGER for every player
>   572-574 if REGICIDE / else: KING, SCOUT
>   575 {
>   576 set_place_for_every_player
>   577 actor_area_to_place_in 1006
>   578 avoid_actor_area 777
>   579 max_distance_to_players 20
>   580 set_circular_placement
>   581 }
>   582-600 if REGICIDE: VILLAGER, CASTLE
>   602-645 if SINGLE_EYE / else: VILLAGER, KING, SCOUT, CASTLE
>   647-649 if EMPIRE_WARS
>   651-657 create_object MARLIN1
>   658-667 create_object DLC_MANGROVE_TREE for every player
>   668-677 create_object DLC_MANGROVE_TREE for every player
>   679-692 create_object DLC_ORANGEBUSH for every player
>   694-707 create_object GOLD for every player
>   709-723 create_object GOLD for every player
>   725-740 create_object STONE for every player
>   742-759 create_object STONE for every player
>   762-773 create_object GOLD for every player
>   776-786 create_object ONGRID_PLACEHOLDER_2 for every player
>   787-793 create_object STONE for every player
>   795-804 create_object DLC_ELEPHANT for every player
>   806-816 create_object DLC_IBEX for every player
>   818-830 create_object DLC_GOAT for every player
>   831-837 create_object DLC_GOAT for every player
>   840-851 create_object DLC_GOAT for every player
>   853-862 create_object WOLF
>   864-869 create_object SALMON
>   870-878 create_object SHORE_FISH
>   881-888 create_object STRAGGLER_A for every player
>   889-896 create_object STRAGGLER_A for every player
>   899-908 create_object STRAGGLER_A
>   911-914 create_object DLC_VULTURE
>   917-923 create_object DLC_ANIMALSKELETON
>   924-929 create_object SKELETON
>
> Names that exist: PROJ = 676, INVIS_COMBATANT = 94, BLACK_TILE = 306, FLAME4 = 1336, ONGRID_PLACEHOLDER_2 = 1613, ONGRID_PLACEHOLDER = 278, STRAGGLER_A = 1250, GRAVEL = 70, MUD = 76, WET_ROCK = 82, UNDERBRUSH_LEAVES = 71, EVIL_FOG = 69, WATER_BROWN = 96, SINGLE_EYE, DOUBLE_EYE.
>
> Actor areas that are taken: 1010 (ONGRID_PLACEHOLDER_2), 1012 (ONGRID_PLACEHOLDER_2), 1015 (ONGRID_PLACEHOLDER_2), 1020 (ONGRID_PLACEHOLDER_2), 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1036 (ONGRID_PLACEHOLDER_2), 777 (VILLAGER), 778 (VILLAGER), 20 (DLC_ORANGEBUSH), 21 (GOLD), 22 (GOLD), 23 (STONE), 25 (STONE), 10 (ONGRID_PLACEHOLDER_2), 6 (DLC_GOAT).
>
> Lines 864 to 869:
> ```rms
> create_object SALMON {
>   number_of_objects 9
>   min_distance_to_players 3
>   place_on_specific_land_id 15
>   temp_min_distance_group_placement 6
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 9 and is now 18.

Instead of lines 864 to 869:
```rms
create_object SALMON {
  number_of_objects 18
  min_distance_to_players 3
  place_on_specific_land_id 15
  temp_min_distance_group_placement 6
}
```

---

### 299

> **They ask:** 20 hills instead of 10.
>
> > *[Map of 10,958 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_clumps` was 10 and is now 20. `number_of_tiles` stays and is divided among them, so each hill is smaller now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

This goes out:

```rms
create_elevation        3
{
  base_terrain       LEAVES
  number_of_clumps     10
  number_of_tiles     600
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation        3
{
  base_terrain       LEAVES
  number_of_clumps     20
  number_of_tiles     600
  set_scale_by_groups
}
```

All else stays as it was. I have read it, not played it.

---

### 300

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The gold should lie 9 to 13 tiles from the town.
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
> Lines 496 to 507:
> ```rms
> create_object GOLD
> {
>   number_of_objects        4
>   group_placement_radius      3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      12
>   max_distance_to_players      16
>   min_distance_group_placement  4
>   max_distance_to_other_zones  5
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 12 to 16 tiles and is now 9 to 13. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 496 to 507:
```rms
create_object GOLD
{
  number_of_objects        4
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      9
  max_distance_to_players      13
  min_distance_group_placement  4
  max_distance_to_other_zones  5
}
```

---

[Next page](tune_v1_15.md)
