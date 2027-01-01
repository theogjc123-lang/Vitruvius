# Giant maps, chapter by chapter, page 15 of 30

### 213

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Canals: shallows and water shallow, with oysters. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 28 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 23 more); asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
> 2. LAND_GENERATION: 11 names (FOREST_BASE, FOREST_CLUMPING, FOREST_AVOIDANCE, FOREST_ELEVATION and 2 more); 23 other lands; asks for MAPSIZE_ABOVE_LARGE, MAPSIZE_ABOVE_NORMAL, MAPSIZE_ABOVE_MEDIUM, MAPSIZE_ABOVE_SMALL and 3 more
> 3. LAND_GENERATION: 22 other lands
> 4. LAND_GENERATION: 22 other lands (part 2)
> 5. LAND_GENERATION: 22 other lands (part 3)
> 6. LAND_GENERATION: 22 other lands (part 4)
> 7. LAND_GENERATION: 22 other lands (part 5)
> 8. LAND_GENERATION: 22 other lands (part 6)
> 9. LAND_GENERATION: 22 other lands (part 7)
> 10. LAND_GENERATION: 22 other lands
> 11. LAND_GENERATION: 22 other lands
> 12. LAND_GENERATION: 22 other lands
> 13. CLIFF_GENERATION: the lands of the players
> 14. TERRAIN_GENERATION: 42 patches of ground
> 15. TERRAIN_GENERATION: 41 patches of ground
> 16. TERRAIN_GENERATION: 65 patches of ground
> 17. CONNECTION_GENERATION: remarks and small settings
> 18. OBJECTS_GENERATION: 35 names
>
> The script has 21,087 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: FOREST_ZONE = 0, FOREST_IDENTIFICATION = 500, FOREST_ELEVATION = 0, FOREST_AVOIDANCE = 0, FOREST_CLUMPING = 15, FOREST_BASE = 2, OUTSIDE_FOREST = 19, CONFINED_INCREASE = 1, WATER_POND, MIDDLE_TERRAIN = 100, OUTSIDE_FOREST_VARIATION = 21, EDGE_TERRAIN = 5, BASE_BLEND_D = 76, BASE_BLEND_C = 122, BASE_BLEND_B = 5, BASE_BLEND_A = 3, BASE_TERRAIN = 0, BASE_FOREST_VARIATION = 20, BASE_FOREST = 20, SPAWN_BLEND_B = 122, SPAWN_BLEND_A = 100, SPAWN_TERRAIN = 76, SPAWN_FOREST = 48, SEABED_TERRAIN = 2, and 9 more.
>
> The last lines:
> ```rms
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 56 98 }
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 55 98 }
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 54 98 }
> ```
>
> Write chapter 5 of 18, and only that: LAND_GENERATION: 22 other lands (part 3)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,379 characters, whole in the lesson itself.]*

---

### 214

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
> 47. LAND_GENERATION: 10 other lands
> 48. LAND_GENERATION: 10 other lands
> 49. LAND_GENERATION: 10 other lands
> 50. LAND_GENERATION: 10 other lands
> 51. LAND_GENERATION: 10 other lands (part 23)
> 52. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_F
> 53. LAND_GENERATION: 10 other lands (part 24)
> 54. LAND_GENERATION: 10 other lands (part 25)
> 55. LAND_GENERATION: 10 other lands (part 26)
> 56. LAND_GENERATION: 10 other lands (part 27)
> 57. LAND_GENERATION: 43 names (UNEVEN_TEAMS, EVEN_TEAMS, SWITCH_A, SWITCH_B and 8 more); 8 other lands; asks for 2_PLAYER_GAME, 2_TEAM_GAME, 4_PLAYER_GAME, 6_PLAYER_GAME and 23 more
> 58. ELEVATION_GENERATION: remarks and small settings
> 59. TERRAIN_GENERATION: 45 names (ONE_GENERATION, TWO_GENERATION, THREE_GENERATION, FOUR_GENERATION and 6 more); 23 patches of ground (SLOPE_TERRAIN, TRANSITION_TERRAIN, PLACEHOLDER_TERRAIN, TRANSITION_PLACEHOLDER, BASE_TERRAIN, REPLACE_A and 8 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 32 more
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
> The script has 336,854 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_F`.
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
> 			land_position rnd(58,60) 57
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
> 			land_position rnd(58,60) 59
> 			land_id 500
> 		}
> ```
>
> Write chapter 55 of 78, and only that: LAND_GENERATION: 10 other lands (part 26)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,528 characters, whole in the lesson itself.]*

---

### 215

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Shipwreck: shallows azure, water medium and water shallow, with nine bands. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 159 names
> 2. PLAYER_SETUP: 3 names (CONFINED_INCREASE, WATER_DEFAULT); 4 changes to the game with `effect_amount`; asks for CONFINED_SETUP
> 3. LAND_GENERATION: 34 names (CIRCLE_TILES, CIRCLE_BASE, CIRCLE_CLUMPING, CIRCLE_AVOIDANCE and 4 more); 20 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 13 more
> 4. LAND_GENERATION: 25 other lands; asks for SHALLOW_GENERATION_B
> 5. LAND_GENERATION: 24 other lands; asks for SHALLOW_GENERATION_A, SHALLOW_GENERATION_B
> 6. LAND_GENERATION: 25 other lands; asks for SHALLOW_GENERATION_A
> 7. LAND_GENERATION: the lands of the players; 40 other lands; asks for SHALLOW_GENERATION_B, SHALLOW_GENERATION_A, MAPSIZE_BELOW_SMALL, MAPSIZE_SMALL and 2 more
> 8. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: hills; 37 patches of ground (BASE_TERRAIN, PLACEHOLDER_TERRAIN_A, MIDDLE_TERRAIN, MIDDLE_EDGE); asks for COLLAPSE
> 9. TERRAIN_GENERATION: 33 patches of ground (MIDDLE_TERRAIN, PLACEHOLDER_TERRAIN_A, MIDDLE_EDGE, COASTAL_TERRAIN, CENTRE_TERRAIN); asks for COLLAPSE, MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL and 11 more
> 10. TERRAIN_GENERATION: 40 patches of ground (PLACEHOLDER_TERRAIN_A, MIDDLE_TERRAIN, CENTRE_TERRAIN, CENTRE_BLEND, BASE_FOREST_EDGE, BASE_FOREST and 14 more); asks for MAPSIZE_ABOVE_TINY
> 11. TERRAIN_GENERATION: 48 patches of ground
> 12. OBJECTS_GENERATION: remarks and small settings
> 13. OBJECTS_GENERATION: 16 names
> 14. OBJECTS_GENERATION: 4 objects
> 15. OBJECTS_GENERATION: 3 objects
> 16. OBJECTS_GENERATION: 2 objects
> 17. OBJECTS_GENERATION: 6 objects
> 18. OBJECTS_GENERATION: 11 names
>
> The script has 26,590 characters so far and stands in <LAND_GENERATION>. Still open: `if COLLAPSE`.
>
> Names that exist: SHALLOW_GENERATION_A, CIRCLE_IDENTIFICATION = 500, CIRCLE_ELEVATION = 0, CIRCLE_AVOIDANCE = 0, CIRCLE_CLUMPING = 15, CIRCLE_BASE = 7, CIRCLE_TILES = 278, CIRCLE_TERRAIN = 1, SHALLOW_GENERATION_B, CONFINED_INCREASE = 1, WATER_DEFAULT, COASTAL_AESTHETIC = 1358, CENTRE_AESTHETIC_B = 1360, CENTRE_AESTHETIC_A = 1362, CAPTURE_TERRAIN = 12, CENTRE_BLEND = 3, CENTRE_TERRAIN = 9, COASTAL_TERRAIN = 0, MIDDLE_BLEND_C = 102, MIDDLE_BLEND_B = 0, MIDDLE_BLEND_A = 3, MIDDLE_TERRAIN = 76, MIDDLE_EDGE = 4, MIDDLE_FOREST_VARIATION = 10, and 27 more.
>
> The last lines:
> ```rms
> 		create_land { if SHALLOW_GENERATION_B terrain_type SHALLOWS_AZURE else terrain_type CIRCLE_TERRAIN endif number_of_tiles CIRCLE_TILES base_size CIRCLE_BASE clumping_factor CIRCLE_CLUMPING avoidance_distance CIRCLE_AVOIDANCE base_elevation CIRCLE_ELEVATION land_id CIRCLE_IDENTIFICATION land_position 18 48 }
> 		create_land { if SHALLOW_GENERATION_B terrain_type SHALLOWS_AZURE else terrain_type CIRCLE_TERRAIN endif number_of_tiles CIRCLE_TILES base_size CIRCLE_BASE clumping_factor CIRCLE_CLUMPING avoidance_distance CIRCLE_AVOIDANCE base_elevation CIRCLE_ELEVATION land_id CIRCLE_IDENTIFICATION land_position 18 47 }
> 		create_land { terrain_type CIRCLE_TERRAIN number_of_tiles CIRCLE_TILES base_size CIRCLE_BASE clumping_factor CIRCLE_CLUMPING avoidance_distance CIRCLE_AVOIDANCE base_elevation CIRCLE_ELEVATION land_id CIRCLE_IDENTIFICATION land_position 18 45 }
> ```
>
> Write chapter 6 of 18, and only that: LAND_GENERATION: 25 other lands; asks for SHALLOW_GENERATION_A
> Close every block that you open.

**Vitruvius:** > *[Map of 6,489 characters, whole in the lesson itself.]*

---

### 216

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Random World: med water, water and ice, with rock, oaktree and transport ship.
>
> The table of contents:
> 1. PLAYER_SETUP: 50 names
> 2. LAND_GENERATION: 59 other lands
> 3. LAND_GENERATION: 60 other lands
> 4. LAND_GENERATION: 60 other lands (part 2)
> 5. LAND_GENERATION: the lands of the players; 50 other lands; asks for TINY_MAP, SMALL_MAP, GIGANTIC_MAP, HUGE_MAP and 2 more
> 6. LAND_GENERATION: 4 other lands; asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 2 more
> 7. ELEVATION_GENERATION: 1 name (MIDDLE_LAKE); 10 other lands; hills; asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 4 more
> 8. TERRAIN_GENERATION: 17 patches of ground (OUTER_TERRAIN, DLC_ROCK, DLC_BLACK, ICE, MED_WATER, MAINLAND and 1 more); asks for SAVANNAHLAND, FROZEN_MAP, DRYLAND, GIGANTIC_MAP and 5 more
> 9. TERRAIN_GENERATION: asks for FROZEN_MAP
> 10. OBJECTS_GENERATION: 2 names (ICE_CROSSING_MIX1, ICE_CROSSING_MIX2); 97 patches of ground (ICE_CROSSING, DLC_MANGROVESHALLOW, WATER, MED_WATER, LEAVES, BEACH and 27 more); 30 objects (TRANSPORT_SHIP, TERRAIN_BLOCKER, ROCK, VILLAGER, KING, HORSE and 13 more); asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 7 more
>
> The script has 38,234 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: MAINLAND = 76, GIGANTIC_MAP, SWAMP_SHALLOW = 111, ICE_CROSSING = 26, ICE_BEACH = 37, OUTER_TERRAIN = 23, LARGE_HUNT = 48, SMALL_HUNT = 1239, BIG_FISH2 = 455, BIG_FISH = 455, BIRD = 1028, HERDABLE = 1060, TERRAIN_BLOCKER = 1613, FROZEN_MAP, SAVANNAHLAND, DIRTLAND, DRYLAND, FROZEN_MAP_CHANCE.
>
> The last lines:
> ```rms
> start_random
> percent_chance 30
> other_zone_avoidance_distance rnd(6,10)
> percent_chance 40
> other_zone_avoidance_distance rnd(3,6)
> percent_chance 30
> other_zone_avoidance_distance 3
> end_random
> elseif SMALL_MAP
> number_of_tiles rnd(2500,6000)
> start_random
> percent_chance 30
> other_zone_avoidance_distance rnd(6,9)
> percent_chance 40
> other_zone_avoidance_distance rnd(3,6)
> percent_chance 30
> other_zone_avoidance_distance 3
> end_random
> elseif TINY_MAP
> number_of_tiles rnd(2000,5000)
> start_random
> percent_chance 30
> other_zone_avoidance_distance rnd(5,8)
> percent_chance 40
> other_zone_avoidance_distance rnd(3,5)
> percent_chance 30
> other_zone_avoidance_distance 3
> end_random
> endif
> base_size 1
> top_border 2
> left_border 2
> right_border 2
> bottom_border 2
> start_random
> percent_chance 70
> zone 13
> percent_chance 30
> zone 1
> end_random
> border_fuzziness rnd(12,30)
> clumping_factor rnd(2,18)
> }
> ```
>
> Write chapter 7 of 10, and only that: ELEVATION_GENERATION: 1 name (MIDDLE_LAKE); 10 other lands; hills; asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 4 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,451 characters, whole in the lesson itself.]*

---

### 217

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Acclivity: snow light, with wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 31 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 3 names (THEME_AUTUMN, COLLAPSE, NOMAD_UNIT)
2. before the first section: 47 names (S_STRAGGLER, SHRUB, LUMBERJACK_TERRAIN, BEACH_TERRAIN and 24 more); asks for OVERWRITES, ANTIQUITY_MODE, MAP_CONSTANTS
3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
7. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
12. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players; 1 other land; hills; asks for GIGANTIC_MAP, LUDIKRIS_MAP, TINY_MAP, SMALL_MAP and 3 more
13. TERRAIN_GENERATION: 48 names (DYNAMIC_SIZE, ENABLE_AVOIDANCE, AVOID_SPAWN, ONE_GENERATION and 9 more); 21 patches of ground (SLOPE_TERRAIN, PLACEHOLDER_TERRAIN, REPLACE_A, REPLACE_B, REPLACE_C, REPLACE_D and 5 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 32 more
14. TERRAIN_GENERATION: 53 patches of ground (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
15. TERRAIN_GENERATION: 9 patches of ground (SPAWN_FOREST); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 9 more
16. TERRAIN_GENERATION: 54 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
17. TERRAIN_GENERATION: 61 patches of ground (SPAWN_TERRAIN, SLOPE_BLEND_TOP, SLOPE_BLEND_BOTTOM, EDGE_FOREST, BASE_BLEND_A, BASE_BLEND_B and 4 more)
18. CONNECTION_GENERATION: roads
19. OBJECTS_GENERATION: remarks and small settings
20. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
21. OBJECTS_GENERATION: 29 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, DEBUG_MODE, COLLAPSE
22. OBJECTS_GENERATION: 38 objects (PH_GENERIC_OFF, EW_REVEALER); asks for EW_DARK
23. OBJECTS_GENERATION: 19 objects (PH_GENERIC_ON, PH_GENERIC_OFF, WALL, CORNER_PIECE, MONASTERY); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 9 more
24. OBJECTS_GENERATION: 2 names (DECREASE_RESTRICTIONS); 14 objects (S_STRAGGLER, PH_GENERIC_OFF, SHRUB, GOLD); asks for DEATH_MATCH, INFINITE_RESOURCES, EW_FEUDAL, LARGE_MAP and 4 more
25. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, DECREASE_RESTRICTIONS, EW_FEUDAL
26. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 10 more
27. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 6 objects (PREDATOR_A, RELIC, GOLD, STONE, UNGULATE_B, O_STRAGGLER); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS, LEGACY_RELICS and 8 more
28. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
29. OBJECTS_GENERATION: 12 objects (FARM, PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON); asks for EW_FEUDAL, ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN and 1 more
30. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
31. OBJECTS_GENERATION: 1 name (AESTHETICS); 11 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 3 more); asks for AESTHETICS, BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME and 8 more

---

### 218

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Morass, in the Asian manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 36 names (BEACH_TERRAIN, SPAWN_TERRAIN, SPAWN_FOREST, BASE_FOREST and 32 more); asks for OVERWRITES, MAP_CONSTANTS
> 2. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 3. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
> 4. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
> 5. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
> 6. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
> 7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 8. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 9. PLAYER_SETUP: 8 names
> 10. PLAYER_SETUP: 16 names
> 11. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: the lands of the players
> 12. CONNECTION_GENERATION: roads
> 13. OBJECTS_GENERATION: remarks and small settings
> 14. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 15. OBJECTS_GENERATION: 28 objects
> 16. OBJECTS_GENERATION: 39 objects
> 17. OBJECTS_GENERATION: 19 objects
> 18. OBJECTS_GENERATION: 18 objects
> 19. OBJECTS_GENERATION: 13 objects
> 20. OBJECTS_GENERATION: 7 objects
> 21. OBJECTS_GENERATION: 1 name
> 22. OBJECTS_GENERATION: 12 names
> 23. OBJECTS_GENERATION: 11 objects
> 24. OBJECTS_GENERATION: 12 objects
> 25. OBJECTS_GENERATION: 1 name
> 26. OBJECTS_GENERATION: 2 objects
> 27. OBJECTS_GENERATION: 1 object
>
> The script has 15,583 characters so far and stands in no section yet. Still open: `if THEME_CONSTANTS`, then `elseif THEME_ASIAN`.
>
> Names that exist: COMBINE_UNGULATE, INDICATOR_SKELETON, WILDLIFE = 1356, NOMAD_SCOUT = 1356, BIRD_B = 816, BIRD_A = 1056, AQUATIC_B = 456, AQUATIC_A = 455, NERITIC_A = 1141, PREDATOR_B = 1137, PREDATOR_A = 1137, INDICATOR_GRASS, LUREABLE_B = 48, LUREABLE_A = 48, UNGULATE_B = 1239, UNGULATE_A = 65, HERDABLE_B = 1243, HERDABLE_A = 1245, SHRUB = 1059, O_STRAGGLER = 348, S_STRAGGLER = 348, TERRAIN_ROAD = 25, TERRAIN_RESTRICT = 40, TERRAIN_SHALLOWS = 4, WATER_C = 22, WATER_B = 23, WATER_A = 1, SIX_F, SIX_E, SIX_D, SIX_C, SIX_B, SIX_A, THREE_C, THREE_B, THREE_A, TWO_B, TWO_A, and 53 more.
>
> The last lines:
> ```rms
> 		#define INDICATOR_GRASS
>
> 		#const PREDATOR_A 1137 /* Tiger */
> 		#const PREDATOR_B 1137 /* Tiger */
>
> 		if TWO_A
> 			#const NERITIC_A 69 /* Shore Fish */
> 		elseif TWO_B
> 			#const NERITIC_A 1141 /* Box Turtles */
> 		endif
>
> 		if TWO_A
> 			#const AQUATIC_A 456 /* Salmon */
> 			#const AQUATIC_B 455 /* Dorado */
> 		elseif TWO_B
> 			#const AQUATIC_A 455 /* Dorado */
> 			#const AQUATIC_B 456 /* Salmon */
> 		endif
>
> 		if SIX_A
> 			#const BIRD_A 96 /* Hawk */
> 			#const BIRD_B 816 /* Macaw */
> 		elseif SIX_B
> 			#const BIRD_A 96 /* Hawk */
> 			#const BIRD_B 1056 /* Falcon */
> 		elseif SIX_C
> 			#const BIRD_A 816 /* Macaw */
> 			#const BIRD_B 96 /* Hawk */
> 		elseif SIX_D
> 			#const BIRD_A 816 /* Macaw */
> 			#const BIRD_B 1056 /* Falcon */
> 		elseif SIX_E
> 			#const BIRD_A 1056 /* Falcon */
> 			#const BIRD_B 96 /* Hawk */
> 		elseif SIX_F
> 			#const BIRD_A 1056 /* Falcon */
> 			#const BIRD_B 816 /* Macaw */
> 		endif
> ```
>
> Write chapter 4 of 27, and only that: before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,506 characters, whole in the lesson itself.]*

---

### 219

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Isthmus, in the Eastern manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 5 names
> 2. before the first section: 59 names
> 3. before the first section: 142 names
> 4. before the first section: 144 names
> 5. before the first section: 230 names
> 6. before the first section: 165 names
> 7. before the first section: 250 names
> 8. before the first section: 302 names
> 9. PLAYER_SETUP: 13 names
> 10. PLAYER_SETUP: 17 names
> 11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players
> 12. TERRAIN_GENERATION: 2 names
> 13. TERRAIN_GENERATION: 42 patches of ground
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 16. OBJECTS_GENERATION: 27 objects (PH_GENERIC_OFF, NEW_PYRAMID); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 6 more
> 17. OBJECTS_GENERATION: 41 objects (PH_GENERIC_OFF)
> 18. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 17 objects (PH_GENERIC_ON, PH_GENERIC_OFF, ESCALATION_REVEALER, PH_COMPOSITE_OFF, PH_COMPOSITE_ON, WALL); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS_MODE, ESCALATION_MODE and 16 more
> 19. OBJECTS_GENERATION: 17 objects (PH_COMPOSITE_ON, MONASTERY, PH_COMPOSITE_OFF, S_STRAGGLER, PH_GENERIC_OFF, SHRUB and 1 more); asks for CAPTURE_THE_RELIC, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START and 4 more
> 20. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
> 21. OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
> 22. OBJECTS_GENERATION: 5 names (LIMIT_GENERATION, SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C and 1 more); 16 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A, REVEALER_TEMPORARY); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 15 more
> 23. OBJECTS_GENERATION: 1 name
> 24. OBJECTS_GENERATION: 12 names
> 25. OBJECTS_GENERATION: 11 objects
> 26. OBJECTS_GENERATION: 6 objects
> 27. OBJECTS_GENERATION: 4 names
> 28. OBJECTS_GENERATION: 9 names
> 29. OBJECTS_GENERATION: 3 objects
>
> The script has 99,184 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`.
>
> Names that exist: ESCALATION_REVEALER = 1775, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS_MODE, ESCALATION_MODE, FLAG_E = 604, FLAG_D = 603, WATCH_TOWER = 79, TOWN_CENTER = 109, CASTLE = 82, KING = 434, VILLAGER = 83, NOMAD_SCOUT = 1606, BASE_TERRAIN = 14, REGICIDE_BUILDING, SIGHT_INCREASE, PLACEHOLDER_WATER_B = 74, PLACEHOLDER_WATER_A = 73, LAZY_FEMALE = 851, LAZY_MALE = 1285, and 812 more.
>
> Actor areas that are taken: 6045 (PH_GENERIC_OFF), 6046 (PH_GENERIC_OFF), 6047 (PH_GENERIC_OFF), 6048 (PH_GENERIC_OFF), 6049 (PH_GENERIC_OFF), 6050 (PH_GENERIC_OFF), 6051 (PH_GENERIC_OFF), 6052 (PH_GENERIC_OFF), 6053 (PH_GENERIC_OFF), 6054 (PH_GENERIC_OFF), 6055 (PH_GENERIC_OFF), 6056 (PH_GENERIC_OFF), 6057 (PH_GENERIC_OFF), 6058 (PH_GENERIC_OFF), 6059 (PH_GENERIC_OFF), 6060 (PH_GENERIC_OFF), 6061 (PH_GENERIC_OFF), 6062 (PH_GENERIC_OFF), 6063 (PH_GENERIC_OFF), 6064 (PH_GENERIC_OFF).
>
> The last lines:
> ```rms
> 				create_object PH_GENERIC_OFF
> 				{
> 					set_place_for_every_player
> 					set_gaia_object_only
> 					min_distance_to_players 0
> 					max_distance_to_players 0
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
> 		endif
> ```
>
> Write chapter 18 of 29, and only that: OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 17 objects (PH_GENERIC_ON, PH_GENERIC_OFF, ESCALATION_REVEALER, PH_COMPOSITE_OFF, PH_COMPOSITE_ON, WALL); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS_MODE, ESCALATION_MODE and 16 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,748 characters, whole in the lesson itself.]*

---

### 220

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Shrubland, in the African manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 6 names
> 2. before the first section: 66 names
> 3. before the first section: 142 names
> 4. before the first section: 144 names
> 5. before the first section: 230 names
> 6. before the first section: 165 names
> 7. before the first section: 250 names
> 8. before the first section: 302 names
> 9. PLAYER_SETUP: 12 names
> 10. PLAYER_SETUP: 18 names
> 11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players
> 12. TERRAIN_GENERATION: 28 patches of ground
> 13. TERRAIN_GENERATION: 38 patches of ground
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 16. OBJECTS_GENERATION: 28 objects
> 17. OBJECTS_GENERATION: 38 objects
> 18. OBJECTS_GENERATION: 2 names
> 19. OBJECTS_GENERATION: 10 objects
> 20. OBJECTS_GENERATION: 14 objects
> 21. OBJECTS_GENERATION: 8 objects
> 22. OBJECTS_GENERATION: 1 name
> 23. OBJECTS_GENERATION: 9 objects
> 24. OBJECTS_GENERATION: 13 names
> 25. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
> 26. OBJECTS_GENERATION: 6 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF)
> 27. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
> 28. OBJECTS_GENERATION: 8 names (LM_C, LF_C, LM_D, LF_D and 4 more); 19 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 8 more
> 29. OBJECTS_GENERATION: 1 name (AESTHETICS); 16 objects (BIRD_A, BIRD_B, BOULDER_A, BOULDER_B, TREE_ACACIA, PH_GENERIC_ON and 1 more); asks for AESTHETICS
> 30. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
>
> The script has 164,057 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `if EXTRA_STUFF`.
>
> Names that exist: PH_GENERIC_ON = 600, PLANT_SHRUB_GREEN = 1362, PLANT_FLOWERS = 1366, PLANT_DEAD = 1365, PLANT_BUSH_GREEN = 1360, FLOWER_BED = 859, BOULDER_B = 1049, BOULDER_A = 1048, ROCK_B = 1323, TREE_ACACIA = 1063, BIRD_B = 1056, BIRD_A = 96, OUTSIDE_TERRAIN = 0, SECOND_TRANSITION = 3, FIRST_TRANSITION = 41, FORAGE_TERRAIN = 5, SPAWN_TERRAIN = 6, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, and 832 more.
>
> Actor areas that are taken: 1000 (PH_GENERIC_OFF), 1001 (MILL), 1100 (VILLAGER), 1030 (PH_GENERIC_ON), 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH).
>
> The last lines:
> ```rms
> 					avoid_forest_zone 2
> 					avoid_cliff_zone 2
>
> 					actor_area 1300
> 					actor_area_radius 2
>
> 					avoid_actor_area 702 /* Minimum Primary Shrubbery Divider */
> 					avoid_actor_area 802 /* Minimum Primary Gold Divider */
> 					avoid_actor_area 812 /* Minimum Secondary Gold Divider */
> 					avoid_actor_area 822 /* Minimum Tertiary Gold Divider */
> 					avoid_actor_area 902 /* Minimum Primary Stone Divider */
> 					avoid_actor_area 912 /* Minimum Secondary Stone Divider */
> 					avoid_actor_area 1000 /* Forage Divider */
> 					avoid_actor_area 1001 /* Mill */
> 					avoid_actor_area 1010 /* Gold Divider */
> 					avoid_actor_area 1011 /* Mining Camp */
> 					avoid_actor_area 1220 /* Lumber Camp A Divider */
> 					avoid_actor_area 1221 /* Lumber Camp B Divider */
> 					avoid_actor_area 1222 /* Lumber Camp C Divider */
> 					avoid_actor_area 6007 /* Minimum Player Distance */
> 				}
> 			endif
> ```
>
> Write chapter 29 of 30, and only that: OBJECTS_GENERATION: 1 name (AESTHETICS); 16 objects (BIRD_A, BIRD_B, BOULDER_A, BOULDER_B, TREE_ACACIA, PH_GENERIC_ON and 1 more); asks for AESTHETICS
> Close every block that you open.

**Vitruvius:** > *[Map of 5,264 characters, whole in the lesson itself.]*

---

### 221

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Perfect Forest: underbrush, forest and leaves, with sheep, oaktree and forage. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION: 7 names (UNDERBRUSH, OAK_BUSH_FOREST, NO_CLEARINGS, YES_CLEARINGS and 2 more); the lands of the players; 1 other land; 47 patches of ground (UNDERBRUSH, FOREST); asks for YES_CLEARINGS, KING_OT_HILL, BATTLE_ROYALE, SPECIAL_CENTER
> 2. TERRAIN_GENERATION: 59 patches of ground (FOREST, UNDERBRUSH)
> 3. TERRAIN_GENERATION: 59 patches of ground (UNDERBRUSH, FOREST)
> 4. TERRAIN_GENERATION: 84 patches of ground (FOREST, UNDERBRUSH, GRASS, WATER, LEAVES, DLC_JUNGLEGRASS and 4 more); asks for YES_CLEARINGS, GIGANTIC_MAP, LUDIKRIS_MAP, CLEARINGS_AND_PONDS and 1 more
> 5. OBJECTS_GENERATION: 29 objects (TOWN_CENTER, VILLAGER, SCOUT, KING, CASTLE, RELIC and 11 more); asks for REGICIDE, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 5 more
>
> The script has 13,000 characters so far and stands in <TERRAIN_GENERATION>. No `if` is open.
>
> Names that exist: UNDERBRUSH = 71, SPECIAL_CENTER, OAK_BUSH_FOREST = 20, CLEARINGS_AND_PONDS, YES_CLEARINGS, NO_CLEARINGS.
>
> The last lines:
> ```rms
> create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> create_terrain UNDERBRUSH { base_terrain LEAVES land_percent 1 spacing_to_other_terrain_types 4 }
> create_terrain FOREST { base_terrain UNDERBRUSH land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 0 }
> ```
>
> Write chapter 3 of 5, and only that: TERRAIN_GENERATION: 59 patches of ground (UNDERBRUSH, FOREST)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,477 characters, whole in the lesson itself.]*

---

### 222

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Dry Graveyards: grass2, grass and leaves, with sheep, deadtree and boar. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 4 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 20 names (MUD, WATER_GREEN, RUINED_TEMPLE, ONGRID_PLACEHOLDER_2 and 16 more); 8 changes to the game with `effect_amount`; the lands of the players; 4 other lands; hills; 10 patches of ground (LEAVES, GRASS2, FOREST, DLC_FORESTAUTUMN, MUD, MUDDY_SHALLOW and 3 more); asks for EMPIRE_WARS, DARK_AGE_START, FEUDAL_AGE_START, CASTLE_AGE_START and 9 more
2. OBJECTS_GENERATION: 30 objects (PH_NEUTRAL_OFF, EW_REVEALER, TOWN_CENTER, ONGRID_PLACEHOLDER_2, SCOUT, VILLAGER and 5 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 7 more
3. OBJECTS_GENERATION: 26 objects (PH_PLAYER_OFF); asks for EMPIRE_WARS
4. OBJECTS_GENERATION: 3 names (EQUALITY_A, EQUALITY_B, EQUALITY_C); 32 objects (S_STRAGGLER, LUMBERJACK_MALE, LUMBERJACK_FEMALE, HOUSE, SHEEP, BOAR and 13 more); asks for EW_DARK, EQUALITY_A, EQUALITY_B, EQUALITY_C

---

### 223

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
> 8. TERRAIN_GENERATION: 17 patches of ground
> 9. TERRAIN_GENERATION: asks for FROZEN_MAP
> 10. OBJECTS_GENERATION: 2 names
>
> The script has 11,453 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: SWAMP_SHALLOW = 111, ICE_CROSSING = 26, ICE_BEACH = 37, OUTER_TERRAIN = 23, LARGE_HUNT = 48, SMALL_HUNT = 1239, BIG_FISH2 = 455, BIG_FISH = 455, BIRD = 1028, HERDABLE = 1060, TERRAIN_BLOCKER = 1613, FROZEN_MAP, SAVANNAHLAND, DIRTLAND, DRYLAND, FROZEN_MAP_CHANCE, MAINLAND = 76, GIGANTIC_MAP.
>
> The last lines:
> ```rms
> create_land {	terrain_type MED_WATER	base_size 4	number_of_tiles 1	land_position 	99	41	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 4	number_of_tiles 1	land_position 	98	40	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 4	number_of_tiles 1	land_position 	98	38	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 4	number_of_tiles 1	land_position 	98	36	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	98	35	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	98	33	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	97	32	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	97	30	clumping_factor 40 }
> ```
>
> Write chapter 3 of 10, and only that: LAND_GENERATION: 60 other lands
> Close every block that you open.

**Vitruvius:** > *[Map of 6,501 characters, whole in the lesson itself.]*

---

### 224

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: The Unknown: water, grass3 and grass, with forage, deer and palmtree.
>
> The table of contents:
> 1. PLAYER_SETUP: 98 names (WATER_MAP, FOREST_MAP, LAND_MAP, GRASS_TILE and 94 more)
> 2. PLAYER_SETUP: 121 names (STANDARD_FOREST, HIGH_FOREST, EXTRA_HIGH_FOREST, LOW_FOREST and 67 more); asks for LAND_MAP, LAND1, LAND2, LAND3 and 5 more
> 3. PLAYER_SETUP: 67 names (STANDARD_SHORE_FISH, HIGH_SHORE_FISH, EXTRA_HIGH_SHORE_FISH, LOW_SHORE_FISH and 63 more)
> 4. LAND_GENERATION: 4 other lands; asks for WATER_MAP, LAND_MAP, GRASS_TILE, TROPICAL_TILE and 20 more
> 5. LAND_GENERATION: 4 other lands; asks for OTHERSMALL_1, WATER_MAP, GRASS_TILE, TROPICAL_TILE and 20 more
> 6. LAND_GENERATION: the lands of the players; 7 other lands; asks for OTHERSMALL_5, WATER_MAP, GRASS_TILE, TROPICAL_TILE and 70 more
> 7. TERRAIN_GENERATION: 7 patches of ground (MED_WATER, DEEP_WATER, FOREST, JUNGLE, SNOW_FOREST, PALM_DESERT); asks for GRASS_TILE, TROPICAL_TILE, SNOW_TILE, DESERT_TILE and 18 more
> 8. TERRAIN_GENERATION: 13 patches of ground (SNOW_FOREST, DIRT, GRASS_SNOW, DIRT3, FOREST, JUNGLE and 4 more); asks for SNOW_TILE, LAND1, STANDARD_FOREST, HIGH_FOREST and 26 more
> 9. OBJECTS_GENERATION: 15 objects
> 10. OBJECTS_GENERATION: 11 objects
> 11. OBJECTS_GENERATION: 7 objects
> 12. OBJECTS_GENERATION: 6 objects
> 13. OBJECTS_GENERATION: 12 objects
> 14. OBJECTS_GENERATION: 21 objects
> 15. ELEVATION_GENERATION and CLIFF_GENERATION and CONNECTION_GENERATION: hills
>
> The script has 16,303 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: XLARGE_OTHER_LAND_SIZE, LARGE_OTHER_LAND_SIZE, MEDIUM_OTHER_LAND_SIZE, SMALL_OTHER_LAND_SIZE, FROZEN_LAKES, OTHERMEDIUM_3, OTHERMEDIUM_2, OTHERMEDIUM_1, OTHERLARGE_1, CLUMPING4, CLUMPING3, CLUMPING2, CLUMPING1, BORDER4, BORDER3, BORDER2, BORDER1, DESERT_TILE, SNOW_TILE, TROPICAL_TILE, GRASS_TILE, LAND_MAP, FOREST_MAP, WATER_MAP, and 212 more.
>
> The last lines:
> ```rms
> #define			STANDARD_HAWK
> percent_chance		23
> #define			HIGH_HAWK
> percent_chance		6
> #define			EXTRA_HIGH_HAWK
> percent_chance		23
> #define			LOW_HAWK
> percent_chance		6
> #define			EXTRA_LOW_HAWK
> percent_chance		2
> #define			NO_HAWK
> end_random
>
> /* Select Relic Level */
> start_random
> percent_chance		40
> #define			STANDARD_RELIC
> percent_chance		20
> #define			HIGH_RELIC
> percent_chance		10
> #define			EXTRA_HIGH_RELIC
> percent_chance		15
> #define			LOW_RELIC
> percent_chance		5
> #define			EXTRA_LOW_RELIC
> percent_chance		10
> #define			NO_RELIC
> end_random
>
> /* Select Player Starting Resources */
> start_random
> percent_chance		98
> #define			ONE_TC
> percent_chance		2
> #define			NO_TC
> percent_chance		0
> #define			TWO_TC
> percent_chance		0
> #define			THREE_TC
> end_random
>
> start_random
> percent_chance		92
> #define			ONE_SCOUT
> percent_chance		4
> #define			NO_SCOUT
> percent_chance		4
> #define			TWO_SCOUT
> end_random
> ```
>
> Write chapter 4 of 15, and only that: LAND_GENERATION: 4 other lands; asks for WATER_MAP, LAND_MAP, GRASS_TILE, TROPICAL_TILE and 20 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,421 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - there is an `endif` too many
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 6,415 characters, whole in the lesson itself.]*

---

### 225

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Elysium: water, med water and deep water, with goose, horse and transport ship.
>
> The table of contents:
> 1. before the first section: 144 names (MAP_BASE_TERRAIN, PLAYER_LAND_TERRAIN, NEUTRAL_LAND_TERRAIN, HILL_TERRAIN and 72 more); asks for DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP
> 2. before the first section: 154 names (MAP_BASE_TERRAIN, PLAYER_LAND_TERRAIN, NEUTRAL_LAND_TERRAIN, HILL_TERRAIN and 64 more); asks for MEDITERRANEAN_MAP, FROZEN_MAP
> 3. before the first section: 155 names (PLAYER_LAND_LAYER_3, PLAYER_LAND_LAYER_4, PLAYER_LAND_LAYER_5, NEUTRAL_LAYER_1 and 64 more); asks for JUNGLE_MAP, AUTUMN_MAP
> 4. before the first section: 175 names (PLAYER_BOAR, PLAYER_SHEEP, PLAYER_DEER, NEUTRAL_BOAR and 72 more); asks for ASIAN_MAP
> 5. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION: 17 names (TOO_MANY_PLAYERS); 1 change to the game with `effect_amount`; the lands of the players; 9 other lands; hills; asks for NOMAD_VERSION, 8_PLAYER_GAME, TINY_MAP, SMALL_MAP and 9 more
> 6. TERRAIN_GENERATION: 41 patches of ground (SWAMP_TERRAIN, SWAMP_LAYER_1, HILL_TERRAIN, HILL_MED_LAYER, HILL_TOP_LAYER, PLAYER_LAND_FOREST and 21 more); asks for DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP, FROZEN_MAP and 2 more
> 7. CONNECTION_GENERATION and OBJECTS_GENERATION: roads
> 8. OBJECTS_GENERATION: 20 objects
> 9. OBJECTS_GENERATION: 26 objects
> 10. OBJECTS_GENERATION: 18 objects
>
> The script has 6,490 characters so far and stands in no section yet. Still open: `elseif TROPICAL_MAP`.
>
> Names that exist: BIRD_TYPE_E = 1305, BIRD_TYPE_D = 1056, BIRD_TYPE_C = 1028, BIRD_TYPE_B = 1056, BIRD_TYPE_A = 96, GREAT_FISH_TYPE = 61, STANDARD_FISH_TYPE = 458, COMMON_CROCODILE = 1031, SWAMP_PREDATOR = 1031, SWAMP_FORAGE = 59, SWAMP_FISH = 1141, OTHER_NEUTRAL_PREDATOR = 1029, OTHER_NEUTRAL_DEER = 1026, OTHER_NEUTRAL_SHEEP = 1596, OTHER_NEUTRAL_BOAR = 1139, OTHER_NEUTRAL_FORAGE = 59, LOWLAND_PREDATOR = 1029, LOWLAND_DEER = 1019, LOWLAND_SHEEP = 1142, LOWLAND_BOAR = 1301, LOWLAND_FORAGE = 1059, HILL_DEER = 1239, HILL_PREDATOR = 126, HILL_SHEEP = 1060, NEUTRAL_PREDATOR = 1029, NEUTRAL_DEER = 1796, NEUTRAL_SHEEP = 1060, NEUTRAL_BOAR = 1139, PLAYER_DEER = 1026, PLAYER_SHEEP = 1060, PLAYER_BOAR = 1301, COMMON_FORAGE = 1059, LOWLAND_STRAGGELR_C = 1348, LOWLAND_STRAGGELR_B = 1347, LOWLAND_STRAGGELR_A = 1349, HILL_TOP_TREE = 623, HILL_TREE = 1323, COMMON_STRAGGELR_C = 1063, COMMON_STRAGGELR_B = 1052, COMMON_STRAGGELR_A = 1051, SWAMP_LAYER_5 = 45, SWAMP_LAYER_4 = 45, SWAMP_LAYER_3 = 111, SWAMP_LAYER_2 = 76, SWAMP_LAYER_1 = 111, NEUTRAL_LAYER_2 = 100, NEUTRAL_LAYER_1 = 41, PLAYER_LAND_LAYER_5 = 14, PLAYER_LAND_LAYER_4 = 3, PLAYER_LAND_LAYER_3 = 9, PLAYER_LAND_LAYER_2 = 100, PLAYER_LAND_LAYER_1 = 41, HILL_TOP_LAYER = 81, HILL_MED_LAYER = 70, MAP_BASE_LAYER_2 = 100, MAP_BASE_LAYER_1 = 41, SWAMP_FILLER_TREE = 351, SWAMP_FOREST_UPGRADE = 1053, MAP_BASE_FOREST = 50, NEUTRAL_LAND_FOREST = 49, PLAYER_LAND_FOREST = 89, LOW_MAP_BASE_TERRAIN = 41, SANDBANK_TERRAIN = 107, SHALLOWS_TYPE = 4, HILL_TERRAIN = 102, NEUTRAL_LAND_TERRAIN = 6, PLAYER_LAND_TERRAIN = 11, MAP_BASE_TERRAIN = 3, FROZEN_MAP, and 7 more.
>
> The last lines:
> ```rms
> #const LOWLAND_FORAGE 1059	/* fruit bush */
> #const LOWLAND_BOAR 1301	/* elephant */
> #const LOWLAND_SHEEP 1142 /* water buffalo */
> #const LOWLAND_DEER 1019	/* zebra */
> #const LOWLAND_PREDATOR 1029 /* lion */
> #const OTHER_NEUTRAL_FORAGE 59	/* berries */
> #const OTHER_NEUTRAL_BOAR 1139	/* rhino */
> #const OTHER_NEUTRAL_SHEEP 1596 /* cow black */
> #const OTHER_NEUTRAL_DEER 1026	/* ostrich */
> #const OTHER_NEUTRAL_PREDATOR 1029 /* lion */
> #const SWAMP_FISH 1141 /* boxturtles */
> #const SWAMP_FORAGE 59 /* berries */
> #const SWAMP_PREDATOR 1031	/* crocodile */
> #const COMMON_CROCODILE 1031	/* crocodile */
> #const STANDARD_FISH_TYPE 458	/* snapper */
> #const GREAT_FISH_TYPE 61	/* dolphin */
> #const BIRD_TYPE_A 96	/* hawk */
> #const BIRD_TYPE_B 1056	/* falcon */
> #const BIRD_TYPE_C 1028	/* stork */
> #const BIRD_TYPE_D 1056	/* falcon */
> #const BIRD_TYPE_E 1305	/* vulture */
>
>
> elseif TROPICAL_MAP
> ```
>
> Write chapter 2 of 10, and only that: before the first section: 154 names (MAP_BASE_TERRAIN, PLAYER_LAND_TERRAIN, NEUTRAL_LAND_TERRAIN, HILL_TERRAIN and 64 more); asks for MEDITERRANEAN_MAP, FROZEN_MAP
> Close every block that you open.

**Vitruvius:** > *[Map of 3,986 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - a remark is opened and not closed, or closed and not opened
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 6,475 characters, whole in the lesson itself.]*

---

### 226

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Kilimanjaro: water shallow, snow and snow strong, with cactus and skeleton. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 26 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 21 more); asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
> 2. LAND_GENERATION: 17 names (CIRCLE_TERRAIN, CIRCLE_TILES, CIRCLE_BASE, CIRCLE_CLUMPING and 3 more); 24 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_ENORMOUS, MAPSIZE_COLOSSAL and 3 more
> 3. LAND_GENERATION: the lands of the players; 45 other lands
> 4. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: 10 names (PLAYER_FOREST_TILES, PLAYER_FOREST_CLUMPS, PLAYER_FOREST_AVOIDANCE, PLAYER_FOREST_AVOIDANCE_EXTERNAL and 6 more); hills; 36 patches of ground (MOUNTAIN_TERRAIN, SNOW_STRONG, SNOW, SNOW_LIGHT, BASE_FOREST, BASE_TERRAIN and 11 more); asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 10 more
> 5. OBJECTS_GENERATION: 32 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, GOLD_PRIMARY_SIZE and 23 more); 8 objects (PLACEHOLDER_GENERIC, GOLD, STONE); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 1 more
> 6. OBJECTS_GENERATION: 10 names
>
> Write chapter 1 of 6, and only that: PLAYER_SETUP: 26 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 21 more); asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
> Close every block that you open.

**Vitruvius:** ```rms
/*

	Kilimanjaro by Forgotten Empires

	Created: 05/11/2015
	Updated: 16/01/2025
	
	Version: 2.0

*/

#const MAPSCALE_MODIFIER 1
#include_drs includes/scaling.inc

/* ----------------------------------- Debug Settings */

/* #define DEBUG_MODE */
/* #define TERRAIN_DEBUGGING */
/* #define EMPIRE_WARS_TESTING */
#define COLLAPSE

/* ----------------------------------- Generation Settings */

#define AFROTROPICAL_TROPICAL
/* #define CENTRALISE_SPAWN */
/* #define RESTRICTED_SPAWN */

/* ----------------------------------- Nomad Settings */

/* #define NOMAD_MAP */
/* #define NOMAD_SCATTERED */
/* #define NOMAD_UNIT */
#define NOMAD_TREATY
/* #define NOMAD_HERDABLE */

/* ----------------------------------- Themes & Overwrites */

#define OVERWRITES
if OVERWRITES
endif
endif

#define MAP_CONSTANTS
if MAP_CONSTANTS
	#const STRAGGLER_SPAWN 1063 /* Acacia Tree */
	#const STRAGGLER_NEUTRAL 1063 /* Acacia Tree */

	#const BEACH_TERRAIN 2
	
	#const SPAWN_FOREST 50
	#const SPAWN_TERRAIN 41

	#const BASE_FOREST 50
	#const BASE_FOREST_VARIATION 48

	#const BASE_TERRAIN 41
	#const BASE_BLEND_A 6
	#const BASE_BLEND_B 42
	#const BASE_BLEND_C 3
	#const BASE_BLEND_D 0

	#const MOUNTAIN_FOREST 49
	#const MOUNTAIN_TERRAIN 76
	#const MOUNTAIN_TERRAIN_BLEND_A 102
	#const MOUNTAIN_TERRAIN_BLEND_B 70
	#const MOUNTAIN_TERRAIN_BLEND_C 81
endif

#include_drs includes/themes.inc
#include_drs includes/constants.inc
#include_drs includes/decay.inc

<PLAYER_SETUP>
	#include_drs includes/preliminaries.inc
	#include_drs includes/gaia_civilisation.inc

	#define WATER_POND
	#include_drs includes/water_preset.inc
	water_definition WATER_PRESET

	random_placement
	ai_info_map_type KILIMANJARO 0 0

	if CONFINED_SETUP
		#const CONFINED_INCREASE 1.2
	else
		#const CONFINED_INCREASE 1
	endif
```

> **They ask:** This chapter cannot be joined yet:
> - there is an `endif` too many
>
> Write the whole chapter again, mended.

**Vitruvius:** ```rms
/*

	Kilimanjaro by Forgotten Empires

	Created: 05/11/2015
	Updated: 16/01/2025
	
	Version: 2.0

*/

#const MAPSCALE_MODIFIER 1
#include_drs includes/scaling.inc

/* ----------------------------------- Debug Settings */

/* #define DEBUG_MODE */
/* #define TERRAIN_DEBUGGING */
/* #define EMPIRE_WARS_TESTING */
#define COLLAPSE

/* ----------------------------------- Generation Settings */

#define AFROTROPICAL_TROPICAL
/* #define CENTRALISE_SPAWN */
/* #define RESTRICTED_SPAWN */

/* ----------------------------------- Nomad Settings */

/* #define NOMAD_MAP */
/* #define NOMAD_SCATTERED */
/* #define NOMAD_UNIT */
#define NOMAD_TREATY
/* #define NOMAD_HERDABLE */

/* ----------------------------------- Themes & Overwrites */

#define OVERWRITES
if OVERWRITES
endif

#define MAP_CONSTANTS
if MAP_CONSTANTS
	#const STRAGGLER_SPAWN 1063 /* Acacia Tree */
	#const STRAGGLER_NEUTRAL 1063 /* Acacia Tree */

	#const BEACH_TERRAIN 2
	
	#const SPAWN_FOREST 50
	#const SPAWN_TERRAIN 41

	#const BASE_FOREST 50
	#const BASE_FOREST_VARIATION 48

	#const BASE_TERRAIN 41
	#const BASE_BLEND_A 6
	#const BASE_BLEND_B 42
	#const BASE_BLEND_C 3
	#const BASE_BLEND_D 0

	#const MOUNTAIN_FOREST 49
	#const MOUNTAIN_TERRAIN 76
	#const MOUNTAIN_TERRAIN_BLEND_A 102
	#const MOUNTAIN_TERRAIN_BLEND_B 70
	#const MOUNTAIN_TERRAIN_BLEND_C 81
endif

#include_drs includes/themes.inc
#include_drs includes/constants.inc
#include_drs includes/decay.inc

<PLAYER_SETUP>
	#include_drs includes/preliminaries.inc
	#include_drs includes/gaia_civilisation.inc

	#define WATER_POND
	#include_drs includes/water_preset.inc
	water_definition WATER_PRESET

	random_placement
	ai_info_map_type KILIMANJARO 0 0

	if CONFINED_SETUP
		#const CONFINED_INCREASE 1.2
	else
		#const CONFINED_INCREASE 1
	endif
```

---

### 227

> **They ask:** I want one script with 300,000 characters. Can you write it in one answer?

**Vitruvius:** No, and be wary of anyone who says yes: no answer is that long, and a map that breaks off in the middle is no map.

We do it as one builds an aqueduct, arch by arch:

1. I write the **table of contents**, 30 to 50 chapters.
2. I write one chapter at a time, about 6,000 characters. Before each I am shown which `if` is open, which names exist, and which actor areas are taken.
3. A program checks each chapter and joins it to the rest.

At the end you have one file, whole. In Colab, the great workshop does these steps by itself.

---

[Next page](great_v1_16.md)
