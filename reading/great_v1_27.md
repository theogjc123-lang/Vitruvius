# Giant maps, chapter by chapter, page 27 of 30

### 401

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Fallof Rome: dirt, road2 and road, with roman ruins, skeleton and cypress tree.
>
> The table of contents:
> 1. PLAYER_SETUP: asks for 2_PLAYER_GAME, 3_PLAYER_GAME, 4_PLAYER_GAME, 5_PLAYER_GAME and 3 more
> 2. LAND_GENERATION: 69 names
> 3. LAND_GENERATION: 5 names
> 4. LAND_GENERATION: 13 names
> 5. LAND_GENERATION: 8 names
> 6. LAND_GENERATION: the lands of the players
> 7. LAND_GENERATION: 4 names
> 8. LAND_GENERATION: 48 other lands
> 9. TERRAIN_GENERATION: 4 names
> 10. TERRAIN_GENERATION: 1 name
> 11. ELEVATION_GENERATION and OBJECTS_GENERATION: 18 names
> 12. OBJECTS_GENERATION: 32 objects
> 13. OBJECTS_GENERATION: 30 objects
> 14. OBJECTS_GENERATION: 29 objects
> 15. OBJECTS_GENERATION: 21 objects
> 16. OBJECTS_GENERATION: 27 objects
> 17. OBJECTS_GENERATION: 5 names
> 18. OBJECTS_GENERATION: 31 objects
> 19. OBJECTS_GENERATION: 31 objects (PEKNASOCHA, BARRACKS, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER, MRLEGGO and 6 more)
> 20. OBJECTS_GENERATION: 23 objects (MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, PEKNASOCHA, ARCHERY_RANGE and 5 more)
> 21. OBJECTS_GENERATION: 29 objects (STABLE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, PEKNASOCHA and 6 more); asks for ACTIVATE_MIL_SMALL
> 22. OBJECTS_GENERATION: 19 objects (SKELETON, PEKNASOCHA, BARRACKS, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER and 5 more)
> 23. OBJECTS_GENERATION: 28 objects (STABLE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, PEKNASOCHA and 5 more); asks for ACTIVATE_MIL_MEDIUM
> 24. OBJECTS_GENERATION: 8 names (FOR_CASTLEPUSH16, FOR_CASTLEPUSH18, FOR_CASTLEPUSH20); 27 objects (ROMAN_RUINS, SKELETON, PEKNASOCHA, BARRACKS, CYPRESS_TREE, OLIVE_TREE and 10 more); asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 9 more
> 25. OBJECTS_GENERATION: 38 objects (ARCHERY_RANGE, MONASTERY, FLOWERS_1, FLOWERS_2, FLOWERS_3, STRANGETRADE and 10 more); asks for FOR_CASTLEPUSH16, FOR_CASTLEPUSH18, FOR_CASTLEPUSH20, FOR_CASTLEPUSH22 and 2 more
> 26. OBJECTS_GENERATION: 42 objects (CASTLE, FLAG_C, FLAG_E, FLAG_D, ARCHERY_RANGE, SIEGE_WORKSHOP and 10 more); asks for FOR_CASTLEPUSH16, FOR_CASTLEPUSH18, FOR_CASTLEPUSH20, FOR_CASTLEPUSH22 and 2 more
>
> The script has 136,974 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: ACTIVATE_MIL_MEDIUM, PEKNASOCHA = 1279, STRANGETORCH = 1377, MRLEGGO = 1, ACTIVATE_MIL_SMALL, ACTIVATE_TRADE_MEDIUM, ACTIVATE_TRADE_SMALL, BLANKOBJECT = 647, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, GOODSIES = 1321, BROKENCARTIE = 858, NOVASOCHA = 1279, STRANGETRADE = 1647, ALARIC_THE_GOTH = 223, BR_HIGHERELEVATION, FOR_SPACINGROAD4, BR_BIGGERMAP, BR_MEDIUMMAP, BR_SMALLMAP, BR_TINYMAP, TEREN_D = 25, and 18 more.
>
> Actor areas that are taken: 470 (ARCHERY_RANGE), 472 (MAP_REVEALER), 471 (STRANGETORCH), 473 (MAP_REVEALER), 480 (STABLE), 482 (MAP_REVEALER), 481 (STRANGETORCH), 483 (MAP_REVEALER), 490 (STABLE), 492 (MAP_REVEALER), 491 (STRANGETORCH), 493 (MAP_REVEALER), 500 (STABLE), 502 (MAP_REVEALER), 501 (STRANGETORCH), 503 (MAP_REVEALER), 510 (ARCHERY_RANGE), 512 (MAP_REVEALER), 511 (STRANGETORCH), 513 (MAP_REVEALER).
>
> The last lines:
> ```rms
> }
>
> create_object CYPRESS_TREE
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 513
>   avoid_actor_area 510
>   temp_min_distance_group_placement 3
>   min_distance_group_placement 1
> }
>
> create_object OLIVE_TREE
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 513
>   avoid_actor_area 510
>   temp_min_distance_group_placement 4
>   min_distance_group_placement 1
> }
>
> create_object GUARD_TOWER
> {
>   number_of_objects 1
>   number_of_groups 2
>   set_gaia_object_only
>   actor_area_to_place_in 513
>   avoid_actor_area 512
>   temp_min_distance_group_placement 4
> }
>
> create_object MRLEGGO
> {
>   number_of_objects 2
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 513
>   temp_min_distance_group_placement 2
>   set_gaia_unconvertible
>   terrain_to_place_on ROAD2
> }
>
> endif
> ```
>
> Write chapter 23 of 26, and only that: OBJECTS_GENERATION: 28 objects (STABLE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, PEKNASOCHA and 5 more); asks for ACTIVATE_MIL_MEDIUM
> Close every block that you open.

**Vitruvius:** > *[Map of 6,516 characters, whole in the lesson itself.]*

---

### 402

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Wi C Yucatan: grass3, water and jungle, with palmtree, sheep and hawk.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION: 1 name (MEGARANDOM_MODE); the lands of the players; 10 patches of ground (JUNGLE, GRASS3, LEAVES, GRASS, MED_WATER, WATER)
> 2. OBJECTS_GENERATION: 36 names (SCOUTS, SPEARMAN_, VEZICKA, MALAVEZICKA and 27 more); 16 objects (TOWN_CENTER, SCOUT, SPEARMAN, WATCH_TOWER, OUTPOST, VILLAGER and 7 more); asks for MEGARANDOM_MODE, SCOUTS, SPEARMAN_, VEZICKA and 33 more
> 3. ELEVATION_GENERATION: 36 names (STORMY_DOG, APPLESROTTEN, APPLESHUGE, APPLESBIG and 29 more); hills; 18 objects (FORAGE, GOLD, STONE, JAGUAR, RELIC, HAWK and 5 more); asks for DEATH_MATCH, APPLESHUGE, APPLESBIG, APPLESCOOL and 26 more
> 4. ELEVATION_GENERATION and CONNECTION_GENERATION: hills; roads
>
> The script has 21,049 characters so far and stands in <ELEVATION_GENERATION>. No `if` is open.
>
> Names that exist: STORMY_DOG = 862, WHAT_IS_THAT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDALOT, and 41 more.
>
> The last lines:
> ```rms
>   max_distance_to_players       5
>   min_distance_group_placement  2
> }
> create_object PALMTREE
> {
>   number_of_objects             3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       8
>   min_distance_group_placement  2
> }
>
> create_object PALMTREE
> {
>   number_of_objects          100
>   set_gaia_object_only
>   min_distance_to_players       6
>   min_distance_group_placement  6
> }
>
> create_object PLANTS
> {
>   number_of_objects          200
>   set_gaia_object_only
>   min_distance_group_placement  6
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects          12
>   set_gaia_object_only
>   set_scaling_to_map_size
> }
>
> /* ****************************************************** */
>
> <ELEVATION_GENERATION>
>
> create_elevation        4
> {
>   base_terrain 			GRASS3
>   number_of_clumps 		10
>   number_of_tiles 		2000
>   set_scale_by_groups
> }
> ```
>
> Write chapter 4 of 4, and only that: ELEVATION_GENERATION and CONNECTION_GENERATION: hills; roads
> Close every block that you open.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
create_elevation        7
{
  base_terrain 			JUNGLE
  number_of_clumps 		7
  number_of_tiles               4300
  set_scale_by_groups           
}

/* ****************************************************** */
<CONNECTION_GENERATION>
create_connect_all_players_land 
{
  replace_terrain GRASS         GRASS
  replace_terrain GRASS2        GRASS2
  replace_terrain GRASS3        GRASS3
  replace_terrain FOREST        GRASS3 
  replace_terrain JUNGLE        GRASS3

  terrain_cost    FOREST        2
  terrain_cost    JUNGLE        2
  terrain_cost    GRASS         1
  terrain_cost    GRASS2        1
  terrain_cost    GRASS3        1
  terrain_size    FOREST        2       1
  terrain_size    JUNGLE        2       1   
  terrain_size    GRASS         1       0
  terrain_size    GRASS2        1       0
  terrain_size    GRASS3        1       0
}

create_connect_teams_lands
{
  replace_terrain GRASS         GRASS
  replace_terrain GRASS2        GRASS2
  replace_terrain GRASS3        GRASS3
  replace_terrain WATER         SHALLOW
  replace_terrain MED_WATER     SHALLOW
  replace_terrain DEEP_WATER    SHALLOW
  replace_terrain FOREST        GRASS 
  replace_terrain JUNGLE        GRASS3
  terrain_cost    WATER         7
  terrain_cost    MED_WATER     7
  terrain_cost    DEEP_WATER    7
  terrain_cost    FOREST        4
  terrain_cost    JUNGLE        4
  terrain_cost    GRASS         2
  terrain_cost    BEACH         4
  terrain_size    WATER         2       1
  terrain_size    MED_WATER     2       1
  terrain_size    DEEP_WATER    2       1
  terrain_size    GRASS         1       0
  terrain_size    GRASS2        1       0
  terrain_size    GRASS3        1       0
  terrain_size    FOREST        2       1
  terrain_size    JUNGLE        2       1
```

> **They ask:** This chapter cannot be joined yet:
> - a block `{ }` or a lot `start_random` is left open at the end: the chapter was cut off or not closed
>
> Write the whole chapter again, mended.

**Vitruvius:** ```rms
<ELEVATION_GENERATION>
create_elevation        7
{
  base_terrain 			JUNGLE
  number_of_clumps 		7
  number_of_tiles               4300
  set_scale_by_groups           
}

/* ****************************************************** */
<CONNECTION_GENERATION>
create_connect_all_players_land 
{
  replace_terrain GRASS         GRASS
  replace_terrain GRASS2        GRASS2
  replace_terrain GRASS3        GRASS3
  replace_terrain FOREST        GRASS3 
  replace_terrain JUNGLE        GRASS3

  terrain_cost    FOREST        2
  terrain_cost    JUNGLE        2
  terrain_cost    GRASS         1
  terrain_cost    GRASS2        1
  terrain_cost    GRASS3        1
  terrain_size    FOREST        2       1
  terrain_size    JUNGLE        2       1   
  terrain_size    GRASS         1       0
  terrain_size    GRASS2        1       0
  terrain_size    GRASS3        1       0
}

create_connect_teams_lands
{
  replace_terrain GRASS         GRASS
  replace_terrain GRASS2        GRASS2
  replace_terrain GRASS3        GRASS3
  replace_terrain WATER         SHALLOW
  replace_terrain MED_WATER     SHALLOW
  replace_terrain DEEP_WATER    SHALLOW
  replace_terrain FOREST        GRASS 
  replace_terrain JUNGLE        GRASS3
  terrain_cost    WATER         7
  terrain_cost    MED_WATER     7
  terrain_cost    DEEP_WATER    7
  terrain_cost    FOREST        4
  terrain_cost    JUNGLE        4
  terrain_cost    GRASS         2
  terrain_cost    BEACH         4
  terrain_size    WATER         2       1
  terrain_size    MED_WATER     2       1
  terrain_size    DEEP_WATER    2       1
  terrain_size    GRASS         1       0
  terrain_size    GRASS2        1       0
  terrain_size    GRASS3        1       0
  terrain_size    FOREST        2       1
  terrain_size    JUNGLE        2       1
}
```

---

### 403

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Meadow: snow light, with grave, wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names
> 2. before the first section: 43 names
> 3. before the first section: 145 names
> 4. before the first section: 152 names
> 5. before the first section: 139 names
> 6. before the first section: 103 names
> 7. before the first section: 164 names
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
> 11. PLAYER_SETUP: 18 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 14 more); 132 changes to the game with `effect_amount`
> 12. LAND_GENERATION and ELEVATION_GENERATION: 1 name (NO_SECOND_FOREST); the lands of the players; 5 other lands; hills; asks for LARGE_MAP, HUGE_MAP, LUDIKRIS_MAP, TINY_MAP and 4 more
> 13. TERRAIN_GENERATION: 47 patches of ground (MEADOW_PLACEHOLDER_A, MEADOW_PLACEHOLDER_B, MEADOW_PLACEHOLDER_C, MEADOW_PLACEHOLDER_D, MEADOW_PLACEHOLDER_E, MEADOW_PLACEHOLDER_F and 12 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 5 more
> 14. TERRAIN_GENERATION: 64 patches of ground (MEADOW_TERRAIN, SLOPE_TERRAIN, STRAGGLER_FOREST, SPAWN_TERRAIN, FARMLAND, BASE_BLEND_A and 5 more); asks for KING_OT_HILL
> 15. CONNECTION_GENERATION: roads
> 16. OBJECTS_GENERATION: remarks and small settings
> 17. OBJECTS_GENERATION: 1 name (RANDOM_FOREST_SELECTION); 11 objects (PH_GENERIC_OFF, MEADOW_REVEALER); asks for TERRAIN_DEBUGGING, PRELIMINARIES, TINY_MAP, SMALL_MAP and 12 more
> 18. OBJECTS_GENERATION: 29 objects (PH_GENERIC_OFF); asks for COLLAPSE
> 19. OBJECTS_GENERATION: 37 objects
> 20. OBJECTS_GENERATION: 19 objects
> 21. OBJECTS_GENERATION: 15 objects
> 22. OBJECTS_GENERATION: 12 objects
> 23. OBJECTS_GENERATION: 13 objects
> 24. OBJECTS_GENERATION: 13 objects
> 25. OBJECTS_GENERATION: 1 name
> 26. OBJECTS_GENERATION: 12 names
> 27. OBJECTS_GENERATION: 12 objects
> 28. OBJECTS_GENERATION: 9 objects
> 29. OBJECTS_GENERATION: 1 name
> 30. OBJECTS_GENERATION: 3 objects
>
> The script has 78,390 characters so far and stands in <TERRAIN_GENERATION>. Still open: `if COLLAPSE`.
>
> Names that exist: SNOW_LIGHT = 73, FARMLAND = 7, PLACEHOLDER_TERRAIN = 64, WATER_A = 1, MEADOW_PLACEHOLDER_P = 50, MEADOW_PLACEHOLDER_O = 49, MEADOW_PLACEHOLDER_N = 48, MEADOW_PLACEHOLDER_M = 45, MEADOW_PLACEHOLDER_L = 42, MEADOW_PLACEHOLDER_K = 41, MEADOW_PLACEHOLDER_J = 25, MEADOW_PLACEHOLDER_I = 24, MEADOW_PLACEHOLDER_H = 19, MEADOW_PLACEHOLDER_G = 18, MEADOW_PLACEHOLDER_F = 17, MEADOW_PLACEHOLDER_E = 14, MEADOW_PLACEHOLDER_D = 13, CORNER_TERRAIN = 4, SLOPE_TERRAIN = 3, MIDDLE_BLEND = 0, MIDDLE_TERRAIN = 76, MEADOW_TERRAIN = 0, MEADOW_FOREST = 10, STRAGGLER_FOREST = 89, BASE_BLEND_A = 100, BASE_TERRAIN = 12, SPAWN_TERRAIN = 9, and 816 more.
>
> The last lines:
> ```rms
> 			number_of_clumps 1024
> 		}
>
> 		create_terrain MEADOW_TERRAIN
> 		{
> 			base_terrain MEADOW_PLACEHOLDER_C
> 			land_percent 100
> 			number_of_clumps 1024
> 		}
>
> 		create_terrain MEADOW_TERRAIN
> 		{
> 			base_terrain MEADOW_PLACEHOLDER_C
> 			land_percent 100
> 			number_of_clumps 1024
> 		}
>
> 		create_terrain MEADOW_TERRAIN
> 		{
> 			base_terrain MEADOW_PLACEHOLDER_C
> 			land_percent 100
> 			number_of_clumps 1024
> 		}
>
> 		create_terrain MEADOW_TERRAIN
> 		{
> 			base_terrain MEADOW_PLACEHOLDER_C
> 			land_percent 100
> 			number_of_clumps 1024
> 		}
>
> 		create_terrain MEADOW_TERRAIN
> 		{
> 			base_terrain MEADOW_PLACEHOLDER_D
> 			land_percent 100
> 			number_of_clumps 1024
> 		}
>
> 		create_terrain MEADOW_TERRAIN
> 		{
> 			base_terrain MEADOW_PLACEHOLDER_D
> 			land_percent 100
> 			number_of_clumps 1024
> 		}
>
> 		create_terrain MEADOW_TERRAIN
> 		{
> 			base_terrain MEADOW_PLACEHOLDER_D
> 			land_percent 100
> 			number_of_clumps 1024
> 		}
> ```
>
> Write chapter 14 of 30, and only that: TERRAIN_GENERATION: 64 patches of ground (MEADOW_TERRAIN, SLOPE_TERRAIN, STRAGGLER_FOREST, SPAWN_TERRAIN, FARMLAND, BASE_BLEND_A and 5 more); asks for KING_OT_HILL
> Close every block that you open.

**Vitruvius:** > *[Map of 8,327 characters, whole in the lesson itself.]*

---

### 404

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Oasis: shallows and water shallow. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 208 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 31 more); asks for ANTIQUITY_MODE, THEME_SELECTION, OVERWRITES, MAP_CONSTANTS and 10 more
> 2. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 3 names (CONFINED_INCREASE, WATER_POND); 3 changes to the game with `effect_amount`; the lands of the players; 9 other lands; hills; asks for PALAEARCTIC_MIDDLE_EAST_DESERT, PALAEARCTIC_ASIA_TEMPERATE, NEARCTIC_TUNDRA, CONFINED_SETUP and 14 more
> 3. TERRAIN_GENERATION: 43 patches of ground (SHALLOWS, WATER_SHALLOW, PLACEHOLDER_TERRAIN_A, MIDDLE_FOREST, BASE_TERRAIN)
> 4. TERRAIN_GENERATION: 2 names (FOREST_BLEND); 66 patches of ground (BASE_FOREST, PLACEHOLDER_TERRAIN_A, MIDDLE_EDGE, BASE_TERRAIN, BASE_BLEND_A, BASE_BLEND_B and 4 more); asks for NEARCTIC_TUNDRA, PALAEARCTIC_MIDDLE_EAST_DESERT, NEOTROPICAL_DESERT, FOREST_BLEND
> 5. OBJECTS_GENERATION: remarks and small settings
> 6. OBJECTS_GENERATION: 24 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, HUNTABLE_COUNT and 17 more); 1 object (PLACEHOLDER_GENERIC); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 3 more
> 7. OBJECTS_GENERATION: 3 objects
> 8. OBJECTS_GENERATION: 9 names
>
> The script has 8,250 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: MIDDLE_TERRAIN = 5, MIDDLE_FOREST = 106, BASE_TERRAIN = 124, NEARCTIC_TUNDRA, PALAEARCTIC_ASIA_TEMPERATE, PALAEARCTIC_MIDDLE_EAST_DESERT, FOREST_PLANT_C = 1359, FOREST_PLANT_B = 1902, FOREST_PLANT_A = 1902, STUMP_OBJECT = 809, RIPARIAN_TERRAIN = 4, MIDDLE_EDGE = 5, MIDDLE_FOREST_VARIATION = 21, BASE_BLEND_E = 76, BASE_BLEND_D = 76, BASE_BLEND_C = 12, BASE_BLEND_B = 9, BASE_BLEND_A = 0, BASE_FOREST = 105, BEACH_TERRAIN = 2, STRAGGLER_NEUTRAL = 1054, STRAGGLER_SPAWN = 1054, MAP_CONSTANTS, OVERWRITES, and 11 more.
>
> The last lines:
> ```rms
> 		#const FOREST_PLANT_B 1366 /* Plant, Flowers */
> 		#const FOREST_PLANT_C 1358 /* Single Grass, Green */
> 	elseif NEARCTIC_TUNDRA
> 		#const STRAGGLER_SPAWN 1054 /* Snow Bush */
> 		#const STRAGGLER_NEUTRAL 1054 /* Snow Bush */
>
> 		#const BEACH_TERRAIN 2
>
> 		#const BASE_FOREST 105
> 		#const BASE_TERRAIN 124
> 		#const BASE_BLEND_A 0
> 		#const BASE_BLEND_B 9
> 		#const BASE_BLEND_C 12
> 		#const BASE_BLEND_D 76
> 		#const BASE_BLEND_E 76
>
> 		#const MIDDLE_FOREST 106
> 		#const MIDDLE_FOREST_VARIATION 21
> 		#const MIDDLE_EDGE 5
> 		#const MIDDLE_TERRAIN 5
>
> 		#const RIPARIAN_TERRAIN 4
>
> 		#const STUMP_OBJECT 809 /* Stump */
> 		#const FOREST_PLANT_A 1902 /* Nothing */
> 		#const FOREST_PLANT_B 1902 /* Nothing */
> 		#const FOREST_PLANT_C 1359 /* Single Grass, Dry */
> 	endif
> endif
>
> #include_drs includes/themes.inc
> #include_drs includes/constants.inc
> #include_drs includes/decay.inc
> ```
>
> Write chapter 2 of 8, and only that: PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 3 names (CONFINED_INCREASE, WATER_POND); 3 changes to the game with `effect_amount`; the lands of the players; 9 other lands; hills; asks for PALAEARCTIC_MIDDLE_EAST_DESERT, PALAEARCTIC_ASIA_TEMPERATE, NEARCTIC_TUNDRA, CONFINED_SETUP and 14 more
> Close every block that you open.

**Vitruvius:** > *[Map of 3,617 characters, whole in the lesson itself.]*

---

### 405

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Bf Rivers: water, med water and deep water, with rock and outlaw.
>
> The table of contents:
> 1. before the first section: 187 names (PLACEHOLDER_TERRAIN, LAND_A, LAND_B, LAND_C and 36 more); asks for DE_AVAILABLE, DLC_TIGER, UP_EXTENSION, DLC_COW and 11 more
> 2. before the first section: 157 names (BEACH_TYPE, BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE and 6 more); asks for USE_RANDOM_BEACHES, DE_AVAILABLE, DLC_NO_WK, TEMPERATE_ANIMALS and 5 more
> 3. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 7 names (ROAD_KOTH, ISLAND_25, ISLAND_26, ISLAND_27 and 1 more); 8 changes to the game with `effect_amount`; the lands of the players; 4 other lands; hills; 18 patches of ground (MED_WATER, DEEP_WATER, LAND_A, PLACEHOLDER_TERRAIN, FOREST_A, LAND_B and 5 more); asks for UP_EXTENSION, SUNNY_WEATHER, RAINY_WEATHER, THUNDERSTORM_WEATHER and 21 more
> 4. CONNECTION_GENERATION and OBJECTS_GENERATION: 4 names (BEACH_ICY, REED_TREE, OUTLAW, MASKING_UNIT); roads; 14 objects (REED_TREE, ROCK, TOWN_CENTER, VILLAGER, SCOUT, KING and 7 more); asks for FIXED_POSITIONS, DE_AVAILABLE, REGICIDE, SPECIAL_CENTER and 6 more
> 5. OBJECTS_GENERATION: 18 objects (GOLD, STONE, SHEEP_TYPE, DEER_TYPE, BOAR_TYPE, PREDATOR_TYPE and 2 more); asks for DEATH_MATCH, DEFEND_WONDER, DE_AVAILABLE
> 6. OBJECTS_GENERATION: 14 objects (GOLD, STONE, BERRY_TYPE, STRAGGLER_A, STRAGGLER_B, STRAGGLER_C and 7 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
>
> The script has 20,420 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: DEER_TYPE = 65, BOAR_TYPE = 48, BERRY_TYPE = 59, SNOWY_WEATHER, THUNDERSTORM_WEATHER, RAINY_WEATHER, SUNNY_WEATHER, AUTUMN_BIOME, FOREST_C = 10, FOREST_B = 10, FOREST_A = 13, LEAF_TYPE = 14, LAND_D = 9, LAND_C = 6, LAND_B = 3, LAND_A = 14, SAVANNAH_BIOME, JUNGLE_BIOME, SNOWY_BIOME, PLACEHOLDER_TERRAIN = 8, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, and 25 more.
>
> The last lines:
> ```rms
> 		end_random
> 	else 	#const PREDATOR_TYPE 126	/* wolf */ endif
>
> 	if DLC
> 		start_random
> 			percent_chance 20	#const BIRD_TYPE 96		/* hawk */
> 			percent_chance 20	#const BIRD_TYPE 816	/* macaw */
> 			percent_chance 20	if DE_AVAILABLE #const BIRD_TYPE 1305 else #const BIRD_TYPE 917	/* vulture */ endif
> 			percent_chance 20	#const BIRD_TYPE 1028	/* stork */
> 			percent_chance 20	#const BIRD_TYPE 1056	/* falcon */
> 		end_random
> 	else
> 		start_random
> 		percent_chance 50	#const BIRD_TYPE 96		/* hawk */
> 		percent_chance 50	#const BIRD_TYPE 816	/* macaw */
> 		end_random
> 	endif
>
> 	#const FISH_TYPE 458			/* snapper */
> 	#const SECONDARY_FISH_TYPE 455	/* dorado */
>
> 	if DLC
> 		start_random
> 			percent_chance 50	#const SHORE_FISH_TYPE 69	/* shore fish */
> 			percent_chance 50	#const SHORE_FISH_TYPE 1141	/* box turtles */
> 		end_random
> 	else #const SHORE_FISH_TYPE 69	/* shore fish */ endif
>
> endif
> ```
>
> Write chapter 3 of 6, and only that: PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 7 names (ROAD_KOTH, ISLAND_25, ISLAND_26, ISLAND_27 and 1 more); 8 changes to the game with `effect_amount`; the lands of the players; 4 other lands; hills; 18 patches of ground (MED_WATER, DEEP_WATER, LAND_A, PLACEHOLDER_TERRAIN, FOREST_A, LAND_B and 5 more); asks for UP_EXTENSION, SUNNY_WEATHER, RAINY_WEATHER, THUNDERSTORM_WEATHER and 21 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,926 characters, whole in the lesson itself.]*

---

### 406

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Greenland: shallow, snow light and snow, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names (THEME_COLD, COLLAPSE, NOMAD_UNIT)
> 2. before the first section: 24 names (S_STRAGGLER, O_STRAGGLER, LUMBERJACK_TERRAIN, BEACH_TERRAIN and 20 more); asks for OVERWRITES, MAP_CONSTANTS
> 3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
> 5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
> 6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
> 7. before the first section: 164 names
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 15 names
> 11. PLAYER_SETUP: 17 names
> 12. LAND_GENERATION: 2 names
> 13. ELEVATION_GENERATION: hills
> 14. TERRAIN_GENERATION: 48 names
> 15. TERRAIN_GENERATION: 34 patches of ground
> 16. TERRAIN_GENERATION: 32 patches of ground
> 17. TERRAIN_GENERATION: 9 patches of ground
> 18. TERRAIN_GENERATION: 54 patches of ground
> 19. TERRAIN_GENERATION: 55 patches of ground
> 20. TERRAIN_GENERATION: 43 patches of ground
> 21. CONNECTION_GENERATION: 40 patches of ground
> 22. OBJECTS_GENERATION: remarks and small settings
> 23. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 24. OBJECTS_GENERATION: 22 objects
> 25. OBJECTS_GENERATION: 29 objects
> 26. OBJECTS_GENERATION: 28 objects
> 27. OBJECTS_GENERATION: 15 objects
> 28. OBJECTS_GENERATION: 18 objects
> 29. OBJECTS_GENERATION: 13 objects
> 30. OBJECTS_GENERATION: 14 objects
> 31. OBJECTS_GENERATION: 2 names
> 32. OBJECTS_GENERATION: 12 names
> 33. OBJECTS_GENERATION: 12 objects
> 34. OBJECTS_GENERATION: 9 objects
> 35. OBJECTS_GENERATION: 1 name
> 36. OBJECTS_GENERATION: 3 objects
>
> The script has 608 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: NOMAD_UNIT, COLLAPSE, THEME_COLD.
>
> The last lines:
> ```rms
> /*
>
> 	Greenland by Chrazini
> 	Created: 06-04-2021
> 	Updated: 02-12-2021
>
> 	Version: 3.2
> 	BSV: 9.1.1
> 	Compatibility: Definitive Edition
>
> */
>
>
>
>
> /* ------------------------------------------ */
> /* ------------ General Settings ------------ */
> /* ------------------------------------------ */
>
> 	#define THEME_COLD
> 	#define COLLAPSE
> 	/* #define DEBUG_MODE */
> 	/* #define TERRAIN_DEBUGGING */
>
> /* ---------------------------------------- */
> /* ------------ Nomad Settings ------------ */
> /* ---------------------------------------- */
>
> 	/* #define NOMAD_MAP */
> 	/* #define SCATTERED_VILLAGERS */
> 	#define NOMAD_UNIT
> ```
>
> Write chapter 2 of 36, and only that: before the first section: 24 names (S_STRAGGLER, O_STRAGGLER, LUMBERJACK_TERRAIN, BEACH_TERRAIN and 20 more); asks for OVERWRITES, MAP_CONSTANTS
> Close every block that you open.

**Vitruvius:** ```rms
/* ----------------------------------------------------- */
/* ------------ Spawn & Generation Settings ------------ */
/* ----------------------------------------------------- */

	/* #define CENTRALISE_SPAWN */
	/* #define RESTRICTED_SPAWN */
	/* #define CLOSE_PROXIMITY */

	/* #define ENABLE_WALLS */
	/* #define CORNER_PIECES */

/* ------------------------------------------------ */
/* ------------ Miscellaneous Settings ------------ */
/* ------------------------------------------------ */

	#define REGICIDE_BUILDING
	/* #define REGICIDE_QUEEN */
	#define BALANCED_RELICS
	/* #define SAFE_LUREABLE */
	/* #define LUREABLE_INDICATOR */
	#define MAJOR_UNGULATE
	/* #define LEGACY_CODE */
	#define ENABLE_EDGE
	/* #define MODE_TOGGLE */

/* ---------------------------------------------- */
/* ------------ Empire Wars Settings ------------ */
/* ---------------------------------------------- */

	/* #define ESCALATION_MODE */
	/* #define ENABLE_FORAGERS */
	/* #define ENABLE_HUNTERS */
	#define ENABLE_FISHERMEN
	/* #define ENABLE_DOCK */

#define OVERWRITES
if OVERWRITES
	#const S_STRAGGLER 1250
	#const O_STRAGGLER 1250
endif

#define MAP_CONSTANTS
if MAP_CONSTANTS
	#const LUMBERJACK_TERRAIN 76
	#const BEACH_TERRAIN 2

	#const SPAWN_FOREST 106
	#const SPAWN_TERRAIN 76
	#const SPAWN_BLEND_A 0
	#const SPAWN_BLEND_B 100
	#const SPAWN_BLEND_C 9

	#const BASE_FOREST 106
	#const BASE_TERRAIN 26

	#const STRAGGLER_FOREST 19

	#const ISLAND_TERRAIN 73
	#const ISLAND_POND 23
	#const ISLAND_BLEND 100

	#const SLOPE_TERRAIN 32
endif

#define THEME_CONSTANTS
```

---

### 407

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Mountain Range: snow strong, snow light and snow, with wall, monastery and head. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 8 names
> 2. before the first section: 26 names
> 3. before the first section: 145 names
> 4. before the first section: 152 names
> 5. before the first section: 139 names
> 6. before the first section: 103 names
> 7. before the first section: 164 names
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 15 names
> 11. PLAYER_SETUP: 17 names
> 12. LAND_GENERATION: 79 names
> 13. LAND_GENERATION: 14 other lands
> 14. LAND_GENERATION: 10 other lands
> 15. LAND_GENERATION: 8 other lands
> 16. LAND_GENERATION: 10 other lands
> 17. LAND_GENERATION: 8 other lands
> 18. LAND_GENERATION: 10 other lands
> 19. LAND_GENERATION: 10 other lands
> 20. LAND_GENERATION: 5 other lands
> 21. LAND_GENERATION: 10 other lands
> 22. LAND_GENERATION: 10 other lands
> 23. LAND_GENERATION: 5 other lands
> 24. LAND_GENERATION: 10 other lands
> 25. LAND_GENERATION: 10 other lands
> 26. LAND_GENERATION: 5 other lands
> 27. LAND_GENERATION: 10 other lands
> 28. LAND_GENERATION: 10 other lands
> 29. LAND_GENERATION: 10 other lands
> 30. LAND_GENERATION: 10 other lands
> 31. LAND_GENERATION: 10 other lands
> 32. LAND_GENERATION: 10 other lands
> 33. LAND_GENERATION: 10 other lands
> 34. LAND_GENERATION: 10 other lands
> 35. LAND_GENERATION: 10 other lands
> 36. LAND_GENERATION: 10 other lands
> 37. LAND_GENERATION: 10 other lands
> 38. LAND_GENERATION: 10 other lands (part 12)
> 39. LAND_GENERATION: 10 other lands (part 13)
> 40. LAND_GENERATION: 10 other lands (part 14)
> 41. LAND_GENERATION: 10 other lands (part 15)
> 42. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_D
> 43. LAND_GENERATION: 10 other lands (part 16)
> 44. LAND_GENERATION: 10 other lands (part 17)
> 45. LAND_GENERATION: 10 other lands (part 18)
> 46. LAND_GENERATION: 10 other lands (part 19)
> 47. LAND_GENERATION: 10 other lands
> 48. LAND_GENERATION: 10 other lands
> 49. LAND_GENERATION: 10 other lands
> 50. LAND_GENERATION: 10 other lands
> 51. LAND_GENERATION: 10 other lands
> 52. LAND_GENERATION: 10 other lands
> 53. LAND_GENERATION: 10 other lands
> 54. LAND_GENERATION: 10 other lands
> 55. LAND_GENERATION: 10 other lands
> 56. LAND_GENERATION: 10 other lands
> 57. LAND_GENERATION: 43 names
> 58. ELEVATION_GENERATION: remarks and small settings
> 59. TERRAIN_GENERATION: 45 names
> 60. TERRAIN_GENERATION: 56 patches of ground
> 61. TERRAIN_GENERATION: 9 patches of ground
> 62. TERRAIN_GENERATION: 54 patches of ground
> 63. TERRAIN_GENERATION: 66 patches of ground
> 64. OBJECTS_GENERATION: remarks and small settings
> 65. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 66. OBJECTS_GENERATION: 24 objects
> 67. OBJECTS_GENERATION: 47 objects
> 68. OBJECTS_GENERATION: 19 objects
> 69. OBJECTS_GENERATION: 1 name
> 70. OBJECTS_GENERATION: 12 objects
> 71. OBJECTS_GENERATION: 13 objects
> 72. OBJECTS_GENERATION: 4 names
> 73. OBJECTS_GENERATION: 1 name
> 74. OBJECTS_GENERATION: 12 names
> 75. OBJECTS_GENERATION: 12 objects
> 76. OBJECTS_GENERATION: 9 objects
> 77. OBJECTS_GENERATION: 1 name
> 78. OBJECTS_GENERATION: 2 objects
>
> The script has 251,893 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: ENORMOUS_MOUNTAIN_D, MOUNTAIN_TERRAIN = 32, MOUNTAIN_SIZE_JF, MOUNTAIN_SIZE_JE, MOUNTAIN_SIZE_JD, MOUNTAIN_SIZE_JC, MOUNTAIN_SIZE_JB, MOUNTAIN_SIZE_JA, MOUNTAIN_SIZE_IF, MOUNTAIN_SIZE_IE, MOUNTAIN_SIZE_ID, MOUNTAIN_SIZE_IC, MOUNTAIN_SIZE_IB, MOUNTAIN_SIZE_IA, MOUNTAIN_SIZE_HF, MOUNTAIN_SIZE_HE, MOUNTAIN_SIZE_HD, MOUNTAIN_SIZE_HC, MOUNTAIN_SIZE_HB, MOUNTAIN_SIZE_HA, MOUNTAIN_SIZE_GF, MOUNTAIN_SIZE_GE, MOUNTAIN_SIZE_GD, MOUNTAIN_SIZE_GC, and 879 more.
>
> The last lines:
> ```rms
> 				percent_chance 16
> 					number_of_tiles 120
> 					base_size 4
> 					base_elevation 15
> 				percent_chance 17
> 					number_of_tiles 128
> 					base_size 4
> 					base_elevation 16
> 			end_random
>
> 			land_position rnd(40,42) 97
> 			land_id 500
> 		}
>
> 		create_land
> 		{
> 			terrain_type MOUNTAIN_TERRAIN
>
> 			start_random
> 				percent_chance 17
> 					number_of_tiles 48
> 					base_size 2
> 					base_elevation 12
> 				percent_chance 16
> 					number_of_tiles 76
> 					base_size 3
> 					base_elevation 12
> 				percent_chance 17
> 					number_of_tiles 86
> 					base_size 3
> 					base_elevation 13
> 				percent_chance 17
> 					number_of_tiles 114
> 					base_size 4
> 					base_elevation 14
> 				percent_chance 16
> 					number_of_tiles 120
> 					base_size 4
> 					base_elevation 15
> 				percent_chance 17
> 					number_of_tiles 128
> 					base_size 4
> 					base_elevation 16
> 			end_random
>
> 			land_position rnd(40,42) 99
> 			land_id 500
> 		}
> 	endif
> ```
>
> Write chapter 42 of 78, and only that: LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_D
> Close every block that you open.

**Vitruvius:** > *[Map of 6,547 characters, whole in the lesson itself.]*

---

### 408

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Lake Nomad: shallow, water and deep water, with transport ship and fishing ship.
>
> The table of contents:
> 1. before the first section: 10 names (DLC, DLC_NO_WK, WOLOLOKINGDOMS, HD_EDITION_DLC and 4 more); asks for DE_AVAILABLE, DLC_TIGER, UP_EXTENSION, DLC_COW and 1 more
> 2. before the first section: 183 names (PRIMARY_LAND_TYPE, SECONDARY_LAND_TYPE, TERTIARY_LAND_TYPE, QUATERNARY_LAND_TYPE and 25 more); asks for TEMPERATE_BIOME, WOLOLOKINGDOMS, DE_AVAILABLE, HIGHLAND_BIOME and 8 more
> 3. before the first section: 104 names (BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE, DEER_TYPE and 6 more); asks for TEMPERATE_ANIMALS, DLC, DE_AVAILABLE, SNOW_ANIMALS and 2 more
> 4. PLAYER_SETUP: 82 names (FISH_TYPE, SECONDARY_FISH_TYPE, SHORE_FISH_TYPE, DEEP_FISH_TYPE and 10 more); asks for DLC, DE_AVAILABLE, TROPICAL_ANIMALS, SAVANNAH_ANIMALS and 6 more
> 5. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: 1 name (BEACH_ICY); the lands of the players; 13 other lands; 16 patches of ground (ISLAND_LAND_TYPE, PRIMARY_FOREST_TYPE, SECONDARY_LAND_TYPE, SECONDARY_FOREST_TYPE, TERTIARY_FOREST_TYPE, TERTIARY_LAND_TYPE and 5 more); roads; asks for SINGLE_PLAYER_VERSION, SNOWY_BIOME, SAVANNAH_BIOME, JUNGLE_BIOME and 1 more
> 6. OBJECTS_GENERATION: 28 objects (KING, VILLAGER, TRANSPORT_SHIP, FISHING_SHIP, RELIC, BERRY_TYPE and 13 more); asks for REGICIDE, SINGLE_PLAYER_VERSION, TINY_MAP, SMALL_MAP and 3 more
>
> The script has 18,283 characters so far and stands in no section yet. Still open: `elseif JUNGLE_ANIMALS`.
>
> Names that exist: DEEP_FISH_TYPE = 451, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 53, FISH_TYPE = 456, BIRD_TYPE = 816, DEER_TYPE = 65, BOAR_TYPE = 822, SHEEP_IS_COW, SHEEP_TYPE = 833, BERRY_TYPE = 59, SAVANNAH_ANIMALS, TROPICAL_ANIMALS, SNOWY_WEATHER, THUNDERSTORM_WEATHER, RAINY_WEATHER, SUNNY_WEATHER, WOLOLOKINGDOMS, DLC, ASIAN_JUNGLE, TEMPERATE_JUNGLE, JUNGLE_ANIMALS, SNOW_ANIMALS, TERTIARY_STRAGGLER_TREE_TYPE = 411, SECONDARY_STRAGGLER_TREE_TYPE = 349, and 23 more.
>
> The last lines:
> ```rms
> 			percent_chance 25	if WOLOLOKINGDOMS #const BOAR_TYPE 412 elseif DE_AVAILABLE #const BOAR_TYPE 1301 else #const BOAR_TYPE 936	/* elephant */ endif
> 		end_random
> 	else
> 		start_random
> 			percent_chance 50	#const BOAR_TYPE 48		/* boar */
> 			percent_chance 50	#const BOAR_TYPE 822	/* javelina */
> 		end_random
> 	endif
>
> 	#const DEER_TYPE 65	/* deer */
>
> 	if DLC
> 		start_random
> 			percent_chance 5	#const BIRD_TYPE 96		/* hawk */
> 			percent_chance 80	#const BIRD_TYPE 816	/* macaw */
> 			percent_chance 5	if DE_AVAILABLE #const BIRD_TYPE 1305 else #const BIRD_TYPE 917	/* vulture */ endif
> 			percent_chance 5	#const BIRD_TYPE 1028	/* stork */
> 			percent_chance 5	#const BIRD_TYPE 1056	/* falcon */
> 		end_random
> 	else
> 		start_random
> 		percent_chance 20	#const BIRD_TYPE 96		/* hawk */
> 		percent_chance 80	#const BIRD_TYPE 816	/* macaw */
> 		end_random
> 	endif
> ```
>
> Write chapter 4 of 6, and only that: PLAYER_SETUP: 82 names (FISH_TYPE, SECONDARY_FISH_TYPE, SHORE_FISH_TYPE, DEEP_FISH_TYPE and 10 more); asks for DLC, DE_AVAILABLE, TROPICAL_ANIMALS, SAVANNAH_ANIMALS and 6 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,034 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - there is an `endif` too many
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 6,028 characters, whole in the lesson itself.]*

---

### 409

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Loch Ness: water shallow, snow and shallows. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 31 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 26 more); asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
> 2. LAND_GENERATION: 29 names (LOCH_TILES, LOCH_BASE, LOCH_CLUMPING, LOCH_ORIENTATION_A and 1 more); 47 other lands; asks for MAPSIZE_BELOW_SMALL, MAPSIZE_BELOW_MEDIUM, MAPSIZE_BELOW_NORMAL, MAPSIZE_BELOW_LARGE and 6 more
> 3. LAND_GENERATION: 46 names (SPAWN_TILES, UNEVEN_TEAMS, EVEN_TEAMS, SWITCH_A and 11 more); 4 other lands; asks for 2_PLAYER_GAME, 2_TEAM_GAME, 4_PLAYER_GAME, 6_PLAYER_GAME and 20 more
> 4. ELEVATION_GENERATION and CLIFF_GENERATION: 5 other lands; hills; asks for GENERATE_LAND_D, 4_PLAYER_GAME, LOCH_ORIENTATION_B, LOCH_ORIENTATION_A and 13 more
> 5. TERRAIN_GENERATION: 44 patches of ground (BASE_TERRAIN, LOCH_TERRAIN, PLACEHOLDER_TERRAIN_E, SHALLOWS, WATER_SHALLOW, PLACEHOLDER_TERRAIN_A and 1 more)
> 6. OBJECTS_GENERATION: 28 patches of ground (SHALLOWS, WATER_SHALLOW, WATER_MEDIUM, PLACEHOLDER_TERRAIN_A, LOCH_TERRAIN, SPAWN_TERRAIN and 10 more)
> 7. OBJECTS_GENERATION: 19 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, NESSIE and 15 more); 9 objects (NESSIE, PLACEHOLDER_GENERIC, GOLD, STONE); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 2 more
> 8. OBJECTS_GENERATION: 5 names
>
> The script has 10,964 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: LOCH_ORIENTATION_B, LOCH_ORIENTATION_A, SPAWN_TERRAIN = 6, LOCH_CLUMPING = 15, LOCH_BASE = 24, LOCH_TILES = 2688, CONFINED_INCREASE = 1, WATER_POND, RELIC_TERRAIN = 115, LOCH_BLEND_D = 0, LOCH_BLEND_C = 76, LOCH_BLEND_B = 122, LOCH_BLEND_A = 100, LOCH_TERRAIN = 5, LOCH_FOREST = 20, MIDDLE_TERRAIN = 32, BASE_BLEND_E = 120, BASE_BLEND_D = 121, BASE_BLEND_C = 5, BASE_BLEND_B = 122, BASE_BLEND_A = 100, BASE_TERRAIN = 0, BASE_FOREST_VARIATION = 20, BASE_FOREST = 19, and 11 more.
>
> The last lines:
> ```rms
> 		create_land { terrain_type WATER_SHALLOW number_of_tiles LOCH_TILES base_size LOCH_BASE clumping_factor LOCH_CLUMPING land_position rnd(32,34) rnd(67,69) land_id 500 }
> 		create_land { terrain_type WATER_SHALLOW number_of_tiles LOCH_TILES base_size LOCH_BASE clumping_factor LOCH_CLUMPING land_position rnd(29,31) rnd(70,72) land_id 500 }
> 		create_land { terrain_type WATER_SHALLOW number_of_tiles LOCH_TILES base_size LOCH_BASE clumping_factor LOCH_CLUMPING land_position rnd(25,27) rnd(74,76) land_id 500 }
> 		create_land { terrain_type WATER_SHALLOW number_of_tiles LOCH_TILES base_size LOCH_BASE clumping_factor LOCH_CLUMPING land_position rnd(22,24) rnd(77,79) land_id 500 }
> 		create_land { terrain_type WATER_SHALLOW number_of_tiles LOCH_TILES base_size LOCH_BASE clumping_factor LOCH_CLUMPING land_position rnd(19,21) rnd(79,81) land_id 500 }
> 	endif
> ```
>
> Write chapter 3 of 8, and only that: LAND_GENERATION: 46 names (SPAWN_TILES, UNEVEN_TEAMS, EVEN_TEAMS, SWITCH_A and 11 more); 4 other lands; asks for 2_PLAYER_GAME, 2_TEAM_GAME, 4_PLAYER_GAME, 6_PLAYER_GAME and 20 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,017 characters, whole in the lesson itself.]*

---

### 410

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Bf Rivers Lr: water, med water and deep water, with rock and outlaw.
>
> The table of contents:
> 1. before the first section: 188 names (PLACEHOLDER_TERRAIN, LAND_A, LAND_B, LAND_C and 37 more); asks for DE_AVAILABLE, DLC_TIGER, UP_EXTENSION, DLC_COW and 11 more
> 2. before the first section: 157 names (BEACH_TYPE, BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE and 6 more); asks for USE_RANDOM_BEACHES, DE_AVAILABLE, DLC_NO_WK, TEMPERATE_ANIMALS and 5 more
> 3. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 7 names (ROAD_KOTH, ISLAND_25, ISLAND_26, ISLAND_27 and 1 more); 8 changes to the game with `effect_amount`; the lands of the players; 4 other lands; hills; 18 patches of ground (MED_WATER, DEEP_WATER, LAND_A, PLACEHOLDER_TERRAIN, FOREST_A, LAND_B and 5 more); asks for UP_EXTENSION, SUNNY_WEATHER, RAINY_WEATHER, THUNDERSTORM_WEATHER and 21 more
> 4. CONNECTION_GENERATION and OBJECTS_GENERATION: 4 names (BEACH_ICY, REED_TREE, OUTLAW, MASKING_UNIT); roads; 14 objects (REED_TREE, ROCK, TOWN_CENTER, VILLAGER, SCOUT, KING and 7 more); asks for FIXED_POSITIONS, DE_AVAILABLE, REGICIDE, SPECIAL_CENTER and 6 more
> 5. OBJECTS_GENERATION: 18 objects (GOLD, STONE, SHEEP_TYPE, DEER_TYPE, BOAR_TYPE, PREDATOR_TYPE and 2 more); asks for DEATH_MATCH, DEFEND_WONDER, DE_AVAILABLE
> 6. OBJECTS_GENERATION: 14 objects (GOLD, STONE, BERRY_TYPE, STRAGGLER_A, STRAGGLER_B, STRAGGLER_C and 7 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
>
> The script has 20,416 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: DEER_TYPE = 65, BOAR_TYPE = 48, BERRY_TYPE = 59, SNOWY_WEATHER, THUNDERSTORM_WEATHER, RAINY_WEATHER, SUNNY_WEATHER, AUTUMN_BIOME, FOREST_C = 10, FOREST_B = 10, FOREST_A = 13, LEAF_TYPE = 14, LAND_D = 9, LAND_C = 6, LAND_B = 3, LAND_A = 14, SAVANNAH_BIOME, JUNGLE_BIOME, SNOWY_BIOME, PLACEHOLDER_TERRAIN = 8, BOOSTED_RESOURCES, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, and 26 more.
>
> The last lines:
> ```rms
> 		end_random
> 	else 	#const PREDATOR_TYPE 126	/* wolf */ endif
>
> 	if DLC
> 		start_random
> 			percent_chance 20	#const BIRD_TYPE 96		/* hawk */
> 			percent_chance 20	#const BIRD_TYPE 816	/* macaw */
> 			percent_chance 20	if DE_AVAILABLE #const BIRD_TYPE 1305 else #const BIRD_TYPE 917	/* vulture */ endif
> 			percent_chance 20	#const BIRD_TYPE 1028	/* stork */
> 			percent_chance 20	#const BIRD_TYPE 1056	/* falcon */
> 		end_random
> 	else
> 		start_random
> 		percent_chance 50	#const BIRD_TYPE 96		/* hawk */
> 		percent_chance 50	#const BIRD_TYPE 816	/* macaw */
> 		end_random
> 	endif
>
> 	#const FISH_TYPE 458			/* snapper */
> 	#const SECONDARY_FISH_TYPE 455	/* dorado */
>
> 	if DLC
> 		start_random
> 			percent_chance 50	#const SHORE_FISH_TYPE 69	/* shore fish */
> 			percent_chance 50	#const SHORE_FISH_TYPE 1141	/* box turtles */
> 		end_random
> 	else #const SHORE_FISH_TYPE 69	/* shore fish */ endif
>
> endif
> ```
>
> Write chapter 3 of 6, and only that: PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 7 names (ROAD_KOTH, ISLAND_25, ISLAND_26, ISLAND_27 and 1 more); 8 changes to the game with `effect_amount`; the lands of the players; 4 other lands; hills; 18 patches of ground (MED_WATER, DEEP_WATER, LAND_A, PLACEHOLDER_TERRAIN, FOREST_A, LAND_B and 5 more); asks for UP_EXTENSION, SUNNY_WEATHER, RAINY_WEATHER, THUNDERSTORM_WEATHER and 21 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,926 characters, whole in the lesson itself.]*

---

### 411

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Canals: shallows and water shallow, with oysters. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 28 names
> 2. LAND_GENERATION: 11 names
> 3. LAND_GENERATION: 22 other lands
> 4. LAND_GENERATION: 22 other lands
> 5. LAND_GENERATION: 22 other lands
> 6. LAND_GENERATION: 22 other lands
> 7. LAND_GENERATION: 22 other lands
> 8. LAND_GENERATION: 22 other lands
> 9. LAND_GENERATION: 22 other lands (part 7)
> 10. LAND_GENERATION: 22 other lands (part 8)
> 11. LAND_GENERATION: 22 other lands (part 9)
> 12. LAND_GENERATION: 22 other lands (part 10)
> 13. CLIFF_GENERATION: the lands of the players; 18 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 10 more
> 14. TERRAIN_GENERATION: 42 patches of ground (PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN); asks for MAPSIZE_ABOVE_MONSTROUS, MAPSIZE_ABOVE_INCREDIBLE, MAPSIZE_ABOVE_COLOSSAL, MAPSIZE_ABOVE_ENORMOUS and 2 more
> 15. TERRAIN_GENERATION: 41 patches of ground (PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN); asks for MAPSIZE_ABOVE_HUGE, MAPSIZE_ABOVE_LARGE, MAPSIZE_ABOVE_NORMAL, MAPSIZE_ABOVE_MEDIUM and 3 more
> 16. TERRAIN_GENERATION: 65 patches of ground (SPAWN_TERRAIN, BASE_TERRAIN, BASE_FOREST, PLACEHOLDER_TERRAIN_A, EDGE_TERRAIN, BASE_BLEND_A and 7 more)
> 17. CONNECTION_GENERATION: remarks and small settings
> 18. OBJECTS_GENERATION: 35 names
>
> The script has 72,033 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: FOREST_ZONE = 0, FOREST_IDENTIFICATION = 500, FOREST_ELEVATION = 0, FOREST_AVOIDANCE = 0, FOREST_CLUMPING = 15, FOREST_BASE = 2, OUTSIDE_FOREST = 19, SPAWN_TERRAIN = 76, CONFINED_INCREASE = 1, WATER_POND, MIDDLE_TERRAIN = 100, OUTSIDE_FOREST_VARIATION = 21, EDGE_TERRAIN = 5, BASE_BLEND_D = 76, BASE_BLEND_C = 122, BASE_BLEND_B = 5, BASE_BLEND_A = 3, BASE_TERRAIN = 0, BASE_FOREST_VARIATION = 20, BASE_FOREST = 20, SPAWN_BLEND_B = 122, SPAWN_BLEND_A = 100, SPAWN_FOREST = 48, SEABED_TERRAIN = 2, and 9 more.
>
> The last lines:
> ```rms
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 92 26 }
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 92 27 }
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 93 28 }
> ```
>
> Write chapter 13 of 18, and only that: CLIFF_GENERATION: the lands of the players; 18 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 10 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,064 characters, whole in the lesson itself.]*

---

### 412

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Fallof Rome: dirt, road2 and road, with roman ruins, skeleton and cypress tree.
>
> The table of contents:
> 1. PLAYER_SETUP: asks for 2_PLAYER_GAME, 3_PLAYER_GAME, 4_PLAYER_GAME, 5_PLAYER_GAME and 3 more
> 2. LAND_GENERATION: 69 names
> 3. LAND_GENERATION: 5 names
> 4. LAND_GENERATION: 13 names
> 5. LAND_GENERATION: 8 names
> 6. LAND_GENERATION: the lands of the players
> 7. LAND_GENERATION: 4 names
> 8. LAND_GENERATION: 48 other lands
> 9. TERRAIN_GENERATION: 4 names
> 10. TERRAIN_GENERATION: 1 name
> 11. ELEVATION_GENERATION and OBJECTS_GENERATION: 18 names
> 12. OBJECTS_GENERATION: 32 objects
> 13. OBJECTS_GENERATION: 30 objects
> 14. OBJECTS_GENERATION: 29 objects
> 15. OBJECTS_GENERATION: 21 objects
> 16. OBJECTS_GENERATION: 27 objects
> 17. OBJECTS_GENERATION: 5 names (ACTIVATE_MIL_SMALL, ACTIVATE_MIL_MEDIUM); 28 objects (SKELETON, GOODSIES, BROKENCARTIE, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER and 7 more); asks for MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM
> 18. OBJECTS_GENERATION: 31 objects (MRLEGGO, STABLE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON and 6 more)
> 19. OBJECTS_GENERATION: 31 objects (PEKNASOCHA, BARRACKS, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER, MRLEGGO and 6 more)
> 20. OBJECTS_GENERATION: 23 objects (MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, PEKNASOCHA, ARCHERY_RANGE and 5 more)
> 21. OBJECTS_GENERATION: 29 objects (STABLE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, PEKNASOCHA and 6 more); asks for ACTIVATE_MIL_SMALL
> 22. OBJECTS_GENERATION: 19 objects (SKELETON, PEKNASOCHA, BARRACKS, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER and 5 more)
> 23. OBJECTS_GENERATION: 28 objects (STABLE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, PEKNASOCHA and 5 more); asks for ACTIVATE_MIL_MEDIUM
> 24. OBJECTS_GENERATION: 8 names (FOR_CASTLEPUSH16, FOR_CASTLEPUSH18, FOR_CASTLEPUSH20); 27 objects (ROMAN_RUINS, SKELETON, PEKNASOCHA, BARRACKS, CYPRESS_TREE, OLIVE_TREE and 10 more); asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 9 more
> 25. OBJECTS_GENERATION: 38 objects (ARCHERY_RANGE, MONASTERY, FLOWERS_1, FLOWERS_2, FLOWERS_3, STRANGETRADE and 10 more); asks for FOR_CASTLEPUSH16, FOR_CASTLEPUSH18, FOR_CASTLEPUSH20, FOR_CASTLEPUSH22 and 2 more
> 26. OBJECTS_GENERATION: 42 objects
>
> The script has 126,331 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: ACTIVATE_MIL_SMALL, PEKNASOCHA = 1279, STRANGETORCH = 1377, MRLEGGO = 1, ACTIVATE_MIL_MEDIUM, ACTIVATE_TRADE_MEDIUM, ACTIVATE_TRADE_SMALL, BLANKOBJECT = 647, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, GOODSIES = 1321, BROKENCARTIE = 858, NOVASOCHA = 1279, STRANGETRADE = 1647, ALARIC_THE_GOTH = 223, BR_HIGHERELEVATION, FOR_SPACINGROAD4, BR_BIGGERMAP, BR_MEDIUMMAP, BR_SMALLMAP, BR_TINYMAP, TEREN_D = 25, and 18 more.
>
> Actor areas that are taken: 430 (ARCHERY_RANGE), 432 (MAP_REVEALER), 431 (STRANGETORCH), 433 (MAP_REVEALER), 440 (STABLE), 442 (MAP_REVEALER), 441 (STRANGETORCH), 443 (MAP_REVEALER), 450 (STABLE), 452 (MAP_REVEALER), 451 (STRANGETORCH), 453 (MAP_REVEALER), 460 (BARRACKS), 462 (MAP_REVEALER), 461 (STRANGETORCH), 463 (MAP_REVEALER), 470 (ARCHERY_RANGE), 472 (MAP_REVEALER), 471 (STRANGETORCH), 473 (MAP_REVEALER).
>
> The last lines:
> ```rms
> }
>
> create_object CYPRESS_TREE
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 473
>   avoid_actor_area 470
>   temp_min_distance_group_placement 3
>   min_distance_group_placement 1
> }
>
> create_object OLIVE_TREE
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 473
>   avoid_actor_area 470
>   temp_min_distance_group_placement 4
>   min_distance_group_placement 1
> }
>
> create_object GUARD_TOWER
> {
>   number_of_objects 1
>   number_of_groups 2
>   set_gaia_object_only
>   actor_area_to_place_in 473
>   avoid_actor_area 472
>   temp_min_distance_group_placement 4
> }
>
> create_object MRLEGGO
> {
>   number_of_objects 2
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 473
>   temp_min_distance_group_placement 2
>   set_gaia_unconvertible
>   terrain_to_place_on ROAD2
> }
> ```
>
> Write chapter 21 of 26, and only that: OBJECTS_GENERATION: 29 objects (STABLE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, PEKNASOCHA and 6 more); asks for ACTIVATE_MIL_SMALL
> Close every block that you open.

**Vitruvius:** > *[Map of 6,502 characters, whole in the lesson itself.]*

---

### 413

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: The Unknown: water, grass3 and grass, with forage, deer and palmtree.
>
> The table of contents:
> 1. PLAYER_SETUP: 98 names (WATER_MAP, FOREST_MAP, LAND_MAP, GRASS_TILE and 94 more)
> 2. PLAYER_SETUP: 121 names (STANDARD_FOREST, HIGH_FOREST, EXTRA_HIGH_FOREST, LOW_FOREST and 67 more); asks for LAND_MAP, LAND1, LAND2, LAND3 and 5 more
> 3. PLAYER_SETUP: 67 names (STANDARD_SHORE_FISH, HIGH_SHORE_FISH, EXTRA_HIGH_SHORE_FISH, LOW_SHORE_FISH and 63 more)
> 4. LAND_GENERATION: 4 other lands; asks for WATER_MAP, LAND_MAP, GRASS_TILE, TROPICAL_TILE and 20 more
> 5. LAND_GENERATION: 4 other lands; asks for OTHERSMALL_1, WATER_MAP, GRASS_TILE, TROPICAL_TILE and 20 more
> 6. LAND_GENERATION: the lands of the players; 7 other lands; asks for OTHERSMALL_5, WATER_MAP, GRASS_TILE, TROPICAL_TILE and 70 more
> 7. TERRAIN_GENERATION: 7 patches of ground
> 8. TERRAIN_GENERATION: 13 patches of ground
> 9. OBJECTS_GENERATION: 15 objects
> 10. OBJECTS_GENERATION: 11 objects
> 11. OBJECTS_GENERATION: 7 objects
> 12. OBJECTS_GENERATION: 6 objects
> 13. OBJECTS_GENERATION: 12 objects
> 14. OBJECTS_GENERATION: 21 objects
> 15. ELEVATION_GENERATION and CLIFF_GENERATION and CONNECTION_GENERATION: hills
>
> The script has 6,265 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: LAND10, LAND9, LAND8, LAND7, LAND4, LAND3, LAND2, LAND1, LAND_MAP, LAND6, LAND5, MEDIUM_CONNECTIONS, WIDE_CONNECTIONS, NARROW_CONNECTIONS, ALL_PLAYERS_CONNECTIONS, TEAM_CONNECTIONS, ALL_CONNECTIONS, NO_CONNECTIONS, NO_CLIFF, NORMAL_CLIFF, LOW_CLIFF, HIGH_CLIFF, NO_ELEVATION, NORMAL_ELEVATION, and 74 more.
>
> The last lines:
> ```rms
> end_random
>
> /* Select Connection Information */
> start_random
> percent_chance    	   30
> #define			NO_CONNECTIONS
> percent_chance    	   20
> #define			ALL_CONNECTIONS
> percent_chance		   30
> #define			TEAM_CONNECTIONS
> percent_chance		   20
> #define			ALL_PLAYERS_CONNECTIONS
> end_random
>
> start_random
> percent_chance    	   30
> #define			NARROW_CONNECTIONS
> percent_chance    	   25
> #define			WIDE_CONNECTIONS
> percent_chance		   45
> #define			MEDIUM_CONNECTIONS
> end_random
>
> /* Select Player Land Percent */
> start_random
> percent_chance		   10
> #define			LAND1
> percent_chance		   10
> #define			LAND2
> percent_chance		   10
> #define			LAND3
> percent_chance		   10
> #define			LAND4
> percent_chance		   10
> #define			LAND5
> percent_chance		   10
> #define			LAND6
> percent_chance		   10
> #define			LAND7
> percent_chance		   10
> #define			LAND8
> percent_chance		   10
> #define			LAND9
> percent_chance		   10
> #define			LAND10
> end_random
> ```
>
> Write chapter 2 of 15, and only that: PLAYER_SETUP: 121 names (STANDARD_FOREST, HIGH_FOREST, EXTRA_HIGH_FOREST, LOW_FOREST and 67 more); asks for LAND_MAP, LAND1, LAND2, LAND3 and 5 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,528 characters, whole in the lesson itself.]*

---

### 414

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Vulpine, with felled tree. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 8 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION: 44 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 39 more); 8 changes to the game with `effect_amount`; 17 other lands; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
2. CLIFF_GENERATION and TERRAIN_GENERATION: 43 patches of ground (MIDDLE_TERRAIN, PLACEHOLDER_TERRAIN_A, BASE_TERRAIN, BASE_FOREST, BASE_TERRAIN_VARIATION_A, BASE_TERRAIN_VARIATION_B and 12 more)
3. OBJECTS_GENERATION: remarks and small settings
4. OBJECTS_GENERATION: 21 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, HUNTABLE_SMALL_COUNT and 17 more); 3 objects (PLACEHOLDER_GENERIC, REVEALER_SMALL, SPECIAL_BUILDING); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 2 more
5. OBJECTS_GENERATION: 4 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for INFINITE_RESOURCES
6. OBJECTS_GENERATION: 3 objects (STONE, PLACEHOLDER_GENERIC, HUNTABLE_SMALL_B)
7. OBJECTS_GENERATION: 3 objects (FURBEARER_B); asks for LESS_THAN_THREE_PLAYERS, LESS_THAN_FIVE_PLAYERS, LESS_THAN_SEVEN_PLAYERS
8. OBJECTS_GENERATION: 10 names (FRESHWATER_COUNT, SALTWATER_COUNT, STRAGGLER_GROUPS, EXTRA_STUFF and 6 more); 9 objects (RELIC, LAZY_MALE, LAZY_FEMALE, STUMP, FELLED_TREE, PLANT_BUSH and 2 more); asks for DEATH_MATCH, MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL and 15 more

---

### 415

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Murkwood: shallows yellow, water shallow and bogland. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 9 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP: 36 names (MAPSCALE_MODIFIER, HERDABLE_A, HERDABLE_B, S_STRAGGLER and 31 more); 2 changes to the game with `effect_amount`; asks for OVERWRITES, MAP_CONSTANTS, INDOMALAYAN_TROPICAL, EMPIRE_WARS_MODE and 1 more
2. LAND_GENERATION: 37 names (MAINLAND_LOCK_CHANCE, GENERATE_LAND_1, GENERATE_LAND_2, GENERATE_LAND_3 and 5 more); the lands of the players; 9 other lands; asks for NOMAD_START, 1_PLAYER_GAME, 2_PLAYER_GAME, 3_PLAYER_GAME and 27 more
3. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: hills; 37 patches of ground (SHALLOWS_SWAMP, PLACEHOLDER_TERRAIN_A, PLACEHOLDER_TERRAIN_B, SHALLOWS_YELLOW, OUTSIDE_FOREST, PLACEHOLDER_TERRAIN_C)
4. TERRAIN_GENERATION: 52 patches of ground (PLACEHOLDER_TERRAIN_C, SHALLOWS_YELLOW, OUTSIDE_FOREST, OUTSIDE_FOREST_VARIATION_A, BOULDER_TERRAIN, OUTSIDE_FOREST_VARIATION_B and 15 more); asks for COLLAPSE, EMPIRE_WARS_MODE
5. OBJECTS_GENERATION: 4 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, PRELIMINARIES); 27 objects (PLACEHOLDER_GENERIC_TILE, TREE_REEDS, GRASS_SINGLE_GREEN, PLACEHOLDER_HYBRID_TILE, PLACEHOLDER_GENERIC); asks for TERRAIN_DEBUGGING, PRELIMINARIES
6. OBJECTS_GENERATION: 16 names (FORAGE_BUSH_NEUTRAL_SIZE, HERDABLE_NEUTRAL_SMALL_COUNT, HERDABLE_NEUTRAL_SMALL_GROUPS, HERDABLE_NEUTRAL_COUNT and 5 more); 3 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for NOMAD_START, DEATH_MATCH, INFINITE_RESOURCES, HERDABLE_GAME
7. OBJECTS_GENERATION: 4 objects (PLACEHOLDER_GENERIC, STONE, HERDABLE_SMALL_B)
8. OBJECTS_GENERATION: 6 objects (HERDABLE_B, HUNTABLE_SMALL_B, HUNTABLE_B, LUREABLE_B); asks for HERDABLE_GAME
9. OBJECTS_GENERATION: 9 names (FRESHWATER_COUNT, FRESHWATER_SPACING, STRAGGLER_GROUPS, STRAGGLER_DISTANCE and 5 more); 13 objects (AESTHETIC_A, AESTHETIC_B, GRASS_SINGLE_GREEN, PLACEHOLDER_GENERIC_TILE, BUSH_B, STUMP); asks for DEATH_MATCH, EXTRA_STUFF, EMPIRE_WARS_MODE, ESCALATION_MODE and 1 more

---

[Next page](great_v1_28.md)
