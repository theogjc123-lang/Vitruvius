# For the next class: small wishes about a real map, number by number, page 5 of 30

### 89

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 24 to 28 tiles from the town.
>
> The script has 7,234 characters in 440 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-44 <LAND_GENERATION>: 2 blocks, 1 `if`
> 45-106 <TERRAIN_GENERATION>: 1 blocks, 2 `if`
> 107-424 <OBJECTS_GENERATION>: 21 blocks, 2 `if`
>   109-169 if FROZEN_MAP / else: SNOWPINETREE, PINETREE
>   171-177 create_object TOWN_CENTER for every player
>   179-184 create_object VILLAGER for every player
>   186-192 create_object SCOUT for every player
>   194-218 if REGICIDE: VILLAGER, KING, CASTLE
>   220-228 create_object SHEEP for every player
>   230-240 create_object SHEEP for every player
>   242-251 create_object DEER for every player
>   253-262 create_object BOAR for every player
>   264-272 create_object BOAR for every player
>   274-284 create_object FORAGE for every player
>   286-293 create_object SHORE_FISH
>   295-303 create_object SALMON
>   305-313 create_object TUNA
>   315-326 create_object GOLD for every player
>   328-339 create_object GOLD for every player
>   341-352 create_object GOLD for every player
>   354-365 create_object STONE for every player
>   367-378 create_object STONE for every player
>   380-389 create_object WOLF
>   391-397 create_object RELIC
>   399-410 create_object GOLD
>   412-423 create_object STONE
> 425-435 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 436-440 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: FROZEN_MAP.
>
> Lines 242 to 251:
> ```rms
> create_object DEER
> {
> number_of_objects 4
> group_placement_radius 3
> set_loose_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 18
> max_distance_to_players 22
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 18 to 22 tiles and is now 24 to 28. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 242 to 251:
```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 24
max_distance_to_players 28
}
```

---

### 90

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `FOREST` from 16 to 24 percent.
>
> The script has 16,467 characters in 798 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-19 <LAND_GENERATION>: 1 blocks, 0 `if`
> 20-40 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
>   21-30 create_terrain FOREST
>   31-37 create_terrain BEACH
>   37 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 41-798 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 21 to 30:
> ```rms
> create_terrain FOREST
> {
>      base_terrain GRASS2
>      spacing_to_other_terrain_types 4
>      land_percent 16
>      number_of_clumps 10
>      clumping_factor 20
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 16 and is now 24. It is a share of the whole map, divided among the clumps, and only ground of `GRASS2` can become wood.

Instead of lines 21 to 30:
```rms
create_terrain FOREST
{
     base_terrain GRASS2
     spacing_to_other_terrain_types 4
     land_percent 24
     number_of_clumps 10
     clumping_factor 20
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

---

### 91

> **They ask:** Every player should have 7 berry bushes here, not 6. Bring the deer farther from the towns.
>
> > *[Map of 7,703 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object FORAGE`:** `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object DEER`:** the ring was 14 to 30 tiles and is now 18 to 34. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

**1.** This goes out:

```rms
create_object FORAGE
{
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 10
  max_distance_to_players 12
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects 7
  set_tight_grouping
  group_placement_radius 4
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 10
  max_distance_to_players 12
}
```

**2.** This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 14
  max_distance_to_players 30
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 4
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 18
  max_distance_to_players 34
}
```

All else stays as it was. I have read it, not played it.

---

### 92

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: On full servers there is too little stone for everyone.
>
> The script has 14,442 characters in 724 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-62 <LAND_GENERATION>: 3 blocks, 0 `if`
> 63-179 <TERRAIN_GENERATION>: 16 blocks, 0 `if`
> 180-187 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 188-724 <OBJECTS_GENERATION>: 28 blocks, 16 `if`
>   ... more ...
>   237-261 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   263-269 create_object DORADO
>   270-276 create_object TUNA
>   277-283 create_object SNAPPER
>   284-301 dice: 2 chances
>   303-309 create_object SHORE_FISH
>   310-315 create_object RELIC
>   316-319 dice: AMERICANSTYLE, EUROPEANSTYLE
>   321-329 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   331-333 if SPLITNOMAD / STANDARD_RESOURCES
>   335-350 if DEATH_MATCH / else
>   352-354 if SPLITNOMAD / STANDARD_RESOURCES
>   356-379 if DEATH_MATCH / else
>   381-383 if SPLITNOMAD / STANDARD_RESOURCES
>   385-399 if DEATH_MATCH / else
>   401-403 if SPLITNOMAD / STANDARD_RESOURCES
>   405-419 if DEATH_MATCH / else
>   421-423 if SPLITNOMAD / STANDARD_RESOURCES
>   425-437 if DEATH_MATCH / else
>   439-441 if SPLITNOMAD / STANDARD_RESOURCES
>   443-448 create_object SCOUT for every player
>   449-458 create_object SHEEP for every player
>   460-469 create_object SHEEP for every player
>   471-480 create_object SHEEP for every player
>   482-491 create_object DEER for every player
>   493-502 create_object BOAR for every player
>   504-513 create_object BOAR for every player
>   515-526 create_object GOLD for every player
>   529-540 create_object GOLD for every player
>   543-555 create_object GOLD for every player
>   558-569 create_object STONE for every player
>   572-584 create_object STONE for every player
>   586-596 create_object FORAGE for every player
>   597-609 if LARGE_MAP: FORAGE
>   611-623 if HUGE_MAP: FORAGE
>   625-637 if GIGANTIC_MAP: FORAGE
>   641-648 create_object SNAPPER
>   650-656 create_object SHORE_FISH
>   660-670 create_object GOLD
>   672-682 create_object STONE
>   685 #define FOREST__
>   687-695 create_object OAKTREE
>   697-703 create_object PINETREE
>   706-715 create_object OAK_FOREST_TREE for every player
>   716-724 create_object OAK_FOREST_TREE for every player
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 672 to 682:
> ```rms
> create_object STONE
> {
>   number_of_objects        5
>   number_of_groups    4
>   group_placement_radius      2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement  7
>   group_variance 1
> terrain_to_place_on  DESERT
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_scaling_to_player_number` multiplies `number_of_groups`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much. The number is my choice; change it as you like.

Instead of lines 672 to 682:
```rms
create_object STONE
{
  number_of_objects        5
  number_of_groups    4
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement  7
  group_variance 1
terrain_to_place_on  DESERT
set_scaling_to_player_number
}
```

---

### 93

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A little less gold for every player. No wolves within 40 tiles of a town.
>
> The script has 16,763 characters in 805 lines. What stands where:
> 1-9 before the first section: 0 blocks, 0 `if`
> 10-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-74 <LAND_GENERATION>: 2 blocks, 0 `if`
> 75-254 <TERRAIN_GENERATION>: 2 blocks, 5 `if`
> 255-779 <OBJECTS_GENERATION>: 28 blocks, 12 `if`
>   259-265 create_object TOWN_CENTER for every player
>   267-272 create_object VILLAGER for every player
>   274-280 create_object SCOUT for every player
>   282 if DESERT_MAP
>     283-291 create_object PALMTREE for every player
>     292-300 create_object PALMTREE for every player
>   301 elseif ALPINE_MAP
>     302-310 create_object PINETREE for every player
>     311-319 create_object PINETREE for every player
>   320 elseif ASIAN_MAP
>     321-329 create_object BAMBOO_TREE for every player
>     330-338 create_object PINETREE for every player
>   339 else
>     340-348 create_object OAKTREE for every player
>     349-357 create_object OAKTREE for every player
>   358 endif of DESERT_MAP
>   362-384 if REGICIDE: VILLAGER, KING, CASTLE
>   388-398 create_object FORAGE for every player
>   402-411 create_object GOLD for every player
>   415-424 create_object STONE for every player
>   428-436 create_object SHEEP for every player
>   438-446 create_object SHEEP for every player
>   448-458 create_object DEER for every player
>   460-464 create_object HAWK
>   466-490 if DESERT_MAP / ALPINE_MAP / else: PALMTREE, PINETREE, OAKTREE
>   492-544 if DESERT_MAP / ALPINE_MAP / else: DORADO, SNAPPER, SALMON, TUNA
>   546-552 create_object SHORE_FISH
>   554-562 create_object MARLIN1
>   564-572 create_object MARLIN2
>   577-583 create_object RELIC
>   585-593 create_object BOAR
>   595-602 create_object SHEEP
>   604-615 create_object GOLD
>   617-628 create_object STONE
>   630-641 create_object FORAGE
>   643-651 create_object WOLF
>   655-666 if LARGE_MAP: FORAGE
>   668-679 if HUGE_MAP: FORAGE
>   681-692 if GIGANTIC_MAP: FORAGE
>   694-706 if LARGE_MAP: GOLD
>   708-720 if HUGE_MAP: GOLD
>   722-734 if GIGANTIC_MAP: GOLD
>   736-748 if LARGE_MAP: STONE
>   750-762 if HUGE_MAP: STONE
>   764-776 if GIGANTIC_MAP: STONE
> 780-797 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 798-805 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: ALPINE_MAP, DESERT_MAP.
>
> Lines 402 to 411:
> ```rms
> create_object GOLD
> {
>   number_of_objects          8
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    7
>   max_distance_to_other_zones  5
> }
> ```
>
> Lines 643 to 651:
> ```rms
> create_object WOLF
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_scaling_to_player_number
>   min_distance_group_placement  6
>   min_distance_to_players    25
> place_on_specific_land_id     21
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object GOLD`:** `number_of_objects` was 8 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.
- **`create_object WOLF`:** `min_distance_to_players` was 25 and is now 40. They begin that far away; they may still walk nearer.

Instead of lines 402 to 411:
```rms
create_object GOLD
{
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    7
  max_distance_to_other_zones  5
}
```

Instead of lines 643 to 651:
```rms
create_object WOLF
{
  number_of_objects          2
  set_gaia_object_only
  set_scaling_to_player_number
  min_distance_group_placement  6
  min_distance_to_players    40
place_on_specific_land_id     21
}
```

---

### 94

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `BASE_FOREST` 29 tiles away from the middle of the towns.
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

**Vitruvius:** `set_avoid_player_start_areas` was 26 and is now 29 tiles, a little more or less. Other terrains have their own number.

Instead of lines 416 to 424:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 6
    number_of_clumps 12
    set_scale_by_groups
    set_avoid_player_start_areas 29
    spacing_to_other_terrain_types 4
  }
```

---

### 95

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 95 percent of the map, not 85. Change `JUNGLE` from 15 to 17 percent.
>
> The script has 13,722 characters in 653 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-21 <LAND_GENERATION>: 1 blocks, 0 `if`
>   8 base_terrain WATER
>   10-19 create_player_lands
> 22-42 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
>   24-31 create_terrain JUNGLE
>   33-39 create_terrain GRASS
>   39 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 43-632 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
> 633-653 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: JUNGLE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 10 to 19:
> ```rms
> create_player_lands
> {
>      terrain_type GRASS3
>      land_percent 85
>      base_size 15
>      border_fuzziness 40
>      clumping_factor 20
>      set_zone_randomly
>      other_zone_avoidance_distance 20
> }
> ```
>
> Lines 24 to 31:
> ```rms
> create_terrain JUNGLE
> {
>      base_terrain GRASS3
>      number_of_clumps 15
>      spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>      land_percent 15
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_player_lands`:** `land_percent` was 85 and is now 95. That is for all players together: with eight, each has an eighth of it.
- **`create_terrain JUNGLE`:** `land_percent` was 15 and is now 17. It is a share of the whole map, divided among the clumps, and only ground of `GRASS3` can become wood.

Instead of lines 10 to 19:
```rms
create_player_lands
{
     terrain_type GRASS3
     land_percent 95
     base_size 15
     border_fuzziness 40
     clumping_factor 20
     set_zone_randomly
     other_zone_avoidance_distance 20
}
```

Instead of lines 24 to 31:
```rms
create_terrain JUNGLE
{
     base_terrain GRASS3
     number_of_clumps 15
     spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
     land_percent 17
}
```

---

### 96

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 4 berry bushes here, not 6.
>
> The script has 7,912 characters in 504 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-35 <LAND_GENERATION>: 1 blocks, 1 `if`
> 36-176 <TERRAIN_GENERATION>: 0 blocks, 6 `if`
> 177-484 <OBJECTS_GENERATION>: 20 blocks, 2 `if`
>   179-239 if DESERT_MAP / else: PALMTREE, OAKTREE
>   241-247 create_object TOWN_CENTER for every player
>   249-254 create_object VILLAGER for every player
>   256-262 create_object SCOUT for every player
>   264-288 if REGICIDE: VILLAGER, KING, CASTLE
>   290-298 create_object SHEEP for every player
>   300-310 create_object SHEEP for every player
>   312-321 create_object DEER for every player
>   323-332 create_object BOAR for every player
>   334-342 create_object BOAR for every player
>   344-354 create_object FORAGE for every player
>   356-367 create_object GOLD for every player
>   369-380 create_object GOLD for every player
>   382-393 create_object GOLD for every player
>   395-406 create_object STONE for every player
>   408-419 create_object STONE for every player
>   421-432 create_object GOLD
>   434-445 create_object STONE
>   447-455 create_object WOLF for every player
>   457-466 create_object WOLF
>   468-474 create_object RELIC
>   476-483 create_object SHORE_FISH
> 485-499 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 500-504 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: DESERT_MAP.
>
> Lines 344 to 354:
> ```rms
> create_object FORAGE
> {
> number_of_objects 6
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 10
> max_distance_to_players 13
> min_distance_group_placement 5
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 6 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 344 to 354:
```rms
create_object FORAGE
{
number_of_objects 4
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 13
min_distance_group_placement 5
}
```

---

### 97

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make these gold piles richer, but not more of them. Each pile of this stone should hold 100 less.
>
> The script has 14,732 characters in 578 lines. What stands where:
> 1-7 before the first section: 0 blocks, 0 `if`
> 8-52 <PLAYER_SETUP>: 0 blocks, 3 `if`
> 53-113 <LAND_GENERATION>: 2 blocks, 0 `if`
> 114-125 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 126-137 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 138-245 <TERRAIN_GENERATION>: 25 blocks, 2 `if`
> 246-578 <OBJECTS_GENERATION>: 22 blocks, 5 `if`
>   249-258 create_object SNOW_PINE_TREE
>   261-265 create_object TOWN_CENTER for every player
>   266-273 if KINGGAME: CASTLE
>   276-286 create_object GOLD for every player
>   288-298 create_object STONE for every player
>   300-319 if KINGGAME: KING, VILLAGER
>   322-328 create_object VILLAGER for every player
>   331 #const ONGRID_PLACEHOLDER 278
>   332-350 if DE_AVAILABLE / else: TRANSPORT_SHIP
>   353-363 create_object SNOW_PINE_TREE for every player
>   364-374 create_object SNOW_PINE_TREE for every player
>   377-384 create_object BOAR for every player
>   386-398 if KINGGAME / else: SHEEP
>   401-432 create_object RELIC
>   435-441 create_object MAP_REVEALER for every player
>   443-450 create_object GRAVE
>   451 #const DLC_PENGUIN 639
>   452-463 if DE_AVAILABLE: DLC_PENGUIN
>   464-471 create_object SKELETON
>   474-488 create_object GOLD
>   490-504 create_object STONE
>   511-517 create_object SHIPWRECK
>   518-524 create_object SHIPWRECK2
>   527 #const ICE_PATCH 728
>   528-533 create_object ICE_PATCH
>   536-544 create_object MARLIN1
>   545-553 create_object MARLIN2
>   554-562 create_object SALMON
>   563-569 create_object SHORE_FISH
>   572-576 create_object HAWK
>   578 ´
>
> Names that exist: ICE_PATCH = 728, DLC_PENGUIN = 639, ONGRID_PLACEHOLDER = 278, DATA_MODE_FLAGS = 1, GAIA_SET_PLAYER_DATA = -10, ATTR_SET = 0, AMOUNT_GOLD = 3, GUARDSTATE_KING, KINGGAME, ICE_BEACH = 37, ICE_OTHER = 26, PLACEHOLDER = 16, SNOW_DIRT2 = 36.
>
> Lines 276 to 286:
> ```rms
> create_object GOLD
> {
>   number_of_objects 10
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   set_circular_placement
>   min_distance_group_placement 4
> }
> ```
>
> Lines 288 to 298:
> ```rms
> create_object STONE
> {
>   number_of_objects 10
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   set_circular_placement
>   min_distance_group_placement 4
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object GOLD`:** `resource_delta 300` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it. The number is my choice; change it as you like.
- **`create_object STONE`:** `resource_delta -100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

Instead of lines 276 to 286:
```rms
create_object GOLD
{
  number_of_objects 10
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 4
  resource_delta 300
}
```

Instead of lines 288 to 298:
```rms
create_object STONE
{
  number_of_objects 10
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  set_circular_placement
  min_distance_group_placement 4
  resource_delta -100
}
```

---

### 98

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The water has too many salmons.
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
> Lines 702 to 709:
> ```rms
> create_object SALMON
> {
>   number_of_objects 30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 5
>   max_distance_to_other_zones 2
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 30 and is now 15. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

Instead of lines 702 to 709:
```rms
create_object SALMON
{
  number_of_objects 15
  set_gaia_object_only
  set_scaling_to_map_size
  temp_min_distance_group_placement 5
  max_distance_to_other_zones 2
}
```

---

### 99

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 72 percent of the map, not 55.
>
> The script has 13,141 characters in 703 lines. What stands where:
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-16 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 17-72 <LAND_GENERATION>: 5 blocks, 0 `if`
>   18 base_terrain GRASS
>   20-28 create_land
>   30-38 create_land
>   40-48 create_land
>   50-58 create_land
>   60-71 create_player_lands
> 73-95 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
> 96-703 <OBJECTS_GENERATION>: 23 blocks, 16 `if`
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, SY_JDGROSSROX.
>
> Lines 60 to 71:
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

**Vitruvius:** `land_percent` was 55 and is now 72. That is for all players together: with eight, each has an eighth of it.

Instead of lines 60 to 71:
```rms
create_player_lands
{
  terrain_type GRASS2
  land_percent 72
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

### 100

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 4 berry bushes here, not 6. Each pile of this stone should hold 100 less.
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
> Lines 448 to 459:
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
> Lines 479 to 491:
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

**Vitruvius:** - **`create_object FORAGE`:** `number_of_objects` was 6 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object STONE`:** `resource_delta -100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

Instead of lines 448 to 459:
```rms
create_object FORAGE
{
  number_of_objects          4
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

Instead of lines 479 to 491:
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
  resource_delta -100
}
```

---

### 101

> **They ask:** The water has too many shore fishs.
>
> > *[Map of 7,912 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 15 and is now 7. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

This goes out:

```rms
create_object SHORE_FISH
{
number_of_objects 15
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 5
min_distance_group_placement 3
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
number_of_objects 7
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 5
min_distance_group_placement 3
}
```

All else stays as it was. I have read it, not played it.

---

### 102

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 52 percent of the map, not 40. More relics, please.
>
> The script has 14,410 characters in 734 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-67 <LAND_GENERATION>: 5 blocks, 0 `if`
>   8 base_terrain LEAVES
>   10-21 create_player_lands
>   23-32 create_land
>   34-43 create_land
>   45-54 create_land
>   56-65 create_land
> 68-143 <TERRAIN_GENERATION>: 9 blocks, 0 `if`
> 144-734 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>   144 #define TCMODE
>   145-151 create_object TOWN_CENTER for every player
>   151 #define INGENTING #define NORMALVILLS
>   152-157 create_object VILLAGER for every player
>   158-177 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   178 #define NIC
>   179-183 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   184 #define HOVINKO
>   185-190 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   192 #const STORMY_DOG 862
>   193-217 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   219-225 create_object DORADO
>   226-232 create_object TUNA
>   233-239 create_object SNAPPER
>   240-257 dice: 2 chances
>   259-265 create_object SHORE_FISH
>   266-272 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   274-292 create_object DORADO
>   293-311 create_object TUNA
>   312-330 create_object SNAPPER
>   331-372 dice: 2 chances
>   374-380 create_object SHORE_FISH
>   381-386 create_object RELIC
>   387-390 dice: AMERICANSTYLE, EUROPEANSTYLE
>   392-400 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   402-404 if SPLITNOMAD / STANDARD_RESOURCES
>   406-421 if DEATH_MATCH / else
>   423-425 if SPLITNOMAD / STANDARD_RESOURCES
>   427-450 if DEATH_MATCH / else
>   452-454 if SPLITNOMAD / STANDARD_RESOURCES
>   456-470 if DEATH_MATCH / else
>   472-474 if SPLITNOMAD / STANDARD_RESOURCES
>   476-490 if DEATH_MATCH / else
>   492-494 if SPLITNOMAD / STANDARD_RESOURCES
>   496-508 if DEATH_MATCH / else
>   510-512 if SPLITNOMAD / STANDARD_RESOURCES
>   514-519 create_object SCOUT for every player
>   521-530 create_object SHEEP for every player
>   532-541 create_object SHEEP for every player
>   543-552 create_object SHEEP for every player
>   554-563 create_object DEER for every player
>   565-574 create_object BOAR for every player
>   576-585 create_object BOAR for every player
>   588-599 create_object GOLD for every player
>   602-613 create_object GOLD for every player
>   ... more ...
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 10 to 21:
> ```rms
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 40
>   border_fuzziness 15
> clumping_factor 12
> base_size 14
> bottom_border 15
> top_border 15
> left_border 15
> right_border 15
> }
> ```
>
> Lines 381 to 386:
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

**Vitruvius:** - **`create_player_lands`:** `land_percent` was 40 and is now 52. That is for all players together: with eight, each has an eighth of it.
- **`create_object RELIC`:** `number_of_objects` was 5 and is now 11. The number is my choice; change it as you like.

Instead of lines 10 to 21:
```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 52
  border_fuzziness 15
clumping_factor 12
base_size 14
bottom_border 15
top_border 15
left_border 15
right_border 15
}
```

Instead of lines 381 to 386:
```rms
create_object RELIC
{
   number_of_objects            11
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

---

### 103

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: 40 hills instead of 20.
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

**Vitruvius:** `number_of_clumps` was 20 and is now 40. `number_of_tiles` stays and is divided among them, so each hill is smaller now.

Instead of lines 373 to 380:
```rms
create_elevation        7
{
  base_terrain      BASE_1
  number_of_clumps     40
  number_of_tiles     6000
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 104

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make these gold piles richer, but not more of them.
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
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `resource_delta 300` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it. The number is my choice; change it as you like.

Instead of lines 499 to 510:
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
  resource_delta 300
}
```

---

### 105

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `JUNGLE` 15 tiles away from the middle of the towns.
>
> The script has 16,157 characters in 854 lines. What stands where:
> 38-44 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 45-79 <LAND_GENERATION>: 2 blocks, 0 `if`
> 80-111 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
>   84-92 create_terrain PALM_DESERT
>   94-100 create_terrain JUNGLE
>   104-110 create_terrain WATER
> 112-854 <OBJECTS_GENERATION>: 19 blocks, 12 `if`
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD.
>
> Lines 94 to 100:
> ```rms
> create_terrain JUNGLE
> {
>      base_terrain GRASS2
>      spacing_to_other_terrain_types 0
>      land_percent 3
>      number_of_clumps 20
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 94 to 100:
```rms
create_terrain JUNGLE
{
     base_terrain GRASS2
     spacing_to_other_terrain_types 0
     land_percent 3
     number_of_clumps 20
     set_avoid_player_start_areas 15
}
```

---

### 106

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little land of their own.
>
> The script has 13,464 characters in 697 lines. What stands where:
> 4-13 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 14-36 <LAND_GENERATION>: 2 blocks, 0 `if`
>   15 base_terrain GROUND
>   16-26 create_player_lands
>   27-36 create_land
> 37-59 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 60-93 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 94-697 <OBJECTS_GENERATION>: 24 blocks, 16 `if`
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, PATCH = 9, MIDTERR = 14, WOODS = 13, GROUND = 6, SY_SAHARA.
>
> Lines 16 to 26:
> ```rms
> create_player_lands
> {
>   terrain_type GROUND
>   left_border 1
>   right_border 1
>   top_border 1
>   bottom_border 1
>   land_percent 25
>   base_size 9
>   other_zone_avoidance_distance 35
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 25 and is now 35. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

Instead of lines 16 to 26:
```rms
create_player_lands
{
  terrain_type GROUND
  left_border 1
  right_border 1
  top_border 1
  bottom_border 1
  land_percent 35
  base_size 9
  other_zone_avoidance_distance 35
}
```

---

### 107

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 3 gold piles here, not 4.
>
> The script has 5,485 characters in 369 lines. What stands where:
> 5-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-131 <LAND_GENERATION>: 12 blocks, 0 `if`
> 132-141 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 142-209 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
> 210-369 <OBJECTS_GENERATION>: 13 blocks, 1 `if`
>   212-217 create_object TOWN_CENTER for every player
>   218-223 create_object VILLAGER for every player
>   224-229 create_object SCOUT for every player
>   231-255 if REGICIDE: VILLAGER, KING, CASTLE
>   257-265 create_object JUNGLETREE for every player
>   267-275 create_object OAKTREE for every player
>   277-290 create_object STONE for every player
>   292-303 create_object GOLD for every player
>   305-314 create_object SHEEP for every player
>   316-325 create_object SHEEP for every player
>   327-337 create_object FORAGE for every player
>   339-347 create_object BOAR for every player
>   349-357 create_object DEER for every player
>   359-369 create_object GOLD
>
> Lines 292 to 303:
> ```rms
> create_object GOLD
> {
> number_of_objects 4
> number_of_groups 1
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 12
> max_distance_to_players 16
> min_distance_group_placement 4
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 4 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 292 to 303:
```rms
create_object GOLD
{
number_of_objects 3
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 12
max_distance_to_players 16
min_distance_group_placement 4
}
```

---

### 108

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `PINE_FOREST` should stand in 64 pieces, not 32.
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

**Vitruvius:** `number_of_clumps` was 32 and is now 64. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 162 to 170:
```rms
create_terrain PINE_FOREST
{
     base_terrain GRASS
     spacing_to_other_terrain_types 5
     land_percent 18
     number_of_clumps 64
     set_scale_by_groups
     set_avoid_player_start_areas
}
```

---

### 109

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 17 to 33 tiles from the town.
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
> Lines 392 to 402:
> ```rms
> create_object DEER
> {
>   number_of_objects          4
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

**Vitruvius:** The ring was 14 to 30 tiles and is now 17 to 33. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 392 to 402:
```rms
create_object DEER
{
  number_of_objects          4
  group_variance             1
  group_placement_radius     3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    17
  max_distance_to_players    33
}
```

---

### 110

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The gold should lie 6 to 10 tiles from the town.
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
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 10 to 14 tiles and is now 6 to 10. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 1015 to 1027:
```rms
create_object GOLD
{
  number_of_objects 3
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

[Next page](tune_v1_06.md)
