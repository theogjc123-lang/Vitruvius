# Giant maps, chapter by chapter, page 6 of 30

### 79

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Sandrift, in the African manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 7 names
> 2. before the first section: 59 names
> 3. before the first section: 142 names
> 4. before the first section: 144 names
> 5. before the first section: 230 names
> 6. before the first section: 165 names
> 7. before the first section: 250 names
> 8. before the first section: 302 names
> 9. PLAYER_SETUP: 12 names
> 10. PLAYER_SETUP: 17 names
> 11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players
> 12. TERRAIN_GENERATION: 19 patches of ground
> 13. TERRAIN_GENERATION: 47 names
> 14. TERRAIN_GENERATION: 54 patches of ground
> 15. TERRAIN_GENERATION: 9 patches of ground
> 16. TERRAIN_GENERATION: 8 patches of ground
> 17. TERRAIN_GENERATION: 51 patches of ground
> 18. TERRAIN_GENERATION: 71 patches of ground
> 19. TERRAIN_GENERATION: 44 patches of ground
> 20. OBJECTS_GENERATION: remarks and small settings
> 21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 22. OBJECTS_GENERATION: 28 objects
> 23. OBJECTS_GENERATION: 44 objects
> 24. OBJECTS_GENERATION: 2 names
> 25. OBJECTS_GENERATION: 17 objects
> 26. OBJECTS_GENERATION: 12 objects
> 27. OBJECTS_GENERATION: 13 objects
> 28. OBJECTS_GENERATION: 1 name
> 29. OBJECTS_GENERATION: 5 objects (PREDATOR_A, O_STRAGGLER, TREE_DEAD, RELIC); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS_MODE, LEGACY_RELICS and 7 more
> 30. OBJECTS_GENERATION: 9 objects (GOLD, STONE, SHRUB, UNGULATE_B, HERDABLE_B, NERITIC_A and 1 more); asks for INFINITE_RESOURCES, LUDIKRIS_MAP
> 31. OBJECTS_GENERATION: 13 names (EXTRA_STUFF, LM_A, LF_A, LM_B and 9 more); 21 objects (PH_WATER_ON, TREE_REEDS, LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 11 more
> 32. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, MILL, VILLAGER, FARM, PH_GENERIC_ON); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
> 33. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
> 34. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
> 35. OBJECTS_GENERATION: 9 names (LM_C, LF_C, LM_D, LF_D and 5 more); 25 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE and 3 more); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 9 more
> 36. OBJECTS_GENERATION: 2 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
> 37. OBJECTS_GENERATION: 1 object (RELIC); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME and 10 more
>
> The script has 197,180 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `if EXTRA_STUFF`, then `if EMPIRE_WARS_MODE`.
>
> Names that exist: PH_GENERIC_OFF = 649, MINING_CAMP = 584, LUMBER_CAMP = 562, VILLAGER = 83, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, LIMIT_GENERATION, TOWN_HERDABLE, INVALID_FOREST, VALID_FOREST, EIGHT_GENERATION, SEVEN_GENERATION, SIX_GENERATION, and 837 more.
>
> Actor areas that are taken: 24 (HERDABLE_A), 25 (HERDABLE_A), 30 (LUREABLE_A), 50 (PREDATOR_A), 60 (O_STRAGGLER), 100 (RELIC), 130 (SHRUB), 140 (UNGULATE_B), 150 (HERDABLE_B), 400 (NERITIC_A), 401 (NERITIC_A), 410 (PH_WATER_ON), 411 (PH_WATER_ON), 420 (TREE_REEDS), 421 (TREE_REEDS), 1000 (PH_GENERIC_OFF), 1001 (MILL), 1100 (VILLAGER), 1030 (PH_GENERIC_ON), 1130 (PH_GENERIC_ON).
>
> The last lines:
> ```rms
> 							min_distance_group_placement 3
> 							max_distance_to_other_zones 2
> 							avoid_forest_zone 2
> 							avoid_cliff_zone 2
>
> 							actor_area 1030
> 							actor_area_radius 8
>
> 							avoid_actor_area 802 /* Minimum Primary Gold Divider */
> 							avoid_actor_area 812 /* Minimum Secondary Gold Divider */
> 							avoid_actor_area 822 /* Minimum Tertiary Gold Divider */
> 							avoid_actor_area 902 /* Minimum Primary Stone Divider */
> 							avoid_actor_area 912 /* Minimum Secondary Stone Divider */
> 						}
>
> 						create_object PH_GENERIC_ON
> 						{
> 							second_object FISHING_SHIP
> 							set_place_for_every_player
> 							number_of_objects 4
> 							find_closest
> 							terrain_to_place_on WATER_B
> 							actor_area_to_place_in 1030 /* Dock */
>
> 							actor_area 1130
> 							actor_area_radius 1
>
> 							avoid_actor_area 1130 /* Fishing Ship */
> 						}
> 					endif
> ```
>
> Write chapter 33 of 37, and only that: OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
> Close every block that you open.

**Vitruvius:** > *[Map of 5,405 characters, whole in the lesson itself.]*

---

### 80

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
> 8. TERRAIN_GENERATION: 13 patches of ground
> 9. OBJECTS_GENERATION: 15 objects
> 10. OBJECTS_GENERATION: 11 objects
> 11. OBJECTS_GENERATION: 7 objects
> 12. OBJECTS_GENERATION: 6 objects
> 13. OBJECTS_GENERATION: 12 objects
> 14. OBJECTS_GENERATION: 21 objects
> 15. ELEVATION_GENERATION and CLIFF_GENERATION and CONNECTION_GENERATION: hills
>
> The script has 12,795 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: EXTRA_LOW_BOAR, LOW_BOAR, EXTRA_HIGH_BOAR, HIGH_BOAR, STANDARD_BOAR, NO_BOAR_GROUPS, EXTRA_LOW_BOAR_GROUPS, LOW_BOAR_GROUPS, EXTRA_HIGH_BOAR_GROUPS, HIGH_BOAR_GROUPS, STANDARD_BOAR_GROUPS, EXTRA_LOW_DEER, LOW_DEER, EXTRA_HIGH_DEER, HIGH_DEER, STANDARD_DEER, NO_DEER_GROUPS, EXTRA_LOW_DEER_GROUPS, LOW_DEER_GROUPS, EXTRA_HIGH_DEER_GROUPS, HIGH_DEER_GROUPS, STANDARD_DEER_GROUPS, EXTRA_LOW_SHEEP, LOW_SHEEP, and 145 more.
>
> The last lines:
> ```rms
> #define			EXTRA_LOW_DEER_GROUPS
> percent_chance		1
> #define			NO_DEER_GROUPS
> end_random
>
> start_random
> percent_chance		40
> #define			STANDARD_DEER
> percent_chance		30
> #define			HIGH_DEER
> percent_chance		8
> #define			EXTRA_HIGH_DEER
> percent_chance		20
> #define			LOW_DEER
> percent_chance		2
> #define			EXTRA_LOW_DEER
> end_random
>
> /* Select Boar or Javelina Level */
> start_random
> percent_chance		40
> #define			STANDARD_BOAR_GROUPS
> percent_chance		23
> #define			HIGH_BOAR_GROUPS
> percent_chance		6
> #define			EXTRA_HIGH_BOAR_GROUPS
> percent_chance		23
> #define			LOW_BOAR_GROUPS
> percent_chance		6
> #define			EXTRA_LOW_BOAR_GROUPS
> percent_chance		2
> #define			NO_BOAR_GROUPS
> end_random
>
> start_random
> percent_chance		40
> #define			STANDARD_BOAR
> percent_chance		30
> #define			HIGH_BOAR
> percent_chance		8
> #define			EXTRA_HIGH_BOAR
> percent_chance		20
> #define			LOW_BOAR
> percent_chance		2
> #define			EXTRA_LOW_BOAR
> end_random
> ```
>
> Write chapter 3 of 15, and only that: PLAYER_SETUP: 67 names (STANDARD_SHORE_FISH, HIGH_SHORE_FISH, EXTRA_HIGH_SHORE_FISH, LOW_SHORE_FISH and 63 more)
> Close every block that you open.

**Vitruvius:** > *[Map of 3,506 characters, whole in the lesson itself.]*

---

### 81

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Canals: shallows and water shallow, with oysters. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 18 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP: 28 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 23 more); asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
2. LAND_GENERATION: 11 names (FOREST_BASE, FOREST_CLUMPING, FOREST_AVOIDANCE, FOREST_ELEVATION and 2 more); 23 other lands; asks for MAPSIZE_ABOVE_LARGE, MAPSIZE_ABOVE_NORMAL, MAPSIZE_ABOVE_MEDIUM, MAPSIZE_ABOVE_SMALL and 3 more
3. LAND_GENERATION: 22 other lands
4. LAND_GENERATION: 22 other lands (part 2)
5. LAND_GENERATION: 22 other lands (part 3)
6. LAND_GENERATION: 22 other lands (part 4)
7. LAND_GENERATION: 22 other lands (part 5)
8. LAND_GENERATION: 22 other lands (part 6)
9. LAND_GENERATION: 22 other lands (part 7)
10. LAND_GENERATION: 22 other lands (part 8)
11. LAND_GENERATION: 22 other lands (part 9)
12. LAND_GENERATION: 22 other lands (part 10)
13. CLIFF_GENERATION: the lands of the players; 18 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 10 more
14. TERRAIN_GENERATION: 42 patches of ground (PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN); asks for MAPSIZE_ABOVE_MONSTROUS, MAPSIZE_ABOVE_INCREDIBLE, MAPSIZE_ABOVE_COLOSSAL, MAPSIZE_ABOVE_ENORMOUS and 2 more
15. TERRAIN_GENERATION: 41 patches of ground (PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN); asks for MAPSIZE_ABOVE_HUGE, MAPSIZE_ABOVE_LARGE, MAPSIZE_ABOVE_NORMAL, MAPSIZE_ABOVE_MEDIUM and 3 more
16. TERRAIN_GENERATION: 65 patches of ground (SPAWN_TERRAIN, BASE_TERRAIN, BASE_FOREST, PLACEHOLDER_TERRAIN_A, EDGE_TERRAIN, BASE_BLEND_A and 7 more)
17. CONNECTION_GENERATION: remarks and small settings
18. OBJECTS_GENERATION: 35 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, HERDABLE_GROUPS and 27 more); 8 objects (PLACEHOLDER_GENERIC_TILE, OYSTERS, STUMP, PLACEHOLDER_HYBRID_TILE); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 7 more

---

### 82

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Shipwreck: shallows azure, water medium and water shallow, with nine bands. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 159 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, M_STRAGGLER and 37 more); asks for ANTIQUITY_MODE, THEME_SELECTION, OVERWRITES, MAP_CONSTANTS and 5 more
> 2. PLAYER_SETUP: 3 names (CONFINED_INCREASE, WATER_DEFAULT); 4 changes to the game with `effect_amount`; asks for CONFINED_SETUP
> 3. LAND_GENERATION: 34 names (CIRCLE_TILES, CIRCLE_BASE, CIRCLE_CLUMPING, CIRCLE_AVOIDANCE and 4 more); 20 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 13 more
> 4. LAND_GENERATION: 25 other lands; asks for SHALLOW_GENERATION_B
> 5. LAND_GENERATION: 24 other lands; asks for SHALLOW_GENERATION_A, SHALLOW_GENERATION_B
> 6. LAND_GENERATION: 25 other lands
> 7. LAND_GENERATION: the lands of the players
> 8. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: hills
> 9. TERRAIN_GENERATION: 33 patches of ground
> 10. TERRAIN_GENERATION: 40 patches of ground
> 11. TERRAIN_GENERATION: 48 patches of ground
> 12. OBJECTS_GENERATION: remarks and small settings
> 13. OBJECTS_GENERATION: 16 names
> 14. OBJECTS_GENERATION: 4 objects
> 15. OBJECTS_GENERATION: 3 objects
> 16. OBJECTS_GENERATION: 2 objects
> 17. OBJECTS_GENERATION: 6 objects
> 18. OBJECTS_GENERATION: 11 names
>
> Write chapter 1 of 18, and only that: before the first section: 159 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, M_STRAGGLER and 37 more); asks for ANTIQUITY_MODE, THEME_SELECTION, OVERWRITES, MAP_CONSTANTS and 5 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,387 characters, whole in the lesson itself.]*

---

### 83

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
> The script has 1,835 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: HILL_TERRAIN = 76, HILL_FOREST = 19, CONFINED_INCREASE = 1, WATER_POND, EMPIRE_WARS_WOOD_TERRAIN = 76, BLOCK_TERRAIN = 70, HILL_TREE = 350, BASE_BLEND_D = 100, BASE_BLEND_C = 12, BASE_BLEND_B = 9, BASE_BLEND_A = 0, BASE_TERRAIN_VARIATION_B = 123, BASE_TERRAIN_VARIATION_A = 122, BASE_TERRAIN = 0, BASE_FOREST_VARIATION = 20, BASE_FOREST = 10, SPAWN_TERRAIN = 0, SPAWN_FOREST = 10, SEABED_TERRAIN = 2, BEACH_TERRAIN = 2, STRAGGLER_NEUTRAL = 1053, STRAGGLER_SPAWN = 349, MAP_CONSTANTS, OVERWRITES, and 4 more.
>
> The last lines:
> ```rms
>
> 	#const SPAWN_FOREST 10
> 	#const SPAWN_TERRAIN 0
>
> 	#const BASE_FOREST 10
> 	#const BASE_FOREST_VARIATION 20
>
> 	#const BASE_TERRAIN 0
> 	#const BASE_TERRAIN_VARIATION_A 122
> 	#const BASE_TERRAIN_VARIATION_B 123
> 	#const BASE_BLEND_A 0
> 	#const BASE_BLEND_B 9
> 	#const BASE_BLEND_C 12
> 	#const BASE_BLEND_D 100
>
> 	#const HILL_FOREST 19
> 	#const HILL_TERRAIN 76
> 	#const HILL_TREE 350 /* Pine Tree */
>
> 	#const BLOCK_TERRAIN 70
>
> 	#const EMPIRE_WARS_WOOD_TERRAIN 76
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
> 	ai_info_map_type ARABIA 0 0
>
> 	if CONFINED_SETUP
> 		#const CONFINED_INCREASE 1.2
> 	else
> 		#const CONFINED_INCREASE 1
> 	endif
> ```
>
> Write chapter 2 of 6, and only that: LAND_GENERATION: 8 names (HILL_TILES, HILL_BASE, HILL_CLUMPING, HILL_BORDER and 4 more); 19 other lands
> Close every block that you open.

**Vitruvius:** > *[Map of 6,513 characters, whole in the lesson itself.]*

---

### 84

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Shipwreck: shallows azure, water medium and water shallow, with nine bands. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 159 names
> 2. PLAYER_SETUP: 3 names
> 3. LAND_GENERATION: 34 names
> 4. LAND_GENERATION: 25 other lands
> 5. LAND_GENERATION: 24 other lands
> 6. LAND_GENERATION: 25 other lands
> 7. LAND_GENERATION: the lands of the players; 40 other lands; asks for SHALLOW_GENERATION_B, SHALLOW_GENERATION_A, MAPSIZE_BELOW_SMALL, MAPSIZE_SMALL and 2 more
> 8. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: hills; 37 patches of ground (BASE_TERRAIN, PLACEHOLDER_TERRAIN_A, MIDDLE_TERRAIN, MIDDLE_EDGE); asks for COLLAPSE
> 9. TERRAIN_GENERATION: 33 patches of ground (MIDDLE_TERRAIN, PLACEHOLDER_TERRAIN_A, MIDDLE_EDGE, COASTAL_TERRAIN, CENTRE_TERRAIN); asks for COLLAPSE, MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL and 11 more
> 10. TERRAIN_GENERATION: 40 patches of ground (PLACEHOLDER_TERRAIN_A, MIDDLE_TERRAIN, CENTRE_TERRAIN, CENTRE_BLEND, BASE_FOREST_EDGE, BASE_FOREST and 14 more); asks for MAPSIZE_ABOVE_TINY
> 11. TERRAIN_GENERATION: 48 patches of ground (BASE_TERRAIN, MIDDLE_TERRAIN); asks for COLLAPSE
> 12. OBJECTS_GENERATION: remarks and small settings
> 13. OBJECTS_GENERATION: 16 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, VILLAGER_DISTANCE and 12 more); 8 objects (PLACEHOLDER_GENERIC, REVEALER_TEMPORARY_MEDIUM); asks for TERRAIN_DEBUGGING, PRELIMINARIES
> 14. OBJECTS_GENERATION: 4 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for INFINITE_RESOURCES
> 15. OBJECTS_GENERATION: 3 objects (STONE, PLACEHOLDER_GENERIC, HERDABLE_B)
> 16. OBJECTS_GENERATION: 2 objects
> 17. OBJECTS_GENERATION: 6 objects
> 18. OBJECTS_GENERATION: 11 names
>
> The script has 62,906 characters so far and stands in <TERRAIN_GENERATION>. No `if` is open.
>
> Names that exist: MIDDLE_TERRAIN = 76, MIDDLE_FOREST_VARIATION = 10, MIDDLE_FOREST = 20, BASE_TERRAIN = 12, BASE_FOREST_VARIATION_B = 88, BASE_FOREST_VARIATION_A = 19, BASE_FOREST_EDGE = 89, BASE_FOREST = 88, COLLAPSE, SHALLOW_GENERATION_B, SHALLOW_GENERATION_A, CIRCLE_IDENTIFICATION = 500, CIRCLE_ELEVATION = 0, CIRCLE_AVOIDANCE = 0, CIRCLE_CLUMPING = 15, CIRCLE_BASE = 7, CIRCLE_TILES = 278, CONFINED_INCREASE = 1, WATER_DEFAULT, COASTAL_AESTHETIC = 1358, CENTRE_AESTHETIC_B = 1360, CENTRE_AESTHETIC_A = 1362, CAPTURE_TERRAIN = 12, CENTRE_BLEND = 3, and 27 more.
>
> The last lines:
> ```rms
> 	}
>
> 	create_terrain WATER_SHALLOW
> 	{
> 		base_terrain WATER_MEDIUM
> 		land_percent 2
> 		number_of_clumps 64
> 		set_scale_by_groups
> 		beach_terrain BEACH_TERRAIN
> 		terrain_mask 1
> 	}
>
> 	create_terrain WATER_MEDIUM
> 	{
> 		base_terrain PLACEHOLDER_TERRAIN_A
> 		land_percent 100
> 		number_of_clumps 512
> 		set_scale_by_groups
> 		beach_terrain BEACH_TERRAIN
> 	}
>
> 	create_terrain MIDDLE_BLEND_A
> 	{
> 		base_terrain MIDDLE_TERRAIN
> 		land_percent 1
> 		number_of_clumps 12
> 		set_scale_by_groups
> 		beach_terrain BEACH_TERRAIN
> 		terrain_mask 1
> 	}
>
> 	create_terrain MIDDLE_BLEND_B
> 	{
> 		base_terrain MIDDLE_TERRAIN
> 		land_percent 1
> 		number_of_clumps 12
> 		clumping_factor -10
> 		set_scale_by_groups
> 		beach_terrain BEACH_TERRAIN
> 		terrain_mask 1
> 	}
>
> 	create_terrain MIDDLE_BLEND_C
> 	{
> 		base_terrain MIDDLE_TERRAIN
> 		land_percent 2
> 		number_of_clumps 12
> 		set_scale_by_groups
> 		beach_terrain BEACH_TERRAIN
> 		terrain_mask 1
> 	}
> ```
>
> Write chapter 11 of 18, and only that: TERRAIN_GENERATION: 48 patches of ground (BASE_TERRAIN, MIDDLE_TERRAIN); asks for COLLAPSE
> Close every block that you open.

**Vitruvius:** > *[Map of 7,750 characters, whole in the lesson itself.]*

---

### 85

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Haboob, in the Eastern manner, with wall, monastery and cactus. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names
> 2. before the first section: 22 names
> 3. before the first section: 145 names
> 4. before the first section: 152 names
> 5. before the first section: 139 names
> 6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
> 7. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
> 8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
> 11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 131 changes to the game with `effect_amount`
> 12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: the lands of the players; 2 other lands; hills; 32 patches of ground (OUTSIDE_TERRAIN, OUTSIDE_FOREST, OUTSIDE_FOREST_VARIATION, OUTSIDE_RING_BLEND, BASE_BLEND_A, BASE_TERRAIN); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 12 more
> 13. CONNECTION_GENERATION: roads
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 16. OBJECTS_GENERATION: 24 objects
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
> The script has 50,855 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: RUBBLE_HUT_G = 1461, RUBBLE_HUT_F = 1460, RUBBLE_HUT_E = 1459, RUBBLE_HUT_D = 1458, RUBBLE_HUT_C = 1457, RUBBLE_HUT_B = 1456, RUBBLE_HUT_A = 1455, RUBBLE_YURT_H = 1454, RUBBLE_YURT_G = 1453, RUBBLE_YURT_F = 1452, RUBBLE_YURT_E = 1451, RUBBLE_YURT_D = 1450, RUBBLE_YURT_C = 1449, RUBBLE_YURT_B = 1448, RUBBLE_YURT_A = 1447, RUBBLE_FEITORIA = 1446, RUBBLE_WONDER = 1445, RUBBLE_BOMBARD_TOWER = 1439, RUBBLE_TOWER_IMPERIAL = 1438, RUBBLE_TOWER_CASTLE = 1437, RUBBLE_TOWER_FEUDAL = 1436, RUBBLE_HOUSE_CASTLE = 1435, RUBBLE_HOUSE_FEUDAL = 1434, RUBBLE_TOWN_CENTER_IMPERIAL = 1433, RUBBLE_TOWN_CENTER_CASTLE = 1432, RUBBLE_TOWN_CENTER_FEUDAL = 1431, RUBBLE_CASTLE = 1430, RUBBLE_TRADE_WORKSHOP = 1429, RUBBLE_UNIVERSITY_IMPERIAL = 1428, RUBBLE_UNIVERSITY_CASTLE = 1427, RUBBLE_SIEGE_WORKSHOP_IMPERIAL = 1426, RUBBLE_SIEGE_WORKSHOP_CASTLE = 1425, RUBBLE_MARKET_IMPERIAL = 1424, RUBBLE_MARKET_CASTLE = 1423, RUBBLE_MARKET_FEUDAL = 1422, RUBBLE_MONASTERY = 1421, RUBBLE_BLACKSMITH_CASTLE = 1420, RUBBLE_BLACKSMITH_FEUDAL = 1419, RUBBLE_STABLE_CASTLE = 1418, RUBBLE_STABLE_FEUDAL = 1417, RUBBLE_ARCHERY_RANGE_CASTLE = 1416, RUBBLE_ARCHERY_RANGE_FEUDAL = 1415, RUBBLE_BARRACKS_CASTLE = 1414, RUBBLE_BARRACKS_FEUDAL = 1413, RUBBLE_MILL_CASTLE = 1412, RUBBLE_MILL_FEUDAL = 1411, RUBBLE_MINING_CAMP_DARK = 1410, RUBBLE_LUMBER_CAMP_DARK = 1409, RUBBLE_TOWN_CENTER_DARK = 1408, RUBBLE_PALISADE = 1407, RUBBLE_OUTPOST = 1405, RUBBLE_MILL_DARK = 1404, RUBBLE_HOUSE_DARK = 1403, RUBBLE_BARRACKS_DARK = 1402, RUBBLE_FENCE = 1065, RUBBLE_8 = 148, RUBBLE_6 = 147, RUBBLE_4 = 146, RUBBLE_3 = 145, RUBBLE_2 = 144, RUBBLE_1 = 143, ANIMAL_BLOOD_BIG = 1612, ANIMAL_BLOOD_SMALL = 1611, REGICIDE_BUILDING, and 732 more.
>
> The last lines:
> ```rms
> 		#const RUBBLE_TOWER_OF_FLIES 1495
> 		#const RUBBLE_MOSQUE 1496
> 		#const RUBBLE_GRANARY 1499
> 		#const RUBBLE_AMPHITHEATRE 1514
> 		#const RUBBLE_PYRAMID 1515
> 		#const RUBBLE_GREAT_PYRAMID 1516
> 		#const RUBBLE_AACHEN_CATHEDRAL 1517
> 		#const RUBBLE_COLOSSEUM 1520
> 		#const RUBBLE_DONJON 1524
>
> 		#const IMPALED_HEAD 821
> 		#const IMPALED_CORPSE 1315
> 	endif
>
> 	#const AMOUNT_WORKSHOP_TRICKLE_FOOD 242
> 	#const AMOUNT_WORKSHOP_TRICKLE_WOOD 243
> 	#const AMOUNT_WORKSHOP_TRICKLE_STONE 244
> 	#const AMOUNT_WORKSHOP_TRICKLE_GOLD 245
>
> 	#define SPECIAL_OBJECTS /* ---- Special Objects ---- */
> 	if SPECIAL_OBJECTS
> 		#const BARRIER_OBJECT 768 /* On-Grid Object - cannot be a player object, invisible tree that is impasseble until it is cut by a ground attack */
> 		#const TERRAIN_BLOCKER 1613 /* On-Grid Object - doesn't allow objects to generate on the same tile, must not be used as player object */
> 	endif
> endif
> ```
>
> Write chapter 10 of 29, and only that: PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,512 characters, whole in the lesson itself.]*

---

### 86

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Shrubland, in the African manner, with wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 30 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 6 names (THEME_AFRICAN, COLLAPSE, ENABLE_CLIFFS, ENABLE_FORAGERS and 2 more)
2. before the first section: 66 names (S_STRAGGLER, O_STRAGGLER, BEACH_TERRAIN, SPAWN_TERRAIN and 62 more); asks for OVERWRITES, MAP_CONSTANTS
3. before the first section: 142 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 23 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 144 names (PREDATOR_A, PREDATOR_B, NERITIC_A, AQUATIC_A and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
5. before the first section: 230 names (UNGULATE_A, UNGULATE_B, LUREABLE_A, LUREABLE_B and 24 more); asks for THREE_A, THREE_B, THREE_C, TWO_A and 12 more
6. before the first section: 165 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 160 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
10. PLAYER_SETUP: 18 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 14 more); 126 changes to the game with `effect_amount`
11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; hills; cliffs; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 15 more
12. TERRAIN_GENERATION: 28 patches of ground (FIRST_TRANSITION, PLACEHOLDER_TERRAIN, BASE_TERRAIN, SALT_TERRAIN, SECOND_TRANSITION, OUTSIDE_TERRAIN and 1 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 12 more
13. TERRAIN_GENERATION: 38 patches of ground (OUTSIDE_TERRAIN, SPAWN_FOREST, OUTSIDE_TERRAIN_BLEND_A, OUTSIDE_TERRAIN_BLEND_B, BASE_BLEND_A, BASE_BLEND_B and 2 more); asks for COLLAPSE
14. OBJECTS_GENERATION: remarks and small settings
15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
16. OBJECTS_GENERATION: 28 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 6 more
17. OBJECTS_GENERATION: 38 objects (PH_GENERIC_OFF)
18. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 28 objects (VILLAGER_BLOCKER, ROCK_B, SHRUB, PH_GENERIC_OFF, PH_GENERIC_ON, ESCALATION_REVEALER and 2 more); asks for EMPIRE_WARS_MODE, CENTRALISE_OBJECT, NOMAD_START, ESCALATION_MODE and 13 more
19. OBJECTS_GENERATION: 10 objects (PH_COMPOSITE_ON, PH_COMPOSITE_OFF, WALL, MONASTERY); asks for CENTRALISE_OBJECT, NOMAD_START, REGICIDE, CAPTURE_THE_RELIC and 4 more
20. OBJECTS_GENERATION: 14 objects (S_STRAGGLER, PH_GENERIC_OFF, SHRUB, GOLD); asks for NOMAD_START, DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS_MODE and 1 more
21. OBJECTS_GENERATION: 8 objects (PH_GENERIC_OFF, STONE); asks for DEBUG_MODE, EMPIRE_WARS_MODE
22. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 14 more
23. OBJECTS_GENERATION: 9 objects (PREDATOR_A, O_STRAGGLER, RELIC, GOLD, STONE, UNGULATE_B and 2 more); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS_MODE, LEGACY_RELICS and 8 more
24. OBJECTS_GENERATION: 13 names (EXTRA_STUFF, LM_A, LF_A, LM_B and 9 more); 22 objects (PH_WATER_ON, TREE_REEDS, LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, FARM); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 11 more
25. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
26. OBJECTS_GENERATION: 6 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF)
27. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
28. OBJECTS_GENERATION: 8 names (LM_C, LF_C, LM_D, LF_D and 4 more); 19 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 8 more
29. OBJECTS_GENERATION: 1 name (AESTHETICS); 16 objects (BIRD_A, BIRD_B, BOULDER_A, BOULDER_B, TREE_ACACIA, PH_GENERIC_ON and 1 more); asks for AESTHETICS
30. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more

---

### 87

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Sheepfold: grass, ice and gravel default, with deadtree, africanbush and granary. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 29 names
> 2. LAND_GENERATION: the lands of the players
> 3. LAND_GENERATION: 70 other lands
> 4. LAND_GENERATION: 70 other lands (part 2)
> 5. LAND_GENERATION: 70 other lands (part 3)
> 6. LAND_GENERATION: 70 other lands (part 4)
> 7. LAND_GENERATION: 70 other lands (part 5)
> 8. LAND_GENERATION: 70 other lands (part 6)
> 9. LAND_GENERATION: 70 other lands (part 7)
> 10. LAND_GENERATION: 69 other lands
> 11. LAND_GENERATION: 69 other lands (part 2)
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
> The script has 35,326 characters so far and stands in <LAND_GENERATION>. Still open: `if TRUE`.
>
> Names that exist: EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, BLANKOBJECT = 647, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, ONGRID_PLACEHOLDER = 278, S_STRAGGLER = 1250, HERDABLE_B = 1060, HERDABLE_A = 1245, ROCK2 = 1323, FALCON = 1056, SHEEP_DEAD = 595, BUSH_FOREST = 89, WET_ROCK = 82, WET_GRAVEL = 81, UNDERBURSH = 71, and 5 more.
>
> The last lines:
> ```rms
>   land_position 4 83
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 4 84
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 4 85
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 4 86
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 4 87
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 4 88
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 4 89
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 4 90
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 4 91
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 4 92
>   base_size 1
>   number_of_tiles 0
> }
> ```
>
> Write chapter 7 of 29, and only that: LAND_GENERATION: 70 other lands (part 5)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,511 characters, whole in the lesson itself.]*

---

### 88

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Random World: med water, water and ice, with rock, oaktree and transport ship.
>
> The table of contents:
> 1. PLAYER_SETUP: 50 names (MAINLAND, TERRAIN_BLOCKER, HERDABLE, BIRD and 14 more); 1 change to the game with `effect_amount`; asks for BATTLE_ROYALE, LUDIKRIS_MAP, GIGANTIC_MAP, HUGE_MAP and 7 more
> 2. LAND_GENERATION: 59 other lands
> 3. LAND_GENERATION: 60 other lands
> 4. LAND_GENERATION: 60 other lands (part 2)
> 5. LAND_GENERATION: the lands of the players; 50 other lands; asks for TINY_MAP, SMALL_MAP, GIGANTIC_MAP, HUGE_MAP and 2 more
> 6. LAND_GENERATION: 4 other lands; asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 2 more
> 7. ELEVATION_GENERATION: 1 name
> 8. TERRAIN_GENERATION: 17 patches of ground
> 9. TERRAIN_GENERATION: asks for FROZEN_MAP
> 10. OBJECTS_GENERATION: 2 names
>
> The script has 4,959 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: SWAMP_SHALLOW = 111, ICE_CROSSING = 26, ICE_BEACH = 37, OUTER_TERRAIN = 23, LARGE_HUNT = 48, SMALL_HUNT = 1239, BIG_FISH2 = 455, BIG_FISH = 455, BIRD = 1028, HERDABLE = 1060, TERRAIN_BLOCKER = 1613, FROZEN_MAP, SAVANNAHLAND, DIRTLAND, DRYLAND, FROZEN_MAP_CHANCE, MAINLAND = 76, GIGANTIC_MAP.
>
> The last lines:
> ```rms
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
> if FROZEN_MAP
> 	#const OUTER_TERRAIN 35 /* ice */
> else
> 	#const OUTER_TERRAIN 23 /* medium water */
> endif
> #const ICE_BEACH 37
> #const ICE_CROSSING 26
> #const SWAMP_SHALLOW 111
>
> <PLAYER_SETUP>
> random_placement
> nomad_resources
> force_nomad_treaty
> 	ai_info_map_type NOMAD 0 0 0
> ```
>
> Write chapter 2 of 10, and only that: LAND_GENERATION: 59 other lands
> Close every block that you open.

**Vitruvius:** > *[Map of 6,492 characters, whole in the lesson itself.]*

---

### 89

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Morass, in the Asian manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 36 names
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
> 15. OBJECTS_GENERATION: 28 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 6 more
> 16. OBJECTS_GENERATION: 39 objects (PH_GENERIC_OFF)
> 17. OBJECTS_GENERATION: 19 objects (PH_GENERIC_ON, PH_GENERIC_OFF, PH_COMPOSITE_ON, PH_COMPOSITE_OFF, WALL, MONASTERY and 1 more); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 9 more
> 18. OBJECTS_GENERATION: 18 objects (PH_GENERIC_OFF, SHRUB, GOLD, STONE); asks for INFINITE_RESOURCES, DEBUG_MODE, DEATH_MATCH, EMPIRE_WARS
> 19. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A, PREDATOR_A, O_STRAGGLER); asks for DEBUG_MODE, DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS and 4 more
> 20. OBJECTS_GENERATION: 7 objects (RELIC, GOLD, STONE, SHRUB, UNGULATE_B, PH_GENERIC_ON); asks for LEGACY_RELICS, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 5 more
> 21. OBJECTS_GENERATION: 1 name
> 22. OBJECTS_GENERATION: 12 names
> 23. OBJECTS_GENERATION: 11 objects
> 24. OBJECTS_GENERATION: 12 objects
> 25. OBJECTS_GENERATION: 1 name
> 26. OBJECTS_GENERATION: 2 objects
> 27. OBJECTS_GENERATION: 1 object
>
> The script has 84,261 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `if PRELIMINARIES`, then `if COLLAPSE`.
>
> Names that exist: PH_GENERIC_OFF = 649, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, FEUDAL_AGE_START, EMPIRE_WARS, PRELIMINARIES, TERRAIN_BLOCKER = 1613, BARRIER_OBJECT = 768, and 805 more.
>
> Actor areas that are taken: 6006 (PH_GENERIC_OFF), 6007 (PH_GENERIC_OFF), 6008 (PH_GENERIC_OFF), 6009 (PH_GENERIC_OFF), 6010 (PH_GENERIC_OFF), 6011 (PH_GENERIC_OFF), 6012 (PH_GENERIC_OFF), 6013 (PH_GENERIC_OFF), 6014 (PH_GENERIC_OFF), 6015 (PH_GENERIC_OFF), 6016 (PH_GENERIC_OFF), 6017 (PH_GENERIC_OFF), 6018 (PH_GENERIC_OFF), 6019 (PH_GENERIC_OFF), 6020 (PH_GENERIC_OFF), 6021 (PH_GENERIC_OFF), 6022 (PH_GENERIC_OFF), 6023 (PH_GENERIC_OFF), 6024 (PH_GENERIC_OFF), 6025 (PH_GENERIC_OFF).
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
> 					actor_area 6022
> 					actor_area_radius 22
> 				}
>
> 				create_object PH_GENERIC_OFF
> 				{
> 					set_place_for_every_player
> 					set_gaia_object_only
> 					min_distance_to_players 0
> 					max_distance_to_players 0
>
> 					actor_area 6023
> 					actor_area_radius 23
> 				}
>
> 				create_object PH_GENERIC_OFF
> 				{
> 					set_place_for_every_player
> 					set_gaia_object_only
> 					min_distance_to_players 0
> 					max_distance_to_players 0
>
> 					actor_area 6024
> 					actor_area_radius 24
> 				}
>
> 				create_object PH_GENERIC_OFF
> 				{
> 					set_place_for_every_player
> 					set_gaia_object_only
> 					min_distance_to_players 0
> 					max_distance_to_players 0
>
> 					actor_area 6025
> 					actor_area_radius 25
> 				}
> ```
>
> Write chapter 16 of 27, and only that: OBJECTS_GENERATION: 39 objects (PH_GENERIC_OFF)
> Close every block that you open.

**Vitruvius:** > *[Map of 8,637 characters, whole in the lesson itself.]*

---

### 90

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Aftermath, in the Dead manner, with saboteur, wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 73 names
> 2. before the first section: 142 names
> 3. before the first section: 144 names
> 4. before the first section: 227 names
> 5. before the first section: 165 names
> 6. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 7. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 8. PLAYER_SETUP: 10 names (PRELIMINARIES, EMPIRE_WARS, FEUDAL_AGE_START, EW_FEUDAL and 3 more); 105 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, NOMAD_MAP and 6 more
> 9. PLAYER_SETUP: 19 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 15 more); 106 changes to the game with `effect_amount`; asks for REPRESSED_SUPREMACY
> 10. LAND_GENERATION: 2 names (MIDDLE_HILLS, PLAYER_HILLS); the lands of the players; 38 other lands; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 12 more
> 11. ELEVATION_GENERATION: hills; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 10 more
> 12. TERRAIN_GENERATION: 46 names (INDEPENDENT_FOREST, ONE_GENERATION, TWO_GENERATION, THREE_GENERATION and 7 more); 20 patches of ground (ROCK_TERRAIN, SPAWN_TERRAIN, WALL_TERRAIN_BLEND, BASE_FOREST, BASE_FOREST_VARIATION_A, FALLEN_FOREST and 12 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 33 more
> 13. TERRAIN_GENERATION: 30 patches of ground (ORIGIN_PLACEHOLDER)
> 14. TERRAIN_GENERATION: 32 patches of ground (PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
> 15. TERRAIN_GENERATION: 10 patches of ground
> 16. TERRAIN_GENERATION: 7 patches of ground
> 17. TERRAIN_GENERATION: 54 patches of ground
> 18. TERRAIN_GENERATION: 81 patches of ground
> 19. CONNECTION_GENERATION: roads
> 20. OBJECTS_GENERATION: remarks and small settings
> 21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 22. OBJECTS_GENERATION: 24 objects
> 23. OBJECTS_GENERATION: 49 objects
> 24. OBJECTS_GENERATION: 22 objects
> 25. OBJECTS_GENERATION: 21 objects
> 26. OBJECTS_GENERATION: 17 objects
> 27. OBJECTS_GENERATION: 4 objects
> 28. OBJECTS_GENERATION: 10 objects
> 29. OBJECTS_GENERATION: 1 name
> 30. OBJECTS_GENERATION: 12 names
> 31. OBJECTS_GENERATION: 12 objects
> 32. OBJECTS_GENERATION: 9 objects
> 33. OBJECTS_GENERATION: 1 name
> 34. OBJECTS_GENERATION: 3 objects
>
> The script has 69,747 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: OUTPOST_TERRAIN = 70, BASE_TERRAIN = 5, WALL_TERRAIN = 40, SPECIAL_BUILDING = 1378, SILENT_EXPLOSION = 94, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, ESCALATION_REVEALER = 1775, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, and 817 more.
>
> The last lines:
> ```rms
> 	/* Changes the resource income of the trade workshops */
> 	if REPRESSED_SUPREMACY
> 		effect_percent MOD_RESOURCE AMOUNT_WORKSHOP_TRICKLE_FOOD ATTR_ADD -55
> 		effect_percent MOD_RESOURCE AMOUNT_WORKSHOP_TRICKLE_WOOD ATTR_ADD -55
> 		effect_percent MOD_RESOURCE AMOUNT_WORKSHOP_TRICKLE_GOLD ATTR_ADD -55
> 	else
> 		effect_percent MOD_RESOURCE AMOUNT_BUILDING_TRICKLE_FOOD ATTR_ADD -55
> 		effect_percent MOD_RESOURCE AMOUNT_BUILDING_TRICKLE_WOOD ATTR_ADD -55
> 		effect_percent MOD_RESOURCE AMOUNT_BUILDING_TRICKLE_GOLD ATTR_ADD -55
> 	endif
>
> 	/* Changes conversion range of Trade Workshop */
> 	effect_amount SET_ATTRIBUTE SPECIAL_BUILDING ATTR_LINE_OF_SIGHT 3
> 	effect_amount SET_ATTRIBUTE BATTLE_WORKSHOP ATTR_LINE_OF_SIGHT 3
> 	effect_amount SET_ATTRIBUTE SPECIAL_BUILDING ATTR_SEARCH_RADIUS 3
> 	effect_amount SET_ATTRIBUTE BATTLE_WORKSHOP ATTR_SEARCH_RADIUS 3
> ```
>
> Write chapter 10 of 34, and only that: LAND_GENERATION: 2 names (MIDDLE_HILLS, PLAYER_HILLS); the lands of the players; 38 other lands; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 12 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,218 characters, whole in the lesson itself.]*

---

### 91

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Elysium Nomad: water, med water and deep water, with goose, horse and transport ship.
>
> The table of contents:
> 1. before the first section: 145 names (MAP_BASE_TERRAIN, PLAYER_LAND_TERRAIN, NEUTRAL_LAND_TERRAIN, HILL_TERRAIN and 73 more); asks for DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP
> 2. before the first section: 154 names (MAP_BASE_TERRAIN, PLAYER_LAND_TERRAIN, NEUTRAL_LAND_TERRAIN, HILL_TERRAIN and 64 more); asks for MEDITERRANEAN_MAP, FROZEN_MAP
> 3. before the first section: 155 names (PLAYER_LAND_LAYER_3, PLAYER_LAND_LAYER_4, PLAYER_LAND_LAYER_5, NEUTRAL_LAYER_1 and 64 more); asks for JUNGLE_MAP, AUTUMN_MAP
> 4. before the first section: 175 names (PLAYER_BOAR, PLAYER_SHEEP, PLAYER_DEER, NEUTRAL_BOAR and 72 more); asks for ASIAN_MAP
> 5. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION: 17 names (TOO_MANY_PLAYERS); 1 change to the game with `effect_amount`; the lands of the players; 9 other lands; hills; asks for NOMAD_VERSION, 8_PLAYER_GAME, TINY_MAP, SMALL_MAP and 9 more
> 6. TERRAIN_GENERATION: 41 patches of ground (SWAMP_TERRAIN, SWAMP_LAYER_1, HILL_TERRAIN, HILL_MED_LAYER, HILL_TOP_LAYER, PLAYER_LAND_FOREST and 21 more); asks for DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP, FROZEN_MAP and 2 more
> 7. CONNECTION_GENERATION and OBJECTS_GENERATION: roads; 16 objects (SWAMP_FILLER_TREE, REED_TREE, VILLAGER, HORSE, KING, TRANSPORT_SHIP and 3 more); asks for FROZEN_MAP, DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP and 9 more
> 8. OBJECTS_GENERATION: 20 objects
> 9. OBJECTS_GENERATION: 26 objects
> 10. OBJECTS_GENERATION: 18 objects
>
> The script has 12,962 characters so far and stands in no section yet. Still open: `elseif FROZEN_MAP`.
>
> Names that exist: BIRD_TYPE_E = 1305, BIRD_TYPE_D = 1056, BIRD_TYPE_C = 1028, BIRD_TYPE_B = 1028, BIRD_TYPE_A = 96, GREAT_FISH_TYPE = 61, STANDARD_FISH_TYPE = 53, COMMON_CROCODILE = 1031, SWAMP_PREDATOR = 1031, SWAMP_FORAGE = 59, SWAMP_FISH = 1141, OTHER_NEUTRAL_PREDATOR = 486, OTHER_NEUTRAL_DEER = 65, OTHER_NEUTRAL_SHEEP = 1600, OTHER_NEUTRAL_BOAR = 48, OTHER_NEUTRAL_FORAGE = 1059, LOWLAND_PREDATOR = 126, LOWLAND_DEER = 1026, LOWLAND_SHEEP = 1060, LOWLAND_BOAR = 48, LOWLAND_FORAGE = 1059, HILL_DEER = 1239, HILL_PREDATOR = 486, HILL_SHEEP = 1060, NEUTRAL_PREDATOR = 126, NEUTRAL_DEER = 65, NEUTRAL_SHEEP = 594, NEUTRAL_BOAR = 822, PLAYER_DEER = 65, PLAYER_SHEEP = 594, PLAYER_BOAR = 48, COMMON_FORAGE = 1059, LOWLAND_STRAGGELR_C = 1051, LOWLAND_STRAGGELR_B = 351, LOWLAND_STRAGGELR_A = 1349, HILL_TOP_TREE = 350, HILL_TREE = 1250, COMMON_STRAGGELR_C = 1348, COMMON_STRAGGELR_B = 1347, COMMON_STRAGGELR_A = 1349, SWAMP_LAYER_5 = 90, SWAMP_LAYER_4 = 96, SWAMP_LAYER_3 = 111, SWAMP_LAYER_2 = 76, SWAMP_LAYER_1 = 111, NEUTRAL_LAYER_2 = 3, NEUTRAL_LAYER_1 = 11, PLAYER_LAND_LAYER_5 = 76, PLAYER_LAND_LAYER_4 = 41, PLAYER_LAND_LAYER_3 = 3, PLAYER_LAND_LAYER_2 = 59, PLAYER_LAND_LAYER_1 = 72, HILL_TOP_LAYER = 74, HILL_MED_LAYER = 73, MAP_BASE_LAYER_2 = 59, MAP_BASE_LAYER_1 = 37, SWAMP_FILLER_TREE = 1250, SWAMP_FOREST_UPGRADE = 1054, MAP_BASE_FOREST = 106, NEUTRAL_LAND_FOREST = 21, PLAYER_LAND_FOREST = 105, LOW_MAP_BASE_TERRAIN = 32, SANDBANK_TERRAIN = 26, SHALLOWS_TYPE = 35, HILL_TERRAIN = 70, NEUTRAL_LAND_TERRAIN = 72, PLAYER_LAND_TERRAIN = 73, MAP_BASE_TERRAIN = 74, AUTUMN_MAP, JUNGLE_MAP, and 7 more.
>
> The last lines:
> ```rms
> #const BIRD_TYPE_E 1305	/* vulture */
>
> elseif FROZEN_MAP
> #const MAP_BASE_TERRAIN 74	/* snow strong */
> #const PLAYER_LAND_TERRAIN 73	/* snow weak */
> #const NEUTRAL_LAND_TERRAIN 72	/* underbrush snow */
> #const HILL_TERRAIN 70 /* gravel */
> #const SHALLOWS_TYPE 35	/* ice */
> #const SANDBANK_TERRAIN 26	/* ice navigable */
> #const LOW_MAP_BASE_TERRAIN 32 /* snow */
>
> #const PLAYER_LAND_FOREST 105	/* autumn forest */
> #const NEUTRAL_LAND_FOREST 21	/* snow pine forest */
> #const MAP_BASE_FOREST 106	/* dead forest */
> #const SWAMP_FOREST_UPGRADE 1054	/* snow bush */
> #const SWAMP_FILLER_TREE 1250	/* dead tree */
>
> #const MAP_BASE_LAYER_1 37	/* icy beach */
> #const MAP_BASE_LAYER_2 59	/* azure shallows */
> #const HILL_MED_LAYER 73	/* snow weak */
> #const HILL_TOP_LAYER 74	/* snow strong */
> #const PLAYER_LAND_LAYER_1 72	/* underbrush snow */
> #const PLAYER_LAND_LAYER_2 59	/* azure shallows */
> ```
>
> Write chapter 3 of 10, and only that: before the first section: 155 names (PLAYER_LAND_LAYER_3, PLAYER_LAND_LAYER_4, PLAYER_LAND_LAYER_5, NEUTRAL_LAYER_1 and 64 more); asks for JUNGLE_MAP, AUTUMN_MAP
> Close every block that you open.

**Vitruvius:** > *[Map of 6,483 characters, whole in the lesson itself.]*

---

### 92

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
> The script has 34,729 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: PREDATOR_TYPE = 126, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_TYPE = 594, STRAGGLER_B = 349, STRAGGLER_A = 351, LAND_A = 14, MASKING_UNIT = 127, OUTLAW = 158, REED_TREE = 1350, BEACH_ICY = 37, ROAD_KOTH = 40, SPECIAL_CENTER, ISLAND_27, ISLAND_26, ISLAND_25, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, BERRY_TYPE = 59, SAVANNAH_ANIMALS, ASIAN_JUNGLE, TEMPERATE_JUNGLE, and 35 more.
>
> The last lines:
> ```rms
> 		temp_min_distance_group_placement 38
> 	elseif LARGE_MAP
> 		number_of_objects            7
> 		temp_min_distance_group_placement 48
> 	elseif HUGE_MAP
> 		number_of_objects            8
> 		temp_min_distance_group_placement 52
> 	else
> 		number_of_objects            999
> 		temp_min_distance_group_placement 52
> 	endif
> }
>
> /* near forage */
> create_object BERRY_TYPE
> {
> 	number_of_objects 6
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 8
> 	max_distance_to_players 10
> 	set_circular_placement
> 	min_distance_group_placement 4
> 	avoid_forest_zone 1
> }
>
> /* near gold */
> create_object GOLD
> {
> 	number_of_objects 7
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 10
> 	max_distance_to_players 14
> 	set_circular_placement
> 	min_distance_group_placement 4
> 	avoid_forest_zone 1
> }
> ```
>
> Write chapter 5 of 6, and only that: OBJECTS_GENERATION: 18 objects (GOLD, STONE, SHEEP_TYPE, DEER_TYPE, BOAR_TYPE, PREDATOR_TYPE and 2 more); asks for DEATH_MATCH, DEFEND_WONDER, DE_AVAILABLE
> Close every block that you open.

**Vitruvius:** > *[Map of 6,048 characters, whole in the lesson itself.]*

---

### 93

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
> 41. LAND_GENERATION: 10 other lands (part 15)
> 42. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_D
> 43. LAND_GENERATION: 10 other lands (part 16)
> 44. LAND_GENERATION: 10 other lands (part 17)
> 45. LAND_GENERATION: 10 other lands (part 18)
> 46. LAND_GENERATION: 10 other lands (part 19)
> 47. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_E
> 48. LAND_GENERATION: 10 other lands (part 20)
> 49. LAND_GENERATION: 10 other lands (part 21)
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
> The script has 271,502 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_D`.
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
> 			land_position rnd(51,52) 57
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
> 			land_position rnd(51,52) 59
> 			land_id 500
> 		}
> ```
>
> Write chapter 45 of 78, and only that: LAND_GENERATION: 10 other lands (part 18)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,528 characters, whole in the lesson itself.]*

---

[Next page](great_v1_07.md)
