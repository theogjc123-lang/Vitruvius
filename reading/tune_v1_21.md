# For the next class: small wishes about a real map, number by number, page 21 of 30

### 441

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the berry bushes nearer to the towns.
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

**Vitruvius:** The ring was 10 to 13 tiles and is now 7 to 10. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 950 to 963:
```rms
create_object FORAGE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 10
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
  max_distance_to_other_zones 3
  terrain_to_place_on DIRT3
}
```

---

### 442

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 15 to 21 tiles from the town. Set the wolves from 2 to 4. The relics lie in a heap. Scatter them.
>
> The script has 5,802 characters in 339 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-33 <LAND_GENERATION>: 2 blocks, 0 `if`
> 34-45 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 46-322 <OBJECTS_GENERATION>: 23 blocks, 1 `if`
>   48-56 create_object SNOWPINETREE for every player
>   58-66 create_object SNOWPINETREE for every player
>   68-74 create_object SNOWPINETREE
>   76-82 create_object TOWN_CENTER for every player
>   84-89 create_object VILLAGER for every player
>   91-97 create_object SCOUT for every player
>   99-123 if REGICIDE: VILLAGER, KING, CASTLE
>   125-133 create_object SHEEP for every player
>   135-145 create_object SHEEP for every player
>   147-156 create_object DEER for every player
>   158-167 create_object BOAR for every player
>   169-177 create_object BOAR for every player
>   179-189 create_object FORAGE for every player
>   191-202 create_object GOLD for every player
>   204-215 create_object GOLD for every player
>   217-228 create_object GOLD for every player
>   230-241 create_object STONE for every player
>   243-254 create_object STONE for every player
>   256-265 create_object SHEEP for every player
>   267-278 create_object GOLD
>   280-291 create_object STONE
>   293-301 create_object WOLF for every player
>   303-312 create_object WOLF
>   314-321 create_object RELIC
> 323-333 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 334-339 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Lines 147 to 156:
> ```rms
> create_object DEER
> {
> number_of_objects 4
> group_placement_radius 3
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 18
> max_distance_to_players 24
> }
> ```
>
> Lines 303 to 312:
> ```rms
> create_object WOLF
> {
> number_of_groups 2
> number_of_objects 1
> set_loose_grouping
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 10
> min_distance_to_players 40
> }
> ```
>
> Lines 314 to 321:
> ```rms
> create_object RELIC
> {
> number_of_objects 5
> min_distance_to_players 22
> min_distance_group_placement 5
> temp_min_distance_group_placement 15
> terrain_to_place_on ICE
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object DEER`:** the ring was 18 to 24 tiles and is now 15 to 21. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object WOLF`:** `number_of_groups` was 2 and is now 4. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.
- **`create_object RELIC`:** `temp_min_distance_group_placement` was 15 and is now 21. It keeps the relics apart from each other, and troubles nothing that is placed later. The number is my choice; change it as you like.

Instead of lines 147 to 156:
```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 15
max_distance_to_players 21
}
```

Instead of lines 303 to 312:
```rms
create_object WOLF
{
number_of_groups 4
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
min_distance_to_players 40
}
```

Instead of lines 314 to 321:
```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 22
min_distance_group_placement 5
temp_min_distance_group_placement 21
terrain_to_place_on ICE
}
```

---

### 443

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want 12 to 15 cliffs.
>
> The script has 16,740 characters in 830 lines. What stands where:
> 5-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-48 <LAND_GENERATION>: 2 blocks, 1 `if`
> 49-179 <TERRAIN_GENERATION>: 0 blocks, 6 `if`
> 180-809 <OBJECTS_GENERATION>: 25 blocks, 22 `if`
> 810-825 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 826-830 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>   827 min_number_of_cliffs 10
>   828 max_number_of_cliffs 15
>   829 min_length_of_cliff 3
>   830 max_length_of_cliff 10
>
> Names that exist: DESERT_MAP.
>
> Lines 827 to 828:
> ```rms
> min_number_of_cliffs 10
> max_number_of_cliffs 15
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Now there are 12 to 15. The second number is 16 on purpose: **the greatest number is never reached**, so one writes one more than one wants. Cliffs do not grow with the map.

Instead of lines 827 to 828:
```rms
min_number_of_cliffs 12
max_number_of_cliffs 16
```

---

### 444

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `SPAWN_FOREST` should stand in 16 pieces, not 32.
>
> The script has 204,896 characters in 7,125 lines. What stands where:
> 1-1940 before the first section: 0 blocks, 75 `if`
> 1941-2253 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2254-2308 <LAND_GENERATION>: 3 blocks, 0 `if`
> 2309-2339 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2340-2374 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2375-2963 <TERRAIN_GENERATION>: 61 blocks, 1 `if`
>   ... more ...
>     2536-2544 create_terrain SPAWN_TERRAIN
>     2546-2554 create_terrain SPAWN_TERRAIN
>     2556-2564 create_terrain SPAWN_TERRAIN
>   2565 endif of COLLAPSE
>   2567-2574 create_terrain PLACEHOLDER_TERRAIN
>   2576-2583 create_terrain NEUTRAL_TRANSITION
>   2585-2592 create_terrain NEUTRAL_TRANSITION
>   2594-2601 create_terrain NEUTRAL_TRANSITION
>   2603-2610 create_terrain NEUTRAL_TRANSITION
>   2612-2618 create_terrain NEUTRAL_TERRAIN
>   2620-2627 create_terrain PLACEHOLDER_TERRAIN
>   2629-2636 create_terrain SPAWN_TRANSITION
>   2638-2645 create_terrain SPAWN_TRANSITION
>   2647-2654 create_terrain SPAWN_TRANSITION
>   2656-2663 create_terrain SPAWN_TRANSITION
>   2665-2671 create_terrain SPAWN_TERRAIN
>   2673-2680 create_terrain NEUTRAL_FOREST
>   2682-2689 create_terrain NEUTRAL_FOREST
>   2691-2697 create_terrain NEUTRAL_FOREST_VARIATION
>   2699-2706 create_terrain PLACEHOLDER_TERRAIN
>   2708-2715 create_terrain SPAWN_BLEND_A
>   2717-2723 create_terrain SPAWN_TERRAIN
>   2725-2733 create_terrain SPAWN_FOREST
>   2735 if COLLAPSE
>     2736-2743 create_terrain SPAWN_FOREST_BLEND
>     2745-2752 create_terrain SPAWN_FOREST_BLEND
>     2754-2761 create_terrain SPAWN_FOREST_BLEND
>     2763-2770 create_terrain SPAWN_FOREST_BLEND
>     2772-2779 create_terrain SPAWN_FOREST_BLEND
>     2781-2788 create_terrain SPAWN_FOREST_BLEND
>     2790-2797 create_terrain SPAWN_FOREST_BLEND
>     2799-2806 create_terrain SPAWN_FOREST_BLEND
>     2808-2815 create_terrain SPAWN_FOREST_BLEND
>     2817-2824 create_terrain SPAWN_FOREST_BLEND
>     2826-2833 create_terrain SPAWN_FOREST_BLEND
>     2835-2842 create_terrain SPAWN_FOREST_BLEND
>     2844-2851 create_terrain SPAWN_FOREST_BLEND
>     2853-2860 create_terrain SPAWN_FOREST_BLEND
>     2862-2869 create_terrain SPAWN_FOREST_BLEND
>     2871-2878 create_terrain SPAWN_FOREST_BLEND
>   2879 endif of COLLAPSE
>   2881-2890 create_terrain SPAWN_BLEND_C
>   2892-2899 create_terrain SPAWN_BLEND_D
>   2901-2908 create_terrain WATER_BLEND_A
>   2910-2917 create_terrain WATER_BLEND_B
>   ... more ...
> 2964-2975 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2976-7125 <OBJECTS_GENERATION>: 132 blocks, 64 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, LIMIT_GENERATION, TOWN_HERDABLE.
>
> Actor areas that are taken: 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_LAND_ON), 501 (WELL), 502 (BARRELS), 503 (PH_WATER_ON), 101 (RELIC).
>
> Lines 2725 to 2733:
> ```rms
>   create_terrain SPAWN_FOREST
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 3
>     number_of_clumps 32
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 4
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 32 and is now 16. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 2725 to 2733:
```rms
  create_terrain SPAWN_FOREST
  {
    base_terrain SPAWN_TERRAIN
    land_percent 3
    number_of_clumps 16
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 4
  }
```

---

### 445

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A few more deer for every player. Set the wolves from 2 to 1.
>
> The script has 17,247 characters in 810 lines. What stands where:
> 1-11 before the first section: 0 blocks, 0 `if`
> 12-24 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 25-46 <LAND_GENERATION>: 1 blocks, 1 `if`
> 47-159 <TERRAIN_GENERATION>: 3 blocks, 8 `if`
> 160-173 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 174-188 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 189-724 <OBJECTS_GENERATION>: 24 blocks, 18 `if`
>   ... more ...
>   210-216 create_object SCOUT for every player
>   220-242 if REGICIDE: VILLAGER, KING, CASTLE
>   244-248 if TROPICAL_MAP / else: JAVELINA, BOAR
>   249 {
>   250 number_of_objects 3
>   251 group_variance 1
>   252 set_loose_grouping
>   253 set_gaia_object_only
>   254 set_place_for_every_player
>   255 min_distance_to_players 35
>   256 min_distance_group_placement 5
>   257 }
>   259-265 if TROPICAL_MAP / FROZEN_MAP / else: JUNGLETREE, SNOWPINETREE, OAKTREE
>   266 {
>   267 number_of_objects 100
>   268 set_gaia_object_only
>   269 min_distance_to_players 6
>   270 min_distance_group_placement 2
>   271 }
>   273-278 create_object SHORE_FISH
>   280-289 create_object SHEEP for every player
>   291-300 create_object SHEEP for every player
>   302-312 create_object DEER for every player
>   314-323 create_object BOAR for every player
>   325-334 create_object BOAR for every player
>   336-341 create_object RELIC
>   344-355 create_object GOLD for every player
>   358-369 create_object GOLD for every player
>   372-383 create_object GOLD for every player
>   386-397 create_object STONE for every player
>   400-412 create_object STONE for every player
>   416-427 if TINY_MAP: GOLD
>   429-440 if SMALL_MAP: GOLD
>   442-454 if MEDIUM_MAP: GOLD
>   456-468 if LARGE_MAP: GOLD
>   470-482 if HUGE_MAP: GOLD
>   484-496 if GIGANTIC_MAP: GOLD
>   500-512 if TINY_MAP: STONE
>   514-526 if SMALL_MAP: STONE
>   528-540 if MEDIUM_MAP: STONE
>   542-554 if LARGE_MAP: STONE
>   556-568 if HUGE_MAP: STONE
>   570-582 if GIGANTIC_MAP: STONE
>   585-595 create_object FORAGE for every player
>   597-609 if LARGE_MAP: FORAGE
>   ... more ...
> 725-810 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
>
> Names that exist: TROPICAL_MAP, FROZEN_MAP.
>
> Lines 302 to 312:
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
> Lines 649 to 659:
> ```rms
> create_object WOLF
> {
>   number_of_groups          2
>   set_loose_grouping
>   number_of_objects 1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement 12
>   min_distance_to_players    40
>   max_distance_to_players    120
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object DEER`:** `number_of_objects` was 4 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.
- **`create_object WOLF`:** `number_of_groups` was 2 and is now 1. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 302 to 312:
```rms
create_object DEER
{
  number_of_objects 6
  number_of_groups 1
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

Instead of lines 649 to 659:
```rms
create_object WOLF
{
  number_of_groups          1
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

---

### 446

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little wood. Look at `PINE_FOREST`.
>
> The script has 17,499 characters in 856 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-42 <LAND_GENERATION>: 1 blocks, 2 `if`
> 43-90 <TERRAIN_GENERATION>: 4 blocks, 1 `if`
>   44-52 create_terrain PINE_FOREST
>   53-59 create_terrain MED_WATER
>   60-66 create_terrain DEEP_WATER
>   67-73 create_terrain DEEP_WATER
>   74-86 if IT_BEGINS / else: MED_WATER
>   87 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 91-810 <OBJECTS_GENERATION>: 22 blocks, 29 `if`
> 811-856 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 44 to 52:
> ```rms
> create_terrain PINE_FOREST
> {
>     base_terrain GRASS
>     land_percent 8
>     number_of_clumps 14
>     spacing_to_other_terrain_types 5
>     set_avoid_player_start_areas
>     set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 8 and is now 10. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood. The number is my choice; change it as you like.

Instead of lines 44 to 52:
```rms
create_terrain PINE_FOREST
{
    base_terrain GRASS
    land_percent 10
    number_of_clumps 14
    spacing_to_other_terrain_types 5
    set_avoid_player_start_areas
    set_scale_by_groups
}
```

---

### 447

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players start too near to the middle.
>
> The script has 73,640 characters in 2,393 lines. What stands where:
> 1-82 before the first section: 0 blocks, 2 `if`
> 83-107 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 108-508 <LAND_GENERATION>: 2 blocks, 9 `if`
>   109 base_terrain WATER_SHALLOW
>   110 enable_waves 1
>   112-119 create_land
>   121 #const MAINLAND_LOCK_CHANCE 0
>   123 #include_drs includes/mainland.inc
>   125 if NOMAD_START
>     126-170 if 1_PLAYER_GAME / 2_PLAYER_GAME / 3_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / ...
>     172-211 if GENERATE_LAND_1
>     213-252 if GENERATE_LAND_2
>     254-293 if GENERATE_LAND_3
>     295-334 if GENERATE_LAND_4
>     336-375 if GENERATE_LAND_5
>     377-416 if GENERATE_LAND_6
>     418-457 if GENERATE_LAND_7
>     459-498 if GENERATE_LAND_8
>   499 else
>     500-506 create_player_lands
>   507 endif of NOMAD_START
> 509-518 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 519-522 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 523-1105 <TERRAIN_GENERATION>: 85 blocks, 1 `if`
> 1106-2393 <OBJECTS_GENERATION>: 53 blocks, 4 `if`
>
> Names that exist: AESTHETICS, EXTRA_STUFF, RELIC_DISTANCE = 0, RELIC_TYPE_UNRESTRICTED, STRAGGLER_DISTANCE = 0, STRAGGLER_GROUPS = 16, FRESHWATER_SPACING = 14, FRESHWATER_COUNT = 1024, FRESHWATER_HYBRID_PLACEMENT, HUNTABLE_NEUTRAL_SMALL_COUNT = 1024, HERDABLE_NEUTRAL_GROUPS = 1024, HERDABLE_NEUTRAL_COUNT = 1, HERDABLE_NEUTRAL_SMALL_GROUPS = 0, HERDABLE_NEUTRAL_SMALL_COUNT = 0, FORAGE_BUSH_NEUTRAL_SIZE = 5, HERDABLE_GAME.
>
> Actor areas that are taken: 0 (GRASS_SINGLE_GREEN), 8002 (PLACEHOLDER_HYBRID_TILE), 8003 (PLACEHOLDER_GENERIC), 8004 (PLACEHOLDER_HYBRID_TILE), 8005 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1030 (HERDABLE_SMALL_B), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B).
>
> Lines 500 to 506:
> ```rms
>     create_player_lands
>     {
>       terrain_type COASTAL_TERRAIN
>       number_of_tiles 0
>       base_size 0
>       circle_radius 24 1
>     }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `circle_radius` was 24 and is now 27: percent of the map's width, from the middle to each player. So they stand nearer to the edge, and the middle grows. The number is my choice; change it as you like.

Instead of lines 500 to 506:
```rms
    create_player_lands
    {
      terrain_type COASTAL_TERRAIN
      number_of_tiles 0
      base_size 0
      circle_radius 27 1
    }
```

---

### 448

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want fewer but larger woods. Look at `BASE_FOREST`.
>
> The script has 34,356 characters in 1,059 lines. What stands where:
> 1-73 before the first section: 0 blocks, 2 `if`
> 74-90 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 91-171 <LAND_GENERATION>: 6 blocks, 0 `if`
> 172-181 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 182-185 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 186-407 <TERRAIN_GENERATION>: 42 blocks, 0 `if`
>   187 #include_drs includes/colour.inc
>   188 color_correction COLOUR_MOOD
>   190-197 create_terrain PLACEHOLDER_TERRAIN_A
>   199-204 create_terrain SPAWN_TERRAIN
>   206 create_terrain WATER_SHALLOW
>   207 create_terrain WATER_SHALLOW
>   208 create_terrain WATER_SHALLOW
>   209 create_terrain WATER_SHALLOW
>   211-218 create_terrain PLACEHOLDER_TERRAIN_A
>   220-225 create_terrain SPAWN_TERRAIN
>   227 create_terrain WATER_SHALLOW
>   228 create_terrain WATER_SHALLOW
>   229 create_terrain WATER_SHALLOW
>   230 create_terrain WATER_SHALLOW
>   232-239 create_terrain PLACEHOLDER_TERRAIN_A
>   241-246 create_terrain SPAWN_TERRAIN
>   248 create_terrain WATER_SHALLOW
>   249 create_terrain WATER_SHALLOW
>   250 create_terrain WATER_SHALLOW
>   251 create_terrain WATER_SHALLOW
>   253-260 create_terrain PLACEHOLDER_TERRAIN_A
>   262-267 create_terrain SPAWN_TERRAIN
>   269 create_terrain WATER_SHALLOW
>   270 create_terrain WATER_SHALLOW
>   271 create_terrain WATER_SHALLOW
>   272 create_terrain WATER_SHALLOW
>   274-281 create_terrain PLACEHOLDER_TERRAIN_A
>   283-288 create_terrain SPAWN_TERRAIN
>   290 create_terrain WATER_SHALLOW
>   291 create_terrain WATER_SHALLOW
>   292 create_terrain WATER_SHALLOW
>   293 create_terrain WATER_SHALLOW
>   295-302 create_terrain BASE_FOREST
>   304-312 create_terrain POND_TERRAIN
>   314-321 create_terrain WATER_MEDIUM
>   323-332 create_terrain BASE_BLEND_A
>   334-343 create_terrain BASE_BLEND_B
>   345-354 create_terrain BASE_BLEND_C
>   356-365 create_terrain BASE_BLEND_D
>   367-373 create_terrain BASE_FOREST_VARIATION_A
>   375-381 create_terrain BASE_FOREST_VARIATION_B
>   383-390 create_terrain WATER_MEDIUM
>   392-398 create_terrain POWDER_LIGHT
>   400-406 create_terrain POWDER_LIGHT
> 408-1059 <OBJECTS_GENERATION>: 15 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, STRAGGLER_GROUPS = 16, SALTWATER_COUNT = 0, FRESHWATER_SPACING = 12, PREDATOR_GROUPS = 0, CAPTURE_RANDOM, CAPTURE_ACTOR_AREA_RADIUS = 24, CAPTURE_ZONE_DISTANCE = 8, CAPTURE_DISTANCE = 18, REGICIDE_SAFE, VILLAGER_DISTANCE = 0, VILLAGER_IGNORE_RESTRICTIONS, RESOURCE_RESTRICTION = 2, RESOURCE_SPACING_FAR = 20.
>
> Actor areas that are taken: 7000 (NERITIC_A), 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 2600 (TRANSPORT_SHIP), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1050 (LUREABLE_B), 1060 (FURBEARER_B), 8000 (SEA_ROCKS_A), 8001 (SKELETON).
>
> Lines 295 to 302:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 12
>     number_of_clumps 24
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 24 and is now 12. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 295 to 302:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 12
    number_of_clumps 12
    set_scale_by_groups
    spacing_to_other_terrain_types 2
  }
```

---

### 449

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The wolves eat my villagers in the first minute. Keep them away from the towns.
>
> The script has 7,160 characters in 444 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-59 <LAND_GENERATION>: 3 blocks, 1 `if`
> 60-103 <TERRAIN_GENERATION>: 2 blocks, 1 `if`
> 104-430 <OBJECTS_GENERATION>: 22 blocks, 2 `if`
>   106-166 if DESERT_MAP / else: PALMTREE, OAKTREE
>   168-174 create_object TOWN_CENTER for every player
>   176-181 create_object VILLAGER for every player
>   183-189 create_object SCOUT for every player
>   191-215 if REGICIDE: VILLAGER, KING, CASTLE
>   217-225 create_object SHEEP for every player
>   227-237 create_object SHEEP for every player
>   239-248 create_object DEER for every player
>   250-259 create_object BOAR for every player
>   261-269 create_object BOAR for every player
>   271-281 create_object FORAGE for every player
>   283-294 create_object GOLD for every player
>   296-307 create_object GOLD for every player
>   309-320 create_object GOLD for every player
>   322-333 create_object STONE for every player
>   335-346 create_object STONE for every player
>   348-358 create_object GOLD
>   360-370 create_object STONE
>   372-378 create_object RELIC
>   380-388 create_object WOLF for every player
>   390-396 create_object SHORE_FISH
>   398-405 create_object DORADO
>   407-417 create_object SHEEP for every player
>   419-429 create_object WOLF
> 431-444 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: DESERT_MAP.
>
> Lines 419 to 429:
> ```rms
> create_object WOLF
> {
> number_of_groups 2
> number_of_objects 1
> set_loose_grouping
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 20
> min_distance_to_players 40
> min_distance_group_placement 12
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `min_distance_to_players` was 40 and is now 45. They begin that far away; they may still walk nearer. The number is my choice; change it as you like.

Instead of lines 419 to 429:
```rms
create_object WOLF
{
number_of_groups 2
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 20
min_distance_to_players 45
min_distance_group_placement 12
}
```

---

### 450

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills are too low.
>
> The script has 173,624 characters in 5,906 lines. What stands where:
> 1-1888 before the first section: 0 blocks, 75 `if`
> 1889-2207 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2208-2262 <LAND_GENERATION>: 2 blocks, 1 `if`
> 2263-2271 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   2264-2270 create_elevation 3
> 2272-2397 <TERRAIN_GENERATION>: 12 blocks, 1 `if`
> 2398-2408 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2409-5906 <OBJECTS_GENERATION>: 125 blocks, 48 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, WALL_PLACEHOLDER = 278, CORNER_PIECE = 1093.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (BONFIRE), 501 (PH_GENERIC_ON), 101 (RELIC).
>
> Lines 2264 to 2270:
> ```rms
>   create_elevation 3
>   {
>     enable_balanced_elevation
>     base_terrain TRELLE_TERRAIN
>     number_of_tiles 100000
>     number_of_clumps 100000
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 3 and is now 5. Hills on little ground cannot rise so high, so a few stay lower. The number is my choice; change it as you like.

Instead of lines 2264 to 2270:
```rms
  create_elevation 5
  {
    enable_balanced_elevation
    base_terrain TRELLE_TERRAIN
    number_of_tiles 100000
    number_of_clumps 100000
  }
```

---

### 451

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 3 berry bushes here, not 5. Let the stone in the field grow with the number of players.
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
> Lines 586 to 597:
> ```rms
> create_object FORAGE
> {
>   set_place_for_every_player
>   number_of_objects       5
>   group_placement_radius          1
>   set_tight_grouping
>   set_gaia_object_only
>     min_distance_to_players    8
>     max_distance_to_players    8
>   min_distance_group_placement         3
>   terrain_to_place_on    DIRT
> }
> ```
>
> Lines 697 to 707:
> ```rms
> create_object STONE
> {
>   number_of_groups      4
>   number_of_objects        4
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

**Vitruvius:** - **`create_object FORAGE`:** `number_of_objects` was 5 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object STONE`:** `set_scaling_to_player_number` multiplies `number_of_groups`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much.

Instead of lines 586 to 597:
```rms
create_object FORAGE
{
  set_place_for_every_player
  number_of_objects       3
  group_placement_radius          1
  set_tight_grouping
  set_gaia_object_only
    min_distance_to_players    8
    max_distance_to_players    8
  min_distance_group_placement         3
  terrain_to_place_on    DIRT
}
```

Instead of lines 697 to 707:
```rms
create_object STONE
{
  number_of_groups      4
  number_of_objects        4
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

### 452

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The gold should lie 16 to 20 tiles from the town. Bring the stone farther from the towns.
>
> The script has 14,605 characters in 684 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-29 <LAND_GENERATION>: 2 blocks, 0 `if`
> 30-54 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
> 55-663 <OBJECTS_GENERATION>: 27 blocks, 16 `if`
>   ... more ...
>   130-136 create_object DORADO
>   137-143 create_object TUNA
>   144-150 create_object SNAPPER
>   151-168 dice: 2 chances
>   170-176 create_object SHORE_FISH
>   177-183 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   185-203 create_object DORADO
>   204-222 create_object TUNA
>   223-241 create_object SNAPPER
>   242-283 dice: 2 chances
>   285-291 create_object SHORE_FISH
>   292-297 create_object RELIC
>   298-301 dice: AMERICANSTYLE, EUROPEANSTYLE
>   303-311 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   313-315 if SPLITNOMAD / STANDARD_RESOURCES
>   317-332 if DEATH_MATCH / else
>   334-336 if SPLITNOMAD / STANDARD_RESOURCES
>   338-361 if DEATH_MATCH / else
>   363-365 if SPLITNOMAD / STANDARD_RESOURCES
>   367-381 if DEATH_MATCH / else
>   383-385 if SPLITNOMAD / STANDARD_RESOURCES
>   387-401 if DEATH_MATCH / else
>   403-405 if SPLITNOMAD / STANDARD_RESOURCES
>   407-419 if DEATH_MATCH / else
>   421-423 if SPLITNOMAD / STANDARD_RESOURCES
>   425-430 create_object SCOUT for every player
>   432-441 create_object SHEEP for every player
>   443-452 create_object SHEEP for every player
>   454-463 create_object SHEEP for every player
>   465-474 create_object DEER for every player
>   476-485 create_object BOAR for every player
>   487-496 create_object BOAR for every player
>   499-510 create_object GOLD for every player
>   513-524 create_object STONE for every player
>   527-537 create_object FORAGE for every player
>   538-550 if LARGE_MAP: FORAGE
>   552-564 if HUGE_MAP: FORAGE
>   566-578 if GIGANTIC_MAP: FORAGE
>   582-594 create_object GOLD
>   596-608 create_object STONE
>   610-622 create_object GOLD
>   624-636 create_object STONE
>   639 #define FOREST__
>   642-651 create_object OAK_FOREST_TREE for every player
>   652-660 create_object OAK_FOREST_TREE for every player
> 664-684 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 499 to 510:
> ```rms
> create_object GOLD
> {
>   number_of_objects          7
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    12
>   max_distance_to_players    16
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
> ```
>
> Lines 513 to 524:
> ```rms
> create_object STONE
> {
>   number_of_objects          5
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

**Vitruvius:** - **`create_object GOLD`:** the ring was 12 to 16 tiles and is now 16 to 20. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object STONE`:** the ring was 14 to 18 tiles and is now 18 to 22. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 499 to 510:
```rms
create_object GOLD
{
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    16
  max_distance_to_players    20
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

Instead of lines 513 to 524:
```rms
create_object STONE
{
  number_of_objects          5
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    18
  max_distance_to_players    22
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

---

### 453

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The berry bushes should lie 16 to 18 tiles from the town.
>
> The script has 20,602 characters in 1,019 lines. What stands where:
> 4-13 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 14-79 <LAND_GENERATION>: 2 blocks, 0 `if`
> 80-293 <TERRAIN_GENERATION>: 7 blocks, 5 `if`
> 294-956 <OBJECTS_GENERATION>: 22 blocks, 17 `if`
>   295-301 create_object TOWN_CENTER for every player
>   303-308 create_object VILLAGER for every player
>   310-316 create_object SCOUT for every player
>   317-321 dice: RELICCOOL, RELICFEW, RELICBAD
>   323-353 create_object RELIC
>   354-358 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE
>   360-403 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE: HAWK, MACAW
>   405-409 dice: CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   411-425 create_object DORADO
>   426-440 create_object TUNA
>   441-455 create_object SNAPPER
>   456-489 dice: 2 chances
>   491-497 create_object SHORE_FISH
>   501-510 create_object SHEEP for every player
>   512-521 create_object SHEEP for every player
>   523-532 create_object SHEEP for every player
>   534-543 create_object DEER for every player
>   545-554 create_object BOAR for every player
>   556-565 create_object BOAR for every player
>   568-579 create_object GOLD for every player
>   582-593 create_object GOLD for every player
>   596-608 create_object GOLD for every player
>   611-622 create_object STONE for every player
>   625-637 create_object STONE for every player
>   640-651 create_object FORAGE for every player
>   652-663 if TINY_MAP: GOLD
>   665-676 if SMALL_MAP: GOLD
>   678-690 if MEDIUM_MAP: GOLD
>   692-704 if LARGE_MAP: GOLD
>   706-718 if HUGE_MAP: GOLD
>   720-732 if GIGANTIC_MAP: GOLD
>   734-746 if TINY_MAP: STONE
>   748-760 if SMALL_MAP: STONE
>   762-774 if MEDIUM_MAP: STONE
>   776-788 if LARGE_MAP: STONE
>   790-802 if HUGE_MAP: STONE
>   804-816 if GIGANTIC_MAP: STONE
>   818-831 if LARGE_MAP: FORAGE
>   833-846 if HUGE_MAP: FORAGE
>   848-861 if GIGANTIC_MAP: FORAGE
>   863-905 dice: 2 chances
>   907-931 if ASIAN_MAP / ALPINE_MAP / else: BAMBOO_TREE, PINETREE, OAKTREE
>   933-941 create_object WOLF for every player
>   943-953 create_object WOLF
> 957-974 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 975-984 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 985-1019 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, ALPINE_MAP, ASIAN_MAP, SY_CONTINENTAL.
>
> Lines 640 to 651:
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
>   max_distance_to_other_zones  7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 10 to 12 tiles and is now 16 to 18. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 640 to 651:
```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    16
  max_distance_to_players    18
  min_distance_group_placement  6
  max_distance_to_other_zones  7
}
```

---

### 454

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills are too high.
>
> The script has 18,709 characters in 882 lines. What stands where:
> 2-268 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 269-297 <LAND_GENERATION>: 3 blocks, 0 `if`
> 298-370 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 371-382 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   373-380 create_elevation 7
> 383-390 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 391-882 <OBJECTS_GENERATION>: 24 blocks, 16 `if`
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Lines 373 to 380:
> ```rms
> create_elevation        7
> {
>   base_terrain      BASE_1
>   number_of_clumps     20
>   number_of_tiles     6000
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 7 and is now 2. The number is my choice; change it as you like.

Instead of lines 373 to 380:
```rms
create_elevation        2
{
  base_terrain      BASE_1
  number_of_clumps     20
  number_of_tiles     6000
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 455

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills should rise at most 4 steps, not 7.
>
> The script has 12,685 characters in 628 lines. What stands where:
> 1-3 before the first section: 0 blocks, 0 `if`
> 4-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-18 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 19-31 <LAND_GENERATION>: 1 blocks, 0 `if`
> 32-95 <TERRAIN_GENERATION>: 6 blocks, 0 `if`
> 96-611 <OBJECTS_GENERATION>: 22 blocks, 16 `if`
> 612-623 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   614-621 create_elevation 7
> 624-628 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: RELICBAD, RELICFEW, RELICCOOL, TURK_MONGOLIA.
>
> Lines 614 to 621:
> ```rms
> create_elevation        7
> {
>   base_terrain                DIRT
>   number_of_clumps     15
>   number_of_tiles     2000
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 7 and is now 4.

Instead of lines 614 to 621:
```rms
create_elevation        4
{
  base_terrain                DIRT
  number_of_clumps     15
  number_of_tiles     2000
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 456

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `MANGROVE_FOREST` 12 tiles away from the middle of the towns.
>
> The script has 228,821 characters in 8,367 lines. What stands where:
> 1-1922 before the first section: 0 blocks, 75 `if`
> 1923-2235 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2236-2338 <LAND_GENERATION>: 4 blocks, 0 `if`
> 2339-2369 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2370-2404 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2405-4637 <TERRAIN_GENERATION>: 194 blocks, 20 `if`
>   ... more ...
>       4318-4323 create_terrain SPAWN_TERRAIN
>       4325-4330 create_terrain SPAWN_TERRAIN
>       4332-4337 create_terrain SPAWN_TERRAIN
>       4339-4344 create_terrain SPAWN_TERRAIN
>       4346-4351 create_terrain SPAWN_TERRAIN
>       4353-4358 create_terrain SPAWN_TERRAIN
>       4360-4365 create_terrain SPAWN_TERRAIN
>       4367-4372 create_terrain SPAWN_TERRAIN
>       4374-4379 create_terrain SPAWN_TERRAIN
>       4381-4386 create_terrain SPAWN_TERRAIN
>       4388-4393 create_terrain SPAWN_TERRAIN
>       4395-4400 create_terrain SPAWN_TERRAIN
>       4402-4407 create_terrain SPAWN_TERRAIN
>       4409-4414 create_terrain SPAWN_TERRAIN
>       4416-4421 create_terrain SPAWN_TERRAIN
>       4423-4428 create_terrain SPAWN_TERRAIN
>       4430-4435 create_terrain SPAWN_TERRAIN
>       4437-4442 create_terrain SPAWN_TERRAIN
>       4444-4449 create_terrain SPAWN_TERRAIN
>       4451-4456 create_terrain SPAWN_TERRAIN
>       4458-4463 create_terrain SPAWN_TERRAIN
>       4465-4470 create_terrain SPAWN_TERRAIN
>       4472-4477 create_terrain SPAWN_TERRAIN
>       4479-4484 create_terrain SPAWN_TERRAIN
>       4486-4491 create_terrain SPAWN_TERRAIN
>       4493-4498 create_terrain SPAWN_TERRAIN
>       4500-4505 create_terrain SPAWN_TERRAIN
>       4507-4512 create_terrain SPAWN_TERRAIN
>       4514-4519 create_terrain SPAWN_TERRAIN
>       4521-4526 create_terrain SPAWN_TERRAIN
>       4528-4533 create_terrain SPAWN_TERRAIN
>       4535-4540 create_terrain SPAWN_TERRAIN
>       4542-4547 create_terrain SPAWN_TERRAIN
>       4549-4554 create_terrain SPAWN_TERRAIN
>     4555 endif of DEBUG_MODE
>   4556 endif of SECURE_FOREST
>   4558-4565 create_terrain BASE_BLEND_A
>   4567-4575 create_terrain BASE_BLEND_B
>   4577-4584 create_terrain BASE_BLEND_C
>   4586-4593 create_terrain WATER_A
>   4595-4601 create_terrain MANGROVE_FOREST
>   4603-4610 create_terrain MANGROVE_TERRAIN_BLEND_A
>   4612-4619 create_terrain MANGROVE_TERRAIN_BLEND_B
>   4621-4628 create_terrain MANGROVE_TERRAIN_BLEND_C
>   4630-4636 create_terrain TRANSITION_TERRAIN_BLEND
> 4638-8367 <OBJECTS_GENERATION>: 119 blocks, 64 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, LIMIT_GENERATION, TOWN_HERDABLE.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 4595 to 4601:
> ```rms
>   create_terrain MANGROVE_FOREST
>   {
>     base_terrain WATER_A
>     land_percent 1
>     number_of_clumps 64
>     set_scale_by_groups
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 4595 to 4601:
```rms
  create_terrain MANGROVE_FOREST
  {
    base_terrain WATER_A
    land_percent 1
    number_of_clumps 64
    set_scale_by_groups
    set_avoid_player_start_areas 12
  }
```

---

### 457

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `BASE_FOREST` 15 tiles away from the middle of the towns.
>
> The script has 45,464 characters in 1,489 lines. What stands where:
> 1-81 before the first section: 0 blocks, 2 `if`
> 82-100 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 101-165 <LAND_GENERATION>: 3 blocks, 0 `if`
> 166-167 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 168-171 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 172-520 <TERRAIN_GENERATION>: 73 blocks, 0 `if`
>   ... more ...
>   306-313 create_terrain GLACIS_TERRAIN
>   315 create_terrain SPAWN_TERRAIN
>   316 create_terrain SPAWN_TERRAIN
>   317 create_terrain SPAWN_TERRAIN
>   318 create_terrain SPAWN_TERRAIN
>   319 create_terrain SPAWN_TERRAIN
>   320 create_terrain SPAWN_TERRAIN
>   321 create_terrain SPAWN_TERRAIN
>   322 create_terrain SPAWN_TERRAIN
>   324-331 create_terrain WATER_SHALLOW
>   333-340 create_terrain PLACEHOLDER_TERRAIN_A
>   342-350 create_terrain GLACIS_BLEND
>   352-360 create_terrain GLACIS_BLEND
>   362-369 create_terrain GLACIS_BLEND
>   371-378 create_terrain GLACIS_BLEND
>   380 create_terrain BASE_TERRAIN
>   381 create_terrain BASE_TERRAIN
>   382 create_terrain BASE_TERRAIN
>   383 create_terrain BASE_TERRAIN
>   384 create_terrain BASE_TERRAIN
>   385 create_terrain BASE_TERRAIN
>   386 create_terrain BASE_TERRAIN
>   387 create_terrain BASE_TERRAIN
>   388 create_terrain BASE_TERRAIN
>   389 create_terrain BASE_TERRAIN
>   390 create_terrain BASE_TERRAIN
>   391 create_terrain BASE_TERRAIN
>   392 create_terrain BASE_TERRAIN
>   393 create_terrain BASE_TERRAIN
>   394 create_terrain BASE_TERRAIN
>   395 create_terrain BASE_TERRAIN
>   397-405 create_terrain BASE_FOREST
>   407-414 create_terrain BASE_BLEND_A
>   416-423 create_terrain BASE_BLEND_B
>   425-432 create_terrain BASE_BLEND_C
>   434-441 create_terrain BASE_BLEND_D
>   443-450 create_terrain BASE_BLEND_C
>   452-459 create_terrain BASE_BLEND_D
>   461-469 create_terrain SPAWN_FOREST
>   471-477 create_terrain SPAWN_BLEND_A
>   479-485 create_terrain SPAWN_BLEND_B
>   487-493 create_terrain SPAWN_BLEND_C
>   495-501 create_terrain SPAWN_BLEND_D
>   503-510 create_terrain SPAWN_BLEND_A
>   512-519 create_terrain SPAWN_BLEND_B
> 521-522 <CONNECTION_GENERATION>: 0 blocks, 0 `if`
> 523-1489 <OBJECTS_GENERATION>: 42 blocks, 3 `if`
>
> Names that exist: AESTHETICS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, RELIC_CAA_A = 7002, RELIC_SPACING = 24, RELIC_DISTANCE = 0, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_ZONE_AVOIDANCE = 2, HERDABLE_ZONE_AVOIDANCE = 0, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_DISTANCE = 20, STONE_SECONDARY_ZONE_AVOIDANCE = 1, STONE_PRIMARY, STONE_PRIMARY_DISTANCE = 14.
>
> Actor areas that are taken: 7004 (PLACEHOLDER_GENERIC_TILE), 7005 (PLACEHOLDER_GENERIC_TILE), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1060 (FURBEARER_B), 1200 (PLACEHOLDER_AMPHIBIOUS_TILE), 5010 (MILL), 5011 (VILLAGER), 8000 (FELLED_TREE), 8001 (STUMP), 8002 (SKELETON).
>
> Lines 397 to 405:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 20
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>     terrain_mask 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 397 to 405:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 8
    number_of_clumps 20
    set_scale_by_groups
    spacing_to_other_terrain_types 3
    terrain_mask 2
    set_avoid_player_start_areas 15
  }
```

---

### 458

> **They ask:** The gold should lie 9 to 14 tiles from the town.
>
> > *[Map of 10,448 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 6 to 11 tiles and is now 9 to 14. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object GOLD
{
  number_of_objects        5
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      6
  max_distance_to_players      11
  min_distance_group_placement  2
}
```

and this comes in:

```rms
create_object GOLD
{
  number_of_objects        5
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      9
  max_distance_to_players      14
  min_distance_group_placement  2
}
```

All else stays as it was. I have read it, not played it.

---

### 459

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change the shore fishs from 35 to 70.
>
> The script has 17,455 characters in 866 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-73 <LAND_GENERATION>: 4 blocks, 0 `if`
> 74-204 <TERRAIN_GENERATION>: 9 blocks, 1 `if`
> 205-866 <OBJECTS_GENERATION>: 27 blocks, 22 `if`
>   ... more ...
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
>   651-663 if HUGE_MAP: STONE
>   665-677 if GIGANTIC_MAP: STONE
>   679 if DESERT_MAP
>     680-688 create_object PALMTREE for every player
>     689-697 create_object PALMTREE for every player
>   698 elseif ALPINE_MAP
>     699-707 create_object PINETREE for every player
>     708-716 create_object PINETREE for every player
>   717 elseif ASIAN_MAP
>     718-726 create_object BAMBOO_TREE for every player
>     727-735 create_object PINETREE for every player
>   736 elseif TROPICAL_MAP
>     737-745 create_object PALMTREE for every player
>     746-754 create_object OAKTREE for every player
>   755 elseif FROZEN_MAP
>     756-764 create_object SNOWPINETREE for every player
>     765-773 create_object SNOWPINETREE for every player
>   774 else
>     775-783 create_object OAKTREE for every player
>     784-792 create_object OAKTREE for every player
>   793 endif of DESERT_MAP
>   795-807 if TROPICAL_MAP / else: MACAW, HAWK
>   809-843 if TROPICAL_MAP / else: JAGUAR, WOLF
>   845-851 create_object PALMTREE
>   853-859 create_object FISH
>   861-866 create_object SHORE_FISH
>
> Names that exist: TROPICAL_MAP.
>
> Lines 861 to 866:
> ```rms
> create_object SHORE_FISH
> {
>   number_of_objects                   35
>   set_scaling_to_map_size
>   set_gaia_object_only
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 35 and is now 70. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 861 to 866:
```rms
create_object SHORE_FISH
{
  number_of_objects                   70
  set_scaling_to_map_size
  set_gaia_object_only
}
```

---

[Next page](tune_v1_22.md)
