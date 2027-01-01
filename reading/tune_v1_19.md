# For the next class: small wishes about a real map, number by number, page 19 of 30

### 392

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 52 percent of the map, not 40.
>
> The script has 15,391 characters in 708 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-57 <LAND_GENERATION>: 2 blocks, 1 `if`
>   8 base_terrain WATER
>   10-23 create_player_lands
>   24-40 if TINY_MAP / else
>   42-55 create_land
> 58-71 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 72-687 <OBJECTS_GENERATION>: 28 blocks, 16 `if`
> 688-708 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 10 to 23:
> ```rms
> create_player_lands
> {
>   terrain_type  GRASS
>   land_percent                     40
>   base_size                        13
>   border_fuzziness                 15
>   clumping_factor                  15
>   other_zone_avoidance_distance    9
>   left_border                      4
>   right_border                     4
>   top_border                       4
>   bottom_border                    4
>   set_zone_randomly
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 40 and is now 52. That is for all players together: with eight, each has an eighth of it.

Instead of lines 10 to 23:
```rms
create_player_lands
{
  terrain_type  GRASS
  land_percent                     52
  base_size                        13
  border_fuzziness                 15
  clumping_factor                  15
  other_zone_avoidance_distance    9
  left_border                      4
  right_border                     4
  top_border                       4
  bottom_border                    4
  set_zone_randomly
}
```

---

### 393

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Let the relics in the field grow with the size of the map.
>
> The script has 4,942 characters in 304 lines. What stands where:
> 5-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-37 <LAND_GENERATION>: 2 blocks, 0 `if`
> 38-79 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 80-285 <OBJECTS_GENERATION>: 17 blocks, 1 `if`
>   82-88 create_object TOWN_CENTER for every player
>   90-95 create_object VILLAGER for every player
>   97-103 create_object SCOUT for every player
>   105-129 if REGICIDE: VILLAGER, KING, CASTLE
>   131-140 create_object SHEEP for every player
>   142-151 create_object SHEEP for every player
>   153-162 create_object SHEEP for every player
>   164-173 create_object DEER for every player
>   175-184 create_object BOAR for every player
>   186-195 create_object BOAR for every player
>   197-207 create_object DEER
>   209-220 create_object GOLD
>   222-233 create_object STONE
>   235-246 create_object FORAGE
>   248-257 create_object WOLF
>   259-267 create_object PINETREE for every player
>   269-277 create_object PINETREE for every player
>   279-284 create_object RELIC
> 286-304 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
>
> Lines 279 to 284:
> ```rms
> create_object RELIC
> {
> terrain_to_place_on DIRT3
> number_of_objects 5
> temp_min_distance_group_placement 20
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_scaling_to_map_size` multiplies `number_of_objects`, and the number you have now counts for a map of 100 by 100 tiles. So every larger map gets more.

Instead of lines 279 to 284:
```rms
create_object RELIC
{
terrain_to_place_on DIRT3
number_of_objects 5
temp_min_distance_group_placement 20
set_scaling_to_map_size
}
```

---

### 394

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The woods are too thick. Look at `PINE_FOREST`.
>
> The script has 15,906 characters in 769 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-49 <LAND_GENERATION>: 1 blocks, 1 `if`
> 50-73 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
>   52-61 create_terrain PINE_FOREST
>   63-72 create_terrain SHALLOW
> 74-81 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 82-748 <OBJECTS_GENERATION>: 25 blocks, 28 `if`
> 749-769 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 52 to 61:
> ```rms
> create_terrain PINE_FOREST
> {
>      base_terrain GRASS3
>      spacing_to_other_terrain_types 4
>      land_percent 13
>      number_of_clumps 30
>      clumping_factor 100
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 13 and is now 8. It is a share of the whole map, divided among the clumps, and only ground of `GRASS3` can become wood. The number is my choice; change it as you like.

Instead of lines 52 to 61:
```rms
create_terrain PINE_FOREST
{
     base_terrain GRASS3
     spacing_to_other_terrain_types 4
     land_percent 8
     number_of_clumps 30
     clumping_factor 100
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

---

### 395

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want many small woods instead of a few large ones. Look at `PALM_DESERT`.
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

**Vitruvius:** `number_of_clumps` was 25 and is now 50. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 44 to 53:
```rms
create_terrain PALM_DESERT
{
  base_terrain DIRT
  land_percent 12
  number_of_clumps 50
  clumping_factor 25
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 396

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `FOREST` from 20 to 12 percent.
>
> The script has 10,955 characters in 552 lines. What stands where:
> 1-3 before the first section: 0 blocks, 0 `if`
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-23 <LAND_GENERATION>: 1 blocks, 0 `if`
> 24-60 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
>   28-37 create_terrain FOREST
>   39-48 create_terrain DIRT3
>   50-59 create_terrain PALM_DESERT
> 61-552 <OBJECTS_GENERATION>: 20 blocks, 16 `if`
>
> Names that exist: RELICBAD, RELICFEW, RELICCOOL, TURK_DESERTFOX.
>
> Lines 28 to 37:
> ```rms
> create_terrain FOREST
> {
>      base_terrain DIRT
>      spacing_to_other_terrain_types 5
>      land_percent 20
>      number_of_clumps 10
>      clumping_factor 25
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 20 and is now 12. It is a share of the whole map, divided among the clumps, and only ground of `DIRT` can become wood.

Instead of lines 28 to 37:
```rms
create_terrain FOREST
{
     base_terrain DIRT
     spacing_to_other_terrain_types 5
     land_percent 12
     number_of_clumps 10
     clumping_factor 25
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

---

### 397

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The berry bushes should lie 10 to 12 tiles from the town.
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
> Lines 609 to 618:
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

**Vitruvius:** The ring was 7 to 9 tiles and is now 10 to 12. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 609 to 618:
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
}
```

---

### 398

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 10 percent of the map, not 15. `BAMBOO` should stand in 10 pieces, not 30.
>
> The script has 14,742 characters in 725 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-33 <LAND_GENERATION>: 2 blocks, 0 `if`
>   8 base_terrain LEAVES
>   10-21 create_land
>   23-31 create_player_lands
> 34-105 <TERRAIN_GENERATION>: 7 blocks, 1 `if`
>   36-45 create_terrain PINE_FOREST
>   47-56 create_terrain BAMBOO
>   60-66 create_terrain MED_WATER
>   68-74 create_terrain MED_WATER
>   76-82 create_terrain DEEP_WATER
>   84-90 create_terrain DEEP_WATER
>   92-98 create_terrain WATER
>   98 #define STANDARD_RESOURCES
>   99-101 if TINY_MAP / SMALL_MAP
>   102 #define TEAM_RANDOM
> 106-699 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
> 700-725 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: MOSSYROAD = 39, PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 23 to 31:
> ```rms
> create_player_lands
> {
>   terrain_type GRASS2
>   land_percent 15
>   base_size 10
>   border_fuzziness 20
>   clumping_factor 20
> other_zone_avoidance_distance 8
> }
> ```
>
> Lines 47 to 56:
> ```rms
> create_terrain BAMBOO
> {
>   base_terrain LEAVES
>   land_percent 45
>   number_of_clumps 30
>   clumping_factor 15
>   spacing_to_other_terrain_types 6
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_player_lands`:** `land_percent` was 15 and is now 10. That is for all players together: with eight, each has an eighth of it.
- **`create_terrain BAMBOO`:** `number_of_clumps` was 30 and is now 10. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 23 to 31:
```rms
create_player_lands
{
  terrain_type GRASS2
  land_percent 10
  base_size 10
  border_fuzziness 20
  clumping_factor 20
other_zone_avoidance_distance 8
}
```

Instead of lines 47 to 56:
```rms
create_terrain BAMBOO
{
  base_terrain LEAVES
  land_percent 45
  number_of_clumps 10
  clumping_factor 15
  spacing_to_other_terrain_types 6
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 399

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 12 berry bushes here, not 9.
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
> Lines 270 to 280:
> ```rms
> create_object FORAGE
> {
>   number_of_objects          9
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    14
>   min_distance_group_placement  6
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 9 and is now 12. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 270 to 280:
```rms
create_object FORAGE
{
  number_of_objects          12
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    14
  min_distance_group_placement  6
}
```

---

### 400

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 30 percent of the map, not 20.
>
> The script has 16,690 characters in 799 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-32 <LAND_GENERATION>: 2 blocks, 0 `if`
>   8 base_terrain GRASS
>   10-17 create_player_lands
>   19-30 create_land
> 33-45 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 46-799 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 10 to 17:
> ```rms
> create_player_lands
> {
>   terrain_type  GRASS
>   land_percent                     20
>   base_size                        13
>   border_fuzziness                 15
>   clumping_factor                  15
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 20 and is now 30. That is for all players together: with eight, each has an eighth of it.

Instead of lines 10 to 17:
```rms
create_player_lands
{
  terrain_type  GRASS
  land_percent                     30
  base_size                        13
  border_fuzziness                 15
  clumping_factor                  15
}
```

---

### 401

> **They ask:** Every player should have 2 deer here, not 4. The hills should rise at most 3 steps, not 4.
>
> > *[Map of 5,372 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object DEER`:** `number_of_objects` was 4 and is now 2. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_elevation 4`:** the number behind `create_elevation` is the greatest height. It was 4 and is now 3.

**1.** This goes out:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 16
max_distance_to_players 20
}
```

and this comes in:

```rms
create_object DEER
{
number_of_objects 2
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 16
max_distance_to_players 20
}
```

**2.** This goes out:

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
create_elevation 3
{
base_terrain GRASS
number_of_clumps 10
number_of_tiles 1000
set_scale_by_groups
set_scale_by_size
}
```

All else stays as it was. I have read it, not played it.

---

### 402

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `NORTHERN_FOREST` should stand in 16 pieces, not 8.
>
> The script has 58,983 characters in 1,744 lines. What stands where:
> 1-101 before the first section: 0 blocks, 2 `if`
> 102-131 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 132-458 <LAND_GENERATION>: 3 blocks, 11 `if`
> 459-488 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 489-492 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 493-920 <TERRAIN_GENERATION>: 118 blocks, 0 `if`
>   ... more ...
>   659 create_terrain SPAWN_TERRAIN
>   660 create_terrain SPAWN_TERRAIN
>   662-669 create_terrain THAMES_BLEND_A
>   671-677 create_terrain THAMES_BLEND_B
>   679-686 create_terrain PLACEHOLDER_TERRAIN_C
>   688-694 create_terrain BEACH_GRAVEL
>   696 create_terrain WATER_SHALLOW
>   697 create_terrain WATER_SHALLOW
>   698 create_terrain WATER_SHALLOW
>   699 create_terrain WATER_SHALLOW
>   700 create_terrain WATER_SHALLOW
>   701 create_terrain WATER_SHALLOW
>   702 create_terrain WATER_SHALLOW
>   703 create_terrain WATER_SHALLOW
>   704 create_terrain WATER_SHALLOW
>   705 create_terrain WATER_SHALLOW
>   706 create_terrain WATER_SHALLOW
>   707 create_terrain WATER_SHALLOW
>   708 create_terrain WATER_SHALLOW
>   709 create_terrain WATER_SHALLOW
>   710 create_terrain WATER_SHALLOW
>   711 create_terrain WATER_SHALLOW
>   713-721 create_terrain WATER_MEDIUM
>   723-732 create_terrain NORTHERN_FOREST
>   734-743 create_terrain SPAWN_FOREST
>   745-751 create_terrain SOUTHERN_BLEND_A
>   753-759 create_terrain SOUTHERN_BLEND_B
>   761-767 create_terrain SOUTHERN_BLEND_C
>   769-775 create_terrain SOUTHERN_BLEND_D
>   777-783 create_terrain SOUTHERN_BLEND_E
>   785-791 create_terrain SOUTHERN_BLEND_F
>   793-799 create_terrain SOUTHERN_BLEND_G
>   801-807 create_terrain SOUTHERN_BLEND_H
>   809-815 create_terrain SOUTHERN_BLEND_I
>   817-823 create_terrain SOUTHERN_BLEND_J
>   825-832 create_terrain SPAWN_BLEND_A
>   834-842 create_terrain SPAWN_BLEND_B
>   844-851 create_terrain SPAWN_BLEND_C
>   853-860 create_terrain SPAWN_BLEND_D
>   862-869 create_terrain NORTHERN_BLEND_A
>   871-879 create_terrain NORTHERN_BLEND_B
>   881-888 create_terrain NORTHERN_BLEND_C
>   890-897 create_terrain NORTHERN_BLEND_D
>   899-908 create_terrain NORTHERN_FOUNDATION_A
>   910-919 create_terrain NORTHERN_FOUNDATION_B
> 921-937 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 938-1744 <OBJECTS_GENERATION>: 20 blocks, 4 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, RELIC_SPACING = 12, RELIC_DISTANCE = 0, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, HUNTABLE_SMALL_PLACEMENT_ID = 10205, HUNTABLE_SMALL_TIGHT_GROUPING, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 6, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 3, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 8000 (ROCK_A), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1045 (HUNTABLE_B), 1046 (HUNTABLE_B), 1050 (LUREABLE_B), 1060 (FURBEARER_B).
>
> Lines 723 to 732:
> ```rms
>   create_terrain NORTHERN_FOREST
>   {
>     base_terrain NORTHERN_TERRAIN
>     land_percent 2
>     number_of_clumps 8
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 2
>     terrain_mask 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 8 and is now 16. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 723 to 732:
```rms
  create_terrain NORTHERN_FOREST
  {
    base_terrain NORTHERN_TERRAIN
    land_percent 2
    number_of_clumps 16
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 2
    terrain_mask 2
  }
```

---

### 403

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 14 percent of the map, not 20.
>
> The script has 17,411 characters in 857 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-47 <LAND_GENERATION>: 2 blocks, 0 `if`
>   9 base_terrain PINE_FOREST
>   10-13 dice: FROZENALIGATOR, NORMALALIGATOR
>   15-32 create_land
>   34-45 create_player_lands
> 48-76 <TERRAIN_GENERATION>: 1 blocks, 1 `if`
> 77-836 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
> 837-857 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 34 to 45:
> ```rms
> create_player_lands
> {
>  terrain_type GRASS
> land_percent 20
> base_size 19
> left_border 3
> right_border 3
> top_border 3
> bottom_border 3
> border_fuzziness 1
> other_zone_avoidance_distance 30
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 20 and is now 14. That is for all players together: with eight, each has an eighth of it.

Instead of lines 34 to 45:
```rms
create_player_lands
{
 terrain_type GRASS
land_percent 14
base_size 19
left_border 3
right_border 3
top_border 3
bottom_border 3
border_fuzziness 1
other_zone_avoidance_distance 30
}
```

---

### 404

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `PINE_FOREST` from 6 to 9 percent.
>
> The script has 18,168 characters in 913 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-59 <LAND_GENERATION>: 4 blocks, 0 `if`
> 60-136 <TERRAIN_GENERATION>: 8 blocks, 0 `if`
>   62-68 create_terrain GRASS
>   70-76 create_terrain WATER
>   78-86 create_terrain FOREST
>   88-95 create_terrain GRASS3
>   97-105 create_terrain PINE_FOREST
>   107-114 create_terrain GRASS2
>   116-123 create_terrain DIRT3
>   125-133 create_terrain JUNGLE
>   133 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 137-913 <OBJECTS_GENERATION>: 24 blocks, 29 `if`
>
> Names that exist: PINE__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 97 to 105:
> ```rms
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS3
>   spacing_to_other_terrain_types 3
>   land_percent 6
>   number_of_clumps 120
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 6 and is now 9. It is a share of the whole map, divided among the clumps, and only ground of `GRASS3` can become wood.

Instead of lines 97 to 105:
```rms
create_terrain PINE_FOREST
{
  base_terrain GRASS3
  spacing_to_other_terrain_types 3
  land_percent 9
  number_of_clumps 120
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 405

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little land of their own.
>
> The script has 18,014 characters in 872 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-23 <LAND_GENERATION>: 1 blocks, 0 `if`
>   10 base_terrain SNOW
>   12-21 create_player_lands
> 24-69 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 70-91 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 92-115 <CLIFF_GENERATION>: 0 blocks, 2 `if`
> 116-872 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 12 to 21:
> ```rms
> create_player_lands
> {
>   terrain_type          SNOW
>   land_percent          25
>   base_size            9
>   other_zone_avoidance_distance  7
>   border_fuzziness        15
>   clumping_factor          15
>   set_zone_by_team
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 25 and is now 35. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

Instead of lines 12 to 21:
```rms
create_player_lands
{
  terrain_type          SNOW
  land_percent          35
  base_size            9
  other_zone_avoidance_distance  7
  border_fuzziness        15
  clumping_factor          15
  set_zone_by_team
}
```

---

### 406

> **They ask:** The gold should lie 15 to 19 tiles from the town.
>
> > *[Map of 5,827 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 11 to 15 tiles and is now 15 to 19. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object GOLD
{
number_of_objects 7
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 15
min_distance_group_placement 4
max_distance_to_other_zones 3
}
```

and this comes in:

```rms
create_object GOLD
{
number_of_objects 7
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 15
max_distance_to_players 19
min_distance_group_placement 4
max_distance_to_other_zones 3
}
```

All else stays as it was. I have read it, not played it.

---

### 407

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 58 percent of the map, not 45.
>
> The script has 17,922 characters in 858 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-19 <LAND_GENERATION>: 1 blocks, 0 `if`
>   8 base_terrain GRASS
>   9-18 create_player_lands
> 20-70 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 71-74 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 75-858 <OBJECTS_GENERATION>: 28 blocks, 28 `if`
>
> Names that exist: JUNGLE__, PALM__, PINE__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD.
>
> Lines 9 to 18:
> ```rms
> create_player_lands
> {
>       terrain_type GRASS3
>       land_percent 45
>   base_size 14
>   border_fuzziness 10
>       clumping_factor 10
>   set_zone_by_team
>   other_zone_avoidance_distance 25
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 45 and is now 58. That is for all players together: with eight, each has an eighth of it.

Instead of lines 9 to 18:
```rms
create_player_lands
{
      terrain_type GRASS3
      land_percent 58
  base_size 14
  border_fuzziness 10
      clumping_factor 10
  set_zone_by_team
  other_zone_avoidance_distance 25
}
```

---

### 408

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `JUNGLE` should stand in 12 pieces, not 24.
>
> The script has 14,656 characters in 709 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-19 <LAND_GENERATION>: 1 blocks, 0 `if`
> 20-21 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 22-55 <TERRAIN_GENERATION>: 3 blocks, 1 `if`
>   23-30 create_terrain BEACH
>   31-39 create_terrain JUNGLE
>   40-48 create_terrain WATER
>   48 #define STANDARD_RESOURCES
>   49-51 if TINY_MAP / SMALL_MAP
>   52 #define TEAM_RANDOM
> 56-709 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: JUNGLE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 31 to 39:
> ```rms
> create_terrain JUNGLE
> {
>   base_terrain GRASS
>   land_percent 12
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 24 and is now 12. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 31 to 39:
```rms
create_terrain JUNGLE
{
  base_terrain GRASS
  land_percent 12
  number_of_clumps 12
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

---

### 409

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 7 stone piles here, not 5. More relics, please.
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
> Lines 225 to 236:
> ```rms
> create_object STONE
> {
> number_of_objects 5
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 14
> max_distance_to_players 19
> min_distance_group_placement 9
> max_distance_to_other_zones 7
> }
> ```
>
> Lines 238 to 248:
> ```rms
> create_object RELIC
> {
> number_of_objects 1
> number_of_groups 10
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> min_distance_group_placement 2
> temp_min_distance_group_placement 10
> terrain_to_place_on SNOW
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object STONE`:** `number_of_objects` was 5 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object RELIC`:** `number_of_groups` was 10 and is now 11. The number is my choice; change it as you like.

Instead of lines 225 to 236:
```rms
create_object STONE
{
number_of_objects 7
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 19
min_distance_group_placement 9
max_distance_to_other_zones 7
}
```

Instead of lines 238 to 248:
```rms
create_object RELIC
{
number_of_objects 1
number_of_groups 11
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
min_distance_group_placement 2
temp_min_distance_group_placement 10
terrain_to_place_on SNOW
}
```

---

### 410

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `FOREST` 15 tiles away from the middle of the towns.
>
> The script has 30,736 characters in 1,544 lines. What stands where:
> 1-17 before the first section: 0 blocks, 2 `if`
> 18-79 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 80-1058 <LAND_GENERATION>: 38 blocks, 2 `if`
> 1059-1080 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1081-1155 <TERRAIN_GENERATION>: 9 blocks, 0 `if`
>     1084-1088 create_terrain WATER
>     1090-1096 create_terrain FOREST
>     1098-1105 create_terrain DIRT2
>     1109-1115 create_terrain MED_WATER
>     1116-1122 create_terrain MED_WATER
>     1123-1129 create_terrain DEEP_WATER
>     1130-1137 create_terrain DEEP_WATER
>     1138-1145 create_terrain MED_WATER
>     1146-1153 create_terrain WATER
> 1156-1198 <CONNECTION_GENERATION>: 0 blocks, 2 `if`
> 1199-1544 <OBJECTS_GENERATION>: 24 blocks, 5 `if`
>
> Names that exist: ROCK_KOTH = 40, REED_TREE = 1350, FLAT_BOAT = 438, ICE_PATCH = 728, OUTLAW = 158, PERCH_FISH = 53, JUNK_SHIP = 15, SEA_TOWER = 785, DLC_WETBEACH = 107, NO_CENTER, 2v2v2v2, 4v4, 2v2v2, 3v3, 12%_H, 12%_G.
>
> Lines 1090 to 1096:
> ```rms
> create_terrain FOREST
> {
>   base_terrain DIRT2
>   land_percent 100
>   number_of_clumps 25
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 1090 to 1096:
```rms
create_terrain FOREST
{
  base_terrain DIRT2
  land_percent 100
  number_of_clumps 25
  set_scale_by_groups
  set_avoid_player_start_areas 15
}
```

---

### 411

> **They ask:** The hills should rise at most 5 steps, not 3.
>
> > *[Map of 10,958 characters, whole in the lesson itself.]*

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 3 and is now 5. Hills on little ground cannot rise so high, so a few stay lower.

This goes out:

```rms
create_elevation        3
{
  base_terrain       LEAVES
  number_of_clumps     10
  number_of_tiles     600
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation        5
{
  base_terrain       LEAVES
  number_of_clumps     10
  number_of_tiles     600
  set_scale_by_groups
}
```

All else stays as it was. I have read it, not played it.

---

### 412

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The berry bushes should lie 18 to 20 tiles from the town.
>
> The script has 35,938 characters in 1,507 lines. What stands where:
> 2-34 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 35-848 <LAND_GENERATION>: 11 blocks, 0 `if`
> 849-955 <TERRAIN_GENERATION>: 9 blocks, 1 `if`
> 956-1490 <OBJECTS_GENERATION>: 24 blocks, 17 `if`
>   ... more ...
>   1045-1051 create_object SNAPPER
>   1052-1069 dice: 2 chances
>   1071-1077 create_object SHORE_FISH
>   1078-1083 create_object RELIC
>   1084-1087 dice: AMERICANSTYLE, EUROPEANSTYLE
>   1089-1097 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   1099-1101 if SPLITNOMAD / STANDARD_RESOURCES
>   1103-1118 if DEATH_MATCH / else
>   1120-1122 if SPLITNOMAD / STANDARD_RESOURCES
>   1124 set_loose_grouping
>   1125 set_gaia_object_only
>   1126 set_place_for_every_player
>   1127 min_distance_to_players 10
>   1128 max_distance_to_players 22
>   1129 }
>   1130-1153 if DEATH_MATCH / else
>   1155-1157 if SPLITNOMAD / STANDARD_RESOURCES
>   1159-1173 if DEATH_MATCH / else
>   1175-1177 if SPLITNOMAD / STANDARD_RESOURCES
>   1179-1193 if DEATH_MATCH / else
>   1195-1197 if SPLITNOMAD / STANDARD_RESOURCES
>   1199-1211 if DEATH_MATCH / else
>   1213-1215 if SPLITNOMAD / STANDARD_RESOURCES
>   1217-1222 create_object SCOUT for every player
>   1224-1233 create_object SHEEP for every player
>   1235-1244 create_object SHEEP for every player
>   1246-1255 create_object SHEEP for every player
>   1256-1265 create_object DEER for every player
>   1267-1276 create_object BOAR for every player
>   1278-1287 create_object BOAR for every player
>   1288-1300 if LARGE_MAP: FORAGE
>   1302-1314 if HUGE_MAP: FORAGE
>   1316-1328 if GIGANTIC_MAP: FORAGE
>   1332-1338 create_object SHORE_FISH
>   1339-1375 if FULL_WATER / TOP_BOTTOM_WATER / LEFT_RIGHT_WATER / else: TUNA
>   1377-1388 create_object GOLD for every player
>   1390-1401 create_object GOLD for every player
>   1403-1414 create_object GOLD for every player
>   1416-1427 create_object STONE for every player
>   1429-1440 create_object STONE for every player
>   1442-1453 create_object FORAGE for every player
>   1456 #define JUNGLE__
>   1458-1467 create_object JUNGLETREE
>   1470-1478 create_object JUNGLE_TREE for every player
>   1479-1487 create_object JUNGLE_TREE for every player
> 1491-1507 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: JUNGLE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 1442 to 1453:
> ```rms
>   create_object FORAGE
>   {
>     number_of_objects            9
>     group_placement_radius          3
>     set_tight_grouping
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players          12
>     max_distance_to_players          14
>     min_distance_group_placement      4
>     max_distance_to_other_zones        3
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 12 to 14 tiles and is now 18 to 20. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 1442 to 1453:
```rms
  create_object FORAGE
  {
    number_of_objects            9
    group_placement_radius          3
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players          18
    max_distance_to_players          20
    min_distance_group_placement      4
    max_distance_to_other_zones        3
  }
```

---

### 413

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A few more berry bushes for every player. Bring the deer farther from the towns. Change the snappers from 170 to 340.
>
> The script has 11,384 characters in 642 lines. What stands where:
> 1-8 before the first section: 0 blocks, 0 `if`
> 9-15 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 16-94 <LAND_GENERATION>: 3 blocks, 1 `if`
> 95-338 <TERRAIN_GENERATION>: 2 blocks, 28 `if`
> 339-641 <OBJECTS_GENERATION>: 25 blocks, 1 `if`
>   341-347 create_object TOWN_CENTER for every player
>   349-354 create_object VILLAGER for every player
>   356-362 create_object SCOUT for every player
>   364-369 create_object RELIC
>   372-379 if REGICIDE: KING
>   381-392 create_object FORAGE for every player
>   394-401 create_object BOAR for every player
>   403-411 create_object BOAR for every player
>   413-428 create_object STONE for every player
>   432-443 create_object GOLD for every player
>   447-458 create_object GOLD for every player
>   460-474 create_object STONE for every player
>   476-485 create_object SHEEP for every player
>   487-501 create_object SHEEP for every player
>   503-514 create_object DEER for every player
>   516-524 create_object OAKTREE for every player
>   525-533 create_object PINETREE for every player
>   535-543 create_object WOLF for every player
>   545-555 create_object WOLF
>   559-573 create_object GOLD
>   575-589 create_object STONE
>   591-603 create_object OAKTREE
>   605-611 create_object PINETREE
>   614-618 create_object HAWK
>   622-629 create_object SNAPPER
>   631-637 create_object SHORE_FISH
> 642-642 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
>
> Lines 381 to 392:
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
>   min_distance_group_placement  6
>   max_distance_to_other_zones  10
> }
> ```
>
> Lines 503 to 514:
> ```rms
> create_object DEER
> {
>   number_of_objects        4
>   group_placement_radius      3
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      18
>   max_distance_to_players      24
>   min_distance_group_placement  9
>   max_distance_to_other_zones  10
> }
> ```
>
> Lines 622 to 629:
> ```rms
> create_object SNAPPER
> {
>   number_of_objects                   170
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
>   min_distance_group_placement  10
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object FORAGE`:** `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.
- **`create_object DEER`:** the ring was 18 to 24 tiles and is now 21 to 27. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.
- **`create_object SNAPPER`:** `number_of_objects` was 170 and is now 340. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 381 to 392:
```rms
create_object FORAGE
{
  number_of_objects        9
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      10
  max_distance_to_players      12
  min_distance_group_placement  6
  max_distance_to_other_zones  10
}
```

Instead of lines 503 to 514:
```rms
create_object DEER
{
  number_of_objects        4
  group_placement_radius      3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      21
  max_distance_to_players      27
  min_distance_group_placement  9
  max_distance_to_other_zones  10
}
```

Instead of lines 622 to 629:
```rms
create_object SNAPPER
{
  number_of_objects                   340
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones         4
  min_distance_group_placement  10
}
```

---

### 414

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Each pile of this stone should hold 300 more.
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
> Lines 349 to 359:
> ```rms
> create_object STONE
> {
>   number_of_objects        4
>   group_placement_radius      2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      6
>   max_distance_to_players      11
> min_distance_group_placement  2
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `resource_delta 300` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

Instead of lines 349 to 359:
```rms
create_object STONE
{
  number_of_objects        4
  group_placement_radius      2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      6
  max_distance_to_players      11
min_distance_group_placement  2
resource_delta 300
}
```

---

### 415

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills should rise at most 3 steps, not 5.
>
> The script has 18,811 characters in 691 lines. What stands where:
> 1-13 before the first section: 0 blocks, 0 `if`
> 14-20 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 21-75 <LAND_GENERATION>: 6 blocks, 0 `if`
> 76-86 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   78-84 create_elevation 5
> 87-270 <TERRAIN_GENERATION>: 54 blocks, 0 `if`
> 271-691 <OBJECTS_GENERATION>: 24 blocks, 3 `if`
>
> Names that exist: PLACEHOLDER_2 = 69, PLACEHOLDER_1 = 68, FALCON = 1056, WET_GRAVEL = 81, MUD = 76, UNDERBRUSH_LEAVES = 71, GRAVEL = 70.
>
> Actor areas that are taken: 11 (DLC_ORANGEBUSH), 12 (GOLD), 6 (DLC_GOAT).
>
> Lines 78 to 84:
> ```rms
> create_elevation 5 {
>   base_terrain WET_GRAVEL
>   number_of_tiles 9320
>   set_scale_by_size
>   number_of_clumps 9320
>   enable_balanced_elevation
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 5 and is now 3.

Instead of lines 78 to 84:
```rms
create_elevation 3 {
  base_terrain WET_GRAVEL
  number_of_tiles 9320
  set_scale_by_size
  number_of_clumps 9320
  enable_balanced_elevation
}
```

---

### 416

> **They ask:** Keep the relics 30 tiles apart.
>
> > *[Map of 7,234 characters, whole in the lesson itself.]*

**Vitruvius:** `temp_min_distance_group_placement` was 20 and is now 30. It keeps the relics apart from each other, and troubles nothing that is placed later.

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
number_of_objects 5
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 30
}
```

All else stays as it was. I have read it, not played it.

---

### 417

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `SLOPE_FOREST` 15 tiles away from the middle of the towns.
>
> The script has 567,889 characters in 23,551 lines. What stands where:
> 1-1908 before the first section: 0 blocks, 75 `if`
> 1909-2227 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2228-17637 <LAND_GENERATION>: 426 blocks, 12 `if`
> 17638-17639 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 17640-19726 <TERRAIN_GENERATION>: 193 blocks, 13 `if`
>   ... more ...
>       19357-19362 create_terrain SPAWN_TERRAIN
>       19364-19369 create_terrain SPAWN_TERRAIN
>       19371-19376 create_terrain SPAWN_TERRAIN
>       19378-19383 create_terrain SPAWN_TERRAIN
>       19385-19390 create_terrain SPAWN_TERRAIN
>       19392-19397 create_terrain SPAWN_TERRAIN
>       19399-19404 create_terrain SPAWN_TERRAIN
>       19406-19411 create_terrain SPAWN_TERRAIN
>       19413-19418 create_terrain SPAWN_TERRAIN
>       19420-19425 create_terrain SPAWN_TERRAIN
>       19427-19432 create_terrain SPAWN_TERRAIN
>       19434-19439 create_terrain SPAWN_TERRAIN
>       19441-19446 create_terrain SPAWN_TERRAIN
>       19448-19453 create_terrain SPAWN_TERRAIN
>       19455-19460 create_terrain SPAWN_TERRAIN
>       19462-19467 create_terrain SPAWN_TERRAIN
>       19469-19474 create_terrain SPAWN_TERRAIN
>       19476-19481 create_terrain SPAWN_TERRAIN
>       19483-19488 create_terrain SPAWN_TERRAIN
>       19490-19495 create_terrain SPAWN_TERRAIN
>       19497-19502 create_terrain SPAWN_TERRAIN
>       19504-19509 create_terrain SPAWN_TERRAIN
>       19511-19516 create_terrain SPAWN_TERRAIN
>       19518-19523 create_terrain SPAWN_TERRAIN
>       19525-19530 create_terrain SPAWN_TERRAIN
>       19532-19537 create_terrain SPAWN_TERRAIN
>       19539-19544 create_terrain SPAWN_TERRAIN
>       19546-19551 create_terrain SPAWN_TERRAIN
>       19553-19558 create_terrain SPAWN_TERRAIN
>       19560-19565 create_terrain SPAWN_TERRAIN
>       19567-19572 create_terrain SPAWN_TERRAIN
>       19574-19579 create_terrain SPAWN_TERRAIN
>       19581-19586 create_terrain SPAWN_TERRAIN
>     19587 endif of DEBUG_MODE
>   19588 endif of SECURE_FOREST
>   19590-19644 if COLLAPSE: SNOW_STRONG, SNOW, SNOW_LIGHT
>   19646-19652 create_terrain BASE_FOREST_VARIATION
>   19654-19662 create_terrain SLOPE_FOREST
>   19664-19671 create_terrain BASE_BLEND_A
>   19673-19680 create_terrain BASE_BLEND_B
>   19682-19689 create_terrain BASE_BLEND_C
>   19691-19698 create_terrain CONNECTION_TERRAIN
>   19700-19707 create_terrain SNOW_LIGHT
>   19709-19716 create_terrain SNOW_LIGHT
>   19718-19725 create_terrain SNOW_LIGHT
> 19727-23551 <OBJECTS_GENERATION>: 125 blocks, 55 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D, SYMBIOSIS_C.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_WATER_ON), 501 (PH_WATER_ON), 101 (RELIC).
>
> Lines 19654 to 19662:
> ```rms
>   create_terrain SLOPE_FOREST
>   {
>     base_terrain SLOPE_TERRAIN
>     number_of_tiles 64
>     number_of_clumps 16
>     clumping_factor 80
>     set_scale_by_groups
>     height_limits 2 4
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 19654 to 19662:
```rms
  create_terrain SLOPE_FOREST
  {
    base_terrain SLOPE_TERRAIN
    number_of_tiles 64
    number_of_clumps 16
    clumping_factor 80
    set_scale_by_groups
    height_limits 2 4
    set_avoid_player_start_areas 15
  }
```

---

### 418

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too much land of their own.
>
> The script has 21,845 characters in 1,092 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-307 <LAND_GENERATION>: 24 blocks, 0 `if`
>   8 base_terrain GRASS
>   10-19 create_player_lands
>   20-30 create_land
>   31-41 create_land
>   42-52 create_land
>   53-63 create_land
>   64-76 create_land
>   77-89 create_land
>   90-102 create_land
>   103-115 create_land
>   116-128 create_land
>   129-141 create_land
>   142-154 create_land
>   155-167 create_land
>   168-180 create_land
>   181-191 create_land
>   192-202 create_land
>   203-215 create_land
>   216-228 create_land
>   229-241 create_land
>   242-254 create_land
>   255-267 create_land
>   268-280 create_land
>   281-293 create_land
>   294-306 create_land
> 308-339 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 340-1092 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: JUNGLE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 10 to 19:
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

**Vitruvius:** `land_percent` was 25 and is now 18. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

Instead of lines 10 to 19:
```rms
create_player_lands
{
     terrain_type GRASS
     land_percent 18
     base_size 15
     border_fuzziness 20
     clumping_factor 20
     set_zone_by_team
     other_zone_avoidance_distance 0
}
```

---

[Next page](tune_v1_20.md)
