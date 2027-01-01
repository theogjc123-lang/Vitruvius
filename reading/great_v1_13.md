# Giant maps, chapter by chapter, page 13 of 30

### 185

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
> 40. LAND_GENERATION: 10 other lands (part 14)
> 41. LAND_GENERATION: 10 other lands (part 15)
> 42. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_D
> 43. LAND_GENERATION: 10 other lands (part 16)
> 44. LAND_GENERATION: 10 other lands (part 17)
> 45. LAND_GENERATION: 10 other lands (part 18)
> 46. LAND_GENERATION: 10 other lands (part 19)
> 47. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_E
> 48. LAND_GENERATION: 10 other lands (part 20)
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
> The script has 264,972 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_D`.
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
> 			land_position rnd(51,52) 37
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
> 			land_position rnd(51,52) 39
> 			land_id 500
> 		}
> ```
>
> Write chapter 44 of 78, and only that: LAND_GENERATION: 10 other lands (part 17)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,528 characters, whole in the lesson itself.]*

---

### 186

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
> 12. OBJECTS_GENERATION: 31 objects (SKELETON, GOODSIES, BROKENCARTIE, SNOWPINETREE, GUARD_TOWER, STRANGETRADE and 3 more)
> 13. OBJECTS_GENERATION: 30 objects (MAP_REVEALER, PEKNASOCHA, SKELETON, GOODSIES, BROKENCARTIE, SNOWPINETREE and 3 more)
> 14. OBJECTS_GENERATION: 29 objects (STRANGETRADE, MAP_REVEALER, STRANGETORCH, PEKNASOCHA, SKELETON, GOODSIES and 3 more); asks for ACTIVATE_TRADE_SMALL
> 15. OBJECTS_GENERATION: 26 objects (BROKENCARTIE, SNOWPINETREE, GUARD_TOWER, STRANGETRADE, MAP_REVEALER, STRANGETORCH and 3 more)
> 16. OBJECTS_GENERATION: 27 objects (STRANGETRADE, MAP_REVEALER, STRANGETORCH, PEKNASOCHA, SKELETON, GOODSIES and 3 more); asks for ACTIVATE_TRADE_MEDIUM
> 17. OBJECTS_GENERATION: 5 names (ACTIVATE_MIL_SMALL, ACTIVATE_MIL_MEDIUM); 28 objects (SKELETON, GOODSIES, BROKENCARTIE, SNOWPINETREE, GUARD_TOWER, STRANGETRADE and 7 more); asks for MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM
> 18. OBJECTS_GENERATION: 32 objects (STABLE, MAP_REVEALER, FLAG_A, SKELETON, PEKNASOCHA, BARRACKS and 4 more)
> 19. OBJECTS_GENERATION: 31 objects (MRLEGGO, STABLE, MAP_REVEALER, FLAG_A, SKELETON, PEKNASOCHA and 4 more)
> 20. OBJECTS_GENERATION: 30 objects (SNOWPINETREE, GUARD_TOWER, MRLEGGO, ARCHERY_RANGE, MAP_REVEALER, FLAG_A and 4 more); asks for ACTIVATE_MIL_SMALL
> 21. OBJECTS_GENERATION: 28 objects
> 22. OBJECTS_GENERATION: 29 objects
> 23. OBJECTS_GENERATION: 27 objects
>
> The script has 94,856 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: ECOCAMPTERRAIN = 6, ACTIVATE_TRADE_MEDIUM, STRANGETORCH = 1377, PEKNASOCHA = 1279, GOODSIES = 1321, BROKENCARTIE = 858, STRANGETRADE = 1647, ACTIVATE_TRADE_SMALL, TEMPOBJECT = 278, BRCAMPS_ECOGRASS2, BLANKOBJECT = 647, SOMEBARRELS = 1330, NICEPAV_C = 626, NICEPAV_B = 625, NICEPAV_A = 624, NOVASOCHA = 1279, GUARD_BATTLEELEPHANT = 1132, GUARD_KARAMBIT = 1123, GUARD_AMAZONARCHER = 850, GUARD_AMAZONWARRIOR = 825, MRJAYAVIRA = 1164, MRGAJAH = 1157, MRYEKUNO = 1064, MSYODIT = 1066, and 35 more.
>
> Actor areas that are taken: 90 (STRANGETRADE), 92 (MAP_REVEALER), 91 (STRANGETORCH), 93 (MAP_REVEALER), 100 (STRANGETRADE), 102 (MAP_REVEALER), 101 (STRANGETORCH), 103 (MAP_REVEALER), 110 (STRANGETRADE), 112 (MAP_REVEALER), 111 (STRANGETORCH), 113 (MAP_REVEALER), 120 (STRANGETRADE), 122 (MAP_REVEALER), 121 (STRANGETORCH), 123 (MAP_REVEALER), 130 (STRANGETRADE), 132 (MAP_REVEALER), 131 (STRANGETORCH), 133 (MAP_REVEALER).
>
> The last lines:
> ```rms
> }
>
> create_object BROKENCARTIE
> {
>   number_of_objects 1
>   number_of_groups 1
>   set_gaia_object_only
>   actor_area_to_place_in 133
>   terrain_to_place_on ECOCAMPTERRAIN
> }
>
> create_object SNOWPINETREE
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
> create_object SNOWPINETREE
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
> Write chapter 16 of 23, and only that: OBJECTS_GENERATION: 27 objects (STRANGETRADE, MAP_REVEALER, STRANGETORCH, PEKNASOCHA, SKELETON, GOODSIES and 3 more); asks for ACTIVATE_TRADE_MEDIUM
> Close every block that you open.

**Vitruvius:** > *[Map of 6,503 characters, whole in the lesson itself.]*

---

### 187

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Land Madness, in the Medi manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 4 names (THEME_MEDI, THEME_ASIAN, COLLAPSE, NOMAD_UNIT); asks for ANTIQUITY_MODE
> 2. before the first section: 48 names (LUMBERJACK_TERRAIN, BEACH_TERRAIN, SPAWN_FOREST, SPAWN_TERRAIN and 24 more); asks for OVERWRITES, MAP_CONSTANTS, THEME_MEDI
> 3. before the first section: 146 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 4. before the first section: 147 names (WATER_C, TERRAIN_SHALLOWS, TERRAIN_RESTRICT, TERRAIN_ROAD and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 10 more
> 5. before the first section: 143 names (HERDABLE_A, HERDABLE_B, UNGULATE_A, UNGULATE_B and 23 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
> 6. before the first section: 138 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_MANGROVE and 10 more
> 7. before the first section: 164 names
> 8. before the first section: 250 names
> 9. before the first section: 301 names
> 10. PLAYER_SETUP: 15 names
> 11. PLAYER_SETUP: 17 names
> 12. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players
> 13. TERRAIN_GENERATION: 1 name
> 14. TERRAIN_GENERATION: 73 patches of ground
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
> The script has 749 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: THEME_MEDI, NOMAD_UNIT, COLLAPSE, THEME_ASIAN.
>
> The last lines:
> ```rms
> /*
>
> 	Land Madness by Biz
> 	Modified and maintained by Chrazini
>
> 	Created: 03-08-2021
> 	Updated: 02-12-2021
>
> 	Version: 1.3
> 	BSV: 9.3.0
> 	Compatibility: Definitive Edition
>
> */
> /* updated for ANTIQUITY_MODE November 2023 */
>
>
>
>
>
> /* ------------------------------------------ */
> /* ------------ General Settings ------------ */
> /* ------------------------------------------ */
>
> 	if ANTIQUITY_MODE
> 		#define THEME_MEDI
> 	else
> 		#define THEME_ASIAN
> 	endif
>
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
> Write chapter 2 of 29, and only that: before the first section: 48 names (LUMBERJACK_TERRAIN, BEACH_TERRAIN, SPAWN_FOREST, SPAWN_TERRAIN and 24 more); asks for OVERWRITES, MAP_CONSTANTS, THEME_MEDI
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
	#define BALANCED_RELICS
	/* #define SAFE_LUREABLE */
	#define MINOR_UNGULATE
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
	if THEME_MEDI	
		#const LUMBERJACK_TERRAIN 76
		#const BEACH_TERRAIN 2

		#const SPAWN_FOREST 88
		#const SPAWN_TERRAIN 100

		#const BASE_FOREST 88
		#const BASE_FOREST_VARIATION 89
		#const BASE_FOREST_BLEND 76
		#const BASE_TERRAIN 100
		#const BASE_BLEND_A 9
		#const BASE_BLEND_B 76
		#const BASE_BLEND_C 5

		#const SURROUNDING_TERRAIN 5
		#const SURROUNDING_TERRAIN_BLEND_A 71
		#const SURROUNDING_TERRAIN_BLEND_B 76

		#const RING_TERRAIN 40
		#const RING_TERRAIN_BLEND 100
		#const EXTRA_BLEND 70

		#const STRAGGLER_FOREST 19

		#const MIDDLE_PLACEHOLDER 0
		#const MIDDLE_TERRAIN 70
	
	else
		#const LUMBERJACK_TERRAIN 76
		#const BEACH_TERRAIN 2

		#const SPAWN_FOREST 20
		#const SPAWN_TERRAIN 100

		#const BASE_FOREST 18
		#const BASE_FOREST_VARIATION 89
		#const BASE_FOREST_BLEND 76
		#const BASE_TERRAIN 100
		#const BASE_BLEND_A 9
		#const BASE_BLEND_B 76
		#const BASE_BLEND_C 5

		#const SURROUNDING_TERRAIN 5
		#const SURROUNDING_TERRAIN_BLEND_A 71
		#const SURROUNDING_TERRAIN_BLEND_B 76

		#const RING_TERRAIN 40
		#const RING_TERRAIN_BLEND 100
		#const EXTRA_BLEND 70

		#const STRAGGLER_FOREST 19

		#const MIDDLE_PLACEHOLDER 0
		#const MIDDLE_TERRAIN 70
	endif
endif

#define THEME_CONSTANTS
```

---

### 188

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Wi C Team Islands: dirt, grass2 and grass, with snapper, palmtree and pinetree.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION: 4 names (MEGARANDOM_MODE, DESERT_MAP, ALPINE_MAP, FROZEN_MAP); the lands of the players; 26 patches of ground (MED_WATER, DEEP_WATER, WATER, PALM_DESERT, PINE_FOREST, SNOW_FOREST and 9 more); asks for DESERT_MAP, ALPINE_MAP, FROZEN_MAP
> 2. OBJECTS_GENERATION: 8 names (STORMY_DOG, RELICCOOL, RELICFEW, RELICBAD and 4 more); 30 objects (PALMTREE, PINETREE, SNOWPINETREE, OAKTREE, DORADO, SNAPPER and 9 more); asks for DESERT_MAP, ALPINE_MAP, FROZEN_MAP, GOLDENHILL and 7 more
> 3. OBJECTS_GENERATION: 36 names (SCOUTS, SPEARMAN_, VEZICKA, MALAVEZICKA and 27 more); 16 objects (TOWN_CENTER, SCOUT, SPEARMAN, WATCH_TOWER, OUTPOST, VILLAGER and 7 more); asks for MEGARANDOM_MODE, SCOUTS, SPEARMAN_, VEZICKA and 33 more
> 4. ELEVATION_GENERATION: 28 names (APPLESROTTEN, APPLESHUGE, APPLESBIG, APPLESCOOL and 21 more); hills; 6 objects (FORAGE, GOLD, STONE); asks for DEATH_MATCH, APPLESHUGE, APPLESBIG, APPLESCOOL and 22 more
> 5. CLIFF_GENERATION and CONNECTION_GENERATION: cliffs; roads
>
> The script has 28,922 characters so far and stands in <ELEVATION_GENERATION>. No `if` is open.
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDALOT, GOLDLIKECRAP, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, and 44 more.
>
> The last lines:
> ```rms
>      endif
>      group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       20
>   max_distance_to_players       26
>   min_distance_group_placement  7
>   if LARGE_MAP
>   elseif HUGE_MAP
>   max_distance_to_other_zones  4
>   else
>   max_distance_to_other_zones  7
>   endif
> }
> endif
>
> /* ****************************************************** */
>
> /* 				END OF MEGARANDOM			     */
>
> /* ****************************************************** */
>
> endif
>
> <ELEVATION_GENERATION>
>
> create_elevation        7
> {
> if DESERT_MAP
>   base_terrain                DIRT
> elseif ALPINE_MAP
>   base_terrain                GRASS2
> elseif FROZEN_MAP
>   base_terrain                SNOW
> else
>   base_terrain                GRASS
> endif
>   number_of_clumps 		14
>   number_of_tiles 		1200
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
>
> Write chapter 5 of 5, and only that: CLIFF_GENERATION and CONNECTION_GENERATION: cliffs; roads
> Close every block that you open.

**Vitruvius:** ```rms
<CLIFF_GENERATION>

min_number_of_cliffs 3
max_number_of_cliffs 5
min_length_of_cliff  4
max_length_of_cliff  8
cliff_curliness      10
min_distance_cliffs  3     


/* ****************************************************** */
<CONNECTION_GENERATION>
create_connect_teams_lands
{
  replace_terrain GRASS         ROAD2
  replace_terrain GRASS2        ROAD2
  replace_terrain GRASS3        ROAD2
  replace_terrain GRASS_SNOW    ROAD2
  replace_terrain DIRT_SNOW     ROAD2
  replace_terrain SNOW          ROAD2
  replace_terrain WATER         GRASS
  replace_terrain MED_WATER     GRASS
  replace_terrain DEEP_WATER    GRASS
  replace_terrain BEACH         GRASS
  replace_terrain FOREST        ROAD2
  replace_terrain PALM_DESERT   ROAD2
  replace_terrain PINE_FOREST   ROAD2
  replace_terrain SNOW_FOREST   ROAD2
  replace_terrain DESERT        ROAD2
  replace_terrain DIRT          ROAD2
  replace_terrain DIRT2         ROAD2
  replace_terrain DIRT3         ROAD2
  terrain_cost    WATER         5
  terrain_cost    MED_WATER     7
  terrain_cost    DEEP_WATER    15
  terrain_cost    FOREST        7
  terrain_cost    PALM_DESERT   7
  terrain_cost    PINE_FOREST   7  
  terrain_cost    SNOW_FOREST   7  
  terrain_cost    DESERT        5
  terrain_cost    DIRT          5
  terrain_cost    DIRT2         5
  terrain_cost    DIRT3         5
  terrain_cost    DIRT_SNOW     5
  terrain_cost    GRASS         2
  terrain_cost    SNOW          2
  terrain_cost    GRASS2        2
  terrain_cost    GRASS3        2
  terrain_cost    GRASS_SNOW    2
  terrain_cost    BEACH         4
  terrain_cost    ROAD2         1
  terrain_size    WATER         6       1
  terrain_size    DEEP_WATER    6       1
  terrain_size    GRASS         1       0
  terrain_size    GRASS2        1       0
  terrain_size    GRASS3        1       0
  terrain_size    SNOW          1       0
  terrain_size    GRASS_SNOW    1       0
  terrain_size    FOREST        3       1
  terrain_size    PALM_DESERT   3       1
  terrain_size    PINE_FOREST   3       1
  terrain_size    SNOW_FOREST   3       1
  terrain_size    DESERT        0       0
  terrain_size    DIRT          0       0
  terrain_size    DIRT2         0       0
  terrain_size    DIRT3         0       0
  terrain_size    DIRT_SNOW     0       0
  terrain_size    ROAD2         0       0
}
```

---

### 189

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Meadow: snow light, with grave, wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names (THEME_AMERICAN, COLLAPSE, NOMAD_UNIT)
> 2. before the first section: 43 names (S_STRAGGLER, LUMBERJACK_TERRAIN, BEACH_TERRAIN, SPAWN_FOREST and 38 more); asks for OVERWRITES, MAP_CONSTANTS, KING_OT_HILL
> 3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
> 5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
> 6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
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
> 25. OBJECTS_GENERATION: 1 name
> 26. OBJECTS_GENERATION: 12 names
> 27. OBJECTS_GENERATION: 12 objects
> 28. OBJECTS_GENERATION: 9 objects
> 29. OBJECTS_GENERATION: 1 name
> 30. OBJECTS_GENERATION: 3 objects
>
> The script has 606 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: NOMAD_UNIT, COLLAPSE, THEME_AMERICAN.
>
> The last lines:
> ```rms
> /*
>
> 	Meadow by Chrazini
> 	Created: 13-04-2021
> 	Updated: 27-01-2023
>
> 	Version: 2.5
> 	BSV: 9.1.1
> 	Compatibility: Definitive Edition
>
> */
>
> /* ------------------------------------------ */
> /* ------------ General Settings ------------ */
> /* ------------------------------------------ */
>
> 	#define THEME_AMERICAN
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
> Write chapter 2 of 30, and only that: before the first section: 43 names (S_STRAGGLER, LUMBERJACK_TERRAIN, BEACH_TERRAIN, SPAWN_FOREST and 38 more); asks for OVERWRITES, MAP_CONSTANTS, KING_OT_HILL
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
	#define SAFE_LUREABLE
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
	#const S_STRAGGLER 1053
endif

#define MAP_CONSTANTS
if MAP_CONSTANTS
	#const LUMBERJACK_TERRAIN 76
	#const BEACH_TERRAIN 2

	#const SPAWN_FOREST 20
	#const SPAWN_TERRAIN 9

	#const BASE_FOREST 10
	#const BASE_TERRAIN 12
	#const BASE_BLEND_A 100
	#const BASE_BLEND_B 71
	#const BASE_BLEND_C 9

	#const STRAGGLER_FOREST 89

	#const MEADOW_FOREST 10
	#const MEADOW_TERRAIN 0

	if KING_OT_HILL
		#const MIDDLE_TERRAIN 40
	else
		#const MIDDLE_TERRAIN 76
	endif

	#const MIDDLE_BLEND 0

	#const SLOPE_TERRAIN 3
	#const CORNER_TERRAIN 4

	#const MEADOW_PLACEHOLDER_A 5
	#const MEADOW_PLACEHOLDER_B 6
	#const MEADOW_PLACEHOLDER_C 11
	#const MEADOW_PLACEHOLDER_D 13
	#const MEADOW_PLACEHOLDER_E 14
	#const MEADOW_PLACEHOLDER_F 17
	#const MEADOW_PLACEHOLDER_G 18
	#const MEADOW_PLACEHOLDER_H 19
	#const MEADOW_PLACEHOLDER_I 24
	#const MEADOW_PLACEHOLDER_J 25
	#const MEADOW_PLACEHOLDER_K 41
	#const MEADOW_PLACEHOLDER_L 42
	#const MEADOW_PLACEHOLDER_M 45
	#const MEADOW_PLACEHOLDER_N 48
	#const MEADOW_PLACEHOLDER_O 49
	#const MEADOW_PLACEHOLDER_P 50
endif

#define THEME_CONSTANTS
```

---

### 190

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
> 49. LAND_GENERATION: 10 other lands (part 21)
> 50. LAND_GENERATION: 10 other lands (part 22)
> 51. LAND_GENERATION: 10 other lands (part 23)
> 52. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_F
> 53. LAND_GENERATION: 10 other lands (part 24)
> 54. LAND_GENERATION: 10 other lands (part 25)
> 55. LAND_GENERATION: 10 other lands (part 26)
> 56. LAND_GENERATION: 10 other lands (part 27)
> 57. LAND_GENERATION: 43 names (UNEVEN_TEAMS, EVEN_TEAMS, SWITCH_A, SWITCH_B and 8 more); 8 other lands; asks for 2_PLAYER_GAME, 2_TEAM_GAME, 4_PLAYER_GAME, 6_PLAYER_GAME and 23 more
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
> The script has 323,794 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_F`.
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
> 			land_position rnd(58,60) 17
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
> 			land_position rnd(58,60) 19
> 			land_id 500
> 		}
> ```
>
> Write chapter 53 of 78, and only that: LAND_GENERATION: 10 other lands (part 24)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,528 characters, whole in the lesson itself.]*

---

### 191

> **They ask:** What stands at the top of such a large official map?

**Vitruvius:** A list of switches. Each is a `#define`, and the ones that are off stand in a remark:

```rms
#define ENABLE_FORAGERS
/* #define ENABLE_HUNTERS */
/* #define NOMAD_MAP */
```

Further down, `if NOMAD_MAP` decides what is built. To make another map from the same machine, one takes the remark marks away. In the large maps that I read, more than half have these: `COLLAPSE`, `LEGACY_CODE`, `MAP_CONSTANTS`, `SAFE_LUREABLE`, `CENTRALISE_SPAWN`, `ENABLE_DOCK`, `THEME_CONSTANTS`, `TERRAIN_DEBUGGING`, `DEBUG_MODE`, `OVERWRITES`, `CLOSE_PROXIMITY`, `REGICIDE_BUILDING`.

---

### 192

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Shoals, in the Tropical manner, with monastery and fishing ship. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 32 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 28 more); asks for OVERWRITES, MAP_CONSTANTS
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
> Write chapter 1 of 28, and only that: before the first section: 32 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 28 more); asks for OVERWRITES, MAP_CONSTANTS
> Close every block that you open.

**Vitruvius:** ```rms
/*

	Shoals by Chrazini
	Created: 13-06-2022
	Updated: 25/07/2022
	
	Version: 1.0
	BSV: 10.1.0
	Compatibility: Definitive Edition

*/





/* ------------------------------------------ */
/* ------------ General Settings ------------ */
/* ------------------------------------------ */

	#define THEME_TROPICAL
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
	/* #define ENABLE_FISHERMEN */
	#define ENABLE_DOCK

#define OVERWRITES
if OVERWRITES
	#const WATER_A 1
	#const WATER_B 23
	#const WATER_C 22
	#const TERRAIN_SHALLOWS 4
endif

#define MAP_CONSTANTS
if MAP_CONSTANTS
	#const BEACH_TERRAIN 52

	#const SPAWN_TERRAIN 60
	#const SPAWN_FOREST 10

	#const BASE_FOREST 56
	#const BASE_FOREST_VARIATION_A 100
	#const BASE_FOREST_VARIATION_B 17
	#const BASE_FOREST_BLEND 3

	#const BASE_TERRAIN 60
	#const BASE_BLEND_A 77
	#const BASE_BLEND_B 0
	#const BASE_BLEND_C 76
	#const BASE_BLEND_D 5

	#const STRAGGLER_FOREST 19
	#const STRAGGLER_FOREST_VARIATION 71

	#const BETWEEN_BORDER 83
	#const BETWEEN_BORDER_BLEND 15
	#const BETWEEN_TERRAIN 76
	#const BETWEEN_FOREST 19

	#const WATER_FOREST 55
	#const WATER_BLEND_A 54
endif

#define THEME_CONSTANTS
```

---

### 193

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Northern Isles: snow light, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names
> 2. before the first section: 31 names
> 3. before the first section: 145 names
> 4. before the first section: 152 names
> 5. before the first section: 139 names
> 6. before the first section: 103 names
> 7. before the first section: 164 names
> 8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
> 11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
> 12. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players; 1 other land; hills; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> 13. TERRAIN_GENERATION: 3 names (DYNAMIC_SIZE, ENABLE_AVOIDANCE, AVOID_SPAWN_SPECIFIC); 38 patches of ground (WATER_A, EDGE_TERRAIN, PLACEHOLDER_TERRAIN, SPAWN_TERRAIN); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 5 more
> 14. TERRAIN_GENERATION: 45 names (ONE_GENERATION, TWO_GENERATION, THREE_GENERATION, FOUR_GENERATION and 6 more); 24 patches of ground (REPLACE_A, REPLACE_B, REPLACE_C, REPLACE_D, REPLACE_E, REPLACE_F and 3 more); asks for SECURE_FOREST, 1_PLAYER_GAME, 2_PLAYER_GAME, 3_PLAYER_GAME and 24 more
> 15. TERRAIN_GENERATION: 48 patches of ground (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
> 16. TERRAIN_GENERATION: 9 patches of ground (SPAWN_FOREST); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 9 more
> 17. TERRAIN_GENERATION: 54 patches of ground
> 18. TERRAIN_GENERATION: 64 patches of ground
> 19. CONNECTION_GENERATION: roads
> 20. OBJECTS_GENERATION: remarks and small settings
> 21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 22. OBJECTS_GENERATION: 24 objects
> 23. OBJECTS_GENERATION: 47 objects
> 24. OBJECTS_GENERATION: 19 objects
> 25. OBJECTS_GENERATION: 6 names
> 26. OBJECTS_GENERATION: 12 objects
> 27. OBJECTS_GENERATION: 11 objects
> 28. OBJECTS_GENERATION: 4 names
> 29. OBJECTS_GENERATION: 11 objects
> 30. OBJECTS_GENERATION: 1 name
> 31. OBJECTS_GENERATION: 12 names
> 32. OBJECTS_GENERATION: 12 objects
> 33. OBJECTS_GENERATION: 9 objects
> 34. OBJECTS_GENERATION: 1 name
> 35. OBJECTS_GENERATION: 4 objects
>
> The script has 68,007 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: EDGE_TERRAIN = 40, ISLAND_TERRAIN = 76, BASE_PLACEHOLDER = 32, CORNER_PIECE = 1093, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, STANDARD_START, and 805 more.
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
> Write chapter 12 of 35, and only that: LAND_GENERATION and ELEVATION_GENERATION: the lands of the players; 1 other land; hills; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
> Close every block that you open.

**Vitruvius:** ```rms
<LAND_GENERATION>
	base_terrain BASE_PLACEHOLDER
	enable_waves 1

	create_land
	{
		terrain_type ISLAND_TERRAIN
		land_percent 100
		base_size 2
		top_border 44
		left_border 44
		right_border 44
		bottom_border 44
		base_elevation 1
		land_position 50 50
		land_id 420
	}

							
  create_player_lands
	{
		terrain_type EDGE_TERRAIN
		land_percent 100
		base_size 8
		clumping_factor 15

		if TINY_MAP
			top_border 12
			left_border 12
			right_border 12
			bottom_border 12
		elseif SMALL_MAP
			top_border 11
			left_border 11
			right_border 11
			bottom_border 11
		elseif MEDIUM_MAP
			top_border 10
			left_border 10
			right_border 10
			bottom_border 10
		elseif LARGE_MAP
			top_border 9
			left_border 9
			right_border 9
			bottom_border 9
		elseif HUGE_MAP
			top_border 8
			left_border 8
			right_border 8
			bottom_border 8
		elseif GIGANTIC_MAP
			top_border 7
			left_border 7
			right_border 7
			bottom_border 7
		elseif LUDIKRIS_MAP
			top_border 4
			left_border 4
			right_border 4
			bottom_border 4
		endif

		other_zone_avoidance_distance 12
		base_elevation 1

		if TINY_MAP
			circle_radius 32 0
		elseif SMALL_MAP
			circle_radius 32 0
		elseif MEDIUM_MAP
			circle_radius 33 0
		elseif LARGE_MAP
			circle_radius 35 0
		elseif HUGE_MAP
			circle_radius 36 0
		elseif GIGANTIC_MAP
			circle_radius 37 0
		elseif LUDIKRIS_MAP
			circle_radius 38 0
		endif
	}
	
<ELEVATION_GENERATION>
	create_elevation 1
	{
		enable_balanced_elevation
		base_terrain EDGE_TERRAIN
		number_of_tiles 100000
		number_of_clumps 100000
	}
```

---

### 194

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Fortified Clearing, with skeleton, rugs and rock. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 191 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 41 more); asks for MAPSIZE_MASSIVE, MAPSIZE_ENORMOUS, MAPSIZE_COLOSSAL, MAPSIZE_INCREDIBLE and 9 more
> 2. PLAYER_SETUP: 3 names (CONFINED_INCREASE, WATER_NONE); asks for CONFINED_SETUP
> 3. LAND_GENERATION: 32 names (CIRCLE_TILES, CIRCLE_BASE, CIRCLE_CLUMPING, CIRCLE_AVOIDANCE and 2 more); 21 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 11 more
> 4. LAND_GENERATION: 26 other lands
> 5. LAND_GENERATION: 26 other lands (part 2)
> 6. LAND_GENERATION: 26 other lands
> 7. LAND_GENERATION: the lands of the players
> 8. ELEVATION_GENERATION and CLIFF_GENERATION: 6 names
> 9. TERRAIN_GENERATION: 40 patches of ground
> 10. TERRAIN_GENERATION: 68 patches of ground
> 11. OBJECTS_GENERATION: 40 names
> 12. OBJECTS_GENERATION: 3 objects
> 13. OBJECTS_GENERATION: 6 names
>
> Write chapter 1 of 13, and only that: before the first section: 191 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 41 more); asks for MAPSIZE_MASSIVE, MAPSIZE_ENORMOUS, MAPSIZE_COLOSSAL, MAPSIZE_INCREDIBLE and 9 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,833 characters, whole in the lesson itself.]*

---

### 195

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
> The script has 75,409 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: MIDDLE_TERRAIN = 76, FIRST_TRANSITION = 3, BASE_TERRAIN = 0, SPAWN_TERRAIN = 12, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, ESCALATION_REVEALER = 1775, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, and 814 more.
>
> The last lines:
> ```rms
> 			left_border 32
> 			right_border 32
> 			bottom_border 32
> 			land_position 50 62
> 		elseif SMALL_MAP
> 			top_border 31
> 			left_border 31
> 			right_border 31
> 			bottom_border 31
> 			land_position 50 62
> 		elseif MEDIUM_MAP
> 			top_border 29
> 			left_border 29
> 			right_border 29
> 			bottom_border 29
> 			land_position 50 63
> 		elseif LARGE_MAP
> 			top_border 27
> 			left_border 27
> 			right_border 27
> 			bottom_border 27
> 			land_position 50 64
> 		elseif HUGE_MAP
> 			top_border 25
> 			left_border 25
> 			right_border 25
> 			bottom_border 25
> 			land_position 50 65
> 		elseif GIGANTIC_MAP
> 			top_border 24
> 			left_border 24
> 			right_border 24
> 			bottom_border 24
> 			land_position 50 66
> 		elseif LUDIKRIS_MAP
> 			top_border 18
> 			left_border 18
> 			right_border 18
> 			bottom_border 18
> 			land_position 50 70
> 		endif
>
> 		top_border 32
> 		left_border 32
> 		right_border 32
> 		bottom_border 32
> 		land_position 50 62
> 	}
> ```
>
> Write chapter 12 of 31, and only that: ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 6 other lands; hills; cliffs; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 4 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,271 characters, whole in the lesson itself.]*

---

### 196

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Mountain Range: snow strong, snow light and snow, with wall, monastery and head. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 8 names (THEME_COLD, COLLAPSE, NOMAD_UNIT, ENABLE_AVOIDANCE and 4 more)
> 2. before the first section: 26 names (LUMBERJACK_TERRAIN, BEACH_TERRAIN, SPAWN_FOREST, SPAWN_TERRAIN and 22 more); asks for OVERWRITES, MAP_CONSTANTS
> 3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
> 5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
> 6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
> 7. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
> 8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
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
> The script has 9,097 characters so far and stands in no section yet. Still open: `if THEME_CONSTANTS`, then `elseif THEME_COLD`.
>
> Names that exist: WILDLIFE = 835, NOMAD_SCOUT = 1606, BIRD_B = 816, BIRD_A = 816, AQUATIC_B = 458, AQUATIC_A = 457, NERITIC_A = 69, PREDATOR_B = 812, PREDATOR_A = 812, INDICATOR_GRASS, LUREABLE_B = 822, LUREABLE_A = 822, UNGULATE_B = 65, UNGULATE_A = 65, HERDABLE_B = 833, HERDABLE_A = 305, SHRUB = 59, O_STRAGGLER = 1146, S_STRAGGLER = 414, TERRAIN_ROAD = 75, TERRAIN_RESTRICT = 40, TERRAIN_SHALLOWS = 26, WATER_C = 22, WATER_B = 23, WATER_A = 1, SIX_F, SIX_E, SIX_D, SIX_C, SIX_B, SIX_A, THREE_C, THREE_B, THREE_A, TWO_B, TWO_A, and 50 more.
>
> The last lines:
> ```rms
> 		#const PREDATOR_A 812 /* Jaguar */
> 		#const PREDATOR_B 812 /* Jaguar */
>
> 		#const NERITIC_A 69 /* Shore Fish */
>
> 		if TWO_A
> 			#const AQUATIC_A 458 /* Snapper */
> 			#const AQUATIC_B 457 /* Tuna */
> 		elseif TWO_B
> 			#const AQUATIC_A 457 /* Tuna */
> 			#const AQUATIC_B 458 /* Snapper */
> 		endif
>
> 		if TWO_A
> 			#const BIRD_A 816 /* Macaw */
> 			#const BIRD_B 96 /* Hawk */
> 		elseif TWO_B
> 			#const BIRD_A 816 /* Macaw */
> 			#const BIRD_B 816 /* Macaw */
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
> 		#const WILDLIFE 835
> 	elseif THEME_COLD
> 		#const WATER_A 1 /* Normal Shallow Water */
> 		#const WATER_B 23 /* Normal Medium Water */
> 		#const WATER_C 22 /* Normal Deep Water */
>
> 		#const TERRAIN_SHALLOWS 26 /* Passable Ice */
> ```
>
> Write chapter 4 of 78, and only that: before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,607 characters, whole in the lesson itself.]*

---

[Next page](great_v1_14.md)
