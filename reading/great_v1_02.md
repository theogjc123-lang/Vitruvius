# Giant maps, chapter by chapter, page 2 of 30

### 18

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
> 10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
> 11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
> 12. LAND_GENERATION: 79 names (THIN_MOUNTAIN, MEDIUM_MOUNTAIN_A, MEDIUM_MOUNTAIN_B, LARGE_MOUNTAIN_A and 68 more); 1 other land; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> 13. LAND_GENERATION: 14 other lands; asks for THIN_MOUNTAIN
> 14. LAND_GENERATION: 10 other lands; asks for MEDIUM_MOUNTAIN_A
> 15. LAND_GENERATION: 8 other lands
> 16. LAND_GENERATION: 10 other lands; asks for MEDIUM_MOUNTAIN_B
> 17. LAND_GENERATION: 8 other lands (part 2)
> 18. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_A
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
> The script has 81,250 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: MEDIUM_MOUNTAIN_A, MOUNTAIN_TERRAIN = 32, MOUNTAIN_SIZE_JF, MOUNTAIN_SIZE_JE, MOUNTAIN_SIZE_JD, MOUNTAIN_SIZE_JC, MOUNTAIN_SIZE_JB, MOUNTAIN_SIZE_JA, MOUNTAIN_SIZE_IF, MOUNTAIN_SIZE_IE, MOUNTAIN_SIZE_ID, MOUNTAIN_SIZE_IC, MOUNTAIN_SIZE_IB, MOUNTAIN_SIZE_IA, MOUNTAIN_SIZE_HF, MOUNTAIN_SIZE_HE, MOUNTAIN_SIZE_HD, MOUNTAIN_SIZE_HC, MOUNTAIN_SIZE_HB, MOUNTAIN_SIZE_HA, MOUNTAIN_SIZE_GF, MOUNTAIN_SIZE_GE, MOUNTAIN_SIZE_GD, MOUNTAIN_SIZE_GC, and 879 more.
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
> 			land_position 40 95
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
> 			land_position 60 95
> 			land_id 500
> 		}
> 	endif
> ```
>
> Write chapter 14 of 78, and only that: LAND_GENERATION: 10 other lands; asks for MEDIUM_MOUNTAIN_A
> Close every block that you open.

**Vitruvius:** > *[Map of 6,548 characters, whole in the lesson itself.]*

---

### 19

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Pilgrims: water shallow, water deep and water medium, with transport ship. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 189 names
> 2. PLAYER_SETUP: 3 names (CONFINED_INCREASE, WATER_OCEAN); 2 changes to the game with `effect_amount`; asks for ANTARCTIC_TUNDRA, CONFINED_SETUP
> 3. LAND_GENERATION: 43 names (SPAWN_TILES, SPAWN_BASE, SPAWN_AVOIDANCE, EAST_GENERATION and 11 more); 5 other lands; asks for 1_PLAYER_GAME, 2_PLAYER_GAME, 3_PLAYER_GAME, 4_PLAYER_GAME and 23 more
> 4. LAND_GENERATION: 7 other lands; asks for TWO_GENERATION, 2_PLAYER_GAME, EAST_GENERATION, SOUTH_GENERATION and 14 more
> 5. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: hills; 35 patches of ground (SPAWN_TERRAIN, BASE_TERRAIN, PLACEHOLDER_TERRAIN_A, BEACH_TERRAIN, WATER_SHALLOW, PLACEHOLDER_TERRAIN and 3 more); asks for ANTARCTIC_TUNDRA
> 6. TERRAIN_GENERATION: 2 names (COLD_THEME); 48 patches of ground (SHALLOWS, BASE_FOREST_EDGE, BASE_FOREST, BASE_FOREST_VARIATION_A, BASE_FOREST_VARIATION_B, SNOW_LIGHT and 9 more); asks for NEARCTIC_TEMPERATE, PALAEARCTIC_EUROPE_TAIGA, COLD_THEME, COLLAPSE and 1 more
> 7. OBJECTS_GENERATION: 10 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, VILLAGER_DISTANCE and 6 more); 10 objects (VILLAGER, HUT_A, LUMBER_CAMP, BONFIRE, STRAGGLER_SPAWN, HERDABLE_A and 1 more); asks for TERRAIN_DEBUGGING, PRELIMINARIES, EMPIRE_WARS_MODE
> 8. OBJECTS_GENERATION: 4 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for INFINITE_RESOURCES
> 9. OBJECTS_GENERATION: 3 objects (STONE, PLACEHOLDER_GENERIC, HERDABLE_B)
> 10. OBJECTS_GENERATION: 3 objects (HUNTABLE_B, LUREABLE_B, FURBEARER_B)
> 11. OBJECTS_GENERATION: 3 objects
> 12. OBJECTS_GENERATION: 5 names
>
> The script has 28,375 characters so far and stands in <TERRAIN_GENERATION>. No `if` is open.
>
> Names that exist: BASE_BLEND_D = 3, BASE_BLEND_C = 5, BASE_BLEND_B = 76, BASE_BLEND_A = 100, BASE_TERRAIN = 12, BASE_FOREST_VARIATION_B = 10, BASE_FOREST_VARIATION_A = 21, BASE_FOREST_EDGE = 89, BASE_FOREST = 10, SPAWN_BLEND_B = 102, SPAWN_BLEND_A = 100, SPAWN_TERRAIN = 70, BEACH_TERRAIN = 108, PALAEARCTIC_EUROPE_TAIGA, ANTARCTIC_TUNDRA, NEARCTIC_TEMPERATE, COLLAPSE, SPAWN_AVOIDANCE = 2, SPAWN_BASE = 5, SPAWN_TILES = 260, EIGHT_GENERATION, SEVEN_GENERATION, SIX_GENERATION, FIVE_GENERATION, and 29 more.
>
> The last lines:
> ```rms
> 		terrain_mask 2
> 	}
>
> 	create_terrain WATER_DEEP
> 	{
> 		base_terrain PLACEHOLDER_TERRAIN_A
> 		land_percent 100
> 		number_of_clumps 512
> 		beach_terrain BEACH_TERRAIN
> 	}
>
> 	create_terrain WATER_SHALLOW
> 	{
> 		base_terrain WATER_DEEP
> 		land_percent 2
> 		number_of_clumps 16
> 		set_scale_by_groups
> 		beach_terrain BEACH_TERRAIN
> 		terrain_mask 1
> 	}
>
> 	create_terrain WATER_MEDIUM
> 	{
> 		base_terrain WATER_DEEP
> 		land_percent 2
> 		number_of_clumps 16
> 		set_scale_by_groups
> 		beach_terrain BEACH_TERRAIN
> 		terrain_mask 1
> 	}
>
> 	create_terrain SHALLOWS
> 	{
> 		base_terrain WATER_SHALLOW
> 		land_percent 2
> 		number_of_clumps 64
> 		set_scale_by_groups
> 		clumping_factor -10
> 		beach_terrain BEACH_TERRAIN
> 		terrain_mask 1
> 	}
>
> 	create_terrain SHALLOWS
> 	{
> 		base_terrain WATER_MEDIUM
> 		land_percent 2
> 		number_of_clumps 64
> 		set_scale_by_groups
> 		clumping_factor -10
> 		beach_terrain BEACH_TERRAIN
> 		terrain_mask 1
> 	}
> ```
>
> Write chapter 6 of 12, and only that: TERRAIN_GENERATION: 2 names (COLD_THEME); 48 patches of ground (SHALLOWS, BASE_FOREST_EDGE, BASE_FOREST, BASE_FOREST_VARIATION_A, BASE_FOREST_VARIATION_B, SNOW_LIGHT and 9 more); asks for NEARCTIC_TEMPERATE, PALAEARCTIC_EUROPE_TAIGA, COLD_THEME, COLLAPSE and 1 more
> Close every block that you open.

**Vitruvius:** > *[Map of 8,555 characters, whole in the lesson itself.]*

---

### 20

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Greenland: shallow, snow light and snow, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names
> 2. before the first section: 24 names
> 3. before the first section: 145 names
> 4. before the first section: 152 names
> 5. before the first section: 139 names
> 6. before the first section: 103 names
> 7. before the first section: 164 names
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 15 names
> 11. PLAYER_SETUP: 17 names
> 12. LAND_GENERATION: 2 names
> 13. ELEVATION_GENERATION: hills; asks for 2_PLAYER_GAME, 3_PLAYER_GAME, 4_PLAYER_GAME, 5_PLAYER_GAME and 3 more
> 14. TERRAIN_GENERATION: 48 names (DYNAMIC_SIZE, ENABLE_AVOIDANCE, AVOID_SPAWN, ONE_GENERATION and 9 more); 21 patches of ground (BASE_TERRAIN, WATER_A, WATER_B, WATER_C, ISLAND_TERRAIN, ISLAND_POND and 6 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 31 more
> 15. TERRAIN_GENERATION: 34 patches of ground (REPLACE_G, REPLACE_H, ORIGIN_PLACEHOLDER); asks for SEVEN_GENERATION, SPECIFIC_HEIGHT, FLAT_ONLY, EIGHT_GENERATION
> 16. TERRAIN_GENERATION: 32 patches of ground (PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
> 17. TERRAIN_GENERATION: 9 patches of ground (SPAWN_FOREST); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 9 more
> 18. TERRAIN_GENERATION: 54 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
> 19. TERRAIN_GENERATION: 55 patches of ground (SPAWN_TERRAIN, SPAWN_BLEND_A, SPAWN_BLEND_B, SPAWN_BLEND_C)
> 20. TERRAIN_GENERATION: 43 patches of ground (SNOW_LIGHT, SNOW, SPAWN_TERRAIN); asks for COLLAPSE
> 21. CONNECTION_GENERATION: 40 patches of ground (SPAWN_TERRAIN, SNOW_LIGHT, SNOW); roads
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
> The script has 94,574 characters so far and stands in <TERRAIN_GENERATION>. Still open: `if SECURE_FOREST`.
>
> Names that exist: VALID_FOREST, AVOID_SPAWN, ENABLE_AVOIDANCE, DYNAMIC_SIZE, REPLACE_H = 62, REPLACE_G = 44, REPLACE_F = 34, REPLACE_E = 33, REPLACE_D = 87, REPLACE_C = 86, REPLACE_B = 85, REPLACE_A = 84, PLACEHOLDER_TERRAIN = 64, SPAWN_FOREST = 106, INVALID_FOREST, EIGHT_GENERATION, SEVEN_GENERATION, SIX_GENERATION, FIVE_GENERATION, FOUR_GENERATION, THREE_GENERATION, TWO_GENERATION, ONE_GENERATION, CONFINE_ISLANDS, and 813 more.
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
> Write chapter 17 of 36, and only that: TERRAIN_GENERATION: 9 patches of ground (SPAWN_FOREST); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 9 more
> Close every block that you open.

**Vitruvius:** > *[Map of 8,027 characters, whole in the lesson itself.]*

---

### 21

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Bogland. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 8 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP: 147 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 34 more); 15 changes to the game with `effect_amount`; asks for OVERWRITES, MAP_CONSTANTS, AFROTROPICAL_TROPICAL, NEARCTIC_TEMPERATE and 4 more
2. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 36 names (GENERATE_LAND_1, GENERATE_LAND_2, GENERATE_LAND_3, GENERATE_LAND_4 and 4 more); 9 other lands; hills; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 26 more
3. TERRAIN_GENERATION: 42 patches of ground (OUTSIDE_FOREST, SPAWN_TERRAIN, OUTSIDE_TERRAIN_BLEND, SPAWN_FOREST_EDGE, SPAWN_FOREST, SPAWN_FOREST_VARIATION and 5 more); asks for SPARSE_FOREST
4. CONNECTION_GENERATION: roads
5. OBJECTS_GENERATION: 2 names (PRELIMINARIES, REGICIDE_SAFE); 16 objects (TREE_FOREST, TREE_FOREST_EDGE, TREE_FOREST_VARIATION); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 1 more
6. OBJECTS_GENERATION: 4 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for INFINITE_RESOURCES
7. OBJECTS_GENERATION: 5 objects (STONE, PLACEHOLDER_GENERIC, HERDABLE_B, HUNTABLE_SMALL_B)
8. OBJECTS_GENERATION: 4 names (RELIC_DISTANCE, RELIC_TYPE_UNRESTRICTED, EXTRA_STUFF, AESTHETICS); 4 objects (HUNTABLE_SMALL_B, HUNTABLE_B, LUREABLE_B); asks for DEATH_MATCH, EXTRA_STUFF, EMPIRE_WARS_MODE, ESCALATION_MODE and 1 more

---

### 22

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Random World: med water, water and ice, with rock, oaktree and transport ship.
>
> The table of contents:
> 1. PLAYER_SETUP: 50 names (MAINLAND, TERRAIN_BLOCKER, HERDABLE, BIRD and 14 more); 1 change to the game with `effect_amount`; asks for BATTLE_ROYALE, LUDIKRIS_MAP, GIGANTIC_MAP, HUGE_MAP and 7 more
> 2. LAND_GENERATION: 59 other lands
> 3. LAND_GENERATION: 60 other lands
> 4. LAND_GENERATION: 60 other lands (part 2)
> 5. LAND_GENERATION: the lands of the players; 50 other lands; asks for TINY_MAP, SMALL_MAP, GIGANTIC_MAP, HUGE_MAP and 2 more
> 6. LAND_GENERATION: 4 other lands; asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 2 more
> 7. ELEVATION_GENERATION: 1 name (MIDDLE_LAKE); 10 other lands; hills; asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 4 more
> 8. TERRAIN_GENERATION: 17 patches of ground (OUTER_TERRAIN, DLC_ROCK, DLC_BLACK, ICE, MED_WATER, MAINLAND and 1 more); asks for SAVANNAHLAND, FROZEN_MAP, DRYLAND, GIGANTIC_MAP and 5 more
> 9. TERRAIN_GENERATION: asks for FROZEN_MAP
> 10. OBJECTS_GENERATION: 2 names
>
> The script has 17,955 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: SWAMP_SHALLOW = 111, ICE_CROSSING = 26, ICE_BEACH = 37, OUTER_TERRAIN = 23, LARGE_HUNT = 48, SMALL_HUNT = 1239, BIG_FISH2 = 455, BIG_FISH = 455, BIRD = 1028, HERDABLE = 1060, TERRAIN_BLOCKER = 1613, FROZEN_MAP, SAVANNAHLAND, DIRTLAND, DRYLAND, FROZEN_MAP_CHANCE, MAINLAND = 76, GIGANTIC_MAP.
>
> The last lines:
> ```rms
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	22	8	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	20	9	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	19	10	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	18	11	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	17	12	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	16	12	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	15	13	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	14	14	clumping_factor 40 }
> ```
>
> Write chapter 4 of 10, and only that: LAND_GENERATION: 60 other lands (part 2)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,501 characters, whole in the lesson itself.]*

---

### 23

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Forest Breach. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 4 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP: 29 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 24 more); asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
2. LAND_GENERATION: 110 names (ANGLE_A, HORIZONTAL_SPAWNS, ANGLE_B, VERTICAL_SPAWNS and 30 more); 13 other lands; asks for FIXED_POSITIONS, 2_PLAYER_GAME, 3_PLAYER_GAME, 4_PLAYER_GAME and 57 more
3. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: hills; 75 patches of ground (CORNER_TERRAIN, PLACEHOLDER_TERRAIN_A, CORNER_EDGE, BASE_TERRAIN, BASE_EDGE, CORNER_FOREST and 8 more)
4. CONNECTION_GENERATION and OBJECTS_GENERATION: 26 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, GOLD_SECONDARY_DISTANCE and 22 more); roads; asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 5 more

---

### 24

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Fortified Clearing, with skeleton, rugs and rock. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 191 names
> 2. PLAYER_SETUP: 3 names (CONFINED_INCREASE, WATER_NONE); asks for CONFINED_SETUP
> 3. LAND_GENERATION: 32 names (CIRCLE_TILES, CIRCLE_BASE, CIRCLE_CLUMPING, CIRCLE_AVOIDANCE and 2 more); 21 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 11 more
> 4. LAND_GENERATION: 26 other lands
> 5. LAND_GENERATION: 26 other lands (part 2)
> 6. LAND_GENERATION: 26 other lands (part 3)
> 7. LAND_GENERATION: the lands of the players; 31 other lands; asks for KING_OT_HILL
> 8. ELEVATION_GENERATION and CLIFF_GENERATION: 6 names (MIDDLE_ELEVATION_TILES, MIDDLE_ELEVATION_CLUMPS, OUTSIDE_ELEVATION_TILES, OUTSIDE_ELEVATION_CLUMPS and 2 more); hills
> 9. TERRAIN_GENERATION: 40 patches of ground (CIRCLE_TERRAIN, PLACEHOLDER_TERRAIN_A, SPAWN_FADE, SPAWN_TERRAIN, MIDDLE_TERRAIN, MIDDLE_EDGE and 1 more)
> 10. TERRAIN_GENERATION: 68 patches of ground (MIDDLE_EDGE, MIDDLE_TERRAIN, PLACEHOLDER_TERRAIN_A, PLACEHOLDER_TERRAIN_B, BASE_EDGE, BASE_TERRAIN and 17 more); asks for COLLAPSE
> 11. OBJECTS_GENERATION: 40 names
> 12. OBJECTS_GENERATION: 3 objects
> 13. OBJECTS_GENERATION: 6 names
>
> The script has 26,751 characters so far and stands in <LAND_GENERATION>. Still open: `if COLLAPSE`.
>
> Names that exist: CIRCLE_IDENTIFICATION = 500, CIRCLE_ELEVATION = 0, CIRCLE_AVOIDANCE = 0, CIRCLE_CLUMPING = 15, CIRCLE_BASE = 7, CIRCLE_TILES = 278, CIRCLE_TERRAIN_EDGE = 89, CONFINED_INCREASE = 1, WATER_NONE, RELIC_TERRAIN = 100, STRAGGLER_TERRAIN = 100, PREDATOR_TERRAIN = 100, STONE_ADDITIONAL_TERRAIN = 100, STONE_SECONDARY_TERRAIN = 76, GOLD_ADDITIONAL_TERRAIN = 100, GOLD_TERTIARY_TERRAIN = 100, GOLD_SECONDARY_TERRAIN = 76, MARKET_TERRAIN = 78, CIRCLE_TERRAIN_VARIATION = 10, CIRCLE_TERRAIN = 19, MIDDLE_BLEND_G = 8, MIDDLE_BLEND_F = 7, MIDDLE_BLEND_E = 31, MIDDLE_BLEND_D = 78, and 29 more.
>
> The last lines:
> ```rms
> 		create_land { terrain_type CIRCLE_TERRAIN_EDGE number_of_tiles CIRCLE_TILES base_size CIRCLE_BASE clumping_factor CIRCLE_CLUMPING avoidance_distance CIRCLE_AVOIDANCE base_elevation CIRCLE_ELEVATION land_id CIRCLE_IDENTIFICATION land_position 19 41 }
> 		create_land { terrain_type CIRCLE_TERRAIN_EDGE number_of_tiles CIRCLE_TILES base_size CIRCLE_BASE clumping_factor CIRCLE_CLUMPING avoidance_distance CIRCLE_AVOIDANCE base_elevation CIRCLE_ELEVATION land_id CIRCLE_IDENTIFICATION land_position 20 39 }
> 		create_land { terrain_type CIRCLE_TERRAIN_EDGE number_of_tiles CIRCLE_TILES base_size CIRCLE_BASE clumping_factor CIRCLE_CLUMPING avoidance_distance CIRCLE_AVOIDANCE base_elevation CIRCLE_ELEVATION land_id CIRCLE_IDENTIFICATION land_position 20 38 }
> ```
>
> Write chapter 6 of 13, and only that: LAND_GENERATION: 26 other lands (part 3)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,551 characters, whole in the lesson itself.]*

---

### 25

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Wi C El Dorado: leaves, grass snow and dirt3, with oaktree, bamboo tree and snowpinetree.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 2 names (ASIAN_MAP, ALPINE_MAP); the lands of the players; 2 other lands; hills; 27 patches of ground (WATER, DIRT3, SNOW, LEAVES, DIRT2, GRASS2 and 6 more); asks for ASIAN_MAP, ALPINE_MAP
> 2. OBJECTS_GENERATION: 40 objects (TOWN_CENTER, VILLAGER, SCOUT, MAP_REVEALER, RELIC, KING and 12 more); asks for ALPINE_MAP, ASIAN_MAP, REGICIDE
> 3. CLIFF_GENERATION: cliffs
>
> Write chapter 1 of 3, and only that: PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 2 names (ASIAN_MAP, ALPINE_MAP); the lands of the players; 2 other lands; hills; 27 patches of ground (WATER, DIRT3, SNOW, LEAVES, DIRT2, GRASS2 and 6 more); asks for ASIAN_MAP, ALPINE_MAP
> Close every block that you open.

**Vitruvius:** > *[Map of 8,952 characters, whole in the lesson itself.]*

---

### 26

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Golden Stream, in the African manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 5 names
> 2. before the first section: 61 names
> 3. before the first section: 142 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 23 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 4. before the first section: 144 names (PREDATOR_A, PREDATOR_B, NERITIC_A, AQUATIC_A and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
> 5. before the first section: 230 names (UNGULATE_A, UNGULATE_B, LUREABLE_A, LUREABLE_B and 24 more); asks for THREE_A, THREE_B, THREE_C, TWO_A and 12 more
> 6. before the first section: 165 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 160 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
> 7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
> 10. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 125 changes to the game with `effect_amount`
> 11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 1 other land; hills; cliffs; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 25 more
> 12. TERRAIN_GENERATION: 47 names
> 13. TERRAIN_GENERATION: 31 patches of ground
> 14. TERRAIN_GENERATION: 32 patches of ground
> 15. TERRAIN_GENERATION: 10 patches of ground
> 16. TERRAIN_GENERATION: 7 patches of ground
> 17. TERRAIN_GENERATION: 54 patches of ground
> 18. TERRAIN_GENERATION: 60 patches of ground
> 19. OBJECTS_GENERATION: remarks and small settings
> 20. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 21. OBJECTS_GENERATION: 28 objects
> 22. OBJECTS_GENERATION: 40 objects
> 23. OBJECTS_GENERATION: 2 names
> 24. OBJECTS_GENERATION: 17 objects
> 25. OBJECTS_GENERATION: 12 objects
> 26. OBJECTS_GENERATION: 11 objects
> 27. OBJECTS_GENERATION: 1 name
> 28. OBJECTS_GENERATION: 10 objects
> 29. OBJECTS_GENERATION: 13 names
> 30. OBJECTS_GENERATION: 11 objects
> 31. OBJECTS_GENERATION: 6 objects
> 32. OBJECTS_GENERATION: 4 names
> 33. OBJECTS_GENERATION: 9 names
> 34. OBJECTS_GENERATION: 3 objects
>
> The script has 32,954 characters so far and stands in no section yet. Still open: `if CUSTOM_CONSTANTS`.
>
> Names that exist: RESOURCE_OBJECTS, FISH_EXTRA = 459, FISH_DOLPHIN = 61, FISH_MARLIN_B = 451, FISH_MARLIN_A = 450, FISH_DORADO = 455, FISH_PERCH = 53, FISH_SALMON = 456, FISH_TUNA = 457, FISH_SNAPPER = 458, BOX_TURTLES = 1141, SHORE_FISH = 69, SEAGULLS = 303, FALCON = 1056, STORK = 1028, VULTURE = 1305, DOG = 862, MACAW = 816, HAWK = 96, SNOW_LEOPARD = 1241, KOMODO_DRAGON = 1135, CROCODILE = 1031, LION = 1029, TIGER = 1137, and 235 more.
>
> The last lines:
> ```rms
> 		#const FALCON 1056 /* Found in deserts, mangroves, tundra, dry forests and mountains */
> 		#const SEAGULLS 303 /* Will not fly around like other birds. Will stay in a patch of 3x3 tiles */
>
> 		#const SHORE_FISH 69 /* Contains 200 food */
> 		#const BOX_TURTLES 1141 /* Contains 200 food */
>
> 		#const FISH_SNAPPER 458 /* Contains 225 food */
> 		#const FISH_TUNA 457 /* Contains 225 food */
> 		#const FISH_SALMON 456 /* Contains 225 food */
> 		#const FISH_PERCH 53 /* Contains 200 food */
> 		#const FISH_DORADO 455 /* Contains 225 food */
> 		#const FISH_MARLIN_A 450 /* Contains 350 food */
> 		#const FISH_MARLIN_B 451 /* Contains 350 food */
> 		#const FISH_DOLPHIN 61 /* Contains 350 food */
> 		#const FISH_EXTRA 459 /* Contains 225 food - named FISH5 with salmon appearance */
> 	endif
>
> 	#define RESOURCE_OBJECTS /* ---- Miscellaneous Resources ---- */
> ```
>
> Write chapter 7 of 34, and only that: before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> Close every block that you open.

**Vitruvius:** > *[Map of 8,323 characters, whole in the lesson itself.]*

---

### 27

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Mountain Pass: snow strong, snow and snow light. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 63 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 30 more); 1 change to the game with `effect_amount`; 9 other lands; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, 1_PLAYER_GAME and 15 more
> 2. TERRAIN_GENERATION and CONNECTION_GENERATION: 31 patches of ground (SNOW_STRONG, SNOW, SNOW_LIGHT, SPAWN_TERRAIN, MOUNTAIN_FOREST, SPAWN_FOREST and 3 more); roads
> 3. OBJECTS_GENERATION: 12 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, PRELIMINARIES and 8 more); 9 objects (PLACEHOLDER_GENERIC, TREE_PINE); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 1 more
> 4. OBJECTS_GENERATION: 4 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for INFINITE_RESOURCES
> 5. OBJECTS_GENERATION: 4 objects (GOLD, PLACEHOLDER_GENERIC, STONE)
> 6. OBJECTS_GENERATION: 3 objects (STONE, PLACEHOLDER_GENERIC, HERDABLE_B)
> 7. OBJECTS_GENERATION: 4 names
>
> The script has 4,738 characters so far and stands in <CLIFF_GENERATION>. No `if` is open.
>
> Names that exist: MOUNTAIN_FOREST = 21, BASE_TERRAIN = 76, SPAWN_BLEND_B = 100, SPAWN_BLEND_A = 9, SPAWN_TERRAIN = 0, SPAWN_FOREST = 20, GENERATE_LAND_8, GENERATE_LAND_7, GENERATE_LAND_6, GENERATE_LAND_5, GENERATE_LAND_4, GENERATE_LAND_3, GENERATE_LAND_2, GENERATE_LAND_1, CONFINED_INCREASE = 1, WATER_NONE, BASE_BLEND_D = 0, BASE_BLEND_C = 3, BASE_BLEND_B = 42, BASE_BLEND_A = 6, BASE_FOREST_VARIATION = 48, BASE_FOREST = 19, BEACH_TERRAIN = 2, STRAGGLER_NEUTRAL = 1250, and 10 more.
>
> The last lines:
> ```rms
> 			land_position rnd(15,85) rnd(15,85)
> 			assign_to AT_TEAM -10 0 0
> 		}
> 	endif
>
> 	if GENERATE_LAND_6
> 		create_land
> 		{
> 			terrain_type BASE_TERRAIN
> 			number_of_tiles 0
> 			base_size 0
> 			land_position rnd(15,85) rnd(15,85)
> 			assign_to AT_TEAM -10 0 0
> 		}
> 	endif
>
> 	if GENERATE_LAND_7
> 		create_land
> 		{
> 			terrain_type BASE_TERRAIN
> 			number_of_tiles 0
> 			base_size 0
> 			land_position rnd(15,85) rnd(15,85)
> 			assign_to AT_TEAM -10 0 0
> 		}
> 	endif
>
> 	if GENERATE_LAND_8
> 		create_land
> 		{
> 			terrain_type BASE_TERRAIN
> 			number_of_tiles 0
> 			base_size 0
> 			land_position rnd(15,85) rnd(15,85)
> 			assign_to AT_TEAM -10 0 0
> 		}
> 	endif
>
> <ELEVATION_GENERATION>
> 	create_elevation 5
> 	{
> 		enable_balanced_elevation
> 		base_terrain BASE_TERRAIN
>
> 		number_of_tiles (6144 * MAPSCALE_AREA)
> 		number_of_clumps (32 * MAPSCALE_AREA)
> 	}
>
> <CLIFF_GENERATION>
> 	#include_drs includes/cliffs.inc
> 	cliff_type CLIFF_TYPE
> ```
>
> Write chapter 2 of 7, and only that: TERRAIN_GENERATION and CONNECTION_GENERATION: 31 patches of ground (SNOW_STRONG, SNOW, SNOW_LIGHT, SPAWN_TERRAIN, MOUNTAIN_FOREST, SPAWN_FOREST and 3 more); roads
> Close every block that you open.

**Vitruvius:** > *[Map of 5,165 characters, whole in the lesson itself.]*

---

### 28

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
> 42. LAND_GENERATION: 10 other lands
> 43. LAND_GENERATION: 10 other lands
> 44. LAND_GENERATION: 10 other lands
> 45. LAND_GENERATION: 10 other lands
> 46. LAND_GENERATION: 10 other lands
> 47. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_E
> 48. LAND_GENERATION: 10 other lands (part 20)
> 49. LAND_GENERATION: 10 other lands (part 21)
> 50. LAND_GENERATION: 10 other lands (part 22)
> 51. LAND_GENERATION: 10 other lands (part 23)
> 52. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_F
> 53. LAND_GENERATION: 10 other lands (part 24)
> 54. LAND_GENERATION: 10 other lands (part 25)
> 55. LAND_GENERATION: 10 other lands (part 26)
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
> The script has 310,708 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_E`.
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
> 			land_position rnd(54,56) 77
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
> 			land_position rnd(54,56) 79
> 			land_id 500
> 		}
> ```
>
> Write chapter 51 of 78, and only that: LAND_GENERATION: 10 other lands (part 23)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,535 characters, whole in the lesson itself.]*

---

### 29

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
> 39. LAND_GENERATION: 10 other lands (part 13)
> 40. LAND_GENERATION: 10 other lands (part 14)
> 41. LAND_GENERATION: 10 other lands (part 15)
> 42. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_D
> 43. LAND_GENERATION: 10 other lands (part 16)
> 44. LAND_GENERATION: 10 other lands (part 17)
> 45. LAND_GENERATION: 10 other lands (part 18)
> 46. LAND_GENERATION: 10 other lands (part 19)
> 47. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_E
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
> The script has 258,442 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_D`.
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
> 			land_position rnd(51,52) 17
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
> 			land_position rnd(51,52) 19
> 			land_id 500
> 		}
> ```
>
> Write chapter 43 of 78, and only that: LAND_GENERATION: 10 other lands (part 16)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,528 characters, whole in the lesson itself.]*

---

### 30

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Pilgrims: water shallow, water deep and water medium, with transport ship. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 189 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 32 more); asks for ANTIQUITY_MODE, THEME_SELECTION, OVERWRITES, MAP_CONSTANTS and 9 more
> 2. PLAYER_SETUP: 3 names (CONFINED_INCREASE, WATER_OCEAN); 2 changes to the game with `effect_amount`; asks for ANTARCTIC_TUNDRA, CONFINED_SETUP
> 3. LAND_GENERATION: 43 names (SPAWN_TILES, SPAWN_BASE, SPAWN_AVOIDANCE, EAST_GENERATION and 11 more); 5 other lands; asks for 1_PLAYER_GAME, 2_PLAYER_GAME, 3_PLAYER_GAME, 4_PLAYER_GAME and 23 more
> 4. LAND_GENERATION: 7 other lands; asks for TWO_GENERATION, 2_PLAYER_GAME, EAST_GENERATION, SOUTH_GENERATION and 14 more
> 5. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: hills; 35 patches of ground (SPAWN_TERRAIN, BASE_TERRAIN, PLACEHOLDER_TERRAIN_A, BEACH_TERRAIN, WATER_SHALLOW, PLACEHOLDER_TERRAIN and 3 more); asks for ANTARCTIC_TUNDRA
> 6. TERRAIN_GENERATION: 2 names (COLD_THEME); 48 patches of ground (SHALLOWS, BASE_FOREST_EDGE, BASE_FOREST, BASE_FOREST_VARIATION_A, BASE_FOREST_VARIATION_B, SNOW_LIGHT and 9 more); asks for NEARCTIC_TEMPERATE, PALAEARCTIC_EUROPE_TAIGA, COLD_THEME, COLLAPSE and 1 more
> 7. OBJECTS_GENERATION: 10 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, VILLAGER_DISTANCE and 6 more); 10 objects (VILLAGER, HUT_A, LUMBER_CAMP, BONFIRE, STRAGGLER_SPAWN, HERDABLE_A and 1 more); asks for TERRAIN_DEBUGGING, PRELIMINARIES, EMPIRE_WARS_MODE
> 8. OBJECTS_GENERATION: 4 objects
> 9. OBJECTS_GENERATION: 3 objects
> 10. OBJECTS_GENERATION: 3 objects
> 11. OBJECTS_GENERATION: 3 objects
> 12. OBJECTS_GENERATION: 5 names
>
> The script has 7,734 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: BASE_TERRAIN = 12, SPAWN_TERRAIN = 70, CONFINED_INCREASE = 1, WATER_OCEAN, AESTHETIC_B = 1360, AESTHETIC_A = 1330, CAPTURE_TERRAIN = 12, COASTAL_TERRAIN = 102, BASE_BLEND_D = 3, BASE_BLEND_C = 5, BASE_BLEND_B = 76, BASE_BLEND_A = 100, BASE_FOREST_VARIATION_B = 10, BASE_FOREST_VARIATION_A = 21, BASE_FOREST_EDGE = 89, BASE_FOREST = 10, SPAWN_BLEND_B = 102, SPAWN_BLEND_A = 100, BEACH_TERRAIN = 108, STRAGGLER_NEUTRAL = 349, STRAGGLER_SPAWN = 1053, MAP_CONSTANTS, OVERWRITES, NOMAD_TREATY, and 14 more.
>
> The last lines:
> ```rms
> 		#const BASE_TERRAIN 12
> 		#const BASE_BLEND_A 100
> 		#const BASE_BLEND_B 76
> 		#const BASE_BLEND_C 5
> 		#const BASE_BLEND_D 3
>
> 		#const COASTAL_TERRAIN 102
> 		#const CAPTURE_TERRAIN 12
>
> 		#const AESTHETIC_A 1330 /* Barrels */
> 		#const AESTHETIC_B 1360 /* Bush Plant */
> 	endif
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
> 	#define WATER_OCEAN
> 	#include_drs includes/water_preset.inc
> 	water_definition WATER_PRESET
>
> 	direct_placement
> 	ai_info_map_type NILE_DELTA 1 0
>
> 	if ANTARCTIC_TUNDRA
> 		effect_amount GAIA_UPGRADE_UNIT TREE_AUTUMN_SNOW BUSH_SNOW 0
> 	else
> 		effect_amount GAIA_UPGRADE_UNIT TREE_BIRCH TREE_DEAD 0
> 	endif
>
> 	if CONFINED_SETUP
> 		#const CONFINED_INCREASE 1.2
> 	else
> 		#const CONFINED_INCREASE 1
> 	endif
> ```
>
> Write chapter 3 of 12, and only that: LAND_GENERATION: 43 names (SPAWN_TILES, SPAWN_BASE, SPAWN_AVOIDANCE, EAST_GENERATION and 11 more); 5 other lands; asks for 1_PLAYER_GAME, 2_PLAYER_GAME, 3_PLAYER_GAME, 4_PLAYER_GAME and 23 more
> Close every block that you open.

**Vitruvius:** > *[Map of 5,675 characters, whole in the lesson itself.]*

---

### 31

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Fortified Clearing, with skeleton, rugs and rock. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 191 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 41 more); asks for MAPSIZE_MASSIVE, MAPSIZE_ENORMOUS, MAPSIZE_COLOSSAL, MAPSIZE_INCREDIBLE and 9 more
> 2. PLAYER_SETUP: 3 names (CONFINED_INCREASE, WATER_NONE); asks for CONFINED_SETUP
> 3. LAND_GENERATION: 32 names (CIRCLE_TILES, CIRCLE_BASE, CIRCLE_CLUMPING, CIRCLE_AVOIDANCE and 2 more); 21 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 11 more
> 4. LAND_GENERATION: 26 other lands
> 5. LAND_GENERATION: 26 other lands (part 2)
> 6. LAND_GENERATION: 26 other lands (part 3)
> 7. LAND_GENERATION: the lands of the players; 31 other lands; asks for KING_OT_HILL
> 8. ELEVATION_GENERATION and CLIFF_GENERATION: 6 names (MIDDLE_ELEVATION_TILES, MIDDLE_ELEVATION_CLUMPS, OUTSIDE_ELEVATION_TILES, OUTSIDE_ELEVATION_CLUMPS and 2 more); hills
> 9. TERRAIN_GENERATION: 40 patches of ground
> 10. TERRAIN_GENERATION: 68 patches of ground
> 11. OBJECTS_GENERATION: 40 names
> 12. OBJECTS_GENERATION: 3 objects
> 13. OBJECTS_GENERATION: 6 names
>
> The script has 13,647 characters so far and stands in <LAND_GENERATION>. Still open: `if COLLAPSE`.
>
> Names that exist: CIRCLE_IDENTIFICATION = 500, CIRCLE_ELEVATION = 0, CIRCLE_AVOIDANCE = 0, CIRCLE_CLUMPING = 15, CIRCLE_BASE = 7, CIRCLE_TILES = 278, CIRCLE_TERRAIN_EDGE = 89, CONFINED_INCREASE = 1, WATER_NONE, RELIC_TERRAIN = 100, STRAGGLER_TERRAIN = 100, PREDATOR_TERRAIN = 100, STONE_ADDITIONAL_TERRAIN = 100, STONE_SECONDARY_TERRAIN = 76, GOLD_ADDITIONAL_TERRAIN = 100, GOLD_TERTIARY_TERRAIN = 100, GOLD_SECONDARY_TERRAIN = 76, MARKET_TERRAIN = 78, CIRCLE_TERRAIN_VARIATION = 10, CIRCLE_TERRAIN = 19, MIDDLE_BLEND_G = 8, MIDDLE_BLEND_F = 7, MIDDLE_BLEND_E = 31, MIDDLE_BLEND_D = 78, and 29 more.
>
> The last lines:
> ```rms
> 		create_land { terrain_type CIRCLE_TERRAIN_EDGE number_of_tiles CIRCLE_TILES base_size CIRCLE_BASE clumping_factor CIRCLE_CLUMPING avoidance_distance CIRCLE_AVOIDANCE base_elevation CIRCLE_ELEVATION land_id CIRCLE_IDENTIFICATION land_position 70 75 }
> 		create_land { terrain_type CIRCLE_TERRAIN_EDGE number_of_tiles CIRCLE_TILES base_size CIRCLE_BASE clumping_factor CIRCLE_CLUMPING avoidance_distance CIRCLE_AVOIDANCE base_elevation CIRCLE_ELEVATION land_id CIRCLE_IDENTIFICATION land_position 69 76 }
> 		create_land { terrain_type CIRCLE_TERRAIN_EDGE number_of_tiles CIRCLE_TILES base_size CIRCLE_BASE clumping_factor CIRCLE_CLUMPING avoidance_distance CIRCLE_AVOIDANCE base_elevation CIRCLE_ELEVATION land_id CIRCLE_IDENTIFICATION land_position 68 77 }
> ```
>
> Write chapter 4 of 13, and only that: LAND_GENERATION: 26 other lands
> Close every block that you open.

**Vitruvius:** > *[Map of 6,551 characters, whole in the lesson itself.]*

---

### 32

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Dry Graveyards: grass2, grass and leaves, with sheep, deadtree and boar. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 20 names (MUD, WATER_GREEN, RUINED_TEMPLE, ONGRID_PLACEHOLDER_2 and 16 more); 8 changes to the game with `effect_amount`; the lands of the players; 4 other lands; hills; 10 patches of ground (LEAVES, GRASS2, FOREST, DLC_FORESTAUTUMN, MUD, MUDDY_SHALLOW and 3 more); asks for EMPIRE_WARS, DARK_AGE_START, FEUDAL_AGE_START, CASTLE_AGE_START and 9 more
> 2. OBJECTS_GENERATION: 30 objects (PH_NEUTRAL_OFF, EW_REVEALER, TOWN_CENTER, ONGRID_PLACEHOLDER_2, SCOUT, VILLAGER and 5 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 7 more
> 3. OBJECTS_GENERATION: 26 objects (PH_PLAYER_OFF); asks for EMPIRE_WARS
> 4. OBJECTS_GENERATION: 3 names (EQUALITY_A, EQUALITY_B, EQUALITY_C); 32 objects (S_STRAGGLER, LUMBERJACK_MALE, LUMBERJACK_FEMALE, HOUSE, SHEEP, BOAR and 13 more); asks for EW_DARK, EQUALITY_A, EQUALITY_B, EQUALITY_C
>
> The script has 11,385 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: LAZY_VILLAGER = 1285, PH_PLAYER_OFF = 647, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_REVEALER = 851, EW_DARK, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, PH_NEUTRAL_OFF = 346, S_STRAGGLER = 1250, LUREABLE_A = 48, HERDABLE_B = 594, HERDABLE_A = 1245, ONGRID_PLACEHOLDER_2 = 1613, RUINED_TEMPLE = 1566, WATER_GREEN = 95, MUD = 76.
>
> Actor areas that are taken: 6007 (PH_NEUTRAL_OFF), 6010 (PH_NEUTRAL_OFF), 6013 (PH_NEUTRAL_OFF), 6022 (PH_NEUTRAL_OFF), 1040 (TOWN_CENTER), 1014 (ONGRID_PLACEHOLDER_2), 1018 (ONGRID_PLACEHOLDER_2), 1020 (ONGRID_PLACEHOLDER_2), 1022 (ONGRID_PLACEHOLDER_2), 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 5100 (PH_NEUTRAL_OFF), 5101 (PH_NEUTRAL_OFF), 5103 (PH_NEUTRAL_OFF), 5104 (PH_NEUTRAL_OFF), 20 (HERDABLE_A), 1113 (HERDABLE_A), 21 (HERDABLE_B), 30 (LUREABLE_A).
>
> The last lines:
> ```rms
> 	{
> 		set_place_for_every_player
> 		set_gaia_object_only
> 		number_of_objects 2
> 		if EW_DARK
> 			number_of_groups 1
> 		else
> 			number_of_groups 2
> 		endif
> 		set_loose_grouping
> 		group_placement_radius 1
> 		find_closest
> 		temp_min_distance_group_placement 16
> 		min_distance_group_placement 2
> 		max_distance_to_other_zones 4
> 		avoid_forest_zone 2
> 		avoid_cliff_zone 2
>
> 		actor_area 21
> 		actor_area_radius 8
>
> 		min_distance_to_players 22
> 		set_circular_placement
> 		avoid_actor_area 1020
> 	}
> endif
>
> create_object LUREABLE_A
> {
> 	set_place_for_every_player
> 	set_gaia_object_only
>
> 	if EW_FEUDAL
> 		number_of_objects 0
> 	else
> 		number_of_objects 2
> 	endif
>
> 	find_closest
> 	temp_min_distance_group_placement 14
>
> 	min_distance_group_placement 1
> 	max_distance_to_other_zones 4
> 	avoid_forest_zone 2
> 	avoid_cliff_zone 2
>
> 	actor_area 30
> 	actor_area_radius 8
>
> 	avoid_actor_area 6013 /* Minimum Player Distance */
> }
> endif
> ```
>
> Write chapter 3 of 4, and only that: OBJECTS_GENERATION: 26 objects (PH_PLAYER_OFF); asks for EMPIRE_WARS
> Close every block that you open.

**Vitruvius:** > *[Map of 6,546 characters, whole in the lesson itself.]*

---

### 33

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Sheepfold: grass, ice and gravel default, with deadtree, africanbush and granary. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 29 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP: 29 names (OAK_BUSH_FOREST, FARM_DEAD, FARM_33%, GRAVEL_DEFAULT and 25 more); 17 changes to the game with `effect_amount`; asks for ACTIVATE_TREE_OUTLINES, EMPIRE_WARS, DARK_AGE_START, FEUDAL_AGE_START and 3 more
2. LAND_GENERATION: the lands of the players; 65 other lands; asks for TRUE
3. LAND_GENERATION: 70 other lands
4. LAND_GENERATION: 70 other lands (part 2)
5. LAND_GENERATION: 70 other lands (part 3)
6. LAND_GENERATION: 70 other lands (part 4)
7. LAND_GENERATION: 70 other lands (part 5)
8. LAND_GENERATION: 70 other lands (part 6)
9. LAND_GENERATION: 70 other lands (part 7)
10. LAND_GENERATION: 69 other lands
11. LAND_GENERATION: 69 other lands (part 2)
12. LAND_GENERATION: 69 other lands (part 3)
13. LAND_GENERATION: 69 other lands (part 4)
14. LAND_GENERATION: 69 other lands (part 5)
15. LAND_GENERATION: 69 other lands (part 6)
16. LAND_GENERATION: 69 other lands (part 7)
17. LAND_GENERATION: 69 other lands (part 8)
18. LAND_GENERATION: 69 other lands (part 9)
19. LAND_GENERATION: 70 other lands (part 8)
20. LAND_GENERATION: 70 other lands (part 9)
21. LAND_GENERATION: 70 other lands (part 10)
22. LAND_GENERATION: 69 other lands (part 10)
23. LAND_GENERATION: 69 other lands (part 11)
24. ELEVATION_GENERATION: 49 other lands; hills
25. TERRAIN_GENERATION: 62 patches of ground (DLC_ROCK, GRASS3, GRASS2, WATER, GRAVEL_DEFAULT, ICE and 1 more)
26. TERRAIN_GENERATION: 56 patches of ground (DIRT3, ICE, BUSH_FOREST, FOREST, GRASS, GRAVEL_DEFAULT)
27. CONNECTION_GENERATION and OBJECTS_GENERATION: 1 name (GRASS_PATCH_GREEN); 20 patches of ground (GRASS, DLC_DESERTGRAVEL, WET_GRAVEL, GRAVEL_DEFAULT, FARM_DEAD, FARM_33% and 4 more); roads; 19 objects (BLANKOBJECT, PH_NEUTRAL_OFF, ROCK2, DLC_DEADTREE, DLC_GRANARY, SHEEP and 6 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 5 more
28. OBJECTS_GENERATION: 37 objects (KING, VILLAGER, CASTLE, PH_NEUTRAL_OFF, HERDABLE_A, HERDABLE_B and 2 more); asks for REGICIDE, EMPIRE_WARS, EW_DARK
29. OBJECTS_GENERATION: 5 names (EQUALITY_A, EQUALITY_B, EQUALITY_C, FRONT_FORAGE and 1 more); 28 objects (S_STRAGGLER, LUMBERJACK_MALE, LUMBERJACK_FEMALE, HOUSE, DLC_PIG, FORAGE and 12 more); asks for EW_DARK, EQUALITY_A, EQUALITY_B, EQUALITY_C and 7 more

---

[Next page](great_v1_03.md)
