# For the next class: small wishes about a real map, number by number, page 27 of 30

### 572

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A few more deer for every player.
>
> The script has 15,047 characters in 750 lines. What stands where:
> 2-9 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 10-59 <LAND_GENERATION>: 5 blocks, 0 `if`
> 60-75 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 76-107 <TERRAIN_GENERATION>: 3 blocks, 1 `if`
> 108-750 <OBJECTS_GENERATION>: 22 blocks, 28 `if`
>   ... more ...
>   190-196 create_object TUNA
>   197-203 create_object SNAPPER
>   204-221 dice: 2 chances
>   223-229 create_object SHORE_FISH
>   230-235 create_object RELIC
>   236-239 dice: AMERICANSTYLE, EUROPEANSTYLE
>   241-249 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   251-253 if SPLITNOMAD / STANDARD_RESOURCES
>   255-270 if DEATH_MATCH / else
>   272-274 if SPLITNOMAD / STANDARD_RESOURCES
>   276-299 if DEATH_MATCH / else
>   301-303 if SPLITNOMAD / STANDARD_RESOURCES
>   305-319 if DEATH_MATCH / else
>   321-323 if SPLITNOMAD / STANDARD_RESOURCES
>   325-339 if DEATH_MATCH / else
>   341-343 if SPLITNOMAD / STANDARD_RESOURCES
>   345-357 if DEATH_MATCH / else
>   359-361 if SPLITNOMAD / STANDARD_RESOURCES
>   363-368 create_object SCOUT for every player
>   370-379 create_object SHEEP for every player
>   381-390 create_object SHEEP for every player
>   392-401 create_object SHEEP for every player
>   403-412 create_object DEER for every player
>   414-423 create_object BOAR for every player
>   425-434 create_object BOAR for every player
>   437-448 create_object GOLD for every player
>   451-462 create_object GOLD for every player
>   465-477 create_object GOLD for every player
>   480-491 create_object STONE for every player
>   494-506 create_object STONE for every player
>   509-519 create_object FORAGE for every player
>   520-531 if TINY_MAP: GOLD
>   533-544 if SMALL_MAP: GOLD
>   546-558 if MEDIUM_MAP: GOLD
>   560-572 if LARGE_MAP: GOLD
>   574-586 if HUGE_MAP: GOLD
>   588-600 if GIGANTIC_MAP: GOLD
>   602-614 if TINY_MAP: STONE
>   616-628 if SMALL_MAP: STONE
>   630-642 if MEDIUM_MAP: STONE
>   644-656 if LARGE_MAP: STONE
>   658-670 if HUGE_MAP: STONE
>   672-684 if GIGANTIC_MAP: STONE
>   686-698 if LARGE_MAP: FORAGE
>   700-712 if HUGE_MAP: FORAGE
>   ... more ...
>
> Names that exist: JUNGLE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 403 to 412:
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

**Vitruvius:** `number_of_objects` was 4 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 403 to 412:
```rms
create_object DEER
{
  number_of_objects 5
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 30
}
```

---

### 573

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 7 berry bushes here, not 6.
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
> Lines 327 to 337:
> ```rms
> create_object FORAGE
> {
> number_of_objects 6
> set_tight_grouping
> group_placement_radius 4
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 10
> max_distance_to_players 12
> min_distance_group_placement 4
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 327 to 337:
```rms
create_object FORAGE
{
number_of_objects 7
set_tight_grouping
group_placement_radius 4
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 4
}
```

---

### 574

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want fewer but larger woods. Look at `BASE_FOREST`.
>
> The script has 173,998 characters in 6,099 lines. What stands where:
> 1-1888 before the first section: 0 blocks, 75 `if`
> 1889-2207 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2208-2378 <LAND_GENERATION>: 11 blocks, 2 `if`
> 2379-2381 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 2382-2646 <TERRAIN_GENERATION>: 25 blocks, 1 `if`
>   2383-2399 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2401-2407 create_terrain FISH_CENTER
>   2409-2415 create_terrain FISH_CENTER
>   2417-2423 create_terrain FISH_CENTER
>   2425-2431 create_terrain FISH_CENTER
>   2433-2439 create_terrain FISH_CENTER
>   2441-2447 create_terrain FISH_CENTER
>   2449-2455 create_terrain FISH_CENTER
>   2457-2463 create_terrain FISH_CENTER
>   2465-2488 create_terrain FISH_WATER
>   2490-2497 create_terrain FISH_TERRAIN
>   2499-2506 create_terrain FISH_TERRAIN
>   2508-2515 create_terrain FISH_TERRAIN
>   2517-2524 create_terrain FISH_TERRAIN
>   2526-2533 create_terrain FISH_TERRAIN
>   2535-2542 create_terrain FISH_TERRAIN
>   2544-2551 create_terrain FISH_TERRAIN
>   2553-2560 create_terrain FISH_TERRAIN
>   2562-2570 create_terrain BASE_FOREST
>   2572-2579 create_terrain BASE_BLEND_A
>   2581-2588 create_terrain BASE_BLEND_B
>   2590-2597 create_terrain BASE_BLEND_C
>   2599-2620 create_terrain TERRAIN_SHALLOWS
>   2622-2628 create_terrain WATER_A
>   2630-2637 create_terrain WATER_C
>   2639-2645 create_terrain MIDDLE_BLEND
> 2647-2657 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2658-6099 <OBJECTS_GENERATION>: 128 blocks, 46 `if`
>
> Names that exist: AESTHETICS, PLACEMENT_B, PLACEMENT_A, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (ROCK_B), 502 (PH_GENERIC_ON), 101 (RELIC).
>
> Lines 2562 to 2570:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 6
>     number_of_clumps 16
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 6
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 16 and is now 8. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 2562 to 2570:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 6
    number_of_clumps 8
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 6
  }
```

---

### 575

> **They ask:** Change `JUNGLE` from 5 to 8 percent.
>
> > *[Map of 12,109 characters, whole in the lesson itself.]*

**Vitruvius:** `land_percent` was 5 and is now 8. It is a share of the whole map, divided among the clumps, and only ground of `GRASS2` can become wood.

This goes out:

```rms
create_terrain JUNGLE
{
  base_terrain GRASS2
  land_percent 5
  number_of_clumps 32
  set_scale_by_groups
  spacing_to_other_terrain_types 2
  set_avoid_player_start_areas
}
```

and this comes in:

```rms
create_terrain JUNGLE
{
  base_terrain GRASS2
  land_percent 8
  number_of_clumps 32
  set_scale_by_groups
  spacing_to_other_terrain_types 2
  set_avoid_player_start_areas
}
```

All else stays as it was. I have read it, not played it.

---

### 576

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills are too low.
>
> The script has 11,818 characters in 577 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-30 <LAND_GENERATION>: 1 blocks, 0 `if`
> 31-39 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   32-38 create_elevation 3
> 40-73 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 74-577 <OBJECTS_GENERATION>: 25 blocks, 16 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 32 to 38:
> ```rms
> create_elevation 3
> {
>   base_terrain GRASS3
>   number_of_tiles 2500
>   number_of_clumps 24
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 3 and is now 6. Hills on little ground cannot rise so high, so a few stay lower. The number is my choice; change it as you like.

Instead of lines 32 to 38:
```rms
create_elevation 6
{
  base_terrain GRASS3
  number_of_tiles 2500
  number_of_clumps 24
  set_scale_by_groups
}
```

---

### 577

> **They ask:** Every player should have 7 deer here, not 4. The boars should lie 9 to 19 tiles from the town.
>
> > *[Map of 11,184 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object DEER`:** `number_of_objects` was 4 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object BOAR`:** the ring was 12 to 22 tiles and is now 9 to 19. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

**1.** This goes out:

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

and this comes in:

```rms
create_object DEER
{
number_of_objects 7
number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 22
}
```

**2.** This goes out:

```rms
create_object BOAR
{
   number_of_objects 1
number_of_groups 2
set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 22
}
```

and this comes in:

```rms
create_object BOAR
{
   number_of_objects 1
number_of_groups 2
set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 19
}
```

All else stays as it was. I have read it, not played it.

---

### 578

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: More hills, but the same ground for all of them together.
>
> The script has 15,079 characters in 736 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-41 <LAND_GENERATION>: 2 blocks, 0 `if`
> 42-50 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   43-49 create_elevation 1
> 51-74 <TERRAIN_GENERATION>: 2 blocks, 1 `if`
> 75-736 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 43 to 49:
> ```rms
> create_elevation 1
> {
>   base_terrain SNOW
>   number_of_tiles 1250
>   number_of_clumps 24
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 24 and is now 48. `number_of_tiles` stays and is divided among them, so each hill is smaller now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share. The number is my choice; change it as you like.

Instead of lines 43 to 49:
```rms
create_elevation 1
{
  base_terrain SNOW
  number_of_tiles 1250
  number_of_clumps 48
  set_scale_by_groups
}
```

---

### 579

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: 20 hills instead of 10.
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

**Vitruvius:** `number_of_clumps` was 10 and is now 20. `number_of_tiles` stays and is divided among them, so each hill is smaller now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

Instead of lines 367 to 374:
```rms
create_elevation 6
{
  base_terrain LAND
  number_of_tiles 500
  number_of_clumps 20
  set_scale_by_size
  set_scale_by_groups
}
```

---

### 580

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The relics lie in a heap. Scatter them.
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

**Vitruvius:** `temp_min_distance_group_placement` was 8 and is now 20. It keeps the relics apart from each other, and troubles nothing that is placed later. The number is my choice; change it as you like.

Instead of lines 663 to 672:
```rms
create_object RELIC
{
  number_of_objects           2      /* Number of RELIC per-player */
  set_scaling_to_player_number          /* Scales number of RELIC by player count */
  min_distance_to_players       8      /* Minimum distance of RELIC generation from land origin */
  min_distance_to_map_edge   (LENGTH / 4)    /* Limiting distance to map edge - Scaled for mapsize */
  temp_min_distance_group_placement   20      /* Avoid placement of this create_object type within 8 tiles */
  enable_tile_shuffling              /* Increases randomness of object positions */
  avoid_forest_zone           2      /* Avoid FOREST tile to prevent trapped RELIC */
}
```

---

### 581

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `PALM_DESERT` from 12 to 14 percent.
>
> The script has 16,707 characters in 819 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-41 <LAND_GENERATION>: 2 blocks, 0 `if`
> 42-54 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
>   44-53 create_terrain PALM_DESERT
> 55-66 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 67-819 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 44 to 53:
> ```rms
> create_terrain PALM_DESERT
> {
>   base_terrain DIRT
>   land_percent 12
>   number_of_clumps 25
>   clumping_factor 25
>   spacing_to_other_terrain_types 3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 12 and is now 14. It is a share of the whole map, divided among the clumps, and only ground of `DIRT` can become wood.

Instead of lines 44 to 53:
```rms
create_terrain PALM_DESERT
{
  base_terrain DIRT
  land_percent 14
  number_of_clumps 25
  clumping_factor 25
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 582

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `SNOW_FOREST` 12 tiles away from the middle of the towns.
>
> The script has 15,483 characters in 838 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-93 <LAND_GENERATION>: 9 blocks, 0 `if`
> 94-124 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 125-323 <TERRAIN_GENERATION>: 15 blocks, 1 `if`
>   129-153 create_terrain GRASS
>   155-179 create_terrain DESERT
>   183-193 create_terrain PINE_FOREST
>   195-204 create_terrain PALM_DESERT
>   206-215 create_terrain SNOW_FOREST
>   217-234 create_terrain WATER
>   236-245 create_terrain BEACH
>   249-256 create_terrain MED_WATER
>   258-265 create_terrain DEEP_WATER
>   267-273 create_terrain DIRT
>   275-281 create_terrain DIRT2
>   283-289 create_terrain DIRT3
>   291-298 create_terrain GRASS_SNOW
>   300-307 create_terrain DIRT_SNOW
>   309-316 create_terrain DIRT
>   316 #define STANDARD_RESOURCES
>   317-319 if TINY_MAP / SMALL_MAP
>   320 #define TEAM_RANDOM
> 324-818 <OBJECTS_GENERATION>: 24 blocks, 16 `if`
> 819-838 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 206 to 215:
> ```rms
> create_terrain SNOW_FOREST
> {
> base_terrain SNOW
> land_percent 2
> number_of_clumps 10
> clumping_factor 100
> spacing_to_other_terrain_types 3
> set_scale_by_groups
> set_scale_by_size
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 206 to 215:
```rms
create_terrain SNOW_FOREST
{
base_terrain SNOW
land_percent 2
number_of_clumps 10
clumping_factor 100
spacing_to_other_terrain_types 3
set_scale_by_groups
set_scale_by_size
set_avoid_player_start_areas 12
}
```

---

### 583

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: 7 hills instead of 14. Every player should have 7 gold piles here, not 5.
>
> The script has 23,919 characters in 1,187 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-43 <LAND_GENERATION>: 2 blocks, 0 `if`
> 44-55 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   46-53 create_elevation 7
> 56-111 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 112-1187 <OBJECTS_GENERATION>: 33 blocks, 46 `if`
>   112 #define TCMODE
>   113-119 create_object TOWN_CENTER for every player
>   119 #define INGENTING #define NORMALVILLS
>   120-125 create_object VILLAGER for every player
>   126-145 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   146 #define NIC
>   147-151 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   152 #define HOVINKO
>   156-163 create_object SHIPWRECK for every player
>   165-173 create_object SKELETON for every player
>   175-182 create_object FLOWERS_2
>   184-191 create_object FLOWERS_1
>   192-197 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   199 #const STORMY_DOG 862
>   200-224 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   226-232 create_object DORADO
>   233-239 create_object TUNA
>   240-246 create_object SNAPPER
>   247-264 dice: 2 chances
>   266-272 create_object SHORE_FISH
>   273-279 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   281-299 create_object DORADO
>   300-318 create_object TUNA
>   319-337 create_object SNAPPER
>   338-379 dice: 2 chances
>   381-387 create_object SHORE_FISH
>   388-393 create_object RELIC
>   394-397 dice: AMERICANSTYLE, EUROPEANSTYLE
>   399-407 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   409-411 if SPLITNOMAD / STANDARD_RESOURCES
>   413-428 if DEATH_MATCH / else
>   430-432 if SPLITNOMAD / STANDARD_RESOURCES
>   434 set_loose_grouping
>   435 set_gaia_object_only
>   436 set_place_for_every_player
>   437 min_distance_to_players 10
>   438 max_distance_to_players 22
>   439 }
>   440-463 if DEATH_MATCH / else
>   465-467 if SPLITNOMAD / STANDARD_RESOURCES
>   469-483 if DEATH_MATCH / else
>   485-487 if SPLITNOMAD / STANDARD_RESOURCES
>   489-503 if DEATH_MATCH / else
>   505-507 if SPLITNOMAD / STANDARD_RESOURCES
>   509-521 if DEATH_MATCH / else
>   ... more ...
>
> Names that exist: JUNGLE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 46 to 53:
> ```rms
> create_elevation 7
> {
>   base_terrain GRASS3
>   number_of_clumps 14
>   number_of_tiles 2000
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
>
> Lines 607 to 618:
> ```rms
> create_object GOLD
> {
>   number_of_objects          5
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    8
>   max_distance_to_players    11
>   min_distance_group_placement  7
>   max_distance_to_other_zones  7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_elevation 7`:** `number_of_clumps` was 14 and is now 7. `number_of_tiles` stays and is divided among them, so each hill is broader now.
- **`create_object GOLD`:** `number_of_objects` was 5 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 46 to 53:
```rms
create_elevation 7
{
  base_terrain GRASS3
  number_of_clumps 7
  number_of_tiles 2000
  set_scale_by_groups
  set_scale_by_size
}
```

Instead of lines 607 to 618:
```rms
create_object GOLD
{
  number_of_objects          7
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    8
  max_distance_to_players    11
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

---

### 584

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the berry bushes farther from the towns.
>
> The script has 5,395 characters in 317 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-34 <LAND_GENERATION>: 2 blocks, 0 `if`
> 35-61 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 62-294 <OBJECTS_GENERATION>: 19 blocks, 1 `if`
>   64-72 create_object PINETREE for every player
>   74-82 create_object PINETREE for every player
>   84-90 create_object TOWN_CENTER for every player
>   92-97 create_object VILLAGER for every player
>   99-105 create_object SCOUT for every player
>   107-131 if REGICIDE: VILLAGER, KING, CASTLE
>   133-141 create_object SHEEP for every player
>   143-153 create_object SHEEP for every player
>   155-164 create_object DEER for every player
>   166-175 create_object BOAR for every player
>   177-185 create_object BOAR for every player
>   187-197 create_object FORAGE for every player
>   199-210 create_object GOLD for every player
>   212-223 create_object GOLD for every player
>   225-236 create_object STONE for every player
>   238-248 create_object RELIC
>   250-257 create_object SHORE_FISH
>   259-267 create_object DORADO
>   269-280 create_object GOLD
>   282-293 create_object STONE
> 295-303 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 304-317 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Lines 187 to 197:
> ```rms
> create_object FORAGE
> {
> number_of_objects 6
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 11
> max_distance_to_players 12
> min_distance_group_placement 5
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 11 to 12 tiles and is now 15 to 16. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 187 to 197:
```rms
create_object FORAGE
{
number_of_objects 6
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 15
max_distance_to_players 16
min_distance_group_placement 5
}
```

---

### 585

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want 3 relics instead of 5.
>
> The script has 13,076 characters in 632 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-29 <LAND_GENERATION>: 1 blocks, 0 `if`
> 30-43 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 44-632 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>   44 #define TCMODE
>   45-51 create_object TOWN_CENTER for every player
>   51 #define INGENTING #define NORMALVILLS
>   52-57 create_object VILLAGER for every player
>   58-77 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   78 #define NIC
>   79-83 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   84 #define HOVINKO
>   85-90 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   92 #const STORMY_DOG 862
>   93-117 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   119-125 create_object DORADO
>   126-132 create_object TUNA
>   133-139 create_object SNAPPER
>   140-157 dice: 2 chances
>   159-165 create_object SHORE_FISH
>   166-172 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   174-192 create_object DORADO
>   193-211 create_object TUNA
>   212-230 create_object SNAPPER
>   231-272 dice: 2 chances
>   274-280 create_object SHORE_FISH
>   281-286 create_object RELIC
>   287-290 dice: AMERICANSTYLE, EUROPEANSTYLE
>   292-300 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   302-304 if SPLITNOMAD / STANDARD_RESOURCES
>   306-321 if DEATH_MATCH / else
>   323-325 if SPLITNOMAD / STANDARD_RESOURCES
>   327-350 if DEATH_MATCH / else
>   352-354 if SPLITNOMAD / STANDARD_RESOURCES
>   356-370 if DEATH_MATCH / else
>   372-374 if SPLITNOMAD / STANDARD_RESOURCES
>   376-390 if DEATH_MATCH / else
>   392-394 if SPLITNOMAD / STANDARD_RESOURCES
>   396-408 if DEATH_MATCH / else
>   410-412 if SPLITNOMAD / STANDARD_RESOURCES
>   414-419 create_object SCOUT for every player
>   421-430 create_object SHEEP for every player
>   432-441 create_object SHEEP for every player
>   443-452 create_object SHEEP for every player
>   454-463 create_object DEER for every player
>   465-474 create_object BOAR for every player
>   476-485 create_object BOAR for every player
>   488-499 create_object GOLD for every player
>   501-512 create_object GOLD for every player
>   ... more ...
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 281 to 286:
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

**Vitruvius:** `number_of_objects` was 5 and is now 3.

Instead of lines 281 to 286:
```rms
create_object RELIC
{
   number_of_objects            3
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

---

### 586

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 39 percent of the map, not 30.
>
> The script has 17,582 characters in 864 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-74 <LAND_GENERATION>: 5 blocks, 0 `if`
>   8 base_terrain GRASS
>   10-21 create_player_lands
>   23-34 create_land
>   36-47 create_land
>   49-60 create_land
>   62-73 create_land
> 75-87 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 88-864 <OBJECTS_GENERATION>: 27 blocks, 28 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 10 to 21:
> ```rms
> create_player_lands
> {
>   terrain_type GRASS
>   left_border 4
>   right_border 4
>   top_border 4
>   bottom_border 4
>   land_percent 30
>   base_size 15
>   border_fuzziness 15
>   clumping_factor 15
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 30 and is now 39. That is for all players together: with eight, each has an eighth of it.

Instead of lines 10 to 21:
```rms
create_player_lands
{
  terrain_type GRASS
  left_border 4
  right_border 4
  top_border 4
  bottom_border 4
  land_percent 39
  base_size 15
  border_fuzziness 15
  clumping_factor 15
}
```

---

### 587

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little wood. Look at `SNOW_FOREST`.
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

**Vitruvius:** `land_percent` was 18 and is now 20. It is a share of the whole map, divided among the clumps, and only ground of `SNOW` can become wood. The number is my choice; change it as you like.

Instead of lines 63 to 71:
```rms
  create_terrain SNOW_FOREST
  {
    base_terrain              SNOW
    land_percent              20
    number_of_clumps            21
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types      6
  }
```

---

### 588

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 32 percent of the map, not 25.
>
> The script has 14,728 characters in 778 lines. What stands where:
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-310 <LAND_GENERATION>: 24 blocks, 0 `if`
>   11 base_terrain GRASS
>   13-22 create_player_lands
>   23-33 create_land
>   34-44 create_land
>   45-55 create_land
>   56-66 create_land
>   67-79 create_land
>   80-92 create_land
>   93-105 create_land
>   106-118 create_land
>   119-131 create_land
>   132-144 create_land
>   145-157 create_land
>   158-170 create_land
>   171-183 create_land
>   184-194 create_land
>   195-205 create_land
>   206-218 create_land
>   219-231 create_land
>   232-244 create_land
>   245-257 create_land
>   258-270 create_land
>   271-283 create_land
>   284-296 create_land
>   297-309 create_land
> 311-340 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 341-778 <OBJECTS_GENERATION>: 21 blocks, 5 `if`
>
> Names that exist: AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, SEAHAVEN.
>
> Lines 13 to 22:
> ```rms
> create_player_lands
> {
>      terrain_type GRASS
>      land_percent 25
>      base_size 15
>      border_fuzziness 20
>      clumping_factor 20
>      set_zone_by_team
>      other_zone_avoidance_distance 0
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 25 and is now 32. That is for all players together: with eight, each has an eighth of it.

Instead of lines 13 to 22:
```rms
create_player_lands
{
     terrain_type GRASS
     land_percent 32
     base_size 15
     border_fuzziness 20
     clumping_factor 20
     set_zone_by_team
     other_zone_avoidance_distance 0
}
```

---

### 589

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Sometimes `UNDERBRUSH_DLC_RAINFOREST` grows right beside my Town Center. Stop that.
>
> The script has 22,632 characters in 712 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-18 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 19-30 <LAND_GENERATION>: 1 blocks, 0 `if`
> 31-45 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 46-195 <TERRAIN_GENERATION>: 73 blocks, 0 `if`
>   ... more ...
>   105 create_terrain PLACEHOLDER_2
>   108 create_terrain PLACEHOLDER_1
>   109 create_terrain DLC_RAINFOREST
>   110 create_terrain PLACEHOLDER_2
>   111 create_terrain PLACEHOLDER_2
>   114 create_terrain PLACEHOLDER_1
>   115 create_terrain DLC_RAINFOREST
>   116 create_terrain PLACEHOLDER_2
>   117 create_terrain PLACEHOLDER_2
>   120 create_terrain PLACEHOLDER_1
>   121 create_terrain DLC_RAINFOREST
>   122 create_terrain PLACEHOLDER_2
>   123 create_terrain PLACEHOLDER_2
>   126 create_terrain PLACEHOLDER_1
>   127 create_terrain DLC_RAINFOREST
>   128 create_terrain PLACEHOLDER_2
>   129 create_terrain PLACEHOLDER_2
>   132 create_terrain PLACEHOLDER_1
>   133 create_terrain DLC_RAINFOREST
>   134 create_terrain PLACEHOLDER_2
>   135 create_terrain PLACEHOLDER_2
>   138 create_terrain PLACEHOLDER_1
>   139 create_terrain DLC_RAINFOREST
>   140 create_terrain PLACEHOLDER_2
>   141 create_terrain PLACEHOLDER_2
>   144 create_terrain PLACEHOLDER_1
>   145 create_terrain DLC_RAINFOREST
>   146 create_terrain PLACEHOLDER_2
>   147 create_terrain PLACEHOLDER_2
>   150 create_terrain GRASS2
>   151 create_terrain GRASS2
>   152 create_terrain GRASS2
>   153 create_terrain GRASS2
>   154 create_terrain GRASS2
>   155 create_terrain GRASS2
>   157-162 create_terrain DLC_MANGROVEFOREST
>   164 create_terrain RICE_FARM_66%
>   165 create_terrain RICE_FARM_66%
>   166 create_terrain RICE_FARM_66%
>   167 create_terrain RICE_FARM_66%
>   168 create_terrain RICE_FARM_66%
>   170 create_terrain DLC_MANGROVESHALLOW
>   173-179 create_terrain UNDERBRUSH_DLC_RAINFOREST
>   180-186 create_terrain UNDERBRUSH_LEAVES
>   187-193 create_terrain LEAVES
> 196-211 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 212-712 <OBJECTS_GENERATION>: 31 blocks, 1 `if`
>
> Names that exist: GRASS_GREEN = 1358, BLANKOBJECT = 647, ONGRID_PLACEHOLDER = 278, UNDERBRUSH_DLC_RAINFOREST = 77, UNDERBRUSH_LEAVES = 71, PLACEHOLDER_1 = 69, PLACEHOLDER_2 = 68, RICE_FARM_66% = 67.
>
> Actor areas that are taken: 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Lines 173 to 179:
> ```rms
> create_terrain UNDERBRUSH_DLC_RAINFOREST {
>   base_terrain GRASS2
>   land_percent 3
>   number_of_clumps 4
>   set_scale_by_groups
>   terrain_mask 1
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition. The number is my choice; change it as you like.

Instead of lines 173 to 179:
```rms
create_terrain UNDERBRUSH_DLC_RAINFOREST {
  base_terrain GRASS2
  land_percent 3
  number_of_clumps 4
  set_scale_by_groups
  terrain_mask 1
  set_avoid_player_start_areas 12
}
```

---

### 590

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 20 to 36 tiles from the town.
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
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 14 to 30 tiles and is now 20 to 36. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 302 to 312:
```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 36
}
```

---

### 591

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `WATER_FOREST` 15 tiles away from the middle of the towns.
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

**Vitruvius:** `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 2637 to 2645:
```rms
  create_terrain WATER_FOREST
  {
    base_terrain WATER_A
    land_percent 1
    number_of_clumps 16
    set_scale_by_groups
    spacing_to_other_terrain_types 2
    terrain_mask 2
    set_avoid_player_start_areas 15
  }
```

---

### 592

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: More cliffs, please.
>
> The script has 22,803 characters in 1,130 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-69 <LAND_GENERATION>: 1 blocks, 0 `if`
> 70-179 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
> 180-1111 <OBJECTS_GENERATION>: 41 blocks, 24 `if`
> 1112-1122 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1123-1130 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>   1125 min_number_of_cliffs 5
>   1126 max_number_of_cliffs 8
>   1127 min_length_of_cliff 4
>   1128 max_length_of_cliff 10
>   1129 cliff_curliness 10
>   1130 min_distance_cliffs 3
>
> Names that exist: LOW_FOOD, MED_FOOD, MED_STONE, MED_GOLD, LOW_STONE, LOW_GOLD, HIGH_STONE, HIGH_GOLD, HIGH_FOOD.
>
> Lines 1125 to 1126:
> ```rms
> min_number_of_cliffs 5
> max_number_of_cliffs 8
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Now there are 8 to 10. The second number is 11 on purpose: **the greatest number is never reached**, so one writes one more than one wants. Cliffs do not grow with the map. The number is my choice; change it as you like.

Instead of lines 1125 to 1126:
```rms
min_number_of_cliffs 8
max_number_of_cliffs 11
```

---

### 593

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There are too many wolves.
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
> Lines 457 to 466:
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
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_groups` was 2 and is now 1. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

Instead of lines 457 to 466:
```rms
create_object WOLF
{
number_of_groups 1
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 20
min_distance_to_players 40
}
```

---

### 594

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The gold should lie 14 to 20 tiles from the town.
>
> The script has 27,993 characters in 557 lines. What stands where:
> 1-97 before the first section: 0 blocks, 3 `if`
> 98-128 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 129-185 <LAND_GENERATION>: 1 blocks, 0 `if`
> 186-196 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 197-206 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 207-300 <TERRAIN_GENERATION>: 7 blocks, 1 `if`
> 301-324 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 325-557 <OBJECTS_GENERATION>: 23 blocks, 1 `if`
>   327-331 create_object TOWN_CENTER for every player
>   333-338 create_object VILLAGER for every player
>   340-345 create_object SCOUT for every player
>   347-358 create_object STONE for every player
>   360-372 create_object GOLD for every player
>   374-382 create_object ROCK_1
>   384-394 create_object GOLD
>   396-406 create_object STONE
>   408-418 create_object RELIC for every player
>   420-430 create_object STRAGGLER for every player
>   432-436 create_object_group HERDABLES
>   437-447 create_object HERDABLES for every player
>   449-460 create_object KERICEK for every player
>   462-467 create_object MELKARYBA
>   468-473 create_object FISH_A
>   474-479 create_object FISH_B
>   481-491 create_object HUNTABLE
>   493-502 create_object LURABLE_A for every player
>   503-512 create_object LURABLE_B for every player
>   514-521 create_object PREDATOR_A
>   522-529 create_object PREDATOR_B
>   531-535 create_object BIRDS_A
>   536-540 create_object BIRDS_B
>   543-557 if REGICIDE: KING, CASTLE
>
> Names that exist: HERDABLES, ROCK_1 = 623, LENGTH = 80, PH_EXTENDEDSEASONS, PH_ASIAN_B, PH_ASIAN, PH_AFRICAN_E, PH_AFRICAN_B, PH_TROPHICALEAST, PH_TROPHICALSOUTH, PH_FROZEN, PH_AUTUMN_B, PH_AUTUMN, PH_AFRICAN, PH_DESERT, PH_MEDISOUTH.
>
> Actor areas that are taken: 69 (ROCK_1).
>
> Lines 360 to 372:
> ```rms
> create_object GOLD
> {
>   number_of_objects           4    /* How many GOLD tiles per group */
>   number_of_groups           2    /* How many groups of GOLD per player */
>   set_tight_grouping              /* Grouping type set to tight for this GOLD */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   set_place_for_every_player          /* Places GOLD for each player land */
>   min_distance_to_players       10    /* Minimum distance of GOLD generation from player origin */
>   max_distance_to_players       16    /* Maximum distance of GOLD generation from player origin */
>   min_distance_group_placement     4    /* Minimum distance between group members */
>   avoid_forest_zone 2              /* Avoid FOREST tile to prevent trapped Resource */
>   enable_tile_shuffling            /* Increases randomness of object positions */
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 10 to 16 tiles and is now 14 to 20. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 360 to 372:
```rms
create_object GOLD
{
  number_of_objects           4    /* How many GOLD tiles per group */
  number_of_groups           2    /* How many groups of GOLD per player */
  set_tight_grouping              /* Grouping type set to tight for this GOLD */
  set_gaia_object_only            /* Required for gaia objects placed per-player */
  set_place_for_every_player          /* Places GOLD for each player land */
  min_distance_to_players       14    /* Minimum distance of GOLD generation from player origin */
  max_distance_to_players       20    /* Maximum distance of GOLD generation from player origin */
  min_distance_group_placement     4    /* Minimum distance between group members */
  avoid_forest_zone 2              /* Avoid FOREST tile to prevent trapped Resource */
  enable_tile_shuffling            /* Increases randomness of object positions */
}
```

---

### 595

> **They ask:** Bring the stone farther from the towns.
>
> > *[Map of 7,168 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 9 to 18 tiles and is now 15 to 24. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

This goes out:

```rms
create_object STONE {
  number_of_objects 5
  number_of_groups 1
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  terrain_to_place_on GRASS2
  min_distance_to_players 9
  max_distance_to_players 18
  max_distance_to_other_zones 6
  min_distance_group_placement 7
}
```

and this comes in:

```rms
create_object STONE {
  number_of_objects 5
  number_of_groups 1
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  terrain_to_place_on GRASS2
  min_distance_to_players 15
  max_distance_to_players 24
  max_distance_to_other_zones 6
  min_distance_group_placement 7
}
```

All else stays as it was. I have read it, not played it.

---

### 596

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills are too high.
>
> The script has 14,463 characters in 775 lines. What stands where:
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-78 <LAND_GENERATION>: 2 blocks, 0 `if`
> 79-168 <TERRAIN_GENERATION>: 6 blocks, 1 `if`
> 169-765 <OBJECTS_GENERATION>: 23 blocks, 16 `if`
> 766-775 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   768-775 create_elevation 7
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, SY_MFOPLATEAU.
>
> Lines 768 to 775:
> ```rms
> create_elevation 7
> {
>   base_terrain DIRT3
>   number_of_clumps 80
>   number_of_tiles 64000
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 7 and is now 5. The number is my choice; change it as you like.

Instead of lines 768 to 775:
```rms
create_elevation 5
{
  base_terrain DIRT3
  number_of_clumps 80
  number_of_tiles 64000
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 597

> **They ask:** Each pile of this gold should hold 100 more.
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** `resource_delta 100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

This goes out:

```rms
create_object GOLD
{
number_of_objects 4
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

and this comes in:

```rms
create_object GOLD
{
number_of_objects 4
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 12
max_distance_to_players 16
min_distance_group_placement 4
resource_delta 100
}
```

All else stays as it was. I have read it, not played it.

---

[Next page](tune_v1_28.md)
