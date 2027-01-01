# For the next class: small wishes about a real map, number by number, page 20 of 30

### 419

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 18 percent of the map, not 25.
>
> The script has 15,792 characters in 773 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-83 <LAND_GENERATION>: 2 blocks, 0 `if`
>   8 base_terrain GRASS
>   10-21 create_player_lands
>   22-67 dice: 2 chances
>   70-81 create_land
> 84-125 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 126-745 <OBJECTS_GENERATION>: 24 blocks, 17 `if`
> 746-773 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 10 to 21:
> ```rms
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 25
>   right_border 0
>   left_border 0
>   top_border 0
>   bottom_border 0
>   base_size 12
>   border_fuzziness 15
>   clumping_factor 15
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 25 and is now 18. That is for all players together: with eight, each has an eighth of it.

Instead of lines 10 to 21:
```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 18
  right_border 0
  left_border 0
  top_border 0
  bottom_border 0
  base_size 12
  border_fuzziness 15
  clumping_factor 15
}
```

---

### 420

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `FOREST` from 7 to 4 percent. Change the snappers from 190 to 285.
>
> The script has 17,628 characters in 951 lines. What stands where:
> 38-42 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 43-240 <LAND_GENERATION>: 13 blocks, 0 `if`
> 241-296 <TERRAIN_GENERATION>: 6 blocks, 0 `if`
>   242-250 create_terrain FOREST
>   252-260 create_terrain PINE_FOREST
>   263-270 create_terrain DIRT3
>   272-279 create_terrain GRASS3
>   281-287 create_terrain MED_WATER
>   289-295 create_terrain DEEP_WATER
> 297-951 <OBJECTS_GENERATION>: 32 blocks, 8 `if`
>   298-304 create_object TOWN_CENTER for every player
>   306-311 create_object VILLAGER for every player
>   313-319 create_object SCOUT for every player
>   320-342 if REGICIDE: VILLAGER, KING, CASTLE
>   344-348 dice: RELICCOOL, RELICFEW, RELICBAD
>   350-380 create_object RELIC
>   381-386 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, WHAT_IS_THAT
>   388-437 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   439-446 create_object BOAR for every player
>   447-459 if DEATH_MATCH / else
>   463-496 create_object FORAGE for every player
>   497-508 if DEATH_MATCH / else
>   512-536 create_object GOLD for every player
>   540-564 create_object GOLD for every player
>   566-590 create_object GOLD for every player
>   591-602 if DEATH_MATCH / else
>   606-630 create_object STONE for every player
>   634-657 create_object STONE for every player
>   663-674 create_object GOLD for every player
>   678-689 create_object GOLD for every player
>   693-704 create_object GOLD for every player
>   708-719 create_object STONE for every player
>   723-734 create_object STONE for every player
>   736-746 create_object GOLD
>   748-758 create_object GOLD
>   760-770 create_object GOLD
>   774-781 create_object SNAPPER
>   783-789 create_object SHORE_FISH
>   791-800 create_object SHEEP for every player
>   802-811 create_object SHEEP for every player
>   813-822 create_object SHEEP for every player
>   824-833 create_object DEER for every player
>   835-844 create_object BOAR for every player
>   846-855 create_object BOAR for every player
>   858-868 create_object FORAGE for every player
>   870-878 create_object WOLF for every player
>   880-890 create_object WOLF
>   892-900 create_object OAKTREE for every player
>   902-910 create_object OAKTREE for every player
>   911-923 if LARGE_MAP: FORAGE
>   925-937 if HUGE_MAP: FORAGE
>   939-951 if GIGANTIC_MAP: FORAGE
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD.
>
> Lines 242 to 250:
> ```rms
> create_terrain FOREST
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 7
>   number_of_clumps 9
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Lines 774 to 781:
> ```rms
> create_object SNAPPER
> {
>   number_of_objects 190
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      temp_min_distance_group_placement 9
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_terrain FOREST`:** `land_percent` was 7 and is now 4. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.
- **`create_object SNAPPER`:** `number_of_objects` was 190 and is now 285. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 242 to 250:
```rms
create_terrain FOREST
{
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 4
  number_of_clumps 9
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

Instead of lines 774 to 781:
```rms
create_object SNAPPER
{
  number_of_objects 285
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     temp_min_distance_group_placement 9
}
```

---

### 421

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The water has too few shore fishs.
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
> Lines 622 to 627:
> ```rms
> create_object SHORE_FISH
> {
>   number_of_objects          12
>   set_gaia_object_only
>   set_scaling_to_map_size
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 12 and is now 18. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

Instead of lines 622 to 627:
```rms
create_object SHORE_FISH
{
  number_of_objects          18
  set_gaia_object_only
  set_scaling_to_map_size
}
```

---

### 422

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A few more berry bushes for every player.
>
> The script has 14,716 characters in 619 lines. What stands where:
> 1-38 before the first section: 0 blocks, 1 `if`
> 39-45 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 46-82 <LAND_GENERATION>: 2 blocks, 0 `if`
> 83-174 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
> 175-619 <OBJECTS_GENERATION>: 28 blocks, 3 `if`
>   177-180 create_object TOWN_CENTER for every player
>   182-191 dice: 8 chances
>   193-202 create_object WALL_TYPE for every player
>   204-210 create_object VILLAGER for every player
>   212-218 create_object SCOUT for every player
>   220-243 if REGICIDE: KING, VILLAGER, CASTLE
>   245-268 if LUDIKRIS_MAP / else: RELIC
>   271-284 create_object FORAGE for every player
>   287-301 create_object GOLD for every player
>   304-318 create_object GOLD for every player
>   321-336 create_object GOLD for every player
>   339-355 create_object STONE for every player
>   358-375 create_object STONE for every player
>   378-386 create_object SHEEP for every player
>   389-399 create_object SHEEP for every player
>   401-410 create_object BOAR for every player
>   412-427 create_object DEER for every player
>   430-438 create_object STRAGGLER_A for every player
>   439-447 create_object STRAGGLER_B for every player
>   449-456 create_object STRAGGLER_A for every player
>   458-465 create_object STRAGGLER_B for every player
>   470-483 if 2_PLAYER_GAME / else: FORAGE
>   486-523 create_object GOLD
>   526-563 create_object STONE
>   565-573 create_object WOLF
>   575-588 create_object WOLF
>   590-595 create_object STRAGGLER_A
>   597-602 create_object STRAGGLER_B
>   604-607 create_object HAWK
>   608-611 create_object DLC_STORK
>   612-615 create_object DLC_VULTURE
>   616-619 create_object FALCON
>
> Names that exist: WALL_TYPE = 231, TERTIARY_LAND_PATCH = 3, SECONDARY_LAND_PATCH = 9, PRIMARY_LAND_PATCH = 6, CENTER_TERRAIN_TYPE = 0, LAND_BASE_TILE = 9, STRAGGLER_B = 349, FOREST_PATCH = 10, STRAGGLER_A = 349, BASE_FOREST = 10, FALCON = 1056, UNDERBRUSH = 71, GRASS_OTHER = 16, ALPINE_MAP, ASIAN_MAP.
>
> Actor areas that are taken: 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Lines 271 to 284:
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

**Vitruvius:** `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 271 to 284:
```rms
create_object FORAGE {
  number_of_objects 9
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

### 423

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 32 percent of the map, not 25.
>
> The script has 14,975 characters in 738 lines. What stands where:
> 2-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-34 <LAND_GENERATION>: 2 blocks, 0 `if`
>   13 base_terrain GROUND
>   14-24 create_player_lands
>   25-34 create_land
> 35-57 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 58-95 <TERRAIN_GENERATION>: 4 blocks, 1 `if`
> 96-738 <OBJECTS_GENERATION>: 22 blocks, 28 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 14 to 24:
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

**Vitruvius:** `land_percent` was 25 and is now 32. That is for all players together: with eight, each has an eighth of it.

Instead of lines 14 to 24:
```rms
create_player_lands
{
  terrain_type GROUND
  left_border 1
  right_border 1
  top_border 1
  bottom_border 1
  land_percent 32
  base_size 9
  other_zone_avoidance_distance 35
}
```

---

### 424

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Sometimes `DLC_REEDSFOREST` grows right beside my Town Center. Stop that.
>
> The script has 13,724 characters in 616 lines. What stands where:
> 1-13 before the first section: 0 blocks, 0 `if`
> 14-20 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 21-48 <LAND_GENERATION>: 2 blocks, 0 `if`
> 49-187 <TERRAIN_GENERATION>: 18 blocks, 0 `if`
>   51-56 create_terrain DLC_MANGROVESHALLOW
>   58-63 create_terrain DLC_WATER5
>   65-71 create_terrain DLC_WATER4
>   72-78 create_terrain MED_WATER
>   80-85 create_terrain DLC_MANGROVESHALLOW
>   87-92 create_terrain DLC_WETROCKBEACH
>   95-102 create_terrain DLC_REEDSBEACH
>   103-109 create_terrain DLC_REEDSFOREST
>   112-118 create_terrain DLC_WATER5
>   119-125 create_terrain WATER
>   126-132 create_terrain MED_WATER
>   134-140 create_terrain DLC_WATER5
>   141-147 create_terrain WATER
>   148-154 create_terrain MED_WATER
>   156-163 create_terrain DLC_WATER5
>   164-170 create_terrain WATER
>   171-177 create_terrain MED_WATER
>   178-185 create_terrain DLC_WATER5
> 188-205 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 206-616 <OBJECTS_GENERATION>: 30 blocks, 2 `if`
>
> Names that exist: ONGRID_PLACEHOLDER = 278, REED_TREE = 1350, DOLPHIN = 61, DLC_REEDSFOREST = 92, WET_SAND = 80.
>
> Actor areas that are taken: 1028 (TOWN_CENTER), 23 (GOLD), 10 (ONGRID_PLACEHOLDER), 6 (DLC_GOOSE), 11 (ONGRID_PLACEHOLDER).
>
> Lines 103 to 109:
> ```rms
> create_terrain DLC_REEDSFOREST {
>   base_terrain DLC_REEDSBEACH
>   land_percent 100
>   number_of_clumps 9320
>   spacing_to_other_terrain_types 1
>   terrain_mask 2
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition. The number is my choice; change it as you like.

Instead of lines 103 to 109:
```rms
create_terrain DLC_REEDSFOREST {
  base_terrain DLC_REEDSBEACH
  land_percent 100
  number_of_clumps 9320
  spacing_to_other_terrain_types 1
  terrain_mask 2
  set_avoid_player_start_areas 12
}
```

---

### 425

> **They ask:** A few more berry bushes for every player. A few more deer for every player.
>
> > *[Map of 12,676 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object FORAGE`:** `number_of_objects` was 6 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.
- **`create_object DEER`:** `number_of_objects` was 4 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

**1.** This goes out:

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
  number_of_objects 8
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

**2.** This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 24
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 5
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 24
}
```

All else stays as it was. I have read it, not played it.

---

### 426

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `SPAWN_FOREST` from 3 to 5 percent.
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

**Vitruvius:** `land_percent` was 3 and is now 5. It is a share of the whole map, divided among the clumps, and only ground of `SPAWN_TERRAIN` can become wood.

Instead of lines 2725 to 2733:
```rms
  create_terrain SPAWN_FOREST
  {
    base_terrain SPAWN_TERRAIN
    land_percent 5
    number_of_clumps 32
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 4
  }
```

---

### 427

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 20 to 36 tiles from the town.
>
> The script has 15,906 characters in 769 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-49 <LAND_GENERATION>: 1 blocks, 1 `if`
> 50-73 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
> 74-81 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 82-748 <OBJECTS_GENERATION>: 25 blocks, 28 `if`
>   ... more ...
>   164-170 create_object TUNA
>   171-177 create_object SNAPPER
>   178-195 dice: 2 chances
>   197-203 create_object SHORE_FISH
>   204-209 create_object RELIC
>   210-213 dice: AMERICANSTYLE, EUROPEANSTYLE
>   215-223 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   225-227 if SPLITNOMAD / STANDARD_RESOURCES
>   229-244 if DEATH_MATCH / else
>   246-248 if SPLITNOMAD / STANDARD_RESOURCES
>   250-273 if DEATH_MATCH / else
>   275-277 if SPLITNOMAD / STANDARD_RESOURCES
>   279-293 if DEATH_MATCH / else
>   295-297 if SPLITNOMAD / STANDARD_RESOURCES
>   299-313 if DEATH_MATCH / else
>   315-317 if SPLITNOMAD / STANDARD_RESOURCES
>   319-331 if DEATH_MATCH / else
>   333-335 if SPLITNOMAD / STANDARD_RESOURCES
>   337-342 create_object SCOUT for every player
>   344-353 create_object SHEEP for every player
>   355-364 create_object SHEEP for every player
>   366-375 create_object SHEEP for every player
>   376-385 create_object DEER for every player
>   387-396 create_object BOAR for every player
>   398-407 create_object BOAR for every player
>   409-420 create_object GOLD for every player
>   423-434 create_object GOLD for every player
>   436-448 create_object GOLD for every player
>   450-461 create_object STONE for every player
>   464-476 create_object STONE for every player
>   478-488 create_object FORAGE for every player
>   489-500 if TINY_MAP: GOLD
>   502-513 if SMALL_MAP: GOLD
>   515-527 if MEDIUM_MAP: GOLD
>   529-541 if LARGE_MAP: GOLD
>   543-555 if HUGE_MAP: GOLD
>   557-569 if GIGANTIC_MAP: GOLD
>   571-583 if TINY_MAP: STONE
>   585-597 if SMALL_MAP: STONE
>   599-611 if MEDIUM_MAP: STONE
>   613-625 if LARGE_MAP: STONE
>   627-639 if HUGE_MAP: STONE
>   641-653 if GIGANTIC_MAP: STONE
>   655-667 if LARGE_MAP: FORAGE
>   669-681 if HUGE_MAP: FORAGE
>   ... more ...
> 749-769 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 376 to 385:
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

**Vitruvius:** The ring was 14 to 30 tiles and is now 20 to 36. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 376 to 385:
```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 20
  max_distance_to_players 36
}
```

---

### 428

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players start too near to the middle.
>
> The script has 17,354 characters in 230 lines. What stands where:
> 1-3 before the first section: 0 blocks, 0 `if`
> 4-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-24 <LAND_GENERATION>: 1 blocks, 0 `if`
>   12 base_terrain GRASS
>   13-23 create_player_lands
> 25-183 <TERRAIN_GENERATION>: 130 blocks, 0 `if`
> 184-230 <OBJECTS_GENERATION>: 5 blocks, 1 `if`
>
> Names that exist: REED_TREE = 1350, REED_FOREST = 92.
>
> Lines 13 to 23:
> ```rms
> create_player_lands
> {
>     terrain_type GRASS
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

**Vitruvius:** `circle_radius` was 40 and is now 43: percent of the map's width, from the middle to each player. So they stand nearer to the edge, and the middle grows. The number is my choice; change it as you like.

Instead of lines 13 to 23:
```rms
create_player_lands
{
    terrain_type GRASS
    number_of_tiles 0
    left_border 5
    right_border 5
    top_border 5
    bottom_border 5
  base_size 10
  circle_radius 43 0
}
```

---

### 429

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 10 to 26 tiles from the town.
>
> The script has 19,429 characters in 927 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-68 <LAND_GENERATION>: 2 blocks, 1 `if`
> 69-198 <TERRAIN_GENERATION>: 0 blocks, 4 `if`
> 199-889 <OBJECTS_GENERATION>: 25 blocks, 23 `if`
>   205-211 create_object TOWN_CENTER for every player
>   213-218 create_object VILLAGER for every player
>   220-226 create_object SCOUT for every player
>   228-238 create_object RELIC
>   240-246 create_object WALL for every player
>   250-273 if REGICIDE: VILLAGER, KING, CASTLE
>   277-287 create_object FORAGE for every player
>   291-302 create_object GOLD for every player
>   306-317 create_object GOLD for every player
>   321-332 create_object GOLD for every player
>   336-347 create_object STONE for every player
>   351-362 create_object STONE for every player
>   366-406 if TROPICAL_MAP / else: TURKEY, SHEEP
>   408-418 create_object DEER for every player
>   420-424 if TROPICAL_MAP / else: JAVELINA, BOAR
>   425 {
>   426 number_of_objects 1
>   427 set_loose_grouping
>   428 set_gaia_object_only
>   429 set_place_for_every_player
>   430 min_distance_to_players 16
>   431 max_distance_to_players 22
>   432 }
>   434-438 if TROPICAL_MAP / else: JAVELINA, BOAR
>   439 {
>   440 number_of_objects 1
>   441 set_gaia_object_only
>   442 set_place_for_every_player
>   443 min_distance_to_players 16
>   444 max_distance_to_players 22
>   445 }
>   447-467 if TROPICAL_MAP / else: JAGUAR, WOLF
>   471-483 if LARGE_MAP: FORAGE
>   485-497 if HUGE_MAP: FORAGE
>   499-511 if GIGANTIC_MAP: FORAGE
>   515-526 if TINY_MAP: GOLD
>   528-539 if SMALL_MAP: GOLD
>   541-553 if MEDIUM_MAP: GOLD
>   555-567 if LARGE_MAP: GOLD
>   569-581 if HUGE_MAP: GOLD
>   583-595 if GIGANTIC_MAP: GOLD
>   599-611 if TINY_MAP: STONE
>   613-625 if SMALL_MAP: STONE
>   627-639 if MEDIUM_MAP: STONE
>   641-653 if LARGE_MAP: STONE
>   ... more ...
> 890-927 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: ALPINE_MAP, ASIAN_MAP.
>
> Lines 408 to 418:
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

**Vitruvius:** The ring was 14 to 30 tiles and is now 10 to 26. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 408 to 418:
```rms
create_object DEER
{
  number_of_objects          4
  group_variance             1
  group_placement_radius     3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    26
}
```

---

### 430

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: More hills, but the same ground for all of them together. `JUNGLE` should stand in 8 pieces, not 24.
>
> The script has 12,565 characters in 611 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-32 <LAND_GENERATION>: 2 blocks, 0 `if`
> 33-41 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   34-40 create_elevation 4
> 42-82 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
>   43-51 create_terrain JUNGLE
>   52-58 create_terrain GRASS2
>   59-65 create_terrain WATER
>   66-72 create_terrain MED_WATER
>   73-79 create_terrain DEEP_WATER
>   79 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 83-604 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
> 605-611 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 34 to 40:
> ```rms
> create_elevation 4
> {
>   base_terrain GRASS
>   number_of_tiles 2500
>   number_of_clumps 32
>   set_scale_by_groups
> }
> ```
>
> Lines 43 to 51:
> ```rms
> create_terrain JUNGLE
> {
>   base_terrain GRASS
>   land_percent 15
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_elevation 4`:** `number_of_clumps` was 32 and is now 64. `number_of_tiles` stays and is divided among them, so each hill is smaller now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share. The number is my choice; change it as you like.
- **`create_terrain JUNGLE`:** `number_of_clumps` was 24 and is now 8. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 34 to 40:
```rms
create_elevation 4
{
  base_terrain GRASS
  number_of_tiles 2500
  number_of_clumps 64
  set_scale_by_groups
}
```

Instead of lines 43 to 51:
```rms
create_terrain JUNGLE
{
  base_terrain GRASS
  land_percent 15
  number_of_clumps 8
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

---

### 431

> **They ask:** The stone should lie 16 to 21 tiles from the town.
>
> > *[Map of 11,611 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 10 to 15 tiles and is now 16 to 21. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object STONE {
  number_of_objects 3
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
create_object STONE {
  number_of_objects 3
  number_of_groups 2
  group_placement_radius 1
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 21
  set_circular_placement
  min_distance_group_placement 3
  max_distance_to_other_zones 4
  temp_min_distance_group_placement 8
  avoid_forest_zone 3
  avoid_actor_area 6730
}
```

All else stays as it was. I have read it, not played it.

---

### 432

> **They ask:** Give the lands of the players 39 percent of the map, not 30. I want fewer but larger woods. Look at `SNOW_FOREST`.
>
> > *[Map of 12,376 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_player_lands`:** `land_percent` was 30 and is now 39. That is for all players together: with eight, each has an eighth of it.
- **`create_terrain SNOW_FOREST`:** `number_of_clumps` was 24 and is now 8. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

**1.** This goes out:

```rms
create_player_lands
{
  terrain_type GRASS_SNOW
  land_percent 30
  top_border 8
  bottom_border 8
  right_border 8
  left_border 8
  base_size 9
  other_zone_avoidance_distance 17
  base_elevation 7
}
```

and this comes in:

```rms
create_player_lands
{
  terrain_type GRASS_SNOW
  land_percent 39
  top_border 8
  bottom_border 8
  right_border 8
  left_border 8
  base_size 9
  other_zone_avoidance_distance 17
  base_elevation 7
}
```

**2.** This goes out:

```rms
create_terrain SNOW_FOREST
{
  base_terrain GRASS_SNOW
  land_percent 10
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

and this comes in:

```rms
create_terrain SNOW_FOREST
{
  base_terrain GRASS_SNOW
  land_percent 10
  number_of_clumps 8
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

All else stays as it was. I have read it, not played it.

---

### 433

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 29 percent of the map, not 22. The water has too few shore fishs.
>
> The script has 18,386 characters in 817 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-115 <LAND_GENERATION>: 2 blocks, 7 `if`
>   9 base_terrain DESERT
>   11-22 create_player_lands
>   25-33 create_land
>   35-41 if SMALL_MAP / MEDIUM_MAP / LARGE_MAP / HUGE_MAP / GIGANTIC_MAP / ...
>   43-53 if OASIS_3
>   55-65 if OASIS_4
>   67-77 if OASIS_5
>   79-89 if OASIS_6
>   91-101 if OASIS_7
>   103-113 if OASIS_8
> 116-134 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 135-246 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 247-258 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 259-817 <OBJECTS_GENERATION>: 38 blocks, 2 `if`
>   261 #const REED_TREE 1350
>   262-268 create_object REED_TREE
>   271-275 create_object TOWN_CENTER for every player
>   277-283 create_object VILLAGER for every player
>   285-292 create_object SCOUT for every player
>   294-302 if REGICIDE: KING
>   304-306 if EMPIRE_WARS
>   309-323 create_object DLC_ORANGEBUSH for every player
>   326-338 create_object GOLD for every player
>   341-353 create_object GOLD for every player
>   356-368 create_object GOLD for every player
>   371-383 create_object STONE for every player
>   386-398 create_object STONE for every player
>   402-411 create_object SHEEP for every player
>   412-424 create_object DLC_GOAT for every player
>   426-437 create_object GAZELLE for every player
>   439-451 create_object BOAR for every player
>   453-461 create_object WOLF for every player
>   463-471 create_object PALMTREE for every player
>   473-498 create_object RELIC
>   500-503 create_object DLC_VULTURE
>   505-519 create_object WOLF
>   521-525 create_object FISH
>   526-531 create_object SHORE_FISH
>   534-566 create_object GOLD
>   569-605 create_object STONE
>   607-619 create_object GOLD
>   621-633 create_object STONE
>   636-645 create_object DLC_ACACIATREE
>   646-655 create_object DLC_DEADTREE
>   659-676 create_object DLC_ORANGEBUSH
>   678-693 create_object DLC_GOAT
>   695-712 create_object GAZELLE
>   714-729 create_object BOAR
>   731-746 create_object WOLF
>   750-761 create_object PYRAMID
>   763-772 create_object MOUNTAIN_3
>   774-783 create_object MOUNTAIN_4
>   785-797 create_object DLC_BOULDER_A
>   799-807 create_object SKELETON
>   809-817 create_object CACTUS
>
> Names that exist: REED_TREE = 1350, OASIS_8, OASIS_7, OASIS_6, OASIS_5, OASIS_4, OASIS_3.
>
> Lines 11 to 22:
> ```rms
> create_player_lands {
>   terrain_type DIRT2
>   land_percent 22
>   base_size 9
>   border_fuzziness 75
>   other_zone_avoidance_distance 14
>   clumping_factor 15
>   left_border 2
>   right_border 2
>   top_border 2
>   bottom_border 2
>  }
> ```
>
> Lines 526 to 531:
> ```rms
> create_object SHORE_FISH {
>   number_of_objects 19
>   temp_min_distance_group_placement 3
>   set_gaia_object_only
>   set_scaling_to_map_size
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_player_lands`:** `land_percent` was 22 and is now 29. That is for all players together: with eight, each has an eighth of it.
- **`create_object SHORE_FISH`:** `number_of_objects` was 19 and is now 28. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

Instead of lines 11 to 22:
```rms
create_player_lands {
  terrain_type DIRT2
  land_percent 29
  base_size 9
  border_fuzziness 75
  other_zone_avoidance_distance 14
  clumping_factor 15
  left_border 2
  right_border 2
  top_border 2
  bottom_border 2
 }
```

Instead of lines 526 to 531:
```rms
create_object SHORE_FISH {
  number_of_objects 28
  temp_min_distance_group_placement 3
  set_gaia_object_only
  set_scaling_to_map_size
}
```

---

### 434

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: 12 hills instead of 24. `WOODS` should stand in 125 pieces, not 250.
>
> The script has 15,947 characters in 793 lines. What stands where:
> 2-48 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 49-59 <LAND_GENERATION>: 1 blocks, 0 `if`
> 60-68 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   61-67 create_elevation 2
> 69-127 <TERRAIN_GENERATION>: 4 blocks, 2 `if`
>   70-76 create_terrain PATCH1
>   77-85 create_terrain WOODS
>   86-92 create_terrain PATCH2
>   93-100 create_terrain PATCH4
>   101-113 if WET: WATER
>   115-123 if FROZEN: PATCH4
>   124 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 128-793 <OBJECTS_GENERATION>: 25 blocks, 28 `if`
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Lines 61 to 67:
> ```rms
> create_elevation 2
> {
>   base_terrain GROUND
>   number_of_tiles 2500
>   number_of_clumps 24
>   set_scale_by_groups
> }
> ```
>
> Lines 77 to 85:
> ```rms
> create_terrain WOODS
> {
>   base_terrain GROUND
>   land_percent 25
>   number_of_clumps 250
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 2
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_elevation 2`:** `number_of_clumps` was 24 and is now 12. `number_of_tiles` stays and is divided among them, so each hill is broader now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.
- **`create_terrain WOODS`:** `number_of_clumps` was 250 and is now 125. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 61 to 67:
```rms
create_elevation 2
{
  base_terrain GROUND
  number_of_tiles 2500
  number_of_clumps 12
  set_scale_by_groups
}
```

Instead of lines 77 to 85:
```rms
create_terrain WOODS
{
  base_terrain GROUND
  land_percent 25
  number_of_clumps 125
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 2
}
```

---

### 435

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `ELEVATION_FOREST` 10 tiles away from the middle of the towns. Keep `BASE_FOREST_VARIATION` 12 tiles away from the middle of the towns. The relics lie in a heap. Scatter them.
>
> The script has 44,258 characters in 1,368 lines. What stands where:
> 1-81 before the first section: 0 blocks, 2 `if`
> 82-101 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 102-211 <LAND_GENERATION>: 4 blocks, 1 `if`
> 212-249 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 250-253 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 254-507 <TERRAIN_GENERATION>: 29 blocks, 0 `if`
>   255 #include_drs includes/colour.inc
>   256 color_correction COLOUR_MOOD
>   258-265 create_terrain DIVIDER_TERRAIN
>   267-274 create_terrain BASE_TERRAIN
>   276-284 create_terrain SPAWN_TERRAIN
>   286-293 create_terrain ELEVATION_FOREST
>   295-302 create_terrain BASE_FOREST
>   304-311 create_terrain ELEVATION_TERRAIN_BLEND_A
>   313-320 create_terrain ELEVATION_TERRAIN_BLEND_B
>   322-330 create_terrain SPAWN_TERRAIN_BLEND_A
>   332-341 create_terrain SPAWN_TERRAIN_BLEND_B
>   343-350 create_terrain BASE_BLEND_A
>   352-359 create_terrain BASE_BLEND_B
>   361-368 create_terrain BASE_BLEND_C
>   370 if COLLAPSE
>     371-377 create_terrain DIVIDER_TERRAIN
>     379-385 create_terrain DIVIDER_TERRAIN
>     387-393 create_terrain DIVIDER_TERRAIN
>     395-401 create_terrain DIVIDER_TERRAIN
>     403-409 create_terrain DIVIDER_TERRAIN
>     411-417 create_terrain DIVIDER_TERRAIN
>     419-425 create_terrain DIVIDER_TERRAIN
>     427-433 create_terrain DIVIDER_TERRAIN
>     435-441 create_terrain DIVIDER_TERRAIN
>     443-449 create_terrain DIVIDER_TERRAIN
>     451-457 create_terrain DIVIDER_TERRAIN
>     459-465 create_terrain DIVIDER_TERRAIN
>     467-473 create_terrain DIVIDER_TERRAIN
>     475-481 create_terrain DIVIDER_TERRAIN
>     483-489 create_terrain DIVIDER_TERRAIN
>     491-497 create_terrain DIVIDER_TERRAIN
>   498 endif of COLLAPSE
>   500-506 create_terrain BASE_FOREST_VARIATION
> 508-1368 <OBJECTS_GENERATION>: 18 blocks, 5 `if`
>   509 if TERRAIN_DEBUGGING
>   510 else
>     511-521 create_object PAGODA_A
>     523 #define PRELIMINARIES
>     524-531 if PRELIMINARIES
>     533 #include_drs includes/town_centres.inc
>     534 #include_drs includes/villagers.inc
>     535 #include_drs includes/scouts.inc
>     536 #include_drs includes/walls.inc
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
>   ... more ...
>
> Names that exist: AESTHETICS, EMPIRE_WARS_STONE_MINERS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_EDGE_DISTANCE = 2, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_DISTANCE = 10, LUREABLE_GROUPS = 1, HUNTABLE_DISTANCE = 10, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 3, HERDABLE_GROUPS = 0, HERDABLE_STARTING_COUNT_SIX, STONE_SECONDARY_CAA_A = 2000.
>
> Actor areas that are taken: 8000 (PAGODA_A), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1060 (FURBEARER_B), 1061 (FURBEARER_B), 8001 (SKELETON), 8002 (GRAVE), 8003 (RUGS), 8004 (PLANT_SHRUB).
>
> Lines 286 to 293:
> ```rms
>   create_terrain ELEVATION_FOREST
>   {
>     base_terrain ELEVATION_TERRAIN
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
>     spacing_to_other_terrain_types 2
>   }
> ```
>
> Lines 500 to 506:
> ```rms
>   create_terrain BASE_FOREST_VARIATION
>   {
>     base_terrain DIVIDER_TERRAIN
>     land_percent 4
>     number_of_clumps 128
>     set_scale_by_groups
>   }
> ```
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

**Vitruvius:** - **`create_terrain ELEVATION_FOREST`:** `set_avoid_player_start_areas 10` keeps this wood about 10 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.
- **`create_terrain BASE_FOREST_VARIATION`:** `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.
- **`create_object RELIC`:** `temp_min_distance_group_placement` was 1 and is now 11. It keeps the relics apart from each other, and troubles nothing that is placed later. The number is my choice; change it as you like.

Instead of lines 286 to 293:
```rms
  create_terrain ELEVATION_FOREST
  {
    base_terrain ELEVATION_TERRAIN
    land_percent 2
    number_of_clumps 16
    set_scale_by_groups
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas 10
  }
```

Instead of lines 500 to 506:
```rms
  create_terrain BASE_FOREST_VARIATION
  {
    base_terrain DIVIDER_TERRAIN
    land_percent 4
    number_of_clumps 128
    set_scale_by_groups
    set_avoid_player_start_areas 12
  }
```

Instead of lines 1263 to 1269:
```rms
    create_object RELIC
    {
      place_on_specific_land_id 420
      number_of_objects 2
      temp_min_distance_group_placement 11
      find_closest
    }
```

---

### 436

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want fewer but larger woods. Look at `BASE_FOREST`.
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

**Vitruvius:** `number_of_clumps` was 16 and is now 5. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 2460 to 2468:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 10
    number_of_clumps 5
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 4
  }
```

---

### 437

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills are too high.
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

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 7 and is now 2. The number is my choice; change it as you like.

Instead of lines 33 to 40:
```rms
create_elevation 2
{
  base_terrain ROCKS
  number_of_tiles 99999
  number_of_clumps 24
  set_scale_by_size
  spacing 2
}
```

---

### 438

> **They ask:** Each pile of this gold should hold 100 less.
>
> > *[Map of 12,047 characters, whole in the lesson itself.]*

**Vitruvius:** `resource_delta -100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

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
  min_distance_to_players    12
  max_distance_to_players    16
  min_distance_group_placement  7
  max_distance_to_other_zones  7
  resource_delta -100
}
```

All else stays as it was. I have read it, not played it.

---

### 439

> **They ask:** The boars should lie 13 to 19 tiles from the town.
>
> > *[Map of 10,131 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 16 to 22 tiles and is now 13 to 19. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object BOAR
{
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 22
}
```

and this comes in:

```rms
create_object BOAR
{
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 13
  max_distance_to_players 19
}
```

All else stays as it was. I have read it, not played it.

---

### 440

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills are too high.
>
> The script has 27,533 characters in 1,144 lines. What stands where:
> 1-247 before the first section: 0 blocks, 3 `if`
> 248-264 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 265-398 <LAND_GENERATION>: 6 blocks, 0 `if`
> 399-408 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   400-407 create_elevation 5
> 409-416 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 417-771 <TERRAIN_GENERATION>: 29 blocks, 2 `if`
> 772-1144 <OBJECTS_GENERATION>: 3 blocks, 8 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, AQUATIC_COUNT_FOUR, AQUATIC_COUNT_THREE, AQUATIC_COUNT_TWO, AQUATIC_COUNT_ONE, LUREABLE_ADDITIONAL_GROUPS = 4, LUREABLE_ADDITIONAL_COUNT = 1, LUREABLE_GROUPS = 4, HUNTABLE_ADDITIONAL_GROUPS = 1, HUNTABLE_ADDITIONAL_COUNT = 8, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 8, HUNTABLE_SMALL_GROUPS = 1.
>
> Actor areas that are taken: 1230 (PLACEHOLDER_WATER_TILE), 8001 (AESTHETIC_A), 8002 (AESTHETIC_B), 8003 (AESTHETIC_B).
>
> Lines 400 to 407:
> ```rms
>     create_elevation 5
>     {
>       enable_balanced_elevation
>       base_terrain BASE_TERRAIN
>
>       number_of_tiles (4608 * MAPSCALE_AREA)
>       number_of_clumps (52 * MAPSCALE_AREA)
>     }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 5 and is now 3. The number is my choice; change it as you like.

Instead of lines 400 to 407:
```rms
    create_elevation 3
    {
      enable_balanced_elevation
      base_terrain BASE_TERRAIN

      number_of_tiles (4608 * MAPSCALE_AREA)
      number_of_clumps (52 * MAPSCALE_AREA)
    }
```

---

[Next page](tune_v1_21.md)
