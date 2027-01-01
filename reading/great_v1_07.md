# Giant maps, chapter by chapter, page 7 of 30

### 94

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Seasons: water medium, water shallow and snow light. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 4 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 78 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 25 more); 11 changes to the game with `effect_amount`; the lands of the players; hills; asks for SEASON_RANDOM, OVERWRITES, MAP_CONSTANTS, SEASON_SPRING and 18 more
2. TERRAIN_GENERATION: 11 names (PLAYER_FOREST_TILES, PLAYER_FOREST_CLUMPS, PLAYER_FOREST_AVOIDANCE, PLAYER_FOREST_AVOIDANCE_EXTERNAL and 7 more); 43 patches of ground (PLACEHOLDER_TERRAIN_A, COASTAL_TERRAIN, SPAWN_TERRAIN, SPAWN_PLACEHOLDER)
3. TERRAIN_GENERATION: 51 patches of ground (SPAWN_TERRAIN, SPAWN_FOREST_VARIATION, SPAWN_BLEND_A, SPAWN_BLEND_B, SPAWN_BLEND_C, SPAWN_BLEND_D and 7 more); asks for SEASON_WINTER, SEASON_AUTUMN, SEASON_SUMMER
4. OBJECTS_GENERATION: 79 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, FORAGE_BUSH_PRIMARY_SIZE and 44 more); 4 objects (PLACEHOLDER_GENERIC, FORAGE_BUSH, HUNTABLE_SMALL_A, HUNTABLE_A); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, SEASON_WINTER and 10 more

---

### 95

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
> 31. LAND_GENERATION: 10 other lands (part 7)
> 32. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_B
> 33. LAND_GENERATION: 10 other lands (part 8)
> 34. LAND_GENERATION: 10 other lands (part 9)
> 35. LAND_GENERATION: 10 other lands (part 10)
> 36. LAND_GENERATION: 10 other lands (part 11)
> 37. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_C
> 38. LAND_GENERATION: 10 other lands (part 12)
> 39. LAND_GENERATION: 10 other lands (part 13)
> 40. LAND_GENERATION: 10 other lands
> 41. LAND_GENERATION: 10 other lands
> 42. LAND_GENERATION: 10 other lands
> 43. LAND_GENERATION: 10 other lands
> 44. LAND_GENERATION: 10 other lands
> 45. LAND_GENERATION: 10 other lands
> 46. LAND_GENERATION: 10 other lands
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
> The script has 206,150 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_B`.
>
> Names that exist: MOUNTAIN_TERRAIN = 32, MOUNTAIN_SIZE_JF, MOUNTAIN_SIZE_JE, MOUNTAIN_SIZE_JD, MOUNTAIN_SIZE_JC, MOUNTAIN_SIZE_JB, MOUNTAIN_SIZE_JA, MOUNTAIN_SIZE_IF, MOUNTAIN_SIZE_IE, MOUNTAIN_SIZE_ID, MOUNTAIN_SIZE_IC, MOUNTAIN_SIZE_IB, MOUNTAIN_SIZE_IA, MOUNTAIN_SIZE_HF, MOUNTAIN_SIZE_HE, MOUNTAIN_SIZE_HD, MOUNTAIN_SIZE_HC, MOUNTAIN_SIZE_HB, MOUNTAIN_SIZE_HA, MOUNTAIN_SIZE_GF, MOUNTAIN_SIZE_GE, MOUNTAIN_SIZE_GD, MOUNTAIN_SIZE_GC, MOUNTAIN_SIZE_GB, and 879 more.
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
> 			land_position rnd(44,46) 57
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
> 			land_position rnd(44,46) 59
> 			land_id 500
> 		}
> ```
>
> Write chapter 35 of 78, and only that: LAND_GENERATION: 10 other lands (part 10)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,528 characters, whole in the lesson itself.]*

---

### 96

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Battleonthe Ice: grass2, road2 and ice, with snowpinetree, skeleton and guard tower.
>
> The table of contents:
> 1. PLAYER_SETUP: asks for 2_PLAYER_GAME, 3_PLAYER_GAME, 4_PLAYER_GAME, 5_PLAYER_GAME and 3 more
> 2. LAND_GENERATION: 72 names
> 3. LAND_GENERATION: 9 names
> 4. LAND_GENERATION: 13 names
> 5. LAND_GENERATION: 8 names
> 6. LAND_GENERATION: the lands of the players
> 7. LAND_GENERATION: 5 names
> 8. LAND_GENERATION: 44 other lands
> 9. TERRAIN_GENERATION: 6 names
> 10. ELEVATION_GENERATION: 3 names
> 11. OBJECTS_GENERATION: 32 names
> 12. OBJECTS_GENERATION: 31 objects
> 13. OBJECTS_GENERATION: 30 objects
> 14. OBJECTS_GENERATION: 29 objects
> 15. OBJECTS_GENERATION: 26 objects
> 16. OBJECTS_GENERATION: 27 objects
> 17. OBJECTS_GENERATION: 5 names
> 18. OBJECTS_GENERATION: 32 objects (STABLE, MAP_REVEALER, FLAG_A, SKELETON, PEKNASOCHA, BARRACKS and 4 more)
> 19. OBJECTS_GENERATION: 31 objects (MRLEGGO, STABLE, MAP_REVEALER, FLAG_A, SKELETON, PEKNASOCHA and 4 more)
> 20. OBJECTS_GENERATION: 30 objects (SNOWPINETREE, GUARD_TOWER, MRLEGGO, ARCHERY_RANGE, MAP_REVEALER, FLAG_A and 4 more); asks for ACTIVATE_MIL_SMALL
> 21. OBJECTS_GENERATION: 28 objects (PEKNASOCHA, ARCHERY_RANGE, SNOWPINETREE, GUARD_TOWER, MRLEGGO, STABLE and 4 more)
> 22. OBJECTS_GENERATION: 29 objects (STABLE, MAP_REVEALER, FLAG_A, SKELETON, PEKNASOCHA, ARCHERY_RANGE and 4 more); asks for ACTIVATE_MIL_MEDIUM
> 23. OBJECTS_GENERATION: 27 objects (SNOWPINETREE, GUARD_TOWER, MRLEGGO, ARCHERY_RANGE, MAP_REVEALER, FLAG_A and 15 more)
>
> The script has 133,184 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: ACTIVATE_MIL_MEDIUM, PEKNASOCHA = 1279, MRLEGGO = 25, ACTIVATE_MIL_SMALL, ECOCAMPTERRAIN = 6, ACTIVATE_TRADE_MEDIUM, ACTIVATE_TRADE_SMALL, STRANGETORCH = 1377, TEMPOBJECT = 278, BRCAMPS_ECOGRASS2, BLANKOBJECT = 647, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, GOODSIES = 1321, BROKENCARTIE = 858, NOVASOCHA = 1279, STRANGETRADE = 1647, GUARD_BATTLEELEPHANT = 1132, GUARD_KARAMBIT = 1123, GUARD_AMAZONARCHER = 850, GUARD_AMAZONWARRIOR = 825, MRJAYAVIRA = 1164, and 37 more.
>
> Actor areas that are taken: 470 (ARCHERY_RANGE), 472 (MAP_REVEALER), 471 (FLAG_A), 473 (MAP_REVEALER), 480 (STABLE), 482 (MAP_REVEALER), 481 (FLAG_A), 483 (MAP_REVEALER), 490 (STABLE), 492 (MAP_REVEALER), 491 (FLAG_A), 493 (MAP_REVEALER), 500 (STABLE), 502 (MAP_REVEALER), 501 (FLAG_A), 503 (MAP_REVEALER), 510 (ARCHERY_RANGE), 512 (MAP_REVEALER), 511 (FLAG_A), 513 (MAP_REVEALER).
>
> The last lines:
> ```rms
> }
>
> create_object SNOWPINETREE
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
> create_object SNOWPINETREE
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
> Write chapter 22 of 23, and only that: OBJECTS_GENERATION: 29 objects (STABLE, MAP_REVEALER, FLAG_A, SKELETON, PEKNASOCHA, ARCHERY_RANGE and 4 more); asks for ACTIVATE_MIL_MEDIUM
> Close every block that you open.

**Vitruvius:** > *[Map of 6,525 characters, whole in the lesson itself.]*

---

### 97

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Shoals, in the Tropical manner, with monastery and fishing ship. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 28 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 32 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 28 more); asks for OVERWRITES, MAP_CONSTANTS
2. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
3. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
4. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
5. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
6. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
8. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
9. PLAYER_SETUP: 8 names (PRELIMINARIES, EMPIRE_WARS, FEUDAL_AGE_START, NOMAD_START and 2 more); 105 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, NOMAD_MAP and 5 more
10. PLAYER_SETUP: 16 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 12 more); 91 changes to the game with `effect_amount`
11. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: the lands of the players; 1 other land; hills; 32 patches of ground (WATER_A, BETWEEN_TERRAIN, BASE_TERRAIN, TERRAIN_SHALLOWS, BASE_FOREST, BASE_FOREST_VARIATION_A and 10 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 20 more
12. CONNECTION_GENERATION: roads
13. OBJECTS_GENERATION: remarks and small settings
14. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
15. OBJECTS_GENERATION: 28 objects (PH_GENERIC_OFF, PH_GENERIC_ON); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 6 more
16. OBJECTS_GENERATION: 40 objects (PH_GENERIC_OFF)
17. OBJECTS_GENERATION: 19 objects (PH_GENERIC_ON, PH_GENERIC_OFF, PH_COMPOSITE_ON, PH_COMPOSITE_OFF, SEA_WALL, PH_HYBRID_ON and 1 more); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 7 more
18. OBJECTS_GENERATION: 19 objects (S_STRAGGLER, PH_GENERIC_OFF, SHRUB, GOLD, STONE); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE
19. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, GOLD, STONE); asks for DEBUG_MODE, EMPIRE_WARS, SMALL_MAP, MEDIUM_MAP
20. OBJECTS_GENERATION: 4 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D); 26 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A, REVEALER_TEMPORARY, UNGULATE_B and 1 more); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 14 more
21. OBJECTS_GENERATION: 9 objects (CROCODILE, TIGER, O_STRAGGLER, RELIC, GOLD, UNGULATE_B and 1 more); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS, LEGACY_RELICS and 8 more
22. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 9 objects (PH_WATER_ON, TREE_REEDS, TREE_MANGROVE)
23. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 22 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, FARM, MILL, VILLAGER); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 12 more
24. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, MILL, VILLAGER, DOCK, PH_HYBRID_ON, FISHING_SHIP and 1 more); asks for ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
25. OBJECTS_GENERATION: 12 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH)
26. OBJECTS_GENERATION: 1 name (AESTHETICS); 9 objects (BIRD_A, BIRD_B, PH_WATER_ON, ROCK_BEACH, PH_GENERIC_ON); asks for AESTHETICS
27. OBJECTS_GENERATION: 2 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
28. OBJECTS_GENERATION: 1 object (RELIC); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME and 10 more

---

### 98

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Mongolia: snow light. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 57 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 25 more); the lands of the players; hills; asks for OVERWRITES, MAP_CONSTANTS, SEASON_SPRING, SEASON_SUMMER and 17 more
> 2. TERRAIN_GENERATION and CONNECTION_GENERATION: 10 names (PLAYER_FOREST_TILES, PLAYER_FOREST_CLUMPS, PLAYER_FOREST_AVOIDANCE, PLAYER_FOREST_AVOIDANCE_EXTERNAL and 6 more); 35 patches of ground (BASE_FOREST, BASE_BLEND_A, BASE_BLEND_B, BASE_BLEND_C, SNOW_LIGHT, BASE_FOREST_VARIATION_A and 2 more); roads; asks for SEASON_SUMMER, SEASON_AUTUMN, SEASON_WINTER
> 3. OBJECTS_GENERATION: 24 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, HUNTABLE_COUNT and 20 more); 1 object (HUNTABLE_B); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 5 more
>
> The script has 3,932 characters so far and stands in <CLIFF_GENERATION>. No `if` is open.
>
> Names that exist: BASE_BLEND_C = 102, BASE_BLEND_B = 0, BASE_BLEND_A = 11, BASE_TERRAIN = 3, BASE_FOREST_VARIATION_B = 19, BASE_FOREST_VARIATION_A = 19, BASE_FOREST = 21, SEASON_WINTER, SEASON_AUTUMN, SEASON_SUMMER, CLIFF_MAXIMUM_LENGTH = 10, CLIFF_MINIMUM_LENGTH = 6, CLIFF_MAXIMUM_COUNT = 64, CLIFF_MINIMUM_COUNT = 48, CLIFF_ENABLE, CONFINED_INCREASE = 1, WATER_NONE, SPAWN_TERRAIN = 3, SPAWN_FOREST = 21, BEACH_TERRAIN = 2, STRAGGLER_NEUTRAL = 350, STRAGGLER_SPAWN = 350, SEASON_SPRING, MAP_CONSTANTS, and 5 more.
>
> The last lines:
> ```rms
> 		elseif MAPSIZE_NORMAL
> 			circle_radius 36 3
> 		elseif MAPSIZE_LARGE
> 			circle_radius 37 4
> 		elseif MAPSIZE_HUGE
> 			circle_radius 38 5
> 		elseif MAPSIZE_GIANT
> 			circle_radius 39 6
> 		elseif MAPSIZE_MASSIVE
> 			circle_radius 39 6
> 		elseif MAPSIZE_ENORMOUS
> 			circle_radius 39 6
> 		elseif MAPSIZE_COLOSSAL
> 			circle_radius 39 6
> 		elseif MAPSIZE_INCREDIBLE
> 			circle_radius 39 6
> 		elseif MAPSIZE_MONSTROUS
> 			circle_radius 39 6
> 		elseif MAPSIZE_LUDICROUS
> 			circle_radius 39 6
> 		endif
> 	}
>
> <ELEVATION_GENERATION>
> 	create_elevation 5
> 	{
> 		enable_balanced_elevation
> 		base_terrain BASE_TERRAIN
>
> 		number_of_tiles (512 * MAPSCALE_AREA)
> 		number_of_clumps (32 * MAPSCALE_AREA)
> 	}
>
> <CLIFF_GENERATION>
> 	#define CLIFF_ENABLE
> 	#const CLIFF_MINIMUM_COUNT 48
> 	#const CLIFF_MAXIMUM_COUNT 64
> 	#const CLIFF_MINIMUM_LENGTH 6
> 	#const CLIFF_MAXIMUM_LENGTH 10
>
> 	#include_drs includes/cliffs.inc
> 	cliff_type CLIFF_TYPE
> ```
>
> Write chapter 2 of 3, and only that: TERRAIN_GENERATION and CONNECTION_GENERATION: 10 names (PLAYER_FOREST_TILES, PLAYER_FOREST_CLUMPS, PLAYER_FOREST_AVOIDANCE, PLAYER_FOREST_AVOIDANCE_EXTERNAL and 6 more); 35 patches of ground (BASE_FOREST, BASE_BLEND_A, BASE_BLEND_B, BASE_BLEND_C, SNOW_LIGHT, BASE_FOREST_VARIATION_A and 2 more); roads; asks for SEASON_SUMMER, SEASON_AUTUMN, SEASON_WINTER
> Close every block that you open.

**Vitruvius:** > *[Map of 5,999 characters, whole in the lesson itself.]*

---

### 99

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Acclivity: snow light, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names
> 2. before the first section: 47 names
> 3. before the first section: 145 names
> 4. before the first section: 152 names
> 5. before the first section: 139 names
> 6. before the first section: 103 names
> 7. before the first section: 164 names
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 15 names
> 11. PLAYER_SETUP: 17 names
> 12. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players
> 13. TERRAIN_GENERATION: 48 names (DYNAMIC_SIZE, ENABLE_AVOIDANCE, AVOID_SPAWN, ONE_GENERATION and 9 more); 21 patches of ground (SLOPE_TERRAIN, PLACEHOLDER_TERRAIN, REPLACE_A, REPLACE_B, REPLACE_C, REPLACE_D and 5 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 32 more
> 14. TERRAIN_GENERATION: 53 patches of ground (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
> 15. TERRAIN_GENERATION: 9 patches of ground (SPAWN_FOREST); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 9 more
> 16. TERRAIN_GENERATION: 54 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
> 17. TERRAIN_GENERATION: 61 patches of ground (SPAWN_TERRAIN, SLOPE_BLEND_TOP, SLOPE_BLEND_BOTTOM, EDGE_FOREST, BASE_BLEND_A, BASE_BLEND_B and 4 more)
> 18. CONNECTION_GENERATION: roads
> 19. OBJECTS_GENERATION: remarks and small settings
> 20. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 21. OBJECTS_GENERATION: 29 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, DEBUG_MODE, COLLAPSE
> 22. OBJECTS_GENERATION: 38 objects
> 23. OBJECTS_GENERATION: 19 objects
> 24. OBJECTS_GENERATION: 2 names
> 25. OBJECTS_GENERATION: 12 objects
> 26. OBJECTS_GENERATION: 12 objects
> 27. OBJECTS_GENERATION: 1 name
> 28. OBJECTS_GENERATION: 12 names
> 29. OBJECTS_GENERATION: 12 objects
> 30. OBJECTS_GENERATION: 9 objects
> 31. OBJECTS_GENERATION: 1 name
>
> The script has 98,954 characters so far and stands in <TERRAIN_GENERATION>. Still open: `if SECURE_FOREST`, then `the else of DEBUG_MODE`.
>
> Names that exist: SNOW_LIGHT = 73, REPLACE_H = 62, REPLACE_G = 44, REPLACE_F = 34, REPLACE_E = 33, REPLACE_D = 87, SLOPE_BLEND_BOTTOM = 0, SLOPE_BLEND_TOP = 100, SLOPE_TERRAIN = 40, EDGE_BLEND_C = 70, EDGE_BLEND_B = 5, EDGE_BLEND_A = 76, EDGE_TERRAIN = 100, EDGE_FOREST = 104, BASE_BLEND_B = 3, BASE_BLEND_A = 100, BASE_TERRAIN = 0, SPAWN_TERRAIN = 0, INVALID_FOREST, VALID_FOREST, EIGHT_GENERATION, SEVEN_GENERATION, SIX_GENERATION, FIVE_GENERATION, and 815 more.
>
> The last lines:
> ```rms
> 				base_terrain REPLACE_D
> 				land_percent 100
> 				number_of_clumps 512
> 			}
>
> 			create_terrain SPAWN_TERRAIN
> 			{
> 				base_terrain REPLACE_D
> 				land_percent 100
> 				number_of_clumps 512
> 			}
>
> 			create_terrain SPAWN_TERRAIN
> 			{
> 				base_terrain REPLACE_D
> 				land_percent 100
> 				number_of_clumps 512
> 			}
>
> 			create_terrain SPAWN_TERRAIN
> 			{
> 				base_terrain REPLACE_D
> 				land_percent 100
> 				number_of_clumps 512
> 			}
>
> 			create_terrain SPAWN_TERRAIN
> 			{
> 				base_terrain REPLACE_D
> 				land_percent 100
> 				number_of_clumps 512
> 			}
>
> 			create_terrain SPAWN_TERRAIN
> 			{
> 				base_terrain REPLACE_D
> 				land_percent 100
> 				number_of_clumps 512
> 			}
>
> 			create_terrain SPAWN_TERRAIN
> 			{
> 				base_terrain REPLACE_D
> 				land_percent 100
> 				number_of_clumps 512
> 			}
>
> 			create_terrain SPAWN_TERRAIN
> 			{
> 				base_terrain REPLACE_D
> 				land_percent 100
> 				number_of_clumps 512
> 			}
> ```
>
> Write chapter 17 of 31, and only that: TERRAIN_GENERATION: 61 patches of ground (SPAWN_TERRAIN, SLOPE_BLEND_TOP, SLOPE_BLEND_BOTTOM, EDGE_FOREST, BASE_BLEND_A, BASE_BLEND_B and 4 more)
> Close every block that you open.

**Vitruvius:** > *[Map of 7,423 characters, whole in the lesson itself.]*

---

### 100

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: River Divide, in the European manner, with wall, monastery and transport ship. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 5 names
> 2. before the first section: 74 names
> 3. before the first section: 142 names
> 4. before the first section: 144 names
> 5. before the first section: 230 names
> 6. before the first section: 165 names
> 7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
> 10. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 125 changes to the game with `effect_amount`
> 11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 1 other land; hills; cliffs; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 4 more
> 12. TERRAIN_GENERATION: 61 patches of ground (WATER_A, SPAWN_TERRAIN, PLACEHOLDER_TERRAIN, NEUTRAL_TRANSITION, NEUTRAL_TERRAIN, SPAWN_TRANSITION and 13 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 5 more
> 13. CONNECTION_GENERATION: remarks and small settings
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 16. OBJECTS_GENERATION: 27 objects
> 17. OBJECTS_GENERATION: 43 objects
> 18. OBJECTS_GENERATION: 2 names
> 19. OBJECTS_GENERATION: 25 objects
> 20. OBJECTS_GENERATION: 12 objects
> 21. OBJECTS_GENERATION: 11 objects
> 22. OBJECTS_GENERATION: 1 name
> 23. OBJECTS_GENERATION: 7 objects
> 24. OBJECTS_GENERATION: 13 names
> 25. OBJECTS_GENERATION: 14 objects
> 26. OBJECTS_GENERATION: 6 objects
> 27. OBJECTS_GENERATION: 4 names
> 28. OBJECTS_GENERATION: 9 names
> 29. OBJECTS_GENERATION: 2 objects
> 30. OBJECTS_GENERATION: 1 object
>
> The script has 68,773 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: NEUTRAL_TERRAIN = 76, BASE_TERRAIN = 52, SPAWN_TERRAIN = 0, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, ESCALATION_REVEALER = 1775, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, EW_FEUDAL, and 825 more.
>
> The last lines:
> ```rms
> 		effect_amount GAIA_SET_ATTRIBUTE PLANT_BUSH_GREEN ATTR_TERRAIN_ID 8
> 		effect_amount GAIA_SET_ATTRIBUTE PLANT_BUSH_DRY ATTR_TERRAIN_ID 8
> 		effect_amount GAIA_SET_ATTRIBUTE PLANT_DEAD ATTR_TERRAIN_ID 8
> 		effect_amount GAIA_SET_ATTRIBUTE PLANT_FLOWERS ATTR_TERRAIN_ID 8
> 		effect_amount GAIA_SET_ATTRIBUTE PLANT_JUNGLE ATTR_TERRAIN_ID 8
> 		effect_amount GAIA_SET_ATTRIBUTE PLANT_RAINFOREST ATTR_TERRAIN_ID 8
> 		effect_amount GAIA_SET_ATTRIBUTE PLANT_RAINFOREST_FLOWER ATTR_TERRAIN_ID 8
> 		effect_amount GAIA_SET_ATTRIBUTE PLANT_SHRUB_GREEN ATTR_TERRAIN_ID 8
> 		effect_amount GAIA_SET_ATTRIBUTE PLANT_SHRUB_DRY ATTR_TERRAIN_ID 8
> 		effect_amount GAIA_SET_ATTRIBUTE PLANT_UNDERBRUSH ATTR_TERRAIN_ID 8
> 		effect_amount GAIA_SET_ATTRIBUTE PLANT_UNDERBRUSH_FLOWER ATTR_TERRAIN_ID 8
> 		effect_amount GAIA_SET_ATTRIBUTE PLANT_WEEDS ATTR_TERRAIN_ID 8
> 	endif
> ```
>
> Write chapter 11 of 30, and only that: LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 1 other land; hills; cliffs; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 4 more
> Close every block that you open.

**Vitruvius:** ```rms
<LAND_GENERATION>
	base_terrain BASE_TERRAIN
	enable_waves 0

	create_land
	{
		terrain_type SPAWN_TERRAIN
		number_of_tiles 1024
		base_size 12
		base_elevation 1
		land_position 50 50
		other_zone_avoidance_distance 7
		zone 1
		land_id 420
	}

							
	create_player_lands
	{
		terrain_type SPAWN_TERRAIN
		land_percent 100
		base_size 8
		clumping_factor 15
		other_zone_avoidance_distance 7
		base_elevation 1
		zone 1
	}

	create_player_lands
	{
		terrain_type NEUTRAL_TERRAIN
		land_percent 100
		base_size 8
		clumping_factor 15
		other_zone_avoidance_distance 7
		base_elevation 1
		zone 2
		land_id 500

		if TINY_MAP
			circle_radius 34 1
		elseif SMALL_MAP
			circle_radius 34 1
		elseif MEDIUM_MAP
			circle_radius 35 2
		elseif LARGE_MAP
			circle_radius 37 3
		elseif HUGE_MAP
			circle_radius 38 4
		elseif GIGANTIC_MAP
			circle_radius 39 5
		elseif LUDIKRIS_MAP
			circle_radius 40 6
		endif
	}

<ELEVATION_GENERATION>
		
	create_elevation 2
	{
		enable_balanced_elevation
		base_terrain SPAWN_TERRAIN

		if TINY_MAP
			number_of_tiles 717
			number_of_clumps 45
		elseif SMALL_MAP
			number_of_tiles 1075
			number_of_clumps 67
		elseif MEDIUM_MAP
			number_of_tiles 1434
			number_of_clumps 90
		elseif LARGE_MAP
			number_of_tiles 2048
			number_of_clumps 128
		elseif HUGE_MAP
			number_of_tiles 2458
			number_of_clumps 154
		elseif GIGANTIC_MAP
			number_of_tiles 2970
			number_of_clumps 186
		elseif LUDIKRIS_MAP
			number_of_tiles 11776
			number_of_clumps 736
		endif
	}

<CLIFF_GENERATION>
	if ENABLE_CLIFFS
						
		if TINY_MAP
			min_number_of_cliffs 4
			max_number_of_cliffs 7
		elseif SMALL_MAP
			min_number_of_cliffs 6
			max_number_of_cliffs 11
		elseif MEDIUM_MAP
			min_number_of_cliffs 8
			max_number_of_cliffs 14
		elseif LARGE_MAP
			min_number_of_cliffs 12
			max_number_of_cliffs 20
		elseif HUGE_MAP
			min_number_of_cliffs 14
			max_number_of_cliffs 24
		elseif GIGANTIC_MAP
			min_number_of_cliffs 17
			max_number_of_cliffs 29
		elseif LUDIKRIS_MAP
			min_number_of_cliffs 69
			max_number_of_cliffs 115
		endif

		min_length_of_cliff 4
		max_length_of_cliff 6
		cliff_curliness 10
		min_distance_cliffs 2
	else
		min_number_of_cliffs 0
		max_number_of_cliffs 0
	endif
```

---

### 101

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Glacis: shallows and water shallow, with felled tree and skeleton. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 7 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 32 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 27 more); 1 change to the game with `effect_amount`; the lands of the players; 1 other land; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, MAPSIZE_MINI and 13 more
2. TERRAIN_GENERATION: 41 patches of ground (SPAWN_TERRAIN, PLACEHOLDER_TERRAIN_B, SHALLOWS, GLACIS_TERRAIN, BASE_TERRAIN, PLACEHOLDER_TERRAIN_C and 3 more)
3. CONNECTION_GENERATION: 32 patches of ground (GLACIS_BLEND, BASE_TERRAIN, BASE_FOREST, BASE_BLEND_A, BASE_BLEND_B, BASE_BLEND_C and 6 more)
4. OBJECTS_GENERATION: 4 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, PRELIMINARIES); 20 objects (PLACEMENT_BLOCKER, PLACEHOLDER_GENERIC, PLACEHOLDER_GENERIC_TILE); asks for TERRAIN_DEBUGGING, PRELIMINARIES
5. OBJECTS_GENERATION: 18 names (GOLD_PRIMARY_SIZE, GOLD_PRIMARY_ZONE_AVOIDANCE, GOLD_SECONDARY_ZONE_AVOIDANCE, GOLD_SECONDARY_DISTANCE and 14 more); 3 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for NOMAD_START, DEATH_MATCH, INFINITE_RESOURCES
6. OBJECTS_GENERATION: 8 objects (PLACEHOLDER_GENERIC, STONE, HUNTABLE_SMALL_B, FURBEARER_B)
7. OBJECTS_GENERATION: 8 names (FRESHWATER_COUNT, SALTWATER_COUNT, RELIC_DISTANCE, RELIC_SPACING and 4 more); 11 objects (PLACEHOLDER_AMPHIBIOUS_TILE, MILL, VILLAGER, FELLED_TREE, STUMP, SKELETON); asks for DEATH_MATCH, EXTRA_STUFF, EMPIRE_WARS_MODE, ESCALATION_MODE and 1 more

---

### 102

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Socotra: leaves, snow and deep water, with rock and lion.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION: 4 names (DIRT4, SAVANNAH, SAVCA, POUST); the lands of the players; 18 other lands; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 5 more
> 2. TERRAIN_GENERATION: 2 names (DRAGONFOREST, MOORLAND); 39 patches of ground (SNOW, DEEP_WATER, DRAGONFOREST, SAVANNAH, DIRT4, LEAVES and 3 more); asks for LUDIKRIS_MAP, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 5 more
> 3. OBJECTS_GENERATION and ELEVATION_GENERATION: 39 names (HERDABLE_A, HERDABLE_B, HUNTABLE, LURABLE_A and 33 more); 7 objects (ROCK, STRAGGLER, GOLD, RELIC, DLC_LION); asks for DEATH_MATCH, INFINITE_RESOURCES, TINY_MAP, SMALL_MAP and 7 more
>
> Write chapter 1 of 3, and only that: PLAYER_SETUP and LAND_GENERATION: 4 names (DIRT4, SAVANNAH, SAVCA, POUST); the lands of the players; 18 other lands; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 5 more
> Close every block that you open.

**Vitruvius:** > *[Map of 5,626 characters, whole in the lesson itself.]*

---

### 103

> **They ask:** Can I put the chapters of my map into several files with `#include`?

**Vitruvius:** Not for others to play. A file of your own can be included only if everyone in the lobby has it, which in truth means a mod that all have installed. So write in chapters, but hand out **one** file.

---

### 104

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Enclosed, in the Tropical manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names
> 2. before the first section: 33 names
> 3. before the first section: 145 names
> 4. before the first section: 152 names
> 5. before the first section: 139 names
> 6. before the first section: 103 names
> 7. before the first section: 164 names
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 15 names
> 11. PLAYER_SETUP: 17 names
> 12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: the lands of the players
> 13. CONNECTION_GENERATION: roads
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 16. OBJECTS_GENERATION: 23 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 10 more
> 17. OBJECTS_GENERATION: 29 objects (PH_GENERIC_OFF)
> 18. OBJECTS_GENERATION: 27 objects (PH_GENERIC_OFF, EW_REVEALER, PH_GENERIC_ON); asks for EW_DARK, CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS and 3 more
> 19. OBJECTS_GENERATION: 15 objects (PH_GENERIC_ON, PH_GENERIC_OFF, WALL, CORNER_PIECE, MONASTERY, S_STRAGGLER); asks for CENTRALISE_OBJECT, EMPIRE_WARS, REGICIDE, NOMAD_START and 11 more
> 20. OBJECTS_GENERATION: 18 objects (PH_GENERIC_OFF, SHRUB, GOLD, STONE); asks for INFINITE_RESOURCES, DEBUG_MODE, DEATH_MATCH, EW_FEUDAL
> 21. OBJECTS_GENERATION: 4 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D); 22 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A, REVEALER_TEMPORARY, UNGULATE_B and 1 more); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 15 more
> 22. OBJECTS_GENERATION: 7 objects
> 23. OBJECTS_GENERATION: 1 name
> 24. OBJECTS_GENERATION: 12 names
> 25. OBJECTS_GENERATION: 11 objects
> 26. OBJECTS_GENERATION: 1 name
> 27. OBJECTS_GENERATION: 3 objects
>
> The script has 82,258 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `if PRELIMINARIES`, then `if COLLAPSE`.
>
> Names that exist: PH_GENERIC_OFF = 649, CORNER_PIECE = 1093, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, STANDARD_START, EW_DARK, FEUDAL_AGE_START, EW_FEUDAL, and 809 more.
>
> Actor areas that are taken: 5030 (PH_GENERIC_OFF), 5040 (PH_GENERIC_OFF), 5050 (PH_GENERIC_OFF), 8000 (PH_GENERIC_OFF), 6000 (PH_GENERIC_OFF), 6001 (PH_GENERIC_OFF), 6002 (PH_GENERIC_OFF), 6003 (PH_GENERIC_OFF), 6004 (PH_GENERIC_OFF), 6005 (PH_GENERIC_OFF), 6006 (PH_GENERIC_OFF), 6007 (PH_GENERIC_OFF), 6008 (PH_GENERIC_OFF), 6009 (PH_GENERIC_OFF), 6010 (PH_GENERIC_OFF), 6011 (PH_GENERIC_OFF), 6012 (PH_GENERIC_OFF), 6013 (PH_GENERIC_OFF), 6014 (PH_GENERIC_OFF), 6015 (PH_GENERIC_OFF).
>
> The last lines:
> ```rms
> 				}
>
> 				create_object PH_GENERIC_OFF
> 				{
> 					set_place_for_every_player
> 					set_gaia_object_only
> 					min_distance_to_players 0
> 					max_distance_to_players 0
>
> 					actor_area 6012
> 					actor_area_radius 12
> 				}
>
> 				create_object PH_GENERIC_OFF
> 				{
> 					set_place_for_every_player
> 					set_gaia_object_only
> 					min_distance_to_players 0
> 					max_distance_to_players 0
>
> 					actor_area 6013
> 					actor_area_radius 13
> 				}
>
> 				create_object PH_GENERIC_OFF
> 				{
> 					set_place_for_every_player
> 					set_gaia_object_only
> 					min_distance_to_players 0
> 					max_distance_to_players 0
>
> 					actor_area 6014
> 					actor_area_radius 14
> 				}
>
> 				create_object PH_GENERIC_OFF
> 				{
> 					set_place_for_every_player
> 					set_gaia_object_only
> 					min_distance_to_players 0
> 					max_distance_to_players 0
>
> 					actor_area 6015
> 					actor_area_radius 15
> 				}
> ```
>
> Write chapter 17 of 27, and only that: OBJECTS_GENERATION: 29 objects (PH_GENERIC_OFF)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,410 characters, whole in the lesson itself.]*

---

### 105

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Kawasan: water medium, water shallow and shallows. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 4 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 34 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 29 more); 1 change to the game with `effect_amount`; the lands of the players; 1 other land; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, MAPSIZE_MINI and 13 more
2. TERRAIN_GENERATION: 44 patches of ground (PLACEHOLDER_TERRAIN_A, COASTAL_TERRAIN, BASE_TERRAIN, MIDDLE_BLEND_A, MIDDLE_BLEND_B, SPAWN_BLEND_A and 4 more)
3. TERRAIN_GENERATION: 60 patches of ground (BASE_TERRAIN, BASE_FOREST, BASE_FOREST_VARIATION_A, BASE_FOREST_VARIATION_B, SPAWN_FOREST_VARIATION, WATER_SHALLOW and 6 more)
4. OBJECTS_GENERATION: 41 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, GOLD_SECONDARY_CAA_A and 33 more); 15 objects (PLACEHOLDER_GENERIC, FORAGE_BUSH, PLACEHOLDER_WATER_TILE, RELIC, BIRD_A, BIRD_B and 6 more); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, 2_PLAYER_GAME and 7 more

---

### 106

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
> 8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
> 11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
> 12. LAND_GENERATION: 79 names (THIN_MOUNTAIN, MEDIUM_MOUNTAIN_A, MEDIUM_MOUNTAIN_B, LARGE_MOUNTAIN_A and 68 more); 1 other land; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> 13. LAND_GENERATION: 14 other lands; asks for THIN_MOUNTAIN
> 14. LAND_GENERATION: 10 other lands; asks for MEDIUM_MOUNTAIN_A
> 15. LAND_GENERATION: 8 other lands
> 16. LAND_GENERATION: 10 other lands; asks for MEDIUM_MOUNTAIN_B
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
> 38. LAND_GENERATION: 10 other lands
> 39. LAND_GENERATION: 10 other lands
> 40. LAND_GENERATION: 10 other lands
> 41. LAND_GENERATION: 10 other lands
> 42. LAND_GENERATION: 10 other lands
> 43. LAND_GENERATION: 10 other lands
> 44. LAND_GENERATION: 10 other lands
> 45. LAND_GENERATION: 10 other lands
> 46. LAND_GENERATION: 10 other lands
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
> The script has 68,304 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: BASE_TERRAIN = 0, CORNER_PIECE = 1093, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, STANDARD_START, EW_DARK, FEUDAL_AGE_START, and 807 more.
>
> The last lines:
> ```rms
> 		effect_amount GAIA_SET_ATTRIBUTE PLANT_RAINFOREST ATTR_TERRAIN_ID 8
> 		effect_amount GAIA_SET_ATTRIBUTE PLANT_RAINFOREST_FLOWER ATTR_TERRAIN_ID 8
> 		effect_amount GAIA_SET_ATTRIBUTE PLANT_SHRUB_GREEN ATTR_TERRAIN_ID 8
> 		effect_amount GAIA_SET_ATTRIBUTE PLANT_SHRUB_DRY ATTR_TERRAIN_ID 8
> 		effect_amount GAIA_SET_ATTRIBUTE PLANT_UNDERBRUSH ATTR_TERRAIN_ID 8
> 		effect_amount GAIA_SET_ATTRIBUTE PLANT_UNDERBRUSH_FLOWER ATTR_TERRAIN_ID 8
> 		effect_amount GAIA_SET_ATTRIBUTE PLANT_WEEDS ATTR_TERRAIN_ID 8
>
> 		/* Object used to fill in the corners on walls */
> 		#const CORNER_PIECE 1093
> 		effect_amount SET_ATTRIBUTE CORNER_PIECE ATTR_DEAD_ID -1
> 		effect_amount SET_ATTRIBUTE CORNER_PIECE ATTR_TERRAIN_ID 0
> 		effect_amount SET_ATTRIBUTE CORNER_PIECE ATTR_LINE_OF_SIGHT 0
> 		effect_amount SET_ATTRIBUTE CORNER_PIECE ATTR_HITPOINTS 0
> 		effect_amount SET_ATTRIBUTE CORNER_PIECE ATTR_STORAGE_VALUE 0
> 	endif
> ```
>
> Write chapter 12 of 78, and only that: LAND_GENERATION: 79 names (THIN_MOUNTAIN, MEDIUM_MOUNTAIN_A, MEDIUM_MOUNTAIN_B, LARGE_MOUNTAIN_A and 68 more); 1 other land; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> Close every block that you open.

**Vitruvius:** > *[Map of 3,818 characters, whole in the lesson itself.]*

---

### 107

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Sacred Glades: grass3, grass and dirt3, with birch tree, sheep and deer.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION: 7 names (OAK_BUSH_FOREST, UNDERBRUSH, DIRT_MUD, BLANKOBJECT and 3 more); 21 changes to the game with `effect_amount`; the lands of the players; 3 other lands; 32 patches of ground (GRASS, DIRT_MUD, DIRT3, LEAVES, GRASS3, OAK_BUSH_FOREST and 3 more)
> 2. OBJECTS_GENERATION: 30 objects (BLANKOBJECT, BIRCH_TREE, RELIC, PAGAN_SHRINE, TOWN_CENTER, DLC_ORANGEBUSH and 10 more); asks for REGICIDE
> 3. OBJECTS_GENERATION: 8 objects (FORAGE, GOLD, STONE, SHEEP, DEER, BOAR and 2 more); asks for TINY_MAP
>
> The script has 15,213 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: FALCON = 1056, DIRT_MUD = 76, PAGAN_SHRINE = 1712, PRIEST_WITH_RELIC = 1400, BLANKOBJECT = 647, UNDERBRUSH = 71, OAK_BUSH_FOREST = 20.
>
> Actor areas that are taken: 6013 (BLANKOBJECT), 6003 (BLANKOBJECT), 6011 (BLANKOBJECT), 6002 (BLANKOBJECT), 901 (TOWN_CENTER), 902 (DLC_ORANGEBUSH), 903 (STONE), 904 (GOLD), 777 (VILLAGER), 778 (DLC_AOE1PRIEST), 6010 (BLANKOBJECT), 801 (DLC_ORANGEBUSH), 802 (STONE), 803 (GOLD), 804 (FORAGE).
>
> The last lines:
> ```rms
> }
>
> create_object FORAGE {
> 	number_of_objects 6
> 	group_placement_radius 2
> 	set_tight_grouping
> 	place_on_specific_land_id 11
> 	set_gaia_object_only
> 	min_distance_to_players 6
> 	find_closest
> 	min_distance_group_placement 2
> 	avoid_forest_zone 2
> 	actor_area 804
> 	actor_area_radius 6
> 	avoid_actor_area 801
> 	avoid_actor_area 802
> 	avoid_actor_area 803
> }
>
> create_object DEER {
> 	number_of_objects 2
> 	number_of_groups 1
> 	set_loose_grouping
> 	place_on_specific_land_id 11
> 	set_gaia_object_only
> 	min_distance_to_players 11
> 	find_closest
> 	avoid_actor_area 6011
> 	avoid_actor_area 901
> 	avoid_forest_zone 2
> 	min_distance_group_placement 2
> 	temp_min_distance_group_placement 9
> }
>
> create_object WOLF {
> 	number_of_objects 2
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 35
> 	set_circular_placement
> 	temp_min_distance_group_placement 18
> 	avoid_forest_zone 1
> 	min_distance_group_placement 1
> }
> ```
>
> Write chapter 3 of 3, and only that: OBJECTS_GENERATION: 8 objects (FORAGE, GOLD, STONE, SHEEP, DEER, BOAR and 2 more); asks for TINY_MAP
> Close every block that you open.

**Vitruvius:** ```rms
/* =================================================================================================== */
/* scattered map resources */ 

/* extra berries */
create_object FORAGE {
    number_of_groups 9320
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
	min_distance_group_placement 4
	number_of_objects 5
	min_distance_to_players 40
	set_circular_placement
	temp_min_distance_group_placement 97
	avoid_forest_zone 1
	terrain_to_place_on DIRT3
	layer_to_place_on DIRT_MUD
}

create_object GOLD {
	number_of_objects 3
    number_of_groups 9320
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
	min_distance_group_placement 4
	min_distance_to_players 35
	set_circular_placement
	temp_min_distance_group_placement 31
	avoid_forest_zone 1
	terrain_to_place_on DIRT3
	layer_to_place_on DIRT_MUD
}

create_object STONE {
	number_of_objects 2
    number_of_groups 9320
    group_placement_radius 2
    set_tight_grouping
    set_gaia_object_only
	min_distance_group_placement 4
	min_distance_to_players 35
	set_circular_placement
	temp_min_distance_group_placement 34
	avoid_forest_zone 1
	terrain_to_place_on DIRT3
	layer_to_place_on DIRT_MUD
}

if TINY_MAP
else
	/* extra animals  */
	create_object SHEEP {
		number_of_groups 9320
		set_gaia_object_only
		number_of_objects 2
		temp_min_distance_group_placement 70
		min_distance_to_players 40
		set_circular_placement
		avoid_forest_zone 1
	}
	create_object DEER {
		number_of_groups 9320
		number_of_objects 3
		set_gaia_object_only
		temp_min_distance_group_placement 60
		min_distance_to_players 40
		set_circular_placement
		avoid_forest_zone 1
	}
	create_object BOAR {
		number_of_groups 9320
		set_gaia_object_only
		number_of_objects 2
		temp_min_distance_group_placement 80
		min_distance_to_players 40
		set_circular_placement
		avoid_forest_zone 1
	}
endif

/* scattered bears */
create_object DLC_BEAR {
	number_of_groups 9320
	set_loose_grouping
	number_of_objects 1
	set_gaia_object_only
	min_distance_group_placement 1
	temp_min_distance_group_placement 60
	avoid_forest_zone 1
	min_distance_to_players 40
	set_circular_placement
} 

/* birds */
create_object FALCON {
	number_of_objects 4
	set_scaling_to_map_size
}
```

---

### 108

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
> 15. OBJECTS_GENERATION: 21 objects (MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, GOODSIES, BROKENCARTIE and 4 more)
> 16. OBJECTS_GENERATION: 27 objects (STRANGETRADE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, GOODSIES and 4 more); asks for ACTIVATE_TRADE_MEDIUM
> 17. OBJECTS_GENERATION: 5 names (ACTIVATE_MIL_SMALL, ACTIVATE_MIL_MEDIUM); 28 objects (SKELETON, GOODSIES, BROKENCARTIE, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER and 7 more); asks for MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM
> 18. OBJECTS_GENERATION: 31 objects (MRLEGGO, STABLE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON and 6 more)
> 19. OBJECTS_GENERATION: 31 objects (PEKNASOCHA, BARRACKS, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER, MRLEGGO and 6 more)
> 20. OBJECTS_GENERATION: 23 objects (MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, PEKNASOCHA, ARCHERY_RANGE and 5 more)
> 21. OBJECTS_GENERATION: 29 objects (STABLE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, PEKNASOCHA and 6 more); asks for ACTIVATE_MIL_SMALL
> 22. OBJECTS_GENERATION: 19 objects (SKELETON, PEKNASOCHA, BARRACKS, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER and 5 more)
> 23. OBJECTS_GENERATION: 28 objects (STABLE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, PEKNASOCHA and 5 more); asks for ACTIVATE_MIL_MEDIUM
> 24. OBJECTS_GENERATION: 8 names
> 25. OBJECTS_GENERATION: 38 objects
> 26. OBJECTS_GENERATION: 42 objects
>
> The script has 114,849 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: PEKNASOCHA = 1279, STRANGETORCH = 1377, MRLEGGO = 1, ACTIVATE_MIL_MEDIUM, ACTIVATE_MIL_SMALL, ACTIVATE_TRADE_MEDIUM, ACTIVATE_TRADE_SMALL, BLANKOBJECT = 647, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, GOODSIES = 1321, BROKENCARTIE = 858, NOVASOCHA = 1279, STRANGETRADE = 1647, ALARIC_THE_GOTH = 223, BR_HIGHERELEVATION, FOR_SPACINGROAD4, BR_BIGGERMAP, BR_MEDIUMMAP, BR_SMALLMAP, BR_TINYMAP, TEREN_D = 25, and 18 more.
>
> Actor areas that are taken: 170 (STRANGETRADE), 172 (MAP_REVEALER), 171 (STRANGETORCH), 173 (MAP_REVEALER), 400 (STABLE), 402 (MAP_REVEALER), 401 (STRANGETORCH), 403 (MAP_REVEALER), 410 (STABLE), 412 (MAP_REVEALER), 411 (STRANGETORCH), 413 (MAP_REVEALER), 420 (STABLE), 422 (MAP_REVEALER), 421 (STRANGETORCH), 423 (MAP_REVEALER), 430 (ARCHERY_RANGE), 432 (MAP_REVEALER), 431 (STRANGETORCH), 433 (MAP_REVEALER).
>
> The last lines:
> ```rms
>   actor_area 432
>   actor_area_radius 4
> }
>
> create_object STRANGETORCH
> {
>   number_of_objects 1
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 430
>   actor_area 431
>   actor_area_radius 16
> }
>
> create_object MAP_REVEALER
> {
>   number_of_objects 1
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 430
>   actor_area 433
>   actor_area_radius 5
>   min_distance_group_placement 2
> }
>
>
> create_object ROMAN_RUINS
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 432
>   avoid_actor_area 430
>   temp_min_distance_group_placement 6
>   min_distance_group_placement 1
>   terrain_to_place_on ROAD2
> }
>
> create_object SKELETON
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 432
>   temp_min_distance_group_placement 2
>   min_distance_group_placement 1
> }
> ```
>
> Write chapter 19 of 26, and only that: OBJECTS_GENERATION: 31 objects (PEKNASOCHA, BARRACKS, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER, MRLEGGO and 6 more)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,632 characters, whole in the lesson itself.]*

---

### 109

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Snow Arabia: snow light, snow and ice, with forage, sheep and deer. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: 3 names (UNDERBRUSH_SNOW, SNOW_LIGHT, SNOW_HEAVY); the lands of the players; hills; cliffs; 66 patches of ground (SNOW_FOREST, DLC_FORESTSNOWAUTUMN, SNOW_HEAVY, SNOW_LIGHT, SNOW, UNDERBRUSH_SNOW and 2 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> 2. OBJECTS_GENERATION: 2 names (BLANKOBJECT, DEATH_MATCH); 41 objects (TOWN_CENTER, VILLAGER, SCOUT, KING, CASTLE, BLANKOBJECT and 9 more); asks for INFINITE_RESOURCES, EMPIRE_WARS, REGICIDE
> 3. OBJECTS_GENERATION: 10 objects (RELIC, FORAGE, GOLD, BLANKOBJECT, STONE, SHEEP); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 4 more
> 4. OBJECTS_GENERATION: 12 objects (BLANKOBJECT, DEER, BOAR, WOLF, FORAGE, GOLD and 4 more); asks for DEATH_MATCH, EMPIRE_WARS, TINY_MAP, SMALL_MAP and 6 more
>
> The script has 18,217 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: DEATH_MATCH, BLANKOBJECT = 647, SNOW_HEAVY = 74, SNOW_LIGHT = 73, UNDERBRUSH_SNOW = 72.
>
> Actor areas that are taken: 22 (FARM), 23 (FARM), 24 (FARM), 25 (FARM), 26 (FARM), 27 (FARM), 28 (FARM), 40 (MILL), 94 (VILLAGER), 12 (GOLD), 10 (MINING_CAMP), 171 (VILLAGER), 8 (LUMBER_CAMP), 71 (VILLAGER), 9 (LUMBER_CAMP), 72 (VILLAGER), 99 (LUMBER_CAMP), 73 (VILLAGER), 80 (BLACKSMITH), 51 (BARRACKS).
>
> The last lines:
> ```rms
> 	avoid_actor_area 171
> }
> create_object HOUSE
> {
> 	set_place_for_every_player
> 	min_distance_to_players 7
> 	find_closest
> 	avoid_actor_area 40
> 	avoid_actor_area 10
> 	avoid_actor_area 94
> 	avoid_actor_area 171
> }
> create_object HOUSE
> {
> 	set_place_for_every_player
> 	min_distance_to_players 7
> 	find_closest
> 	avoid_actor_area 40
> 	avoid_actor_area 10
> 	avoid_actor_area 94
> 	avoid_actor_area 171
> }
> create_object HOUSE
> {
> 	set_place_for_every_player
> 	min_distance_to_players 7
> 	find_closest
> 	avoid_actor_area 40
> 	avoid_actor_area 10
> 	avoid_actor_area 94
> 	avoid_actor_area 171
> }
>
> create_object BARRACKS
> {
> 	set_place_for_every_player
> 	min_distance_to_players 7
> 	find_closest
> 	avoid_actor_area 94
> 	avoid_actor_area 40
> 	avoid_actor_area 8
> 	avoid_actor_area 9
> 	avoid_actor_area 99
> 	avoid_actor_area 171 /* primary gold villagers, large radius */
> 	actor_area 51
> 	actor_area_radius 5
> }
>
> endif /* end empire wars stuff */
> ```
>
> Write chapter 3 of 4, and only that: OBJECTS_GENERATION: 10 objects (RELIC, FORAGE, GOLD, BLANKOBJECT, STONE, SHEEP); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 4 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,259 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - a block `{ }` or a lot `start_random` is left open at the end: the chapter was cut off or not closed
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 6,260 characters, whole in the lesson itself.]*

---

[Next page](great_v1_08.md)
