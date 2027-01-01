# Giant maps, chapter by chapter, page 11 of 30

### 157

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
> The script has 18,904 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: MOUNTAIN_TERRAIN_BLEND_C = 81, MOUNTAIN_TERRAIN_BLEND_B = 70, MOUNTAIN_TERRAIN_BLEND_A = 102, MOUNTAIN_TERRAIN = 76, MOUNTAIN_FOREST = 49, BASE_BLEND_D = 0, BASE_BLEND_C = 3, BASE_BLEND_B = 42, BASE_BLEND_A = 6, BASE_TERRAIN = 41, BASE_FOREST = 50, CIRCLE_IDENTIFICATION = 600, CIRCLE_ELEVATION = 7, CIRCLE_AVOIDANCE = 0, CIRCLE_CLUMPING = 15, CIRCLE_BASE = 3, CIRCLE_TILES = 32, CIRCLE_TERRAIN = 76, CONFINED_INCREASE = 1, WATER_POND, BASE_FOREST_VARIATION = 48, SPAWN_TERRAIN = 41, SPAWN_FOREST = 50, BEACH_TERRAIN = 2, and 8 more.
>
> The last lines:
> ```rms
> 		land_percent 100
> 		base_size 0
> 		top_border 18
> 		left_border 18
> 		right_border 18
> 		bottom_border 18
> 		land_position 50 20
> 		land_id 500
> 	}
>
> 	create_land
> 	{
> 		terrain_type MOUNTAIN_TERRAIN
> 		land_percent 100
> 		base_size 0
> 		top_border 18
> 		left_border 18
> 		right_border 18
> 		bottom_border 18
> 		land_position 20 50
> 		land_id 500
> 	}
>
> 	create_land
> 	{
> 		terrain_type MOUNTAIN_TERRAIN
> 		land_percent 100
> 		base_size 0
> 		top_border 18
> 		left_border 18
> 		right_border 18
> 		bottom_border 18
> 		land_position 80 50
> 		land_id 500
> 	}
>
> 	create_land
> 	{
> 		terrain_type MOUNTAIN_TERRAIN
> 		land_percent 100
> 		base_size 0
> 		top_border 18
> 		left_border 18
> 		right_border 18
> 		bottom_border 18
> 		land_position 50 80
> 		land_id 500
> 	}
>
> 	create_player_lands
> 	{
> 		terrain_type SPAWN_PLACEHOLDER
> 		number_of_tiles 1024
> 		base_size 12
> 		clumping_factor 15
> 		other_zone_avoidance_distance 2
> 		circle_radius 42 0
> 	}
> ```
>
> Write chapter 4 of 6, and only that: ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: 10 names (PLAYER_FOREST_TILES, PLAYER_FOREST_CLUMPS, PLAYER_FOREST_AVOIDANCE, PLAYER_FOREST_AVOIDANCE_EXTERNAL and 6 more); hills; 36 patches of ground (MOUNTAIN_TERRAIN, SNOW_STRONG, SNOW, SNOW_LIGHT, BASE_FOREST, BASE_TERRAIN and 11 more); asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 10 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,151 characters, whole in the lesson itself.]*

---

### 158

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Eruption: snow, snow light and snow strong, with wall, monastery and skeleton. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 29 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 4 names (THEME_MEDI, THEME_COLD, COLLAPSE, NOMAD_UNIT); asks for ANTIQUITY_MODE
2. before the first section: 40 names (S_STRAGGLER, LUMBERJACK_TERRAIN, BEACH_TERRAIN, SPAWN_TERRAIN and 21 more); asks for OVERWRITES, MAP_CONSTANTS, ANTIQUITY_MODE
3. before the first section: 146 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 147 names (WATER_C, TERRAIN_SHALLOWS, TERRAIN_RESTRICT, TERRAIN_ROAD and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 10 more
5. before the first section: 143 names (HERDABLE_A, HERDABLE_B, UNGULATE_A, UNGULATE_B and 23 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
6. before the first section: 138 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_MANGROVE and 10 more
7. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: the lands of the players; 2 other lands; hills; 25 patches of ground (SNOW, HILL_TERRAIN, SNOW_STRONG, SNOW_LIGHT, BASE_FOREST, HILL_FOREST and 6 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 11 more
13. CONNECTION_GENERATION: roads
14. OBJECTS_GENERATION: remarks and small settings
15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
16. OBJECTS_GENERATION: 24 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 9 more
17. OBJECTS_GENERATION: 48 objects (PH_GENERIC_OFF, EW_REVEALER); asks for EW_DARK
18. OBJECTS_GENERATION: 19 objects (PH_GENERIC_ON, PH_GENERIC_OFF, WALL, CORNER_PIECE, MONASTERY); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 9 more
19. OBJECTS_GENERATION: 13 objects (S_STRAGGLER, PH_GENERIC_OFF, SHRUB, GOLD); asks for DEATH_MATCH, INFINITE_RESOURCES, EW_FEUDAL, CLOSE_PROXIMITY and 1 more
20. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL
21. OBJECTS_GENERATION: 7 objects (PH_GENERIC_OFF, STONE); asks for CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL, TINY_MAP and 2 more
22. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 7 more
23. OBJECTS_GENERATION: 7 objects (PREDATOR_A, TREE_PINE, TREE_SNOWY, RELIC, GOLD, STONE and 1 more); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS, LEGACY_RELICS and 9 more
24. OBJECTS_GENERATION: 1 name (EXTRA_STUFF)
25. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
26. OBJECTS_GENERATION: 12 objects (FARM, PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON); asks for EW_FEUDAL, ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN and 1 more
27. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
28. OBJECTS_GENERATION: 1 name (AESTHETICS); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 3 more); asks for AESTHETICS, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 4 more
29. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME, 3_PLAYER_GAME and 11 more

---

### 159

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Lake Nomad Sp: shallow, water and deep water, with transport ship and fishing ship.
>
> The table of contents:
> 1. before the first section: 11 names
> 2. before the first section: 183 names (PRIMARY_LAND_TYPE, SECONDARY_LAND_TYPE, TERTIARY_LAND_TYPE, QUATERNARY_LAND_TYPE and 25 more); asks for TEMPERATE_BIOME, WOLOLOKINGDOMS, DE_AVAILABLE, HIGHLAND_BIOME and 8 more
> 3. before the first section: 104 names (BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE, DEER_TYPE and 6 more); asks for TEMPERATE_ANIMALS, DLC, DE_AVAILABLE, SNOW_ANIMALS and 2 more
> 4. PLAYER_SETUP: 82 names (FISH_TYPE, SECONDARY_FISH_TYPE, SHORE_FISH_TYPE, DEEP_FISH_TYPE and 10 more); asks for DLC, DE_AVAILABLE, TROPICAL_ANIMALS, SAVANNAH_ANIMALS and 6 more
> 5. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: 1 name (BEACH_ICY); the lands of the players; 13 other lands; 16 patches of ground (ISLAND_LAND_TYPE, PRIMARY_FOREST_TYPE, SECONDARY_LAND_TYPE, SECONDARY_FOREST_TYPE, TERTIARY_FOREST_TYPE, TERTIARY_LAND_TYPE and 5 more); roads; asks for SINGLE_PLAYER_VERSION, SNOWY_BIOME, SAVANNAH_BIOME, JUNGLE_BIOME and 1 more
> 6. OBJECTS_GENERATION: 28 objects (KING, VILLAGER, TRANSPORT_SHIP, FISHING_SHIP, RELIC, BERRY_TYPE and 13 more); asks for REGICIDE, SINGLE_PLAYER_VERSION, TINY_MAP, SMALL_MAP and 3 more
>
> The script has 32,563 characters so far and stands in <CONNECTION_GENERATION>. No `if` is open.
>
> Names that exist: DEEP_FISH_TYPE = 451, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_TYPE = 594, BERRY_TYPE = 59, TERTIARY_STRAGGLER_TREE_TYPE = 411, SECONDARY_STRAGGLER_TREE_TYPE = 349, PRIMARY_STRAGGLER_TREE_TYPE = 351, ISLAND_LAND_TYPE = 0, SINGLE_PLAYER_VERSION, BEACH_ICY = 37, SHEEP_IS_COW, SAVANNAH_ANIMALS, TROPICAL_ANIMALS, ASIAN_JUNGLE, TEMPERATE_JUNGLE, JUNGLE_ANIMALS, SNOWY_WEATHER, SNOW_ANIMALS, THUNDERSTORM_WEATHER, and 25 more.
>
> The last lines:
> ```rms
> 	terrain_cost TERTIARY_FOREST_TYPE 15
>
> 	terrain_size PRIMARY_LAND_TYPE 3 1
> 	terrain_size SECONDARY_LAND_TYPE 3 1
> 	terrain_size TERTIARY_LAND_TYPE 3 1
> 	terrain_size QUATERNARY_LAND_TYPE 3 1
> 	terrain_size PRIMARY_FOREST_TYPE 2 0
> 	terrain_size SECONDARY_FOREST_TYPE 2 0
> 	terrain_size TERTIARY_FOREST_TYPE 2 0
> }
>
> create_connect_all_lands {
> 	replace_terrain WATER SHALLOW
> 	replace_terrain MED_WATER SHALLOW
>
> 	terrain_cost WATER 12
> 	terrain_cost MED_WATER 12
> 	terrain_cost DEEP_WATER 0
> 	terrain_cost BEACH 12
> 	terrain_cost BEACH_ICY 12
> 	terrain_cost PRIMARY_LAND_TYPE 1
> 	terrain_cost SECONDARY_LAND_TYPE 1
> 	terrain_cost TERTIARY_LAND_TYPE 1
> 	terrain_cost QUATERNARY_LAND_TYPE 1
> 	terrain_cost ISLAND_LAND_TYPE 1
> 	terrain_cost PRIMARY_FOREST_TYPE 1
> 	terrain_cost SECONDARY_FOREST_TYPE 1
> 	terrain_cost TERTIARY_FOREST_TYPE 1
>
> 	terrain_size WATER 3 1
> 	terrain_size MED_WATER 3 1
> }
> ```
>
> Write chapter 6 of 6, and only that: OBJECTS_GENERATION: 28 objects (KING, VILLAGER, TRANSPORT_SHIP, FISHING_SHIP, RELIC, BERRY_TYPE and 13 more); asks for REGICIDE, SINGLE_PLAYER_VERSION, TINY_MAP, SMALL_MAP and 3 more
> Close every block that you open.

**Vitruvius:** > *[Map of 8,248 characters, whole in the lesson itself.]*

---

### 160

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
> 18. OBJECTS_GENERATION: 19 objects
> 19. OBJECTS_GENERATION: 14 objects
> 20. OBJECTS_GENERATION: 4 names
> 21. OBJECTS_GENERATION: 9 objects
> 22. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 9 objects (PH_WATER_ON, TREE_REEDS, TREE_MANGROVE)
> 23. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 22 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, FARM, MILL, VILLAGER); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 12 more
> 24. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, MILL, VILLAGER, DOCK, PH_HYBRID_ON, FISHING_SHIP and 1 more); asks for ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
> 25. OBJECTS_GENERATION: 12 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH)
> 26. OBJECTS_GENERATION: 1 name (AESTHETICS); 9 objects (BIRD_A, BIRD_B, PH_WATER_ON, ROCK_BEACH, PH_GENERIC_ON); asks for AESTHETICS
> 27. OBJECTS_GENERATION: 2 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
> 28. OBJECTS_GENERATION: 1 object (RELIC); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME and 10 more
>
> The script has 155,136 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `if EXTRA_STUFF`.
>
> Names that exist: PH_WATER_ON = 604, PH_GENERIC_ON = 600, PLANT_WEEDS = 1364, PLANT_SHRUB_GREEN = 1362, PLANT_BUSH_GREEN = 1360, ROCK_BEACH = 1148, SEA_ROCK_B = 396, SEA_ROCK_A = 389, BIRD_B = 1056, BIRD_A = 96, BETWEEN_BORDER_BLEND = 15, WATER_B = 23, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, and 814 more.
>
> Actor areas that are taken: 1000 (PH_GENERIC_OFF), 1001 (MILL), 1100 (VILLAGER), 1030 (DOCK), 1130 (FISHING_SHIP), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH).
>
> The last lines:
> ```rms
> 						avoid_actor_area 21 /* Herdable */
> 						avoid_actor_area 702 /* Minimum Primary Shrubbery Divider */
> 						avoid_actor_area 802 /* Minimum Primary Gold Divider */
> 						avoid_actor_area 812 /* Minimum Secondary Gold Divider */
> 						avoid_actor_area 822 /* Minimum Tertiary Gold Divider */
> 						avoid_actor_area 902 /* Minimum Primary Stone Divider */
> 						avoid_actor_area 912 /* Minimum Secondary Stone Divider */
> 						avoid_actor_area 1000 /* Forage Divider */
> 						avoid_actor_area 1001 /* Mill */
> 						avoid_actor_area 1010 /* Gold Divider */
> 						avoid_actor_area 1011 /* Mining Camp */
> 						avoid_actor_area 1220 /* Lumber Camp A Divider */
> 						avoid_actor_area 1221 /* Lumber Camp B Divider */
> 						avoid_actor_area 1222 /* Lumber Camp C Divider */
> 						avoid_actor_area 6007 /* Minimum Player Distance */
> 					}
> 				endif
> 			endif
> ```
>
> Write chapter 26 of 28, and only that: OBJECTS_GENERATION: 1 name (AESTHETICS); 9 objects (BIRD_A, BIRD_B, PH_WATER_ON, ROCK_BEACH, PH_GENERIC_ON); asks for AESTHETICS
> Close every block that you open.

**Vitruvius:** ```rms
			#define AESTHETICS
			if AESTHETICS
				create_object BIRD_A
				{
					number_of_objects rnd(2,3)
					set_scaling_to_map_size
				}

				create_object BIRD_B
				{
					number_of_objects rnd(1,2)
					set_scaling_to_map_size
				}

				create_object PH_WATER_ON
				{
					second_object SEA_ROCK_A
					number_of_objects 1024
					temp_min_distance_group_placement 14
					terrain_to_place_on WATER_B

					actor_area 500
					actor_area_radius 4

					avoid_actor_area 500 /* Sea Rocks */
				}

				create_object PH_WATER_ON
				{
					second_object SEA_ROCK_B
					number_of_objects 1024
					temp_min_distance_group_placement 14
					terrain_to_place_on WATER_B

					actor_area 500
					actor_area_radius 4

					avoid_actor_area 500 /* Sea Rocks */
				}

				create_object ROCK_BEACH
				{
					number_of_objects 1024
					temp_min_distance_group_placement 14
					terrain_to_place_on WATER_B

					actor_area 500
					actor_area_radius 4

					avoid_actor_area 500 /* Sea Rocks */
					avoid_actor_area 5041 /* Shoal Patches */
				}

				create_object ROCK_BEACH
				{
					number_of_objects 1024
					temp_min_distance_group_placement 14
					terrain_to_place_on WATER_B

					actor_area 500
					actor_area_radius 4

					avoid_actor_area 500 /* Sea Rocks */
					avoid_actor_area 5041 /* Shoal Patches */
				}

				create_object PH_GENERIC_ON
				{
					second_object PLANT_SHRUB_GREEN
					number_of_objects 6
					set_scaling_to_player_number
					layer_to_place_on BETWEEN_BORDER_BLEND

					actor_area 501
					actor_area_radius 0

					avoid_actor_area 501 /* Plants */
				}

				create_object PH_GENERIC_ON
				{
					second_object PLANT_WEEDS
					number_of_objects 6
					set_scaling_to_player_number
					layer_to_place_on BETWEEN_BORDER_BLEND

					actor_area 501
					actor_area_radius 0

					avoid_actor_area 501 /* Plants */
				}

				create_object PH_GENERIC_ON
				{
					second_object PLANT_BUSH_GREEN
					number_of_objects 6
					set_scaling_to_player_number
					layer_to_place_on BETWEEN_BORDER_BLEND

					actor_area 501
					actor_area_radius 0

					avoid_actor_area 501 /* Plants */
				}
			endif
		endif
```

---

### 161

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Golden Stream, in the African manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 5 names
> 2. before the first section: 61 names
> 3. before the first section: 142 names
> 4. before the first section: 144 names
> 5. before the first section: 230 names
> 6. before the first section: 165 names
> 7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
> 10. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 125 changes to the game with `effect_amount`
> 11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 1 other land; hills; cliffs; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 25 more
> 12. TERRAIN_GENERATION: 47 names (INDEPENDENT_FOREST, AVOID_SPAWN_SPECIFIC, ONE_GENERATION, TWO_GENERATION and 8 more); 17 patches of ground (PLACEHOLDER_FOREST, SPAWN_TERRAIN, TRANSITION_TERRAIN, MANGROVE_TERRAIN, BASE_FOREST, REPLACE_A and 8 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 32 more
> 13. TERRAIN_GENERATION: 31 patches of ground (ORIGIN_PLACEHOLDER)
> 14. TERRAIN_GENERATION: 32 patches of ground (PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
> 15. TERRAIN_GENERATION: 10 patches of ground (SPAWN_FOREST, EXTRA_CLUMP_TERRAIN); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 7 more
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
> The script has 68,423 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: PLACEHOLDER_TERRAIN = 64, TRANSITION_TERRAIN = 0, ISLAND_TERRAIN = 6, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, ESCALATION_REVEALER = 1775, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, EW_FEUDAL, and 812 more.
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
> Write chapter 11 of 34, and only that: LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 1 other land; hills; cliffs; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 25 more
> Close every block that you open.

**Vitruvius:** > *[Map of 3,134 characters, whole in the lesson itself.]*

---

### 162

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Random World: med water, water and ice, with rock, oaktree and transport ship.
>
> The table of contents:
> 1. PLAYER_SETUP: 53 names (MAINLAND, TERRAIN_BLOCKER, HERDABLE, BIRD and 14 more); 1 change to the game with `effect_amount`; asks for BATTLE_ROYALE, LUDIKRIS_MAP, GIGANTIC_MAP, HUGE_MAP and 7 more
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
> The script has 18,109 characters so far and stands in <LAND_GENERATION>. No `if` is open.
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

### 163

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Land Madness, in the Medi manner, with wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 29 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 4 names (THEME_MEDI, THEME_ASIAN, COLLAPSE, NOMAD_UNIT); asks for ANTIQUITY_MODE
2. before the first section: 48 names (LUMBERJACK_TERRAIN, BEACH_TERRAIN, SPAWN_FOREST, SPAWN_TERRAIN and 24 more); asks for OVERWRITES, MAP_CONSTANTS, THEME_MEDI
3. before the first section: 146 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 147 names (WATER_C, TERRAIN_SHALLOWS, TERRAIN_RESTRICT, TERRAIN_ROAD and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 10 more
5. before the first section: 143 names (HERDABLE_A, HERDABLE_B, UNGULATE_A, UNGULATE_B and 23 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
6. before the first section: 138 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_MANGROVE and 10 more
7. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
12. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players; 1 other land; hills; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
13. TERRAIN_GENERATION: 1 name (FOREST_GENERATION); 41 patches of ground (RING_TERRAIN, SURROUNDING_TERRAIN, BASE_TERRAIN); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 5 more
14. TERRAIN_GENERATION: 73 patches of ground (RING_TERRAIN, BASE_TERRAIN, SURROUNDING_TERRAIN, EXTRA_BLEND, BASE_FOREST, RING_TERRAIN_BLEND and 4 more); asks for COLLAPSE
15. CONNECTION_GENERATION: roads
16. OBJECTS_GENERATION: remarks and small settings
17. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
18. OBJECTS_GENERATION: 24 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 9 more
19. OBJECTS_GENERATION: 47 objects (PH_GENERIC_OFF, EW_REVEALER); asks for EW_DARK
20. OBJECTS_GENERATION: 21 objects (O_STRAGGLER, PH_GENERIC_ON, PH_GENERIC_OFF, WALL, CORNER_PIECE, MONASTERY); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 9 more
21. OBJECTS_GENERATION: 19 objects (S_STRAGGLER, PH_GENERIC_OFF, SHRUB, GOLD); asks for DEATH_MATCH, INFINITE_RESOURCES, EW_FEUDAL, DEBUG_MODE and 1 more
22. OBJECTS_GENERATION: 4 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D); 22 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A, REVEALER_TEMPORARY, UNGULATE_B and 1 more); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 16 more
23. OBJECTS_GENERATION: 7 objects (PREDATOR_A, O_STRAGGLER, RELIC, GOLD, STONE, SHRUB and 1 more); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS, LEGACY_RELICS and 8 more
24. OBJECTS_GENERATION: 1 name (EXTRA_STUFF)
25. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
26. OBJECTS_GENERATION: 12 objects (FARM, PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON); asks for EW_FEUDAL, ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN and 1 more
27. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
28. OBJECTS_GENERATION: 1 name (AESTHETICS); 8 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for AESTHETICS
29. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME, 3_PLAYER_GAME and 11 more

---

### 164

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
> 8. OBJECTS_GENERATION: 20 objects (COMMON_FORAGE, GOLD, STONE, DLC_PIG, PLAYER_BOAR, PLAYER_SHEEP and 8 more); asks for NOMAD_VERSION
> 9. OBJECTS_GENERATION: 26 objects (STONE, GOLD, HILL_SHEEP, HILL_DEER, HILL_PREDATOR, HILL_TREE and 17 more); asks for NOMAD_VERSION
> 10. OBJECTS_GENERATION: 18 objects
>
> The script has 26,545 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: LAKE_TERRAIN = 1, SWAMP_FOREST_UPGRADE = 1053, NEUTRAL_LAND_TERRAIN = 0, PLAYER_LAND_TERRAIN = 12, MAP_BASE_TERRAIN = 9, NOMAD_VERSION, ONGRID_PLACEHOLDER_1 = 278, REED_TREE = 1350, REED_SHALLOWS = 90, BEACH_WHITE = 53, SWAMP_FOREST = 55, SWAMP_TERRAIN = 54, RIVER_TERRAIN = 58, BIRD_TYPE_E = 1305, BIRD_TYPE_D = 1056, BIRD_TYPE_C = 1028, BIRD_TYPE_B = 96, BIRD_TYPE_A = 96, GREAT_FISH_TYPE = 450, STANDARD_FISH_TYPE = 456, COMMON_CROCODILE = 1031, SWAMP_PREDATOR = 1031, SWAMP_FORAGE = 59, SWAMP_FISH = 1141, and 61 more.
>
> The last lines:
> ```rms
> #const OTHER_NEUTRAL_SHEEP 1600 /* cow brown */
> #const OTHER_NEUTRAL_DEER 65	/* deer */
> #const OTHER_NEUTRAL_PREDATOR 486	/* bear */
> #const SWAMP_FISH 1141 /* boxturtles */
> #const SWAMP_FORAGE 59 /* berries */
> #const SWAMP_PREDATOR 1031	/* crocodile */
> #const COMMON_CROCODILE 1031	/* crocodile */
> #const STANDARD_FISH_TYPE 456	/* salmon */
> #const GREAT_FISH_TYPE 450	/* marlin */
> #const BIRD_TYPE_A 96	/* hawk */
> #const BIRD_TYPE_B 96	/* hawk */
> #const BIRD_TYPE_C 1028	/* stork */
> #const BIRD_TYPE_D 1056	/* falcon */
> #const BIRD_TYPE_E 1305	/* vulture */
> endif
>
>
> /* shared constants */
>
> #const LAKE_TERRAIN 1	/* water */
> #const RIVER_TERRAIN 58 /* azure water */
> #const SWAMP_TERRAIN 54	/* mangrove shallows */
> #const SWAMP_FOREST 55	/* mangrove forest */
>
> #const BEACH_WHITE 53
> #const REED_SHALLOWS 90
> #const REED_TREE 1350
> #const ONGRID_PLACEHOLDER_1 278
> ```
>
> Write chapter 5 of 10, and only that: PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION: 17 names (TOO_MANY_PLAYERS); 1 change to the game with `effect_amount`; the lands of the players; 9 other lands; hills; asks for NOMAD_VERSION, 8_PLAYER_GAME, TINY_MAP, SMALL_MAP and 9 more
> Close every block that you open.

**Vitruvius:** > *[Map of 5,831 characters, whole in the lesson itself.]*

---

### 165

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Shipwreck: shallows azure, water medium and water shallow, with nine bands. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 159 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, M_STRAGGLER and 37 more); asks for ANTIQUITY_MODE, THEME_SELECTION, OVERWRITES, MAP_CONSTANTS and 5 more
> 2. PLAYER_SETUP: 3 names (CONFINED_INCREASE, WATER_DEFAULT); 4 changes to the game with `effect_amount`; asks for CONFINED_SETUP
> 3. LAND_GENERATION: 34 names (CIRCLE_TILES, CIRCLE_BASE, CIRCLE_CLUMPING, CIRCLE_AVOIDANCE and 4 more); 20 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 13 more
> 4. LAND_GENERATION: 25 other lands; asks for SHALLOW_GENERATION_B
> 5. LAND_GENERATION: 24 other lands; asks for SHALLOW_GENERATION_A, SHALLOW_GENERATION_B
> 6. LAND_GENERATION: 25 other lands; asks for SHALLOW_GENERATION_A
> 7. LAND_GENERATION: the lands of the players; 40 other lands; asks for SHALLOW_GENERATION_B, SHALLOW_GENERATION_A, MAPSIZE_BELOW_SMALL, MAPSIZE_SMALL and 2 more
> 8. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: hills; 37 patches of ground (BASE_TERRAIN, PLACEHOLDER_TERRAIN_A, MIDDLE_TERRAIN, MIDDLE_EDGE); asks for COLLAPSE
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
> The script has 13,542 characters so far and stands in <LAND_GENERATION>. Still open: `if COLLAPSE`.
>
> Names that exist: SHALLOW_GENERATION_B, CIRCLE_IDENTIFICATION = 500, CIRCLE_ELEVATION = 0, CIRCLE_AVOIDANCE = 0, CIRCLE_CLUMPING = 15, CIRCLE_BASE = 7, CIRCLE_TILES = 278, CIRCLE_TERRAIN = 1, SHALLOW_GENERATION_A, CONFINED_INCREASE = 1, WATER_DEFAULT, COASTAL_AESTHETIC = 1358, CENTRE_AESTHETIC_B = 1360, CENTRE_AESTHETIC_A = 1362, CAPTURE_TERRAIN = 12, CENTRE_BLEND = 3, CENTRE_TERRAIN = 9, COASTAL_TERRAIN = 0, MIDDLE_BLEND_C = 102, MIDDLE_BLEND_B = 0, MIDDLE_BLEND_A = 3, MIDDLE_TERRAIN = 76, MIDDLE_EDGE = 4, MIDDLE_FOREST_VARIATION = 10, and 27 more.
>
> The last lines:
> ```rms
> 		create_land { if SHALLOW_GENERATION_A terrain_type SHALLOWS_AZURE else terrain_type CIRCLE_TERRAIN endif number_of_tiles CIRCLE_TILES base_size CIRCLE_BASE clumping_factor CIRCLE_CLUMPING avoidance_distance CIRCLE_AVOIDANCE base_elevation CIRCLE_ELEVATION land_id CIRCLE_IDENTIFICATION land_position 71 74 }
> 		create_land { if SHALLOW_GENERATION_A terrain_type SHALLOWS_AZURE else terrain_type CIRCLE_TERRAIN endif number_of_tiles CIRCLE_TILES base_size CIRCLE_BASE clumping_factor CIRCLE_CLUMPING avoidance_distance CIRCLE_AVOIDANCE base_elevation CIRCLE_ELEVATION land_id CIRCLE_IDENTIFICATION land_position 70 75 }
> ```
>
> Write chapter 4 of 18, and only that: LAND_GENERATION: 25 other lands; asks for SHALLOW_GENERATION_B
> Close every block that you open.

**Vitruvius:** > *[Map of 6,488 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - a block `{ }` or a lot `start_random` is left open at the end: the chapter was cut off or not closed
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 6,489 characters, whole in the lesson itself.]*

---

### 166

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Elysium: water, med water and deep water, with goose, horse and transport ship.
>
> The table of contents:
> 1. before the first section: 144 names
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
> The script has 50,712 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: OTHER_NEUTRAL_PREDATOR = 486, OTHER_NEUTRAL_DEER = 65, OTHER_NEUTRAL_SHEEP = 1600, OTHER_NEUTRAL_BOAR = 48, OTHER_NEUTRAL_FORAGE = 59, LOWLAND_PREDATOR = 126, LOWLAND_DEER = 1796, LOWLAND_SHEEP = 1060, LOWLAND_BOAR = 48, LOWLAND_FORAGE = 1059, HILL_DEER = 1239, HILL_PREDATOR = 486, HILL_SHEEP = 1060, LOWLAND_STRAGGELR_C = 1348, LOWLAND_STRAGGELR_B = 1347, LOWLAND_STRAGGELR_A = 1349, HILL_TOP_TREE = 413, HILL_TREE = 1250, COMMON_STRAGGELR_C = 1717, COMMON_STRAGGELR_B = 350, COMMON_STRAGGELR_A = 349, HILL_TOP_LAYER = 74, LOW_MAP_BASE_TERRAIN = 100, HILL_TERRAIN = 70, NEUTRAL_LAND_TERRAIN = 0, and 60 more.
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

### 167

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Ring Fortress: snow light, with monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 26 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 3 names (THEME_COLD, COLLAPSE, NOMAD_UNIT)
2. before the first section: 27 names (S_STRAGGLER, LUMBERJACK_TERRAIN, BEACH_TERRAIN, SPAWN_FOREST and 23 more); asks for OVERWRITES, MAP_CONSTANTS
3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
7. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: the lands of the players; 1 other land; hills; 12 patches of ground (BASE_FOREST, BASE_FOREST_VARIATION_A, BASE_FOREST_VARIATION_B, BASE_BLEND_A, BASE_BLEND_B, BASE_BLEND_C and 4 more); roads; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 12 more
13. OBJECTS_GENERATION: remarks and small settings
14. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
15. OBJECTS_GENERATION: 24 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 9 more
16. OBJECTS_GENERATION: 47 objects (PH_GENERIC_OFF, EW_REVEALER); asks for EW_DARK
17. OBJECTS_GENERATION: 1 name (WALL_PLACEHOLDER); 18 objects (PH_GENERIC_OFF, PH_GENERIC_ON, WALL_PLACEHOLDER, CORNER_PIECE); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 7 more
18. OBJECTS_GENERATION: 20 objects (PH_GENERIC_ON, PH_GENERIC_OFF, MONASTERY, S_STRAGGLER, SHRUB, GOLD); asks for REGICIDE, CENTRALISE_OBJECT, REGICIDE_BUILDING, NOMAD_START and 7 more
19. OBJECTS_GENERATION: 20 objects (PH_GENERIC_OFF, STONE, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL, DEATH_MATCH and 7 more
20. OBJECTS_GENERATION: 7 objects (O_STRAGGLER, RELIC, GOLD, STONE, SHRUB, UNGULATE_B); asks for DEATH_MATCH, LEGACY_RELICS, TINY_MAP, SMALL_MAP and 6 more
21. OBJECTS_GENERATION: 1 name (EXTRA_STUFF)
22. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
23. OBJECTS_GENERATION: 12 objects (FARM, PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON); asks for EW_FEUDAL, ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN and 1 more
24. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
25. OBJECTS_GENERATION: 1 name (AESTHETICS); 15 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 7 more); asks for AESTHETICS
26. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME, 3_PLAYER_GAME and 11 more

---

### 168

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Nile Delta: med water, water and road, with transport ship, dorado and shore fish. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 30 names (POS_DEFAULT, POS_1V1, POS_2V1, POS_2V2 and 10 more); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, 3_PLAYER_GAME, 1_TEAM_GAME and 12 more
> 2. LAND_GENERATION: 6 names (SAVANNAH, MOORLAND, CRACKEDIT, ACACIA_FOREST and 2 more)
> 3. LAND_GENERATION: 3 names (NILEDELTA_PATCHTOP); the lands of the players; 15 other lands; asks for POS_DEFAULT, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 7 more
> 4. LAND_GENERATION: 15 other lands; asks for LNR_ATEAMLEFT, POS, POS_3V3, POS_4V3
> 5. LAND_GENERATION: 30 other lands; asks for LNR_ATEAMLEFT, POS_3V4, POS_4V4, LUDIKRIS_MAP
> 6. TERRAIN_GENERATION: 1 name
> 7. OBJECTS_GENERATION and ELEVATION_GENERATION: 15 names
> 8. CONNECTION_GENERATION: roads
>
> Write chapter 1 of 8, and only that: PLAYER_SETUP: 30 names (POS_DEFAULT, POS_1V1, POS_2V1, POS_2V2 and 10 more); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, 3_PLAYER_GAME, 1_TEAM_GAME and 12 more
> Close every block that you open.

**Vitruvius:** ```rms
/* Nile Delta */

#include_drs random_map.def 

if 1_PLAYER_GAME
			#define POS_DEFAULT
elseif 2_PLAYER_GAME
			#define POS_1V1
elseif 3_PLAYER_GAME
	if 1_TEAM_GAME
			#define POS_2V1
	else
			#define POS_DEFAULT
	endif
elseif 4_PLAYER_GAME
	if 2_TEAM_GAME
			#define POS_2V2
	else
			#define POS_DEFAULT
	endif
elseif 5_PLAYER_GAME
	if 2_TEAM_GAME
		if TEAM0_SIZE0
			if TEAM1_SIZE3
			#define POS_3V2
			elseif TEAM2_SIZE3
			#define POS_2V3
			else
			#define POS_DEFAULT
			endif
		else
			#define POS_DEFAULT
		endif
	else
			#define POS_DEFAULT
	endif
elseif 6_PLAYER_GAME
	if 2_TEAM_GAME
		if TEAM0_SIZE0
			if TEAM1_SIZE3
			#define POS_3V3
			elseif TEAM2_SIZE3
			#define POS_3V3
			elseif TEAM1_SIZE4
			#define POS_4V2
			elseif TEAM2_SIZE4
			#define POS_2V4
			else
			#define POS_DEFAULT
			endif
		else
			#define POS_DEFAULT /* or 2v2v1v1 3v2v1 etc.. */
		endif
	else
			#define POS_DEFAULT /* or multiple teams */
	endif
elseif 7_PLAYER_GAME
	if 2_TEAM_GAME
		if TEAM0_SIZE0
			if TEAM1_SIZE4
			#define POS_4V3
			elseif TEAM2_SIZE4
			#define POS_3V4
			else
			#define POS_DEFAULT
			endif
		else
			#define POS_DEFAULT
		endif
	else
			#define POS_DEFAULT
	endif
elseif 8_PLAYER_GAME
	if 2_TEAM_GAME
		if TEAM0_SIZE0
			if TEAM1_SIZE4
			#define POS_4V4
			elseif TEAM2_SIZE4
			#define POS_4V4
			else /* includes 5v3, 6v2, 3v3v2 and other combinations */
			#define POS_DEFAULT
			endif
		else
			#define POS_DEFAULT
		endif
	else
			#define POS_DEFAULT
	endif
else 

endif

start_random
percent_chance 50
#define LNR_ATEAMLEFT
end_random

	#define NILEDELTA_PATCHTOP




<PLAYER_SETUP>

if POS_DEFAULT
  grouped_by_team
  
  behavior_version 0
else
  direct_placement
endif

  nomad_resources
  force_nomad_treaty
  ai_info_map_type MIGRATION 1 0 0
```

---

### 169

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Loch Ness: water shallow, snow and shallows. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 8 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP: 31 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 26 more); asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
2. LAND_GENERATION: 29 names (LOCH_TILES, LOCH_BASE, LOCH_CLUMPING, LOCH_ORIENTATION_A and 1 more); 47 other lands; asks for MAPSIZE_BELOW_SMALL, MAPSIZE_BELOW_MEDIUM, MAPSIZE_BELOW_NORMAL, MAPSIZE_BELOW_LARGE and 6 more
3. LAND_GENERATION: 46 names (SPAWN_TILES, UNEVEN_TEAMS, EVEN_TEAMS, SWITCH_A and 11 more); 4 other lands; asks for 2_PLAYER_GAME, 2_TEAM_GAME, 4_PLAYER_GAME, 6_PLAYER_GAME and 20 more
4. ELEVATION_GENERATION and CLIFF_GENERATION: 5 other lands; hills; asks for GENERATE_LAND_D, 4_PLAYER_GAME, LOCH_ORIENTATION_B, LOCH_ORIENTATION_A and 13 more
5. TERRAIN_GENERATION: 44 patches of ground (BASE_TERRAIN, LOCH_TERRAIN, PLACEHOLDER_TERRAIN_E, SHALLOWS, WATER_SHALLOW, PLACEHOLDER_TERRAIN_A and 1 more)
6. OBJECTS_GENERATION: 28 patches of ground (SHALLOWS, WATER_SHALLOW, WATER_MEDIUM, PLACEHOLDER_TERRAIN_A, LOCH_TERRAIN, SPAWN_TERRAIN and 10 more)
7. OBJECTS_GENERATION: 19 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, NESSIE and 15 more); 9 objects (NESSIE, PLACEHOLDER_GENERIC, GOLD, STONE); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 2 more
8. OBJECTS_GENERATION: 5 names (FRESHWATER_COUNT, SALTWATER_COUNT, EXTRA_STUFF, EMPIRE_WARS_FORAGERS and 1 more); 14 objects (RELIC, ROCK_A, PLACEHOLDER_GENERIC); asks for DEATH_MATCH, MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL and 15 more

---

### 170

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Bf Rivers Lr: water, med water and deep water, with rock and outlaw.
>
> The table of contents:
> 1. before the first section: 188 names
> 2. before the first section: 157 names (BEACH_TYPE, BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE and 6 more); asks for USE_RANDOM_BEACHES, DE_AVAILABLE, DLC_NO_WK, TEMPERATE_ANIMALS and 5 more
> 3. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 7 names (ROAD_KOTH, ISLAND_25, ISLAND_26, ISLAND_27 and 1 more); 8 changes to the game with `effect_amount`; the lands of the players; 4 other lands; hills; 18 patches of ground (MED_WATER, DEEP_WATER, LAND_A, PLACEHOLDER_TERRAIN, FOREST_A, LAND_B and 5 more); asks for UP_EXTENSION, SUNNY_WEATHER, RAINY_WEATHER, THUNDERSTORM_WEATHER and 21 more
> 4. CONNECTION_GENERATION and OBJECTS_GENERATION: 4 names (BEACH_ICY, REED_TREE, OUTLAW, MASKING_UNIT); roads; 14 objects (REED_TREE, ROCK, TOWN_CENTER, VILLAGER, SCOUT, KING and 7 more); asks for FIXED_POSITIONS, DE_AVAILABLE, REGICIDE, SPECIAL_CENTER and 6 more
> 5. OBJECTS_GENERATION: 18 objects (GOLD, STONE, SHEEP_TYPE, DEER_TYPE, BOAR_TYPE, PREDATOR_TYPE and 2 more); asks for DEATH_MATCH, DEFEND_WONDER, DE_AVAILABLE
> 6. OBJECTS_GENERATION: 14 objects (GOLD, STONE, BERRY_TYPE, STRAGGLER_A, STRAGGLER_B, STRAGGLER_C and 7 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
>
> The script has 40,779 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, PREDATOR_TYPE = 126, DEER_TYPE = 65, SHEEP_TYPE = 594, BERRY_TYPE = 59, STRAGGLER_C = 411, STRAGGLER_B = 349, STRAGGLER_A = 351, LAND_A = 14, MASKING_UNIT = 127, OUTLAW = 158, REED_TREE = 1350, BEACH_ICY = 37, ROAD_KOTH = 40, SPECIAL_CENTER, ISLAND_27, ISLAND_26, ISLAND_25, BOAR_TYPE = 48, SAVANNAH_ANIMALS, ASIAN_JUNGLE, and 35 more.
>
> The last lines:
> ```rms
> 	min_distance_group_placement 6
> 	avoid_forest_zone 1
> }
>
> create_object GOLD
> {
> 	number_of_groups 2
> 	number_of_objects 5
> 	group_variance 1
> 	set_tight_grouping
> 	set_gaia_object_only
> 	place_on_specific_land_id 26
> 	min_distance_group_placement 6
> 	avoid_forest_zone 1
> }
>
> create_object STONE
> {
> 	number_of_groups 2
> 	number_of_objects 4
> 	group_variance 1
> 	set_tight_grouping
> 	set_gaia_object_only
> 	place_on_specific_land_id 26
> 	min_distance_group_placement 6
> 	avoid_forest_zone 1
> }
>
> create_object GOLD
> {
> 	number_of_groups 2
> 	number_of_objects 5
> 	group_variance 1
> 	set_tight_grouping
> 	set_gaia_object_only
> 	place_on_specific_land_id 27
> 	min_distance_group_placement 6
> 	avoid_forest_zone 1
> }
>
> create_object STONE
> {
> 	number_of_groups 2
> 	number_of_objects 4
> 	group_variance 1
> 	set_tight_grouping
> 	set_gaia_object_only
> 	place_on_specific_land_id 27
> 	min_distance_group_placement 6
> 	avoid_forest_zone 1
> }
> ```
>
> Write chapter 6 of 6, and only that: OBJECTS_GENERATION: 14 objects (GOLD, STONE, BERRY_TYPE, STRAGGLER_A, STRAGGLER_B, STRAGGLER_C and 7 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> Close every block that you open.

**Vitruvius:** > *[Map of 4,187 characters, whole in the lesson itself.]*

---

[Next page](great_v1_12.md)
