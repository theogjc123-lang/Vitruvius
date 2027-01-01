# For the next class: small wishes about a real map, number by number, page 3 of 30

### 42

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The woods are too thick. Look at `PINE_FOREST`.
>
> The script has 19,820 characters in 972 lines. What stands where:
> 2-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-159 <LAND_GENERATION>: 6 blocks, 0 `if`
> 160-265 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
>   162-170 create_terrain PINE_FOREST
>   172-185 create_terrain GRASS2
>   187-200 create_terrain DIRT3
>   202-208 create_terrain MED_WATER
>   210-216 create_terrain DEEP_WATER
>   218-224 create_terrain MED_WATER
>   226-232 create_terrain DEEP_WATER
>   234-240 create_terrain MED_WATER
>   242-248 create_terrain DEEP_WATER
>   250-256 create_terrain MED_WATER
>   258-264 create_terrain DEEP_WATER
> 266-282 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 283-972 <OBJECTS_GENERATION>: 27 blocks, 28 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 162 to 170:
> ```rms
> create_terrain PINE_FOREST
> {
>      base_terrain GRASS
>      spacing_to_other_terrain_types 5
>      land_percent 18
>      number_of_clumps 32
>      set_scale_by_groups
>      set_avoid_player_start_areas
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 18 and is now 16. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood. The number is my choice; change it as you like.

Instead of lines 162 to 170:
```rms
create_terrain PINE_FOREST
{
     base_terrain GRASS
     spacing_to_other_terrain_types 5
     land_percent 16
     number_of_clumps 32
     set_scale_by_groups
     set_avoid_player_start_areas
}
```

---

### 43

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the berry bushes nearer to the towns.
>
> The script has 14,625 characters in 697 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-23 <LAND_GENERATION>: 1 blocks, 0 `if`
> 24-117 <TERRAIN_GENERATION>: 10 blocks, 0 `if`
> 118-630 <OBJECTS_GENERATION>: 25 blocks, 16 `if`
>   122-128 create_object TOWN_CENTER for every player
>   130-135 create_object VILLAGER for every player
>   137-143 create_object SCOUT for every player
>   145-150 create_object RELIC
>   154-177 if REGICIDE: VILLAGER, KING, CASTLE
>   181-192 create_object FORAGE for every player
>   196-207 create_object GOLD for every player
>   211-222 create_object GOLD for every player
>   226-237 create_object GOLD for every player
>   241-252 create_object STONE for every player
>   256-267 create_object STONE for every player
>   271-280 create_object TURKEY for every player
>   282-291 create_object TURKEY for every player
>   293-303 create_object DEER for every player
>   305-313 create_object JAVELINA for every player
>   315-322 create_object JAVELINA for every player
>   324-331 create_object JAGUAR for every player
>   335-347 if LARGE_MAP: FORAGE
>   349-361 if HUGE_MAP: FORAGE
>   363-375 if GIGANTIC_MAP: FORAGE
>   379-390 if TINY_MAP: GOLD
>   392-403 if SMALL_MAP: GOLD
>   405-417 if MEDIUM_MAP: GOLD
>   419-431 if LARGE_MAP: GOLD
>   433-445 if HUGE_MAP: GOLD
>   447-459 if GIGANTIC_MAP: GOLD
>   463-475 if TINY_MAP: STONE
>   477-489 if SMALL_MAP: STONE
>   491-503 if MEDIUM_MAP: STONE
>   505-517 if LARGE_MAP: STONE
>   519-531 if HUGE_MAP: STONE
>   533-545 if GIGANTIC_MAP: STONE
>   547-555 create_object PALMTREE for every player
>   556-564 create_object PALMTREE for every player
>   566-570 create_object MACAW
>   572-587 create_object JAGUAR
>   589-598 create_object JAVELINA for every player
>   600-606 create_object PALMTREE
>   608-612 create_object PLANTS
>   614-620 create_object JUNGLETREE
>   622-627 create_object SHORE_FISH
> 631-640 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 641-650 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 651-697 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
>
> Lines 181 to 192:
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
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 10 to 12 tiles and is now 7 to 9. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 181 to 192:
```rms
create_object FORAGE
{
  number_of_groups           2
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    7
  max_distance_to_players    9
  min_distance_group_placement  6
}
```

---

### 44

> **They ask:** Set the wolves from 3 to 5.
>
> > *[Map of 5,565 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_groups` was 3 and is now 5. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object WOLF
{
number_of_groups 3
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 15
min_distance_to_players 40
}
```

and this comes in:

```rms
create_object WOLF
{
number_of_groups 5
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 15
min_distance_to_players 40
}
```

All else stays as it was. I have read it, not played it.

---

### 45

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Fewer berry bushes for every player.
>
> The script has 15,455 characters in 660 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-13 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 14-42 <LAND_GENERATION>: 2 blocks, 0 `if`
> 43-120 <TERRAIN_GENERATION>: 17 blocks, 0 `if`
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

**Vitruvius:** `number_of_objects` was 6 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 295 to 307:
```rms
create_object FORAGE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 3
  max_distance_to_other_zones 5
}
```

---

### 46

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make these stone piles richer, but not more of them.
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

**Vitruvius:** `resource_delta 300` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it. The number is my choice; change it as you like.

Instead of lines 597 to 608:
```rms
create_object STONE
{
  number_of_objects          5
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    14
  min_distance_group_placement  7
  max_distance_to_other_zones  7
  resource_delta 300
}
```

---

### 47

> **They ask:** Fewer hills, but the same ground for all of them together.
>
> > *[Map of 5,372 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_clumps` was 10 and is now 5. `number_of_tiles` stays and is divided among them, so each hill is broader now. The number is my choice; change it as you like.

This goes out:

```rms
create_elevation 4
{
base_terrain GRASS
number_of_clumps 10
number_of_tiles 1000
set_scale_by_groups
set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 4
{
base_terrain GRASS
number_of_clumps 5
number_of_tiles 1000
set_scale_by_groups
set_scale_by_size
}
```

All else stays as it was. I have read it, not played it.

---

### 48

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The boars should lie 9 to 15 tiles from the town.
>
> The script has 30,736 characters in 1,544 lines. What stands where:
> 1-17 before the first section: 0 blocks, 2 `if`
> 18-79 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 80-1058 <LAND_GENERATION>: 38 blocks, 2 `if`
> 1059-1080 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1081-1155 <TERRAIN_GENERATION>: 9 blocks, 0 `if`
> 1156-1198 <CONNECTION_GENERATION>: 0 blocks, 2 `if`
> 1199-1544 <OBJECTS_GENERATION>: 24 blocks, 5 `if`
>     1201 #const SEA_TOWER 785
>     1202 #const JUNK_SHIP 15
>     1203 #const PERCH_FISH 53
>     1204 #const OUTLAW 158
>     1205 #const ICE_PATCH 728
>     1206 #const FLAT_BOAT 438
>     1209 #const REED_TREE 1350
>     1210-1219 if DE_AVAILABLE: REED_TREE
>     1221-1234 if DE_AVAILABLE / else: DLC_COW, TOWN_CENTER
>     1236-1244 create_object SEA_TOWER for every player
>     1246-1252 create_object VILLAGER for every player
>     1255-1260 create_object ABGAL for every player
>     1263-1269 create_object RELIC for every player
>     1272-1280 if REGICIDE: KING
>     1283 if DE_AVAILABLE
>       1284-1293 create_object FORAGE for every player
>       1294-1303 create_object GOLD for every player
>       1304-1313 create_object STONE for every player
>       1314-1324 create_object OAKTREE for every player
>     1325 elseif UP_EXTENSION
>       1326-1334 create_object FORAGE for every player
>       1335-1343 create_object GOLD for every player
>       1344-1352 create_object STONE for every player
>     1353 else
>       1354-1364 create_object FORAGE for every player
>       1365-1378 create_object GOLD for every player
>       1379-1390 create_object STONE for every player
>     1391 endif of DE_AVAILABLE
>     1394-1403 create_object SHEEP for every player
>     1406-1414 create_object BOAR for every player
>     1418-1424 create_object DORADO
>     1425-1431 create_object MARLIN1
>     1434-1439 create_object MAP_REVEALER for every player
>     1440 #const ROCK_KOTH 40
>     1441-1446 create_object MAP_REVEALER for every player
>     1447-1458 create_object GOLD
>     1459-1469 if NO_CENTER / else: OUTLAW
>     1472-1476 create_object MACAW
>     1480-1492 create_object SEA_ROCKS_1
>     1494-1506 create_object SEA_ROCKS_2
>     1508-1544 if DE_AVAILABLE / else: SEA_ROCKS_2, SEA_ROCKS_1, SHIPWRECK, SHIPWRECK2
>   1544 endif of DE_AVAILABLE
>
> Names that exist: ROCK_KOTH = 40, REED_TREE = 1350, FLAT_BOAT = 438, ICE_PATCH = 728, OUTLAW = 158, PERCH_FISH = 53, JUNK_SHIP = 15, SEA_TOWER = 785, DLC_WETBEACH = 107, NO_CENTER, 2v2v2v2, 4v4, 2v2v2, 3v3, 12%_H, 12%_G.
>
> Lines 1406 to 1414:
> ```rms
> create_object BOAR
> {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 12
>   set_circular_placement
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 6 to 12 tiles and is now 9 to 15. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 1406 to 1414:
```rms
create_object BOAR
{
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 15
  set_circular_placement
}
```

---

### 49

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills should rise at most 2 steps, not 5.
>
> The script has 28,836 characters in 1,029 lines. What stands where:
> 1-149 before the first section: 0 blocks, 2 `if`
> 150-184 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 185-227 <LAND_GENERATION>: 1 blocks, 0 `if`
> 228-237 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   229-236 create_elevation 5
> 238-241 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 242-729 <TERRAIN_GENERATION>: 86 blocks, 5 `if`
> 730-1029 <OBJECTS_GENERATION>: 2 blocks, 15 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_EDGE_DISTANCE = 2, RELIC_SPACING = 24, RELIC_DISTANCE = 24, RELIC_TYPE_PLAYER, STRAGGLER_GROUPS = 16, SALTWATER_COUNT = 0, FRESHWATER_ZONE_DISTANCE = 5, FRESHWATER_SPACING = 7, FRESHWATER_HYBRID_PLACEMENT, NERITIC_SPACING = 10, HUNTABLE_SMALL_NEUTRAL_GROUPS = 1024, HUNTABLE_NEUTRAL_GROUPS = 1024, FURBEARER_GROUPS = 1.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 1140 (HUNTABLE_SMALL_A).
>
> Lines 229 to 236:
> ```rms
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     number_of_tiles (1024 * MAPSCALE_AREA)
>     number_of_clumps (16 * MAPSCALE_AREA)
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 5 and is now 2.

Instead of lines 229 to 236:
```rms
  create_elevation 2
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    number_of_tiles (1024 * MAPSCALE_AREA)
    number_of_clumps (16 * MAPSCALE_AREA)
  }
```

---

### 50

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make these stone piles richer, but not more of them.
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

**Vitruvius:** `resource_delta 300` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it. The number is my choice; change it as you like.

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
  min_distance_to_players    14
  max_distance_to_players    18
  min_distance_group_placement  7
  max_distance_to_other_zones  7
  resource_delta 300
}
```

---

### 51

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the deer nearer to the towns.
>
> The script has 10,791 characters in 555 lines. What stands where:
> 1-7 before the first section: 0 blocks, 0 `if`
> 8-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-22 <LAND_GENERATION>: 1 blocks, 0 `if`
> 23-62 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 63-547 <OBJECTS_GENERATION>: 22 blocks, 16 `if`
>   65-70 create_object VILLAGER for every player
>   72-78 create_object SCOUT for every player
>   80-86 create_object HUNTING_WOLF for every player
>   88-93 create_object RELIC
>   98-121 if REGICIDE: VILLAGER, KING, CASTLE
>   123-128 create_object TOWN_CENTER for every player
>   130-137 create_object OAKTREE for every player
>   139-149 create_object DEER for every player
>   151-160 create_object SHEEP for every player
>   162-171 create_object SHEEP for every player
>   173-183 create_object FORAGE for every player
>   187-198 create_object GOLD for every player
>   202-213 create_object GOLD for every player
>   217-229 create_object GOLD for every player
>   233-244 create_object STONE for every player
>   248-260 create_object STONE for every player
>   263-275 if LARGE_MAP: FORAGE
>   277-289 if HUGE_MAP: FORAGE
>   291-303 if GIGANTIC_MAP: FORAGE
>   307-318 if TINY_MAP: GOLD
>   320-331 if SMALL_MAP: GOLD
>   333-345 if MEDIUM_MAP: GOLD
>   347-359 if LARGE_MAP: GOLD
>   361-373 if HUGE_MAP: GOLD
>   375-387 if GIGANTIC_MAP: GOLD
>   391-403 if TINY_MAP: STONE
>   405-417 if SMALL_MAP: STONE
>   419-431 if MEDIUM_MAP: STONE
>   433-445 if LARGE_MAP: STONE
>   447-459 if HUGE_MAP: STONE
>   461-473 if GIGANTIC_MAP: STONE
>   475-479 create_object HAWK
>   481-491 create_object OAKTREE
>   493-503 create_object OAKTREE
>   505-511 create_object SHORE_FISH
>   513-519 create_object SALMON
>   521-529 create_object WOLF for every player
>   531-546 create_object WOLF
> 548-555 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Lines 139 to 149:
> ```rms
> create_object DEER
> {
>   number_of_groups      2
>   number_of_objects      7
>   min_distance_group_placement    10
>   set_place_for_every_player
>   min_distance_to_players    15
>   max_distance_to_players    18
>   set_gaia_object_only
>   min_distance_group_placement    3
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 15 to 18 tiles and is now 11 to 14. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 139 to 149:
```rms
create_object DEER
{
  number_of_groups      2
  number_of_objects      7
  min_distance_group_placement    10
  set_place_for_every_player
  min_distance_to_players    11
  max_distance_to_players    14
  set_gaia_object_only
  min_distance_group_placement    3
}
```

---

### 52

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `BASE_FOREST` from 6 to 4 percent.
>
> The script has 29,291 characters in 963 lines. What stands where:
> 1-83 before the first section: 0 blocks, 2 `if`
> 84-102 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 103-185 <LAND_GENERATION>: 3 blocks, 0 `if`
> 186-222 <ELEVATION_GENERATION>: 4 blocks, 0 `if`
> 223-226 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 227-592 <TERRAIN_GENERATION>: 104 blocks, 0 `if`
>   ... more ...
>   393 create_terrain BASE_TERRAIN
>   394 create_terrain BASE_TERRAIN
>   395 create_terrain BASE_TERRAIN
>   396 create_terrain BASE_TERRAIN
>   397 create_terrain BASE_TERRAIN
>   398 create_terrain BASE_TERRAIN
>   399 create_terrain BASE_TERRAIN
>   400 create_terrain BASE_TERRAIN
>   401 create_terrain BASE_TERRAIN
>   402 create_terrain BASE_TERRAIN
>   403 create_terrain BASE_TERRAIN
>   404 create_terrain BASE_TERRAIN
>   405 create_terrain BASE_TERRAIN
>   406 create_terrain BASE_TERRAIN
>   407 create_terrain BASE_TERRAIN
>   408 create_terrain BASE_TERRAIN
>   409 create_terrain BASE_TERRAIN
>   410 create_terrain BASE_TERRAIN
>   411 create_terrain BASE_TERRAIN
>   412 create_terrain BASE_TERRAIN
>   413 create_terrain BASE_TERRAIN
>   414 create_terrain BASE_TERRAIN
>   416-424 create_terrain BASE_FOREST
>   426-434 create_terrain BASE_FOREST_VARIATION_A
>   436-443 create_terrain BASE_FOREST_VARIATION_B
>   445-450 create_terrain SPAWN_FOREST_VARIATION
>   452-459 create_terrain WATER_SHALLOW
>   461-468 create_terrain WATER_MEDIUM
>   470-477 create_terrain PLACEHOLDER_TERRAIN_A
>   479-486 create_terrain WATER_SHALLOW
>   488 create_terrain WATER_MEDIUM
>   489 create_terrain WATER_MEDIUM
>   490 create_terrain WATER_MEDIUM
>   491 create_terrain WATER_MEDIUM
>   492 create_terrain WATER_MEDIUM
>   493 create_terrain WATER_MEDIUM
>   494 create_terrain WATER_MEDIUM
>   495 create_terrain WATER_MEDIUM
>   497-503 create_terrain WATER_SHALLOW
>   505-511 create_terrain SHALLOWS
>   513-519 create_terrain SHALLOWS
>   521-528 create_terrain BASE_BLEND_A
>   530-537 create_terrain BASE_BLEND_A
>   539-547 create_terrain BASE_BLEND_B
>   549-557 create_terrain BASE_BLEND_B
>   ... more ...
> 593-963 <OBJECTS_GENERATION>: 11 blocks, 6 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_ACTOR_AREA_RADIUS = 2, RELIC_EDGE_DISTANCE = 4, RELIC_CLIFF_DISTANCE = 2, RELIC_FOREST_DISTANCE = 2, RELIC_ZONE_DISTANCE = 4, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, PREDATOR_COUNT = 0, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 5, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 2, HERDABLE_STARTING_COUNT_FOUR.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 1230 (PLACEHOLDER_WATER_TILE), 1500 (RELIC), 8000 (SEA_ROCKS_A), 8001 (PLANT_BUSH).
>
> Lines 416 to 424:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 6
>     number_of_clumps 12
>     set_scale_by_groups
>     set_avoid_player_start_areas 26
>     spacing_to_other_terrain_types 4
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 6 and is now 4. It is a share of the whole map, divided among the clumps, and only ground of `BASE_TERRAIN` can become wood.

Instead of lines 416 to 424:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 4
    number_of_clumps 12
    set_scale_by_groups
    set_avoid_player_start_areas 26
    spacing_to_other_terrain_types 4
  }
```

---

### 53

> **They ask:** I want 11 relics instead of 5.
>
> > *[Map of 7,234 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 5 and is now 11.

This goes out:

```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
number_of_objects 11
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

All else stays as it was. I have read it, not played it.

---

### 54

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 7 to 19 tiles from the town.
>
> The script has 17,216 characters in 874 lines. What stands where:
> 38-42 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 43-74 <LAND_GENERATION>: 2 blocks, 0 `if`
> 75-97 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
> 98-874 <OBJECTS_GENERATION>: 29 blocks, 20 `if`
>   99-105 create_object TOWN_CENTER for every player
>   107-112 create_object VILLAGER for every player
>   114-120 create_object SCOUT for every player
>   121-143 if REGICIDE: VILLAGER, KING, CASTLE
>   145-149 dice: RELICCOOL, RELICFEW, RELICBAD
>   151-181 create_object RELIC
>   182-187 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, WHAT_IS_THAT
>   189-238 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   240-247 create_object BOAR for every player
>   248-260 if DEATH_MATCH / else
>   264-297 create_object FORAGE for every player
>   298-309 if DEATH_MATCH / else
>   313-337 create_object GOLD for every player
>   341-365 create_object GOLD for every player
>   367-391 create_object GOLD for every player
>   392-403 if DEATH_MATCH / else
>   407-431 create_object STONE for every player
>   435-458 create_object STONE for every player
>   463-473 create_object FORAGE for every player
>   475-484 create_object SHEEP for every player
>   486-495 create_object SHEEP for every player
>   497-506 create_object DEER for every player
>   508-517 create_object BOAR for every player
>   521-532 create_object GOLD for every player
>   536-547 create_object GOLD for every player
>   551-562 create_object GOLD for every player
>   566-577 create_object STONE for every player
>   581-592 create_object STONE for every player
>   593-605 if TINY_MAP: GOLD
>   607-618 if SMALL_MAP: GOLD
>   620-632 if MEDIUM_MAP: GOLD
>   634-646 if LARGE_MAP: GOLD
>   648-660 if HUGE_MAP: GOLD
>   662-674 if GIGANTIC_MAP: GOLD
>   676-688 if TINY_MAP: STONE
>   690-702 if SMALL_MAP: STONE
>   704-716 if MEDIUM_MAP: STONE
>   718-730 if LARGE_MAP: STONE
>   732-744 if HUGE_MAP: STONE
>   746-758 if GIGANTIC_MAP: STONE
>   760-772 if LARGE_MAP: FORAGE
>   774-786 if HUGE_MAP: FORAGE
>   788-800 if GIGANTIC_MAP: FORAGE
>   802-810 create_object WOLF for every player
>   812-822 create_object WOLF
>   ... more ...
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD.
>
> Lines 497 to 506:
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

**Vitruvius:** The ring was 10 to 22 tiles and is now 7 to 19. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 497 to 506:
```rms
create_object DEER
{
number_of_objects 4
number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 19
}
```

---

### 55

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little wood. Look at `PINE_FOREST`.
>
> The script has 14,719 characters in 721 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-30 <LAND_GENERATION>: 2 blocks, 0 `if`
> 31-37 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 38-70 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
>   39-47 create_terrain PINE_FOREST
>   48-54 create_terrain GRASS
>   55-61 create_terrain WATER
>   62-67 create_terrain MED_WATER
>   67 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 71-721 <OBJECTS_GENERATION>: 23 blocks, 28 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 39 to 47:
> ```rms
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS3
>   land_percent 12
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 12 and is now 18. It is a share of the whole map, divided among the clumps, and only ground of `GRASS3` can become wood. The number is my choice; change it as you like.

Instead of lines 39 to 47:
```rms
create_terrain PINE_FOREST
{
  base_terrain GRASS3
  land_percent 18
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

---

### 56

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `FOREST_A` 15 tiles away from the middle of the towns.
>
> The script has 28,675 characters in 1,043 lines. What stands where:
> 1-242 before the first section: 0 blocks, 0 `if`
> 243-248 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 249-337 <LAND_GENERATION>: 6 blocks, 3 `if`
> 338-356 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 357-449 <TERRAIN_GENERATION>: 12 blocks, 1 `if`
>   360-365 if AUTMUMN_BIOME / JUNGLE_BIOME / MUD_BIOME / ARID_BIOME / SNOW_BIOME
>   368-374 create_terrain LAND_C
>   375-380 create_terrain LAND_B
>   381-386 create_terrain LAND_B
>   389-393 create_terrain FOREST_A
>   396 create_terrain LAND_A
>   399-404 create_terrain LAND_E
>   405-411 create_terrain LAND_D
>   412-418 create_terrain LAND_C
>   421-427 create_terrain MED_WATER
>   428-433 create_terrain MED_WATER
>   436-441 create_terrain FOREST_B
>   442-447 create_terrain FOREST_C
> 450-514 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 515-1043 <OBJECTS_GENERATION>: 37 blocks, 4 `if`
>
> Names that exist: ONGRID_PLACEHOLDER_2 = 1613, REED_TREE = 1350, ICE_SHALLOWS = 26, SHOREFISH_TYPE = 69, BIRD_TYPE = 1056, PREDATOR_TYPE = 126, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_IS_COW, SHEEP_TYPE = 1245, BERRY_TYPE = 59, SNOW_ANIMALS, ARID_ANIMALS, JUNGLE_ANIMALS, LAND_E = 72, LAND_D = 72.
>
> Actor areas that are taken: 1040 (TOWN_CENTER), 1014 (ONGRID_PLACEHOLDER_2), 1018 (ONGRID_PLACEHOLDER_2), 1022 (ONGRID_PLACEHOLDER_2), 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 11 (BERRY_TYPE), 6 (SHEEP_TYPE).
>
> Lines 389 to 393:
> ```rms
> create_terrain FOREST_A {
>   base_terrain LAND_C
>   land_percent 100
>   number_of_clumps 9320
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 389 to 393:
```rms
create_terrain FOREST_A {
  base_terrain LAND_C
  land_percent 100
  number_of_clumps 9320
  set_avoid_player_start_areas 15
}
```

---

### 57

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: More relics, please.
>
> The script has 44,258 characters in 1,368 lines. What stands where:
> 1-81 before the first section: 0 blocks, 2 `if`
> 82-101 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 102-211 <LAND_GENERATION>: 4 blocks, 1 `if`
> 212-249 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 250-253 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 254-507 <TERRAIN_GENERATION>: 29 blocks, 0 `if`
> 508-1368 <OBJECTS_GENERATION>: 18 blocks, 5 `if`
>   ... more ...
>     538 #include_drs includes/defend_wonder.inc
>     539 #include_drs includes/regicide.inc
>     540 #include_drs includes/capture_relic.inc
>     542-584 if NOMAD_START / else
>     586 if INFINITE_RESOURCES
>     587 else
>       588-659 create_object FORAGE_BUSH
>       661-669 create_object PLACEHOLDER_GENERIC
>       671-738 create_object GOLD
>       740-748 create_object PLACEHOLDER_GENERIC
>       750-817 create_object STONE
>       819-827 create_object PLACEHOLDER_GENERIC
>       829-891 create_object HUNTABLE_SMALL_B
>       893-963 create_object HUNTABLE_B
>       965-1029 create_object FURBEARER_B
>       1031-1098 create_object FURBEARER_B
>       1100-1167 create_object FURBEARER_B
>       1169-1236 create_object FURBEARER_B
>     1237 endif of INFINITE_RESOURCES
>     1239-1243 if DEATH_MATCH / else
>     1245 #include_drs includes/neritic.inc
>     1246 #include_drs includes/oysters.inc
>     1248 #const FRESHWATER_COUNT 0
>     1250 #include_drs includes/aquatic_freshwater.inc
>     1252 #const SALTWATER_COUNT 0
>     1254 #include_drs includes/aquatic_saltwater.inc
>     1256-1261 if DEATH_MATCH / else
>     1263-1269 create_object RELIC
>     1271 #define RELIC_TYPE_UNRESTRICTED
>     1272 #const RELIC_EDGE_DISTANCE 2
>     1274 #include_drs includes/relics.inc
>     1275 #include_drs includes/remote_resources.inc
>     1277 #define EXTRA_STUFF
>     1278 if EXTRA_STUFF
>       1279-1290 if EMPIRE_WARS_MODE / ESCALATION_MODE
>       1292 #define AESTHETICS
>       1293 if AESTHETICS
>         1294 #include_drs includes/birds.inc
>         1296-1307 create_object SKELETON
>         1309-1323 create_object GRAVE
>         1325-1342 create_object RUGS
>         1344-1365 create_object PLANT_SHRUB
>       1366 endif of AESTHETICS
>     1367 endif of EXTRA_STUFF
>   1368 endif of TERRAIN_DEBUGGING
>
> Names that exist: AESTHETICS, EMPIRE_WARS_STONE_MINERS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_EDGE_DISTANCE = 2, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_DISTANCE = 10, LUREABLE_GROUPS = 1, HUNTABLE_DISTANCE = 10, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 3, HERDABLE_GROUPS = 0, HERDABLE_STARTING_COUNT_SIX, STONE_SECONDARY_CAA_A = 2000.
>
> Actor areas that are taken: 8000 (PAGODA_A), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1060 (FURBEARER_B), 1061 (FURBEARER_B), 8001 (SKELETON), 8002 (GRAVE), 8003 (RUGS), 8004 (PLANT_SHRUB).
>
> Lines 1263 to 1269:
> ```rms
>     create_object RELIC
>     {
>       place_on_specific_land_id 420
>       number_of_objects 2
>       temp_min_distance_group_placement 1
>       find_closest
>     }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 2 and is now 8. The number is my choice; change it as you like.

Instead of lines 1263 to 1269:
```rms
    create_object RELIC
    {
      place_on_specific_land_id 420
      number_of_objects 8
      temp_min_distance_group_placement 1
      find_closest
    }
```

---

### 58

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 5 stone piles here, not 3. The berry bushes should lie 11 to 13 tiles from the town.
>
> The script has 9,009 characters in 463 lines. What stands where:
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-22 <LAND_GENERATION>: 1 blocks, 0 `if`
> 23-24 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 25-109 <TERRAIN_GENERATION>: 6 blocks, 0 `if`
> 110-463 <OBJECTS_GENERATION>: 22 blocks, 1 `if`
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
>   300-322 create_object STONE
>   324-336 create_object GOLD for every player
>   338-350 create_object GOLD for every player
>   352-374 create_object GOLD
>   376-383 create_object GRAVE
>   385-393 create_object SHEEP for every player
>   395-404 create_object SHEEP for every player
>   406-415 create_object FORAGE for every player
>   416-426 create_object DEER for every player
>   427-435 create_object OAKTREE for every player
>   437-444 create_object RELIC
>   446-454 create_object BOAR for every player
>   456-463 create_object BOAR for every player
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, SY_RIPPLES.
>
> Lines 289 to 299:
> ```rms
> create_object STONE /* primary */
> {
>     number_of_objects          3
>     group_placement_radius     3
>     set_tight_grouping
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players    8
>     max_distance_to_players    11
>     min_distance_group_placement  7
> }
> ```
>
> Lines 406 to 415:
> ```rms
> create_object FORAGE
> {
>   number_of_objects 7
>   set_tight_grouping
>   group_placement_radius 4
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object STONE`:** `number_of_objects` was 3 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object FORAGE`:** the ring was 7 to 9 tiles and is now 11 to 13. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 289 to 299:
```rms
create_object STONE /* primary */
{
    number_of_objects          5
    group_placement_radius     3
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players    8
    max_distance_to_players    11
    min_distance_group_placement  7
}
```

Instead of lines 406 to 415:
```rms
create_object FORAGE
{
  number_of_objects 7
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 13
}
```

---

### 59

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Each pile of this stone should hold 100 less.
>
> The script has 18,811 characters in 691 lines. What stands where:
> 1-13 before the first section: 0 blocks, 0 `if`
> 14-20 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 21-75 <LAND_GENERATION>: 6 blocks, 0 `if`
> 76-86 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 87-270 <TERRAIN_GENERATION>: 54 blocks, 0 `if`
> 271-691 <OBJECTS_GENERATION>: 24 blocks, 3 `if`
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
>     605-613 create_object DLC_OSTRICH
>     614-634 if TINY_MAP / else: DLC_GOAT, BOAR
>     637-651 create_object WOLF
>     654-662 create_object DLC_ACACIATREE for every player
>     663-671 create_object DLC_ACACIATREE for every player
>     674-683 create_object DLC_DRAGONTREE
>   684 endif of DEATH_MATCH
>   687-691 create_object FALCON
>
> Names that exist: PLACEHOLDER_2 = 69, PLACEHOLDER_1 = 68, FALCON = 1056, WET_GRAVEL = 81, MUD = 76, UNDERBRUSH_LEAVES = 71, GRAVEL = 70.
>
> Actor areas that are taken: 11 (DLC_ORANGEBUSH), 12 (GOLD), 6 (DLC_GOAT).
>
> Lines 377 to 392:
> ```rms
> create_object STONE {
>   number_of_objects 4
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 24
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 6
>   avoid_forest_zone 2
>   terrain_to_place_on GRASS3
>   temp_min_distance_group_placement 15
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `resource_delta -100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

Instead of lines 377 to 392:
```rms
create_object STONE {
  number_of_objects 4
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 24
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 6
  avoid_forest_zone 2
  terrain_to_place_on GRASS3
  temp_min_distance_group_placement 15
  resource_delta -100
}
```

---

### 60

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `FOREST` should stand in 20 pieces, not 10.
>
> The script has 14,200 characters in 708 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-39 <LAND_GENERATION>: 2 blocks, 0 `if`
> 40-116 <TERRAIN_GENERATION>: 8 blocks, 1 `if`
>   44-50 create_terrain MED_WATER
>   52-58 create_terrain MED_WATER
>   60-66 create_terrain DEEP_WATER
>   68-74 create_terrain DEEP_WATER
>   76-82 create_terrain MED_WATER
>   84-90 create_terrain WATER
>   92-100 create_terrain FOREST
>   102-109 create_terrain GRASS2
>   109 #define STANDARD_RESOURCES
>   110-112 if TINY_MAP / SMALL_MAP
>   113 #define TEAM_RANDOM
> 117-708 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 92 to 100:
> ```rms
> create_terrain FOREST
> {
>   base_terrain GRASS
> spacing_to_other_terrain_types 5
>   land_percent 9
>   number_of_clumps 10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 10 and is now 20. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 92 to 100:
```rms
create_terrain FOREST
{
  base_terrain GRASS
spacing_to_other_terrain_types 5
  land_percent 9
  number_of_clumps 20
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 61

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The water has too few dorados.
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
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 5 and is now 10. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

Instead of lines 1178 to 1183:
```rms
create_object DORADO
{
  number_of_objects 10
  set_scaling_to_map_size
  temp_min_distance_group_placement 6
}
```

---

### 62

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want many small woods instead of a few large ones. Look at `FOREST`.
>
> The script has 12,758 characters in 628 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-26 <LAND_GENERATION>: 2 blocks, 0 `if`
> 27-60 <TERRAIN_GENERATION>: 3 blocks, 1 `if`
>   29-36 create_terrain FOREST
>   38-45 create_terrain GRASS
>   47-53 create_terrain DIRT
>   53 #define STANDARD_RESOURCES
>   54-56 if TINY_MAP / SMALL_MAP
>   57 #define TEAM_RANDOM
> 61-628 <OBJECTS_GENERATION>: 24 blocks, 16 `if`
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Lines 29 to 36:
> ```rms
>  create_terrain FOREST
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 14
>   number_of_clumps 21
>   set_avoid_player_start_areas
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 21 and is now 42. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. The number is my choice; change it as you like.

Instead of lines 29 to 36:
```rms
 create_terrain FOREST
{
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 14
  number_of_clumps 42
  set_avoid_player_start_areas
}
```

---

### 63

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Let the relics in the field grow with the size of the map.
>
> The script has 13,917 characters in 674 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-22 <LAND_GENERATION>: 1 blocks, 0 `if`
> 23-59 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 60-650 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>   60 #define TCMODE
>   61-67 create_object TOWN_CENTER for every player
>   67 #define INGENTING #define NORMALVILLS
>   68-73 create_object VILLAGER for every player
>   74-93 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   94 #define NIC
>   95-99 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   100 #define HOVINKO
>   101-106 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   108 #const STORMY_DOG 862
>   109-133 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   135-141 create_object DORADO
>   142-148 create_object TUNA
>   149-155 create_object SNAPPER
>   156-173 dice: 2 chances
>   175-181 create_object SHORE_FISH
>   182-188 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   190-208 create_object DORADO
>   209-227 create_object TUNA
>   228-246 create_object SNAPPER
>   247-288 dice: 2 chances
>   290-296 create_object SHORE_FISH
>   297-302 create_object RELIC
>   303-306 dice: AMERICANSTYLE, EUROPEANSTYLE
>   308-316 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   318-320 if SPLITNOMAD / STANDARD_RESOURCES
>   322-337 if DEATH_MATCH / else
>   339-341 if SPLITNOMAD / STANDARD_RESOURCES
>   343-366 if DEATH_MATCH / else
>   368-370 if SPLITNOMAD / STANDARD_RESOURCES
>   372-386 if DEATH_MATCH / else
>   388-390 if SPLITNOMAD / STANDARD_RESOURCES
>   392-406 if DEATH_MATCH / else
>   408-410 if SPLITNOMAD / STANDARD_RESOURCES
>   412-424 if DEATH_MATCH / else
>   426-428 if SPLITNOMAD / STANDARD_RESOURCES
>   430-435 create_object SCOUT for every player
>   437-446 create_object SHEEP for every player
>   447-456 create_object SHEEP for every player
>   458-467 create_object SHEEP for every player
>   469-478 create_object DEER for every player
>   480-489 create_object BOAR for every player
>   491-500 create_object BOAR for every player
>   503-514 create_object GOLD for every player
>   517-528 create_object GOLD for every player
>   ... more ...
> 651-674 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 297 to 302:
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

**Vitruvius:** `set_scaling_to_map_size` multiplies `number_of_objects`, and the number you have now counts for a map of 100 by 100 tiles. So every larger map gets more.

Instead of lines 297 to 302:
```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     25
   temp_min_distance_group_placement 20
   set_scaling_to_map_size
}
```

---

### 64

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 10 percent of the map, not 15.
>
> The script has 16,026 characters in 796 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-17 <LAND_GENERATION>: 1 blocks, 0 `if`
>   8 base_terrain MED_WATER
>   10-16 create_player_lands
> 18-108 <TERRAIN_GENERATION>: 8 blocks, 1 `if`
> 109-786 <OBJECTS_GENERATION>: 21 blocks, 29 `if`
> 787-796 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FOREST__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 10 to 16:
> ```rms
> create_player_lands
> {
> terrain_type GRASS
> land_percent 15
> base_size 14
> other_zone_avoidance_distance 16
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 15 and is now 10. That is for all players together: with eight, each has an eighth of it.

Instead of lines 10 to 16:
```rms
create_player_lands
{
terrain_type GRASS
land_percent 10
base_size 14
other_zone_avoidance_distance 16
}
```

---

[Next page](tune_v1_04.md)
