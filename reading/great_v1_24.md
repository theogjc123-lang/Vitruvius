# Giant maps, chapter by chapter, page 24 of 30

### 357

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
> 23. LAND_GENERATION: 5 other lands (part 2)
> 24. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_C
> 25. LAND_GENERATION: 10 other lands (part 3)
> 26. LAND_GENERATION: 5 other lands (part 3)
> 27. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_A
> 28. LAND_GENERATION: 10 other lands (part 4)
> 29. LAND_GENERATION: 10 other lands (part 5)
> 30. LAND_GENERATION: 10 other lands (part 6)
> 31. LAND_GENERATION: 10 other lands (part 7)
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
> The script has 153,865 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: ENORMOUS_MOUNTAIN_A, MOUNTAIN_TERRAIN = 32, MOUNTAIN_SIZE_JF, MOUNTAIN_SIZE_JE, MOUNTAIN_SIZE_JD, MOUNTAIN_SIZE_JC, MOUNTAIN_SIZE_JB, MOUNTAIN_SIZE_JA, MOUNTAIN_SIZE_IF, MOUNTAIN_SIZE_IE, MOUNTAIN_SIZE_ID, MOUNTAIN_SIZE_IC, MOUNTAIN_SIZE_IB, MOUNTAIN_SIZE_IA, MOUNTAIN_SIZE_HF, MOUNTAIN_SIZE_HE, MOUNTAIN_SIZE_HD, MOUNTAIN_SIZE_HC, MOUNTAIN_SIZE_HB, MOUNTAIN_SIZE_HA, MOUNTAIN_SIZE_GF, MOUNTAIN_SIZE_GE, MOUNTAIN_SIZE_GD, MOUNTAIN_SIZE_GC, and 879 more.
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
> 			land_position rnd(54,60) 94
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
> 			land_position rnd(54,60) 98
> 			land_id 500
> 		}
> 	endif
> ```
>
> Write chapter 27 of 78, and only that: LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_A
> Close every block that you open.

**Vitruvius:** > *[Map of 6,547 characters, whole in the lesson itself.]*

---

### 358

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
> 13. OBJECTS_GENERATION: 30 objects (MAP_REVEALER, PEKNASOCHA, SKELETON, GOODSIES, BROKENCARTIE, SNOWPINETREE and 3 more)
> 14. OBJECTS_GENERATION: 29 objects (STRANGETRADE, MAP_REVEALER, STRANGETORCH, PEKNASOCHA, SKELETON, GOODSIES and 3 more); asks for ACTIVATE_TRADE_SMALL
> 15. OBJECTS_GENERATION: 26 objects (BROKENCARTIE, SNOWPINETREE, GUARD_TOWER, STRANGETRADE, MAP_REVEALER, STRANGETORCH and 3 more)
> 16. OBJECTS_GENERATION: 27 objects (STRANGETRADE, MAP_REVEALER, STRANGETORCH, PEKNASOCHA, SKELETON, GOODSIES and 3 more); asks for ACTIVATE_TRADE_MEDIUM
> 17. OBJECTS_GENERATION: 5 names (ACTIVATE_MIL_SMALL, ACTIVATE_MIL_MEDIUM); 28 objects (SKELETON, GOODSIES, BROKENCARTIE, SNOWPINETREE, GUARD_TOWER, STRANGETRADE and 7 more); asks for MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM
> 18. OBJECTS_GENERATION: 32 objects (STABLE, MAP_REVEALER, FLAG_A, SKELETON, PEKNASOCHA, BARRACKS and 4 more)
> 19. OBJECTS_GENERATION: 31 objects (MRLEGGO, STABLE, MAP_REVEALER, FLAG_A, SKELETON, PEKNASOCHA and 4 more)
> 20. OBJECTS_GENERATION: 30 objects (SNOWPINETREE, GUARD_TOWER, MRLEGGO, ARCHERY_RANGE, MAP_REVEALER, FLAG_A and 4 more); asks for ACTIVATE_MIL_SMALL
> 21. OBJECTS_GENERATION: 28 objects (PEKNASOCHA, ARCHERY_RANGE, SNOWPINETREE, GUARD_TOWER, MRLEGGO, STABLE and 4 more)
> 22. OBJECTS_GENERATION: 29 objects
> 23. OBJECTS_GENERATION: 27 objects
>
> The script has 101,362 characters so far and stands in <OBJECTS_GENERATION>. Still open: `if ACTIVATE_TRADE_MEDIUM`.
>
> Names that exist: ECOCAMPTERRAIN = 6, STRANGETORCH = 1377, PEKNASOCHA = 1279, GOODSIES = 1321, BROKENCARTIE = 858, STRANGETRADE = 1647, MRLEGGO = 25, ACTIVATE_TRADE_MEDIUM, ACTIVATE_TRADE_SMALL, TEMPOBJECT = 278, BRCAMPS_ECOGRASS2, BLANKOBJECT = 647, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, NOVASOCHA = 1279, GUARD_BATTLEELEPHANT = 1132, GUARD_KARAMBIT = 1123, GUARD_AMAZONARCHER = 850, GUARD_AMAZONWARRIOR = 825, MRJAYAVIRA = 1164, MRGAJAH = 1157, MRYEKUNO = 1064, and 35 more.
>
> Actor areas that are taken: 120 (STRANGETRADE), 122 (MAP_REVEALER), 121 (STRANGETORCH), 123 (MAP_REVEALER), 130 (STRANGETRADE), 132 (MAP_REVEALER), 131 (STRANGETORCH), 133 (MAP_REVEALER), 140 (STRANGETRADE), 142 (MAP_REVEALER), 141 (STRANGETORCH), 143 (MAP_REVEALER), 150 (STRANGETRADE), 152 (MAP_REVEALER), 151 (STRANGETORCH), 153 (MAP_REVEALER), 160 (STRANGETRADE), 162 (MAP_REVEALER), 161 (STRANGETORCH), 163 (MAP_REVEALER).
>
> The last lines:
> ```rms
>   avoid_actor_area 131
>   avoid_actor_area 141
>   avoid_actor_area 151
> }
>
> create_object MAP_REVEALER
> {
>   number_of_objects 1
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 160
>   actor_area 162
>   actor_area_radius 4
> }
>
> create_object STRANGETORCH
> {
>   number_of_objects 1
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 160
>   actor_area 161
>   actor_area_radius 14
> }
>
> create_object MAP_REVEALER
> {
>   number_of_objects 1
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 160
>   actor_area 163
>   actor_area_radius 5
>   min_distance_group_placement 2
> }
>
>
> create_object PEKNASOCHA
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 162
>   avoid_actor_area 160
>   temp_min_distance_group_placement 6
>   min_distance_group_placement 1
>   terrain_to_place_on ECOCAMPTERRAIN
> }
> ```
>
> Write chapter 17 of 23, and only that: OBJECTS_GENERATION: 5 names (ACTIVATE_MIL_SMALL, ACTIVATE_MIL_MEDIUM); 28 objects (SKELETON, GOODSIES, BROKENCARTIE, SNOWPINETREE, GUARD_TOWER, STRANGETRADE and 7 more); asks for MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM
> Close every block that you open.

**Vitruvius:** > *[Map of 6,464 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - there is an `endif` too many
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 6,458 characters, whole in the lesson itself.]*

---

### 359

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Sacred Springs, in the Asian manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names (THEME_ASIAN, COLLAPSE, NOMAD_UNIT)
> 2. before the first section: 22 names (BEACH_TERRAIN, SPAWN_TERRAIN, SPAWN_RING, SPAWN_RING_BLEND and 18 more); asks for OVERWRITES, MAP_CONSTANTS
> 3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
> 5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
> 6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
> 7. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
> 8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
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
> The script has 15,213 characters so far and stands in no section yet. Still open: `if THEME_CONSTANTS`, then `elseif THEME_ASIAN`.
>
> Names that exist: COMBINE_UNGULATE, INDICATOR_SKELETON, WILDLIFE = 1356, NOMAD_SCOUT = 1356, BIRD_B = 816, BIRD_A = 1056, AQUATIC_B = 456, AQUATIC_A = 455, NERITIC_A = 1141, PREDATOR_B = 1137, PREDATOR_A = 1137, INDICATOR_GRASS, LUREABLE_B = 48, LUREABLE_A = 48, UNGULATE_B = 1239, UNGULATE_A = 65, HERDABLE_B = 1243, HERDABLE_A = 1245, SHRUB = 1059, O_STRAGGLER = 348, S_STRAGGLER = 348, TERRAIN_ROAD = 25, TERRAIN_RESTRICT = 40, TERRAIN_SHALLOWS = 4, WATER_C = 22, WATER_B = 23, WATER_A = 1, SIX_F, SIX_E, SIX_D, SIX_C, SIX_B, SIX_A, THREE_C, THREE_B, THREE_A, TWO_B, TWO_A, and 42 more.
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
> Write chapter 5 of 26, and only that: before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,506 characters, whole in the lesson itself.]*

---

### 360

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Enclosed, in the Tropical manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names (THEME_TROPICAL, COLLAPSE, NOMAD_UNIT)
> 2. before the first section: 33 names (BEACH_TERRAIN, SPAWN_FOREST, SPAWN_TERRAIN, SPAWN_BLEND_A and 29 more); asks for OVERWRITES, MAP_CONSTANTS
> 3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
> 5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
> 6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
> 7. before the first section: 164 names
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 15 names
> 11. PLAYER_SETUP: 17 names
> 12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: the lands of the players
> 13. CONNECTION_GENERATION: roads
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 16. OBJECTS_GENERATION: 23 objects
> 17. OBJECTS_GENERATION: 29 objects
> 18. OBJECTS_GENERATION: 27 objects
> 19. OBJECTS_GENERATION: 15 objects
> 20. OBJECTS_GENERATION: 18 objects
> 21. OBJECTS_GENERATION: 4 names
> 22. OBJECTS_GENERATION: 7 objects
> 23. OBJECTS_GENERATION: 1 name
> 24. OBJECTS_GENERATION: 12 names
> 25. OBJECTS_GENERATION: 11 objects
> 26. OBJECTS_GENERATION: 1 name
> 27. OBJECTS_GENERATION: 3 objects
>
> The script has 612 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: NOMAD_UNIT, COLLAPSE, THEME_TROPICAL.
>
> The last lines:
> ```rms
> /*
>
> 	Enclosed by Chrazini
> 	Created: 03-08-2021
> 	Updated: 02-12-2021
>
> 	Version: 1.3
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
> 	#define THEME_TROPICAL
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
> Write chapter 2 of 27, and only that: before the first section: 33 names (BEACH_TERRAIN, SPAWN_FOREST, SPAWN_TERRAIN, SPAWN_BLEND_A and 29 more); asks for OVERWRITES, MAP_CONSTANTS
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
	#define LEGACY_RELICS
	/* #define SAFE_LUREABLE */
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
endif

#define MAP_CONSTANTS
if MAP_CONSTANTS
	#const BEACH_TERRAIN 52

	#const SPAWN_FOREST 56
	#const SPAWN_TERRAIN 77
	#const SPAWN_BLEND_A 76
	#const SPAWN_BLEND_B 60

	#const BASE_FOREST 17
	#const BASE_TERRAIN 83
	#const BASE_BLEND_A 76
	#const BASE_BLEND_B 0
	#const BASE_BLEND_C 77

	#const CANAL_INNER 0
	#const CANAL_TERRAIN 40
	#const CANAL_TERRAIN_BLEND 0
	#const CANAL_OUTER 0

	#const CORNER_FOREST 55
	#const CORNER_TERRAIN 54
	#const CORNER_BLEND_A 83
	#const CORNER_BLEND_B 4
	#const CORNER_BLEND_C 59

	#const MIDDLE_PLACEHOLDER 0
	#const MIDDLE_TERRAIN 70

	#const PLACEHOLDER_CORNER_A 6
	#const PLACEHOLDER_CORNER_B 14
	#const PLACEHOLDER_CORNER_C 41
	#const PLACEHOLDER_CORNER_D 42
endif

#define THEME_CONSTANTS
```

---

### 361

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Elysium: water, med water and deep water, with goose, horse and transport ship.
>
> The table of contents:
> 1. before the first section: 144 names
> 2. before the first section: 154 names
> 3. before the first section: 155 names
> 4. before the first section: 175 names (PLAYER_BOAR, PLAYER_SHEEP, PLAYER_DEER, NEUTRAL_BOAR and 72 more); asks for ASIAN_MAP
> 5. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION: 17 names (TOO_MANY_PLAYERS); 1 change to the game with `effect_amount`; the lands of the players; 9 other lands; hills; asks for NOMAD_VERSION, 8_PLAYER_GAME, TINY_MAP, SMALL_MAP and 9 more
> 6. TERRAIN_GENERATION: 41 patches of ground (SWAMP_TERRAIN, SWAMP_LAYER_1, HILL_TERRAIN, HILL_MED_LAYER, HILL_TOP_LAYER, PLAYER_LAND_FOREST and 21 more); asks for DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP, FROZEN_MAP and 2 more
> 7. CONNECTION_GENERATION and OBJECTS_GENERATION: roads; 16 objects (SWAMP_FILLER_TREE, REED_TREE, VILLAGER, HORSE, KING, TRANSPORT_SHIP and 3 more); asks for FROZEN_MAP, DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP and 9 more
> 8. OBJECTS_GENERATION: 20 objects (COMMON_FORAGE, GOLD, STONE, DLC_PIG, PLAYER_BOAR, PLAYER_SHEEP and 8 more); asks for NOMAD_VERSION
> 9. OBJECTS_GENERATION: 26 objects (STONE, GOLD, HILL_SHEEP, HILL_DEER, HILL_PREDATOR, HILL_TREE and 17 more); asks for NOMAD_VERSION
> 10. OBJECTS_GENERATION: 18 objects (SWAMP_FORAGE, ONGRID_PLACEHOLDER_1, DLC_GOOSE, BOAR, SWAMP_PREDATOR, SWAMP_FOREST_UPGRADE and 9 more); asks for NOMAD_VERSION
>
> The script has 45,118 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: NEUTRAL_PREDATOR = 126, NEUTRAL_DEER = 65, NEUTRAL_SHEEP = 594, NEUTRAL_BOAR = 822, PLAYER_DEER = 65, PLAYER_SHEEP = 594, PLAYER_BOAR = 48, COMMON_FORAGE = 59, COMMON_STRAGGELR_C = 1717, COMMON_STRAGGELR_B = 350, COMMON_STRAGGELR_A = 349, PLAYER_LAND_TERRAIN = 12, MAP_BASE_TERRAIN = 9, TOO_MANY_PLAYERS, ONGRID_PLACEHOLDER_1 = 278, REED_TREE = 1350, REED_SHALLOWS = 90, BEACH_WHITE = 53, SWAMP_FOREST = 55, SWAMP_TERRAIN = 54, RIVER_TERRAIN = 58, LAKE_TERRAIN = 1, BIRD_TYPE_E = 1305, BIRD_TYPE_D = 1056, and 61 more.
>
> Actor areas that are taken: 1 (VILLAGER), 2 (HORSE), 3 (KING).
>
> The last lines:
> ```rms
> 		create_object CASTLE {
> 			set_place_for_every_player
> 			min_distance_to_players 9
> 			max_distance_to_players 11
> 			set_circular_placement
> 			min_distance_group_placement 2
> 		}
> 	endif
> 	create_object TRANSPORT_SHIP {
> 		set_place_for_every_player
> 		terrain_to_place_on DEEP_WATER
> 		min_distance_group_placement 1
> 		ignore_terrain_restrictions
> 		find_closest
> 	}
> endif
>
> create_object RELIC {
> 	min_distance_group_placement 1
> 	temp_min_distance_group_placement 25
> 	min_distance_to_players 25
> 	set_circular_placement
> 	if TINY_MAP
> 		number_of_objects rnd(5,7)
> 	elseif SMALL_MAP
> 		number_of_objects rnd(6,8)
> 	elseif MEDIUM_MAP
> 		number_of_objects rnd(7,9)
> 	elseif LARGE_MAP
> 		number_of_objects rnd(8,10)
> 	elseif HUGE_MAP
> 		number_of_objects rnd(9,11)
> 	elseif GIGANTIC_MAP
> 		number_of_objects rnd(10,14)
> 	elseif LUDIKRIS_MAP
> 		number_of_objects rnd(20,30)
> 		temp_min_distance_group_placement 49
> 	endif
> }
> ```
>
> Write chapter 8 of 10, and only that: OBJECTS_GENERATION: 20 objects (COMMON_FORAGE, GOLD, STONE, DLC_PIG, PLAYER_BOAR, PLAYER_SHEEP and 8 more); asks for NOMAD_VERSION
> Close every block that you open.

**Vitruvius:** > *[Map of 5,591 characters, whole in the lesson itself.]*

---

### 362

> **They ask:** Is a longer map a better map?

**Vitruvius:** No. Length has two honest sources: **more cases** (other modes, sizes, numbers of players) and **more variety** (several layouts, several looks). If a block serves neither, it only makes your map slower and harder to mend. A fine Arabia fits into 15,000 characters.

---

### 363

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
> 16. OBJECTS_GENERATION: 23 objects
> 17. OBJECTS_GENERATION: 29 objects
> 18. OBJECTS_GENERATION: 27 objects
> 19. OBJECTS_GENERATION: 15 objects (PH_GENERIC_ON, PH_GENERIC_OFF, WALL, CORNER_PIECE, MONASTERY, S_STRAGGLER); asks for CENTRALISE_OBJECT, EMPIRE_WARS, REGICIDE, NOMAD_START and 11 more
> 20. OBJECTS_GENERATION: 18 objects (PH_GENERIC_OFF, SHRUB, GOLD, STONE); asks for INFINITE_RESOURCES, DEBUG_MODE, DEATH_MATCH, EW_FEUDAL
> 21. OBJECTS_GENERATION: 4 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D); 22 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A, REVEALER_TEMPORARY, UNGULATE_B and 1 more); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 15 more
> 22. OBJECTS_GENERATION: 7 objects (PREDATOR_A, O_STRAGGLER, RELIC, GOLD, STONE, SHRUB); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS, LEGACY_RELICS and 9 more
> 23. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 6 objects (NERITIC_A, PH_WATER_OFF, TREE_REEDS)
> 24. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 22 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, FARM, MILL, VILLAGER); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
> 25. OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
> 26. OBJECTS_GENERATION: 1 name (AESTHETICS); 14 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for AESTHETICS
> 27. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME, 3_PLAYER_GAME and 11 more
>
> The script has 125,324 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`.
>
> Names that exist: PH_WATER_OFF = 630, TREE_REEDS = 1350, AQUATIC_B = 456, AQUATIC_A = 457, NERITIC_A = 69, BEACH_TERRAIN = 52, SYMBIOSIS_D, SYMBIOSIS_C, SYMBIOSIS_B, SYMBIOSIS_A, CORNER_PIECE = 1093, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, and 813 more.
>
> Actor areas that are taken: 902 (PH_GENERIC_OFF), 900 (PH_GENERIC_OFF), 901 (PH_GENERIC_OFF), 5100 (PH_GENERIC_OFF), 5101 (PH_GENERIC_OFF), 5102 (PH_GENERIC_OFF), 5103 (PH_GENERIC_OFF), 2000 (PH_GENERIC_OFF), 20 (HERDABLE_A), 21 (HERDABLE_A), 22 (HERDABLE_A), 30 (LUREABLE_A), 4000 (PH_GENERIC_OFF), 40 (UNGULATE_A), 50 (PREDATOR_A), 60 (O_STRAGGLER), 100 (RELIC), 110 (GOLD), 120 (STONE), 130 (SHRUB).
>
> The last lines:
> ```rms
> 				avoid_actor_area 81 /* Secondary Gold */
> 				avoid_actor_area 82 /* Tertiary Gold */
> 				avoid_actor_area 90 /* Primary Stone */
> 				avoid_actor_area 91 /* Secondary Stone */
> 				avoid_actor_area 100 /* Relic */
> 				avoid_actor_area 110 /* Neutral Gold */
> 				avoid_actor_area 120 /* Neutral Stone */
> 				avoid_actor_area 130 /* Neutral Shrubbery */
> 				avoid_actor_area 700 /* Default Shrub Spacer */
> 				avoid_actor_area 800 /* Default Primary Gold Divider */
> 				avoid_actor_area 810 /* Default Secondary Gold Divider */
> 				avoid_actor_area 830 /* Default Tertiary Gold Divider */
> 				avoid_actor_area 900 /* Default Primary Stone Divider */
> 				avoid_actor_area 910 /* Default Secondary Stone Divider */
>
> 				avoid_actor_area 5020 /* Map Edge */
> 				avoid_actor_area 5040 /* Rock Canal */
> 				avoid_actor_area 5050 /* Beach Terrain */
> 			}
> 		endif
> ```
>
> Write chapter 23 of 27, and only that: OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 6 objects (NERITIC_A, PH_WATER_OFF, TREE_REEDS)
> Close every block that you open.

**Vitruvius:** ```rms
		create_object NERITIC_A
		{
			number_of_objects 4096
			temp_min_distance_group_placement 26

			actor_area 400
			actor_area_radius 6

			avoid_actor_area 70 /* Primary Shrubbery */
			avoid_actor_area 700 /* Default Shrub Spacer */
		}

		create_object NERITIC_A
		{
			number_of_objects 4096
			temp_min_distance_group_placement 12

			actor_area 401
			actor_area_radius 2

			avoid_actor_area 70 /* Primary Shrubbery */
			avoid_actor_area 400 /* Neritic */
			avoid_actor_area 700 /* Default Shrub Spacer */
		}

		create_object PH_WATER_OFF
		{
			second_object AQUATIC_A
			number_of_objects 8192
			min_distance_to_players 8
			temp_min_distance_group_placement 10

			max_distance_to_other_zones 5
			avoid_forest_zone 2
			avoid_cliff_zone 2

			actor_area 410
			actor_area_radius 4
			
			actor_area_to_place_in 8000 /* Edge Avoidance - AAMF */
		}

		create_object PH_WATER_OFF
		{
			second_object AQUATIC_B
			number_of_objects 8192
			min_distance_to_players 8
			temp_min_distance_group_placement 10

			max_distance_to_other_zones 5
			avoid_forest_zone 2
			avoid_cliff_zone 2

			actor_area 411
			actor_area_radius 2

			avoid_actor_area 410 /* Aquatic A */

			actor_area_to_place_in 8000 /* Edge Avoidance - AAMF */
		}

		create_object TREE_REEDS
		{
			number_of_objects 1024
			min_distance_to_players 16
			temp_min_distance_group_placement 36
			terrain_to_place_on BEACH_TERRAIN

			max_distance_to_other_zones 4
			avoid_forest_zone 2
			avoid_cliff_zone 2

			actor_area 420
			actor_area_radius 2
		}

		create_object TREE_REEDS
		{
			number_of_objects 1024
			min_distance_to_players 16
			temp_min_distance_group_placement 16
			terrain_to_place_on BEACH_TERRAIN

			max_distance_to_other_zones 4
			avoid_forest_zone 2
			avoid_cliff_zone 2

			actor_area 421
			actor_area_radius 2

			avoid_actor_area 420 /* Reeds */
		}

		#define EXTRA_STUFF
```

---

### 364

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Marketplace: snow light, with wall, monastery and market. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 4 names (THEME_MEDI, THEME_AUTUMN, COLLAPSE, NOMAD_UNIT); asks for ANTIQUITY_MODE
> 2. before the first section: 44 names (LUMBERJACK_TERRAIN, BEACH_TERRAIN, SPAWN_FOREST, SPAWN_TERRAIN and 22 more); asks for OVERWRITES, MAP_CONSTANTS, THEME_MEDI
> 3. before the first section: 146 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 4. before the first section: 147 names (WATER_C, TERRAIN_SHALLOWS, TERRAIN_RESTRICT, TERRAIN_ROAD and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 10 more
> 5. before the first section: 143 names (HERDABLE_A, HERDABLE_B, UNGULATE_A, UNGULATE_B and 23 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
> 6. before the first section: 138 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_MANGROVE and 10 more
> 7. before the first section: 164 names
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 8 names
> 11. PLAYER_SETUP: 16 names
> 12. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players
> 13. TERRAIN_GENERATION: 64 patches of ground
> 14. CONNECTION_GENERATION: roads
> 15. OBJECTS_GENERATION: remarks and small settings
> 16. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 17. OBJECTS_GENERATION: 24 objects
> 18. OBJECTS_GENERATION: 46 objects
> 19. OBJECTS_GENERATION: 19 objects
> 20. OBJECTS_GENERATION: 15 objects
> 21. OBJECTS_GENERATION: 12 objects
> 22. OBJECTS_GENERATION: 13 objects
> 23. OBJECTS_GENERATION: 4 names
> 24. OBJECTS_GENERATION: 6 objects
> 25. OBJECTS_GENERATION: 13 names
> 26. OBJECTS_GENERATION: 14 objects
> 27. OBJECTS_GENERATION: 1 name
> 28. OBJECTS_GENERATION: 3 objects
>
> The script has 712 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: THEME_MEDI, NOMAD_UNIT, COLLAPSE, THEME_AUTUMN.
>
> The last lines:
> ```rms
> /*
>
> 	Marketplace by Chrazini
> 	Created: 20-04-2021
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
>
> /* ------------------------------------------ */
> /* ------------ General Settings ------------ */
> /* ------------------------------------------ */
> 	if ANTIQUITY_MODE
> 		#define THEME_MEDI
> 	else
> 		#define THEME_AUTUMN
> 	endif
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
> Write chapter 2 of 28, and only that: before the first section: 44 names (LUMBERJACK_TERRAIN, BEACH_TERRAIN, SPAWN_FOREST, SPAWN_TERRAIN and 22 more); asks for OVERWRITES, MAP_CONSTANTS, THEME_MEDI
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
	#define LEGACY_RELICS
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
	/* #define ENABLE_DOCK */

#define OVERWRITES
if OVERWRITES
endif

#define MAP_CONSTANTS
if MAP_CONSTANTS
	if THEME_MEDI
		#const LUMBERJACK_TERRAIN 0
		#const BEACH_TERRAIN 2

		#const SPAWN_FOREST 88
		#const SPAWN_TERRAIN 25

		#const BASE_FOREST 88
		#const BASE_TERRAIN 0
		#const BASE_BLEND_A 5
		#const BASE_BLEND_B 100
		#const BASE_BLEND_C 76

		#const MARKET_PLACEHOLDER 24
		#const MARKET_FOREST 19
		#const MARKET_TERRAIN 25
		#const MARKET_BLEND_A 76
		#const MARKET_BLEND_B 9
		
		#const MIDDLE_FOREST 88
		#const MIDDLE_FOREST_VARIATION_A 104
		#const MIDDLE_FOREST_VARIATION_B 110

		#const KOTH_TERRAIN 71

	else
		#const LUMBERJACK_TERRAIN 0
		#const BEACH_TERRAIN 2

		#const SPAWN_FOREST 19
		#const SPAWN_TERRAIN 25

		#const BASE_FOREST 19
		#const BASE_TERRAIN 0
		#const BASE_BLEND_A 5
		#const BASE_BLEND_B 100
		#const BASE_BLEND_C 76

		#const MARKET_PLACEHOLDER 24
		#const MARKET_FOREST 19
		#const MARKET_TERRAIN 25
		#const MARKET_BLEND_A 76
		#const MARKET_BLEND_B 9
		
		#const MIDDLE_FOREST 10
		#const MIDDLE_FOREST_VARIATION_A 104
		#const MIDDLE_FOREST_VARIATION_B 110

		#const KOTH_TERRAIN 71
	endif
endif

#define THEME_CONSTANTS
```

---

### 365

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
> 30. LAND_GENERATION: 10 other lands (part 6)
> 31. LAND_GENERATION: 10 other lands (part 7)
> 32. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_B
> 33. LAND_GENERATION: 10 other lands (part 8)
> 34. LAND_GENERATION: 10 other lands (part 9)
> 35. LAND_GENERATION: 10 other lands (part 10)
> 36. LAND_GENERATION: 10 other lands (part 11)
> 37. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_C
> 38. LAND_GENERATION: 10 other lands (part 12)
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
> The script has 199,620 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_B`.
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
> 			land_position rnd(44,46) 37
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
> 			land_position rnd(44,46) 39
> 			land_id 500
> 		}
> ```
>
> Write chapter 34 of 78, and only that: LAND_GENERATION: 10 other lands (part 9)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,528 characters, whole in the lesson itself.]*

---

### 366

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Sheepfold: grass, ice and gravel default, with deadtree, africanbush and granary. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 29 names
> 2. LAND_GENERATION: the lands of the players
> 3. LAND_GENERATION: 70 other lands
> 4. LAND_GENERATION: 70 other lands
> 5. LAND_GENERATION: 70 other lands (part 3)
> 6. LAND_GENERATION: 70 other lands (part 4)
> 7. LAND_GENERATION: 70 other lands (part 5)
> 8. LAND_GENERATION: 70 other lands (part 6)
> 9. LAND_GENERATION: 70 other lands (part 7)
> 10. LAND_GENERATION: 69 other lands
> 11. LAND_GENERATION: 69 other lands (part 2)
> 12. LAND_GENERATION: 69 other lands (part 3)
> 13. LAND_GENERATION: 69 other lands (part 4)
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
> The script has 48,349 characters so far and stands in <LAND_GENERATION>. Still open: `if TRUE`.
>
> Names that exist: EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, BLANKOBJECT = 647, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, ONGRID_PLACEHOLDER = 278, S_STRAGGLER = 1250, HERDABLE_B = 1060, HERDABLE_A = 1245, ROCK2 = 1323, FALCON = 1056, SHEEP_DEAD = 595, BUSH_FOREST = 89, WET_ROCK = 82, WET_GRAVEL = 81, UNDERBURSH = 71, and 5 more.
>
> The last lines:
> ```rms
>   land_position 7 79
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 7 80
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 7 81
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 7 82
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 7 83
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 7 84
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 7 85
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 7 86
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 7 87
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 7 88
>   base_size 1
>   number_of_tiles 0
> }
> ```
>
> Write chapter 9 of 29, and only that: LAND_GENERATION: 70 other lands (part 7)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,511 characters, whole in the lesson itself.]*

---

### 367

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Co T Double Arabia: dirt, grass3 and palm desert, with forage, palmtree and oaktree.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION: 1 name (DESERT_MAP); the lands of the players; 11 patches of ground (PALM_DESERT, FOREST, DESERT, DIRT, DIRT3, GRASS3 and 1 more); asks for DESERT_MAP
> 2. OBJECTS_GENERATION: 29 objects (TOWN_CENTER, VILLAGER, SCOUT, RELIC, KING, CASTLE and 10 more); asks for REGICIDE, TROPICAL_MAP, LARGE_MAP, HUGE_MAP and 3 more
> 3. ELEVATION_GENERATION and CLIFF_GENERATION: hills; cliffs; 30 objects (GOLD, STONE, PALMTREE, PINETREE, BAMBOO_TREE, OAKTREE and 7 more); asks for MEDIUM_MAP, LARGE_MAP, HUGE_MAP, GIGANTIC_MAP and 7 more
>
> Write chapter 1 of 3, and only that: PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION: 1 name (DESERT_MAP); the lands of the players; 11 patches of ground (PALM_DESERT, FOREST, DESERT, DIRT, DIRT3, GRASS3 and 1 more); asks for DESERT_MAP
> Close every block that you open.

**Vitruvius:** > *[Map of 3,632 characters, whole in the lesson itself.]*

---

### 368

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Oasis: shallows and water shallow. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 8 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 208 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 31 more); asks for ANTIQUITY_MODE, THEME_SELECTION, OVERWRITES, MAP_CONSTANTS and 10 more
2. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 3 names (CONFINED_INCREASE, WATER_POND); 3 changes to the game with `effect_amount`; the lands of the players; 9 other lands; hills; asks for PALAEARCTIC_MIDDLE_EAST_DESERT, PALAEARCTIC_ASIA_TEMPERATE, NEARCTIC_TUNDRA, CONFINED_SETUP and 14 more
3. TERRAIN_GENERATION: 43 patches of ground (SHALLOWS, WATER_SHALLOW, PLACEHOLDER_TERRAIN_A, MIDDLE_FOREST, BASE_TERRAIN)
4. TERRAIN_GENERATION: 2 names (FOREST_BLEND); 66 patches of ground (BASE_FOREST, PLACEHOLDER_TERRAIN_A, MIDDLE_EDGE, BASE_TERRAIN, BASE_BLEND_A, BASE_BLEND_B and 4 more); asks for NEARCTIC_TUNDRA, PALAEARCTIC_MIDDLE_EAST_DESERT, NEOTROPICAL_DESERT, FOREST_BLEND
5. OBJECTS_GENERATION: remarks and small settings
6. OBJECTS_GENERATION: 24 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, HUNTABLE_COUNT and 17 more); 1 object (PLACEHOLDER_GENERIC); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 3 more
7. OBJECTS_GENERATION: 3 objects (HERDABLE_B, HUNTABLE_SMALL_B, FURBEARER_B); asks for INFINITE_RESOURCES
8. OBJECTS_GENERATION: 9 names (RIPARIAN_GROUPS, RIPARIAN_SPACING, FRESHWATER_COUNT, SALTWATER_COUNT and 5 more); 9 objects (PLACEHOLDER_HYBRID_TILE, STUMP_OBJECT, FOREST_PLANT_A, FOREST_PLANT_B, FOREST_PLANT_C); asks for DEATH_MATCH, EXTRA_STUFF, EMPIRE_WARS_MODE, ESCALATION_MODE and 1 more

---

### 369

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Shoals, in the Tropical manner, with monastery and fishing ship. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 32 names
> 2. before the first section: 145 names
> 3. before the first section: 152 names
> 4. before the first section: 139 names
> 5. before the first section: 103 names
> 6. before the first section: 164 names
> 7. before the first section: 250 names
> 8. before the first section: 301 names
> 9. PLAYER_SETUP: 8 names
> 10. PLAYER_SETUP: 16 names
> 11. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: the lands of the players
> 12. CONNECTION_GENERATION: roads
> 13. OBJECTS_GENERATION: remarks and small settings
> 14. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 15. OBJECTS_GENERATION: 28 objects
> 16. OBJECTS_GENERATION: 40 objects
> 17. OBJECTS_GENERATION: 19 objects
> 18. OBJECTS_GENERATION: 19 objects (S_STRAGGLER, PH_GENERIC_OFF, SHRUB, GOLD, STONE); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE
> 19. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, GOLD, STONE); asks for DEBUG_MODE, EMPIRE_WARS, SMALL_MAP, MEDIUM_MAP
> 20. OBJECTS_GENERATION: 4 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D); 26 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A, REVEALER_TEMPORARY, UNGULATE_B and 1 more); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 14 more
> 21. OBJECTS_GENERATION: 9 objects (CROCODILE, TIGER, O_STRAGGLER, RELIC, GOLD, UNGULATE_B and 1 more); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS, LEGACY_RELICS and 8 more
> 22. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 9 objects (PH_WATER_ON, TREE_REEDS, TREE_MANGROVE)
> 23. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 22 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, FARM, MILL, VILLAGER); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 12 more
> 24. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, MILL, VILLAGER, DOCK, PH_HYBRID_ON, FISHING_SHIP and 1 more); asks for ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
> 25. OBJECTS_GENERATION: 12 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH)
> 26. OBJECTS_GENERATION: 1 name (AESTHETICS); 9 objects (BIRD_A, BIRD_B, PH_WATER_ON, ROCK_BEACH, PH_GENERIC_ON); asks for AESTHETICS
> 27. OBJECTS_GENERATION: 2 objects
> 28. OBJECTS_GENERATION: 1 object
>
> The script has 129,635 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`.
>
> Names that exist: PH_WATER_ON = 604, TREE_REEDS = 1350, TREE_MANGROVE = 1144, SHORE_FISH = 69, TERRAIN_SHALLOWS = 4, WATER_B = 23, SYMBIOSIS_D, SYMBIOSIS_C, SYMBIOSIS_B, SYMBIOSIS_A, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_OFF = 649, and 801 more.
>
> Actor areas that are taken: 910 (PH_GENERIC_OFF), 911 (PH_GENERIC_OFF), 110 (STONE), 120 (STONE), 5100 (PH_GENERIC_OFF), 5101 (PH_GENERIC_OFF), 5102 (PH_GENERIC_OFF), 5103 (PH_GENERIC_OFF), 2000 (PH_GENERIC_OFF), 20 (HERDABLE_A), 21 (HERDABLE_A), 22 (HERDABLE_A), 23 (HERDABLE_A), 30 (LUREABLE_A), 4000 (PH_GENERIC_OFF), 40 (UNGULATE_A), 50 (CROCODILE), 60 (O_STRAGGLER), 100 (RELIC), 140 (UNGULATE_B).
>
> The last lines:
> ```rms
> 				avoid_actor_area 830 /* Default Tertiary Gold Divider */
> 				avoid_actor_area 900 /* Default Primary Stone Divider */
> 				avoid_actor_area 910 /* Default Secondary Stone Divider */
> 				avoid_actor_area 6028 /* Player Distance */
> 			}
> 		endif
>
> 		create_object PH_WATER_ON
> 		{
> 			second_object SHORE_FISH
> 			number_of_objects 2048
> 			temp_min_distance_group_placement 1
> 			layer_to_place_on WATER_B
>
> 			avoid_forest_zone 2
> 			avoid_cliff_zone 2
> 			min_distance_to_map_edge 2
>
> 			actor_area 5040
> 			actor_area_radius 0
> 		}
>
> 		create_object PH_WATER_ON
> 		{
> 			second_object SHORE_FISH
> 			number_of_objects 2048
> 			temp_min_distance_group_placement 4
> 			layer_to_place_on WATER_B
>
> 			avoid_forest_zone 2
> 			avoid_cliff_zone 2
> 			min_distance_to_map_edge 2
>
> 			actor_area 5040
> 			actor_area_radius 0
>
> 			avoid_actor_area 5040 /* Neritic */
> 		}
> ```
>
> Write chapter 22 of 28, and only that: OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 9 objects (PH_WATER_ON, TREE_REEDS, TREE_MANGROVE)
> Close every block that you open.

**Vitruvius:** ```rms
		create_object PH_WATER_ON
		{
			second_object SHORE_FISH
			number_of_objects 2048
			temp_min_distance_group_placement 4
			layer_to_place_on WATER_B

			avoid_forest_zone 2
			avoid_cliff_zone 2
			min_distance_to_map_edge 2

			actor_area 5040
			actor_area_radius 0

			avoid_actor_area 5040 /* Neritic */
		}

		create_object PH_WATER_ON
		{
			number_of_objects 2048
			temp_min_distance_group_placement 1
			layer_to_place_on WATER_B

			actor_area 5041
			actor_area_radius 3
		}

		create_object TREE_REEDS
		{
			number_of_objects 1024
			temp_min_distance_group_placement 28
			terrain_to_place_on TERRAIN_SHALLOWS

			max_distance_to_other_zones 4
			avoid_forest_zone 2
			avoid_cliff_zone 2
			min_distance_to_map_edge 1

			actor_area 420
			actor_area_radius 2

			avoid_actor_area 420 /* Reeds */
		}

		create_object TREE_REEDS
		{
			number_of_objects 1024
			temp_min_distance_group_placement 14
			terrain_to_place_on TERRAIN_SHALLOWS

			max_distance_to_other_zones 4
			avoid_forest_zone 2
			avoid_cliff_zone 2
			min_distance_to_map_edge 1

			actor_area 420
			actor_area_radius 2

			avoid_actor_area 420 /* Reeds */
		}

		create_object TREE_REEDS
		{
			number_of_objects 1024
			temp_min_distance_group_placement 28
			terrain_to_place_on TERRAIN_SHALLOWS

			max_distance_to_other_zones 4
			avoid_forest_zone 2
			avoid_cliff_zone 2
			min_distance_to_map_edge 1

			actor_area 420
			actor_area_radius 2

			avoid_actor_area 420 /* Reeds */
		}

		create_object TREE_REEDS
		{
			number_of_objects 1024
			temp_min_distance_group_placement 18
			terrain_to_place_on TERRAIN_SHALLOWS

			max_distance_to_other_zones 4
			avoid_forest_zone 2
			avoid_cliff_zone 2
			min_distance_to_map_edge 1

			actor_area 420
			actor_area_radius 2

			avoid_actor_area 420 /* Reeds */
		}

		create_object TREE_MANGROVE
		{
			number_of_objects 1024
			temp_min_distance_group_placement 18
			terrain_to_place_on TERRAIN_SHALLOWS

			avoid_forest_zone 2
			avoid_cliff_zone 2
			min_distance_to_map_edge 1

			actor_area 421
			actor_area_radius 0

			avoid_actor_area 420 /* Reeds */
		}

		create_object TREE_MANGROVE
		{
			number_of_objects 1024
			temp_min_distance_group_placement 12
			terrain_to_place_on TERRAIN_SHALLOWS

			avoid_forest_zone 2
			avoid_cliff_zone 2
			min_distance_to_map_edge 1

			actor_area 421
			actor_area_radius 0

			avoid_actor_area 420 /* Reeds */
		}

		create_object TREE_MANGROVE
		{
			number_of_objects 1024
			temp_min_distance_group_placement 8
			terrain_to_place_on TERRAIN_SHALLOWS

			avoid_forest_zone 2
			avoid_cliff_zone 2
			min_distance_to_map_edge 1

			actor_area 421
			actor_area_radius 0

			avoid_actor_area 420 /* Reeds */
		}

		#define EXTRA_STUFF
```

---

[Next page](great_v1_25.md)
