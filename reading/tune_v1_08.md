# For the next class: small wishes about a real map, number by number, page 8 of 30

### 149

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 18 to 29 tiles from the town. Change the dorados from 4 to 2. The water has too many snappers.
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
> Lines 854 to 861:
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
> Lines 870 to 877:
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

**Vitruvius:** - **`create_object DEER`:** the ring was 14 to 25 tiles and is now 18 to 29. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object DORADO`:** `number_of_objects` was 4 and is now 2. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.
- **`create_object SNAPPER`:** `number_of_objects` was 4 and is now 2. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

Instead of lines 538 to 547:
```rms
create_object DEER
{
  number_of_objects 4
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 29
}
```

Instead of lines 854 to 861:
```rms
create_object DORADO
{
  number_of_objects 2
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     min_distance_group_placement 4
}
```

Instead of lines 870 to 877:
```rms
create_object SNAPPER
{
  number_of_objects 2
  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     min_distance_group_placement 4
}
```

---

### 150

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A few more berry bushes for every player. Bring the gold nearer to the towns. The stone should lie 17 to 21 tiles from the town.
>
> The script has 5,216 characters in 326 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-80 <LAND_GENERATION>: 1 blocks, 1 `if`
> 81-111 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 112-326 <OBJECTS_GENERATION>: 18 blocks, 1 `if`
>   114-120 create_object TOWN_CENTER for every player
>   122-127 create_object VILLAGER for every player
>   129-135 create_object SCOUT for every player
>   137-145 create_object PINETREE for every player
>   147-155 create_object PINETREE for every player
>   157-181 if REGICIDE: VILLAGER, KING, CASTLE
>   183-191 create_object SHEEP for every player
>   193-202 create_object SHEEP for every player
>   204-213 create_object DEER for every player
>   215-222 create_object BOAR for every player
>   224-231 create_object BOAR for every player
>   233-239 create_object RELIC
>   241-248 create_object SHORE_FISH
>   250-258 create_object SALMON
>   260-272 create_object FORAGE for every player
>   274-286 create_object GOLD for every player
>   288-300 create_object STONE for every player
>   302-313 create_object GOLD
>   315-326 create_object STONE
>
> Names that exist: LEFTRIGHT, TOPBOTTOM.
>
> Lines 260 to 272:
> ```rms
> create_object FORAGE
> {
> number_of_objects 5
> number_of_groups 1
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 10
> max_distance_to_players 12
> min_distance_group_placement 6
> max_distance_to_other_zones 4
> }
> ```
>
> Lines 274 to 286:
> ```rms
> create_object GOLD
> {
> number_of_objects 7
> number_of_groups 2
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 12
> max_distance_to_players 16
> min_distance_group_placement 8
> max_distance_to_other_zones 5
> }
> ```
>
> Lines 288 to 300:
> ```rms
> create_object STONE
> {
> number_of_objects 5
> number_of_groups 2
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 14
> max_distance_to_players 18
> min_distance_group_placement 8
> max_distance_to_other_zones 5
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object FORAGE`:** `number_of_objects` was 5 and is now 8. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.
- **`create_object GOLD`:** the ring was 12 to 16 tiles and is now 9 to 13. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.
- **`create_object STONE`:** the ring was 14 to 18 tiles and is now 17 to 21. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 260 to 272:
```rms
create_object FORAGE
{
number_of_objects 8
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 6
max_distance_to_other_zones 4
}
```

Instead of lines 274 to 286:
```rms
create_object GOLD
{
number_of_objects 7
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 9
max_distance_to_players 13
min_distance_group_placement 8
max_distance_to_other_zones 5
}
```

Instead of lines 288 to 300:
```rms
create_object STONE
{
number_of_objects 5
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 17
max_distance_to_players 21
min_distance_group_placement 8
max_distance_to_other_zones 5
}
```

---

### 151

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want fewer but larger woods. Look at `SLOPE_FOREST`.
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

**Vitruvius:** `number_of_clumps` was 16 and is now 5. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 19654 to 19662:
```rms
  create_terrain SLOPE_FOREST
  {
    base_terrain SLOPE_TERRAIN
    number_of_tiles 64
    number_of_clumps 5
    clumping_factor 80
    set_scale_by_groups
    height_limits 2 4
  }
```

---

### 152

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 5 berry bushes here, not 7.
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

**Vitruvius:** `number_of_objects` was 7 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 609 to 618:
```rms
create_object FORAGE
{
  number_of_objects 5
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

---

### 153

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the deer nearer to the towns.
>
> The script has 7,641 characters in 431 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-9 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 10-42 <LAND_GENERATION>: 2 blocks, 0 `if`
> 43-95 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 96-114 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 115-431 <OBJECTS_GENERATION>: 16 blocks, 2 `if`
>   116-122 create_object TOWN_CENTER for every player
>   124-129 create_object VILLAGER for every player
>   131-137 create_object SCOUT for every player
>   138-160 if REGICIDE: VILLAGER, KING, CASTLE
>   162-167 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, WHAT_IS_THAT
>   169-218 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   220-224 dice: RELICCOOL, RELICFEW, RELICBAD
>   226-256 create_object RELIC
>   260-269 create_object SHEEP for every player
>   271-280 create_object SHEEP for every player
>   282-291 create_object SHEEP for every player
>   293-302 create_object DEER for every player
>   304-313 create_object BOAR for every player
>   315-325 create_object GOLD
>   327-337 create_object STONE
>   339-347 create_object PINETREE for every player
>   349-357 create_object PINETREE for every player
>   358-361 dice: CAPTAINFINBAD, CAPTAINFINOUCH
>   363-375 create_object DORADO
>   376-388 create_object TUNA
>   389-401 create_object SNAPPER
>   402-431 dice: 2 chances
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, RELICBAD, RELICFEW, RELICCOOL, STORMY_DOG = 862, WHAT_IS_THAT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, SEIZE_THE_HUMP.
>
> Lines 293 to 302:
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

**Vitruvius:** The ring was 12 to 16 tiles and is now 9 to 13. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 293 to 302:
```rms
create_object DEER
{
  number_of_objects 3
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
}
```

---

### 154

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too much land of their own.
>
> The script has 18,004 characters in 874 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-16 <LAND_GENERATION>: 1 blocks, 0 `if`
>   8 base_terrain DIRT
>   9-15 create_player_lands
> 17-27 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 28-43 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 44-874 <OBJECTS_GENERATION>: 32 blocks, 28 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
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

**Vitruvius:** `land_percent` was 30 and is now 21. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

Instead of lines 9 to 15:
```rms
create_player_lands
{
 terrain_type DIRT
 land_percent 21
 base_size 13
 border_fuzziness 10
}
```

---

### 155

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want many small woods instead of a few large ones. Look at `JUNGLE`. The berry bushes should lie 14 to 16 tiles from the town.
>
> The script has 14,172 characters in 711 lines. What stands where:
> 2-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-128 <LAND_GENERATION>: 9 blocks, 0 `if`
> 129-131 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 132-179 <TERRAIN_GENERATION>: 4 blocks, 1 `if`
>   134-142 create_terrain GRASS2
>   144-152 create_terrain GRASS2
>   154-162 create_terrain JUNGLE
>   164-172 create_terrain PALM_DESERT
>   172 #define STANDARD_RESOURCES
>   173-175 if TINY_MAP / SMALL_MAP
>   176 #define TEAM_RANDOM
> 180-711 <OBJECTS_GENERATION>: 28 blocks, 13 `if`
>   180 #define TCMODE
>   181-187 create_object TOWN_CENTER for every player
>   187 #define INGENTING #define NORMALVILLS
>   188-193 create_object VILLAGER for every player
>   194-213 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   214 #define NIC
>   215-219 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   220 #define HOVINKO
>   221-226 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   228 #const STORMY_DOG 862
>   229-253 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   255-261 create_object DORADO
>   262-268 create_object TUNA
>   269-275 create_object SNAPPER
>   276-293 dice: 2 chances
>   295-301 create_object SHORE_FISH
>   302-307 create_object RELIC
>   308-311 dice: AMERICANSTYLE, EUROPEANSTYLE
>   313-321 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   323-325 if SPLITNOMAD / STANDARD_RESOURCES
>   327-342 if DEATH_MATCH / else
>   344-346 if SPLITNOMAD / STANDARD_RESOURCES
>   348-371 if DEATH_MATCH / else
>   373-375 if SPLITNOMAD / STANDARD_RESOURCES
>   377-391 if DEATH_MATCH / else
>   393-395 if SPLITNOMAD / STANDARD_RESOURCES
>   397-411 if DEATH_MATCH / else
>   413-415 if SPLITNOMAD / STANDARD_RESOURCES
>   417-429 if DEATH_MATCH / else
>   431-433 if SPLITNOMAD / STANDARD_RESOURCES
>   435-440 create_object SCOUT for every player
>   444-454 create_object GOLD
>   456-466 create_object STONE
>   468-496 create_object GOLD
>   498-521 create_object STONE
>   523-533 create_object FORAGE for every player
>   535-542 create_object BOAR for every player
>   544-552 create_object BOAR for every player
>   554-564 create_object STONE for every player
>   566-576 create_object GOLD for every player
>   578-588 create_object STONE for every player
>   590-600 create_object GOLD for every player
>   603-611 create_object SHEEP for every player
>   613-622 create_object SHEEP for every player
>   624-634 create_object DEER for every player
>   ... more ...
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 154 to 162:
> ```rms
> create_terrain JUNGLE
> {
>      base_terrain GRASS2
>      spacing_to_other_terrain_types 3
>      land_percent 7
>      number_of_clumps 24
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
> ```
>
> Lines 523 to 533:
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
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_terrain JUNGLE`:** `number_of_clumps` was 24 and is now 48. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.
- **`create_object FORAGE`:** the ring was 10 to 12 tiles and is now 14 to 16. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 154 to 162:
```rms
create_terrain JUNGLE
{
     base_terrain GRASS2
     spacing_to_other_terrain_types 3
     land_percent 7
     number_of_clumps 48
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

Instead of lines 523 to 533:
```rms
create_object FORAGE
{
  number_of_objects        6
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      14
  max_distance_to_players      16
  min_distance_group_placement  6
}
```

---

### 156

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills are too high. Each pile of this gold should hold 100 more.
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

**Vitruvius:** - **`create_elevation 7`:** the number behind `create_elevation` is the greatest height. It was 7 and is now 3. The number is my choice; change it as you like.
- **`create_object GOLD`:** `resource_delta 100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

Instead of lines 46 to 53:
```rms
create_elevation 3
{
  base_terrain GRASS3
  number_of_clumps 14
  number_of_tiles 2000
  set_scale_by_groups
  set_scale_by_size
}
```

Instead of lines 607 to 618:
```rms
create_object GOLD
{
  number_of_objects          5
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    8
  max_distance_to_players    11
  min_distance_group_placement  7
  max_distance_to_other_zones  7
  resource_delta 100
}
```

---

### 157

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The relics lie in a heap. Scatter them.
>
> The script has 18,989 characters in 857 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-148 <LAND_GENERATION>: 2 blocks, 3 `if`
> 149-190 <TERRAIN_GENERATION>: 0 blocks, 1 `if`
> 191-837 <OBJECTS_GENERATION>: 30 blocks, 16 `if`
>   191 #define TCMODE
>   192-198 create_object TOWN_CENTER for every player
>   198 #define INGENTING #define NORMALVILLS
>   199-204 create_object VILLAGER for every player
>   205-224 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   225 #define NIC
>   226-230 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   231 #define HOVINKO
>   232-237 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   239 #const STORMY_DOG 862
>   240-264 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   266-272 create_object DORADO
>   273-279 create_object TUNA
>   280-286 create_object SNAPPER
>   287-304 dice: 2 chances
>   306-312 create_object SHORE_FISH
>   313-319 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   321-339 create_object DORADO
>   340-358 create_object TUNA
>   359-377 create_object SNAPPER
>   378-419 dice: 2 chances
>   421-427 create_object SHORE_FISH
>   428-433 create_object RELIC
>   434-437 dice: AMERICANSTYLE, EUROPEANSTYLE
>   439-447 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   449-451 if SPLITNOMAD / STANDARD_RESOURCES
>   453-468 if DEATH_MATCH / else
>   470-472 if SPLITNOMAD / STANDARD_RESOURCES
>   474-497 if DEATH_MATCH / else
>   499-501 if SPLITNOMAD / STANDARD_RESOURCES
>   503-517 if DEATH_MATCH / else
>   519-521 if SPLITNOMAD / STANDARD_RESOURCES
>   523-537 if DEATH_MATCH / else
>   539-541 if SPLITNOMAD / STANDARD_RESOURCES
>   543-555 if DEATH_MATCH / else
>   557-559 if SPLITNOMAD / STANDARD_RESOURCES
>   561-566 create_object SCOUT for every player
>   569-579 create_object FORAGE for every player
>   580-592 if LARGE_MAP: FORAGE
>   594-606 if HUGE_MAP: FORAGE
>   608-620 if GIGANTIC_MAP: FORAGE
>   625-635 create_object GOLD
>   637-647 create_object STONE
>   649-659 create_object GOLD
>   661-671 create_object GOLD
>   ... more ...
> 838-857 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 428 to 433:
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

**Vitruvius:** `temp_min_distance_group_placement` was 20 and is now 26. It keeps the relics apart from each other, and troubles nothing that is placed later. The number is my choice; change it as you like.

Instead of lines 428 to 433:
```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     25
   temp_min_distance_group_placement 26
}
```

---

### 158

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want 3 to 5 cliffs.
>
> The script has 22,888 characters in 1,063 lines. What stands where:
> 2-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-70 <LAND_GENERATION>: 2 blocks, 1 `if`
> 71-192 <TERRAIN_GENERATION>: 0 blocks, 4 `if`
> 193-212 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 213-223 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>   215 min_number_of_cliffs 5
>   216 max_number_of_cliffs 8
>   217 min_length_of_cliff 4
>   218 max_length_of_cliff 10
>   219 cliff_curliness 10
>   220 min_distance_cliffs 3 #define STANDARD_RESOURCES #define TEA
> 224-1025 <OBJECTS_GENERATION>: 35 blocks, 29 `if`
> 1026-1063 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Lines 215 to 216:
> ```rms
> min_number_of_cliffs 5
> max_number_of_cliffs 8
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Now there are 3 to 5. The second number is 6 on purpose: **the greatest number is never reached**, so one writes one more than one wants. Cliffs do not grow with the map.

Instead of lines 215 to 216:
```rms
min_number_of_cliffs 3
max_number_of_cliffs 6
```

---

### 159

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The deer should lie 16 to 20 tiles from the town.
>
> The script has 8,492 characters in 465 lines. What stands where:
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-12 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 13-60 <LAND_GENERATION>: 1 blocks, 1 `if`
> 61-125 <TERRAIN_GENERATION>: 4 blocks, 1 `if`
> 126-447 <OBJECTS_GENERATION>: 17 blocks, 1 `if`
>   127-133 create_object TOWN_CENTER for every player
>   135-140 create_object VILLAGER for every player
>   142-148 create_object SCOUT for every player
>   149-153 dice: RELICCOOL, RELICFEW, RELICBAD
>   155-185 create_object RELIC
>   186-190 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE
>   192-235 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE: HAWK, MACAW
>   237-241 dice: CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   243-257 create_object DORADO
>   258-272 create_object TUNA
>   273-287 create_object SNAPPER
>   288-321 dice: 2 chances
>   323-329 create_object SHORE_FISH
>   333-342 create_object SHEEP for every player
>   344-353 create_object SHEEP for every player
>   355-364 create_object SHEEP for every player
>   366-375 create_object DEER for every player
>   377-386 create_object BOAR for every player
>   388-398 create_object GOLD
>   400-410 create_object STONE
>   412-420 create_object PINETREE for every player
>   422-430 create_object PINETREE for every player
>   431-444 dice: 1 chances
> 448-465 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, SY_SEIZE_THE_HUMP.
>
> Lines 366 to 375:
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

**Vitruvius:** The ring was 12 to 16 tiles and is now 16 to 20. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 366 to 375:
```rms
create_object DEER
{
  number_of_objects 3
  number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 20
}
```

---

### 160

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little land of their own. Sometimes `PALM_DESERT` grows right beside my Town Center. Stop that.
>
> The script has 16,928 characters in 838 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-25 <LAND_GENERATION>: 1 blocks, 0 `if`
>   9 base_terrain WATER
>   11-23 create_player_lands
> 26-87 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
>   28-36 create_terrain PINE_FOREST
>   38-44 create_terrain SHALLOW
>   46-52 create_terrain BEACH
>   54-60 create_terrain BEACH
>   62-68 create_terrain DESERT
>   70-76 create_terrain PALM_DESERT
>   78-84 create_terrain WATER
>   84 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 88-838 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 11 to 23:
> ```rms
>   create_player_lands
>   {
>     terrain_type GRASS
>     land_percent 27
>     base_size 14
>     border_fuzziness 15
>     clumping_factor 15
>     other_zone_avoidance_distance 9
>     left_border 8
>     right_border 8
>     top_border 8
>     bottom_border 8
>   }
> ```
>
> Lines 70 to 76:
> ```rms
> create_terrain PALM_DESERT
> {
> base_terrain DESERT
> number_of_clumps 35
> spacing_to_other_terrain_types 3
> land_percent 6
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_player_lands`:** `land_percent` was 27 and is now 35. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.
- **`create_terrain PALM_DESERT`:** `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition. The number is my choice; change it as you like.

Instead of lines 11 to 23:
```rms
  create_player_lands
  {
    terrain_type GRASS
    land_percent 35
    base_size 14
    border_fuzziness 15
    clumping_factor 15
    other_zone_avoidance_distance 9
    left_border 8
    right_border 8
    top_border 8
    bottom_border 8
  }
```

Instead of lines 70 to 76:
```rms
create_terrain PALM_DESERT
{
base_terrain DESERT
number_of_clumps 35
spacing_to_other_terrain_types 3
land_percent 6
set_avoid_player_start_areas 12
}
```

---

### 161

> **They ask:** 50 hills instead of 100.
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_clumps` was 100 and is now 50. `number_of_tiles` stays and is divided among them, so each hill is broader now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share.

This goes out:

```rms
create_elevation 7
{
base_terrain DIRT
number_of_tiles 2500
number_of_clumps 100
set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 7
{
base_terrain DIRT
number_of_tiles 2500
number_of_clumps 50
set_scale_by_groups
}
```

All else stays as it was. I have read it, not played it.

---

### 162

> **They ask:** I want 3 relics instead of 5.
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 5 and is now 3.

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
number_of_objects 3
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

All else stays as it was. I have read it, not played it.

---

### 163

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 7 berry bushes here, not 6.
>
> The script has 18,712 characters in 865 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-73 <LAND_GENERATION>: 1 blocks, 0 `if`
> 74-86 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 87-844 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>   ... more ...
>   324-329 create_object RELIC
>   330-333 dice: AMERICANSTYLE, EUROPEANSTYLE
>   335-343 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   345-347 if SPLITNOMAD / STANDARD_RESOURCES
>   349-364 if DEATH_MATCH / else
>   366-368 if SPLITNOMAD / STANDARD_RESOURCES
>   370-393 if DEATH_MATCH / else
>   395-397 if SPLITNOMAD / STANDARD_RESOURCES
>   399-413 if DEATH_MATCH / else
>   415-417 if SPLITNOMAD / STANDARD_RESOURCES
>   419-433 if DEATH_MATCH / else
>   435-437 if SPLITNOMAD / STANDARD_RESOURCES
>   439-451 if DEATH_MATCH / else
>   453-455 if SPLITNOMAD / STANDARD_RESOURCES
>   457-462 create_object SCOUT for every player
>   464-473 create_object SHEEP for every player
>   475-484 create_object SHEEP for every player
>   486-495 create_object SHEEP for every player
>   497-506 create_object DEER for every player
>   508-517 create_object BOAR for every player
>   519-528 create_object BOAR for every player
>   531-542 create_object GOLD for every player
>   544-555 create_object GOLD for every player
>   557-569 create_object GOLD for every player
>   572-583 create_object STONE for every player
>   585-597 create_object STONE for every player
>   600-610 create_object FORAGE for every player
>   611-622 if TINY_MAP: GOLD
>   624-635 if SMALL_MAP: GOLD
>   637-649 if MEDIUM_MAP: GOLD
>   651-663 if LARGE_MAP: GOLD
>   665-677 if HUGE_MAP: GOLD
>   679-691 if GIGANTIC_MAP: GOLD
>   693-705 if TINY_MAP: STONE
>   707-719 if SMALL_MAP: STONE
>   721-733 if MEDIUM_MAP: STONE
>   735-747 if LARGE_MAP: STONE
>   749-761 if HUGE_MAP: STONE
>   763-775 if GIGANTIC_MAP: STONE
>   777-789 if LARGE_MAP: FORAGE
>   791-803 if HUGE_MAP: FORAGE
>   805-817 if GIGANTIC_MAP: FORAGE
>   820 #define FOREST__
>   823-832 create_object OAK_FOREST_TREE for every player
>   833-841 create_object OAK_FOREST_TREE for every player
> 845-865 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 600 to 610:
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

**Vitruvius:** `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 600 to 610:
```rms
create_object FORAGE
{
  number_of_objects          7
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

### 164

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the boars farther from the towns.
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
> Lines 401 to 410:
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

**Vitruvius:** The ring was 16 to 18 tiles and is now 22 to 24. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 401 to 410:
```rms
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  min_distance_to_players 22
  max_distance_to_players 24
  min_distance_group_placement 1
  temp_min_distance_group_placement 6
}
```

---

### 165

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A few more sheep for every player. Each pile of this gold should hold 100 more. Make these stone piles richer, but not more of them.
>
> The script has 21,201 characters in 1,015 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-135 <LAND_GENERATION>: 2 blocks, 6 `if`
> 136-162 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 163-236 <ELEVATION_GENERATION>: 0 blocks, 7 `if`
> 237-1015 <OBJECTS_GENERATION>: 18 blocks, 25 `if`
>   237 #define TCMODE
>   238-244 create_object TOWN_CENTER for every player
>   244 #define INGENTING #define NORMALVILLS
>   245-250 create_object VILLAGER for every player
>   251-270 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   271 #define NIC
>   272-276 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   277 #define HOVINKO
>   278-285 if TINY_MAP: BOAR
>   287-294 if SMALL_MAP: BOAR
>   296-303 if MEDIUM_MAP: BOAR
>   305-312 if LARGE_MAP: BOAR
>   314-321 if HUGE_MAP: BOAR
>   323-330 if GIGANTIC_MAP: BOAR
>   332-340 create_object SHEEP for every player
>   342-352 create_object GOLD for every player
>   354-364 create_object STONE for every player
>   365-410 if TINY_MAP: GOLD, STONE
>   412-457 if SMALL_MAP: GOLD, STONE
>   459-504 if MEDIUM_MAP: GOLD, STONE
>   506-551 if LARGE_MAP: GOLD, STONE
>   553-598 if HUGE_MAP: GOLD, STONE
>   600-645 if GIGANTIC_MAP: GOLD, STONE
>   647-652 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   654 #const STORMY_DOG 862
>   655-679 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   681-687 create_object DORADO
>   688-694 create_object TUNA
>   695-701 create_object SNAPPER
>   702-719 dice: 2 chances
>   721-727 create_object SHORE_FISH
>   729-735 create_object SHORE_FISH
>   737-744 create_object SNAPPER
>   745-751 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   753-771 create_object DORADO
>   772-790 create_object TUNA
>   791-809 create_object SNAPPER
>   810-851 dice: 2 chances
>   853-859 create_object SHORE_FISH
>   860-865 create_object RELIC
>   866-869 dice: AMERICANSTYLE, EUROPEANSTYLE
>   871-879 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   881-883 if SPLITNOMAD / STANDARD_RESOURCES
>   885-900 if DEATH_MATCH / else
>   902-904 if SPLITNOMAD / STANDARD_RESOURCES
>   ... more ...
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Lines 332 to 340:
> ```rms
> create_object SHEEP
> {
>    number_of_objects 6
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    4
>    max_distance_to_players    5
> }
> ```
>
> Lines 342 to 352:
> ```rms
> create_object GOLD
> {
>   number_of_objects          1
>   group_placement_radius     1
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    5
>   max_distance_to_players    5
>   min_distance_group_placement  2
> }
> ```
>
> Lines 354 to 364:
> ```rms
> create_object STONE
> {
>   number_of_objects          1
>   group_placement_radius     1
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    5
>   max_distance_to_players    5
>   min_distance_group_placement  2
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object SHEEP`:** `number_of_objects` was 6 and is now 9. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.
- **`create_object GOLD`:** `resource_delta 100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.
- **`create_object STONE`:** `resource_delta 100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it. The number is my choice; change it as you like.

Instead of lines 332 to 340:
```rms
create_object SHEEP
{
   number_of_objects 9
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    4
   max_distance_to_players    5
}
```

Instead of lines 342 to 352:
```rms
create_object GOLD
{
  number_of_objects          1
  group_placement_radius     1
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    5
  max_distance_to_players    5
  min_distance_group_placement  2
  resource_delta 100
}
```

Instead of lines 354 to 364:
```rms
create_object STONE
{
  number_of_objects          1
  group_placement_radius     1
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    5
  max_distance_to_players    5
  min_distance_group_placement  2
  resource_delta 100
}
```

---

### 166

> **They ask:** The players have too little land of their own.
>
> > *[Map of 12,440 characters, whole in the lesson itself.]*

**Vitruvius:** `land_percent` was 50 and is now 60. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

This goes out:

```rms
create_player_lands
{
  terrain_type DIRT
  land_percent 50
  top_border 5
  bottom_border 5
  right_border 5
  left_border 5
  base_size 9
  other_zone_avoidance_distance 10
}
```

and this comes in:

```rms
create_player_lands
{
  terrain_type DIRT
  land_percent 60
  top_border 5
  bottom_border 5
  right_border 5
  left_border 5
  base_size 9
  other_zone_avoidance_distance 10
}
```

All else stays as it was. I have read it, not played it.

---

### 167

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Each pile of this stone should hold 100 more. Let the relics in the field grow with the number of players.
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
> Lines 711 to 731:
> ```rms
> create_object STONE
> {
>   number_of_objects 3
>   number_of_groups 3
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   find_closest
>   avoid_actor_area 6015
>   max_distance_to_other_zones 4
>   actor_area 62
>   actor_area_radius 12
>   avoid_actor_area 12
>   avoid_actor_area 13
>   avoid_actor_area 14
>   avoid_actor_area 61
>   temp_min_distance_group_placement 14
>   min_distance_group_placement 6
> }
> ```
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

**Vitruvius:** - **`create_object STONE`:** `resource_delta 100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.
- **`create_object RELIC`:** `set_scaling_to_player_number` multiplies `number_of_objects`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much.

Instead of lines 711 to 731:
```rms
create_object STONE
{
  number_of_objects 3
  number_of_groups 3
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  find_closest
  avoid_actor_area 6015
  max_distance_to_other_zones 4
  actor_area 62
  actor_area_radius 12
  avoid_actor_area 12
  avoid_actor_area 13
  avoid_actor_area 14
  avoid_actor_area 61
  temp_min_distance_group_placement 14
  min_distance_group_placement 6
  resource_delta 100
}
```

Instead of lines 790 to 804:
```rms
create_object RELIC {
  number_of_objects 8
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
  set_scaling_to_player_number
}
```

---

[Next page](tune_v1_09.md)
