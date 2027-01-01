# For the next class: small wishes about a real map, number by number, page 9 of 30

### 168

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Let the relics in the field grow with the size of the map.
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
> Lines 391 to 397:
> ```rms
> create_object RELIC
> {
> number_of_objects 5
> min_distance_to_players 25
> min_distance_group_placement 5
> temp_min_distance_group_placement 20
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_scaling_to_map_size` multiplies `number_of_objects`, and the number you have now counts for a map of 100 by 100 tiles. So every larger map gets more.

Instead of lines 391 to 397:
```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 20
set_scaling_to_map_size
}
```

---

### 169

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `JUNGLE` from 19 to 28 percent.
>
> The script has 16,936 characters in 836 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-42 <LAND_GENERATION>: 2 blocks, 0 `if`
> 43-66 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
>   45-54 create_terrain WATER
>   56-65 create_terrain JUNGLE
> 67-79 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 80-836 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: JUNGLE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 56 to 65:
> ```rms
> create_terrain JUNGLE
> {
>   base_terrain GRASS
>   land_percent 19
>   number_of_clumps 35
>   clumping_factor 15
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 19 and is now 28. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

Instead of lines 56 to 65:
```rms
create_terrain JUNGLE
{
  base_terrain GRASS
  land_percent 28
  number_of_clumps 35
  clumping_factor 15
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 170

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The water has too few shore fishs.
>
> The script has 62,020 characters in 2,157 lines. What stands where:
> 1-697 before the first section: 0 blocks, 0 `if`
> 698-714 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 715-916 <LAND_GENERATION>: 10 blocks, 2 `if`
> 917-935 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 936-1266 <TERRAIN_GENERATION>: 41 blocks, 1 `if`
> 1267-1340 <CONNECTION_GENERATION>: 4 blocks, 0 `if`
> 1341-2157 <OBJECTS_GENERATION>: 70 blocks, 8 `if`
>   ... more ...
>   1717-1722 create_object COMMON_STRAGGELR_C
>   1727-1738 create_object STONE
>   1739-1750 create_object GOLD
>   1752-1762 create_object HILL_SHEEP
>   1763-1773 create_object HILL_DEER
>   1774-1788 if NOMAD_VERSION / else: HILL_PREDATOR
>   1790-1795 create_object HILL_TREE
>   1796-1802 create_object HILL_TOP_TREE
>   1807-1818 create_object LOWLAND_FORAGE
>   1819-1830 create_object GOLD
>   1832-1843 create_object LOWLAND_SHEEP
>   1844-1855 create_object LOWLAND_DEER
>   1856-1863 create_object LOWLAND_BOAR
>   1864-1877 if NOMAD_VERSION / else: LOWLAND_PREDATOR
>   1879-1884 create_object LOWLAND_STRAGGELR_A
>   1885-1890 create_object LOWLAND_STRAGGELR_B
>   1891-1896 create_object LOWLAND_STRAGGELR_C
>   1901-1912 create_object GOLD
>   1913-1924 create_object STONE
>   1925-1936 create_object OTHER_NEUTRAL_FORAGE
>   1938-1949 create_object OTHER_NEUTRAL_SHEEP
>   1950-1961 create_object OTHER_NEUTRAL_DEER
>   1962-1969 create_object OTHER_NEUTRAL_BOAR
>   1970-1983 if NOMAD_VERSION / else: OTHER_NEUTRAL_PREDATOR
>   1985-1990 create_object COMMON_STRAGGELR_A
>   1991-1996 create_object COMMON_STRAGGELR_B
>   1997-2002 create_object COMMON_STRAGGELR_C
>   2007-2018 create_object SWAMP_FORAGE
>   2020-2027 create_object ONGRID_PLACEHOLDER_1
>   2029-2040 create_object DLC_GOOSE
>   2041-2048 create_object BOAR
>   2049-2062 if NOMAD_VERSION / else: SWAMP_PREDATOR
>   2064-2069 create_object SWAMP_FOREST_UPGRADE
>   2074-2079 create_object SHORE_FISH
>   2081-2087 create_object GREAT_FISH_TYPE
>   2089-2094 create_object STANDARD_FISH_TYPE
>   2096-2107 if NOMAD_VERSION / else: COMMON_CROCODILE
>   2109-2117 create_object DLC_GOOSE
>   2118-2126 create_object DLC_GOOSE
>   2127-2135 create_object DLC_GOOSE
>   2138-2141 create_object BIRD_TYPE_A
>   2142-2145 create_object BIRD_TYPE_B
>   2146-2149 create_object BIRD_TYPE_C
>   2150-2153 create_object BIRD_TYPE_D
>   2154-2157 create_object BIRD_TYPE_E
>
> Names that exist: TOO_MANY_PLAYERS, ONGRID_PLACEHOLDER_1 = 278, REED_TREE = 1350, REED_SHALLOWS = 90, BEACH_WHITE = 53, SWAMP_FOREST = 55, SWAMP_TERRAIN = 54, RIVER_TERRAIN = 58, LAKE_TERRAIN = 1, BIRD_TYPE_E = 1305, BIRD_TYPE_D = 1056, BIRD_TYPE_C = 1028, BIRD_TYPE_B = 96, BIRD_TYPE_A = 96, GREAT_FISH_TYPE = 450, STANDARD_FISH_TYPE = 456.
>
> Actor areas that are taken: 1 (VILLAGER), 2 (HORSE), 3 (KING).
>
> Lines 2074 to 2079:
> ```rms
> create_object SHORE_FISH {
>   number_of_groups 10
>   set_scaling_to_map_size
>   set_gaia_object_only
>   temp_min_distance_group_placement 5
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_groups` was 10 and is now 20. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

Instead of lines 2074 to 2079:
```rms
create_object SHORE_FISH {
  number_of_groups 20
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 5
}
```

---

### 171

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want fewer but larger woods. Look at `FOREST`.
>
> The script has 13,691 characters in 674 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-28 <LAND_GENERATION>: 2 blocks, 0 `if`
> 29-82 <TERRAIN_GENERATION>: 4 blocks, 1 `if`
>   33-41 create_terrain FOREST
>   45-52 create_terrain DIRT
>   56-64 create_terrain PINE_FOREST
>   68-75 create_terrain GRASS3
>   75 #define STANDARD_RESOURCES
>   76-78 if TINY_MAP / SMALL_MAP
>   79 #define TEAM_RANDOM
> 83-674 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 33 to 41:
> ```rms
> create_terrain FOREST
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 12
>   number_of_clumps 10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 10 and is now 3. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 33 to 41:
```rms
create_terrain FOREST
{
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 12
  number_of_clumps 3
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 172

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little land of their own.
>
> The script has 13,533 characters in 709 lines. What stands where:
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-40 <LAND_GENERATION>: 3 blocks, 0 `if`
>   10 base_terrain WATER
>   12-20 create_player_lands
>   22-31 create_land
>   33-38 create_land
> 41-63 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
> 64-694 <OBJECTS_GENERATION>: 21 blocks, 17 `if`
> 695-709 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, ISLAND_DECENT, STARDOM.
>
> Lines 12 to 20:
> ```rms
> create_player_lands
> {
>   terrain_type GRASS2
>   land_percent 18
>   base_size 16
>   border_fuzziness 15
>   clumping_factor 15
>   other_zone_avoidance_distance 20
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 18 and is now 28. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

Instead of lines 12 to 20:
```rms
create_player_lands
{
  terrain_type GRASS2
  land_percent 28
  base_size 16
  border_fuzziness 15
  clumping_factor 15
  other_zone_avoidance_distance 20
}
```

---

### 173

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want 10 to 14 cliffs.
>
> The script has 21,023 characters in 1,012 lines. What stands where:
> 2-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-83 <LAND_GENERATION>: 3 blocks, 1 `if`
> 84-221 <TERRAIN_GENERATION>: 2 blocks, 4 `if`
> 222-241 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 242-261 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 262-272 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>   264 min_number_of_cliffs 5
>   265 max_number_of_cliffs 8
>   266 min_length_of_cliff 4
>   267 max_length_of_cliff 10
>   268 cliff_curliness 10
>   269 min_distance_cliffs 3 #define STANDARD_RESOURCES #define TEA
> 273-1012 <OBJECTS_GENERATION>: 24 blocks, 30 `if`
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Lines 264 to 265:
> ```rms
> min_number_of_cliffs 5
> max_number_of_cliffs 8
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Now there are 10 to 14. The second number is 15 on purpose: **the greatest number is never reached**, so one writes one more than one wants. Cliffs do not grow with the map.

Instead of lines 264 to 265:
```rms
min_number_of_cliffs 10
max_number_of_cliffs 15
```

---

### 174

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Set the circle of the players to 43 percent.
>
> The script has 1,318 characters in 85 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-16 <LAND_GENERATION>: 1 blocks, 0 `if`
>   8 base_terrain GRASS
>   9-15 create_player_lands
> 17-64 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
> 65-85 <OBJECTS_GENERATION>: 2 blocks, 1 `if`
>
> Lines 9 to 15:
> ```rms
> create_player_lands
> {
>     terrain_type GRASS
>     number_of_tiles 100
>   base_size 22
>   circle_radius 40 0
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `circle_radius` was 40 and is now 43: percent of the map's width, from the middle to each player. So they stand nearer to the edge, and the middle grows.

Instead of lines 9 to 15:
```rms
create_player_lands
{
    terrain_type GRASS
    number_of_tiles 100
  base_size 22
  circle_radius 43 0
}
```

---

### 175

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `SPAWN_FOREST` from 8 to 5 percent.
>
> The script has 27,315 characters in 1,102 lines. What stands where:
> 1-86 before the first section: 0 blocks, 2 `if`
> 87-105 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 106-514 <LAND_GENERATION>: 3 blocks, 9 `if`
> 515-533 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 534-539 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 540-795 <TERRAIN_GENERATION>: 54 blocks, 0 `if`
>   541 #include_drs includes/colour.inc
>   542 color_correction COLOUR_MOOD
>   544 create_terrain RESTRICTIVE_TERRAIN
>   545 create_terrain RESTRICTIVE_TERRAIN
>   546 create_terrain RESTRICTIVE_TERRAIN
>   547 create_terrain RESTRICTIVE_TERRAIN
>   548 create_terrain RESTRICTIVE_TERRAIN
>   549 create_terrain RESTRICTIVE_TERRAIN
>   550 create_terrain RESTRICTIVE_TERRAIN
>   551 create_terrain RESTRICTIVE_TERRAIN
>   552 create_terrain RESTRICTIVE_TERRAIN
>   553 create_terrain RESTRICTIVE_TERRAIN
>   554 create_terrain RESTRICTIVE_TERRAIN
>   555 create_terrain RESTRICTIVE_TERRAIN
>   556 create_terrain RESTRICTIVE_TERRAIN
>   557 create_terrain RESTRICTIVE_TERRAIN
>   558 create_terrain RESTRICTIVE_TERRAIN
>   559 create_terrain RESTRICTIVE_TERRAIN
>   561-568 create_terrain GLACIER_TERRAIN
>   570-579 create_terrain WATER_SHALLOW
>   581-590 create_terrain WATER_SHALLOW
>   592-598 create_terrain SPAWN_TERRAIN
>   600-608 create_terrain SPAWN_FOREST
>   610-616 create_terrain SPAWN_FOREST_VARIATION
>   618-626 create_terrain RESTRICTIVE_TERRAIN
>   628-635 create_terrain RESTRICTIVE_TERRAIN_BLEND
>   637-644 create_terrain RESTRICTIVE_TERRAIN
>   646-652 create_terrain WATER_SHALLOW
>   654-661 create_terrain WATER_MEDIUM
>   663-670 create_terrain PLACEHOLDER_TERRAIN_A
>   672-679 create_terrain WATER_SHALLOW
>   681-687 create_terrain WATER_MEDIUM
>   689-696 create_terrain PLACEHOLDER_TERRAIN_A
>   698-705 create_terrain WATER_SHALLOW
>   707-713 create_terrain WATER_MEDIUM
>   715-723 create_terrain SPAWN_BLEND_A
>   725-733 create_terrain SPAWN_BLEND_B
>   735-742 create_terrain ISLAND_TERRAIN_BLEND
>   744-750 create_terrain ISLAND_TERRAIN_BLEND
>   752-759 create_terrain SPAWN_TERRAIN
>   761 create_terrain WATER_SHALLOW
>   762 create_terrain WATER_SHALLOW
>   763 create_terrain WATER_SHALLOW
>   764 create_terrain WATER_SHALLOW
>   765 create_terrain WATER_SHALLOW
>   ... more ...
> 796-1102 <OBJECTS_GENERATION>: 6 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_PLAYER, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, HUNTABLE_GROUPS = 1, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_DISTANCE = 16, STONE_PRIMARY, STONE_PRIMARY_DISTANCE = 12, GOLD_TERTIARY, GOLD_TERTIARY_DISTANCE = 18, GOLD_SECONDARY, GOLD_SECONDARY_DISTANCE = 14.
>
> Actor areas that are taken: 1010 (GOLD), 1020 (STONE), 1100 (PREDATOR_A), 1200 (PLACEHOLDER_WATER_TILE), 1201 (PLACEHOLDER_WATER_TILE).
>
> Lines 600 to 608:
> ```rms
>   create_terrain SPAWN_FOREST
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 8
>     number_of_clumps 18
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 8 and is now 5. It is a share of the whole map, divided among the clumps, and only ground of `SPAWN_TERRAIN` can become wood.

Instead of lines 600 to 608:
```rms
  create_terrain SPAWN_FOREST
  {
    base_terrain SPAWN_TERRAIN
    land_percent 5
    number_of_clumps 18
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 2
  }
```

---

### 176

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Bring the berry bushes nearer to the towns.
>
> The script has 13,212 characters in 640 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-37 <LAND_GENERATION>: 2 blocks, 0 `if`
> 38-50 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 51-640 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>   ... more ...
>   100-124 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   126-132 create_object DORADO
>   133-139 create_object TUNA
>   140-146 create_object SNAPPER
>   147-164 dice: 2 chances
>   166-172 create_object SHORE_FISH
>   173-179 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   181-199 create_object DORADO
>   200-218 create_object TUNA
>   219-237 create_object SNAPPER
>   238-279 dice: 2 chances
>   281-287 create_object SHORE_FISH
>   288-293 create_object RELIC
>   294-297 dice: AMERICANSTYLE, EUROPEANSTYLE
>   299-307 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   309-311 if SPLITNOMAD / STANDARD_RESOURCES
>   313-328 if DEATH_MATCH / else
>   330-332 if SPLITNOMAD / STANDARD_RESOURCES
>   334-357 if DEATH_MATCH / else
>   359-361 if SPLITNOMAD / STANDARD_RESOURCES
>   363-377 if DEATH_MATCH / else
>   379-381 if SPLITNOMAD / STANDARD_RESOURCES
>   383-397 if DEATH_MATCH / else
>   399-401 if SPLITNOMAD / STANDARD_RESOURCES
>   403-415 if DEATH_MATCH / else
>   417-419 if SPLITNOMAD / STANDARD_RESOURCES
>   421-426 create_object SCOUT for every player
>   428-437 create_object SHEEP for every player
>   439-448 create_object SHEEP for every player
>   450-459 create_object SHEEP for every player
>   461-470 create_object DEER for every player
>   472-481 create_object BOAR for every player
>   483-492 create_object BOAR for every player
>   495-506 create_object GOLD for every player
>   509-520 create_object GOLD for every player
>   522-534 create_object GOLD for every player
>   537-548 create_object STONE for every player
>   551-563 create_object STONE for every player
>   566-576 create_object FORAGE for every player
>   577-589 if LARGE_MAP: FORAGE
>   591-603 if HUGE_MAP: FORAGE
>   605-617 if GIGANTIC_MAP: FORAGE
>   620 #define PINE__
>   623-631 create_object PINE_FOREST_TREE for every player
>   632-640 create_object PINE_FOREST_TREE for every player
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 566 to 576:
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

**Vitruvius:** The ring was 10 to 12 tiles and is now 7 to 9. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 566 to 576:
```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    7
  max_distance_to_players    9
  min_distance_group_placement  6
}
```

---

### 177

> **They ask:** Make these stone piles richer, but not more of them.
>
> > *[Map of 10,301 characters, whole in the lesson itself.]*

**Vitruvius:** `resource_delta 200` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it. The number is my choice; change it as you like.

This goes out:

```rms
create_object STONE
{
  number_of_objects          5
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    14
  max_distance_to_players    18
  min_distance_group_placement  7
  max_distance_to_other_zones  7
}
```

and this comes in:

```rms
create_object STONE
{
  number_of_objects          5
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    14
  max_distance_to_players    18
  min_distance_group_placement  7
  max_distance_to_other_zones  7
  resource_delta 200
}
```

All else stays as it was. I have read it, not played it.

---

### 178

> **They ask:** More hills, but the same ground for all of them together.
>
> > *[Map of 12,365 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_clumps` was 25 and is now 50. `number_of_tiles` stays and is divided among them, so each hill is smaller now. `set_scale_by_groups` raises the number of hills on larger maps, but not the ground they share. The number is my choice; change it as you like.

This goes out:

```rms
create_elevation 7 {
  base_terrain GRASS
  number_of_tiles 666
  number_of_clumps 25
  set_scale_by_size
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 7 {
  base_terrain GRASS
  number_of_tiles 666
  number_of_clumps 50
  set_scale_by_size
  set_scale_by_groups
}
```

All else stays as it was. I have read it, not played it.

---

### 179

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `PALM_DESERT` 12 tiles away from the middle of the towns.
>
> The script has 16,689 characters in 692 lines. What stands where:
> 4-71 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 72-244 <LAND_GENERATION>: 1 blocks, 8 `if`
> 245-247 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 248-375 <TERRAIN_GENERATION>: 18 blocks, 0 `if`
>   250-255 create_terrain DLC_MANGROVESHALLOW
>   257-262 create_terrain DLC_JUNGLEGRASS
>   264-269 create_terrain BEACH_SAND
>   270-275 create_terrain DESERT
>   276-283 create_terrain PALM_DESERT
>   285-290 create_terrain DESERT
>   291-296 create_terrain DIRT2
>   297-303 create_terrain DIRT2
>   305-311 create_terrain WET_BEACH
>   313-319 create_terrain DLC_MANGROVEFOREST
>   322-328 create_terrain WATER
>   329-334 create_terrain WATER
>   335-341 create_terrain MED_WATER
>   342-347 create_terrain MED_WATER
>   348-354 create_terrain DEEP_WATER
>   355-360 create_terrain DEEP_WATER
>   361-367 create_terrain DLC_WATER4
>   368-373 create_terrain DLC_WATER4
> 376-385 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 386-692 <OBJECTS_GENERATION>: 29 blocks, 1 `if`
>
> Names that exist: ISLAND4, ISLAND3, ISLAND2, ISLAND1, 4ISLANDS, 2OR4ISLANDS, OFFSET90, OFFSET80, OFFSET70, OFFSET60, OFFSET50, OFFSET40, OFFSET30, OFFSET20, OFFSET10, OFFSET00.
>
> Actor areas that are taken: 4 (ONGRID_PLACEHOLDER), 5 (ONGRID_PLACEHOLDER), 6 (ONGRID_PLACEHOLDER), 12 (ONGRID_PLACEHOLDER), 11 (ONGRID_PLACEHOLDER), 3 (SEA_TOWER).
>
> Lines 276 to 283:
> ```rms
> create_terrain PALM_DESERT {
>   base_terrain BEACH_SAND
>   land_percent 1
>   number_of_clumps 12
>   set_scale_by_groups
>   spacing_to_other_terrain_types 3
>   terrain_mask 2
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 276 to 283:
```rms
create_terrain PALM_DESERT {
  base_terrain BEACH_SAND
  land_percent 1
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 3
  terrain_mask 2
  set_avoid_player_start_areas 12
}
```

---

### 180

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The water has too many shore fishs. Bring the berry bushes farther from the towns.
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
> Lines 350 to 356:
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

**Vitruvius:** - **`create_object SHORE_FISH`:** `number_of_objects` was 25 and is now 12. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.
- **`create_object FORAGE`:** the ring was 10 to 12 tiles and is now 14 to 16. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 350 to 356:
```rms
create_object SHORE_FISH
{
  number_of_objects 12
     set_scaling_to_map_size
     min_distance_group_placement 5
     set_gaia_object_only
}
```

Instead of lines 545 to 556:
```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    14
  max_distance_to_players    16
  min_distance_group_placement  6
  max_distance_to_other_zones 7
}
```

---

### 181

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 5 berry bushes here, not 6. Bring the boars farther from the towns.
>
> The script has 22,632 characters in 712 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-18 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 19-30 <LAND_GENERATION>: 1 blocks, 0 `if`
> 31-45 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 46-195 <TERRAIN_GENERATION>: 73 blocks, 0 `if`
> 196-211 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 212-712 <OBJECTS_GENERATION>: 31 blocks, 1 `if`
>   214-221 create_object BLANKOBJECT
>   222-229 create_object BLANKOBJECT
>   230-238 create_object BLANKOBJECT
>   239-247 create_object BLANKOBJECT
>   249-255 create_object DLC_FERN_PATCH
>   257-261 create_object GRASS_GREEN
>   266-269 create_object TOWN_CENTER for every player
>   271-277 create_object VILLAGER for every player
>   279-285 create_object SCOUT for every player
>   287-309 if REGICIDE: KING, VILLAGER, CASTLE
>   312-325 create_object FORAGE for every player
>   328-342 create_object GOLD for every player
>   345-359 create_object GOLD for every player
>   362-384 create_object GOLD for every player
>   387-403 create_object STONE for every player
>   406-430 create_object STONE for every player
>   433-441 create_object DLC_WATERBUFFALO for every player
>   444-464 create_object DLC_WATERBUFFALO for every player
>   465-484 create_object DLC_WATERBUFFALO for every player
>   486-496 create_object BOAR for every player
>   498-524 create_object DEER for every player
>   526-536 create_object DLC_TIGER for every player
>   539-547 create_object PALMTREE for every player
>   548-556 create_object PALMTREE for every player
>   561-585 create_object RELIC
>   588-618 create_object ONGRID_PLACEHOLDER
>   621-656 create_object ONGRID_PLACEHOLDER
>   659-672 create_object DLC_TIGER
>   674-684 create_object ONGRID_PLACEHOLDER
>   685-695 create_object ONGRID_PLACEHOLDER
>   696-706 create_object ONGRID_PLACEHOLDER
>   709-712 create_object MACAW
>
> Names that exist: GRASS_GREEN = 1358, BLANKOBJECT = 647, ONGRID_PLACEHOLDER = 278, UNDERBRUSH_DLC_RAINFOREST = 77, UNDERBRUSH_LEAVES = 71, PLACEHOLDER_1 = 69, PLACEHOLDER_2 = 68, RICE_FARM_66% = 67.
>
> Actor areas that are taken: 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Lines 312 to 325:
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
> Lines 486 to 496:
> ```rms
> create_object BOAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   min_distance_to_players 14
>   max_distance_to_players 18
>   set_circular_placement
>   min_distance_group_placement 2
>   temp_min_distance_group_placement 6
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object FORAGE`:** `number_of_objects` was 6 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object BOAR`:** the ring was 14 to 18 tiles and is now 20 to 24. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

Instead of lines 312 to 325:
```rms
create_object FORAGE {
  number_of_objects 5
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

Instead of lines 486 to 496:
```rms
create_object BOAR {
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  min_distance_to_players 20
  max_distance_to_players 24
  set_circular_placement
  min_distance_group_placement 2
  temp_min_distance_group_placement 6
}
```

---

### 182

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `FOREST` from 15 to 13 percent.
>
> The script has 22,803 characters in 1,065 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-30 <LAND_GENERATION>: 1 blocks, 0 `if`
> 31-121 <TERRAIN_GENERATION>: 4 blocks, 1 `if`
>   32-92 if TINY_MAP / MEDIUM_MAP / else: GRASS3, PINE_FOREST
>   94-103 create_terrain FOREST
>   104-110 create_terrain PINE_FOREST
>   111-115 create_terrain GRASS
>   116-120 create_terrain GRASS
> 122-125 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 126-982 <OBJECTS_GENERATION>: 28 blocks, 29 `if`
> 983-1065 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 94 to 103:
> ```rms
> create_terrain FOREST
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 4
>   land_percent 15
>      number_of_clumps 15
>      clumping_factor 25
>      set_avoid_player_start_areas
>      set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 15 and is now 13. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

Instead of lines 94 to 103:
```rms
create_terrain FOREST
{
  base_terrain GRASS
  spacing_to_other_terrain_types 4
  land_percent 13
     number_of_clumps 15
     clumping_factor 25
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

---

### 183

> **They ask:** The relics lie in a heap. Scatter them.
>
> > *[Map of 4,942 characters, whole in the lesson itself.]*

**Vitruvius:** `temp_min_distance_group_placement` was 20 and is now 32. It keeps the relics apart from each other, and troubles nothing that is placed later. The number is my choice; change it as you like.

This goes out:

```rms
create_object RELIC
{
terrain_to_place_on DIRT3
number_of_objects 5
temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
terrain_to_place_on DIRT3
number_of_objects 5
temp_min_distance_group_placement 32
}
```

All else stays as it was. I have read it, not played it.

---

### 184

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep the relics 30 tiles apart.
>
> The script has 21,201 characters in 1,015 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-135 <LAND_GENERATION>: 2 blocks, 6 `if`
> 136-162 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 163-236 <ELEVATION_GENERATION>: 0 blocks, 7 `if`
> 237-1015 <OBJECTS_GENERATION>: 18 blocks, 25 `if`
>   ... more ...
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
>   906-929 if DEATH_MATCH / else
>   931-933 if SPLITNOMAD / STANDARD_RESOURCES
>   935-949 if DEATH_MATCH / else
>   951-953 if SPLITNOMAD / STANDARD_RESOURCES
>   955-969 if DEATH_MATCH / else
>   971-973 if SPLITNOMAD / STANDARD_RESOURCES
>   975-987 if DEATH_MATCH / else
>   989-991 if SPLITNOMAD / STANDARD_RESOURCES
>   994-1002 create_object OAKTREE for every player
>   1004-1015 create_object OAKTREE for every player
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Lines 860 to 865:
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

**Vitruvius:** `temp_min_distance_group_placement` was 20 and is now 30. It keeps the relics apart from each other, and troubles nothing that is placed later.

Instead of lines 860 to 865:
```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     25
   temp_min_distance_group_placement 30
}
```

---

### 185

> **They ask:** The hills should rise at most 2 steps, not 7.
>
> > *[Map of 12,365 characters, whole in the lesson itself.]*

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 7 and is now 2.

This goes out:

```rms
create_elevation 7 {
  base_terrain GRASS
  number_of_tiles 666
  number_of_clumps 25
  set_scale_by_size
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 2 {
  base_terrain GRASS
  number_of_tiles 666
  number_of_clumps 25
  set_scale_by_size
  set_scale_by_groups
}
```

All else stays as it was. I have read it, not played it.

---

### 186

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Each pile of this gold should hold 100 more.
>
> The script has 16,689 characters in 692 lines. What stands where:
> 4-71 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 72-244 <LAND_GENERATION>: 1 blocks, 8 `if`
> 245-247 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 248-375 <TERRAIN_GENERATION>: 18 blocks, 0 `if`
> 376-385 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 386-692 <OBJECTS_GENERATION>: 29 blocks, 1 `if`
>   390-395 create_object ONGRID_PLACEHOLDER
>   396-401 create_object ONGRID_PLACEHOLDER
>   402-407 create_object ONGRID_PLACEHOLDER
>   409-414 create_object ONGRID_PLACEHOLDER
>   415-420 create_object ONGRID_PLACEHOLDER
>   422-430 create_object DOCK
>   432-444 create_object SEA_TOWER
>   446-454 create_object SEA_WALL
>   456-463 create_object CITY_WALL
>   465-472 create_object SEA_WALL
>   474-480 create_object FORTRESS_CASTLE
>   481-487 create_object HOUSE_I
>   488-494 create_object DLC_FENCE
>   498-501 create_object TOWN_CENTER for every player
>   503-509 create_object VILLAGER for every player
>   511-517 create_object SCOUT for every player
>   519-541 if REGICIDE: KING, VILLAGER, CASTLE
>   543-552 create_object OAKTREE for every player
>   554-566 create_object RELIC for every player
>   568-579 create_object DLC_ORANGEBUSH for every player
>   581-595 create_object GOLD for every player
>   597-611 create_object STONE for every player
>   613-622 create_object DLC_PIG for every player
>   624-637 create_object DLC_GOOSE for every player
>   639-649 create_object JAVELINA for every player
>   651-658 create_object PALMTREE for every player
>   659-666 create_object PALMTREE for every player
>   668-677 create_object MARLIN1
>   679-686 create_object DORADO
>   689-692 create_object MACAW
>
> Names that exist: ISLAND4, ISLAND3, ISLAND2, ISLAND1, 4ISLANDS, 2OR4ISLANDS, OFFSET90, OFFSET80, OFFSET70, OFFSET60, OFFSET50, OFFSET40, OFFSET30, OFFSET20, OFFSET10, OFFSET00.
>
> Actor areas that are taken: 4 (ONGRID_PLACEHOLDER), 5 (ONGRID_PLACEHOLDER), 6 (ONGRID_PLACEHOLDER), 12 (ONGRID_PLACEHOLDER), 11 (ONGRID_PLACEHOLDER), 3 (SEA_TOWER).
>
> Lines 581 to 595:
> ```rms
> create_object GOLD {
>   number_of_objects 3
>   number_of_groups 3
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 11
>   max_distance_to_players 17
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 2
>   temp_min_distance_group_placement 13
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `resource_delta 100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

Instead of lines 581 to 595:
```rms
create_object GOLD {
  number_of_objects 3
  number_of_groups 3
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 17
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 4
  avoid_forest_zone 2
  temp_min_distance_group_placement 13
  resource_delta 100
}
```

---

### 187

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A few more berry bushes for every player.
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

**Vitruvius:** `number_of_objects` was 9 and is now 11. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 1442 to 1453:
```rms
  create_object FORAGE
  {
    number_of_objects            11
    group_placement_radius          3
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players          12
    max_distance_to_players          14
    min_distance_group_placement      4
    max_distance_to_other_zones        3
  }
```

---

### 188

> **They ask:** Make these gold piles richer, but not more of them.
>
> > *[Map of 12,365 characters, whole in the lesson itself.]*

**Vitruvius:** `resource_delta 200` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it. The number is my choice; change it as you like.

This goes out:

```rms
create_object GOLD {
  number_of_objects 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  min_distance_group_placement 5
  max_distance_to_other_zones 5
  terrain_to_place_on GRASS2
}
```

and this comes in:

```rms
create_object GOLD {
  number_of_objects 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  min_distance_group_placement 5
  max_distance_to_other_zones 5
  terrain_to_place_on GRASS2
  resource_delta 200
}
```

All else stays as it was. I have read it, not played it.

---

### 189

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players start too near to the middle.
>
> The script has 15,860 characters in 699 lines. What stands where:
> 1-13 before the first section: 0 blocks, 0 `if`
> 14-19 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 20-50 <LAND_GENERATION>: 2 blocks, 0 `if`
>   22 base_terrain GRASS
>   24-35 create_player_lands
>   38-48 create_land
> 51-211 <TERRAIN_GENERATION>: 23 blocks, 0 `if`
> 212-269 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 270-699 <OBJECTS_GENERATION>: 29 blocks, 1 `if`
>
> Names that exist: UNDERBRUSH_LEAVES = 71, UNDERBRUSH_JUNGLE = 77, GRASS_JUNGLE = 83, GRAVEL_DESERT = 102, GRAVEL_DRY = 70, GRAVEL_WET = 81, BEACH_WET = 80, BEACH_DRY = 79, GRASS_CLIFFS = 16.
>
> Lines 24 to 35:
> ```rms
> create_player_lands {
>   terrain_type GRASS_CLIFFS
>   land_percent 10
>   base_size 8
>   top_border 10
>   right_border 10
>   left_border 10
>   bottom_border 10
>   border_fuzziness 2
>   circle_radius 41 0
>   zone 1
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `circle_radius` was 41 and is now 44: percent of the map's width, from the middle to each player. So they stand nearer to the edge, and the middle grows. The number is my choice; change it as you like.

Instead of lines 24 to 35:
```rms
create_player_lands {
  terrain_type GRASS_CLIFFS
  land_percent 10
  base_size 8
  top_border 10
  right_border 10
  left_border 10
  bottom_border 10
  border_fuzziness 2
  circle_radius 44 0
  zone 1
}
```

---

### 190

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Sometimes `MIDDLE_FOREST` grows right beside my Town Center. Stop that.
>
> The script has 82,141 characters in 2,201 lines. What stands where:
> 1-287 before the first section: 0 blocks, 2 `if`
> 288-304 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 305-521 <LAND_GENERATION>: 130 blocks, 2 `if`
> 522-558 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 559-562 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 563-1498 <TERRAIN_GENERATION>: 108 blocks, 0 `if`
>   ... more ...
>   1129 if COLLAPSE
>     1130-1136 create_terrain MIDDLE_EDGE
>     1138-1144 create_terrain MIDDLE_EDGE
>     1146-1152 create_terrain MIDDLE_EDGE
>     1154-1160 create_terrain MIDDLE_EDGE
>     1162-1168 create_terrain MIDDLE_EDGE
>     1170-1176 create_terrain MIDDLE_EDGE
>     1178-1184 create_terrain MIDDLE_EDGE
>     1186-1192 create_terrain MIDDLE_EDGE
>     1194-1200 create_terrain MIDDLE_EDGE
>     1202-1208 create_terrain MIDDLE_EDGE
>     1210-1216 create_terrain MIDDLE_EDGE
>     1218-1224 create_terrain MIDDLE_EDGE
>     1226-1232 create_terrain MIDDLE_EDGE
>     1234-1240 create_terrain MIDDLE_EDGE
>     1242-1248 create_terrain MIDDLE_EDGE
>     1250-1256 create_terrain MIDDLE_EDGE
>     1258-1264 create_terrain MIDDLE_EDGE
>     1266-1272 create_terrain MIDDLE_EDGE
>     1274-1280 create_terrain MIDDLE_EDGE
>     1282-1288 create_terrain MIDDLE_EDGE
>     1290-1296 create_terrain MIDDLE_EDGE
>     1298-1304 create_terrain MIDDLE_EDGE
>     1306-1312 create_terrain MIDDLE_EDGE
>     1314-1320 create_terrain MIDDLE_EDGE
>   1321 endif of COLLAPSE
>   1323-1331 create_terrain MIDDLE_FOREST
>   1333-1340 create_terrain MIDDLE_BLEND_A
>   1342-1349 create_terrain MIDDLE_BLEND_D
>   1351-1358 create_terrain MIDDLE_BLEND_E
>   1360-1367 create_terrain MIDDLE_BLEND_F
>   1369-1376 create_terrain MIDDLE_BLEND_G
>   1378-1385 create_terrain MIDDLE_BLEND_B
>   1387-1394 create_terrain MIDDLE_BLEND_C
>   1396-1403 create_terrain MIDDLE_EDGE
>   1405-1413 create_terrain BASE_FOREST
>   1415-1423 create_terrain BASE_BLEND_A
>   1425-1434 create_terrain BASE_BLEND_B
>   1436-1445 create_terrain BASE_BLEND_C
>   1447-1455 create_terrain BASE_BLEND_D
>   1457-1463 create_terrain SPAWN_FADE
>   1465-1471 create_terrain SPAWN_BLEND
>   1473-1479 create_terrain CIRCLE_TERRAIN_VARIATION
>   1481-1488 create_terrain BASE_TERRAIN
>   1490-1497 create_terrain CIRCLE_TERRAIN
> 1499-2201 <OBJECTS_GENERATION>: 16 blocks, 13 `if`
>
> Names that exist: AESTHETICS, LIMITED_LUMBER_CAMPS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, STRAGGLER_GROUPS = 16, LUREABLE_SPACING = 12, LUREABLE_DISTANCE = 12, HUNTABLE_SMALL_CAA_A = 7000, HUNTABLE_CAA_A = 7000, HUNTABLE_SMALL_DISTANCE = 12, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_DISTANCE = 12, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 4.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1045 (HUNTABLE_B), 1500 (RELIC), 8000 (PAGODA_B), 8001 (RUGS), 8002 (BARRELS), 8004 (PLANT_WEEDS), 8003 (ROCK), 0 (STUMP).
>
> Lines 1323 to 1331:
> ```rms
>   create_terrain MIDDLE_FOREST
>   {
>     base_terrain MIDDLE_TERRAIN
>     number_of_tiles 32
>     number_of_clumps 4
>     set_scale_by_groups
>     spacing_to_other_terrain_types 4
>     terrain_mask 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition. The number is my choice; change it as you like.

Instead of lines 1323 to 1331:
```rms
  create_terrain MIDDLE_FOREST
  {
    base_terrain MIDDLE_TERRAIN
    number_of_tiles 32
    number_of_clumps 4
    set_scale_by_groups
    spacing_to_other_terrain_types 4
    terrain_mask 2
    set_avoid_player_start_areas 12
  }
```

---

### 191

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills should rise at most 4 steps, not 7.
>
> The script has 12,670 characters in 631 lines. What stands where:
> 1-7 before the first section: 0 blocks, 0 `if`
> 8-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-23 <LAND_GENERATION>: 1 blocks, 0 `if`
> 24-109 <TERRAIN_GENERATION>: 8 blocks, 0 `if`
> 110-609 <OBJECTS_GENERATION>: 23 blocks, 16 `if`
> 610-621 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   612-619 create_elevation 7
> 622-631 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Lines 612 to 619:
> ```rms
> create_elevation        7
> {
>   base_terrain                MED_WATER
>   number_of_clumps     14
>   number_of_tiles     1200
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 7 and is now 4.

Instead of lines 612 to 619:
```rms
create_elevation        4
{
  base_terrain                MED_WATER
  number_of_clumps     14
  number_of_tiles     1200
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 192

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Each pile of this gold should hold 100 less.
>
> The script has 5,827 characters in 340 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-34 <LAND_GENERATION>: 2 blocks, 0 `if`
> 35-64 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 65-330 <OBJECTS_GENERATION>: 22 blocks, 1 `if`
>   67-75 create_object PALMTREE for every player
>   77-85 create_object PALMTREE for every player
>   87-94 create_object TOWN_CENTER for every player
>   96-102 create_object VILLAGER for every player
>   104-110 create_object SCOUT for every player
>   112-136 if REGICIDE: VILLAGER, KING, CASTLE
>   138-146 create_object SHEEP for every player
>   148-157 create_object SHEEP for every player
>   159-169 create_object DEER for every player
>   171-182 create_object FORAGE for every player
>   184-195 create_object GOLD for every player
>   197-208 create_object STONE for every player
>   210-217 create_object SHORE_FISH
>   219-227 create_object DORADO
>   229-237 create_object SALMON
>   239-247 create_object MARLIN1
>   249-260 create_object SHEEP
>   262-272 create_object DEER
>   274-285 create_object GOLD
>   287-298 create_object STONE
>   300-311 create_object FORAGE
>   313-322 create_object WOLF
>   324-329 create_object RELIC
> 331-340 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Lines 184 to 195:
> ```rms
> create_object GOLD
> {
> number_of_objects 7
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_place_for_every_player
> min_distance_to_players 11
> max_distance_to_players 15
> min_distance_group_placement 4
> max_distance_to_other_zones 3
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `resource_delta -100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.

Instead of lines 184 to 195:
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
resource_delta -100
}
```

---

### 193

> **They ask:** Keep `PALM_DESERT` 10 tiles away from the middle of the towns. Bring the berry bushes farther from the towns.
>
> > *[Map of 10,131 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_terrain PALM_DESERT`:** `set_avoid_player_start_areas 10` keeps this wood about 10 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.
- **`create_object FORAGE`:** the ring was 10 to 12 tiles and is now 13 to 15. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

**1.** This goes out:

```rms
create_terrain PALM_DESERT
{
  base_terrain BEACH
  land_percent 1
  number_of_clumps 32
  set_scale_by_groups
}
```

and this comes in:

```rms
create_terrain PALM_DESERT
{
  base_terrain BEACH
  land_percent 1
  number_of_clumps 32
  set_scale_by_groups
  set_avoid_player_start_areas 10
}
```

**2.** This goes out:

```rms
create_object FORAGE
{
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 15
}
```

All else stays as it was. I have read it, not played it.

---

[Next page](tune_v1_10.md)
