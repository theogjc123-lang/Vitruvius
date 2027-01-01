# Giant maps, chapter by chapter, page 5 of 30

### 64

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
> 10. PLAYER_SETUP: 15 names
> 11. PLAYER_SETUP: 18 names
> 12. LAND_GENERATION and ELEVATION_GENERATION: 1 name
> 13. TERRAIN_GENERATION: 47 patches of ground
> 14. TERRAIN_GENERATION: 64 patches of ground
> 15. CONNECTION_GENERATION: roads
> 16. OBJECTS_GENERATION: remarks and small settings
> 17. OBJECTS_GENERATION: 1 name
> 18. OBJECTS_GENERATION: 29 objects
> 19. OBJECTS_GENERATION: 37 objects
> 20. OBJECTS_GENERATION: 19 objects
> 21. OBJECTS_GENERATION: 15 objects
> 22. OBJECTS_GENERATION: 12 objects
> 23. OBJECTS_GENERATION: 13 objects
> 24. OBJECTS_GENERATION: 13 objects
> 25. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 7 objects (GOLD, STONE, SHRUB, UNGULATE_B, PH_HYBRID_ON); asks for INFINITE_RESOURCES, DEATH_MATCH, LUDIKRIS_MAP
> 26. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
> 27. OBJECTS_GENERATION: 12 objects (FARM, PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON); asks for EW_FEUDAL, ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN and 1 more
> 28. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
> 29. OBJECTS_GENERATION: 1 name (AESTHETICS); 14 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 6 more); asks for AESTHETICS
> 30. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME, 3_PLAYER_GAME and 11 more
>
> The script has 162,167 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `if EXTRA_STUFF`, then `if EMPIRE_WARS`, then `if EW_FEUDAL`.
>
> Names that exist: PH_LAND_ON = 601, PH_GENERIC_OFF = 649, GRAVE = 820, FLOWER_BED = 859, SHIPWRECK_B = 722, SHIPWRECK_A = 721, BLACKSMITH = 103, LUMBER_CAMP = 562, HOUSE = 70, BARRACKS = 12, VILLAGER = 83, BIRD_B = 1056, BIRD_A = 96, CORNER_TERRAIN = 4, MIDDLE_TERRAIN = 76, BASE_TERRAIN = 12, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, and 833 more.
>
> Actor areas that are taken: 30 (LUREABLE_A), 100 (RELIC), 130 (SHRUB), 140 (UNGULATE_B), 400 (PH_HYBRID_ON), 1000 (PH_GENERIC_OFF), 1300 (HOUSE), 1001 (MILL), 1100 (VILLAGER), 1030 (PH_GENERIC_ON), 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF).
>
> The last lines:
> ```rms
> 						actor_area 1121
> 						actor_area_radius 0
>
> 						avoid_actor_area 10 /* Spawn Stragglers */
> 						avoid_actor_area 11 /* DEW Straggler */
> 						avoid_actor_area 20 /* Starting Herdable */
> 						avoid_actor_area 21 /* Starting Herdable Group */
> 						avoid_actor_area 40 /* Near Ungulate */
> 						avoid_actor_area 41 /* Far Ungulate */
> 						avoid_actor_area 60 /* Other Stragglers */
> 						avoid_actor_area 1120 /* Lumberjack */
> 						avoid_actor_area 1121 /* Lumberjack */
> 						avoid_actor_area 5070 /* Centre of Forest */
> 					}
>
> 					create_object PH_GENERIC_OFF /* Lumber Camp B Divider */
> 					{
> 						set_place_for_every_player
> 						set_gaia_object_only
> 						number_of_objects 64
> 						temp_min_distance_group_placement 1
> 						actor_area_to_place_in 1021 /* Lumber Camp B */
>
> 						actor_area 1221
> 						actor_area_radius 4
> 					}
> ```
>
> Write chapter 29 of 30, and only that: OBJECTS_GENERATION: 1 name (AESTHETICS); 14 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 6 more); asks for AESTHETICS
> Close every block that you open.

**Vitruvius:** > *[Map of 7,502 characters, whole in the lesson itself.]*

---

### 65

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Pilgrims: water shallow, water deep and water medium, with transport ship. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 12 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 189 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 32 more); asks for ANTIQUITY_MODE, THEME_SELECTION, OVERWRITES, MAP_CONSTANTS and 9 more
2. PLAYER_SETUP: 3 names (CONFINED_INCREASE, WATER_OCEAN); 2 changes to the game with `effect_amount`; asks for ANTARCTIC_TUNDRA, CONFINED_SETUP
3. LAND_GENERATION: 43 names (SPAWN_TILES, SPAWN_BASE, SPAWN_AVOIDANCE, EAST_GENERATION and 11 more); 5 other lands; asks for 1_PLAYER_GAME, 2_PLAYER_GAME, 3_PLAYER_GAME, 4_PLAYER_GAME and 23 more
4. LAND_GENERATION: 7 other lands; asks for TWO_GENERATION, 2_PLAYER_GAME, EAST_GENERATION, SOUTH_GENERATION and 14 more
5. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: hills; 35 patches of ground (SPAWN_TERRAIN, BASE_TERRAIN, PLACEHOLDER_TERRAIN_A, BEACH_TERRAIN, WATER_SHALLOW, PLACEHOLDER_TERRAIN and 3 more); asks for ANTARCTIC_TUNDRA
6. TERRAIN_GENERATION: 2 names (COLD_THEME); 48 patches of ground (SHALLOWS, BASE_FOREST_EDGE, BASE_FOREST, BASE_FOREST_VARIATION_A, BASE_FOREST_VARIATION_B, SNOW_LIGHT and 9 more); asks for NEARCTIC_TEMPERATE, PALAEARCTIC_EUROPE_TAIGA, COLD_THEME, COLLAPSE and 1 more
7. OBJECTS_GENERATION: 10 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, VILLAGER_DISTANCE and 6 more); 10 objects (VILLAGER, HUT_A, LUMBER_CAMP, BONFIRE, STRAGGLER_SPAWN, HERDABLE_A and 1 more); asks for TERRAIN_DEBUGGING, PRELIMINARIES, EMPIRE_WARS_MODE
8. OBJECTS_GENERATION: 4 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for INFINITE_RESOURCES
9. OBJECTS_GENERATION: 3 objects (STONE, PLACEHOLDER_GENERIC, HERDABLE_B)
10. OBJECTS_GENERATION: 3 objects (HUNTABLE_B, LUREABLE_B, FURBEARER_B)
11. OBJECTS_GENERATION: 3 objects (PREDATOR_A); asks for DEATH_MATCH, EMPIRE_WARS_MODE
12. OBJECTS_GENERATION: 5 names (SALTWATER_SPACING, RELIC_SPACING, RELIC_TYPE_SCATTER, EXTRA_STUFF and 1 more); 2 objects (PREDATOR_A); asks for EMPIRE_WARS_MODE, DEATH_MATCH, EXTRA_STUFF, ESCALATION_MODE and 1 more

---

### 66

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Glacis: shallows and water shallow, with felled tree and skeleton. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 32 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 27 more); 1 change to the game with `effect_amount`; the lands of the players; 1 other land; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, MAPSIZE_MINI and 13 more
> 2. TERRAIN_GENERATION: 41 patches of ground (SPAWN_TERRAIN, PLACEHOLDER_TERRAIN_B, SHALLOWS, GLACIS_TERRAIN, BASE_TERRAIN, PLACEHOLDER_TERRAIN_C and 3 more)
> 3. CONNECTION_GENERATION: 32 patches of ground (GLACIS_BLEND, BASE_TERRAIN, BASE_FOREST, BASE_BLEND_A, BASE_BLEND_B, BASE_BLEND_C and 6 more)
> 4. OBJECTS_GENERATION: 4 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, PRELIMINARIES); 20 objects (PLACEMENT_BLOCKER, PLACEHOLDER_GENERIC, PLACEHOLDER_GENERIC_TILE); asks for TERRAIN_DEBUGGING, PRELIMINARIES
> 5. OBJECTS_GENERATION: 18 names (GOLD_PRIMARY_SIZE, GOLD_PRIMARY_ZONE_AVOIDANCE, GOLD_SECONDARY_ZONE_AVOIDANCE, GOLD_SECONDARY_DISTANCE and 14 more); 3 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for NOMAD_START, DEATH_MATCH, INFINITE_RESOURCES
> 6. OBJECTS_GENERATION: 8 objects
> 7. OBJECTS_GENERATION: 8 names
>
> Write chapter 1 of 7, and only that: PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 32 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 27 more); 1 change to the game with `effect_amount`; the lands of the players; 1 other land; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, MAPSIZE_MINI and 13 more
> Close every block that you open.

**Vitruvius:** > *[Map of 3,250 characters, whole in the lesson itself.]*

---

### 67

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Runestones: snow light and snow, with grave. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 21 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, SPAWN_FOREST and 16 more); 1 change to the game with `effect_amount`; the lands of the players; 1 other land; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, KING_OT_HILL and 16 more
> 2. TERRAIN_GENERATION: 10 names (PLAYER_FOREST_TILES, PLAYER_FOREST_CLUMPS, PLAYER_FOREST_AVOIDANCE, PLAYER_FOREST_AVOIDANCE_EXTERNAL and 6 more); 42 patches of ground (MIDDLE_PLACEHOLDER, BASE_TERRAIN, MIDDLE_TERRAIN, BASE_FOREST, STRAGGLER_FOREST, BASE_BLEND_B and 2 more); asks for DEATH_MATCH, COLLAPSE
> 3. CONNECTION_GENERATION and OBJECTS_GENERATION: 21 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, HUNTABLE_COUNT and 15 more); roads; 11 objects (ROCK_B, RELIC, GRAVE, PLACEHOLDER_GENERIC, PLANT_WEEDS, GRASS_SINGLE_GREEN); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 7 more
>
> The script has 3,272 characters so far and stands in <CLIFF_GENERATION>. No `if` is open.
>
> Names that exist: MIDDLE_TERRAIN = 70, MIDDLE_PLACEHOLDER = 0, STRAGGLER_FOREST = 19, BASE_BLEND_B = 9, BASE_BLEND_A = 100, BASE_TERRAIN = 76, BASE_FOREST = 20, COLLAPSE, CONFINED_INCREASE = 1, WATER_POND, BASE_BLEND_C = 70, SPAWN_TERRAIN = 76, SPAWN_FOREST = 20, STRAGGLER_NEUTRAL = 1053, STRAGGLER_SPAWN = 1053, MAP_CONSTANTS, OVERWRITES, NOMAD_TREATY, PALAEARCTIC_EUROPE_TEMPERATE, MAPSCALE_MODIFIER = 1.
>
> The last lines:
> ```rms
> 			else
> 				circle_radius 34 1
> 			endif
> 		elseif MAPSIZE_SMALL
> 			circle_radius 34 1
> 		elseif MAPSIZE_MEDIUM
> 			circle_radius 35 2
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
> 		number_of_tiles (1024 * MAPSCALE_AREA)
> 		number_of_clumps (48 * MAPSCALE_AREA)
> 	}
>
> <CLIFF_GENERATION>
> 	#include_drs includes/cliffs.inc
> 	cliff_type CLIFF_TYPE
> ```
>
> Write chapter 2 of 3, and only that: TERRAIN_GENERATION: 10 names (PLAYER_FOREST_TILES, PLAYER_FOREST_CLUMPS, PLAYER_FOREST_AVOIDANCE, PLAYER_FOREST_AVOIDANCE_EXTERNAL and 6 more); 42 patches of ground (MIDDLE_PLACEHOLDER, BASE_TERRAIN, MIDDLE_TERRAIN, BASE_FOREST, STRAGGLER_FOREST, BASE_BLEND_B and 2 more); asks for DEATH_MATCH, COLLAPSE
> Close every block that you open.

**Vitruvius:** > *[Map of 6,971 characters, whole in the lesson itself.]*

---

### 68

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: The Unknown: water, grass3 and grass, with forage, deer and palmtree.
>
> The table of contents:
> 1. PLAYER_SETUP: 98 names
> 2. PLAYER_SETUP: 121 names
> 3. PLAYER_SETUP: 67 names
> 4. LAND_GENERATION: 4 other lands
> 5. LAND_GENERATION: 4 other lands
> 6. LAND_GENERATION: the lands of the players
> 7. TERRAIN_GENERATION: 7 patches of ground
> 8. TERRAIN_GENERATION: 13 patches of ground (SNOW_FOREST, DIRT, GRASS_SNOW, DIRT3, FOREST, JUNGLE and 4 more); asks for SNOW_TILE, LAND1, STANDARD_FOREST, HIGH_FOREST and 26 more
> 9. OBJECTS_GENERATION: 15 objects (TOWN_CENTER, VILLAGER, SCOUT, RELIC, KING, CASTLE and 4 more); asks for NO_TC, ONE_TC, ONE_SCOUT, TWO_SCOUT and 31 more
> 10. OBJECTS_GENERATION: 11 objects (STONE, GOLD, DEER, JAVELINA, BOAR, JAGUAR and 2 more); asks for NO_PLAYER_STONE, EXTRA_LOW_PLAYER_STONE, LOW_PLAYER_STONE, STANDARD_PLAYER_STONE and 41 more
> 11. OBJECTS_GENERATION: 7 objects (DEER, BOAR, GOLD); asks for LARGE_MAP, STANDARD_DEER, HIGH_DEER, EXTRA_HIGH_DEER and 17 more
> 12. OBJECTS_GENERATION: 6 objects (GOLD, STONE); asks for MEDIUM_MAP, NO_RANDOM_GOLD, EXTRA_LOW_RANDOM_GOLD, LOW_RANDOM_GOLD and 14 more
> 13. OBJECTS_GENERATION: 12 objects (STONE, OAKTREE, JUNGLE_TREE, SNOW_PINE_TREE, PALMTREE); asks for MEDIUM_MAP, NO_RANDOM_STONE, EXTRA_LOW_RANDOM_STONE, LOW_RANDOM_STONE and 15 more
> 14. OBJECTS_GENERATION: 21 objects (MARLIN1, SNAPPER, SHORE_FISH, MACAW, HAWK, JAGUAR and 8 more); asks for WATER_MAP, NO_MARLIN, EXTRA_LOW_MARLIN, LOW_MARLIN and 37 more
> 15. ELEVATION_GENERATION and CLIFF_GENERATION and CONNECTION_GENERATION: hills; cliffs; roads; asks for NO_ELEVATION, GRASS_TILE, TROPICAL_TILE, SNOW_TILE and 16 more
>
> The script has 72,424 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: NO_RANDOM_STONE, EXTRA_LOW_RANDOM_STONE, LOW_RANDOM_STONE, EXTRA_HIGH_RANDOM_STONE, HIGH_RANDOM_STONE, STANDARD_RANDOM_STONE, NO_RANDOM_GOLD, EXTRA_LOW_RANDOM_GOLD, LOW_RANDOM_GOLD, EXTRA_HIGH_RANDOM_GOLD, HIGH_RANDOM_GOLD, STANDARD_RANDOM_GOLD, TWO_SCOUT, NO_SCOUT, ONE_SCOUT, THREE_TC, TWO_TC, NO_TC, ONE_TC, NO_RELIC, EXTRA_LOW_RELIC, LOW_RELIC, EXTRA_HIGH_RELIC, HIGH_RELIC, and 212 more.
>
> The last lines:
> ```rms
> }
> endif
> endif
>
> if SMALL_MAP
> if NO_RANDOM_GOLD
> else
> create_object GOLD
> {
>   if EXTRA_LOW_RANDOM_GOLD
>      number_of_groups           1
>      number_of_objects          3
>      group_placement_radius     2
>   elseif LOW_RANDOM_GOLD
>      number_of_groups           2
>      number_of_objects          2
>      group_placement_radius     1
>   elseif STANDARD_RANDOM_GOLD
>      number_of_groups           2
>      number_of_objects          3
>      group_placement_radius     2
>   elseif HIGH_RANDOM_GOLD
>      number_of_groups           2
>      number_of_objects          4
>      group_placement_radius     2
>   elseif EXTRA_HIGH_RANDOM_GOLD
>      number_of_groups           3
>      number_of_objects          3
>      group_placement_radius     2
>   endif
>
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  14
> }
> endif
> endif
> ```
>
> Write chapter 12 of 15, and only that: OBJECTS_GENERATION: 6 objects (GOLD, STONE); asks for MEDIUM_MAP, NO_RANDOM_GOLD, EXTRA_LOW_RANDOM_GOLD, LOW_RANDOM_GOLD and 14 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,243 characters, whole in the lesson itself.]*

---

### 69

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Wade, in the Tropical manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 67 names
> 2. before the first section: 142 names
> 3. before the first section: 144 names
> 4. before the first section: 227 names
> 5. before the first section: 165 names
> 6. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 7. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 8. PLAYER_SETUP: 10 names (PRELIMINARIES, EMPIRE_WARS, FEUDAL_AGE_START, EW_FEUDAL and 3 more); 105 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, NOMAD_MAP and 6 more
> 9. PLAYER_SETUP: 18 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 14 more); 87 changes to the game with `effect_amount`
> 10. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players; 1 other land; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> 11. TERRAIN_GENERATION: 48 names (DYNAMIC_SIZE, ENABLE_AVOIDANCE, AVOID_SPAWN, ONE_GENERATION and 9 more); 20 patches of ground (BASE_TERRAIN, REPLACE_A, REPLACE_B, REPLACE_C, REPLACE_D, REPLACE_E and 4 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 32 more
> 12. TERRAIN_GENERATION: 53 patches of ground (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
> 13. TERRAIN_GENERATION: 10 patches of ground (SPAWN_FOREST, EXTRA_CLUMP_TERRAIN); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 7 more
> 14. TERRAIN_GENERATION: 7 patches of ground (SPAWN_FOREST, EXTRA_CLUMP_TERRAIN); asks for TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP, LARGE_MAP and 9 more
> 15. TERRAIN_GENERATION: 54 patches of ground
> 16. TERRAIN_GENERATION: 54 patches of ground
> 17. TERRAIN_GENERATION: 30 patches of ground
> 18. TERRAIN_GENERATION: 42 patches of ground
> 19. CONNECTION_GENERATION: 37 patches of ground
> 20. OBJECTS_GENERATION: remarks and small settings
> 21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 22. OBJECTS_GENERATION: 24 objects
> 23. OBJECTS_GENERATION: 29 objects
> 24. OBJECTS_GENERATION: 28 objects
> 25. OBJECTS_GENERATION: 15 objects
> 26. OBJECTS_GENERATION: 13 objects
> 27. OBJECTS_GENERATION: 17 objects
> 28. OBJECTS_GENERATION: 14 objects
> 29. OBJECTS_GENERATION: 1 name
> 30. OBJECTS_GENERATION: 12 names
> 31. OBJECTS_GENERATION: 2 names
> 32. OBJECTS_GENERATION: 12 objects
> 33. OBJECTS_GENERATION: 1 name
>
> The script has 67,943 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: PLACEHOLDER_TERRAIN = 64, SLOPE_TERRAIN = 76, ISLAND_TERRAIN = 9, SPAWN_TERRAIN = 83, DOCK_BLOCKER = 1654, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, ESCALATION_REVEALER = 1775, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, and 810 more.
>
> The last lines:
> ```rms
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
>
> 	#const DOCK_BLOCKER 1654
> 	effect_percent GAIA_SET_ATTRIBUTE DOCK_BLOCKER ATTR_RADIUS_1 50
> 	effect_percent GAIA_SET_ATTRIBUTE DOCK_BLOCKER ATTR_RADIUS_2 50
> ```
>
> Write chapter 10 of 33, and only that: LAND_GENERATION and ELEVATION_GENERATION: the lands of the players; 1 other land; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> Close every block that you open.

**Vitruvius:** ```rms
<LAND_GENERATION>
	base_terrain SLOPE_TERRAIN
	enable_waves 0

	create_land
	{
		terrain_type ISLAND_TERRAIN

		if TINY_MAP
			number_of_tiles 256
			base_size 4
		elseif SMALL_MAP
			number_of_tiles 256
			base_size 5
		elseif MEDIUM_MAP
			number_of_tiles 280
			base_size 6
		elseif LARGE_MAP
			number_of_tiles 312
			base_size 7
		elseif HUGE_MAP
			number_of_tiles 412
			base_size 8
		elseif GIGANTIC_MAP
			number_of_tiles 422
			base_size 8
		elseif LUDIKRIS_MAP
			number_of_tiles 1620
			base_size 16
		endif
		
		top_border 30
		right_border 30
		left_border 30
		bottom_border 30
		land_position 50 50
		land_id 420
		zone 10
		other_zone_avoidance_distance 8
	}

	create_player_lands
	{
		terrain_type SPAWN_TERRAIN
		number_of_tiles 256

		if LUDIKRIS_MAP
			base_size 8
		else
			base_size 4
		endif
		
		clumping_factor 15
		other_zone_avoidance_distance 14
		base_elevation 1
		land_id 500
	}

							
  create_player_lands
	{
		terrain_type PLACEHOLDER_TERRAIN
		land_percent 54

		if LUDIKRIS_MAP
			base_size 20
		else
			base_size 14
		endif

		clumping_factor 15
		other_zone_avoidance_distance 14
		base_elevation 1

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

  create_player_lands
	{
		terrain_type SPAWN_TERRAIN
		number_of_tiles 256

		if LUDIKRIS_MAP
			base_size 8
		else
			base_size 4
		endif
		
		clumping_factor 15
		other_zone_avoidance_distance 14
		base_elevation 1
		land_id 510
	}
	
<ELEVATION_GENERATION>
```

---

### 70

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Mired. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 41 names (MAPSCALE_MODIFIER, LUREABLE_A, LUREABLE_B, STRAGGLER_SPAWN and 36 more); 1 change to the game with `effect_amount`; the lands of the players; 5 other lands; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, MAPSIZE_MINI and 13 more
> 2. TERRAIN_GENERATION: 74 patches of ground (BEACH_TERRAIN, MIDDLE_TERRAIN, PLACEHOLDER_TERRAIN_A, BASE_TERRAIN, BEACH_VARIATION, BASE_FOREST and 21 more); asks for NOMAD_START, COLLAPSE, DEATH_MATCH
> 3. CONNECTION_GENERATION: roads
> 4. OBJECTS_GENERATION: 4 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, PRELIMINARIES); 6 objects (PLACEHOLDER_GENERIC, LUREABLE_A, GOLD); asks for TERRAIN_DEBUGGING, PRELIMINARIES
> 5. OBJECTS_GENERATION: 4 objects (GOLD, PLACEHOLDER_GENERIC, STONE); asks for INFINITE_RESOURCES
> 6. OBJECTS_GENERATION: 3 objects
> 7. OBJECTS_GENERATION: 8 names
>
> Write chapter 1 of 7, and only that: PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 41 names (MAPSCALE_MODIFIER, LUREABLE_A, LUREABLE_B, STRAGGLER_SPAWN and 36 more); 1 change to the game with `effect_amount`; the lands of the players; 5 other lands; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, MAPSIZE_MINI and 13 more
> Close every block that you open.

**Vitruvius:** > *[Map of 4,338 characters, whole in the lesson itself.]*

---

### 71

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Morass, in the Asian manner, with wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 27 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 36 names (BEACH_TERRAIN, SPAWN_TERRAIN, SPAWN_FOREST, BASE_FOREST and 32 more); asks for OVERWRITES, MAP_CONSTANTS
2. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
3. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
4. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
5. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
6. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
8. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
9. PLAYER_SETUP: 8 names (PRELIMINARIES, EMPIRE_WARS, FEUDAL_AGE_START, NOMAD_START and 2 more); 105 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, NOMAD_MAP and 5 more
10. PLAYER_SETUP: 16 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 12 more); 83 changes to the game with `effect_amount`
11. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: the lands of the players; 1 other land; hills; 44 patches of ground (BASE_TERRAIN, PLACEHOLDER_TERRAIN, FISH_TERRAIN, WATER_TERRAIN, WATER_TERRAIN_BLEND, KOTH_TERRAIN and 18 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 20 more
12. CONNECTION_GENERATION: roads
13. OBJECTS_GENERATION: remarks and small settings
14. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
15. OBJECTS_GENERATION: 28 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 6 more
16. OBJECTS_GENERATION: 39 objects (PH_GENERIC_OFF)
17. OBJECTS_GENERATION: 19 objects (PH_GENERIC_ON, PH_GENERIC_OFF, PH_COMPOSITE_ON, PH_COMPOSITE_OFF, WALL, MONASTERY and 1 more); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 9 more
18. OBJECTS_GENERATION: 18 objects (PH_GENERIC_OFF, SHRUB, GOLD, STONE); asks for INFINITE_RESOURCES, DEBUG_MODE, DEATH_MATCH, EMPIRE_WARS
19. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A, PREDATOR_A, O_STRAGGLER); asks for DEBUG_MODE, DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS and 4 more
20. OBJECTS_GENERATION: 7 objects (RELIC, GOLD, STONE, SHRUB, UNGULATE_B, PH_GENERIC_ON); asks for LEGACY_RELICS, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 5 more
21. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 4 objects (PH_WATER_ON, TREE_REEDS)
22. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 22 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, FARM, MILL, VILLAGER); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 12 more
23. OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
24. OBJECTS_GENERATION: 12 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH)
25. OBJECTS_GENERATION: 1 name (AESTHETICS); 6 objects (BIRD_A, BIRD_B, PH_GENERIC_ON, PH_LAND_ON); asks for AESTHETICS
26. OBJECTS_GENERATION: 2 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
27. OBJECTS_GENERATION: 1 object (RELIC); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME and 10 more

---

### 72

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Dunesprings, in the African manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 5 names
> 2. before the first section: 65 names
> 3. before the first section: 142 names
> 4. before the first section: 144 names
> 5. before the first section: 230 names
> 6. before the first section: 165 names
> 7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
> 10. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 125 changes to the game with `effect_amount`
> 11. LAND_GENERATION: 7 other lands; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> 12. ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 6 other lands; hills; cliffs; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 4 more
> 13. TERRAIN_GENERATION: 31 patches of ground (PLACEHOLDER_TERRAIN, BASE_TERRAIN, MIDDLE_TERRAIN, WATER_A, FIRST_TRANSITION, SECOND_TRANSITION and 2 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 11 more
> 14. TERRAIN_GENERATION: 59 patches of ground (POND_TERRAIN, POND_OVERLAY, MIDDLE_TERRAIN_BLEND, WATER_B, BEACH_TERRAIN, WATER_A and 11 more); asks for COLLAPSE
> 15. OBJECTS_GENERATION: remarks and small settings
> 16. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 17. OBJECTS_GENERATION: 28 objects
> 18. OBJECTS_GENERATION: 42 objects
> 19. OBJECTS_GENERATION: 2 names
> 20. OBJECTS_GENERATION: 17 objects
> 21. OBJECTS_GENERATION: 18 objects
> 22. OBJECTS_GENERATION: 1 name
> 23. OBJECTS_GENERATION: 5 objects
> 24. OBJECTS_GENERATION: 13 names
> 25. OBJECTS_GENERATION: 14 objects
> 26. OBJECTS_GENERATION: 6 objects
> 27. OBJECTS_GENERATION: 4 names
> 28. OBJECTS_GENERATION: 8 names
> 29. OBJECTS_GENERATION: 1 name
> 30. OBJECTS_GENERATION: 2 objects
> 31. OBJECTS_GENERATION: 1 object
>
> The script has 68,504 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: MIDDLE_TERRAIN = 76, FIRST_TRANSITION = 3, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, ESCALATION_REVEALER = 1775, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, EW_FEUDAL, FEUDAL_AGE_START, and 814 more.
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
> Write chapter 11 of 31, and only that: LAND_GENERATION: 7 other lands; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,903 characters, whole in the lesson itself.]*

---

### 73

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Frigid Lake: snow light, snow and snow strong, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names (THEME_AUTUMN_COLD, COLLAPSE, NOMAD_UNIT)
> 2. before the first section: 27 names (LUMBERJACK_TERRAIN, BEACH_TERRAIN, SPAWN_TERRAIN, SPAWN_BLEND and 22 more); asks for EMPIRE_WARS, OVERWRITES, MAP_CONSTANTS, BIRCH_FOREST
> 3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
> 5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
> 6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
> 7. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 15 names
> 11. PLAYER_SETUP: 17 names
> 12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: the lands of the players
> 13. OBJECTS_GENERATION: remarks and small settings
> 14. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 15. OBJECTS_GENERATION: 24 objects
> 16. OBJECTS_GENERATION: 48 objects
> 17. OBJECTS_GENERATION: 1 name
> 18. OBJECTS_GENERATION: 15 objects
> 19. OBJECTS_GENERATION: 12 objects
> 20. OBJECTS_GENERATION: 13 objects
> 21. OBJECTS_GENERATION: 12 objects
> 22. OBJECTS_GENERATION: 3 objects
> 23. OBJECTS_GENERATION: 6 objects
> 24. OBJECTS_GENERATION: 1 name
> 25. OBJECTS_GENERATION: 12 names
> 26. OBJECTS_GENERATION: 11 objects
> 27. OBJECTS_GENERATION: 1 name
> 28. OBJECTS_GENERATION: 3 objects
>
> The script has 2,300 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: THEME_CONSTANTS, MIDDLE_BLEND = 59, MIDDLE_TERRAIN = 4, BASE_BLEND_C = 70, BASE_BLEND_B = 0, BASE_BLEND_A = 76, BASE_TERRAIN = 100, BASE_EDGE = 32, BASE_PLACEHOLDER = 6, BASE_FOREST_VARIATION_C = 104, BASE_FOREST_VARIATION_B = 104, BASE_FOREST_VARIATION_A = 106, BASE_FOREST = 105, SPAWN_BLEND = 37, SPAWN_TERRAIN = 4, BEACH_TERRAIN = 2, LUMBERJACK_TERRAIN = 100, MAP_CONSTANTS, OVERWRITES, ENABLE_FORAGERS, ENABLE_EDGE, MAJOR_UNGULATE, BALANCED_RELICS, REGICIDE_BUILDING, and 5 more.
>
> The last lines:
> ```rms
> /* ------------ Empire Wars Settings ------------ */
> /* ---------------------------------------------- */
>
> 	/* #define ESCALATION_MODE */
> 	#define ENABLE_FORAGERS
> 	/* #define ENABLE_HUNTERS */
> 	/* #define ENABLE_FISHERMEN */
> 	/* #define ENABLE_DOCK */
>
> #define OVERWRITES
> if OVERWRITES
> endif
>
> #define MAP_CONSTANTS
> if MAP_CONSTANTS
> 	#const LUMBERJACK_TERRAIN 100
> 	#const BEACH_TERRAIN 2
>
> 	#const SPAWN_TERRAIN 4
> 	#const SPAWN_BLEND 37
>
> 	#const BASE_FOREST 105
> 	#const BASE_FOREST_VARIATION_A 106
> 	#const BASE_FOREST_VARIATION_B 104
>
> 	if BIRCH_FOREST
> 		#const BASE_FOREST_VARIATION_C 110
> 	else
> 		#const BASE_FOREST_VARIATION_C 104
> 	endif
>
> 	#const BASE_PLACEHOLDER 6
> 	#const BASE_EDGE 32
> 	#const BASE_TERRAIN 100
> 	#const BASE_BLEND_A 76
> 	#const BASE_BLEND_B 0
> 	#const BASE_BLEND_C 70
>
> 	#const MIDDLE_TERRAIN 4
> 	#const MIDDLE_BLEND 59
> endif
>
> #define THEME_CONSTANTS
> ```
>
> Write chapter 3 of 28, and only that: before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,484 characters, whole in the lesson itself.]*

---

### 74

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Sandrift, in the African manner, with wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 37 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 7 names (THEME_AFRICAN, COLLAPSE, CENTRALISE_SPAWN, RESTRICTED_SPAWN and 3 more)
2. before the first section: 59 names (S_STRAGGLER, O_STRAGGLER, BEACH_TERRAIN, SPAWN_TERRAIN and 55 more); asks for OVERWRITES, MAP_CONSTANTS
3. before the first section: 142 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 23 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 144 names (PREDATOR_A, PREDATOR_B, NERITIC_A, AQUATIC_A and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
5. before the first section: 230 names (UNGULATE_A, UNGULATE_B, LUREABLE_A, LUREABLE_B and 24 more); asks for THREE_A, THREE_B, THREE_C, TWO_A and 12 more
6. before the first section: 165 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 160 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
10. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 125 changes to the game with `effect_amount`
11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; hills; cliffs; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 13 more
12. TERRAIN_GENERATION: 19 patches of ground (BASE_TERRAIN, PLACEHOLDER_TERRAIN, TRANSITION_TERRAIN); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 4 more
13. TERRAIN_GENERATION: 47 names (INDEPENDENT_FOREST, AVOID_SPAWN_SPECIFIC, ONE_GENERATION, TWO_GENERATION and 8 more); 18 patches of ground (REPLACE_A, REPLACE_B, REPLACE_C, REPLACE_D, REPLACE_E, REPLACE_F and 3 more); asks for TOURNAMENT_VERSION, SECURE_FOREST, 1_PLAYER_GAME, 2_PLAYER_GAME and 25 more
14. TERRAIN_GENERATION: 54 patches of ground (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
15. TERRAIN_GENERATION: 9 patches of ground (SPAWN_FOREST, EXTRA_CLUMP_TERRAIN); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 7 more
16. TERRAIN_GENERATION: 8 patches of ground (EXTRA_CLUMP_TERRAIN, SPAWN_FOREST); asks for ENABLE_EXTRA_CLUMP, AVOID_SPAWN, AVOID_SPAWN_SPECIFIC, ENABLE_AVOIDANCE and 9 more
17. TERRAIN_GENERATION: 51 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
18. TERRAIN_GENERATION: 71 patches of ground (SPAWN_TERRAIN, SPAWN_FOREST)
19. TERRAIN_GENERATION: 44 patches of ground (BASE_TERRAIN_VARIATION, PLACEHOLDER_TERRAIN, BASE_TERRAIN, BASE_BLEND_A, BASE_BLEND_B, BASE_BLEND_C and 1 more); asks for COLLAPSE
20. OBJECTS_GENERATION: remarks and small settings
21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
22. OBJECTS_GENERATION: 28 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 6 more
23. OBJECTS_GENERATION: 44 objects (PH_GENERIC_OFF, MOUNTAIN_SAND_A, MOUNTAIN_SAND_B)
24. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 17 objects (PH_GENERIC_ON, PH_GENERIC_OFF, ESCALATION_REVEALER, PH_COMPOSITE_OFF, PH_COMPOSITE_ON, WALL); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS_MODE, ESCALATION_MODE and 16 more
25. OBJECTS_GENERATION: 17 objects (PH_COMPOSITE_ON, MONASTERY, PH_COMPOSITE_OFF, PH_GENERIC_ON, PH_GENERIC_OFF, SHRUB and 1 more); asks for CAPTURE_THE_RELIC, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START and 4 more
26. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
27. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE, SMALL_MAP, MEDIUM_MAP
28. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 7 more
29. OBJECTS_GENERATION: 5 objects (PREDATOR_A, O_STRAGGLER, TREE_DEAD, RELIC); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS_MODE, LEGACY_RELICS and 7 more
30. OBJECTS_GENERATION: 9 objects (GOLD, STONE, SHRUB, UNGULATE_B, HERDABLE_B, NERITIC_A and 1 more); asks for INFINITE_RESOURCES, LUDIKRIS_MAP
31. OBJECTS_GENERATION: 13 names (EXTRA_STUFF, LM_A, LF_A, LM_B and 9 more); 21 objects (PH_WATER_ON, TREE_REEDS, LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 11 more
32. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, MILL, VILLAGER, FARM, PH_GENERIC_ON); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
33. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
34. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
35. OBJECTS_GENERATION: 9 names (LM_C, LF_C, LM_D, LF_D and 5 more); 25 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE and 3 more); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 9 more
36. OBJECTS_GENERATION: 2 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
37. OBJECTS_GENERATION: 1 object (RELIC); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME and 10 more

---

### 75

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Thames: water shallow and water medium. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 9 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP and LAND_GENERATION: 94 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 58 more); 10 changes to the game with `effect_amount`; 11 other lands; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, 2_PLAYER_GAME and 24 more
2. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: hills; 42 patches of ground (PLACEHOLDER_TERRAIN_A, WATER_SHALLOW, THAMES_BANK, PLACEHOLDER_TERRAIN_B, NORTHERN_TERRAIN)
3. TERRAIN_GENERATION: 76 patches of ground (NORTHERN_TERRAIN, PLACEHOLDER_TERRAIN_B, THAMES_BANK, SPAWN_TERRAIN, THAMES_BLEND_A, THAMES_BLEND_B and 26 more)
4. CONNECTION_GENERATION: remarks and small settings
5. OBJECTS_GENERATION: 16 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, HUNTABLE_COUNT and 12 more); 9 objects (PLACEHOLDER_GENERIC, ROCK_CHURCH, ROCK_A); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 2 more
6. OBJECTS_GENERATION: 4 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for INFINITE_RESOURCES
7. OBJECTS_GENERATION: 3 objects (STONE, PLACEHOLDER_GENERIC, HERDABLE_B)
8. OBJECTS_GENERATION: 2 objects (HUNTABLE_B)
9. OBJECTS_GENERATION: 8 names (FRESHWATER_COUNT, SALTWATER_COUNT, RELIC_DISTANCE, RELIC_SPACING and 4 more); 2 objects (LUREABLE_B, FURBEARER_B); asks for DEATH_MATCH, EXTRA_STUFF, EMPIRE_WARS_MODE, ESCALATION_MODE and 1 more

---

### 76

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Golden Stream, in the African manner, with wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 34 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 5 names (THEME_AFRICAN, COLLAPSE, ENABLE_FORAGERS, DECREASE_HERDABLE and 1 more)
2. before the first section: 61 names (BEACH_TERRAIN, SPAWN_TERRAIN, SPAWN_FOREST, BASE_FOREST and 57 more); asks for OVERWRITES, MAP_CONSTANTS
3. before the first section: 142 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 23 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 144 names (PREDATOR_A, PREDATOR_B, NERITIC_A, AQUATIC_A and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
5. before the first section: 230 names (UNGULATE_A, UNGULATE_B, LUREABLE_A, LUREABLE_B and 24 more); asks for THREE_A, THREE_B, THREE_C, TWO_A and 12 more
6. before the first section: 165 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 160 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
10. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 125 changes to the game with `effect_amount`
11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 1 other land; hills; cliffs; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 25 more
12. TERRAIN_GENERATION: 47 names (INDEPENDENT_FOREST, AVOID_SPAWN_SPECIFIC, ONE_GENERATION, TWO_GENERATION and 8 more); 17 patches of ground (PLACEHOLDER_FOREST, SPAWN_TERRAIN, TRANSITION_TERRAIN, MANGROVE_TERRAIN, BASE_FOREST, REPLACE_A and 8 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 32 more
13. TERRAIN_GENERATION: 31 patches of ground (ORIGIN_PLACEHOLDER)
14. TERRAIN_GENERATION: 32 patches of ground (PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
15. TERRAIN_GENERATION: 10 patches of ground (SPAWN_FOREST, EXTRA_CLUMP_TERRAIN); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 7 more
16. TERRAIN_GENERATION: 7 patches of ground (SPAWN_FOREST, EXTRA_CLUMP_TERRAIN); asks for TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP, LARGE_MAP and 9 more
17. TERRAIN_GENERATION: 54 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
18. TERRAIN_GENERATION: 60 patches of ground (SPAWN_TERRAIN, BASE_BLEND_A, BASE_BLEND_B, BASE_BLEND_C, WATER_A, MANGROVE_FOREST and 4 more)
19. OBJECTS_GENERATION: remarks and small settings
20. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
21. OBJECTS_GENERATION: 28 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 6 more
22. OBJECTS_GENERATION: 40 objects (PH_GENERIC_OFF)
23. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 17 objects (PH_GENERIC_ON, PH_GENERIC_OFF, ESCALATION_REVEALER, PH_COMPOSITE_OFF, PH_COMPOSITE_ON, WALL); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS_MODE, ESCALATION_MODE and 16 more
24. OBJECTS_GENERATION: 17 objects (PH_COMPOSITE_ON, MONASTERY, PH_COMPOSITE_OFF, S_STRAGGLER, PH_GENERIC_OFF, SHRUB and 1 more); asks for CAPTURE_THE_RELIC, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START and 4 more
25. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
26. OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
27. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 14 more
28. OBJECTS_GENERATION: 10 objects (PREDATOR_A, O_STRAGGLER, RELIC, GOLD, SHRUB, PH_GENERIC_ON and 2 more); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS_MODE, LEGACY_RELICS and 8 more
29. OBJECTS_GENERATION: 13 names (EXTRA_STUFF, LM_A, LF_A, LM_B and 9 more); 23 objects (TREE_REEDS, LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, FARM, MILL and 1 more); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 12 more
30. OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
31. OBJECTS_GENERATION: 6 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF)
32. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
33. OBJECTS_GENERATION: 9 names (LM_C, LF_C, LM_D, LF_D and 5 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE and 2 more); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 9 more
34. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more

---

### 77

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Marketplace: snow light, with wall, monastery and market. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 4 names
> 2. before the first section: 44 names
> 3. before the first section: 146 names
> 4. before the first section: 147 names
> 5. before the first section: 143 names
> 6. before the first section: 138 names
> 7. before the first section: 164 names
> 8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 10. PLAYER_SETUP: 8 names (PRELIMINARIES, EMPIRE_WARS, FEUDAL_AGE_START, NOMAD_START and 2 more); 105 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, NOMAD_MAP and 5 more
> 11. PLAYER_SETUP: 16 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 12 more); 84 changes to the game with `effect_amount`
> 12. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players; 5 other lands; hills; asks for LUDIKRIS_MAP, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 10 more
> 13. TERRAIN_GENERATION: 64 patches of ground (MARKET_PLACEHOLDER, BASE_TERRAIN, MARKET_TERRAIN, BASE_FOREST, MIDDLE_FOREST, KOTH_TERRAIN and 9 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 14 more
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
> The script has 69,158 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: PLACEHOLDER_TERRAIN = 64, MIDDLE_FOREST = 10, MARKET_TERRAIN = 25, BASE_TERRAIN = 0, SPAWN_TERRAIN = 25, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, and 799 more.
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
>
> 	effect_amount GAIA_SET_ATTRIBUTE MARKET ATTR_FOG_FLAG 1
> ```
>
> Write chapter 12 of 28, and only that: LAND_GENERATION and ELEVATION_GENERATION: the lands of the players; 5 other lands; hills; asks for LUDIKRIS_MAP, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 10 more
> Close every block that you open.

**Vitruvius:** > *[Map of 4,486 characters, whole in the lesson itself.]*

---

### 78

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Eruption: snow, snow light and snow strong, with wall, monastery and skeleton. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 4 names (THEME_MEDI, THEME_COLD, COLLAPSE, NOMAD_UNIT); asks for ANTIQUITY_MODE
> 2. before the first section: 40 names (S_STRAGGLER, LUMBERJACK_TERRAIN, BEACH_TERRAIN, SPAWN_TERRAIN and 21 more); asks for OVERWRITES, MAP_CONSTANTS, ANTIQUITY_MODE
> 3. before the first section: 146 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 4. before the first section: 147 names (WATER_C, TERRAIN_SHALLOWS, TERRAIN_RESTRICT, TERRAIN_ROAD and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 10 more
> 5. before the first section: 143 names (HERDABLE_A, HERDABLE_B, UNGULATE_A, UNGULATE_B and 23 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
> 6. before the first section: 138 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_MANGROVE and 10 more
> 7. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
> 8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 15 names
> 11. PLAYER_SETUP: 17 names
> 12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: the lands of the players
> 13. CONNECTION_GENERATION: roads
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 16. OBJECTS_GENERATION: 24 objects
> 17. OBJECTS_GENERATION: 48 objects
> 18. OBJECTS_GENERATION: 19 objects
> 19. OBJECTS_GENERATION: 13 objects
> 20. OBJECTS_GENERATION: 12 objects
> 21. OBJECTS_GENERATION: 7 objects
> 22. OBJECTS_GENERATION: 14 objects
> 23. OBJECTS_GENERATION: 7 objects
> 24. OBJECTS_GENERATION: 1 name
> 25. OBJECTS_GENERATION: 12 names
> 26. OBJECTS_GENERATION: 12 objects
> 27. OBJECTS_GENERATION: 9 objects
> 28. OBJECTS_GENERATION: 1 name
> 29. OBJECTS_GENERATION: 3 objects
>
> The script has 9,224 characters so far and stands in no section yet. Still open: `if THEME_CONSTANTS`, then `elseif THEME_AMERICAN`.
>
> Names that exist: WILDLIFE = 835, NOMAD_SCOUT = 1606, BIRD_B = 1056, BIRD_A = 96, AQUATIC_B = 456, AQUATIC_A = 457, NERITIC_A = 69, PREDATOR_B = 126, PREDATOR_A = 486, LUREABLE_B = 48, LUREABLE_A = 48, UNGULATE_B = 1239, UNGULATE_A = 1239, HERDABLE_B = 1243, HERDABLE_A = 1245, SHRUB = 59, O_STRAGGLER = 1053, TERRAIN_ROAD = 75, TERRAIN_RESTRICT = 40, TERRAIN_SHALLOWS = 4, WATER_C = 22, WATER_B = 23, WATER_A = 1, SIX_F, SIX_E, SIX_D, SIX_C, SIX_B, SIX_A, THREE_C, THREE_B, THREE_A, TWO_B, TWO_A, S_STRAGGLER = 350, THEME_COLD, and 44 more.
>
> The last lines:
> ```rms
> 			#const PREDATOR_B 486 /* Bear */
> 		elseif TWO_B
> 			#const PREDATOR_A 486 /* Bear */
> 			#const PREDATOR_B 126 /* Wolf */
> 		endif
>
> 		#const NERITIC_A 69 /* Shore Fish */
>
> 		if TWO_A
> 			#const AQUATIC_A 456 /* Salmon */
> 			#const AQUATIC_B 457 /* Tuna */
> 		elseif TWO_B
> 			#const AQUATIC_A 457 /* Tuna */
> 			#const AQUATIC_B 456 /* Salmon */
> 		endif
>
> 		if TWO_A
> 			#const BIRD_A 1056 /* Falcon */
> 			#const BIRD_B 96 /* Hawk */
> 		elseif TWO_B
> 			#const BIRD_A 96 /* Hawk */
> 			#const BIRD_B 1056 /* Falcon */
> 		endif
>
> 		if THREE_A
> 			#const NOMAD_SCOUT 814 /* Player Horse A */
> 		elseif THREE_B
> 			#const NOMAD_SCOUT 1602 /* Player Horse C */
> 		elseif THREE_C
> 			#const NOMAD_SCOUT 1606 /* Player Horse E */
> 		endif
>
> 		#const WILDLIFE 835 /* Wild Horse */
> 	elseif THEME_AMERICAN
> 		#const WATER_A 1 /* Normal Shallow Water */
> 		#const WATER_B 23 /* Normal Medium Water */
> ```
>
> Write chapter 4 of 29, and only that: before the first section: 147 names (WATER_C, TERRAIN_SHALLOWS, TERRAIN_RESTRICT, TERRAIN_ROAD and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 10 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,460 characters, whole in the lesson itself.]*

---

[Next page](great_v1_06.md)
