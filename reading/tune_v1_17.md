# For the next class: small wishes about a real map, number by number, page 17 of 30

### 348

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players start too near to the middle. Keep `JUNGLE` 15 tiles away from the middle of the towns. The berry bushes should lie 12 to 16 tiles from the town.
>
> The script has 15,455 characters in 660 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-13 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 14-42 <LAND_GENERATION>: 2 blocks, 0 `if`
>   16 base_terrain GRASS
>   18-30 create_player_lands
>   32-40 create_land
> 43-120 <TERRAIN_GENERATION>: 17 blocks, 0 `if`
>   45-55 create_terrain DLC_QUICKSAND
>   57-62 create_terrain DLC_ROCK
>   64 create_terrain DLC_DRYGRASS
>   65 create_terrain DLC_DRYGRASS
>   66 create_terrain DLC_DRYGRASS
>   67 create_terrain DLC_DRYGRASS
>   68 create_terrain DLC_DRYGRASS
>   69 create_terrain DLC_DRYGRASS
>   70 create_terrain DLC_DRYGRASS
>   71 create_terrain DLC_DRYGRASS
>   73-78 create_terrain DLC_DRYGRASS
>   80-86 create_terrain JUNGLE
>   89-94 create_terrain DIRT2
>   95-100 create_terrain LEAVES
>   101-106 create_terrain UNDERBRUSH
>   107-112 create_terrain DIRT_MUD
>   113-118 create_terrain DLC_JUNGLEGRASS
> 121-218 <CONNECTION_GENERATION>: 5 blocks, 0 `if`
> 219-660 <OBJECTS_GENERATION>: 29 blocks, 1 `if`
>   221 #const REED_TREE 1350
>   222 #const BLANKOBJECT 647
>   224-230 create_object REED_TREE
>   232-239 create_object BLANKOBJECT
>   240-247 create_object BLANKOBJECT
>   249-252 create_object TOWN_CENTER for every player
>   254-260 create_object VILLAGER for every player
>   262-268 create_object SCOUT for every player
>   270-292 if REGICIDE: KING, VILLAGER, CASTLE
>   295-307 create_object FORAGE for every player
>   310-324 create_object GOLD for every player
>   327-339 create_object STONE for every player
>   342-362 create_object GOLD for every player
>   365-379 create_object STONE for every player
>   382-390 create_object TURKEY for every player
>   392-403 create_object JAVELINA for every player
>   406-419 create_object TURKEY for every player
>   422-430 create_object PALMTREE for every player
>   431-439 create_object PALMTREE for every player
>   444-469 create_object RELIC
>   472-503 create_object GOLD
>   506-541 create_object STONE
>   544-558 create_object FORAGE
>   560-569 create_object DEER
>   572-585 create_object DLC_TIGER
>   587-593 create_object SHORE_FISH
>   595-609 create_object DORADO for every player
>   611-620 create_object DORADO
>   622-632 create_object PALMTREE
>   633-643 create_object DLC_RAINTREE
>   644-654 create_object DLC_MANGROVE_TREE
>   657-660 create_object MACAW
>
> Names that exist: BLANKOBJECT = 647, REED_TREE = 1350, DIRT_MUD = 76, UNDERBRUSH = 71.
>
> Actor areas that are taken: 999 (BLANKOBJECT), 998 (BLANKOBJECT).
>
> Lines 18 to 30:
> ```rms
> create_player_lands {
>   number_of_tiles 1200
>   terrain_type UNDERBRUSH
>   base_size 14
>   circle_radius 30 0
>   left_border 8
>   right_border 8
>   top_border 8
>   bottom_border 8
>   other_zone_avoidance_distance 5
>   border_fuzziness 0
>   clumping_factor 20
> }
> ```
>
> Lines 80 to 86:
> ```rms
> create_terrain JUNGLE {
>   base_terrain GRASS
>   land_percent 7
>   number_of_clumps 14
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
> }
> ```
>
> Lines 295 to 307:
> ```rms
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 13
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 3
>   max_distance_to_other_zones 5
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_player_lands`:** `circle_radius` was 30 and is now 33: percent of the map's width, from the middle to each player. So they stand nearer to the edge, and the middle grows. The number is my choice; change it as you like.
- **`create_terrain JUNGLE`:** `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.
- **`create_object FORAGE`:** the ring was 9 to 13 tiles and is now 12 to 16. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 18 to 30:
```rms
create_player_lands {
  number_of_tiles 1200
  terrain_type UNDERBRUSH
  base_size 14
  circle_radius 33 0
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  other_zone_avoidance_distance 5
  border_fuzziness 0
  clumping_factor 20
}
```

Instead of lines 80 to 86:
```rms
create_terrain JUNGLE {
  base_terrain GRASS
  land_percent 7
  number_of_clumps 14
  set_scale_by_groups
  spacing_to_other_terrain_types 2
  set_avoid_player_start_areas 15
}
```

Instead of lines 295 to 307:
```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 3
  max_distance_to_other_zones 5
}
```

---

### 349

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too much land of their own.
>
> The script has 16,969 characters in 841 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-62 <LAND_GENERATION>: 5 blocks, 0 `if`
>   8 base_terrain GRASS
>   10-18 create_land
>   20-28 create_land
>   30-38 create_land
>   40-48 create_land
>   50-61 create_player_lands
> 63-89 <TERRAIN_GENERATION>: 2 blocks, 1 `if`
> 90-841 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 50 to 61:
> ```rms
> create_player_lands
> {
>   terrain_type GRASS2
>   land_percent 55
> base_size 14
>   border_fuzziness 15
>   clumping_factor 20
> top_border 10
> bottom_border 10
> left_border 10
> right_border 10
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 55 and is now 38. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

Instead of lines 50 to 61:
```rms
create_player_lands
{
  terrain_type GRASS2
  land_percent 38
base_size 14
  border_fuzziness 15
  clumping_factor 20
top_border 10
bottom_border 10
left_border 10
right_border 10
}
```

---

### 350

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want fewer but larger woods. Look at `PINE_FOREST`.
>
> The script has 17,861 characters in 888 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-36 <LAND_GENERATION>: 1 blocks, 0 `if`
> 37-73 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
>   39-46 create_terrain GRASS3
>   47-52 dice: 2 chances
>   54 {
>   55 land_percent 4
>   56 number_of_clumps 30
>   57 clumping_factor 100
>   58 spacing_to_other_terrain_types 4
>   59 set_avoid_player_start_areas
>   60 set_scale_by_groups
>   61 }
>   63-72 create_terrain PINE_FOREST
> 74-104 <ELEVATION_GENERATION>: 4 blocks, 0 `if`
> 105-888 <OBJECTS_GENERATION>: 24 blocks, 30 `if`
>
> Names that exist: FOREST__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 63 to 72:
> ```rms
>   create_terrain PINE_FOREST
>   {
>   base_terrain GRASS3
>     land_percent 9
>     number_of_clumps 25
>     clumping_factor 100
>     spacing_to_other_terrain_types 2
>     set_avoid_player_start_areas
>     set_scale_by_groups
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 25 and is now 12. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 63 to 72:
```rms
  create_terrain PINE_FOREST
  {
  base_terrain GRASS3
    land_percent 9
    number_of_clumps 12
    clumping_factor 100
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas
    set_scale_by_groups
  }
```

---

### 351

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little land of their own.
>
> The script has 13,212 characters in 640 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-37 <LAND_GENERATION>: 2 blocks, 0 `if`
>   8 base_terrain GRASS
>   10-21 create_player_lands
>   23-35 create_land
> 38-50 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 51-640 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 10 to 21:
> ```rms
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 30
>   right_border 4
>   left_border 4
>   top_border 4
>   bottom_border 4
>   base_size 15
>   border_fuzziness 15
>   clumping_factor 15
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 30 and is now 40. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

Instead of lines 10 to 21:
```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 40
  right_border 4
  left_border 4
  top_border 4
  bottom_border 4
  base_size 15
  border_fuzziness 15
  clumping_factor 15
}
```

---

### 352

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `BASE_FOREST` should stand in 4 pieces, not 12.
>
> The script has 197,372 characters in 6,951 lines. What stands where:
> 1-1920 before the first section: 0 blocks, 75 `if`
> 1921-2241 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2242-2295 <LAND_GENERATION>: 3 blocks, 0 `if`
> 2296-2326 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2327-2361 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2362-3084 <TERRAIN_GENERATION>: 79 blocks, 1 `if`
>   ... more ...
>   2696-2702 create_terrain WATER_A
>   2704-2711 create_terrain PLACEHOLDER_TERRAIN
>   2713-2720 create_terrain BEACH_TERRAIN
>   2722-2728 create_terrain WATER_A
>   2730-2737 create_terrain PLACEHOLDER_TERRAIN
>   2739-2746 create_terrain BEACH_TERRAIN
>   2748-2754 create_terrain WATER_A
>   2756-2763 create_terrain BEACH_DARK
>   2765-2772 create_terrain BEACH_DARK
>   2774-2780 create_terrain WATER_B
>   2782-2788 create_terrain WATER_C
>   2790-2797 create_terrain WATER_A
>   2799-2806 create_terrain WATER_A
>   2808-2814 create_terrain PLACEHOLDER_TERRAIN
>   2816-2823 create_terrain WATER_A
>   2825-2832 create_terrain WATER_A
>   2834-2839 create_terrain WATER_C
>   2841-2848 create_terrain WATER_A
>   2850-2857 create_terrain WATER_B
>   2859-2866 create_terrain TERRAIN_SHALLOWS
>   2868-2875 create_terrain TERRAIN_SHALLOWS
>   2877-2884 create_terrain TERRAIN_SHALLOWS
>   2886-2893 create_terrain BASE_FOREST
>   2895-2901 create_terrain BASE_TERRAIN
>   2903-2911 create_terrain BASE_BLEND_A
>   2913-2920 create_terrain BASE_BLEND_B
>   2922-2929 create_terrain BASE_BLEND_C
>   2931-2937 create_terrain BEACH_FOREST
>   2939 if COLLAPSE
>     2940-2947 create_terrain BASE_TERRAIN
>     2949-2956 create_terrain BASE_TERRAIN
>     2958-2965 create_terrain BASE_TERRAIN
>     2967-2974 create_terrain BASE_TERRAIN
>     2976-2983 create_terrain BASE_TERRAIN
>     2985-2992 create_terrain BASE_TERRAIN
>     2994-3001 create_terrain BASE_TERRAIN
>     3003-3010 create_terrain BASE_TERRAIN
>     3012-3019 create_terrain BASE_TERRAIN
>     3021-3028 create_terrain BASE_TERRAIN
>     3030-3037 create_terrain BASE_TERRAIN
>     3039-3046 create_terrain BASE_TERRAIN
>     3048-3055 create_terrain BASE_TERRAIN
>     3057-3064 create_terrain BASE_TERRAIN
>     3066-3073 create_terrain BASE_TERRAIN
>     3075-3082 create_terrain BASE_TERRAIN
>   ... more ...
> 3085-6951 <OBJECTS_GENERATION>: 126 blocks, 69 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D, SYMBIOSIS_C.
>
> Actor areas that are taken: 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 502 (TREE_PALM), 503 (BOULDER_A), 504 (PH_WATER_ON), 505 (PH_COMPOSITE_ON), 101 (RELIC).
>
> Lines 2886 to 2893:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 6
>     number_of_clumps 12
>     set_scale_by_groups
>     set_avoid_player_start_areas
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 12 and is now 4. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 2886 to 2893:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 6
    number_of_clumps 4
    set_scale_by_groups
    set_avoid_player_start_areas
  }
```

---

### 353

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 40 percent of the map, not 30.
>
> The script has 17,630 characters in 854 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-18 <LAND_GENERATION>: 1 blocks, 0 `if`
>   8 base_terrain WATER
>   10-17 create_player_lands
> 19-55 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 56-814 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
> 815-854 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 10 to 17:
> ```rms
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 30
>   base_size 15
>   border_fuzziness 15
>   clumping_factor 15
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 30 and is now 40. That is for all players together: with eight, each has an eighth of it.

Instead of lines 10 to 17:
```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 40
  base_size 15
  border_fuzziness 15
  clumping_factor 15
}
```

---

### 354

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `BASE_FOREST_EDGE` should stand in 36 pieces, not 18.
>
> The script has 116,953 characters in 3,133 lines. What stands where:
> 1-266 before the first section: 0 blocks, 3 `if`
> 267-289 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 290-548 <LAND_GENERATION>: 135 blocks, 1 `if`
> 549-558 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 559-562 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 563-1951 <TERRAIN_GENERATION>: 154 blocks, 1 `if`
>   ... more ...
>   1072-1108 if COLLAPSE: COASTAL_TERRAIN
>   1110-1117 create_terrain PLACEHOLDER_TERRAIN_A
>   1119-1126 create_terrain MIDDLE_TERRAIN
>   1128-1135 create_terrain MIDDLE_TERRAIN
>   1137-1144 create_terrain PLACEHOLDER_TERRAIN_A
>   1146-1153 create_terrain COASTAL_TERRAIN
>   1155-1162 create_terrain MIDDLE_TERRAIN
>   1164-1171 create_terrain PLACEHOLDER_TERRAIN_A
>   1173-1180 create_terrain COASTAL_TERRAIN
>   1182-1189 create_terrain MIDDLE_TERRAIN
>   1191-1227 create_terrain CENTRE_TERRAIN
>   1229 create_terrain PLACEHOLDER_TERRAIN_A
>   1230 create_terrain PLACEHOLDER_TERRAIN_A
>   1231 create_terrain PLACEHOLDER_TERRAIN_A
>   1232 create_terrain PLACEHOLDER_TERRAIN_A
>   1234-1241 create_terrain MIDDLE_TERRAIN
>   1243 create_terrain CENTRE_TERRAIN
>   1244 create_terrain CENTRE_TERRAIN
>   1245 create_terrain CENTRE_TERRAIN
>   1246 create_terrain CENTRE_TERRAIN
>   1248-1254 create_terrain MIDDLE_TERRAIN
>   1256-1262 create_terrain CENTRE_BLEND
>   1264-1272 create_terrain BASE_FOREST_EDGE
>   1274-1281 create_terrain BASE_FOREST
>   1283-1289 create_terrain BASE_FOREST_VARIATION_A
>   1291-1297 create_terrain BASE_FOREST_VARIATION_B
>   1299-1305 create_terrain BASE_FOREST
>   1307-1315 create_terrain BASE_BLEND_A
>   1317-1326 create_terrain BASE_BLEND_B
>   1328-1336 create_terrain BASE_BLEND_C
>   1338-1346 create_terrain BASE_BLEND_D
>   1348-1355 create_terrain SHALLOWS
>   1357-1368 create_terrain WATER_MEDIUM
>   1370 create_terrain WATER_SHALLOW
>   1371 create_terrain WATER_SHALLOW
>   1372 create_terrain WATER_SHALLOW
>   1373 create_terrain WATER_SHALLOW
>   1375-1382 create_terrain WATER_SHALLOW
>   1384-1393 create_terrain MIDDLE_FOREST
>   1395-1402 create_terrain MIDDLE_FOREST_VARIATION
>   1404-1411 create_terrain WATER_SHALLOW
>   1413-1421 create_terrain WATER_MEDIUM
>   1423-1431 create_terrain PLACEHOLDER_TERRAIN_A
>   1433-1441 create_terrain WATER_SHALLOW
>   1443-1450 create_terrain WATER_MEDIUM
>   ... more ...
> 1952-3133 <OBJECTS_GENERATION>: 41 blocks, 3 `if`
>
> Names that exist: BLOOD_POOL = 1611, AESTHETICS, EXTRA_STUFF, RELIC_CAA_B = 2500, RELIC_CAA_A = 2010, RELIC_EDGE_DISTANCE = 6, RELIC_ZONE_DISTANCE = 8, RELIC_TYPE_UNRESTRICTED, STRAGGLER_CAA_A = 2502, SALTWATER_COUNT = 0, PREDATOR_GROUPS = 0, GOLD_PRIMARY, GOLD_PRIMARY_DISTANCE = 8, GOLD_PRIMARY_SIZE = 3, FORAGE_BUSH_PRIMARY, FORAGE_BUSH_PRIMARY_DISTANCE = 8.
>
> Actor areas that are taken: 1035 (HERDABLE_B), 1036 (HERDABLE_A), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1046 (HUNTABLE_B), 1050 (LUREABLE_B), 1060 (FURBEARER_B), 1300 (M_STRAGGLER), 8000 (PLACEHOLDER_GENERIC_TILE), 8001 (SHIPWRECK_TRANSPORT), 8002 (PLACEHOLDER_HYBRID_TILE), 8003 (BARRELS), 8004 (TARGET_A), 8005 (CENTRE_AESTHETIC_A), 8006 (COASTAL_AESTHETIC), 8007 (STRAGGLER_COASTAL).
>
> Lines 1264 to 1272:
> ```rms
>   create_terrain BASE_FOREST_EDGE
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 12
>     number_of_clumps 18
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 4
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 18 and is now 36. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 1264 to 1272:
```rms
  create_terrain BASE_FOREST_EDGE
  {
    base_terrain BASE_TERRAIN
    land_percent 12
    number_of_clumps 36
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 4
  }
```

---

### 355

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `OUTSIDE_FOREST` 10 tiles away from the middle of the towns. The woods are too thick. Look at `BASE_FOREST`.
>
> The script has 195,043 characters in 6,753 lines. What stands where:
> 1-1922 before the first section: 0 blocks, 75 `if`
> 1923-2238 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2239-2280 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2281-2311 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2312-2346 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2347-2787 <TERRAIN_GENERATION>: 47 blocks, 1 `if`
>   ... more ...
>   2402-2410 create_terrain PLACEHOLDER_TERRAIN
>   2412-2419 create_terrain BASE_TERRAIN
>   2421-2428 create_terrain FIRST_TRANSITION
>   2430-2437 create_terrain PLACEHOLDER_TERRAIN
>   2439-2446 create_terrain BASE_TERRAIN
>   2448-2454 create_terrain FIRST_TRANSITION
>   2456-2463 create_terrain SECOND_TRANSITION
>   2465-2472 create_terrain PLACEHOLDER_TERRAIN
>   2474-2481 create_terrain FIRST_TRANSITION
>   2483-2489 create_terrain SECOND_TRANSITION
>   2491-2498 create_terrain PLACEHOLDER_TERRAIN
>   2500-2507 create_terrain FIRST_TRANSITION
>   2509-2515 create_terrain SECOND_TRANSITION
>   2517-2524 create_terrain OUTSIDE_TERRAIN
>   2526-2533 create_terrain PLACEHOLDER_TERRAIN
>   2535-2542 create_terrain SECOND_TRANSITION
>   2544-2550 create_terrain OUTSIDE_TERRAIN
>   2552-2559 create_terrain PLACEHOLDER_TERRAIN
>   2561-2568 create_terrain SECOND_TRANSITION
>   2570-2576 create_terrain OUTSIDE_TERRAIN
>   2578-2585 create_terrain BASE_TERRAIN
>   2587-2594 create_terrain OUTSIDE_TERRAIN
>   2596-2603 create_terrain OUTSIDE_FOREST
>   2605-2613 create_terrain BASE_FOREST
>   2615-2622 create_terrain BASE_BLEND_A
>   2624-2631 create_terrain BASE_BLEND_B
>   2633-2640 create_terrain BASE_BLEND_A
>   2642 if COLLAPSE
>     2643-2650 create_terrain BASE_TERRAIN
>     2652-2659 create_terrain BASE_TERRAIN
>     2661-2668 create_terrain BASE_TERRAIN
>     2670-2677 create_terrain BASE_TERRAIN
>     2679-2686 create_terrain BASE_TERRAIN
>     2688-2695 create_terrain BASE_TERRAIN
>     2697-2704 create_terrain BASE_TERRAIN
>     2706-2713 create_terrain BASE_TERRAIN
>     2715-2722 create_terrain BASE_TERRAIN
>     2724-2731 create_terrain BASE_TERRAIN
>     2733-2740 create_terrain BASE_TERRAIN
>     2742-2749 create_terrain BASE_TERRAIN
>     2751-2758 create_terrain BASE_TERRAIN
>     2760-2767 create_terrain BASE_TERRAIN
>     2769-2776 create_terrain BASE_TERRAIN
>     2778-2785 create_terrain BASE_TERRAIN
>   2786 endif of COLLAPSE
> 2788-6753 <OBJECTS_GENERATION>: 126 blocks, 64 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, LIMIT_GENERATION, TOWN_HERDABLE.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 2596 to 2603:
> ```rms
>   create_terrain OUTSIDE_FOREST
>   {
>     base_terrain OUTSIDE_TERRAIN
>     land_percent 12
>     number_of_clumps 64
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
> ```
>
> Lines 2605 to 2613:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 48
>     set_scale_by_groups
>     set_avoid_player_start_areas 18
>     spacing_to_other_terrain_types 3
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_terrain OUTSIDE_FOREST`:** `set_avoid_player_start_areas 10` keeps this wood about 10 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.
- **`create_terrain BASE_FOREST`:** `land_percent` was 8 and is now 6. It is a share of the whole map, divided among the clumps, and only ground of `BASE_TERRAIN` can become wood. The number is my choice; change it as you like.

Instead of lines 2596 to 2603:
```rms
  create_terrain OUTSIDE_FOREST
  {
    base_terrain OUTSIDE_TERRAIN
    land_percent 12
    number_of_clumps 64
    set_scale_by_groups
    spacing_to_other_terrain_types 1
    set_avoid_player_start_areas 10
  }
```

Instead of lines 2605 to 2613:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 6
    number_of_clumps 48
    set_scale_by_groups
    set_avoid_player_start_areas 18
    spacing_to_other_terrain_types 3
  }
```

---

### 356

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too much land of their own.
>
> The script has 15,034 characters in 739 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-25 <LAND_GENERATION>: 2 blocks, 0 `if`
>   8 base_terrain GRASS3
>   9-17 create_land
>   18-24 create_player_lands
> 26-41 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 42-80 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 81-739 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 18 to 24:
> ```rms
> create_player_lands
> {
>   terrain_type GRASS3
>   land_percent 15
>   base_size 9
>   base_elevation 3
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 15 and is now 10. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

Instead of lines 18 to 24:
```rms
create_player_lands
{
  terrain_type GRASS3
  land_percent 10
  base_size 9
  base_elevation 3
}
```

---

### 357

> **They ask:** Give the lands of the players 32 percent of the map, not 25.
>
> > *[Map of 6,595 characters, whole in the lesson itself.]*

**Vitruvius:** `land_percent` was 25 and is now 32. That is for all players together: with eight, each has an eighth of it.

This goes out:

```rms
create_player_lands
{
  terrain_type          GRASS
  land_percent          25
  base_size            9
  other_zone_avoidance_distance  7
  border_fuzziness        15
  clumping_factor          15
  set_zone_by_team
}
```

and this comes in:

```rms
create_player_lands
{
  terrain_type          GRASS
  land_percent          32
  base_size            9
  other_zone_avoidance_distance  7
  border_fuzziness        15
  clumping_factor          15
  set_zone_by_team
}
```

All else stays as it was. I have read it, not played it.

---

### 358

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 6 sheep here, not 3. A few more berry bushes for every player.
>
> The script has 14,075 characters in 741 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-18 <LAND_GENERATION>: 1 blocks, 0 `if`
> 19-156 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
> 157-172 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 173-741 <OBJECTS_GENERATION>: 27 blocks, 16 `if`
>   ... more ...
>   221 #const STORMY_DOG 862
>   222-246 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   248-254 create_object DORADO
>   255-261 create_object TUNA
>   262-268 create_object SNAPPER
>   269-286 dice: 2 chances
>   288-294 create_object SHORE_FISH
>   295-300 create_object RELIC
>   301-304 dice: AMERICANSTYLE, EUROPEANSTYLE
>   306-314 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   316-318 if SPLITNOMAD / STANDARD_RESOURCES
>   320-335 if DEATH_MATCH / else
>   337-339 if SPLITNOMAD / STANDARD_RESOURCES
>   341-364 if DEATH_MATCH / else
>   366-368 if SPLITNOMAD / STANDARD_RESOURCES
>   370-384 if DEATH_MATCH / else
>   386-388 if SPLITNOMAD / STANDARD_RESOURCES
>   390-404 if DEATH_MATCH / else
>   406-408 if SPLITNOMAD / STANDARD_RESOURCES
>   410-422 if DEATH_MATCH / else
>   424-426 if SPLITNOMAD / STANDARD_RESOURCES
>   428-433 create_object SCOUT for every player
>   435-446 create_object GOLD for every player
>   449-460 create_object GOLD for every player
>   463-475 create_object GOLD for every player
>   478-489 create_object STONE for every player
>   492-504 create_object STONE for every player
>   505-517 if LARGE_MAP: FORAGE
>   519-531 if HUGE_MAP: FORAGE
>   533-545 if GIGANTIC_MAP: FORAGE
>   549-555 create_object SHORE_FISH
>   557-566 create_object SHEEP for every player
>   568-579 create_object FORAGE for every player
>   581-602 create_object BOAR
>   604-625 create_object FORAGE
>   627-642 create_object FORAGE
>   644-663 create_object SHEEP
>   665-674 create_object TURKEY
>   676-693 create_object DEER
>   695-702 create_object DEER
>   705 #define PINE__
>   707-713 create_object PINETREE
>   715-721 create_object PINETREE
>   724-732 create_object PINE_FOREST_TREE for every player
>   733-741 create_object PINE_FOREST_TREE for every player
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 557 to 566:
> ```rms
> create_object SHEEP
> {
>    number_of_objects 3
>    number_of_groups 1
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players 9
>    max_distance_to_players 11
> }
> ```
>
> Lines 568 to 579:
> ```rms
> create_object FORAGE
> {
>   number_of_objects 2
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 3
>   max_distance_to_players 5
>   min_distance_group_placement 6
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object SHEEP`:** `number_of_objects` was 3 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object FORAGE`:** `number_of_objects` was 2 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 557 to 566:
```rms
create_object SHEEP
{
   number_of_objects 6
   number_of_groups 1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players 9
   max_distance_to_players 11
}
```

Instead of lines 568 to 579:
```rms
create_object FORAGE
{
  number_of_objects 3
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 3
  max_distance_to_players 5
  min_distance_group_placement 6
}
```

---

### 359

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The berry bushes should lie 13 to 15 tiles from the town. Bring the deer nearer to the towns.
>
> The script has 15,279 characters in 731 lines. What stands where:
> 1-3 before the first section: 0 blocks, 0 `if`
> 4-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-18 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 19-31 <LAND_GENERATION>: 1 blocks, 0 `if`
> 32-124 <TERRAIN_GENERATION>: 10 blocks, 0 `if`
> 125-664 <OBJECTS_GENERATION>: 25 blocks, 16 `if`
>   133-139 create_object TOWN_CENTER for every player
>   141-146 create_object VILLAGER for every player
>   148-154 create_object SCOUT for every player
>   155-177 if REGICIDE: VILLAGER, KING, CASTLE
>   179-183 dice: RELICCOOL, RELICFEW, RELICBAD
>   185-215 create_object RELIC
>   221-232 create_object FORAGE for every player
>   236-247 create_object GOLD for every player
>   251-262 create_object GOLD for every player
>   266-277 create_object GOLD for every player
>   281-292 create_object STONE for every player
>   296-307 create_object STONE for every player
>   311-320 create_object TURKEY for every player
>   322-331 create_object TURKEY for every player
>   333-343 create_object DEER for every player
>   345-353 create_object JAVELINA for every player
>   355-362 create_object JAVELINA for every player
>   364-371 create_object JAGUAR for every player
>   372-384 if LARGE_MAP: FORAGE
>   386-398 if HUGE_MAP: FORAGE
>   400-412 if GIGANTIC_MAP: FORAGE
>   414-425 if TINY_MAP: GOLD
>   427-438 if SMALL_MAP: GOLD
>   440-452 if MEDIUM_MAP: GOLD
>   454-466 if LARGE_MAP: GOLD
>   468-480 if HUGE_MAP: GOLD
>   482-494 if GIGANTIC_MAP: GOLD
>   496-508 if TINY_MAP: STONE
>   510-522 if SMALL_MAP: STONE
>   524-536 if MEDIUM_MAP: STONE
>   538-550 if LARGE_MAP: STONE
>   552-564 if HUGE_MAP: STONE
>   566-578 if GIGANTIC_MAP: STONE
>   580-588 create_object PALMTREE for every player
>   589-597 create_object PALMTREE for every player
>   599-603 create_object MACAW
>   605-621 create_object JAGUAR
>   623-632 create_object JAVELINA for every player
>   634-640 create_object PALMTREE
>   642-646 create_object PLANTS
>   648-654 create_object JUNGLETREE
>   656-661 create_object SHORE_FISH
> 665-674 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 675-684 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 685-731 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
>
> Names that exist: RELICBAD, RELICFEW, RELICCOOL, TURK_YUCATAN.
>
> Lines 221 to 232:
> ```rms
> create_object FORAGE
> {
>   number_of_groups           2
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
> Lines 333 to 343:
> ```rms
> create_object DEER
> {
>   number_of_objects          8
>   group_variance             1
>   group_placement_radius     3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    14
>   max_distance_to_players    30
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object FORAGE`:** the ring was 10 to 12 tiles and is now 13 to 15. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object DEER`:** the ring was 14 to 30 tiles and is now 10 to 26. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 221 to 232:
```rms
create_object FORAGE
{
  number_of_groups           2
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    13
  max_distance_to_players    15
  min_distance_group_placement  6
}
```

Instead of lines 333 to 343:
```rms
create_object DEER
{
  number_of_objects          8
  group_variance             1
  group_placement_radius     3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    26
}
```

---

### 360

> **They ask:** More trees: shall I raise `number_of_clumps` or `land_percent`?

**Vitruvius:** `land_percent`. It says how much of the map becomes wood. `number_of_clumps` only says into how many pieces that wood is divided: with twice the clumps you have smaller woods, not more trees.

---

### 361

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The water has too few salmons.
>
> The script has 5,216 characters in 326 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-80 <LAND_GENERATION>: 1 blocks, 1 `if`
> 81-111 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 112-326 <OBJECTS_GENERATION>: 18 blocks, 1 `if`
>   114-120 create_object TOWN_CENTER for every player
>   122-127 create_object VILLAGER for every player
>   129-135 create_object SCOUT for every player
>   137-145 create_object PINETREE for every player
>   147-155 create_object PINETREE for every player
>   157-181 if REGICIDE: VILLAGER, KING, CASTLE
>   183-191 create_object SHEEP for every player
>   193-202 create_object SHEEP for every player
>   204-213 create_object DEER for every player
>   215-222 create_object BOAR for every player
>   224-231 create_object BOAR for every player
>   233-239 create_object RELIC
>   241-248 create_object SHORE_FISH
>   250-258 create_object SALMON
>   260-272 create_object FORAGE for every player
>   274-286 create_object GOLD for every player
>   288-300 create_object STONE for every player
>   302-313 create_object GOLD
>   315-326 create_object STONE
>
> Names that exist: LEFTRIGHT, TOPBOTTOM.
>
> Lines 250 to 258:
> ```rms
> create_object SALMON
> {
> number_of_objects 20
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 5
> min_distance_group_placement 3
> terrain_to_place_on MED_WATER
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 20 and is now 40. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

Instead of lines 250 to 258:
```rms
create_object SALMON
{
number_of_objects 40
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 5
min_distance_group_placement 3
terrain_to_place_on MED_WATER
}
```

---

### 362

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change the shore fishs from 25 to 50.
>
> The script has 16,157 characters in 854 lines. What stands where:
> 38-44 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 45-79 <LAND_GENERATION>: 2 blocks, 0 `if`
> 80-111 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 112-854 <OBJECTS_GENERATION>: 19 blocks, 12 `if`
>   ... more ...
>   282-286 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   288-321 if VEZICKA / NOTHING / MALAVEZICKA: WATCH_TOWER, OUTPOST
>   323-326 dice: MOREVILLS, NORMALVILLS
>   328 if MOREVILLS
>     329-352 create_object VILLAGER for every player
>     354-378 create_object VILLAGER for every player
>   379 elseif NORMALVILLS
>     380-403 create_object VILLAGER for every player
>   404 endif of MOREVILLS
>   406-408 dice: HOUSE_GG
>   410-415 dice: BARRACKS_GG, ARCHERY_GG, STABLE_GG, NONE_GG
>   417-433 if HOUSE_GG: HOUSE
>   435-457 if BARRACKS_GG / ARCHERY_GG / STABLE_GG / NONE_GG: BARRACKS, ARCHERY_RANGE, STABLE
>   459 if DEATH_MATCH
>   460 else
>     461-468 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE
>     470-492 create_object SHEEP for every player
>     494-516 create_object SHEEP for every player
>     517-529 if DEATH_MATCH / else
>     531 create_object DEER
>     532 {
>     533-554 if JELENROCKS / JELENULTRA / JELENNOTSOBIG / JELENCOOL / JELENNORMAL / ...
>   556 endif of DEATH_MATCH
>   558 set_loose_grouping
>   559 set_gaia_object_only
>   560 set_place_for_every_player
>   561 min_distance_to_players 10
>   562 max_distance_to_players 22
>   563 }
>   564-574 if DEATH_MATCH / else
>   576-591 create_object BOAR for every player
>   592-604 if DEATH_MATCH / else
>   608-641 create_object FORAGE for every player
>   642-653 if DEATH_MATCH / else
>   657-681 create_object GOLD for every player
>   685-709 create_object GOLD for every player
>   711-735 create_object GOLD for every player
>   736-747 if DEATH_MATCH / else
>   751-775 create_object STONE for every player
>   779-802 create_object STONE for every player
>   806-814 create_object PALMTREE for every player
>   815-823 create_object PALMTREE for every player
>   825-832 create_object SHORE_FISH
>   834-842 create_object WOLF for every player
>   844-854 create_object WOLF
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD.
>
> Lines 825 to 832:
> ```rms
> create_object SHORE_FISH
> {
>   number_of_objects                   25
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement  4
>   terrain_to_place_on WATER
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 25 and is now 50. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 825 to 832:
```rms
create_object SHORE_FISH
{
  number_of_objects                   50
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement  4
  terrain_to_place_on WATER
}
```

---

### 363

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Each pile of this gold should hold 200 more.
>
> The script has 47,876 characters in 1,752 lines. What stands where:
> 1-86 before the first section: 0 blocks, 2 `if`
> 87-104 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 105-210 <LAND_GENERATION>: 6 blocks, 0 `if`
> 211-230 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 231-234 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 235-867 <TERRAIN_GENERATION>: 69 blocks, 2 `if`
> 868-884 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 885-1752 <OBJECTS_GENERATION>: 26 blocks, 4 `if`
>   886 if TERRAIN_DEBUGGING
>   887 else
>     888 #define PRELIMINARIES
>     889-940 if PRELIMINARIES: PLACEHOLDER_GENERIC
>     942 #include_drs includes/town_centres.inc
>     943 #include_drs includes/villagers.inc
>     944 #include_drs includes/scouts.inc
>     945 #include_drs includes/walls.inc
>     947 #include_drs includes/defend_wonder.inc
>     948 #include_drs includes/regicide.inc
>     949 #include_drs includes/capture_relic.inc
>     951-1011 create_object LUREABLE_A for every player
>     1013-1033 create_object GOLD for every player
>     1035 if INFINITE_RESOURCES
>     1036 else
>       1037-1108 create_object GOLD
>       1110-1118 create_object PLACEHOLDER_GENERIC
>       1120-1191 create_object STONE
>       1193-1201 create_object PLACEHOLDER_GENERIC
>       1203-1273 create_object HERDABLE_B
>       1275-1349 create_object HUNTABLE_B
>       1351-1419 create_object FURBEARER_B
>     1420 endif of INFINITE_RESOURCES
>     1422-1428 if DEATH_MATCH / else
>     1430 #include_drs includes/neritic.inc
>     1431 #include_drs includes/oysters.inc
>     1433 #const FRESHWATER_COUNT 0
>     1435 #include_drs includes/aquatic_freshwater.inc
>     1437 #const SALTWATER_COUNT 0
>     1439 #include_drs includes/aquatic_saltwater.inc
>     1441-1446 if DEATH_MATCH / else
>     1448 #define RELIC_TYPE_UNRESTRICTED
>     1449 #const RELIC_DISTANCE 0
>     1451 #include_drs includes/relics.inc
>     1452 #include_drs includes/remote_resources.inc
>     1454 #define EXTRA_STUFF
>     1455 if EXTRA_STUFF
>       1456-1466 if EMPIRE_WARS_MODE / ESCALATION_MODE
>       1468 #define AESTHETICS
>       1469 if AESTHETICS
>         1470 #include_drs includes/birds.inc
>         1472-1486 create_object ROCK_A
>         1488-1499 create_object GRASS_SINGLE_GREEN
>         1501-1512 create_object GRASS_SINGLE_GREEN
>         1514-1525 create_object GRASS_SINGLE_GREEN
>   ... more ...
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_DISTANCE = 0, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, PREDATOR_GROUPS = 0, RESOURCE_RESTRICTION = 2, RESOURCE_SPACING_FAR = 18, RESOURCE_SPACING_DEFAULT = 10, PRELIMINARIES, CONFINED_INCREASE = 1, WATER_DEFAULT, INNER_FOREST_BLEND = 76, INNER_FOREST = 92.
>
> Actor areas that are taken: 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1045 (HUNTABLE_B), 1060 (FURBEARER_B), 8000 (ROCK_A), 8001 (GRASS_SINGLE_GREEN), 8002 (GRASS_SINGLE_GREEN), 8003 (GRASS_SINGLE_GREEN), 8004 (GRASS_SINGLE_GREEN), 8005 (GRASS_SINGLE_GREEN), 8006 (GRASS_SINGLE_GREEN), 8007 (SEA_ROCKS_A), 8008 (TREE_REEDS).
>
> Lines 1013 to 1033:
> ```rms
>     create_object GOLD
>     {
>       set_place_for_every_player
>       set_gaia_object_only
>       number_of_objects 2
>       set_tight_grouping
>       min_distance_to_players 12
>       set_circular_placement
>       find_closest
>       terrain_to_place_on INNER_TERRAIN
>       ignore_terrain_restrictions
>
>       min_distance_group_placement 1
>       max_distance_to_other_zones 4
>       avoid_forest_zone 2
>       avoid_cliff_zone 2
>       min_distance_to_map_edge 4
>
>       actor_area 200
>       actor_area_radius 4
>     }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `resource_delta 200` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

Instead of lines 1013 to 1033:
```rms
    create_object GOLD
    {
      set_place_for_every_player
      set_gaia_object_only
      number_of_objects 2
      set_tight_grouping
      min_distance_to_players 12
      set_circular_placement
      find_closest
      terrain_to_place_on INNER_TERRAIN
      ignore_terrain_restrictions

      min_distance_group_placement 1
      max_distance_to_other_zones 4
      avoid_forest_zone 2
      avoid_cliff_zone 2
      min_distance_to_map_edge 4

      actor_area 200
      actor_area_radius 4
      resource_delta 200
    }
```

---

### 364

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A little more stone for every player.
>
> The script has 16,543 characters in 669 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-48 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 49-94 <LAND_GENERATION>: 4 blocks, 0 `if`
> 95-227 <TERRAIN_GENERATION>: 32 blocks, 0 `if`
> 228-669 <OBJECTS_GENERATION>: 33 blocks, 2 `if`
>   231-239 create_object BLANKOBJECT for every player
>   240-249 create_object BIRCH_TREE for every player
>   251-259 create_object BLANKOBJECT for every player
>   260-269 create_object BIRCH_TREE for every player
>   271-279 create_object BLANKOBJECT
>   280-289 create_object BIRCH_TREE
>   291-299 create_object BLANKOBJECT
>   300-309 create_object BIRCH_TREE
>   311-316 create_object RELIC
>   318-325 create_object BIRCH_TREE
>   329-332 create_object PAGAN_SHRINE for every player
>   334-341 create_object TOWN_CENTER for every player
>   343-356 create_object DLC_ORANGEBUSH for every player
>   358-372 create_object STONE for every player
>   374-389 create_object GOLD for every player
>   391-396 create_object VILLAGER for every player
>   397-399 if REGICIDE / else: KING, DLC_AOE1PRIEST
>   400 {
>   401 set_place_for_every_player
>   402 min_distance_to_players 3
>   403 find_closest
>   404 avoid_actor_area 777
>   405 actor_area 778
>   406 }
>   408-415 create_object SHEEP for every player
>   417-425 create_object BLANKOBJECT for every player
>   427-438 create_object BOAR for every player
>   440-453 create_object SHEEP for every player
>   455-468 create_object DEER for every player
>   470-480 create_object RELIC for every player
>   483-495 create_object DLC_ORANGEBUSH
>   497-510 create_object STONE
>   512-526 create_object GOLD
>   528-543 create_object FORAGE
>   545-558 create_object DEER
>   560-569 create_object WOLF for every player
>   575-588 create_object FORAGE
>   590-603 create_object GOLD
>   605-618 create_object STONE
>   620-650 if TINY_MAP / else: SHEEP, DEER, BOAR
>   653-663 create_object DLC_BEAR
>   666-669 create_object FALCON
>
> Names that exist: PAGAN_SHRINE = 1712, PRIEST_WITH_RELIC = 1400, FALCON = 1056, BLANKOBJECT = 647, DIRT_MUD = 76, UNDERBRUSH = 71, OAK_BUSH_FOREST = 20.
>
> Actor areas that are taken: 6013 (BLANKOBJECT), 6003 (BLANKOBJECT), 6011 (BLANKOBJECT), 6002 (BLANKOBJECT), 901 (TOWN_CENTER), 902 (DLC_ORANGEBUSH), 903 (STONE), 904 (GOLD), 777 (VILLAGER), 778 (DLC_AOE1PRIEST), 6010 (BLANKOBJECT), 801 (DLC_ORANGEBUSH), 802 (STONE), 803 (GOLD), 804 (FORAGE).
>
> Lines 358 to 372:
> ```rms
> create_object STONE {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 8
>   find_closest
>   min_distance_group_placement 2
>   avoid_forest_zone 3
>   actor_area 903
>   actor_area_radius 7
>   avoid_actor_area 901
>   avoid_actor_area 902
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 358 to 372:
```rms
create_object STONE {
  number_of_objects 7
  group_placement_radius 2
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 8
  find_closest
  min_distance_group_placement 2
  avoid_forest_zone 3
  actor_area 903
  actor_area_radius 7
  avoid_actor_area 901
  avoid_actor_area 902
}
```

---

### 365

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The water has too many shore fishs.
>
> The script has 17,933 characters in 896 lines. What stands where:
> 8-12 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 13-90 <LAND_GENERATION>: 3 blocks, 0 `if`
> 91-126 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 127-454 <TERRAIN_GENERATION>: 18 blocks, 3 `if`
> 455-891 <OBJECTS_GENERATION>: 36 blocks, 2 `if`
>   ... more ...
>   465-470 create_object VILLAGER for every player
>   472-478 create_object SCOUT for every player
>   482-503 if ALPINE_MAP / ASIAN_MAP / else: MAP_REVEALER
>   505-510 create_object RELIC
>   513-520 if REGICIDE: KING
>   525-532 create_object BOAR for every player
>   535-542 create_object BOAR for every player
>   545-553 create_object SHEEP for every player
>   555-564 create_object SHEEP for every player
>   566-574 create_object MARLIN1 for every player
>   576-584 create_object MARLIN1 for every player
>   586-594 create_object MARLIN1 for every player
>   598 if ASIAN_MAP
>     600-609 create_object BAMBOO_TREE
>     611-620 create_object BAMBOO_TREE
>     622-631 create_object BAMBOO_TREE
>     633-642 create_object BAMBOO_TREE
>   643 elseif ALPINE_MAP
>     645-654 create_object SNOWPINETREE
>     656-665 create_object SNOWPINETREE
>     667-676 create_object SNOWPINETREE
>     678-687 create_object SNOWPINETREE
>   688 else
>     690-699 create_object OAKTREE
>     701-710 create_object OAKTREE
>     712-721 create_object OAKTREE
>     723-732 create_object OAKTREE
>   733 endif of ASIAN_MAP
>   735-744 create_object OAKTREE for every player
>   746-750 create_object HAWK
>   752-762 create_object SALMON
>   764-774 create_object SNAPPER
>   776-786 create_object SALMON
>   788-798 create_object SNAPPER
>   800-807 create_object SHORE_FISH
>   811 if ALPINE_MAP
>     812-823 create_object STONE
>     825-836 create_object GOLD
>   837 elseif ASIAN_MAP
>     838-849 create_object STONE
>     851-862 create_object GOLD
>   863 else
>     864-875 create_object STONE
>     877-888 create_object GOLD
>   889 endif of ALPINE_MAP
> 892-896 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: ALPINE_MAP, ASIAN_MAP.
>
> Lines 800 to 807:
> ```rms
> create_object SHORE_FISH
> {
>   number_of_objects                   25
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement  4
>   terrain_to_place_on WATER
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 25 and is now 12. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

Instead of lines 800 to 807:
```rms
create_object SHORE_FISH
{
  number_of_objects                   12
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement  4
  terrain_to_place_on WATER
}
```

---

### 366

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little land of their own.
>
> The script has 16,947 characters in 830 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-28 <LAND_GENERATION>: 2 blocks, 0 `if`
>   8 base_terrain FOREST
>   10-18 create_player_lands
>   20-26 create_land
> 29-63 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 64-823 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
> 824-830 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 10 to 18:
> ```rms
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 18
>   base_size 14
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 20
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 18 and is now 28. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

Instead of lines 10 to 18:
```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 28
  base_size 14
  border_fuzziness 15
  clumping_factor 15
  other_zone_avoidance_distance 20
}
```

---

### 367

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills should rise at most 5 steps, not 3.
>
> The script has 73,640 characters in 2,393 lines. What stands where:
> 1-82 before the first section: 0 blocks, 2 `if`
> 83-107 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 108-508 <LAND_GENERATION>: 2 blocks, 9 `if`
> 509-518 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   510-517 create_elevation 3
> 519-522 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 523-1105 <TERRAIN_GENERATION>: 85 blocks, 1 `if`
> 1106-2393 <OBJECTS_GENERATION>: 53 blocks, 4 `if`
>
> Names that exist: AESTHETICS, EXTRA_STUFF, RELIC_DISTANCE = 0, RELIC_TYPE_UNRESTRICTED, STRAGGLER_DISTANCE = 0, STRAGGLER_GROUPS = 16, FRESHWATER_SPACING = 14, FRESHWATER_COUNT = 1024, FRESHWATER_HYBRID_PLACEMENT, HUNTABLE_NEUTRAL_SMALL_COUNT = 1024, HERDABLE_NEUTRAL_GROUPS = 1024, HERDABLE_NEUTRAL_COUNT = 1, HERDABLE_NEUTRAL_SMALL_GROUPS = 0, HERDABLE_NEUTRAL_SMALL_COUNT = 0, FORAGE_BUSH_NEUTRAL_SIZE = 5, HERDABLE_GAME.
>
> Actor areas that are taken: 0 (GRASS_SINGLE_GREEN), 8002 (PLACEHOLDER_HYBRID_TILE), 8003 (PLACEHOLDER_GENERIC), 8004 (PLACEHOLDER_HYBRID_TILE), 8005 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1030 (HERDABLE_SMALL_B), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B).
>
> Lines 510 to 517:
> ```rms
>   create_elevation 3
>   {
>     enable_balanced_elevation
>     base_terrain COASTAL_TERRAIN
>
>     number_of_tiles (192 * MAPSCALE_AREA)
>     number_of_clumps (12 * MAPSCALE_AREA)
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 3 and is now 5. Hills on little ground cannot rise so high, so a few stay lower.

Instead of lines 510 to 517:
```rms
  create_elevation 5
  {
    enable_balanced_elevation
    base_terrain COASTAL_TERRAIN

    number_of_tiles (192 * MAPSCALE_AREA)
    number_of_clumps (12 * MAPSCALE_AREA)
  }
```

---

[Next page](tune_v1_18.md)
