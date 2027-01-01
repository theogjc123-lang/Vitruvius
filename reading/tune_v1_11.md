# For the next class: small wishes about a real map, number by number, page 11 of 30

### 218

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The stone should lie 12 to 20 tiles from the town. Each pile of this gold should hold 300 more. I want 5 relics instead of 2.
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
> Lines 347 to 358:
> ```rms
> create_object STONE
> {
>   number_of_objects           4    /* How many STONE tiles per group */
>   number_of_groups           2    /* How many groups of STONE per player */
>   set_tight_grouping              /* Grouping type set to tight for this STONE */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   set_place_for_every_player          /* Places STONE for each player land */
>   min_distance_to_players       8    /* Minimum distance of STONE generation from player origin */
>   max_distance_to_players       16    /* Maximum distance of STONE generation from player origin */
>   avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped Resource */
>   enable_tile_shuffling            /* Increases randomness of object positions */
> }
> ```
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
> Lines 408 to 418:
> ```rms
> create_object RELIC
> {
>   number_of_objects           2    /* Number of RELIC per-player */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   set_place_for_every_player          /* Places RELIC for each player land */
>   min_distance_to_players       16    /* Minimum distance of RELIC generation from land origin */
>   max_distance_to_players       32    /* Maximum distance of RELIC generation from land origin */
>   temp_min_distance_group_placement   20    /* Avoid placement of this create_object type within 20 tiles */
>   avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped RELIC */
>   enable_tile_shuffling            /* Increases randomness of object positions */
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object STONE`:** the ring was 8 to 16 tiles and is now 12 to 20. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object GOLD`:** `resource_delta 300` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.
- **`create_object RELIC`:** `number_of_objects` was 2 and is now 5.

Instead of lines 347 to 358:
```rms
create_object STONE
{
  number_of_objects           4    /* How many STONE tiles per group */
  number_of_groups           2    /* How many groups of STONE per player */
  set_tight_grouping              /* Grouping type set to tight for this STONE */
  set_gaia_object_only            /* Required for gaia objects placed per-player */
  set_place_for_every_player          /* Places STONE for each player land */
  min_distance_to_players       12    /* Minimum distance of STONE generation from player origin */
  max_distance_to_players       20    /* Maximum distance of STONE generation from player origin */
  avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped Resource */
  enable_tile_shuffling            /* Increases randomness of object positions */
}
```

Instead of lines 360 to 372:
```rms
create_object GOLD
{
  number_of_objects           4    /* How many GOLD tiles per group */
  number_of_groups           2    /* How many groups of GOLD per player */
  set_tight_grouping              /* Grouping type set to tight for this GOLD */
  set_gaia_object_only            /* Required for gaia objects placed per-player */
  set_place_for_every_player          /* Places GOLD for each player land */
  min_distance_to_players       10    /* Minimum distance of GOLD generation from player origin */
  max_distance_to_players       16    /* Maximum distance of GOLD generation from player origin */
  min_distance_group_placement     4    /* Minimum distance between group members */
  avoid_forest_zone 2              /* Avoid FOREST tile to prevent trapped Resource */
  enable_tile_shuffling            /* Increases randomness of object positions */
  resource_delta 300
}
```

Instead of lines 408 to 418:
```rms
create_object RELIC
{
  number_of_objects           5    /* Number of RELIC per-player */
  set_gaia_object_only            /* Required for gaia objects placed per-player */
  set_place_for_every_player          /* Places RELIC for each player land */
  min_distance_to_players       16    /* Minimum distance of RELIC generation from land origin */
  max_distance_to_players       32    /* Maximum distance of RELIC generation from land origin */
  temp_min_distance_group_placement   20    /* Avoid placement of this create_object type within 20 tiles */
  avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped RELIC */
  enable_tile_shuffling            /* Increases randomness of object positions */
}
```

---

### 219

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The gold should lie 14 to 19 tiles from the town. The boars should lie 16 to 20 tiles from the town.
>
> The script has 11,611 characters in 544 lines. What stands where:
> 1-14 before the first section: 0 blocks, 0 `if`
> 15-23 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 24-53 <LAND_GENERATION>: 2 blocks, 0 `if`
> 54-162 <TERRAIN_GENERATION>: 15 blocks, 0 `if`
> 163-180 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 181-544 <OBJECTS_GENERATION>: 22 blocks, 2 `if`
>   183-187 create_object DLC_BOULDER_A
>   189-194 create_object TOWN_CENTER for every player
>   270-276 create_object PALISADE_WALL for every player
>   278-284 create_object VILLAGER for every player
>   286-292 create_object SCOUT for every player
>   294-317 if REGICIDE: KING, VILLAGER, CASTLE
>   319-321 if EMPIRE_WARS
>   324-329 create_object FISH
>   332-335 create_object FORAGE
>   337-345 create_object SHORE_FISH for every player
>   348-360 create_object DLC_ORANGEBUSH for every player
>   363-378 create_object GOLD for every player
>   381-396 create_object STONE for every player
>   399-421 create_object RELIC
>   423 if DEATH_MATCH
>   424 elseif DEFEND_WONDER
>   425 else
>     428-438 create_object DLC_PIG for every player
>     439-445 create_object DLC_PIG for every player
>     448-460 create_object SHEEP for every player
>     463-471 create_object BOAR for every player
>     474-480 create_object DEER
>     482-490 create_object DLC_AUTUMNTREE for every player
>     491-500 create_object DLC_AUTUMNTREE for every player
>   502 endif of DEATH_MATCH
>   505-518 create_object GOLD
>   521-538 create_object STONE
>   541-544 create_object HAWK
>
> Names that exist: TERRAIN_BLOCKER = 1613, BLANKOBJECT = 647, FLARE = 112, ONGRID_PLACEHOLDER = 278, BUSH_FOREST = 89, MUD = 76, GRAVEL = 70, DEAD_FARM = 8.
>
> Actor areas that are taken: 6017 (TOWN_CENTER), 6730 (PALISADE_WALL), 2009 (SHORE_FISH), 6 (DLC_PIG).
>
> Lines 363 to 378:
> ```rms
> create_object GOLD {
>   number_of_objects 4
>   number_of_groups 2
>   group_placement_radius 1
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 15
>   set_circular_placement
>   min_distance_group_placement 3
>   max_distance_to_other_zones 4
>   temp_min_distance_group_placement 8
>   avoid_forest_zone 3
>   avoid_actor_area 6730
> }
> ```
>
> Lines 463 to 471:
> ```rms
> create_object BOAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 1
>   min_distance_to_players 12
>   max_distance_to_players 16
>   set_circular_placement
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object GOLD`:** the ring was 10 to 15 tiles and is now 14 to 19. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object BOAR`:** the ring was 12 to 16 tiles and is now 16 to 20. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 363 to 378:
```rms
create_object GOLD {
  number_of_objects 4
  number_of_groups 2
  group_placement_radius 1
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 19
  set_circular_placement
  min_distance_group_placement 3
  max_distance_to_other_zones 4
  temp_min_distance_group_placement 8
  avoid_forest_zone 3
  avoid_actor_area 6730
}
```

Instead of lines 463 to 471:
```rms
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 1
  min_distance_to_players 16
  max_distance_to_players 20
  set_circular_placement
}
```

---

### 220

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too much land of their own.
>
> The script has 17,089 characters in 812 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-20 <LAND_GENERATION>: 1 blocks, 0 `if`
>   8 base_terrain WATER
>   10-18 create_player_lands
> 21-33 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 34-791 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
> 792-812 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 10 to 18:
> ```rms
> create_player_lands
> {
>   terrain_type  GRASS
>   land_percent                     60
>   base_size                        15
>   border_fuzziness                 15
>   clumping_factor                  15
>   zone 1
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 60 and is now 42. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

Instead of lines 10 to 18:
```rms
create_player_lands
{
  terrain_type  GRASS
  land_percent                     42
  base_size                        15
  border_fuzziness                 15
  clumping_factor                  15
  zone 1
}
```

---

### 221

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 45 percent of the map, not 35.
>
> The script has 16,852 characters in 821 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-18 <LAND_GENERATION>: 1 blocks, 0 `if`
>   8 base_terrain GRASS
>   9-17 create_player_lands
> 19-69 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 70-821 <OBJECTS_GENERATION>: 22 blocks, 29 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 9 to 17:
> ```rms
> create_player_lands
> {
>       terrain_type GRASS2
>       land_percent 35
>   base_size 14
>   border_fuzziness 20
>       clumping_factor 20
>   set_zone_randomly
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 35 and is now 45. That is for all players together: with eight, each has an eighth of it.

Instead of lines 9 to 17:
```rms
create_player_lands
{
      terrain_type GRASS2
      land_percent 45
  base_size 14
  border_fuzziness 20
      clumping_factor 20
  set_zone_randomly
}
```

---

### 222

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `CONNECTION_FOREST` 12 tiles away from the middle of the towns.
>
> The script has 33,773 characters in 986 lines. What stands where:
> 1-75 before the first section: 0 blocks, 2 `if`
> 76-92 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 93-164 <LAND_GENERATION>: 16 blocks, 1 `if`
> 165-174 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 175-178 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 179-449 <TERRAIN_GENERATION>: 53 blocks, 0 `if`
>   180 #include_drs includes/colour.inc
>   181 color_correction COLOUR_MOOD
>   183-190 create_terrain CONNECTION_FOREST
>   192 create_terrain PLACEHOLDER_TERRAIN_A
>   193 create_terrain PLACEHOLDER_TERRAIN_A
>   194 create_terrain PLACEHOLDER_TERRAIN_A
>   195 create_terrain PLACEHOLDER_TERRAIN_A
>   196 create_terrain PLACEHOLDER_TERRAIN_A
>   197 create_terrain PLACEHOLDER_TERRAIN_A
>   198 create_terrain PLACEHOLDER_TERRAIN_A
>   199 create_terrain PLACEHOLDER_TERRAIN_A
>   201 create_terrain BASE_TERRAIN
>   202 create_terrain BASE_TERRAIN
>   203 create_terrain BASE_TERRAIN
>   204 create_terrain BASE_TERRAIN
>   206 create_terrain CONNECTION_TERRAIN
>   207 create_terrain CONNECTION_TERRAIN
>   208 create_terrain CONNECTION_TERRAIN
>   209 create_terrain CONNECTION_TERRAIN
>   210 create_terrain CONNECTION_TERRAIN
>   211 create_terrain CONNECTION_TERRAIN
>   212 create_terrain CONNECTION_TERRAIN
>   213 create_terrain CONNECTION_TERRAIN
>   215-222 create_terrain BASE_TERRAIN
>   224-231 create_terrain BASE_TERRAIN
>   233-240 create_terrain BASE_FOREST
>   242-249 create_terrain BASE_FOREST
>   251-258 create_terrain OUTSIDE_TERRAIN
>   260-267 create_terrain PLACEHOLDER_TERRAIN_A
>   269-278 create_terrain OUTSIDE_TERRAIN
>   280-289 create_terrain OUTSIDE_TERRAIN
>   291-300 create_terrain OUTSIDE_TERRAIN
>   302-310 create_terrain OUTSIDE_TERRAIN
>   312 create_terrain BASE_TERRAIN
>   313 create_terrain BASE_TERRAIN
>   314 create_terrain BASE_TERRAIN
>   315 create_terrain BASE_TERRAIN
>   316 create_terrain BASE_TERRAIN
>   317 create_terrain BASE_TERRAIN
>   318 create_terrain BASE_TERRAIN
>   319 create_terrain BASE_TERRAIN
>   321-328 create_terrain BASE_BLEND_A
>   330-339 create_terrain BASE_BLEND_B
>   341-348 create_terrain BASE_BLEND_C
>   350-357 create_terrain BASE_BLEND_D
>   ... more ...
> 450-466 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 467-986 <OBJECTS_GENERATION>: 12 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_SPACING = 10, LUREABLE_GROUPS = 4, HERDABLE_STARTING_COUNT_FOUR, STONE_PRIMARY, STONE_PRIMARY_DISTANCE = 8, GOLD_PRIMARY, GOLD_PRIMARY_DISTANCE = 8, FORAGE_BUSH_PRIMARY, FORAGE_BUSH_PRIMARY_DISTANCE = 8, RESOURCE_RESTRICTION = 1, RESOURCE_SPACING_FAR = 10.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1011 (GOLD), 11011 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B).
>
> Lines 183 to 190:
> ```rms
>   create_terrain CONNECTION_FOREST
>   {
>     base_terrain CONNECTION_TERRAIN
>     number_of_tiles (152 * PLAYER_COUNT)
>     number_of_clumps (10 * PLAYER_COUNT)
>     spacing_to_other_terrain_types 4
>     terrain_mask 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 183 to 190:
```rms
  create_terrain CONNECTION_FOREST
  {
    base_terrain CONNECTION_TERRAIN
    number_of_tiles (152 * PLAYER_COUNT)
    number_of_clumps (10 * PLAYER_COUNT)
    spacing_to_other_terrain_types 4
    terrain_mask 2
    set_avoid_player_start_areas 12
  }
```

---

### 223

> **They ask:** Sometimes `JUNGLE` grows right beside my Town Center. Stop that.
>
> > *[Map of 5,215 characters, whole in the lesson itself.]*

**Vitruvius:** `set_avoid_player_start_areas 10` keeps this wood about 10 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition. The number is my choice; change it as you like.

This goes out:

```rms
create_terrain JUNGLE
{
base_terrain GRASS2
land_percent 100
number_of_clumps 100
spacing_to_other_terrain_types 3
}
```

and this comes in:

```rms
create_terrain JUNGLE
{
base_terrain GRASS2
land_percent 100
number_of_clumps 100
spacing_to_other_terrain_types 3
set_avoid_player_start_areas 10
}
```

All else stays as it was. I have read it, not played it.

---

### 224

> **They ask:** Change the salmons from 18 to 27.
>
> > *[Map of 7,234 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 18 and is now 27. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

This goes out:

```rms
create_object SALMON
{
number_of_objects 18
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 6
min_distance_group_placement 3
terrain_to_place_on MED_WATER
}
```

and this comes in:

```rms
create_object SALMON
{
number_of_objects 27
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 6
min_distance_group_placement 3
terrain_to_place_on MED_WATER
}
```

All else stays as it was. I have read it, not played it.

---

### 225

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: More cliffs, please.
>
> The script has 31,435 characters in 1,444 lines. What stands where:
> 5-17 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 18-64 <LAND_GENERATION>: 1 blocks, 0 `if`
> 65-324 <TERRAIN_GENERATION>: 6 blocks, 5 `if`
> 325-1357 <OBJECTS_GENERATION>: 38 blocks, 11 `if`
> 1358-1376 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1377-1386 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>   1379 min_number_of_cliffs 3
>   1380 max_number_of_cliffs 5
>   1381 min_length_of_cliff 4
>   1382 max_length_of_cliff 8
>   1383 cliff_curliness 10
>   1384 min_distance_cliffs 3
> 1387-1444 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDALOT.
>
> Lines 1379 to 1380:
> ```rms
> min_number_of_cliffs 3
> max_number_of_cliffs 5
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Now there are 8 to 11. The second number is 12 on purpose: **the greatest number is never reached**, so one writes one more than one wants. Cliffs do not grow with the map. The number is my choice; change it as you like.

Instead of lines 1379 to 1380:
```rms
min_number_of_cliffs 8
max_number_of_cliffs 12
```

---

### 226

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 14 to 26 tiles from the town. The water has too few dorados. Change the snappers from 4 to 6.
>
> The script has 17,505 characters in 896 lines. What stands where:
> 38-44 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 45-81 <LAND_GENERATION>: 3 blocks, 0 `if`
> 82-114 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 115-875 <OBJECTS_GENERATION>: 29 blocks, 18 `if`
>   116-122 create_object TOWN_CENTER for every player
>   124-129 create_object VILLAGER for every player
>   131-137 create_object SCOUT for every player
>   138-160 if REGICIDE: VILLAGER, KING, CASTLE
>   162-166 dice: RELICCOOL, RELICFEW, RELICBAD
>   168-198 create_object RELIC
>   199-204 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, WHAT_IS_THAT
>   206-255 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   257-264 create_object BOAR for every player
>   265-277 if DEATH_MATCH / else
>   281-314 create_object FORAGE for every player
>   315-326 if DEATH_MATCH / else
>   330-354 create_object GOLD for every player
>   358-382 create_object GOLD for every player
>   384-408 create_object GOLD for every player
>   409-420 if DEATH_MATCH / else
>   424-448 create_object STONE for every player
>   452-475 create_object STONE for every player
>   480-491 create_object FORAGE for every player
>   493-502 create_object SHEEP for every player
>   504-513 create_object SHEEP for every player
>   515-524 create_object DEER for every player
>   526-535 create_object BOAR for every player
>   539-555 create_object GOLD for every player
>   559-570 create_object GOLD for every player
>   574-585 create_object GOLD for every player
>   589-605 create_object STONE for every player
>   609-620 create_object STONE for every player
>   621-632 if SMALL_MAP: GOLD
>   634-646 if MEDIUM_MAP: GOLD
>   648-660 if LARGE_MAP: GOLD
>   662-674 if HUGE_MAP: GOLD
>   676-688 if GIGANTIC_MAP: GOLD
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
>   824-832 create_object OAKTREE for every player
>   833-841 create_object OAKTREE for every player
>   ... more ...
> 876-896 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD.
>
> Lines 515 to 524:
> ```rms
> create_object DEER
> {
> number_of_objects 5
> number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 22
> }
> ```
>
> Lines 851 to 858:
> ```rms
> create_object DORADO
> {
>   number_of_objects 4
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      min_distance_group_placement 4
> }
> ```
>
> Lines 867 to 874:
> ```rms
> create_object SNAPPER
> {
>   number_of_objects 4
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      min_distance_group_placement 4
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object DEER`:** the ring was 10 to 22 tiles and is now 14 to 26. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object DORADO`:** `number_of_objects` was 4 and is now 8. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.
- **`create_object SNAPPER`:** `number_of_objects` was 4 and is now 6. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 515 to 524:
```rms
create_object DEER
{
number_of_objects 5
number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 26
}
```

Instead of lines 851 to 858:
```rms
create_object DORADO
{
  number_of_objects 8
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     min_distance_group_placement 4
}
```

Instead of lines 867 to 874:
```rms
create_object SNAPPER
{
  number_of_objects 6
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     min_distance_group_placement 4
}
```

---

### 227

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The relics must lie at least 40 tiles from every town.
>
> The script has 16,428 characters in 819 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-27 <LAND_GENERATION>: 2 blocks, 0 `if`
> 28-50 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 51-110 <TERRAIN_GENERATION>: 7 blocks, 1 `if`
> 111-819 <OBJECTS_GENERATION>: 29 blocks, 28 `if`
>   ... more ...
>   119-124 create_object VILLAGER for every player
>   125-144 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   145 #define NIC
>   146-150 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   151 #define HOVINKO
>   155-162 create_object RUINS
>   163-170 create_object ROMAN_RUINS
>   171-178 create_object ROCK
>   180 #const ROR_RUBBLE 147
>   181-188 create_object ROR_RUBBLE
>   190 #const ROR_RUBBLE2 144
>   191-198 create_object ROR_RUBBLE2
>   200 #const ROR_RUBBLE3 143
>   201-208 create_object ROR_RUBBLE3
>   209-214 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   216 #const STORMY_DOG 862
>   217-241 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   243-249 create_object DORADO
>   250-256 create_object TUNA
>   257-263 create_object SNAPPER
>   264-281 dice: 2 chances
>   283-289 create_object SHORE_FISH
>   290-295 create_object RELIC
>   296-299 dice: AMERICANSTYLE, EUROPEANSTYLE
>   301-309 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   311-313 if SPLITNOMAD / STANDARD_RESOURCES
>   315-330 if DEATH_MATCH / else
>   332-334 if SPLITNOMAD / STANDARD_RESOURCES
>   336-359 if DEATH_MATCH / else
>   361-363 if SPLITNOMAD / STANDARD_RESOURCES
>   365-379 if DEATH_MATCH / else
>   381-383 if SPLITNOMAD / STANDARD_RESOURCES
>   385-399 if DEATH_MATCH / else
>   401-403 if SPLITNOMAD / STANDARD_RESOURCES
>   405-417 if DEATH_MATCH / else
>   419-421 if SPLITNOMAD / STANDARD_RESOURCES
>   423-428 create_object SCOUT for every player
>   430-439 create_object SHEEP for every player
>   441-450 create_object SHEEP for every player
>   452-461 create_object SHEEP for every player
>   463-472 create_object DEER for every player
>   474-483 create_object BOAR for every player
>   485-494 create_object BOAR for every player
>   497-508 create_object GOLD for every player
>   511-522 create_object GOLD for every player
>   ... more ...
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 290 to 295:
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

**Vitruvius:** `min_distance_to_players` was 25 and is now 40. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play.

Instead of lines 290 to 295:
```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     40
   temp_min_distance_group_placement 20
}
```

---

### 228

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change the shore fishs from 25 to 37.
>
> The script has 5,564 characters in 354 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-82 <LAND_GENERATION>: 1 blocks, 1 `if`
> 83-131 <TERRAIN_GENERATION>: 6 blocks, 0 `if`
> 132-344 <OBJECTS_GENERATION>: 18 blocks, 1 `if`
>   134-140 create_object TOWN_CENTER for every player
>   142-147 create_object VILLAGER for every player
>   149-155 create_object SCOUT for every player
>   157-165 create_object PINETREE for every player
>   167-175 create_object PINETREE for every player
>   177-201 if REGICIDE: VILLAGER, KING, CASTLE
>   203-211 create_object SHEEP for every player
>   213-222 create_object SHEEP for every player
>   224-233 create_object DEER for every player
>   235-242 create_object BOAR for every player
>   244-251 create_object BOAR for every player
>   253-259 create_object RELIC
>   261-268 create_object SHORE_FISH
>   270-278 create_object SALMON
>   280-291 create_object FORAGE for every player
>   293-304 create_object GOLD for every player
>   306-317 create_object STONE for every player
>   319-330 create_object GOLD
>   332-343 create_object STONE
> 345-354 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: LEFTRIGHT, TOPBOTTOM.
>
> Lines 261 to 268:
> ```rms
> create_object SHORE_FISH
> {
> number_of_objects 25
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 4
> min_distance_group_placement 3
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 25 and is now 37. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 261 to 268:
```rms
create_object SHORE_FISH
{
number_of_objects 37
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 4
min_distance_group_placement 3
}
```

---

### 229

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change the shore fishs from 30 to 60.
>
> The script has 33,526 characters in 1,556 lines. What stands where:
> 1-13 before the first section: 0 blocks, 0 `if`
> 14-17 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 18-271 <LAND_GENERATION>: 3 blocks, 4 `if`
> 272-386 <TERRAIN_GENERATION>: 2 blocks, 3 `if`
> 387-1556 <OBJECTS_GENERATION>: 26 blocks, 17 `if`
>   389-441 if DESERT_MAP / ALPINE_MAP / else: DORADO, SNAPPER, SALMON, TUNA
>   443-449 create_object SHORE_FISH
>   451-459 create_object MARLIN1
>   461-470 create_object MARLIN2
>   475-483 create_object GOLD
>   485-492 create_object STONE
>   495-525 if MEDIUM_MAP: GOLD, STONE
>   528-568 if LARGE_MAP: GOLD, STONE
>   571-621 if HUGE_MAP: GOLD, STONE
>   624-674 if GIGANTIC_MAP: GOLD, STONE
>   678 if DESERT_MAP
>     679-685 create_object PALMTREE
>     687-695 create_object PALMTREE for every player
>     696-704 create_object PALMTREE for every player
>   706 elseif ALPINE_MAP
>     707-713 create_object PINETREE
>     715-723 create_object PINETREE for every player
>     724-732 create_object PINETREE for every player
>   734 else
>     735-741 create_object OAKTREE
>     743-751 create_object OAKTREE for every player
>     752-760 create_object OAKTREE for every player
>   762 endif of DESERT_MAP
>   764-771 if GOLDENHILL / else
>   773-800 create_object RELIC
>   804-809 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, WHAT_IS_THAT
>   811-856 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   864 if MEGARANDOM_MODE
>     872-878 create_object TOWN_CENTER for every player
>     880-883 dice: SCOUTS, SPEARMAN_
>     885-907 if SCOUTS / SPEARMAN_: SCOUT, SPEARMAN
>     914-918 dice: VEZICKA, MALAVEZICKA, NOTHING
>     919-923 dice: JUSTONE, JUSTTWO, JUSTTHREE
>     925-968 if VEZICKA / NOTHING / MALAVEZICKA: WATCH_TOWER, OUTPOST
>     976-979 dice: MOREVILLS, NORMALVILLS
>     980 if MOREVILLS
>       981-1002 create_object VILLAGER for every player
>       1004-1026 create_object VILLAGER for every player
>     1027 elseif NORMALVILLS
>       1028-1049 create_object VILLAGER for every player
>     1050 endif of MOREVILLS
>     1058-1060 dice: HOUSE_GG
>     1061-1066 dice: BARRACKS_GG, ARCHERY_GG, STABLE_GG, NONE_GG
>     1068-1089 if HOUSE_GG: HOUSE
>     1091-1131 if BARRACKS_GG / ARCHERY_GG / STABLE_GG / NONE_GG: BARRACKS, ARCHERY_RANGE, STABLE
>   ... more ...
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDALOT.
>
> Lines 443 to 449:
> ```rms
> create_object SHORE_FISH
> {
>   number_of_objects                   30
>   set_scaling_to_map_size
>   min_distance_group_placement  3
>   set_gaia_object_only
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 30 and is now 60. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 443 to 449:
```rms
create_object SHORE_FISH
{
  number_of_objects                   60
  set_scaling_to_map_size
  min_distance_group_placement  3
  set_gaia_object_only
}
```

---

### 230

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills are too low.
>
> The script has 16,350 characters in 795 lines. What stands where:
> 2-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-21 <LAND_GENERATION>: 1 blocks, 0 `if`
> 22-68 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 69-79 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   71-78 create_elevation 5
> 80-98 <CLIFF_GENERATION>: 0 blocks, 2 `if`
> 99-795 <OBJECTS_GENERATION>: 22 blocks, 29 `if`
>
> Names that exist: SNOWPINE__, PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 71 to 78:
> ```rms
> create_elevation        5
> {
>   base_terrain                  GRASS
>   number_of_clumps     15
>   number_of_tiles     3500
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 5 and is now 7. Hills on little ground cannot rise so high, so a few stay lower. The number is my choice; change it as you like.

Instead of lines 71 to 78:
```rms
create_elevation        7
{
  base_terrain                  GRASS
  number_of_clumps     15
  number_of_tiles     3500
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 231

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: 7 hills instead of 15.
>
> The script has 13,645 characters in 664 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-57 <LAND_GENERATION>: 2 blocks, 0 `if`
> 58-66 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   59-65 create_elevation 5
> 67-132 <TERRAIN_GENERATION>: 8 blocks, 1 `if`
> 133-664 <OBJECTS_GENERATION>: 23 blocks, 17 `if`
>
> Names that exist: PALM__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 59 to 65:
> ```rms
> create_elevation 5 {
>   base_terrain GRASS
>   number_of_tiles 500
>   number_of_clumps 15
>   set_scale_by_size
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 15 and is now 7. `number_of_tiles` stays and is divided among them, so each hill is broader now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

Instead of lines 59 to 65:
```rms
create_elevation 5 {
  base_terrain GRASS
  number_of_tiles 500
  number_of_clumps 7
  set_scale_by_size
  set_scale_by_groups
}
```

---

### 232

> **They ask:** I wrote `max_number_of_cliffs 10` and never get ten cliffs. Why?

**Vitruvius:** Because the greatest number is never reached. The game takes a number from the least up to, but not including, the most. For up to ten, write 11:

```rms
<CLIFF_GENERATION>
min_number_of_cliffs 6
max_number_of_cliffs 11
```

If both numbers are the same, you get exactly that many. The lengths of the cliffs are different: there the greatest counts as well.

---

### 233

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: 7 hills instead of 15. More relics, please.
>
> The script has 17,958 characters in 839 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-36 <LAND_GENERATION>: 1 blocks, 0 `if`
> 37-141 <TERRAIN_GENERATION>: 0 blocks, 5 `if`
> 142-152 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   144-151 create_elevation 7
> 153-164 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 165-793 <OBJECTS_GENERATION>: 21 blocks, 28 `if`
>   165 #define TCMODE
>   166-172 create_object TOWN_CENTER for every player
>   172 #define INGENTING #define NORMALVILLS
>   173-178 create_object VILLAGER for every player
>   179-198 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   199 #define NIC
>   200-204 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   205 #define HOVINKO
>   206-211 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   213 #const STORMY_DOG 862
>   214-238 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   240-246 create_object DORADO
>   247-253 create_object TUNA
>   254-260 create_object SNAPPER
>   261-278 dice: 2 chances
>   280-286 create_object SHORE_FISH
>   287-292 create_object RELIC
>   293-296 dice: AMERICANSTYLE, EUROPEANSTYLE
>   298-306 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   308-310 if SPLITNOMAD / STANDARD_RESOURCES
>   312-327 if DEATH_MATCH / else
>   329-331 if SPLITNOMAD / STANDARD_RESOURCES
>   333-356 if DEATH_MATCH / else
>   358-360 if SPLITNOMAD / STANDARD_RESOURCES
>   362-376 if DEATH_MATCH / else
>   378-380 if SPLITNOMAD / STANDARD_RESOURCES
>   382-396 if DEATH_MATCH / else
>   398-400 if SPLITNOMAD / STANDARD_RESOURCES
>   402-414 if DEATH_MATCH / else
>   416-418 if SPLITNOMAD / STANDARD_RESOURCES
>   420-425 create_object SCOUT for every player
>   426-435 create_object SHEEP for every player
>   437-446 create_object SHEEP for every player
>   448-457 create_object SHEEP for every player
>   459-468 create_object DEER for every player
>   470-479 create_object BOAR for every player
>   481-490 create_object BOAR for every player
>   492-503 create_object GOLD for every player
>   506-517 create_object GOLD for every player
>   520-532 create_object GOLD for every player
>   535-546 create_object STONE for every player
>   549-561 create_object STONE for every player
>   563-573 create_object FORAGE for every player
>   574-585 if TINY_MAP: GOLD
>   587-598 if SMALL_MAP: GOLD
>   ... more ...
> 794-839 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Lines 144 to 151:
> ```rms
> create_elevation        7
> {
>   base_terrain                DIRT
>   number_of_clumps     15
>   number_of_tiles     2200
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
>
> Lines 287 to 292:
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

**Vitruvius:** - **`create_elevation 7`:** `number_of_clumps` was 15 and is now 7. `number_of_tiles` stays and is divided among them, so each hill is broader now.
- **`create_object RELIC`:** `number_of_objects` was 5 and is now 7. The number is my choice; change it as you like.

Instead of lines 144 to 151:
```rms
create_elevation        7
{
  base_terrain                DIRT
  number_of_clumps     7
  number_of_tiles     2200
  set_scale_by_groups
  set_scale_by_size
}
```

Instead of lines 287 to 292:
```rms
create_object RELIC
{
   number_of_objects            7
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

---

### 234

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The berry bushes should lie 13 to 15 tiles from the town.
>
> The script has 18,449 characters in 920 lines. What stands where:
> 2-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-41 <LAND_GENERATION>: 2 blocks, 0 `if`
> 42-97 <TERRAIN_GENERATION>: 6 blocks, 0 `if`
> 98-119 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 120-920 <OBJECTS_GENERATION>: 26 blocks, 29 `if`
>   ... more ...
>   363-366 dice: AMERICANSTYLE, EUROPEANSTYLE
>   368-376 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   378-380 if SPLITNOMAD / STANDARD_RESOURCES
>   382-397 if DEATH_MATCH / else
>   399-401 if SPLITNOMAD / STANDARD_RESOURCES
>   403-426 if DEATH_MATCH / else
>   428-430 if SPLITNOMAD / STANDARD_RESOURCES
>   432-446 if DEATH_MATCH / else
>   448-450 if SPLITNOMAD / STANDARD_RESOURCES
>   452-466 if DEATH_MATCH / else
>   468-470 if SPLITNOMAD / STANDARD_RESOURCES
>   472-484 if DEATH_MATCH / else
>   486-488 if SPLITNOMAD / STANDARD_RESOURCES
>   490-495 create_object SCOUT for every player
>   497-506 create_object SHEEP for every player
>   508-517 create_object SHEEP for every player
>   519-528 create_object SHEEP for every player
>   530-539 create_object DEER for every player
>   541-550 create_object BOAR for every player
>   552-561 create_object BOAR for every player
>   564-575 create_object GOLD for every player
>   578-589 create_object GOLD for every player
>   592-604 create_object GOLD for every player
>   607-618 create_object STONE for every player
>   621-633 create_object STONE for every player
>   636-646 create_object FORAGE for every player
>   647-658 if TINY_MAP: GOLD
>   660-671 if SMALL_MAP: GOLD
>   673-685 if MEDIUM_MAP: GOLD
>   687-699 if LARGE_MAP: GOLD
>   701-713 if HUGE_MAP: GOLD
>   715-727 if GIGANTIC_MAP: GOLD
>   729-741 if TINY_MAP: STONE
>   743-755 if SMALL_MAP: STONE
>   757-769 if MEDIUM_MAP: STONE
>   771-783 if LARGE_MAP: STONE
>   785-797 if HUGE_MAP: STONE
>   799-811 if GIGANTIC_MAP: STONE
>   813-825 if LARGE_MAP: FORAGE
>   827-839 if HUGE_MAP: FORAGE
>   841-853 if GIGANTIC_MAP: FORAGE
>   855-860 dice: FOREST__, PALM__
>   862-868 create_object OAKTREE
>   870-876 create_object PINETREE
>   877-920 if FOREST__ / PALM__: OAK_FOREST_TREE, PALM_FOREST_TREE
>
> Names that exist: PALM__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 636 to 646:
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

**Vitruvius:** The ring was 10 to 12 tiles and is now 13 to 15. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 636 to 646:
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
}
```

---

### 235

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 10 to 26 tiles from the town.
>
> The script has 15,367 characters in 762 lines. What stands where:
> 1-11 before the first section: 0 blocks, 0 `if`
> 12-17 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 18-87 <LAND_GENERATION>: 3 blocks, 1 `if`
> 88-234 <TERRAIN_GENERATION>: 2 blocks, 4 `if`
> 235-251 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 252-762 <OBJECTS_GENERATION>: 22 blocks, 17 `if`
>   254 #include_drs land_and_water_resources.inc 54102
>   258-264 create_object TOWN_CENTER for every player
>   266-271 create_object VILLAGER for every player
>   273-279 create_object SCOUT for every player
>   283-305 if REGICIDE: VILLAGER, KING, CASTLE
>   307-317 create_object SHEEP for every player
>   319-343 if DESERT_MAP / FROZEN_MAP / else: PALMTREE, SNOWPINETREE, OAKTREE
>   345-351 create_object DORADO
>   353-359 create_object SNAPPER
>   361-367 create_object SHORE_FISH
>   369-378 create_object SHEEP for every player
>   380-389 create_object SHEEP for every player
>   391-401 create_object SHEEP for every player
>   403-413 create_object DEER for every player
>   415-424 create_object BOAR for every player
>   426-435 create_object BOAR for every player
>   438-449 create_object GOLD for every player
>   452-463 create_object GOLD for every player
>   466-477 create_object GOLD for every player
>   480-491 create_object STONE for every player
>   494-506 create_object STONE for every player
>   510-521 if TINY_MAP: GOLD
>   523-534 if SMALL_MAP: GOLD
>   536-548 if MEDIUM_MAP: GOLD
>   550-562 if LARGE_MAP: GOLD
>   564-576 if HUGE_MAP: GOLD
>   578-590 if GIGANTIC_MAP: GOLD
>   594-606 if TINY_MAP: STONE
>   608-620 if SMALL_MAP: STONE
>   622-634 if MEDIUM_MAP: STONE
>   636-648 if LARGE_MAP: STONE
>   650-662 if HUGE_MAP: STONE
>   664-676 if GIGANTIC_MAP: STONE
>   679-689 create_object FORAGE for every player
>   691-703 if LARGE_MAP: FORAGE
>   705-717 if HUGE_MAP: FORAGE
>   719-731 if GIGANTIC_MAP: FORAGE
>   733-738 create_object RELIC
>   740-748 create_object WOLF for every player
>   750-760 create_object WOLF
>
> Names that exist: FROZEN_MAP, DESERT_MAP.
>
> Lines 403 to 413:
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

**Vitruvius:** The ring was 14 to 30 tiles and is now 10 to 26. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 403 to 413:
```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 26
}
```

---

### 236

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Each pile of this gold should hold 100 more.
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

**Vitruvius:** `resource_delta 100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

Instead of lines 374 to 389:
```rms
create_object GOLD {
  number_of_objects 6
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
  resource_delta 100
}
```

---

### 237

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Let the relics in the field grow with the number of players.
>
> The script has 16,579 characters in 735 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-100 <LAND_GENERATION>: 0 blocks, 0 `if`
> 101-111 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 112-123 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 124-714 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>   124 #define TCMODE
>   125-131 create_object TOWN_CENTER for every player
>   131 #define INGENTING #define NORMALVILLS
>   132-137 create_object VILLAGER for every player
>   138-157 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   158 #define NIC
>   159-163 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   164 #define HOVINKO
>   165-170 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   172 #const STORMY_DOG 862
>   173-197 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   199-205 create_object DORADO
>   206-212 create_object TUNA
>   213-219 create_object SNAPPER
>   220-237 dice: 2 chances
>   239-245 create_object SHORE_FISH
>   246-252 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   254-272 create_object DORADO
>   273-291 create_object TUNA
>   292-310 create_object SNAPPER
>   311-352 dice: 2 chances
>   354-360 create_object SHORE_FISH
>   361-366 create_object RELIC
>   367-370 dice: AMERICANSTYLE, EUROPEANSTYLE
>   372-380 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   382-384 if SPLITNOMAD / STANDARD_RESOURCES
>   386-401 if DEATH_MATCH / else
>   403-405 if SPLITNOMAD / STANDARD_RESOURCES
>   407-430 if DEATH_MATCH / else
>   432-434 if SPLITNOMAD / STANDARD_RESOURCES
>   436-450 if DEATH_MATCH / else
>   452-454 if SPLITNOMAD / STANDARD_RESOURCES
>   456-470 if DEATH_MATCH / else
>   472-474 if SPLITNOMAD / STANDARD_RESOURCES
>   476-488 if DEATH_MATCH / else
>   490-492 if SPLITNOMAD / STANDARD_RESOURCES
>   494-499 create_object SCOUT for every player
>   501-510 create_object SHEEP for every player
>   512-521 create_object SHEEP for every player
>   523-532 create_object SHEEP for every player
>   534-543 create_object DEER for every player
>   545-554 create_object BOAR for every player
>   556-565 create_object BOAR for every player
>   568-579 create_object GOLD for every player
>   581-592 create_object GOLD for every player
>   ... more ...
> 715-735 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 361 to 366:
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

**Vitruvius:** `set_scaling_to_player_number` multiplies `number_of_objects`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much.

Instead of lines 361 to 366:
```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     25
   temp_min_distance_group_placement 20
   set_scaling_to_player_number
}
```

---

[Next page](tune_v1_12.md)
