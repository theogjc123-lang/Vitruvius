# Giant maps, chapter by chapter, page 1 of 30

### 1

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Lake Nomad Sp: shallow, water and deep water, with transport ship and fishing ship.
>
> The table of contents:
> 1. before the first section: 11 names (SINGLE_PLAYER_VERSION, DLC, DLC_NO_WK, WOLOLOKINGDOMS and 5 more); asks for DE_AVAILABLE, DLC_TIGER, UP_EXTENSION, DLC_COW and 1 more
> 2. before the first section: 183 names (PRIMARY_LAND_TYPE, SECONDARY_LAND_TYPE, TERTIARY_LAND_TYPE, QUATERNARY_LAND_TYPE and 25 more); asks for TEMPERATE_BIOME, WOLOLOKINGDOMS, DE_AVAILABLE, HIGHLAND_BIOME and 8 more
> 3. before the first section: 104 names (BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE, DEER_TYPE and 6 more); asks for TEMPERATE_ANIMALS, DLC, DE_AVAILABLE, SNOW_ANIMALS and 2 more
> 4. PLAYER_SETUP: 82 names (FISH_TYPE, SECONDARY_FISH_TYPE, SHORE_FISH_TYPE, DEEP_FISH_TYPE and 10 more); asks for DLC, DE_AVAILABLE, TROPICAL_ANIMALS, SAVANNAH_ANIMALS and 6 more
> 5. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: 1 name (BEACH_ICY); the lands of the players; 13 other lands; 16 patches of ground (ISLAND_LAND_TYPE, PRIMARY_FOREST_TYPE, SECONDARY_LAND_TYPE, SECONDARY_FOREST_TYPE, TERTIARY_FOREST_TYPE, TERTIARY_LAND_TYPE and 5 more); roads; asks for SINGLE_PLAYER_VERSION, SNOWY_BIOME, SAVANNAH_BIOME, JUNGLE_BIOME and 1 more
> 6. OBJECTS_GENERATION: 28 objects (KING, VILLAGER, TRANSPORT_SHIP, FISHING_SHIP, RELIC, BERRY_TYPE and 13 more); asks for REGICIDE, SINGLE_PLAYER_VERSION, TINY_MAP, SMALL_MAP and 3 more
>
> The script has 11,788 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: JUNGLE_ANIMALS, SNOW_ANIMALS, TEMPERATE_ANIMALS, WOLOLOKINGDOMS, DLC, SAVANNAH_ANIMALS, TROPICAL_ANIMALS, ASIAN_JUNGLE, TEMPERATE_JUNGLE, SNOWY_WEATHER, THUNDERSTORM_WEATHER, RAINY_WEATHER, SUNNY_WEATHER, TERTIARY_STRAGGLER_TREE_TYPE = 411, SECONDARY_STRAGGLER_TREE_TYPE = 349, PRIMARY_STRAGGLER_TREE_TYPE = 351, AUTUMN_BIOME, TERTIARY_FOREST_TYPE = 10, SECONDARY_FOREST_TYPE = 10, PRIMARY_FOREST_TYPE = 13, ISLAND_LAND_TYPE = 0, QUATERNARY_LAND_TYPE = 9, TERTIARY_LAND_TYPE = 6, SECONDARY_LAND_TYPE = 3, and 14 more.
>
> The last lines:
> ```rms
>
> 	if DLC_NO_WK
> 		#const PRIMARY_FOREST_TYPE 48	/* dragon forest */
> 		#const SECONDARY_FOREST_TYPE 49	/* baobab forest */
> 		#const TERTIARY_FOREST_TYPE 50	/* acacia forest */
> 	else
> 		#const PRIMARY_FOREST_TYPE 13	/* palm forest */
> 		#const SECONDARY_FOREST_TYPE 10	/* (oak) forest */
> 		#const TERTIARY_FOREST_TYPE 10	/* (oak) forest */
> 	endif
>
> 	if DLC
> 		#const PRIMARY_STRAGGLER_TREE_TYPE 1052		/* baobab tree */
> 		#const SECONDARY_STRAGGLER_TREE_TYPE 1063	/* acacia tree */
> 		#const TERTIARY_STRAGGLER_TREE_TYPE 1051	/* dragon tree */
> 	else
> 		#const PRIMARY_STRAGGLER_TREE_TYPE 351		/* palmtree */
> 		#const SECONDARY_STRAGGLER_TREE_TYPE 349	/* oaktree */
> 		#const TERTIARY_STRAGGLER_TREE_TYPE 411		/* (oak) tree */
> 	endif
>
> 	start_random
> 		percent_chance 90	#define SUNNY_WEATHER
> 		percent_chance 5	#define RAINY_WEATHER
> 		percent_chance 5	#define THUNDERSTORM_WEATHER
> 	end_random
> endif
> ```
>
> Write chapter 3 of 6, and only that: before the first section: 104 names (BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE, DEER_TYPE and 6 more); asks for TEMPERATE_ANIMALS, DLC, DE_AVAILABLE, SNOW_ANIMALS and 2 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,488 characters, whole in the lesson itself.]*

---

### 2

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Hengehold. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 10 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 34 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 29 more); the lands of the players; 1 other land; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, LUDIKRIS_MAP and 14 more
2. TERRAIN_GENERATION: 57 patches of ground (SLOPE_TERRAIN, RESOURCE_TERRAIN, OUTSIDE_TERRAIN, PLACEHOLDER_TERRAIN_A, RESOURCE_TRANSITION_A, RESOURCE_TRANSITION_B and 13 more)
3. CONNECTION_GENERATION: remarks and small settings
4. OBJECTS_GENERATION: remarks and small settings
5. OBJECTS_GENERATION: 19 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, STONEHENGE and 15 more); 12 objects (STONEHENGE, PLACEHOLDER_GENERIC, GOLD); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, EMPIRE_WARS_MODE
6. OBJECTS_GENERATION: 3 names (HERDABLE_DISTANCE, LUREABLE_DISTANCE, HERDABLE_STARTING_COUNT_FOUR); 5 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC); asks for EMPIRE_WARS_MODE, DEATH_MATCH, INFINITE_RESOURCES
7. OBJECTS_GENERATION: 7 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for INFINITE_RESOURCES
8. OBJECTS_GENERATION: 4 objects (PLACEHOLDER_GENERIC, STONE, HUNTABLE_SMALL_B)
9. OBJECTS_GENERATION: 3 objects (HUNTABLE_SMALL_B, LUREABLE_B)
10. OBJECTS_GENERATION: 8 names (FRESHWATER_COUNT, SALTWATER_COUNT, LUMBER_CAMP_CAA_A, BUILDING_DISTANCE and 4 more); 1 object (RELIC); asks for DEATH_MATCH, MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL and 15 more

---

### 3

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
> 8. LAND_GENERATION: 48 other lands; asks for BR_PUSHEDGES, MAPSIZE_MEDIUM, 8_PLAYER_GAME
> 9. TERRAIN_GENERATION: 4 names (BR_TINYMAP, BR_SMALLMAP, BR_MEDIUMMAP, BR_BIGGERMAP); 39 patches of ground (MEDITERRANEAN_FOREST, DLC_DESERTGRAVEL, DLC_ROCK, DLC_DRYGRASS, DIRT, ROAD2 and 1 more); asks for MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM, 8_PLAYER_GAME and 3 more
> 10. TERRAIN_GENERATION: 1 name (FOR_SPACINGROAD4); 39 patches of ground (DLC_ROCK, DLC_DRYGRASS, DLC_DESERTGRAVEL, ROAD, GRASS); asks for MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM, FOR_SPACINGROAD4
> 11. ELEVATION_GENERATION and OBJECTS_GENERATION: 18 names (ALARIC_THE_GOTH, STRANGETRADE, STRANGETORCH, NOVASOCHA and 11 more); hills; 26 objects (ATTILA_THE_HUN, ALARIC_THE_GOTH, KING, BLANKOBJECT, CASTLE, STRANGETRADE and 9 more); asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 2 more
> 12. OBJECTS_GENERATION: 32 objects (OLIVE_TREE, GUARD_TOWER, STRANGETRADE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS and 4 more)
> 13. OBJECTS_GENERATION: 30 objects (CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER, STRANGETRADE, MAP_REVEALER, STRANGETORCH and 4 more)
> 14. OBJECTS_GENERATION: 29 objects (SKELETON, GOODSIES, BROKENCARTIE, CYPRESS_TREE, OLIVE_TREE, GUARD_TOWER and 4 more); asks for ACTIVATE_TRADE_SMALL
> 15. OBJECTS_GENERATION: 21 objects (MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, GOODSIES, BROKENCARTIE and 4 more)
> 16. OBJECTS_GENERATION: 27 objects (STRANGETRADE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS, SKELETON, GOODSIES and 4 more); asks for ACTIVATE_TRADE_MEDIUM
> 17. OBJECTS_GENERATION: 5 names
> 18. OBJECTS_GENERATION: 31 objects
> 19. OBJECTS_GENERATION: 31 objects
> 20. OBJECTS_GENERATION: 23 objects
> 21. OBJECTS_GENERATION: 29 objects
> 22. OBJECTS_GENERATION: 19 objects
> 23. OBJECTS_GENERATION: 28 objects
> 24. OBJECTS_GENERATION: 8 names
> 25. OBJECTS_GENERATION: 38 objects
> 26. OBJECTS_GENERATION: 42 objects
>
> The script has 71,381 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: GOODSIES = 1321, BROKENCARTIE = 858, STRANGETORCH = 1377, STRANGETRADE = 1647, ACTIVATE_TRADE_MEDIUM, ACTIVATE_TRADE_SMALL, BLANKOBJECT = 647, PEKNASOCHA = 1279, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, NOVASOCHA = 1279, ALARIC_THE_GOTH = 223, BR_HIGHERELEVATION, FOR_SPACINGROAD4, BR_BIGGERMAP, BR_MEDIUMMAP, BR_SMALLMAP, BR_TINYMAP, TEREN_D = 25, TEREN_C = 6, TEREN_B = 25, TEREN_A = 6, and 16 more.
>
> Actor areas that are taken: 1795 (BLANKOBJECT), 1796 (BLANKOBJECT), 10 (CASTLE), 20 (STRANGETRADE), 22 (MAP_REVEALER), 21 (STRANGETORCH), 23 (MAP_REVEALER), 30 (STRANGETRADE), 32 (MAP_REVEALER), 31 (STRANGETORCH), 33 (MAP_REVEALER).
>
> The last lines:
> ```rms
>   temp_min_distance_group_placement 6
>   min_distance_group_placement 1
>   terrain_to_place_on DIRT
> }
>
> create_object SKELETON
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 32
>   temp_min_distance_group_placement 2
>   min_distance_group_placement 1
> }
>
> create_object GOODSIES
> {
>   number_of_objects 2
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 33
>   terrain_to_place_on DIRT
>   temp_min_distance_group_placement 4
> }
>
> create_object BROKENCARTIE
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 33
>   terrain_to_place_on DIRT
> }
>
> create_object CYPRESS_TREE
> {
>   number_of_objects 1
>   number_of_groups 3
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 33
>   avoid_actor_area 30
>   temp_min_distance_group_placement 3
>   min_distance_group_placement 1
> }
> ```
>
> Write chapter 12 of 26, and only that: OBJECTS_GENERATION: 32 objects (OLIVE_TREE, GUARD_TOWER, STRANGETRADE, MAP_REVEALER, STRANGETORCH, ROMAN_RUINS and 4 more)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,541 characters, whole in the lesson itself.]*

---

### 4

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Dunesprings, in the African manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 5 names
> 2. before the first section: 65 names
> 3. before the first section: 142 names
> 4. before the first section: 144 names
> 5. before the first section: 230 names
> 6. before the first section: 165 names
> 7. before the first section: 250 names
> 8. before the first section: 302 names
> 9. PLAYER_SETUP: 12 names
> 10. PLAYER_SETUP: 17 names
> 11. LAND_GENERATION: 7 other lands
> 12. ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players
> 13. TERRAIN_GENERATION: 31 patches of ground
> 14. TERRAIN_GENERATION: 59 patches of ground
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
> 25. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
> 26. OBJECTS_GENERATION: 6 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF)
> 27. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
> 28. OBJECTS_GENERATION: 8 names (LM_C, LF_C, LM_D, LF_D and 4 more); 19 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 8 more
> 29. OBJECTS_GENERATION: 1 name (AESTHETICS); 15 objects (BIRD_A, BIRD_B, PH_LAND_ON, PH_WATER_ON, MOUNTAIN_GRASS_A, MOUNTAIN_GRASS_B and 1 more); asks for AESTHETICS
> 30. OBJECTS_GENERATION: 2 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
> 31. OBJECTS_GENERATION: 1 object (RELIC); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME and 10 more
>
> The script has 180,291 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `if EXTRA_STUFF`.
>
> Names that exist: PH_WATER_ON = 604, PH_LAND_ON = 601, PLANT_SHRUB_DRY = 1363, PLANT_SHRUB_GREEN = 1362, PLANT_FLOWERS = 1366, PLANT_DEAD = 1365, PLANT_BUSH_DRY = 1361, PLANT_BUSH_GREEN = 1360, PLANT = 818, SEA_ROCK_B = 396, SEA_ROCK_A = 389, MOUNTAIN_GRASS_C = 1041, MOUNTAIN_GRASS_B = 311, MOUNTAIN_GRASS_A = 310, TREE_REEDS = 1350, BIRD_B = 1056, BIRD_A = 96, OUTSIDE_TERRAIN = 14, SECOND_TRANSITION = 11, FIRST_TRANSITION = 3, BASE_TERRAIN = 0, LF_F, LM_F, LF_E, and 829 more.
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
> Write chapter 29 of 31, and only that: OBJECTS_GENERATION: 1 name (AESTHETICS); 15 objects (BIRD_A, BIRD_B, PH_LAND_ON, PH_WATER_ON, MOUNTAIN_GRASS_A, MOUNTAIN_GRASS_B and 1 more); asks for AESTHETICS
> Close every block that you open.

**Vitruvius:** > *[Map of 5,664 characters, whole in the lesson itself.]*

---

### 5

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Arena: grass2, grass and grass3, with forage, pinetree and oaktree.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION and OBJECTS_GENERATION: 2 names (ASIAN_MAP, ALPINE_MAP); the lands of the players; 1 other land; 12 patches of ground (BAMBOO, PINE_FOREST, FOREST, GRASS3, DIRT, DIRT3 and 1 more); asks for ALPINE_MAP, ASIAN_MAP
> 2. OBJECTS_GENERATION: 30 objects (TOWN_CENTER, VILLAGER, SCOUT, RELIC, WALL, KING and 11 more); asks for ASIAN_MAP, ALPINE_MAP, REGICIDE, TROPICAL_MAP and 5 more
> 3. OBJECTS_GENERATION: 30 objects (GOLD, STONE, PALMTREE, PINETREE, BAMBOO_TREE, OAKTREE and 6 more); asks for MEDIUM_MAP, LARGE_MAP, HUGE_MAP, GIGANTIC_MAP and 7 more
> 4. CONNECTION_GENERATION: roads
>
> Write chapter 1 of 4, and only that: PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION and OBJECTS_GENERATION: 2 names (ASIAN_MAP, ALPINE_MAP); the lands of the players; 1 other land; 12 patches of ground (BAMBOO, PINE_FOREST, FOREST, GRASS3, DIRT, DIRT3 and 1 more); asks for ALPINE_MAP, ASIAN_MAP
> Close every block that you open.

**Vitruvius:** > *[Map of 4,322 characters, whole in the lesson itself.]*

---

### 6

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Hollow Woodlands, in the African manner, with wall and monastery. It should also work as Empire Wars.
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
> 10. PLAYER_SETUP: 18 names
> 11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: the lands of the players
> 12. OBJECTS_GENERATION: remarks and small settings
> 13. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 14. OBJECTS_GENERATION: 27 objects (PH_GENERIC_OFF, VILLAGER_BLOCKER); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 7 more
> 15. OBJECTS_GENERATION: 48 objects (PH_GENERIC_OFF)
> 16. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 17 objects (PH_GENERIC_ON, PH_GENERIC_OFF, ESCALATION_REVEALER, PH_COMPOSITE_OFF, PH_COMPOSITE_ON, WALL); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS_MODE, ESCALATION_MODE and 16 more
> 17. OBJECTS_GENERATION: 17 objects (PH_COMPOSITE_ON, MONASTERY, PH_COMPOSITE_OFF, S_STRAGGLER, PH_GENERIC_OFF, SHRUB and 1 more); asks for CAPTURE_THE_RELIC, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START and 4 more
> 18. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
> 19. OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
> 20. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 14 more
> 21. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 11 objects (PREDATOR_A, O_STRAGGLER, RELIC, SHRUB, UNGULATE_B, NERITIC_A and 2 more); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS_MODE, LEGACY_RELICS and 8 more
> 22. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 22 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, FARM, MILL, VILLAGER); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 12 more
> 23. OBJECTS_GENERATION: 11 objects
> 24. OBJECTS_GENERATION: 6 objects
> 25. OBJECTS_GENERATION: 4 names
> 26. OBJECTS_GENERATION: 9 names
> 27. OBJECTS_GENERATION: 2 objects
> 28. OBJECTS_GENERATION: 1 object
>
> The script has 108,953 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `the else of NOMAD_START`, then `the else of INFINITE_RESOURCES`.
>
> Names that exist: PH_GENERIC_OFF = 649, EMPIRE_WARS_MODE, FLAG_A = 600, TOWN_HERDABLE, VILLAGER_BLOCKER = 623, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, ESCALATION_REVEALER = 1775, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, and 812 more.
>
> Actor areas that are taken: 2 (PH_COMPOSITE_OFF), 5200 (PH_GENERIC_OFF), 5210 (PH_GENERIC_OFF), 3 (PH_COMPOSITE_OFF), 4 (WALL), 200 (PH_COMPOSITE_OFF), 210 (PH_COMPOSITE_OFF), 300 (PH_COMPOSITE_OFF), 10 (S_STRAGGLER), 11 (S_STRAGGLER), 5000 (PH_GENERIC_OFF), 70 (SHRUB), 702 (PH_GENERIC_OFF), 700 (PH_GENERIC_OFF), 701 (PH_GENERIC_OFF), 80 (GOLD), 802 (PH_GENERIC_OFF), 800 (PH_GENERIC_OFF), 801 (PH_GENERIC_OFF), 803 (PH_GENERIC_OFF).
>
> The last lines:
> ```rms
> 						actor_area_to_place_in 80
> 					}
>
> 					create_object PH_GENERIC_OFF /* Far Primary Gold Spacer */
> 					{
> 						set_place_for_every_player
> 						set_gaia_object_only
> 						number_of_objects 32
>
> 						actor_area 801
> 						actor_area_radius 20
> 						actor_area_to_place_in 80
> 					}
>
> 					if EMPIRE_WARS_MODE
> 						create_object PH_GENERIC_OFF /* EW Ungulate Container */
> 						{
> 							set_place_for_every_player
> 							set_gaia_object_only
> 							number_of_objects 32
>
> 							actor_area 803
> 							actor_area_radius 4
> 							actor_area_to_place_in 80
> 						}
> 					endif
> 				else
> 					create_object PH_GENERIC_OFF /* RM Far Primary Gold Spacer */
> 					{
> 						set_place_for_every_player
> 						set_gaia_object_only
> 						number_of_objects 1024
> 						temp_min_distance_group_placement 4
>
> 						actor_area 801
> 						actor_area_radius 12
> 						actor_area_to_place_in 80
> 					}
> 				endif
> ```
>
> Write chapter 18 of 28, and only that: OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
> Close every block that you open.

**Vitruvius:** > *[Map of 4,978 characters, whole in the lesson itself.]*

---

### 7

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Bf Rivers Lr: water, med water and deep water, with rock and outlaw.
>
> Write no script yet. Give the table of contents: 6 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 188 names (PLACEHOLDER_TERRAIN, LAND_A, LAND_B, LAND_C and 37 more); asks for DE_AVAILABLE, DLC_TIGER, UP_EXTENSION, DLC_COW and 11 more
2. before the first section: 157 names (BEACH_TYPE, BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE and 6 more); asks for USE_RANDOM_BEACHES, DE_AVAILABLE, DLC_NO_WK, TEMPERATE_ANIMALS and 5 more
3. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 7 names (ROAD_KOTH, ISLAND_25, ISLAND_26, ISLAND_27 and 1 more); 8 changes to the game with `effect_amount`; the lands of the players; 4 other lands; hills; 18 patches of ground (MED_WATER, DEEP_WATER, LAND_A, PLACEHOLDER_TERRAIN, FOREST_A, LAND_B and 5 more); asks for UP_EXTENSION, SUNNY_WEATHER, RAINY_WEATHER, THUNDERSTORM_WEATHER and 21 more
4. CONNECTION_GENERATION and OBJECTS_GENERATION: 4 names (BEACH_ICY, REED_TREE, OUTLAW, MASKING_UNIT); roads; 14 objects (REED_TREE, ROCK, TOWN_CENTER, VILLAGER, SCOUT, KING and 7 more); asks for FIXED_POSITIONS, DE_AVAILABLE, REGICIDE, SPECIAL_CENTER and 6 more
5. OBJECTS_GENERATION: 18 objects (GOLD, STONE, SHEEP_TYPE, DEER_TYPE, BOAR_TYPE, PREDATOR_TYPE and 2 more); asks for DEATH_MATCH, DEFEND_WONDER, DE_AVAILABLE
6. OBJECTS_GENERATION: 14 objects (GOLD, STONE, BERRY_TYPE, STRAGGLER_A, STRAGGLER_B, STRAGGLER_C and 7 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more

---

### 8

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Wade, in the Tropical manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 67 names
> 2. before the first section: 142 names
> 3. before the first section: 144 names
> 4. before the first section: 227 names
> 5. before the first section: 165 names
> 6. before the first section: 250 names
> 7. before the first section: 301 names
> 8. PLAYER_SETUP: 10 names
> 9. PLAYER_SETUP: 18 names
> 10. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players
> 11. TERRAIN_GENERATION: 48 names
> 12. TERRAIN_GENERATION: 53 patches of ground
> 13. TERRAIN_GENERATION: 10 patches of ground
> 14. TERRAIN_GENERATION: 7 patches of ground
> 15. TERRAIN_GENERATION: 54 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
> 16. TERRAIN_GENERATION: 54 patches of ground (SPAWN_TERRAIN, SPAWN_FOREST_PLACEHOLDER, SPAWN_FOREST_VARIATION)
> 17. TERRAIN_GENERATION: 30 patches of ground (SPAWN_TERRAIN, SPAWN_BLEND_A, SPAWN_BLEND_B, SPAWN_BLEND_C, BASE_FOREST, BASE_FOREST_VARIATION and 5 more)
> 18. TERRAIN_GENERATION: 42 patches of ground (SPAWN_TERRAIN); asks for COLLAPSE
> 19. CONNECTION_GENERATION: 37 patches of ground (SPAWN_TERRAIN, ISLAND_BLEND_A, ISLAND_BLEND_B); roads
> 20. OBJECTS_GENERATION: remarks and small settings
> 21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 22. OBJECTS_GENERATION: 24 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 9 more
> 23. OBJECTS_GENERATION: 29 objects (PH_GENERIC_OFF)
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
> The script has 119,512 characters so far and stands in <TERRAIN_GENERATION>. Still open: `if COLLAPSE`.
>
> Names that exist: BEACH = 2, SLOPE_TERRAIN = 76, ISLAND_BLEND_B = 100, ISLAND_BLEND_A = 76, ISLAND_TERRAIN = 9, BASE_TERRAIN = 111, SPAWN_TERRAIN = 83, BEACH_TERRAIN = 109, INVALID_FOREST, VALID_FOREST, EIGHT_GENERATION, SEVEN_GENERATION, SIX_GENERATION, FIVE_GENERATION, FOUR_GENERATION, THREE_GENERATION, TWO_GENERATION, ONE_GENERATION, AVOID_SPAWN, ENABLE_AVOIDANCE, DYNAMIC_SIZE, DOCK_BLOCKER = 1654, LAZY_FEMALE = 851, LAZY_MALE = 1285, and 823 more.
>
> The last lines:
> ```rms
> 		{
> 			base_terrain SLOPE_TERRAIN
> 			land_percent 100
> 			number_of_clumps 512
> 			height_limits 1 1
> 			terrain_mask 2
> 		}
>
> 		create_terrain SPAWN_TERRAIN
> 		{
> 			base_terrain SLOPE_TERRAIN
> 			land_percent 100
> 			number_of_clumps 512
> 			height_limits 1 1
> 			terrain_mask 2
> 		}
>
> 		create_terrain SPAWN_TERRAIN
> 		{
> 			base_terrain SLOPE_TERRAIN
> 			land_percent 100
> 			number_of_clumps 512
> 			height_limits 1 1
> 			terrain_mask 2
> 		}
>
> 		create_terrain SPAWN_TERRAIN
> 		{
> 			base_terrain SLOPE_TERRAIN
> 			land_percent 100
> 			number_of_clumps 512
> 			height_limits 1 1
> 			terrain_mask 2
> 		}
>
> 		create_terrain SPAWN_TERRAIN
> 		{
> 			base_terrain SLOPE_TERRAIN
> 			land_percent 100
> 			number_of_clumps 512
> 			height_limits 1 1
> 			terrain_mask 2
> 		}
>
> 		create_terrain SPAWN_TERRAIN
> 		{
> 			base_terrain SLOPE_TERRAIN
> 			land_percent 100
> 			number_of_clumps 512
> 			height_limits 1 1
> 			terrain_mask 2
> 		}
> ```
>
> Write chapter 19 of 33, and only that: CONNECTION_GENERATION: 37 patches of ground (SPAWN_TERRAIN, ISLAND_BLEND_A, ISLAND_BLEND_B); roads
> Close every block that you open.

**Vitruvius:** > *[Map of 5,891 characters, whole in the lesson itself.]*

---

### 9

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Bf Rivers: water, med water and deep water, with rock and outlaw.
>
> The table of contents:
> 1. before the first section: 187 names (PLACEHOLDER_TERRAIN, LAND_A, LAND_B, LAND_C and 36 more); asks for DE_AVAILABLE, DLC_TIGER, UP_EXTENSION, DLC_COW and 11 more
> 2. before the first section: 157 names (BEACH_TYPE, BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE and 6 more); asks for USE_RANDOM_BEACHES, DE_AVAILABLE, DLC_NO_WK, TEMPERATE_ANIMALS and 5 more
> 3. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 7 names (ROAD_KOTH, ISLAND_25, ISLAND_26, ISLAND_27 and 1 more); 8 changes to the game with `effect_amount`; the lands of the players; 4 other lands; hills; 18 patches of ground (MED_WATER, DEEP_WATER, LAND_A, PLACEHOLDER_TERRAIN, FOREST_A, LAND_B and 5 more); asks for UP_EXTENSION, SUNNY_WEATHER, RAINY_WEATHER, THUNDERSTORM_WEATHER and 21 more
> 4. CONNECTION_GENERATION and OBJECTS_GENERATION: 4 names (BEACH_ICY, REED_TREE, OUTLAW, MASKING_UNIT); roads; 14 objects (REED_TREE, ROCK, TOWN_CENTER, VILLAGER, SCOUT, KING and 7 more); asks for FIXED_POSITIONS, DE_AVAILABLE, REGICIDE, SPECIAL_CENTER and 6 more
> 5. OBJECTS_GENERATION: 18 objects (GOLD, STONE, SHEEP_TYPE, DEER_TYPE, BOAR_TYPE, PREDATOR_TYPE and 2 more); asks for DEATH_MATCH, DEFEND_WONDER, DE_AVAILABLE
> 6. OBJECTS_GENERATION: 14 objects (GOLD, STONE, BERRY_TYPE, STRAGGLER_A, STRAGGLER_B, STRAGGLER_C and 7 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
>
> The script has 34,734 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: PREDATOR_TYPE = 126, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_TYPE = 594, STRAGGLER_B = 349, STRAGGLER_A = 351, LAND_A = 14, MASKING_UNIT = 127, OUTLAW = 158, REED_TREE = 1350, BEACH_ICY = 37, ROAD_KOTH = 40, SPECIAL_CENTER, ISLAND_27, ISLAND_26, ISLAND_25, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, BERRY_TYPE = 59, SAVANNAH_ANIMALS, ASIAN_JUNGLE, TEMPERATE_JUNGLE, and 34 more.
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

### 10

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Desert Oases: desert, dirt3 and jungle, with wolf, orangebush and goat. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 3 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: 21 names (OASIS_3, OASIS_4, OASIS_5, OASIS_6 and 2 more); the lands of the players; 7 other lands; hills; 14 patches of ground (GRASS2, JUNGLE, WATER, GRASS, PALM_DESERT, DIRT and 5 more); roads; asks for SMALL_MAP, MEDIUM_MAP, LARGE_MAP, HUGE_MAP and 9 more
2. OBJECTS_GENERATION: 1 name (REED_TREE); 23 objects (REED_TREE, TOWN_CENTER, VILLAGER, SCOUT, KING, DLC_ORANGEBUSH and 12 more); asks for REGICIDE, EMPIRE_WARS, TINY_MAP, SMALL_MAP and 3 more
3. OBJECTS_GENERATION: 16 objects (STONE, GOLD, DLC_ACACIATREE, DLC_DEADTREE, DLC_ORANGEBUSH, DLC_GOAT and 9 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more

---

### 11

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Greenland: shallow, snow light and snow, with wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 36 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 3 names (THEME_COLD, COLLAPSE, NOMAD_UNIT)
2. before the first section: 24 names (S_STRAGGLER, O_STRAGGLER, LUMBERJACK_TERRAIN, BEACH_TERRAIN and 20 more); asks for OVERWRITES, MAP_CONSTANTS
3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
7. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
12. LAND_GENERATION: 2 names (FARCICAL_ISLANDS, CONFINE_ISLANDS); the lands of the players; 19 other lands; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LUDIKRIS_MAP and 5 more
13. ELEVATION_GENERATION: hills; asks for 2_PLAYER_GAME, 3_PLAYER_GAME, 4_PLAYER_GAME, 5_PLAYER_GAME and 3 more
14. TERRAIN_GENERATION: 48 names (DYNAMIC_SIZE, ENABLE_AVOIDANCE, AVOID_SPAWN, ONE_GENERATION and 9 more); 21 patches of ground (BASE_TERRAIN, WATER_A, WATER_B, WATER_C, ISLAND_TERRAIN, ISLAND_POND and 6 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 31 more
15. TERRAIN_GENERATION: 34 patches of ground (REPLACE_G, REPLACE_H, ORIGIN_PLACEHOLDER); asks for SEVEN_GENERATION, SPECIFIC_HEIGHT, FLAT_ONLY, EIGHT_GENERATION
16. TERRAIN_GENERATION: 32 patches of ground (PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
17. TERRAIN_GENERATION: 9 patches of ground (SPAWN_FOREST); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 9 more
18. TERRAIN_GENERATION: 54 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
19. TERRAIN_GENERATION: 55 patches of ground (SPAWN_TERRAIN, SPAWN_BLEND_A, SPAWN_BLEND_B, SPAWN_BLEND_C)
20. TERRAIN_GENERATION: 43 patches of ground (SNOW_LIGHT, SNOW, SPAWN_TERRAIN); asks for COLLAPSE
21. CONNECTION_GENERATION: 40 patches of ground (SPAWN_TERRAIN, SNOW_LIGHT, SNOW); roads
22. OBJECTS_GENERATION: remarks and small settings
23. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
24. OBJECTS_GENERATION: 22 objects (PH_GENERIC_OFF, PH_LAND_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 9 more
25. OBJECTS_GENERATION: 29 objects (PH_GENERIC_OFF)
26. OBJECTS_GENERATION: 28 objects (PH_GENERIC_OFF, EW_REVEALER, PH_GENERIC_ON); asks for EW_DARK, CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS and 3 more
27. OBJECTS_GENERATION: 15 objects (PH_GENERIC_ON, PH_GENERIC_OFF, WALL, CORNER_PIECE, MONASTERY, S_STRAGGLER); asks for CENTRALISE_OBJECT, EMPIRE_WARS, REGICIDE, NOMAD_START and 11 more
28. OBJECTS_GENERATION: 18 objects (PH_GENERIC_OFF, GOLD, STONE); asks for INFINITE_RESOURCES, CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL
29. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL, SMALL_MAP and 1 more
30. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 7 more
31. OBJECTS_GENERATION: 2 names (MIDDLE_PLACEHOLDER, EXTRA_STUFF); 7 objects (O_STRAGGLER, RELIC, PH_GENERIC_ON, MIDDLE_PLACEHOLDER, NERITIC_A); asks for DEATH_MATCH, LEGACY_RELICS, TINY_MAP, SMALL_MAP and 7 more
32. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
33. OBJECTS_GENERATION: 12 objects (FARM, PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON); asks for EW_FEUDAL, ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN and 1 more
34. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
35. OBJECTS_GENERATION: 1 name (AESTHETICS); 8 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for AESTHETICS
36. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME, 3_PLAYER_GAME and 11 more

---

### 12

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Nomad: water shallow, water deep and water medium. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 8 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 214 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, STRAGGLER_COASTAL and 37 more); asks for ANTIQUITY_MODE, THEME_SELECTION, OVERWRITES, MAP_CONSTANTS and 11 more
2. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 40 names (CONFINED_INCREASE, WATER_DEFAULT, MIDDLE_POND, GENERATE_LAND_1 and 7 more); 3 changes to the game with `effect_amount`; the lands of the players; 10 other lands; hills; asks for NEOTROPICAL_DESERT, PALAEARCTIC_MIDDLE_EAST_DESERT, PALAEARCTIC_ASIA_TEMPERATE, CONFINED_SETUP and 19 more
3. TERRAIN_GENERATION: 2 names (COLD_THEME); 65 patches of ground (PLACEHOLDER_TERRAIN_A, BEACH_TERRAIN, WATER_SHALLOW, PLACEHOLDER_TERRAIN, WATER_MEDIUM, WATER_DEEP and 14 more); asks for ANTARCTIC_TUNDRA, COLLAPSE, EMPIRE_WARS_MODE, NEARCTIC_TEMPERATE and 3 more
4. OBJECTS_GENERATION: remarks and small settings
5. OBJECTS_GENERATION: 19 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, FORAGE_BUSH_NEUTRAL_SIZE and 9 more); 5 objects (PLACEHOLDER_GENERIC, FORAGE_BUSH, GOLD); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 2 more
6. OBJECTS_GENERATION: 4 objects (PLACEHOLDER_GENERIC, STONE, HERDABLE_SMALL_B)
7. OBJECTS_GENERATION: 6 objects (HERDABLE_B, HUNTABLE_SMALL_B, HUNTABLE_B, LUREABLE_B); asks for HERDABLE_GAME
8. OBJECTS_GENERATION: 11 names (FRESHWATER_COUNT, SALTWATER_SPACING, SALTWATER_PLACEMENT_ID, STRAGGLER_GROUPS and 6 more); 10 objects (PLACEHOLDER_WATER_TILE, STRAGGLER_COASTAL, SEA_ROCKS_A, SEA_ROCKS_B, AESTHETIC_A, AESTHETIC_B); asks for DEATH_MATCH, EXTRA_STUFF, EMPIRE_WARS_MODE, ESCALATION_MODE and 4 more

---

### 13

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
> 25. LAND_GENERATION: 10 other lands (part 3)
> 26. LAND_GENERATION: 5 other lands (part 3)
> 27. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_A
> 28. LAND_GENERATION: 10 other lands (part 4)
> 29. LAND_GENERATION: 10 other lands (part 5)
> 30. LAND_GENERATION: 10 other lands (part 6)
> 31. LAND_GENERATION: 10 other lands (part 7)
> 32. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_B
> 33. LAND_GENERATION: 10 other lands (part 8)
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
> The script has 166,944 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_A`.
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
> 			land_position rnd(48,49) 37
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
> 			land_position rnd(48,49) 39
> 			land_id 500
> 		}
> ```
>
> Write chapter 29 of 78, and only that: LAND_GENERATION: 10 other lands (part 5)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,528 characters, whole in the lesson itself.]*

---

### 14

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Black Forest: water shallow. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 7 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP and LAND_GENERATION: 154 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 37 more); the lands of the players; 1 other land; asks for OVERWRITES, MAP_CONSTANTS, AFROTROPICAL_TROPICAL, NEOTROPICAL_TROPICAL and 7 more
2. ELEVATION_GENERATION and CLIFF_GENERATION: hills
3. TERRAIN_GENERATION: 41 names (POND_INNER_DISTANCE, POND_TILES, POND_CLUMPS, POND_SPACING and 9 more); 38 patches of ground (PLACEHOLDER_TERRAIN_A, PLACEHOLDER_TERRAIN_B, WATER_SHALLOW, EDGE_TERRAIN); asks for POND_GENERATION, 1_PLAYER_GAME, 2_PLAYER_GAME, 3_PLAYER_GAME and 7 more
4. TERRAIN_GENERATION: 38 patches of ground (PLACEHOLDER_TERRAIN_A, PLACEHOLDER_TERRAIN_B, WATER_SHALLOW, EDGE_TERRAIN); asks for THREE_GENERATION, FOUR_GENERATION
5. TERRAIN_GENERATION: 38 patches of ground (PLACEHOLDER_TERRAIN_A, PLACEHOLDER_TERRAIN_B, WATER_SHALLOW, EDGE_TERRAIN); asks for FIVE_GENERATION, SIX_GENERATION
6. TERRAIN_GENERATION: 72 patches of ground (PLACEHOLDER_TERRAIN_A, PLACEHOLDER_TERRAIN_B, WATER_SHALLOW, EDGE_TERRAIN, SPAWN_TERRAIN, BASE_FOREST_VARIATION_A and 4 more); asks for SEVEN_GENERATION, EIGHT_GENERATION
7. CONNECTION_GENERATION and OBJECTS_GENERATION: 57 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, GOLD_SECONDARY_DISTANCE and 49 more); roads; 8 objects (GOLD, STONE, NERITIC_A, FALLEN_TREE, FOREST_DECORATION); asks for KING_OT_HILL, TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START and 8 more

---

### 15

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Bf Rivers: water, med water and deep water, with rock and outlaw.
>
> Write no script yet. Give the table of contents: 6 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 187 names (PLACEHOLDER_TERRAIN, LAND_A, LAND_B, LAND_C and 36 more); asks for DE_AVAILABLE, DLC_TIGER, UP_EXTENSION, DLC_COW and 11 more
2. before the first section: 157 names (BEACH_TYPE, BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE and 6 more); asks for USE_RANDOM_BEACHES, DE_AVAILABLE, DLC_NO_WK, TEMPERATE_ANIMALS and 5 more
3. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: 7 names (ROAD_KOTH, ISLAND_25, ISLAND_26, ISLAND_27 and 1 more); 8 changes to the game with `effect_amount`; the lands of the players; 4 other lands; hills; 18 patches of ground (MED_WATER, DEEP_WATER, LAND_A, PLACEHOLDER_TERRAIN, FOREST_A, LAND_B and 5 more); asks for UP_EXTENSION, SUNNY_WEATHER, RAINY_WEATHER, THUNDERSTORM_WEATHER and 21 more
4. CONNECTION_GENERATION and OBJECTS_GENERATION: 4 names (BEACH_ICY, REED_TREE, OUTLAW, MASKING_UNIT); roads; 14 objects (REED_TREE, ROCK, TOWN_CENTER, VILLAGER, SCOUT, KING and 7 more); asks for FIXED_POSITIONS, DE_AVAILABLE, REGICIDE, SPECIAL_CENTER and 6 more
5. OBJECTS_GENERATION: 18 objects (GOLD, STONE, SHEEP_TYPE, DEER_TYPE, BOAR_TYPE, PREDATOR_TYPE and 2 more); asks for DEATH_MATCH, DEFEND_WONDER, DE_AVAILABLE
6. OBJECTS_GENERATION: 14 objects (GOLD, STONE, BERRY_TYPE, STRAGGLER_A, STRAGGLER_B, STRAGGLER_C and 7 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more

---

### 16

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
> 13. ELEVATION_GENERATION: hills
> 14. TERRAIN_GENERATION: 48 names
> 15. TERRAIN_GENERATION: 34 patches of ground
> 16. TERRAIN_GENERATION: 32 patches of ground
> 17. TERRAIN_GENERATION: 9 patches of ground
> 18. TERRAIN_GENERATION: 54 patches of ground
> 19. TERRAIN_GENERATION: 55 patches of ground
> 20. TERRAIN_GENERATION: 43 patches of ground
> 21. CONNECTION_GENERATION: 40 patches of ground
> 22. OBJECTS_GENERATION: remarks and small settings
> 23. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 24. OBJECTS_GENERATION: 22 objects
> 25. OBJECTS_GENERATION: 29 objects
> 26. OBJECTS_GENERATION: 28 objects
> 27. OBJECTS_GENERATION: 15 objects
> 28. OBJECTS_GENERATION: 18 objects
> 29. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL, SMALL_MAP and 1 more
> 30. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 7 more
> 31. OBJECTS_GENERATION: 2 names (MIDDLE_PLACEHOLDER, EXTRA_STUFF); 7 objects (O_STRAGGLER, RELIC, PH_GENERIC_ON, MIDDLE_PLACEHOLDER, NERITIC_A); asks for DEATH_MATCH, LEGACY_RELICS, TINY_MAP, SMALL_MAP and 7 more
> 32. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
> 33. OBJECTS_GENERATION: 12 objects (FARM, PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON); asks for EW_FEUDAL, ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN and 1 more
> 34. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
> 35. OBJECTS_GENERATION: 1 name (AESTHETICS); 8 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for AESTHETICS
> 36. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME, 3_PLAYER_GAME and 11 more
>
> The script has 185,385 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `if EXTRA_STUFF`, then `if EMPIRE_WARS`.
>
> Names that exist: PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, EW_FEUDAL, FARM = 50, MILL = 68, DOCK = 45, FISHING_SHIP = 13, VILLAGER = 83, WATER_B = 23, WATER_A = 1, ISLAND_TERRAIN = 73, ENABLE_FISHERMEN, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, and 827 more.
>
> Actor areas that are taken: 821 (PH_GENERIC_OFF), 110 (GOLD), 120 (STONE), 5100 (PH_GENERIC_OFF), 5101 (PH_GENERIC_OFF), 5102 (PH_GENERIC_OFF), 5103 (PH_GENERIC_OFF), 2000 (PH_GENERIC_OFF), 20 (HERDABLE_A), 2020 (HERDABLE_A), 21 (HERDABLE_A), 3000 (PH_GENERIC_OFF), 30 (LUREABLE_A), 60 (O_STRAGGLER), 100 (RELIC), 402 (PH_GENERIC_ON), 400 (NERITIC_A), 401 (NERITIC_A), 1000 (PH_GENERIC_OFF), 1300 (HOUSE).
>
> The last lines:
> ```rms
> 						max_distance_to_other_zones 4
> 						avoid_forest_zone 2
> 						avoid_cliff_zone 2
>
> 						actor_area 1300
> 						actor_area_radius 4
>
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
> 						avoid_actor_area 1200 /* Lumber Camp Divider */
> 						avoid_actor_area 6007 /* Minimum Player Distance */
>
> 						if RESTRICTED_SPAWN
> 							second_object HOUSE
> 						endif
> 					}
> 				endif
> ```
>
> Write chapter 33 of 36, and only that: OBJECTS_GENERATION: 12 objects (FARM, PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON); asks for EW_FEUDAL, ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN and 1 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,211 characters, whole in the lesson itself.]*

---

### 17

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
> 9. LAND_GENERATION: 70 other lands
> 10. LAND_GENERATION: 69 other lands
> 11. LAND_GENERATION: 69 other lands
> 12. LAND_GENERATION: 69 other lands
> 13. LAND_GENERATION: 69 other lands
> 14. LAND_GENERATION: 69 other lands
> 15. LAND_GENERATION: 69 other lands (part 6)
> 16. LAND_GENERATION: 69 other lands (part 7)
> 17. LAND_GENERATION: 69 other lands (part 8)
> 18. LAND_GENERATION: 69 other lands (part 9)
> 19. LAND_GENERATION: 70 other lands (part 8)
> 20. LAND_GENERATION: 70 other lands (part 9)
> 21. LAND_GENERATION: 70 other lands (part 10)
> 22. LAND_GENERATION: 69 other lands (part 10)
> 23. LAND_GENERATION: 69 other lands (part 11)
> 24. ELEVATION_GENERATION: 49 other lands
> 25. TERRAIN_GENERATION: 62 patches of ground
> 26. TERRAIN_GENERATION: 56 patches of ground
> 27. CONNECTION_GENERATION and OBJECTS_GENERATION: 1 name
> 28. OBJECTS_GENERATION: 37 objects
> 29. OBJECTS_GENERATION: 5 names
>
> The script has 113,009 characters so far and stands in <LAND_GENERATION>. Still open: `if TRUE`.
>
> Names that exist: EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, BLANKOBJECT = 647, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, ONGRID_PLACEHOLDER = 278, S_STRAGGLER = 1250, HERDABLE_B = 1060, HERDABLE_A = 1245, ROCK2 = 1323, FALCON = 1056, SHEEP_DEAD = 595, BUSH_FOREST = 89, WET_ROCK = 82, WET_GRAVEL = 81, UNDERBURSH = 71, and 5 more.
>
> The last lines:
> ```rms
>   land_position 71 1
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 71 2
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 71 3
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 71 4
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 71 98
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 71 99
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 71 100
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 72 0
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 72 1
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 72 2
>   base_size 1
>   number_of_tiles 0
> }
> ```
>
> Write chapter 19 of 29, and only that: LAND_GENERATION: 70 other lands (part 8)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,509 characters, whole in the lesson itself.]*

---

[Next page](great_v1_02.md)
