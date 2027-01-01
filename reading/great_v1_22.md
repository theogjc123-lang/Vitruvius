# Giant maps, chapter by chapter, page 22 of 30

### 322

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Random World: med water, water and leaves, with oaktree, transport ship and rock.
>
> The table of contents:
> 1. PLAYER_SETUP: 40 names (MAINLAND, TERRAIN_BLOCKER, HERDABLE, BIRD and 7 more); asks for LUDIKRIS_MAP, GIGANTIC_MAP, HUGE_MAP, LARGE_MAP and 4 more
> 2. LAND_GENERATION: 72 other lands
> 3. LAND_GENERATION: 73 other lands
> 4. LAND_GENERATION: the lands of the players; 54 other lands; asks for TINY_MAP, GIGANTIC_MAP, HUGE_MAP, LARGE_MAP and 2 more
> 5. ELEVATION_GENERATION: 11 other lands; hills; asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 2 more
> 6. TERRAIN_GENERATION: 24 patches of ground (DEEP_WATER, DLC_BLACK, MAINLAND, MED_WATER, SHALLOW, DLC_MANGROVESHALLOW and 4 more); asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 2 more
> 7. TERRAIN_GENERATION: 24 patches of ground (SHALLOW, MAINLAND, LEAVES, DESERT, SNOW, ICE); asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 2 more
> 8. TERRAIN_GENERATION: asks for DRYLAND
> 9. OBJECTS_GENERATION: 35 patches of ground (GRASS, DLC_JUNGLEGRASS, GRASS2, DLC_JUNGLELEAVES, DLC_SAVANNAH, DIRT3 and 16 more); 24 objects (TRANSPORT_SHIP, TERRAIN_BLOCKER, ROCK, VILLAGER, KING, HORSE and 13 more); asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 5 more
>
> The script has 22,006 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: MAINLAND = 76, GIGANTIC_MAP, LARGE_HUNT = 48, SMALL_HUNT = 1239, BIG_FISH2 = 455, BIG_FISH = 455, BIRD = 1028, HERDABLE = 1060, TERRAIN_BLOCKER = 1613, SAVANNAHLAND, DRYLAND.
>
> The last lines:
> ```rms
> elseif SMALL_MAP
> number_of_tiles rnd(1800,3500)
> other_zone_avoidance_distance rnd(2,9)
> elseif TINY_MAP
> number_of_tiles rnd(1200,2000)
> other_zone_avoidance_distance rnd(2,8)
> endif
> base_size 1
> zone 20
> border_fuzziness rnd(12,30)
> clumping_factor rnd(2,18)
> }
> create_land
> {
> terrain_type MAINLAND
> if GIGANTIC_MAP
> number_of_tiles rnd(5000,10000)
> other_zone_avoidance_distance rnd(2,13)
> elseif HUGE_MAP
> number_of_tiles rnd(4000,9000)
> other_zone_avoidance_distance rnd(2,12)
> elseif LARGE_MAP
> number_of_tiles rnd(3500,8500)
> other_zone_avoidance_distance rnd(2,11)
> elseif MEDIUM_MAP
> number_of_tiles rnd(3000,7500)
> other_zone_avoidance_distance rnd(2,10)
> elseif SMALL_MAP
> number_of_tiles rnd(2500,6000)
> other_zone_avoidance_distance rnd(2,9)
> elseif TINY_MAP
> number_of_tiles rnd(2000,5000)
> other_zone_avoidance_distance rnd(2,8)
> endif
> base_size 1
> zone 12
> border_fuzziness rnd(12,30)
> clumping_factor rnd(2,18)
> }
> ```
>
> Write chapter 5 of 9, and only that: ELEVATION_GENERATION: 11 other lands; hills; asks for GIGANTIC_MAP, HUGE_MAP, LARGE_MAP, MEDIUM_MAP and 2 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,907 characters, whole in the lesson itself.]*

---

### 323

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
> The script has 28,348 characters so far and stands in <TERRAIN_GENERATION>. No `if` is open.
>
> Names that exist: ROAD_KOTH = 40, SPECIAL_CENTER, BERRY_TYPE = 59, BEACH_TYPE = 2, FOREST_C = 10, FOREST_B = 10, FOREST_A = 13, ROAD_TYPE = 25, LEAF_TYPE = 14, LAND_D = 9, LAND_C = 6, LAND_B = 3, LAND_A = 14, PLACEHOLDER_TERRAIN = 8, ISLAND_27, ISLAND_26, ISLAND_25, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, PREDATOR_TYPE = 126, DEER_TYPE = 65, BOAR_TYPE = 48, and 30 more.
>
> The last lines:
> ```rms
> 	terrain_mask 2
> }
>
>
> /* more forest clumps */
> create_terrain FOREST_A
> {
> 	base_terrain                   LAND_B
> 	spacing_to_other_terrain_types 3
> 	land_percent                   1
> 	number_of_clumps               3
> 	set_avoid_player_start_areas
> 	set_scale_by_groups
> }
>
> /* more terrain patches */
> create_terrain LAND_C
> {
> 	base_terrain                   LAND_A
> 	number_of_clumps               6
> 	land_percent                   2
> 	set_scale_by_groups
> 	terrain_mask 2
> }
> create_terrain LAND_D
> {
> 	base_terrain                   LAND_A
> 	number_of_clumps               6
> 	land_percent                   2
> 	set_scale_by_groups
> 	terrain_mask 2
> }
>
> /* forest mixing */
> create_terrain FOREST_B
> {
> 	base_terrain FOREST_A
> 	land_percent 10
> 	number_of_clumps 9320
> 	set_scale_by_groups
> }
> create_terrain FOREST_C
> {
> 	base_terrain FOREST_A
> 	land_percent 10
> 	number_of_clumps 9320
> 	set_scale_by_groups
> }
> ```
>
> Write chapter 4 of 6, and only that: CONNECTION_GENERATION and OBJECTS_GENERATION: 4 names (BEACH_ICY, REED_TREE, OUTLAW, MASKING_UNIT); roads; 14 objects (REED_TREE, ROCK, TOWN_CENTER, VILLAGER, SCOUT, KING and 7 more); asks for FIXED_POSITIONS, DE_AVAILABLE, REGICIDE, SPECIAL_CENTER and 6 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,383 characters, whole in the lesson itself.]*

---

### 324

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Acclivity: snow light, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names
> 2. before the first section: 47 names
> 3. before the first section: 145 names
> 4. before the first section: 152 names
> 5. before the first section: 139 names
> 6. before the first section: 103 names
> 7. before the first section: 164 names
> 8. before the first section: 250 names
> 9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
> 11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
> 12. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players; 1 other land; hills; asks for GIGANTIC_MAP, LUDIKRIS_MAP, TINY_MAP, SMALL_MAP and 3 more
> 13. TERRAIN_GENERATION: 48 names (DYNAMIC_SIZE, ENABLE_AVOIDANCE, AVOID_SPAWN, ONE_GENERATION and 9 more); 21 patches of ground (SLOPE_TERRAIN, PLACEHOLDER_TERRAIN, REPLACE_A, REPLACE_B, REPLACE_C, REPLACE_D and 5 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 32 more
> 14. TERRAIN_GENERATION: 53 patches of ground (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
> 15. TERRAIN_GENERATION: 9 patches of ground (SPAWN_FOREST); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 9 more
> 16. TERRAIN_GENERATION: 54 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
> 17. TERRAIN_GENERATION: 61 patches of ground (SPAWN_TERRAIN, SLOPE_BLEND_TOP, SLOPE_BLEND_BOTTOM, EDGE_FOREST, BASE_BLEND_A, BASE_BLEND_B and 4 more)
> 18. CONNECTION_GENERATION: roads
> 19. OBJECTS_GENERATION: remarks and small settings
> 20. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 21. OBJECTS_GENERATION: 29 objects
> 22. OBJECTS_GENERATION: 38 objects
> 23. OBJECTS_GENERATION: 19 objects
> 24. OBJECTS_GENERATION: 2 names
> 25. OBJECTS_GENERATION: 12 objects
> 26. OBJECTS_GENERATION: 12 objects
> 27. OBJECTS_GENERATION: 1 name
> 28. OBJECTS_GENERATION: 12 names
> 29. OBJECTS_GENERATION: 12 objects
> 30. OBJECTS_GENERATION: 9 objects
> 31. OBJECTS_GENERATION: 1 name
>
> The script has 69,869 characters so far and stands in <ELEVATION_GENERATION>. No `if` is open.
>
> Names that exist: REPLACE_H = 62, REPLACE_G = 44, REPLACE_F = 34, REPLACE_E = 33, REPLACE_D = 87, REPLACE_C = 86, REPLACE_B = 85, REPLACE_A = 84, PLACEHOLDER_TERRAIN = 64, ORIGIN_PLACEHOLDER = 68, SECURE_FOREST, SLOPE_TERRAIN = 40, EDGE_TERRAIN = 100, THEME_AUTUMN, CORNER_PIECE = 1093, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, and 802 more.
>
> The last lines:
> ```rms
> 			top_border 12
> 			left_border 12
> 			right_border 13
> 			bottom_border 13
> 		elseif SMALL_MAP
> 			top_border 12
> 			left_border 12
> 			right_border 13
> 			bottom_border 13
> 		elseif MEDIUM_MAP
> 			top_border 11
> 			left_border 11
> 			right_border 12
> 			bottom_border 12
> 		elseif LUDIKRIS_MAP
> 			top_border 8
> 			left_border 8
> 			right_border 9
> 			bottom_border 9
> 		else
> 			top_border 10
> 			left_border 10
> 			right_border 11
> 			bottom_border 11
> 		endif
>
> 		other_zone_avoidance_distance 12
>
> 		if TINY_MAP
> 			circle_radius 30
> 		elseif SMALL_MAP
> 			circle_radius 30
> 		elseif MEDIUM_MAP
> 			circle_radius 31
> 		elseif LARGE_MAP
> 			circle_radius 33
> 		elseif HUGE_MAP
> 			circle_radius 34
> 		elseif GIGANTIC_MAP
> 			circle_radius 35
> 		elseif LUDIKRIS_MAP
> 			circle_radius 36
> 		endif
> 	}
>
> <ELEVATION_GENERATION>
> 	create_elevation 3
> 	{
> 		base_terrain EDGE_TERRAIN
> 		number_of_tiles 1000000
> 		number_of_clumps 512
> 	}
> ```
>
> Write chapter 13 of 31, and only that: TERRAIN_GENERATION: 48 names (DYNAMIC_SIZE, ENABLE_AVOIDANCE, AVOID_SPAWN, ONE_GENERATION and 9 more); 21 patches of ground (SLOPE_TERRAIN, PLACEHOLDER_TERRAIN, REPLACE_A, REPLACE_B, REPLACE_C, REPLACE_D and 5 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 32 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,575 characters, whole in the lesson itself.]*

---

### 325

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
> 36. LAND_GENERATION: 10 other lands (part 11)
> 37. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_C
> 38. LAND_GENERATION: 10 other lands (part 12)
> 39. LAND_GENERATION: 10 other lands (part 13)
> 40. LAND_GENERATION: 10 other lands (part 14)
> 41. LAND_GENERATION: 10 other lands (part 15)
> 42. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_D
> 43. LAND_GENERATION: 10 other lands (part 16)
> 44. LAND_GENERATION: 10 other lands (part 17)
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
> The script has 238,826 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_C`.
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
> 			land_position rnd(40,42) 57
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
> 			land_position rnd(40,42) 59
> 			land_id 500
> 		}
> ```
>
> Write chapter 40 of 78, and only that: LAND_GENERATION: 10 other lands (part 14)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,528 characters, whole in the lesson itself.]*

---

### 326

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Bf Random River: water and med water, with salmon. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 91 names (FOREST_A, STRAGGLER_A, FOREST_B, STRAGGLER_B and 18 more); asks for TEMPERATE_BIOME, AUTMUMN_BIOME, MEDITERANEAN_BIOME, JUNGLE_BIOME and 3 more
> 2. PLAYER_SETUP: 93 names (BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE, DEER_TYPE and 7 more); asks for TEMPERATE_ANIMALS, JUNGLE_ANIMALS, ARID_ANIMALS, SNOW_ANIMALS
> 3. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: the lands of the players; 9 other lands; hills; 12 patches of ground (LAND_C, LAND_B, FOREST_A, LAND_A, LAND_E, LAND_D and 3 more); roads; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 9 more
> 4. OBJECTS_GENERATION: 30 objects (REED_TREE, TOWN_CENTER, ONGRID_PLACEHOLDER_2, VILLAGER, SCOUT, KING and 11 more); asks for REGICIDE, EMPIRE_WARS, DEATH_MATCH, DEFEND_WONDER and 1 more
> 5. OBJECTS_GENERATION: 14 objects (RELIC, SHOREFISH_TYPE, SALMON, BERRY_TYPE, GOLD, STONE and 8 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
>
> The script has 10,810 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: ICE_SHALLOWS = 26, LAND_E = 72, LAND_D = 72, LAND_C = 37, LAND_B = 32, LAND_A = 74, FOREST_C = 106, FOREST_B = 105, FOREST_A = 21, SNOWY_BIOME, ARID_BIOME, MUD_BIOME, JUNGLE_BIOME, AUTMUMN_BIOME, ONGRID_PLACEHOLDER_2 = 1613, REED_TREE = 1350, SHOREFISH_TYPE = 69, BIRD_TYPE = 1056, PREDATOR_TYPE = 126, DEER_TYPE = 65, BOAR_TYPE = 48, SHEEP_IS_COW, SHEEP_TYPE = 1245, BERRY_TYPE = 59, and 9 more.
>
> The last lines:
> ```rms
> 	end_random
> 	#const BOAR_TYPE 48	/* boar */
> 	start_random
> 		percent_chance 50	#const DEER_TYPE 1239	/* ibex */
> 		percent_chance 50	#const DEER_TYPE 65	/* deer */
> 	end_random
> 	start_random
> 		percent_chance 10	#const PREDATOR_TYPE 1241	/* snow leopard */
> 		percent_chance 45	#const PREDATOR_TYPE 486	/* bear */
> 		percent_chance 45	#const PREDATOR_TYPE 126	/* wolf */
> 	end_random
> 	start_random
> 		percent_chance 33	#const BIRD_TYPE 96	/* hawk */
> 		percent_chance 33	#const BIRD_TYPE 1305	/* vulture */
> 		percent_chance 34	#const BIRD_TYPE 1056	/* falcon */
> 	end_random
> 	#const SHOREFISH_TYPE 69	/* shore fish */
>
> endif
>
> #const ICE_SHALLOWS 26
> #const REED_TREE 1350
> #const ONGRID_PLACEHOLDER_2 1613
>
> /* =================================================================================================== */
> <PLAYER_SETUP>
> random_placement
> ai_info_map_type CUSTOM 0 0 0
> behavior_version 1
> ```
>
> Write chapter 3 of 5, and only that: LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION: the lands of the players; 9 other lands; hills; 12 patches of ground (LAND_C, LAND_B, FOREST_A, LAND_A, LAND_E, LAND_D and 3 more); roads; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 9 more
> Close every block that you open.

**Vitruvius:** > *[Map of 5,454 characters, whole in the lesson itself.]*

---

### 327

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Cliffbound, in the African manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 6 names
> 2. before the first section: 61 names
> 3. before the first section: 142 names
> 4. before the first section: 144 names
> 5. before the first section: 230 names
> 6. before the first section: 165 names
> 7. before the first section: 250 names
> 8. before the first section: 302 names
> 9. PLAYER_SETUP: 12 names
> 10. PLAYER_SETUP: 18 names
> 11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players
> 12. TERRAIN_GENERATION: 78 patches of ground
> 13. OBJECTS_GENERATION: remarks and small settings
> 14. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 15. OBJECTS_GENERATION: 29 objects
> 16. OBJECTS_GENERATION: 29 objects
> 17. OBJECTS_GENERATION: 22 objects (PH_GENERIC_OFF, PH_LAND_OFF, PH_GENERIC_ON, ESCALATION_REVEALER); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 8 more
> 18. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 14 objects (PH_COMPOSITE_OFF, PH_GENERIC_OFF, PH_COMPOSITE_ON, WALL); asks for NOMAD_START, SCATTERED_VILLAGERS, ESCALATION_MODE, TINY_MAP and 15 more
> 19. OBJECTS_GENERATION: 17 objects (PH_COMPOSITE_ON, MONASTERY, PH_COMPOSITE_OFF, S_STRAGGLER, PH_GENERIC_OFF, SHRUB and 1 more); asks for CAPTURE_THE_RELIC, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START and 4 more
> 20. OBJECTS_GENERATION: 18 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
> 21. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 14 more
> 22. OBJECTS_GENERATION: 12 objects (PREDATOR_A, O_STRAGGLER, TREE_ACACIA, RELIC); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS_MODE, LEGACY_RELICS and 7 more
> 23. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 9 objects (GOLD, STONE, UNGULATE_B, NERITIC_A, PH_WATER_ON, TREE_REEDS); asks for INFINITE_RESOURCES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 4 more
> 24. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 22 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, FARM, MILL, VILLAGER); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, CENTRALISE_OBJECT, LM_A and 12 more
> 25. OBJECTS_GENERATION: 11 objects (PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON, MINING_CAMP); asks for ENABLE_HUNTERS, ENABLE_FISHERMEN, ENABLE_DOCK
> 26. OBJECTS_GENERATION: 6 objects
> 27. OBJECTS_GENERATION: 4 names
> 28. OBJECTS_GENERATION: 9 names
> 29. OBJECTS_GENERATION: 2 objects
> 30. OBJECTS_GENERATION: 1 object
>
> The script has 120,415 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `the else of NOMAD_START`.
>
> Names that exist: TOWN_HERDABLE, PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, EMPIRE_WARS_MODE, ESCALATION_MODE, FLAG_D = 603, FLAG_C = 602, FLAG_B = 601, FLAG_A = 600, FAT_HERDABLE, LUREABLE_A = 48, HERDABLE_A = 1245, SEVEN_G, SEVEN_F, SEVEN_E, SEVEN_D, SEVEN_C, SEVEN_B, SEVEN_A, DECREASE_HERDABLE, VILLAGER_BLOCKER = 623, LAZY_FEMALE = 851, LAZY_MALE = 1285, and 814 more.
>
> Actor areas that are taken: 702 (PH_GENERIC_OFF), 700 (PH_GENERIC_OFF), 701 (PH_GENERIC_OFF), 80 (GOLD), 802 (PH_GENERIC_OFF), 800 (PH_GENERIC_OFF), 801 (PH_GENERIC_OFF), 803 (PH_GENERIC_OFF), 90 (STONE), 902 (PH_GENERIC_OFF), 900 (PH_GENERIC_OFF), 901 (PH_GENERIC_OFF), 81 (GOLD), 812 (PH_GENERIC_OFF), 810 (PH_GENERIC_OFF), 811 (PH_GENERIC_OFF), 91 (STONE), 912 (PH_GENERIC_OFF), 910 (PH_GENERIC_OFF), 911 (PH_GENERIC_OFF).
>
> The last lines:
> ```rms
> 						actor_area_radius 2
> 						actor_area_to_place_in 91
> 					}
>
> 					create_object PH_GENERIC_OFF /* Default Secondary Stone Spacer */
> 					{
> 						set_place_for_every_player
> 						set_gaia_object_only
> 						number_of_objects 32
>
> 						actor_area 910
> 						actor_area_radius 4
> 						actor_area_to_place_in 91
> 					}
>
> 					create_object PH_GENERIC_OFF /* Far Secondary Stone Spacer */
> 					{
> 						set_place_for_every_player
> 						set_gaia_object_only
> 						number_of_objects 32
>
> 						actor_area 911
> 						actor_area_radius 12
> 						actor_area_to_place_in 91
> 					}
> 				else
> 					create_object PH_GENERIC_OFF /* RM Far Secondary Stone Spacer */
> 					{
> 						set_place_for_every_player
> 						set_gaia_object_only
> 						number_of_objects 1024
> 						temp_min_distance_group_placement 4
>
> 						actor_area 911
> 						actor_area_radius 8
> 						actor_area_to_place_in 91
> 					}
> 				endif
> 			endif
> ```
>
> Write chapter 21 of 30, and only that: OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 14 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,969 characters, whole in the lesson itself.]*

---

### 328

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Hamburger: water, palm desert and grass2, with boar, sheep and oaktree.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION: 1 name (LR_HAMBURGER); the lands of the players; 5 patches of ground (WATER, GRASS2, BAMBOO, MED_WATER, DEEP_WATER); asks for LR_HAMBURGER
> 2. OBJECTS_GENERATION: 12 objects (TOWN_CENTER, VILLAGER, SCOUT, KING, CASTLE, SHEEP and 2 more); asks for REGICIDE, LR_BORDERDISPUTE, LR_HAMBURGER, LR_MEATBALLS and 1 more
> 3. OBJECTS_GENERATION: 12 objects (GOLD, STONE, RELIC, FORAGE); asks for LR_GOLDENHILL, LR_MEATBALLS, LR_ATLANTEANRELICS, LR_DOUBLEMIGRATION and 11 more
> 4. OBJECTS_GENERATION: 11 objects (BOAR, OAKTREE, DORADO, TUNA); asks for LR_BORDERDISPUTE, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 4 more
> 5. ELEVATION_GENERATION and CONNECTION_GENERATION: 5 names (STORMY_DOG, AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE and 1 more); hills; roads; 9 objects (SNAPPER, MARLIN2, SHORE_FISH, HAWK, MACAW, STORMY_DOG); asks for AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR and 14 more
>
> The script has 4,906 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: LR_HAMBURGER.
>
> The last lines:
> ```rms
> elseif LR_DOUBLEMIGRATION
>    number_of_objects 0
> number_of_groups 0
> elseif LR_BORDERDISPUTE
>    number_of_objects 0
> number_of_groups 0
> else
>    number_of_objects 1
> number_of_groups 1
> endif
> set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
> if LR_HAMBURGER
>   min_distance_to_players 3
>   max_distance_to_players 12
> else
>   min_distance_to_players 12
>   max_distance_to_players 22
> endif
> }
>
> create_object BOAR
> {
> if LR_MEATBALLS
>    number_of_objects 0
> number_of_groups 0
> elseif LR_DOUBLEMIGRATION
>    number_of_objects 0
> number_of_groups 0
> elseif LR_BORDERDISPUTE
>    number_of_objects 0
> number_of_groups 0
> else
>    number_of_objects 1
> number_of_groups 1
> endif
> set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
> if LR_HAMBURGER
>   min_distance_to_players 3
>   max_distance_to_players 12
> else
>   min_distance_to_players 12
>   max_distance_to_players 22
> endif
> }
> ```
>
> Write chapter 3 of 5, and only that: OBJECTS_GENERATION: 12 objects (GOLD, STONE, RELIC, FORAGE); asks for LR_GOLDENHILL, LR_MEATBALLS, LR_ATLANTEANRELICS, LR_DOUBLEMIGRATION and 11 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,432 characters, whole in the lesson itself.]*

---

### 329

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Acclivity: snow light, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 3 names
> 2. before the first section: 47 names
> 3. before the first section: 145 names
> 4. before the first section: 152 names
> 5. before the first section: 139 names
> 6. before the first section: 103 names
> 7. before the first section: 164 names
> 8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
> 11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 130 changes to the game with `effect_amount`
> 12. LAND_GENERATION and ELEVATION_GENERATION: the lands of the players; 1 other land; hills; asks for GIGANTIC_MAP, LUDIKRIS_MAP, TINY_MAP, SMALL_MAP and 3 more
> 13. TERRAIN_GENERATION: 48 names (DYNAMIC_SIZE, ENABLE_AVOIDANCE, AVOID_SPAWN, ONE_GENERATION and 9 more); 21 patches of ground (SLOPE_TERRAIN, PLACEHOLDER_TERRAIN, REPLACE_A, REPLACE_B, REPLACE_C, REPLACE_D and 5 more); asks for THEME_AMERICAN, THEME_COLD, THEME_AFRICAN, THEME_EASTERN and 32 more
> 14. TERRAIN_GENERATION: 53 patches of ground (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN); asks for INVALID_FOREST
> 15. TERRAIN_GENERATION: 9 patches of ground (SPAWN_FOREST); asks for VALID_FOREST, TEAMS_CONNECTED, DYNAMIC_SIZE, MEDIUM_MAP and 9 more
> 16. TERRAIN_GENERATION: 54 patches of ground (SPAWN_TERRAIN); asks for DEBUG_MODE, ORIGIN_CONSTANT
> 17. TERRAIN_GENERATION: 61 patches of ground
> 18. CONNECTION_GENERATION: roads
> 19. OBJECTS_GENERATION: remarks and small settings
> 20. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 21. OBJECTS_GENERATION: 29 objects
> 22. OBJECTS_GENERATION: 38 objects
> 23. OBJECTS_GENERATION: 19 objects
> 24. OBJECTS_GENERATION: 2 names
> 25. OBJECTS_GENERATION: 12 objects
> 26. OBJECTS_GENERATION: 12 objects
> 27. OBJECTS_GENERATION: 1 name
> 28. OBJECTS_GENERATION: 12 names
> 29. OBJECTS_GENERATION: 12 objects
> 30. OBJECTS_GENERATION: 9 objects
> 31. OBJECTS_GENERATION: 1 name
>
> The script has 68,602 characters so far and stands in <PLAYER_SETUP>. No `if` is open.
>
> Names that exist: RELIC_TERRAIN = 3, SLOPE_TERRAIN = 40, EDGE_TERRAIN = 100, CORNER_PIECE = 1093, LAZY_FEMALE = 851, LAZY_MALE = 1285, LAZY_VILLAGER = 1285, REVEALER_REMOVABLE = 201, REVEALER_TEMPORARY = 127, REVEALER_PERMANENT = 0, PH_WATER_OFF = 630, PH_WATER_ON = 604, PH_HYBRID_OFF = 633, PH_HYBRID_ON = 603, PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_LAND_OFF = 643, PH_LAND_ON = 601, PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, STANDARD_START, and 802 more.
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
> Write chapter 12 of 31, and only that: LAND_GENERATION and ELEVATION_GENERATION: the lands of the players; 1 other land; hills; asks for GIGANTIC_MAP, LUDIKRIS_MAP, TINY_MAP, SMALL_MAP and 3 more
> Close every block that you open.

**Vitruvius:** ```rms
<LAND_GENERATION>
	base_terrain EDGE_TERRAIN
	enable_waves 0

	if GIGANTIC_MAP
		create_land
		{
			terrain_type RELIC_TERRAIN
			number_of_tiles 0
			base_size 0
			land_position 50 50
			land_id 420
		}
	endif

							
	create_player_lands
	{
		terrain_type SLOPE_TERRAIN
		land_percent 100

		if LUDIKRIS_MAP
			base_size 32
		else
			base_size 12
		endif

		if TINY_MAP
			top_border 12
			left_border 12
			right_border 13
			bottom_border 13
		elseif SMALL_MAP
			top_border 12
			left_border 12
			right_border 13
			bottom_border 13
		elseif MEDIUM_MAP
			top_border 11
			left_border 11
			right_border 12
			bottom_border 12
		elseif LUDIKRIS_MAP
			top_border 8
			left_border 8
			right_border 9
			bottom_border 9
		else
			top_border 10
			left_border 10
			right_border 11
			bottom_border 11
		endif

		other_zone_avoidance_distance 12

		if TINY_MAP
			circle_radius 30
		elseif SMALL_MAP
			circle_radius 30
		elseif MEDIUM_MAP
			circle_radius 31
		elseif LARGE_MAP
			circle_radius 33
		elseif HUGE_MAP
			circle_radius 34
		elseif GIGANTIC_MAP
			circle_radius 35
		elseif LUDIKRIS_MAP
			circle_radius 36
		endif
	}
	
<ELEVATION_GENERATION>
	create_elevation 3
	{
		base_terrain EDGE_TERRAIN
		number_of_tiles 1000000
		number_of_clumps 512
	}
```

---

### 330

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
> 28. LAND_GENERATION: 10 other lands (part 4)
> 29. LAND_GENERATION: 10 other lands (part 5)
> 30. LAND_GENERATION: 10 other lands (part 6)
> 31. LAND_GENERATION: 10 other lands (part 7)
> 32. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_B
> 33. LAND_GENERATION: 10 other lands (part 8)
> 34. LAND_GENERATION: 10 other lands (part 9)
> 35. LAND_GENERATION: 10 other lands (part 10)
> 36. LAND_GENERATION: 10 other lands (part 11)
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
> The script has 186,541 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: ENORMOUS_MOUNTAIN_B, MOUNTAIN_TERRAIN = 32, MOUNTAIN_SIZE_JF, MOUNTAIN_SIZE_JE, MOUNTAIN_SIZE_JD, MOUNTAIN_SIZE_JC, MOUNTAIN_SIZE_JB, MOUNTAIN_SIZE_JA, MOUNTAIN_SIZE_IF, MOUNTAIN_SIZE_IE, MOUNTAIN_SIZE_ID, MOUNTAIN_SIZE_IC, MOUNTAIN_SIZE_IB, MOUNTAIN_SIZE_IA, MOUNTAIN_SIZE_HF, MOUNTAIN_SIZE_HE, MOUNTAIN_SIZE_HD, MOUNTAIN_SIZE_HC, MOUNTAIN_SIZE_HB, MOUNTAIN_SIZE_HA, MOUNTAIN_SIZE_GF, MOUNTAIN_SIZE_GE, MOUNTAIN_SIZE_GD, MOUNTAIN_SIZE_GC, and 879 more.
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
> 			land_position rnd(48,49) 97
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
> 			land_position rnd(48,49) 99
> 			land_id 500
> 		}
> 	endif
> ```
>
> Write chapter 32 of 78, and only that: LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_B
> Close every block that you open.

**Vitruvius:** > *[Map of 6,547 characters, whole in the lesson itself.]*

---

### 331

> **They ask:** My large map has 400 blocks. How do I keep it readable?

**Vitruvius:** Do as the large maps do. Give each part a title in a remark, such as `/* ------------ Far Distance ------------ */`. Name your numbers at the top with `#const`, so that one change reaches every block. Put everything for one mode of the game into one `if`. And build from near to far: what stands beside the Town Center first, then the mines at home, then the middle, then the ornaments.

---

### 332

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Arabia: snow, water shallow and snow light. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 9 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 100 names (MAPSCALE_MODIFIER, COLLAPSE, PALAEARCTIC_EUROPE_MEDITERRANEAN, THEME_SELECTION and 27 more); asks for ANTIQUITY_MODE, THEME_SELECTION, RND_SPAWN_FOREST_NEAR, RND_SPAWN_FOREST_FEW and 7 more
2. before the first section: 52 names (GOODBYE_PONDS, RND_SPAWN_PONDS_NONE, RND_SPAWN_PONDS_ONE, RND_SPAWN_PONDS_TWO and 40 more); asks for GOODBYE_PONDS, EMPIRE_WARS_MODE, RND_SPAWN_FOREST_FEW, EXTREME_ELEVATION and 1 more
3. before the first section: 211 names (STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN, SPAWN_TERRAIN and 27 more); asks for OVERWRITES, MAP_CONSTANTS, AFROTROPICAL_TROPICAL, NEOTROPICAL_TROPICAL and 6 more
4. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 40 names (CONFINED_INCREASE, SPAWN_ELEVATION_TILES, SPAWN_ELEVATION_CLUMPS, BASE_ELEVATION_TILES and 5 more); 1 change to the game with `effect_amount`; the lands of the players; 1 other land; hills; asks for CONFINED_SETUP, DEBUG_MODE, RND_SPAWN_FOREST_NEAR, RND_SPAWN_FOREST_MEDIUM and 33 more
5. TERRAIN_GENERATION: 24 names (PLAYER_FOREST_CLUMPS, PLAYER_FOREST_BASE_COUNT, PLAYER_FOREST_TILES, PLAYER_FOREST_AVOIDANCE and 7 more); 49 patches of ground (FOREST_PLACEHOLDER, WATER_SHALLOW, STRAGGLER_FOREST, STRAGGLER_FOREST_VARIATION, BASE_FOREST, BASE_FOREST_VARIATION_A and 8 more); asks for RND_GLOBAL_FOREST_SIZE_SMALL, RND_GLOBAL_FOREST_SIZE_MEDIUM, RND_GLOBAL_FOREST_SIZE_LARGE, RND_GLOBAL_FOREST_AMOUNT_FEW and 25 more
6. OBJECTS_GENERATION: remarks and small settings
7. OBJECTS_GENERATION: 31 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, GOLD_ADDITIONAL_PLACEMENT_ID and 23 more); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, 2_PLAYER_GAME and 5 more
8. OBJECTS_GENERATION: 2 names (EMPIRE_WARS_FORAGERS, AESTHETICS); 4 objects (WILD_ANIMAL, AESTHETIC_FLAT, AESTHETIC_GROUPED, AESTHETIC_SCATTER); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, ESCALATION_MODE, AESTHETICS and 8 more
9. OBJECTS_GENERATION: 3 objects (SOLID_OBJECT, SOLID_SURROUND)

---

### 333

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
> 8. LAND_GENERATION: 22 other lands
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
> The script has 8,327 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: FOREST_ZONE = 0, FOREST_IDENTIFICATION = 500, FOREST_ELEVATION = 0, FOREST_AVOIDANCE = 0, FOREST_CLUMPING = 15, FOREST_BASE = 2, OUTSIDE_FOREST = 19, CONFINED_INCREASE = 1, WATER_POND, MIDDLE_TERRAIN = 100, OUTSIDE_FOREST_VARIATION = 21, EDGE_TERRAIN = 5, BASE_BLEND_D = 76, BASE_BLEND_C = 122, BASE_BLEND_B = 5, BASE_BLEND_A = 3, BASE_TERRAIN = 0, BASE_FOREST_VARIATION = 20, BASE_FOREST = 20, SPAWN_BLEND_B = 122, SPAWN_BLEND_A = 100, SPAWN_TERRAIN = 76, SPAWN_FOREST = 48, SEABED_TERRAIN = 2, and 9 more.
>
> The last lines:
> ```rms
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 95 67 }
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 94 68 }
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 94 69 }
> ```
>
> Write chapter 3 of 18, and only that: LAND_GENERATION: 22 other lands
> Close every block that you open.

**Vitruvius:** > *[Map of 5,199 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - a block `{ }` or a lot `start_random` is left open at the end: the chapter was cut off or not closed
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 6,379 characters, whole in the lesson itself.]*

---

### 334

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Haboob, in the Eastern manner, with wall, monastery and cactus. It should also work as Empire Wars.
>
> Write no script yet. Give the table of contents: 29 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. before the first section: 3 names (THEME_EASTERN, COLLAPSE, NOMAD_UNIT)
2. before the first section: 22 names (BEACH_TERRAIN, SPAWN_FOREST, SPAWN_FOREST_BLEND, SPAWN_TERRAIN and 18 more); asks for OVERWRITES, MAP_CONSTANTS
3. before the first section: 145 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 48 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
4. before the first section: 152 names (TERRAIN_RESTRICT, TERRAIN_ROAD, S_STRAGGLER, O_STRAGGLER and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 9 more
5. before the first section: 139 names (NOMAD_SCOUT, WILDLIFE, WATER_A, WATER_B and 24 more); asks for THREE_A, THREE_B, THREE_C, THEME_AFRICAN and 11 more
6. before the first section: 103 names (NERITIC_A, AQUATIC_A, AQUATIC_B, BIRD_A and 23 more); asks for TWO_A, TWO_B, THREE_A, THREE_B and 9 more
7. before the first section: 164 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 159 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
8. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
9. before the first section: 301 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 297 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
10. PLAYER_SETUP: 15 names (PRELIMINARIES, EMPIRE_WARS, EW_FEUDAL, FEUDAL_AGE_START and 5 more); 65 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EW_TESTING, EMPIRE_WARS and 9 more
11. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 131 changes to the game with `effect_amount`
12. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: the lands of the players; 2 other lands; hills; 32 patches of ground (OUTSIDE_TERRAIN, OUTSIDE_FOREST, OUTSIDE_FOREST_VARIATION, OUTSIDE_RING_BLEND, BASE_BLEND_A, BASE_TERRAIN); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 12 more
13. CONNECTION_GENERATION: roads
14. OBJECTS_GENERATION: remarks and small settings
15. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
16. OBJECTS_GENERATION: 24 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 9 more
17. OBJECTS_GENERATION: 48 objects (PH_GENERIC_OFF, EW_REVEALER); asks for EW_DARK
18. OBJECTS_GENERATION: 19 objects (PH_GENERIC_ON, PH_GENERIC_OFF, WALL, CORNER_PIECE, MONASTERY); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS, REGICIDE and 9 more
19. OBJECTS_GENERATION: 14 objects (S_STRAGGLER, PH_GENERIC_OFF, SHRUB, GOLD); asks for DEATH_MATCH, INFINITE_RESOURCES, EW_FEUDAL, DEBUG_MODE
20. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EW_FEUDAL
21. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EW_FEUDAL, SMALL_MAP, MEDIUM_MAP
22. OBJECTS_GENERATION: 4 names (SYMBIOSIS_A, SYMBIOSIS_B, SYMBIOSIS_C, SYMBIOSIS_D); 22 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A, REVEALER_TEMPORARY, UNGULATE_B and 1 more); asks for DEATH_MATCH, INFINITE_RESOURCES, EMPIRE_WARS, DEBUG_MODE and 16 more
23. OBJECTS_GENERATION: 7 objects (PREDATOR_A, O_STRAGGLER, RELIC, GOLD, STONE, SHRUB and 1 more); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS, LEGACY_RELICS and 8 more
24. OBJECTS_GENERATION: 1 name (EXTRA_STUFF); 6 objects (NERITIC_A, PH_WATER_OFF, TREE_REEDS)
25. OBJECTS_GENERATION: 12 names (LM_A, LF_A, LM_B, LF_B and 8 more); 21 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, VILLAGER, PH_COMPOSITE_OFF, HOUSE); asks for EXTRA_STUFF, EMPIRE_WARS, CENTRALISE_OBJECT, LM_A and 13 more
26. OBJECTS_GENERATION: 12 objects (FARM, PH_GENERIC_OFF, MILL, VILLAGER, PH_GENERIC_ON); asks for EW_FEUDAL, ENABLE_FORAGERS, ENABLE_HUNTERS, ENABLE_FISHERMEN and 1 more
27. OBJECTS_GENERATION: 10 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
28. OBJECTS_GENERATION: 1 name (AESTHETICS); 13 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 7 more); asks for AESTHETICS, KING_OT_HILL
29. OBJECTS_GENERATION: 3 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 2_PLAYER_GAME, 3_PLAYER_GAME and 11 more

---

### 335

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Linear Arena: grass other, leaves and underbrush, with forage, sheep and wolf.
>
> The table of contents:
> 1. PLAYER_SETUP: 54 names (GRASS_OTHER, UNDERBRUSH, FALCON, BASE_FOREST and 21 more); asks for ALPINE_MAP, ASIAN_MAP, 2_PLAYER_GAME, 4_PLAYER_GAME and 12 more
> 2. LAND_GENERATION: the lands of the players; 21 other lands; asks for USE_RANDOM_PLACEMENT, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 15 more
> 3. TERRAIN_GENERATION and CONNECTION_GENERATION and OBJECTS_GENERATION: 11 patches of ground (FOREST_PATCH, LAND_BASE_TILE, LEAVES, UNDERBRUSH, PRIMARY_LAND_PATCH, SECONDARY_LAND_PATCH and 1 more); roads; 17 objects (TOWN_CENTER, STONE_WALL, VILLAGER, SCOUT, KING, CASTLE and 5 more); asks for LUDIKRIS_MAP, REGICIDE, TINY_MAP, SMALL_MAP and 2 more
> 4. OBJECTS_GENERATION: 17 objects (BOAR, DEER, STRAGGLER_A, STRAGGLER_B, FORAGE, GOLD and 6 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
>
> The script has 11,663 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: TERTIARY_LAND_PATCH = 3, SECONDARY_LAND_PATCH = 9, PRIMARY_LAND_PATCH = 6, LAND_BASE_TILE = 9, FOREST_PATCH = 10, BASE_FOREST = 10, UNDERBRUSH = 71, GRASS_OTHER = 16, USE_RANDOM_PLACEMENT, Team2_first, Team1_first, Left-Right, Up-Down, UpLeft-LowRight, LowLeft-UpRight, 4v3or4v4, 3v2or3v3, 2v2, 1v1, USE_DIRECT_PLACEMENT, STRAGGLER_B = 349, STRAGGLER_A = 349, FALCON = 1056, ALPINE_MAP, and 1 more.
>
> The last lines:
> ```rms
> 			endif
> 		endif
> 	}
> 	create_land {
> 		number_of_tiles 1
> 		if LUDIKRIS_MAP base_size 36
> 		else base_size 20
> 		endif
> 		terrain_type LAND_BASE_TILE
> 		if Team1_first	assign_to AT_TEAM 2 0 0
> 		else	assign_to AT_TEAM 1 0 0
> 		endif
> 		if HUGE_MAP
> 			if LowLeft-UpRight	land_position 75 61
> 			elseif UpLeft-LowRight	land_position 61 25
> 			endif
> 		else
> 			if LowLeft-UpRight	land_position 75 60
> 			elseif UpLeft-LowRight	land_position 60 25
> 			endif
> 		endif
> 	}
> 	create_land {
> 		number_of_tiles 1
> 		if LUDIKRIS_MAP base_size 36
> 		else base_size 20
> 		endif
> 		terrain_type LAND_BASE_TILE
> 		if Team1_first	assign_to AT_TEAM 2 0 0
> 		else	assign_to AT_TEAM 1 0 0
> 		endif
> 		if HUGE_MAP
> 			if LowLeft-UpRight	land_position 75 83
> 			elseif UpLeft-LowRight	land_position 83 25
> 			endif
> 		else
> 			if LowLeft-UpRight	land_position 75 80
> 			elseif UpLeft-LowRight	land_position 80 25
> 			endif
> 		endif
> 	}
> endif
>
> endif
> ```
>
> Write chapter 3 of 4, and only that: TERRAIN_GENERATION and CONNECTION_GENERATION and OBJECTS_GENERATION: 11 patches of ground (FOREST_PATCH, LAND_BASE_TILE, LEAVES, UNDERBRUSH, PRIMARY_LAND_PATCH, SECONDARY_LAND_PATCH and 1 more); roads; 17 objects (TOWN_CENTER, STONE_WALL, VILLAGER, SCOUT, KING, CASTLE and 5 more); asks for LUDIKRIS_MAP, REGICIDE, TINY_MAP, SMALL_MAP and 2 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,404 characters, whole in the lesson itself.]*

---

### 336

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Water Wars: dirt2, dirt and med water, with forage, cow and sea tower.
>
> The table of contents:
> 1. before the first section: 12 names (DLC, DLC_NO_WK, WOLOLOKINGDOMS, HD_EDITION_DLC and 5 more); asks for DE_AVAILABLE, DLC_TIGER, UP_EXTENSION, DLC_COW and 1 more
> 2. PLAYER_SETUP: 6 names (ABGAL, AT_PLAYER, AT_COLOR, AT_TEAM and 2 more); 3 changes to the game with `effect_amount`; asks for RND_AVAILABLE
> 3. PLAYER_SETUP: 3 changes to the game with `effect_amount`; asks for DE_AVAILABLE
> 4. LAND_GENERATION: 22 names (50%_A, 50%_B, 25%_A, 25%_B and 18 more); 18 other lands; asks for RND_AVAILABLE, 1_PLAYER_GAME, 25%_A, 25%_B and 22 more
> 5. LAND_GENERATION: 2 names (4v4, 2v2v2v2); the lands of the players; 19 other lands; asks for 50%_A, 50%_B, 3v3, 17%_A and 31 more
> 6. ELEVATION_GENERATION and TERRAIN_GENERATION and CONNECTION_GENERATION and OBJECTS_GENERATION: 10 names (DLC_WETBEACH, SEA_TOWER, JUNK_SHIP, PERCH_FISH and 5 more); hills; 9 patches of ground (WATER, FOREST, DIRT2, MED_WATER, DEEP_WATER); roads; 19 objects (REED_TREE, DLC_COW, TOWN_CENTER, SEA_TOWER, VILLAGER, ABGAL and 7 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 10 more
> 7. OBJECTS_GENERATION: 1 name (ROCK_KOTH); 10 objects (BOAR, DORADO, MARLIN1, MAP_REVEALER, GOLD, OUTLAW and 3 more); asks for NO_CENTER
> 8. OBJECTS_GENERATION: 2 objects (SEA_ROCKS_2, SEA_ROCKS_1); asks for DE_AVAILABLE
> 9. OBJECTS_GENERATION: 2 objects
>
> The script has 1,782 characters so far and stands in <PLAYER_SETUP>. Still open: `if DE_AVAILABLE`.
>
> Names that exist: AT_TEAM = 2, RND_AVAILABLE, ATTR_STORAGE_VALUE = 21, SET_ATTRIBUTE = 0, AT_COLOR = 1, AT_PLAYER = 0, ABGAL = 536, CONQUERORS_CD, USERPATCH_1.4, USERPATCH_1.5, HD_EDITION_BASE, HD_EDITION_DLC, WOLOLOKINGDOMS, DLC_NO_WK, DLC.
>
> The last lines:
> ```rms
> endif
>
>
>
> /* =================================================================================================== */
> <PLAYER_SETUP>
> if RND_AVAILABLE
> 	direct_placement
> else
> 	random_placement
> endif
> ai_info_map_type CUSTOM 0 0 0
> behavior_version 1
>
> #const ABGAL 536
>
> if RND_AVAILABLE
> #const AT_PLAYER 0
> #const AT_COLOR 1
> #const AT_TEAM 2
> #const SET_ATTRIBUTE 0
> #const ATTR_STORAGE_VALUE 21
> effect_amount SET_ATTRIBUTE FOREST_TREE ATTR_STORAGE_VALUE 500
>
> effect_amount SET_ATTRIBUTE ABGAL ATTR_NAME_ID 13353 /* boarding boat */
> effect_amount SET_ATTRIBUTE ABGAL ATTR_HERO_STATUS 2 /* cannot be converted */
> endif
>
> if DE_AVAILABLE
> 	effect_amount SET_ATTRIBUTE SEA_TOWER ATTR_HERO_STATUS 2 /* cannot be converted */
> 	effect_amount SET_ATTRIBUTE DOCK ATTR_HERO_STATUS 2 /* cannot be converted */
> 	effect_amount SET_ATTRIBUTE DOCK_F ATTR_HERO_STATUS 2 /* cannot be converted */
> ```
>
> Write chapter 4 of 9, and only that: LAND_GENERATION: 22 names (50%_A, 50%_B, 25%_A, 25%_B and 18 more); 18 other lands; asks for RND_AVAILABLE, 1_PLAYER_GAME, 25%_A, 25%_B and 22 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,593 characters, whole in the lesson itself.]*

---

### 337

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Islands, with oysters. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION: 17 names
> 2. TERRAIN_GENERATION: 2 names
> 3. TERRAIN_GENERATION: 18 names
> 4. TERRAIN_GENERATION: 41 patches of ground
> 5. TERRAIN_GENERATION: 41 patches of ground (LAYER_A, LAYER_C, WOODIES); asks for ISL_PERPLAYERFOREST7, ISL_PERPLAYERFOREST8
> 6. TERRAIN_GENERATION: 41 patches of ground (LAYER_C, WOODIES, LAYER_A); asks for ISL_PERPLAYERFOREST8B
> 7. TERRAIN_GENERATION: 34 patches of ground (WOODIES, LAYER_A, LAYER_C, LAYER_B, LAYER_E, LAYER_F)
> 8. OBJECTS_GENERATION: 32 names (GNR_NORMALTC, GNR_STARTVILLS, GNR_CLASSICSCOUT, GNR_GIVERELICS and 28 more); 11 objects (STONE, GOLD, RELIC, OYSTERS); asks for TINY_MAP, LUDIKRIS_MAP, INFINITE_RESOURCES, GNR_SPLITSTARTSTONES and 3 more
> 9. OBJECTS_GENERATION: 22 objects (GOLD, STONE); asks for MEDIUM_MAP, INFINITE_RESOURCES, LARGE_MAP, HUGE_MAP and 2 more
>
> The script has 51,435 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: GNR_FARS_CLASSIC, GNR_FARG_CLASSIC, GNR_FARSMODERN_GIVE, GNR_FARGMODERN_GIVE, GNR_MAP15STRAGGLE, GNR_MAPSTRAGGLE, GNR_STANDARDFISH, GNR_NORMALBIRDS, GNR_HOMESTRAGGLE, GNR_CLASSICLURES, GNR_GIVELURES, GNR_HUNTABLE_AVOID_BERRIES, GNR_HUNT3OR4CLASSIC, GNR_GIVEHUNT, GNR_HERDBDIST_CL, GNR_HERD22CLASSIC_B, GNR_HERD4CLASSIC_A, GNR_GIVEHERD_B, GNR_GIVEHERD_A, GNR_SPLITSTARTSTONES, GNR_SPLITSTARTGOLDS, GNR_STARTGOLD7M, GNR_STARTINGGOLD, GNR_6KER, and 29 more.
>
> Actor areas that are taken: 63 (STONE), 61 (GOLD), 62 (GOLD), 64 (STONE).
>
> The last lines:
> ```rms
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 23
> }
>
> create_object OYSTERS
> {
>   number_of_objects          2
>   set_place_for_every_player
>   number_of_groups 3
>   min_distance_group_placement 9
>   set_gaia_object_only
>   find_closest_to_map_center
> }
> create_object OYSTERS
> {
>   number_of_objects          2
>   set_place_for_every_player
>   set_gaia_object_only
>   set_tight_grouping
>   find_closest
>   terrain_to_place_on BEACH
>   ignore_terrain_restrictions
> }
> else
> create_object GOLD
> {
>   number_of_groups           2
>   number_of_objects          3
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 20
> }
>
> create_object STONE
> {
>   number_of_objects          2
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 23
> }
> endif
> endif
> ```
>
> Write chapter 9 of 9, and only that: OBJECTS_GENERATION: 22 objects (GOLD, STONE); asks for MEDIUM_MAP, INFINITE_RESOURCES, LARGE_MAP, HUGE_MAP and 2 more
> Close every block that you open.

**Vitruvius:** > *[Map of 4,871 characters, whole in the lesson itself.]*

---

[Next page](great_v1_23.md)
