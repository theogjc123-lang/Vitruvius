# For the next class: small wishes about a real map, number by number, page 15 of 30

### 301

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The relics lie too near the towns. Push them out.
>
> The script has 33,773 characters in 986 lines. What stands where:
> 1-75 before the first section: 0 blocks, 2 `if`
> 76-92 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 93-164 <LAND_GENERATION>: 16 blocks, 1 `if`
> 165-174 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 175-178 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 179-449 <TERRAIN_GENERATION>: 53 blocks, 0 `if`
> 450-466 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 467-986 <OBJECTS_GENERATION>: 12 blocks, 5 `if`
>   468 if TERRAIN_DEBUGGING
>   469 else
>     470 #define PRELIMINARIES
>     471-488 if PRELIMINARIES: PLACEHOLDER_GENERIC
>     490 #include_drs includes/town_centres.inc
>     491 #include_drs includes/villagers.inc
>     492 #include_drs includes/scouts.inc
>     494 #include_drs includes/defend_wonder.inc
>     495 #include_drs includes/regicide.inc
>     496 #include_drs includes/capture_relic.inc
>     498-528 if NOMAD_START / else
>     530 if INFINITE_RESOURCES
>     531 else
>       532-599 create_object GOLD
>       601-609 create_object PLACEHOLDER_GENERIC
>       611-679 create_object GOLD
>       681-689 create_object PLACEHOLDER_GENERIC
>       691-758 create_object STONE
>       760-768 create_object PLACEHOLDER_GENERIC
>       770-784 create_object HUNTABLE_SMALL_B
>       786-800 create_object HUNTABLE_SMALL_B
>       802-816 create_object HUNTABLE_SMALL_B
>       818-832 create_object HUNTABLE_SMALL_B
>       834-904 create_object HUNTABLE_B
>     905 endif of INFINITE_RESOURCES
>     907-911 if DEATH_MATCH / else
>     913 #include_drs includes/neritic.inc
>     914 #include_drs includes/oysters.inc
>     916 #const FRESHWATER_COUNT 0
>     918 #include_drs includes/aquatic_freshwater.inc
>     920 #const SALTWATER_COUNT 0
>     922 #include_drs includes/aquatic_saltwater.inc
>     924-929 if DEATH_MATCH / else
>     931-953 create_object RELIC for every player
>     955 #include_drs includes/remote_resources.inc
>     957 #define EXTRA_STUFF
>     958-985 if EXTRA_STUFF: OUTPOST
>   986 endif of TERRAIN_DEBUGGING
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_SPACING = 10, LUREABLE_GROUPS = 4, HERDABLE_STARTING_COUNT_FOUR, STONE_PRIMARY, STONE_PRIMARY_DISTANCE = 8, GOLD_PRIMARY, GOLD_PRIMARY_DISTANCE = 8, FORAGE_BUSH_PRIMARY, FORAGE_BUSH_PRIMARY_DISTANCE = 8, RESOURCE_RESTRICTION = 1, RESOURCE_SPACING_FAR = 10.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1011 (GOLD), 11011 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B).
>
> Lines 931 to 953:
> ```rms
>     create_object RELIC
>     {
>       set_place_for_every_player
>       set_gaia_object_only
>       number_of_objects 3
>       min_distance_to_players 14
>       max_distance_to_players 24
>       temp_min_distance_group_placement 18
>       layer_to_place_on CONNECTION_BLEND
>
>       min_distance_group_placement 1
>       max_distance_to_other_zones 8
>       avoid_forest_zone 1
>       avoid_cliff_zone 1
>       min_distance_to_map_edge 2
>
>       actor_area 1011
>       actor_area_radius 2
>
>       avoid_actor_area 10102 /* Minimum Primary Forage Bush Distance */
>       avoid_actor_area 10202 /* Minimum Primary Gold Distance */
>       avoid_actor_area 10302 /* Minimum Primary Stone Distance */
>     }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `min_distance_to_players` was 14 and is now 24. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play. The number is my choice; change it as you like.

Instead of lines 931 to 953:
```rms
    create_object RELIC
    {
      set_place_for_every_player
      set_gaia_object_only
      number_of_objects 3
      min_distance_to_players 24
      max_distance_to_players 24
      temp_min_distance_group_placement 18
      layer_to_place_on CONNECTION_BLEND

      min_distance_group_placement 1
      max_distance_to_other_zones 8
      avoid_forest_zone 1
      avoid_cliff_zone 1
      min_distance_to_map_edge 2

      actor_area 1011
      actor_area_radius 2

      avoid_actor_area 10102 /* Minimum Primary Forage Bush Distance */
      avoid_actor_area 10202 /* Minimum Primary Gold Distance */
      avoid_actor_area 10302 /* Minimum Primary Stone Distance */
    }
```

---

### 302

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `BASE_FOREST` should stand in 8 pieces, not 16.
>
> The script has 112,389 characters in 1,294 lines. What stands where:
> 1-74 before the first section: 0 blocks, 2 `if`
> 75-91 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 92-468 <LAND_GENERATION>: 262 blocks, 1 `if`
> 469-472 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 473-864 <TERRAIN_GENERATION>: 73 blocks, 13 `if`
>   ... more ...
>   618 create_terrain SPAWN_TERRAIN
>   619 create_terrain SPAWN_TERRAIN
>   620 create_terrain SPAWN_TERRAIN
>   621 create_terrain SPAWN_TERRAIN
>   622 create_terrain SPAWN_TERRAIN
>   623 create_terrain SPAWN_TERRAIN
>   624 create_terrain SPAWN_TERRAIN
>   625 create_terrain SPAWN_TERRAIN
>   626 create_terrain SPAWN_TERRAIN
>   627 create_terrain SPAWN_TERRAIN
>   628 create_terrain SPAWN_TERRAIN
>   629 create_terrain SPAWN_TERRAIN
>   630 create_terrain SPAWN_TERRAIN
>   631 create_terrain SPAWN_TERRAIN
>   632 create_terrain SPAWN_TERRAIN
>   633 create_terrain SPAWN_TERRAIN
>   634 create_terrain SPAWN_TERRAIN
>   635 create_terrain SPAWN_TERRAIN
>   636 create_terrain SPAWN_TERRAIN
>   637 create_terrain SPAWN_TERRAIN
>   638 create_terrain SPAWN_TERRAIN
>   640-647 create_terrain BASE_TERRAIN
>   649-656 create_terrain BASE_FOREST
>   658-665 create_terrain BASE_TERRAIN
>   667-673 create_terrain PLACEHOLDER_TERRAIN_A
>   675-681 create_terrain EDGE_TERRAIN
>   683-688 create_terrain BASE_TERRAIN
>   690-696 create_terrain PLACEHOLDER_TERRAIN_A
>   698-704 create_terrain EDGE_TERRAIN
>   706-711 create_terrain BASE_TERRAIN
>   713-719 create_terrain PLACEHOLDER_TERRAIN_A
>   721-727 create_terrain SPAWN_TERRAIN
>   729 create_terrain BASE_TERRAIN
>   730 create_terrain BASE_TERRAIN
>   731 create_terrain BASE_TERRAIN
>   732 create_terrain BASE_TERRAIN
>   733 create_terrain BASE_TERRAIN
>   734 create_terrain BASE_TERRAIN
>   735 create_terrain BASE_TERRAIN
>   736 create_terrain BASE_TERRAIN
>   737 create_terrain BASE_TERRAIN
>   738 create_terrain BASE_TERRAIN
>   739 create_terrain BASE_TERRAIN
>   740 create_terrain BASE_TERRAIN
>   741 create_terrain BASE_TERRAIN
>   ... more ...
> 865-1001 <CONNECTION_GENERATION>: 8 blocks, 0 `if`
> 1002-1294 <OBJECTS_GENERATION>: 8 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, PREDATOR_GROUPS = 0, LUREABLE_ADDITIONAL_FOREST_DISTANCE = 2, LUREABLE_ADDITIONAL_DISTANCE = 38, LUREABLE_ADDITIONAL_GROUPS = 2, LUREABLE_ADDITIONAL_COUNT = 1, HUNTABLE_DISTANCE = 24, HUNTABLE_SMALL_DISTANCE = 18, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_GROUPS = 1.
>
> Actor areas that are taken: 1200 (PLACEHOLDER_GENERIC_TILE), 1210 (OYSTERS), 8000 (STUMP), 8001 (PLACEHOLDER_HYBRID_TILE).
>
> Lines 649 to 656:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 16
>     set_scale_by_groups
>     spacing_to_other_terrain_types 4
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 16 and is now 8. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 649 to 656:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 2
    number_of_clumps 8
    set_scale_by_groups
    spacing_to_other_terrain_types 4
  }
```

---

### 303

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `BAMBOO` 15 tiles away from the middle of the towns.
>
> The script has 15,899 characters in 783 lines. What stands where:
> 2-9 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 10-27 <LAND_GENERATION>: 2 blocks, 0 `if`
> 28-36 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 37-91 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
>   38-44 create_terrain DIRT3
>   45-51 create_terrain DIRT3
>   52-59 create_terrain GRASS
>   60-65 create_terrain BAMBOO
>   66-71 create_terrain FARM2
>   72-80 create_terrain FOREST
>   81-88 create_terrain FARM1
>   88 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 92-775 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
> 776-783 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 60 to 65:
> ```rms
> create_terrain BAMBOO
> {
>   base_terrain GRASS
>   land_percent 100
>   number_of_clumps 1000
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 60 to 65:
```rms
create_terrain BAMBOO
{
  base_terrain GRASS
  land_percent 100
  number_of_clumps 1000
  set_avoid_player_start_areas 15
}
```

---

### 304

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 14 percent of the map, not 20.
>
> The script has 16,986 characters in 763 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-109 <LAND_GENERATION>: 2 blocks, 0 `if`
>   8 base_terrain GRASS
>   10-17 create_player_lands
>   19-30 create_land
>   31-107 dice: 1 chances
> 110-133 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
> 134-763 <OBJECTS_GENERATION>: 25 blocks, 17 `if`
>
> Names that exist: PALM__, JUNGLE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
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

**Vitruvius:** `land_percent` was 20 and is now 14. That is for all players together: with eight, each has an eighth of it.

Instead of lines 10 to 17:
```rms
create_player_lands
{
  terrain_type  GRASS
  land_percent                     14
  base_size                        13
  border_fuzziness                 15
  clumping_factor                  15
}
```

---

### 305

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Set the wolves from 3 to 5.
>
> The script has 187,942 characters in 11,988 lines. What stands where:
> 1-43 before the first section: 0 blocks, 0 `if`
> 44-87 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 88-11119 <LAND_GENERATION>: 1574 blocks, 0 `if`
> 11120-11128 <ELEVATION_GENERATION>: 5 blocks, 0 `if`
> 11129-11283 <TERRAIN_GENERATION>: 138 blocks, 0 `if`
> 11284-11294 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 11295-11988 <OBJECTS_GENERATION>: 39 blocks, 12 `if`
>   ... more ...
>     11666 actor_area_radius 0
>     11667 avoid_actor_area 2
>     11668 }
>     11669-11671 if EQUALITY_B / else: LUMBERJACK_MALE, LUMBERJACK_FEMALE
>     11672 {
>     11673 set_place_for_every_player
>     11674 actor_area_to_place_in 11
>     11675 place_on_forest_zone
>     11676 actor_area 2
>     11677 actor_area_radius 0
>     11678 avoid_actor_area 2
>     11679 }
>     11680-11682 if EQUALITY_C / else: LUMBERJACK_MALE, LUMBERJACK_FEMALE
>     11683 {
>     11684 set_place_for_every_player
>     11685 actor_area_to_place_in 11
>     11686 place_on_forest_zone
>     11687 actor_area 2
>     11688 actor_area_radius 0
>     11689 avoid_actor_area 2
>     11690 min_distance_group_placement 3
>     11691 }
>     11693-11708 create_object HOUSE for every player
>   11709 endif of EW_DARK
>   11711-11722 if EW_DARK / else: DLC_PIG
>   11724-11727 dice: FRONT_FORAGE, FRONT_GOLD
>   11730-11746 create_object FORAGE for every player
>   11749-11765 create_object GOLD for every player
>   11768-11785 create_object GOLD for every player
>   11788-11803 create_object GOLD for every player
>   11806-11814 create_object DLC_DEADTREE for every player
>   11816-11825 create_object DLC_DEADTREE for every player
>   11827-11853 create_object RELIC
>   11855-11865 create_object DEER
>   11867-11879 create_object ONGRID_PLACEHOLDER
>   11882-11911 create_object GOLD
>   11913-11922 create_object WOLF
>   11925-11935 create_object DLC_DEADTREE
>   11936-11947 create_object DLC_AFRICANBUSH
>   11948-11959 create_object DLC_AFRICANBUSH
>   11960-11970 create_object OAKTREE
>   11973-11976 create_object FALCON
>   11977-11980 create_object HAWK
>   11981-11984 create_object DLC_VULTURE
>   11985-11988 create_object DLC_STORK
>
> Names that exist: FRONT_GOLD, FRONT_FORAGE, EQUALITY_C, EQUALITY_B, EQUALITY_A, GRASS_PATCH_GREEN = 301, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285.
>
> Actor areas that are taken: 6013 (PH_NEUTRAL_OFF), 6022 (PH_NEUTRAL_OFF), 6040 (PH_NEUTRAL_OFF), 5100 (PH_NEUTRAL_OFF), 5101 (PH_NEUTRAL_OFF), 5103 (PH_NEUTRAL_OFF), 5104 (PH_NEUTRAL_OFF), 20 (PH_NEUTRAL_OFF), 1113 (HERDABLE_A), 21 (HERDABLE_B), 30 (BOAR), 2 (PH_PLAYER_OFF), 11 (S_STRAGGLER), 1300 (HOUSE), 87 (GOLD), 88 (GOLD).
>
> Lines 11913 to 11922:
> ```rms
> create_object WOLF {
>   number_of_objects 3
>   set_gaia_object_only
>   set_scaling_to_player_number
>   avoid_actor_area 6040
>   avoid_actor_area 8016
>   temp_min_distance_group_placement 15
>   avoid_forest_zone 2
>   min_distance_group_placement 1
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 3 and is now 5. That is for one player: `set_scaling_to_player_number` multiplies it.

Instead of lines 11913 to 11922:
```rms
create_object WOLF {
  number_of_objects 5
  set_gaia_object_only
  set_scaling_to_player_number
  avoid_actor_area 6040
  avoid_actor_area 8016
  temp_min_distance_group_placement 15
  avoid_forest_zone 2
  min_distance_group_placement 1
}
```

---

### 306

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change the shore fishs from 25 to 50.
>
> The script has 14,975 characters in 738 lines. What stands where:
> 2-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-34 <LAND_GENERATION>: 2 blocks, 0 `if`
> 35-57 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 58-95 <TERRAIN_GENERATION>: 4 blocks, 1 `if`
> 96-738 <OBJECTS_GENERATION>: 22 blocks, 28 `if`
>   96 #define TCMODE
>   97-103 create_object TOWN_CENTER for every player
>   103 #define INGENTING #define NORMALVILLS
>   104-109 create_object VILLAGER for every player
>   110-129 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   130 #define NIC
>   131-135 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   136 #define HOVINKO
>   137-142 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   144 #const STORMY_DOG 862
>   145-169 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   171-177 create_object DORADO
>   178-184 create_object TUNA
>   185-191 create_object SNAPPER
>   192-209 dice: 2 chances
>   211-217 create_object SHORE_FISH
>   218-223 create_object RELIC
>   224-227 dice: AMERICANSTYLE, EUROPEANSTYLE
>   229-237 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   239-241 if SPLITNOMAD / STANDARD_RESOURCES
>   243-258 if DEATH_MATCH / else
>   260-262 if SPLITNOMAD / STANDARD_RESOURCES
>   264-287 if DEATH_MATCH / else
>   289-291 if SPLITNOMAD / STANDARD_RESOURCES
>   293-307 if DEATH_MATCH / else
>   309-311 if SPLITNOMAD / STANDARD_RESOURCES
>   313-327 if DEATH_MATCH / else
>   329-331 if SPLITNOMAD / STANDARD_RESOURCES
>   333-345 if DEATH_MATCH / else
>   347-349 if SPLITNOMAD / STANDARD_RESOURCES
>   351-356 create_object SCOUT for every player
>   358-367 create_object SHEEP for every player
>   369-378 create_object SHEEP for every player
>   380-389 create_object SHEEP for every player
>   391-400 create_object DEER for every player
>   402-411 create_object BOAR for every player
>   413-422 create_object BOAR for every player
>   425-436 create_object GOLD for every player
>   439-450 create_object GOLD for every player
>   453-465 create_object GOLD for every player
>   468-479 create_object STONE for every player
>   482-494 create_object STONE for every player
>   497-507 create_object FORAGE for every player
>   508-519 if TINY_MAP: GOLD
>   521-532 if SMALL_MAP: GOLD
>   ... more ...
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 211 to 217:
> ```rms
> create_object SHORE_FISH
> {
>   number_of_objects 25
>      set_scaling_to_map_size
>      min_distance_group_placement 5
>      set_gaia_object_only
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 25 and is now 50. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 211 to 217:
```rms
create_object SHORE_FISH
{
  number_of_objects 50
     set_scaling_to_map_size
     min_distance_group_placement 5
     set_gaia_object_only
}
```

---

### 307

> **They ask:** A few more deer for every player.
>
> > *[Map of 12,047 characters, whole in the lesson itself.]*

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
  min_distance_to_players 14
  max_distance_to_players 30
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
  min_distance_to_players 14
  max_distance_to_players 30
}
```

All else stays as it was. I have read it, not played it.

---

### 308

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There are too few wolves.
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
> Lines 248 to 257:
> ```rms
> create_object WOLF
> {
> terrain_to_place_on DIRT3
> number_of_groups 2
> number_of_objects 1
> set_loose_grouping
> set_scaling_to_map_size
> set_gaia_object_only
> temp_min_distance_group_placement 20
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_groups` was 2 and is now 4. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

Instead of lines 248 to 257:
```rms
create_object WOLF
{
terrain_to_place_on DIRT3
number_of_groups 4
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 20
}
```

---

### 309

> **They ask:** A few more deer for every player.
>
> > *[Map of 10,131 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 4 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 18
  max_distance_to_players 24
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 7
  set_place_for_every_player
  set_gaia_object_only
  set_loose_grouping
  min_distance_to_players 18
  max_distance_to_players 24
}
```

All else stays as it was. I have read it, not played it.

---

### 310

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make these stone piles richer, but not more of them.
>
> The script has 9,009 characters in 463 lines. What stands where:
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-22 <LAND_GENERATION>: 1 blocks, 0 `if`
> 23-24 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 25-109 <TERRAIN_GENERATION>: 6 blocks, 0 `if`
> 110-463 <OBJECTS_GENERATION>: 22 blocks, 1 `if`
>   111-117 create_object TOWN_CENTER for every player
>   119-124 create_object VILLAGER for every player
>   126-132 create_object SCOUT for every player
>   134-141 create_object RELIC
>   142-146 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE
>   148-191 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE: HAWK, MACAW
>   193-197 dice: CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   199-213 create_object DORADO
>   214-228 create_object TUNA
>   229-243 create_object SNAPPER
>   244-277 dice: 2 chances
>   279-285 create_object SHORE_FISH
>   289-299 create_object STONE for every player
>   300-322 create_object STONE
>   324-336 create_object GOLD for every player
>   338-350 create_object GOLD for every player
>   352-374 create_object GOLD
>   376-383 create_object GRAVE
>   385-393 create_object SHEEP for every player
>   395-404 create_object SHEEP for every player
>   406-415 create_object FORAGE for every player
>   416-426 create_object DEER for every player
>   427-435 create_object OAKTREE for every player
>   437-444 create_object RELIC
>   446-454 create_object BOAR for every player
>   456-463 create_object BOAR for every player
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, SY_RIPPLES.
>
> Lines 289 to 299:
> ```rms
> create_object STONE /* primary */
> {
>     number_of_objects          3
>     group_placement_radius     3
>     set_tight_grouping
>     set_gaia_object_only
>     set_place_for_every_player
>     min_distance_to_players    8
>     max_distance_to_players    11
>     min_distance_group_placement  7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `resource_delta 100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it. The number is my choice; change it as you like.

Instead of lines 289 to 299:
```rms
create_object STONE /* primary */
{
    number_of_objects          3
    group_placement_radius     3
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players    8
    max_distance_to_players    11
    min_distance_group_placement  7
    resource_delta 100
}
```

---

### 311

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change the shore fishs from 25 to 50.
>
> The script has 18,936 characters in 924 lines. What stands where:
> 4-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-41 <LAND_GENERATION>: 2 blocks, 0 `if`
> 42-53 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 54-108 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 109-924 <OBJECTS_GENERATION>: 39 blocks, 31 `if`
>   ... more ...
>   505-517 if GIGANTIC_MAP: GOLD
>   519-531 if GIGANTIC_MAP: GOLD
>   535-545 create_object STONE
>   547-557 create_object STONE
>   559-571 if TINY_MAP: STONE
>   573-585 if TINY_MAP: STONE
>   587-599 if SMALL_MAP: STONE
>   601-613 if SMALL_MAP: STONE
>   615-627 if MEDIUM_MAP: STONE
>   629-641 if MEDIUM_MAP: STONE
>   643-655 if LARGE_MAP: STONE
>   657-669 if LARGE_MAP: STONE
>   671-683 if HUGE_MAP: STONE
>   685-697 if HUGE_MAP: STONE
>   699-711 if GIGANTIC_MAP: STONE
>   713-725 if GIGANTIC_MAP: STONE
>   727-735 create_object PALMTREE for every player
>   736-744 create_object PALMTREE for every player
>   746-750 create_object MACAW
>   752-762 create_object FORAGE
>   764-773 create_object TURKEY for every player
>   775-783 create_object DEER for every player
>   785-791 create_object PALMTREE
>   793-801 create_object FLOWERS_2
>   803-810 create_object FLOWERS_1
>   814 if DESERT_MAP
>     815-821 create_object DORADO
>     822-828 create_object SNAPPER
>   829 elseif ALPINE_MAP
>     830-836 create_object SALMON
>     837-843 create_object SNAPPER
>   844 elseif FROZEN_MAP
>     845-851 create_object SALMON
>     852-858 create_object SNAPPER
>   859 elseif ASIAN_MAP
>     860-866 create_object TUNA
>     867-873 create_object SNAPPER
>   874 else
>     875-881 create_object DORADO
>     882-888 create_object TUNA
>     889-895 create_object SNAPPER
>   896 endif of DESERT_MAP
>   898-904 create_object SHORE_FISH
>   906-914 create_object MARLIN1
>   916-924 create_object MARLIN2
>
> Names that exist: ALPINE_MAP.
>
> Lines 898 to 904:
> ```rms
> create_object SHORE_FISH
> {
>   number_of_objects                   25
>   set_scaling_to_map_size
>   min_distance_group_placement         3
>   set_gaia_object_only
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 25 and is now 50. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 898 to 904:
```rms
create_object SHORE_FISH
{
  number_of_objects                   50
  set_scaling_to_map_size
  min_distance_group_placement         3
  set_gaia_object_only
}
```

---

### 312

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little wood. Look at `BASE_FOREST_EDGE`.
>
> The script has 80,935 characters in 2,872 lines. What stands where:
> 1-309 before the first section: 0 blocks, 3 `if`
> 310-332 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 333-1001 <LAND_GENERATION>: 8 blocks, 5 `if`
> 1002-1011 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1012-1015 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 1016-1850 <TERRAIN_GENERATION>: 79 blocks, 2 `if`
>   ... more ...
>   1149-1157 create_terrain PLACEHOLDER_TERRAIN_A
>   1159-1167 create_terrain BEACH_TERRAIN
>   1169-1176 create_terrain WATER_SHALLOW
>   1178-1186 create_terrain PLACEHOLDER_TERRAIN_A
>   1188-1196 create_terrain BEACH_TERRAIN
>   1198-1205 create_terrain WATER_SHALLOW
>   1207-1215 create_terrain PLACEHOLDER_TERRAIN
>   1217-1231 create_terrain BEACH_TERRAIN
>   1233-1240 create_terrain WATER_SHALLOW
>   1242-1249 create_terrain WATER_MEDIUM
>   1251-1258 create_terrain WATER_DEEP
>   1260-1268 create_terrain WATER_SHALLOW
>   1270-1278 create_terrain WATER_SHALLOW
>   1280-1287 create_terrain PLACEHOLDER_TERRAIN_A
>   1289-1297 create_terrain WATER_SHALLOW
>   1299-1307 create_terrain WATER_SHALLOW
>   1309-1315 create_terrain WATER_DEEP
>   1317-1325 create_terrain WATER_SHALLOW
>   1327-1335 create_terrain WATER_MEDIUM
>   1337-1346 create_terrain SHALLOWS
>   1348-1357 create_terrain SHALLOWS
>   1359-1368 create_terrain SHALLOWS
>   1370-1378 create_terrain BASE_FOREST_EDGE
>   1380-1387 create_terrain BASE_FOREST
>   1389-1395 create_terrain BASE_FOREST_VARIATION_A
>   1397-1403 create_terrain BASE_FOREST_VARIATION_B
>   1405-1411 create_terrain BASE_FOREST
>   1413-1417 if NEARCTIC_TEMPERATE / PALAEARCTIC_EUROPE_TAIGA
>   1419-1459 if COLD_THEME: SNOW_LIGHT, SNOW, ICE
>   1461 if COLLAPSE
>     1462-1469 create_terrain BASE_TERRAIN
>     1471-1478 create_terrain BASE_TERRAIN
>     1480-1487 create_terrain BASE_TERRAIN
>     1489-1496 create_terrain BASE_TERRAIN
>     1498-1505 create_terrain BASE_TERRAIN
>     1507-1514 create_terrain BASE_TERRAIN
>     1516-1523 create_terrain BASE_TERRAIN
>     1525-1532 create_terrain BASE_TERRAIN
>     1534-1541 create_terrain BASE_TERRAIN
>     1543-1550 create_terrain BASE_TERRAIN
>     1552-1559 create_terrain BASE_TERRAIN
>     1561-1568 create_terrain BASE_TERRAIN
>     1570-1577 create_terrain BASE_TERRAIN
>     1579-1586 create_terrain BASE_TERRAIN
>     1588-1595 create_terrain BASE_TERRAIN
>   ... more ...
> 1851-2872 <OBJECTS_GENERATION>: 25 blocks, 3 `if`
>
> Names that exist: AESTHETICS, EXTRA_STUFF, RELIC_SPACING = 32, RELIC_TYPE_SCATTER, SALTWATER_SPACING = 8, CAPTURE_RANDOM, CAPTURE_ACTOR_AREA_RADIUS = 16, CAPTURE_ZONE_DISTANCE = 8, CAPTURE_DISTANCE = 18, REGICIDE_SAFE, VILLAGER_DISTANCE = 0, RESOURCE_RESTRICTION = 2, RESOURCE_SPACING_FAR = 20, RESOURCE_SPACING_DEFAULT = 12, PRELIMINARIES, COLD_THEME.
>
> Actor areas that are taken: 21 (VILLAGER), 40 (HUT_A), 60 (STRAGGLER_SPAWN), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B), 1060 (FURBEARER_B), 1100 (PREDATOR_A).
>
> Lines 1370 to 1378:
> ```rms
>   create_terrain BASE_FOREST_EDGE
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 14
>     number_of_clumps 24
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 4
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 14 and is now 16. It is a share of the whole map, divided among the clumps, and only ground of `BASE_TERRAIN` can become wood. The number is my choice; change it as you like.

Instead of lines 1370 to 1378:
```rms
  create_terrain BASE_FOREST_EDGE
  {
    base_terrain BASE_TERRAIN
    land_percent 16
    number_of_clumps 24
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 4
  }
```

---

### 313

> **They ask:** The relics lie in a heap. Scatter them.
>
> > *[Map of 5,565 characters, whole in the lesson itself.]*

**Vitruvius:** `temp_min_distance_group_placement` was 20 and is now 32. It keeps the relics apart from each other, and troubles nothing that is placed later. The number is my choice; change it as you like.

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
temp_min_distance_group_placement 32
}
```

All else stays as it was. I have read it, not played it.

---

### 314

> **They ask:** The wolves eat my villagers in the first minute. Keep them away from the towns.
>
> > *[Map of 8,984 characters, whole in the lesson itself.]*

**Vitruvius:** `min_distance_to_players` was 40 and is now 50. They begin that far away; they may still walk nearer. The number is my choice; change it as you like.

This goes out:

```rms
create_object WOLF
{
  number_of_groups          2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    40
  max_distance_to_players    120
}
```

and this comes in:

```rms
create_object WOLF
{
  number_of_groups          2
  set_loose_grouping
  number_of_objects 1
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_group_placement 12
  min_distance_to_players    50
  max_distance_to_players    120
}
```

All else stays as it was. I have read it, not played it.

---

### 315

> **They ask:** Every player should have 7 deer here, not 4.
>
> > *[Map of 5,395 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 4 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 21
}
```

and this comes in:

```rms
create_object DEER
{
number_of_objects 7
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 21
}
```

All else stays as it was. I have read it, not played it.

---

### 316

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want many small woods instead of a few large ones. Look at `BASE_FOREST`.
>
> The script has 27,298 characters in 1,132 lines. What stands where:
> 1-74 before the first section: 0 blocks, 2 `if`
> 75-91 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 92-694 <LAND_GENERATION>: 6 blocks, 21 `if`
> 695-704 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 705-708 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 709-999 <TERRAIN_GENERATION>: 75 blocks, 0 `if`
>   ... more ...
>   810 create_terrain CORNER_TERRAIN
>   811 create_terrain CORNER_TERRAIN
>   812 create_terrain CORNER_TERRAIN
>   814-821 create_terrain BASE_TERRAIN
>   823-830 create_terrain PLACEHOLDER_TERRAIN_A
>   832-838 create_terrain BASE_EDGE
>   840-846 create_terrain BASE_TERRAIN
>   848-855 create_terrain PLACEHOLDER_TERRAIN_A
>   857-863 create_terrain BASE_EDGE
>   865-871 create_terrain BASE_TERRAIN
>   873-880 create_terrain PLACEHOLDER_TERRAIN_A
>   882-888 create_terrain BASE_EDGE
>   890 create_terrain BASE_TERRAIN
>   891 create_terrain BASE_TERRAIN
>   892 create_terrain BASE_TERRAIN
>   893 create_terrain BASE_TERRAIN
>   894 create_terrain BASE_TERRAIN
>   895 create_terrain BASE_TERRAIN
>   896 create_terrain BASE_TERRAIN
>   897 create_terrain BASE_TERRAIN
>   898 create_terrain BASE_TERRAIN
>   899 create_terrain BASE_TERRAIN
>   900 create_terrain BASE_TERRAIN
>   901 create_terrain BASE_TERRAIN
>   902 create_terrain BASE_TERRAIN
>   903 create_terrain BASE_TERRAIN
>   904 create_terrain BASE_TERRAIN
>   905 create_terrain BASE_TERRAIN
>   906 create_terrain BASE_TERRAIN
>   907 create_terrain BASE_TERRAIN
>   908 create_terrain BASE_TERRAIN
>   909 create_terrain BASE_TERRAIN
>   910 create_terrain BASE_TERRAIN
>   911 create_terrain BASE_TERRAIN
>   912 create_terrain BASE_TERRAIN
>   913 create_terrain BASE_TERRAIN
>   915-923 create_terrain CORNER_FOREST
>   925-933 create_terrain BASE_FOREST
>   935-942 create_terrain BASE_BLEND_A
>   944-952 create_terrain BASE_BLEND_B
>   954-961 create_terrain BASE_BLEND_C
>   963-970 create_terrain BASE_BLEND_D
>   972-979 create_terrain CORNER_BLEND_A
>   981-989 create_terrain CORNER_BLEND_B
>   991-998 create_terrain CORNER_BLEND_C
> 1000-1016 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 1017-1132 <OBJECTS_GENERATION>: 0 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 10, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 3, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_DISTANCE = 20, STONE_PRIMARY, STONE_PRIMARY_DISTANCE = 14, GOLD_TERTIARY.
>
> Lines 925 to 933:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 18
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 18 and is now 36. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 925 to 933:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 8
    number_of_clumps 36
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 2
  }
```

---

### 317

> **They ask:** Does `set_scaling_to_map_size` change the number on a Medium map too?

**Vitruvius:** Yes. The number you write is for a map of 100 by 100 tiles, and even Tiny is 120 by 120. So five relics with this line are more than five on every usual size; only the new Mini, 80 by 80, gets fewer. Count them in the game, and write a smaller number if it is too much.

---

### 318

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The berry bushes should lie 6 to 8 tiles from the town. The boars should lie 13 to 17 tiles from the town.
>
> The script has 15,808 characters in 669 lines. What stands where:
> 1-10 before the first section: 0 blocks, 0 `if`
> 11-17 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 18-70 <LAND_GENERATION>: 1 blocks, 1 `if`
> 71-176 <TERRAIN_GENERATION>: 21 blocks, 0 `if`
> 177-669 <OBJECTS_GENERATION>: 35 blocks, 2 `if`
>   180-183 create_object TOWN_CENTER for every player
>   184-190 create_object VILLAGER for every player
>   192-200 create_object BLANKOBJECT for every player
>   202-210 create_object BLANKOBJECT for every player
>   212-221 create_object ONGRID_PLACEHOLDER for every player
>   223-232 create_object TERRAIN_BLOCKER for every player
>   234-241 create_object WALL for every player
>   243-251 create_object STUMP_TEMP for every player
>   252-260 create_object STUMP_TEMP for every player
>   262-268 create_object SCOUT for every player
>   270-292 if REGICIDE: KING, VILLAGER, CASTLE
>   294-315 if LUDIKRIS_MAP / else: RELIC
>   318-330 create_object FORAGE for every player
>   333-346 create_object GOLD for every player
>   349-363 create_object GOLD for every player
>   366-381 create_object GOLD for every player
>   384-400 create_object STONE for every player
>   403-420 create_object STONE for every player
>   423-431 create_object SHEEP for every player
>   434-445 create_object SHEEP for every player
>   447-457 create_object BOAR for every player
>   459-475 create_object DEER for every player
>   478-486 create_object OAKTREE for every player
>   487-495 create_object OAKTREE for every player
>   497-505 create_object OAKTREE for every player
>   507-515 create_object OAKTREE for every player
>   520-530 create_object FORAGE
>   533-570 create_object GOLD
>   573-610 create_object STONE
>   612-621 create_object WOLF
>   623-637 create_object WOLF
>   639-645 create_object OAKTREE
>   647-652 create_object OAKTREE
>   654-657 create_object HAWK
>   658-661 create_object DLC_STORK
>   662-665 create_object DLC_VULTURE
>   666-669 create_object FALCON
>
> Names that exist: TOO_MANY_PLAYERS, FALCON = 1056, STUMP_TEMP = 415, BLANKOBJECT = 647, TERRAIN_BLOCKER = 1613, ONGRID_PLACEHOLDER = 278, UNDERBRUSH = 71.
>
> Actor areas that are taken: 1 (BLANKOBJECT), 2 (BLANKOBJECT), 3 (TERRAIN_BLOCKER), 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Lines 318 to 330:
> ```rms
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 11
>   set_circular_placement
>   min_distance_group_placement 4
>   actor_area 11
>   actor_area_radius 11
> }
> ```
>
> Lines 447 to 457:
> ```rms
> create_object BOAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   min_distance_to_players 16
>   max_distance_to_players 20
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 6
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object FORAGE`:** the ring was 9 to 11 tiles and is now 6 to 8. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object BOAR`:** the ring was 16 to 20 tiles and is now 13 to 17. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 318 to 330:
```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
  min_distance_group_placement 4
  actor_area 11
  actor_area_radius 11
}
```

Instead of lines 447 to 457:
```rms
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  min_distance_to_players 13
  max_distance_to_players 17
  set_circular_placement
  min_distance_group_placement 1
  temp_min_distance_group_placement 6
}
```

---

### 319

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players start too far from the middle. The hills should rise at most 7 steps, not 5.
>
> The script has 29,533 characters in 984 lines. What stands where:
> 1-79 before the first section: 0 blocks, 2 `if`
> 80-96 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 97-118 <LAND_GENERATION>: 2 blocks, 0 `if`
>   98 base_terrain WATER_SHALLOW
>   100-107 create_land
>   109-117 create_player_lands
> 119-131 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   120-130 create_elevation 5
> 132-135 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 136-349 <TERRAIN_GENERATION>: 20 blocks, 0 `if`
> 350-984 <OBJECTS_GENERATION>: 15 blocks, 4 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, STRAGGLER_GROUPS = 16, PREDATOR_GROUPS = 8, REEDS_SPACING = 12, LUREABLE_ADDITIONAL_COUNT = 2, LUREABLE_COUNT = 3, HUNTABLE_DISTANCE = 16, HUNTABLE_GROUPS = 2, HUNTABLE_COUNT = 4, HERDABLE_GROUPS = 3, HERDABLE_COUNT = 3, HERDABLE_STARTING_COUNT_SIX, STONE_SECONDARY.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1300 (FELLED_TREE), 0 (STUMP), 8000 (OLD_STONE_HEAD).
>
> Lines 109 to 117:
> ```rms
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     land_percent 100
>     base_size 12
>     clumping_factor 15
>     other_zone_avoidance_distance 4
>     circle_radius 36 8
>   }
> ```
>
> Lines 120 to 130:
> ```rms
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain SPAWN_TERRAIN
>
>     #const SPAWN_ELEVATION_TILES 768
>     #const SPAWN_ELEVATION_CLUMPS 48
>
>     number_of_tiles (SPAWN_ELEVATION_TILES * MAPSCALE_AREA)
>     number_of_clumps (SPAWN_ELEVATION_CLUMPS * MAPSCALE_AREA)
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_player_lands`:** `circle_radius` was 36 and is now 30: percent of the map's width, from the middle to each player. So they stand closer together, and fighting begins sooner. The number is my choice; change it as you like.
- **`create_elevation 5`:** the number behind `create_elevation` is the greatest height. It was 5 and is now 7. Hills on little ground cannot rise so high, so a few stay lower.

Instead of lines 109 to 117:
```rms
  create_player_lands
  {
    terrain_type SPAWN_TERRAIN
    land_percent 100
    base_size 12
    clumping_factor 15
    other_zone_avoidance_distance 4
    circle_radius 30 8
  }
```

Instead of lines 120 to 130:
```rms
  create_elevation 7
  {
    enable_balanced_elevation
    base_terrain SPAWN_TERRAIN

    #const SPAWN_ELEVATION_TILES 768
    #const SPAWN_ELEVATION_CLUMPS 48

    number_of_tiles (SPAWN_ELEVATION_TILES * MAPSCALE_AREA)
    number_of_clumps (SPAWN_ELEVATION_CLUMPS * MAPSCALE_AREA)
  }
```

---

### 320

> **They ask:** The boars should lie 16 to 26 tiles from the town.
>
> > *[Map of 10,977 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 12 to 22 tiles and is now 16 to 26. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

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
  min_distance_to_players 16
  max_distance_to_players 26
}
```

All else stays as it was. I have read it, not played it.

---

### 321

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `BASE_FOREST` 23 tiles away from the middle of the towns.
>
> The script has 195,043 characters in 6,753 lines. What stands where:
> 1-1922 before the first section: 0 blocks, 75 `if`
> 1923-2238 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2239-2280 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2281-2311 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2312-2346 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2347-2787 <TERRAIN_GENERATION>: 47 blocks, 1 `if`
>   ... more ...
>   2402-2410 create_terrain PLACEHOLDER_TERRAIN
>   2412-2419 create_terrain BASE_TERRAIN
>   2421-2428 create_terrain FIRST_TRANSITION
>   2430-2437 create_terrain PLACEHOLDER_TERRAIN
>   2439-2446 create_terrain BASE_TERRAIN
>   2448-2454 create_terrain FIRST_TRANSITION
>   2456-2463 create_terrain SECOND_TRANSITION
>   2465-2472 create_terrain PLACEHOLDER_TERRAIN
>   2474-2481 create_terrain FIRST_TRANSITION
>   2483-2489 create_terrain SECOND_TRANSITION
>   2491-2498 create_terrain PLACEHOLDER_TERRAIN
>   2500-2507 create_terrain FIRST_TRANSITION
>   2509-2515 create_terrain SECOND_TRANSITION
>   2517-2524 create_terrain OUTSIDE_TERRAIN
>   2526-2533 create_terrain PLACEHOLDER_TERRAIN
>   2535-2542 create_terrain SECOND_TRANSITION
>   2544-2550 create_terrain OUTSIDE_TERRAIN
>   2552-2559 create_terrain PLACEHOLDER_TERRAIN
>   2561-2568 create_terrain SECOND_TRANSITION
>   2570-2576 create_terrain OUTSIDE_TERRAIN
>   2578-2585 create_terrain BASE_TERRAIN
>   2587-2594 create_terrain OUTSIDE_TERRAIN
>   2596-2603 create_terrain OUTSIDE_FOREST
>   2605-2613 create_terrain BASE_FOREST
>   2615-2622 create_terrain BASE_BLEND_A
>   2624-2631 create_terrain BASE_BLEND_B
>   2633-2640 create_terrain BASE_BLEND_A
>   2642 if COLLAPSE
>     2643-2650 create_terrain BASE_TERRAIN
>     2652-2659 create_terrain BASE_TERRAIN
>     2661-2668 create_terrain BASE_TERRAIN
>     2670-2677 create_terrain BASE_TERRAIN
>     2679-2686 create_terrain BASE_TERRAIN
>     2688-2695 create_terrain BASE_TERRAIN
>     2697-2704 create_terrain BASE_TERRAIN
>     2706-2713 create_terrain BASE_TERRAIN
>     2715-2722 create_terrain BASE_TERRAIN
>     2724-2731 create_terrain BASE_TERRAIN
>     2733-2740 create_terrain BASE_TERRAIN
>     2742-2749 create_terrain BASE_TERRAIN
>     2751-2758 create_terrain BASE_TERRAIN
>     2760-2767 create_terrain BASE_TERRAIN
>     2769-2776 create_terrain BASE_TERRAIN
>     2778-2785 create_terrain BASE_TERRAIN
>   2786 endif of COLLAPSE
> 2788-6753 <OBJECTS_GENERATION>: 126 blocks, 64 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, LIMIT_GENERATION, TOWN_HERDABLE.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 2605 to 2613:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 48
>     set_scale_by_groups
>     set_avoid_player_start_areas 18
>     spacing_to_other_terrain_types 3
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas` was 18 and is now 23 tiles, a little more or less. Other terrains have their own number.

Instead of lines 2605 to 2613:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 8
    number_of_clumps 48
    set_scale_by_groups
    set_avoid_player_start_areas 23
    spacing_to_other_terrain_types 3
  }
```

---

### 322

> **They ask:** The gold should lie 9 to 12 tiles from the town.
>
> > *[Map of 5,828 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 12 to 15 tiles and is now 9 to 12. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object GOLD
{
number_of_objects 6
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 12
max_distance_to_players 15
min_distance_group_placement 7
temp_min_distance_group_placement 9
}
```

and this comes in:

```rms
create_object GOLD
{
number_of_objects 6
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 9
max_distance_to_players 12
min_distance_group_placement 7
temp_min_distance_group_placement 9
}
```

All else stays as it was. I have read it, not played it.

---

### 323

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little wood. Look at `PINE_FOREST`.
>
> The script has 17,861 characters in 888 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-36 <LAND_GENERATION>: 1 blocks, 0 `if`
> 37-73 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
>   39-46 create_terrain GRASS3
>   47-52 dice: 2 chances
>   54 {
>   55 land_percent 4
>   56 number_of_clumps 30
>   57 clumping_factor 100
>   58 spacing_to_other_terrain_types 4
>   59 set_avoid_player_start_areas
>   60 set_scale_by_groups
>   61 }
>   63-72 create_terrain PINE_FOREST
> 74-104 <ELEVATION_GENERATION>: 4 blocks, 0 `if`
> 105-888 <OBJECTS_GENERATION>: 24 blocks, 30 `if`
>
> Names that exist: FOREST__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 63 to 72:
> ```rms
>   create_terrain PINE_FOREST
>   {
>   base_terrain GRASS3
>     land_percent 9
>     number_of_clumps 25
>     clumping_factor 100
>     spacing_to_other_terrain_types 2
>     set_avoid_player_start_areas
>     set_scale_by_groups
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 9 and is now 14. It is a share of the whole map, divided among the clumps, and only ground of `GRASS3` can become wood. The number is my choice; change it as you like.

Instead of lines 63 to 72:
```rms
  create_terrain PINE_FOREST
  {
  base_terrain GRASS3
    land_percent 14
    number_of_clumps 25
    clumping_factor 100
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas
    set_scale_by_groups
  }
```

---

### 324

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The boars should lie 20 to 22 tiles from the town.
>
> The script has 23,858 characters in 1,000 lines. What stands where:
> 1-112 before the first section: 0 blocks, 4 `if`
> 113-124 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 125-496 <LAND_GENERATION>: 21 blocks, 1 `if`
> 497-567 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
> 568-579 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 580-1000 <OBJECTS_GENERATION>: 29 blocks, 2 `if`
>   582-585 create_object TOWN_CENTER for every player
>   587-596 create_object STONE_WALL for every player
>   598-604 create_object VILLAGER for every player
>   606-612 create_object SCOUT for every player
>   614-637 if REGICIDE: KING, VILLAGER, CASTLE
>   639-658 if LUDIKRIS_MAP / else: RELIC
>   661-674 create_object FORAGE for every player
>   677-690 create_object GOLD for every player
>   693-707 create_object GOLD for every player
>   710-724 create_object GOLD for every player
>   727-743 create_object STONE for every player
>   746-762 create_object STONE for every player
>   765-773 create_object SHEEP for every player
>   776-786 create_object SHEEP for every player
>   788-797 create_object BOAR for every player
>   799-814 create_object DEER for every player
>   817-825 create_object STRAGGLER_A for every player
>   826-834 create_object STRAGGLER_B for every player
>   836-843 create_object STRAGGLER_A for every player
>   845-852 create_object STRAGGLER_B for every player
>   857-866 create_object FORAGE
>   869-905 create_object GOLD
>   908-944 create_object STONE
>   946-954 create_object WOLF
>   956-969 create_object WOLF
>   971-976 create_object STRAGGLER_A
>   978-983 create_object STRAGGLER_B
>   985-988 create_object HAWK
>   989-992 create_object DLC_STORK
>   993-996 create_object DLC_VULTURE
>   997-1000 create_object FALCON
>
> Names that exist: USE_RANDOM_PLACEMENT, Team2_first, Team1_first, Left-Right, Up-Down, UpLeft-LowRight, LowLeft-UpRight, 4v3or4v4, 3v2or3v3, 2v2, 1v1, USE_DIRECT_PLACEMENT, TERTIARY_LAND_PATCH = 3, SECONDARY_LAND_PATCH = 9, PRIMARY_LAND_PATCH = 6, LAND_BASE_TILE = 9.
>
> Actor areas that are taken: 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Lines 788 to 797:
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

**Vitruvius:** The ring was 16 to 18 tiles and is now 20 to 22. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 788 to 797:
```rms
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  min_distance_to_players 20
  max_distance_to_players 22
  min_distance_group_placement 1
  temp_min_distance_group_placement 6
}
```

---

### 325

> **They ask:** Every player should have 6 stone piles here, not 4.
>
> > *[Map of 5,188 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 4 and is now 6. `set_place_for_every_player` gives it to all alike, so the game stays fair.

This goes out:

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
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    6
  max_distance_to_players    12
  temp_min_distance_group_placement  5
}
```

All else stays as it was. I have read it, not played it.

---

[Next page](tune_v1_16.md)
