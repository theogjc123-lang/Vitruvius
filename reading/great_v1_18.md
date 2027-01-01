# Giant maps, chapter by chapter, page 18 of 30

### 258

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: The Unknown: water, grass3 and grass, with forage, deer and palmtree.
>
> The table of contents:
> 1. PLAYER_SETUP: 98 names
> 2. PLAYER_SETUP: 121 names
> 3. PLAYER_SETUP: 67 names
> 4. LAND_GENERATION: 4 other lands
> 5. LAND_GENERATION: 4 other lands; asks for OTHERSMALL_1, WATER_MAP, GRASS_TILE, TROPICAL_TILE and 20 more
> 6. LAND_GENERATION: the lands of the players; 7 other lands; asks for OTHERSMALL_5, WATER_MAP, GRASS_TILE, TROPICAL_TILE and 70 more
> 7. TERRAIN_GENERATION: 7 patches of ground (MED_WATER, DEEP_WATER, FOREST, JUNGLE, SNOW_FOREST, PALM_DESERT); asks for GRASS_TILE, TROPICAL_TILE, SNOW_TILE, DESERT_TILE and 18 more
> 8. TERRAIN_GENERATION: 13 patches of ground (SNOW_FOREST, DIRT, GRASS_SNOW, DIRT3, FOREST, JUNGLE and 4 more); asks for SNOW_TILE, LAND1, STANDARD_FOREST, HIGH_FOREST and 26 more
> 9. OBJECTS_GENERATION: 15 objects (TOWN_CENTER, VILLAGER, SCOUT, RELIC, KING, CASTLE and 4 more); asks for NO_TC, ONE_TC, ONE_SCOUT, TWO_SCOUT and 31 more
> 10. OBJECTS_GENERATION: 11 objects (STONE, GOLD, DEER, JAVELINA, BOAR, JAGUAR and 2 more); asks for NO_PLAYER_STONE, EXTRA_LOW_PLAYER_STONE, LOW_PLAYER_STONE, STANDARD_PLAYER_STONE and 41 more
> 11. OBJECTS_GENERATION: 7 objects (DEER, BOAR, GOLD); asks for LARGE_MAP, STANDARD_DEER, HIGH_DEER, EXTRA_HIGH_DEER and 17 more
> 12. OBJECTS_GENERATION: 6 objects (GOLD, STONE); asks for MEDIUM_MAP, NO_RANDOM_GOLD, EXTRA_LOW_RANDOM_GOLD, LOW_RANDOM_GOLD and 14 more
> 13. OBJECTS_GENERATION: 12 objects (STONE, OAKTREE, JUNGLE_TREE, SNOW_PINE_TREE, PALMTREE); asks for MEDIUM_MAP, NO_RANDOM_STONE, EXTRA_LOW_RANDOM_STONE, LOW_RANDOM_STONE and 15 more
> 14. OBJECTS_GENERATION: 21 objects
> 15. ELEVATION_GENERATION and CLIFF_GENERATION and CONNECTION_GENERATION: hills
>
> The script has 52,705 characters so far and stands in <TERRAIN_GENERATION>. No `if` is open.
>
> Names that exist: TWO_SCOUT, ONE_SCOUT, NO_TC, ONE_TC, NO_RELIC, EXTRA_LOW_RELIC, LOW_RELIC, EXTRA_HIGH_RELIC, HIGH_RELIC, STANDARD_RELIC, NO_PLAYER_GOLD, EXTRA_LOW_PLAYER_GOLD, LOW_PLAYER_GOLD, EXTRA_HIGH_PLAYER_GOLD, HIGH_PLAYER_GOLD, STANDARD_PLAYER_GOLD, EXTRA_LOW_SHEEP, LOW_SHEEP, EXTRA_HIGH_SHEEP, HIGH_SHEEP, STANDARD_SHEEP, NO_SHEEP_GROUPS, EXTRA_LOW_SHEEP_GROUPS, LOW_SHEEP_GROUPS, EXTRA_HIGH_SHEEP_GROUPS, HIGH_SHEEP_GROUPS, STANDARD_SHEEP_GROUPS, EXTRA_LOW_FORAGE, LOW_FORAGE, EXTRA_HIGH_FORAGE, HIGH_FORAGE, STANDARD_FORAGE, NO_FORAGE_GROUPS, TROPICAL_TILE, and 202 more.
>
> The last lines:
> ```rms
>   elseif TROPICAL_TILE
>      base_terrain                GRASS3
>   elseif SNOW_TILE
>      base_terrain                GRASS_SNOW
>   elseif DESERT_TILE
>      base_terrain                DESERT
>   endif
>
>   if STANDARD_PATCH
>    land_percent                   3
>   elseif HIGH_PATCH
>    land_percent                   4
>   elseif EXTRA_HIGH_PATCH
>    land_percent                   5
>   elseif LOW_PATCH
>    land_percent                   2
>   elseif EXTRA_LOW_PATCH
>    land_percent                   1
>   endif
>
>   if LOW_PATCH_CLUMPS
>    number_of_clumps               3
>   elseif NORMAL_FOREST_CLUMPS
>    number_of_clumps               5
>   elseif HIGH_PATCH_CLUMPS
>    number_of_clumps               7
>   endif
>
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
>   set_scale_by_size
>
>   if TROPICAL_TILE
>      height_limits 0 0
>      set_flat_terrain_only
>   endif
>
> }
> ```
>
> Write chapter 9 of 15, and only that: OBJECTS_GENERATION: 15 objects (TOWN_CENTER, VILLAGER, SCOUT, RELIC, KING, CASTLE and 4 more); asks for NO_TC, ONE_TC, ONE_SCOUT, TWO_SCOUT and 31 more
> Close every block that you open.

**Vitruvius:** > *[Map of 4,325 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - a block `{ }` or a lot `start_random` is left open at the end: the chapter was cut off or not closed
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 6,126 characters, whole in the lesson itself.]*

---

### 259

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Nomad: water shallow, water deep and water medium. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 214 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, STRAGGLER_COASTAL and 37 more); asks for ANTIQUITY_MODE, THEME_SELECTION, OVERWRITES, MAP_CONSTANTS and 11 more
> 2. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 40 names (CONFINED_INCREASE, WATER_DEFAULT, MIDDLE_POND, GENERATE_LAND_1 and 7 more); 3 changes to the game with `effect_amount`; the lands of the players; 10 other lands; hills; asks for NEOTROPICAL_DESERT, PALAEARCTIC_MIDDLE_EAST_DESERT, PALAEARCTIC_ASIA_TEMPERATE, CONFINED_SETUP and 19 more
> 3. TERRAIN_GENERATION: 2 names (COLD_THEME); 65 patches of ground (PLACEHOLDER_TERRAIN_A, BEACH_TERRAIN, WATER_SHALLOW, PLACEHOLDER_TERRAIN, WATER_MEDIUM, WATER_DEEP and 14 more); asks for ANTARCTIC_TUNDRA, COLLAPSE, EMPIRE_WARS_MODE, NEARCTIC_TEMPERATE and 3 more
> 4. OBJECTS_GENERATION: remarks and small settings
> 5. OBJECTS_GENERATION: 19 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, FORAGE_BUSH_NEUTRAL_SIZE and 9 more); 5 objects (PLACEHOLDER_GENERIC, FORAGE_BUSH, GOLD); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 2 more
> 6. OBJECTS_GENERATION: 4 objects (PLACEHOLDER_GENERIC, STONE, HERDABLE_SMALL_B)
> 7. OBJECTS_GENERATION: 6 objects
> 8. OBJECTS_GENERATION: 11 names
>
> The script has 8,628 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: MAINLAND_TERRAIN = 0, PALAEARCTIC_MIDDLE_EAST_DESERT, PALAEARCTIC_ASIA_TEMPERATE, NEOTROPICAL_DESERT, SEASON_SUMMER, SPAWN_FOREST = 88, SPAWN_TERRAIN = 12, SEASON_AUTUMN, SEASON_SPRING, SEASON_WINTER, AESTHETIC_B = 1366, AESTHETIC_A = 1360, VILLAGER_TERRAIN = 76, BASE_BLEND_D = 3, BASE_BLEND_C = 5, BASE_BLEND_B = 12, BASE_BLEND_A = 100, BASE_TERRAIN = 76, BASE_FOREST_VARIATION = 19, BASE_FOREST = 88, BEACH_TERRAIN = 2, STRAGGLER_COASTAL = 2025, STRAGGLER_NEUTRAL = 1348, STRAGGLER_SPAWN = 1349, and 17 more.
>
> The last lines:
> ```rms
> 		#const BASE_BLEND_D 5
>
> 		#const MAINLAND_TERRAIN 76
>
> 		#const VILLAGER_TERRAIN 83
>
> 		#const AESTHETIC_A 859 /* Flower Bed */
> 		#const AESTHETIC_B 1366 /* Flower Plant */
>
> 	elseif PALAEARCTIC_EUROPE_MEDITERRANEAN
> 		#const STRAGGLER_SPAWN 1349 /* Olive Tree */
> 		#const STRAGGLER_NEUTRAL 1348 /* Italian Pine Tree */
> 		#const STRAGGLER_COASTAL 2025 /* Willow Tree */
>
> 		#const BEACH_TERRAIN 2
>
> 		#const SPAWN_TERRAIN 12
> 		#const SPAWN_FOREST 88
>
> 		#const BASE_FOREST 88
> 		#const BASE_FOREST_VARIATION 19
>
> 		#const BASE_TERRAIN 76
> 		#const BASE_BLEND_A 100
> 		#const BASE_BLEND_B 12
> 		#const BASE_BLEND_C 5
> 		#const BASE_BLEND_D 3
>
> 		#const MAINLAND_TERRAIN 0
>
> 		#const VILLAGER_TERRAIN 76
>
> 		#const AESTHETIC_A 1360 /* Bush Plant */
> 		#const AESTHETIC_B 1366 /* Flower Plant */
> 	endif
> endif
>
> #include_drs includes/themes.inc
> #include_drs includes/constants.inc
> #include_drs includes/decay.inc
> ```
>
> Write chapter 2 of 8, and only that: PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 40 names (CONFINED_INCREASE, WATER_DEFAULT, MIDDLE_POND, GENERATE_LAND_1 and 7 more); 3 changes to the game with `effect_amount`; the lands of the players; 10 other lands; hills; asks for NEOTROPICAL_DESERT, PALAEARCTIC_MIDDLE_EAST_DESERT, PALAEARCTIC_ASIA_TEMPERATE, CONFINED_SETUP and 19 more
> Close every block that you open.

**Vitruvius:** > *[Map of 4,488 characters, whole in the lesson itself.]*

---

### 260

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Pilgrims: water shallow, water deep and water medium, with transport ship. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 189 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 32 more); asks for ANTIQUITY_MODE, THEME_SELECTION, OVERWRITES, MAP_CONSTANTS and 9 more
> 2. PLAYER_SETUP: 3 names (CONFINED_INCREASE, WATER_OCEAN); 2 changes to the game with `effect_amount`; asks for ANTARCTIC_TUNDRA, CONFINED_SETUP
> 3. LAND_GENERATION: 43 names (SPAWN_TILES, SPAWN_BASE, SPAWN_AVOIDANCE, EAST_GENERATION and 11 more); 5 other lands; asks for 1_PLAYER_GAME, 2_PLAYER_GAME, 3_PLAYER_GAME, 4_PLAYER_GAME and 23 more
> 4. LAND_GENERATION: 7 other lands; asks for TWO_GENERATION, 2_PLAYER_GAME, EAST_GENERATION, SOUTH_GENERATION and 14 more
> 5. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: hills; 35 patches of ground (SPAWN_TERRAIN, BASE_TERRAIN, PLACEHOLDER_TERRAIN_A, BEACH_TERRAIN, WATER_SHALLOW, PLACEHOLDER_TERRAIN and 3 more); asks for ANTARCTIC_TUNDRA
> 6. TERRAIN_GENERATION: 2 names
> 7. OBJECTS_GENERATION: 10 names
> 8. OBJECTS_GENERATION: 4 objects
> 9. OBJECTS_GENERATION: 3 objects
> 10. OBJECTS_GENERATION: 3 objects
> 11. OBJECTS_GENERATION: 3 objects
> 12. OBJECTS_GENERATION: 5 names
>
> Write chapter 1 of 12, and only that: before the first section: 189 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 32 more); asks for ANTIQUITY_MODE, THEME_SELECTION, OVERWRITES, MAP_CONSTANTS and 9 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,237 characters, whole in the lesson itself.]*

---

### 261

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Glade: snow light. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION: 150 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, NOMAD_SCOUT and 35 more); 2 changes to the game with `effect_amount`; the lands of the players; 1 other land; asks for OVERWRITES, MAP_CONSTANTS, AFROTROPICAL_TROPICAL, NEOTROPICAL_TROPICAL and 19 more
> 2. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: 4 names (EDGE_ELEVATION_TILES, EDGE_ELEVATION_CLUMPS, OUTSIDE_ELEVATION_TILES, OUTSIDE_ELEVATION_CLUMPS); hills; 44 patches of ground (PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST_EDGE_B, OUTSIDE_FOREST, BASE_TERRAIN, EDGE_TERRAIN, SPAWN_TERRAIN and 12 more); asks for COLLAPSE, NEARCTIC_TEMPERATE, INDOMALAYAN_TROPICAL, PALAEARCTIC_MIDDLE_EAST_DESERT
> 3. CONNECTION_GENERATION: remarks and small settings
> 4. OBJECTS_GENERATION: remarks and small settings
> 5. OBJECTS_GENERATION: 25 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, REGICIDE_BUILDING and 21 more); 3 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 1 more
> 6. OBJECTS_GENERATION: 5 objects
> 7. OBJECTS_GENERATION: 2 objects
> 8. OBJECTS_GENERATION: 9 names
>
> Write chapter 1 of 8, and only that: PLAYER_SETUP and LAND_GENERATION: 150 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, NOMAD_SCOUT and 35 more); 2 changes to the game with `effect_amount`; the lands of the players; 1 other land; asks for OVERWRITES, MAP_CONSTANTS, AFROTROPICAL_TROPICAL, NEOTROPICAL_TROPICAL and 19 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,909 characters, whole in the lesson itself.]*

---

### 262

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
> 29. LAND_GENERATION: 10 other lands (part 5)
> 30. LAND_GENERATION: 10 other lands (part 6)
> 31. LAND_GENERATION: 10 other lands (part 7)
> 32. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_B
> 33. LAND_GENERATION: 10 other lands (part 8)
> 34. LAND_GENERATION: 10 other lands (part 9)
> 35. LAND_GENERATION: 10 other lands (part 10)
> 36. LAND_GENERATION: 10 other lands (part 11)
> 37. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_C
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
> The script has 193,090 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_B`.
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
> 			land_position rnd(44,46) 17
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
> 			land_position rnd(44,46) 19
> 			land_id 500
> 		}
> ```
>
> Write chapter 33 of 78, and only that: LAND_GENERATION: 10 other lands (part 8)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,528 characters, whole in the lesson itself.]*

---

### 263

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Fortified Clearing, with skeleton, rugs and rock. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 13 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 191 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 41 more); asks for MAPSIZE_MASSIVE, MAPSIZE_ENORMOUS, MAPSIZE_COLOSSAL, MAPSIZE_INCREDIBLE and 9 more
2. PLAYER_SETUP: 3 names (CONFINED_INCREASE, WATER_NONE); asks for CONFINED_SETUP
3. LAND_GENERATION: 32 names (CIRCLE_TILES, CIRCLE_BASE, CIRCLE_CLUMPING, CIRCLE_AVOIDANCE and 2 more); 21 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 11 more
4. LAND_GENERATION: 26 other lands
5. LAND_GENERATION: 26 other lands (part 2)
6. LAND_GENERATION: 26 other lands (part 3)
7. LAND_GENERATION: the lands of the players; 31 other lands; asks for KING_OT_HILL
8. ELEVATION_GENERATION and CLIFF_GENERATION: 6 names (MIDDLE_ELEVATION_TILES, MIDDLE_ELEVATION_CLUMPS, OUTSIDE_ELEVATION_TILES, OUTSIDE_ELEVATION_CLUMPS and 2 more); hills
9. TERRAIN_GENERATION: 40 patches of ground (CIRCLE_TERRAIN, PLACEHOLDER_TERRAIN_A, SPAWN_FADE, SPAWN_TERRAIN, MIDDLE_TERRAIN, MIDDLE_EDGE and 1 more)
10. TERRAIN_GENERATION: 68 patches of ground (MIDDLE_EDGE, MIDDLE_TERRAIN, PLACEHOLDER_TERRAIN_A, PLACEHOLDER_TERRAIN_B, BASE_EDGE, BASE_TERRAIN and 17 more); asks for COLLAPSE
11. OBJECTS_GENERATION: 40 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, WALL_RADIUS and 33 more); 4 objects (PLACEHOLDER_GENERIC, PLACEMENT_BLOCKER); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 3 more
12. OBJECTS_GENERATION: 3 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC, HUNTABLE_B); asks for INFINITE_RESOURCES, DEATH_MATCH
13. OBJECTS_GENERATION: 6 names (STRAGGLER_GROUPS, RELIC_TYPE_UNRESTRICTED, EXTRA_STUFF, EMPIRE_WARS_FORAGERS and 2 more); 39 objects (RELIC, YURT_STEPPE_A, YURT_STEPPE_B, YURT_STEPPE_C, YURT_WOOD_A, YURT_WOOD_B and 20 more); asks for DEATH_MATCH, MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL and 20 more

---

### 264

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Northern Isles: snow light, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names
> 2. before the first section: 31 names
> 3. before the first section: 145 names
> 4. before the first section: 152 names
> 5. before the first section: 139 names
> 6. before the first section: 103 names
> 7. before the first section: 164 names
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 15 names
> 11. PLAYER_SETUP: 17 names
> 12. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players; 1 other land; hills; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> 13. TERRAIN_GENERATION: 3 names (DYNAMIC_SIZE, ENABLE_AVOIDANCE, AVOID_SPAWN_SPECIFIC); 38 patches of ground (WATER_A, EDGE_TERRAIN, PLACEHOLDER_TERRAIN, SPAWN_TERRAIN); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 5 more
> 14. TERRAIN_GENERATION: 45 names (ONE_GENERATION, TWO_GENERATION, THREE_GENERATION, FOUR_GENERATION and 6 more); 24 patches of ground (REPLACE_A, REPLACE_B, REPLACE_C, REPLACE_D, REPLACE_E, REPLACE_F and 3 more); asks for SECURE_FOREST, 1_PLAYER_GAME, 2_PLAYER_GAME, 3_PLAYER_GAME and 24 more
> 15. TERRAIN_GENERATION: 48 patches of ground (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
> 16. TERRAIN_GENERATION: 9 patches of ground (SPAWN_FOREST); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 9 more
> 17. TERRAIN_GENERATION: 54 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
> 18. TERRAIN_GENERATION: 64 patches of ground (SPAWN_TERRAIN, SPAWN_FOREST_VARIATION_A, SPAWN_FOREST_VARIATION_B, SPAWN_BLEND_A, SPAWN_BLEND_B, SPAWN_BLEND_C and 6 more)
> 19. CONNECTION_GENERATION: roads
> 20. OBJECTS_GENERATION: remarks and small settings
> 21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 22. OBJECTS_GENERATION: 24 objects
> 23. OBJECTS_GENERATION: 47 objects
> 24. OBJECTS_GENERATION: 19 objects
> 25. OBJECTS_GENERATION: 6 names
> 26. OBJECTS_GENERATION: 12 objects
> 27. OBJECTS_GENERATION: 11 objects
> 28. OBJECTS_GENERATION: 4 names
> 29. OBJECTS_GENERATION: 11 objects
> 30. OBJECTS_GENERATION: 1 name
> 31. OBJECTS_GENERATION: 12 names
> 32. OBJECTS_GENERATION: 12 objects
> 33. OBJECTS_GENERATION: 9 objects
> 34. OBJECTS_GENERATION: 1 name
> 35. OBJECTS_GENERATION: 4 objects
>
> The script has 89,641 characters so far and stands in <TERRAIN_GENERATION>. Still open: `if SECURE_FOREST`.
>
> Names that exist: VALID_FOREST, AVOID_SPAWN_SPECIFIC, ENABLE_AVOIDANCE, DYNAMIC_SIZE, REPLACE_H = 62, REPLACE_G = 44, REPLACE_F = 34, REPLACE_E = 33, REPLACE_D = 87, REPLACE_C = 86, REPLACE_B = 85, REPLACE_A = 84, PLACEHOLDER_TERRAIN = 64, SPAWN_FOREST = 19, INVALID_FOREST, EIGHT_GENERATION, SEVEN_GENERATION, SIX_GENERATION, FIVE_GENERATION, FOUR_GENERATION, THREE_GENERATION, TWO_GENERATION, ONE_GENERATION, CORNER_PIECE = 1093, and 818 more.
>
> The last lines:
> ```rms
> 			create_terrain PLACEHOLDER_TERRAIN
> 			{
> 				base_terrain REPLACE_G
> 				land_percent 100
> 				number_of_clumps 512
> 				set_scale_by_groups
> 			}
>
> 			create_terrain PLACEHOLDER_TERRAIN
> 			{
> 				base_terrain REPLACE_G
> 				land_percent 100
> 				number_of_clumps 512
> 				set_scale_by_groups
> 			}
>
> 			create_terrain PLACEHOLDER_TERRAIN
> 			{
> 				base_terrain REPLACE_H
> 				land_percent 100
> 				number_of_clumps 512
> 				set_scale_by_groups
> 			}
>
> 			create_terrain PLACEHOLDER_TERRAIN
> 			{
> 				base_terrain REPLACE_H
> 				land_percent 100
> 				number_of_clumps 512
> 				set_scale_by_groups
> 			}
>
> 			create_terrain PLACEHOLDER_TERRAIN
> 			{
> 				base_terrain REPLACE_H
> 				land_percent 100
> 				number_of_clumps 512
> 				set_scale_by_groups
> 			}
>
> 			create_terrain PLACEHOLDER_TERRAIN
> 			{
> 				base_terrain REPLACE_H
> 				land_percent 100
> 				number_of_clumps 512
> 				set_scale_by_groups
> 			}
> 		endif
> ```
>
> Write chapter 16 of 35, and only that: TERRAIN_GENERATION: 9 patches of ground (SPAWN_FOREST); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 9 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,901 characters, whole in the lesson itself.]*

---

### 265

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Oasis: shallows and water shallow. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 208 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 31 more); asks for ANTIQUITY_MODE, THEME_SELECTION, OVERWRITES, MAP_CONSTANTS and 10 more
> 2. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 3 names (CONFINED_INCREASE, WATER_POND); 3 changes to the game with `effect_amount`; the lands of the players; 9 other lands; hills; asks for PALAEARCTIC_MIDDLE_EAST_DESERT, PALAEARCTIC_ASIA_TEMPERATE, NEARCTIC_TUNDRA, CONFINED_SETUP and 14 more
> 3. TERRAIN_GENERATION: 43 patches of ground (SHALLOWS, WATER_SHALLOW, PLACEHOLDER_TERRAIN_A, MIDDLE_FOREST, BASE_TERRAIN)
> 4. TERRAIN_GENERATION: 2 names (FOREST_BLEND); 66 patches of ground (BASE_FOREST, PLACEHOLDER_TERRAIN_A, MIDDLE_EDGE, BASE_TERRAIN, BASE_BLEND_A, BASE_BLEND_B and 4 more); asks for NEARCTIC_TUNDRA, PALAEARCTIC_MIDDLE_EAST_DESERT, NEOTROPICAL_DESERT, FOREST_BLEND
> 5. OBJECTS_GENERATION: remarks and small settings
> 6. OBJECTS_GENERATION: 24 names
> 7. OBJECTS_GENERATION: 3 objects
> 8. OBJECTS_GENERATION: 9 names
>
> Write chapter 1 of 8, and only that: before the first section: 208 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 31 more); asks for ANTIQUITY_MODE, THEME_SELECTION, OVERWRITES, MAP_CONSTANTS and 10 more
> Close every block that you open.

**Vitruvius:** > *[Map of 8,249 characters, whole in the lesson itself.]*

---

### 266

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Meadow: snow light, with grave, wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 30 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 3 names (THEME_AMERICAN, COLLAPSE, NOMAD_UNIT)
2. before the first section: 43 names (S_STRAGGLER, LUMBERJACK_TERRAIN, BEACH_TERRAIN, SPAWN_FOREST and 38 more); asks for OVERWRITES, MAP_CONSTANTS, KING_OT_HILL
3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
7. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
11. PLAYER_SETUP: 18 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 14 more); 132 changes to the game with `effect_amount`
12. LAND_GENERATION and ELEVATION_GENERATION: 1 name (NO_SECOND_FOREST); the lands of the players; 5 other lands; hills; asks for LARGE_MAP, HUGE_MAP, LUDIKRIS_MAP, TINY_MAP and 4 more
13. TERRAIN_GENERATION: 47 patches of ground (MEADOW_PLACEHOLDER_A, MEADOW_PLACEHOLDER_B, MEADOW_PLACEHOLDER_C, MEADOW_PLACEHOLDER_D, MEADOW_PLACEHOLDER_E, MEADOW_PLACEHOLDER_F and 12 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 5 more
14. TERRAIN_GENERATION: 64 patches of ground (MEADOW_TERRAIN, SLOPE_TERRAIN, STRAGGLER_FOREST, SPAWN_TERRAIN, FARMLAND, BASE_BLEND_A and 5 more); asks for KING_OT_HILL
15. CONNECTION_GENERATION: roads
16. OBJECTS_GENERATION: remarks and small settings
17. OBJECTS_GENERATION: 1 name (RANDOM_FOREST_SELECTION); 11 objects (PH_GENERIC_OFF, MEADOW_REVEALER); asks for TERRAIN_DEBUGGING, PRELIMINARIES, TINY_MAP, SMALL_MAP and 12 more
18. OBJECTS_GENERATION: 29 objects (PH_GENERIC_OFF); asks for COLLAPSE
19. OBJECTS_GENERATION: 37 objects (PH_GENERIC_OFF, EW_REVEALER); asks for EW_DARK
20. OBJECTS_GENERATION: 19 objects (PH_GENERIC_ON, PH_GENERIC_OFF, WALL, CORNER_PIECE, MONASTERY); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 9 more
21. OBJECTS_GENERATION: 15 objects (S_STRAGGLER, PH_GENERIC_OFF, SHRUB, GOLD); asks for DEATH_MATCH, INFINITE_RESOURCES, EW_FEUDAL, CLOSE_PROXIMITY and 1 more
22. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL
23. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL, SMALL_MAP and 1 more
24. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A, RELIC); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 18 more
25. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 7 objects (GOLD, STONE, SHRUB, UNGULATE_B, PH_HYBRID_ON); asks for INFINITE_RESOURCES, DEATH_MATCH, LUDIKRIS_MAP
26. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
27. OBJECTS_GENERATION: 12 objects (FARM, PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON); asks for EW_FEUDAL, ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN and 1 more
28. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
29. OBJECTS_GENERATION: 1 name (AESTHETICS); 14 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 6 more); asks for AESTHETICS
30. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME, 3_PLAYER_GAME and 11 more

---

### 267

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Haboob, in the Eastern manner, with wall, monastery and cactus. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names
> 2. before the first section: 22 names
> 3. before the first section: 145 names
> 4. before the first section: 152 names
> 5. before the first section: 139 names
> 6. before the first section: 103 names
> 7. before the first section: 164 names
> 8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
> 11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 131 changes to the game with `effect_amount`
> 12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: the lands of the players; 2 other lands; hills; 32 patches of ground (OUTSIDE_TERRAIN, OUTSIDE_FOREST, OUTSIDE_FOREST_VARIATION, OUTSIDE_RING_BLEND, BASE_BLEND_A, BASE_TERRAIN); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 12 more
> 13. CONNECTION_GENERATION: roads
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 16. OBJECTS_GENERATION: 24 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 9 more
> 17. OBJECTS_GENERATION: 48 objects
> 18. OBJECTS_GENERATION: 19 objects
> 19. OBJECTS_GENERATION: 14 objects
> 20. OBJECTS_GENERATION: 12 objects
> 21. OBJECTS_GENERATION: 13 objects
> 22. OBJECTS_GENERATION: 4 names
> 23. OBJECTS_GENERATION: 7 objects
> 24. OBJECTS_GENERATION: 1 name
> 25. OBJECTS_GENERATION: 12 names
> 26. OBJECTS_GENERATION: 12 objects
> 27. OBJECTS_GENERATION: 10 objects
> 28. OBJECTS_GENERATION: 1 name
> 29. OBJECTS_GENERATION: 3 objects
>
> The script has 67,861 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: PYRAMID_TERRAIN = 46, OUTSIDE_RING_BLEND = 6, OUTSIDE_RING = 40, OUTSIDE_TERRAIN = 6, OUTSIDE_FOREST_VARIATION = 17, OUTSIDE_FOREST = 48, BASE_BLEND_A = 46, BASE_TERRAIN = 14, SPAWN_TERRAIN = 14, SPAWN_FOREST = 13, COLLAPSE, THEME_EASTERN, CORNER_PIECE = 1093, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, and 798 more.
>
> The last lines:
> ```rms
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
>
> 	effect_amount GAIA_UPGRADE_UNIT TREE_JUNGLE TREE_DEAD 0
> ```
>
> Write chapter 12 of 29, and only that: LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: the lands of the players; 2 other lands; hills; 32 patches of ground (OUTSIDE_TERRAIN, OUTSIDE_FOREST, OUTSIDE_FOREST_VARIATION, OUTSIDE_RING_BLEND, BASE_BLEND_A, BASE_TERRAIN); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 12 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,501 characters, whole in the lesson itself.]*

---

### 268

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Acclivity: snow light, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names (THEME_AUTUMN, COLLAPSE, NOMAD_UNIT)
> 2. before the first section: 47 names (S_STRAGGLER, SHRUB, LUMBERJACK_TERRAIN, BEACH_TERRAIN and 24 more); asks for OVERWRITES, ANTIQUITY_MODE, MAP_CONSTANTS
> 3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
> 5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
> 6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
> 7. before the first section: 164 names
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 15 names
> 11. PLAYER_SETUP: 17 names
> 12. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players
> 13. TERRAIN_GENERATION: 48 names
> 14. TERRAIN_GENERATION: 53 patches of ground
> 15. TERRAIN_GENERATION: 9 patches of ground
> 16. TERRAIN_GENERATION: 54 patches of ground
> 17. TERRAIN_GENERATION: 61 patches of ground
> 18. CONNECTION_GENERATION: roads
> 19. OBJECTS_GENERATION: remarks and small settings
> 20. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 21. OBJECTS_GENERATION: 29 objects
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
> The script has 655 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: NOMAD_UNIT, COLLAPSE, THEME_AUTUMN.
>
> The last lines:
> ```rms
> /*
>
> 	Acclivity by Chrazini
> 	Created: 10-02-2020
> 	Updated: 02-12-2021
>
> 	Version: 2.6
> 	BSV: 9.1.1
> 	Compatibility: Definitive Edition
>
> */
> /* updated for ANTIQUITY_MODE November 2023 */
>
>
> /* ------------------------------------------ */
> /* ------------ General Settings ------------ */
> /* ------------------------------------------ */
>
> 	#define THEME_AUTUMN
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
> Write chapter 2 of 31, and only that: before the first section: 47 names (S_STRAGGLER, SHRUB, LUMBERJACK_TERRAIN, BEACH_TERRAIN and 24 more); asks for OVERWRITES, ANTIQUITY_MODE, MAP_CONSTANTS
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
	#define ENABLE_FORAGERS
	/* #define ENABLE_HUNTERS */
	/* #define ENABLE_FISHERMEN */
	/* #define ENABLE_DOCK */

#define OVERWRITES
if OVERWRITES
	if ANTIQUITY_MODE
		#const S_STRAGGLER 1348
	else
		#const S_STRAGGLER 350
	endif
endif

#define MAP_CONSTANTS
if MAP_CONSTANTS
	if ANTIQUITY_MODE
		#const SHRUB 1059
		#const LUMBERJACK_TERRAIN 0
		#const BEACH_TERRAIN 2

		#const SPAWN_FOREST 88
		#const SPAWN_TERRAIN 0

		#const BASE_FOREST 88
		#const BASE_TERRAIN 0
		#const BASE_BLEND_A 100
		#const BASE_BLEND_B 3

		#const EDGE_FOREST 104
		#const EDGE_FOREST_VARIATION 110
		#const EDGE_TERRAIN 100
		#const EDGE_BLEND_A 76
		#const EDGE_BLEND_B 5
		#const EDGE_BLEND_C 70

		#const SLOPE_TERRAIN 40
		#const SLOPE_BLEND_TOP 100
		#const SLOPE_BLEND_BOTTOM 0

		#const RELIC_TERRAIN 3
	else

		#const LUMBERJACK_TERRAIN 0
		#const BEACH_TERRAIN 2

		#const SPAWN_FOREST 19
		#const SPAWN_TERRAIN 0

		#const BASE_FOREST 19
		#const BASE_TERRAIN 0
		#const BASE_BLEND_A 100
		#const BASE_BLEND_B 3

		#const EDGE_FOREST 104
		#const EDGE_FOREST_VARIATION 110
		#const EDGE_TERRAIN 100
		#const EDGE_BLEND_A 76
		#const EDGE_BLEND_B 5
		#const EDGE_BLEND_C 70

		#const SLOPE_TERRAIN 40
		#const SLOPE_BLEND_TOP 100
		#const SLOPE_BLEND_BOTTOM 0

		#const RELIC_TERRAIN 3
	endif
endif

#define THEME_CONSTANTS
```

---

### 269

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
> 11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
> 12. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players; 1 other land; hills; asks for GIGANTIC_MAP, LUDIKRIS_MAP, TINY_MAP, SMALL_MAP and 3 more
> 13. TERRAIN_GENERATION: 48 names (DYNAMIC_SIZE, ENABLE_AVOIDANCE, AVOID_SPAWN, ONE_GENERATION and 9 more); 21 patches of ground (SLOPE_TERRAIN, PLACEHOLDER_TERRAIN, REPLACE_A, REPLACE_B, REPLACE_C, REPLACE_D and 5 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 32 more
> 14. TERRAIN_GENERATION: 53 patches of ground (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
> 15. TERRAIN_GENERATION: 9 patches of ground (SPAWN_FOREST); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 9 more
> 16. TERRAIN_GENERATION: 54 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
> 17. TERRAIN_GENERATION: 61 patches of ground (SPAWN_TERRAIN, SLOPE_BLEND_TOP, SLOPE_BLEND_BOTTOM, EDGE_FOREST, BASE_BLEND_A, BASE_BLEND_B and 4 more)
> 18. CONNECTION_GENERATION: roads
> 19. OBJECTS_GENERATION: remarks and small settings
> 20. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 21. OBJECTS_GENERATION: 29 objects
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
> The script has 84,493 characters so far and stands in <TERRAIN_GENERATION>. Still open: `if SECURE_FOREST`.
>
> Names that exist: VALID_FOREST, AVOID_SPAWN, ENABLE_AVOIDANCE, DYNAMIC_SIZE, REPLACE_H = 62, REPLACE_G = 44, REPLACE_F = 34, REPLACE_E = 33, REPLACE_D = 87, REPLACE_C = 86, REPLACE_B = 85, REPLACE_A = 84, PLACEHOLDER_TERRAIN = 64, SPAWN_FOREST = 19, INVALID_FOREST, EIGHT_GENERATION, SEVEN_GENERATION, SIX_GENERATION, FIVE_GENERATION, FOUR_GENERATION, THREE_GENERATION, TWO_GENERATION, ONE_GENERATION, CORNER_PIECE = 1093, and 815 more.
>
> The last lines:
> ```rms
> 			create_terrain PLACEHOLDER_TERRAIN
> 			{
> 				base_terrain REPLACE_G
> 				land_percent 100
> 				number_of_clumps 512
> 				set_scale_by_groups
> 			}
>
> 			create_terrain PLACEHOLDER_TERRAIN
> 			{
> 				base_terrain REPLACE_G
> 				land_percent 100
> 				number_of_clumps 512
> 				set_scale_by_groups
> 			}
>
> 			create_terrain PLACEHOLDER_TERRAIN
> 			{
> 				base_terrain REPLACE_H
> 				land_percent 100
> 				number_of_clumps 512
> 				set_scale_by_groups
> 			}
>
> 			create_terrain PLACEHOLDER_TERRAIN
> 			{
> 				base_terrain REPLACE_H
> 				land_percent 100
> 				number_of_clumps 512
> 				set_scale_by_groups
> 			}
>
> 			create_terrain PLACEHOLDER_TERRAIN
> 			{
> 				base_terrain REPLACE_H
> 				land_percent 100
> 				number_of_clumps 512
> 				set_scale_by_groups
> 			}
>
> 			create_terrain PLACEHOLDER_TERRAIN
> 			{
> 				base_terrain REPLACE_H
> 				land_percent 100
> 				number_of_clumps 512
> 				set_scale_by_groups
> 			}
> 		endif
> ```
>
> Write chapter 15 of 31, and only that: TERRAIN_GENERATION: 9 patches of ground (SPAWN_FOREST); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 9 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,985 characters, whole in the lesson itself.]*

---

### 270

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
> 38. LAND_GENERATION: 10 other lands
> 39. LAND_GENERATION: 10 other lands
> 40. LAND_GENERATION: 10 other lands
> 41. LAND_GENERATION: 10 other lands
> 42. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_D
> 43. LAND_GENERATION: 10 other lands (part 16)
> 44. LAND_GENERATION: 10 other lands (part 17)
> 45. LAND_GENERATION: 10 other lands (part 18)
> 46. LAND_GENERATION: 10 other lands (part 19)
> 47. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_E
> 48. LAND_GENERATION: 10 other lands (part 20)
> 49. LAND_GENERATION: 10 other lands (part 21)
> 50. LAND_GENERATION: 10 other lands (part 22)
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
> The script has 278,032 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_D`.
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
> 			land_position rnd(51,52) 77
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
> 			land_position rnd(51,52) 79
> 			land_id 500
> 		}
> ```
>
> Write chapter 46 of 78, and only that: LAND_GENERATION: 10 other lands (part 19)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,535 characters, whole in the lesson itself.]*

---

### 271

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Kilimanjaro: water shallow, snow and snow strong, with cactus and skeleton. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 26 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 21 more); asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
> 2. LAND_GENERATION: 17 names (CIRCLE_TERRAIN, CIRCLE_TILES, CIRCLE_BASE, CIRCLE_CLUMPING and 3 more); 24 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_ENORMOUS, MAPSIZE_COLOSSAL and 3 more
> 3. LAND_GENERATION: the lands of the players; 45 other lands
> 4. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: 10 names (PLAYER_FOREST_TILES, PLAYER_FOREST_CLUMPS, PLAYER_FOREST_AVOIDANCE, PLAYER_FOREST_AVOIDANCE_EXTERNAL and 6 more); hills; 36 patches of ground (MOUNTAIN_TERRAIN, SNOW_STRONG, SNOW, SNOW_LIGHT, BASE_FOREST, BASE_TERRAIN and 11 more); asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 10 more
> 5. OBJECTS_GENERATION: 32 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, GOLD_PRIMARY_SIZE and 23 more); 8 objects (PLACEHOLDER_GENERIC, GOLD, STONE); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 1 more
> 6. OBJECTS_GENERATION: 10 names (FRESHWATER_COUNT, SALTWATER_COUNT, STRAGGLER_CAA_A, STRAGGLER_CAA_B and 6 more); 21 objects (ROCK_A, PLANT_DEAD, PLANT, SKELETON, FLAG_FE, FLAG_N and 5 more); asks for DEATH_MATCH, EXTRA_STUFF, EMPIRE_WARS_MODE, ESCALATION_MODE and 3 more
>
> The script has 1,777 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: BASE_TERRAIN = 41, CONFINED_INCREASE = 1, WATER_POND, MOUNTAIN_TERRAIN_BLEND_C = 81, MOUNTAIN_TERRAIN_BLEND_B = 70, MOUNTAIN_TERRAIN_BLEND_A = 102, MOUNTAIN_TERRAIN = 76, MOUNTAIN_FOREST = 49, BASE_BLEND_D = 0, BASE_BLEND_C = 3, BASE_BLEND_B = 42, BASE_BLEND_A = 6, BASE_FOREST_VARIATION = 48, BASE_FOREST = 50, SPAWN_TERRAIN = 41, SPAWN_FOREST = 50, BEACH_TERRAIN = 2, STRAGGLER_NEUTRAL = 1063, STRAGGLER_SPAWN = 1063, MAP_CONSTANTS, OVERWRITES, NOMAD_TREATY, AFROTROPICAL_TROPICAL, COLLAPSE, and 1 more.
>
> The last lines:
> ```rms
> 	#const BEACH_TERRAIN 2
>
> 	#const SPAWN_FOREST 50
> 	#const SPAWN_TERRAIN 41
>
> 	#const BASE_FOREST 50
> 	#const BASE_FOREST_VARIATION 48
>
> 	#const BASE_TERRAIN 41
> 	#const BASE_BLEND_A 6
> 	#const BASE_BLEND_B 42
> 	#const BASE_BLEND_C 3
> 	#const BASE_BLEND_D 0
>
> 	#const MOUNTAIN_FOREST 49
> 	#const MOUNTAIN_TERRAIN 76
> 	#const MOUNTAIN_TERRAIN_BLEND_A 102
> 	#const MOUNTAIN_TERRAIN_BLEND_B 70
> 	#const MOUNTAIN_TERRAIN_BLEND_C 81
> endif
>
> #include_drs includes/themes.inc
> #include_drs includes/constants.inc
> #include_drs includes/decay.inc
>
> <PLAYER_SETUP>
> 	#include_drs includes/preliminaries.inc
> 	#include_drs includes/gaia_civilisation.inc
>
> 	#define WATER_POND
> 	#include_drs includes/water_preset.inc
> 	water_definition WATER_PRESET
>
> 	random_placement
> 	ai_info_map_type KILIMANJARO 0 0
>
> 	if CONFINED_SETUP
> 		#const CONFINED_INCREASE 1.2
> 	else
> 		#const CONFINED_INCREASE 1
> 	endif
> ```
>
> Write chapter 2 of 6, and only that: LAND_GENERATION: 17 names (CIRCLE_TERRAIN, CIRCLE_TILES, CIRCLE_BASE, CIRCLE_CLUMPING and 3 more); 24 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_ENORMOUS, MAPSIZE_COLOSSAL and 3 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,381 characters, whole in the lesson itself.]*

---

### 272

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Sacred Springs, in the Asian manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names
> 2. before the first section: 22 names
> 3. before the first section: 145 names
> 4. before the first section: 152 names
> 5. before the first section: 139 names
> 6. before the first section: 103 names
> 7. before the first section: 164 names
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 15 names
> 11. PLAYER_SETUP: 17 names
> 12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 1 name
> 13. CONNECTION_GENERATION: roads
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: 8 objects (PH_GENERIC_OFF); asks for TERRAIN_DEBUGGING, PRELIMINARIES, TINY_MAP, SMALL_MAP and 9 more
> 16. OBJECTS_GENERATION: 29 objects (PH_GENERIC_OFF); asks for COLLAPSE
> 17. OBJECTS_GENERATION: 37 objects (PH_GENERIC_OFF, EW_REVEALER); asks for EW_DARK
> 18. OBJECTS_GENERATION: 19 objects (PH_GENERIC_ON, PH_GENERIC_OFF, WALL, CORNER_PIECE, MONASTERY); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 9 more
> 19. OBJECTS_GENERATION: 19 objects (GOLD, S_STRAGGLER, PH_GENERIC_OFF, STONE); asks for INFINITE_RESOURCES, DEATH_MATCH, EW_FEUDAL, DEBUG_MODE
> 20. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 11 more
> 21. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 8 objects (PREDATOR_A, O_STRAGGLER, RELIC, STONE, PH_WATER_ON); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS, LEGACY_RELICS and 8 more
> 22. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
> 23. OBJECTS_GENERATION: 2 names
> 24. OBJECTS_GENERATION: 9 objects
> 25. OBJECTS_GENERATION: 1 name
> 26. OBJECTS_GENERATION: 3 objects
>
> The script has 93,583 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`.
>
> Names that exist: CORNER_PIECE = 1093, PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, EMPIRE_WARS, FLAG_E = 604, FLAG_D = 603, WATCH_TOWER = 79, MONASTERY = 104, TOWN_CENTER = 109, CASTLE = 82, QUEEN = 1292, KING = 434, VILLAGER = 83, NOMAD_SCOUT = 1606, REGICIDE_BUILDING, NOMAD_UNIT, DOUBLE_FISH_LAND, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, REVEALER_REMOVABLE = 201, and 799 more.
>
> Actor areas that are taken: 6045 (PH_GENERIC_OFF), 6046 (PH_GENERIC_OFF), 6047 (PH_GENERIC_OFF), 6048 (PH_GENERIC_OFF), 6049 (PH_GENERIC_OFF), 6050 (PH_GENERIC_OFF), 6051 (PH_GENERIC_OFF), 6052 (PH_GENERIC_OFF), 6053 (PH_GENERIC_OFF), 6054 (PH_GENERIC_OFF), 6055 (PH_GENERIC_OFF), 6056 (PH_GENERIC_OFF), 6057 (PH_GENERIC_OFF), 6058 (PH_GENERIC_OFF), 6059 (PH_GENERIC_OFF), 6060 (PH_GENERIC_OFF), 6061 (PH_GENERIC_OFF), 6062 (PH_GENERIC_OFF), 6063 (PH_GENERIC_OFF), 6064 (PH_GENERIC_OFF).
>
> The last lines:
> ```rms
>
> 					actor_area 6061
> 					actor_area_radius 61
> 				}
>
> 				create_object PH_GENERIC_OFF
> 				{
> 					set_place_for_every_player
> 					set_gaia_object_only
> 					min_distance_to_players 0
> 					max_distance_to_players 0
>
> 					actor_area 6062
> 					actor_area_radius 62
> 				}
>
> 				create_object PH_GENERIC_OFF
> 				{
> 					set_place_for_every_player
> 					set_gaia_object_only
> 					min_distance_to_players 0
> 					max_distance_to_players 0
>
> 					actor_area 6063
> 					actor_area_radius 63
> 				}
>
> 				create_object PH_GENERIC_OFF
> 				{
> 					set_place_for_every_player
> 					set_gaia_object_only
> 					min_distance_to_players 0
> 					max_distance_to_players 0
>
> 					actor_area 6064
> 					actor_area_radius 64
> 				}
> 			endif
>
> 			if EW_DARK
> 				create_object EW_REVEALER
> 				{
> 					set_place_for_every_player
> 					min_distance_to_players 0
> 					max_distance_to_players 0
> 				}
> 			endif
> 		endif
> ```
>
> Write chapter 18 of 26, and only that: OBJECTS_GENERATION: 19 objects (PH_GENERIC_ON, PH_GENERIC_OFF, WALL, CORNER_PIECE, MONASTERY); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 9 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,544 characters, whole in the lesson itself.]*

---

[Next page](great_v1_19.md)
