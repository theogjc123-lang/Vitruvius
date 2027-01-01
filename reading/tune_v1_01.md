# For the next class: small wishes about a real map, number by number, page 1 of 30

### 1

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the deer farther from the towns.
>
> The script has 11,184 characters in 570 lines. What stands where:
> 1-3 before the first section: 0 blocks, 0 `if`
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-40 <LAND_GENERATION>: 2 blocks, 0 `if`
> 41-63 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
> 64-570 <OBJECTS_GENERATION>: 22 blocks, 16 `if`
>   72-78 create_object TOWN_CENTER for every player
>   80-85 create_object VILLAGER for every player
>   87-93 create_object SCOUT for every player
>   94-116 if REGICIDE: VILLAGER, KING, CASTLE
>   118-122 dice: RELICCOOL, RELICFEW, RELICBAD
>   124-154 create_object RELIC
>   159-169 create_object FORAGE for every player
>   171-180 create_object SHEEP for every player
>   182-191 create_object SHEEP for every player
>   193-202 create_object DEER for every player
>   204-213 create_object BOAR for every player
>   217-228 create_object GOLD for every player
>   232-243 create_object GOLD for every player
>   247-258 create_object GOLD for every player
>   262-273 create_object STONE for every player
>   277-288 create_object STONE for every player
>   289-301 if TINY_MAP: GOLD
>   303-314 if SMALL_MAP: GOLD
>   316-328 if MEDIUM_MAP: GOLD
>   330-342 if LARGE_MAP: GOLD
>   344-356 if HUGE_MAP: GOLD
>   358-370 if GIGANTIC_MAP: GOLD
>   372-384 if TINY_MAP: STONE
>   386-398 if SMALL_MAP: STONE
>   400-412 if MEDIUM_MAP: STONE
>   414-426 if LARGE_MAP: STONE
>   428-440 if HUGE_MAP: STONE
>   442-454 if GIGANTIC_MAP: STONE
>   456-468 if LARGE_MAP: FORAGE
>   470-482 if HUGE_MAP: FORAGE
>   484-496 if GIGANTIC_MAP: FORAGE
>   498-506 create_object WOLF for every player
>   508-518 create_object WOLF
>   520-528 create_object PINETREE for every player
>   529-537 create_object PINETREE for every player
>   539-545 create_object SHORE_FISH
>   547-554 create_object DORADO
>   555-562 create_object TUNA
>   563-570 create_object SNAPPER
>
> Names that exist: RELICBAD, RELICFEW, RELICCOOL, TURK_SAND_MAZE.
>
> Lines 193 to 202:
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

**Vitruvius:** The ring was 10 to 22 tiles and is now 14 to 26. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 193 to 202:
```rms
create_object DEER
{
number_of_objects 4
number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 26
}
```

---

### 2

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A little more gold for every player. The stone should lie 6 to 10 tiles from the town.
>
> The script has 26,741 characters in 1,364 lines. What stands where:
> 38-44 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 45-121 <LAND_GENERATION>: 3 blocks, 0 `if`
> 122-160 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 161-459 <TERRAIN_GENERATION>: 12 blocks, 4 `if`
> 460-1358 <OBJECTS_GENERATION>: 38 blocks, 13 `if`
>   ... more ...
>     787-809 create_object SHEEP for every player
>     811-834 create_object SHEEP for every player
>     835-847 if DEATH_MATCH / else
>     849 create_object DEER
>     850 {
>     851-872 if JELENROCKS / JELENULTRA / JELENNOTSOBIG / JELENCOOL / JELENNORMAL / ...
>   874 endif of DEATH_MATCH
>   876 set_loose_grouping
>   877 set_gaia_object_only
>   878 set_place_for_every_player
>   879 min_distance_to_players 10
>   880 max_distance_to_players 22
>   881 }
>   882-892 if DEATH_MATCH / else
>   894-909 create_object BOAR for every player
>   910-922 if DEATH_MATCH / else
>   926-959 create_object FORAGE for every player
>   960-971 if DEATH_MATCH / else
>   973-984 if DEATH_MATCH / else
>   988-993 create_object RELIC
>   995-1003 create_object OAKTREE for every player
>   1005-1013 create_object OAKTREE for every player
>   1015-1027 create_object GOLD for every player
>   1029-1041 create_object STONE for every player
>   1042-1063 if ALPINE_MAP / ASIAN_MAP / else: MAP_REVEALER
>   1065-1074 create_object MARLIN1 for every player
>   1075 if ASIAN_MAP
>     1077-1086 create_object BAMBOO_TREE
>     1088-1097 create_object BAMBOO_TREE
>     1099-1108 create_object BAMBOO_TREE
>     1110-1119 create_object BAMBOO_TREE
>   1120 elseif ALPINE_MAP
>     1122-1131 create_object SNOWPINETREE
>     1133-1142 create_object SNOWPINETREE
>     1144-1153 create_object SNOWPINETREE
>     1155-1164 create_object SNOWPINETREE
>   1165 else
>     1167-1176 create_object OAKTREE
>     1178-1187 create_object OAKTREE
>     1189-1198 create_object OAKTREE
>     1200-1209 create_object OAKTREE
>   1210 endif of ASIAN_MAP
>   1212-1221 create_object OAKTREE for every player
>   1223-1233 create_object SALMON
>   1235-1245 create_object SNAPPER
>   ... more ...
> 1359-1364 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD.
>
> Lines 1015 to 1027:
> ```rms
> create_object GOLD
> {
>   number_of_objects 3
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 14
>   min_distance_group_placement 5
>   max_distance_to_other_zones 7
> }
> ```
>
> Lines 1029 to 1041:
> ```rms
> create_object STONE
> {
>   number_of_objects 2
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 14
>   min_distance_group_placement 5
>   max_distance_to_other_zones 7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object GOLD`:** `number_of_objects` was 3 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.
- **`create_object STONE`:** the ring was 10 to 14 tiles and is now 6 to 10. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 1015 to 1027:
```rms
create_object GOLD
{
  number_of_objects 6
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
  min_distance_group_placement 5
  max_distance_to_other_zones 7
}
```

Instead of lines 1029 to 1041:
```rms
create_object STONE
{
  number_of_objects 2
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 10
  min_distance_group_placement 5
  max_distance_to_other_zones 7
}
```

---

### 3

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `MOUNTAIN_FOREST` 15 tiles away from the middle of the towns. Keep `SPAWN_FOREST` 10 tiles away from the middle of the towns.
>
> The script has 44,817 characters in 1,282 lines. What stands where:
> 1-69 before the first section: 0 blocks, 2 `if`
> 70-88 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 89-234 <LAND_GENERATION>: 1 blocks, 9 `if`
> 235-244 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 245-248 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 249-382 <TERRAIN_GENERATION>: 31 blocks, 0 `if`
>   250 #include_drs includes/colour.inc
>   251 color_correction COLOUR_MOOD
>   253-260 create_terrain SNOW_STRONG
>   262-270 create_terrain SNOW_STRONG
>   272-280 create_terrain SNOW
>   282-290 create_terrain SNOW_LIGHT
>   292 create_terrain SPAWN_TERRAIN
>   293 create_terrain SPAWN_TERRAIN
>   294 create_terrain SPAWN_TERRAIN
>   295 create_terrain SPAWN_TERRAIN
>   297-305 create_terrain SPAWN_TERRAIN
>   307-315 create_terrain SPAWN_TERRAIN
>   317-324 create_terrain MOUNTAIN_FOREST
>   326-333 create_terrain SPAWN_FOREST
>   335-343 create_terrain BASE_TERRAIN
>   345-353 create_terrain SPAWN_BLEND_A
>   355-363 create_terrain SPAWN_BLEND_B
>   365 create_terrain SNOW_STRONG
>   366 create_terrain SNOW_STRONG
>   367 create_terrain SNOW_STRONG
>   368 create_terrain SNOW_STRONG
>   369 create_terrain SNOW_STRONG
>   370 create_terrain SNOW_STRONG
>   371 create_terrain SNOW_STRONG
>   372 create_terrain SNOW_STRONG
>   374 create_terrain SPAWN_TERRAIN
>   375 create_terrain SPAWN_TERRAIN
>   376 create_terrain SPAWN_TERRAIN
>   377 create_terrain SPAWN_TERRAIN
>   378 create_terrain SPAWN_TERRAIN
>   379 create_terrain SPAWN_TERRAIN
>   380 create_terrain SPAWN_TERRAIN
>   381 create_terrain SPAWN_TERRAIN
> 383-399 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 400-1282 <OBJECTS_GENERATION>: 23 blocks, 4 `if`
>
> Names that exist: AESTHETICS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, PREDATOR_GROUPS = 0, STONE_SECONDARY, STONE_PRIMARY, GOLD_TERTIARY, GOLD_SECONDARY, GOLD_PRIMARY, FORAGE_BUSH_PRIMARY, CAPTURE_RANDOM, REGICIDE_SAFE, RESOURCE_RESTRICTION = 2, RESOURCE_SPACING_FAR = 20, RESOURCE_SPACING_DEFAULT = 12, PRELIMINARIES.
>
> Actor areas that are taken: 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1011 (GOLD), 11011 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1021 (STONE), 11021 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B).
>
> Lines 317 to 324:
> ```rms
>   create_terrain MOUNTAIN_FOREST
>   {
>     base_terrain SNOW_STRONG
>     land_percent 8
>     number_of_clumps 16
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
> ```
>
> Lines 326 to 333:
> ```rms
>   create_terrain SPAWN_FOREST
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 2
>     number_of_clumps 32
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_terrain MOUNTAIN_FOREST`:** `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.
- **`create_terrain SPAWN_FOREST`:** `set_avoid_player_start_areas 10` keeps this wood about 10 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 317 to 324:
```rms
  create_terrain MOUNTAIN_FOREST
  {
    base_terrain SNOW_STRONG
    land_percent 8
    number_of_clumps 16
    set_scale_by_groups
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas 15
  }
```

Instead of lines 326 to 333:
```rms
  create_terrain SPAWN_FOREST
  {
    base_terrain SPAWN_TERRAIN
    land_percent 2
    number_of_clumps 32
    set_scale_by_groups
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas 10
  }
```

---

### 4

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `PALM_DESERT` should stand in 3 pieces, not 9.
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

**Vitruvius:** `number_of_clumps` was 9 and is now 3. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 89 to 97:
```rms
create_terrain PALM_DESERT
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 5
  land_percent                   13
  number_of_clumps               3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 5

> **They ask:** A little less gold for every player. Every player should have 2 sheep here, not 4.
>
> > *[Map of 10,448 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object GOLD`:** `number_of_objects` was 5 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.
- **`create_object SHEEP`:** `number_of_objects` was 4 and is now 2. `set_place_for_every_player` gives it to all alike, so the game stays fair.

**1.** This goes out:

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
  number_of_objects        4
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      6
  max_distance_to_players      11
  min_distance_group_placement  2
}
```

**2.** This goes out:

```rms
create_object SHEEP
{
  number_of_objects        4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      8
  max_distance_to_players      10
}
```

and this comes in:

```rms
create_object SHEEP
{
  number_of_objects        2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      8
  max_distance_to_players      10
}
```

All else stays as it was. I have read it, not played it.

---

### 6

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make these stone piles richer, but not more of them.
>
> The script has 5,188 characters in 279 lines. What stands where:
> 1-4 before the first section: 0 blocks, 0 `if`
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-29 <LAND_GENERATION>: 1 blocks, 0 `if`
> 30-96 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
> 97-276 <OBJECTS_GENERATION>: 16 blocks, 1 `if`
>   99-105 create_object TOWN_CENTER for every player
>   107-113 create_object VILLAGER for every player
>   115-121 create_object SCOUT for every player
>   123-132 create_object DLC_PIG for every player
>   134-143 create_object DLC_GOOSE for every player
>   145-151 create_object RELIC
>   153-170 if REGICIDE: KING, WATCH_TOWER
>   172-182 create_object GOLD for every player
>   184-194 create_object GOLD for every player
>   196-206 create_object STONE for every player
>   210-219 create_object GOLD
>   221-231 create_object STONE
>   233-241 create_object DLC_DEADTREE for every player
>   243-251 create_object DLC_DEADTREE for every player
>   253-259 create_object SALMON
>   261-267 create_object TUNA
>   269-273 create_object HAWK
> 277-278 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 279-279 <CONNECTION_GENERATION>: 0 blocks, 0 `if`
>
> Lines 196 to 206:
> ```rms
> create_object STONE
> {
>   number_of_objects          4
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    6
>   max_distance_to_players    12
>   temp_min_distance_group_placement  5
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `resource_delta 100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it. The number is my choice; change it as you like.

Instead of lines 196 to 206:
```rms
create_object STONE
{
  number_of_objects          4
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    6
  max_distance_to_players    12
  temp_min_distance_group_placement  5
  resource_delta 100
}
```

---

### 7

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want 11 relics instead of 20.
>
> The script has 16,982 characters in 835 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-26 <LAND_GENERATION>: 1 blocks, 0 `if`
> 27-75 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 76-835 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>   ... more ...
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
>   447-456 create_object SHEEP for every player
>   458-467 create_object SHEEP for every player
>   469-478 create_object SHEEP for every player
>   480-489 create_object DEER for every player
>   491-500 create_object BOAR for every player
>   502-511 create_object BOAR for every player
>   514-525 create_object GOLD for every player
>   528-539 create_object GOLD for every player
>   541-553 create_object GOLD for every player
>   556-567 create_object STONE for every player
>   570-582 create_object STONE for every player
>   585-595 create_object FORAGE for every player
>   596-607 if TINY_MAP: GOLD
>   609-620 if SMALL_MAP: GOLD
>   622-634 if MEDIUM_MAP: GOLD
>   636-648 if LARGE_MAP: GOLD
>   650-662 if HUGE_MAP: GOLD
>   664-676 if GIGANTIC_MAP: GOLD
>   678-690 if TINY_MAP: STONE
>   692-704 if SMALL_MAP: STONE
>   706-718 if MEDIUM_MAP: STONE
>   720-732 if LARGE_MAP: STONE
>   734-746 if HUGE_MAP: STONE
>   748-760 if GIGANTIC_MAP: STONE
>   762-774 if LARGE_MAP: FORAGE
>   776-788 if HUGE_MAP: FORAGE
>   790-802 if GIGANTIC_MAP: FORAGE
>   806-811 create_object RELIC
>   814 #define FOREST__
>   817-826 create_object OAK_FOREST_TREE for every player
>   827-835 create_object OAK_FOREST_TREE for every player
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 806 to 811:
> ```rms
> create_object RELIC
> {
>      number_of_objects 20
> terrain_to_place_on ROAD
>      temp_min_distance_group_placement 8
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 20 and is now 11.

Instead of lines 806 to 811:
```rms
create_object RELIC
{
     number_of_objects 11
terrain_to_place_on ROAD
     temp_min_distance_group_placement 8
}
```

---

### 8

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `SPAWN_FOREST` 19 tiles away from the middle of the towns.
>
> The script has 199,112 characters in 6,992 lines. What stands where:
> 1-1930 before the first section: 0 blocks, 75 `if`
> 1931-2246 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2247-2278 <LAND_GENERATION>: 1 blocks, 0 `if`
> 2279-2338 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2339-2387 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2388-3027 <TERRAIN_GENERATION>: 62 blocks, 2 `if`
>   ... more ...
>   2646-2652 create_terrain OUTSIDE_TERRAIN
>   2654-2661 create_terrain BASE_TERRAIN
>   2663-2670 create_terrain OUTSIDE_TERRAIN
>   2672-2678 create_terrain FORAGE_TERRAIN
>   2680 if COLLAPSE
>     2681-2688 create_terrain OUTSIDE_TERRAIN
>     2690-2697 create_terrain OUTSIDE_TERRAIN
>     2699-2706 create_terrain OUTSIDE_TERRAIN
>     2708-2715 create_terrain OUTSIDE_TERRAIN
>     2717-2724 create_terrain OUTSIDE_TERRAIN
>     2726-2733 create_terrain OUTSIDE_TERRAIN
>     2735-2742 create_terrain OUTSIDE_TERRAIN
>     2744-2751 create_terrain OUTSIDE_TERRAIN
>     2753-2760 create_terrain OUTSIDE_TERRAIN
>     2762-2769 create_terrain OUTSIDE_TERRAIN
>     2771-2778 create_terrain OUTSIDE_TERRAIN
>     2780-2787 create_terrain OUTSIDE_TERRAIN
>     2789-2796 create_terrain OUTSIDE_TERRAIN
>     2798-2805 create_terrain OUTSIDE_TERRAIN
>     2807-2814 create_terrain OUTSIDE_TERRAIN
>     2816-2823 create_terrain OUTSIDE_TERRAIN
>   2824 endif of COLLAPSE
>   2826-2834 create_terrain SPAWN_FOREST
>   2836-2843 create_terrain OUTSIDE_TERRAIN_BLEND_A
>   2845-2852 create_terrain OUTSIDE_TERRAIN_BLEND_B
>   2854-2862 create_terrain BASE_BLEND_A
>   2864-2871 create_terrain BASE_BLEND_B
>   2873-2880 create_terrain BASE_BLEND_C
>   2882 if COLLAPSE
>     2883-2890 create_terrain FIRST_TRANSITION
>     2892-2899 create_terrain FIRST_TRANSITION
>     2901-2908 create_terrain FIRST_TRANSITION
>     2910-2917 create_terrain FIRST_TRANSITION
>     2919-2926 create_terrain FIRST_TRANSITION
>     2928-2935 create_terrain FIRST_TRANSITION
>     2937-2944 create_terrain FIRST_TRANSITION
>     2946-2953 create_terrain FIRST_TRANSITION
>     2955-2962 create_terrain FIRST_TRANSITION
>     2964-2971 create_terrain FIRST_TRANSITION
>     2973-2980 create_terrain FIRST_TRANSITION
>     2982-2989 create_terrain FIRST_TRANSITION
>     2991-2998 create_terrain FIRST_TRANSITION
>     3000-3007 create_terrain FIRST_TRANSITION
>     3009-3016 create_terrain FIRST_TRANSITION
>     3018-3025 create_terrain FIRST_TRANSITION
>   ... more ...
> 3028-6992 <OBJECTS_GENERATION>: 147 blocks, 60 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, LIMIT_GENERATION, TOWN_HERDABLE.
>
> Actor areas that are taken: 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (BOULDER_A), 501 (TREE_ACACIA), 502 (PH_GENERIC_ON), 503 (PH_GENERIC_ON), 504 (ROCK_B), 505 (PH_GENERIC_ON), 101 (RELIC).
>
> Lines 2826 to 2834:
> ```rms
>   create_terrain SPAWN_FOREST
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     set_avoid_player_start_areas 16
>     spacing_to_other_terrain_types 1
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas` was 16 and is now 19 tiles, a little more or less. Other terrains have their own number.

Instead of lines 2826 to 2834:
```rms
  create_terrain SPAWN_FOREST
  {
    base_terrain SPAWN_TERRAIN
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups
    set_avoid_player_start_areas 19
    spacing_to_other_terrain_types 1
  }
```

---

### 9

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want fewer but larger woods. Look at `WATER_FOREST`.
>
> The script has 187,675 characters in 6,557 lines. What stands where:
> 1-1893 before the first section: 0 blocks, 75 `if`
> 1894-2190 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2191-2292 <LAND_GENERATION>: 3 blocks, 0 `if`
> 2293-2323 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2324-2698 <TERRAIN_GENERATION>: 32 blocks, 1 `if`
>   2325-2341 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2343-2350 create_terrain WATER_A
>   2352-2359 create_terrain BETWEEN_TERRAIN
>   2361-2368 create_terrain BASE_TERRAIN
>   2370 if COLLAPSE
>     2371-2377 create_terrain TERRAIN_SHALLOWS
>     2379-2385 create_terrain TERRAIN_SHALLOWS
>     2387-2393 create_terrain TERRAIN_SHALLOWS
>     2395-2401 create_terrain TERRAIN_SHALLOWS
>     2403-2409 create_terrain TERRAIN_SHALLOWS
>     2411-2417 create_terrain TERRAIN_SHALLOWS
>     2419-2425 create_terrain TERRAIN_SHALLOWS
>     2427-2433 create_terrain TERRAIN_SHALLOWS
>   2434 endif of COLLAPSE
>   2436-2444 create_terrain BASE_FOREST
>   2446-2454 create_terrain BASE_FOREST
>   2456-2464 create_terrain BASE_FOREST
>   2466-2473 create_terrain BASE_FOREST_VARIATION_A
>   2475-2481 create_terrain BASE_FOREST_VARIATION_B
>   2483-2490 create_terrain BASE_BLEND_A
>   2492-2499 create_terrain BASE_BLEND_B
>   2501-2508 create_terrain BASE_BLEND_C
>   2510-2517 create_terrain BASE_BLEND_D
>   2519-2527 create_terrain WATER_B
>   2529-2536 create_terrain TERRAIN_SHALLOWS
>   2538-2545 create_terrain TERRAIN_SHALLOWS
>   2547-2577 create_terrain WATER_B
>   2579-2608 create_terrain BETWEEN_FOREST
>   2610-2617 create_terrain WATER_BLEND_A
>   2619-2626 create_terrain WATER_A
>   2628-2635 create_terrain WATER_A
>   2637-2645 create_terrain WATER_FOREST
>   2647-2654 create_terrain BASE_TERRAIN
>   2656-2688 create_terrain BETWEEN_BORDER_BLEND
>   2690-2697 create_terrain BETWEEN_TERRAIN
> 2699-2719 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 2720-6557 <OBJECTS_GENERATION>: 133 blocks, 56 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D, SYMBIOSIS_C.
>
> Actor areas that are taken: 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_WATER_ON), 501 (PH_GENERIC_ON), 101 (RELIC).
>
> Lines 2637 to 2645:
> ```rms
>   create_terrain WATER_FOREST
>   {
>     base_terrain WATER_A
>     land_percent 1
>     number_of_clumps 16
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>     terrain_mask 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 16 and is now 5. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 2637 to 2645:
```rms
  create_terrain WATER_FOREST
  {
    base_terrain WATER_A
    land_percent 1
    number_of_clumps 5
    set_scale_by_groups
    spacing_to_other_terrain_types 2
    terrain_mask 2
  }
```

---

### 10

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 3 deer here, not 4. Set the wolves from 2 to 4. The water has too few tunas.
>
> The script has 17,150 characters in 891 lines. What stands where:
> 38-42 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 43-80 <LAND_GENERATION>: 3 blocks, 0 `if`
> 81-121 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 122-891 <OBJECTS_GENERATION>: 31 blocks, 17 `if`
>   ... more ...
>   131-136 create_object VILLAGER for every player
>   138-144 create_object SCOUT for every player
>   145-167 if REGICIDE: VILLAGER, KING, CASTLE
>   169-173 dice: RELICCOOL, RELICFEW, RELICBAD
>   175-205 create_object RELIC
>   206-211 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, WHAT_IS_THAT
>   213-262 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   264-271 create_object BOAR for every player
>   272-284 if DEATH_MATCH / else
>   288-321 create_object FORAGE for every player
>   322-333 if DEATH_MATCH / else
>   337-361 create_object GOLD for every player
>   365-389 create_object GOLD for every player
>   391-415 create_object GOLD for every player
>   416-427 if DEATH_MATCH / else
>   431-455 create_object STONE for every player
>   459-482 create_object STONE for every player
>   486-494 create_object OAKTREE for every player
>   495-503 create_object OAKTREE for every player
>   505-514 create_object SHEEP for every player
>   516-525 create_object SHEEP for every player
>   527-536 create_object SHEEP for every player
>   538-547 create_object DEER for every player
>   549-558 create_object BOAR for every player
>   560-569 create_object BOAR for every player
>   573-584 create_object GOLD for every player
>   588-599 create_object GOLD for every player
>   603-614 create_object GOLD for every player
>   618-629 create_object STONE for every player
>   633-644 create_object STONE for every player
>   647-657 create_object FORAGE for every player
>   658-669 if TINY_MAP: GOLD
>   671-682 if SMALL_MAP: GOLD
>   684-696 if MEDIUM_MAP: GOLD
>   698-710 if LARGE_MAP: GOLD
>   712-724 if HUGE_MAP: GOLD
>   726-738 if GIGANTIC_MAP: GOLD
>   740-752 if TINY_MAP: STONE
>   754-766 if SMALL_MAP: STONE
>   768-780 if MEDIUM_MAP: STONE
>   782-794 if LARGE_MAP: STONE
>   796-808 if HUGE_MAP: STONE
>   810-822 if GIGANTIC_MAP: STONE
>   824-832 create_object WOLF for every player
>   834-844 create_object WOLF
>   ... more ...
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD.
>
> Lines 538 to 547:
> ```rms
> create_object DEER
> {
>   number_of_objects 4
>   number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 25
> }
> ```
>
> Lines 834 to 844:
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
> Lines 862 to 869:
> ```rms
> create_object TUNA
> {
>   number_of_objects 4
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 4
>      min_distance_group_placement 4
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object DEER`:** `number_of_objects` was 4 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object WOLF`:** `number_of_groups` was 2 and is now 4. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.
- **`create_object TUNA`:** `number_of_objects` was 4 and is now 8. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

Instead of lines 538 to 547:
```rms
create_object DEER
{
  number_of_objects 3
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 25
}
```

Instead of lines 834 to 844:
```rms
create_object WOLF
{
  number_of_groups          4
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

Instead of lines 862 to 869:
```rms
create_object TUNA
{
  number_of_objects 8
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
     min_distance_group_placement 4
}
```

---

### 11

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The berry bushes should lie 13 to 15 tiles from the town.
>
> The script has 27,362 characters in 1,284 lines. What stands where:
> 1-9 before the first section: 0 blocks, 0 `if`
> 10-13 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 14-77 <LAND_GENERATION>: 1 blocks, 0 `if`
> 78-395 <TERRAIN_GENERATION>: 6 blocks, 5 `if`
> 396-1202 <OBJECTS_GENERATION>: 42 blocks, 19 `if`
>   400-406 create_object TOWN_CENTER for every player
>   408-413 create_object VILLAGER for every player
>   415-421 create_object SCOUT for every player
>   423-428 create_object RELIC
>   432-455 if REGICIDE: VILLAGER, KING, CASTLE
>   459-470 create_object FORAGE for every player
>   474-485 create_object GOLD for every player
>   489-500 create_object GOLD for every player
>   504-515 create_object GOLD for every player
>   519-530 create_object STONE for every player
>   534-545 create_object STONE for every player
>   549-561 if TINY_MAP: GOLD
>   563-574 if SMALL_MAP: GOLD
>   576-588 if MEDIUM_MAP: GOLD
>   590-602 if LARGE_MAP: GOLD
>   604-616 if HUGE_MAP: GOLD
>   618-630 if GIGANTIC_MAP: GOLD
>   634-646 if TINY_MAP: STONE
>   648-660 if SMALL_MAP: STONE
>   662-674 if MEDIUM_MAP: STONE
>   676-688 if LARGE_MAP: STONE
>   690-702 if HUGE_MAP: STONE
>   704-716 if GIGANTIC_MAP: STONE
>   718-730 if LARGE_MAP: FORAGE
>   732-744 if HUGE_MAP: FORAGE
>   746-758 if GIGANTIC_MAP: FORAGE
>   760-768 create_object WOLF for every player
>   770-780 create_object WOLF
>   784-792 create_object SHEEP for every player
>   794-803 create_object SHEEP for every player
>   805-815 create_object DEER for every player
>   817-825 create_object BOAR for every player
>   827-834 create_object BOAR for every player
>   838-845 if GOLDENHILL / else
>   847-874 create_object RELIC
>   878-883 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, WHAT_IS_THAT
>   885-930 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   932-980 if DESERT_MAP / ALPINE_MAP / FROZEN_MAP / ASIAN_MAP / TROPICAL_MAP / ...: PALMTREE, PINETREE, SNOWPINETREE, BAMBOO_TREE and 1 more
>   984 if DESERT_MAP
>     985-991 create_object DORADO
>     992-998 create_object SNAPPER
>   999 elseif ALPINE_MAP
>     1000-1006 create_object SALMON
>     1007-1013 create_object SNAPPER
>   1014 elseif FROZEN_MAP
>   ... more ...
> 1203-1223 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1224-1233 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 1234-1284 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: STORMY_DOG = 862, WHAT_IS_THAT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, TROPICAL_MAP, FROZEN_MAP, ASIAN_MAP, ALPINE_MAP, DESERT_MAP.
>
> Lines 459 to 470:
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
>   max_distance_to_other_zones 7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 10 to 12 tiles and is now 13 to 15. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 459 to 470:
```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    13
  max_distance_to_players    15
  min_distance_group_placement  6
  max_distance_to_other_zones 7
}
```

---

### 12

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills should rise at most 2 steps, not 5.
>
> The script has 27,298 characters in 1,132 lines. What stands where:
> 1-74 before the first section: 0 blocks, 2 `if`
> 75-91 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 92-694 <LAND_GENERATION>: 6 blocks, 21 `if`
> 695-704 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   696-703 create_elevation 5
> 705-708 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 709-999 <TERRAIN_GENERATION>: 75 blocks, 0 `if`
> 1000-1016 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1017-1132 <OBJECTS_GENERATION>: 0 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 10, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 3, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_DISTANCE = 20, STONE_PRIMARY, STONE_PRIMARY_DISTANCE = 14, GOLD_TERTIARY.
>
> Lines 696 to 703:
> ```rms
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     number_of_tiles (512 * MAPSCALE_AREA)
>     number_of_clumps (32 * MAPSCALE_AREA)
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 5 and is now 2.

Instead of lines 696 to 703:
```rms
  create_elevation 2
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    number_of_tiles (512 * MAPSCALE_AREA)
    number_of_clumps (32 * MAPSCALE_AREA)
  }
```

---

### 13

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: 5 hills instead of 10.
>
> The script has 10,791 characters in 555 lines. What stands where:
> 1-7 before the first section: 0 blocks, 0 `if`
> 8-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-22 <LAND_GENERATION>: 1 blocks, 0 `if`
> 23-62 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 63-547 <OBJECTS_GENERATION>: 22 blocks, 16 `if`
> 548-555 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   549-555 create_elevation 3
>
> Lines 549 to 555:
> ```rms
> create_elevation        3
> {
>   base_terrain       LEAVES
>   number_of_clumps     10
>   number_of_tiles     600
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 10 and is now 5. `number_of_tiles` stays and is divided among them, so each hill is broader now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

Instead of lines 549 to 555:
```rms
create_elevation        3
{
  base_terrain       LEAVES
  number_of_clumps     5
  number_of_tiles     600
  set_scale_by_groups
}
```

---

### 14

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Set the circle of the players to 28 percent.
>
> The script has 82,141 characters in 2,201 lines. What stands where:
> 1-287 before the first section: 0 blocks, 2 `if`
> 288-304 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 305-521 <LAND_GENERATION>: 130 blocks, 2 `if`
>   ... more ...
>     445 create_land
>     446 create_land
>     447 create_land
>     448 create_land
>     449 create_land
>     450 create_land
>     451 create_land
>     452 create_land
>     453 create_land
>     454 create_land
>     455 create_land
>     456 create_land
>     457 create_land
>     458 create_land
>     459 create_land
>     460 create_land
>     461 create_land
>     462 create_land
>     463 create_land
>     464 create_land
>     465 create_land
>     466 create_land
>     467 create_land
>     468 create_land
>     469 create_land
>     470 create_land
>     471 create_land
>     472 create_land
>     473 create_land
>     474 create_land
>     475 create_land
>     476 create_land
>     477 create_land
>     478 create_land
>     479 create_land
>     480 create_land
>     481 create_land
>     482 create_land
>     483 create_land
>     484 create_land
>     485 create_land
>   486 endif of COLLAPSE
>   488-497 if KING_OT_HILL
>   499-512 create_land
>   514-520 create_player_lands
> 522-558 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 559-562 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 563-1498 <TERRAIN_GENERATION>: 108 blocks, 0 `if`
> 1499-2201 <OBJECTS_GENERATION>: 16 blocks, 13 `if`
>
> Names that exist: AESTHETICS, LIMITED_LUMBER_CAMPS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, STRAGGLER_GROUPS = 16, LUREABLE_SPACING = 12, LUREABLE_DISTANCE = 12, HUNTABLE_SMALL_CAA_A = 7000, HUNTABLE_CAA_A = 7000, HUNTABLE_SMALL_DISTANCE = 12, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_DISTANCE = 12, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 4.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1045 (HUNTABLE_B), 1500 (RELIC), 8000 (PAGODA_B), 8001 (RUGS), 8002 (BARRELS), 8004 (PLANT_WEEDS), 8003 (ROCK), 0 (STUMP).
>
> Lines 514 to 520:
> ```rms
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     land_percent 0
>     base_size 14
>     circle_radius 32 0
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `circle_radius` was 32 and is now 28: percent of the map's width, from the middle to each player. So they stand closer together, and fighting begins sooner.

Instead of lines 514 to 520:
```rms
  create_player_lands
  {
    terrain_type SPAWN_TERRAIN
    land_percent 0
    base_size 14
    circle_radius 28 0
  }
```

---

### 15

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep the relics 21 tiles apart.
>
> The script has 26,408 characters in 964 lines. What stands where:
> 1-25 before the first section: 0 blocks, 0 `if`
> 26-56 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 57-90 <LAND_GENERATION>: 5 blocks, 0 `if`
> 91-108 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 109-203 <TERRAIN_GENERATION>: 10 blocks, 0 `if`
> 204-964 <OBJECTS_GENERATION>: 41 blocks, 12 `if`
>   ... more ...
>     619 actor_area_to_place_in 11
>     620 place_on_forest_zone
>     621 actor_area 2
>     622 actor_area_radius 0
>     623 avoid_actor_area 2
>     624 }
>     625-627 if EQUALITY_C / else: LUMBERJACK_MALE, LUMBERJACK_FEMALE
>     628 {
>     629 set_place_for_every_player
>     630 actor_area_to_place_in 11
>     631 place_on_forest_zone
>     632 actor_area 2
>     633 actor_area_radius 0
>     634 avoid_actor_area 2
>     635 min_distance_group_placement 3
>     636 }
>     638-653 create_object HOUSE for every player
>   654 endif of EW_DARK
>   656 if EW_DARK
>   657 else
>     660-670 create_object SHEEP for every player
>     671-675 create_object SHEEP for every player
>     677-687 create_object BOAR for every player
>     690-712 create_object SHEEP for every player
>     713-735 create_object SHEEP for every player
>   737 endif of EW_DARK
>   740-753 create_object FORAGE for every player
>   756-771 create_object GOLD for every player
>   772-786 create_object GOLD for every player
>   789-802 create_object STONE for every player
>   804-831 create_object DEER for every player
>   833-848 create_object WOLF for every player
>   851-858 create_object DLC_DEADTREE for every player
>   860-871 create_object DLC_DEADTREE for every player
>   873-878 create_object DLC_DEADTREE
>   880-887 create_object GRAVE
>   889-896 create_object SKELETON
>   898-904 create_object RUINS
>   906-912 create_object RUINED_TEMPLE
>   914-919 create_object DLC_DEADTREE
>   921-928 create_object RELIC
>   930-939 create_object GOLD
>   941-950 create_object STONE
>   952-958 create_object DLC_ANIMALSKELETON
>   961-964 create_object DLC_VULTURE
>
> Names that exist: EQUALITY_C, EQUALITY_B, EQUALITY_A, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_REVEALER = 851, EW_DARK, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, S_STRAGGLER = 1250.
>
> Actor areas that are taken: 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 5100 (PH_NEUTRAL_OFF), 5101 (PH_NEUTRAL_OFF), 5103 (PH_NEUTRAL_OFF), 5104 (PH_NEUTRAL_OFF), 20 (HERDABLE_A), 1113 (HERDABLE_A), 21 (HERDABLE_B), 30 (LUREABLE_A), 2 (PH_PLAYER_OFF), 11 (S_STRAGGLER), 1300 (HOUSE), 6 (SHEEP), 10012 (GOLD).
>
> Lines 921 to 928:
> ```rms
> create_object RELIC {
>   number_of_objects 8
>   set_gaia_object_only
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 15
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `temp_min_distance_group_placement` was 15 and is now 21. It keeps the relics apart from each other, and troubles nothing that is placed later.

Instead of lines 921 to 928:
```rms
create_object RELIC {
  number_of_objects 8
  set_gaia_object_only
  terrain_to_place_on LEAVES
  set_scaling_to_map_size
  min_distance_group_placement 3
  temp_min_distance_group_placement 21
}
```

---

### 16

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `BASE_FOREST` from 10 to 15 percent.
>
> The script has 187,436 characters in 6,397 lines. What stands where:
> 1-1898 before the first section: 0 blocks, 76 `if`
> 1899-2217 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2218-2258 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2259-2289 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2290-2532 <TERRAIN_GENERATION>: 23 blocks, 2 `if`
>   2291-2307 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2309-2315 create_terrain BASE_TERRAIN
>   2317-2323 create_terrain BASE_PLACEHOLDER
>   2325-2331 create_terrain BASE_EDGE
>   2333-2338 create_terrain BASE_TERRAIN
>   2340-2346 create_terrain BASE_PLACEHOLDER
>   2348-2354 create_terrain SNOW
>   2356-2363 create_terrain SNOW_STRONG
>   2365-2370 create_terrain BASE_TERRAIN
>   2372-2378 create_terrain BASE_PLACEHOLDER
>   2380-2387 create_terrain SNOW_LIGHT
>   2389-2394 create_terrain BASE_TERRAIN
>   2396-2404 create_terrain BASE_TERRAIN
>   2406-2428 if KING_OT_HILL / else: WATER_A, WATER_B
>   2430-2438 create_terrain MIDDLE_BLEND
>   2440-2448 create_terrain SPAWN_BLEND
>   2450-2458 create_terrain SPAWN_BLEND
>   2460-2468 create_terrain BASE_FOREST
>   2470-2477 create_terrain BASE_FOREST_VARIATION_A
>   2479-2486 create_terrain BASE_FOREST_VARIATION_B
>   2488-2495 create_terrain BASE_FOREST_VARIATION_C
>   2497-2504 create_terrain SNOW_LIGHT
>   2506-2513 create_terrain BASE_BLEND_A
>   2515-2522 create_terrain BASE_BLEND_B
>   2524-2531 create_terrain BASE_BLEND_C
> 2533-2543 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2544-6397 <OBJECTS_GENERATION>: 121 blocks, 50 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, DEAD_FISH_TRAP = 278, CORNER_PIECE = 1093.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 2460 to 2468:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 10
>     number_of_clumps 16
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 4
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 10 and is now 15. It is a share of the whole map, divided among the clumps, and only ground of `BASE_TERRAIN` can become wood.

Instead of lines 2460 to 2468:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 15
    number_of_clumps 16
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 4
  }
```

---

### 17

> **They ask:** There is too little wood. Look at `FOREST`.
>
> > *[Map of 11,818 characters, whole in the lesson itself.]*

**Vitruvius:** `land_percent` was 15 and is now 17. It is a share of the whole map, divided among the clumps, and only ground of `GRASS3` can become wood. The number is my choice; change it as you like.

This goes out:

```rms
create_terrain FOREST
{
  base_terrain GRASS3
  land_percent 15
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

and this comes in:

```rms
create_terrain FOREST
{
  base_terrain GRASS3
  land_percent 17
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

All else stays as it was. I have read it, not played it.

---

### 18

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The water has too few snappers. Change the tunas from 5 to 2.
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
>   1328-1338 create_object WILD_CAMEL
>   ... more ...
>
> Names that exist: GRASS_PATCH = 709, WILD_CAMEL = 835, ZEBRA = 65, GOAT = 594, ORANGE_BUSH = 59, DESERT_TREE_B = 351, DESERT_TREE_A = 351, IBEX = 65, COW = 594, SNOW_TREE_A = 413, SNOW_LEAVES = 34, JUNK_SHIP = 15, OUTLAW = 158, PERCH = 53, M_LUMBERJACK = 123, F_LUMBERJACK = 218.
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
> Lines 1199 to 1204:
> ```rms
> create_object TUNA
> {
>   number_of_objects 5
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 6
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object SNAPPER`:** `number_of_objects` was 5 and is now 10. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.
- **`create_object TUNA`:** `number_of_objects` was 5 and is now 2. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 1192 to 1197:
```rms
create_object SNAPPER
{
  number_of_objects 10
  set_scaling_to_map_size
  temp_min_distance_group_placement 6
}
```

Instead of lines 1199 to 1204:
```rms
create_object TUNA
{
  number_of_objects 2
  set_scaling_to_map_size
  temp_min_distance_group_placement 6
}
```

---

### 19

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change the dorados from 4 to 6.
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
> Lines 360 to 366:
> ```rms
> create_object DORADO
> {
>   number_of_objects                   4
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 4 and is now 6. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 360 to 366:
```rms
create_object DORADO
{
  number_of_objects                   6
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
}
```

---

### 20

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little land of their own.
>
> The script has 18,168 characters in 913 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-59 <LAND_GENERATION>: 4 blocks, 0 `if`
>   9 base_terrain SHALLOW
>   11-19 create_player_lands
>   21-32 create_land
>   34-45 create_land
>   47-58 create_land
> 60-136 <TERRAIN_GENERATION>: 8 blocks, 0 `if`
> 137-913 <OBJECTS_GENERATION>: 24 blocks, 29 `if`
>
> Names that exist: PINE__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 11 to 19:
> ```rms
> create_player_lands
> {
> terrain_type GRASS
> land_percent 14
> base_size 14
> border_fuzziness 15
> set_zone_by_team
> other_zone_avoidance_distance 6
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 14 and is now 24. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

Instead of lines 11 to 19:
```rms
create_player_lands
{
terrain_type GRASS
land_percent 24
base_size 14
border_fuzziness 15
set_zone_by_team
other_zone_avoidance_distance 6
}
```

---

### 21

> **They ask:** No wolves within 45 tiles of a town.
>
> > *[Map of 5,372 characters, whole in the lesson itself.]*

**Vitruvius:** `min_distance_to_players` was 40 and is now 45. They begin that far away; they may still walk nearer.

This goes out:

```rms
create_object WOLF
{
number_of_groups 3
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
min_distance_to_players 40
}
```

and this comes in:

```rms
create_object WOLF
{
number_of_groups 3
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
min_distance_to_players 45
}
```

All else stays as it was. I have read it, not played it.

---

[Next page](tune_v1_02.md)
