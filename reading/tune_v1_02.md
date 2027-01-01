# For the next class: small wishes about a real map, number by number, page 2 of 30

### 22

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 6 sheep here, not 4.
>
> The script has 28,736 characters in 1,020 lines. What stands where:
> 1-9 before the first section: 0 blocks, 0 `if`
> 10-217 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 218-327 <LAND_GENERATION>: 9 blocks, 0 `if`
> 328-337 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 338-464 <CONNECTION_GENERATION>: 7 blocks, 0 `if`
> 465-1020 <OBJECTS_GENERATION>: 50 blocks, 2 `if`
>   467-470 create_object TOWN_CENTER for every player
>   473-479 create_object VILLAGER for every player
>   481-487 create_object SCOUT for every player
>   489-512 if REGICIDE: KING, VILLAGER, CASTLE
>   514-523 create_object SHEEP for every player
>   525-530 create_object FARM for every player
>   532-540 create_object HOUSE for every player
>   543-562 create_object GOLD for every player
>   565-582 create_object STONE for every player
>   584-612 create_object DLC_PIG for every player
>   614-645 create_object DEER for every player
>   647-657 create_object BOAR for every player
>   660-672 create_object FORAGE
>   674-683 create_object DEER
>   685-694 create_object WOLF
>   698-703 create_object MAP_REVEALER for every player
>   705-717 if KING_OT_HILL / else: MONUMENT
>   719-725 create_object LONG_SWORDSMAN
>   728-737 create_object SPAWN_MONASTERY
>   738-744 create_object RELIC for every player
>   745-752 create_object SPAWN_MARKET_C
>   753-760 create_object SPAWN_TRADE_WORKSHOP
>   761-768 create_object SPAWN_FORTRESS_CASTLE
>   769-776 create_object SPAWN_UNIVERSITY
>   777-784 create_object SPAWN_SIEGE_WORKSHOP
>   785-792 create_object SPAWN_BLACKSMITH
>   793-800 create_object SPAWN_BARRACKS_C
>   801-808 create_object SPAWN_STABLE_C
>   811-818 create_object SPAWN_TRADE_WORKSHOP
>   819-826 create_object SPAWN_BLACKSMITH_F
>   827-834 create_object SPAWN_STABLE_F
>   835-842 create_object SPAWN_BARRACKS_F
>   843-850 create_object SPAWN_ARCHERY_RANGE
>   853-861 create_object SPAWN_MARKET
>   862-870 create_object SPAWN_BARRACKS
>   871-879 create_object SPAWN_STABLE
>   881-889 create_object FOLWARK
>   890-898 create_object SPAWN_MILL_F
>   899-907 create_object SPAWN_MILL
>   911-918 create_object SPAWN_HOUSE_C
>   919-926 create_object SPAWN_HOUSE_F
>   927-934 create_object SPAWN_GUARD_TOWER
>   936-942 create_object SPAWN_HOUSE_F
>   943-951 create_object SPAWN_WATCH_TOWER
>   953-961 create_object SPAWN_HOUSE_F
>   ... more ...
>
> Names that exist: RUBBLE_OUTPOST = 1405, SPAWN_OUTPOST = 1700, RUBBLE_WATCH_TOWER = 1436, SPAWN_WATCH_TOWER = 1696, RUBBLE_GUARD_TOWER = 1437, SPAWN_GUARD_TOWER = 1695, RUBBLE_MILL = 1404, SPAWN_MILL = 1694, RUBBLE_MILL_F = 1411, SPAWN_MILL_F = 1693, RUBBLE_FOLWARK = 1528, SPAWN_FOLWARK = 1654, FOLWARK = 1734, RUBBLE_BARRACKS = 1402, SPAWN_BARRACKS = 1645, RUBBLE_ARCHERY_RANGE = 1415.
>
> Actor areas that are taken: 87 (GOLD), 89 (STONE), 2 (SPAWN_MONASTERY).
>
> Lines 514 to 523:
> ```rms
> create_object SHEEP {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   set_circular_placement
>   find_closest
>   avoid_forest_zone 2
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 4 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 514 to 523:
```rms
create_object SHEEP {
  number_of_objects 6
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  set_circular_placement
  find_closest
  avoid_forest_zone 2
}
```

---

### 23

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 24 percent of the map, not 35.
>
> The script has 19,308 characters in 932 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-18 <LAND_GENERATION>: 1 blocks, 0 `if`
>   8 base_terrain GRASS3
>   9-17 create_player_lands
> 19-77 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
> 78-932 <OBJECTS_GENERATION>: 34 blocks, 28 `if`
>
> Names that exist: BAMBOO__, JUNGLE__, PALM__, PINE__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD.
>
> Lines 9 to 17:
> ```rms
> create_player_lands
> {
>       terrain_type GRASS2
>       land_percent 35
>   base_size 14
>   border_fuzziness 20
>       clumping_factor 20
>   set_zone_randomly
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 35 and is now 24. That is for all players together: with eight, each has an eighth of it.

Instead of lines 9 to 17:
```rms
create_player_lands
{
      terrain_type GRASS2
      land_percent 24
  base_size 14
  border_fuzziness 20
      clumping_factor 20
  set_zone_randomly
}
```

---

### 24

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There are too few wolves.
>
> The script has 30,456 characters in 1,340 lines. What stands where:
> 1-41 before the first section: 0 blocks, 1 `if`
> 42-50 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 51-407 <LAND_GENERATION>: 10 blocks, 1 `if`
> 408-412 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 413-676 <TERRAIN_GENERATION>: 43 blocks, 0 `if`
> 677-791 <CONNECTION_GENERATION>: 9 blocks, 0 `if`
> 792-1340 <OBJECTS_GENERATION>: 41 blocks, 5 `if`
>   ... more ...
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
>   1338-1340 create_object FALCON
>
> Names that exist: ASSIGN_LAND_8, ASSIGN_LAND_7, ASSIGN_LAND_4, ASSIGN_LAND_6, ASSIGN_LAND_2, ASSIGN_LAND_5, ASSIGN_LAND_3, BOTTOM, MIDDLE, TOP, ASSIGN_LAND_1, T1_RIGHT, T1_LEFT, REEDTREE = 1350, FALCON = 1056, BLANKOBJECT = 647.
>
> Actor areas that are taken: 1337 (SEA_ROCKS_1), 1030 (TOWN_CENTER), 6 (DLC_LLAMA), 7 (SHEEP), 8 (DLC_COW).
>
> Lines 1211 to 1224:
> ```rms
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
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_groups` was 2 and is now 4. The number is my choice; change it as you like.

Instead of lines 1211 to 1224:
```rms
create_object WOLF {
  number_of_groups 4
  number_of_objects 2
  set_loose_grouping
  set_gaia_object_only
  max_distance_to_players 35
  set_circular_placement
  avoid_actor_area 1030
  min_distance_group_placement 1
  avoid_forest_zone 1
  temp_min_distance_group_placement 19
  terrain_to_place_on DIRT3
  place_on_specific_land_id 3478
}
```

---

### 25

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills are too high. Keep `PALM_DESERT` 15 tiles away from the middle of the towns.
>
> The script has 18,208 characters in 909 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-64 <LAND_GENERATION>: 3 blocks, 0 `if`
> 65-73 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   66-72 create_elevation 5
> 74-221 <TERRAIN_GENERATION>: 19 blocks, 1 `if`
>   75-79 create_terrain BAMBOO
>   81-86 create_terrain LEAVES
>   88-93 create_terrain BAMBOO
>   95-99 create_terrain GRASS
>   101-106 create_terrain GRASS2
>   108-113 create_terrain GRASS3
>   115-120 create_terrain BAMBOO
>   122-127 create_terrain LEAVES
>   129-134 create_terrain GRASS2
>   136-140 create_terrain BAMBOO
>   142-146 create_terrain GRASS
>   148-164 create_terrain ICE
>   166-171 create_terrain LEAVES
>   173-180 create_terrain PALM_DESERT
>   182-187 create_terrain SNOW
>   189-194 create_terrain GRASS
>   196-201 create_terrain BAMBOO
>   203-207 create_terrain GRASS3
>   209-214 create_terrain GRASS2
>   214 #define STANDARD_RESOURCES
>   215-217 if TINY_MAP / SMALL_MAP
>   218 #define TEAM_RANDOM
> 222-900 <OBJECTS_GENERATION>: 21 blocks, 29 `if`
> 901-909 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PALM__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 66 to 72:
> ```rms
> create_elevation 5 {
>   base_terrain GRASS3
>   number_of_tiles 555
>   number_of_clumps 15
>   set_scale_by_size
>   set_scale_by_groups
> }
> ```
>
> Lines 173 to 180:
> ```rms
> create_terrain PALM_DESERT {
>   base_terrain GRASS3
>   land_percent 3
>   number_of_clumps 6
>   clumping_factor 100
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_elevation 5`:** the number behind `create_elevation` is the greatest height. It was 5 and is now 3. The number is my choice; change it as you like.
- **`create_terrain PALM_DESERT`:** `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 66 to 72:
```rms
create_elevation 3 {
  base_terrain GRASS3
  number_of_tiles 555
  number_of_clumps 15
  set_scale_by_size
  set_scale_by_groups
}
```

Instead of lines 173 to 180:
```rms
create_terrain PALM_DESERT {
  base_terrain GRASS3
  land_percent 3
  number_of_clumps 6
  clumping_factor 100
  set_scale_by_groups
  spacing_to_other_terrain_types 2
  set_avoid_player_start_areas 15
}
```

---

### 26

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `PALM_DESERT` from 13 to 8 percent.
>
> The script has 16,348 characters in 759 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-87 <LAND_GENERATION>: 6 blocks, 0 `if`
> 88-122 <TERRAIN_GENERATION>: 3 blocks, 1 `if`
>   89-97 create_terrain PALM_DESERT
>   99-106 create_terrain DIRT3
>   108-115 create_terrain DESERT
>   115 #define STANDARD_RESOURCES
>   116-118 if TINY_MAP / SMALL_MAP
>   119 #define TEAM_RANDOM
> 123-759 <OBJECTS_GENERATION>: 22 blocks, 28 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 89 to 97:
> ```rms
> create_terrain PALM_DESERT
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 5
>   land_percent                   13
>   number_of_clumps               9
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 13 and is now 8. It is a share of the whole map, divided among the clumps, and only ground of `DIRT` can become wood.

Instead of lines 89 to 97:
```rms
create_terrain PALM_DESERT
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 5
  land_percent                   8
  number_of_clumps               9
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 27

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 20 percent of the map, not 10. There is too little wood. Look at `PALM_DESERT`.
>
> The script has 15,322 characters in 757 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-25 <LAND_GENERATION>: 2 blocks, 0 `if`
>   8 base_terrain GRASS
>   9-17 create_land
>   18-24 create_player_lands
> 26-48 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 49-96 <TERRAIN_GENERATION>: 5 blocks, 1 `if`
>   50-58 create_terrain WATER
>   59-67 create_terrain PALM_DESERT
>   68-74 create_terrain DIRT
>   75-82 create_terrain MED_WATER
>   83-89 create_terrain DEEP_WATER
>   89 #define STANDARD_RESOURCES
>   90-92 if TINY_MAP / SMALL_MAP
>   93 #define TEAM_RANDOM
> 97-757 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 18 to 24:
> ```rms
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 10
>   base_size 12
>   base_elevation 7
> }
> ```
>
> Lines 59 to 67:
> ```rms
> create_terrain PALM_DESERT
> {
>   base_terrain GRASS
>   land_percent 15
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_player_lands`:** `land_percent` was 10 and is now 20. That is for all players together: with eight, each has an eighth of it.
- **`create_terrain PALM_DESERT`:** `land_percent` was 15 and is now 22. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood. The number is my choice; change it as you like.

Instead of lines 18 to 24:
```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 20
  base_size 12
  base_elevation 7
}
```

Instead of lines 59 to 67:
```rms
create_terrain PALM_DESERT
{
  base_terrain GRASS
  land_percent 22
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

---

### 28

> **They ask:** The berry bushes should lie 6 to 8 tiles from the town. A few more deer for every player.
>
> > *[Map of 11,384 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object FORAGE`:** the ring was 10 to 12 tiles and is now 6 to 8. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object DEER`:** `number_of_objects` was 4 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

**1.** This goes out:

```rms
create_object FORAGE
{
  number_of_objects        6
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      12
  min_distance_group_placement  6
  max_distance_to_other_zones  10
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects        6
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      6
  max_distance_to_players      8
  min_distance_group_placement  6
  max_distance_to_other_zones  10
}
```

**2.** This goes out:

```rms
create_object DEER
{
  number_of_objects        4
  group_placement_radius      3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      18
  max_distance_to_players      24
  min_distance_group_placement  9
  max_distance_to_other_zones  10
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects        5
  group_placement_radius      3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      18
  max_distance_to_players      24
  min_distance_group_placement  9
  max_distance_to_other_zones  10
}
```

All else stays as it was. I have read it, not played it.

---

### 29

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `PALM_DESERT` from 12 to 14 percent.
>
> The script has 17,783 characters in 888 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-87 <LAND_GENERATION>: 6 blocks, 0 `if`
> 88-132 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
>   89-97 create_terrain PALM_DESERT
>   99-106 create_terrain DIRT3
>   108-115 create_terrain DESERT
>   116-128 dice: 1 chances
>   129 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 133-888 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 89 to 97:
> ```rms
> create_terrain PALM_DESERT
> {
>   base_terrain DIRT
>   spacing_to_other_terrain_types 5
>   land_percent 12
>   number_of_clumps 9
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 12 and is now 14. It is a share of the whole map, divided among the clumps, and only ground of `DIRT` can become wood.

Instead of lines 89 to 97:
```rms
create_terrain PALM_DESERT
{
  base_terrain DIRT
  spacing_to_other_terrain_types 5
  land_percent 14
  number_of_clumps 9
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 30

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The gold should lie 13 to 21 tiles from the town.
>
> The script has 13,955 characters in 690 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-36 <LAND_GENERATION>: 2 blocks, 0 `if`
> 37-105 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
> 106-128 <ELEVATION_GENERATION>: 1 blocks, 2 `if`
> 129-673 <OBJECTS_GENERATION>: 25 blocks, 13 `if`
>   ... more ...
>   164-168 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   169 #define HOVINKO
>   170-175 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   177 #const STORMY_DOG 862
>   178-202 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   204-210 create_object DORADO
>   211-217 create_object TUNA
>   218-224 create_object SNAPPER
>   225-242 dice: 2 chances
>   244-250 create_object SHORE_FISH
>   251-257 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   259-277 create_object DORADO
>   278-296 create_object TUNA
>   297-315 create_object SNAPPER
>   316-357 dice: 2 chances
>   359-365 create_object SHORE_FISH
>   366-371 create_object RELIC
>   372-375 dice: AMERICANSTYLE, EUROPEANSTYLE
>   377-385 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   387-389 if SPLITNOMAD / STANDARD_RESOURCES
>   391-406 if DEATH_MATCH / else
>   408-410 if SPLITNOMAD / STANDARD_RESOURCES
>   412-435 if DEATH_MATCH / else
>   437-439 if SPLITNOMAD / STANDARD_RESOURCES
>   441-455 if DEATH_MATCH / else
>   457-459 if SPLITNOMAD / STANDARD_RESOURCES
>   461-475 if DEATH_MATCH / else
>   477-479 if SPLITNOMAD / STANDARD_RESOURCES
>   481-493 if DEATH_MATCH / else
>   495-497 if SPLITNOMAD / STANDARD_RESOURCES
>   499-504 create_object SCOUT for every player
>   508-531 create_object FORAGE
>   533-543 create_object GOLD
>   545-555 create_object STONE
>   557-568 create_object FORAGE for every player
>   570-581 create_object STONE for every player
>   583-594 create_object GOLD for every player
>   597-605 create_object SHEEP for every player
>   607-616 create_object SHEEP for every player
>   618-629 create_object DEER for every player
>   632 #define PALM__
>   634-642 create_object JUNGLETREE
>   644-650 create_object PALMTREE
>   653-661 create_object PALM_FOREST_TREE for every player
>   662-670 create_object PALM_FOREST_TREE for every player
> 674-690 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 583 to 594:
> ```rms
> create_object GOLD
> {
>   number_of_objects        5
>   group_placement_radius      3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      10
>   max_distance_to_players      18
>   min_distance_group_placement  3
> max_distance_to_other_zones  5
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 10 to 18 tiles and is now 13 to 21. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 583 to 594:
```rms
create_object GOLD
{
  number_of_objects        5
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      13
  max_distance_to_players      21
  min_distance_group_placement  3
max_distance_to_other_zones  5
}
```

---

### 31

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The stone should lie 10 to 14 tiles from the town.
>
> The script has 13,533 characters in 709 lines. What stands where:
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-40 <LAND_GENERATION>: 3 blocks, 0 `if`
> 41-63 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
> 64-694 <OBJECTS_GENERATION>: 21 blocks, 17 `if`
>   74-80 create_object TOWN_CENTER for every player
>   82-87 create_object VILLAGER for every player
>   89-95 create_object SCOUT for every player
>   96-118 if REGICIDE: VILLAGER, KING, CASTLE
>   119 #define ISLAND_DECENT
>   121-139 create_object GOLD
>   141-159 create_object STONE
>   161-169 create_object OAK_FOREST_TREE for every player
>   170-178 create_object OAK_FOREST_TREE for every player
>   180-189 create_object SHEEP for every player
>   191-200 create_object SHEEP for every player
>   202-211 create_object DEER for every player
>   213-222 create_object BOAR for every player
>   224-233 create_object BOAR for every player
>   236-247 create_object GOLD for every player
>   250-261 create_object GOLD for every player
>   264-276 create_object STONE for every player
>   279-289 create_object FORAGE for every player
>   290-302 if LARGE_MAP: FORAGE
>   304-316 if HUGE_MAP: FORAGE
>   318-330 if GIGANTIC_MAP: FORAGE
>   332-344 if TINY_MAP: GOLD
>   346-357 if SMALL_MAP: GOLD
>   359-371 if MEDIUM_MAP: GOLD
>   373-385 if LARGE_MAP: GOLD
>   387-399 if HUGE_MAP: GOLD
>   401-413 if GIGANTIC_MAP: GOLD
>   415-427 if TINY_MAP: STONE
>   429-441 if SMALL_MAP: STONE
>   443-455 if MEDIUM_MAP: STONE
>   457-469 if LARGE_MAP: STONE
>   471-483 if HUGE_MAP: STONE
>   485-497 if GIGANTIC_MAP: STONE
>   499-503 dice: CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   505-519 create_object DORADO
>   520-534 create_object TUNA
>   535-549 create_object SNAPPER
>   550-583 dice: 2 chances
>   585-591 create_object SHORE_FISH
>   592-596 dice: RELICCOOL, RELICFEW, RELICBAD
>   598-628 create_object RELIC
>   629-633 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE
>   635-678 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE: HAWK, MACAW
>   680-693 dice: 1 chances
> 695-709 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, ISLAND_DECENT, STARDOM.
>
> Lines 264 to 276:
> ```rms
> create_object STONE
> {
>   number_of_objects          4
>   number_of_groups 2
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    14
>   max_distance_to_players    18
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 14 to 18 tiles and is now 10 to 14. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 264 to 276:
```rms
create_object STONE
{
  number_of_objects          4
  number_of_groups 2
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

### 32

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Fewer deer for every player.
>
> The script has 12,631 characters in 629 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-54 <LAND_GENERATION>: 1 blocks, 1 `if`
> 55-119 <TERRAIN_GENERATION>: 4 blocks, 1 `if`
> 120-150 <ELEVATION_GENERATION>: 2 blocks, 2 `if`
> 151-629 <OBJECTS_GENERATION>: 21 blocks, 13 `if`
>   ... more ...
>   158 #define INGENTING #define NORMALVILLS
>   159-164 create_object VILLAGER for every player
>   165-184 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   185 #define NIC
>   186-190 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   191 #define HOVINKO
>   195-205 create_object GOLD
>   207-217 create_object STONE
>   218-223 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   225 #const STORMY_DOG 862
>   226-250 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   252-258 create_object DORADO
>   259-265 create_object TUNA
>   266-272 create_object SNAPPER
>   273-290 dice: 2 chances
>   292-298 create_object SHORE_FISH
>   299-305 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   307-325 create_object DORADO
>   326-344 create_object TUNA
>   345-363 create_object SNAPPER
>   364-405 dice: 2 chances
>   407-413 create_object SHORE_FISH
>   414-419 create_object RELIC
>   420-423 dice: AMERICANSTYLE, EUROPEANSTYLE
>   425-433 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   435-437 if SPLITNOMAD / STANDARD_RESOURCES
>   439-454 if DEATH_MATCH / else
>   456-458 if SPLITNOMAD / STANDARD_RESOURCES
>   460-483 if DEATH_MATCH / else
>   485-487 if SPLITNOMAD / STANDARD_RESOURCES
>   489-503 if DEATH_MATCH / else
>   505-507 if SPLITNOMAD / STANDARD_RESOURCES
>   509-523 if DEATH_MATCH / else
>   525-527 if SPLITNOMAD / STANDARD_RESOURCES
>   529-541 if DEATH_MATCH / else
>   543-545 if SPLITNOMAD / STANDARD_RESOURCES
>   547-552 create_object SCOUT for every player
>   553-562 create_object SHEEP for every player
>   564-573 create_object SHEEP for every player
>   575-584 create_object SHEEP for every player
>   586-595 create_object DEER for every player
>   597-606 create_object BOAR for every player
>   609 #define PINE__
>   612-620 create_object PINE_FOREST_TREE for every player
>   621-629 create_object PINE_FOREST_TREE for every player
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 586 to 595:
> ```rms
> create_object DEER
> {
>   number_of_objects 3
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 3 and is now 2. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 586 to 595:
```rms
create_object DEER
{
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
}
```

---

### 33

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 7 deer here, not 4.
>
> The script has 17,582 characters in 864 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-74 <LAND_GENERATION>: 5 blocks, 0 `if`
> 75-87 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 88-864 <OBJECTS_GENERATION>: 27 blocks, 28 `if`
>   ... more ...
>   237-255 create_object TUNA
>   256-274 create_object SNAPPER
>   275-316 dice: 2 chances
>   318-324 create_object SHORE_FISH
>   325-330 create_object RELIC
>   331-334 dice: AMERICANSTYLE, EUROPEANSTYLE
>   336-344 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   346-348 if SPLITNOMAD / STANDARD_RESOURCES
>   350-365 if DEATH_MATCH / else
>   367-369 if SPLITNOMAD / STANDARD_RESOURCES
>   371-394 if DEATH_MATCH / else
>   396-398 if SPLITNOMAD / STANDARD_RESOURCES
>   400-414 if DEATH_MATCH / else
>   416-418 if SPLITNOMAD / STANDARD_RESOURCES
>   420-434 if DEATH_MATCH / else
>   436-438 if SPLITNOMAD / STANDARD_RESOURCES
>   440-452 if DEATH_MATCH / else
>   454-456 if SPLITNOMAD / STANDARD_RESOURCES
>   458-463 create_object SCOUT for every player
>   465-474 create_object SHEEP for every player
>   476-485 create_object SHEEP for every player
>   487-496 create_object SHEEP for every player
>   498-507 create_object DEER for every player
>   509-518 create_object BOAR for every player
>   520-529 create_object BOAR for every player
>   532-543 create_object GOLD for every player
>   545-556 create_object GOLD for every player
>   558-570 create_object GOLD for every player
>   573-584 create_object STONE for every player
>   586-598 create_object STONE for every player
>   601-611 create_object FORAGE for every player
>   612-623 if TINY_MAP: GOLD
>   625-636 if SMALL_MAP: GOLD
>   638-650 if MEDIUM_MAP: GOLD
>   652-664 if LARGE_MAP: GOLD
>   666-678 if HUGE_MAP: GOLD
>   680-692 if GIGANTIC_MAP: GOLD
>   694-706 if TINY_MAP: STONE
>   708-720 if SMALL_MAP: STONE
>   722-734 if MEDIUM_MAP: STONE
>   736-748 if LARGE_MAP: STONE
>   750-762 if HUGE_MAP: STONE
>   764-776 if GIGANTIC_MAP: STONE
>   778-790 if LARGE_MAP: FORAGE
>   792-804 if HUGE_MAP: FORAGE
>   ... more ...
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 498 to 507:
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

**Vitruvius:** `number_of_objects` was 4 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 498 to 507:
```rms
create_object DEER
{
  number_of_objects 7
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

---

### 34

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Set the wolves from 2 to 1. The relics lie in a heap. Scatter them.
>
> The script has 5,827 characters in 340 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-34 <LAND_GENERATION>: 2 blocks, 0 `if`
> 35-64 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 65-330 <OBJECTS_GENERATION>: 22 blocks, 1 `if`
>   67-75 create_object PALMTREE for every player
>   77-85 create_object PALMTREE for every player
>   87-94 create_object TOWN_CENTER for every player
>   96-102 create_object VILLAGER for every player
>   104-110 create_object SCOUT for every player
>   112-136 if REGICIDE: VILLAGER, KING, CASTLE
>   138-146 create_object SHEEP for every player
>   148-157 create_object SHEEP for every player
>   159-169 create_object DEER for every player
>   171-182 create_object FORAGE for every player
>   184-195 create_object GOLD for every player
>   197-208 create_object STONE for every player
>   210-217 create_object SHORE_FISH
>   219-227 create_object DORADO
>   229-237 create_object SALMON
>   239-247 create_object MARLIN1
>   249-260 create_object SHEEP
>   262-272 create_object DEER
>   274-285 create_object GOLD
>   287-298 create_object STONE
>   300-311 create_object FORAGE
>   313-322 create_object WOLF
>   324-329 create_object RELIC
> 331-340 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Lines 313 to 322:
> ```rms
> create_object WOLF
> {
> terrain_to_place_on GRASS
> number_of_groups 2
> number_of_objects 1
> set_loose_grouping
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 10
> }
> ```
>
> Lines 324 to 329:
> ```rms
> create_object RELIC
> {
> terrain_to_place_on GRASS
> number_of_objects 5
> temp_min_distance_group_placement 20
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object WOLF`:** `number_of_groups` was 2 and is now 1. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.
- **`create_object RELIC`:** `temp_min_distance_group_placement` was 20 and is now 26. It keeps the relics apart from each other, and troubles nothing that is placed later. The number is my choice; change it as you like.

Instead of lines 313 to 322:
```rms
create_object WOLF
{
terrain_to_place_on GRASS
number_of_groups 1
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
}
```

Instead of lines 324 to 329:
```rms
create_object RELIC
{
terrain_to_place_on GRASS
number_of_objects 5
temp_min_distance_group_placement 26
}
```

---

### 35

> **They ask:** Bring the stone farther from the towns. The deer should lie 12 to 14 tiles from the town.
>
> > *[Map of 9,009 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object STONE`:** the ring was 8 to 11 tiles and is now 11 to 14. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.
- **`create_object DEER`:** the ring was 9 to 11 tiles and is now 12 to 14. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

**1.** This goes out:

```rms
create_object STONE /* primary */
{
    number_of_objects          3
    group_placement_radius     3
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players    8
    max_distance_to_players    11
    min_distance_group_placement  7
}
```

and this comes in:

```rms
create_object STONE /* primary */
{
    number_of_objects          3
    group_placement_radius     3
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players    11
    max_distance_to_players    14
    min_distance_group_placement  7
}
```

**2.** This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 9
  max_distance_to_players 11

}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 12
  max_distance_to_players 14

}
```

All else stays as it was. I have read it, not played it.

---

### 36

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make these gold piles richer, but not more of them.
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

**Vitruvius:** `resource_delta 300` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it. The number is my choice; change it as you like.

Instead of lines 496 to 507:
```rms
create_object GOLD
{
  number_of_objects        4
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      12
  max_distance_to_players      16
  min_distance_group_placement  4
  max_distance_to_other_zones  5
  resource_delta 300
}
```

---

### 37

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want many small woods instead of a few large ones. Look at `BASE_FOREST`.
>
> The script has 43,476 characters in 1,281 lines. What stands where:
> 1-77 before the first section: 0 blocks, 2 `if`
> 78-97 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 98-196 <LAND_GENERATION>: 2 blocks, 1 `if`
> 197-206 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 207-210 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 211-354 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
>   212 #include_drs includes/colour.inc
>   213 color_correction COLOUR_MOOD
>   215-222 create_terrain BASE_TERRAIN
>   224-233 create_terrain BASE_FOREST
>   235-242 create_terrain BASE_BLEND_A
>   244-251 create_terrain BASE_BLEND_B
>   253-260 create_terrain BASE_BLEND_C
>   262-269 create_terrain BASE_BLEND_D
>   271-278 create_terrain BASE_BLEND_E
>   280-287 create_terrain BASE_BLEND_F
>   289-296 create_terrain BASE_BLEND_G
>   298-321 create_terrain SPAWN_FOREST
>   323-329 create_terrain SPAWN_BLEND_A
>   331-337 create_terrain SPAWN_BLEND_B
>   339-345 create_terrain SPAWN_BLEND_C
>   347-353 create_terrain SPAWN_BLEND_D
> 355-371 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 372-1281 <OBJECTS_GENERATION>: 19 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_DISTANCE = 10, HUNTABLE_SMALL_PLACEMENT_ID = 10205, HUNTABLE_SMALL_TIGHT_GROUPING, HUNTABLE_SMALL_DISTANCE = 10, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 6, HERDABLE_DISTANCE = 10, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_DISTANCE = 14, STONE_SECONDARY_SIZE = 2.
>
> Actor areas that are taken: 7000 (ROCK_A), 7001 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1045 (HUNTABLE_B), 1060 (FURBEARER_B), 1011 (RELIC), 8000 (ROCK_A), 8001 (ROCK_A), 8002 (FELLED_TREE), 8003 (STUMP).
>
> Lines 224 to 233:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 32
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>     set_avoid_player_start_areas
>     terrain_mask 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 32 and is now 64. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 224 to 233:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 8
    number_of_clumps 64
    set_scale_by_groups
    spacing_to_other_terrain_types 3
    set_avoid_player_start_areas
    terrain_mask 2
  }
```

---

### 38

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Sometimes `OUTSIDE_FOREST` grows right beside my Town Center. Stop that. Keep `TRANSITION_FOREST` 12 tiles away from the middle of the towns.
>
> The script has 52,156 characters in 1,609 lines. What stands where:
> 1-192 before the first section: 0 blocks, 1 `if`
> 193-213 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 214-266 <LAND_GENERATION>: 2 blocks, 0 `if`
> 267-277 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 278-281 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 282-603 <TERRAIN_GENERATION>: 76 blocks, 1 `if`
>   283 #include_drs includes/colour.inc
>   284 color_correction COLOUR_MOOD
>   286-292 create_terrain OUTSIDE_TERRAIN
>   294-300 create_terrain TRANSITION_TERRAIN
>   302-308 create_terrain SPAWN_PLACEHOLDER
>   310-317 create_terrain OUTSIDE_TERRAIN
>   319-327 create_terrain OUTSIDE_TERRAIN
>   329-334 create_terrain TRANSITION_TERRAIN
>   336-342 create_terrain SPAWN_PLACEHOLDER
>   344-351 create_terrain BASE_TERRAIN
>   353-361 create_terrain BASE_TERRAIN
>   363-368 create_terrain TRANSITION_TERRAIN
>   370-378 create_terrain OUTSIDE_FOREST
>   380-387 create_terrain TRANSITION_FOREST
>   389-397 create_terrain BASE_FOREST
>   399-406 create_terrain TRANSITION_FOREST_VARIATION
>   408-415 create_terrain BASE_FOREST_VARIATION
>   417-424 create_terrain OUTSIDE_FOREST_VARIATION
>   426 create_terrain OUTSIDE_TERRAIN
>   427 create_terrain OUTSIDE_TERRAIN
>   428 create_terrain TRANSITION_TERRAIN
>   429 create_terrain TRANSITION_TERRAIN
>   430 create_terrain BASE_TERRAIN
>   431 create_terrain BASE_TERRAIN
>   432 create_terrain OUTSIDE_TERRAIN
>   433 create_terrain OUTSIDE_TERRAIN
>   434 create_terrain TRANSITION_TERRAIN
>   435 create_terrain TRANSITION_TERRAIN
>   436 create_terrain BASE_TERRAIN
>   437 create_terrain BASE_TERRAIN
>   438 create_terrain OUTSIDE_TERRAIN
>   439 create_terrain OUTSIDE_TERRAIN
>   440 create_terrain TRANSITION_TERRAIN
>   441 create_terrain TRANSITION_TERRAIN
>   442 create_terrain BASE_TERRAIN
>   443 create_terrain BASE_TERRAIN
>   444 create_terrain OUTSIDE_TERRAIN
>   445 create_terrain OUTSIDE_TERRAIN
>   446 create_terrain TRANSITION_TERRAIN
>   447 create_terrain TRANSITION_TERRAIN
>   448 create_terrain BASE_TERRAIN
>   449 create_terrain BASE_TERRAIN
>   450 create_terrain OUTSIDE_TERRAIN
>   451 create_terrain OUTSIDE_TERRAIN
>   452 create_terrain TRANSITION_TERRAIN
>   ... more ...
> 604-620 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 621-1609 <OBJECTS_GENERATION>: 32 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_EDGE_DISTANCE = 1, RELIC_TYPE_UNRESTRICTED, HUNTABLE_SMALL_CAA_A = 7001, HUNTABLE_SMALL_DISTANCE = 12, HUNTABLE_SMALL_RADIUS = 3, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HERDABLE_GROUPS = 0, HERDABLE_STARTING_CAA_A = 7001, HERDABLE_STARTING_DISTANCE = 2, HERDABLE_STARTING_COUNT_EIGHT, STONE_SECONDARY_CAA_A = 7003, STONE_SECONDARY_DISTANCE = 12.
>
> Actor areas that are taken: 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 7003 (PLACEHOLDER_GENERIC), 700 (LUREABLE_A), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_A), 1060 (FURBEARER_B), 1200 (PLACEHOLDER_GENERIC_TILE), 8000 (AESTHETIC_OBJECT_A), 8001 (GRASS_SINGLE_GREEN), 8002 (PLACEHOLDER_HYBRID_TILE).
>
> Lines 370 to 378:
> ```rms
>   create_terrain OUTSIDE_FOREST
>   {
>     base_terrain OUTSIDE_TERRAIN
>     land_percent 4
>     number_of_clumps 64
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>     set_flat_terrain_only
>   }
> ```
>
> Lines 380 to 387:
> ```rms
>   create_terrain TRANSITION_FOREST
>   {
>     base_terrain TRANSITION_TERRAIN
>     land_percent 6
>     number_of_clumps 14
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_terrain OUTSIDE_FOREST`:** `set_avoid_player_start_areas 10` keeps this wood about 10 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition. The number is my choice; change it as you like.
- **`create_terrain TRANSITION_FOREST`:** `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 370 to 378:
```rms
  create_terrain OUTSIDE_FOREST
  {
    base_terrain OUTSIDE_TERRAIN
    land_percent 4
    number_of_clumps 64
    set_scale_by_groups
    spacing_to_other_terrain_types 1
    set_flat_terrain_only
    set_avoid_player_start_areas 10
  }
```

Instead of lines 380 to 387:
```rms
  create_terrain TRANSITION_FOREST
  {
    base_terrain TRANSITION_TERRAIN
    land_percent 6
    number_of_clumps 14
    set_scale_by_groups
    spacing_to_other_terrain_types 1
    set_avoid_player_start_areas 12
  }
```

---

### 39

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `BUSH_FOREST` 23 tiles away from the middle of the towns.
>
> The script has 187,942 characters in 11,988 lines. What stands where:
> 1-43 before the first section: 0 blocks, 0 `if`
> 44-87 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 88-11119 <LAND_GENERATION>: 1574 blocks, 0 `if`
> 11120-11128 <ELEVATION_GENERATION>: 5 blocks, 0 `if`
> 11129-11283 <TERRAIN_GENERATION>: 138 blocks, 0 `if`
>   ... more ...
>   11191 create_terrain DIRT3
>   11192 create_terrain ICE
>   11193 create_terrain DIRT3
>   11193 create_terrain DIRT3
>   11194 create_terrain ICE
>   11195 create_terrain DIRT3
>   11195 create_terrain DIRT3
>   11196 create_terrain ICE
>   11197 create_terrain DIRT3
>   11197 create_terrain DIRT3
>   11198 create_terrain ICE
>   11199 create_terrain DIRT3
>   11199 create_terrain DIRT3
>   11200 create_terrain ICE
>   11201 create_terrain DIRT3
>   11201 create_terrain DIRT3
>   11202 create_terrain ICE
>   11203 create_terrain DIRT3
>   11203 create_terrain DIRT3
>   11204 create_terrain ICE
>   11205 create_terrain DIRT3
>   11205 create_terrain DIRT3
>   11208-11215 create_terrain BUSH_FOREST
>   11217-11222 create_terrain FOREST
>   11225 create_terrain GRASS
>   11228 create_terrain GRAVEL_DEFAULT
>   11229 create_terrain GRAVEL_DEFAULT
>   11230 create_terrain GRAVEL_DEFAULT
>   11231 create_terrain GRAVEL_DEFAULT
>   11232 create_terrain GRAVEL_DEFAULT
>   11233 create_terrain GRAVEL_DEFAULT
>   11234 create_terrain GRAVEL_DEFAULT
>   11235 create_terrain GRAVEL_DEFAULT
>   11236 create_terrain GRAVEL_DEFAULT
>   11237 create_terrain GRAVEL_DEFAULT
>   11238 create_terrain GRAVEL_DEFAULT
>   11239 create_terrain GRAVEL_DEFAULT
>   11240 create_terrain GRAVEL_DEFAULT
>   11242 create_terrain GRASS
>   11243 create_terrain GRASS
>   11244 create_terrain GRASS
>   11245 create_terrain GRASS
>   11246 create_terrain GRASS
>   11247 create_terrain GRASS
>   11248 create_terrain GRASS
>   ... more ...
> 11284-11294 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 11295-11988 <OBJECTS_GENERATION>: 39 blocks, 12 `if`
>
> Names that exist: FRONT_GOLD, FRONT_FORAGE, EQUALITY_C, EQUALITY_B, EQUALITY_A, GRASS_PATCH_GREEN = 301, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285.
>
> Actor areas that are taken: 6013 (PH_NEUTRAL_OFF), 6022 (PH_NEUTRAL_OFF), 6040 (PH_NEUTRAL_OFF), 5100 (PH_NEUTRAL_OFF), 5101 (PH_NEUTRAL_OFF), 5103 (PH_NEUTRAL_OFF), 5104 (PH_NEUTRAL_OFF), 20 (PH_NEUTRAL_OFF), 1113 (HERDABLE_A), 21 (HERDABLE_B), 30 (BOAR), 2 (PH_PLAYER_OFF), 11 (S_STRAGGLER), 1300 (HOUSE), 87 (GOLD), 88 (GOLD).
>
> Lines 11208 to 11215:
> ```rms
> create_terrain BUSH_FOREST {
>   base_terrain GRAVEL_DEFAULT
>   number_of_clumps 29
>   land_percent 13
>   set_avoid_player_start_areas 20
>   set_scale_by_groups
>
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas` was 20 and is now 23 tiles, a little more or less. Other terrains have their own number.

Instead of lines 11208 to 11215:
```rms
create_terrain BUSH_FOREST {
  base_terrain GRAVEL_DEFAULT
  number_of_clumps 29
  land_percent 13
  set_avoid_player_start_areas 23
  set_scale_by_groups

}
```

---

### 40

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `BASE_FOREST` from 12 to 14 percent.
>
> The script has 45,084 characters in 1,312 lines. What stands where:
> 1-81 before the first section: 0 blocks, 2 `if`
> 82-121 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 122-158 <LAND_GENERATION>: 17 blocks, 0 `if`
> 159-170 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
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

**Vitruvius:** `land_percent` was 12 and is now 14. It is a share of the whole map, divided among the clumps, and only ground of `BASE_TERRAIN` can become wood.

Instead of lines 214 to 222:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 14
    number_of_clumps 64
    set_scale_by_groups
    spacing_to_other_terrain_types 3
    terrain_mask 2
  }
```

---

### 41

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills should rise at most 5 steps, not 7.
>
> The script has 5,485 characters in 369 lines. What stands where:
> 5-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-131 <LAND_GENERATION>: 12 blocks, 0 `if`
> 132-141 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   134-140 create_elevation 7
> 142-209 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
> 210-369 <OBJECTS_GENERATION>: 13 blocks, 1 `if`
>
> Lines 134 to 140:
> ```rms
> create_elevation 7
> {
> base_terrain DIRT
> number_of_tiles 2500
> number_of_clumps 100
> set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 7 and is now 5.

Instead of lines 134 to 140:
```rms
create_elevation 5
{
base_terrain DIRT
number_of_tiles 2500
number_of_clumps 100
set_scale_by_groups
}
```

---

[Next page](tune_v1_03.md)
