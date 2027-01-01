# For the next class: small wishes about a real map, number by number, page 28 of 30

### 598

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The gold should lie 16 to 20 tiles from the town.
>
> The script has 22,157 characters in 1,082 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-83 <LAND_GENERATION>: 3 blocks, 0 `if`
> 84-122 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 123-428 <TERRAIN_GENERATION>: 12 blocks, 5 `if`
> 429-1082 <OBJECTS_GENERATION>: 34 blocks, 16 `if`
>   ... more ...
>   626-640 if DEATH_MATCH / else
>   642-644 if SPLITNOMAD / STANDARD_RESOURCES
>   646-660 if DEATH_MATCH / else
>   662-664 if SPLITNOMAD / STANDARD_RESOURCES
>   666-678 if DEATH_MATCH / else
>   680-682 if SPLITNOMAD / STANDARD_RESOURCES
>   684-689 create_object SCOUT for every player
>   690-711 if ALPINE_MAP / ASIAN_MAP / else: MAP_REVEALER
>   713-722 create_object MARLIN1 for every player
>   723 if ALPINE_MAP
>     724-735 create_object STONE
>     737-748 create_object GOLD
>   749 elseif ASIAN_MAP
>     750-761 create_object STONE
>     763-774 create_object GOLD
>   775 else
>     776-787 create_object STONE
>     789-800 create_object GOLD
>   801 endif of ALPINE_MAP
>   805-815 create_object FORAGE for every player
>   817-825 create_object SHEEP for every player
>   826-835 create_object SHEEP for every player
>   837-846 create_object DEER for every player
>   848-856 create_object BOAR for every player
>   858-870 create_object GOLD for every player
>   872-884 create_object STONE for every player
>   885-889 if ASIAN_MAP / else
>   891 if ASIAN_MAP
>     893-902 create_object BAMBOO_TREE
>     904-913 create_object BAMBOO_TREE
>     915-924 create_object BAMBOO_TREE
>     926-935 create_object BAMBOO_TREE
>   936 elseif ALPINE_MAP
>     938-947 create_object SNOWPINETREE
>     949-958 create_object SNOWPINETREE
>     960-969 create_object SNOWPINETREE
>     971-980 create_object SNOWPINETREE
>   981 else
>     983-992 create_object OAKTREE
>     994-1003 create_object OAKTREE
>     1005-1014 create_object OAKTREE
>     1016-1025 create_object OAKTREE
>   1026 endif of ASIAN_MAP
>   1028-1071 if FOREST__ / BAMBOO__: OAK_FOREST_TREE, BAMBOO_TREE
>   1073-1082 dice: 1 chances
>
> Names that exist: FOREST__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 858 to 870:
> ```rms
> create_object GOLD
> {
>   number_of_objects 2
>   number_of_groups 1
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
>   min_distance_group_placement 5
>   max_distance_to_other_zones 7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 12 to 16 tiles and is now 16 to 20. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 858 to 870:
```rms
create_object GOLD
{
  number_of_objects 2
  number_of_groups 1
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 20
  min_distance_group_placement 5
  max_distance_to_other_zones 7
}
```

---

### 599

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Fewer deer for every player.
>
> The script has 22,803 characters in 1,065 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-30 <LAND_GENERATION>: 1 blocks, 0 `if`
> 31-121 <TERRAIN_GENERATION>: 4 blocks, 1 `if`
> 122-125 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 126-982 <OBJECTS_GENERATION>: 28 blocks, 29 `if`
>   ... more ...
>   436-444 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   446-448 if SPLITNOMAD / STANDARD_RESOURCES
>   450-465 if DEATH_MATCH / else
>   467-469 if SPLITNOMAD / STANDARD_RESOURCES
>   471 set_loose_grouping
>   472 set_gaia_object_only
>   473 set_place_for_every_player
>   474 min_distance_to_players 10
>   475 max_distance_to_players 22
>   476 }
>   477-500 if DEATH_MATCH / else
>   502-504 if SPLITNOMAD / STANDARD_RESOURCES
>   506-520 if DEATH_MATCH / else
>   522-524 if SPLITNOMAD / STANDARD_RESOURCES
>   526-540 if DEATH_MATCH / else
>   542-544 if SPLITNOMAD / STANDARD_RESOURCES
>   546-558 if DEATH_MATCH / else
>   560-562 if SPLITNOMAD / STANDARD_RESOURCES
>   564-569 create_object SCOUT for every player
>   571-580 create_object SHEEP for every player
>   582-591 create_object SHEEP for every player
>   593-602 create_object SHEEP for every player
>   604-613 create_object DEER for every player
>   615-624 create_object BOAR for every player
>   626-635 create_object BOAR for every player
>   638-649 create_object GOLD for every player
>   652-663 create_object GOLD for every player
>   666-678 create_object GOLD for every player
>   681-692 create_object STONE for every player
>   695-707 create_object STONE for every player
>   710-720 create_object FORAGE for every player
>   721-732 if TINY_MAP: GOLD
>   734-745 if SMALL_MAP: GOLD
>   747-759 if MEDIUM_MAP: GOLD
>   761-773 if LARGE_MAP: GOLD
>   775-787 if HUGE_MAP: GOLD
>   789-801 if GIGANTIC_MAP: GOLD
>   803-815 if TINY_MAP: STONE
>   817-829 if SMALL_MAP: STONE
>   831-843 if MEDIUM_MAP: STONE
>   845-857 if LARGE_MAP: STONE
>   859-871 if HUGE_MAP: STONE
>   873-885 if GIGANTIC_MAP: STONE
>   887-899 if LARGE_MAP: FORAGE
>   901-913 if HUGE_MAP: FORAGE
>   ... more ...
> 983-1065 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 604 to 613:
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

**Vitruvius:** `number_of_objects` was 4 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 604 to 613:
```rms
create_object DEER
{
  number_of_objects 3
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

---

### 600

> **They ask:** The players have too little land of their own.
>
> > *[Map of 5,188 characters, whole in the lesson itself.]*

**Vitruvius:** `land_percent` was 24 and is now 31. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

This goes out:

```rms
create_player_lands
{
terrain_type SNOW
  land_percent 24
  base_size 12
  border_fuzziness 20
clumping_factor 6
left_border 12
right_border 12
top_border 12
bottom_border 12
other_zone_avoidance_distance 14
base_elevation 7
set_zone_by_team
}
```

and this comes in:

```rms
create_player_lands
{
terrain_type SNOW
  land_percent 31
  base_size 12
  border_fuzziness 20
clumping_factor 6
left_border 12
right_border 12
top_border 12
bottom_border 12
other_zone_avoidance_distance 14
base_elevation 7
set_zone_by_team
}
```

All else stays as it was. I have read it, not played it.

---

### 601

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The woods are too thick. Look at `PALM_DESERT`.
>
> The script has 17,312 characters in 845 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-27 <LAND_GENERATION>: 2 blocks, 0 `if`
> 28-66 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
>   30-38 create_terrain PALM_DESERT
>   40-47 create_terrain GRASS3
>   49-55 create_terrain LEAVES
>   57-63 create_terrain LEAVES
>   63 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 67-822 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
> 823-845 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 30 to 38:
> ```rms
> create_terrain PALM_DESERT
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 5
>   number_of_clumps 15
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 5 and is now 3. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood. The number is my choice; change it as you like.

Instead of lines 30 to 38:
```rms
create_terrain PALM_DESERT
{
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 3
  number_of_clumps 15
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

---

### 602

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills are too high.
>
> The script has 46,001 characters in 1,521 lines. What stands where:
> 1-325 before the first section: 0 blocks, 3 `if`
> 326-350 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 351-518 <LAND_GENERATION>: 10 blocks, 0 `if`
> 519-528 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   520-527 create_elevation 5
> 529-532 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 533-1031 <TERRAIN_GENERATION>: 77 blocks, 2 `if`
> 1032-1521 <OBJECTS_GENERATION>: 12 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_CAA_A = 7000, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, RIPARIAN_SPACING = 2, RIPARIAN_GROUPS = (1, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 4, GAME_CHICKEN, GAME_HUNTABLE, HERDABLE_STARTING_COUNT_FOUR.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1060 (FURBEARER_B), 8000 (PLACEHOLDER_HYBRID_TILE), 8001 (STUMP_OBJECT).
>
> Lines 520 to 527:
> ```rms
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     number_of_tiles (1536 * MAPSCALE_AREA)
>     number_of_clumps (24 * MAPSCALE_AREA)
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 5 and is now 3. The number is my choice; change it as you like.

Instead of lines 520 to 527:
```rms
  create_elevation 3
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    number_of_tiles (1536 * MAPSCALE_AREA)
    number_of_clumps (24 * MAPSCALE_AREA)
  }
```

---

### 603

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The stone should lie 9 to 20 tiles from the town. The boars should lie 21 to 25 tiles from the town.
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
> Lines 418 to 427:
> ```rms
> create_object BOAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   min_distance_to_players 15
>   max_distance_to_players 19
>   set_circular_placement
>   min_distance_group_placement 2
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object STONE`:** the ring was 13 to 24 tiles and is now 9 to 20. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object BOAR`:** the ring was 15 to 19 tiles and is now 21 to 25. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 377 to 392:
```rms
create_object STONE {
  number_of_objects 4
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 20
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 6
  avoid_forest_zone 2
  terrain_to_place_on GRASS3
  temp_min_distance_group_placement 15
}
```

Instead of lines 418 to 427:
```rms
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  min_distance_to_players 21
  max_distance_to_players 25
  set_circular_placement
  min_distance_group_placement 2
}
```

---

### 604

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the deer farther from the towns.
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
> Lines 293 to 303:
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

**Vitruvius:** The ring was 14 to 30 tiles and is now 20 to 36. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 293 to 303:
```rms
create_object DEER
{
  number_of_objects          8
  group_variance             1
  group_placement_radius     3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    20
  max_distance_to_players    36
}
```

---

### 605

> **They ask:** Each pile of this gold should hold 100 more.
>
> > *[Map of 11,611 characters, whole in the lesson itself.]*

**Vitruvius:** `resource_delta 100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

This goes out:

```rms
create_object GOLD {
  number_of_objects 4
  number_of_groups 2
  group_placement_radius 1
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
  max_distance_to_other_zones 4
  temp_min_distance_group_placement 8
  avoid_forest_zone 3
  avoid_actor_area 6730
}
```

and this comes in:

```rms
create_object GOLD {
  number_of_objects 4
  number_of_groups 2
  group_placement_radius 1
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
  max_distance_to_other_zones 4
  temp_min_distance_group_placement 8
  avoid_forest_zone 3
  avoid_actor_area 6730
  resource_delta 100
}
```

All else stays as it was. I have read it, not played it.

---

### 606

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 8 gold piles here, not 6.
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
> Lines 374 to 389:
> ```rms
> create_object GOLD {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 8
>   find_closest
>   min_distance_group_placement 2
>   avoid_forest_zone 3
>   actor_area 904
>   actor_area_radius 7
>   avoid_actor_area 901
>   avoid_actor_area 902
>   avoid_actor_area 903
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 6 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 374 to 389:
```rms
create_object GOLD {
  number_of_objects 8
  group_placement_radius 2
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 8
  find_closest
  min_distance_group_placement 2
  avoid_forest_zone 3
  actor_area 904
  actor_area_radius 7
  avoid_actor_area 901
  avoid_actor_area 902
  avoid_actor_area 903
}
```

---

### 607

> **They ask:** A few more deer for every player.
>
> > *[Map of 4,942 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 4 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

This goes out:

```rms
create_object DEER
{
number_of_objects 4
number_of_groups 1
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 14
}
```

and this comes in:

```rms
create_object DEER
{
number_of_objects 6
number_of_groups 1
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 14
}
```

All else stays as it was. I have read it, not played it.

---

### 608

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A few more berry bushes for every player.
>
> The script has 13,854 characters in 744 lines. What stands where:
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-96 <LAND_GENERATION>: 3 blocks, 0 `if`
> 97-152 <TERRAIN_GENERATION>: 6 blocks, 0 `if`
> 153-717 <OBJECTS_GENERATION>: 26 blocks, 6 `if`
>   154-160 create_object TOWN_CENTER for every player
>   162-167 create_object VILLAGER for every player
>   169-175 create_object SCOUT for every player
>   176-180 dice: RELICCOOL, RELICFEW, RELICBAD
>   182-212 create_object RELIC
>   213-217 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE
>   219-262 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE: HAWK, MACAW
>   264-268 dice: CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   270-284 create_object DORADO
>   285-299 create_object TUNA
>   300-314 create_object SNAPPER
>   315-348 dice: 2 chances
>   350-356 create_object SHORE_FISH
>   357-360 dice: ISLAND_DECENT, ISLAND_BAD
>   362-404 if ISLAND_DECENT / ISLAND_BAD: GOLD
>   406-415 create_object SHEEP for every player
>   417-426 create_object SHEEP for every player
>   428-437 create_object SHEEP for every player
>   439-448 create_object DEER for every player
>   450-459 create_object BOAR for every player
>   461-470 create_object BOAR for every player
>   473-484 create_object GOLD for every player
>   487-498 create_object GOLD for every player
>   501-513 create_object GOLD for every player
>   516-527 create_object STONE for every player
>   530-542 create_object STONE for every player
>   545-556 create_object FORAGE for every player
>   557-570 if LARGE_MAP: FORAGE
>   572-585 if HUGE_MAP: FORAGE
>   587-600 if GIGANTIC_MAP: FORAGE
>   602-610 create_object PALM_FOREST_TREE for every player
>   611-619 create_object PALM_FOREST_TREE for every player
>   620-623 dice: DETAIL_SHIPS, NO_DETAILS
>   625-639 if DETAIL_SHIPS / NO_SHIPS
>   641 if SHIP1
>     643-659 create_object SHIPWRECK
>   660 elseif SHIP2
>     662-678 create_object SHIPWRECK2
>   679 elseif BOTH
>     681-697 create_object SHIPWRECK2
>     699-715 create_object SHIPWRECK
>   716 endif of SHIP1
> 718-744 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: TEN_OBJ, EIGHT_OBJ, FOUR_OBJ, BOTH, SHIP2, SHIP1, NO_DETAILS, DETAIL_SHIPS, ISLAND_BAD, ISLAND_DECENT, CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE.
>
> Lines 545 to 556:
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

**Vitruvius:** `number_of_objects` was 6 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 545 to 556:
```rms
create_object FORAGE
{
  number_of_objects          8
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
  max_distance_to_other_zones 7
}
```

---

### 609

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Set the circle of the players to 38 percent.
>
> The script has 28,736 characters in 1,020 lines. What stands where:
> 1-9 before the first section: 0 blocks, 0 `if`
> 10-217 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 218-327 <LAND_GENERATION>: 9 blocks, 0 `if`
>   220 base_terrain GRASS
>   222-235 create_land
>   237-251 create_land
>   253-266 create_land
>   268-280 create_land
>   282-289 create_player_lands
>   291-298 create_land
>   300-307 create_land
>   309-316 create_land
>   318-325 create_land
> 328-337 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 338-464 <CONNECTION_GENERATION>: 7 blocks, 0 `if`
> 465-1020 <OBJECTS_GENERATION>: 50 blocks, 2 `if`
>
> Names that exist: RUBBLE_OUTPOST = 1405, SPAWN_OUTPOST = 1700, RUBBLE_WATCH_TOWER = 1436, SPAWN_WATCH_TOWER = 1696, RUBBLE_GUARD_TOWER = 1437, SPAWN_GUARD_TOWER = 1695, RUBBLE_MILL = 1404, SPAWN_MILL = 1694, RUBBLE_MILL_F = 1411, SPAWN_MILL_F = 1693, RUBBLE_FOLWARK = 1528, SPAWN_FOLWARK = 1654, FOLWARK = 1734, RUBBLE_BARRACKS = 1402, SPAWN_BARRACKS = 1645, RUBBLE_ARCHERY_RANGE = 1415.
>
> Actor areas that are taken: 87 (GOLD), 89 (STONE), 2 (SPAWN_MONASTERY).
>
> Lines 282 to 289:
> ```rms
> create_player_lands {
>   terrain_type DIRT_MUD
>   land_percent 0
>   base_size 7
>   clumping_factor 0
>   circle_radius 35 0
>   left_border 10 right_border 10 top_border 10 bottom_border 10
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `circle_radius` was 35 and is now 38: percent of the map's width, from the middle to each player. So they stand nearer to the edge, and the middle grows.

Instead of lines 282 to 289:
```rms
create_player_lands {
  terrain_type DIRT_MUD
  land_percent 0
  base_size 7
  clumping_factor 0
  circle_radius 38 0
  left_border 10 right_border 10 top_border 10 bottom_border 10
}
```

---

### 610

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the deer farther from the towns. A little more gold for every player.
>
> The script has 6,660 characters in 380 lines. What stands where:
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-27 <LAND_GENERATION>: 1 blocks, 0 `if`
> 28-106 <TERRAIN_GENERATION>: 9 blocks, 0 `if`
> 107-380 <OBJECTS_GENERATION>: 16 blocks, 2 `if`
>   111-117 create_object TOWN_CENTER for every player
>   119-124 create_object VILLAGER for every player
>   126-132 create_object SCOUT for every player
>   133-154 if REGICIDE: VILLAGER, KING, CASTLE
>   156-161 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   163 #const STORMY_DOG 862
>   164-197 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   201-206 create_object RELIC
>   208-217 create_object SHEEP for every player
>   219-228 create_object SHEEP for every player
>   230-239 create_object DEER for every player
>   243-255 create_object GOLD for every player
>   259-269 create_object GOLD
>   273-285 create_object STONE for every player
>   289-317 create_object STONE
>   319-328 create_object OAKTREE for every player
>   329-332 dice: CAPTAINFINDECENT, CAPTAINFINBAD
>   334-346 create_object DORADO
>   347-359 create_object TUNA
>   360-372 create_object SNAPPER
>   374-380 create_object SHORE_FISH
>
> Names that exist: CAPTAINFINBAD, CAPTAINFINDECENT, STORMY_DOG = 862, AVIAN_SQUAD_FOUR, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, WSVG_MEATBALLS.
>
> Lines 230 to 239:
> ```rms
> create_object DEER
> {
> number_of_objects 8
> number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 16
> }
> ```
>
> Lines 243 to 255:
> ```rms
> create_object GOLD
> {
>   number_of_groups 1
>   number_of_objects 2
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 1
> max_distance_to_other_zones 1
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object DEER`:** the ring was 6 to 16 tiles and is now 12 to 22. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.
- **`create_object GOLD`:** `number_of_objects` was 2 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 230 to 239:
```rms
create_object DEER
{
number_of_objects 8
number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 22
}
```

Instead of lines 243 to 255:
```rms
create_object GOLD
{
  number_of_groups 1
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 1
max_distance_to_other_zones 1
}
```

---

### 611

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 16 to 19 tiles from the town.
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
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 10 to 13 tiles and is now 16 to 19. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 932 to 947:
```rms
create_object DEER {
  number_of_objects 3
  number_of_groups 3
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 1
  avoid_forest_zone 1
  max_distance_to_other_zones 2
  temp_min_distance_group_placement 6
  terrain_to_place_on GRASS2
}
```

---

### 612

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A few more berry bushes for every player.
>
> The script has 15,978 characters in 685 lines. What stands where:
> 1-8 before the first section: 0 blocks, 0 `if`
> 9-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-42 <LAND_GENERATION>: 2 blocks, 0 `if`
> 43-61 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 62-225 <TERRAIN_GENERATION>: 19 blocks, 0 `if`
> 226-685 <OBJECTS_GENERATION>: 30 blocks, 2 `if`
>   229 #const SMOKE 1308
>   230 #const METEOR 1323
>   231 #const FLAME1 1333
>   232 #const FLAME2 1334
>   233 #const FLAME3 1335
>   234 #const FLAME4 1336
>   236-240 create_object METEOR
>   242-246 create_object SEA_ROCKS_1
>   247-251 create_object SEA_ROCKS_1
>   252-256 create_object SEA_ROCKS_2
>   258-274 create_object SMOKE
>   276-281 create_object FLAME4
>   282-287 create_object FLAME3
>   288-293 create_object FLAME2
>   294-299 create_object FLAME1
>   303-306 create_object TOWN_CENTER for every player
>   317-323 create_object VILLAGER for every player
>   325-331 create_object SCOUT for every player
>   333-356 if REGICIDE: KING, VILLAGER, CASTLE
>   358-383 create_object RELIC
>   386-397 create_object FORAGE for every player
>   400-408 create_object DLC_DEADTREE for every player
>   409-417 create_object DLC_DEADTREE for every player
>   420-436 create_object GOLD
>   439-452 create_object GOLD for every player
>   455-468 create_object GOLD for every player
>   471-484 create_object STONE for every player
>   487-506 create_object STONE for every player
>   509-517 create_object DLC_PIG for every player
>   518-542 create_object DLC_GOAT for every player
>   544-572 create_object DLC_IBEX for every player
>   574-582 create_object BOAR for every player
>   585-599 if LUDIKRIS_MAP: GOLD
>   602-630 create_object STONE
>   632-650 create_object WOLF for every player
>   653-666 create_object WOLF
>   669-679 create_object DLC_DEADTREE
>   682-685 create_object DLC_VULTURE
>
> Names that exist: FLAME4 = 1336, FLAME3 = 1335, FLAME2 = 1334, FLAME1 = 1333, METEOR = 1323, SMOKE = 1308, ROCK_WET = 82, GRAVEL_DRY = 70, GRAVEL_WET = 81, GRASS_CLIFFS = 16.
>
> Actor areas that are taken: 666 (SMOKE).
>
> Lines 386 to 397:
> ```rms
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 13
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 3
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 386 to 397:
```rms
create_object FORAGE {
  number_of_objects 9
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 3
}
```

---

### 613

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 7 deer here, not 4.
>
> The script has 14,414 characters in 698 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-20 <LAND_GENERATION>: 1 blocks, 0 `if`
> 21-22 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 23-111 <TERRAIN_GENERATION>: 6 blocks, 1 `if`
> 112-698 <OBJECTS_GENERATION>: 24 blocks, 14 `if`
>   ... more ...
>   147-151 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   152 #define HOVINKO
>   153-158 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   160 #const STORMY_DOG 862
>   161-185 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   187-193 create_object DORADO
>   194-200 create_object TUNA
>   201-207 create_object SNAPPER
>   208-225 dice: 2 chances
>   227-233 create_object SHORE_FISH
>   234-240 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   242-260 create_object DORADO
>   261-279 create_object TUNA
>   280-298 create_object SNAPPER
>   299-340 dice: 2 chances
>   342-348 create_object SHORE_FISH
>   349-354 create_object RELIC
>   355-358 dice: AMERICANSTYLE, EUROPEANSTYLE
>   360-368 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   370-372 if SPLITNOMAD / STANDARD_RESOURCES
>   374-389 if DEATH_MATCH / else
>   391-393 if SPLITNOMAD / STANDARD_RESOURCES
>   395-418 if DEATH_MATCH / else
>   420-422 if SPLITNOMAD / STANDARD_RESOURCES
>   424-438 if DEATH_MATCH / else
>   440-442 if SPLITNOMAD / STANDARD_RESOURCES
>   444-458 if DEATH_MATCH / else
>   460-462 if SPLITNOMAD / STANDARD_RESOURCES
>   464-476 if DEATH_MATCH / else
>   478-480 if SPLITNOMAD / STANDARD_RESOURCES
>   482-487 create_object SCOUT for every player
>   491-503 create_object GOLD for every player
>   505-527 create_object GOLD
>   529-551 create_object STONE
>   553-560 create_object GRAVE
>   562-574 create_object GOLD for every player
>   576-586 create_object STONE for every player
>   588-596 create_object SHEEP for every player
>   598-607 create_object SHEEP for every player
>   609-618 create_object FORAGE for every player
>   619-628 create_object DEER for every player
>   630-638 create_object BOAR for every player
>   640-647 create_object BOAR for every player
>   648-653 dice: FOREST__, PINE__
>   655-698 if FOREST__ / PINE__: OAK_FOREST_TREE, PINE_FOREST_TREE
>
> Names that exist: PINE__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 619 to 628:
> ```rms
> create_object DEER
> {
>   number_of_objects 4
>   number_of_groups 1
>   set_place_for_every_player
>   set_gaia_object_only
>   set_loose_grouping
>   min_distance_to_players 9
>   max_distance_to_players 11
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 4 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 619 to 628:
```rms
create_object DEER
{
  number_of_objects 7
  number_of_groups 1
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 9
  max_distance_to_players 11
}
```

---

### 614

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills are too low.
>
> The script has 45,340 characters in 1,374 lines. What stands where:
> 1-234 before the first section: 0 blocks, 1 `if`
> 235-273 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 274-492 <LAND_GENERATION>: 1 blocks, 9 `if`
> 493-502 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   494-501 create_elevation 5
> 503-506 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 507-641 <TERRAIN_GENERATION>: 42 blocks, 0 `if`
> 642-658 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 659-1374 <OBJECTS_GENERATION>: 29 blocks, 3 `if`
>
> Names that exist: AESTHETICS, EXTRA_STUFF, RELIC_DISTANCE = 0, RELIC_TYPE_UNRESTRICTED, REGICIDE_SAFE, PRELIMINARIES, GENERATE_LAND_8, GENERATE_LAND_7, GENERATE_LAND_6, GENERATE_LAND_5, GENERATE_LAND_4, GENERATE_LAND_3, GENERATE_LAND_2, GENERATE_LAND_1, CONFINED_INCREASE = 1, WATER_POND.
>
> Actor areas that are taken: 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B).
>
> Lines 494 to 501:
> ```rms
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BEACH_TERRAIN
>
>     number_of_tiles (512 * MAPSCALE_AREA)
>     number_of_clumps (32 * MAPSCALE_AREA)
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 5 and is now 7. Hills on little ground cannot rise so high, so a few stay lower. The number is my choice; change it as you like.

Instead of lines 494 to 501:
```rms
  create_elevation 7
  {
    enable_balanced_elevation
    base_terrain BEACH_TERRAIN

    number_of_tiles (512 * MAPSCALE_AREA)
    number_of_clumps (32 * MAPSCALE_AREA)
  }
```

---

### 615

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 9 berry bushes here, not 6. Make these stone piles richer, but not more of them. The relics lie in a heap. Scatter them.
>
> The script has 6,385 characters in 396 lines. What stands where:
> 1-7 before the first section: 0 blocks, 0 `if`
> 8-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-49 <LAND_GENERATION>: 3 blocks, 0 `if`
> 50-137 <TERRAIN_GENERATION>: 9 blocks, 0 `if`
> 138-377 <OBJECTS_GENERATION>: 20 blocks, 1 `if`
>   140-146 create_object TOWN_CENTER for every player
>   148-153 create_object VILLAGER for every player
>   155-161 create_object SCOUT for every player
>   163-187 if REGICIDE: VILLAGER, KING, CASTLE
>   189-197 create_object OAKTREE for every player
>   199-207 create_object OAKTREE for every player
>   209-218 create_object SHEEP for every player
>   220-229 create_object SHEEP for every player
>   231-240 create_object SHEEP for every player
>   242-251 create_object DEER for every player
>   253-262 create_object BOAR for every player
>   264-273 create_object BOAR for every player
>   275-281 create_object SHORE_FISH
>   283-290 create_object DORADO
>   292-303 create_object FORAGE for every player
>   305-316 create_object GOLD for every player
>   318-329 create_object GOLD for every player
>   331-342 create_object STONE for every player
>   344-350 create_object RELIC
>   352-363 create_object GOLD
>   365-376 create_object STONE
> 378-396 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
>
> Names that exist: PLAYER_TERRAIN = 3, ROAD_OTHER = 40.
>
> Lines 292 to 303:
> ```rms
> create_object FORAGE
> {
> number_of_objects 6
> number_of_groups 1
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 10
> max_distance_to_players 12
> min_distance_group_placement 4
> }
> ```
>
> Lines 331 to 342:
> ```rms
> create_object STONE
> {
> number_of_objects 5
> number_of_groups 1
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 10
> max_distance_to_players 14
> min_distance_group_placement 4
> }
> ```
>
> Lines 344 to 350:
> ```rms
> create_object RELIC
> {
> number_of_objects 5
> temp_min_distance_group_placement 25
> min_distance_to_players 20
> min_distance_group_placement 8
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object FORAGE`:** `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object STONE`:** `resource_delta 200` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it. The number is my choice; change it as you like.
- **`create_object RELIC`:** `temp_min_distance_group_placement` was 25 and is now 35. It keeps the relics apart from each other, and troubles nothing that is placed later. The number is my choice; change it as you like.

Instead of lines 292 to 303:
```rms
create_object FORAGE
{
number_of_objects 9
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 4
}
```

Instead of lines 331 to 342:
```rms
create_object STONE
{
number_of_objects 5
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 14
min_distance_group_placement 4
resource_delta 200
}
```

Instead of lines 344 to 350:
```rms
create_object RELIC
{
number_of_objects 5
temp_min_distance_group_placement 35
min_distance_to_players 20
min_distance_group_placement 8
}
```

---

### 616

> **They ask:** 7 hills instead of 14.
>
> > *[Map of 12,670 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_clumps` was 14 and is now 7. `number_of_tiles` stays and is divided among them, so each hill is broader now.

This goes out:

```rms
create_elevation        7
{
  base_terrain                MED_WATER
  number_of_clumps     14
  number_of_tiles     1200
  set_scale_by_groups
  set_scale_by_size
}
```

and this comes in:

```rms
create_elevation        7
{
  base_terrain                MED_WATER
  number_of_clumps     7
  number_of_tiles     1200
  set_scale_by_groups
  set_scale_by_size
}
```

All else stays as it was. I have read it, not played it.

---

### 617

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills should rise at most 3 steps, not 5.
>
> The script has 31,375 characters in 1,258 lines. What stands where:
> 1-76 before the first section: 0 blocks, 2 `if`
> 77-93 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 94-296 <LAND_GENERATION>: 6 blocks, 4 `if`
> 297-306 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   298-305 create_elevation 5
> 307-310 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 311-491 <TERRAIN_GENERATION>: 18 blocks, 0 `if`
> 492-1258 <OBJECTS_GENERATION>: 40 blocks, 6 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_SPACING = 12, RELIC_TYPE_SCATTER, STRAGGLER_CAA_A = 7001, STRAGGLER_GROUPS = 12, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, PREDATOR_SPACING = 12, PREDATOR_GROUPS = 8, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 4, GAME_CHICKEN.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 1010 (GOLD), 1020 (STONE), 8000 (HERO_SHRINE), 8001 (GRAVE), 8002 (SKELETON), 8003 (STATUE_CIVILISATION), 8004 (TREE_DEAD), 8005 (TREE_REEDS), 8006 (PLACEHOLDER_HYBRID_TILE), 8007 (PLANT_DEAD), 8008 (BROKEN_CART).
>
> Lines 298 to 305:
> ```rms
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     number_of_tiles (2048 * MAPSCALE_AREA)
>     number_of_clumps (24 * MAPSCALE_AREA)
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 5 and is now 3.

Instead of lines 298 to 305:
```rms
  create_elevation 3
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    number_of_tiles (2048 * MAPSCALE_AREA)
    number_of_clumps (24 * MAPSCALE_AREA)
  }
```

---

### 618

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 9 berry bushes here, not 6.
>
> The script has 15,034 characters in 739 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-25 <LAND_GENERATION>: 2 blocks, 0 `if`
> 26-41 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 42-80 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 81-739 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>   ... more ...
>   214-222 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   224-226 if SPLITNOMAD / STANDARD_RESOURCES
>   228-243 if DEATH_MATCH / else
>   245-247 if SPLITNOMAD / STANDARD_RESOURCES
>   249-272 if DEATH_MATCH / else
>   274-276 if SPLITNOMAD / STANDARD_RESOURCES
>   278-292 if DEATH_MATCH / else
>   294-296 if SPLITNOMAD / STANDARD_RESOURCES
>   298-312 if DEATH_MATCH / else
>   314-316 if SPLITNOMAD / STANDARD_RESOURCES
>   318-330 if DEATH_MATCH / else
>   332-334 if SPLITNOMAD / STANDARD_RESOURCES
>   336-341 create_object SCOUT for every player
>   343-352 create_object SHEEP for every player
>   354-363 create_object SHEEP for every player
>   365-374 create_object SHEEP for every player
>   376-385 create_object DEER for every player
>   387-396 create_object BOAR for every player
>   398-407 create_object BOAR for every player
>   410-421 create_object GOLD for every player
>   424-435 create_object GOLD for every player
>   438-450 create_object GOLD for every player
>   452-463 create_object STONE for every player
>   466-478 create_object STONE for every player
>   481-491 create_object FORAGE for every player
>   492-503 if TINY_MAP: GOLD
>   505-516 if SMALL_MAP: GOLD
>   518-530 if MEDIUM_MAP: GOLD
>   532-544 if LARGE_MAP: GOLD
>   546-558 if HUGE_MAP: GOLD
>   560-572 if GIGANTIC_MAP: GOLD
>   574-586 if TINY_MAP: STONE
>   588-600 if SMALL_MAP: STONE
>   602-614 if MEDIUM_MAP: STONE
>   616-628 if LARGE_MAP: STONE
>   630-642 if HUGE_MAP: STONE
>   644-656 if GIGANTIC_MAP: STONE
>   658-670 if LARGE_MAP: FORAGE
>   672-684 if HUGE_MAP: FORAGE
>   686-698 if GIGANTIC_MAP: FORAGE
>   702-709 create_object SALMON
>   710-716 create_object SHORE_FISH
>   719 #define PINE__
>   722-730 create_object PINE_FOREST_TREE for every player
>   731-739 create_object PINE_FOREST_TREE for every player
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 481 to 491:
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
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 481 to 491:
```rms
create_object FORAGE
{
  number_of_objects          9
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    12
  min_distance_group_placement  6
}
```

---

[Next page](tune_v1_29.md)
