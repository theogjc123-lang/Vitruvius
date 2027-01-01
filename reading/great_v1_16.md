# Giant maps, chapter by chapter, page 16 of 30

### 228

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Mountain Dunes, in the Eastern manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 5 names
> 2. before the first section: 58 names
> 3. before the first section: 142 names
> 4. before the first section: 144 names
> 5. before the first section: 230 names
> 6. before the first section: 165 names
> 7. before the first section: 250 names
> 8. before the first section: 302 names
> 9. PLAYER_SETUP: 12 names
> 10. PLAYER_SETUP: 17 names
> 11. LAND_GENERATION: 2 names
> 12. ELEVATION_GENERATION and CLIFF_GENERATION: hills
> 13. TERRAIN_GENERATION: 56 patches of ground
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 16. OBJECTS_GENERATION: 28 objects
> 17. OBJECTS_GENERATION: 38 objects
> 18. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 17 objects (PH_GENERIC_ON, PH_GENERIC_OFF, ESCALATION_REVEALER, PH_COMPOSITE_OFF, PH_COMPOSITE_ON, WALL); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS_MODE, ESCALATION_MODE and 16 more
> 19. OBJECTS_GENERATION: 17 objects (PH_COMPOSITE_ON, MONASTERY, PH_COMPOSITE_OFF, S_STRAGGLER, PH_GENERIC_OFF, SHRUB and 1 more); asks for CAPTURE_THE_RELIC, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START and 4 more
> 20. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
> 21. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 13 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 13 more
> 22. OBJECTS_GENERATION: 5 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D and 1 more); 13 objects (LUREABLE_A, REVEALER_TEMPORARY, PH_GENERIC_OFF, UNGULATE_B, UNGULATE_A, PREDATOR_A and 1 more); asks for EMPIRE_WARS_MODE, SAFE_LUREABLE, COMBINE_UNGULATE, SYMBIOSIS_A and 15 more
> 23. OBJECTS_GENERATION: 6 objects (GOLD, STONE, SHRUB, UNGULATE_B, HERDABLE_B, LUREABLE_B); asks for INFINITE_RESOURCES
> 24. OBJECTS_GENERATION: 13 names (EXTRA_STUFF, LM_A, LF_A, LM_B and 9 more); 25 objects (NERITIC_A, PH_WATER_ON, TREE_REEDS, LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF and 1 more); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 11 more
> 25. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
> 26. OBJECTS_GENERATION: 6 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF)
> 27. OBJECTS_GENERATION: 4 names
> 28. OBJECTS_GENERATION: 9 names
> 29. OBJECTS_GENERATION: 2 objects
> 30. OBJECTS_GENERATION: 1 object
>
> The script has 127,763 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `the else of NOMAD_START`, then `the else of INFINITE_RESOURCES`.
>
> Names that exist: REVEALER_TEMPORARY = 127, PH_GENERIC_OFF = 649, NOMAD_START, EMPIRE_WARS_MODE, COMBINE_UNGULATE, PREDATOR_A = 486, LUREABLE_A = 48, UNGULATE_B = 1239, UNGULATE_A = 65, LIMIT_GENERATION, TOWN_HERDABLE, PLAYER_HILLS, MIDDLE_HILLS, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, ESCALATION_REVEALER = 1775, REVEALER_REMOVABLE = 201, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, and 813 more.
>
> Actor areas that are taken: 803 (PH_GENERIC_OFF), 90 (STONE), 902 (PH_GENERIC_OFF), 900 (PH_GENERIC_OFF), 901 (PH_GENERIC_OFF), 81 (GOLD), 812 (PH_GENERIC_OFF), 810 (PH_GENERIC_OFF), 811 (PH_GENERIC_OFF), 5100 (PH_GENERIC_OFF), 5101 (PH_GENERIC_OFF), 5102 (PH_GENERIC_OFF), 5103 (PH_GENERIC_OFF), 2000 (PH_GENERIC_OFF), 20 (HERDABLE_A), 21 (HERDABLE_A), 22 (HERDABLE_A), 23 (HERDABLE_A), 24 (HERDABLE_A), 25 (HERDABLE_A).
>
> The last lines:
> ```rms
> 							if SEVEN_A
> 								avoid_actor_area 6018 /* Minimum Player Distance */
> 							elseif SEVEN_B
> 								avoid_actor_area 6019 /* Minimum Player Distance */
> 							elseif SEVEN_C
> 								avoid_actor_area 6020 /* Minimum Player Distance */
> 							elseif SEVEN_D
> 								avoid_actor_area 6021 /* Minimum Player Distance */
> 							elseif SEVEN_E
> 								avoid_actor_area 6022 /* Minimum Player Distance */
> 							elseif SEVEN_F
> 								avoid_actor_area 6023 /* Minimum Player Distance */
> 							elseif SEVEN_G
> 								avoid_actor_area 6024 /* Minimum Player Distance */
> 							endif
> 						}
>
> 						if FAT_HERDABLE
> 						else
> 							create_object HERDABLE_A
> 							{
> 								set_place_for_every_player
> 								set_gaia_object_only
> 								actor_area_to_place_in 24
>
> 								actor_area 25
> 								actor_area_radius 16
> 							}
> 						endif
> 					endif
> 				endif
> ```
>
> Write chapter 22 of 30, and only that: OBJECTS_GENERATION: 5 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D and 1 more); 13 objects (LUREABLE_A, REVEALER_TEMPORARY, PH_GENERIC_OFF, UNGULATE_B, UNGULATE_A, PREDATOR_A and 1 more); asks for EMPIRE_WARS_MODE, SAFE_LUREABLE, COMBINE_UNGULATE, SYMBIOSIS_A and 15 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,850 characters, whole in the lesson itself.]*

---

### 229

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Chaos Pit, with skeleton, grave and rugs. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 45 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 27 more); 2 changes to the game with `effect_amount`; the lands of the players; 2 other lands; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, MAPSIZE_MINI and 13 more
> 2. TERRAIN_GENERATION: 29 patches of ground (DIVIDER_TERRAIN, BASE_TERRAIN, SPAWN_TERRAIN, ELEVATION_FOREST, BASE_FOREST, ELEVATION_TERRAIN_BLEND_A and 7 more); asks for COLLAPSE
> 3. OBJECTS_GENERATION: remarks and small settings
> 4. OBJECTS_GENERATION: 21 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, FORAGE_BUSH_PRIMARY_DISTANCE and 17 more); 4 objects (PAGODA_A, FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 1 more
> 5. OBJECTS_GENERATION: 4 objects (PLACEHOLDER_GENERIC, STONE, HUNTABLE_SMALL_B)
> 6. OBJECTS_GENERATION: 2 objects
> 7. OBJECTS_GENERATION: 3 objects
> 8. OBJECTS_GENERATION: 8 names
>
> Write chapter 1 of 8, and only that: PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 45 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 27 more); 2 changes to the game with `effect_amount`; the lands of the players; 2 other lands; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, MAPSIZE_MINI and 13 more
> Close every block that you open.

**Vitruvius:** > *[Map of 5,041 characters, whole in the lesson itself.]*

---

### 230

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Random World: med water, water and leaves, with oaktree, transport ship and rock.
>
> The table of contents:
> 1. PLAYER_SETUP: 40 names (MAINLAND, TERRAIN_BLOCKER, HERDABLE, BIRD and 7 more); asks for LUDIKRIS_MAP, GIGANTIC_MAP, HUGE_MAP, LARGE_MAP and 4 more
> 2. LAND_GENERATION: 72 other lands
> 3. LAND_GENERATION: 73 other lands
> 4. LAND_GENERATION: the lands of the players; 54 other lands; asks for TINY_MAP, GIGANTIC_MAP, HUGE_MAP, LARGE_MAP and 2 more
> 5. ELEVATION_GENERATION: 11 other lands; hills; asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 2 more
> 6. TERRAIN_GENERATION: 24 patches of ground (DEEP_WATER, DLC_BLACK, MAINLAND, MED_WATER, SHALLOW, DLC_MANGROVESHALLOW and 4 more); asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 2 more
> 7. TERRAIN_GENERATION: 24 patches of ground
> 8. TERRAIN_GENERATION: asks for DRYLAND
> 9. OBJECTS_GENERATION: 35 patches of ground
>
> The script has 2,277 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: LARGE_HUNT = 48, SMALL_HUNT = 1239, BIG_FISH2 = 455, BIG_FISH = 455, BIRD = 1028, HERDABLE = 1060, TERRAIN_BLOCKER = 1613, SAVANNAHLAND, DRYLAND, MAINLAND = 76, GIGANTIC_MAP.
>
> The last lines:
> ```rms
> #const BIG_FISH 458
> percent_chance 25
> #const BIG_FISH 457
> percent_chance 25
> #const BIG_FISH 456
> percent_chance 25
> #const BIG_FISH 455
> end_random
>
> start_random
> percent_chance 25
> #const BIG_FISH2 458
> percent_chance 25
> #const BIG_FISH2 457
> percent_chance 25
> #const BIG_FISH2 456
> percent_chance 25
> #const BIG_FISH2 455
> end_random
>
>
> if DRYLAND
> 	start_random
> 	percent_chance 30
> 	#const SMALL_HUNT 65
> 	percent_chance 35
> 	#const SMALL_HUNT 1026
> 	percent_chance 35
> 	#const SMALL_HUNT 1019
> 	end_random
> else
> 	start_random
> 	percent_chance 60
> 	#const SMALL_HUNT 65
> 	percent_chance 40
> 	#const SMALL_HUNT 1239
> 	end_random
> endif
>
> if DRYLAND
> 	start_random
> 	percent_chance 30
> 	#const LARGE_HUNT 48
> 	percent_chance 35
> 	#const LARGE_HUNT 936
> 	percent_chance 35
> 	#const LARGE_HUNT 1139
> 	end_random
> else
> 	#const LARGE_HUNT 48
> endif
>
> <PLAYER_SETUP>
> random_placement
> nomad_resources
> 	ai_info_map_type NOMAD 0 0 0
> ```
>
> Write chapter 2 of 9, and only that: LAND_GENERATION: 72 other lands
> Close every block that you open.

**Vitruvius:** > *[Map of 6,515 characters, whole in the lesson itself.]*

---

### 231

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
> 9. LAND_GENERATION: 22 other lands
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
> The script has 14,707 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: FOREST_ZONE = 0, FOREST_IDENTIFICATION = 500, FOREST_ELEVATION = 0, FOREST_AVOIDANCE = 0, FOREST_CLUMPING = 15, FOREST_BASE = 2, OUTSIDE_FOREST = 19, CONFINED_INCREASE = 1, WATER_POND, MIDDLE_TERRAIN = 100, OUTSIDE_FOREST_VARIATION = 21, EDGE_TERRAIN = 5, BASE_BLEND_D = 76, BASE_BLEND_C = 122, BASE_BLEND_B = 5, BASE_BLEND_A = 3, BASE_TERRAIN = 0, BASE_FOREST_VARIATION = 20, BASE_FOREST = 20, SPAWN_BLEND_B = 122, SPAWN_BLEND_A = 100, SPAWN_TERRAIN = 76, SPAWN_FOREST = 48, SEABED_TERRAIN = 2, and 9 more.
>
> The last lines:
> ```rms
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 80 88 }
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 79 89 }
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 78 89 }
> ```
>
> Write chapter 4 of 18, and only that: LAND_GENERATION: 22 other lands (part 2)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,379 characters, whole in the lesson itself.]*

---

### 232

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
> 14. OBJECTS_GENERATION: 29 objects (STRANGETRADE, MAP_REVEALER, STRANGETORCH, PEKNASOCHA, SKELETON, GOODSIES and 3 more); asks for ACTIVATE_TRADE_SMALL
> 15. OBJECTS_GENERATION: 26 objects (BROKENCARTIE, SNOWPINETREE, GUARD_TOWER, STRANGETRADE, MAP_REVEALER, STRANGETORCH and 3 more)
> 16. OBJECTS_GENERATION: 27 objects (STRANGETRADE, MAP_REVEALER, STRANGETORCH, PEKNASOCHA, SKELETON, GOODSIES and 3 more); asks for ACTIVATE_TRADE_MEDIUM
> 17. OBJECTS_GENERATION: 5 names (ACTIVATE_MIL_SMALL, ACTIVATE_MIL_MEDIUM); 28 objects (SKELETON, GOODSIES, BROKENCARTIE, SNOWPINETREE, GUARD_TOWER, STRANGETRADE and 7 more); asks for MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM
> 18. OBJECTS_GENERATION: 32 objects (STABLE, MAP_REVEALER, FLAG_A, SKELETON, PEKNASOCHA, BARRACKS and 4 more)
> 19. OBJECTS_GENERATION: 31 objects (MRLEGGO, STABLE, MAP_REVEALER, FLAG_A, SKELETON, PEKNASOCHA and 4 more)
> 20. OBJECTS_GENERATION: 30 objects (SNOWPINETREE, GUARD_TOWER, MRLEGGO, ARCHERY_RANGE, MAP_REVEALER, FLAG_A and 4 more); asks for ACTIVATE_MIL_SMALL
> 21. OBJECTS_GENERATION: 28 objects (PEKNASOCHA, ARCHERY_RANGE, SNOWPINETREE, GUARD_TOWER, MRLEGGO, STABLE and 4 more)
> 22. OBJECTS_GENERATION: 29 objects (STABLE, MAP_REVEALER, FLAG_A, SKELETON, PEKNASOCHA, ARCHERY_RANGE and 4 more); asks for ACTIVATE_MIL_MEDIUM
> 23. OBJECTS_GENERATION: 27 objects
>
> The script has 107,822 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: PEKNASOCHA = 1279, MRLEGGO = 25, ACTIVATE_MIL_MEDIUM, ACTIVATE_MIL_SMALL, ECOCAMPTERRAIN = 6, ACTIVATE_TRADE_MEDIUM, ACTIVATE_TRADE_SMALL, STRANGETORCH = 1377, TEMPOBJECT = 278, BRCAMPS_ECOGRASS2, BLANKOBJECT = 647, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, GOODSIES = 1321, BROKENCARTIE = 858, NOVASOCHA = 1279, STRANGETRADE = 1647, GUARD_BATTLEELEPHANT = 1132, GUARD_KARAMBIT = 1123, GUARD_AMAZONARCHER = 850, GUARD_AMAZONWARRIOR = 825, MRJAYAVIRA = 1164, and 37 more.
>
> Actor areas that are taken: 140 (STRANGETRADE), 142 (MAP_REVEALER), 141 (STRANGETORCH), 143 (MAP_REVEALER), 150 (STRANGETRADE), 152 (MAP_REVEALER), 151 (STRANGETORCH), 153 (MAP_REVEALER), 160 (STRANGETRADE), 162 (MAP_REVEALER), 161 (STRANGETORCH), 163 (MAP_REVEALER), 170 (STRANGETRADE), 172 (MAP_REVEALER), 171 (STRANGETORCH), 173 (MAP_REVEALER), 400 (STABLE), 402 (MAP_REVEALER), 401 (FLAG_A), 403 (MAP_REVEALER).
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
>   actor_area_to_place_in 403
>   avoid_actor_area 400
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
>   actor_area_to_place_in 403
>   avoid_actor_area 400
>   temp_min_distance_group_placement 4
>   min_distance_group_placement 1
> }
>
> create_object GUARD_TOWER
> {
>   number_of_objects 1
>   number_of_groups 2
>   set_gaia_object_only
>   actor_area_to_place_in 403
>   avoid_actor_area 402
>   temp_min_distance_group_placement 4
> }
>
> create_object MRLEGGO
> {
>   number_of_objects 2
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 403
>   temp_min_distance_group_placement 2
>   set_gaia_unconvertible
>   terrain_to_place_on ROAD2
> }
> ```
>
> Write chapter 18 of 23, and only that: OBJECTS_GENERATION: 32 objects (STABLE, MAP_REVEALER, FLAG_A, SKELETON, PEKNASOCHA, BARRACKS and 4 more)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,415 characters, whole in the lesson itself.]*

---

### 233

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Morass, in the Asian manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 36 names (BEACH_TERRAIN, SPAWN_TERRAIN, SPAWN_FOREST, BASE_FOREST and 32 more); asks for OVERWRITES, MAP_CONSTANTS
> 2. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 3. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
> 4. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
> 5. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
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
> Write chapter 1 of 27, and only that: before the first section: 36 names (BEACH_TERRAIN, SPAWN_TERRAIN, SPAWN_FOREST, BASE_FOREST and 32 more); asks for OVERWRITES, MAP_CONSTANTS
> Close every block that you open.

**Vitruvius:** ```rms
/*

	Morass by Chrazini
	Created: 10-06-2022
	Updated: 25/07/2022
	
	Version: 1.0
	BSV: 10.1.0
	Compatibility: Definitive Edition

*/





/* ------------------------------------------ */
/* ------------ General Settings ------------ */
/* ------------------------------------------ */

	#define THEME_ASIAN
	#define COLLAPSE
	/* #define DEBUG_MODE */
	/* #define TERRAIN_DEBUGGING */

/* ---------------------------------------- */
/* ------------ Nomad Settings ------------ */
/* ---------------------------------------- */

	/* #define NOMAD_MAP */
	/* #define SCATTERED_VILLAGERS */
	/* #define NOMAD_UNIT */
	/* #define ENABLE_TREATY */

/* ----------------------------------------------------- */
/* ------------ Spawn & Generation Settings ------------ */
/* ----------------------------------------------------- */

	/* #define CENTRALISE_SPAWN */
	/* #define RESTRICTED_SPAWN */
	/* #define CLOSE_PROXIMITY */

	/* #define ENABLE_WALLS */

/* ------------------------------------------------ */
/* ------------ Miscellaneous Settings ------------ */
/* ------------------------------------------------ */

	#define REGICIDE_BUILDING
	#define LEGACY_RELICS
	/* #define SAFE_LUREABLE */
	/* #define MAJOR_UNGULATE */
	/* #define LEGACY_CODE */

/* ---------------------------------------------- */
/* ------------ Empire Wars Settings ------------ */
/* ---------------------------------------------- */

	/* #define ENABLE_FORAGERS */
	/* #define ENABLE_HUNTERS */
	#define ENABLE_FISHERMEN
	/* #define ENABLE_DOCK */

#define OVERWRITES
if OVERWRITES
endif

#define MAP_CONSTANTS
if MAP_CONSTANTS
	#const BEACH_TERRAIN 107

	#const SPAWN_TERRAIN 12
	#const SPAWN_FOREST 10

	#const BASE_FOREST 17
	#const BASE_FOREST_VARIATION_A 18
	#const BASE_FOREST_VARIATION_B 89
	#const BASE_FOREST_BLEND_A 111
	#const BASE_FOREST_BLEND_B 76

	#const BASE_TERRAIN 100
	#const BASE_BLEND_A 76
	#const BASE_BLEND_B 3
	#const BASE_BLEND_C 101
	#const BASE_BLEND_D 5

	#const FISH_TERRAIN 76
	#const FISH_TERRAIN_BLEND_A 111 /* Swamp */
	#const FISH_TERRAIN_BLEND_B 70 /* Gravel */
	#const FISH_TERRAIN_BLEND_C 102 /* Gravel's Gravel */
	#const FISH_TERRAIN_BLEND_D 77 /* Jungle Leaves */

	#const POND_TERRAIN 111

	#const WATER_TERRAIN 15
	#const WATER_TERRAIN_BLEND 96

	#const MIDDLE_FOREST 56
	#const MIDDLE_BLEND_A 76
	#const MIDDLE_BLEND_B 111

	#const AESTHETIC_FLAT 1366
	#const AESTHETIC_GROUPED 809
	#const AESTHETIC_SCATTER 1366

	#const KOTH_TERRAIN 5
endif

#define THEME_CONSTANTS
```

---

### 234

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Cliffbound, in the African manner, with wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 30 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 6 names (THEME_AFRICAN, COLLAPSE, ENABLE_CLIFFS, ENABLE_FORAGERS and 2 more)
2. before the first section: 61 names (S_STRAGGLER, BEACH_TERRAIN, SPAWN_TERRAIN, SPAWN_FOREST and 57 more); asks for OVERWRITES, MAP_CONSTANTS
3. before the first section: 142 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 23 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 144 names (PREDATOR_A, PREDATOR_B, NERITIC_A, AQUATIC_A and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
5. before the first section: 230 names (UNGULATE_A, UNGULATE_B, LUREABLE_A, LUREABLE_B and 24 more); asks for THREE_A, THREE_B, THREE_C, TWO_A and 12 more
6. before the first section: 165 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 160 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
10. PLAYER_SETUP: 18 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 14 more); 126 changes to the game with `effect_amount`
11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 1 other land; hills; cliffs; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 13 more
12. TERRAIN_GENERATION: 78 patches of ground (SPAWN_TERRAIN, MIDDLE_TERRAIN, PLACEHOLDER_TERRAIN, BASE_TERRAIN, BASE_FOREST, BASE_TERRAIN_VARIATION and 3 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 6 more
13. OBJECTS_GENERATION: remarks and small settings
14. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
15. OBJECTS_GENERATION: 29 objects (PH_GENERIC_OFF, VILLAGER_BLOCKER, PH_LAND_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 7 more
16. OBJECTS_GENERATION: 29 objects (PH_GENERIC_OFF)
17. OBJECTS_GENERATION: 22 objects (PH_GENERIC_OFF, PH_LAND_OFF, PH_GENERIC_ON, ESCALATION_REVEALER); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 8 more
18. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 14 objects (PH_COMPOSITE_OFF, PH_GENERIC_OFF, PH_COMPOSITE_ON, WALL); asks for NOMAD_START, SCATTERED_VILLAGERS, ESCALATION_MODE, TINY_MAP and 15 more
19. OBJECTS_GENERATION: 17 objects (PH_COMPOSITE_ON, MONASTERY, PH_COMPOSITE_OFF, S_STRAGGLER, PH_GENERIC_OFF, SHRUB and 1 more); asks for CAPTURE_THE_RELIC, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START and 4 more
20. OBJECTS_GENERATION: 18 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
21. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 14 more
22. OBJECTS_GENERATION: 12 objects (PREDATOR_A, O_STRAGGLER, TREE_ACACIA, RELIC); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS_MODE, LEGACY_RELICS and 7 more
23. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 9 objects (GOLD, STONE, UNGULATE_B, NERITIC_A, PH_WATER_ON, TREE_REEDS); asks for INFINITE_RESOURCES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 4 more
24. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 22 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, FARM, MILL, VILLAGER); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 12 more
25. OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
26. OBJECTS_GENERATION: 6 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF)
27. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
28. OBJECTS_GENERATION: 9 names (LM_C, LF_C, LM_D, LF_D and 5 more); 26 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE and 5 more); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 9 more
29. OBJECTS_GENERATION: 2 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
30. OBJECTS_GENERATION: 1 object (RELIC); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME and 10 more

---

### 235

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Elysium Nomad: water, med water and deep water, with goose, horse and transport ship.
>
> The table of contents:
> 1. before the first section: 145 names
> 2. before the first section: 154 names
> 3. before the first section: 155 names
> 4. before the first section: 175 names
> 5. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION: 17 names (TOO_MANY_PLAYERS); 1 change to the game with `effect_amount`; the lands of the players; 9 other lands; hills; asks for NOMAD_VERSION, 8_PLAYER_GAME, TINY_MAP, SMALL_MAP and 9 more
> 6. TERRAIN_GENERATION: 41 patches of ground (SWAMP_TERRAIN, SWAMP_LAYER_1, HILL_TERRAIN, HILL_MED_LAYER, HILL_TOP_LAYER, PLAYER_LAND_FOREST and 21 more); asks for DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP, FROZEN_MAP and 2 more
> 7. CONNECTION_GENERATION and OBJECTS_GENERATION: roads; 16 objects (SWAMP_FILLER_TREE, REED_TREE, VILLAGER, HORSE, KING, TRANSPORT_SHIP and 3 more); asks for FROZEN_MAP, DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP and 9 more
> 8. OBJECTS_GENERATION: 20 objects (COMMON_FORAGE, GOLD, STONE, DLC_PIG, PLAYER_BOAR, PLAYER_SHEEP and 8 more); asks for NOMAD_VERSION
> 9. OBJECTS_GENERATION: 26 objects (STONE, GOLD, HILL_SHEEP, HILL_DEER, HILL_PREDATOR, HILL_TREE and 17 more); asks for NOMAD_VERSION
> 10. OBJECTS_GENERATION: 18 objects (SWAMP_FORAGE, ONGRID_PLACEHOLDER_1, DLC_GOOSE, BOAR, SWAMP_PREDATOR, SWAMP_FOREST_UPGRADE and 9 more); asks for NOMAD_VERSION
>
> The script has 50,708 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: OTHER_NEUTRAL_PREDATOR = 486, OTHER_NEUTRAL_DEER = 65, OTHER_NEUTRAL_SHEEP = 1600, OTHER_NEUTRAL_BOAR = 48, OTHER_NEUTRAL_FORAGE = 59, LOWLAND_PREDATOR = 126, LOWLAND_DEER = 1796, LOWLAND_SHEEP = 1060, LOWLAND_BOAR = 48, LOWLAND_FORAGE = 1059, HILL_DEER = 1239, HILL_PREDATOR = 486, HILL_SHEEP = 1060, LOWLAND_STRAGGELR_C = 1348, LOWLAND_STRAGGELR_B = 1347, LOWLAND_STRAGGELR_A = 1349, HILL_TOP_TREE = 413, HILL_TREE = 1250, COMMON_STRAGGELR_C = 1717, COMMON_STRAGGELR_B = 350, COMMON_STRAGGELR_A = 349, HILL_TOP_LAYER = 74, LOW_MAP_BASE_TERRAIN = 100, HILL_TERRAIN = 70, NEUTRAL_LAND_TERRAIN = 0, NOMAD_VERSION, and 60 more.
>
> Actor areas that are taken: 1 (VILLAGER), 2 (HORSE), 3 (KING).
>
> The last lines:
> ```rms
> 	min_distance_to_players 30
> 	set_circular_placement
> 	min_distance_group_placement 1
> 	terrain_to_place_on MAP_BASE_TERRAIN
> }
> if NOMAD_VERSION
> else
> create_object NEUTRAL_PREDATOR {
> 	number_of_objects 2
> 	group_variance 1
> 	set_scaling_to_map_size
> 	set_loose_grouping
> 	set_gaia_object_only
> 	temp_min_distance_group_placement 15
> 	min_distance_to_players 35
> 	set_circular_placement
> 	min_distance_group_placement 1
> 	terrain_to_place_on MAP_BASE_TERRAIN
> }
> endif
>
> create_object COMMON_STRAGGELR_A {
> 	number_of_objects 5
> 	set_gaia_object_only
> 	set_scaling_to_map_size
> 	terrain_to_place_on MAP_BASE_TERRAIN
> }
> create_object COMMON_STRAGGELR_B {
> 	number_of_objects 5
> 	set_gaia_object_only
> 	set_scaling_to_map_size
> 	terrain_to_place_on MAP_BASE_TERRAIN
> }
> create_object COMMON_STRAGGELR_C {
> 	number_of_objects 5
> 	set_gaia_object_only
> 	set_scaling_to_map_size
> 	terrain_to_place_on MAP_BASE_TERRAIN
> }
> ```
>
> Write chapter 9 of 10, and only that: OBJECTS_GENERATION: 26 objects (STONE, GOLD, HILL_SHEEP, HILL_DEER, HILL_PREDATOR, HILL_TREE and 17 more); asks for NOMAD_VERSION
> Close every block that you open.

**Vitruvius:** > *[Map of 6,675 characters, whole in the lesson itself.]*

---

### 236

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Sheepfold: grass, ice and gravel default, with deadtree, africanbush and granary. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 29 names
> 2. LAND_GENERATION: the lands of the players
> 3. LAND_GENERATION: 70 other lands
> 4. LAND_GENERATION: 70 other lands
> 5. LAND_GENERATION: 70 other lands
> 6. LAND_GENERATION: 70 other lands
> 7. LAND_GENERATION: 70 other lands
> 8. LAND_GENERATION: 70 other lands
> 9. LAND_GENERATION: 70 other lands (part 7)
> 10. LAND_GENERATION: 69 other lands
> 11. LAND_GENERATION: 69 other lands (part 2)
> 12. LAND_GENERATION: 69 other lands (part 3)
> 13. LAND_GENERATION: 69 other lands (part 4)
> 14. LAND_GENERATION: 69 other lands (part 5)
> 15. LAND_GENERATION: 69 other lands (part 6)
> 16. LAND_GENERATION: 69 other lands (part 7)
> 17. LAND_GENERATION: 69 other lands (part 8)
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
> The script has 74,261 characters so far and stands in <LAND_GENERATION>. Still open: `if TRUE`.
>
> Names that exist: EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, BLANKOBJECT = 647, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, ONGRID_PLACEHOLDER = 278, S_STRAGGLER = 1250, HERDABLE_B = 1060, HERDABLE_A = 1245, ROCK2 = 1323, FALCON = 1056, SHEEP_DEAD = 595, BUSH_FOREST = 89, WET_ROCK = 82, WET_GRAVEL = 81, UNDERBURSH = 71, and 5 more.
>
> The last lines:
> ```rms
>   land_position 46 0
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 46 1
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 46 2
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 46 3
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 46 4
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 46 5
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 46 6
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 46 7
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 46 8
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 46 92
>   base_size 1
>   number_of_tiles 0
> }
> ```
>
> Write chapter 13 of 29, and only that: LAND_GENERATION: 69 other lands (part 4)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,455 characters, whole in the lesson itself.]*

---

### 237

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: The Unknown: water, grass3 and grass, with forage, deer and palmtree.
>
> The table of contents:
> 1. PLAYER_SETUP: 98 names
> 2. PLAYER_SETUP: 121 names
> 3. PLAYER_SETUP: 67 names
> 4. LAND_GENERATION: 4 other lands
> 5. LAND_GENERATION: 4 other lands
> 6. LAND_GENERATION: the lands of the players
> 7. TERRAIN_GENERATION: 7 patches of ground (MED_WATER, DEEP_WATER, FOREST, JUNGLE, SNOW_FOREST, PALM_DESERT); asks for GRASS_TILE, TROPICAL_TILE, SNOW_TILE, DESERT_TILE and 18 more
> 8. TERRAIN_GENERATION: 13 patches of ground (SNOW_FOREST, DIRT, GRASS_SNOW, DIRT3, FOREST, JUNGLE and 4 more); asks for SNOW_TILE, LAND1, STANDARD_FOREST, HIGH_FOREST and 26 more
> 9. OBJECTS_GENERATION: 15 objects (TOWN_CENTER, VILLAGER, SCOUT, RELIC, KING, CASTLE and 4 more); asks for NO_TC, ONE_TC, ONE_SCOUT, TWO_SCOUT and 31 more
> 10. OBJECTS_GENERATION: 11 objects (STONE, GOLD, DEER, JAVELINA, BOAR, JAGUAR and 2 more); asks for NO_PLAYER_STONE, EXTRA_LOW_PLAYER_STONE, LOW_PLAYER_STONE, STANDARD_PLAYER_STONE and 41 more
> 11. OBJECTS_GENERATION: 7 objects (DEER, BOAR, GOLD); asks for LARGE_MAP, STANDARD_DEER, HIGH_DEER, EXTRA_HIGH_DEER and 17 more
> 12. OBJECTS_GENERATION: 6 objects (GOLD, STONE); asks for MEDIUM_MAP, NO_RANDOM_GOLD, EXTRA_LOW_RANDOM_GOLD, LOW_RANDOM_GOLD and 14 more
> 13. OBJECTS_GENERATION: 12 objects (STONE, OAKTREE, JUNGLE_TREE, SNOW_PINE_TREE, PALMTREE); asks for MEDIUM_MAP, NO_RANDOM_STONE, EXTRA_LOW_RANDOM_STONE, LOW_RANDOM_STONE and 15 more
> 14. OBJECTS_GENERATION: 21 objects (MARLIN1, SNAPPER, SHORE_FISH, MACAW, HAWK, JAGUAR and 8 more); asks for WATER_MAP, NO_MARLIN, EXTRA_LOW_MARLIN, LOW_MARLIN and 37 more
> 15. ELEVATION_GENERATION and CLIFF_GENERATION and CONNECTION_GENERATION: hills; cliffs; roads; asks for NO_ELEVATION, GRASS_TILE, TROPICAL_TILE, SNOW_TILE and 16 more
>
> The script has 66,423 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: NO_RANDOM_GOLD, EXTRA_LOW_RANDOM_GOLD, LOW_RANDOM_GOLD, EXTRA_HIGH_RANDOM_GOLD, HIGH_RANDOM_GOLD, STANDARD_RANDOM_GOLD, EXTRA_LOW_BOAR, LOW_BOAR, EXTRA_HIGH_BOAR, HIGH_BOAR, STANDARD_BOAR, EXTRA_LOW_DEER, LOW_DEER, EXTRA_HIGH_DEER, HIGH_DEER, STANDARD_DEER, TWO_SCOUT, NO_SCOUT, ONE_SCOUT, THREE_TC, TWO_TC, NO_TC, ONE_TC, NO_RELIC, and 212 more.
>
> The last lines:
> ```rms
> }
> endif
>
> if GIGANTIC_MAP
> create_object FORAGE
> {
>   if EXTRA_LOW_RANDOM_FORAGE
>     number_of_groups           2
>     number_of_objects          5
>     group_placement_radius     3
>   elseif LOW_RANDOM_FORAGE
>     number_of_groups           3
>     number_of_objects          4
>     group_placement_radius     3
>   elseif STANDARD_RANDOM_FORAGE
>     number_of_groups           3
>     number_of_objects          5
>     group_placement_radius     3
>   elseif HIGH_RANDOM_FORAGE
>     number_of_groups           3
>     number_of_objects          6
>     group_placement_radius     3
>   elseif EXTRA_HIGH_RANDOM_FORAGE
>     number_of_groups           4
>     number_of_objects          4
>     group_placement_radius     3
>   endif
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   max_distance_to_players       120
>   min_distance_group_placement  7
> }
> endif
>
> endif
> ```
>
> Write chapter 11 of 15, and only that: OBJECTS_GENERATION: 7 objects (DEER, BOAR, GOLD); asks for LARGE_MAP, STANDARD_DEER, HIGH_DEER, EXTRA_HIGH_DEER and 17 more
> Close every block that you open.

**Vitruvius:** > *[Map of 5,998 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - a block `{ }` or a lot `start_random` is left open at the end: the chapter was cut off or not closed
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 5,999 characters, whole in the lesson itself.]*

---

### 238

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Seasons: water medium, water shallow and snow light. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 78 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 25 more); 11 changes to the game with `effect_amount`; the lands of the players; hills; asks for SEASON_RANDOM, OVERWRITES, MAP_CONSTANTS, SEASON_SPRING and 18 more
> 2. TERRAIN_GENERATION: 11 names (PLAYER_FOREST_TILES, PLAYER_FOREST_CLUMPS, PLAYER_FOREST_AVOIDANCE, PLAYER_FOREST_AVOIDANCE_EXTERNAL and 7 more); 43 patches of ground (PLACEHOLDER_TERRAIN_A, COASTAL_TERRAIN, SPAWN_TERRAIN, SPAWN_PLACEHOLDER)
> 3. TERRAIN_GENERATION: 51 patches of ground (SPAWN_TERRAIN, SPAWN_FOREST_VARIATION, SPAWN_BLEND_A, SPAWN_BLEND_B, SPAWN_BLEND_C, SPAWN_BLEND_D and 7 more); asks for SEASON_WINTER, SEASON_AUTUMN, SEASON_SUMMER
> 4. OBJECTS_GENERATION: 79 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, FORAGE_BUSH_PRIMARY_SIZE and 44 more); 4 objects (PLACEHOLDER_GENERIC, FORAGE_BUSH, HUNTABLE_SMALL_A, HUNTABLE_A); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, SEASON_WINTER and 10 more
>
> Write chapter 1 of 4, and only that: PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 78 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 25 more); 11 changes to the game with `effect_amount`; the lands of the players; hills; asks for SEASON_RANDOM, OVERWRITES, MAP_CONSTANTS, SEASON_SPRING and 18 more
> Close every block that you open.

**Vitruvius:** > *[Map of 5,717 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - a block `{ }` or a lot `start_random` is left open at the end: the chapter was cut off or not closed
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 5,718 characters, whole in the lesson itself.]*

---

### 239

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Fallof Axum: desert, road2 and road, with siege workshop, skeleton and shotelwarrior.
>
> The table of contents:
> 1. PLAYER_SETUP: remarks and small settings
> 2. LAND_GENERATION: 1 name
> 3. LAND_GENERATION: 5 names
> 4. TERRAIN_GENERATION: 51 patches of ground
> 5. ELEVATION_GENERATION and OBJECTS_GENERATION: 28 names (MRNEVSKI, MRBOYAR, MRFRANCISCO, MRGONZALO and 24 more); hills; 26 objects (KING, MSYODIT, MRYEKUNO, BLANKOBJECT, STONE_WALL, CENTRALBUILDING and 9 more); asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 7 more
> 6. OBJECTS_GENERATION: 33 objects (BAOBAB_TREE, ACACIA_TREE, MAP_REVEALER, DLC_STELAE_C, STRANGETRADE, SIEGE_WORKSHOP and 5 more); asks for STRANGEROOM, MAPSIZE_TINY, MAPSIZE_SMALL
> 7. OBJECTS_GENERATION: 32 objects (DLC_SHOTELWARRIOR, BAOBAB_TREE, ACACIA_TREE, MAP_REVEALER, DLC_STELAE_C, STRANGETRADE and 5 more); asks for STRANGEROOM, MAPSIZE_TINY, MAPSIZE_SMALL
> 8. OBJECTS_GENERATION: 32 objects (GOODSIES, SOMEBARRELS, DLC_SHOTELWARRIOR, BAOBAB_TREE, ACACIA_TREE, MAP_REVEALER and 5 more); asks for STRANGEROOM, MAPSIZE_TINY, MAPSIZE_SMALL
> 9. OBJECTS_GENERATION: 32 objects (SKELETON, MRTORCH, GOODSIES, SOMEBARRELS, DLC_SHOTELWARRIOR, BAOBAB_TREE and 5 more); asks for STRANGEROOM
> 10. OBJECTS_GENERATION: 32 objects (SIEGE_WORKSHOP, MAP_REVEALER, SKELETON, MRTORCH, GOODSIES, SOMEBARRELS and 5 more); asks for STRANGEROOM
> 11. OBJECTS_GENERATION: 10 names (AXUM_8OUTSIDE, AXUM_12MEDIUM, AXUM_12OUTSIDE, AXUM_12FAR and 1 more); 28 objects (MAP_REVEALER, STRANGETRADE, SIEGE_WORKSHOP, SKELETON, MRTORCH, GOODSIES and 5 more); asks for STRANGEROOM, MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL and 6 more
> 12. OBJECTS_GENERATION: 10 names (8_MILITARYBUILD, 13_MILITARYBUILD, 18_MILITARYBUILD); 22 objects (BARRACKS, ARCHERY_RANGE, STABLE, FLAG_C, BLANKOBJECT, GUARD_TOWER and 4 more); asks for AXUM_8OUTSIDE, AXUM_12MEDIUM, AXUM_12OUTSIDE, AXUM_12FAR and 10 more
> 13. OBJECTS_GENERATION: 15 objects (ARCHERY_RANGE, STABLE, BARRACKS, MONASTERY, CASTLE, DLC_CAMELARCHER and 1 more); asks for 13_MILITARYBUILD, 8_MILITARYBUILD, 18_MILITARYBUILD
>
> The script has 49,921 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: STRANGEROOM, ECOCAMPTERRAIN = 46, SOMEBARRELS = 1330, GOODSIES = 1321, MRTORCH = 1377, STRANGETRADE = 1647, BAOBAB_TREE = 1052, ACACIA_TREE = 1063, CENTRALBUILDING = 1378, BLANKOBJECT = 647, PEKNASOCHA = 1279, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, BROKENCARTIE = 1094, NOVASOCHA = 1279, GUARD_BATTLEELEPHANT = 1132, GUARD_KARAMBIT = 1123, GUARD_AMAZONARCHER = 850, GUARD_AMAZONWARRIOR = 825, MRJAYAVIRA = 1164, MRGAJAH = 1157, MRYEKUNO = 1064, MSYODIT = 1066, and 6 more.
>
> Actor areas that are taken: 62 (MAP_REVEALER), 63 (MAP_REVEALER), 61 (DLC_STELAE_C), 64 (MAP_REVEALER), 67 (MAP_REVEALER), 65 (MAP_REVEALER), 70 (MAP_REVEALER), 72 (MAP_REVEALER), 73 (MAP_REVEALER), 71 (DLC_STELAE_C), 74 (MAP_REVEALER), 77 (MAP_REVEALER), 75 (MAP_REVEALER), 80 (MAP_REVEALER), 82 (MAP_REVEALER), 83 (MAP_REVEALER), 81 (DLC_STELAE_C), 84 (MAP_REVEALER), 87 (MAP_REVEALER), 85 (MAP_REVEALER).
>
> The last lines:
> ```rms
>   actor_area_radius 5
>   elseif MAPSIZE_SMALL
>   actor_area_radius 5
>   else
>   actor_area_radius 4
>   endif
> else
>   actor_area_radius 2
> endif
> }
>
> create_object MAP_REVEALER
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 84
>   actor_area 85
>   actor_area_radius 3
> }
>
> create_object STRANGETRADE
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 87
>   min_distance_group_placement 4
>   avoid_actor_area 2018
> }
>
> create_object SIEGE_WORKSHOP
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 82
>   avoid_actor_area 83
>   min_distance_group_placement 4
> }
>
> create_object MAP_REVEALER
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 82
>   avoid_actor_area 83
> /*  min_distance_group_placement 3 */
>   actor_area 3373
>   actor_area_radius 5
> }
> ```
>
> Write chapter 9 of 13, and only that: OBJECTS_GENERATION: 32 objects (SKELETON, MRTORCH, GOODSIES, SOMEBARRELS, DLC_SHOTELWARRIOR, BAOBAB_TREE and 5 more); asks for STRANGEROOM
> Close every block that you open.

**Vitruvius:** > *[Map of 6,416 characters, whole in the lesson itself.]*

---

### 240

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Random World: med water, water and ice, with rock, oaktree and transport ship.
>
> Write no script yet. Give the table of contents: 10 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP: 53 names (MAINLAND, TERRAIN_BLOCKER, HERDABLE, BIRD and 14 more); 1 change to the game with `effect_amount`; asks for BATTLE_ROYALE, LUDIKRIS_MAP, GIGANTIC_MAP, HUGE_MAP and 7 more
2. LAND_GENERATION: 59 other lands
3. LAND_GENERATION: 60 other lands
4. LAND_GENERATION: 60 other lands (part 2)
5. LAND_GENERATION: the lands of the players; 50 other lands; asks for TINY_MAP, SMALL_MAP, GIGANTIC_MAP, HUGE_MAP and 2 more
6. LAND_GENERATION: 4 other lands; asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 2 more
7. ELEVATION_GENERATION: 1 name (MIDDLE_LAKE); 10 other lands; hills; asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 4 more
8. TERRAIN_GENERATION: 17 patches of ground (OUTER_TERRAIN, DLC_ROCK, DLC_BLACK, ICE, MED_WATER, MAINLAND and 1 more); asks for SAVANNAHLAND, FROZEN_MAP, DRYLAND, GIGANTIC_MAP and 5 more
9. TERRAIN_GENERATION: asks for FROZEN_MAP
10. OBJECTS_GENERATION: 2 names (ICE_CROSSING_MIX1, ICE_CROSSING_MIX2); 97 patches of ground (ICE_CROSSING, DLC_MANGROVESHALLOW, WATER, MED_WATER, LEAVES, BEACH and 27 more); 30 objects (TRANSPORT_SHIP, TERRAIN_BLOCKER, ROCK, VILLAGER, KING, HORSE and 13 more); asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 7 more

---

### 241

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: The Passage, in the European manner, with watch tower, wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 5 names
> 2. before the first section: 61 names
> 3. before the first section: 142 names
> 4. before the first section: 144 names
> 5. before the first section: 230 names
> 6. before the first section: 165 names
> 7. before the first section: 250 names
> 8. before the first section: 302 names
> 9. PLAYER_SETUP: 12 names
> 10. PLAYER_SETUP: 17 names
> 11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players
> 12. TERRAIN_GENERATION: 13 patches of ground
> 13. TERRAIN_GENERATION: 48 names
> 14. TERRAIN_GENERATION: 53 patches of ground
> 15. TERRAIN_GENERATION: 9 patches of ground
> 16. TERRAIN_GENERATION: 8 patches of ground
> 17. TERRAIN_GENERATION: 51 patches of ground
> 18. TERRAIN_GENERATION: 71 patches of ground
> 19. TERRAIN_GENERATION: 77 patches of ground
> 20. OBJECTS_GENERATION: remarks and small settings
> 21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 22. OBJECTS_GENERATION: 28 objects
> 23. OBJECTS_GENERATION: 41 objects
> 24. OBJECTS_GENERATION: 2 names
> 25. OBJECTS_GENERATION: 7 objects
> 26. OBJECTS_GENERATION: 14 objects (S_STRAGGLER, PH_GENERIC_OFF, SHRUB, GOLD); asks for NOMAD_START, DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS_MODE and 1 more
> 27. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
> 28. OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
> 29. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 13 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 13 more
> 30. OBJECTS_GENERATION: 5 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D and 1 more); 16 objects (LUREABLE_A, REVEALER_TEMPORARY, PH_GENERIC_OFF, UNGULATE_B, UNGULATE_A, CROCODILE and 3 more); asks for EMPIRE_WARS_MODE, SAFE_LUREABLE, COMBINE_UNGULATE, SYMBIOSIS_A and 7 more
> 31. OBJECTS_GENERATION: 13 names (EXTRA_STUFF, LM_A, LF_A, LM_B and 9 more); 23 objects (PH_HYBRID_ON, TREE_REEDS, LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, FARM); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 11 more
> 32. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
> 33. OBJECTS_GENERATION: 6 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF)
> 34. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
> 35. OBJECTS_GENERATION: 8 names
> 36. OBJECTS_GENERATION: 1 name
> 37. OBJECTS_GENERATION: 2 objects
> 38. OBJECTS_GENERATION: 1 object
>
> The script has 173,069 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `the else of NOMAD_START`, then `the else of INFINITE_RESOURCES`.
>
> Names that exist: REVEALER_TEMPORARY = 127, PH_COMPOSITE_ON = 602, PH_GENERIC_OFF = 649, EMPIRE_WARS_MODE, CROCODILE = 1031, COMBINE_UNGULATE, NERITIC_A = 69, LUREABLE_A = 48, UNGULATE_B = 1239, UNGULATE_A = 65, TERRAIN_SHALLOWS = 4, BASE_TERRAIN = 100, O_STRAGGLER = 1248, LEGACY_RELICS, LIMIT_GENERATION, TOWN_HERDABLE, INVALID_FOREST, VALID_FOREST, EIGHT_GENERATION, SEVEN_GENERATION, SIX_GENERATION, FIVE_GENERATION, FOUR_GENERATION, THREE_GENERATION, and 825 more.
>
> Actor areas that are taken: 811 (PH_GENERIC_OFF), 91 (STONE), 912 (PH_GENERIC_OFF), 910 (PH_GENERIC_OFF), 911 (PH_GENERIC_OFF), 82 (GOLD), 822 (PH_GENERIC_OFF), 820 (PH_GENERIC_OFF), 821 (PH_GENERIC_OFF), 5100 (PH_GENERIC_OFF), 5101 (PH_GENERIC_OFF), 5102 (PH_GENERIC_OFF), 5103 (PH_GENERIC_OFF), 2000 (PH_GENERIC_OFF), 20 (HERDABLE_A), 21 (HERDABLE_A), 22 (HERDABLE_A), 23 (HERDABLE_A), 24 (HERDABLE_A), 25 (HERDABLE_A).
>
> The last lines:
> ```rms
> 							if SEVEN_A
> 								avoid_actor_area 6018 /* Minimum Player Distance */
> 							elseif SEVEN_B
> 								avoid_actor_area 6019 /* Minimum Player Distance */
> 							elseif SEVEN_C
> 								avoid_actor_area 6020 /* Minimum Player Distance */
> 							elseif SEVEN_D
> 								avoid_actor_area 6021 /* Minimum Player Distance */
> 							elseif SEVEN_E
> 								avoid_actor_area 6022 /* Minimum Player Distance */
> 							elseif SEVEN_F
> 								avoid_actor_area 6023 /* Minimum Player Distance */
> 							elseif SEVEN_G
> 								avoid_actor_area 6024 /* Minimum Player Distance */
> 							endif
> 						}
>
> 						if FAT_HERDABLE
> 						else
> 							create_object HERDABLE_A
> 							{
> 								set_place_for_every_player
> 								set_gaia_object_only
> 								actor_area_to_place_in 24
>
> 								actor_area 25
> 								actor_area_radius 16
> 							}
> 						endif
> 					endif
> 				endif
> ```
>
> Write chapter 30 of 38, and only that: OBJECTS_GENERATION: 5 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D and 1 more); 16 objects (LUREABLE_A, REVEALER_TEMPORARY, PH_GENERIC_OFF, UNGULATE_B, UNGULATE_A, CROCODILE and 3 more); asks for EMPIRE_WARS_MODE, SAFE_LUREABLE, COMBINE_UNGULATE, SYMBIOSIS_A and 7 more
> Close every block that you open.

**Vitruvius:** > *[Map of 3,635 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - a block `{ }` or a lot `start_random` is left open at the end: the chapter was cut off or not closed
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 6,453 characters, whole in the lesson itself.]*

---

### 242

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Shoals, in the Tropical manner, with monastery and fishing ship. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 32 names
> 2. before the first section: 145 names
> 3. before the first section: 152 names
> 4. before the first section: 139 names
> 5. before the first section: 103 names
> 6. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
> 7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 8. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 9. PLAYER_SETUP: 8 names (PRELIMINARIES, EMPIRE_WARS, FEUDAL_AGE_START, NOMAD_START and 2 more); 105 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, NOMAD_MAP and 5 more
> 10. PLAYER_SETUP: 16 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 12 more); 91 changes to the game with `effect_amount`
> 11. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: the lands of the players; 1 other land; hills; 32 patches of ground (WATER_A, BETWEEN_TERRAIN, BASE_TERRAIN, TERRAIN_SHALLOWS, BASE_FOREST, BASE_FOREST_VARIATION_A and 10 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 20 more
> 12. CONNECTION_GENERATION: roads
> 13. OBJECTS_GENERATION: remarks and small settings
> 14. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 15. OBJECTS_GENERATION: 28 objects
> 16. OBJECTS_GENERATION: 40 objects
> 17. OBJECTS_GENERATION: 19 objects
> 18. OBJECTS_GENERATION: 19 objects
> 19. OBJECTS_GENERATION: 14 objects
> 20. OBJECTS_GENERATION: 4 names
> 21. OBJECTS_GENERATION: 9 objects
> 22. OBJECTS_GENERATION: 1 name
> 23. OBJECTS_GENERATION: 12 names
> 24. OBJECTS_GENERATION: 12 objects
> 25. OBJECTS_GENERATION: 12 objects
> 26. OBJECTS_GENERATION: 1 name
> 27. OBJECTS_GENERATION: 2 objects
> 28. OBJECTS_GENERATION: 1 object
>
> The script has 60,233 characters so far and stands in <PLAYER_SETUP>. Still open: `if PRELIMINARIES`.
>
> Names that exist: PLANT_WEEDS = 1364, PLANT_UNDERBRUSH_FLOWER = 1352, PLANT_UNDERBRUSH = 1353, PLANT_SHRUB_DRY = 1363, PLANT_SHRUB_GREEN = 1362, PLANT_RAINFOREST_FLOWER = 1355, PLANT_RAINFOREST = 1354, PLANT_JUNGLE = 1351, PLANT_FLOWERS = 1366, PLANT_DEAD = 1365, PLANT_BUSH_DRY = 1361, PLANT_BUSH_GREEN = 1360, SEA_TOWER = 785, TREE_MANGROVE = 1144, TREE_PINE = 350, IBEX = 1239, ZEBRA = 1019, OSTRICH = 1026, DEER = 65, BIRD_B = 1056, BIRD_A = 96, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, and 781 more.
>
> The last lines:
> ```rms
> 		effect_amount GAIA_SET_ATTRIBUTE RUBBLE_DORMITION_CATHEDRAL ATTR_STORAGE_VALUE 30000
> 		effect_amount GAIA_SET_ATTRIBUTE RUBBLE_ACCURSED_TOWER ATTR_STORAGE_VALUE 30000
> 		effect_amount GAIA_SET_ATTRIBUTE RUBBLE_TOWER_OF_FLIES ATTR_STORAGE_VALUE 30000
> 		effect_amount GAIA_SET_ATTRIBUTE RUBBLE_MOSQUE ATTR_STORAGE_VALUE 30000
> 		effect_amount GAIA_SET_ATTRIBUTE RUBBLE_GRANARY ATTR_STORAGE_VALUE 30000
> 		effect_amount GAIA_SET_ATTRIBUTE RUBBLE_AMPHITHEATRE ATTR_STORAGE_VALUE 30000
> 		effect_amount GAIA_SET_ATTRIBUTE RUBBLE_PYRAMID ATTR_STORAGE_VALUE 30000
> 		effect_amount GAIA_SET_ATTRIBUTE RUBBLE_GREAT_PYRAMID ATTR_STORAGE_VALUE 30000
> 		effect_amount GAIA_SET_ATTRIBUTE RUBBLE_AACHEN_CATHEDRAL ATTR_STORAGE_VALUE 30000
> 		effect_amount GAIA_SET_ATTRIBUTE RUBBLE_COLOSSEUM ATTR_STORAGE_VALUE 30000
> 		effect_amount GAIA_SET_ATTRIBUTE RUBBLE_DONJON ATTR_STORAGE_VALUE 30000
> ```
>
> Write chapter 10 of 28, and only that: PLAYER_SETUP: 16 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 12 more); 91 changes to the game with `effect_amount`
> Close every block that you open.

**Vitruvius:** > *[Map of 7,662 characters, whole in the lesson itself.]*

---

### 243

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Ring Nothing1: leaves, with forage.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION: the lands of the players
> 2. OBJECTS_GENERATION: 1 name (REED_TREE); 33 objects (TOWN_CENTER, VILLAGER, KING, REED_TREE, FORAGE, GOLD and 1 more); asks for REGICIDE
> 3. OBJECTS_GENERATION: 32 objects (GOLD, STONE, REED_TREE, FORAGE)
> 4. OBJECTS_GENERATION: 27 objects (GOLD, STONE, REED_TREE, FORAGE)
>
> The script has 13,517 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: REED_TREE = 1350.
>
> The last lines:
> ```rms
> 	min_distance_to_players 62
> 	max_distance_to_players 62
> 	resource_delta -25
> }
> create_object GOLD
> {
> 	number_of_objects 9320
> 	set_place_for_every_player
> 	set_gaia_object_only
> 	set_scaling_to_map_size
> 	min_distance_to_players 63
> 	max_distance_to_players 63
> 	resource_delta -700
> }
> create_object STONE
> {
> 	number_of_objects 9320
> 	set_place_for_every_player
> 	set_gaia_object_only
> 	set_scaling_to_map_size
> 	min_distance_to_players 64
> 	max_distance_to_players 64
> 	resource_delta -250
> }
> create_object REED_TREE
> {
> 	number_of_objects 9320
> 	set_place_for_every_player
> 	set_gaia_object_only
> 	set_scaling_to_map_size
> 	min_distance_to_players 65
> 	max_distance_to_players 65
> 	resource_delta 50
> }
> create_object FORAGE
> {
> 	number_of_objects 9320
> 	set_place_for_every_player
> 	set_gaia_object_only
> 	set_scaling_to_map_size
> 	min_distance_to_players 66
> 	max_distance_to_players 66
> 	resource_delta -25
> }
> ```
>
> Write chapter 4 of 4, and only that: OBJECTS_GENERATION: 27 objects (GOLD, STONE, REED_TREE, FORAGE)
> Close every block that you open.

**Vitruvius:** > *[Map of 5,378 characters, whole in the lesson itself.]*

---

[Next page](great_v1_17.md)
