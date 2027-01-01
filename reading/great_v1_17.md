# Giant maps, chapter by chapter, page 17 of 30

### 244

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Manchuria: rice farm, black and water shallow, with fortified wall and wolf. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and ELEVATION_GENERATION and CLIFF_GENERATION: 86 names (STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN, MONGOLIA_PLACEHOLDER and 81 more); 24 changes to the game with `effect_amount`; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
> 2. TERRAIN_GENERATION: 59 names (SHALLOW_CLUMPS_ONE, SHALLOW_CLUMPS_TWO, SHALLOW_CLUMPS_THREE, SHALLOW_CLUMPS_FOUR and 10 more); 34 patches of ground (SHALLOWS, WATER_SHALLOW); asks for SHALLOW_CLUMPS_ONE, SHALLOW_CLUMPS_TWO, SHALLOW_CLUMPS_THREE, SHALLOW_CLUMPS_FOUR and 7 more
> 3. TERRAIN_GENERATION: 65 patches of ground (SHALLOWS, WATER_SHALLOW, CHINA_PLACEHOLDER, XIANGNING_PLACEHOLDER, MONGOLIA_PLACEHOLDER); asks for CONNECTION_B, CONNECTION_C, CONNECTION_D
> 4. TERRAIN_GENERATION: 64 patches of ground (MONGOLIA_PLACEHOLDER, CHINA_PLACEHOLDER, XIANGNING_PLACEHOLDER)
> 5. TERRAIN_GENERATION: 64 patches of ground (CHINA_PLACEHOLDER, XIANGNING_PLACEHOLDER, MONGOLIA_PLACEHOLDER)
> 6. TERRAIN_GENERATION: 63 patches of ground
> 7. TERRAIN_GENERATION: 59 patches of ground
> 8. TERRAIN_GENERATION: 60 patches of ground
> 9. TERRAIN_GENERATION: 59 patches of ground
> 10. TERRAIN_GENERATION: 56 patches of ground
> 11. TERRAIN_GENERATION: 51 patches of ground
> 12. TERRAIN_GENERATION: 52 patches of ground
> 13. TERRAIN_GENERATION: 53 patches of ground
> 14. TERRAIN_GENERATION: 56 patches of ground
> 15. TERRAIN_GENERATION: 50 patches of ground
> 16. TERRAIN_GENERATION: 55 patches of ground
> 17. TERRAIN_GENERATION: 58 patches of ground
> 18. OBJECTS_GENERATION: 20 names
> 19. OBJECTS_GENERATION: 11 names
> 20. OBJECTS_GENERATION: 4 objects
> 21. OBJECTS_GENERATION: 4 objects
> 22. OBJECTS_GENERATION: 4 objects
> 23. OBJECTS_GENERATION: 4 objects
> 24. OBJECTS_GENERATION: 4 objects
> 25. OBJECTS_GENERATION: 3 objects
> 26. OBJECTS_GENERATION: 3 objects
> 27. OBJECTS_GENERATION: 3 objects
> 28. OBJECTS_GENERATION: 3 objects
> 29. OBJECTS_GENERATION: 3 objects
> 30. OBJECTS_GENERATION: 3 objects
> 31. OBJECTS_GENERATION: 3 objects
> 32. OBJECTS_GENERATION: 2 objects
> 33. OBJECTS_GENERATION: 5 objects
> 34. OBJECTS_GENERATION: 9 names
>
> Write chapter 1 of 34, and only that: PLAYER_SETUP and ELEVATION_GENERATION and CLIFF_GENERATION: 86 names (STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN, MONGOLIA_PLACEHOLDER and 81 more); 24 changes to the game with `effect_amount`; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP
> Close every block that you open.

**Vitruvius:** > *[Map of 5,927 characters, whole in the lesson itself.]*

---

### 245

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: The Unknown: water, grass3 and grass, with forage, deer and palmtree.
>
> The table of contents:
> 1. PLAYER_SETUP: 98 names
> 2. PLAYER_SETUP: 121 names
> 3. PLAYER_SETUP: 67 names (STANDARD_SHORE_FISH, HIGH_SHORE_FISH, EXTRA_HIGH_SHORE_FISH, LOW_SHORE_FISH and 63 more)
> 4. LAND_GENERATION: 4 other lands; asks for WATER_MAP, LAND_MAP, GRASS_TILE, TROPICAL_TILE and 20 more
> 5. LAND_GENERATION: 4 other lands; asks for OTHERSMALL_1, WATER_MAP, GRASS_TILE, TROPICAL_TILE and 20 more
> 6. LAND_GENERATION: the lands of the players; 7 other lands; asks for OTHERSMALL_5, WATER_MAP, GRASS_TILE, TROPICAL_TILE and 70 more
> 7. TERRAIN_GENERATION: 7 patches of ground (MED_WATER, DEEP_WATER, FOREST, JUNGLE, SNOW_FOREST, PALM_DESERT); asks for GRASS_TILE, TROPICAL_TILE, SNOW_TILE, DESERT_TILE and 18 more
> 8. TERRAIN_GENERATION: 13 patches of ground (SNOW_FOREST, DIRT, GRASS_SNOW, DIRT3, FOREST, JUNGLE and 4 more); asks for SNOW_TILE, LAND1, STANDARD_FOREST, HIGH_FOREST and 26 more
> 9. OBJECTS_GENERATION: 15 objects (TOWN_CENTER, VILLAGER, SCOUT, RELIC, KING, CASTLE and 4 more); asks for NO_TC, ONE_TC, ONE_SCOUT, TWO_SCOUT and 31 more
> 10. OBJECTS_GENERATION: 11 objects (STONE, GOLD, DEER, JAVELINA, BOAR, JAGUAR and 2 more); asks for NO_PLAYER_STONE, EXTRA_LOW_PLAYER_STONE, LOW_PLAYER_STONE, STANDARD_PLAYER_STONE and 41 more
> 11. OBJECTS_GENERATION: 7 objects (DEER, BOAR, GOLD); asks for LARGE_MAP, STANDARD_DEER, HIGH_DEER, EXTRA_HIGH_DEER and 17 more
> 12. OBJECTS_GENERATION: 6 objects
> 13. OBJECTS_GENERATION: 12 objects
> 14. OBJECTS_GENERATION: 21 objects
> 15. ELEVATION_GENERATION and CLIFF_GENERATION and CONNECTION_GENERATION: hills
>
> The script has 38,353 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: HIGH_FOREST_CLUMPS, NORMAL_FOREST_CLUMPS, LOW_FOREST_CLUMPS, EXTRA_LOW_FOREST, LOW_FOREST, EXTRA_HIGH_FOREST, HIGH_FOREST, STANDARD_FOREST, LAND10, LAND9, LAND8, LAND7, LAND6, LAND5, LAND4, LAND3, LAND2, LAND1, DESERT_TILE, SNOW_TILE, TROPICAL_TILE, GRASS_TILE, TWO_SCOUT, NO_SCOUT, and 212 more.
>
> The last lines:
> ```rms
>    set_zone_by_team
> elseif RANDOM_ZONE
>    set_zone_randomly
> elseif SEPARATE_ZONE
> elseif SINGLE_ZONE
>    zone 1
> endif
>
> if NO_LEFT
>    left_border   0
> elseif SMALL_LEFT
>    left_border   3
> elseif MEDIUM_LEFT
>    left_border   6
> elseif LARGE_LEFT
>    left_border   9
> elseif XLARGE_LEFT
>    left_border   12
> endif
>
> if NO_RIGHT
>    right_border   0
> elseif SMALL_RIGHT
>    right_border   3
> elseif MEDIUM_RIGHT
>    right_border   6
> elseif LARGE_RIGHT
>    right_border   9
> elseif XLARGE_RIGHT
>    right_border   12
> endif
>
> if NO_TOP
>    top_border   0
> elseif SMALL_TOP
>    top_border   3
> elseif MEDIUM_TOP
>    top_border   6
> elseif LARGE_TOP
>    top_border   9
> elseif XLARGE_TOP
>    top_border   12
> endif
>
> if NO_BOTTOM
>    bottom_border   0
> elseif SMALL_BOTTOM
>    bottom_border   3
> elseif MEDIUM_BOTTOM
>    bottom_border   6
> elseif LARGE_BOTTOM
>    bottom_border   9
> elseif XLARGE_BOTTOM
>    bottom_border   12
> endif
>
> }
> ```
>
> Write chapter 7 of 15, and only that: TERRAIN_GENERATION: 7 patches of ground (MED_WATER, DEEP_WATER, FOREST, JUNGLE, SNOW_FOREST, PALM_DESERT); asks for GRASS_TILE, TROPICAL_TILE, SNOW_TILE, DESERT_TILE and 18 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,727 characters, whole in the lesson itself.]*

---

### 246

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Hengehold. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 34 names
> 2. TERRAIN_GENERATION: 57 patches of ground
> 3. CONNECTION_GENERATION: remarks and small settings
> 4. OBJECTS_GENERATION: remarks and small settings
> 5. OBJECTS_GENERATION: 19 names
> 6. OBJECTS_GENERATION: 3 names (HERDABLE_DISTANCE, LUREABLE_DISTANCE, HERDABLE_STARTING_COUNT_FOUR); 5 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC); asks for EMPIRE_WARS_MODE, DEATH_MATCH, INFINITE_RESOURCES
> 7. OBJECTS_GENERATION: 7 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for INFINITE_RESOURCES
> 8. OBJECTS_GENERATION: 4 objects (PLACEHOLDER_GENERIC, STONE, HUNTABLE_SMALL_B)
> 9. OBJECTS_GENERATION: 3 objects (HUNTABLE_SMALL_B, LUREABLE_B)
> 10. OBJECTS_GENERATION: 8 names (FRESHWATER_COUNT, SALTWATER_COUNT, LUMBER_CAMP_CAA_A, BUILDING_DISTANCE and 4 more); 1 object (RELIC); asks for DEATH_MATCH, MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL and 15 more
>
> The script has 46,027 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`.
>
> Names that exist: LUREABLE_DISTANCE = 12, HERDABLE_DISTANCE = 14, HERDABLE_STARTING_COUNT_FOUR, FORAGE_BUSH_PRIMARY_EDGE_DISTANCE = 4, FORAGE_BUSH_PRIMARY_CLIFF_DISTANCE = 2, FORAGE_BUSH_PRIMARY_FOREST_DISTANCE = 2, FORAGE_BUSH_PRIMARY_ZONE_DISTANCE = 4, FORAGE_BUSH_PRIMARY_DISTANCE = 6, FORAGE_BUSH_PRIMARY_RADIUS = 1, FORAGE_BUSH_PRIMARY_SIZE = 4, GOLD_PRIMARY_EDGE_DISTANCE = 4, GOLD_PRIMARY_CLIFF_DISTANCE = 2, GOLD_PRIMARY_FOREST_DISTANCE = 2, GOLD_PRIMARY_ZONE_DISTANCE = 4, GOLD_PRIMARY_DISTANCE = 12, GOLD_PRIMARY_RADIUS = 1, GOLD_PRIMARY_SIZE = 4, STONEHENGE = 1979, RESOURCE_RESTRICTION = 2, RESOURCE_SPACING_FAR = 18, RESOURCE_SPACING_DEFAULT = 10, PRELIMINARIES, CONFINED_INCREASE = 1, WATER_POND, and 31 more.
>
> Actor areas that are taken: 7004 (PLACEHOLDER_GENERIC), 7005 (PLACEHOLDER_GENERIC), 200 (GOLD), 10202 (PLACEHOLDER_GENERIC), 10200 (PLACEHOLDER_GENERIC), 10201 (PLACEHOLDER_GENERIC), 100 (FORAGE_BUSH), 10102 (PLACEHOLDER_GENERIC), 10100 (PLACEHOLDER_GENERIC), 10101 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1011 (GOLD), 11011 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1050 (LUREABLE_B).
>
> The last lines:
> ```rms
> 				avoid_actor_area 1046 /* Neutral Huntable, Additional A */
> 				avoid_actor_area 1047 /* Neutral Huntable, Additional B */
> 				avoid_actor_area 1050 /* Neutral Lureable */
> 				avoid_actor_area 1051 /* Neutral Lureable, Additional A */
> 				avoid_actor_area 1052 /* Neutral Lureable, Additional B */
> 				avoid_actor_area 1060 /* Neutral Furbearers */
> 				avoid_actor_area 1061 /* Neutral Furbearers, Additional A */
> 				avoid_actor_area 1062 /* Neutral Furbearers, Additional B */
>
> 				avoid_actor_area 5100 /* King */
> 				avoid_actor_area 5110 /* Tower & Castle */
> 				avoid_actor_area 5350 /* Monastery */
> 				avoid_actor_area 5400 /* Wonder */
>
> 				avoid_actor_area 10102 /* Minimum Primary Forage Bush - Spacer */
> 				avoid_actor_area 10202 /* Minimum Primary Gold - Spacer */
> 				avoid_actor_area 10302 /* Minimum Primary Stone - Spacer */
> 			}
> 		endif
> ```
>
> Write chapter 10 of 10, and only that: OBJECTS_GENERATION: 8 names (FRESHWATER_COUNT, SALTWATER_COUNT, LUMBER_CAMP_CAA_A, BUILDING_DISTANCE and 4 more); 1 object (RELIC); asks for DEATH_MATCH, MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL and 15 more
> Close every block that you open.

**Vitruvius:** ```rms
		if DEATH_MATCH
		else
			#include_drs includes/predators.inc
			#include_drs includes/riparian.inc
		endif

		#include_drs includes/neritic.inc
		#include_drs includes/oysters.inc

		#const FRESHWATER_COUNT 0

		#include_drs includes/aquatic_freshwater.inc

		#const SALTWATER_COUNT 0

		#include_drs includes/aquatic_saltwater.inc

		if DEATH_MATCH
		else
			#include_drs includes/stragglers_neutral.inc
			#include_drs includes/stragglers_coastal.inc
			#include_drs includes/reeds.inc
		endif

		create_object RELIC
		{
			place_on_specific_land_id 420
			set_gaia_object_only

			if MAPSIZE_MINI
				number_of_objects 3
			elseif MAPSIZE_TINY
				number_of_objects 5
			elseif MAPSIZE_SMALL
				number_of_objects 6
			elseif MAPSIZE_MEDIUM
				number_of_objects 7
			elseif MAPSIZE_NORMAL
				number_of_objects 8
			elseif MAPSIZE_LARGE
				number_of_objects 9
			elseif MAPSIZE_HUGE
				number_of_objects 10
			elseif MAPSIZE_GIANT
				number_of_objects 10
			elseif MAPSIZE_MASSIVE
				number_of_objects 11
			elseif MAPSIZE_ENORMOUS
				number_of_objects 12
			elseif MAPSIZE_COLOSSAL
				number_of_objects 13
			elseif MAPSIZE_INCREDIBLE
				number_of_objects 14
			elseif MAPSIZE_MONSTROUS
				number_of_objects 16
			elseif MAPSIZE_LUDICROUS
				number_of_objects 19
			endif

			max_distance_to_players 16
			set_circular_placement
			temp_min_distance_group_placement 6

			actor_area 1500
			actor_area_radius 1

			avoid_actor_area 10102 /* Minimum Primary Forage Bush Distance */
			avoid_actor_area 10202 /* Minimum Primary Gold Distance */
			avoid_actor_area 10302 /* Minimum Primary Stone Distance */
		}

		#include_drs includes/remote_resources.inc

		#define EXTRA_STUFF
		if EXTRA_STUFF
			if EMPIRE_WARS_MODE
				#define EMPIRE_WARS_FORAGERS
				#define EMPIRE_WARS_WOOD_IGNORE
				#const LUMBER_CAMP_CAA_A 7001 /* Middle Area */
				#const BUILDING_DISTANCE 6

				#include_drs includes/empire_wars.inc
				#include_drs includes/empire_food.inc
				#include_drs includes/empire_gold.inc
				#include_drs includes/empire_wood.inc
				#include_drs includes/empire_buildings.inc
			elseif ESCALATION_MODE
				#include_drs includes/escalation_mode.inc
			endif

			#define AESTHETICS
			if AESTHETICS
				#include_drs includes/birds.inc
			endif
		endif
	endif
endif
```

> **They ask:** This chapter cannot be joined yet:
> - there is an `endif` too many
>
> Write the whole chapter again, mended.

**Vitruvius:** ```rms
		if DEATH_MATCH
		else
			#include_drs includes/predators.inc
			#include_drs includes/riparian.inc
		endif

		#include_drs includes/neritic.inc
		#include_drs includes/oysters.inc

		#const FRESHWATER_COUNT 0

		#include_drs includes/aquatic_freshwater.inc

		#const SALTWATER_COUNT 0

		#include_drs includes/aquatic_saltwater.inc

		if DEATH_MATCH
		else
			#include_drs includes/stragglers_neutral.inc
			#include_drs includes/stragglers_coastal.inc
			#include_drs includes/reeds.inc
		endif

		create_object RELIC
		{
			place_on_specific_land_id 420
			set_gaia_object_only

			if MAPSIZE_MINI
				number_of_objects 3
			elseif MAPSIZE_TINY
				number_of_objects 5
			elseif MAPSIZE_SMALL
				number_of_objects 6
			elseif MAPSIZE_MEDIUM
				number_of_objects 7
			elseif MAPSIZE_NORMAL
				number_of_objects 8
			elseif MAPSIZE_LARGE
				number_of_objects 9
			elseif MAPSIZE_HUGE
				number_of_objects 10
			elseif MAPSIZE_GIANT
				number_of_objects 10
			elseif MAPSIZE_MASSIVE
				number_of_objects 11
			elseif MAPSIZE_ENORMOUS
				number_of_objects 12
			elseif MAPSIZE_COLOSSAL
				number_of_objects 13
			elseif MAPSIZE_INCREDIBLE
				number_of_objects 14
			elseif MAPSIZE_MONSTROUS
				number_of_objects 16
			elseif MAPSIZE_LUDICROUS
				number_of_objects 19
			endif

			max_distance_to_players 16
			set_circular_placement
			temp_min_distance_group_placement 6

			actor_area 1500
			actor_area_radius 1

			avoid_actor_area 10102 /* Minimum Primary Forage Bush Distance */
			avoid_actor_area 10202 /* Minimum Primary Gold Distance */
			avoid_actor_area 10302 /* Minimum Primary Stone Distance */
		}

		#include_drs includes/remote_resources.inc

		#define EXTRA_STUFF
		if EXTRA_STUFF
			if EMPIRE_WARS_MODE
				#define EMPIRE_WARS_FORAGERS
				#define EMPIRE_WARS_WOOD_IGNORE
				#const LUMBER_CAMP_CAA_A 7001 /* Middle Area */
				#const BUILDING_DISTANCE 6

				#include_drs includes/empire_wars.inc
				#include_drs includes/empire_food.inc
				#include_drs includes/empire_gold.inc
				#include_drs includes/empire_wood.inc
				#include_drs includes/empire_buildings.inc
			elseif ESCALATION_MODE
				#include_drs includes/escalation_mode.inc
			endif

			#define AESTHETICS
			if AESTHETICS
				#include_drs includes/birds.inc
			endif
		endif
	endif
```

---

### 247

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Frontier Sp: water, grass3 and leaves, with rock, forage and boar.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION: 40 names (F_LUMBERJACK, M_LUMBERJACK, PERCH, OUTLAW and 22 more); 1 change to the game with `effect_amount`; the lands of the players; 18 other lands; asks for DE_AVAILABLE, DLC_TIGER, UP_EXTENSION, DLC_COW and 4 more
> 2. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: hills; cliffs; 18 patches of ground (DIRT, GRASS, DIRT_SNOW, DIRT2, GRASS2, SNOW and 7 more); roads; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 1 more
> 3. OBJECTS_GENERATION: 31 objects (TRANSPORT_SHIP, TOWN_CENTER, KING, LUMBER_CAMP, OAK_FOREST_TREE, MILL and 21 more); asks for REGICIDE, RND_AVAILABLE
> 4. OBJECTS_GENERATION: 41 objects (TURKEY, COW, GOAT, SEA_ROCKS_1, SEA_ROCKS_2, SHIPWRECK and 30 more); asks for DLC
>
> The script has 8,970 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: SNOW_LEAVES = 34, GRASS_PATCH = 709, WILD_CAMEL = 835, ZEBRA = 65, GOAT = 594, ORANGE_BUSH = 59, DESERT_TREE_B = 351, DESERT_TREE_A = 351, IBEX = 65, COW = 594, SNOW_TREE_A = 413, JUNK_SHIP = 15, OUTLAW = 158, PERCH = 53, M_LUMBERJACK = 123, F_LUMBERJACK = 218, RND_AVAILABLE, CONQUERORS_CD, USERPATCH_1.4, USERPATCH_1.5, HD_EDITION_BASE, HD_EDITION_DLC, WOLOLOKINGDOMS, DLC_NO_WK, and 2 more.
>
> The last lines:
> ```rms
>   zone 3
>   other_zone_avoidance_distance 8
>   land_id 31
> }
> end_random
>
> start_random
>   percent_chance  25
> create_land
> {
>   terrain_type WATER
>   start_random
>     percent_chance 50
>       land_percent      1
>     percent_chance 50
>        land_percent     2
>     percent_chance  0
>       land_percent      3
>     percent_chance  0
>        land_percent     4
>     percent_chance  0
>        land_percent     5
>   end_random
>   zone 4
>   other_zone_avoidance_distance 8
>   land_id 41
> }
> end_random
>
> start_random
>   percent_chance  25
> create_land
> {
>   terrain_type WATER
>   start_random
>     percent_chance 50
>       land_percent      1
>     percent_chance 50
>        land_percent     2
>     percent_chance  0
>       land_percent      3
>     percent_chance  0
>        land_percent     4
>     percent_chance  0
>        land_percent     5
>   end_random
>   zone 5
>   other_zone_avoidance_distance 8
>   land_id 51
> }
> end_random
> ```
>
> Write chapter 2 of 4, and only that: ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: hills; cliffs; 18 patches of ground (DIRT, GRASS, DIRT_SNOW, DIRT2, GRASS2, SNOW and 7 more); roads; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 1 more
> Close every block that you open.

**Vitruvius:** > *[Map of 5,436 characters, whole in the lesson itself.]*

---

### 248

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
> 35. LAND_GENERATION: 10 other lands (part 10)
> 36. LAND_GENERATION: 10 other lands (part 11)
> 37. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_C
> 38. LAND_GENERATION: 10 other lands (part 12)
> 39. LAND_GENERATION: 10 other lands (part 13)
> 40. LAND_GENERATION: 10 other lands (part 14)
> 41. LAND_GENERATION: 10 other lands (part 15)
> 42. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_D
> 43. LAND_GENERATION: 10 other lands (part 16)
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
> The script has 232,296 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_C`.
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
> 			land_position rnd(40,42) 37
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
> 			land_position rnd(40,42) 39
> 			land_id 500
> 		}
> ```
>
> Write chapter 39 of 78, and only that: LAND_GENERATION: 10 other lands (part 13)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,528 characters, whole in the lesson itself.]*

---

### 249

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
> 9. OBJECTS_GENERATION: 26 objects
> 10. OBJECTS_GENERATION: 18 objects
>
> The script has 19,450 characters so far and stands in no section yet. Still open: `elseif AUTUMN_MAP`.
>
> Names that exist: BIRD_TYPE_E = 816, BIRD_TYPE_D = 1056, BIRD_TYPE_C = 816, BIRD_TYPE_B = 816, BIRD_TYPE_A = 96, GREAT_FISH_TYPE = 61, STANDARD_FISH_TYPE = 455, COMMON_CROCODILE = 1031, SWAMP_PREDATOR = 1031, SWAMP_FORAGE = 59, SWAMP_FISH = 1141, OTHER_NEUTRAL_PREDATOR = 812, OTHER_NEUTRAL_DEER = 65, OTHER_NEUTRAL_SHEEP = 833, OTHER_NEUTRAL_BOAR = 1139, OTHER_NEUTRAL_FORAGE = 1059, LOWLAND_PREDATOR = 1135, LOWLAND_DEER = 65, LOWLAND_SHEEP = 1142, LOWLAND_BOAR = 1301, LOWLAND_FORAGE = 1059, HILL_DEER = 1019, HILL_PREDATOR = 1135, HILL_SHEEP = 1060, NEUTRAL_PREDATOR = 1137, NEUTRAL_DEER = 65, NEUTRAL_SHEEP = 833, NEUTRAL_BOAR = 1139, PLAYER_DEER = 65, PLAYER_SHEEP = 1142, PLAYER_BOAR = 822, COMMON_FORAGE = 59, LOWLAND_STRAGGELR_C = 1053, LOWLAND_STRAGGELR_B = 1717, LOWLAND_STRAGGELR_A = 349, HILL_TOP_TREE = 1323, HILL_TREE = 1250, COMMON_STRAGGELR_C = 1717, COMMON_STRAGGELR_B = 350, COMMON_STRAGGELR_A = 1248, SWAMP_LAYER_5 = 90, SWAMP_LAYER_4 = 96, SWAMP_LAYER_3 = 111, SWAMP_LAYER_2 = 76, SWAMP_LAYER_1 = 111, NEUTRAL_LAYER_2 = 71, NEUTRAL_LAYER_1 = 3, PLAYER_LAND_LAYER_5 = 77, PLAYER_LAND_LAYER_4 = 3, PLAYER_LAND_LAYER_3 = 100, PLAYER_LAND_LAYER_2 = 12, PLAYER_LAND_LAYER_1 = 71, HILL_TOP_LAYER = 81, HILL_MED_LAYER = 70, MAP_BASE_LAYER_2 = 5, MAP_BASE_LAYER_1 = 71, SWAMP_FILLER_TREE = 1248, SWAMP_FOREST_UPGRADE = 1053, MAP_BASE_FOREST = 110, NEUTRAL_LAND_FOREST = 19, PLAYER_LAND_FOREST = 104, LOW_MAP_BASE_TERRAIN = 100, SANDBANK_TERRAIN = 107, SHALLOWS_TYPE = 4, HILL_TERRAIN = 11, NEUTRAL_LAND_TERRAIN = 0, PLAYER_LAND_TERRAIN = 5, MAP_BASE_TERRAIN = 9, ASIAN_MAP, and 7 more.
>
> The last lines:
> ```rms
> #const PLAYER_LAND_LAYER_1 71	/* underbrush */
> #const PLAYER_LAND_LAYER_2 12	/* grass 2 */
> #const PLAYER_LAND_LAYER_3 100	/* drygrass */
> #const PLAYER_LAND_LAYER_4 3	/* dirt 3 */
> #const PLAYER_LAND_LAYER_5 77	/* underbrush jungle */
> #const NEUTRAL_LAYER_1 3	/* dirt 3 */
> #const NEUTRAL_LAYER_2 71	/* underbrush */
> #const SWAMP_LAYER_1 111	/* muddy swamp */
> #const SWAMP_LAYER_2 76	/* mud */
> #const SWAMP_LAYER_3 111	/* muddy swamp */
> #const SWAMP_LAYER_4 96	/* brown water */
> #const SWAMP_LAYER_5 90	/* reed shallows */
>
> #const COMMON_STRAGGELR_A 1248	/* autumn oak */
> #const COMMON_STRAGGELR_B 350	/* pine */
> #const COMMON_STRAGGELR_C 1717	/* birch */
> #const HILL_TREE 1250	/* dead tree */
> #const HILL_TOP_TREE 1323	/* rock2 */
> #const LOWLAND_STRAGGELR_A 349	/* oak */
> #const LOWLAND_STRAGGELR_B 1717	/* birch */
> #const LOWLAND_STRAGGELR_C 1053	/* bush */
>
> #const COMMON_FORAGE 59 /* berries */
> ```
>
> Write chapter 4 of 10, and only that: before the first section: 175 names (PLAYER_BOAR, PLAYER_SHEEP, PLAYER_DEER, NEUTRAL_BOAR and 72 more); asks for ASIAN_MAP
> Close every block that you open.

**Vitruvius:** > *[Map of 7,098 characters, whole in the lesson itself.]*

---

### 250

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Mountain Pass: snow strong, snow and snow light. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 63 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 30 more); 1 change to the game with `effect_amount`; 9 other lands; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, 1_PLAYER_GAME and 15 more
> 2. TERRAIN_GENERATION and CONNECTION_GENERATION: 31 patches of ground (SNOW_STRONG, SNOW, SNOW_LIGHT, SPAWN_TERRAIN, MOUNTAIN_FOREST, SPAWN_FOREST and 3 more); roads
> 3. OBJECTS_GENERATION: 12 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, PRELIMINARIES and 8 more); 9 objects (PLACEHOLDER_GENERIC, TREE_PINE); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 1 more
> 4. OBJECTS_GENERATION: 4 objects (FORAGE_BUSH, PLACEHOLDER_GENERIC, GOLD); asks for INFINITE_RESOURCES
> 5. OBJECTS_GENERATION: 4 objects (GOLD, PLACEHOLDER_GENERIC, STONE)
> 6. OBJECTS_GENERATION: 3 objects
> 7. OBJECTS_GENERATION: 4 names
>
> Write chapter 1 of 7, and only that: PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 63 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 30 more); 1 change to the game with `effect_amount`; 9 other lands; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, 1_PLAYER_GAME and 15 more
> Close every block that you open.

**Vitruvius:** > *[Map of 4,736 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - a block `{ }` or a lot `start_random` is left open at the end: the chapter was cut off or not closed
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 4,737 characters, whole in the lesson itself.]*

---

### 251

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Arabia: snow, water shallow and snow light. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 100 names (MAPSCALE_MODIFIER, COLLAPSE, PALAEARCTIC_EUROPE_MEDITERRANEAN, THEME_SELECTION and 27 more); asks for ANTIQUITY_MODE, THEME_SELECTION, RND_SPAWN_FOREST_NEAR, RND_SPAWN_FOREST_FEW and 7 more
> 2. before the first section: 52 names (GOODBYE_PONDS, RND_SPAWN_PONDS_NONE, RND_SPAWN_PONDS_ONE, RND_SPAWN_PONDS_TWO and 40 more); asks for GOODBYE_PONDS, EMPIRE_WARS_MODE, RND_SPAWN_FOREST_FEW, EXTREME_ELEVATION and 1 more
> 3. before the first section: 211 names (STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN, SPAWN_TERRAIN and 27 more); asks for OVERWRITES, MAP_CONSTANTS, AFROTROPICAL_TROPICAL, NEOTROPICAL_TROPICAL and 6 more
> 4. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 40 names (CONFINED_INCREASE, SPAWN_ELEVATION_TILES, SPAWN_ELEVATION_CLUMPS, BASE_ELEVATION_TILES and 5 more); 1 change to the game with `effect_amount`; the lands of the players; 1 other land; hills; asks for CONFINED_SETUP, DEBUG_MODE, RND_SPAWN_FOREST_NEAR, RND_SPAWN_FOREST_MEDIUM and 33 more
> 5. TERRAIN_GENERATION: 24 names (PLAYER_FOREST_CLUMPS, PLAYER_FOREST_BASE_COUNT, PLAYER_FOREST_TILES, PLAYER_FOREST_AVOIDANCE and 7 more); 49 patches of ground (FOREST_PLACEHOLDER, WATER_SHALLOW, STRAGGLER_FOREST, STRAGGLER_FOREST_VARIATION, BASE_FOREST, BASE_FOREST_VARIATION_A and 8 more); asks for RND_GLOBAL_FOREST_SIZE_SMALL, RND_GLOBAL_FOREST_SIZE_MEDIUM, RND_GLOBAL_FOREST_SIZE_LARGE, RND_GLOBAL_FOREST_AMOUNT_FEW and 25 more
> 6. OBJECTS_GENERATION: remarks and small settings
> 7. OBJECTS_GENERATION: 31 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, GOLD_ADDITIONAL_PLACEMENT_ID and 23 more); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, 2_PLAYER_GAME and 5 more
> 8. OBJECTS_GENERATION: 2 names
> 9. OBJECTS_GENERATION: 3 objects
>
> The script has 10,925 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: PALAEARCTIC_EUROPE_TEMPERATE, PALAEARCTIC_MIDDLE_EAST_DESERT, PALAEARCTIC_ASIA_TEMPERATE, INDOMALAYAN_TROPICAL, NEARCTIC_TEMPERATE, NEOTROPICAL_TROPICAL, AFROTROPICAL_TROPICAL, PALAEARCTIC_EUROPE_MEDITERRANEAN, RND_GLOBAL_ENIGMA_CARPETS, RND_GLOBAL_ENIGMA_SIGN, RND_GLOBAL_ENIGMA_GALLOW, RND_GLOBAL_ENIGMA_WELL, RND_GLOBAL_ENIGMA_TRADER, RND_GLOBAL_OBSTACLE_MANY, RND_GLOBAL_OBSTACLE_NORMAL, RND_GLOBAL_OBSTACLE_FEW, RND_GLOBAL_OBSTACLE_NONE, RND_GLOBAL_WILDLIFE_CLUSTER_ABUNDANT, RND_GLOBAL_WILDLIFE_CLUSTER_MANY, RND_GLOBAL_WILDLIFE_CLUSTER_NORMAL, RND_GLOBAL_WILDLIFE_CLUSTER_FEW, RND_GLOBAL_WILDLIFE_NUMBER_ABUNDANT, RND_GLOBAL_WILDLIFE_NUMBER_MANY, RND_GLOBAL_WILDLIFE_NUMBER_NORMAL, and 51 more.
>
> The last lines:
> ```rms
> 	percent_chance 2 #define RND_GLOBAL_WILDLIFE_NUMBER_ABUNDANT
> end_random
>
> start_random
> 	percent_chance 13 #define RND_GLOBAL_WILDLIFE_CLUSTER_FEW
> 	percent_chance 75 #define RND_GLOBAL_WILDLIFE_CLUSTER_NORMAL
> 	percent_chance 10 #define RND_GLOBAL_WILDLIFE_CLUSTER_MANY
> 	percent_chance 2 #define RND_GLOBAL_WILDLIFE_CLUSTER_ABUNDANT
> end_random
>
> start_random
> 	percent_chance 80 #define RND_GLOBAL_OBSTACLE_NONE
> 	percent_chance 12 #define RND_GLOBAL_OBSTACLE_FEW
> 	percent_chance 6 #define RND_GLOBAL_OBSTACLE_NORMAL
> 	percent_chance 2 #define RND_GLOBAL_OBSTACLE_MANY
> end_random
>
> if PALAEARCTIC_MIDDLE_EAST_DESERT
> 	start_random
> 		percent_chance 1 #define RND_GLOBAL_ENIGMA_TRADER
> 		percent_chance 1 #define RND_GLOBAL_ENIGMA_WELL
> 		percent_chance 1 #define RND_GLOBAL_ENIGMA_GALLOW
> 		percent_chance 1 #define RND_GLOBAL_ENIGMA_SIGN
> 		percent_chance 1 #define RND_GLOBAL_ENIGMA_CARPETS
> 	end_random
> endif
> ```
>
> Write chapter 3 of 9, and only that: before the first section: 211 names (STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN, SPAWN_TERRAIN and 27 more); asks for OVERWRITES, MAP_CONSTANTS, AFROTROPICAL_TROPICAL, NEOTROPICAL_TROPICAL and 6 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,851 characters, whole in the lesson itself.]*

---

### 252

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
> 17. LAND_GENERATION: 8 other lands (part 2)
> 18. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_A
> 19. LAND_GENERATION: 10 other lands
> 20. LAND_GENERATION: 5 other lands
> 21. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_B
> 22. LAND_GENERATION: 10 other lands (part 2)
> 23. LAND_GENERATION: 5 other lands (part 2)
> 24. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_C
> 25. LAND_GENERATION: 10 other lands (part 3)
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
> The script has 121,163 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: LARGE_MOUNTAIN_B, MOUNTAIN_TERRAIN = 32, MOUNTAIN_SIZE_JF, MOUNTAIN_SIZE_JE, MOUNTAIN_SIZE_JD, MOUNTAIN_SIZE_JC, MOUNTAIN_SIZE_JB, MOUNTAIN_SIZE_JA, MOUNTAIN_SIZE_IF, MOUNTAIN_SIZE_IE, MOUNTAIN_SIZE_ID, MOUNTAIN_SIZE_IC, MOUNTAIN_SIZE_IB, MOUNTAIN_SIZE_IA, MOUNTAIN_SIZE_HF, MOUNTAIN_SIZE_HE, MOUNTAIN_SIZE_HD, MOUNTAIN_SIZE_HC, MOUNTAIN_SIZE_HB, MOUNTAIN_SIZE_HA, MOUNTAIN_SIZE_GF, MOUNTAIN_SIZE_GE, MOUNTAIN_SIZE_GD, MOUNTAIN_SIZE_GC, and 879 more.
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
> 			land_position rnd(48,52) 94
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
> 			land_position rnd(48,52) 98
> 			land_id 500
> 		}
> 	endif
> ```
>
> Write chapter 21 of 78, and only that: LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_B
> Close every block that you open.

**Vitruvius:** > *[Map of 6,547 characters, whole in the lesson itself.]*

---

### 253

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
> 8. ELEVATION_GENERATION and CLIFF_GENERATION: 6 names
> 9. TERRAIN_GENERATION: 40 patches of ground
> 10. TERRAIN_GENERATION: 68 patches of ground
> 11. OBJECTS_GENERATION: 40 names
> 12. OBJECTS_GENERATION: 3 objects
> 13. OBJECTS_GENERATION: 6 names
>
> The script has 7,168 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: CIRCLE_TERRAIN_EDGE = 89, BASE_TERRAIN = 100, COLLAPSE, CONFINED_INCREASE = 1, WATER_NONE, RELIC_TERRAIN = 100, STRAGGLER_TERRAIN = 100, PREDATOR_TERRAIN = 100, STONE_ADDITIONAL_TERRAIN = 100, STONE_SECONDARY_TERRAIN = 76, GOLD_ADDITIONAL_TERRAIN = 100, GOLD_TERTIARY_TERRAIN = 100, GOLD_SECONDARY_TERRAIN = 76, MARKET_TERRAIN = 78, CIRCLE_TERRAIN_VARIATION = 10, CIRCLE_TERRAIN = 19, MIDDLE_BLEND_G = 8, MIDDLE_BLEND_F = 7, MIDDLE_BLEND_E = 31, MIDDLE_BLEND_D = 78, MIDDLE_BLEND_C = 5, MIDDLE_BLEND_B = 100, MIDDLE_BLEND_A = 29, MIDDLE_TERRAIN = 76, and 23 more.
>
> The last lines:
> ```rms
> 		#const MIDDLE_BLEND_F 7
> 		#const MIDDLE_BLEND_G 8
>
> 		#const CIRCLE_TERRAIN 19
> 		#const CIRCLE_TERRAIN_VARIATION 10
> 		#const CIRCLE_TERRAIN_EDGE 89
>
> 		#const MARKET_TERRAIN 78
>
> 		#const GOLD_SECONDARY_TERRAIN 76
> 		#const GOLD_TERTIARY_TERRAIN 100
> 		#const GOLD_ADDITIONAL_TERRAIN 100
> 		#const STONE_SECONDARY_TERRAIN 76
> 		#const STONE_ADDITIONAL_TERRAIN 100
> 		#const PREDATOR_TERRAIN 100
> 		#const STRAGGLER_TERRAIN 100
> 		#const RELIC_TERRAIN 100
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
> 	#define WATER_NONE
> 	#include_drs includes/water_preset.inc
> 	water_definition WATER_PRESET
>
> 	random_placement
> 	ai_info_map_type ARENA 0 0
>
> 	if CONFINED_SETUP
> 		#const CONFINED_INCREASE 1.2
> 	else
> 		#const CONFINED_INCREASE 1
> 	endif
> ```
>
> Write chapter 3 of 13, and only that: LAND_GENERATION: 32 names (CIRCLE_TILES, CIRCLE_BASE, CIRCLE_CLUMPING, CIRCLE_AVOIDANCE and 2 more); 21 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 11 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,477 characters, whole in the lesson itself.]*

---

### 254

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Amazon Tunnel: desert.
>
> The table of contents:
> 1. PLAYER_SETUP: 28 names (PH_MEDISOUTH, PH_TROPHICALSOUTH, AMAZTUN_PFOR2, AMAZTUN_TINYPFOR2 and 9 more); asks for ANTIQUITY_MODE, 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP and 13 more
> 2. LAND_GENERATION and TERRAIN_GENERATION: the lands of the players; 6 other lands; 22 patches of ground (WOODIES, LAYER_B, LAYER_C, LAYER_E); asks for AMAZTUN_TINYPFOR2
> 3. TERRAIN_GENERATION: 3 names (AMAZTUN_RANDFOREST); 44 patches of ground (LAYER_F, WOODIES_B, LAYER_C); asks for AMAZTUN_PFOR2, AMAZTUN_PFOR21, AMAZTUN_PFOR3, AMAZTUN_PFOR22 and 6 more
> 4. OBJECTS_GENERATION and ELEVATION_GENERATION and CONNECTION_GENERATION: 28 names (BLANKOBJECT, LAYER_D, GNR_NORMALTC, GNR_STARTVILLS and 24 more); hills; 9 patches of ground (LAYER_C, LAYER_B, LAYER_E, LAYER_A); roads; 7 objects (BLANKOBJECT, GOLD, STONE, RELIC); asks for INFINITE_RESOURCES, 2_PLAYER_GAME, TINY_MAP, SMALL_MAP and 6 more
>
> Write chapter 1 of 4, and only that: PLAYER_SETUP: 28 names (PH_MEDISOUTH, PH_TROPHICALSOUTH, AMAZTUN_PFOR2, AMAZTUN_TINYPFOR2 and 9 more); asks for ANTIQUITY_MODE, 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP and 13 more
> Close every block that you open.

**Vitruvius:** ```rms
/* The Amazon Tunnel 2023 */
/* updated for ANTIQUITY_MODE November 2023 */

/* PH SEASONS */
if ANTIQUITY_MODE
	#define PH_MEDISOUTH
else 
	#define PH_TROPHICALSOUTH
endif
#include_drs F_seasons.inc

/* ****************************************************** */
<PLAYER_SETUP>
  grouped_by_team
  ai_info_map_type BLACK_FOREST 0 0 0


/* ****************************************************** */




/* defining AMAZTUN_FFA */


if 1_PLAYER_GAME
elseif 2_PLAYER_GAME
	#define AMAZTUN_PFOR2
	if TINY_MAP
	#define AMAZTUN_TINYPFOR2
	endif
elseif 3_PLAYER_GAME
	if 1_TEAM_GAME
	#define AMAZTUN_PFOR21
	else
			#define AMAZTUN_FFA 
			#define AMAZTUN_PFOR3
	endif
elseif 4_PLAYER_GAME
	if 2_TEAM_GAME
			#define POS_2V2
			#define AMAZTUN_PFOR22
	elseif 1_TEAM_GAME
		if TEAM1_SIZE3
		elseif TEAM2_SIZE3
		else
			#define AMAZTUN_FFA 
		endif
	else
			#define AMAZTUN_FFA 
	endif
elseif 5_PLAYER_GAME
	if 2_TEAM_GAME
		if TEAM1_SIZE3
			#define AMAZTUN_PFOR32
		elseif TEAM2_SIZE3
			#define AMAZTUN_PFOR32
		else
			#define AMAZTUN_FFA 
		endif
	else
			#define AMAZTUN_FFA 
	endif
elseif 6_PLAYER_GAME
	if 2_TEAM_GAME
		if TEAM0_SIZE0
			if TEAM1_SIZE3
				#define AMAZTUN_PFOR33
			elseif TEAM2_SIZE3
				#define AMAZTUN_PFOR33
			elseif TEAM1_SIZE4
			elseif TEAM2_SIZE4
			else
			#define AMAZTUN_FFA 
			endif
		else
			#define AMAZTUN_FFA 
		endif
	else
			#define AMAZTUN_FFA 
	endif
elseif 7_PLAYER_GAME
	if 2_TEAM_GAME
		if TEAM1_SIZE4
				#define AMAZTUN_PFOR43
		elseif TEAM2_SIZE4
				#define AMAZTUN_PFOR43
		else
			#define AMAZTUN_FFA 
		endif
	else
			#define AMAZTUN_FFA 
	endif
elseif 8_PLAYER_GAME
	if 2_TEAM_GAME
		if TEAM1_SIZE4
				#define AMAZTUN_PFOR44
		elseif TEAM2_SIZE4
				#define AMAZTUN_PFOR44
		else
			#define AMAZTUN_FFA 
		endif
	else
			#define AMAZTUN_FFA 
	endif
else 

endif
```

---

### 255

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Dingos: grass2, grass and med water, with pinetree, oaktree and turkey.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION: 2 names (ASIAN_MAP, ALPINE_MAP); the lands of the players; 1 other land; 22 patches of ground (MED_WATER, DEEP_WATER, WATER, PINE_FOREST, FOREST, GRASS3 and 5 more); asks for ASIAN_MAP, ALPINE_MAP
> 2. OBJECTS_GENERATION: 27 objects (TOWN_CENTER, VILLAGER, RELIC, KING, CASTLE, GOLD and 5 more); asks for REGICIDE, TROPICAL_MAP, TINY_MAP, SMALL_MAP and 4 more
> 3. ELEVATION_GENERATION: hills; 35 objects (STONE, PALMTREE, PINETREE, BAMBOO_TREE, OAKTREE, SNOWPINETREE and 15 more); asks for HUGE_MAP, GIGANTIC_MAP, DESERT_MAP, ALPINE_MAP and 3 more
> 4. CLIFF_GENERATION and CONNECTION_GENERATION: cliffs; roads
>
> The script has 19,988 characters so far and stands in <ELEVATION_GENERATION>. No `if` is open.
>
> Names that exist: ALPINE_MAP, ASIAN_MAP.
>
> The last lines:
> ```rms
>   set_gaia_object_only
> }
>
> create_object MARLIN1
> {
>   number_of_groups                      5
>   number_of_objects                     1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement        10
>   max_distance_to_other_zones         7
> }
>
> create_object MARLIN2
> {
>   number_of_groups                      5
>   number_of_objects                     1
>   set_scaling_to_map_size
>   set_gaia_object_only
>   min_distance_group_placement        10
>   max_distance_to_other_zones         7
> }
>
> /* ****************************************************** */
>
> <ELEVATION_GENERATION>
>
> create_elevation        7
> {
> if ALPINE_MAP
>   base_terrain                GRASS2
> elseif ASIAN_MAP
>   base_terrain                GRASS2
> else
>   base_terrain                GRASS
> endif
>   number_of_clumps 		14
>   number_of_tiles 		2000
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
>
> Write chapter 4 of 4, and only that: CLIFF_GENERATION and CONNECTION_GENERATION: cliffs; roads
> Close every block that you open.

**Vitruvius:** ```rms
<CLIFF_GENERATION>

min_number_of_cliffs 5
max_number_of_cliffs 8
min_length_of_cliff  4
max_length_of_cliff  10
cliff_curliness      10
min_distance_cliffs  3     


/* ****************************************************** */
<CONNECTION_GENERATION>
create_connect_all_players_land
{
  replace_terrain WATER         SHALLOW
  replace_terrain MED_WATER         SHALLOW
  replace_terrain DEEP_WATER         SHALLOW
  terrain_cost    WATER         7
  terrain_cost    MED_WATER     9
  terrain_cost    DEEP_WATER    15
  terrain_cost    FOREST        7
  terrain_cost    BAMBOO        7
  terrain_cost    PALM_DESERT   7
  terrain_cost    PINE_FOREST   7
  terrain_cost    SHALLOW       3
  terrain_cost    DESERT        1
  terrain_cost    DIRT2         2
  terrain_cost    DIRT3         3
  terrain_cost    GRASS         2
  terrain_cost    GRASS2        2
  terrain_cost    GRASS3        2
  terrain_cost    BEACH         7
  terrain_size    WATER         3       1
  terrain_size    MED_WATER     3       1
  terrain_size    DEEP_WATER    3       1
  terrain_size    GRASS2        0       0
  terrain_size    GRASS3        0       0
  terrain_size    GRASS         0       0
  terrain_size    FOREST        0       0
  terrain_size    BAMBOO        0       0
  terrain_size    PINE_FOREST   0       0
  terrain_size    PALM_DESERT   0       0
  terrain_size    DESERT        0       0
  terrain_size    DIRT2         0       0
  terrain_size    DIRT3         0       0
}
```

---

### 256

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Islands, with oysters. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 9 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP and LAND_GENERATION: 17 names (PH_SPRING, PH_ALPINE, PH_DESERT, PH_AFRICAN_E and 6 more); the lands of the players; 11 other lands; asks for ANTIQUITY_MODE, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 4 more
2. TERRAIN_GENERATION: 2 names (ICY_SHORE, WMASK_VODA); 3 other lands; 30 patches of ground (LAYER_C, VODA, LAYER_B); asks for LUDIKRIS_MAP, PH_FROZEN
3. TERRAIN_GENERATION: 18 names (ISL_PERPLAYERFOREST2, ISL_MIDISLANDSWOOD, ISL_PERPLAYERFOREST3, ISL_PERPLAYERFOREST4 and 5 more); 35 patches of ground (WOODIES, LAYER_C, LAYER_A); asks for 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME, SMALL_MAP and 14 more
4. TERRAIN_GENERATION: 41 patches of ground (LAYER_A, LAYER_C, WOODIES); asks for ISL_PERPLAYERFOREST5, ISL_PERPLAYERFOREST6
5. TERRAIN_GENERATION: 41 patches of ground (LAYER_A, LAYER_C, WOODIES); asks for ISL_PERPLAYERFOREST7, ISL_PERPLAYERFOREST8
6. TERRAIN_GENERATION: 41 patches of ground (LAYER_C, WOODIES, LAYER_A); asks for ISL_PERPLAYERFOREST8B
7. TERRAIN_GENERATION: 34 patches of ground (WOODIES, LAYER_A, LAYER_C, LAYER_B, LAYER_E, LAYER_F)
8. OBJECTS_GENERATION: 32 names (GNR_NORMALTC, GNR_STARTVILLS, GNR_CLASSICSCOUT, GNR_GIVERELICS and 28 more); 11 objects (STONE, GOLD, RELIC, OYSTERS); asks for TINY_MAP, LUDIKRIS_MAP, INFINITE_RESOURCES, GNR_SPLITSTARTSTONES and 3 more
9. OBJECTS_GENERATION: 22 objects (GOLD, STONE); asks for MEDIUM_MAP, INFINITE_RESOURCES, LARGE_MAP, HUGE_MAP and 2 more

---

### 257

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Northern Isles: snow light, with wall and monastery. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 35 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 3 names (THEME_COLD, COLLAPSE, NOMAD_UNIT)
2. before the first section: 31 names (PREDATOR_A, PREDATOR_B, LUMBERJACK_TERRAIN, BEACH_TERRAIN and 27 more); asks for OVERWRITES, MAP_CONSTANTS
3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
7. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
12. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players; 1 other land; hills; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
13. TERRAIN_GENERATION: 3 names (DYNAMIC_SIZE, ENABLE_AVOIDANCE, AVOID_SPAWN_SPECIFIC); 38 patches of ground (WATER_A, EDGE_TERRAIN, PLACEHOLDER_TERRAIN, SPAWN_TERRAIN); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 5 more
14. TERRAIN_GENERATION: 45 names (ONE_GENERATION, TWO_GENERATION, THREE_GENERATION, FOUR_GENERATION and 6 more); 24 patches of ground (REPLACE_A, REPLACE_B, REPLACE_C, REPLACE_D, REPLACE_E, REPLACE_F and 3 more); asks for SECURE_FOREST, 1_PLAYER_GAME, 2_PLAYER_GAME, 3_PLAYER_GAME and 24 more
15. TERRAIN_GENERATION: 48 patches of ground (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
16. TERRAIN_GENERATION: 9 patches of ground (SPAWN_FOREST); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 9 more
17. TERRAIN_GENERATION: 54 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
18. TERRAIN_GENERATION: 64 patches of ground (SPAWN_TERRAIN, SPAWN_FOREST_VARIATION_A, SPAWN_FOREST_VARIATION_B, SPAWN_BLEND_A, SPAWN_BLEND_B, SPAWN_BLEND_C and 6 more)
19. CONNECTION_GENERATION: roads
20. OBJECTS_GENERATION: remarks and small settings
21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
22. OBJECTS_GENERATION: 24 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 8 more
23. OBJECTS_GENERATION: 47 objects (PH_GENERIC_OFF, EW_REVEALER); asks for EW_DARK
24. OBJECTS_GENERATION: 19 objects (PH_GENERIC_ON, PH_GENERIC_OFF, WALL, CORNER_PIECE, PH_LAND_ON, PH_LAND_OFF and 1 more); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 9 more
25. OBJECTS_GENERATION: 6 names (GENERATE_HUT_A, GENERATE_HUT_B, GENERATE_HUT_C, GENERATE_HUT_D and 2 more); 20 objects (PH_GENERIC_ON, S_STRAGGLER, AFRICANHUT_A, AFRICANHUT_B, AFRICANHUT_D, AFRICANHUT_E and 5 more); asks for DEATH_MATCH, INFINITE_RESOURCES, EW_FEUDAL, EMPIRE_WARS and 8 more
26. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL
27. OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, STONE, GOLD); asks for CLOSE_PROXIMITY, DEBUG_MODE, EW_FEUDAL
28. OBJECTS_GENERATION: 4 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D); 30 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A, UNGULATE_B, UNGULATE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 13 more
29. OBJECTS_GENERATION: 11 objects (PREDATOR_A, O_STRAGGLER, RELIC, GOLD, STONE, NERITIC_A and 1 more); asks for DEATH_MATCH, NOMAD_START, LEGACY_RELICS, TINY_MAP and 8 more
30. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 2 objects (TREE_REEDS)
31. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
32. OBJECTS_GENERATION: 12 objects (FARM, PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON); asks for EW_FEUDAL, ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN and 1 more
33. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
34. OBJECTS_GENERATION: 1 name (AESTHETICS); 12 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 4 more); asks for AESTHETICS, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 4 more
35. OBJECTS_GENERATION: 4 objects (RELIC, OYSTERS); asks for BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME, 3_PLAYER_GAME and 13 more

---

[Next page](great_v1_18.md)
