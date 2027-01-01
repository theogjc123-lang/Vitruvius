# For the next class: small wishes about a real map, number by number, page 23 of 30

### 480

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 4 berry bushes here, not 6. Every player should have 3 gold piles here, not 5.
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
> Lines 557 to 568:
> ```rms
> create_object FORAGE
> {
>   number_of_objects        6
>   group_placement_radius      3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      10
>   max_distance_to_players      12
>   min_distance_group_placement  3
>   max_distance_to_other_zones  7
> }
> ```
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

**Vitruvius:** - **`create_object FORAGE`:** `number_of_objects` was 6 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object GOLD`:** `number_of_objects` was 5 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 557 to 568:
```rms
create_object FORAGE
{
  number_of_objects        4
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      12
  min_distance_group_placement  3
  max_distance_to_other_zones  7
}
```

Instead of lines 583 to 594:
```rms
create_object GOLD
{
  number_of_objects        3
  group_placement_radius      3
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

### 481

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 39 percent of the map, not 30.
>
> The script has 17,465 characters in 851 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-16 <LAND_GENERATION>: 1 blocks, 0 `if`
>   8 base_terrain DIRT
>   9-15 create_player_lands
> 17-65 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 66-851 <OBJECTS_GENERATION>: 24 blocks, 29 `if`
>
> Names that exist: PALM__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 9 to 15:
> ```rms
> create_player_lands
> {
>  terrain_type DIRT
>  land_percent 30
>  base_size 13
>  border_fuzziness 10
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 30 and is now 39. That is for all players together: with eight, each has an eighth of it.

Instead of lines 9 to 15:
```rms
create_player_lands
{
 terrain_type DIRT
 land_percent 39
 base_size 13
 border_fuzziness 10
}
```

---

### 482

> **They ask:** Change the shore fishs from 35 to 70. The water has too few tunas. Change the salmons from 15 to 22.
>
> > *[Map of 8,756 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object SHORE_FISH`:** `number_of_objects` was 35 and is now 70. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.
- **`create_object TUNA`:** `number_of_objects` was 15 and is now 22. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.
- **`create_object SALMON`:** `number_of_objects` was 15 and is now 22. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

**1.** This goes out:

```rms
create_object SHORE_FISH
{
  number_of_objects              35
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement    2
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
  number_of_objects              70
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_group_placement    2
}
```

**2.** This goes out:

```rms
create_object TUNA
{
  terrain_to_place_on      WATER
  number_of_objects              15
  set_gaia_object_only
  max_distance_to_other_zones    2
  set_scaling_to_map_size
}
```

and this comes in:

```rms
create_object TUNA
{
  terrain_to_place_on      WATER
  number_of_objects              22
  set_gaia_object_only
  max_distance_to_other_zones    2
  set_scaling_to_map_size
}
```

**3.** This goes out:

```rms
create_object SALMON
{
  terrain_to_place_on      WATER
  number_of_objects              15
  set_gaia_object_only
  max_distance_to_other_zones    2
  set_scaling_to_map_size
}
```

and this comes in:

```rms
create_object SALMON
{
  terrain_to_place_on      WATER
  number_of_objects              22
  set_gaia_object_only
  max_distance_to_other_zones    2
  set_scaling_to_map_size
}
```

All else stays as it was. I have read it, not played it.

---

### 483

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 20 to 24 tiles from the town.
>
> The script has 5,372 characters in 316 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-38 <LAND_GENERATION>: 2 blocks, 0 `if`
> 39-49 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 50-306 <OBJECTS_GENERATION>: 21 blocks, 1 `if`
>   52-60 create_object PINETREE for every player
>   62-70 create_object PINETREE for every player
>   72-78 create_object PINETREE
>   80-86 create_object TOWN_CENTER for every player
>   88-93 create_object VILLAGER for every player
>   95-101 create_object SCOUT for every player
>   103-127 if REGICIDE: VILLAGER, KING, CASTLE
>   129-137 create_object SHEEP for every player
>   139-149 create_object SHEEP for every player
>   151-160 create_object DEER for every player
>   162-171 create_object BOAR for every player
>   173-181 create_object BOAR for every player
>   183-193 create_object FORAGE for every player
>   195-206 create_object GOLD for every player
>   208-219 create_object STONE for every player
>   221-232 create_object GOLD for every player
>   234-245 create_object GOLD for every player
>   247-258 create_object STONE for every player
>   260-272 create_object GOLD
>   274-286 create_object STONE
>   288-297 create_object WOLF
>   299-305 create_object RELIC
> 307-316 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Lines 151 to 160:
> ```rms
> create_object DEER
> {
> number_of_objects 4
> group_placement_radius 3
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 16
> max_distance_to_players 20
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 16 to 20 tiles and is now 20 to 24. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 151 to 160:
```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 20
max_distance_to_players 24
}
```

---

### 484

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The woods are too thick. Look at `JUNGLE`.
>
> The script has 15,047 characters in 750 lines. What stands where:
> 2-9 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 10-59 <LAND_GENERATION>: 5 blocks, 0 `if`
> 60-75 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 76-107 <TERRAIN_GENERATION>: 3 blocks, 1 `if`
>   77-85 create_terrain JUNGLE
>   86-93 create_terrain LAVA
>   94-100 create_terrain GRASS3
>   100 #define STANDARD_RESOURCES
>   101-103 if TINY_MAP / SMALL_MAP
>   104 #define TEAM_RANDOM
> 108-750 <OBJECTS_GENERATION>: 22 blocks, 28 `if`
>
> Names that exist: JUNGLE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 77 to 85:
> ```rms
> create_terrain JUNGLE
> {
>   base_terrain GRASS2
>   land_percent 15
>   number_of_clumps 32
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 15 and is now 13. It is a share of the whole map, divided among the clumps, and only ground of `GRASS2` can become wood. The number is my choice; change it as you like.

Instead of lines 77 to 85:
```rms
create_terrain JUNGLE
{
  base_terrain GRASS2
  land_percent 13
  number_of_clumps 32
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

---

### 485

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little land of their own.
>
> The script has 46,791 characters in 1,746 lines. What stands where:
> 1-637 before the first section: 0 blocks, 37 `if`
> 638-675 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 676-769 <LAND_GENERATION>: 1 blocks, 5 `if`
>   678 base_terrain WATER
>   680-687 create_player_lands
>   690-692 dice: ISLAND_25
>   693-695 dice: ISLAND_26
>   696-698 dice: ISLAND_27
>   700-714 if ISLAND_25
>   716-730 if ISLAND_26
>   732-746 if ISLAND_27
>   748-751 if KING_OT_HILL / CAPTURE_THE_RELIC / CAPTURE_RELICS
>   752 #const ROAD_KOTH 40
>   753-767 if SPECIAL_CENTER
> 770-811 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 812-1003 <TERRAIN_GENERATION>: 18 blocks, 1 `if`
> 1004-1107 <CONNECTION_GENERATION>: 4 blocks, 1 `if`
> 1108-1746 <OBJECTS_GENERATION>: 34 blocks, 4 `if`
>
> Names that exist: MASKING_UNIT = 127, OUTLAW = 158, REED_TREE = 1350, BEACH_ICY = 37, ROAD_KOTH = 40, SPECIAL_CENTER, ISLAND_27, ISLAND_26, ISLAND_25, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, PREDATOR_TYPE = 126, DEER_TYPE = 65, BOAR_TYPE = 48.
>
> Lines 680 to 687:
> ```rms
> create_player_lands
> {
>   terrain_type  LEAF_TYPE
>   land_percent  85
>   base_size    12
>   set_zone_randomly
>   other_zone_avoidance_distance    7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 85 and is now 95. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

Instead of lines 680 to 687:
```rms
create_player_lands
{
  terrain_type  LEAF_TYPE
  land_percent  95
  base_size    12
  set_zone_randomly
  other_zone_avoidance_distance    7
}
```

---

### 486

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 59 percent of the map, not 85.
>
> The script has 46,797 characters in 1,748 lines. What stands where:
> 1-639 before the first section: 0 blocks, 37 `if`
> 640-677 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 678-771 <LAND_GENERATION>: 1 blocks, 5 `if`
>   680 base_terrain WATER
>   682-689 create_player_lands
>   692-694 dice: ISLAND_25
>   695-697 dice: ISLAND_26
>   698-700 dice: ISLAND_27
>   702-716 if ISLAND_25
>   718-732 if ISLAND_26
>   734-748 if ISLAND_27
>   750-753 if KING_OT_HILL / CAPTURE_THE_RELIC / CAPTURE_RELICS
>   754 #const ROAD_KOTH 40
>   755-769 if SPECIAL_CENTER
> 772-813 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 814-1005 <TERRAIN_GENERATION>: 18 blocks, 1 `if`
> 1006-1109 <CONNECTION_GENERATION>: 4 blocks, 1 `if`
> 1110-1748 <OBJECTS_GENERATION>: 34 blocks, 4 `if`
>
> Names that exist: MASKING_UNIT = 127, OUTLAW = 158, REED_TREE = 1350, BEACH_ICY = 37, ROAD_KOTH = 40, SPECIAL_CENTER, ISLAND_27, ISLAND_26, ISLAND_25, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, PREDATOR_TYPE = 126, DEER_TYPE = 65, BOAR_TYPE = 48.
>
> Lines 682 to 689:
> ```rms
> create_player_lands
> {
>   terrain_type  LEAF_TYPE
>   land_percent  85
>   base_size    12
>   set_zone_randomly
>   other_zone_avoidance_distance    7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 85 and is now 59. That is for all players together: with eight, each has an eighth of it.

Instead of lines 682 to 689:
```rms
create_player_lands
{
  terrain_type  LEAF_TYPE
  land_percent  59
  base_size    12
  set_zone_randomly
  other_zone_avoidance_distance    7
}
```

---

### 487

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills should rise at most 2 steps, not 7.
>
> The script has 11,037 characters in 580 lines. What stands where:
> 4-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-81 <LAND_GENERATION>: 5 blocks, 0 `if`
> 82-118 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 119-547 <OBJECTS_GENERATION>: 27 blocks, 1 `if`
> 548-559 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   550-558 create_elevation 7
> 560-580 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, SY_HIPPOS_BELLY.
>
> Lines 550 to 558:
> ```rms
> create_elevation 7
> {
>      base_terrain DIRT
>      number_of_clumps 30
>      number_of_tiles 9500
>      set_scale_by_groups
>      set_scale_by_size
>      spacing 4
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 7 and is now 2.

Instead of lines 550 to 558:
```rms
create_elevation 2
{
     base_terrain DIRT
     number_of_clumps 30
     number_of_tiles 9500
     set_scale_by_groups
     set_scale_by_size
     spacing 4
}
```

---

### 488

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players start too near to the middle. The hills should rise at most 2 steps, not 3.
>
> The script has 58,694 characters in 2,109 lines. What stands where:
> 1-375 before the first section: 0 blocks, 3 `if`
> 376-400 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 401-582 <LAND_GENERATION>: 2 blocks, 10 `if`
>   402 base_terrain WATER_SHALLOW
>   404-411 create_land
>   413 #include_drs includes/mainland.inc
>   415-417 dice: MIDDLE_POND
>   419 if NOMAD_START
>     420-464 if 1_PLAYER_GAME / 2_PLAYER_GAME / 3_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / ...
>     466-475 if GENERATE_LAND_1
>     477-486 if GENERATE_LAND_2
>     488-497 if GENERATE_LAND_3
>     499-508 if GENERATE_LAND_4
>     510-519 if GENERATE_LAND_5
>     521-530 if GENERATE_LAND_6
>     532-541 if GENERATE_LAND_7
>     543-552 if GENERATE_LAND_8
>   553 else
>     554-560 create_player_lands
>   561 endif of NOMAD_START
>   563-581 if MIDDLE_POND
> 583-592 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   584-591 create_elevation 3
> 593-596 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 597-1188 <TERRAIN_GENERATION>: 51 blocks, 5 `if`
> 1189-2109 <OBJECTS_GENERATION>: 20 blocks, 7 `if`
>
> Names that exist: TROPICAL_ROCKS, AESTHETICS, EXTRA_STUFF, RELIC_DISTANCE = 0, RELIC_TYPE_UNRESTRICTED, STRAGGLER_DISTANCE = 0, STRAGGLER_GROUPS = 16, SALTWATER_PLACEMENT_ID = 7000, SALTWATER_SPACING = 11, FRESHWATER_COUNT = 0, HUNTABLE_NEUTRAL_SMALL_COUNT = 1024, HERDABLE_NEUTRAL_GROUPS = 1024, HERDABLE_NEUTRAL_COUNT = 1, HERDABLE_NEUTRAL_SMALL_GROUPS = 0, HERDABLE_NEUTRAL_SMALL_COUNT = 0, FORAGE_BUSH_NEUTRAL_SIZE = 5.
>
> Actor areas that are taken: 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1030 (HERDABLE_SMALL_B), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B), 1241 (PLACEHOLDER_WATER_TILE), 1310 (STRAGGLER_COASTAL), 8000 (SEA_ROCKS_A), 7002 (AESTHETIC_B), 7003 (AESTHETIC_B), 7004 (PLACEHOLDER_WATER_TILE).
>
> Lines 554 to 560:
> ```rms
>     create_player_lands
>     {
>       terrain_type MAINLAND_TERRAIN
>       number_of_tiles 0
>       base_size 0
>       circle_radius 24 1
>     }
> ```
>
> Lines 584 to 591:
> ```rms
>   create_elevation 3
>   {
>     enable_balanced_elevation
>     base_terrain MAINLAND_TERRAIN
>
>     number_of_tiles (256 * MAPSCALE_AREA)
>     number_of_clumps (12 * MAPSCALE_AREA)
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_player_lands`:** `circle_radius` was 24 and is now 29: percent of the map's width, from the middle to each player. So they stand nearer to the edge, and the middle grows. The number is my choice; change it as you like.
- **`create_elevation 3`:** the number behind `create_elevation` is the greatest height. It was 3 and is now 2.

Instead of lines 554 to 560:
```rms
    create_player_lands
    {
      terrain_type MAINLAND_TERRAIN
      number_of_tiles 0
      base_size 0
      circle_radius 29 1
    }
```

Instead of lines 584 to 591:
```rms
  create_elevation 2
  {
    enable_balanced_elevation
    base_terrain MAINLAND_TERRAIN

    number_of_tiles (256 * MAPSCALE_AREA)
    number_of_clumps (12 * MAPSCALE_AREA)
  }
```

---

### 489

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the gold farther from the towns.
>
> The script has 20,399 characters in 944 lines. What stands where:
> 1-10 before the first section: 0 blocks, 0 `if`
> 11-15 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 16-269 <LAND_GENERATION>: 3 blocks, 4 `if`
> 270-384 <TERRAIN_GENERATION>: 2 blocks, 3 `if`
> 385-944 <OBJECTS_GENERATION>: 26 blocks, 7 `if`
>   389-395 create_object TOWN_CENTER for every player
>   397-402 create_object VILLAGER for every player
>   404-410 create_object SCOUT for every player
>   412-417 create_object RELIC
>   421-444 if REGICIDE: VILLAGER, KING, CASTLE
>   448-459 create_object FORAGE for every player
>   463-475 create_object GOLD for every player
>   479-491 create_object STONE for every player
>   495-503 create_object SHEEP for every player
>   505-514 create_object SHEEP for every player
>   516-526 create_object DEER for every player
>   528-536 create_object BOAR for every player
>   538-545 create_object BOAR for every player
>   547 if DESERT_MAP
>     548-556 create_object PALMTREE for every player
>     557-565 create_object PALMTREE for every player
>   566 elseif ALPINE_MAP
>     567-575 create_object PINETREE for every player
>     576-584 create_object PINETREE for every player
>   585 elseif ASIAN_MAP
>     586-594 create_object BAMBOO_TREE for every player
>     595-603 create_object PINETREE for every player
>   604 else
>     605-613 create_object OAKTREE for every player
>     614-622 create_object OAKTREE for every player
>   623 endif of DESERT_MAP
>   625-629 create_object HAWK
>   631-683 if DESERT_MAP / ALPINE_MAP / else: DORADO, SNAPPER, SALMON, TUNA
>   685-691 create_object SHORE_FISH
>   693-701 create_object MARLIN1
>   703-712 create_object MARLIN2
>   717-725 create_object GOLD
>   727-734 create_object STONE
>   737-767 if MEDIUM_MAP: GOLD, STONE
>   770-810 if LARGE_MAP: GOLD, STONE
>   813-863 if HUGE_MAP: GOLD, STONE
>   866-916 if GIGANTIC_MAP: GOLD, STONE
>   920-944 if DESERT_MAP / ALPINE_MAP / else: PALMTREE, PINETREE, OAKTREE
>
> Names that exist: ALPINE_MAP, DESERT_MAP.
>
> Lines 463 to 475:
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
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 12 to 28 tiles and is now 15 to 31. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 463 to 475:
```rms
create_object GOLD
{
  number_of_groups           2
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    15
  max_distance_to_players    31
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

---

### 490

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `PALM_DESERT` should stand in 18 pieces, not 9.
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

**Vitruvius:** `number_of_clumps` was 9 and is now 18. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 89 to 97:
```rms
create_terrain PALM_DESERT
{
  base_terrain DIRT
  spacing_to_other_terrain_types 5
  land_percent 12
  number_of_clumps 18
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 491

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 84 percent of the map, not 65.
>
> The script has 16,363 characters in 788 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-21 <LAND_GENERATION>: 1 blocks, 0 `if`
>   8 base_terrain FOREST
>   10-19 create_player_lands
> 22-33 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 34-788 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 10 to 19:
> ```rms
> create_player_lands
> {
>   terrain_type  GRASS
>   land_percent                     65
>   base_size                        13
>   border_fuzziness                 15
>   other_zone_avoidance_distance    8
>   clumping_factor                  10
>   zone 1
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 65 and is now 84. That is for all players together: with eight, each has an eighth of it.

Instead of lines 10 to 19:
```rms
create_player_lands
{
  terrain_type  GRASS
  land_percent                     84
  base_size                        13
  border_fuzziness                 15
  other_zone_avoidance_distance    8
  clumping_factor                  10
  zone 1
}
```

---

### 492

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want fewer but larger woods. Look at `FOREST_BASE`.
>
> The script has 178,252 characters in 6,134 lines. What stands where:
> 1-1890 before the first section: 0 blocks, 75 `if`
> 1891-2177 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2178-2224 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2225-2273 <ELEVATION_GENERATION>: 6 blocks, 0 `if`
> 2274-2455 <TERRAIN_GENERATION>: 18 blocks, 1 `if`
>   2275-2291 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2293-2299 create_terrain MIDDLE_SLOPE
>   2301-2308 create_terrain BASE_TOP
>   2310-2316 create_terrain BASE_TOP
>   2318-2326 create_terrain FOREST_BASE
>   2328-2334 create_terrain MIDDLE_TERRAIN
>   2336-2344 create_terrain FOREST_MIDDLE
>   2346-2353 create_terrain BASE_BLEND_A
>   2355-2362 create_terrain BASE_BLEND_B
>   2364-2371 create_terrain BASE_BLEND_C
>   2373-2380 create_terrain MIDDLE_BLEND_A
>   2382-2389 create_terrain MIDDLE_BLEND_B
>   2391-2398 create_terrain MIDDLE_BLEND_C
>   2400-2408 create_terrain SLOPE_BLEND
>   2410-2418 create_terrain MIDDLE_TERRAIN
>   2420-2427 create_terrain SLOPE_BLEND
>   2429-2436 create_terrain MIDDLE_TERRAIN
>   2438-2445 create_terrain SNOW_LIGHT
>   2447-2454 create_terrain SNOW_LIGHT
> 2456-2466 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2467-6134 <OBJECTS_GENERATION>: 114 blocks, 54 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D, SYMBIOSIS_C.
>
> Actor areas that are taken: 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 2318 to 2326:
> ```rms
>   create_terrain FOREST_BASE
>   {
>     base_terrain BASE_TOP
>     land_percent 8
>     number_of_clumps 24
>     clumping_factor 80
>     set_scale_by_groups
>     set_avoid_player_start_areas
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 24 and is now 12. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 2318 to 2326:
```rms
  create_terrain FOREST_BASE
  {
    base_terrain BASE_TOP
    land_percent 8
    number_of_clumps 12
    clumping_factor 80
    set_scale_by_groups
    set_avoid_player_start_areas
  }
```

---

### 493

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `BASE_FOREST` should stand in 8 pieces, not 24.
>
> The script has 55,549 characters in 1,866 lines. What stands where:
> 1-78 before the first section: 0 blocks, 2 `if`
> 79-95 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 96-872 <LAND_GENERATION>: 52 blocks, 8 `if`
> 873-891 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 892-895 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 896-1302 <TERRAIN_GENERATION>: 72 blocks, 0 `if`
>   ... more ...
>   950-956 create_terrain PLACEHOLDER_TERRAIN_E
>   958-964 create_terrain PLACEHOLDER_TERRAIN_E
>   966-972 create_terrain PLACEHOLDER_TERRAIN_E
>   974-981 create_terrain WATER_SHALLOW
>   983-989 create_terrain SHALLOWS
>   991-997 create_terrain WATER_SHALLOW
>   999-1006 create_terrain PLACEHOLDER_TERRAIN_E
>   1008-1015 create_terrain WATER_SHALLOW
>   1017-1023 create_terrain SHALLOWS
>   1025-1031 create_terrain WATER_SHALLOW
>   1033-1040 create_terrain LOCH_TERRAIN
>   1042-1049 create_terrain BASE_TERRAIN
>   1051-1058 create_terrain PLACEHOLDER_TERRAIN_A
>   1060-1066 create_terrain SEABED_TERRAIN
>   1068-1074 create_terrain SEABED_TERRAIN
>   1076-1082 create_terrain WATER_SHALLOW
>   1084-1091 create_terrain PLACEHOLDER_TERRAIN_A
>   1093-1099 create_terrain SHALLOWS
>   1101-1107 create_terrain SHALLOWS
>   1109-1115 create_terrain WATER_SHALLOW
>   1117-1125 create_terrain WATER_MEDIUM
>   1127-1134 create_terrain PLACEHOLDER_TERRAIN_A
>   1136-1143 create_terrain LOCH_TERRAIN
>   1145-1152 create_terrain LOCH_TERRAIN
>   1154-1160 create_terrain LOCH_TERRAIN
>   1162-1168 create_terrain LOCH_TERRAIN
>   1170 create_terrain SPAWN_TERRAIN
>   1171 create_terrain SPAWN_TERRAIN
>   1172 create_terrain SPAWN_TERRAIN
>   1173 create_terrain SPAWN_TERRAIN
>   1174 create_terrain SPAWN_TERRAIN
>   1175 create_terrain SPAWN_TERRAIN
>   1176 create_terrain SPAWN_TERRAIN
>   1177 create_terrain SPAWN_TERRAIN
>   1179-1189 create_terrain BASE_FOREST
>   1191-1198 create_terrain BASE_BLEND_A
>   1200-1207 create_terrain BASE_BLEND_B
>   1209-1216 create_terrain BASE_BLEND_C
>   1218-1225 create_terrain BASE_BLEND_D
>   1227-1234 create_terrain BASE_BLEND_E
>   1236-1244 create_terrain LOCH_BLEND_A
>   1246-1254 create_terrain LOCH_BLEND_B
>   1256-1264 create_terrain LOCH_BLEND_C
>   1266-1274 create_terrain LOCH_BLEND_D
>   1276-1284 create_terrain LOCH_BLEND_D
> 1303-1866 <OBJECTS_GENERATION>: 18 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 1024, HUNTABLE_SMALL_PLACEMENT_ID = 10205, HUNTABLE_SMALL_TIGHT_GROUPING, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 6, HERDABLE_CAA_A = 7003, HERDABLE_STARTING_COUNT_FOUR, STONE_PRIMARY, STONE_PRIMARY_ZONE_DISTANCE = 14, GOLD_SECONDARY, GOLD_SECONDARY_ZONE_DISTANCE = 14, GOLD_PRIMARY.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 7003 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1500 (RELIC), 8000 (ROCK_A), 8001 (ROCK_A), 8002 (ROCK_A), 8003 (PLACEHOLDER_GENERIC).
>
> Lines 1179 to 1189:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 24
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_specific_terrain LOCH_TERRAIN 4
>     spacing_to_specific_terrain LOCH_FOREST 4
>     terrain_mask 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 24 and is now 8. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 1179 to 1189:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 8
    number_of_clumps 8
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_specific_terrain LOCH_TERRAIN 4
    spacing_to_specific_terrain LOCH_FOREST 4
    terrain_mask 2
  }
```

---

### 494

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills are too high.
>
> The script has 7,176 characters in 374 lines. What stands where:
> 4-21 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 22-46 <LAND_GENERATION>: 2 blocks, 0 `if`
> 47-65 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
> 66-364 <OBJECTS_GENERATION>: 17 blocks, 1 `if`
> 365-374 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   367-374 create_elevation 6
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, LAND = 6, STRIP = 14, ISLAND = 14, SY_HOUSE_BOAT.
>
> Lines 367 to 374:
> ```rms
> create_elevation 6
> {
>   base_terrain LAND
>   number_of_tiles 500
>   number_of_clumps 10
>   set_scale_by_size
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 6 and is now 3. The number is my choice; change it as you like.

Instead of lines 367 to 374:
```rms
create_elevation 3
{
  base_terrain LAND
  number_of_tiles 500
  number_of_clumps 10
  set_scale_by_size
  set_scale_by_groups
}
```

---

### 495

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Fewer relics, please.
>
> The script has 27,899 characters in 1,037 lines. What stands where:
> 1-32 before the first section: 0 blocks, 0 `if`
> 33-51 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 52-77 <LAND_GENERATION>: 2 blocks, 0 `if`
> 78-104 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 105-181 <TERRAIN_GENERATION>: 51 blocks, 0 `if`
> 182-1037 <OBJECTS_GENERATION>: 70 blocks, 3 `if`
>   ... more ...
>   585 if EMPIRE_WARS
>   586 else
>     587-592 create_object DRY_BUSH for every player
>     593-599 create_object VILLAGER for every player
>     600-607 create_object MULE_CART for every player
>     608-610 if REGICIDE / else: KING, CAMEL_SCOUT
>     611 {
>     612 set_place_for_every_player
>     613 min_distance_to_players 3
>     614 min_distance_group_placement 1
>     615 actor_area_to_place_in 2
>     616 avoid_actor_area 1
>     617 actor_area 3
>     618 actor_area_radius 2
>     619 }
>     620-630 create_object DLC_GOAT for every player
>     631-642 create_object DLC_GOAT for every player
>     645-659 create_object REED_TREE for every player
>     661-670 create_object CRATER for every player
>     673-687 create_object DLC_ORANGEBUSH for every player
>     690-707 create_object GOLD for every player
>   708 endif of EMPIRE_WARS
>   711-731 create_object STONE for every player
>   733-761 if EMPIRE_WARS / else: DLC_GOAT, DLC_IBEX
>   764-777 create_object REED_TREE
>   779-787 create_object CRATER
>   790-804 create_object RELIC
>   805-815 create_object TENT_A
>   816-824 create_object TENT_B
>   825-833 create_object TENT_C
>   834-842 create_object TENT_D
>   843-851 create_object TENT_E
>   853-861 create_object LIGHT_CAVALRY
>   862-870 create_object LIGHT_CAVALRY
>   871-879 create_object CAVALRY_ARCHER
>   880-888 create_object EASTERN_SWORDSMAN
>   889-897 create_object ARCHER
>   898-906 create_object EASTERN_SWORDSMAN
>   907-914 create_object ARCHER
>   915-923 create_object EASTERN_SWORDSMAN
>   924-932 create_object ARCHER
>   935-977 create_object GOLD
>   979-1021 create_object STONE
>   1023-1032 create_object DLC_WILD_CAMEL
>   1034-1037 create_object DLC_VULTURE
>
> Names that exist: MULE_CART = 1808, DRY_BUSH = 1365, REED_TREE = 1350, LUMBER = 1320, OX_WAGON = 1273, TENT_E = 1101, TENT_D = 1100, TENT_C = 1099, TENT_B = 1098, TENT_A = 1097, CAMEL_SCOUT = 897, EASTERN_SWORDSMAN = 894, SEAGULLS = 303, BLOCKER = 1776, ONGRID_PLACEHOLDER_2 = 1613, ON_GRID = 1291.
>
> Actor areas that are taken: 12 (GOLD), 10 (MINING_CAMP), 171 (VILLAGER), 80 (BLACKSMITH), 51 (BARRACKS), 1 (VILLAGER), 2 (MULE_CART), 3 (CAMEL_SCOUT), 4 (DLC_GOAT), 5 (DLC_GOAT), 62 (STONE), 606 (CRATER), 6666 (RELIC), 6667 (TENT_A), 66 (GOLD), 67 (STONE).
>
> Lines 790 to 804:
> ```rms
> create_object RELIC {
>   number_of_objects 8
>   terrain_to_place_on DIRT
>   layer_to_place_on DLC_CRACKED
>   temp_min_distance_group_placement 60
>   actor_area 6666
>   actor_area_radius 5
>   avoid_actor_area 12
>   avoid_actor_area 13
>   avoid_actor_area 14
>   avoid_actor_area 61
>   avoid_actor_area 606
>   min_distance_group_placement 1
>   second_object DLC_GALLOW
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 8 and is now 3. The number is my choice; change it as you like.

Instead of lines 790 to 804:
```rms
create_object RELIC {
  number_of_objects 3
  terrain_to_place_on DIRT
  layer_to_place_on DLC_CRACKED
  temp_min_distance_group_placement 60
  actor_area 6666
  actor_area_radius 5
  avoid_actor_area 12
  avoid_actor_area 13
  avoid_actor_area 14
  avoid_actor_area 61
  avoid_actor_area 606
  min_distance_group_placement 1
  second_object DLC_GALLOW
}
```

---

### 496

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 13 percent of the map, not 10.
>
> The script has 15,623 characters in 770 lines. What stands where:
> 2-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-13 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 14-40 <LAND_GENERATION>: 2 blocks, 0 `if`
>   16 base_terrain GRASS3
>   18-27 create_player_lands
>   29-39 create_land
> 41-73 <TERRAIN_GENERATION>: 3 blocks, 1 `if`
> 74-770 <OBJECTS_GENERATION>: 23 blocks, 29 `if`
>
> Names that exist: PINE__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 18 to 27:
> ```rms
>   create_player_lands
> {
>   terrain_type GRASS2
>   land_percent 10
>   top_border 8
>   bottom_border 8
>   left_border 8
>   right_border 8
>   base_size 12
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 10 and is now 13. That is for all players together: with eight, each has an eighth of it.

Instead of lines 18 to 27:
```rms
  create_player_lands
{
  terrain_type GRASS2
  land_percent 13
  top_border 8
  bottom_border 8
  left_border 8
  right_border 8
  base_size 12
}
```

---

### 497

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Let the gold in the field grow with the number of players.
>
> The script has 13,989 characters in 680 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-33 <LAND_GENERATION>: 2 blocks, 0 `if`
> 34-67 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 68-78 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 79-680 <OBJECTS_GENERATION>: 27 blocks, 16 `if`
>   ... more ...
>   154-160 create_object DORADO
>   161-167 create_object TUNA
>   168-174 create_object SNAPPER
>   175-192 dice: 2 chances
>   194-200 create_object SHORE_FISH
>   201-207 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   209-227 create_object DORADO
>   228-246 create_object TUNA
>   247-265 create_object SNAPPER
>   266-307 dice: 2 chances
>   309-315 create_object SHORE_FISH
>   316-321 create_object RELIC
>   322-325 dice: AMERICANSTYLE, EUROPEANSTYLE
>   327-335 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   337-339 if SPLITNOMAD / STANDARD_RESOURCES
>   341-356 if DEATH_MATCH / else
>   358-360 if SPLITNOMAD / STANDARD_RESOURCES
>   362-385 if DEATH_MATCH / else
>   387-389 if SPLITNOMAD / STANDARD_RESOURCES
>   391-405 if DEATH_MATCH / else
>   407-409 if SPLITNOMAD / STANDARD_RESOURCES
>   411-425 if DEATH_MATCH / else
>   427-429 if SPLITNOMAD / STANDARD_RESOURCES
>   431-443 if DEATH_MATCH / else
>   445-447 if SPLITNOMAD / STANDARD_RESOURCES
>   449-454 create_object SCOUT for every player
>   456-465 create_object SHEEP for every player
>   466-475 create_object SHEEP for every player
>   477-486 create_object SHEEP for every player
>   488-497 create_object DEER for every player
>   499-508 create_object BOAR for every player
>   510-519 create_object BOAR for every player
>   522-533 create_object GOLD for every player
>   536-547 create_object GOLD for every player
>   548-560 create_object GOLD for every player
>   563-574 create_object STONE for every player
>   577-589 create_object STONE for every player
>   591-601 create_object FORAGE for every player
>   602-614 if LARGE_MAP: FORAGE
>   616-628 if HUGE_MAP: FORAGE
>   630-642 if GIGANTIC_MAP: FORAGE
>   646-656 create_object GOLD
>   659 #define FOREST__
>   662-671 create_object OAK_FOREST_TREE for every player
>   672-680 create_object OAK_FOREST_TREE for every player
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 646 to 656:
> ```rms
> create_object GOLD
> {
>   number_of_objects 10
>   number_of_groups 12
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 7
>   terrain_to_place_on DIRT
>   max_distance_to_other_zones 2
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_scaling_to_player_number` multiplies `number_of_groups`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much.

Instead of lines 646 to 656:
```rms
create_object GOLD
{
  number_of_objects 10
  number_of_groups 12
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 7
  terrain_to_place_on DIRT
  max_distance_to_other_zones 2
  set_scaling_to_player_number
}
```

---

### 498

> **They ask:** Bring the berry bushes farther from the towns.
>
> > *[Map of 12,676 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 8 to 18 tiles and is now 14 to 24. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects 6
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 18
  min_distance_group_placement 4
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects 6
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 24
  min_distance_group_placement 4
}
```

All else stays as it was. I have read it, not played it.

---

### 499

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 8 gold piles here, not 7. Fewer relics, please. Change the salmons from 8 to 12.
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
> Lines 134 to 145:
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
> Lines 305 to 312:
> ```rms
> create_object RELIC
> {
>    number_of_objects  8
>    set_gaia_object_only
>    terrain_to_place_on      LEAVES
>    set_scaling_to_map_size
>    min_distance_group_placement    10
> }
> ```
>
> Lines 345 to 352:
> ```rms
> create_object SALMON
> {
>    number_of_objects  8
>    set_gaia_object_only
>    terrain_to_place_on      WATER
>    set_scaling_to_map_size
>    min_distance_group_placement    2
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object GOLD`:** `number_of_objects` was 7 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object RELIC`:** `number_of_objects` was 8 and is now 3. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.
- **`create_object SALMON`:** `number_of_objects` was 8 and is now 12. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 134 to 145:
```rms
create_object GOLD
{
  number_of_objects          8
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

Instead of lines 305 to 312:
```rms
create_object RELIC
{
   number_of_objects  3
   set_gaia_object_only
   terrain_to_place_on      LEAVES
   set_scaling_to_map_size
   min_distance_group_placement    10
}
```

Instead of lines 345 to 352:
```rms
create_object SALMON
{
   number_of_objects  12
   set_gaia_object_only
   terrain_to_place_on      WATER
   set_scaling_to_map_size
   min_distance_group_placement    2
}
```

---

### 500

> **They ask:** The gold should lie 9 to 13 tiles from the town.
>
> > *[Map of 6,666 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 12 to 16 tiles and is now 9 to 13. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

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
  min_distance_to_players    9
  max_distance_to_players    13
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

All else stays as it was. I have read it, not played it.

---

### 501

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little land of their own.
>
> The script has 14,656 characters in 738 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-73 <LAND_GENERATION>: 1 blocks, 1 `if`
>   8 base_terrain GRASS2
>   9-12 dice: THISWAY, THATWAY
>   14-62 if THISWAY / THATWAY
>   64-71 create_player_lands
> 74-148 <TERRAIN_GENERATION>: 8 blocks, 0 `if`
> 149-738 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 64 to 71:
> ```rms
> create_player_lands
> {
>   terrain_type GRASS2
>   land_percent 50
>   base_size 14
>   other_zone_avoidance_distance 7
>   set_zone_by_team
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 50 and is now 65. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

Instead of lines 64 to 71:
```rms
create_player_lands
{
  terrain_type GRASS2
  land_percent 65
  base_size 14
  other_zone_avoidance_distance 7
  set_zone_by_team
}
```

---

### 502

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Fewer deer for every player.
>
> The script has 13,259 characters in 652 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-42 <LAND_GENERATION>: 3 blocks, 0 `if`
> 43-117 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
> 118-652 <OBJECTS_GENERATION>: 29 blocks, 16 `if`
>   ... more ...
>   193-199 create_object DORADO
>   200-206 create_object TUNA
>   207-213 create_object SNAPPER
>   214-231 dice: 2 chances
>   233-239 create_object SHORE_FISH
>   240-245 create_object RELIC
>   246-249 dice: AMERICANSTYLE, EUROPEANSTYLE
>   251-259 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   261-263 if SPLITNOMAD / STANDARD_RESOURCES
>   265-280 if DEATH_MATCH / else
>   282-284 if SPLITNOMAD / STANDARD_RESOURCES
>   286-309 if DEATH_MATCH / else
>   311-313 if SPLITNOMAD / STANDARD_RESOURCES
>   315-329 if DEATH_MATCH / else
>   331-333 if SPLITNOMAD / STANDARD_RESOURCES
>   335-349 if DEATH_MATCH / else
>   351-353 if SPLITNOMAD / STANDARD_RESOURCES
>   355-367 if DEATH_MATCH / else
>   369-371 if SPLITNOMAD / STANDARD_RESOURCES
>   373-378 create_object SCOUT for every player
>   380-389 create_object SHEEP for every player
>   391-400 create_object SHEEP for every player
>   402-411 create_object SHEEP for every player
>   413-422 create_object DEER for every player
>   424-433 create_object BOAR for every player
>   435-444 create_object BOAR for every player
>   447-458 create_object GOLD for every player
>   460-471 create_object GOLD for every player
>   474-486 create_object GOLD for every player
>   489-500 create_object STONE for every player
>   503-515 create_object STONE for every player
>   518-528 create_object FORAGE for every player
>   529-541 if LARGE_MAP: FORAGE
>   543-555 if HUGE_MAP: FORAGE
>   557-569 if GIGANTIC_MAP: FORAGE
>   573-579 create_object DORADO
>   580-586 create_object TUNA
>   587-593 create_object SNAPPER
>   595-601 create_object SHORE_FISH
>   603-611 create_object MARLIN1
>   613-621 create_object MARLIN2
>   624 #define PINE__
>   626-632 create_object PINE_FOREST_TREE
>   635-643 create_object PINE_FOREST_TREE for every player
>   644-652 create_object PINE_FOREST_TREE for every player
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 413 to 422:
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

**Vitruvius:** `number_of_objects` was 4 and is now 2. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 413 to 422:
```rms
create_object DEER
{
  number_of_objects 2
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

---

### 503

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `SNOW_FOREST` from 3 to 1 percent.
>
> The script has 24,314 characters in 1,184 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-86 <LAND_GENERATION>: 3 blocks, 0 `if`
> 87-121 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 122-445 <TERRAIN_GENERATION>: 18 blocks, 4 `if`
>   124-128 create_terrain WATER
>   129-162 if ASIAN_MAP / ALPINE_MAP / else: DIRT3, SNOW, LEAVES
>   164-200 if ASIAN_MAP / ALPINE_MAP / else: DIRT2, LEAVES, GRASS2
>   202 if ASIAN_MAP
>     203-214 create_terrain BAMBOO
>     216-227 create_terrain BAMBOO
>     229-240 create_terrain BAMBOO
>     242-252 create_terrain BAMBOO
>   253 elseif ALPINE_MAP
>     255-266 create_terrain PINE_FOREST
>     268-279 create_terrain PINE_FOREST
>     281-292 create_terrain PINE_FOREST
>     294-305 create_terrain SNOW_FOREST
>   306 else
>     308-319 create_terrain FOREST
>     321-332 create_terrain FOREST
>     334-345 create_terrain FOREST
>     347-357 create_terrain FOREST
>   358 endif of ASIAN_MAP
>   360-396 if ASIAN_MAP / ALPINE_MAP / else: DIRT2, LEAVES, GRASS2
>   400-406 create_terrain MED_WATER
>   408-414 create_terrain DEEP_WATER
>   416-422 create_terrain DEEP_WATER
>   424-430 create_terrain MED_WATER
>   432-438 create_terrain WATER
>   438 #define STANDARD_RESOURCES
>   439-441 if TINY_MAP / SMALL_MAP
>   442 #define TEAM_RANDOM
> 446-1184 <OBJECTS_GENERATION>: 46 blocks, 15 `if`
>
> Names that exist: FOREST__, BAMBOO__, PINE__, SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD.
>
> Lines 294 to 305:
> ```rms
>   create_terrain SNOW_FOREST
>   {
>     base_terrain GRASS_SNOW
>     land_percent 3
>     number_of_clumps 30
>      border_fuzziness        1
>   clumping_factor          10
>     spacing_to_other_terrain_types 1
>       set_avoid_player_start_areas
>   set_scale_by_groups
>   set_scale_by_size
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 3 and is now 1. It is a share of the whole map, divided among the clumps, and only ground of `GRASS_SNOW` can become wood.

Instead of lines 294 to 305:
```rms
  create_terrain SNOW_FOREST
  {
    base_terrain GRASS_SNOW
    land_percent 1
    number_of_clumps 30
     border_fuzziness        1
  clumping_factor          10
    spacing_to_other_terrain_types 1
      set_avoid_player_start_areas
  set_scale_by_groups
  set_scale_by_size
  }
```

---

[Next page](tune_v1_24.md)
