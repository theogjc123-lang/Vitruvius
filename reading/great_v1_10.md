# Giant maps, chapter by chapter, page 10 of 30

### 141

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
> 16. LAND_GENERATION: 10 other lands; asks for MEDIUM_MOUNTAIN_B
> 17. LAND_GENERATION: 8 other lands (part 2)
> 18. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_A
> 19. LAND_GENERATION: 10 other lands
> 20. LAND_GENERATION: 5 other lands
> 21. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_B
> 22. LAND_GENERATION: 10 other lands (part 2)
> 23. LAND_GENERATION: 5 other lands (part 2)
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
> The script has 111,361 characters so far and stands in <LAND_GENERATION>. Still open: `if LARGE_MOUNTAIN_A`.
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
> 			land_position rnd(48,52) 34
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
> 			land_position rnd(48,52) 38
> 			land_id 500
> 		}
> ```
>
> Write chapter 19 of 78, and only that: LAND_GENERATION: 10 other lands
> Close every block that you open.

**Vitruvius:** > *[Map of 6,528 characters, whole in the lesson itself.]*

---

### 142

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Accessible Oasis: snow forest, snow and dirt, with forage, sheep and wolf.
>
> The table of contents:
> 1. PLAYER_SETUP: 1 name (SY_ACCESSIBLEOASIS)
> 2. LAND_GENERATION and TERRAIN_GENERATION: 4 names (ACCESS_1, ACCESS_2, DESERT_MAP, FROZEN_MAP); the lands of the players; 18 other lands; 9 patches of ground (DESERT, PALM_DESERT, DIRT3, GRASS_SNOW, DIRT_SNOW, SNOW_FOREST); asks for SY_ACCESSIBLEOASIS, ACCESS_1, DESERT_MAP, TINY_MAP and 2 more
> 3. LAND_GENERATION and TERRAIN_GENERATION and OBJECTS_GENERATION: 3 names (CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH); the lands of the players; 11 other lands; 11 patches of ground (PALM_DESERT, DESERT, DIRT3, GRASS_SNOW, DIRT_SNOW, SNOW_FOREST); 24 objects (TOWN_CENTER, VILLAGER, SCOUT, KING, FISHING_SHIP, TRANSPORT_SHIP and 8 more); asks for FROZEN_MAP, TINY_MAP, SY_PILGRIMS, SY_BEDOUINS and 7 more
> 4. OBJECTS_GENERATION: 22 objects (SHEEP, DEER, BOAR, GOLD, STONE, FORAGE); asks for SY_ACCESSIBLEOASIS, DESERT_MAP, TINY_MAP, SMALL_MAP and 4 more
> 5. OBJECTS_GENERATION: 24 objects (STONE, FORAGE, WOLF, PALM_FOREST_TREE, SHEEP, DEER and 2 more); asks for HUGE_MAP, GIGANTIC_MAP, LARGE_MAP, ACCESS_2 and 3 more
> 6. CONNECTION_GENERATION and ELEVATION_GENERATION: 8 names (STORMY_DOG, RELICCOOL, RELICFEW, RELICBAD and 4 more); hills; roads; 23 objects (GOLD, STONE, FORAGE, WOLF, SNOWPINETREE, RELIC and 3 more); asks for MEDIUM_MAP, LARGE_MAP, HUGE_MAP, GIGANTIC_MAP and 15 more
>
> The script has 543 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: SY_ACCESSIBLEOASIS.
>
> The last lines:
> ```rms
> /* SY_MAP_PACK 2014 made by HJ. Version 1.0, 25 maps */
> /* To be used in SY_Nations_Cup 2014 and for community after the event. */
>
> /* Code might look messy some places. I'm not gonna range everything alphabetically. */
> /* I'm happy with how it looks right now. */
>
> /* Big thanks to The_Prophet and MadCADer for helping me out! */
>
> /* ************************************ */
> <PLAYER_SETUP>
>   random_placement
>
> /* ****************************************************** */
>
> start_random
> 	percent_chance 100 #define SY_ACCESSIBLEOASIS
> end_random
> ```
>
> Write chapter 2 of 6, and only that: LAND_GENERATION and TERRAIN_GENERATION: 4 names (ACCESS_1, ACCESS_2, DESERT_MAP, FROZEN_MAP); the lands of the players; 18 other lands; 9 patches of ground (DESERT, PALM_DESERT, DIRT3, GRASS_SNOW, DIRT_SNOW, SNOW_FOREST); asks for SY_ACCESSIBLEOASIS, ACCESS_1, DESERT_MAP, TINY_MAP and 2 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,431 characters, whole in the lesson itself.]*

---

### 143

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Lake Nomad: shallow, water and deep water, with transport ship and fishing ship.
>
> The table of contents:
> 1. before the first section: 10 names (DLC, DLC_NO_WK, WOLOLOKINGDOMS, HD_EDITION_DLC and 4 more); asks for DE_AVAILABLE, DLC_TIGER, UP_EXTENSION, DLC_COW and 1 more
> 2. before the first section: 183 names (PRIMARY_LAND_TYPE, SECONDARY_LAND_TYPE, TERTIARY_LAND_TYPE, QUATERNARY_LAND_TYPE and 25 more); asks for TEMPERATE_BIOME, WOLOLOKINGDOMS, DE_AVAILABLE, HIGHLAND_BIOME and 8 more
> 3. before the first section: 104 names (BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE, DEER_TYPE and 6 more); asks for TEMPERATE_ANIMALS, DLC, DE_AVAILABLE, SNOW_ANIMALS and 2 more
> 4. PLAYER_SETUP: 82 names (FISH_TYPE, SECONDARY_FISH_TYPE, SHORE_FISH_TYPE, DEEP_FISH_TYPE and 10 more); asks for DLC, DE_AVAILABLE, TROPICAL_ANIMALS, SAVANNAH_ANIMALS and 6 more
> 5. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: 1 name (BEACH_ICY); the lands of the players; 13 other lands; 16 patches of ground (ISLAND_LAND_TYPE, PRIMARY_FOREST_TYPE, SECONDARY_LAND_TYPE, SECONDARY_FOREST_TYPE, TERTIARY_FOREST_TYPE, TERTIARY_LAND_TYPE and 5 more); roads; asks for SINGLE_PLAYER_VERSION, SNOWY_BIOME, SAVANNAH_BIOME, JUNGLE_BIOME and 1 more
> 6. OBJECTS_GENERATION: 28 objects (KING, VILLAGER, TRANSPORT_SHIP, FISHING_SHIP, RELIC, BERRY_TYPE and 13 more); asks for REGICIDE, SINGLE_PLAYER_VERSION, TINY_MAP, SMALL_MAP and 3 more
>
> The script has 24,312 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: AUTUMN_BIOME, TERTIARY_FOREST_TYPE = 10, SECONDARY_FOREST_TYPE = 10, PRIMARY_FOREST_TYPE = 13, ISLAND_LAND_TYPE = 0, QUATERNARY_LAND_TYPE = 9, TERTIARY_LAND_TYPE = 6, SECONDARY_LAND_TYPE = 3, PRIMARY_LAND_TYPE = 14, SAVANNAH_BIOME, JUNGLE_BIOME, SNOWY_BIOME, DEEP_FISH_TYPE = 451, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_IS_COW, SHEEP_TYPE = 594, BERRY_TYPE = 59, SAVANNAH_ANIMALS, TROPICAL_ANIMALS, and 23 more.
>
> The last lines:
> ```rms
> <PLAYER_SETUP>
>
> random_placement
> nomad_resources
> ai_info_map_type CUSTOM 1 0 0
> behavior_version 1
>
> start_random
> 	percent_chance 75	#define SUNNY_WEATHER
> 	percent_chance 10	#define RAINY_WEATHER
> 	percent_chance 10	#define THUNDERSTORM_WEATHER
> 	percent_chance 5	#define SNOWY_WEATHER
> end_random
>
> if UP_EXTENSION
> 	if SUNNY_WEATHER		weather_type 0 0 0 0
> 	elseif RAINY_WEATHER
> 		start_random
> 			percent_chance 50	weather_type 2 0 0 1
> 			percent_chance 50	weather_type -2 0 0 -1
> 		end_random
> 	elseif THUNDERSTORM_WEATHER
> 		start_random
> 			percent_chance 50	weather_type -3 0 0 -1
> 			percent_chance 50	weather_type 3 0 0 1
> 		end_random
> 	elseif SNOWY_WEATHER
> 		start_random
> 			percent_chance 50	weather_type 4 0 0 1
> 			percent_chance 50	weather_type -4 0 0 -1
> 		end_random
> 	else	weather_type 0 0 0 0	/* fall-back here */
> 	endif
> endif
> ```
>
> Write chapter 5 of 6, and only that: LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: 1 name (BEACH_ICY); the lands of the players; 13 other lands; 16 patches of ground (ISLAND_LAND_TYPE, PRIMARY_FOREST_TYPE, SECONDARY_LAND_TYPE, SECONDARY_FOREST_TYPE, TERTIARY_FOREST_TYPE, TERTIARY_LAND_TYPE and 5 more); roads; asks for SINGLE_PLAYER_VERSION, SNOWY_BIOME, SAVANNAH_BIOME, JUNGLE_BIOME and 1 more
> Close every block that you open.

**Vitruvius:** > *[Map of 8,253 characters, whole in the lesson itself.]*

---

### 144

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
> 8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
> 11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
> 12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: the lands of the players; 2 other lands; hills; 25 patches of ground (SNOW, HILL_TERRAIN, SNOW_STRONG, SNOW_LIGHT, BASE_FOREST, HILL_FOREST and 6 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 11 more
> 13. CONNECTION_GENERATION: roads
> 14. OBJECTS_GENERATION: remarks and small settings
> 15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 16. OBJECTS_GENERATION: 24 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 9 more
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
> The script has 69,964 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: SNOW_STRONG = 74, SNOW_LIGHT = 73, ROCK_TERRAIN = 40, SNOW = 32, LAVA_TERRAIN = 76, HILL_BLEND = 9, HILL_FOREST = 21, HILL_TERRAIN = 0, BASE_BLEND_C = 3, BASE_BLEND_B = 100, BASE_BLEND_A = 5, BASE_TERRAIN = 12, BASE_FOREST = 19, SPAWN_TERRAIN = 12, THEME_COLD, CORNER_PIECE = 1093, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, and 801 more.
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
> Write chapter 12 of 29, and only that: LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: the lands of the players; 2 other lands; hills; 25 patches of ground (SNOW, HILL_TERRAIN, SNOW_STRONG, SNOW_LIGHT, BASE_FOREST, HILL_FOREST and 6 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 11 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,000 characters, whole in the lesson itself.]*

---

### 145

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Fallof Axum: desert, road2 and road, with siege workshop, skeleton and shotelwarrior.
>
> The table of contents:
> 1. PLAYER_SETUP: remarks and small settings
> 2. LAND_GENERATION: 1 name (SUPERMUD); the lands of the players; 25 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 5 more
> 3. LAND_GENERATION: 5 names (AXUMLARGERMAP); 29 other lands; asks for MAPSIZE_NORMAL, MAPSIZE_LARGE, MAPSIZE_HUGE, MAPSIZE_GIANT and 2 more
> 4. TERRAIN_GENERATION: 51 patches of ground (DLC_DIRT4, DLC_DESERTGRAVEL, DLC_ACACIAFOREST, DLC_QUICKSAND, DLC_CRACKED, DESERT and 7 more); asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 5 more
> 5. ELEVATION_GENERATION and OBJECTS_GENERATION: 28 names (MRNEVSKI, MRBOYAR, MRFRANCISCO, MRGONZALO and 24 more); hills; 26 objects (KING, MSYODIT, MRYEKUNO, BLANKOBJECT, STONE_WALL, CENTRALBUILDING and 9 more); asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 7 more
> 6. OBJECTS_GENERATION: 33 objects (BAOBAB_TREE, ACACIA_TREE, MAP_REVEALER, DLC_STELAE_C, STRANGETRADE, SIEGE_WORKSHOP and 5 more); asks for STRANGEROOM, MAPSIZE_TINY, MAPSIZE_SMALL
> 7. OBJECTS_GENERATION: 32 objects (DLC_SHOTELWARRIOR, BAOBAB_TREE, ACACIA_TREE, MAP_REVEALER, DLC_STELAE_C, STRANGETRADE and 5 more); asks for STRANGEROOM, MAPSIZE_TINY, MAPSIZE_SMALL
> 8. OBJECTS_GENERATION: 32 objects (GOODSIES, SOMEBARRELS, DLC_SHOTELWARRIOR, BAOBAB_TREE, ACACIA_TREE, MAP_REVEALER and 5 more); asks for STRANGEROOM, MAPSIZE_TINY, MAPSIZE_SMALL
> 9. OBJECTS_GENERATION: 32 objects (SKELETON, MRTORCH, GOODSIES, SOMEBARRELS, DLC_SHOTELWARRIOR, BAOBAB_TREE and 5 more); asks for STRANGEROOM
> 10. OBJECTS_GENERATION: 32 objects (SIEGE_WORKSHOP, MAP_REVEALER, SKELETON, MRTORCH, GOODSIES, SOMEBARRELS and 5 more); asks for STRANGEROOM
> 11. OBJECTS_GENERATION: 10 names
> 12. OBJECTS_GENERATION: 10 names
> 13. OBJECTS_GENERATION: 15 objects
>
> The script has 30,355 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: STRANGEROOM, ECOCAMPTERRAIN = 46, SOMEBARRELS = 1330, GOODSIES = 1321, MRTORCH = 1377, STRANGETRADE = 1647, BAOBAB_TREE = 1052, ACACIA_TREE = 1063, CENTRALBUILDING = 1378, BLANKOBJECT = 647, PEKNASOCHA = 1279, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, BROKENCARTIE = 1094, NOVASOCHA = 1279, GUARD_BATTLEELEPHANT = 1132, GUARD_KARAMBIT = 1123, GUARD_AMAZONARCHER = 850, GUARD_AMAZONWARRIOR = 825, MRJAYAVIRA = 1164, MRGAJAH = 1157, MRYEKUNO = 1064, MSYODIT = 1066, and 6 more.
>
> Actor areas that are taken: 2007 (BLANKOBJECT), 2012 (BLANKOBJECT), 2008 (STONE_WALL), 2018 (BLANKOBJECT), 1795 (BLANKOBJECT), 1796 (BLANKOBJECT), 1799 (BLANKOBJECT), 10 (CENTRALBUILDING), 20 (MAP_REVEALER), 22 (MAP_REVEALER), 23 (MAP_REVEALER), 21 (DLC_STELAE_C), 24 (MAP_REVEALER), 27 (MAP_REVEALER), 25 (MAP_REVEALER), 3373 (MAP_REVEALER).
>
> The last lines:
> ```rms
>   temp_min_distance_group_placement 2
>   avoid_actor_area 3373
> }
>
> create_object MRTORCH
> {
>   number_of_objects 1
>   set_gaia_object_only
>   set_loose grouping
>   actor_area_to_place_in 23
>   avoid_actor_area 26
>   min_distance_group_placement 1
>   avoid_actor_area 3373
> }
>
> create_object GOODSIES
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 25
>   temp_min_distance_group_placement 1
>   avoid_actor_area 3373
> }
>
> create_object SOMEBARRELS
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 25
>   temp_min_distance_group_placement 1
>   avoid_actor_area 3373
> }
>
> create_object DLC_SHOTELWARRIOR
> {
>   number_of_objects 1
>   number_of_groups 2
>   set_gaia_object_only
>   set_gaia_unconvertible
>   actor_area_to_place_in 23
>   temp_min_distance_group_placement 2
>   min_distance_group_placement 1
>   avoid_actor_area 3373
> }
> ```
>
> Write chapter 6 of 13, and only that: OBJECTS_GENERATION: 33 objects (BAOBAB_TREE, ACACIA_TREE, MAP_REVEALER, DLC_STELAE_C, STRANGETRADE, SIEGE_WORKSHOP and 5 more); asks for STRANGEROOM, MAPSIZE_TINY, MAPSIZE_SMALL
> Close every block that you open.

**Vitruvius:** > *[Map of 6,514 characters, whole in the lesson itself.]*

---

### 146

> **They ask:** Where should I begin when I want to write a really large map?

**Vitruvius:** With a small one that works. Lands, one forest, Town Center, villagers, gold, stone, food. Play it. Then add one thing at a time and play again:

1. names and switches at the top
2. the king for Regicide
3. hills, cliffs, roads
4. the middle and its prizes
5. Empire Wars, Death Match, Nomad
6. ornaments last

If something breaks, it was the last thing you added. With 200,000 characters at once you would search for a week.

---

### 147

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Pangea: med water, deep water and water.
>
> Write no script yet. Give the table of contents: 4 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 99 names (LAND_A, LAND_B, LAND_C, LAND_D and 21 more); asks for TEMPERATE_BIOME, HIGHLAND_BIOME, SNOWY_BIOME, JUNGLE_BIOME and 4 more
2. before the first section: 128 names (BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE, DEER_TYPE and 6 more); asks for SNOW_ANIMALS, TEMPERATE_ANIMALS, JUNGLE_ANIMALS, TROPICAL_ANIMALS and 1 more
3. PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION and OBJECTS_GENERATION: 1 name (REED_TREE); the lands of the players; 13 patches of ground (FOREST_A, LAND_A, LAND_B, LAND_C, LAND_D, FOREST_B and 4 more); roads; 14 objects (REED_TREE, STRAGGLER_A, STRAGGLER_B, STRAGGLER_C, TOWN_CENTER, VILLAGER and 7 more); asks for AUTMUMN_BIOME, JUNGLE_BIOME, SAVANNAH_BIOME, SNOWY_BIOME and 6 more
4. OBJECTS_GENERATION: 14 objects (BERRY_TYPE, GOLD, STONE, SHEEP_TYPE, BOAR_TYPE, DEER_TYPE and 6 more)

---

### 148

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Mountain Dunes, in the Eastern manner, with wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 30 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 5 names (THEME_EASTERN, COLLAPSE, ENABLE_FORAGERS, DECREASE_HERDABLE and 1 more)
2. before the first section: 58 names (BEACH_TERRAIN, SPAWN_TERRAIN, SPAWN_FOREST, BASE_FOREST and 54 more); asks for OVERWRITES, MAP_CONSTANTS
3. before the first section: 142 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 23 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 144 names (PREDATOR_A, PREDATOR_B, NERITIC_A, AQUATIC_A and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
5. before the first section: 230 names (UNGULATE_A, UNGULATE_B, LUREABLE_A, LUREABLE_B and 24 more); asks for THREE_A, THREE_B, THREE_C, TWO_A and 12 more
6. before the first section: 165 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 160 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
10. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 125 changes to the game with `effect_amount`
11. LAND_GENERATION: 2 names (MIDDLE_HILLS, PLAYER_HILLS); the lands of the players; 38 other lands; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 12 more
12. ELEVATION_GENERATION and CLIFF_GENERATION: hills; cliffs; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 18 more
13. TERRAIN_GENERATION: 56 patches of ground (BASE_TERRAIN, PLACEHOLDER_TERRAIN, SLOPE_TERRAIN, BASE_FOREST, SPAWN_TERRAIN, SLOPE_FOREST and 5 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 13 more
14. OBJECTS_GENERATION: remarks and small settings
15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
16. OBJECTS_GENERATION: 28 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 6 more
17. OBJECTS_GENERATION: 38 objects (PH_GENERIC_OFF)
18. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 17 objects (PH_GENERIC_ON, PH_GENERIC_OFF, ESCALATION_REVEALER, PH_COMPOSITE_OFF, PH_COMPOSITE_ON, WALL); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS_MODE, ESCALATION_MODE and 16 more
19. OBJECTS_GENERATION: 17 objects (PH_COMPOSITE_ON, MONASTERY, PH_COMPOSITE_OFF, S_STRAGGLER, PH_GENERIC_OFF, SHRUB and 1 more); asks for CAPTURE_THE_RELIC, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START and 4 more
20. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
21. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 13 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 13 more
22. OBJECTS_GENERATION: 5 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D and 1 more); 13 objects (LUREABLE_A, REVEALER_TEMPORARY, PH_GENERIC_OFF, UNGULATE_B, UNGULATE_A, PREDATOR_A and 1 more); asks for EMPIRE_WARS_MODE, SAFE_LUREABLE, COMBINE_UNGULATE, SYMBIOSIS_A and 15 more
23. OBJECTS_GENERATION: 6 objects (GOLD, STONE, SHRUB, UNGULATE_B, HERDABLE_B, LUREABLE_B); asks for INFINITE_RESOURCES
24. OBJECTS_GENERATION: 13 names (EXTRA_STUFF, LM_A, LF_A, LM_B and 9 more); 25 objects (NERITIC_A, PH_WATER_ON, TREE_REEDS, LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF and 1 more); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 11 more
25. OBJECTS_GENERATION: 14 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
26. OBJECTS_GENERATION: 6 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF)
27. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
28. OBJECTS_GENERATION: 9 names (LM_C, LF_C, LM_D, LF_D and 5 more); 26 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE and 6 more); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 9 more
29. OBJECTS_GENERATION: 2 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
30. OBJECTS_GENERATION: 1 object (RELIC); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME and 10 more

---

### 149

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
> The script has 6,980 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: CIRCLE_TERRAIN = 1, MIDDLE_EDGE = 4, BASE_TERRAIN = 12, COLLAPSE, CONFINED_INCREASE = 1, WATER_DEFAULT, COASTAL_AESTHETIC = 1358, CENTRE_AESTHETIC_B = 1360, CENTRE_AESTHETIC_A = 1362, CAPTURE_TERRAIN = 12, CENTRE_BLEND = 3, CENTRE_TERRAIN = 9, COASTAL_TERRAIN = 0, MIDDLE_BLEND_C = 102, MIDDLE_BLEND_B = 0, MIDDLE_BLEND_A = 3, MIDDLE_TERRAIN = 76, MIDDLE_FOREST_VARIATION = 10, MIDDLE_FOREST = 20, BASE_BLEND_D = 76, BASE_BLEND_C = 9, BASE_BLEND_B = 100, BASE_BLEND_A = 5, BASE_FOREST_VARIATION_B = 88, and 19 more.
>
> The last lines:
> ```rms
> 		#const CAPTURE_TERRAIN 12
>
> 		#const CENTRE_AESTHETIC_A 1362 /* Shrub Plant */
> 		#const CENTRE_AESTHETIC_B 1360 /* Bush Plant */
>
> 		#const COASTAL_AESTHETIC 1358 /* Single Grass, Green */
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
> 	#define WATER_DEFAULT
> 	#include_drs includes/water_preset.inc
> 	water_definition WATER_PRESET
>
> 	random_placement
> 	ai_info_map_type NOMAD 1 0
>
> 	effect_amount SET_ATTRIBUTE TARGET_A ATTR_STANDING_GRAPHIC 1194
> 	effect_amount SET_ATTRIBUTE TARGET_B ATTR_STANDING_GRAPHIC 1285
> 	effect_amount SET_ATTRIBUTE NINE_BANDS ATTR_STANDING_GRAPHIC 1064
>
> 	effect_amount GAIA_UPGRADE_UNIT TREE_BIRCH TREE_DEAD 0
>
> 	if CONFINED_SETUP
> 		#const CONFINED_INCREASE 1.2
> 	else
> 		#const CONFINED_INCREASE 1
> 	endif
> ```
>
> Write chapter 3 of 18, and only that: LAND_GENERATION: 34 names (CIRCLE_TILES, CIRCLE_BASE, CIRCLE_CLUMPING, CIRCLE_AVOIDANCE and 4 more); 20 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 13 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,561 characters, whole in the lesson itself.]*

---

### 150

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Elysium: water, med water and deep water, with goose, horse and transport ship.
>
> The table of contents:
> 1. before the first section: 144 names (MAP_BASE_TERRAIN, PLAYER_LAND_TERRAIN, NEUTRAL_LAND_TERRAIN, HILL_TERRAIN and 72 more); asks for DESERT_MAP, SAVANNAH_MAP, TROPICAL_MAP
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
> The script has 26,549 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: LAKE_TERRAIN = 1, SWAMP_FOREST_UPGRADE = 1053, NEUTRAL_LAND_TERRAIN = 0, PLAYER_LAND_TERRAIN = 12, MAP_BASE_TERRAIN = 9, ONGRID_PLACEHOLDER_1 = 278, REED_TREE = 1350, REED_SHALLOWS = 90, BEACH_WHITE = 53, SWAMP_FOREST = 55, SWAMP_TERRAIN = 54, RIVER_TERRAIN = 58, BIRD_TYPE_E = 1305, BIRD_TYPE_D = 1056, BIRD_TYPE_C = 1028, BIRD_TYPE_B = 96, BIRD_TYPE_A = 96, GREAT_FISH_TYPE = 450, STANDARD_FISH_TYPE = 456, COMMON_CROCODILE = 1031, SWAMP_PREDATOR = 1031, SWAMP_FORAGE = 59, SWAMP_FISH = 1141, OTHER_NEUTRAL_PREDATOR = 486, and 60 more.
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

### 151

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Ring Fortress: snow light, with monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names
> 2. before the first section: 27 names
> 3. before the first section: 145 names
> 4. before the first section: 152 names
> 5. before the first section: 139 names
> 6. before the first section: 103 names
> 7. before the first section: 164 names
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 15 names
> 11. PLAYER_SETUP: 17 names
> 12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: the lands of the players
> 13. OBJECTS_GENERATION: remarks and small settings
> 14. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 15. OBJECTS_GENERATION: 24 objects
> 16. OBJECTS_GENERATION: 47 objects
> 17. OBJECTS_GENERATION: 1 name
> 18. OBJECTS_GENERATION: 20 objects
> 19. OBJECTS_GENERATION: 20 objects
> 20. OBJECTS_GENERATION: 7 objects
> 21. OBJECTS_GENERATION: 1 name (EXTRA_STUFF)
> 22. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
> 23. OBJECTS_GENERATION: 12 objects (FARM, PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON); asks for EW_FEUDAL, ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN and 1 more
> 24. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
> 25. OBJECTS_GENERATION: 1 name (AESTHETICS); 15 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 7 more); asks for AESTHETICS
> 26. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME, 3_PLAYER_GAME and 11 more
>
> The script has 137,621 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `if EXTRA_STUFF`, then `if EMPIRE_WARS`, then `if EW_FEUDAL`.
>
> Names that exist: PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, SKELETON = 710, BARRELS = 1330, STUMP = 809, BONFIRE = 304, PLANT_SHRUB_GREEN = 1362, PLANT_FLOWERS = 1366, BLACKSMITH = 103, LUMBER_CAMP = 562, HOUSE = 70, BARRACKS = 12, VILLAGER = 83, BIRD_B = 1056, BIRD_A = 96, BASE_TERRAIN = 0, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, and 816 more.
>
> Actor areas that are taken: 100 (RELIC), 110 (GOLD), 120 (STONE), 130 (SHRUB), 140 (UNGULATE_B), 1000 (PH_GENERIC_OFF), 1300 (HOUSE), 1001 (MILL), 1100 (VILLAGER), 1030 (PH_GENERIC_ON), 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF).
>
> The last lines:
> ```rms
> 						find_closest
> 						place_on_forest_zone
> 						actor_area_to_place_in 1021 /* Lumber Camp B */
>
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
> Write chapter 25 of 26, and only that: OBJECTS_GENERATION: 1 name (AESTHETICS); 15 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 7 more); asks for AESTHETICS
> Close every block that you open.

**Vitruvius:** > *[Map of 7,694 characters, whole in the lesson itself.]*

---

### 152

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Random World: med water, water and ice, with rock, oaktree and transport ship.
>
> The table of contents:
> 1. PLAYER_SETUP: 53 names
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
> The script has 38,388 characters so far and stands in <LAND_GENERATION>. No `if` is open.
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

**Vitruvius:** > *[Map of 6,450 characters, whole in the lesson itself.]*

---

### 153

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Frigid Lake: snow light, snow and snow strong, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names
> 2. before the first section: 27 names
> 3. before the first section: 145 names
> 4. before the first section: 152 names
> 5. before the first section: 139 names
> 6. before the first section: 103 names
> 7. before the first section: 164 names
> 8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
> 11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
> 12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: the lands of the players; 1 other land; hills; 25 patches of ground (BASE_TERRAIN, BASE_PLACEHOLDER, BASE_EDGE, SNOW, SNOW_STRONG, SNOW_LIGHT and 11 more); roads; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 12 more
> 13. OBJECTS_GENERATION: remarks and small settings
> 14. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 15. OBJECTS_GENERATION: 24 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 9 more
> 16. OBJECTS_GENERATION: 48 objects (PH_GENERIC_OFF, EW_REVEALER); asks for EW_DARK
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
> The script has 67,992 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: SNOW_STRONG = 74, SNOW_LIGHT = 73, SNOW = 32, BEACH = 2, WATER_B = 23, WATER_A = 1, MIDDLE_BLEND = 59, MIDDLE_TERRAIN = 4, BASE_BLEND_C = 70, BASE_BLEND_B = 0, BASE_BLEND_A = 76, BASE_TERRAIN = 100, BASE_EDGE = 32, BASE_PLACEHOLDER = 6, BASE_FOREST_VARIATION_C = 104, BASE_FOREST_VARIATION_B = 104, BASE_FOREST_VARIATION_A = 106, BASE_FOREST = 105, SPAWN_BLEND = 37, SPAWN_TERRAIN = 4, BEACH_TERRAIN = 2, THEME_AUTUMN_COLD, CORNER_PIECE = 1093, LAZY_FEMALE = 851, and 802 more.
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
> Write chapter 12 of 28, and only that: LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: the lands of the players; 1 other land; hills; 25 patches of ground (BASE_TERRAIN, BASE_PLACEHOLDER, BASE_EDGE, SNOW, SNOW_STRONG, SNOW_LIGHT and 11 more); roads; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 12 more
> Close every block that you open.

**Vitruvius:** > *[Map of 5,699 characters, whole in the lesson itself.]*

---

### 154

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
> 15. LAND_GENERATION: 69 other lands
> 16. LAND_GENERATION: 69 other lands
> 17. LAND_GENERATION: 69 other lands
> 18. LAND_GENERATION: 69 other lands
> 19. LAND_GENERATION: 70 other lands
> 20. LAND_GENERATION: 70 other lands (part 9)
> 21. LAND_GENERATION: 70 other lands (part 10)
> 22. LAND_GENERATION: 69 other lands (part 10)
> 23. LAND_GENERATION: 69 other lands (part 11)
> 24. ELEVATION_GENERATION: 49 other lands; hills
> 25. TERRAIN_GENERATION: 62 patches of ground (DLC_ROCK, GRASS3, GRASS2, WATER, GRAVEL_DEFAULT, ICE and 1 more)
> 26. TERRAIN_GENERATION: 56 patches of ground (DIRT3, ICE, BUSH_FOREST, FOREST, GRASS, GRAVEL_DEFAULT)
> 27. CONNECTION_GENERATION and OBJECTS_GENERATION: 1 name (GRASS_PATCH_GREEN); 20 patches of ground (GRASS, DLC_DESERTGRAVEL, WET_GRAVEL, GRAVEL_DEFAULT, FARM_DEAD, FARM_33% and 4 more); roads; 19 objects (BLANKOBJECT, PH_NEUTRAL_OFF, ROCK2, DLC_DEADTREE, DLC_GRANARY, SHEEP and 6 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 5 more
> 28. OBJECTS_GENERATION: 37 objects (KING, VILLAGER, CASTLE, PH_NEUTRAL_OFF, HERDABLE_A, HERDABLE_B and 2 more); asks for REGICIDE, EMPIRE_WARS, EW_DARK
> 29. OBJECTS_GENERATION: 5 names
>
> The script has 145,522 characters so far and stands in <LAND_GENERATION>. Still open: `if TRUE`.
>
> Names that exist: WET_ROCK = 82, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, BLANKOBJECT = 647, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, ONGRID_PLACEHOLDER = 278, S_STRAGGLER = 1250, HERDABLE_B = 1060, HERDABLE_A = 1245, ROCK2 = 1323, FALCON = 1056, SHEEP_DEAD = 595, BUSH_FOREST = 89, WET_GRAVEL = 81, UNDERBURSH = 71, and 5 more.
>
> The last lines:
> ```rms
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 100 12
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 100 13
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 100 14
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 100 15
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 100 16
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 100 17
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 100 18
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 100 19
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 100 20
>   base_size 1
>   number_of_tiles 0
> }
> ```
>
> Write chapter 24 of 29, and only that: ELEVATION_GENERATION: 49 other lands; hills
> Close every block that you open.

**Vitruvius:** > *[Map of 5,316 characters, whole in the lesson itself.]*

---

### 155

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
> 14. LAND_GENERATION: 69 other lands (part 5)
> 15. LAND_GENERATION: 69 other lands (part 6)
> 16. LAND_GENERATION: 69 other lands (part 7)
> 17. LAND_GENERATION: 69 other lands (part 8)
> 18. LAND_GENERATION: 69 other lands (part 9)
> 19. LAND_GENERATION: 70 other lands (part 8)
> 20. LAND_GENERATION: 70 other lands (part 9)
> 21. LAND_GENERATION: 70 other lands (part 10)
> 22. LAND_GENERATION: 69 other lands (part 10)
> 23. LAND_GENERATION: 69 other lands
> 24. ELEVATION_GENERATION: 49 other lands
> 25. TERRAIN_GENERATION: 62 patches of ground
> 26. TERRAIN_GENERATION: 56 patches of ground
> 27. CONNECTION_GENERATION and OBJECTS_GENERATION: 1 name
> 28. OBJECTS_GENERATION: 37 objects
> 29. OBJECTS_GENERATION: 5 names
>
> The script has 106,546 characters so far and stands in <LAND_GENERATION>. Still open: `if TRUE`.
>
> Names that exist: EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, BLANKOBJECT = 647, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, ONGRID_PLACEHOLDER = 278, S_STRAGGLER = 1250, HERDABLE_B = 1060, HERDABLE_A = 1245, ROCK2 = 1323, FALCON = 1056, SHEEP_DEAD = 595, BUSH_FOREST = 89, WET_ROCK = 82, WET_GRAVEL = 81, UNDERBURSH = 71, and 5 more.
>
> The last lines:
> ```rms
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 66 3
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 66 4
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 66 5
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 66 90
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 66 91
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 66 92
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 66 93
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 66 94
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 66 95
>   base_size 1
>   number_of_tiles 0
> }
> ```
>
> Write chapter 18 of 29, and only that: LAND_GENERATION: 69 other lands (part 9)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,461 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - a block `{ }` or a lot `start_random` is left open at the end: the chapter was cut off or not closed
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 6,462 characters, whole in the lesson itself.]*

---

### 156

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Canals: shallows and water shallow, with oysters. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 28 names
> 2. LAND_GENERATION: 11 names
> 3. LAND_GENERATION: 22 other lands
> 4. LAND_GENERATION: 22 other lands
> 5. LAND_GENERATION: 22 other lands
> 6. LAND_GENERATION: 22 other lands
> 7. LAND_GENERATION: 22 other lands
> 8. LAND_GENERATION: 22 other lands
> 9. LAND_GENERATION: 22 other lands
> 10. LAND_GENERATION: 22 other lands
> 11. LAND_GENERATION: 22 other lands
> 12. LAND_GENERATION: 22 other lands
> 13. CLIFF_GENERATION: the lands of the players; 18 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 10 more
> 14. TERRAIN_GENERATION: 42 patches of ground (PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN); asks for MAPSIZE_ABOVE_MONSTROUS, MAPSIZE_ABOVE_INCREDIBLE, MAPSIZE_ABOVE_COLOSSAL, MAPSIZE_ABOVE_ENORMOUS and 2 more
> 15. TERRAIN_GENERATION: 41 patches of ground (PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN); asks for MAPSIZE_ABOVE_HUGE, MAPSIZE_ABOVE_LARGE, MAPSIZE_ABOVE_NORMAL, MAPSIZE_ABOVE_MEDIUM and 3 more
> 16. TERRAIN_GENERATION: 65 patches of ground (SPAWN_TERRAIN, BASE_TERRAIN, BASE_FOREST, PLACEHOLDER_TERRAIN_A, EDGE_TERRAIN, BASE_BLEND_A and 7 more)
> 17. CONNECTION_GENERATION: remarks and small settings
> 18. OBJECTS_GENERATION: 35 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, HERDABLE_GROUPS and 27 more); 8 objects (PLACEHOLDER_GENERIC_TILE, OYSTERS, STUMP, PLACEHOLDER_HYBRID_TILE); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 7 more
>
> The script has 100,053 characters so far and stands in <TERRAIN_GENERATION>. No `if` is open.
>
> Names that exist: OUTSIDE_FOREST = 19, EDGE_TERRAIN = 5, BASE_TERRAIN = 0, BASE_FOREST_VARIATION = 20, BASE_FOREST = 20, BEACH_TERRAIN = 2, FOREST_ZONE = 0, FOREST_IDENTIFICATION = 500, FOREST_ELEVATION = 0, FOREST_AVOIDANCE = 0, FOREST_CLUMPING = 15, FOREST_BASE = 2, CONFINED_INCREASE = 1, WATER_POND, MIDDLE_TERRAIN = 100, OUTSIDE_FOREST_VARIATION = 21, BASE_BLEND_D = 76, BASE_BLEND_C = 122, BASE_BLEND_B = 5, BASE_BLEND_A = 3, SPAWN_BLEND_B = 122, SPAWN_BLEND_A = 100, SPAWN_TERRAIN = 76, SPAWN_FOREST = 48, and 9 more.
>
> The last lines:
> ```rms
> 		number_of_clumps 128
> 		set_scale_by_groups
> 		spacing_to_other_terrain_types 32
> 		terrain_mask 2
> 	}
>
> 	create_terrain OUTSIDE_FOREST_VARIATION
> 	{
> 		base_terrain OUTSIDE_FOREST
> 		land_percent 10
> 		number_of_clumps 128
> 		set_scale_by_groups
> 		spacing_to_other_terrain_types 40
> 		terrain_mask 2
> 	}
>
> 	create_terrain BASE_TERRAIN
> 	{
> 		base_terrain SPAWN_TERRAIN
> 		number_of_tiles (74 * PLAYER_COUNT)
> 		number_of_clumps (6 * PLAYER_COUNT)
> 		terrain_mask 1
> 	}
>
> 	create_terrain SPAWN_BLEND_A
> 	{
> 		base_terrain SPAWN_TERRAIN
> 		number_of_tiles (48 * PLAYER_COUNT)
> 		number_of_clumps (6 * PLAYER_COUNT)
> 		terrain_mask 1
> 	}
>
> 	create_terrain SPAWN_BLEND_B
> 	{
> 		base_terrain SPAWN_TERRAIN
> 		number_of_tiles (32 * PLAYER_COUNT)
> 		number_of_clumps (6 * PLAYER_COUNT)
> 		terrain_mask 1
> 	}
>
> 	create_terrain WATER_SHALLOW
> 	{
> 		base_terrain SHALLOWS
> 		number_of_tiles 84
> 		number_of_clumps 10
> 		terrain_mask 1
> 	}
> ```
>
> Write chapter 17 of 18, and only that: CONNECTION_GENERATION: remarks and small settings
> Close every block that you open.

**Vitruvius:** > *[Map of 3,526 characters, whole in the lesson itself.]*

---

[Next page](great_v1_11.md)
