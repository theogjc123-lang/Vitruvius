# For the next class: small wishes about a real map, number by number, page 26 of 30

### 550

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `BASE_FOREST` 10 tiles away from the middle of the towns.
>
> The script has 112,389 characters in 1,294 lines. What stands where:
> 1-74 before the first section: 0 blocks, 2 `if`
> 75-91 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 92-468 <LAND_GENERATION>: 262 blocks, 1 `if`
> 469-472 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 473-864 <TERRAIN_GENERATION>: 73 blocks, 13 `if`
>   ... more ...
>   618 create_terrain SPAWN_TERRAIN
>   619 create_terrain SPAWN_TERRAIN
>   620 create_terrain SPAWN_TERRAIN
>   621 create_terrain SPAWN_TERRAIN
>   622 create_terrain SPAWN_TERRAIN
>   623 create_terrain SPAWN_TERRAIN
>   624 create_terrain SPAWN_TERRAIN
>   625 create_terrain SPAWN_TERRAIN
>   626 create_terrain SPAWN_TERRAIN
>   627 create_terrain SPAWN_TERRAIN
>   628 create_terrain SPAWN_TERRAIN
>   629 create_terrain SPAWN_TERRAIN
>   630 create_terrain SPAWN_TERRAIN
>   631 create_terrain SPAWN_TERRAIN
>   632 create_terrain SPAWN_TERRAIN
>   633 create_terrain SPAWN_TERRAIN
>   634 create_terrain SPAWN_TERRAIN
>   635 create_terrain SPAWN_TERRAIN
>   636 create_terrain SPAWN_TERRAIN
>   637 create_terrain SPAWN_TERRAIN
>   638 create_terrain SPAWN_TERRAIN
>   640-647 create_terrain BASE_TERRAIN
>   649-656 create_terrain BASE_FOREST
>   658-665 create_terrain BASE_TERRAIN
>   667-673 create_terrain PLACEHOLDER_TERRAIN_A
>   675-681 create_terrain EDGE_TERRAIN
>   683-688 create_terrain BASE_TERRAIN
>   690-696 create_terrain PLACEHOLDER_TERRAIN_A
>   698-704 create_terrain EDGE_TERRAIN
>   706-711 create_terrain BASE_TERRAIN
>   713-719 create_terrain PLACEHOLDER_TERRAIN_A
>   721-727 create_terrain SPAWN_TERRAIN
>   729 create_terrain BASE_TERRAIN
>   730 create_terrain BASE_TERRAIN
>   731 create_terrain BASE_TERRAIN
>   732 create_terrain BASE_TERRAIN
>   733 create_terrain BASE_TERRAIN
>   734 create_terrain BASE_TERRAIN
>   735 create_terrain BASE_TERRAIN
>   736 create_terrain BASE_TERRAIN
>   737 create_terrain BASE_TERRAIN
>   738 create_terrain BASE_TERRAIN
>   739 create_terrain BASE_TERRAIN
>   740 create_terrain BASE_TERRAIN
>   741 create_terrain BASE_TERRAIN
>   ... more ...
> 865-1001 <CONNECTION_GENERATION>: 8 blocks, 0 `if`
> 1002-1294 <OBJECTS_GENERATION>: 8 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, PREDATOR_GROUPS = 0, LUREABLE_ADDITIONAL_FOREST_DISTANCE = 2, LUREABLE_ADDITIONAL_DISTANCE = 38, LUREABLE_ADDITIONAL_GROUPS = 2, LUREABLE_ADDITIONAL_COUNT = 1, HUNTABLE_DISTANCE = 24, HUNTABLE_SMALL_DISTANCE = 18, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_GROUPS = 1.
>
> Actor areas that are taken: 1200 (PLACEHOLDER_GENERIC_TILE), 1210 (OYSTERS), 8000 (STUMP), 8001 (PLACEHOLDER_HYBRID_TILE).
>
> Lines 649 to 656:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
>     spacing_to_other_terrain_types 4
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 10` keeps this wood about 10 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 649 to 656:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 2
    number_of_clumps 16
    set_scale_by_groups
    spacing_to_other_terrain_types 4
    set_avoid_player_start_areas 10
  }
```

---

### 551

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: 7 hills instead of 14.
>
> The script has 15,528 characters in 773 lines. What stands where:
> 1-7 before the first section: 0 blocks, 0 `if`
> 8-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-66 <LAND_GENERATION>: 4 blocks, 0 `if`
> 67-204 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 205-740 <OBJECTS_GENERATION>: 27 blocks, 16 `if`
> 741-750 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   743-749 create_elevation 7
> 751-760 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 761-773 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FROZEN_MAP.
>
> Lines 743 to 749:
> ```rms
> create_elevation        7
> {
>   number_of_clumps     14
>   number_of_tiles     1200
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 14 and is now 7. `number_of_tiles` stays and is divided among them, so each hill is broader now.

Instead of lines 743 to 749:
```rms
create_elevation        7
{
  number_of_clumps     7
  number_of_tiles     1200
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 552

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The water has too few shore fishs.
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
> Lines 870 to 878:
> ```rms
> create_object SHORE_FISH {
>   number_of_objects 4
>   min_distance_to_players 5
>   place_on_specific_land_id 15
>   temp_min_distance_group_placement 10
>   terrain_to_place_on DLC_GRAVELBEACH
>   max_distance_to_players 30
>   ignore_terrain_restrictions
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 4 and is now 8. The number is my choice; change it as you like.

Instead of lines 870 to 878:
```rms
create_object SHORE_FISH {
  number_of_objects 8
  min_distance_to_players 5
  place_on_specific_land_id 15
  temp_min_distance_group_placement 10
  terrain_to_place_on DLC_GRAVELBEACH
  max_distance_to_players 30
  ignore_terrain_restrictions
}
```

---

### 553

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 6 to 9 tiles from the town. Every player should have 6 berry bushes here, not 4.
>
> The script has 30,455 characters in 1,340 lines. What stands where:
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
> Lines 932 to 947:
> ```rms
> create_object DEER {
>   number_of_objects 3
>   number_of_groups 3
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 13
>   set_circular_placement
>   min_distance_group_placement 1
>   avoid_forest_zone 1
>   max_distance_to_other_zones 2
>   temp_min_distance_group_placement 6
>   terrain_to_place_on GRASS2
> }
> ```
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

**Vitruvius:** - **`create_object DEER`:** the ring was 10 to 13 tiles and is now 6 to 9. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object FORAGE`:** `number_of_objects` was 4 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 932 to 947:
```rms
create_object DEER {
  number_of_objects 3
  number_of_groups 3
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 9
  set_circular_placement
  min_distance_group_placement 1
  avoid_forest_zone 1
  max_distance_to_other_zones 2
  temp_min_distance_group_placement 6
  terrain_to_place_on GRASS2
}
```

Instead of lines 950 to 963:
```rms
create_object FORAGE {
  number_of_objects 6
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

### 554

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 4 berry bushes here, not 6.
>
> The script has 15,808 characters in 669 lines. What stands where:
> 1-10 before the first section: 0 blocks, 0 `if`
> 11-17 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 18-70 <LAND_GENERATION>: 1 blocks, 1 `if`
> 71-176 <TERRAIN_GENERATION>: 21 blocks, 0 `if`
> 177-669 <OBJECTS_GENERATION>: 35 blocks, 2 `if`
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
>   639-645 create_object OAKTREE
>   647-652 create_object OAKTREE
>   654-657 create_object HAWK
>   658-661 create_object DLC_STORK
>   662-665 create_object DLC_VULTURE
>   666-669 create_object FALCON
>
> Names that exist: TOO_MANY_PLAYERS, FALCON = 1056, STUMP_TEMP = 415, BLANKOBJECT = 647, TERRAIN_BLOCKER = 1613, ONGRID_PLACEHOLDER = 278, UNDERBRUSH = 71.
>
> Actor areas that are taken: 1 (BLANKOBJECT), 2 (BLANKOBJECT), 3 (TERRAIN_BLOCKER), 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Lines 318 to 330:
> ```rms
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 11
>   set_circular_placement
>   min_distance_group_placement 4
>   actor_area 11
>   actor_area_radius 11
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 6 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 318 to 330:
```rms
create_object FORAGE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 11
  set_circular_placement
  min_distance_group_placement 4
  actor_area 11
  actor_area_radius 11
}
```

---

### 555

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Sometimes `FOREST` grows right beside my Town Center. Stop that.
>
> The script has 11,611 characters in 544 lines. What stands where:
> 1-14 before the first section: 0 blocks, 0 `if`
> 15-23 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 24-53 <LAND_GENERATION>: 2 blocks, 0 `if`
> 54-162 <TERRAIN_GENERATION>: 15 blocks, 0 `if`
>   56-61 create_terrain WATER
>   62-68 create_terrain MED_WATER
>   70-75 create_terrain FOREST
>   77-82 create_terrain DEAD_FARM
>   84-89 create_terrain DLC_BLACK
>   91-96 create_terrain DLC_BLACK
>   98-103 create_terrain GRASS2
>   105-110 create_terrain DLC_ROCK
>   111-116 create_terrain DIRT3
>   117-122 create_terrain GRAVEL
>   124-130 create_terrain BUSH_FOREST
>   133-139 create_terrain GRASS3
>   140-146 create_terrain DLC_DRYGRASS
>   147-153 create_terrain DLC_JUNGLEGRASS
>   154-160 create_terrain MUD
> 163-180 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 181-544 <OBJECTS_GENERATION>: 22 blocks, 2 `if`
>
> Names that exist: TERRAIN_BLOCKER = 1613, BLANKOBJECT = 647, FLARE = 112, ONGRID_PLACEHOLDER = 278, BUSH_FOREST = 89, MUD = 76, GRAVEL = 70, DEAD_FARM = 8.
>
> Actor areas that are taken: 6017 (TOWN_CENTER), 6730 (PALISADE_WALL), 2009 (SHORE_FISH), 6 (DLC_PIG).
>
> Lines 70 to 75:
> ```rms
> create_terrain FOREST {
>   base_terrain DIRT3
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 0
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition. The number is my choice; change it as you like.

Instead of lines 70 to 75:
```rms
create_terrain FOREST {
  base_terrain DIRT3
  land_percent 100
  number_of_clumps 9320
  spacing_to_other_terrain_types 0
  set_avoid_player_start_areas 12
}
```

---

### 556

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: 48 hills instead of 24.
>
> The script has 12,470 characters in 614 lines. What stands where:
> 2-48 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 49-67 <LAND_GENERATION>: 2 blocks, 0 `if`
> 68-76 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   69-75 create_elevation 1
> 77-122 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 123-614 <OBJECTS_GENERATION>: 24 blocks, 16 `if`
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
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 24 and is now 48. `number_of_tiles` stays and is divided among them, so each hill is smaller now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

Instead of lines 69 to 75:
```rms
create_elevation 1
{
  base_terrain GROUND
  number_of_tiles 2500
  number_of_clumps 48
  set_scale_by_groups
}
```

---

### 557

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `BASE_FOREST` from 12 to 14 percent.
>
> The script has 31,375 characters in 1,258 lines. What stands where:
> 1-76 before the first section: 0 blocks, 2 `if`
> 77-93 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 94-296 <LAND_GENERATION>: 6 blocks, 4 `if`
> 297-306 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 307-310 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 311-491 <TERRAIN_GENERATION>: 18 blocks, 0 `if`
>   312-316 dice: 3 chances
>   318-329 create_terrain SHALLOWS_SWAMP
>   331-339 create_terrain BASE_FOREST
>   341-348 create_terrain PLACEHOLDER_TERRAIN_A
>   350-358 create_terrain GRAVEYARD_TERRAIN
>   360-368 create_terrain GRAVEYARD_TERRAIN
>   370-378 create_terrain GRAVEYARD_TERRAIN
>   380-388 create_terrain GRAVEYARD_TERRAIN
>   390-397 create_terrain BASE_TERRAIN
>   399-405 create_terrain BASE_TERRAIN
>   407-413 create_terrain BASE_TERRAIN
>   415-421 create_terrain BASE_TERRAIN
>   423-431 create_terrain BASE_BLEND_A
>   433-441 create_terrain BASE_BLEND_E
>   443-452 create_terrain BASE_BLEND_B
>   454-462 create_terrain BASE_BLEND_C
>   464-472 create_terrain BASE_BLEND_D
>   474-481 create_terrain SHALLOWS_YELLOW
>   483-490 create_terrain BASE_BLEND_E
> 492-1258 <OBJECTS_GENERATION>: 40 blocks, 6 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_SPACING = 12, RELIC_TYPE_SCATTER, STRAGGLER_CAA_A = 7001, STRAGGLER_GROUPS = 12, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, PREDATOR_SPACING = 12, PREDATOR_GROUPS = 8, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 4, GAME_CHICKEN.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 1010 (GOLD), 1020 (STONE), 8000 (HERO_SHRINE), 8001 (GRAVE), 8002 (SKELETON), 8003 (STATUE_CIVILISATION), 8004 (TREE_DEAD), 8005 (TREE_REEDS), 8006 (PLACEHOLDER_HYBRID_TILE), 8007 (PLANT_DEAD), 8008 (BROKEN_CART).
>
> Lines 331 to 339:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 12
>     number_of_clumps 16
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 4
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 12 and is now 14. It is a share of the whole map, divided among the clumps, and only ground of `BASE_TERRAIN` can become wood.

Instead of lines 331 to 339:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 14
    number_of_clumps 16
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 4
  }
```

---

### 558

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 21 percent of the map, not 30.
>
> The script has 18,439 characters in 866 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-69 <LAND_GENERATION>: 1 blocks, 0 `if`
>   8 base_terrain GRASS
>   10-21 create_player_lands
>   22-67 dice: 2 chances
> 70-186 <TERRAIN_GENERATION>: 6 blocks, 1 `if`
> 187-866 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 10 to 21:
> ```rms
> create_player_lands
> {
>   terrain_type  GRASS
>   land_percent                     30
>   right_border                     4
>   left_border                      4
>   top_border                       4
>   bottom_border                    4
>   base_size                        15
>   border_fuzziness                 15
>   clumping_factor                  15
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 30 and is now 21. That is for all players together: with eight, each has an eighth of it.

Instead of lines 10 to 21:
```rms
create_player_lands
{
  terrain_type  GRASS
  land_percent                     21
  right_border                     4
  left_border                      4
  top_border                       4
  bottom_border                    4
  base_size                        15
  border_fuzziness                 15
  clumping_factor                  15
}
```

---

### 559

> **They ask:** On full servers there is too little stone for everyone. A little less gold for every player.
>
> > *[Map of 12,047 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object STONE`:** `set_scaling_to_player_number` multiplies `number_of_groups`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much. The number is my choice; change it as you like.
- **`create_object GOLD`:** `number_of_objects` was 7 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

**1.** This goes out:

```rms
create_object STONE
{
  number_of_objects 3
  number_of_groups 10
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 8
  terrain_to_place_on DESERT
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_objects 3
  number_of_groups 10
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 8
  terrain_to_place_on DESERT
  set_scaling_to_player_number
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
  number_of_objects          5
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

All else stays as it was. I have read it, not played it.

---

### 560

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `BASE_FOREST` should stand in 12 pieces, not 24.
>
> The script has 173,678 characters in 6,024 lines. What stands where:
> 1-1901 before the first section: 0 blocks, 75 `if`
> 1902-2188 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2189-2257 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2258-2317 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2318-2761 <TERRAIN_GENERATION>: 43 blocks, 2 `if`
>   ... more ...
>   2364-2370 create_terrain BASE_TERRAIN
>   2372-2395 create_terrain WATER_TERRAIN
>   2397 if COLLAPSE
>     2398-2404 create_terrain WATER_TERRAIN_BLEND
>     2406-2412 create_terrain WATER_TERRAIN_BLEND
>     2414-2420 create_terrain WATER_TERRAIN_BLEND
>     2422-2428 create_terrain WATER_TERRAIN_BLEND
>     2430-2436 create_terrain WATER_TERRAIN_BLEND
>     2438-2444 create_terrain WATER_TERRAIN_BLEND
>     2446-2452 create_terrain WATER_TERRAIN_BLEND
>     2454-2460 create_terrain WATER_TERRAIN_BLEND
>     2462-2468 create_terrain WATER_TERRAIN_BLEND
>     2470-2476 create_terrain WATER_TERRAIN_BLEND
>     2478-2484 create_terrain WATER_TERRAIN_BLEND
>     2486-2492 create_terrain WATER_TERRAIN_BLEND
>     2494-2500 create_terrain WATER_TERRAIN_BLEND
>     2502-2508 create_terrain WATER_TERRAIN_BLEND
>     2510-2516 create_terrain WATER_TERRAIN_BLEND
>     2518-2524 create_terrain WATER_TERRAIN_BLEND
>   2525 endif of COLLAPSE
>   2527 if KING_OT_HILL
>     2528-2549 create_terrain KOTH_TERRAIN
>     2551-2564 create_terrain ROCK_TERRAIN
>     2566-2578 create_terrain MIDDLE_FOREST
>     2580-2587 if LUDIKRIS_MAP: MIDDLE_FOREST
>     2589-2595 create_terrain KOTH_TERRAIN
>   2596 endif of KING_OT_HILL
>   2598-2606 create_terrain BASE_FOREST
>   2608-2615 create_terrain BASE_FOREST_BLEND_A
>   2617-2624 create_terrain BASE_FOREST_BLEND_B
>   2626-2634 create_terrain POND_TERRAIN
>   2636-2642 create_terrain BASE_FOREST_VARIATION_A
>   2644-2650 create_terrain BASE_FOREST_VARIATION_B
>   2652-2659 create_terrain BASE_FOREST_BLEND_A
>   2661-2668 create_terrain BASE_FOREST_BLEND_B
>   2670-2677 create_terrain BASE_BLEND_A
>   2679-2686 create_terrain BASE_BLEND_B
>   2688-2697 create_terrain BASE_BLEND_C
>   2699-2706 create_terrain BASE_BLEND_D
>   2708-2715 create_terrain FISH_TERRAIN_BLEND_A
>   2717-2724 create_terrain FISH_TERRAIN_BLEND_B
>   2726-2733 create_terrain FISH_TERRAIN_BLEND_C
>   2735-2742 create_terrain FISH_TERRAIN_BLEND_D
>   2744-2751 create_terrain MIDDLE_BLEND_A
>   2753-2760 create_terrain MIDDLE_BLEND_B
> 2762-2772 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2773-6024 <OBJECTS_GENERATION>: 119 blocks, 42 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, LAZY_FEMALE = 851, LAZY_MALE = 1285.
>
> Actor areas that are taken: 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (PH_LAND_ON), 101 (RELIC).
>
> Lines 2598 to 2606:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 16
>     number_of_clumps 24
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 4
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 24 and is now 12. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 2598 to 2606:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 16
    number_of_clumps 12
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 4
  }
```

---

### 561

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Set the circle of the players to 36 percent.
>
> The script has 19,145 characters in 938 lines. What stands where:
> 1-5 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 6-19 <LAND_GENERATION>: 1 blocks, 0 `if`
>   7 base_terrain LEAVES
>   8-18 create_player_lands
> 20-938 <OBJECTS_GENERATION>: 91 blocks, 1 `if`
>
> Names that exist: REED_TREE = 1350.
>
> Lines 8 to 18:
> ```rms
> create_player_lands
> {
>     terrain_type LEAVES
>     number_of_tiles 0
>     left_border 5
>     right_border 5
>     top_border 5
>     bottom_border 5
>   base_size 10
>   circle_radius 40 0
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `circle_radius` was 40 and is now 36: percent of the map's width, from the middle to each player. So they stand closer together, and fighting begins sooner.

Instead of lines 8 to 18:
```rms
create_player_lands
{
    terrain_type LEAVES
    number_of_tiles 0
    left_border 5
    right_border 5
    top_border 5
    bottom_border 5
  base_size 10
  circle_radius 36 0
}
```

---

### 562

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Each pile of this gold should hold 100 more. Each pile of this stone should hold 200 more.
>
> The script has 21,963 characters in 1,014 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-266 <LAND_GENERATION>: 3 blocks, 4 `if`
> 267-408 <TERRAIN_GENERATION>: 2 blocks, 3 `if`
> 409-1014 <OBJECTS_GENERATION>: 26 blocks, 8 `if`
>   413-419 create_object TOWN_CENTER for every player
>   421-426 create_object VILLAGER for every player
>   428-434 create_object SCOUT for every player
>   436-441 create_object RELIC
>   445-468 if REGICIDE: VILLAGER, KING, CASTLE
>   472-482 create_object FORAGE for every player
>   486-498 create_object GOLD for every player
>   502-514 create_object STONE for every player
>   517-557 if TROPICAL_MAP / else: TURKEY, SHEEP
>   559-569 create_object DEER for every player
>   571-579 create_object BOAR for every player
>   581-588 create_object BOAR for every player
>   590 if DESERT_MAP
>     591-599 create_object PALMTREE for every player
>     600-608 create_object PALMTREE for every player
>   609 elseif ALPINE_MAP
>     610-618 create_object PINETREE for every player
>     619-627 create_object PINETREE for every player
>   628 elseif ASIAN_MAP
>     629-637 create_object BAMBOO_TREE for every player
>     638-646 create_object PINETREE for every player
>   647 elseif TROPICAL_MAP
>     648-656 create_object PALMTREE for every player
>     657-665 create_object OAKTREE for every player
>   666 else
>     667-675 create_object OAKTREE for every player
>     676-684 create_object OAKTREE for every player
>   685 endif of DESERT_MAP
>   687-691 create_object HAWK
>   693-745 if DESERT_MAP / ALPINE_MAP / else: DORADO, SNAPPER, SALMON, TUNA
>   747-753 create_object SHORE_FISH
>   755-763 create_object MARLIN1
>   765-774 create_object MARLIN2
>   779-787 create_object GOLD
>   789-796 create_object STONE
>   799-829 if MEDIUM_MAP: GOLD, STONE
>   832-872 if LARGE_MAP: GOLD, STONE
>   875-925 if HUGE_MAP: GOLD, STONE
>   928-978 if GIGANTIC_MAP: GOLD, STONE
>   982-1014 if DESERT_MAP / ALPINE_MAP / TROPICAL_MAP / else: PALMTREE, PINETREE, OAKTREE
>
> Names that exist: TROPICAL_MAP, ALPINE_MAP, DESERT_MAP.
>
> Lines 486 to 498:
> ```rms
> create_object GOLD
> {
>   number_of_groups           2
>   number_of_objects          7
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    12
>   max_distance_to_players    28
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
> ```
>
> Lines 502 to 514:
> ```rms
> create_object STONE
> {
>   number_of_groups           2
>   number_of_objects          5
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    14
>   max_distance_to_players    30
>   min_distance_group_placement  7
>   max_distance_to_other_zones  4
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object GOLD`:** `resource_delta 100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.
- **`create_object STONE`:** `resource_delta 200` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

Instead of lines 486 to 498:
```rms
create_object GOLD
{
  number_of_groups           2
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    12
  max_distance_to_players    28
  min_distance_group_placement  7
  max_distance_to_other_zones  7
  resource_delta 100
}
```

Instead of lines 502 to 514:
```rms
create_object STONE
{
  number_of_groups           2
  number_of_objects          5
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    14
  max_distance_to_players    30
  min_distance_group_placement  7
  max_distance_to_other_zones  4
  resource_delta 200
}
```

---

### 563

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the boars farther from the towns.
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
> Lines 586 to 595:
> ```rms
> create_object BOAR
> {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 1
>   min_distance_to_players 16
>   max_distance_to_players 19
>   set_circular_placement
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 16 to 19 tiles and is now 22 to 25. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 586 to 595:
```rms
create_object BOAR
{
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 1
  min_distance_to_players 22
  max_distance_to_players 25
  set_circular_placement
}
```

---

### 564

> **They ask:** Bring the deer nearer to the towns.
>
> > *[Map of 5,827 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 13 to 18 tiles and is now 9 to 14. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

This goes out:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 13
max_distance_to_players 18
max_distance_to_other_zones 3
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
min_distance_to_players 9
max_distance_to_players 14
max_distance_to_other_zones 3
}
```

All else stays as it was. I have read it, not played it.

---

### 565

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The relics lie too near the towns. Push them out.
>
> The script has 41,239 characters in 825 lines. What stands where:
> 1-59 before the first section: 0 blocks, 2 `if`
> 60-88 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 89-190 <LAND_GENERATION>: 10 blocks, 0 `if`
> 191-210 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 211-324 <TERRAIN_GENERATION>: 11 blocks, 1 `if`
> 325-433 <CONNECTION_GENERATION>: 8 blocks, 0 `if`
> 434-825 <OBJECTS_GENERATION>: 30 blocks, 1 `if`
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
>   663-672 create_object RELIC
>   674-685 create_object HERDABLE_A
>   686-697 create_object HERDABLE_B
>   699-710 create_object HUNTABLE
>   712-723 create_object LURABLE_A
>   724-735 create_object LURABLE_B
>   737-743 create_object PREDATOR_A
>   744-750 create_object PREDATOR_B
>   752 if INFINITE_RESOURCES
>   753 else
>     754-770 create_object TEMPOBJECT
>     771-788 create_object STONE
>     789-806 create_object GOLD
>     807-824 create_object KERICEK
>   825 endif of INFINITE_RESOURCES
>
> Names that exist: CASTLE_RUINS = 1837, MARKET_STALL = 2284, GOODS = 1321, T_WORKSHOP = 1647, TEMP_TERRAIN = 128, TEMPOBJECT = 278, LENGTH = 80, PH_EXTENDEDSEASONS, PH_AUTUMN_B, PH_ASIAN_B, PH_ASIAN, PH_TROPHICALEAST, PH_TROPHICALSOUTH_B, PH_TROPHICALSOUTH, PH_FROZEN, PH_AUTUMN.
>
> Actor areas that are taken: 99 (WALL), 9999 (CASTLE_RUINS), 700 (T_WORKSHOP), 5000 (SIEGE_WORKSHOP), 5002 (MARKET_STALL), 660 (HOUSE_F), 666 (RUBBLE_1_X_1), 777 (RUBBLE_2_X_2), 888 (CRATER), 6000 (TEMPOBJECT).
>
> Lines 663 to 672:
> ```rms
> create_object RELIC
> {
>   number_of_objects           2      /* Number of RELIC per-player */
>   set_scaling_to_player_number          /* Scales number of RELIC by player count */
>   min_distance_to_players       8      /* Minimum distance of RELIC generation from land origin */
>   min_distance_to_map_edge   (LENGTH / 4)    /* Limiting distance to map edge - Scaled for mapsize */
>   temp_min_distance_group_placement   8      /* Avoid placement of this create_object type within 8 tiles */
>   enable_tile_shuffling              /* Increases randomness of object positions */
>   avoid_forest_zone           2      /* Avoid FOREST tile to prevent trapped RELIC */
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `min_distance_to_players` was 8 and is now 23. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play. The number is my choice; change it as you like.

Instead of lines 663 to 672:
```rms
create_object RELIC
{
  number_of_objects           2      /* Number of RELIC per-player */
  set_scaling_to_player_number          /* Scales number of RELIC by player count */
  min_distance_to_players       23      /* Minimum distance of RELIC generation from land origin */
  min_distance_to_map_edge   (LENGTH / 4)    /* Limiting distance to map edge - Scaled for mapsize */
  temp_min_distance_group_placement   8      /* Avoid placement of this create_object type within 8 tiles */
  enable_tile_shuffling              /* Increases randomness of object positions */
  avoid_forest_zone           2      /* Avoid FOREST tile to prevent trapped RELIC */
}
```

---

### 566

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little land of their own.
>
> The script has 41,977 characters in 1,424 lines. What stands where:
> 1-666 before the first section: 0 blocks, 44 `if`
> 667-702 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 703-836 <LAND_GENERATION>: 14 blocks, 0 `if`
>   706 base_terrain WATER
>   708 if SINGLE_PLAYER_VERSION
>     711-718 create_land
>     720-727 create_land
>     728-735 create_land
>     736-743 create_land
>     744-751 create_land
>     752-759 create_land
>     760-767 create_land
>     768-775 create_land
>   777 else
>     780-786 create_player_lands
>   788 endif of SINGLE_PLAYER_VERSION
>   791-798 create_land
>   800-807 create_land
>   809-816 create_land
>   818-825 create_land
>   827-834 create_land
> 837-841 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 842-996 <TERRAIN_GENERATION>: 16 blocks, 1 `if`
> 997-1068 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 1069-1424 <OBJECTS_GENERATION>: 24 blocks, 2 `if`
>
> Names that exist: BEACH_ICY = 37, DEEP_FISH_TYPE = 451, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_IS_COW, SHEEP_TYPE = 594, BERRY_TYPE = 59, SAVANNAH_ANIMALS, TROPICAL_ANIMALS, ASIAN_JUNGLE, TEMPERATE_JUNGLE, JUNGLE_ANIMALS.
>
> Actor areas that are taken: 101 (BERRY_TYPE), 102 (GOLD), 103 (GOLD), 104 (GOLD), 105 (STONE), 106 (STONE).
>
> Lines 780 to 786:
> ```rms
> create_player_lands {
>   terrain_type DEEP_WATER
>   land_percent 20
>   base_size 8
>   set_zone_randomly
>   other_zone_avoidance_distance 2
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 20 and is now 30. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

Instead of lines 780 to 786:
```rms
create_player_lands {
  terrain_type DEEP_WATER
  land_percent 30
  base_size 8
  set_zone_randomly
  other_zone_avoidance_distance 2
}
```

---

### 567

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The boars should lie 19 to 25 tiles from the town.
>
> The script has 18,989 characters in 857 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-148 <LAND_GENERATION>: 2 blocks, 3 `if`
> 149-190 <TERRAIN_GENERATION>: 0 blocks, 1 `if`
> 191-837 <OBJECTS_GENERATION>: 30 blocks, 16 `if`
>   ... more ...
>   287-304 dice: 2 chances
>   306-312 create_object SHORE_FISH
>   313-319 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   321-339 create_object DORADO
>   340-358 create_object TUNA
>   359-377 create_object SNAPPER
>   378-419 dice: 2 chances
>   421-427 create_object SHORE_FISH
>   428-433 create_object RELIC
>   434-437 dice: AMERICANSTYLE, EUROPEANSTYLE
>   439-447 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   449-451 if SPLITNOMAD / STANDARD_RESOURCES
>   453-468 if DEATH_MATCH / else
>   470-472 if SPLITNOMAD / STANDARD_RESOURCES
>   474-497 if DEATH_MATCH / else
>   499-501 if SPLITNOMAD / STANDARD_RESOURCES
>   503-517 if DEATH_MATCH / else
>   519-521 if SPLITNOMAD / STANDARD_RESOURCES
>   523-537 if DEATH_MATCH / else
>   539-541 if SPLITNOMAD / STANDARD_RESOURCES
>   543-555 if DEATH_MATCH / else
>   557-559 if SPLITNOMAD / STANDARD_RESOURCES
>   561-566 create_object SCOUT for every player
>   569-579 create_object FORAGE for every player
>   580-592 if LARGE_MAP: FORAGE
>   594-606 if HUGE_MAP: FORAGE
>   608-620 if GIGANTIC_MAP: FORAGE
>   625-635 create_object GOLD
>   637-647 create_object STONE
>   649-659 create_object GOLD
>   661-671 create_object GOLD
>   674-685 create_object GOLD for every player
>   688-699 create_object GOLD for every player
>   702-714 create_object GOLD for every player
>   717-728 create_object STONE for every player
>   731-743 create_object STONE for every player
>   746-756 create_object FORAGE for every player
>   759-767 create_object SHEEP for every player
>   770-779 create_object SHEEP for every player
>   782-792 create_object DEER for every player
>   795-802 create_object BOAR for every player
>   805 #define PINE__
>   807-814 create_object PINETREE
>   817-825 create_object PINE_FOREST_TREE for every player
>   826-834 create_object PINE_FOREST_TREE for every player
> 838-857 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 795 to 802:
> ```rms
> create_object BOAR
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    16
>   max_distance_to_players    22
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 16 to 22 tiles and is now 19 to 25. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 795 to 802:
```rms
create_object BOAR
{
  number_of_objects          2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    19
  max_distance_to_players    25
}
```

---

### 568

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Fewer cliffs, please.
>
> The script has 19,405 characters in 928 lines. What stands where:
> 5-15 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 16-78 <LAND_GENERATION>: 2 blocks, 0 `if`
> 79-303 <TERRAIN_GENERATION>: 7 blocks, 5 `if`
> 304-320 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 321-329 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>   323 min_number_of_cliffs 5
>   324 max_number_of_cliffs 8
>   325 min_length_of_cliff 4
>   326 max_length_of_cliff 10
>   327 cliff_curliness 10
>   328 min_distance_cliffs 3
> 330-893 <OBJECTS_GENERATION>: 22 blocks, 18 `if`
> 894-928 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: ALPINE_MAP, ASIAN_MAP.
>
> Lines 323 to 324:
> ```rms
> min_number_of_cliffs 5
> max_number_of_cliffs 8
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Now there are 3 to 6. The second number is 7 on purpose: **the greatest number is never reached**, so one writes one more than one wants. Cliffs do not grow with the map. The number is my choice; change it as you like.

Instead of lines 323 to 324:
```rms
min_number_of_cliffs 3
max_number_of_cliffs 7
```

---

### 569

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The woods are too thick. Look at `PALM_DESERT`.
>
> The script has 18,208 characters in 909 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-64 <LAND_GENERATION>: 3 blocks, 0 `if`
> 65-73 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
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

**Vitruvius:** `land_percent` was 3 and is now 1. It is a share of the whole map, divided among the clumps, and only ground of `GRASS3` can become wood. The number is my choice; change it as you like.

Instead of lines 173 to 180:
```rms
create_terrain PALM_DESERT {
  base_terrain GRASS3
  land_percent 1
  number_of_clumps 6
  clumping_factor 100
  set_scale_by_groups
  spacing_to_other_terrain_types 2
}
```

---

### 570

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: More hills, but the same ground for all of them together.
>
> The script has 15,638 characters in 769 lines. What stands where:
> 2-9 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 10-31 <LAND_GENERATION>: 2 blocks, 0 `if`
> 32-41 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   33-40 create_elevation 7
> 42-98 <TERRAIN_GENERATION>: 5 blocks, 1 `if`
> 99-769 <OBJECTS_GENERATION>: 25 blocks, 28 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 33 to 40:
> ```rms
> create_elevation 7
> {
>   base_terrain ROCKS
>   number_of_tiles 99999
>   number_of_clumps 24
>   set_scale_by_size
>   spacing 2
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 24 and is now 48. `number_of_tiles` stays and is divided among them, so each hill is smaller now. The number is my choice; change it as you like.

Instead of lines 33 to 40:
```rms
create_elevation 7
{
  base_terrain ROCKS
  number_of_tiles 99999
  number_of_clumps 48
  set_scale_by_size
  spacing 2
}
```

---

### 571

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 10 to 22 tiles from the town.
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
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 14 to 26 tiles and is now 10 to 22. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 342 to 351:
```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 22
}
```

---

[Next page](tune_v1_27.md)
