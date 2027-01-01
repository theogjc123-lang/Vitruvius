# For the next class: small wishes about a real map, number by number, page 4 of 30

### 65

> **They ask:** The players have too little land of their own. More hills, but the same ground for all of them together.
>
> > *[Map of 12,685 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_player_lands`:** `land_percent` was 25 and is now 32. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.
- **`create_elevation 7`:** `number_of_clumps` was 15 and is now 30. `number_of_tiles` stays and is divided among them, so each hill is smaller now. The number is my choice; change it as you like.

**1.** This goes out:

```rms
create_player_lands
{
  terrain_type                     DIRT
  land_percent                       25
  base_size                           9
  border_fuzziness                   15
}
```

and this comes in:

```rms
create_player_lands
{
  terrain_type                     DIRT
  land_percent                       32
  base_size                           9
  border_fuzziness                   15
}
```

**2.** This goes out:

```rms
create_elevation        7
{
  base_terrain                DIRT
  number_of_clumps     15
  number_of_tiles     2000
  set_scale_by_groups
  set_scale_by_size
}
```

and this comes in:

```rms
create_elevation        7
{
  base_terrain                DIRT
  number_of_clumps     30
  number_of_tiles     2000
  set_scale_by_groups
  set_scale_by_size
}
```

All else stays as it was. I have read it, not played it.

---

### 66

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep `PALM_DESERT` 15 tiles away from the middle of the towns.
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
> Lines 195 to 204:
> ```rms
> create_terrain PALM_DESERT
> {
> base_terrain DESERT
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

**Vitruvius:** `set_avoid_player_start_areas 15` keeps this wood about 15 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition.

Instead of lines 195 to 204:
```rms
create_terrain PALM_DESERT
{
base_terrain DESERT
land_percent 2
number_of_clumps 10
clumping_factor 100
spacing_to_other_terrain_types 3
set_scale_by_groups
set_scale_by_size
set_avoid_player_start_areas 15
}
```

---

### 67

> **They ask:** The deer should lie 13 to 15 tiles from the town.
>
> > *[Map of 5,216 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 16 to 18 tiles and is now 13 to 15. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 16
max_distance_to_players 18
}
```

and this comes in:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 13
max_distance_to_players 15
}
```

All else stays as it was. I have read it, not played it.

---

### 68

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: A few more deer for every player.
>
> The script has 10,977 characters in 554 lines. What stands where:
> 1-3 before the first section: 0 blocks, 0 `if`
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-43 <LAND_GENERATION>: 2 blocks, 0 `if`
> 44-75 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 76-554 <OBJECTS_GENERATION>: 19 blocks, 16 `if`
>   84-90 create_object TOWN_CENTER for every player
>   92-97 create_object VILLAGER for every player
>   99-105 create_object SCOUT for every player
>   106-128 if REGICIDE: VILLAGER, KING, CASTLE
>   130-134 dice: RELICCOOL, RELICFEW, RELICBAD
>   136-166 create_object RELIC
>   171-181 create_object FORAGE for every player
>   183-192 create_object SHEEP for every player
>   194-203 create_object SHEEP for every player
>   205-214 create_object DEER for every player
>   216-225 create_object BOAR for every player
>   228-239 create_object GOLD for every player
>   242-253 create_object GOLD for every player
>   256-268 create_object GOLD for every player
>   271-282 create_object STONE for every player
>   285-297 create_object STONE for every player
>   298-310 if TINY_MAP: GOLD
>   312-323 if SMALL_MAP: GOLD
>   325-337 if MEDIUM_MAP: GOLD
>   339-351 if LARGE_MAP: GOLD
>   353-365 if HUGE_MAP: GOLD
>   367-379 if GIGANTIC_MAP: GOLD
>   381-393 if TINY_MAP: STONE
>   395-407 if SMALL_MAP: STONE
>   409-421 if MEDIUM_MAP: STONE
>   423-435 if LARGE_MAP: STONE
>   437-449 if HUGE_MAP: STONE
>   451-463 if GIGANTIC_MAP: STONE
>   465-477 if LARGE_MAP: FORAGE
>   479-491 if HUGE_MAP: FORAGE
>   493-505 if GIGANTIC_MAP: FORAGE
>   507-515 create_object JAGUAR for every player
>   517-527 create_object JAGUAR
>   529-537 create_object PALMTREE for every player
>   538-546 create_object PALMTREE for every player
>   548-554 create_object SHORE_FISH
>
> Names that exist: RELICBAD, RELICFEW, RELICCOOL, TURK_ATACAMA.
>
> Lines 205 to 214:
> ```rms
> create_object DEER
> {
> number_of_objects 4
> number_of_groups 1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 22
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 4 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 205 to 214:
```rms
create_object DEER
{
number_of_objects 5
number_of_groups 1
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 22
}
```

---

### 69

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `PINE_FOREST` should stand in 7 pieces, not 23.
>
> The script has 15,445 characters in 770 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-36 <LAND_GENERATION>: 1 blocks, 0 `if`
> 37-134 <TERRAIN_GENERATION>: 12 blocks, 0 `if`
>   39-44 create_terrain WATER
>   46-51 create_terrain WATER
>   53-58 create_terrain WATER
>   60-65 create_terrain WATER
>   67-72 create_terrain WATER
>   74-79 create_terrain WATER
>   81-86 create_terrain WATER
>   88-93 create_terrain WATER
>   97-103 create_terrain MED_WATER
>   105-111 create_terrain DEEP_WATER
>   113-121 create_terrain PINE_FOREST
>   123-131 create_terrain PALM_DESERT
>   131 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 135-770 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 113 to 121:
> ```rms
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 9
>   number_of_clumps 23
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 23 and is now 7. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 113 to 121:
```rms
create_terrain PINE_FOREST
{
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 9
  number_of_clumps 7
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 70

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want many small woods instead of a few large ones. Look at `STRAGGLER_FOREST`.
>
> The script has 201,570 characters in 7,206 lines. What stands where:
> 1-1913 before the first section: 0 blocks, 75 `if`
> 1914-2236 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2237-2416 <LAND_GENERATION>: 7 blocks, 2 `if`
> 2417-2449 <ELEVATION_GENERATION>: 4 blocks, 0 `if`
> 2450-3297 <TERRAIN_GENERATION>: 105 blocks, 2 `if`
>   ... more ...
>     2920-2925 create_terrain MEADOW_TERRAIN
>     2927-2932 create_terrain MEADOW_TERRAIN
>     2934-2939 create_terrain MEADOW_TERRAIN
>     2941-2946 create_terrain MEADOW_TERRAIN
>     2948-2953 create_terrain MEADOW_TERRAIN
>     2955-2960 create_terrain MEADOW_TERRAIN
>     2962-2967 create_terrain MEADOW_TERRAIN
>     2969-2974 create_terrain MEADOW_TERRAIN
>     2976-2981 create_terrain MEADOW_TERRAIN
>     2983-2988 create_terrain MEADOW_TERRAIN
>     2990-2995 create_terrain MEADOW_TERRAIN
>     2997-3002 create_terrain MEADOW_TERRAIN
>     3004-3009 create_terrain MEADOW_TERRAIN
>     3011-3016 create_terrain MEADOW_TERRAIN
>     3018-3023 create_terrain MEADOW_TERRAIN
>     3025-3030 create_terrain MEADOW_TERRAIN
>     3032-3037 create_terrain MEADOW_TERRAIN
>     3039-3044 create_terrain MEADOW_TERRAIN
>     3046-3051 create_terrain MEADOW_TERRAIN
>     3053-3058 create_terrain MEADOW_TERRAIN
>     3060-3065 create_terrain MEADOW_TERRAIN
>     3067-3072 create_terrain MEADOW_TERRAIN
>     3074-3079 create_terrain MEADOW_TERRAIN
>     3081-3086 create_terrain MEADOW_TERRAIN
>     3088-3093 create_terrain MEADOW_TERRAIN
>     3095-3100 create_terrain MEADOW_TERRAIN
>     3102-3107 create_terrain MEADOW_TERRAIN
>     3109-3114 create_terrain MEADOW_TERRAIN
>     3116-3121 create_terrain MEADOW_TERRAIN
>     3123-3128 create_terrain MEADOW_TERRAIN
>     3130-3135 create_terrain MEADOW_TERRAIN
>     3137-3142 create_terrain MEADOW_TERRAIN
>     3144-3149 create_terrain MEADOW_TERRAIN
>     3151-3156 create_terrain MEADOW_TERRAIN
>   3157 endif of COLLAPSE
>   3159-3167 create_terrain SLOPE_TERRAIN
>   3169-3175 create_terrain MEADOW_TERRAIN
>   3177-3184 create_terrain STRAGGLER_FOREST
>   3186-3194 create_terrain SPAWN_TERRAIN
>   3196-3204 create_terrain FARMLAND
>   3206-3213 create_terrain BASE_BLEND_A
>   3215-3222 create_terrain SNOW_LIGHT
>   3224-3231 create_terrain WATER_A
>   3233-3280 if KING_OT_HILL: PLACEHOLDER_TERRAIN, MIDDLE_BLEND, MIDDLE_TERRAIN
>   3282-3296 create_terrain MIDDLE_BLEND
> 3298-3308 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 3309-7206 <OBJECTS_GENERATION>: 129 blocks, 51 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, RANDOM_FOREST_SELECTION, NO_SECOND_FOREST.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (GRAVE), 501 (SHIPWRECK_B), 101 (RELIC).
>
> Lines 3177 to 3184:
> ```rms
>   create_terrain STRAGGLER_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 2
>     number_of_clumps 64
>     set_scale_by_groups
>     spacing_to_other_terrain_types 6
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 64 and is now 128. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 3177 to 3184:
```rms
  create_terrain STRAGGLER_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 2
    number_of_clumps 128
    set_scale_by_groups
    spacing_to_other_terrain_types 6
  }
```

---

### 71

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change the shore fishs from 10 to 5.
>
> The script has 62,026 characters in 2,159 lines. What stands where:
> 1-699 before the first section: 0 blocks, 0 `if`
> 700-716 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 717-918 <LAND_GENERATION>: 10 blocks, 2 `if`
> 919-937 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 938-1268 <TERRAIN_GENERATION>: 41 blocks, 1 `if`
> 1269-1342 <CONNECTION_GENERATION>: 4 blocks, 0 `if`
> 1343-2159 <OBJECTS_GENERATION>: 70 blocks, 8 `if`
>   ... more ...
>   1719-1724 create_object COMMON_STRAGGELR_C
>   1729-1740 create_object STONE
>   1741-1752 create_object GOLD
>   1754-1764 create_object HILL_SHEEP
>   1765-1775 create_object HILL_DEER
>   1776-1790 if NOMAD_VERSION / else: HILL_PREDATOR
>   1792-1797 create_object HILL_TREE
>   1798-1804 create_object HILL_TOP_TREE
>   1809-1820 create_object LOWLAND_FORAGE
>   1821-1832 create_object GOLD
>   1834-1845 create_object LOWLAND_SHEEP
>   1846-1857 create_object LOWLAND_DEER
>   1858-1865 create_object LOWLAND_BOAR
>   1866-1879 if NOMAD_VERSION / else: LOWLAND_PREDATOR
>   1881-1886 create_object LOWLAND_STRAGGELR_A
>   1887-1892 create_object LOWLAND_STRAGGELR_B
>   1893-1898 create_object LOWLAND_STRAGGELR_C
>   1903-1914 create_object GOLD
>   1915-1926 create_object STONE
>   1927-1938 create_object OTHER_NEUTRAL_FORAGE
>   1940-1951 create_object OTHER_NEUTRAL_SHEEP
>   1952-1963 create_object OTHER_NEUTRAL_DEER
>   1964-1971 create_object OTHER_NEUTRAL_BOAR
>   1972-1985 if NOMAD_VERSION / else: OTHER_NEUTRAL_PREDATOR
>   1987-1992 create_object COMMON_STRAGGELR_A
>   1993-1998 create_object COMMON_STRAGGELR_B
>   1999-2004 create_object COMMON_STRAGGELR_C
>   2009-2020 create_object SWAMP_FORAGE
>   2022-2029 create_object ONGRID_PLACEHOLDER_1
>   2031-2042 create_object DLC_GOOSE
>   2043-2050 create_object BOAR
>   2051-2064 if NOMAD_VERSION / else: SWAMP_PREDATOR
>   2066-2071 create_object SWAMP_FOREST_UPGRADE
>   2076-2081 create_object SHORE_FISH
>   2083-2089 create_object GREAT_FISH_TYPE
>   2091-2096 create_object STANDARD_FISH_TYPE
>   2098-2109 if NOMAD_VERSION / else: COMMON_CROCODILE
>   2111-2119 create_object DLC_GOOSE
>   2120-2128 create_object DLC_GOOSE
>   2129-2137 create_object DLC_GOOSE
>   2140-2143 create_object BIRD_TYPE_A
>   2144-2147 create_object BIRD_TYPE_B
>   2148-2151 create_object BIRD_TYPE_C
>   2152-2155 create_object BIRD_TYPE_D
>   2156-2159 create_object BIRD_TYPE_E
>
> Names that exist: TOO_MANY_PLAYERS, ONGRID_PLACEHOLDER_1 = 278, REED_TREE = 1350, REED_SHALLOWS = 90, BEACH_WHITE = 53, SWAMP_FOREST = 55, SWAMP_TERRAIN = 54, RIVER_TERRAIN = 58, LAKE_TERRAIN = 1, BIRD_TYPE_E = 1305, BIRD_TYPE_D = 1056, BIRD_TYPE_C = 1028, BIRD_TYPE_B = 96, BIRD_TYPE_A = 96, GREAT_FISH_TYPE = 450, STANDARD_FISH_TYPE = 456.
>
> Actor areas that are taken: 1 (VILLAGER), 2 (HORSE), 3 (KING).
>
> Lines 2076 to 2081:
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

**Vitruvius:** `number_of_groups` was 10 and is now 5. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 2076 to 2081:
```rms
create_object SHORE_FISH {
  number_of_groups 5
  set_scaling_to_map_size
  set_gaia_object_only
  temp_min_distance_group_placement 5
}
```

---

### 72

> **They ask:** No wolves within 55 tiles of a town.
>
> > *[Map of 7,234 characters, whole in the lesson itself.]*

**Vitruvius:** `min_distance_to_players` was 40 and is now 55. They begin that far away; they may still walk nearer.

This goes out:

```rms
create_object WOLF
{
number_of_groups 3
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 15
min_distance_to_players 40
}
```

and this comes in:

```rms
create_object WOLF
{
number_of_groups 3
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 15
min_distance_to_players 55
}
```

All else stays as it was. I have read it, not played it.

---

### 73

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The stone should lie 12 to 17 tiles from the town.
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
> Lines 597 to 611:
> ```rms
> create_object STONE {
>   number_of_objects 5
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 14
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 2
>   temp_min_distance_group_placement 8
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 9 to 14 tiles and is now 12 to 17. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 597 to 611:
```rms
create_object STONE {
  number_of_objects 5
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 17
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 4
  avoid_forest_zone 2
  temp_min_distance_group_placement 8
}
```

---

### 74

> **They ask:** More relics, please.
>
> > *[Map of 5,372 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 5 and is now 8. The number is my choice; change it as you like.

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
number_of_objects 8
min_distance_to_players 25
min_distance_group_placement 5
temp_min_distance_group_placement 20
}
```

All else stays as it was. I have read it, not played it.

---

### 75

> **They ask:** The berry bushes should lie 13 to 15 tiles from the town. Bring the stone farther from the towns.
>
> > *[Map of 5,564 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object FORAGE`:** the ring was 10 to 12 tiles and is now 13 to 15. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object STONE`:** the ring was 14 to 18 tiles and is now 20 to 24. I moved both numbers: if the least were greater than the most, nothing would be placed at all. The number is my choice; change it as you like.

**1.** This goes out:

```rms
create_object FORAGE
{
number_of_objects 5
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 12
min_distance_group_placement 6
}
```

and this comes in:

```rms
create_object FORAGE
{
number_of_objects 5
number_of_groups 1
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 13
max_distance_to_players 15
min_distance_group_placement 6
}
```

**2.** This goes out:

```rms
create_object STONE
{
number_of_objects 5
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 18
min_distance_group_placement 8
}
```

and this comes in:

```rms
create_object STONE
{
number_of_objects 5
number_of_groups 2
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 20
max_distance_to_players 24
min_distance_group_placement 8
}
```

All else stays as it was. I have read it, not played it.

---

### 76

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The gold should lie 17 to 23 tiles from the town. Make these stone piles richer, but not more of them.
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
> Lines 597 to 611:
> ```rms
> create_object STONE {
>   number_of_objects 5
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 14
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 2
>   temp_min_distance_group_placement 8
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object GOLD`:** the ring was 11 to 17 tiles and is now 17 to 23. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object STONE`:** `resource_delta 300` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it. The number is my choice; change it as you like.

Instead of lines 581 to 595:
```rms
create_object GOLD {
  number_of_objects 3
  number_of_groups 3
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 17
  max_distance_to_players 23
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 4
  avoid_forest_zone 2
  temp_min_distance_group_placement 13
}
```

Instead of lines 597 to 611:
```rms
create_object STONE {
  number_of_objects 5
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 14
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 4
  avoid_forest_zone 2
  temp_min_distance_group_placement 8
  resource_delta 300
}
```

---

### 77

> **They ask:** The hills should rise at most 6 steps, not 1. Sometimes `WOODS` grows right beside my Town Center. Stop that.
>
> > *[Map of 12,470 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_elevation 1`:** the number behind `create_elevation` is the greatest height. It was 1 and is now 6. Hills on little ground cannot rise so high, so a few stay lower.
- **`create_terrain WOODS`:** `set_avoid_player_start_areas 12` keeps this wood about 12 tiles from the middle of each player's land. The number behind it works only in the Definitive Edition. The number is my choice; change it as you like.

**1.** This goes out:

```rms
create_elevation 1
{
  base_terrain GROUND
  number_of_tiles 2500
  number_of_clumps 24
  set_scale_by_groups
}
```

and this comes in:

```rms
create_elevation 6
{
  base_terrain GROUND
  number_of_tiles 2500
  number_of_clumps 24
  set_scale_by_groups
}
```

**2.** This goes out:

```rms
create_terrain WOODS
{
  base_terrain PATCH2
  land_percent 100
  number_of_clumps 1000
}
```

and this comes in:

```rms
create_terrain WOODS
{
  base_terrain PATCH2
  land_percent 100
  number_of_clumps 1000
  set_avoid_player_start_areas 12
}
```

All else stays as it was. I have read it, not played it.

---

### 78

> **They ask:** The stone should lie 11 to 16 tiles from the town. The hills should rise at most 6 steps, not 7.
>
> > *[Map of 5,395 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object STONE`:** the ring was 14 to 19 tiles and is now 11 to 16. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_elevation 7`:** the number behind `create_elevation` is the greatest height. It was 7 and is now 6.

**1.** This goes out:

```rms
create_object STONE
{
number_of_objects 5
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

and this comes in:

```rms
create_object STONE
{
number_of_objects 5
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 11
max_distance_to_players 16
min_distance_group_placement 9
max_distance_to_other_zones 7
}
```

**2.** This goes out:

```rms
create_elevation 7
{
base_terrain GRASS3
number_of_tiles 9999
number_of_clumps 9999
}
```

and this comes in:

```rms
create_elevation 6
{
base_terrain GRASS3
number_of_tiles 9999
number_of_clumps 9999
}
```

All else stays as it was. I have read it, not played it.

---

### 79

> **They ask:** Games with eight players need more relics.
>
> > *[Map of 7,912 characters, whole in the lesson itself.]*

**Vitruvius:** `set_scaling_to_player_number` multiplies `number_of_objects`: twice for two players, eight times for eight. So your number now counts for **one** player; make it smaller if that is too much. The number is my choice; change it as you like.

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
temp_min_distance_group_placement 20
set_scaling_to_player_number
}
```

All else stays as it was. I have read it, not played it.

---

### 80

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The berry bushes should lie 7 to 9 tiles from the town.
>
> The script has 9,225 characters in 492 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-40 <LAND_GENERATION>: 2 blocks, 0 `if`
> 41-104 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
> 105-464 <OBJECTS_GENERATION>: 23 blocks, 2 `if`
>   106-112 create_object TOWN_CENTER for every player
>   114-119 create_object VILLAGER for every player
>   121-127 create_object SCOUT for every player
>   128-150 if REGICIDE: VILLAGER, KING, CASTLE
>   152-157 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, WHAT_IS_THAT
>   159-208 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   210-214 dice: RELICCOOL, RELICFEW, RELICBAD
>   216-246 create_object RELIC
>   250-261 create_object FORAGE for every player
>   263-274 create_object STONE for every player
>   276-287 create_object GOLD for every player
>   290-298 create_object SHEEP for every player
>   300-309 create_object SHEEP for every player
>   311-322 create_object DEER for every player
>   324-333 create_object DEER for every player
>   335-343 create_object PALMTREE for every player
>   344-352 create_object PALMTREE for every player
>   354-362 create_object JUNGLETREE
>   364-370 create_object PALMTREE
>   372-395 create_object FORAGE
>   397-407 create_object GOLD
>   409-419 create_object STONE
>   423-430 create_object SNAPPER
>   432-438 create_object DORADO
>   439-445 create_object TUNA
>   446-452 create_object SNAPPER
>   454-460 create_object SHORE_FISH
> 465-475 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 476-492 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: RELICBAD, RELICFEW, RELICCOOL, STORMY_DOG = 862, WHAT_IS_THAT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, TEAM_MIGRATION.
>
> Lines 250 to 261:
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
>   min_distance_group_placement  3
>   max_distance_to_other_zones  7
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 10 to 12 tiles and is now 7 to 9. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 250 to 261:
```rms
create_object FORAGE
{
  number_of_objects        6
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      7
  max_distance_to_players      9
  min_distance_group_placement  3
  max_distance_to_other_zones  7
}
```

---

### 81

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: More hills, but the same ground for all of them together.
>
> The script has 33,773 characters in 986 lines. What stands where:
> 1-75 before the first section: 0 blocks, 2 `if`
> 76-92 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 93-164 <LAND_GENERATION>: 16 blocks, 1 `if`
> 165-174 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   166-173 create_elevation 10
> 175-178 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 179-449 <TERRAIN_GENERATION>: 53 blocks, 0 `if`
> 450-466 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 467-986 <OBJECTS_GENERATION>: 12 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_SPACING = 10, LUREABLE_GROUPS = 4, HERDABLE_STARTING_COUNT_FOUR, STONE_PRIMARY, STONE_PRIMARY_DISTANCE = 8, GOLD_PRIMARY, GOLD_PRIMARY_DISTANCE = 8, FORAGE_BUSH_PRIMARY, FORAGE_BUSH_PRIMARY_DISTANCE = 8, RESOURCE_RESTRICTION = 1, RESOURCE_SPACING_FAR = 10.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1011 (GOLD), 11011 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B).
>
> Lines 166 to 173:
> ```rms
>   create_elevation 10
>   {
>     enable_balanced_elevation
>     base_terrain CONNECTION_TERRAIN
>
>     number_of_tiles 100000
>     number_of_clumps 64
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 64 and is now 128. `number_of_tiles` stays and is divided among them, so each hill is smaller now. The number is my choice; change it as you like.

Instead of lines 166 to 173:
```rms
  create_elevation 10
  {
    enable_balanced_elevation
    base_terrain CONNECTION_TERRAIN

    number_of_tiles 100000
    number_of_clumps 128
  }
```

---

### 82

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The berry bushes should lie 13 to 16 tiles from the town.
>
> The script has 30,455 characters in 1,340 lines. What stands where:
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
> Lines 950 to 963:
> ```rms
> create_object FORAGE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 13
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   max_distance_to_other_zones 3
>   terrain_to_place_on DIRT3
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 10 to 13 tiles and is now 13 to 16. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 950 to 963:
```rms
create_object FORAGE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 2
  max_distance_to_other_zones 3
  terrain_to_place_on DIRT3
}
```

---

### 83

> **They ask:** The berry bushes should lie 11 to 13 tiles from the town.
>
> > *[Map of 10,791 characters, whole in the lesson itself.]*

**Vitruvius:** The ring was 8 to 10 tiles and is now 11 to 13. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

This goes out:

```rms
create_object FORAGE
{
  number_of_objects      5
  number_of_groups      1
  min_distance_to_players    8
  max_distance_to_players    10
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  min_distance_group_placement    4
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects      5
  number_of_groups      1
  min_distance_to_players    11
  max_distance_to_players    13
  set_gaia_object_only
  set_place_for_every_player
  set_tight_grouping
  min_distance_group_placement    4
}
```

All else stays as it was. I have read it, not played it.

---

### 84

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `BASE_FOREST` should stand in 6 pieces, not 20.
>
> The script has 45,464 characters in 1,489 lines. What stands where:
> 1-81 before the first section: 0 blocks, 2 `if`
> 82-100 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 101-165 <LAND_GENERATION>: 3 blocks, 0 `if`
> 166-167 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 168-171 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 172-520 <TERRAIN_GENERATION>: 73 blocks, 0 `if`
>   ... more ...
>   306-313 create_terrain GLACIS_TERRAIN
>   315 create_terrain SPAWN_TERRAIN
>   316 create_terrain SPAWN_TERRAIN
>   317 create_terrain SPAWN_TERRAIN
>   318 create_terrain SPAWN_TERRAIN
>   319 create_terrain SPAWN_TERRAIN
>   320 create_terrain SPAWN_TERRAIN
>   321 create_terrain SPAWN_TERRAIN
>   322 create_terrain SPAWN_TERRAIN
>   324-331 create_terrain WATER_SHALLOW
>   333-340 create_terrain PLACEHOLDER_TERRAIN_A
>   342-350 create_terrain GLACIS_BLEND
>   352-360 create_terrain GLACIS_BLEND
>   362-369 create_terrain GLACIS_BLEND
>   371-378 create_terrain GLACIS_BLEND
>   380 create_terrain BASE_TERRAIN
>   381 create_terrain BASE_TERRAIN
>   382 create_terrain BASE_TERRAIN
>   383 create_terrain BASE_TERRAIN
>   384 create_terrain BASE_TERRAIN
>   385 create_terrain BASE_TERRAIN
>   386 create_terrain BASE_TERRAIN
>   387 create_terrain BASE_TERRAIN
>   388 create_terrain BASE_TERRAIN
>   389 create_terrain BASE_TERRAIN
>   390 create_terrain BASE_TERRAIN
>   391 create_terrain BASE_TERRAIN
>   392 create_terrain BASE_TERRAIN
>   393 create_terrain BASE_TERRAIN
>   394 create_terrain BASE_TERRAIN
>   395 create_terrain BASE_TERRAIN
>   397-405 create_terrain BASE_FOREST
>   407-414 create_terrain BASE_BLEND_A
>   416-423 create_terrain BASE_BLEND_B
>   425-432 create_terrain BASE_BLEND_C
>   434-441 create_terrain BASE_BLEND_D
>   443-450 create_terrain BASE_BLEND_C
>   452-459 create_terrain BASE_BLEND_D
>   461-469 create_terrain SPAWN_FOREST
>   471-477 create_terrain SPAWN_BLEND_A
>   479-485 create_terrain SPAWN_BLEND_B
>   487-493 create_terrain SPAWN_BLEND_C
>   495-501 create_terrain SPAWN_BLEND_D
>   503-510 create_terrain SPAWN_BLEND_A
>   512-519 create_terrain SPAWN_BLEND_B
> 521-522 <CONNECTION_GENERATION>: 0 blocks, 0 `if`
> 523-1489 <OBJECTS_GENERATION>: 42 blocks, 3 `if`
>
> Names that exist: AESTHETICS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, RELIC_CAA_A = 7002, RELIC_SPACING = 24, RELIC_DISTANCE = 0, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_ZONE_AVOIDANCE = 2, HERDABLE_ZONE_AVOIDANCE = 0, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_DISTANCE = 20, STONE_SECONDARY_ZONE_AVOIDANCE = 1, STONE_PRIMARY, STONE_PRIMARY_DISTANCE = 14.
>
> Actor areas that are taken: 7004 (PLACEHOLDER_GENERIC_TILE), 7005 (PLACEHOLDER_GENERIC_TILE), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1060 (FURBEARER_B), 1200 (PLACEHOLDER_AMPHIBIOUS_TILE), 5010 (MILL), 5011 (VILLAGER), 8000 (FELLED_TREE), 8001 (STUMP), 8002 (SKELETON).
>
> Lines 397 to 405:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 8
>     number_of_clumps 20
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>     terrain_mask 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 20 and is now 6. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 397 to 405:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 8
    number_of_clumps 6
    set_scale_by_groups
    spacing_to_other_terrain_types 3
    terrain_mask 2
  }
```

---

### 85

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 7 berry bushes here, not 6. Fewer deer for every player.
>
> The script has 6,025 characters in 309 lines. What stands where:
> 5-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-57 <LAND_GENERATION>: 2 blocks, 0 `if`
> 58-66 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 67-126 <TERRAIN_GENERATION>: 8 blocks, 0 `if`
> 127-309 <OBJECTS_GENERATION>: 17 blocks, 1 `if`
>   128-136 create_object SNAPPER
>   138-146 create_object FISH_DORADO
>   148-156 create_object TUNA
>   158-161 create_object TOWN_CENTER for every player
>   163-167 create_object VILLAGER for every player
>   169-181 if REGICIDE / else: KING, SCOUT
>   183-194 create_object FORAGE for every player
>   196-204 create_object SHEEP for every player
>   206-215 create_object SHEEP for every player
>   217-224 create_object DEER for every player
>   226-234 create_object BOAR for every player
>   236-246 create_object GOLD for every player
>   248-258 create_object STONE for every player
>   260-271 create_object GOLD for every player
>   273-283 create_object STONE for every player
>   285-292 create_object PALMTREE for every player
>   294-301 create_object PALMTREE for every player
>   303-309 create_object RELIC
>
> Lines 183 to 194:
> ```rms
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 12
>   min_distance_group_placement 5
>   max_distance_to_other_zones 3
>   terrain_to_place_on GRASS2
> }
> ```
>
> Lines 217 to 224:
> ```rms
> create_object DEER {
>   number_of_objects 4
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 23
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object FORAGE`:** `number_of_objects` was 6 and is now 7. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object DEER`:** `number_of_objects` was 4 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.

Instead of lines 183 to 194:
```rms
create_object FORAGE {
  number_of_objects 7
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
  min_distance_group_placement 5
  max_distance_to_other_zones 3
  terrain_to_place_on GRASS2
}
```

Instead of lines 217 to 224:
```rms
create_object DEER {
  number_of_objects 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 23
}
```

---

### 86

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Keep the relics 66 tiles apart.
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

**Vitruvius:** `temp_min_distance_group_placement` was 60 and is now 66. It keeps the relics apart from each other, and troubles nothing that is placed later.

Instead of lines 790 to 804:
```rms
create_object RELIC {
  number_of_objects 8
  terrain_to_place_on DIRT
  layer_to_place_on DLC_CRACKED
  temp_min_distance_group_placement 66
  actor_area 6666
  actor_area_radius 5
  avoid_actor_area 12
  avoid_actor_area 13
  avoid_actor_area 14
  avoid_actor_area 61
  avoid_actor_area 606
  min_distance_group_placement 1
  second_object DLC_GALLOW
}
```

---

### 87

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 4 boars here, not 2.
>
> The script has 18,989 characters in 857 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-148 <LAND_GENERATION>: 2 blocks, 3 `if`
> 149-190 <TERRAIN_GENERATION>: 0 blocks, 1 `if`
> 191-837 <OBJECTS_GENERATION>: 30 blocks, 16 `if`
>   ... more ...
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
>   674-685 create_object GOLD for every player
>   688-699 create_object GOLD for every player
>   702-714 create_object GOLD for every player
>   717-728 create_object STONE for every player
>   731-743 create_object STONE for every player
>   746-756 create_object FORAGE for every player
>   759-767 create_object SHEEP for every player
>   770-779 create_object SHEEP for every player
>   782-792 create_object DEER for every player
>   795-802 create_object BOAR for every player
>   805 #define PINE__
>   807-814 create_object PINETREE
>   817-825 create_object PINE_FOREST_TREE for every player
>   826-834 create_object PINE_FOREST_TREE for every player
> 838-857 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 795 to 802:
> ```rms
> create_object BOAR
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    16
>   max_distance_to_players    22
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 2 and is now 4. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 795 to 802:
```rms
create_object BOAR
{
  number_of_objects          4
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    16
  max_distance_to_players    22
}
```

---

### 88

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change the shore fishs from 15 to 22.
>
> The script has 26,760 characters in 1,414 lines. What stands where:
> 1-56 before the first section: 0 blocks, 4 `if`
> 57-65 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 66-414 <LAND_GENERATION>: 12 blocks, 0 `if`
> 415-480 <ELEVATION_GENERATION>: 0 blocks, 6 `if`
> 481-513 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 514-691 <TERRAIN_GENERATION>: 18 blocks, 0 `if`
> 692-709 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 710-1414 <OBJECTS_GENERATION>: 69 blocks, 2 `if`
>   ... more ...
>   1014-1020 create_object GOLD
>   1022-1028 create_object STONE
>   1030-1040 create_object SHEEP
>   1042-1052 create_object TURKEY
>   1053-1063 create_object COW
>   1064-1074 create_object GOAT
>   1076-1082 create_object SEA_ROCKS_1
>   1084-1090 create_object SEA_ROCKS_2
>   1092-1100 create_object SHIPWRECK
>   1102-1110 create_object SHIPWRECK2
>   1112-1118 create_object FLOWERS_2
>   1120-1126 create_object FLOWERS_4
>   1128-1134 create_object FLOWERS_3
>   1136-1142 create_object FLOWERS_1
>   1144-1150 create_object FLOWER_BED
>   1152-1158 create_object GRASS_PATCH
>   1162-1168 create_object MARLIN1
>   1170-1176 create_object MARLIN2
>   1178-1183 create_object DORADO
>   1185-1190 create_object SALMON
>   1192-1197 create_object SNAPPER
>   1199-1204 create_object TUNA
>   1206-1212 create_object SHORE_FISH
>   1214-1220 create_object FISH
>   1224-1228 create_object MACAW
>   1230-1234 create_object HAWK
>   1236-1244 create_object BOAR
>   1246-1253 create_object JAVELINA
>   1254-1261 create_object BOAR
>   1262-1264 if DLC / else: DLC_ELEPHANT, JAVELINA
>   1265 {
>   1266 number_of_objects 5
>   1267 set_scaling_to_map_size
>   1268 set_gaia_object_only
>   1269 terrain_to_place_on DIRT3
>   1270 temp_min_distance_group_placement 6
>   1271 }
>   1273-1283 create_object DEER
>   1284-1294 create_object IBEX
>   1295-1305 create_object ZEBRA
>   1307-1315 create_object HORSE
>   1317-1327 create_object WILD_HORSE
>   1328-1338 create_object WILD_CAMEL
>   1340-1351 create_object OUTLAW
>   1353-1359 create_object BROKEN_CART
>   ... more ...
>
> Names that exist: GRASS_PATCH = 709, WILD_CAMEL = 835, ZEBRA = 65, GOAT = 594, ORANGE_BUSH = 59, DESERT_TREE_B = 351, DESERT_TREE_A = 351, IBEX = 65, COW = 594, SNOW_TREE_A = 413, SNOW_LEAVES = 34, JUNK_SHIP = 15, OUTLAW = 158, PERCH = 53, M_LUMBERJACK = 123, F_LUMBERJACK = 218.
>
> Lines 1206 to 1212:
> ```rms
> create_object SHORE_FISH
> {
>   number_of_objects                   15
>   set_scaling_to_map_size
>   temp_min_distance_group_placement         4
>   set_gaia_object_only
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 15 and is now 22. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 1206 to 1212:
```rms
create_object SHORE_FISH
{
  number_of_objects                   22
  set_scaling_to_map_size
  temp_min_distance_group_placement         4
  set_gaia_object_only
}
```

---

[Next page](tune_v1_05.md)
