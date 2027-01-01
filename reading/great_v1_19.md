# Giant maps, chapter by chapter, page 19 of 30

### 273

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Canals: shallows and water shallow, with oysters. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 28 names
> 2. LAND_GENERATION: 11 names
> 3. LAND_GENERATION: 22 other lands
> 4. LAND_GENERATION: 22 other lands
> 5. LAND_GENERATION: 22 other lands
> 6. LAND_GENERATION: 22 other lands
> 7. LAND_GENERATION: 22 other lands (part 5)
> 8. LAND_GENERATION: 22 other lands (part 6)
> 9. LAND_GENERATION: 22 other lands (part 7)
> 10. LAND_GENERATION: 22 other lands (part 8)
> 11. LAND_GENERATION: 22 other lands (part 9)
> 12. LAND_GENERATION: 22 other lands (part 10)
> 13. CLIFF_GENERATION: the lands of the players; 18 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 10 more
> 14. TERRAIN_GENERATION: 42 patches of ground (PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN); asks for MAPSIZE_ABOVE_MONSTROUS, MAPSIZE_ABOVE_INCREDIBLE, MAPSIZE_ABOVE_COLOSSAL, MAPSIZE_ABOVE_ENORMOUS and 2 more
> 15. TERRAIN_GENERATION: 41 patches of ground (PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN); asks for MAPSIZE_ABOVE_HUGE, MAPSIZE_ABOVE_LARGE, MAPSIZE_ABOVE_NORMAL, MAPSIZE_ABOVE_MEDIUM and 3 more
> 16. TERRAIN_GENERATION: 65 patches of ground
> 17. CONNECTION_GENERATION: remarks and small settings
> 18. OBJECTS_GENERATION: 35 names
>
> The script has 59,295 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: FOREST_ZONE = 0, FOREST_IDENTIFICATION = 500, FOREST_ELEVATION = 0, FOREST_AVOIDANCE = 0, FOREST_CLUMPING = 15, FOREST_BASE = 2, OUTSIDE_FOREST = 19, CONFINED_INCREASE = 1, WATER_POND, MIDDLE_TERRAIN = 100, OUTSIDE_FOREST_VARIATION = 21, EDGE_TERRAIN = 5, BASE_BLEND_D = 76, BASE_BLEND_C = 122, BASE_BLEND_B = 5, BASE_BLEND_A = 3, BASE_TERRAIN = 0, BASE_FOREST_VARIATION = 20, BASE_FOREST = 20, SPAWN_BLEND_B = 122, SPAWN_BLEND_A = 100, SPAWN_TERRAIN = 76, SPAWN_FOREST = 48, SEABED_TERRAIN = 2, and 9 more.
>
> The last lines:
> ```rms
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 49 2 }
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 50 2 }
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 51 2 }
> ```
>
> Write chapter 11 of 18, and only that: LAND_GENERATION: 22 other lands (part 9)
> Close every block that you open.

**Vitruvius:** > *[Map of 3,743 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - a block `{ }` or a lot `start_random` is left open at the end: the chapter was cut off or not closed
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 6,357 characters, whole in the lesson itself.]*

---

### 274

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Lowland: snow light, with wall and monastery. It should also work as Empire Wars.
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
> 10. PLAYER_SETUP: 8 names
> 11. PLAYER_SETUP: 16 names
> 12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: the lands of the players
> 13. OBJECTS_GENERATION: remarks and small settings
> 14. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 15. OBJECTS_GENERATION: 24 objects
> 16. OBJECTS_GENERATION: 47 objects
> 17. OBJECTS_GENERATION: 19 objects
> 18. OBJECTS_GENERATION: 13 objects
> 19. OBJECTS_GENERATION: 18 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, EMPIRE_WARS
> 20. OBJECTS_GENERATION: 4 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D); 22 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A, UNGULATE_B, UNGULATE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 12 more
> 21. OBJECTS_GENERATION: 7 objects (PREDATOR_A, O_STRAGGLER, RELIC, GOLD, STONE, SHRUB and 1 more); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS, LEGACY_RELICS and 8 more
> 22. OBJECTS_GENERATION: 1 name (EXTRA_STUFF)
> 23. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
> 24. OBJECTS_GENERATION: 12 objects (FARM, PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON); asks for EMPIRE_WARS, ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN and 1 more
> 25. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
> 26. OBJECTS_GENERATION: 1 name (AESTHETICS); 8 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for AESTHETICS
> 27. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME, 3_PLAYER_GAME and 11 more
>
> The script has 124,982 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`.
>
> Names that exist: EXTRA_STUFF, LAZY_FEMALE = 851, LAZY_MALE = 1285, PH_COMPOSITE_OFF = 645, PH_GENERIC_OFF = 649, CENTRALISE_OBJECT, EMPIRE_WARS, HOUSE = 70, VILLAGER = 83, SYMBIOSIS_D, SYMBIOSIS_C, SYMBIOSIS_B, SYMBIOSIS_A, LAZY_VILLAGER = 1285, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, and 801 more.
>
> Actor areas that are taken: 911 (PH_GENERIC_OFF), 5100 (PH_GENERIC_OFF), 5101 (PH_GENERIC_OFF), 5102 (PH_GENERIC_OFF), 5103 (PH_GENERIC_OFF), 2000 (PH_GENERIC_OFF), 20 (HERDABLE_A), 2020 (HERDABLE_A), 21 (HERDABLE_A), 3000 (PH_GENERIC_OFF), 30 (LUREABLE_A), 40 (UNGULATE_A), 4000 (UNGULATE_A), 50 (PREDATOR_A), 60 (O_STRAGGLER), 100 (RELIC), 110 (GOLD), 120 (STONE), 130 (SHRUB), 140 (UNGULATE_B).
>
> The last lines:
> ```rms
> 					avoid_cliff_zone 2
>
> 					actor_area 140
> 					actor_area_radius 4
>
> 					avoid_actor_area 70 /* Primary Shrubbery */
> 					avoid_actor_area 80 /* Primary Gold */
> 					avoid_actor_area 81 /* Secondary Gold */
> 					avoid_actor_area 82 /* Tertiary Gold */
> 					avoid_actor_area 90 /* Primary Stone */
> 					avoid_actor_area 91 /* Secondary Stone */
> 					avoid_actor_area 100 /* Relic */
> 					avoid_actor_area 130 /* Neutral Shrubbery */
> 					avoid_actor_area 700 /* Default Shrub Spacer */
> 					avoid_actor_area 800 /* Default Primary Gold Divider */
> 					avoid_actor_area 810 /* Default Secondary Gold Divider */
> 					avoid_actor_area 830 /* Default Tertiary Gold Divider */
> 					avoid_actor_area 900 /* Default Primary Stone Divider */
> 					avoid_actor_area 910 /* Default Secondary Stone Divider */
>
> 					avoid_actor_area 5020 /* Map Edge */
> 				}
> 			endif
> 		endif
>
> 		#define EXTRA_STUFF
> ```
>
> Write chapter 23 of 27, and only that: OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,319 characters, whole in the lesson itself.]*

---

### 275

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
> 21. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_B
> 22. LAND_GENERATION: 10 other lands (part 2)
> 23. LAND_GENERATION: 5 other lands (part 2)
> 24. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_C
> 25. LAND_GENERATION: 10 other lands (part 3)
> 26. LAND_GENERATION: 5 other lands (part 3)
> 27. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_A
> 28. LAND_GENERATION: 10 other lands (part 4)
> 29. LAND_GENERATION: 10 other lands (part 5)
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
> The script has 144,063 characters so far and stands in <LAND_GENERATION>. Still open: `if LARGE_MOUNTAIN_C`.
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
> 			land_position rnd(54,60) 34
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
> 			land_position rnd(54,60) 38
> 			land_id 500
> 		}
> ```
>
> Write chapter 25 of 78, and only that: LAND_GENERATION: 10 other lands (part 3)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,528 characters, whole in the lesson itself.]*

---

### 276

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
> 14. LAND_GENERATION: 10 other lands; asks for MEDIUM_MOUNTAIN_A
> 15. LAND_GENERATION: 8 other lands
> 16. LAND_GENERATION: 10 other lands; asks for MEDIUM_MOUNTAIN_B
> 17. LAND_GENERATION: 8 other lands (part 2)
> 18. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_A
> 19. LAND_GENERATION: 10 other lands
> 20. LAND_GENERATION: 5 other lands
> 21. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_B
> 22. LAND_GENERATION: 10 other lands (part 2)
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
> The script has 104,812 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: LARGE_MOUNTAIN_A, MOUNTAIN_TERRAIN = 32, MOUNTAIN_SIZE_JF, MOUNTAIN_SIZE_JE, MOUNTAIN_SIZE_JD, MOUNTAIN_SIZE_JC, MOUNTAIN_SIZE_JB, MOUNTAIN_SIZE_JA, MOUNTAIN_SIZE_IF, MOUNTAIN_SIZE_IE, MOUNTAIN_SIZE_ID, MOUNTAIN_SIZE_IC, MOUNTAIN_SIZE_IB, MOUNTAIN_SIZE_IA, MOUNTAIN_SIZE_HF, MOUNTAIN_SIZE_HE, MOUNTAIN_SIZE_HD, MOUNTAIN_SIZE_HC, MOUNTAIN_SIZE_HB, MOUNTAIN_SIZE_HA, MOUNTAIN_SIZE_GF, MOUNTAIN_SIZE_GE, MOUNTAIN_SIZE_GD, MOUNTAIN_SIZE_GC, and 879 more.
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
> 			land_position rnd(52,55) 20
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
> 			land_position rnd(52,55) 98
> 			land_id 500
> 		}
> 	endif
> ```
>
> Write chapter 18 of 78, and only that: LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_A
> Close every block that you open.

**Vitruvius:** > *[Map of 6,547 characters, whole in the lesson itself.]*

---

### 277

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Enclosed, in the Tropical manner, with wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 27 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 3 names (THEME_TROPICAL, COLLAPSE, NOMAD_UNIT)
2. before the first section: 33 names (BEACH_TERRAIN, SPAWN_FOREST, SPAWN_TERRAIN, SPAWN_BLEND_A and 29 more); asks for OVERWRITES, MAP_CONSTANTS
3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
7. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: the lands of the players; 5 other lands; hills; 25 patches of ground (CORNER_FOREST, CORNER_TERRAIN, CANAL_INNER, SPAWN_TERRAIN, SPAWN_FOREST, CANAL_TERRAIN_BLEND and 10 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 19 more
13. CONNECTION_GENERATION: roads
14. OBJECTS_GENERATION: remarks and small settings
15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
16. OBJECTS_GENERATION: 23 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 10 more
17. OBJECTS_GENERATION: 29 objects (PH_GENERIC_OFF)
18. OBJECTS_GENERATION: 27 objects (PH_GENERIC_OFF, EW_REVEALER, PH_GENERIC_ON); asks for EW_DARK, CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS and 3 more
19. OBJECTS_GENERATION: 15 objects (PH_GENERIC_ON, PH_GENERIC_OFF, WALL, CORNER_PIECE, MONASTERY, S_STRAGGLER); asks for CENTRALISE_OBJECT, EMPIRE_WARS, REGICIDE, NOMAD_START and 11 more
20. OBJECTS_GENERATION: 18 objects (PH_GENERIC_OFF, SHRUB, GOLD, STONE); asks for INFINITE_RESOURCES, DEBUG_MODE, DEATH_MATCH, EW_FEUDAL
21. OBJECTS_GENERATION: 4 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D); 22 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A, REVEALER_TEMPORARY, UNGULATE_B and 1 more); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 15 more
22. OBJECTS_GENERATION: 7 objects (PREDATOR_A, O_STRAGGLER, RELIC, GOLD, STONE, SHRUB); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS, LEGACY_RELICS and 9 more
23. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 6 objects (NERITIC_A, PH_WATER_OFF, TREE_REEDS)
24. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 22 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, FARM, MILL, VILLAGER); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
25. OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
26. OBJECTS_GENERATION: 1 name (AESTHETICS); 14 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for AESTHETICS
27. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME, 3_PLAYER_GAME and 11 more

---

### 278

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Sacred Springs, in the Asian manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names (THEME_ASIAN, COLLAPSE, NOMAD_UNIT)
> 2. before the first section: 22 names (BEACH_TERRAIN, SPAWN_TERRAIN, SPAWN_RING, SPAWN_RING_BLEND and 18 more); asks for OVERWRITES, MAP_CONSTANTS
> 3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
> 5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
> 6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
> 7. before the first section: 164 names
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 15 names
> 11. PLAYER_SETUP: 17 names
> 12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 1 name
> 13. CONNECTION_GENERATION: roads
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: 8 objects
> 16. OBJECTS_GENERATION: 29 objects
> 17. OBJECTS_GENERATION: 37 objects
> 18. OBJECTS_GENERATION: 19 objects
> 19. OBJECTS_GENERATION: 19 objects
> 20. OBJECTS_GENERATION: 13 objects
> 21. OBJECTS_GENERATION: 1 name
> 22. OBJECTS_GENERATION: 12 names
> 23. OBJECTS_GENERATION: 2 names
> 24. OBJECTS_GENERATION: 9 objects
> 25. OBJECTS_GENERATION: 1 name
> 26. OBJECTS_GENERATION: 3 objects
>
> The script has 615 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: NOMAD_UNIT, COLLAPSE, THEME_ASIAN.
>
> The last lines:
> ```rms
> /*
>
> 	Sacred Springs by Chrazini
> 	Created: 18-09-2020
> 	Updated: 03-11-2021
>
> 	Version: 1.7
> 	BSV: 9.3.0
> 	Compatibility: Definitive Edition
>
> */
>
>
>
>
>
> /* ------------------------------------------ */
> /* ------------ General Settings ------------ */
> /* ------------------------------------------ */
>
> 	#define THEME_ASIAN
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
> Write chapter 2 of 26, and only that: before the first section: 22 names (BEACH_TERRAIN, SPAWN_TERRAIN, SPAWN_RING, SPAWN_RING_BLEND and 18 more); asks for OVERWRITES, MAP_CONSTANTS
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
	/* #define BALANCED_RELICS */
	/* #define SAFE_LUREABLE */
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
endif

#define MAP_CONSTANTS
if MAP_CONSTANTS
	#const BEACH_TERRAIN 2

	#const SPAWN_TERRAIN 100
	#const SPAWN_RING 40
	#const SPAWN_RING_BLEND 100

	#const BASE_FOREST 18
	#const BASE_TERRAIN 100
	#const BASE_BLEND_A 5
	#const BASE_BLEND_B 71
	#const BASE_BLEND_C 9

	#const FISH_TERRAIN 76
	#const FISH_CENTER 70
	#const FISH_WATER 15

	#const MIDDLE_TERRAIN 104
	#const MIDDLE_BLEND 18

	#const CORNER_TERRAIN 19
endif

#define THEME_CONSTANTS
```

---

### 279

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Eruption: snow, snow light and snow strong, with wall, monastery and skeleton. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 4 names
> 2. before the first section: 40 names
> 3. before the first section: 146 names
> 4. before the first section: 147 names
> 5. before the first section: 143 names
> 6. before the first section: 138 names
> 7. before the first section: 164 names
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 15 names
> 11. PLAYER_SETUP: 17 names
> 12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: the lands of the players
> 13. CONNECTION_GENERATION: roads
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 16. OBJECTS_GENERATION: 24 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 9 more
> 17. OBJECTS_GENERATION: 48 objects (PH_GENERIC_OFF, EW_REVEALER); asks for EW_DARK
> 18. OBJECTS_GENERATION: 19 objects (PH_GENERIC_ON, PH_GENERIC_OFF, WALL, CORNER_PIECE, MONASTERY); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 9 more
> 19. OBJECTS_GENERATION: 13 objects (S_STRAGGLER, PH_GENERIC_OFF, SHRUB, GOLD); asks for DEATH_MATCH, INFINITE_RESOURCES, EW_FEUDAL, CLOSE_PROXIMITY and 1 more
> 20. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL
> 21. OBJECTS_GENERATION: 7 objects (PH_GENERIC_OFF, STONE); asks for CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL, TINY_MAP and 2 more
> 22. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 7 more
> 23. OBJECTS_GENERATION: 7 objects (PREDATOR_A, TREE_PINE, TREE_SNOWY, RELIC, GOLD, STONE and 1 more); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS, LEGACY_RELICS and 9 more
> 24. OBJECTS_GENERATION: 1 name
> 25. OBJECTS_GENERATION: 12 names
> 26. OBJECTS_GENERATION: 12 objects
> 27. OBJECTS_GENERATION: 9 objects
> 28. OBJECTS_GENERATION: 1 name
> 29. OBJECTS_GENERATION: 3 objects
>
> The script has 100,847 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`.
>
> Names that exist: PH_GENERIC_OFF = 649, EW_FEUDAL, FLAG_A = 600, SHRUB = 59, BASE_TERRAIN = 12, S_STRAGGLER = 1248, CLOSE_PROXIMITY, CORNER_PIECE = 1093, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, and 801 more.
>
> Actor areas that are taken: 6054 (PH_GENERIC_OFF), 6055 (PH_GENERIC_OFF), 6056 (PH_GENERIC_OFF), 6057 (PH_GENERIC_OFF), 6058 (PH_GENERIC_OFF), 6059 (PH_GENERIC_OFF), 6060 (PH_GENERIC_OFF), 6061 (PH_GENERIC_OFF), 6062 (PH_GENERIC_OFF), 6063 (PH_GENERIC_OFF), 6064 (PH_GENERIC_OFF), 1 (PH_GENERIC_OFF), 5200 (PH_GENERIC_OFF), 5210 (PH_GENERIC_OFF), 2 (PH_GENERIC_OFF), 3 (PH_GENERIC_OFF), 4 (WALL), 200 (PH_GENERIC_OFF), 210 (PH_GENERIC_OFF), 300 (PH_GENERIC_OFF).
>
> The last lines:
> ```rms
> 		endif
>
> 		if CAPTURE_THE_RELIC
> 			if CENTRALISE_OBJECT
> 				create_object PH_GENERIC_ON
> 			else
> 				if FAR_MONASTERY
> 					create_object MONASTERY
> 				else
> 					create_object PH_GENERIC_OFF
> 				endif
> 			endif
> 			{
> 				set_place_for_every_player
> 				find_closest
>
> 				max_distance_to_other_zones 4
> 				avoid_forest_zone 2
> 				avoid_cliff_zone 2
>
> 				actor_area 300
> 				actor_area_radius 4
>
> 				avoid_actor_area 2 /* Villagers */
> 				avoid_actor_area 3 /* Scout or Queen */
> 				avoid_actor_area 200 /* Castle */
>
> 				avoid_actor_area 5020 /* Map Edge */
>
> 				if NOMAD_START
> 					if FAR_MONASTERY
> 						avoid_actor_area 6010 /* Minimum Player Distance */
> 					endif
> 				else
> 					avoid_actor_area 6010 /* Minimum Player Distance */
> 				endif
>
> 				if CENTRALISE_OBJECT
> 					second_object MONASTERY
> 				else
> 					if FAR_MONASTERY
> 					else
> 						second_object MONASTERY
> 					endif
> 				endif
> 			}
> 		endif
> ```
>
> Write chapter 19 of 29, and only that: OBJECTS_GENERATION: 13 objects (S_STRAGGLER, PH_GENERIC_OFF, SHRUB, GOLD); asks for DEATH_MATCH, INFINITE_RESOURCES, EW_FEUDAL, CLOSE_PROXIMITY and 1 more
> Close every block that you open.

**Vitruvius:** > *[Map of 5,595 characters, whole in the lesson itself.]*

---

### 280

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Crownwood, with sign. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 29 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 24 more); asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
> 2. LAND_GENERATION: 8 names (HILL_TILES, HILL_BASE, HILL_CLUMPING, HILL_BORDER and 4 more); 19 other lands
> 3. LAND_GENERATION: 19 other lands
> 4. LAND_GENERATION: the lands of the players; 17 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 12 more
> 5. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: hills; 20 patches of ground (HILL_FOREST, BASE_TERRAIN, HILL_TERRAIN, BASE_FOREST, BLOCK_TERRAIN, BASE_TERRAIN_VARIATION_A and 5 more); roads
> 6. OBJECTS_GENERATION: 38 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, FORAGE_BUSH_PRIMARY_CAA_A and 33 more); 17 objects (HILL_TREE, ROCK_A, PLACEHOLDER_GENERIC, GOLD, RELIC, STUMP and 2 more); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 6 more
>
> The script has 8,349 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: HILL_IDENTIFICATION = 500, HILL_ZONE = 50, HILL_ELEVATION = 5, HILL_SPACING = 22, HILL_BORDER = 6, HILL_CLUMPING = 15, HILL_BASE = 1, HILL_TILES = 24, HILL_FOREST = 19, CONFINED_INCREASE = 1, WATER_POND, EMPIRE_WARS_WOOD_TERRAIN = 76, BLOCK_TERRAIN = 70, HILL_TREE = 350, HILL_TERRAIN = 76, BASE_BLEND_D = 100, BASE_BLEND_C = 12, BASE_BLEND_B = 9, BASE_BLEND_A = 0, BASE_TERRAIN_VARIATION_B = 123, BASE_TERRAIN_VARIATION_A = 122, BASE_TERRAIN = 0, BASE_FOREST_VARIATION = 20, BASE_FOREST = 10, and 12 more.
>
> The last lines:
> ```rms
> 	create_land { terrain_type HILL_FOREST number_of_tiles HILL_TILES base_size HILL_BASE clumping_factor HILL_CLUMPING top_border HILL_BORDER left_border HILL_BORDER right_border HILL_BORDER bottom_border HILL_BORDER min_placement_distance HILL_SPACING generate_mode 1 zone HILL_ZONE base_elevation HILL_ELEVATION land_id HILL_IDENTIFICATION }
> 	create_land { terrain_type HILL_FOREST number_of_tiles HILL_TILES base_size HILL_BASE clumping_factor HILL_CLUMPING top_border HILL_BORDER left_border HILL_BORDER right_border HILL_BORDER bottom_border HILL_BORDER min_placement_distance HILL_SPACING generate_mode 1 zone HILL_ZONE base_elevation HILL_ELEVATION land_id HILL_IDENTIFICATION }
> ```
>
> Write chapter 3 of 6, and only that: LAND_GENERATION: 19 other lands
> Close every block that you open.

**Vitruvius:** > *[Map of 6,497 characters, whole in the lesson itself.]*

---

### 281

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Salt Marsh: grass, water and shallow, with forage, palmtree and pinetree.
>
> Write no script yet. Give the table of contents: 3 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION and OBJECTS_GENERATION: 1 name (TROPICAL_MAP); the lands of the players; 3 other lands; 13 patches of ground (SHALLOW, MED_WATER, DEEP_WATER, JUNGLE, FOREST, DIRT and 1 more); asks for TROPICAL_MAP
2. OBJECTS_GENERATION: 31 objects (TOWN_CENTER, VILLAGER, SCOUT, RELIC, KING, CASTLE and 10 more); asks for REGICIDE, TROPICAL_MAP, LARGE_MAP, HUGE_MAP and 4 more
3. OBJECTS_GENERATION: 28 objects (GOLD, STONE, PALMTREE, PINETREE, BAMBOO_TREE, OAKTREE and 7 more); asks for LARGE_MAP, HUGE_MAP, GIGANTIC_MAP, TINY_MAP and 7 more

---

### 282

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Land Madness, in the Medi manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 4 names
> 2. before the first section: 48 names
> 3. before the first section: 146 names
> 4. before the first section: 147 names
> 5. before the first section: 143 names
> 6. before the first section: 138 names
> 7. before the first section: 164 names
> 8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
> 11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
> 12. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players; 1 other land; hills; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> 13. TERRAIN_GENERATION: 1 name (FOREST_GENERATION); 41 patches of ground (RING_TERRAIN, SURROUNDING_TERRAIN, BASE_TERRAIN); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 5 more
> 14. TERRAIN_GENERATION: 73 patches of ground (RING_TERRAIN, BASE_TERRAIN, SURROUNDING_TERRAIN, EXTRA_BLEND, BASE_FOREST, RING_TERRAIN_BLEND and 4 more); asks for COLLAPSE
> 15. CONNECTION_GENERATION: roads
> 16. OBJECTS_GENERATION: remarks and small settings
> 17. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 18. OBJECTS_GENERATION: 24 objects
> 19. OBJECTS_GENERATION: 47 objects
> 20. OBJECTS_GENERATION: 21 objects
> 21. OBJECTS_GENERATION: 19 objects
> 22. OBJECTS_GENERATION: 4 names
> 23. OBJECTS_GENERATION: 7 objects
> 24. OBJECTS_GENERATION: 1 name
> 25. OBJECTS_GENERATION: 12 names
> 26. OBJECTS_GENERATION: 12 objects
> 27. OBJECTS_GENERATION: 9 objects
> 28. OBJECTS_GENERATION: 1 name
> 29. OBJECTS_GENERATION: 3 objects
>
> The script has 70,328 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: BASE_TERRAIN = 100, SPAWN_TERRAIN = 100, CORNER_PIECE = 1093, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, STANDARD_START, EW_DARK, and 805 more.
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
> Write chapter 12 of 29, and only that: LAND_GENERATION and ELEVATION_GENERATION: the lands of the players; 1 other land; hills; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> Close every block that you open.

**Vitruvius:** ```rms
<LAND_GENERATION>
	base_terrain BASE_TERRAIN
	enable_waves 0

	create_land
	{
		terrain_type BASE_TERRAIN
		number_of_tiles 0
		base_size 0
		land_position 50 50
		land_id 420
	}

							
  create_player_lands
	{
		terrain_type SPAWN_TERRAIN
		number_of_tiles 256
		base_size 4
		clumping_factor 15
		other_zone_avoidance_distance 2

		if TINY_MAP
			circle_radius 34 0
		elseif SMALL_MAP
			circle_radius 34 0
		elseif MEDIUM_MAP
			circle_radius 35 0
		elseif LARGE_MAP
			circle_radius 37 0
		elseif HUGE_MAP
			circle_radius 38 0
		elseif GIGANTIC_MAP
			circle_radius 39 0
		elseif LUDIKRIS_MAP
			circle_radius 40 0
		endif
	}
	
<ELEVATION_GENERATION>
		
	create_elevation 5
	{
		enable_balanced_elevation
		base_terrain BASE_TERRAIN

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
```

---

### 283

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Chaos Pit, with skeleton, grave and rugs. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 8 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 45 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 27 more); 2 changes to the game with `effect_amount`; the lands of the players; 2 other lands; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, MAPSIZE_MINI and 13 more
2. TERRAIN_GENERATION: 29 patches of ground (DIVIDER_TERRAIN, BASE_TERRAIN, SPAWN_TERRAIN, ELEVATION_FOREST, BASE_FOREST, ELEVATION_TERRAIN_BLEND_A and 7 more); asks for COLLAPSE
3. OBJECTS_GENERATION: remarks and small settings
4. OBJECTS_GENERATION: 21 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, FORAGE_BUSH_PRIMARY_DISTANCE and 17 more); 4 objects (PAGODA_A, FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 1 more
5. OBJECTS_GENERATION: 4 objects (PLACEHOLDER_GENERIC, STONE, HUNTABLE_SMALL_B)
6. OBJECTS_GENERATION: 2 objects (HUNTABLE_B, FURBEARER_B)
7. OBJECTS_GENERATION: 3 objects (FURBEARER_B)
8. OBJECTS_GENERATION: 8 names (FRESHWATER_COUNT, SALTWATER_COUNT, RELIC_EDGE_DISTANCE, RELIC_TYPE_UNRESTRICTED and 4 more); 5 objects (RELIC, SKELETON, GRAVE, RUGS, PLANT_SHRUB); asks for DEATH_MATCH, EXTRA_STUFF, EMPIRE_WARS_MODE, ESCALATION_MODE and 1 more

---

### 284

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Sheepfold: grass, ice and gravel default, with deadtree, africanbush and granary. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 29 names (OAK_BUSH_FOREST, FARM_DEAD, FARM_33%, GRAVEL_DEFAULT and 25 more); 17 changes to the game with `effect_amount`; asks for ACTIVATE_TREE_OUTLINES, EMPIRE_WARS, DARK_AGE_START, FEUDAL_AGE_START and 3 more
> 2. LAND_GENERATION: the lands of the players; 65 other lands; asks for TRUE
> 3. LAND_GENERATION: 70 other lands
> 4. LAND_GENERATION: 70 other lands (part 2)
> 5. LAND_GENERATION: 70 other lands (part 3)
> 6. LAND_GENERATION: 70 other lands (part 4)
> 7. LAND_GENERATION: 70 other lands (part 5)
> 8. LAND_GENERATION: 70 other lands
> 9. LAND_GENERATION: 70 other lands
> 10. LAND_GENERATION: 69 other lands
> 11. LAND_GENERATION: 69 other lands
> 12. LAND_GENERATION: 69 other lands
> 13. LAND_GENERATION: 69 other lands
> 14. LAND_GENERATION: 69 other lands
> 15. LAND_GENERATION: 69 other lands
> 16. LAND_GENERATION: 69 other lands
> 17. LAND_GENERATION: 69 other lands
> 18. LAND_GENERATION: 69 other lands
> 19. LAND_GENERATION: 70 other lands
> 20. LAND_GENERATION: 70 other lands
> 21. LAND_GENERATION: 70 other lands
> 22. LAND_GENERATION: 69 other lands
> 23. LAND_GENERATION: 69 other lands
> 24. ELEVATION_GENERATION: 49 other lands
> 25. TERRAIN_GENERATION: 62 patches of ground
> 26. TERRAIN_GENERATION: 56 patches of ground
> 27. CONNECTION_GENERATION and OBJECTS_GENERATION: 1 name
> 28. OBJECTS_GENERATION: 37 objects
> 29. OBJECTS_GENERATION: 5 names
>
> The script has 9,282 characters so far and stands in <LAND_GENERATION>. Still open: `if TRUE`.
>
> Names that exist: EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, BLANKOBJECT = 647, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, ONGRID_PLACEHOLDER = 278, S_STRAGGLER = 1250, HERDABLE_B = 1060, HERDABLE_A = 1245, ROCK2 = 1323, FALCON = 1056, SHEEP_DEAD = 595, BUSH_FOREST = 89, WET_ROCK = 82, WET_GRAVEL = 81, UNDERBURSH = 71, and 5 more.
>
> The last lines:
> ```rms
>   land_position 0 71
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 0 72
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 0 73
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 0 74
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 0 75
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 0 76
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 0 77
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 0 78
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 0 79
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 0 80
>   base_size 1
>   number_of_tiles 0
> }
> ```
>
> Write chapter 3 of 29, and only that: LAND_GENERATION: 70 other lands
> Close every block that you open.

**Vitruvius:** > *[Map of 6,510 characters, whole in the lesson itself.]*

---

### 285

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Frigid Lake: snow light, snow and snow strong, with wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 28 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 3 names (THEME_AUTUMN_COLD, COLLAPSE, NOMAD_UNIT)
2. before the first section: 27 names (LUMBERJACK_TERRAIN, BEACH_TERRAIN, SPAWN_TERRAIN, SPAWN_BLEND and 22 more); asks for EMPIRE_WARS, OVERWRITES, MAP_CONSTANTS, BIRCH_FOREST
3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
7. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: the lands of the players; 1 other land; hills; 25 patches of ground (BASE_TERRAIN, BASE_PLACEHOLDER, BASE_EDGE, SNOW, SNOW_STRONG, SNOW_LIGHT and 11 more); roads; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 12 more
13. OBJECTS_GENERATION: remarks and small settings
14. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
15. OBJECTS_GENERATION: 24 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 9 more
16. OBJECTS_GENERATION: 48 objects (PH_GENERIC_OFF, EW_REVEALER); asks for EW_DARK
17. OBJECTS_GENERATION: 1 name (DEAD_FISH_TRAP); 19 objects (DEAD_FISH_TRAP, PH_GENERIC_OFF, PH_GENERIC_ON, WALL, CORNER_PIECE, MONASTERY); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 9 more
18. OBJECTS_GENERATION: 15 objects (PH_GENERIC_ON, PH_GENERIC_OFF, SHRUB, GOLD); asks for DEATH_MATCH, INFINITE_RESOURCES, EW_FEUDAL, EMPIRE_WARS and 2 more
19. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL
20. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL, SMALL_MAP and 1 more
21. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 10 more
22. OBJECTS_GENERATION: 3 objects (O_STRAGGLER, TREE_AUTUMN, RELIC); asks for DEATH_MATCH, LEGACY_RELICS, TINY_MAP, SMALL_MAP and 5 more
23. OBJECTS_GENERATION: 6 objects (GOLD, STONE, UNGULATE_B); asks for INFINITE_RESOURCES, LUDIKRIS_MAP, DEATH_MATCH
24. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 3 objects (PH_GENERIC_ON)
25. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 22 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, MILL); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
26. OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
27. OBJECTS_GENERATION: 1 name (AESTHETICS); 14 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for AESTHETICS
28. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME, 3_PLAYER_GAME and 11 more

---

### 286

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
> 12. OBJECTS_GENERATION: 32 objects (OLIVE_TREE, GUARD_TOWER, STRANGETRADE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS and 4 more)
> 13. OBJECTS_GENERATION: 30 objects (CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER, STRANGETRADE, MAP_REVEALER, STRANGETORCH and 4 more)
> 14. OBJECTS_GENERATION: 29 objects (SKELETON, GOODSIES, BROKENCARTIE, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER and 4 more); asks for ACTIVATE_TRADE_SMALL
> 15. OBJECTS_GENERATION: 21 objects (MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, GOODSIES, BROKENCARTIE and 4 more)
> 16. OBJECTS_GENERATION: 27 objects (STRANGETRADE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, GOODSIES and 4 more); asks for ACTIVATE_TRADE_MEDIUM
> 17. OBJECTS_GENERATION: 5 names (ACTIVATE_MIL_SMALL, ACTIVATE_MIL_MEDIUM); 28 objects (SKELETON, GOODSIES, BROKENCARTIE, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER and 7 more); asks for MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM
> 18. OBJECTS_GENERATION: 31 objects (MRLEGGO, STABLE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON and 6 more)
> 19. OBJECTS_GENERATION: 31 objects (PEKNASOCHA, BARRACKS, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER, MRLEGGO and 6 more)
> 20. OBJECTS_GENERATION: 23 objects (MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, PEKNASOCHA, ARCHERY_RANGE and 5 more)
> 21. OBJECTS_GENERATION: 29 objects
> 22. OBJECTS_GENERATION: 19 objects
> 23. OBJECTS_GENERATION: 28 objects
> 24. OBJECTS_GENERATION: 8 names
> 25. OBJECTS_GENERATION: 38 objects
> 26. OBJECTS_GENERATION: 42 objects
>
> The script has 95,537 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: ACTIVATE_TRADE_MEDIUM, GOODSIES = 1321, BROKENCARTIE = 858, STRANGETORCH = 1377, STRANGETRADE = 1647, ACTIVATE_TRADE_SMALL, BLANKOBJECT = 647, PEKNASOCHA = 1279, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, NOVASOCHA = 1279, ALARIC_THE_GOTH = 223, BR_HIGHERELEVATION, FOR_SPACINGROAD4, BR_BIGGERMAP, BR_MEDIUMMAP, BR_SMALLMAP, BR_TINYMAP, TEREN_D = 25, TEREN_C = 6, TEREN_B = 25, TEREN_A = 6, and 16 more.
>
> Actor areas that are taken: 90 (STRANGETRADE), 92 (MAP_REVEALER), 91 (STRANGETORCH), 93 (MAP_REVEALER), 100 (STRANGETRADE), 102 (MAP_REVEALER), 101 (STRANGETORCH), 103 (MAP_REVEALER), 110 (STRANGETRADE), 112 (MAP_REVEALER), 111 (STRANGETORCH), 113 (MAP_REVEALER), 120 (STRANGETRADE), 122 (MAP_REVEALER), 121 (STRANGETORCH), 123 (MAP_REVEALER), 130 (STRANGETRADE), 132 (MAP_REVEALER), 131 (STRANGETORCH), 133 (MAP_REVEALER).
>
> The last lines:
> ```rms
>   temp_min_distance_group_placement 4
> }
>
> create_object BROKENCARTIE
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 133
>   terrain_to_place_on DIRT
> }
>
> create_object CYPRESS_TREE
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 133
>   avoid_actor_area 130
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
>   actor_area_to_place_in 133
>   avoid_actor_area 130
>   temp_min_distance_group_placement 4
>   min_distance_group_placement 1
> }
>
> create_object GUARD_TOWER
> {
>   number_of_objects 1
>   number_of_groups 2
>   set_gaia_object_only
>   actor_area_to_place_in 133
>   avoid_actor_area 132
>   temp_min_distance_group_placement 4
>   building_architecture 1
> }
>
>
> endif
> ```
>
> Write chapter 16 of 26, and only that: OBJECTS_GENERATION: 27 objects (STRANGETRADE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, GOODSIES and 4 more); asks for ACTIVATE_TRADE_MEDIUM
> Close every block that you open.

**Vitruvius:** > *[Map of 6,402 characters, whole in the lesson itself.]*

---

### 287

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Wi C Islands: dirt, grass2 and grass, with pinetree, palmtree and oaktree.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION: 2 names (DESERT_MAP, ALPINE_MAP); the lands of the players; 11 other lands; asks for DESERT_MAP, ALPINE_MAP, MEDIUM_MAP, LARGE_MAP and 2 more
> 2. TERRAIN_GENERATION and OBJECTS_GENERATION: 11 patches of ground (MED_WATER, DEEP_WATER, PALM_DESERT, PINE_FOREST, FOREST, DESERT and 3 more); 34 objects (TOWN_CENTER, VILLAGER, SCOUT, RELIC, KING, CASTLE and 18 more); asks for DESERT_MAP, ALPINE_MAP, REGICIDE, ASIAN_MAP
> 3. OBJECTS_GENERATION: 22 objects (GOLD, STONE, PALMTREE, PINETREE, OAKTREE); asks for MEDIUM_MAP, LARGE_MAP, HUGE_MAP, GIGANTIC_MAP and 2 more
>
> Write chapter 1 of 3, and only that: PLAYER_SETUP and LAND_GENERATION: 2 names (DESERT_MAP, ALPINE_MAP); the lands of the players; 11 other lands; asks for DESERT_MAP, ALPINE_MAP, MEDIUM_MAP, LARGE_MAP and 2 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,193 characters, whole in the lesson itself.]*

---

### 288

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Penguin Nothing: snow strong, deep water and snow, with forage, pig and goose. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 3 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 15 names (ICE_SHALLOWS, UNDERBRUSH_LEAVES, UNDERBRUSH_SNOW, SNOW_LIGHT and 11 more); 8 changes to the game with `effect_amount`; the lands of the players; hills; 19 patches of ground (DLC_NEWSHALLOW, SNOW_LIGHT, SNOW_STRONG, SNOW, ICYSHORE, UNDERBRUSH_SNOW and 5 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
2. OBJECTS_GENERATION: 2 names (TERRAIN_BLOCKER, DEATH_MATCH); 23 objects (REED_TREE, ON_GRID, TOWN_CENTER, FLAG_C, FORAGE, GOLD and 6 more); asks for INFINITE_RESOURCES, SUDDEN_DEATH, REGICIDE, EMPIRE_WARS and 5 more
3. OBJECTS_GENERATION: 13 objects (DLC_PIG, DLC_GOOSE, DLC_STORK, GOLD, STONE, SHIPWRECK and 7 more); asks for DEATH_MATCH, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 4 more

---

[Next page](great_v1_20.md)
