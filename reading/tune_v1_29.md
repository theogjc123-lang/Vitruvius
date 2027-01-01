# For the next class: small wishes about a real map, number by number, page 29 of 30

### 619

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The woods stand too close to the towns. Look at `FOREST_PATCH`. The boars should lie 19 to 21 tiles from the town.
>
> The script has 13,992 characters in 597 lines. What stands where:
> 1-37 before the first section: 0 blocks, 1 `if`
> 38-44 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 45-81 <LAND_GENERATION>: 2 blocks, 0 `if`
> 82-173 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
>   84-91 create_terrain FOREST_PATCH
>   93-99 create_terrain LEAVES
>   101-107 create_terrain UNDERBRUSH
>   109-115 create_terrain PRIMARY_LAND_PATCH
>   117-123 create_terrain SECONDARY_LAND_PATCH
>   125-131 create_terrain TERTIARY_LAND_PATCH
>   133-139 create_terrain LEAVES
>   141-147 create_terrain UNDERBRUSH
>   149-155 create_terrain PRIMARY_LAND_PATCH
>   157-163 create_terrain SECONDARY_LAND_PATCH
>   165-171 create_terrain TERTIARY_LAND_PATCH
> 174-597 <OBJECTS_GENERATION>: 25 blocks, 3 `if`
>   176-179 create_object TOWN_CENTER for every player
>   181 #const WALL_TYPE 72
>   183-192 create_object WALL_TYPE for every player
>   194-200 create_object VILLAGER for every player
>   202-208 create_object SCOUT for every player
>   210-233 if REGICIDE: KING, VILLAGER, CASTLE
>   235-258 if LUDIKRIS_MAP / else: RELIC
>   261-274 create_object FORAGE for every player
>   277-291 create_object GOLD for every player
>   294-308 create_object GOLD for every player
>   311-326 create_object GOLD for every player
>   329-345 create_object STONE for every player
>   348-365 create_object STONE for every player
>   368-376 create_object SHEEP for every player
>   379-389 create_object SHEEP for every player
>   391-400 create_object BOAR for every player
>   402-417 create_object DEER for every player
>   420-428 create_object STRAGGLER_A for every player
>   429-437 create_object STRAGGLER_B for every player
>   439-446 create_object STRAGGLER_A for every player
>   448-455 create_object STRAGGLER_B for every player
>   460-473 if 2_PLAYER_GAME / else: FORAGE
>   476-513 create_object GOLD
>   516-553 create_object STONE
>   555-558 create_object HAWK
>   560-568 create_object WOLF
>   570-583 create_object WOLF
>   585-590 create_object STRAGGLER_A
>   592-597 create_object STRAGGLER_B
>
> Names that exist: WALL_TYPE = 72, TERTIARY_LAND_PATCH = 3, SECONDARY_LAND_PATCH = 9, PRIMARY_LAND_PATCH = 6, CENTER_TERRAIN_TYPE = 0, LAND_BASE_TILE = 9, STRAGGLER_B = 349, FOREST_PATCH = 10, STRAGGLER_A = 349, BASE_FOREST = 10, UNDERBRUSH = 71, GRASS_OTHER = 16, ALPINE_MAP, ASIAN_MAP.
>
> Actor areas that are taken: 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Lines 84 to 91:
> ```rms
> create_terrain FOREST_PATCH {
>   base_terrain CENTER_TERRAIN_TYPE
>   spacing_to_other_terrain_types 5
>   land_percent 1
>   number_of_clumps 3
>   set_scale_by_groups
>   set_avoid_player_start_areas 30
> }
> ```
>
> Lines 391 to 400:
> ```rms
> create_object BOAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   min_distance_to_players 16
>   max_distance_to_players 18
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 6
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_terrain FOREST_PATCH`:** `set_avoid_player_start_areas` was 30 and is now 37 tiles, a little more or less. Other terrains have their own number. The number is my choice; change it as you like.
- **`create_object BOAR`:** the ring was 16 to 18 tiles and is now 19 to 21. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 84 to 91:
```rms
create_terrain FOREST_PATCH {
  base_terrain CENTER_TERRAIN_TYPE
  spacing_to_other_terrain_types 5
  land_percent 1
  number_of_clumps 3
  set_scale_by_groups
  set_avoid_player_start_areas 37
}
```

Instead of lines 391 to 400:
```rms
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  min_distance_to_players 19
  max_distance_to_players 21
  min_distance_group_placement 1
  temp_min_distance_group_placement 6
}
```

---

### 620

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The boars should lie 12 to 15 tiles from the town.
>
> The script has 16,498 characters in 710 lines. What stands where:
> 1-8 before the first section: 0 blocks, 0 `if`
> 9-15 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 16-38 <LAND_GENERATION>: 1 blocks, 0 `if`
> 39-68 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 69-225 <TERRAIN_GENERATION>: 22 blocks, 0 `if`
> 226-239 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 240-710 <OBJECTS_GENERATION>: 27 blocks, 3 `if`
>   242-245 create_object TOWN_CENTER for every player
>   247-253 create_object VILLAGER for every player
>   255-261 create_object SCOUT for every player
>   263-285 if REGICIDE: KING, VILLAGER, CASTLE
>   287-289 if EMPIRE_WARS
>   292-305 create_object DLC_ORANGEBUSH for every player
>   308-322 create_object GOLD for every player
>   325-340 create_object GOLD for every player
>   343-357 create_object GOLD for every player
>   360-376 create_object STONE for every player
>   379-394 create_object STONE for every player
>   396-421 create_object RELIC
>   423 if DEATH_MATCH
>   424 elseif DEFEND_WONDER
>   425 else
>     427-437 create_object SHEEP for every player
>     438-444 create_object SHEEP for every player
>     445-470 create_object SHEEP for every player
>     472-502 create_object DEER for every player
>     504-512 create_object BOAR for every player
>   514 endif of DEATH_MATCH
>   516 if DEATH_MATCH
>   517 elseif DEFEND_WONDER
>   518 else
>     521-532 create_object DLC_ORANGEBUSH
>     534-563 create_object GOLD
>     565-592 create_object STONE
>     594-621 if TINY_MAP / else: SHEEP_TYPE, DEER_TYPE, BOAR_TYPE
>     624-634 create_object DLC_CROCODILE
>     637-645 create_object PALMTREE for every player
>     646-654 create_object PALMTREE for every player
>     657-666 create_object PALMTREE
>     667-676 create_object PALMTREE
>   678 endif of DEATH_MATCH
>   681-688 create_object ONGRID_PLACEHOLDER
>   689-696 create_object MARLIN2
>   697-704 create_object DORADO
>   707-710 create_object HAWK
>
> Names that exist: ONGRID_PLACEHOLDER = 278, WET_SAND = 80, UNDERBURSH_JUNGLE = 77, OAK_BUSH_FOREST = 20.
>
> Actor areas that are taken: 11 (DLC_ORANGEBUSH), 87 (GOLD), 88 (GOLD), 89 (STONE), 6 (SHEEP).
>
> Lines 504 to 512:
> ```rms
> create_object BOAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   min_distance_to_players 16
>   max_distance_to_players 19
>   set_circular_placement
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 16 to 19 tiles and is now 12 to 15. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 504 to 512:
```rms
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  min_distance_to_players 12
  max_distance_to_players 15
  set_circular_placement
}
```

---

### 621

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change the dorados from 19 to 38.
>
> The script has 24,735 characters in 1,254 lines. What stands where:
> 7-17 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 18-33 <LAND_GENERATION>: 1 blocks, 0 `if`
> 34-206 <TERRAIN_GENERATION>: 17 blocks, 0 `if`
> 207-908 <OBJECTS_GENERATION>: 24 blocks, 5 `if`
>   ... more ...
>   234-257 if REGICIDE: VILLAGER, KING, CASTLE
>   259-273 create_object SHEEP for every player
>   275-295 create_object SHEEP for every player
>   297-317 create_object SHEEP for every player
>   319-347 create_object DEER for every player
>   349-374 create_object BOAR for every player
>   376-401 create_object BOAR for every player
>   403 if LR_GOLDENHILL
>     405-417 create_object GOLD for every player
>     419-431 create_object STONE for every player
>     433-442 create_object GOLD
>     444-453 create_object STONE
>     455-464 create_object RELIC
>   466 else
>     470-509 create_object GOLD for every player
>     513-584 create_object GOLD
>     588-624 create_object STONE for every player
>     628-677 create_object STONE
>     679-698 if LR_ATLANTEANRELICS / else: RELIC
>   700 endif of LR_GOLDENHILL
>   704-728 create_object FORAGE for every player
>   730-781 if LR_BORDERDISPUTE: BOAR
>   783-791 create_object OAKTREE for every player
>   793-801 create_object OAKTREE for every player
>   803-816 if LR_MEATBALLS: OAKTREE
>   820-827 create_object DORADO
>   828 create_object TUNA
>   829 number_of_objects 19
>   830 set_scaling_to_map_size
>   831 set_gaia_object_only
>   832 max_distance_to_other_zones 4
>   833 min_distance_group_placement 4
>   834 }
>   835-844 create_object SNAPPER
>   845 number_of_objects 6
>   846 set_scaling_to_map_size
>   847 set_gaia_object_only
>   848 min_distance_group_placement 10
>   849 max_distance_to_other_zones 7
>   850 }
>   852-858 create_object SHORE_FISH
>   862-867 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   868 #const STORMY_DOG 862
>   869-901 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   907 if LR_GOLDENHILL
> 909-919 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 920-934 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 935-964 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 965-1022 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 1023-1043 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1044-1056 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1057-1081 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1082-1104 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1105-1120 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1121-1143 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1144-1166 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1167-1210 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1211-1233 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1234-1254 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: STORMY_DOG = 862, AVIAN_SQUAD_FOUR, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, LR_LANDOFLAKES.
>
> Lines 820 to 827:
> ```rms
> create_object DORADO
> {
>   number_of_objects 19
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      min_distance_group_placement 4
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 19 and is now 38. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 820 to 827:
```rms
create_object DORADO
{
  number_of_objects 38
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     min_distance_group_placement 4
}
```

---

### 622

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want fewer but larger woods. Look at `ACACIA_FOREST`.
>
> The script has 38,208 characters in 1,958 lines. What stands where:
> 1-99 before the first section: 0 blocks, 6 `if`
> 100-113 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 114-1347 <LAND_GENERATION>: 60 blocks, 1 `if`
> 1348-1471 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
>   1350 color_correction CC_DESERT
>   1352-1359 create_terrain SAVANNAH
>   1361-1368 create_terrain SAVANNAH
>   1370-1377 create_terrain SAVANNAH
>   1379-1386 create_terrain WATER
>   1388-1395 create_terrain WATER
>   1397-1405 create_terrain ACACIA_FOREST
>   1409-1414 create_terrain SAVANNAH
>   1416-1423 create_terrain DIRT4
>   1425-1431 create_terrain ROAD
>   1432-1438 create_terrain SAVANNAH
>   1439-1445 create_terrain SAVANNAH
>   1446-1451 create_terrain DIRT4
>   1452-1457 create_terrain DIRT4
>   1459-1467 create_terrain GRASSDRY
>   1469 #define WMASK_NOSEASONS
>   1470 #include_drs F_WaterMasking.inc
> 1472-1937 <OBJECTS_GENERATION>: 21 blocks, 4 `if`
> 1938-1947 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 1948-1958 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: GNRELEV_LAY_D, GNRELEV_INTENSITY_H, GNRELEV_HEIGHT02, LAYER_D = 41, AFROBUSH = 1053, AFROBOULDER_C = 1050, AFROBOULDER_B = 1049, AFROBOULDER_A = 1048, ACCACIASTUMP = 1063, ORANGEBUSH = 1059, STORK = 1028, ELEPHANT = 1301, OSTRICH = 1026, ZEBRA = 1019, GOATEE = 1060, WMASK_NOSEASONS.
>
> Lines 1397 to 1405:
> ```rms
> create_terrain ACACIA_FOREST
> {
> base_terrain SAVANNAH
> land_percent 9
> number_of_clumps 10 /* from 20 */
> spacing_to_other_terrain_types 3
> set_avoid_player_start_areas
> set_scale_by_groups /* for better forest generation on larger maps */
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 10 and is now 3. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 1397 to 1405:
```rms
create_terrain ACACIA_FOREST
{
base_terrain SAVANNAH
land_percent 9
number_of_clumps 3 /* from 20 */
spacing_to_other_terrain_types 3
set_avoid_player_start_areas
set_scale_by_groups /* for better forest generation on larger maps */
}
```

---

### 623

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The boars should lie 9 to 19 tiles from the town.
>
> The script has 14,624 characters in 753 lines. What stands where:
> 38-46 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 47-52 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 53-81 <LAND_GENERATION>: 2 blocks, 0 `if`
> 82-150 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
> 151-725 <OBJECTS_GENERATION>: 30 blocks, 5 `if`
>   152-158 create_object TOWN_CENTER for every player
>   160-165 create_object VILLAGER for every player
>   167-173 create_object SCOUT for every player
>   174-196 if REGICIDE: VILLAGER, KING, CASTLE
>   198-202 dice: RELICCOOL, RELICFEW, RELICBAD
>   204-234 create_object RELIC
>   235-240 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, WHAT_IS_THAT
>   242-291 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   293-300 create_object BOAR for every player
>   301-313 if DEATH_MATCH / else
>   317-350 create_object FORAGE for every player
>   351-362 if DEATH_MATCH / else
>   366-390 create_object GOLD for every player
>   394-418 create_object GOLD for every player
>   420-444 create_object GOLD for every player
>   445-456 if DEATH_MATCH / else
>   460-484 create_object STONE for every player
>   488-511 create_object STONE for every player
>   515-526 create_object FORAGE for every player
>   528-539 create_object STONE for every player
>   541-552 create_object GOLD for every player
>   555-563 create_object SHEEP for every player
>   565-574 create_object SHEEP for every player
>   576-587 create_object DEER for every player
>   589-598 create_object DEER for every player
>   600-608 create_object PALMTREE for every player
>   609-617 create_object PALMTREE for every player
>   619-627 create_object JUNGLETREE
>   629-635 create_object PALMTREE
>   637-660 create_object FORAGE
>   662-672 create_object GOLD
>   674-684 create_object STONE
>   686-693 create_object SNAPPER
>   695-701 create_object DORADO
>   702-708 create_object TUNA
>   709-715 create_object SNAPPER
>   717-723 create_object SHORE_FISH
> 726-736 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 737-753 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD.
>
> Lines 293 to 300:
> ```rms
> create_object BOAR
> {
> set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 22
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 12 to 22 tiles and is now 9 to 19. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 293 to 300:
```rms
create_object BOAR
{
set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 19
}
```

---

### 624

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `FOREST` from 15 to 22 percent.
>
> The script has 18,209 characters in 904 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-37 <LAND_GENERATION>: 2 blocks, 0 `if`
> 38-150 <TERRAIN_GENERATION>: 12 blocks, 0 `if`
>   42-50 create_terrain FOREST
>   54-61 create_terrain DIRT2
>   62-69 create_terrain DIRT3
>   70-77 create_terrain GRASS3
>   81-88 create_terrain WATER
>   90-97 create_terrain WATER
>   101-107 create_terrain MED_WATER
>   109-115 create_terrain MED_WATER
>   117-123 create_terrain DEEP_WATER
>   125-131 create_terrain DEEP_WATER
>   133-139 create_terrain MED_WATER
>   141-147 create_terrain WATER
>   147 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 151-904 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 42 to 50:
> ```rms
> create_terrain FOREST
> {
>      base_terrain GRASS
>      spacing_to_other_terrain_types 5
>      land_percent 15
>      number_of_clumps 18
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 15 and is now 22. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

Instead of lines 42 to 50:
```rms
create_terrain FOREST
{
     base_terrain GRASS
     spacing_to_other_terrain_types 5
     land_percent 22
     number_of_clumps 18
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

---

### 625

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A little more stone for every player.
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
> Lines 570 to 581:
> ```rms
> create_object STONE
> {
>   number_of_objects        4
>   group_placement_radius      2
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

**Vitruvius:** `number_of_objects` was 4 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 570 to 581:
```rms
create_object STONE
{
  number_of_objects        7
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      18
  min_distance_group_placement  3
max_distance_to_other_zones  5
}
```

---

### 626

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 8 to 12 tiles from the town.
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

**Vitruvius:** The ring was 12 to 16 tiles and is now 8 to 12. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 586 to 595:
```rms
create_object DEER
{
  number_of_objects 3
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 12
}
```

---

### 627

> **They ask:** Fewer hills, but the same ground for all of them together.
>
> > *[Map of 5,564 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_clumps` was 15 and is now 7. `number_of_tiles` stays and is divided among them, so each hill is broader now. The number is my choice; change it as you like.

This goes out:

```rms
create_elevation 3
{
  base_terrain GRASS
  number_of_clumps 15
  number_of_tiles 3000
  set_scale_by_groups
  set_scale_by_size
}
```

and this comes in:

```rms
create_elevation 3
{
  base_terrain GRASS
  number_of_clumps 7
  number_of_tiles 3000
  set_scale_by_groups
  set_scale_by_size
}
```

All else stays as it was. I have read it, not played it.

---

### 628

> **They ask:** Every player should have 4 stone piles here, not 5.
>
> > *[Map of 10,301 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 5 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object STONE
{
  number_of_objects          5
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    14
  max_distance_to_players    18
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_objects          4
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    14
  max_distance_to_players    18
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

All else stays as it was. I have read it, not played it.

---

### 629

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `SNOW_FOREST` from 14 to 12 percent.
>
> The script has 18,014 characters in 872 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-23 <LAND_GENERATION>: 1 blocks, 0 `if`
> 24-69 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
>   27-36 create_terrain SNOW_FOREST
>   39-48 create_terrain GRASS_SNOW
>   51-58 create_terrain GRASS
>   61-68 create_terrain DIRT_SNOW
> 70-91 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 92-115 <CLIFF_GENERATION>: 0 blocks, 2 `if`
> 116-872 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 27 to 36:
> ```rms
> create_terrain SNOW_FOREST
> {
>   base_terrain          SNOW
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

**Vitruvius:** `land_percent` was 14 and is now 12. It is a share of the whole map, divided among the clumps, and only ground of `SNOW` can become wood.

Instead of lines 27 to 36:
```rms
create_terrain SNOW_FOREST
{
  base_terrain          SNOW
  spacing_to_other_terrain_types  5
  land_percent          12
  number_of_clumps        13
  clumping_factor          100
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 630

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `BASE_FOREST` from 16 to 18 percent.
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

**Vitruvius:** `land_percent` was 16 and is now 18. It is a share of the whole map, divided among the clumps, and only ground of `BASE_TERRAIN` can become wood.

Instead of lines 2598 to 2606:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 18
    number_of_clumps 24
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 4
  }
```

---

### 631

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A few more berry bushes for every player.
>
> The script has 10,958 characters in 563 lines. What stands where:
> 1-7 before the first section: 0 blocks, 0 `if`
> 8-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-22 <LAND_GENERATION>: 1 blocks, 0 `if`
> 23-62 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 63-555 <OBJECTS_GENERATION>: 23 blocks, 16 `if`
>   65-70 create_object VILLAGER for every player
>   72-78 create_object SCOUT for every player
>   80-86 create_object FRIAR_TUCK for every player
>   88-94 create_object ROBIN_HOOD for every player
>   96-101 create_object RELIC
>   106-129 if REGICIDE: VILLAGER, KING, CASTLE
>   131-136 create_object TOWN_CENTER for every player
>   138-145 create_object OAKTREE for every player
>   147-157 create_object DEER for every player
>   159-168 create_object SHEEP for every player
>   170-179 create_object SHEEP for every player
>   181-191 create_object FORAGE for every player
>   195-206 create_object GOLD for every player
>   210-221 create_object GOLD for every player
>   225-237 create_object GOLD for every player
>   241-252 create_object STONE for every player
>   256-268 create_object STONE for every player
>   271-283 if LARGE_MAP: FORAGE
>   285-297 if HUGE_MAP: FORAGE
>   299-311 if GIGANTIC_MAP: FORAGE
>   315-326 if TINY_MAP: GOLD
>   328-339 if SMALL_MAP: GOLD
>   341-353 if MEDIUM_MAP: GOLD
>   355-367 if LARGE_MAP: GOLD
>   369-381 if HUGE_MAP: GOLD
>   383-395 if GIGANTIC_MAP: GOLD
>   399-411 if TINY_MAP: STONE
>   413-425 if SMALL_MAP: STONE
>   427-439 if MEDIUM_MAP: STONE
>   441-453 if LARGE_MAP: STONE
>   455-467 if HUGE_MAP: STONE
>   469-481 if GIGANTIC_MAP: STONE
>   483-487 create_object HAWK
>   489-499 create_object OAKTREE
>   501-511 create_object OAKTREE
>   513-519 create_object SHORE_FISH
>   521-527 create_object SALMON
>   529-537 create_object WOLF for every player
>   539-554 create_object WOLF
> 556-563 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Lines 181 to 191:
> ```rms
> create_object FORAGE
> {
>   number_of_objects      5
>   number_of_groups      1
>   min_distance_to_players    8
>   max_distance_to_players    10
>   set_gaia_object_only
>   set_place_for_every_player
>   set_tight_grouping
>   min_distance_group_placement    4
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 5 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 181 to 191:
```rms
create_object FORAGE
{
  number_of_objects      6
  number_of_groups      1
  min_distance_to_players    8
  max_distance_to_players    10
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  min_distance_group_placement    4
}
```

---

### 632

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The woods are too thick. Look at `FOREST`.
>
> The script has 13,691 characters in 674 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-28 <LAND_GENERATION>: 2 blocks, 0 `if`
> 29-82 <TERRAIN_GENERATION>: 4 blocks, 1 `if`
>   33-41 create_terrain FOREST
>   45-52 create_terrain DIRT
>   56-64 create_terrain PINE_FOREST
>   68-75 create_terrain GRASS3
>   75 #define STANDARD_RESOURCES
>   76-78 if TINY_MAP / SMALL_MAP
>   79 #define TEAM_RANDOM
> 83-674 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 33 to 41:
> ```rms
> create_terrain FOREST
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 12
>   number_of_clumps 10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 12 and is now 10. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood. The number is my choice; change it as you like.

Instead of lines 33 to 41:
```rms
create_terrain FOREST
{
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 10
  number_of_clumps 10
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 633

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `STRAGGLER_FOREST` 10 tiles away from the middle of the towns.
>
> The script has 201,570 characters in 7,206 lines. What stands where:
> 1-1913 before the first section: 0 blocks, 75 `if`
> 1914-2236 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2237-2416 <LAND_GENERATION>: 7 blocks, 2 `if`
> 2417-2449 <ELEVATION_GENERATION>: 4 blocks, 0 `if`
> 2450-3297 <TERRAIN_GENERATION>: 105 blocks, 2 `if`
>   ... more ...
>     2920-2925 create_terrain MEADOW_TERRAIN
>     2927-2932 create_terrain MEADOW_TERRAIN
>     2934-2939 create_terrain MEADOW_TERRAIN
>     2941-2946 create_terrain MEADOW_TERRAIN
>     2948-2953 create_terrain MEADOW_TERRAIN
>     2955-2960 create_terrain MEADOW_TERRAIN
>     2962-2967 create_terrain MEADOW_TERRAIN
>     2969-2974 create_terrain MEADOW_TERRAIN
>     2976-2981 create_terrain MEADOW_TERRAIN
>     2983-2988 create_terrain MEADOW_TERRAIN
>     2990-2995 create_terrain MEADOW_TERRAIN
>     2997-3002 create_terrain MEADOW_TERRAIN
>     3004-3009 create_terrain MEADOW_TERRAIN
>     3011-3016 create_terrain MEADOW_TERRAIN
>     3018-3023 create_terrain MEADOW_TERRAIN
>     3025-3030 create_terrain MEADOW_TERRAIN
>     3032-3037 create_terrain MEADOW_TERRAIN
>     3039-3044 create_terrain MEADOW_TERRAIN
>     3046-3051 create_terrain MEADOW_TERRAIN
>     3053-3058 create_terrain MEADOW_TERRAIN
>     3060-3065 create_terrain MEADOW_TERRAIN
>     3067-3072 create_terrain MEADOW_TERRAIN
>     3074-3079 create_terrain MEADOW_TERRAIN
>     3081-3086 create_terrain MEADOW_TERRAIN
>     3088-3093 create_terrain MEADOW_TERRAIN
>     3095-3100 create_terrain MEADOW_TERRAIN
>     3102-3107 create_terrain MEADOW_TERRAIN
>     3109-3114 create_terrain MEADOW_TERRAIN
>     3116-3121 create_terrain MEADOW_TERRAIN
>     3123-3128 create_terrain MEADOW_TERRAIN
>     3130-3135 create_terrain MEADOW_TERRAIN
>     3137-3142 create_terrain MEADOW_TERRAIN
>     3144-3149 create_terrain MEADOW_TERRAIN
>     3151-3156 create_terrain MEADOW_TERRAIN
>   3157 endif of COLLAPSE
>   3159-3167 create_terrain SLOPE_TERRAIN
>   3169-3175 create_terrain MEADOW_TERRAIN
>   3177-3184 create_terrain STRAGGLER_FOREST
>   3186-3194 create_terrain SPAWN_TERRAIN
>   3196-3204 create_terrain FARMLAND
>   3206-3213 create_terrain BASE_BLEND_A
>   3215-3222 create_terrain SNOW_LIGHT
>   3224-3231 create_terrain WATER_A
>   3233-3280 if KING_OT_HILL: PLACEHOLDER_TERRAIN, MIDDLE_BLEND, MIDDLE_TERRAIN
>   3282-3296 create_terrain MIDDLE_BLEND
> 3298-3308 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 3309-7206 <OBJECTS_GENERATION>: 129 blocks, 51 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, RANDOM_FOREST_SELECTION, NO_SECOND_FOREST.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (GRAVE), 501 (SHIPWRECK_B), 101 (RELIC).
>
> Lines 3177 to 3184:
> ```rms
>   create_terrain STRAGGLER_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 64
>     set_scale_by_groups
>     spacing_to_other_terrain_types 6
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 10` keeps this wood about 10 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 3177 to 3184:
```rms
  create_terrain STRAGGLER_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 2
    number_of_clumps 64
    set_scale_by_groups
    spacing_to_other_terrain_types 6
    set_avoid_player_start_areas 10
  }
```

---

### 634

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the deer nearer to the towns.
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
> Lines 239 to 248:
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
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 18 to 24 tiles and is now 14 to 20. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 239 to 248:
```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 20
}
```

---

### 635

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `SNOW_FOREST` should stand in 7 pieces, not 21.
>
> The script has 14,531 characters in 654 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-34 <LAND_GENERATION>: 2 blocks, 0 `if`
> 35-72 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
>   36-54 create_terrain GRASS_SNOW
>   56-61 create_terrain ICE
>   63-71 create_terrain SNOW_FOREST
> 73-100 <ELEVATION_GENERATION>: 0 blocks, 2 `if`
> 101-654 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>
> Names that exist: SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 63 to 71:
> ```rms
>   create_terrain SNOW_FOREST
>   {
>     base_terrain              SNOW
>     land_percent              18
>     number_of_clumps            21
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types      6
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 21 and is now 7. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 63 to 71:
```rms
  create_terrain SNOW_FOREST
  {
    base_terrain              SNOW
    land_percent              18
    number_of_clumps            7
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types      6
  }
```

---

### 636

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want fewer but larger woods. Look at `PINE_FOREST`.
>
> The script has 24,592 characters in 1,251 lines. What stands where:
> 4-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-30 <LAND_GENERATION>: 1 blocks, 0 `if`
> 31-203 <TERRAIN_GENERATION>: 17 blocks, 0 `if`
>     33-43 create_terrain WATER
>     45-55 create_terrain WATER
>     57-67 create_terrain WATER
>     69-79 create_terrain WATER
>     81-91 create_terrain WATER
>     93-103 create_terrain WATER
>     107-113 create_terrain MED_WATER
>     115-121 create_terrain MED_WATER
>     123-129 create_terrain DEEP_WATER
>     131-137 create_terrain DEEP_WATER
>     139-145 create_terrain MED_WATER
>     147-153 create_terrain WATER
>     155-163 create_terrain PINE_FOREST
>     165-172 create_terrain GRASS3
>     174-182 create_terrain FOREST
>     184-191 create_terrain DIRT3
>     193-200 create_terrain GRASS
>   202 endif of LR_LANDOFLAKES
> 204-905 <OBJECTS_GENERATION>: 24 blocks, 5 `if`
> 906-916 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 917-931 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 932-961 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 962-1019 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 1020-1040 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1041-1053 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1054-1078 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1079-1101 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1102-1117 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1118-1140 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1141-1163 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1164-1207 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1208-1230 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1231-1251 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: STORMY_DOG = 862, AVIAN_SQUAD_FOUR, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, LR_LANDOFLAKES.
>
> Lines 155 to 163:
> ```rms
> create_terrain PINE_FOREST
> {
>     base_terrain GRASS2
>     spacing_to_other_terrain_types 3
>     land_percent 9
>     number_of_clumps 10
>     set_avoid_player_start_areas
>     set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 10 and is now 5. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 155 to 163:
```rms
create_terrain PINE_FOREST
{
    base_terrain GRASS2
    spacing_to_other_terrain_types 3
    land_percent 9
    number_of_clumps 5
    set_avoid_player_start_areas
    set_scale_by_groups
}
```

---

### 637

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `BASE_FOREST` from 8 to 12 percent.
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

**Vitruvius:** `land_percent` was 8 and is now 12. It is a share of the whole map, divided among the clumps, and only ground of `BASE_TERRAIN` can become wood.

Instead of lines 2589 to 2597:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 12
    number_of_clumps 32
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 4
  }
```

---

### 638

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Each pile of this gold should hold 200 more.
>
> The script has 10,448 characters in 513 lines. What stands where:
> 2-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-31 <LAND_GENERATION>: 1 blocks, 0 `if`
> 32-67 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 68-84 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 85-513 <OBJECTS_GENERATION>: 17 blocks, 14 `if`
>   85 #define TCMODE
>   86-92 create_object TOWN_CENTER for every player
>   92 #define INGENTING #define NORMALVILLS
>   93-98 create_object VILLAGER for every player
>   99-118 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   119 #define NIC
>   120-124 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   125 #define HOVINKO
>   126-131 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   133 #const STORMY_DOG 862
>   134-158 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   160-166 create_object DORADO
>   167-173 create_object TUNA
>   174-180 create_object SNAPPER
>   181-198 dice: 2 chances
>   200-206 create_object SHORE_FISH
>   207-212 create_object RELIC
>   213-216 dice: AMERICANSTYLE, EUROPEANSTYLE
>   218-226 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   228-230 if SPLITNOMAD / STANDARD_RESOURCES
>   232-247 if DEATH_MATCH / else
>   249-251 if SPLITNOMAD / STANDARD_RESOURCES
>   253-276 if DEATH_MATCH / else
>   278-280 if SPLITNOMAD / STANDARD_RESOURCES
>   282-296 if DEATH_MATCH / else
>   298-300 if SPLITNOMAD / STANDARD_RESOURCES
>   302-316 if DEATH_MATCH / else
>   318-320 if SPLITNOMAD / STANDARD_RESOURCES
>   322-334 if DEATH_MATCH / else
>   336-338 if SPLITNOMAD / STANDARD_RESOURCES
>   340-345 create_object SCOUT for every player
>   349-359 create_object STONE for every player
>   361-371 create_object GOLD for every player
>   374-382 create_object SHEEP for every player
>   384-395 create_object DEER for every player
>   397-406 create_object DEER for every player
>   408-431 create_object FORAGE
>   433-443 create_object GOLD
>   445-455 create_object STONE
>   456-461 dice: FOREST__, PINE__
>   463-469 create_object PINETREE
>   470-513 if FOREST__ / PINE__: OAK_FOREST_TREE, PINE_FOREST_TREE
>
> Names that exist: PINE__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 361 to 371:
> ```rms
> create_object GOLD
> {
>   number_of_objects        5
>   group_placement_radius      3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      6
>   max_distance_to_players      11
>   min_distance_group_placement  2
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `resource_delta 200` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

Instead of lines 361 to 371:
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
  resource_delta 200
}
```

---

### 639

> **They ask:** The berry bushes should lie 16 to 18 tiles from the town. The boars should lie 20 to 24 tiles from the town. Games with eight players need more relics.
>
> > *[Map of 6,025 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object FORAGE`:** the ring was 10 to 12 tiles and is now 16 to 18. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object BOAR`:** the ring was 16 to 20 tiles and is now 20 to 24. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object RELIC`:** `set_scaling_to_player_number` multiplies `number_of_objects`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much. The number is my choice; change it as you like.

**1.** This goes out:

```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 5
  max_distance_to_other_zones 3
  terrain_to_place_on GRASS2
}
```

and this comes in:

```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 18
  min_distance_group_placement 5
  max_distance_to_other_zones 3
  terrain_to_place_on GRASS2
}
```

**2.** This goes out:

```rms
create_object BOAR {
  number_of_objects 1
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 20
  terrain_to_place_on GRASS
}
```

and this comes in:

```rms
create_object BOAR {
  number_of_objects 1
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 24
  terrain_to_place_on GRASS
}
```

**3.** This goes out:

```rms
create_object RELIC
{
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
  number_of_objects 5
  min_distance_to_players 25
  set_gaia_object_only
  temp_min_distance_group_placement 20
  set_scaling_to_player_number
}
```

All else stays as it was. I have read it, not played it.

---

[Next page](tune_v1_30.md)
