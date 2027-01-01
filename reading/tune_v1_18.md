# For the next class: small wishes about a real map, number by number, page 18 of 30

### 368

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills should rise at most 3 steps, not 4. I want fewer but larger woods. Look at `OUTSIDE_FOREST`. Keep `BASE_FOREST` 21 tiles away from the middle of the towns.
>
> The script has 52,156 characters in 1,609 lines. What stands where:
> 1-192 before the first section: 0 blocks, 1 `if`
> 193-213 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 214-266 <LAND_GENERATION>: 2 blocks, 0 `if`
> 267-277 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   268-276 create_elevation 4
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
> Lines 268 to 276:
> ```rms
>   create_elevation 4
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>     spacing (8 * MAPSCALE_SIDE)
>
>     number_of_tiles 999999999
>     number_of_clumps 99999
>   }
> ```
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
> Lines 389 to 397:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 14
>     set_scale_by_groups
>     set_avoid_player_start_areas 18
>     spacing_to_other_terrain_types 1
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_elevation 4`:** the number behind `create_elevation` is the greatest height. It was 4 and is now 3.
- **`create_terrain OUTSIDE_FOREST`:** `number_of_clumps` was 64 and is now 32. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.
- **`create_terrain BASE_FOREST`:** `set_avoid_player_start_areas` was 18 and is now 21 tiles, a little more or less. Other terrains have their own number.

Instead of lines 268 to 276:
```rms
  create_elevation 3
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN
    spacing (8 * MAPSCALE_SIDE)

    number_of_tiles 999999999
    number_of_clumps 99999
  }
```

Instead of lines 370 to 378:
```rms
  create_terrain OUTSIDE_FOREST
  {
    base_terrain OUTSIDE_TERRAIN
    land_percent 4
    number_of_clumps 32
    set_scale_by_groups
    spacing_to_other_terrain_types 1
    set_flat_terrain_only
  }
```

Instead of lines 389 to 397:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 2
    number_of_clumps 14
    set_scale_by_groups
    set_avoid_player_start_areas 21
    spacing_to_other_terrain_types 1
  }
```

---

### 369

> **They ask:** Set the circle of the players to 36 percent.
>
> ```rms
> /* =================================================================================================== */
> <PLAYER_SETUP>
> grouped_by_team
> ai_info_map_type CUSTOM 0 1 0
> behavior_version 1
>
> #const TREE_STUMP 415
> effect_amount SET_ATTRIBUTE TREE_STUMP ATTR_DEAD_ID 413 /* snow pine tree */
>
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands
> {
>     terrain_type GRASS
>     number_of_tiles 100
>   base_size 22
>   circle_radius 40 0
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_avoid_player_start_areas
> }
>
> create_terrain LEAVES
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 4
> }
>
> create_terrain FOREST
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 9320
> }
>
> <OBJECTS_GENERATION>
>
> create_object TOWN_CENTER
> {
>   set_place_for_every_player
>   max_distance_to_players 0
> }
>
> create_object VILLAGER
> {
>   set_place_for_every_player
>   find_closest
> }
>
> if REGICIDE
> create_object KING
> {
>   set_place_for_every_player
>   find_closest
> }
> endif
> ```

**Vitruvius:** `circle_radius` was 40 and is now 36: percent of the map's width, from the middle to each player. So they stand closer together, and fighting begins sooner.

This goes out:

```rms
create_player_lands
{
    terrain_type GRASS
    number_of_tiles 100
  base_size 22
  circle_radius 40 0
}
```

and this comes in:

```rms
create_player_lands
{
    terrain_type GRASS
    number_of_tiles 100
  base_size 22
  circle_radius 36 0
}
```

All else stays as it was. I have read it, not played it.

---

### 370

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `PINE_FOREST` should stand in 6 pieces, not 12.
>
> The script has 18,907 characters in 932 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-49 <LAND_GENERATION>: 4 blocks, 0 `if`
> 50-124 <TERRAIN_GENERATION>: 10 blocks, 0 `if`
>   51-60 create_terrain PINE_FOREST
>   61-67 create_terrain FOREST
>   68-75 create_terrain LEAVES
>   76-83 create_terrain LEAVES
>   84-91 create_terrain GRASS3
>   92-97 create_terrain MED_WATER
>   98-103 create_terrain MED_WATER
>   104-109 create_terrain MED_WATER
>   110-115 create_terrain DEEP_WATER
>   116-121 create_terrain DEEP_WATER
>   121 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 125-913 <OBJECTS_GENERATION>: 24 blocks, 29 `if`
> 914-932 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 51 to 60:
> ```rms
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 3
>   land_percent 10
>      number_of_clumps 12
>      clumping_factor 25
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 12 and is now 6. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 51 to 60:
```rms
create_terrain PINE_FOREST
{
  base_terrain GRASS
  spacing_to_other_terrain_types 3
  land_percent 10
     number_of_clumps 6
     clumping_factor 25
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

---

### 371

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Sometimes `BASE_FOREST` grows right beside my Town Center. Stop that.
>
> The script has 173,624 characters in 5,906 lines. What stands where:
> 1-1888 before the first section: 0 blocks, 75 `if`
> 1889-2207 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2208-2262 <LAND_GENERATION>: 2 blocks, 1 `if`
> 2263-2271 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2272-2397 <TERRAIN_GENERATION>: 12 blocks, 1 `if`
>   2273-2289 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2291-2298 create_terrain BASE_FOREST
>   2300-2306 create_terrain BASE_FOREST_VARIATION_A
>   2308-2314 create_terrain BASE_FOREST_VARIATION_B
>   2316-2323 create_terrain BASE_BLEND_A
>   2325-2332 create_terrain BASE_BLEND_B
>   2334-2341 create_terrain BASE_BLEND_C
>   2343-2350 create_terrain SPAWN_BLEND_A
>   2352-2359 create_terrain SPAWN_BLEND_B
>   2361-2369 create_terrain SNOW_LIGHT
>   2371-2378 create_terrain SNOW_LIGHT
>   2380-2387 create_terrain BASE_TERRAIN
>   2389-2396 create_terrain BASE_TERRAIN
> 2398-2408 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2409-5906 <OBJECTS_GENERATION>: 125 blocks, 48 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, WALL_PLACEHOLDER = 278, CORNER_PIECE = 1093.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (BONFIRE), 501 (PH_GENERIC_ON), 101 (RELIC).
>
> Lines 2291 to 2298:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 18
>     number_of_clumps 36
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 10` keeps this wood about 10 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition. The number is my choice; change it as you like.

Instead of lines 2291 to 2298:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 18
    number_of_clumps 36
    set_scale_by_groups
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas 10
  }
```

---

### 372

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills should rise at most 7 steps, not 1.
>
> The script has 225,485 characters in 8,479 lines. What stands where:
> 1-1895 before the first section: 0 blocks, 75 `if`
> 1896-2214 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2215-2296 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2297-2305 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   2298-2304 create_elevation 1
> 2306-4640 <TERRAIN_GENERATION>: 228 blocks, 12 `if`
> 4641-4651 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 4652-8479 <OBJECTS_GENERATION>: 128 blocks, 60 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D, SYMBIOSIS_C.
>
> Actor areas that are taken: 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (PH_WATER_ON), 502 (PH_WATER_ON), 101 (RELIC).
>
> Lines 2298 to 2304:
> ```rms
>   create_elevation 1
>   {
>     enable_balanced_elevation
>     base_terrain EDGE_TERRAIN
>     number_of_tiles 100000
>     number_of_clumps 100000
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 1 and is now 7. Hills on little ground cannot rise so high, so a few stay lower.

Instead of lines 2298 to 2304:
```rms
  create_elevation 7
  {
    enable_balanced_elevation
    base_terrain EDGE_TERRAIN
    number_of_tiles 100000
    number_of_clumps 100000
  }
```

---

### 373

> **They ask:** Change the shore fishs from 40 to 80.
>
> > *[Map of 5,395 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 40 and is now 80. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object SHORE_FISH
{
number_of_objects 40
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 3
min_distance_group_placement 3
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
number_of_objects 80
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 3
min_distance_group_placement 3
}
```

All else stays as it was. I have read it, not played it.

---

### 374

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: 40 hills instead of 80.
>
> The script has 14,463 characters in 775 lines. What stands where:
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-78 <LAND_GENERATION>: 2 blocks, 0 `if`
> 79-168 <TERRAIN_GENERATION>: 6 blocks, 1 `if`
> 169-765 <OBJECTS_GENERATION>: 23 blocks, 16 `if`
> 766-775 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   768-775 create_elevation 7
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, SY_MFOPLATEAU.
>
> Lines 768 to 775:
> ```rms
> create_elevation 7
> {
>   base_terrain DIRT3
>   number_of_clumps 80
>   number_of_tiles 64000
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 80 and is now 40. `number_of_tiles` stays and is divided among them, so each hill is broader now.

Instead of lines 768 to 775:
```rms
create_elevation 7
{
  base_terrain DIRT3
  number_of_clumps 40
  number_of_tiles 64000
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 375

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change the dorados from 5 to 7. Change the snappers from 5 to 7.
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
>   965-984 create_object RELIC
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
>   ... more ...
>
> Names that exist: GRASS_PATCH = 709, WILD_CAMEL = 835, ZEBRA = 65, GOAT = 594, ORANGE_BUSH = 59, DESERT_TREE_B = 351, DESERT_TREE_A = 351, IBEX = 65, COW = 594, SNOW_TREE_A = 413, SNOW_LEAVES = 34, JUNK_SHIP = 15, OUTLAW = 158, PERCH = 53, M_LUMBERJACK = 123, F_LUMBERJACK = 218.
>
> Lines 1178 to 1183:
> ```rms
> create_object DORADO
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 6
> }
> ```
>
> Lines 1192 to 1197:
> ```rms
> create_object SNAPPER
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 6
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object DORADO`:** `number_of_objects` was 5 and is now 7. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.
- **`create_object SNAPPER`:** `number_of_objects` was 5 and is now 7. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 1178 to 1183:
```rms
create_object DORADO
{
  number_of_objects 7
  set_scaling_to_map_size
  temp_min_distance_group_placement 6
}
```

Instead of lines 1192 to 1197:
```rms
create_object SNAPPER
{
  number_of_objects 7
  set_scaling_to_map_size
  temp_min_distance_group_placement 6
}
```

---

### 376

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 2 deer here, not 4. Every player should have 4 berry bushes here, not 6.
>
> The script has 14,222 characters in 745 lines. What stands where:
> 4-12 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 13-43 <LAND_GENERATION>: 2 blocks, 0 `if`
> 44-101 <TERRAIN_GENERATION>: 6 blocks, 0 `if`
> 102-726 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>   103-109 create_object TOWN_CENTER for every player
>   111-116 create_object VILLAGER for every player
>   118-124 create_object SCOUT for every player
>   125-129 dice: RELICCOOL, RELICFEW, RELICBAD
>   131-161 create_object RELIC
>   162-166 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE
>   168-211 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE: HAWK, MACAW
>   213-217 dice: CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   219-233 create_object DORADO
>   234-248 create_object TUNA
>   249-263 create_object SNAPPER
>   264-297 dice: 2 chances
>   299-305 create_object SHORE_FISH
>   309-318 create_object SHEEP for every player
>   320-329 create_object SHEEP for every player
>   331-340 create_object SHEEP for every player
>   342-351 create_object DEER for every player
>   353-362 create_object BOAR for every player
>   364-373 create_object BOAR for every player
>   376-387 create_object GOLD for every player
>   390-401 create_object GOLD for every player
>   404-416 create_object GOLD for every player
>   419-430 create_object STONE for every player
>   433-445 create_object STONE for every player
>   448-458 create_object FORAGE for every player
>   459-470 if TINY_MAP: GOLD
>   472-483 if SMALL_MAP: GOLD
>   485-497 if MEDIUM_MAP: GOLD
>   499-511 if LARGE_MAP: GOLD
>   513-525 if HUGE_MAP: GOLD
>   527-539 if GIGANTIC_MAP: GOLD
>   541-553 if TINY_MAP: STONE
>   555-567 if SMALL_MAP: STONE
>   569-581 if MEDIUM_MAP: STONE
>   583-595 if LARGE_MAP: STONE
>   597-609 if HUGE_MAP: STONE
>   611-623 if GIGANTIC_MAP: STONE
>   625-637 if LARGE_MAP: FORAGE
>   639-651 if HUGE_MAP: FORAGE
>   653-665 if GIGANTIC_MAP: FORAGE
>   667-675 create_object OAKTREE for every player
>   677-685 create_object PINETREE for every player
>   687-693 create_object OAKTREE
>   695-701 create_object PINETREE
>   703-711 create_object WOLF for every player
>   ... more ...
> 727-745 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, SY_HIDEOUT.
>
> Lines 342 to 351:
> ```rms
> create_object DEER
> {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 26
> }
> ```
>
> Lines 448 to 458:
> ```rms
> create_object FORAGE
> {
>   number_of_objects          6
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    13
>   min_distance_group_placement  6
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object DEER`:** `number_of_objects` was 4 and is now 2. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object FORAGE`:** `number_of_objects` was 6 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 342 to 351:
```rms
create_object DEER
{
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 26
}
```

Instead of lines 448 to 458:
```rms
create_object FORAGE
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    13
  min_distance_group_placement  6
}
```

---

### 377

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want fewer but larger woods. Look at `BASE_FOREST`.
>
> The script has 195,715 characters in 6,993 lines. What stands where:
> 1-1987 before the first section: 0 blocks, 81 `if`
> 1988-2276 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2277-2486 <LAND_GENERATION>: 6 blocks, 0 `if`
> 2487-2546 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2547-3119 <TERRAIN_GENERATION>: 62 blocks, 2 `if`
>   2548-2564 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2566-2572 create_terrain MARKET_PLACEHOLDER
>   2574-2580 create_terrain BASE_TERRAIN
>   2582-2587 create_terrain MARKET_TERRAIN
>   2589-2597 create_terrain BASE_FOREST
>   2599 if COLLAPSE
>     2600-2605 create_terrain MIDDLE_FOREST
>     2607-2612 create_terrain MIDDLE_FOREST
>     2614-2619 create_terrain MIDDLE_FOREST
>     2621-2626 create_terrain MIDDLE_FOREST
>     2628-2633 create_terrain MIDDLE_FOREST
>     2635-2640 create_terrain MIDDLE_FOREST
>     2642-2647 create_terrain MIDDLE_FOREST
>     2649-2654 create_terrain MIDDLE_FOREST
>     2656-2661 create_terrain MIDDLE_FOREST
>     2663-2668 create_terrain MIDDLE_FOREST
>     2670-2675 create_terrain MIDDLE_FOREST
>     2677-2682 create_terrain MIDDLE_FOREST
>     2684-2689 create_terrain MIDDLE_FOREST
>     2691-2696 create_terrain MIDDLE_FOREST
>     2698-2703 create_terrain MIDDLE_FOREST
>     2705-2710 create_terrain MIDDLE_FOREST
>   2711 endif of COLLAPSE
>   2713 if KING_OT_HILL
>     2714-2735 create_terrain KOTH_TERRAIN
>     2737-2750 create_terrain ROCK_TERRAIN
>     2752-2765 create_terrain MIDDLE_FOREST
>     2767-2773 create_terrain KOTH_TERRAIN
>   2774 endif of KING_OT_HILL
>   2776-2789 create_terrain MIDDLE_FOREST_VARIATION_A
>   2791-2804 create_terrain MIDDLE_FOREST_VARIATION_B
>   2806 if COLLAPSE
>     2807-2813 create_terrain MARKET_BLEND_A
>     2815-2821 create_terrain MARKET_BLEND_B
>     2823-2829 create_terrain MARKET_BLEND_A
>     2831-2837 create_terrain MARKET_BLEND_B
>     2839-2845 create_terrain MARKET_BLEND_A
>     2847-2853 create_terrain MARKET_BLEND_B
>     2855-2861 create_terrain MARKET_BLEND_A
>     2863-2869 create_terrain MARKET_BLEND_B
>     2871-2877 create_terrain MARKET_BLEND_A
>     2879-2885 create_terrain MARKET_BLEND_B
>     2887-2893 create_terrain MARKET_BLEND_A
>     2895-2901 create_terrain MARKET_BLEND_B
>     2903-2909 create_terrain MARKET_BLEND_A
>   ... more ...
> 3120-3130 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 3131-6993 <OBJECTS_GENERATION>: 122 blocks, 55 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D, SYMBIOSIS_C.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 2589 to 2597:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 32
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 4
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 32 and is now 10. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 2589 to 2597:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 8
    number_of_clumps 10
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 4
  }
```

---

### 378

> **They ask:** I gave my player lands 20 percent. Does each player get 20?

**Vitruvius:** No, they share it. With `create_player_lands`, the percentage is divided equally among all players: with eight, each has 2.5 percent. If everyone shall have the same land whatever the number of players, use `number_of_tiles`, for that is counted for each.

---

### 379

> **They ask:** The deer should lie 15 to 20 tiles from the town.
>
> > *[Map of 7,912 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 18 to 23 tiles and is now 15 to 20. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 23
}
```

and this comes in:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 15
max_distance_to_players 20
}
```

All else stays as it was. I have read it, not played it.

---

### 380

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The berry bushes should lie 16 to 20 tiles from the town.
>
> The script has 17,455 characters in 866 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-73 <LAND_GENERATION>: 4 blocks, 0 `if`
> 74-204 <TERRAIN_GENERATION>: 9 blocks, 1 `if`
> 205-866 <OBJECTS_GENERATION>: 27 blocks, 22 `if`
>   211-217 create_object TOWN_CENTER for every player
>   219-224 create_object VILLAGER for every player
>   226-232 create_object SCOUT for every player
>   234-239 create_object RELIC
>   243-266 if REGICIDE: VILLAGER, KING, CASTLE
>   270-280 create_object FORAGE for every player
>   284-294 create_object GOLD for every player
>   298-307 create_object GOLD for every player
>   311-320 create_object GOLD for every player
>   324-333 create_object STONE for every player
>   337-346 create_object STONE for every player
>   350-390 if TROPICAL_MAP / else: TURKEY, SHEEP
>   392-402 create_object DEER for every player
>   404-408 if TROPICAL_MAP / else: JAVELINA, BOAR
>   409 {
>   410 number_of_objects 1
>   411 set_loose_grouping
>   412 set_gaia_object_only
>   413 set_place_for_every_player
>   414 min_distance_to_players 16
>   415 max_distance_to_players 22
>   416 }
>   418-422 if TROPICAL_MAP / else: JAVELINA, BOAR
>   423 {
>   424 number_of_objects 1
>   425 set_gaia_object_only
>   426 set_place_for_every_player
>   427 min_distance_to_players 16
>   428 max_distance_to_players 22
>   429 }
>   431-451 if TROPICAL_MAP / else: JAGUAR, WOLF
>   453-463 create_object FORAGE
>   467-479 if LARGE_MAP: FORAGE
>   481-493 if HUGE_MAP: FORAGE
>   495-507 if GIGANTIC_MAP: FORAGE
>   511-522 if TINY_MAP: GOLD
>   524-535 if SMALL_MAP: GOLD
>   537-549 if MEDIUM_MAP: GOLD
>   551-563 if LARGE_MAP: GOLD
>   565-577 if HUGE_MAP: GOLD
>   579-591 if GIGANTIC_MAP: GOLD
>   595-607 if TINY_MAP: STONE
>   609-621 if SMALL_MAP: STONE
>   623-635 if MEDIUM_MAP: STONE
>   637-649 if LARGE_MAP: STONE
>   ... more ...
>
> Names that exist: TROPICAL_MAP.
>
> Lines 270 to 280:
> ```rms
> create_object FORAGE
> {
>   number_of_objects          9
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    14
>   min_distance_group_placement  6
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 10 to 14 tiles and is now 16 to 20. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 270 to 280:
```rms
create_object FORAGE
{
  number_of_objects          9
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    16
  max_distance_to_players    20
  min_distance_group_placement  6
}
```

---

### 381

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change the shore fishs from 25 to 12.
>
> The script has 25,844 characters in 1,260 lines. What stands where:
> 38-50 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 51-99 <LAND_GENERATION>: 1 blocks, 0 `if`
> 100-348 <TERRAIN_GENERATION>: 6 blocks, 5 `if`
> 349-1172 <OBJECTS_GENERATION>: 26 blocks, 13 `if`
>   ... more ...
>   696 if DEATH_MATCH
>   697 else
>     698-705 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE
>     707-729 create_object SHEEP for every player
>     731-753 create_object SHEEP for every player
>     754-766 if DEATH_MATCH / else
>     768 create_object DEER
>     769 {
>     770-791 if JELENROCKS / JELENULTRA / JELENNOTSOBIG / JELENCOOL / JELENNORMAL / ...
>   793 endif of DEATH_MATCH
>   795 set_loose_grouping
>   796 set_gaia_object_only
>   797 set_place_for_every_player
>   798 min_distance_to_players 10
>   799 max_distance_to_players 22
>   800 }
>   801-811 if DEATH_MATCH / else
>   813-828 create_object BOAR for every player
>   829-841 if DEATH_MATCH / else
>   845-878 create_object FORAGE for every player
>   879-890 if DEATH_MATCH / else
>   894-918 create_object GOLD for every player
>   922-946 create_object GOLD for every player
>   948-972 create_object GOLD for every player
>   973-984 if DEATH_MATCH / else
>   988-1012 create_object STONE for every player
>   1016-1039 create_object STONE for every player
>   1040-1072 if DESERT_MAP / ALPINE_MAP / FROZEN_MAP / else: PALMTREE, PINETREE, SNOWPINETREE, OAKTREE
>   1074 if DESERT_MAP
>     1075-1081 create_object DORADO
>     1082-1088 create_object SNAPPER
>   1089 elseif FROZEN_MAP
>     1090-1096 create_object SALMON
>     1097-1103 create_object SNAPPER
>   1104 elseif ALPINE_MAP
>     1105-1111 create_object SALMON
>     1112-1118 create_object SNAPPER
>   1119 else
>     1120-1126 create_object DORADO
>     1127-1133 create_object TUNA
>     1134-1140 create_object SNAPPER
>   1141 endif of DESERT_MAP
>   1143-1149 create_object SHORE_FISH
>   1151-1159 create_object MARLIN1
>   1161-1169 create_object MARLIN2
> 1173-1192 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1193-1202 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 1203-1260 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD.
>
> Lines 1143 to 1149:
> ```rms
> create_object SHORE_FISH
> {
>   number_of_objects                   25
>   set_scaling_to_map_size
>   min_distance_group_placement         3
>   set_gaia_object_only
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 25 and is now 12. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 1143 to 1149:
```rms
create_object SHORE_FISH
{
  number_of_objects                   12
  set_scaling_to_map_size
  min_distance_group_placement         3
  set_gaia_object_only
}
```

---

### 382

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the berry bushes nearer to the towns.
>
> The script has 14,222 characters in 745 lines. What stands where:
> 4-12 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 13-43 <LAND_GENERATION>: 2 blocks, 0 `if`
> 44-101 <TERRAIN_GENERATION>: 6 blocks, 0 `if`
> 102-726 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>   ... more ...
>   111-116 create_object VILLAGER for every player
>   118-124 create_object SCOUT for every player
>   125-129 dice: RELICCOOL, RELICFEW, RELICBAD
>   131-161 create_object RELIC
>   162-166 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE
>   168-211 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE: HAWK, MACAW
>   213-217 dice: CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   219-233 create_object DORADO
>   234-248 create_object TUNA
>   249-263 create_object SNAPPER
>   264-297 dice: 2 chances
>   299-305 create_object SHORE_FISH
>   309-318 create_object SHEEP for every player
>   320-329 create_object SHEEP for every player
>   331-340 create_object SHEEP for every player
>   342-351 create_object DEER for every player
>   353-362 create_object BOAR for every player
>   364-373 create_object BOAR for every player
>   376-387 create_object GOLD for every player
>   390-401 create_object GOLD for every player
>   404-416 create_object GOLD for every player
>   419-430 create_object STONE for every player
>   433-445 create_object STONE for every player
>   448-458 create_object FORAGE for every player
>   459-470 if TINY_MAP: GOLD
>   472-483 if SMALL_MAP: GOLD
>   485-497 if MEDIUM_MAP: GOLD
>   499-511 if LARGE_MAP: GOLD
>   513-525 if HUGE_MAP: GOLD
>   527-539 if GIGANTIC_MAP: GOLD
>   541-553 if TINY_MAP: STONE
>   555-567 if SMALL_MAP: STONE
>   569-581 if MEDIUM_MAP: STONE
>   583-595 if LARGE_MAP: STONE
>   597-609 if HUGE_MAP: STONE
>   611-623 if GIGANTIC_MAP: STONE
>   625-637 if LARGE_MAP: FORAGE
>   639-651 if HUGE_MAP: FORAGE
>   653-665 if GIGANTIC_MAP: FORAGE
>   667-675 create_object OAKTREE for every player
>   677-685 create_object PINETREE for every player
>   687-693 create_object OAKTREE
>   695-701 create_object PINETREE
>   703-711 create_object WOLF for every player
>   713-723 create_object WOLF
> 727-745 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, SY_HIDEOUT.
>
> Lines 448 to 458:
> ```rms
> create_object FORAGE
> {
>   number_of_objects          6
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    13
>   min_distance_group_placement  6
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 10 to 13 tiles and is now 7 to 10. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 448 to 458:
```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    7
  max_distance_to_players    10
  min_distance_group_placement  6
}
```

---

### 383

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `BASE_FOREST` from 3 to 5 percent.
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

**Vitruvius:** `land_percent` was 3 and is now 5. It is a share of the whole map, divided among the clumps, and only ground of `BASE_TERRAIN` can become wood.

Instead of lines 2515 to 2523:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 5
    number_of_clumps 18
    clumping_factor 60
    set_scale_by_groups
    spacing_to_other_terrain_types 4
  }
```

---

### 384

> **They ask:** The boars should lie 22 to 28 tiles from the town. Bring the gold farther from the towns.
>
> > *[Map of 10,635 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object BOAR`:** the ring was 16 to 22 tiles and is now 22 to 28. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object GOLD`:** the ring was 12 to 16 tiles and is now 15 to 19. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

**1.** This goes out:

```rms
create_object BOAR
{
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 22
}
```

and this comes in:

```rms
create_object BOAR
{
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 22
  max_distance_to_players 28
}
```

**2.** This goes out:

```rms
create_object GOLD
{
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    12
  max_distance_to_players    16
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    15
  max_distance_to_players    19
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

All else stays as it was. I have read it, not played it.

---

### 385

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The water has too many shore fishs. Change the snappers from 100 to 200.
>
> The script has 4,711 characters in 240 lines. What stands where:
> 1-20 before the first section: 0 blocks, 0 `if`
> 21-25 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 26-51 <LAND_GENERATION>: 2 blocks, 0 `if`
> 52-70 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
> 71-230 <OBJECTS_GENERATION>: 16 blocks, 1 `if`
>   75-80 create_object TOWN_CENTER for every player
>   82-87 create_object VILLAGER for every player
>   89-94 create_object TRANSPORT_SHIP for every player
>   96-102 create_object SCOUT for every player
>   104-111 create_object SHEEP for every player
>   113-120 create_object OAKTREE for every player
>   122-130 if REGICIDE: KING
>   134-142 create_object GOLD
>   144-152 create_object STONE
>   154-162 create_object FORAGE
>   164-172 create_object SHEEP
>   174-179 create_object SHORE_FISH
>   183-188 create_object SNAPPER
>   190-200 create_object GOLD
>   202-212 create_object STONE
>   216-222 create_object RELIC
>   224-228 create_object HAWK
> 231-240 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: LAND = 6, STRIP = 14, ISLAND = 14.
>
> Lines 174 to 179:
> ```rms
> create_object SHORE_FISH
> {
>   number_of_objects 50
>   set_scaling_to_player_number
>   temp_min_distance_group_placement 5
> }
> ```
>
> Lines 183 to 188:
> ```rms
> create_object SNAPPER
> {
>   number_of_objects 100
>   max_distance_to_other_zones 2
>   temp_min_distance_group_placement 6
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object SHORE_FISH`:** `number_of_objects` was 50 and is now 25. That is for one player: `set_scaling_to_player_number` multiplies it. The number is my choice; change it as you like.
- **`create_object SNAPPER`:** `number_of_objects` was 100 and is now 200.

Instead of lines 174 to 179:
```rms
create_object SHORE_FISH
{
  number_of_objects 25
  set_scaling_to_player_number
  temp_min_distance_group_placement 5
}
```

Instead of lines 183 to 188:
```rms
create_object SNAPPER
{
  number_of_objects 200
  max_distance_to_other_zones 2
  temp_min_distance_group_placement 6
}
```

---

### 386

> **They ask:** The deer should lie 22 to 28 tiles from the town.
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 18 to 24 tiles and is now 22 to 28. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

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
min_distance_to_players 22
max_distance_to_players 28
}
```

All else stays as it was. I have read it, not played it.

---

### 387

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `PALM_DESERT` from 9 to 5 percent.
>
> The script has 18,004 characters in 874 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-16 <LAND_GENERATION>: 1 blocks, 0 `if`
> 17-27 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
>   18-26 create_terrain PALM_DESERT
> 28-43 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 44-874 <OBJECTS_GENERATION>: 32 blocks, 28 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 18 to 26:
> ```rms
> create_terrain PALM_DESERT
> {
>      base_terrain DIRT
>      spacing_to_other_terrain_types 3
>      land_percent 9
>      number_of_clumps 191
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 9 and is now 5. It is a share of the whole map, divided among the clumps, and only ground of `DIRT` can become wood.

Instead of lines 18 to 26:
```rms
create_terrain PALM_DESERT
{
     base_terrain DIRT
     spacing_to_other_terrain_types 3
     land_percent 5
     number_of_clumps 191
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

---

### 388

> **They ask:** More hills, but the same ground for all of them together.
>
> > *[Map of 6,025 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_clumps` was 15 and is now 30. `number_of_tiles` stays and is divided among them, so each hill is smaller now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share. The number is my choice; change it as you like.

This goes out:

```rms
create_elevation 5 {
  base_terrain GRASS
  number_of_tiles 500
  number_of_clumps 15
  set_scale_by_size
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 5 {
  base_terrain GRASS
  number_of_tiles 500
  number_of_clumps 30
  set_scale_by_size
  set_scale_by_groups
}
```

All else stays as it was. I have read it, not played it.

---

### 389

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: More relics, please.
>
> The script has 17,638 characters in 807 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-54 <LAND_GENERATION>: 1 blocks, 0 `if`
> 55-94 <TERRAIN_GENERATION>: 1 blocks, 1 `if`
> 95-786 <OBJECTS_GENERATION>: 27 blocks, 28 `if`
>   95 #define TCMODE
>   96-102 create_object TOWN_CENTER for every player
>   102 #define INGENTING #define NORMALVILLS
>   103-108 create_object VILLAGER for every player
>   109-128 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   129 #define NIC
>   130-134 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   135 #define HOVINKO
>   136-141 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   143 #const STORMY_DOG 862
>   144-168 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   170-176 create_object DORADO
>   177-183 create_object TUNA
>   184-190 create_object SNAPPER
>   191-208 dice: 2 chances
>   210-216 create_object SHORE_FISH
>   217-222 create_object RELIC
>   223-226 dice: AMERICANSTYLE, EUROPEANSTYLE
>   228-236 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   238-240 if SPLITNOMAD / STANDARD_RESOURCES
>   242-257 if DEATH_MATCH / else
>   259-261 if SPLITNOMAD / STANDARD_RESOURCES
>   263-286 if DEATH_MATCH / else
>   288-290 if SPLITNOMAD / STANDARD_RESOURCES
>   292-306 if DEATH_MATCH / else
>   308-310 if SPLITNOMAD / STANDARD_RESOURCES
>   312-326 if DEATH_MATCH / else
>   328-330 if SPLITNOMAD / STANDARD_RESOURCES
>   332-344 if DEATH_MATCH / else
>   346-348 if SPLITNOMAD / STANDARD_RESOURCES
>   350-355 create_object SCOUT for every player
>   357-366 create_object SHEEP for every player
>   368-377 create_object SHEEP for every player
>   379-388 create_object SHEEP for every player
>   390-399 create_object DEER for every player
>   400-409 create_object BOAR for every player
>   411-420 create_object BOAR for every player
>   422-433 create_object GOLD for every player
>   435-446 create_object GOLD for every player
>   449-461 create_object GOLD for every player
>   463-474 create_object STONE for every player
>   476-488 create_object STONE for every player
>   491-501 create_object FORAGE for every player
>   502-513 if TINY_MAP: GOLD
>   515-526 if SMALL_MAP: GOLD
>   ... more ...
> 787-807 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 217 to 222:
> ```rms
> create_object RELIC
> {
>    number_of_objects            5
>    min_distance_to_players     25
>    temp_min_distance_group_placement 20
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 5 and is now 9. The number is my choice; change it as you like.

Instead of lines 217 to 222:
```rms
create_object RELIC
{
   number_of_objects            9
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

---

### 390

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: On full servers there is too little gold for everyone.
>
> The script has 21,348 characters in 1,026 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-105 <LAND_GENERATION>: 3 blocks, 0 `if`
> 106-499 <TERRAIN_GENERATION>: 31 blocks, 2 `if`
> 500-1026 <OBJECTS_GENERATION>: 30 blocks, 13 `if`
>   500 #define TCMODE
>   501-507 create_object TOWN_CENTER for every player
>   507 #define INGENTING #define NORMALVILLS
>   508-513 create_object VILLAGER for every player
>   514-533 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   534 #define NIC
>   535-539 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   540 #define HOVINKO
>   544-551 create_object TOWN_CENTER for every player
>   553-559 create_object SCOUT for every player
>   561-572 create_object SHEEP for every player
>   574-584 create_object SHEEP for every player
>   586-597 create_object FORAGE for every player
>   599-615 create_object GOLD for every player
>   617-627 create_object STONE for every player
>   629-637 create_object SHEEP
>   639-650 create_object FORAGE
>   652-663 create_object DEER
>   665-673 create_object BOAR
>   675-683 create_object SHEEP
>   684 if TINY_MAP
>     685-695 create_object GOLD
>     697-707 create_object STONE
>   708 else
>     709-722 create_object GOLD for every player
>     724-737 create_object STONE for every player
>     739-750 create_object GOLD for every player
>     752-763 create_object STONE for every player
>   764 endif of TINY_MAP
>   766-771 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   773 #const STORMY_DOG 862
>   774-798 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   800-806 create_object DORADO
>   807-813 create_object TUNA
>   814-820 create_object SNAPPER
>   821-838 dice: 2 chances
>   840-846 create_object SHORE_FISH
>   847-852 create_object RELIC
>   853-856 dice: AMERICANSTYLE, EUROPEANSTYLE
>   858-866 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   868-870 if SPLITNOMAD / STANDARD_RESOURCES
>   872-887 if DEATH_MATCH / else
>   889-891 if SPLITNOMAD / STANDARD_RESOURCES
>   893-916 if DEATH_MATCH / else
>   918-920 if SPLITNOMAD / STANDARD_RESOURCES
>   ... more ...
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Lines 685 to 695:
> ```rms
> create_object GOLD
> {
>   number_of_groups      4
>   number_of_objects        5
>   group_placement_radius    1
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement         9
>   terrain_to_place_on    GRASS3
> temp_min_distance_group_placement      25
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_scaling_to_player_number` multiplies `number_of_groups`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much. The number is my choice; change it as you like.

Instead of lines 685 to 695:
```rms
create_object GOLD
{
  number_of_groups      4
  number_of_objects        5
  group_placement_radius    1
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement         9
  terrain_to_place_on    GRASS3
temp_min_distance_group_placement      25
set_scaling_to_player_number
}
```

---

### 391

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Sometimes `FOREST_PATCH` grows right beside my Town Center. Stop that.
>
> The script has 23,858 characters in 1,000 lines. What stands where:
> 1-112 before the first section: 0 blocks, 4 `if`
> 113-124 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 125-496 <LAND_GENERATION>: 21 blocks, 1 `if`
> 497-567 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
>   499-505 create_terrain FOREST_PATCH
>   507 create_terrain LAND_BASE_TILE
>   508 create_terrain LAND_BASE_TILE
>   509 create_terrain LAND_BASE_TILE
>   511-517 create_terrain LEAVES
>   518-525 create_terrain LEAVES
>   527-533 create_terrain UNDERBRUSH
>   534-541 create_terrain UNDERBRUSH
>   543-549 create_terrain PRIMARY_LAND_PATCH
>   551-557 create_terrain SECONDARY_LAND_PATCH
>   559-565 create_terrain TERTIARY_LAND_PATCH
> 568-579 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 580-1000 <OBJECTS_GENERATION>: 29 blocks, 2 `if`
>
> Names that exist: USE_RANDOM_PLACEMENT, Team2_first, Team1_first, Left-Right, Up-Down, UpLeft-LowRight, LowLeft-UpRight, 4v3or4v4, 3v2or3v3, 2v2, 1v1, USE_DIRECT_PLACEMENT, TERTIARY_LAND_PATCH = 3, SECONDARY_LAND_PATCH = 9, PRIMARY_LAND_PATCH = 6, LAND_BASE_TILE = 9.
>
> Actor areas that are taken: 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Lines 499 to 505:
> ```rms
> create_terrain FOREST_PATCH {
>   base_terrain GRASS_OTHER
>   spacing_to_other_terrain_types 5
>   land_percent 1
>   number_of_clumps 3
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition. The number is my choice; change it as you like.

Instead of lines 499 to 505:
```rms
create_terrain FOREST_PATCH {
  base_terrain GRASS_OTHER
  spacing_to_other_terrain_types 5
  land_percent 1
  number_of_clumps 3
  set_scale_by_groups
  set_avoid_player_start_areas 12
}
```

---

[Next page](tune_v1_19.md)
