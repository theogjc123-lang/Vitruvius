# For the next class: small wishes about a real map, number by number, page 30 of 30

### 640

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills are too low. Sometimes `EDGE_FOREST` grows right beside my Town Center. Stop that.
>
> The script has 197,900 characters in 7,348 lines. What stands where:
> 1-1926 before the first section: 0 blocks, 75 `if`
> 1927-2245 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2246-2317 <LAND_GENERATION>: 1 blocks, 1 `if`
> 2318-2325 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   2319-2324 create_elevation 3
> 2326-4330 <TERRAIN_GENERATION>: 189 blocks, 12 `if`
>   2327-2343 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2345-2351 create_terrain SLOPE_TERRAIN
>   2353-2359 create_terrain PLACEHOLDER_TERRAIN
>   2362 #define DYNAMIC_SIZE
>   2363 #define ENABLE_AVOIDANCE
>   2364 #define AVOID_SPAWN
>   2365 if SECURE_FOREST
>     2366-2410 if 1_PLAYER_GAME / 2_PLAYER_GAME / 3_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / ...
>     2412-2445 if INDEPENDENT_FOREST / else
>     2447-2462 if ONE_GENERATION: REPLACE_A
>     2464-2479 if TWO_GENERATION: REPLACE_B
>     2481-2496 if THREE_GENERATION: REPLACE_C
>     2498-2513 if FOUR_GENERATION: REPLACE_D
>     2515-2530 if FIVE_GENERATION: REPLACE_E
>     2532-2547 if SIX_GENERATION: REPLACE_F
>     2549-2564 if SEVEN_GENERATION: REPLACE_G
>     2566-2581 if EIGHT_GENERATION: REPLACE_H
>     2583-2589 create_terrain ORIGIN_PLACEHOLDER
>     2591-2597 create_terrain ORIGIN_PLACEHOLDER
>     2599-2605 create_terrain ORIGIN_PLACEHOLDER
>     2607-2613 create_terrain ORIGIN_PLACEHOLDER
>     2615-2621 create_terrain ORIGIN_PLACEHOLDER
>     2623-2629 create_terrain ORIGIN_PLACEHOLDER
>     2631-2637 create_terrain ORIGIN_PLACEHOLDER
>     2639-2645 create_terrain ORIGIN_PLACEHOLDER
>     2647-2653 create_terrain ORIGIN_PLACEHOLDER
>     2655-2661 create_terrain ORIGIN_PLACEHOLDER
>     2663-2669 create_terrain ORIGIN_PLACEHOLDER
>     2671-2677 create_terrain ORIGIN_PLACEHOLDER
>     2679-2685 create_terrain ORIGIN_PLACEHOLDER
>     2687-2693 create_terrain ORIGIN_PLACEHOLDER
>     2695-2701 create_terrain ORIGIN_PLACEHOLDER
>     2703-2709 create_terrain ORIGIN_PLACEHOLDER
>     2711-2717 create_terrain ORIGIN_PLACEHOLDER
>     2719-2725 create_terrain ORIGIN_PLACEHOLDER
>     2727-2733 create_terrain ORIGIN_PLACEHOLDER
>     2735-2741 create_terrain ORIGIN_PLACEHOLDER
>     2743-2749 create_terrain ORIGIN_PLACEHOLDER
>     2751-2757 create_terrain ORIGIN_PLACEHOLDER
>     2759-2765 create_terrain ORIGIN_PLACEHOLDER
>     2767-2773 create_terrain ORIGIN_PLACEHOLDER
>     2775-2781 create_terrain ORIGIN_PLACEHOLDER
>     2783-2789 create_terrain ORIGIN_PLACEHOLDER
>     2791-2797 create_terrain ORIGIN_PLACEHOLDER
>     2799-2805 create_terrain ORIGIN_PLACEHOLDER
>   ... more ...
> 4331-4350 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 4351-7348 <OBJECTS_GENERATION>: 105 blocks, 49 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, DECREASE_RESTRICTIONS, INVALID_FOREST.
>
> Actor areas that are taken: 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 2319 to 2324:
> ```rms
>   create_elevation 3
>   {
>     base_terrain EDGE_TERRAIN
>     number_of_tiles 1000000
>     number_of_clumps 512
>   }
> ```
>
> Lines 4259 to 4266:
> ```rms
>   create_terrain EDGE_FOREST
>   {
>     base_terrain EDGE_TERRAIN
>     land_percent 6
>     number_of_clumps 32
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_elevation 3`:** the number behind `create_elevation` is the greatest height. It was 3 and is now 7. Hills on little ground cannot rise so high, so a few stay lower. The number is my choice; change it as you like.
- **`create_terrain EDGE_FOREST`:** `set_avoid_player_start_areas 10` keeps this wood about 10 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition. The number is my choice; change it as you like.

Instead of lines 2319 to 2324:
```rms
  create_elevation 7
  {
    base_terrain EDGE_TERRAIN
    number_of_tiles 1000000
    number_of_clumps 512
  }
```

Instead of lines 4259 to 4266:
```rms
  create_terrain EDGE_FOREST
  {
    base_terrain EDGE_TERRAIN
    land_percent 6
    number_of_clumps 32
    set_scale_by_groups
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas 10
  }
```

---

### 641

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players start too far from the middle. The berry bushes should lie 15 to 19 tiles from the town. Bring the boars nearer to the towns.
>
> The script has 15,978 characters in 685 lines. What stands where:
> 1-8 before the first section: 0 blocks, 0 `if`
> 9-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-42 <LAND_GENERATION>: 2 blocks, 0 `if`
>   17 base_terrain DESERT
>   19-26 create_player_lands
>   29-40 create_land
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
> Lines 19 to 26:
> ```rms
> create_player_lands {
>   terrain_type DESERT
>   number_of_tiles 0
>   base_size 14
>   base_elevation 7
>   circle_radius 38 0
>   zone 1
> }
> ```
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
> Lines 574 to 582:
> ```rms
> create_object BOAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   min_distance_to_players 16  /* further distances removed to make boar stealing harder and reduce unlucky map generations */
>   max_distance_to_players 19
>   set_circular_placement
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_player_lands`:** `circle_radius` was 38 and is now 32: percent of the map's width, from the middle to each player. So they stand closer together, and fighting begins sooner. The number is my choice; change it as you like.
- **`create_object FORAGE`:** the ring was 9 to 13 tiles and is now 15 to 19. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object BOAR`:** the ring was 16 to 19 tiles and is now 13 to 16. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 19 to 26:
```rms
create_player_lands {
  terrain_type DESERT
  number_of_tiles 0
  base_size 14
  base_elevation 7
  circle_radius 32 0
  zone 1
}
```

Instead of lines 386 to 397:
```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 15
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 3
}
```

Instead of lines 574 to 582:
```rms
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  min_distance_to_players 13  /* further distances removed to make boar stealing harder and reduce unlucky map generations */
  max_distance_to_players 16
  set_circular_placement
}
```

---

### 642

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want fewer but larger woods. Look at `BAMBOO`.
>
> The script has 15,826 characters in 801 lines. What stands where:
> 2-62 <PLAYER_SETUP>: 0 blocks, 9 `if`
> 63-75 <LAND_GENERATION>: 1 blocks, 0 `if`
> 76-106 <TERRAIN_GENERATION>: 3 blocks, 1 `if`
>   77-82 create_terrain GRASS
>   84-92 create_terrain BAMBOO
>   94-99 create_terrain GRASS2
>   99 #define STANDARD_RESOURCES
>   100-102 if TINY_MAP / SMALL_MAP
>   103 #define TEAM_RANDOM
> 107-777 <OBJECTS_GENERATION>: 20 blocks, 29 `if`
> 778-801 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FOREST__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 84 to 92:
> ```rms
> create_terrain BAMBOO {
>   base_terrain GRASS
>   land_percent 12
>   number_of_clumps 15
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 8
>   clumping_factor 100
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 15 and is now 7. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 84 to 92:
```rms
create_terrain BAMBOO {
  base_terrain GRASS
  land_percent 12
  number_of_clumps 7
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 8
  clumping_factor 100
}
```

---

### 643

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little land of their own.
>
> The script has 14,811 characters in 740 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-23 <LAND_GENERATION>: 1 blocks, 0 `if`
>   8 base_terrain WATER
>   10-22 create_player_lands
> 24-71 <TERRAIN_GENERATION>: 6 blocks, 0 `if`
> 72-740 <OBJECTS_GENERATION>: 29 blocks, 16 `if`
>
> Names that exist: PINE__, ISLAND_BAD, ISLAND_DECENT, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH.
>
> Lines 10 to 22:
> ```rms
> create_player_lands
> {
>      terrain_type GRASS
>      land_percent 65
>      border_fuzziness 15
>      clumping_factor 20
>      other_zone_avoidance_distance 6
> base_size 14
> bottom_border 16
> top_border 16
> left_border 16
> right_border 16
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 65 and is now 75. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

Instead of lines 10 to 22:
```rms
create_player_lands
{
     terrain_type GRASS
     land_percent 75
     border_fuzziness 15
     clumping_factor 20
     other_zone_avoidance_distance 6
base_size 14
bottom_border 16
top_border 16
left_border 16
right_border 16
}
```

---

### 644

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The woods stand too close to the towns. Look at `FOREST`. A few more berry bushes for every player.
>
> The script has 26,408 characters in 964 lines. What stands where:
> 1-25 before the first section: 0 blocks, 0 `if`
> 26-56 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 57-90 <LAND_GENERATION>: 5 blocks, 0 `if`
> 91-108 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 109-203 <TERRAIN_GENERATION>: 10 blocks, 0 `if`
>   110 color_correction CC_AUTUMN
>   112-120 create_terrain LEAVES
>   122-126 create_terrain GRASS2
>   128-134 create_terrain FOREST
>   147-153 create_terrain DLC_FORESTAUTUMN
>   157-162 create_terrain MUD
>   163-170 create_terrain MUDDY_SHALLOW
>   171-178 create_terrain WATER_GREEN
>   180-185 create_terrain MUD
>   187-193 create_terrain DIRT2
>   195-201 create_terrain DLC_DRYGRASS
> 204-964 <OBJECTS_GENERATION>: 41 blocks, 12 `if`
>   206-210 create_object PH_NEUTRAL_OFF for every player
>   211-215 create_object PH_NEUTRAL_OFF for every player
>   216-220 create_object PH_NEUTRAL_OFF for every player
>   221-225 create_object PH_NEUTRAL_OFF for every player
>   226-230 create_object PH_NEUTRAL_OFF for every player
>   231-235 create_object PH_NEUTRAL_OFF for every player
>   239-246 if TINY_MAP / SMALL_MAP / MEDIUM_MAP / LARGE_MAP / HUGE_MAP / ...: 60, 72, 84, 100 and 3 more
>   258-264 if EW_DARK: EW_REVEALER
>   266-271 create_object TOWN_CENTER for every player
>   274-280 create_object ONGRID_PLACEHOLDER_2 for every player
>   281-287 create_object ONGRID_PLACEHOLDER_2 for every player
>   288-294 create_object ONGRID_PLACEHOLDER_2 for every player
>   295-301 create_object ONGRID_PLACEHOLDER_2 for every player
>   302-308 create_object ONGRID_PLACEHOLDER_2 for every player
>   309-315 create_object ONGRID_PLACEHOLDER_2 for every player
>   316-322 create_object ONGRID_PLACEHOLDER_2 for every player
>   324-371 if EW_DARK / else: SCOUT, VILLAGER, KING, CASTLE
>   373-419 if EW_DARK: PH_NEUTRAL_OFF
>   421 if EW_DARK
>     422-424 if EMPIRE_WARS / else: PH_NEUTRAL_OFF, HERDABLE_A
>     425 {
>     426 set_place_for_every_player
>     427-438 if EMPIRE_WARS / else
>     439 find_closest
>     440 max_distance_to_other_zones 2
>     441 avoid_forest_zone 1
>     442 avoid_cliff_zone 1
>     443 actor_area 20
>     444 }
>     446-467 create_object HERDABLE_A for every player
>     469-497 if EW_FEUDAL / else: HERDABLE_B
>     499-522 create_object LUREABLE_A for every player
>   523 endif of EW_DARK
>   525-578 if EMPIRE_WARS: PH_PLAYER_OFF
>   580-591 if EW_DARK: S_STRAGGLER
>   593 if EW_DARK
>     594-596 dice: EQUALITY_A
>     597-599 dice: EQUALITY_B
>     600-602 dice: EQUALITY_C
>     603-605 if EQUALITY_A / else: LUMBERJACK_MALE, LUMBERJACK_FEMALE
>     606 {
>     607 set_place_for_every_player
>     608 actor_area_to_place_in 11
>     609 place_on_forest_zone
>     610 actor_area 2
>   ... more ...
>
> Names that exist: EQUALITY_C, EQUALITY_B, EQUALITY_A, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_REVEALER = 851, EW_DARK, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, S_STRAGGLER = 1250.
>
> Actor areas that are taken: 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 5100 (PH_NEUTRAL_OFF), 5101 (PH_NEUTRAL_OFF), 5103 (PH_NEUTRAL_OFF), 5104 (PH_NEUTRAL_OFF), 20 (HERDABLE_A), 1113 (HERDABLE_A), 21 (HERDABLE_B), 30 (LUREABLE_A), 2 (PH_PLAYER_OFF), 11 (S_STRAGGLER), 1300 (HOUSE), 6 (SHEEP), 10012 (GOLD).
>
> Lines 128 to 134:
> ```rms
> create_terrain FOREST {
>   base_terrain GRASS2
>   land_percent 7
>   number_of_clumps 25
>   set_scale_by_groups
>   set_avoid_player_start_areas 20
> }
> ```
>
> Lines 740 to 753:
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
>   actor_area 11
>   actor_area_radius 11
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_terrain FOREST`:** `set_avoid_player_start_areas` was 20 and is now 25 tiles, a little more or less. Other terrains have their own number. The number is my choice; change it as you like.
- **`create_object FORAGE`:** `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 128 to 134:
```rms
create_terrain FOREST {
  base_terrain GRASS2
  land_percent 7
  number_of_clumps 25
  set_scale_by_groups
  set_avoid_player_start_areas 25
}
```

Instead of lines 740 to 753:
```rms
create_object FORAGE {
  number_of_objects 7
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 3
  actor_area 11
  actor_area_radius 11
}
```

---

### 645

> **They ask:** Every player should have 5 stone piles here, not 2.
>
> > *[Map of 10,131 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 2 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object STONE /* primary */
{
  number_of_objects 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    12
    max_distance_to_players    12
  min_distance_group_placement  7
}
```

and this comes in:

```rms
create_object STONE /* primary */
{
  number_of_objects 5
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    12
    max_distance_to_players    12
  min_distance_group_placement  7
}
```

All else stays as it was. I have read it, not played it.

---

[Back to the list](README.md)
