# Giant maps, chapter by chapter, page 21 of 30

### 304

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Random River: water and med water, with salmon. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 80 names (FOREST_A, STRAGGLER_A, FOREST_B, STRAGGLER_B and 16 more); asks for TEMPERATE_BIOME, AUTMUMN_BIOME, MEDITERANEAN_BIOME, JUNGLE_BIOME and 4 more
> 2. PLAYER_SETUP: 96 names (BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE, DEER_TYPE and 8 more); asks for TEMPERATE_ANIMALS, JUNGLE_ANIMALS, ARID_ANIMALS, ALPINE_ANIMALS
> 3. LAND_GENERATION and ELEVATION_GENERATION and TERRAIN_GENERATION: the lands of the players; 9 other lands; hills; 47 patches of ground (LAND_A2, HILL_A, FOREST_A, PLACEHOLDER_1, PLACEHOLDER_2, LAND_A1 and 3 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 17 more
> 4. CONNECTION_GENERATION and OBJECTS_GENERATION: roads; 25 objects (TOWN_CENTER, ONGRID_PLACEHOLDER_2, VILLAGER, SCOUT, KING, CASTLE and 7 more); asks for REGICIDE, EMPIRE_WARS, DEATH_MATCH, DEFEND_WONDER and 1 more
> 5. OBJECTS_GENERATION: 15 objects (RELIC, SHOREFISH_TYPE, SALMON, BERRY_TYPE, GOLD, STONE and 7 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 3 more
>
> The script has 3,800 characters so far and stands in no section yet. No `if` is open.
>
> Names that exist: ALPINE_ANIMALS, ARID_ANIMALS, JUNGLE_ANIMALS, TEMPERATE_ANIMALS, HILL_A = 76, LAND_B = 77, LAND_A2 = 71, LAND_A1 = 5, STRAGGLER_B = 349, FOREST_B = 20, STRAGGLER_A = 1146, FOREST_A = 56, MUD_BIOME, GRAVEL_BIOME, ALPINE_BIOME, ARID_BIOME, JUNGLE_BIOME, MEDITERANEAN_BIOME, AUTMUMN_BIOME, TEMPERATE_BIOME.
>
> The last lines:
> ```rms
> 	#const FOREST_B 106 /* forest dead */
> 	#const STRAGGLER_B 1250 /* dead tree */
> 	#const LAND_A1 32 /* snow */
> 	#const LAND_A2 9 /* grass 3 */
> 	#const LAND_B 73 /* snow light */
> 	#const HILL_A 81 /* wet gravel */
>
> elseif GRAVEL_BIOME	#define ARID_ANIMALS
> 	#const FOREST_A 48 /* dragon */
> 	#const STRAGGLER_A 1051 /* dragon tree */
> 	#const FOREST_B 19 /* pine forest */
> 	#const STRAGGLER_B 350 /* pine */
> 	#const LAND_A1 102 /* desert gravel */
> 	#const LAND_A2 70 /* gravel */
> 	#const LAND_B 81 /* wet gravel */
> 	#const HILL_A 6 /* dirt 1 */
>
> elseif MUD_BIOME	#define JUNGLE_ANIMALS
> 	#const FOREST_A 56 /* rainforest */
> 	#const STRAGGLER_A 1146 /* rainforest tree */
> 	#const FOREST_B 20 /* oak bush */
> 	#const STRAGGLER_B 349 /* oak */
> 	#const LAND_A1 5 /* leaves */
> 	#const LAND_A2 71 /* underbrush leaves */
> 	#const LAND_B 77 /* underbrush jungle */
> 	#const HILL_A 76 /* mud */
> endif
> ```
>
> Write chapter 2 of 5, and only that: PLAYER_SETUP: 96 names (BERRY_TYPE, SHEEP_TYPE, BOAR_TYPE, DEER_TYPE and 8 more); asks for TEMPERATE_ANIMALS, JUNGLE_ANIMALS, ARID_ANIMALS, ALPINE_ANIMALS
> Close every block that you open.

**Vitruvius:** > *[Map of 6,025 characters, whole in the lesson itself.]*

> **They ask:** This chapter cannot be joined yet:
> - there is an `endif` too many
>
> Write the whole chapter again, mended.

**Vitruvius:** > *[Map of 6,019 characters, whole in the lesson itself.]*

---

### 305

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Sheepfold: grass, ice and gravel default, with deadtree, africanbush and granary. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 29 names
> 2. LAND_GENERATION: the lands of the players; 65 other lands; asks for TRUE
> 3. LAND_GENERATION: 70 other lands
> 4. LAND_GENERATION: 70 other lands (part 2)
> 5. LAND_GENERATION: 70 other lands (part 3)
> 6. LAND_GENERATION: 70 other lands (part 4)
> 7. LAND_GENERATION: 70 other lands (part 5)
> 8. LAND_GENERATION: 70 other lands (part 6)
> 9. LAND_GENERATION: 70 other lands (part 7)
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
> The script has 28,815 characters so far and stands in <LAND_GENERATION>. Still open: `if TRUE`.
>
> Names that exist: EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, BLANKOBJECT = 647, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, ONGRID_PLACEHOLDER = 278, S_STRAGGLER = 1250, HERDABLE_B = 1060, HERDABLE_A = 1245, ROCK2 = 1323, FALCON = 1056, SHEEP_DEAD = 595, BUSH_FOREST = 89, WET_ROCK = 82, WET_GRAVEL = 81, UNDERBURSH = 71, and 5 more.
>
> The last lines:
> ```rms
>   land_position 3 68
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 3 69
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 3 70
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 3 71
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 3 72
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 3 73
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 3 74
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 3 75
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 3 76
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 3 77
>   base_size 1
>   number_of_tiles 0
> }
> ```
>
> Write chapter 6 of 29, and only that: LAND_GENERATION: 70 other lands (part 4)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,510 characters, whole in the lesson itself.]*

---

### 306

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
> 24. LAND_GENERATION: 10 other lands; asks for LARGE_MOUNTAIN_C
> 25. LAND_GENERATION: 10 other lands (part 3)
> 26. LAND_GENERATION: 5 other lands (part 3)
> 27. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_A
> 28. LAND_GENERATION: 10 other lands (part 4)
> 29. LAND_GENERATION: 10 other lands (part 5)
> 30. LAND_GENERATION: 10 other lands (part 6)
> 31. LAND_GENERATION: 10 other lands (part 7)
> 32. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_B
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
> The script has 160,414 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_A`.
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
> 			land_position rnd(48,49) 17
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
> 			land_position rnd(48,49) 19
> 			land_id 500
> 		}
> ```
>
> Write chapter 28 of 78, and only that: LAND_GENERATION: 10 other lands (part 4)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,528 characters, whole in the lesson itself.]*

---

### 307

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
> 22. OBJECTS_GENERATION: 28 objects (PH_GENERIC_OFF); asks for PRELIMINARIES, TINY_MAP, SMALL_MAP, MEDIUM_MAP and 6 more
> 23. OBJECTS_GENERATION: 44 objects (PH_GENERIC_OFF, MOUNTAIN_SAND_A, MOUNTAIN_SAND_B)
> 24. OBJECTS_GENERATION: 2 names (TOWN_HERDABLE); 17 objects (PH_GENERIC_ON, PH_GENERIC_OFF, ESCALATION_REVEALER, PH_COMPOSITE_OFF, PH_COMPOSITE_ON, WALL); asks for CENTRALISE_OBJECT, NOMAD_START, EMPIRE_WARS_MODE, ESCALATION_MODE and 16 more
> 25. OBJECTS_GENERATION: 17 objects (PH_COMPOSITE_ON, MONASTERY, PH_COMPOSITE_OFF, PH_GENERIC_ON, PH_GENERIC_OFF, SHRUB and 1 more); asks for CAPTURE_THE_RELIC, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START and 4 more
> 26. OBJECTS_GENERATION: 12 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE
> 27. OBJECTS_GENERATION: 13 objects (PH_GENERIC_OFF, STONE, GOLD); asks for DEBUG_MODE, EMPIRE_WARS_MODE, SMALL_MAP, MEDIUM_MAP
> 28. OBJECTS_GENERATION: 1 name (LIMIT_GENERATION); 14 objects (PH_GENERIC_OFF, PH_GENERIC_ON, HERDABLE_A, LUREABLE_A); asks for DEATH_MATCH, INFINITE_RESOURCES, TOWN_HERDABLE, DEBUG_MODE and 7 more
> 29. OBJECTS_GENERATION: 5 objects (PREDATOR_A, O_STRAGGLER, TREE_DEAD, RELIC); asks for DEATH_MATCH, NOMAD_START, EMPIRE_WARS_MODE, LEGACY_RELICS and 7 more
> 30. OBJECTS_GENERATION: 9 objects
> 31. OBJECTS_GENERATION: 13 names
> 32. OBJECTS_GENERATION: 12 objects
> 33. OBJECTS_GENERATION: 9 objects
> 34. OBJECTS_GENERATION: 4 names
> 35. OBJECTS_GENERATION: 9 names
> 36. OBJECTS_GENERATION: 2 objects
> 37. OBJECTS_GENERATION: 1 object
>
> The script has 147,081 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`.
>
> Names that exist: PH_COMPOSITE_OFF = 645, PH_COMPOSITE_ON = 602, PH_GENERIC_OFF = 649, PH_GENERIC_ON = 600, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START, EMPIRE_WARS_MODE, FLAG_A = 600, MONASTERY = 104, SHRUB = 59, S_STRAGGLER = 1248, TOWN_HERDABLE, INVALID_FOREST, VALID_FOREST, EIGHT_GENERATION, SEVEN_GENERATION, SIX_GENERATION, FIVE_GENERATION, FOUR_GENERATION, THREE_GENERATION, TWO_GENERATION, ONE_GENERATION, AVOID_SPAWN_SPECIFIC, and 823 more.
>
> Actor areas that are taken: 6058 (PH_GENERIC_OFF), 6059 (PH_GENERIC_OFF), 6060 (PH_GENERIC_OFF), 6061 (PH_GENERIC_OFF), 6062 (PH_GENERIC_OFF), 6063 (PH_GENERIC_OFF), 6064 (PH_GENERIC_OFF), 5040 (PH_GENERIC_OFF), 5041 (PH_GENERIC_OFF), 5042 (PH_GENERIC_OFF), 5043 (PH_GENERIC_OFF), 500 (MOUNTAIN_SAND_A), 1 (PH_GENERIC_OFF), 2 (PH_COMPOSITE_OFF), 5200 (PH_GENERIC_OFF), 5210 (PH_GENERIC_OFF), 3 (PH_COMPOSITE_OFF), 4 (WALL), 200 (PH_COMPOSITE_OFF), 210 (PH_COMPOSITE_OFF).
>
> The last lines:
> ```rms
> 				if NOMAD_START
> 				else
> 					avoid_actor_area 6010 /* Minimum Player Distance */
> 				endif
>
> 				if NOMAD_START
> 					second_object WATCH_TOWER
> 				else
> 					second_object CASTLE
> 				endif
> 			}
>
> 			if CENTRALISE_OBJECT
> 				create_object PH_COMPOSITE_ON
> 			else
> 				create_object PH_COMPOSITE_OFF
> 			endif
> 			{
> 				second_object KING
> 				set_place_for_every_player
> 				find_closest
>
> 				max_distance_to_other_zones 2
> 				avoid_forest_zone 1
> 				avoid_cliff_zone 1
> 				min_distance_to_map_edge 4
>
> 				actor_area 210
> 				actor_area_radius 1
>
> 				avoid_actor_area 2 /* Villagers */
> 				avoid_actor_area 3 /* Scout */
>
> 				if NOMAD_START
> 					if REGICIDE
> 						avoid_actor_area 6003 /* Minimum Player Distance */
> 					elseif CAPTURE_THE_RELIC
> 						avoid_actor_area 6002 /* Minimum Player Distance */
> 					endif
> 				else
> 					avoid_actor_area 6005 /* Minimum Player Distance */
> 				endif
> 			}
> 		endif
> ```
>
> Write chapter 25 of 37, and only that: OBJECTS_GENERATION: 17 objects (PH_COMPOSITE_ON, MONASTERY, PH_COMPOSITE_OFF, PH_GENERIC_ON, PH_GENERIC_OFF, SHRUB and 1 more); asks for CAPTURE_THE_RELIC, CENTRALISE_OBJECT, FAR_MONASTERY, NOMAD_START and 4 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,944 characters, whole in the lesson itself.]*

---

### 308

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Canals: shallows and water shallow, with oysters. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP: 28 names
> 2. LAND_GENERATION: 11 names
> 3. LAND_GENERATION: 22 other lands
> 4. LAND_GENERATION: 22 other lands
> 5. LAND_GENERATION: 22 other lands
> 6. LAND_GENERATION: 22 other lands (part 4)
> 7. LAND_GENERATION: 22 other lands (part 5)
> 8. LAND_GENERATION: 22 other lands (part 6)
> 9. LAND_GENERATION: 22 other lands (part 7)
> 10. LAND_GENERATION: 22 other lands (part 8)
> 11. LAND_GENERATION: 22 other lands (part 9)
> 12. LAND_GENERATION: 22 other lands (part 10)
> 13. CLIFF_GENERATION: the lands of the players; 18 other lands; asks for MAPSIZE_MINI, MAPSIZE_TINY, MAPSIZE_SMALL, MAPSIZE_MEDIUM and 10 more
> 14. TERRAIN_GENERATION: 42 patches of ground (PLACEHOLDER_TERRAIN_A, OUTSIDE_FOREST, SPAWN_TERRAIN); asks for MAPSIZE_ABOVE_MONSTROUS, MAPSIZE_ABOVE_INCREDIBLE, MAPSIZE_ABOVE_COLOSSAL, MAPSIZE_ABOVE_ENORMOUS and 2 more
> 15. TERRAIN_GENERATION: 41 patches of ground
> 16. TERRAIN_GENERATION: 65 patches of ground
> 17. CONNECTION_GENERATION: remarks and small settings
> 18. OBJECTS_GENERATION: 35 names
>
> The script has 52,937 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: FOREST_ZONE = 0, FOREST_IDENTIFICATION = 500, FOREST_ELEVATION = 0, FOREST_AVOIDANCE = 0, FOREST_CLUMPING = 15, FOREST_BASE = 2, OUTSIDE_FOREST = 19, CONFINED_INCREASE = 1, WATER_POND, MIDDLE_TERRAIN = 100, OUTSIDE_FOREST_VARIATION = 21, EDGE_TERRAIN = 5, BASE_BLEND_D = 76, BASE_BLEND_C = 122, BASE_BLEND_B = 5, BASE_BLEND_A = 3, BASE_TERRAIN = 0, BASE_FOREST_VARIATION = 20, BASE_FOREST = 20, SPAWN_BLEND_B = 122, SPAWN_BLEND_A = 100, SPAWN_TERRAIN = 76, SPAWN_FOREST = 48, SEABED_TERRAIN = 2, and 9 more.
>
> The last lines:
> ```rms
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 24 9 }
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 25 9 }
> 	create_land { terrain_type OUTSIDE_FOREST number_of_tiles rnd(16,32) base_size FOREST_BASE set_circular_base clumping_factor FOREST_CLUMPING base_elevation FOREST_ELEVATION zone FOREST_ZONE other_zone_avoidance_distance FOREST_AVOIDANCE land_id FOREST_IDENTIFICATION land_position 26 8 }
> ```
>
> Write chapter 10 of 18, and only that: LAND_GENERATION: 22 other lands (part 8)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,357 characters, whole in the lesson itself.]*

---

### 309

> **They ask:** Two chapters of my map both use `actor_area 20`. Is that bad?

**Vitruvius:** Only if they mean different things. An area belongs to a number, not to a chapter. Whatever says `avoid_actor_area 20` avoids both. If that is what you want, good. If not, give the second another number, and use ranges: 20 to 29 for mines, 30 to 39 for animals, and so on.

---

### 310

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Arena: grass2, grass and grass3, with forage, pinetree and oaktree.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and TERRAIN_GENERATION and OBJECTS_GENERATION: 2 names (ASIAN_MAP, ALPINE_MAP); the lands of the players; 1 other land; 12 patches of ground (BAMBOO, PINE_FOREST, FOREST, GRASS3, DIRT, DIRT3 and 1 more); asks for ALPINE_MAP, ASIAN_MAP
> 2. OBJECTS_GENERATION: 29 objects (TOWN_CENTER, VILLAGER, SCOUT, RELIC, WALL, KING and 11 more); asks for ASIAN_MAP, ALPINE_MAP, REGICIDE, TROPICAL_MAP and 4 more
> 3. OBJECTS_GENERATION: 31 objects (GOLD, STONE, PALMTREE, PINETREE, BAMBOO_TREE, OAKTREE and 6 more); asks for SMALL_MAP, MEDIUM_MAP, LARGE_MAP, HUGE_MAP and 7 more
> 4. CONNECTION_GENERATION: roads
>
> The script has 4,498 characters so far and stands in <OBJECTS_GENERATION>. No `if` is open.
>
> Names that exist: ALPINE_MAP, ASIAN_MAP.
>
> The last lines:
> ```rms
> {
>   base_terrain                   GRASS
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> endif
>
> /* TERTIARY PATCH */
>
> if ASIAN_MAP
>    create_terrain GRASS
> {
>   base_terrain                   GRASS2
>   number_of_clumps               30
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> elseif ALPINE_MAP
> create_terrain GRASS
> {
>   base_terrain                   GRASS2
>   number_of_clumps               30
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> else
> create_terrain DIRT3
> {
>   base_terrain                   GRASS
>   number_of_clumps               30
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> endif
>
> /* ****************************************************** */
> <OBJECTS_GENERATION>
> ```
>
> Write chapter 2 of 4, and only that: OBJECTS_GENERATION: 29 objects (TOWN_CENTER, VILLAGER, SCOUT, RELIC, WALL, KING and 11 more); asks for ASIAN_MAP, ALPINE_MAP, REGICIDE, TROPICAL_MAP and 4 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,378 characters, whole in the lesson itself.]*

---

### 311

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
> 45. LAND_GENERATION: 10 other lands (part 18)
> 46. LAND_GENERATION: 10 other lands (part 19)
> 47. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_E
> 48. LAND_GENERATION: 10 other lands (part 20)
> 49. LAND_GENERATION: 10 other lands (part 21)
> 50. LAND_GENERATION: 10 other lands (part 22)
> 51. LAND_GENERATION: 10 other lands (part 23)
> 52. LAND_GENERATION: 10 other lands; asks for ENORMOUS_MOUNTAIN_F
> 53. LAND_GENERATION: 10 other lands (part 24)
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
> The script has 297,648 characters so far and stands in <LAND_GENERATION>. Still open: `if ENORMOUS_MOUNTAIN_E`.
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
> 			land_position rnd(54,56) 37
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
> 			land_position rnd(54,56) 39
> 			land_id 500
> 		}
> ```
>
> Write chapter 49 of 78, and only that: LAND_GENERATION: 10 other lands (part 21)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,528 characters, whole in the lesson itself.]*

---

### 312

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Random World: med water, water and ice, with rock, oaktree and transport ship.
>
> The table of contents:
> 1. PLAYER_SETUP: 50 names (MAINLAND, TERRAIN_BLOCKER, HERDABLE, BIRD and 14 more); 1 change to the game with `effect_amount`; asks for BATTLE_ROYALE, LUDIKRIS_MAP, GIGANTIC_MAP, HUGE_MAP and 7 more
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
> The script has 24,457 characters so far and stands in <LAND_GENERATION>. No `if` is open.
>
> Names that exist: MAINLAND = 76, GIGANTIC_MAP, SWAMP_SHALLOW = 111, ICE_CROSSING = 26, ICE_BEACH = 37, OUTER_TERRAIN = 23, LARGE_HUNT = 48, SMALL_HUNT = 1239, BIG_FISH2 = 455, BIG_FISH = 455, BIRD = 1028, HERDABLE = 1060, TERRAIN_BLOCKER = 1613, FROZEN_MAP, SAVANNAHLAND, DIRTLAND, DRYLAND, FROZEN_MAP_CHANCE.
>
> The last lines:
> ```rms
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	18	89	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	19	90	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	20	91	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	22	92	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	23	93	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	25	94	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	26	95	clumping_factor 40 }
> create_land {	terrain_type MED_WATER	base_size 5	number_of_tiles 1	land_position 	27	95	clumping_factor 40 }
> ```
>
> Write chapter 5 of 10, and only that: LAND_GENERATION: the lands of the players; 50 other lands; asks for TINY_MAP, SMALL_MAP, GIGANTIC_MAP, HUGE_MAP and 2 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,110 characters, whole in the lesson itself.]*

---

### 313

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
> 19. LAND_GENERATION: 70 other lands (part 8)
> 20. LAND_GENERATION: 70 other lands (part 9)
> 21. LAND_GENERATION: 70 other lands (part 10)
> 22. LAND_GENERATION: 69 other lands (part 10)
> 23. LAND_GENERATION: 69 other lands (part 11)
> 24. ELEVATION_GENERATION: 49 other lands; hills
> 25. TERRAIN_GENERATION: 62 patches of ground (DLC_ROCK, GRASS3, GRASS2, WATER, GRAVEL_DEFAULT, ICE and 1 more)
> 26. TERRAIN_GENERATION: 56 patches of ground (DIRT3, ICE, BUSH_FOREST, FOREST, GRASS, GRAVEL_DEFAULT)
> 27. CONNECTION_GENERATION and OBJECTS_GENERATION: 1 name (GRASS_PATCH_GREEN); 20 patches of ground (GRASS, DLC_DESERTGRAVEL, WET_GRAVEL, GRAVEL_DEFAULT, FARM_DEAD, FARM_33% and 4 more); roads; 19 objects (BLANKOBJECT, PH_NEUTRAL_OFF, ROCK2, DLC_DEADTREE, DLC_GRANARY, SHEEP and 6 more); asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 5 more
> 28. OBJECTS_GENERATION: 37 objects
> 29. OBJECTS_GENERATION: 5 names
>
> The script has 139,027 characters so far and stands in <LAND_GENERATION>. Still open: `if TRUE`.
>
> Names that exist: EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, BLANKOBJECT = 647, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, ONGRID_PLACEHOLDER = 278, S_STRAGGLER = 1250, HERDABLE_B = 1060, HERDABLE_A = 1245, ROCK2 = 1323, FALCON = 1056, SHEEP_DEAD = 595, BUSH_FOREST = 89, WET_ROCK = 82, WET_GRAVEL = 81, UNDERBURSH = 71, and 5 more.
>
> The last lines:
> ```rms
>   land_position 98 92
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 98 94
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 99 0
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 99 1
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 99 2
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 99 3
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 99 4
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 99 5
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 99 6
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 99 7
>   base_size 1
>   number_of_tiles 0
> }
> ```
>
> Write chapter 23 of 29, and only that: LAND_GENERATION: 69 other lands (part 11)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,494 characters, whole in the lesson itself.]*

---

### 314

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Random World: med water, water and ice, with rock, oaktree and transport ship.
>
> Write no script yet. Give the table of contents: 10 numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. The names of the map come first, then the sections in the order of the game: PLAYER_SETUP, LAND_GENERATION, ELEVATION_GENERATION, CLIFF_GENERATION, TERRAIN_GENERATION, CONNECTION_GENERATION, OBJECTS_GENERATION. Every player must get a Town Center, villagers and a king for Regicide.

**Vitruvius:** 1. PLAYER_SETUP: 50 names (MAINLAND, TERRAIN_BLOCKER, HERDABLE, BIRD and 14 more); 1 change to the game with `effect_amount`; asks for BATTLE_ROYALE, LUDIKRIS_MAP, GIGANTIC_MAP, HUGE_MAP and 7 more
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

### 315

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Random World: med water, water and ice, with rock, oaktree and transport ship.
>
> The table of contents:
> 1. PLAYER_SETUP: 53 names (MAINLAND, TERRAIN_BLOCKER, HERDABLE, BIRD and 14 more); 1 change to the game with `effect_amount`; asks for BATTLE_ROYALE, LUDIKRIS_MAP, GIGANTIC_MAP, HUGE_MAP and 7 more
> 2. LAND_GENERATION: 59 other lands
> 3. LAND_GENERATION: 60 other lands
> 4. LAND_GENERATION: 60 other lands (part 2)
> 5. LAND_GENERATION: the lands of the players; 50 other lands; asks for TINY_MAP, SMALL_MAP, GIGANTIC_MAP, HUGE_MAP and 2 more
> 6. LAND_GENERATION: 4 other lands
> 7. ELEVATION_GENERATION: 1 name
> 8. TERRAIN_GENERATION: 17 patches of ground
> 9. TERRAIN_GENERATION: asks for FROZEN_MAP
> 10. OBJECTS_GENERATION: 2 names
>
> Write chapter 1 of 10, and only that: PLAYER_SETUP: 53 names (MAINLAND, TERRAIN_BLOCKER, HERDABLE, BIRD and 14 more); 1 change to the game with `effect_amount`; asks for BATTLE_ROYALE, LUDIKRIS_MAP, GIGANTIC_MAP, HUGE_MAP and 7 more
> Close every block that you open.

**Vitruvius:** > *[Map of 5,112 characters, whole in the lesson itself.]*

---

### 316

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Arabia: snow, water shallow and snow light. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 100 names (MAPSCALE_MODIFIER, COLLAPSE, PALAEARCTIC_EUROPE_MEDITERRANEAN, THEME_SELECTION and 27 more); asks for ANTIQUITY_MODE, THEME_SELECTION, RND_SPAWN_FOREST_NEAR, RND_SPAWN_FOREST_FEW and 7 more
> 2. before the first section: 52 names (GOODBYE_PONDS, RND_SPAWN_PONDS_NONE, RND_SPAWN_PONDS_ONE, RND_SPAWN_PONDS_TWO and 40 more); asks for GOODBYE_PONDS, EMPIRE_WARS_MODE, RND_SPAWN_FOREST_FEW, EXTREME_ELEVATION and 1 more
> 3. before the first section: 211 names (STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN, SPAWN_TERRAIN and 27 more); asks for OVERWRITES, MAP_CONSTANTS, AFROTROPICAL_TROPICAL, NEOTROPICAL_TROPICAL and 6 more
> 4. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 40 names (CONFINED_INCREASE, SPAWN_ELEVATION_TILES, SPAWN_ELEVATION_CLUMPS, BASE_ELEVATION_TILES and 5 more); 1 change to the game with `effect_amount`; the lands of the players; 1 other land; hills; asks for CONFINED_SETUP, DEBUG_MODE, RND_SPAWN_FOREST_NEAR, RND_SPAWN_FOREST_MEDIUM and 33 more
> 5. TERRAIN_GENERATION: 24 names (PLAYER_FOREST_CLUMPS, PLAYER_FOREST_BASE_COUNT, PLAYER_FOREST_TILES, PLAYER_FOREST_AVOIDANCE and 7 more); 49 patches of ground (FOREST_PLACEHOLDER, WATER_SHALLOW, STRAGGLER_FOREST, STRAGGLER_FOREST_VARIATION, BASE_FOREST, BASE_FOREST_VARIATION_A and 8 more); asks for RND_GLOBAL_FOREST_SIZE_SMALL, RND_GLOBAL_FOREST_SIZE_MEDIUM, RND_GLOBAL_FOREST_SIZE_LARGE, RND_GLOBAL_FOREST_AMOUNT_FEW and 25 more
> 6. OBJECTS_GENERATION: remarks and small settings
> 7. OBJECTS_GENERATION: 31 names
> 8. OBJECTS_GENERATION: 2 names
> 9. OBJECTS_GENERATION: 3 objects
>
> Write chapter 1 of 9, and only that: before the first section: 100 names (MAPSCALE_MODIFIER, COLLAPSE, PALAEARCTIC_EUROPE_MEDITERRANEAN, THEME_SELECTION and 27 more); asks for ANTIQUITY_MODE, THEME_SELECTION, RND_SPAWN_FOREST_NEAR, RND_SPAWN_FOREST_FEW and 7 more
> Close every block that you open.

**Vitruvius:** > *[Map of 7,637 characters, whole in the lesson itself.]*

---

### 317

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
> 29. OBJECTS_GENERATION: 5 objects
> 30. OBJECTS_GENERATION: 9 objects
> 31. OBJECTS_GENERATION: 13 names
> 32. OBJECTS_GENERATION: 12 objects
> 33. OBJECTS_GENERATION: 9 objects (PH_GENERIC_OFF, MINING_CAMP, VILLAGER, LUMBER_CAMP)
> 34. OBJECTS_GENERATION: 4 names (LM_A, LF_A, LM_B, LF_B); 9 objects (LUMBER_CAMP, VILLAGER, PH_GENERIC_OFF, HOUSE, BARRACKS, BLACKSMITH and 2 more); asks for ESCALATION_MODE, CENTRALISE_OBJECT, LM_A, LF_A
> 35. OBJECTS_GENERATION: 9 names (LM_C, LF_C, LM_D, LF_D and 5 more); 25 objects (LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF, LUMBER_CAMP, VILLAGER, HOUSE and 3 more); asks for CENTRALISE_OBJECT, LM_B, LF_B, LM_C and 9 more
> 36. OBJECTS_GENERATION: 2 objects (RELIC); asks for BALANCED_RELICS, LUDIKRIS_MAP, 1_PLAYER_GAME, 2_PLAYER_GAME and 12 more
> 37. OBJECTS_GENERATION: 1 object (RELIC); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME and 10 more
>
> The script has 222,234 characters so far and stands in <OBJECTS_GENERATION>. Still open: `the else of TERRAIN_DEBUGGING`, then `if BALANCED_RELICS`, then `the else of LUDIKRIS_MAP`.
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, LIMIT_GENERATION, TOWN_HERDABLE, INVALID_FOREST, VALID_FOREST, EIGHT_GENERATION, SEVEN_GENERATION, SIX_GENERATION, FIVE_GENERATION, FOUR_GENERATION, THREE_GENERATION, and 838 more.
>
> Actor areas that are taken: 1100 (VILLAGER), 1030 (PH_GENERIC_ON), 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 501 (PH_GENERIC_ON), 502 (PH_GENERIC_ON).
>
> The last lines:
> ```rms
> 							min_distance_group_placement 20
> 						elseif 6_PLAYER_GAME
> 							min_distance_group_placement 19
> 						elseif 7_PLAYER_GAME
> 							min_distance_group_placement 18
> 						elseif 8_PLAYER_GAME
> 							min_distance_group_placement 17
> 						else
> 							min_distance_group_placement 21
> 						endif
> 					endif
>
> 					max_distance_to_other_zones 4
> 					avoid_forest_zone 2
> 					avoid_cliff_zone 2
> 					min_distance_to_map_edge 2
>
> 					actor_area 100
> 					actor_area_radius 6
>
> 					avoid_actor_area 41 /* Far Ungulate */
> 					avoid_actor_area 802 /* Minimum Primary Gold Divider */
> 					avoid_actor_area 812 /* Minimum Secondary Gold Divider */
> 					avoid_actor_area 822 /* Minimum Tertiary Gold Divider */
> 					avoid_actor_area 902 /* Minimum Primary Stone Divider */
> 					avoid_actor_area 912 /* Minimum Secondary Stone Divider */
> 					avoid_actor_area 4100 /* Far Ungulate Origin */
> 				}
> ```
>
> Write chapter 37 of 37, and only that: OBJECTS_GENERATION: 1 object (RELIC); asks for 1_PLAYER_GAME, 2_PLAYER_GAME, TINY_MAP, 3_PLAYER_GAME and 10 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,464 characters, whole in the lesson itself.]*

---

### 318

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Karsts, in the European manner, with wall and monastery. It should also work as Empire Wars.
>
> The table of contents:
> 1. before the first section: 5 names
> 2. before the first section: 55 names
> 3. before the first section: 142 names (WATER_A, WATER_B, WATER_C, TERRAIN_SHALLOWS and 23 more); asks for THEME_CONSTANTS, THEME_CUSTOM, THEME_EUROPEAN, TWO_A and 13 more
> 4. before the first section: 144 names (PREDATOR_A, PREDATOR_B, NERITIC_A, AQUATIC_A and 24 more); asks for SIX_A, SIX_B, SIX_C, SIX_D and 10 more
> 5. before the first section: 230 names (UNGULATE_A, UNGULATE_B, LUREABLE_A, LUREABLE_B and 24 more); asks for THREE_A, THREE_B, THREE_C, TWO_A and 12 more
> 6. before the first section: 165 names (ORIGIN_PLACEHOLDER, PLACEHOLDER_TERRAIN, PLACEHOLDER_FOREST, REPLACE_A and 160 more); asks for CUSTOM_CONSTANTS, SECURE_FOREST, TERRAIN_CONSTANTS, WILD_ANIMALS
> 7. before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> 8. before the first section: 302 names (BARRACKS, ARCHERY_RANGE, STABLE, SIEGE_WORKSHOP and 298 more); asks for BUILDING_CONSTANTS, DEFENSIVE_STRUCTURES, HOUSE_OBJECTS, DECAYING_OBJECT and 3 more
> 9. PLAYER_SETUP: 12 names (PRELIMINARIES, ESCALATION_MODE, EMPIRE_WARS_MODE, FEUDAL_AGE_START and 4 more); 67 changes to the game with `effect_amount`; asks for PRELIMINARIES, LEGACY_CODE, EMPIRE_WARS, EW_TESTING and 8 more
> 10. PLAYER_SETUP: 17 names (PH_GENERIC_ON, PH_GENERIC_OFF, PH_LAND_ON, PH_LAND_OFF and 13 more); 127 changes to the game with `effect_amount`
> 11. LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: the lands of the players; 1 other land; hills; cliffs; asks for TINY_MAP, SMALL_MAP, MEDIUM_MAP, LARGE_MAP and 11 more
> 12. TERRAIN_GENERATION: 46 names
> 13. TERRAIN_GENERATION: 57 patches of ground
> 14. TERRAIN_GENERATION: 10 patches of ground
> 15. TERRAIN_GENERATION: 7 patches of ground
> 16. TERRAIN_GENERATION: 54 patches of ground
> 17. TERRAIN_GENERATION: 52 patches of ground
> 18. TERRAIN_GENERATION: 56 patches of ground
> 19. TERRAIN_GENERATION: 37 patches of ground
> 20. OBJECTS_GENERATION: remarks and small settings
> 21. OBJECTS_GENERATION: asks for TERRAIN_DEBUGGING
> 22. OBJECTS_GENERATION: 28 objects
> 23. OBJECTS_GENERATION: 38 objects
> 24. OBJECTS_GENERATION: 2 names
> 25. OBJECTS_GENERATION: 10 objects
> 26. OBJECTS_GENERATION: 22 objects
> 27. OBJECTS_GENERATION: 1 name
> 28. OBJECTS_GENERATION: 10 objects
> 29. OBJECTS_GENERATION: 13 names
> 30. OBJECTS_GENERATION: 14 objects
> 31. OBJECTS_GENERATION: 6 objects
> 32. OBJECTS_GENERATION: 4 names
> 33. OBJECTS_GENERATION: 9 names
> 34. OBJECTS_GENERATION: 2 objects
> 35. OBJECTS_GENERATION: 1 object
>
> The script has 32,738 characters so far and stands in no section yet. Still open: `if CUSTOM_CONSTANTS`.
>
> Names that exist: RESOURCE_OBJECTS, FISH_EXTRA = 459, FISH_DOLPHIN = 61, FISH_MARLIN_B = 451, FISH_MARLIN_A = 450, FISH_DORADO = 455, FISH_PERCH = 53, FISH_SALMON = 456, FISH_TUNA = 457, FISH_SNAPPER = 458, BOX_TURTLES = 1141, SHORE_FISH = 69, SEAGULLS = 303, FALCON = 1056, STORK = 1028, VULTURE = 1305, DOG = 862, MACAW = 816, HAWK = 96, SNOW_LEOPARD = 1241, KOMODO_DRAGON = 1135, CROCODILE = 1031, LION = 1029, TIGER = 1137, and 227 more.
>
> The last lines:
> ```rms
> 		#const FALCON 1056 /* Found in deserts, mangroves, tundra, dry forests and mountains */
> 		#const SEAGULLS 303 /* Will not fly around like other birds. Will stay in a patch of 3x3 tiles */
>
> 		#const SHORE_FISH 69 /* Contains 200 food */
> 		#const BOX_TURTLES 1141 /* Contains 200 food */
>
> 		#const FISH_SNAPPER 458 /* Contains 225 food */
> 		#const FISH_TUNA 457 /* Contains 225 food */
> 		#const FISH_SALMON 456 /* Contains 225 food */
> 		#const FISH_PERCH 53 /* Contains 200 food */
> 		#const FISH_DORADO 455 /* Contains 225 food */
> 		#const FISH_MARLIN_A 450 /* Contains 350 food */
> 		#const FISH_MARLIN_B 451 /* Contains 350 food */
> 		#const FISH_DOLPHIN 61 /* Contains 350 food */
> 		#const FISH_EXTRA 459 /* Contains 225 food - named FISH5 with salmon appearance */
> 	endif
>
> 	#define RESOURCE_OBJECTS /* ---- Miscellaneous Resources ---- */
> ```
>
> Write chapter 7 of 35, and only that: before the first section: 250 names (TREE_OAK, TREE_PALM, TREE_JUNGLE, TREE_BAMBOO and 246 more); asks for RESOURCE_OBJECTS, UNIT_CONSTANTS
> Close every block that you open.

**Vitruvius:** > *[Map of 8,323 characters, whole in the lesson itself.]*

---

### 319

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Dorothea Quarry: shallows, water shallow and water medium, with oysters. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION and ELEVATION_GENERATION and CLIFF_GENERATION: 31 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 26 more); the lands of the players; 5 other lands; hills; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, MAPSIZE_BELOW_SMALL and 15 more
> 2. TERRAIN_GENERATION and CONNECTION_GENERATION: 25 patches of ground (WATER_SHALLOW, HILL_TERRAIN, BASE_BLEND_A, BASE_TERRAIN, BASE_BLEND_B, SPAWN_TERRAIN and 7 more); roads; asks for 2_PLAYER_GAME
> 3. OBJECTS_GENERATION: 12 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, FORAGE_BUSH_PRIMARY_CAA_A and 8 more); 10 objects (PLACEHOLDER_GENERIC, GOLD, STONE, HUNTABLE_B); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 1 more
> 4. OBJECTS_GENERATION: 4 names (PREDATOR_DISTANCE, FRESHWATER_COUNT, SALTWATER_COUNT, EXTRA_STUFF); 8 objects (OYSTERS, RELIC); asks for DEATH_MATCH
> 5. OBJECTS_GENERATION: asks for EXTRA_STUFF
> 6. OBJECTS_GENERATION: 8 names (LUMBERJACK_COUNT, LUMBER_CAMP_SPACING, LUMBER_CAMP_ACTOR_AREA, LUMBER_CAMP_DISTANCE and 1 more); 4 objects (LUMBER_CAMP, VILLAGER, PLACEHOLDER_GENERIC); asks for EMPIRE_WARS_MODE, LIMITED_LUMBER_CAMPS, NOMAD_START, 2_PLAYER_GAME and 3 more
> 7. OBJECTS_GENERATION: 1 name
>
> The script has 5,588 characters so far and stands in <CLIFF_GENERATION>. No `if` is open.
>
> Names that exist: HILL_TERRAIN = 76, BASE_BLEND_D = 5, BASE_BLEND_C = 76, BASE_BLEND_B = 122, BASE_BLEND_A = 0, BASE_TERRAIN = 100, BASE_FOREST = 104, SPAWN_BLEND_C = 3, SPAWN_BLEND_B = 100, SPAWN_BLEND_A = 76, SPAWN_TERRAIN = 0, CONFINED_INCREASE = 1, WATER_POND, HERDABLE_TERRAIN = 76, STONE_PRIMARY_TERRAIN = 76, GOLD_PRIMARY_TERRAIN = 76, FORAGE_BUSH_PRIMARY = 76, WATER_FOREST = 90, BASE_FOREST_VARIATION = 10, SPAWN_FOREST = 48, SEABED_TERRAIN = 2, BEACH_TERRAIN = 2, STRAGGLER_NEUTRAL = 1248, STRAGGLER_SPAWN = 1350, and 6 more.
>
> The last lines:
> ```rms
> 				circle_radius 26 0
> 			elseif MAPSIZE_SMALL
> 				circle_radius 26 1
> 			elseif MAPSIZE_MEDIUM
> 				circle_radius 26 2
> 			elseif MAPSIZE_NORMAL
> 				circle_radius 26 3
> 			elseif MAPSIZE_LARGE
> 				circle_radius 26 4
> 			elseif MAPSIZE_HUGE
> 				circle_radius 26 5
> 			elseif MAPSIZE_GIANT
> 				circle_radius 26 6
> 			elseif MAPSIZE_MASSIVE
> 				circle_radius 26 6
> 			elseif MAPSIZE_ENORMOUS
> 				circle_radius 26 6
> 			elseif MAPSIZE_COLOSSAL
> 				circle_radius 26 6
> 			elseif MAPSIZE_INCREDIBLE
> 				circle_radius 26 6
> 			elseif MAPSIZE_MONSTROUS
> 				circle_radius 26 6
> 			elseif MAPSIZE_LUDICROUS
> 				circle_radius 26 6
> 			endif
> 		}
> 	endif
>
>
> <ELEVATION_GENERATION>
> 	create_elevation 13
> 	{
> 		enable_balanced_elevation
> 		base_terrain BASE_TERRAIN
>
> 		number_of_tiles (800220 * MAPSCALE_AREA)
> 		number_of_clumps (64 * MAPSCALE_AREA)
> 	}
>
> <CLIFF_GENERATION>
> 	#include_drs includes/cliffs.inc
> 	cliff_type CLIFF_TYPE
> ```
>
> Write chapter 2 of 7, and only that: TERRAIN_GENERATION and CONNECTION_GENERATION: 25 patches of ground (WATER_SHALLOW, HILL_TERRAIN, BASE_BLEND_A, BASE_TERRAIN, BASE_BLEND_B, SPAWN_TERRAIN and 7 more); roads; asks for 2_PLAYER_GAME
> Close every block that you open.

**Vitruvius:** > *[Map of 4,512 characters, whole in the lesson itself.]*

---

### 320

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
> 12. LAND_GENERATION: 69 other lands (part 3)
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
> The script has 41,838 characters so far and stands in <LAND_GENERATION>. Still open: `if TRUE`.
>
> Names that exist: EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, BLANKOBJECT = 647, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, ONGRID_PLACEHOLDER = 278, S_STRAGGLER = 1250, HERDABLE_B = 1060, HERDABLE_A = 1245, ROCK2 = 1323, FALCON = 1056, SHEEP_DEAD = 595, BUSH_FOREST = 89, WET_ROCK = 82, WET_GRAVEL = 81, UNDERBURSH = 71, and 5 more.
>
> The last lines:
> ```rms
>   land_position 5 99
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 5 100
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 6 49
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 6 50
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 6 51
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 6 52
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 6 53
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 6 54
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 6 55
>   base_size 1
>   number_of_tiles 0
> }
> create_land
> {
>   terrain_type  GRASS
>   land_position 6 56
>   base_size 1
>   number_of_tiles 0
> }
> ```
>
> Write chapter 8 of 29, and only that: LAND_GENERATION: 70 other lands (part 6)
> Close every block that you open.

**Vitruvius:** > *[Map of 6,510 characters, whole in the lesson itself.]*

---

### 321

> **They ask:** We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: Graveyards: shallows yellow, with grave, skeleton and broken cart. It should also work as Empire Wars.
>
> The table of contents:
> 1. PLAYER_SETUP and LAND_GENERATION: 34 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 27 more); the lands of the players; 8 other lands; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, MAPSIZE_ABOVE_NORMAL and 17 more
> 2. ELEVATION_GENERATION and CLIFF_GENERATION and TERRAIN_GENERATION: hills; 18 patches of ground (SHALLOWS_SWAMP, BASE_FOREST, PLACEHOLDER_TERRAIN_A, GRAVEYARD_TERRAIN, BASE_TERRAIN, BASE_BLEND_A and 5 more)
> 3. OBJECTS_GENERATION: 30 names (RESOURCE_SPACING_DEFAULT, RESOURCE_SPACING_FAR, RESOURCE_RESTRICTION, FORAGE_BUSH_PRIMARY_CAA_A and 22 more); 4 objects (PLACEHOLDER_GENERIC, GOLD, STONE); asks for TERRAIN_DEBUGGING, PRELIMINARIES, NOMAD_START, DEATH_MATCH and 3 more
> 4. OBJECTS_GENERATION: 2 names (EMPIRE_WARS_FORAGERS, AESTHETICS); 20 objects (HERO_SHRINE, GRAVE, PLANT_DEAD, SKELETON, STATUE_CIVILISATION, TREE_DEAD); asks for EXTRA_STUFF, EMPIRE_WARS_MODE, ESCALATION_MODE, AESTHETICS
> 5. OBJECTS_GENERATION: 20 objects (TREE_DEAD, TREE_REEDS, GRASS_SINGLE_GREEN, PLACEHOLDER_HYBRID_TILE, PLANT_DEAD, SKELETON and 1 more)
>
> Write chapter 1 of 5, and only that: PLAYER_SETUP and LAND_GENERATION: 34 names (MAPSCALE_MODIFIER, STRAGGLER_SPAWN, STRAGGLER_NEUTRAL, BEACH_TERRAIN and 27 more); the lands of the players; 8 other lands; asks for OVERWRITES, MAP_CONSTANTS, CONFINED_SETUP, MAPSIZE_ABOVE_NORMAL and 17 more
> Close every block that you open.

**Vitruvius:** > *[Map of 6,660 characters, whole in the lesson itself.]*

---

[Next page](great_v1_22.md)
